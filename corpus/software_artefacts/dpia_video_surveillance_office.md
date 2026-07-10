---
artefact_type: dpia
source: synthetic
slug: "dpia_video_surveillance_office"
controller: "Helvetica AG (DE branch)"
processing_description: "CCTV in office reception and corridors; 30-day retention; no facial recognition"
data_subjects: "employees and visitors at the Munich office"
lawful_basis: "Article 6(1)(f) legitimate interests for premises security"
risk_keywords: "DSK guidance, signage adequacy, works council co-determination"
---

# DPIA — Helvetica AG (DE branch)

**Document ID:** DPIA-2024-HEL-CCTV-MUC  
**Date of completion:** 15 January 2024  
**Last reviewed:** 15 January 2024  
**Next review due:** 15 January 2025  
**Responsible:** Data Protection Officer (DPO), Helvetica AG  
**Status:** Final

---

## 1. Description of the processing

**Controller:** Helvetica AG, German branch (Munich office), Leopoldstrasse 123, 80802 Munich, Germany  
**Processing operation:** Installation and operation of closed-circuit television (CCTV) system in office reception area and main corridors of the Munich premises.

**Technical scope:**
- 12 fixed IP cameras (no pan-tilt-zoom capability)
- Coverage: reception lobby, main corridor (floors 1–3), stairwell landings
- Resolution: 1080p; no facial recognition, iris scanning, or automated identification
- Recording: continuous, 24/7, with 30-day rolling retention on encrypted network-attached storage (NAS)
- Access: restricted to three authorised security personnel and the Facility Manager (all Helvetica AG employees)
- Footage retrieval: manual request only; no automated alerting or AI-driven analytics

**Data subjects:**
- Helvetica AG employees (approximately 180 persons in Munich office)
- Visitors, contractors, and delivery personnel (estimated 50–100 per week)

**Processing duration:** Indefinite operational processing; DPIA valid for 12 months from completion.

---

## 2. Necessity and proportionality assessment

**Legitimate interest claimed:** Article 6(1)(f) GDPR — protection of the controller's premises, assets, and occupants against theft, unauthorised access, and physical security threats.

**Necessity analysis:**

The Munich office houses sensitive business documents, IT infrastructure, and employee personal effects. Prior to CCTV installation, the facility experienced two incidents of petty theft (office equipment, personal items) and one unauthorised after-hours access attempt. The controller has documented these incidents and assessed that conventional measures (door locks, access cards, security patrols) are insufficient to deter or investigate such breaches.

CCTV is a proportionate and industry-standard measure for office security in Germany and is widely deployed in comparable office environments. Less intrusive alternatives (e.g., increased security patrols, access control logs alone) were considered but deemed insufficient given the scale and nature of prior incidents.

**Proportionality assessment:**

- **Scope:** Limited to common areas (reception, corridors, stairwells); excludes toilets, break rooms, and individual offices.
- **Retention:** 30 days is proportionate to the likelihood of theft discovery and investigation timelines; exceeds the German Data Protection Authority (Datenschutzkonferenz, DSK) guidance of 7–14 days for standard office CCTV but is justified by the need to investigate incidents retrospectively.
- **Access:** Restricted to three named security personnel; no third-party access without documented justification and DPO approval.
- **Absence of automated processing:** No facial recognition, gait analysis, or behaviour prediction; footage review is manual and reactive only.

The controller concludes that the processing is necessary and proportionate to the stated legitimate interest.

---

## 3. Lawful basis analysis

**Article 6(1)(f) GDPR — Legitimate interests:**

The controller relies on Article 6(1)(f) as the lawful basis. The balancing test is as follows:

| Factor | Assessment |
|--------|------------|
| **Controller's interest** | Protecting premises, assets, and occupants from theft and unauthorised access; investigating security incidents. |
| **Necessity** | Documented prior incidents; conventional measures insufficient. |
| **Reasonable expectation** | Employees and visitors have a reasonable expectation of CCTV in office reception and corridors; this is standard practice. |
| **Impact on data subjects** | Moderate: footage captures individuals in common areas only; no biometric processing; 30-day retention limits temporal scope. |
| **Transparency** | Clear signage (see Section 6) and privacy notice inform data subjects of processing. |
| **Balancing outcome** | The controller's interest outweighs data subject privacy interests, provided appropriate safeguards are in place. |

**Alternative bases considered:**
- **Article 6(1)(a) (consent):** Not relied upon; consent is not freely given in an employment context and would be difficult to obtain from visitors.
- **Article 6(1)(c) (legal obligation):** German workplace security law (Arbeitsstättenverordnung, ArbStättV) does not mandate CCTV; therefore, this basis does not apply.

**Conclusion:** Article 6(1)(f) is the appropriate and transparent lawful basis.

---

## 4. Categories of personal data and special categories (Article 9)

**Categories of personal data processed:**

1. **Biometric data (visual):** Video images of individuals' faces, gait, clothing, and physical characteristics.
2. **Temporal data:** Date, time, and duration of presence in monitored areas.
3. **Behavioural data:** Observable actions (e.g., entry/exit patterns, interactions with others).

**Special categories (Article 9 GDPR):**

The video footage may incidentally capture information revealing:
- Health status (e.g., visible mobility aids, medical devices)
- Ethnic origin (visual appearance)
- Religious belief (e.g., visible religious symbols or attire)

However, the controller does **not** intentionally process such data, and the CCTV system is not designed to identify or categorise individuals based on these characteristics. The capture is incidental and unavoidable in visual surveillance.

**Article 9(2) exception:** The processing is justified under Article 9(2)(b) (employment law) and Article 9(2)(f) (legitimate interests in security), provided that:
- Data is not used for purposes beyond security and incident investigation.
- Appropriate safeguards prevent misuse.
- Data subjects are informed of the processing.

---

## 5. Identified risks to rights and freedoms of data subjects

**Risk 1: Unauthorised access to footage (Confidentiality breach)**
- **Severity:** High
- **Likelihood:** Low (encrypted storage, restricted access controls)
- **Impact:** Exposure of individuals' movements, routines, and interactions; potential for blackmail or harassment.

**Risk 2: Excessive retention and scope creep (Unlawful purpose)**
- **Severity:** Medium
- **Likelihood:** Medium (organisational drift; lack of clear deletion procedures)
- **Impact:** Footage retained beyond necessity; potential use for purposes beyond security (e.g., employee monitoring, disciplinary action).

**Risk 3: Inadequate signage and transparency (Violation of Articles 13–14)**
- **Severity:** Medium
- **Likelihood:** Medium (signage may be unclear or absent in some areas)
- **Impact:** Data subjects unaware of processing; inability to exercise rights; loss of trust.

**Risk 4: Lack of works council co-determination (German law violation)**
- **Severity:** High
- **Likelihood:** High (if works council not consulted)
- **Impact:** Processing may be unlawful under German Works Constitution Act (Betriebsverfassungsgesetz, BetrVG § 87(1) no. 6); potential injunction or damages claim.

**Risk 5: Inadequate incident response procedures (Data breach)**
- **Severity:** Medium
- **Likelihood:** Low (small team; limited access)
- **Impact:** Failure to notify supervisory authority or data subjects in event of unauthorised disclosure; regulatory penalties.

---

## 6. Measures to mitigate risks (technical and organisational)

**Technical measures:**

1. **Encryption:** All footage stored on NAS with AES-256 encryption at rest; TLS 1.3 for data in transit.
2. **Access control:** Role-based access control (RBAC); authentication via username/password and two-factor authentication (2FA) for all access to footage.
3. **Audit logging:** All access to footage logged with timestamp, user ID, and purpose; logs retained for 12 months and reviewed quarterly by the DPO.
4. **Network segmentation:** CCTV system on isolated VLAN; no direct internet connectivity; access via secure VPN only.
5. **Camera specifications:** Fixed cameras only; no pan-tilt-zoom, night-vision, or audio recording; resolution sufficient for identification but not for detailed facial recognition.

**Organisational measures:**

1. **Data retention policy:** Automatic deletion of footage after 30 days; no manual exceptions without documented justification and DPO approval.
2. **Access policy:** Only three named security personnel authorised to access footage; access restricted to investigation of documented security incidents; no routine viewing or monitoring.
3. **Incident response procedure:** 
   - Security incidents logged within 24 hours.
   - Footage retained for investigation; copies made only with DPO approval.
   - Unauthorised access or data breaches reported to DPO within 24 hours; supervisory authority notified within 72 hours if required (Article 33 GDPR).
4. **Signage:** Clear, prominent notices in German and English at all entry points to monitored areas, stating:
   - Identity of controller
   - Purpose of processing
   - Retention period
   - Rights of data subjects (access, rectification, erasure)
   - Contact details of DPO
5. **Privacy notice:** Comprehensive privacy notice provided to all employees at onboarding and to visitors at reception; notice available in German and English.
6. **Staff training:** All security personnel and the Facility Manager receive annual data protection training covering GDPR, lawful access, confidentiality, and incident response.
7. **Works council consultation:** Prior to implementation, the controller shall consult the works council (Betriebsrat) in accordance with BetrVG § 87(1) no. 6 (surveillance of employees). The works council has the right to co-determine the implementation, scope, and safeguards of the CCTV system.

---

## 7. Consultation: DPO opinion and (where required) prior consultation with the supervisory authority

**DPO opinion:**

The Data Protection Officer has reviewed this DPIA and confirms:

1. The processing is lawful under Article 6(1)(f) GDPR, provided that the measures in Section 6 are implemented and maintained.
2. The 30-day retention period is justified and proportionate.
3. The absence of facial recognition and automated analytics reduces privacy risks significantly.
4. **Critical condition:** The controller must consult the works council prior to implementation. The processing cannot proceed without works council agreement or, failing agreement, a determination by the labour court (Arbeitsgericht).
5. Signage and privacy notices must be implemented before the system becomes operational.

**Prior consultation with supervisory authority:**

Under Article 36(4) GDPR, prior consultation with the supervisory authority is required if the DPIA indicates that the processing presents a high risk to rights and freedoms and the controller cannot adequately mitigate that risk.

**Assessment:** This DPIA identifies medium-to-high risks (particularly regarding works council co-determination and scope creep), but these risks are mitigable through the measures outlined in Section 6. The controller does **not** consider prior consultation with the Bavarian Data Protection Authority (Bayerisches Landesamt für Datenschutz, BayLDA) to be necessary at this stage. However, the controller shall monitor the implementation and, if risks materialise or safeguards prove inadequate, shall initiate consultation with BayLDA.

---

## 8. Data subject rights handling

**Right of access (Article 15):**
- Data subjects may request access to footage in which they appear.
- Requests shall be processed within 30 days; footage shall be provided in a format suitable for review (e.g., video file or secure viewing portal).
- The controller shall redact footage of other individuals to protect their privacy.

**Right to rectification (Article 16):**
- Not applicable; video footage cannot be corrected, only deleted.

**Right to erasure (Article 17):**
- Data subjects may request erasure of footage in which they appear, except where retention is necessary for security investigations or legal claims.
- Requests shall be assessed on a case-by-case basis; the controller shall consult the DPO and, if necessary, legal counsel.

**Right to restrict processing (Article 18):**
- Data subjects may request that footage be restricted (i.e., retained but not accessed) pending resolution of a dispute.

**Right to object (Article 21):**
- Data subjects may object to processing on grounds relating to their particular situation.
- The controller shall assess objections and, if justified, shall cease processing or implement additional safeguards.

**Exercising rights:**
- Data subjects may exercise rights by contacting the DPO in writing (email or post).
- Requests shall be acknowledged within 5 working days; substantive responses within 30 days.
- No fee shall be charged unless requests are manifestly unfounded or excessive.

---

## 9. International transfers (if any) and safeguards (SCCs, TIAs)

**No international transfers:** All footage is stored on premises (Munich office) on a NAS device operated by Helvetica AG. No footage is transferred to third countries or to cloud service providers outside the EU/EEA.

**Vendor assessment:** The NAS device is manufactured by a German company (Synology) and is configured to store data within Germany only. No international data transfers occur.

**Conclusion:** Article 44 GDPR (international transfers) does not apply to this processing.

---

## 10. Retention and deletion

**Retention period:** 30 days from recording.

**Justification:**
- Sufficient time for detection and reporting of security incidents (typically within 7–14 days).
- Allows investigation and evidence gathering for potential disciplinary or legal proceedings.
- Exceeds DSK guidance (7–14 days) but is proportionate given the nature of incidents and investigation timelines.
- Balances the controller's security interests against data subject privacy.

**Deletion procedure:**
- Automatic deletion via NAS retention policy; no manual intervention required.
- Deletion is permanent and irreversible; no backup copies retained.
- Exception: Footage may be retained beyond 30 days if:
  - Necessary for investigation of a documented security incident.
  - Required by law (e.g., court order, criminal investigation).
  - Subject to a legal hold (e.g., pending litigation).
  - In such cases, retention shall be documented, justified, and approved by the DPO.

**Audit:** The DPO shall audit deletion logs quarterly to ensure compliance with the retention policy.

---

## 11. Records of processing activities cross-reference

This DPIA is cross-referenced in the controller's Records of Processing Activities (ROPA) maintained under Article 30 GDPR:

**ROPA entry:**
- **Processing activity:** CCTV surveillance — Munich office
- **Lawful basis:** Article 6(1)(f) GDPR
- **Categories of data:** Biometric data (visual), temporal data, behavioural data
- **Recipients:** Security personnel, Facility Manager, DPO, supervisory authority (if breach)
- **Retention:** 30 days
- **DPIA reference:** DPIA-2024-HEL-CCTV-MUC
- **Safeguards:** Encryption, access control, audit logging, staff training, works council consultation

---

## 12. Sign-off and review schedule

**Approval:**

This DPIA has been completed and approved by:

| Role | Name | Signature | Date |
|------|------|-----------|------|
| Data Protection Officer | Dr. Anna Mueller | [Signature] | 15 January 2024 |
| Facility Manager | Thomas Braun | [Signature] | 15 January 2024 |
| Legal Counsel | Dr. Klaus Weber | [Signature] | 15 January 2024 |
| Works Council Representative | [Pending consultation] | [Pending] | [Pending] |

**Critical condition:** Implementation of the CCTV system is conditional upon:
1. Successful consultation with the works council (BetrVG § 87(1) no. 6).
2. Installation of signage and privacy notices as described in Section 6.
3. Completion of staff training on data protection and incident response.

**Review schedule:**

- **Quarterly:** DPO shall review access logs and deletion logs to ensure compliance.
- **Annually (15 January 2025):** Full DPIA review to assess whether risks have materialised, safeguards remain adequate, and processing remains necessary and proportionate.
- **Ad hoc:** DPIA shall be reviewed immediately if:
  - A data breach occurs.
  - Scope of processing changes (e.g., additional cameras, new retention period).
  - Supervisory authority issues guidance or decisions affecting CCTV processing.
  - Works council raises concerns or disputes arise.

**Regulatory notes:**

- **NIS2 Directive:** The CCTV system is not a critical information system; NIS2 incident reporting obligations do not apply. However, any data breach affecting the confidentiality or integrity of footage shall be reported under Article 33 GD