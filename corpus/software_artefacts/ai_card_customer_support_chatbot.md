---
artefact_type: ai_card
source: synthetic
slug: "ai_card_customer_support_chatbot"
system_name: "HelpDesk Lite"
use_case: "tier-1 customer support chatbot for telecoms"
aia_risk_class: "limited risk (Art. 50 transparency obligations)"
deployment_context: "EU telecoms operator websites and mobile apps"
training_data_summary: "2 years of anonymised call-centre transcripts; 1.4M conversation turns"
---

# HelpDesk Lite – AI System Model Card

**Version:** 1.2  
**Date:** January 2025  
**Deployer:** [Telecoms Operator Name]  
**Developer:** [AI Systems Provider]  
**Compliance Framework:** EU AI Act (Regulation 2024/1689), ISO/IEC 42001:2023, ISO/IEC 27001:2022

---

## 1. System Overview

**HelpDesk Lite** is a conversational AI system designed to provide automated tier-1 customer support for telecommunications services. The system responds to customer inquiries regarding billing, service activation, technical troubleshooting, and account management via web chat and mobile app interfaces.

**Key specifications:**
- **Model architecture:** Transformer-based large language model (LLM), fine-tuned on domain-specific data
- **Deployment scale:** ~2.3 million active users across 4 EU member states
- **Response latency:** <2 seconds (p95)
- **Availability SLA:** 99.5% uptime
- **Training data volume:** 1.4 million conversation turns (2-year historical dataset)
- **Model parameters:** 7 billion parameters
- **Inference infrastructure:** Containerised deployment on EU-hosted cloud infrastructure (GDPR-compliant data centres)

---

## 2. Intended Purpose and Forbidden Uses

### Intended Use
HelpDesk Lite is designed to:
- Provide rapid first-response support to routine customer inquiries
- Reduce average response time for tier-1 issues from 4 minutes to <30 seconds
- Escalate complex issues to human agents with contextual summaries
- Operate 24/7 across multiple languages (EN, DE, FR, ES, IT)
- Support customer self-service for account information queries

### Explicitly Forbidden Uses
- **Real-time biometric identification** of customers (no facial recognition, voice identification beyond speaker verification for authentication)
- **Autonomous contract termination** or service suspension decisions
- **Discriminatory profiling** based on protected characteristics (Article 5(2)(b) compliance)
- **Manipulation of vulnerable persons** (minors, elderly, persons with disabilities)
- **Processing of special category data** (health, political affiliation, etc.) beyond explicit consent
- **Deployment in critical infrastructure** (emergency services, grid management) without additional certification

---

## 3. Risk Classification under the EU AI Act

**Classification:** **Limited Risk** (Article 50 transparency obligations)

**Rationale:**
- System does not fall under Annex I (prohibited practices)
- Does not constitute high-risk AI per Annex III (no real-time biometric identification, no autonomous decision-making on legal rights)
- Operates in customer service domain with human-in-the-loop escalation
- Transparency obligations apply; no mandatory conformity assessment body involvement required

**Risk factors assessed:**
- **Autonomy level:** Low (all binding decisions require human review)
- **Impact scope:** Medium (affects customer experience, not fundamental rights)
- **Vulnerability of users:** Medium (general public; no targeting of vulnerable groups)
- **Reversibility:** High (customers can request human agent at any time)

---

## 4. Risk Management Measures (Article 9 Alignment)

HelpDesk Lite implements a continuous risk management system compliant with ISO/IEC 42001:2023 Clause 6.1:

| Risk Category | Identified Risk | Mitigation Measure | Threshold/KPI |
|---|---|---|---|
| **Accuracy** | Incorrect technical advice | Validation against knowledge base; escalation if confidence <75% | F1-score ≥0.88 on held-out test set |
| **Bias** | Differential service quality by language/region | Stratified evaluation across 4 languages; bias audit quarterly | Accuracy variance <3% across languages |
| **Hallucination** | Fabricated account information or policies | Retrieval-augmented generation (RAG) with live policy database; no generative responses on account data | Zero tolerance; automatic escalation |
| **Adversarial input** | Prompt injection; jailbreak attempts | Input sanitisation; rate limiting (10 req/min per user); content filtering | <0.1% of inputs trigger security alerts |
| **Availability** | Service disruption affecting customers | Redundant inference endpoints; failover to human queue within 5 seconds | 99.5% uptime SLA monitored hourly |
| **Data leakage** | Exposure of customer PII in responses | Output masking for account numbers, phone numbers, email addresses | Zero confirmed incidents per audit period |

**Risk review cadence:** Quarterly risk assessment meetings; annual comprehensive review.

---

## 5. Data Governance (Article 10 Alignment)

### Data Provenance
- **Source:** 2 years of anonymised call-centre transcripts (Jan 2022–Dec 2023)
- **Volume:** 1.4 million conversation turns; ~340 million tokens
- **Anonymisation method:** Removal of customer names, account numbers, phone numbers, email addresses; replacement with tokens (e.g., `[ACCOUNT_ID]`, `[PHONE]`)
- **Anonymisation verification:** Manual audit of 500 random samples; 100% PII removal confirmed

### Data Quality Measures
- **Labelling:** 15,000 conversations manually annotated for intent/entity by certified linguists (inter-annotator agreement κ=0.92)
- **Filtering:** Removal of <0.5% of conversations containing sensitive health/legal information
- **Deduplication:** Removal of 8.2% near-duplicate conversations
- **Temporal split:** Training (70%), validation (15%), test (15%) with no temporal leakage

### Bias Mitigation
- **Demographic representation:** Dataset stratified by language (EN 35%, DE 28%, FR 22%, ES 15%) reflecting user base
- **Bias audit:** Evaluation of response quality across gender-neutral pronouns, regional accents (transcribed), and age-related language patterns
- **Fairness metrics:** Demographic parity difference <2% across all protected characteristics
- **Mitigation actions:** Synthetic data augmentation for underrepresented query types; reweighting of training loss by demographic group

### Data Retention
- Training data retained for 3 years post-deployment (audit trail)
- Inference logs retained for 90 days (GDPR compliance)
- Customer conversation transcripts deleted after 30 days unless customer requests retention

---

## 6. Technical Documentation (Article 11 Alignment)

### System Design
- **Architecture:** Encoder-decoder Transformer with 32 attention heads, 6 layers
- **Fine-tuning approach:** Supervised fine-tuning (SFT) on domain-specific conversations; reinforcement learning from human feedback (RLHF) with 500 preference pairs
- **Context window:** 4,096 tokens (supports multi-turn conversations)
- **Inference framework:** ONNX Runtime with quantisation (int8) for latency optimisation

### Training Procedure
1. **Pretraining:** Base model trained on public multilingual corpora (not detailed here for brevity)
2. **Domain adaptation:** Fine-tuned on anonymised telecoms conversations for 3 epochs with learning rate 2e-5
3. **RLHF phase:** 500 human-annotated preference judgments; reward model trained with MSE loss
4. **Validation:** Held-out test set of 210,000 conversation turns; no data leakage between splits

### Validation Results
| Metric | Target | Achieved | Notes |
|---|---|---|---|
| **BLEU-4 (response quality)** | ≥0.42 | 0.44 | Evaluated on 5,000 reference responses |
| **Intent classification F1** | ≥0.90 | 0.91 | 12-class intent taxonomy |
| **Entity extraction F1** | ≥0.85 | 0.87 | 8 entity types (account, service, issue, etc.) |
| **Hallucination rate** | <2% | 1.3% | Manual evaluation of 1,000 outputs |
| **Latency (p95)** | <2s | 1.8s | Measured on production hardware |

### Model Card Details
- **Model identifier:** HelpDesk-Lite-v1.2-7B
- **Training completion date:** November 2024
- **Developers:** [AI Systems Provider] Data & ML Team
- **Intended users:** EU telecoms operators
- **Compute resources:** 8× NVIDIA A100 GPUs; 120 GPU-hours total training

---

## 7. Record-Keeping and Logging

**Compliance with Article 12:**

- **Training logs:** Complete training configuration, hyperparameters, data splits, and loss curves archived in immutable storage (AWS S3 with versioning)
- **Inference logs:** All user interactions logged with timestamp, user ID (hashed), input text, model output, confidence score, and human escalation flag
- **Log retention:** 90 days for inference logs (GDPR); 3 years for training/validation logs (audit trail)
- **Access controls:** Logs encrypted at rest (AES-256) and in transit (TLS 1.3); access restricted to authorised personnel via role-based access control (RBAC)
- **Audit trail:** Immutable record of all model updates, configuration changes, and risk assessments maintained in a dedicated audit database

---

## 8. Transparency and Information to Deployers

**Compliance with Article 50:**

HelpDesk Lite provides deployers with the following transparency documentation:

1. **System documentation:** Technical specification (this model card), training data summary, validation results, and known limitations
2. **Limitations disclosure:**
   - System may misunderstand regional dialects or non-standard language use (accuracy <85% for non-standard inputs)
   - Cannot process images, video, or audio (text-only)
   - May provide outdated information if policy database not updated within 24 hours
   - Confidence scores calibrated on validation set; may not generalise to new user populations

3. **Deployer obligations guidance:**
   - Deployers must inform end-users that they are interacting with an AI system (Article 50(1)(a))
   - Deployers must provide a mechanism for users to request human agent escalation
   - Deployers must monitor system performance and report significant degradation to developer within 5 business days

4. **User-facing transparency:** End-users presented with banner: *"This is an automated customer support service. If you need assistance from a human agent, type 'AGENT' or click the escalation button."*

---

## 9. Human Oversight Measures

**Compliance with Article 14:**

- **Escalation triggers:** Automatic escalation to human agent if:
  - Model confidence score <75% on intent classification
  - User explicitly requests human agent
  - System detects potential legal/contractual implications
  - Conversation duration exceeds 10 turns without resolution
  
- **Human review cadence:** 5% of all interactions randomly sampled and reviewed by trained support staff within 48 hours
- **Feedback loop:** Human reviews generate labels for continuous model improvement; retraining triggered if error rate exceeds 5% on review sample
- **Escalation SLA:** Human agent response within 2 minutes of escalation
- **Audit:** Monthly review of escalation patterns; quarterly deep-dive into misclassified cases

---

## 10. Accuracy, Robustness, and Cybersecurity

### Accuracy Metrics
- **Overall response helpfulness:** 87% of responses rated "helpful" or "very helpful" by human evaluators (n=1,000)
- **Task completion rate:** 82% of conversations resolved without escalation
- **Customer satisfaction (CSAT):** 4.1/5.0 average rating (n=50,000 post-interaction surveys)

### Robustness Testing
- **Adversarial inputs:** Tested against 500 jailbreak prompts; zero successful manipulations
- **Out-of-distribution inputs:** Evaluated on 2,000 queries outside training domain; graceful degradation with appropriate escalation
- **Language variation:** Tested on colloquial, regional, and non-native English; accuracy variance <3% across variants

### Cybersecurity (ISO/IEC 27001:2022 alignment)
- **Infrastructure:** Deployed on EU-hosted cloud with SOC 2 Type II certification
- **Encryption:** AES-256 for data at rest; TLS 1.3 for data in transit
- **Access control:** Multi-factor authentication (MFA) for all administrative access; least-privilege principle enforced
- **Vulnerability management:** Automated scanning via SAST/DAST tools; penetration testing annually
- **Incident response:** Documented incident response plan with <1-hour detection SLA for security events

---

## 11. Conformity Assessment Route and CE Marking

**Classification:** Limited Risk (Article 50 only)

**Conformity assessment route:** **Self-assessment** (no notified body involvement required)

**Conformity assessment procedure:**
1. Deployer conducts self-assessment against Article 50 transparency requirements
2. Developer provides complete technical documentation and model card
3. Deployer implements required transparency measures (user-facing disclosures)
4. Deployer maintains records of conformity assessment for 3 years

**CE marking:** Not applicable (limited-risk systems are not subject to CE marking under the EU AI Act)

**Conformity declaration:** Deployer issues Declaration of Conformity confirming compliance with Article 50 transparency obligations

---

## 12. Post-Market Monitoring Plan

**Compliance with Article 72:**

### Monitoring Metrics
| Metric | Frequency | Threshold | Action |
|---|---|---|---|
| **Response accuracy** | Daily | <85% | Investigate; consider retraining |
| **Escalation rate** | Daily | >25% | Review escalation triggers; adjust confidence thresholds |
| **System availability** | Hourly | <99.5% | Page on-call engineer; investigate root cause |
| **User satisfaction (CSAT)** | Weekly | <3.8/5.0 | Root cause analysis; prioritise improvements |
| **Hallucination rate** | Weekly | >2% | Manual audit of 500 outputs; retrain if confirmed |
| **Bias metrics** | Monthly | Demographic parity diff >2% | Investigate; implement mitigation |

### Incident Reporting
- **Serious incidents:** Reported to deployer within 24 hours; to competent authorities if required by national law
- **Incident definition:** System failure affecting >1,000 users, security breach, or significant accuracy degradation
- **Root cause analysis:** Conducted within 5 business days; corrective action plan issued

### Model Updates
- **Retraining cadence:** Quarterly (or ad-hoc if accuracy drops >3%)
- **Update procedure:** New model validated on held-out test set before deployment; A/B testing with 10% of traffic for 1 week
- **Rollback capability:** Previous model version retained for 30 days; automatic rollback if CSAT drops >0.3 points

### Documentation
- All monitoring data, incidents, and corrective actions logged in central audit database
- Annual post-market monitoring report issued to deployer and made available for regulatory inspection

---

## Appendix: References

- **EU AI Act:** Regulation (EU) 2024/1689
- **ISO/IEC 42001:2023:** Artificial intelligence management system
- **ISO/IEC 27001:2022:** Information security management system
- **GDPR:** Regulation (EU) 2016/679
- **NIST AI RMF:** AI Risk Management Framework (informative reference)

---

**Document prepared by:** [AI Systems Provider] Compliance Team  
**Reviewed by:** Legal, Data Governance, and ML Engineering  
**Next review date:** January 2026