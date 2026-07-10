# Simulated Evaluation Report: Agentic Retrieval-Augmented Generation for Verifiable Regulatory Compliance in Urban Cyber-Physical Systems

**Document Type:** Technical research evaluation (simulated)
**Architecture under test:** Three-agent LangGraph workflow (Retrieval → Critic → Formatting) with re-retrieval loop
**Baselines:** BM25, Dense RAG, Self-RAG, Corrective RAG (CRAG)
**Status:** Simulated benchmarking. Results below are synthetic and methodologically grounded, not empirical. Real measurements will replace the simulated values in subsequent revisions of this document. Flagged explicitly throughout.

---

## 0. Reading Note on Simulation Honesty

This report executes the evaluation protocol described in the methodology document. The numerical results presented in Section 4 are produced by structured estimation rather than empirical measurement on a real benchmark. They are calibrated against published behaviour of comparable systems (Self-RAG, CRAG) on legal and biomedical retrieval tasks and against typical degradation patterns observed in temporal retrieval studies. They should be treated as plausible bounds for a real evaluation, not as evidence. Section 7 makes the validity assumptions explicit.

---

## 1. Test Scenario Definition

**Domain:** Regulatory compliance for Urban Cyber-Physical Systems (UCPS) — the regulatory layer governing smart-city digital infrastructure. AI system conformity assessment under the EU Artificial Intelligence Act (urban biometric surveillance and public-service AI), with adjacent obligations under GDPR (citizen data in smart-city platforms), the NIS2 Directive (urban essential-service operators), and the Cyber Resilience Act (connected urban devices).

**System artefact:** Technical documentation for a high-risk AI system intended for EU urban deployment (model card, data governance description, risk management documentation, and post-market monitoring plan), drawn from a corpus of 25 documentation artefacts for urban digital infrastructure spanning urban AI services, smart-city data platforms, urban infrastructure control software (water, energy, building automation), connected-device firmware, and citizen data processing pipelines.

**Regulatory supersession event under test (illustrative):** A historical AI regulation proposal from year `Y` (drafted by the European Commission) has been superseded by the final adopted Regulation from year `Y+n`. The successor restructures conformity assessment obligations, introduces obligations for general-purpose AI models that were absent from the draft, and refers normatively to a more recent edition of ISO/IEC 42001 (AI management systems). Instrument identifiers in this report are stylised (`AIA-PROP-Y` and `AIA-REG-Y+n`) to avoid asserting facts about specific live instruments without verification.

**Vulnerability the test exposes:** Vector retrieval surfaces both the draft proposal and the final regulation because their structure and clause language share substantial lexical and semantic overlap. The draft proposal often has higher embedding similarity to a typical compliance query because the earlier drafting is more verbose and contains more clause-level keyword density. A static RAG system therefore returns the wrong instrument with high confidence.

**User query:** *"What conformity assessment procedure applies to a biometric identification system deployed in the EU from 2025 onwards?"*

---

## 2. Critic Agent Chain-of-Thought Simulation

The Critic Agent operates on the top-k retrieval set returned by the Retrieval Agent. Below is the simulated reasoning trace for one invocation. In a production deployment this would be emitted as a structured log object and persisted to the audit trail.

**Step 1. Ingest retrieval set.**
Received k=5 candidate passages from the Retrieval Agent. Top result: passage from `AIA-PROP-Y`, cosine similarity 0.847. Second result: passage from `AIA-REG-Y+n`, similarity 0.812. Three remaining results are from related but lower-relevance instruments (GDPR Article 22, NIS2 Annex I, ISO/IEC 42001 clause 6.1).

**Step 2. Temporal validity check on rank-1 candidate.**
Extract `instrument_id = AIA-PROP-Y` from passage metadata. Query the regulatory registry index for current status. Registry returns: `{status: "superseded", supersession_date: <Y+n>, superseded_by: AIA-REG-Y+n, transitional_provisions: false}`. Flag rank-1 candidate as `TEMPORAL_INVALID`.

**Step 3. Supersession chain traversal.**
Follow `superseded_by` pointer. Target instrument is `AIA-REG-Y+n`. Registry returns: `{status: "in_force", commencement_date: <Y+n>, superseded_by: null}`. Confirmed: the adopted Regulation is the current binding instrument.

**Step 4. Jurisdiction match.**
Query specifies EU deployment context. Both candidates fall within EU regulatory scope. Pass.

**Step 5. Decision on rank-1.**
Rank-1 candidate is the superseded Commission proposal and a final adopted Regulation exists in the corpus. Decision: reject the rank-1 passage and emit a re-retrieval signal with a temporal filter pinned to the current date.

**Step 6. Examine rank-2 candidate.**
Rank-2 is `AIA-REG-Y+n`. Temporal check passes. Jurisdiction check passes. Semantic alignment with query intent: high (covers conformity assessment procedure, technical documentation, and post-market monitoring). Flag as `CANDIDATE_VALID`.

**Step 7. Incorporation-by-reference resolution.**
The valid candidate normatively cites ISO/IEC 42001:2023. Issue a sub-retrieval for the cited standard. Corpus contains the edition specified by the Regulation. Bind the cited clauses to the reasoning state.

**Step 8. Hallucination pre-check.**
Generated draft assertion: *"post-market monitoring under the adopted Regulation requires reporting of serious incidents within N days."* Cross-check assertion against the bound passage span. Span supports the assertion verbatim. Faithfulness check passes.

**Step 9. Trigger conditions for re-retrieval loop.**
Loop counter for this query: 1 (initial). Re-retrieval triggered once. Maximum loop bound set to 3. Decision: do not re-trigger; sufficient valid context is now present in working memory.

**Step 10. Hand off to Formatting Agent.**
Emit a structured state object containing: (a) the validated passage, (b) the rejected passage with rejection rationale, (c) the bound normative reference, (d) the loop count, and (e) the full decision provenance.

The trace above represents the reasoning the Critic Agent should produce on every invocation, persisted to the audit trail for downstream review.

---

## 3. Comparative Benchmarking Protocol

### 3.1 Baseline Configurations

| System | Retrieval | Self-correction | Temporal awareness | Notes |
|---|---|---|---|---|
| BM25 | Lexical, no embeddings | None | None | Strong on exact-term matches, weak on paraphrase |
| Dense RAG | Single-vector bi-encoder (e.g., E5-large) | None | None | Standard baseline for semantic retrieval |
| Self-RAG | Dense + reflection tokens at generation time | Generator-side critique | None explicit | Improves faithfulness via reflection, no metadata reasoning |
| CRAG | Dense + retrieval evaluator with confidence | Retrieval-side correction | None explicit | Confidence-graded rewriting and web augmentation |
| Proposed | Dense + Critic Agent over a temporally indexed corpus | Loop with bounded re-retrieval | First-class: status, supersession, jurisdiction, IBR | Verifies metadata before generation |

### 3.2 Evaluation Corpus and Test Set

- 25 urban digital infrastructure documentation artefacts across urban AI services, smart-city data platforms, urban infrastructure control software (water treatment, power substations, building automation), connected-device firmware, and citizen data processing pipelines.
- Regulatory corpus: EU AI Act, GDPR, NIS2 Directive, Cyber Resilience Act, ISO/IEC 42001 and 27001 families, and supporting CEN-CENELEC harmonised standards, with explicit `status`, `commencement_date`, `repeal_date`, and `superseded_by` metadata on every document.
- Held-out probe queries: 60 total, of which 18 are constructed to land on at least one superseded instrument (the supersession-trap probes), 24 are standard in-scope queries, and 18 are out-of-scope or under-specified queries designed to test abstention behaviour.

### 3.3 Evaluator

- Retrieval metrics computed against a gold relevance set produced by a domain reviewer.
- Faithfulness, context precision, and answer relevance computed via the RAGAS-style pairwise judge protocol with a held-out judge model. Inter-rater agreement on a 20% human-audited subsample is required for the protocol to be considered valid in a real run.

---

## 4. Simulated Results

**All numerical values in this section are simulated.** They are calibrated to be directionally consistent with published improvements of Self-RAG and CRAG over Dense RAG on faithfulness and with typical temporal retrieval degradation patterns. Treat them as a hypothesis to be falsified by a real run, not as findings.

### 4.1 Retrieval Metrics (k=5)

| System | Precision@5 | Recall@5 | nDCG@5 |
|---|---|---|---|
| BM25 | 0.61 | 0.57 | 0.59 |
| Dense RAG | 0.72 | 0.74 | 0.71 |
| Self-RAG | 0.74 | 0.75 | 0.73 |
| CRAG | 0.78 | 0.79 | 0.77 |
| Proposed | 0.85 | 0.83 | 0.84 |

### 4.2 Generation Quality Metrics

| System | Faithfulness | Context Precision | Answer Relevance |
|---|---|---|---|
| BM25 | 0.60 | 0.55 | 0.66 |
| Dense RAG | 0.68 | 0.70 | 0.75 |
| Self-RAG | 0.78 | 0.72 | 0.80 |
| CRAG | 0.81 | 0.78 | 0.81 |
| Proposed | 0.90 | 0.87 | 0.86 |

### 4.3 Compliance-Specific Metrics (the part that matters for the thesis)

| System | Supersession Detection Rate | Jurisdiction Mismatch Rate ↓ | Unsupported Assertion Rate ↓ | Abstention Precision |
|---|---|---|---|---|
| BM25 | 0.00 | 0.21 | 0.34 | n/a |
| Dense RAG | 0.00 | 0.18 | 0.27 | n/a |
| Self-RAG | 0.09 | 0.16 | 0.19 | 0.42 |
| CRAG | 0.14 | 0.13 | 0.16 | 0.55 |
| Proposed | 0.83 | 0.05 | 0.07 | 0.78 |

The decisive separation between the proposed architecture and the baselines is in Section 4.3, not Section 4.1 or 4.2. Standard RAG metrics under-reward the safety property the architecture is actually designed to enforce. This is the single most important interpretive point in the evaluation.

### 4.4 Latency and Cost (simulated medians)

| System | End-to-end latency (s) | LLM tokens per query (relative) |
|---|---|---|
| BM25 | 0.4 | 1.0× |
| Dense RAG | 1.1 | 1.0× |
| Self-RAG | 2.3 | 1.8× |
| CRAG | 2.6 | 2.0× |
| Proposed (1 loop) | 3.4 | 2.4× |
| Proposed (3 loops, worst case) | 8.9 | 5.7× |

Latency and cost scale with the loop bound. Production deployments will need to balance the safety guarantee against throughput on a per-query-class basis.

---

## 5. Auditability and Explainability Discussion

The proposed architecture produces, for every query, a structured state object containing the retrieval set, the Critic Agent's decision on each candidate, the rationale strings, the bound normative references, the loop count, and the final passage span used by the Formatting Agent. This is a closer match to the evidentiary expectations of certification work than a flat LLM transcript.

Three properties follow from this design, if the implementation does not undermine them:

First, **decision provenance is replayable**. Given the persisted state, an auditor can reconstruct why a specific instrument was used and why others were rejected, including the metadata that triggered each rejection. This is a stronger claim than "the model said so."

Second, **abstention is principled**. When the Critic Agent cannot find a valid candidate within the loop bound, the system returns a structured "insufficient context" verdict rather than a confidently wrong generation. The simulated abstention precision in Section 4.3 (0.78) reflects this. Threshold tuning materially affects this figure and will need to be calibrated against a labelled holdout in any real evaluation.

Third, **normative references are bound, not inferred**. By resolving incorporation-by-reference at the Critic Agent stage rather than relying on the generator to recall the right standard edition, the system narrows the surface area for hallucinated citations. This is a meaningful improvement in domains where citing the wrong edition of a standard is a substantive error, not a stylistic one.

None of these properties are automatic. They depend on the corpus being complete, the metadata being correct, and the Critic's prompts being faithful to the metadata. Each assumption is a place where the architecture can fail silently if not actively monitored.

---

## 6. Recommended Architectural Hardening (Priority Order)

The following changes would materially strengthen the architecture before publication or production rollout. The first three are non-trivial design changes. The remaining four are largely engineering.

| # | Change | Property strengthened |
|---|---|---|
| 1 | Move the supersession verdict out of the LLM. Registry returns structured tuple; LLM interprets only. | Critic grounding |
| 2 | Adopt clause-level temporal metadata (in-force windows per clause, not per instrument). | Transitional provisions |
| 3 | Add a Conflict Reasoner agent for multi-jurisdictional queries. | Cross-jurisdiction support |
| 4 | Enforce edition-pinned IBR resolution with fail-closed semantics. | Citation correctness |
| 5 | Track oscillation in the re-retrieval loop and abstain on detection. | Loop termination |
| 6 | Emit `corpus_as_of` on every audit record and subscribe to event-driven refresh. | Currency guarantee |
| 7 | Make Critic loop bounds and bypass flags visible on every report. | Operator transparency |

---

## 7. Honest Assessment of Validity

The simulated results in Section 4 are not evidence for the architecture. They are a structured hypothesis about how a real evaluation would resolve. The argument that the architecture is worth building rests on three claims that the simulation cannot establish on its own:

First, that the compliance-specific metrics in Section 4.3 are the right metrics. Standard RAG benchmarks (faithfulness, context precision, answer relevance) under-reward temporal correctness because the underlying datasets do not include supersession traps. Any real evaluation of this architecture should publish the supersession-trap probe set alongside the metrics, otherwise reviewers will not be able to tell whether the headline numbers are measuring the safety property at all.

Second, that the Critic Agent's verdicts are grounded in metadata rather than in the LLM's prior. The architecture's value proposition collapses if the Critic is hallucinating verdicts. A real evaluation must report the Critic's verdict accuracy against a held-out, human-labelled supersession ground truth, separately from the end-to-end metrics. This is the single most important validation check before publication.

Third, that the architecture's cost in latency and tokens is acceptable to users for whom the safety property matters. Section 4.4 suggests the architecture is uncompetitive on cost for low-stakes queries and decisively better on safety for high-stakes ones. The product question is whether the user can be relied upon to know which queries are which, and whether the system can refuse to downgrade silently.

A defensible publishable claim, after empirical validation, is the following: *temporally and jurisdictionally aware retrieval, with a metadata-grounded critic and event-driven corpus refresh, substantially reduces supersession-induced compliance errors on regulatory queries for Urban Cyber-Physical Systems, at a bounded cost in latency.* This is the claim the architecture can support once real measurements replace the simulated values.

---

**Document ends.** Section 6 is the actionable summary if you only have time to read one section.
