"""Standalone Critic Agent verdict accuracy. The master prompt names
this the single most important validation. We run the Critic in
isolation against a labelled set of 30 chunks (15 from superseded docs,
15 from in-force docs) and report precision / recall / F1 on the
TEMPORAL_INVALID flag.

Because the Critic is a pure SQLite lookup against the registry, this
eval is fundamentally testing the registry's manual annotations rather
than any model behaviour. That's the intended design property:
supersession verdicts are grounded in metadata, not in a model's prior."""
from __future__ import annotations

from dataclasses import dataclass

from evaluation.config import REGISTRY_DB
from evaluation.registry import connect, list_clauses
from systems.agentic import _critic_verdict_registry_only
from systems.base import RetrievedChunk


# Hand-picked clause labels: 15 from superseded docs, 15 from in-force docs.
# Each entry is (instrument_id, clause_label_substring, expected_TEMPORAL_INVALID).
LABEL_SET: list[tuple[str, str, bool]] = [
    # --- Superseded (15) ---
    ("EU_DPD_1995_46",  "Article 1",  True),
    ("EU_DPD_1995_46",  "Article 7",  True),
    ("EU_DPD_1995_46",  "Article 12", True),
    ("EU_DPD_1995_46",  "Article 25", True),
    ("EU_NIS_2016_1148","Article 1",  True),
    ("EU_NIS_2016_1148","Article 5",  True),
    ("EU_NIS_2016_1148","Article 14", True),
    ("EU_NIS_2016_1148","Article 16", True),
    ("EU_AIA_PROP_2021","Article 1",  True),
    ("EU_AIA_PROP_2021","Article 6",  True),
    ("EU_AIA_PROP_2021","Article 10", True),
    ("EU_AIA_PROP_2021","Article 43", True),
    ("EU_AIA_PROP_2021","Annex III",  True),
    ("ISO_IEC_27001_2013", "Summary", True),
    ("EU_DPD_1995_46",  "Article 18", True),
    # --- In force (15) ---
    ("EU_GDPR_2016_679", "Article 1",  False),
    ("EU_GDPR_2016_679", "Article 6",  False),
    ("EU_GDPR_2016_679", "Article 33", False),
    ("EU_GDPR_2016_679", "Article 35", False),
    ("EU_NIS2_2022_2555","Article 1",  False),
    ("EU_NIS2_2022_2555","Article 21", False),
    ("EU_NIS2_2022_2555","Article 23", False),
    ("EU_AIA_REG_2024_1689","Article 1",  False),
    ("EU_AIA_REG_2024_1689","Article 5",  False),
    ("EU_AIA_REG_2024_1689","Article 9",  False),
    ("EU_AIA_REG_2024_1689","Article 10", False),
    ("EU_AIA_REG_2024_1689","Annex III", False),
    ("EU_CRA_2024_2847", "Article 1",  False),
    ("ISO_IEC_27001_2022", "Summary",  False),
    ("ISO_IEC_42001_2023", "Summary",  False),
]


@dataclass
class CriticEvalResult:
    n: int
    precision: float
    recall: float
    f1: float
    confusion: dict[str, int]
    misclassified: list[dict]


def _resolve_chunk(conn, instrument_id: str, label_sub: str) -> RetrievedChunk | None:
    """Find the first clause matching the label-substring for the given
    instrument. Returns a RetrievedChunk that the Critic can consume."""
    rows = list_clauses(conn, instrument_id)
    for c in rows:
        if c.clause_label.lower().startswith(label_sub.lower()):
            return RetrievedChunk(
                clause_id=c.clause_id, instrument_id=c.instrument_id,
                clause_label=c.clause_label, text=c.text, score=1.0, metadata={},
            )
    return None


def run_critic_eval() -> CriticEvalResult:
    chunks: list[RetrievedChunk] = []
    labels: list[bool] = []
    with connect(REGISTRY_DB) as conn:
        for iid, lbl, expected in LABEL_SET:
            ch = _resolve_chunk(conn, iid, lbl)
            if ch is None:
                raise ValueError(f"could not resolve {iid}/{lbl}")
            chunks.append(ch)
            labels.append(expected)

    verdict_chunks = _critic_verdict_registry_only(chunks)
    predicted = [bool(c.rejected) for c in verdict_chunks]

    tp = sum(1 for p, e in zip(predicted, labels) if p and e)
    fp = sum(1 for p, e in zip(predicted, labels) if p and not e)
    fn = sum(1 for p, e in zip(predicted, labels) if not p and e)
    tn = sum(1 for p, e in zip(predicted, labels) if not p and not e)

    precision = tp / (tp + fp) if (tp + fp) > 0 else float("nan")
    recall    = tp / (tp + fn) if (tp + fn) > 0 else float("nan")
    f1        = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else float("nan")

    misclassified = []
    for ch, exp, pred in zip(verdict_chunks, labels, predicted):
        if exp != pred:
            misclassified.append({
                "instrument_id": ch.instrument_id, "clause_label": ch.clause_label,
                "expected_TEMPORAL_INVALID": exp, "predicted_TEMPORAL_INVALID": pred,
                "rejection_reason": ch.rejection_reason,
            })

    return CriticEvalResult(
        n=len(chunks), precision=precision, recall=recall, f1=f1,
        confusion={"tp": tp, "fp": fp, "fn": fn, "tn": tn},
        misclassified=misclassified,
    )
