# Proposed checklist for clinical LLMs and agents

**Start with the general questions. Add the agent section or clinical-use section when it applies to the paper.**

28 October 2026. This is a shorter proposed checklist derived from the review-mapped draft. The first one-reader test on seven established pilot originals is complete; the checklist remains provisional. See [the pilot results](evidence/framework_pilot_test.md).

A **dimension** groups similar features. A **feature** is one question about the paper or system. For example, the dimension “Data and outputs” includes input data, data source and output type.

## The proposed structure

| Part | What it contains | When to use it |
| --- | --- | --- |
| Paper information | 12 identification fields | Every paper |
| General checklist | 36 questions about the clinical use, system, evaluation and safety | Ask for every paper; record missing information honestly |
| Agent checklist | 12 questions about agent behavior | Systems with agentic actions or workflows |
| Specific clinical uses | 11 questions about consultations, records, patient communication and deployment | Only where the clinical use makes the question relevant |

The proposal has **59 main comparison questions**, plus paper information. The remaining **36 draft items are retained as details** under those questions. They have not been declared absent or unsupported, and this is not a claim that all 95 earlier concepts became equivalent to 59 features.

**Why this is shorter:** task types become values under “Clinical task”; tool types become details under “Tool use”; specialized metrics stay with the evaluation. Distinct ideas such as correctness, completeness and clinical suitability remain separate questions. The choice is based on usefulness and clarity, not an arbitrary review-count threshold.

## How to fill it in

1. For descriptions, write the value: for example, “outpatient cardiology” or “clinical notes and ECG”.
2. For a capability, record **Present**, **Explicitly absent**, **Not reported** or **Not applicable**, with a source page.
3. For an outcome, record whether it was evaluated, the measure and the result. A recommended measure is not a measured result.

A checked feature means the study describes or tests that specific thing. A missing report does not justify an X meaning proven absence. A question can be useful even when many studies have not evaluated it.

## Paper information

| Field | What to record |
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

## General checklist

These are questions to ask across studies. A general question does not mean every paper must implement a capability or measure every outcome. Clinical usefulness and safety fields are retained for their relevance even where mapped support is narrower.

### Clinical use

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Clinical task | The patient-care problem addressed, such as triage, diagnosis, prescribing or documentation. | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md); [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |
| Clinical specialty | Medical specialty, condition or anatomical area; retain the source's level of detail. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [R22, p. 5](../reviews_md/baseline/R22_Alotaibi_2026.md) |
| Care setting | Outpatient, inpatient, emergency, community, home or another stated care setting. | [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md); [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |
| Intended users | Clinicians, nurses, patients or other intended users, with their clinical roles. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [Iqbal, p. 4](../reviews_md/Iqbal_2025_Impact_of_large_language_model_ChatGPT.md) |
| Patient population | Patient characteristics and eligibility; distinguish real patients from benchmark personas. | [Patel, p. 4](../reviews_md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md); [FilaliAnsary, p. 2](../reviews_md/FilaliAnsary_2025_Clinical_decision_support_using_large_language.md) |
| Stages of care covered | Which care stages are covered and whether the system spans more than one stage. | [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md); [R04, p. 6](../reviews_md/baseline/R04_Xu_2026.md) |

### Data and outputs

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Types of input data | Text, records, images, signals, audio or combinations supplied to the system. | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md); [Chen, p. 6](../reviews_md/Chen_2026_From_assistance_to_autonomy_AI_agent.md) |
| Source of the data or cases | Named dataset or case source, real versus synthetic data, and single versus multiple institutions. | [Chen, p. 10](../reviews_md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md); [Ghnemat, p. 16](../reviews_md/Ghnemat_2026_Large_language_models_for_clinical_artificial.md) |
| Type of output | Type and format of outputs, such as a note, discharge summary or structured answer. | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md); [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |

### Model and system

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Model or product name and version | Model or clinical product name and version; record model size separately if reported. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |
| System structure | Whether it is a single LLM, an agent, several agents working together, or another stated arrangement. | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md); [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md) |
| Model training or fine-tuning | Whether the model received extra training for the clinical task, and how. | [Yu, p. 16](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md); [Patel, p. 4](../reviews_md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Prompt instructions and examples | Instructions, templates or example answers given to the model. | [Ghnemat, p. 14](../reviews_md/Ghnemat_2026_Large_language_models_for_clinical_artificial.md); [Lin, p. 2](../reviews_md/Lin_2025_Roles_and_potential_of_Large_language.md) |
| Retrieval of external information | Whether the system looks up outside information while producing its answer. | [Yu, p. 16](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md); [Patel, p. 4](../reviews_md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |

### Study and evaluation

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Study design | Retrospective study, simulation, cross-sectional test, prospective study or trial design. | [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md); [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Number of cases or participants | Number and unit evaluated: patients, cases, encounters, clinicians or questions. | [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md); [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Where the system was tested | Whether testing used a benchmark, simulation, past patient data or actual care. State the setting rather than guessing a maturity score. | [Omar, p. 3](../reviews_md/Omar_2024_Large_language_models_in_medicine_A.md); [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| What the system was compared with | Human, another model, usual care or another stated comparison condition. | [Chen, p. 10](../reviews_md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md); [FilaliAnsary, p. 2](../reviews_md/FilaliAnsary_2025_Clinical_decision_support_using_large_language.md) |
| How the correct answer was established | Who or what supplied the expected correct answer, such as specialist agreement or clinical guidelines. | [R10, p. 3](../reviews_md/baseline/R10_Shool_2025.md); [R31, p. 6](../reviews_md/baseline/R31_Suenghataiphorn_2025.md) |
| How the system was evaluated | How outputs were assessed: automatic scores, expert review, user study or another method. | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md); [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |
| What was measured | The exact things measured, their results and the measurement method. | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md); [Hao, p. 12](../reviews_md/Hao_2025_Large_language_model_integrations_in_cancer.md) |
| Testing on independent data | Whether testing used data, institutions or assessors independent of system development; specify which. | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md); [Tong, p. 9](../reviews_md/Tong_2026_Agentic_AI_in_medicine_architectures_applications.md) |

### Clinical answer quality

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Correctness of the answer | Factual or diagnostic correctness against the stated reference; retain the actual accuracy metric. | [Aydin, p. 7](../reviews_md/Aydin_2024_Large_language_models_in_patient_education.md); [Ho, p. 3](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| Clinical suitability of the answer | Clinical suitability and relevance of the answer or action for its case. | [Ho, p. 3](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| Completeness of the answer | Whether required clinical information or actions are covered without important omissions. | [Aydin, p. 7](../reviews_md/Aydin_2024_Large_language_models_in_patient_education.md); [Ho, p. 3](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| How decisions are explained | How the system explains its answer, and whether those explanations were assessed. Keep explanations separate from links to evidence. | [Collaco, p. 5](../reviews_md/Collaco_2026_Explainable_Agentic_Artificial_Intelligence_in_Healthcare.md); [R08, p. 8](../reviews_md/baseline/R08_Prakash_2026.md) |

### Clinical usefulness

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Fit with clinical work | Placement in clinical work, handoffs and changes to staff tasks or care processes. | [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md); [Razaghi, p. 6](../reviews_md/Razaghi_2026_Transforming_clinical_documentation_with_ambient_artificial.md) |
| Clinician time and workload | Staff time or workload associated with use; retain actual measurement rather than assuming savings. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [Bracken, p. 3](../reviews_md/Bracken_2025_Artificial_Intelligence_AI__Powered_Documentation.md) |
| User experience | Clinician or other user experience, including satisfaction; identify the respondent and instrument. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [Ho, p. 6](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| Patient health outcomes | Patient health, function, harm or other clinical outcomes, distinct from benchmark accuracy. | [Njei, p. 5](../reviews_md/Njei_2026_Artificial_intelligence_agents_in_healthcare_research.md) |
| Implementation barriers | Reported practical obstacles to adoption or use in clinical care. | [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md); [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |

### Safety and oversight

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Human review and control | Human review, approval or override and the points at which it occurs. | [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md); [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md) |
| Safety checks and reported errors | Assessment or reporting of unsafe outputs, adverse events and safety controls. | [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md); [Njei, p. 5](../reviews_md/Njei_2026_Artificial_intelligence_agents_in_healthcare_research.md) |
| Privacy | Handling of confidential patient data and stated privacy protections. | [Ahn, p. 6; proposed/gap](../reviews_md/Ahn_2026_Are_artificial_intelligence_AI_agents_ready.md) |
| Links to supporting evidence | Whether a claim or action can be linked to identifiable supporting evidence. | [Tong, p. 8](../reviews_md/Tong_2026_Agentic_AI_in_medicine_architectures_applications.md); [R05, p. 4](../reviews_md/baseline/R05_Yao_2026.md) |
| Bias, fairness and access | Bias, equity or access assessment and mitigation; a proposed domain is not tested fairness. | [R31, p. 6](../reviews_md/baseline/R31_Suenghataiphorn_2025.md); [Hassan, p. 4; proposed/gap](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |

## Agent checklist

Use this section when the system takes actions, calls tools, plans steps or coordinates agents. A multi-agent label alone does not establish these capabilities. Tool use can also occur in a system that its authors do not call an agent; apply relevant questions there too.

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Allowed actions and independence | What the system may do by itself, and which actions need human approval. | [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md); [Gibson, p. 5](../reviews_md/Gibson_2026_The_Role_of_Agentic_AI_in.md) |
| Agent roles and assigned tasks | Responsibilities assigned to agents and how tasks are distributed. | [Yu, p. 17](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md); [Mugambiwa, p. 2](../reviews_md/Mugambiwa_2026_Multi-Agent_Retrieval_Augmented_Generation_for_Clinical.md) |
| How agents work together | How agents communicate, resolve disagreement and pass tasks between them. | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md); [R18, p. 6](../reviews_md/baseline/R18_Gridach_2026.md) |
| Planning and steps followed | How the agent breaks a goal into steps and selects subsequent actions. | [Yu, p. 17](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md); [R08, p. 8](../reviews_md/baseline/R08_Prakash_2026.md) |
| What the agent remembers | What information is kept across steps or visits, where it is stored and for how long. | [Yu, p. 17](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md); [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Tool use | External functions, APIs or software called by the system; identify the actual tools. | [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md); [Gibson, p. 5](../reviews_md/Gibson_2026_The_Role_of_Agentic_AI_in.md) |
| Code execution | Whether the system generates or executes code as part of the tested workflow. | [Tong, p. 8](../reviews_md/Tong_2026_Agentic_AI_in_medicine_architectures_applications.md) |
| Use of feedback and corrections | How execution or reviewer feedback changes subsequent actions or outputs. | [R08, p. 8](../reviews_md/baseline/R08_Prakash_2026.md); [Tong, p. 8](../reviews_md/Tong_2026_Agentic_AI_in_medicine_architectures_applications.md) |
| Task completion | Whether the agent actually finished its assigned task, rather than only producing an answer. | [R29, p. 7; proposed/gap](../reviews_md/baseline/R29_Zhao_2026.md) |
| Correct use of tools | Whether the agent chose and used the correct tools, including the right inputs. | [Spieser, p. 9](../reviews_md/Spieser_2026_A_Review_of_Multi-Agent_AI_Systems.md); [R29, p. 7](../reviews_md/baseline/R29_Zhao_2026.md) |
| Record of actions taken | Logged tool calls, parameters, decisions and handoffs needed to reconstruct execution. | [Muqoddam, p. 12](../reviews_md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md); [Ahn, p. 6; proposed/gap](../reviews_md/Ahn_2026_Are_artificial_intelligence_AI_agents_ready.md) |
| When the agent stops or asks for help | Criteria for abstaining, asking for help or escalating to a clinician. | [Muqoddam, p. 12](../reviews_md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md); [Ahn, p. 6; proposed/gap](../reviews_md/Ahn_2026_Are_artificial_intelligence_AI_agents_ready.md) |

## Questions for specific clinical uses

Use recording and consent questions for recorded consultations; record-system questions for systems interacting with EHRs; communication questions for patient-facing outputs; deployment questions for observed use. Keep simulations separate from use in actual care.

| Feature | What to record | Example review sources |
| --- | --- | --- |
| Recording the consultation | How encounter speech is captured for clinical processing or documentation. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Reading or acting on patient records | Whether it reads, searches or changes patient records; distinguish a simulated record system from real clinical use. | [R18, p. 9](../reviews_md/baseline/R18_Gridach_2026.md); [R05, p. 4](../reviews_md/baseline/R05_Yao_2026.md) |
| Connection to the clinical record system | How the application connects to the clinical record system; exported data alone does not establish integration. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [Razaghi, p. 6](../reviews_md/Razaghi_2026_Transforming_clinical_documentation_with_ambient_artificial.md) |
| Encounter type | Type of encounter, such as an initial visit or follow-up, and in-person versus remote if reported. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Duration of use | Length of observed use or deployment, not a benchmark's execution time. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Actual use by intended users | Uptake, engagement, continued use or abandonment by intended users. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [Njei, p. 5](../reviews_md/Njei_2026_Artificial_intelligence_agents_in_healthcare_research.md) |
| Patient consent | Whether and how consent is obtained for the clinical application, including recording. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Readability | Clarity and reading level of output; does not establish that patients actually understood it. | [Aydin, p. 7](../reviews_md/Aydin_2024_Large_language_models_in_patient_education.md); [Ho, p. 6](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| Communication quality | Rated empathy, tone or communication quality; identify who provided the rating. | [Ho, p. 6](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md); [R09, p. 5](../reviews_md/baseline/R09_Artsi_2025.md) |
| Patient experience | Patient-reported experience of care or use of the system. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [Razaghi, p. 6](../reviews_md/Razaghi_2026_Transforming_clinical_documentation_with_ambient_artificial.md) |
| Clinician wellbeing or burnout | Burnout, wellbeing or related clinician health measures. | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md); [Razaghi, p. 6](../reviews_md/Razaghi_2026_Transforming_clinical_documentation_with_ambient_artificial.md) |

## What happened to the other draft items?

They remain available below as details. Their placement is a practical decision about the form, not evidence that they are the same construct as their parent question. If testing shows a detail is important across relevant studies, it can become a main row again.

| Earlier draft item | Record within | Reason or distinction to preserve |
| --- | --- | --- |
| Study country | Source of the data or cases | Record the country of the study/data; distinguish it from author-affiliation country. |
| Documentation task | Clinical task | Record documentation as the task value, rather than an extra yes/no question for every study. |
| Patient education and communication | Clinical task | Record patient education or communication as a task value. |
| Test recommendations | Clinical task | Record recommending investigations as a task value; assess correctness only if tested. |
| Treatment recommendations | Clinical task | Record treatment or prescribing support as a task value. |
| Language | Types of input data | Record languages tested as a separate attribute of the input; it is distinct from input modality. |
| Knowledge sources | Retrieval of external information | Name the guidelines, databases or documents used; retain them even if access is not retrieval-based. |
| Model openness | Model or product name and version | Record open weights, proprietary access or not reported as a separate model attribute. |
| Developer/product | Model or product name and version | Record the product and supplier alongside the underlying model; do not equate them. |
| Retrieval method | Retrieval of external information | Describe the actual retrieval method when applicable. |
| Agent framework | System structure | Record the named framework or custom implementation where available. |
| Number of agents | Agent roles and assigned tasks | Record the number alongside the role descriptions. |
| Conversation planning | Planning and steps followed | Use a dialogue-specific detail when planning concerns questions or conversational turns. |
| Specialist tools | Tool use | List clinical calculators or specialist models as tool types. |
| Input-processing tools | Tool use | List preprocessing tools separately from tools making clinical inferences. |
| Environment interaction | Allowed actions and independence | Name the environment and permitted actions; do not assume every environment is an EHR. |
| Evaluation data type | How the system was evaluated | Record quantitative, qualitative or mixed evaluation as a method attribute. |
| Human assessors | How the system was evaluated | Record assessor role, expertise and blinding when reported. |
| Subgroup performance | Bias, fairness and access | Record subgroup results when available; subgroup analysis alone does not demonstrate fairness. |
| Comparative results | What was measured | Record effect estimates against the comparator, preserving uncertainty and study design. |
| Code availability | System structure | Retain as a reproducibility detail, rather than a required clinical capability. |
| Text similarity | How the system was evaluated | Keep BLEU/ROUGE/BERTScore as named metrics; they do not establish clinical correctness. |
| Output consistency | How the system was evaluated | Add repeated-output stability as a separate outcome when evaluated; do not merge it with correctness. |
| Reasoning quality | How the system was evaluated | Add reasoning quality as a distinct assessed outcome when reported; displayed reasoning is not proof of faithful reasoning. |
| Robustness and failures | Safety checks and reported errors | Keep robustness and failure-mode findings as separate safety details. |
| Explanation scope | How decisions are explained | Record local/global scope when explanations are evaluated; keep explanation scope separate from evidence provenance. |
| Usability | User experience | Retain a separate usability measure or scale where reported; satisfaction is not usability. |
| System response time | What was measured | Record system latency separately from clinician time saved. |
| Computing requirements | System structure | Record hardware/compute as implementation details where relevant. |
| Cost | What was measured | Record monetary/resource cost as its own outcome with units and scope. |
| Operational efficiency | What was measured | Avoid a vague extra checklist row: retain the actual time, cost or resource metric. |
| Uncertainty handling | Safety checks and reported errors | Describe confidence/uncertainty handling separately; do not assume it triggers abstention. |
| Failure recovery | Safety checks and reported errors | Describe rollback or fallback when relevant to the tested system. |
| Clinical risk level | Safety checks and reported errors | Record a risk class only if stated; do not assign one from our checklist. |
| Security | Privacy | Keep security controls/tests as a separate detail; privacy and security are distinct. |
| Accountability | Human review and control | Record who is responsible, separately from who can review or override. |

## Evidence and next test

Every main row links to example source pages. The [structured evidence file](evidence/reviews/review_feature_extractions.json) retains the complete 95-field dictionary, original terms, all mapped source families, review-support counts and the decision for each draft item. The [collection register](review_collection.md) retains scope, version and quality flags.

The source pass covered 49 relevant review candidates. It was targeted rather than exhaustive; overlapping reviews and unresolved source-quality issues prevent calling this a validated consensus or a set of features shared by most original studies. The proposed placement is an editorial recommendation based on that evidence, not a newly measured review finding.

**Next action:** read [the pilot results](evidence/framework_pilot_test.md). The general description questions work across the clinical-task examples; clinic-use and outcome questions require matching studies. Keep source-quality decisions provisional.
