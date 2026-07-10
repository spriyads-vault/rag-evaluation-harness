"""System C — Self-RAG (Asai et al., 2023) reimplementation.

We follow the published approach: after initial retrieval the generator
emits reflection tokens that grade (i) whether retrieval was needed,
(ii) whether each retrieved passage is relevant, and (iii) whether the
generated answer is supported by the passages it cites. If [Irrelevant]
or [No-Support] dominate, the generator rewrites the answer.

This is a simplified ~150-line reimplementation, not a port of the
official Self-RAG code. Deviations from the paper:
  - Reflection token emission is prompted, not learned. The published
    Self-RAG uses fine-tuned tokens; we cannot fine-tune Claude.
  - We use Claude Haiku as the generator, not Llama2-7b-FT.
  - The four reflection-token categories are collapsed to the six core
    tokens the paper emphasises (the [Useful] continuous score is folded
    into the rewrite decision).

These deviations are recorded in `notes` on generation_metrics.json.

Wrapped as a single LangGraph node per the master prompt.
"""
from __future__ import annotations

import re
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from evaluation.config import GENERATOR_LIGHT, TOP_K
from systems.base import (BaseSystem, Probe, QueryResult, RetrievedChunk, _Stopwatch,
                          detect_abstention, extract_cited_instruments, format_context,
                          make_anthropic_client)
from systems.dense import DenseSystem

REFLECT_PROMPT = """You are answering a regulatory-compliance question using
Self-RAG reflection-token discipline. After every step, emit a reflection
token in square brackets so the trace is auditable.

Reflection tokens you may emit:
  [Retrieve]    : indicates retrieval is needed
  [No-Retrieve] : indicates retrieval is not needed
  [Relevant]    : the passage is relevant
  [Irrelevant]  : the passage is irrelevant
  [Supported]   : the answer is supported by the cited passage
  [No-Support]  : the answer is not supported

Required output format (exactly):

REFLECT_RETRIEVE: [Retrieve] or [No-Retrieve]
PER_PASSAGE:
  [instrument_id Article X]: [Relevant] or [Irrelevant]
  (one line per passage in the context)
DRAFT:
  <draft answer in 3-8 sentences citing passages by their bracketed identifier>
REFLECT_SUPPORT: [Supported] or [No-Support]
FINAL:
  <if REFLECT_SUPPORT was [Supported], copy DRAFT verbatim;
   if [No-Support], rewrite to use only supported claims or say
   "I do not have sufficient context to answer this question">

Be concise. Cite passages by their bracketed identifier. Do not invent
citations or pretend a passage said something it did not."""


class _State(TypedDict, total=False):
    probe: Probe
    chunks: list[RetrievedChunk]
    output_text: str
    input_tokens: int
    output_tokens: int


def _parse_final(text: str) -> tuple[str, list[str], bool]:
    """Extract the FINAL answer and the reflection tokens."""
    tokens: list[str] = re.findall(r"\[(Retrieve|No-Retrieve|Relevant|Irrelevant|Supported|No-Support)\]", text)
    m = re.search(r"FINAL:\s*(.+?)$", text, flags=re.S)
    final = m.group(1).strip() if m else text.strip()
    no_support = "[No-Support]" in text
    return final, tokens, no_support


class SelfRagSystem(BaseSystem):
    name = "self_rag"

    def __init__(self) -> None:
        self._dense = DenseSystem()
        self._client = None
        self._graph = self._build_graph()

    def _client_lazy(self):
        if self._client is None:
            self._client = make_anthropic_client()
        return self._client

    def _build_graph(self):
        g: StateGraph = StateGraph(_State)

        def reflect_and_answer(state: _State) -> _State:
            probe = state["probe"]
            chunks = state["chunks"]
            context = format_context(chunks)
            msg = self._client_lazy().messages.create(
                model=GENERATOR_LIGHT,
                max_tokens=900,
                temperature=0.0,
                system=REFLECT_PROMPT,
                messages=[{
                    "role": "user",
                    "content": f"Question: {probe.query}\n\nContext:\n{context}",
                }],
            )
            text = msg.content[0].text if msg.content else ""
            return {
                **state,
                "output_text": text,
                "input_tokens": msg.usage.input_tokens,
                "output_tokens": msg.usage.output_tokens,
            }

        g.add_node("reflect_and_answer", reflect_and_answer)
        g.add_edge(START, "reflect_and_answer")
        g.add_edge("reflect_and_answer", END)
        return g.compile()

    def query(self, probe: Probe) -> QueryResult:
        sw = _Stopwatch()
        chunks = self._dense.retrieve(probe.query, k=TOP_K)
        state: _State = {"probe": probe, "chunks": chunks}
        out = self._graph.invoke(state)
        final, tokens, no_support = _parse_final(out["output_text"])

        abstained, reason = detect_abstention(final)
        if no_support and not abstained:
            # Self-RAG protocol: if [No-Support] appears and the rewrite
            # still asserts content, we mark it as un-supported in the
            # audit but do not force abstention.
            pass
        cited = extract_cited_instruments(final, chunks)

        return QueryResult(
            probe_id=probe.probe_id,
            system_name=self.name,
            answer=final,
            retrieved_docs=chunks,
            cited_instrument_ids=cited,
            latency_s=sw.stop(),
            input_tokens=out["input_tokens"],
            output_tokens=out["output_tokens"],
            total_tokens=out["input_tokens"] + out["output_tokens"],
            abstained=abstained,
            abstention_reason=reason,
            audit_log=[{
                "event": "self_rag_single_pass",
                "reflection_tokens": tokens,
                "no_support_flagged": no_support,
                "raw_output_chars": len(out["output_text"]),
            }],
        )
