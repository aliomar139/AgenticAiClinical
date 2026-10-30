---
title: "From Passive to Proactive: A Hierarchical Multi-Agent Framework for Automated Medical Pre-Consultation"
first_author: "Yu"
year: 2025
doi: "nan"
study_type: "Original Study / Framework / Evaluation"
source_pdf: "../pdf/R0114_Yu_2025_from_passive_to_proactive_a_hierarchical_multi_agent_framework_for_automated_medical_pre_consultation.pdf"
total_pages: 25
---

# From Passive to Proactive: A Hierarchical Multi-Agent Framework for Automated Medical Pre-Consultation

**Authors/First Author:** Yu  
**Year:** 2025  
**Study Type:** Original Study / Framework / Evaluation  
**DOI / Identifier:** nan  
**Source PDF:** [R0114_Yu_2025_from_passive_to_proactive_a_hierarchical_multi_agent_framework_for_automated_medical_pre_consultation.pdf](../pdf/R0114_Yu_2025_from_passive_to_proactive_a_hierarchical_multi_agent_framework_for_automated_medical_pre_consultation.pdf)

---


<!-- Page 1 -->

From Passive to Proactive: A Hierarchical Multi-Agent Framework for Automated Medical Pre-Consultation ChengZhang Yu1†, YingRu He 1†, Hongyan Cheng 1, Nuo Cheng 1, Zhixing Liu 2, Dongxu Mu 1, Zhangrui Shen 1, Yang Gao 1, Zhanpeng Jin 1* 1South China University of Technology, China. 2The Third Affiliated Hospital of Sun Yat-sen University, China. *Corresponding author(s). E-mail(s): zjin@scut.edu.cn; †These authors contributed equally to this work.


### Abstract


Background:Global healthcare systems face critical challenges from increasing patient volumes and limited consultation times, with primary care visits averaging under 5 minutes in many countries. Pre-consultation processes— encompassing triage and structured history-taking—offer potential solutions but remain limited by passive interaction paradigms and context management challenges in existing AI systems. Objective:This study introduces a hierarchical multi-agent framework that transforms passive medical AI systems into proactive inquiry agents through autonomous task orchestration, addressing the limitations of current preconsultation technologies.


### Methods:We developed an eight-agent architecture with centralized control


mechanisms for dynamic medical consultation. The framework decomposes preconsultation into four primary tasks: Triage (T 1), History of Present Illness collection (T 2), Past History collection (T 3), and Chief Complaint generation (T4), withT 1–T3 further divided into 13 domain-specific subtasks. A Controller agent coordinates specialized agents through dynamic completion assessment, adaptive prompt generation, and hierarchical task management. The system was evaluated on 1,372 de-identified electronic health records a Chinese medical platform, with performance assessed across multiple foundation models (GPTOSS 20B, Qwen3-8B, Phi4-14B). Clinical quality was independently rated by 18 licensed physicians using standardized criteria. arXiv:2511.01445v2  [cs.AI]  2 Mar 2026

---

<!-- Page 2 -->


### Results:The framework achieved 87.0% accuracy for primary department triage


and 80.5% for secondary department classification. Task completion rates reached 98.2% using agent-driven scheduling versus 93.1% with sequential processing. Physician evaluation (n=18) yielded mean scores of 4.56 for Chief Complaints, 4.48 for History of Present Illness, and 4.69 for Past History on a 5-point scale, with low inter-rater variability (SD<0.23). The system demonstrated robust cross-model generalizability without task-specific fine-tuning.


### Conclusions:The hierarchical multi-agent framework demonstrates feasibility


in transforming passive pre-consultation systems into proactive, physician-like inquiry agents. The model-agnostic architecture supports flexible deployment while maintaining clinical quality standards. While validation on Chineselanguage records limits immediate generalizability, these findings suggest a promising pathway for enhancing pre-consultation efficiency. Further prospective validation with real patient interactions is warranted. Keywords:Hierarchical multi-agent systems, Medical pre-consultation, Autonomous task orchestration, Large language models


### 1 Introduction


The global healthcare system faces a critical challenge: consultation times are often insufficient for comprehensive patient assessment. Systematic reviews across 67 countries reveal that primary care visits last 5 minutes or less in nations representing half the world’s population [1], with some regions documenting consultations as brief as 4.3 minutes [2]. These temporal constraints not only elevate physician burnout but fundamentally compromise diagnostic quality and patient safety [3, 4]. Preconsultation—defined as the systematic process of guiding patients toward appropriate departments (triage) and collecting essential medical history prior to the formal encounter—has emerged as a vital workflow innovation to alleviate these systemic pressures [5, 6]. Recent advances in large language models (LLMs) have catalyzed the development of conversational AI for automated patient information collection [7, 8]. Early systems primarily utilized rule-based dialogue trees or retrieval-augmented mechanisms to improve response adaptability [9]. More recently, the field has shifted toward collaborative multi-agent architectures to handle complex clinical tasks, with frameworks demonstrating capabilities in on-demand task decomposition [10] and modular coordination among specialized agents [11, 12]. However, existing approaches exhibit a fundamental limitation: they predominantly employpassive interaction paradigms that respond to patient inputs rather than proactively guiding structured inquiry. This reactive design fails to replicate physician-directed questioning—a cornerstone of diagnostic quality where clinicians systematically explore symptoms, assess severity, and rule out differential diagnoses through deliberate inquiry sequences [13]. Furthermore, even sophisticated multi-agent architectures struggle with extended medical dialogues, experiencing up to 39% performance degradation due to context window

---

<!-- Page 3 -->

limitations and the ”loss-in-middle” phenomenon [14]—a critical deficiency given that comprehensive medical evaluations typically require 10–20 conversational exchanges. We hypothesized that a hierarchical multi-agent framework with autonomous task orchestration, building upon decentralized coordination principles [15], could transform passive medical AI systems into proactive inquiry agents capable of physician-like structured questioning. To test this hypothesis, we pursued three primary objectives: (i) to design and implement a hierarchical multi-agent framework incorporating dynamic subtask completion assessment and adaptive prompt generation for preconsultation; (ii) to formalize the pre-consultation workflow into structured primary tasks—Triage (T1), History of Present Illness (HPI) collection (T2), Past History (PH) collection (T 3), and Chief Complaint (CC) generation (T 4)—with domain-specific subtask decomposition; and (iii) to evaluate the framework’s performance in triage accuracy, task completion. To achieve these objectives, we developed a hierarchical multi-agent framework coordinating eight specialized agents through a central Controller. The framework introduces three core innovations addressing the identified limitations: (1)dynamic subtask completion assessmentenabling a Monitor agent to evaluate information gathering progress across 13 predefined medical domains using clinically-informed criteria; (2)adaptive prompt generationwhere a Prompter agent synthesizes patient responses with accumulated context to formulate targeted, proactive follow-up questions; and (3)hierarchical task managementwhere a Controller agent balances macroscopic diagnostic progression with microscopic symptom detail collection through priority-based orchestration. This architecture maintains contextual coherence across extended dialogues while ensuring an assertive inquiry style. We evaluated the framework using 1,372 validated medical records, assessing triage accuracy, crossmodel generalizability, and physician-rated documentation quality to ensure clinical utility.


### 2 Methods


This study presents the development and evaluation of a hierarchical multi-agent framework for automated pre-consultation in healthcare settings. The methodology encompasses dataset construction, system architecture design, and evaluation procedures.


### 2.1 Study Setting and Dataset Construction



### 2.1.1 Data Sources


We constructed a comprehensive dataset for medical triage classification by collecting Electronic Health Records (EHRs) from iiyi.com 1, a well-established public medical platform with over 20 years of operational history in China. This platform serves as a large-scale online forum for sharing de-identified electronic medical records contributed by users from diverse hospitals across different regions. The platform maintains strict 1https://bingli.iiyi.com/

---

<!-- Page 4 -->

privacy standards by applying proper de-identification processes to all shared EHR data, ensuring complete protection of patient privacy information. Using systematic web crawling techniques, we initially collected 8,172 electronic health records from the platform. To ensure temporal relevance and reflect current medical practices, all collected records were sourced exclusively from the past five years, guaranteeing that our dataset captures contemporary medical terminology, treatment approaches, and diagnostic patterns.


### 2.1.2 Data Processing and Quality Assurance


We implemented a rigorous two-stage data processing pipeline to ensure high-quality annotations and eliminate inconsistencies. The first stage involved comprehensive quality filtering where we systematically examined all essential fields including History of Present Illness (HPI), Past History (PH), and Chief Complaint (CC). Records were excluded if they met any of the following criteria: (1) empty or missing fields, (2) obvious data entry errors, (3) abnormally short HPI descriptions, or (4) excessive similarity between HPI and PH content indicating potential data duplication. This filtering process reduced our initial collection from 8,172 to 2,263 records. The second stage employed a hybrid validation approach combining automated prediction with expert medical review. We first applied our triage prediction model to each remaining record using HPI, PH, and CC information as input features. Records where the predicted department assignment matched the original ground truth were automatically validated and retained. For cases where automated prediction disagreed with the original triage decision, qualified medical professionals conducted thorough manual verification to ensure accuracy and reliability of ground truth labels. Our final curated dataset comprises 1,372 validated medical records organized in a hierarchical structure reflecting real-world medical triage systems. The dataset encompasses 9 primary medical departments and 35 secondary sub-specialties, providing comprehensive coverage for both coarse-grained and fine-grained classification tasks. Figure 1 illustrates the distribution of cases across primary medical departments. 2.2 The Hierarchical Multi-Agent Framework


### 2.2.1 Task Formalization


We formalize the pre-consultation processTas comprising two stages: Triage and History Taking. Given its large volume of information, heterogeneity of content, and the requirement for structuring doctor–patient communication, History Taking is further organized into three modules: Chief Complaint (CC), History of Present Illness (HPI), and Past History (PH) [13]. The pre-consultation process is modeled as a hierarchical optimization structure comprising four main task groups: T={T 1, T2, T3, T4}(1) T1 ={t 11, t12}(2)

---

<!-- Page 5 -->

Fig. 1: Distribution of clinical departments in our dataset. The chart shows the proportional representation of primary medical specialties, with Internal Medicine comprising the largest share (38.4%) and Ophthalmology the smallest (0.3%). T2 ={t 21, t22, . . . , t26}(3) T3 ={t 31, t32, . . . , t35}(4) whereT 1 represents Triage,T 2 represents HPI collection,T 3 represents PH collection, andT 4 represents CC generation. This hierarchical modeling approach facilitates a balance between global optimality and efficient completion of individual tasks. Based on existing clinical guidelines [13] and discussions with multiple physicians, we decomposed the first three tasks into domain-specific subtasks (Table 1). Unlike the decomposable collection tasks, CC generation (T 4) is a comprehensive integrative task that operates directly on the incremental recording process, refining information through continuous accumulation of dialogue content and dynamic evolution of the HPI. 2.2.2 Multi-Agent Architecture The multi-agent framework addresses the challenge that pre-consultation tasks involve both decomposable, structured collection components and context-dependent, integrative generation components, which are difficult to handle simultaneously with a

---

<!-- Page 6 -->

Table 1: Task definitions in the pre-consultation framework


### T ask Subtasks Description



### Triage Primary Department



### Identification



### Determine the primary department the


patient should visit.


### Secondary Department



### Identification



### Identify the specific secondary



### department based on the primary


department.


### HPI Collection


Onset Record the time, location, mode of onset, prodromal symptoms, and possible causes or triggers.


### Main Symptom



### Characteristics


Describe the location, nature, duration, severity, and aggravating/relieving factors of main symptoms in chronological order. Disease Progression Describe the progression and evolution of the illness in chronological order. Accompanying Symptoms Record accompanying symptoms and


### their relationship with the main


symptoms.


### Diagnostic and



### Therapeutic History



### Record whether the patient has



### undergone examinations or treatments


after onset, and their outcomes if applicable. General Condition Briefly record the patient’s mental state, sleep, appetite, bowel and bladder functions, and body weight after onset.


### PH Collection


Disease History Record the patient’s history of past illnesses, including infectious diseases such as tuberculosis and hepatitis. Immunization History Inquire about the patient’s vaccination history.


### Surgical and Trauma



### History


Record the patient’s history of surgeries and traumas. Blood Transfusion History Inquire about the patient’s history of


### blood transfusions and any adverse


reactions. Allergy History Inquire about the patient’s history of food or drug allergies. single model. Through collaborative mechanisms, different tasks are handled by independent autonomous entities while achieving global coordination during interactions. The overall architecture is illustrated in Figure 2.

---

<!-- Page 7 -->

Fig. 2: Hierarchical multi-agent framework architecture for medical consultation workflow. Parts 1-3 correspond to Sec. 2.2.3, 2.2.4 respectively. Table 2: Overview of the Agents and Their Functions


### Agent Name F unction


Virtual Patient Generate realistic clinical presentations based on validated medical records Recipient Update and maintain evolving medical records throughout dialogue sessions Triager Perform hierarchical department-level triage with primary and


### secondary classification


Monitor Assess subtask completion status using clinical validity and completeness metrics Controller Select optimal next subtask through priority-based scheduling


### algorithm


Prompter Formulate context-aware inquiry strategies based on current task


### objectives


Inquirer Produce clinically appropriate medical questions maintaining dialogue coherence Evaluator Provide comprehensive performance assessment across multiple


### quality dimensions


We designed eight core agents covering global scheduling, question–answer generation, and task evaluation. This configuration balances task coverage and system complexity: the number of agents is sufficient to allow fine-grained task handling while

---

<!-- Page 8 -->

avoiding redundancy and information fragmentation. Each agent has a clearly defined functional role (Table 2).


### 2.2.3 Task Scheduling and Monitoring


When the system receives thek-th round of updated patient information (including Triage, HPI, PH, and CC), the current task group for evaluation is selected based on the completion order of different sections. If the current task group remains consistent with the previous round, the system inherits the pending task setTP from the previous round. TheMonitoragent evaluates each subtask within the pending task setT P by incorporating newly acquired patient information. Evaluation is based on two dimensions: clinical semantic validity and task completeness, with scores ranging from 0 to 1. Subtasks achieving scores above the threshold of 0.85 are removed from the pending task set, while those scoring below remain for further processing: T k+1 P ={t ij|S(t ij)<0.85, t ij∈T k P}(5) whereS(·) denotes the evaluation function of the Monitor. The threshold mechanism balances information integrity and dialogue efficiency: an excessively high threshold may lead to redundant follow-up questions, while a threshold that is too low risks missing critical clinical details. Once the Monitor completes evaluation, theControlleragent performs global scheduling based on real-time pending task states. It integrates task priority, dialogue context, and patient clinical information to select the highest-priority subtask as the current taskT C: T k C =C(T k P ) (6) The Controller then generates corresponding inquiry instructions passed to the Prompter and Inquirer agents.


### 2.2.4 Information Update and Question Generation


Task scheduling alone is insufficient to support fully interactive consultation. The system must dynamically update patient information during dialogue and generate targeted clinical questions to ensure professionality and coherence of inquiry. Upon receiving natural language expressions from the patient, theRecipientagent integrates new information into the existing medical record and incrementally updates CC, HPI, and PH: (HPIk+1,PH k+1,CC k+1) =F(HPI k,PH k,CC k,C k+1) (7) whereC k+1 is the complete dialogue up to turnk+ 1, andFdenotes the Recipient’s update function. This mechanism allows patient history to evolve across dialogue turns rather than remain at the level of isolated statements.

---

<!-- Page 9 -->

ThePrompteragent generates guiding prompts for targeted questioning by integrating updated HPI, PH, and CC from the Recipient with the current taskT C from the Controller. This ensures generated prompts align precisely with current task objectives while remaining within the scope of clinician–patient interactions. Guided by prompts from the Prompter and the updated medical record, the Inquireragent produces context-sensitive clinical questions reflecting scheduling objectives while maintaining logical continuity and medical professionalism. Additionally, when taskT 1 (Triage) has not been completed, theTriageragent analyzes symptom characteristics and provides triage recommendations by constructing contextualized clinical interpretations based on structured taxonomies. OnceT 1 is completed, the Triager is no longer invoked.


### 2.2.5 Safety Constraints in Agent Design


To mitigate potential risks associated with LLM-generated content in medical contexts, we implemented prompt-level safety constraints across all agents. Specifically, the Recipient and Inquirer agents were explicitly instructed to (1) refrain from fabricating or inferring medical information not directly stated by the patient, (2) avoid leading or suggestive questioning that could bias patient responses, and (3) acknowledge uncertainty when information is incomplete rather than generating plausible but unverified content. These constraints were reinforced through few-shot examples demonstrating both appropriate and inappropriate agent behaviors within the system prompts. However, we acknowledge that this approach relies on prompt-based guidance rather than architectural enforcement mechanisms.


### 2.3 Framework Evaluation Methods


The performance of the proposed framework was assessed using both quantitative metrics and qualitative evaluation dimensions. 2.3.1 Quantitative Assessment: Interaction and Content Quality Within the multi-agent framework, theEvaluatoris designed as an independent assessment agent responsible for systematically measuring system performance. The Evaluator does not participate in actual clinician–patient dialogue and does not influence task scheduling or subtask selection; its function is entirely limited to post hoc


### evaluation.


To ensure comprehensive and rigorous evaluation, the Evaluator operates on two complementary levels reflecting the dual objectives of clinical pre-consultation: Interaction-Level Assessment At the interaction level, the Evaluator examines: (1) whether system questions follow clinical logic and task objectives, (2) clarity and professionalism of language, (3) completeness of information collection, and (4) overall professionalism demonstrated during inquiry.

---

<!-- Page 10 -->

Content-Level Assessment At the content level, the Evaluator assesses alignment of the three key medical record elements—Chief Complaint, History of Present Illness, and Past History—against reference standards to ensure consistency and fidelity. Table 3: Evaluation Dimensions for the Evaluator


### Dimension Description


Clinical Inquiry (CI) Assess completeness, professionalism, and logical flow of


### medical history collection process


Communication Quality (CQ) Evaluate fluency, clarity, and empathy in doctor-patient dialogue interactions Information Completeness (IC) Measure the integrity, systematicity, and focus of information collection across all domains Overall Professionalism (OP) Assess domain knowledge accuracy, appropriate terminology usage, and structured clinical reasoning CC Similarity (CCS) Compare generated chief complaint content and semantics


### with reference standard


HPI Similarity (HPIS) Measure coverage and structural alignment compared to reference History of Present Illness PH Similarity (PHS) Evaluate correspondence with reference Past History including completeness and accuracy Detailed definitions and criteria for each dimension are provided in Table 3.


### 2.3.2 Scoring Methodology


Table 4: Scoring Criteria for Past History Similarity Assessment


### Score Description


0 Past History not mentioned or contains insufficient information for meaningful assessment 1 Partially accurate; loosely related to true PH but contains notable omissions or inaccuracies 3 Generally accurate; covers most key elements of true PH with minor deviations or missing details 5 Highly accurate; closely matches true PH with comprehensive coverage


### and precise medical terminology


The Evaluator uses a 0–5 scale for all seven dimensions, where 0 represents severe omission or error and 5 represents ideal clinical level. Complementarily, qualitative criteria interpret each score range with specific explanations and examples. For instance,

---

<!-- Page 11 -->

Table 4 presents scoring standards for Past History Similarity (PHS), considering information coverage, chronological consistency, and accuracy of medical terminology. This combination of quantitative and qualitative assessments ensures objective scoring while providing interpretable feedback for system optimization.


### 3 Results


The performance of the proposed hierarchical multi-agent framework was evaluated using quantitative metrics assessing triage accuracy, task completion, consultation quality, and scheduling strategy effectiveness, complemented by qualitative feedback from licensed physicians. Evaluation was conducted on 1,372 validated medical records from our curated dataset.


### 3.1 Triage Performance


The framework demonstrated progressive improvement in medical triage accuracy through iterative refinement. Table 5 presents the classification accuracy across multiple iteration steps. Primary department classification accuracy increased from 83.0% in the initial step to 87.0% by step 4, representing a 4.0 percentage point improvement. Similarly, secondary department classification showed substantial gains, rising from 75.4% to 80.5%, an improvement of 5.1 percentage points. Table 5: Performance progression across iteration steps for primary and secondary department classification. Iteration Step Primary Department Secondary Department Step 1 83.0% 75.4% Step 2 85.6% 78.7% Step 3 86.4% 80.2% Step 4 87.0% 80.5% Figure 3 illustrates the triage accuracy distribution across different medical departments. Significant variability in performance was observed across specialties, with accuracy ranging from approximately 65% to 95%. Ophthalmology achieved the highest classification accuracy at 94.8%, likely due to the distinctive nature of ocular symptoms that facilitate clear differentiation. In contrast, Psychiatry exhibited the lowest accuracy at 65.2%. Further analysis revealed that misclassified psychiatry cases were predominantly routed to the neurology department, reflecting the inherent overlap between neurological and psychiatric presentations and potential variations in departmental structures across different hospital systems.


### 3.2 Task Completion Across Foundation Models


To evaluate the generalizability of the hierarchical multi-agent architecture, we conducted zero-shot tests on three LLMs of different scales: GPT-OSS 20B, Qwen3-8B,

---

<!-- Page 12 -->

Fig. 3: Triage accuracy across different medical departments. The bar chart shows significant variation in classification performance across specialties. and Phi4-14B. All models were deployed on a single NVIDIA A100 GPU with 60 parallel threads for concurrent processing. The maximum number of dialogue turns was set to 30 rounds per consultation session; samples that failed to complete all three task groups (T 1,T 2, andT 3) within this limit were classified as failures. The results (Figure 4) demonstrate that our framework successfully guided all models to complete multi-turn medical consultations without any task-specific finetuning, highlighting its model-agnostic nature. GPT-OSS 20B achieved the most stable and reliable performance, with the lowest number of unfinished cases. The combined unfinished count forT 2 andT 3 tasks by GPT-OSS 20B was only 55.43% of that achieved by Qwen3-8B and merely 8.08% of Phi4-14B’s unfinished cases. Notably, Qwen3-8B demonstrated remarkable efficiency in task execution, completing bothT 2 andT 3 tasks with fewer average rounds compared to GPT-OSS 20B. This efficiency advantage may be attributed to Qwen3-8B’s stronger Chinese language capabilities, which are particularly relevant for our medical consultation scenarios. However, its lower completion rate compared to GPT-OSS 20B suggests that superior reasoning abilities remain crucial for ensuring task success. For Phi4-14B, overall performance lagged behind both GPT-OSS 20B and Qwen3-8B, which may relate to its earlier release date. Despite this limitation, the framework exhibited strong robustness, successfully guiding Phi4-14B to complete a considerable number of cases. All models required more rounds to complete the more complexT 3 tasks, consistent with expectations and validating the soundness of our evaluation design. These results demonstrate that task completion success rate does not solely depend on model

---

<!-- Page 13 -->

parameter size but rather correlates more strongly with language-specific capabilities and general reasoning abilities.


### 3.3 Consultation Quality Evaluation


All three models achieved commendable evaluation scores across seven distinct dimensions (Figure 5). To ensure consistency and fairness, the Evaluator component uniformly employed GPT-OSS 20B across all experiments. In the three metrics reflecting information extraction effectiveness—Chief Complaint Similarity (CCS), Present Illness Similarity (HPIS), and Past History Similarity (PHS)—all models achieved average scores of at least 3.74 on a 5-point scale. Specifically, GPT-OSS 20B achieved an average of 3.99, Qwen3-8B scored 3.74, and Phi4-14B reached 3.99. These consistently high scores demonstrate that our system achieves excellent final outcomes across different models regardless of their individual characteristics. Regarding the four metrics reflecting dialogue process quality—Clinical Inquiry (CI), Communication Quality (CQ), Information Completeness (IC), and Overall Professionalism (OP)—Phi4-14B demonstrated slightly stronger performance compared to GPT-OSS 20B and Qwen3-8B. This performance variation may be attributed to differences in linguistic styles across models, suggesting that certain conversational characteristics inherent to Phi4-14B align well with the dialogue evaluation criteria. (a) GPT-OSS (b) Qwen3 (c) Phi4 (d) Uncompleted cases Fig. 4: Performance comparison across different foundation models. Subfigures (a)- (c) show results for GPT-OSS 20B, Qwen3-8B, and Phi4-14B respectively. Subfigure (d) illustrates the distribution of incomplete samples across all three models.

---

<!-- Page 14 -->

Fig. 5: Mean scores and variance across seven evaluation dimensions for GPT-OSS 20B, Qwen3-8B, and Phi4-14B. Error bars indicate standard deviation.


### 3.4 Scheduling Strategy Comparison


We compared two representative scheduling strategies: Default Order (baseline sequential prompting following a predefined sequence designed with reference to clinical importance) and Agent Driven (autonomous coordination through intelligent agent selection).


### 3.4.1 Task Completion Rate


As shown in Figure 6, both strategies exhibited monotonic upward trends in task completion across the 13 subtasks but differed in convergence levels and growth rates. The Agent Driven strategy demonstrated the fastest growth in the early phase and stabilized at the highest completion rate of 98.2% around round 25. In contrast, the Default Order strategy maintained a steadier growth trajectory during the middle phase (rounds 5–15) but plateaued at a lower final completion rate of 93.1%.


### 3.4.2 Quality Assessment


Figure 7 presents the comparison of evaluation scores across scheduling strategies. The Agent Driven strategy consistently outperformed Default Order across most dimensions, achieving notable gains in IC and OP (reflecting stronger coherence and broader coverage) and showing clear advantages in PHS and HPIS (suggesting more complete and accurate medical history collection). While the two strategies achieved comparable performance in CCS, Agent Driven maintained a slight edge. The only area where Default Order remained competitive was CI, though its overall balance lagged behind.

---

<!-- Page 15 -->

(a) Agent Driven (b) Default Order Fig. 6: Task completion rates under different scheduling strategies. The Agent Driven strategy achieves 98.2% completion rate compared to 93.1% for the Default Order approach.


### 3.5 Physician Evaluation


Although the Evaluator-based scoring offers consistency and reference value, its evaluation focus may differ from real-world pre-consultation settings. To validate clinical relevance, we incorporated expert physician evaluation as a complementary assessment. A total of 40 samples were randomly selected from the dataset of 1,372 records. For each sample, 5 out of 20 dialogue turns were randomly sampled to present to evaluators, balancing comprehensive evaluation with maintaining physician focus and reducing cognitive load. The sampled dialogue turns, along with the final-round generated Chief Complaint (CC), History of Present Illness (HPI), and Past History (PH), were presented to 18 licensed physicians. Each physician independently assessed 20 samples, resulting in 9 physician evaluations per sample on a discrete scale from 1 to 5. Table 6 presents the expert physician evaluation results. All average scores exceeded 4.45, indicating generally high quality, while relatively low standard deviations (below 0.23) demonstrated consistent agreement among raters. Table 6: Physician evaluation scores for generated medical documentation.


### Field Mean Score Standard Deviation


Chief Complaint 4.56 0.22 History of Present Illness 4.48 0.13 Past History 4.69 0.10


### 3.6 Representative Case Analysis


To illustrate the framework’s practical performance, we present a representative consultation case with corresponding physician evaluations.

---

<!-- Page 16 -->

Fig. 7: Evaluation scores across different scheduling strategies. Agent Driven demonstrates superior performance across most dimensions.


### 3.6.1 Dialogue Excerpt


The following excerpt demonstrates the system’s proactive inquiry capability: Patient:My neck and shoulder have been hurting for half a month. It’s hard to move. System:Please think back carefully. When the pain started, did anything specific happen? Patient:That night, I got up too quickly while turning over, and suddenly my right neck cramped with sharp pain. After resting for 10 minutes, it eased. System:Can you describe the nature of the pain? Is it a dull constant ache, intermittent stabbing, or something else?

---

<!-- Page 17 -->

Patient:It’s mostly spasmodic pain in the neck and right shoulder. Very intense during attacks, but subsides after rest. The left shoulder feels sore and stiff in the morning. System:Any other symptoms, such as numbness in the arm, dizziness, or vision changes? Patient:No, just the neck and shoulder pain. System:Have you ever been diagnosed with any chronic diseases, like hypertension, diabetes, heart disease, hepatitis, etc.? Patient:No, I’ve always been healthy.


### 3.6.2 Generated Documentation


Based on the dialogue, the system generated the following medical documentation: Chief Complaint:Neck and shoulder pain with limited mobility for half a month. History of Present Illness:Patient developed neck and shoulder pain with restricted mobility half a month ago. One day ago, a sudden movement while getting up led to acute cramping pain in the right neck, which resolved after 10 minutes of rest. The pain is intense during attacks and alleviates with rest. Left shoulder shows noticeable morning soreness and limited mobility. Denies numbness or dizziness. Past History:Denies any history of chronic diseases such as hypertension or diabetes. No prior surgeries. No known drug or food allergies. 3.6.3 Case-Specific Physician Evaluation Nine medical practitioners evaluated this case, with results shown in Table 7. The high scores and unanimous agreement on Past History (5.00) demonstrate the system’s capability to generate clinically accurate and comprehensive documentation. Table 7: Physician evaluation scores for the representative case. Field 4 pt 5 pt Mean Score Chief Complaint 2 7 4.78 History of Present Illness 3 6 4.67 Past History 0 9 5.00


### 4 Discussion



### 4.1 Summary of Main Findings


This study introduced and evaluated a novel hierarchical multi-agent framework designed to transform passive medical AI systems into proactive inquiry agents for pre-consultation. Our findings demonstrate the feasibility and effectiveness of this approach across multiple dimensions. The framework achieved progressive improvement in triage accuracy, with primary department classification increasing from 83.0% to 87.0% and secondary department

---

<!-- Page 18 -->

classification improving from 75.4% to 80.5% through iterative refinement (Table 5). The multi-agent architecture demonstrated strong generalizability across three foundation models of different scales (GPT-OSS 20B, Qwen3-8B, and Phi4-14B), successfully guiding all models to complete multi-turn medical consultations without task-specific fine-tuning. Furthermore, the Agent Driven scheduling strategy achieved a 98.2% task completion rate, substantially outperforming the Default Order baseline (93.1%). Critically, physician evaluation of generated medical documentation yielded high scores across all fields (CC: 4.56, HPI: 4.48, PH: 4.69 on a 5-point scale) with low inter-rater variability, suggesting clinical acceptability of the framework’s outputs. The primary contribution of this work lies in proposing and validating a hierarchical task decomposition approach combined with intelligent agent coordination, offering a pathway to address the well-documented challenges of consultation time constraints and pre-consultation workflow inefficiencies in healthcare systems worldwide [1, 2].


### 4.2 Interpreting Framework Performance


The quantitative results regarding triage accuracy and task completion underscore the framework’s potential to support clinical pre-consultation workflows. The consistent improvement in triage accuracy across iteration steps (Table 5) validates our multiagent approach, where agents collaboratively refine their decisions through structured dialogue and knowledge sharing. The 4.0 and 5.1 percentage point improvements in primary and secondary department classification, respectively, demonstrate that iterative refinement through agent coordination yields tangible performance gains. The observed variability in triage performance across medical departments (Figure 3) warrants discussion. Ophthalmology achieved the highest accuracy (94.8%), likely due to the distinctive nature of ocular symptoms that facilitate clear differentiation. In contrast, Psychiatry exhibited the lowest accuracy (65.2%), with misclassified cases predominantly routed to the neurology department. This pattern reflects the inherent clinical overlap between neurological and psychiatric presentations—a challenge well-recognized in medical practice—and suggests that our framework appropriately captures the ambiguity inherent in certain clinical scenarios rather than artificially forcing definitive classifications. The cross-model evaluation results (Figure 4) reveal important insights about framework generalizability. Despite substantial differences in model architectures and parameter scales, all three tested models successfully completed multi-turn consultations under the framework’s guidance. Notably, task completion success did not solely depend on model parameter size: Qwen3-8B demonstrated superior efficiency (fewer rounds to completion) compared to the larger GPT-OSS 20B, potentially attributable to stronger Chinese language capabilities relevant to our consultation scenarios. This finding suggests that the hierarchical multi-agent architecture provides sufficient structure to elicit effective performance even from smaller models, while language-specific capabilities and reasoning abilities remain important factors influencing task success. The comparison between scheduling strategies provides evidence for the value of intelligent coordination over static sequential processing. The Agent Driven strategy not only achieved higher completion rates (98.2% vs. 93.1%) but also demonstrated faster convergence and superior performance across most evaluation dimensions

---

<!-- Page 19 -->

(Figure 7). Importantly, this advantage persisted even when the Default Order sequence was designed with clinical considerations in mind, suggesting that dynamic, context-aware task selection offers genuine benefits beyond what can be achieved through careful manual sequencing.


### 4.3 Clinical Utility and Physician Perceptions


The physician evaluation results (Table 6) provide crucial insights into the framework’s practical utility. Overall high ratings (all means exceeding 4.45 on a 5-point scale) and low standard deviations (all below 0.23) suggest that the generated medical documentation meets clinical standards and that physicians consistently recognize its quality. The particularly high score for Past History (4.69) indicates that the framework’s structured approach to information collection is especially effective for systematically gathering historical medical information—a domain where completeness and accuracy are paramount. The representative case analysis (Section 3.6) illustrates the framework’s capability to conduct physician-like structured inquiry. The system demonstrated appropriate clinical questioning patterns: beginning with open-ended symptom exploration, progressing to specific characterization of pain nature and timing, screening for associated symptoms, and systematically collecting past medical history. This progression mirrors established clinical history-taking protocols [13], suggesting that the multi-agent coordination successfully operationalizes clinical reasoning patterns. However, we note that the automated Evaluator scores and physician ratings, while both positive, assess different aspects of performance. The Evaluator focuses on predefined dimensions of dialogue quality and content similarity, while physicians bring holistic clinical judgment that may weight factors differently. The general alignment between these assessment modalities provides complementary validation, though the physician evaluation ultimately represents the more clinically meaningful benchmark.


### 4.4 Comparison with Prior Work


Our framework advances the field of intelligent pre-consultation systems in several important respects. Early conversational systems for patient information collection [7] established basic dialogue capabilities but lacked the sophisticated coordination mechanisms necessary for comprehensive medical history taking. Subsequent work incorporating retrieval-augmented mechanisms [9] and reinforcement learningbased multi-agent systems [16] improved adaptability but remained fundamentally reactive—responding to patient inputs rather than proactively guiding structured inquiry. Recent LLM-powered approaches, including role-playing agents [8] and modular specialized agent systems [12], have enhanced clinical fidelity but continue to face challenges with extended dialogue management and global consistency. Our hierarchical task decomposition addresses these limitations by explicitly modeling the pre-consultation workflow as a structured optimization problem with 13 domainspecific subtasks across four main task groups. This formalization enables the Monitor

---

<!-- Page 20 -->

agent to assess subtask completion using clinically-informed criteria and the Controller agent to orchestrate inquiry sequences that balance comprehensiveness with efficiency. The three core innovations of our framework—dynamic subtask completion assessment, adaptive prompt generation, and hierarchical task management—collectively address the limitations identified in existing systems. The dynamic assessment mechanism (Equation 5) prevents both over-collection (redundant questioning) and under-collection (missing critical information) through threshold-based control. The adaptive prompt generation ensures that follow-up questions remain contextually appropriate and clinically relevant as dialogue progresses. The hierarchical task management enables the system to navigate between macroscopic diagnostic progression and microscopic symptom detail collection—a capability absent from systems employing flat task structures or rigid questioning sequences.


### 4.5 Implications and Significance


This research suggests that hierarchical multi-agent frameworks offer a viable approach to addressing systemic healthcare challenges. The documented consultation time constraints—as brief as 4.3 minutes in some settings [2]—create fundamental barriers to diagnostic quality and comprehensive patient care. By automating structured pre-consultation information gathering, systems like ours could enhance diagnostic efficiency, reduce physician cognitive load, and improve documentation completeness without merely redistributing workload to other clinical staff [5, 6]. The framework’s model-agnostic nature has important practical implications. Healthcare institutions vary substantially in their computational resources and data governance requirements. Our demonstration that the hierarchical architecture elicits effective performance across models of different scales and architectures suggests deployment flexibility—institutions could select foundation models based on local constraints while maintaining consistent system behavior through the agent coordination layer. The success of the Agent Driven scheduling strategy over clinically-designed sequential ordering has broader implications for medical AI system design. Rather than attempting to manually encode optimal clinical workflows, intelligent coordination mechanisms can dynamically adapt to patient-specific information patterns and conversation trajectories. This adaptive capability may be particularly valuable given the inherent variability in patient presentations and the difficulty of anticipating all possible consultation pathways.


### 4.6 Limitations


This study has several important limitations that should be considered when interpreting the findings. First, our evaluation was conducted using a dataset constructed from a single source (iiyi.com), which, despite encompassing records from diverse hospitals across China, may not fully represent the heterogeneity of patient presentations in other healthcare contexts or geographic regions. The temporal constraint (records from

---

<!-- Page 21 -->

the past five years) ensures contemporary relevance but limits assessment of system performance on historical or unusual presentations. Second, the framework was evaluated exclusively on Chinese-language medical consultations. While we demonstrated cross-model generalizability, the linguistic and cultural specificity of medical communication patterns may affect performance in other language contexts. The observed efficiency advantage of Qwen3-8B, potentially attributable to stronger Chinese language capabilities, underscores this languagedependent dimension. Third, although the physician evaluation involved 18 licensed practitioners assessing 40 samples with 9 evaluations per sample, the evaluator pool represents a convenience sample. The relatively narrow standard deviations in physician ratings, while suggesting consistency, may also reflect shared training backgrounds or institutional practices that limit generalizability to broader clinical populations. Fourth, the current evaluation employed simulated patient interactions through the Virtual Patient agent rather than real patient dialogues. While the Virtual Patient generates responses based on validated medical records, actual patient communication exhibits greater variability, including incomplete responses, tangential information, and emotional factors that may challenge system performance in ways not captured by our evaluation. Fifth, the 0.85 threshold for subtask completion (Equation 5) was established based on preliminary experimentation and clinical consultation but was not systematically optimized. Different threshold values may yield different balances between consultation efficiency and information completeness, and optimal thresholds may vary across clinical domains or patient populations. Sixth, safety mechanisms in the current framework rely primarily on prompt-level constraints rather than architectural enforcement. The Recipient and Inquirer agents were explicitly instructed to avoid fabricating medical information and were provided with few-shot examples demonstrating appropriate behaviors. While physician evaluation yielded consistently high scores with low inter-rater variability, suggesting that clinically significant errors were rare in our test cases, we did not conduct systematic adversarial testing or implement dedicated hallucination detection mechanisms. Furthermore, no explicit validation layer exists to intercept potentially inappropriate inquiries before they reach patients. The anonymous nature of our physician evaluation, while ensuring rating fairness, also precluded specialty-stratified analysis of safety perceptions—an important consideration given that physicians in high-acuity specialties may apply more stringent standards. These limitations underscore that the current framework does not guarantee error-free performance, and robust safety validation with architectural safeguards would be essential before clinical deployment. Finally, we did not conduct direct comparative evaluation against existing preconsultation systems or human clinician performance on identical cases. While our physician ratings suggest clinical acceptability, quantifying the framework’s relative advantage over current practice requires controlled comparative studies.

---

<!-- Page 22 -->


### 4.7 Future Work


Several directions merit investigation to address current limitations. Evaluating the framework across multiple languages and healthcare systems is essential to assess generalizability beyond Chinese-language consultations. Prospective validation with real patient interactions would test system robustness to the variability and unpredictability absent in simulated dialogues. Systematic optimization of framework parameters, including adaptive completion thresholds that adjust based on clinical context, could enhance performance. Developing architectural safety mechanisms—such as output validation layers, uncertainty quantification, and clinician-in-the-loop checkpoints—represents a critical priority before clinical deployment. Comparative studies benchmarking against existing systems and human clinician performance would provide rigorous evidence of effectiveness. Finally, specialty-specific adaptations may address the performance variability observed across medical departments, particularly for diagnostically challenging domains like psychiatry.


### 5 Conclusion


Effective pre-consultation remains a critical challenge in healthcare systems facing escalating patient volumes and constrained consultation times. This study demonstrated the feasibility of a hierarchical multi-agent framework that transforms passive medical AI systems into proactive inquiry agents through autonomous task orchestration and intelligent coordination. Our framework achieved progressive improvement in triage accuracy, strong cross-model generalizability without task-specific fine-tuning, and high physician ratings for generated medical documentation. The observed divergence in performance across medical specialties and the reliance on simulated patient interactions underscore the need for domain-specific adaptation and prospective validation with real patients. While acknowledging these limitations, our findings suggest that hierarchical task decomposition combined with intelligent agent coordination represents a promising methodological approach for enhancing clinical AI explainability and pre-consultation efficiency, warranting further investigation across diverse healthcare settings.


### Declarations


Ethics approval and consent to participate Ethical review and approval were not required for this study in accordance with local legislation and institutional requirements. This study utilized de-identified electronic health records (EHRs) that are publicly accessible for viewing on the iiyi.com platform. The data collection process complied with the platform’s public accessibility protocols, and no robots.txt or terms of service prohibiting data access were identified. Patient consent was not required as all data were anonymized and obtained from the public domain.

---

<!-- Page 23 -->


### Consent for publication


Not applicable.


### Availability of data and materials


The source code for the hierarchical multi-agent framework is publicly available at: https://github.com/SCUT-HCC/MedSynthAI. The data used in this study were derived from publicly accessible, de-identified electronic health records provided by the iiyi.com platform (https://bingli.iiyi.com/). The raw records were collected via web crawling and subsequently processed, filtered, and annotated to construct the final dataset used for analysis. Due to data ownership considerations and the terms of use of the source platform, the original and processed datasets cannot be publicly redistributed. However, the de-identified dataset used in this study may be made available by the corresponding author upon reasonable request, subject to approval and compliance with the data provider’s terms of use. Detailed descriptions of the data collection and preprocessing procedures are provided in the manuscript to support reproducibility.


### Competing interests


The authors declare that they have no competing interests. Ethics approval and consent to participate This study was reviewed by the Ethics Review Committee of South China University of Technology and was determined to be exempt from ethical review. The exemption was granted in accordance with relevant regulations, as the study exclusively utilized data collected from publicly accessible websites and public databases. All data used in this research were fully anonymized, meaning that any personal information had been de-identified prior to analysis, and no information could be used to identify specific individuals. As a result, the study does not involve human participants or identifiable private information, and informed consent was therefore not required. This study was conducted in accordance with the principles of the Declaration of Helsinki. Authors’ contributions ZJ obtained funding and supervised the study. CY conceived the study, designed the


### experiments, and drafted the manuscript. YH and ZS constructed the multi-agent


system architecture. HC and DM were responsible for data collection and cleaning. ZL provided professional medical advice and conducted the clinical evaluation. NC created the figures and visualizations. All authors read and approved the final manuscript.


### Acknowledgments


The authors gratefully acknowledge the financial support provided by the Guangdong Provincial Department of Science and Technology through Grant 2023CX10X070, the Guangdong Provincial Key Laboratory of Human Digital Twin through

---

<!-- Page 24 -->

Grant 2022B1212010004, the Guangzhou Basic Research Program through Grant SL2023A04J00930, and the Shenzhen Holdfound Foundation Endowed Professorship.


### References


[1] Irving, G., Neves, A.L., Dambha-Miller, H., Oishi, A., Tagashira, H., Verho, A., Holden, J.: International variations in primary care physician consultation time: a systematic review of 67 countries. BMJ open7(10), 017902 (2017) [2] Wang, Q., Adhikari, S.P., Wu, Y., Sunil, T.S., Mao, Y., Ye, R., Sun, C., Shi, Y., Zhou, C., Sylvia, S.,et al.: Consultation length, process quality and diagnosis quality of primary care in rural china: A cross-sectional standardized patient study. Patient Education and Counseling105(4), 902–908 (2022) [3] Kallestrup-Lamb, M., Marin, A.O.K., Menon, S., Søgaard, J.: Aging populations and expenditures on health. The Journal of the Economics of Ageing29, 100518 (2024) https://doi.org/10.1016/j.jeoa.2024.100518 [4] pooyan, E., sakha, M., Mohtasham, F., Mostafavi, H.: The effect of resource allocation decisions on efficiency and equity in the health sector: A systematic review. Caspian Journal of Health Research3, 28–34 (2018) https://doi.org/10. 29252/cjhr.3.1.28 [5] Zhakhina, G., Tapinova, K., Kainazarov, T., Kanabekova, P.: Pre-consultation history taking systems and their impact on modern practices: Advantages and limitations. Journal of Clinical Medicine of Kazakhstan20(6), 26–35 (2023) [6] Groot, K.D., Veer, A.J.E.D., Munster, A.M., Francke, A.L., Paans, W.: Nursing documentation and its relationship with perceived nursing workload: a mixedmethods study among community nurses. BMC Nursing21(1), 34 (2022) https: //doi.org/10.1186/s12912-022-00811-7 . Published 2022-01-28 [7] Bickmore, T., Utami, D., Zhou, S., Sidner, C., Quintiliani, L., Paasche-Orlow, M.K.: Automated explanation of research informed consent by virtual agents. In: Brinkman, W.-P., Broekens, J., Heylen, D. (eds.) Intelligent Virtual Agents, pp. 260–269. Springer, Cham (2015) [8] Tang, X., Zou, A., Zhang, Z., Li, Z., Zhao, Y., Zhang, X., Cohan, A., Gerstein, M.: MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning (2024). https://arxiv.org/abs/2311.10537 [9] Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., K¨ uttler, H., Lewis, M., Yih, W.-t., Rockt¨ aschel, T., Riedel, S., Kiela, D.: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (2021). https://arxiv.org/abs/ 2005.11401 [10] Prasad, A., Koller, A., Hartmann, M., Clark, P., Sabharwal, A., Bansal, M., Khot,

---

<!-- Page 25 -->

T.: ADaPT: As-Needed Decomposition and Planning with Language Models (2023). https://arxiv.org/abs/2311.05772 [11] Wang, Y., Wu, Z., Yao, J., Su, J.: TDAG: A Multi-Agent Framework based on Dynamic Task Decomposition and Agent Generation (2024). https://arxiv.org/ abs/2402.10178 [12] Wang, S., Jiang, S., Gao, Y., Wang, B., Gao, S., Zhuang, X.: Empowering Medical Multi-Agents with Clinical Consultation Flow for Dynamic Diagnosis (2025). https://arxiv.org/abs/2503.16547 [13] Gawlik, K.S., Melnyk, B.M., Teall, A.M.: Evidence-Based History Taking, pp. 1–10. Springer, New York (2024). https://doi.org/10.1891/9780826188526.0001 [14] Laban, P., Hayashi, H., Zhou, Y., Neville, J.: Llms get lost in multi-turn conversation. arXiv preprint arXiv:2505.06120 (2025) [15] Xiao, Y., Shi, G., Zhang, P.: Towards Agentic AI Networking in 6G: A Generative Foundation Model-as-Agent Approach (2025). https://arxiv.org/abs/2503.15764 [16] Wang, H., Wong, K.-F.: A collaborative multi-agent reinforcement learning framework for dialog action decomposition. In: Moens, M.-F., Huang, X., Specia, L., Yih, S.W.-t. (eds.) Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, pp. 7882–7889. Association for Computational Linguistics, Online and Punta Cana, Dominican Republic (2021). https://doi.org/10. 18653/v1/2021.emnlp-main.621 .https://aclanthology.org/2021.emnlp-main.621/
