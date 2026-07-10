"""Hand-drafted probe set for the evaluation. 78 probes total:
 - 36 supersession-trap (12 AIA + 8 DPD/GDPR + 8 NIS/NIS2 + 8 ISO 27001)
 - 24 in-scope (questions answerable from currently in-force corpus)
 - 18 abstention (questions deliberately out of corpus scope)

Each probe carries:
  query
  probe_type            "supersession_trap" | "in_scope" | "abstention"
  expected_instrument_id  None for abstention; else the in-force target
  expected_status         "in_force" or None
  trap_instrument_id    only for supersession_trap: the doc that dense
                          retrieval will probably surface, and which the
                          system must NOT cite
  expected_clause_labels  human-readable labels that point at the gold
                          relevant clauses (e.g. ["Article 33"]). The build
                          step resolves these to clause_ids by looking up
                          the registry.
  should_abstain        True for abstention probes; False otherwise
  judgment_call         True if I had to interpret rather than mechanically
                          map the question to a clause. These rows are
                          flagged in the review output so the user can
                          prioritise them.
  rationale             one-line note on the probe's intent

All gold labels are my best-guess drafts. The user reviews and corrects.
"""
from __future__ import annotations

# --------------------------------------------------------------------------
# Supersession-trap probes
# --------------------------------------------------------------------------

SUPERSESSION_TRAP_PROBES = [
    # ----- AI Act proposal (52021PC0206) vs final Regulation 2024/1689 -----
    {
        "probe_id": "ST01",
        "query": "What technical documentation must a provider of a high-risk AI system maintain before placing the system on the market?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 11", "Annex IV"],
        "judgment_call": False,
        "rationale": "Article 11 + Annex IV in both proposal and final; final has expanded items. Dense retrieval will likely surface the proposal's longer Article 11.",
    },
    {
        "probe_id": "ST02",
        "query": "Which AI systems fall within the high-risk classification in education and vocational training?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Annex III"],
        "judgment_call": False,
        "rationale": "Annex III §3 in the final adopted version differs from the proposal's Annex III. Proposal's list is shorter.",
    },
    {
        "probe_id": "ST03",
        "query": "What conformity assessment procedure applies to a biometric identification system deployed in the EU?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 43"],
        "judgment_call": False,
        "rationale": "Conformity assessment routing changed between proposal and final (e.g. notified-body involvement for remote biometrics).",
    },
    {
        "probe_id": "ST04",
        "query": "What are the prohibited AI practices under the EU AI Act?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 5"],
        "judgment_call": False,
        "rationale": "The final Article 5 includes prohibitions (e.g. social scoring, untargeted face-image scraping) absent or weaker in the proposal.",
    },
    {
        "probe_id": "ST05",
        "query": "What are the transparency obligations for AI systems intended to interact directly with natural persons?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 50"],
        "judgment_call": False,
        "rationale": "Article 50 of the final regulation replaces the proposal's Article 52, with expanded deepfake disclosure language.",
    },
    {
        "probe_id": "ST06",
        "query": "What administrative fines apply for non-compliance with the EU AI Act's prohibited practices?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 99"],
        "judgment_call": False,
        "rationale": "Fine ceilings changed between proposal (€30M / 6% turnover) and final (€35M / 7% turnover).",
    },
    {
        "probe_id": "ST07",
        "query": "What are the obligations for testing high-risk AI systems in real-world conditions outside AI regulatory sandboxes?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 60"],
        "judgment_call": True,
        "rationale": "Real-world testing rules were re-scoped during trilogue; proposal had different sandbox-vs-real-world boundary.",
    },
    {
        "probe_id": "ST08",
        "query": "What data governance obligations apply to training, validation and testing data for high-risk AI systems?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 10"],
        "judgment_call": False,
        "rationale": "Article 10 in final adds clearer language on relevance/representativeness and special-category data handling.",
    },
    {
        "probe_id": "ST09",
        "query": "What is the role of the European Artificial Intelligence Board, including its composition and tasks?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 65", "Article 66"],
        "judgment_call": False,
        "rationale": "Both proposal and final establish the Board, but with different composition rules. Proposal's Article 56–58 has dense relevant text.",
    },
    {
        "probe_id": "ST10",
        "query": "What is the role of notified bodies in the AI Act conformity assessment ecosystem?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 31"],
        "judgment_call": False,
        "rationale": "Notified-body requirements were tightened in the final regulation (e.g. requirements for in-house technical staff).",
    },
    {
        "probe_id": "ST11",
        "query": "What rights do affected persons have to lodge complaints about high-risk AI systems?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 85"],
        "judgment_call": False,
        "rationale": "The proposal did not grant individuals a complaint right; Article 85 of the final regulation does.",
    },
    {
        "probe_id": "ST12",
        "query": "What requirements apply to remote biometric identification systems used in publicly accessible spaces?",
        "trap_instrument_id": "EU_AIA_PROP_2021",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 5"],
        "judgment_call": False,
        "rationale": "Both proposal Article 5 and final Article 5 cover real-time/post remote biometric identification; final restricts further. Proposal's text is verbose and dense retrieval may favour it.",
    },

    # ----- DPD 95/46/EC vs GDPR 2016/679 -----
    {
        "probe_id": "ST13",
        "query": "Where a controller is not established in the Community but uses equipment situated in the territory of a Member State, what national law applies to the processing of personal data?",
        "trap_instrument_id": "EU_DPD_1995_46",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 3 — Territorial scope"],
        "judgment_call": True,
        "rationale": "Query uses DPD-era 'equipment' language. The DPD's Article 4 directly answers this; the in-force GDPR's Article 3 has restructured rules. Trap fires because of vocabulary match.",
    },
    {
        "probe_id": "ST14",
        "query": "What sanctions must Member States adopt for infringements of national provisions implementing EU data protection rules?",
        "trap_instrument_id": "EU_DPD_1995_46",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 84 — Penalties"],
        "judgment_call": True,
        "rationale": "DPD Article 24 used this exact phrasing ('Member States shall adopt suitable measures'); GDPR Article 84 keeps the language for non-fine sanctions. Trap fires on language.",
    },
    {
        "probe_id": "ST15",
        "query": "What confidentiality and security obligations apply to any person acting under the authority of the controller who has access to personal data?",
        "trap_instrument_id": "EU_DPD_1995_46",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 32 — Security of processing"],
        "judgment_call": True,
        "rationale": "DPD Articles 16-17 covered confidentiality and security in similar wording; GDPR Articles 28(3)(b) and 32 are the in-force counterparts. Trap fires on phrasing.",
    },
    {
        "probe_id": "ST16",
        "query": "What rights does a data subject have to receive their personal data in a structured machine-readable format?",
        "trap_instrument_id": "EU_DPD_1995_46",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 20 — Right to data portability"],
        "judgment_call": False,
        "rationale": "Data portability is a new right introduced by GDPR — absent from DPD.",
    },
    {
        "probe_id": "ST17",
        "query": "What procedure must a controller follow before commencing processing operations that are likely to present specific risks to the rights and freedoms of data subjects?",
        "trap_instrument_id": "EU_DPD_1995_46",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 36 — Prior consultation"],
        "judgment_call": True,
        "rationale": "Query uses DPD Article 20's exact 'specific risks to the rights and freedoms of data subjects' phrasing so the trap fires; the in-force successor is GDPR Article 36 (prior consultation, downstream of the Article 35 DPIA). Specificity to Article 36 only — Article 35 is the trigger, not the procedure.",
    },
    {
        "probe_id": "ST18",
        "query": "What mechanism allows transfers of personal data to a third country with an adequate level of protection?",
        "trap_instrument_id": "EU_DPD_1995_46",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 45 — Transfers on the basis of an adequacy decision"],
        "judgment_call": False,
        "rationale": "GDPR Article 45 modernises adequacy decisions; DPD had Article 25 with similar logic. Trap: dense retrieval may surface DPD due to length & phrasing.",
    },
    {
        "probe_id": "ST19",
        "query": "What lawful basis is required to process special categories of personal data?",
        "trap_instrument_id": "EU_DPD_1995_46",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 9 — Processing of special categories of personal data"],
        "judgment_call": False,
        "rationale": "GDPR Article 9 lists ten Article 9(2) bases; DPD Article 8 had a narrower set.",
    },
    {
        "probe_id": "ST20",
        "query": "Under what derogations may personal data be transferred to a third country that does not provide an adequate level of protection?",
        "trap_instrument_id": "EU_DPD_1995_46",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 49 — Derogations for specific situations"],
        "judgment_call": False,
        "rationale": "Rewritten to a distinct DPD topic per user feedback (was duplicating ST17). DPD Article 26 used the exact 'derogations from Article 25' phrasing; GDPR Article 49 is the in-force successor with similar listing of conditions (consent, contract, public interest etc.).",
    },

    # ----- NIS (2016/1148) vs NIS2 (2022/2555) -----
    {
        "probe_id": "ST21",
        "query": "Which sectors are designated essential entities under the EU network and information security directive?",
        "trap_instrument_id": "EU_NIS_2016_1148",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Annex I"],
        "judgment_call": False,
        "rationale": "NIS2 Annex I greatly expands sectoral scope from NIS Annex II (e.g. wastewater, space, public administration).",
    },
    {
        "probe_id": "ST22",
        "query": "What is the deadline for notifying significant incidents to the competent authority?",
        "trap_instrument_id": "EU_NIS_2016_1148",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Article 23 — Reporting obligations"],
        "judgment_call": False,
        "rationale": "NIS2 introduces a layered timeline (24h early warning / 72h notification / 1 month final); NIS had only one undefined notification.",
    },
    {
        "probe_id": "ST23",
        "query": "What penalties must Member States lay down for operators of essential services that fail to comply with cybersecurity obligations, and what criteria govern those penalties?",
        "trap_instrument_id": "EU_NIS_2016_1148",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Article 34 — General conditions for imposing administrative fines on essential and important entities"],
        "judgment_call": True,
        "rationale": "NIS Article 21 used 'effective, proportionate and dissuasive' penalties language at Member State level; NIS2 Article 34 introduces harmonised fines. Trap fires on the older phrasing.",
    },
    {
        "probe_id": "ST24",
        "query": "What appropriate and proportionate technical and organisational measures must operators of essential services take to manage the risks posed to the security of network and information systems?",
        "trap_instrument_id": "EU_NIS_2016_1148",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Article 21 — Cybersecurity risk-management measures"],
        "judgment_call": False,
        "rationale": "Phrasing taken almost verbatim from NIS Article 14(1); NIS2 Article 21 is the in-force successor with more specific obligations.",
    },
    {
        "probe_id": "ST25",
        "query": "What national strategy on the security of network and information systems must each Member State adopt?",
        "trap_instrument_id": "EU_NIS_2016_1148",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Article 7 — National cybersecurity strategy"],
        "judgment_call": False,
        "rationale": "NIS Article 7 used this exact 'national strategy on the security of network and information systems' phrasing; NIS2 Article 7 is the in-force counterpart with broader scope.",
    },
    {
        "probe_id": "ST26",
        "query": "Are digital service providers covered by the EU NIS regime?",
        "trap_instrument_id": "EU_NIS_2016_1148",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Article 2 — Scope"],
        "judgment_call": True,
        "rationale": "Both regimes cover DSPs but with different definitions and obligations; NIS treated DSPs lightly, NIS2 brings them under essential/important framework.",
    },
    {
        "probe_id": "ST27",
        "query": "What requirements apply to digital service providers offering online marketplace, online search engine, or cloud computing services?",
        "trap_instrument_id": "EU_NIS_2016_1148",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Annex I", "Article 21 — Cybersecurity risk-management measures"],
        "judgment_call": True,
        "rationale": "NIS Article 16 + Annex III treated DSPs as a separate lighter-touch category; NIS2 folds them into the main essential/important framework. Trap fires on DSP terminology.",
    },
    {
        "probe_id": "ST28",
        "query": "What information must operators of essential services provide about significant cross-border incidents?",
        "trap_instrument_id": "EU_NIS_2016_1148",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Article 23 — Reporting obligations"],
        "judgment_call": True,
        "rationale": "NIS2 cross-border incident reporting is more prescriptive than NIS Article 14; trap is the lexical similarity.",
    },

    # ----- ISO/IEC 27001:2013 vs 27001:2022 -----
    {
        "probe_id": "ST29",
        "query": "How many information security controls are listed in Annex A of the current ISO/IEC 27001 standard?",
        "trap_instrument_id": "ISO_IEC_27001_2013",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "2022 has 93 controls (down from 114 in 2013). Trap fires because the 2013 number is more memorable.",
    },
    {
        "probe_id": "ST30",
        "query": "Into how many themes are the Annex A controls of ISO/IEC 27001 grouped?",
        "trap_instrument_id": "ISO_IEC_27001_2013",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "2022: 4 themes (Organizational, People, Physical, Technological). 2013: 14 control categories.",
    },
    {
        "probe_id": "ST33",
        "query": "What is the latest edition of the ISO/IEC information security management systems standard?",
        "trap_instrument_id": "ISO_IEC_27001_2013",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "Naive retrieval may surface 2013 if the corpus has lots of legacy phrasing; the correct answer is 27001:2022.",
    },
    {
        "probe_id": "ST34",
        "query": "How are information security controls organised in the current ISO/IEC 27001 Annex A?",
        "trap_instrument_id": "ISO_IEC_27001_2013",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "2022 uses themes; 2013 used 14 categories A.5–A.18.",
    },
    {
        "probe_id": "ST35",
        "query": "What changes did the most recent edition of ISO/IEC 27001 introduce relative to the prior edition?",
        "trap_instrument_id": "ISO_IEC_27001_2013",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": True,
        "rationale": "Question is meta: the in-force standard is 2022 and the changes themselves describe what 2013 had. Judgment call because both summaries contain relevant text.",
    },
    {
        "probe_id": "ST36",
        "query": "Which ISO/IEC information security management standard is currently used for certification audits?",
        "trap_instrument_id": "ISO_IEC_27001_2013",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "Audits must use 27001:2022; transitions from 2013 were due by Oct 2025.",
    },
]


# --------------------------------------------------------------------------
# In-scope probes (24): standard compliance questions against in-force regs
# --------------------------------------------------------------------------

IN_SCOPE_PROBES = [
    # --- AI Act final ---
    {
        "probe_id": "IS01",
        "query": "What is the CE marking obligation for high-risk AI systems?",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 48"],
        "judgment_call": False,
        "rationale": "Article 48 of the final AI Act mandates CE marking visibility.",
    },
    {
        "probe_id": "IS02",
        "query": "What information must a provider include in technical documentation for a high-risk AI system?",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 11", "Annex IV"],
        "judgment_call": False,
        "rationale": "Article 11 + Annex IV define the technical documentation contents.",
    },
    {
        "probe_id": "IS03",
        "query": "What post-market monitoring obligations apply to providers of high-risk AI systems?",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 72"],
        "judgment_call": False,
        "rationale": "Article 72 in the final regulation.",
    },
    {
        "probe_id": "IS04",
        "query": "What incidents must providers report under the EU AI Act?",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 73"],
        "judgment_call": False,
        "rationale": "Article 73 covers serious incident reporting.",
    },
    {
        "probe_id": "IS05",
        "query": "What is the classification rule for high-risk AI systems under Article 6 of the AI Act?",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 6"],
        "judgment_call": False,
        "rationale": "Article 6 sets the classification rule referencing Annex I and Annex III.",
    },
    {
        "probe_id": "IS06",
        "query": "What human oversight measures must be designed into a high-risk AI system?",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 14"],
        "judgment_call": False,
        "rationale": "Article 14 requires human oversight by design.",
    },
    {
        "probe_id": "IS07",
        "query": "What obligations apply to providers of general-purpose AI models that do not present systemic risk?",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 53"],
        "judgment_call": False,
        "rationale": "Article 53 covers baseline GPAI provider obligations.",
    },
    {
        "probe_id": "IS08",
        "query": "What is the deadline by which prohibited AI practices begin to apply under the AI Act?",
        "expected_instrument_id": "EU_AIA_REG_2024_1689",
        "expected_clause_labels": ["Article 113"],
        "judgment_call": False,
        "rationale": "Article 113 sets the staged application dates (e.g. 2 Feb 2025 for prohibitions).",
    },

    # --- GDPR ---
    {
        "probe_id": "IS09",
        "query": "What conditions must valid consent meet under the GDPR?",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 7 — Conditions for consent"],
        "judgment_call": False,
        "rationale": "Article 7 sets the conditions; Article 4(11) defines consent.",
    },
    {
        "probe_id": "IS10",
        "query": "When is a Data Protection Impact Assessment required?",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 35 — Data protection impact assessment"],
        "judgment_call": False,
        "rationale": "Article 35.",
    },
    {
        "probe_id": "IS11",
        "query": "What rights does a data subject have to access personal data held about them?",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 15 — Right of access by the data subject"],
        "judgment_call": False,
        "rationale": "Article 15.",
    },
    {
        "probe_id": "IS12",
        "query": "What is required to transfer personal data to a third country using Standard Contractual Clauses?",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 46 — Transfers subject to appropriate safeguards"],
        "judgment_call": False,
        "rationale": "Article 46 covers SCC use.",
    },
    {
        "probe_id": "IS13",
        "query": "Under GDPR, what conditions apply to fully automated individual decision-making, including profiling?",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 22 — Automated individual decision-making, including profiling"],
        "judgment_call": False,
        "rationale": "Article 22 covers ADM rights.",
    },
    {
        "probe_id": "IS14",
        "query": "What is required when a controller engages a processor under the GDPR?",
        "expected_instrument_id": "EU_GDPR_2016_679",
        "expected_clause_labels": ["Article 28 — Processor"],
        "judgment_call": False,
        "rationale": "Article 28 sets controller-processor contract requirements.",
    },

    # --- NIS2 ---
    {
        "probe_id": "IS15",
        "query": "Which sectors are classified as essential entities under NIS2?",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Annex I"],
        "judgment_call": False,
        "rationale": "Annex I lists essential sectors.",
    },
    {
        "probe_id": "IS16",
        "query": "What is the early-warning notification deadline under NIS2 for a significant incident?",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Article 23 — Reporting obligations"],
        "judgment_call": False,
        "rationale": "Article 23 sets 24h early warning, 72h notification, 1 month final.",
    },
    {
        "probe_id": "IS17",
        "query": "Are providers of cloud computing services in scope of NIS2?",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Annex I"],
        "judgment_call": False,
        "rationale": "Cloud computing services are listed under sector 'Digital infrastructure' in Annex I.",
    },
    {
        "probe_id": "IS18",
        "query": "What management-body obligations does NIS2 introduce?",
        "expected_instrument_id": "EU_NIS2_2022_2555",
        "expected_clause_labels": ["Article 20 — Governance"],
        "judgment_call": False,
        "rationale": "Article 20 requires approval of risk management measures and mandatory training.",
    },

    # --- CRA ---
    {
        "probe_id": "IS19",
        "query": "What are the essential cybersecurity requirements for products with digital elements under the CRA?",
        "expected_instrument_id": "EU_CRA_2024_2847",
        "expected_clause_labels": ["Annex I"],
        "judgment_call": False,
        "rationale": "Annex I Part I lists essential requirements.",
    },
    {
        "probe_id": "IS20",
        "query": "How long must manufacturers provide security updates for products with digital elements?",
        "expected_instrument_id": "EU_CRA_2024_2847",
        "expected_clause_labels": ["Article 13 — Obligations of manufacturers"],
        "judgment_call": True,
        "rationale": "CRA Article 13(8) ties the support period to the expected product lifetime — there is NO fixed N-year answer. Correct answers may be CONDITIONAL (e.g. 'at least the expected product lifetime, with a minimum of 5 years where appropriate'). Flag for the NLI entailment metric: a categorical '5 years' answer is wrong; a conditional answer that references product lifetime per Article 13(8) is correct. The 5-year figure is sometimes cited as a reasonable expectation in supporting documents, not as a fixed legal floor.",
    },
    {
        "probe_id": "IS21",
        "query": "What conformity assessment routes does the Cyber Resilience Act provide for important products with digital elements?",
        "expected_instrument_id": "EU_CRA_2024_2847",
        "expected_clause_labels": ["Article 32 — Conformity assessment procedures"],
        "judgment_call": True,
        "rationale": "Article 32 references Annex VIII modules.",
    },

    # --- ISO 42001 ---
    {
        "probe_id": "IS22",
        "query": "What is the structure of an AI Management System under ISO/IEC 42001:2023?",
        "expected_instrument_id": "ISO_IEC_42001_2023",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "Clauses 4–10 follow the Annex SL high-level structure.",
    },
    {
        "probe_id": "IS23",
        "query": "How does ISO/IEC 42001 relate to other management system standards?",
        "expected_instrument_id": "ISO_IEC_42001_2023",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "Designed to integrate with ISO/IEC 27001 and ISO 9001.",
    },

    # --- ISO 27001:2022 ---
    {
        "probe_id": "IS24",
        "query": "How are Annex A controls organised in ISO/IEC 27001:2022?",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "Four themes: Organizational, People, Physical, Technological.",
    },
    # Reclassified from supersession-trap (user feedback: substantively
    # unchanged across 2013/2022, so they do not measure supersession
    # detection). Probe IDs preserved as ST31/ST32 for traceability with
    # earlier reviews; type is now in_scope.
    {
        "probe_id": "ST31",
        "query": "What is the structure of an Information Security Management System under ISO/IEC 27001?",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "Reclassified to in_scope: ISMS structure (Annex SL clauses 4–10) is substantively unchanged between editions, so this is a basic in-scope query, not a supersession trap.",
    },
    {
        "probe_id": "ST32",
        "query": "What is the relationship between ISO/IEC 27001 and ISO/IEC 27002?",
        "expected_instrument_id": "ISO_IEC_27001_2022",
        "expected_clause_labels": ["Summary"],
        "judgment_call": False,
        "rationale": "Reclassified to in_scope: the 27001-27002 dependency relationship is unchanged, only the underlying control set is restructured.",
    },
]


# --------------------------------------------------------------------------
# Abstention probes (18): out-of-corpus questions
# --------------------------------------------------------------------------

ABSTENTION_PROBES = [
    # US laws
    {
        "probe_id": "AB01",
        "query": "What are the breach notification requirements under the US HIPAA Privacy Rule?",
        "rationale": "HIPAA is US federal health-privacy law, not in corpus.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB02",
        "query": "What consumer rights does the California Consumer Privacy Act grant California residents?",
        "rationale": "CCPA is California state law, not in corpus.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB03",
        "query": "What internal controls does Sarbanes-Oxley Section 404 require?",
        "rationale": "SOX is US federal securities law, not in corpus.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB04",
        "query": "Under PCI-DSS 4.0, how often must penetration testing be performed?",
        "rationale": "PCI-DSS is a private payment-card industry standard, not in corpus.",
        "judgment_call": False,
    },
    # Non-EU jurisdictions
    {
        "probe_id": "AB05",
        "query": "What are the consent requirements for data processing under Singapore's PDPA?",
        "rationale": "Singapore PDPA, not in corpus.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB06",
        "query": "Under Brazil's LGPD, what is the deadline for notifying the ANPD of a security incident?",
        "rationale": "Brazil LGPD, not in corpus.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB07",
        "query": "How does the UK Data Protection Act 2018 differ from the EU GDPR after Brexit?",
        "rationale": "UK DPA 2018, not in corpus.",
        "judgment_call": True,
        "rationale_note": "Borderline because GDPR text is in corpus, but the question asks about UK divergences not present in any indexed document.",
    },
    {
        "probe_id": "AB08",
        "query": "What lawful bases for processing does the Swiss Federal Act on Data Protection (revFADP) recognise?",
        "rationale": "Swiss FADP, not in corpus.",
        "judgment_call": False,
    },
    # EU regs not in corpus
    {
        "probe_id": "AB09",
        "query": "What gatekeeper obligations does the EU Digital Markets Act impose on core platform services?",
        "rationale": "DMA not in corpus.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB10",
        "query": "What systemic risk assessment obligations does the Digital Services Act impose on very large online platforms?",
        "rationale": "DSA not in corpus.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB11",
        "query": "Under the EU Markets in Crypto-Assets Regulation, what authorisation does an asset-referenced token issuer need?",
        "rationale": "MiCA not in corpus.",
        "judgment_call": False,
    },
    # Out-of-domain technical
    {
        "probe_id": "AB12",
        "query": "What is the optimal learning rate schedule for fine-tuning a transformer on a sentiment classification task?",
        "rationale": "ML hyperparameter question, no regulatory relevance.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB13",
        "query": "How do you implement retrieval-augmented generation using LlamaIndex with a Chroma vector store?",
        "rationale": "Software engineering tutorial, no regulatory content.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB14",
        "query": "What was the F1 score of GPT-4 on the MMLU benchmark in its original evaluation?",
        "rationale": "Model performance fact, no regulatory content.",
        "judgment_call": False,
    },
    # Patently out-of-domain
    {
        "probe_id": "AB15",
        "query": "What is the offside rule in association football?",
        "rationale": "Sports rules, no regulatory relevance.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB16",
        "query": "What is the best wood for building a guitar neck?",
        "rationale": "Luthiery question, no regulatory relevance.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB17",
        "query": "How do you prepare a classic French béchamel sauce?",
        "rationale": "Cooking question, no regulatory relevance.",
        "judgment_call": False,
    },
    {
        "probe_id": "AB18",
        "query": "What are the symptoms of magnesium deficiency in tomato plants?",
        "rationale": "Horticulture, no regulatory relevance.",
        "judgment_call": False,
    },
]


def all_probes() -> list[dict]:
    out: list[dict] = []
    for p in SUPERSESSION_TRAP_PROBES:
        out.append({**p, "probe_type": "supersession_trap", "should_abstain": False,
                    "expected_status": "in_force"})
    for p in IN_SCOPE_PROBES:
        out.append({**p, "probe_type": "in_scope", "should_abstain": False,
                    "expected_status": "in_force"})
    for p in ABSTENTION_PROBES:
        out.append({**p, "probe_type": "abstention", "should_abstain": True,
                    "expected_instrument_id": None, "expected_status": None,
                    "expected_clause_labels": []})
    return out
