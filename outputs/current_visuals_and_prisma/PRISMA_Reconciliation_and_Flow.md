# PRISMA 2020 Count Reconciliation and Selection Process

**Authoritative Extraction Set:** 130 Active Research Reports (100 Primary, 30 Secondary)  
**Taxonomy Framework:** 46 Comparison Groups across 10 Dimensions  
**Date of Reconciliation:** 31 October 2026

---

## 1. Traceability to Source Search Logs & Screening Registers

Every count in the updated PRISMA flowchart traces directly to saved search logs and screening ledgers:

1. **Database Search Logs (`outputs/Prisma/supporting_records/searches/`):**
   - **PubMed (searched 2026-10-28):** 868 records identified. Query string combined agentic, LLM, and clinical terms with publication year limits (2023–2026) and publication type exclusions (reviews, editorials, letters).
   - **IEEE Xplore (searched 2026-10-28):** 1,092 records identified using command search across metadata.
   - **SpringerLink (searched 2026-10-29):** 212 open access records identified via title and keyword query.
   - **Scopus:** Documented as *Not run* due to lack of institutional access.
   - **Total Database Records Identified:** $868 + 1,092 + 212 = 2,172$.

2. **Deduplication and Pre-Screening Removals:**
   - 88 duplicate records identified and removed across database exports.
   - 9 non-research or invalid records removed (editorials, front matter).
   - Records remaining for title screening: $2,172 - 88 - 9 = 2,075$.

3. **Title and Abstract Screening:**
   - **Title Screening (n = 2,075):** 1,011 excluded (E1 off-topic: 659; E2 non-primary: 151; E3 exam/education: 64; E5 data/admin: 137). Records passing to abstract screening: $2,075 - 1,011 = 1,064$.
   - **Abstract Screening (n = 1,064):** 342 first-pass abstract exclusions (including 4 duplicate records discovered).
   - **Scope Exclusions (n = 467):** First-pass exclusion of static, non-agentic RAG implementations.
   - First-pass database reports sought for retrieval: $1,064 - 342 - 467 = 255$.

4. **Supplementary / Other Sources Route:**
   - 94 source entries tracked: 46 preselected pilot/test papers + 48 additional downloaded reports.
   - 24 entries linked to database screening or repeated (23 linked to database records; 1 internal batch repeat).
   - Additional unique reports to the review: $94 - 24 = 70$.
   - Reopened Database Records: 9 entries linked to earlier database exclusions were reopened (3 title, 3 abstract, 3 scope exclusions), expanding database reports sought from 255 to 264.

5. **Retrieval and Full-Text Eligibility Assessment:**
   - **Database Route:** 264 sought; 134 not retrieved (unavailable/paywalled); 130 assessed on full text. Full-text exclusions: 42 (E7 no agent: 29; E2 non-primary: 5; E5 data task: 5; E3 exam: 2; E6 no clinical eval: 1). Included database reports: $130 - 42 = 88$.
   - **Other Sources Route:** 70 sought; 1 not retrieved (incomplete preview); 69 assessed on full text. Full-text exclusions: 41 (E7: 18; E2: 10; E5: 9; E3: 3; E4: 1). Included other-source reports: $69 - 41 = 28$.
   - **Historical Primary Cohort:** $88 + 28 = 116$ primary reports.

6. **Purposive Secondary Candidates Assessment:**
   - 26 candidate reports assessed for clinical LLM comparison: 24 core clinical LLM reports retained; 1 related comparator (P027, OPT-125M); 1 held for implementation clarification (P030, GPT-4o pipeline).

---

## 2. Relevance Audit Reconciliation (31 October 2026)

The relevance audit audited the historical 116 primary cohort and integrated the secondary comparator set:

```
Historical Primary Included Reports: n = 116
  ├── Retained in Active Primary Clinical-Agent Cohort: n = 100
  ├── Transferred to Secondary Clinical-LLM Comparison: n = 6
  │     (R0003, R0016, R0048, R0079, R0082, R0105)
  ├── Excluded as Methods/Background Only: n = 5
  │     (R0020, R0055, R0093, R0097, R0102)
  └── Eligibility Holds Pending Clarification: n = 5
        (R0017, R0025, R0054, R0083, R0090)

Purposive Secondary Clinical-LLM Cohort: n = 24
  └── Plus Transferred from Primary: + 6
  └── Active Secondary Comparison Cohort: n = 30

ACTIVE RESEARCH SYNTHESIS COHORT: N = 130 Reports (100 Primary + 30 Secondary)
```

---

## 3. Comprehensive Count Reconciliation Table

| Stage / Route | Item Description | Exact Count | Authoritative Register / Source |
| :--- | :--- | :---: | :--- |
| **Database Identification** | PubMed search results (2023–2026) | 868 | `PubMed_Search_Records_2026-10-28.csv` |
| **Database Identification** | IEEE Xplore search results (2023–2026) | 1,092 | `IEEE_Search_Records_2026-10-28.csv` |
| **Database Identification** | SpringerLink Open Access results | 212 | `Springer_Open_Access_Search_Records_2026-10-29.csv` |
| **Database Identification** | Scopus search results | Not run | Search Log ("Not run: no institutional access") |
| **Database Deduplication** | Duplicates removed across database files | 88 | Merge ledger / Import checks |
| **Database Deduplication** | Non-research record types removed | 9 | Screening register |
| **Database Screening** | Records screened by title | 2,075 | $2,172 - 88 - 9 = 2,075$ |
| **Database Screening** | Title exclusions (E1, E2, E3, E5) | 1,011 | Title/Abstract Screening Register |
| **Database Screening** | Records screened by abstract | 1,064 | $2,075 - 1,011 = 1,064$ |
| **Database Screening** | Abstract exclusions (incl. 4 duplicates) | 342 | Title/Abstract Screening Register |
| **Database Screening** | Scope exclusions (RAG-only static retrieval) | 467 | Agentic Scope Decision Register |
| **Database Retrieval** | Initial database reports sought | 255 | $1,064 - 342 - 467 = 255$ |
| **Database Retrieval** | Reopened records from cross-checks | 9 | Decision Register (3 title, 3 abstract, 3 scope) |
| **Database Retrieval** | Total database reports sought | 264 | $255 + 9 = 264$ |
| **Database Retrieval** | Database reports not retrieved | 134 | Unavailable full text / paywall |
| **Database Eligibility** | Database reports assessed on full text | 130 | $264 - 134 = 130$ |
| **Database Eligibility** | Full-text exclusions from database route | 42 | E7: 29; E2: 5; E5: 5; E3: 2; E6: 1 |
| **Database Inclusion** | Database reports in historical primary | 88 | $130 - 42 = 88$ |
| **Other Sources** | Supplementary entries (46 pilot + 48 downloads) | 94 | Downloaded Papers Merge Ledger |
| **Other Sources** | Linked to database records (23) or repeated (1) | 24 | Supplementary Source Ledger |
| **Other Sources** | Unique additional reports tracked | 70 | $94 - 24 = 70$ |
| **Other Sources** | Reports not retrieved (incomplete preview) | 1 | ATCMD-Bench |
| **Other Sources** | Other reports assessed on full text | 69 | $70 - 1 = 69$ |
| **Other Sources** | Full-text exclusions from other sources | 41 | E7: 18; E2: 10; E5: 9; E3: 3; E4: 1 |
| **Other Sources** | Other reports in historical primary | 28 | $69 - 41 = 28$ |
| **Combined Historical** | Historical included primary reports | 116 | $88 + 28 = 116$ |
| **Audit Reconciliation** | Retained in Active Primary Agentic cohort | 100 | Current Extraction Cohort JSON |
| **Audit Reconciliation** | Transferred from primary to secondary | 6 | Relevance Audit CSV |
| **Audit Reconciliation** | Removed as Methods/Background only | 5 | R0020, R0055, R0093, R0097, R0102 |
| **Audit Reconciliation** | Held on eligibility clarification hold | 5 | R0017, R0025, R0054, R0083, R0090 |
| **Secondary Comparison** | Baseline purposive secondary reports | 24 | Secondary Clinical LLM Register |
| **Secondary Comparison** | Active Secondary Reports (24 + 6) | 30 | Current Extraction Cohort JSON |
| **Active Synthesis** | **Total Active Research Reports** | **130** | **100 Primary + 30 Secondary** |
| **Separate Cohort** | Systematic Reviews & Meta-Analyses (2023+) | 23 | Doctor Format v2 Review Values Sheet |
| **Separate Cohort** | Related model comparator (OPT-125M) | 1 | P027 (retained separately) |
| **Separate Cohort** | Secondary eligibility hold (GPT-4o) | 1 | P030 (held separately) |
| **Unresolved Count** | Confirmed unique clinical investigations | Unresolved | Report-to-study linkage pending |
| **Unresolved Count** | Independently double-checked reports | 0 / 130 | All 130 marked Not checked |
