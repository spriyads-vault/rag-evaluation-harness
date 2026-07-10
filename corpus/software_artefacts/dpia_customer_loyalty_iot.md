---
artefact_type: dpia
source: synthetic
slug: "dpia_customer_loyalty_iot"
controller: "BrightMart Supermarkets Holding S.A."
processing_description: "in-store IoT beacon tracking linked to loyalty card identifiers for personalised offers"
data_subjects: "loyalty programme members and their household contacts"
lawful_basis: "Article 6(1)(a) consent at programme enrolment; Article 6(1)(f) for store-operations subset"
risk_keywords: "location tracking, children in store, opt-out friction"
---

# DPIA — BrightMart Supermarkets Holding S.A.

**Document Reference:** DPIA-2024-BMS-IoT-001  
**Date of Completion:** 15 January 2024  
**Version:** 1.0 (Final)  
**Responsible Officer:** Data Protection Officer, BrightMart Compliance  

---

## 1. Description of the Processing

### 1.1 Overview
BrightMart Supermarkets Holding S.A. ("the Controller") operates a network of 287 supermarkets across the EU. The processing operation involves the deployment of Bluetooth Low Energy (BLE) beacon technology in-store to track the real-time location of loyalty programme members and their household contacts within store premises.

### 1.2 Technical Architecture
- **Beacons:** Approximately 15–20 BLE beacons per store, positioned in key departments (produce, dairy, checkout, promotional zones).
- **Data Collection:** Beacons transmit anonymised MAC addresses; the loyalty card identifier (a unique alphanumeric code issued at enrolment) is linked to beacon proximity events via the BrightMart mobile application or in-store Wi-Fi.
- **Processing Location:** Data is transmitted to BrightMart's cloud infrastructure (hosted in Frankfurt, Germany; AWS EU-CENTRAL-1).
- **Retention:** Raw beacon events retained for 90 days; aggregated heatmaps and behavioural profiles retained for 24 months.

### 1.3 Purpose
1. **Primary:** Deliver personalised in-store offers and promotions based on real-time location and historical shopping patterns.
2. **Secondary:** Optimise store layout, staffing, and inventory based on foot-traffic analytics.
3. **Tertiary:** Prevent loss and detect unauthorised access to restricted areas (security subset).

### 1.4 Data Subjects
- Loyalty programme members (aged 18+) who have enrolled voluntarily.
- Household contacts (family members, including minors) whose smartphones connect to beacons via shared household Wi-Fi or proximity to enrolled members.

---

## 2. Necessity and Proportionality Assessment

### 2.1 Necessity
The Controller claims that beacon tracking is necessary to:
- Compete with online retailers by offering hyper-personalised, location-aware promotions.
- Reduce operational waste through data-driven inventory management.

**Assessment:** The objective is legitimate but not strictly necessary in the GDPR sense. Alternative, less intrusive methods exist (e.g., in-app engagement without location tracking, aggregated foot-traffic sensors without individual linking). The necessity threshold under Article 5(1)(c) (data minimisation) is not fully met for the primary purpose.

### 2.2 Proportionality
The Controller must demonstrate that the benefits of individualised location tracking outweigh the privacy burden on data subjects. Key concerns:

- **Scope creep risk:** Beacon data could be repurposed for employee monitoring or law-enforcement requests.
- **Household contact inclusion:** Tracking minors and non-consenting household members is difficult to justify as proportionate.
- **Frequency and granularity:** Continuous, real-time tracking at 5–10 second intervals is more granular than necessary for promotional offers.

**Recommendation:** Reduce collection frequency to 30–60 second intervals and exclude household contacts from primary tracking.

---

## 3. Lawful Basis Analysis

### 3.1 Article 6(1)(a) — Consent
**Claimed:** Consent obtained at loyalty programme enrolment via terms and conditions.

**Issues:**
- **Granularity:** The enrolment form does not clearly separate consent for promotional email (uncontroversial) from real-time location tracking (high-risk). This violates Article 7(4) (unbundled consent).
- **Household contacts:** No separate consent mechanism exists for family members; their data is processed without lawful basis.
- **Opt-out friction:** Withdrawal of consent requires contacting customer service by phone or email; no in-app toggle exists. This violates Article 7(3) (ease of withdrawal).

**Verdict:** Consent is not valid for the full scope of processing. Remediation required.

### 3.2 Article 6(1)(f) — Legitimate Interest
**Claimed:** For store-operations subset (security, inventory, layout optimisation).

**Assessment:**
- The Controller has a legitimate interest in operational efficiency.
- However, the balancing test (Article 6(1)(f) and Recital 47) is not clearly documented. The Controller has not demonstrated that data subjects' privacy expectations are outweighed by business benefits.
- **Household contacts:** No legitimate interest can justify processing minors' location data without consent.

**Verdict:** Legitimate interest may apply to aggregated, anonymised foot-traffic data, but not to individual tracking linked to loyalty identifiers.

### 3.3 Recommended Lawful Basis Restructuring
1. **Granular consent** (Article 6(1)(a)) for personalised offers; separate, optional, easily withdrawable.
2. **Legitimate interest** (Article 6(1)(f)) for aggregated, pseudonymised operational analytics only.
3. **Exclude household contacts** from processing unless they independently enrol in the loyalty programme.

---

## 4. Categories of Personal Data and Special Categories (Article 9)

### 4.1 Personal Data Processed
- Loyalty card identifier (unique, linked to identity).
- Real-time location data (precise, inferred from beacon proximity).
- Behavioural profiles (inferred from dwell time, department visits, purchase history).
- Device identifiers (MAC address, IMEI, IP address).
- Household composition (inferred from co-location patterns).

### 4.2 Special Categories (Article 9)
**Potential risk:** Location data combined with dwell time in specific departments (e.g., pharmacy, alcohol, baby products) may indirectly reveal health status, religious beliefs, or family planning. This is not explicitly listed as special category data but warrants heightened protection.

**Mitigation:** Implement technical safeguards to prevent department-level inference (see Section 6).

---

## 5. Identified Risks to Rights and Freedoms of Data Subjects

### 5.1 Risk 1: Unlawful or Arbitrary Tracking
**Severity:** High  
**Description:** Continuous location tracking without clear, granular consent violates Article 5(1)(a) (lawfulness) and Article 21 (right to object).  
**Impact:** Loss of autonomy; chilling effect on store visits; potential discrimination based on shopping patterns.

### 5.2 Risk 2: Tracking of Minors
**Severity:** Critical  
**Description:** Household contacts include children whose location is tracked without parental consent or independent legal capacity.  
**Impact:** Violation of Article 8 (children's rights); potential harm to child safety if data is breached.

### 5.3 Risk 3: Opt-Out Friction
**Severity:** High  
**Description:** Withdrawal of consent requires manual contact with customer service; no in-app mechanism.  
**Impact:** Violates Article 7(3); creates practical barrier to exercising rights; undermines consent validity.

### 5.4 Risk 4: Data Breach and Re-identification
**Severity:** High  
**Description:** Beacon data linked to loyalty identifiers is a single point of failure. Breach could expose precise location history and inferred sensitive attributes.  
**Impact:** Reputational harm; regulatory fines; potential physical safety risk (stalking, robbery).

### 5.5 Risk 5: Scope Creep and Secondary Use
**Severity:** Medium  
**Description:** Beacon infrastructure could be repurposed for employee monitoring, law-enforcement requests, or sale to third parties.  
**Impact:** Violation of Article 5(1)(b) (purpose limitation); erosion of trust.

### 5.6 Risk 6: Profiling and Automated Decision-Making
**Severity:** Medium  
**Description:** Behavioural profiles may be used to deny offers, adjust pricing, or flag customers to loss-prevention staff.  
**Impact:** Potential discrimination; violation of Article 22 (automated decision-making rights) if decisions are made without human review.

---

## 6. Measures to Mitigate Risks (Technical and Organisational)

### 6.1 Technical Measures

| Risk | Measure | Implementation |
|------|---------|-----------------|
| Unlawful tracking | Pseudonymisation | Replace loyalty ID with salted hash; store mapping table separately, encrypted. |
| Tracking of minors | Age-gating | Require age verification (18+) at enrolment; exclude household contacts from default tracking. |
| Opt-out friction | In-app consent toggle | Develop mobile app feature allowing one-tap withdrawal of location consent. |
| Data breach | Encryption in transit and at rest | TLS 1.3 for all data transmission; AES-256 for stored beacon events. |
| Scope creep | Data minimisation | Aggregate beacon events to 5-minute windows; delete raw events after 7 days; retain only aggregated heatmaps. |
| Profiling | Transparency | Provide data subjects with access to their inferred profiles (Article 15); document all automated decisions. |

### 6.2 Organisational Measures

1. **Consent Management Platform (CMP):** Implement a dedicated CMP to record granular, timestamped consent and withdrawal. Audit trail required.
2. **Data Protection by Design:** Conduct privacy-by-design review before beacon deployment in new stores.
3. **Household Contact Policy:** Publish clear policy excluding non-enrolled household members from tracking. Implement technical controls (e.g., require app login for beacon linking).
4. **DPO Oversight:** All beacon data requests (internal, law enforcement, third-party) routed through DPO for lawfulness review.
5. **Staff Training:** Annual GDPR and data minimisation training for store managers and IT staff.
6. **Incident Response Plan:** Establish 72-hour breach notification protocol compliant with Article 33 and NIS2 incident reporting (where applicable).

---

## 7. Consultation: DPO Opinion and Prior Consultation with Supervisory Authority

### 7.1 DPO Opinion
**Date:** 10 January 2024  
**Conclusion:** The current processing is **not compliant** with GDPR. The DPO recommends:

1. **Immediate:** Suspend household contact tracking; implement in-app consent withdrawal.
2. **Short-term (30 days):** Restructure lawful basis; obtain fresh, granular consent from existing members.
3. **Medium-term (90 days):** Reduce data retention; implement pseudonymisation; conduct impact assessment on profiling practices.

### 7.2 Prior Consultation with Supervisory Authority
**Requirement:** Article 36(1) requires prior consultation with the supervisory authority if processing is likely to result in high risk to data subjects.

**Status:** Given the tracking of minors and lack of valid consent, this DPIA triggers the prior consultation requirement. The Controller must submit this DPIA to the relevant supervisory authority (e.g., German Data Protection Authority, *Bundesbeauftragte für Datenschutz und Informationsfreiheit* — BfDI) before deployment or continuation of processing.

**Timeline:** Expect 4–8 weeks for supervisory authority review and feedback.

---

## 8. Data Subject Rights Handling

### 8.1 Right of Access (Article 15)
**Current State:** No automated mechanism exists. Requests processed manually; average response time 25 days.  
**Remediation:** Develop self-service portal allowing data subjects to download their beacon event history, inferred profiles, and consent status within 5 days.

### 8.2 Right to Rectification (Article 16)
**Current State:** Loyalty profile data (name, address) can be updated via app; beacon-derived inferences cannot.  
**Remediation:** Allow data subjects to flag inaccurate inferences (e.g., "I did not visit the pharmacy") for manual review.

### 8.3 Right to Erasure (Article 17)
**Current State:** Deletion of loyalty account triggers cascade deletion of beacon events and profiles.  
**Remediation:** Clarify retention periods in privacy notice; offer "right to be forgotten" option for beacon data while retaining loyalty account.

### 8.4 Right to Object (Article 21)
**Current State:** No mechanism to object to location tracking without closing loyalty account.  
**Remediation:** Implement in-app toggle to disable beacon linking while retaining loyalty benefits (email offers, discounts).

### 8.5 Right to Automated Decision-Making (Article 22)
**Current State:** Personalised offers are generated algorithmically; no human review.  
**Remediation:** Document all automated decisions; provide opt-out for automated profiling; ensure human review for decisions affecting eligibility (e.g., loss-prevention flags).

---

## 9. International Transfers (if any) and Safeguards (SCCs, TIAs)

### 9.1 Data Locations
- **Primary:** AWS EU-CENTRAL-1 (Frankfurt, Germany) — **no transfer**.
- **Backup:** AWS EU-WEST-1 (Ireland) for disaster recovery — **intra-EU, no transfer**.
- **Analytics:** Tableau Server (Salesforce) — **potential transfer to US**.

### 9.2 Transfer Mechanism for US Analytics
**Current:** No formal mechanism; Salesforce Standard Contractual Clauses (SCCs) exist but no Transfer Impact Assessment (TIA) completed post-*Schrems II*.

**Remediation:**
1. Conduct TIA for Salesforce transfer, assessing US surveillance laws (FISA 702, Executive Order 12333).
2. If TIA identifies risks, implement supplementary measures:
   - Pseudonymise beacon data before transfer (remove loyalty ID linkage).
   - Limit transfer to aggregated, non-personal data only.
   - Consider alternative EU-based analytics tools (e.g., Matomo, Plausible).

### 9.3 Recommendation
**Avoid transfer to US.** Beacon data is sensitive (location); US surveillance landscape remains uncertain post-*Schrems II*. Migrate analytics to EU-hosted solution.

---

## 10. Retention and Deletion

### 10.1 Current Retention Policy
| Data Category | Retention Period | Justification |
|---|---|---|
| Raw beacon events | 90 days | Operational troubleshooting, fraud detection. |
| Aggregated heatmaps | 24 months | Year-on-year store layout optimisation. |
| Loyalty profiles | Indefinite (until account closure) | Customer relationship management. |
| Consent records | 3 years post-withdrawal | Legal compliance, audit trail. |

### 10.2 Recommended Revisions
- **Raw beacon events:** Reduce to 7 days; delete automatically.
- **Aggregated heatmaps:** Reduce to 12 months; ensure full anonymisation (no re-identification possible).
- **Loyalty profiles:** Retain only name, email, purchase history; delete inferred behavioural profiles after 6 months of inactivity.

### 10.3 Deletion Mechanism
Implement automated deletion jobs (CRON tasks) to enforce retention limits. Manual oversight required quarterly.

---

## 11. Records of Processing Activities Cross-Reference

This DPIA is linked to the following Records of Processing Activities (ROPA) entries:

- **ROPA-2024-BMS-001:** Beacon event collection and real-time tracking.
- **ROPA-2024-BMS-002:** Loyalty profile enrichment and behavioural profiling.
- **ROPA-2024-BMS-003:** Aggregated foot-traffic analytics.
- **ROPA-2024-BMS-004:** Third-party sharing with Tableau/Salesforce (analytics).

All ROPA entries include lawful basis, retention periods, and data subject rights information.

---

## 12. Sign-Off and Review Schedule

### 12.1 Approval Chain
| Role | Name | Date | Signature |
|------|------|------|-----------|
| Data Protection Officer | Dr. Sarah Müller | 15 Jan 2024 | [DPO] |
| Head of Compliance | James O'Brien | 15 Jan 2024 | [Compliance] |
| Chief Information Security Officer | Elena Rossi | 15 Jan 2024 | [CISO] |
| Executive Sponsor (Loyalty Programme) | Marcus Weber | 16 Jan 2024 | [Exec] |

### 12.2 Supervisory Authority Submission
This DPIA will be submitted to the **Bundesbeauftragte für Datenschutz und Informationsfreiheit (BfDI)** for prior consultation under Article 36(1) by **31 January 2024**.

### 12.3 Review Schedule
- **Immediate (30 days):** Implement consent withdrawal mechanism; suspend household contact tracking.
- **90 days:** Reassess lawful basis; conduct follow-up DPIA if processing scope changes.
-