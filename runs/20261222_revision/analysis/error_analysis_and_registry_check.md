# Revision checks, 22 December 2026

## 1. Error analysis of unsupported assertions (run 20260512_042156_9f12c0, agentic_loop1)

The metric (evaluation/metrics/compliance.py) scores each sentence with cross-encoder/nli-deberta-v3-base
against the first 2,000 characters of the concatenated non-rejected chunks. 208 sentences were scored and
168 were labelled unsupported. In all 52 answers that were not abstentions, the retained text was longer
than 2,000 characters. A random sample of 20 unsupported sentences was drawn (random.seed(20260512)).
Raw data: error_analysis.json. Classification by Claude, to be checked by the authors.

| # | Probe | Category | Evidence |
|---|---|---|---|
| 1 | ST07 | Support beyond 2,000-character cut | "informed consent" / "Article 61" at characters 4,967 to 5,003 |
| 2 | ST10 | Entailed by one chunk scored alone | Article 34 chunk entails it |
| 3 | ST09 | Support beyond cut | "chaired", "secretariat" at 2,578 and 2,670 |
| 4 | ST15 | Not a factual claim (hedged quotation) | quoted text present at 1,727, sentence framed as a caveat |
| 5 | ST18 | Support beyond cut | "implementing act" at 2,121 |
| 6 | ST22 | Not a factual claim | "Specify which regime applies to your case." |
| 7 | ST28 | Support beyond cut | "72 hours" at 2,531, "indicators of compromise" at 2,824 |
| 8 | ST28 | Support beyond cut | "one month" at 3,014, "progress report" at 3,568 |
| 9 | ST35 | Entailed by one chunk scored alone | ISO/IEC 27001:2022 summary |
| 10 | IS04 | Support beyond cut | "Article 79(1)" at 6,207 |
| 11 | IS04 | Support beyond cut | "2017/745" at 3,530 |
| 12 | IS13 | Entailed by one chunk scored alone | GDPR Article 22 |
| 13 | IS17 | Reasonable inference from cited article | Article 26 lists cloud computing service providers (at 6,152) |
| 14 | IS17 | Support beyond cut | "cloud computing service providers" at 6,152, "main establishment" at 6,533 |
| 15 | IS18 | Entailed by one chunk scored alone | NIS2 Article 20 |
| 16 | IS20 | Support beyond cut | "10 years" at 24,296 |
| 17 | IS22 | Entailed by one chunk scored alone | ISO/IEC 42001 summary |
| 18 | IS22 | Long sentence combining supported facts | clause list present at 477 to 673 |
| 19 | IS21 | Support beyond cut | "Annex VIII" at 6,348 |
| 20 | ST31 | Long sentence combining supported facts | "93", "114", "four themes" at 784 to 882 |

Totals: support present in retained passages 15 (10 beyond the cut, 5 entailed by one chunk alone),
long combined sentences 2, inference 1, not factual claims 2, content from outside the passages 0.

False abstentions (answerable probes on which agentic_loop1 abstained): ST13, ST14, ST19, ST23, ST26, ST27,
IS02, IS07. In 7 of 8 no gold clause remained after rejection. In ST13 the gold clause remained.

## 2. Registry check against official sources (22 December 2026)

| Instrument | Registry | Official record | Result |
|---|---|---|---|
| EU_AIA_PROP_2021 | superseded by 2024/1689 | proposal COM(2021) 206, adopted as Regulation (EU) 2024/1689 | agrees |
| EU_AIA_REG_2024_1689 | in force, 2024-08-01 | entry into force 1 Aug 2024 (EUR-Lex). Amended by Regulation (EU) 2026/1744, in force 27 Jul 2026, after the run | agrees at run date |
| EU_GDPR_2016_679 | in force, 2018-05-25 | entry into force 24 May 2016, application 25 May 2018 | status agrees, date is application date |
| EU_DPD_1995_46 | repealed 2018-05-25, by GDPR | repealed with effect from 25 May 2018 (GDPR Art. 94) | agrees |
| EU_NIS2_2022_2555 | in force, 2023-01-16 | entry into force 16 Jan 2023 | agrees |
| EU_NIS_2016_1148 | repealed 2024-10-18, by NIS2 | repealed with effect from 18 Oct 2024 (NIS2 Art. 44) | agrees |
| EU_CRA_2024_2847 | in force, 2024-12-10 | entry into force 10 Dec 2024 | agrees |
| ISO_IEC_42001_2023 | in force, 2023-12-18 | published 18 Dec 2023 (IEC webstore) | agrees |
| ISO_IEC_27001_2022 | in force, 2022-10-25 | published 25 Oct 2022 | agrees |
| ISO_IEC_27001_2013 | superseded by 27001:2022, 2013-10-01 | published 25 Sep 2013, withdrawn 25 Oct 2022 | status agrees, date differs by 6 days |

Sources: EUR-Lex and European Parliament Legislative Observatory records, European Commission and ENISA
pages on NIS2 and the CRA, the ISO and IEC catalogues, and the EUR-Lex procedure page for 2025/0359(COD).
