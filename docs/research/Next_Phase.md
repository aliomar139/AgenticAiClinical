# Next phase: evidence, dimensions, then paper

The accepted starting point is the submitted forty reports, nine core dimensions (D1–D9) and four added dimensions (D10–D13). This phase should produce a defensible codebook and a paper whose claims can be traced to the sources.

## 1. Repair D3 and complete the source audit

Start with the six examples in [D3_Source_Pilot.csv](D3_Source_Pilot.csv). Test the artifact and interaction fields proposed in [Dimension_Review.md](Dimension_Review.md) across contrasting systems. Include multiple artifacts and ambiguous cases instead of forcing one clinical-purpose label.

Write definitions, inclusion/exclusion rules, handling of missing evidence, and worked examples. Have a second reader independently code the pilot, record agreement and disagreements, then resolve the codebook. Independent review is pending; no agreement statistic exists yet. Extend the agreed coding to all forty using [D3_Evidence_Check.csv](D3_Evidence_Check.csv).

In parallel, verify reporting flags against methods/results, starting with P7/P8 external validation and P6 collaboration. A passage about planned work or a cited study must not establish a performed capability. Check D7 design/comparator fields and D9 safeguards separately from measured safety outcomes. Record source pages and retain an audit trail for every changed code.

**Exit condition:** every revised classification has source evidence or an explicit missing/uncertain status, disagreements are recorded, and the full workbook and form agree under the revised codebook.

## 2. Candidate dimensions (decided 27 November 2026)

The five legacy candidates (former D10–D14) applied to 0–4 of the 40 reports and were retired. They were replaced by D10 attribution of agentic gain, D11 backbone model comparison, D12 model hosting, and D13 model choice and configuration reporting. Each was required to be uncoded per study in the 27 background reviews and present in at least 20 of the 40 reports. All forty reports are coded with source pages in both workbooks. See [New_Dimensions.md](New_Dimensions.md), [Review_Coverage_Scan.csv](Review_Coverage_Scan.csv) and the decision log in [Candidate_Dimensions.csv](Candidate_Dimensions.csv), which also records the aspects tested and not adopted.

Remaining work: a second reader codes D10–D13 for a sample of reports and disagreements are resolved. The review-coverage screen used keyword search and passage reading. Page-level framework mapping in [Review_Comparison_Worklist.csv](Review_Comparison_Worklist.csv) is still needed before the paper states novelty without qualification. Personalization, calibration, drift, counterfactual reasoning and memory reliability remain unadopted ideas.

**Exit condition:** second-reader agreement on D10–D13 is recorded and the codebook version used by the paper is fixed.

## 3. Reconcile review methods and denominators

Document how the 85-report eligible pool led to the forty-report comparative selection; see [Selection_40.md](Selection_40.md). Recover search dates, sources, eligibility decisions, and report/cohort linkage from the archive. Decide whether the paper reports the full eligible review with a selected taxonomy analysis, or a clearly bounded purposive comparative study. This is a reporting-method decision, not a reason to invent exclusion decisions.

Update the flow figure only after reconciling those counts. [PRISMA 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC8005925/) calls for explicit selection and synthesis methods; selecting a well-reported subset should be disclosed. Record design-appropriate appraisal and avoid treating extraction completeness as risk of bias.

**Exit condition:** the methods, registry, flow diagram, analysis denominator, and limitations describe the same evidence set and selection process.

## 4. Write the paper from the agreed extraction

Use [the manuscript outline](../manuscript/Outline.md) and [Claim_Evidence.csv](../manuscript/Claim_Evidence.csv). Draft methods and descriptive results first, then the introduction, discussion, and abstract. Verify every number against the final codebook version.

Useful figures are the reconciled study flow, final dimension definitions, a report-by-dimension evidence map, and cross-topic system profiles. Retain source-specific denominators and units. Aggregate performance only where tasks, comparators, outcomes, and units support it; otherwise use structured narrative comparison.

Distinguish described capabilities, evaluated capabilities, and clinical effects. Do not claim superiority, clinical benefit, dimension novelty, or reproducibility without the corresponding evidence. The archived 85-report manuscript is historical context; rewriting its count alone would leave the argument and results inconsistent.

**Exit condition:** every central claim has a source/table, unresolved checks are visible, all figures match the final extraction, and an independent paper review has been completed.
