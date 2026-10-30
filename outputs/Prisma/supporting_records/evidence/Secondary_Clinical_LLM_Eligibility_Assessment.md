# Assessment of all 26 secondary clinical LLM reports

**24 core reports included, one related language-model comparator retained separately, and one report held for implementation clarification.** No eight-paper limit was applied.

Secondary clinical LLM applications: empirical clinical documentation, decision support and guideline use; agentic control not required.

Live care, retrospective cases, simulated clinical tasks, clinical output/quality evaluation and empirical clinician-use studies. Clinical-task reporting with students is labeled separately from exam-only or pedagogy-only studies.

Targeted pre-existing feature-test collection; not an exhaustive systematic search for clinical LLM applications.

## Decisions and evidence pages

| Report | Decision | Model/application | Evaluation setting | Evidence pages |
| --- | --- | --- | --- | --- |
| [P003](../../../../papers/non_reviews/secondary_clinical_llm/md/R0117_Balloch_2024_use_of_an_ambient_artificial_intelligence_tool_to_improve_quality_of_clinical_documentation.md) | Include | GPT-4 ambient documentation | Simulated clinical consultations | 1 |
| [P004](../../../../papers/non_reviews/secondary_clinical_llm/md/R0118_Barak_Corren_2024_harnessing_the_power_of_generative_ai_for_clinical_summaries_perspectives_from_emergency_physicians.md) | Include | GPT-4 clinical summaries | Physician mixed-methods clinical-case experiment | 1, 2 |
| [P005](../../../../papers/non_reviews/secondary_clinical_llm/md/R0119_Benary_2023_leveraging_large_language_models_for_decision_support_in_personalized_oncology.md) | Include | Multiple prompted LLMs | Personalized oncology case evaluation | 1 |
| [P008](../../../../papers/non_reviews/secondary_clinical_llm/md/R0120_Bundy_2024_can_the_administrative_loads_of_physicians_be_alleviated_by_ai_facilitated_clinical_documentation.md) | Include | GPT-4 / DAX Copilot | Qualitative evaluation of live clinical documentation | 1, 2 |
| [P018](../../../../papers/non_reviews/secondary_clinical_llm/md/R0121_Gulegen_2026_ai_generated_documentation_of_psychiatric_interviews_a_proof_of_concept_study.md) | Include | GPT-4 psychiatric documentation | Simulated psychiatric interviews | 1, 3 |
| [P025](../../../../papers/non_reviews/secondary_clinical_llm/md/R0123_Heilmeyer_2026_implementation_outcomes_of_ai_documentation_support_in_routine_clinical_practice_a_non_randomized_controlled_trial.md) | Include | QLoRA-tuned clinical LLM | Routine-care documentation evaluation | 1 |
| [P027](../../../../papers/non_reviews/secondary_clinical_llm/md/R0124_Huang_2025_efficiency_and_quality_of_generative_aiassisted_radiograph_reporting.md) | Related LM comparator | OPT-125M language decoder with ViT image encoder | Prospective clinical radiograph reporting | 1, 3 |
| [P029](../../../../papers/non_reviews/secondary_clinical_llm/md/R0125_Ju_2025_generative_ai_based_nursing_diagnosis_and_documentation_recommendation_using_virtual_patient_electronic_nursing_record_data.md) | Include | ChatGPT-4.0 API | Virtual-patient nursing documentation experiment | 3 |
| [P030](../../../../papers/non_reviews/secondary_clinical_llm/md/R0126_Kachhia_2024_a_generative_ai_driven_clinical_decision_support_framework_using_large_language_models.md) | Hold | Claimed GPT-4o implementation not operationally established | Reported CKD classification experiment | 6, 7 |
| [P035](../../../../papers/non_reviews/secondary_clinical_llm/md/R0127_Korom_2025_ai_based_clinical_decision_support_for_primary_care_a_real_world_study.md) | Include | GPT-4o AI Consult | Live primary-care clinical decision support | 1, 6 |
| [P045](../../../../papers/non_reviews/secondary_clinical_llm/md/R0129_Alvaro_de_la_Parra_2026_clinical_documentation_quality_in_routine_care_with_ai_scribe_support_a_largescale_spanish_analysis.md) | Include | LLM-based ambient scribe | Routine-care documentation evaluation | 2, 3 |
| [P048](../../../../papers/non_reviews/secondary_clinical_llm/md/R0131_Palm_2025_assessing_the_quality_of_ai_generated_clinical_notes_validated_evaluation_of_a_large_language_model_ambient_scribe.md) | Include | LLM-based Suki scribe | Clinical-note quality evaluation | 1, 2 |
| [P051](../../../../papers/non_reviews/secondary_clinical_llm/md/R0133_Rahrisch_2026_generative_ai_in_preanesthetic_consultations_effects_on_efficiency_documentation_workload_quality_and_physicianpatient_in.md) | Include | GPT-4-based documentation | Randomized preanesthetic consultation simulation | 1, 2 |
| [P052](../../../../papers/non_reviews/secondary_clinical_llm/md/R0134_Rao_2023_assessing_the_utility_of_chatgpt_throughout_the_entire_clinical_workflow_development_and_usability_study.md) | Include | ChatGPT / GPT-3.5 | Clinical-vignette workflow evaluation | 1 |
| [P055](../../../../papers/non_reviews/secondary_clinical_llm/md/R0135_Sandmann_2024_systematic_analysis_of_chatgpt_google_search_and_llama_2_for_clinical_decision_support_tasks.md) | Include | GPT-3.5, GPT-4 and Llama 2 | Clinical diagnosis, investigation and treatment cases | 1 |
| [P056](../../../../papers/non_reviews/secondary_clinical_llm/md/R0136_Sandmann_2025_benchmark_evaluation_of_deepseek_large_language_models_in_clinical_decision_making.md) | Include | DeepSeek and proprietary LLM comparators | Clinical diagnostic/treatment case evaluation | 1 |
| [P063](../../../../papers/non_reviews/secondary_clinical_llm/md/R0137_Stephan_2024_ai_in_dental_radiologyimproving_the_efficiency_of_reporting_with_chatgpt_comparative_study.md) | Include | ChatGPT radiology reporting | Student-performed clinical reporting experiment | 2 |
| [P064](../../../../papers/non_reviews/secondary_clinical_llm/md/R0138_Tanno_2024_collaboration_between_clinicians_and_visionlanguage_models_in_radiology_report_generation.md) | Include | Flamingo-CXR vision-language model | Expert clinical radiology report evaluation | 2 |
| [P065](../../../../papers/non_reviews/secondary_clinical_llm/md/R0139_Taylor_2026_quality_of_clinical_notes_created_by_ambient_listening_generative_ai_pragmatic_prospective_pilot_study.md) | Include | Clinical generative-language scribe; model not disclosed | Prospective ambulatory-note quality evaluation | 2, 3 |
| [P066](../../../../papers/non_reviews/secondary_clinical_llm/md/R0140_Trejo_Omenaca_2025_leave_as_fast_as_you_can_using_generative_ai_to_automate_and_accelerate_hospital_discharge_reports.md) | Include | Clinical LLM discharge-report workflow | Prototype and hospital deployment evaluation | 1, 6 |
| [P067](../../../../papers/non_reviews/secondary_clinical_llm/md/R0141_FusterCasanovas_2026_evaluating_patient_and_professional_satisfaction_and_documentation_time_reduction_through_ai_driven_automatic_clin.md) | Include | Whisper ASR plus Claude 3.5 Haiku | Completed primary-care note-generation study | 1, 3 |
| [R0189](../../../../papers/non_reviews/secondary_clinical_llm/md/R0132_Park_2026_artificial_intelligence_generated_electronic_medical_record_summarization_in_breast_surgical_oncology.md) | Include | GPT-4o with RAG | Breast surgical oncology summarization evaluation | 1 |
| [R0342](../../../../papers/non_reviews/secondary_clinical_llm/md/R0122_Grolleau_2026_physician_reported_safety_outcomes_of_ai_generated_hospital_course_summaries.md) | Include | Gemini 2.5 Pro summarization workflow | Prospective hospital-course summary evaluation | 1 |
| [R0602](../../../../papers/non_reviews/secondary_clinical_llm/md/R0142_Wang_2025_llm_based_multi_agent_system_for_neuro_ophthalmic_diagnosis_and_personalized_treatment_planning.md) | Include | LLM ensemble with optional CNN branch | Ophthalmic diagnostic evaluation | 1, 2 |
| [R0616](../../../../papers/non_reviews/secondary_clinical_llm/md/R0130_Ong_2025_large_language_model_as_clinical_decision_support_system_augments_medication_safety_in_16_clinical_specialties.md) | Include | Native and RAG LLMs; Claude clinical intervention | Medication-review clinical vignette/crossover evaluation | 2, 3 |
| [R0854](../../../../papers/non_reviews/secondary_clinical_llm/md/R0128_Kresevic_2024_optimization_of_hepatological_clinical_guidelines_interpretation_by_large_language_models_a_retrieval_augmented_generati.md) | Include | GPT-4 Turbo with prompt/RAG configurations | Clinical guideline interpretation evaluation | 1 |

## Reasons and source passages

### P003: Use of an ambient artificial intelligence tool to improve quality of clinical documentation

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 1 (normalized passage):

> erting the transcript into a medical note involves using an LLM (GPT-4 32K) guided by a ‘prompt’ (specifically a standardised note https://doi.org/10.1016/j.fhj.2024.100157 2514-6645/©2024 Published by Elsevier Ltd on behalf of Royal College of Physicians. This is an open access article under the CC BY-NC-ND license ( http

PDF page 1 (normalized passage):

> erience and the com- pletion of clinical documentation. Methods: Outpatient consultations were simulated with actors and clinicians, comparing the AI tool against standard EHR practices. Documentation was assessed by the Sheffield Assessment Instrument for Letters (SAIL). Clinician experience was measured through questionnaires and the NASA Task Load I

### P004: Harnessing the Power of Generative AI for Clinical Summaries: Perspectives From Emergency Physicians

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 2 (normalized passage):

> view Board granted study approval. Creation of ChatGPT Summaries ChatGPT Plus (GPT-4 release May 3, 2023) was used to generate 3 distinct summaries from the resident ’s notes for each clinical scenario. The resident ’s notes were based on notes written in real-time for real patients, that were deidentified and altered ( Appen

PDF page 1 (normalized passage):

> d barriers. Methods: This mixed-methods study was performed with 10 pediatric emergency medicine attending physicians from a single pediatric emergency department. Participants were asked to write a supervisory note for 4 clinical scenarios, with varying levels of complexity, twice without any assistance and twice with the assistance o

### P005: Leveraging Large Language Models for Decision Support in Personalized Oncology

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 1 (normalized passage):

> nced cancer with genetic alterations. Each case was submitted to 4 different LLMs (ChatGPT , Galactica, Perplexity, and BioMedLM) and 1 expert physician to identify personalized treatment options in 2023. Treatment options were masked and presented to a molecular tumor board (MTB), whose members rated the likelihood of a treatmen

PDF page 1 (normalized passage):

> DESIGN, SETTING, AND PARTICIPANTS This diagnostic study examined 10 fictional cases of patients with advanced cancer with genetic alterations. Each case was submitted to 4 different LLMs (ChatGPT , Galactica, Perplexity, and BioMedLM) and 1 expert physician to identify personalized treatment options in 2023. Treatment options were 

### P008: Can the Administrative Loads of Physicians be Alleviated by AI-Facilitated Clinical Documentation?

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 1 (normalized passage):

> e providers by employing Generative Pre-trained Transformer 4 or GPT-4 (OpenAI 2024) to document and transcribe patient-provider interactions in real time. DAXC uses conversational generative AI to automatically and instantaneously draft clinical notes after a patient visit. This qualitative evaluation was a component 

PDF page 2 (normalized passage):

> September 13, 2023, we conducted semi-structured interviews with 12 primary care physicians. Interviewees were selected from among the 116 AH physi - cians recruited to pilot DAXC. The literature on administrative burden among physicians suggests that they are at higher risk of administrative burden-related burnout if they are early-career

### P018: AI-generated documentation of psychiatric interviews: a proof-of-concept study

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 3 (normalized passage):

> as been proven to show human-like accuracy and robustness ( 16). Employing GPT-4, a large language model (17), a medical information filter compresses the pseudonymized transcript by extracting medically relevant information. A streambased approach was employed, in which the transcript is divided into segments of approximately 5

PDF page 1 (normalized passage):

>  tasks and improve ef ficiency in psychiatric practice. Methods: Six simulated psychiatric interviews were transcribed and summarized using an AI model and compared to a gold standard, together with reports written by humans. Reports were decomposed into binary items using a prede fined codebook covering patient information, current complaints, psyc

### P025: Implementation outcomes of AI documentation support in routine clinical practice: A non-randomized controlled trial

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Preserve the inconsistent clinician/date counts already flagged in the original feature test; reconcile before quantitative synthesis.

PDF page 1 (normalized passage):

>  input. The system was based on a Quantized Low-Rank Adaptation (QLoRA) tuned LLM trained on 80,000 institutional records. Primary outcomes included words-per-minute (WPM) rates and the count of required document revisions after checks by the supervising senior physician across 15,615 documents. Intervention group clin

PDF page 1 (normalized passage):

> evisions after checks by the supervising senior physician across 15,615 documents. Intervention group clinicians achieved greater WPM improvements than controls (∆ + 7.2 vs. ∆ + 2.6), while revision frequency decreased within the intervention group (from 1.36 ± 0.14 to 1.26 ± 0.08 per document), with no significant chan

### P027: Efficiency and Quality of Generative AI–Assisted Radiograph Reporting

**Related LM comparator.** The model has an explicitly identified OPT-125M pretrained language decoder. Retain this related clinical language-model comparison separately from the core LLM set.

Record the 125-million-parameter decoder and multimodal architecture explicitly. Do not describe it as a frontier-scale LLM or quietly pool it with the core LLM results; no universal parameter cutoff is being asserted.

PDF page 3 (normalized passage):

> KNEE BILAT STANDING AP RT LAT MERCHANT within 5 wk Text decoder (OPT-125M) Image features Image encoder (ViT-B/16) Clinical data AI model Generated AI report Imaging data Image tiling Current study Comparison study Input image Findings: There is a total knee arthroplasty. The femoral and tibial components are in expected 

PDF page 1 (normalized passage):

> ysignificant pneumothorax. DESIGN, SETTING, AND PARTICIPANTS Thisprospectivecohortstudywasconductedfrom November15,2023,toApril24,2024,atatertiarycareacademichealthsystem.Theassociation betweenuseofthegenerativemodelandradiologistdocumentationefficiencywasevaluatedfor radiographsdocumentedwithmodelassistancecomparedwithabaselinese

### P029: Generative AI-Based Nursing Diagnosis and Documentation Recommendation Using Virtual Patient Electronic Nursing Record Data

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 3 (normalized passage):

>  SmartENR AI version is a cloud-based system that integrates the ChatGPT-4.0 API—a large language model generative AI customized for the South Korean nursing documentation environment. It automatically generates ENRs in various formats, including NANDA, SOAPIE, Focus DAR, and Narrative documentation (Figure 2). ---

PDF page 3 (normalized passage):

> rience. Individual Zoom sessions were conducted with each of the 40 nurse participants rather than group sessions. Each session began with a 5-minute pre-survey, followed by a 10-minute explanation of the ENR system. Participants then proceeded to complete the documentation tasks. Following completion of both documentation methods, a 

### P030: A Generative AI-Driven Clinical Decision Support Framework Using Large Language Models

**Hold.** The report names GPT-4o but does not operationally establish how patient features were supplied to it and how its outputs produced the evaluated classifier predictions.

Generic model architecture and scikit-learn/metamodel training descriptions do not resolve the applied LLM procedure. Obtain an implementation description, prompts/API or inference protocol, code or a supplement before using it as empirical LLM evidence. This is not exclusion for low performance.

PDF page 6 (normalized passage):

> more appropriate for creating reliable classification models. H. Proposed GPT-4o Model The feedforward network is position-wise fully coupled and consists of a multi-head self-attention mechanism each of the two main sub-layers that make up GPT-4's multi-layer design. For tasks like translation, text production, and summarisation that

PDF page 7 (normalized passage):

> rogramming language, and the scikit -learn package was used. The metamodel was trained in Google Colab. As shown in Table I, five assessment metrics were used to evaluate LLM's performance: MCC, F1 -score, recall, accuracy, and precision. The model has 99.17% accuracy, indicating strong overall predictive power. The sensitivity of 99.

### P035: AI-based Clinical Decision Support for Primary Care: A Real-World Study

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 6 (normalized passage):

> r specific needs to easily be substituted in. Penda opted to use GPT-4o as the default model for AI Consult due to its strong few-shot reasoning and low latency. At the time of the study, more performant models like GPT-4.1, o3, and o4-mini were not yet available. While reasoning models offer advantages in terms of nuanced performance on ch

PDF page 1 (normalized passage):

> We conducted a quality improvement study, comparing outcomes for 39,849 patient visits performed by clinicians with or without access to AI Consult across 15 clinics. Visits were rated by independent physicians to identify clinical errors. Clinicians with access to AI Consult made relatively fewer errors: 16% fewer diagnostic errors a

### P045: Clinical documentation quality in routine care with AI scribe support: a large‑scale Spanish analysis

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 3 (normalized passage):

> work. The platform combines speech-recognition technologies with large language model (LLM)-based pro - cessing to transform clinician–patient conversations into structured clinical documentation. Generated drafts are automatically organized according to predefined clinical templates and are made available within the electronic healt

PDF page 2 (normalized passage):

>  between October 2024 and December 2025, encompassing a total of 2,338,466 outpatient consultations across 45 medical and surgical specialties. All data were obtained from institutional databases and processed in anonymized, aggregated form for analysis. Prior to extraction, structured and unstructured data underwent insti

### P048: Assessing the quality of AI-generated clinical notes: validated evaluation of a large language model ambient scribe

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 2 (normalized passage):

> ntent, enabling clinicians to focus on the patient interactions. Suki is an ambient clinical documentation system that summarizes audio-recorded medical interactions into structured clinical notes. This scribing process involves three major steps: (1) integrating with the physician’s electronic health record (EHR) to retrieve information about the patien

PDF page 1 (normalized passage):

> lidated framework to assess document quality. Methods: We pooled 97 de-identified audio recordings of outpatient clinical encounters across general medicine, pediatrics, obstetrics/gynecology, orthopedics, and adult cardiology. For each encounter, clinical notes were generated using both LLM-optimized “Ambient” and blinded physic

### P051: Generative AI in preanesthetic consultations: Effects on efficiency, documentation workload, quality, and physician–patient interaction: A simulation trial

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 2 (normalized passage):

> ribed and processed by a large language model (LLM) based on the GPT-4 architecture. Based on a predefined prompt (provided in the Supplementary Appendix), the system generated a structured medical report, which was made available through a web interface and could be transferred into the clinical information system. The prompt used

PDF page 1 (normalized passage):

> nteraction, documentation quality, and user experience. Methods: Thirty anesthesiologists at University Hospital Zurich each conducted two standardized consultations with the same simulated patient, once using the AI tool Isaac (Saipient AG, Zurich) and once with conventional manual documentation. Case order was randomized. The primary o

### P052: Assessing the Utility of ChatGPT Throughout the Entire Clinical Workflow: Development and Usability Study

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 1 (normalized passage):

> ormance on standardized clinical vignettes. Methods: We inputted all 36 published clinical vignettes from the Merck Sharpe & Dohme (MSD) Clinical Manual into ChatGPT and compared its accuracy on differential diagnoses, diagnostic testing, final diagnosis, and management based on patient age, gender, and case acuity. Accuracy was measured by the pro

PDF page 1 (normalized passage):

>  to assist in the full scope of iterative clinical reasoning via successive prompting, in effect acting as artificial physicians, has not yet been evaluated. Objective: This study aimed to evaluate ChatGPT’s capacity for ongoing clinical decision support via its performance on standardized clinical vignettes. Methods: We inputted 

### P055: Systematic analysis of ChatGPT, Google search and Llama 2 for clinical decision support tasks

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 1 (normalized passage):

> 67-024-46411-8 Systematic analysis of ChatGPT, Google search and Llama 2 for clinical decision support tasks Sarah Sandmann 1, Sarah Riepenhausen 1, Lucas Plagwitz 1 & Julian Varghese 1 It is likely that individuals are turning to Large Language Models (LLMs) to seek health advice, much like searching for diagnoses on Go

PDF page 1 (normalized passage):

>  suggesting initialdiagnosis, examination steps and treatment of 110 medical cases across diverse clinical disciplines. Moreover, two model configurations of the Llama 2 open source LLMs are assessed in a sub-study. For benchmarking the diagnostic task, we conduct a naïve Google search for comparison. Overall, GPT-4 performed best

### P056: Benchmark evaluation of DeepSeek large language models in clinical decision-making

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 1 (normalized passage):

> ogy infrastructure. Here, to demonstrate the clinical utility of DeepSeek-V3 and DeepSeek-R1, we benchmarked their performance on clinical decision support tasks against proprietary LLMs, including GPT-4o and Gemini-2.0 Flash Thinking Experimental. Using 125 patient cases with sufficient statistical power, covering a broad r

PDF page 1 (normalized passage):

> cluding GPT-4o and Gemini-2.0 Flash Thinking Experimental. Using 125 patient cases with sufficient statistical power, covering a broad range of frequent and rare diseases, we found that DeepSeek models perform equally well and in some cases better than proprietary LLMs. Our study demonstrates that open-source LLMs can provide a sc

### P063: AI in Dental Radiology—Improving the Efficiency of Reporting With ChatGPT: Comparative Study

**Include.** The evaluated output is clinical radiology reporting using ChatGPT, rather than licensing/exam question accuracy. Include under the secondary scope's simulated clinical-task evaluations.

Label the student setting explicitly; do not infer clinician deployment, learning benefit or patient outcomes.

PDF page 2 (normalized passage):

> rating radiology reports manually or assisted by ChatGPT using a standardized prompt derived from a diagnostic checklist. Results: Reports generated by ChatGPT showed a high degree of textual similarity to reference reports; however, they often lacked critical diagnostic information typically included in reports authored by students. Despite this, the AI-generated rep

PDF page 2 (normalized passage):

> h those manually created by dental students. Methods: A total of 100 dental students were tasked with analyzing panoramic radiographs and generating radiology reports manually or assisted by ChatGPT using a standardized prompt derived from a diagnostic checklist. Results: Reports generated by ChatGPT showed a high degree of textual 

### P064: Collaboration between clinicians and vision–language models in radiology report generation

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 2 (normalized passage):

> cians working together to improve clinical accuracy. Results The Flamingo-CXR report generation model is developed by fine-tuning the Flamingo vision–language foundation model8 on the task of generating a radiology report for a chest X-ray (CXR), using training data from two large deidentified datasets of CXR images and the corresponding radiology r

PDF page 2 (normalized passage):

> Results The Flamingo-CXR report generation model is developed by fine-tuning the Flamingo vision–language foundation model8 on the task of generating a radiology report for a chest X-ray (CXR), using training data from two large deidentified datasets of CXR images and the corresponding radiology reports: (1) the MIMIC-CXR dataset27, whic

### P065: Quality of Clinical Notes Created by Ambient Listening Generative AI: Pragmatic Prospective Pilot Study

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

The report evaluates a clinical generative-language scribe in an LLM-validation context, but does not identify the underlying model. Record model/provider/version as Not established rather than guessing.

PDF page 3 (normalized passage):

> 7], and more broadly, there is a need for rigorous validation of large language models in clinical practice [ 8]. Real-world validation of generative AI is essential to avoiding patient harm [4], but efficient assessment tools that capture the most critical errors are not yet widely available. Therefore, as part of a quality improvement pilot program usin

PDF page 2 (normalized passage):

> e visits. Methods: During a 2-month pilot (July to August 2024), 31 physicians across multiple specialties used an ambient listening AI scribe to assist with the creation of 7545 clinic notes. A novel survey instrument was developed to assess note quality, focusing on 4 error types: accidental inclusions, accidental omissions,

### P066: Leave as Fast as You Can: Using Generative AI to Automate and Accelerate Hospital Discharge Reports

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

The agentic-only criterion was not established, but the empirical clinical LLM documentation application fits this secondary scope. Preserve existing feature findings.

PDF page 6 (normalized passage):

> s were evaluated during this phase (at the date of autumn 2024): Gemini Pro 1.5 (Google, Mountain View, CA, USA), Claude 3.5 Sonnet (Antropic, San Francisco, CA, USA), GPT-4o (OpenAI, San Francisco, CA, USA), Mistral (Mistral, Paris, France), and Llama 3.1 (Meta, Meno Park, CA, USA). Model selection was integrated into the expl

PDF page 1 (normalized passage):

> bedded in the hospital’s electronic health record. In the pilot, 47 HDRs were Computers 2025, 14, 210 https://doi.org/10.3390/computers14060210 ---

### P067: Evaluating Patient and Professional Satisfaction and Documentation Time Reduction Through AI-Driven Automatic Clinical Note Generation in Primary Care: Proof-of-Concept Study

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Use the completed Fuster-Casanovas 2026 study in the PDF body (10.2196/80549), despite older protocol metadata in the filename/frontmatter.

PDF page 3 (normalized passage):

> self-hosted), and note structuring was performed using Anthropic Claude 3.5 Haiku (claude-3‐5-haiku-20241022) via Amazon Bedrock with EU-based cross-region inference. Prompt templates and output constraints were defined prior to study initiation based on clinician feedback and internal real-world consultation examples and remaine

PDF page 1 (normalized passage):

> : A proof of concept of a multicenter study was carried out with alternating assignment of consultations to the intervention group (use of an AI assistant that automatically generates consultation notes) or control group (usual clinical JMIR AI Fuster-Casanovas et al https://ai.jmir.org/2026/1/e80549 JMIR AI 2026 | vol. 5 | e80549 | p. 1 (page number n

### R0189: Artificial Intelligence-Generated Electronic Medical Record Summarization in Breast Surgical Oncology.

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 1 (normalized passage):

> uate the impact of a RetrievalAugmented Generation (RAG)-enabled GPT-4o summarization agent on clinical workflows and quality of outside-record summaries in breast surgical oncology. Methods Initial performance evaluation of a GPT-4o/RAG agent to generate summaries of oncologic reports in 50 charts followed by a prospec

PDF page 1 (normalized passage):

> a GPT-4o/RAG agent to generate summaries of oncologic reports in 50 charts followed by a prospective pilot test of sequential cases, with each AI summary evaluated using a modified Provider Documentation Summarization Quality Instrument (PDSQI-9; 1–5 Likert scale), including dichotomized ratings (low [1–3], high [4, 5]), b

### R0342: Physician-Reported Safety Outcomes of AI-Generated Hospital Course Summaries

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

The agentic-only criterion was not established, but the empirical clinical LLM documentation application fits this secondary scope. Preserve existing feature findings.

PDF page 1 (normalized passage):

> mApril9toJuly31,2025. INTERVENTION AcustomagenticLLMworkflowusingGemini2.5Progenerateddrafthospital coursesummariesnightlyusingpatienthistoryandphysicalanddailyprogressnotes.Draftswere securelyemailedtophysiciansdailyforreviewandoptionaluse. MAIN OUTCOMES AND MEASURES Theprimaryoutcomewasphysician-reportedpotentialfor andseve

PDF page 1 (normalized passage):

> nicaldeployment. DESIGN, SETTING, AND PARTICIPANTS Thissingle-armprospectivepilotqualityimprovement studyencompassedhospitaldischargesat1academicinpatientmedicineunitfromAugust1to October11,2025,withbaselinecomparisonsdrawnfromApril9toJuly31,2025. INTERVENTION AcustomagenticLLMworkflowusingGemini2.5Progenerateddrafthospital cours

### R0602: LLM-based multi-agent system for neuro-ophthalmic diagnosis and personalized treatment planning.

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Extract the evaluated ophthalmic diagnostic ensemble only. The treatment interface and downstream neuro-ophthalmic pathways are not validated clinical endpoints.

PDF page 1 (normalized passage):

> normalized by an Information Collection Agent. A Diagnosis Agent ensemblesmultipleLLMsand,whenavailable,aCNNimagebranch;outputsare aggregated with an uncertainty-aware fusion. Results: Across a curated ophthalmic corpus, the multi-agent framework improvesrobustnessoversingle-modelbaselinesandproducesmulti-candidate distributions suita

PDF page 2 (normalized passage):

> built upon ophthalmic inputs—without changingourexperiments,whichremainsolelyophthalmic. 2.1 Task decomposition in medical scenarios A core strategy in multi-agent systems is task decomposition: specializedagentstacklesubtasks(evidenceretrieval,classification, and decision aggregation) and exchange intermediate outputs. Pandeyetal.demo

### R0616: Large language model as clinical decision support system augments medication safety in 16 clinical specialties

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 3 (normalized passage):

> re 1. Of the native models, Gemini Flash scored the lowest while Claude 3.5 Sonnet performed the best on Table 1. Demographics of patient case vignettes Variable Case vignette subjects, no. (%), (N = 40) Age, median (interquartile range, IQR) [range], years 65.5 (58.5, 72), [17–86] Gender Female 15 (37.5) Male 25 (62.5) Admitting 

PDF page 2 (normalized passage):

> oss-over, open-label study involving 91 error scenarios based on 40 clinical vignettes across 16 medical and surgical specialties. We developed and validated five LLM models using a retrieval-augmented generation framework. The best-performing model evaluated three different implementation strategies: LLM-based clinical decision suppo

### R0854: Optimization of hepatological clinical guidelines interpretation by large language models: a retrieval augmented generation-based framework

**Include.** The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.

Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.

PDF page 1 (normalized passage):

> onic Hepatitis C Virus infection management. Utilizing OpenAI ’s GPT-4 Turbo model, we developed a customized LLM framework that incorporates retrieval augmented generation (RAG) and prompt engineering. Our framework involved guideline conversion into the best-structured format that can be ef ficiently processed by LLMs to p

PDF page 1 (normalized passage):

> iently processed by LLMs to provide the most accurate output. An ablation study was conducted to evaluate the impact of different formatting and learning strategies on the LLM ’s answer generation accuracy. The baseline GPT-4 Turbo model’s performance was compared against five experimental setups with increasing levels of compl

[Group and extraction guide](../../../../papers/non_reviews/secondary_clinical_llm/README.md) - [Structured assessment](Secondary_Clinical_LLM_Eligibility_Assessment.json)
