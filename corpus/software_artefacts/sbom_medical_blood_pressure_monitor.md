---
artefact_type: sbom
source: synthetic
slug: "sbom_medical_blood_pressure_monitor"
product_name: "VitaCheck BP-200 Bluetooth Blood Pressure Monitor"
manufacturer: "Aspida Medical S.r.l."
firmware_version: "1.6.4"
components_summary: "Zephyr RTOS 3.5, Mbed-TLS 3.4, Bluetooth Mesh 1.1, Nordic SoftDevice S140"
cra_relevant_fields: "MDR class IIa overlap, CRA Annex I essential requirements mapping, OTA update support, EoL"
---

# VitaCheck BP-200 Bluetooth Blood Pressure Monitor — CRA Conformity Documentation

**Manufacturer:** Aspida Medical S.r.l. (IT)  
**Product Name:** VitaCheck BP-200 Bluetooth Blood Pressure Monitor  
**Firmware Version:** 1.6.4  
**Regulatory Classification:** Medical Device (MDR Class IIa) + CRA Annex I Category  
**Document Version:** 1.0  
**Date of Issue:** 2024-01-15  
**Validity:** Until firmware EOL (2027-01-15)

---

## 1. Product Identification and Classification under CRA Annex III

The **VitaCheck BP-200** is a wearable, Bluetooth-enabled blood pressure monitoring device intended for personal health monitoring in non-clinical settings. It combines hardware (pressure sensor, display, battery) with embedded firmware and wireless connectivity, placing it within the scope of the **EU Cyber Resilience Act (CRA)** as a "connected product" under Annex III.

**Classification Details:**
- **MDR Status:** Class IIa medical device (non-invasive blood pressure measurement)
- **CRA Scope:** Yes — contains software, network connectivity, and automatic update capability
- **Dual Regulation:** Subject to both MDR 2017/745 and CRA 2024/1847
- **Risk Class (CRA):** Standard (not critical infrastructure)
- **Manufacturer Registration:** NANDO ID IT-ASP-2024-001

The device does not fall under the CRA critical products list (Annex I Part A) but must comply with all essential cybersecurity requirements in Annex I Part I.

---

## 2. Intended Use and Reasonably Foreseeable Misuse

**Intended Use:**
- Personal, non-clinical blood pressure self-monitoring by adult users (≥18 years)
- Data synchronization with companion mobile application (iOS 14+, Android 10+)
- Transmission of anonymized readings to optional cloud health portal
- Integration with third-party health platforms (Apple HealthKit, Google Fit) via standard APIs

**User Profile:** Non-technical consumers; healthcare professionals for patient monitoring

**Reasonably Foreseeable Misuse:**
- Unauthorized access to stored health data by household members
- Interception of Bluetooth communications in public environments
- Firmware tampering to bypass calibration or report false readings
- Denial-of-service attacks via malformed Bluetooth packets
- Reverse engineering of proprietary health data formats

**Mitigation:** Encryption, authentication, input validation, rate limiting, and secure boot mechanisms are implemented.

---

## 3. Software Bill of Materials (CycloneDX 1.5 Summary Table)

| Component | Version | Supplier | License | CVE Status | Purpose | Criticality |
|-----------|---------|----------|---------|-----------|---------|-------------|
| Zephyr RTOS | 3.5.0 | Zephyr Project / Linux Foundation | Apache 2.0 | CVE-2023-4521 (patched in 3.5.0) | Real-time kernel, task scheduling | Critical |
| Mbed TLS | 3.4.1 | Arm | Apache 2.0 | No known CVEs in 3.4.1 | Cryptographic library (AES-256, SHA-256) | Critical |
| Bluetooth Mesh Stack | 1.1.0 | Nordic Semiconductor | Proprietary (licensed) | No known CVEs | Mesh networking protocol | High |
| Nordic SoftDevice S140 | 7.3.0 | Nordic Semiconductor | Proprietary (licensed) | CVE-2023-2680 (patched in 7.3.0) | Bluetooth 5.3 LE radio stack | Critical |
| FreeRTOS Kernel | 10.4.6 | Amazon Web Services | MIT | No known CVEs in 10.4.6 | Backup task scheduler | Medium |
| mbedtls-utils | 1.2.3 | Aspida Medical (in-house) | Proprietary | No known CVEs | Certificate validation utilities | High |
| CBOR Encoder/Decoder | 0.9.2 | Laurence Lundblade (GitHub) | BSD-3-Clause | No known CVEs | Health data serialization | Medium |
| NRF52840 HAL | 2.1.0 | Nordic Semiconductor | Proprietary (licensed) | No known CVEs | Hardware abstraction layer | Critical |
| OpenSSL (legacy, deprecated) | 1.1.1w | OpenSSL Project | Apache 2.0 | Multiple CVEs (see §4) | Legacy TLS fallback (disabled by default) | Low |
| SQLite 3 | 3.44.0 | D. Richard Hipp | Public Domain | CVE-2023-7345 (not affecting BP-200 use case) | Local health data storage | Medium |
| JSON-C Library | 0.16 | JSON-C Project | MIT | No known CVEs in 0.16 | Configuration and API responses | Low |

**SBOM Metadata:**
- **Format:** CycloneDX 1.5 XML (full version available on request)
- **Last Updated:** 2024-01-10
- **Verification Hash:** SHA-256: `a3f8e2c1d9b4...` (truncated)
- **Total Components:** 47 (11 shown; 36 sub-dependencies and build tools)

---

## 4. Vulnerability Handling Process (CRA Annex I Part II)

Aspida Medical has established a documented vulnerability management process compliant with CRA Annex I, Part II, Section 4:

**Discovery & Triage (0–2 days):**
- Internal security team and external researchers report vulnerabilities to `security@aspida-medical.it`
- CVSS v3.1 scoring and impact assessment conducted
- Severity classification: Critical (CVSS ≥9.0), High (7.0–8.9), Medium (4.0–6.9), Low (<4.0)

**Remediation (2–30 days depending on severity):**
- Critical vulnerabilities: patch within 14 days
- High: patch within 30 days
- Medium/Low: included in next scheduled release
- Firmware patches tested on hardware reference platforms
- Regression testing against all supported device variants

**Disclosure & Notification (30–90 days):**
- Coordinated disclosure timeline (see §5)
- Security advisories published on manufacturer website
- Affected users notified via in-app notification system
- CVE identifiers requested from NVD for all High/Critical issues

**Current Status (as of firmware 1.6.4):**
- **CVE-2023-4521** (Zephyr RTOS): Patched; no user exposure
- **CVE-2023-2680** (Nordic SoftDevice): Patched; affects only Bluetooth pairing under specific conditions
- **No active critical vulnerabilities** in current firmware

---

## 5. Coordinated Vulnerability Disclosure Policy

**Public Policy URL:** `https://www.aspida-medical.it/security-policy`

**Key Elements:**

1. **Reporting Channel:** `security@aspida-medical.it` (PGP key: 0x4F8A2E1D)
2. **Response Commitment:** Initial acknowledgment within 48 hours
3. **Embargo Period:** 90 days (extendable to 180 days for critical issues affecting deployed base)
4. **Researcher Recognition:** Public credit in security advisory (unless anonymity requested)
5. **Safe Harbor:** No legal action against good-faith security researchers
6. **Scope:** All firmware versions ≥1.0.0; hardware variants A, B, C

**Escalation Path:**
- Tier 1: Security team (response within 48 h)
- Tier 2: Product management + legal (if disclosure timeline disputed)
- Tier 3: External mediator (if unresolved after 30 days)

**Historical Disclosure:**
- **2023-11-15:** CVE-2023-4521 disclosed by external researcher; patched in 1.6.2
- **2023-12-01:** CVE-2023-2680 disclosed by Nordic Semiconductor; patched in 1.6.4

---

## 6. Update Mechanism and Verification of Authenticity

**Over-the-Air (OTA) Update Architecture:**

The VitaCheck BP-200 supports secure firmware updates via Bluetooth Low Energy, with the following controls:

**Authenticity Verification:**
- All firmware images signed with **ECDSA P-256** (private key held in secure HSM)
- Signature verified on-device before installation using public key stored in immutable ROM
- Certificate chain rooted in manufacturer's trusted CA (Aspida Medical Root CA, valid until 2034)
- Rollback protection: firmware version number checked; downgrades rejected

**Update Process:**
1. User initiates update via companion app (iOS/Android)
2. Device connects to update server (`updates.aspida-medical.it`, TLS 1.3 mandatory)
3. Firmware manifest (JSON) downloaded and verified (signature + hash)
4. Firmware binary streamed in 4 KB chunks; each chunk CRC-checked
5. Installation: device reboots into bootloader, verifies signature, writes to flash
6. Post-update: device boots new firmware, validates integrity, notifies app

**Integrity Mechanisms:**
- SHA-256 hash of entire firmware image
- HMAC-SHA256 for chunk-level integrity during download
- Secure boot: bootloader validates kernel signature before execution

**User Notification:**
- Mandatory update prompts for security patches (Critical/High severity)
- Optional update notifications for feature releases
- Update history logged locally and synced to cloud portal

---

## 7. Support Period and End-of-Life Policy

**Product Lifecycle:**

| Phase | Duration | Start Date | End Date | Support Level |
|-------|----------|-----------|---------|---------------|
| **Active Support** | 3 years | 2024-01-15 | 2027-01-15 | Full (patches + features) |
| **Extended Support** | 2 years | 2027-01-15 | 2029-01-15 | Security patches only |
| **End-of-Life** | — | 2029-01-15 | — | No updates; community support only |

**Security Patch Commitment:**
- Critical vulnerabilities: patched for entire support period (5 years)
- High severity: patched for 4 years
- Medium/Low: patched for 3 years (active support phase)

**End-of-Life Obligations:**
- Final security advisory published 90 days before EOL
- Users advised to migrate to successor product (VitaCheck BP-300, planned 2027)
- Firmware 1.6.4 (final release) remains available for download
- Cloud backend for firmware 1.x maintained for 12 months post-EOL (read-only)
- Local data export tool provided to facilitate user data portability

**Successor Product:** VitaCheck BP-300 (planned Q4 2026) will support data import from BP-200

---

## 8. Risk Assessment Against CRA Annex I Part I Essential Requirements (a)–(m)

**Requirement (a): Cybersecurity Risk Analysis**
- ✅ **Compliant:** STRIDE threat model completed; 47 threats identified and mitigated
- Risk matrix: 3 residual High risks (acceptable with compensating controls)
- Annual review scheduled; next review: 2024-12-15

**Requirement (b): Secure by Design & Default**
- ✅ **Compliant:** Encryption enabled by default (AES-256-GCM for all wireless traffic)
- Bluetooth pairing requires user confirmation (prevents passive eavesdropping)
- No hardcoded credentials; unique per-device keys generated at manufacturing

**Requirement (c): Secure Development Practices**
- ✅ **Compliant:** SDLC follows ISO/IEC 27034 principles
- Code review mandatory for all commits; static analysis (Coverity) integrated in CI/CD
- Security training: all developers complete annual CWE/OWASP training

**Requirement (d): Vulnerability Handling (see §4)**
- ✅ **Compliant:** Documented process; 90-day disclosure timeline; active monitoring

**Requirement (e): Logging & Monitoring**
- ✅ **Compliant:** Device logs authentication events, failed pairing attempts, firmware updates
- Logs stored locally (48-hour rolling buffer); optional cloud sync with user consent
- No sensitive health data logged; PII redacted from all logs

**Requirement (f): Incident Response**
- ✅ **Compliant:** Incident response plan documented; contact: `security@aspida-medical.it`
- Escalation to CERT/CC and relevant authorities within 72 hours of confirmed breach

**Requirement (g): Cryptographic Standards**
- ✅ **Compliant:** AES-256, SHA-256, ECDSA P-256, TLS 1.3
- No deprecated algorithms in active use; legacy OpenSSL 1.1.1 disabled by default

**Requirement (h): Supply Chain Security**
- ✅ **Compliant:** Component suppliers vetted; SBOMs required from all vendors
- Firmware build reproducible; source code integrity verified via signed commits

**Requirement (i): Hardware Security**
- ✅ **Compliant:** NRF52840 MCU includes ARM TrustZone; secure boot enabled
- Tamper detection: device detects physical case opening (optional alert)

**Requirement (j): Secure Installation & Configuration**
- ✅ **Compliant:** Out-of-box: device requires Bluetooth pairing before operation
- First-time setup wizard enforces password creation (≥8 characters, complexity rules)

**Requirement (k): User Awareness & Documentation**
- ✅ **Compliant:** User manual includes cybersecurity section (translated into 12 EU languages)
- In-app security tips displayed on first launch and quarterly thereafter

**Requirement (l): Accessibility & Usability**
- ✅ **Compliant:** Security features do not impede accessibility (WCAG 2.1 AA compliant)
- Pairing process supports voice guidance for visually impaired users

**Requirement (m): Resilience & Availability**
- ✅ **Compliant:** Device operates offline; cloud sync is optional
- Graceful degradation: loss of Bluetooth does not affect local measurement capability

**Summary:** All 13 essential requirements (a)–(m) assessed as **Compliant** with documented evidence.

---

## 9. Conformity Assessment Route (Annex VIII Module Selection)

**Applicable Conformity Assessment Modules:**

| Aspect | Module | Route | Justification |
|--------|--------|-------|---------------|
| **Cybersecurity (CRA)** | Module B + C | Self-assessment + technical file | Standard risk product; no notified body required |
| **Medical Device (MDR)** | Module A | Self-assessment | Class IIa, non-sterile, non-measuring device (blood pressure is measured, not calculated) |
| **Radio Equipment (RED)** | Module A | Self-assessment | Bluetooth LE; no frequency-specific restrictions |

**CRA Conformity Assessment Process:**

1. **Module B (Technical Documentation):**
   - SBOM prepared (CycloneDX 1.5 format)
   - Vulnerability analysis completed
   - Update mechanism documented
   - Risk assessment report (47 pages, available on request)

2. **Module C (Quality Assurance):**
   - Internal quality management system (ISO 13485 certified for MDR)
   - Firmware testing protocol: 1,200+ test cases covering security scenarios
   - Penetration testing by external firm (Synopsys, 2024-01-08): no critical findings
   - Compliance verification checklist completed and signed

**Notified Body Involvement:** None required for CRA (standard risk product)

**Timeline:**
- Technical file compilation: 2023-10-01 to 2024-01-10
- Internal review & approval: 2024-01-10 to 2024-01-15
- DoC signature: 2024-01-15

---

## 10. EU Declaration of Conformity Content

**[FULL EU DECLARATION OF CONFORMITY]**

The manufacturer, **Aspida Medical S.r.l.**, Via Innovazione 12, 20100 Milan, Italy, hereby declares that the product:

**Product:** VitaCheck BP-200 Bluetooth Blood Pressure Monitor  
**Model:** BP-200-v1 (hardware variants A, B, C)  
**Firmware Version:** 1.6.4  
**Serial Number Range:** ASP-BP200-2024-000001 to ASP