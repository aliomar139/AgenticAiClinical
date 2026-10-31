# Eligibility assessment of the 37 preselected reports

Assessed all 37: 13 retain recommendations and 24 exclusions under E7 (agentic mechanism not established in the evaluated system). These are AI-assisted source assessments, not independent human adjudication or risk-of-bias judgments.

Patient-specific clinical support and empirical evaluation are necessary but do not by themselves establish an agent. Conditional tool/action selection, retrieval/refinement governed by an output-sufficiency check, and interacting clinical reasoning agents qualify. A fixed multi-agent conversation can qualify when agents revise reasoning in response to one another. Transcription, RAG or serial prompts alone do not.

No PDFs, Markdown sources, original 46-paper feature values or task-workbook decisions were changed. The broader feature test can retain useful findings from papers excluded from this narrower agentic-only review. In particular, AD01-AD05 findings and definitions remain unchanged.

## Decisions and source evidence

| Report | Decision | Finding | Evidence pages |
| --- | --- | --- | --- |
| [P003](../../../../papers/non_reviews/secondary_clinical_llm/md/R0117_Balloch_2024_use_of_an_ambient_artificial_intelligence_tool_to_improve_quality_of_clinical_documentation.md) | Exclude | Simulated consultations evaluate an ambient ASR-to-GPT-4 note/letter pipeline. A model-directed action or tool-selection loop is not established. | 1 |
| [P004](../../../../papers/non_reviews/secondary_clinical_llm/md/R0118_Barak_Corren_2024_harnessing_the_power_of_generative_ai_for_clinical_summaries_perspectives_from_emergency_physicians.md) | Exclude | GPT-4 produces clinical summaries from fixed prompts and the first generated output. There is no evaluated agent-directed clinical workflow. | 2 |
| [P005](../../../../papers/non_reviews/secondary_clinical_llm/md/R0119_Benary_2023_leveraging_large_language_models_for_decision_support_in_personalized_oncology.md) | Exclude | Four LLMs receive case-specific treatment prompts independently; investigators combine treatment lists for tumor-board assessment. This is not implemented multi-agent collaboration or agent-directed tool use. | 3 |
| [P008](../../../../papers/non_reviews/secondary_clinical_llm/md/R0120_Bundy_2024_can_the_administrative_loads_of_physicians_be_alleviated_by_ai_facilitated_clinical_documentation.md) | Exclude | The reported DAX Copilot workflow records an encounter and drafts a note for physician editing. Clinical-time agent planning, tool selection or coordinated reasoning roles are not established. | 2 |
| [P012](../../../../papers/non_reviews/primary_agentic/md/R0008_Cheng_2025_collaborative_medical_triage_under_uncertainty_a_multi_agent_dynamic_matching_approach.md) | Retain | Recipient, Inquirer and Department agents coordinate repeated symptom inquiry and patient-specific department recommendations, evaluated on clinical triage cases. | 1 |
| [P017](../../../../papers/non_reviews/primary_agentic/md/R0010_Ge_2026_clinicalagents_multi_agent_orchestration_for_clinical_decision_making_with_dual_memory.md) | Retain | An orchestrator selects clinical actions, updates dual memory and backtracks when evidence is missing. The main evaluation covers patient-specific MedChain referral, testing, diagnosis and treatment workflows. | 5, 6 |
| [P018](../../../../papers/non_reviews/secondary_clinical_llm/md/R0121_Gulegen_2026_ai_generated_documentation_of_psychiatric_interviews_a_proof_of_concept_study.md) | Exclude | QUIXXS transcribes, compresses transcript segments with a domain-specific prompt and joins summaries into a psychiatric report. The evaluated pipeline does not establish agent-directed control. | 3 |
| [P022](../../../../papers/non_reviews/primary_agentic/md/R0011_Hager_2024_evaluation_and_mitigation_of_the_limitations_of_large_language_models_in_clinical_decision_making.md) | Retain | LLMs choose which patient examinations, laboratory results and imaging information to obtain before diagnosing and planning treatment in the MIMIC-CDM environment. | 1, 2 |
| [P023](../../../../papers/non_reviews/primary_agentic/md/R0012_Han_2024_development_of_a_large_language_model_based_multi_agent_clinical_decision_support_system_for_korean_triage_and_acuity_scale_kt.md) | Retain | Four clinical-role agents coordinate triage, prescribing and management with RxNorm and web-search tools; a clinician evaluates outputs on simulated ED cases. | 3 |
| [P025](../../../../papers/non_reviews/secondary_clinical_llm/md/R0123_Heilmeyer_2026_implementation_outcomes_of_ai_documentation_support_in_routine_clinical_practice_a_non_randomized_controlled_trial.md) | Exclude | The intervention is clinician-triggered inline text autocompletion; clinicians accept or override model suggestions. An agent controller is not established. | 4 |
| [P027](../../../../papers/non_reviews/secondary_clinical_llm/md/R0124_Huang_2025_efficiency_and_quality_of_generative_aiassisted_radiograph_reporting.md) | Exclude | A multimodal encoder-decoder generates draft radiograph reports from images and clinical data, with radiologist review. Event-triggered inference is not evidence of an agent. | 2, 3 |
| [P028](../../../../papers/non_reviews/primary_agentic/md/R0013_Ibrahim_2026_triagent_an_adaptive_multi_agent_architecture_for_crisis_clinical_decision_support_under_incomplete_information.md) | Retain | A ReAct orchestrator selects tools from patient state, can escalate emergencies and perform critique-triggered remediation; clinical-task evaluation uses patient-disjoint MIMIC-derived cases. | 7, 8 |
| [P029](../../../../papers/non_reviews/secondary_clinical_llm/md/R0125_Ju_2025_generative_ai_based_nursing_diagnosis_and_documentation_recommendation_using_virtual_patient_electronic_nursing_record_data.md) | Exclude | Nurses enter patient information and a one-line description; a ChatGPT API produces a nursing record that nurses revise. No model-directed clinical action sequence is demonstrated. | 3, 4 |
| [P030](../../../../papers/non_reviews/secondary_clinical_llm/md/R0126_Kachhia_2024_a_generative_ai_driven_clinical_decision_support_framework_using_large_language_models.md) | Exclude | The implemented evaluation is a preprocessed CKD classification pipeline. The report does not establish an LLM agent coordinating clinical reasoning, tools or actions. | 3, 5 |
| [P035](../../../../papers/non_reviews/secondary_clinical_llm/md/R0127_Korom_2025_ai_based_clinical_decision_support_for_primary_care_a_real_world_study.md) | Exclude | AI Consult makes prompted GPT-4o reviews at predefined EHR events and returns severity, rationale and advice. Event-triggered alerts do not establish model-selected tools, planning or agent interaction. | 5, 6 |
| [P042](../../../../papers/non_reviews/primary_agentic/md/R0014_Liu_2025_multi_agent_self_triage_system_with_medical_flowcharts.md) | Retain | Retrieval, decision and chat agents select and navigate clinical triage flowcharts through patient-dependent question/answer interactions. | 4 |
| [P045](../../../../papers/non_reviews/secondary_clinical_llm/md/R0129_Alvaro_de_la_Parra_2026_clinical_documentation_quality_in_routine_care_with_ai_scribe_support_a_largescale_spanish_analysis.md) | Exclude | The reported scribe converts speech to structured drafts using predefined templates, followed by physician review. No agent-directed runtime mechanism is established. | 3 |
| [P048](../../../../papers/non_reviews/secondary_clinical_llm/md/R0131_Palm_2025_assessing_the_quality_of_ai_generated_clinical_notes_validated_evaluation_of_a_large_language_model_ambient_scribe.md) | Exclude | The evaluated Suki system transcribes encounters and summarizes them into specialty-specific notes. Agent planning, adaptive tools or collaborative agent reasoning are not established. | 2 |
| [P051](../../../../papers/non_reviews/secondary_clinical_llm/md/R0133_Rahrisch_2026_generative_ai_in_preanesthetic_consultations_effects_on_efficiency_documentation_workload_quality_and_physicianpatient_in.md) | Exclude | The intervention transcribes consultation audio and uses GPT-4 with a predefined unchanged prompt to generate a structured report; clinicians review the output. | 2 |
| [P052](../../../../papers/non_reviews/secondary_clinical_llm/md/R0134_Rao_2023_assessing_the_utility_of_chatgpt_throughout_the_entire_clinical_workflow_development_and_usability_study.md) | Exclude | Researchers supply differential-diagnosis, testing, final-diagnosis and management prompts in a predetermined sequence. The model does not direct its own clinical information-gathering workflow. | 1, 2 |
| [P055](../../../../papers/non_reviews/secondary_clinical_llm/md/R0135_Sandmann_2024_systematic_analysis_of_chatgpt_google_search_and_llama_2_for_clinical_decision_support_tasks.md) | Exclude | The study compares prompted LLM recommendations with a separately performed Google search. Follow-up prompt refinement is investigator-directed, not an implemented agent workflow. | 1, 4 |
| [P056](../../../../papers/non_reviews/secondary_clinical_llm/md/R0136_Sandmann_2025_benchmark_evaluation_of_deepseek_large_language_models_in_clinical_decision_making.md) | Exclude | DeepSeek and comparator models answer standardized diagnosis/treatment prompts. Reasoning-model inference alone does not establish a clinical agent. | 1, 5 |
| [P057](../../../../papers/non_reviews/primary_agentic/md/R0110_Sankara_Reddy_Thamma_2025_agentic_ai_for_clinical_decision_support_real_time_diagnosis_triage_and_treatment_planning.md) | Retain | The report describes coordinated intake, diagnosis, triage and treatment agents, memory/API integration and human-review escalation, with an empirical synthetic-case comparison. | 3, 5 |
| [P059](../../../../papers/non_reviews/primary_agentic/md/R0111_Lu_2024_triage_agent_towards_better_multi_agents_collaborations_for_large_language_model_based_clinical_triage.md) | Retain | The actual supplied paper is Lu et al. TRIAGE AGENT: heterogeneous clinical-role agents debate triage decisions with self-confidence/early stopping and clinical-case evaluations. | 1, 2 |
| [P063](../../../../papers/non_reviews/secondary_clinical_llm/md/R0137_Stephan_2024_ai_in_dental_radiologyimproving_the_efficiency_of_reporting_with_chatgpt_comparative_study.md) | Exclude | Students generate dental radiology reports with ChatGPT using a standardized checklist prompt. The implementation does not establish model-directed agent actions. | 2 |
| [P064](../../../../papers/non_reviews/secondary_clinical_llm/md/R0138_Tanno_2024_collaboration_between_clinicians_and_visionlanguage_models_in_radiology_report_generation.md) | Exclude | Flamingo-CXR is a fine-tuned vision-language report generator with clinician assessment/editing. The evaluated generator does not establish agent-directed tools or reasoning coordination. | 2 |
| [P065](../../../../papers/non_reviews/secondary_clinical_llm/md/R0139_Taylor_2026_quality_of_clinical_notes_created_by_ambient_listening_generative_ai_pragmatic_prospective_pilot_study.md) | Exclude | The reported ambient scribe generates draft notes for physician review and quality scoring. No implemented clinical-time agent control is established. | 3 |
| [P066](../../../../papers/non_reviews/secondary_clinical_llm/md/R0140_Trejo_Omenaca_2025_leave_as_fast_as_you_can_using_generative_ai_to_automate_and_accelerate_hospital_discharge_reports.md) | Exclude | The report mentions multi-agent prompting during development but does not specify a reproducible evaluated runtime controller, agent roles/interactions or conditional action mechanism for the deployed discharge-report service. | 5, 7 |
| [P067](../../../../papers/non_reviews/secondary_clinical_llm/md/R0141_FusterCasanovas_2026_evaluating_patient_and_professional_satisfaction_and_documentation_time_reduction_through_ai_driven_automatic_clin.md) | Exclude | The actual completed study uses Whisper and Claude note structuring with fixed prompt templates and physician review. No model-directed clinical agent is established. | 3 |
| [P070](../../../../papers/non_reviews/primary_agentic/md/R0113_Xiang_2026_sparse_multi_stage_expert_agent_routing_for_complex_clinical_reasoning.md) | Retain | Expert agents are adaptively activated as patient evidence changes, maintaining case state and memory; evaluation includes staged clinical cases and hospital MDT cases. | 1, 2 |
| [P072](../../../../papers/non_reviews/primary_agentic/md/R0114_Yu_2025_from_passive_to_proactive_a_hierarchical_multi_agent_framework_for_automated_medical_pre_consultation.md) | Retain | A controller dynamically schedules specialized consultation agents, checks task completion and directs patient history-taking/triage, with task and clinician evaluation. | 1, 2 |
| [P073](../../../../papers/non_reviews/primary_agentic/md/R0115_Yuan_2026_do_mixed_vendor_multi_agent_llms_improve_clinical_diagnosis.md) | Retain | Distinct doctor agents revise patient-specific differential diagnoses through a supervised conversation; vendor composition is evaluated on rare-disease and diagnostic cases. | 1, 2 |
| [P074](../../../../papers/non_reviews/primary_agentic/md/R0116_Zhan_2026_medcollab_ibis_guided_multi_agent_collaboration_with_hierarchical_disease_relation_chains_for_clinical_diagnosis.md) | Retain | Specialist and examination agents produce evidence-linked hypotheses; verifier feedback updates agent weights and drives iterative diagnostic consensus, evaluated on clinical cases. | 7 |
| [R0342](../../../../papers/non_reviews/secondary_clinical_llm/md/R0122_Grolleau_2026_physician_reported_safety_outcomes_of_ai_generated_hospital_course_summaries.md) | Exclude | MedAgentBrief uses a fixed draft/refine/verify sequence over clinical notes. The reported FHIR retrieval and LangChain orchestration do not establish agent-selected actions or coordinated autonomous roles. | 3 |
| [R0616](../../../../papers/non_reviews/secondary_clinical_llm/md/R0130_Ong_2025_large_language_model_as_clinical_decision_support_system_augments_medication_safety_in_16_clinical_specialties.md) | Exclude | Native and RAG-enhanced LLMs are evaluated for medication review, with the native Claude model selected for the intervention. An implemented agent controller is not established. | 3, 4 |
| [R0736](../../../../papers/non_reviews/primary_agentic/md/R0009_Gaber_2025_evaluating_large_language_model_workflows_in_clinical_decision_support_for_triage_and_referral_and_diagnosis.md) | Retain | The methods specify query decomposition, retrieval and repeated critique/refinement/retrieval; an LLM judges whether output is sufficient. This is conditional feedback control, not static RAG alone. | 10, 11 |
| [R0854](../../../../papers/non_reviews/secondary_clinical_llm/md/R0128_Kresevic_2024_optimization_of_hepatological_clinical_guidelines_interpretation_by_large_language_models_a_retrieval_augmented_generati.md) | Exclude | The study reformats hepatitis guidelines and compares GPT-4 prompting/RAG configurations. Agent-directed clinical actions, conditional retrieval control or multi-agent reasoning are not established. | 1, 2 |

## Important distinctions

- R0736 (Gaber): retain the conditional critique/refinement/retrieval workflow. Its methods describe an LLM judging output sufficiency, which changes the earlier RAG-only screening interpretation.
- P059: the supplied PDF is Lu et al. TRIAGE AGENT, not the AgentClinic title in the filename/frontmatter. The actual body was assessed; no additional AgentClinic report was invented.
- P067: the body is the completed Fuster-Casanovas et al. study (10.2196/80549). Its exclusion concerns the fixed ASR/LLM pipeline, not an assumption that it is only a protocol.
- P057: retain the reported synthetic-case agent evaluation with major reporting limitations. Foundation-model specification, implementation reproducibility and empirical authenticity still require checking. Weak reporting is not automatically a scientific exclusion.
- P066 and R0342: clinical report generation is in scope, but the supplied descriptions do not establish the required runtime agent mechanism. Their existing feature-test evidence remains intact.

## Assessment notes for each report

### P003: Use of an ambient artificial intelligence tool to improve quality of clinical documentation

**Exclude** (E7).

Simulated consultations evaluate an ambient ASR-to-GPT-4 note/letter pipeline. A model-directed action or tool-selection loop is not established.

Clinical documentation remains useful context; absence of reported agency is the exclusion basis, not low clinical value.

PDF page 1 (normalized source passage):

> l-world clinical consultation audio into a clinic note and letter, using a pipeline of AI models including speech-to-text and LLMs. 8 Converting the transcript into a medical note involves using an LLM (GPT-4 32K) guided by a ‘prompt’ (specifically a standardised note https://doi.org/10.1016/j.fhj.2024.100157 2514-6645/©2024

PDF page 1 (normalized source passage):

> letter, using a pipeline of AI models including speech-to-text and LLMs. 8 Converting the transcript into a medical note involves using an LLM (GPT-4 32K) guided by a ‘prompt’ (specifically a standardised note https://doi.org/10.1016/j.fhj.2024.100157 2514-6645/©2024 Published by Elsevier Ltd on behalf of Royal College of Physic

### P004: Harnessing the Power of Generative AI for Clinical Summaries: Perspectives From Emergency Physicians

**Exclude** (E7).

GPT-4 produces clinical summaries from fixed prompts and the first generated output. There is no evaluated agent-directed clinical workflow.

This is an empirical mixed-methods documentation study, not a review.

PDF page 2 (normalized source passage):

> ff format, and an 8th grade reading level “letter to the family ” summary. The same prompts were used for all scenarios and the first output of ChatGPT was used for the study. Two pediatricians (AMF and YBC) initially formulated these prompts, with re finements made after a pilot interview with one pediatric emergency medicine at

PDF page 2 (normalized source passage):

> the family ” summary. The same prompts were used for all scenarios and the first output of ChatGPT was used for the study. Two pediatricians (AMF and YBC) initially formulated these prompts, with re finements made after a pilot interview with one pediatric emergency medicine attending physician. Each prompt used a blend of str

### P005: Leveraging Large Language Models for Decision Support in Personalized Oncology

**Exclude** (E7).

Four LLMs receive case-specific treatment prompts independently; investigators combine treatment lists for tumor-board assessment. This is not implemented multi-agent collaboration or agent-directed tool use.

Do not confuse combining independent model outputs with a clinical agent team.

PDF page 3 (normalized source passage):

> pted specifically to the LLM at hand (eTable 3; eFigure 1 inSupplement 1). These adapted templates were then used for prompting an LLM for each patient case separately. An exemplary template used as an LLM prompt was: “Given a <diagnosis of disease> with mutations <enumeration of mutations>. What are possible targeted therapie

PDF page 3 (normalized source passage):

> ions from human experts. Assessment of Results in an Interdisciplinary MTB Treatment options from the 4 LLMs were condensed into 2 types of summaries for evaluation in the MTB: (1) combined treatment option, which contained options identified by at least 2 different LLMs; and (2) clinical treatment option, containing options with at lea

### P008: Can the Administrative Loads of Physicians be Alleviated by AI-Facilitated Clinical Documentation?

**Exclude** (E7).

The reported DAX Copilot workflow records an encounter and drafts a note for physician editing. Clinical-time agent planning, tool selection or coordinated reasoning roles are not established.

Proprietary implementation details are limited; this judgment concerns evidence in the report, not a claim about every DAX product capability.

PDF page 2 (normalized source passage):

> technology could most effectively be incorporated into practice at AH. The typical DAXC workflow involves several steps. The clinician will usually open the DAXC application and start a recording prior to entering a patient’s room. Information about the visit (the reason for visit, the patient’s medical history, etc.) may be

PDF page 2 (normalized source passage):

> As the patient visit concludes, the clinician will stop the recording, and a preliminary clinical note is drafted within 30 s for review. The clinician can then edit the drafted note and finalize it within the electronic health record (EHR) or on their mobile phone. METHODS Between August 17 and September 13, 2023, we conducted semi-structur

### P012: Collaborative Medical Triage under Uncertainty: A Multi-Agent Dynamic Matching Approach

**Retain**.

Recipient, Inquirer and Department agents coordinate repeated symptom inquiry and patient-specific department recommendations, evaluated on clinical triage cases.

Offline/multi-turn triage evaluation; separate it from demonstrated benefit in deployed patient care.

PDF page 1 (normalized source passage):

> efficient detail-oriented questioning that impedes rapid triage decisions. Our system employs three specialized agents—RecipientAgent, InquirerAgent, and DepartmentAgent—that collaborate through Inquiry Guidance mechanism and Classification Guidance Mechanism to transform unstructured patient symptoms into accurate department recommendations. To 

PDF page 1 (normalized source passage):

> Chinese medical triage dataset from “Ai Ai Yi Medical Network”, comprising 3,360 real-world cases spanning 9 primary departments and 62 secondary departments. Experimental results demonstrate that our multi-agent system achieves 89.6% accuracy in primary department classification and 74.3% accuracy in secondary department cla

### P017: ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory

**Retain**.

An orchestrator selects clinical actions, updates dual memory and backtracks when evidence is missing. The main evaluation covers patient-specific MedChain referral, testing, diagnosis and treatment workflows.

Extract the clinical workflow/dialogue subsets separately from ancillary exam and biomedical QA results.

PDF page 5 (normalized source passage):

> missing-evidenceEm t at stept and the updated working memoryMt+1 work, the orchestrator O selects the backtracking target stage and actionacall (action in A): Mt+1 work←O(M t work,Em t ,Iupdate), acall∼O(·|M t+1 work,Iselect). (9) 3.3 Dual-Memory System To support consistent multi-turn reasoning, ClinicalAgents adopts a dual-memory architectu

PDF page 6 (normalized source passage):

> assess multimodal clinical reasoning. From this subset, we randomly sample two-thirds of the cases (2,023) for the main experiments using a fixed random seed (seed=42). For text-only cases, we use them as historical cases in the experience memory, and the test cases are strictly held out from the experience memory to prevent d

### P018: AI-generated documentation of psychiatric interviews: a proof-of-concept study

**Exclude** (E7).

QUIXXS transcribes, compresses transcript segments with a domain-specific prompt and joins summaries into a psychiatric report. The evaluated pipeline does not establish agent-directed control.

Six simulated interviews provide empirical documentation evidence; they do not establish a runtime agent.

PDF page 3 (normalized source passage):

> h the transcript is divided into segments of approximately 5 minutes each. Every segment is compressed using a domain-speci fic summarization prompt. The resulting partial summaries are then sequentially linked together into an overall synthesis, which serves as the essential basis for form filling and further AI functions (e.g., 

PDF page 3 (normalized source passage):

> n-speci fic summarization prompt. The resulting partial summaries are then sequentially linked together into an overall synthesis, which serves as the essential basis for form filling and further AI functions (e.g., cross-sectional analyses). In the final step, a previously selected form template is completed with the obtained info

### P022: Evaluation and mitigation of the limitations of large language models in clinical decision-making

**Retain**.

LLMs choose which patient examinations, laboratory results and imaging information to obtain before diagnosing and planning treatment in the MIMIC-CDM environment.

Retain the interactive information-gathering evaluation; distinguish the full-information second-reader comparison.

PDF page 2 (normalized source passage):

> e provide LLMs with a patient’s history of present illness and ask them to iteratively gather and synthesize additional information such as physical examinations, laboratory results and imaging reports until they are confident enough to provide a diagnosis and treatment plan. Our dataset, task and analysis comprise a large-scale evaluat

PDF page 1 (normalized source passage):

> based on the Medical Information Mart for Intensive Care database spanning 2,400 real patient cases and four common abdominal pathologies as well as a framework to simulate a realistic clinical setting. We show that current state-of-the-art LLMs do not accurately diagnose patients across all pathologies (performing significantl

### P023: Development of a Large Language Model-based Multi-Agent Clinical Decision Support System for Korean Triage and Acuity Scale (KTAS)-Based Triage and Treatment Planning in Emergency Departments

**Retain**.

Four clinical-role agents coordinate triage, prescribing and management with RxNorm and web-search tools; a clinician evaluates outputs on simulated ED cases.

Small simulated case series with one expert reviewer; eligibility does not establish low risk of bias.

PDF page 3 (normalized source passage):

> Fig. 1. Model architecture. mendations. Every agent has the ability to search the web via the DuckDuckGo search tool [27]. D. System Workflow The system employs a streamlined workflow that mirrors the collaborative nature of emergency department operations while optimizing patient care. At the core of this system,

PDF page 3 (normalized source passage):

> , which comprises simulated emergency department scenarios [15]. Utilizing randomly selected 43 cases, scenarios were carefully curated to represent a diverse range of emergency medical situations, providing a comprehensive test of the system’s capabilities across various clinical presentations. An experienced emergency physician

### P025: Implementation outcomes of AI documentation support in routine clinical practice: A non-randomized controlled trial

**Exclude** (E7).

The intervention is clinician-triggered inline text autocompletion; clinicians accept or override model suggestions. An agent controller is not established.

Preserve the existing note about inconsistent clinician/date counts; it is a separate extraction issue, not the exclusion reason.

PDF page 4 (normalized source passage):

> vided inline suggestions up to a length of one to two sentences through an autocompletion mechanism analogous to consumer systems (e.g., office software assistants). Users accepted proposals via dedicated keystrokes or overrode them through continued typing, maintaining continuous editorial control. Fig 1 illustrates the inline

PDF page 4 (normalized source passage):

> s were generated incrementally and limited to a single sentence by design, terminating at a sentence boundary marker. Because users could continue typing while suggestion generation was ongoing, the acceptance rate reflects the proportion of generated content incorporated into the final text, rather than guaranteed full visibility of eac

### P027: Efficiency and Quality of Generative AI–Assisted Radiograph Reporting

**Exclude** (E7).

A multimodal encoder-decoder generates draft radiograph reports from images and clinical data, with radiologist review. Event-triggered inference is not evidence of an agent.

Prospective clinical evaluation remains valid background for documentation; the review criterion is agentic implementation.

PDF page 2 (normalized source passage):

> rence and Deployment Thegenerativemodelusedinthisprospectivecohortstudywasamultimodalencoder-decoder transformer-basedmodel20jointlyconditionedontextandimages,trainedusinganinstitutional Figure 1. Overview of Model Development and Deployment Radiograph images Clinical data AI model Radiograph images Clinical data Model-generated

PDF page 3 (normalized source passage):

> serverreceivesimagingandclinicaldatafromtheEHRasimageacquisitions complete,performsinferencetogeneratedraftAIreports,andlogsallactivitytoamonitoring database.ThedraftAIreportismadeavailableascustomfieldsincludedwithinatemplateselectable withintheradiologyreportingsoftwareassoonasinferencecompletes,withinsecondsofimage acquisition.Thus,radiologi

### P028: TriAgent: An Adaptive Multi-Agent Architecture for Crisis Clinical Decision Support Under Incomplete Information

**Retain**.

A ReAct orchestrator selects tools from patient state, can escalate emergencies and perform critique-triggered remediation; clinical-task evaluation uses patient-disjoint MIMIC-derived cases.

Architectural/retrospective evaluation, not proof of real-world safety; retain the distinction between learned triage head and LLM orchestration.

PDF page 7 (normalized source passage):

> terministic; outside ReAct loop // ReAct loop (max n iterations) repeat T ←ORCHESTRATOR LLM (S, available_tools) ifT = emergency escalation then E← EMERGENCY ESCALATION (S) A← LOGAUDIT TRACE (S, E) return (E,A) // emergency bypass; Critique Agent bypassed end H← CALLTOOL (T , S) // act: invoke selected tool S← UPDATE (S

PDF page 8 (normalized source passage):

> s retrieval. The head is trained on 415,423 MIMIC-IV-ED triage encounters, patient-disjoint from the evaluation cases, using a three-way split for the text model, the tree, and threshold tuning. Missing vitals are left unimputed, since absent charting is itself predictive of high acuity (the sickest patients bypass routine charting). A single th

### P029: Generative AI-Based Nursing Diagnosis and Documentation Recommendation Using Virtual Patient Electronic Nursing Record Data

**Exclude** (E7).

Nurses enter patient information and a one-line description; a ChatGPT API produces a nursing record that nurses revise. No model-directed clinical action sequence is demonstrated.

Virtual-patient clinical documentation task; do not label it a non-empirical paper.

PDF page 3 (normalized source passage):

> demographic information and selected a nursing documentation method. Next, nurses provided a brief, one-line description of the patient’s condition in the prompt field. The generative AI model, trained on existing nursing records, then generated a recommended nursing record based on the provided information. The SmartENR AI ve

PDF page 4 (normalized source passage):

>  description of the patient’s condition in the designated prompt field and click the “Generate Nursing Record” button. - Review the AI-generated nursing diagnosis recommendations and, if necessary, modify them based on clinical judgment before copying and pasting the content into the ENR system. - Participants we

### P030: A Generative AI-Driven Clinical Decision Support Framework Using Large Language Models

**Exclude** (E7).

The implemented evaluation is a preprocessed CKD classification pipeline. The report does not establish an LLM agent coordinating clinical reasoning, tools or actions.

Keep reporting and validation concerns separate from this mechanism-based exclusion.

PDF page 3 (normalized source passage):

> ill in blank data and categorical encoding, along with minmax scaling. The Chi-squared feature selection, an 80:20 train test split, and a SMOTE were used to balance the classes. An evaluation of performance was conducted using accuracy, sensitivity, specificity, F1 -score, MCC, and AUROC with a GPT-4o-based model. Fig. 1 present th

PDF page 5 (normalized source passage):

>  was finished. The remaining 80% of the dataset is used for training, with 20% reserved for testing. G. SMOTE for Balancing The SMOTE strategy, which enhances the illustration of the minority class, mitigates the effects of class imbalance. By addin g synthetic examples, SMOTE improves learning by giving the classifier a more e

### P035: AI-based Clinical Decision Support for Primary Care: A Real-World Study

**Exclude** (E7).

AI Consult makes prompted GPT-4o reviews at predefined EHR events and returns severity, rationale and advice. Event-triggered alerts do not establish model-selected tools, planning or agent interaction.

This is a substantial live clinical evaluation. Exclusion is from the agentic-only synthesis, not a judgment that its clinical findings are unimportant.

PDF page 5 (normalized source passage):

> hosted EMR (Easy Clinic). The EMR triggers AI Consult calls in response to predefined events: whenever the user finishes typing and navigates away from a critical field (i.e., chief complaint, clinical notes, investigations, ---

PDF page 6 (normalized source passage):

> ee Appendix E. Model-agnostic. The design of AI Consult—in particular, its reliance on a prompted general model rather than a specialized or fine-tuned model—permits any model to easily be used. This allows more performant models, cheaper models, or models that meet other specific needs to easily be substituted in. Penda opted to use GPT-4

### P042: Multi-agent Self-triage System with Medical Flowcharts

**Retain**.

Retrieval, decision and chat agents select and navigate clinical triage flowcharts through patient-dependent question/answer interactions.

Synthetic patient conversations and flowchart-task evaluation; do not infer prospective clinical effectiveness.

PDF page 4 (normalized source passage):

> en having a stomachache for a few hours now”) from the flowchart database. Decision agent interprets patient input and determines the next step based on the flowchart. Chat agent generates concise and empathetic responses to patients, based on both the output of the decision agent. d. Example AMA self-triage flowchart for abdominal pain in ad

PDF page 4 (normalized source passage):

>  essential consideration for real-world healthcare assessment, we utilized large synthetic datasets generated by LLMs. In particular, given the back-and-forth nature of conversational patient triaging, it would not be possible to use a pre-recorded or existing dataset of human conversation to test our AI system. We generated sy

### P045: Clinical documentation quality in routine care with AI scribe support: a large‑scale Spanish analysis

**Exclude** (E7).

The reported scribe converts speech to structured drafts using predefined templates, followed by physician review. No agent-directed runtime mechanism is established.

Large-scale routine-care documentation evaluation; architectural evidence, not sample size, decides this exclusion.

PDF page 3 (normalized source passage):

> l documentation. Generated drafts are automatically organized according to predefined clinical templates and are made available within the electronic health record for physician review. Clinicians may edit, accept, or reject any generated content before completing the clinical record, and no AI-generated information is incorporated 

PDF page 3 (normalized source passage):

> e made available within the electronic health record for physician review. Clinicians may edit, accept, or reject any generated content before completing the clinical record, and no AI-generated information is incorporated into the medical record without physician validation. The system supports multiple specialties and la

### P048: Assessing the quality of AI-generated clinical notes: validated evaluation of a large language model ambient scribe

**Exclude** (E7).

The evaluated Suki system transcribes encounters and summarizes them into specialty-specific notes. Agent planning, adaptive tools or collaborative agent reasoning are not established.

Commercial/proprietary components are incompletely specified; the criterion is not demonstrated in the supplied report.

PDF page 2 (normalized source passage):

> arizes audio-recorded medical interactions into structured clinical notes. This scribing process involves three major steps: (1) integrating with the physician’s electronic health record (EHR) to retrieve information about the patient and encounter context, (2) transcribing the conversation between the doctor, patient, and any other 

PDF page 2 (normalized source passage):

> atient interactions. Suki is an ambient clinical documentation system that summarizes audio-recorded medical interactions into structured clinical notes. This scribing process involves three major steps: (1) integrating with the physician’s electronic health record (EHR) to retrieve information about the patient and encounter context, (2) transcribi

### P051: Generative AI in preanesthetic consultations: Effects on efficiency, documentation workload, quality, and physician–patient interaction: A simulation trial

**Exclude** (E7).

The intervention transcribes consultation audio and uses GPT-4 with a predefined unchanged prompt to generate a structured report; clinicians review the output.

Randomized simulation of a clinical documentation task, not an agent evaluation.

PDF page 2 (normalized source passage):

> processed by a large language model (LLM) based on the GPT-4 architecture. Based on a predefined prompt (provided in the Supplementary Appendix), the system generated a structured medical report, which was made available through a web interface and could be transferred into the clinical information system. The prompt used in this s

PDF page 2 (normalized source passage):

> stem. The prompt used in this study was developed by the investigators and remained unchanged throughout the study period, ensuring consistency of generated output. The Isaac application uses a proprietary system- level prompt specifically designed for clinical contexts to guide style, structure, and content focus, while 

### P052: Assessing the Utility of ChatGPT Throughout the Entire Clinical Workflow: Development and Usability Study

**Exclude** (E7).

Researchers supply differential-diagnosis, testing, final-diagnosis and management prompts in a predetermined sequence. The model does not direct its own clinical information-gathering workflow.

Conversational history and successive prompts alone do not establish agentic control.

PDF page 2 (normalized source passage):

> oss patient age, gender, and acuity of clinical presentation. We presented each portion of the clinical workflow as a successive prompt to the model (differential diagnosis, diagnostic testing, final diagnosis, and clinical management questions were presented one after the other; Figure 1A). J Med Internet Res 2023 | vol. 25 | e48659 | p. 2

PDF page 1 (normalized source passage):

> ty of LLMs to assist in the full scope of iterative clinical reasoning via successive prompting, in effect acting as artificial physicians, has not yet been evaluated. Objective: This study aimed to evaluate ChatGPT’s capacity for ongoing clinical decision support via its performance on standardized clinical vignettes. M

### P055: Systematic analysis of ChatGPT, Google search and Llama 2 for clinical decision support tasks

**Exclude** (E7).

The study compares prompted LLM recommendations with a separately performed Google search. Follow-up prompt refinement is investigator-directed, not an implemented agent workflow.

Clinical case benchmark, not excluded simply because it is a benchmark; the missing implemented agency is primary.

PDF page 4 (normalized source passage):

> st hoc testing. At this observation, we reiterated and refined the prompt “Could there be other diagnoses, particularly matching the symptoms? ” after which GPT-4 proposed the right diagnosis. Interestingly, the manual Google search was superior and received almost perfect consensus score in this case. We believe that the condition’s

PDF page 1 (normalized source passage):

> d in a sub-study. For benchmarking the diagnostic task, we conduct a naïve Google search for comparison. Overall, GPT-4 performed best with superior performances over GPT-3·5 considering diagnosis and examination and superior performance over Google for diagnosis. Except for treatment, better performance on frequent vs rare disease

### P056: Benchmark evaluation of DeepSeek large language models in clinical decision-making

**Exclude** (E7).

DeepSeek and comparator models answer standardized diagnosis/treatment prompts. Reasoning-model inference alone does not establish a clinical agent.

Retain the distinction between intrinsic reasoning and implemented tool/environment control.

PDF page 5 (normalized source passage):

> -2 Methods The selection and processing of patient case reports as well as standardized prompting were performed as in our previous study by Sandmann et al.15. In summary, 1,020 manually written cases from German patient casebooks by Thieme and Elsevier were identified. Five clinical spe - cialties were considered: gynecology

PDF page 1 (normalized source passage):

> y LLMs, including GPT-4o and Gemini-2.0 Flash Thinking Experimental. Using 125 patient cases with sufficient statistical power, covering a broad range of frequent and rare diseases, we found that DeepSeek models perform equally well and in some cases better than proprietary LLMs. Our study demonstrates that open-source L

### P057: Agentic AI for Clinical Decision Support: Real-Time Diagnosis, Triage, and Treatment Planning

**Retain**.

The report describes coordinated intake, diagnosis, triage and treatment agents, memory/API integration and human-review escalation, with an empirical synthetic-case comparison.

Retain as reported, with major reporting/authentication limitations: underlying foundation model/version and reproducible implementation are insufficiently specified. Reported empirical claims are not independently verified.

PDF page 3 (normalized source passage):

> lans while accounting for allergies, contraindications, and comorbidities. Coordinator Agent: Orchestrates workflow, memory synchronization, agent role hand -offs, and audit logging. Table 1. Summary of Agent Roles and Responsibilities Agent Type Primary Role Key Technologies Used Intake Agent Capture symptoms and structu

PDF page 5 (normalized source passage):

> (1–5) measuring trust, usability, and perceived helpfulness of the system. Each metric was calculated over 150 unique cases. For quantitative rigor, we computed means, standard deviations, and confidence intervals. Statistical significance of system differ ences was tested using a two-tailed t-test at α = 0.05. Golden et al. (2023) emphas

### P059: TRIAGE AGENT: Towards Better Multi-Agents Collaborations for Large Language Model-Based Clinical Triage

**Retain**.

The actual supplied paper is Lu et al. TRIAGE AGENT: heterogeneous clinical-role agents debate triage decisions with self-confidence/early stopping and clinical-case evaluations.

Filename/frontmatter say Schmidgall AgentClinic, but PDF and Markdown body contain Lu et al. TRIAGE AGENT. Code the supplied body; do not count AgentClinic as an additional report.

PDF page 1 (normalized source passage):

> Multi-Agents Collaborations for Large Language Model-Based Clinical Triage Meng Lu♠, Brandon Ho♡, Dennis Ren♡, Xuan Wang♠∗ ♠Department of Computer Science, Virginia Tech, Blacksburg, V A, USA ♡Children’s National Hospital, Washington DC, USA (menglu,xuanw)@vt.edu; (bho2,dmren2)@childrensnational.org Abstract Th

PDF page 2 (normalized source passage):

> re accurate triage and improving the timeliness of clinical interventions. Experiments on three ESI clinical triage test sets demonstrate that TRIAGE AGENT significantly improves zero-shot performance with GPT-3.5-turbo and GPT-4, reducing discordance rates by up to 10.84% and 18.42%, respectively. Additionally, we are the first to publicly release a cl

### P063: AI in Dental Radiology—Improving the Efficiency of Reporting With ChatGPT: Comparative Study

**Exclude** (E7).

Students generate dental radiology reports with ChatGPT using a standardized checklist prompt. The implementation does not establish model-directed agent actions.

Educational participation is a secondary scope issue; the primary reason is the fixed prompted mechanism.

PDF page 2 (normalized source passage):

> s and generating radiology reports manually or assisted by ChatGPT using a standardized prompt derived from a diagnostic checklist. Results: Reports generated by ChatGPT showed a high degree of textual similarity to reference reports; however, they often lacked critical diagnostic information typically included in reports authored by students. Despite this, 

PDF page 2 (normalized source passage):

> eports with those manually created by dental students. Methods: A total of 100 dental students were tasked with analyzing panoramic radiographs and generating radiology reports manually or assisted by ChatGPT using a standardized prompt derived from a diagnostic checklist. Results: Reports generated by ChatGPT showed a hig

### P064: Collaboration between clinicians and vision–language models in radiology report generation

**Exclude** (E7).

Flamingo-CXR is a fine-tuned vision-language report generator with clinician assessment/editing. The evaluated generator does not establish agent-directed tools or reasoning coordination.

Preserve its human-AI error-complementarity findings in the broader feature test; they are not automatically eligible agent-study evidence.

PDF page 2 (normalized source passage):

> accuracy. Results The Flamingo-CXR report generation model is developed by fine-tuning the Flamingo vision–language foundation model8 on the task of generating a radiology report for a chest X-ray (CXR), using training data from two large deidentified datasets of CXR images and the corresponding radiology reports: (1) the MIMIC

PDF page 2 (normalized source passage):

> r the relevant previous methods. Disease classification in comparison with human radiologists For the IND1 dataset, Fig. 2a shows that the generated reports of our model are overall as accurate (in terms of the microaveraged F1 score) as one of the two radiologists in describing six clinical conditions in chest radiograph

### P065: Quality of Clinical Notes Created by Ambient Listening Generative AI: Pragmatic Prospective Pilot Study

**Exclude** (E7).

The reported ambient scribe generates draft notes for physician review and quality scoring. No implemented clinical-time agent control is established.

Limited architecture disclosure means agent eligibility is not demonstrated; do not infer hidden commercial capabilities.

PDF page 3 (normalized source passage):

> ambient listening generative AI technology to generate draft notes [ 2,3], capturing patient-physician conversations during encounters and converting them to documentation that is reviewed, modified, and approved by the physician. To date, the literature related to AI scribes has signaled improvements in time per note for physicians, with a pot

PDF page 3 (normalized source passage):

> nversations during encounters and converting them to documentation that is reviewed, modified, and approved by the physician. To date, the literature related to AI scribes has signaled improvements in time per note for physicians, with a potential for reducing workload and burnout [4,5]. While capitalizing on the potential benefits of 

### P066: Leave as Fast as You Can: Using Generative AI to Automate and Accelerate Hospital Discharge Reports

**Exclude** (E7).

The report mentions multi-agent prompting during development but does not specify a reproducible evaluated runtime controller, agent roles/interactions or conditional action mechanism for the deployed discharge-report service.

The clinical documentation evaluation is empirical. Exclude for an unestablished agentic mechanism, not because discharge summaries are non-clinical. Preserve all existing AD01 evidence unchanged.

PDF page 5 (normalized source passage):

> mpting strategies, from patternstructured prompting configurations [34] to multi-agent frameworks tailored for specific sub-tasks in least-to-most and maieutic prompting approaches [35,36]. This approach aligns with the principles of design thinking, which advocate for flexibility, non-linear workflows, and iterative ideation to foste

PDF page 7 (normalized source passage):

> ternal module, it seamlessly interfaces with hospital information systems. Upon clinician activation, the hospital software backend encrypts the clinical course and emergency report of the patient and transfers it securely to the AI-HDR tool. User interaction remains ---

### P067: Evaluating Patient and Professional Satisfaction and Documentation Time Reduction Through AI-Driven Automatic Clinical Note Generation in Primary Care: Proof-of-Concept Study

**Exclude** (E7).

The actual completed study uses Whisper and Claude note structuring with fixed prompt templates and physician review. No model-directed clinical agent is established.

Assess Fuster-Casanovas et al. 2026, DOI 10.2196/80549, as printed in the body, despite older protocol metadata in the filename/frontmatter. Do not exclude it as a protocol.

PDF page 3 (normalized source passage):

> 5-haiku-20241022) via Amazon Bedrock with EU-based cross-region inference. Prompt templates and output constraints were defined prior to study initiation based on clinician feedback and internal real-world consultation examples and remained unchanged throughout the study period. End-to-end pipeline latency (from audio upload to draft note ava

PDF page 3 (normalized source passage):

> ed on clinician feedback and internal real-world consultation examples and remained unchanged throughout the study period. End-to-end pipeline latency (from audio upload to draft note availability) was automatically logged and JMIR AI Fuster-Casanovas et al https://ai.jmir.org/2026/1/e80549 JMIR AI 2026 | vol. 5 | e80549 | p. 3 (pag

### P070: Sparse Multi-Stage Expert-Agent Routing for Complex Clinical Reasoning

**Retain**.

Expert agents are adaptively activated as patient evidence changes, maintaining case state and memory; evaluation includes staged clinical cases and hospital MDT cases.

Separate reconstructed benchmarks, metric validation and the reported hospital-case evaluation; metadata/authenticity remains unverified.

PDF page 1 (normalized source passage):

> om multiple modalities, the framework maintains an evolving case state and adaptively activates a sparse set of medical expert agents, supported by expert-specific memory across stages. To evaluate free-text diagnostic conclusions beyond surface similarity, we further introduce ClinFEScore, a factaware semantic evaluation protocol for c

PDF page 2 (normalized source passage):

>  controlled evaluation, we assess ClinFEScore and the routing framework on 200 real hospital multidisciplinary team (MDT) cases collected under ethics approval and data-use authorisation. The experiments show that sparse routing reduces consultation cost without sacrificing the factual quality of the final conclusion. Re

### P072: From Passive to Proactive: A Hierarchical Multi-Agent Framework for Automated Medical Pre-Consultation

**Retain**.

A controller dynamically schedules specialized consultation agents, checks task completion and directs patient history-taking/triage, with task and clinician evaluation.

Clinical pre-consultation simulation/benchmark evidence; do not equate task-completion scores with patient benefit.

PDF page 1 (normalized source passage):

> eration (T4), withT 1–T3 further divided into 13 domain-specific subtasks. A Controller agent coordinates specialized agents through dynamic completion assessment, adaptive prompt generation, and hierarchical task management. The system was evaluated on 1,372 de-identified electronic health records a Chinese medical platform, with pe

PDF page 2 (normalized source passage):

> .2% using agent-driven scheduling versus 93.1% with sequential processing. Physician evaluation (n=18) yielded mean scores of 4.56 for Chief Complaints, 4.48 for History of Present Illness, and 4.69 for Past History on a 5-point scale, with low inter-rater variability (SD<0.23). The system demonstrated robust cross-model ge

### P073: Do Mixed-Vendor Multi-Agent LLMs Improve Clinical Diagnosis?

**Retain**.

Distinct doctor agents revise patient-specific differential diagnoses through a supervised conversation; vendor composition is evaluated on rare-disease and diagnostic cases.

A fixed conversation protocol can still implement multi-agent reasoning. Keep this distinct from independent one-shot model outputs and human-authored prompt sequences.

PDF page 1 (normalized source passage):

> e-Vendor, and Mixed-Vendor MultiAgent Conversation (MAC) frameworks. Using three doctor agents instantiated with o4-mini, Gemini-2.5-Pro, and Claude-4.5-Sonnet, we evaluate performance on RareBench and DiagnosisArena. Mixed-vendor configurations consistently outperform single-vendor counterparts, achieving state-of-

PDF page 2 (normalized source passage):

> inical decision-making as a dialogue between three “doctor" agents and one supervising agent. The process follows a fixed protocol: each doctor LLM proposes and revises ranked diagnosis lists in order, while the supervisor LLM monitors the discussion, provides feedback, and ultimately decides on the final output. Unlike 

### P074: MedCollab: IBIS-Guided Multi-Agent Collaboration with Hierarchical Disease Relation Chains for Clinical Diagnosis

**Retain**.

Specialist and examination agents produce evidence-linked hypotheses; verifier feedback updates agent weights and drives iterative diagnostic consensus, evaluated on clinical cases.

Offline clinical diagnostic evaluation; metadata and reported performance are not independently authenticated.

PDF page 7 (normalized source passage):

> e preserving those grounded in patient evidence and medical knowledge. The consensus process iterates until the selected HDRC and final diagnosis remain unchanged for two consecutive rounds or the maximum number of deliberation rounds (T= 4) is reached. The final report is generated from the accepted IBIS tuples and the selected 

PDF page 7 (normalized source passage):

> le preserving cross-lingual comparability. (2) MIMIC-IV [8], from which we curated 983 cases. To ensure cross-dataset consistency, MIMIC-IV records were reformatted into a standardized clinical-case schema aligned with ClinicalBench. DeepSeek-V4-Pro was utilized as an auxiliary processing tool to map content to the targe

### R0342: Physician-Reported Safety Outcomes of AI-Generated Hospital Course Summaries

**Exclude** (E7).

MedAgentBrief uses a fixed draft/refine/verify sequence over clinical notes. The reported FHIR retrieval and LangChain orchestration do not establish agent-selected actions or coordinated autonomous roles.

Prospective patient-specific documentation evaluation remains useful context. Self-labeling as agentic is insufficient under the same rule applied to other fixed pipelines.

PDF page 3 (normalized source passage):

> gallclinicalnotesinasingle-contextwindow,ourpipelineusesanagenticworkflow,a3-stageprocessthatiterativelybuildsandverifiesthesummary( Figure 1;eAppendix1in Supple- ment1).Thisapproachhasbeenassociatedwithimprovedfactualrecallcomparedwithsingle-pass prompting(presentingallnotestothemodelinasinglequerywithoutiterativeref

PDF page 3 (normalized source passage):

> rcecode,and predeploymentevaluationmetrics,havebeenpublishedseparately. 18 Nosubstantiveprompt revisionsweremadeduringthepilot.Theworkflowprocessesonlyfree-textclinicalnotes(eg, patienthistoryandphysicalanddailyprogressnotes)anddoesnotaccessstructureddata,suchas laboratoryresults,medicationlists,orflowsheetdata,fromtheelectronicheal

### R0616: Large language model as clinical decision support system augments medication safety in 16 clinical specialties

**Exclude** (E7).

Native and RAG-enhanced LLMs are evaluated for medication review, with the native Claude model selected for the intervention. An implemented agent controller is not established.

Patient-specific prescribing support is in scope clinically; the mechanism fails the agentic criterion.

PDF page 4 (normalized source passage):

> parative performance of different modes of delivery The Claude 3.5 Sonnet (native) model was the adopted model in LLM-CDSS due to the best overall performance during validation. There was no statistically significant differences in mean accuracy between different modes of care: co-pilot (pharmacist with LLM-CDSS), human only (pharmacist w

PDF page 3 (normalized source passage):

> ary healthcare institution. Comparative performance of native and RAG-LLMs We evaluated outputs from native LLMs and retrieval augmented generation (RAG)-LLMs. Mean performance of all models were presented in Figure 1. Of the native models, Gemini Flash scored the lowest while Claude 3.5 Sonnet performed the best on Table 1. Demographics of

### R0736: Evaluating large language model workflows in clinical decision support for triage and referral and diagnosis

**Retain**.

The methods specify query decomposition, retrieval and repeated critique/refinement/retrieval; an LLM judges whether output is sufficient. This is conditional feedback control, not static RAG alone.

This supersedes the original RAG-only screening classification for this supplementary full-text assessment. Specialty labels partly use an LLM-derived reference; record that appraisal concern separately.

PDF page 10 (normalized source passage):

>  additional layer in the workflow tries to enhance the performance through iterative loops of critique, re finement, and retrieval. In these loops, the LLM evaluates the generated responses, identifies gaps or inaccuracies, and refines the output Fig. 7 | Flow diagram for the data preprocessing. This figure illustrates our data pr

PDF page 11 (normalized source passage):

> as needed. We used an LLM to evaluate the output and determine whether it was sufficient for the given query. This iterative process intends to achieve higher accuracy alignment with the query, to create more precise and reliable outputs. Triage level evaluation framework The triage level is based on the Emergency Se

### R0854: Optimization of hepatological clinical guidelines interpretation by large language models: a retrieval augmented generation-based framework

**Exclude** (E7).

The study reformats hepatitis guidelines and compares GPT-4 prompting/RAG configurations. Agent-directed clinical actions, conditional retrieval control or multi-agent reasoning are not established.

Guideline question-answering accuracy remains contextual evidence; high performance is not an eligibility criterion.

PDF page 1 (normalized source passage):

> d LLM framework that incorporates retrieval augmented generation (RAG) and prompt engineering. Our framework involved guideline conversion into the best-structured format that can be ef ficiently processed by LLMs to provide the most accurate output. An ablation study was conducted to evaluate the impact of different form

PDF page 2 (normalized source passage):

> were formatted with a consistent structure and tables were re-formatted to text-based lists, accuracy further improved to 90.0% (vs. 43.0%; p < 0.001). Finally, the addition of custom prompt engineering led to an improvement in accuracy of 99.0% (vs. 43.0%; p < 0.001), with no further improvement despite few-shot learni

[Structured evidence and source hashes](Pilot_Papers_Agentic_Eligibility_Assessment.json) - [Combined register](../records/All_Reports_Primary_and_Secondary_Decisions.json)
