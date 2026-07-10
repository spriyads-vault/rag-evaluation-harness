"""System A — BM25 baseline. Lexical retrieval over the same clause set,
top-5 chunks, Claude Haiku generation with a minimal answer-from-context
prompt. No metadata reasoning."""
from __future__ import annotations

import re
from dataclasses import dataclass

from rank_bm25 import BM25Okapi

from evaluation.config import GENERATOR_LIGHT, REGISTRY_DB, TOP_K
from evaluation.registry import connect, list_clauses
from systems.base import (BaseSystem, PLAIN_ANSWER_INSTRUCTIONS, Probe, QueryResult,
                          RetrievedChunk, _Stopwatch, detect_abstention,
                          extract_cited_instruments, format_context, make_anthropic_client)

_TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def _tokenize(text: str) -> list[str]:
    return [t.lower() for t in _TOKEN_RE.findall(text)]


@dataclass
class _Doc:
    clause_id: str
    instrument_id: str
    clause_label: str
    text: str
    metadata: dict


class BM25System(BaseSystem):
    name = "bm25"

    def __init__(self) -> None:
        self._client = None  # lazy
        with connect(REGISTRY_DB) as conn:
            from evaluation.registry import list_documents
            docs_by_id = {d.instrument_id: d for d in list_documents(conn)}
            clauses = list_clauses(conn)
        self.corpus: list[_Doc] = []
        for c in clauses:
            d = docs_by_id[c.instrument_id]
            self.corpus.append(_Doc(
                clause_id=c.clause_id,
                instrument_id=c.instrument_id,
                clause_label=c.clause_label,
                text=c.text,
                metadata={
                    "clause_label": c.clause_label,
                    "instrument_id": c.instrument_id,
                    "status": d.status,
                    "superseded_by": d.superseded_by or "",
                    "jurisdiction": d.jurisdiction,
                },
            ))
        self.bm25 = BM25Okapi([_tokenize(doc.text) for doc in self.corpus])

    def _client_lazy(self):
        if self._client is None:
            self._client = make_anthropic_client()
        return self._client

    def query(self, probe: Probe) -> QueryResult:
        sw = _Stopwatch()

        # Retrieval
        scores = self.bm25.get_scores(_tokenize(probe.query))
        top_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:TOP_K]
        chunks: list[RetrievedChunk] = []
        for i in top_indices:
            d = self.corpus[i]
            chunks.append(RetrievedChunk(
                clause_id=d.clause_id,
                instrument_id=d.instrument_id,
                clause_label=d.clause_label,
                text=d.text,
                score=float(scores[i]),
                metadata=d.metadata,
            ))

        # Generation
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
        answer = msg.content[0].text if msg.content else ""
        abstained, reason = detect_abstention(answer)
        cited = extract_cited_instruments(answer, chunks)

        return QueryResult(
            probe_id=probe.probe_id,
            system_name=self.name,
            answer=answer,
            retrieved_docs=chunks,
            cited_instrument_ids=cited,
            latency_s=sw.stop(),
            input_tokens=msg.usage.input_tokens,
            output_tokens=msg.usage.output_tokens,
            total_tokens=msg.usage.input_tokens + msg.usage.output_tokens,
            abstained=abstained,
            abstention_reason=reason,
            audit_log=[{
                "event": "bm25_retrieval",
                "top_k_scores": [c.score for c in chunks],
                "top_k_ids": [c.clause_id for c in chunks],
            }],
        )
