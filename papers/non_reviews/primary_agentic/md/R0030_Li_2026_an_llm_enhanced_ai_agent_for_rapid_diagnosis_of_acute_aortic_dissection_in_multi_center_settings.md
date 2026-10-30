---
title: "An LLM-enhanced AI agent for rapid diagnosis of acute aortic dissection in multi-center settings."
first_author: "Li"
year: 2026
doi: "10.1016/j.isci.2026.117503"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0030_Li_2026_an_llm_enhanced_ai_agent_for_rapid_diagnosis_of_acute_aortic_dissection_in_multi_center_settings.pdf"
total_pages: 16
---

# An LLM-enhanced AI agent for rapid diagnosis of acute aortic dissection in multi-center settings.

**Authors/First Author:** Li  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1016/j.isci.2026.117503  
**Source PDF:** [R0030_Li_2026_an_llm_enhanced_ai_agent_for_rapid_diagnosis_of_acute_aortic_dissection_in_multi_center_settings.pdf](../pdf/R0030_Li_2026_an_llm_enhanced_ai_agent_for_rapid_diagnosis_of_acute_aortic_dissection_in_multi_center_settings.pdf)

---

<!-- Page 1 -->

Article
iScience
An LLM-enhanced AI agent for rapid diagnosis of
acute aortic dissection in multi-center settings
Graphical abstract
Highlights
• First multi-center study of AI agent for pre-imaging AAD
triage in emergency settings
• AAD-Agent demonstrates more stable sensitivity and F1-score than ML models
• Low-cost clinical indicators enable pre-imaging screening in
resource-limited settings
Authors
Hunian Li, Yuchen Pei, Tao Hu, ..., Jie Li,
Yutao Ma, Li Yan
Correspondence
ytma@ccnu.edu.cn (Y.M.),
yanli@tjh.tjmu.edu.cn (L.Y.)
In brief
Health sciences; Medicine; Medical
specialty; Internal medicine;
Cardiovascular medicine
Li et al., 2026, iScience 29, 117503
October 16, 2026 © 2026 The Authors. Published by Elsevier Inc.
https://doi.org/10.1016/j.isci.2026.117503
ll

---

<!-- Page 2 -->

iScience
Article
An LLM-enhanced AI agent 
for rapid diagnosis of acute aortic 
dissection in multi-center settings
Hunian Li,1,2,4 Yuchen Pei,3,4 Tao Hu,1,2 Xiaoyu Hu,3 Jiazhen Luo,1,2 Manli Zhu,1,2 Jie Li,1,2 Yutao Ma,3,* and Li Yan1,2,5,*
1Department of Emergency, Tongji Hospital, Tongji Medical College, Huazhong University of Science and Technology, Wuhan, China
2Department of Intensive Care Unit, Tongji Hospital, Tongji Medical College, Huazhong University of Science and Technology, Wuhan, China
3School of Computer Science, Central China Normal University, Wuhan, China
4These authors contributed equally 
5Lead contact
*Correspondence: ytma@ccnu.edu.cn (Y.M.), yanli@tjh.tjmu.edu.cn (L.Y.)
https://doi.org/10.1016/j.isci.2026.117503
SUMMARY
Acute aortic dissection (AAD) is a high-mortality cardiovascular emergency, yet early diagnosis before 
computed tomography angiography (CTA) remains challenging. We developed AAD-Agent as a pre-imaging 
triage aid—not as a replacement for CTA—and evaluated it in a retrospective, multi-center study. Using 869 
suspected patients from 3 Chinese hospitals for internal validation and 200 from 2 additional hospitals for 
external validation, we compared AAD-Agent against a machine learning (ML) ensemble model. The ML-ensemble model performed well internally (accuracy 0.948, F1-score 0.964) but deteriorated externally 
(0.540, 0.600). In contrast, AAD-Agent maintained external stability across LLMs: DeepSeek-R1 (accuracy 
0.715, F1-score 0.820), GPT-3.5 (0.715, 0.825), and GPT-4o (0.710, 0.803). Although the case-enriched design 
inflates these metrics, prevalence-adjusted negative predictive value ( ≈99.6% at 1% prevalence) supports 
AAD-Agent as a safe, low-cost rule-out aid to defer CTA in low-risk patients. Its low external specificity pre­
cludes confirmatory diagnosis, limiting use to rule out pending prospective validation.
INTRODUCTION
Acute aortic dissection (AAD) is a life-threatening cardiovascular 
emergency, posing a significant challenge to doctors worldwide 
due to its high fatality rate and rapid progression.1,2 This disorder 
is characterized by an intimal tear that permits blood extravasa­
tion into the aortic wall.3 As a time-sensitive disease, the mortal­
ity rate rises 1%–2% per h post-onset.4–6 Despite recent ad­
vances, timely diagnosis remains difficult, particularly in 
primary care and resource-limited settings where computed to­
mography angiography (CTA), the confirmatory standard, is not 
readily available.7 Moreover, unnecessary CTA scans, which ac­
count for up to 97.3% of CTAs ordered for suspected AAD, incur 
radiation exposure, contrast-induced nephropathy, and excess 
costs.8
Existing pre-imaging risk stratification tools have notable 
shortcomings. The aortic dissection detection risk score (ADD-RS) alone has low sensitivity in low-risk patients (5%–11%).9,10
Combining ADD-RS with D-dimer (<500 ng/mL) increases sensi­
tivity to >98% but yields poor specificity (18%–57%), leading to 
unnecessary CTAs and increased costs.8,11 Therefore, a fast, 
accessible, and generalizable screening tool, even with modest 
specificity, is urgently needed to safely rule out AAD before 
confirmatory CTA can be performed, particularly in settings 
where CTA is not immediately accessible.
In China, the clinical burden of AAD is compounded by high 
mortality, substantial costs, and the frequent misdiagnosis or de­
layed detection, especially in primary care settings with limited 
diagnostic expertise and resources. Although initiatives such as 
medical consortia have been implemented to strengthen primary 
healthcare, emergency systems remain overstretched, under­
scoring the pressing need for cost-effective diagnostic aid.12,13
ML models have been studied in the field of AAD, covering 
mortality risk prediction,14–18 in-hospital adverse events predic­
tion,19–22 therapeutic decision-making,23,24 and medical image 
analysis.25–31 However, their value in early AAD diagnosis re­
mains limited due to out-of-distribution issues and black box 
characteristics, which undermine generalization and interpret­
ability. For instance, Huo et al.’s study relied on demographic 
and fundamental laboratory indicators (e.g., age, gender, blood 
lipids, white blood cells [WBCs], and red blood cells [RBCs]) 
but overlooked strongly correlated clinical features, such as 
chest pain and hypertension, and lacked interpretable probabi­
listic assessments.14 Similarly, Liu et al. used 77 indicators 
across 4 machine learning (ML) methods for diagnostic predic­
tion, achieving moderate performance (recall and specificity 
around 75%), although collecting such an extensive set of vari­
ables is impractical in emergency department (ED) settings.15
Arita et al.’s ECG-based model demonstrated poor specificity 
(93% false-positive rate) and a low F1-score (0.128), suggesting 
iScience 29, 117503, October 16, 2026 © 2026 The Authors. Published by Elsevier Inc. 
1 
This is an open access article under the CC BY-NC license (http://creativecommons.org/licenses/by-nc/4.0/).
ll
OPEN ACCESS

---

<!-- Page 3 -->

limited diagnostic utility.16 These approaches either miss critical 
clinical context, demand excessive input variables, or suffer from 
poor generalizability and interpretability, and they cannot pro­
cess unstructured narrative data (e.g., free-text chief complaints) 
or actively guide diagnostic workflows, thereby limiting their inte­
gration into busy EDs.
Recent advances in large language models (LLMs) have 
demonstrated clinical reasoning capabilities, including triage ac­
curacy comparable to resident physicians in ED settings.32 In 
January 2025, the DeepSeek-R1 release uniquely displayed 
reasoning chains, thereby enhancing the transparency of 
LLMs.33 However, while these LLM systems remain reactive 
tools, they cannot proactively drive diagnostic workflows, syn­
thesize incomplete clinical data, adjust to evolving clinical con­
texts, or plan multi-step diagnosis strategies. These limitations 
restrict their ability to fully alleviate the diagnostic burden on phy­
sicians managing high-risk conditions, such as AAD, efficiently.
To address this gap, we developed AAD-Agent, an LLM-enhanced autonomous AI agent that emulates hierarchical 
emergency reasoning. It actively acquires data in three stages 
(demographics/symptoms→routine 
blood 
tests→D-dimer), 
dynamically updates risk estimates, and provides interpretable 
outputs. Designed as a rapid pre-imaging triage aid, AAD-Agent aims not to replace CTA but to safely rule out low-risk pa­
tients and defer unnecessary imaging, particularly in resource-limited settings or during initial triage to prioritize high-risk 
patients for confirmatory CTA.
In this retrospective multi-center study, we compared the 
AAD-Agent with a conventional ML-ensemble model using 
data from 869 clinically suspected AAD patients from 3 Chinese 
hospitals (internal validation) and 200 patients from 2 additional 
hospitals (external validation). The primary aim was to evaluate 
whether an LLM-based autonomous agent could achieve more 
stable diagnostic performance across heterogeneous datasets 
than a traditional ML model trained on the same structured vari­
ables. Crucially, AAD-Agent is intended solely as a pre-imaging 
screening support; any negative prediction must be integrated 
with overall clinical judgment, and positive cases warrant imme­
diate imaging confirmation.
RESULTS
Cohort baseline characteristics
During the study period from January 2022 to October 2023, a 
total of 2,116 patients were clinically suspected of AAD and 
admitted to EDs at 3 hospitals. After exclusion, 869 patients 
were included and were randomly divided into a training set 
(n = 695) and an internal validation set (n = 174) at an 80:20 ratio.
For external validation, an independent cohort of 200 patients 
was enrolled from 2 additional hospitals (details in STAR 
Methods). This validation is crucial for identifying domain shifts, 
a phenomenon that reflects the discrepancy in data distributions 
arising from different collection protocols or settings, shown in 
Figure 1. Ultimately, testing on the external dataset provides a 
rigorous assessment of the model’s ability to generalize beyond 
its training distribution and maintain performance in clinically 
relevant, heterogeneous scenarios (details shown in Table 1).
Compared with included patients, excluded patients (n = 1,247) 
had significantly fewer males (66.9% vs. 76.5%, p < 0.001) and 
lower AAD prevalence (60.9% vs. 65.5%, p = 0.033), suggesting 
a selection bias (full details in Table S2). This may affect the gener­
alizability of our findings, particularly to populations with a different 
sex ratio or lower disease prevalence.
Diagnostic performance of ML ensemble and AAD-Agent
The AAD-Agent leverages the knowledge comprehension and 
logical reasoning capabilities of LLMs to perform hierarchical 
Table 1. Cohort baseline characteristics
Variables
Total cohort (n = 869)
Training 
set (n = 695)
Internal validation 
set (n = 174)
External validation 
set (n = 200)
Gender
Female, no. (%)
207 (23.8%)
171 (24.6%)
36 (20.7%)
54 (27.00%)
Male, no. (%)
662 (76.2%)
524 (75.4%)
138 (79.3%)
146 (73.00%)
Age, median (IQR), y
57.0 (48.0–66.0)
57.0 (48.0–66.0)
57.5 (48.0–66.0)
61.48 (13.26)
Sudden-onset cases, no. (%)
310 (35.7%)
244 (35.1%)
66 (37.9%)
175 (87.50%)
Chest pain, no. (%)
633 (72.8%)
504 (72.5%)
129 (74.1%)
140 (70.00%)
Intense perspiration, no. (%)
225 (25.9%)
162 (23.3%)
63 (36.2%)
32 (16.00%)
Dyspnea, no. (%)
183 (21.1%)
129 (18.6%)
54 (31.0%)
35 (17.50%)
Hypertension history, no. (%)
564 (64.9%)
465 (66.9%)
99 (56.9%)
129 (64.50%)
SBP, median (IQR), mmHg
143.0 (121.0–160.0)
144.0 (121.0–160.0)
142.0 (122.0–161.5)
145.00 (127.50–172.25)
DBP, median (IQR), mmHg
56.0 (50.0–75.0)
56.0 (50.0–75.0)
55.5 (49.3–78.8)
87.50 (74.00–99.25)
RBC, median (IQR), ×1012/L
4.42 (4.01–4.79)
4.42 (3.97–4.79)
4.42 (4.07–4.79)
4.33 (3.89–4.73)
WBC, median (IQR), ×109/L
10.48 (7.93–13.52)
10.39 (7.85–13.21)
11.07 (8.11–14.42)
8.81 (6.76–11.50)
D-Dimer median (IQR), ug/mL
2.92 (0.51–14.93)
2.34 (0.42–10.64)
4.27 (0.95–19.91)
1.63 (0.41–5.01)
AAD(+), no. (%)
604 (69.5%)
483 (69.5%)
121 (69.5%)
155 (77.50%)
SBP, systolic blood pressure; DBP, diastolic blood pressure; RBC, red blood cell; WBC, white blood cell. In the internal development cohort (n = 869), 
604 patients (69.5%) had AAD confirmed by CTA, among whom type A dissection accounted for 50.7% (306 cases) and type B for 49.3% (298 cases).
2 
iScience 29, 117503, October 16, 2026 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 4 -->

and structured data integration for AAD risk prediction. As illus­
trated in Figure 2, the architecture of the AAD-Agent consists of 
three core components that collectively emulate and enhance 
clinical decision-making processes.
As shown in Table 2 and Figure 3, the ML-ensemble model 
achieved satisfactory predictive performance on the internal vali­
dation set (area under the receiver operating characteristic curve 
(AUC) = 0.974, sensitivity = 0.983, F1-score = 0.964). For the 
external validation test, the performance of the ML-ensemble 
model decreased (AUC = 0.708, F1-score = 0.600), indicating 
poor generalization due to dataset shift between the training 
and external cohorts (see the significant distribution difference 
in Figure S1).
DeLong’s test revealed no statistically significant differences 
in AUC between the ML ensemble model and the AAD-Agent us­
ing GPT-4o (AUC = 0.674, p = 0.1327) or Claude-3.5 (AUC = 
0.671, p = 0.4259). However, the agent using DeepSeek-R1 (Chi­
nese), GPT-3.5, and DeepSeek-R1 (English) demonstrated 
significantly lower AUC values than the ML ensemble model 
(p = 0.0011, p = 0.0003, and p = 0.0017, respectively). Despite 
the AUC comparisons, all LLM-based AAD-Agents demon­
strated substantially superior external robustness over the ML-ensemble model in terms of F1-score (bootstrap 95% confi­
dence interval [CI] excluding 0). Notably, all AAD-Agents 
achieved higher external sensitivity than the ML-ensemble 
model (e.g., GPT-3.5: 0.865 vs. 0.445), indicating a substantial 
reduction in the missed diagnosis rate. The diagnostic accu­
racies of different methods for type A and type B AAD on the in­
ternal validation dataset are provided in Figure S2. Detailed 
confusion matrices are provided in Figures S3 and S4.
Caution
Due to the case-enriched study design (AAD prevalence 69.5% 
in the total cohort vs. <1% in real-world ED chest pain popula­
tions), the reported positive predictive values (PPVs) and accu­
racy are inflated, whereas the negative predictive values 
(NPVs) are underestimated (i.e., true NPVs in real practice would 
be higher). Sensitivity and specificity are largely independent of 
disease prevalence. Therefore, readers should focus on sensi­
tivity and specificity when evaluating the agent’s intrinsic diag­
nostic performance. The true PPVs and NPVs under realistic 
prevalence (e.g., 1%) are provided in the sensitivity analysis 
later.
Sensitivity analysis for low-prevalence settings
The low NPVs observed in the case-enriched external cohort 
(Table 3) should be interpreted in the context of the unusually 
A
B
C
Figure 1. The overall framework of this study 
(A) Research approach: the upper image shows the conventional AAD diagnostic workflow, which is time-consuming, labor-intensive, and expertise dependent. 
The lower image shows the proposed AAD-Agent, an AI assistant that enhances decision-making, standardizes diagnosis, and addresses resource limitations. 
(B) Datasets: internal development cohort (3 hospitals, n = 869, split 80/20 into training and internal validation) and external validation cohort (2 additional 
hospitals, n = 200). Numbers of AAD-positive and AAD-negative patients are shown for each subset. 
(C) Key performance comparison (summary): the ML-ensemble model performs well internally (accuracy 0.948, F1 0.964) but deteriorates externally (accuracy 
0.540, F1 0.600). In contrast, the AAD-Agent maintains stable external performance across multiple LLMs (e.g., DeepSeek-R1 [Chinese]: accuracy 0.715, F1 
0.820; GPT-3.5: 0.715, 0.825; GPT-4o: 0.710, 0.803).
iScience 29, 117503, October 16, 2026 
3 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 5 -->

high AAD prevalence in this dataset (77.5%). Because PVs are 
strongly prevalence dependent, reduced NPV in such an en­
riched cohort is mathematically expected and does not neces­
sarily reflect poor intrinsic diagnostic performance. In contrast, 
sensitivity and specificity are largely prevalence independent 
and, therefore, provide more stable estimates of diagnostic 
capability across different clinical settings. Converting PVs to a 
clinically relevant prevalence using Bayes’ theorem is a standard 
approach recommended for evaluating a diagnostic test in case-enriched studies. Under real-world ED prevalence conditions, 
the estimated NPV would be expected to increase substantially. 
Therefore, the observed high sensitivity, together with preva­
lence-adjusted predictive performance, supports the potential 
utility of the proposed AAD-Agent as a rapid screening or pre-im­
aging triage assistive tool.
Comparison of feature distribution offset and model 
performance
To visually illustrate the distribution shifts between the training 
and external validation cohorts, we provide boxplots of key 
continuous variables (diastolic blood pressure [DBP], D-dimer, 
and the WBC count) in Figure S1. As shown in Table 3, the me­
dian DBP was 56.0 mmHg (interquartile range [IQR] 50.0–75.0) in 
the training set vs. 87.5 mmHg (IQR 74.0–99.2) externally 
(p < 0.001). D-dimer levels were also notably lower in the external 
cohort (median 1.63 vs. 2.34 μg/mL, p < 0.001), and the WBC 
count differed significantly as well (median 10.39 vs. 
8.81 × 109/L, p < 0.001). These differences suggest that the 
external cohort comprised patients with different hemodynamic 
and thrombotic profiles, likely contributing to the performance 
degradation observed in the ML-ensemble model.
Decision curve analysis
In the internal validation set (Figure 4), the ML-ensemble model 
consistently achieved the highest net benefit across thresholds 
of 0.0–0.8 (0.68–0.62). The AAD-Agent using Claude-3.5 ranked 
second, with net benefits decreasing from 0.62 to 0.56. The 
AAD-Agent using DeepSeek-R1 (Chinese) and DeepSeek-R1 
(English) showed comparable performance, marginally inferior 
to Claude-3.5 (0.61 vs. 0.62 at threshold 0.0, and 0.55 vs. 0.56 
at threshold 0.8). Despite weaker net benefit than the aforemen­
tioned models, the AAD-Agent using GPT-4o outperformed the 
‘‘treat all’’ and ‘‘treat none’’ strategies across almost all 
thresholds.
As shown in Figure 4, the net benefit of all models decreased 
as the threshold probability increased. The ML-ensemble model 
dominated low thresholds (0.77 at threshold 0.0 and 0.62 at 
threshold 0.3). However, the AAD-Agent using DeepSeek-R1 
(Chinese) consistently achieved the highest net benefit for 
thresholds >0.4 (0.59 at 0.4 and 0.49 at 0.9). Claude-3.5 and 
GPT-4o exhibited the lowest net benefit across all thresholds. 
Notably, the ML-ensemble model’s net benefit dropped below 
Figure 2. The architecture and workflow of the AAD-Agent 
The agent consists of three core components: brain (LLM core), perception and action toolkit (input layer), and memory and output. The input layer processes 
data in three hierarchical stages: (1) demographics and symptoms, (2) routine blood tests (RBC and WBC), and (3) D-dimer. The agent makes a prediction after 
each stage and terminates early if ‘‘AAD suspect’’ is reached; otherwise, it proceeds to the next stage. Final output includes a risk classification and a 
recommendation for CTA.
4 
iScience 29, 117503, October 16, 2026 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 6 -->

that of Claude-3.5 at thresholds ≥0.7 and below DeepSeek-R1 
variants at thresholds ≥0.4, indicating that its clinical utility is 
limited to low-risk decision thresholds.
Calibration curves
This study also evaluated the probabilistic prediction reliability 
of each model on both internal and external validation sets, 
with results shown in Figure 5. On the internal validation set, 
the calibration curves of LLM-enhanced agent models, such 
as Claude-3.5, DeepSeek-R1 (English/Chinese), GPT-3.5, and 
GPT-4o, closely matched the ideal calibration curve, indicating 
excellent consistency in their probabilistic predictions under 
homogeneous data distributions. In contrast, the ML-ensemble 
integration learning model exhibited significant shortcomings: 
within the low-to-mid prediction probability range (0.2–0.6), its 
predicted positive probabilities were substantially higher than 
the actual positive sample proportions (with some intervals 
showing an actual positive rate of 0%), reflecting a pronounced 
overconfidence bias; only in the high-risk range near a predic­
tion probability of 1.0 did the model’s predictions align closely 
with actual outcomes.
In the external validation set, the calibration performance of 
LLM-enhanced models remained stable, with calibration curves 
generally close to the ideal and no significant systematic bias 
observed, indicating strong generalization to probabilistic predic­
tion across diverse data distributions. In contrast, the ML-ensemble model exhibited the opposite bias patterns during the 
external validation, with its calibration curves consistently remain­
ing above the ideal curve. This result suggests that the model’s 
predicted positive rates were generally lower than the actual event 
occurrence rates, with the bias being particularly pronounced in 
the medium-to-high prediction probability intervals.
Overall, LLM-enhanced AAD-Agent models demonstrate sta­
ble calibration across both internal and external validation data­
sets, whereas the ML ensemble exhibits inconsistent bias.
Comparison with primary care physicians
In this study, we systematically compared the diagnostic perfor­
mance measured by fasle-negative rate (1-sensitivity) and false-positive rate (1-specificity), between 18 primary care physicians 
and 5 state-of-the-art LLM-enhanced AAD-Agents on a subset 
of 50 real-world clinical cases from the internal validation set.
Table 2. Performance of different LLM-enhanced AAD-Agents in different datasets
Datasets
AAD-Agent
AUC
95% CI
p 
(DeLong)a
Accuracy
Specificity
Sensitivity
PPV
NPV
F1-score
ΔF1b
Internal 
validation
ML ensemble
0.974
0.936– 
0.997
–
0.948
0.868
0.983
0.944
0.958
0.964
–
DeepSeek-R1 
(English)
0.856
0.805– 
0.901
–
0.822
0.943
0.769
0.969
0.641
0.857
–
DeepSeek-R1 
(Chinese)
0.917
0.875– 
0.958
–
0.914
0.925
0.910
0.965
0.817
0.937
–
GPT-3.5
0.855
0.793– 
0.915
–
0.879
0.793
0.917
0.910
0.808
0.915
–
GPT-4o
0.880
0.828– 
0.927
–
0.862
0.925
0.835
0.962
0.710
0.943
–
Claude-3.5
0.881
0.831– 
0.925
–
0.856
0.943
0.818
0.971
0.694
0.888
–
External 
validation
ML ensemble
0.708
0.620– 
0.786
–
0.540
0.867
0.445
0.920
0.312
0.600
–
DeepSeek-R1 
(English)
0.541
0.463– 
0.617
0.0017
0.655
0.333
0.748
0.795
0.278
0.771
a0.171b
DeepSeek-R1 
(Chinese)
0.564
0.497– 
0.630
0.0012
0.715
0.289
0.839
0.802
0.342
0.820
a0.220b
GPT-3.5
0.532
0.471– 
0.599
0.0002
0.715
0.200
0.865
0.788
0.300
0.825
a0.225b
GPT-4o
0.674
0.567– 
0.728
0.1327
0.710
0.533
0.761
0.849
0.393
0.803
a0.203b
Claude-3.5
0.671
0.594– 
0.743
0.4260
0.625
0.756
0.587
0.892
0.347
0.708
a0.108b
For LLM-based AAD-Agents, AUC values were computed from the confidence scores (e.g., logit or softmax outputs) provided by each model. Impor­
tantly, because the probability outputs of the agents are often poorly calibrated, the reported AUC values for these agents should be interpreted with 
caution. The binary classification metrics (accuracy, sensitivity, specificity, and F1-score) are more reliable indicators of screening performance. AAD-Agents’ utility is based primarily on sensitivity and F1-score, not on AUC comparisons.
aDeLong: the DeLong test compares the AUC values of various AAD-Agents against those of the ML ensemble on an external validation set, with the 
ML ensemble serving as the reference.
bΔF1: after 1,000 bootstrap resampling iterations, the F1-scores of all AAD-Agents were significantly higher than those of the ML ensemble (p < 0.01); 
the specific differences are shown in the F1 column of the table; * represents p <0.01 (external validation set, n = 200; internal validation set, n = 174).
iScience 29, 117503, October 16, 2026 
5 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 7 -->

As shown in Figure 6, primary care physicians exhibited 
a high miss rate of 19.6% and an extremely elevated 
misdiagnosis rate of 53.3%. In stark contrast, all evaluated 
LLMs demonstrated substantially superior performance 
across both metrics. Claude-3.5 and DeepSeek-R1 (English) 
achieved the lowest miss rate at 4.0%, corresponding to a 
sensitivity of 96.0%. However, Claude-3.5 had a relatively 
high misdiagnosis rate of 20.0%, while DeepSeek-R1 (En­
glish) showed a more favorable trade-off with a misdiagnosis 
rate of 12.0%.
GPT-4o presented the most balanced performance, with a 
false-negative rate of 8.0% (sensitivity = 92.0%) and the lowest 
false-positive rate of 4.0%. DeepSeek-R1 (Chinese) and 
GPT-3.5 showed intermediate performance. DeepSeek-R1 (Chi­
nese) had a false-negative rate of 12.0% and a false-positive 
rate of 8.0%, while GPT-3.5 had a false-negative rate of 16.0% 
and a false-positive rate of 8.0%.
Conclusion
The AAD-Agent represents a preliminary proof of concept for 
LLM-enhanced autonomous agents in emergency cardiovascu­
lar rule-out screening. Using only low-cost and rapidly available 
clinical and laboratory data, it maintained sensitivity above 0.80 
across heterogeneous cohorts. Although its overall discrimina­
tive performance was modest, with AUC values of 0.532– 
0.674, its specificity was low. This trade-off may be acceptable 
in the specific context of pre-imaging triage, where the primary 
goal is to help rule out AAD rather than confirm the diagnosis. 
Prospective validation in unselected, real-world emergency pop­
ulations is essential before any clinical application.
DISCUSSION
The AAD-Agent is designed as a rule-out triage adjunct rather 
than a full replacement for CTA. In low-prevalence populations 
Figure 3. The receiver operating characteristic (ROC) and multiple metrics of the different AAD-Agents on internal and external sets 
(A) ROC curves of ML ensemble for internal validation (n = 174, AUC = 0.974) and external validation (n = 200, AUC = 0.708). The sharp drop in AUC indicated poor 
generalization and overfitting. Error bars, where shown, represent 95% confidence intervals estimated by bootstrap resampling (1,000 iterations). 
(B) Internal vs. external validation across PPV, NPV, AUC, sensitivity, and specificity. All external metrics are ≤internal ones, with a contracted radar area, 
confirming performance decay on external data.
6 
iScience 29, 117503, October 16, 2026 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 8 -->

with rare AAD, its high NPV enables clinicians to safely defer im­
mediate CTA for low-risk patients, mitigating unnecessary radi­
ation, contrast exposure, and medical expenditures. Embed­
ding hierarchical clinical reasoning with an autonomous agent 
architecture substantially boosts AAD identification and deci­
sion-making in ED settings. External validation confirms that 
the AAD-Agent delivers more stable sensitivity and F1-score 
across heterogeneous cohorts than traditional ML models, 
relying solely on cheap, instantly obtainable clinical and labora­
tory data.
Robustness, calibration, and generalization of LLM-based agents
Beyond conventional discrimination metrics, the AAD-Agent 
demonstrated superior reliability in clinical decision support. De­
cision curve analysis (Figure 4) showed that in the external vali­
dation, although the ML ensemble achieved the highest net 
benefit at thresholds ≤0.3, DeepSeek-R1 (Chinese) became su­
perior at thresholds ≥0.4. This threshold-dependent reversal 
suggests that AAD-Agents are preferable when clinicians adopt 
a higher risk tolerance for confirmatory imaging, aligning with 
their intended role as a pre-imaging triage tool.
Calibration curves (Figure 5) further revealed that all AAD-Agents maintained stable probability estimates close to ideal 
calibration across both internal and external datasets, whereas 
the ML ensemble exhibited overconfidence in low-risk intervals 
internally and systematic underestimation of risk externally. 
Thus, the probability outputs by the AAD-Agent are more reliable 
for clinical decision-making.
The striking difference in external robustness between the 
AAD-Agent and the ML-ensemble model can be explained by 
two factors. First, the AAD-Agents operate on narrative clinical 
descriptions that incorporate contextual semantics, making 
them less sensitive to exact numerical thresholds and distribu­
tional shifts. In contrast, the ML-ensemble model relies on fixed 
feature distributions learned from the training set; when the 
external cohort showed markedly different D-dimer levels, blood 
pressure, and WBC counts (Table 3), its decision boundaries 
became ineffective. Second, the hierarchical, multi-stage 
reasoning of the AAD-Agent (demographics/symptoms→blood 
count→D-dimer) mimics a clinician’s adaptive workflow, dynam­
ically recalibrating risk estimates as more data become avail­
able. This design reduces overfitting to any single data 
distribution.
To ensure a fair comparison, the ML-ensemble model under­
went systematic hyperparameter tuning using GridSearchCV 
with 5-fold cross-validation, a two-stage coarse-to-fine search, 
and optimization for mean cross-validated AUC (see Table S1). 
Despite this rigorous procedure, the ensemble still failed to 
generalize to the external cohort. This finding underscores a 
fundamental limitation of conventional ML in multi-center set­
tings: even optimal hyperparameters cannot compensate for 
distribution shift when the training and target distributions differ 
substantially. It also highlights that the superior generalization of 
AAD-Agents does not stem from a lack of tuning in the compar­
ator but from fundamentally different inductive biases.
Although conventional ML models and zero-shot LLM-based 
agents are not methodologically identical, they represent two 
clinically relevant paradigms for early AAD screening: a super­
vised structured-data model optimized on the development 
cohort and a prompt-based reasoning agent that uses a pre­
trained LLM without task-specific fine-tuning. We, therefore, 
included this comparison not to claim direct algorithmic equiva­
lence but to evaluate whether a zero-shot LLM-agent framework 
can maintain screening performance under external cohort shift 
when applied to the same staged clinical inputs. This deploy­
ment-oriented comparison is particularly relevant for emergency 
triage, where rapid adaptation across institutions, limited local 
training data, and interpretable stepwise reasoning are impor­
tant. Accordingly, we interpret the findings as exploratory 
Table 3. Analysis of feature distribution deviation between training set and external dataset
Variables
Training set (n = 695)
External validation set (n = 200)
χ2/D statistic
p value
Gender
–
–
0.35
0.551
Female, no. (%)
171 (24.6%)
54 (27.00%)
–
–
Male, no. (%)
524 (75.4%)
146 (73.00%)
–
–
Age, median (IQR), y
57.0 (48.0–66.0)
61.48 (13.26)
0.2008
<0.001
Sudden-onset cases, no. (%)
244 (35.1%)
175 (87.50%)
169.12
<0.001
Chest pain, no. (%)
504 (72.5%)
140 (70.00%)
0.37
0.542
Intense perspiration, no. (%)
162 (23.3%)
32 (16.00%)
4.47
0.035
Dyspnea, no. (%)
129 (18.6%)
35 (17.50%)
0.06
0.812
Hypertension history, no. (%)
465 (66.9%)
129 (64.50%)
0.30
0.582
SBP, median (IQR), mmHg
144.0 (121.0–160.0)
145.00 (127.50; 172.25)
0.1329
0.007
DBP, median (IQR), mmHg
56.0 (50.0–75.0)
87.50 (74.00; 99.2)
0.5278
<0.001
RBC, median (IQR), ×1012/L
4.42 (3.97–4.79)
4.33 (3.89; 4.73)
0.1225
0.0171
WBC, median (IQR), ×109/L
10.39 (7.85–13.21)
8.81 (6.76; 11.50)
0.1915
<0.001
D-dimer median (IQR), ug/mL
2.34 (0.42–10.64)
1.63 (0.41; 5.01)
5.29
<0.001
AAD(+), no. (%)
483 (69.5%)
155 (77.50%)
0.4808
0.034
Continuous variables are expressed as mean ± standard deviation or median (interquartile range); the Kolmogorov-Smirnov (KS) test is used for contin­
uous variables, and the χ2 test is used for categorical variables.
iScience 29, 117503, October 16, 2026 
7 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 9 -->

evidence of external robustness and workflow feasibility, rather 
than as definitive proof that LLM-based agents are universally 
superior to conventional ML models.
Clinical utility, workflow integration, and comparison 
with physicians
The most widely adopted pre-imaging risk stratification tool, ADD-RS combined with D-dimer, has demonstrated high sensitivity but 
low specificity (18%–57%) in prior studies. However, its real-world 
application depends on the consistent documentation of specific 
clinical features (e.g., pulse deficit, mediastinal widening on chest 
X-ray), which are often inconsistently recorded across centers, 
particularly in resource-limited or busy emergency settings. In 
our multi-center retrospective dataset, several ADD-RS compo­
nents were not uniformly documented, precluding a direct head-to-head comparison, yet this very limitation underscores a prac­
tical gap that the AAD-Agent is uniquely positioned to fill.
Unlike static risk scores, the AAD-Agent offers three intercon­
nected practical advantages.
Speed and feasibility
In contrast to previous models that required extensive variable 
sets or lacked interpretability, the present study focuses on 
rapidly accessible indicators that can be feasibly applied even 
in primary hospitals, ensuring both timeliness and cost-effective­
ness. This approach aligns with China’s healthcare infrastructure 
and socioeconomic realities, offering a more practical and scal­
able solution. We emphasize that the AAD-Agent is not intended 
to replace CTA, the diagnostic gold standard. Rather, it is de­
signed as a pre-imaging triage tool for clinical scenarios where 
CTA is not readily available, such as in primary EDs without 
24/7 CT capability, during ambulance transport, or in resource-constrained settings. In such contexts, a rapid, low-cost 
screening tool with moderate-to-high sensitivity (0.76–0.87) 
and acceptable NPV can help prioritize patients for urgent trans­
fer or immediate CTA. This trade-off, prioritizing sensitivity over 
specificity, is justified because missing a diagnosis is far more 
harmful than performing an unnecessary CTA.
Scalability across hospital tiers
The most significant difference between our study and previous 
studies is that we have extensively validated our approach 
across multiple levels with heterogeneous patient populations. 
While the conventional ML-ensemble model showed significant 
deterioration during external validation (F1-score dropping 
from 0.964 to 0.600), all AAD-Agents maintained robust perfor­
mances (F1-score > 0.8) across cohorts with substantially 
different clinical profiles (Table 3). Our results suggest that 
LLM-based AAD-Agents may be more robust to between-site 
differences in distribution than conventional ML models. This 
finding aligns with previous observations that LLMs possess 
inherent generalization capabilities beyond their training distri­
butions.34 Nevertheless, this finding should be interpreted 
cautiously, and further validation is needed before this observa­
tion can be generalized.
User-friendly workflow integration
Traditional LLM-based tools are passive question-answering 
systems that require clinicians to manually formulate queries. 
In contrast, the AAD-Agent proactively structures the diagnostic 
workflow by guiding physicians through a hierarchical, stepwise 
data-acquisition process (demographics→hematology→ 
biomarkers), dynamically updating risk estimates and 
Figure 4. Decision curve analysis for all models in internal and external validation 
Decision curve analysis was performed to evaluate the clinical net benefit of each model across a range of threshold probabilities (0.0–1.0 at 0.2 intervals) in both 
the internal validation cohort (n = 174) and the external validation cohort (n = 200). The net benefits of ‘‘treat all’’ and ‘‘treat none’’ strategies were included as 
references. In the internal validation (left image), the ML ensemble shows the highest net benefit at all thresholds. In the external validation (right image), the ML 
ensemble is superior at low thresholds (≤0.3), but DeepSeek-R1 (Chinese) becomes superior at thresholds ≥0.4. This threshold-dependent reversal suggests 
that model choice should align with clinical risk tolerance. This result indicates that LLM-enhanced models are preferable when clinicians adopt a higher risk 
tolerance for confirmatory imaging, which aligns with their role as a pre-imaging triage tool in resource-limited settings.
8 
iScience 29, 117503, October 16, 2026 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 10 -->

recommending CTA when high-risk features are detected. 
Unlike standard LLM interfaces,35–37 the AAD-Agent pro­
vides proactive, case-based guidance, reducing cognitive 
burden and enhancing usability in fast-paced EDs.
To further assess clinical relevance, we compared diagnostic 
performance between 18 primary care physicians and 5 AAD-Agents on a subset of 50 real-world cases (Figure 6). Physicians 
exhibited a high miss rate of 19.6% and an extremely elevated 
misdiagnosis rate of 53.3%. In stark contrast, Claude-3.5 and 
DeepSeek-R1 (English) achieved the lowest miss rate (4.0%) at 
the cost of higher misdiagnosis rates (20.0% and 12.0%, respec­
tively). These findings provide hypothesis-generating evidence 
that AAD-Agents may serve as effective safety nets, but this 
interpretation requires confirmation in large, real-time clinical 
studies with physicians operating under actual workflow 
constraints.
Thus, rather than competing with ADD-RS, the AAD-Agent of­
fers a complementary, automated alternative for scenarios in 
which risk-score components are unavailable, stepwise deci­
sion support is preferred, or clinicians seek an objective, 
data-driven second opinion to inform triage decisions. De­
ployed responsibly in a human-in-the-loop system, the AAD-Agent offers a transformative opportunity to enhance diag­
nostic safety and reduce errors globally, though prospective 
validation remains essential.
Implication of the case-enriched design for 
performance interpretation
A critical methodological consideration is the case-enriched 
sampling strategy employed in this study. The AAD prevalence 
in our internal and external cohorts was approximately 70% 
and 78%, respectively, which is substantially higher than the 
<1% prevalence typically seen in real-world ED chest pain pop­
ulations. This enrichment was necessary to ensure adequate 
statistical power for model training with a balanced number of 
positive and negative cases. However, it has important implica­
tions for how we interpret our performance metrics.
Measures, such as accuracy, PPV, and F1-score, are preva­
lence dependent and, therefore, inflated in our dataset. 
Conversely, NPV is underestimated. For a screening tool in­
tended for rule-out, NPV is the most clinically relevant metric. 
The low NPV values observed in the case-enriched external 
cohort (Table 3) should be interpreted in the context of the un­
usually high AAD prevalence in this dataset (77.5%). Because 
PVs are strongly prevalence dependent, reduced NPV in such 
an enriched cohort is mathematically expected and does not 
necessarily reflect poor intrinsic diagnostic performance. In 
contrast, sensitivity and specificity are largely prevalence-inde­
pendent and therefore provide more stable estimates of diag­
nostic capability across different clinical settings.
To bridge the gap between our enriched design and clinical re­
ality, we applied Bayes’ theorem to adjust for a hypothetical 1% 
AAD prevalence, a realistic estimate for undifferentiated ED 
chest pain. Using the observed sensitivity (∼0.85) and specificity 
(∼0.4) of the best-performing AAD-Agent, the estimated NPV 
was approximately 99.6%, meaning fewer than 4 false-negative 
results per 1,000 negative tests. This mathematical exercise 
strongly supports the AAD-Agents’ potential as a safe, rule-out 
tool to defer unnecessary CTA in low-risk patients. In pre-hospi­
tal triage or primary EDs without 24/7 CTA, the primary goal is to 
rule out AAD (high NPV) and to avoid missing a true case. The 
cost and risk of a false-positive CTA, though real, are acceptable 
in this specific pre-imaging triage context, because the conse­
quence of a missed AAD-rapidly progressive mortality is dispro­
portionately more severe than the finite risk of an unneces­
sary CTA.
Figure 5. Calibration curves of each model on internal and external validation sets 
The dashed line represents the ideal calibration curve; the closer a model’s curve is to this line, the better its probabilistic calibration performance. The ML-ensemble model exhibits overconfidence in low-probability intervals during the internal validation (n = 174) but systematically underestimates risk in the external 
validation (n = 200); in contrast, LLM-enhanced models maintain consistent calibration performance across both validation scenarios.
iScience 29, 117503, October 16, 2026 
9 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 11 -->

Indeed, the widely used ADD-RS with D-dimer strategy has 
similarly low specificity (18%–57%) and is still recommended 
for rule-out purposes. Therefore, the AAD-Agent is clinically suit­
able for its intended use as a rapid pre-imaging screening aid, 
not as a replacement for CTA, but as a tool that can increase cli­
nicians’ confidence in deferring immediate CTA when the result 
is negative and expedite triage for confirmatory imaging when 
the result is positive. Furthermore, we emphasize that sensitivity 
and NPV, rather than overall accuracy or F1-score, should be the 
primary metrics for evaluating the clinical utility of this tool, and 
that prospective validation in unselected cohorts is essential to 
confirm these estimates.
Limitations of the study
This study has several important limitations. First, its retrospec­
tive design and reliance on unstructured electronic medical re­
cords led to inconsistent documentation and substantial data 
loss (59% of eligible patients were excluded). Compared to 
included patients, excluded patients had fewer males and lower 
AAD prevalence, indicating potential selection bias (detailed in 
Data S1). Prospective studies with standardized data collection 
are needed.
Second, all external validation datasets were collected exclu­
sively from central China, limiting generalizability to other re­
gions, ethnic populations, and healthcare systems. Multi-center 
validation across more geographically and clinically diverse set­
tings is, therefore, needed. Third, as detailed in the ‘‘implication 
of the case-enriched design’’ section previously, the enrichment 
of our cohorts inflates PPV and underestimates NPV. Readers 
should, therefore, prioritize sensitivity and NPV when evaluating 
the AAD-Agent’s rule-out potential. Fourth, direct comparison 
with the established ADD-RS plus D-dimer strategy was not 
feasible because several required variables were not consis­
tently documented across centers. A head-to-head prospective 
comparison is a high priority for future research.
Fifth, AAD-Agent was designed for early pre-imaging 
screening; its applicability to post-diagnosis management, sur­
gical decision support, or long-term prediction remains un­
tested. Finally, the simulated case-based evaluation cannot fully 
replicate real clinical complexity, and long-term patient out­
comes were not assessed.
Additionally, while we reported the proportions of type A and 
type B AAD (50.7% and 49.3%, respectively), information on 
false lumen patency or occlusion was not available in the retro­
spective electronic medical records. Because clinical presenta­
tion may vary with false lumen status, the diagnostic perfor­
mance of AAD-Agent across these subgroups could not be 
assessed. Future prospective studies should collect these de­
tails to enable more granular validation.
We strongly caution against clinical use until such prospective 
studies are completed.
RESOURCE AVAILABILITY
Lead contact
Requests for further information and resources should be directed to and will 
be fulfilled by the lead contact, Li Yan. (yanli@tjh.tjmu.edu.cn).
Materials availability
This study did not generate new, unique reagents.
Data and code availability
• The de-identified individual patient data generated in this study are not 
publicly available due to patient privacy concerns and restrictions 
imposed by the ethical approval. These data may be obtained from 
the lead contact upon reasonable request.
• The original code generated in this study has been deposited at GitHub 
(https://github.com/ycpei24/AAD-Agent) and is publicly available as of 
the date of publication. Accession numbers are listed in the key 
resources table.
• Any additional information required to reanalyze the data reported in this 
paper is available from the lead contact upon request.
ACKNOWLEDGMENTS
The work was funded by the National Natural Science Foundation of China 
(grant nos. 72574075 and 72274067), both awarded to L.Y. The funders had 
no role in study design, data collection, data analysis, data interpretation, 
writing of the report, or deciding to submit the paper for publication.
AUTHOR CONTRIBUTIONS
Conceptualization, L.Y. and Y.M.; data curation, H.L., Y.P., T.H., X.H., J. Luo, 
M.Z., J. Li, L.Y., and Y.M.; investigation, H.L., T.H., J. Luo, M.Z., J. Li, and L.Y.; 
formal analysis, H.L., Y.P., J. Li, X.H., and Y.M.; methodology, H.L., Y.P., L.Y., 
and Y.M.; software, Y.P., X.H., J. Li, and Y.M.; validation, H.L., Y.P., J. Li, X.H., 
L.Y., and Y.M.; funding acquisition, L.Y.; project administration, L.Y. and Y.M.; 
supervision, L.Y. and Y.M.; writing – original draft, H.L. and Y.P.; writing – re­
view and editing, L.Y., Y.M., H.L., and Y.P.
DECLARATION OF INTERESTS
The authors declare no competing interests.
Figure 6. Comparison of false-positive and false-negative rates 
between primary care physicians and LLM-based AAD-Agents 
False-negative rate vs. False-positive rate (1-sensitivity vs. 1-specificity). 
Physicians show a high false-negative rate (19.6%) and a very high false-positive rate (53.3%) (physicians, n = 18; cases from internal validation cohort, 
n = 50). All five AAD-Agents substantially outperform physicians. GPT-4o 
achieves the most balanced trade-off false-negative rate 8.0%, false-positive 
rate 4.0%) Bar chart of false-negative rates and false-positive rates for each 
AAD-Agent and physicians. Claude-3.5 and DeepSeek-R1 (English) have the 
lowest false-negative rates (4.0%) but higher false-positive rates (20.0% and 
12.0%, respectively). GPT-4o has the lowest false-positive rate (4.0%).
10 
iScience 29, 117503, October 16, 2026 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 12 -->

DECLARATION OF GENERATIVE AI AND AI-ASSISTED 
TECHNOLOGIES IN THE WRITING PROCESS
During the preparation of this work, the authors used DeepSeek to improve 
language readability. The authors reviewed and edited the content and take 
full responsibility for the publication.
STAR★METHODS
Detailed methods are provided in the online version of this paper and include 
the following:
• KEY RESOURCES TABLE
• EXPERIMENTAL MODEL AND STUDY PARTICIPANT DETAILS
• METHOD DETAILS
○Data processing
○Machine learning model construction
○AAD-agent construction
○Example of the structured prompt used for AAD-Agent (stage 1-de­
mographics & symptoms)
• QUANTIFICATION AND STATISTICAL ANALYSIS
○Statistical analysis
○Implementation details
○Model performance evaluation
○Role of funding source
SUPPLEMENTAL INFORMATION
Supplemental information can be found online at https://doi.org/10.1016/j.isci. 
2026.117503.
Received: January 2, 2026
Revised: May 20, 2026
Accepted: August 26, 2026
REFERENCES
1. Nienaber, C.A., and Clough, R.E. (2015). Management of acute aortic 
dissection. 
Lancet 
385, 
800–811. 
https://doi.org/10.1016/S0140-6736(14)61005-9.
2. Bossone, E., and Eagle, K.A. (2021). Epidemiology and management of 
aortic disease: aortic aneurysms and acute aortic syndromes. Nat. Rev. 
Cardiol. 18, 331–348. https://doi.org/10.1038/s41569-020-00472-6.
3. Erbel, R., Aboyans, V., Boileau, C., Bossone, E., Bartolomeo, R.D., Egge­
brecht, H., Evangelista, A., Falk, V., Frank, H., Gaemperli, O., et al. (2014). 
2014 ESC Guidelines on the diagnosis and treatment of aortic diseases: 
Document covering acute and chronic aortic diseases of the thoracic 
and abdominal aorta of the adult. The Task Force for the Diagnosis and 
Treatment of Aortic Diseases of the European Society of Cardiology 
(ESC). Eur. Heart J. 35, 2873–2926. https://doi.org/10.1093/eurheartj/ 
ehu281.
4. Zhu, M., Li, J., and Yan, L. (2025). A qualitative study of prehospital emer­
gency care for acute aortic coarctation. Med. Soc. 38, 130–137. https:// 
doi.org/10.13723/j.yxysh.2025.06.018.
5. Luo, J., Fang, Y., Hu, T., Xiao, Y., Shan, W., Huang, S., and Yan, L. (2024). 
Analysis of risk factors for in-hospital and post-discharge death within 
180 days in patients with acute aortic dissection. Shandong Med. J. 64, 
10–14. https://doi.org/10.3969/j.issn.1002-266X.2024.21.003.
6. Zheng, D., Huang, S., and Yan, L. (2019). A Retrospective Study on the 
5-Year Survival of 306 Patients with Aortic Dissection. Mil. Med. J. South. 
China 33, 791–793. https://doi.org/10.13730/j.issn.1009-2595.2019. 
11.017.
7. Bima, P., Pivetta, E., Nazerian, P., Toyofuku, M., Gorla, R., Bossone, E., 
Erbel, R., Lupia, E., and Morello, F. (2020). Systematic Review of Aortic 
Dissection Detection Risk Score Plus D-dimer for Diagnostic Rule-out 
Of Suspected Acute Aortic Syndromes. Acad. Emerg. Med. 27, 1013– 
1027. https://doi.org/10.1111/acem.13969.
8. Nazerian, P., Mueller, C., Soeiro, A.d.M., Leidel, B.A., Salvadeo, S.A.T., 
Giachino, F., Vanni, S., Grimm, K., Oliveira, M.T., Pivetta, E., et al. 
(2018). Diagnostic Accuracy of the Aortic Dissection Detection Risk Score 
Plus D-Dimer for Acute Aortic Syndromes: The ADvISED Prospective 
Multicenter Study. Circulation 137, 250–258. https://doi.org/10.1161/CIR­
CULATIONAHA.117.029457.
9. Zaschke, L., Habazettl, H., Thurau, J., Matschilles, C., Go¨ hlich, A., Mon­
tagner, M., Falk, V., and Kurz, S.D. (2020). Acute type A aortic dissection: 
Aortic Dissection Detection Risk Score in emergency care - surgical delay 
because of initial misdiagnosis. Eur. Heart J. Acute Cardiovasc. Care 9, 
S40–S47. https://doi.org/10.1177/2048872620914931.
10. Ohle, R., Anjum, O., Bleeker, H., and McIsaac, S. (2019). What Is the Spec­
ificity of the Aortic Dissection Detection Risk Score in a Low-prevalence 
Population? Acad. Emerg. Med. 26, 632–638. https://doi.org/10.1111/ 
acem.13634.
11. Morello, F., Mueller, C., Soeiro, A.d.M., Leidel, B.A., Salvadeo, S.A.T., and 
Nazerian, P.; ADvISED Investigators (2018). Response by Morello et al to 
Letters Regarding Article, ‘‘Diagnostic Accuracy of the Aortic Dissection 
Detection Risk Score Plus D-Dimer for Acute Aortic Syndromes: The 
ADvISED Prospective Multicenter Study.’’. Circulation 138, 448–449. 
https://doi.org/10.1161/CIRCULATIONAHA.118.034861.
12. Fang, Y., Hu, T., Yan, L., Luo, J., Xiao, Y., Huang, S., and Li, S. (2022). Anal­
ysis of countermeasure of pre-hospital delay of acute aortic dissection in 
China. Med. Soc 35, 138–144. https://doi.org/10.13723/j.yxysh.2022. 
09.026.
13. Fahrner, L.J., Chen, E., Topol, E., and Rajpurkar, P. (2025). The generative 
era of medical AI. Cell 188, 3648–3660. https://doi.org/10.1016/j.cell. 
2025.05.018.
14. Huo, D., Kou, B., Zhou, Z., and Lv, M. (2019). A machine learning model to 
classify aortic dissection patients in the early diagnosis phase. Sci. Rep. 9, 
2701. https://doi.org/10.1038/s41598-019-39066-9.
15. Liu, L., Zhang, C., Zhang, G., Gao, Y., Luo, J., Zhang, W., Li, Y., and Mu, Y. 
(2020). A study of aortic dissection screening method based on multiple 
machine learning models. J. Thorac. Dis. 12, 605–614. https://doi.org/ 
10.21037/jtd.2019.12.119.
16. Arita, T., Suzuki, S., Motogi, J., Umemoto, T., Hirota, N., Nakai, H., Matsu­
zawa, W., Takayanagi, T., Hyodo, A., Satoh, K., et al. (2024). Identifying pa­
tients with acute aortic dissection using an electrocardiogram with convo­
lutional neural network. Int. J. Cardiol. Heart Vasc. 51, 101389. https://doi. 
org/10.1016/j.ijcha.2024.101389.
17. Guo, T., Fang, Z., Yang, G., Zhou, Y., Ding, N., Peng, W., Gong, X., He, H., 
Pan, X., and Chai, X. (2021). Machine Learning Models for Predicting In-Hospital Mortality in Acute Aortic Dissection Patients. Front. Cardiovasc. 
Med. 8, 727773. https://doi.org/10.3389/fcvm.2021.727773.
18. Wu, Z., Li, Y., Xu, Z., Liu, H., Liu, K., Qiu, P., Chen, T., and Lu, X. (2023). 
Prediction of preoperative in-hospital mortality rate in patients with acute 
aortic dissection by machine learning: a two-centre, retrospective cohort 
study. BMJ Open 13, e066782. https://doi.org/10.1136/bmjopen-2022-066782.
19. Dai, A., Zhou, Z., Jiang, F., Guo, Y., Asante, D.O., Feng, Y., Huang, K., 
Chen, C., Shi, H., Si, Y., et al. (2023). Incorporating intraoperative blood 
pressure time-series variables to assist in prediction of acute kidney injury 
after type a acute aortic dissection repair: an interpretable machine 
learning model. Ann. Med. 55, 2266458. https://doi.org/10.1080/ 
07853890.2023.2266458.
20. Lin, Y., Hu, J., Xu, R., Wu, S., Ma, F., Liu, H., Xie, Y., and Li, X. (2022). Appli­
cation of Logistic Regression and Artificial Intelligence in the Risk Predic­
tion of Acute Aortic Dissection Rupture. J. Clin. Med. 12, 179. https://doi. 
org/10.3390/jcm12010179.
21. Xinsai, L., Zhengye, W., Xuan, H., Xueqian, C., Kai, P., Sisi, C., Xuyan, J., 
and Suhua, L. (2022). Prediction model of acute kidney injury after different 
iScience 29, 117503, October 16, 2026 
11 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 13 -->

types of acute aortic dissection based on machine learning. Front. Cardi­
ovasc. Med. 9, 984772. https://doi.org/10.3389/fcvm.2022.984772.
22. Wei, Z., Liu, S., Chen, Y., Liu, H., Liu, G., Hu, Y., and Song, B. (2025). Ma­
chine Learning Model-Based Prediction of In-Hospital Acute Kidney Injury 
Risk in Acute Aortic Dissection Patients. Rev. Cardiovasc. Med. 26, 25768. 
https://doi.org/10.31083/RCM25768.
23. Raj, A., Allababidi, A., Kayed, H., Gerken, A.L.H., Mu¨ ller, J., Schoenberg, 
S.O., Zo¨ llner, F.G., and Rink, J.S. (2024). Streamlining Acute Abdominal 
Aortic Dissection Management-An AI-based CT Imaging Workflow. 
J. Imaging Inform. Med. 37, 2729–2739. https://doi.org/10.1007/s10278-024-01164-0.
24. Liu, H., Li, H., Han, L., Zhang, Y., Wu, Y., Hong, L., Yang, J., Zhong, J., 
Wang, Y., Wu, D., et al. (2023). Inflammatory risk stratification individual­
izes anti-inflammatory pharmacotherapy for acute type A aortic dissec­
tion. Innovation. 4, 100448. https://doi.org/10.1016/j.xinn.2023.100448.
25. Huang, Z., Wang, R., Yu, H., Xu, Y., Cheng, C., Wang, G., Cao, H., Wei, X., 
and Zhang, H.-T. (2024). A Dual-Functional System for the Classification 
and Diameter Measurement of Aortic Dissections Using CTA Volumes 
via Deep Learning. Engineering 34, 83–91. https://doi.org/10.1016/j.eng. 
2023.11.014.
26. Chen, D., Zhang, X., Mei, Y., Liao, F., Xu, H., Li, Z., Xiao, Q., Guo, W., 
Zhang, H., Yan, T., et al. (2021). Multi-stage learning for segmentation of 
aortic dissections using a prior aortic anatomy simplification. Med. Image 
Anal. 69, 101931. https://doi.org/10.1016/j.media.2020.101931.
27. Hata, A., Yanagawa, M., Yamagata, K., Suzuki, Y., Kido, S., Kawata, A., 
Doi, S., Yoshida, Y., Miyata, T., Tsubamoto, M., et al. (2021). Deep learning 
algorithm for detection of aortic dissection on non-contrast-enhanced CT. 
Eur. 
Radiol. 
31, 
1151–1159. 
https://doi.org/10.1007/s00330-020-07213-w.
28. Zhang, J., Liu, J., Wei, S., Chen, D., Xiong, J., and Gao, F. (2023). Semi-su­
pervised aortic dissections segmentation: A time-dependent weighted 
feedback fusion framework. Comput. Med. Imaging Graph. 106, 
102219. https://doi.org/10.1016/j.compmedimag.2023.102219.
29. Cheng, J., Tian, S., Yu, L., Ma, X., and Xing, Y. (2020). A deep learning al­
gorithm using contrast-enhanced computed tomography (CT) images for 
segmentation and rapid automatic detection of aortic dissection. Biomed. 
Signal Process. Control 62, 102145. https://doi.org/10.1016/j.bspc.2020. 
102145.
30. Qi, H., Zhang, H., Xin, J., Liu, Q., Li, Y., and Xing, Y. (2022). The CTA diag­
nostic value of artificial intelligence-assisted diagnosis system for aortic 
dissection. Chin. Comput. Med. Imaging 28, 157–161. https://doi.org/ 
10.19627/j.cnki.cn31-1700/th.2022.02.016.
31. Xie, R., Pan, Y., Kan, X., and Ge, Y. (2024). Artificial intelligence in CT angi­
ography images segmentation of Stanford type A aortic dissection. 
J. Chin. Pract. Diagn. Ther. 38, 962–966. https://doi.org/10.13507/j.issn. 
1674-3474.2024.09.019.
32. Williams, C.Y.K., Zack, T., Miao, B.Y., Sushil, M., Wang, M., Kornblith, 
A.E., and Butte, A.J. (2024). Use of a Large Language Model to Assess 
Clinical Acuity of Adults in the Emergency Department. JAMA Netw. 
Open 7, e248895. https://doi.org/10.1001/jamanetworkopen.2024.8895.
33. Tordjman, M., Liu, Z., Yuce, M., Fauveau, V., Mei, Y., Hadjadj, J., Bolger, I., 
Almansour, H., Horst, C., Parihar, A.S., et al. (2025). Comparative bench­
marking of the DeepSeek large language model on medical tasks and clin­
ical reasoning. Nat. Med. 31, 2550–2555. https://doi.org/10.1038/s41591-025-03726-3.
34. Li, Y., Huang, Q., Jiang, J., Du, X., Xiang, W., Zhang, S., Pan, Z., Zhao, L., 
Cui, Y., Ke, L., et al. (2025). Large language model-based biological age 
prediction in large-scale populations. Nat. Med. 31, 2977–2990. https:// 
doi.org/10.1038/s41591-025-03856-8.
35. Feng, M.-L., and Gao, X. (2024). Can ChatGPT assist urologists in manag­
ing overactive bladders? Int. J. Surg. 110, 1296–1297. https://doi.org/10. 
1097/JS9.0000000000000887.
36. Lahat, A., Sharif, K., Zoabi, N., Shneor Patt, Y., Sharif, Y., Fisher, L., Shani, 
U., Arow, M., Levin, R., and Klang, E. (2024). Assessing Generative Pre­
trained Transformers (GPT) in Clinical Decision-Making: Comparative 
Analysis of GPT-3.5 and GPT-4. J. Med. Internet Res. 26, e54571. 
https://doi.org/10.2196/54571.
37. Goyal, A., Tariq, M.D., Ahsan, A., and Brateanu, A. (2025). Can ChatGPT 
4.0 Diagnose Acute Aortic Dissection? Integrating Artificial Intelligence 
into Medical Diagnostics. Am. J. Cardiol. 239, 90–92. https://doi.org/10. 
1016/j.amjcard.2025.01.010.
12 
iScience 29, 117503, October 16, 2026 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 14 -->

STAR★METHODS
KEY RESOURCES TABLE
EXPERIMENTAL MODEL AND STUDY PARTICIPANT DETAILS
This study was approved by the Institutional Review Board of Tongji Hospital, Tongji Medical College, Huazhong University of Sci­
ence and Technology (Approval No. TJ-IRB20220457), and complied with the Declaration of Helsinki. The requirement for informed 
consent from patients was waived. All patient data were de-identified prior to analysis.
This retrospective study used de-identified electronic medical record data from adult patients with clinically suspected AAD pre­
senting to the emergency departments of five hospitals in China. Sex was included as a baseline characteristic (Table 1), the devel­
opment cohort (n = 869) was 76.2% male and 23.8% female; while the external validation cohort (n = 200) was 73.0% male and 27.0% 
female. Compared with included patients, excluded patients (n = 1247) had significantly fewer males (66.9% vs 76.5%, p <0.001) and 
slightly lower AAD prevalence (60.9% vs 65.5%, p = 0.033) compared to included patients (n = 869). These findings indicate a se­
lection bias (full details in Table S2). This may affect the generalizability of our findings, particularly to populations with a different 
sex ratio or lower disease prevalence.
METHOD DETAILS
A case-enriched sampling strategy was used to ensure a sufficient number of AAD cases for model training. This retrospective study 
analyzed ED patients from 3 hospitals (January 2022 to October 2023). Inclusion: Adults (18–80 years) with clinically suspected AAD 
by emergency physicians who underwent CTA, and with symptom onset within 14 days prior to ED admission. Exclusion: pregnancy, 
trauma, or incomplete medical records (defined as >40% missing data for key variables). Clinically suspected AAD was defined as 
any adult patient for whom an emergency physician ordered a CTA to rule out AAD based on chest/back pain, blood pressure dif­
ferential, or other suggestive features.
Finally, 869 patients were included and then split into two datasets (80% for training and 20% for internal validation). From January 
2024 to May 2024, 101 patients meeting the aforementioned criteria were enrolled in Cohort 1 for external validation. Additionally, 99 
patients from a regional tertiary hospital in the same province (January 2020 to April 2025) were selected as Cohort 2 (details shown in 
Figure 1). We report our results in accordance with the Strengthening the Reporting of Observational Studies in Epidemiology 
(STROBE) reporting guideline and the published recommendations for ML models.
Data processing
Extraction from electronic medical records included the following features: age, gender, time of onset (day), sudden onset vs. 
gradual, pain status, pain intensity, pain characteristics, accompanying symptoms, SBP, DBP, and previous medical history. Rele­
vant laboratory features were also collected, including WBC count, RBC count, and D-dimer. The selection criteria for the above in­
dicators were based on existing research. All feature variables were detected in the initial 24 hours of patient admission.
Continuous variables with missing values (proportion<5% for all variables) were imputed using the median of the training set. Cat­
egorical variables with missing values were excluded from analysis. No imputation was performed for variables with >5% missing­
ness. For the purposes of this study, sudden-onset was defined as symptom onset reaching peak intensity within 1 hour.
REAGENT or RESOURCE
SOURCE
IDENTIFIER
Deposited data
De-identified clinical dataset
This paper
Available from the lead contact upon 
reasonable request (see data and code 
availability)
Software and algorithms
DeepSeek-R1 (version 20250120)
DeepSeek
https://www.deepseek.com
GPT-3.5-turbo (version 20230422)
OpenAI
https://platform.openai.com
GPT-4o (version 20240513)
OpenAI
https://platform.openai.com
Claude-3.5-Sonnet (version 20240620)
Anthropic
https://www.anthropic.com/
LangChain
LangChain 0.1.0
https://www.langchain.com/
Python
Python 3.9.6
https://www.python.org/
All study code
This paper
https://github.com/ycpei24/AAD-Agent
iScience 29, 117503, October 16, 2026 
13 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 15 -->

Machine learning model construction
All continuous features (age, SBP, DBP, RBC, WBC, and D-dimer) were standardized using Z score normalization based on the 
training set mean and standard deviation; the same scaling parameters were applied to validation sets. A fixed random seed (42) 
was set for all stochastic processes (data splitting, model training, and bootstrap resampling).
We trained four distinct ML models—multivariable logistic regression (LR), random forest (RF), extreme gradient boosting 
(XGBoost), and support vector machine (SVM). 5-fold cross-validation on the training set was conducted to assess their individual 
performance. Hyperparameter tuning was performed using GridSearchCV with a two-stage coarse-to-fine search, optimizing for 
mean cross-validated AUC. The final hyperparameter combinations are summarized in Table S1. An ensemble model was then built 
using a probability-based approach (maximum a posteriori probability from the four classifiers). The complete hyperparameter tuning 
history for all models is provided in Table S4.
AAD-agent construction
The AAD-Agent leverages the knowledge comprehension and logical reasoning capabilities of LLMs to perform hierarchical, struc­
tured data integration for AAD risk prediction. As illustrated in Figure 2, the architecture of AAD-Agent consists of three core 
components:
Brain (LLM core)
The agent executes three essential functions: (i) semantic comprehension of heterogeneous clinical inputs, (ii) risk stratification 
through hierarchical data analysis, and (iii) dynamic risk assessment workflow control integrated with an adaptive multi-round dia­
logue mechanism. This operation utilizes optimized prompt engineering techniques to maintain clinical relevance while efficiently 
processing complex medical data.
Perception & Action Toolkit (Input Layer)—systematically process clinical information in the three stages:
(a) Demographic & Symptomatic data—(age,sex, history, symptoms, and blood pressure)
(b) Hematological parameters(RBC, WBC)
(c) Critical biomarker(D-dimer).
Patient data are converted into narrative-style clinical case descriptions, each ending with the diagnostic question: ‘‘What is the 
most likely diagnosis for this patient? Choose one: AAD suspect or non-AAD.’’ The agent generates predictions after each layer’s 
input, terminating early if ‘‘AAD suspect’’ is predicted at any stage. Detailed prompt engineering is provided in Methods S1.
Memory & Output—stores historical case data for contextual reasoning and generates interpretable output, including 
CTA recommendations.
This component stores historical case data for contextual reasoning and generates interpretable outputs: explainable intermediate 
outputs at each decision node and CTA examination recommendations.
The structured information process aligns with the real-world progress of emergency examinations, incorporating multi-layered 
patient descriptions followed by diagnostic inquiries. By progressively incorporating data, the agent can dynamically recalibrate 
risk. The operational transparency of its framework can be ensured through explainable clinical outputs. The detailed prompt engi­
neering is presented in Methods S1.
Example of the structured prompt used for AAD-Agent (stage 1-demographics & symptoms)
System prompt
‘‘You are a clinical reasoning agent specialized in acute aortic dissection (AAD) screening. I will provide you with details of a 
patient, and your task is to use the latest artificial intelligence tools, such as machine learning programs, and also incorporate 
traditional methods, such as physical examinations. You will also need to consider the patient’s age, lifestyle and medical his­
tory in your evaluation process in order to ensure accuracy. You only need to answer this question: What is the most likely 
diagnosis for this patient? Output your decision as one of: [‘AAD suspect’,‘NON-AAD’]. Then, if ‘AAD suspect’ is chosen, 
recommend consideration of CTA; if ‘non-AAD’ is chosen, you may request additional information (stage 2 or 3). No need 
to answer redundant content.’’
User prompt example
‘‘A 70-year-old presented to the ED. The patient is a man. The patient reported a history of hypertension. The patient reported 
chest pain. The patient did not show intense perspiration. The patient did not show dyspnea. The above symptoms are not 
sudden. The patient’s systolic and diastolic blood pressure were 175/102 mmHg, respectively. ’’.
Expected output format
‘‘AAD suspect.’’
14 
iScience 29, 117503, October 16, 2026 
iScience
Article
ll
OPEN ACCESS

---

<!-- Page 16 -->

Comparison with primary care physician
An exploratory physician-comparison analysis was conducted between 18 primary care physicians and five LLM-based AAD-Agents 
on a randomly selected subset of 50 real-world clinical cases from the internal validation set. These 18 physicians were undergoing 
standardized training at community hospitals. They had a mean clinical experience of 4.2 years (range 2–8 years) and all worked in 
primary care settings.
The 50 cases were randomly sampled from the internal validation cohort at an 1:1 ratio of AAD-positive to AAD-negative cases. All 
cases were de-identified and presented in randomized order through an online survey platform. Each case was presented as a struc­
tured narrative including demographics, symptoms, vital signs, routine blood tests, and D-dimer results—identical to the input format 
used for the AAD-Agent. Physicians were asked to make a binary decision: ‘‘AAD suspect’’ or ‘‘non-AAD,’’ without time constraints or 
access to external references. All assessments were performed independently and blinded to the AAD-Agent outputs and to the true 
diagnoses. The same 50 cases were independently evaluated by the five AAD-Agents using the same input format. Diagnostic per­
formance was compared using false-negative rate (1-sensitivity) and false-positive rate (1-specificity).
QUANTIFICATION AND STATISTICAL ANALYSIS
Statistical analysis
All continuous variables were described as mean [±standard deviation] if normally distributed, or as median [interquartile range] 
otherwise. The t-test was used for variables that were normally distributed. Nonparametric tests, such as the Mann-Whitney U 
test or the Kruskal-Wallis test, were used for variables that did not follow a normal distribution. Calibration performance was evalu­
ated using calibration plots. Clinical net benefit was assessed through decision curve analysis (DCA), with the threshold probability 
range set at 0–30%.
To evaluate the distribution shift between external validation cohorts and training cohorts, the Kolmogorov-Smirnov (KS) test was 
employed to compare distribution differences between continuous variables, while the χ2 test was used to compare distribution dif­
ferences between categorical variables. A KS statistic > 0.2 or p <0.05 was considered to indicate significant distribution differences.
For model performance comparison, the DeLong test was employed to compare the AUC differences between the ML-ensemble 
models and individual AAD-Agent models on external validation sets. Bootstrap resampling (1000 repetitions) was used to calculate 
95% CIs for metrics such as F1-score, sensitivity, and specificity, and to assess the significance of inter-group differences via boot­
strap estimation (differences were considered significant if the 95% CIs did not contain zero). No adjustment for multiple compari­
sons was applied because the comparisons were pre-specified and exploratory; p-values are reported as nominal.
To assess potential biases introduced by data exclusion, the χ2 test or Mann-Whitney U test was employed to compare the differ­
ences between the inclusion and exclusion groups in key variables such as age, gender, and prevalence of AAD.
Implementation details
We obtained publicly available and commercial versions of DeepSeek-R1 (20250120) from DeepSeek, GPT-3.5-turbo (20230422) 
and GPT-4o (version 20240513) GPTs from OpenAI, and Claude-3.5-sonnet (version 20240620) from Anthropic. No fine-tuning of 
the LLM was performed on our dataset; the agent uses prompt-based reasoning with the LLM’s pre-existing medical knowledge. 
Specifically, for LLMs, we used their application programming interfaces (APIs) with the LangChain library. This combination enables 
us to automatically feed prompts into each LLM to evaluate the predictive performance of AAD-Agents for AAD. To ensure the model 
generates more factual and consistent responses to the same prompt, we set the ‘‘temperature’’ parameter to 0.
Model performance evaluation
All different prediction models were evaluated on the same test set. Several commonly used evaluation metrics, including AUC, 
sensitivity, specificity, PPV, NPV, accuracy, and F1-score, were used to evaluate the performance of these models.
Role of funding source
The funders had no role in study design, data collection, data analysis, data interpretation, writing of the report, or deciding to submit 
the paper for publication. The corresponding authors Li Yan and Yutao Ma, had full access to all the data in the study and had final 
responsibility for the decision to submit for publication.
iScience 29, 117503, October 16, 2026 
15 
iScience
Article
ll
OPEN ACCESS

---
