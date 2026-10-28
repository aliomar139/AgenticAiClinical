# Primary-study leads

**Earlier 59-question test, 28 October 2026:** [the pilot report](evidence/framework_pilot_test.md) applies the proposed 59 main checklist questions to the seven originals in papers/pilot_studies. Five clinical-task examples are compared together; Low remains indirect clinical evidence support and Sorka an exam-only boundary example. The three background publications and the new consensus/non_reviews batch are outside this test. All cell values, PDF pages and qualifications are in [the pilot data](evidence/proposed_checklist_pilot.json).

[The current framework](dimensions.md) is now professor-aligned and has not been tested under its revised definitions. The following findings concern the earlier proposal. The shared descriptive questions work across the clinical-task examples, while agent and clinic-use questions require conditional applicability. The examples do not establish routine-care patient benefit, workload savings or patient experience. The next phase is screening and applying the revised form to the supplied non_reviews_md texts, including matching documentation, consultation and follow-up studies.

**Historical leads below:** earlier field counts, online tests and selection judgments belong to prior framework versions; they do not describe the current checklist test. Preserve clinical scope, and distinguish simulated/retrospective tasks from use in actual care.

Sixteen study-family records are available: P01-P12 concern agentic research or mechanism boundaries; C01-C04 are clinical LLM comparisons. P08-P12, C03 and C04 have earlier detailed pilot extractions; P01, P04 and P06 now have targeted expanded-framework tests. The other six remain leads. P10 is an exam-only mechanism pilot outside the clinical-care core. These are not final included-study or PRISMA counts. Ordinary clinical LLM studies can contribute shared comparisons.

The [review-feature checklist](../archive/2026-10-27/repository_cleanup/legacy_review_checklist/shared_feature_checklist.xlsx) has completed its [targeted verification](evidence/reviews/checklist_verification.md). Seven primary records now have 39-field extractions (273 decisions), with evidence tier retained. The [five-file screening and original-study follow-up](../archive/2026-10-27/research_simplification/research/background/additional_papers_screening.md) adds P09 Low, P10 Sorka, P11 Ke and P12 Ferber; three background publications remain outside the primary count. P08 remains the first explicit agent-system clinical pilot. Do not copy review-coverage marks as implementation evidence or count background discussions as implemented systems.

The original seven pilot PDFs are in papers/pilot_studies, plus the background sources recorded in the screening note. C03's selected supplementary tables were checked; external supplements for the other pilots remain unchecked. The three new targeted tests used online full text; local PDF downloads failed. Mapping a field does not mean it is fully reported or supports a positive conclusion. See [the dimension definitions](dimensions.md).

## Agentic research leads

| ID | Study | Dimensions it can help fill | Evaluation setting and eligibility check |
| --- | --- | --- | --- |
| P11 | Ke et al. (2024), [Mitigating Cognitive Biases in Clinical Decision-Making Through Multi-Agent Conversations Using Large Language Models: Simulation Study](https://doi.org/10.2196/59439). JMIR. [39-feature extraction](evidence/P11_Ke_2024_extraction.md) | Assigned roles, critique, diagnostic revision, final-answer synthesis and conversation review. 18 fields Present. | Sixteen selected misdiagnosis scenarios, five repeats per configuration. Clinical-case simulation, not live care. Initial responder is prompted toward quick assumptions; no matched-budget single-model baseline. Cognitive bias is distinct from demographic fairness. |
| P12 | Ferber et al. (2025), [Development and validation of an autonomous artificial intelligence agent for clinical decision-making in oncology](https://doi.org/10.1038/s43018-025-00991-6). Nature Cancer. [39-feature extraction](evidence/P12_Ferber_2025_extraction.md) | Multimodal tools, retrieval, within-run state, output completeness, citation checks, tool failures and demographic sensitivity. 26 fields Present. | Twenty fictional oncology cases with real image inputs. Central tool-using agent, not a multi-agent team. Forced retrieval, possible manual tool prompting and restarting refusal runs qualify autonomy/results. No prospective patient-care trial. |
| P09 | Low et al. (2025), [Answering real-world clinical questions using large language model, retrieval-augmented generation, and agentic systems](https://doi.org/10.1177/20552076251348850). DIGITAL HEALTH. [39-feature extraction](evidence/P09_Low_2025_extraction.md) | Clinical evidence generation, cohort/statistical tool execution, editable PICO before execution, intermediate-code review and comparison with RAG/plain LLMs. 20 fields Present. | Fifty selected questions; offline expert assessment with licensed US RWD. Bounded tool workflow, not an established multi-agent team. Actionability is judged, not observed care change. Developer-funded study; unblinded raters and unequal interactivity limit attribution. |
| P10 | Sorka et al. (2025), [A multi-agent approach to neurological clinical reasoning](https://doi.org/10.1371/journal.pdig.0001106). PLOS Digital Health. [39-feature extraction](evidence/P10_Sorka_2025_extraction.md) | Five roles, retrieval/file tools, within-question persistence, validator feedback and error propagation. 21 fields Present. | **Exam-only boundary tier**: 305 board MCQs and 155 MedQA questions, not patient care. Full extraction tests our mechanism fields; it does not admit exam-only studies to the clinical-care core. |
| P08 | Zhao et al. (2026), [An agentic system for rare disease diagnosis with traceable reasoning](https://doi.org/10.1038/s41586-025-10097-9). Nature. [39-feature extraction](evidence/P08_Zhao_2026_DeepRare_extraction.md) | First explicit agent pilot: host/specialist coordination, tools, case memory, reflection, evidence links, source checking and external cohorts. 27 fields Present, including described/unvalidated UI functions. | Retrospective rare-disease evaluation, not a prospective patient-care trial. Reported 6,401-case total conflicts with 6,563 summed table entries. Source-validation score is not diagnostic accuracy or causal reasoning faithfulness. Supplements/source data/code remain unchecked. |
| P01 | Shi et al. (2024), [EHRAgent: Code Empowers Large Language Models for Few-shot Complex Tabular Reasoning on Electronic Health Records](https://aclanthology.org/2024.emnlp-main.1245/). EMNLP. DOI: 10.18653/v1/2024.emnlp-main.1245 | D01 EHR information retrieval; D03 agent design; D04 clinical records; D05 planning, tools, code execution and feedback; D07 task success; D08 validation; D09 EHR interaction. | Experiments on three EHR datasets. Relevant to clinical information work, but dataset reasoning is not live EHR deployment. Confirm direct care relevance and how execution permissions and errors were handled. Source checked: main PDF methods, algorithm, results and errors online; see the expanded test. |
| P02 | Li et al. (2024), [MMedAgent: Learning to Use Medical Tools with Multi-modal Agent](https://aclanthology.org/2024.findings-emnlp.510/). Findings of EMNLP. DOI: 10.18653/v1/2024.findings-emnlp.510 | D01 clinical imaging/text tasks; D03 multimodal agent; D04 input modalities; D05 tool selection; D07 comparison with other models; D08 offline evaluation. | Instruction-tuned tool-using system with experiments across medical tasks. Confirm each task's clinical care relevance and keep benchmark results separate from patient outcomes. Source checked: publisher abstract and publication record. |
| P03 | Jiang et al. (2025), [MedAgentBench: A Virtual EHR Environment to Benchmark Medical LLM Agents](https://doi.org/10.1056/AIdbp2500144). NEJM AI. DOI: 10.1056/AIdbp2500144 | D01 patient-specific clinical tasks; D03 agent interface; D04 patient-record data; D05 API actions; D07 task success; D08 simulation tier; D09 FHIR integration; D10 invalid-action handling. | Virtual EHR benchmark with 300 clinician-written tasks and profiles derived from 100 patients. FHIR compatibility and realistic clinical data do not make it a prospective care deployment. Include only in a separately defined benchmark tier if that tier is eligible. Source checked: indexed publisher abstract and sections on environment and metrics; direct opening returned 403. |
| P04 | Goodell et al. (2025), [Large language model agents can use tools to perform clinical calculations](https://www.nature.com/articles/s41746-025-01475-8). npj Digital Medicine. DOI: 10.1038/s41746-025-01475-8 | D01 clinical calculations; D03 plain/RAG/code/tool comparison; D05 tool execution and correction; D06 clinician involvement; D07 correctness/errors; D08 vignette tier; D10 failure consequences. | Controlled vignette experiments, including a focused set of 1,000 templated vignettes and purpose-built calculation tools. Strong fit for architecture/task comparisons, not a patient-outcome trial. Source checked: main methods/results, including tool architecture, retries and resource cost; expanded test completed. |
| P05 | Tang et al. (2024), [MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning](https://aclanthology.org/2024.findings-acl.33/). Findings of ACL. DOI: 10.18653/v1/2024.findings-acl.33 | D03 multi-agent design; D05 expert roles, discussion, and consensus; D07 medical question-answering performance; D08 benchmark tier. | Evaluates nine medical question-answering datasets, including medical-exam tasks. Useful as a mechanism example, but clinical care relevance is weaker than the record/tool studies. Keep as a boundary candidate if an exam-only evaluation is excluded. Source checked: publisher abstract and publication record. |


## Ordinary clinical LLM comparison

| ID | Study | Dimensions it can help fill | Evaluation setting and eligibility check |
| --- | --- | --- | --- |
| C03 | Sandmann et al. (2025), [Benchmark evaluation of DeepSeek large language models in clinical decision-making](https://doi.org/10.1038/s41591-025-03727-2). Nature Medicine. [39-feature extraction](evidence/C03_Sandmann_2025_extraction.md) | Diagnosis/treatment, model versions, physician scoring and textbook-vignette evaluation. Eleven fields Present after the documented F09 case-history correction; qualitative and measured evidence remain distinct. | First pilot completed from the supplied PDF plus online supplementary tables. Ordinary LLM benchmark, not an agent system or patient-care trial. Extended Data Fig. 2 model labels conflict with Table S1; case-level data and statistical code still need checking. |
| C04 | Ong et al. (2025), [Large language model as clinical decision support system augments medication safety in 16 clinical specialties](https://doi.org/10.1016/j.xcrm.2025.102323). Cell Reports Medicine. [39-feature extraction](evidence/C04_Ong_2025_extraction.md) | Medication safety, pharmacist participants, documentation, retrieval, fixed task decomposition and potential-harm assessment. Twelve fields Present. | Six pharmacists; 40 fictional vignettes/91 error scenarios; crossover assistance experiment, not demonstrated live patient care or an autonomous agent. Best co-pilot uses native Claude, not RAG. Overall mode comparison P=0.38; F1/count discrepancies and supplements remain unresolved. |
| C01 | Goh et al. (2024), [Large Language Model Influence on Diagnostic Reasoning: A Randomized Clinical Trial](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2825395/). JAMA Network Open. DOI: 10.1001/jamanetworkopen.2024.40969 | D01 diagnostic reasoning; D02 physician users; D03 conventional LLM assistance; D06 clinician role; D07 reasoning score and time; D08 randomized design on vignettes; D13 task time. | Fifty physicians were randomized to LLM access or conventional resources while solving clinical vignettes. This is a human-participant randomized study, but not a live patient-care trial or an autonomous-agent study. Keep as a clinical LLM comparison, outside an agentic-only primary synthesis. Source checked: Abstract, Methods, and Results. |


## Additional leads checked on 26 October 2026

| ID | Study and source | Extractable fields | Limits |
| --- | --- | --- | --- |
| P06 | Liévin et al., [AMIE disease management](https://www.nature.com/articles/s41586-026-10764-5), Nature 2026 | Two-agent design, persistent state across visits, guideline-grounded management: D01–D05, D07–D08; traceability questions in D11 | Targeted expanded-framework test completed from publisher full text. The evaluation uses multivisit simulated clinical encounters; it is not evidence of real patient follow-up or autonomous treatment. |
| P07 | Nori et al., [Sequential Diagnosis with Language Models, preprint v2](https://arxiv.org/abs/2506.22405v2), 2025; [Science version](https://doi.org/10.1126/science.aeh7930), 2026 | Sequential questions/tests, diagnostic orchestration, accuracy/resource trade-offs: D01, D03, D05, D07–D08, D13 | The inspected v2 is a simulated benchmark. The authors' [SDBench project](https://microsoft.github.io/sdbench/) identifies the Science publication, but its full publisher page returned 403. Reconcile journal changes before extraction; count the versions as one study family, not two studies. Test costs are not model cost or demonstrated health-system savings. |
| C02 | Chowdhury et al., [Comparing ambient scribes](https://academic.oup.com/jamia/article/33/5/990/8494986), JAMIA 2026 | Real outpatient documentation, clinician workflow/burnout, EHR-derived time measures: D01–D02, D07–D09, D13 | It compares documentation products, not autonomous clinical agents. Provider/workflow outcomes are not patient clinical outcomes. Eligibility depends on the clinical LLM comparison policy. |

## Example of filling fields without guessing

The following is the earlier abstract-based illustration. The current P01 evidence is the targeted full-text test linked above; use that for new framework work:

| Dimension | Entry supported so far |
| --- | --- |
| D01 | Retrieving and reasoning over information in multiple EHR tables. |
| D02 | Intended clinician users; deployment setting and patient characteristics not yet extracted. |
| D03 | LLM agent that generates and executes code using external tools. |
| D04 | Three EHR datasets; detailed data provenance and dataset characteristics not yet extracted. |
| D05 | Task decomposition, tool use, and execution-feedback correction. Persistent-memory implementation not yet checked. |
| D06 | Operational human approval and override mechanisms not yet checked. |
| D07 | Task success compared with baselines; exact results and uncertainty still need study-level extraction. |
| D08 | EHR-dataset evaluation. No claim of live-care deployment from this evidence. |
| D09 | Programmatic EHR-table interaction; production EHR write access not yet checked. |
| D10 | Error-message feedback used to improve code; clinical harm testing and rollback not yet checked. |
| D11 | Explanation, privacy, security, audit, and accountability measures not yet checked. |
| D12 | Subgroup and language fairness evaluation not yet checked. |
| D13 | Runtime, financial cost, compute use, and clinician workload effects not yet checked. |

These unchecked fields are not negative findings. Complete them from full methods, results, and supplements before comparison. Add exact page or section references as extraction proceeds.


## Search notes

This was targeted web discovery and checking of publisher records, not a native search of PubMed, Scopus, IEEE, ACM, or Web of Science. Useful successful queries included:

```text
EHRAgent primary paper clinical EHR code generation 2024 ACL
MedAgentBench ICLR 2025 clinical agents benchmark
MMedAgent learning medical tools multimodal agent EMNLP 2024
Goodell clinical calculations LLM agent OpenMedCalc paper
site:aclanthology.org MedAgents 2024 medical reasoning multi agents Tang
"Large language model influence on diagnostic reasoning" randomized clinical trial 2024
```

The MedAgentBench query mentioned ICLR, but the verified publication is NEJM AI; use the publication record, not the query wording, for citation. Other exploratory queries examined oncology agents and AgentMD; those papers were not added to this small pilot list. Searches were made on 2026-10-25. These queries supplied the initial six leads; three later leads are recorded above. Neither group is a database yield or an exhaustive set.

For the formal search, combine broad agent terms with clinical-care terms, then add dimension-specific searches for mechanisms, oversight, integration, safety, fairness, and resource use. Include negative and null findings. Do not require all dimensions in an abstract, or discard an otherwise eligible clinical agent because a dimension is unreported. Predefine whether benchmark-only, retrospective, shadow-mode, and live clinical studies are eligible, and synthesize those settings separately. PRISMA applies when that primary-study protocol is executed.


The three additional leads were checked through targeted publisher/project-source web discovery on 26 October 2026. The AMIE and ambient-scribe publisher records supplied evaluation details. The sequential-diagnosis journal page returned 403; the inspected preprint and author project must be reconciled with the journal version. Do not count publication versions twice. Fairness primary research still needs retrieval from R31 and updated searches.
