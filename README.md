# Clinical LLMs and agents

This project builds a framework for comparing LLM and agent applications in clinical healthcare, especially clinics, consultations and clinical workflows. It follows the professor?s extraction approach: dimensions group specific features, each feature has a definition, and original studies supply the comparison values.

## Current progress

Updated 28 October 2026.

- Review evidence is restricted to systematic reviews, meta-analyses and surveys. The selected library has 27 clinical-review candidates and one historical non-LLM survey. Other reviews remain reference/context only.
- The working framework now has 75 main comparison fields across nine dimensions, twelve paper-information fields and twelve optional details. Two former standalone rows are folded into task/workflow descriptions.
- All 46 provisional clinical examples received a targeted source audit. It combines fresh checks with earlier evidence; many individual cells remain unresolved. Counts show confirmed reporting, not confirmed absence in the other papers.
- The eight moves to optional have now received a 368-cell targeted recheck across 46 papers; all remain optional, with revised counts. Independent verification and broader unresolved cells remain. Later database searches and PRISMA selection are separate work.

## Working files

| File | Purpose |
| --- | --- |
| [Paper library](papers/README.md) | All source PDFs, Markdown texts, selection groups and local references. |
| [Feature definitions](research/dimensions.md) | Current dimensions, fields and applicability rules. |
| [Review collection](research/review_collection.md) | Permitted source types, selected reviews and context records. |
| [Pilot results](research/pilot_results.md) | Current feature counts, keep/optional/merge decisions and limitations. |
| [Excel checklist](outputs/clinical_feature_test_20261028/feature_checklist.xlsx) | Ranked results, paper-by-feature marks, definitions and source evidence. |
| [Clinical feature audit](research/evidence/clinical_feature_test.json) | Source values, page evidence, corrections and paper-level audit notes. |
| [Framework evidence](research/evidence/framework.json) | Allowed review observations and source mappings. |
| [Review registry](research/evidence/review_registry.json) | Review identities, current paths, types and scope. |
| [Library manifest](papers/library_manifest.json) | Current locations and group membership for all library records. |

## Paper groups

Reviews are split into selected and not selected. Research-paper candidates are split into provisional clinical examples and other candidates. Each group has pdf/ and md/ folders. These original-study groups do not constitute final PRISMA inclusion or exclusion.

The [library guide](papers/README.md) explains what Git tracks. Selected source pairs and clinical-example source pairs are shared with the team. Excluded/local reference material stays on disk and is ignored. The professor?s collection, earlier study PDFs, duplicate downloads and original import records are under papers/reference. Historical work stays under archive. HANDOFF.md is local-only.
