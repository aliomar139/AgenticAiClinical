# Archived build assets

The output documents remain in `Agentic_AI_Clinical/paper`. Their builder scripts, supporting chart data, and standalone PNGs are preserved here so the working folder stays focused on readable deliverables.

- `manuscript/`: Word-manuscript and results-chart builders.
- `figures/`: standalone PNGs for the two results charts embedded in the manuscript.
- `presentation/`: presentation builder and HTML template. The finished presentation is in the paper folder.
- `taxonomy_document/`: taxonomy-document builders, chart helpers, and geographic data. The finished Word document is in the paper folder.

The country and publication-date input used by the taxonomy document remains at [Report_Country_Date.csv](../../docs/research/Report_Country_Date.csv). The manuscript builder runs from the repository root after `pip install python-docx`: `python archive/2026-11-28_build_assets/manuscript/build_current_manuscript.py docx Agentic_AI_Clinical/paper/paper.docx --figure <selection-flow PNG>` (add `--layout one-column` for the single-column version). The other historical builders may need path updates before reuse.
