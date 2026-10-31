# Remaining Methodological Tasks for SLR Finalization

**Current Audit State:** 31 October 2026  
**Completed Foundations:** Reconciled 130-report extraction cohort (100 primary, 30 secondary); compact 46-group taxonomy implemented; all 130 report columns populated; 23 systematic reviews benchmarked; PRISMA counts reconciled.  
**Open Methodological Tasks:** The systematic literature review cannot be considered complete until the following six major methodological requirements are fulfilled.

---

## 1. Independent Double-Extraction Checking
- **Current Deficit:** In both `Clinical_AI_Feature_Extraction_Form.xlsx` and `Clinical_AI_Doctor_Format_Yes_No_v2.xlsx`, all 130 report columns currently display `Independent check recorded?: No` (Row 9) and `Checked by: [blank]` (Row 11).
- **Risk:** Draft extraction values were populated by a single extractor. Transcription errors, subjective component mappings, or misinterpretations of prompt vs. agent architecture may exist.
- **Required Action:** Execute a formal double-extraction protocol where a qualified independent second reviewer checks each paper's PDF/Markdown text against rows 19–64. Disagreements must be recorded in an adjudication log and resolved by consensus.

---

## 2. Study-to-Report Investigation Linkage
- **Current Deficit:** PRISMA and visual totals report **document counts (reports)** rather than independent clinical investigations or clinical trials. Potential overlap is recorded for R0032/R0033 and R0135/R0136; linkage requires adjudication.
- **Risk:** Treating reports as independent studies in statistical pooling risks unit-of-analysis errors and statistical double-counting of patient populations.
- **Required Action:** Construct a study linkage matrix cross-referencing clinical trial registry numbers (NCT, ISRCTN), patient cohort descriptions, institutional ethics numbers, and author groups to group multiple reports into unique clinical investigations.

---

## 3. Adjudication of Inactive Eligibility Holds
- **Current Deficit:** Five primary reports and one secondary report remain on eligibility hold pending clarification:
  1. **R0017 (Abbasian 2025, openCHA):** Needs clarification of platform demonstration vs. evaluated clinical agent tasks.
  2. **R0025 (Thippa 2026, maternal care):** Needs verification of evaluated clinical decision endpoints vs. n8n workflow demo.
  3. **R0054 (Wang 2024, DR. INFO):** Needs confirmation of prospective patient-case retrieval evaluation.
  4. **R0083 (He 2024, treatment recommendation):** Needs confirmation of agentic implementation vs. standard LLM prompting.
  5. **R0090 (Ghassemi 2025, MRI scanner control):** Needs scope determination on acoustic device control vs. patient management.
  6. **P030 (secondary candidate):** Needs clarification on operational use of GPT-4o in the evaluated pipeline.
- **Required Action:** Clinical team panel must review the specific PDF passages flagged in `outputs/feature_extraction/Current_Extraction_Cohort.json` and make formal, binding inclusion/exclusion determinations.

---

## 4. Formal Critical Appraisal / Risk-of-Bias Assessment
- **Current Deficit:** Study eligibility screening and feature extraction have been conducted, but formal quality assessment and risk of bias (RoB) have not been scored.
- **Risk:** Conflating high reporting with high study quality. A paper may thoroughly describe its system (Yes in all groups) while having severe selection bias, unblinded raters, or data leakage between training and testing sets.
- **Required Action:** Select and apply an established critical appraisal tool adapted for clinical AI (e.g., modified QUADAS-2 for diagnostic studies, PROBAST for prediction models, or TRIPOD-LLM guidelines). Score each study across participant selection, index test execution, reference standard validity, and flow/timing.

---

## 5. Address Search Documentation Limits
- **Current Deficit:** Scopus was not executed due to institutional access limitations; ResearchGate author requests for unretrieved full texts are undocumented.
- **Risk:** Review could be subject to peer-review criticism regarding database coverage or unfulfilled author inquiry protocols.
- **Required Action:** Explicitly report the Scopus omission and database access constraints in the PRISMA limitations section. Document the exact retrieval cutoff dates and do not invent undocumented author communications.

---

## 6. Narrative and Quantitative Meta-Synthesis
- **Current Deficit:** Extracted data are currently organized into structured Yes/No/NR categorical groups and feature mentions. Quantitative pooling (e.g., diagnostic sensitivity/specificity, triage agreement kappa, document error rates) and structured narrative synthesis remain to be written.
- **Required Action:** Conduct task-specific evidence synthesis:
  - Meta-analyze diagnostic accuracy across benchmarks where reference standards are shared.
  - Synthesize clinical workflow time-savings in documentation handoffs.
  - Conduct qualitative synthesis on implementation barriers, human oversight protocols, and failure modes.
