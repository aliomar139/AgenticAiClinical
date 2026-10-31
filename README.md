# Agentic AI in clinical medicine

A systematic literature review of clinical AI agents, with a secondary comparison of clinical large language model applications. The review covers publications from 2023 onward.

## Start here

| Open | Purpose |
| --- | --- |
| [Current report](outputs/current_visuals_and_prisma/Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf) | 19-page overview of the cohort, provisional PRISMA process, reporting coverage and research questions. |
| [Doctor-format extraction](outputs/doctor_format_v2/Clinical_AI_Doctor_Format_Yes_No_v2.xlsx) | Two sheets: systematic reviews and research reports; grouped Yes/No values and numerical counts. |
| [Detailed extraction](outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx) | Component evidence, source locations and checking status. |
| [Outputs by topic](outputs/current_visuals_and_prisma/grouped/README.md) | Figures paired with their source tables and supporting notes. |
| [Working manuscript](docs/Clinical_AI_Abstract_and_Introduction.md) | Draft abstract and introduction; a Word version is in docs/. |

## Current evidence

| Item | Current scope |
| --- | --- |
| Active research reports | 130: 100 primary agentic and 30 secondary clinical LLM reports |
| Related-work reviews | 23 systematic reviews and meta-analyses, kept separate |
| Active taxonomy | 46 comparison groups across nine core dimensions plus AD01-AD05 |
| Clinical topics | Eight, with same-topic reports adjacent in both workbooks |
| Historical pilot | 46 reports; original 94-field evidence preserved |

These are report counts. Unique investigations, independent extraction checking and final eligibility decisions remain open. The [current cohort ledger](outputs/feature_extraction/Current_Extraction_Cohort.json) controls active membership; source folders retain their historical locations. Read the [applied relevance audit](research/relevance_audit/Extraction_Cleanup_Applied.md) for transfers, methods-only papers and holds.

## Repository map

| Folder | Contents |
| --- | --- |
| [outputs/](outputs/README.md) | Current PDF, extraction workbooks, figures, source tables and selection records. |
| [docs/](docs/README.md) | Manuscript drafts, shareable documents and supplied reference material. |
| [papers/](papers/README.md) | Canonical PDF/Markdown sources and the library catalogue. |
| [research/](research/README.md) | Taxonomy definitions, pilot findings, relevance audit and evidence. |
| [research/tools/](research/tools/README.md) | Maintained report, validation and selection tools. |
| scripts/ | Document-building and repository-navigation utilities. |

The four distinct professor reference PDFs are in [docs/reference/professor_papers/](docs/reference/professor_papers/README.md). Local superseded outputs and migration scripts live under ignored archive/; the [cleanup record](research/maintenance/README.md) records their locations.

## Maintaining the outputs

Run commands from the repository root:

```powershell
python research/tools/prisma/build_complete_pdf.py
python research/tools/prisma/validate_clean_pdf.py
python research/tools/prisma/review_and_group_outputs.py
python scripts/check_repository.py
```

The PDF builder checks the active cohort and reaggregates all 5,980 grouped codes from the detailed evidence. Navigation groups link to one stored copy of each file. Historical selection registers and pilot results retain their original denominators.
