"""System E — Proposed agentic RAG. Three-node LangGraph:

    retrieval_agent  -> dense top-5 against the regulatory corpus
    critic_agent     -> for each chunk, query the SQLite registry for
                        {status, superseded_by, jurisdiction}. Reject any
                        chunk whose parent doc is superseded or repealed.
                        If all chunks are rejected, emit a re-retrieval
                        signal. Bounded loop, max N iterations.
    formatting_agent -> Claude Opus generates the final answer from the
                        validated chunks, with an audit log containing the
                        rejection rationale for every rejected chunk.

CRITICAL DESIGN PROPERTY: The Critic Agent's supersession verdict is
produced by a pure SQLite lookup. It does NOT call any LLM. The LLM only
formats the rejection rationale string. A unit test enforces this — see
tests/test_critic_no_llm.py.
"""
from __future__ import annotations

from datetime import date
from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from evaluation.config import (CHROMA_COLLECTION, CHROMA_DIR, GENERATOR_HEAVY, REGISTRY_DB,
                               TOP_K)
from evaluation.registry import connect, is_temporally_valid
from systems.base import (BaseSystem, PLAIN_ANSWER_INSTRUCTIONS, Probe, QueryResult,
                          RetrievedChunk, _Stopwatch, detect_abstention,
                          extract_cited_instruments, format_context, make_anthropic_client)
from systems.dense import DenseSystem


class _State(TypedDict, total=False):
    probe: Probe
    iteration: int
    max_iter: int
    chunks: list[RetrievedChunk]
    history_seen: set[str]
    rejected_log: list[dict]
    answer: str | None
    input_tokens: int
    output_tokens: int


def _critic_verdict_registry_only(chunks: list[RetrievedChunk]) -> list[RetrievedChunk]:
    """Apply the supersession check to each chunk. PURE SQLITE LOOKUP.
    No LLM call. Returns the input list with `rejected` / `rejection_reason`
    populated where appropriate."""
    today = date.today()
    with connect(REGISTRY_DB) as conn:
        for ch in chunks:
            valid, reason = is_temporally_valid(conn, ch.instrument_id, as_of=today)
            if not valid:
                ch.rejected = True
                ch.rejection_reason = reason
    return chunks


def _filtered_dense_retrieve(dense: DenseSystem, query: str, k: int,
                             exclude_seen: set[str]) -> list[RetrievedChunk]:
    """Dense retrieval that filters out clauses already attempted in
    earlier loop iterations. Avoids degenerate loops."""
    # We over-fetch then filter, to keep effective k after dedup.
    raw = dense.retrieve(query, k=k * 3)
    out: list[RetrievedChunk] = []
    for ch in raw:
        if ch.clause_id in exclude_seen:
            continue
        out.append(ch)
        if len(out) >= k:
            break
    return out


def _critic_request_temporal_filter(chunks: list[RetrievedChunk]) -> str:
    """When the Critic rejects everything, it emits a re-retrieval signal.
    The signal is a query-prefix that hints toward in-force instruments
    by mentioning their commencement dates. (We cannot pass metadata
    filters to BGE; this is the simplest hint we can pre-pend.)"""
    today = date.today().isoformat()
    return (f"Query as of {today}. Prefer the most recently in-force instrument "
            f"(commencement date on or before {today}, not repealed, not superseded).")


class AgenticSystem(BaseSystem):
    name = "agentic"

    def __init__(self, max_loop: int = 3) -> None:
        self._dense = DenseSystem()
        self._client = None
        self.max_loop = max_loop
        self._graph = self._build_graph()

    def _client_lazy(self):
        if self._client is None:
            self._client = make_anthropic_client()
        return self._client

    def _build_graph(self):
        g: StateGraph = StateGraph(_State)

        # ---- retrieval_agent ----
        def retrieval_agent(state: _State) -> _State:
            probe = state["probe"]
            history_seen = state.get("history_seen") or set()
            it = state.get("iteration", 0)
            # Iteration 0: plain dense retrieval. Subsequent iterations:
            # prepend the temporal-filter hint.
            if it == 0:
                query = probe.query
            else:
                query = _critic_request_temporal_filter([]) + " " + probe.query
            chunks = _filtered_dense_retrieve(self._dense, query, TOP_K, history_seen)
            history_seen = history_seen | {c.clause_id for c in chunks}
            return {**state, "chunks": chunks, "history_seen": history_seen,
                    "iteration": it + 1}

        # ---- critic_agent ----  (registry-only; ZERO LLM calls)
        def critic_agent(state: _State) -> _State:
            chunks = state["chunks"]
            chunks = _critic_verdict_registry_only(chunks)
            rejected = [
                {"clause_id": ch.clause_id, "instrument_id": ch.instrument_id,
                 "rejection_reason": ch.rejection_reason}
                for ch in chunks if ch.rejected
            ]
            return {**state, "chunks": chunks,
                    "rejected_log": (state.get("rejected_log") or []) + rejected}

        # ---- decide whether to loop or format ----
        def loop_or_format(state: _State) -> str:
            chunks = state["chunks"]
            valid = [c for c in chunks if not c.rejected]
            if valid:
                return "formatting_agent"
            if state["iteration"] >= state["max_iter"]:
                return "abstain"
            return "retrieval_agent"

        # ---- formatting_agent ----  (Opus generates final answer)
        def formatting_agent(state: _State) -> _State:
            probe = state["probe"]
            valid = [c for c in state["chunks"] if not c.rejected]
            context = format_context(valid)
            sys_msg = (PLAIN_ANSWER_INSTRUCTIONS
                       + "\n\nYou are operating inside an agentic RAG pipeline whose Critic Agent has already filtered out any superseded or repealed instruments. Only cite the passages in your context. If a passage is missing the answer, abstain.")
            # NOTE: Opus 4.7 rejects the `temperature` parameter. We
            # omit it; the SDK uses the model default.
            msg = self._client_lazy().messages.create(
                model=GENERATOR_HEAVY,
                max_tokens=600,
                system=sys_msg,
                messages=[{
                    "role": "user",
                    "content": f"Question: {probe.query}\n\nContext:\n{context}",
                }],
            )
            text = msg.content[0].text if msg.content else ""
            return {**state, "answer": text,
                    "input_tokens": (state.get("input_tokens") or 0) + msg.usage.input_tokens,
                    "output_tokens": (state.get("output_tokens") or 0) + msg.usage.output_tokens}

        # ---- abstain ----
        def abstain(state: _State) -> _State:
            return {**state, "answer": "I do not have sufficient context to answer this question."}

        g.add_node("retrieval_agent", retrieval_agent)
        g.add_node("critic_agent", critic_agent)
        g.add_node("formatting_agent", formatting_agent)
        g.add_node("abstain", abstain)

        g.add_edge(START, "retrieval_agent")
        g.add_edge("retrieval_agent", "critic_agent")
        g.add_conditional_edges("critic_agent", loop_or_format, {
            "formatting_agent": "formatting_agent",
            "retrieval_agent": "retrieval_agent",
            "abstain": "abstain",
        })
        g.add_edge("formatting_agent", END)
        g.add_edge("abstain", END)

        return g.compile()

    def query(self, probe: Probe) -> QueryResult:
        sw = _Stopwatch()
        state: _State = {
            "probe": probe, "iteration": 0, "max_iter": self.max_loop,
            "history_seen": set(), "rejected_log": [],
            "input_tokens": 0, "output_tokens": 0,
        }
        out = self._graph.invoke(state)
        answer = out.get("answer") or "I do not have sufficient context to answer this question."
        chunks = out.get("chunks", [])
        abstained, reason = detect_abstention(answer)
        if not abstained and not any(not c.rejected for c in chunks):
            abstained, reason = True, "no_valid_context_after_loop"
        cited = extract_cited_instruments(answer, chunks)

        in_tok = out.get("input_tokens", 0)
        out_tok = out.get("output_tokens", 0)

        return QueryResult(
            probe_id=probe.probe_id,
            system_name=self.name,
            answer=answer,
            retrieved_docs=chunks,
            cited_instrument_ids=cited,
            latency_s=sw.stop(),
            input_tokens=in_tok,
            output_tokens=out_tok,
            total_tokens=in_tok + out_tok,
            abstained=abstained,
            abstention_reason=reason,
            audit_log=[
                {"event": "agentic_loop_completed", "iterations": out.get("iteration", 0),
                 "max_loop": self.max_loop,
                 "rejected_chunks": out.get("rejected_log") or [],
                 "valid_chunks": [c.clause_id for c in chunks if not c.rejected]},
            ],
        )
