---
artefact_type: ics
source: synthetic
slug: "ics_building_automation"
asset: "BACnet building automation system across a 12-tower office campus (450k m\u00b2)"
vendor_stack: "Johnson Controls Metasys with edge controllers and BACnet/SC"
network_segmentation: "BAS VLAN separated from tenant IT; vendor access via privileged-access workstation"
compliance_drivers: "EU EPBD (smart readiness indicator), CRA for connected products, tenant lease cyber clauses"
---

# ICS Security Description — BACnet building automation system across a 12-tower office campus (450k m²)

## 1. System overview and control hierarchy (Purdue model placement)

The building automation system (BAS) serves as the critical infrastructure for environmental control, energy management, and occupant safety across a 450,000 m² multi-tower office campus. The system operates at **Purdue Model Levels 3–4** (supervisory control and data acquisition / operations management):

- **Level 4 (Enterprise):** Energy management dashboards, tenant billing integration, compliance reporting (EPBD smart readiness indicator data export).
- **Level 3 (Supervisory):** Johnson Controls Metasys central management station (CMS) running on hardened Windows Server 2019, hosting the primary BACnet/IP gateway and historian database.
- **Level 2 (Control):** Distributed edge controllers (Johnson Controls NAE, NCE, and VAV controllers) across 12 towers, communicating via BACnet/SC (secure connectivity) over dedicated VLAN.
- **Level 1 (Field):** Legacy and modern field devices (temperature sensors, damper actuators, chiller units, VAV boxes) connected via BACnet MS/TP and BACnet/IP.

The system manages HVAC, lighting, power distribution, and fire-safety integration. **No direct connection to operational technology (OT) safety systems** (fire suppression, emergency egress) exists; fire alarms remain air-gapped and hardwired per EN 12101 and local building codes.

---

## 2. Asset inventory summary

| Category | Count | Notes |
|----------|-------|-------|
| **Metasys CMS instances** | 2 (primary + HA standby) | Windows Server 2019, patched monthly |
| **Edge controllers (NAE/NCE)** | 24 | Distributed across 12 towers (2 per tower for redundancy) |
| **VAV controllers** | 180 | Variable air volume boxes, BACnet MS/TP |
| **Chiller/boiler controllers** | 8 | Critical HVAC plant, BACnet/IP |
| **Lighting control nodes** | 450 | Dimmable ballasts, occupancy sensors |
| **Tenant sub-metering gateways** | 12 | Energy data export to tenant portals (read-only) |
| **Privileged-access workstations (PAWs)** | 3 | Vendor and engineering access, air-gapped from tenant IT |
| **Network infrastructure** | 1 × core switch, 12 × access switches | Managed L3 switches, VLAN 100 (BAS), VLAN 200 (tenant IT) |

**Total managed devices:** ~680 networked assets.

---

## 3. Network architecture and segmentation

### 3.1 Segmentation strategy

The BAS operates on a **dedicated VLAN (100)** isolated from tenant IT (VLAN 200) and guest networks via:

- **Layer 3 firewall (Palo Alto Networks PA-5220):** Stateful inspection, default-deny ingress to BAS VLAN.
- **Access control lists (ACLs):** Only Metasys CMS (10.50.1.10) and edge controllers permitted to initiate BACnet/IP traffic on UDP 47808.
- **Tenant data export:** One-way data flow via secure API gateway (10.50.1.20) to tenant billing system; no reverse connectivity.

### 3.2 BACnet/SC secure connectivity

All edge controllers and the CMS communicate via **BACnet/SC (Secure Connectivity)** as mandated by the Cybersecurity Resilience Act (CRA) for connected products:

- **TLS 1.2 minimum** for all BACnet/IP traffic; certificates issued by internal PKI (DigiCert-managed).
- **Certificate pinning** implemented on edge controllers to prevent man-in-the-middle attacks.
- **BACnet/MS/TP** (legacy field bus) used only for non-critical sensors; no encryption (inherent to protocol).

### 3.3 Vendor access

Johnson Controls vendor engineers access the system via:

- **Privileged-access workstations (PAWs):** Three hardened Windows 10 devices, physically located in the facilities management office, connected to a segregated "vendor access" VLAN (150).
- **Just-in-time (JIT) access:** Vendor credentials provisioned for 4-hour windows via Delinea Secret Server; all sessions logged to syslog.
- **VPN tunnel:** Encrypted tunnel to Johnson Controls support portal; no direct internet access from BAS network.

---

## 4. Access control: identity, authentication, authorisation

### 4.1 Authentication

- **Metasys CMS:** Active Directory integration (Kerberos); multi-factor authentication (MFA) via RADIUS for remote access.
- **Edge controllers:** Pre-shared keys (PSK) for BACnet/SC mutual authentication; rotated annually.
- **PAW access:** Smart card + PIN (FIPS 201 compliant); audit trail maintained in Windows Event Log.
- **Tenant read-only API:** OAuth 2.0 tokens with 24-hour expiration; no persistent credentials stored on tenant systems.

### 4.2 Authorisation (role-based access control)

| Role | Permissions | Users |
|------|-------------|-------|
| **BAS Administrator** | Full read/write to all zones; firmware updates; user management | 2 (facilities staff) |
| **BAS Operator** | Read all zones; manual setpoint override (logged); alarm acknowledgement | 6 (shift operators) |
| **Vendor Engineer** | Remote diagnostics; firmware staging (not deployment without approval) | 4 (Johnson Controls) |
| **Tenant Energy Manager** | Read-only: energy consumption, setpoint trends | 12 (tenant representatives) |

All role assignments reviewed quarterly and documented in a privileged identity management (PIM) system.

---

## 5. Patch management process and emergency patching

### 5.1 Scheduled patching

- **Monthly cycle:** Metasys CMS and Windows Server patches applied on the second Tuesday of each month, 22:00–02:00 UTC (low-occupancy window).
- **Quarterly cycle:** Edge controller firmware updates (Johnson Controls releases ~4 per year); staged rollout across 2 towers per cycle to validate stability.
- **Vendor notification:** Johnson Controls provides 30-day advance notice of critical patches via the Metasys Service Portal.

### 5.2 Emergency patching (zero-day)

- **Activation criteria:** CVSS ≥ 9.0 affecting BAS components, or active exploitation detected.
- **Response time:** Emergency patch deployed within 24 hours of vendor release.
- **Approval:** Facilities director + IT security manager sign-off; documented in change log.
- **Rollback plan:** Validated backup of pre-patch firmware maintained on isolated USB drive; tested quarterly.

### 5.3 Testing environment

A **non-production test rig** (2 edge controllers, 20 field devices) mirrors production configuration; all patches validated for 48 hours before production deployment.

---

## 6. Logging, monitoring, and SIEM integration

### 6.1 Event logging

- **Metasys CMS:** All user logins, configuration changes, alarm events, and setpoint overrides logged to local database (30-day retention) and forwarded to SIEM.
- **Edge controllers:** Firmware version, reboot events, and BACnet/SC authentication failures logged via syslog (UDP 514) to central syslog server.
- **Firewall (Palo Alto):** All denied connections to BAS VLAN logged; anomalous traffic patterns trigger alerts.

### 6.2 SIEM integration

Logs aggregated in **Splunk Enterprise** (on-premises):

- **Real-time alerts:** Unauthorized access attempts, firmware tampering, BACnet/SC certificate validation failures.
- **Dashboards:** Daily summary of BAS health, patch compliance, and access patterns.
- **Retention:** 90 days hot storage; 1 year cold archive (tape).

### 6.3 Monitoring KPIs

- **System availability:** Target 99.5% uptime; monitored via synthetic BACnet/IP queries every 5 minutes.
- **Response time:** Setpoint changes propagate to field devices within 10 seconds; monitored via timestamped logs.
- **Certificate expiry:** Automated alerts 30 days before TLS certificate expiration.

---

## 7. Backup, recovery, and resilience

### 7.1 Backup strategy

- **Metasys CMS database:** Hourly incremental snapshots to network-attached storage (NAS); daily full backup to off-site cloud (AWS S3, encrypted with customer-managed keys).
- **Edge controller configuration:** Weekly export of controller logic and setpoints; stored on USB drive in facilities office safe.
- **Retention:** 30-day rolling window for incremental; 1-year retention for monthly full backups.

### 7.2 Recovery time objectives (RTO) and recovery point objectives (RPO)

| Component | RTO | RPO |
|-----------|-----|-----|
| Metasys CMS | 4 hours | 1 hour |
| Single edge controller | 8 hours | 1 day |
| Entire BAS network | 24 hours | 1 day |

### 7.3 Resilience measures

- **High-availability CMS:** Primary and standby instances synchronized via database replication; automatic failover within 5 minutes.
- **Edge controller redundancy:** Critical zones (chiller plant, main lobbies) served by dual controllers with load-balancing.
- **Manual override capability:** All critical HVAC setpoints can be manually adjusted via hardwired thermostats if BAS fails.

---

## 8. Incident response plan and NIS2 reporting workflow

### 8.1 Incident classification

| Severity | Definition | Examples | Response Time |
|----------|-----------|----------|---|
| **Critical** | Loss of control over safety-critical or energy-critical systems | Chiller plant offline; unauthorized firmware modification | 1 hour |
| **High** | Partial loss of functionality; data breach risk | Unauthorized access to tenant energy data; BACnet/SC cert compromise | 4 hours |
| **Medium** | Degraded performance; no immediate safety impact | Single VAV controller unresponsive; failed patch deployment | 24 hours |
| **Low** | Informational; no operational impact | Misconfigured sensor; non-critical log anomaly | 5 days |

### 8.2 NIS2 reporting workflow (Directive 2022/2555/EU)

The BAS is classified as a **"critical infrastructure" asset** under NIS2 Article 2(1) (essential services: energy supply). Reporting obligations:

1. **Early warning (24 hours):** Upon detection of a **significant incident** (Article 23(1)), the operator notifies the competent national authority (e.g., Germany's BSI, France's ANSSI) within 24 hours via secure email to the designated NIS2 contact.
   - *Definition of "significant":* Incident affecting ≥10% of BAS functionality or involving unauthorized access to tenant data.
   - *Notification template:* Incident ID, affected assets, timeline, initial impact assessment, containment measures.

2. **Detailed notification (72 hours):** Within 72 hours, submit comprehensive incident report including:
   - Root cause analysis (preliminary).
   - Forensic evidence (log excerpts, network captures).
   - Remediation actions underway.
   - Estimated recovery timeline.

3. **Final report (1 month):** Within 30 days of incident detection, submit final report with:
   - Confirmed root cause and forensic findings.
   - Lessons learned and corrective actions.
   - Updated risk assessment and mitigations.

**Responsible party:** Chief Information Security Officer (CISO) + Facilities Director jointly sign incident reports.

### 8.3 Incident response team

- **Incident Commander:** Facilities Director.
- **Technical Lead:** Senior BAS Engineer (on-call 24/7).
- **Forensics:** IT Security team (Splunk analyst, network engineer).
- **Communications:** Facilities management, tenant relations, legal.

---

## 9. Supplier security (vendor access, supply-chain)

### 9.1 Johnson Controls vendor management

- **Annual security assessment:** Johnson Controls completes a vendor security questionnaire (VSQ) covering ISO 27001, SOC 2 Type II, and CRA compliance.
- **Contractual obligations:** Master Service Agreement (MSA) includes:
  - Confidentiality and data protection (GDPR Article 28 Data Processing Agreement).
  - Incident notification within 24 hours of discovery.
  - Right to audit vendor facilities and access logs.
  - Liability cap for security breaches.

### 9.2 Supply-chain risk (firmware and components)

- **Firmware provenance:** All firmware updates downloaded directly from Johnson Controls' secure portal (HTTPS with certificate pinning); cryptographic signatures verified before deployment.
- **Component sourcing:** Edge controllers manufactured by Johnson Controls in Mexico; no third-party firmware modifications permitted.
- **Bill of materials (BoM) review:** Annual review of all embedded components (microcontrollers, network interfaces) for known vulnerabilities (NVD, ICS-CERT advisories).

### 9.3 Third-party integrations

- **Tenant energy API:** Developed by internal IT team; no external SaaS dependencies.
- **Historian database:** Microsoft SQL Server; patched via Windows Update; no direct internet access.

---

## 10. ISA/IEC 62443 maturity claim

The BAS achieves **ISA/IEC 62443-2-1 (IACS security management system) Level 2 (Managed)** maturity:

| Dimension | Maturity Level | Evidence |
|-----------|---|---|
| **Security policies & procedures** | 2 | Documented BAS security policy; annual review; roles/responsibilities defined. |
| **Access control** | 2 | Role-based access control (RBAC); MFA for remote access; quarterly access reviews. |
| **Defense in depth** | 2 | Network segmentation (VLAN); firewall ACLs; BACnet/SC encryption; PAW isolation. |
| **Incident response** | 2 | Documented IR plan; NIS2 reporting workflow; 24/7 on-call team. |
| **Supply-chain security** | 1.5 | Vendor security assessments; firmware signature verification; no formal SBOM process. |
| **Vulnerability management** | 2 | Monthly patching cycle; emergency patching process; test environment. |

**Target maturity (2026):** Level 3 (Defined) via implementation of:
- Formal security architecture review (ISA/IEC 62443-3-3 zone/conduit model).
- Automated vulnerability scanning (Nessus for edge controllers).
- Formal supply-chain risk assessment (NIST SSDF practices).

---

## 11. Vulnerability disclosure and coordinated patching with vendors

### 11.1 Internal vulnerability discovery

- **Responsible disclosure policy:** Any employee or contractor discovering a vulnerability must report it to the CISO within 24 hours.
- **No public disclosure:** Vulnerabilities are not disclosed publicly until a patch is available and deployed.

### 11.2 Coordinated disclosure with Johnson Controls

- **Reporting channel:** Security vulnerabilities reported to Johnson Controls Product Security team (security@johnsoncontrols.com) with 90-day disclosure deadline.
- **Embargo period:** Vulnerability details withheld from public for 90 days to allow vendor patching.
- **Patch coordination:** Johnson Controls commits to releasing a patch within 60 days; if not feasible, a mitigation plan is provided.

### 11.3 Industry coordination

- **ICS-CERT participation:** Significant vulnerabilities reported to CISA (Cybersecurity and Infrastructure Security Agency) via ICS-CERT coordination process.
- **Peer notification:** Information shared with other large office campus operators via the Building Owners and Managers Association (BOMA) security working group.

---

## 12. Open issues and remediation roadmap

### 12.1 Current gaps

| Issue | Risk | Mitigation (Current) | Target Resolution |
|-------|------|---|---|
| **BACnet/MS/TP unencrypted** | Legacy field sensors lack encryption; susceptible to eavesdropping | Air-gapped network; physical security of wiring | Q2 2025: Migrate to BACnet/SC for all field devices |
| **No formal SBOM** | Supply-chain risk visibility limited | Vendor questionnaires; firmware signature verification | Q4 2024: Implement NTIA SBOM format for all components |
| **Tenant API rate-limiting** | Potential for denial-of-service via energy data API | API gateway throttling (100 