---
artefact_type: ics
source: synthetic
slug: "ics_manufacturing_plc_hmi"
asset: "automotive tier-1 supplier paint-shop line with 38 Siemens S7-1500 PLCs"
vendor_stack: "Siemens TIA Portal, WinCC HMI, Profinet IRT"
network_segmentation: "DMZ-isolated; remote vendor access via Cisco AnyConnect with session recording"
compliance_drivers: "TISAX (AL3), customer cybersecurity questionnaires, CRA for embedded software in shipped products"
---

# ICS Security Description — Automotive Tier-1 Supplier Paint-Shop Line with 38 Siemens S7-1500 PLCs

## 1. System Overview and Control Hierarchy (Purdue Model Placement)

The paint-shop production line is a safety-critical, continuous-process manufacturing system operated by [Operator Name], an essential-services provider under the scope of the **NIS2 Directive (EU 2022/2555)** and subject to **TISAX AL3** certification requirements.

### Purdue Model Mapping

- **Level 4 (Enterprise):** ERP systems, MES (Manufacturing Execution System), customer order management; located in corporate DMZ with restricted access.
- **Level 3 (Supervisory/SCADA):** WinCC HMI servers (2× redundant instances), engineering workstations running TIA Portal, historian database; segregated on dedicated VLAN with controlled ingress/egress.
- **Level 2 (Control):** 38× Siemens S7-1500 PLCs distributed across 8 paint-booth stations (4–5 PLCs per station), managing spray application, cure ovens, conveyor sequencing, and quality sensors. All PLCs communicate via **Profinet IRT** (Isochronous Real-Time) deterministic network.
- **Level 1 (Field Devices):** Pressure transducers, temperature sensors, proximity switches, solenoid valves, servo drives, vision systems; connected via Profinet to local I/O modules.
- **Level 0 (Process):** Paint application, thermal processing, surface finish.

The system is designed for **SIL 2** functional safety compliance (EN 61508, ISO 13849-1) with hardwired emergency stops and independent safety relays for critical shutdown sequences.

---

## 2. Asset Inventory Summary

| Category | Count | Model/Version | Notes |
|----------|-------|---------------|-------|
| **PLCs** | 38 | Siemens S7-1500 (FW 2.9.x) | Distributed across 8 stations; firmware locked via TIA Portal |
| **HMI Servers** | 2 | WinCC Unified (v16 SP1) | Active-passive redundancy; TLS 1.2 encrypted comms |
| **Engineering Workstations** | 4 | Windows 10 Enterprise (21H2) | TIA Portal v17 SP1; air-gapped during production |
| **Network Switches** | 12 | Siemens Scalance XC206 | Profinet-capable; managed L3 switching |
| **Remote Access Gateway** | 1 | Cisco ASA 5525-X + AnyConnect | Session recording enabled; MFA enforced |
| **Historian/Logging** | 1 | InfluxDB + Grafana (on-premise) | 90-day retention; syslog aggregation |
| **UPS/Power Conditioning** | 3 | Eaton 9PX (15 kVA each) | Redundant feeds to critical control tier |
| **Firewalls** | 2 | Palo Alto Networks PA-5220 (HA pair) | IPS/DPI enabled; Profinet protocol signatures loaded |

**Total Managed Assets:** 63 devices; **Unmanaged Devices:** 0 (all inventory tracked in CMDB).

---

## 3. Network Architecture and Segmentation

### Segmentation Strategy (ISA/IEC 62443 Zones & Conduits)

The paint-shop line implements **three security zones** aligned with ISA/IEC 62443-3-3:

#### **Zone A: Enterprise DMZ**
- **Devices:** ERP, MES, corporate file servers.
- **Access:** Internet-facing; protected by Palo Alto PA-5220 (primary firewall).
- **Conduit A→B:** Stateful firewall rules; only authenticated MES queries to Level 3 historian allowed; port 443 (HTTPS) and 5432 (PostgreSQL) whitelisted.

#### **Zone B: Supervisory/Control (VLAN 100)**
- **Devices:** WinCC HMI, TIA Portal engineering workstations, Profinet managed switches, historian.
- **Access:** Restricted to authorized personnel (LDAP-authenticated via Active Directory).
- **Conduit B→C:** Profinet IRT over dedicated VLAN (VLAN 101); no IP routing; deterministic cycle time 1 ms.
- **Isolation:** 802.1X port-based access control on all switch ports in Zone B.

#### **Zone C: Field/PLC Level (VLAN 101 — Profinet IRT)**
- **Devices:** 38× S7-1500 PLCs, distributed I/O modules, field sensors/actuators.
- **Access:** No direct IP connectivity; Profinet communication only.
- **Broadcast Filtering:** IGMP snooping enabled; multicast traffic limited to Profinet device discovery (UDP 34962).

### Remote Vendor Access (Conduit X: External)

- **Entry Point:** Cisco ASA 5525-X with AnyConnect SSL VPN.
- **Authentication:** Multi-factor authentication (Duo Security) + certificate-based client auth.
- **Scope:** Siemens Field Service and Cisco TAC only; limited to jump-host in Zone B.
- **Session Recording:** All RDP/SSH sessions logged to syslog; 90-day retention.
- **Approval Workflow:** Change advisory board (CAB) approval required; ticket-based access with time-bound credentials (max. 4-hour session).

### Network Diagram (Logical)

```
[Internet] 
    ↓ (PA-5220 Primary FW)
[Zone A: DMZ — ERP/MES]
    ↓ (Conduit A→B: HTTPS/PostgreSQL)
[Zone B: Supervisory — WinCC, TIA, Historian] (VLAN 100)
    ↓ (Conduit B→C: Profinet IRT)
[Zone C: Field — 38× S7-1500 PLCs] (VLAN 101)
    ↓
[Level 1: Sensors/Actuators]

[Remote Vendor] → (AnyConnect VPN) → [Cisco ASA] → [Jump-host in Zone B]
```

---

## 4. Access Control: Identity, Authentication, Authorisation

### Identity & Authentication

- **Directory Service:** Active Directory (on-premise); integrated with Siemens TIA Portal and WinCC via LDAP.
- **User Roles:** 
  - **Operators** (10 users): HMI read-only access; no PLC programming.
  - **Technicians** (5 users): HMI + limited diagnostics; no code changes.
  - **Engineers** (4 users): Full TIA Portal access; code review required before deployment.
  - **Vendor/Siemens** (2 accounts): Remote access via AnyConnect; restricted to diagnostics only.
  
- **MFA:** Enforced for all remote access (AnyConnect) and engineering workstations; local HMI access uses single-factor (badge + PIN) due to operational continuity constraints.
- **Password Policy:** 12-character minimum; complexity rules (upper, lower, digit, special); 90-day rotation for privileged accounts.

### Authorization & Access Control Lists (ACLs)

- **PLC Code Modification:** Requires dual-control (two engineers) and CAB approval; changes logged with timestamp and user ID.
- **HMI Configuration:** Restricted to senior engineers; read-only for operators.
- **Firewall Rules:** Principle of least privilege; default-deny ingress; explicit allow-lists for Profinet (UDP 34962–34964) and vendor access.
- **File System Permissions:** TIA Portal project files stored on shared drive with role-based access; audit trail enabled.

---

## 5. Patch Management Process and Emergency Patching

### Scheduled Patching (Quarterly Cycle)

1. **Vulnerability Assessment:** Monthly scanning of all devices (Nessus Professional); CVSS ≥ 7.0 flagged for expedited review.
2. **Test Environment:** Mirrored paint-shop configuration in lab; patches applied and validated for 2 weeks before production deployment.
3. **Deployment Window:** Second Saturday of each quarter (02:00–06:00 UTC); production halted; rollback plan pre-staged.
4. **Firmware Updates:**
   - **S7-1500 PLCs:** Siemens security advisories monitored via CERT-Siemens; firmware updates tested in lab; deployment via TIA Portal over Profinet (no internet exposure).
   - **WinCC:** Windows Server patching via WSUS; WinCC application updates via Siemens Update Manager.
   - **Network Devices:** Palo Alto, Cisco, Siemens Scalance updates coordinated with Siemens TAC.

### Emergency Patching (Zero-Day / Critical Vulnerability)

- **Trigger:** CVSS ≥ 9.0 or active exploitation detected.
- **Response Time:** 24-hour assessment; 72-hour remediation if feasible.
- **Procedure:** 
  - Isolate affected device(s) from network if safe to do so.
  - Apply patch in test environment; validate functionality.
  - Deploy to production with CAB emergency approval.
  - Document in incident log (see Section 8).

---

## 6. Logging, Monitoring, and SIEM Integration

### Logging Infrastructure

- **Centralized Syslog Server:** InfluxDB + Grafana (on-premise, Zone B).
- **Log Sources:**
  - **PLC Diagnostics:** S7-1500 system logs (startup, errors, mode changes) exported via Profinet to WinCC historian.
  - **HMI Events:** WinCC audit log (user logins, configuration changes, alarms); syslog forwarding enabled.
  - **Firewall:** Palo Alto PA-5220 sends all traffic logs, threat logs, and system events to syslog.
  - **Network:** Siemens Scalance switches send SNMP traps and syslog for port state changes, VLAN violations.
  - **VPN:** Cisco ASA logs all AnyConnect sessions (source IP, user, duration, data transferred).
  - **Windows:** Domain controller and engineering workstations send security event logs (logon, privilege escalation, file access).

### Monitoring & Alerting

- **Real-Time Dashboards:** Grafana displays PLC cycle time, error rates, network latency; thresholds set for anomaly detection.
- **Alert Rules:**
  - Unauthorized PLC code download attempt → immediate alert to engineering lead.
  - Firewall rule violation (e.g., unexpected Profinet traffic outside VLAN 101) → escalation to SOC.
  - Failed login attempts (>5 in 10 min) → account lockout + alert.
  - Historian database unavailable → alert (impacts audit trail).
  
- **Retention:** 90 days hot storage; 1 year cold archive (tape).

### SIEM Integration (Future Roadmap)

- **Current State:** Syslog aggregation via InfluxDB; manual correlation.
- **Planned (Q3 2024):** Splunk Enterprise deployment for advanced correlation, threat hunting, and compliance reporting.

---

## 7. Backup, Recovery, and Resilience

### Backup Strategy

| Asset | Frequency | Method | Retention | Recovery RTO |
|-------|-----------|--------|-----------|--------------|
| **TIA Portal Projects** | Daily | Incremental to NAS (RAID-6) | 30 days | 2 hours |
| **WinCC Configuration** | Daily | Database backup + file system snapshot | 30 days | 4 hours |
| **PLC Firmware** | Per deployment | Versioned in Git (encrypted); offline copy on USB | Indefinite | 30 min |
| **Historian Data** | Continuous | InfluxDB replication to secondary node | 90 days | 15 min |
| **Firewall Config** | Weekly | Encrypted backup to secure vault | 1 year | 1 hour |

### Disaster Recovery Plan

- **RTO (Recovery Time Objective):** 4 hours for full paint-shop operation.
- **RPO (Recovery Point Objective):** 1 hour (acceptable data loss).
- **Failover Scenario:** 
  - WinCC active-passive redundancy: automatic failover if primary HMI server fails.
  - PLC firmware: rollback to previous version via TIA Portal if new firmware causes malfunction.
  - Network: dual Palo Alto firewalls in HA mode; automatic failover on health-check failure.
- **Annual DR Drill:** Simulated failure of primary HMI server; recovery validated; lessons learned documented.

---

## 8. Incident Response Plan and NIS2 Reporting Workflow

### Incident Classification

| Severity | CVSS | Example | Response Time |
|----------|------|---------|----------------|
| **Critical** | 9.0–10.0 | Ransomware on HMI; PLC code injection | 1 hour |
| **High** | 7.0–8.9 | Unauthorized PLC access; data exfiltration | 4 hours |
| **Medium** | 4.0–6.9 | Misconfiguration; failed authentication | 24 hours |
| **Low** | 0.1–3.9 | Informational log entry; policy deviation | 1 week |

### Incident Response Workflow

1. **Detection & Triage (0–30 min):**
   - SOC/operator identifies anomaly via monitoring dashboard or alert.
   - Incident ticket created in ServiceNow; severity assigned.
   - Incident response team (IRT) notified.

2. **Containment (30 min–2 hours):**
   - Isolate affected device(s) if safe (e.g., disconnect from network; do not power down if it affects safety).
   - Preserve logs and memory dumps for forensics.
   - Notify plant manager and cybersecurity lead.

3. **Investigation (2–24 hours):**
   - Forensic analysis: timeline reconstruction, root cause analysis.
   - Determine scope (affected systems, data exposure).
   - Assess business impact (production downtime, safety risk).

4. **Remediation (24–72 hours):**
   - Apply fix (patch, configuration change, code review).
   - Validate in test environment.
   - Deploy to production with CAB approval.
   - Verify incident resolution.

### NIS2 Reporting Obligations (Articles 23–24)

**Operator Status:** Tier-1 automotive supplier classified as **essential-service provider** under NIS2 Annex I (manufacturing).

#### **24-Hour Early Warning (Article 23(3))**
- **Trigger:** Significant incident affecting confidentiality, integrity, or availability of critical functions.
- **Recipient:** Competent authority (e.g., German BSI for TISAX-certified operators).
- **Content:** Incident description, preliminary impact assessment, estimated timeline for full notification.
- **Process:** Incident response lead submits report via secure portal within 24 hours of discovery.

#### **72-Hour Detailed Notification (Article 23(1))**
- **Trigger:** Confirmed incident with material impact (e.g., >1 hour production downtime; customer notification required).
- **Content:**
  - Incident timeline and root cause.
  - Affected systems and data (if any).
  - Remediation actions taken.
  - Preventive measures to avoid recurrence.
  - Contact information for follow-up.
- **Process:** Cybersecurity lead submits detailed report to competent authority within 72 hours.

#### **1-Month Final Report (Article 23(2))**
- **Trigger:** Completion of incident investigation and remediation.
- **Content:**
  - Final root cause analysis.
  - Lessons learned and systemic improvements.
  - Confirmation of remediation effectiveness.
- **Process:** Submitted 30 days after initial notification.

### Incident Response Team (IRT)

- **Cybersecurity Lead** (Chair): Overall coordination, regulatory reporting.
- **Plant Manager:** Business continuity, customer communication.
- **Engineering Lead:** Technical remediation, PLC code review.
- **Siemens TAC Representative** (on-call): Vendor support for firmware/software issues.
- **Legal/Compliance:** Regulatory obligations, data protection.

---

## 9. Supplier Security (Vendor Access, Supply-Chain)

### Vendor Risk Assessment

All suppliers of software, firmware, or hardware components undergo **TISAX AL3 questionnaire** assessment:

- **Siemens (TIA Portal, WinCC, S7