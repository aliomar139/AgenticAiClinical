# Agentic AI & Clinical LLMs: Systematic Review & Evaluation Framework

Research and evaluation repository for analyzing **Large Language Model (LLM)** and **Agentic AI** applications supporting direct clinical care, consultations, and clinical workflows.

> **Key Principle**: Distinguish strictly between **actual clinical workflow implementations**, **simulated benchmarks**, and **retrospective evaluations**.

---

## 🚀 Quick Navigation

| Document | Purpose |
| :--- | :--- |
| 📋 [Review-Derived Feature Map](research/dimensions.md) | The 59-question proposed evaluation checklist (General, Agent-Specific, Clinical-Use) with definitions and page citations. |
| 📚 [Review Collection Register](research/review_collection.md) | Candidate review pool, scope screening status, version flags, and extraction registry. |
| 🧪 [Pilot Test Results](research/evidence/framework_pilot_test.md) | Validation of the proposed checklist against established clinical pilot original studies. |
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
│   ├── dimensions.md                # 59-question checklist & feature definitions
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

1. **Targeted Review Mapping**:
   - Covers 49 currently relevant review candidate families (22 clinical-agent, 24 clinical-LLM, and 3 governance/fairness sources).
   - Preserves 425 granular observations across canonical review texts with verified page cues.
2. **59-Question Proposed Checklist**:
   - **General Questions (36)**: Clinical domain, workflow phase, underlying models, prompt engineering, fine-tuning, ground truth, evaluation metrics (correctness, safety, completeness), etc.
   - **Agent-Specific Questions (12)**: Multi-agent coordination, autonomy, memory, tool invocation, reflection, and external knowledge integration.
   - **Clinical-Use Questions (11)**: EHR integration, clinical decision support (CDS), clinician workload, patient outcomes, and user experience.
3. **Pilot Validation**:
   - Tested on seven established original studies across clinical consultations (Sandmann, Ong), rare diseases (DeepRare), pathology (Ferber), psychiatric triage (Ke), indirect evidence retrieval (Low), and licensing exams (Sorka).

---

## 👥 Guidelines for Team Members

- **Preserve Source Integrity**: Do not alter page numbers or anchor tags in `reviews_md/` or `non_reviews_md/`. Extractions rely on verified page cues.
- **Reporting Nuances**: Maintain clear distinctions between:
  - `Not reported` (paper does not state or measure the item)
  - `Not evaluated` (system capability exists or is possible, but was not tested)
  - `Not applicable` (dimension is irrelevant to the paper's specific setting)
- **Reference Workbook**: `Systematic_ReviewO.xlsx` serves as the benchmark workbook; keep its structure synchronized.
