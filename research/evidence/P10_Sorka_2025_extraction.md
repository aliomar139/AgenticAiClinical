# P10: Sorka 2025, neurological reasoning agent benchmark

26 October 2026. Boundary/mechanism pilot against all 39 questions in [the feature list](../../archive/2026-10-27/research_simplification/research/shared_features.md). One-reader extraction from [pdig.0001106.pdf](../../papers/pilot_studies/P10_Sorka_2025.pdf), 15 pages. All page references are PDF viewer pages. Main methods/results and error analysis were read; Fig. 1 and Table 1 were visually checked. Supporting DOCX files S1-S3, raw questions, detailed prompts and executable implementation remain unchecked. The manuscript's supporting-file descriptions and in-text table references need reconciliation.

Sorka M, Gorenshtein A, Aran D, Shelly S. *A multi-agent approach to neurological clinical reasoning*. PLOS Digital Health 4(12), e0001106 (2025). [DOI: 10.1371/journal.pdig.0001106](https://doi.org/10.1371/journal.pdig.0001106). Published 4 December 2025. This is distinct from R01 Gorenshtein's selected review.

## Eligibility decision

**Keep as a separate exam-benchmark mechanism pilot, outside the current clinical-care core.** It implements agent tools, specialist roles, within-question information storage and feedback, making it useful for testing whether our coding fields capture those mechanisms. Its evaluations use board and licensing questions, so it does not meet the earlier preference for primary papers beyond exam-only evaluations. Full extraction here is a methodological boundary check, not a change to final eligibility.

Specialty restriction to neurology is not the reason for the boundary decision. A specialty-specific original clinical evaluation can be eligible. Here the decisive issue is exam-only evidence rather than use on patient records or a patient-care workflow.

## Study details

| Item | Reported evidence | Pages |
| --- | --- | --- |
| Main benchmark | 305 Israeli neurology board MCQs, June 2023-September 2024; translated from Hebrew to English. Visual questions excluded; each question has four options. | 3-4 |
| Task mix | 263 questions require diagnostic reasoning and 42 therapeutic reasoning. Thirteen neurological subspecialties. | 4, 6-7 |
| Additional test | 155 neurology questions selected from the 1,273-question MedQA collection, initially classified by LLM then checked by two authors. This is another exam dataset, not a clinical external-validation cohort. | 4, 7, 11 |
| Comparisons | Ten base models, textbook RAG variants, and an agent framework for selected high-performing models. Versions/settings are reported, but exact vendor/version identifiers should be checked against deployment metadata. | 5-6, 9 |
| Retrieval | Bradley and Daroff's Neurology in Clinical Practice, eighth edition (2022); ChromaDB, bge embeddings, 512-token chunks with 128 overlap; top 60 passages. | 6 |
| Agents | Complexity classifier, question interpreter, research retrieval, answer synthesis and validator; centralized JSON controller. | 4-5 |
| Tools and memory | Retrieval agent saves passages with SaveFile; synthesis agent accesses them incrementally with ReadFile to handle context limits. This is within-question persistence, not longitudinal patient memory. | 4-5 |
| Correction | Validator may send discrepancies back to interpreter for another analysis cycle. The ordering is largely predefined, with feedback-dependent control flow. | 5 |
| Evaluation | MCQ correctness, Wilson intervals, F1 and exploratory unadjusted comparisons. No matched-budget human-with-AI trial or live-care safety study. | 4, 9-11 |

## Findings that matter for the feature pilot

Table 1 reports LLaMA 3.3-70B at 69.5% base, 73.4% with RAG and 89.2% with agents on the board benchmark (p. 9). The agent comparison against base is reported as P<0.001 in the narrative (p. 10); the table prints zero, which is a reporting precision issue, not a literal zero probability. For o1, the 90.9%-94.6% difference has P=0.085, so the paper does not establish a uniform significant benefit across models. All comparisons are explicitly exploratory and unadjusted for multiplicity.

The independent MedQA subset produces different effects, including o1 agent performance below its base score (p. 11). Do not pool these scores or describe external exam testing as clinical transportability. The input questions are clinical vignettes, but there are no actual patient-record inputs or patient-care outcomes.

The error analysis is especially useful: missing retrieval can go undetected by the validator, and feedback can reinforce the original reasoning error (p. 12). A Present self-checking mark therefore does not mean that the safeguard works reliably. Reported failure patterns include ignoring evidence, narrative distraction, over-integrating unrelated findings and missing matches to retrieved text.

## All 39 feature decisions

Present/Absent/NR/NA follow [the primary coding rules](C03_Sandmann_2025_extraction.md). This row stays labeled as an exam benchmark. F09 follows the existing feature definition, which includes case histories: it records vignette case information, not authentic records. That definition required a documented correction to C03's earlier narrower coding; see [the batch screening note](../../archive/2026-10-27/research_simplification/research/background/additional_papers_screening.md).

| ID | Feature | Code | Evidence or reason | PDF pages |
| --- | --- | --- | --- | --- |
| F01 | Diagnosis and assessment | Present | Diagnostic reasoning in 263 exam questions, including localization and differential diagnosis; not real-patient diagnosis. | 7 |
| F02 | Treatment support | Present | Forty-two therapeutic-reasoning MCQs, with an illustrated treatment-selection example. Not actual prescribing. | 7, 10-11 |
| F03 | Documentation and summaries | NR | Agent-generated reasoning is not a clinical documentation/report-generation task. | 4-5, 10-11 |
| F04 | Patient education and counseling | Absent | Defined experimental task is professional exam-question answering. | 3-4 |
| F05 | Medical specialty | Present | Neurology with 13 subspecialties and complexity stratification. | 4, 6-9 |
| F06 | Target users | NR | Motivation concerns neurologists, but intended operational user roles and actual users are not established as an evaluated system field. | 2-5, 13-14 |
| F07 | Model and version | Present | Named base models, version strings, selected agent backbones and sampling settings. Some identifiers require source verification. | 5-6 |
| F08 | One agent or several | Present | Five specialist agents compared with base models and RAG conditions. | 4-6, 9 |
| F09 | Information from clinical notes or records | Present | MCQ case histories are input under the definition's case-history allowance. Explicitly synthetic/educational vignettes, not real EHR notes. | 3-5, 10 |
| F10 | More than one input type | Absent | Visual questions excluded; experiment uses text MCQs and textual textbook evidence. Native multimodal model capacity is not tested multimodal input. | 4, 6, 13-14 |
| F11 | Finding outside information | Present | Agent retrieves textbook passages through the RAG tool. | 4-6 |
| F12 | Sources behind answers | NR | Passages and their common textbook source are known, but answer-level source/page identifiers or evidence-link validation are not established in checked material. | 4-6, 10-11 |
| F13 | Breaking a task into steps | Present | Question decomposition, targeted queries, retrieval, synthesis and validation; workflow is largely predefined. | 4-5 |
| F14 | Choosing and using tools | Present | Retrieval plus SaveFile/ReadFile are explicitly used by the agents. No broad action-permission assessment. | 4-5 |
| F15 | Reviewing and correcting answers | Present | Validator checks answers and can trigger a revised analysis cycle. Error analysis documents limitations/reinforcement failures. | 5, 12 |
| F16 | Keeping information over time | Present | Retrieved passages persist in files across steps of a question. No cross-patient or cross-visit memory demonstrated. | 4-5 |
| F17 | Different agent roles | Present | Five explicit specialist cognitive roles. | 4-5 |
| F18 | Reaching agreement between agents | Present | Synthesis and validator gate combine/check results under centralized control. Not a peer-voting/debate protocol. | 5, 10-11 |
| F19 | Human approval and intervention | NR | Human benchmark preparation/validation does not establish a runtime human approval or takeover control. | 4-5 |
| F20 | Withholding uncertain answers or asking for help | NR | Validator revision is not uncertainty-calibrated abstention or human escalation. Retrieval-gap detection is specifically limited. | 5, 12 |
| F21 | Unsupported, wrong or missing information | Present | Systematic retrieval/reasoning error analysis, including ignored evidence and unsupported narratives. | 12 |
| F22 | Failures during tools or teamwork | Present | Retrieval gaps, misuse of retrieved information and validator error propagation are analyzed. | 12 |
| F23 | Recovering or undoing actions | NR | Reasoning revision is present, but restoration/rollback or fallback after failed tool/file execution is not established. | 5, 12 |
| F24 | Protecting patient information | NR | Exam material avoids live patient use; that does not establish an implemented privacy control. | 3-6 |
| F25 | Security threats and protections | NR | No filesystem permission, isolation, attack or security-control assessment established. | 4-6 |
| F26 | Explaining decisions | Present | Synthesis provides justified responses; worked example shows agent reasoning. No causal-faithfulness validation. | 5, 10-11 |
| F27 | Records of actions and decisions | Present | Retrieved passages are saved and available to later agents; worked traces/error analysis inspect intermediate evidence/reasoning. A complete timestamped execution audit trail is not established. | 4-5, 10-12 |
| F28 | Correctness or prediction performance | Present | MCQ accuracy, intervals, F1 and comparisons. Keep exam performance distinct from clinical efficacy. | 4, 7-11 |
| F29 | Completing a whole task | NR | Terminal MCQ correctness, not a distinct full-workflow execution/completion rate. | 4, 9-11 |
| F30 | Text quality and completeness | NR | Reasoning examples and correctness do not establish a separate readability/completeness/text-similarity assessment. | 5, 10-12 |
| F31 | Who assesses results and what is compared | Present | Expert-checked benchmark answers and base/RAG/agent comparisons; no original trial comparing clinician assistance on these questions. | 4, 9 |
| F32 | Whether confidence matches correctness | NR | Validation thresholds are mentioned without probability-calibration results. | 5 |
| F33 | Actual testing setting | Present | Offline board/licensing question benchmarks, not patient-record review or clinical deployment. | 3-4 |
| F34 | Testing in other sites or populations | Present | Additional MedQA source tests dataset transfer. No new hospital or patient cohort is validated. | 4, 11 |
| F35 | Differences in performance or access between groups | NR | Subspecialty/complexity strata are not demographic or access-equity assessment. | 7-10 |
| F36 | Time and computational cost | NR | Compute/context limits discussed, but numerical runtime, token or monetary costs not established from checked main material. | 4-6, 13 |
| F37 | Human workload and ease of use | NR | No clinical user workload/usability study. | 3-6, 13-14 |
| F38 | Patient outcomes or experience | Absent | No recruited patients or measured patient benefit/experience; exam correctness only. | 3-4, 13-14 |
| F39 | Monitoring changes after use begins | NA | No ongoing deployment or post-use monitoring setting in the experiment. | 3-6, 13-14 |

## Limits before inclusion or quantitative synthesis

Coding totals: **21 Present, 3 Absent, 14 NR and 1 NA**. This is a mechanism pilot in the exam-only tier, not a clinical-care inclusion decision.

Keep this as a mechanism test unless exam-only studies are explicitly admitted by the protocol. Check supplements for prompts, exact task budgets, repetition and model identifiers; stage count does not prove fully adaptive planning. Models differ in tools/context/token budgets, so the comparison does not isolate teamwork benefit under matched resources. The same questions are evaluated repeatedly across methods; the reported Fisher comparisons and F1 definitions need appraisal with raw outputs, without silently substituting another test. Unadjusted exploratory P values and small subspecialty groups should not support broad clinical-superiority claims. No actual patient-care or human-approval safeguard can be inferred from the validator agent.
