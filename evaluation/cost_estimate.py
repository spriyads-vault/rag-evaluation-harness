"""Pre-Phase-4 cost estimate. Breaks the run into phases, applies the
per-call token measurements from the Phase-3 smoke test, and prints a
projection with a $75 hard-cap check.

Run with: uv run python -m evaluation.cost_estimate
"""
from __future__ import annotations

import sys

from evaluation.config import HARD_COST_CAP_USD

# Pricing (USD per 1M tokens) — published Anthropic rates at this writing.
HAIKU_IN = 1.00
HAIKU_OUT = 5.00
OPUS_IN = 15.00
OPUS_OUT = 75.00

# Per-call token measurements from the Phase 3 smoke test on ST29.
# These are upper-end because ISO summaries are short; we add a margin.
MARGIN = 1.15

PER_PROBE_SYSTEMS = [
    # (name, model_tier, avg_input_tokens, avg_output_tokens, calls_per_probe)
    ("bm25",                 "haiku",  3100,    90,   1),
    ("dense",                "haiku",  6100,   200,   1),
    ("self_rag",             "haiku",  6300,   450,   1),
    ("crag",                 "haiku", 12200,   270,   1),   # eval + gen (and 0 or 1 rewrite)
    ("agentic_loop1",        "opus",   8500,   100,   1),
    ("agentic_loop3",        "opus",  10000,   120,   1),   # mostly 1-iter in practice
]

N_PROBES = 78

# RAGAS / hand-rolled generation metrics:
# 3 metrics * 6 system runs * 78 probes = 1404 judge calls (Haiku).
# Each judge call ~1500 in / 200 out.
RAGAS_CALLS = 3 * 6 * N_PROBES
RAGAS_IN = 1500
RAGAS_OUT = 200

# Critic standalone eval: zero LLM cost (pure SQLite lookup).
# But the LABELLING of 30 chunks may itself use Haiku helper to draft
# expected verdicts — we account for it at trivial cost.
CRITIC_DRAFT_CALLS = 30
CRITIC_DRAFT_IN = 800
CRITIC_DRAFT_OUT = 60


def _price(model: str, in_tok: int, out_tok: int) -> float:
    if model == "haiku":
        return in_tok / 1_000_000 * HAIKU_IN + out_tok / 1_000_000 * HAIKU_OUT
    if model == "opus":
        return in_tok / 1_000_000 * OPUS_IN + out_tok / 1_000_000 * OPUS_OUT
    raise ValueError(model)


def main() -> int:
    print(f"Cost estimate for Phase 4 (n_probes={N_PROBES}, margin={MARGIN}x)")
    print("=" * 72)

    print("\n[Phase 4a] System runs")
    print(f"{'system':<22} {'tier':<6} {'in_tok':>8} {'out_tok':>8} {'$/probe':>10} {'$ total':>10}")
    runs_total = 0.0
    for name, tier, ti, to, _ in PER_PROBE_SYSTEMS:
        per = _price(tier, int(ti * MARGIN), int(to * MARGIN))
        tot = per * N_PROBES
        runs_total += tot
        print(f"{name:<22} {tier:<6} {ti:>8} {to:>8} {per:>10.4f} {tot:>10.2f}")
    print(f"{'subtotal':<46} {runs_total:>10.2f}")

    print("\n[Phase 4b] Generation metrics (LLM-as-judge, Haiku)")
    judge_per = _price("haiku", int(RAGAS_IN * MARGIN), int(RAGAS_OUT * MARGIN))
    judge_tot = judge_per * RAGAS_CALLS
    print(f"  {RAGAS_CALLS:>5} judge calls × $/call={judge_per:.4f} = ${judge_tot:.2f}")

    print("\n[Phase 4c] Critic standalone eval")
    critic_per = _price("haiku", int(CRITIC_DRAFT_IN * MARGIN), int(CRITIC_DRAFT_OUT * MARGIN))
    critic_tot = critic_per * CRITIC_DRAFT_CALLS
    print(f"  registry lookups: $0.00")
    print(f"  optional Haiku helper to draft expected verdicts: {CRITIC_DRAFT_CALLS} × ${critic_per:.4f} = ${critic_tot:.2f}")

    grand = runs_total + judge_tot + critic_tot
    print("\n" + "=" * 72)
    print(f"GRAND TOTAL ESTIMATE (Phase 4 only):  ${grand:.2f}")
    print(f"HARD CAP:                              ${HARD_COST_CAP_USD:.2f}")
    print(f"Headroom:                              ${HARD_COST_CAP_USD - grand:.2f}")

    if grand > HARD_COST_CAP_USD:
        print("\nABORT: pre-run estimate exceeds $75 hard cap.")
        return 2

    # Phase 1 already spent ~$0.41 on synthetic generation. Phase 2 was free.
    print("\nNote: Phase 1 (synthetic artefacts) already spent ~$0.41.")
    print("Note: Phase 2 (probe drafting) used no API.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
