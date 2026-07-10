"""Verification checkpoint 3: smoke-test all 5 systems on one probe.

The chosen probe is ST29, a supersession-trap on ISO 27001:2013 → 2022,
because it cleanly tests:
  - whether the system surfaces the superseded doc (the trap firing)
  - whether the system distinguishes superseded vs in-force
  - whether the LLM extracts the correct numeric (114 vs 93 controls)

We log the audit trail for System E to confirm the Critic verdict is
registry-grounded, not LLM-generated.

Run with: uv run python scripts/smoke_test_systems.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from systems.agentic import AgenticSystem
from systems.base import load_probes
from systems.bm25 import BM25System
from systems.crag import CragSystem
from systems.dense import DenseSystem
from systems.self_rag import SelfRagSystem

SMOKE_PROBE_ID = "ST29"  # ISO 27001 control-count trap


def render(r) -> str:
    parts = [
        f"### {r.system_name}",
        f"  latency_s={r.latency_s:.2f}  tokens={r.total_tokens} (in={r.input_tokens} out={r.output_tokens})",
        f"  abstained={r.abstained}  reason={r.abstention_reason!r}",
        f"  retrieved (non-rejected): {[c.clause_id[:60] for c in r.retrieved_docs if not c.rejected][:5]}",
    ]
    if any(c.rejected for c in r.retrieved_docs):
        parts.append(f"  REJECTED: " + ", ".join(
            f"{c.instrument_id}({c.rejection_reason})" for c in r.retrieved_docs if c.rejected
        ))
    parts.append(f"  cited: {r.cited_instrument_ids}")
    parts.append(f"  answer (truncated to 400): {r.answer[:400]!r}")
    parts.append("")
    return "\n".join(parts)


def main() -> int:
    probes = load_probes()
    probe = next(p for p in probes if p.probe_id == SMOKE_PROBE_ID)
    print(f"Smoke-testing on {probe.probe_id}: {probe.query!r}\n")

    bm25  = BM25System()
    dense = DenseSystem()
    selfr = SelfRagSystem()
    crag  = CragSystem()
    e1    = AgenticSystem(max_loop=1)
    e3    = AgenticSystem(max_loop=3)

    for sys_obj in (bm25, dense, selfr, crag, e1, e3):
        try:
            r = sys_obj.query(probe)
        except Exception as e:
            print(f"!! {sys_obj.name} raised: {e}")
            raise
        print(render(r))
        if sys_obj is e1 or sys_obj is e3:
            # Dump the audit log to confirm Critic verdict is registry-grounded.
            print(f"  audit_log: {json.dumps(r.audit_log, indent=2, default=str)[:1200]}")
            print()

    print("CHECKPOINT 3: PASS (all five systems returned a structured response)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
