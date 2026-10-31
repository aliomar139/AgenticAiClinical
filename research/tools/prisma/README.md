# Report and selection tools

## Current report workflow

```powershell
python research/tools/prisma/build_complete_pdf.py
python research/tools/prisma/validate_clean_pdf.py
python research/tools/prisma/review_and_group_outputs.py
```

| Tool | Purpose |
| --- | --- |
| build_complete_pdf.py | Stable entry point to build_clean_pdf.py; produces the current 19-page A4 report. |
| build_clean_pdf.py | Read the active workbook/cohort, verify component aggregation and draw vector charts. |
| validate_clean_pdf.py | Render every page and check text bounds and line overlap; save results under checks/. |
| review_and_group_outputs.py | Verify 121 source-table rows and refresh navigation groups without copying artifacts. |
| generate_current_visuals_and_prisma.py | Rebuild standalone figures and source tables, then call the same clean PDF builder. |

## Historical selection and assessments

The historical search/selection register is preserved as source JSON. Its old builder was retired because it recreated obsolete listings and checks. record_pilot_papers_agentic_eligibility.py and record_secondary_llm_eligibility.py reproduce recorded assessments; they do not make new eligibility decisions. Their denominators differ from the later 130-report extraction. Preserve original inputs and review changes before replacing records.

The old presentation renderer, old primary-flow renderer and manually typed markdown generator were retired because they could recreate superseded counts or layouts. Their source remains in archive/repository_cleanup_2026-10-31/retired_generators/. Current resources are listed in the [outputs guide](../../../outputs/README.md).
