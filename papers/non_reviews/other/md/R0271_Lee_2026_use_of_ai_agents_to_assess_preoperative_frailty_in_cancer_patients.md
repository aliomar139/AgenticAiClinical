---
title: "Use of AI agents to assess preoperative frailty in cancer patients."
first_author: "Lee"
year: 2026
doi: "10.1038/s44484-026-00012-8"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0271_Lee_2026_use_of_ai_agents_to_assess_preoperative_frailty_in_cancer_patients.pdf"
total_pages: 6
---

# Use of AI agents to assess preoperative frailty in cancer patients.

**Authors/First Author:** Lee  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s44484-026-00012-8  
**Source PDF:** [R0271_Lee_2026_use_of_ai_agents_to_assess_preoperative_frailty_in_cancer_patients.pdf](../pdf/R0271_Lee_2026_use_of_ai_agents_to_assess_preoperative_frailty_in_cancer_patients.pdf)

---

<!-- Page 1 -->

npj | digital surgery
Article
https://doi.org/10.1038/s44484-026-00012-8
Use of AI agents to assess preoperative
frailty in cancer patients
Check for updates
Denise T. Lee1,2
, Steven Yen1, Georgia Smits3, David S. Matteson3,4, Noah Cohen1, Eyal Klang2,5,6,
Girish N. Nadkarni2,5,6 & Michael L. Marin1,6
Assessment of preoperative frailty is essential for risk stratiﬁcation and optimization of patients
undergoingmajorabdominalsurgeryforhepatobiliary(HPB)andgastrointestinal(GI)malignancies.Large
language model (LLM)-based agents may facilitate automated frailty scoring, thereby supporting
targeted prehabilitation efforts to improve surgical outcomes. We compared the performance of an
agentic LLM system with a single LLM system in calculating frailty scores and classifying frailty status.
Using real-world preoperative notes documented within 60 days prior to surgery, we evaluated both
approaches. The agentic LLM system outperformed the single LLM system in 4 out of 6 models for a
binaryfrailtyclassiﬁcationtaskandin5outof6modelsforgeneratingpatientRiskAssessmentIndex(RAI)
scores. The greatest improvements wereobserved among lower-parameter models (Llama 3.1 8b, Qwen
2.5 7b). These ﬁndings suggest than an agentic workﬂow may enhance frailty assessment performance.
Automating frailty score calculation from Electronic Health Record (EHR) data may enhance clinical
efﬁciency and enable targeted prehabilitation strategies for patients with cancer undergoing surgery.
Frail patients are well-known to experience higher rates of post operative
complications such as delirium, prolonged hospitalization, readmission and
short and long-term mortality1–3. Improved risk stratiﬁcation of frailty prior
to surgery allows for targeted prehabilitation strategies to reduce adverse
outcomes4. However, despite the development of up to eleven frailty
assessmenttoolsvalidatedinsurgicalpopulations,routineadministrationof
frailtysurveysiscommonlyoverlooked inclinicalpractice5.Theautomation
of frailty assessment from clinical electronic health records (EHR) is an
opportunity to recognize and intervene on a vulnerable surgical population
to improve postoperative outcomes.
Frontier LLMs have demonstrated impressive performance across a
wide range of traditional health care tasks that can be automated, such as
medical question and answering6,7, clinical report summarization8–10 and
data extraction from narrative reports11–15. However, LLMs face challenges
that limit their clinical deployment. With increasing task complexity and
density of data, LLMs are prone to hallucinate—or produce seemingly
coherent, evidence-based output that on closer inspection contains erro-neous information16. Prompt engineering techniques such as chain of
thought (CoT) prompting and retrieval augmented generation (RAG) are
used to mitigate LLM hallucinations17.
Surprisingly, despite these mitigation strategies, some LLM models
still perform poorly on tasks such as simple arithmetic18. A lack of
quantitative proﬁciency is especially problematic as LLMs become
increasingly incorporated into clinical decision support tools where
accurate calculations are critical to surgical decision making. For example,
frailty assessment tools such as the Risk Analysis Index (RAI) require
evaluation andsummationofdeﬁcitsacross multiplephysiologicdomains
(functional status, cognition, nutrition and medical co-morbidities),
which are often documented in EHR5,19,20. The aptitude for current LLMs
to interpret complex medical data and calculate clinical scores from EHR
remains unclear.
To address these challenges, larger and newer generation LLM models
utilizing tens of billions of parameters are increasingly tasked to achieve
higher performance and accuracy metrics. An alternative solution exploits
the use of smaller, more efﬁcient models that distribute multiple cognitive
subtasks across multiple LLM agents. To overcome limitations of single
LLMssystemsthatrespondtotasksinstructedfromasingleprompt,agentic
LLM systems are capable of executing multiple prompts and tasks
concurrently21. LLM agents are poised to maximize the use of LLMs in
clinical medicine beyond standard natural language processing (NLP) tasks
and may provide meaningful improvement in performance while remain-ing accessible to healthcare systems.
In this study we evaluate the ability of an agentic LLM to evaluate and
utilize 60-day preoperative clinical notes extracted from the EHR to
1Department of Surgery, Icahn School of Medicine at Mount Sinai, New York, NY, USA. 2Windreich Department of Artiﬁcial Intelligence and Human Health, Icahn
School of Medicine at Mount Sinai, New York, NY, USA. 3Department of Statistics and Data Science, Cornell University, Ithaca, NY, USA. 4Mayo Clinic, Rochester,
MN, USA. 5Hasso Plattner Institute for Digital Health at Mount Sinai, Icahn School of Medicine at Mount Sinai, New York, NY, USA. 6These authors Jointly
supervised this work: Eyal Klang, Girish N. Nadkarni & Michael L. Marin.
e-mail: denise.lee@mountsinai.org
npj Digital Surgery | (2026) 1:9 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

calculate RAI frailty scores in patients undergoing surgery for an abdominal
malignancy. We compared the performance of an agentic LLM system to
traditional single LLM system approach and tested multiple open source
LLMs of different generations and model sizes. We hypothesized that LLM
agents would demonstrate improved performance over single system
approaches— presenting an opportunity for LLM agents to provide clin-icians preoperative frailty alerts that may allow for targeted prehabilitation
interventions aimed at improving outcomes in cancer patients undergoing
surgery.
Results
Patient Demographics
204 patients were included in this study. Based on patient reported frailty
scores, 149 (73.04%) patients were classiﬁed as frail (RAI score > = 21)
and 55 (26.96%) patients were classiﬁed as not frail. Compared to not
frail patients, frail patients were older (median age 63 versus 57,
p < 0.001), more likely to be male (female 31.54% versus 96.36%,
p < 0.001) and with lower BMI (25.58 vs. 27.26, p = 0.05). Frail patients
also scored higher in the “age, sex, cancer status” (25 vs. 20, p < 0.001)
and “medical co-morbidities” (4 vs. 0, p < 0.001) subcategories of the
RAI survey than non-frail patients. There were no signiﬁcant differences
in race, tumor origin or in the cognitive and ADL RAI subcategory scores
(Supplementary Table 1).
Assessment of LLM failure rate
The 6 LLM models were tasked with calculating RAI scores for all patients
(N = 204) patients using two workﬂow systems (agentic and single). This
resulted in 12 pairs of different model and workﬂows (Tables 1, 2). Five of
these model-workﬂow pairs (Llama 3.1 8b-single, Llama 3.1 8b-agent,
Llama3.370b-single,Qwen2.57b-single,Qwen330b-single)wereunableto
calculate RAI scores for all patients (denoted as LLM failure rate). The
highest failure rate was the Llama 3.1 8b model using the single agent
workﬂow (N = 41, 20.1%). The reasons for failed outputs included missing
output scores and JSON errors. In order to effectively compare perfor-mance, missing outputs were imputed using a bootstrap plus multiple
imputation approach. Further details on the failed outputs and imputation
can be found in Supplementary Table 12 and Supplementary Appendix.
LLM Performance on frailty classiﬁcation
Figure 1 demonstrates that the agentic LLM system outperformed the single
LLM system for all models except Qwen2.5 72b when given a binary frailty
classiﬁcation task (Fig. 1). Accuracy was used to evaluate how well the
models performed at this classiﬁcation task. The differences in accuracy
were signiﬁcant between single and agentic for Llama 3.1 8b and 72b, Qwen
2.5 7band Mistral-small 3.1 24b. In the single LLM system, accuracy ranged
from 0.58, 95% CI 0.52–0.65 (Mistral-small 3.1 24B) to 0.84, 95% CI
0.79–0.89(Qwen2.572b).IntheagenticLLMsystem,accuracyrangedfrom
Table 1 | Evaluation of LLM performance for frailty classiﬁcation
LLM Model
LLM System
Failure Rate % (N)
Accuracy (CI)
Adjusted p-value Accuracy
Llama 3.1 8b
Single
20.10 (41)
0.65 (0.58, 0.72)
0.04
Agent
0.49 (1)
0.74 (0.68, 0.79)
Llama 3.3 72b
Single
0.98 (2)
0.78 (0.73, 0.84)
0.04
Agent
0 (0)
0.83 (0.78, 0.88)
Qwen 2.5 7b
Single
3.43 (7)
0.70 (0.63, 0.76)
0.04
Agent
0 (0)
0.77 (0.72, 0.83)
Qwen 2.5 72b
Single
0 (0)
0.84 (0.79, 0.89)
0.18
Agent
0 (0)
0.82 (0.77, 0.87)
Qwen 3 30b
Single
0.98 (2)
0.83 (0.78, 0.88)
0.18
Agent
0 (0)
0.85 (0.80, 0.90)
Mistral-small3.1 24b
Single
0 (0)
0.58 (0.52, 0.65)
< 0.001
Agent
0 (0)
0.83 (0.78, 0.88)
Accuracy represents the performance in the binary classiﬁcation task of determining frail vs. not frail. The Benjamini-Hochberg multiple testing correction method was used to calculate adjusted p-values,
which indicate the statistical signiﬁcance between the accuracies of single and agentic workﬂows within the same model.
Table 2 | Evaluation of LLM performance for RAI score using Spearman’s correlation and RMSE
LLM Model
LLM System
Failure Rate % (N)
Spearman’s ρ (CI)
RMSE (CI)
Adjusted p-value
Spearman’s ρ
RMSE
Llama 3.1 8b
Single
20.1 (41)
0.09 (-0.05, 0.23)
11.68 (10.47, 12.92)
< 0.001
< 0.001
Agent
0.49 (1)
0.61 (0.52, 0.70)
7.33 (6.41, 8.37)
Llama 3.3 72b
Single
0.98 (2)
0.43 (0.30, 0.56)
8.77 (7.29, 10.25)
< 0.01
0.02
Agent
0 (0)
0.58 (0.47, 0.68)
7.44 (6.36, 8.46)
Qwen 2.5 7b
Single
3.43 (7)
0.35 (0.23, 0.46)
11.06 (9.89, 12.25)
< 0.001
< 0.001
Agent
0 (0)
0.60 (0.51, 0.69)
6.15 (5.11, 7.27)
Qwen 2.5 72b
Single
0 (0)
0.55 (0.43, 0.66)
8.35 (7.07, 9.60)
0.19
< 0.001
Agent
0 (0)
0.59 (0.49, 0.68)
6.17 (5.21, 7.13)
Qwen3 30b
Single
0.98 (2)
0.56 (0.46, 0.67)
6.24 (5.25, 7.40)
0.02
0.12
Agent
0 (0)
0.65 (0.56, 0.74)
5.71 (4.62, 6.90)
Mistral-small3.1 24b
Single
0 (0)
0.36 (0.23, 0.47)
14.77 (13.80, 15.71)
< 0.01
< 0.001
Agent
0 (0)
0.56 (0.44, 0.66)
6.44 (5.34, 7.59)
https://doi.org/10.1038/s44484-026-00012-8
Article
npj Digital Surgery | (2026) 1:9 
2

---

<!-- Page 3 -->

0.74, 95% CI 0.68–0.79 (Llama 3.1 8b) to 0.85, 95% CI 0.80-0.90 (Qwen 3
30b). Additional metrics of performance (precision, recall, F1-score, PR-AUC) are detailed in Supplementary Table 8. Confusion matrices for all
models can be found in Supplementary Tables 2–7.
LLM performance on generation of RAI score
InthesingleLLM system,Spearman’sρ ranged from0.09,95%CI0.05–0.23
(Llama 3.1 8b) to 0.56, 95% CI 0.46–0.67 (Qwen 3 30b). RAI RMSE ranged
from 6.24, 95% CI 5.25–7.40 (Qwen 3 30b) to 14.77, 95% CI 13.8–15.71
(Mistral-small 3.1 24b). In the agentic LLM system, Spearman’s ρ ranged
from 0.56, 95% CI 0.44–0.66 (Mistral-small 3.1 24b) to 0.65, 95% CI
0.56–0.74 (Qwen 3 30b). RAI RMSE ranged from 5.71, 95% CI 4.62–6.90
(Qwen 3 30b) to 7.44, 95% CI 6.36–8.46 (Llama 3.3 72b). When comparing
single and agentic systems within each model, there were signiﬁcant dif-ferences in Spearman’s ρ for all models except Qwen 2.5 72b. For RMSE,
there were signiﬁcant differences in all models except Qwen 3 30b (Sup-plementary Table 10).
Comparison of qwen2.5 7b versus 72b parameter models
To evaluatethe impact of parameterscalingwithinLLM systems(singleand
agentic), we compared the performance metrics (accuracy, Spearman’s ρ
and RAI RMSE) of Qwen2.5 7b to Qwen 2.5 72b (Table 3). For the binary
frailty classiﬁcation task, Qwen 2.5 72b demonstrated higher accuracy than
Qwen 2.5 7b using both single (0.84 vs. 0.69, p < 0.05) and agentic LLM
systems (0.82 vs. 0.77, p < 0.05). With the task of generating the patient-reported RAI score, Qwen 2.5 72b (Spearman’s, ρ 0.545; RMSE, 8.35)
demonstrated superior performance compared to Qwen 2.5 7b (Spear-man’s, ρ 0.35; RMSE, 11.06) using the single LLM system. However, when
the agentic LLM system was employed for this task, there was no difference
in performance between the Qwen 2.5’s 7b or 72b models.
Discussion
This study evaluated the capability of an agent toassess preoperative clinical
notesand calculate RAIfrailty scores of cancer patients undergoing surgery.
The agent outperformed the single LLM when tasked with providing a
frailty classiﬁcation in 4 of 6 LLM models. The agent also demonstrated
greater proﬁciency with generating RAI scores that more closely aligned
with patient-reported scores in 5 of 6 models. These results suggest that
agents possess improved capability over traditional LLM approaches with
increased task complexity such as interpretation of EHR, calculations and
multi-step integrationofseparate tasks.Lowerweightmodels(Llama 3.18b,
Qwen 2.5 7b) demonstrated the greatest improvement in performance
when utilizing the agentic approach. This distinction underscores the
importance of weighing the combination model selection and LLM archi-tecture to optimize the performance of tasks requiring multi-step functions
such as clinical decision support tools.
WhileresearchersusingcurrentfrontierLLMAPIsarelimitedtosingle
systems that respond to individual prompts, agentic AI systems add an
additional design layer. These systems leverage chains of LLM calls to
integrate multiple agents, each capable of independently executing complex
tasks and communicating with one another to synthesize and interpret
data22. Such elevated capabilities in autonomy, reasoning and problem
solving, especially with longer reasoning chain prompts, distinguishes
agentic AI as a tool well-suited for the complexities of clinical reasoning23.
Investigators have begun to explore their use in multi agent conversations
(MAC) to simulate multidisciplinary discussion to formulate diagnosis and
evaluation and work up24. And recently, AI agents have been highlighted as
partners to scientists in virtual labs that resulted in the identiﬁcation of new
nanobody binders for SARS-CoV-2 variants, and as independent biome-dical AI agents that can perform tasks across different subﬁelds25,26. As the
novel use of AI agents are being increasingly explored in theoretical fra-meworks, we present this study as a practical use case for agentic LLMs to
improve the performance of clinical decision support tools, such as frailty
surveys.
The utilization of LLMs to assess clinical frailty presents an important
opportunitythatisbeingnewlyexplored.Earlyinvestigations,howeverwere
limited by the use of hypothetical clinical scenarios as the input data27 or the
useofolderLLMmodelstoprovideafrailtypredictionalone28.Althoughthe
Fig. 1 | Binary classiﬁcation task (frail versus not
frail) accuracies for all LLM models, comparing
agentic and single systems. Models are listed in the
order of release date, with qwen3 (30b) being most
recently released and Llama 3.1 (8b) being the ear-liest model. *p < 0.05
Table 3 | Evaluation of LLM performance on Qwen 2.5 for frailty classiﬁcation and RAI score
LLM System
LLM Model
Accuracy (CI)
Spearman’s ρ (CI)
RMSE (CI)
Adjusted p-value
Accuracy
Spearman’s ρ
RMSE
Single
Qwen 2.5 7b
0.70 (0.63, 0.76)
0.35 (0.23, 0.46)
11.06 (9.89, 12.25)
< 0.001
0.01
< 0.001
Qwen 2.5 72b
0.84 (0.79, 0.89)
0.55 (0.43, 0.66)
8.35 (7.07, 9.60)
Agent
Qwen 2.5 7b
0.77 (0.72, 0.83)
0.60 (0.51, 0.69)
6.15 (5.11, 7.27)
0.02
0.40
0.46
Qwen 2.5 72b
0.82 (0.77, 0.87)
0.59 (0.49, 0.68)
6.17 (5.21, 7.13)
https://doi.org/10.1038/s44484-026-00012-8
Article
npj Digital Surgery | (2026) 1:9 
3

---

<!-- Page 4 -->

publication of LLM studies has increased rapidly, until 2024 only an esti-mated 5%haveevaluatedrealpatientdata29.Moststudieshavereliedinstead
onclinicalvignettesorsimulatedcasescenariosfortask-speciﬁcqueries.Yet,
performance metrics of LLMs trained on real patient data better reﬂect the
outcomes that may result from clinical implementation of models. We
speciﬁcallyutilizedaccessibleclinicalnotestodevelopasimplerpipelinethat
may better reﬂect real world outcomes from developed models.
We tested open-source LLM models from different generation to
provide insight into the performance of both smaller and larger models
across generations. We also developed multi-step prompts where the LLMs
were asked to both interpret clinical data and to calculate clinical scores.
Interestingly, we found that the lower weight models (Llama 3.1 8b, Qwen
2.5 7b) demonstrated improved performance in frailty classiﬁcation and
RAI score calculation by using the agentic LLM system. This ﬁnding sug-gests that the agentic workﬂow may beneﬁt lower complexity models by
splitting a complex task into sub tasks. We can consider a clinical decision
support tool as a series of complex tasks and sub-tasks. By breaking down
the complex problems into smaller pieces, we aim to enhance the problem-solving capabilities of our LLMs30. However, for higher complexity models,
performance varied. Qwen 2.5 72b and Qwen 3 30b were found to have no
signiﬁcant differences in accuracy between single and agentic systems and
varying signiﬁcance in spearman’s ρ and RMSE. These results suggest that
higher complexity models may not derive as much performance improve-ment from an agentic approach. Such insights are relevant when con-sidering the accessibility and affordability of LLM models for healthcare
systems. Open source, smaller models may be more feasible for medical
centers with more ﬁnancial constraints to deploy LLMs in a privacy pre-serving fashion behind institutional ﬁrewalls. However, increasingly com-plex healthcare tasks may be impractical for smaller models to deploy
without signiﬁcant error. Our study aimed to better understand the cap-ability of different model performance using an agentic LLM system. The
results suggest that smaller models using an agentic architecture hold
comparable performance to larger models.
Our study contains several limitations. Our study population was
limited in size due to the inclusion criteria of only patients who had con-ducted the RAI survey. The capture of 60-day preoperative notes from our
EHR maynothave beeninclusive of information relevant to the RAI survey,
given many patients were referred from outside the healthcare system.
Furthermore, patients were excluded if their notes exceeding the context
window. Future studies may consider using LLM summarization of notes to
avoid this limitation. However, additional safeguards would be required to
ensure essential clinical details are not inadvertently omitted. LLM failure
rates were considered and imputation was performed for missing outputs.
PromptengineeringisalsoanimportantfactorinperformanceofLLMsand
may have been used to improve performance. LLMs can be further
improved using full supervised ﬁne-tuning, Reinforcement Learning (RL),
or Low-Rank Adaptation (LoRA)31,32. Future studies may incorporate
autonomous agents capable of independently determining which tasks to
perform.
It is important to note that, although our study demonstrated modest
improvements in agentic performance for 4 of the 6 LLM models tested, the
error rates remain too high to support an autonomous approach to LLM-based frailty classiﬁcation using EHR data. Speciﬁcally, the best RMSE was
approximately6RAIpoints,whichisclinicallymeaningfulgiventhatascore
of > 21 denotes frailty. An error of this magnitude could result in mis-classiﬁcation at the patient level. While these ﬁndings demonstrate promise,
further work is needed before these models can be made available for
patient-level clinical decision making. This includes improving prompt
engineering, testing further models and agentic architectures, and including
external validation to conﬁrm generalizability, as different EHR systems
across institutions may inﬂuence LLM performance. We are also con-sidering to exploration various techniques to handle missing outputs for
LLMs such as GAN modeling33.
In conclusion, this study shows that agentic LLMs improve frailty
assessment, particularly in smaller models, while performance in larger
models is variable. Despite limitations, the ﬁndings support further
exploration of agentic architectures in larger datasets and across both open
and closed source models to advance their use in preoperative care.
Methods
Patient population and data collection
Institutional Review Board (IRB) of the Mount Sinai School of Medicine, in
accordance with Mount Sinai’s Federal Wide Assurances (FWA#00005656,
FWA#00005651) to the Department of Health and Human Services
approved the study ID 18-01293. The study was conducted in accordance
with the Declaration of Helsinki. Informed consent was obtained from all
participants prior to data collection, which involved completion of the RAI
survey and prospective collection of their medical data for frailty-related
research. We conducted a retrospective analysis of prospectively collected
data. The study cohort included adult patients ( > 18 years) diagnosed with
an abdominal malignancy (colorectal, gastric, pancreatic, peritoneal
mesothelioma), who underwent curative intent surgery between 2019 and
2022. All patients provided informed consent for the use of their data in
frailty-related research and completed the Risk Analysis Index (RAI) frailty
survey20 prior to surgery. Patient demographics, surgery date, and patient-reported RAI scores were securely stored in a REDCap database. An IRB
amendment was obtained to authorize the use of retrospective analysis of
the database, and for additional data collection from the electronic health
record (EHR) utilizing Mount Sinai Data Warehouse (MSDW)’s Obser-vational Medical Outcomes Partnership (OMOP) Common Data Model
(CDM) repository. Exclusion criteria included patients with missing clinical
notes and with clinical notes that exceeded the context window (Supple-mentary Fig. 1). Using direct structured query language queries, all clinical
notes from 60 days prior to surgery were extracted. Clinical notes included
all progress notes, emergency-related notes, operative-related notes, general
care notes, communication notes, and pathology reports. It is unlikely RAI
scores were recorded in any collected notes, as the RAI assessments were
collected and storedin a REDCap database according to study protocol.The
notes were then concatenated into one registry per patient. No further
preprocessing was done to preserve clinical context. A token counter, tik-token from OpenAI, was used to estimate the token count for each con-catenated registry. A conservative limit of 100k tokens was setas the context
window to limit loss of accuracy for the LLM models.
LLM systems
Two different LLM workﬂow architectures (agentic and single) were
developed for this study using zero-shot prompts (Fig. 2). See example of
prompts in Supplementary Appendix.
Agentic LLM system architecture
The RAI frailty survey comprises four separate sections: (1) Age, Sex and
Cancer, (2) Medical Co-Morbidities, (3) Cognition, Residence and
Activity of Daily Living, and (4) Activities of Daily Living and Cognitive
Decline. Each section comprises multiple questions that are assigned a
point value. The points are added to calculate a score for each section,
whicharethenadded toprovide a ﬁnalRAIfrailtyscore20. In thisstudy, we
deﬁned our agentic architecture to be a ﬁxed-path pipeline to mirror
agentic goal-directed behavior. To design the agentic architecture, sepa-rate prompts were created for each section of the RAI survey. LangGraph
by LangChain was utilized for the agentic workﬂow development34. The
tasks were to calculate scores for each separate section in the RAI survey
and then independently store the scores as shared states (Supplementary
Fig. 2). Once the sectional scores were generated, a simple function within
the workﬂow was used to calculate the RAI frailty score using previously
annotatedstates.The outputof theworkﬂowincludes theRAIfrailtyscore
and the generated sectional scores. The workﬂow allowed for multiple
entry points for each RAI sectional score for parallelization and prompt
chaining. This permits separate tasks to be independently processed in
parallel. All branches converged into one node tasked to sum the sectional
scores into a ﬁnal RAI frailty score.
https://doi.org/10.1038/s44484-026-00012-8
Article
npj Digital Surgery | (2026) 1:9 
4

---

<!-- Page 5 -->

Single LLM system architecture
To best compare the use of single prompt system versus an agentic
workﬂow system, a stitched version of the agentic workﬂow was used in
this single prompt development. Examples can be seen in Supplemen-tary Appendix. One zero-shot prompt was performed by the LLMs to
calculate the sectional scores, and a ﬁnal RAI score was generated for
each patient.
LLM model selection and analysis of RAI scores
To demonstrate usability across different model types with different para-meter counts, we selected 6 open-source models that can be deployed
behind institutional ﬁrewalls. In the month of May 2025, the following
LLMs were queried: Llama 3.1 8b, Llama 3.3 70b, Qwen 2.5 7b, Qwen2.5
72b, Qwen 3 30b and Mistral-Small 3.1 24b. These model families (Llama,
Qwen, Mistral) represent a release window between early 2024 and mid
2025, and parameter counts between 7b and 72b. Dense models include
Llama 3.1, Llama 3.3, Qwen 2.5, and Mistral-Small 3.1. Mixture-of-Experts
(MoE) model include Qwen 3. Two sizes of Qwen 2.5 (7b and 72b) were
selected to evaluate the impact of parameter scaling on performance. Model
details can be found in Supplementary Table 10.
For each LLM model, both LLM systems (agentic and single) were
tasked to calculate the RAI score of all patients using both clinical notes and
age at the date of operation. Preliminary analysis demonstrated that lighter
weightmodelssuchasLlama3.18bwereunabletoconsistentlycalculateage
from clinical notes. LLMs without reasoning techniques such as chain of
thought (CoT) have been shown to have poor performance on arithmetic
tasks35. In order to have consistent analysis, age was inserted in the prompt
across all models. After the RAI score was generated for each patient, a
binary classiﬁcation of frail/not frail was assigned to each patient (with
RAI > = 21denotingfrail20).AllcomputingwasdoneonMountSinai’sHigh
Performance Computing (HPC)36.
Evaluation of LLM performance and Statistics
We evaluated LLM performance in two ways. First, RAI scores were con-verted to a binary frailty classiﬁcation with the aforementioned threshold of
RAI > = 21 denoting “frail.” Second, continuous model-produced RAI
scores were compared to patient-reported, ground truth RAI scores using
root mean square error (RMSE) and Spearman’s ρ. Spearman’s ρ were also
calculated betweenmodel RAI scores to detectany substantial discrepancies
in model outputs. Classiﬁcation performance was evaluated using accuracy,
precision, recall, F1-score, and PR AUC. For each performance metric,
bootstrap methods were used to construct 95% conﬁdence intervals as well
as perform paired two-sided permutation tests to compare performances
betweenLLMsystems.Statisticalsigniﬁcancewassetatp < 0.05.Adjustedp-values were calculated using the Benjamini-Hochberg multiple testing
correction to control the False Discovery Rate37. All statistical analyses were
performed in Python 3.12.4.
Data availability
The dataset used in this study is not publicly available due to the inclusion of
protected patient health information.
Code availability
The codes and packages used in this study are available at https://github.
com/syen244/RAI-Agentic-Workﬂow.
Received: 20 November 2025; Accepted: 4 April 2026;
References
1.
Gleason, L. J. et al. FRAIL Questionnaire Screening Tool and Short-Term Outcomes in Geriatric Fracture Patients. J. Am. Med Dir. Assoc.
18, 1082–1086 (2017).
2.
Ambler, G. K. et al. Effect of frailty on short- and mid-term outcomes in
vascular surgical patients. Br. J. Surg. 102, 638–645 (2015).
3.
Khajoueinejad, N. et al. Preoperative Frailty and Malnutrition in
Surgical Oncology Patients Predicts Higher Postoperative Adverse
Events and Worse Survival: Results of a Blinded, Prospective Trial.
Ann. Surg. Oncol. 31, 2668–2678 (2024).
4.
Hanna, K., Ditillo, M. & Joseph, B. The role of frailty and prehabilitation
in surgery. Curr. Opin. Crit. Care 25, 717–722 (2019).
5.
Nidadavolu, L. S. et al. Preoperative Evaluation of the Frail Patient.
Anesth. Analg. 130, 1493–1503 (2020).
6.
Bernstein, I. A. et al. Comparison of Ophthalmologist and Large
Language Model Chatbot Responses to Online Patient Eye Care
Questions. JAMA Netw. Open 6, e2330320 (2023).
7.
Gilson, A. et al. How Does ChatGPT Perform on the United States
Medical Licensing Examination? The Implications of Large Language
Fig. 2 | Overview of LLM system workﬂows. Traditional method includes patient recorded surveys that calculates into the RAI score. Single LLM system utilizes a single
prompt along with clinical notes to calculate the RAI score. Agentic LLM system utilizes clinical prompts and multiple prompts to calcaulte the RAI score.
https://doi.org/10.1038/s44484-026-00012-8
Article
npj Digital Surgery | (2026) 1:9 
5

---

<!-- Page 6 -->

Models for Medical Education and Knowledge Assessment. JMIR
Med Educ. 9, e45312 (2023).
8.
Lopez-Ubeda, P. et al. Evaluation of large language models
performance against humans for summarizing MRI knee radiology
reports: A feasibility study. Int J. Med Inf. 187, 105443 (2024).
9.
Hu, D. et al. Large Language Models in Summarizing Radiology
Report Impressions for Lung Cancer in Chinese: Evaluation Study. J.
Med Internet Res. 27, e65547 (2025).
10. Van Veen, D. et al. Adapted large language models can outperform
medical experts in clinical text summarization. Nat. Med. 30,
1134–1142 (2024).
11. Lee, D. et al. Using Large Language Models to Automate Data
Extraction From Surgical Pathology Reports: Retrospective Cohort
Study. JMIR Form. Res. 9, e64544 (2025).
12. Cho, H. et al. Extracting lung cancer staging descriptors from
pathology reports: A generative language model approach. J.
Biomed. Inf. 157, 104720 (2024).
13. Choi, H. S. et al. Developing prompts from large language model for
extracting clinical information from pathology and ultrasound reports
in breast cancer. Radiat. Oncol. J. 41, 209–216 (2023).
14. Flanagan, C. P. et al. Large language models can accurately populate
Vascular Quality Initiative procedural databases using narrative
operative reports. J. Vasc. Surg. 81, 973–982 (2025).
15. Gu, B. et al. Scalable information extraction from free text electronic
health records using large language models. BMC Med Res.
Methodol. 25, 23 (2025).
16. Shah, K. et al. Large Language Model Prompting Techniques for
Advancement in Clinical Medicine. J. Clin. Med. 13, (2024).
17. Goodell, A. J. et al. Large language model agents can use tools to
perform clinical calculations. npj Digit. Med. 8, 163 (2025).
18. Patel, D. et al. Evaluating prompt engineering on GPT-3.5’s
performance in USMLE-style medical calculations and clinical
scenarios generated by GPT-4. Sci. Rep. 14, 17341 (2024).
19. Lin, H. S. et al. Frailty and post-operative outcomes in older surgical
patients: a systematic review. BMC Geriatr. 16, 157 (2016).
20. Hall, D. E. et al. Development and Initial Validation of the Risk Analysis
Index for Measuring Frailty in Surgical Populations. JAMA Surg. 152,
175–182 (2017).
21. Mehandru, N. et al. Evaluating large language models as agents in the
clinic. npj Digit. Med. 7, 84 (2024).
22. Gao, S. et al. Empowering biomedical discovery with AI agents. Cell
187, 6125–6151 (2024).
23. Zou, J. & Topol, E. J. The rise of agentic AI teammates in medicine.
Lancet 405, 457 (2025).
24. Chen, X. et al. Enhancing diagnostic capability with multi-agents
conversational large language models. npj Digit Med 8, 159 (2025).
25. Swanson, K. et al. The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies. Nature. (2025).
26. Huang, K. et al. Biomni: A General-Purpose Biomedical AI Agent.
bioRxiv, (2025).
27. Kee, X. L. J. et al. Use of a large language model with instruction-tuning for reliable clinical frailty scoring. J. Am. Geriatr. Soc. 72,
3849–3854 (2024).
28. Zhou, Y.Q. et al. A Large Language Model Approach to Identifying
Preoperative Frailty Among Older Adults From Clinical Notes. J. Am.
Geriatr. Soc. (2025).
29. Bedi,S.etal.TestingandEvaluationofHealthCareApplicationsofLarge
Language Models: A Systematic Review. JAMA 333, 319–328 (2025).
30. Rasal, S. & Hauer, E. Navigating complexity: Orchestrated problem
solving with multi-agent llms. arXiv preprint arXiv:2402.16713, (2024).
31. Hu, E. J. et al. LoRA: Low-Rank Adaptation of Large Language Models.
arXiv:2106.09685 https://doi.org/10.48550/arXiv.2106.09685 (2021).
32. Wang, S. et al. Reinforcement Learning Enhanced LLMs: A Survey.
arXiv:2412.10400 https://doi.org/10.48550/arXiv.2412.10400 (2024).
33. Goodfellow, I.J. et al. Generative Adversarial Networks.
arXiv:1406.2661 https://doi.org/10.48550/arXiv.1406.2661 (2024).
34. Wang, J. & Duan, Z. Agent AI with LangGraph: A Modular Framework
for Enhancing Machine Translation Using Large Language Models.
arXiv preprint arXiv:2412.03801, (2024).
35. Gambardella, A., Iwasawa, Y. & Matsuo, Y. Language models do hard
arithmetic tasks easily and hardly do easy arithmetic tasks. arXiv
preprint arXiv:2406.02356, (2024).
36. Kovatch, P. et al. Optimizing High-Performance Computing Systems
for Biomedical Workloads. IEEE Int Symp Parallel Distrib Process
Workshops Phd Forum, 2020. 2020: p. 183-192.
37. Benjamini, Y. & Hochberg, Y. Controlling the false discovery rate: a
practical and powerful approach to multiple testing. J. R. Stat. Soc.:
Ser. B (Methodol.) 57, 289–300 (1995).
Acknowledgements
This work was supported in part through the Minerva computational and
data resources and staff expertise provided by Scientiﬁc Computing and
Data at the Icahn School of Medicine at Mount Sinai and supported by the
Clinical and Translational Science Awards (CTSA) grant UL1TR004419 from
the National Center for Advancing Translational Sciences. This study was
additionally supported by a Clinical and Translation Science Award
(KL2TR004421) from the Icahn School of Medicine at Mount Sinai.
Author contributions
D.L.conceptualizedthestudy.D.L.andS.Y.collecteddata,designedtheLLM
frameworks and contributed to the manuscript. S.Y. and G.S. performed data
analysis. G.S. contributed to the manuscript. D.M. provided critical review.
E.K. edited the manuscript. N.C., G.N. and M.M. supervised the project.
Competing interests
The authors declare no competing interests.
Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s44484-026-00012-8.
Correspondence and requests for materials should be addressed to
Denise T. Lee.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral with regard to
jurisdictional claims in published maps and institutional afﬁliations.
Open Access This article is licensed under a Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License,
which permits any non-commercial use, sharing, distribution and
reproduction in any medium or format, as long as you give appropriate
credit to the original author(s) and the source, provide a link to the Creative
Commons licence, and indicate if you modiﬁed the licensed material. You
do not have permission under this licence to share adapted material
derived from this article or parts of it. The images or other third party
material in this article are included in the article’s Creative Commons
licence, unless indicated otherwise in a credit line to the material. If material
isnot includedin thearticle’s CreativeCommons licenceandyour intended
use is not permitted by statutory regulation or exceeds the permitted use,
you will need to obtain permission directly from the copyright holder. To
view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/.
© The Author(s) 2026
https://doi.org/10.1038/s44484-026-00012-8
Article
npj Digital Surgery | (2026) 1:9 
6

---
