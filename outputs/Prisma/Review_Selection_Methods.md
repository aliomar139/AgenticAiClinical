> Extraction amendment (31 October 2026): current extraction uses 100 primary and 30 secondary reports. The previous 116-primary flow below is historical. Five eligibility holds remain. See [amendment and reconciliation limits](../../research/relevance_audit/Extraction_Cleanup_Applied.md).

# PRISMA process for the finalized current report set

The user finalized the current selection after assessment of the original search set, preselected papers and additional downloads. There are 116 included reports. This report describes selection of documents; it does not establish 116 unique investigations or a completed systematic review.

## Scope and selection

Eligible reports evaluate an implemented LLM-agent system supporting patient-specific clinical work, using real or simulated clinical cases. Agency can involve model-directed tools/actions, conditional retrieval/refinement or interacting clinical reasoning agents. Fixed one-shot prompts, static RAG and fixed ASR/report-generation pipelines alone do not establish agency. Research/data-only and non-primary papers are excluded from this clinical synthesis. One primary reason is recorded per excluded report.

The original broad RAG search and subsequent agentic-only scope decision are preserved as an amendment in the decision trail. Screening was AI-assisted; independent human adjudication is not established. Low performance alone was not used to exclude a report.

## Identification and first-pass screening

The saved original exports contain 2,172 records: PubMed 868, IEEE 1,092 and Springer 212. Removing 88 duplicates and nine other record types leaves 2,075 title-screened records. Title exclusions number 1,011; the remaining 1,064 undergo abstract screening. Abstract exclusions number 342, including four duplicates found at that stage. Of the 722 passing title/abstract screening, 467 were originally classed as RAG-only and excluded by the agentic-only scope rule. The first-pass retrieval pool was therefore 255 reports.

The 46 preselected papers and 48 actual download entries supply 94 supplementary source entries. There are 23 links to the original screening records and one repeat within the download batch, leaving 70 additional reports. Of the 23 database-linked entries, nine reopen earlier exclusions rather than identify new records: three title exclusions, three abstract exclusions and three scope exclusions. Their original decisions and current assessments are both preserved.

## Reassessment, retrieval and eligibility

| Route | Reports sought | Not retrieved | Assessed | Excluded | Included |
| --- | ---: | ---: | ---: | ---: | ---: |
| Database reports, including nine reopened records | 264 | 134 | 130 | 42 | 88 |
| Other-source reports after linking repeats | 70 | 1 | 69 | 41 | 28 |
| Total | 334 | 135 | 199 | 83 | 116 |

Nine reopened records resolve to one inclusion, seven exclusions and one unavailable full report. R0736 is included because the methods establish critique/refinement/retrieval governed by an output-sufficiency check. The old RAG-only label remains visible as history.

The 48 download pairs are separately accounted for in the merge ledger: seven duplicate file pairs removed, three incomplete previews removed, and 38 complete pairs imported (16 clinical, 15 context, seven reviews). File-cleanup categories are not PRISMA-stage counts. The three previews represent unavailable full texts: KGDAgents and MedARC link to database records, while ATCMD-Bench remains in the other-source branch.

The old five-source account with 5,357 hits and 163 included studies is kept in history/ but is not used as audited search history. Actual retrieved sources have stable report IDs in the current register.

## Review sources for Related Work and taxonomy comparison

The active review-source cohort contains 23 systematic reviews and meta-analyses from 2023 onward: 20 systematic reviews and three systematic reviews with meta-analysis. Four broad surveys and Salem (2015) have moved to the not-selected review library. These review-source decisions do not change the primary-study PRISMA flow or its 116 included primary reports.

The active taxonomy review-source map now excludes survey observations. Its 47 survey observations remain available in the excluded-source audit. No feature was removed: Code execution remains supported by the 46-paper primary-study pilot.

## Primary full-text exclusion reasons

| Code | Reason | Reports |
| --- | --- | ---: |
| E2 | Not eligible primary research | 15 |
| E3 | Education/exam-only evidence outside clinical support scope | 5 |
| E4 | LLM agent not demonstrated in the proposed system | 1 |
| E5 | Research/data/admin task outside patient-specific support | 14 |
| E6 | Empirical clinical evaluation not established | 1 |
| E7 | Agentic mechanism not established in full text | 47 |

## Conservation checks

`2,172 - 88 - 9 = 2,075; 2,075 - 1,011 = 1,064; 1,064 - 342 - 467 = 255.`

`255 + 9 reopened = 264; 94 - 23 database links - 1 repeated entry = 70; 264 + 70 = 334.`

`264 - 134 = 130; 130 - 42 = 88; 70 - 1 = 69; 69 - 41 = 28; 88 + 28 = 116.`

`116 included + 83 excluded + 135 not retrieved = 334 tracked reports.`

## Current library and preserved prior work

All 116 primary included PDF/Markdown pairs are in papers/non_reviews/primary_agentic/. All 26 secondary reports in papers/non_reviews/secondary_clinical_llm/ are now assessed: 24 core clinical LLM inclusions, one related OPT-125M comparator and one GPT-4o implementation hold. This is a targeted existing comparison collection with no numerical cap, not an exhaustive second search. The two core groups total 140 reports before study linkage. The other/ folder contains 63 remaining background records. Background reviews retain their existing selected/not_selected organization. Original feature-test membership, scientific values and AD01-AD05 findings are unchanged; source paths were repaired where needed. Primary exclusions are not project-wide exclusions from the secondary comparison.

The current 116 selected reports are a different set from the original workbook's 116 inclusions, despite the equal totals.

## Reporting limits and remaining review work

Independent human adjudication, complete source authentication and investigation-level report linkage are not established. R0100/R0101 and R0159/S159 have specific relationship flags, and two batch/canonical DOI discrepancies remain visible. Consequently, the flow reports included documents without inventing a unique-study total.

The next research phase is extraction of the selected set, critical appraisal suitable for its study designs and synthesis by clinical task, population and validation setting. The existing 46-paper feature test is preserved as a broader prior exercise; it is not extraction of all selected reports.

[Included reports](supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json) - [Exclusion reasons](supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json) - [Full register](supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json) - [Current diagram](../current_visuals_and_prisma/figures/PRISMA_2020_Provisional_Flowchart.pdf) - [Teaching reference](supporting_records/reference/PRISMA_Methods_Teaching_Slides_Hussein_Hazimeh.pdf)
