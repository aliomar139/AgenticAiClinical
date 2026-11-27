# Agentic AI in clinical care

The working files are in **[Agentic_AI_Clinical](Agentic_AI_Clinical/README.md)**, arranged around the requested SLR structure:

```text
Agentic_AI_Clinical/
  Research_papers/             Research PDFs and Paper_Titles.txt
  Full_taxonomy.xlsx           Accepted 40-report full extraction
  Full_taxonomy_Form.xlsx      Accepted 40-report Yes/No form
  Taxonomy_By_Category.xlsx    Existing workbook, sheets by dimension
  Prisma.pdf                  Existing flow diagram
  paper/
    SLRs/                     Collected review PDFs
    paper.docx                Existing manuscript
archive/                      Previous versions and local snapshots
docs/                         Plans, audits, scope notes, and paper outline
tools/                        Local checks and extraction-audit scripts
```

Start with the [accepted full taxonomy](Agentic_AI_Clinical/Full_taxonomy.xlsx) and [coded form](Agentic_AI_Clinical/Full_taxonomy_Form.xlsx). Both contain the submitted forty reports. The original category workbook, flow diagram, and manuscript retain their earlier 85-report content. They have been preserved as requested, rather than rewritten for the selected forty. The PDF library contains all 85 sources so those existing links remain usable; [the registry](docs/research/Selected_Reports_40.csv) identifies the selected forty.

The scope remains **D1–D9 core, D10–D14 candidates**. See the [dimension review](docs/research/Dimension_Review.md), [next-phase plan](docs/research/Next_Phase.md), and [paper outline](docs/manuscript/Outline.md). The full workbooks retain their scientific values and formatting; only PDF link targets were adjusted for relocation.

[Documents](docs/README.md) and [archive](archive/README.md) stay outside the working project folder. Run `python tools/check_project.py` from this repository root to check files and links. Dependencies are in [requirements.txt](requirements.txt).
