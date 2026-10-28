# Results of applying the proposed checklist

**Earlier framework version:** this report applies the previous 59-question proposal. The user subsequently requested refinement against the professor's supplied workbook and papers. [The current definitions](../dimensions.md) have not yet been tested; the marks and counts below must not be transferred to the revised categories.

**The checklist works as a comparison form. The strongest shared questions describe the clinical task, model, data and evaluation. Routine clinic-use questions need different examples before we can judge their consistency.**

28 October 2026. Applied the [current checklist](../dimensions.md) to the seven established pilot originals. All 59 main questions were considered for each paper. The twelve information fields were carried forward with their earlier source locations. The 36 retained detail items were not systematically retested.

## What the test tells us

1. **Keep the general description questions.** Nineteen were answerable in all five direct clinical-task examples. They describe studies; they do not imply every system has the same capability.
2. **Keep the agent section conditional.** Tools, planning, memory, feedback and team coordination distinguish the designs. A single tool-using agent does not need team coordination.
3. **Keep clinical-use questions, but do not call them shared yet.** This sample has no routine ambient-scribe or longitudinal-care deployment evaluation. It cannot establish whether consent, recording, adoption, workload and experience fields recur in those categories.
4. **Treat outcome gaps honestly.** None of the five direct clinical-task examples evaluates patient health outcomes, clinician workload or user experience. That is a gap in these examples, not evidence that those questions are useless.

## Which papers were tested?

| Paper | Place in this test | What was actually evaluated |
| --- | --- | --- |
| [Sandmann](../../papers/pilot_studies/C03_Sandmann_2025.pdf) | Clinical task; Standalone LLM benchmark | Textbook diagnosis/treatment cases; no live-care trial |
| [Ong](../../papers/pilot_studies/C04_Ong_2025.pdf) | Clinical task; Fixed clinical LLM pipeline | Pharmacists reviewing fictional medication cases; selected co-pilot is native Claude |
| [DeepRare](../../papers/pilot_studies/P08_Zhao_2026_DeepRare.pdf) | Clinical task; Multi-agent system | Retrospective rare-disease datasets and described interface; not a prospective care trial |
| [Ferber](../../papers/pilot_studies/P12_Ferber_2025.pdf) | Clinical task; Single tool-using agent | Twenty fictional oncology cases with real imaging inputs |
| [Ke](../../papers/pilot_studies/P11_Ke_2024.pdf) | Clinical task; Multi-agent system | Published misdiagnosis cases and one additional scenario; repeated simulations |
| [Low](../../papers/pilot_studies/P09_Low_2025.pdf) | Indirect clinical evidence support; Bounded study-generation workflow | Clinical evidence questions and database analysis; not an individual-patient-care trial |
| [Sorka](../../papers/pilot_studies/P10_Sorka_2025.pdf) | Exam-only boundary example; Multi-agent system | Neurology board questions and MedQA; separate from clinical-care examples |

The **five clinical-task examples** are Sandmann, Ong, DeepRare, Ferber and Ke. Low is indirect evidence support and Sorka is exam-only; both are displayed separately rather than added to the clinical consistency denominator. The new consensus/non_reviews batch was not processed in this test.

## General questions: how each one fared

“Found” means described or evaluated in the checked material. A low count means less established reporting, not proven feature absence. Described safeguards, human ratings and measured outcomes remain different evidence kinds in the detailed records.

| Question | Found in the five clinical-task examples | Recommendation |
| --- | --- | --- |
| Clinical task | 5 of 5 | Keep as a general comparison question. |
| Clinical specialty | 5 of 5 | Keep as a general comparison question. |
| Care setting | 2 of 5 | Keep as a general comparison question. |
| Intended users | 4 of 5 | Keep as a general comparison question. |
| Patient population | 5 of 5 | Keep as a general comparison question. |
| Stages of care covered | 5 of 5 | Keep as a general comparison question. |
| Types of input data | 5 of 5 | Keep as a general comparison question. |
| Source of the data or cases | 5 of 5 | Keep as a general comparison question. |
| Type of output | 5 of 5 | Keep as a general comparison question. |
| Model or product name and version | 5 of 5 | Keep as a general comparison question. |
| Model training or fine-tuning | 0 of 5 | Keep as conditional model detail. |
| Prompt instructions and examples | 5 of 5 | Keep as a general comparison question. |
| Retrieval of external information | 3 of 5 | Keep as a general comparison question. |
| System structure | 5 of 5 | Keep as a general comparison question. |
| Fit with clinical work | 1 of 5 | Keep; separate proposed UI, simulated assistance and real workflow use. |
| Implementation barriers | 5 of 5 | Keep as a general comparison question. |
| Study design | 5 of 5 | Keep as a general comparison question. |
| Number of cases or participants | 5 of 5 | Keep as a general comparison question. |
| How the system was evaluated | 5 of 5 | Keep as a general comparison question. |
| What was measured | 5 of 5 | Keep as a general comparison question. |
| What the system was compared with | 5 of 5 | Keep as a general comparison question. |
| How the correct answer was established | 5 of 5 | Keep as a general comparison question. |
| Where the system was tested | 5 of 5 | Keep as a general comparison question. |
| Testing on independent data | 1 of 5 | Keep; an external exam set differs from an independent clinical cohort. |
| Correctness of the answer | 5 of 5 | Keep as a general comparison question. |
| Clinical suitability of the answer | 3 of 5 | Keep as a general comparison question. |
| Completeness of the answer | 2 of 5 | Keep distinct from correctness; one finding uses an earlier verified supplement. |
| How decisions are explained | 3 of 5 | Keep as a general comparison question. |
| Clinician time and workload | 0 of 5 | Keep for actual-use studies; not measured here. |
| User experience | 0 of 5 | Keep for user studies; expert output scoring is different. |
| Patient health outcomes | 0 of 5 | Keep as a clinical-effect question; not evaluated here. |
| Human review and control | 1 of 5 | Keep; distinguish described input edits from approval gates. |
| Links to supporting evidence | 2 of 5 | Keep as a general comparison question. |
| Safety checks and reported errors | 4 of 5 | Keep as a general comparison question. |
| Privacy | 2 of 5 | Keep; distinguish research-data precautions from deployment privacy. |
| Bias, fairness and access | 1 of 5 | Keep as a reporting question; do not treat cognitive bias or case demographics as fairness tests. |

Sandmann completeness is supported by the earlier verified Supplementary Table S9, which was not reread locally. Clinical suitability can share a composite rubric with correctness; those are not independent outcome findings. A real cohort is not required for the population question: clearly label synthetic case subjects or exam vignettes.

## Agent questions: how each one fared

This section uses the three direct clinical agent examples: **DeepRare, Ferber and Ke**. Ong has predefined task decomposition and Low a bounded analysis workflow; these are recorded without assuming autonomous planning or a multi-agent team.

| Question | Clinical examples with support | Recommendation |
| --- | --- | --- |
| Allowed actions and independence | DeepRare, Ferber, Ke | Keep for the applicable agent design; preserve the described subtype. |
| Agent roles and assigned tasks | DeepRare, Ke | Keep for teams; not applicable to Ferber’s single-agent design. |
| How agents work together | DeepRare, Ke | Keep for teams; tools alone do not establish a team. |
| Planning and steps followed | DeepRare, Ferber, Ke | Keep for the applicable agent design; preserve the described subtype. |
| What the agent remembers | DeepRare, Ferber | Keep for the applicable agent design; preserve the described subtype. |
| Tool use | DeepRare, Ferber | Keep for the applicable agent design; preserve the described subtype. |
| Code execution | Ferber | Keep for the applicable agent design; preserve the described subtype. |
| Use of feedback and corrections | DeepRare, Ferber, Ke | Keep for the applicable agent design; preserve the described subtype. |
| Task completion | Not established in the checked clinical agent papers | Keep as an optional execution outcome; answer accuracy is not completion. |
| Correct use of tools | Ferber | Keep as a tool-specific evaluation question. |
| When the agent stops or asks for help | Not established in the checked clinical agent papers | Keep as an agent safety question; not established in the three clinical agent papers. |
| Record of actions taken | Ferber | Keep as a reporting question; final answers/memory are not full action logs. |

DeepRare/Ferber memory is within-case information use; it does not establish memory across real follow-up visits. Ke’s dialogue is not coded as an explicit persistent-memory mechanism. Ferber has evaluated tool calls but no separately verified whole-workflow completion rate. Low’s prompted unknown-answer response belongs to its plain-model comparator, not automatically to ChatRWD.

## Clinical-use questions: how each one fared

| Question | Result in the five clinical-task examples | Recommendation |
| --- | --- | --- |
| Encounter type | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Recording the consultation | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Reading or acting on patient records | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Connection to the clinical record system | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Duration of use | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Actual use by intended users | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Readability | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Communication quality | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Clinician wellbeing or burnout | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Patient experience | No evaluated routine-care example in this sample | Keep conditional; test on a matching clinical-use study. |
| Patient consent | Research consent described in DeepRare; deployment/recording consent not established | Keep conditional; test on a matching clinical-use study. |

Low adds record-database querying, but this is not a demonstrated connection to a production patient chart. Scenario visits and fictional patient journeys do not establish observed longitudinal care. No low-frequency clinical-use field is deleted on the basis of this sample.

## Full paper-by-question checklist

Plain words preserve the differences between reporting, evaluation and applicability. “Not reported” means not established in the checked material. “Not evaluated” means the study does not test that outcome; it is not an unfavorable result. Source pages and qualifications for every cell are retained in [the detailed pilot data](proposed_checklist_pilot.json).

### General

| Question | Sandmann | Ong | DeepRare | Ferber | Ke | Low (indirect) | Sorka (exam) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Clinical task | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Clinical specialty | Reported | Reported | Reported | Reported | Reported | Not reported | Reported |
| Care setting | Not applicable | Reported | Reported | Not applicable | Not reported | Not reported | Not applicable |
| Intended users | Not reported | Reported | Reported | Reported | Reported | Reported | Not reported |
| Patient population | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Stages of care covered | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Types of input data | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Source of the data or cases | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Type of output | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Model or product name and version | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Model training or fine-tuning | Not reported | Not reported | Not reported | Not reported | Not reported | Not reported | Not reported |
| Prompt instructions and examples | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Retrieval of external information | Not reported | Reported | Reported | Reported | Not reported | Reported | Reported |
| System structure | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Fit with clinical work | Not reported | Reported | Not reported | Not reported | Not reported | Not reported | Not reported |
| Implementation barriers | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Study design | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Number of cases or participants | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| How the system was evaluated | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated |
| What was measured | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated |
| What the system was compared with | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| How the correct answer was established | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Where the system was tested | Reported | Reported | Reported | Reported | Reported | Reported | Reported |
| Testing on independent data | Not reported | Not reported | Evaluated | Not reported | Not reported | Not reported | Evaluated |
| Correctness of the answer | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated | Evaluated |
| Clinical suitability of the answer | Evaluated | Evaluated | Not reported | Evaluated | Not reported | Evaluated | Not reported |
| Completeness of the answer | Evaluated | Not reported | Not reported | Evaluated | Not reported | Evaluated | Not reported |
| How decisions are explained | Not reported | Not reported | Reported | Reported | Reported | Not reported | Reported |
| Clinician time and workload | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated |
| User experience | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated |
| Patient health outcomes | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated | Not evaluated |
| Human review and control | Not reported | Not reported | Reported | Not reported | Not reported | Reported | Not reported |
| Links to supporting evidence | Not reported | Not reported | Evaluated | Evaluated | Not reported | Evaluated | Not reported |
| Safety checks and reported errors | Not reported | Evaluated | Evaluated | Evaluated | Reported | Evaluated | Evaluated |
| Privacy | Not reported | Not reported | Reported | Reported | Not reported | Not reported | Not reported |
| Bias, fairness and access | Not reported | Not reported | Not reported | Evaluated | Not evaluated | Not reported | Not evaluated |

### Agent-specific

| Question | Sandmann | Ong | DeepRare | Ferber | Ke | Low (indirect) | Sorka (exam) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Allowed actions and independence | Not applicable | Not applicable | Reported | Reported | Reported | Reported | Reported |
| Agent roles and assigned tasks | Not applicable | Not applicable | Reported | Not applicable | Reported | Not applicable | Reported |
| How agents work together | Not applicable | Not applicable | Reported | Not applicable | Reported | Not applicable | Reported |
| Planning and steps followed | Not applicable | Reported | Reported | Reported | Reported | Reported | Reported |
| What the agent remembers | Not applicable | Not applicable | Reported | Reported | Not reported | Not reported | Reported |
| Tool use | Not applicable | Not applicable | Reported | Reported | Not reported | Reported | Reported |
| Code execution | Not applicable | Not applicable | Not reported | Reported | Not reported | Reported | Not reported |
| Use of feedback and corrections | Not applicable | Not applicable | Reported | Reported | Reported | Not reported | Reported |
| Task completion | Not applicable | Not applicable | Not reported | Not reported | Not reported | Not reported | Not reported |
| Correct use of tools | Not applicable | Not applicable | Not reported | Evaluated | Not reported | Not reported | Not reported |
| When the agent stops or asks for help | Not applicable | Not applicable | Not reported | Not reported | Not reported | Reported | Not reported |
| Record of actions taken | Not applicable | Not applicable | Not reported | Reported | Not reported | Reported | Not reported |

### Clinical-use-specific

| Question | Sandmann | Ong | DeepRare | Ferber | Ke | Low (indirect) | Sorka (exam) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Encounter type | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Recording the consultation | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Reading or acting on patient records | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Reported | Not applicable |
| Connection to the clinical record system | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Duration of use | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Actual use by intended users | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Readability | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Communication quality | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Clinician wellbeing or burnout | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Patient experience | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |
| Patient consent | Not applicable | Not applicable | Not reported | Not applicable | Not applicable | Not applicable | Not applicable |

## What should change in the form?

Keep the proposed three-part structure. Make model fine-tuning a conditional model-detail question. Treat workflow integration, patient health, workload and experience as reporting/effect questions, with “Not evaluated” allowed. Keep correctness, clinical suitability and completeness separate. Do not turn physician output assessment into an operational human-approval mechanism.

This pilot does **not** justify removing clinic-use fields or claiming that all 59 questions are shared features. It supports a shared descriptive section and conditional capability/evaluation sections. Finding 19 questions answerable in all five examples is a small convenience-sample result, not validation across the literature.

## Verification and limits

One-reader recoding reused the earlier seven extractions and checked targeted local PDF passages. There are 413 row decisions; 240 carry a directly checked PDF page cue. Those totals are bookkeeping, not quality scores. Default not-reported/applicability judgments have relevant checked method/result pages, not a claim of exhaustive absence searching.

Ong required an in-memory duplicate-font-key workaround for text extraction; its PDF was not modified. Scanned reporting-summary pages, supplements, code and all raw outputs were not newly audited. Existing denominator, model-label and input-equivalence issues remain. No system was run and no formal risk-of-bias assessment was completed.

**Next:** test the clinical-use section on original studies of actual clinical documentation, consultations or follow-up from the downloaded batch, rather than adding more diagnostic simulations.
