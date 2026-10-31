# PRISMA Selection & Reconciliation

> **Extraction Amendment (31 October 2026):** Active extraction uses **130 reports (100 primary, 30 secondary)** and **46 compact comparison groups**. The historical 116-primary flow has been reconciled to 100 retained primary reports, 6 transferred to secondary, 5 methods-only reports, and 5 eligibility holds. See the full reconciliation in [PRISMA Reconciliation & Flow](../current_visuals_and_prisma/PRISMA_Reconciliation_and_Flow.md).

## Main Files

- [**Updated PRISMA 2020 Provisional Flow Diagram (PDF)**](Primary_Agentic_Selection_Flow.pdf) | [PNG](PRISMA_2020_Provisional_Flowchart.png) | [SVG](PRISMA_2020_Provisional_Flowchart.svg)
- [**Full Visuals & PRISMA Dossier (11-Page PDF)**](../current_visuals_and_prisma/Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf)
- [Count-Reconciliation Table](../current_visuals_and_prisma/source_tables/Table0_PRISMA_Count_Reconciliation.csv)
- [Selection Methods & Counts Narrative](Review_Selection_Methods.md)
- [Secondary Clinical LLM Selection](Secondary_Clinical_LLM_Selection.md)
- [Taxonomy and Pilot Results Workbook (Historical 46-paper pilot preserved)](../../research/Clinical_AI_Taxonomy_and_Pilot_Results.xlsx)
- [Current Working Extraction Workbooks](../feature_extraction/README.md)

## Summary of Reconciled Selection Counts

- **Database Search Identification:** 2,172 records identified across PubMed (868), IEEE Xplore (1,092), and SpringerLink (212). Scopus was not run due to lack of institutional access.
- **Screening & Deduplication:** 97 removed before screening (88 duplicates, 9 invalid types). 2,075 title-screened (1,011 excluded); 1,064 abstract-screened (342 excluded, 467 RAG-only scope excluded).
- **Retrieval & Eligibility:** 334 reports sought (264 database including 9 reopened; 70 other sources from 94 supplementary entries). 135 not retrieved; 199 assessed on full text (83 excluded: E7=47, E2=15, E5=14, E3=5, E4=1, E6=1).
- **Historical Primary Cohort (116):** Reconciles to 100 retained primary, 6 transferred to secondary, 5 methods-only removals, and 5 pending eligibility holds.
- **Active Secondary Cohort (30):** 24 purposive core reports + 6 transferred from primary.
- **Active Research Synthesis Cohort:** **130 active reports (100 primary, 30 secondary)** across 8 clinical topics and 46 comparison groups.
- **Separate Benchmark:** 23 systematic reviews and meta-analyses (2023–2026) maintained strictly separate from research reports.
- **Unresolved:** Document-to-study linkage (unique clinical investigations) and independent double-extraction checking (130/130 Not checked).

Detailed source registers, search exports, and screening checks are located under [supporting records](supporting_records/README.md).
