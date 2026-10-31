> Reviewed and grouped: [Browse by purpose](grouped/README.md) | [Review findings and corrections](Output_Review.md). The PDF uses expanded pages for dense figures.

# Current Visuals, Reconciled PRISMA & Supporting Materials

**Release Date:** 31 October 2026  
**Authoritative Cohort:** 130 Active Research Reports (100 Primary Agentic, 30 Secondary Clinical LLM)  
**Comparison Taxonomy:** 46 Compact Comparison Groups across 10 Analytical Dimensions  
**Separate Benchmarks:** 23 Systematic Reviews & Meta-Analyses (2023–2026) | 5 Methods-Only Reports | 5 Eligibility Holds

---

## Directory Contents & Deliverables

### 1. Consolidated PDF Report
- [**Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf**](Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf): Complete 11-page reviewed dossier containing:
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
Every figure is provided in both **vector SVG** and **300-dpi high-resolution PNG**:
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
- [**Figure_Captions.md**](Figure_Captions.md): Comprehensive, reviewed captions specifying scope, denominators, and coding rules.
- [**Methodological_Tasks_Remaining.md**](Methodological_Tasks_Remaining.md): Numbered checklist of remaining tasks required before SLR completion.

---

## Historical Data Preservation Notice
Historical pilot results on 46 research papers and the original 94 atomic fields are preserved in `research/Clinical_AI_Taxonomy_and_Pilot_Results.xlsx` with their original denominators. Archived pre-cleanup extraction snapshots remain preserved locally in `archive/2026-10-31_extraction_pre_cleanup/`.
