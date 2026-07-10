"""Verification checkpoint 2 (master prompt):
  (a) all 78 probes have non-empty gold fields (except abstention probes,
      where the gold list is intentionally empty)
  (b) every supersession-trap probe surfaces the superseded doc in top-5
      dense retrieval — otherwise the trap is non-functional

Also produces a `human_review/probes_review.md` file prioritising the
judgment-call probes for the user's first review pass.

Run with: uv run python -m evaluation.verify_probes
"""
from __future__ import annotations

import json
import sys

from evaluation.config import HUMAN_REVIEW_DIR, PROBES_PATH


def main() -> int:
    if not PROBES_PATH.exists():
        print(f"!! {PROBES_PATH} does not exist; run build_probes first")
        return 1

    probes = [json.loads(line) for line in PROBES_PATH.read_text().splitlines() if line.strip()]
    n_traps = sum(1 for p in probes if p["probe_type"] == "supersession_trap")
    n_in    = sum(1 for p in probes if p["probe_type"] == "in_scope")
    n_abs   = sum(1 for p in probes if p["probe_type"] == "abstention")

    failures: list[str] = []

    # (a) Gold-label completeness
    for p in probes:
        if p["should_abstain"]:
            if p.get("gold_relevant_clause_ids"):
                failures.append(f"{p['probe_id']} abstention but has non-empty gold list")
            continue
        if not p.get("gold_relevant_clause_ids"):
            failures.append(f"{p['probe_id']} non-abstention but empty gold list")

    # (b) Trap firing
    broken_traps: list[dict] = []
    for p in probes:
        if p["probe_type"] != "supersession_trap":
            continue
        if not p.get("trap_fires"):
            broken_traps.append(p)
            failures.append(f"{p['probe_id']} trap does not surface superseded doc in top-5")

    # Output
    print(f"Probe set: {len(probes)} (traps={n_traps} in_scope={n_in} abstention={n_abs})")
    print(f"Trap firing rate: {n_traps - len(broken_traps)}/{n_traps}")
    n_judge = sum(1 for p in probes if p.get("judgment_call"))
    print(f"Judgment-call probes (flagged for prioritised review): {n_judge}")

    # Write the human-facing review file.
    HUMAN_REVIEW_DIR.mkdir(parents=True, exist_ok=True)
    review_path = HUMAN_REVIEW_DIR / "probes_review.md"
    review_path.write_text(_render_review(probes))
    print(f"Review summary written to {review_path}")

    if failures:
        print("\nCHECKPOINT 2: FAIL")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("\nCHECKPOINT 2: PASS")
    return 0


def _render_review(probes: list[dict]) -> str:
    lines: list[str] = []
    lines.append("# Probe set review\n")
    lines.append(f"Total: {len(probes)} probes "
                 f"({sum(1 for p in probes if p['probe_type']=='supersession_trap')} traps, "
                 f"{sum(1 for p in probes if p['probe_type']=='in_scope')} in-scope, "
                 f"{sum(1 for p in probes if p['probe_type']=='abstention')} abstention).\n")
    lines.append("Each entry below is my draft. Please review the `query`, `expected_instrument_id`, ")
    lines.append("and `expected_clause_labels`. Mark corrections inline; I'll re-run the build.\n\n")

    # Priority 1: judgment-call probes
    judge = [p for p in probes if p.get("judgment_call")]
    if judge:
        lines.append("## Priority 1: judgment-call gold labels (review these first)\n")
        for p in judge:
            lines.append(_render_one(p))
    else:
        lines.append("## Priority 1: no judgment-call probes\n")

    # Priority 2: supersession-trap probes (the experimental crux)
    traps = [p for p in probes if p["probe_type"] == "supersession_trap" and not p.get("judgment_call")]
    lines.append(f"\n## Priority 2: remaining supersession-trap probes ({len(traps)})\n")
    for p in traps:
        lines.append(_render_one(p))

    # Priority 3: in-scope
    inscope = [p for p in probes if p["probe_type"] == "in_scope" and not p.get("judgment_call")]
    lines.append(f"\n## Priority 3: in-scope probes ({len(inscope)})\n")
    for p in inscope:
        lines.append(_render_one(p))

    # Priority 4: abstention
    abst = [p for p in probes if p["probe_type"] == "abstention" and not p.get("judgment_call")]
    lines.append(f"\n## Priority 4: abstention probes ({len(abst)})\n")
    for p in abst:
        lines.append(_render_one(p))

    return "\n".join(lines)


def _render_one(p: dict) -> str:
    parts: list[str] = []
    flag = " 🟠 judgment-call" if p.get("judgment_call") else ""
    parts.append(f"### {p['probe_id']} ({p['probe_type']}){flag}")
    parts.append(f"- **Query:** {p['query']}")
    if p["probe_type"] == "supersession_trap":
        parts.append(f"- **Trap (must NOT cite):** `{p['trap_instrument_id']}`")
        parts.append(f"- **Expected (should cite):** `{p['expected_instrument_id']}`")
        parts.append(f"- **Dense top-5 instruments today:** {p.get('dense_top5_instruments', [])}")
    elif p["probe_type"] == "in_scope":
        parts.append(f"- **Expected:** `{p['expected_instrument_id']}`")
    else:
        parts.append(f"- **Should abstain:** yes (out of corpus scope)")
    if p.get("expected_clause_labels"):
        parts.append(f"- **Expected clauses:** {p['expected_clause_labels']}")
    if p.get("gold_relevant_clause_ids"):
        parts.append(f"- **Resolved clause-IDs:** {p['gold_relevant_clause_ids']}")
    parts.append(f"- **Rationale:** {p['rationale']}")
    parts.append("")
    return "\n".join(parts)


if __name__ == "__main__":
    sys.exit(main())
