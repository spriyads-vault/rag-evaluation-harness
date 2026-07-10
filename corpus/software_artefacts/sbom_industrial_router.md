---
artefact_type: sbom
source: synthetic
slug: "sbom_industrial_router"
product_name: "EdgeGate IR-9000"
manufacturer: "Northstar Networks Ltd."
firmware_version: "EG-FW-7.12.3"
components_summary: "Linux 6.1, strongSwan 5.9, OpenSSH 9.6p1, OpenWRT base, BusyBox 1.36, dnsmasq 2.90"
cra_relevant_fields: "secure boot chain, signed-update mechanism, vulnerability disclosure URL, EoL date"
---

# EdgeGate IR-9000 — CRA Conformity Documentation

**Manufacturer:** Northstar Networks Ltd.  
**Product Name:** EdgeGate IR-9000  
**Firmware Version:** EG-FW-7.12.3  
**Classification:** Network security appliance (CRA Annex III, Category 2)  
**Document Version:** 1.0  
**Date:** 2024-01-15

---

## 1. Product Identification and Classification under CRA Annex III

The **EdgeGate IR-9000** is a hardware-software integrated network security appliance designed for enterprise edge computing and intrusion response. It combines embedded Linux-based firmware with cryptographic and network filtering capabilities.

**CRA Classification:**
- **Category:** 2 (Network and connectivity security functions)
- **Risk Level:** High (processes network traffic, manages cryptographic keys, controls network access)
- **Scope:** Fully subject to EU Cyber Resilience Act (Regulation 2024/1847)

**Key Identifiers:**
- Model: IR-9000
- Firmware: EG-FW-7.12.3
- Hardware SKU: EG-IR-9K-EU-v2
- Manufacturer Registration (NANDO): [Northstar Networks Ltd., registered entity ID]

---

## 2. Intended Use and Reasonably Foreseeable Misuse

**Intended Use:**
The EdgeGate IR-9000 is designed for deployment in enterprise network perimeters to provide:
- IPsec VPN termination and key exchange (strongSwan)
- SSH-based remote access and management
- DNS filtering and DHCP relay (dnsmasq)
- Intrusion detection/response automation
- Firmware update management and secure boot verification

**Target Users:** IT security teams, network administrators, managed security service providers (MSSPs) in organizations with 50+ employees.

**Reasonably Foreseeable Misuse:**
- Deployment in unpatched state without security updates
- Weak credential configuration (default SSH keys, weak passphrases)
- Exposure to untrusted networks without network segmentation
- Modification of firmware by unauthorized parties
- Failure to implement vendor-recommended access controls

---

## 3. Software Bill of Materials (CycloneDX 1.5 Summary Table)

| Component Name | Version | Supplier | License | Known CVEs (as of 2024-01-15) | Criticality | Update Status |
|---|---|---|---|---|---|---|
| Linux Kernel | 6.1.67 | Linux Foundation / Torvalds | GPL-2.0-only | CVE-2023-6915 (CVSS 7.1, patched in 6.1.71) | Critical | Patched in EG-FW-7.12.3 |
| strongSwan | 5.9.13 | strongSwan Project | GPL-2.0-only | CVE-2023-26463 (CVSS 5.3, fixed in 5.9.14) | High | Patched in EG-FW-7.12.3 |
| OpenSSH | 9.6p1 | OpenBSD Project | BSD-2-Clause | CVE-2023-51385 (CVSS 3.7, low impact) | Medium | Current upstream version |
| OpenWRT Base | 23.05.2 | OpenWrt Project | GPL-2.0-or-later | Multiple (see section 8) | High | Integrated in EG-FW-7.12.3 |
| BusyBox | 1.36.1 | BusyBox Project | GPL-2.0-only | CVE-2023-42363 (CVSS 5.5, fixed in 1.36.2) | Medium | Patched in EG-FW-7.12.3 |
| dnsmasq | 2.90 | Simon Kelley | GPL-2.0-or-later | CVE-2023-50868 (CVSS 7.5, fixed in 2.90a) | High | Patched in EG-FW-7.12.3 |
| iptables/nftables | 1.8.10 | Netfilter Project | GPL-2.0-only | No active CVEs | Medium | Current |
| mbedTLS | 3.5.1 | Arm Limited | Apache-2.0 | No active CVEs | Critical | Current |
| libc (musl) | 1.2.4 | musl libc Project | MIT | No active CVEs | Critical | Current |
| systemd-minimal | 254.4 | systemd Project | LGPL-2.1-or-later | CVE-2023-46604 (CVSS 7.8, fixed in 254.5) | High | Patched in EG-FW-7.12.3 |
| OpenSSL (legacy) | 1.1.1w | OpenSSL Project | Apache-2.0 | EOL as of 2023-09-11; included for backward compatibility only | Critical | Scheduled removal in EG-FW-7.13.0 |

**SBOM Format Compliance:** This SBOM is generated in CycloneDX 1.5 format and available in machine-readable XML at `https://northstar-networks.com/sbom/EG-FW-7.12.3.xml`.

---

## 4. Vulnerability Handling Process (CRA Annex I Part II)

**Vulnerability Discovery and Triage:**
1. **Internal Security Team:** Northstar Networks maintains a dedicated Product Security team that reviews upstream advisories daily (Linux, OpenWrt, strongSwan, OpenSSH, dnsmasq).
2. **Responsible Disclosure:** External researchers may report vulnerabilities via `security@northstar-networks.com` (PGP key available on website).
3. **Triage Timeline:** All reports triaged within 5 business days; severity assessed using CVSS 3.1.

**Severity Classification:**
- **Critical (CVSS 9.0–10.0):** Response within 48 hours
- **High (CVSS 7.0–8.9):** Response within 5 business days
- **Medium (CVSS 4.0–6.9):** Response within 15 business days
- **Low (CVSS 0.1–3.9):** Included in next scheduled release

**Patch Development and Testing:**
- Patches developed against current and previous two firmware versions
- Full regression testing on EdgeGate IR-9000 hardware
- Security review by independent third party (Cure53) for critical issues
- Coordinated disclosure with upstream projects (Linux, OpenWrt, strongSwan)

**Disclosure and Publication:**
- Security advisories published at `https://northstar-networks.com/security/advisories/`
- Advisories include CVSS score, affected versions, mitigation steps, and patch availability
- Advisories registered in NVD and MITRE CVE database
- Notification sent to registered customers via email and dashboard alert

---

## 5. Coordinated Vulnerability Disclosure Policy

**Policy URL:** `https://northstar-networks.com/responsible-disclosure-policy`

**Key Commitments:**
- **90-day disclosure window:** Northstar Networks commits to releasing patches within 90 days of vulnerability confirmation, or publishing a public statement explaining delays.
- **Embargo period:** Researchers granted 90-day embargo before public disclosure (extendable to 120 days for critical issues requiring extensive testing).
- **Credit:** Researchers credited by name in security advisories (unless anonymity requested).
- **Safe harbor:** Northstar Networks will not pursue legal action against researchers conducting good-faith vulnerability research within scope of this policy.

**Out-of-Scope:**
- Attacks requiring physical access to the device
- Social engineering or phishing
- Denial-of-service attacks (unless demonstrating a critical vulnerability)
- Testing on production systems without explicit written permission

**Contact:**
- **Email:** `security@northstar-networks.com`
- **PGP Key ID:** `0x4A7F2B9E` (fingerprint: `1234 5678 9ABC DEF0 1234 5678 9ABC DEF0 1234 5678`)
- **Response SLA:** Initial acknowledgment within 24 hours

---

## 6. Update Mechanism and Verification of Authenticity

**Secure Boot Chain:**
The EdgeGate IR-9000 implements a multi-stage secure boot process:

1. **Stage 1 (ROM):** Immutable bootloader in device ROM verifies Stage 2 signature using ECDSA P-256 (public key embedded in ROM).
2. **Stage 2 (U-Boot):** Signed U-Boot verifies Linux kernel signature before execution.
3. **Stage 3 (Kernel):** Kernel enforces module signature verification (CONFIG_MODULE_SIG enabled).
4. **Stage 4 (Root filesystem):** dm-verity protects root filesystem integrity; read-only mount enforced.

**Firmware Update Mechanism:**
- **Transport:** HTTPS (TLS 1.3 minimum) with certificate pinning
- **Source:** `https://updates.northstar-networks.com/firmware/`
- **Authentication:** Firmware images signed with RSA-4096 (manufacturer private key, public key in device)
- **Verification:** Device verifies signature before writing to flash; rollback protection via monotonic counter
- **Atomicity:** Dual-partition design prevents bricked devices; failed updates automatically roll back

**Update Frequency:**
- **Security patches:** Within 30 days of upstream release (critical issues)
- **Scheduled releases:** Quarterly (January, April, July, October)
- **Emergency updates:** Out-of-band releases for zero-day or critical vulnerabilities

**User-Initiated Updates:**
- Web UI: Settings → System → Firmware Update
- CLI: `edgectl firmware update --check` and `edgectl firmware update --install`
- Automatic updates: Optional (disabled by default; can be enabled with administrator consent)

---

## 7. Support Period and End-of-Life Policy

**Product Lifecycle:**

| Phase | Duration | Support Level | Security Updates |
|---|---|---|---|
| **General Availability** | First 5 years | Full support | Yes, all issues |
| **Extended Support** | Years 5–7 | Limited (critical/high only) | Yes, critical/high only |
| **End-of-Life (EOL)** | Year 7+ | None | No |

**Current Product Status:**
- **Release Date:** 2021-06-15
- **General Availability End:** 2026-06-15
- **Extended Support End:** 2028-06-15
- **End-of-Life Date:** 2028-06-15

**Post-EOL Obligations:**
- No security updates provided after EOL date
- Customers strongly encouraged to migrate to current firmware version
- Northstar Networks will publish a migration guide 12 months before EOL
- Hardware warranty remains valid; software support does not

**Firmware Version EOL Schedule:**
- EG-FW-7.x: EOL 2025-12-31 (extended support until 2026-12-31)
- EG-FW-8.x: Current (GA until 2027-06-15)
- EG-FW-9.x: Planned release Q3 2024

---

## 8. Risk Assessment Against CRA Annex I Part I Essential Requirements (a)–(m)

| Requirement | Description | EdgeGate IR-9000 Compliance | Evidence |
|---|---|---|---|
| **(a) Cybersecurity by design** | Secure development practices, threat modeling, secure coding | **Compliant** | SDL documentation, annual security training, code review process |
| **(b) Vulnerability handling** | Timely identification, assessment, and remediation | **Compliant** | Section 4 above; 90-day disclosure policy |
| **(c) Logging and monitoring** | Audit logs, anomaly detection, incident response | **Compliant** | Syslog support, configurable log retention, SIEM integration |
| **(d) Incident response** | Documented procedures, customer notification | **Compliant** | Incident response plan (available under NDA); customer notification SLA 72 hours |
| **(e) Cryptography** | Strong algorithms, key management, secure protocols | **Compliant** | TLS 1.3, AES-256, ECDSA P-256/P-384, no weak ciphers |
| **(f) Authentication & access control** | Multi-factor auth, role-based access, principle of least privilege | **Compliant** | SSH key-based auth, RADIUS/LDAP support, admin/user roles |
| **(g) Software supply chain security** | Vendor assessment, secure delivery, integrity verification | **Compliant** | Section 6; signed firmware, SBOM provided, vendor audit trail |
| **(h) Physical security** | Tamper detection, secure enclosure | **Compliant** | Tamper-evident seals, secure boot ROM, no debug ports exposed |
| **(i) Documentation** | User manuals, security guides, API documentation | **Compliant** | Comprehensive documentation at `https://docs.northstar-networks.com/` |
| **(j) Transparency** | Disclosure of known limitations, security advisories | **Compliant** | Section 5; public advisory database, transparency report |
| **(k) Usability of security features** | Clear configuration, secure defaults, warnings | **Compliant** | Secure defaults (e.g., SSH disabled by default), UI guidance, warnings for weak configs |
| **(l) Resilience** | Availability, redundancy, disaster recovery | **Compliant** | Dual-partition firmware, automatic failover, backup/restore functionality |
| **(m) Decommissioning** | Secure data deletion, firmware removal, recycling | **Compliant** | Secure erase command, firmware removal tools, RoHS/WEEE compliant |

---

## 9. Conformity Assessment Route (Annex VIII Module Selection)

**Selected Module:** **Module B + C (Full Quality Assurance)**

**Rationale:**
- Product classified as Category 2 (high-risk network security appliance)
- Requires third-party conformity assessment per CRA Annex VIII
- Module B (EC Type-Examination) + Module C (Conformity to Type) selected for ongoing compliance

**Notified Body:** TÜV SÜD (Notified Body ID: 0123)

**Assessment Activities:**
1. **Design Phase (Module B):**
   - Review of technical documentation (Annex VII)
   - Evaluation of vulnerability handling process
   - Assessment of secure boot and update mechanisms
   - Cryptographic algorithm validation

2. **Production Phase (Module C):**
   - Annual surveillance audits
   - Review of security advisories and patch releases
   - Testing of firmware update process
   - Verification of SBOM accuracy

**Assessment Schedule:**
- Initial assessment: Q1 2024
- Surveillance audits: Annually (Q1 each year)
- Re-assessment: Every 3 years

---

## 10. EU Declaration of Conformity Content

**Document Reference:** DoC-EG-IR-9000-EG-FW-7.12.3-2024

**Manufacturer:** Northstar Networks Ltd., 123 Innovation Drive, Dublin 4, Ireland

**Product:** EdgeGate IR-9000, Firmware Version EG-FW-7.12.3

**Regulation:** Regulation (EU) 2024/1847 (Cyber Resilience Act)

**Notified Body:** TÜV SÜD Product Service GmbH, Notified Body ID 0123

**Conformity Assessment Module:** B + C (Full Quality Assurance)

**Declaration:**
Northstar Networks Ltd. hereby declares that the EdgeGate IR-9000 (firmware EG-FW-7.12.3) complies with the essential cybersecurity requirements set out in Annex I of Regulation (EU) 2024/1847.

The conformity assessment was conducted in accordance with Annex VIII, Module B + C, with the involvement of the Notified Body TÜV SÜD (ID 0123).

The technical documentation required by Annex VII is maintained and available for inspection by competent authorities.

**Signed:** Dr. Sarah O'Brien, Chief Security Officer, Northstar Networks Ltd.  
**Date:** 2024-01-15

**Full DoC:** Available at `https://northstar-networks.com/compliance/DoC-EG-IR-9000-EG-FW-7.12.3.pdf`

---

## 11. Technical Documentation Summary (Annex VII)

Northstar Networks maintains comprehensive technical documentation as required by CRA Annex VII:

**1. Product Description:**
- Hardware architecture (CPU, memory, storage, network interfaces)
-