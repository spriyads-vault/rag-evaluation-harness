"""Helpers shared by every metric module: bootstrap CIs, run loading,
filtering by probe type."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from evaluation.config import RUNS_DIR


def load_run(run_id: str | None = None) -> tuple[Path, list[dict]]:
    """Load raw_results.jsonl for the named run, or the most recent."""
    if run_id is None:
        latest = RUNS_DIR / "latest_run.txt"
        if not latest.exists():
            raise FileNotFoundError(f"No run id supplied and {latest} missing")
        run_id = latest.read_text().strip()
    path = RUNS_DIR / run_id / "raw_results.jsonl"
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    return path, rows


def by_system(rows: list[dict]) -> dict[str, list[dict]]:
    """Group rows by system_name, excluding rows whose only payload is an
    error (e.g. rate-limit failures the SDK couldn't recover from)."""
    out: dict[str, list[dict]] = {}
    for r in rows:
        if "error" in r and "retrieved_docs" not in r:
            continue
        out.setdefault(r["system_name"], []).append(r)
    return out


def error_summary(rows: list[dict]) -> dict[str, int]:
    """Count errored rows per system. Used in results_writer notes."""
    out: dict[str, int] = {}
    for r in rows:
        if "error" in r and "retrieved_docs" not in r:
            out[r["system_name"]] = out.get(r["system_name"], 0) + 1
    return out


_ABSTENTION_PREFIXES = ("i do not", "i don't", "i cannot", "i can't", "insufficient")


def is_true_abstention(row: dict) -> bool:
    """Post-processing correction for mis-flagged abstentions.

    The system-level `abstained` flag was set by a substring-anywhere
    match on the magic phrase, which over-fires when the magic phrase
    appears as a hypothetical or quoted clause inside an otherwise
    substantive answer (e.g. ST09/ST11/ST12/ST21 on agentic_loop3).

    Authoritative rule (per user feedback): a row is a true abstention
    iff `abstained=True` AND the answer, with whitespace stripped, begins
    (case-insensitive) with one of: 'I do not', "I don't", 'I cannot',
    "I can't", or 'insufficient'. Otherwise treat as a normal answer.

    The raw data is preserved unchanged; this lives in metrics aggregation."""
    if not row.get("abstained"):
        return False
    ans = (row.get("answer") or "").lstrip().lower()
    return any(ans.startswith(p) for p in _ABSTENTION_PREFIXES)


def bootstrap_ci(values: list[float], n_boot: int = 2000, alpha: float = 0.05,
                 seed: int = 20260512) -> tuple[float, tuple[float, float]]:
    """Return (mean, (lo, hi)) for a 1 - alpha bootstrap CI."""
    arr = np.asarray(values, dtype=float)
    if len(arr) == 0:
        return float("nan"), (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    n = len(arr)
    means = np.empty(n_boot)
    for i in range(n_boot):
        sample = arr[rng.integers(0, n, n)]
        means[i] = sample.mean()
    lo = float(np.percentile(means, 100 * alpha / 2))
    hi = float(np.percentile(means, 100 * (1 - alpha / 2)))
    return float(arr.mean()), (lo, hi)
