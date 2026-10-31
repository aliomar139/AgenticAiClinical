## Active extraction update, 31 October 2026

Current extraction contains **130 reports (100 primary, 30 secondary)** and **46 comparison groups**, sorted by topic.
- [**Consolidated Visuals & PRISMA Dossier (19-Page PDF)**](outputs/current_visuals_and_prisma/Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf)
- [**Complete Visuals, Figures & Source Tables Hub**](outputs/current_visuals_and_prisma/README.md)
- [Reviewed outputs grouped by purpose](outputs/current_visuals_and_prisma/grouped/README.md) | [Review findings](outputs/current_visuals_and_prisma/Output_Review.md)
- [Detailed extraction form](outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx) and [Doctor-format v2](outputs/doctor_format_v2/Clinical_AI_Doctor_Format_Yes_No_v2.xlsx)
- See [cleanup decisions](research/relevance_audit/Extraction_Cleanup_Applied.md) and [PRISMA count reconciliation](outputs/current_visuals_and_prisma/PRISMA_Reconciliation_and_Flow.md) for the archived records, 5 methods-only papers, and 5 eligibility holds. Historical 46-paper pilot results retain their original denominators. Full independent extraction checking remains pending.

# Systematic review of clinical LLMs and AI agents

The main subject is agentic AI in clinical medicine, with a secondary comparison of clinical LLM applications. The current extraction set contains [116 primary agentic reports](papers/non_reviews/primary_agentic/README.md) and [24 secondary clinical LLM reports](papers/non_reviews/secondary_clinical_llm/README.md). One related small-language-model comparator is kept separately, and one paper is held for implementation clarification. These are reports, not a confirmed count of unique investigations. The [PRISMA overview](outputs/Prisma/README.md) explains the selection and source records.


This project aims to produce a systematic review of clinical large language models (LLMs) and AI agents, using review papers and original research papers. We want to compare what the literature covers, identify gaps, assess the five selected comparison additions and write the review paper. An LLM is a language model that processes or generates text. An AI agent is a system that can choose steps or use tools to carry out a task.

Collecting features and filling the comparison tables are phases of this larger project. The framework is the feature set together with the rules for recording what each paper reports. It gives us a consistent way to compare papers and study gaps in their coverage.

We started with review papers because each review brings together findings from many research papers. We extracted features from the reviews, then tested how well those features describe a set of 46 clinical research papers. The current paper selection is now prepared, and we will use the agreed feature set to extract information from it. We will then compare the findings, investigate gaps and develop the proposed contribution. The final proposed set from the research-led check contains five comparison additions: preservation of clinical meaning, human–AI error complementarity, model-provider diversity in agent teams, dependence on the clinical scoring method, and evaluator-context dependence. The separate assessment now contains extracted findings for every selection, including numerical or directional comparisons. The five selections are settled and integrated as proposed additions. Their contribution concerns focused comparisons; we do not claim that the broad concepts are wholly absent from earlier reviews. See the [additional-feature assessment](research/Five_Comparison_Features_Evidence.md) for the proposals, source passages and related prior review coverage.

**To read the current feature set, open [Clinical_AI_Taxonomy_and_Pilot_Results.xlsx](research/Clinical_AI_Taxonomy_and_Pilot_Results.xlsx), then Feature results.** To extract the selected papers, use the separate [Clinical_AI_Feature_Extraction_Form.xlsx](outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx) to record their information.

## The phases of the project

| Phase | Purpose and current position |
| --- | --- |
| Learn from existing reviews | Identify the dimensions and features already discussed. Review sources and feature evidence are collected; some source/type checks and independent verification remain. |
| Test the feature set | Use 46 research papers to see how well the features describe studies. This initial test and the agreed taxonomy are preserved, including unresolved evidence rather than invented values. |
| Select and examine research papers | The primary search, selection records and secondary assessment are documented. The selected-set extraction form is populated for 116 primary and 24 secondary core reports; all entries still need source verification. |
| Compare coverage and assess additional features | AD01–AD05 are integrated into the taxonomy and forms, with targeted findings extracted. Whole-set comparisons, trends and research gaps still depend on completing extraction and appraisal. |
| Write the review | Develop the methodology, results, related work, discussion, limitations, references and visuals. The complete SLR manuscript remains to be written; revise the abstract as findings become established. |

The [selection methods](outputs/Prisma/Review_Selection_Methods.md) record the search and eligibility decisions, including later reassessments. The active review cohort and comparison matrix now follow the professor's SLR-only and 2023+ requirements. Keep review sources, primary agentic papers and secondary LLM findings distinguishable, including where multiple reports describe the same investigation.

## Dimensions, features and values

A **dimension** is a set of related features used to describe what a paper covers. Features can recur across papers, which lets us compare the papers using the same terms. A paper may cover several dimensions without reporting every feature in them.

For example, System and agent design is a dimension. Memory is one feature within it. A value for that feature might be “the system keeps information during one consultation.” The value tells us what that particular paper reports.

The review-derived part of the feature set uses nine dimensions:

| Dimension | What we record |
| --- | --- |
| Clinical purpose and users | The clinical task, intended users, patients and setting. |
| Clinical input data | The information given to the system and where it came from. |
| Outputs and interaction | What the system produces and how people interact with it. |
| LLM model and knowledge | The model, prompts, training and outside knowledge used. |
| System and agent design | System structure, agents, tools, memory and actions. |
| Clinical integration and use | How the system connects to clinical records and fits into care. |
| Study and evaluation design | How researchers tested the system and what they compared it with. |
| Safety and oversight | Errors, protections and human control. |
| Evaluation outcomes | The measured results for the system, users or patients. |

The nine review-derived dimensions are supplemented by five final proposed comparisons: clinical meaning preservation, human–AI error complementarity, model-provider diversity, scoring-method dependence and evaluator-context dependence. They are included as AD01–AD05 in the framework and extraction forms. Their selection is settled; complete novelty against prior reviews is not established.

## What common, specialized and rare mean here

**Common features** are the basic comparison items we check for every paper, such as clinical purpose and study design. This describes how we use the form; it does not mean every paper reports every item or every system has that capability.

**Specialized features** apply to particular systems or topics. Agent collaboration matters for agent teams, for example. Several topic sections can apply to one paper. Check each relevant feature and explain when it does not apply.

**Frequently reported** means we confirmed a feature in many of the papers we checked. **Rare** means we confirmed it in only a few of those papers. These descriptions concern our initial sample and current checks, not all research. A rare feature can still be important for its topic, so rarity alone does not remove it.

The form has 66 comparison rows: 23 common and 43 specialized. This includes the 61 review-derived rows and five final proposed additions. Some rows group related features, so 66 is not a count of atomic features. All 89 original candidate records remain, alongside five new definitions, AD01–AD05. The PRISMA form provides 92 main component rows and two supplementary rows. Frequency of use and duration of each interaction remain supplementary because their eligible-review links are unestablished.

The extraction form gives each component its own row: 87 original main-component rows plus five selected additions make 92 main rows, followed by two supplementary rows. This keeps separate values and evidence from being mixed together.

Primary agents and secondary LLM applications use the same common fields, then the specialized sections that apply. Explainability is recorded through **Explanation of decisions**; reasoning quality is assessed separately. A model's displayed reasoning is not automatically a faithful explanation. Agent-only fields are Not applicable when they truly do not apply; insufficient architectural reporting remains Not established.

## Which review papers we used

The active review cohort contains 23 systematic reviews and meta-analyses published in 2023 or later. Four broad surveys and Salem's 2015 historical survey now sit in `papers/reviews/not_selected/`. Older survey observations remain in a separate audit field and do not support active feature selection.

| Type | Meaning and use here |
| --- | --- |
| Systematic literature review | Uses stated methods to search for, select, assess and synthesize studies. This is the type of review we are writing and the focus of the assignment-facing Related Work list. |
| Meta-analysis | Statistically combines compatible study results. It can be part of an SLR; an SLR does not have to contain a meta-analysis. |
| Survey or narrative review | Gives a broader account of a field. Some surveys informed the original taxonomy, but they should not be presented as SLRs just because they are in the review library. Here, survey means a review article, not a questionnaire. |
| Scoping review | Maps the breadth of evidence, concepts and gaps. Keep it distinct from the focused SLR we are preparing. |

The current active cohort excludes surveys, scoping, rapid, narrative and conceptual reviews, plus records without established systematic methods. Review type and review quality remain separate checks. See [Review Paper Selection Criteria](research/Review_Paper_Selection_Criteria.md) for the original source list and decisions.

The assignment asks for publications from 2023 onward and a list of existing SLRs. All 140 core original-research reports have saved metadata years from 2023 through 2026, subject to the recorded metadata checks. The strict 23-review cohort is documented separately from historical and non-systematic review sources.

## What we have done

1. Organized review sources and original papers into named collections, retaining paired PDFs and page-anchored Markdown. Current records, older versions and supporting evidence are separated; older generated material is ignored by Git.
2. Extracted candidate features from the framework-development reviews and linked features to supporting passages. The taxonomy contains common and specialized features with definitions, applicability rules and recorded decisions.
3. Tested the features on 46 clinical research papers. This pilot checked whether the features describe the papers; it does not mean all 46 reports are themselves pilot studies. Their scientific findings remain preserved.
4. Integrated the five selected comparisons, AD01–AD05, with targeted evidence and qualifications. Their selection is settled; complete novelty across earlier reviews is not established.
5. Documented primary searches, screening, retrieval and later eligibility reassessments, and assessed all 26 secondary candidates. The selection contains 116 primary agentic and 24 secondary core reports, plus one separate comparator and one hold. Full selected-set extraction is not complete.

The original source exports cover PubMed, IEEE and Springer. Scopus was not run because access was unavailable. ResearchGate account creation and author requests are not documented. The [PRISMA selection methods](outputs/Prisma/Review_Selection_Methods.md) and [full decision register](outputs/Prisma/supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.md) preserve the actual work and limitations.

## Repository structure and important files

```text
README.md                         Project explanation, progress and next steps
research/                         Taxonomy, original pilot results and feature evidence
  evidence/                       Structured definitions, findings and source passages
  tools/prisma/                   Current register and flow rebuild scripts
outputs/
  current_visuals_and_prisma/  Consolidated PDF, SVG/PNG figures, source tables & PRISMA flow
  feature_extraction/             Populated taxonomy extraction workbook and instructions
  Prisma/                         Current flow, selection methods and secondary selection
    supporting_records/           Detailed registers, evidence, searches and checks
docs/                             Shareable Word explanations and review-comparison workbooks
  reference/                      Original supplied templates
papers/
  non_reviews/primary_agentic/     116 selected primary reports
  non_reviews/secondary_clinical_llm/  24 core reports, one comparator and one hold
  non_reviews/other/               Other excluded papers and context
  reviews/selected/               Framework-development review/context sources
  reviews/not_selected/           Background reviews
archive/                          Local migration snapshots and earlier versions, ignored by Git
```

| File | What it is for |
| --- | --- |
| [Clinical_AI_Taxonomy_and_Pilot_Results.xlsx](research/Clinical_AI_Taxonomy_and_Pilot_Results.xlsx) | Current features, definitions, decisions and evidence from the original 46-paper test. Start with Feature results; Proposed results contains AD01–AD05 findings. Preserve the historical evidence. |
| [Clinical_AI_Feature_Extraction_Form.xlsx](outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx) | Populated working form for 140 core reports. Open Extraction at F1. Features are rows, canonical R#### reports are columns, and all status fields remain Not checked pending source verification. |
| [Clinical_AI_Taxonomy_Definitions.docx](docs/Clinical_AI_Taxonomy_Definitions.docx) | Review-dimension tables and a diagram showing how dimensions group related features. |
| [Five_Selected_Comparison_Features.docx](docs/Five_Selected_Comparison_Features.docx) | Definitions, component features, rules and findings for the five selected comparisons. |
| [Review_Papers_Feature_Coverage.xlsx](docs/Review_Papers_Feature_Coverage.xlsx) | 23-row systematic-review and meta-analysis comparison matrix plus a blank primary-study extraction skeleton. |
| [Review_Papers_Scope_and_Comparability.xlsx](docs/Review_Papers_Scope_and_Comparability.xlsx) | Scope and comparability notes for the same 23 retained systematic reviews and meta-analyses. |
| [PRISMA overview](outputs/Prisma/README.md) | Entry point to the current primary flow, methods, selection register, source records and evidence. |
| [Secondary_Clinical_LLM_Selection.md](outputs/Prisma/Secondary_Clinical_LLM_Selection.md) | The secondary scope and all 26 assessment outcomes. There is no eight-paper limit. |
| [Paper_Library_Catalogue.json](papers/Paper_Library_Catalogue.json) | Canonical file paths, source hashes and paper-group membership. |

For detailed recording rules, read the [Clinical AI Taxonomy Guide](research/Clinical_AI_Taxonomy_Guide.md). [Pilot 46-Paper Feature Findings](research/Pilot_46_Paper_Feature_Findings.md) explains the initial test and its limits. The [five-feature evidence assessment](research/Five_Comparison_Features_Evidence.md) preserves the selected comparisons and their qualifications. The [research evidence guide](research/evidence/README.md), [paper library guide](papers/README.md) and [extraction instructions](outputs/feature_extraction/README.md) explain the supporting files.

The selected primary and secondary papers use one filename pattern: `R####_Author_Year_short_title.pdf` with a matching `.md`. The Paper Library Catalogue maps each filename ID to its report-register ID. The extraction workbook now displays canonical R#### filename IDs; review-comparison aliases R0143–R0165 map to the existing LIB#### review files. The [renaming map](outputs/Prisma/supporting_records/records/Workspace_File_Renaming_Map.md) resolves earlier filenames. Older generated versions live in ignored history/ or archive/; original search dates and publication years remain part of the provenance.

## What remains

1. Align the assignment-facing documentation: prepare exactly two consolidated notes, Existing SLRs / Related Work and Original Research Papers / Contributions. Keep the SLR-only 2023+ list distinct from broader taxonomy-development sources, and state the primary/secondary scope and selection amendments clearly.
2. Address collection and verification gaps honestly. Decide how to handle the unavailable Scopus search and inaccessible reports. ResearchGate account creation and author requests remain undocumented. Resolve flagged metadata and report-to-investigation relationships; do not report 140 documents as 140 unique studies.
3. Record team responsibilities and verify the populated extraction across all 140 core reports. Verify and reuse original pilot evidence where applicable; do not overwrite it or assume it completes the new set. Arrange separate-reader checking and suitable critical appraisal.
4. Compare the extracted findings by clinical task, population, system type and evaluation setting. Keep primary agents, secondary LLMs and the related model comparator distinguishable. Develop patterns, charts and evidence-supported gaps; preserve the AD01–AD05 definitions and check prior coverage before claiming novelty.
5. Write the SLR manuscript, including related work, methodology, results, discussion, contributions, limitations, references and visuals. The existing PRISMA diagram and taxonomy tables are supporting material, not a completed review or final synthesis.

An evidence status distinguishes described, measured, explicitly absent, unreported, unclear and outside-scope information. A blank means unfinished work. Not reported does not prove absence, and Not applicable needs a reason. Showing reasoning does not prove explainability or clinical validity. Counts from incomplete checks do not establish prevalence across all clinical AI research.

**The extraction form contains entries for 140 core reports (F–EO).** All 140 check statuses remain Not checked. Verify entries against source papers before treating extraction as complete. Use current report IDs while study linkage remains unresolved. P027 is a separate OPT-125M comparator; P030 remains held for implementation clarification.

The next task is to source-check and correct the populated feature extraction across all 140 core reports.
