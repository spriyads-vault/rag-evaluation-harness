---
artefact_type: ics
source: synthetic
slug: "ics_oil_pipeline_dcs"
asset: "DCS managing a 1,200km cross-border oil pipeline with 14 pump stations"
vendor_stack: "Honeywell Experion PKS on Honeywell-managed hardened Windows hosts"
network_segmentation: "Purdue Level 3.5 with strict unidirectional data flows to corporate; Level 2 separated per pump station"
compliance_drivers: "NIS2 essential entity (oil), national CER transposition, ISA/IEC 62443-3-3 SL3"
---

# ICS Security Description — DCS managing a 1,200km cross-border oil pipeline with 14 pump stations

## 1. System overview and control hierarchy (Purdue model placement)

The Distributed Control System (DCS) manages real-time supervision, setpoint control, and safety interlocks across a 1,200 km cross-border oil transmission pipeline serving critical energy infrastructure. The system comprises:

- **Purdue Level 4 (Enterprise):** Corporate IT network hosting ERP, asset management, and business analytics; isolated via unidirectional data diodes.
- **Purdue Level 3.5 (Demilitarised Control):** Honeywell Experion PKS historian, reporting servers, and engineering workstations in a hardened enclave; no direct outbound internet connectivity.
- **Purdue Level 3 (Supervisory):** Central control room with operator consoles, alarm management, and remote terminal unit (RTU) aggregation; physically segregated from Level 4.
- **Purdue Level 2 (Area Control):** Fourteen geographically distributed pump stations, each with dedicated Experion PKS controllers managing local flow, pressure, temperature, and vibration; networked via private MPLS circuits with encryption.
- **Purdue Level 1 (Field Devices):** Pressure transmitters, flow meters, motor starters, solenoid valves, and emergency shutdown (ESD) systems; hardwired safety loops independent of DCS.
- **Purdue Level 0 (Physical Process):** Pipeline segments, pumps, compressors, and isolation valves.

This architecture aligns with **NIS2 Article 6(1)** requirements for essential entity operators to implement technical and organisational measures appropriate to risk, and reflects **ISA/IEC 62443-3-3 SL3** expectations for defence-in-depth across control layers.

## 2. Asset inventory summary

| Asset Category | Count | Model / Vendor | Function | Criticality |
|---|---|---|---|---|
| DCS Controllers | 15 | Honeywell Experion PKS (L3 + 14×L2) | Supervisory control, data aggregation | Critical |
| Engineering Workstations | 4 | Hardened Windows 10 (Honeywell-managed) | Configuration, tuning, diagnostics | High |
| Operator Consoles | 3 | Experion PKS HMI (Level 3) | Real-time monitoring, manual override | Critical |
| RTU / I/O Modules | 56 | Honeywell TPS, SFC modules | Field signal conditioning | High |
| Safety Instrumented Systems (SIS) | 14 | Honeywell Safety Manager (per station) | ESD, overpressure shutdown | Critical |
| Network Switches | 28 | Managed Ethernet (L2/L3, hardened firmware) | Segmentation, VLAN enforcement | High |
| Firewalls / Gateways | 6 | Industrial-grade stateful inspection | Perimeter, inter-zone filtering | Critical |
| Historian / Logging Appliance | 2 | Honeywell Experion PKS Historian (primary + HA) | Trend data, audit trail | High |
| Uninterruptible Power Supplies | 16 | 15 min hold-up (L3 + per-station) | Graceful shutdown capability | High |

**Total managed assets:** ~150 (including field instruments, cabling infrastructure, and redundant systems).

## 3. Network architecture and segmentation

### Zoning and conduits (ISA/IEC 62443-3-3 terminology)

**Zone 1 (Central Control):** Purdue L3 enclave in hardened data centre; 24/7 staffed control room.
- Operator consoles (3×), engineering workstations (2×), Experion PKS master controller.
- Intra-zone communication: Hardened Ethernet, VLAN 100, AES-encrypted Honeywell proprietary protocol.
- Egress: Unidirectional data diode to corporate (SIEM, asset database) — read-only from L4 perspective.

**Zone 2 (Pump Stations 1–14):** Fourteen geographically distributed Level 2 control subnets.
- Each station: Local Experion PKS controller, SIS, RTU, HMI touchpanel, local historian cache.
- Inter-station communication: Private MPLS circuits (carrier-managed, encrypted tunnels) with IPsec overlay (AES-256-GCM).
- Intra-station: Hardwired safety loops (SIS) run independently; DCS communication is advisory only.

**Conduit A (L3 ↔ L2):** Encrypted MPLS + IPsec; firewall rules enforce:
- Inbound: RTU data (read-only), alarm messages, historian sync.
- Outbound: Setpoint commands (authenticated, rate-limited), configuration updates (signed).
- Blocked: Telnet, HTTP, SSH (replaced by secure alternatives).

**Conduit B (L3 ↔ L4):** Unidirectional fibre-optic data diode.
- Permitted: Historian snapshots (1×/hour), aggregated KPIs, alarm summaries.
- Blocked: All inbound traffic from corporate; no remote access from IT network.

**Conduit C (Engineering Access):** Segregated VLAN (200) for configuration; air-gapped during normal operation, connected only during scheduled maintenance windows (max. 4 hours/quarter).

### Firewall rules and access control lists

- **Stateful inspection:** All inter-zone traffic logged and inspected; default-deny policy.
- **Rate limiting:** RTU polling capped at 1 message/second per station to prevent DoS.
- **Protocol whitelisting:** Only Honeywell Experion proprietary, Modbus TCP (deprecated, scheduled for removal), and SNMP (v3 only) permitted.
- **Geofencing:** Remote access attempts from non-whitelisted IP ranges automatically blocked and logged.

## 4. Access control: identity, authentication, authorisation

### Identity and authentication

- **Operator accounts:** Active Directory (on-premises, no cloud sync) with multi-factor authentication (MFA) via hardware tokens (FIDO2 U2F keys).
- **Engineering/Maintenance:** Role-based access control (RBAC) enforced at DCS level; separate credentials for read-only diagnostics vs. configuration.
- **Vendor access:** Honeywell support engineers authenticated via certificate-based VPN (client certificates issued by internal PKI, 1-year validity, revocation checked via OCSP).
- **Service accounts:** Minimised; used only for automated historian sync and backup processes; credentials stored in encrypted vault (HashiCorp Vault, air-gapped).

### Authorisation matrix

| Role | L3 Operator | L3 Engineer | L2 Technician | Vendor Support |
|---|---|---|---|---|
| View trends | ✓ | ✓ | ✓ | ✗ |
| Modify setpoints | ✓ | ✓ | ✗ | ✗ |
| Change controller config | ✗ | ✓ | ✗ | ✓ (with approval) |
| Access SIS logic | ✗ | ✓ | ✗ | ✓ (read-only) |
| Export historian data | ✗ | ✓ | ✗ | ✗ |

### Session management

- **Timeout:** 15 minutes of inactivity for operator consoles; 30 minutes for engineering workstations.
- **Concurrent sessions:** Limited to 1 per user per zone; prevents credential sharing.
- **Audit trail:** All authentications logged with timestamp, source IP, and outcome (success/failure).

## 5. Patch management process and emergency patching

### Scheduled patching cycle

- **Honeywell Experion PKS:** Quarterly security updates applied during planned maintenance windows (Saturday 02:00–06:00 UTC, 4-hour window).
- **Windows hosts:** Monthly cumulative updates (second Tuesday of month) via WSUS (Windows Server Update Services) with offline validation in test environment.
- **Network firmware:** Bi-annual updates for switches and firewalls; validated in isolated lab before production deployment.

### Patch testing and validation

1. **Lab environment:** Identical hardware/software configuration; 2-week regression testing.
2. **Staged rollout:** L3 systems first (lower operational impact), then L2 stations sequentially (1 station/week).
3. **Rollback plan:** Previous firmware/configuration backed up; rollback tested and documented.
4. **Approval:** Security officer + operations manager sign-off before production deployment.

### Emergency patching (zero-day / critical vulnerabilities)

- **Trigger:** CVSS ≥ 9.0 or active exploitation in wild.
- **Response time:** Assessment within 24 hours; patch deployment within 72 hours if no workaround.
- **Workaround:** If patch unavailable, temporary network isolation or rate-limiting applied pending vendor release.
- **Documentation:** Post-incident review within 1 week; lessons learned shared with vendor.

**Compliance note:** Aligns with **NIS2 Article 21(2)** requirement to address vulnerabilities in a timely manner.

## 6. Logging, monitoring, and SIEM integration

### Log sources and retention

| Source | Log Type | Volume | Retention | Destination |
|---|---|---|---|---|
| Experion PKS controllers | Audit, alarm, diagnostic | ~500 events/day | 90 days (local) | Historian |
| Firewalls | Connection, rule violation, threat | ~2,000 events/day | 1 year (cold storage) | SIEM |
| Windows hosts | Security, system, application | ~5,000 events/day | 6 months | SIEM |
| Network switches | Configuration change, port state | ~200 events/day | 1 year | SIEM |
| Physical access | Badge swipes, door locks | ~100 events/day | 2 years | Access control system |

### SIEM and alerting

- **Platform:** Splunk Enterprise (on-premises, air-gapped).
- **Ingestion:** Syslog (TLS 1.2) from all zones; log forwarding via secure relay.
- **Correlation rules:** Detect anomalies (e.g., failed login attempts, unusual setpoint changes, unauthorised configuration uploads).
- **Alert escalation:**
  - **Severity 1 (Critical):** Immediate phone alert to on-call security engineer + operations manager.
  - **Severity 2 (High):** Email within 1 hour; review in next shift.
  - **Severity 3 (Medium):** Daily digest.

### Real-time monitoring dashboards

- **Control room:** Large-format displays showing system health, network latency, active alarms, and security events.
- **Engineering:** Trend analysis, anomaly detection (e.g., pump vibration spikes, pressure oscillations).
- **Security team:** Login attempts, firewall blocks, patch compliance, certificate expiry.

## 7. Backup, recovery, and resilience

### Backup strategy

- **DCS configuration:** Daily incremental, weekly full; encrypted and stored on air-gapped NAS (3 copies: on-site, off-site, vault).
- **Historian data:** Continuous replication to HA secondary appliance (RPO < 1 minute); daily snapshots to cold storage.
- **Engineering workstations:** Daily incremental via Veeam; 30-day retention.
- **Encryption:** AES-256; keys stored in HSM (Hardware Security Module) with dual-control access.

### Recovery procedures

- **RTO (Recovery Time Objective):** 4 hours for L3 control room; 2 hours for individual L2 stations.
- **RPO (Recovery Point Objective):** < 1 hour for historian; < 15 minutes for DCS configuration.
- **Testing:** Quarterly disaster recovery drills; full system restore from backup tested annually.
- **Documentation:** Runbooks maintained by operations team; reviewed and updated after each incident.

### Redundancy and failover

- **L3 controller:** N+1 redundancy (active/standby); automatic failover via heartbeat.
- **Historian:** Primary + secondary with synchronous replication.
- **Network:** Dual firewalls (active/active load-balancing); dual MPLS circuits per pump station.
- **Power:** UPS with 15-minute hold-up; diesel generator (1 MW) for extended outages.

## 8. Incident response plan and NIS2 reporting workflow

### Incident classification

| Class | Examples | Response Time | Escalation |
|---|---|---|---|
| **Critical** | Unauthorised control, safety system compromise, data exfiltration | Immediate | CEO, national regulator |
| **High** | Malware detection, failed authentication attempts (>5/min), DCS unavailability | 1 hour | CISO, operations director |
| **Medium** | Configuration drift, patch non-compliance, certificate expiry | 24 hours | Security team, asset owner |
| **Low** | Informational alerts, routine maintenance | 1 week | Ticketing system |

### NIS2 notification timeline (Article 23)

**24-hour early warning (Article 23(3)):**
- Operator notifies national competent authority (e.g., ANSSI in France, BSI in Germany) within 24 hours of discovery of a significant incident.
- Format: Preliminary assessment (incident type, affected systems, initial impact estimate).
- Channel: Secure email to regulator's incident contact; confirmation of receipt required.

**72-hour detailed notification (Article 23(4)):**
- Full incident report submitted within 72 hours, including:
  - Timeline of discovery and initial response actions.
  - Technical indicators (IP addresses, malware hashes, compromised accounts).
  - Estimated impact (volume of data, operational downtime, financial loss).
  - Containment measures and remediation plan.
  - Root cause analysis (preliminary).

**1-month final report (Article 23(5)):**
- Comprehensive post-incident review including:
  - Confirmed root cause and attack vector.
  - Lessons learned and preventive measures.
  - Forensic findings (if applicable).
  - Regulatory recommendations and operator response.

### Internal incident response workflow

1. **Detection & Triage (0–15 min):** Security team confirms incident; activates incident commander.
2. **Containment (15–60 min):** Isolate affected systems; preserve logs; notify operations.
3. **Investigation (1–24 hours):** Forensic analysis; determine scope and impact.
4. **Eradication (24–72 hours):** Remove malware; patch vulnerabilities; reset credentials.
5. **Recovery (72 hours–1 week):** Restore systems from clean backups; validate functionality.
6. **Post-incident (1–4 weeks):** Root cause analysis; process improvements; stakeholder communication.

### Communication plan

- **Internal:** Incident commander briefs executive team daily during active incident.
- **External:** Regulator notified per NIS2 timeline; customers informed of operational impact (if any).
- **Media:** Public statement issued only after regulator approval; emphasises safety measures and remediation.

## 9. Supplier security (vendor access, supply-chain)

### Vendor access policy

**Honeywell support engineers:**
- **Pre-access:** Background check (criminal, credit, sanctions screening); NDA signed.
- **Authentication:** Certificate-based VPN (client certificate issued by internal PKI; 1-year validity; revocation checked via OCSP).
- **Session logging:** All remote sessions recorded (video + terminal); stored for 1 year.
- **Approval:** Requires ticket from operations + security team sign-off; limited to 4-hour windows.
- **Scope:** Read-only access by default; configuration changes require additional approval from CISO.

### Supply-chain risk management

- **Hardware procurement:** Sourced from authorised Honeywell distributors; serial numbers tracked; tamper-evident seals verified upon receipt.
- **Software updates:** Downloaded from Honeywell's secure portal (HTTPS, certificate pinning); cryptographic signatures verified before installation.
- **Third-party components:** Bill of Materials (BoM) maintained for all DCS systems; vulnerability scanning performed on embedded libraries (e.g., OpenSSL, zlib) using SBOM tools.
- **Vendor security assessments:** Annual questionnaire covering incident response, vulnerability disclosure, and security certifications.

### Cyber supply-chain (CRA compliance)

The Honeywell Experion PKS platform falls under the **Cyber Resilience Act (CRA)** as an embedded product in critical infrastructure. Operator verifies:
- Vendor maintains documented vulnerability disclosure process (CVE publication within 90 days of discovery).
- Security updates available for minimum 5 years post-release.