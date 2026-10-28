# Clinical LLM and agent feature framework

**Current working selection: 75 main features in nine dimensions, plus 12 paper-information fields.**

The 46-paper pilot moved eight sparse fields to optional and folded two duplicate rows into task/workflow descriptions. Twelve optional fields remain available, including the four previously optional details. The original 89 stable feature records and review references are preserved in the structured data.

Dimensions group similar features. A feature can be a question with an actual answer, a clinical task/input option, or a measured outcome. It is not a capability that every paper must have.

## How to use it

- Ask the 23 standard questions across papers; use the 52 conditional fields where relevant.
- Record the actual value and source page. For outcomes, record the measure and result; evaluated does not mean improved.
- Keep unclear reporting separate from explicit absence. Most unconfirmed cells still need checking; they are not X marks.
- Agent and documentation sections use the relevant papers, not all 46 as universal requirements.
- Framework provenance still uses only systematic reviews, meta-analyses and surveys.

See [pilot results](pilot_results.md) for every feature count and decision. The [structured audit](evidence/clinical_feature_test.json) preserves source values, pages, corrections and unresolved cells.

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

## Main comparison features

### Clinical purpose and users

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| Clinical specialty | Medical specialty or condition addressed. | Standard | 46 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Care setting | Intended or observed clinic, hospital, emergency, home or other setting. State when it is only simulated. | Standard | 41 | [Patel, p. 4](../papers/reviews/selected/md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Intended users | Who operates or directly uses the system, such as clinicians, nurses or patients. | Standard | 42 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Patient population | Patients or case subjects represented, including age, condition and selection criteria. Label synthetic cases clearly. | Standard | 42 | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Diagnosis or assessment | Assesses symptoms, triage urgency, disease status or a possible diagnosis. Name the task. | Conditional | 28 | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Treatment planning | Recommends or compares clinical treatments. Recommendations do not establish treatment execution. | Conditional | 16 | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Medication safety | Checks medicines, dosing, interactions or prescribing problems. | Conditional | 6 | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Clinical documentation | Creates, summarizes or structures notes, reports or handovers for clinical work. | Conditional | 20 | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Patient education or communication | Explains health information or care instructions to patients or supports patient-clinician communication. | Conditional | 2 | [Artsi, p. 3](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |
| Follow-up or monitoring | Supports repeated assessment or follow-up. Distinguish real follow-up from a simulated sequence. | Conditional | 1 | [Artsi, p. 5](../papers/reviews/selected/md/Artsi_2025_Large_language_models_in_real-world_clinical.md) |

### Clinical input data

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| Free-text input | Accepts patient messages, case narratives, notes or other unstructured clinical text. | Conditional | 43 | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Structured patient data | Uses organized patient fields, tables, codes or measurements. EHR provenance alone does not establish a structured format. | Conditional | 12 | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Medical images | Uses actual clinical images. Text descriptions of images do not count as image input. | Conditional | 7 | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Physiological signals | Uses ECG, waveforms, wearable streams or other clinical time-series signals. | Conditional | 1 | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Audio input | Accepts recorded or live speech/audio. Describe capture/transcription; distinguish speech from written transcripts. | Conditional | 8 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Genetic data | Uses patient genetic variants or genomic test results for a clinical task. Separate biomedical discovery. | Conditional | 3 | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Source of data or cases | Name datasets, institutions and case sources. Record real/synthetic data, country and institutional scope where reported. | Standard | 44 | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Tested languages | Languages actually processed or tested by the system; separate from the publication language. | Standard | 8 | [Shool, p. 3](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |

### Outputs and interaction

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| Text response | Produces natural-language answers or recommendations. A generated note can also count here. | Conditional | 43 | [Tian, p. 4](../papers/reviews/selected/md/Tian_2026_Large_Language_Models_in_Colorectal_Cancer.md) |
| Clinical document output | Produces a clinical note, report, summary, discharge document or handover. Record the document type. | Conditional | 23 | [Tian, p. 4](../papers/reviews/selected/md/Tian_2026_Large_Language_Models_in_Colorectal_Cancer.md) |
| Structured output | Produces explicitly organized fields, labels, tables or a structured response format. Describe the format. | Conditional | 14 | [Tian, p. 4](../papers/reviews/selected/md/Tian_2026_Large_Language_Models_in_Colorectal_Cancer.md) |
| Dialogue format | Single response, multi-turn conversation, clarifying questions or another stated interaction format. | Conditional | 6 | [Xu, p. 6](../papers/reviews/selected/md/R04_Xu_2026.md) |

### LLM model and knowledge

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| Model or product name and version | Name the clinical product and underlying model/version separately when available. | Standard | 43 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Model openness | Record proprietary access, open weights or another explicitly stated access arrangement. | Standard | 9 | [Patel, p. 4](../papers/reviews/selected/md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Prompt instructions and examples | Instructions, role prompts, templates or example answers supplied to the model. | Standard | 32 | [Ghnemat, p. 14](../papers/reviews/selected/md/Ghnemat_2026_Large_language_models_for_clinical_artificial.md) |
| Model training or fine-tuning | Additional training performed for this application; distinguish it from prompting or retrieval. | Conditional | 4 | [Patel, p. 4](../papers/reviews/selected/md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Retrieval of external information | Looks up external information during answering or reasoning. Preserve differences between tested arms. | Conditional | 13 | [Patel, p. 4](../papers/reviews/selected/md/Patel_2026_Fine-Tuning_Retrieval-Augmented_Generation_and_Hybrid_Adaptation.md) |
| Knowledge sources | Guidelines, literature, drug databases or other sources used. Record sources even when access is not dynamic retrieval. | Conditional | 17 | [Mugambiwa, p. 2](../papers/reviews/selected/md/Mugambiwa_2026_Multi-Agent_Retrieval_Augmented_Generation_for_Clinical.md) |

### System and agent design

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| System structure | Standalone model, fixed pipeline, single agent, agent team or hybrid. Classify actual behavior rather than the title alone. | Standard | 46 | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Agent framework | Named orchestration framework or custom implementation. Framework availability does not prove each capability was used. | Conditional | 7 | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |
| Number of agents | Record the number of software agents in each tested configuration, including a single-agent configuration. Separate agents from tools, human assessors and comparison models. | Conditional | 15 | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |
| Agent roles and assigned tasks | Record responsibilities of the agent or each team member. Distinguish software roles from clinical users, patient actors and human evaluators. | Conditional | 20 | [Mugambiwa, p. 2](../papers/reviews/selected/md/Mugambiwa_2026_Multi-Agent_Retrieval_Augmented_Generation_for_Clinical.md) |
| How agents work together | Communication, handoffs, disagreement resolution or agreement between agents. | Conditional | 18 | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |
| Actions and required approval | List what the system may do, whether actions are suggested or executed, and where human approval is required. Do not infer independence from the word agent. | Conditional | 13 | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Task steps and planning | Record the sequence of steps and who chooses the next step. Classify fixed sequence, model-selected/adaptive steps, or mixed. Multi-step processing alone does not establish adaptive planning. | Conditional | 23 | [Prakash, p. 8](../papers/reviews/selected/md/Prakash_2026_A_Systematic_Review_of_Agentic_AI.md) |
| Memory and how long it lasts | Record information retained during one case, stored for later use, or carried across patient visits, plus its storage and duration. Retrieved general literature alone does not establish retained patient state. | Conditional | 14 | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Use of external tools | Tools actually invoked, including preprocessing or clinical functions. Record whether selection is fixed or model-directed. | Conditional | 11 | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Specialist clinical tools | Clinical calculators, image models or other domain-specific tools used. Several models do not automatically form an agent team. | Conditional | 6 | [Xu, p. 14](../papers/reviews/selected/md/R04_Xu_2026.md) |
| Correction during system use | Record whether the running system revises an answer or action after tool results, agent criticism or user feedback. Separate this from developers changing prompts between experiments; repeated generation without feedback is not correction. | Conditional | 14 | [Prakash, p. 8](../papers/reviews/selected/md/Prakash_2026_A_Systematic_Review_of_Agentic_AI.md) |

### Clinical integration and use

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| Reading or changing patient records | Record system searches, reads, writes or updates to a record store, and whether access is offline, simulated or live. Merely supplying exported patient records as model input belongs under data source; it does not establish interactive record access. | Conditional | 5 | [Gridach, p. 9](../papers/reviews/selected/md/Gridach_2026_Agentic_AI_in_Healthcare_Opportunities_Challenges.md) |
| Integration with the clinical record system | Record an implemented technical connection to the EHR used for care. Distinguish research/sandbox connections, live clinical connections, manual transfer and proposed integration. An EHR-derived dataset alone does not establish integration. | Conditional | 9 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Fit with clinical work | Where the system enters clinical work and how staff tasks or handoffs change. State proposed versus observed use. | Standard | 17 | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Encounter type | Initial visit, follow-up, inpatient review, remote consultation or other encounter type. | Conditional | 8 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Consent for system use or recording | Record patient consent for using the application or recording encounters. State the activity covered and consent process. Research participation consent or an ethics waiver alone does not establish application-use or recording consent. | Conditional | 2 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Duration of use | Length of exposure or deployment, such as weeks of observed use. Not model runtime or merely the follow-up assessment window. | Conditional | 6 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Use and adoption | Uptake, engagement, continuing use or abandonment by intended users. | Conditional | 5 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Implementation barriers | Practical limitations or obstacles to clinical implementation, with observed findings separated from discussion. | Standard | 9 | [Hao, p. 12](../papers/reviews/selected/md/Hao_2025_Large_language_model_integrations_in_cancer.md) |

### Study and evaluation design

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| Study design | Authors' design, such as benchmark, retrospective study, simulation, prospective study or trial. | Standard | 46 | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Evaluation sample | Number and unit: patients, cases, encounters, users, questions or outputs. Keep different units separate. | Standard | 44 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Where and how testing occurred | Record offline benchmark, simulated encounter/workflow, retrospective clinical-data assessment, prospective silent use, or use during patient care. These describe testing conditions; record the methodological study design separately. | Standard | 46 | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Comparison condition | Other models, usual care, clinicians or another comparator. | Standard | 36 | [Chen, p. 10](../papers/reviews/selected/md/Chen_2026_LLM-assisted_systematic_review_of_large_language.md) |
| Reference standard | How expected correct answers or clinical judgments were established. | Standard | 34 | [Shool, p. 3](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Evaluation method | Automatic scores, expert review, user testing, clinical endpoints or other methods. Record assessors and blinding where reported. | Standard | 45 | [Biswas, p. 8](../papers/reviews/selected/md/Biswas_2026_Agentic_AI_and_Multi-Agent_Collaboration_in.md) |
| Testing on new data or at another site | Record testing on data or sites independent of application development, specifying the separation. Distinguish held-out data from a new institution or external clinical cohort. Independent assessors alone do not establish independent-data testing; record them under evaluation method. | Standard | 5 | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |

### Evaluation outcomes

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| Correctness | Whether answers or predictions match the reference. Preserve the actual metric and denominator. | Conditional | 39 | [Filali Ansary, p. 2](../papers/reviews/selected/md/FilaliAnsary_2025_Clinical_decision_support_using_large_language.md) |
| Clinical suitability | Whether the recommendation is appropriate for the particular clinical situation. | Conditional | 11 | [Shool, p. 8](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Completeness | Required information or actions included without important omissions. | Conditional | 17 | [Shool, p. 7](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Consistency of generated answers | Record consistency only when assessed, with subtype: stability across repeated runs/changed conditions, or coherence and lack of contradictions within an answer or note. Keep subtype, metric and result separate; a result for one subtype does not establish the other. | Conditional | 7 | [Shool, p. 6](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Reasoning quality | Quality of reasoning as actually assessed. Displayed reasoning alone does not establish quality or faithfulness. | Conditional | 4 | [Shool, p. 7](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Readability | Clarity or reading level. This does not establish actual patient understanding. | Conditional | 7 | [Shool, p. 7](../papers/reviews/selected/md/Shool_2025_A_systematic_review_of_large_language.md) |
| Correct use of tools | Correct tool choice, arguments and execution; separate from the final answer. | Conditional | 3 | [Xu, p. 27](../papers/reviews/selected/md/R04_Xu_2026.md) |
| Task completion | Whether the execution reaches the intended end state, separately from answer correctness. | Conditional | 2 | [Xu, p. 27](../papers/reviews/selected/md/R04_Xu_2026.md) |
| Clinician time and workload | Measured staff time or workload. A claim of convenience or a task time limit is not a workload result. | Conditional | 10 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Usability | Ease of using the system assessed by a stated method. Keep it separate from satisfaction. | Conditional | 3 | [Bracken, p. 3](../papers/reviews/selected/md/Bracken_2025_Artificial_Intelligence_AI__Powered_Documentation.md) |
| User experience | Clinician or other user experience and satisfaction, identifying the respondent. | Conditional | 10 | [Hassan, p. 3](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| System response time | Measured runtime or latency; separate from session length and clinician time saved. | Conditional | 7 | [Gorenshtein, p. 8](../papers/reviews/selected/md/Gorenshtein_2025_AI_Agents_in_Clinical_Medicine_A.md) |

### Safety and oversight

| Feature | Brief definition | Use | Confirmed / 46 | Permitted review source |
| --- | --- | --- | ---: | --- |
| Human review and control | Who can review, approve, stop or override system actions, and when. Evaluators are not automatically operational approvers. | Standard | 12 | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Stopping or asking for clinical help | Record clinical abstention, requests for missing clinical information or escalation to a clinician, including the trigger. Stopping an agent discussion to save compute alone is not clinical escalation. | Conditional | 2 | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Safety checks and observed errors | Record implemented safeguards, evaluated unsafe outputs/errors and proposed safeguards as separate subfields. State test conditions and denominators; a recommendation alone does not establish an implemented check. | Standard | 16 | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Failure recovery | Fallback, rollback or safe behavior after an error; researcher restarts are not necessarily built-in recovery. | Conditional | 6 | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |
| Privacy | Protection and handling of confidential patient information. Research de-identification is not complete deployment privacy validation. | Standard | 19 | [Xu, p. 28](../papers/reviews/selected/md/R04_Xu_2026.md) |
| Fairness and access | Record assessed differences or mitigation relating to patient groups, language or access, identifying the groups and measures. Demographic tables or cognitive-bias experiments alone do not establish fairness evaluation. | Standard | 5 | [Hassan, p. 4](../papers/reviews/selected/md/Hassan_2025_Clinical_Implementation_of_Artificial_Intelligence_Scribes.md) |
| Links to supporting evidence | Whether claims/actions can be linked to identifiable sources and whether those links were checked. | Conditional | 11 | [Yao, p. 4](../papers/reviews/selected/md/Yao_2026_LLM-Based_Multi-Agent_Systems_for_Clinical_Workflows.md) |
| How decisions are explained | Explanation mechanism and any assessment. Citations alone do not demonstrate faithful explanations. | Conditional | 7 | [Prakash, p. 8](../papers/reviews/selected/md/Prakash_2026_A_Systematic_Review_of_Agentic_AI.md) |
| Record of actions | Retained tool calls, decisions or handoffs that allow execution to be reconstructed. Memory or final prose alone is insufficient. | Conditional | 10 | [Muqoddam, p. 12](../papers/reviews/selected/md/Muqoddam_2026_Governing_Agentic_AI_in_Healthcare_A.md) |

## Optional fields

These leave the routine comparison form; preserve them when a paper reports useful evidence. The eight moved fields received a targeted 46-paper recheck and remain optional. Low confirmed counts are not proof that the feature is absent from the other papers.

| Feature | Confirmed / 46 | Decision |
| --- | ---: | --- |
| Spoken output | 0 | Keep optional |
| Delivery channel | 5 | Keep optional |
| Code execution | 1 | Keep optional after recheck |
| Frequency of use | 2 | Keep optional |
| Duration of each interaction | 2 | Keep optional |
| Communication quality | 4 | Keep optional after recheck |
| Patient experience | 1 | Keep optional after recheck |
| Patient health outcomes | 1 | Keep optional after recheck |
| Clinician wellbeing | 2 | Keep optional after recheck |
| Cost | 5 | Keep optional after recheck |
| Security | 2 | Keep optional after recheck |
| Accountability | 5 | Keep optional after recheck |

## Details folded into existing questions

| Former standalone field | Where to record it |
| --- | --- |
| Other clinical task | Clinical-purpose/task description; name any additional task. |
| Stages of care covered | Fit with clinical work; list connected stages explicitly. |
