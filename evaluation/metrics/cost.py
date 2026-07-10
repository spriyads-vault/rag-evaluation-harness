"""Cost / latency metrics. Median latency and median tokens per query
per system."""
from __future__ import annotations

import numpy as np

from evaluation.metrics.common import bootstrap_ci, by_system


def compute_cost_metrics(rows: list[dict]) -> dict:
    out: dict[str, dict] = {}
    for sys_name, sys_rows in by_system(rows).items():
        latencies = sorted(float(r.get("latency_s", 0.0)) for r in sys_rows if "latency_s" in r)
        in_toks   = [int(r.get("input_tokens", 0)) for r in sys_rows]
        out_toks  = [int(r.get("output_tokens", 0)) for r in sys_rows]
        total_t   = [int(r.get("total_tokens", 0)) for r in sys_rows]

        def pct(p: float) -> float:
            if not latencies:
                return float("nan")
            i = max(0, min(len(latencies) - 1, int(len(latencies) * p)))
            return float(latencies[i])

        out[sys_name] = {
            "n": len(sys_rows),
            # Median is influenced by SDK retry-backoff tails when rate
            # limits kick in. p25 is closer to a clean model-latency
            # reading because most retries land in the p75+ region.
            "latency_s_median": float(np.median(latencies)) if latencies else float("nan"),
            "latency_s_p25":    pct(0.25),
            "latency_s_p75":    pct(0.75),
            "latency_s_p99":    pct(0.99),
            "latency_s_mean":   float(np.mean(latencies)) if latencies else float("nan"),
            "tokens_total_median": float(np.median(total_t)),
            "tokens_input_median": float(np.median(in_toks)),
            "tokens_output_median": float(np.median(out_toks)),
        }
    return out
