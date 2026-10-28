# P11: Ke 2024, diagnostic-bias multi-agent simulation

26 October 2026. Original-study follow-up to the JMIR letter in [the five-paper screening](../../archive/2026-10-27/research_simplification/research/background/additional_papers_screening.md). All 39 primary-study questions are assessed below using the existing Present/Absent/NR/NA rules. One-reader extraction; no independent coding check or replication.

Ke Y, Yang R, Lie SA, et al. *Mitigating Cognitive Biases in Clinical Decision-Making Through Multi-Agent Conversations Using Large Language Models: Simulation Study*. Journal of Medical Internet Research 26:e59439 (2024). [DOI 10.2196/59439](https://doi.org/10.2196/59439). Source: [jmir-2024-1-e59439.pdf](../../papers/pilot_studies/P11_Ke_2024.pdf), 11 PDF pages. References below use PDF viewer pages. Main methods/results were read; Tables 1-3 were visually checked. Multimedia Appendices 1-3, exact prompts, per-run outputs and implementation code remain unchecked. This is the original study, distinct from Bousquet/Beltramin's later letter.

## Eligibility and contribution

**Keep as a clinical-case simulation of agent dialogue.** It uses selected misdiagnosis cases rather than exams or live care. This fits a simulation tier if such evidence is admitted; it does not demonstrate routine patient use or a clinician-with-AI intervention. Its contribution to our checklist is agent-role design, critique, final-answer synthesis and conversational error assessment. No external-tool capability should be inferred from AutoGen alone.

## Study details

| Item | Extracted evidence | PDF pages |
| --- | --- | --- |
| Cases | Fifteen published misdiagnosis case reports selected from 37 eligible reports after a 162-record search, plus one unpublished scenario from an attending's experience. Cases were selected for cognitive bias, sufficient initial information and a known final diagnosis; rare/unclear final diagnoses excluded. | 2-3, 5 |
| Inputs | Text case histories and preliminary investigations available before the initial diagnosis; subsequent investigations/treatments excluded. Image descriptions replace raw images. | 2-3 |
| Domains | Cross-disciplinary diagnoses spanning infectious disease, critical care, vascular disease and other specialties. | 6 |
| Model | GPT-4 Turbo through the OpenAI API. Exact immutable model snapshot and full sampling settings are not established from the checked main text. | 2 |
| Framework | AutoGen with role prompts. Framework 3: two junior residents and Recorder; Framework 4: add a Professional Expert; Framework 4-C: instead add a Senior Doctor directed to address cognitive bias. These are model personas, not actual clinicians in the team. | 3 |
| Decision process | Junior Resident I gives a quick initial diagnosis and revisits it after discussion. Junior Resident II challenges assumptions; expert/senior roles differ by configuration; Recorder summarizes findings, differential diagnoses and learning points. | 3-4 |
| Repetition | Sixteen cases times five repeats = 80 responses per framework, across three frameworks = 240 framework runs. Repeats do not create 80 independent patients per framework. | 4-6 |
| Reference/rating | Published final case diagnoses; two physician graders resolve discrepancies by discussion. Three doctors with at least five years' experience supply comparator answers on the scenarios. | 4 |
| Human comparison | Doctors asked for a top diagnosis and two additional differentials; agents finalize a most probable diagnosis plus an alternative. Exact rank-matching protocol should be checked in appendices. | 3-4 |
| Bias/hallucination assessment | Physician review of diagnostic errors and cognitive biases in conversations; hallucination includes false medical content or off-query responses. | 4, 7 |

## Findings and cautions

Table 2 (p. 6) gives final correct responses of 51/80 for Framework 3, 55/80 for Framework 4 and 61/80 for Framework 4-C; human comparator final diagnoses are 23/48. The reported odds ratio for Framework 4-C versus humans is **3.49, P=.002**. The later letter's 3.91 is not the value in the supplied original and should not replace it.

All framework first-responder initial diagnoses are reported incorrect (0/80). This first-responder was prompted to make swift assumptions; it is not a neutral optimized single-LLM baseline. Configuration effects mix team size, role content, multiple prompts and reasoning opportunity. No matched-budget single-model comparison isolates a benefit from having several agents.

The stated Fisher comparison pools repeats and human answers; appraisal should address dependence within the same 16 cases and raters. No reanalysis was performed. Top-two agent and human differential protocols also need alignment before claiming fair clinical superiority. The study says 240 responses encompass initial/final diagnoses, but 16 cases times five repeats times three frameworks already gives 240 runs, each with both stages; preserve this unit ambiguity.

Cognitive bias here means diagnostic reasoning patterns such as anchoring or premature closure, not demographic fairness. Hypothesized future clinical/EMR benefits were not measured. The authors describe an IRB exemption while also describing physician comparison/rating tasks; this extraction records their statements without making an independent ethics determination.

## All 39 feature decisions

Totals: **18 Present / 4 Absent / 16 NR / 1 NA**. NR means not reported or not established in the checked evidence; NA means not applicable to this tested setting. Present counts describe feature coverage, not study quality or clinical benefit.

| ID | Feature | Code | Evidence and limit | PDF pages |
| --- | --- | --- | --- | --- |
| F01 | Diagnosis and assessment | Present | Initial and revised differential diagnoses on selected case histories. | 3-6 |
| F02 | Treatment support | Absent | Evaluated endpoint is diagnosis; subsequent treatment/management information excluded from scenario inputs. No treatment-support task evaluated. | 2-4 |
| F03 | Documentation and summaries | Present | Recorder compiles clinical findings, diagnostic summaries and learning points. Not evaluated EHR documentation. | 3 |
| F04 | Patient education and counseling | Absent | Physician reasoning/education is discussed, but the experiment has no patient education/counseling task. | 2-4 |
| F05 | Medical specialty | Present | Clinical specialties and cross-disciplinary diagnoses explicitly described. | 6 |
| F06 | Target users | Present | Intended clinician diagnostic support/education is discussed; actual human doctors serve as comparators/raters, not an assisted-use cohort. | 2, 4, 7-8 |
| F07 | Model and version | Present | GPT-4 Turbo identified; exact dated snapshot/settings incomplete in main paper. | 2 |
| F08 | One agent or several | Present | Three- versus four-agent configurations and role substitutions are compared. Initial responder is not a fully matched standalone-model baseline. | 3, 6 |
| F09 | Information from clinical notes or records | Present | Text case histories derived from published reports and one unpublished experience. No live EHR access. | 2-3 |
| F10 | More than one input type | Absent | Raw images excluded; their descriptions are represented as text. | 2 |
| F11 | Finding outside information | NR | Investigators search PubMed to select cases; no external retrieval by the agents is established. | 2-3 |
| F12 | Sources behind answers | NR | References for input cases do not establish source-linked generated diagnostic answers. | 3-4, 6 |
| F13 | Breaking a task into steps | Present | Initial answer, critique/discussion, final diagnosis and recording have assigned stages/roles. Not a general open-ended planner. | 3-4 |
| F14 | Choosing and using tools | NR | AutoGen and LLM API use alone do not establish agent-invoked external analysis/search tools. | 2-3 |
| F15 | Reviewing and correcting answers | Present | Critic/senior discussion prompts the first responder to reconsider the initial diagnosis. | 3-4, 7 |
| F16 | Keeping information over time | NR | Dialogue and summaries provide context, but an explicit retained-state/memory mechanism, persistence lifetime or reset procedure is not established. | 3-4 |
| F17 | Different agent roles | Present | Final decision maker, critic, expert/senior and recorder responsibilities. | 3 |
| F18 | Reaching agreement between agents | Present | Junior Resident I makes the final diagnosis after considering discussion; configurations compare alternative advisory roles. Not a formal voting protocol. | 3-4 |
| F19 | Human approval and intervention | NR | Physician comparison/rating is not a runtime approval/override mechanism. | 4 |
| F20 | Withholding uncertain answers or asking for help | NR | No final abstention threshold or escalation rule established. Revising a diagnosis is not withholding it. | 3-4 |
| F21 | Unsupported, wrong or missing information | Present | Misdiagnosis, reasoning biases and hallucinated/off-query conversation content are assessed. | 4, 7 |
| F22 | Failures during tools or teamwork | Present | Authors report that a fifth agent failed to participate effectively despite prompt changes, limiting configurations to four. No external-tool failure assessment. | 3 |
| F23 | Recovering or undoing actions | NR | Role/prompt redesign and diagnostic reconsideration are not an implemented post-failure restoration or rollback procedure. | 3-4 |
| F24 | Protecting patient information | NR | Case sourcing and exemption are described, but no implemented privacy mechanism is established in checked main text. | 2-3 |
| F25 | Security threats and protections | NR | No permissions, sandbox, authentication or attack evaluation reported. | 2-4 |
| F26 | Explaining decisions | Present | Inspectable agent discussion and bias explanations accompany diagnostic reconsideration; no causal-faithfulness evaluation. | 3-5, 7 |
| F27 | Records of actions and decisions | Present | Explicit Recorder summarizes findings and decisions; conversations are reviewed for bias/hallucination. Complete persistent tool/approval logs and timestamps not established. | 3-4 |
| F28 | Correctness or prediction performance | Present | Initial/final diagnosis matching, repeated-run consistency and human comparisons. | 4-7 |
| F29 | Completing a whole task | NR | Diagnostic-answer correctness, not a separate measure of full workflow execution/completion. | 4-6 |
| F30 | Text quality and completeness | NR | Recorder output and hallucination review are described without a separate completeness/readability/text-similarity endpoint. | 3-4, 7 |
| F31 | Who assesses results and what is compared | Present | Case final diagnosis, two graders, three human comparators and three framework configurations. | 3-6 |
| F32 | Whether confidence matches correctness | NR | No model-confidence calibration analysis established. | 4-7 |
| F33 | Actual testing setting | Present | Offline clinical-case simulations, including selected published misdiagnosis reports; not prospective care. | 2-5 |
| F34 | Testing in other sites or populations | NR | One unpublished example is not an independent external validation cohort. | 3, 7-8 |
| F35 | Differences in performance or access between groups | NR | Cognitive biases are evaluated, not demographic/language/access group performance. | 4, 7-8 |
| F36 | Time and computational cost | NR | No measured token, latency, fee or computational-cost result in checked main paper. | 2-8 |
| F37 | Human workload and ease of use | NR | Educational potential is proposed; no user workload/usability evaluation. | 7-8 |
| F38 | Patient outcomes or experience | Absent | No care intervention or measured patient benefit/experience; future clinical studies explicitly requested. | 7-8 |
| F39 | Monitoring changes after use begins | NA | No ongoing deployment/monitoring period in this simulation. | 2-8 |

This paper is useful for role/critique fields while leaving tool access, operational human controls and memory largely unestablished. Do not transfer an AutoGen platform capability to the tested implementation without source support.
