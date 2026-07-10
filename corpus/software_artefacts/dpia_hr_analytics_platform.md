---
artefact_type: dpia
source: synthetic
slug: "dpia_hr_analytics_platform"
controller: "Helios HR Analytics GmbH"
processing_description: "employee productivity and engagement scoring from email, calendar, and code-commit metadata"
data_subjects: "employees of EU-based customers"
lawful_basis: "Article 6(1)(f) legitimate interests; Article 9(2)(b) for any inferred health/wellbeing indicators"
risk_keywords: "profiling, monitoring, power imbalance, automated decision-making"
---

# DPIA — Helios HR Analytics GmbH

**Document ID:** DPIA-2024-001-HRA  
**Date of Assessment:** 15 January 2024  
**Last Updated:** 15 January 2024  
**Next Review Date:** 15 January 2025  
**Prepared by:** Data Protection Officer, Helios HR Analytics GmbH  
**Status:** Final

---

## 1. Description of the Processing

**Controller:** Helios HR Analytics GmbH, Registered Office: Berlin, Germany  
**Processing Operation:** Employee Productivity and Engagement Scoring System ("PEGS")

### 1.1 Purpose and Scope

Helios HR Analytics GmbH operates a SaaS platform that processes metadata from employee email systems, calendar applications, and code repositories to generate automated productivity and engagement scores. These scores are intended to support HR decision-making, resource allocation, and employee development initiatives at EU-based customer organisations.

### 1.2 Data Sources and Categories

- **Email metadata:** sender, recipient, timestamp, subject line keywords, message length, response time, frequency of communication
- **Calendar metadata:** meeting duration, attendee count, meeting type classification, free/busy status, cancellation patterns
- **Code repository metadata:** commit frequency, repository access patterns, code review participation, deployment activity timestamps
- **Derived data:** engagement scores (0–100 scale), productivity indices, anomaly flags, inferred wellness indicators

### 1.3 Data Subjects

Employees of Helios' customers located in the EU/EEA, estimated at 50,000–500,000 individuals across multiple organisations.

### 1.4 Recipients and Transfers

- **Internal:** Helios product and support teams
- **External:** Customer HR/management teams (via secure portal)
- **No third-country transfers** currently; all processing occurs within EU data centres (Frankfurt, Ireland)

---

## 2. Necessity and Proportionality Assessment

### 2.1 Necessity

The claimed business purpose—enabling data-driven HR decision-making—is legitimate in principle. However, the necessity of processing *metadata* from email, calendar, and code repositories to achieve this purpose is questionable:

- **Alternative approaches exist:** pulse surveys, voluntary engagement tools, and aggregated team-level analytics would achieve similar insights with lower intrusiveness
- **Granularity concern:** individual-level, continuous monitoring of communication and work patterns exceeds what is typically necessary for HR analytics
- **Scope creep risk:** metadata collection can easily expand to include message content, location data, or biometric signals

### 2.2 Proportionality

The processing is **not clearly proportionate** to its stated aims:

| Factor | Assessment |
|--------|------------|
| **Scope of data** | Broad; captures all employees regardless of role or consent |
| **Frequency** | Continuous, real-time ingestion |
| **Duration** | Indefinite; no stated retention limits |
| **Sensitivity** | Moderate-to-high; reveals work patterns, social networks, health proxies |
| **Power imbalance** | Significant; employees typically unaware of scoring algorithms |
| **Alternatives** | Yes; less intrusive methods available |

**Conclusion:** Proportionality cannot be established without substantial design modifications (see Section 6).

---

## 3. Lawful Basis Analysis

### 3.1 Article 6(1)(f) — Legitimate Interests

**Claimed interest:** Helios' commercial interest in providing HR analytics; customers' interest in workforce optimisation.

**Assessment:**

- **Legitimate interest test (balancing):**
  - *Helios' interest:* Moderate (competitive product offering)
  - *Customer interest:* Moderate (HR efficiency gains)
  - *Data subject interest:* High (privacy, autonomy, freedom from surveillance)
  - **Outcome:** Data subject interests likely outweigh controller interests, particularly given power imbalance and lack of transparency

- **Transparency requirement (Article 14):** Helios has not demonstrated that employees are informed of the scoring system, its logic, or its use in HR decisions. This undermines reliance on Article 6(1)(f).

**Conclusion:** Article 6(1)(f) is **not reliably established** without:
- Explicit, prior notice to all data subjects
- Clear explanation of the balancing test
- Demonstrated alternatives analysis
- Opt-out mechanisms (though not required by GDPR, expected under legitimate interests doctrine)

### 3.2 Article 9(2)(b) — Employment Law

For any inferred health or wellbeing indicators, Helios claims Article 9(2)(b) (processing necessary for employment law obligations).

**Assessment:**

- **Inferred health data:** Engagement scores, wellness flags, and anomaly detection may constitute "data concerning health" under GDPR Article 4(15)
- **Article 9(2)(b) scope:** Permits processing only where necessary for employment law compliance (e.g., occupational health, safety, statutory reporting)
- **Inference problem:** Deriving health proxies from email/calendar metadata is speculative and not clearly necessary for legal compliance

**Conclusion:** Article 9(2)(b) is **not applicable**. Helios should rely on Article 9(2)(a) (explicit consent) if processing inferred health data, or redesign to avoid health inferences entirely.

---

## 4. Categories of Personal Data and Special Categories (Article 9)

### 4.1 Standard Personal Data

- Identifiers (employee name, ID, email address)
- Communication patterns (frequency, timing, network analysis)
- Work activity logs (code commits, repository access)
- Derived scores and indices

### 4.2 Special Categories (Article 9)

**Potentially captured:**

- **Data concerning health:** Engagement scores may proxy mental health, stress, burnout, or illness (e.g., sudden calendar/email inactivity)
- **Data concerning sex/gender:** Email/calendar analysis may infer gender from name, communication style, or meeting patterns
- **Data concerning trade union membership:** Calendar invitations to union meetings or communications with union representatives

**Risk:** Helios' algorithm may inadvertently process special categories without lawful basis or appropriate safeguards.

---

## 5. Identified Risks to Rights and Freedoms of Data Subjects

### 5.1 Profiling and Automated Decision-Making (Articles 22, 35(3)(a))

**Risk:** PEGS generates individual scores that may be used to inform hiring, promotion, disciplinary, or termination decisions without human review.

- **Severity:** High
- **Impact:** Unfair treatment, discrimination, reputational harm, loss of employment
- **Likelihood:** High (absent explicit safeguards)

### 5.2 Surveillance and Privacy Erosion (Article 8 ECHR)

**Risk:** Continuous, granular monitoring of work activity creates a chilling effect on freedom of expression and association.

- **Severity:** High
- **Impact:** Psychological harm, self-censorship, reduced autonomy
- **Likelihood:** High

### 5.3 Power Imbalance and Lack of Transparency (Articles 13, 14)

**Risk:** Employees are unaware of the scoring system, its inputs, or how scores influence HR decisions.

- **Severity:** High
- **Impact:** Inability to exercise data subject rights; unfair surprise in HR outcomes
- **Likelihood:** High (current state)

### 5.4 Discrimination and Bias (Article 9, Recital 71)

**Risk:** Algorithms may discriminate against protected groups (e.g., parents with variable schedules, disabled employees with irregular patterns, minorities with different communication styles).

- **Severity:** High
- **Impact:** Unlawful discrimination, disparate impact
- **Likelihood:** Medium-to-High (without bias audits)

### 5.5 Data Breach and Unauthorised Access (Article 32, 33)

**Risk:** Aggregated employee scoring data is a high-value target for competitors, malicious insiders, or threat actors.

- **Severity:** High
- **Impact:** Competitive harm to customers, reputational damage, potential extortion
- **Likelihood:** Medium

### 5.6 Secondary Use and Function Creep (Article 5(1)(b))

**Risk:** Scores collected for "engagement" may be repurposed for disciplinary action, wage discrimination, or union-busting without fresh consent.

- **Severity:** Medium-to-High
- **Impact:** Violation of purpose limitation
- **Likelihood:** Medium

---

## 6. Measures to Mitigate Risks (Technical and Organisational)

### 6.1 Necessity and Proportionality Redesign

**Measure:** Limit data collection to aggregated, team-level metrics rather than individual-level profiling.

- **Technical:** Implement differential privacy; hash/anonymise individual identifiers before analysis
- **Organisational:** Conduct alternatives analysis; document why aggregation insufficient
- **Effectiveness:** High; eliminates individual surveillance risk

### 6.2 Transparency and Consent

**Measure:** Provide explicit, granular notice to all data subjects prior to processing.

- **Technical:** In-app notifications; downloadable privacy notices
- **Organisational:** Helios must ensure customers provide GDPR-compliant notices to employees; provide template language
- **Effectiveness:** High; enables informed decision-making; supports Article 6(1)(f) balancing test

**Measure:** Implement opt-in consent for inferred health/wellness indicators (Article 9(2)(a)).

- **Technical:** Separate consent toggle in customer portal
- **Organisational:** Document consent records; enable withdrawal
- **Effectiveness:** High; establishes lawful basis for special category processing

### 6.3 Automated Decision-Making Safeguards (Article 22)

**Measure:** Prohibit use of PEGS scores as sole basis for decisions with legal/significant effects (e.g., termination, demotion).

- **Technical:** Implement decision logging; flag high-impact decisions for human review
- **Organisational:** Contractual obligation on customers to conduct human review; provide appeal mechanism
- **Effectiveness:** Medium-to-High; requires customer compliance

**Measure:** Provide data subject rights under Article 22(3).

- **Technical:** Automated right-to-explanation portal; algorithm documentation
- **Organisational:** Train customer HR teams on Article 22 obligations
- **Effectiveness:** Medium; depends on customer implementation

### 6.4 Bias and Fairness Audits

**Measure:** Conduct annual algorithmic audits for disparate impact across protected groups.

- **Technical:** Statistical testing (e.g., four-fifths rule); fairness metrics (demographic parity, equalized odds)
- **Organisational:** Engage external auditor; publish anonymised results
- **Effectiveness:** Medium; identifies but does not eliminate bias

**Measure:** Implement fairness constraints in model training.

- **Technical:** Debiasing algorithms; fairness-aware feature selection
- **Organisational:** Document design choices; maintain model cards
- **Effectiveness:** Medium-to-High; reduces but does not eliminate discrimination risk

### 6.5 Data Minimisation and Retention

**Measure:** Collect only essential metadata; exclude message content, subject lines, and recipient networks.

- **Technical:** API-level filtering; data retention policies enforced at database level
- **Organisational:** Document data minimisation rationale
- **Effectiveness:** High; reduces surveillance scope

**Measure:** Implement strict retention limits (e.g., 12 months for raw metadata; 3 years for aggregated scores).

- **Technical:** Automated deletion; audit logs
- **Organisational:** Customer contracts specify retention obligations
- **Effectiveness:** High; limits exposure window

### 6.6 Security and Incident Response

**Measure:** Encrypt data in transit (TLS 1.3) and at rest (AES-256).

- **Technical:** Hardware security modules; key management service
- **Effectiveness:** High

**Measure:** Implement access controls (role-based, least privilege).

- **Technical:** Multi-factor authentication; audit logging
- **Effectiveness:** High

**Measure:** Establish incident response plan; notify affected parties within 72 hours (Article 33).

- **Organisational:** Designated incident response team; customer notification templates
- **Effectiveness:** High; meets GDPR obligations

**Note on NIS2 and Cyber Resilience Act:** Helios, as a provider of critical digital services, may fall within NIS2 scope. Incident response procedures must align with NIS2 notification timelines (24 hours for significant incidents). The Cyber Resilience Act (CRA) imposes security-by-design requirements; Helios should document secure development practices (SSDLC, threat modelling, vulnerability management).

### 6.7 Contractual Safeguards

**Measure:** Amend Data Processing Agreements (DPAs) with customers to:
- Prohibit use of scores for automated decisions without human review
- Require employee notice and consent
- Restrict secondary uses
- Mandate bias audits
- Establish customer liability for misuse

**Effectiveness:** Medium; depends on customer compliance and enforcement

---

## 7. Consultation: DPO Opinion and Prior Consultation with Supervisory Authority

### 7.1 DPO Opinion

**Helios' DPO has reviewed this DPIA and concludes:**

1. **Current processing is high-risk** and does not comply with GDPR Articles 5, 6, 9, 13, 14, and 22 in its present form.

2. **Lawful basis is not established.** Article 6(1)(f) cannot be relied upon without:
   - Explicit notice to all data subjects
   - Documented balancing test
   - Demonstrated alternatives analysis
   - Opt-out or consent mechanism

3. **Article 9(2)(b) is inapplicable.** Helios must obtain explicit consent (Article 9(2)(a)) for any inferred health data or cease such inferences.

4. **Mitigation measures (Section 6) are necessary preconditions** to lawful processing. Implementation must be completed before further customer onboarding.

5. **Recommendation:** Suspend new customer deployments pending implementation of transparency, consent, and bias audit measures.

### 7.2 Prior Consultation with Supervisory Authority

**Status:** Not yet initiated.

**Trigger:** Given the high-risk nature of profiling and automated decision-making, Helios should consider voluntary prior consultation with the lead supervisory authority (likely the Berlin Data Protection Authority, *Berliner Beauftragte für Datenschutz und Informationsfreiheit*) under Article 36(4).

**Rationale:**
- Processing involves large-scale, systematic monitoring of employees
- Automated decision-making with legal/significant effects
- Potential discrimination and power imbalance
- Novel use of metadata for profiling

**Timeline:** Consultation should occur within 30 days of this DPIA finalisation.

---

## 8. Data Subject Rights Handling

### 8.1 Right of Access (Article 15)

**Current state:** Helios provides no mechanism for employees to access their scores or underlying data.

**Required measure:**
- Implement self-service portal enabling employees to download their data, scores, and processing logic
- Response time: 30 days (extendable to 90 days for complex requests)
- Format: Machine-readable (CSV, JSON)

### 8.2 Right to Rectification (Article 16)

**Challenge:** Scores are derived from metadata; rectification may require algorithm correction rather than data correction.

**Required measure:**
- Enable employees to flag inaccurate metadata (e.g., incorrect calendar entries)
- Provide mechanism to request score recalculation
- Document corrections in audit trail

### 8.3 Right to Erasure (Article 17)

**Challenge:** Scores may be necessary for customer HR decisions; erasure may conflict with customer's legitimate interests.

**Required measure:**
- Honour erasure requests for raw metadata after retention period
- Clarify that erasure of derived scores may not be possible if used in ongoing HR processes
- Provide transparency on erasure limitations

### 8.4 Right to Object (Article 21)

**Required measure:**
- Enable employees to object to processing on legitimate interests grounds (Article 21(1))
- Implement opt-out mechanism for engagement/wellness scoring
- Cease processing upon objection unless Helios/customer demonstrates compelling legitimate interests

### 8.5 Right to Explanation (Article 22(3))

**Required measure:**
- Provide automated explanation of scores and key contributing factors
- Explain how scores influence HR decisions
- Enable challenge of automated decisions

### 8.6 Right to Lodge Complaint (Article 77)

**Required measure:**
- Include supervisory authority contact details in all privacy notices
- Establish internal complaint mechanism (optional but recommended)

---

## 9. International Transfers (if any) and Safeguards (SCCs, TIAs)

### 9.1 Current State

All processing occurs within the EU (data centres in Frankfurt and Ireland). No transfers to third countries.

### 9.2 Future Transfers

Should Helios expand to non-EU markets or use third-country cloud providers:

- **Standard Contractual Clauses (SCCs):** Implement Module One (Controller-to-Processor) or Module Two (Controller-to-Controller