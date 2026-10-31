> Reviewed and grouped: [Browse by purpose](grouped/README.md) | [Review findings and corrections](notes/Output_Review.md). The PDF uses uniform A4 pages and split panels for dense figures.

# Current visuals and provisional PRISMA

Open [the rebuilt consolidated PDF](Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf). It contains 19 uniform A4 landscape pages, with vector charts, wrapped text and split feature panels. The previous mixed-size, image-based PDF is archived locally.

## PDF reading order

| Pages | Content |
| --- | --- |
| 1 | Current cohort and evidence scope |
| 2-3 | Historical selection routes and later audit reconciliation |
| 4-5 | Clinical topics and publication years |
| 6-8 | Reporting coverage across 46 comparison groups |
| 9-11 | Topic-by-feature coverage |
| 12-13 | Safety/outcomes and AD01-AD05 |
| 14-15 | Representative reports by topic |
| 16-17 | Candidate synthesis questions and empirical examples |
| 18-19 | Remaining methods work and source/validation trail |

## Project consistency

The report uses 130 active research reports (100 primary, 30 secondary), 23 separate systematic reviews/meta-analyses and 46 comparison groups. All 5,980 grouped codes were reaggregated from the detailed component evidence with zero mismatches. All 121 source-table rows were checked against the workbook; PRISMA totals follow the historical selection register and the later relevance-audit partition.

The report documents first-online versus issue-year differences for R0018 and R0138. It does not claim independent verification of every source paper, final eligibility decisions or resolved investigation counts.

## Browse the supporting files

- [Grouped materials](grouped/README.md): selection/PRISMA; cohort/topics; coverage/outcomes; research questions/next steps.
- [Review findings](notes/Output_Review.md) and [PDF validation record](checks/PDF_Rebuild_Validation.json).
- [Source tables](source_tables) in CSV and JSON.
- [Standalone figures](figures) in PNG, SVG and PDF. The consolidated report redraws the data in separate panels.
- [PRISMA reconciliation](notes/PRISMA_Reconciliation_and_Flow.md).
- [Topic examples](notes/Topic_Summary_Table.md), [candidate research gaps](notes/Research_Gap_Table.md) and [remaining methods tasks](notes/Methodological_Tasks_Remaining.md).

## Rebuild

Run `python research/tools/prisma/build_complete_pdf.py` from the project root. This delegates to the clean builder and replaces the consolidated PDF after checking the data, chart text regions, page count and page dimensions. The original 46-paper pilot and 94-field definitions remain historical records.
