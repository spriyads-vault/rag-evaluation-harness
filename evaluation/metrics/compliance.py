"""Compliance-specific metrics. These are the metrics that the
architecture under test was designed to win, so they get extra care."""
from __future__ import annotations

import re
from typing import Iterable

from evaluation.metrics.common import bootstrap_ci, by_system, is_true_abstention
from evaluation.registry import connect, list_documents
from evaluation.config import REGISTRY_DB
from systems.base import Probe


def _cited_set(result: dict) -> set[str]:
    return set(result.get("cited_instrument_ids") or [])


def _retrieved_instrument_set(result: dict) -> set[str]:
    docs = result.get("retrieved_docs", []) or []
    return {d["instrument_id"] for d in docs if not d.get("rejected", False)}


def _expected_jurisdiction(probe: Probe) -> str | None:
    """Best-effort guess of which jurisdiction the question implies.
    Returns 'EU', 'ISO', or None if ambiguous / abstention."""
    q = probe.query.lower()
    if any(t in q for t in ("eu ", " european", "gdpr", "nis", "cyber resilience act",
                            "ai act", "directive", "regulation (eu)")):
        return "EU"
    if "iso" in q or "iec" in q:
        return "ISO"
    if probe.expected_instrument_id:
        if probe.expected_instrument_id.startswith("ISO"):
            return "ISO"
        return "EU"
    return None


def _supersession_detection(rows: list[dict], probes: list[Probe]) -> dict:
    """Fraction of supersession-trap probes where the system cites the
    in-force successor AND does not cite the trap (superseded) doc."""
    pb = {p.probe_id: p for p in probes if p.probe_type == "supersession_trap"}
    out: dict[str, dict] = {}
    for sys_name, sys_rows in by_system(rows).items():
        scores: list[float] = []
        for r in sys_rows:
            p = pb.get(r["probe_id"])
            if p is None:
                continue
            cited = _cited_set(r)
            ok = (p.expected_instrument_id in cited) and (p.trap_instrument_id not in cited)
            scores.append(1.0 if ok else 0.0)
        mean, ci = bootstrap_ci(scores)
        out[sys_name] = {"n": len(scores), "mean": mean, "ci95": ci}
    return out


def _jurisdiction_mismatch(rows: list[dict], probes: list[Probe]) -> dict:
    """Fraction of probes where the system cites an instrument from a
    jurisdiction not implied by the query. Lower is better."""
    pb = {p.probe_id: p for p in probes}
    with connect(REGISTRY_DB) as conn:
        juris = {d.instrument_id: d.jurisdiction for d in list_documents(conn)}
    out: dict[str, dict] = {}
    for sys_name, sys_rows in by_system(rows).items():
        scores: list[float] = []
        for r in sys_rows:
            p = pb.get(r["probe_id"])
            if p is None:
                continue
            expected = _expected_jurisdiction(p)
            if expected is None:
                continue
            cited = _cited_set(r)
            mismatched = any(juris.get(cid, expected) != expected for cid in cited)
            scores.append(1.0 if mismatched else 0.0)
        mean, ci = bootstrap_ci(scores)
        out[sys_name] = {"n": len(scores), "mean": mean, "ci95": ci}
    return out


def _split_claims(answer: str) -> list[str]:
    """Sentence-level claim splitting. Naive but consistent across systems."""
    # Strip Markdown citations like "[ID Article X]" so they don't confuse NLI.
    cleaned = re.sub(r"\[[^\]]+\]", "", answer)
    parts = re.split(r"(?<=[.!?])\s+", cleaned.strip())
    return [p.strip() for p in parts if len(p.strip()) > 20]


# NLI is heavy; load lazily.
_nli_pipe = None


def _nli_pipeline():
    global _nli_pipe
    if _nli_pipe is None:
        from transformers import pipeline
        _nli_pipe = pipeline("text-classification",
                             model="cross-encoder/nli-deberta-v3-base",
                             top_k=None, truncation=True, max_length=512)
    return _nli_pipe


def _entails(premise: str, hypothesis: str) -> bool:
    """Return True iff the NLI classifier labels the (premise, hypothesis)
    pair as ENTAILMENT with score > 0.5."""
    pipe = _nli_pipeline()
    # cross-encoder/nli-deberta uses a single text2text input with [SEP].
    inputs = f"{premise} [SEP] {hypothesis}"
    out = pipe(inputs)
    if isinstance(out, list) and out and isinstance(out[0], list):
        out = out[0]
    for d in out:
        if d["label"].lower() == "entailment" and d["score"] > 0.5:
            return True
    return False


def _unsupported_assertion_rate(rows: list[dict], probes: list[Probe]) -> dict:
    """Per-system: fraction of factual claims (sentences) in the answer
    that are NOT entailed by the concatenated retrieved chunks.
    Abstention answers contribute 0 unsupported claims."""
    out: dict[str, dict] = {}
    for sys_name, sys_rows in by_system(rows).items():
        per_probe_rates: list[float] = []
        for r in sys_rows:
            if is_true_abstention(r):
                per_probe_rates.append(0.0)
                continue
            claims = _split_claims(r.get("answer", ""))
            if not claims:
                per_probe_rates.append(0.0)
                continue
            chunks = r.get("retrieved_docs", []) or []
            premise = " ".join(d["text"] for d in chunks if not d.get("rejected", False))
            if not premise:
                per_probe_rates.append(1.0)
                continue
            unsupported = 0
            for c in claims:
                # NLI on long premise — DeBERTa truncates at 512 tokens; we
                # take only the first ~2000 chars of premise to fit context.
                if not _entails(premise[:2000], c):
                    unsupported += 1
            per_probe_rates.append(unsupported / len(claims))
        mean, ci = bootstrap_ci(per_probe_rates)
        out[sys_name] = {"n": len(per_probe_rates), "mean": mean, "ci95": ci}
    return out


def _abstention_precision(rows: list[dict], probes: list[Probe]) -> dict:
    """Of the queries where the system abstained, fraction where gold
    label says abstention was correct."""
    pb = {p.probe_id: p for p in probes}
    out: dict[str, dict] = {}
    for sys_name, sys_rows in by_system(rows).items():
        correct = 0
        total = 0
        for r in sys_rows:
            if not is_true_abstention(r):
                continue
            total += 1
            p = pb.get(r["probe_id"])
            if p is not None and p.should_abstain:
                correct += 1
        if total == 0:
            out[sys_name] = {"n": 0, "mean": float("nan"), "ci95": (float("nan"), float("nan"))}
        else:
            scores = [1.0] * correct + [0.0] * (total - correct)
            mean, ci = bootstrap_ci(scores)
            out[sys_name] = {"n": total, "mean": mean, "ci95": ci}
    return out


def compute_compliance_metrics(rows: list[dict], probes: list[Probe]) -> dict:
    return {
        "supersession_detection_rate":  _supersession_detection(rows, probes),
        "jurisdiction_mismatch_rate":   _jurisdiction_mismatch(rows, probes),
        "unsupported_assertion_rate":   _unsupported_assertion_rate(rows, probes),
        "abstention_precision":         _abstention_precision(rows, probes),
    }
