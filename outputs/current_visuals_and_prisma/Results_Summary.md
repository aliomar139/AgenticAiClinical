# Results Summary: Current Clinical AI Extraction Cohort

**Cohort Size:** 130 Active Research Reports (100 Primary Agentic, 30 Secondary Clinical LLM)  
**Taxonomy Structure:** 46 Comparison Groups across 10 Analytical Dimensions  
**Benchmark Reference:** 23 Systematic Reviews and Meta-Analyses (2023–2026)  
**Status:** Provisional extraction data; independent checking and study linkage pending.

---

## 1. Topic and Specialty Distribution

The 130 active research reports span 8 clinical domains:
1. **Diagnosis and clinical reasoning (n = 29, 22.3%):** 24 primary, 5 secondary. Focuses on multi-agent diagnostic debate, complex case differential generation, and multimodal clinical reasoning environments (e.g., ClinVerse, ClinicalAgents).
2. **Clinical documentation, extraction and handoffs (n = 26, 20.0%):** 9 primary, 17 secondary. The primary domain for secondary LLM comparators, covering hospital discharge summary drafting, EHR clinical note extraction, and nursing handoff synthesis.
3. **Triage, emergency and acute-care decisions (n = 18, 13.8%):** 18 primary, 0 secondary. Investigates emergency department patient acuity assignment, critical escalation, and collaborative decision support under acute uncertainty.
4. **Treatment planning and prescribing (n = 18, 13.8%):** 14 primary, 4 secondary. Covers oncology multidisciplinary tumor board simulation (e.g., OpenGray), pharmacotherapy selection, and economically conscious prescribing (EcoRxAgent).
5. **Clinical prediction and screening (n = 18, 13.8%):** 15 primary, 3 secondary. Focuses on risk stratification for sepsis, cardiovascular events, and screening from multimodal sensor/image data (MoMA).
6. **Patient communication and history taking (n = 15, 11.5%):** 15 primary, 0 secondary. Dynamic clinical anamnesis, conversational patient education, and post-discharge guidance grounded in medical guidelines.
7. **Clinical calculations and device workflows (n = 4, 3.1%):** 4 primary, 0 secondary. Tool-augmented execution of clinical calculators, arterial blood gas interpretation, and surgical equipment telemetry.
8. **Clinical evidence retrieval and data access (n = 2, 1.5%):** 1 primary, 1 secondary. Self-correcting agentic knowledge graph retrieval and hepatological clinical query optimization.

---

## 2. Publication years in the selected cohort

- **2023:** 2 reports; 0 primary and 2 secondary.
- **2024:** 17 reports; 9 primary and 8 secondary.
- **2025:** 30 reports; 22 primary and 8 secondary.
- **2026:** 81 reports; 69 primary and 12 secondary.

These are descriptive counts of selected reports, not an estimate of field-wide growth. R0092 is Gorenshtein 2025. R0138 is Tanno, first published online in 2024 and assigned to a 2025 journal issue; the chart follows the first-publication year.

---

## 3. High Reporting vs. Limited Reporting

Across the 5,980 evaluated cells (130 reports $\times$ 46 features), the distribution of coding values is:
- **Yes (Reported / Described):** 2,962 cells (49.53%)
- **NR (Not Reported):** 2,746 cells (45.92%)
- **N/A (Not Applicable):** 144 cells (2.41%)
- **Unclear / Ambiguous:** 127 cells (2.12%)
- **No (Explicitly Absent):** 1 cell (0.02% — row 29, training/fine-tuning in R0021)

### Foundational Setup Features (High Reporting > 85%)
Studies consistently describe setup parameters and baseline technical evaluation:
- Patient population: 130/130 (100.0%)
- System architecture: 130/130 (100.0%)
- Study design: 130/130 (100.0%)
- Evaluation method: 130/130 (100.0%)
- Reference standard: 128/130 (98.5%)
- Care setting: 124/130 (95.4%)
- Output quality: 122/130 (93.8%)
- Model and version: 121/130 (93.1%)
- Human oversight / accountability: 112/130 (86.2%)

### Translational and Governance Gaps (Sparse Reporting < 25%)
Coverage differs across the grouped reporting fields:
- **Observed clinical use / adoption:** 14/130 (10.8% overall; 14/112 applicable = 12.5%). This group has limited documented coverage; NR does not establish lack of routine use.
- **Patient-centered evaluation:** 16/130 (12.3% overall; 16/114 applicable = 14.0%). Direct patient feedback, comprehension, or clinical outcomes have limited reporting in this grouped extraction.
- **User experience / clinician wellbeing:** 21/130 (16.2% overall; 21/112 applicable = 18.8%). The grouped result does not identify which individual user or wellbeing outcomes were measured.
- **Fairness and demographic access:** 23/130 (17.7%). The grouped extraction does not establish which demographic comparisons were evaluated.
- **Consistency / test-retest reliability:** 29/130 (22.3%). Response stochasticity across repeated clinical prompts remains under-reported.

---

## 4. Coverage of Proposed Research Additions (AD01–AD05)

The five additions have the following provisional reporting coverage:
- **AD01: Clinical meaning preservation:** 18/130 reports (13.8%; 10 primary, 8 secondary; 18/116 applicable = 15.5%). Examines whether clinical qualifiers (negation, chronology, uncertainty) survive transformation into generated documentation.
- **AD02: Human–AI error complementarity:** 1/130 reports (0.8%; 0 primary, 1 secondary [Tanno 2024]; 1/111 applicable = 0.9%). Measures whether clinicians and AI models make distinct, non-overlapping errors.
- **AD03: Model-provider diversity:** 5/130 reports (3.8%; 4 primary, 1 secondary; 5/115 applicable = 4.3%). Evaluates whether multi-agent teams drawn from different commercial vendors outperform single-vendor configurations.
- **AD04: Scoring-method dependence:** 14/130 reports (10.8%; 11 primary, 3 secondary; 14/126 applicable = 11.1%). Evaluates whether reported architectural advantages persist under alternative scoring metrics (e.g., exact match vs. BioLORD semantic embedding).
- **AD05: Evaluator-context dependence:** 9/130 reports (6.9%; 7 primary, 2 secondary; 9/115 applicable = 7.8%). Assesses whether clinical raters from different geographical regions or training backgrounds reach opposing safety conclusions on identical output pools.

**Benchmark Contrast:** The retained evidence register has **0/23 mapped Yes values** for each addition for AD01–AD05 as standalone synthesis dimensions, supporting candidate synthesis questions that need a dedicated prior-review check.

---

## 5. Methodological Caution & Coding Principles

1. **Grouped "Yes" Semantics:** A "Yes" indicates that at least one sub-component of that comparison group was reported or evaluated. It does **not** signify that the system was effective, completely implemented, or clinically safe.
2. **Missingness vs. Absence:** NR (Not Reported) indicates that the paper did not provide sufficient text or data to confirm the feature. It must not be interpreted as definitive proof that the capability was absent in the underlying software.
3. **Provisional Character:** All extracted numbers represent single-reader draft data and must be formally verified through independent dual-extraction checking before definitive meta-analytic synthesis.
