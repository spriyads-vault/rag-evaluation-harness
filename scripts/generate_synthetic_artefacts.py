"""Generate the 20 synthetic software documentation artefacts that
together with the 5 real HF model cards make up the 25-artefact corpus.

Uses Claude Haiku via the Anthropic SDK. Total cost is small (~$0.05
across 20 calls at typical Haiku rates) but we still budget defensively.

Run with: uv run python scripts/generate_synthetic_artefacts.py
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from evaluation.config import GENERATOR_LIGHT, SOFTWARE_ARTEFACTS_DIR, require_api_key

# --------------------------------------------------------------------------
# 20 artefact specs grouped by template type
# --------------------------------------------------------------------------

AI_MODEL_CARDS = [
    {
        "slug": "ai_card_credit_scoring",
        "system_name": "CreditLens v3.2",
        "use_case": "automated consumer credit scoring",
        "aia_risk_class": "high-risk (Annex III §5(b) — creditworthiness assessment)",
        "deployment_context": "EU retail banks for consumer loan applications under EUR 75,000",
        "training_data_summary": "5 years of anonymised loan performance data across 12 EU member states; balanced for gender and age",
    },
    {
        "slug": "ai_card_recruitment_screening",
        "system_name": "TalentFilter Pro",
        "use_case": "CV screening and candidate ranking",
        "aia_risk_class": "high-risk (Annex III §4 — employment recruitment)",
        "deployment_context": "EU HR teams for first-pass screening of applications for white-collar roles",
        "training_data_summary": "12k anonymised CVs from a single F500 employer, 2019-2023; hiring outcomes as labels",
    },
    {
        "slug": "ai_card_medical_diagnosis_assist",
        "system_name": "RetinaScan Assist",
        "use_case": "diabetic retinopathy grading on fundus images",
        "aia_risk_class": "high-risk (Annex III §5(c) — essential private services + MDR Class IIa overlap)",
        "deployment_context": "EU hospital ophthalmology departments as a second-reader tool",
        "training_data_summary": "120k fundus images from 14 hospitals across DE, FR, NL, IT; expert-graded",
    },
    {
        "slug": "ai_card_customer_support_chatbot",
        "system_name": "HelpDesk Lite",
        "use_case": "tier-1 customer support chatbot for telecoms",
        "aia_risk_class": "limited risk (Art. 50 transparency obligations)",
        "deployment_context": "EU telecoms operator websites and mobile apps",
        "training_data_summary": "2 years of anonymised call-centre transcripts; 1.4M conversation turns",
    },
    {
        "slug": "ai_card_facial_recognition_retail",
        "system_name": "StoreSense ID",
        "use_case": "post-event facial recognition on CCTV for known-shoplifter alerting",
        "aia_risk_class": "high-risk (Annex III §1 — biometric identification); subject to Art. 5 conditions",
        "deployment_context": "EU retail chains in stores; back-office matching, not real-time",
        "training_data_summary": "internal watchlist of 4,800 individuals; no public-dataset training; matching only",
    },
]

DPIAS = [
    {
        "slug": "dpia_hr_analytics_platform",
        "controller": "Helios HR Analytics GmbH",
        "processing_description": "employee productivity and engagement scoring from email, calendar, and code-commit metadata",
        "data_subjects": "employees of EU-based customers",
        "lawful_basis": "Article 6(1)(f) legitimate interests; Article 9(2)(b) for any inferred health/wellbeing indicators",
        "risk_keywords": "profiling, monitoring, power imbalance, automated decision-making",
    },
    {
        "slug": "dpia_customer_loyalty_iot",
        "controller": "BrightMart Supermarkets Holding S.A.",
        "processing_description": "in-store IoT beacon tracking linked to loyalty card identifiers for personalised offers",
        "data_subjects": "loyalty programme members and their household contacts",
        "lawful_basis": "Article 6(1)(a) consent at programme enrolment; Article 6(1)(f) for store-operations subset",
        "risk_keywords": "location tracking, children in store, opt-out friction",
    },
    {
        "slug": "dpia_patient_portal_healthcare",
        "controller": "MedPort Hellas A.E.",
        "processing_description": "patient portal aggregating clinical records from 5 hospital systems into a single view",
        "data_subjects": "patients in Greece",
        "lawful_basis": "Article 9(2)(h) preventive medicine and management of health systems",
        "risk_keywords": "Article 9 special category, cross-controller transfers, breach notification under NIS2",
    },
    {
        "slug": "dpia_video_surveillance_office",
        "controller": "Helvetica AG (DE branch)",
        "processing_description": "CCTV in office reception and corridors; 30-day retention; no facial recognition",
        "data_subjects": "employees and visitors at the Munich office",
        "lawful_basis": "Article 6(1)(f) legitimate interests for premises security",
        "risk_keywords": "DSK guidance, signage adequacy, works council co-determination",
    },
    {
        "slug": "dpia_marketing_personalisation",
        "controller": "Nordwind Travel AB",
        "processing_description": "real-time bidding integration for re-marketing using shared user identifiers",
        "data_subjects": "EU website visitors",
        "lawful_basis": "Article 6(1)(a) consent collected via CMP",
        "risk_keywords": "IAB TCF, joint controllership, IAB Europe ruling fallout",
    },
]

ICS_SECURITY = [
    {
        "slug": "ics_water_treatment_scada",
        "asset": "SCADA system controlling a 250,000-population municipal water treatment plant",
        "vendor_stack": "Schneider Electric EcoStruxure on Windows Server 2019 hosts",
        "network_segmentation": "Purdue Level 2 segregated from corporate IT by industrial DMZ with diodes",
        "compliance_drivers": "NIS2 essential entity (water), national CER transposition, ISA/IEC 62443-3-3 SL2",
    },
    {
        "slug": "ics_power_substation_rtu",
        "asset": "transmission substation RTUs and IEC 61850 station bus",
        "vendor_stack": "ABB RTU560 plus a mix of GE multilin protective relays",
        "network_segmentation": "operational technology network isolated; engineering access via jump host with MFA",
        "compliance_drivers": "NIS2, NC-CS (Network Code on Cybersecurity), ISA/IEC 62443-3-3 SL3, transposed national CER law",
    },
    {
        "slug": "ics_manufacturing_plc_hmi",
        "asset": "automotive tier-1 supplier paint-shop line with 38 Siemens S7-1500 PLCs",
        "vendor_stack": "Siemens TIA Portal, WinCC HMI, Profinet IRT",
        "network_segmentation": "DMZ-isolated; remote vendor access via Cisco AnyConnect with session recording",
        "compliance_drivers": "TISAX (AL3), customer cybersecurity questionnaires, CRA for embedded software in shipped products",
    },
    {
        "slug": "ics_oil_pipeline_dcs",
        "asset": "DCS managing a 1,200km cross-border oil pipeline with 14 pump stations",
        "vendor_stack": "Honeywell Experion PKS on Honeywell-managed hardened Windows hosts",
        "network_segmentation": "Purdue Level 3.5 with strict unidirectional data flows to corporate; Level 2 separated per pump station",
        "compliance_drivers": "NIS2 essential entity (oil), national CER transposition, ISA/IEC 62443-3-3 SL3",
    },
    {
        "slug": "ics_building_automation",
        "asset": "BACnet building automation system across a 12-tower office campus (450k m²)",
        "vendor_stack": "Johnson Controls Metasys with edge controllers and BACnet/SC",
        "network_segmentation": "BAS VLAN separated from tenant IT; vendor access via privileged-access workstation",
        "compliance_drivers": "EU EPBD (smart readiness indicator), CRA for connected products, tenant lease cyber clauses",
    },
]

SBOMS = [
    {
        "slug": "sbom_smart_thermostat",
        "product_name": "WarmHaus T2 Connected Thermostat",
        "manufacturer": "Hausgeräte Innovation GmbH",
        "firmware_version": "2.4.7",
        "components_summary": "Linux 5.10 LTS kernel, BusyBox 1.36, OpenSSL 3.0.13, MbedTLS 3.5.2, Matter SDK 1.2, Zigbee R23",
        "cra_relevant_fields": "VEX status, EoL date, SBOM format (CycloneDX 1.5), update mechanism, vulnerability disclosure URL",
    },
    {
        "slug": "sbom_industrial_router",
        "product_name": "EdgeGate IR-9000",
        "manufacturer": "Northstar Networks Ltd.",
        "firmware_version": "EG-FW-7.12.3",
        "components_summary": "Linux 6.1, strongSwan 5.9, OpenSSH 9.6p1, OpenWRT base, BusyBox 1.36, dnsmasq 2.90",
        "cra_relevant_fields": "secure boot chain, signed-update mechanism, vulnerability disclosure URL, EoL date",
    },
    {
        "slug": "sbom_medical_blood_pressure_monitor",
        "product_name": "VitaCheck BP-200 Bluetooth Blood Pressure Monitor",
        "manufacturer": "Aspida Medical S.r.l.",
        "firmware_version": "1.6.4",
        "components_summary": "Zephyr RTOS 3.5, Mbed-TLS 3.4, Bluetooth Mesh 1.1, Nordic SoftDevice S140",
        "cra_relevant_fields": "MDR class IIa overlap, CRA Annex I essential requirements mapping, OTA update support, EoL",
    },
    {
        "slug": "sbom_consumer_smart_doorbell",
        "product_name": "DoorView D5",
        "manufacturer": "Verklighet Innovations AB",
        "firmware_version": "5.2.11",
        "components_summary": "Linux 5.4, FFmpeg 4.4, GStreamer 1.20, libwebrtc M118, OpenSSL 1.1.1 (EOL — flagged)",
        "cra_relevant_fields": "EoL OSS components flagged, update mechanism, vulnerability disclosure URL, support period",
    },
    {
        "slug": "sbom_iot_gateway",
        "product_name": "Fabrika G7 Industrial IoT Gateway",
        "manufacturer": "Helios Edge Systems Oy",
        "firmware_version": "3.1.0",
        "components_summary": "Yocto 4.0 base, Mosquitto 2.0.18, OpenSSL 3.0.13, libcurl 8.6, Node-RED 3.1, Java OpenJDK 17.0.10",
        "cra_relevant_fields": "secure-update mechanism, SBOM in SPDX 2.3, coordinated vulnerability disclosure, EoL date",
    },
]

# --------------------------------------------------------------------------
# Prompt templates
# --------------------------------------------------------------------------

AI_CARD_TEMPLATE = """Write a realistic-looking AI system model card for an EU compliance audit
context. The system is:

System name: {system_name}
Primary use case: {use_case}
EU AI Act risk classification: {aia_risk_class}
Deployment context: {deployment_context}
Training data summary: {training_data_summary}

Produce a Markdown document with the following sections:

# {system_name}

## 1. System overview
## 2. Intended purpose and forbidden uses
## 3. Risk classification under the EU AI Act
## 4. Risk management measures (Article 9 alignment)
## 5. Data governance (Article 10 alignment) — provenance, quality, bias mitigation
## 6. Technical documentation (Article 11 alignment) — design, training, validation
## 7. Record-keeping and logging
## 8. Transparency and information to deployers
## 9. Human oversight measures
## 10. Accuracy, robustness, and cybersecurity
## 11. Conformity assessment route and CE marking
## 12. Post-market monitoring plan

Be specific: include metric values, threshold thresholds, references to relevant
AI Act articles and Annexes, and where applicable to ISO/IEC 42001:2023 or
ISO/IEC 27001:2022. Do not include external URLs. Aim for ~1200–1800 words.
"""

DPIA_TEMPLATE = """Write a realistic-looking GDPR Article 35 Data Protection Impact Assessment
(DPIA) for an EU controller. The processing context is:

Controller: {controller}
Processing operation: {processing_description}
Data subjects: {data_subjects}
Claimed lawful basis: {lawful_basis}
Risk themes to address: {risk_keywords}

Produce a Markdown document with the following sections:

# DPIA — {controller}

## 1. Description of the processing
## 2. Necessity and proportionality assessment
## 3. Lawful basis analysis
## 4. Categories of personal data and special categories (Article 9)
## 5. Identified risks to rights and freedoms of data subjects
## 6. Measures to mitigate risks (technical and organisational)
## 7. Consultation: DPO opinion and (where required) prior consultation with the supervisory authority
## 8. Data subject rights handling
## 9. International transfers (if any) and safeguards (SCCs, TIAs)
## 10. Retention and deletion
## 11. Records of processing activities cross-reference
## 12. Sign-off and review schedule

Cite specific GDPR articles where relevant. Where the processing intersects
with NIS2 incident reporting or the Cyber Resilience Act, note that explicitly.
Aim for ~1000–1500 words.
"""

ICS_TEMPLATE = """Write a realistic-looking industrial control system security description
for an EU operator-of-essential-services audit context. The asset is:

Asset: {asset}
Vendor stack: {vendor_stack}
Network segmentation: {network_segmentation}
Compliance drivers: {compliance_drivers}

Produce a Markdown document with the following sections:

# ICS Security Description — {asset}

## 1. System overview and control hierarchy (Purdue model placement)
## 2. Asset inventory summary
## 3. Network architecture and segmentation
## 4. Access control: identity, authentication, authorisation
## 5. Patch management process and emergency patching
## 6. Logging, monitoring, and SIEM integration
## 7. Backup, recovery, and resilience
## 8. Incident response plan and NIS2 reporting workflow (24h early warning, 72h notification, 1 month final)
## 9. Supplier security (vendor access, supply-chain)
## 10. ISA/IEC 62443 maturity claim
## 11. Vulnerability disclosure and coordinated patching with vendors
## 12. Open issues and remediation roadmap

Cite specific NIS2 articles, ISA/IEC 62443 zones/conduits language, and the CRA
where applicable to embedded products in the system. Aim for ~1200–1800 words.
"""

SBOM_TEMPLATE = """Write a realistic-looking SBOM-and-cybersecurity description for a
connected product subject to the EU Cyber Resilience Act. The product is:

Product: {product_name}
Manufacturer: {manufacturer}
Firmware version: {firmware_version}
Components summary: {components_summary}
CRA-relevant fields: {cra_relevant_fields}

Produce a Markdown document with the following sections:

# {product_name} — CRA Conformity Documentation

## 1. Product identification and classification under CRA Annex III
## 2. Intended use and reasonably foreseeable misuse
## 3. Software Bill of Materials (CycloneDX 1.5 summary table)
## 4. Vulnerability handling process (CRA Annex I Part II)
## 5. Coordinated vulnerability disclosure policy
## 6. Update mechanism and verification of authenticity
## 7. Support period and end-of-life policy
## 8. Risk assessment against CRA Annex I Part I essential requirements (a)–(m)
## 9. Conformity assessment route (Annex VIII module selection)
## 10. EU declaration of conformity content
## 11. Technical documentation summary (Annex VII)
## 12. Operator and importer obligations cross-reference

Include a small Markdown table for the SBOM with at least 10 component rows
(name, version, supplier, licence, known-CVE state). Aim for ~1200–1600 words.
"""

# --------------------------------------------------------------------------
# Generation driver
# --------------------------------------------------------------------------

def generate_artefact(client, slug: str, prompt: str, frontmatter: dict) -> tuple[str, int, int]:
    """Returns (body, input_tokens, output_tokens)."""
    resp = client.messages.create(
        model=GENERATOR_LIGHT,
        max_tokens=4096,
        temperature=0.4,
        messages=[{"role": "user", "content": prompt}],
    )
    body = resp.content[0].text if resp.content else ""
    fm = "---\n" + "\n".join(f"{k}: {v}" for k, v in frontmatter.items()) + "\n---\n\n"
    return fm + body, resp.usage.input_tokens, resp.usage.output_tokens


def main() -> int:
    api_key = require_api_key()
    from anthropic import Anthropic
    client = Anthropic(api_key=api_key)

    SOFTWARE_ARTEFACTS_DIR.mkdir(parents=True, exist_ok=True)

    plan = (
        [("ai_card", AI_CARD_TEMPLATE, spec) for spec in AI_MODEL_CARDS]
        + [("dpia",    DPIA_TEMPLATE,    spec) for spec in DPIAS]
        + [("ics",     ICS_TEMPLATE,     spec) for spec in ICS_SECURITY]
        + [("sbom",    SBOM_TEMPLATE,    spec) for spec in SBOMS]
    )

    total_in = total_out = 0
    for kind, template, spec in plan:
        slug = spec["slug"]
        out_path = SOFTWARE_ARTEFACTS_DIR / f"{slug}.md"
        if out_path.exists() and out_path.stat().st_size > 1000:
            print(f"SKIP {slug} ({out_path.stat().st_size:,} bytes)")
            continue
        prompt = template.format(**spec)
        frontmatter = {"artefact_type": kind, "source": "synthetic", **{k: json.dumps(v) for k, v in spec.items()}}
        try:
            body, ti, to = generate_artefact(client, slug, prompt, frontmatter)
        except Exception as e:
            print(f"FAIL {slug}: {e}")
            return 1
        out_path.write_text(body)
        total_in += ti
        total_out += to
        print(f"OK   {slug} ({len(body):,} bytes, in={ti} out={to})")
        time.sleep(0.5)

    # Approx cost: Haiku 4.5 is roughly $1/M input, $5/M output (placeholder; real value depends on pricing).
    print(f"\nTotal tokens: input={total_in:,} output={total_out:,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
