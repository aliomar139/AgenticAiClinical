# Clinical AI feature definitions

This feature set supports a systematic review using review papers and original research. The current extraction set combines the review-derived features with five finalized research-led comparison additions. See the [filled assessment](Five_Comparison_Features_Evidence.md) for their results and source pages.

Agentic clinical AI is the primary subject. A smaller secondary comparison covers clinical LLM applications, including non-agentic systems. Both groups use the common fields and the specialized fields that apply to their implementation. Agent-specific fields should be marked not applicable when a system is not agentic; a missing report about an otherwise applicable field remains not established. Exclusion from the primary agentic set does not remove a paper from consideration for the secondary comparison.

**Open [Clinical_AI_Taxonomy_and_Pilot_Results.xlsx](Clinical_AI_Taxonomy_and_Pilot_Results.xlsx). Fill in Common features, then the topic sections that apply to the paper.**

There are 66 comparison rows: 23 common and 43 specialized. The set contains 61 review-derived rows across nine dimensions plus five finalized proposed comparisons, AD01–AD05. Some rows group related features or possible values. The five topic sections help you find the relevant rows; a paper may need several sections. The form also has 12 paper-information fields and two supplementary details about use.

## Final proposed additions: AD01–AD05

These five rows are part of the extraction set. The selection is fixed. Their broader subjects overlap earlier work; their proposed contribution is the focused comparison.

| ID | Addition | Recording rule |
| --- | --- | --- |
| AD01 | Clinical meaning preservation | Record negation, certainty, timing and attribution lost or changed between source and output; give counts, denominator and page. General hallucination claims alone do not establish this comparison. |
| AD02 | Human–AI error complementarity | Record human-only, AI-only and shared errors on the same cases. State the error definition and denominator; error overlap alone does not prove a benefit from combining outputs. |
| AD03 | Model-provider diversity | Record provider/model composition, agent count, supervisor, comparator and result for mixed-provider versus single-provider teams. Preserve differences in model capability. |
| AD04 | Scoring-method dependence | Record scores under each clinical grading method for the same system comparison, and whether the ranking or conclusion changes. A different score is not itself worse model performance. |
| AD05 | Evaluator-context dependence | Record evaluator groups, the shared output pool, judged outcome and differences between groups. Ordinary pooled agreement alone is insufficient; do not infer that location causes differences. |

Read the extracted findings on **Proposed results** in the framework workbook. In the PRISMA template, use rows 105–109 and record the status, result and source page in the paper column.

## What the terms mean

A dimension is a set of related features used to describe what a paper covers. The same features can recur in several papers, allowing comparison. A feature is something we record about a paper or system, and a value is what that paper reports. For example, System and agent design is a dimension, Memory is a feature, and Within-case memory is a value.

All 89 original candidates remain in the records. The main framework covers 87 as features or options; two remain supplementary because their links to eligible reviews are not established. Candidate audit columns S and T explain every decision. Keep separate values, evidence statuses and source pages for each part of a grouped row.

Common features are items we check for every paper. This does not mean they are reported in every paper. Specialized features apply to particular topics or systems. Rare means confirmed in only a few of our initial test papers; it does not mean unimportant. See the [project explanation](../README.md) for the research steps and review types.

## How to decide what applies

1. Check all common features. A common feature is something to record, not a capability every system must have.
2. Choose topic sections based on the system's tasks, behavior and users. A fixed sequence can use tools; several sections can apply to one paper.
3. Check each feature in those sections. Use Not applicable only when it falls outside the study's scope, and explain why. Missing measurement alone is not a reason.
4. Keep useful specialized features even when rare. A clear meaning, review support and a clear recording rule matter more than the number of initial test papers reporting it.
5. Record the actual result, including no improvement. Keep unreported information, explicit absence and unfinished checks separate.

The review library contains 27 clinical-review candidates and one historical survey used only for context. The 46 research papers test how well the features describe papers. Their counts show what we have confirmed so far. Agent and documentation groups overlap and do not cover every relevant paper, so do not add their totals or invent rates for other groups.

The earlier frequency cutoffs no longer decide inclusion. Old cutoff indicators remain only as history. Frequency of use and length of each interaction are supplementary because review links are unestablished, not because they are rare. Their evidence is still available.

The current feature set is agreed for use and remains open to justified changes. Full extraction, checking by a separate reader, formal searching and PRISMA screening remain unfinished. Record any justified changes when using the framework on new papers.

## Sections and features

Each count shows how many initial test papers have at least one confirmed part of that row. It does not show that every part is confirmed, or how common the feature is in all research. Keep rare features when useful. The linked reviews give examples of source support; Taxonomy_Feature_Definitions_and_Decisions.json holds all recorded links.

### Common features

Check every paper. State when information is missing or unclear.

| Feature / feature group | Dimension | Definition and filling rule | Named components / options | When applicable | Confirmed / 46 | Review provenance (example) |
| --- | --- | --- | --- | --- | ---: | --- |
| Clinical specialty | Clinical purpose and users | Record the clinical specialty or condition. | Clinical specialty | Every paper. Record missing or unclear information. | 46 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Care setting | Clinical purpose and users | Record where the system is meant to be used and where it was used. Label simulations. | Care setting | Every paper. Record missing or unclear information. | 41 | [Patel, p. 4](../papers/reviews/selected/md/LIB0016_Patel_2026_fine_tuning_retrieval_augmented_generation_and_hybrid_adaptation_of_language_models_for_clinical_decision_making_in_healt.md) |
| Intended users | Clinical purpose and users | Record who operates the system or receives its output. | Intended users | Every paper. Record missing or unclear information. | 42 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Patient population | Clinical purpose and users | Describe the patients or cases in the study. | Patient population | Every paper. Record missing or unclear information. | 42 | [Muqoddam, p. 12](../papers/reviews/selected/md/LIB0015_Muqoddam_2026_governing_agentic_ai_in_healthcare_a_systematic_review_of_autonomous_decision_making_clinical_safety_and_public_accoun.md) |
| Clinical purpose and tasks | Clinical purpose and users | State the clinical purpose and select all reported tasks, including other tasks. | Diagnosis or assessment; Treatment planning; Medication safety; Clinical documentation; Patient education or communication; Follow-up or monitoring; Other clinical task | Every paper. Record missing or unclear information. | 46 | [Artsi, p. 5](../papers/reviews/selected/md/LIB0001_Artsi_2025_large_language_models_in_real_world_clinical_workflows_a_systematic_review_of_applications_and_implementation.md) |
| Clinical input | Clinical input data | Record each type of data the system actually receives, its format and its source. | Free-text input; Structured patient data; Medical images; Physiological signals; Audio input; Genetic data | Every paper. Record missing or unclear information. | 46 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Source of data or cases | Clinical input data | Name the datasets or sites. State whether cases are real or synthetic, with the country and study period when reported. | Source of data or cases | Every paper. Record missing or unclear information. | 44 | [Chen, p. 10](../papers/reviews/selected/md/LIB0005_Chen_2026_llm_assisted_systematic_review_of_large_language_models_in_clinical_medicine.md) |
| Clinical output | Outputs and interaction | Record the output content, document type and format separately. Include spoken output when used. | Text response; Clinical document output; Structured output; Spoken output | Every paper. Record missing or unclear information. | 44 | [Tian, p. 4](../papers/reviews/selected/md/LIB0026_Tian_2026_large_language_models_in_colorectal_cancer_care_and_clinical_decision_support_systematic_review.md) |
| Model or clinical product | LLM model and knowledge | Record the product, model and tested version or setup separately. Also record whether access is restricted, model weights are open, or another access arrangement is stated. | Model or product name and version; Model openness | Every paper. Record missing or unclear information. | 43 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Prompting approach | LLM model and knowledge | Record instructions, role prompts, templates and examples. | Prompt instructions and examples | Every paper. Record missing or unclear information. | 32 | [Ghnemat, p. 14](../papers/reviews/selected/md/LIB0007_Ghnemat_2026_large_language_models_for_clinical_artificial_intelligence_in_healthcare_a_systematic_review.md) |
| System structure | System and agent design | Use the described behavior to identify a standalone model, fixed sequence, single agent, agent team or mixed system. | System structure | Every paper. Record missing or unclear information. | 46 | [Biswas, p. 8](../papers/reviews/selected/md/LIB0002_Biswas_2026_agentic_ai_and_multi_agent_collaboration_in_healthcare_a_comprehensive_survey_of_architectures_clinical_safety_and_futur.md) |
| Actions and human oversight | System and agent design | Record which actions the system suggests and which it carries out. State who reviews them during use and who can approve, stop or change them. | Actions and required approval; Human review and control | Every paper. Record missing or unclear information. | 17 | [Muqoddam, p. 12](../papers/reviews/selected/md/LIB0015_Muqoddam_2026_governing_agentic_ai_in_healthcare_a_systematic_review_of_autonomous_decision_making_clinical_safety_and_public_accoun.md) |
| Place in clinical workflow | Clinical integration and use | Describe where the system enters care, the encounter type, care stages, handoffs and interface. Separate planned use from observed use. | Fit with clinical work; Encounter type; Stages of care covered; Delivery channel | Every paper. Record missing or unclear information. | 19 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Study design | Study and evaluation design | Record the authors' study design and how people or cases entered each group. Keep any uncertainty about the design visible. | Study design | Every paper. Record missing or unclear information. | 46 | [Biswas, p. 8](../papers/reviews/selected/md/LIB0002_Biswas_2026_agentic_ai_and_multi_agent_collaboration_in_healthcare_a_comprehensive_survey_of_architectures_clinical_safety_and_futur.md) |
| Evaluation sample | Study and evaluation design | Record sample sizes and what was counted in each group or task. Note repeated observations and shared patients or cases. | Evaluation sample | Every paper. Record missing or unclear information. | 44 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Testing conditions | Study and evaluation design | State whether testing used stored data, simulations, past records, silent testing during care, or outputs used in patient care. | Where and how testing occurred | Every paper. Record missing or unclear information. | 46 | [Biswas, p. 8](../papers/reviews/selected/md/LIB0002_Biswas_2026_agentic_ai_and_multi_agent_collaboration_in_healthcare_a_comprehensive_survey_of_architectures_clinical_safety_and_futur.md) |
| Comparison condition | Study and evaluation design | Name what the system was compared with and describe each tested group. State when there was no comparison. | Comparison condition | Every paper. Record missing or unclear information. | 36 | [Chen, p. 10](../papers/reviews/selected/md/LIB0005_Chen_2026_llm_assisted_systematic_review_of_large_language_models_in_clinical_medicine.md) |
| Reference standard | Study and evaluation design | Record where the expected answers came from, how experts judged them and how disagreements were resolved, when relevant. | Reference standard | Every paper. Record missing or unclear information. | 34 | [Shool, p. 3](../papers/reviews/selected/md/LIB0025_Shool_2025_a_systematic_review_of_large_language_model_llm_evaluations_in_clinical_medicine.md) |
| Evaluation method | Study and evaluation design | Record the measures or instruments, who assessed results and their expertise, whether they knew the study group, and whether the study used numbers, interviews or both. | Evaluation method | Every paper. Record missing or unclear information. | 45 | [Biswas, p. 8](../papers/reviews/selected/md/LIB0002_Biswas_2026_agentic_ai_and_multi_agent_collaboration_in_healthcare_a_comprehensive_survey_of_architectures_clinical_safety_and_futur.md) |
| Independent-data or site testing | Study and evaluation design | Record whether test data were separate from development data. Keep testing on held-out data separate from testing at a new institution or on a new patient group. | Testing on new data or at another site | Every paper. Record missing or unclear information. | 5 | [Gorenshtein, p. 8](../papers/reviews/selected/md/LIB0008_Gorenshtein_2025_ai_agents_in_clinical_medicine_a_systematic_review.md) |
| Safety checks and observed errors | Safety and oversight | Record safety measures actually used, measured errors or unsafe outputs, and proposed protections separately. Include the number of cases tested. | Safety checks and observed errors | Every paper. Record missing or unclear information. | 16 | [Muqoddam, p. 12](../papers/reviews/selected/md/LIB0015_Muqoddam_2026_governing_agentic_ai_in_healthcare_a_systematic_review_of_autonomous_decision_making_clinical_safety_and_public_accoun.md) |
| Privacy and data handling | Safety and oversight | Describe how confidential data were handled and protected. State whether this concerned research or actual clinical use. | Privacy | Every paper. Record missing or unclear information. | 19 | [Xu, p. 28](../papers/reviews/selected/md/LIB0020_Xu_2026_a_comprehensive_survey_of_ai_agents_in_healthcare.md) |
| Fairness and access | Safety and oversight | Record differences between groups or in access, how they were assessed, and steps taken to reduce them. State when reporting is unclear. | Fairness and access | Every paper. Record missing or unclear information. | 5 | [Hassan, p. 4](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |

### LLM design and interaction

Check the features relevant to how the LLM was trained, what knowledge it uses and how it interacts or explains answers.

| Feature / feature group | Dimension | Definition and filling rule | Named components / options | When applicable | Confirmed / 46 | Review provenance (example) |
| --- | --- | --- | --- | --- | ---: | --- |
| Tested languages | Clinical input data | Record languages actually processed or evaluated. | Tested languages | Systems processing clinical-language input or output.  | 8 | [Shool, p. 3](../papers/reviews/selected/md/LIB0025_Shool_2025_a_systematic_review_of_large_language_model_llm_evaluations_in_clinical_medicine.md) |
| External knowledge and retrieval | LLM model and knowledge | Name outside knowledge sources. Separately record whether and how the system retrieves information during use. | Retrieval of external information; Knowledge sources | Check whether outside knowledge is used. | 18 | [Patel, p. 4](../papers/reviews/selected/md/LIB0016_Patel_2026_fine_tuning_retrieval_augmented_generation_and_hybrid_adaptation_of_language_models_for_clinical_decision_making_in_healt.md) |
| Links to supporting evidence | Safety and oversight | Record links or citations to identifiable sources and whether anyone checked them. | Links to supporting evidence | Evidence-based clinical outputs. | 11 | [Yao, p. 4](../papers/reviews/selected/md/LIB0028_Yao_2026_llm_based_multi_agent_systems_for_clinical_workflows_a_survey_of_ai_hospitals.md) |
| Explanation of decisions | Safety and oversight | Describe how the system explains decisions and any assessment of those explanations. | How decisions are explained | Systems presenting explanations. | 7 | [Prakash, p. 8](../papers/reviews/selected/md/LIB0018_Prakash_2026_a_systematic_review_of_agentic_ai_in_healthcare_an_evidence_informed_seven_principle_framework.md) |
| Dialogue and interaction | Outputs and interaction | Record whether the system gives one response, supports a conversation or uses another format. State who can ask clarifying questions. | Dialogue format | Systems producing responses or supporting interaction. | 6 | [Xu, p. 6](../papers/reviews/selected/md/LIB0020_Xu_2026_a_comprehensive_survey_of_ai_agents_in_healthcare.md) |
| Model training or fine-tuning | LLM model and knowledge | Record any extra training for this application, including the component trained, data and method. Keep training separate from prompting and retrieval. Training a router does not establish that the LLM was trained. | Model training or fine-tuning | LLM applications where application-specific model adaptation is relevant. | 4 | [Patel, p. 4](../papers/reviews/selected/md/LIB0016_Patel_2026_fine_tuning_retrieval_augmented_generation_and_hybrid_adaptation_of_language_models_for_clinical_decision_making_in_healt.md) |

### Agents, tools and actions

Use this section for systems with agents, several steps, tools, actions or stored information. A fixed sequence or single model can also use tools. Team features apply only to agent teams.

| Feature / feature group | Dimension | Definition and filling rule | Named components / options | When applicable | Confirmed / 46 | Review provenance (example) |
| --- | --- | --- | --- | --- | ---: | --- |
| Agent configuration | System and agent design | Record the software agent count, each agent role and the framework separately. | Agent framework; Number of agents; Agent roles and assigned tasks | Single agents and agent teams. | 21 | [Gorenshtein, p. 8](../papers/reviews/selected/md/LIB0008_Gorenshtein_2025_ai_agents_in_clinical_medicine_a_systematic_review.md) |
| Agent collaboration | System and agent design | For teams, describe communication, handoffs and how agents handle disagreement or reach agreement. | How agents work together | Agent teams. | 18 | [Gorenshtein, p. 8](../papers/reviews/selected/md/LIB0008_Gorenshtein_2025_ai_agents_in_clinical_medicine_a_systematic_review.md) |
| Task steps and planning | System and agent design | List the steps. State whether a fixed rule, the model or both choose the next step. | Task steps and planning | Multi-step systems. | 23 | [Prakash, p. 8](../papers/reviews/selected/md/LIB0018_Prakash_2026_a_systematic_review_of_agentic_ai_in_healthcare_an_evidence_informed_seven_principle_framework.md) |
| Memory and retained state | System and agent design | Describe what information is kept, where it is stored and how long it lasts. Separate memory within one case from memory across visits. | Memory and how long it lasts | Stateful or multi-step systems. | 14 | [Biswas, p. 8](../papers/reviews/selected/md/LIB0002_Biswas_2026_agentic_ai_and_multi_agent_collaboration_in_healthcare_a_comprehensive_survey_of_architectures_clinical_safety_and_futur.md) |
| External and clinical tools | System and agent design | Name the tools actually called and what they do. State whether fixed rules or the model select them. For code execution, record the language, function, restrictions and protected execution environment. A restricted calculator does not establish unrestricted code generation. | Use of external tools; Specialist clinical tools; Code execution | Systems using tools; Systems using specialist tools; Systems executing code. | 12 | [Biswas, p. 8](../papers/reviews/selected/md/LIB0002_Biswas_2026_agentic_ai_and_multi_agent_collaboration_in_healthcare_a_comprehensive_survey_of_architectures_clinical_safety_and_futur.md) |
| Correction during use | System and agent design | Describe feedback received during use, what triggers it and how it changes an answer or action. | Correction during system use | Systems with a feedback loop. | 14 | [Prakash, p. 8](../papers/reviews/selected/md/LIB0018_Prakash_2026_a_systematic_review_of_agentic_ai_in_healthcare_an_evidence_informed_seven_principle_framework.md) |
| Failure recovery | Safety and oversight | Describe what triggers error recovery and the built-in fallback or return to an earlier state. | Failure recovery | Action/tool systems. | 6 | [Muqoddam, p. 12](../papers/reviews/selected/md/LIB0015_Muqoddam_2026_governing_agentic_ai_in_healthcare_a_systematic_review_of_autonomous_decision_making_clinical_safety_and_public_accoun.md) |
| Record of actions | Safety and oversight | Describe saved tool calls, decisions and handoffs that allow a reader to follow what the system did. | Record of actions | Multi-step or action systems. | 10 | [Muqoddam, p. 12](../papers/reviews/selected/md/LIB0015_Muqoddam_2026_governing_agentic_ai_in_healthcare_a_systematic_review_of_autonomous_decision_making_clinical_safety_and_public_accoun.md) |
| Correct use of tools | Evaluation outcomes | Record how tool choice, input arguments and execution were checked, with the results. Keep this separate from whether the final answer was correct. | Correct use of tools | Systems invoking tools. | 3 | [Xu, p. 27](../papers/reviews/selected/md/LIB0020_Xu_2026_a_comprehensive_survey_of_ai_agents_in_healthcare.md) |
| Task completion | Evaluation outcomes | State the intended end point, success rule, number of tasks tested and result. Completing a task and giving a correct answer are separate outcomes. | Task completion | Multi-step or action-based systems. | 2 | [Xu, p. 27](../papers/reviews/selected/md/LIB0020_Xu_2026_a_comprehensive_survey_of_ai_agents_in_healthcare.md) |
| Stopping or asking for clinical help | Safety and oversight | Record when the system declines to decide, asks for missing clinical information or refers to a clinician. State the trigger and who receives the request. Stopping an agent discussion only to save computing work does not count as clinical referral. | Stopping or asking for clinical help | Systems making decisions or taking actions. | 2 | [Muqoddam, p. 12](../papers/reviews/selected/md/LIB0015_Muqoddam_2026_governing_agentic_ai_in_healthcare_a_systematic_review_of_autonomous_decision_making_clinical_safety_and_public_accoun.md) |

### Clinical workflow and deployment

Use this section when a system is intended for or used in clinical work, connects to records, records encounters, or is studied during introduction into care. Label planned and actual use separately.

| Feature / feature group | Dimension | Definition and filling rule | Named components / options | When applicable | Confirmed / 46 | Review provenance (example) |
| --- | --- | --- | --- | --- | ---: | --- |
| Clinical record connection and operations | Clinical integration and use | Record the technical connection to the electronic health record separately from searching, reading, writing or updating records. State whether use was offline, simulated or live. | Reading or changing patient records; Integration with the clinical record system | Record-interacting systems; Systems intended for EHR integration. | 9 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Duration of observed use | Clinical integration and use | Record how long people actually used the system, who used it and where. | Duration of use | Observed-use studies. | 6 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Implementation barriers | Clinical integration and use | Record practical obstacles. Separate observed findings from obstacles discussed without testing. | Implementation barriers | All. | 9 | [Hao, p. 12](../papers/reviews/selected/md/LIB0010_Hao_2025_large_language_model_integrations_in_cancer_decision_making_a_systematic_review_and_meta_analysis.md) |
| Consent for system use or recording | Clinical integration and use | Record what patients agreed to, such as using the application or recording the encounter, and how consent was obtained. Consent to research or an ethics waiver alone does not establish consent to application use or recording. | Consent for system use or recording | Patient-facing, recording or deployed applications. | 2 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Use and adoption | Clinical integration and use | Record starting use, continued use, engagement or stopping use. Include how many people were eligible and the period observed. | Use and adoption | Studies with actual intended-user use/exposure. | 5 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Cost or resource use | Evaluation outcomes | Record the amount, units and what the cost covers. Keep model costs separate from care costs, and money separate from tokens, calls or simulated resources. | Cost | Applications consuming monetary, API/token or other resources; identify units and simulated versus measured scope. | 5 | [Gorenshtein, p. 8](../papers/reviews/selected/md/LIB0008_Gorenshtein_2025_ai_agents_in_clinical_medicine_a_systematic_review.md) |
| Specific security controls | Safety and oversight | Name access controls, permissions or attacks used in testing. State whether each control was described, implemented or tested. General privacy claims alone do not establish a security control. | Security | Action/data systems. | 2 | [Muqoddam, p. 12](../papers/reviews/selected/md/LIB0015_Muqoddam_2026_governing_agentic_ai_in_healthcare_a_systematic_review_of_autonomous_decision_making_clinical_safety_and_public_accoun.md) |
| Accountability and clinical responsibility | Safety and oversight | State who is responsible for checking actions or clinical decisions. Separate intended responsibility from responsibility assigned during use, and keep it separate from the technical power to stop or change the system. | Accountability | Clinical-use/action systems. | 5 | [Muqoddam, p. 12](../papers/reviews/selected/md/LIB0015_Muqoddam_2026_governing_agentic_ai_in_healthcare_a_systematic_review_of_autonomous_decision_making_clinical_safety_and_public_accoun.md) |

### Output and task evaluation

Use this section for systems producing answers or documents, showing reasoning, communicating or carrying out tasks. Choose outcomes that match the task, even if the paper did not measure them.

| Feature / feature group | Dimension | Definition and filling rule | Named components / options | When applicable | Confirmed / 46 | Review provenance (example) |
| --- | --- | --- | --- | --- | ---: | --- |
| Correctness | Evaluation outcomes | Record the measure, expected-answer source, number tested, study group and result. | Correctness | Correctness evaluations. | 39 | [FilaliAnsary, p. 2](../papers/reviews/selected/md/LIB0006_Filali_Ansary_2025_clinical_decision_support_using_large_language_models_in_otolaryngology_a_systematic_review.md) |
| Clinical suitability | Evaluation outcomes | Record how clinical suitability was judged, who judged it and the result. | Clinical suitability | Clinical-output evaluations. | 11 | [Shool, p. 8](../papers/reviews/selected/md/LIB0025_Shool_2025_a_systematic_review_of_large_language_model_llm_evaluations_in_clinical_medicine.md) |
| Completeness | Evaluation outcomes | Record what information or actions were required, what was missing, how it was scored and the result. | Completeness | Output or action evaluations. | 17 | [Shool, p. 7](../papers/reviews/selected/md/LIB0025_Shool_2025_a_systematic_review_of_large_language_model_llm_evaluations_in_clinical_medicine.md) |
| Readability | Evaluation outcomes | Record how reading level or clarity was measured and the result. | Readability | Text or patient-facing output evaluations. | 7 | [Shool, p. 7](../papers/reviews/selected/md/LIB0025_Shool_2025_a_systematic_review_of_large_language_model_llm_evaluations_in_clinical_medicine.md) |
| Consistency of generated answers | Evaluation outcomes | Separate stability across repeated runs or changed conditions from consistency within one answer or note. Record the type, measure and result for each. A result for one does not establish the other. | Consistency of generated answers | Systems generating answers or notes, where repeated-run stability or within-output coherence is relevant. | 7 | [Shool, p. 6](../papers/reviews/selected/md/LIB0025_Shool_2025_a_systematic_review_of_large_language_model_llm_evaluations_in_clinical_medicine.md) |
| Reasoning quality | Evaluation outcomes | Record how reasoning was judged, who judged it and the result. Showing reasoning does not prove it is good or that it explains how the model reached the answer. | Reasoning quality | Systems producing clinical reasoning or reasoned recommendations. | 4 | [Shool, p. 7](../papers/reviews/selected/md/LIB0025_Shool_2025_a_systematic_review_of_large_language_model_llm_evaluations_in_clinical_medicine.md) |
| Communication quality | Evaluation outcomes | Record what was rated, such as empathy, tone or communication quality. State whether this concerned dialogue, a report or clinician communication, who rated it, the instrument and the result. | Communication quality | Systems supporting dialogue, reports or patient-clinician communication. | 4 | [Artsi, p. 5](../papers/reviews/selected/md/LIB0001_Artsi_2025_large_language_models_in_real_world_clinical_workflows_a_systematic_review_of_applications_and_implementation.md) |
| System response time | Evaluation outcomes | Record measured runtime or response delay, units, hardware, test conditions and result. Keep it separate from consultation length and clinician time saved. | System response time | Applications where system runtime/latency is relevant. | 7 | [Gorenshtein, p. 8](../papers/reviews/selected/md/LIB0008_Gorenshtein_2025_ai_agents_in_clinical_medicine_a_systematic_review.md) |

### User and patient effects

Use this section when relevant users or patients experienced the system. Check outcomes relevant to those people even if unmeasured. Keep actors, actual users and patients receiving care separate.

| Feature / feature group | Dimension | Definition and filling rule | Named components / options | When applicable | Confirmed / 46 | Review provenance (example) |
| --- | --- | --- | --- | --- | ---: | --- |
| Clinician time and workload | Evaluation outcomes | Record the staff time or workload measure, units, comparison and result. | Clinician time and workload | User/workflow studies. | 10 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| User evaluation | Evaluation outcomes | Record ease of use separately from satisfaction or experience. Name each measure and who answered it. | Usability; User experience | User studies. | 12 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Patient experience | Evaluation outcomes | Record actual patients' experience of care or system use, what they experienced, the instrument and the result. Keep feedback from actors separate. | Patient experience | Actual patient exposure to system use or AI-assisted care; actor-only feedback is separate. | 1 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |
| Patient health outcomes | Evaluation outcomes | Record actual health, function, harm or other clinical outcomes, follow-up, comparison and result. Include nonsignificant results. Benchmark scores and expert judgments of usefulness do not establish patient outcomes. | Patient health outcomes | Actual patient clinical exposure to system use or AI-assisted care; offline prediction scores are separate. | 1 | [Artsi, p. 8](../papers/reviews/selected/md/LIB0001_Artsi_2025_large_language_models_in_real_world_clinical_workflows_a_systematic_review_of_applications_and_implementation.md) |
| Clinician wellbeing | Evaluation outcomes | Record wellbeing or burnout measures, or the interview method and findings. Workload or satisfaction alone does not establish wellbeing or burnout. | Clinician wellbeing | Clinicians exposed to system use, including relevant qualitative use studies. | 2 | [Hassan, p. 3](../papers/reviews/selected/md/LIB0011_Hassan_2025_clinical_implementation_of_artificial_intelligence_scribes_in_health_care_a_systematic_review.md) |

## Supplementary descriptors

We have not established eligible-review links for these two details. Record them as extra information when reported. We kept their initial test evidence; their extra status does not depend on how often they appear.

| Detail | Definition | Filling rule |
| --- | --- | --- |
| Frequency of use | Number of visits/interactions per day, week or another reported interval. | Record interactions/visits per stated interval and population. |
| Duration of each interaction | Time spent in one session or consultation. Separate it from model response time. | Record session/consultation length and units; exclude model latency. |

## Filling the form

For papers selected through PRISMA, use the blank [extraction template](../outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx). It uses the professor's layout, with papers in columns and features in rows. Each part of a grouped feature has its own row, so the original 61 groups appear as 87 component rows. Five proposed-comparison rows bring the main component total to 92, followed by two supplementary rows. This does not change the agreed feature decisions.

1. Fill in Paper information and Common features.
2. Check the five topic sections. Choose those that match the system's tasks, behavior and people who used it.
3. Check each relevant feature. Explain any Not applicable entry. Use the evidence statuses below when information is missing or unclear.
4. Enter a separate value, status and page for each part of a grouped row. Use Mixed / see components if their statuses differ. For outcomes, record the measure, who rated it, units, sample size, study group, result and period covered.
5. Add the supplementary use details when reported. Log new concepts or changes, and leave independent checking pending until a separate reader checks the source and value.

The form is manual and does not change the initial test matrix. New papers may need justified changes to the framework.

### Reporting states

| State | Meaning |
| --- | --- |
| Described | The paper describes the feature or value. This does not prove it works well. |
| Evaluated | The paper reports a measure and result. The result need not show improvement. |
| Explicitly no | The paper explicitly says it was absent, unused or not evaluated. Record which. |
| Not reported | A targeted check of the supplied text found no qualifying report. This does not prove the system lacks it. |
| Not applicable | The feature falls outside this study or system setup. Explain why. |
| Not established | Unclear or not yet checked. Do not treat it as absent. |
| Context only | Background or a general claim, without evidence about the tested system. |
| Proposed only | A planned feature or use. We have not established that it was implemented. |
| Mixed / see components | Parts of the group have different statuses. Record each part separately. |

Blank cells mean unfinished work. A capability being present is different from its quality being evaluated. Evaluated does not imply improvement. Actual patient experience/health effects require real patient exposure; actor feedback and offline prediction are separate.

## Paper information

Record these details separately. They do not count as features.

| Field | Definition |
| --- | --- |
| Paper ID | Local study-family identifier. |
| Paper title | Full title. |
| Publication year | Year of the version used. |
| DOI | Persistent identifier, if available. |
| Journal or conference | Publication source. |
| Publication type | Journal article, conference paper or preprint. |
| Article language | Language of the publication, not tested system input. |
| Corresponding author | Named corresponding author; state if first author is used instead. |
| Institution | Corresponding author institution. |
| Country | Country of that institution; separate from study/data country. |
| Funding | Reported funding or support. |
| Study aim | Brief purpose of the study. |
