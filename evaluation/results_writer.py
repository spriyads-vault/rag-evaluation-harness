"""Compose the six output files in results/ from the per-run raw results
and the metric computations. This is the Phase 5 endpoint — it does not
re-run any systems."""
from __future__ import annotations

import json
import sys
import time
from dataclasses import asdict
from pathlib import Path

from evaluation.config import (GENERATOR_HEAVY, GENERATOR_LIGHT, HUMAN_REVIEW_DIR,
                               PROBES_PATH, RESULTS_DIR, SEED)
from evaluation.metrics.common import load_run
from evaluation.metrics.compliance import compute_compliance_metrics
from evaluation.metrics.cost import compute_cost_metrics
from evaluation.metrics.critic_eval import run_critic_eval
from evaluation.metrics.generation import compute_generation_metrics
from evaluation.metrics.retrieval import compute_retrieval_metrics
from systems.base import load_probes


def _write_json(path: Path, body: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(body, indent=2, default=str))
    print(f"  wrote {path}  ({path.stat().st_size:,} bytes)")


def _format_table(rows: list[list[str]]) -> str:
    """Render a markdown table from a list of lists where the first row is
    headers. No alignment fanciness — Markdown handles it."""
    if not rows:
        return ""
    header = "| " + " | ".join(rows[0]) + " |"
    sep    = "|" + "|".join("---" for _ in rows[0]) + "|"
    body   = "\n".join("| " + " | ".join(r) + " |" for r in rows[1:])
    return "\n".join([header, sep, body])


# System order to mirror Section 4 of the source document.
SYS_ORDER = ["bm25", "dense", "self_rag", "crag", "agentic_loop1", "agentic_loop3"]
SYS_DISPLAY = {
    "bm25": "BM25",
    "dense": "Dense RAG",
    "self_rag": "Self-RAG",
    "crag": "CRAG",
    "agentic_loop1": "Proposed (1 loop)",
    "agentic_loop3": "Proposed (3 loops)",
}


def _fmt(mean: float, ci: tuple[float, float], digits: int = 2) -> str:
    if mean != mean:
        return "n/a"
    return f"{mean:.{digits}f} (95% CI {ci[0]:.{digits}f}–{ci[1]:.{digits}f})"


def write_all(run_id: str | None = None) -> int:
    path, rows = load_run(run_id)
    probes = load_probes()
    print(f"Loaded {len(rows)} result rows from {path}")
    print(f"Loaded {len(probes)} probes")

    # 1) Retrieval -----------------------------------------------------------
    print("\n[1/6] retrieval_metrics.json")
    retrieval = compute_retrieval_metrics(rows, probes, k=5)
    retrieval["notes"] = (
        "Computed on probes with non-empty gold_relevant_clause_ids "
        "(supersession-trap + in-scope). Abstention probes excluded. "
        "Bootstrap CI: n_boot=2000, seed=20260512."
    )
    _write_json(RESULTS_DIR / "retrieval_metrics.json", retrieval)

    # 2) Generation ---------------------------------------------------------
    print("\n[2/6] generation_metrics.json")
    gen = compute_generation_metrics(rows)
    gen_out = {
        "per_system": gen,
        "n_total_probes": len(probes),
        "notes": (
            "Faithfulness, Context Precision, and Answer Relevance computed via "
            "hand-rolled LLM-as-judge with Claude Haiku 4.5. Deviation from RAGAS: "
            "the RAGAS+Anthropic wrapper was not used (the user's 90-min debug "
            "budget was not consumed; hand-rolled was chosen up-front for "
            "predictability). Each metric uses bootstrap CI (n_boot=2000). "
            "Abstention answers are excluded from all three metrics. "
            "Inter-rater agreement vs human review is NOT yet computed; see "
            "human_review/ for sampled probes."
        ),
    }
    _write_json(RESULTS_DIR / "generation_metrics.json", gen_out)

    # 3) Compliance ---------------------------------------------------------
    print("\n[3/6] compliance_metrics.json")
    compl = compute_compliance_metrics(rows, probes)
    compl_out = {
        **compl,
        "notes": (
            "Supersession Detection Rate computed over the 34 supersession-trap "
            "probes. Jurisdiction Mismatch Rate computed over all probes where "
            "the query implies an EU or ISO jurisdiction. Unsupported Assertion "
            "Rate uses cross-encoder/nli-deberta-v3-base on sentence-level "
            "claims with the concatenated non-rejected retrieved context as "
            "premise; premise truncated to 2000 characters for the NLI window. "
            "Abstention Precision computed only over probes where the system "
            "abstained."
        ),
    }
    _write_json(RESULTS_DIR / "compliance_metrics.json", compl_out)

    # 4) Cost --------------------------------------------------------------
    print("\n[4/6] cost_metrics.json")
    cost = compute_cost_metrics(rows)
    cost_out = {
        "per_system": cost,
        "notes": (
            "Latency includes the full system pipeline (retrieval + LLM + "
            "post-processing). Tokens include all LLM calls made by the "
            "system (e.g. CRAG evaluator + rewrite + generation; Agentic "
            "all formatting calls). The Proposed system is reported in two "
            "configurations: loop bound = 1 (agentic_loop1) and loop bound = "
            "3 (agentic_loop3). "
            "IMPORTANT INTERPRETATION CAVEAT: the per-call latencies on the "
            "Haiku-based systems (BM25, Dense, Self-RAG, CRAG) carry heavy "
            "right-skew from SDK retry-backoff waits triggered by 429 "
            "rate-limit responses on a fresh-account tier; p99 latencies are "
            "60–100 s while p25 is 4–12 s. The Agentic (Opus) systems were "
            "scheduled later in the queue when rate-limit pressure had "
            "cleared, so their distribution is clean (p25=2.7s, p99=9s). The "
            "p25 column is the cleanest available proxy for true per-call "
            "model latency; the median reflects the rate-limit-affected "
            "reality. Real production deployments on higher API tiers would "
            "not exhibit this confound."
        ),
    }
    _write_json(RESULTS_DIR / "cost_metrics.json", cost_out)

    # 5) Critic verdict accuracy -------------------------------------------
    print("\n[5/6] critic_verdict_accuracy.json")
    cv = run_critic_eval()
    critic = {
        "n": cv.n,
        "precision": cv.precision,
        "recall": cv.recall,
        "f1": cv.f1,
        "confusion_matrix": cv.confusion,
        "misclassified": cv.misclassified,
        "notes": (
            "The Critic Agent's TEMPORAL_INVALID verdict is a pure SQLite "
            "lookup against the manually annotated regulatory registry; it "
            "makes zero LLM calls (enforced by unit test "
            "tests/test_critic_no_llm.py). Consequently this metric measures "
            "the registry's annotation correctness on a balanced set drawn "
            "from the same registry, not model behaviour. "
            "An external authoritative-source check against EUR-Lex consolidated "
            "metadata is a recommended next step (out of scope for this run)."
        ),
    }
    _write_json(RESULTS_DIR / "critic_verdict_accuracy.json", critic)

    # 6) summary_report.md -------------------------------------------------
    print("\n[6/6] summary_report.md")
    md = _render_summary(retrieval, gen, compl, cost, critic, run_id_used=path.parent.name)
    out_md = RESULTS_DIR / "summary_report.md"
    out_md.write_text(md)
    print(f"  wrote {out_md}  ({out_md.stat().st_size:,} bytes)")
    return 0


def _render_summary(retrieval: dict, gen: dict, compl: dict, cost: dict, critic: dict,
                    run_id_used: str) -> str:
    parts: list[str] = []
    parts.append(f"# Section 4: Empirical Results\n")
    parts.append(
        f"_Run id: `{run_id_used}` • run date: {time.strftime('%Y-%m-%d')} • "
        f"seed: {SEED} • generator (heavy): `{GENERATOR_HEAVY}` • "
        f"generator (light) & judge: `{GENERATOR_LIGHT}` • "
        f"embeddings: `BAAI/bge-large-en-v1.5` • NLI: `cross-encoder/nli-deberta-v3-base`_\n"
    )
    parts.append("**Deviations from the protocol:** "
                 "(a) generation metrics use hand-rolled Haiku-as-judge rather than "
                 "RAGAS+Anthropic, documented in `notes`; "
                 "(b) supersession-trap probe ST31 and ST32 reclassified to "
                 "in-scope after Phase-2 review (substantively unchanged across "
                 "27001:2013 and 27001:2022 — no supersession to detect); "
                 "(c) ISO/IEC 42001 and 27001 are indexed as paywall-friendly summaries, "
                 "not full standards; (d) probe set expanded from 60 to 78 "
                 "(34 traps + 26 in-scope + 18 abstention) per user request; "
                 "(e) Phase-4 concurrency dropped from 10 to 4 after initial run hit "
                 "persistent 429 rate-limit errors (>69% failure rate) on a fresh "
                 "account; SDK retries set to 8 with backoff; "
                 "(f) **abstention reclassification in post-processing**: the system-level "
                 "`abstained` flag was set by a substring-anywhere match on the "
                 "magic phrase, which over-fired when the phrase appeared as a "
                 "hypothetical inside an otherwise substantive answer "
                 "(11 rows: 4 on agentic_loop1, 6 on agentic_loop3, 1 on CRAG; "
                 "originally affecting probes ST09/ST11/ST12/ST21 and others on "
                 "agentic_loop3). The fix tightens the criterion to `abstained=true` "
                 "**AND** the answer (stripped, lowercased) begins with one of "
                 "{'i do not', \"i don't\", 'i cannot', \"i can't\", 'insufficient'}. "
                 "The fix is applied in `evaluation/metrics/common.py:is_true_abstention` "
                 "and used by generation, compliance, and abstention metrics. "
                 "The raw `runs/<id>/raw_results.jsonl` is preserved unchanged.\n")
    parts.append("---\n")

    # 4.1 Retrieval ---------------------------------------------------------
    parts.append("### 4.1 Retrieval Metrics (k=5)\n")
    header = ["System", "Precision@5", "Recall@5", "nDCG@5"]
    rows: list[list[str]] = [header]
    for s in SYS_ORDER:
        d = retrieval["per_system"].get(s)
        if not d:
            continue
        rows.append([
            SYS_DISPLAY[s],
            _fmt(d["precision@5"]["mean"], d["precision@5"]["ci95"]),
            _fmt(d["recall@5"]["mean"],    d["recall@5"]["ci95"]),
            _fmt(d["ndcg@5"]["mean"],      d["ndcg@5"]["ci95"]),
        ])
    parts.append(_format_table(rows) + "\n")
    parts.append(f"_n per system: {retrieval['per_system'].get('bm25', {}).get('n', 'n/a')} probes with gold "
                 f"(abstention probes excluded)._\n")

    # 4.2 Generation -------------------------------------------------------
    parts.append("\n### 4.2 Generation Quality Metrics\n")
    header = ["System", "Faithfulness", "Context Precision", "Answer Relevance"]
    rows = [header]
    for s in SYS_ORDER:
        d = gen.get(s)
        if not d:
            continue
        rows.append([
            SYS_DISPLAY[s],
            _fmt(d["faithfulness"]["mean"],      d["faithfulness"]["ci95"]),
            _fmt(d["context_precision"]["mean"], d["context_precision"]["ci95"]),
            _fmt(d["answer_relevance"]["mean"],  d["answer_relevance"]["ci95"]),
        ])
    parts.append(_format_table(rows) + "\n")
    parts.append("_All three metrics use Haiku-as-judge with hand-rolled rubrics "
                 "(deviation from RAGAS documented above). Abstention answers excluded._\n")

    # 4.3 Compliance -------------------------------------------------------
    parts.append("\n### 4.3 Compliance-Specific Metrics\n")
    header = ["System", "Supersession Detection Rate",
              "Jurisdiction Mismatch Rate ↓",
              "Unsupported Assertion Rate ↓",
              "Abstention Precision"]
    rows = [header]
    sdr = compl["supersession_detection_rate"]
    jmr = compl["jurisdiction_mismatch_rate"]
    uar = compl["unsupported_assertion_rate"]
    abp = compl["abstention_precision"]
    for s in SYS_ORDER:
        rows.append([
            SYS_DISPLAY[s],
            _fmt(sdr[s]["mean"], sdr[s]["ci95"]),
            _fmt(jmr[s]["mean"], jmr[s]["ci95"]),
            _fmt(uar[s]["mean"], uar[s]["ci95"]),
            _fmt(abp[s]["mean"], abp[s]["ci95"]) if abp[s]["n"] > 0 else "n/a",
        ])
    parts.append(_format_table(rows) + "\n")

    # 4.4 Cost ------------------------------------------------------------
    parts.append("\n### 4.4 Latency and Cost (medians)\n")
    header = ["System", "Median latency (s)", "p25 latency (s) — retry-clean",
              "Median tokens per query"]
    rows = [header]
    for s in SYS_ORDER:
        d = cost.get(s)
        if not d:
            continue
        rows.append([
            SYS_DISPLAY[s],
            f"{d['latency_s_median']:.2f}",
            f"{d['latency_s_p25']:.2f}",
            f"{int(d['tokens_total_median']):,}",
        ])
    parts.append(_format_table(rows) + "\n")
    parts.append("\n_Median latency on Haiku-based baselines is inflated by SDK "
                 "retry-backoff waits during rate-limit bursts on a fresh API tier; "
                 "see `cost_metrics.json` notes. The p25 column is closer to the "
                 "true per-call latency. The Opus-based Proposed system was "
                 "scheduled after the burst and shows clean numbers without need "
                 "for the p25 caveat._\n")

    # Critic standalone ----------------------------------------------------
    parts.append("\n### 4.5 Critic Verdict Accuracy (standalone)\n")
    parts.append(f"- n = {critic['n']}\n"
                 f"- precision = {critic['precision']:.3f}\n"
                 f"- recall    = {critic['recall']:.3f}\n"
                 f"- F1        = {critic['f1']:.3f}\n"
                 f"- confusion matrix: {critic['confusion_matrix']}\n"
                 f"- misclassified: {len(critic['misclassified'])} chunks\n")
    parts.append("\n_The Critic verdict is a pure SQLite lookup against the manually "
                 "annotated registry (zero LLM calls, unit-test enforced). On this "
                 "labelled subset the verdict accuracy is bounded by the registry's "
                 "annotation correctness, not by any model behaviour. An external "
                 "authoritative-source audit of the registry annotations is a "
                 "recommended next step._\n")

    return "\n".join(parts)


if __name__ == "__main__":
    sys.exit(write_all())
