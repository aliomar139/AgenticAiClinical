# Doctor-format comparison workbook, version 2

Open [Clinical_AI_Doctor_Format_Yes_No_v2.xlsx](Clinical_AI_Doctor_Format_Yes_No_v2.xlsx).

The workbook has exactly two sheets. **Review values** contains the 23 retained systematic reviews and meta-analyses. **Primary study values** contains the 140 current reports: 116 primary agentic reports and 24 secondary clinical LLM reports. These report counts do not establish the number of distinct underlying studies.

It uses the doctor's papers-as-rows layout and grouped taxonomy headings. The broad template dimensions are expanded into 94 individual feature columns, including AD01–AD05. Filter or sort **Yes features (n)** to compare reporting coverage. These totals are not quality scores or counts of effective clinical capabilities.

## Cell meanings

| Code | Research reports | Systematic reviews |
| --- | --- | --- |
| Yes | The current detailed extraction says Described or Evaluated. | A retained taxonomy observation maps the review to this feature. This can be an extraction field, classification or reviewed example. |
| No | The current extraction explicitly says no. | No unsupported negative codes were inferred from missing mappings. |
| NR | Not reported in the current extraction. | No retained feature mapping was located in the existing taxonomy evidence. This is not a new search of every review. |
| Unclear | Not established, proposed only, context only or mixed components. | Used if a future check cannot resolve the mapping. |
| N/A | The current extraction says not applicable. | Used if a future check establishes inapplicability. |

For descriptive fields, Yes means the information is documented. It does not retain the full category or actual result; consult the detailed evidence reference at the right of the table. For outcome fields, Yes does not mean performance improved. All original detailed text remains in the source workbooks.

## Numbers and sources

Years, included-review study totals and fixed runtime agent counts are stored as numbers. Estimates and mixed denominators retain a count qualifier. Variable or ambiguous agent counts remain Unclear; missing counts remain NR. Fixed agent counts exclude research evaluators, simulators and deterministic tools when the source extraction distinguishes them. The five-debater and optional-learner configurations retain their specific qualifier.

The four feature totals use Excel formulas and cover all 94 codes. Their sum is 94 for each row. No missing evidence was replaced with zero or No.

- Review feature flags: retained mappings in `research/evidence/Taxonomy_Feature_Definitions_and_Decisions.json`.
- Review study totals: `docs/Review_Papers_Feature_Coverage.xlsx`, Review values.
- Research feature flags and agent counts: `outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx`, Extraction.
- IDs, titles and source PDF filenames: `papers/Paper_Library_Catalogue.json`.

The workbook records no independent check for these converted rows. It preserves the draft status of the current extraction. Separate source verification is still required.
