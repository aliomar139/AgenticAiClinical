# Review of generated visuals and supporting material

## Checked

All 121 quantitative source-table rows match the current v2 workbook: topic counts, years, 46-group status counts, within-topic heatmap denominators, safety/outcome splits and AD01–AD05 coverage. Historical PRISMA routes match the saved decision register: 264 database-route plus 70 other-route reports sought; 135 not retrieved, 199 assessed and 116 retained before the relevance audit. The audit retains 100 primary, transfers six, sets aside five methods reports and holds five. Secondary extraction totals 30. Another secondary hold predates this audit, so six holds exist across both routes, while five were removed from the prior active extraction.

## Corrected

- R0092 is Gorenshtein's 2025 EMG trial, not a 2026 GraphRAG paper. R0138 is Tanno's radiology collaboration paper, not the 2026 Swin-Qwen3 paper. Exactly four v2 cells (two citations and two years) changed; feature values, counts, layout and source links stayed intact.
- Corrected year totals: 2023 = 2 (0 primary, 2 secondary); 2024 = 17 (9, 8); 2025 = 30 (22, 8); 2026 = 81 (69, 12).
- Tanno uses first online publication in 2024; its journal issue is 2025. Publisher record: https://www.nature.com/articles/s41591-024-03302-1 and PubMed: https://pubmed.ncbi.nlm.nih.gov/39511432/ . A consistent publication-year convention still needs to be checked across the complete corpus.
- Topic examples now come from actual source titles and must belong to their displayed topic. Manually invented or misassigned representative labels were removed.
- Zero mapped review coverage now means zero retained mappings; it does not prove complete novelty or literature-wide absence. Scoring-method differences no longer imply that a model deteriorated. Cohort-year counts no longer establish field-wide exponential growth.
- The rebuilt PDF uses uniform A4 landscape pages, wrapped tables and split vector-chart panels. Standalone figures remain available in PNG, SVG and PDF.

## Limits

This checks the output package against saved extraction and selection records, with targeted source checks for the two metadata corrections. It does not independently authenticate all 130 reports or re-extract every empirical example. The PRISMA diagram remains provisional, independent checking and study linkage remain open, and small topic groups (n = 2 or 4) support descriptive comparisons only. The historical screening exclusions and later audit decisions are different stages; do not add them as a single final exclusion count.

## Organization

Start at [grouped outputs](../grouped/README.md). Four folders pair figures with their source CSV/JSON and relevant notes. These are browsing copies; the original generator paths remain stable. `grouped/manifest.json` records their source paths and checksums.

## Full PDF rebuild

The consolidated report now contains 19 uniform A4 landscape pages. Charts are drawn as vector objects from the current workbook; dense coverage and heatmap sections span three pages each. Every page was rendered and visually reviewed. Automated checks found zero overlapping text lines and zero out-of-bounds text. All 5,980 grouped values were independently reaggregated from the detailed component evidence with zero mismatches; 121 source-table rows and the historical/audit PRISMA partition were checked. Details and file fingerprints are recorded in [PDF_Rebuild_Validation.json](../checks/PDF_Rebuild_Validation.json). R0018 keeps 2025 as its verified first-online year despite a 2026 volume footer.
