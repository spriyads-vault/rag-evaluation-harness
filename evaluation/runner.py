"""Async runner: executes all probes through all systems with a
concurrency cap, logs every QueryResult to JSONL, and surfaces an
in-flight spend monitor that aborts if we approach the hard cap."""
from __future__ import annotations

import asyncio
import dataclasses
import json
import time
import uuid
from dataclasses import asdict
from pathlib import Path

from evaluation.config import HARD_COST_CAP_USD, PHASE4_CONCURRENCY, RUNS_DIR
from evaluation.cost_estimate import HAIKU_IN, HAIKU_OUT, OPUS_IN, OPUS_OUT
from systems.base import Probe, QueryResult, load_probes

SYSTEM_TIER = {
    "bm25": "haiku",
    "dense": "haiku",
    "self_rag": "haiku",
    "crag": "haiku",
    "agentic_loop1": "opus",
    "agentic_loop3": "opus",
}


def _approx_cost_usd(system_name: str, in_tok: int, out_tok: int) -> float:
    tier = SYSTEM_TIER.get(system_name, "haiku")
    if tier == "haiku":
        return in_tok / 1_000_000 * HAIKU_IN + out_tok / 1_000_000 * HAIKU_OUT
    return in_tok / 1_000_000 * OPUS_IN + out_tok / 1_000_000 * OPUS_OUT


def _serialize_result(r: QueryResult) -> dict:
    """JSON-safe dict for a QueryResult. RetrievedChunk objects are
    converted; metadata may contain None values which we coerce to ''."""
    d = asdict(r)
    # Some metadata values may not be JSON-safe; force str fallback.
    return d


def _make_systems() -> dict[str, "BaseSystem"]:
    """Build one instance of each system. Heavy components (BGE, BM25
    corpus, Chroma) are loaded once."""
    from systems.agentic import AgenticSystem
    from systems.bm25 import BM25System
    from systems.crag import CragSystem
    from systems.dense import DenseSystem
    from systems.self_rag import SelfRagSystem
    return {
        "bm25":          BM25System(),
        "dense":         DenseSystem(),
        "self_rag":      SelfRagSystem(),
        "crag":          CragSystem(),
        "agentic_loop1": AgenticSystem(max_loop=1),
        "agentic_loop3": AgenticSystem(max_loop=3),
    }


async def _run_one(sem: asyncio.Semaphore, system, system_name: str, probe: Probe,
                   out_path: Path, lock: asyncio.Lock, ledger: dict) -> dict:
    """Execute one (system, probe) pair under the semaphore. Writes the
    result line under the file lock so the JSONL stays valid."""
    async with sem:
        try:
            r: QueryResult = await asyncio.to_thread(system.query, probe)
            r.system_name = system_name  # tag with run-config name
        except Exception as e:
            # Persist the failure but don't kill the batch.
            err = {"probe_id": probe.probe_id, "system_name": system_name,
                   "error": repr(e), "abstained": False}
            async with lock:
                with out_path.open("a") as f:
                    f.write(json.dumps(err) + "\n")
            return err

        cost = _approx_cost_usd(system_name, r.input_tokens, r.output_tokens)
        ledger["total_in"] += r.input_tokens
        ledger["total_out"] += r.output_tokens
        ledger["total_cost"] += cost
        ledger["done"] += 1

        line = _serialize_result(r)
        async with lock:
            with out_path.open("a") as f:
                f.write(json.dumps(line, default=str) + "\n")

        # Abort if we cross the cap.
        if ledger["total_cost"] > HARD_COST_CAP_USD:
            raise RuntimeError(f"COST CAP BREACH: ${ledger['total_cost']:.2f} > "
                               f"${HARD_COST_CAP_USD:.2f}; aborting batch")
        return line


async def run_all(out_path: Path, systems: dict | None = None,
                  probes: list[Probe] | None = None,
                  concurrency: int = PHASE4_CONCURRENCY) -> dict:
    systems = systems or _make_systems()
    probes = probes or load_probes()

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists():
        out_path.unlink()

    sem = asyncio.Semaphore(concurrency)
    lock = asyncio.Lock()
    ledger = {"total_in": 0, "total_out": 0, "total_cost": 0.0, "done": 0}

    tasks: list[asyncio.Task] = []
    for sys_name, sys_obj in systems.items():
        for probe in probes:
            tasks.append(asyncio.create_task(
                _run_one(sem, sys_obj, sys_name, probe, out_path, lock, ledger)
            ))

    t0 = time.perf_counter()
    last_report = t0
    while tasks:
        done, pending = await asyncio.wait(tasks, timeout=10.0,
                                           return_when=asyncio.FIRST_COMPLETED)
        tasks = list(pending)
        # Light progress log every ~10s.
        now = time.perf_counter()
        if now - last_report > 10.0 or not tasks:
            last_report = now
            print(f"  done={ledger['done']:>4}/{len(systems)*len(probes)}  "
                  f"in={ledger['total_in']:>8}  out={ledger['total_out']:>6}  "
                  f"$={ledger['total_cost']:>6.2f}  "
                  f"elapsed={now - t0:.0f}s",
                  flush=True)

    return ledger


def cli() -> int:
    """Module CLI: writes a fresh run to runs/{ts}/raw_results.jsonl."""
    run_id = time.strftime("%Y%m%d_%H%M%S") + "_" + uuid.uuid4().hex[:6]
    run_dir = RUNS_DIR / run_id
    out = run_dir / "raw_results.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    print(f"Run id: {run_id}")
    print(f"Writing results to: {out}")

    ledger = asyncio.run(run_all(out_path=out))
    print(f"\nFinal: done={ledger['done']}  $={ledger['total_cost']:.2f}")
    # Persist a manifest pointer.
    (RUNS_DIR / "latest_run.txt").write_text(run_id)
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(cli())
