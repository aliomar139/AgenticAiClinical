# Feature framework based on the professor's extraction form

**Use dimensions to group specific features. For each paper, mark the categories that apply and fill the descriptive values.**

28 October 2026. Refined after inspecting both sheets of the workbook in systematic-review-health and tracing selected filled cells to three accompanying papers. New testing against non_reviews_md is deliberately deferred.

## What changed

- Clinical task and input type are now unpacked into specific rows, following the professor's approach.
- Model names, settings, users and durations are filled with values. They are not yes/no capabilities.
- Evaluation rows record whether something was evaluated, the measure and the result.
- Agent-only and clinical-use-only items stay inside their dimensions with an applicability rule.
- The earlier pilot remains evidence about the previous 59-question form. Its marks and counts are not transferred to new categories.

A feature can be a useful **category within a dimension** even if only some papers use it. For example, text input, medical images and audio are alternatives that may coexist. We do not expect every paper to have all three.

## How this follows the professor's work

The reference workbook places broad subject areas in column A, dimensions in column B, features in columns C/D and explanations in column E. Papers occupy columns F onward. It combines yes/no categories, descriptive values and conditional sections. We are using that extraction logic for clinical LLMs and agents.

For example, the professor marks a website channel for Lisetti and a mobile channel for Leo; session duration/frequency occupy different rows. These describe different applications with one framework. The supplied workbook also has administrative, notes and validation rows; those are not extra scientific capabilities.

The professor's instructions sometimes use No for missing information. In our coding, **Not reported stays separate from Explicitly no**, so a missing report is not mistaken for proof of absence.

## Filling rules

| Row type | What goes in a paper's cell |
| --- | --- |
| Category | Yes, Explicitly no, Not reported or Not applicable, with evidence. Multiple categories may apply. |
| Value | The actual name, value or short description. Otherwise Not reported or Not applicable. |
| Outcome | Evaluated / Not evaluated, the metric and result. Use Not reported if evaluation status is unclear. |

Keep **reported system capability**, **measured result** and **proposed future feature** distinct. For comparison arms, say which model or configuration supports the entry.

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

The professor also collects corresponding-author email. That can remain an optional contact detail; it is not needed as a scientific comparison feature.

## Dimensions and features

Some rows below are unpacked options within a broader original feature. Their source links indicate the supporting review field or taxonomy; they do not assert that each specific option has independently established review frequency. Template-only additions are labeled.

### Clinical purpose and users

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| Clinical specialty | Medical specialty or condition addressed. | Value | All | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Care setting | Intended or observed clinic, hospital, emergency, home or other setting. State when it is only simulated. | Value | All | [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md) |
| Intended users | Who operates or directly uses the system, such as clinicians, nurses or patients. | Value | All | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Patient population | Patients or case subjects represented, including age, condition and selection criteria. Label synthetic cases clearly. | Value | All | [Patel, p. 4](../reviews_md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Diagnosis or assessment | Assesses symptoms, triage urgency, disease status or a possible diagnosis. Name the task. | Category | All | [Kim, p. 5](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md) |
| Treatment planning | Recommends or compares clinical treatments. Recommendations do not establish treatment execution. | Category | All | [R04, p. 12](../reviews_md/baseline/R04_Xu_2026.md) |
| Medication safety | Checks medicines, dosing, interactions or prescribing problems. | Category | All | [Tong, p. 8](../reviews_md/Tong_2026_Agentic_AI_in_medicine_architectures_applications.md) |
| Clinical documentation | Creates, summarizes or structures notes, reports or handovers for clinical work. | Category | All | [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |
| Patient education or communication | Explains health information or care instructions to patients or supports patient-clinician communication. | Category | All | [Aydin, p. 8](../reviews_md/Aydin_2024_Large_language_models_in_patient_education.md) |
| Follow-up or monitoring | Supports repeated assessment or follow-up. Distinguish real follow-up from a simulated sequence. | Category | All | [Yu, p. 10](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| Other clinical task | Describe any additional task. Label indirect clinical evidence support separately from direct care and research-only work. | Value | When another task applies | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md) |
| Stages of care covered | Record which stages are covered and whether they form a connected workflow. | Value | All | [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md) |

### Clinical input data

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| Free-text input | Accepts patient messages, case narratives, notes or other unstructured clinical text. | Category | All | [R04, p. 6](../reviews_md/baseline/R04_Xu_2026.md) |
| Structured patient data | Uses organized patient fields, tables, codes or measurements. EHR provenance alone does not establish a structured format. | Category | All | [R04, p. 6](../reviews_md/baseline/R04_Xu_2026.md) |
| Medical images | Uses actual clinical images. Text descriptions of images do not count as image input. | Category | All | [R04, p. 6](../reviews_md/baseline/R04_Xu_2026.md) |
| Physiological signals | Uses ECG, waveforms, wearable streams or other clinical time-series signals. | Category | All | [R04, p. 6](../reviews_md/baseline/R04_Xu_2026.md) |
| Audio input | Accepts recorded or live speech/audio. Describe capture/transcription; distinguish speech from written transcripts. | Category | All | [R04, p. 6](../reviews_md/baseline/R04_Xu_2026.md) |
| Genetic data | Uses patient genetic variants or genomic test results for a clinical task. Separate biomedical discovery. | Category | All | [R04, p. 6](../reviews_md/baseline/R04_Xu_2026.md) |
| Source of data or cases | Name datasets, institutions and case sources. Record real/synthetic data, country and institutional scope where reported. | Value | All | [Chen, p. 10](../reviews_md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Tested languages | Languages actually processed or tested by the system; separate from the publication language. | Value | All | [R10, p. 3](../reviews_md/baseline/R10_Shool_2025.md) |

### Outputs and interaction

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| Text response | Produces natural-language answers or recommendations. A generated note can also count here. | Category | All | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md) |
| Clinical document output | Produces a clinical note, report, summary, discharge document or handover. Record the document type. | Category | All | [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |
| Structured output | Produces explicitly organized fields, labels, tables or a structured response format. Describe the format. | Category | All | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md) |
| Spoken output | Produces an audible spoken response. Audio input or text suitable for speech does not establish spoken output. | Category | All | Professor template adaptation |
| Delivery channel | Website, mobile/desktop app, messaging service, EHR-embedded interface, API or other stated delivery route. | Value | All | Professor template adaptation |
| Dialogue format | Single response, multi-turn conversation, clarifying questions or another stated interaction format. | Value | All | [Yu, p. 17](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |

### LLM model and knowledge

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| Model or product name and version | Name the clinical product and underlying model/version separately when available. | Value | All | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Model openness | Record proprietary access, open weights or another explicitly stated access arrangement. | Value | All | [Patel, p. 4](../reviews_md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Prompt instructions and examples | Instructions, role prompts, templates or example answers supplied to the model. | Value | All | [Ghnemat, p. 14](../reviews_md/Ghnemat_2026_Large_language_models_for_clinical_artificial.md) |
| Model training or fine-tuning | Additional training performed for this application; distinguish it from prompting or retrieval. | Category | When study-specific training is relevant | [Yu, p. 16](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| Retrieval of external information | Looks up external information during answering or reasoning. Preserve differences between tested arms. | Category | All | [Yu, p. 16](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| Knowledge sources | Guidelines, literature, drug databases or other sources used. Record sources even when access is not dynamic retrieval. | Value | When external knowledge is used | [Mugambiwa, p. 2](../reviews_md/Mugambiwa_2026_Multi-Agent_Retrieval_Augmented_Generation_for_Clinical.md) |

### System and agent design

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| System structure | Standalone model, fixed pipeline, single agent, agent team or hybrid. Classify actual behavior rather than the title alone. | Value | All | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md) |
| Agent framework | Named orchestration framework or custom implementation. Framework availability does not prove each capability was used. | Value | Agentic systems | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md) |
| Number of agents | Number of interacting agents; separate them from tools and human assessors. | Value | Agent teams | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md) |
| Agent roles and assigned tasks | Responsibilities assigned to each agent. | Value | Agent teams | [Yu, p. 17](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| How agents work together | Communication, handoffs, disagreement resolution or agreement between agents. | Value | Agent teams | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md) |
| Allowed actions and independence | What the system can do, in which environment, and what needs approval. | Value | Systems taking external actions | [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Planning and task steps | How it chooses and orders steps. Distinguish a fixed sequence from adaptive planning. | Value | Multi-step systems | [Yu, p. 17](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| Memory | What information persists, how it is stored and for how long. Separate within-case memory from memory across visits. | Value | Stateful or multi-step systems | [Yu, p. 17](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| Use of external tools | Tools actually invoked, including preprocessing or clinical functions. Record whether selection is fixed or model-directed. | Category | Systems using tools | [Yu, p. 16](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| Specialist clinical tools | Clinical calculators, image models or other domain-specific tools used. Several models do not automatically form an agent team. | Category | Systems using specialist tools | [Yu, p. 16](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| Code execution | Executes generated code or a defined query/calculation language. State execution limits. | Category | Systems executing code | [Tong, p. 8](../reviews_md/Tong_2026_Agentic_AI_in_medicine_architectures_applications.md) |
| Feedback and correction | Revises actions or outputs after tool, agent or human feedback. Repeated generation alone is not correction. | Category | Systems with a feedback loop | [R08, p. 8](../reviews_md/baseline/R08_Prakash_2026.md) |

### Clinical integration and use

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| Patient-record interaction | Reads, searches or changes records. Distinguish a database, exported records, a virtual EHR and a live chart. | Category | Record-interacting systems | [R18, p. 9](../reviews_md/baseline/R18_Gridach_2026.md) |
| Connection to the clinical record system | Technical integration into the EHR used for clinical work. An EHR-derived dataset alone does not count. | Category | Systems intended for EHR integration | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Fit with clinical work | Where the system enters clinical work and how staff tasks or handoffs change. State proposed versus observed use. | Value | All | [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |
| Encounter type | Initial visit, follow-up, inpatient review, remote consultation or other encounter type. | Value | Encounter-based applications | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Patient consent | Consent for application use or recording. Keep research participation consent separate. | Value | Patient-facing, recording or deployed applications | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Duration of use | Length of exposure or deployment, such as weeks of observed use. Not model runtime or merely the follow-up assessment window. | Value | Observed-use studies | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Frequency of use | Number of visits/interactions per day, week or another reported interval. | Value | Repeated-use studies | Professor template adaptation |
| Duration of each interaction | Time spent in one session or consultation. Separate it from model response time. | Value | Session-based applications | Professor template adaptation |
| Use and adoption | Uptake, engagement, continuing use or abandonment by intended users. | Outcome | Observed-use studies | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Implementation barriers | Practical limitations or obstacles to clinical implementation, with observed findings separated from discussion. | Value | All | [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md) |

### Study and evaluation design

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| Study design | Authors' design, such as benchmark, retrospective study, simulation, prospective study or trial. | Value | All | [Woo, p. 3](../reviews_md/Woo_2026_The_use_of_large_language_models.md) |
| Evaluation sample | Number and unit: patients, cases, encounters, users, questions or outputs. Keep different units separate. | Value | All | [Zheng, p. 3](../reviews_md/Zheng_2025_Large_language_model-driven_agents_in_nursing.md) |
| Testing context | Where testing actually occurred: offline, simulated, retrospective data, external testing or clinical use. | Value | All | [Omar, p. 3](../reviews_md/Omar_2024_Large_language_models_in_medicine_A.md) |
| Comparison condition | Other models, usual care, clinicians or another comparator. | Value | Comparative studies | [Chen, p. 10](../reviews_md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Reference standard | How expected correct answers or clinical judgments were established. | Value | Studies assessing correctness | [R10, p. 3](../reviews_md/baseline/R10_Shool_2025.md) |
| Evaluation method | Automatic scores, expert review, user testing, clinical endpoints or other methods. Record assessors and blinding where reported. | Value | All | [Kim, p. 4](../reviews_md/Kim_2026_From_nonagentic_large_language_models_to.md) |
| Testing on independent data | Independent data, institutions or assessors; specify which. An external exam dataset is not a clinical cohort. | Category | All | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md) |

### Evaluation outcomes

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| Correctness | Whether answers or predictions match the reference. Preserve the actual metric and denominator. | Outcome | Correctness evaluations | [Aydin, p. 7](../reviews_md/Aydin_2024_Large_language_models_in_patient_education.md) |
| Clinical suitability | Whether the recommendation is appropriate for the particular clinical situation. | Outcome | Clinical-output evaluations | [Ho, p. 3](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| Completeness | Required information or actions included without important omissions. | Outcome | Output or action evaluations | [Aydin, p. 7](../reviews_md/Aydin_2024_Large_language_models_in_patient_education.md) |
| Output consistency | Stability across repeated runs or stated conditions. | Outcome | Repeated-output evaluations | [Ho, p. 3](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| Reasoning quality | Quality of reasoning as actually assessed. Displayed reasoning alone does not establish quality or faithfulness. | Outcome | Reasoning evaluations | [Ho, p. 3](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| Readability | Clarity or reading level. This does not establish actual patient understanding. | Outcome | Text or patient-facing output evaluations | [Aydin, p. 7](../reviews_md/Aydin_2024_Large_language_models_in_patient_education.md) |
| Communication quality | Rated empathy, tone or communication quality; identify who rated it. | Outcome | Communication evaluations | [Ho, p. 6](../reviews_md/Ho_2024_Qualitative_metrics_from_the_biomedical_literature.md) |
| Correct use of tools | Correct tool choice, arguments and execution; separate from the final answer. | Outcome | Tool-using systems | [Spieser, p. 9](../reviews_md/Spieser_2026_A_Review_of_Multi-Agent_AI_Systems.md) |
| Task completion | Whether the execution reaches the intended end state, separately from answer correctness. | Outcome | Multi-step or action-based systems | [R29, p. 7](../reviews_md/baseline/R29_Zhao_2026.md) |
| Clinician time and workload | Measured staff time or workload. A claim of convenience or a task time limit is not a workload result. | Outcome | User/workflow studies | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Usability | Ease of using the system assessed by a stated method. Keep it separate from satisfaction. | Outcome | User studies | [Yu, p. 18](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| User experience | Clinician or other user experience and satisfaction, identifying the respondent. | Outcome | User studies | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Patient experience | Patients' reported experience of care or system use. | Outcome | Patient-facing studies | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Patient health outcomes | Actual health, function, harm or clinical outcomes. Benchmark scores and expert actionability are not patient outcomes. | Outcome | Clinical-effect studies | [Njei, p. 5](../reviews_md/Njei_2026_Artificial_intelligence_agents_in_healthcare_research.md) |
| Clinician wellbeing | Burnout or wellbeing measures, rather than satisfaction alone. | Outcome | Clinician-use studies | [Hassan, p. 3](../reviews_md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| System response time | Measured runtime or latency; separate from session length and clinician time saved. | Outcome | Performance/workflow studies | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md) |
| Cost | Reported monetary or resource cost with units and scope. Distinguish model cost from care cost. | Outcome | Resource evaluations | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md) |

### Safety and oversight

| Feature | Brief definition | Fill | Applies to | Source example |
| --- | --- | --- | --- | --- |
| Human review and control | Who can review, approve, stop or override system actions, and when. Evaluators are not automatically operational approvers. | Value | All | [Biswas, p. 8](../reviews_md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Stopping or asking for help | Conditions for abstaining, requesting missing information or escalating to a clinician. | Category | Systems making decisions or taking actions | [Muqoddam, p. 12](../reviews_md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Safety checks and errors | Safety checks, unsafe output and failure analysis. Separate implementation, testing and recommendations. | Value | All | [Yu, p. 18](../reviews_md/Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.md) |
| Failure recovery | Fallback, rollback or safe behavior after an error; researcher restarts are not necessarily built-in recovery. | Category | Action/tool systems | [Muqoddam, p. 12](../reviews_md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Privacy | Protection and handling of confidential patient information. Research de-identification is not complete deployment privacy validation. | Value | All | [Ahn, p. 6](../reviews_md/Ahn_2026_Are_artificial_intelligence_AI_agents_ready.md) |
| Security | Access controls, permissions or adversarial tests actually described or evaluated. Keep distinct from privacy. | Value | Action/data systems | [Muqoddam, p. 12](../reviews_md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Bias, fairness and access | Bias/equity assessment or mitigation. Demographic descriptions and cognitive bias are not automatically fairness testing. | Value | All | [R01, p. 8](../reviews_md/baseline/R01_Gorenshtein_2025.md) |
| Links to supporting evidence | Whether claims/actions can be linked to identifiable sources and whether those links were checked. | Category | Evidence-based clinical outputs | [Tong, p. 8](../reviews_md/Tong_2026_Agentic_AI_in_medicine_architectures_applications.md) |
| How decisions are explained | Explanation mechanism and any assessment. Citations alone do not demonstrate faithful explanations. | Value | Systems presenting explanations | [Collaco, p. 5](../reviews_md/Collaco_2026_Explainable_Agentic_Artificial_Intelligence_in_Healthcare.md) |
| Record of actions | Retained tool calls, decisions or handoffs that allow execution to be reconstructed. Memory or final prose alone is insufficient. | Category | Multi-step or action systems | [Muqoddam, p. 12](../reviews_md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Accountability | Who remains responsible for reviewing actions or resulting clinical decisions. Separate responsibility from technical override access. | Value | Clinical-use/action systems | [Xie, p. 5](../reviews_md/Xie_2026_Ethical_issues_in_multi-agent_AI_systems.md) |

## Supporting details retained

The following stay available without creating duplicate headline rows. They remain distinct concepts; placement under a row is not a claim of equivalence.

| Detail | Where to record it | Meaning to preserve |
| --- | --- | --- |
| Study country | Source of data or cases | Record study/data country separately from author affiliation. |
| Test recommendations | Diagnosis or assessment | Record recommendations for additional investigations as a task subtype. |
| Retrieval method | Retrieval of external information | Record the retrieval algorithm, embeddings or database as separate technical details. |
| Evaluation data type | Evaluation method | Quantitative, qualitative or mixed evaluation is a method attribute, not input modality. |
| Outcome measures | Evaluation outcomes | Record exact metrics, instruments, units and results for each evaluated outcome. |
| Human assessors | Evaluation method | Record expertise, role and blinding; distinguish evaluators from clinical users. |
| Comparative results | Evaluation outcomes | Preserve comparison estimates, uncertainty and denominators alongside the relevant outcome. |
| Code availability | System and agent design | Keep a separate reproducibility note; code availability is not an agent capability. |
| Text similarity | Evaluation method | Keep text-similarity metrics by name; do not substitute them for clinical correctness. |
| Explanation scope | How decisions are explained | Record local/global explanation scope separately from source provenance. |
| Computing requirements | System and agent design | Record hardware/compute as implementation details; do not infer cost or clinical benefit. |
| Operational efficiency | Evaluation outcomes | Replace the vague umbrella with actual time, cost or resource measures when available. |
| Uncertainty handling | Safety checks and errors | Record confidence/uncertainty handling separately from whether it triggers stopping or escalation. |
| Clinical risk level | Safety checks and errors | Record only a stated risk classification; do not invent one. |

Other implementation attributes, such as model size, sampling settings, preprocessing steps and recording mechanism, accompany the appropriate row when reported.

## Source record and current state

This form has 89 comparison rows across 9 comparison dimensions, plus the twelve paper-information fields. Several rows are alternative categories or conditional questions. The total is the size of the extraction form, not a count of universally shared capabilities.

The [evidence file](evidence/framework.json), in the current dictionary, records the reference workbook cells, source-paper examples, review evidence parents, definitions, and the disposition of every earlier candidate. The current file retains review observations and the correspondence to earlier candidates. Complete older extractions and the seven-paper pilot remain in the local archive.

The reference corpus contains 128 Markdown files and 129 PDFs. We inspected its workbook structure and selected examples, not every paper. One inspected professor Markdown file contains little beyond page footers and was not used for source confirmation. The newer workbook in the supplied folder differs from the older root copy; both remain unchanged.

**Next:** apply these revised definitions to the 76 supplied candidate-paper Markdown files after screening publication type, clinical scope and duplicate versions. Their metadata labels alone do not establish eligibility. No new paper-by-feature checks have been filled in this refinement step.
