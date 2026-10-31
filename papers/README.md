# Paper library

[Paper_Library_Catalogue.json](Paper_Library_Catalogue.json) maps source filenames and report IDs. [Current_Extraction_Cohort.json](../outputs/feature_extraction/Current_Extraction_Cohort.json) defines which reports currently enter the extraction and their analysis groups.

## Active analysis

- 100 primary clinical-agent reports and 30 secondary clinical LLM reports.
- 23 systematic reviews/meta-analyses used separately for related work and taxonomy coverage.
- Five methods-only reports and five new eligibility holds remain outside active extraction; the earlier secondary assessment also contains a separate hold and related comparator.

## Physical source folders

| Folder | PDF files | Role |
| --- | ---: | --- |
| [non_reviews/primary_agentic/](non_reviews/primary_agentic/README.md) | 116 | Historical source location; some reports have since transferred or left active extraction. |
| [non_reviews/secondary_clinical_llm/](non_reviews/secondary_clinical_llm/README.md) | 26 | Original secondary collection, including the earlier comparator and hold. |
| [reviews/selected/](reviews/selected/README.md) | 23 | Retained systematic reviews/meta-analyses. |
| [reviews/not_selected/](reviews/not_selected/README.md) | See folder | Background and non-selected review sources. |

Keep canonical PDF/Markdown filenames stable. R#### is a filename ID; the catalogue preserves links to earlier selection-register IDs. Current analysis membership follows the cohort ledger rather than physical folder counts. Professor writing references are in [docs/reference/professor_papers/](../docs/reference/professor_papers/README.md).
