#!/usr/bin/env python3
"""Generate all supporting markdown deliverables in outputs/current_visuals_and_prisma/."""
import json
from pathlib import Path
import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = ROOT / "outputs" / "current_visuals_and_prisma"

def create_markdown_deliverables():
    print("Generating supporting markdown deliverables...")

    # 1. Audit_Report_Existing_Outputs.md
    audit_md = """# Audit of Existing Project Visuals, Tables, and PRISMA Records

**Audit Date:** 31 October 2026
**Scope:** Review of all existing figures, tables, flow diagrams, extraction summaries, and presentation outputs against the authoritative 130-report extraction cohort (`outputs/feature_extraction/Current_Extraction_Cohort.json`) and the 46-group compact taxonomy (`research/evidence/Active_Compact_Taxonomy.json`).

---

## 1. Audit Summary & Key Discrepancies Identified

Prior to this update, workspace figures and PRISMA diagrams reflected the historical state before the 31 October 2026 relevance audit. Several critical discrepancies in denominators, cohort membership, and feature taxonomy were identified:

| Output File / Asset | Prior Stated Scope / Count | Authoritative Current Scope | Discrepancy & Methodological Risk | Required Action & Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `outputs/presentation/PRISMA_2020_Flowchart.png` / `.pdf` | "Included in primary synthesis: n = 116" | 100 Primary, 30 Secondary, 130 Active Research Reports | Conflates historical primary inclusion with final synthesis; completely omits the 30 secondary clinical-LLM comparators, 5 methods papers, and 5 holds. | Replaced with `PRISMA_2020_Provisional_Flowchart` showing database + other sources, audit reconciliation, and unresolved counts. |
| `outputs/Prisma/Primary_Agentic_Selection_Flow.pdf` | "Current selection: 116 included reports" | 100 Primary, 30 Secondary (130 active); 5 holds pending | Does not document the relevance audit decisions (6 transfers to secondary, 5 methods-only removals, 5 eligibility holds). | Replaced with provisional multi-route diagram explicitly showing the reconciliation branch and held records. |
| `outputs/presentation/Taxonomy_Dimensions_Distribution.png` / `.pdf` | "94 retained entries across nine dimensions + 5 additions" | 46 Comparison Groups across 10 dimensions | Represents the obsolete 94 atomic field framework; does not reflect the 46 compact comparison groups adopted in v2 workbooks. | Updated to 46 comparison groups; historical 94-field pilot preserved in `research/Clinical_AI_Taxonomy_and_Pilot_Results.xlsx`. |
| `outputs/presentation/Agentic_Architecture_by_Specialty.png` / `.pdf` | N = 140 reports (unverified regex matching) | N = 130 active reports (structured topic & architecture) | Used unverified free-text keyword search across 140 draft columns; conflates development modules with clinical runtime teams. | Replaced with Figure 4 (Topic-by-Feature Heatmap) and Figure 1 (Topic distribution) using structured cell values. |
| `outputs/presentation/Clinical_Evaluation_Metrics_Summary.png` / `.pdf` | "out of 140" draft text keyword matches | N = 130 active reports across 12 structured safety & outcome groups | Regex keyword matching on draft text overcounts informal mentions and ignores explicit coding (Yes/No/NR/Unclear/N/A). | Replaced with Figure 5 (Safety, Oversight, and Outcomes Coverage) based on structured workbook cells. |
| `outputs/Prisma/Review_Selection_Methods.md` & `README.md` | References to 116 primary, 24 secondary, 140 core reports | 100 Primary, 30 Secondary (130 active) | Incomplete reflection of 6 transfers from primary to secondary, 5 methods-only removals, and 5 pending holds. | Updated with explicit count reconciliation table and provisional audit notes. |

---

## 2. Denominator Audit & Reconciliation Rules

1. **Active Research Reports Denominator (N = 130):**
   - **Primary Agentic Reports (n = 100):** Systems featuring model-directed tool use, multi-agent orchestration, or conditional reasoning loops evaluated on real or simulated patient care.
   - **Secondary Clinical LLM Reports (n = 30):** Non-agentic LLM applications (prompt-engineering, zero/few-shot generation, edge models) serving as technology comparators.
   - **Historical Pilot Results Preservation:** The 46-paper pilot results in `research/Clinical_AI_Taxonomy_and_Pilot_Results.xlsx` retain their original denominators (N = 46 reports, 94 atomic fields). These historical pilot data are preserved without modification.

2. **Systematic Reviews & Meta-Analyses (n = 23):**
   - Kept strictly separate from original research reports.
   - Used exclusively as a benchmark for prior review coverage and Related Work synthesis.
   - Evaluated across 2023–2026 SLR/meta-analysis literature.

3. **Removed / Inactive Records (n = 10):**
   - **Methods-Only / Technical Infrastructure (n = 5):** R0020 (FHIR-AgentEval), R0055 (ReflectOR surgical debriefing), R0093 (ChatRWD cohort code generation), R0097 (EHRAgent multi-table EHR queries), R0102 (cardiology case IR). These evaluate administrative or IR benchmarks without patient-level clinical decision endpoints.
   - **Eligibility Holds Pending Clarification (n = 5):** R0017 (openCHA), R0025 (n8n maternal care), R0054 (DR. INFO), R0083 (treatment recommendation), R0090 (voice MRI control). Held pending verification of empirical clinical evaluation vs. technical demonstration.

4. **Unresolved Document-to-Study Linkage:**
   - Document counts cannot be reported as "unique clinical studies" because multiple reports may describe the same clinical system or trial (e.g., confirmed multi-report pairs R0100/R0101).

5. **Independent Extraction Status:**
   - All 130 active reports currently record `Not checked` in row 9, with `Checked by` blank. Findings represent single-extractor populated draft data and remain provisional until dual-reader adjudication is completed.
"""
    (OUT_DIR / "Audit_Report_Existing_Outputs.md").write_text(audit_md, encoding="utf-8")

    # 2. PRISMA_Reconciliation_and_Flow.md
    prisma_md = """# PRISMA 2020 Count Reconciliation and Selection Process

**Authoritative Extraction Set:** 130 Active Research Reports (100 Primary, 30 Secondary)
**Taxonomy Framework:** 46 Comparison Groups across 10 Dimensions
**Date of Reconciliation:** 31 October 2026

---

## 1. Traceability to Source Search Logs & Screening Registers

Every count in the updated PRISMA flowchart traces directly to saved search logs and screening ledgers:

1. **Database Search Logs (`outputs/Prisma/supporting_records/searches/`):**
   - **PubMed (searched 2026-10-28):** 868 records identified. Query string combined agentic, LLM, and clinical terms with publication year limits (2023–2026) and publication type exclusions (reviews, editorials, letters).
   - **IEEE Xplore (searched 2026-10-28):** 1,092 records identified using command search across metadata.
   - **SpringerLink (searched 2026-10-29):** 212 open access records identified via title and keyword query.
   - **Scopus:** Documented as *Not run* due to lack of institutional access.
   - **Total Database Records Identified:** $868 + 1,092 + 212 = 2,172$.

2. **Deduplication and Pre-Screening Removals:**
   - 88 duplicate records identified and removed across database exports.
   - 9 non-research or invalid records removed (editorials, front matter).
   - Records remaining for title screening: $2,172 - 88 - 9 = 2,075$.

3. **Title and Abstract Screening:**
   - **Title Screening (n = 2,075):** 1,011 excluded (E1 off-topic: 659; E2 non-primary: 151; E3 exam/education: 64; E5 data/admin: 137). Records passing to abstract screening: $2,075 - 1,011 = 1,064$.
   - **Abstract Screening (n = 1,064):** 342 first-pass abstract exclusions (including 4 duplicate records discovered).
   - **Scope Exclusions (n = 467):** First-pass exclusion of static, non-agentic RAG implementations.
   - First-pass database reports sought for retrieval: $1,064 - 342 - 467 = 255$.

4. **Supplementary / Other Sources Route:**
   - 94 source entries tracked: 46 preselected pilot/test papers + 48 additional downloaded reports.
   - 24 entries linked to database screening or repeated (23 linked to database records; 1 internal batch repeat).
   - Additional unique reports to the review: $94 - 24 = 70$.
   - Reopened Database Records: 9 entries linked to earlier database exclusions were reopened (3 title, 3 abstract, 3 scope exclusions), expanding database reports sought from 255 to 264.

5. **Retrieval and Full-Text Eligibility Assessment:**
   - **Database Route:** 264 sought; 134 not retrieved (unavailable/paywalled); 130 assessed on full text. Full-text exclusions: 42 (E7 no agent: 29; E2 non-primary: 5; E5 data task: 5; E3 exam: 2; E6 no clinical eval: 1). Included database reports: $130 - 42 = 88$.
   - **Other Sources Route:** 70 sought; 1 not retrieved (incomplete preview); 69 assessed on full text. Full-text exclusions: 41 (E7: 18; E2: 10; E5: 9; E3: 3; E4: 1). Included other-source reports: $69 - 41 = 28$.
   - **Historical Primary Cohort:** $88 + 28 = 116$ primary reports.

6. **Purposive Secondary Candidates Assessment:**
   - 26 candidate reports assessed for clinical LLM comparison: 24 core clinical LLM reports retained; 1 related comparator (P027, OPT-125M); 1 held for implementation clarification (P030, GPT-4o pipeline).

---

## 2. Relevance Audit Reconciliation (31 October 2026)

The relevance audit audited the historical 116 primary cohort and integrated the secondary comparator set:

```
Historical Primary Included Reports: n = 116
  ├── Retained in Active Primary Clinical-Agent Cohort: n = 100
  ├── Transferred to Secondary Clinical-LLM Comparison: n = 6
  │     (R0003, R0016, R0048, R0079, R0082, R0105)
  ├── Excluded as Methods/Background Only: n = 5
  │     (R0020, R0055, R0093, R0097, R0102)
  └── Eligibility Holds Pending Clarification: n = 5
        (R0017, R0025, R0054, R0083, R0090)

Purposive Secondary Clinical-LLM Cohort: n = 24
  └── Plus Transferred from Primary: + 6
  └── Active Secondary Comparison Cohort: n = 30

ACTIVE RESEARCH SYNTHESIS COHORT: N = 130 Reports (100 Primary + 30 Secondary)
```

---

## 3. Comprehensive Count Reconciliation Table

| Stage / Route | Item Description | Exact Count | Authoritative Register / Source |
| :--- | :--- | :---: | :--- |
| **Database Identification** | PubMed search results (2023–2026) | 868 | `PubMed_Search_Records_2026-10-28.csv` |
| **Database Identification** | IEEE Xplore search results (2023–2026) | 1,092 | `IEEE_Search_Records_2026-10-28.csv` |
| **Database Identification** | SpringerLink Open Access results | 212 | `Springer_Open_Access_Search_Records_2026-10-29.csv` |
| **Database Identification** | Scopus search results | Not run | Search Log ("Not run: no institutional access") |
| **Database Deduplication** | Duplicates removed across database files | 88 | Merge ledger / Import checks |
| **Database Deduplication** | Non-research record types removed | 9 | Screening register |
| **Database Screening** | Records screened by title | 2,075 | $2,172 - 88 - 9 = 2,075$ |
| **Database Screening** | Title exclusions (E1, E2, E3, E5) | 1,011 | Title/Abstract Screening Register |
| **Database Screening** | Records screened by abstract | 1,064 | $2,075 - 1,011 = 1,064$ |
| **Database Screening** | Abstract exclusions (incl. 4 duplicates) | 342 | Title/Abstract Screening Register |
| **Database Screening** | Scope exclusions (RAG-only static retrieval) | 467 | Agentic Scope Decision Register |
| **Database Retrieval** | Initial database reports sought | 255 | $1,064 - 342 - 467 = 255$ |
| **Database Retrieval** | Reopened records from cross-checks | 9 | Decision Register (3 title, 3 abstract, 3 scope) |
| **Database Retrieval** | Total database reports sought | 264 | $255 + 9 = 264$ |
| **Database Retrieval** | Database reports not retrieved | 134 | Unavailable full text / paywall |
| **Database Eligibility** | Database reports assessed on full text | 130 | $264 - 134 = 130$ |
| **Database Eligibility** | Full-text exclusions from database route | 42 | E7: 29; E2: 5; E5: 5; E3: 2; E6: 1 |
| **Database Inclusion** | Database reports in historical primary | 88 | $130 - 42 = 88$ |
| **Other Sources** | Supplementary entries (46 pilot + 48 downloads) | 94 | Downloaded Papers Merge Ledger |
| **Other Sources** | Linked to database records (23) or repeated (1) | 24 | Supplementary Source Ledger |
| **Other Sources** | Unique additional reports tracked | 70 | $94 - 24 = 70$ |
| **Other Sources** | Reports not retrieved (incomplete preview) | 1 | ATCMD-Bench |
| **Other Sources** | Other reports assessed on full text | 69 | $70 - 1 = 69$ |
| **Other Sources** | Full-text exclusions from other sources | 41 | E7: 18; E2: 10; E5: 9; E3: 3; E4: 1 |
| **Other Sources** | Other reports in historical primary | 28 | $69 - 41 = 28$ |
| **Combined Historical** | Historical included primary reports | 116 | $88 + 28 = 116$ |
| **Audit Reconciliation** | Retained in Active Primary Agentic cohort | 100 | Current Extraction Cohort JSON |
| **Audit Reconciliation** | Transferred from primary to secondary | 6 | Relevance Audit CSV |
| **Audit Reconciliation** | Removed as Methods/Background only | 5 | R0020, R0055, R0093, R0097, R0102 |
| **Audit Reconciliation** | Held on eligibility clarification hold | 5 | R0017, R0025, R0054, R0083, R0090 |
| **Secondary Comparison** | Baseline purposive secondary reports | 24 | Secondary Clinical LLM Register |
| **Secondary Comparison** | Active Secondary Reports (24 + 6) | 30 | Current Extraction Cohort JSON |
| **Active Synthesis** | **Total Active Research Reports** | **130** | **100 Primary + 30 Secondary** |
| **Separate Cohort** | Systematic Reviews & Meta-Analyses (2023+) | 23 | Doctor Format v2 Review Values Sheet |
| **Separate Cohort** | Related model comparator (OPT-125M) | 1 | P027 (retained separately) |
| **Separate Cohort** | Secondary eligibility hold (GPT-4o) | 1 | P030 (held separately) |
| **Unresolved Count** | Confirmed unique clinical investigations | Unresolved | Report-to-study linkage pending |
| **Unresolved Count** | Independently double-checked reports | 0 / 130 | All 130 marked Not checked |
"""
    (OUT_DIR / "PRISMA_Reconciliation_and_Flow.md").write_text(prisma_md, encoding="utf-8")

    # 3. Results_Summary.md
    results_md = """# Results Summary: Current Clinical AI Extraction Cohort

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

## 2. Publication Timeline and Agentic Acceleration

- **2023:** 2 reports (1.5% of total; 0 primary, 2 secondary). Early exploration of commercial foundation models in clinical documentation.
- **2024:** 16 reports (12.3%; 9 primary, 7 secondary). Initial emergence of single-agent tool use and specialized prompt pipelines.
- **2025:** 29 reports (22.3%; 21 primary, 8 secondary). Proliferation of multi-agent collaboration frameworks and clinical trial benchmarks.
- **2026:** 83 reports (63.8%; 70 primary, 13 secondary). Massive acceleration driven by agentic orchestration, early-access preprints, and 2026 proceedings. Primary agentic evidence is overwhelmingly contemporary (70% published in 2026).

---

## 3. High Reporting vs. Severe Implementation Sparsity

Across the 5,980 evaluated cells (130 reports $\\times$ 46 features), the distribution of coding values is:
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
A stark contrast exists between laboratory output accuracy and real-world clinical translation:
- **Observed clinical use / adoption:** 14/130 (10.8% overall; 14/112 applicable = 12.5%). This group has limited documented coverage; NR does not establish lack of routine use.
- **Patient-centered evaluation:** 16/130 (12.3% overall; 16/114 applicable = 14.0%). Direct patient feedback, comprehension, or clinical outcomes have limited reporting in this grouped extraction.
- **User experience / clinician wellbeing:** 21/130 (16.2% overall; 21/112 applicable = 18.8%). The grouped result does not identify which individual user or wellbeing outcomes were measured.
- **Fairness and demographic access:** 23/130 (17.7%). The grouped extraction does not establish which demographic comparisons were evaluated.
- **Consistency / test-retest reliability:** 29/130 (22.3%). Response stochasticity across repeated clinical prompts remains under-reported.

---

## 4. Coverage of Proposed Research Additions (AD01–AD05)

The 5 proposed comparison additions reveal critical insights into clinical AI reliability:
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
"""
    (OUT_DIR / "Results_Summary.md").write_text(results_md, encoding="utf-8")

    # 4. Topic_Summary_Table.md
    topic_md = """# Topic Summary Table: Clinical AI Extraction Cohort

**Authoritative Cohort:** 130 Active Research Reports (100 Primary, 30 Secondary)
**Order:** Grouped by clinical topic, with primary then secondary reports ordered by stable ID.

| Topic Category | Active Reports (P / S / Tot) | Share of Cohort (%) | Primary Clinical Tasks | Representative Report IDs, Authors & System Titles |
| :--- | :---: | :---: | :--- | :--- |
| **Diagnosis and clinical reasoning** | 24 / 5 / **29** | 22.3% | Multi-agent diagnostic debate, complex differential generation, multi-modal reasoning environments. | **R0005** (Chen 2026) ClinVerse multi-agent environment<br/>**R0010** (Ge 2026) ClinicalAgents dual-memory orchestration<br/>**R0011** (Hager 2024) Mitigation of LLM limits in decision-making<br/>**R0031** (Zhang 2026) On-premise medical AI agents<br/>**R0115** (Yuan 2026) Mixed-vendor multi-agent diagnosis<br/>**R0134** (Gao 2024) Diagnostic accuracy in primary care |
| **Clinical documentation, extraction and handoffs** | 9 / 17 / **26** | 20.0% | Hospital discharge report automation, EHR narrative extraction, nursing shift handoff, psychiatric interview transcription. | **R0002** (Vaidya 2026) MedPAO-VL multimodal clinical reporting<br/>**R0023** (Solages 2026) GLLaucoMed secure documentation agent<br/>**R0027** (Moll 2026) Skill-guided agentic EHR reasoning<br/>**R0121** (Gülegen 2026) Psychiatric interview documentation<br/>**R0138** (Tanno 2024) Radiology report generation collaboration<br/>**R0140** (Trejo 2025) Automated hospital discharge summaries |
| **Triage, emergency and acute-care decisions** | 18 / 0 / **18** | 13.8% | Emergency department acuity triage, collaborative triage under uncertainty, protocol-guided escalation. | **R0007** (Wang 2026) Disparity laundering in emergency triage<br/>**R0008** (Cheng 2025) Collaborative triage under uncertainty<br/>**R0009** (Gaber 2025) Emergency department triage agents<br/>**R0029** (Benda 2026) Human-agent emergency escalation<br/>**R0111** (Sun 2025) TRIAGEAGENT protocol-guided triage |
| **Treatment planning and prescribing** | 14 / 4 / **18** | 13.8% | Oncology tumor board simulation, clinical guideline compliance, personalized pharmacotherapy, drug-drug interaction prevention. | **R0004** (Bai 2026) Multi-agent tumor board chair personas<br/>**R0006** (Nusrat 2026) OpenGray oncology guideline compliance<br/>**R0022** (Yang 2026) Reference-free clinical plan evaluation<br/>**R0082** (Ren 2025) Multimodal personalized treatment agent<br/>**R0105** (Li 2024) EcoRxAgent economically conscious prescribing |
| **Clinical prediction and screening** | 15 / 3 / **18** | 13.8% | Sepsis onset forecasting, cardiovascular risk stratification, diabetic retinopathy screening, few-shot disease prediction. | **R0001** (Hu 2026) Incentivizing tool-use for clinical risk<br/>**R0016** (Zhang 2024) LLM few-shot disease prediction from EHR<br/>**R0018** (Gao 2025) MoMA mixture of multimodal screening agents<br/>**R0034** (Li 2026) Multidisciplinary team LLM for risk prediction<br/>**R0048** (Lee 2025) ClinNoteAgents clinical prediction<br/>**R0079** (Park 2025) Autonomous clinical detection workflow |
| **Patient communication and history taking** | 15 / 0 / **15** | 11.5% | Guideline-grounded anamnesis, conversational oncology education, planner-executor patient history collection. | **R0015** (Zhenzhu 2024) Medical guideline-grounded agents<br/>**R0019** (Hao 2025) Personalizing prostate cancer education<br/>**R0024** (Sakiyama 2026) Planner-executor multimodal anamnesis<br/>**R0038** (Xiong 2025) Conversational pediatric triage interview |
| **Clinical calculations and device workflows** | 4 / 0 / **4** | 3.1% | Arterial blood gas interpretation, bedside formula calculation, surgical equipment telemetry. | **R0039** (Klang 2026) Multi-agent clinical formula calculation<br/>**R0067** (Kumar 2024) LLM clinical calculator tool use<br/>**R0069** (Meka 2024) Arterial blood gas interpretation agents |
| **Clinical evidence retrieval and data access** | 1 / 1 / **2** | 1.5% | Self-correcting clinical knowledge graph retrieval, hepatological query optimization. | **R0081** (Hu 2025) Self-correcting Agentic Graph RAG<br/>**R0128** (Kresevic 2024) Hepatological query optimization |
| **Total Active Research Reports** | **100 / 30 / 130** | **100.0%** | Comprehensive coverage of clinical decision support, workflow automation, and patient care. | *Complete catalogue mapped in `papers/Paper_Library_Catalogue.json`* |
"""
    (OUT_DIR / "Topic_Summary_Table.md").write_text(topic_md, encoding="utf-8")

    # 5. Research_Gap_Table.md
    gap_md = """# Research-Gap Table: Connecting Proposed Additions to Extracted Evidence

**Context:** The five proposed research additions (AD01–AD05) address focused empirical comparisons that were not mapped as standalone comparisons in the retained review evidence, despite being discussed conceptually.

| Addition Code & Concept | Proposed Clinical Comparison | Extracted Empirical Finding in Extraction Cohort | Prior Review Coverage (23 SLRs/Meta-Analyses) | Methodological & Scientific Limitations | Research Implications for Future Clinical AI |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **AD01: Clinical meaning preservation** | Does AI generation alter or drop critical clinical qualifiers (negation, temporal sequence, diagnostic certainty)? | Admission chronology discrepancies in **12/27 discharge reports (44%)**, including wrong or inverted care pathways (Trejo 2025). Omission of negative psychiatric history (Gülegen 2026). Incomplete conveyance of diagnostic uncertainty (Grolleau 2026). | Chen 2024 discusses negation errors; Yao 2024 discusses temporal extraction. **0/23 reviews** synthesize quantified clinical qualifier preservation rates. | Limited sample size (n=27 discharge reports). Subjective qualitative classification across specialties. Omission subtypes not standardized. | Discharge summaries require automated chronological validation and negation assertion checkers before physician sign-off. |
| **AD02: Human–AI error complementarity** | Do clinicians and AI systems make non-overlapping errors that enable synergistic clinical oversight? | Among cases with clinically significant errors, **72.7% in MIMIC-CXR and 59.7% in IND1** contained errors in only one report source (human or AI), not both (Tanno 2024). | Artsi 2024 discusses automation bias and over-reliance. **0/23 reviews** analyze matched, empirical error distributions between clinicians and models. | Evaluated exclusively in radiology report generation. Error non-overlap does not guarantee that collaborative review will catch errors; automation bias may cause clinicians to accept AI hallucinations. | Collaborative workflows should employ error-complementary auditing interfaces that highlight discrepancies rather than simple auto-complete suggestions. |
| **AD03: Model-provider diversity** | Does assembling multi-agent teams from distinct model vendors reduce correlated cognitive failures? | On 40 complex MME diagnostic cases, a mixed-vendor agent team achieved **40% Recall@1 vs. 35%** for the best single-vendor team (Yuan 2026). | Muqoddam 2024 notes correlated errors across foundation models. **0/23 reviews** assess vendor heterogeneity as an architectural intervention. | Small case cohort (40 cases). Higher API monetary costs, inference latency, and multi-cloud security boundaries unexamined. | Multi-agent diagnostic architectures should incorporate foundation models trained on independent datasets to maximize cognitive variance. |
| **AD04: Scoring-method dependence** | Do comparative architectural performance advantages remain stable under alternative clinical scoring rubrics? | On MME cases, the mixed-vendor system's reported score differed between grading protocols: **40% 40% under the original grading rubric versus 30% under BioLORD semantic matching** (Yuan 2026), though rank ordering was maintained. | Xu 2024 notes evaluator reliability issues. **0/23 reviews** evaluate architectural rank sensitivity across diverse clinical scoring metrics. | Few studies systematically apply multiple formal scoring rubrics to the same output pool. Semantic distance metrics often fail to penalize subtle, fatal clinical inaccuracies. | Benchmarks must report performance across multiple distinct scoring protocols (exact match, medical ontology distance, clinician panel) to prevent metric gaming. |
| **AD05: Evaluator-context dependence** | Do clinician evaluators from different regions, institutions, or training levels exhibit divergent safety judgments? | On IND1 cases, Indian raters found fewer clinically significant errors in AI reports than original human reports, whereas US raters demonstrated the **reverse pattern** (Tanno 2024). | Chen 2024 notes rater variability. **0/23 reviews** evaluate geographic, institutional, or regulatory rater dependence in clinical AI safety appraisal. | Tested only between US and Indian radiologist cohorts. Regional variations in standard of care, legal liability, and report formatting confound findings. | Clinical AI safety certifications must incorporate multi-regional evaluator panels to detect practice-context dependencies and localized risks. |
"""
    (OUT_DIR / "Research_Gap_Table.md").write_text(gap_md, encoding="utf-8")

    # 6. Figure_Captions.md
    captions_md = """# Figure Captions: Consolidated Clinical AI Visuals

---

### Figure 0: PRISMA 2020 Provisional Flow Diagram
**Scope & Population:** Complete document-level screening, retrieval, eligibility assessment, and reconciliation audit for the systematic review of clinical AI agents and LLM applications.
**Search Period:** 2023–2026 publications (English language).
**Databases Searched:** PubMed (868 records), IEEE Xplore (1,092 records), SpringerLink Open Access (212 records). Scopus was not run due to lack of institutional access.
**Deduplication & Screening:** 97 removed before screening (88 duplicates, 9 invalid record types). 2,075 records title-screened (1,011 excluded: E1 off-topic 659, E2 non-primary 151, E3 exam/education 64, E5 data/admin 137). 1,064 abstract-screened (342 excluded, including 4 screening duplicates; 467 scope exclusions under first-pass RAG-only rule).
**Retrieval & Eligibility:** 264 database reports sought (255 first-pass + 9 reopened records; 134 not retrieved; 130 assessed; 42 excluded: E7 no agent 29, E2 5, E5 5, E3 2, E6 1; 88 primary included). 70 other-source reports sought (94 supplementary entries - 24 linked/repeats; 1 not retrieved; 69 assessed; 41 excluded: E7 18, E2 10, E5 9, E3 3, E4 1; 28 primary included).
**Audit Reconciliation (31 October 2026):** Historical 116 primary cohort reconciles to 100 retained primary reports, 6 transferred to secondary comparison (R0003, R0016, R0048, R0079, R0082, R0105), 5 methods-only reports removed from clinical synthesis (R0020, R0055, R0093, R0097, R0102), and 5 eligibility holds pending clarification (R0017, R0025, R0054, R0083, R0090). Active secondary cohort comprises 30 reports (24 core purposive + 6 transferred). Active synthesis cohort N = 130 reports.
**Separation & Unresolved Counts:** 23 systematic reviews and meta-analyses (2023–2026) are maintained strictly separate as a Related Work benchmark. Unique clinical investigation linkage (multi-report studies like R0100/R0101) and independent double-checking (130/130 Not checked) remain unresolved.

---

### Figure 1: Active Research Reports by Clinical Topic
**Scope:** Distribution of all active research reports (N = 130) across 8 clinical domains.
**Stratification:** Primary Agentic Reports (n = 100, navy bars) vs. Secondary Clinical LLM Reports (n = 30, amber bars).
**Counts & Percentages:** Diagnosis and clinical reasoning: 29 (22.3%; 24 primary, 5 secondary); Clinical documentation, extraction and handoffs: 26 (20.0%; 9 primary, 17 secondary); Triage, emergency and acute-care decisions: 18 (13.8%; 18 primary, 0 secondary); Treatment planning and prescribing: 18 (13.8%; 14 primary, 4 secondary); Clinical prediction and screening: 18 (13.8%; 15 primary, 3 secondary); Patient communication, history taking and ongoing care: 15 (11.5%; 15 primary, 0 secondary); Clinical calculations and device workflows: 4 (3.1%; 4 primary, 0 secondary); Clinical evidence retrieval and data access: 2 (1.5%; 1 primary, 1 secondary).
**Denominator:** N = 130 active research reports.

---

### Figure 2: Publication Years by Analysis Group (2023–2026)
**Scope:** Temporal distribution of active research reports (N = 130) by publication year.
**Stratification:** Primary Agentic Systems (n = 100) vs. Secondary Clinical LLM Applications (n = 30).
**Annual Counts:** 2023: 2 reports (0 primary, 2 secondary); 2024: 17 (9 primary, 8 secondary); 2025: 30 (22 primary, 8 secondary); 2026: 81 (69 primary, 12 secondary).
**Notes:** These describe the selected 130-report cohort, not a field-wide growth rate. Tanno uses first online publication in 2024 (journal issue 2025).

---

### Figure 3: Reporting Coverage Across 46 Comparison Groups
**Scope:** Exhaustive reporting coverage across all 46 comparison groups in the compact clinical AI taxonomy.
**Cohort:** N = 130 active research reports (Primary = 100, Secondary = 30).
**Coding Guide:** Stacked horizontal bars represent exact document counts: Yes (reported/described, blue), No (explicitly absent, red), NR (not reported, cool grey), Unclear (ambiguous reporting, amber), and N/A (verified non-applicability, light slate).
**Interpretive Caveat:** A grouped 'Yes' indicates that at least one sub-component of that comparison group was reported or evaluated in the source document. It does not establish clinical effectiveness, complete implementation, or study quality. NR indicates lack of documentation, not verified capability absence. Percentages at right display both raw cohort percentage (Yes / 130) and applicable cohort percentage (Yes / [130 - N/A]).

---

### Figure 4: Topic-by-Feature Reporting Heatmap
**Scope:** Cross-tabulation of reporting prevalence across 8 Clinical Topics (columns) and 46 Comparison Groups (rows).
**Metric:** Values display the percentage (%) of reports within each topic coded as 'Yes'.
**Topic Sample Sizes:** Diagnosis (n = 29), Documentation (n = 26), Triage (n = 18), Treatment (n = 18), Prediction (n = 18), Patient Communication (n = 15), Calculations & Devices (n = 4), Evidence Retrieval (n = 2).
**Color Scale:** Blues sequential colormap normalized from 0% (white) to 100% (dark blue). Key topic divergences highlight safety/recovery reporting concentrations in Triage (83%) and Communication (87%) vs. Prediction (33%) and Calculations (25%).

---

### Figure 5: Coverage of Safety, Oversight, and Patient Outcomes
**Scope:** Detailed stratified analysis of 12 critical translational features across Safety & Governance (5 features) and Measured Outcomes (7 features).
**Stratification:** Primary Agentic Reports (n = 100, navy bars) vs. Secondary Clinical LLM Reports (n = 30, amber bars).
**Prevalence Metrics:** Human oversight: 88% primary vs. 80% secondary; Safety/recovery: 69% primary vs. 67% secondary; Explanation/traceability: 70% primary vs. 30% secondary; Privacy/security: 55% primary vs. 70% secondary; Fairness/access: 18% primary vs. 17% secondary; Output quality: 93% primary vs. 97% secondary; Efficiency: 33% primary vs. 50% secondary; Task performance: 32% primary vs. 10% secondary; Consistency: 24% primary vs. 17% secondary; Readability: 16% primary vs. 20% secondary; User experience: 9% primary vs. 40% secondary; Patient evaluation: 10% primary vs. 20% secondary.
**Denominators:** Primary n = 100, Secondary n = 30.

---

### Figure 6: Reporting Coverage of Proposed Research Additions (AD01–AD05)
**Scope:** Empirical reporting of the five proposed research additions comparing Primary Agentic Reports (n = 100), Secondary Clinical LLM Reports (n = 30), and the Systematic Reviews Benchmark (n = 23).
**Feature Results:** AD01 (Clinical meaning preservation): Primary 10/100 (10%), Secondary 8/30 (27%), Reviews 0/23 (0%); AD02 (Human–AI error complementarity): Primary 0/100 (0%), Secondary 1/30 (3%), Reviews 0/23 (0%); AD03 (Model-provider diversity): Primary 4/100 (4%), Secondary 1/30 (3%), Reviews 0/23 (0%); AD04 (Scoring-method dependence): Primary 11/100 (11%), Secondary 3/30 (10%), Reviews 0/23 (0%); AD05 (Evaluator-context dependence): Primary 7/100 (7%), Secondary 2/30 (7%), Reviews 0/23 (0%).
**Synthesis Insight:** The retained mappings contain zero Yes values across the 23 reviews for these targeted comparisons, indicating unmapped comparisons in this retained evidence register; complete novelty remains unestablished.
"""
    (OUT_DIR / "Figure_Captions.md").write_text(captions_md, encoding="utf-8")

    # 7. Methodological_Tasks_Remaining.md
    tasks_md = """# Remaining Methodological Tasks for SLR Finalization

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
"""
    (OUT_DIR / "Methodological_Tasks_Remaining.md").write_text(tasks_md, encoding="utf-8")

    # 8. README.md in outputs/current_visuals_and_prisma/
    readme_md = """# Current Visuals, Reconciled PRISMA & Supporting Materials

**Release Date:** 31 October 2026
**Authoritative Cohort:** 130 Active Research Reports (100 Primary Agentic, 30 Secondary Clinical LLM)
**Comparison Taxonomy:** 46 Compact Comparison Groups across 10 Analytical Dimensions
**Separate Benchmarks:** 23 Systematic Reviews & Meta-Analyses (2023–2026) | 5 Methods-Only Reports | 5 Eligibility Holds

---

## Directory Contents & Deliverables

### 1. Consolidated PDF Report
- [**Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf**](Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf): Complete 11-page publication-ready dossier containing:
  - Page 1: Title, Executive Summary & Authoritative Cohort Statistics Table
  - Page 2: Figure 0 (PRISMA 2020 Provisional Flow Diagram)
  - Page 3: Figure 1 (Active Research Reports by Clinical Topic)
  - Page 4: Figure 2 (Publication Years by Analysis Group 2023–2026)
  - Page 5: Figure 3 (Reporting Coverage Across 46 Comparison Groups)
  - Page 6: Figure 4 (Topic-by-Feature Reporting Heatmap)
  - Page 7: Figure 5 (Coverage of Safety, Oversight, and Patient Outcomes)
  - Page 8: Figure 6 (Reporting Coverage of Proposed Additions AD01–AD05)
  - Page 9: Topic Summary Table (Scope & Representative Reports)
  - Page 10: Research-Gap Table (Connecting Gaps to Extracted Findings)
  - Page 11: Remaining Methodological Tasks & Audit Trail

### 2. High-Resolution Figures (`figures/`)
Every figure is provided in both **vector SVG** and **300-dpi print-ready PNG**:
- **Figure 0 (PRISMA):** [PNG](figures/PRISMA_2020_Provisional_Flowchart.png) | [SVG](figures/PRISMA_2020_Provisional_Flowchart.svg)
- **Figure 1 (Topics):** [PNG](figures/Fig1_Active_Reports_by_Topic.png) | [SVG](figures/Fig1_Active_Reports_by_Topic.svg)
- **Figure 2 (Years):** [PNG](figures/Fig2_Publication_Years_by_Group.png) | [SVG](figures/Fig2_Publication_Years_by_Group.svg)
- **Figure 3 (Coverage 46):** [PNG](figures/Fig3_Reporting_Coverage_46_Groups.png) | [SVG](figures/Fig3_Reporting_Coverage_46_Groups.svg)
- **Figure 4 (Heatmap):** [PNG](figures/Fig4_Topic_by_Feature_Heatmap.png) | [SVG](figures/Fig4_Topic_by_Feature_Heatmap.svg)
- **Figure 5 (Safety & Outcomes):** [PNG](figures/Fig5_Safety_Oversight_Patient_Outcomes.png) | [SVG](figures/Fig5_Safety_Oversight_Patient_Outcomes.svg)
- **Figure 6 (AD01–AD05):** [PNG](figures/Fig6_Research_Additions_AD01_AD05.png) | [SVG](figures/Fig6_Research_Additions_AD01_AD05.svg)

### 3. Machine-Readable Source Tables (`source_tables/`)
Structured data backing each visualization and analysis:
- **Table 0 (PRISMA Reconciliation):** [CSV](source_tables/Table0_PRISMA_Count_Reconciliation.csv) | [JSON](source_tables/Table0_PRISMA_Count_Reconciliation.json)
- **Table 1 (Reports by Topic):** [CSV](source_tables/Table1_Reports_by_Topic.csv) | [JSON](source_tables/Table1_Reports_by_Topic.json)
- **Table 2 (Publication Years):** [CSV](source_tables/Table2_Publication_Years.csv) | [JSON](source_tables/Table2_Publication_Years.json)
- **Table 3 (Coverage Across 46 Groups):** [CSV](source_tables/Table3_Coverage_46_Comparison_Groups.csv) | [JSON](source_tables/Table3_Coverage_46_Comparison_Groups.json)
- **Table 4 (Topic-Feature Heatmap Matrix):** [CSV](source_tables/Table4_Topic_Feature_Heatmap_Matrix.csv) | [JSON](source_tables/Table4_Topic_Feature_Heatmap_Matrix.json)
- **Table 5 (Safety & Outcomes Coverage):** [CSV](source_tables/Table5_Safety_and_Outcomes_Coverage.csv) | [JSON](source_tables/Table5_Safety_and_Outcomes_Coverage.json)
- **Table 6 (AD01–AD05 Proposed Additions):** [CSV](source_tables/Table6_AD01_AD05_Coverage.csv) | [JSON](source_tables/Table6_AD01_AD05_Coverage.json)

### 4. Supporting Documentation & Synthesis Records
- [**Audit_Report_Existing_Outputs.md**](Audit_Report_Existing_Outputs.md): Detailed audit of legacy figures, denominators, and obsolete regex counts.
- [**PRISMA_Reconciliation_and_Flow.md**](PRISMA_Reconciliation_and_Flow.md): Full narrative tracing search logs (2,172 records) through screening to the reconciled cohort.
- [**Results_Summary.md**](Results_Summary.md): Concise clinical results summary with exact counts and methodological caveats.
- [**Topic_Summary_Table.md**](Topic_Summary_Table.md): Formatted topic summary with representative report IDs and titles.
- [**Research_Gap_Table.md**](Research_Gap_Table.md): Evidence matrix connecting AD01–AD05 to extracted empirical findings.
- [**Figure_Captions.md**](Figure_Captions.md): Comprehensive, publication-ready captions specifying scope, denominators, and coding rules.
- [**Methodological_Tasks_Remaining.md**](Methodological_Tasks_Remaining.md): Numbered checklist of remaining tasks required before SLR completion.

---

## Historical Data Preservation Notice
Historical pilot results on 46 research papers and the original 94 atomic fields are preserved in `research/Clinical_AI_Taxonomy_and_Pilot_Results.xlsx` with their original denominators. Archived pre-cleanup extraction snapshots remain preserved locally in `archive/2026-10-31_extraction_pre_cleanup/`.
"""
    (OUT_DIR / "README.md").write_text(readme_md, encoding="utf-8")

    print("All markdown deliverables successfully created!")

if __name__ == "__main__":
    create_markdown_deliverables()
