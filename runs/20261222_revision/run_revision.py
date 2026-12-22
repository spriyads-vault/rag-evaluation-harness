"""Revision experiments for the Discover Cities major revision.

Runs on the author's machine against the unchanged harness code. Never writes
to results/ or to the original chroma_db / corpus_metadata.sqlite: both are
copied to WORK first and the copies are used.

Configs (all generate with claude-haiku-4-5 at temperature 0, like the baselines):
  agentic_haiku_loop1   full proposed framework, loop limit 1, baseline generator
  dense_registry_filter Dense RAG + the same registry check, no agents, no loop
  corrupt_10 / 20 / 30  agentic_haiku_loop1 with 1, 2, 3 of the 10 registry
                        instruments given the wrong status (seeded choice)

Usage: python run_revision.py REPO WORK OUTDIR [config ...]
"""
from __future__ import annotations

import asyncio
import json
import random
import shutil
import sqlite3
import sys
import time
from pathlib import Path

REPO, WORK, OUT = (Path(a) for a in sys.argv[1:4])
WANT = sys.argv[4:] or ["agentic_haiku_loop1", "dense_registry_filter",
                        "corrupt_10", "corrupt_20", "corrupt_30"]
sys.path.insert(0, str(REPO))

HAIKU = "claude-haiku-4-5"
COST_CAP = 10.0          # USD, for this script only
SEED = 20260512

# --- copies of the index and registry, so the originals are never touched ---
chroma_copy = WORK / "chroma_db"
if not chroma_copy.exists():
    shutil.copytree(REPO / "chroma_db", chroma_copy)
reg_orig = WORK / "registry_original.sqlite"
if not reg_orig.exists():
    shutil.copy2(REPO / "corpus_metadata.sqlite", reg_orig)

import evaluation.config as cfg  # noqa: E402
cfg.CHROMA_DIR = chroma_copy
cfg.REGISTRY_DB = reg_orig

import systems.base as base      # noqa: E402
import systems.dense as dense    # noqa: E402
import systems.agentic as agentic  # noqa: E402
from evaluation.runner import _approx_cost_usd  # noqa: E402,F401
from systems.base import (QueryResult, _Stopwatch, detect_abstention,  # noqa: E402
                          extract_cited_instruments, format_context, load_probes)

dense.CHROMA_DIR = chroma_copy
agentic.CHROMA_DIR = chroma_copy


class _Temp0:
    """Wrap an Anthropic client so every call runs at temperature 0."""
    def __init__(self, client):
        self._c = client
        self.messages = self

    def create(self, **kw):
        kw.setdefault("temperature", 0.0)
        return self._c.messages.create(**kw)


def _haiku_client():
    return _Temp0(base.make_anthropic_client())


class AgenticHaiku(agentic.AgenticSystem):
    """Proposed framework, unchanged graph, generator swapped to Haiku at temp 0."""
    def __init__(self, registry: Path, max_loop: int = 1):
        self._registry = registry
        super().__init__(max_loop=max_loop)

    def _client_lazy(self):
        if self._client is None:
            self._client = _haiku_client()
        return self._client

    def query(self, probe):
        agentic.GENERATOR_HEAVY = HAIKU
        agentic.REGISTRY_DB = self._registry
        return super().query(probe)


class DenseRegistryFilter(dense.DenseSystem):
    """Dense RAG plus the Critic's registry lookup as a plain filter. No graph, no loop."""
    name = "dense_registry_filter"

    def query(self, probe):
        sw = _Stopwatch()
        chunks = self.retrieve(probe.query)
        agentic.REGISTRY_DB = reg_orig
        chunks = agentic._critic_verdict_registry_only(chunks)
        context = format_context(chunks)  # rejected chunks are skipped here
        if not context.strip():
            answer = "I do not have sufficient context to answer this question."
            in_tok = out_tok = 0
        else:
            msg = self._client_lazy().messages.create(
                model=HAIKU, max_tokens=512, temperature=0.0,
                system=base.PLAIN_ANSWER_INSTRUCTIONS,
                messages=[{"role": "user",
                           "content": f"Question: {probe.query}\n\nContext:\n{context}"}])
            answer = msg.content[0].text if msg.content else ""
            in_tok, out_tok = msg.usage.input_tokens, msg.usage.output_tokens
        abstained, reason = detect_abstention(answer)
        return QueryResult(
            probe_id=probe.probe_id, system_name=self.name, answer=answer,
            retrieved_docs=chunks, cited_instrument_ids=extract_cited_instruments(answer, chunks),
            latency_s=sw.stop(), input_tokens=in_tok, output_tokens=out_tok,
            total_tokens=in_tok + out_tok, abstained=abstained, abstention_reason=reason,
            audit_log=[{"event": "dense_registry_filter",
                        "rejected": [c.clause_id for c in chunks if c.rejected]}])


def corrupted_registry(level: int) -> tuple[Path, list[dict]]:
    """Copy the registry and give `level` of the 10 instruments the wrong status.
    Superseded or repealed instruments become in force (traps get through);
    in-force instruments become superseded (valid law is wrongly rejected).
    The order is a seeded shuffle, so level 2 contains level 1's change."""
    path = WORK / f"registry_corrupt_{level}.sqlite"
    shutil.copy2(reg_orig, path)
    con = sqlite3.connect(path)
    ids = [r[0] for r in con.execute("SELECT instrument_id FROM documents ORDER BY instrument_id")]
    order = ids[:]
    random.Random(SEED).shuffle(order)
    changes = []
    con.execute("PRAGMA foreign_keys = OFF")
    for iid in order[:level]:
        status, = con.execute("SELECT status FROM documents WHERE instrument_id=?", (iid,)).fetchone()
        if status in ("superseded", "repealed"):
            con.execute("UPDATE documents SET status='in_force', repeal_date=NULL, superseded_by=NULL "
                        "WHERE instrument_id=?", (iid,))
            new = "in_force"
        else:
            con.execute("UPDATE documents SET status='superseded' WHERE instrument_id=?", (iid,))
            new = "superseded"
        changes.append({"instrument_id": iid, "true_status": status, "corrupted_status": new})
    con.commit()
    con.close()
    return path, changes


async def run_config(name, system, probes, out_path, ledger, conc=4):
    sem, lock = asyncio.Semaphore(conc), asyncio.Lock()
    if out_path.exists():
        out_path.unlink()

    async def one(p):
        async with sem:
            if ledger["cost"] > COST_CAP:
                return
            try:
                r = await asyncio.to_thread(system.query, p)
                r.system_name = name
                line = json.dumps(base.asdict(r) if hasattr(base, "asdict") else r.__dict__, default=str)
                ledger["cost"] += r.input_tokens / 1e6 * 1.0 + r.output_tokens / 1e6 * 5.0
            except Exception as e:  # keep going, record the failure like the original runner
                line = json.dumps({"probe_id": p.probe_id, "system_name": name,
                                   "error": repr(e), "abstained": False})
            async with lock:
                with out_path.open("a") as f:
                    f.write(line + "\n")
    await asyncio.gather(*(one(p) for p in probes))


def main():
    from dataclasses import asdict
    base.asdict = asdict
    OUT.mkdir(parents=True, exist_ok=True)
    probes = load_probes(REPO / "probes.jsonl")
    ledger = {"cost": 0.0}
    meta = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "generator": HAIKU,
            "temperature": 0.0, "configs": {}}
    for name in WANT:
        t0 = time.time()
        if name == "agentic_haiku_loop1":
            system = AgenticHaiku(reg_orig, max_loop=1)
        elif name == "dense_registry_filter":
            system = DenseRegistryFilter()
        elif name.startswith("corrupt_"):
            level = {"corrupt_10": 1, "corrupt_20": 2, "corrupt_30": 3}[name]
            path, changes = corrupted_registry(level)
            meta["configs"].setdefault(name, {})["registry_changes"] = changes
            system = AgenticHaiku(path, max_loop=1)
        else:
            raise SystemExit(f"unknown config {name}")
        asyncio.run(run_config(name, system, probes, OUT / f"{name}.jsonl", ledger))
        meta["configs"].setdefault(name, {})["seconds"] = round(time.time() - t0)
        meta["approx_cost_usd"] = round(ledger["cost"], 2)
        (OUT / "meta.json").write_text(json.dumps(meta, indent=1))
        print(f"{name}: done in {time.time() - t0:.0f}s, running cost ${ledger['cost']:.2f}", flush=True)


if __name__ == "__main__":
    main()
