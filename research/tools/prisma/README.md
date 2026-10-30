# Paper selection rebuild scripts

| Script | Purpose |
| --- | --- |
| build_current_paper_selection_register.py | Rebuild current primary and secondary report-decision records from preserved inputs. |
| render_primary_agentic_selection_flow.py | Render the primary-flow PDF from the register. |
| record_pilot_papers_agentic_eligibility.py | Reproduce the recorded 37-paper source assessment and verify its passages; not an automatic new-paper classifier. |
| record_secondary_llm_eligibility.py | Reproduce the recorded 26-paper secondary assessment; not a new scientific decision-maker. |

Run from the workspace root. Current files use the names documented in [the PRISMA overview](../../../outputs/Prisma/README.md). Do not rerun one-time migration scripts in ignored archive/history folders. The obsolete secondary-guide migration script is kept only in local history/scripts/.
