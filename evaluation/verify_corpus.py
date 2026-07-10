"""Verification checkpoint 1 from the master prompt.

Required:
  (a) at least 9 regulatory documents indexed with all metadata fields
      populated
  (b) at least one supersession chain traversable from a `superseded_by`
      pointer
  (c) 25 software artefacts on disk

Plus our own sanity checks on the Chroma index.

Run with: uv run python -m evaluation.verify_corpus
"""
from __future__ import annotations

import sys

import chromadb

from evaluation.config import CHROMA_COLLECTION, CHROMA_DIR, REGISTRY_DB, SOFTWARE_ARTEFACTS_DIR
from evaluation.registry import connect, follow_supersession, list_clauses, list_documents


def check_registry() -> tuple[bool, list[str]]:
    notes: list[str] = []
    with connect(REGISTRY_DB) as conn:
        docs = list_documents(conn)
        if len(docs) < 9:
            return False, [f"(a) only {len(docs)} documents in registry, need >= 9"]
        # Every doc must have title, status, jurisdiction. Source URL is
        # optional only for ISO entries (paywalled summaries).
        for d in docs:
            missing = [k for k in ("title", "status", "jurisdiction") if not getattr(d, k)]
            if missing:
                return False, [f"(a) {d.instrument_id} missing fields: {missing}"]
            if d.status in ("superseded", "repealed") and not d.superseded_by:
                return False, [f"(a) {d.instrument_id} status={d.status} but superseded_by is null"]
        notes.append(f"(a) {len(docs)} documents registered with full metadata")

        # (b) supersession chain
        chains: list[str] = []
        for d in docs:
            if d.status in ("superseded", "repealed") and d.superseded_by:
                chain = follow_supersession(conn, d.instrument_id)
                if len(chain) < 2:
                    return False, [f"(b) supersession chain from {d.instrument_id} too short"]
                chains.append(" -> ".join(chain))
        if not chains:
            return False, ["(b) no supersession chain found"]
        for c in chains:
            notes.append(f"(b) chain: {c}")

        # Chroma index parity with SQLite.
        clauses = list_clauses(conn)
        client = chromadb.PersistentClient(path=str(CHROMA_DIR))
        try:
            coll = client.get_collection(CHROMA_COLLECTION)
        except Exception as e:
            return False, [f"chroma collection '{CHROMA_COLLECTION}' not found: {e}"]
        if coll.count() != len(clauses):
            return False, [f"chroma count {coll.count()} != SQLite clauses {len(clauses)}"]
        notes.append(f"chroma + sqlite clause parity: {coll.count()} clauses")

    return True, notes


def check_software_artefacts() -> tuple[bool, list[str]]:
    SOFTWARE_ARTEFACTS_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted(SOFTWARE_ARTEFACTS_DIR.glob("*.md"))
    if len(files) < 25:
        return False, [f"(c) only {len(files)} software artefacts on disk, need 25"]
    return True, [f"(c) {len(files)} software artefacts on disk"]


def main() -> int:
    ok_reg, notes_reg = check_registry()
    ok_art, notes_art = check_software_artefacts()

    print("Regulatory corpus check:")
    for n in notes_reg:
        print(f"  {n}")
    print("Software artefacts check:")
    for n in notes_art:
        print(f"  {n}")

    if ok_reg and ok_art:
        print("\nCHECKPOINT 1: PASS")
        return 0
    print("\nCHECKPOINT 1: FAIL")
    return 1


if __name__ == "__main__":
    sys.exit(main())
