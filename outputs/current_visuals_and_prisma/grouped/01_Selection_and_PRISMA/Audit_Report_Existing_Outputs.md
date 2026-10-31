# Audit of Existing Project Visuals, Tables, and PRISMA Records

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
