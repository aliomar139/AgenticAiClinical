# Project completion report

Updated 27 November 2026. Phases 5 and 6 assemble the manuscript and requested submission files from the reconciled 85-report collection. The package preserves the scientific extraction and explicitly discloses methodological gaps; file completion is not independent clinical validation.

## Initial assessment and structure

The project already contained the original numbered research folders, primary/review source libraries, 85-report decision and evidence registers, two Phase 3 workbooks and a Phase 4 PRISMA/methodology report. The standalone abstract/introduction still described the historical 38-report snapshot. No full `paper.docx` or assembled primary/review PDF package existed. `version_pre_edit/` held the protected checkpoint and remained outside Git.

The original active paths remain: `01_Search_and_PRISMA/` through `07_Proposals/`, `research-papers/`, `review-papers/` and dated `working/` folders. The archive, source-text caches and backups remain outside the submission directory.

## Final submission structure

```text
Agentic_AI_Clinical/
  Research_papers/
    [85 original PDF filenames]
    Paper_Titles.txt
  Full_taxonomy.xlsx
  Taxonomy_By_Category.xlsx
  Prisma.pdf
  paper/
    SLRs/
      [27 original PDF filenames]
    paper.docx
```

The exact package contains 117 required files. No scripts, backups, intermediate data, images, completion reports or README files belong inside it. The former package README has moved to [docs/Submission_Guide.md](docs/Submission_Guide.md). The [manifest](working/phase5_6_2026-11-27/Submission_Manifest.csv) records relative paths, byte sizes and SHA-256 values for the required files.

## Work completed

Created the full editable manuscript with the retained title and four research questions. Valid introductory paragraphs were reused with updated citations; the abstract, selection counts, taxonomy analysis and conclusions now describe 85 reports. The paper contains the requested nine main sections, clinical/model/dataset synthesis, 11 task-group comparisons, explicit RQ answers, future directions and limitations. Appendices provide the full 85-report catalog, comparison of all 27 contextual reviews and exact saved search strings.

Created six evidence-based figures: current PRISMA flow, general taxonomy, task distribution, evidence-reporting matrix, dataset-access distribution and four-panel within-report comparison. Three numbered tables cover task comparability, all selected reports and all contextual reviews. Source data, figures, builders, reference mapping and claim/evidence notes remain under `working/phase5_6_2026-11-27/`.

Copied 85 selected primary PDFs and all 27 collected review PDFs into the required final paths. The exact-title list matches the selected registry. Seven excluded original PDFs remain preserved in the source library outside the package. All published PDF filenames and bytes are preserved; no naming exception was authorized or used.

Updated only the two current workbooks' PDF relationship targets so all 1360 links resolve inside `Research_papers/`. No sheet content, formulas, cached numeric values, styles, dimensions, tables, native charts or other OOXML parts changed. [Workbook_Link_Changes.json](working/phase5_6_2026-11-27/Workbook_Link_Changes.json) and ignored backups support the before/after comparison.

Retained the existing PRISMA PDF unchanged. Updated live repository guides, indexes/checksums and the handoff. No new search was run, no new clinical AI experiment was performed and no eligibility decision or scientific taxonomy assignment changed.

## Selection and PRISMA

The collection reconciles as 339 PubMed + 203 IEEE records = 542 identified; three duplicates; 539 title-screened; 277 title exclusions; 262 abstracts; 25 abstract exclusions; 237 reports sought; 104 not retrieved; 133 recorded at assessment; 48 exclusions and 85 selected reports, with zero pending candidate decisions.

The 48 comprise E1 9, E3 7, E4 2, E5 1, E7 1 and 28 C2 closures. C2 is user-directed closure of unresolved eligibility, not a newly proven scientific criterion failure. The 104 not-retrieved reports are separate. Historical abstract transitions reopened 80 exclusions and added one new exclusion, a net reduction of 79. The full row-level trail and exclusion justifications remain in the [Phase 4 audit](working/phase4_2026-11-27/PHASE4_REVIEW.txt) and [48-report exclusion list](working/phase4_2026-11-27/Full_Text_Exclusions_48.csv).

The 133 assessment-stage records do not prove complete independent full-text adjudication. Six of the 20 criterion-coded exclusions cite abstracts only and three lack detailed locators; 12 C2 exclusions cite abstracts only. The manuscript and diagram disclose this limitation rather than inventing screening activity.

## Taxonomy and reference structure

Retained all 14 adopted dimensions and their Phase 3 definitions: clinical purpose/users, inputs, outputs/interaction, model/knowledge, agent design, clinical integration/use, evaluation design, outcomes, safety/oversight, meaning preservation, human-AI error complementarity, provider diversity, scoring dependence and evaluator context. No dimension was added, removed or merged in Phases 5-6. Separate proposals remain distinct.

The professor's `Systematic_ReviewO` reference had already informed the paper-column extraction layout and category/frequency organization in Phase 3. Packaging preserves that adaptation without copying unrelated taxonomy categories. Both workbooks retain all 1190 synchronized report-by-dimension classifications.

## Dataset model and comparison findings

Evaluation-data access is restricted institutional in 36 reports, mixed in 15, open research data in 15, credentialed clinical data in nine and Not Reported in ten. These categories describe data access rather than code licensing. Patient counts, cases, notes, question pairs, trials and expert ratings are not combined into a patient total. Reused resource names do not establish compatible datasets or independent cohorts.

Role-staged teams account for 36 reports, single tool-using agents 22, dynamic teams 16, hybrid symbolic teams six, single conversational agents three and incompletely reported architecture two. Agency during development/prompt optimization is distinguished from clinical inference. Report-specific author model-selection reasons remain separate from review interpretations.

The eleven comparison groups are diagnostic reasoning; risk/prediction; treatment recommendation; radiotherapy planning; documentation/report quality; patient education/support; clinical queries/calculations; information extraction; clinical-trial matching; medication safety; and workflow/imaging assistance. No incompatible metrics are pooled or ranked globally.

Key within-report comparisons preserve conditions and negative/neutral results: P6's agent-versus-full-context concordance gain does not establish superiority over skill-RAG overall; P11 does not isolate a significant MDT benefit; P13's three-stage clinical F1 declines; P37 reports no significant reporting-quality gain; P99's task-specific tools reduce calculation errors. P52/P53 may share a 62-patient radiotherapy cohort. The paper explains why these results do not prove a universal multi-agent advantage.

## References and source checks

The manuscript uses IEEE-style numbered references in first-citation order. All 114 references are cited and mapped to genuine source records: 85 primary reports, 27 contextual reviews and two reporting-guideline papers. All 85 primary titles and 27 review titles match normalized text from the first two PDF pages. Seventy-nine primary-report DOI strings occur in the inspected opening pages; six selected records have no DOI supplied, so none was invented. Existing Phase 2 PubMed and DOI metadata checks remain available; a new live verification of every bibliographic field was not performed.

Review analysis distinguishes surveys, systematic reviews and the preserved preprints R06/R23. All 27 are packaged for context, while 12 meet the existing five-of-nine taxonomy breadth cutoff. Corpus sizes in the comparison table are author-reported units with source pages. Where no unambiguous aggregate was extracted, the table states that limit instead of counting bibliography entries as studies.

## Validation evidence

The dedicated [submission validator](working/phase5_6_2026-11-27/validate_submission.py) checks required structure, exact titles/IDs, taxonomy denominators, reference coverage/order, figure/table references, DOCX XML integrity, file identities and local workbook-link resolution. [Native Excel validation](working/phase5_6_2026-11-27/native_excel_validation.json) opened both workbooks with 85 selected reports and zero pending decisions. A disposable category-workbook copy passed input-change/recalculation/restore testing: its frequency changed from 8 to 7 and returned to 8. The packaged workbooks were opened read-only.

Native Microsoft Word rendered the final manuscript to 32 pages. All pages underwent visual inspection; the last five changed pages were reviewed again against the final render. The rendered input copy has the same SHA-256 hash as the packaged manuscript. The packaged DOCX contains editable paragraphs and tables with six embedded figures; it has no document protection. The standard LibreOffice renderer was unavailable on this Windows installation, so native Word supplied the PDF preview. Preview PDFs and PNGs remain outside the package. [Final validation results](working/phase5_6_2026-11-27/validation_results.json) record the package and preservation checks.

The checkpoint audit verifies the exact path set and SHA-256 hashes of all 171 files in `version_pre_edit/`. Original source-PDF hash checks cover all 119 published PDFs; 112 packaged copies retain their original filenames and hashes. No checkpoint file is edited, moved or added.

The final local repository, Phase 3, closure, Phase 4 and submission checks passed. A clean snapshot containing only commit candidates also passed the default repository and submission validators without ignored PDFs, PNGs or text caches. All 32 Word-rendered manuscript pages were visually reviewed; the rendered input copy matches the final DOCX hash. Git whitespace validation passed.

## Remaining scientific limitations and incomplete requirements

Independent eligibility/extraction verification, formal design-specific risk-of-bias appraisal, reporting-bias/certainty assessment, publication-status verification and related-cohort adjudication remain outstanding. All original Reviewer 2 fields were blank. AI-assisted checks do not substitute for independent human or clinical review, and 85 reports are not 85 verified independent studies.

Original database run receipts, exact export settings and complete full-text-exclusion locators are missing from the inspected records. E8 withdrawal and C2 closure are post hoc decisions. Retrieval loss and unresolved source discrepancies can affect coverage and interpretation. These gaps require original evidence or substantive review; generating the manuscript cannot complete them honestly.

The deliverable files and analysis can be completed, but claims of full PRISMA compliance, comprehensive independent quality appraisal, clinical validity or publication readiness would exceed the evidence. The manuscript and package are prepared for academic review with these limits explicit. No commit, push, submission or publication is performed as part of Phases 5-6.
