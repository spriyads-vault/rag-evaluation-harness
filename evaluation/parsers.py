"""Per-document parsers for the regulatory corpus. Each parser yields
Clause records (clause_label, clause_order, text) for one document.

Design choices made deliberately and documented in `notes` of the
verify_corpus output:

1. We index articles and annexes only. Recitals are skipped because they
   are explanatory/preambular text, not operative clauses — a strict
   reading of "article/clause level" in the master prompt. Indexing them
   would balloon the corpus to ~800 clauses without improving compliance
   answer quality.

2. Three markup formats are handled:
     (a) modern ELI (`div.eli-subdivision[id^=art_]` / `div.eli-container[id^=anx_]`)
         — GDPR, AI Act final, NIS2, NIS, CRA
     (b) legacy proposal (FormEx with `p.Titrearticle`) — AI Act proposal
     (c) ancient plaintext (`<p>Article N </p>` siblings) — DPD 95/46

3. ISO standards are paywalled. For ISO/IEC 42001:2023 and the two
   ISO/IEC 27001 editions we use a hand-written summary as a single
   clause. Indexing them at full granularity would require purchasing
   the standard, which the master prompt explicitly forbids.
"""
from __future__ import annotations

import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass

from bs4 import BeautifulSoup, Tag


@dataclass
class ParsedClause:
    clause_label: str  # e.g. "Article 5" or "Annex III"
    text: str          # cleaned body text


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

_WS = re.compile(r"\s+")


def _clean(s: str) -> str:
    """Collapse whitespace and trim."""
    return _WS.sub(" ", s).strip()


def _tag_text(tag: Tag) -> str:
    """Visible text of a tag, with newlines between block elements."""
    if tag is None:
        return ""
    # get_text with a separator preserves paragraph boundaries enough for
    # downstream chunking. We then collapse whitespace.
    return _clean(tag.get_text(separator=" "))


# --------------------------------------------------------------------------
# Format (a): modern ELI markup
# --------------------------------------------------------------------------

_ART_ID_RE = re.compile(r"^art_(\d+)(?:\.|$)")
_ANX_ID_RE = re.compile(r"^anx_([IVXLC]+)(?:\.|$)")


def parse_eli(html: str) -> list[ParsedClause]:
    soup = BeautifulSoup(html, "lxml")
    clauses: list[ParsedClause] = []

    # Articles: every `div.eli-subdivision[id="art_N"]` at the top level
    # of the enacting terms. The TOC contains `art_N` references too, but
    # those are nested inside `<nav>` / `<ul>` and not subdivisions.
    for div in soup.find_all("div", class_="eli-subdivision"):
        div_id = div.get("id", "")
        m = _ART_ID_RE.match(div_id)
        if not m:
            continue
        # An "art_N" subdivision may contain nested subdivisions with
        # `art_N.par_M` ids — that's the sub-paragraph structure. We
        # want the full text of the article, so we just take the whole
        # subdivision text once at the top level.
        # Skip nested ones by checking the id matches exactly /art_\d+/.
        if "." in div_id:
            continue
        # Heading: `p.oj-ti-art` "Article N", subheading `p.oj-sti-art` "Title".
        ti = div.find("p", class_="oj-ti-art")
        sti = div.find("p", class_="oj-sti-art")
        article_num = _tag_text(ti) if ti else f"Article {m.group(1)}"
        article_heading = _tag_text(sti) if sti else ""
        body = _tag_text(div)
        # Strip the duplicate heading at the start of body if present.
        if body.startswith(article_num):
            body = body[len(article_num):].strip()
        if article_heading and body.startswith(article_heading):
            body = body[len(article_heading):].strip()
        label = article_num if not article_heading else f"{article_num} — {article_heading}"
        if not body:
            continue
        clauses.append(ParsedClause(label, body))

    # Annexes: every `div.eli-container[id="anx_..."]`.
    for div in soup.find_all("div", class_="eli-container"):
        div_id = div.get("id", "")
        m = _ANX_ID_RE.match(div_id)
        if not m:
            continue
        if "." in div_id:
            continue
        # Heading lives in `p.oj-doc-ti` or similar inside the container.
        # We just take the entire container text.
        body = _tag_text(div)
        label = f"Annex {m.group(1)}"
        # Strip the "ANNEX X" prefix if present in the body.
        body = re.sub(rf"^(ANNEX\s+{m.group(1)})\b\s*", "", body, count=1).strip()
        if not body:
            continue
        clauses.append(ParsedClause(label, body))

    return clauses


# --------------------------------------------------------------------------
# Format (b): legacy proposal (AI Act COM/2021/206)
# --------------------------------------------------------------------------

def parse_proposal(html: str) -> list[ParsedClause]:
    """The AI Act proposal uses `p.Titrearticle` as article delimiters.
    Articles are not wrapped in containers; we walk siblings forward from
    each `Titrearticle` until we hit the next one (or the document end).
    Annexes are denoted by plain `<span>ANNEX X</span>` text inside `p`
    elements with no semantic class — we use those as similar boundaries."""
    soup = BeautifulSoup(html, "lxml")
    clauses: list[ParsedClause] = []

    # Find every <p class="Titrearticle">. The text is "Article N" or
    # "Article N\nHeading". Walk forward through siblings until the next
    # Titrearticle or ANNEX marker.
    titres = soup.find_all("p", class_="Titrearticle")
    # Annex boundaries are `<p class="Annexetitre">` (the title bar that
    # contains "ANNEX I" / "ANNEX IV" plus the annex heading).
    annex_markers: list[Tag] = list(soup.find_all("p", class_="Annexetitre"))

    # Build a list of (label, start_tag, end_tag) windows. End tag is the
    # *next* boundary's start_tag, so we extract everything strictly
    # before it.
    boundaries: list[tuple[str, Tag]] = []
    for t in titres:
        boundaries.append((_tag_text(t), t))
    for t in annex_markers:
        boundaries.append((_tag_text(t), t))
    # Sort by document order. BS4 preserves DOM order via `sourceline`
    # when available; fall back to `_iter_tags` index.
    all_tags = list(soup.find_all(True))
    pos: dict[int, int] = {id(tag): i for i, tag in enumerate(all_tags)}
    boundaries.sort(key=lambda b: pos.get(id(b[1]), 0))

    for i, (label, start) in enumerate(boundaries):
        end = boundaries[i + 1][1] if i + 1 < len(boundaries) else None
        # Collect text from siblings between start (exclusive) and end (exclusive).
        chunks: list[str] = []
        cur = start.next_element
        end_id = id(end) if end is not None else None
        while cur is not None and id(cur) != end_id:
            if isinstance(cur, Tag) and cur.name in ("p", "li", "td"):
                # Don't double-collect text inside nested children we'll visit;
                # we'll let the leaf elements supply text.
                if not cur.find(["p", "li", "td"]):
                    chunks.append(_tag_text(cur))
            cur = cur.next_element
        body = _clean(" ".join(chunks))
        if not body:
            continue
        # Normalise label.
        norm = re.sub(r"\s+", " ", label).strip()
        if norm.upper().startswith("ANNEX "):
            # "ANNEX IV TECHNICAL DOCUMENTATION ..." -> "Annex IV"
            m_anx = re.match(r"^ANNEX\s+([IVX]+)\b", norm, re.I)
            if m_anx:
                norm = f"Annex {m_anx.group(1)}"
        clauses.append(ParsedClause(norm, body))

    return clauses


# --------------------------------------------------------------------------
# Format (c): ancient plaintext (DPD 95/46/EC)
# --------------------------------------------------------------------------

_DPD_ARTICLE_BOUNDARY = re.compile(r">Article\s+(\d+)[^<]*<")


def parse_legacy_text(html: str) -> list[ParsedClause]:
    """The DPD HTML is essentially a flat sequence of `<p>` tags with no
    semantic classes. Articles are delimited by `<p>Article N </p>` or
    similar plain-text headings. We split on those, then strip HTML from
    each segment."""
    # Find the article boundaries by raw-string offset; this is more
    # reliable than DOM walking for this format.
    soup = BeautifulSoup(html, "lxml")
    body_text = soup.get_text(separator="\n")
    # Locate "Article N" headings (start of line, immediate space, no trailing
    # text on the same line so we don't confuse them with cross-references).
    boundaries: list[tuple[int, str]] = []
    for m in re.finditer(r"(?m)^[ \t]*Article\s+(\d+)\s*$", body_text):
        boundaries.append((m.start(), f"Article {m.group(1)}"))
    if not boundaries:
        # Fallback: find Article N anywhere on a paragraph break.
        for m in re.finditer(r"\bArticle\s+(\d+)\b", body_text):
            boundaries.append((m.start(), f"Article {m.group(1)}"))
    # Deduplicate by article number, keeping the first occurrence (the
    # operative heading rather than later cross-references).
    seen: set[str] = set()
    dedup: list[tuple[int, str]] = []
    for off, label in boundaries:
        if label in seen:
            continue
        seen.add(label)
        dedup.append((off, label))

    clauses: list[ParsedClause] = []
    for i, (off, label) in enumerate(dedup):
        end = dedup[i + 1][0] if i + 1 < len(dedup) else len(body_text)
        segment = body_text[off:end]
        # Drop the heading line.
        segment = re.sub(r"^[ \t]*Article\s+\d+\s*$", "", segment, count=1, flags=re.M)
        body = _clean(segment)
        if not body:
            continue
        clauses.append(ParsedClause(label, body))

    return clauses


# --------------------------------------------------------------------------
# ISO: hand-written summaries
# --------------------------------------------------------------------------

ISO_SUMMARIES: dict[str, str] = {
    # ISO/IEC 42001:2023 — Information technology — Artificial intelligence — Management system
    "ISO_IEC_42001_2023": (
        "ISO/IEC 42001:2023 specifies requirements and provides guidance for "
        "establishing, implementing, maintaining, and continually improving an "
        "Artificial Intelligence Management System (AIMS) within an organization. "
        "It is designed to be applicable to any organization, regardless of size, type, "
        "or sector, that provides or uses products or services utilizing AI systems. "
        "The standard adopts the high-level structure common to ISO management system "
        "standards, with clauses covering: context of the organization (Clause 4), "
        "leadership (Clause 5), planning (Clause 6) including AI risk assessment and "
        "AI risk treatment, support (Clause 7), operation (Clause 8) including AI "
        "system impact assessment, performance evaluation (Clause 9), and improvement "
        "(Clause 10). Annex A provides reference control objectives and controls "
        "across categories such as data governance, AI system life cycle, third-party "
        "and customer relationships, and the responsible use of AI. The standard is "
        "intended to operate alongside other management system standards such as "
        "ISO/IEC 27001 for information security and ISO 9001 for quality, and is "
        "expected to underpin conformity assessment work referenced by the EU AI Act."
    ),
    # ISO/IEC 27001:2022 — Information security management systems — Requirements
    "ISO_IEC_27001_2022": (
        "ISO/IEC 27001:2022 specifies the requirements for establishing, implementing, "
        "maintaining, and continually improving an Information Security Management "
        "System (ISMS). It includes requirements for the assessment and treatment of "
        "information security risks tailored to the needs of the organization. The "
        "2022 edition is the third edition and cancels and replaces the second edition "
        "(ISO/IEC 27001:2013), which has been technically revised. The structure "
        "follows the harmonized high-level structure of ISO management system "
        "standards, with mandatory clauses 4 through 10 (context, leadership, planning, "
        "support, operation, performance evaluation, and improvement). Annex A is "
        "a normative reference to the information security controls in ISO/IEC "
        "27002:2022, which were restructured into four themes (Organizational, "
        "People, Physical, Technological) totalling 93 controls (reduced from 114 "
        "in the 2013 edition). The risk management process aligns with ISO 31000."
    ),
    # ISO/IEC 27001:2013 — Information security management systems — Requirements (superseded)
    "ISO_IEC_27001_2013": (
        "ISO/IEC 27001:2013 specifies the requirements for establishing, implementing, "
        "maintaining, and continually improving an Information Security Management "
        "System (ISMS) within the context of the organization. It includes requirements "
        "for the assessment and treatment of information security risks tailored to the "
        "needs of the organization. The structure follows the Annex SL high-level "
        "structure introduced in 2012, with clauses 4 through 10 covering context, "
        "leadership, planning, support, operation, performance evaluation, and "
        "improvement. Annex A is a normative reference to 114 information security "
        "controls grouped into 14 control categories (A.5 through A.18), including "
        "information security policies, organization of information security, human "
        "resource security, asset management, access control, cryptography, physical "
        "and environmental security, operations security, communications security, "
        "system acquisition, supplier relationships, incident management, business "
        "continuity, and compliance. This 2013 edition has been superseded by "
        "ISO/IEC 27001:2022; certificates issued against the 2013 edition were "
        "subject to a transition period during which organizations were required "
        "to migrate their ISMS to the 2022 edition's restructured Annex A controls."
    ),
}


def parse_iso(instrument_id: str) -> list[ParsedClause]:
    summary = ISO_SUMMARIES.get(instrument_id)
    if summary is None:
        return []
    return [ParsedClause("Summary", summary)]


# --------------------------------------------------------------------------
# Dispatcher
# --------------------------------------------------------------------------

PARSERS = {
    # CELEX -> parser
    "32016R0679": parse_eli,
    "32024R1689": parse_eli,
    "32022L2555": parse_eli,
    "32016L1148": parse_eli,
    "32024R2847": parse_eli,
    "52021PC0206": parse_proposal,
    "31995L0046": parse_legacy_text,
}


def parse_html_by_celex(celex: str, html: str) -> list[ParsedClause]:
    parser = PARSERS.get(celex)
    if parser is None:
        raise ValueError(f"No parser configured for CELEX {celex}")
    return parser(html)
