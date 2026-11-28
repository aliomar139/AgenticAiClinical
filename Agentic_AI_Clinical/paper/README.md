# Paper and review sources

- [paper.docx](paper.docx): the current 40-report manuscript draft, with introduction, methods and selection figure.
- [Taxonomy_Decomposition_40_Reports.docx](Taxonomy_Decomposition_40_Reports.docx): charts and tables for the 40 reports across the 13 dimensions: taxonomy tree, coverage chart, world map of research groups, publication timeline, specialty treemap, one chart per dimension (bars, donuts, ordered columns, a two-by-two matrix), an agent-mechanism evidence map, reporting-gap bars, hosting by country, a heatmap, a Sankey diagram, an attribution tree and a report index. Countries and dates come from [Report_Country_Date.csv](../../docs/research/Report_Country_Date.csv). Rebuild with `python tools/build_taxonomy_document.py <dir>` then `node tools/build_taxonomy_document.js <dir> <output.docx>` (needs the npm package `docx`; charts in `tools/taxonomy_charts.py`).
- [Presentation_Agentic_AI_Clinical.html](Presentation_Agentic_AI_Clinical.html): the main 20-slide presentation. Open it in any browser; use the arrow keys or space to move and F for full screen. Charts are built in, so it works offline (the fonts need internet and fall back to Georgia and Calibri without it). Rebuild with `python tools/build_presentation.py <dir> <output.html>` after building the charts.
- [SLRs](SLRs/README.md): all 27 collected background review PDFs.

The Word draft follows the four review-based research questions and the 13-dimension taxonomy. The earlier 85-report manuscript is in the archive. [Current questions](../../docs/manuscript/Research_Questions.md) · [Markdown draft](../../docs/manuscript/Paper_Draft.md) · [Earlier manuscript](../../archive/2026-11-27_before_manuscript_update/paper.docx).

The results and discussion remain to be drafted. [Paper outline](../../docs/manuscript/Outline.md).
