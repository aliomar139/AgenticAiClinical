# Clinical LLM and agent comparison framework

**Review evidence comes only from systematic reviews, meta-analyses and surveys. Scoping, narrative and other general reviews are excluded.**

The working form has 85 selected comparison fields in nine dimensions, twelve paper-information fields and four optional professor-template details. The source restriction changed the review evidence base, not the primary-study pilot counts. No new reviews were collected.

## How the form works

Dimensions group related features. Value fields hold actual descriptions; category fields mark what applies; outcome fields record whether something was evaluated, the measure and result. Common questions are not mandatory capabilities or paper-eligibility criteria.

| Part | Number | Use |
| --- | ---: | --- |
| Paper information | 12 | Identify the publication; separate from clinical capabilities. |
| Standard comparison questions | 23 | Ask of each application; missing reporting does not make a paper ineligible. |
| Conditional comparison questions | 62 | Use for the relevant task, inputs, architecture, deployment or outcome. |
| Optional template details | 4 | Retain separately without claiming review-derived recurrence. |

## Filling rules

Use Yes/Described with the actual value and page evidence. For outcomes use Evaluated with the metric and result; this does not imply a favorable result. Distinguish Explicitly no, Not reported after checking, Not applicable, and Not established for unresolved or unfinished checks. Keep implemented, evaluated and proposed components separate.

Record single-agent roles/counts, fixed versus adaptive steps, within-case versus cross-visit memory, and manual versus model-driven correction explicitly. For consistency, distinguish repeated-answer stability from coherence within one note. Record exported EHR data, record operations and live integration separately.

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

## Dimensions and features

Every selected row below links to a permitted source. A source supports the field or an unpacked option; it does not establish a recurrence count for every subtype. Fields remain distinct even if one review discusses several of them.

### Clinical purpose and users

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| Clinical specialty | Medical specialty or condition addressed. | Value | All | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Care setting | Intended or observed clinic, hospital, emergency, home or other setting. State when it is only simulated. | Value | All | [Patel, p. 4](../papers/reviews/selected/md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Intended users | Who operates or directly uses the system, such as clinicians, nurses or patients. | Value | All | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Patient population | Patients or case subjects represented, including age, condition and selection criteria. Label synthetic cases clearly. | Value | All | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Diagnosis or assessment | Assesses symptoms, triage urgency, disease status or a possible diagnosis. Name the task. | Category | All | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Treatment planning | Recommends or compares clinical treatments. Recommendations do not establish treatment execution. | Category | All | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Medication safety | Checks medicines, dosing, interactions or prescribing problems. | Category | All | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Clinical documentation | Creates, summarizes or structures notes, reports or handovers for clinical work. | Category | All | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Patient education or communication | Explains health information or care instructions to patients or supports patient-clinician communication. | Category | All | [Artsi, p. 3](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Follow-up or monitoring | Supports repeated assessment or follow-up. Distinguish real follow-up from a simulated sequence. | Category | All | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Other clinical task | Describe any additional task. Label indirect clinical evidence support separately from direct care and research-only work. | Value | When another task applies | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Stages of care covered | Record which stages are covered and whether they form a connected workflow. | Value | All | [Xu, p. 6](../papers/reviews/selected/md/R04_Xu_2026.md) |

### Clinical input data

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| Free-text input | Accepts patient messages, case narratives, notes or other unstructured clinical text. | Category | All | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Structured patient data | Uses organized patient fields, tables, codes or measurements. EHR provenance alone does not establish a structured format. | Category | All | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Medical images | Uses actual clinical images. Text descriptions of images do not count as image input. | Category | All | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Physiological signals | Uses ECG, waveforms, wearable streams or other clinical time-series signals. | Category | All | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Audio input | Accepts recorded or live speech/audio. Describe capture/transcription; distinguish speech from written transcripts. | Category | All | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Genetic data | Uses patient genetic variants or genomic test results for a clinical task. Separate biomedical discovery. | Category | All | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Source of data or cases | Name datasets, institutions and case sources. Record real/synthetic data, country and institutional scope where reported. | Value | All | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Tested languages | Languages actually processed or tested by the system; separate from the publication language. | Value | All | [Shool, p. 3](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |

### Outputs and interaction

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| Text response | Produces natural-language answers or recommendations. A generated note can also count here. | Category | All | [Tian, p. 4](../papers/reviews/selected/md/Tian_2026_Large_Language_Models_in_Colorectal_Cancer.md) |
| Clinical document output | Produces a clinical note, report, summary, discharge document or handover. Record the document type. | Category | All | [Tian, p. 4](../papers/reviews/selected/md/Tian_2026_Large_Language_Models_in_Colorectal_Cancer.md) |
| Structured output | Produces explicitly organized fields, labels, tables or a structured response format. Describe the format. | Category | All | [Tian, p. 4](../papers/reviews/selected/md/Tian_2026_Large_Language_Models_in_Colorectal_Cancer.md) |
| Dialogue format | Single response, multi-turn conversation, clarifying questions or another stated interaction format. | Value | All | [Xu, p. 6](../papers/reviews/selected/md/R04_Xu_2026.md) |

### LLM model and knowledge

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| Model or product name and version | Name the clinical product and underlying model/version separately when available. | Value | All | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Model openness | Record proprietary access, open weights or another explicitly stated access arrangement. | Value | All | [Patel, p. 4](../papers/reviews/selected/md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Prompt instructions and examples | Instructions, role prompts, templates or example answers supplied to the model. | Value | All | [Ghnemat, p. 14](../papers/reviews/selected/md/Ghnemat_2026_Large_language_models_for_clinical_artificial.md) |
| Model training or fine-tuning | Additional training performed for this application; distinguish it from prompting or retrieval. | Category | When study-specific training is relevant | [Patel, p. 4](../papers/reviews/selected/md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Retrieval of external information | Looks up external information during answering or reasoning. Preserve differences between tested arms. | Category | All | [Patel, p. 4](../papers/reviews/selected/md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Knowledge sources | Guidelines, literature, drug databases or other sources used. Record sources even when access is not dynamic retrieval. | Value | When external knowledge is used | [Mugambiwa, p. 2](../papers/reviews/selected/md/Mugambiwa_2026_Multi-Agent_Retrieval_Augmented_Generation_for_Clinical.md) |

### System and agent design

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| System structure | Standalone model, fixed pipeline, single agent, agent team or hybrid. Classify actual behavior rather than the title alone. | Value | All | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Agent framework | Named orchestration framework or custom implementation. Framework availability does not prove each capability was used. | Value | Agentic systems | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |
| Number of agents | Record the number of software agents in each tested configuration, including a single-agent configuration. Separate agents from tools, human assessors and comparison models. | Value | Single-agent systems and agent teams | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |
| Agent roles and assigned tasks | Record responsibilities of the agent or each team member. Distinguish software roles from clinical users, patient actors and human evaluators. | Value | Single-agent systems and agent teams | [Mugambiwa, p. 2](../papers/reviews/selected/md/Mugambiwa_2026_Multi-Agent_Retrieval_Augmented_Generation_for_Clinical.md) |
| How agents work together | Communication, handoffs, disagreement resolution or agreement between agents. | Value | Agent teams | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |
| Actions and required approval | List what the system may do, whether actions are suggested or executed, and where human approval is required. Do not infer independence from the word agent. | Value | Systems taking external actions | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Task steps and planning | Record the sequence of steps and who chooses the next step. Classify fixed sequence, model-selected/adaptive steps, or mixed. Multi-step processing alone does not establish adaptive planning. | Value | Multi-step systems | [Prakash, p. 8](../papers/reviews/selected/md/Prakash_2026_A_Systematic_Review_of_Agentic_AI.md) |
| Memory and how long it lasts | Record information retained during one case, stored for later use, or carried across patient visits, plus its storage and duration. Retrieved general literature alone does not establish retained patient state. | Value | Stateful or multi-step systems | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Use of external tools | Tools actually invoked, including preprocessing or clinical functions. Record whether selection is fixed or model-directed. | Category | Systems using tools | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Specialist clinical tools | Clinical calculators, image models or other domain-specific tools used. Several models do not automatically form an agent team. | Category | Systems using specialist tools | [Xu, p. 14](../papers/reviews/selected/md/R04_Xu_2026.md) |
| Code execution | Executes generated code or a defined query/calculation language. State execution limits. | Category | Systems executing code | [Gridach, p. 9](../papers/reviews/selected/md/Gridach_2026_Agentic_AI_in_Healthcare_Opportunities_Challenges.md) |
| Correction during system use | Record whether the running system revises an answer or action after tool results, agent criticism or user feedback. Separate this from developers changing prompts between experiments; repeated generation without feedback is not correction. | Category | Systems with a feedback loop | [Prakash, p. 8](../papers/reviews/selected/md/Prakash_2026_A_Systematic_Review_of_Agentic_AI.md) |

### Clinical integration and use

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| Reading or changing patient records | Record system searches, reads, writes or updates to a record store, and whether access is offline, simulated or live. Merely supplying exported patient records as model input belongs under data source; it does not establish interactive record access. | Category | Record-interacting systems | [Gridach, p. 9](../papers/reviews/selected/md/Gridach_2026_Agentic_AI_in_Healthcare_Opportunities_Challenges.md) |
| Integration with the clinical record system | Record an implemented technical connection to the EHR used for care. Distinguish research/sandbox connections, live clinical connections, manual transfer and proposed integration. An EHR-derived dataset alone does not establish integration. | Category | Systems intended for EHR integration | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Fit with clinical work | Where the system enters clinical work and how staff tasks or handoffs change. State proposed versus observed use. | Value | All | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Encounter type | Initial visit, follow-up, inpatient review, remote consultation or other encounter type. | Value | Encounter-based applications | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Consent for system use or recording | Record patient consent for using the application or recording encounters. State the activity covered and consent process. Research participation consent or an ethics waiver alone does not establish application-use or recording consent. | Value | Patient-facing, recording or deployed applications | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Duration of use | Length of exposure or deployment, such as weeks of observed use. Not model runtime or merely the follow-up assessment window. | Value | Observed-use studies | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Use and adoption | Uptake, engagement, continuing use or abandonment by intended users. | Outcome | Observed-use studies | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Implementation barriers | Practical limitations or obstacles to clinical implementation, with observed findings separated from discussion. | Value | All | [Hao, p. 12](../papers/reviews/selected/md/Hao_2025_Large_language_model_integrations_in_cancer.md) |

### Study and evaluation design

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| Study design | Authors' design, such as benchmark, retrospective study, simulation, prospective study or trial. | Value | All | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Evaluation sample | Number and unit: patients, cases, encounters, users, questions or outputs. Keep different units separate. | Value | All | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Where and how testing occurred | Record offline benchmark, simulated encounter/workflow, retrospective clinical-data assessment, prospective silent use, or use during patient care. These describe testing conditions; record the methodological study design separately. | Value | All | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Comparison condition | Other models, usual care, clinicians or another comparator. | Value | Comparative studies | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Reference standard | How expected correct answers or clinical judgments were established. | Value | Studies assessing correctness | [Shool, p. 3](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Evaluation method | Automatic scores, expert review, user testing, clinical endpoints or other methods. Record assessors and blinding where reported. | Value | All | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Testing on new data or at another site | Record testing on data or sites independent of application development, specifying the separation. Distinguish held-out data from a new institution or external clinical cohort. Independent assessors alone do not establish independent-data testing; record them under evaluation method. | Category | All | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |

### Evaluation outcomes

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| Correctness | Whether answers or predictions match the reference. Preserve the actual metric and denominator. | Outcome | Correctness evaluations | [Filali Ansary, p. 2](../papers/reviews/selected/md/FilaliAnsary_2025_Clinical_decision_support_using_large_language.md) |
| Clinical suitability | Whether the recommendation is appropriate for the particular clinical situation. | Outcome | Clinical-output evaluations | [Shool, p. 8](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Completeness | Required information or actions included without important omissions. | Outcome | Output or action evaluations | [Shool, p. 7](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Consistency of generated answers | Record consistency only when assessed, with subtype: stability across repeated runs/changed conditions, or coherence and lack of contradictions within an answer or note. Keep subtype, metric and result separate; a result for one subtype does not establish the other. | Outcome | Studies assessing repeated-answer stability or within-answer/note coherence | [Shool, p. 6](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Reasoning quality | Quality of reasoning as actually assessed. Displayed reasoning alone does not establish quality or faithfulness. | Outcome | Reasoning evaluations | [Shool, p. 7](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Readability | Clarity or reading level. This does not establish actual patient understanding. | Outcome | Text or patient-facing output evaluations | [Shool, p. 7](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Communication quality | Rated empathy, tone or communication quality; identify who rated it. | Outcome | Communication evaluations | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Correct use of tools | Correct tool choice, arguments and execution; separate from the final answer. | Outcome | Tool-using systems | [Xu, p. 27](../papers/reviews/selected/md/R04_Xu_2026.md) |
| Task completion | Whether the execution reaches the intended end state, separately from answer correctness. | Outcome | Multi-step or action-based systems | [Xu, p. 27](../papers/reviews/selected/md/R04_Xu_2026.md) |
| Clinician time and workload | Measured staff time or workload. A claim of convenience or a task time limit is not a workload result. | Outcome | User/workflow studies | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Usability | Ease of using the system assessed by a stated method. Keep it separate from satisfaction. | Outcome | User studies | [Bracken, p. 3](../papers/reviews/selected/md/Bracken_2025_Artificial_Intelligence_AI__Powered_Documentation.md) |
| User experience | Clinician or other user experience and satisfaction, identifying the respondent. | Outcome | User studies | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Patient experience | Patients' reported experience of care or system use. | Outcome | Patient-facing studies | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Patient health outcomes | Actual health, function, harm or clinical outcomes. Benchmark scores and expert actionability are not patient outcomes. | Outcome | Clinical-effect studies | [Artsi, p. 8](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Clinician wellbeing | Burnout or wellbeing measures, rather than satisfaction alone. | Outcome | Clinician-use studies | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| System response time | Measured runtime or latency; separate from session length and clinician time saved. | Outcome | Performance/workflow studies | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |
| Cost | Reported monetary or resource cost with units and scope. Distinguish model cost from care cost. | Outcome | Resource evaluations | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |

### Safety and oversight

| Feature | Brief definition | Fill | Applies to | Eligible source example |
| --- | --- | --- | --- | --- |
| Human review and control | Who can review, approve, stop or override system actions, and when. Evaluators are not automatically operational approvers. | Value | All | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Stopping or asking for clinical help | Record clinical abstention, requests for missing clinical information or escalation to a clinician, including the trigger. Stopping an agent discussion to save compute alone is not clinical escalation. | Category | Systems making decisions or taking actions | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Safety checks and observed errors | Record implemented safeguards, evaluated unsafe outputs/errors and proposed safeguards as separate subfields. State test conditions and denominators; a recommendation alone does not establish an implemented check. | Value | All | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Failure recovery | Fallback, rollback or safe behavior after an error; researcher restarts are not necessarily built-in recovery. | Category | Action/tool systems | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Privacy | Protection and handling of confidential patient information. Research de-identification is not complete deployment privacy validation. | Value | All | [Xu, p. 28](../papers/reviews/selected/md/R04_Xu_2026.md) |
| Security | Access controls, permissions or adversarial tests actually described or evaluated. Keep distinct from privacy. | Value | Action/data systems | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Fairness and access | Record assessed differences or mitigation relating to patient groups, language or access, identifying the groups and measures. Demographic tables or cognitive-bias experiments alone do not establish fairness evaluation. | Value | All | [Hassan, p. 4](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Links to supporting evidence | Whether claims/actions can be linked to identifiable sources and whether those links were checked. | Category | Evidence-based clinical outputs | [Yao, p. 4](../papers/reviews/selected/md/Yao_2026_LLM-Based_Multi-Agent_Systems_for_Clinical_Workflows.md) |
| How decisions are explained | Explanation mechanism and any assessment. Citations alone do not demonstrate faithful explanations. | Value | Systems presenting explanations | [Prakash, p. 8](../papers/reviews/selected/md/Prakash_2026_A_Systematic_Review_of_Agentic_AI.md) |
| Record of actions | Retained tool calls, decisions or handoffs that allow execution to be reconstructed. Memory or final prose alone is insufficient. | Category | Multi-step or action systems | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Accountability | Who remains responsible for reviewing actions or resulting clinical decisions. Separate responsibility from technical override access. | Value | Clinical-use/action systems | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |

## Optional template details

These four details remain optional. Spoken output now also has support in Li (2025), p. 8, and delivery channel in Kaur (2026), p. 3. Their selection has not been automatically promoted. Frequency and session duration remain template-derived without a new mapped review observation.

| Detail | Definition |
| --- | --- |
| Spoken output | Produces an audible spoken response. Audio input or text suitable for speech does not establish spoken output. |
| Delivery channel | Website, mobile/desktop app, messaging service, EHR-embedded interface, API or other stated delivery route. |
| Frequency of use | Number of visits/interactions per day, week or another reported interval. |
| Duration of each interaction | Time spent in one session or consultation. Separate it from model response time. |

## Supporting extraction details

These are attributes of the relevant selected field, not extra headline features.

| Detail | Record under | Meaning |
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

## Source restriction and current state

The selected review folder now contains 27 clinical-review candidates plus one historical MAS survey. Twenty-five earlier candidates remain excluded. Other permitted-type context records remain separate. The [review collection](review_collection.md) explains the distinction. Excluded-source observations have been removed from the active [framework evidence](evidence/framework.json). Older snapshots remain in the ignored archive.

Fourteen fields previously had only excluded-source links. Each was independently linked to a retained systematic review or survey after reading the relevant page. Thus no selected field needs removal under the current source audit. This does not mean all fields are common or that all retained reviews have passed quality appraisal.

The [pilot results](pilot_results.md) test the extraction form using provisional original-study examples. Review-type restriction does not turn them into final included studies or PRISMA decisions. The next step is agreeing the working wording and applicability before the original-study search.

The [additional review comparison](pilot_results.md) maps Chen, Kaur and Li to existing questions; Salem has contextual architecture overlap only. No main row was added. The 85-field extraction against all 46 provisional original studies remains unfinished.

All current paper paths are listed in [the grouped library](../papers/README.md). Clinical/other folder membership remains provisional and does not complete the unfinished feature extraction.
