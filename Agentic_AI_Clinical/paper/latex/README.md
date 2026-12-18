# Compile the review manuscript

The manuscript follows IEEE A4 conference format: about 12 pages of text, with the references following the conclusion on pages 13 and 14. `\figurepanel` and `\figurewide` take an optional width factor (default 0.9). The detailed benchmark tables compile as a separate supplement. The figures are finished PDFs in `figures/`, and they are edited and committed directly; no Python step is needed. The paper is also maintained in Overleaf.

From this directory, with Tectonic available, run:

~~~sh
tectonic -X compile paper.tex
tectonic -X compile benchmark_supplement.tex
tectonic -X compile source_summaries.tex
~~~

The Word copy (`../paper.docx`), the PowerPoint, the slide PDF and the HTML deck are edited directly; no script rebuilds them. The [paper and presentation index](../README.md) links to all of them. The HTML deck is styled as a journal offprint (ruled tables, stacked fractions for the key counts, one vermilion accent) and embeds the two fonts in `fonts/`, Newsreader for headlines and Atkinson Hyperlegible Next for text, both under the SIL Open Font License. Open it with `?check` to list any slide whose content overflows. Export the slide PDF from PowerPoint (File, Export, PDF).

The two report-level ledgers supply the figures on decision timing and shared errors, filtered to the 63 reports in `docs/research/Publication_Window_Dec2025_Nov2026.csv`. The selected-report registry (`Selected_Reports_34.csv`) and the benchmark transcriptions supply the remaining figures. `cross_paper_benchmark.csv` holds one row per agent and comparator in the cross-paper benchmark, with each gain in points of the report's own metric and its PDF locator.

The MedQA accuracy, elapsed time and token columns in `medqa_benchmark.csv` come from Liu et al., Table 1. Its paired-change columns come from the authors' four released runs. The scripts that produced the figures, the Word copy, the decks and the case-level analyses were removed on 17 December 2026, after the paper was finalised. They remain in the git history before that date.

- [Decision-time audit and evidence](../../../docs/research/Clinical_Agent_Decision_Time_Audit.md)
- [Shared-error audit and evidence](../../../docs/research/Clinical_Agent_Contribution_Audit.md#full-85-report-shared-error-audit)
- [Research questions and scope](../../../docs/manuscript/Research_Questions.md)
