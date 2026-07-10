# Agentic Retrieval-Augmented Generation for Verifiable Regulatory Compliance in Urban Cyber-Physical Systems

Evaluation harness for a **verification-first Agentic RAG** framework that produces auditable regulatory compliance answers for Urban Cyber-Physical Systems (UCPS). The evaluated corpus is the **regulatory layer of smart-city digital infrastructure**: the EU AI Act (urban biometric surveillance and public-service AI), GDPR (citizen data in smart-city platforms), the NIS2 Directive (urban essential-service operators), the Cyber Resilience Act (connected urban devices), and the ISO/IEC 27001 / 42001 management-system standards.

**Visual results report:** [`docs/evaluation_report.html`](docs/evaluation_report.html)

## The problem

Similarity-based RAG retrieves superseded regulations because successor instruments preserve substantial linguistic overlap with the versions they replace. A language model then generates fluent but legally incorrect compliance recommendations. For urban infrastructure — water treatment, power substations, building automation, biometric systems in public space — that failure mode is a public-trust and legal-liability problem, not a stylistic one.

## The architecture under test

A three-agent LangGraph workflow founded on the Simplex principle from safety-critical cyber-physical systems: correctness-critical verification is separated from probabilistic generation.

1. **Retrieval Agent** — dense semantic retrieval (BAAI/bge-large-en-v1.5 over Chroma) with clause-level indexing and full regulatory metadata attached to every chunk.
2. **Critic Agent** — *deterministic* verification via SQLite registry lookups (zero LLM calls, unit-test enforced): temporal validity, supersession status, jurisdictional applicability, and compliance scope. Verdicts: `CANDIDATE_VALID`, `TEMPORAL_INVALID`, `JURISDICTION_MISMATCH`.
3. **Formatting Agent** — generates the compliance report exclusively from validated evidence, with citations, decision provenance, and a full JSON audit trail. Bounded re-retrieval and structured abstention prevent unsupported answers.

## Evaluation

- **Corpus:** 9 EU regulatory instruments and international standards (active *and* superseded), clause-level indexed with hand-curated status / supersession / jurisdiction metadata, plus 25 urban digital infrastructure documentation artefacts used as query context.
- **Benchmark:** 78 probes — 34 supersession traps, 26 in-scope, 18 abstention.
- **Baselines:** BM25, Dense RAG, Self-RAG, Corrective RAG (CRAG).
- **Metrics:** retrieval (P@5, R@5, nDCG@5), generation quality (Faithfulness, Context Precision, Answer Relevance), compliance-specific (Supersession Detection, Jurisdiction Mismatch, Unsupported Assertion, Abstention Precision), cost/latency, and standalone Critic verdict accuracy.

### Headline results (run `20260512_042156_9f12c0`)

| Metric | Best baseline | Proposed |
|---|---|---|
| Supersession Detection Rate | 0.61 (BM25) | **0.88** [0.76–0.97] |
| nDCG@5 | 0.59 (Self-RAG) | **0.75** [0.67–0.82] |
| Faithfulness | 0.99 (BM25) | **1.00** [0.99–1.00] |
| Critic verdict F1 (standalone, n=30) | — | **1.000** |

Full tables with 95% bootstrap CIs are in [`results/summary_report.md`](results/summary_report.md). Jurisdiction mismatch rates are uniformly low (0.03–0.05) across all systems on the current single-jurisdiction European corpus; cross-jurisdictional divergence probes are future work.

## Repository layout

```
evaluation/    harness: config, corpus indexing, probe building, runner, metrics
systems/       the five systems: bm25, dense, self_rag, crag, agentic (proposed)
scripts/       corpus acquisition (EUR-Lex, HF model cards, synthetic artefacts)
corpus/        regulatory documents + urban infrastructure artefacts
probes.jsonl   the 78-probe benchmark
results/       metric JSONs + summary report
human_review/  probe-set review notes
tests/         unit tests (Critic determinism enforced here)
```

## Running

```bash
uv sync
cp .env.example .env   # add ANTHROPIC_API_KEY
uv run python -m evaluation.env_check
uv run python -m evaluation.index_corpus
uv run python -m evaluation.run
```

## Status

Empirical results above replace the earlier simulated projections in [`agentic_rag_simulated_evaluation.md`](agentic_rag_simulated_evaluation.md), which is retained for methodological provenance.
