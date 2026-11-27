# Clinical LLM agents: systematic literature review

**Selection closed on 27 November 2026: 85 reports retained and no candidate decisions left open.** At the user's direction, the 132 previously pending candidates were removed from consideration: 104 reports remain classified as not retrieved, and 28 assessed reports were excluded because eligibility remained unresolved at closure. This is a post hoc selection decision; it does not establish that those 28 fail a particular scientific criterion.

Current membership remains in [Paper_Registry.csv](working/phase2_2026-11-26/Paper_Registry.csv), with exact titles in [Paper_Titles.txt](research-papers/Paper_Titles.txt). Use [the closure log](working/selection_closure_2026-11-27/Closed_Reports.csv), [current screening snapshot](working/selection_closure_2026-11-27/Screening_Register.csv) and [selection summary](working/selection_closure_2026-11-27/selection_summary.json) for current decisions. [Pending_Reports.csv](working/phase2_2026-11-26/Pending_Reports.csv) is now empty apart from its header. Original decisions and reasons remain in the dated Phase 2 records and closure backups.

The selected 85 reports comprise 31 retained original reports and 54 additions. Seven PDFs from the original 38 remain preserved as excluded source material. E8, the prospective/RCT-only restriction, remains withdrawn. Independent eligibility/extraction verification and the independence of related cohorts remain unresolved; closing the queue is not a second clinical review.

**Phase 3 deliverables:** [full taxonomy](Agentic_AI_Clinical/Full_taxonomy.xlsx), [taxonomy by category](Agentic_AI_Clinical/Taxonomy_By_Category.xlsx), [taxonomy trees](03_Taxonomy/Phase3_Taxonomy_Trees.pdf) and [within-paper comparison figures](05_Charts/Phase3_85_Reports/Within_Paper_Comparisons.pdf). The 85-report classifications and scientific results are unchanged. Workbook summaries now show zero open candidate decisions. The original Phase 3 analysis and figures describe extraction awaiting independent verification; [the closure report](working/selection_closure_2026-11-27/CLOSURE_REPORT.txt) records the subsequent selection decision.

Older 38-report workbooks, atlas, PRISMA figure, presentation and manuscript remain historical snapshots. Phase 4 reporting and count reconciliation are complete, with methodological gaps documented. The full manuscript and required submission package are assembled; see the completion report for validation and unresolved scientific limitations. Source PDF names and content remain unchanged.

## Manuscript and submission package

The [full manuscript](Agentic_AI_Clinical/paper/paper.docx) addresses the four existing research questions using the 85-report extraction, 14 taxonomy dimensions and 11 comparison groups. It includes six figures, an 85-report catalog, analysis of all 27 contextual reviews and 114 cited references. The [submission guide](docs/Submission_Guide.md) describes the exact 117-file package; scripts, backups and audit files remain outside it.

Workbook PDF targets now resolve within `Agentic_AI_Clinical/Research_papers/`. Only hyperlink relationship targets changed; scientific workbook content is preserved. The original libraries remain in `research-papers/` and `review-papers/`, including seven excluded original PDFs outside the selected package. Original PDF names and bytes are unchanged.

Run `python working/phase5_6_2026-11-27/validate_submission.py --local` for package validation. [COMPLETION_REPORT.md](COMPLETION_REPORT.md) records performed checks and substantive limits, including independent review, risk-of-bias appraisal and cohort linkage. File completion does not establish clinical validity or independent study counts.

## Phase 4: PRISMA and methodology

[Prisma.pdf](Agentic_AI_Clinical/Prisma.pdf) contains the current diagram and six pages documenting the original search, research questions, eligibility amendments, extraction, taxonomy and comparison methods. The [editable SVG](01_Search_and_PRISMA/PRISMA_Current_85_Reports.svg) is tracked; the PDF is included in the submission folder and is eligible for Git tracking. The [Phase 4 audit](working/phase4_2026-11-27/PHASE4_REVIEW.txt), [record ledger](working/phase4_2026-11-27/PRISMA_Record_Ledger.csv) and [48-report exclusion list](working/phase4_2026-11-27/Full_Text_Exclusions_48.csv) preserve the reconstruction.

The flow is 542 identified, three duplicates, 539 titles screened, 277 title exclusions, 262 abstracts screened, 25 abstract exclusions, 237 reports sought, 104 not retrieved, 133 recorded at assessment, 48 exclusions and 85 selected reports. Those 48 include 20 criterion-coded exclusions and 28 user-directed unresolved-eligibility closures. The record history shows 80 abstract exclusions reopened and one new abstract exclusion, a net reduction of 79.

Some assessment-stage records have only abstract or missing evidence locators. Independent screening/extraction, formal risk-of-bias appraisal and cohort linkage remain incomplete; the report does not claim full PRISMA compliance or 85 independent studies. The current manuscript incorporates these methods; the older standalone abstract/introduction remains a historical source. Run `python working/phase4_2026-11-27/validate_phase4.py --local` for the full local audit, including checkpoint preservation.

## Start here

| Folder or file | Purpose |
| --- | --- |
| [Agentic_AI_Clinical](docs/Submission_Guide.md) | Complete submission layout: 85 primary PDFs, 27 review PDFs, exact titles, two workbooks, PRISMA and the editable manuscript; independent scientific review remains pending. |
| [01_Search_and_PRISMA](01_Search_and_PRISMA/) | Screening of 542 records and the PRISMA flow diagram. |
| [02_Existing_Reviews](02_Existing_Reviews/) | [Comparison workbook](02_Existing_Reviews/Existing_Review_Comparison.xlsx), [27 review PDFs](review-papers/) and a [review index](review-papers/Review_Index.csv). R28 remains historical context only. |
| [03_Taxonomy](03_Taxonomy/README.md) | Fourteen-dimension taxonomy and local combined tree PDFs, with current and historical versions identified. |
| [04_Included_Papers](04_Included_Papers/) | [Included studies and taxonomy](04_Included_Papers/Included_Studies_and_Taxonomy.xlsx), [feature extraction](04_Included_Papers/Study_Feature_Extraction_38.xlsx), [taxonomy matrix](04_Included_Papers/Study_Taxonomy_Matrix_38.xlsx) and [local PDF links](04_Included_Papers/Included_Paper_PDF_Links_38.xlsx). |
| [05_Charts](05_Charts/README.md) | Current and historical charts, editable SVG figures, chart data and local combined PDFs. |
| [06_For_the_Doctor](06_For_the_Doctor/) | Explanation, presentation and visual-atlas PDF for Dr Hazimi. |
| [research-papers](research-papers/README.md) | Index of 92 local source PDFs: 85 selected reports and 7 excluded original reports. The [paper index](research-papers/Paper_Index.csv) distinguishes source retention from inclusion. |
| [review-papers](review-papers/README.md) | Index of 27 local review PDFs and selection of the 12-review comparison set. |
| [working](working/README.md) | Dated decision registers, evidence, analysis and reproduction scripts. |
| [07_Proposals](07_Proposals/README.md) | Separate new-dimensions proposal awaiting a team decision. |
| [Earlier abstract and introduction](Clinical_AI_Abstract_and_Introduction_Updated.docx) | Preserved historical source; valid material is reused in the full manuscript. |

## Repository layout and local files

Git tracks the complete `Agentic_AI_Clinical/` submission folder, including PDFs. It also keeps the workbooks, manuscript sources, indexes, evidence records, editable SVGs and reproduction scripts. Outside the submission folder, PDFs, PNGs and compressed exports remain ignored, along with archives, backups, extracted full text, render previews and installed dependencies. [LOCAL_ASSETS.csv](LOCAL_ASSETS.csv) records filenames, sizes and SHA-256 hashes for the active local assets. After the submission files are committed and pushed, a clone includes the packaged PDFs and workbook links. Restore the separate ignored source libraries and other local assets at their recorded paths to run the full local checks. [Source_Inventory_2026-11-14.csv](Source_Inventory_2026-11-14.csv) is the existing source-fingerprint record used by the local validator.

`version_pre_edit/` is an untouched, ignored checkpoint. Keep a separate workspace backup: Git cannot recover ignored files. [ARCHIVE.md](ARCHIVE.md) explains the older archives. The dated paths under `working/` remain stable to preserve script and workbook references; local scratch exports stay under ignored `outputs/` and `tmp/`.

Combined local figure sets already include the 17 historical taxonomy trees, the 15 Phase 3 taxonomy pages, the 11-page historical atlas and the four Phase 3 comparison figures. `05_Charts/Historical_Charts_38.pdf` combines the nine standalone historical charts; rebuild it with `python scripts/combine_historical_charts.py` after restoring their PNGs. See [the chart guide](05_Charts/README.md).

Install Python dependencies with `python -m pip install -r requirements.txt`, then run `python scripts/check_repository.py`. This default check works without the ignored PDFs and caches. Run `python scripts/check_repository.py --local` for full local asset hashes and workbook PDF links. See [COMMITTING.md](COMMITTING.md) before committing or pushing; the cleanup preserves published Git history, which still contains previously committed binaries.

## Historical extraction snapshot from 13 November 2026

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

The `Included studies (38)` sheet records membership of that historical snapshot. Use the Phase 2 registry above for current selected membership. Original P identifiers retain gaps; new records receive P46 onward without reusing earlier IDs. The download checklist retains its historical worksheet name `45 included papers` and its 38 original source entries.

The historical taxonomy combines nine review-derived dimensions with D10-D14: clinical meaning preservation, human-AI error complementarity, model-provider diversity, scoring-method dependence and evaluator-context dependence. Its old 0, 0, 1, 0 and 0 counts are superseded by the Phase 3 extraction: meaning-specific error analyses are present, and P24 does not isolate a provider-diversity effect. The fourteen constructs are retained with explicit evidence levels. The separate proposal in 07_Proposals has not replaced these definitions.

The supplied explanation documents why E8 needed amendment: 18 of the original included reports were coded retrospective, while 33 reports were excluded under the prospective/RCT rule. E8 is now withdrawn. Ten of the previously unretrieved reports had PDF candidates in the local archive; nine were included and one remained pending at Phase 2; the user excluded that last report at the 27 November closure. Two included reports are from IEEE. Several extraction fields remain provisional; preserve distinctions between Not reported, Not applicable, Not evaluated and No.

The extraction workbook retains 9 main feature rows with classified reports in at least 19 of the 38 studies. Only `Described`, `Evaluated`, and explicit negative classifications count. `Source evidence`, `Not established`, and background or proposed-only passages do not count as classified feature reporting. Independent checking remains pending. D10-D14 and the checking fields remain exempt from the frequency cutoff. This display reduction leaves the taxonomy framework and existing chart counts intact; removed fields must not be interpreted as absent from the underlying studies.

## Local PDF links

The six source workbooks contain 385 local PDF hyperlinks, repaired to the existing filenames during Phase 2. Keep the folders together when copying or cloning the repo. The links are relative to each workbook. Existing DOI and PubMed references remain available; new included records also have clickable titles in the screening sheet. No PDF was renamed.

In the review-comparison workbook, click a title in column D to open its PDF from `review-papers/`. Published titles are recorded separately from filenames, including R09's previously omitted subtitle. R28 remains historical context outside the 27-review comparison. The review library includes surveys and preprint versions; see [Review_Registry.csv](working/phase2_2026-11-26/Review_Registry.csv) for type and version distinctions.

## Reproduce the atlas

The atlas builder uses matplotlib, numpy and openpyxl:

```powershell
python -X utf8 05_Charts/Visual_Atlas/build_visual_atlas.py
```

See the [atlas guide](05_Charts/Visual_Atlas/README.md) for chart sources, counting rules and interpretation limits.
