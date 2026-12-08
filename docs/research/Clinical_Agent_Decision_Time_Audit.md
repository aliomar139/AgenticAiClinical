# Clinical agent evidence at the time of a decision

**Audit started 4 December 2026.** This extends the [nine-report diagnostic pilot](Clinical_Agent_Decision_Time_Pilot.md). The completed pilot, the selected registry, and the full retained-report inventory are separate source records. This audit uses the 40 previously selected reports and the other 45 retained reports as two groups.

**Main result.** Sixty-one of the 85 reports have a qualifying clinical decision evaluation. Fourteen evaluated staged or interactive inputs, and five of those scored an action within that same evaluation. Two involved information gathering in real patient encounters. These are counts of what the reports evaluated. The main paper and figures report the audit separately from the original 40-report taxonomy. [Evidence table](Clinical_Agent_Decision_Time_Evidence.csv).

## Question and scope

What patient evidence did the agent have at the clinical decision it was evaluated to support, and did the evaluation measure the appropriate decision or output at that point? The audit examines published methods, benchmarks, and results. For actionable conclusions, distinguish the evidence for deciding from evidence for acquiring the information needed to decide.

Screen all retained reports. Include a scored, validated, or observed patient- or case-specific clinical decision, such as a diagnosis, triage, risk estimate, eligible care or referral, personalized recommendation, or clinical planning. Include simulated decisions and decisions made using information already supplied when these match the intended task. Screen generic educational or information-retrieval capacity, documentation without assessment of a clinical decision, user satisfaction only, and agent process demonstrations separately. If the available source cannot distinguish an evaluated decision from an intended application, keep it unresolved with the specific evidence gap.

## What an evaluation row should capture

| Field | Coding rule |
| --- | --- |
| Evaluated decision and setting | Name the output, the intended clinical point if reported, and how the cases were obtained. Keep the timing of the clinical task separate from prospective or retrospective data collection. |
| Evidence supplied and evidence acquired | Record initially supplied patient information, later supplied stages, and evidence obtained by a simulated or real agent interaction. Evidence gathering involves acquiring patient-specific information the agent did not already have. A tool that interprets an image already supplied and a search for general guidelines are different activities. |
| Fit between input and intended decision | Use a clear applicable constraint if documented, such as a specific admission anchor, information restricted to the reported clinical stage, or action-restricted benchmark. Flag confirmed later or privileged information only when the study establishes the timing or restriction and documents the relevant input. If the timing cannot be reconstructed, record the specific uncertainty. |
| What the reference measures | Record the reference and when it applies. A later-confirmed diagnosis can validly establish the disease outcome for an earlier prediction. Establish separately whether reasoning about the immediate action, deferral or test choice was scored. Where an author identifies a clinically material reference-time mismatch, record the scope with the source. |
| Result and scope | Capture numbers when supported, including denominator, deferral and timing. Report within-evaluation comparisons where appropriate. Retain separate cohort or evaluation rows when inputs, timing, scoring, or setting differ materially. Consolidate only configurations that share those characteristics. |

For report-level summaries, count one report once per indicator or use a stated mutually exclusive summary rule. For evaluation-level summaries, label the denominator and retain linkage to report and overlapping cohorts. Mark absence of reporting separately from a documented absence of a control. These are methodological descriptions, without an overall quality score or a pooled causal estimate. Use “Other retained 45” as a descriptive group, given the reporting-based selection of the 40.

## Evidence checks

1. Read the report's relevant methods and results and follow the supplement when a field is unclear. Retain a page, table, section, or supplement locator for every substantive judgment. Keep an auditable screen for reports without an extractable decision.
2. Reconcile denominators and independently recompute selected worked examples. For before/after information comparisons, check shared cases, staged inputs, and changes in reference or grader. Report an opportunity-adjusted outcome only when the necessary numerator and denominator are available.
3. Recheck what the closest reviews actually extracted. Compare empirical work on fixed versus dynamic information and practice guidance on clinical benchmark design with the evaluation-level results. Limit novelty to the additional evidence produced by this audit.
4. Summarize the 40 and 45 separately and compare the story under more conservative treatment of ambiguous records. Keep the final manuscript claims and plotted totals traceable to evidence rows.

## Nearby published work

The earlier pilot identifies Ren et al. on fixed and interactive clinical benchmarks, and Gorenshtein et al. and El Arab et al. on agent evaluation and comparator design. Additional comparators to appraise are the process-aware benchmark perspective, the clinical-agent evidence map, and the MIMIC-CDM primary benchmark, which already directly tests providing all evidence against gathering it. The proposed contribution is a corpus-wide account of which decisions the published evaluations support and what changes when the evidence stage or scoring changes. [How to benchmark medical AI agents](https://doi.org/10.1371/journal.pmed.1005170) · [Clinical-agent evidence map](https://doi.org/10.1038/s41746-026-02960-4) · [MIMIC-CDM evaluation](https://doi.org/10.1038/s41591-024-03097-1).

| Prior work checked | Implication for our claim |
| --- | --- |
| [Ren et al., Sections 3.1 and 5.2](https://doi.org/10.1002/inm3.70056) distinguish static and sequential benchmarks and build an admission-oriented benchmark that seeks to limit future information. | The underlying problem and an evaluation design addressing it already exist. Our report-level findings concern where published agent evaluations document such conditions and which endpoints they grade. |
| [El Arab et al., Sections 3.2 and 4 and Appendix A](https://www.mdpi.com/2227-9032/14/22/3979) code comparator attribution and practical limitations of information and tool access. | Their focus is what the comparison can attribute to agency and how that evidence connects to action and outcomes. We extract when patient information is released and compare the target decision with the scoring reference, including within staged evaluations. |
| [Ruhrberg Estévez et al., Fig. 1 and benchmark proposal](https://doi.org/10.1371/journal.pmed.1005170) recommend scoring action appropriateness, trajectory safety and resource stewardship. [Hager et al.](https://doi.org/10.1038/s41591-024-03097-1) directly compare a supplied workup and active information gathering. | There is strong precedent for the question. The supportable novelty is the measured gap across the retained corpus, the case-specific examples, and the coding table linking those findings to original evaluations. The checked reviews do not supply these counts for the retained corpus. |

## Results and checks

| Report-level measure | Selected 40 | Other retained 45 | Total |
| --- | ---: | ---: | ---: |
| Eligible for this audit | 30 | 31 | 61 |
| Outside scope | 8 | 13 | 21 |
| Unresolved | 2 | 1 | 3 |
| At least one explicit input timing rule | 12 | 7 | 19 |
| At least one staged or interactive evaluation | 8 | 6 | 14 |
| Clinical action scored in a staged or interactive evaluation | 3 | 2 | 5 |
| Information acquisition in a real patient encounter | 2 | 0 | 2 |

The evidence table has 93 rows and 85 distinct report IDs. Sixty-nine describe eligible evaluations or groups of arms sharing the relevant clinical conditions. These rows are source records and can share patients. They are not a count of independent trials. An explicit rule can restrict admission records or specify simulator evidence release. It does not in itself prove that every input was available in real practice. For the action indicator, count a scored case-specific clinical choice. The mere availability of a test-order command or a count of its uses does not qualify. AgentClinic reports diagnostic correctness, information coverage and consultation outcomes, so its benchmark was kept in the staged or interactive count without counting it as scoring the appropriateness of a clinical action.

**Sensitivity to scope.** The three unresolved reports are P36, P83 and P104. If all three prove eligible, staged or interactive evaluation could account for 14 to 17 of 64 eligible reports, depending on how those cases are resolved. Removing the four radiotherapy planning reports from the main eligible tally yields 14 of 57 rather than 14 of 61 staged or interactive reports. If case-specific nutrition coaching is also treated as outside clinical-action scope, the staged or interactive count falls from 14 to 13 and the action numerator from five to four. These checks address classification sensitivity without assuming that the 40 were randomly drawn from the 85.

### Worked checks for the manuscript

- **SpAgents, P31.** We extracted the full-cohort rows of Table 5 for all four workup stages. Multiplying the fraction answering definitively by accuracy among definite answers reproduces each published all-assignment yield to the reported rounding. History alone yields 8.26% correct definite decisions, then 7.34% with inflammatory markers, 57.98% after adding HLA-B27, and 85.32% after adding MRI. There is no monotonicity assumption. The test says how often a definite answer is correct and how often it is given. Appropriateness of an “unsure” decision is a separate endpoint. The four transcribed rows drive the new chart. [Primary study, Table 5](https://doi.org/10.1038/s41746-026-02372-4) · [Chart input](../../Agentic_AI_Clinical/paper/latex/decision_time_spagents.csv).
- **Reference timing, P50 and P95.** The on-premise agent paper reports physician-reviewed examples where admission priorities and the diagnosis established later differed. The CARE-AD study reports accuracy of 0.83 one day before the first coded diagnosis and 0.53 ten years before it, while noting that clinical diagnosis preceded coding in some manually reviewed cases. The first example concerns what the reference judges. The second concerns which date can anchor an early prediction. Neither supports a corpus-wide frequency of timing errors. [On-premise agent](https://doi.org/10.1038/s41591-026-04609-x) · [CARE-AD, Table 4 and limitations](https://doi.org/10.1038/s41746-025-01940-4).
- **A valid later reference, P17.** The hematology study supplied case documents a day before the tumor board, blinded the board to the output, and compared the previous-day recommendation with the decision reached the following day. Of 92 consecutive cases, 64 met inclusion criteria. The agent agreed with the board in 53 of those 64 cases (82.8%). This is a prospective evaluation of recommendation agreement. It does not show changes in care or patient outcomes. [HemaGuide, Fig. 6a](https://doi.org/10.1038/s41591-026-04494-4).

**Contribution for the paper.** We document which clinical decisions are supported by published clinical-agent evaluations by connecting the decision point, the patient evidence provided or acquired, and the outcome used to judge the system. Evidence for making the next decision remains much narrower than evidence about the final output. The claims are a post hoc descriptive audit of the retained pool. Independent duplicate extraction and formal risk-of-bias assessment are still outstanding.
