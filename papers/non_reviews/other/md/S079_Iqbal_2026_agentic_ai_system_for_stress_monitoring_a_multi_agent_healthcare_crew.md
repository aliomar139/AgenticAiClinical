---
title: "Agentic AI System for Stress Monitoring: A Multi-agent Healthcare Crew"
first_author: "Iqbal"
year: 2026
doi: "10.1007/s44196-026-01215-0"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/S079_Iqbal_2026_agentic_ai_system_for_stress_monitoring_a_multi_agent_healthcare_crew.pdf"
total_pages: 14
---

# Agentic AI System for Stress Monitoring: A Multi-agent Healthcare Crew

**Authors/First Author:** Iqbal  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1007/s44196-026-01215-0  
**Source PDF:** [S079_Iqbal_2026_agentic_ai_system_for_stress_monitoring_a_multi_agent_healthcare_crew.pdf](../pdf/S079_Iqbal_2026_agentic_ai_system_for_stress_monitoring_a_multi_agent_healthcare_crew.pdf)

---

<!-- Page 1 -->

RESEARCH
International Journal of Computational Intelligence Systems
International Journal of Computational Intelligence Systems           (2026) 19:95 
https://doi.org/10.1007/s44196-026-01215-0
Agentic AI System for Stress Monitoring: A Multi-agent 
Healthcare Crew
Talha Iqbal · Edward Curry · Ihsan Ullah
Received: 19 August 2025 / Revised: 26 November 2025 / Accepted: 4 February 2026
© The Author(s) 2026
Abstract
Chronic stress poses serious health risks, but traditional detection methods like self-reporting or infrequent 
assessments lack timeliness and personalisation. Reactive and rigid AI systems further limit adaptability and 
contextual accuracy, leading to false positives and reduced clinical trust in connected healthcare. Agentic AI 
represents a paradigm shift by integrating autonomous decision-making, dynamic planning, and adaptive rea­
soning to operate with minimal human intervention. These systems possess real-time situational awareness, set 
goals, and refine strategies through self-reflection and memory, making them adaptable across robotics, autono­
mous vehicles, and decision-support systems. This study explores a multi-agent crew framework with a model 
agent and a clinical summary agent for real-time monitoring and personalised detection of chronic stress using 
physiological signals (heart rate and respiratory rate) from the Stress-Predict dataset collected via wearable 
sensors from 35 participants. The model agent autonomously processes data, extracts features, classifies stress 
levels using Random Forest and AdaBoost, and applies dynamic thresholding for personalised abnormal stress 
detection. When stress exceeds the threshold, the clinical summary agent generates a structured clinical report 
using the Mistral model from Ollama, providing insights and recommendations for stress management. On the 
binary classification task, Random Forest averaged 97% accuracy compared to 82% for AdaBoost. Dynamic 
thresholding distinguished acute from chronic stress, generating reports for 61% of participants. This research 
shows how agentic AI enhances personalised healthcare, improves early stress detection, and addresses trans­
parency and ethics. It serves as a foundation for advancing remote patient monitoring and personalised health­
care interventions by integrating them within a healthcare dataspace.
Keywords  Multi-agent · Agentic AI · Signal-processing · Healthcare · Ethics · Dataspaces
1  Introduction
Agentic Artificial Intelligence (Agentic AI) is an emerging area in the field of AI, characterised by the develop­
ment of autonomous systems capable of independently pursuing complex objectives/goals with minimal human 
intervention [1]. These systems are designed not only to set and refine their own goals but also to formulate and 
execute multi-step strategies, leveraging different tools and resources to optimise task completion. Unlike the 
traditional AI method that works on structured instructions and close oversight, these systems have the capacity 
1 3

---

<!-- Page 2 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
for dynamic adaptions, enabling them to adjust their actions in response to evolving environmental conditions or 
unforeseen challenges without any human-in-the-loop, to achieve them. This adaptability enhances their opera­
tional autonomy and allows for more efficient problem-solving across diverse contexts [2]. Moreover, Agentic 
AI systems are engineered to ensure the accuracy, clarity, and relevance of their output, thereby facilitating the 
attainment of user-defined objectives. Their versatility lies in their ability to apply their reasoning and adaptive 
capabilities to a wide range of tasks and environments, making them highly flexible and robust solutions in com­
plex real-world applications.
Industries such as healthcare are rapidly shifting towards the adaptability of AI-based systems to help in critical 
decision-making. Literature highlights that stress is related to the top 6 leading causes of death globally, includ­
ing high blood pressure, diabetes, cardiovascular-related diseases, stroke, and suicide [3]. Continuous stress 
monitoring represents a proactive approach to health management. It not only helps in the early identification of 
stress-related diseases but also empowers individuals with actionable insights that can lead to improved well-being and enhanced quality of life (QoL) [4]. In recent years, various agentic AI systems have been proposed, 
demonstrating a wide range of applications within the healthcare domain [5–8]. In this paper, we have designed 
an agentic AI system that monitors the stress levels of the patients and provides medical reports on the abnormal 
patterns seen in their physiological signals collected through a Photoplethysmography (PPG) sensor. The pro­
posed system has the key features of an agentic AI system, including autonomous operation, dynamic planning 
and reasoning, self-reflection, and a memory module, and the automated generation of comprehensive clinical 
reports using a large language model, thereby supporting improved patient care and timely interventions in the 
case of any adverse event.
The rest of the paper is organised as follows: An overview of the relevant literature and related work is pre­
sented in Sect. 2. Section 3 outlines the problem and motivation of the proposed study. Section 4 describes the 
methodology adopted for designing the multi-agent system, the dataset and classification model used, and key 
features of the developed system. Section 5 reports the classification results and performance of the developed/
proposed system. Section 6 highlights key features that make the proposed system an Agentic Framework, along 
with the limitations and ethical considerations. Finally, Sect. 7 concludes the paper with a discussion on the limi­
tations and future improvements to make the proposed system deployable in healthcare settings.
2  Related Work
Recent advancements in artificial intelligence have shifted from predictive systems to agentic intelligence, 
enabling autonomous decision-making, reasoning, and collaboration in healthcare workflows. Suura [7] dem­
onstrated early evidence of agentic AI systems in organ health management, highlighting their ability to detect 
transplant rejection before clinical manifestation. Similarly, Sudarshan et al. [8] proposed agentic LLM work­
flows that generate patient-friendly medical reports, bridging the gap between clinical communication and patient 
understanding. Beyond these developments, the application of traditional machine learning to mental health 
prediction and stress assessment has also gained attention. Madububambachu et al. [9] reviewed machine learn­
ing models to predict mental health outcomes, reporting improvements in early intervention and treatment plan­
ning. Xiang et al. [10] used physiological signals to predict stress episodes, showing robust performance across 
diverse populations. Daza et al. [11] provided a systematic review of stress forecasting techniques, identifying 
data imbalance and personalisation as major challenges. Lazarou et al. [12] classified mental stress levels using 
physiological data such as heart rate and respiration, highlighting the importance of multimodal sensing for reli­
able prediction.
More recently, studies have connected agentic reasoning to intelligent health monitoring systems. Nisa et al. 
[13] reviewed the evolution of agentic AI, outlining its capability to learn from context, reason autonomously, and 
interact adaptively with users. Hosseini and Seilani [1] discussed how agentic AI contributes to building smart 
healthcare ecosystems by integrating sensor data, clinical knowledge, and contextual awareness for personalised 
1 3
2   95 
 
Page 2 of 14

---

<!-- Page 3 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
patient management. Together, these works indicate a convergence between agentic AI and physiological signal-based prediction, paving the way for intelligent, context-aware healthcare systems that can both predict and 
intervene.
3  Problem Statement and Motivation
Chronic stress is a health problem that can lead to many adverse physical and psychological outcomes. Tradi­
tional methods for stress detection and management often rely on self-reporting or infrequent clinical assess­
ments, which lack timeliness and personalisation [14]. Conventional AI systems mostly operate reactively or 
statically, offering limited adaptability to individual differences. These methods also struggle with the contextual 
interpretation of physiological data and result in frequent false positives, thus reducing the trust and clinical use­
fulness of such systems, especially in connected healthcare settings.
Agentic AI represents a transformative opportunity to bridge these gaps. By equipping AI systems with auton­
omous decision-making, dynamic planning, and adaptive reasoning capabilities, agentic AI can significantly 
reduce the need for constant human oversight. Such systems can not only process physiological data in real-time 
but also set personalised thresholds, learn from ongoing observations, and proactively generate clinical insights.
The proposed study is motivated by the urgent need to move beyond static, one-size-fits-all solutions toward 
adaptive, patient-centric care. The objectives of this study are: 
1.	Develop an autonomous system capable of continuous real-time stress monitoring, ensuring timely detection 
and response to abnormal stress patterns in critical environments.
2.	Implement dynamic threshold based on individual physiological baseline readings to enable personalised 
stress detection, improving accuracy and reducing false positive and negative alarms.
3.	Design a multi-agent crew framework that minimises manual inputs/triggering, enabling scalable, autonomous 
stress monitoring suitable for remote (resource-constrained) and clinical/healthcare settings.
Figure 1 shows the end-to-end pipeline of the proposed agentic crew for stress monitoring using wearable sen­
sors. The pipeline employs Empatica E4 sensors to collect heart and respiratory rate data, which are processed by 
a model agent for stress level classification. Adaptive thresholding enables personalised stress detection, trigger­
ing a local clinical summary agent if stress exceeds baseline, while ongoing monitoring refines thresholds with 
passive data logging.
4  Methods
4.1  Dataset
For our experiment, we have used the publicly available Stress-Predict dataset [15]. This dataset was collected 
and open-sourced by [14] through a pilot study involving 35 participants who underwent a series of stress-induc­
ing tasks while wearing an Empatica E4 wrist-worn watch equipped with PPG sensors. The study protocol is 
shown in Fig. 2 and includes the Stroop Colour Word Test, Trier Social Stress Test (TSST), and Hyperventilation 
Provocation Test, interspersed with rest periods to establish baseline readings. Self-reported stress levels were 
recorded using standardised questionnaires (the Perceived Stress Scale (PSS) [16] and/or State-Trait Anxiety 
Inventory (STAI) [17]), providing both subjective and objective stress indicators. In the dataset, the physiological 
signal included heart and respiratory rates annotated with stress/non-stress labels. A descriptive analysis of the 
dataset is tabulated in Table 1.
1 3
3
Page 3 of 14 
   95

---

<!-- Page 4 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
Fig. 2  Dataset collection protocol. The protocol had three stress-triggering tasks along with 5-min rest periods. Additionally, 
two sessions were conducted to get the stress score using the gold standard PSS and STAI questionnaires. Figure reproduced 
with permission from [14]
 
Fig. 1  Comprehensive work­
flow of the proposed Agentic 
AI system for stress monitor­
ing, illustrating a coordinated 
multi-agent healthcare frame­
work. The process enables 
autonomous detection from 
wearable biosignals, adaptive 
personalised thresholds, and 
seamless clinician-oriented 
reporting using physiological 
data
 
1 3
4   95 
 
Page 4 of 14

---

<!-- Page 5 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
4.2  Classification Model
In our experiment, we used the ensemble learning models, including the Random Forest (RF) and AdaBoost 
models, as a stress classifier. These models are particularly well-suited for our dataset due to their robustness in 
handling complex, non-linear relationships inherent in physiological data (heart rate and respiratory rate). The 
RF builds multiple decision trees and aggregates their output, effectively reducing over-fitting and enhancing 
generalisation compared to single decision tree models [10]. The AdaBoost model operates by iteratively com­
bining multiple weak learners, assigning greater weights to misclassified instances, thereby constructing a robust 
ensemble model that improves overall classification performance [18]. Both of these methods are especially 
valuable when dealing with physiological signals, which are often noisy and subject to individual variability. 
Moreover, these methods can handle high-dimensional data and multi-model features without extensive pre-processing and are resilient to missing data and outliers, which makes them the ideal method to be used with real-world physiological datasets where signal loss or artefacts may occur. Figure 3 depicts the workflow of the RF 
model, while Fig. 4 shows the simplified version of the AdaBoost algorithm. For the reproducibility of the results, 
Fig. 3  The workflow of the simplified Random Forest Model as a stress Classifier, illustrating tree formation and final output 
prediction scoring using the voting technique. Here, positive value refers to the baseline, while negative values correspond 
to stress values
 
Parameter
Values
Sample Size
35 participants
Demographics
25 Women; 10 Men
Mean Age
32 (± 8.2) years
Study Duration
1 h
Data Collected
50–55 min (approx)
Physiological Signals
Heart rate and Respiratory Rate
Number of Samples
3308 per participants
Table 1  Descriptive analysis 
of the stress-predict dataset
 
1 3
5
Page 5 of 14 
   95

---

<!-- Page 6 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
we would like to highlight that the n_estimator value for RF and AdaBoost was set to 100 and 50,000, with the 
random_state value 42, respectively. The parameter n_estimators in ensemble classifiers such as Random Forest 
and AdaBoost defines the number of individual decision trees constructed in the ensemble. Increasing the number 
of estimators generally enhances the model’s predictive performance by reducing variance through averaging 
the outcomes of multiple trees, which helps improve generalisation to unseen data. However, larger values also 
increase computational cost and training time. Beyond being a tunable parameter, n_estimators controls the bal­
ance between bias and variance: too few estimators can cause underfitting (high bias), while too many may yield 
diminishing returns or overfitting with excessive complexity.
4.3  Proposed System Architecture: Multi-agent Crew
A multi-agent system (MAS) is a framework composed of multiple interacting agents, each capable of autono­
mous decision-making and task execution. These agents collaborate or compete to solve complex problems that 
are beyond the capabilities of a single agent, either due to the necessity of integrating broader contextual infor­
mation or the inherent complexity of the task itself. For example, a single agent can have limited computational 
power, diverse expertise, or sufficient contextual awareness to effectively address a problem. This complexity 
can arise from the need to process large volumes of data in real-time, adapt to dynamic environments, or inte­
grate multiple decision-making criteria. MAS architectures are designed to be distributed, flexible, and scalable, 
enabling dynamic interactions in real-time environments.
In our experiment, we proposed a multi-agent framework for stress monitoring to autonomously analyse physi­
ological data, detect stress patterns, provide real-time recommendations (if stress is detected), and generate com­
prehensive clinical reports (if an abnormal stress pattern is detected). This framework consists of two primary 
agents named model agent and clinical summary agent.
Fig. 4  The workflow of the 
simplified AdaBoost Model as 
a binary classifier illustrates 
the formation of weak mod­
els, and at the end, a boosting 
algorithm is formed by com­
bining all newly generated 
weak classifier rules to make 
a strong rule for prediction
 
1 3
6   95 
 
Page 6 of 14

---

<!-- Page 7 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
The model agent functions as the core analytical engine responsible for data preprocessing, stress classifica­
tion, and dynamic thresholding computation to determine abnormal stress patterns. The primary role of this 
agent is to handle the raw physiological input data (heart rate and respiratory rate) by cleaning, normalising, and 
preparing it for the model training and testing. The agent implements an RF/Adaboost classifier, which is trained 
on the preprocessed data to distinguish between stressed and non-stressed (baseline) conditions. During the test­
ing phase, the agent predicts the stress levels and calculates the stress percentage. A key feature of this agent is 
its dynamic thresholding capability. The input signal is divided into three sections, and the dynamic threshold is 
computed based on the first section’s stress profile, providing a personalised baseline. This thresholding mecha­
nism enhances the adaptability of stress detection by accounting for individual physiological variability. When 
the calculated stress percentage surpasses the dynamic threshold (i.e., when more than one-third of the input 
signal is classified as stressed), the model agent autonomously triggers the clinical summary agent to initiate the 
report generation process.
The clinical summary agent is responsible for generating comprehensive clinical summaries by leveraging an 
LLM. Upon activation by the model agent, it formulates a structured prompt that includes the descriptive analy­
sis, classification outcome, and identified abnormal stress patterns. This prompt is processed by the LLM, which 
generates an in-depth (1000 words) clinical report that includes an overall summary, detailed interpretations, and 
actionable recommendations for stress management. The report also includes figures of confusion matrices and 
original as well as predicted heart rate and respiratory rate signals to enhance the interpretability of the results. 
The final report is saved on the local drive.
The developed architecture emphasises autonomy, dynamic planning, reasoning, self-reflection, and the use of 
memory modules for adaptive decision-making, thereby enhancing the system’s responsiveness and scalability. 
Section 6.1 details each key agentic feature of the proposed system.
5  Results
The following section will summarise the results achieved by the implemented MAS for stress physiological 
stress monitoring and report generation.
5.1  Classification Models
Overall, the RF model consistently outperformed the AdaBoost model, achieving an average score of 97% across 
all the performance metrics (including accuracy, precision, recall, and F1-scores). Thus, RF was selected as the 
primary classifier within the proposed agentic AI framework to ensure robust and reliable decision-making. Table 
2 enlists the classification performance of the two classifiers along with the IDs of the participants/patients who 
were determined to have normal and abnormal stress patterns.
Classification model
Training score
Testing score
Patterns (normal/abnormal)
Random Forest
99%
97%
Normal: 2, 6, 8, 13, 16, 17, 19, 22, 23, 27, 28, 
29, 30, 31, 32, 35
Abnormal: 3, 4, 5, 7, 9, 10, 11, 12, 14, 15, 18, 
20, 21, 24, 25, 26, 33, 34
AdaBoost
90%
82%
Normal: 2, 3, 4, 9, 12, 13, 14, 16 to 32, 34, 35
Abnormal: 5, 6, 7, 8, 10, 11, 15, 33
Table 2  Performance sum­
mary of classifiers and 
classification of test set 
participants with normal and 
abnormal stress patterns
 
1 3
7
Page 7 of 14 
   95

---

<!-- Page 8 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
5.2  Framework Implementation
The proposed agentic stress analysis system integrates machine learning, data visualisation, and LLM to facili­
tate automated clinical report generation. Using Scikit-learn, an RF classifier is trained and evaluated to classify 
physiological signals related to stress levels. Matplotlib and Seaborn libraries aid in data visualisation, while the 
Dash framework enables an interactive web interface for dataset uploads (depicted in Fig. 5), model training/
testing, stress condition recommendation, and report generation. The dashboard has the following features: space 
for uploading the dataset, buttons for training and testing the classification model, and a button to generate the 
report manually, especially for the data that does not have abnormal stress patterns. Additionally, as the sharing of 
clinical datasets is one of the greatest issues in the healthcare domain, the Ollama API with the Mistral model1 is 
utilised for natural language processing to generate clinical summaries locally. To ensure that the generated PDF 
is well-structured, we used the ReportLab2 library. The generated report has a clinical report section which pro­
vides a brief discussion of the analysis, a classification results section that explains the classification results, an 
Abnormal patterns section that discusses any abnormal patterns detected in the signal and highlight the medical 
diseases that are correlated to the prolonged stress periods, and finally a Recommendations section which provide 
a list of actionable recommendations to overcome prolonged stress periods. In addition to the textual reporting, 
the generated PDF also has figures of a confusion matrix for the particular participant, along with heart and respi­
ratory rate signal patterns (blue points are baseline/normal, while red points are stress values), as illustrated in 
Fig. 6. A sample report is shown in Fig. 7 while all the reports (generated using RF and AdaBoost classifiers) are 
uploaded as supplementary materials at ​h​t​t​p​s​:​/​/​g​i​t​h​u​b​.​c​o​m​/​i​t​a​l​h​a​-​d​/​S​t​r​e​s​s​A​g​e​n​t​i​c​C​r​e​w​.
6  Discussion
Agentic AI frameworks have some key features that distinguish them from all the other frameworks. The follow­
ing subsections will highlight the key agentic features of the proposed framework along with its limitations and 
ethical considerations.
6.1  Agentic Features of Proposed System
The inter-agent workflow is designed to facilitate seamless collaboration between the two agents. Initially, model 
agent processes the raw physiological data, classifies stress levels, and monitors for abnormal patterns using the 
adaptive dynamic threshold. Upon detecting significant stress, it autonomously triggers the clinical summary 
agent. The latter then engages the LLM to generate a detailed report and compile it into a structured PDF. The 
final output is stored and could be made available for further review. The key features that make the developed 
framework an agentic workflow, highlighted in [2], are as follows:
6.1.1  Autonomy
In the proposed multi-agent system, the model agent is designed to analyse physiological data and identify stress 
patterns autonomously. When the stress percentage exceeds the dynamically computed threshold, the agent auto­
matically triggers the clinical summary agent to generate a comprehensive clinical report. The system indepen­
dently monitors incoming data, detects anomalies, and executes an action (of generating a report) without any 
human intervention/prompting, which is a key characteristic of the agentic AI framework.
1  ​h​t​t​p​s​:​/​/​o​l​l​a​m​a​.​c​o​m​/​l​i​b​r​a​r​y​/​m​i​s​t​r​a​l.
2  ​h​t​t​p​s​:​/​/​p​y​p​i​.​o​r​g​/​p​r​o​j​e​c​t​/​r​e​p​o​r​t​l​a​b​/.
1 3
8   95 
 
Page 8 of 14

---

<!-- Page 9 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
6.1.2  Dynamic Planning and Reasoning
The dynamic thresholding mechanism enhances the system’s adaptability by computing a personalised stress 
threshold for each individual. Instead of relying on a fixed threshold for stress detection, the system analyses 
the first section of the user’s physiological data to determine baseline stress levels. As the system continuously 
Fig. 5  Dashboard Web Interface showing features: space for uploading the dataset, buttons for training and testing the clas­
sification model, and a button to generate the report manually, especially for the data that does not have abnormal stress 
patterns
 
1 3
9
Page 9 of 14 
   95

---

<!-- Page 10 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
Fig. 7  Report generated by clinicalsummary Agent. Some format modifications are made manually for better visualisation. 
Original reports are attached as supplementary files
 
Fig. 6  Actual and Predicted signal patterns for baseline/normal and stress signals using Random Forest classifier. The blue 
circle and triangle correspond to normal (actual and predicted), while the red circle and triangle correspond to stress (actual 
and predicted) points
 
1 3
10
   95 
 
Page 10 of 14

---

<!-- Page 11 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
evaluates incoming data, adjusts the threshold accordingly, and refines its decision-making process to ensure 
more accurate and context-aware stress detection, this approach aligns well with the dynamic planning and rea­
soning feature of an agentic framework.
6.1.3  Self-Reflection and Memory
To enhance adaptability and improve decision-making, an added memory component can store historical stress 
values and dynamically update the user’s stress threshold over time. Instead of recalculating the threshold for each 
session independently, the system could maintain a rolling record of past stress percentages and adjust the mean 
stress values accordingly. By incorporating self-reflection and using a memory module (which is another feature 
of the agentic AI framework), the agent learns from past data, refines its thresholding strategies, and becomes 
more responsive to long-term variations in stress patterns. This ensures that the system evolves with each user’s 
physiological trends, enhancing the accuracy and relevance of stress detection over repeated monitoring sessions.
6.1.4  Rationale for Agentic Implementation
The use of an agentic AI framework can be justified by the need to manage complex, real-time healthcare tasks 
efficiently and reliably. While the core operations of classification and report generation may seem lightweight 
individually, the overall architecture enables continuous monitoring, personalised thresholding, and autonomous 
reporting with minimal human intervention, which are critical for clinical applications requiring high reliabil­
ity and adaptability. Moreover, this framework facilitates scalable and data-driven decision-making, improves 
clinical workflows, and supports proactive patient management. Unlike static pipelines, agentic architectures 
facilitate ongoing adaptation and self-improvement, which are essential for personalised digital health solutions.
6.2  Limitations and Ethical Considerations
Although the proposed agentic AI framework presents many advantages, several challenges must be addressed for 
its ethical implementation in healthcare, as detailed in [19, 20]. One of the primary concerns about these systems 
is transparency and accountability, as AI-driven decision-making can be opaque, making it challenging for medi­
cal professionals to understand and interpret classifications and recommendations. Enhancing model explainabil­
ity using interpretable AI methods and well-documented decisions is a key requirement. Another critical issue is 
bias and fairness, where machine learning models may produce skewed results due to imbalanced training data. 
Addressing this issue requires representative datasets and bias mitigation strategies to ensure fair/acceptable 
outcomes for diverse populations. In addition, ensuring the safety and reliability of the trained model is crucial, 
as incorrect stress classifications can lead to unnecessary interventions or overlooked conditions. Continuous 
validation against clinical benchmarks and real-world testing of these systems can improve their reliability and 
safety. Another consideration is the incorporation of direct clinician feedback on the generated clinical summa­
ries. While formal clinician feedback was not collected during the initial phases, the system design incorporates 
clinician-in-the-loop principles. It is important to note that general-purpose LLMs are typically not trained on 
clinical reports; therefore, a limitation exists regarding the inclusion of relevant clinical terminology in the gener­
ated reports. These LLMs require fine-tuning on medical dictionaries to generate reports that utilise appropriate 
clinical and medical terminology. Then, clinicians can evaluate the refined report generated by the clinical sum­
mary agent through structured validation studies to assess usability, workflow integration, and decision-support 
effectiveness. Furthermore, ethical and governance issues present significant challenges; therefore, developing 
clear ethical compliance frameworks that comply with healthcare law and establishing robust auditing mecha­
nisms are essential for responsible AI deployment. Collaborating with regulatory bodies can further ensure ethi­
cal AI governance and contribute to the long-term sustainability of these systems. Another practical consideration 
relates to computational efficiency and environmental sustainability. Although the framework incorporates an 
1 3
11
Page 11 of 14 
   95

---

<!-- Page 12 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
LLM, the model used (Mistral via the Ollama API) is lightweight and executed locally, thereby avoiding the high 
carbon cost associated with large cloud-based models. The LLM component is only triggered when abnormal 
stress patterns are detected, ensuring energy-efficient, event-driven computation. Future work will explore the 
integration of quantised or domain-specific fine-tuned models and federated learning setups to further minimise 
resource consumption while maintaining the adaptive autonomy characteristic of agentic AI systems.
7  Conclusion
The proposed agentic framework is profoundly significant in the domain of healthcare. Stress monitoring plays a 
crucial role in preventing and managing stress-related health conditions such as cardiovascular diseases, anxiety 
disorders, and workplace burnout. Real-time and personalised stress assessment capabilities enable early detec­
tion of stress patterns, allowing healthcare professionals to intervene proactively. Additionally, automated and 
intelligent reporting enables clinical workflow by reducing the cognitive burden on medical practitioners by pro­
viding them with stress-related insights for diagnosis and personalised treatment planning.
The proposed framework offers several advantages over traditional stress monitoring systems. It embodies 
autonomy by enabling agents to operate independently and ensuring real-time, continuous monitoring with­
out manual intervention. Its adaptive dynamic thresholding mechanism allows for personalised stress detection, 
improving the system’s accuracy and reducing false positives. The modular design (two agents) ensures clear 
separation of tasks, with the model agent focused on data analysis and the clinical summary agent handling report 
generation. Furthermore, the integration of LLM into the framework results in intelligent reporting, producing 
human-readable, context-aware clinical summaries that improve the interpretability of complex physiological 
data.
7.1  Future Work: Integration with Healthcare Dataspaces
Firstly, considering that such Agentic AI involves LLM, these language models need to be fine-tuned with rel­
evant clinical reports to produce more clinical wording in the generated reports, thereby enabling more clinical 
language compared to generic wording. Secondly, considering the EU is moving towards health dataspaces where 
data from different countries will be gathered for research purposes to tackle future pandemics and diseases, a 
potential future work will involve integrating the proposed agentic crew with advanced healthcare dataspaces, 
designed to continuously provide multi-demographic and large amounts of real-time physiological signals (heart 
rate and respiratory rate) from the population. Healthcare dataspaces represent a structured and secure environ­
ment that allows seamless, interoperable access to a wide range of medical data streams, thereby facilitating 
efficient data retrieval, processing, and analytics [21]. Using these dataspaces, the proposed agentic system could 
dynamically access and analyse real-time physiological data, significantly enhancing the accuracy, timeliness, and 
granularity of stress level monitoring across the population. The model agent could leverage instantaneous physi­
ological inputs to detect acute stress responses immediately, while the clinical summary agent would dynamically 
generate real-time stress insights and personalised alerts. Furthermore, considering that reports are available in 
multiple languages, it can be extended to generate reports in the respective languages. Integration of healthcare 
dataspaces into an agentic framework would enable automated, continuous data ingestion, removing manual 
dataset provision and substantially improving the scalability and reliability of stress monitoring operations.
In summary, the proposed healthcare agentic crew framework presents a robust, scalable, and adaptive solution 
for stress monitoring. By integrating autonomous decision-making, dynamic thresholding, and intelligent report­
ing, it addresses the limitations of traditional monitoring systems and has the potential to revolutionise remote 
patient monitoring and personalised healthcare interventions. However, addressing regulatory compliance issues, 
validating the proposed system on other real-world data, and using better LLMs (pre-trained on medical data) for 
clinical report generation will be essential to make this system more acceptable and effective in the healthcare 
1 3
12
   95 
 
Page 12 of 14

---

<!-- Page 13 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
domain. Furthermore, accessing the healthcare dataspaces containing physiological readings will further enhance 
the applicability and effectiveness of the proposed agentic crew. This integration promises to advance healthcare 
delivery, particularly benefiting vulnerable populations by enabling proactive interventions and thereby contrib­
uting to improved quality of life and overall public health outcomes.
Acknowledgements  The code used in the paper will be shared at ​h​t​t​p​s​:​/​/​g​i​t​h​u​b​.​c​o​m​/​i​t​a​l​h​a​-​d​/​S​t​r​e​s​s​A​g​e​n​t​i​c​C​r​e​w. The 
reports generated by the proposed Agentic Crew are available at the same URL.
Author Contributions  All authors listed have made a substantial, direct, and intellectual contribution to the work and ap­
proved it for publication. The conceptualisation, methodology, software, data curation, visualisation, investigation, and writ­
ing original draft were done by Talha Iqbal. Edward Curry performed visualisation,  reviewing, and editing of the paper. The 
supervision, investigation, validation, funding, reviewing, and editing were performed by Ihsan Ullah.
Funding  This publication has emanated from research conducted with the financial support of Research Ireland under 
Grant number [SFI/12/RC/2289_P2], the Insight Research Ireland Centre for Data Analytics. For the purpose of open ac­
cess, the author has applied for a CC BY public copyright license to any author-accepted manuscript version arising from 
this submission.
Data Availability  Data is provided within the manuscript or supplementary information files.
Declarations
Conflict of interest  All the authors declare no Conflict of interest.
Ethical Approval  This study utilised an open-source dataset of physiological signals with stress labels. Since the dataset 
was publicly available and anonymised, no direct experimentation with human subjects was conducted by the authors. 
Therefore, ethical approval was not required. The dataset providers ensured compliance with relevant ethical guidelines, 
including obtaining informed consent from participants and maintaining their privacy rights.
Open Access 
 This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, 
sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the 
original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The 
images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated 
otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your 
intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly 
from the copyright holder. To view a copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​v​e​c​o​m​m​o​n​s​.​o​r​g​/​l​i​c​e​n​s​e​s​/​b​y​/​4​.​0​/.
References
	 1.	Hosseini, S., Seilani, H.: The role of agentic AI in shaping a smart future: a systematic review. Array 100399 (2025)
	 2.	Acharya, D.B., Kuppan, K Divya, B.: Autonomous intelligence for complex goals-a comprehensive survey. IEEE Access, 
Agentic AI (2025)
	 3.	Iqbal, T., et al.: A review of biophysiological and biochemical indicators of stress for connected and preventive healthcare. 
Diagnostics 11, 556 (2021)
	 4.	Acolin, J., Fishman, P.: Beyond the biomedical, towards the agentic: a paradigm shift for population health science. Soc. 
Sci. Med. 326, 115950 (2023)
	 5.	Karunanayake, N.: Next-generation agentic AI for transforming healthcare. Inform. Health 2, 73–83 (2025)
	 6.	Zou, J., Topol, E.J.: The rise of agentic AI teammates in medicine. Lancet 405, 457 (2025)
	 7.	Suura, S.R.: Agentic ai systems in organ health management: early detection of rejection in transplant patients. J. Neonatal 
Surg. 14(4s), (2025)
	 8.	Sudarshan, M. et al.: Agentic LLM workflows for generating patient-friendly medical reports (2024). arXiv preprint ​a​r​X​
i​v​:​2​4​0​8​.​0​1​1​1​2
	 9.	Madububambachu, U., Ukpebor, A., Ihezue, U.: Machine learning techniques to predict mental health diagnoses: a 
systematic literature review. Clin. Pract. Epidemiol. Mental Health CP & EMH 20, e17450179315688 (2024)
1 3
13
Page 13 of 14 
   95

---

<!-- Page 14 -->

International Journal of Computational Intelligence Systems
https://doi.org/10.1007/s44196-026-01215-0
	10.	Xiang, J.-Z., Wang, Q.-Y., Fang, Z.-B., Esquivel, J.A., Su, Z.-X.: A multi-modal deep learning approach for stress 
detection using physiological signals: integrating time and frequency domain features. Front. Physiol. 16, 1584299 
(2025)
	11.	Daza, A., Saboya, N., Necochea-Chamorro, J.I., Ramos, K.Z., Valencia, Y.D.R.V.: Systematic review of machine learning 
techniques to predict anxiety and stress in college students. Inform. Med. Unlocked 43, 101391 (2023)
	12.	Lazarou, E., Exarchos, T.P.: Predicting stress levels using physiological data: real-time stress prediction models utilizing 
wearable devices. AIMS Neurosci. 11, 76 (2024)
	13.	Nisa, U., Shirazi, M., Saip, M.A., Pozi, M.S.M.: Agentic AI: The age of reasoning–a review. J. Autom. Intell. (2025)
	14.	Iqbal, T., et al.: Stress monitoring using wearable sensors: a pilot study and stress-predict dataset. Sensors 22, 8135 
(2022)
	15.	Iqbal, T.: Stress predict dataset (2023). [GitHub repository] ​h​t​t​p​s​:​/​/​g​i​t​h​u​b​.​c​o​m​/​i​t​a​l​h​a​-​d​/​S​t​r​e​s​s​-​P​r​e​d​i​c​t​-​D​a​t​a​s​e​t
	16.	Reis, R.S., Hino, A., Añez, C.: Perceived stress scale. J. Health Psychol. 15, 107–114 (2010)
	17.	Mozos, O.M., et al.: Stress detection using wearable physiological and sociometric sensors. Int. J. Neural Syst. 27, 
1650041 (2017)
	18.	Wang, W., Sun, D.: The improved AdaBoost algorithms for imbalanced data classification. Inf. Sci. 563, 358–374 (2021)
	19.	Watson, N. et al.: Guidelines for agentic AI safety volume 1: agentic AI safety experts focus group-sept (2024)
	20.	Chan, A., et al.: Harms from increasingly agentic algorithmic systems. In: Proceedings of the 2023 ACM Conference on 
Fairness, Accountability, and Transparency, pp. 651–666 (2023)
	21.	Alsamhi, S., H. et al.: Empowering dataspace 4.0: unveiling promise of decentralized data-sharing. IEEE Access (2024)
Publisher’s Note  Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional 
affiliations.
Authors and Affiliations
Talha Iqbal1,2 · Edward Curry2 · Ihsan Ullah1,2
	
 Ihsan Ullah
ihsan.ullah@universityofgalway.ie
1	
School of Computer Science, Visual Intelligence Lab, University of Galway, Galway, Ireland
2	
Data Science Institute, University of Galway, Galway, Ireland
1 3
14
   95 
 
Page 14 of 14

---
