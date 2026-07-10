"""Ingest the regulatory corpus into the SQLite registry and Chroma index.
Idempotent — running it twice produces the same state.

Run with: uv run python -m evaluation.index_corpus
"""
from __future__ import annotations

import sys
from pathlib import Path

import chromadb
from tqdm import tqdm

from evaluation.config import CHROMA_COLLECTION, CHROMA_DIR, REGISTRY_DB, REGULATORY_RAW_DIR
from evaluation.embeddings import embed_texts
from evaluation.parsers import parse_html_by_celex, parse_iso
from evaluation.registry import Clause, Document, connect, init_schema, upsert_clause, upsert_document
from evaluation.regulatory_manifest import MANIFEST


def clause_id_for(instrument_id: str, clause_label: str, order: int) -> str:
    """Stable clause id: `{instrument_id}::{order:04d}::{label_slug}`.
    Slugify the label so it stays human-readable in logs and metadata."""
    slug = (
        clause_label.replace(" — ", "_")
        .replace(" ", "_")
        .replace("/", "_")
        .replace("`", "")
    )
    # Truncate slug for sanity.
    slug = slug[:60]
    return f"{instrument_id}::{order:04d}::{slug}"


def main() -> int:
    # 1) Registry schema + documents.
    # Two passes so we don't trip the FK constraint when a "superseded"
    # row references a "superseded_by" row that hasn't been inserted yet.
    init_schema()
    with connect(REGISTRY_DB) as conn:
        # Pass 1: insert without superseded_by.
        for doc in MANIFEST:
            upsert_document(conn, Document(
                instrument_id=doc.instrument_id,
                title=doc.title,
                status=doc.status,
                commencement_date=doc.commencement_date,
                repeal_date=doc.repeal_date,
                superseded_by=None,
                jurisdiction=doc.jurisdiction,
                source_url=doc.source_url,
            ))
        # Pass 2: now every FK target exists; set superseded_by.
        for doc in MANIFEST:
            if doc.superseded_by is None:
                continue
            conn.execute(
                "UPDATE documents SET superseded_by = ? WHERE instrument_id = ?",
                (doc.superseded_by, doc.instrument_id),
            )
    print(f"Registered {len(MANIFEST)} documents in {REGISTRY_DB.name}")

    # 2) Parse clauses for each document
    all_clauses: list[tuple[str, str, int, str]] = []  # (clause_id, instrument_id, order, text)
    all_records: list[Clause] = []
    for doc in MANIFEST:
        if doc.fetcher == "eurlex_html":
            html_path = REGULATORY_RAW_DIR / f"{doc.eur_lex_celex}.html"
            if not html_path.exists():
                print(f"!! Missing raw HTML for {doc.instrument_id}: {html_path}", file=sys.stderr)
                continue
            parsed = parse_html_by_celex(doc.eur_lex_celex, html_path.read_text())
        elif doc.fetcher == "iso_summary":
            parsed = parse_iso(doc.instrument_id)
        else:
            raise ValueError(f"Unknown fetcher: {doc.fetcher}")
        if not parsed:
            print(f"!! No clauses parsed for {doc.instrument_id}", file=sys.stderr)
            continue
        for i, c in enumerate(parsed, start=1):
            cid = clause_id_for(doc.instrument_id, c.clause_label, i)
            all_clauses.append((cid, doc.instrument_id, i, c.text))
            all_records.append(Clause(
                clause_id=cid, instrument_id=doc.instrument_id,
                clause_label=c.clause_label, clause_order=i, text=c.text,
            ))
        print(f"  {doc.instrument_id}: {len(parsed):>3} clauses")

    # 3) Insert clauses into SQLite
    with connect(REGISTRY_DB) as conn:
        for rec in all_records:
            upsert_clause(conn, rec)
    print(f"Wrote {len(all_records)} clauses to SQLite")

    # 4) Embed + index in Chroma
    print(f"Embedding {len(all_clauses)} clauses with BGE-large-en-v1.5...")
    texts = [c[3] for c in all_clauses]
    embeddings = embed_texts(texts, batch_size=32)
    print(f"Embedded matrix shape: {embeddings.shape}")

    # Build a fresh Chroma collection (delete + recreate for idempotency).
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    try:
        client.delete_collection(CHROMA_COLLECTION)
    except Exception:
        pass
    coll = client.create_collection(
        CHROMA_COLLECTION,
        metadata={"hnsw:space": "cosine"},
    )

    # Build metadata records for each clause.
    by_doc = {d.instrument_id: d for d in MANIFEST}
    metadatas: list[dict] = []
    ids: list[str] = []
    documents: list[str] = []
    for (cid, iid, order, text), rec in zip(all_clauses, all_records):
        d = by_doc[iid]
        metadatas.append({
            "clause_id": cid,
            "instrument_id": iid,
            "clause_label": rec.clause_label,
            "clause_order": order,
            "status": d.status,
            "commencement_date": d.commencement_date or "",
            "repeal_date": d.repeal_date or "",
            "superseded_by": d.superseded_by or "",
            "jurisdiction": d.jurisdiction,
            "source_url": d.source_url or "",
        })
        ids.append(cid)
        documents.append(text)

    # Chroma's `add` is more efficient with bulk lists.
    BATCH = 200
    for start in tqdm(range(0, len(ids), BATCH), desc="chroma add"):
        end = start + BATCH
        coll.add(
            ids=ids[start:end],
            embeddings=embeddings[start:end].tolist(),
            metadatas=metadatas[start:end],
            documents=documents[start:end],
        )

    print(f"Indexed {coll.count()} clauses in Chroma collection '{CHROMA_COLLECTION}'")
    return 0


if __name__ == "__main__":
    sys.exit(main())
