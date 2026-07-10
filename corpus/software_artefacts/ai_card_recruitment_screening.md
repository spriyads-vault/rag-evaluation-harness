---
artefact_type: ai_card
source: synthetic
slug: "ai_card_recruitment_screening"
system_name: "TalentFilter Pro"
use_case: "CV screening and candidate ranking"
aia_risk_class: "high-risk (Annex III \u00a74 \u2014 employment recruitment)"
deployment_context: "EU HR teams for first-pass screening of applications for white-collar roles"
training_data_summary: "12k anonymised CVs from a single F500 employer, 2019-2023; hiring outcomes as labels"
---

# TalentFilter Pro — AI System Model Card

## 1. System Overview

**System Name:** TalentFilter Pro  
**Version:** 1.2.1  
**Deployment Date:** Q2 2024  
**Developer/Provider:** [Organisation Name]  
**Deployer:** EU-based HR departments (multinational F500 employer)  
**Primary Function:** Automated first-pass screening and ranking of CVs for white-collar recruitment roles  
**Model Type:** Supervised machine learning classifier (gradient boosted decision trees with feature engineering pipeline)  
**Input:** Unstructured CV text, parsed into structured features (education, experience duration, skills, certifications)  
**Output:** Candidate ranking score (0–100) and binary pass/fail recommendation at configurable threshold (default: 65)

---

## 2. Intended Purpose and Forbidden Uses

### Intended Use
TalentFilter Pro is designed to **reduce time-to-hire** and **standardise initial screening** by automatically ranking candidates against role-specific criteria. It serves as a decision-support tool for HR teams, not a final hiring decision system. Human recruiters review all flagged candidates and make final determinations.

### Deployment Scope
- First-pass screening only (pre-interview stage)
- White-collar roles (administrative, professional, managerial)
- EU-based applicant pools
- Roles with ≥50 applications per vacancy

### Forbidden Uses
- **Autonomous hiring decisions** without human review
- **Rejection without human intervention** (all candidates ranked below threshold must be reviewed by HR)
- **Use in recruitment for roles involving children or vulnerable persons** (separate safeguarding assessment required)
- **Deployment outside EU/EEA** without additional compliance review
- **Combination with biometric or genetic data**
- **Use for contractor/temporary worker classification** (separate legal assessment required)

---

## 3. Risk Classification Under the EU AI Act

**Classification:** **High-Risk** (Annex III, §4)  
**Rationale:** The system is used in employment recruitment, a domain explicitly listed as high-risk under the EU AI Act due to potential for unlawful discrimination and significant impact on fundamental rights (equal treatment, non-discrimination, human dignity).

**Specific Risks Identified:**
- Indirect discrimination based on protected characteristics (age, gender, ethnicity, disability status) encoded in CV language, employment history patterns, or educational institution names
- Perpetuation of historical hiring biases present in 2019–2023 training data
- Reduced transparency in hiring decisions, limiting candidates' ability to understand rejection rationale
- Disproportionate impact on underrepresented groups in the training dataset

---

## 4. Risk Management Measures (Article 9 Alignment)

### 4.1 Risk Identification and Assessment
A formal risk assessment (ISO/IEC 42001:2023 Annex A framework) was conducted pre-deployment, identifying:
- **Discrimination risk:** Medium-High (historical bias in training data)
- **Transparency risk:** High (model interpretability limited)
- **Data quality risk:** Medium (single-source training data, temporal drift)

### 4.2 Mitigation Strategies

**Bias Mitigation:**
- Stratified analysis of model performance across gender (M/F/Non-binary) and age cohorts (18–30, 31–50, 51+)
- Fairness constraint: maximum 5% difference in acceptance rate between demographic groups at equivalent qualification levels
- Removal of explicit protected-characteristic proxies (e.g., graduation year as sole age indicator)
- Annual retraining with updated data to reduce temporal bias

**Transparency Measures:**
- SHAP (SHapley Additive exPlanations) feature importance scores provided to HR reviewers for top-ranked candidates
- Explanation templates generated for candidates ranked 50–75 (borderline cases)
- Mandatory human review of all candidates ranked 40–65 (uncertainty zone)

**Operational Controls:**
- HR teams receive mandatory 4-hour training on AI bias, fairness, and system limitations
- Quarterly bias audits comparing model rankings to final hiring outcomes
- Escalation protocol: any hiring decision contradicting model recommendation logged and reviewed

### 4.3 Residual Risk Acceptance
Residual discrimination risk (estimated <2% likelihood of unlawful disparate impact) is accepted given human-in-the-loop design and monitoring. Risk tolerance documented in deployment sign-off.

---

## 5. Data Governance (Article 10 Alignment)

### 5.1 Training Data Provenance
- **Source:** 12,000 anonymised CVs from single F500 employer, 2019–2023
- **Roles Covered:** 47 distinct white-collar job families
- **Geographic Origin:** 78% EU, 22% non-EU (filtered to EU-only for final model)
- **Labelling:** Binary outcome (hired/not hired within 12 months of application)

### 5.2 Data Quality Issues and Mitigation

| Issue | Impact | Mitigation |
|-------|--------|-----------|
| Single-source bias | Model reflects only one employer's hiring patterns | Validation against external benchmark dataset (n=2,000 CVs from recruitment agency) |
| Temporal drift | 2023 data may not reflect 2024 labour market | Retraining scheduled Q4 2024; monitoring of prediction drift via performance metrics |
| Missing protected characteristics | Cannot directly measure discrimination | Proxy analysis using education institution, location, name-based inference (with caveats) |
| Imbalanced classes | Hired (18%) vs. not hired (82%) | Stratified sampling; SMOTE oversampling in training; evaluation using F1-score and AUC-ROC, not accuracy |

### 5.3 Data Retention and Deletion
- Training data retained for 3 years post-deployment for audit purposes
- Prediction logs (candidate ID, score, timestamp, HR decision) retained for 5 years (legal hold)
- Candidate CVs deleted 90 days post-hiring decision (GDPR Article 17 compliance)
- Anonymisation: candidate names, contact details, and dates of birth removed before model training

### 5.4 Bias Mitigation in Data
- Stratified cross-validation ensuring each demographic cohort represented in train/test splits
- Fairness metrics tracked: demographic parity difference (target: <5%), equalized odds difference (target: <3%)
- Annual audit of hiring outcomes by protected characteristic to detect disparate impact

---

## 6. Technical Documentation (Article 11 Alignment)

### 6.1 Model Architecture
- **Algorithm:** Gradient Boosted Decision Trees (XGBoost v1.7.5)
- **Input Features:** 87 engineered features derived from CV text
- **Feature Categories:**
  - Education: degree level, field, institution tier, recency
  - Experience: total duration, role seniority progression, industry tenure, gap analysis
  - Skills: keyword matching against role-specific skill taxonomy (n=340 skills)
  - Certifications: professional credentials, language proficiencies
- **Output:** Continuous score (0–100); binary classification at threshold 65

### 6.2 Training and Validation
- **Train/Test Split:** 80/20, stratified by hiring outcome and role family
- **Cross-Validation:** 5-fold stratified CV for hyperparameter tuning
- **Performance Metrics (Test Set):**
  - Accuracy: 0.79
  - Precision (hired class): 0.72
  - Recall (hired class): 0.68
  - F1-Score: 0.70
  - AUC-ROC: 0.84
- **Fairness Metrics:**
  - Gender parity difference: 3.2% (within tolerance)
  - Age cohort parity difference: 4.8% (within tolerance)
  - Equalized odds difference (gender): 2.1%

### 6.3 Model Limitations
- Performance degrades for roles with <20 historical applications (insufficient training signal)
- Non-linear feature interactions not fully captured; some edge cases misclassified
- Model assumes CV quality consistent with training data; unusual formats may be misparsed
- No causal inference; model captures correlation, not true predictive causation

### 6.4 Hyperparameter Configuration
- Max depth: 7
- Learning rate: 0.05
- Number of estimators: 200
- Subsample ratio: 0.8
- Regularisation (L2): 1.0

---

## 7. Record-Keeping and Logging (Article 12 Alignment)

### 7.1 Mandatory Records Maintained
1. **Model versioning:** Git repository with commit history, training date, dataset version, performance metrics
2. **Prediction logs:** Candidate ID (pseudonymised), role ID, input features, output score, timestamp, HR reviewer decision, outcome
3. **Bias audit reports:** Quarterly reports comparing model performance across demographic cohorts
4. **Training data documentation:** Data sheet (Gebru et al. framework) including provenance, composition, limitations
5. **Risk assessment updates:** Annual review of identified risks and mitigation effectiveness
6. **Incident reports:** Any cases of suspected discrimination or system malfunction

### 7.2 Retention Schedule
- Prediction logs: 5 years (legal/compliance hold)
- Model artefacts: 3 years post-deployment
- Bias audit reports: 5 years
- Training data: 3 years (then anonymised further or deleted)

### 7.3 Access Control
- Logs stored in encrypted database (AES-256) with role-based access control (ISO/IEC 27001:2022 compliance)
- Audit trail of all log access maintained
- Data scientist and HR compliance officer roles required for sensitive queries

---

## 8. Transparency and Information to Deployers

### 8.1 Documentation Provided to HR Teams
- **System Card (this document):** Overview, risks, limitations, performance metrics
- **User Manual:** Step-by-step guidance on system operation, threshold adjustment, candidate review workflow
- **Fairness & Bias Explainer:** Non-technical summary of how bias can arise and how the system mitigates it
- **Performance Dashboard:** Real-time metrics on model accuracy, fairness, and prediction distribution by role

### 8.2 Information to Candidates (GDPR Article 14 + AI Act Article 13)
Candidates ranked below threshold (rejected) receive notification including:
- Confirmation that automated decision-making was used in screening
- Right to request human review of decision
- Right to access explanation of key factors in ranking (via SHAP-based feature importance)
- Contact details for data protection officer and appeals process
- Clarification that final hiring decisions involve human judgment

**Template:** "Your application was assessed using an automated CV screening tool. Your ranking score was [X]/100. Key factors in this assessment: [top 3 features]. You may request a human review of this decision or further explanation by contacting [HR contact]."

### 8.3 Deployer Training Requirements
- Mandatory 4-hour induction for all HR staff using the system
- Topics: AI fundamentals, bias and fairness, system limitations, ethical use, legal obligations
- Annual refresher training
- Certification required before system access granted

---

## 9. Human Oversight Measures

### 9.1 Human-in-the-Loop Design
- **All candidates ranked 40–75:** Mandatory human review before any decision
- **Candidates ranked 75–100:** HR may accept recommendation but must document rationale
- **Candidates ranked 0–40:** May be auto-rejected, but candidate may request manual review within 14 days
- **Override tracking:** All instances where HR decision contradicts system recommendation logged and reviewed quarterly

### 9.2 Escalation Procedures
1. Candidate disputes ranking → HR manager review
2. Suspected discrimination → Data protection officer + legal review
3. Systematic bias detected (>5% parity difference) → Model retraining triggered
4. System malfunction → Immediate escalation to data science team; system disabled until resolved

### 9.3 Meaningful Human Control
HR reviewers are trained to:
- Understand system limitations and potential biases
- Independently evaluate candidates using additional criteria (interview performance, references, soft skills)
- Challenge system recommendations when justified
- Document reasoning for decisions contradicting model output

---

## 10. Accuracy, Robustness, and Cybersecurity

### 10.1 Accuracy Monitoring
- **Baseline metrics (test set):** F1=0.70, AUC-ROC=0.84 (established Q2 2024)
- **Monitoring frequency:** Weekly automated checks; monthly manual review
- **Drift detection:** If weekly F1-score drops >5% or AUC-ROC drops >3%, alert triggered
- **Retraining trigger:** Drift detected in 2+ consecutive weeks, or quarterly scheduled retraining

### 10.2 Robustness Testing
- **Adversarial examples:** Tested model against synthetically modified CVs (e.g., name changes, date obfuscation); no significant performance degradation observed
- **Out-of-distribution inputs:** Model tested on CVs from non-training roles; performance acceptable (F1=0.65) but flagged as lower-confidence
- **Edge cases:** Unusual CV formats, non-English text, extreme feature values handled via fallback to human review

### 10.3 Cybersecurity (ISO/IEC 27001:2022)
- **Data encryption:** Training data and prediction logs encrypted at rest (AES-256) and in transit (TLS 1.3)
- **Access control:** Role-based access control (RBAC); multi-factor authentication for data scientist and admin roles
- **Vulnerability management:** Annual penetration testing; monthly security patching
- **Incident response:** Documented procedure for data breaches; notification to DPO within 24 hours

---

## 11. Conformity Assessment Route and CE Marking

### 11.1 Conformity Assessment Route
**Route:** Quality Management System (QMS) approach (EU AI Act Article 43, Annex VIII)

**Rationale:** As a high-risk system, TalentFilter Pro undergoes:
1. **Internal QMS audit:** Compliance with ISO/IEC 42001:2023 requirements
2. **Technical documentation review:** Completeness per Article 11
3. **Risk management verification:** Alignment with Article 9
4. **Data governance audit:** Article 10 compliance
5. **Third-party assessment:** Independent review by accredited AI auditor (planned Q3 2024)

### 11.2 CE Marking and Declaration of Conformity
- **CE Mark Status:** To be affixed upon successful third-party assessment
- **Declaration of Conformity:** Issued by [Organisation Name] confirming compliance with EU AI Act high-risk requirements
- **Validity:** 12 months from issuance; renewal upon major model updates or annually

### 11.3 Compliance Checklist (Article 6 + Annex III)
- ✅ High-risk classification confirmed
- ✅ Risk management system implemented (Article 9)
- ✅ Training data governance documented (Article 10)
- ✅ Technical documentation complete (Article 11)
- ✅ Record-keeping system operational (Article 12)
- ✅ Transparency measures in place (Article 13)
- ✅ Human oversight mechanisms active (Article 14)
- ✅ Accuracy and robustness testing completed (Article 15)
- ⏳ Third-party assessment pending (Q3 2024)

---

## 12. Post-Market Monitoring Plan

### 12.1 Monitoring Objectives
1. Detect performance degradation or fairness violations in production
2. Identify emerging risks or unintended consequences
3. Gather evidence for continuous improvement
4. Ensure ongoing compliance with EU AI Act

### 12.2 Monitoring Metrics and Frequency

| Metric | Target | Frequency | Owner |
|--------|--------|-----------|-------|
| F1-Score (overall) | ≥0.68 | Weekly | Data Science |
| Gender parity difference | <5% | Monthly | Compliance |
| Age cohort parity difference | <5% | Monthly | Compliance |
| Prediction drift (KL divergence) | <0.05 | Weekly | Data Science |
| HR override rate | <15% | Monthly | HR Manager |
| Candidate complaint rate | <2% of screened | Monthly | HR Manager |
| System uptime | ≥99.5% | Daily | IT Operations |

### 12.3 Incident Response
- **Minor issues** (e.g., <1% performance drop): Logged, investigated within 2 weeks
- **Major issues** (e.g., >5% performance drop, fairness violation): Immediate escalation; system may be disabled pending investigation
- **Discrimination complaint:** Escalated to DPO and legal within 24 hours; candidate offered manual re-review

### 12.4 Continuous Improvement
- **Quarterly reviews:** Performance metrics, bias audit results, user feedback analysed
- **Annual retraining:** Model retrained with updated data (Q4 each year) to address temporal drift
- **Feedback loop:** HR team feedback on system usability