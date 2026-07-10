"""Final entry point: `python -m evaluation.run` produces the six output
files in results/. Composes:

  1. Cost estimate + hard-cap gate
  2. Execute all 78 × 6 = 468 queries (asyncio, concurrency 10)
  3. Compute retrieval / generation / compliance / cost / critic metrics
  4. Emit the six results files

If a `--reuse-run RUN_ID` flag is supplied, the runner step is skipped
and the named run is reused for metrics + report. Useful for iterating
on metric definitions without re-paying for the LLM."""
from __future__ import annotations

import argparse
import asyncio
import sys
import time
import uuid
from pathlib import Path

from evaluation.config import RUNS_DIR
from evaluation.cost_estimate import main as cost_main
from evaluation.results_writer import write_all
from evaluation.runner import run_all


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--reuse-run", help="Reuse an existing run id instead of executing.")
    parser.add_argument("--skip-cost-gate", action="store_true",
                        help="Skip the pre-run cost estimate (already approved).")
    args = parser.parse_args()

    if not args.reuse_run:
        if not args.skip_cost_gate:
            rc = cost_main()
            if rc != 0:
                print("Cost gate failed; aborting.")
                return rc
        run_id = time.strftime("%Y%m%d_%H%M%S") + "_" + uuid.uuid4().hex[:6]
        run_dir = RUNS_DIR / run_id
        out = run_dir / "raw_results.jsonl"
        out.parent.mkdir(parents=True, exist_ok=True)
        print(f"Run id: {run_id}")
        ledger = asyncio.run(run_all(out_path=out))
        print(f"Run complete. ${ledger['total_cost']:.2f} spent across "
              f"{ledger['done']} successful executions.")
        (RUNS_DIR / "latest_run.txt").write_text(run_id)
    else:
        run_id = args.reuse_run

    print("\nWriting results files…")
    write_all(run_id=run_id)
    print("\nDone. Files in results/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
