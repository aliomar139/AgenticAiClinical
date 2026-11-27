# Charts and local PDF bundles

Current figures cover 85 reports in [Phase3_85_Reports](Phase3_85_Reports/). The four editable SVGs remain in Git; `Within_Paper_Comparisons.pdf` combines them locally. Source data and the generator live in [Phase 3](../working/phase3_2026-11-26/).

The root `Chart0_*.png` through `Chart8_*.png` belong to the historical 38-report snapshot. `Historical_Charts_38.pdf` combines all nine originals, one per page. Rebuild it with `python scripts/combine_historical_charts.py` after restoring the PNGs. The script requires Pillow and reportlab.

[Visual_Atlas](Visual_Atlas/README.md) contains a separate historical set of 11 editable SVG figures, chart data and its generator. Its existing combined PDF is `../06_For_the_Doctor/Clinical_LLM_Agents_Visual_Atlas_38.pdf`.

All PDFs, PNGs and ZIP exports stay local and ignored. [LOCAL_ASSETS.csv](../LOCAL_ASSETS.csv) records their paths and hashes. The current workbooks supersede historical scientific counts; combining old charts does not update their analysis.
