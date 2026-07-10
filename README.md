# Agentic Retrieval-Augmented Generation for Verifiable Regulatory Compliance in Urban Cyber-Physical Systems

**Sathiska Priyad · Gayathri Karthick**
Department of Computer Science and Data Science, York St John University, London, UK

This repository contains the complete evaluation harness, corpus, benchmark, and results for the paper. It implements a **verification-first Agentic RAG** framework that validates regulatory evidence — temporal validity, supersession status, jurisdictional applicability — through **deterministic registry lookups before language-model generation**, and benchmarks it against four retrieval baselines on the regulatory layer of smart-city digital infrastructure.

📊 **Visual results report:** [`docs/evaluation_report.html`](docs/evaluation_report.html) — every figure cross-referenced to the paper's tables.

---

## Motivation

Urban Cyber-Physical Systems — water treatment, power substations, building automation, biometric systems in public space, citizen data platforms — operate under regulations that are amended, replaced, and withdrawn while the systems keep running. Successor regulations preserve substantial linguistic overlap with the instruments they replace, so similarity-based RAG retrieves superseded law with high confidence and a language model generates fluent but legally incorrect compliance recommendations.

## Architecture

Three coordinated agents (LangGraph), founded on the Simplex principle from safety-critical cyber-physical systems: correctness-critical verification is separated from probabilistic generation.

| Agent | Nature | Role |
|---|---|---|
| **Retrieval Agent** | probabilistic | Dense semantic search (`BAAI/bge-large-en-v1.5` over Chroma), clause-level index, registry metadata attached to every chunk |
| **Critic Agent** | **deterministic** | SQLite registry lookups — temporal validity, supersession chain, jurisdiction. Zero LLM calls (unit-test enforced). Verdicts: `CANDIDATE_VALID` / `TEMPORAL_INVALID` / `JURISDICTION_MISMATCH` |
| **Formatting Agent** | probabilistic | Generates only from validated evidence, with citations, decision provenance, and a JSON audit trail per query |

Bounded re-retrieval (max 3 iterations) and structured abstention prevent unsupported compliance answers.

## Evaluation setup

- **Regulatory corpus** (paper Table 2): 9 EU instruments and international standards — EU AI Act (2021 proposal *and* 2024 regulation), Data Protection Directive 95/46/EC *and* GDPR, NIS *and* NIS2, Cyber Resilience Act, ISO/IEC 27001:2013/2022, ISO/IEC 42001:2023 — indexed at clause level with hand-curated status, supersession, and jurisdiction metadata. Superseded instruments are kept deliberately: they are the trap.
- **Context artefacts:** 25 urban digital infrastructure documents (AI system cards, DPIAs, industrial-control security descriptions, connected-device SBOMs).
- **Benchmark** (paper §5.1): 78 probes — 34 supersession traps, 26 in-scope, 18 abstention.
- **Baselines:** BM25, Dense RAG, Self-RAG, Corrective RAG (CRAG).

## Results

Run `20260512_042156_9f12c0` · 95% bootstrap confidence intervals · full tables in [`results/summary_report.md`](results/summary_report.md).

| Metric | Paper ref | Best baseline | Proposed |
|---|---|---|---|
| Supersession Detection Rate | Table 4 | 0.61 [0.45–0.76] (BM25) | **0.88 [0.76–0.97]** |
| nDCG@5 | Table 5 | 0.59 [0.49–0.69] (Self-RAG) | **0.75 [0.67–0.82]** |
| Faithfulness | Table 6 | 0.99 [0.97–1.00] (BM25) | **1.00 [0.99–1.00]** |
| Median tokens / query | Table 7 | 3,109 (Dense RAG) | 3,488 (vs CRAG 5,352) |
| Critic verdict F1 (standalone, n = 30) | Table 3 | — | **1.000** |

The lower confidence bound of the proposed system's supersession detection (0.76) clears the upper bound of every baseline. Jurisdiction mismatch rates are uniformly low (0.03–0.05) across all systems on the single-jurisdiction European corpus — the spatial axis is an architectural capability, with cross-jurisdictional divergence probes named as future work. Latency comparisons are conditions-dependent (baseline medians were retry-inflated); the durable efficiency claim is token cost.

## Repository layout

```
evaluation/        harness: config, corpus indexing, probe building, runner, metrics
  metrics/         retrieval, generation, compliance, cost, critic_eval
systems/           the five systems: bm25, dense, self_rag, crag, agentic (proposed)
scripts/           corpus acquisition (EUR-Lex fetcher, HF model cards, synthetic artefacts)
corpus/            regulatory documents + urban infrastructure artefacts
probes.jsonl       the 78-probe benchmark with gold labels
results/           metric JSONs + summary report (paper Tables 3-7)
docs/              visual results report + publication figures (docs/figures/)
human_review/      probe-set review notes
tests/             unit tests (Critic zero-LLM determinism enforced here)
```

## Reproducing the evaluation

```bash
uv sync
cp .env.example .env            # add your ANTHROPIC_API_KEY
uv run python -m evaluation.env_check      # verify environment
uv run python -m evaluation.index_corpus   # build registry + Chroma index
uv run python -m evaluation.verify_corpus  # checkpoint 1
uv run python -m evaluation.verify_probes  # checkpoint 2
uv run python -m evaluation.run            # full 78 x 6 evaluation -> results/
```

Publication figures regenerate from the results JSONs:

```bash
uv run --no-project --with matplotlib --with python-docx \
  python docs/figures/make_corrected_figures.py
```

## Citation

```bibtex
@article{priyad2026agentic,
  title   = {Agentic Retrieval-Augmented Generation for Verifiable Regulatory
             Compliance in Urban Cyber-Physical Systems},
  author  = {Priyad, Sathiska and Karthick, Gayathri},
  year    = {2026},
  note    = {York St John University}
}
```
