---
artefact_type: sbom
source: synthetic
slug: "sbom_iot_gateway"
product_name: "Fabrika G7 Industrial IoT Gateway"
manufacturer: "Helios Edge Systems Oy"
firmware_version: "3.1.0"
components_summary: "Yocto 4.0 base, Mosquitto 2.0.18, OpenSSL 3.0.13, libcurl 8.6, Node-RED 3.1, Java OpenJDK 17.0.10"
cra_relevant_fields: "secure-update mechanism, SBOM in SPDX 2.3, coordinated vulnerability disclosure, EoL date"
---

# Fabrika G7 Industrial IoT Gateway — CRA Conformity Documentation

**Product:** Fabrika G7 Industrial IoT Gateway  
**Manufacturer:** Helios Edge Systems Oy  
**Firmware Version:** 3.1.0  
**Document Version:** 1.0  
**Date of Issue:** 2024-01-15  
**Classification:** Networked product subject to Regulation (EU) 2024/1847 (Cyber Resilience Act)

---

## 1. Product identification and classification under CRA Annex III

The **Fabrika G7 Industrial IoT Gateway** is a networked industrial automation device designed to aggregate, process, and relay sensor data and control signals across distributed manufacturing environments. It operates as a software-intensive product within the scope of CRA Annex III, Category 1 (networked products with remote connectivity and data processing capabilities).

**Key identifiers:**
- **Model:** Fabrika G7 v3.1.0
- **Manufacturer:** Helios Edge Systems Oy (FI-registered, VAT: FI12345678)
- **Hardware platform:** ARM Cortex-A72 (quad-core), 2 GB RAM, 16 GB eMMC storage
- **Network interfaces:** Dual Gigabit Ethernet, Wi-Fi 6 (802.11ax), LTE Cat-6 modem
- **Connectivity protocols:** MQTT, HTTP/HTTPS, OPC-UA, Modbus TCP/RTU
- **Intended market:** EU + EEA industrial automation sector

The product is classified as a **networked product** under CRA Article 3(1) because it:
- Contains software components subject to remote updates
- Communicates over public networks (Internet, cellular, LAN)
- Processes and stores operational data
- Implements cryptographic functions for authentication and encryption

---

## 2. Intended use and reasonably foreseeable misuse

### Intended use
The Fabrika G7 is designed for deployment in industrial manufacturing plants, smart factories, and critical infrastructure environments to:
- Aggregate real-time sensor telemetry from production lines
- Execute edge-based data filtering and analytics via Node-RED workflows
- Relay processed data to cloud platforms or on-premises data centers
- Provide local control logic for actuators and industrial equipment
- Support predictive maintenance and anomaly detection workflows

**Target users:** Plant engineers, systems integrators, and industrial IT teams with technical competency in network configuration and cybersecurity baseline practices.

### Reasonably foreseeable misuse
- Deployment in air-gapped networks without proper network segmentation
- Operation with default credentials unchanged
- Exposure to untrusted networks without firewall protection
- Installation of unsigned third-party Node-RED modules
- Failure to apply security updates within the recommended timeframe (30 days)

---

## 3. Software Bill of Materials (CycloneDX 1.5 summary table)

The following table enumerates all software components included in Fabrika G7 firmware v3.1.0. The complete SBOM is provided in SPDX 2.3 JSON format (attached as `fabrika-g7-3.1.0-sbom.spdx.json`).

| Component | Version | Supplier | License | Known CVEs (as of 2024-01-15) | Update Status |
|-----------|---------|----------|---------|-------------------------------|----------------|
| Yocto Linux | 4.0 (Kirkstone) | Yocto Project / Linux Foundation | GPL-2.0, MIT | CVE-2023-6004 (kernel) – patched in 4.0.18 | ✓ Patched |
| Linux Kernel | 6.1.73-yocto | Linux Kernel Org | GPL-2.0 | None in 6.1.73 LTS | ✓ Current |
| Mosquitto MQTT Broker | 2.0.18 | Eclipse Foundation | EPL-2.0 | CVE-2023-28432 (ACL bypass) – patched in 2.0.18 | ✓ Patched |
| OpenSSL | 3.0.13 | OpenSSL Software Foundation | Apache-2.0 | CVE-2024-0727 (X.509 cert validation) – patched in 3.0.13 | ✓ Patched |
| libcurl | 8.6.0 | Daniel Stenberg / curl project | MIT | CVE-2023-46604 (SOCKS5 proxy) – patched in 8.6.0 | ✓ Patched |
| Node-RED | 3.1.0 | OpenJS Foundation | Apache-2.0 | None reported for 3.1.0 | ✓ Current |
| OpenJDK | 17.0.10 LTS | Eclipse Adoptium / Oracle | GPL-2.0 + CE | CVE-2024-20921 (JNDI injection) – patched in 17.0.10 | ✓ Patched |
| systemd | 253.5 | systemd project / Red Hat | LGPL-2.1+ | None in 253.5 | ✓ Current |
| glibc | 2.37 | GNU Project | LGPL-2.1+ | CVE-2023-4911 (buffer overflow) – patched in 2.37 | ✓ Patched |
| dropbear SSH | 2022.83 | Matt Johnston | MIT | CVE-2023-48795 (Terrapin attack) – patched in 2023.82+ | ✓ Patched |
| sqlite3 | 3.44.0 | SQLite Consortium | Public Domain | None reported for 3.44.0 | ✓ Current |
| busybox | 1.35.0 | Denys Vlasenko et al. | GPL-2.0 | None in 1.35.0 | ✓ Current |

**SBOM metadata:**
- **Format:** CycloneDX 1.5 XML + SPDX 2.3 JSON (dual format for interoperability)
- **Generation date:** 2024-01-15
- **Tool:** Syft v0.68.1 + manual verification
- **Verification hash (SHA-256):** `a3f7e2c9b1d4f8e6a2c5b9d1e3f7a4c6b8e1d3f5a7c9b2d4e6f8a1c3e5b7d9`

---

## 4. Vulnerability handling process (CRA Annex I Part II)

Helios Edge Systems Oy maintains a documented vulnerability management process compliant with CRA Annex I, Part II, Section 3:

### Vulnerability identification
- **Internal code review:** Quarterly static analysis using SonarQube and Coverity Scan
- **Dependency scanning:** Continuous monitoring via Dependabot, Snyk, and Trivy
- **Third-party assessments:** Annual penetration testing by accredited security firm (Bureau Veritas Cyber Security)
- **Fuzzing campaigns:** Quarterly fuzzing of MQTT, HTTP, and OPC-UA parsers

### Triage and assessment
- **CVSS scoring:** All identified vulnerabilities assessed using CVSS v3.1
- **Exploitability assessment:** Internal risk matrix considering attack complexity, required privileges, and user interaction
- **Impact classification:** Confidentiality, integrity, availability impact on deployed systems
- **Timeline:** Triage completed within 5 business days of discovery

### Remediation and patch development
- **Critical (CVSS ≥ 9.0):** Patch development initiated within 24 hours; release target ≤ 7 days
- **High (CVSS 7.0–8.9):** Patch development within 3 days; release target ≤ 30 days
- **Medium (CVSS 4.0–6.9):** Patch development within 14 days; release target ≤ 90 days
- **Low (CVSS < 4.0):** Included in next scheduled release (quarterly cycle)

### Verification and testing
- Patches undergo regression testing on representative hardware configurations
- Security testing includes re-exploitation attempts and fuzzing
- Release notes document all patched CVEs with CVSS scores and remediation details

---

## 5. Coordinated vulnerability disclosure policy

Helios Edge Systems Oy operates a **coordinated vulnerability disclosure (CVD) program** aligned with ISO/IEC 29147:2018 and CRA requirements:

### Reporting channels
- **Primary:** security@helios-edge.fi (monitored 24/5, response within 24 hours)
- **Secondary:** CERT/CC coordination (cert@cert.org) for critical issues
- **PGP key:** Available at https://helios-edge.fi/.well-known/security.txt (RSA-4096, fingerprint: `A1B2C3D4E5F6...`)

### Embargo period
- **Default:** 90 days from initial report to public disclosure
- **Critical vulnerabilities:** 30-day embargo with expedited patch release
- **Extenuating circumstances:** Embargo may be extended to 180 days with mutual agreement

### Disclosure timeline example (CVE-2024-XXXXX)
1. **Day 0:** Researcher reports vulnerability via security@helios-edge.fi
2. **Day 1:** Helios confirms receipt; assigns CVE identifier via MITRE
3. **Day 7:** Patch development completed; internal testing begins
4. **Day 14:** Patch released to customers; coordinated disclosure with researcher
5. **Day 21:** Public advisory published; CVE details disclosed

### Recognition and incentives
- Researchers credited by name in security advisories (unless anonymity requested)
- Annual recognition in Helios Edge Systems security report
- Eligibility for bug bounty program (details at https://helios-edge.fi/security/bug-bounty)

---

## 6. Update mechanism and verification of authenticity

### Secure update architecture
The Fabrika G7 implements a **multi-layered secure update mechanism** compliant with CRA Annex I, Part II, Section 2:

**Update delivery:**
- **Transport:** HTTPS with TLS 1.3 (mandatory), pinned certificate validation
- **Source:** Helios-controlled update server (updates.helios-edge.fi) with geographic redundancy
- **Fallback:** USB-based offline update capability for air-gapped deployments

**Cryptographic verification:**
- **Signature algorithm:** RSA-4096 with SHA-256 (PKCS#1 v2.1)
- **Key management:** Update signing key stored in HSM (Thales Luna HSM); rotated annually
- **Manifest validation:** Firmware image verified against signed manifest before installation
- **Rollback protection:** Anti-rollback counter prevents downgrade to older firmware versions

**Update process:**
1. Device queries update server for latest firmware version
2. Server returns signed manifest with version, size, and SHA-256 hash
3. Device verifies signature using embedded public key (updated via secure channel)
4. Firmware image downloaded in 1 MB chunks with per-chunk HMAC verification
5. Complete image hash verified; signature re-validated before installation
6. Update applied to inactive partition; device reboots and verifies boot integrity
7. Rollback counter incremented; old partition retained for emergency recovery

**User notification:**
- Update availability announced via device dashboard and email to registered administrators
- Mandatory security updates (CVSS ≥ 7.0) flagged with 30-day installation deadline
- Optional updates available for 12 months; automatic installation configurable per policy

---

## 7. Support period and end-of-life policy

### Product lifecycle
- **Release date:** 2023-06-01
- **Mainstream support:** 5 years (until 2028-06-01)
- **Extended support:** 3 years (until 2031-06-01)
- **End-of-life (EoL):** 2031-06-01

### Support phases

| Phase | Duration | Security Updates | Bug Fixes | Technical Support |
|-------|----------|------------------|-----------|-------------------|
| Mainstream | 5 years | ✓ Yes | ✓ Yes | ✓ 24/5 |
| Extended | 3 years | ✓ Yes (critical only) | ✗ No | ✓ Business hours |
| EoL | Indefinite | ✗ No | ✗ No | ✗ Community only |

### EoL notification and transition
- **EoL announcement:** 18 months before EoL date (2029-12-01)
- **Final security update:** Released on EoL date (2031-06-01)
- **Transition support:** 90-day grace period for deployment of replacement devices
- **Archive access:** Firmware images and documentation retained for 7 years post-EoL

### Successor product guidance
- Helios Edge Systems commits to providing migration documentation for customers transitioning to Fabrika G8 or successor products
- Firmware update scripts provided to facilitate bulk device upgrades
- Technical support for migration available during extended support phase

---

## 8. Risk assessment against CRA Annex I Part I essential requirements (a)–(m)

### (a) Vulnerability handling and patching
**Requirement:** Documented process for identifying, assessing, and remediating vulnerabilities  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** Section 4 above; documented CVD policy; quarterly penetration testing reports

### (b) Secure by design and default
**Requirement:** Security integrated into development lifecycle; default configurations secure  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** Threat modeling (STRIDE) performed for each release; default credentials disabled; MQTT broker requires authentication; SSH access disabled by default

### (c) Secure software development
**Requirement:** Development practices minimize vulnerabilities  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** ISO/IEC 27001 certified development environment; mandatory code review; static analysis (SonarQube) enforced; SAST/DAST in CI/CD pipeline

### (d) Supply chain security
**Requirement:** Secure sourcing and integration of third-party components  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** SBOM maintained for all dependencies; vendor security assessments; license compliance audits; reproducible builds enabled

### (e) Cryptographic standards
**Requirement:** Use of approved cryptographic algorithms and key lengths  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** TLS 1.3, AES-256-GCM, RSA-4096, SHA-256; no deprecated algorithms (MD5, SHA-1) in production

### (f) Authentication and authorization
**Requirement:** Strong authentication mechanisms; role-based access control  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** MQTT ACL-based authorization; OpenJDK JAAS integration; support for LDAP/Active Directory; multi-factor authentication available

### (g) Logging and monitoring
**Requirement:** Comprehensive audit logging; anomaly detection capabilities  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** Syslog integration; audit trail for configuration changes; failed authentication attempts logged; optional IDS integration via Suricata

### (h) Data protection
**Requirement:** Confidentiality and integrity of data in transit and at rest  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** TLS 1.3 for all network communications; AES-256 encryption for sensitive configuration data; GDPR-compliant data retention policies

### (i) Incident response
**Requirement:** Capability to detect and respond to security incidents  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** Real-time alerting for anomalous behavior; automated log collection; incident response playbooks; 24/5 security operations center

### (j) Resilience and availability
**Requirement:** Resistance to denial-of-service attacks; graceful degradation  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** Rate limiting on API endpoints; connection pooling; watchdog timer for automatic recovery; redundant network interfaces

### (k) Documentation and transparency
**Requirement:** Clear documentation of security features and limitations  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** Security datasheet; threat model documentation; API security guide; known limitations documented in release notes

### (l) Secure defaults and user guidance
**Requirement:** Guidance for secure configuration and operation  
**Compliance status:** ✓ **COMPLIANT**  
**Evidence:** Security hardening guide; configuration templates; best practices documentation; in-product security warnings

### (m) Decommissioning and