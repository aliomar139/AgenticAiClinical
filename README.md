# Agentic AI & Clinical LLMs: Systematic Review & Evaluation Framework

Research and evaluation repository for analyzing **Large Language Model (LLM)** and **Agentic AI** applications supporting direct clinical care, consultations, and clinical workflows.

> **Key Principle**: Distinguish strictly between **actual clinical workflow implementations**, **simulated benchmarks**, and **retrospective evaluations**.

---

## 🚀 Quick Navigation

| Document | Purpose |
| :--- | :--- |
| 📋 [Review-Derived Feature Map](research/dimensions.md) | Professor-aligned dimensions and specific feature rows, with definitions, filling rules and source examples. |
| 📚 [Review Collection Register](research/review_collection.md) | Candidate review pool, scope screening status, version flags, and extraction registry. |
| 🧪 [Pilot Test Results](research/evidence/framework_pilot_test.md) | Earlier seven-paper test of the previous 59-question form; revised definitions are not yet tested. |
| 📑 [Primary Studies](research/primary_studies.md) | Register and classification of candidate primary and pilot clinical studies. |
| 📌 [Project Handoff & Status](HANDOFF.md) | Active project state, operational memory, and next research actions. |

---

## 📁 Repository Structure

```text
AgenticAiClinical/
├── HANDOFF.md                       # Active state, methodology decisions, and operational memory
├── README.md                        # Project overview and navigation (this file)
├── Systematic_ReviewO.xlsx          # Reference workbook (retained byte-identical)
│
├── research/                        # Core synthesis, evidence files, and evaluation matrices
│   ├── dimensions.md                # Professor-aligned feature definitions
│   ├── review_collection.md         # 73-family review inventory & screening status
│   ├── primary_studies.md           # Register of primary clinical evaluations
│   └── evidence/                    # Structured extractions & pilot evaluations
│       ├── framework_pilot_test.md  # Readable report of the 7-paper pilot application
│       ├── proposed_checklist_pilot.json # Complete pilot verification dataset
│       └── reviews/                 # Evidence JSONs and individual review extractions
│
├── reviews_md/                      # Page-anchored Markdown transcripts of review papers
│   └── baseline/                    # Baseline supplement transcripts
│
├── non_reviews_md/                  # Page-anchored Markdown transcripts of candidate original papers
│
├── papers/                          # Selected reference papers and pilot studies
│   ├── pilot_studies/               # PDFs of the 7 pilot evaluation papers
│   ├── selected_reviews/            # PDFs of key categorized reviews
│   └── background/                  # Background literature on clinical agents
│
└── sources/                         # Original search exports and bibliographic records
    ├── scholar_results.csv          # Google Scholar export
    └── ReviewPapersConsensusl.csv   # Consensus search export
```

### Excluded Large Artifacts (Local Only)

To keep the repository fast, focused, and maintainable, large raw download directories are excluded from Git tracking via `.gitignore`:
- `consensus/`: Raw PDF download batches from Consensus search.
- `systematic-review-health/`: Raw systematic review PDF collections.
- `archive/`: Historical superseded drafts, obsolete scripts, and intermediate runs.

---

## 🔍 Research Methodology & Current State

1. **Review Evidence**:
   - The targeted map covers 49 relevant review candidate families and preserves 425 source observations.
   - The original 95 candidate fields remain in the structured evidence file.
2. **Professor-Aligned Framework**:
   - Inspected both sheets of the workbook under `systematic-review-health/Health Systematic Review_O` and traced selected entries to three accompanying papers.
   - The refined form has 89 comparison rows in nine comparison dimensions, plus twelve paper-information fields. Rows include category options, descriptive values and conditional evaluation outcomes.
   - This is the size of the form, not a claim that every paper has 101 capabilities. All earlier candidates have a recorded disposition.
3. **Testing Status**:
   - The previous 59-question form was applied to seven established originals: Sandmann's casebook benchmark, Ong's simulated pharmacist medication review, DeepRare's retrospective diagnosis, Ferber's oncology agent simulation, Ke's diagnostic conversation simulation, Low's indirect evidence support and Sorka's exam benchmark.
   - Revised definitions have not yet been applied to `non_reviews_md/`. Screen actual publication type, clinical scope and duplicate versions before that next test.


---

## 👥 Guidelines for Team Members

- **Preserve Source Integrity**: Do not alter page numbers or anchor tags in `reviews_md/` or `non_reviews_md/`. Extractions rely on verified page cues.
- **Reporting Nuances**: Maintain clear distinctions between:
  - `Not reported` (paper does not state or measure the item)
  - `Not evaluated` (the study does not test the outcome; this does not prove the capability exists)
  - `Not applicable` (dimension is irrelevant to the paper's specific setting)
- **Reference Workbook**: Use the workbook in `systematic-review-health/Health Systematic Review_O` as the inspected structural reference. It differs from the older root copy; keep both originals unchanged.
