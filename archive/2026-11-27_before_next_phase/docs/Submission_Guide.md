# Submission package guide

The package lives in [Agentic_AI_Clinical](../Agentic_AI_Clinical/). It contains only the requested deliverables: 85 unchanged primary-report PDFs and an exact-title list, two current taxonomy workbooks, the PRISMA/methodology PDF, all 27 collected review PDFs, and the full editable manuscript.

Start with [paper.docx](../Agentic_AI_Clinical/paper/paper.docx), [Full_taxonomy.xlsx](../Agentic_AI_Clinical/Full_taxonomy.xlsx) and [Taxonomy_By_Category.xlsx](../Agentic_AI_Clinical/Taxonomy_By_Category.xlsx). The workbook PDF targets now resolve inside `Research_papers/`; copy the complete package together. Scientific cells, styles, formulas, native charts and all non-hyperlink OOXML parts are unchanged from their pre-packaging backups.

[Prisma.pdf](../Agentic_AI_Clinical/Prisma.pdf) documents the 85-report selection and its methodological limitations. The manuscript reuses the reconciled flow and the four existing research questions. It includes all adopted taxonomy dimensions, clinical task comparisons, dataset/model analysis, six figures and contextual analysis of all 27 reviews.

All 27 reviews are packaged for context; 12 meet the existing breadth cutoff of at least five of the original nine dimensions. The 15 others remain contextual sources and are not reclassified as primary contributions. The registry still retains seven excluded original research PDFs outside the package.

This is a complete file package for academic review. Independent eligibility/extraction verification, formal risk-of-bias appraisal, publication-status verification and cohort linkage remain outstanding. The 85 reports are not 85 independently resolved studies. Read [COMPLETION_REPORT.md](../COMPLETION_REPORT.md) for performed checks, limitations and remaining manual work.

Everything under `Agentic_AI_Clinical/`, including PDFs, is eligible for Git tracking. After these files are committed and pushed, a clone includes the complete submission package. The source folders `research-papers/` and `review-papers/` remain ignored alongside the packaged copies; no published PDF was renamed or altered. [LOCAL_ASSETS.csv](../LOCAL_ASSETS.csv) records file identities and paths for restoring the separate source libraries.

Validation: `python working/phase5_6_2026-11-27/validate_submission.py --local`. The default command without `--local` checks the versioned manuscript, citation map, titles and taxonomy without requiring local PDFs/backups. The [submission manifest](../working/phase5_6_2026-11-27/Submission_Manifest.csv) records all 117 required files and hashes.
