# Nine-dimension baseline review

Reviewed 27 November 2026. Scope: the submitted 40-report extraction. D1–D9 remain core. The former candidates D10–D14 were later replaced by four new dimensions, D10–D13; see [New_Dimensions.md](New_Dimensions.md). Counts below describe existing coding, rather than an independent re-extraction of all source papers.

## D3 still needs revision

**Keep D3, but revise its categories before writing the results.** Output and interaction are useful constructs. The present coding does not separate them well enough from clinical purpose.

All 40 reports have a D3 category, with eight observed categories. The largest, Diagnostic or management decision, contains 19 reports. Completeness therefore does not resolve the conceptual weakness.

Grouping by D1 and assigning the most common D3 label within each group reproduces **39/40 D3 labels (97.5%)**. This is a descriptive, in-sample association, not a prediction experiment. Clinical purpose and output can legitimately be related. However, all 40 D3 qualifications repeat the assigned output label and a Clinical task template. Together, these findings suggest that D3 often renames D1 instead of adding a separately evidenced account of output and interaction.

| Current D3 category | Reports |
| --- | ---: |
| Diagnostic or management decision | 19 |
| Clinical report or summary | 5 |
| Clinical dialogue | 5 |
| Evidence answer, query or calculation | 4 |
| Risk score or classification | 4 |
| Structured eligibility result | 1 |
| Executable treatment plan | 1 |
| Workflow assessment or recommendation | 1 |

The categories mix an artifact (report), a clinical function (decision), an interface (dialogue), and actionability (executable plan). A diagnostic system may emit JSON and a narrative explanation; a treatment system may do the same. Those similarities are hard to see in the current categories.

### Proposed coding pilot, within D3

Use two fields under the same core dimension. These are provisional fields, not adopted recodings:

| Field | What to record | Starting examples |
| --- | --- | --- |
| Output artifact | What the evaluated system actually emits, allowing multiple artifacts where evidenced | Narrative text; numeric score/class; structured record; ranked candidates; executable artifact |
| Interaction mode | How the evaluated system exchanges information with its clinical user or downstream workflow | One user request; multiple user turns; human review/handoff; automated workflow |

Record the system boundary, recipient, PDF page, and supporting passage. Distinguish intermediate agent messages from the final clinical output. Internal multi-step reasoning is insufficient evidence of multi-turn user interaction. A recommendation is insufficient evidence of an executed clinical action. Separate intended functionality from the configuration actually evaluated.

[D3_Source_Pilot.csv](D3_Source_Pilot.csv) records six initial source spot checks. For example, P26 describes structured extraction plus ranked trial candidates and rationale, while P37 describes an AI report reviewed by a physician. These illustrate why artifact and interaction deserve separate fields. This pilot has not established independent coder agreement or finished the 40-report re-extraction.

[D3_Evidence_Check.csv](D3_Evidence_Check.csv) is the full 40-report worklist. Preserve the submitted labels until a revised codebook has been piloted, disagreements resolved, and all 40 sources checked. Use Not Reported, Not Evaluated, Not Applicable, and explicit absence distinctly in the next extraction; retain a text qualification if the form requires Yes/No.

## Review of all nine core dimensions

| Dimension | Current qualifying coverage | Assessment and next action |
| --- | ---: | --- |
| D1 Clinical purpose and users | 40/40 | Retain. Keep purpose distinct from the actual recipient, user role, and care setting; verify those details from sources. |
| D2 Clinical input data | 40/40 | Retain. Distinguish inputs to the whole system from inputs directly consumed by the LLM. |
| D3 Outputs and interaction | 40/40 | Revise first. Code artifact and interaction separately with source evidence. |
| D4 LLM model and knowledge | 40/40 | Retain. Three broad family labels conceal model roles, grounding, and adaptation; use supporting fields and avoid inferring these from a family name. |
| D5 System and agent design | 40/40 | Retain. Two entries explicitly say architecture incompletely reported. Verify controller decisions, stage, tools, planning, and memory; do not equate every staged pipeline with model-directed agency. |
| D6 Clinical integration and use | 40/40 | Retain. Verify that labels describe observed use. The existing counts are 15 retrospective, 13 clinician case evaluations, 2 prospective silent, and 10 clinical practice. They do not establish patient benefit. |
| D7 Study and evaluation design | 40/40 | Strengthen. Its three current categories describe data origin (real, constructed, mixed), while the definition also promises design, sampling, comparators, and validation. Add explicit supporting design fields within D7. |
| D8 Evaluation outcomes | 40/40 | Retain. Preserve endpoint definitions, units, comparators, and denominators. Do not pool unlike metrics or treat a human rating as a patient outcome. |
| D9 Safety and oversight | 30/40 | Retain and verify. Twenty reports are coded measured safety/error outcomes, ten described safeguards, and ten Not Reported. Missing reporting is different from evidence of no safeguard. |

Coverage is an availability measure. It is not a score of study quality, construct validity, or evidence strength. D3 is the clearest conceptual repair; D7 and the source-to-form checks also need attention.

## Full-text versus Yes/No consistency

The form's 2,760 taxonomy category-membership cells match the full workbook's assigned categories (2,680 before D10–D13 replaced D10–D14). Its thirteen reporting indicators also track populated supporting fields. That agreement does not prove the excerpts support the indicators scientifically.

| Report | Cells | Issue to resolve |
| --- | --- | --- |
| P7 | Full taxonomy G43; form G109 | External-validation flag is Yes, but the extracted text proposes future multisite validation and includes a bibliographic reference. Check the methods/results for performed external validation. |
| P8 | Full taxonomy H43; form H109 | Flag is Yes, but the excerpt proposes future heterogeneous validation and includes reference text. Separate performed evaluation from future work. |
| P6 | Full taxonomy F50; form F116 | Collaboration flag is Yes, while the excerpt describes error adjudication. Check whether it supports agent collaboration rather than evaluator activity. |

No scientific cells were changed during repository cleanup. The next revision should require direct evidence of the construct rather than merely a populated excerpt. The form also uses No when a primary classification is Not Reported; preserve that qualification when interpreting results.

## Dimensions D10–D13

The five earlier candidates applied to few reports (clinical meaning preservation 4/40, human–AI error complementarity 0/40, model-provider diversity 2/40, scoring-method dependence 2/40, evaluator-context dependence 0/40). They were retired on 27 November 2026 and replaced by four dimensions. Each covers an aspect that the background reviews do not code per study, and each is present in at least 20 of the 40 reports.

| Dimension | Present in | Main pattern |
| --- | ---: | --- |
| D10 Attribution of agentic gain | 31/40 | 23 hold the model constant; 8 compare only with a different or unreported model; 9 have no baseline without the agent design |
| D11 Backbone model comparison | 27/40 | 16 run the same system on several LLMs; 11 use several LLMs without swapping them |
| D12 Model hosting | 26/40 | 12 local, 11 cloud API, 1 web interface, 2 mixed; 14 do not state hosting |
| D13 Model choice and configuration reporting | 27/40 | 12 report both rationale and configuration; 13 report neither |

Definitions, coding rules and the review-coverage screen are in [New_Dimensions.md](New_Dimensions.md) and [Review_Coverage_Scan.csv](Review_Coverage_Scan.csv). Every candidate's disposition is in [Candidate_Dimensions.csv](Candidate_Dimensions.csv). The selected corpus favors available information, so these frequencies should not be presented as prevalence across the entire field.

## Reproducible inputs

- [Full workbook](../../Agentic_AI_Clinical/Full_taxonomy.xlsx): Full taxonomy F11:AS36 and Definitions A6:G18.
- [Dimension coverage](Dimension_Coverage.csv), [D1–D3 cross-tab](D1_D3_Cross_Tab.csv), and [audit calculations](taxonomy_audit.json).
- Run `python tools/review_taxonomy.py` from the repository root to regenerate the baseline descriptive tables. The separately maintained source pilot is not overwritten. (Script removed on 17 December 2026; it is in commit `20c401d`.)
