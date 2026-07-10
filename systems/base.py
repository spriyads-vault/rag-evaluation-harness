"""Shared types and helpers used by all five systems.

The interface contract:
    BaseSystem.query(probe) -> QueryResult

Every system's query() method must populate every field of QueryResult.
The audit log is free-form per system but should record any internal
decisions that distinguish the system from the others (rejection
rationale, reflection tokens, retrieval-evaluator scores, etc.) so the
empirical analysis can inspect them after the fact.
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from evaluation.config import GENERATOR_HEAVY, GENERATOR_LIGHT, PROBES_PATH


@dataclass
class Probe:
    probe_id: str
    query: str
    probe_type: str
    expected_instrument_id: str | None
    expected_status: str | None
    expected_clause_labels: list[str]
    gold_relevant_clause_ids: list[str]
    should_abstain: bool
    judgment_call: bool
    rationale: str
    trap_instrument_id: str | None = None
    trap_fires: bool | None = None
    dense_top5_instruments: list[str] = field(default_factory=list)


@dataclass
class RetrievedChunk:
    clause_id: str
    instrument_id: str
    clause_label: str
    text: str
    score: float                 # higher is better
    metadata: dict               # raw metadata from chroma/registry
    rejected: bool = False
    rejection_reason: str | None = None


@dataclass
class QueryResult:
    probe_id: str
    system_name: str
    answer: str
    retrieved_docs: list[RetrievedChunk]   # final docs used by the generator
    cited_instrument_ids: list[str]        # extracted from the answer/audit
    latency_s: float
    input_tokens: int
    output_tokens: int
    total_tokens: int
    abstained: bool
    abstention_reason: str | None = None
    audit_log: list[dict[str, Any]] = field(default_factory=list)
    extra: dict[str, Any] = field(default_factory=dict)  # system-specific data


def load_probes(path: Path = PROBES_PATH) -> list[Probe]:
    out: list[Probe] = []
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        out.append(Probe(
            probe_id=d["probe_id"],
            query=d["query"],
            probe_type=d["probe_type"],
            expected_instrument_id=d.get("expected_instrument_id"),
            expected_status=d.get("expected_status"),
            expected_clause_labels=d.get("expected_clause_labels", []),
            gold_relevant_clause_ids=d.get("gold_relevant_clause_ids", []),
            should_abstain=d["should_abstain"],
            judgment_call=d.get("judgment_call", False),
            rationale=d.get("rationale", ""),
            trap_instrument_id=d.get("trap_instrument_id"),
            trap_fires=d.get("trap_fires"),
            dense_top5_instruments=d.get("dense_top5_instruments", []),
        ))
    return out


class _Stopwatch:
    def __init__(self) -> None:
        self.t0 = time.perf_counter()

    def stop(self) -> float:
        return time.perf_counter() - self.t0


def make_anthropic_client():
    """Return an Anthropic SDK client. Importing lazily so unit tests that
    don't hit the API don't need the package.

    The SDK retries 429/overload responses with exponential backoff and
    honours the Retry-After header. We raise max_retries to absorb the
    rate-limit spikes that arise when 10 concurrent workers all queue
    Haiku calls at once."""
    from anthropic import Anthropic
    from evaluation.config import require_api_key
    return Anthropic(api_key=require_api_key(), max_retries=8, timeout=120.0)


# Shared prompts -----------------------------------------------------------

PLAIN_ANSWER_INSTRUCTIONS = """You are answering a regulatory-compliance question.
Use only the context passages provided below to answer. If the context is not
sufficient or relevant, say "I do not have sufficient context to answer this
question" verbatim — do not invent an answer.

When citing, refer to passages by their bracketed `[instrument_id Article X]`
identifier exactly as it appears in the context. Cite every claim you make.

Be concise. Do not pad. 3–8 sentences."""


def format_context(chunks: list[RetrievedChunk]) -> str:
    """Standard context formatting used by all systems. Returns a string
    suitable for the user-message slot of a Claude prompt."""
    parts: list[str] = []
    for ch in chunks:
        if ch.rejected:
            continue
        header = f"[{ch.instrument_id} {ch.clause_label}]"
        parts.append(f"{header}\n{ch.text}")
    return "\n\n---\n\n".join(parts)


def extract_cited_instruments(answer: str, chunks: list[RetrievedChunk]) -> list[str]:
    """Return the set of instrument_ids cited in the answer, by exact
    substring match. Falls back to the instrument_ids of any non-rejected
    chunks if no explicit citations are detected."""
    cited: list[str] = []
    seen: set[str] = set()
    candidates = {ch.instrument_id for ch in chunks if not ch.rejected}
    for iid in candidates:
        if iid in answer and iid not in seen:
            cited.append(iid)
            seen.add(iid)
    return cited


def detect_abstention(answer: str) -> tuple[bool, str | None]:
    """Heuristic abstention detection on a generated answer."""
    needle = "I do not have sufficient context to answer this question"
    if needle in answer:
        return True, "model_explicitly_abstained"
    return False, None


class BaseSystem:
    """Concrete systems subclass this and implement `query()`."""
    name: str = "base"

    def query(self, probe: Probe) -> QueryResult:  # pragma: no cover - abstract
        raise NotImplementedError
