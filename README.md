# Clinical LLMs and agents

This project builds a framework for comparing LLM and agent applications in clinical healthcare, especially clinics, consultations and clinical workflows. It follows the professor?s extraction approach: dimensions group specific features, each feature has a definition, and original studies supply the comparison values.

## Current progress

Updated 28 October 2026.

- Review evidence is restricted to systematic reviews, meta-analyses and surveys. The selected library has 27 clinical-review candidates and one historical non-LLM survey. Other reviews remain reference/context only.
- The working framework has 85 comparison fields across nine dimensions, twelve paper-information fields and four optional details. It has not been frozen as a validated final instrument.
- Full testing remains unfinished. The main provisional comparison has 46 clinical examples. Earlier work was a targeted pass, followed by a closer six-study check; many cells remain unresolved.
- The next task is completing the paper-by-feature extraction across the existing clinical examples before claiming full coverage. Later database searches and PRISMA selection are separate work.

## Working files

| File | Purpose |
| --- | --- |
| [Paper library](papers/README.md) | All source PDFs, Markdown texts, selection groups and local references. |
| [Feature definitions](research/dimensions.md) | Current dimensions, fields and applicability rules. |
| [Review collection](research/review_collection.md) | Permitted source types, selected reviews and context records. |
| [Pilot results](research/pilot_results.md) | Existing targeted checks, limitations and new review alignment. |
| [Excel checklist](outputs/refined_framework_retest_20261028/feature_checklist.xlsx) | Paper-by-feature marks, definitions and page cues; unresolved is not absent. |
| [Framework evidence](research/evidence/framework.json) | Allowed review observations and source mappings. |
| [Review registry](research/evidence/review_registry.json) | Review identities, current paths, types and scope. |
| [Library manifest](papers/library_manifest.json) | Current locations and group membership for all library records. |

## Paper groups

Reviews are split into selected and not selected. Research-paper candidates are split into provisional clinical examples and other candidates. Each group has pdf/ and md/ folders. These original-study groups do not constitute final PRISMA inclusion or exclusion.

The [library guide](papers/README.md) explains what Git tracks. Selected source pairs and clinical-example source pairs are shared with the team. Excluded/local reference material stays on disk and is ignored. The professor?s collection, earlier study PDFs, duplicate downloads and original import records are under papers/reference. Historical work stays under archive. HANDOFF.md is local-only.
