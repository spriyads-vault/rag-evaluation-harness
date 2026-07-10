"""Retrieval metrics: Precision@K, Recall@K, nDCG@K with bootstrap CIs.

Only computed on probes that have a non-empty gold relevant clause set
(i.e. supersession-trap and in_scope probes; abstention probes are
excluded because they have no gold)."""
from __future__ import annotations

from typing import Iterable

import numpy as np
from sklearn.metrics import ndcg_score

from systems.base import Probe, load_probes
from evaluation.metrics.common import bootstrap_ci, by_system


def _retrieved_ids(result: dict, k: int) -> list[str]:
    """Take the top-k retrieved (non-rejected) clause_ids in order."""
    docs = result.get("retrieved_docs", []) or []
    valid = [d for d in docs if not d.get("rejected", False)]
    return [d["clause_id"] for d in valid[:k]]


def precision_at_k(retrieved: list[str], gold: list[str], k: int) -> float:
    if not retrieved:
        return 0.0
    top_k = retrieved[:k]
    rel = sum(1 for cid in top_k if cid in gold)
    return rel / k


def recall_at_k(retrieved: list[str], gold: list[str], k: int) -> float:
    if not gold:
        return float("nan")
    top_k = retrieved[:k]
    rel = sum(1 for cid in top_k if cid in gold)
    return rel / len(gold)


def ndcg_at_k(retrieved: list[str], gold: list[str], k: int) -> float:
    """Use sklearn's ndcg_score. Build y_true (binary relevance) and
    y_score (descending positional scores) over the union of retrieved
    and gold ids — sklearn requires the same length for true and score."""
    if not gold:
        return float("nan")
    union = retrieved[:k] + [cid for cid in gold if cid not in retrieved[:k]]
    if not union:
        return 0.0
    y_true = [1.0 if cid in gold else 0.0 for cid in union]
    y_score = []
    for cid in union:
        if cid in retrieved[:k]:
            rank = retrieved[:k].index(cid)
            y_score.append(float(k - rank))   # k=5 -> 5,4,3,2,1
        else:
            y_score.append(0.0)
    try:
        return float(ndcg_score([y_true], [y_score], k=k))
    except Exception:
        return 0.0


def compute_retrieval_metrics(rows: list[dict], probes: list[Probe],
                              k: int = 5) -> dict:
    """Returns a structure compatible with retrieval_metrics.json."""
    probes_by_id = {p.probe_id: p for p in probes}
    out: dict = {"k": k, "per_system": {}}
    for sys_name, sys_rows in by_system(rows).items():
        precisions: list[float] = []
        recalls: list[float] = []
        ndcgs: list[float] = []
        n_used = 0
        n_skipped = 0
        for r in sys_rows:
            p = probes_by_id.get(r["probe_id"])
            if p is None:
                n_skipped += 1
                continue
            if not p.gold_relevant_clause_ids:
                # abstention probe: excluded from retrieval metrics
                n_skipped += 1
                continue
            retrieved = _retrieved_ids(r, k)
            precisions.append(precision_at_k(retrieved, p.gold_relevant_clause_ids, k))
            recalls.append(recall_at_k(retrieved, p.gold_relevant_clause_ids, k))
            ndcgs.append(ndcg_at_k(retrieved, p.gold_relevant_clause_ids, k))
            n_used += 1
        pm, pci = bootstrap_ci(precisions)
        rm, rci = bootstrap_ci(recalls)
        nm, nci = bootstrap_ci(ndcgs)
        out["per_system"][sys_name] = {
            "n": n_used,
            "n_skipped": n_skipped,
            f"precision@{k}":   {"mean": pm, "ci95": pci},
            f"recall@{k}":      {"mean": rm, "ci95": rci},
            f"ndcg@{k}":        {"mean": nm, "ci95": nci},
        }
    return out
