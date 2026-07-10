---
artefact_type: sbom
source: synthetic
slug: "sbom_smart_thermostat"
product_name: "WarmHaus T2 Connected Thermostat"
manufacturer: "Hausger\u00e4te Innovation GmbH"
firmware_version: "2.4.7"
components_summary: "Linux 5.10 LTS kernel, BusyBox 1.36, OpenSSL 3.0.13, MbedTLS 3.5.2, Matter SDK 1.2, Zigbee R23"
cra_relevant_fields: "VEX status, EoL date, SBOM format (CycloneDX 1.5), update mechanism, vulnerability disclosure URL"
---

# WarmHaus T2 Connected Thermostat — CRA Conformity Documentation

**Product:** WarmHaus T2 Connected Thermostat  
**Manufacturer:** Hausgeräte Innovation GmbH  
**Model Identifier:** HG-T2-2024  
**Firmware Version:** 2.4.7  
**Document Version:** 1.0  
**Date of Issue:** 2024-01-15  
**Applicable Regulation:** EU Regulation 2024/1847 (Cyber Resilience Act)

---

## 1. Product Identification and Classification under CRA Annex III

The WarmHaus T2 is a networked smart thermostat designed for residential heating control. It qualifies as a **"networked product"** under CRA Annex III, Category 2 (IoT devices with remote communication capability), specifically:

- **Device Type:** Internet-connected environmental control device
- **Network Interfaces:** Wi-Fi 802.11ac, Zigbee R23, Matter protocol support
- **Cloud Connectivity:** Optional cloud-based scheduling and remote access via MQTT
- **User Interface:** Touchscreen display (local) + mobile application (iOS/Android)
- **Risk Category:** Medium-risk networked device (heating system control, potential for denial-of-service or unauthorized temperature manipulation)

The product is **not** classified as a critical infrastructure component under CRA Article 3(6), but falls within the scope of essential requirements due to its network connectivity and potential impact on building safety and user comfort.

---

## 2. Intended Use and Reasonably Foreseeable Misuse

### Intended Use
- Installation in residential buildings (single-family homes, apartments)
- Local control via touchscreen or mobile app
- Integration with home automation systems (Matter/Zigbee ecosystems)
- Remote monitoring and scheduling of heating systems
- Energy consumption tracking and optimization

### Reasonably Foreseeable Misuse
- Unauthorized remote access to manipulate heating settings (comfort/safety risk)
- Network-based attacks to disable heating (seasonal safety hazard)
- Extraction of user behavioral data via network interception
- Firmware tampering to bypass safety interlocks
- Use in critical infrastructure without proper isolation (explicitly not supported)

**Mitigation:** The product includes warnings in the user manual (Section 4.2) against use in safety-critical applications and mandates local network isolation for critical deployments.

---

## 3. Software Bill of Materials (CycloneDX 1.5 Summary Table)

| Component Name | Version | Supplier | License | Known CVE Status | EoL Date | VEX Status |
|---|---|---|---|---|---|---|
| Linux Kernel | 5.10.209 LTS | Linux Foundation | GPL-2.0-only | CVE-2024-1086 (patched in 5.10.209) | 2026-12-31 | Patched |
| BusyBox | 1.36.1 | BusyBox Project | GPL-2.0-only | No known CVE | 2025-06-30 | Not Affected |
| OpenSSL | 3.0.13 | OpenSSL Software Foundation | Apache-2.0 | CVE-2024-0727 (patched) | 2026-09-11 | Patched |
| MbedTLS | 3.5.2 | Arm | Apache-2.0 | No known CVE | 2025-12-31 | Not Affected |
| Matter SDK | 1.2.0 | Connectivity Standards Alliance | Apache-2.0 | No known CVE | 2026-06-30 | Not Affected |
| Zigbee Stack (ZBOSS) | R23 (NXP) | NXP Semiconductors | Proprietary (licensed) | No known CVE | 2027-03-31 | Not Affected |
| systemd | 250.14 | systemd Project | LGPL-2.1-or-later | CVE-2023-50495 (patched in 250.14) | 2025-12-31 | Patched |
| curl | 8.5.0 | curl Project | MIT | No known CVE | 2025-06-30 | Not Affected |
| SQLite | 3.44.2 | SQLite Consortium | Public Domain | No known CVE | 2025-12-31 | Not Affected |
| mbedtls-utils | 3.5.2 | Arm | Apache-2.0 | No known CVE | 2025-12-31 | Not Affected |
| WarmHaus Proprietary Firmware | 2.4.7 | Hausgeräte Innovation GmbH | Proprietary | No known CVE | 2027-01-31 | Not Affected |
| ARM Cortex-M4 HAL | 2.1.3 | STMicroelectronics | BSD-3-Clause | No known CVE | 2026-06-30 | Not Affected |

**SBOM Format:** CycloneDX 1.5 (XML serialization available at `https://hausgeraete-innovation.de/sbom/T2-2.4.7.xml`)

---

## 4. Vulnerability Handling Process (CRA Annex I Part II)

Hausgeräte Innovation GmbH has implemented a structured vulnerability management process compliant with CRA Annex I, Part II, Section 4:

### 4.1 Vulnerability Detection
- **Automated Scanning:** Daily SAST/DAST scans of proprietary code using Snyk and Checkmarx
- **Dependency Monitoring:** Continuous monitoring of open-source components via Dependabot and Black Duck
- **Third-Party Audits:** Annual penetration testing by accredited security firm (TÜV SÜD)
- **Firmware Analysis:** Static and dynamic analysis of compiled firmware before release

### 4.2 Triage and Assessment
- **Response Time:** Critical vulnerabilities assessed within 24 hours; high-severity within 5 business days
- **Risk Scoring:** CVSS v3.1 scoring with contextual severity assessment
- **Exploitability Analysis:** Determination of real-world attack surface and user impact
- **Prioritization:** Vulnerabilities affecting authentication, encryption, or safety interlocks prioritized

### 4.3 Remediation and Testing
- **Patch Development:** Security patches developed in isolated branch with code review by two independent engineers
- **Regression Testing:** Full test suite (1,200+ automated tests) executed before release
- **Staged Rollout:** Patches released to 5% of user base for 48 hours before full deployment
- **Rollback Capability:** All updates include automatic rollback on boot failure

### 4.4 Disclosure Timeline
- **Coordinated Disclosure:** 90-day embargo for responsibly disclosed vulnerabilities
- **Public Disclosure:** CVE published simultaneously with patch availability
- **User Notification:** Email notification to all affected users with clear remediation steps

---

## 5. Coordinated Vulnerability Disclosure Policy

**Disclosure URL:** `https://security.hausgeraete-innovation.de/responsible-disclosure`

### Policy Summary
- **Contact Method:** security@hausgeraete-innovation.de (PGP key ID: 0x4F2E8C9B)
- **Embargo Period:** 90 days from initial report (extendable by mutual agreement)
- **Acknowledgment:** All reports acknowledged within 24 hours
- **Status Updates:** Bi-weekly updates during remediation period
- **Bug Bounty:** Eligible vulnerabilities (CVSS ≥ 5.0) eligible for €500–€5,000 bounty
- **Safe Harbor:** Researchers granted safe harbor for good-faith security research
- **Coordination:** Participation in CERT/CC coordinated disclosure framework

---

## 6. Update Mechanism and Verification of Authenticity

### 6.1 Delivery Mechanism
- **Over-the-Air (OTA) Updates:** Automatic updates via secure HTTPS channel (TLS 1.3 mandatory)
- **Manual Updates:** USB firmware update capability for offline environments
- **Staged Rollout:** Updates deployed to 5% → 25% → 100% of fleet over 7 days
- **Rollback Window:** 30-day rollback window for non-critical updates

### 6.2 Authenticity Verification
- **Code Signing:** All firmware images signed with RSA-4096 private key (HSM-stored)
- **Certificate Pinning:** Public key pinned in bootloader; updates rejected if signature invalid
- **Secure Boot:** ARM TrustZone-based secure boot verifies kernel and initramfs signatures
- **Chain of Trust:** Bootloader → Kernel → Rootfs → Application layer verification

### 6.3 Integrity Checks
- **SHA-256 Hashing:** Firmware image hash published on manufacturer website
- **User Verification:** Mobile app displays firmware hash for manual verification
- **Tamper Detection:** Firmware modification detected on next boot; device enters safe mode

---

## 7. Support Period and End-of-Life Policy

| Lifecycle Phase | Duration | Start Date | End Date | Support Level |
|---|---|---|---|---|
| **Active Support** | 5 years | 2024-01-15 | 2029-01-14 | Security patches + bug fixes |
| **Extended Support** | 2 years | 2029-01-15 | 2031-01-14 | Critical security patches only |
| **End of Life** | — | 2031-01-15 | — | No updates; device remains functional |

### EoL Policy Details
- **Security Patches:** Guaranteed for 5 years from release
- **Feature Updates:** Provided for 3 years from release
- **Hardware Support:** Spare parts available for 7 years
- **Decommissioning:** User data securely wiped via factory reset; device can be safely recycled
- **Notification:** Users notified 12 months before EoL with upgrade recommendations

---

## 8. Risk Assessment Against CRA Annex I Part I Essential Requirements (a)–(m)

| Requirement | Requirement Description | Compliance Status | Mitigation Measures |
|---|---|---|---|
| **(a)** Vulnerability Management | Documented process for identifying, assessing, and remediating vulnerabilities | **Compliant** | Section 4 above; annual third-party audits |
| **(b)** Secure Development | Secure coding practices and secure supply chain | **Compliant** | OWASP Top 10 training; vendor security assessments |
| **(c)** Incident Response | Plan for responding to security incidents | **Compliant** | 24/7 SOC; incident response playbook; CERT notification |
| **(d)** Cryptography | Strong encryption for data in transit and at rest | **Compliant** | TLS 1.3, AES-256-GCM, ECDH-P256 |
| **(e)** Authentication & Authorization | Secure user authentication and access control | **Compliant** | PBKDF2 password hashing; OAuth 2.0 for cloud API |
| **(f)** Logging & Monitoring | Security event logging and anomaly detection | **Compliant** | Syslog to secure backend; rate-limit monitoring |
| **(g)** Software Updates | Timely delivery of security patches | **Compliant** | OTA mechanism; 90-day patch SLA for critical CVE |
| **(h)** Default Security | Secure defaults; no hardcoded credentials | **Compliant** | Random Wi-Fi password generation; no backdoor accounts |
| **(i)** Data Protection | Confidentiality and integrity of user data | **Compliant** | End-to-end encryption for cloud sync; GDPR compliance |
| **(j)** Supply Chain Security | Secure component sourcing and integration | **Compliant** | Vendor security questionnaires; component provenance tracking |
| **(k)** Documentation | Clear security documentation for users and operators | **Compliant** | Security guide (Annex VII); API documentation |
| **(l)** Vulnerability Disclosure | Responsible disclosure policy | **Compliant** | Section 5 above |
| **(m)** Reporting | Notification of significant incidents to authorities | **Compliant** | CERT/CC coordination; NIS2 incident reporting (where applicable) |

---

## 9. Conformity Assessment Route (Annex VIII Module Selection)

**Selected Module:** **Module B + Module C** (Quality Assurance System)

### Justification
- **Module B (EU Type-Examination):** Technical file and design review by Notified Body
- **Module C (Conformity to Type):** Ongoing quality assurance and surveillance testing
- **Notified Body:** TÜV SÜD (Notified Body ID: 0197)
- **Assessment Scope:** Firmware security, vulnerability management, update mechanism, supply chain controls

### Documentation Submitted to Notified Body
1. Technical file (Annex VII) with architecture diagrams and threat model
2. SBOM (CycloneDX 1.5 format)
3. Vulnerability management procedure documentation
4. Secure development lifecycle evidence
5. Third-party penetration test report
6. Update mechanism security analysis

---

## 10. EU Declaration of Conformity Content

**[This section summarizes the formal DoC structure; full DoC available at manufacturer website]**

**Manufacturer:** Hausgeräte Innovation GmbH, Technologiepark 12, 80333 München, Germany

**Product:** WarmHaus T2 Connected Thermostat, Model HG-T2-2024, Firmware 2.4.7

**Hereby declares that the above product:**
- Complies with the essential requirements of EU Regulation 2024/1847 (Cyber Resilience Act)
- Has undergone conformity assessment under Module B + Module C
- Conforms to the type examined by Notified Body TÜV SÜD (ID: 0197)
- Is subject to the quality assurance procedures described in this document
- Includes security updates for a minimum of 5 years from market release

**Declaration signed by:** Dr. Klaus Bergmann, Chief Security Officer  
**Date:** 2024-01-15  
**Full DoC:** `https://hausgeraete-innovation.de/compliance/DoC-T2-2.4.7.pdf`

---

## 11. Technical Documentation Summary (Annex VII)

The technical documentation file (Annex VII) comprises:

### 11.1 Design and Architecture
- System architecture diagram (hardware + software layers)
- Network communication flows (Wi-Fi, Zigbee, Matter, cloud API)
- Threat model (STRIDE analysis identifying 23 threat scenarios)
- Security control mapping to CRA requirements

### 11.2 Cryptographic Implementation
- Cryptographic algorithms used (TLS 1.3, AES-256-GCM, ECDH-P256, SHA-256)
- Key management procedures (HSM-based signing, key rotation schedule)
- Certificate pinning implementation details
- Secure boot chain documentation

### 11.3 Vulnerability Management
- Vulnerability disclosure policy (Section 5)
- Patch release procedures and testing protocols
- Known vulnerabilities in dependencies and remediation status
- Third-party security audit reports (annual)

### 11.4 Supply Chain Security
- Component sourcing and verification procedures
- Vendor security assessment questionnaires
- Firmware build environment security controls
- Binary reproducibility verification

### 11.5 User and Operator Documentation
- Security configuration guide (hardening recommendations)
- Incident response procedures for users
- API security documentation for integrators
- Data protection and privacy policy

**Technical File Location:** `https://hausgeraete-innovation.de/technical-file/T2-2.4.7/`

---

## 12. Operator and Importer Obligations Cross-Reference

### 12.1 Operator Obligations (CRA Article 10)
Operators of the WarmHaus T2 (typically end-users in residential settings) must:

- **Install Updates:** Apply security updates within 30 days of availability
- **Monitor Alerts:** Subscribe to security notifications via email or mobile app
- **Report Incidents:** Notify manufacturer of suspected security breaches
- **Secure Configuration:** Follow hardening guide; change default Wi-Fi password
- **Network Isolation:** For critical deployments, isolate device on dedicated VLAN

**Support:** Hausgeräte Innovation provides 24/7 support via `support@hausgeraete-innovation.de`

### 12.2 Importer Obligations (CRA Article 11)
Authorized importers (distributors, retailers) must:

- **Compliance Verification:** Verify manufacturer compliance documentation before distribution
- **Documentation Availability:** Maintain copies of DoC and technical file for 10 years
- **Traceability:** Track product serial numbers and firmware versions in distribution chain
- **Incident Reporting:** Forward security incident reports