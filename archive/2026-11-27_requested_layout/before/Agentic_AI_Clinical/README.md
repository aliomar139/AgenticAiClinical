# Active clinical agentic AI review

## Start with the submission

**[Full taxonomy](submission/Full_taxonomy_40.xlsx)** is the detailed extraction. **[Yes/No form](submission/Full_taxonomy_40_Form.xlsx)** presents the same 40 reports in coded form. These are the submitted versions selected by the project owner, rather than the earlier automated reduction.

The agreed baseline is **nine core dimensions, D1–D9**. The workbooks retain their existing D10–D14 rows so that evidence is preserved; those five dimensions are candidates for reassessment. No new dimension has been adopted during cleanup.

## Where things belong

| Folder | Contents |
| --- | --- |
| [submission](submission/README.md) | The two primary workbooks and their scope notes |
| [Research_papers](Research_papers/README.md) | The 40 selected primary-report PDFs |
| [Review_papers](Review_papers/README.md) | 27 background review PDFs for comparing existing taxonomies |
| [research](research/Next_Phase.md) | Registry, dimension audit, evidence worklists, and next-phase decisions |
| [manuscript](manuscript/Outline.md) | Outline and claim checks for the forthcoming paper |
| tools | Local audit and validation scripts |
| [Archive](../archive/README.md) | Earlier project structures, alternative reductions, the larger corpus, and old manuscript |

## Current status

D3 is populated for all 40 reports, but its categories mostly repeat D1 clinical purpose and do not separately describe interaction. [The review](research/Dimension_Review.md) explains the evidence and proposed revision. D7 also needs a clearer distinction between data origin and study design. D9 has qualifying classifications for 30/40 reports; the remaining ten are coded Not Reported.

[The selected registry](research/Selected_Reports_40.csv) identifies the active reports. The 40 are a selected subset of the previous 85-report extraction. The old PRISMA figure and manuscript describe the earlier corpus and are archived. They must be reconciled with the 40-report analysis before reuse.

Continue with [Next_Phase.md](research/Next_Phase.md). The immediate task is evidence verification and a D3 coding pilot. The paper outline is ready, but results and claims should be written after those decisions.

Run `python Agentic_AI_Clinical/tools/check_project.py` from the repository root. The checker verifies file integrity, links, and coding consistency; it does not establish that a paper supports a clinical claim.
