# Systematic review of clinical LLMs and AI agents

This project aims to produce a systematic review of clinical large language models (LLMs) and AI agents, using review papers and original research papers. We want to compare what the literature covers, identify gaps, assess the five selected comparison additions and write the review paper. An LLM is a language model that processes or generates text. An AI agent is a system that can choose steps or use tools to carry out a task.

Collecting features and filling the comparison tables are phases of this larger project. The framework is the feature set together with the rules for recording what each paper reports. It gives us a consistent way to compare papers and study gaps in their coverage.

We started with review papers because each review brings together findings from many research papers. We extracted features from the reviews, then tested how well those features describe a set of 46 clinical research papers. We will use this set to record information from papers selected through a formal search and screening process. We will then compare the findings, investigate gaps and develop the proposed contribution. The final proposed set from the research-led check contains five comparison additions: preservation of clinical meaning, human–AI error complementarity, model-provider diversity in agent teams, dependence on the clinical scoring method, and evaluator-context dependence. The separate assessment now contains extracted findings for every selection, including numerical or directional comparisons. The five selections are settled and integrated as proposed additions. Their contribution concerns focused comparisons; we do not claim that the broad concepts are wholly absent from earlier reviews. See the [additional-feature assessment](research/additional_feature_assessment.md) for the proposals, source passages and related prior review coverage.

**To read the current feature set, open [Feature_framework_and_paper_test.xlsx](outputs/Feature_framework_and_paper_test.xlsx), then Feature results.** After selecting papers, use the separate [Paper_feature_extraction_template.xlsx](outputs/PRISMA/Paper_feature_extraction_template.xlsx) to record their information.

## The phases of the project

| Phase | Purpose and current position |
| --- | --- |
| Learn from existing reviews | Identify the dimensions and features already discussed. We have collected the sources and recorded feature evidence; source checks remain unfinished. |
| Test the feature set | Use 46 research papers to see how well the features describe studies. We have an initial test and an agreed feature set, with unresolved evidence still to check. |
| Select and examine research papers | Complete the formal search and screening, then fill the extraction table for included papers. This phase remains ahead. |
| Compare coverage and assess additional features | The final five additions are integrated into the framework and extraction forms, with findings already extracted. Keep this set and use the recorded comparison boundaries. |
| Write the review | Draft the abstract, then develop the full manuscript, including the methods, findings, proposed dimensions and limitations. Update the abstract as the findings become firm. |

The review protocol still needs to state the final scope for review papers and original studies, and how we will compare their evidence. Their records and findings should remain distinguishable, including where a review covers a research paper already in our collection.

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

The blank extraction template gives each part its own row: 87 rows within the main groups, plus the two supplementary rows. This keeps separate values and evidence from being mixed together.

## Which review papers we used

The selected library has 28 sources: 27 clinical-review candidates and one historical survey used only for context. The review types accepted as active evidence are:

| Type | Meaning |
| --- | --- |
| Systematic review | Uses stated methods to search for, select and summarize studies. |
| Meta-analysis | Statistically combines results from several studies. |
| Survey | Gives a broad account of a field, its approaches or systems. Here, survey means a review article, not a questionnaire. |

A systematic review may also include a meta-analysis.

Scoping, rapid, narrative and conceptual reviews, and reviews with an unconfirmed type, do not supply active feature evidence under our current rules. These rules describe the feature-development phase; the final review scope still needs to be written in the protocol. Review type and review quality are separate checks. See [review_selection.md](research/review_selection.md) for the source list and decisions.

## What we have done

1. Organized the review sources and clinical research papers, keeping original files and evidence.
2. Extracted candidate features from eligible reviews and linked features to supporting review passages.
3. Ran an initial feature test, also called a pilot, on 46 clinical research papers. This checked how well the features describe papers and exposed missing or unclear reporting. It does not mean all 46 papers are themselves pilot studies.
4. Agreed the current set of common and specialized features, with a decision and reason for every original candidate. Reporting counts show what we have confirmed so far; extraction remains incomplete.
5. Prepared the review documents and a blank extraction workbook in the professor's layout. It has features in rows, papers in columns and a How to fill sheet. No papers are prefilled as final included studies.

## Repository structure and important files

```text
outputs/              Feature workbook and blank paper extraction template
docs/                 Review tables and dimension diagram
  reference/          Unchanged originals used as layout templates
research/             Definitions, review rules and initial test results
  evidence/           Underlying records, source evidence and CSV files
papers/               Review sources, research papers and local references
archive/              Local backups, earlier versions and checking records
```

| File | What it is for |
| --- | --- |
| [Feature_framework_and_paper_test.xlsx](outputs/Feature_framework_and_paper_test.xlsx) | Current features, definitions, decisions and evidence from the 46-paper test. Feature results is the starting sheet; Proposed results contains the filled findings for AD01–AD05. Candidate audit records decisions for the original candidate features. |
| [Paper_feature_extraction_template.xlsx](outputs/PRISMA/Paper_feature_extraction_template.xlsx) | Blank form for papers selected after screening. Start in Extraction cell F1. Enter a status, value or result, and source page for each feature. |
| [Review_dimensions_and_features.docx](docs/Review_dimensions_and_features.docx) | Review dimension tables and a diagram showing how the dimensions group related features. |
| [Proposed_comparison_dimensions.docx](docs/Proposed_comparison_dimensions.docx) | Definitions, component features, recording rules and research findings for the final five additions. |
| [Features_reported_in_reviews.xlsx](docs/Features_reported_in_reviews.xlsx) | Values and descriptions recorded from the selected reviews. |
| [Review_scope_and_comparability.xlsx](docs/Review_scope_and_comparability.xlsx) | What each selected review covers and how well its scope supports comparison. |

For detailed guidance, read [feature_definitions.md](research/feature_definitions.md). The [feature_test_results.md](research/feature_test_results.md) page explains decisions and limits of the initial test. The [evidence guide](research/evidence/README.md) explains the underlying data files, and the [paper library guide](papers/README.md) shows where to find source texts and PDFs. Some reference files and all archive files stay local rather than being shared through Git.

## What remains

1. Write the review protocol, including the review and research-paper scope, search strategy and eligibility rules: where to search, what to search for, and which papers qualify.
2. Search and screen papers against those rules. PRISMA is the reporting guidance we will use to show how records were found, screened, excluded and included. The 46 initial test papers are not automatically the final included studies.
3. Fill the extraction table for included papers and arrange checking by a separate reader. Extraction means reading a paper and recording what it reports, with a source page or section. A separate reader must also check the existing feature decisions and unresolved source readings; this independent verification remains unfinished.
4. Compare the evidence and gaps across reviews and research papers. Use the final assessment and the filled Proposed results sheet. For AD01–AD05, record the specific comparison, supporting passages and overlap with existing features. Check prior review coverage separately before claiming a new contribution. Record the evidence and reasoning for any changes.
5. Draft the abstract and continue with the full review manuscript. Explain the methods, findings, existing dimensions, proposed contribution and limitations. Keep proposed ideas separate from findings established by the included papers.

An evidence status tells us whether information was described, measured, explicitly absent, unreported, unclear or outside the study's scope. A blank means unfinished work. Not reported does not prove absence, and Not applicable needs a reason. The How to fill sheet explains each status. Counts from incomplete checks do not establish how common a feature is across all clinical AI research.

The next research task is to write the search strategy and eligibility rules.
