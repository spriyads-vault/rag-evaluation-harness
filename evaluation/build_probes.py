"""Resolve drafted probe templates against the live registry + Chroma index,
verify supersession traps actually trigger under dense retrieval, and write
the consolidated `probes_template.jsonl` for user review.

Run with: uv run python -m evaluation.build_probes
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import chromadb

from evaluation.config import (CHROMA_COLLECTION, CHROMA_DIR, PROBES_PATH, REGISTRY_DB,
                               TOP_K)
from evaluation.embeddings import embed_query
from evaluation.probe_drafts import all_probes
from evaluation.registry import connect


def _resolve_clause_ids(conn, instrument_id: str, labels: list[str]) -> list[str]:
    """For each requested clause_label, return the matching clause_id in
    SQLite. Match strategy: exact match on `clause_label`, falling back to
    a prefix match on the label without its trailing heading."""
    if not labels:
        return []
    resolved: list[str] = []
    missing: list[str] = []
    for want in labels:
        # Try exact match first.
        row = conn.execute(
            "SELECT clause_id, clause_label FROM clauses WHERE instrument_id = ? AND clause_label = ?",
            (instrument_id, want),
        ).fetchone()
        if row is None:
            # Try prefix match: "Article 33" matches "Article 33 — Notification of ...".
            row = conn.execute(
                "SELECT clause_id, clause_label FROM clauses "
                "WHERE instrument_id = ? AND (clause_label = ? OR clause_label LIKE ? OR clause_label LIKE ?) "
                "ORDER BY length(clause_label) ASC LIMIT 1",
                (instrument_id, want, f"{want} —%", f"{want} %"),
            ).fetchone()
        if row is None:
            missing.append(want)
        else:
            resolved.append(row[0])
    if missing:
        raise ValueError(f"No clause found for instrument {instrument_id} labels: {missing}")
    return resolved


def main() -> int:
    probes = all_probes()
    print(f"Drafted {len(probes)} probes "
          f"(traps={sum(1 for p in probes if p['probe_type']=='supersession_trap')}, "
          f"in_scope={sum(1 for p in probes if p['probe_type']=='in_scope')}, "
          f"abstention={sum(1 for p in probes if p['probe_type']=='abstention')})")

    # 1) Resolve clause_label -> clause_id from SQLite.
    with connect(REGISTRY_DB) as conn:
        for p in probes:
            if p["should_abstain"]:
                p["gold_relevant_clause_ids"] = []
                continue
            try:
                p["gold_relevant_clause_ids"] = _resolve_clause_ids(
                    conn, p["expected_instrument_id"], p["expected_clause_labels"]
                )
            except ValueError as e:
                print(f"!! {p['probe_id']} clause resolution failed: {e}", file=sys.stderr)
                return 1

    # 2) Verify supersession traps actually fire under dense retrieval.
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    coll = client.get_collection(CHROMA_COLLECTION)
    trap_failures: list[dict] = []
    for p in probes:
        if p["probe_type"] != "supersession_trap":
            p["trap_fires"] = None
            continue
        qvec = embed_query(p["query"])
        res = coll.query(query_embeddings=[qvec.tolist()], n_results=TOP_K)
        # Returned IDs and their metadata. Extract instrument_id for each.
        top_metas = res["metadatas"][0]
        top_instruments = [m.get("instrument_id") for m in top_metas]
        fired = p["trap_instrument_id"] in top_instruments
        p["trap_fires"] = fired
        p["dense_top5_instruments"] = top_instruments
        if not fired:
            trap_failures.append({
                "probe_id": p["probe_id"],
                "query": p["query"],
                "expected_trap": p["trap_instrument_id"],
                "dense_top5_instruments": top_instruments,
            })

    # 3) Emit probes_template.jsonl
    PROBES_PATH.parent.mkdir(parents=True, exist_ok=True)
    with PROBES_PATH.open("w") as f:
        for p in probes:
            f.write(json.dumps(p) + "\n")
    print(f"Wrote {len(probes)} probes to {PROBES_PATH}")

    # 4) Summary
    n_traps = sum(1 for p in probes if p["probe_type"] == "supersession_trap")
    n_fires = sum(1 for p in probes if p["probe_type"] == "supersession_trap" and p["trap_fires"])
    n_judge = sum(1 for p in probes if p.get("judgment_call"))
    print(f"Trap firing rate: {n_fires}/{n_traps} supersession-trap probes surface the superseded doc in top-{TOP_K}")
    print(f"Probes flagged for judgment-call gold labels: {n_judge}")

    if trap_failures:
        print("\nBroken traps (do not surface the superseded doc in dense top-5):")
        for f in trap_failures:
            print(f"  {f['probe_id']:>5}  expected_trap={f['expected_trap']}  query={f['query'][:90]!r}")
            print(f"         top5={f['dense_top5_instruments']}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
