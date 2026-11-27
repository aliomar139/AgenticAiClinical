# Change log

## 2026-11-27: prepare the 85-report workspace for Git

Preserved `version_pre_edit/` unchanged. Kept the numbered project and dated research paths stable so workbook links and scripts continue to resolve. Added folder guides for the current workbooks, taxonomy, charts, review library and research records.

Replaced the blanket Markdown ignore rule with explicit local-only paths. Excluded PDFs, PNGs, ZIPs, backups, previews, scratch exports and dependencies, retaining all local copies. Added the active asset hash inventory and the existing source inventory to version control. Earlier commits still retain previously tracked binaries.

Prepared current workbooks, 85-report membership, evidence records, the selection closure and editable Phase 3 figures for committing. Split repository validation into portable checks and opt-in local-source checks. Consolidated nine historical chart PNGs into one local PDF with a repeatable generator; other figure sets already had combined PDFs. Research classifications and source PDF content were not changed by this cleanup.

## 2026-11-14: current 38-study review

Moved the current project folders out of the SLR_Dr_Hazimi_FINAL_38 wrapper into the repository root. Moved the earlier workspace and archives to the sibling AgenticAiClinical_Archive folder, retaining originals and file hashes.

Renamed the generic File1/File2 workbooks by purpose and named all 38 PDFs with their stable P identifier, PMID and a shortened title. Added papers/Paper_Index.csv for lookup.

Updated five study workbooks with 266 relative local PDF links. Corrected shifted hyperlink anchors in the included-study table and the download checklist, restoring row-specific DOI/PubMed links. Extraction data, formulas, sheet layouts and validation were preserved; only the intended PDF labels and hyperlink relationships changed.

Updated chart-source fingerprint metadata for the renamed, link-edited workbooks. Chart values and figures were retained. Updated repository documentation, validation and Git attributes, including acceptance of generator-produced trailing spaces in SVG paths. Existing published Git commits were preserved; this reorganization forms one follow-up commit.
