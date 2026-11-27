# Agentic AI in clinical care

The working files are in **[Agentic_AI_Clinical](Agentic_AI_Clinical/README.md)**, arranged around the requested SLR structure:

```text
Agentic_AI_Clinical/
  Research_papers/             The 40 selected PDFs and paper_title.txt
  Full_taxonomy.xlsx           Accepted 40-report full extraction
  Full_taxonomy_Form.xlsx      Accepted 40-report Yes/No form
  Taxonomy_By_Category.xlsx    The 40 selected reports, sheets by dimension
  Prisma.pdf                  Screening and selection of 40 reports
  paper/
    SLRs/                     Collected review PDFs
    paper.docx                Current Word manuscript draft
archive/                      Unselected reports, previous versions and local snapshots
docs/                         Plans, audits, scope notes, and paper outline
tools/                        Local checks and extraction-audit scripts
```

The full taxonomy, coded form, category workbook and active PDF library cover the 40 selected reports. The archive holds the earlier 85-report category workbook and the 45 PDFs outside the comparison. The flow diagram records the selection, and the Word draft uses the current review-based questions. [Selected report registry](docs/research/Selected_Reports_40.csv) · [Archive](archive/README.md).

The taxonomy has **13 dimensions**. The four added dimensions cover agentic gain attribution, backbone model comparison, hosting, and model choice and configuration. [Current research questions](docs/manuscript/Research_Questions.md) · [Taxonomy additions](docs/research/New_Dimensions.md) · [Word manuscript](Agentic_AI_Clinical/paper/paper.docx) · [PRISMA](Agentic_AI_Clinical/Prisma.pdf).

[Documents](docs/README.md) and [archive](archive/README.md) stay outside the working project folder. Run `python tools/check_project.py` from this repository root to check files and links. Dependencies are in [requirements.txt](requirements.txt).
