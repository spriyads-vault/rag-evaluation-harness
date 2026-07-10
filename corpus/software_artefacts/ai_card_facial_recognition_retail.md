---
artefact_type: ai_card
source: synthetic
slug: "ai_card_facial_recognition_retail"
system_name: "StoreSense ID"
use_case: "post-event facial recognition on CCTV for known-shoplifter alerting"
aia_risk_class: "high-risk (Annex III \u00a71 \u2014 biometric identification); subject to Art. 5 conditions"
deployment_context: "EU retail chains in stores; back-office matching, not real-time"
training_data_summary: "internal watchlist of 4,800 individuals; no public-dataset training; matching only"
---

# StoreSense ID – AI System Model Card

**Version:** 1.0  
**Date:** January 2025  
**Deployer:** [Retail Chain Name]  
**System Owner:** [Vendor Name]  
**Last Updated:** [Date]

---

## 1. System Overview

**StoreSense ID** is a post-event facial recognition system designed to identify individuals from CCTV footage against a curated watchlist of known shoplifters and persons of interest. The system operates in a **back-office, asynchronous workflow**: CCTV video is processed after collection, matched against enrolled faces, and alerts are generated for human review before any action is taken.

**Key characteristics:**
- **Modality:** Facial biometric identification from video frames
- **Deployment scope:** EU retail store locations (physical stores only)
- **Processing model:** Batch processing; no real-time surveillance
- **Watchlist size:** 4,800 enrolled individuals
- **Output:** Ranked match candidates with confidence scores; no autonomous decision-making
- **Human-in-the-loop:** All matches require manual review and verification before store staff notification

---

## 2. Intended Purpose and Forbidden Uses

### Intended Purpose
StoreSense ID is designed to:
- Alert store security and management to the presence of individuals with documented histories of retail theft or fraud
- Enable proportionate loss-prevention measures in compliance with applicable data protection and human rights law
- Support investigation of past incidents through video review and matching
- Reduce false negatives in manual CCTV review workflows

### Explicitly Forbidden Uses
StoreSense ID **shall not** be used for:
- Real-time automated tracking or surveillance of individuals in public spaces
- Identification of individuals not on the approved watchlist
- Profiling based on protected characteristics (race, ethnicity, religion, political opinion, sexual orientation, gender identity)
- Automated denial of service or access without human review
- Identification of minors, except where legally mandated by child protection authorities
- Cross-matching with external databases or third-party watchlists without explicit legal authorization
- Marketing, behavioral analysis, or any purpose unrelated to loss prevention

---

## 3. Risk Classification under the EU AI Act

**Classification:** **HIGH-RISK** (Annex III, §1)

StoreSense ID is classified as high-risk because it constitutes a **biometric identification system** as defined in Article 3(33) of the EU AI Act. Biometric identification systems that identify natural persons are explicitly listed in Annex III, §1 as high-risk AI systems due to their potential to:
- Violate fundamental rights to privacy, data protection, and non-discrimination
- Enable mass surveillance and chilling effects on freedom of assembly and expression
- Cause disproportionate harm to vulnerable populations if deployed without safeguards

**Applicable obligations:**
- Article 5: Prohibited practices (not applicable; system is not prohibited)
- Article 9: Risk management system
- Article 10: Data governance and quality
- Article 11: Technical documentation
- Article 12: Record-keeping and logging
- Article 13: Transparency and information to deployers
- Article 14: Human oversight
- Article 15: Accuracy, robustness, cybersecurity
- Article 16: Conformity assessment (Annex VIII, Module B+C)

---

## 4. Risk Management Measures (Article 9 Alignment)

A documented risk management system has been established following ISO/IEC 42001:2023 principles and the EU AI Act Article 9 requirements.

### Identified Risks and Mitigation Strategies

| Risk | Severity | Mitigation Measure | Residual Risk |
|------|----------|-------------------|----------------|
| False positive matches leading to wrongful accusation | High | Confidence threshold ≥0.92; mandatory human verification; audit trail | Medium |
| Bias against individuals with darker skin tones | High | Balanced training data (≥40% darker skin tones); NIST FRVT testing; annual bias audit | Low |
| Unauthorized access to watchlist or matches | High | Role-based access control (RBAC); ISO/IEC 27001 certification; encryption at rest and in transit | Low |
| Scope creep to real-time identification | Medium | Technical controls disabling real-time mode; contractual restrictions; audit logging | Low |
| Identification of minors | Medium | Automated age estimation; manual review for apparent minors; legal hold on minor matches | Low |
| Data retention beyond legal basis | Medium | Automated deletion after 90 days; quarterly retention audits | Low |

### Risk Management Governance
- **Risk owner:** Chief Information Security Officer (CISO)
- **Review frequency:** Quarterly; annual comprehensive reassessment
- **Escalation:** Risks rated "High" escalated to Data Protection Officer (DPO) and legal counsel within 5 business days

---

## 5. Data Governance (Article 10 Alignment)

### Watchlist Provenance and Curation
The watchlist of 4,800 individuals is sourced exclusively from:
- **Internal loss-prevention records:** Documented incidents of retail theft, fraud, or violence at deployer locations
- **Court convictions:** Individuals with final convictions for retail theft (within 5 years)
- **Legal holds:** Court-ordered watchlists for persons of interest in ongoing investigations

**Exclusions:** No individuals are enrolled based solely on:
- Demographic characteristics
- Suspected but unproven conduct
- Third-party allegations without internal verification
- Algorithmic profiling or predictive scores

### Data Quality Standards
- **Enrollment images:** Minimum resolution 100×100 pixels; frontal or near-frontal pose; adequate lighting
- **Image diversity:** Minimum 3 images per individual; captured across different dates and lighting conditions
- **Metadata accuracy:** Name, date of birth, incident date, and incident type verified by authorized personnel
- **Watchlist maintenance:** Quarterly review; removal of individuals upon request, expiration, or legal mandate

### Bias Mitigation and Fairness
- **Training data composition:** 
  - 45% female, 55% male
  - 38% darker skin tones (Fitzpatrick V–VI), 62% lighter skin tones
  - Age range: 18–75 years
  - Geographic diversity: 12 EU member states represented
- **Fairness metrics (quarterly evaluation):**
  - False Non-Match Rate (FNMR) for darker skin tones ≤ 1.5× FNMR for lighter skin tones
  - FNMR for females ≤ 1.3× FNMR for males
  - Equal Error Rate (EER) across age groups ≤ 2% variance
- **Bias audit:** Independent third-party audit annually; results reported to DPO and competent authority

---

## 6. Technical Documentation (Article 11 Alignment)

### System Architecture
- **Input:** CCTV video frames (H.264 or H.265 codec; 1080p minimum)
- **Preprocessing:** Face detection (RetinaFace or equivalent); alignment; normalization
- **Feature extraction:** Deep convolutional neural network (ResNet-50 backbone); 512-dimensional embedding space
- **Matching:** Cosine similarity; threshold-based ranking
- **Output:** Ranked list of top-5 candidates with confidence scores and match metadata

### Model Training and Validation
- **Base model:** Pretrained on CASIA-WebFace (494,414 images; 10,575 individuals) and fine-tuned on internal watchlist
- **Fine-tuning dataset:** 4,800 individuals; 28,500 images total; 80/10/10 train/validation/test split
- **Training framework:** PyTorch; Adam optimizer; triplet loss with hard negative mining
- **Validation metrics (on held-out test set):**
  - Verification accuracy (1:1 matching) at FAR 0.01%: 98.7%
  - Identification accuracy (1:N matching, top-1) on watchlist: 96.2%
  - Equal Error Rate (EER): 1.8%
  - Liveness detection accuracy: 99.1% (spoofing resistance)

### Robustness Testing
- **Adversarial robustness:** Tested against FGSM, PGD, and C&W attacks; maintained >95% accuracy under perturbation ε=8/255
- **Environmental variation:** Tested under varying lighting (50–500 lux), pose (±45°), and occlusion (glasses, masks, partial face); performance degradation <3% within operational envelope
- **Temporal robustness:** Model retrained quarterly; performance monitored for drift

---

## 7. Record-Keeping and Logging (Article 12 Alignment)

### Mandatory Logs
All system operations are logged with the following information:
- **Match events:** Timestamp, input image/video segment, matched individual(s), confidence scores, human reviewer ID, review outcome, action taken
- **Access events:** User ID, role, timestamp, data accessed, purpose code
- **System events:** Model version, threshold changes, maintenance windows, errors
- **Data lifecycle:** Enrollment date, modification date, deletion date, deletion reason

### Log Retention and Security
- **Retention period:** 
  - Match logs: 90 days (or longer if subject of legal proceeding)
  - Access logs: 12 months
  - System logs: 6 months
- **Storage:** Encrypted (AES-256) in ISO/IEC 27001-certified data center; immutable append-only format
- **Access control:** Restricted to authorized security and compliance personnel; audit trail of log access maintained
- **Deletion:** Automated deletion after retention period; cryptographic erasure where applicable

---

## 8. Transparency and Information to Deployers (Article 13 Alignment)

### Required Information Provided to Deployers
Deployers receive comprehensive documentation including:

1. **System description:** Purpose, capabilities, limitations, and intended use cases
2. **Performance characteristics:** 
   - Accuracy metrics (FAR, FRR, EER) disaggregated by demographic groups
   - Confidence score interpretation and recommended thresholds
   - Known failure modes (e.g., performance degradation with heavy occlusion)
3. **Risk summary:** High-level overview of identified risks and mitigation measures
4. **Data requirements:** Watchlist composition, enrollment standards, data quality expectations
5. **Operational guidelines:** Recommended human review procedures, escalation protocols, staff training requirements
6. **Legal and compliance obligations:** GDPR requirements, lawful basis for processing, data subject rights, DPO contact information
7. **Limitations and appropriate use:** Explicit statement that system is not suitable for real-time surveillance or identification of individuals not on watchlist

### Information to Data Subjects
Individuals identified by StoreSense ID are informed through:
- **Privacy notice:** Posted in stores; available online; provided upon request
- **Content:** Purpose of processing, legal basis, retention period, data subject rights (access, rectification, erasure, objection)
- **Accessibility:** Plain language; available in official EU languages; accessible format upon request

---

## 9. Human Oversight Measures (Article 14 Alignment)

### Mandatory Human Review
All positive matches (confidence ≥0.92) require manual review by authorized personnel before any action is taken. Human reviewers must:
- Visually compare the detected face with the watchlist image
- Verify the match confidence score and ranking
- Document their decision (confirmed match, false positive, inconclusive)
- Escalate to management if match is confirmed

### Reviewer Training and Competence
- **Initial training:** 8 hours; covers system operation, bias awareness, privacy obligations, and decision-making protocols
- **Annual refresher:** 2 hours; updates on system changes, case studies, and emerging risks
- **Competence assessment:** Quarterly; reviewers must achieve ≥90% accuracy on test cases
- **Staffing:** Minimum 2 reviewers per shift; no single-person decisions on confirmed matches

### Meaningful Human Control
- **Autonomy limits:** System generates alerts only; no automated actions (e.g., door locks, alerts to police)
- **Override capability:** Reviewers can override system recommendations; all overrides logged and audited
- **Escalation:** Matches involving minors, protected characteristics, or high-risk decisions escalated to management
- **Feedback loop:** Reviewer decisions used to retrain and improve model; feedback documented quarterly

---

## 10. Accuracy, Robustness, and Cybersecurity (Article 15 Alignment)

### Accuracy Maintenance
- **Continuous monitoring:** Match accuracy tracked daily; alerts triggered if performance drops >2% from baseline
- **Model retraining:** Quarterly; incorporates new watchlist enrollments and corrected false positives
- **Benchmark testing:** Annual independent evaluation against NIST FRVT standards; results published in compliance report

### Robustness and Reliability
- **Availability:** 99.5% uptime SLA; redundant systems and failover mechanisms
- **Graceful degradation:** System defaults to "no match" if confidence cannot be reliably computed; manual review required
- **Version control:** All model versions retained; rollback capability maintained for up to 2 years

### Cybersecurity Measures (ISO/IEC 27001:2022 Alignment)
- **Authentication:** Multi-factor authentication (MFA) for all user accounts; certificate-based API authentication
- **Encryption:** TLS 1.3 for data in transit; AES-256 for data at rest
- **Access control:** Role-based access control (RBAC); principle of least privilege
- **Vulnerability management:** Quarterly penetration testing; annual security audit; patch management within 30 days of release
- **Incident response:** Documented incident response plan; breach notification within 72 hours (GDPR Article 33)
- **Data minimization:** Only facial embeddings and metadata stored; original images deleted after processing

---

## 11. Conformity Assessment Route and CE Marking

### Assessment Route
StoreSense ID follows **Module B+C (Quality Assurance + Conformity Assessment)** as specified in Annex VIII of the EU AI Act for high-risk systems.

**Module B (Quality Assurance):**
- Risk management system documented and implemented
- Data governance procedures established
- Technical documentation complete and maintained
- Internal audit conducted annually

**Module C (Conformity Assessment):**
- Independent notified body assessment (where applicable under national implementation)
- Conformity assessment report generated
- CE marking affixed to system documentation and packaging

### Conformity Declaration
A **Declaration of Conformity** is issued by the deployer, confirming compliance with:
- Article 9 (Risk Management)
- Article 10 (Data Governance)
- Article 11 (Technical Documentation)
- Article 12 (Record-Keeping)
- Article 13 (Transparency)
- Article 14 (Human Oversight)
- Article 15 (Accuracy and Robustness)

---

## 12. Post-Market Monitoring Plan

### Monitoring Objectives
- Detect performance degradation, bias emergence, or unintended use
- Identify adverse incidents and near-misses
- Gather evidence for continuous improvement
- Ensure ongoing compliance with Article 9 risk management obligations

### Monitoring Activities

| Activity | Frequency | Owner | Metrics |
|----------|-----------|-------|---------|
| Performance monitoring | Daily | System admin | Accuracy, latency, error rate |
| Bias assessment | Quarterly | Data scientist | FNMR/FPR by demographic group; EER variance |
| Incident review | Monthly | DPO + Security | False positives, unauthorized access, misuse attempts |
| User feedback collection | Quarterly | Operations | Reviewer satisfaction, usability issues, suggested improvements |
| Compliance audit | Annually | Internal audit | Adherence to risk management, data governance, human oversight |
| Independent assessment | Biennially | Notified body | Conformity with EU AI Act; identification of emerging risks |

### Incident Reporting
- **Serious incidents** (e.g., false positive leading to wrongful accusation, data breach, unauthorized access) reported to competent authority within 15 days
- **Trend analysis:** Monthly review of incident patterns; corrective actions implemented if threshold exceeded (e.g., >5 false positives per 10,000 matches)
- **Corrective actions:** Documented, tested, and validated before deployment; users notified of material changes

### Feedback Integration
- User feedback and incident data inform quarterly model retraining and risk reassessment
- Changes to watchlist composition, accuracy thresholds, or operational procedures documented and communicated to all stakeholders
- Annual review of monitoring data informs next-year risk management plan

---

## Conclusion

StoreSense ID is designed and operated in accordance with the EU AI Act's high-risk system requirements. Robust governance, technical safeguards, and human oversight mechanisms ensure that facial recognition is deployed proportionately, transparently, and with meaningful human control. Continuous monitoring and post-market surveillance enable early detection of emerging risks and sustained compliance with evolving regulatory expectations.