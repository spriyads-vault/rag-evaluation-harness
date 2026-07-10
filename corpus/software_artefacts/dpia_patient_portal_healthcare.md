---
artefact_type: dpia
source: synthetic
slug: "dpia_patient_portal_healthcare"
controller: "MedPort Hellas A.E."
processing_description: "patient portal aggregating clinical records from 5 hospital systems into a single view"
data_subjects: "patients in Greece"
lawful_basis: "Article 9(2)(h) preventive medicine and management of health systems"
risk_keywords: "Article 9 special category, cross-controller transfers, breach notification under NIS2"
---

# DPIA — MedPort Hellas A.E.

**Patient Portal Clinical Records Aggregation**

| **Document Control** | |
|---|---|
| **Version** | 1.0 |
| **Date of Assessment** | 15 January 2025 |
| **Assessor** | Data Protection Officer, MedPort Hellas A.E. |
| **Next Review Date** | 15 January 2026 or upon material change |
| **Status** | Final |

---

## 1. Description of the Processing

### 1.1 Overview

MedPort Hellas A.E. ("the Controller") operates a patient-facing web and mobile portal ("MedPort Portal") that aggregates clinical records from five independent hospital systems across Greece:
- Agia Sophia Children's Hospital (Athens)
- Hippokration General Hospital (Athens)
- Papageorgiou Hospital (Thessaloniki)
- University Hospital of Patras
- Rion Hospital (Patras)

### 1.2 Processing Activities

1. **Data Collection**: Patients authorise the Controller to retrieve their electronic health records (EHRs) from each hospital's system via secure API connections.
2. **Data Aggregation**: Clinical records (diagnoses, medications, laboratory results, imaging reports, vaccination history) are consolidated into a unified patient dashboard.
3. **Storage**: Records are stored in the Controller's centralised database (hosted on EU-based cloud infrastructure).
4. **Access & Display**: Patients access their aggregated records via the Portal; clinicians at participating hospitals may also access records with patient consent.
5. **Data Retention**: Records retained for the duration of the patient relationship plus 7 years post-discharge (per Greek health law requirements).

### 1.3 Scope

- **Data Subjects**: Approximately 850,000 patients across the five hospital networks.
- **Geographic Scope**: Greece (EU).
- **Processing Duration**: Ongoing; initial deployment Q2 2025.
- **Frequency**: Continuous synchronisation (daily batch updates + real-time API calls for active users).

---

## 2. Necessity and Proportionality Assessment

### 2.1 Necessity

The processing is necessary to:
- Enable patients to access a consolidated view of their medical history across fragmented hospital systems, improving care continuity and patient autonomy.
- Support clinicians in making informed treatment decisions by providing complete clinical context.
- Reduce duplicate testing and medication errors arising from siloed records.
- Facilitate compliance with Greek health information exchange directives and EU interoperability requirements (eHealth Digital Europe Programme).

### 2.2 Proportionality

The Controller has assessed less intrusive alternatives:
- **Single-hospital portals**: Insufficient; patients attend multiple hospitals and require unified access.
- **Patient-mediated exchange**: Burdensome; patients cannot reliably compile and verify records.
- **Federated query model** (without centralised storage): Considered but rejected due to performance constraints and inability to support offline access.

The centralised aggregation model is proportionate because:
- Data collection is limited to clinically necessary fields.
- Access is restricted to authenticated patients and authorised clinicians.
- Retention periods align with legal and clinical requirements.
- Technical and organisational safeguards (Section 6) minimise unnecessary exposure.

---

## 3. Lawful Basis Analysis

### 3.1 Claimed Basis: Article 9(2)(h)

The Controller relies on **Article 9(2)(h)** (processing necessary for preventive medicine and management of health systems) as the lawful basis for processing special category data.

**Justification:**
- The aggregated portal directly supports preventive care (patients can monitor chronic conditions; clinicians can identify preventive interventions).
- The system enhances health system management by reducing fragmentation and improving resource allocation.
- Greek Law 4625/2019 (transposing the eHealth Directive) explicitly permits such processing for interoperability purposes.

### 3.2 Secondary Basis: Article 6(1)(c)

Processing of non-special-category data (e.g., patient name, contact details) is also lawful under **Article 6(1)(c)** (legal obligation) insofar as Greek health law mandates record-keeping and patient access rights.

### 3.3 Consent Considerations

While Article 9(2)(h) does not require consent, the Controller obtains **explicit, informed consent** from patients before accessing their hospital records, as a matter of best practice and to enhance transparency. This consent is separate from the lawful basis but strengthens the legitimacy of the processing.

---

## 4. Categories of Personal Data and Special Categories (Article 9)

### 4.1 Special Category Data

The processing involves extensive **health data** (Article 9(1)), including:
- Diagnoses and clinical notes
- Medication prescriptions and dispensing records
- Laboratory and pathology results
- Imaging reports and radiological findings
- Vaccination and immunisation records
- Psychiatric/mental health records (where applicable)
- Genetic data (if genomic testing results are included)

### 4.2 Non-Special Data

- Patient name, date of birth, national ID number
- Contact details (email, phone, address)
- Hospital identifiers and admission dates
- Insurance information

### 4.3 Data Minimisation

The Controller has applied strict data minimisation:
- Only clinically relevant fields are aggregated (not administrative metadata, billing codes, or staff notes).
- Imaging data is referenced via links to hospital systems rather than copied.
- Genetic data is excluded unless explicitly consented to by the patient.

---

## 5. Identified Risks to Rights and Freedoms of Data Subjects

### 5.1 Risk 1: Unauthorised Access to Health Data (High)

**Scenario:** Breach of the Controller's centralised database exposes health records of 850,000 patients.

**Impact:**
- Severe privacy violation (Article 32 breach).
- Potential discrimination (employment, insurance).
- Psychological harm and loss of trust.
- Regulatory fines (up to €20 million or 4% of global turnover).

**Likelihood:** Medium (centralised storage is an attractive target; healthcare systems are frequently targeted).

### 5.2 Risk 2: Unauthorised Disclosure to Third Parties (Medium-High)

**Scenario:** Hospital staff or cloud provider employees access records without authorisation; data is sold to insurers or pharmaceutical companies.

**Impact:**
- Violation of data subject rights (Article 17 right to erasure, Article 21 right to object).
- Chilling effect on patient disclosure (patients may withhold sensitive information).
- Breach of Article 9 restrictions on secondary use.

**Likelihood:** Medium (insider threats; inadequate access controls).

### 5.3 Risk 3: Data Integrity Compromise (Medium)

**Scenario:** Malicious actor modifies clinical records (e.g., alters medication lists or allergy information).

**Impact:**
- Patient safety risk (incorrect treatment decisions).
- Loss of data integrity and reliability.
- Liability for harm caused by reliance on corrupted data.

**Likelihood:** Low-Medium (requires sophisticated attack; mitigated by audit trails).

### 5.4 Risk 4: Cross-Controller Data Sharing Without Adequate Safeguards (High)

**Scenario:** Hospital systems (independent controllers) share patient data with the Portal without clear data processing agreements; data flows lack transparency.

**Impact:**
- Violation of Article 5(1)(a) (transparency principle).
- Unclear responsibility for data subject rights requests.
- Potential GDPR violations by hospital controllers.
- Regulatory action against both Controller and hospitals.

**Likelihood:** Medium (common in healthcare; legacy systems lack formal DPAs).

### 5.5 Risk 5: NIS2 Incident Reporting Gaps (Medium)

**Scenario:** A cyber-incident occurs but is not properly classified or reported under NIS2 timelines (24 hours to competent authority, 72 hours to data subjects under GDPR).

**Impact:**
- Failure to meet NIS2 reporting obligations (Directive (EU) 2022/2555).
- Regulatory penalties from Greek National Cybersecurity Authority (EKPA).
- Reputational damage and loss of patient trust.
- Compounded GDPR fines for delayed breach notification.

**Likelihood:** Medium (complex incident classification; multiple reporting channels).

### 5.6 Risk 6: Inadequate Data Subject Rights Handling (Medium)

**Scenario:** Patient requests access to their aggregated records (Article 15) or erasure (Article 17), but the Controller cannot efficiently retrieve or delete data across five hospital systems.

**Impact:**
- Violation of Article 15/17 timelines (30 days + 2-month extension).
- Regulatory action for non-compliance.
- Patient frustration and loss of trust.

**Likelihood:** Medium-High (technical complexity of multi-system deletion).

---

## 6. Measures to Mitigate Risks (Technical and Organisational)

### 6.1 Technical Measures

| Risk | Measure | Implementation |
|---|---|---|
| Unauthorised Access | Encryption at rest (AES-256) and in transit (TLS 1.3) | All data encrypted; keys managed via HSM (Hardware Security Module) |
| Unauthorised Access | Multi-factor authentication (MFA) | Mandatory MFA for all user accounts; FIDO2 tokens for high-risk users |
| Unauthorised Access | Role-based access control (RBAC) | Granular permissions; clinicians access only records of their patients |
| Data Integrity | Immutable audit logs | All data access and modifications logged; tamper-evident logging via blockchain-backed ledger |
| Data Integrity | Cryptographic checksums | SHA-256 checksums for all records; integrity verified on retrieval |
| Unauthorised Disclosure | Data masking | Sensitive fields (e.g., psychiatric diagnoses) masked by default; revealed only with explicit patient consent |
| Unauthorised Disclosure | Differential privacy | Aggregated analytics use differential privacy to prevent re-identification |
| NIS2 Compliance | Intrusion detection system (IDS) | Real-time monitoring for anomalous access patterns; automated alerting |
| NIS2 Compliance | Incident response playbook | Documented procedures for classification, escalation, and reporting; 24-hour incident response team |
| Data Subject Rights | Automated deletion workflows | Scheduled jobs to cascade deletion requests to hospital systems; 30-day SLA |

### 6.2 Organisational Measures

1. **Data Processing Agreements (DPAs)**
   - Formal DPAs executed with all five hospital systems, clarifying roles (controller vs. processor), data flows, and liability.
   - DPAs include mandatory clauses on sub-processor notification, data subject rights, and incident reporting.

2. **Staff Training**
   - Annual GDPR and data protection training for all employees.
   - Quarterly security awareness training (phishing simulations, social engineering).
   - Role-specific training for developers (secure coding), operations (incident response), and clinical staff (patient confidentiality).

3. **Privacy by Design**
   - Data minimisation enforced at schema level (unnecessary fields excluded).
   - Privacy impact assessments conducted for all new features.
   - Default privacy settings favour data subjects (e.g., records not shared with third parties unless explicitly consented).

4. **Vendor Management**
   - Cloud provider (AWS/Azure) assessed for ISO 27001 and SOC 2 Type II compliance.
   - Processor agreements include mandatory security requirements, audit rights, and incident notification obligations.
   - Annual security audits and penetration testing.

5. **Incident Response & NIS2 Readiness**
   - Incident response team established; on-call 24/7.
   - Incident classification matrix aligned with NIS2 definitions (essential service disruption, personal data breach, etc.).
   - Automated escalation to Greek National Cybersecurity Authority (EKPA) and Hellenic Data Protection Authority (HDPA) within 24 hours of incident discovery.
   - Breach notification templates pre-drafted; legal review process streamlined to meet 72-hour GDPR deadline.

6. **Data Subject Rights Fulfillment**
   - Dedicated rights request portal; automated acknowledgment within 48 hours.
   - Technical infrastructure to support access requests (data export in machine-readable format, CSV/JSON).
   - Deletion workflows tested quarterly; SLA of 30 days for full deletion across all systems.

---

## 7. Consultation: DPO Opinion and Prior Consultation with Supervisory Authority

### 7.1 DPO Opinion

The Data Protection Officer of MedPort Hellas A.E. has reviewed this DPIA and **approves the processing** subject to the following conditions:

1. **Mandatory Implementation of Mitigations**: All technical and organisational measures in Section 6 must be fully implemented before the Portal goes live.
2. **Explicit Consent**: Patient consent for data access must be granular (patients can consent to specific hospital systems and data categories).
3. **Regular Audits**: Annual independent security audits and GDPR compliance audits.
4. **DPA Review**: All hospital DPAs must be reviewed and approved by the DPO before data flows commence.

**DPO Signature:** [Signature] **Date:** 15 January 2025

### 7.2 Prior Consultation with Supervisory Authority

Given the **high-risk nature** of the processing (special category data, large-scale aggregation, cross-controller transfers), the Controller has initiated **prior consultation** with the Hellenic Data Protection Authority (HDPA) under **Article 36(4)**.

**Consultation Status:** Formal request submitted 10 January 2025; awaiting HDPA guidance on:
- Adequacy of the lawful basis (Article 9(2)(h)) in the Greek context.
- Sufficiency of cross-controller safeguards.
- NIS2 incident reporting obligations for healthcare operators.

**Expected Response:** February 2025.

---

## 8. Data Subject Rights Handling

### 8.1 Right of Access (Article 15)

- **Mechanism**: Automated portal request form; data exported in CSV/JSON format within 30 days.
- **Scope**: Patients receive copies of all aggregated records plus metadata (access logs, processing purposes).
- **Limitations**: Clinician notes that would harm third parties may be redacted (Article 15(4)).

### 8.2 Right to Rectification (Article 16)

- **Mechanism**: Patients can flag inaccuracies; requests routed to originating hospital for correction.
- **Timeline**: 30 days; hospital responsible for updating source system.
- **Notification**: Patient notified once correction confirmed.

### 8.3 Right to Erasure (Article 17)

- **Scope**: Patients can request deletion of records from the Portal; cascading deletion to hospital systems where legally permissible.
- **Limitations**: Retention required by Greek health law (7 years post-discharge) may prevent full erasure; patients informed of legal constraints.
- **Mechanism**: Automated deletion workflows; audit trail retained for compliance verification.

### 8.4 Right to Object (Article 21)

- **Scope**: Patients can object to processing for preventive medicine purposes (though Article 9(2)(h) processing may continue if necessary for health system management).
- **Mechanism**: Objection form; Controller assesses necessity and responds within 30 days.

### 8.5 Right to Data Portability (Article 20)

- **Scope**: Patients can request their data in machine-readable format for transfer to another service provider.
- **Format**: Structured, commonly-used format (HL7 FHIR standard).
- **Timeline**: 30 days.

---

## 9. International Transfers (if any) and Safeguards (SCCs, TIAs)

### 9.1 Current Scope

**No international transfers are planned.** All data is stored and processed within the EU (cloud infrastructure hosted in Frankfurt, Germany, or Dublin, Ireland).

### 9.2 Future Transfers (Contingency)

Should the Controller expand to non-EU jurisdictions, the following safeguards would apply:

1. **Standard Contractual Clauses (SCCs)**: Transfer Impact Assessment (TIA) conducted per *Schrems II* requirements.
2. **Supplementary Measures**: Encryption, pseudonymisation, and access restrictions to ensure data remains protected under EU standards.
3. **Adequacy Decisions**: Transfers only to jurisdictions with EU adequacy decisions (e.g., UK post-Brexit, Japan, South Korea).

### 9.3 Cloud Provider Compliance

The Controller's cloud provider (AWS/Azure) operates EU data centres and has committed to:
- No transfer of EU personal data outside the EU without explicit consent.
- Compliance with EU Schrems II standards.
- Cooperation with EU law enforcement under mutual legal assistance treaties (not unilateral US surveillance laws).

---

## 10. Retention and Deletion

### 10.1 Retention Schedule

| Data Category | Retention Period | Legal Basis |
|---|---|---|
| Active patient records | Duration of patient relationship + 7 years post-discharge | Greek Law 2071/1992 (Health Records) |