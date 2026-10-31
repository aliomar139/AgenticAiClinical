# Extraction cleanup applied: 31 October 2026

The relevance audit now determines the active extraction cohort: **130 reports, comprising 100 primary and 30 secondary**. Six reports moved from primary to secondary; five methods papers and five unresolved cases left the active matrices. Their source files remain in place. The five holds still require eligibility decisions, and report-to-study linkage remains unresolved.

## Active taxonomy

The two current extraction workbooks now use **46 comparison groups**. Of the original 94 atomic fields, 73 map to these groups and 19 become descriptive metadata: specialty, clinical task, input/output types and agent count. Two supplementary fields leave the active table:

| Field | Informative reports | Decision |
| --- | ---: | --- |
| Frequency of use | 7 / 130 | Archive supplementary field |
| Duration of each interaction | 4 / 130 | Archive supplementary field |

Low reporting alone does not establish that a field lacks scientific value. Sparse safety and outcome fields remain inside broader groups, and AD01–AD05 retain separate columns. The coverage CSV documents every original field and its destination. The original 94-field definitions and 46-paper pilot remain historical evidence.

For a combined group, any Yes gives Yes. All N/A gives N/A; No requires every applicable component to be explicitly No. Otherwise Unclear takes precedence over NR. A group marked Yes means at least one component was described or evaluated, not that all components were present or effective. Review flags describe mapped review coverage. New 46-group counts cannot be compared directly with old 94-field totals.

## Topic order

| Topic | Active reports |
| --- | ---: |
| Diagnosis and clinical reasoning | 29 |
| Triage, emergency and acute-care decisions | 18 |
| Treatment planning and prescribing | 18 |
| Clinical prediction and screening | 18 |
| Clinical documentation, extraction and handoffs | 26 |
| Patient communication, history taking and ongoing care | 15 |
| Clinical calculations and device workflows | 4 |
| Clinical evidence retrieval and data access | 2 |

Both workbooks place reports from the same topic together, with primary then secondary reports ordered by stable ID within each topic. Review topics serve as organizing labels; cross-topic reviews have their own group.

## Evidence and preservation

R0111 now uses the TRIAGEAGENT source title and author information. R0141 now uses the completed proof-of-concept article title, 2026 publication year and DOI 10.2196/80549. Targeted architecture/correction evidence from R0009, R0023, R0028 and R0061 carries source-page references in the detailed workbook. Runtime counts for the six transferred secondary reports no longer treat development modules as clinical runtime teams.

All reports remain Not checked, with Checked by blank. The eligibility audit does not establish independent verification of every extraction value. Native Excel opening could not be verified in this session. Both saved ZIP/XML packages, all record IDs and values, source PDF links, 153 formula totals and two-sheet structures passed checks; changing a Yes to No updated the counts before restoration.

Original workbook copies, SHA-256 hashes and the complete original 140-report extraction snapshot remain locally in `archive/2026-10-31_extraction_pre_cleanup/`. The archive is ignored by Git; repository history also retains the prior tracked workbooks. Keep the local archive with the project when transferring it.

Current cohort: [Current_Extraction_Cohort.json](../../outputs/feature_extraction/Current_Extraction_Cohort.json). Mapping: [Active_Compact_Taxonomy.json](../evidence/Active_Compact_Taxonomy.json). Field decisions: [Taxonomy_Field_Coverage_and_Changes.csv](Taxonomy_Field_Coverage_and_Changes.csv). Inactive records: [Removed_from_Active_Extraction.csv](Removed_from_Active_Extraction.csv).

## Selection-method amendment

The previous 116-primary-report PRISMA outputs describe the selection before this audit. Within that set, the audit retains 100 primary, transfers six to the secondary comparison set, assigns five to methods/background and holds five for clarification. The prior 24 secondary reports remain, giving 30 secondary. Do not present the old PRISMA figure as the final flow for the 130-report extraction. A revised flow must show the pending branch and reconcile the original screening register; this cleanup does not invent final exclusions or independent adjudication.


After Excel closed, the validated cleaned workbook replaced the original v2 filename. SHA-256 equality confirmed the copy; the temporary duplicate was removed.

## Doctor-layout revision

Both workbooks now follow the supplied template: dimensions merge vertically in column A, each feature occupies one row in columns B?D, and column E describes its components or content. Papers occupy columns F onward, with same-topic papers adjacent. Ten dimension colors distinguish the nine core dimensions and the research additions. V2 retains two sheets, 46 Yes/No groups, all metadata and numerical coverage formulas; its feature rows are 19?64. The detailed workbook retains feature rows 23?68. No extraction values or membership decisions changed during this layout revision. Pre-layout copies remain in `archive/2026-10-31_before_doctor_layout/`.
