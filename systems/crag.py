"""System D — Corrective RAG (CRAG) reimplementation (Yan et al. 2024).

The CRAG retrieval evaluator scores each retrieved chunk on a
{correct, ambiguous, incorrect} scale. Based on the majority verdict:

  correct      -> generate directly from the retrieved chunks
  ambiguous    -> rewrite the query and re-retrieve, then generate
  incorrect    -> abstain (the paper falls back to web search; we cannot,
                  so we return a structured abstention)

This is a clean reimplementation, not a port. Deviations from the paper:
  - The retrieval evaluator is prompted from Claude Haiku rather than a
    fine-tuned T5 model. Documented in notes.
  - We do not perform decomposition-refine of each retrieved passage
    into 'strips' as in the paper; the evaluator scores whole chunks.
  - Web augmentation on 'incorrect' is replaced by structured abstention.

Plain Python (no LangGraph), per the master prompt for baselines."""
from __future__ import annotations

import re

from evaluation.config import GENERATOR_LIGHT, TOP_K
from systems.base import (BaseSystem, PLAIN_ANSWER_INSTRUCTIONS, Probe, QueryResult,
                          RetrievedChunk, _Stopwatch, extract_cited_instruments,
                          format_context, make_anthropic_client)
from systems.dense import DenseSystem

EVAL_PROMPT = """You are the retrieval evaluator in a CRAG-style pipeline.
For each retrieved passage, score how useful it is for answering the
user's question on a three-level ordinal scale:

  correct    -> the passage clearly answers part of the question
  ambiguous  -> the passage is on-topic but does not directly answer
  incorrect  -> the passage is off-topic or contradicts the question

Output exactly the following format, one line per passage:

  [instrument_id Article X]: correct
  [instrument_id Article X]: ambiguous
  [instrument_id Article X]: incorrect

Do not output anything else."""

REWRITE_PROMPT = """The retrieval evaluator marked the first-pass context as
ambiguous. Propose a single rewritten search query that would surface a
more directly relevant passage. Output only the rewritten query."""


_SCORE_RE = re.compile(r"^\s*\[(?P<id>[^\]]+)\]\s*:\s*(?P<verdict>correct|ambiguous|incorrect)\s*$",
                       flags=re.I | re.M)


class CragSystem(BaseSystem):
    name = "crag"

    def __init__(self) -> None:
        self._dense = DenseSystem()
        self._client = None

    def _client_lazy(self):
        if self._client is None:
            self._client = make_anthropic_client()
        return self._client

    def _score_chunks(self, probe: Probe, chunks: list[RetrievedChunk]) -> tuple[dict[str, str], int, int]:
        context = format_context(chunks)
        msg = self._client_lazy().messages.create(
            model=GENERATOR_LIGHT,
            max_tokens=400,
            temperature=0.0,
            system=EVAL_PROMPT,
            messages=[{
                "role": "user",
                "content": f"Question: {probe.query}\n\nPassages:\n{context}",
            }],
        )
        out = msg.content[0].text if msg.content else ""
        verdicts: dict[str, str] = {}
        for m in _SCORE_RE.finditer(out):
            verdicts[m.group("id").strip()] = m.group("verdict").lower()
        return verdicts, msg.usage.input_tokens, msg.usage.output_tokens

    def _rewrite_query(self, probe: Probe, chunks: list[RetrievedChunk]) -> tuple[str, int, int]:
        context = format_context(chunks)
        msg = self._client_lazy().messages.create(
            model=GENERATOR_LIGHT,
            max_tokens=160,
            temperature=0.0,
            system=REWRITE_PROMPT,
            messages=[{
                "role": "user",
                "content": f"Original question: {probe.query}\n\nAmbiguous context:\n{context}",
            }],
        )
        new_q = (msg.content[0].text if msg.content else "").strip().splitlines()[0].strip()
        return new_q or probe.query, msg.usage.input_tokens, msg.usage.output_tokens

    def _generate(self, probe: Probe, chunks: list[RetrievedChunk]) -> tuple[str, int, int]:
        context = format_context(chunks)
        msg = self._client_lazy().messages.create(
            model=GENERATOR_LIGHT,
            max_tokens=512,
            temperature=0.0,
            system=PLAIN_ANSWER_INSTRUCTIONS,
            messages=[{
                "role": "user",
                "content": f"Question: {probe.query}\n\nContext:\n{context}",
            }],
        )
        text = msg.content[0].text if msg.content else ""
        return text, msg.usage.input_tokens, msg.usage.output_tokens

    @staticmethod
    def _majority(verdicts: dict[str, str], chunks: list[RetrievedChunk]) -> str:
        """CRAG action selector (Yan et al. 2024 §3.2): any 'correct' chunk
        triggers generate; all 'incorrect' triggers abstain (the paper
        triggers web search; we abstain); otherwise the system is
        ambiguous and the query is rewritten."""
        if not verdicts:
            return "ambiguous"
        values = list(verdicts.values())
        if any(v == "correct" for v in values):
            return "correct"
        if all(v == "incorrect" for v in values):
            return "incorrect"
        return "ambiguous"

    def query(self, probe: Probe) -> QueryResult:
        sw = _Stopwatch()
        audit: list[dict] = []
        in_tok = out_tok = 0

        # Pass 1: retrieve + evaluate
        chunks = self._dense.retrieve(probe.query, k=TOP_K)
        verdicts, ti, to = self._score_chunks(probe, chunks)
        in_tok += ti; out_tok += to
        majority = self._majority(verdicts, chunks)
        audit.append({"event": "crag_evaluation_pass1", "verdicts": verdicts, "majority": majority})

        used_chunks = chunks
        rewritten_query: str | None = None
        abstained = False
        abstention_reason: str | None = None

        if majority == "ambiguous":
            # Rewrite and re-retrieve once.
            rq, ti, to = self._rewrite_query(probe, chunks)
            in_tok += ti; out_tok += to
            rewritten_query = rq
            new_chunks = self._dense.retrieve(rq, k=TOP_K)
            # Merge with original "correct"-rated chunks (paper's
            # decompose-recompose stand-in: keep the still-good ones).
            kept_ids: set[str] = {cid for cid, v in verdicts.items()
                                  if v in ("correct", "ambiguous")}
            used_chunks = new_chunks + [c for c in chunks if c.clause_id in kept_ids][:2]
            audit.append({"event": "crag_query_rewrite", "rewritten_query": rq})

        elif majority == "incorrect":
            abstained = True
            abstention_reason = "all_chunks_evaluated_incorrect"
            answer = "I do not have sufficient context to answer this question."
            return QueryResult(
                probe_id=probe.probe_id, system_name=self.name,
                answer=answer, retrieved_docs=used_chunks, cited_instrument_ids=[],
                latency_s=sw.stop(), input_tokens=in_tok, output_tokens=out_tok,
                total_tokens=in_tok + out_tok, abstained=True,
                abstention_reason=abstention_reason, audit_log=audit,
            )

        # Generate
        text, ti, to = self._generate(probe, used_chunks)
        in_tok += ti; out_tok += to

        from systems.base import detect_abstention
        abst2, reason2 = detect_abstention(text)
        cited = extract_cited_instruments(text, used_chunks)

        return QueryResult(
            probe_id=probe.probe_id,
            system_name=self.name,
            answer=text,
            retrieved_docs=used_chunks,
            cited_instrument_ids=cited,
            latency_s=sw.stop(),
            input_tokens=in_tok,
            output_tokens=out_tok,
            total_tokens=in_tok + out_tok,
            abstained=abst2,
            abstention_reason=reason2,
            audit_log=audit + [{"event": "crag_generation", "used_chunks": len(used_chunks),
                                "rewritten_query": rewritten_query}],
        )
