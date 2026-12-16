# Clinical agentic AI review

The paper asks what a clinical agent can be evaluated to do at the time of a decision, given the patient information available then. The second audit asks which errors an agent and an alternative share when evaluated on the same inputs. A cross-paper benchmark then compares agents that tackle the same clinical problem.

| Deliverable | Use |
| --- | --- |
| [HTML presentation](Agentic_AI_Clinical/Presentation_Agentic_AI_Clinical_Final.html) (main), [PowerPoint with notes](Agentic_AI_Clinical/Presentation_Agentic_AI_Clinical_Final.pptx) and [slide PDF](Agentic_AI_Clinical/Presentation_Agentic_AI_Clinical_Final.pdf) | Present the two audits, the cross-paper benchmark, and proposed evaluation. Open the HTML file in a browser: arrows move, O shows all slides, N shows the notes. |
| [Paper PDF](Agentic_AI_Clinical/paper/latex/paper.pdf), [Word manuscript](Agentic_AI_Clinical/paper/paper.docx), and [LaTeX sources](Agentic_AI_Clinical/paper/latex/README.md) | Read, edit, or reproduce the manuscript. |
| [Benchmark supplement](Agentic_AI_Clinical/paper/latex/benchmark_supplement.pdf) | Per-topic comparison tables for the 31 benchmarked reports, plus the matched headache and frailty arm scores. |
| [Verification report](Agentic_AI_Clinical/paper/Verification_Report.md) | Check what changed, how the results were verified, and what remains pending. |
| [Source summaries](Agentic_AI_Clinical/paper/latex/source_summaries.pdf) and [taxonomy companion](Agentic_AI_Clinical/Taxonomy_Decomposition_34_Reports.docx) | Consult the 34 primary report summaries, the review summaries, the search record and the 13-dimension taxonomy. |
| [Decision-time evidence](docs/research/Clinical_Agent_Decision_Time_Evidence.csv) and [shared-error evidence](docs/research/Clinical_Agent_Shared_Error_Evidence.csv) | Trace each headline count back to the source comparison. |

The review keeps the 63 retained reports first published from December 2025 to November 2026. Of the 50 with a clinical decision evaluation, 12 used staged or interactive patient information and four scored a clinical action in that evaluation. Among 58 reports with a shared-input scored contrast, seven gave an exact paired result and 19 permitted a range for the selected contrast. Across nine clinical problems with at least two reports, no two reports shared a test set, so agents are compared by their gain over each report's own comparator ([data](Agentic_AI_Clinical/paper/latex/cross_paper_benchmark.csv)).

The workbooks describe the 34 selected reports. The audits use all 63 reports in the window. [Working files](Agentic_AI_Clinical/README.md) · [Supporting documents](docs/README.md) · [Archive](archive/README.md).
