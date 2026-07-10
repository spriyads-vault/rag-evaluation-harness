"""System B — Dense RAG baseline. BGE embeddings against the Chroma index,
top-5 chunks, Claude Haiku generation. No reflection, no metadata reasoning."""
from __future__ import annotations

import chromadb

from evaluation.config import CHROMA_COLLECTION, CHROMA_DIR, GENERATOR_LIGHT, TOP_K
from evaluation.embeddings import embed_query
from systems.base import (BaseSystem, PLAIN_ANSWER_INSTRUCTIONS, Probe, QueryResult,
                          RetrievedChunk, _Stopwatch, detect_abstention,
                          extract_cited_instruments, format_context, make_anthropic_client)


def chroma_collection():
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    return client.get_collection(CHROMA_COLLECTION)


class DenseSystem(BaseSystem):
    name = "dense"

    def __init__(self) -> None:
        self._client = None
        self._coll = chroma_collection()

    def _client_lazy(self):
        if self._client is None:
            self._client = make_anthropic_client()
        return self._client

    def retrieve(self, query: str, k: int = TOP_K) -> list[RetrievedChunk]:
        qvec = embed_query(query)
        res = self._coll.query(query_embeddings=[qvec.tolist()], n_results=k)
        chunks: list[RetrievedChunk] = []
        ids = res["ids"][0]
        docs = res["documents"][0]
        metas = res["metadatas"][0]
        dists = res["distances"][0]
        for cid, doc, m, d in zip(ids, docs, metas, dists):
            chunks.append(RetrievedChunk(
                clause_id=cid,
                instrument_id=m["instrument_id"],
                clause_label=m["clause_label"],
                text=doc,
                score=1.0 - float(d),    # cosine distance -> similarity
                metadata=dict(m),
            ))
        return chunks

    def query(self, probe: Probe) -> QueryResult:
        sw = _Stopwatch()
        chunks = self.retrieve(probe.query)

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
                "event": "dense_retrieval",
                "top_k_scores": [c.score for c in chunks],
                "top_k_ids": [c.clause_id for c in chunks],
            }],
        )
