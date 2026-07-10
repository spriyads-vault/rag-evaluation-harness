---
artefact_type: dpia
source: synthetic
slug: "dpia_marketing_personalisation"
controller: "Nordwind Travel AB"
processing_description: "real-time bidding integration for re-marketing using shared user identifiers"
data_subjects: "EU website visitors"
lawful_basis: "Article 6(1)(a) consent collected via CMP"
risk_keywords: "IAB TCF, joint controllership, IAB Europe ruling fallout"
---

# DPIA — Nordwind Travel AB

**Document Reference:** DPIA-2024-RTB-001  
**Date of Completion:** 15 January 2024  
**Last Reviewed:** 15 January 2024  
**Next Review Date:** 15 January 2025  
**Prepared by:** Data Protection Team  
**Approved by:** Data Protection Officer (DPO)

---

## 1. Description of the processing

**Controller:** Nordwind Travel AB, a Swedish travel and tourism booking platform.

**Processing Operation:** Real-time bidding (RTB) integration for re-marketing campaigns using shared user identifiers (including hashed email addresses, cookie IDs, and IAB-standardized identifiers).

**Scope:**
- Nordwind Travel AB operates an EU-facing website (nordwindtravel.eu) and mobile application.
- When EU website visitors browse travel packages or abandon bookings, their identifiers are transmitted to demand-side platforms (DSPs) and ad exchanges in real-time.
- These identifiers enable third-party advertisers to display targeted re-marketing advertisements across publisher networks.
- The processing involves multiple parties: Nordwind Travel AB (controller), DSPs, ad exchanges, and publishers (potential joint controllers or processors).

**Data Subjects:** EU website visitors aged 18+, estimated 2.5 million annual unique visitors across EU member states.

**Frequency and Duration:** Continuous; identifiers retained for re-marketing purposes for up to 90 days from last site visit.

---

## 2. Necessity and proportionality assessment

**Necessity:**
Nordwind Travel AB claims that RTB-based re-marketing is necessary to:
- Recover abandoned bookings (estimated 65% of site visitors do not complete purchase).
- Maintain competitive positioning in the travel sector.
- Optimize marketing spend allocation.

**Proportionality Analysis:**

| Criterion | Assessment |
|-----------|------------|
| **Legitimate aim** | Commercial interest in re-marketing is recognized under GDPR recital 47, but must be balanced against data subject rights. |
| **Data minimization** | Sharing full identifiers (including hashed emails) with multiple DSPs exceeds what is necessary for re-marketing. Aggregated or anonymized cohort signals would be less intrusive. |
| **Scope of recipients** | Sharing with 12+ DSPs and ad exchanges creates unnecessary proliferation of data access. |
| **Retention period** | 90-day retention is proportionate for re-marketing; longer periods would not be justified. |
| **Less restrictive alternatives** | First-party cookie re-marketing (via owned channels) or contextual advertising would achieve similar commercial goals with lower privacy impact. |

**Conclusion:** The processing as currently designed is **not fully proportionate**. Measures to reduce scope and recipient numbers are recommended (see Section 6).

---

## 3. Lawful basis analysis

**Claimed Basis:** Article 6(1)(a) GDPR — explicit consent via Consent Management Platform (CMP).

**Critical Issues:**

1. **IAB TCF Compliance Uncertainty:**
   - Nordwind Travel AB relies on the IAB Transparency & Consent Framework (TCF v2.2) for consent collection.
   - Following the Belgian DPA's December 2023 decision and the IAB Europe ruling (Case C-252/23, CJEU), the legal validity of TCF-based consent is contested.
   - The CJEU has indicated that pre-ticked consent boxes and bundled consent structures may not satisfy Article 7 GDPR requirements for freely given consent.
   - **Risk:** Consent collected via current CMP implementation may not be valid under GDPR.

2. **Joint Controllership Implications:**
   - DSPs and ad exchanges exercise independent control over data processing (e.g., matching identifiers, building audience segments, determining retention).
   - Under Article 26 GDPR, Nordwind Travel AB and DSP partners may be joint controllers.
   - Current Data Processing Agreements (DPAs) do not clearly establish joint controller relationships or define respective responsibilities.
   - **Risk:** Absence of joint controller agreements undermines transparency and accountability.

3. **Alternative Lawful Bases:**
   - Article 6(1)(f) GDPR (legitimate interest) may be more robust, provided a balancing test demonstrates that re-marketing interests outweigh data subject privacy expectations.
   - However, Article 6(1)(f) does not eliminate the need for transparency and data subject rights (Articles 13–14).

**Recommendation:** Conduct urgent review of CMP configuration and consider transitioning to Article 6(1)(f) as primary basis, with consent as supplementary mechanism.

---

## 4. Categories of personal data and special categories (Article 9)

**Personal Data Processed:**

| Category | Examples | Sensitivity |
|----------|----------|-------------|
| **Identifiers** | Hashed email addresses, cookie IDs (e.g., Google Gid, The Trade Desk UID) | Medium–High |
| **Behavioral data** | Pages visited, search queries, booking stage reached, device type | Medium |
| **Inferred data** | Travel destination preferences, budget range, travel frequency | Medium |
| **Location data** | Approximate IP-based location (country/region level) | Medium |
| **Device identifiers** | Mobile advertising IDs (IDFA, AAID) | Medium |

**Special Categories (Article 9):**
- No explicit processing of special category data (race, ethnicity, political opinions, religious beliefs, health, biometric, or genetic data).
- **Risk:** Inferred health data (e.g., travel to medical tourism destinations) may constitute indirect special category processing. Mitigation: exclude health-related inferences from audience segments.

---

## 5. Identified risks to rights and freedoms of data subjects

### 5.1 Consent Validity Risk (High)
- **Risk:** IAB TCF consent may not satisfy Article 7 GDPR following IAB Europe ruling and Belgian DPA precedent.
- **Impact:** Processing lacks valid lawful basis; data subjects' right to withdraw consent (Article 7(3)) may be unenforceable.
- **Likelihood:** High (regulatory guidance increasingly critical of TCF).

### 5.2 Lack of Transparency (High)
- **Risk:** Data subjects are not adequately informed about RTB participation, recipient identities, or cross-border transfers.
- **Impact:** Violation of Articles 13–14 GDPR; data subjects cannot exercise rights (access, erasure, portability).
- **Likelihood:** High (current privacy notice does not itemize DSPs or explain RTB mechanics).

### 5.3 Joint Controllership Ambiguity (High)
- **Risk:** Absence of joint controller agreements creates unclear responsibility allocation.
- **Impact:** Data subjects cannot identify responsible parties; controller accountability is diffused.
- **Likelihood:** High (DSPs exercise independent processing decisions).

### 5.4 Identifier Re-identification Risk (Medium–High)
- **Risk:** Hashed identifiers can be re-identified through linkage attacks or rainbow table lookups, especially when combined with behavioral data.
- **Impact:** Pseudonymized data may revert to personal data; re-identification enables profiling.
- **Likelihood:** Medium (hashing is reversible; behavioral data aids re-identification).

### 5.5 International Transfer Risks (Medium)
- **Risk:** DSPs and ad exchanges operate in the US; transfers lack adequate safeguards post-Schrems II.
- **Impact:** Inadequate data protection in destination; potential GDPR violations.
- **Likelihood:** Medium–High (US surveillance laws create structural inadequacy).

### 5.6 Profiling and Automated Decision-Making (Medium)
- **Risk:** RTB-driven audience segmentation may constitute profiling under Article 4(4) GDPR.
- **Impact:** Data subjects may be subject to automated decisions affecting their access to services (e.g., price discrimination in travel booking).
- **Likelihood:** Medium (audience segments influence ad targeting and pricing algorithms).

### 5.7 Data Retention and Deletion Risks (Medium)
- **Risk:** DSPs may retain identifiers beyond stated 90-day period; deletion requests may not be honored across all recipients.
- **Impact:** Prolonged exposure; inability to exercise right to erasure (Article 17).
- **Likelihood:** Medium (DSP data retention practices are opaque).

---

## 6. Measures to mitigate risks (technical and organisational)

### 6.1 Lawful Basis Remediation
- **Action:** Transition from Article 6(1)(a) to Article 6(1)(f) as primary basis; conduct balancing test per EDPB Guidelines 3/2019.
- **Timeline:** Complete by 31 March 2024.
- **Responsibility:** DPO and Legal Team.

### 6.2 CMP Reconfiguration
- **Action:** Audit current CMP (e.g., OneTrust, TrustArc) for IAB TCF compliance; remove pre-ticked boxes; implement granular consent per DSP.
- **Action:** Ensure consent withdrawal mechanism is as easy as consent grant (Article 7(4)).
- **Timeline:** Complete by 28 February 2024.
- **Responsibility:** Marketing and DPO.

### 6.3 Joint Controller Agreements
- **Action:** Execute Article 26 GDPR joint controller agreements with all DSPs and ad exchanges, specifying:
  - Respective roles and responsibilities.
  - Data retention periods and deletion procedures.
  - Data subject rights fulfillment mechanisms.
  - Liability allocation.
- **Timeline:** Complete by 30 April 2024.
- **Responsibility:** Legal Team and DPO.

### 6.4 Enhanced Privacy Notice
- **Action:** Revise privacy notice (Articles 13–14) to include:
  - Itemized list of DSPs and ad exchanges.
  - Explanation of RTB mechanics and identifier sharing.
  - Data retention periods per recipient.
  - Data subject rights and contact details for each controller.
  - Information on international transfers and safeguards (SCCs, TIAs).
- **Timeline:** Complete by 28 February 2024.
- **Responsibility:** DPO and Legal Team.

### 6.5 Identifier Minimization
- **Action:** Replace full hashed email identifiers with probabilistic IDs (e.g., Unified ID 2.0) or aggregated cohort signals (FLoC-like approach).
- **Action:** Reduce DSP recipient list from 12 to 3–4 primary partners; negotiate data processing terms.
- **Timeline:** Pilot by 30 June 2024; full rollout by 31 December 2024.
- **Responsibility:** Marketing and Data Engineering Teams.

### 6.6 Data Subject Rights Fulfillment
- **Action:** Implement automated mechanisms for:
  - Access requests (Article 15): provide data export within 30 days.
  - Erasure requests (Article 17): delete identifiers from all DSPs within 10 days.
  - Portability requests (Article 20): export in machine-readable format.
  - Objection (Article 21): opt-out from RTB within 5 days.
- **Timeline:** Complete by 31 May 2024.
- **Responsibility:** Data Operations Team.

### 6.7 International Transfer Safeguards
- **Action:** Audit DSP locations and data flows; execute Standard Contractual Clauses (SCCs) with US-based processors.
- **Action:** Conduct Transfer Impact Assessment (TIA) per Schrems II; identify supplementary technical measures (encryption, pseudonymization).
- **Timeline:** Complete by 30 April 2024.
- **Responsibility:** DPO and Legal Team.

### 6.8 Profiling and Automated Decision-Making Safeguards
- **Action:** Implement human review for audience segments used in pricing or service access decisions.
- **Action:** Provide data subjects with information on profiling logic and right to object (Article 21(2)).
- **Timeline:** Complete by 31 May 2024.
- **Responsibility:** Marketing and Compliance Teams.

### 6.9 Incident Response and NIS2 Readiness
- **Action:** Establish incident response procedures for data breaches involving RTB identifiers.
- **Action:** Ensure NIS2 Directive compliance (as applicable to Nordwind Travel AB as essential service provider in transport sector):
  - Incident notification to supervisory authority within 72 hours (Article 33 GDPR).
  - Incident reporting to relevant NIS2 competent authority (if applicable).
- **Timeline:** Procedures in place by 28 February 2024.
- **Responsibility:** Security and DPO Teams.

### 6.10 Cyber Resilience Act Alignment
- **Action:** Ensure RTB infrastructure meets Cyber Resilience Act (CRA) requirements for software and hardware components:
  - Vulnerability management and patching protocols.
  - Security incident reporting.
  - Supply chain security (e.g., DSP vetting).
- **Timeline:** Ongoing; annual audit by 31 December 2024.
- **Responsibility:** Security and Procurement Teams.

---

## 7. Consultation: DPO opinion and (where required) prior consultation with the supervisory authority

**DPO Opinion:**

The Data Protection Officer has reviewed this DPIA and concludes:

1. **Consent Validity:** The current lawful basis (Article 6(1)(a) via IAB TCF) is **at high risk** of non-compliance following recent regulatory developments (IAB Europe ruling, Belgian DPA decision). Immediate remediation is required.

2. **Proportionality:** The processing is **not proportionate** in its current form. Scope reduction (fewer DSPs, minimized identifiers) is necessary.

3. **Transparency:** Current privacy notices are **inadequate**. Enhanced disclosures are mandatory before processing continues.

4. **Recommendation:** The DPO **does not recommend proceeding** with RTB processing in its current form. Processing may resume only after implementation of measures outlined in Section 6.

**Prior Consultation with Supervisory Authority:**

Given the high-risk nature of this processing (consent validity, international transfers, profiling), Nordwind Travel AB should consider **voluntary prior consultation** with the Swedish Data Protection Authority (Datainspektionen) or the relevant supervisory authority in the primary jurisdiction of data subjects (likely Germany or France, given EU visitor distribution).

**Consultation Trigger:** Article 36(1) GDPR requires prior consultation where processing is likely to result in high risk to rights and freedoms. This DPIA identifies multiple high-risk areas (consent validity, identifier re-identification, international transfers).

---

## 8. Data subject rights handling

**Mechanisms for exercising rights:**

| Right | Mechanism | Timeline |
|-------|-----------|----------|
| **Right of access (Art. 15)** | Online portal; email to dpo@nordwindtravel.eu | 30 days |
| **Right to rectification (Art. 16)** | Online account settings; email request | 10 days |
| **Right to erasure (Art. 17)** | Online portal; automated deletion from RTB systems | 10 days |
| **Right to restrict processing (Art. 18)** | Online portal; flag account for restricted processing | 5 days |
| **Right to data portability (Art. 20)** | Online portal; export in CSV/JSON format | 30 days |
| **Right to object (Art. 21)** | Online opt-out; email request | 5 days |
| **Rights related to automated decision-making (Art. 22)** | Information provided in privacy notice; right to human review | Upon request |

**Withdrawal of Consent (Article 7(3)):**
- Consent withdrawal mechanism must be as easy as consent grant.
- Current CMP allows one-click withdrawal via preference center.
- Withdrawal is communicated to all DSPs within 24 hours.

**Data Subject Complaints:**
- Nordwind Travel AB maintains complaint log and responds within 30 days.
- Data subjects may lodge complaints with Datainspektionen (Sweden) or their national supervisory authority.

---

## 9. International transfers (if any) and safeguards (SCCs, TIAs)

**Transfer Destinations:**
- **United States:** Google (DV360), The Trade Desk, AppNexus (Xandr).
- **Ireland:** Facebook/Meta (Audience Network).
- **Other EU:** Some DSPs operate from Germany, France, Netherlands.

**Safeguards:**

1. **Standard Contractual Clauses (SCCs):**
   - Nordwind Travel AB has executed SCCs (Module Two: Controller-to-Processor) with all US-based DSPs.
   - SCCs include Supplementary Measures (encryption, pseudonymization, access controls).

2. **Transfer Impact Assessment (TIA):**
   - Completed per Schrems II (Case C-311/18) and EDPB Recommendations 1/2020.
   - Assessment identifies US surveillance laws (FISA Section 702, Executive Order 12333) as creating structural inadequacy.
   - **Supplementary Measures Implemented:**
     - Identifiers encrypted in transit (TLS 1