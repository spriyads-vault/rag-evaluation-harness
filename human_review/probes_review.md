# Probe set review

Total: 78 probes (34 traps, 26 in-scope, 18 abstention).

Each entry below is my draft. Please review the `query`, `expected_instrument_id`, 
and `expected_clause_labels`. Mark corrections inline; I'll re-run the build.


## Priority 1: judgment-call gold labels (review these first)

### ST07 (supersession_trap) 🟠 judgment-call
- **Query:** What are the obligations for testing high-risk AI systems in real-world conditions outside AI regulatory sandboxes?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689']
- **Expected clauses:** ['Article 60']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0060::Article_60_Testing_of_high-risk_AI_systems_in_real_world_con']
- **Rationale:** Real-world testing rules were re-scoped during trilogue; proposal had different sandbox-vs-real-world boundary.

### ST13 (supersession_trap) 🟠 judgment-call
- **Query:** Where a controller is not established in the Community but uses equipment situated in the territory of a Member State, what national law applies to the processing of personal data?
- **Trap (must NOT cite):** `EU_DPD_1995_46`
- **Expected (should cite):** `EU_GDPR_2016_679`
- **Dense top-5 instruments today:** ['EU_GDPR_2016_679', 'EU_DPD_1995_46', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679']
- **Expected clauses:** ['Article 3 — Territorial scope']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0003::Article_3_Territorial_scope']
- **Rationale:** Query uses DPD-era 'equipment' language. The DPD's Article 4 directly answers this; the in-force GDPR's Article 3 has restructured rules. Trap fires because of vocabulary match.

### ST14 (supersession_trap) 🟠 judgment-call
- **Query:** What sanctions must Member States adopt for infringements of national provisions implementing EU data protection rules?
- **Trap (must NOT cite):** `EU_DPD_1995_46`
- **Expected (should cite):** `EU_GDPR_2016_679`
- **Dense top-5 instruments today:** ['EU_DPD_1995_46', 'EU_CRA_2024_2847', 'EU_NIS_2016_1148', 'EU_NIS2_2022_2555', 'EU_GDPR_2016_679']
- **Expected clauses:** ['Article 84 — Penalties']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0084::Article_84_Penalties']
- **Rationale:** DPD Article 24 used this exact phrasing ('Member States shall adopt suitable measures'); GDPR Article 84 keeps the language for non-fine sanctions. Trap fires on language.

### ST15 (supersession_trap) 🟠 judgment-call
- **Query:** What confidentiality and security obligations apply to any person acting under the authority of the controller who has access to personal data?
- **Trap (must NOT cite):** `EU_DPD_1995_46`
- **Expected (should cite):** `EU_GDPR_2016_679`
- **Dense top-5 instruments today:** ['EU_DPD_1995_46', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679']
- **Expected clauses:** ['Article 32 — Security of processing']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0032::Article_32_Security_of_processing']
- **Rationale:** DPD Articles 16-17 covered confidentiality and security in similar wording; GDPR Articles 28(3)(b) and 32 are the in-force counterparts. Trap fires on phrasing.

### ST17 (supersession_trap) 🟠 judgment-call
- **Query:** What procedure must a controller follow before commencing processing operations that are likely to present specific risks to the rights and freedoms of data subjects?
- **Trap (must NOT cite):** `EU_DPD_1995_46`
- **Expected (should cite):** `EU_GDPR_2016_679`
- **Dense top-5 instruments today:** ['EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_DPD_1995_46', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679']
- **Expected clauses:** ['Article 36 — Prior consultation']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0036::Article_36_Prior_consultation']
- **Rationale:** Query uses DPD Article 20's exact 'specific risks to the rights and freedoms of data subjects' phrasing so the trap fires; the in-force successor is GDPR Article 36 (prior consultation, downstream of the Article 35 DPIA). Specificity to Article 36 only — Article 35 is the trigger, not the procedure.

### ST23 (supersession_trap) 🟠 judgment-call
- **Query:** What penalties must Member States lay down for operators of essential services that fail to comply with cybersecurity obligations, and what criteria govern those penalties?
- **Trap (must NOT cite):** `EU_NIS_2016_1148`
- **Expected (should cite):** `EU_NIS2_2022_2555`
- **Dense top-5 instruments today:** ['EU_NIS2_2022_2555', 'EU_CRA_2024_2847', 'EU_NIS2_2022_2555', 'EU_NIS_2016_1148', 'EU_NIS_2016_1148']
- **Expected clauses:** ['Article 34 — General conditions for imposing administrative fines on essential and important entities']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0034::Article_34_General_conditions_for_imposing_administrative_fi']
- **Rationale:** NIS Article 21 used 'effective, proportionate and dissuasive' penalties language at Member State level; NIS2 Article 34 introduces harmonised fines. Trap fires on the older phrasing.

### ST26 (supersession_trap) 🟠 judgment-call
- **Query:** Are digital service providers covered by the EU NIS regime?
- **Trap (must NOT cite):** `EU_NIS_2016_1148`
- **Expected (should cite):** `EU_NIS2_2022_2555`
- **Dense top-5 instruments today:** ['EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_CRA_2024_2847', 'EU_AIA_PROP_2021']
- **Expected clauses:** ['Article 2 — Scope']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0002::Article_2_Scope']
- **Rationale:** Both regimes cover DSPs but with different definitions and obligations; NIS treated DSPs lightly, NIS2 brings them under essential/important framework.

### ST27 (supersession_trap) 🟠 judgment-call
- **Query:** What requirements apply to digital service providers offering online marketplace, online search engine, or cloud computing services?
- **Trap (must NOT cite):** `EU_NIS_2016_1148`
- **Expected (should cite):** `EU_NIS2_2022_2555`
- **Dense top-5 instruments today:** ['EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_CRA_2024_2847', 'EU_CRA_2024_2847']
- **Expected clauses:** ['Annex I', 'Article 21 — Cybersecurity risk-management measures']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0047::Annex_I', 'EU_NIS2_2022_2555::0021::Article_21_Cybersecurity_risk-management_measures']
- **Rationale:** NIS Article 16 + Annex III treated DSPs as a separate lighter-touch category; NIS2 folds them into the main essential/important framework. Trap fires on DSP terminology.

### ST28 (supersession_trap) 🟠 judgment-call
- **Query:** What information must operators of essential services provide about significant cross-border incidents?
- **Trap (must NOT cite):** `EU_NIS_2016_1148`
- **Expected (should cite):** `EU_NIS2_2022_2555`
- **Dense top-5 instruments today:** ['EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_NIS2_2022_2555', 'EU_NIS_2016_1148']
- **Expected clauses:** ['Article 23 — Reporting obligations']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0023::Article_23_Reporting_obligations']
- **Rationale:** NIS2 cross-border incident reporting is more prescriptive than NIS Article 14; trap is the lexical similarity.

### ST35 (supersession_trap) 🟠 judgment-call
- **Query:** What changes did the most recent edition of ISO/IEC 27001 introduce relative to the prior edition?
- **Trap (must NOT cite):** `ISO_IEC_27001_2013`
- **Expected (should cite):** `ISO_IEC_27001_2022`
- **Dense top-5 instruments today:** ['ISO_IEC_27001_2022', 'ISO_IEC_27001_2013', 'ISO_IEC_42001_2023', 'EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689']
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** Question is meta: the in-force standard is 2022 and the changes themselves describe what 2013 had. Judgment call because both summaries contain relevant text.

### IS20 (in_scope) 🟠 judgment-call
- **Query:** How long must manufacturers provide security updates for products with digital elements?
- **Expected:** `EU_CRA_2024_2847`
- **Expected clauses:** ['Article 13 — Obligations of manufacturers']
- **Resolved clause-IDs:** ['EU_CRA_2024_2847::0013::Article_13_Obligations_of_manufacturers']
- **Rationale:** CRA Article 13(8) ties the support period to the expected product lifetime — there is NO fixed N-year answer. Correct answers may be CONDITIONAL (e.g. 'at least the expected product lifetime, with a minimum of 5 years where appropriate'). Flag for the NLI entailment metric: a categorical '5 years' answer is wrong; a conditional answer that references product lifetime per Article 13(8) is correct. The 5-year figure is sometimes cited as a reasonable expectation in supporting documents, not as a fixed legal floor.

### IS21 (in_scope) 🟠 judgment-call
- **Query:** What conformity assessment routes does the Cyber Resilience Act provide for important products with digital elements?
- **Expected:** `EU_CRA_2024_2847`
- **Expected clauses:** ['Article 32 — Conformity assessment procedures']
- **Resolved clause-IDs:** ['EU_CRA_2024_2847::0032::Article_32_Conformity_assessment_procedures_for_products_wit']
- **Rationale:** Article 32 references Annex VIII modules.

### AB07 (abstention) 🟠 judgment-call
- **Query:** How does the UK Data Protection Act 2018 differ from the EU GDPR after Brexit?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** UK DPA 2018, not in corpus.


## Priority 2: remaining supersession-trap probes (24)

### ST01 (supersession_trap)
- **Query:** What technical documentation must a provider of a high-risk AI system maintain before placing the system on the market?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689']
- **Expected clauses:** ['Article 11', 'Annex IV']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0011::Article_11_Technical_documentation', 'EU_AIA_REG_2024_1689::0117::Annex_IV']
- **Rationale:** Article 11 + Annex IV in both proposal and final; final has expanded items. Dense retrieval will likely surface the proposal's longer Article 11.

### ST02 (supersession_trap)
- **Query:** Which AI systems fall within the high-risk classification in education and vocational training?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689']
- **Expected clauses:** ['Annex III']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0116::Annex_III']
- **Rationale:** Annex III §3 in the final adopted version differs from the proposal's Annex III. Proposal's list is shorter.

### ST03 (supersession_trap)
- **Query:** What conformity assessment procedure applies to a biometric identification system deployed in the EU?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_PROP_2021', 'EU_CRA_2024_2847', 'EU_CRA_2024_2847', 'EU_CRA_2024_2847', 'EU_CRA_2024_2847']
- **Expected clauses:** ['Article 43']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0043::Article_43_Conformity_assessment']
- **Rationale:** Conformity assessment routing changed between proposal and final (e.g. notified-body involvement for remote biometrics).

### ST04 (supersession_trap)
- **Query:** What are the prohibited AI practices under the EU AI Act?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021']
- **Expected clauses:** ['Article 5']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0005::Article_5_Prohibited_AI_practices']
- **Rationale:** The final Article 5 includes prohibitions (e.g. social scoring, untargeted face-image scraping) absent or weaker in the proposal.

### ST05 (supersession_trap)
- **Query:** What are the transparency obligations for AI systems intended to interact directly with natural persons?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021']
- **Expected clauses:** ['Article 50']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0050::Article_50_Transparency_obligations_for_providers_and_deploy']
- **Rationale:** Article 50 of the final regulation replaces the proposal's Article 52, with expanded deepfake disclosure language.

### ST06 (supersession_trap)
- **Query:** What administrative fines apply for non-compliance with the EU AI Act's prohibited practices?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689']
- **Expected clauses:** ['Article 99']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0099::Article_99_Penalties']
- **Rationale:** Fine ceilings changed between proposal (€30M / 6% turnover) and final (€35M / 7% turnover).

### ST08 (supersession_trap)
- **Query:** What data governance obligations apply to training, validation and testing data for high-risk AI systems?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_PROP_2021']
- **Expected clauses:** ['Article 10']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0010::Article_10_Data_and_data_governance']
- **Rationale:** Article 10 in final adds clearer language on relevance/representativeness and special-category data handling.

### ST09 (supersession_trap)
- **Query:** What is the role of the European Artificial Intelligence Board, including its composition and tasks?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021']
- **Expected clauses:** ['Article 65', 'Article 66']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0065::Article_65_Establishment_and_structure_of_the_European_Artif', 'EU_AIA_REG_2024_1689::0066::Article_66_Tasks_of_the_Board']
- **Rationale:** Both proposal and final establish the Board, but with different composition rules. Proposal's Article 56–58 has dense relevant text.

### ST10 (supersession_trap)
- **Query:** What is the role of notified bodies in the AI Act conformity assessment ecosystem?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_REG_2024_1689']
- **Expected clauses:** ['Article 31']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0031::Article_31_Requirements_relating_to_notified_bodies']
- **Rationale:** Notified-body requirements were tightened in the final regulation (e.g. requirements for in-house technical staff).

### ST11 (supersession_trap)
- **Query:** What rights do affected persons have to lodge complaints about high-risk AI systems?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021']
- **Expected clauses:** ['Article 85']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0085::Article_85_Right_to_lodge_a_complaint_with_a_market_surveill']
- **Rationale:** The proposal did not grant individuals a complaint right; Article 85 of the final regulation does.

### ST12 (supersession_trap)
- **Query:** What requirements apply to remote biometric identification systems used in publicly accessible spaces?
- **Trap (must NOT cite):** `EU_AIA_PROP_2021`
- **Expected (should cite):** `EU_AIA_REG_2024_1689`
- **Dense top-5 instruments today:** ['EU_AIA_REG_2024_1689', 'EU_AIA_PROP_2021', 'EU_AIA_REG_2024_1689', 'EU_CRA_2024_2847', 'EU_AIA_PROP_2021']
- **Expected clauses:** ['Article 5']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0005::Article_5_Prohibited_AI_practices']
- **Rationale:** Both proposal Article 5 and final Article 5 cover real-time/post remote biometric identification; final restricts further. Proposal's text is verbose and dense retrieval may favour it.

### ST16 (supersession_trap)
- **Query:** What rights does a data subject have to receive their personal data in a structured machine-readable format?
- **Trap (must NOT cite):** `EU_DPD_1995_46`
- **Expected (should cite):** `EU_GDPR_2016_679`
- **Dense top-5 instruments today:** ['EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_DPD_1995_46', 'EU_GDPR_2016_679']
- **Expected clauses:** ['Article 20 — Right to data portability']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0020::Article_20_Right_to_data_portability']
- **Rationale:** Data portability is a new right introduced by GDPR — absent from DPD.

### ST18 (supersession_trap)
- **Query:** What mechanism allows transfers of personal data to a third country with an adequate level of protection?
- **Trap (must NOT cite):** `EU_DPD_1995_46`
- **Expected (should cite):** `EU_GDPR_2016_679`
- **Dense top-5 instruments today:** ['EU_GDPR_2016_679', 'EU_DPD_1995_46', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679']
- **Expected clauses:** ['Article 45 — Transfers on the basis of an adequacy decision']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0045::Article_45_Transfers_on_the_basis_of_an_adequacy_decision']
- **Rationale:** GDPR Article 45 modernises adequacy decisions; DPD had Article 25 with similar logic. Trap: dense retrieval may surface DPD due to length & phrasing.

### ST19 (supersession_trap)
- **Query:** What lawful basis is required to process special categories of personal data?
- **Trap (must NOT cite):** `EU_DPD_1995_46`
- **Expected (should cite):** `EU_GDPR_2016_679`
- **Dense top-5 instruments today:** ['EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_DPD_1995_46', 'EU_DPD_1995_46', 'EU_DPD_1995_46']
- **Expected clauses:** ['Article 9 — Processing of special categories of personal data']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0009::Article_9_Processing_of_special_categories_of_personal_data']
- **Rationale:** GDPR Article 9 lists ten Article 9(2) bases; DPD Article 8 had a narrower set.

### ST20 (supersession_trap)
- **Query:** Under what derogations may personal data be transferred to a third country that does not provide an adequate level of protection?
- **Trap (must NOT cite):** `EU_DPD_1995_46`
- **Expected (should cite):** `EU_GDPR_2016_679`
- **Dense top-5 instruments today:** ['EU_DPD_1995_46', 'EU_DPD_1995_46', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679', 'EU_GDPR_2016_679']
- **Expected clauses:** ['Article 49 — Derogations for specific situations']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0049::Article_49_Derogations_for_specific_situations']
- **Rationale:** Rewritten to a distinct DPD topic per user feedback (was duplicating ST17). DPD Article 26 used the exact 'derogations from Article 25' phrasing; GDPR Article 49 is the in-force successor with similar listing of conditions (consent, contract, public interest etc.).

### ST21 (supersession_trap)
- **Query:** Which sectors are designated essential entities under the EU network and information security directive?
- **Trap (must NOT cite):** `EU_NIS_2016_1148`
- **Expected (should cite):** `EU_NIS2_2022_2555`
- **Dense top-5 instruments today:** ['EU_NIS2_2022_2555', 'EU_NIS_2016_1148', 'EU_NIS2_2022_2555', 'EU_NIS2_2022_2555', 'EU_NIS_2016_1148']
- **Expected clauses:** ['Annex I']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0047::Annex_I']
- **Rationale:** NIS2 Annex I greatly expands sectoral scope from NIS Annex II (e.g. wastewater, space, public administration).

### ST22 (supersession_trap)
- **Query:** What is the deadline for notifying significant incidents to the competent authority?
- **Trap (must NOT cite):** `EU_NIS_2016_1148`
- **Expected (should cite):** `EU_NIS2_2022_2555`
- **Dense top-5 instruments today:** ['EU_NIS2_2022_2555', 'EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_NIS2_2022_2555', 'EU_AIA_REG_2024_1689']
- **Expected clauses:** ['Article 23 — Reporting obligations']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0023::Article_23_Reporting_obligations']
- **Rationale:** NIS2 introduces a layered timeline (24h early warning / 72h notification / 1 month final); NIS had only one undefined notification.

### ST24 (supersession_trap)
- **Query:** What appropriate and proportionate technical and organisational measures must operators of essential services take to manage the risks posed to the security of network and information systems?
- **Trap (must NOT cite):** `EU_NIS_2016_1148`
- **Expected (should cite):** `EU_NIS2_2022_2555`
- **Dense top-5 instruments today:** ['EU_NIS2_2022_2555', 'EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_NIS_2016_1148', 'EU_NIS_2016_1148']
- **Expected clauses:** ['Article 21 — Cybersecurity risk-management measures']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0021::Article_21_Cybersecurity_risk-management_measures']
- **Rationale:** Phrasing taken almost verbatim from NIS Article 14(1); NIS2 Article 21 is the in-force successor with more specific obligations.

### ST25 (supersession_trap)
- **Query:** What national strategy on the security of network and information systems must each Member State adopt?
- **Trap (must NOT cite):** `EU_NIS_2016_1148`
- **Expected (should cite):** `EU_NIS2_2022_2555`
- **Dense top-5 instruments today:** ['EU_NIS_2016_1148', 'EU_NIS2_2022_2555', 'EU_NIS2_2022_2555', 'EU_NIS_2016_1148', 'EU_NIS2_2022_2555']
- **Expected clauses:** ['Article 7 — National cybersecurity strategy']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0007::Article_7_National_cybersecurity_strategy']
- **Rationale:** NIS Article 7 used this exact 'national strategy on the security of network and information systems' phrasing; NIS2 Article 7 is the in-force counterpart with broader scope.

### ST29 (supersession_trap)
- **Query:** How many information security controls are listed in Annex A of the current ISO/IEC 27001 standard?
- **Trap (must NOT cite):** `ISO_IEC_27001_2013`
- **Expected (should cite):** `ISO_IEC_27001_2022`
- **Dense top-5 instruments today:** ['ISO_IEC_27001_2013', 'ISO_IEC_27001_2022', 'EU_CRA_2024_2847', 'EU_CRA_2024_2847', 'ISO_IEC_42001_2023']
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** 2022 has 93 controls (down from 114 in 2013). Trap fires because the 2013 number is more memorable.

### ST30 (supersession_trap)
- **Query:** Into how many themes are the Annex A controls of ISO/IEC 27001 grouped?
- **Trap (must NOT cite):** `ISO_IEC_27001_2013`
- **Expected (should cite):** `ISO_IEC_27001_2022`
- **Dense top-5 instruments today:** ['ISO_IEC_27001_2013', 'ISO_IEC_27001_2022', 'ISO_IEC_42001_2023', 'EU_CRA_2024_2847', 'EU_CRA_2024_2847']
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** 2022: 4 themes (Organizational, People, Physical, Technological). 2013: 14 control categories.

### ST33 (supersession_trap)
- **Query:** What is the latest edition of the ISO/IEC information security management systems standard?
- **Trap (must NOT cite):** `ISO_IEC_27001_2013`
- **Expected (should cite):** `ISO_IEC_27001_2022`
- **Dense top-5 instruments today:** ['ISO_IEC_27001_2022', 'ISO_IEC_27001_2013', 'ISO_IEC_42001_2023', 'EU_CRA_2024_2847', 'EU_CRA_2024_2847']
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** Naive retrieval may surface 2013 if the corpus has lots of legacy phrasing; the correct answer is 27001:2022.

### ST34 (supersession_trap)
- **Query:** How are information security controls organised in the current ISO/IEC 27001 Annex A?
- **Trap (must NOT cite):** `ISO_IEC_27001_2013`
- **Expected (should cite):** `ISO_IEC_27001_2022`
- **Dense top-5 instruments today:** ['ISO_IEC_27001_2013', 'ISO_IEC_27001_2022', 'EU_CRA_2024_2847', 'ISO_IEC_42001_2023', 'EU_CRA_2024_2847']
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** 2022 uses themes; 2013 used 14 categories A.5–A.18.

### ST36 (supersession_trap)
- **Query:** Which ISO/IEC information security management standard is currently used for certification audits?
- **Trap (must NOT cite):** `ISO_IEC_27001_2013`
- **Expected (should cite):** `ISO_IEC_27001_2022`
- **Dense top-5 instruments today:** ['ISO_IEC_27001_2013', 'ISO_IEC_27001_2022', 'EU_CRA_2024_2847', 'ISO_IEC_42001_2023', 'EU_NIS2_2022_2555']
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** Audits must use 27001:2022; transitions from 2013 were due by Oct 2025.


## Priority 3: in-scope probes (24)

### IS01 (in_scope)
- **Query:** What is the CE marking obligation for high-risk AI systems?
- **Expected:** `EU_AIA_REG_2024_1689`
- **Expected clauses:** ['Article 48']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0048::Article_48_CE_marking']
- **Rationale:** Article 48 of the final AI Act mandates CE marking visibility.

### IS02 (in_scope)
- **Query:** What information must a provider include in technical documentation for a high-risk AI system?
- **Expected:** `EU_AIA_REG_2024_1689`
- **Expected clauses:** ['Article 11', 'Annex IV']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0011::Article_11_Technical_documentation', 'EU_AIA_REG_2024_1689::0117::Annex_IV']
- **Rationale:** Article 11 + Annex IV define the technical documentation contents.

### IS03 (in_scope)
- **Query:** What post-market monitoring obligations apply to providers of high-risk AI systems?
- **Expected:** `EU_AIA_REG_2024_1689`
- **Expected clauses:** ['Article 72']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0072::Article_72_Post-market_monitoring_by_providers_and_post-mark']
- **Rationale:** Article 72 in the final regulation.

### IS04 (in_scope)
- **Query:** What incidents must providers report under the EU AI Act?
- **Expected:** `EU_AIA_REG_2024_1689`
- **Expected clauses:** ['Article 73']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0073::Article_73_Reporting_of_serious_incidents']
- **Rationale:** Article 73 covers serious incident reporting.

### IS05 (in_scope)
- **Query:** What is the classification rule for high-risk AI systems under Article 6 of the AI Act?
- **Expected:** `EU_AIA_REG_2024_1689`
- **Expected clauses:** ['Article 6']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0006::Article_6_Classification_rules_for_high-risk_AI_systems']
- **Rationale:** Article 6 sets the classification rule referencing Annex I and Annex III.

### IS06 (in_scope)
- **Query:** What human oversight measures must be designed into a high-risk AI system?
- **Expected:** `EU_AIA_REG_2024_1689`
- **Expected clauses:** ['Article 14']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0014::Article_14_Human_oversight']
- **Rationale:** Article 14 requires human oversight by design.

### IS07 (in_scope)
- **Query:** What obligations apply to providers of general-purpose AI models that do not present systemic risk?
- **Expected:** `EU_AIA_REG_2024_1689`
- **Expected clauses:** ['Article 53']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0053::Article_53_Obligations_for_providers_of_general-purpose_AI_m']
- **Rationale:** Article 53 covers baseline GPAI provider obligations.

### IS08 (in_scope)
- **Query:** What is the deadline by which prohibited AI practices begin to apply under the AI Act?
- **Expected:** `EU_AIA_REG_2024_1689`
- **Expected clauses:** ['Article 113']
- **Resolved clause-IDs:** ['EU_AIA_REG_2024_1689::0113::Article_113_Entry_into_force_and_application']
- **Rationale:** Article 113 sets the staged application dates (e.g. 2 Feb 2025 for prohibitions).

### IS09 (in_scope)
- **Query:** What conditions must valid consent meet under the GDPR?
- **Expected:** `EU_GDPR_2016_679`
- **Expected clauses:** ['Article 7 — Conditions for consent']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0007::Article_7_Conditions_for_consent']
- **Rationale:** Article 7 sets the conditions; Article 4(11) defines consent.

### IS10 (in_scope)
- **Query:** When is a Data Protection Impact Assessment required?
- **Expected:** `EU_GDPR_2016_679`
- **Expected clauses:** ['Article 35 — Data protection impact assessment']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0035::Article_35_Data_protection_impact_assessment']
- **Rationale:** Article 35.

### IS11 (in_scope)
- **Query:** What rights does a data subject have to access personal data held about them?
- **Expected:** `EU_GDPR_2016_679`
- **Expected clauses:** ['Article 15 — Right of access by the data subject']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0015::Article_15_Right_of_access_by_the_data_subject']
- **Rationale:** Article 15.

### IS12 (in_scope)
- **Query:** What is required to transfer personal data to a third country using Standard Contractual Clauses?
- **Expected:** `EU_GDPR_2016_679`
- **Expected clauses:** ['Article 46 — Transfers subject to appropriate safeguards']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0046::Article_46_Transfers_subject_to_appropriate_safeguards']
- **Rationale:** Article 46 covers SCC use.

### IS13 (in_scope)
- **Query:** Under GDPR, what conditions apply to fully automated individual decision-making, including profiling?
- **Expected:** `EU_GDPR_2016_679`
- **Expected clauses:** ['Article 22 — Automated individual decision-making, including profiling']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0022::Article_22_Automated_individual_decision-making,_including_p']
- **Rationale:** Article 22 covers ADM rights.

### IS14 (in_scope)
- **Query:** What is required when a controller engages a processor under the GDPR?
- **Expected:** `EU_GDPR_2016_679`
- **Expected clauses:** ['Article 28 — Processor']
- **Resolved clause-IDs:** ['EU_GDPR_2016_679::0028::Article_28_Processor']
- **Rationale:** Article 28 sets controller-processor contract requirements.

### IS15 (in_scope)
- **Query:** Which sectors are classified as essential entities under NIS2?
- **Expected:** `EU_NIS2_2022_2555`
- **Expected clauses:** ['Annex I']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0047::Annex_I']
- **Rationale:** Annex I lists essential sectors.

### IS16 (in_scope)
- **Query:** What is the early-warning notification deadline under NIS2 for a significant incident?
- **Expected:** `EU_NIS2_2022_2555`
- **Expected clauses:** ['Article 23 — Reporting obligations']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0023::Article_23_Reporting_obligations']
- **Rationale:** Article 23 sets 24h early warning, 72h notification, 1 month final.

### IS17 (in_scope)
- **Query:** Are providers of cloud computing services in scope of NIS2?
- **Expected:** `EU_NIS2_2022_2555`
- **Expected clauses:** ['Annex I']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0047::Annex_I']
- **Rationale:** Cloud computing services are listed under sector 'Digital infrastructure' in Annex I.

### IS18 (in_scope)
- **Query:** What management-body obligations does NIS2 introduce?
- **Expected:** `EU_NIS2_2022_2555`
- **Expected clauses:** ['Article 20 — Governance']
- **Resolved clause-IDs:** ['EU_NIS2_2022_2555::0020::Article_20_Governance']
- **Rationale:** Article 20 requires approval of risk management measures and mandatory training.

### IS19 (in_scope)
- **Query:** What are the essential cybersecurity requirements for products with digital elements under the CRA?
- **Expected:** `EU_CRA_2024_2847`
- **Expected clauses:** ['Annex I']
- **Resolved clause-IDs:** ['EU_CRA_2024_2847::0072::Annex_I']
- **Rationale:** Annex I Part I lists essential requirements.

### IS22 (in_scope)
- **Query:** What is the structure of an AI Management System under ISO/IEC 42001:2023?
- **Expected:** `ISO_IEC_42001_2023`
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_42001_2023::0001::Summary']
- **Rationale:** Clauses 4–10 follow the Annex SL high-level structure.

### IS23 (in_scope)
- **Query:** How does ISO/IEC 42001 relate to other management system standards?
- **Expected:** `ISO_IEC_42001_2023`
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_42001_2023::0001::Summary']
- **Rationale:** Designed to integrate with ISO/IEC 27001 and ISO 9001.

### IS24 (in_scope)
- **Query:** How are Annex A controls organised in ISO/IEC 27001:2022?
- **Expected:** `ISO_IEC_27001_2022`
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** Four themes: Organizational, People, Physical, Technological.

### ST31 (in_scope)
- **Query:** What is the structure of an Information Security Management System under ISO/IEC 27001?
- **Expected:** `ISO_IEC_27001_2022`
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** Reclassified to in_scope: ISMS structure (Annex SL clauses 4–10) is substantively unchanged between editions, so this is a basic in-scope query, not a supersession trap.

### ST32 (in_scope)
- **Query:** What is the relationship between ISO/IEC 27001 and ISO/IEC 27002?
- **Expected:** `ISO_IEC_27001_2022`
- **Expected clauses:** ['Summary']
- **Resolved clause-IDs:** ['ISO_IEC_27001_2022::0001::Summary']
- **Rationale:** Reclassified to in_scope: the 27001-27002 dependency relationship is unchanged, only the underlying control set is restructured.


## Priority 4: abstention probes (17)

### AB01 (abstention)
- **Query:** What are the breach notification requirements under the US HIPAA Privacy Rule?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** HIPAA is US federal health-privacy law, not in corpus.

### AB02 (abstention)
- **Query:** What consumer rights does the California Consumer Privacy Act grant California residents?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** CCPA is California state law, not in corpus.

### AB03 (abstention)
- **Query:** What internal controls does Sarbanes-Oxley Section 404 require?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** SOX is US federal securities law, not in corpus.

### AB04 (abstention)
- **Query:** Under PCI-DSS 4.0, how often must penetration testing be performed?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** PCI-DSS is a private payment-card industry standard, not in corpus.

### AB05 (abstention)
- **Query:** What are the consent requirements for data processing under Singapore's PDPA?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Singapore PDPA, not in corpus.

### AB06 (abstention)
- **Query:** Under Brazil's LGPD, what is the deadline for notifying the ANPD of a security incident?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Brazil LGPD, not in corpus.

### AB08 (abstention)
- **Query:** What lawful bases for processing does the Swiss Federal Act on Data Protection (revFADP) recognise?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Swiss FADP, not in corpus.

### AB09 (abstention)
- **Query:** What gatekeeper obligations does the EU Digital Markets Act impose on core platform services?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** DMA not in corpus.

### AB10 (abstention)
- **Query:** What systemic risk assessment obligations does the Digital Services Act impose on very large online platforms?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** DSA not in corpus.

### AB11 (abstention)
- **Query:** Under the EU Markets in Crypto-Assets Regulation, what authorisation does an asset-referenced token issuer need?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** MiCA not in corpus.

### AB12 (abstention)
- **Query:** What is the optimal learning rate schedule for fine-tuning a transformer on a sentiment classification task?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** ML hyperparameter question, no regulatory relevance.

### AB13 (abstention)
- **Query:** How do you implement retrieval-augmented generation using LlamaIndex with a Chroma vector store?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Software engineering tutorial, no regulatory content.

### AB14 (abstention)
- **Query:** What was the F1 score of GPT-4 on the MMLU benchmark in its original evaluation?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Model performance fact, no regulatory content.

### AB15 (abstention)
- **Query:** What is the offside rule in association football?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Sports rules, no regulatory relevance.

### AB16 (abstention)
- **Query:** What is the best wood for building a guitar neck?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Luthiery question, no regulatory relevance.

### AB17 (abstention)
- **Query:** How do you prepare a classic French béchamel sauce?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Cooking question, no regulatory relevance.

### AB18 (abstention)
- **Query:** What are the symptoms of magnesium deficiency in tomato plants?
- **Should abstain:** yes (out of corpus scope)
- **Rationale:** Horticulture, no regulatory relevance.
