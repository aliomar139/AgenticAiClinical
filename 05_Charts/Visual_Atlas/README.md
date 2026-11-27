# Visual atlas of 38 clinical LLM-agent studies

This atlas preserves the historical 38-report extraction. Current Phase 3 workbooks cover 85 reports, and their later evidence supersedes the old D10-D14 counts below; P24 does not isolate provider diversity. See [the current workbook guide](../../Agentic_AI_Clinical/README.md).

The local, ignored PDF is in `06_For_the_Doctor/Clinical_LLM_Agents_Visual_Atlas_38.pdf`.
Each numbered figure has a local, ignored 300 dpi PNG and a tracked SVG with editable text. Restore local exports using [LOCAL_ASSETS.csv](../../LOCAL_ASSETS.csv).
The eleven figures use ten chart types: map, heatmap, treemap, donut, pie,
alluvial diagram, waffle, bubble matrix, dot matrix and lollipop. The heatmap
appears twice to answer two different questions.

## Figure guide

1. Geographic concentration: corresponding-author institutional affiliation.
2. Domain/application heatmap: exact intersections of primary classifications.
3. Clinical domain treemap: rectangle area proportional to paper count.
4. Architecture donut: single-agent versus multi-agent current coding.
5. Care-setting pie: one primary care-setting assignment per study.
6. Alluvial diagram: primary domain to primary application, preserving all 38 studies.
7. Publication-year waffle: one square per paper, 32 from 2026 and six from 2025.
8. Bubble matrix: primary care setting by architecture; bubble area proportional to count.
9. Review-coverage heatmap: the 27 clinical reviews and nine existing dimensions.
10. Proposed-dimension dot matrix: all 38 studies under strict D10-D14 definitions.
11. Safety lollipop: overlapping provisional tags, using 38 as each denominator.

## Sources and counting rules

- `04_Included_Papers/Included_Studies_and_Taxonomy.xlsx`,
  `Included studies (38)` and `Taxonomy (14 dimensions)`, study rows 2-39;
  `New dimensions D10-D14`, rows 2-6 (the sheet name uses an en dash).
- `04_Included_Papers/Study_Feature_Extraction_38.xlsx`,
  `Extraction!F1:AQ1` (IDs) and `F5:AQ5` (checking status).
- `05_Charts/Visual_Atlas/Corresponding_Author_Countries.csv` preserves the
  13 Nov 2026 corresponding-author institutional country assignments. These
  assignments remain provisional; unresolved quotations in the evidence workbook
  are not used to infer replacement country labels.
- `02_Existing_Reviews/Existing_Review_Comparison.xlsx`,
  `Systematic reviews!A2:Q28` and `Coverage summary!A2:C10`.
  R28 is historical context and is excluded, leaving 27 reviews.
- Base map: Natural Earth, 1:110m admin-0 countries, public domain.
  https://www.naturalearthdata.com/about/terms-of-use/
  https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_110m_admin_0_countries.geojson

Geography uses one extracted institutional country/region per paper, not all
coauthor affiliations, patient countries, dataset origins or collaboration links.
The table preserves all eight source entries: China 18, USA 10, Germany 3,
Turkey 2, Israel 2, Tunisia 1, South Korea 1, China (Hong Kong) 1.
The country-scale map combines the Hong Kong entry with China's shading (19),
and explicitly displays the 18+1 breakdown. Gray means no included affiliation
in this sample, not an absence of research. Boundaries follow the Natural Earth
base map and do not encode this review's position on territorial claims.

The taxonomy gives each paper one primary domain, application and care setting;
these are the only classifications used for proportional part-to-whole figures.
Simplified display labels map to the full source strings in chart_source_data.csv.
Year shares describe the selected sample and are not growth rates for the field.
The alluvial links join classification assignments, not a patient pathway or a
causal transition. Individual links can be read exactly from the heatmap.

D10-D14 use the strict full-text coding in File 2, not obsolete keyword counts.
Reported counts are 0, 0, 1, 0, 0; P24 is the D12 study. Not reported is preserved
as Not reported and must not be interpreted as proof that a feature is absent.
Review heatmap cells reproduce X marks; an unfilled cell means coverage is not
recorded in that workbook, not a clinical quality judgment.

All figures use the 13 Nov 2026 extraction snapshot. All extraction columns have
Not checked status. Architecture labels reproduce the existing coding. Safety
tags are keyword-assisted and provisional; a mention does not prove a control
was implemented or tested. Neither the source papers nor eligibility decisions
were re-audited for this visualization task. The existing explanation flags
inconsistent E8 application and unavailable full texts, so inclusion changes
could change these counts.

## Reproduce and check

Run `python -X utf8 05_Charts/Visual_Atlas/build_visual_atlas.py` from the project root.
Requires the already available matplotlib, numpy and openpyxl packages. It reads
the original workbooks without saving changes. The local Natural Earth asset
allows regeneration without network access. Assertions check IDs, denominators,
cross-tab margins, coverage totals, strict D10-D14 counts, treemap areas and
alluvial widths. Source SHA-256 values and summaries are recorded in the JSON.
CSV cells reproduce source text, including provisional tags and check status.
