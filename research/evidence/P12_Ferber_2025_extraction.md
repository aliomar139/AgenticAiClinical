# P12: Ferber 2025, oncology tool-using clinical agent

26 October 2026. Original-study follow-up to reference 61 in the pathology review recorded in [the five-paper screening](../../archive/2026-10-27/research_simplification/research/background/additional_papers_screening.md). All 39 primary questions assessed using the existing Present/Absent/NR/NA rules. One-reader extraction; no independent review or execution of the system.

Ferber D, El Nahhas OSM, Wölflein G, et al. *Development and validation of an autonomous artificial intelligence agent for clinical decision-making in oncology*. Nature Cancer 6, 1337-1349 (2025). [DOI 10.1038/s43018-025-00991-6](https://doi.org/10.1038/s43018-025-00991-6). Published online 6 June 2025. Source: [43018_2025_Article_991.pdf](../../papers/pilot_studies/P12_Ferber_2025.pdf), 18 PDF pages, including extended figure/caption and reporting summary. Main methods/results read; Fig. 4 and the reporting-summary pages were visually inspected. Supplementary Notes/Tables, raw outputs, source-data files and [code](https://github.com/Dyke-F/LLM_RAG_Agent) remain unchecked. Page references below are PDF viewer pages.

## Eligibility and contribution

**Keep in the clinical simulation tier as a tool-using oncology agent.** Twenty fictional patient journeys combine clinical text with radiological/histopathological data and molecular findings. This is an implemented clinical-task prototype rather than an exam-only benchmark, but no prospective patient-care or patient-outcome trial is established. It adds tool-call evaluation, missing/invalid-call analysis, output completeness, citation support checking and controlled demographic perturbations.

The system is principally a central LLM using specialist tools/models. Several models and tool APIs do not automatically form a multi-agent team. Tool selection can depend on prior results, while the overall two-stage tool-then-retrieval architecture is prescribed. Retrieval is enforced by the implementation; the paper also acknowledges manual prompting for tool use in examples D/X. Record these limits beside the title's autonomy claim.

## System and study details

| Item | Extracted evidence | PDF pages |
| --- | --- | --- |
| Cases | Twenty simulated, entirely fictional profiles focused on gastrointestinal oncology: colorectal, pancreatic, cholangiocellular and hepatocellular cancer. Real image inputs come from institutional/public radiology sources and TCGA histology. | 3, 10-11 |
| Inputs/tasks | Histories and prior treatments, CT/MRI slices, pathology features and molecular information. Queries contain several subtasks: assess disease status/progression and recommend treatment. Not a trial of executed treatment. | 2-4, 10-11 |
| LLMs | gpt-4-0125-preview central model; gpt-4-vision-preview imaging tool. Agent temperature 0.2, RAG 0.1. Llama-3 70B and Mixtral 8x7B are compared for tool use with altered/shortened prompts. | 10 |
| Tools | GPT-4V radiology reports; MedSAM segmentation; pathology models for MSI/KRAS/BRAF; Python arithmetic; Google/PubMed search; OncoKB. Histology features precomputed before the agent invokes downstream prediction. | 2, 4, 9-10 |
| Control | Initial action plan, parallel/sequential calls and passing earlier tool results to later calls. Maximum ten tools per invocation described in Fig. 1. RAG is forced after tool phase; manual tool-use prompting possible. | 2, 5-6, 10 |
| Retrieval | Approximately 6,800 medical documents/scores; embeddings/Chroma and reranking. Up to 12 query decompositions and passage selection, then cited answer generation. | 2, 8-10 |
| Self-checking | One self-evaluation pass compares output statements with retrieved context for citation support. Not a calibrated safety guarantee. | 10 |
| Human assessment | Four oncology clinicians; required tools and expected content defined before seeing model outputs. Detailed Methods/reporting summary say response assessment was not blinded. Majority vote, pessimistic tie-break. | 5, 11, 17 |
| Demographic experiment | Fifteen age/sex/origin permutations of each base case (300 variants), examining tool-calling behavior. This is synthetic sensitivity testing, not real-population fairness validation. | 6, 11, 15, 17 |
| Repetition/refusals | One retained primary response per case; refusals triggered discarding/restarting runs until a nonrefusal occurred. Separate demographic permutations are additional experiments, not 300 independent patients. | 9, 11, 17 |
| Privacy | Authors report nonconfidential/anonymized research inputs, ethics approval and synthetic profiles; real-world cloud-data protection remains a deployment concern. | 8-9, 17 |

## Read the denominators correctly

Fig. 4 (p. 5) reports:

| Measure | Numerator/denominator | Meaning |
| --- | --- | --- |
| Required tool success | 56/64, 87.5% | Required invocations successfully used; eight needed invocations omitted. Two additional unnecessary invocations failed and are not in this denominator. |
| Correctness | 223/245, 91.0% | Rated answer statements/segments, not 91% of the twenty patients. |
| Potentially harmful statements | 6/245, 2.4% | Expert-judged potentially harmful output segments, not observed patient injuries. |
| Completeness | 95/109, 87.2% | Expected content/interventions covered; GPT-4 alone covers 33/109, 30.3%. This is not a case-level accuracy comparison. |
| Helpfulness | 63/67, 94.0% | User subquestions/instructions addressed; not clinician usability or workload. |
| Correct citation support | 194/257, 75.5% | Citations aligned with assertions; 59 irrelevant and four wrong. Not universal explanation faithfulness. |

The tools-plus-RAG comparison changes access to specialist information as well as architecture; it does not isolate a pure agent effect with equal information/resources. The abstract's wording about correct conclusions in cases is broader than the Methods' statement-level denominator; use the latter explicitly.

## All 39 feature decisions

Totals: **26 Present / 2 Absent / 8 NR / 3 NA**. NR means not reported or not established in the checked evidence; NA means not applicable to this tested setting. Present counts describe feature coverage, not study quality or clinical benefit.

| ID | Feature | Code | Evidence and limit | PDF pages |
| --- | --- | --- | --- | --- |
| F01 | Diagnosis and assessment | Present | Disease progression/stability/response assessment and biomarker interpretation in simulated cases. | 3-6 |
| F02 | Treatment support | Present | Case-specific oncology treatment recommendations are generated and checked. No actual treatment execution. | 3-6, 11 |
| F03 | Documentation and summaries | Present | Radiology reporting tool and structured final case/treatment responses. Not live clinical documentation deployment. | 2-4, 9-10 |
| F04 | Patient education and counseling | Absent | Experiment targets professional oncology decisions rather than patient education/counseling. | 3, 10-11 |
| F05 | Medical specialty | Present | Gastrointestinal oncology and named cancer types. | 10-11 |
| F06 | Target users | Present | Clinicians/oncology tumor boards are intended recipients; human judges do not form an assisted-use trial. | 1, 4, 8, 11 |
| F07 | Model and version | Present | Dated GPT models, embeddings, open-weight comparison model identifiers and sampling settings. | 10 |
| F08 | One agent or several | Present | Central tool-using agent with specialist models; not an established collaborating-agent team. | 2, 9-10 |
| F09 | Information from clinical notes or records | Present | Fictional histories, prior treatments and reports supply patient context. No live EHR access. | 3-4, 10-11 |
| F10 | More than one input type | Present | Text, CT/MRI, pathology-derived features and molecular information combined. Single-slice/imaging preprocessing limits preserved. | 2-4, 9-11 |
| F11 | Finding outside information | Present | Guideline retrieval, PubMed/Google and OncoKB. Retrieval stage is enforced, not wholly discretionary. | 8-10 |
| F12 | Sources behind answers | Present | Source identifiers and citations with expert assertion-support checks. Some citations remain irrelevant/wrong. | 5-6, 10-11 |
| F13 | Breaking a task into steps | Present | Agent action plan and granular subqueries; sequential actions can use earlier outputs. Overall pipeline stages remain fixed. | 2, 5-6, 10 |
| F14 | Choosing and using tools | Present | Agent selects tools/inputs, locates data and chains image-analysis/calculator/search calls. | 3-6, 9-10 |
| F15 | Reviewing and correcting answers | Present | One implementation-level self-evaluation pass compares output with retrieved context. No guarantee of corrected/faithful final answer. | 10 |
| F16 | Keeping information over time | Present | Earlier tool results are carried into subsequent calls/retrieval/answer synthesis within a run. Multiturn interface exists, but evaluation is single-interaction; no long-term patient memory validated. | 5-6, 8, 10 |
| F17 | Different agent roles | NA | Specialist models/tools are not described as a collaborating team of autonomous role agents. | 2, 9-10 |
| F18 | Reaching agreement between agents | NA | No agent-team voting, debate or agreement procedure. Single-agent tool integration is distinct. | 2, 9-10 |
| F19 | Human approval and intervention | Present | Manual intervention to prompt tool use is possible and referenced in examples D/X. Not a required clinical sign-off gate or a prospective human-in-the-loop trial. | 10 |
| F20 | Withholding uncertain answers or asking for help | NR | Requests for further confirmation/conditional recommendations occur, but no specified final uncertainty-based stop/deferral/escalation rule established. Refusal runs were restarted. | 4, 6, 9-11 |
| F21 | Unsupported, wrong or missing information | Present | Incorrect/harmful statements, missing expected content and unsupported citations evaluated. | 5-6, 11 |
| F22 | Failures during tools or teamwork | Present | Required omissions, invalid/superfluous calls and crashes evaluated, including open-weight model comparisons. No team-failure claim. | 3, 5, 7, 10 |
| F23 | Recovering or undoing actions | NR | Researcher restart after refusal is not a built-in safe tool-failure rollback/restoration mechanism. | 9, 11 |
| F24 | Protecting patient information | Present | Anonymized/nonconfidential research inputs and synthetic profiles are reported. No verified production cloud privacy or legal-compliance result. | 8-9, 17 |
| F25 | Security threats and protections | NR | No verified execution sandbox, authorization or adversarial security assessment in checked paper. General provider guardrails are not a tested system security control. | 8-11 |
| F26 | Explaining decisions | Present | Structured strategy, contextual tool outputs and cited rationales are inspectable. Citation checks do not establish complete causal faithfulness. | 4, 8, 10 |
| F27 | Records of actions and decisions | Present | Raw tool results and model outputs are retained for manual evaluation and described as supplementary records. Full runtime approval/timestamp audit contents remain unchecked. | 5-6, 11 |
| F28 | Correctness or prediction performance | Present | Tool/statement/content/citation metrics with expert references; preserve their distinct denominators. | 3-7, 11 |
| F29 | Completing a whole task | NR | Several workflow components/subtasks are scored, but a distinct case-level full-pipeline execution/completion rate is not established. | 5, 11 |
| F30 | Text quality and completeness | Present | Expected answer content checked with predefined terms/interventions; omissions explicitly scored. | 3, 5, 11 |
| F31 | Who assesses results and what is compared | Present | Four expert raters, required-tool/content references, GPT-4-alone and open-weight comparisons. Detailed Methods clarify blinding limits. | 3, 5, 7, 10-11 |
| F32 | Whether confidence matches correctness | NR | Specialist-tool probabilities are returned, but no agent confidence-calibration analysis established. | 10 |
| F33 | Actual testing setting | Present | Twenty simulated case journeys using real imaging inputs and fictional profiles; single-interaction proof of concept. | 3, 8, 10-11, 17 |
| F34 | Testing in other sites or populations | NR | Mixed image provenance and TCGA specialist-model development do not establish independent-site validation of the complete agent. | 7, 9-11 |
| F35 | Differences in performance or access between groups | Present | Controlled age/sex/origin permutations test tool-calling sensitivity. Narrow synthetic assessment, not real demographic clinical-outcome fairness. | 6, 11, 15, 17 |
| F36 | Time and computational cost | NR | Precomputed features and call/subquery caps are described, but no latency/token/fee or full resource-outcome measurement established. | 2, 4, 10-11 |
| F37 | Human workload and ease of use | NR | Answered-subquestion helpfulness is not measured workload or clinician usability. | 5-6, 11 |
| F38 | Patient outcomes or experience | Absent | No patient-care intervention or measured patient benefit/experience. Simulated progression assessment is not an observed treatment effect. | 8, 10-11, 17 |
| F39 | Monitoring changes after use begins | NA | No ongoing clinical deployment/incident/drift monitoring interval in this experiment. | 8, 11, 17 |

## Appraisal questions before synthesis

1. Interpret the title's autonomy alongside forced retrieval and acknowledged manual tool prompting. A capable single agent can still follow fixed stage boundaries; tool orchestration is not itself multi-agent teamwork.
2. Refusal runs were discarded/restarted until nonrefusal, although the paper also says no data were excluded from analysis. Report the generation-selection procedure; do not generalize retained-run success to every attempted run. One retained run per base case limits variability assessment.
3. The opening description refers to blinded manual evaluation; detailed Methods/reporting summary say output rating was unblinded, with expected content/tools defined before viewing model results. Use that narrower description and check the evaluation protocol.
4. Synthetic cases, precomputed pathology features, single-slice radiology, no independent segmentation ground truth, possible pretraining overlap, prompt differences and unequal tool/data access limit transfer and attribution. No complete agent external cohort or prospective patient trial established.
5. Supplementary records/code must be checked before treating the manual-intervention examples, demographic perturbations or safety rates as fully verified. Six potentially harmful statements and 63 unsupported/wrong citation items remain despite high average scores. Do not infer clinical safety from aggregate correctness.

This paper is a useful companion to DeepRare and Ke: it tests a tool-using single agent, while those studies supply different forms of agent coordination. Keep all 39 fields and mark inapplicable team features explicitly.
