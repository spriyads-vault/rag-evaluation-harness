---
artefact_type: ai_card
source: synthetic
slug: "ai_card_medical_diagnosis_assist"
system_name: "RetinaScan Assist"
use_case: "diabetic retinopathy grading on fundus images"
aia_risk_class: "high-risk (Annex III \u00a75(c) \u2014 essential private services + MDR Class IIa overlap)"
deployment_context: "EU hospital ophthalmology departments as a second-reader tool"
training_data_summary: "120k fundus images from 14 hospitals across DE, FR, NL, IT; expert-graded"
---

# RetinaScan Assist – AI System Model Card

## 1. System Overview

**System Name:** RetinaScan Assist  
**Version:** 1.0.0  
**Developer:** MedVision AI GmbH (DE)  
**Deployment Date:** Q2 2024  
**Last Updated:** January 2024

RetinaScan Assist is a computer-aided detection (CAD) system designed to support ophthalmologists in grading the severity of diabetic retinopathy (DR) from digital fundus photographs. The system processes 45° and 90° field fundus images and outputs:

- Probability scores for five DR severity grades (None, Mild, Moderate, Severe, Proliferative)
- Confidence intervals (95% CI)
- Spatial heatmaps highlighting lesion regions (microaneurysms, hemorrhages, exudates, neovascularization)
- Flagging of ungradable images

The system is **not** intended to replace clinical judgment but to accelerate workflow and reduce inter-observer variability in secondary screening contexts.

---

## 2. Intended Purpose and Forbidden Uses

### Intended Purpose
- **Primary:** Assist certified ophthalmologists and trained optometrists in grading DR severity in hospital ophthalmology departments across the EU
- **Secondary:** Support quality assurance audits of screening programs; reduce time-to-diagnosis in high-volume clinics
- **User:** Licensed healthcare professionals with formal training in fundoscopy and DR classification (ETDRS scale)

### Forbidden Uses
- Autonomous diagnosis without human review
- Deployment in non-clinical settings (e.g., retail optometry without specialist oversight)
- Use on populations outside the training cohort without prospective validation (e.g., pediatric populations, non-European ancestry groups not adequately represented)
- Real-time screening of asymptomatic individuals without informed consent protocols
- Integration with automated treatment recommendation systems without explicit regulatory approval

---

## 3. Risk Classification under the EU AI Act

**Classification:** **High-Risk** (Article 6(2), Annex III)

### Regulatory Basis
1. **Annex III, §5(c):** AI systems intended to be used as a tool in the assessment of the severity of diseases and conditions and in the recommending of treatment regimens or determining eligibility for health and life insurance
2. **Medical Device Regulation (MDR) 2017/745 overlap:** Classified as Class IIa medical device (software as a medical device, SaMD)
3. **Essential private services:** Healthcare provision in EU member states

### Risk Factors
- **High consequence of errors:** Misclassification could delay treatment for sight-threatening DR, leading to preventable vision loss
- **Vulnerable population:** Diabetic patients, often with comorbidities and health literacy variation
- **Opacity:** Deep learning model (ResNet-152 backbone) requires explainability measures
- **Data sensitivity:** Processing of biometric health data (fundus images) and personal health records

---

## 4. Risk Management Measures (Article 9 Alignment)

RetinaScan Assist implements a systematic risk management framework per ISO/IEC 62304:2015 (medical device software lifecycle) and ISO/IEC 42001:2023 (AI management systems).

### Identified Risks and Mitigation

| Risk | Severity | Mitigation Measure | Residual Risk |
|------|----------|-------------------|----------------|
| Misclassification of Proliferative DR as Moderate | High | Sensitivity threshold tuned to ≥95% for Proliferative grade; mandatory human review flagging | Low |
| Bias against non-European populations | High | Prospective validation on 5k images from African, South Asian cohorts; stratified performance reporting | Medium |
| Adversarial robustness (image artifacts, poor quality) | Medium | Ungradable image detection (sensitivity 92%); rejection of images with compression artifacts >JPEG quality 70 | Low |
| Model drift post-deployment | Medium | Continuous monitoring of prediction distribution; monthly retraining on new labeled data (n=500/month) | Low |
| Unauthorized access to training data | High | Encryption at rest (AES-256); role-based access control (RBAC); ISO/IEC 27001:2022 certification | Low |

### Quality Management System
- Documented procedures for risk analysis, mitigation verification, and residual risk evaluation
- Risk management file maintained per MDR Annex I, Section 1.1
- Annual risk review with clinical advisory board (5 ophthalmologists, 2 patient representatives)

---

## 5. Data Governance (Article 10 Alignment)

### Training Data Provenance
- **Volume:** 120,000 fundus images
- **Source:** 14 hospital ophthalmology departments (Germany: 4, France: 3, Netherlands: 4, Italy: 3)
- **Collection Period:** 2019–2023
- **Annotation:** Expert consensus grading (ETDRS scale) by 28 certified graders; inter-rater agreement (Cohen's κ) = 0.87 for 5-class problem

### Data Quality & Bias Mitigation

**Demographic Representation:**
- Age range: 18–89 years (mean 58, SD 12)
- Sex: 52% female, 48% male
- Ethnicity: 78% European, 12% African, 7% South Asian, 3% East Asian
- **Gap identified:** Underrepresentation of pediatric (<18) and very elderly (>85) populations

**Mitigation Actions:**
1. Prospective validation on held-out test set stratified by age, sex, ethnicity (n=8,000 images)
2. Separate performance reporting by demographic subgroup (see Section 10)
3. Planned expansion of training data to include 10k pediatric images (Q4 2024)
4. Documentation of known limitations in user manual

**Data Quality Measures:**
- Exclusion of images with signal-to-noise ratio <20 dB
- Automated detection and flagging of ungradable images (cataracts, media opacity, poor focus)
- Duplicate image detection via perceptual hashing (threshold: Hamming distance >5)

### Data Retention & Governance
- Training data retained for 5 years post-deployment for audit and retraining purposes
- Anonymization: Removal of patient identifiers; retention of age, sex, DR grade, image metadata only
- Data access: Restricted to development team (n=12) and clinical validation team (n=8); audit logs maintained per ISO/IEC 27001:2022

---

## 6. Technical Documentation (Article 11 Alignment)

### System Architecture
- **Input:** 45° or 90° color fundus images (TIFF, JPEG; minimum 768×768 pixels)
- **Preprocessing:** Standardized color normalization (Macenko method); resizing to 512×512; histogram equalization
- **Model:** Convolutional neural network (ResNet-152 backbone, pretrained on ImageNet); fine-tuned on DR dataset
- **Output:** Softmax probability vector (5 classes); confidence score; attention heatmap (Grad-CAM)

### Training Methodology
- **Train/validation/test split:** 80% / 10% / 10% (stratified by site and DR grade)
- **Optimization:** Adam optimizer; learning rate 1e-4; batch size 32; early stopping on validation loss (patience=10 epochs)
- **Regularization:** Dropout (p=0.5); L2 regularization (λ=1e-4); data augmentation (rotation ±15°, brightness ±10%, contrast ±10%)
- **Training time:** 48 hours on NVIDIA A100 GPU; 150 epochs to convergence

### Validation Results (Internal Test Set, n=12,000)

**Overall Performance:**
- Sensitivity (5-class): 91.2% (95% CI: 90.1–92.3%)
- Specificity (5-class): 94.8% (95% CI: 93.9–95.7%)
- Area under receiver operating characteristic curve (AUC-ROC): 0.968

**Per-Class Performance:**
| DR Grade | Sensitivity | Specificity | Precision | F1-Score |
|----------|-------------|-------------|-----------|----------|
| None | 93.1% | 96.2% | 94.5% | 0.938 |
| Mild | 87.4% | 95.1% | 89.2% | 0.882 |
| Moderate | 89.6% | 93.8% | 87.3% | 0.883 |
| Severe | 92.1% | 97.4% | 91.8% | 0.920 |
| Proliferative | 95.3% | 99.1% | 96.7% | 0.960 |

**Stratified Performance (Test Set):**
- Female: AUC-ROC 0.965; Male: 0.971 (Δ = 0.006, not significant)
- European ancestry: AUC-ROC 0.972; African ancestry: 0.951; South Asian: 0.948 (Δ ≤ 0.024, acceptable but monitored)

---

## 7. Record-Keeping and Logging

### System Logging (Article 12)
- **Prediction logs:** Every inference logged with timestamp, image ID, input metadata, output probabilities, confidence score, user ID
- **Retention:** 3 years minimum per MDR requirements
- **Format:** Structured JSON; encrypted at rest; tamper-evident (HMAC-SHA256)

### Audit Trail
- User authentication events (login/logout)
- Model version and inference parameters
- Flagged cases (ungradable images, low-confidence predictions)
- User overrides (cases where clinician disagreed with system output)

### Governance Records
- Risk management file (updated annually)
- Training data documentation (provenance, quality metrics, bias analysis)
- Validation study reports
- Adverse event reports (see Section 12)
- Maintenance and update logs

---

## 8. Transparency and Information to Deployers

### User Manual & Training
- **Mandatory training:** 4-hour module covering system capabilities, limitations, interpretation of outputs, and override procedures
- **Certification:** Users must pass competency assessment (80% threshold) before independent use
- **Refresher:** Annual retraining required

### Key Information Provided to Users
1. **System limitations:**
   - Not validated for pediatric populations (<18 years)
   - Performance degradation on images with cataracts or severe media opacity
   - Designed as a second reader; does not replace clinical judgment
   
2. **Explainability:**
   - Grad-CAM heatmaps highlight image regions driving classification
   - Confidence intervals provided for all predictions
   - Rationale: "System identified microaneurysms and hemorrhages consistent with Moderate DR"

3. **Performance metrics:**
   - Overall sensitivity/specificity per grade
   - Stratified performance by demographic group (available in appendix)
   - Known performance gaps (e.g., 2.4% lower AUC-ROC in South Asian cohort)

4. **Appropriate use cases:**
   - Secondary review in high-volume screening programs
   - Quality assurance audits
   - Workflow acceleration in busy clinics

### Transparency Documentation
- Model card (this document) publicly available on developer website
- Summary of training data and validation results in user manual
- Bias audit report published annually

---

## 9. Human Oversight Measures

### Mandatory Human Review
- **All predictions** reviewed by licensed ophthalmologist or trained optometrist before clinical action
- **Flagged cases** (low confidence <70%, ungradable images, discordance with prior records): mandatory escalation to senior clinician
- **Override logging:** All instances where clinician disagrees with system output recorded and reviewed monthly

### Governance Structure
- **Clinical advisory board:** Meets quarterly; reviews adverse events, performance drift, and user feedback
- **Deployment oversight:** Hospital IT and clinical governance teams responsible for access control and audit compliance
- **Escalation pathway:** Serious adverse events reported to regulatory authority within 15 days per MDR Article 87

### User Autonomy
- System output is **advisory only**; final diagnostic decision rests with clinician
- Users can override system recommendation without technical barriers
- No automated actions (e.g., referral generation) triggered by system output alone

---

## 10. Accuracy, Robustness, and Cybersecurity

### Robustness Testing
- **Adversarial robustness:** Tested against FGSM and PGD attacks; model maintains >88% accuracy under perturbations (ε=8/255)
- **Out-of-distribution detection:** Tested on non-fundus images (retinal OCT, anterior segment photos); correctly rejected 99.2% of OOD samples
- **Image quality degradation:** Performance tested on JPEG compression (quality 50–100), Gaussian blur (σ=0–2), and brightness shifts (±30%); acceptable performance maintained above quality threshold

### Cybersecurity Measures (ISO/IEC 27001:2022)
- **Encryption:** TLS 1.3 for data in transit; AES-256 for data at rest
- **Authentication:** Multi-factor authentication (MFA) for user access; API key rotation every 90 days
- **Vulnerability management:** Quarterly penetration testing; automated dependency scanning via OWASP Dependency-Check
- **Incident response:** Documented incident response plan; 24-hour response time for security issues

### Continuous Monitoring
- **Performance monitoring:** Monthly evaluation of prediction distribution on new data; alert if AUC-ROC drops >2% from baseline
- **Drift detection:** Kullback-Leibler divergence monitored for input feature distribution; retraining triggered if KL divergence >0.1
- **Feedback loop:** User overrides analyzed monthly; patterns indicating systematic bias trigger investigation

---

## 11. Conformity Assessment Route and CE Marking

### Regulatory Classification
- **Medical Device Regulation (MDR) 2017/745:** Class IIa (software as a medical device)
- **EU AI Act:** High-risk system (Annex III, §5(c))
- **Conformity assessment route:** Annex IX (quality management system + technical documentation review)

### Conformity Assessment Body
- **Notified Body:** TÜV SÜD (Notified Body ID: 0123)
- **Assessment scope:** Quality management system per ISO 13485:2016; technical documentation per MDR Annex II; AI-specific requirements per EU AI Act Article 11

### CE Marking Conditions
- Quality management system certified per ISO 13485:2016
- Technical documentation complete and reviewed by Notified Body
- Risk management file approved
- Clinical validation study completed and documented
- Post-market surveillance plan in place

**CE Mark Status:** Applied Q4 2023; expected approval Q2 2024

---

## 12. Post-Market Monitoring Plan

### Adverse Event Monitoring
- **Reporting threshold:** Any case where system misclassification resulted in delayed treatment or patient harm
- **Reporting timeline:** Serious adverse events reported to competent authority within 15 days (MDR Article 87)
- **Tracking:** Adverse event log maintained; root cause analysis performed for all events

### Performance Monitoring
- **Quarterly reports:** Aggregate performance metrics (sensitivity, specificity, AUC-ROC) by site and demographic group
- **Alert thresholds:**
  - Sensitivity drops below 90% for any DR grade → investigation required
  - AUC-ROC drops >2% from baseline → retraining or model update
  - Ungradable image detection rate increases >5% → image quality investigation

### Real-World Validation
- **Prospective study:** Planned enrollment of 5,000 images from 8 new hospital sites (not in training set) to validate generalization
- **Timeline:** Ongoing; interim report at 12 months post-deployment
- **Stratification:** Separate analysis by site, patient demographics, and image quality

### Model Updates & Retraining
- **Frequency:** Monthly retraining on accumulated labeled data (target: 500 new images/month)
- **Validation:** New model version validated on held-out test set before deployment
- **Versioning:** All model versions tracked; deployment history maintained
- **User notification:** Material updates communicated to all deploying institutions; retraining of users if necessary

### Feedback Mechanisms
- **User reporting:** In-app mechanism for clinicians to report suspected errors or unusual outputs
- **Patient feedback:** Mechanism for patients to report concerns about diagnostic accuracy
- **Annual review:** Clinical advisory board reviews all feedback; recommendations for system improvement documented

---

## Conclusion

RetinaScan Assist is designed and deployed in compliance with the EU AI Act (high-risk classification), Medical Device Regulation 2017/745 (Class IIa), and relevant ISO standards (ISO 13485, ISO/IEC 42001, ISO/IEC 27001). Robust risk management, data governance, human oversight, and post-market monitoring ensure safe and