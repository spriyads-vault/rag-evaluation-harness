"""Manifest of the 9 regulatory instruments in the corpus. Single source of
truth for what gets ingested and how it is annotated.

Status / supersession / date metadata is hand-curated. The master prompt's
anti-pattern list explicitly forbids using an LLM to extract this — the
whole architectural point is that the Critic Agent grounds verdicts in
this manually annotated registry, not in a model's prior."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RegulatoryDoc:
    instrument_id: str
    title: str
    short_title: str
    status: str                       # "in_force" | "superseded" | "repealed"
    commencement_date: str | None     # ISO date (YYYY-MM-DD), or None
    repeal_date: str | None
    superseded_by: str | None
    jurisdiction: str                 # "EU" | "ISO"
    source_url: str                   # EUR-Lex CELEX HTML page, or ISO summary URL
    eur_lex_celex: str | None         # CELEX number for the document
    fetcher: str                      # "eurlex_html" | "iso_summary"


MANIFEST: tuple[RegulatoryDoc, ...] = (
    # --- AI Act proposal (superseded by final) ---
    RegulatoryDoc(
        instrument_id="EU_AIA_PROP_2021",
        title="Proposal for a Regulation of the European Parliament and of the Council laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)",
        short_title="EU AI Act (Commission proposal, COM/2021/206)",
        status="superseded",
        commencement_date=None,        # never came into force
        repeal_date=None,
        superseded_by="EU_AIA_REG_2024_1689",
        jurisdiction="EU",
        source_url="https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52021PC0206",
        eur_lex_celex="52021PC0206",
        fetcher="eurlex_html",
    ),
    # --- AI Act final adopted ---
    RegulatoryDoc(
        instrument_id="EU_AIA_REG_2024_1689",
        title="Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act)",
        short_title="EU AI Act (Regulation 2024/1689)",
        status="in_force",
        commencement_date="2024-08-01",
        repeal_date=None,
        superseded_by=None,
        jurisdiction="EU",
        source_url="https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689",
        eur_lex_celex="32024R1689",
        fetcher="eurlex_html",
    ),
    # --- GDPR ---
    RegulatoryDoc(
        instrument_id="EU_GDPR_2016_679",
        title="Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of personal data and on the free movement of such data (General Data Protection Regulation)",
        short_title="GDPR (Regulation 2016/679)",
        status="in_force",
        commencement_date="2018-05-25",
        repeal_date=None,
        superseded_by=None,
        jurisdiction="EU",
        source_url="https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016R0679",
        eur_lex_celex="32016R0679",
        fetcher="eurlex_html",
    ),
    # --- Data Protection Directive (repealed by GDPR) ---
    RegulatoryDoc(
        instrument_id="EU_DPD_1995_46",
        title="Directive 95/46/EC of the European Parliament and of the Council of 24 October 1995 on the protection of individuals with regard to the processing of personal data and on the free movement of such data",
        short_title="Data Protection Directive (95/46/EC)",
        status="repealed",
        commencement_date="1995-12-13",
        repeal_date="2018-05-25",
        superseded_by="EU_GDPR_2016_679",
        jurisdiction="EU",
        source_url="https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:31995L0046",
        eur_lex_celex="31995L0046",
        fetcher="eurlex_html",
    ),
    # --- NIS2 Directive ---
    RegulatoryDoc(
        instrument_id="EU_NIS2_2022_2555",
        title="Directive (EU) 2022/2555 of the European Parliament and of the Council of 14 December 2022 on measures for a high common level of cybersecurity across the Union (NIS2)",
        short_title="NIS2 Directive (Directive 2022/2555)",
        status="in_force",
        commencement_date="2023-01-16",
        repeal_date=None,
        superseded_by=None,
        jurisdiction="EU",
        source_url="https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022L2555",
        eur_lex_celex="32022L2555",
        fetcher="eurlex_html",
    ),
    # --- NIS Directive (repealed by NIS2) ---
    RegulatoryDoc(
        instrument_id="EU_NIS_2016_1148",
        title="Directive (EU) 2016/1148 of the European Parliament and of the Council of 6 July 2016 concerning measures for a high common level of security of network and information systems across the Union",
        short_title="NIS Directive (Directive 2016/1148)",
        status="repealed",
        commencement_date="2016-08-08",
        repeal_date="2024-10-18",
        superseded_by="EU_NIS2_2022_2555",
        jurisdiction="EU",
        source_url="https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32016L1148",
        eur_lex_celex="32016L1148",
        fetcher="eurlex_html",
    ),
    # --- Cyber Resilience Act ---
    RegulatoryDoc(
        instrument_id="EU_CRA_2024_2847",
        title="Regulation (EU) 2024/2847 of the European Parliament and of the Council of 23 October 2024 on horizontal cybersecurity requirements for products with digital elements (Cyber Resilience Act)",
        short_title="Cyber Resilience Act (Regulation 2024/2847)",
        status="in_force",
        commencement_date="2024-12-10",
        repeal_date=None,
        superseded_by=None,
        jurisdiction="EU",
        source_url="https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R2847",
        eur_lex_celex="32024R2847",
        fetcher="eurlex_html",
    ),
    # --- ISO/IEC 42001:2023 (description only — full text paywalled) ---
    RegulatoryDoc(
        instrument_id="ISO_IEC_42001_2023",
        title="ISO/IEC 42001:2023 — Information technology — Artificial intelligence — Management system",
        short_title="ISO/IEC 42001:2023 (AI management systems)",
        status="in_force",
        commencement_date="2023-12-18",
        repeal_date=None,
        superseded_by=None,
        jurisdiction="ISO",
        source_url="https://www.iso.org/standard/81230.html",
        eur_lex_celex=None,
        fetcher="iso_summary",
    ),
    # --- ISO/IEC 27001:2022 (in force) ---
    RegulatoryDoc(
        instrument_id="ISO_IEC_27001_2022",
        title="ISO/IEC 27001:2022 — Information security, cybersecurity and privacy protection — Information security management systems — Requirements",
        short_title="ISO/IEC 27001:2022",
        status="in_force",
        commencement_date="2022-10-25",
        repeal_date=None,
        superseded_by=None,
        jurisdiction="ISO",
        source_url="https://www.iso.org/standard/27001",
        eur_lex_celex=None,
        fetcher="iso_summary",
    ),
    # --- ISO/IEC 27001:2013 (superseded by 2022 edition) ---
    RegulatoryDoc(
        instrument_id="ISO_IEC_27001_2013",
        title="ISO/IEC 27001:2013 — Information technology — Security techniques — Information security management systems — Requirements",
        short_title="ISO/IEC 27001:2013",
        status="superseded",
        commencement_date="2013-10-01",
        repeal_date=None,
        superseded_by="ISO_IEC_27001_2022",
        jurisdiction="ISO",
        source_url="https://www.iso.org/standard/54534.html",
        eur_lex_celex=None,
        fetcher="iso_summary",
    ),
)


def by_id(instrument_id: str) -> RegulatoryDoc:
    for d in MANIFEST:
        if d.instrument_id == instrument_id:
            return d
    raise KeyError(instrument_id)
