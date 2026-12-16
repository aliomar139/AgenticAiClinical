# Rebuild the review manuscript

The manuscript follows IEEE A4 conference format and compiles to 13 pages with references. `headache_paired_intervals.csv` holds the paired bootstrap intervals from `tools/paired_reanalysis.py`, which the headache figure draws as whiskers. The main text and bibliography share the normal two-column flow. The detailed benchmark tables compile as a separate supplement. The two report-level ledgers drive the figures on decision timing and shared errors. The selected-report registry and the benchmark transcriptions supply the remaining figures. Figure PDFs are included for compilation without Python.

From this directory, with the repository requirements and Tectonic available, run:

~~~sh
python build_figures.py --word-assets ../../../tmp/review-word
tectonic -X compile paper.tex
tectonic -X compile benchmark_supplement.tex
tectonic -X compile source_summaries.tex
python build_word.py --images ../../../tmp/review-word
~~~

The [paper and presentation index](../README.md) links to the finished PowerPoint, slide PDF and standalone HTML deck. Both decks come from one slide list in `build_presentation.py`, so they share order, wording and speaker notes. To rebuild them, export the figures as slide assets first:

~~~sh
python build_figures.py --slide-assets ../../../tmp/deck/svg --word-assets ../../../tmp/deck/png
python build_presentation.py --assets ../../../tmp/deck
~~~

Export the slide PDF from the PowerPoint file (File, Export, PDF).

The source bundle contains an evidence snapshot under the repository-relative paths used by the builders. Its manuscript sources are under Agentic_AI_Clinical/paper/latex. The regular repository contains the full evidence ledgers and original citation locators.

The MedQA accuracy, elapsed time and token columns in `medqa_benchmark.csv` come from Liu et al., Table 1. Its paired-change columns come from the authors' four released runs. From the repository root, `python tools/analyze_agentclinic_medqa_release.py --cache-dir tmp/medqa-inputs --output tmp/medqa-rebuilt.json` checks the pinned file hashes and reproduces the paired results. The source bundle includes the derived JSON and the original public release locations.

- [Decision-time audit and evidence](../../../docs/research/Clinical_Agent_Decision_Time_Audit.md)
- [Shared-error audit and evidence](../../../docs/research/Clinical_Agent_Contribution_Audit.md#full-85-report-shared-error-audit)
- [Research questions and scope](../../../docs/manuscript/Research_Questions.md)
