# Checklist verification

26 October 2026. Targeted, single-reader recheck of all **73** general-review B cells and all **39** supplemental R31 cells (112 decisions). Six general B cells became S; 67 remain B. R31 had 25 NC cells, now assessed. Its existing human-approval and post-use-monitoring S marks became B. This is not an independent second coding check or a re-audit of every existing S/unestablished cell.

The CSV and Excel Evidence tab now both contain 468 feature-paper entries: 429 across the general reviews plus 39 R31 entries. R31 stays outside the 8-agentic/3-clinical recurrence denominators. All 39 features and their existing D01-D13 links are retained. Dimension links were checked against the feature definitions; no changes were needed.

S covers an organized category, field, comparison table, developed explanation or recommendation. It does not establish implementation or efficacy. X in Excel combines B and unestablished coverage, which remain distinct in the evidence. No question marks remain. Source pages are PDF viewer pages. R31 pp. 3-13 and its complete study table pp. 16-25 were checked in text; p. 24 was also visually checked. Primary papers and external supplements were not verified here. Brier score support in R31 comes from licensing-exam evidence and must not be described as clinical calibration validation.

Before-change workbook, CSV, comparison and source JSON are preserved in [the dated archive](../../../archive/2026-10-26/checklist_before_verification). The source extraction records remain historical first-pass notes; the decisions below supersede the affected coverage judgments.

Updated recurrence: **18/39 both groups; 19 agentic only; 2 below the agentic threshold.** Model/version and diagnosis/assessment now meet both thresholds; memory now meets the agentic threshold.

## General-review brief cells

| Review | Feature | Before | After | PDF pages | Reason |
| --- | --- | --- | --- | --- | --- |
| R01 | F04 | B | B | 20-21 | Medical education/clinical support examples do not develop patient education or counseling. |
| R01 | F06 | B | B | 8,20 | Clinicians are addressed without a developed target-user classification. |
| R01 | F12 | B | B | 35 | Retrieval/tool architecture does not establish source links behind generated answers. |
| R01 | F16 | B | S | 35 | Architecture comparison table specifies context preservation, memory management and context-window limits as design criteria; these are recommendations. |
| R01 | F20 | B | B | 21 | Clinician review is not explicitly triggered by uncertainty. |
| R01 | F26 | B | B | 35 | Audit trails are distinct from explanations of decisions. |
| R01 | F35 | B | B | 13,36 | Decision bias/architecture limitations do not develop patient-group performance or access assessment. |
| R01 | F37 | B | B | 22 | Burden reduction is mentioned without a developed workload/usability assessment. |
| R01 | F38 | B | B | 21 | Output evaluation does not establish a developed patient-benefit assessment. |
| R01 | F39 | B | B | 22 | Integration/future surveillance language does not develop a post-use monitoring procedure in the checked passages. |
| R04 | F07 | B | B | 10 | Names systems and model roles without a developed backbone/version comparison in the checked passage. |
| R05 | F07 | B | B | 3-4 | Reasoning and role categories do not supply a developed backbone/version comparison. |
| R08 | F07 | B | B | 18-19 | Systems and application domains are compared without a developed foundation-model/version field. |
| R08 | F10 | B | B | 22 | Lists of imaging/EHR tools do not establish combined input types. |
| R08 | F16 | B | S | 8 | Memory or state maintenance is an explicit predefined extraction field; this establishes review coverage, not a detailed memory taxonomy. |
| R08 | F27 | B | B | 10,24 | Auditability is a governance label without specifying the action/decision record. |
| R08 | F32 | B | B | 10 | Confidence indicators do not establish calibration against correctness. |
| R08 | F36 | B | B | 21-23 | Throughput and reviewer effort do not establish a developed machine runtime/computing-cost assessment. |
| R09 | F01 | B | S | 7-8 | Proposed task-specific triage and diagnostic/triage-concordance assessment explicitly address this question; no claim that the four included implementations performed diagnosis. |
| R09 | F12 | B | B | 6 | RAG grounds outputs in local knowledge but output-to-source links are not established. |
| R09 | F15 | B | B | 6 | Guardrails and evaluator models do not explicitly establish an iterative answer-revision loop. |
| R09 | F25 | B | B | 7-8 | Privacy breach/leakage indicators do not develop security attacks/protections. |
| R09 | F26 | B | B | 7 | Transparency is recommended without a developed explanation mechanism or assessment. |
| R09 | F29 | B | B | 8 | Time per case and failure rate do not explicitly assess completion of a whole multi-step task. |
| R10 | F01 | B | B | 8 | Diagnostics is mentioned but not developed as a task category in the checked passage. |
| R10 | F02 | B | B | 8 | Decision support is mentioned without a developed treatment-support task comparison. |
| R10 | F04 | B | B | 8 | Educational evaluation and patient communication do not establish patient education/counseling as a specific developed task. |
| R10 | F09 | B | B | 9 | Domain-specific training data are distinct from clinical notes/records used as system inputs. |
| R10 | F19 | B | B | 10 | Human evaluators and future supervisory roles do not establish operational approval/intervention controls. |
| R10 | F24 | B | B | 8,10 | Privacy is named as an ethical concern without a developed protective method or assessment. |
| R10 | F26 | B | B | 10 | Interpretability is recommended without a developed explanation method or assessment. |
| R10 | F34 | B | B | 9 | Multilingual grouping does not establish validation at independent sites/populations. |
| R10 | F35 | B | B | 9-10 | Bias is counted as a parameter without defining patient-group performance/access assessment. |
| R10 | F36 | B | B | 10 | Resource constraints are mentioned without a developed runtime/computing-cost assessment. |
| R10 | F38 | B | B | 8 | Potential effects on care do not specify patient-outcome measures. |
| R18 | F02 | B | S | 7,9 | RareAgents medication recommendation is described in the clinical-agent section and study table. |
| R18 | F03 | B | B | 9 | Clinical comprehension examples do not establish a developed documentation or summary-generation category. |
| R18 | F23 | B | B | 19 | Recovering focus after distraction is not recovery or undo of an executed action. |
| R22 | F07 | B | S | 17,20 | Study-comparison table identifies specific backbones/versions, including GPT-4o and GPT-4o-mini. |
| R22 | F32 | B | B | 10,21 | Confidence/uncertainty reporting does not establish a test of confidence against correctness. |
| R22 | F37 | B | B | 13,16 | Workload reduction is asserted through examples; no workload/usability measure or developed assessment method is specified. |
| R22 | F38 | B | B | 14,21 | Patient outcomes are identified as a gap without developed outcome measures in the checked passages. |
| R29 | F07 | B | S | 6 | Evaluation framework names specific baseline models/versions, including GPT-4/GPT-4o and Gemini-Pro; this is more specific than the family list on p. 2. |
| R29 | F12 | B | B | 6,8 | Transparency and traceability language does not establish links from generated answers to sources. |
| R29 | F16 | B | B | 2 | Memory is named as an architectural module without explaining retention or comparing a memory field. |
| R29 | F20 | B | B | 8 | Oversight and emergency responsiveness lack an uncertainty-triggered deferral rule. |
| R29 | F22 | B | B | 6 | General error/risk discussion does not develop tool-call or team-coordination failures. |
| R29 | F23 | B | B | 8 | Responding to errors is not a specified recovery or undo procedure. |
| R29 | F25 | B | B | 6,8 | General safety/privacy governance does not develop a security threat and protection. |
| R29 | F27 | B | B | 6,8 | Transparency/accountability language does not specify records of actions or decisions. |
| R29 | F32 | B | B | 7 | Confidence appears among humanistic indicators without calibration against correctness. |
| R29 | F33 | B | B | 9 | Real-world relevance and future case validation are not an actual study-setting classification. |
| R29 | F34 | B | B | 6,8 | Demographic/geographic concerns do not establish independent-site or population validation. |
| R34 | F04 | B | B | 26 | Clinical applications and future workflow discussion do not develop patient education/counseling. |
| R34 | F06 | B | B | 25 | Clinician co-design is mentioned without a target-user comparison or developed user field. |
| R34 | F16 | B | B | 26 | Recall wording does not specify persistent case or interaction information. |
| R34 | F20 | B | B | 25 | Intermediate human verification is not an uncertainty-specific withholding/escalation rule. |
| R34 | F27 | B | B | 25 | Traceability is mentioned without specifying an action/decision record. |
| R34 | F29 | B | B | 27 | Workflow emulation is discussed without a whole-task completion assessment. |
| R34 | F32 | B | B | 18 | Metacognitive limits do not establish confidence-versus-correctness calibration. |
| R34 | F35 | B | B | 25 | Diverse data and ethical concerns do not develop group performance/access assessment. |
| R34 | F36 | B | B | 18 | Cost-sensitive classification concerns error costs, not measured runtime/computing cost. |
| R34 | F38 | B | B | 25 | Potential clinical benefits lack a developed patient-outcome assessment. |
| R40 | F02 | B | B | 17 | Treatment recommendations appear as a high-risk oversight example, not a developed treatment-support task category. |
| R40 | F04 | B | B | 19 | Future behavioral-health applications do not establish patient education/counseling. |
| R40 | F14 | B | B | 12 | Fixed model/retrieval pipelines do not establish runtime tool choice by an agent. |
| R40 | F16 | B | B | 13 | Longitudinal source notes are distinct from retained agent state or interaction memory. |
| R40 | F20 | B | B | 17 | Risk-proportional clinician review does not establish uncertainty-triggered deferral. |
| R40 | F22 | B | B | 18 | EHR-template compliance is a workflow failure, not a developed tool-call/team failure category. |
| R40 | F23 | B | B | 18 | Adapting a documentation template is not recovery or undo of an executed action. |
| R40 | F27 | B | B | 18 | Monitoring/governance do not specify a record of actions or decisions. |
| R40 | F37 | B | B | 18 | Operational training/integration discussion lacks a developed workload/usability measure. |
| R40 | F38 | B | B | 17-18 | Patient-centered outcomes are recommended without developed specific outcome measures. |

## R31 supplemental cells

All 39 questions were considered; unestablished cells list the checked page range rather than a passage proving absence.

| Review | Feature | Before | After | PDF pages | Reason |
| --- | --- | --- | --- | --- | --- |
| R31 | F01 | NC | S | 16-17,21,25 | Study table develops diagnostic accuracy, symptom assessment and triage tasks. |
| R31 | F02 | NC | S | 18,25 | Weight-loss therapy, analgesic/opioid recommendations and ACS management are compared. |
| R31 | F03 | NC | S | 20-21,24 | Discharge-instruction generation and clinical-note information extraction are included. |
| R31 | F04 | NC | S | 20,22 | Patient discharge instructions and myopia education/readability are assessed. |
| R31 | F05 | NC | S | 21-22 | Clinical cases span psychiatry, cardiology, emergency care, rheumatology and dermatology. |
| R31 | F06 | NC | S | 12,17,22 | Developed clinician-use guidance is paired with patient-perspective symptom and education tasks. |
| R31 | F07 | S | S | 16-25 | Study table identifies models and versions. |
| R31 | F08 | NC | - | 3-13,16-25 | No developed comparison of one versus several agents. |
| R31 | F09 | S | S | 17,20-21,24-25 | MIMIC reports, discharge/SOAP notes and real encounter records are inputs. |
| R31 | F10 | NC | B | 17 | An acoustic-model prediction and patient statement are compared, without establishing combined raw input modalities. |
| R31 | F11 | NC | B | 16-25 | Simple question/retrieval is a broad table label; external information retrieval is not specified. |
| R31 | F12 | NC | - | 3-13,16-25 | No output-to-source evidence-link method; guideline comparators are different. |
| R31 | F13 | NC | - | 3-13,16-25 | No developed task-planning mechanism. |
| R31 | F14 | NC | - | 3-13,16-25 | No agent tool-selection/use mechanism. |
| R31 | F15 | NC | - | 3-13,16-25 | No iterative answer-checking/correction mechanism. |
| R31 | F16 | NC | - | 3-13,16-25 | No retained agent case/interaction state mechanism. |
| R31 | F17 | NC | - | 3-13,16-25 | No delegated agent-role comparison. |
| R31 | F18 | NC | - | 3-13,16-25 | No agent agreement/consensus mechanism. |
| R31 | F19 | S | B | 12 | Clinician critical appraisal/shared decisions are developed, but no operational approval, stop or override control is specified. |
| R31 | F20 | NC | - | 3-13,16-25 | No uncertainty-triggered withholding or escalation rule. |
| R31 | F21 | B | S | 18 | Chang study assesses safety, hallucination and accuracy of clinical-note outputs as explicit outcomes. |
| R31 | F22 | NC | - | 3-13,16-25 | No tool-call or agent-coordination failure analysis. |
| R31 | F23 | NC | - | 3-13,16-25 | No action recovery or undo procedure. |
| R31 | F24 | B | B | 18 | Privacy is named among output-assessment criteria without a developed protective control or disclosure test. |
| R31 | F25 | NC | - | 3-13,16-25 | No developed security attack/protection mechanism. |
| R31 | F26 | S | S | 12 | Explaining how an LLM reached a decision is developed as a clinician-facing research requirement. |
| R31 | F27 | NC | - | 3-13,16-25 | No specified action/decision record. |
| R31 | F28 | S | S | 21,24 | Accuracy, precision/recall and F1 are explicit measures. |
| R31 | F29 | NC | - | 3-13,16-25 | No whole multi-step task-completion assessment. |
| R31 | F30 | S | S | 17-18,20-22 | Readability and clinical content quality are explicit outcomes. |
| R31 | F31 | S | S | 6,16-25 | Extraction fields and study table specify evaluators, ground truth and model comparators. |
| R31 | F32 | NC | S | 24 | Tong study lists Brier score, a probability-error measure relevant to calibration; this is exam evidence, not a clinical calibration result. |
| R31 | F33 | S | S | 13,16-25 | Study table separates constructed cases/exams from real clinical records; real-world deployment bias remains a reported gap. |
| R31 | F34 | B | S | 21 | Hasheminasab explicitly evaluates external validation on a Global South EHR dataset and local fine-tuning. |
| R31 | F35 | S | S | 6-13,16-25 | Bias categories, affected groups, harms, comparisons and mitigation are the central synthesis. |
| R31 | F36 | NC | B | 4 | General efficiency claims do not develop runtime/computing-cost measurement. |
| R31 | F37 | NC | B | 4 | General workflow claims do not develop workload/usability measurement. |
| R31 | F38 | B | B | 11-13 | Potential harms, trust and future use are discussed without developed patient-outcome measures. |
| R31 | F39 | S | B | 3,11-13 | Monitoring training data and calling for future deployment-bias research do not develop a post-use change-monitoring method. |
