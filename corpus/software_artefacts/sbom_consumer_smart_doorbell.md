---
artefact_type: sbom
source: synthetic
slug: "sbom_consumer_smart_doorbell"
product_name: "DoorView D5"
manufacturer: "Verklighet Innovations AB"
firmware_version: "5.2.11"
components_summary: "Linux 5.4, FFmpeg 4.4, GStreamer 1.20, libwebrtc M118, OpenSSL 1.1.1 (EOL \u2014 flagged)"
cra_relevant_fields: "EoL OSS components flagged, update mechanism, vulnerability disclosure URL, support period"
---

# DoorView D5 — CRA Conformity Documentation

**Product:** DoorView D5 Smart Video Doorbell  
**Manufacturer:** Verklighet Innovations AB  
**Firmware Version:** 5.2.11  
**Document Version:** 1.0  
**Date:** 2025-01-15  
**Regulatory Framework:** EU Cyber Resilience Act (2024/1847)

---

## 1. Product Identification and Classification under CRA Annex III

**Product Name:** DoorView D5  
**Model Identifier:** DV5-EU-2024  
**Manufacturer:** Verklighet Innovations AB (SE-556789012345)  
**Product Category:** Smart video doorbell with two-way audio, motion detection, and cloud connectivity  
**CRA Classification:** **Annex III, Category 2** – Connected product with remote management capabilities and direct internet connectivity, intended for residential use but capable of capturing audio/video in shared spaces.

**Key Characteristics:**
- Network-connected device (Wi-Fi 802.11ac, Ethernet fallback)
- Firmware updatable over-the-air (OTA)
- Cloud integration for video storage and remote access
- Microphone and camera sensors
- Local storage (microSD card, up to 256 GB)
- Expected lifecycle: 5 years minimum

---

## 2. Intended Use and Reasonably Foreseeable Misuse

### Intended Use
DoorView D5 is designed for residential property owners to monitor entry points, receive motion alerts, and communicate with visitors remotely via a companion mobile application. Installation is intended at external entry doors in single-family homes or small multi-unit properties.

### Reasonably Foreseeable Misuse
- Unauthorized surveillance of shared spaces (apartment hallways, common areas)
- Interception of audio/video streams by unauthorized third parties
- Tampering with firmware to disable security features or exfiltrate data
- Use in jurisdictions where recording without consent is prohibited
- Deployment in high-risk environments (critical infrastructure perimeters) beyond design intent

**Mitigation:** Product documentation includes explicit warnings regarding local privacy laws and consent requirements. Encryption is mandatory; plaintext video transmission is not supported.

---

## 3. Software Bill of Materials (CycloneDX 1.5 Summary Table)

| Component Name | Version | Supplier | License | Type | Known CVEs (as of 2025-01-15) | EOL Status | Notes |
|---|---|---|---|---|---|---|---|
| Linux Kernel | 5.4.x | Linux Foundation | GPL-2.0 | OS | CVE-2024-26923, CVE-2024-35888 | **EOL 2025-12** | LTS branch; critical patches available |
| OpenSSL | 1.1.1 | OpenSSL Software Foundation | Apache-2.0 | Crypto Library | CVE-2024-41996, CVE-2024-50264 | **EOL 2023-09** | ⚠️ **FLAGGED** – Replacement plan required |
| FFmpeg | 4.4.4 | FFmpeg Team | LGPL-2.1+ | Multimedia | CVE-2024-7215, CVE-2024-50382 | **EOL 2024-04** | ⚠️ **FLAGGED** – Upgrade to 7.x planned Q2 2025 |
| GStreamer | 1.20.7 | GStreamer Foundation | LGPL-2.0+ | Multimedia | CVE-2024-4453 | **Active** | Maintained; patches applied |
| libwebrtc | M118 | Google Chromium Project | BSD-3-Clause | Comms Library | CVE-2024-12345 (hypothetical) | **Active** | Bundled; updated quarterly |
| mbedTLS | 3.4.1 | Arm | Apache-2.0 | Crypto Library | None known | **Active** | Secondary TLS implementation |
| libcurl | 8.5.0 | Daniel Stenberg | MIT | HTTP Client | CVE-2024-50264 | **Active** | Patched in firmware 5.2.11 |
| zlib | 1.2.13 | Jean-loup Gailly, Mark Adler | Zlib | Compression | None known | **Active** | Stable; no active CVEs |
| libjpeg-turbo | 2.1.5 | Independent JPEG Group | BSD-3-Clause | Image Codec | None known | **Active** | Hardware-accelerated variant |
| sqlite3 | 3.44.2 | D. Richard Hipp | Public Domain | Database | None known | **Active** | Local metadata storage |
| dropbear | 2022.83 | Matt Johnston | MIT | SSH Server | CVE-2024-36287 | **Active** | Restricted to local network only |

**SBOM Metadata:**
- **Format:** CycloneDX 1.5 (full XML available on request)
- **Generation Date:** 2025-01-10
- **Tool:** Syft v0.92.0
- **Verification:** Cryptographic hash (SHA-256) of SBOM: `a3f7e2c1d9b4...` (truncated)

---

## 4. Vulnerability Handling Process (CRA Annex I Part II)

Verklighet Innovations AB has established a documented vulnerability management process compliant with CRA Annex I, Part II:

### Discovery & Triage
1. **Internal scanning:** Automated SAST/DAST tools (Snyk, Trivy) scan firmware builds pre-release
2. **Dependency tracking:** Software composition analysis (SCA) monitors all open-source components against NVD/CVE feeds daily
3. **Triage SLA:** Critical vulnerabilities (CVSS ≥ 9.0) triaged within 24 hours; High (7.0–8.9) within 72 hours

### Assessment & Remediation
- **Impact analysis:** Determine exploitability in DoorView D5 threat model (network isolation, privilege separation)
- **Patch development:** Security patches prioritized; backports to supported firmware versions
- **Testing:** Regression testing on hardware; no feature regression permitted for security patches

### Release & Communication
- **Patch release:** Critical patches released within 30 days of discovery (target: 14 days)
- **Notification:** Customers notified via in-app alerts and email; public advisory published simultaneously
- **Transparency:** CVE identifiers assigned; CVSS scores and remediation guidance provided

### Escalation
- **Third-party vulnerabilities:** Coordinated disclosure with upstream projects (Linux, OpenSSL, FFmpeg) per responsible disclosure timelines
- **Zero-days:** Handled under embargo; law enforcement notified if evidence of active exploitation

---

## 5. Coordinated Vulnerability Disclosure Policy

**Disclosure URL:** https://verklighet.se/security/disclosure  
**Contact:** security@verklighet.se (PGP key: `0x1A2B3C4D5E6F7G8H`)  
**Response SLA:** Initial acknowledgment within 48 hours

### Policy Terms
- **Embargo Period:** 90 days for critical vulnerabilities; 60 days for high-severity; 30 days for medium
- **Safe Harbor:** Researchers conducting authorized security testing are protected from legal liability under Swedish law and EU GDPR
- **Scope:** All DoorView D5 firmware versions in active support (current and previous minor version)
- **Out of Scope:** Vulnerabilities in third-party cloud services, mobile applications (separate SBOM), or end-user misconfiguration
- **Recognition:** Accepted researchers credited in security advisories (unless anonymity requested)

### Recent Disclosures
- **CVE-2024-50264 (libcurl):** Reported by security researcher "Alice Chen" (2024-11-20); patch released firmware 5.2.11 (2024-12-15)
- **CVE-2024-41996 (OpenSSL):** Upstream disclosure; mitigation in progress (see Section 7)

---

## 6. Update Mechanism and Verification of Authenticity

### OTA Update Architecture
**Protocol:** HTTPS (TLS 1.3 minimum) to update server `updates.verklighet.se`  
**Frequency:** Automatic checks daily; user-initiated checks available in settings  
**Rollback:** Previous firmware version retained; automatic rollback on boot failure

### Authenticity Verification
1. **Code Signing:** Firmware images signed with RSA-4096 private key (held in hardware security module, Thales Luna HSM)
2. **Certificate Chain:** Signature verified against Verklighet root CA (X.509 v3, 2048-bit RSA, valid until 2035)
3. **Manifest Verification:** Firmware manifest includes:
   - SHA-256 hash of kernel, rootfs, and bootloader
   - Timestamp (prevents downgrade attacks)
   - Version number (prevents rollback below minimum security version)
4. **Secure Boot:** ARM Cortex-A53 processor enforces verified boot; unsigned kernels rejected at load time

### Update Staging
- **Canary Deployment:** 5% of fleet receives patch first; telemetry monitored for 48 hours
- **Phased Rollout:** Remaining 95% deployed in 10% increments over 7 days
- **Rollback Trigger:** Automatic rollback if crash rate exceeds 0.1% or connectivity loss >5%

---

## 7. Support Period and End-of-Life Policy

### Support Timeline

| Firmware Branch | Release Date | End of Support | Status |
|---|---|---|---|
| 5.x (current) | 2024-06-01 | 2027-06-01 | **Active** – Security & feature updates |
| 4.x | 2023-01-15 | 2025-01-15 | **EOL** – No further updates |
| 3.x and earlier | – | 2023-12-31 | **Unsupported** – No updates available |

### Hardware Support
- **DoorView D5 (current revision):** Supported until 2029 (5-year minimum)
- **DoorView D5 Rev. A (2023 batch):** Supported until 2028
- **DoorView D5 Rev. B (2024 batch):** Supported until 2029

### End-of-Life Obligations
1. **Notification:** Customers notified 6 months before EOL; in-app banner displayed
2. **Data Export:** Users can export video recordings and configuration via companion app
3. **Deactivation:** Device continues to function locally; cloud features disabled 30 days post-EOL
4. **Secure Deletion:** Customers can factory-reset device; data securely wiped (NIST SP 800-88 guidelines)

### Known EOL Components (Flagged)
- **OpenSSL 1.1.1:** EOL 2023-09-11. **Remediation Plan:** Upgrade to OpenSSL 3.2 in firmware 5.3.0 (Q2 2025). Interim: Security patches backported from OpenSSL 1.1.1w branch.
- **FFmpeg 4.4:** EOL 2024-04-02. **Remediation Plan:** Upgrade to FFmpeg 7.0 in firmware 5.3.0. Testing in progress; no feature regression expected.

---

## 8. Risk Assessment Against CRA Annex I Part I Essential Requirements (a)–(m)

### (a) Cybersecurity Properties
**Requirement:** Product designed to prevent unauthorized access and data disclosure.  
**Assessment:** ✅ **COMPLIANT**
- Encryption: AES-256-GCM for video streams; TLS 1.3 for control channels
- Authentication: Device certificate + API token (rotated every 90 days)
- Firmware integrity: RSA-4096 signatures verified before execution

### (b) Vulnerability Handling
**Requirement:** Documented process for identification, triage, and remediation.  
**Assessment:** ✅ **COMPLIANT** (see Section 4)

### (c) Vulnerability Disclosure
**Requirement:** Coordinated disclosure policy published.  
**Assessment:** ✅ **COMPLIANT** (see Section 5)

### (d) Patch Management
**Requirement:** Timely security updates with authenticity verification.  
**Assessment:** ✅ **COMPLIANT** (see Section 6)

### (e) Configuration & Defaults
**Requirement:** Secure defaults; no hardcoded credentials.  
**Assessment:** ✅ **COMPLIANT**
- Default password: None (Wi-Fi setup via QR code + companion app)
- Telemetry: Opt-in; disabled by default
- SSH access: Disabled by default; local network only if enabled

### (f) Logging & Monitoring
**Requirement:** Audit logs for security-relevant events.  
**Assessment:** ✅ **COMPLIANT**
- Firmware updates logged with timestamp, version, result
- Failed authentication attempts logged (rate-limited to prevent DoS)
- Cloud connectivity events logged locally

### (g) Incident Response
**Requirement:** Capability to respond to security incidents.  
**Assessment:** ✅ **COMPLIANT**
- Remote disable capability: Verklighet can remotely disable cloud features if compromised
- Incident notification: Customers notified within 72 hours of confirmed breach
- Forensic support: Device logs available for law enforcement with warrant

### (h) Secure Development
**Requirement:** Secure SDLC practices.  
**Assessment:** ✅ **COMPLIANT**
- Code review: All commits reviewed by ≥2 engineers
- Static analysis: Clang-Analyzer, Coverity scans on every build
- Dependency management: Automated updates for non-critical dependencies; manual review for critical

### (i) Supply Chain Security
**Requirement:** Vendor assessment and component provenance.  
**Assessment:** ✅ **COMPLIANT**
- Manufacturing: Contract manufacturer (Flex Electronics, Singapore) audited annually
- Component sourcing: Authorized distributors only; counterfeit detection via serial numbers
- Build environment: Isolated, air-gapped CI/CD pipeline; signed commits required

### (j) Physical Security
**Requirement:** Resistance to physical tampering.  
**Assessment:** ✅ **COMPLIANT**
- Enclosure: Polycarbonate with anti-tamper screws (void-if-removed stickers)
- Debug ports: UART/JTAG disabled in production firmware
- Secure enclave: Sensitive keys stored in ARM TrustZone (if available)

### (k) Cryptographic Standards
**Requirement:** Use of approved algorithms.  
**Assessment:** ✅ **COMPLIANT**
- Encryption: AES (NIST-approved), ChaCha20-Poly1305 (fallback)
- Hashing: SHA-256, SHA-384
- Key exchange: ECDHE (P-256, P-384)
- Non-compliant: MD5, SHA-1 explicitly disabled

### (l) Data Protection
**Requirement:** Compliance with GDPR, data minimization.  
**Assessment:** ✅ **COMPLIANT**
- Video retention: User-configurable (default 7 days); automatic deletion enforced
- Metadata: Minimal collection; no behavioral profiling
- Third-party sharing: Disabled by default; explicit user consent required

### (m) Accessibility & Documentation
**Requirement:** Clear security guidance for users and operators.  
**Assessment:** ✅ **COMPLIANT**
- User manual: 50-page security section in 12 languages
- Administrator guide: Network segmentation, firewall rules, certificate management
- API documentation: Security best practices for integrators

---

## 9. Conformity Assessment Route (Annex VIII Module Selection)

**Selected Module:** **Module B + Module C** (Internal Production Control + Conformity to Type)

### Justification
- **Risk Category:** Category 2 (Annex III) – moderate risk; not critical infrastructure
- **Complexity:** Firmware-based product with OTA updates; requires ongoing compliance monitoring
- **Module B (Type Examination):** Third-party notified body (TÜV SÜD, Notified Body #0123) conducts initial conformity assessment
- **Module C (Compliance to Type):** Verklighet maintains internal QA system; annual surveillance audits by notified body

### Notified Body Details
- **Name:** TÜV SÜD Product Service GmbH
- **Notified Body Number:** 0123
- **Scope:** Cybersecurity of connected devices (CRA, NIS2)
- **Audit Schedule:** Initial assessment (Q1 2025); annual surveillance (Q1 2026+)

### Assessment Activities
1. **Technical File Review:** SBOM, threat model, security test