# Doctor-format comparison workbook, version 2

Open [Clinical_AI_Doctor_Format_Yes_No_v2_Cleaned.xlsx](Clinical_AI_Doctor_Format_Yes_No_v2_Cleaned.xlsx).

Exactly two sheets: Review values contains 23 systematic reviews / meta-analyses; Primary study values contains 130 reports (100 primary, 30 secondary). Rows follow topic, analysis group and ID. Topic filters allow comparisons within each group.

The active taxonomy has 46 grouped Yes/No fields, with NR, Unclear and N/A preserved. Specialty, tasks and input/output types appear as descriptive metadata; year and established counts remain numerical. Four formula counts sum to 46 for each row. These counts measure reporting coverage, not quality or effectiveness.

Yes means at least one component is reported. No requires all applicable components to be explicitly absent. Unreported components never become No. Review Yes values indicate retained feature mappings, not a claim about every study in a review. Consult the detailed evidence reference for component-level text and pages. All records still lack an independent check.

See [cleanup decisions and topic totals](../../research/relevance_audit/Extraction_Cleanup_Applied.md), [field coverage](../../research/relevance_audit/Taxonomy_Field_Coverage_and_Changes.csv) and [group definitions](../../research/evidence/Active_Compact_Taxonomy.json).

Original values remain in the local pre-cleanup archive. The historical 94-field taxonomy and 46-paper pilot remain available.

Excel locked the original v2 filename, so use the linked `_Cleaned.xlsx` file. The original filename still holds the older workbook.
