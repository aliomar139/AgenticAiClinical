# Clinical feature pilot results

**Working recommendation: use 75 main features instead of 85. Keep eight sparse fields as optional, and combine two duplicate questions with existing task/workflow descriptions.**

All 46 provisional clinical papers received a targeted source audit. This added or rechecked 658 feature entries (650 distinct cells). Earlier checked evidence was also retained. No new papers were downloaded.

## What these counts mean

A confirmed example has source evidence describing the feature or evaluating that outcome. These are minimum confirmed reporting counts, not estimates of prevalence. An evaluated outcome can have a negative or nonsignificant result.

The matrix contains 1320 confirmed cells and 2328 unresolved cells across 89 available records and 46 papers. **This is not a completed exhaustive positive/negative extraction.** Every paper was checked, but many individual features remain unclear; none was automatically marked absent because a keyword was missing. A follow-up negative audit could change some counts and decisions.

The 21 agent/workflow examples and 17 documentation examples overlap the 46 papers. Task/input options, including rare genetic or signal inputs, stay available because alternatives are not supposed to occur in every paper.

## Strongest recurring comparison questions

| Feature | Confirmed / 46 |
| --- | ---: |
| Clinical specialty | 46 |
| System structure | 46 |
| Study design | 46 |
| Where and how testing occurred | 46 |
| Evaluation method | 45 |
| Source of data or cases | 44 |
| Evaluation sample | 44 |
| Free-text input | 43 |
| Text response | 43 |
| Model or product name and version | 43 |
| Intended users | 42 |
| Patient population | 42 |
| Care setting | 41 |
| Correctness | 39 |
| Comparison condition | 36 |
| Reference standard | 34 |
| Prompt instructions and examples | 32 |
| Diagnosis or assessment | 28 |
| Clinical document output | 23 |
| Task steps and planning | 23 |

## Fields removed from the main form

| Feature | Confirmed / 46 | Action |
| --- | ---: | --- |
| Code execution | 1 | Optional; retain evidence and collect when reported. |
| Communication quality | 4 | Optional; retain evidence and collect when reported. |
| Patient experience | 1 | Optional; retain evidence and collect when reported. |
| Patient health outcomes | 1 | Optional; retain evidence and collect when reported. |
| Clinician wellbeing | 2 | Optional; retain evidence and collect when reported. |
| Cost | 5 | Optional; retain evidence and collect when reported. |
| Security | 2 | Optional; retain evidence and collect when reported. |
| Accountability | 5 | Optional; retain evidence and collect when reported. |
| Other clinical task | 1 | Fold into clinical-purpose/task description. |
| Stages of care covered | 3 | Fold into Fit with clinical work. |

Specific security controls and accountability remain important reporting gaps. Their optional placement reduces the routine form; it does not claim they are unimportant or unnecessary for clinical use.

## Eight-field recheck completed

The eight proposed optional fields were rechecked across all 46 supplied texts: 368 paper-feature judgments. This was a targeted repeat check by the same assistant, not independent double coding. The main selection stays at 75.

| Feature | Previously confirmed | Confirmed after recheck | Decision |
| --- | ---: | ---: | --- |
| Code execution | 1 | 1 | Keep optional |
| Communication quality | 2 | 4 | Keep optional |
| Patient experience | 1 | 1 | Keep optional |
| Patient health outcomes | 1 | 1 | Keep optional |
| Clinician wellbeing | 2 | 2 | Keep optional |
| Cost | 3 | 5 | Keep optional |
| Security | 2 | 2 | Keep optional |
| Accountability | 4 | 5 | Keep optional |

What changed:

- Communication quality now has four examples: automated simulated-dialogue ratings in Cheng and Yu, physician-rated MDT report communication in EvoMDT, and patient-rated clinician communication in Fuster-Casanovas. These subtypes must not be treated as interchangeable.
- Cost now has five examples: Ge reports dollar/token costs; Ibrahim reports tokens/tool calls; Lu reports API calls; Trejo reports EUR generation prices; Xiang reports simulated resource cost. Only Ge and Trejo establish monetary model-generation costs here.
- Accountability now has five explicit examples after adding Heilmeyer. Two describe implemented review/decision responsibility; three state intended or professional responsibility. This does not establish tested legal-governance mechanisms.
- Patient experience remains one real-patient study; actor feedback is excluded. Patient health outcomes remain one study; prediction accuracy and rated potential harm do not count.
- Clinician wellbeing remains two: one qualitative interview study and one validated burnout instrument. Security remains two described mechanisms; HIPAA/privacy statements alone do not qualify.

The sparse fields remain available as optional details; none is permanently deleted. Code execution is restricted calculation in the single example, not unrestricted model-generated coding. Safety, privacy and human review remain in the main checklist.

Not reported means no qualifying evidence was located in this targeted supplied-text check. It does not mean the system lacks the feature. Not applicable is used for patient-experience/health-effect measurement in offline evaluations without real-patient system exposure; related proxy claims remain separately identified. One cost discussion in Yuan remains unclear because numerical results with units were not established. Other framework cells were not resolved by this limited recheck.

The [recheck CSV](../outputs/clinical_feature_test_20261028/optional_feature_recheck.csv) lists all 368 judgments and source-page context. The workbook includes the same recheck.

Next: use the75-field form as a working version, preserve optional details, and independently verify sensitive/ambiguous judgments before calling the instrument validated. Formal database searching and PRISMA selection remain separate.

## Every feature and decision

Rows are sorted by confirmed reporting across the 46 papers. Agent and documentation counts use the existing relevant groups; membership is provisional. Unresolved is shown separately.

| Feature | All 46 | Agent21 | Documentation17 | Unresolved /46 | Decision |
| --- | ---: | ---: | ---: | ---: | --- |
| Clinical specialty | 46 | 21 | 17 | 0 | Keep common question |
| System structure | 46 | 21 | 17 | 0 | Keep common question |
| Study design | 46 | 21 | 17 | 0 | Keep common question |
| Where and how testing occurred | 46 | 21 | 17 | 0 | Keep common question |
| Evaluation method | 45 | 20 | 17 | 1 | Keep common question |
| Source of data or cases | 44 | 20 | 16 | 2 | Keep common question |
| Evaluation sample | 44 | 19 | 17 | 2 | Keep common question |
| Free-text input | 43 | 21 | 15 | 3 | Keep relevant category |
| Text response | 43 | 19 | 17 | 3 | Keep relevant category |
| Model or product name and version | 43 | 18 | 17 | 3 | Keep common question |
| Intended users | 42 | 19 | 17 | 4 | Keep common question |
| Patient population | 42 | 20 | 14 | 4 | Keep common question |
| Care setting | 41 | 17 | 17 | 5 | Keep common question |
| Correctness | 39 | 17 | 14 | 7 | Keep when applicable |
| Comparison condition | 36 | 15 | 12 | 10 | Keep common question |
| Reference standard | 34 | 19 | 8 | 12 | Keep common question |
| Prompt instructions and examples | 32 | 15 | 11 | 14 | Keep common question |
| Diagnosis or assessment | 28 | 20 | 1 | 17 | Keep relevant category |
| Clinical document output | 23 | 6 | 17 | 23 | Keep relevant category |
| Task steps and planning | 23 | 20 | 2 | 23 | Keep for relevant systems |
| Clinical documentation | 20 | 4 | 17 | 26 | Keep relevant category |
| Agent roles and assigned tasks | 20 | 20 | 0 | 1 | Keep for relevant systems |
| Privacy | 19 | 7 | 11 | 27 | Keep common question |
| How agents work together | 18 | 18 | 0 | 1 | Keep for relevant systems |
| Knowledge sources | 17 | 12 | 1 | 29 | Keep when applicable |
| Fit with clinical work | 17 | 5 | 12 | 29 | Keep common question |
| Completeness | 17 | 5 | 12 | 29 | Keep when applicable |
| Treatment planning | 16 | 9 | 0 | 29 | Keep relevant category |
| Safety checks and observed errors | 16 | 9 | 6 | 30 | Keep common question |
| Number of agents | 15 | 15 | 0 | 6 | Keep for relevant systems |
| Structured output | 14 | 7 | 6 | 32 | Keep relevant category |
| Memory and how long it lasts | 14 | 13 | 1 | 32 | Keep for relevant systems |
| Correction during system use | 14 | 13 | 1 | 28 | Keep for relevant systems |
| Retrieval of external information | 13 | 9 | 1 | 32 | Keep when applicable |
| Actions and required approval | 13 | 6 | 7 | 33 | Keep for relevant systems |
| Structured patient data | 12 | 8 | 1 | 33 | Keep relevant category |
| Human review and control | 12 | 1 | 10 | 33 | Keep common question |
| Use of external tools | 11 | 8 | 3 | 35 | Keep for relevant systems |
| Clinical suitability | 11 | 5 | 3 | 35 | Keep when applicable |
| Links to supporting evidence | 11 | 8 | 2 | 35 | Keep when applicable |
| Clinician time and workload | 10 | 1 | 10 | 36 | Keep when applicable |
| User experience | 10 | 1 | 8 | 36 | Keep when applicable |
| Record of actions | 10 | 8 | 1 | 36 | Keep for relevant systems |
| Model openness | 9 | 5 | 1 | 37 | Keep common question |
| Integration with the clinical record system | 9 | 1 | 8 | 36 | Keep when applicable |
| Implementation barriers | 9 | 1 | 7 | 37 | Keep common question |
| Audio input | 8 | 0 | 8 | 38 | Keep relevant category |
| Tested languages | 8 | 2 | 5 | 38 | Keep common question |
| Encounter type | 8 | 2 | 7 | 38 | Keep when applicable |
| Medical images | 7 | 4 | 2 | 36 | Keep relevant category |
| Agent framework | 7 | 7 | 1 | 39 | Keep for relevant systems |
| Consistency of generated answers | 7 | 2 | 2 | 39 | Keep when applicable |
| Readability | 7 | 2 | 5 | 39 | Keep when applicable |
| System response time | 7 | 4 | 2 | 39 | Keep when applicable |
| How decisions are explained | 7 | 6 | 0 | 39 | Keep when applicable |
| Medication safety | 6 | 4 | 0 | 40 | Keep relevant category |
| Dialogue format | 6 | 3 | 2 | 40 | Keep when applicable |
| Specialist clinical tools | 6 | 6 | 0 | 40 | Keep for relevant systems |
| Duration of use | 6 | 1 | 5 | 40 | Keep when applicable |
| Failure recovery | 6 | 6 | 0 | 40 | Keep for relevant systems |
| Delivery channel | 5 | 1 | 5 | 41 | Keep optional |
| Reading or changing patient records | 5 | 1 | 4 | 41 | Keep when applicable |
| Use and adoption | 5 | 1 | 4 | 41 | Keep when applicable |
| Testing on new data or at another site | 5 | 4 | 1 | 41 | Keep common question |
| Cost | 5 | 4 | 1 | 1 | Keep optional after recheck |
| Fairness and access | 5 | 1 | 3 | 40 | Keep common question |
| Accountability | 5 | 1 | 2 | 0 | Keep optional after recheck |
| Model training or fine-tuning | 4 | 1 | 3 | 41 | Keep when applicable |
| Reasoning quality | 4 | 4 | 0 | 42 | Keep when applicable |
| Communication quality | 4 | 3 | 1 | 0 | Keep optional after recheck |
| Stages of care covered | 3 | 2 | 0 | 43 | Merge into existing field |
| Genetic data | 3 | 2 | 0 | 43 | Keep relevant category |
| Correct use of tools | 3 | 3 | 0 | 43 | Keep for relevant systems |
| Usability | 3 | 1 | 2 | 43 | Keep when applicable |
| Patient education or communication | 2 | 1 | 1 | 44 | Keep relevant category |
| Consent for system use or recording | 2 | 0 | 2 | 41 | Keep when applicable |
| Frequency of use | 2 | 1 | 2 | 44 | Keep optional |
| Duration of each interaction | 2 | 0 | 2 | 44 | Keep optional |
| Task completion | 2 | 2 | 0 | 44 | Keep for relevant systems |
| Clinician wellbeing | 2 | 1 | 2 | 0 | Keep optional after recheck |
| Stopping or asking for clinical help | 2 | 2 | 0 | 40 | Keep for relevant systems |
| Security | 2 | 0 | 1 | 0 | Keep optional after recheck |
| Follow-up or monitoring | 1 | 1 | 0 | 44 | Keep relevant category |
| Other clinical task | 1 | 1 | 0 | 45 | Merge into existing field |
| Physiological signals | 1 | 1 | 0 | 45 | Keep relevant category |
| Code execution | 1 | 1 | 0 | 0 | Keep optional after recheck |
| Patient experience | 1 | 0 | 1 | 0 | Keep optional after recheck |
| Patient health outcomes | 1 | 0 | 0 | 0 | Keep optional after recheck |
| Spoken output | 0 | 0 | 0 | 46 | Keep optional |

## Corrections that matter

- Mortality/length-of-stay prediction is a clinical prediction task, not measured improvement in patient health.
- Clinicians scoring answers are assessors, not automatically part of operational approval.
- Report text or student checklists derived from images do not prove the LLM received raw images.
- Consensus stopping is different from clinical refusal or escalation; router training is different from LLM fine-tuning.
- In Fuster-Casanovas, documentation time was measured only for the intervention group; comparative time savings cannot be established.

## Files and next action

Open [the current workbook](../outputs/clinical_feature_test_20261028/feature_checklist.xlsx). It contains ranked feature decisions, paper-by-feature cells, definitions and page-level evidence. CSV versions sit alongside it. The [current definitions](dimensions.md) reflect the reduced main form. Earlier pilot files remain historical.

The eight optional moves now have a targeted repeat check. Independent second-reader verification and the wider unresolved cells remain outstanding before claiming validation. No additional review collection is needed for this step. The later database search and PRISMA process remain separate; these 46 examples are not final included studies.
