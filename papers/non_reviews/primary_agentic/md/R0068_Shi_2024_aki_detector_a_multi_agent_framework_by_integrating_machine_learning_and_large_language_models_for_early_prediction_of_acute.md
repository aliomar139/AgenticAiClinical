---
title: "AKI-Detector: A Multi-Agent Framework by Integrating Machine Learning and Large Language Models for Early Prediction of Acute Kidney Injury in ICU."
first_author: "Shi"
year: 2024
doi: ""
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0068_Shi_2024_aki_detector_a_multi_agent_framework_by_integrating_machine_learning_and_large_language_models_for_early_prediction_of_acute.pdf"
total_pages: 10
---

# AKI-Detector: A Multi-Agent Framework by Integrating Machine Learning and Large Language Models for Early Prediction of Acute Kidney Injury in ICU.

**Authors/First Author:** Shi  
**Year:** 2024  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:**   
**Source PDF:** [R0068_Shi_2024_aki_detector_a_multi_agent_framework_by_integrating_machine_learning_and_large_language_models_for_early_prediction_of_acute.pdf](../pdf/R0068_Shi_2024_aki_detector_a_multi_agent_framework_by_integrating_machine_learning_and_large_language_models_for_early_prediction_of_acute.pdf)

---

<!-- Page 1 -->

AKI-Detector: A Multi-Agent Framework by Integrating Machine Learning 
and Large Language Models for Early Prediction of Acute Kidney Injury in ICU 
Tongyue Shi, MS1,2,3,4, Meirong Xiao, PhD Candidate1,2,3,4, Haowei Xu, PhD Candidate1,4,  
Huiying Zhao, MD5, Guilan Kong, PhD1,2,3,4,* 
1 National Institute of Health Data Science, Peking University, Beijing, China 
2 Institute of Medical Technology, Peking University Health Science Center, Beijing, China 
3 Institute for Artificial Intelligence, Peking University, Beijing, China 
4 Advanced Institute of Information Technology, Peking University, Hangzhou, China 
5 Peking University People’s Hospital, Beijing, China 
* Corresponding author: Guilan Kong, guilan.kong@hsc.pku.edu.cn 
Abstract 
Acute kidney injury (AKI) is a severe condition in the ICU, where early prediction is crucial for timely intervention 
and prevention. Traditional machine learning (ML) models lack interpretability, which limits real-world applicability. 
We propose AKI-Detector, a novel multi-agent framework that integrates structured electronic health records (EHR)-
based ML models, large language models (LLMs), and retrieval-augmented generation (RAG) to enhance clinical 
reasoning, accuracy, and interpretability of AKI prediction. The proposed AKI-Detector mitigates LLM hallucinations 
by integrating ML models and bridges the gap between algorithmic output and clinically interpretable reports. 
Evaluated on ICU data from MIMIC-IV, AKI-Detector outperformed ML models such as CatBoost and GRU, and 
achieved an accuracy of 0.827, precision of 0.672, recall of 0.542, and F1-score of 0.600 on the test cohort, 
demonstrating balanced and reliable predictive performance. This work highlights the promise of real-world big data 
and LLM-powered multi-agent systems to support trustworthy and explainable AI for clinical prediction. 
Introduction 
Acute kidney injury (AKI) is a common and critical condition in the intensive care units (ICUs), with an incidence as 
high as 30% to 50% among ICU patients1,2. It is characterized by a rapid decline in renal function and is associated 
with significantly increased morbidity, mortality, and healthcare costs3. Notably, AKI in the ICU is linked to a 
mortality rate of up to 26.9%, nearly four times higher than that of patients without AKI during their ICU stay3,4. Even 
among survivors, AKI brings long-term risks of ongoing patient vulnerability and healthcare resource utilization1,2,5. 
Current AKI diagnosis standards, such as the Kidney Disease: Improving Global Outcomes (KDIGO) criteria, depend 
on changes in serum creatinine and urine output, which are markers that typically appear after kidney injury, and thus 
miss the optimal window for early intervention6,7. Consequently, early prediction of AKI in the ICU setting is crucial 
for timely management, personalized care, and improved outcomes of AKI patients8,9. 
With the increasing availability of large-scale ICU electronic health record (EHR) data, machine learning (ML) and 
deep learning (DL) models have shown promising capabilities for early AKI prediction. They can capture temporal 
patterns and identify patients at risk. However, despite these technical advancements, the real-world clinical 
applicability of such models remains limited due to several key challenges. 
First, most ML models lack interpretability, functioning as “black boxes” that offer little explanation about how 
predictions are made, an issue that diminishes clinician trust and hinders deployment in clinical workflows10,11. Second, 
these models are typically trained only on EHR data, without incorporation of external medical knowledge such as 
clinical guidelines or textbook-based evidence, leading to potential inconsistencies with clinical experiences. 
Therefore, improving prediction accuracy only is insufficient; improving interpretability, credibility, and alignment 
with clinical knowledge are equally critical for successful AI adoption in healthcare12. 
Recently, large language models (LLMs), such as GPT-4 and DeepSeek-R1, have shown remarkable capabilities in 
natural language understanding, generation, and reasoning13,14. These capabilities have sparked a growing interest in 
applying LLMs to the medical domain, where they have been explored for clinical decision support, patient education, 
and knowledge synthesis15. LLMs offer the potential to bridge the gap between complex clinical data and human-comprehensible explanations by generating interpretable and coherent narratives from structured or semi-structured 
inputs13. However, several limitations hinder the direct application of LLMs in complicated clinical settings: LLMs 
1190

---

<!-- Page 2 -->

are trained on static pre-existing data and cannot access up-to-date medical knowledge in real time; they are prone to 
generating plausible but inaccurate outputs, known as hallucinations; and they are not inherently designed to process 
structured time-series data such as ICU monitoring records13. To address these limitations, retrieval-augmented 
generation (RAG) has emerged as a pragmatic solution16. RAG enables LLMs to dynamically retrieve and incorporate 
authoritative medical knowledge, such as clinical guidelines, textbooks, and peer-reviewed literature, into the 
generation process. By generating model outputs from verifiable sources, RAG improves interpretability, reduces 
hallucinations, and enhances the clinical reliability of LLM-driven predictions. 
To overcome the limitations of existing ML-based AKI prediction models, we propose AKI-Detector, a multi-agent framework that integrates ML, LLMs, and RAG for AKI prediction in the ICU. This framework is designed to 
simulate a collaborative diagnosis workflow by decomposing the prediction process into specialized agents. First, 
MedPrompter transforms structured EHR data into natural-language patient summaries, enabling LLMs to perform 
contextual reasoning. MedReviewAgent then conducts zero-shot clinical inference based on the textual EHR, 
generating preliminary AKI predictions. In parallel, high-performing ML models are employed to generate AKI 
predictions and feature-level attributions, which are interpreted by ModelDoctorAgents to produce model-specific clinical reports. MedExpertAgent integrates these multi-source reports, identifies inconsistencies or 
uncertainties, and raises related clinical queries. These queries are handled by MedRAGAgent, which retrieves and 
synthesizes relevant information from clinical guidelines and literature, supporting evidence-based decision-making. 
Ultimately, MedExpertAgent synthesizes all outputs into a final clinical prediction with interpretable explanations 
and actionable recommendations. 
Main contributions of this study are as follows: (1) AKI-Detector, the first multi-agent framework that seamlessly 
combines ML, LLMs, and RAG for early AKI prediction with enhanced clinical interpretability and trustworthiness. 
(2) A modular and collaborative system, where agents specialize in data processing, AKI prediction, explanation, 
evidence incorporation, and decision synthesis, emulating real-world clinical reasoning. (3) The proposed multi-agent 
framework is generalizable to other ICU prediction tasks and offers a practical pathway toward clinically acceptable 
AI systems in critical care settings. 
Methods 
Data source and study population 
This study utilized data from the Medical Information Mart for Intensive Care (MIMIC)-IV database, which was 
developed and maintained by the Massachusetts Institute of Technology (MIT)17. The database includes EHRs from 
patients admitted to the Beth Israel Deaconess Medical Center (BIDMC) in the United States. MIMIC-IV contains 
73,141 ICU admissions, providing comprehensive clinical data, including demographics, vital signs, laboratory test 
results, medication administration, procedures, and diagnostic records from patients admitted to the ICU between 2008 
and 2019. Access to the dataset was obtained following the required approval process, and all analyses adhered to the 
relevant ethical guidelines. 
The study population consisted of adult patients (age ≥ 18 years) who were admitted to the ICU for at least 36 hours. 
Patients with ICU stays shorter than 36 hours were excluded. AKI was diagnosed according to the KDIGO criteria6, 
defined as meeting at least one of the following conditions: (1) Serum creatinine (SCr) increase ≥ 0.3 mg/dL within 
48 hours; (2) Serum creatinine increase to ≥ 1.5 times the baseline within 7 days; (3) Urine output < 0.5 mL/kg/h for 
≥ 6 hours. The earliest time that met the above conditions was selected as the time of AKI occurrence. In this study, 
the lowest SCr value within the first 7 days of ICU admission was used as the baseline creatinine level for each patient. 
To ensure rigorous model evaluation, the MIMIC-IV dataset was randomly divided into a development cohort (70%) 
and a validation cohort (30%), stratified by AKI occurrence to maintain label distribution. The development cohort 
was used for model training, while the validation cohort served as a held-out test set to evaluate final model 
performance and generalizability. 
Data preprocessing 
Based on clinical expert recommendations and considering data missing rates, a total of 45 clinically relevant and 
commonly available variables were selected, including demographic variables such as age, gender, race, body mass 
index (BMI); comorbidities such as myocardial infarction, congestive heart failure, peripheral vascular disease, 
cerebrovascular disease, dementia, chronic pulmonary disease, rheumatic disease, peptic ulcer disease, mild liver 
disease, diabetes, paraplegia, chronic kidney disease, malignancy, severe liver disease, metastatic solid tumor, 
1191

---

<!-- Page 3 -->

acquired immune deficiency syndrome (AIDS), and the Charlson Comorbidity Index (CCI); Glasgow Coma Scale 
(GCS) scores (motor, verbal, and eye response); vital signs including heart rate, systolic blood pressure (SBP), 
diastolic blood pressure (DBP), respiratory rate, temperature, and oxygen saturation (SpO2); and laboratory test data 
including hemoglobin, platelet count, white blood cell count, anion gap, blood urea nitrogen, serum creatinine, blood 
glucose, international normalized ratio (INR), prothrombin time (PT), partial thromboplastin time (PTT), sodium, 
potassium, chloride, phosphate, magnesium, bicarbonate, calcium. 
This study aimed to predict the occurrence of AKI 12 hours in advance for ICU patients. Figure 1 defines an 
observation window of 24 hours and a prediction window of 12 hours for AKI prediction. The observation window 
collects clinical data during the patient's ICU stay, while the prediction window assesses the likelihood of AKI 
development in the next 12 hours. 
 
Figure 1. Observation and prediction windows for AKI prediction, with different sampling strategies for AKI and 
non-AKI cases. For AKI cases, the observation windows are aligned to the time of AKI onset (right-aligned). For non-AKI cases, the observation windows are aligned to the ICU admission time (left-aligned). 
For the AKI group, data were extracted from a continuous 24-hour window occurring 36 to 12 hours before AKI onset 
during the ICU stay. For the non-AKI group, data were extracted from the first 24 hours after ICU admission, ensuring 
that AKI did not occur in the following 12 hours. To fully utilize ICU monitoring data, vital signs were treated as 
time-series variables, while demographics, comorbidities, and laboratory values were considered static variables. 
Laboratory values were represented using the maximum and minimum values within the observation window. 
Time-series variables were aggregated into 12 evenly spaced time points, each representing a 2-hour interval within 
the 24-hour observation window. The mean value within each interval was used. Patients were excluded if they had 
fewer than two recorded time points for any time-series variable. Missing data in static variables were imputed using 
the Multiple Imputation by Chained Equations (MICE) method, while time-series variables were imputed using 
forward-fill and backward-fill interpolation18. 
Machine Learning Model Construction 
To support the early prediction of AKI in ICUs, we developed a series of ML models with both static and time-series 
clinical data extracted from the observation window as inputs. These ML models serve as the backbone of the 
ModelDoctorAgents in the AKI-Detector framework, providing AKI predictions and key feature importance 
insights that are further interpreted by downstream agents. 
Two categories of ML models were constructed based on the data modalities: (1) Static models, which utilize only 
cross-sectional data extracted from the observation window, including demographic variables, comorbidities, the 
maximum and minimum values of laboratory tests, and vital signs over 24 hours. The following classical ML models, 
Logistic Regression (LR), Support Vector Machine (SVM), K-Nearest Neighbors (KNN), Multilayer Perceptron 
(MLP), Random Forest (RF), and Categorical Boosting Algorithm (CatBoost) belong to this category3. These models 
were selected for their speed of training and proven effectiveness in tabular clinical data settings. (2) Hybrid static and 
time-series models, which incorporate both static variables and sequential vital signs in EHRs. In these models, static 
data were processed using a feedforward MLP encoder and concatenated with temporal embeddings extracted from 
12 time points of time-series data. We implemented the following deep learning architectures for time-series modeling: 
Gated Recurrent Unit (GRU), Long Short-Term Memory (LSTM), Convolutional Neural Network (CNN), and 
Transformer19. Each model was trained to predict whether AKI would occur in the subsequent 12 hours, given the 24-hour observation window data. 
1192

---

<!-- Page 4 -->

All model training and hyperparameter tuning were conducted exclusively on the development cohort. The loss 
function for classification tasks was binary cross-entropy. Performance was evaluated using standard metrics, 
including Area Under the Receiver Operating Characteristic Curve (AUC), precision, recall, and F1-score. After 
training, we selected the models with the top two performances, one from the static ML category and one from the 
hybrid time-series category, based on their AUC values on the validation cohort. These two types of models were 
integrated into the AKI-Detector framework as ModelDoctorAgents, responsible for generating predictions 
and explaining the influence of key variables on AKI via feature importance analysis. By incorporating multiple model 
architectures with complementary strengths, we aimed to enhance the robustness, generalizability, and interpretability 
of AKI prediction models. This ensemble approach mitigates biases associated with any single model and enables the 
framework to provide multi-perspective explanations for clinicians. 
Multi-Agent Framework: AKI-Detector Architecture 
To address the challenges of clinical interpretability, trustworthiness, and knowledge retrieval in AKI prediction, we 
propose AKI-Detector, a modular multi-agent framework that integrates ML, LLMs, and RAG for clinically 
explainable AKI prediction in the ICU. The architecture comprises six collaborative agents, each with a distinct 
responsibility, forming an interpretable reasoning pipeline from structured data to clinical decision support. 
MedPrompter: Clinical Narrativization Agent 
This agent converts each patient's structured EHR data into a readable, medically contextualized summary in natural 
language for downstream LLM processing. It incorporates demographic and clinical variables (e.g., lab values, vital 
signs, comorbidities), their reference ranges, and units20. This agent bridges the gap between structured data and 
language-based reasoning. 
Input: Patient i’s EHR data 𝑋!. 
Output: Natural language summary EHRText! = MedPrompter(𝑋!). 
MedReviewAgent (MRA): Zero-Shot Reasoning Agent 
Using the narrative summary, this LLM-based agent performs a zero-shot prediction of AKI risk, highlights possible 
mechanisms and risk factors, and generates a preliminary clinical explanation. 
Input: EHRText!. 
Output: LLM-generated zero-shot report ReportMRA,! = LLM(roleMRA, promptMRA, EHRText!). 
ModelDoctorAgents (MDAs): ML Result Explainer Agents 
Each ModelDoctorAgent represents a selected machine learning model 𝑀& (e.g., ML models selected in this study 
were CatBoost and GRU, j = 1 or 2). It generates AKI risk scores, identifies top predictive features, and uses LLMs 
to explain the prediction results in a clinical context. Each ML model produced an AKI risk score (ARS) reflecting 
the predicted AKI outcome, along with a key feature importance (KFI) list highlighting the top 10 contributing features 
ranked by normalized importance values. Model confidence scores (MCS) are approximated using model AUCs. 
Inputs: Structured EHR data 𝑋!, label 𝑦!, Natural language summary EHRText!,  
ML outputs: ARS!
(&), KFI!
(&), MCS(&) = 𝑀&(𝑋!). 
Output: ReportMDA,!
(&)
= LLM >roleMDA, promptMDA, EHRText!, ARS!
(&), KFI!
(&), MCS(&)? (𝑓𝑜𝑟 𝑗 = 1, 2) . 
MedRAGAgent (RAG): Medical Knowledge Retrieval Agent 
This agent receives the question list and retrieves supporting or contradicting medical evidence from a curated domain-specific knowledge base, which includes guidelines, textbooks, and peer-reviewed studies. Passages are indexed using 
an embedding model (Zhipu-Embedding-3) and retrieved via dense similarity search. 
Input: QueryList!. 
Output: RAGResponse! = LLM(roleRAG, promptRAG, QueryList!). 
MedExpertAgent (MEA): Reasoning Coordinator Agent 
This coordinator agent integrates outputs from MedReviewAgent and ModelDoctorAgents, compares 
predictions, identifies conflicts, and formulates clinical questions when ambiguity arises. It coordinates final decision-making and oversees knowledge validation. 
1193

---

<!-- Page 5 -->

Input: All intermediate reports ReportMRA,!, ReportMDA,! 
(&)
(𝑓𝑜𝑟 𝑗 = 1, 2), Narrative summary EHRText!. 
Output: QueryList! = LLM >roleGenQueries, promptGenQueries, ReportMRA,!, {ReportMDA,!
(&)
, 𝑓𝑜𝑟 𝑗 = 1, 2}?. 
Finally, MedExpertAgent synthesizes LLM-based reasoning, ML outputs, and evidence from RAG to produce a 
structured, evidence-based AKI prediction report. The report contains risk assessment, reasoning clue, and actionable 
recommendations. 
Input: AllReports! ({ReportMDA,!
(&)
} (𝑓𝑜𝑟 𝑗 = 1, 2), ReportMRA,!), and RAGResponse!. 
Output: AKIReportFinal,! = LLMRroleMedExpertAgent, promptMedExpertAgent, AllReports!, RAGResponse!S. 
In this study, we employed DeepSeek-R1 as the underlying LLM to support clinical reasoning and report generation 
across multiple agents21. DeepSeek-R1 is an open-source LLM with 671 billion parameters, offering exceptional 
scalability and adaptability for complex clinical tasks. Its advanced architecture ensures high accuracy and efficiency 
in processing various types of data. We accessed DeepSeek-R1 via a secure application programming interface (API) 
by VolcEngine. 
 
Figure 2. Design of the multi-agent framework AKI-Detector. 
Model Evaluation Metrics and Experiment Design 
To evaluate the predictive performance of our proposed multi-agent framework AKI-Detector, we employed 
multiple quantitative metrics, including AUC, accuracy, recall, precision, and F1-score. These metrics can help 
comprehensively assess the correctness of AKI predictions in imbalanced clinical datasets. 
We conducted a series of comparative experiments using a test cohort of 300 ICU patients sampled from the MIMIC-IV database. Among them, 111 patients were labeled as AKI positive and 189 as non-AKI (a positive ratio of 37%), 
1194

---

<!-- Page 6 -->

similar to the real-world class distribution in ICUs. The goal was to predict whether AKI would occur within the next 
12 hours based on the prior 24-hour observation window. 
To comprehensively evaluate each component and the overall effectiveness of the AKI-Detector framework, we 
designed the following experimental groups: 
(1) Individual ML Models: Each ML model (e.g., CatBoost, GRU) was tested independently on the 300-patient 
cohort. Prediction results and top-ranked feature attributions were recorded for subsequent analysis. 
(2) Zero-Shot LLM Inference: The LLM-based MedReviewAgent performed zero-shot inference using the 
natural language EHR text generated by MedPrompter, without access to structured features or external 
knowledge. It produced AKI predictions and explanatory reports based solely on the EHR narrative. 
(3) AKI-Detector without MedReviewAgent: To assess the contribution of LLM-based zero-shot reasoning, we 
removed MedReviewAgent from the AKI-Detector pipeline. Final decisions were made by 
MedExpertAgent based on predictions and explanations from the ModelDoctorAgents, supported by 
medical knowledge retrieved via MedRAGAgent. 
(4) Full AKI-Detector Framework: The complete multi-agent pipeline, integrating MedPrompter, 
MedReviewAgent, ModelDoctorAgents (two best-performing ML models), MedExpertAgent, and 
MedRAGAgent, was evaluated. MedExpertAgent aggregated and coordinated the reasoning of all agents, 
generated clinical queries, retrieved external evidence, and issued a final AKI prediction with explanations and a 
confidence level. 
Each experiment was conducted under consistent conditions using the same patient cohort. In addition to performance 
comparison, we also analyzed the consistency and disagreement among agents, especially the results between ML 
predictions and LLM-generated reasoning. In cases of prediction conflicts, we evaluated how RAG-based medical 
evidence aided MedExpertAgent in resolving uncertainty and enhancing clinical trustworthiness. 
Results 
Patient Description 
We initially extracted 73,141 ICU admissions from the MIMIC-IV database. According to the AKI criteria in the 
KDIGO guideline, 28,189 patients met the definition of ICU-acquired AKI. To ensure reliable observation windows, 
we excluded AKI patients whose diagnosis occurred within the first 36 hours of ICU stay, resulting in 4,358 AKI-positive samples. For the non-AKI group, we excluded ICU stays shorter than 36 hours, retaining 22,546 samples. 
After applying these inclusion and exclusion criteria, the final dataset comprised 26,327 samples. We randomly split 
the data into a 7:3 ratio, resulting in a development cohort of 18,428 samples and a validation cohort of 7,899 samples. 
Both cohorts maintained a consistent AKI incidence rate of 16%. 
 
Figure 3. AUC of ML models. (A) 6 models with static data inputs, and (B) 4 hybrid models with static and time 
series data inputs. 
1195

---

<!-- Page 7 -->

Table 1. Performance of ML models on the validation cohort. 
ML Model 
AUC 
Accuracy 
Precision 
Recall 
F1-Score 
LR 
0.804  
0.850  
0.598  
0.176  
0.272  
SVM 
0.801  
0.853  
0.801  
0.099  
0.177  
KNN 
0.741  
0.841  
1.000  
0.005  
0.009  
MLP 
0.762  
0.820  
0.430  
0.394  
0.411  
RF 
0.820  
0.849  
0.791  
0.069  
0.127  
CatBoost 
0.829  
0.860  
0.718  
0.199  
0.311  
GRU 
0.844  
0.864  
0.615  
0.392  
0.479  
LSTM 
0.819  
0.855  
0.580  
0.327  
0.418  
CNN 
0.843  
0.866  
0.635  
0.367  
0.465  
Transformer 
0.824  
0.858  
0.603  
0.321  
0.419  
Performance of ML Models 
We first evaluated the performance of seven commonly used ML models based on static features from the ICU EHR 
data. These models included LR, SVM, KNN, MLP, RF, and CatBoost. The results are summarized in Table 1. Among 
these models, CatBoost achieved the highest area under the ROC curve (AUC) value of 0.829. To incorporate temporal 
dynamics, we further constructed deep learning models that integrated time-series vital signs with static features, 
including GRU, LSTM, CNN, and Transformer-based architectures. These models used shared MLP embeddings for 
static data and sequence encoders for temporal data inputs. As shown in Table 1, GRU achieved the highest AUC 
(0.844), followed by CNN (0.843). GRU also performed better in terms of F1-score (0.479), making it the preferred 
time-series model for integration into our multi-agent framework. 
Interpretability Analysis of ML Models 
In addition to prediction performance evaluation of ML models, we further conducted a detailed interpretability 
analysis on the two best-performing models selected for AKI-Detector, CatBoost (Model 1) and GRU-based 
temporal model (Model 2), based on their respective AUC values and complementary structural advantages. 
For Model 1 (CatBoost), the top ten features contributing to AKI prediction were ranked based on SHapley Additive 
exPlanations (SHAP)-derived importance scores22. The most influential variable was the maximum phosphate level, 
followed by the minimum magnesium level, minimum bicarbonate level, and maximum potassium level, among other 
features. Electrolyte-related variables such as calcium, sodium, and phosphate consistently appeared in the top-ranked 
features, aligning with existing knowledge regarding metabolic disturbances in AKI pathophysiology. For Model 2 
(GRU), which integrates both static and time-series EHR data, the interpretability reports were divided into three 
components: Static Feature Importance: The top static contributors included the maximum phosphate level, minimum 
hemoglobin level, maximum platelet count, and minimum magnesium level, among other static features, suggesting 
that electrolyte balance, hematological parameters, and coagulation indicators are critical in AKI risk stratification. 
Temporal Importance of Time Steps: Among the 12 two-hour time steps within the 24-hour observation window, the 
most informative intervals were identified as Time Point 0 (0–2h), Time Point 1 (2–4h), Time Point 6 (12–14h), and 
Time Point 7 (14–16h). These time frames may capture early physiological deterioration or subtle clinical signs that 
precede the onset of AKI. Temporal Feature Importance: The most influential time-series variables were respiratory 
rate, oxygen saturation, heart rate, diastolic and systolic blood pressure, and temperature, highlighting the importance 
of cardiorespiratory stability and thermoregulation in the early detection of AKI. 
Overall Comparison of AKI-Detector Framework and Baselines 
We conducted a comprehensive comparison on a randomly held-out test cohort of 300 ICU patients in the validation 
cohort. This design serves as an implicit ablation study, revealing the incremental benefits of integrating multi-agent 
components. Table 2 compares the following methods: CatBoost-based ModelDoctorAgent (best static ML 
model), GRU-based ModelDoctorAgent (best static and time-series hybrid model), LLM zero-shot inference, 
w/o MedReviewAgent (AKI-Detector without LLM zero-shot agent), and AKI-Detector (full multi-agent 
framework). 
1196

---

<!-- Page 8 -->

The AKI-Detector framework achieved the highest accuracy (0.827), precision (0.672), and F1-score (0.600), 
indicating a more balanced and clinically trustworthy prediction. Notably, while the LLM zero-shot inference showed 
relatively high recall (0.500), its poor precision (0.180) led to a substantially lower F1-score (0.265), underscoring the 
risk of hallucination when the LLM lacks external validation. 
Among the evaluated 300 patients as the test cohort, ML Models 1 and 2 produced inconsistent AKI predictions in 59 
cases, accounting for 19.67% of the dataset. In these inconsistent cases, the final prediction made by the 
MedExpertAgent aligned with Model 1 in 15 instances and with Model 2 in 44 cases. This suggests that 
MedExpertAgent did not simply follow a dominant model but rather performed case-specific reasoning. 
In conflict scenarios, MedExpertAgent activated a multi-agent coordination mechanism: it first detected the 
prediction inconsistency between models, then generated clinical questions regarding controversial variables (e.g., 
platelet count, INR, or borderline electrolyte levels). These questions were forwarded to MedRAGAgent, which 
retrieved evidence from medical guidelines, textbooks, and peer-reviewed literature. Based on the returned evidence, 
MedExpertAgent evaluated the validity of each model’s reasoning, reconciled differing viewpoints, and ultimately 
produced a transparent, medical evidence-based AKI prediction report. This design demonstrates that AKI-Detector can adapt to uncertain prediction contexts by integrating both data-driven insights and external medical 
knowledge, resulting in more trustworthy and interpretable AI-based clinical decisions in critical care environments. 
These results demonstrate the advantages of integrating data-driven predictions with interpretable and medically 
validated LLM reasoning within a collaborative multi-agent system. 
Table 2. Comparative performance of AKI-Detector and baseline models on the test cohort. 
Model 
Accuracy 
Precision 
Recall 
F1-Score 
CatBoost (ModelDoctorAgent1) 
0.820 
0.645 
0.556 
0.597 
GRU (ModelDoctorAgent2) 
0.823 
0.667 
0.528 
0.589 
LLM Zero-Shot 
0.333 
0.180 
0.500 
0.265 
w/o MedReviewAgent 
0.820 
0.661 
0.514 
0.578 
AKI-Detector (full) 
0.827 
0.672 
0.542 
0.600 
Case Study: Interpretability and Reasoning in AKI-Detector 
To illustrate the practical applicability and interpretability of the AKI-Detector framework, we present a detailed 
case analysis of a 63-year-old male ICU patient with baseline diabetes and renal impairment. This patient was later 
confirmed to have developed ICU-acquired AKI. While the CatBoost model (Model 1) correctly predicted AKI with 
a high confidence score (MCS = 0.829), the GRU model (Model 2) failed to identify the risk and predicted no AKI 
risk (MCS = 0.844). MedReviewAgent, leveraging LLM reasoning based on natural language EHR summary, 
successfully flagged the patient as high-risk with a predicted probability of 0.650 and a confidence score of 0.680. 
Without the MedReviewAgent, the decision based solely on ML outputs would be incorrect. However, the full 
AKI-Detector framework, incorporating both structured model predictions and LLM-based clinical reasoning, 
successfully generated a final AKI prediction report. If we only relied on traditional ML model outputs, the system 
would have incorrectly predicted that this patient was not at risk of developing AKI. 
Here’s how it worked: MedPrompter first translated the patient’s lab and vital sign data into a readable medical 
summary for the LLM. Two ModelDoctorAgents analyzed the data. One model focused on risk factors like high 
magnesium and phosphate, while the other considered them to reflect chronic conditions instead of acute risk. Noticing 
this disagreement, MedExpertAgent flagged the conflict and asked follow-up clinical questions. MedRAGAgent 
searched trusted medical sources (like guidelines and textbooks) but found no clear evidence that those lab 
abnormalities alone could rule out AKI. MedReviewAgent looked at the patient more holistically, connecting the 
dots between diabetes, subtle lab changes, and unstable blood pressure, and suggested that AKI was still possible. 
Bringing everything together, MedExpertAgent made a cautious but high-alert decision: this patient is at risk of 
AKI, and doctors should monitor them closely. 
This case highlights how AKI-Detector leverages complementary reasoning modes, statistical prediction, natural 
language interpretation, and knowledge-based verification to deliver clinically reasonable and explainable AKI 
1197

---

<!-- Page 9 -->

predictions. It demonstrates the potential of multi-agent collaboration to resolve uncertain or conflicting prediction 
outputs and improve clinician trust in AI model recommendations. 
Discussion 
In this study, we proposed AKI-Detector, a multi-agent framework that integrates structured EHR data, ML 
models, LLMs, and RAG to enable the early prediction of AKI in ICUs. Compared to standalone ML models and 
zero-shot LLM reasoning, AKI-Detector achieved better overall performance while generating structured, 
clinically meaningful, and explainable reports grounded in model features and medical domain knowledge. 
A significant strength of AKI-Detector lies in its ability to reconcile uncertain or conflicting predictions from 
multiple agents. Through the MedExpertAgent, the system identifies disagreements, generates specific clinical 
questions, and retrieves evidence via the MedRAGAgent to achieve final decisions with reasonable explanations. The 
above case analysis illustrates how this multi-agent coordination enabled the system to correctly identify high-risk 
patients that a GRU model misclassified, showcasing its robustness under uncertainty. 
Although previous work has explored ML for ICU risk prediction and LLMs for medical question answering, few 
studies have addressed the integration of structured EHR data, ML outputs, LLM-based reasoning, and verifiable 
medical evidence in a unified framework. Unlike earlier multi-agent systems that focus on unstructured tasks, AKI-Detector bridges this gap by embedding clinical reasoning into the ICU prediction workflow, aligning AI model 
outputs with real-world diagnosis logic23-26. 
The proposed interpretable multi-agent framework facilitates clinical adoption. The ModelDoctorAgents provide 
structured explanations with confidence scores and key features; MedReviewAgent mimics physician-style 
reasoning based on EHR narratives; MedRAGAgent verifies explanations against clinical guidelines and literature; 
and MedExpertAgent synthesizes all outputs into a coherent, traceable decision report. This mirrors the procedure 
of multidisciplinary discussions in clinical practice, helping clinicians better understand and trust the model’s 
recommendations. 
Nonetheless, this study has several limitations. For example, the multi-agent framework was developed and tested on 
a single-center dataset, and external validation is required. LLM performance depends on prompt design and retrieval 
quality, and only one LLM was evaluated. The current knowledge base used in the RAG component is static and 
curated from recent authoritative sources, which may limit the long-term accuracy of retrieved explanations. The 
future versions will incorporate mechanisms for regular updates to ensure continued relevance. The test cohort was 
limited to 300 patients, and the prediction task was restricted to a 12-hour horizon. Future work will involve dynamic 
prediction, more data modalities (e.g., clinician notes, imaging), multi-center validation, and self-evolving agents to 
further enhance agent collaboration and clinical applicability. 
Conclusions 
This study presents AKI-Detector, a novel multi-agent framework that integrates ML, LLMs, and RAG to support 
early prediction of AKI in ICU settings. By combining structured EHR-based modeling, temporal feature analysis, 
zero-shot LLM reasoning, and evidence-backed medical knowledge retrieval, AKI-Detector delivers not only 
accurate AKI prediction but also human-readable and explainable reports that can align with clinical domain 
knowledge. Through coordinated interaction among agents, the framework is capable of resolving uncertain or 
conflicting model outputs, generating medical knowledge-grounded explanations, and enhancing trustworthiness for 
AI-driven clinical decisions. Our experimental results demonstrate that AKI-Detector achieves improved 
predictive performance compared to individual models and LLMs, while offering good interpretability and reasoning 
transparency. These findings highlight the potential of LLM and big data-powered multi-agent systems to bridge the 
gap between algorithmic predictions and real-world clinical workflows. Future work will focus on extending the 
framework across different disease areas, expanding data modalities, and adapting it to broader ICU clinical 
predictions. 
Acknowledgments 
This study was supported by the National Natural Science Foundation of China under Grant No. 82372095; Zhejiang 
Provincial Natural Science Foundation of China under Grant No. LZ22F020014; and Humanities and Social Science 
Project of the Ministry of Education of China under Grant No. 22YJA630036. 
1198

---

<!-- Page 10 -->

References 
1. 
Ronco C, Bellomo R, Kellum JA. Acute kidney injury. The Lancet 2019; 394(10212): 1949-64. 
2. 
Kellum JA, Romagnani P, Ashuntantang G, Ronco C, Zarbock A, Anders H-J. Acute kidney injury. Nature 
reviews Disease primers 2021; 7(1): 1-17. 
3. 
Lin Y, Shi T, Kong G. Acute Kidney Injury Prognosis Prediction Using Machine Learning Methods: A 
Systematic Review. Kidney Medicine 2024: 100936. 
4. 
Hoste EA, Bagshaw SM, Bellomo R, et al. Epidemiology of acute kidney injury in critically ill patients: the 
multinational AKI-EPI study. Intensive care medicine 2015; 41: 1411-23. 
5. 
Liu KD, Goldstein SL, Vijayan A, et al. Aki!now initiative: Recommendations for awareness, recognition, and 
management of aki. Clinical Journal of the American Society of Nephrology 2020; 15(12): 1838-47. 
6. 
Kellum JA, Lameire N, Aspelin P, et al. Kidney disease: improving global outcomes (KDIGO) acute kidney 
injury work group. KDIGO clinical practice guideline for acute kidney injury. Kidney international supplements 
2012; 2(1): 1-138. 
7. 
Ostermann M, Bellomo R, Burdmann EA, et al. Controversies in acute kidney injury: conclusions from a Kidney 
Disease: Improving Global Outcomes (KDIGO) Conference. Kidney international 2020; 98(2): 294-309. 
8. 
Feng Y, Wang AY, Jun M, et al. Characterization of risk prediction models for acute kidney injury: a systematic 
review and meta-analysis. JAMA Network Open 2023; 6(5): e2313359-e. 
9. 
Shi T, Lin Y, Zhao H, Kong G. Artificial intelligence models for predicting acute kidney injury in the intensive 
care unit: a systematic review of modeling methods, data utilization, and clinical applicability. JAMIA Open 2025; 
8(4): ooaf065. 
10. Nasarian E, Alizadehsani R, Acharya UR, Tsui K-L. Designing interpretable ML system to enhance trust in 
healthcare: A systematic review to proposed responsible clinician-AI-collaboration framework. Information 
Fusion 2024: 102412. 
11. Shi T, Xu H, Ma J, Kong G. ICU-TGNN: A Hybrid Multitask Transformer and Graph Neural Network Model 
for Predicting Clinical Outcomes of Patients in the ICU.  2024 IEEE International Conference on Systems, Man, 
and Cybernetics (SMC); 2024: IEEE; 2024. 
12. Singhal K, Azizi S, Tu T, et al. Large language models encode clinical knowledge. Nature 2023; 620(7972): 172-80. 
13. Thirunavukarasu AJ, Ting DSJ, Elangovan K, Gutierrez L, Tan TF, Ting DSW. Large language models in 
medicine. Nature medicine 2023; 29(8): 1930-40. 
14. Zhao WX, Zhou K, Li J, et al. A survey of large language models. arXiv preprint arXiv:230318223 2023; 1(2). 
15. Shi T, Ma J, Yu Z, et al. Stochastic Parrots or ICU Experts? Large Language Models in Critical Care Medicine: 
A Scoping Review. arXiv preprint arXiv:240719256 2024. 
16. Lewis P, Perez E, Piktus A, et al. Retrieval-augmented generation for knowledge-intensive nlp tasks. Advances 
in neural information processing systems 2020; 33: 9459-74. 
17. Johnson AE, Bulgarelli L, Shen L, et al. MIMIC-IV, a freely accessible electronic health record dataset. Scientific 
data 2023; 10(1): 1. 
18. Royston P, White IR. Multiple imputation by chained equations (MICE): implementation in Stata. Journal of 
statistical software 2011; 45: 1-20. 
19. Wang F, Casalino LP, Khullar D. Deep learning in medicine—promise, progress, and challenges. JAMA internal 
medicine 2019; 179(3): 293-4. 
20. Zhu Y, Wang Z, Gao J, et al. Prompting large language models for zero-shot clinical prediction with structured 
longitudinal electronic health record data. arXiv preprint arXiv:240201713 2024. 
21. Guo D, Yang D, Zhang H, et al. Deepseek-r1: Incentivizing reasoning capability in llms via reinforcement 
learning. arXiv preprint arXiv:250112948 2025. 
22. Lundberg S. A unified approach to interpreting model predictions. arXiv preprint arXiv:170507874 2017. 
23. Wang Z, Zhu Y, Zhao H, et al. ColaCare: Enhancing Electronic Health Record Modeling through Large 
Language Model-Driven Multi-Agent Collaboration. arXiv preprint arXiv:241002551 2024. 
24. Li J, Lai Y, Li W, et al. Agent hospital: A simulacrum of hospital with evolvable medical agents. arXiv preprint 
arXiv:240502957 2024. 
25. Tang X, Zou A, Zhang Z, et al. Medagents: Large language models as collaborators for zero-shot medical 
reasoning. arXiv preprint arXiv:231110537 2023. 
26. Qiu J, Lam K, Li G, et al. LLM-based agentic systems in medicine and healthcare. Nature Machine Intelligence 
2024; 6(12): 1418-20. 
 
1199

---
