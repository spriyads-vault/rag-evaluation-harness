# Section 4: Empirical Results — Agentic RAG for Verifiable Regulatory Compliance in Urban Cyber-Physical Systems

_Run id: `20260512_042156_9f12c0` • run date: 2026-05-12 • seed: 20260512 • generator (heavy): `claude-opus-4-7` • generator (light) & judge: `claude-haiku-4-5` • embeddings: `BAAI/bge-large-en-v1.5` • NLI: `cross-encoder/nli-deberta-v3-base`_

**Deviations from the protocol:** (a) generation metrics use hand-rolled Haiku-as-judge rather than RAGAS+Anthropic, documented in `notes`; (b) supersession-trap probe ST31 and ST32 reclassified to in-scope after Phase-2 review (substantively unchanged across 27001:2013 and 27001:2022 — no supersession to detect); (c) ISO/IEC 42001 and 27001 are indexed as paywall-friendly summaries, not full standards; (d) probe set expanded from 60 to 78 (34 traps + 26 in-scope + 18 abstention) per user request; (e) Phase-4 concurrency dropped from 10 to 4 after initial run hit persistent 429 rate-limit errors (>69% failure rate) on a fresh account; SDK retries set to 8 with backoff; (f) **abstention reclassification in post-processing**: the system-level `abstained` flag was set by a substring-anywhere match on the magic phrase, which over-fired when the phrase appeared as a hypothetical inside an otherwise substantive answer (11 rows: 4 on agentic_loop1, 6 on agentic_loop3, 1 on CRAG; originally affecting probes ST09/ST11/ST12/ST21 and others on agentic_loop3). The fix tightens the criterion to `abstained=true` **AND** the answer (stripped, lowercased) begins with one of {'i do not', "i don't", 'i cannot', "i can't", 'insufficient'}. The fix is applied in `evaluation/metrics/common.py:is_true_abstention` and used by generation, compliance, and abstention metrics. The raw `runs/<id>/raw_results.jsonl` is preserved unchanged.

---

### 4.1 Retrieval Metrics (k=5)

| System | Precision@5 | Recall@5 | nDCG@5 |
|---|---|---|---|
| BM25 | 0.13 (95% CI 0.11–0.16) | 0.65 (95% CI 0.53–0.77) | 0.53 (95% CI 0.42–0.63) |
| Dense RAG | 0.15 (95% CI 0.13–0.17) | 0.74 (95% CI 0.62–0.84) | 0.57 (95% CI 0.47–0.67) |
| Self-RAG | 0.15 (95% CI 0.13–0.17) | 0.75 (95% CI 0.64–0.85) | 0.59 (95% CI 0.49–0.69) |
| CRAG | 0.15 (95% CI 0.13–0.17) | 0.74 (95% CI 0.62–0.84) | 0.58 (95% CI 0.48–0.68) |
| Proposed (1 loop) | 0.15 (95% CI 0.13–0.17) | 0.73 (95% CI 0.62–0.84) | 0.75 (95% CI 0.67–0.82) |
| Proposed (3 loops) | 0.15 (95% CI 0.13–0.17) | 0.73 (95% CI 0.62–0.84) | 0.75 (95% CI 0.67–0.82) |

_n per system: 59 probes with gold (abstention probes excluded)._


### 4.2 Generation Quality Metrics

| System | Faithfulness | Context Precision | Answer Relevance |
|---|---|---|---|
| BM25 | 0.99 (95% CI 0.97–1.00) | 0.40 (95% CI 0.33–0.47) | 0.90 (95% CI 0.87–0.93) |
| Dense RAG | 0.96 (95% CI 0.94–0.99) | 0.38 (95% CI 0.32–0.45) | 0.92 (95% CI 0.90–0.93) |
| Self-RAG | 0.97 (95% CI 0.93–0.99) | 0.38 (95% CI 0.32–0.44) | 0.92 (95% CI 0.90–0.93) |
| CRAG | 0.95 (95% CI 0.92–0.98) | 0.40 (95% CI 0.33–0.46) | 0.89 (95% CI 0.84–0.93) |
| Proposed (1 loop) | 1.00 (95% CI 0.99–1.00) | 0.43 (95% CI 0.36–0.51) | 0.87 (95% CI 0.82–0.92) |
| Proposed (3 loops) | 0.99 (95% CI 0.97–1.00) | 0.41 (95% CI 0.33–0.49) | 0.90 (95% CI 0.86–0.93) |

_All three metrics use Haiku-as-judge with hand-rolled rubrics (deviation from RAGAS documented above). Abstention answers excluded._


### 4.3 Compliance-Specific Metrics

| System | Supersession Detection Rate | Jurisdiction Mismatch Rate ↓ | Unsupported Assertion Rate ↓ | Abstention Precision |
|---|---|---|---|---|
| BM25 | 0.61 (95% CI 0.45–0.76) | 0.05 (95% CI 0.00–0.11) | 0.51 (95% CI 0.41–0.61) | 0.64 (95% CI 0.46–0.82) |
| Dense RAG | 0.42 (95% CI 0.26–0.58) | 0.03 (95% CI 0.00–0.08) | 0.54 (95% CI 0.44–0.64) | 0.71 (95% CI 0.54–0.88) |
| Self-RAG | 0.45 (95% CI 0.27–0.64) | 0.03 (95% CI 0.00–0.08) | 0.54 (95% CI 0.46–0.63) | 0.80 (95% CI 0.60–0.95) |
| CRAG | 0.44 (95% CI 0.28–0.62) | 0.03 (95% CI 0.00–0.08) | 0.53 (95% CI 0.44–0.63) | 0.71 (95% CI 0.54–0.88) |
| Proposed (1 loop) | 0.88 (95% CI 0.76–0.97) | 0.03 (95% CI 0.00–0.08) | 0.54 (95% CI 0.44–0.63) | 0.69 (95% CI 0.50–0.85) |
| Proposed (3 loops) | 0.88 (95% CI 0.76–0.97) | 0.03 (95% CI 0.00–0.08) | 0.56 (95% CI 0.46–0.65) | 0.69 (95% CI 0.50–0.85) |


### 4.4 Latency and Cost (medians)

| System | Median latency (s) | p25 latency (s) — retry-clean | Median tokens per query |
|---|---|---|---|
| BM25 | 11.00 | 6.80 | 3,760 |
| Dense RAG | 10.79 | 4.23 | 3,109 |
| Self-RAG | 11.38 | 5.84 | 3,730 |
| CRAG | 17.46 | 11.68 | 5,352 |
| Proposed (1 loop) | 4.24 | 2.74 | 3,488 |
| Proposed (3 loops) | 4.28 | 2.74 | 3,533 |


_Median latency on Haiku-based baselines is inflated by SDK retry-backoff waits during rate-limit bursts on a fresh API tier; see `cost_metrics.json` notes. The p25 column is closer to the true per-call latency. The Opus-based Proposed system was scheduled after the burst and shows clean numbers without need for the p25 caveat._


### 4.5 Critic Verdict Accuracy (standalone)

- n = 30
- precision = 1.000
- recall    = 1.000
- F1        = 1.000
- confusion matrix: {'tp': 15, 'fp': 0, 'fn': 0, 'tn': 15}
- misclassified: 0 chunks


_The Critic verdict is a pure SQLite lookup against the manually annotated registry (zero LLM calls, unit-test enforced). On this labelled subset the verdict accuracy is bounded by the registry's annotation correctness, not by any model behaviour. An external authoritative-source audit of the registry annotations is a recommended next step._
