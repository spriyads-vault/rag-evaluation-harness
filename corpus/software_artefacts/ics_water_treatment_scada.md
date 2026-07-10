---
artefact_type: ics
source: synthetic
slug: "ics_water_treatment_scada"
asset: "SCADA system controlling a 250,000-population municipal water treatment plant"
vendor_stack: "Schneider Electric EcoStruxure on Windows Server 2019 hosts"
network_segmentation: "Purdue Level 2 segregated from corporate IT by industrial DMZ with diodes"
compliance_drivers: "NIS2 essential entity (water), national CER transposition, ISA/IEC 62443-3-3 SL2"
---

# ICS Security Description — SCADA system controlling a 250,000-population municipal water treatment plant

---

## 1. System overview and control hierarchy (Purdue model placement)

The SCADA system operates as the primary supervisory and data acquisition layer (Purdue Level 2) for the municipal water treatment plant serving 250,000 residents. The system monitors and controls:

- Raw water intake and pre-treatment (pH, turbidity, flow)
- Coagulation and flocculation processes
- Sedimentation and filtration stages
- Chlorination and residual disinfection
- Treated water storage and distribution pressure management
- Waste stream handling and sludge dewatering

The control hierarchy comprises:

- **Level 4 (Enterprise):** Corporate IT network (segregated, non-critical)
- **Level 3 (Supervisory/SCADA):** Schneider Electric EcoStruxure HMI/SCADA servers on Windows Server 2019, running FactoryTalk View SE and Wonderware InTouch instances
- **Level 2 (Area Control):** Programmable Logic Controllers (PLCs) and Remote Terminal Units (RTUs) executing real-time process logic
- **Level 1 (Field Devices):** Sensors, actuators, and variable frequency drives (VFDs) communicating via Modbus TCP and Profibus DP
- **Level 0 (Physical Process):** Water treatment equipment and infrastructure

The system is classified as an **essential service** under NIS2 Directive (EU) 2022/2555, Article 2(1), as a water supply operator serving >30,000 residents.

---

## 2. Asset inventory summary

| Asset Category | Count | Model/Version | Notes |
|---|---|---|---|
| SCADA Servers | 2 | Schneider EcoStruxure on Windows Server 2019 | Primary + hot standby; N+1 redundancy |
| HMI Workstations | 4 | Dell OptiPlex 7090 (Windows 10 Enterprise) | Operator consoles; segregated VLAN |
| PLCs | 12 | Schneider M241 and M251 | Distributed across treatment stages |
| RTUs | 8 | Schneider Modicon M340 | Remote intake and distribution points |
| VFDs | 18 | ABB ACS580 series | Pump and blower motor control |
| Sensors | 120+ | Analog/digital (pH, flow, pressure, level) | Distributed field instrumentation |
| Network Switches | 6 | Cisco IE4000 (industrial-grade) | Managed, redundant ring topology |
| Firewalls | 2 | Palo Alto Networks PA-3220 | Industrial DMZ boundary; active-passive HA |
| Unidirectional Security Gateway | 1 | Waterfall Security Solutions Secure Crossing | Data diode; Level 2 ↔ Level 3 boundary |

**Total critical assets:** 49 networked devices; 120+ field instruments

---

## 3. Network architecture and segmentation

### Purdue Level 2 (SCADA) Network

The SCADA network operates on a dedicated VLAN (VLAN 100, 10.50.0.0/24) with the following characteristics:

- **Topology:** Redundant ring of Cisco IE4000 switches with Rapid Spanning Tree Protocol (RSTP) for sub-50ms convergence
- **Protocols:** Modbus TCP, Profibus DP (via gateways), OPC UA (encrypted, certificate-based)
- **Broadcast domain:** Isolated; no routing to corporate IT
- **Default gateway:** Industrial DMZ firewall (Palo Alto PA-3220 primary, PA-3220 secondary in HA pair)

### Industrial DMZ (Level 2.5)

A demilitarised zone segregates the SCADA network from corporate IT:

- **Firewall rules:** Stateful inspection; default-deny ingress/egress
- **Allowed flows:**
  - SCADA → Syslog server (UDP 514)
  - SCADA → NTP server (UDP 123)
  - SCADA → Historian database (TCP 1433, SQL Server)
  - Corporate IT → SCADA: Explicitly denied except for approved vendor remote support (see §9)
- **Unidirectional data diode:** Waterfall Secure Crossing appliance enforces one-way data flow from SCADA to historian/SIEM (Level 2 → Level 3 only); prevents any reverse-path exploitation
- **Monitoring:** All DMZ traffic logged to syslog; anomalies trigger alerts within 5 minutes

### Corporate IT Network (Level 4)

Physically and logically isolated; no direct connections to SCADA. Email, file sharing, and administrative workstations operate independently.

---

## 4. Access control: identity, authentication, authorisation

### Authentication

- **SCADA servers & HMI:** Local Windows accounts (no domain join to corporate AD to prevent lateral movement)
  - Operator accounts: 8 named users with role-based access
  - Service accounts: 3 (historian, OPC server, backup agent) with strong, rotated credentials
  - Emergency access: 2 break-glass accounts (Ops Manager, Site Engineer) with dual-control unlock procedure
- **PLCs/RTUs:** No user authentication (real-time constraints); access via network ACLs only
- **Remote access:** Multi-factor authentication (MFA) via Cisco Duo; VPN tunnel to industrial DMZ only (see §9)

### Authorisation (Role-Based Access Control)

| Role | Permissions | MFA Required |
|---|---|---|
| Operator | View HMI, acknowledge alarms, manual override (limited) | Yes |
| Supervisor | Operator + setpoint adjustment, recipe changes | Yes |
| Engineer | All + PLC reprogramming, network config | Yes + code review |
| Vendor (Schneider) | Remote diagnostics (time-limited, logged) | Yes + approval ticket |

### Credential Management

- Passwords: 16+ characters, complexity enforced; rotated quarterly
- Service accounts: Managed via CyberArk Vault; no hardcoded credentials in scripts
- SSH keys (for historian access): ED25519, stored in hardware security module (HSM)
- Privileged access: Recorded via Delinea (formerly Thycotic) session recording; 90-day retention

---

## 5. Patch management process and emergency patching

### Standard patch cycle

- **Windows Server 2019:** Monthly Patch Tuesday (2nd Tuesday); tested in isolated lab environment (2-week lead time)
- **Schneider EcoStruxure:** Quarterly updates; vendor release notes reviewed for security impact
- **Firmware (PLCs, RTUs, VFDs):** Annual review; applied only if critical vulnerability disclosed
- **Testing:** Functional regression testing on replica hardware; 48-hour observation period before production deployment

### Emergency patching (zero-day / critical vulnerability)

1. **Triage (within 2 hours):** CISO + Site Engineer assess CVSS score and exploitability
2. **Isolation (if necessary):** Affected device moved to manual control; operators notified
3. **Patch development:** Vendor contacted; if no patch available, compensating controls applied (e.g., firewall rule tightening)
4. **Deployment:** Out-of-cycle patching approved by Ops Manager; applied during low-demand window (typically 22:00–06:00)
5. **Validation:** System health checks; historian data continuity verified

**Recent example:** Windows Server 2019 CVE-2021-44228 (Log4Shell) — patched within 72 hours via emergency change control.

---

## 6. Logging, monitoring, and SIEM integration

### Logging infrastructure

- **SCADA servers:** Windows Event Log (Security, System, Application channels); forwarded to syslog via WinCollect agent
- **PLCs/RTUs:** Modbus/TCP transaction logging via industrial switch mirror port
- **Network devices:** Firewall, switches, data diode all configured for syslog export
- **Historian:** SQL Server audit logs; 2-year retention
- **Retention:** 90 days hot storage (syslog server); 1 year cold archive (encrypted USB drives, off-site)

### SIEM integration

- **Platform:** Splunk Enterprise (on-premises, not cloud-connected per NIS2 Article 21 data residency expectations)
- **Data sources:** Syslog, Windows Event Log, Modbus transaction logs, firewall logs
- **Key searches:**
  - Failed authentication attempts (alert if >5 in 10 minutes)
  - Privilege escalation (any account added to local Administrators group)
  - Unusual outbound connections from SCADA network
  - PLC firmware changes or configuration uploads
  - Data diode anomalies (reverse-path attempts)
- **Alerting:** Real-time; escalates to on-call engineer if severity ≥ High
- **Dashboards:** Real-time operational status; weekly security posture review

### Monitoring (operational)

- **SCADA HMI:** Continuous display of process parameters, alarm status, and network health
- **Nagios:** Monitors SCADA server availability, disk space, CPU; alerts if thresholds exceeded
- **Network TAP:** Passive traffic capture for forensic analysis (retained 7 days)

---

## 7. Backup, recovery, and resilience

### Backup strategy

- **SCADA databases (historian, configuration):** Daily full backup + hourly incremental; 3-2-1 rule (3 copies, 2 media types, 1 off-site)
  - Primary: Network-attached storage (NAS) on industrial DMZ
  - Secondary: USB external drive (encrypted, stored in locked cabinet)
  - Tertiary: Off-site cloud backup (Schneider-approved secure facility, EU data center)
- **PLC programs:** Version-controlled in Git repository (air-gapped, manual sync); backed up weekly
- **HMI configurations:** Exported monthly; stored alongside historian backups

### Recovery time objectives (RTO) and recovery point objectives (RPO)

| Component | RTO | RPO | Method |
|---|---|---|---|
| SCADA server (primary) | 4 hours | 1 hour | Restore from NAS backup to standby server |
| Historian database | 2 hours | 15 minutes | Transaction log replay from backup |
| PLC program | 30 minutes | 1 week | Reload from version control repository |
| Full system | 24 hours | 4 hours | Disaster recovery site activation (manual) |

### Resilience measures

- **N+1 redundancy:** Primary + standby SCADA servers; automatic failover via heartbeat monitoring
- **Manual override:** All critical control loops have manual intervention capability (e.g., manual valve operation, local PLC mode switches)
- **Graceful degradation:** Loss of historian does not affect real-time control; operators can continue with local HMI
- **Network redundancy:** Dual firewalls in active-passive HA; ring topology for switch interconnects

---

## 8. Incident response plan and NIS2 reporting workflow

### Incident response structure

- **Incident Response Team (IRT):** CISO (chair), Site Engineer, Ops Manager, IT Manager, Legal/Compliance Officer
- **Activation:** Any security event with potential impact on water supply triggers IRT convening (within 30 minutes)
- **Playbooks:** Documented for ransomware, data breach, unauthorized access, supply-chain compromise

### NIS2 reporting timeline (Article 23)

**NIS2 Directive (EU) 2022/2555 mandates:**

1. **Early warning (24 hours):** Competent authority (national CER) notified of any incident with potential impact on essential service continuity
   - **Our process:** CISO contacts national water regulator (e.g., UK Environment Agency, German BfG) by phone + email within 24 hours of discovery
   - **Content:** Incident classification, affected systems, immediate impact assessment, initial response actions

2. **Incident notification (72 hours):** Detailed report submitted to competent authority
   - **Content:** Timeline, root cause (if known), scope of compromise, data affected, remediation steps, external notifications (if any)
   - **Our submission:** Formal letter + incident report template; signed by CISO and Legal Officer

3. **Final report (1 month):** Comprehensive post-incident review
   - **Content:** Full forensic analysis, lessons learned, corrective actions, timeline of all communications
   - **Our submission:** Detailed report + evidence package (logs, forensic images) to competent authority

### Reporting to customers/public

- **Trigger:** Any incident affecting water quality, supply continuity, or personal data of >100 residents
- **Timeline:** Public notification within 72 hours (or as directed by competent authority)
- **Channel:** Press release, website notice, SMS alerts to registered users
- **Content:** Factual description, impact, remediation status, contact information for inquiries

### Incident log

All incidents logged in Splunk with:
- Incident ID, date/time, reporter, initial classification
- Timeline of events, actions taken, outcome
- Root cause analysis (within 30 days)
- Corrective actions and follow-up verification

---

## 9. Supplier security (vendor access, supply-chain)

### Vendor remote access policy

**Approved vendors:**
- Schneider Electric (EcoStruxure support)
- Cisco (network device support)
- Palo Alto Networks (firewall management)
- Waterfall Security (data diode support)

**Access procedure:**
1. Support request logged in ticketing system (Jira Service Management)
2. Site Engineer approves; specifies scope and duration (max. 4 hours)
3. VPN access provisioned via Cisco AnyConnect; MFA required (Duo)
4. Session recorded via Delinea; vendor cannot access systems outside approved scope
5. Access revoked automatically after session end
6. Post-session review: Site Engineer confirms no unauthorized actions

### Supply-chain risk management

- **Hardware procurement:** Vendors must provide:
  - Bill of materials (BoM) with component origins
  - Firmware/software provenance documentation
  - Commitment to security updates for ≥10 years
- **Software licensing:** Legitimate licenses verified; no open-source components without compliance review
- **Firmware updates:** Only from official vendor channels; cryptographic signatures verified before installation
- **Third-party assessments:** Annual security audit of primary vendors (Schneider Electric, Cisco) required

### Cybersecurity requirements in contracts

All vendor contracts include:
- Security incident notification clause (24-hour disclosure)
- Right to audit security controls (annual, with 30 days' notice)
- Liability for security breaches (minimum €500k insurance)
- Data protection addendum (GDPR compliance, EU data residency)
- Vulnerability disclosure SLA (critical patches within 30 days)

---

## 10. ISA/IEC 62443 maturity claim

The system is designed and operated to achieve **ISA/IEC 62443-3-3 Security Level 2 (SL2)** across the SCADA network (Purdue Level 2).

### SL2 requirements addressed

| Requirement | Implementation |
|---|---|
| **Zone/Conduit model** | SCADA network isolated in dedicated VLAN; industrial DMZ enforces boundary; data diode prevents reverse traffic |
| **Defense in depth** | Firewall + network segmentation + host-based controls (Windows Defender); no single point of failure |
| **Access control** | Role-based; MFA for remote access; local accounts (no domain join) |
| **Secure communication** | OPC UA with TLS 1.2; Modbus TCP over isolated network (no encryption required per ISA 62443-5-3 for Level 2) |
| **Audit & accountability** | Comprehensive logging; SIEM integration; session recording for privileged access |
| **Secure development** | PLC programs version-controlled; change management process; testing before deployment |
| **Resilience** | N+1 redundancy; manual override capability; backup & recovery procedures |

### Gaps and roadmap to SL3

**Current limitations (SL2 baseline):**
- Modbus TCP unencrypted (acceptable for Level 2 in isolated network)
- No hardware security modules (HSMs) for cryptographic key storage (except historian access)
- Limited anomaly detection (rule-based SIEM, not ML-based)

**Planned enhancements (SL3 target, 2025–2026):**
- Migrate to OPC UA with mutual TLS for all PLC communication
- Deploy HSM for SCADA server key storage
- Implement behavioral analytics (Splunk ML Toolkit) for anomaly detection
- Add intrusion detection system (IDS) for Modbus/Profibus traffic
- Conduct formal ISA 62443 assessment by accredited auditor

---

## 11. Vulnerability disclosure and