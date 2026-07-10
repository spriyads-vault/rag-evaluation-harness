"""Corpus metadata registry. SQLite-backed. The Critic Agent reads from
this directly — its supersession verdict must NOT go through an LLM."""
from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterator

from evaluation.config import REGISTRY_DB

SCHEMA = """
CREATE TABLE IF NOT EXISTS documents (
    instrument_id      TEXT PRIMARY KEY,
    title              TEXT NOT NULL,
    status             TEXT NOT NULL CHECK (status IN ('in_force','superseded','repealed','draft')),
    commencement_date  TEXT,
    repeal_date        TEXT,
    superseded_by      TEXT,
    jurisdiction       TEXT NOT NULL,
    source_url         TEXT,
    FOREIGN KEY (superseded_by) REFERENCES documents(instrument_id)
);

CREATE TABLE IF NOT EXISTS clauses (
    clause_id      TEXT PRIMARY KEY,
    instrument_id  TEXT NOT NULL,
    clause_label   TEXT NOT NULL,
    clause_order   INTEGER NOT NULL,
    text           TEXT NOT NULL,
    FOREIGN KEY (instrument_id) REFERENCES documents(instrument_id)
);

CREATE INDEX IF NOT EXISTS idx_clauses_instrument ON clauses(instrument_id);
CREATE INDEX IF NOT EXISTS idx_documents_status ON documents(status);
"""


@dataclass
class Document:
    instrument_id: str
    title: str
    status: str
    commencement_date: str | None
    repeal_date: str | None
    superseded_by: str | None
    jurisdiction: str
    source_url: str | None


@dataclass
class Clause:
    clause_id: str
    instrument_id: str
    clause_label: str
    clause_order: int
    text: str


@contextmanager
def connect(db_path: Path = REGISTRY_DB) -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def init_schema(db_path: Path = REGISTRY_DB) -> None:
    with connect(db_path) as conn:
        conn.executescript(SCHEMA)


def upsert_document(conn: sqlite3.Connection, doc: Document) -> None:
    conn.execute(
        """
        INSERT INTO documents
            (instrument_id, title, status, commencement_date, repeal_date, superseded_by, jurisdiction, source_url)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(instrument_id) DO UPDATE SET
            title=excluded.title,
            status=excluded.status,
            commencement_date=excluded.commencement_date,
            repeal_date=excluded.repeal_date,
            superseded_by=excluded.superseded_by,
            jurisdiction=excluded.jurisdiction,
            source_url=excluded.source_url
        """,
        (doc.instrument_id, doc.title, doc.status, doc.commencement_date,
         doc.repeal_date, doc.superseded_by, doc.jurisdiction, doc.source_url),
    )


def upsert_clause(conn: sqlite3.Connection, clause: Clause) -> None:
    conn.execute(
        """
        INSERT INTO clauses (clause_id, instrument_id, clause_label, clause_order, text)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(clause_id) DO UPDATE SET
            instrument_id=excluded.instrument_id,
            clause_label=excluded.clause_label,
            clause_order=excluded.clause_order,
            text=excluded.text
        """,
        (clause.clause_id, clause.instrument_id, clause.clause_label, clause.clause_order, clause.text),
    )


def get_document(conn: sqlite3.Connection, instrument_id: str) -> Document | None:
    row = conn.execute(
        "SELECT * FROM documents WHERE instrument_id = ?", (instrument_id,)
    ).fetchone()
    if row is None:
        return None
    return Document(**dict(row))


def list_documents(conn: sqlite3.Connection) -> list[Document]:
    rows = conn.execute("SELECT * FROM documents ORDER BY instrument_id").fetchall()
    return [Document(**dict(r)) for r in rows]


def list_clauses(conn: sqlite3.Connection, instrument_id: str | None = None) -> list[Clause]:
    if instrument_id is None:
        rows = conn.execute("SELECT * FROM clauses ORDER BY instrument_id, clause_order").fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM clauses WHERE instrument_id = ? ORDER BY clause_order",
            (instrument_id,),
        ).fetchall()
    return [Clause(**dict(r)) for r in rows]


def follow_supersession(conn: sqlite3.Connection, instrument_id: str, max_hops: int = 8) -> list[str]:
    """Return the chain starting at instrument_id and following superseded_by
    pointers. Stops on null pointer, missing record, or cycle."""
    chain: list[str] = []
    seen: set[str] = set()
    cur = instrument_id
    for _ in range(max_hops):
        if cur in seen:
            chain.append(f"<cycle:{cur}>")
            break
        seen.add(cur)
        chain.append(cur)
        doc = get_document(conn, cur)
        if doc is None or doc.superseded_by is None:
            break
        cur = doc.superseded_by
    return chain


def is_temporally_valid(conn: sqlite3.Connection, instrument_id: str,
                        as_of: date | None = None) -> tuple[bool, str]:
    """Pure registry lookup. NO LLM call. Returns (valid, reason)."""
    as_of = as_of or date.today()
    doc = get_document(conn, instrument_id)
    if doc is None:
        return False, "instrument_not_in_registry"
    if doc.status in ("superseded", "repealed"):
        successor = doc.superseded_by or "<none>"
        return False, f"status={doc.status}, superseded_by={successor}"
    if doc.repeal_date and doc.repeal_date <= as_of.isoformat():
        return False, f"repealed_on={doc.repeal_date}"
    if doc.commencement_date and doc.commencement_date > as_of.isoformat():
        return False, f"not_yet_in_force, commencement={doc.commencement_date}"
    return True, "in_force"
