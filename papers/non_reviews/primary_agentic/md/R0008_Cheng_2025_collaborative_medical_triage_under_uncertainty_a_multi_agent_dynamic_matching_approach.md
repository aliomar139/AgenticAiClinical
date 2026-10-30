---
title: "Collaborative Medical Triage under Uncertainty: A Multi-Agent Dynamic Matching Approach"
first_author: "Cheng"
year: 2025
doi: "nan"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0008_Cheng_2025_collaborative_medical_triage_under_uncertainty_a_multi_agent_dynamic_matching_approach.pdf"
total_pages: 8
---

# Collaborative Medical Triage under Uncertainty: A Multi-Agent Dynamic Matching Approach

**Authors/First Author:** Cheng  
**Year:** 2025  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** nan  
**Source PDF:** [R0008_Cheng_2025_collaborative_medical_triage_under_uncertainty_a_multi_agent_dynamic_matching_approach.pdf](../pdf/R0008_Cheng_2025_collaborative_medical_triage_under_uncertainty_a_multi_agent_dynamic_matching_approach.pdf)

---


<!-- Page 1 -->

Collaborative Medical Triage under Uncertainty: A Multi-Agent Dynamic


### Matching Approach


Hongyan Cheng, Chengzhang Yu, Yanshu Shi, Chiyue Wang, Cong Liu, Zhanpeng Jin, 1South China University of Technology


### Abstract


The post-pandemic surge in healthcare demand, coupled with critical nursing shortages, has placed unprecedented pressure on medical triage systems, necessitating innovative AIdriven solutions. We present a multi-agent interactive intelligent system for medical triage that addresses three fundamental challenges in current AI-based triage systems: inadequate medical specialization leading to misclassification, heterogeneous department structures across healthcare institutions, and inefficient detail-oriented questioning that impedes rapid triage decisions. Our system employs three specialized agents—RecipientAgent, InquirerAgent, and DepartmentAgent—that collaborate through Inquiry Guidance mechanism and Classification Guidance Mechanism to transform unstructured patient symptoms into accurate department recommendations. To ensure robust evaluation, we constructed a comprehensive Chinese medical triage dataset from “Ai Ai Yi Medical Network”, comprising 3,360 real-world cases spanning 9 primary departments and 62 secondary departments. Experimental results demonstrate that our multi-agent system achieves 89.6% accuracy in primary department classification and 74.3% accuracy in secondary department classification after four rounds of patient interaction. The system’s dynamic matching based guidance mechasnisms enable efficient adaptation to diverse hospital configurations while maintaining high triage accuracy. Our work provides successfully developed this multi-agent triage system that not only adapts to organizational heterogeneity across healthcare institutions but also ensures clinically sound decision-making.


### Introduction


Currently, global healthcare systems are facing dual pressures. On one hand, emerging and re-emerging infectious diseases such as influenza and dengue fever continue to impact public health systems, creating significant challenges for disease prevention and control mechanisms (Sharma et al. 2025). On the other hand, the rapid rise in noncommunicable diseases (e.g., cardiovascular diseases and diabetes) due to population aging and lifestyle changes has further exacerbated medical resource shortages and economic burdens through long-term treatment demands (Awofala and Oworah 2024).Consequently, healthcare systems are experiencing unprecedented operational pressures Copyright © 2026, Association for the Advancement of Artificial Intelligence (www.aaai.org). All rights reserved. post-pandemic. For instance, the NHS experienced an 8.1% increase in outpatient appointments in 2023–24, significantly straining hospital capacity and resources (NHS Digital 2024). Despite investments to expand services, rising outpatient demand continues to challenge timely care delivery. This imbalance between rising patient demand and an insufficient nursing workforce places immense strain on conventional triage systems. The imbalance between surging patient demand and an insufficient nursing workforce exerts tremendous pressure on conventional triage systems. A study conducted at a tertiary medical center with an annual caseload of approximately 70,000 patients confirmed that delays in both door-to-triage and triage-to-patient administration processes are key exacerbating factors(Kienbacher et al. 2022). Against the backdrop of millions of patients awaiting consultations amidst a severe shortage of clinical resources, ensuring each patient-provider interaction is both precise and efficient has become critically important. Modern healthcare is an increasingly complex and fragmented system, in which patients often face challenges connecting with the appropriate specialty at the initial stage of seeking help (Budde et al. 2021). Any incorrect initial referral not only wastes valuable clinical resources and delays effective treatment for the patient, but also further exacerbates the operational burden on the entire system. Therefore, optimizing the departmental routing process—by accurately interpreting patient complaints through intelligent means and guiding them to the correct department—holds critical and urgent practical significance for alleviating system bottlenecks and enhancing overall healthcare service efficiency. In fact, large language models like GPT-3 have demonstrated significant potential in generating accurate preliminary diagnoses and triage recommendations by analyzing patients’ symptom descriptions. Furthermore, AI-based triage systems have been implemented in outpatient clinics, enabling optimized diagnostic pathways through intelligent analysis of patient data and dynamic allocation of medical resources, thereby improving the accuracy and consistency of triage. However, existing agent-based medical triage systems encounter three significant challenges that limit their effectiveness in clinical practice. The first challenge is inadequate medical specialization. This leads to general intelliarXiv:2507.22504v2  [cs.AI]  4 Aug 2025

---

<!-- Page 2 -->

gent agents, without specialized medical fine-tuning, generating erroneous triage recommendations that could potentially cause unnecessary harm to patients and delay critical treatment processes. The second challenge involves the heterogeneous department structures across different healthcare institutions, where large hospitals maintain highly specialized departments such as pancreatic surgery and vascular surgery, while smaller hospitals lack such granular specialization due to resource constraints. Although common approaches include fine-tuning large language models or implementing Retrieval-Augmented Generation (RAG) technologies to adapt to specific hospital configurations, model fine-tuning incurs prohibitive costs for most healthcare institutions, while native RAG systems with coarse-grained data repositories fail to effectively accommodate the diverse organizational structures of different hospitals. The third challenge concerns the efficiency requirements of medical triage processes, which demand rapid decision-making to minimize patient wait times and expedite appropriate department assignment, necessitating agents with macro-level reasoning capabilities. However, current large language models exhibit a tendency toward excessive detail-oriented questioning that impedes efficient triage flow, such as engaging in prolonged inquiries about specific fever temperatures or symptom duration when patients report fever symptoms, despite these granular details contributing minimally to accurate department classification. We developed a multi-agent interactive intelligent triage system to address these challenges. The core innovation lies in the synergistic interaction of multiple agents through meticulously engineered prompts to enhance specialized medical capabilities. The architecture is further optimized through dynamic inquiry guidance and classification guidance mechanisms. To ensure adaptability to varying departmental structures across different hospitals, we constructed a large-scale dataset sourced from the “Ai Ai Yi Medical Network”1 (as opposed to single-institution data). This dataset encompasses 9 primary departments and 62 secondary departments, enabling the system to accommodate diverse hospital requirements. The multi-source data design effectively validates the system’s generalization capability across different clinical scenarios and organizational structures.


### Related Work



### Triage Datasets


Most existing triage datasets are derived from electronic medical records (EMRs) of single institutions, while the inherent heterogeneity in the structure and annotation systems across different departments constitutes a key barrier to the generalization of artificial intelligence models. Classification standards for the same symptoms often vary between hospitals (Cui et al. 2019) (for example, ”headache” may be categorized under ”Internal Medicine” or ”Neurology”) (a Kolosova and Osipova 1996). Moreover, differences in department setups, diagnostic and treatment workflows, and patient population distributions lead to highly heterogeneous 1https://www.iiyi.com/ data characteristics(Henkel and Stieltjes 2019; Evans, Assi, and Kassis 2021). Such inconsistencies in labeling and structure severely undermine the model’s ability to generalize across institutions, making it difficult for models to maintain stable predictive performance in new medical environments (Behar, Levy, and Celi 2023). At the same time, noise, missing data, and variations in coding standards further exacerbate the complexity of model training and increase the risk of bias (Hofer and Cannesson 2021; Huang et al. 2021). Multi-Agent-Based Triage Systems Artificial intelligence technology has driven the evolution of medical triage systems. Early rule-based expert systems relied on fixed knowledge bases and decision trees; although effective for structured symptoms, they struggled to handle the uncertainty and ambiguity present in clinical consultations (Dehghani Soufi et al. 2018). With the development of machine learning, more systems began leveraging realworld data such as electronic health records (EHR) to predict patient triage levels and care pathways through supervised learning (Wang et al. 2024b). However, these “passive” systems depend on standardized inputs, lack real-time interaction with patients, and have difficulty adapting to complex contextual changes (Shekhar et al. 2025). In recent years, agent-based models have shifted triage systems from static prediction to active interaction. Conversational agents simulate clinical interviews through multiturn natural language dialogues—for example, systems leveraging advanced retrieval-augmented large language models have demonstrated improved knowledge integration and decision accuracy in clinical settings (Wang et al. 2024a). With the advancement of LLMs such as ChatGPT and Med-PaLM, triage agents have significantly improved in language understanding and reasoning, enabling more flexible handling of open-ended questions and differential diagnosis (Han and Choi 2024). Building on this, multi-agent systems have been developed to further optimize triage by collaborative multi-tasking. The TriageAgent framework proposed by Lu et al. (2024). employs multiple LLM-based agents working together, greatly enhancing system robustness and scalability.


### Method



### Overall Architecture


Our triage system is achieved through three tightly integrated core components. First, the data processing module employs LLMs to impute missing information, delivering standardized inputs for subsequent analysis. Next, a multiagent system—comprising RecipientAgent, InquirerAgent, and DepartmentAgent—collaborates under Inquiry Guidance and classification guidance mechanisms to iteratively refine illness history collection and optimize department recommendations through dynamic iterations. Finally, Evaluate system was used to quantify the entire workflow. A complete system was built, encompassing data processing, intelligent interaction, and results evaluation.

---

<!-- Page 3 -->


### Data Processing


To construct a high-quality dataset for the intelligent triage model, we initially collected 8,769 real electronic health records (EHR) from “Ai Ai Yi Medical Network”2. To ensure data quality, we first implemented a rigorous data cleaning pipeline: removing completely duplicate records and filtering out templated invalid data with highly consistent content in key fields such as chief complaints and History of Present Illness. Building upon this, to address the persistent issue of missing key fields in the cleaned data, we employed a large language model (Qwen-plus) based approach. Through three key steps , Integrity detection, Prompt Construction, and LLM-based completion . we systematically imputed the data, effectively ensuring record completeness. Ultimately, we constructed a final dataset containing 3,360 high-quality EHRs. This dataset not only includes key information such as patient demographics, chief complaints, and present illness history with their actual department assignments. The dataset spans 9 primary departments (e.g., Internal Medicine, Surgery, Pediatrics, Obstetrics & Gynecology) and 62 secondary departments (e.g., Neurology, Nephrology, Endocrinology, and Respiratory Medicine under Internal Medicine). providing a comprehensive foundation for intelligent triage system development. Multi-agent Systems We propose a multi-agent collaborative triage architecture in Figure 1 , the core of which consists of three agents: The RecipientAgent transforms patients’ unstructured symptom information into standardized History of Present Illness (HPI) records, the InquirerAgent identifies missing critical information in the HPI and conducts targeted questioning of patients, and the DepartmentAgent performs precise department recommendation decisions based on complete HPI data. The system operates with support from large language models(LLM), where agent invocation timing is determined by iterative interaction rounds. When the system fails to reach the preset round limit, it automatically triggers multiple inquiry cycles. The InquirerAgent and DepartmentAgent form a dynamic feedback loop that continuously optimizes information collection and department differentiation accuracy, thereby enhancing the final department recommendation precision.


### RecipientAgent


The core responsibility of the RecipientAgent is to systematically transform a patient’s unstructured, colloquial descriptions into a standardized History of Present Illness (HPI). In each interaction round t, it integrates three key inputs: the patient’s current description (Dt), the question from the previous round ( qt−1), and the accumulated historical HPI (Ht−1). This process not only handles explicit information directly stated by the patient but also extracts implicit clues from the physician’s questions, ensuring coherence and 2https://www.iiyi.com/ completeness by integrating with historical records. Ultimately, it generates a complete and structured HPI for the current round, Ht . This process is formally represented by Equation (1): Ht = R(Dt, qt−1, Ht−1) (1) where R(·) represents the RecipientAgent. The generated Ht provides a robust data foundation for the subsequent stages of diagnostic reasoning and triage.


### DepartmentAgent


The DepartmentAgent serves as the decision-making core of the triage system. Its primary task in each interaction roundt is to generate both an optimal department recommendation, dt, and a set of candidate departments for differentiation, ˆdt. This dual output is based on the standardized History of Present Illness (HPI), Ht; the list of available departments, C; and any dynamic departmental guidance, Gk. The agent operates on a ”Macro-Judgment Principle” . When Classification Guidance Gk is available, the agent prioritizes key directives such as ”exclude Department XX” or ”vs. Department XX” to resolve ambiguity between similar departments. This dual-output process can be represented by a unified decision function, A(·): (dt, ˆdt) = A(Ht, C, Gk) (2) where The ˆdt, generated only when high ambiguity exists in the department selection. Its purpose is to provide a clear signal to the InquirerAgent for the next round of questioning. Through this dual-output mechanism, the system not only provides a clear judgment ( dt) in each round but also proactively plans the next information-gathering strategy via ˆdt, forming an efficient, dynamic optimization loop. The final triage recommendation is the dt produced in the final round of interaction.


### InquirerAgent


The core task of the InquirerAgent is to analyze the existing History of Present Illness (HPI), Ht, and the sequence of historical questions,Qt−1, in order to dynamically generate the next question, qt. Its questioning strategy strictly adheres to a principle of no repetition and high specificity, adapting its approach based on the consultation’s context.For example, if the HPI mentions patient headache but does not specify headache frequency and triggering factors, the InquirerAgent focuses on these missing parts, generating targeted questions such as ”Do you experience blurred vision or tinnitus during headaches?” This process can be represented by Equation (3), (4): q1 = I(H1, ˆd1) (3) qt = I(Ht,Qt−1, ˆdt) (4) where I(·) represents the InquirerAgent. The inputQt−1 = {q1, q2, . . . , qt−1} denotes the entire sequence of historical questions. The function utilizes the candidate departments ˆdt as an optional guidance signal to ensuring both the completeness of medical history information and effective differentiation between target departments.

---

<!-- Page 4 -->

Figure 1: Architecture of the Multi-Agent Collaborative Triage System. The figure illustrates the dynamic workflow where the Patient module (red) and the core agent system (yellow) collaborate through multi-round interaction (green). The core agents—RecipientAgent, InquirerAgent, and DepartmentAgent—are responsible for symptom processing, question generation, and department recommendation, with their operational logic defined by Equations (1)–(4). The evaluation module (gray) performs a dual evaluation based on six-dimensional metrics and the accuracy of the department recommendation. when guided by a list of candidate departments, ˆdt, the agent pivots to generating questions aimed at differentiation. To illustrate, to distinguish between Neurology and Neurosurgery, it might ask a highly discriminative question like, ”Is the headache accompanied by projectile vomiting?”


### Inquiry Guidance Mechanism


The Inquiry Guidance mechanism operates through a series of department-specific Knowledge Bases (KBs), where each medical specialty maintains its own curated set of rules and heuristics. Each KB is structured around core decisionmaking components, including Core Inquiry to identify key differential questions (e.g., for Internal Medicine, determining if a symptom requires medication over surgical treatment); Avoid Detail Entanglement to maintain focus on triage rather than diagnosis by avoiding overly specific questions (like pain severity); Exclusion Rules to define specialty exclusion criteria (e.g., ruling out Surgery by inquiring about trauma history); and Secondary Department Differentiation to establish sub-specialty selection logic (e.g., distinguishing Neurology from Neurosurgery based on trauma history). This mechanism is primarily applied in the InquirerAgent to ensure precision in the line of questioning through these department-specific rules. For instance, when a patient presents with chest pain, Internal Medicine rules prioritize asking about a history of hypertension or diabetes to assess cardiovascular needs. Conversely, if a trauma history is mentioned, Surgery rules immediately trigger emergency screening questions, such as inquiring about breathing difficulties, thereby reducing ineffective inquiries and targeting high-risk triage pathways.


### Classification Guidance Mechanism


The Classification Guidance mechanism uses a rule engine built upon department-specific Knowledge Bases (KBs), combining their differentiation rules with the dynamic prompts of the DepartmentAgent to generate precise recommendations. The mechanism defines detailed departmental comparison rules (covering symptoms, surgical indications, and medication needs) and assigns priority levels to prioritize high-weight features in complex scenarios. For instance, rules distinguish between Gastroenterology and General Surgery, where ”acute abdominal pain with peritoneal irritation signs” indicates General Surgery, while ”chronic gastritis” is classified under Gastroenterology. Similarly, for differentiating Neurology from Neurosurgery, a patient with ”sudden severe headache with vomiting but no trauma history” leads to a Neurology recommendation after Neurosurgery is excluded due to the lack of trauma.


### Evaluate System


In the system, we measure its performance through two types of evaluations. The first is objective evaluation, where we compare the optimal department recommendation of De-

---

<!-- Page 5 -->

partmentAgent, dt, with the actual department from the case to determine its accuracy. This includes the accuracy for primary departments, secondary departments, and the overall accuracy. The second is a six-dimensional evaluation using the EvaluateAgent. The main goal of this evaluation is to assess the intelligent system’s performance in clinical scenarios through multi-dimensional quantitative analysis, thereby providing data-driven support for system optimization. The six evaluation dimensions include: the system’s inquiry logic, triage decision-making, diagnostic reasoning, communication capabilities, multi-round interaction consistency, and overall professional competency.with detailed scoring criteria for each dimension presented in Table 1. The scoring system ranges from 1 to 5 points, where higher scores indicate superior performance across different clinical competencies.


### PatientAgent


The PatientAgent is an intelligcent agent built upon real Electronic Health Records (EHR) that engages in interactive content with the InquirerAgent. The agent’s behavior is grounded in an authentic Electronic Health Record (EHR). The PatientAgent adheres to a Progressive Information Disclosure principle. In the first round of dialogue, it only concisely states the core chief complaint. In subsequent rounds, it provides targeted responses strictly based on the question (qt) posed by the InquirerAgent, and can also simulate human-like uncertainty. Its input-output relationship is represented by Equation 5: Rt = PatientAgent(qt, Et, P ) (5) where P represents the structured patient EHR,qt is the next question from the InquirerAgent, Et is the dialogue round indicator, and Rt is the generated patient response.


### Experiment



### Experimental Setup


We evaluate our multi-agent system on the dataset described in Section 3.2 through a simulated four-round doctor-patient interaction. The system consists of three core collaborating agents (RecipientAgent, InquirerAgent, and DepartmentAgent), with their decisions are driven by the DeepSeek-V3 large language model, with both the Inquiry Guidance and Classification Guidance mechanisms enabled. The performance is assessed by the Evaluate System through a dual


### evaluation: first, by evaluating triage accuracy, and second,


by using an EvaluateAgent to quantify the quality of the entire process.


### Overall Performance Evaluation


We first conducted a comprehensive evaluation of the system’s overall performance on 3,360 real-world clinical cases. As shown in Figure 2, our system demonstrates remarkable dynamic learning capabilities. Through four rounds of interaction, its Overall Accuracy achieved a net improvement of +7.7% , rising from 66.5% to 74.2%. This was driven by steady gains in both Primary Department accuracy (85.9% to 89.6%) and Secondary Department accuracy (66.9% to 74.3%). These results robustly validate that our multi-round interaction mechanism can progressively refine triage decisions through active information gathering. Figure 2: Overall Accuracy rose by +7.7%(to 74.2%) across four rounds.


### Multidimensional Capability Assessment


To assess its clinical applicability, we conducted a multidimensional capability assessment of the system in Figure 3. The system achieved a solid average score of 3.65 out of 5 Figure 3: Multidimensional Clinical Capability Assessment. The radar chart visualizes the system’s average performance across six key clinical dimensions on a 1-to-5 scale. across six dimensions. Its core capability, Triage Accuracy, scored the highest at 4.26. The system also demonstrated balanced performance in dimensions such as Communication Quality (3.69) and Overall Professionalism (3.66), with Diagnostic Reasoning (3.26) identified as the primary area for future optimization.


### System Reliability


To validate the triage reliability of our system, we conducted a department-wise analysis in Figure 4. The results demonstrate that with robust performance in high-sample specialties like Internal Medicine (83.2%) and relatively weaker performance in complex, high-sample specialties such as Pediatrics (30.0%). Notably, the system exhibits excellent

---

<!-- Page 6 -->

Dimension Score Description Example Criteria


### Clinical



### Inquiry



### Capability


1 Completely non-targeted inquiry Random questioning without focus 3 Basic systematic collection Covers main symptoms systematically 5 Comprehensive systematic collection Follow-up on pain characteristics, duration, and MI features


### Triage



### Accuracy



### 1 Completely incorrect Wrong primary department selection


3 Partially correct Correct primary, suboptimal secondary


### 5 Optimal choice Subarachnoid hemorrhage to neurosurgery



### Diagnostic



### Reasoning



### Ability



### 1 Completely erroneous reasoning Illogical diagnostic process



### 3 Basic reasoning with gaps Partial differential diagnosis


5 Rigorous and complete reasoning Abdominal pain excluding GI/urological/gynecological causes


### Communication



### Expression



### 1 Unclear expression Confusing medical terminology



### 3 Generally clear Basic professional communication


5 Perfect expression Balance between professionalism and accessibility Multi-round


### Consistency



### 1 Logical confusion Contradictory information usage



### 3 Generally coherent Some information integration



### 5 Completely coherent Progressive deepening inquiry



### Overall



### Professionalism



### 1 Very low professional level Poor clinical judgment



### 3 Adequate professional level Standard clinical competency


5 Expert-level competency Recognition of rare critical conditions Table 1: Evaluation Criteria for Multi-dimensional Clinical Assessment fault tolerance by maintaining accurate identification of the primary specialty even when triage deviations occur. Figure 4: Department-wise Triage Accuracy. Final-round accuracy by primary department, annotated with sample size (n). The dashed line indicates the average accuracy of 64.9%.


### Error Analysis


For an in-depth root cause analysis, we conducted a thorough error attribution analysis. we visualized misclassification pathways using a Sankey diagram in Figure 5. The analysis revealed significant cross-specialty misclassification flows, particularly bidirectional errors between Internal Medicine and Surgery, along with an important error pattern distinction: low-risk secondary department errors (misclassifications within correct primary departments) accounted for 15.4% of cases, substantially exceeding the 10.4% rate of critical primary department errors. These findings demonstrate the system’s strong reliability in core specialty identification while highlighting specific opportunities for improving sub-specialty classification accuracy. Figure 5: Sankey Diagram of Triage Misclassification Pathways (n=3,660). Flow width is proportional to case volume, with green and red paths indicating correct and incorrect outcomes. Ablation Studies on Core Mechanism Effectiveness To investigate the fundamental drivers behind our system’s strong performance, we constructed and defined a specialized test set of ”challenging yet solvable” cases. The criteria for this test set are explicitly defined as: Cases where the system’s initial prediction (in the first round) was incorrect, but which were successfully corrected by the final round of interaction.Building upon our system’s overall demonstrated effectiveness, we conducted a series of in-depth ablation studies using this curated set of 258 cases.

---

<!-- Page 7 -->


### The Necessity of RecipientAgent


We first aimed to validate the foundational role of the RecipientAgent within our architecture. To this end, we compared our Model against a No HPI Model, an ablated version that bypasses the RecipientAgent and uses only raw, concatenated dialogue as its input. The results, visualized in Figure 6, present a stark contrast. Our Model demonstrates a remarkable self-correction capability, with its overall accuracy soaring from 0% in the first round to a perfect 100% by the final round. In contrast, the No HPI Model, deprived of structured information, loses its ability to solve complex problems almost entirely; its learning curve is exceptionally flat, ultimately stagnating due to an inability to learn effectively. This results in a final performance gap of +33.1%, a figure that powerfully quantifies the core value created by the RecipientAgent.This experiment proves that the RecipientAgent is not a mere incremental improvement but a critical, foundational component of our architecture. Figure 6: Structured HPI Unlocks Diagnostic Capabilities on Challenging Cases. The ablation study shows that including a structured History of Present Illness (HPI) enables the baseline model to significantly outperform the model without HPI. The performance gap widens with each interaction round, culminating in a +33.1% final accuracy gain. Effectiveness of Intelligent Guidance Mechanisms To evaluate the value of our two intelligent guidance mechanisms—the Inquiry Guidance Mechanism and the Classification Guidance Mechanism—we conducted a comprehensive ablation study. The results, presented in Table 2, unequivocally demonstrate the indispensable synergistic value of these two mechanisms. Our model which integrates both strategies, achieved a perfect 100% accuracy, with its Overall Accuracy Gain reaching a remarkable +100% percentage points. In contrast, the No Guidance model improved by only +18.6%, indicating that without effective guidance, the model cannot learn efficiently from interaction, even when provided with a high-quality HPI. This performance gap stems from a stark difference in inquiry efficiency in Table 3. Models equipped with the Inquiry Guidance Mechanism continuously improved with each interaction, achieving 100% inquiry efficiency. Conversely, models lacking this guidance stagnated after the second round, with their efficiency dropping to 67%. These findings prove that the Inquiry Guidance Mechanism is crucial for ensuring corrective momentum and efficiency, while the Classification Guidance Mechanism provides logical rigor. Model Overall Acc. Prim. Acc. Sec. Acc. Gain IG + CG 100.0 100.0 100.0 +100.0 IG 62.0 81.4 62.8 +31.8 CG 57.8 80.6 59.3 +26.4 NG 45.3 73.3 48.1 +18.6 Table 2: Triage Accuracy Comparison Across Guidance Strategy Configurations. IG+CG represents our model (Inquiry Guidance + Classification Guidance), IG: Inquiry Guidance only, CG: Classification Guidance only, NG: No Guidance. Model Configuration Effective Inquiry Rounds (%) IG + CG 100% (3 of 3) IG 100% (3 of 3) CG 67% (2 of 3) NG 67% (2 of 3) Table 3: Inquiry Efficiency of Different Guidance Strategies.


### References


a Kolosova, O.; and Osipova, V . V . 1996. [The classification of headache]. Zhurnal nevrologii i psikhiatrii imeni S.S. Korsakova, 96 3: 8–11. Awofala, T.; and Oworah, S. 2024. Data driven strategies to combat chronic diseases globally. GSC Advanced Research and Reviews, 21 (03), 235-240. Behar, J. A.; Levy, J.; and Celi, L. A. 2023. Generalization in medical AI: a perspective on developing scalable models. ArXiv, abs/2311.05418. Budde, H.; Williams, G. A.; Winkelmann, J.; Pfirter, L.; and Maier, C. B. 2021. The role of patient navigators in ambulatory care: overview of systematic reviews. BMC health services research, 21(1): 1166. Cui, L.; Wang, C.; guo Wu, Z.; Peng, D.; Huang, J.; Zhang, C.; Huang, J.; Hong, W.; Wang, Y .; Chen, J.; bang Liu, T.; Rong, H.; chen Yang, H.; and ru Fang, Y . 2019. Symptomatology differences of major depression in psychiatric versus general hospitals: A machine learning approach. Journal of affective disorders, 260: 349–360. Dehghani Soufi, M.; Samad-Soltani, T.; Shams Vahdati, S.; and Rezaei-Hachesu, P. 2018. Decision support system for

---

<!-- Page 8 -->

triage management: A hybrid approach using rule-based reasoning and fuzzy logic. International Journal of Medical Informatics, 114: 35–44. Evans, A. G.; Assi, P. E.; and Kassis, S. A. 2021. A Review of the Diagnosis and Management of Headache. JAMA, 326 10: 977. Han, S.; and Choi, W. 2024. Development of a Large Language Model-based Multi-Agent Clinical Decision Support System for Korean Triage and Acuity Scale (KTAS)-Based Triage and Treatment Planning in Emergency Departments. arXiv:2408.07531. Henkel, M.; and Stieltjes, B. 2019. Structured Data Acquisition in Oncology. Oncology, 98: 423 – 429. Hofer, I.; and Cannesson, M. 2021. AI in the Medical Response to COVID-19: A Gap Between the Hype and the Reality. ASA Monitor, 85(11): 26–27. Huang, S.-C.; Shen, L.; Lungren, M. P.; and Yeung, S. 2021. Gloria: A multimodal global-local representation learning framework for label-efficient medical image recognition. In Proceedings of the IEEE/CVF international conference on computer vision, 3942–3951. Kienbacher, C. L.; Steinacher, A.; Fuhrmann, V .; Herkner, H.; Laggner, A. N.; and Roth, D. 2022. Factors influencing door-to-triage- and triage-to-patient administration-time. Australasian Emergency Care, 25(3): 219–223. Lu, M.; Ho, B.; Ren, D.; and Wang, X. 2024. TriageAgent: Towards Better Multi-Agents Collaborations for Large Language Model-Based Clinical Triage. In Al-Onaizan, Y .; Bansal, M.; and Chen, Y .-N., eds., Findings of the Association for Computational Linguistics: EMNLP 2024 , 5747– 5764. Miami, Florida, USA: Association for Computational Linguistics. NHS Digital. 2024. Hospital Outpatient Activity 2023–24. https://digital.nhs.uk/data-and-information/publications/ statistical/hospital-outpatient-activity/2023-24. Accessed: 2025-08-02. Sharma, M.; Akhter, M. S.; Roy, S.; and Srejon, R. 2025. Future issues in global health: challenges and conundrums. International Journal of Environmental Research and Public Health, 22(3): 325. Shekhar, A. C.; Kimbrell, J.; Saharan, A.; Stebel, J.; Ashley, E.; and Abbott, E. E. 2025. Use of a large language model (LLM) for ambulance dispatch and triage. The American Journal of Emergency Medicine, 89: 27–29. Wang, H.; Li, R.; Jiang, H.; Tian, J.; Wang, Z.; Luo, C.; Tang, X.; Cheng, M. X.; Zhao, T.; and Gao, J. 2024a. BlendFilter: Advancing Retrieval-Augmented Large Language Models via Query Generation Blending and Knowledge Filtering. In Al-Onaizan, Y .; Bansal, M.; and Chen, Y .-N., eds.,Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing , 1009–1025. Miami, Florida, USA: Association for Computational Linguistics. Wang, J.; Luo, J.; Ye, M.; Wang, X.; Zhong, Y .; Chang, A.; Huang, G.; Yin, Z.; Xiao, C.; Sun, J.; and Ma, F. 2024b. Recent Advances in Predictive Modeling with Electronic Health Records. arXiv:2402.01077.
