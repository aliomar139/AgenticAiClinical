# Clinical LLM agents: systematic literature review

The current review contains **38 primary studies**, selected through the refined clinical-agent filter applied on 13 November 2026. The project files now live directly in this repository. The earlier 130-report workspace and older snapshots are preserved outside the repo; see [archive recovery](ARCHIVE.md).

## Start here

| Folder or file | Purpose |
| --- | --- |
| [01_Search_and_PRISMA](01_Search_and_PRISMA/) | Screening of 542 records and the PRISMA flow diagram. |
| [02_Existing_Reviews](02_Existing_Reviews/) | [Comparison of existing reviews](02_Existing_Reviews/Existing_Review_Comparison.xlsx): 27 clinical reviews plus historical context R28. |
| [03_Taxonomy](03_Taxonomy/) | Fourteen-dimension taxonomy, diagrams and individual trees. |
| [04_Included_Papers](04_Included_Papers/) | [Included studies and taxonomy](04_Included_Papers/Included_Studies_and_Taxonomy.xlsx), [filled extraction](04_Included_Papers/Study_Extraction_38.xlsx), template and local PDF checklist. |
| [05_Charts](05_Charts/) | Charts, editable atlas figures, chart data and reproduction script. |
| [06_For_the_Doctor](06_For_the_Doctor/) | Explanation, presentation and visual-atlas PDF for Dr Hazimi. |
| [papers](papers/README.md) | All 38 PDFs and a [paper index](papers/Paper_Index.csv) mapping study IDs and PMIDs to filenames. |
| [07_Proposals](07_Proposals/README.md) | Separate new-dimensions proposal awaiting a team decision. |
| [Updated manuscript](Clinical_AI_Abstract_and_Introduction_Updated.docx) | Current abstract and introduction. |

## Selection and current status

The narrower PubMed/IEEE Xplore search requires agent, LLM and clinical concepts, removing RAG-only/tool-use search terms. The scope covers English, peer-reviewed publications from 2023 through 2026. Team-added E7 retains studies with real clinical data or participation by real doctors/nurses; purely simulated evaluations without either are excluded.

| Stage | Count |
| --- | ---: |
| Identified: PubMed / IEEE Xplore | 339 / 203 |
| Total / duplicates removed | 542 / 3 |
| Titles screened / excluded | 539 / 277 |
| Abstracts screened / excluded | 262 / 104 |
| Reports sought / not retrieved | 158 / 71 |
| Full texts assessed / excluded | 87 / 49 |
| Included | 38 |

Use the `Included studies (38)` sheet for membership. Original P identifiers retain gaps after exclusions. The download checklist retains its historical worksheet name `45 included papers`; it contains the current 38 entries.

The taxonomy combines nine review-derived dimensions with D10-D14: clinical meaning preservation, human-AI error complementarity, model-provider diversity, scoring-method dependence and evaluator-context dependence. Strict coding reports counts of 0, 0, 1, 0 and 0 respectively. The separate proposal in 07_Proposals has not replaced these definitions.

Independent screening and extraction checks remain open. The supplied explanation flags inconsistent E8 application: 18 included studies are retrospective although 33 reports were excluded under the prospective/RCT rule. All 19 IEEE reports passing abstract screening are among the 71 unretrieved full texts. Several extraction fields remain provisional; preserve distinctions between Not reported, Not applicable, Not evaluated and No.

## Local PDF links

The five study workbooks link to `../papers/Pxx_PMIDxxxxxxxx_...pdf`. Keep the folders together when copying or cloning the repo, and open the downloaded workbook in desktop Excel. The links are relative to each workbook, so they do not depend on this computer's username or Desktop path. Existing DOI and PubMed references remain available in the download checklist. Records outside the included set retain their online references when their PDFs are not part of this repo.

The cleanup fixed shifted hyperlink anchors without changing extraction values or formulas. [CHANGELOG.md](CHANGELOG.md) records the changes. P25 was recovered from the preceding library; the archive preserves its original source and the pre-edit workbooks.

## Validate and commit

```powershell
python scripts/check_repository.py
```

Requires Python 3.11+ and openpyxl. It checks documentation links, 266 local Excel PDF links, 38 study IDs/PDFs, atlas inputs and the [source inventory](Source_Inventory_2026-11-14.csv). With the sibling archive available, add `--archive` to verify the previous files as well.

The atlas builder uses matplotlib, numpy and openpyxl:

```powershell
python -X utf8 05_Charts/Visual_Atlas/build_visual_atlas.py
```

The cleanup refreshed source fingerprints after link-only edits; chart input values remain unchanged. Review intentional source changes before updating the inventory. See [COMMITTING.md](COMMITTING.md) for the commit and push commands.
