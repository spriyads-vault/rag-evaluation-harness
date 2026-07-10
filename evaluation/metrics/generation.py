"""Generation metrics: Faithfulness, Context Precision, Answer Relevance.

We hand-roll all three with Claude Haiku as judge (deviation from RAGAS
documented in `notes`). Rationale: RAGAS + Anthropic wrapper requires
maintaining a custom LangChain `BaseChatModel` subclass, which is
brittle. The hand-rolled versions ask Haiku for a 0/1 verdict on each
unit (claim or chunk) and aggregate.

  Faithfulness     : fraction of claims in the answer that are entailed
                     by the retrieved context.
  Context Precision: fraction of retrieved chunks that are actually
                     relevant to the question.
  Answer Relevance : LLM judges how directly the answer addresses the
                     question on a 0..1 scale (single judgment per probe).

Concurrency: we use asyncio + AsyncAnthropic with a Semaphore(4) to keep
under the rate-limit budget. Without concurrency the serial path needs
~45 min on the full set; with cap=4 it lands in ~12 min.
"""
from __future__ import annotations

import asyncio
import json
import re

from evaluation.config import GENERATOR_LIGHT, require_api_key
from evaluation.metrics.common import bootstrap_ci, by_system, is_true_abstention


JUDGE_FAITHFULNESS = """You are evaluating whether a candidate answer's
claims are supported by the provided context. Reply with a JSON array of
booleans, one per claim, in order. No prose."""

JUDGE_CONTEXT_PRECISION = """You are evaluating whether each retrieved
passage is actually relevant to the question. Reply with a JSON array of
booleans, one per passage, in order. No prose."""

JUDGE_ANSWER_RELEVANCE = """You are evaluating how directly an answer
addresses the question. Reply with a JSON object {"score": float} where
the score is between 0.0 (unrelated) and 1.0 (fully on-topic and
sufficient). No prose."""


def _split_claims(answer: str) -> list[str]:
    cleaned = re.sub(r"\[[^\]]+\]", "", answer)
    parts = re.split(r"(?<=[.!?])\s+", cleaned.strip())
    return [p.strip() for p in parts if len(p.strip()) > 20]


def _retrieved_chunks(result: dict) -> list[dict]:
    return [d for d in (result.get("retrieved_docs") or []) if not d.get("rejected", False)]


async def _judge_bools_async(client, system: str, user: str) -> list[bool]:
    msg = await client.messages.create(
        model=GENERATOR_LIGHT, max_tokens=200, temperature=0.0,
        system=system, messages=[{"role": "user", "content": user}],
    )
    text = msg.content[0].text if msg.content else ""
    m = re.search(r"\[[^\]]*\]", text)
    if not m:
        return []
    try:
        arr = json.loads(m.group(0))
        return [bool(x) for x in arr]
    except Exception:
        return []


async def _judge_score_async(client, system: str, user: str) -> float:
    msg = await client.messages.create(
        model=GENERATOR_LIGHT, max_tokens=80, temperature=0.0,
        system=system, messages=[{"role": "user", "content": user}],
    )
    text = msg.content[0].text if msg.content else ""
    m = re.search(r"\{[^\}]*\}", text, flags=re.S)
    if not m:
        return float("nan")
    try:
        d = json.loads(m.group(0))
        return float(d.get("score", float("nan")))
    except Exception:
        return float("nan")


async def _judge_one_result(sem: asyncio.Semaphore, client, r: dict) -> dict:
    """Compute the three metrics for a single row. Returns
    {faithfulness, context_precision, answer_relevance} or skip flags."""
    answer = r.get("answer", "")
    chunks = _retrieved_chunks(r)
    if not answer or not chunks:
        return {}

    async with sem:
        # Faithfulness
        claims = _split_claims(answer)
        faith = None
        if claims:
            user = ("Question: " + r.get("query", "") + "\n\n"
                    "Context:\n" +
                    "\n\n---\n\n".join(f"[{c['instrument_id']} {c['clause_label']}]\n{c['text']}"
                                        for c in chunks) +
                    "\n\nClaims to judge:\n" +
                    "\n".join(f"{i+1}. {c}" for i, c in enumerate(claims)))
            try:
                bools = await _judge_bools_async(client, JUDGE_FAITHFULNESS, user)
                if bools and len(bools) == len(claims):
                    faith = sum(bools) / len(bools)
            except Exception:
                pass

        # Context Precision
        user = ("Question: " + r.get("query", "") + "\n\n"
                "Passages to judge:\n" +
                "\n".join(f"{i+1}. [{c['instrument_id']} {c['clause_label']}]\n{c['text'][:600]}"
                          for i, c in enumerate(chunks)))
        cprec = None
        try:
            bools = await _judge_bools_async(client, JUDGE_CONTEXT_PRECISION, user)
            if bools and len(bools) == len(chunks):
                cprec = sum(bools) / len(bools)
        except Exception:
            pass

        # Answer Relevance
        user = (f"Question: {r.get('query','')}\nAnswer: {answer}")
        rel = None
        try:
            rel = await _judge_score_async(client, JUDGE_ANSWER_RELEVANCE, user)
            if rel != rel:
                rel = None
        except Exception:
            pass

    return {"faithfulness": faith, "context_precision": cprec, "answer_relevance": rel}


async def _run_async(rows: list[dict], concurrency: int = 4) -> dict:
    from anthropic import AsyncAnthropic
    client = AsyncAnthropic(api_key=require_api_key(), max_retries=8, timeout=120.0)
    sem = asyncio.Semaphore(concurrency)

    # Group rows by system, but flatten for scheduling.
    work: list[tuple[str, dict]] = []
    for sys_name, sys_rows in by_system(rows).items():
        for r in sys_rows:
            if is_true_abstention(r):
                continue
            r2 = {**r, "query": r.get("query") or _query_for_probe(r["probe_id"])}
            work.append((sys_name, r2))

    tasks = [asyncio.create_task(_judge_one_result(sem, client, r))
             for (_, r) in work]
    results = await asyncio.gather(*tasks)

    per_system: dict[str, dict[str, list[float]]] = {}
    for (sys_name, _), m in zip(work, results):
        bucket = per_system.setdefault(sys_name, {"faithfulness": [], "context_precision": [], "answer_relevance": []})
        for k, v in m.items():
            if v is not None:
                bucket[k].append(float(v))

    out: dict[str, dict] = {}
    for sys_name, b in per_system.items():
        fm, fc = bootstrap_ci(b["faithfulness"])
        cm, cc = bootstrap_ci(b["context_precision"])
        rm, rc = bootstrap_ci(b["answer_relevance"])
        out[sys_name] = {
            "faithfulness":      {"n": len(b["faithfulness"]),      "mean": fm, "ci95": fc},
            "context_precision": {"n": len(b["context_precision"]), "mean": cm, "ci95": cc},
            "answer_relevance":  {"n": len(b["answer_relevance"]),  "mean": rm, "ci95": rc},
        }
    return out


_PROBE_CACHE: dict[str, str] | None = None


def _query_for_probe(probe_id: str) -> str:
    """Look up the original probe query by id (results rows store query
    only sometimes; this is a fallback)."""
    global _PROBE_CACHE
    if _PROBE_CACHE is None:
        from systems.base import load_probes
        _PROBE_CACHE = {p.probe_id: p.query for p in load_probes()}
    return _PROBE_CACHE.get(probe_id, "")


def compute_generation_metrics(rows: list[dict]) -> dict:
    """Public entry: runs the async judge loop and returns per-system mean
    and 95% bootstrap CI."""
    return asyncio.run(_run_async(rows, concurrency=4))
