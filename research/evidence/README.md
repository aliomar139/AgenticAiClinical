# Evidence files

**Open [Feature_framework_and_paper_test.xlsx](../../outputs/Feature_framework_and_paper_test.xlsx) to read the framework.** Use this folder when you need the underlying records.

| File | What it contains |
| --- | --- |
| [framework.json](framework.json) | Feature definitions, review links and the current feature selection. |
| [clinical_feature_test.json](clinical_feature_test.json) | Values, source evidence, statuses and check records for the 46-paper feature test. |
| [review_registry.json](review_registry.json) | Review names, types and scope. |
| [additional_review_matches.json](additional_review_matches.json) | Targeted links between added clinical reviews and existing features. These checks do not cover every topic in each review. |
| [exports/](exports/) | Feature decisions, paper checklist and the earlier eight-feature recheck CSVs. |

`refined_framework_retest.json` records an older test with 85 fields and 76 profiles. Keep it as history. Use the main workbook for the current framework. The eight-feature recheck also records an earlier check by the same assistant; it is not independent verification.

Keep all 89 candidate records and their original IDs. Each part of a grouped row needs its own value, evidence status and source page. These files contain the underlying data; use the feature workbook and the guides for the readable explanation.

Before using counts, read the [initial test limits](../feature_test_results.md). Missing evidence does not prove absence. Check inputs and output paths before running older scripts in `archive/`, because they can overwrite later work.
