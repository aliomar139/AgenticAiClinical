# Clinical LLMs and agents

This project builds a framework for comparing LLM and agent applications in clinical healthcare, especially consultations and clinical workflows. It follows the professor's systematic-review method: group specific features into dimensions, define how to extract each one, then fill those fields from original research papers.

## Current progress

Updated 28 October 2026.

1. **Review types restricted.** The main collection now has 24 candidates: systematic reviews, meta-analyses and surveys only. Twenty-five former main candidates were excluded. Other permitted-type context records stay separate; quality appraisal remains pending.
2. **Feature definitions refined.** The form follows the professor's structure. The refined selection has 85 comparison fields in nine dimensions, plus twelve paper-information fields. Four further template-derived details remain optional. The retained review types are our evidence base; excluded reviews no longer contribute to the framework. The next task is agreeing on the framework before searching for original studies.
3. **Earlier pilot retained locally.** Seven original papers were tested using a previous form; those marks have not been copied into the revised categories.
4. **Refinement retest completed.** Six varied existing studies were used to check the clarified definitions. The wider comparison reassesses existing evidence from 46 clinical examples; agent/workflow (21) and documentation (17) groups overlap. Unchanged fields reuse prior checked evidence and unresolved cells stay unknown. The selection remains 85 fields plus four optional details. Team wording review comes before the planned original-study searches and PRISMA work.

## Working files

| Location | Purpose |
| --- | --- |
| [Feature dictionary](research/dimensions.md) | Dimensions, specific features, definitions and filling rules. |
| [Pilot results](research/pilot_results.md) / [Excel checklist](outputs/refined_framework_retest_20261028/feature_checklist.xlsx) | Results for every feature, paper-by-feature marks and source-page evidence. Unknown marks do not mean absence. |
| [Review collection](research/review_collection.md) | Review candidates, scope and unresolved source questions. |
| [Paper library](papers/README.md) | Current working review set and original-study candidate location. |
| [Review texts](reviews_md/INDEX.md) / [original-study candidates](non_reviews_md/INDEX.md) | Source Markdown for extraction. |
| research/evidence | [Current framework evidence](research/evidence/framework.json) and [source registry](research/evidence/review_registry.json). |

## How the comparison works

Category rows record what applies, while descriptive rows hold values such as model names, users and settings. Evaluation rows record the measure and result. A paper can use text without images, or one agent without a team; it does not need every option to fit the framework.

Keep Not reported separate from Explicitly no and Not applicable. Distinguish simulations and retrospective evaluations from observed clinical use, and do not treat a proposed safeguard as an implemented one. Features need support within the relevant type of system rather than appearing in every paper.

## Local reference material

Git excludes the raw PDF collections, professor reference workbooks, local handoff notes and archive. The selected_reviews folder contains only the selected PDFs. Excluded review PDFs remain in the ignored local archive; excluded Markdown texts remain in their original folders as ignored, untracked local references. The archive also preserves snapshots, superseded frameworks, earlier pilots, old search exports and source PDFs. The sources directory was retired because the current work uses the supplied source texts and source registry.

The professor's reference collection remains under systematic-review-health/Health Systematic Review_O locally. Both its workbook and the older root workbook stay unchanged. Git tracks the 24 canonical working review PDFs under papers/selected_reviews so team members can inspect the same sources. Once original-study screening identifies the papers to use, add their PDFs to the curated paper library too. Raw downloads and superseded versions stay in ignored folders.
