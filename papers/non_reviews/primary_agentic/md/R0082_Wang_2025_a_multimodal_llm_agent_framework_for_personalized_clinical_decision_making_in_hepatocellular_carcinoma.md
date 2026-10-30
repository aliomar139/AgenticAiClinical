---
title: "A multimodal LLM-agent framework for personalized clinical decision-making in hepatocellular carcinoma."
first_author: "Wang"
year: 2025
doi: "10.1016/j.patter.2025.101364"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0082_Wang_2025_a_multimodal_llm_agent_framework_for_personalized_clinical_decision_making_in_hepatocellular_carcinoma.pdf"
total_pages: 17
---

# A multimodal LLM-agent framework for personalized clinical decision-making in hepatocellular carcinoma.

**Authors/First Author:** Wang  
**Year:** 2025  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1016/j.patter.2025.101364  
**Source PDF:** [R0082_Wang_2025_a_multimodal_llm_agent_framework_for_personalized_clinical_decision_making_in_hepatocellular_carcinoma.pdf](../pdf/R0082_Wang_2025_a_multimodal_llm_agent_framework_for_personalized_clinical_decision_making_in_hepatocellular_carcinoma.pdf)

---

<!-- Page 1 -->

Article
A multimodal LLM-agent framework for personalized
clinical decision-making in hepatocellular
carcinoma
Graphical abstract
Highlights
• A radiomics-deep learning fusion model predicts key HCC
pathological markers from MRI
• Modified GhostNet boosts accuracy for microvascular
invasion and capsule detection
• Six LLM agents generate patient-specific treatment
recommendations using multimodal data
• Expert evaluation confirms high clinical relevance of AI-generated HCC strategies
Authors
Liyang Wang, Fa Tian,
Chengquan Li, ..., Jiabin Cai,
Shizhong Yang, Xiaobin Feng
Correspondence
cai.jiabin@zs-hospital.sh.cn (J.C.),
ysza02008@btch.edu.cn (S.Y.),
fengxiaobin200708@aliyun.com (X.F.)
In brief
The authors present an integrated
radiomics-deep learning-LLM agent
framework for hepatocellular carcinoma
(HCC) management. A multimodal fusion
model accurately predicts key
pathological features from MRI, while
LLM agents generate personalized
treatment strategies. Expert evaluation
confirms strong clinical alignment. This
work demonstrates the promise of AI-powered decision systems in precision
oncology.
Wang et al., 2025, Patterns 6, 101364
December 12, 2025 © 2025 The Authors. Published by Elsevier Inc.
https://doi.org/10.1016/j.patter.2025.101364
ll

---

<!-- Page 2 -->

Article
A multimodal LLM-agent framework 
for personalized clinical decision-making 
in hepatocellular carcinoma
Liyang Wang,1,2,3,9 Fa Tian,4,9 Chengquan Li,2,3,5 Jitao Wang,2,3,5 Jiahong Dong,2,3,5 Jiabin Cai,6,7,8,* Shizhong Yang,2,3,*
and Xiaobin Feng2,3,5,10,*
1School of Biomedical Engineering, Tsinghua University, Beijing, China
2Hepato-Pancreato-Biliary Center, Beijing Tsinghua Changgung Hospital, Key Laboratory of Digital Intelligence Hepatology (Ministry of 
Education), School of Clinical Medicine, Tsinghua Medicine, Tsinghua University, Beijing, China
3Research Unit of Precision Hepatobiliary Surgery Paradigm, Chinese Academy of Medical Sciences, Beijing, China
4College of Information Engineering, Sichuan Agricultural University, Sichuan Province, China
5School of Clinical Medicine, Tsinghua University, Beijing, China
6Department of Liver Surgery, Zhongshan Hospital (Xiamen Branch), Fudan University, Fujian Province, China
7Department of Liver Surgery and Transplantation, Liver Cancer Institute, Zhongshan Hospital, Fudan University, Shanghai, China
8Key Laboratory of Carcinogenesis and Cancer Invasion, Shanghai Key Laboratory of Organ Transplantation, Zhongshan Hospital, 
Shanghai, China
9These authors contributed equally 
10Lead contact
*Correspondence: cai.jiabin@zs-hospital.sh.cn (J.C.), ysza02008@btch.edu.cn (S.Y.), fengxiaobin200708@aliyun.com (X.F.) 
https://doi.org/10.1016/j.patter.2025.101364
SUMMARY
Hepatocellular carcinoma (HCC) treatment is challenging due to tumor heterogeneity and patient variability. 
Current guidelines often overlook individual factors, limiting treatment precision. We developed an integrated 
framework combining radiomics, deep learning, and large language model (LLM)-based decision agents to 
generate personalized HCC treatment recommendations. A modified GhostNet incorporating dilated convolu­
tions, channel and spatial attention mechanism (CBAM), and residual channel attention (RCA) modules was 
trained on MRI to predict pathological markers such as microvascular invasion (MVI), capsule presence, and 
tumor differentiation. A fusion model integrating radiomics and deep learning enhanced prediction accuracy. 
Six AI agents processed structured multimodal data and generated individualized treatment strategies, which 
were evaluated by hepatobiliary surgeons. The fusion model significantly improved prediction accuracy, with 
MVI and capsule presence reaching 0.8902 and 0.8765, respectively. DeepSeek-R1 achieved the highest 
clinical relevance score, followed by GPT-4 and Med-PaLM 2. This framework demonstrates the feasibility 
of AI-assisted, patient-specific HCC decision-making, offering a promising direction for precision oncology.
THE BIGGER PICTURE
Liver cancer, particularly hepatocellular carcinoma (HCC), remains a major global 
health burden due to its complex clinical decision-making processes and poor prognosis. As artificial intelli­
gence (AI) continues to transform biomedical research, the integration of large language models (LLMs) into 
clinical workflows opens new opportunities for personalized and explainable decision support. However, 
most AI tools remain isolated, non-interactive, and difficult for clinicians to adopt in real-world settings. This 
study introduces a multimodal agent framework that leverages LLMs, medical imaging, pathology, and clinical 
indicators to generate individualized treatment suggestions in HCC. By simulating clinician-AI dialogue and 
grounding responses in validated knowledge sources, this work demonstrates a practical pathway for hu­
man-AI collaboration in oncology. The approach also sets a precedent for deploying safe, interpretable, and 
modular agents in other complex diseases. This paper will interest a wide range of readers—from computer 
scientists and data engineers to physicians and healthcare policymakers—highlighting how cutting-edge AI 
technologies can be responsibly integrated into high-stakes clinical environments. 
Patterns 6, 101364, December 12, 2025 © 2025 The Authors. Published by Elsevier Inc. 
1 
This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/4.0/).
ll
OPEN ACCESS

---

<!-- Page 3 -->

INTRODUCTION
Hepatocellular carcinoma (HCC) ranks as the sixth most 
commonly diagnosed cancer and the third leading cause of can­
cer-related deaths globally, representing a major global health 
challenge.1–3 Despite significant advances in diagnostic and 
therapeutic modalities, HCC prognosis remains poor, primarily 
due to late-stage diagnosis, rapid disease progression, and 
high recurrence rates after curative treatments. The incidence 
of HCC continues to rise worldwide, driven by increasing preva­
lence of risk factors such as chronic viral hepatitis infection, 
alcohol consumption, and non-alcoholic fatty liver disease 
(NAFLD).4 This escalating burden underscores the urgent neces­
sity for more effective, individualized strategies to facilitate early 
detection, accurate staging, and optimized therapeutic deci­
sion-making in clinical practice.
Clinical decision-making in HCC is inherently complex and 
influenced by multiple dynamic and interrelated factors.5 Staging 
systems such as the Barcelona Clinic Liver Cancer (BCLC) and 
China Liver Cancer (CNLC) classifications provide a framework 
for treatment selection.6,7 However, real-world clinical practice 
often deviates from these guidelines due to the heterogeneity 
in tumor biology, liver function, and patient performance status. 
Even within the same clinical stage, patients may exhibit sub­
stantial differences in treatment response and prognosis due 
to underlying cirrhosis, comorbidities, and variations in hepatic 
reserve. Therefore, decision-making in HCC requires a nuanced 
approach that considers a broad spectrum of factors, including 
clinical parameters, imaging features, and pathological markers.
The diversity of available treatment options—including surgi­
cal resection, liver transplantation, transarterial chemoemboliza­
tion (TACE), ablation, targeted therapy, and immunotherapy— 
adds another layer of complexity.8 While BCLC stage B patients 
are generally recommended for TACE, selected patients with 
preserved liver function and favorable tumor burden may benefit 
more from surgical resection. Similarly, systemic therapy (e.g., 
lenvatinib or sorafenib) is the standard of care for BCLC stage 
C patients, but therapeutic response remains highly variable. 
The increasing adoption of combination therapies, such as 
TACE with immune checkpoint inhibitors or targeted agents, 
further complicates treatment selection due to the absence of 
standardized guidelines and consistent clinical evidence. This 
complexity is exacerbated in resource-limited settings, where 
access to advanced imaging, molecular profiling, and compre­
hensive pathology services is limited, and clinical expertise 
varies widely.9–11 Developing an adaptive decision-making 
framework that integrates clinical, radiological, and pathological 
information to generate personalized treatment recommenda­
tions remains a critical unmet need in HCC management.
In recent years, the rise of artificial intelligence (AI) has intro­
duced new possibilities for enhancing clinical decision-making 
in oncology.12–14 Machine learning (ML) has shown promise in 
various aspects of HCC management, including tumor detection, 
segmentation, and outcome prediction.15,16 Most existing ML-based studies in HCC have focused on imaging-based models, 
such as convolutional neural networks (CNNs) for automated tu­
mor detection and radiomics models for prognostic stratifica­
tion.17,18 Additionally, ML algorithms have been applied to predict 
treatment response and survival outcomes based on clinical and 
pathological data. However, these models are often limited in 
scope, relying on single-modality inputs (e.g., imaging or clinical 
data) and lacking the ability to synthesize complex, multimodal in­
formation in a dynamic clinical context. The emergence of large 
language models (LLMs) and intelligent agents offers a promising 
new approach for clinical decision-making in HCC.19–21 LLMs 
have demonstrated remarkable capabilities in natural language 
understanding and generation, enabling them to process complex 
medical data and generate human-like recommendations. Unlike 
traditional ML models, LLMs can integrate and interpret multi­
modal inputs—including clinical history, laboratory results, imag­
ing findings, and pathological markers—within the framework of 
established clinical guidelines and evolving research evidence. 
Despite this potential, there are currently no published studies 
applying LLMs or agent-based systems to clinical decision-mak­
ing in HCC. Developing an LLM-based agent that synthesizes 
multimodal patient data to generate evidence-based, individual­
ized treatment recommendations represents a novel and unex­
plored direction in HCC management.
In this study, we propose an AI-driven framework to enhance 
clinical decision-making in HCC by integrating preoperative imag­
ing, clinical parameters, and pathological insights. First, we devel­
oped a deep learning-based radiomics model to predict key 
pathological markers—capsule presence, cancer embolus, tumor 
differentiation, microvascular invasion (MVI), Hepa, GPC3, and 
CK19—directly from preoperative MRI scans. These markers are 
critical for guiding treatment decisions but are typically assessed 
through invasive biopsy or postoperative examination. Noninva­
sive prediction of these markers preoperatively enables more ac­
curate risk stratification and treatment planning without the need 
for biopsy. Next, the predicted pathological markers were com­
bined with clinical data (e.g., liver function, tumor markers) and im­
aging findings (e.g., tumor size, enhancement pattern) to generate 
structured patient profiles. These profiles were converted into nat­
ural language reports using an LLM-based framework. The gener­
ated reports were then processed by a series of specialized AI 
agents (e.g., GPT-4, DeepSeek, BioGPT, Med-PaLM 2) connected 
to external knowledge sources, including clinical guidelines (e.g., 
BCLC, CNLC) and recent literature. The agents generated individ­
ualized treatment recommendations based on the integrated 
patient data and clinical evidence. Finally, the clinical utility and 
consistency of the AI-generated recommendations were evalu­
ated by experienced hepatobiliary surgeons. This approach en­
ables noninvasive, evidence-based, and individualized treatment 
decision-making in HCC, addressing a critical gap in current clin­
ical practice. This study introduces several key innovations:
(1) Integrated 
radiomics-deep 
learning 
framework— 
combining radiomics features and deep learning predic­
tions to enhance the accuracy of pathological marker 
identification and risk stratification;
(2) LLM-based clinical decision-making—AI agents generate 
patient-specific treatment recommendations by process­
ing structured multimodal data and aligning with clinical 
guidelines; and
(3) Expert-validated clinical utility—recommendations were 
evaluated by experienced hepatobiliary surgeons, con­
firming alignment with real-world clinical decisions and 
improving treatment personalization.
ll
OPEN ACCESS
Article 
2 
Patterns 6, 101364, December 12, 2025

---

<!-- Page 4 -->

The remaining part of this study is organized as follows: 
‘‘Methods’’ outlines the methodology. ‘‘Results’’ presents the 
experimental results. ‘‘Discussion’’ discusses clinical implica­
tions and limitations. Section 5 concludes the study and outlines 
future directions. The workflow of this study is shown in Figure 1.
METHODS
Patient enrollment
This study retrospectively included patients with primary HCC 
from two independent cohorts (N = 435) to develop and vali­
date the AI-based clinical decision-making framework. A total 
of 330 patients who underwent surgical resection at Zhong­
shan Hospital, Fudan University, between January 2020 and 
December 2023 were used to develop the pathological pre­
diction model, as these patients had detailed postoperative 
pathological reports available. An independent cohort of 105 
patients with a broader range of treatment modalities 
(including surgical resection, TACE, ablation, and systemic 
therapy) was collected from Beijing Tsinghua Changgung 
Hospital during the same period to evaluate the performance 
and generalizability of the clinical decision framework across 
different clinical scenarios.
Inclusion criteria for the Fudan cohort were as follows: (1) histo­
pathological confirmation of primary HCC after surgical resection; 
(2) availability of high-quality preoperative enhanced MRI per­
formed within 1 month before surgery; and (3) comprehensive 
clinical and laboratory data, including liver function tests, tumor 
markers (e.g., AFP, CEA), and detailed postoperative pathological 
reports (including immunohistochemistry for tumor biology anal­
ysis). For the Tsinghua cohort, patients were included if they 
had (1) a confirmed diagnosis of primary HCC based on 
Figure 1. Schematic diagram of the overall workflow of this study 
This figure illustrates the complete research design, including data collection, model development, pathological marker prediction, AI-generated clinical decision 
recommendations, and feedback from surgeons.
ll
OPEN ACCESS
Article 
Patterns 6, 101364, December 12, 2025 
3

---

<!-- Page 5 -->

histopathology or imaging; (2) complete clinical and imaging data/ 
reports within 1 month before treatment; and (3) received at least 
one treatment modality (e.g., surgical resection, TACE, ablation, 
targeted therapy, or immunotherapy). Exclusion criteria for both 
cohorts included (1) incomplete clinical, imaging, or pathological 
data/reports; (2) previous liver resection or preoperative anti-tu­
mor therapy; (3) other malignancies or severe organ dysfunction; 
and (4) imaging evidence of extensive vascular invasion, diffuse 
bilobar lesions, or extrahepatic metastasis at diagnosis.
This study was conducted in accordance with the Declaration 
of Helsinki and was approved by the institutional ethics commit­
tees of both participating centers (approval numbers, ZS: 
B2024-184R; BTC: 23654-4-01). Written informed consent was 
waived due to the retrospective nature of the study. All patient 
data were anonymized, and the study followed the STROBE 
and TRIPOD-AI guidelines to ensure transparency and repro­
ducibility in model development and evaluation.
Multi-modal data acquisition
Imaging protocol
Preoperative enhanced MRI was performed using 1.5T MRI 
scanners (Siemens Magnetom, GE Discovery) following a stan­
dardized liver imaging protocol. The imaging sequences 
included axial T1-weighted imaging (T1WI), T2-weighted imag­
ing (T2WI), diffusion-weighted imaging (DWI), and dynamic 
contrast-enhanced (DCE) imaging acquired during the arterial, 
portal venous, and delayed phases. For DCE imaging, a gadolin­
ium-based contrast agent (Gadovist, Bayer) was administered at 
a dose of 0.1 mmol/kg through an antecubital vein at a rate of 
2–3 mL/s, followed by a 20 mL saline flush. Imaging parameters 
were standardized across centers: repetition time (TR), 4.0– 
5.5 ms; echo time (TE), 1.5–2.1 ms; slice thickness, 3–5 mm; field 
of view (FOV), 320–380 mm; and matrix size, 256 × 256. Imaging 
data were annotated using ITK-SNAP (version 3.8.0) by two 
experienced radiologists (each with over 10 years of experience 
in abdominal imaging) who independently delineated the tumor 
region across all dynamic contrast-enhanced phases (arterial, 
portal venous, and delayed) on MRI. Any discrepancies in tumor 
boundary or enhancement pattern were resolved through 
consensus to ensure consistency and accuracy.
Clinical parameters
Clinical baseline data were collected from the electronic medical 
records and structured into a standardized format suitable for AI 
processing. The parameters included demographic information 
(e.g., age, sex), liver function tests (e.g., total bilirubin, albumin), 
tumor markers (e.g., AFP, CEA, CA19-9), and hematological 
indices (e.g., hemoglobin, platelet count). Additional information 
such as viral hepatitis status (HBV, HCV), alcohol consumption 
history, comorbidities, and tumor staging (BCLC and CNLC) 
was also included. Since the data were intended for input into 
the decision-making agent, minor variations across centers 
were accepted to reflect real-world clinical complexity. The 
collected data were preprocessed and converted into structured 
text format, which was integrated with imaging and pathological 
data to generate comprehensive clinical summaries for down­
stream decision-making by the AI agents.
Pathological markers
Pathological data were obtained from postoperative histological 
and immunohistochemical (IHC) reports for surgical cases. The 
seven selected markers—capsule presence, cancer embolus, 
tumor differentiation, microvascular invasion (MVI), Hepa, 
GPC3, and CK19—were identified based on extensive clinical 
evidence, consensus guidelines, and multidisciplinary expert 
agreement regarding their importance in HCC management. 
These markers (1) directly influence treatment decisions, (2) 
reflect tumor biology with prognostic significance, and (3) are 
routinely included in pathological reports across tertiary centers, 
ensuring high availability and data consistency. Capsule pres­
ence is associated with better prognosis, while cancer embolus 
and MVI reflect aggressive tumor behavior and higher recur­
rence risk, influencing the need for adjuvant therapy. Tumor 
differentiation reflects biological aggressiveness, affecting treat­
ment strategy. Hepa and GPC3 confirm hepatocellular origin, 
while CK19 positivity indicates stem-cell-like features and poor 
prognosis. Among the seven markers, five (capsule presence, 
cancer embolus, Hepa, GPC3, and CK19) were treated as binary 
variables based on pathology reports, indicating either positive 
(1) or negative (0) status. In contrast, microvascular invasion 
(MVI) and tumor differentiation were modeled as categorical vari­
ables. MVI was classified into three ordinal categories: ‘‘absent,’’ 
‘‘mild,’’ and ‘‘severe.’’ Tumor differentiation was similarly catego­
rized as ‘‘well-differentiated,’’ ‘‘moderately differentiated,’’ and 
‘‘poorly differentiated.’’ These classifications reflect standard 
pathological reporting and were preserved in the modeling pro­
cess to maintain clinical interpretability. Details of label distribu­
tions on the dataset are presented in supplemental material S1.
Pathological marker prediction model
Radiomics group
Radiomics features were extracted from the segmented tumor re­
gions on preoperative MRI using PyRadiomics (version 3.0.1). A 
total of 993 features were initially extracted at each period, 
including first-order statistics, shape-based features, texture fea­
tures (gray-level co-occurrence matrix, gray-level run-length ma­
trix), and wavelet-transformed features. Feature selection was 
performed using a two-step process: least absolute shrinkage 
and selection operator (LASSO) regression to eliminate irrelevant 
features, followed by recursive feature elimination (RFE) to select 
the most predictive features. Four machine-learning models— 
gradient boosting decision tree (GBDT), light gradient boosting 
machine (LGBM), extreme gradient boosting (XGBoost), and 
random forest (RF)—were trained to predict pathological markers.
Deep learning group
A deep learning-based model was developed to predict patho­
logical markers using preoperative MRI data. The base model 
was constructed using GhostNet with several architectural mod­
ifications to enhance feature extraction and model performance. 
First, the standard depthwise separable convolution layers were 
replaced with dilated convolutions to improve the receptive field 
without increasing computational cost. Equation 1 represents 
the calculation of dilated convolution:
y(i; j) =
∑
K −1
k = 0
∑
L −1
l = 0
w(k; l) ⋅x(i + r ⋅k; j + r ⋅l)
(Equation 1) 
where y(i, j) is the output value at position (i, j); w(k, l) is the convo­
lution kernel weights; x(i, j) is the input value at position (i, j); r is the 
ll
OPEN ACCESS
Article 
4 
Patterns 6, 101364, December 12, 2025

---

<!-- Page 6 -->

dilation rate; and K, L is the size of the convolution kernel. The 
dilated convolution expands the receptive field by inserting r-1 ze­
ros between each kernel element, enabling the model to capture 
more contextual information without increasing computational 
complexity. Second, a channel and spatial attention mechanism 
(CBAM) was introduced to enhance the model’s ability to focus 
on key pathological features within the tumor region. The calcula­
tion of channel attention in CBAM is as shown in Equation 2:
F′ = Mc(x) ⋅x…:
(Equation 2) 
where, F′ is the output feature map after channel attention; Mc(x) 
is the channel attention map computed using both average pool­
ing and max pooling; and x is the input feature map. Channel 
attention learns the interdependencies among channels, 
enhancing the most informative channels. The calculation of 
spatial attention in CBAM is as shown in Equation 3:
F′′ = Ms(F′) ⋅F′…
(Equation 3) 
where Fʺ is the output feature map after spatial attention; Ms(F′) is 
the spatial attention map generated from the concatenation of 
average and max pooling along the channel axis; and F′ is the 
feature map after channel attention. Spatial attention refines 
the model’s focus on important spatial regions. Additionally, a 
residual channel attention module (RCA) was integrated to 
further refine feature representation by adaptively weighting 
important channels. Equation 4 is the core of its calculation:
Frca = x + Mc(W2(ReLU(W1(x))))…
(Equation 4) 
where Frca is the output feature map after RCA; x is the input 
feature map; Mc is the channel attention map; W1 and W2 are 
convolution layers; and ReLU is the activation function. RCA in­
troduces a skip connection that enhances feature representation 
by adaptively weighting channel responses and improving 
gradient flow.
Radiomics-deep learning joint prediction
To enhance the predictive performance, radiomics features and 
deep learning-based features were integrated to develop a joint 
prediction model (see Algorithm 1). Radiomics features were 
extracted from the segmented MRI tumor regions using the ra­
diomics pipeline described in ‘‘radiomics group’’, while deep 
learning features were extracted from the penultimate layer of 
the modified GhostNet model. The two sets of features were 
combined using a feature-level fusion strategy, where radiomics 
features were processed by a fully connected network and 
concatenated with the deep learning feature vectors. The fused 
feature representation was passed through a multi-layer percep­
tron (MLP) to generate the final classification output. To ensure 
robust model training, MRI image patches and radiomics data 
were paired during training using a multimodal data loader. 
The joint model was trained using the cross-entropy loss func­
tion and optimized with the Adam optimizer (learning rate = 
0.001). The modified GhostNet model was compared against 
several 
state-of-the-art 
architectures, 
including 
original 
GhostNet, DenseNet121, ResNet, and FBNet, to evaluate per­
formance improvements.
Clinical decision-making AI agents
We developed a clinical decision-making framework based on 
six state-of-the-art LLMs: GPT-4, DeepSeek, BioGPT, Med-PaLM 2, LLaMA 2, and ChatDoctor. Each model was fine-tuned 
and integrated with a comprehensive HCC clinical knowledge 
base to generate individualized treatment recommendations. 
The knowledge base included major HCC treatment guidelines 
such as the BCLC,6 CNLC,7 American Association for the Study 
of Liver Diseases (AASLD),22 and European Association for the 
Study of the Liver (EASL)23 guidelines, as well as recent peer-re­
viewed literature on combination therapy (e.g., TACE + immune 
checkpoint inhibitors), predictive biomarkers, and large-scale 
outcome studies. Additional sources included expert consensus 
reports and imaging guidelines such as LI-RADS for MRI and CT 
interpretation, and the WHO Classification of Digestive System 
Tumors for pathological evaluation.24,25 Knowledge extraction 
is performed using domain-adapted named entity recognition 
(NER) and relation extraction models. Specifically, we apply 
BioALBERT fine-tuned on hepatology-specific corpora (∼250 
guideline and literature documents) to identify key clinical en­
tities such as diseases, procedures, drugs, imaging findings, 
biomarkers, and prognostic factors. Extracted entities are 
normalized to standardized biomedical ontologies: diseases 
and procedures are linked to UMLS concept unique identifiers 
(CUIs) and CMeSH terms, drugs are mapped to RxNorm codes, 
genes and proteins are aligned to HGNC symbols and UniProt 
IDs, and imaging terms are resolved using RadLex. Residual or 
Algorithm 1. Radiomics-deep learning joint prediction model
Step 1. Initialization: Load preoperative MRI data and extract radiomics features from segmented tumor regions. Extract deep learning features 
from the penultimate layer of the modified GhostNet model. 
Step 2. Feature fusion: Process radiomics features using a fully connected layer: 
F_r = W_r *X_r + b_r 
Concatenate radiomics and deep learning feature vectors: 
F_fused = Concat(F_r, F_dl) 
Step 3. Classification: Pass fused features through a multi-layer perceptron (MLP) to generate classification output: y_pred = Softmax(W_m *F_ 
fused + b_m) 
Step 4. Training: Use cross-entropy loss function for model training: 
L = - Σ y_true * log(y_pred) 
Optimize using Adam optimizer (learning rate = 0.001) 
Step 5. Evaluation: Compare performance against GhostNet, DenseNet121, ResNet, and FBNet using accuracy, recall, precision, and F1 score.
ll
OPEN ACCESS
Article 
Patterns 6, 101364, December 12, 2025 
5

---

<!-- Page 7 -->

ambiguous terms are further disambiguated using OBO Foundry 
ontologies and manually verified for semantic accuracy. Relation 
extraction is carried out using BioREBEL, a BERT-CRF based 
sentence-level extractor. All validated 〈entity1-relation-entity2〉 
assertions are organized into a dual-layer knowledge architec­
ture. The symbolic layer is implemented in Neo4j (version 5.19), 
enabling path-based reasoning, subgraph querying, and 
explainable inference over OWL2-compliant schemas with 32 
node types and 87 relation types. In parallel, a dense vector in­
dex is constructed using PubMedBERT-embedded evidence 
sentences, stored in a FAISS-FlatIP backend to support fast 
similarity retrieval in the retrieval-augmented generation (RAG) 
pipeline. These two layers are tightly coupled via unified entity 
identifiers, allowing flexible switching between symbolic logic 
paths and semantic retrieval results. Further details regarding 
the methods can be found in supplemental methods. The AI 
models were configured to process multimodal inputs—clinical, 
radiological, and pathological data—and generate treatment 
recommendations in real time, following a multi-turn dialogue 
framework to adjust for evolving clinical context. The structured 
clinical data (e.g., liver function, tumor markers), predicted path­
ological markers (e.g., capsule presence, MVI), and radiological 
findings (e.g., tumor size, enhancement pattern) were standard­
ized and converted into natural-language reports using a tem­
plate-based generation approach. This ensured that the input 
format was consistent across different models and that the AI 
agents could interpret the data in a unified manner, facilitating 
accurate and context-aware clinical decision-making.
Evaluation
The performance of the pathological prediction model was eval­
uated using accuracy (ACC), recall, precision, F1 score, and area 
under the receiver operating characteristic curve (AUC). Accu­
racy reflects overall correctness, recall measures sensitivity, 
and precision assesses the proportion of true positives among 
positive predictions. The F1-score provides a balanced measure 
of precision and recall, while AUC evaluates the model’s discrim­
inative ability.
A blinded expert review was conducted involving four senior 
hepatobiliary surgeons, each with over 15 years of clinical expe­
rience. Each expert independently assessed 105 patient cases 
using a standardized evaluation rubric (Table 1), which covered 
four dimensions: clinical consistency, personalization, feasibility, 
and alignment with actual treatment decisions. The experts were 
blinded to the identity of the six AI agents (GPT-4, DeepSeek, 
Med-PaLM 2, BioGPT, ChatDoctor, LLaMA 2). For each patient, 
the six AI-generated recommendations were anonymized and 
randomly ordered using unique alphanumeric codes. The ex­
perts were instructed to score each recommendation based 
solely on content, without any knowledge of the model’s origin. 
To avoid bias from presentation order or fatigue, the order of rec­
ommendations was randomized independently for each patient, 
and evaluation sessions were spaced across multiple days. The 
evaluation process spanned approximately 8–10 h per expert, 
conducted over several sessions to maintain judgment quality. 
All 105 cases were scored individually by each expert without 
consultation or mutual influence.
RESULTS
Experimental setup
The dataset was randomly split into a training set (70%) and a 
validation set (30%) using a stratified sampling approach to 
maintain a balanced distribution of key pathological markers. 
Table 1. Evaluation criteria for LLM-generated clinical decision-making in HCC
Category
Description
Scoring criteria
Score range
Clinical consistency
degree of alignment with established HCC 
guidelines (e.g., BCLC, CNLC, AASLD, EASL); 
considers whether the recommended 
treatment matches guideline-recommended 
options based on tumor stage, liver function, 
and patient status
5: fully consistent with guidelines; 4: largely 
consistent; 3: moderately consistent; 2: 
minimally consistent; 1: not consistent
1–5
Personalization and 
adaptation
degree to which the recommendation is tailored 
to the patient’s specific clinical, radiological, 
and pathological characteristics
5: highly personalized; 4: well adapted; 3: 
partially adapted; 2: weakly personalized; 1: not 
personalized
1–5
Feasibility and 
practicality
clinical feasibility and implementability of the 
recommended treatment plan within a real-world clinical setting
5: clinically feasible and fully actionable; 4: 
feasible with minor adjustments; 3: moderate 
feasible; 2: poorly feasible; 1: not feasible
1–5
Outcome alignment
degree of alignment between the AI-recommended treatment and the actual 
treatment decision documented in the patient’s 
clinical record
5: fully aligned with actual treatment decision; 
4: mostly aligned; 3: moderately aligned; 2: 
poorly aligned; 1: not aligned
1–5
Total score
sum of all categories; maximum score = 20 
points; higher scores reflect greater clinical 
accuracy and practical value
–
4–20
Interpretation 
≥16 points → High-quality recommendation, consistent with expert-level decision-making. 
12–15 points → Moderate quality recommendation, with some limitations in alignment or feasibility. 
≤11 points → Low-quality recommendation, requiring significant adjustment or reevaluation.
ll
OPEN ACCESS
Article 
6 
Patterns 6, 101364, December 12, 2025

---

<!-- Page 8 -->

Hyperparameter tuning was performed using a grid search 
approach, with the optimal combination selected based on the 
highest AUC values. The pathological prediction model and ra­
diomics-deep learning fusion model were trained on a worksta­
tion equipped with an NVIDIA RTX 4090 GPU (24 GB), an Intel 
Core i9-13900K CPU, and 128 GB of RAM. The development 
environment included Python 3.8, PyTorch 1.12.1, CUDA 11.3, 
and cuDNN 8.2. Additional libraries included NumPy 1.21.2, 
SciPy 1.7.3, Scikit-learn 1.0.2, and timm 0.6.7 for deep learning 
model construction and training.
The clinical decision-making AI agents were developed using 
OpenAI GPT-4 API, DeepSeek API, and open-source implementa­
tions of BioGPT, Med-PaLM 2, LLaMA 2, and ChatDoctor. The dia­
logue framework was built using Langchain 0.0.266 for multi-turn 
interaction and context preservation. External knowledge sources, 
including clinical guidelines and literature, were integrated using 
Elasticsearch 8.2 for real-time retrieval and indexing.
Pathological marker prediction model results
Radiomics group results
A total of 57 radiomics features were selected using the LASSO 
method for predicting key pathological markers. Specifically, 15 
features were selected for tumor grade, 3 features for microvas­
cular invasion (MVI), 2 features for Hepa, 4 features for GPC3, 6 
features for CK19, 11 features for capsule presence, and 16 
features for cancer embolus. The performance of the radiomics 
models based on four machine-learning classifiers—GBDT, 
RF, XGBoost, and LGBM—on the validation set is shown in 
Figure 2. The radiomics group ROC curves are included in 
supplemental material S3.
Capsule presence prediction achieved the highest accuracy 
with the GBDT model (0.7125), but LGBM demonstrated better 
AUC (0.5755). For cancer embolus, the best-performing model 
achieved an F1 score of 0.6698, indicating a favorable balance 
between precision and recall in identifying vascular tumor 
Figure 2. Performance comparison of models in the radiomics group for pathological marker prediction 
This figure shows the performance of different models in pathological marker prediction, with (A)–(E) representing comparisons in terms of accuracy, recall, 
precision, F1 score, and area under the curve (AUC), respectively.
ll
OPEN ACCESS
Article 
Patterns 6, 101364, December 12, 2025 
7

---

<!-- Page 9 -->

spread. The prediction of MVI remained challenging, with the 
highest accuracy of 0.5 achieved by LGBM, but with relatively 
low AUC values across models. For tumor grade, the GBDT 
model achieved the highest AUC (0.757), while RF showed the 
highest accuracy (0.6125). The prediction of CK19 was most ac­
curate using XGBoost and LGBM (0.8625), but AUC remained 
low across all models. For GPC3, GBDT and RF models per­
formed similarly, achieving the highest accuracy of 0.8. In pre­
dicting Hepa, XGBoost showed the highest accuracy (0.8125) 
and F1-score (0.6444), while LGBM demonstrated stable overall 
performance.
Deep learning group results
The modified GhostNet model demonstrated enhanced predic­
tive capability across most pathological markers due to the inte­
gration of dilated convolutions, channel and spatial attention 
(CBAM), and a residual channel attention (RCA) module. It 
achieved the highest accuracy (0.675) and F1 score (0.7105) 
for cancer embolus and showed strong performance in predict­
ing GPC3 (accuracy = 0.8272, F1 score = 0.7906) and tumor 
grade (accuracy = 0.6173, F1 score = 0.4374). GhostNet also 
performed consistently in predicting Hepa and CK19 and 
showed improved sensitivity for MVI (F1 score = 0.3295). 
Detailed model performance is summarized in Table 2, with 
ROC curves shown in Figure 3.
Radiomics-deep learning joint prediction results
The radiomics-deep learning fusion model based on the modi­
fied GhostNet (GhostNet_RCA_CBAM_Dil) outperformed the 
original GhostNet and other models (DenseNet121, ResNet50, 
FBNet) across most pathological markers. For cancer embolus, 
GhostNet_RCA_CBAM_Dil achieved the highest accuracy 
(0.8625) and F1 score (0.8588), surpassing the original 
GhostNet (accuracy = 0.85) and DenseNet121 (accuracy = 
0.7375). 
In 
capsule 
presence 
and 
GPC3 
prediction, 
GhostNet_RCA_CBAM_Dil showed superior performance with 
F1 scores of 0.8742 and 0.8889, outperforming the original 
GhostNet and DenseNet121. For MVI and tumor grade, 
GhostNet_RCA_CBAM_Dil also demonstrated the highest pre­
dictive capability, achieving an accuracy of 0.8902 and 0.8765, 
respectively, with F1 scores significantly higher than the original 
GhostNet and other models. Notably, the joint radiomics and 
deep learning model consistently outperformed both standalone 
radiomics-based and deep learning-based models, highlighting 
the synergistic effect of combining multimodal inputs in 
improving predictive accuracy and clinical relevance. The 
detailed results are summarized in Figure 4, with AUC values 
presented in Table 3. The ROC curves are shown in 
supplemental material S4.
Interpretability analysis via Grad-CAM visualization
We applied gradient-weighted class activation mapping (Grad-CAM) in the improved GhostNet architecture to improve model 
transparency and enhance clinical interpretability. To better 
illustrate the interpretability of model predictions, we selected 
one representative MRI slice for each pathological marker to 
visualize its corresponding Grad-CAM heatmap. As shown in 
Figure 5, the resulting heatmaps visualize the most discrimina­
tive regions within MRI slices that contributed to the model’s pre­
dictions across all seven pathological markers. These activation 
maps reveal that the model consistently focuses on anatomically 
relevant regions within or surrounding the tumor, rather than 
background or unrelated tissues. For example, many predictions 
demonstrated high activation near tumor boundaries and 
enhancement zones—areas commonly associated with key his­
topathological features such as vascular invasion, capsule for­
mation, or differentiation patterns. This correspondence be­
tween model attention and known clinical markers lends 
biological plausibility to the predictions.
Clinical decision-making agent performance
Comparative evaluation on real-world HCC cases
We tested six AI-based clinical decision-making agents on 105 
HCC patients from the Tsinghua cohort. The input included 
structured multimodal data—clinical indicators, imaging find­
ings, and predicted pathological markers—converted into a 
standardized text format for agent processing. Figures 6A–6F 
shows the responses from the six agents for a representative 
case. Most agents, including DeepSeek, GPT-4, Med-PaLM 2, 
and ChatDoctor, recommended TACE as the first-line treatment, 
consistent with BCLC and CNLC guidelines for B-stage HCC. 
However, the follow-up strategies differed: DeepSeek and 
GPT-4 proposed adding targeted therapy and immunotherapy 
if TACE response was poor, while BioGPT emphasized GPC3 
positivity, suggesting targeted drugs (lenvatinib or sorafenib) 
and PD-1 inhibitors. ChatDoctor provided detailed surgical 
advice, recommending anatomical liver resection following suc­
cessful TACE. The structured input enabled the agents to inte­
grate multimodal data and generate personalized recommenda­
tions beyond standard guidelines. The variation in treatment 
sequencing and combination strategies reflects differences in 
model architecture and knowledge base, highlighting the poten­
tial of AI agents to support individualized HCC management.
Evidence-grounded reasoning and interface 
transparency
To improve the interpretability and trustworthiness of the LLM-Agent’s recommendations, we integrated a retrieval-augmented 
chain-of-thought (RAG-CoT) prompting strategy. The agent first 
retrieves relevant clinical knowledge from a curated HCC guide­
line and literature database, then reasons through the retrieved 
content in a stepwise manner to justify its treatment suggestion. 
Prompts include an {{evidence_path}} placeholder, which trig­
gers the agent to extract top-matching evidence snippets— 
each tagged with its source, retrieval score, and citation meta­
data. These are referenced within the agent’s response to 
support specific decisions (e.g., ‘‘Given MVI positivity, CNLC 
2022 recommends adjuvant TACE post-resection’’). As shown 
Table 2. Improved GhostNet performance on pathological 
markers
Pathological marker
Accuracy
Recall
F1 score
Precision
Cancer embolus
0.6750
0.5440
0.7105
0.4922
Capsule presence
0.5556
0.5570
0.5500
0.5603
CK19
0.8642
0.5000
0.4636
0.4321
GPC3
0.8272
0.5861
0.7906
0.6007
Hepa
0.8000
0.5000
0.4444
0.4000
MVI
0.5366
0.3853
0.3295
0.3166
Tumor grade
0.6173
0.4349
0.4374
0.5009
ll
OPEN ACCESS
Article 
8 
Patterns 6, 101364, December 12, 2025

---

<!-- Page 10 -->

Figure 3. Receiver operating characteristic (ROC) curves and AUC values of the deep learning feature group 
This figure displays the ROC curves and AUC values of deep learning models for different pathological marker prediction tasks, with (A)–(G) representing per­
formance in predicting cancer embolus, capsule presence, CK19, GPC3, Hepa, MVI, and tumor grade, respectively.
ll
OPEN ACCESS
Article 
Patterns 6, 101364, December 12, 2025 
9

---

<!-- Page 11 -->

Figure 4. Performance comparison of models in the radiomics-deep learning joint prediction group for pathological marker prediction 
This figure demonstrates the performance of joint prediction models in pathological marker prediction, with (A)–(D) representing comparisons in terms of ac­
curacy, recall, precision, and F1 score, respectively.
ll
OPEN ACCESS
Article 
10 
Patterns 6, 101364, December 12, 2025

---

<!-- Page 12 -->

in supplemental material S5, the front-end interface presents the 
retrieved knowledge in a dedicated panel, with clickable links to 
original guidelines. The reasoning trace is displayed below the 
clinical summary, offering clinicians a transparent explanation 
of the recommendation. All citations are version-controlled and 
locked to prevent hallucinated or overwritten references. This 
framework enhances transparency, reduces hallucination risk, 
and supports clinician review by directly linking model outputs 
to verifiable, source-based reasoning.
Prompt robustness and ablation analysis
We conducted a controlled prompt robustness experiment to 
evaluate the stability of the LLM-Agent under prompt variation. 
This was motivated by the well-documented sensitivity of 
LLMs to prompt phrasing and aimed to test whether the system 
could maintain consistent outputs across semantically equiva­
lent instructions. We constructed 40 prompt variants based on 
4 base templates and 10 paraphrasing strategies, including 
expert rewrites and back-translation. The experiment included 
three ablation settings: without chain-of-thought (CoT) prompt­
ing, without explicit evidence citation, and without RAG. In total, 
105 patient cases were tested across all prompt-configuration 
combinations, yielding 16,800 LLM responses. The experimental 
setup is summarized in supplemental material S6.
We assessed robustness using four metrics: (1) self-consis­
tency rate (SCR), the proportion of prompt variants yielding the 
same recommendation; (2) Fleiss’ κ, measuring inter-prompt 
agreement; (3) ΔAUC and CV (%), capturing performance drift; 
and (4) Jaccard@3, evaluating the overlap of retrieved evidence 
Table 3. Comparison of the AUC results of various models combining deep learning and radiomics features
Pathological marker
DenseNet121
FbNet
GhostNet
Improved GhostNet
ResNet50
Cancer embolus
0.8626
0.7390
0.8139
0.8063
0.6632
Capsule presence
0.6632
0.7644
0.6690
0.9762
0.5646
CK19
0.8182
0.7870
0.8364
0.9714
0.6869
GPC3
0.8606
0.9558
0.6875
0.9788
0.7096
Hepa
0.8182
0.5673
0.7644
0.7500
0.6222
MVI (avg)
0.8593
0.5499
0.7487
0.8867
0.8749
Tumor grade (avg)
0.5655
0.5925
0.5392
0.9678
0.5869
Figure 5. Grad-CAM visualizations highlighting model attention for each pathological marker 
Representative examples of Grad-CAM heatmaps generated by the improved GhostNet model for the seven pathological markers: cancer embolus (A), capsule 
presence (B), CK19 (C), GPC3 (D), Hepa (E), microvascular invasion (MVI) (F), and tumor differentiation (G). For each marker, the original MRI slice (only lesion area) 
is shown on the left, and the corresponding Grad-CAM heatmap is shown on the right.
ll
OPEN ACCESS
Article 
Patterns 6, 101364, December 12, 2025 
11

---

<!-- Page 13 -->

across prompts. As shown in supplemental material S7, the 
LLM-agent achieved an SCR of 91.4%, a Fleiss κ of 0.82, and 
an AUC variation within ±0.012. The retrieved knowledge re­
mained stable across prompts, with a Jaccard@3 score of 
0.71 ± 0.05. These results demonstrate that the model produces 
consistent recommendations and reasoning pathways, even un­
der diverse prompt formulations.
Surgeon evaluation and statistical analysis
Four experienced hepatobiliary surgeons evaluated the AI-generated recommendations for 105 HCC patients from the 
Chang Gung cohort, comparing them against retrospective 
treatment records and clinical guidelines. The evaluation criteria 
included clinical consistency, personalization, feasibility, and 
alignment with actual outcomes. The statistical results are 
Figure 6. Comparison of clinical decision-making responses from HCC AI agents 
This figure demonstrates the response differences of six AI agents—(A) GPT-4, (B) DeepSeek, (C) BioGPT, (D) Med-PaLM 2, (E) LLaMA 2, and (F) ChatDoctor—for 
a randomly selected HCC patient, including differences in understanding clinical information, predicting pathological markers, and providing personalized 
treatment recommendations.
ll
OPEN ACCESS
Article 
12 
Patterns 6, 101364, December 12, 2025

---

<!-- Page 14 -->

shown in Figure 7. Among the six agents, DeepSeek-R1 demon­
strated the highest overall score, with an average rating of 17.79– 
18.58 out of 20, consistently excelling in personalization, clinical 
feasibility, and accuracy. GPT-4 and Med-PaLM 2 performed 
well, with average scores ranging from 13.96 to 16.22, showing 
strong consistency with clinical guidelines and decision-making 
relevance. BioGPT and ChatDoctor scored moderately, with 
average scores around 12.00 to 14.84, reflecting their ability to 
provide reasonable but less tailored recommendations. LLaMA 
2 consistently received the lowest scores, with averages be­
tween 7.78 and 12.00, highlighting limitations in clinical rele­
vance and consistency despite moderate alignment with 
guidelines.
DISCUSSION
This study developed and validated a radiomics-deep learning 
fusion model and an AI-based clinical decision-making frame­
work for HCC management. We retrospectively collected multi­
modal data, including clinical indicators, imaging representation, 
and pathological markers, from HCC patients in the Tsinghua 
cohort and Fudan cohort. A modified GhostNet model incorpo­
rating dilated convolutions, CBAM, and RCA achieved superior 
predictive accuracy for key pathological markers compared to 
standalone radiomics and deep learning models. Six LLM-based 
decision-making agents were evaluated using structured text in­
puts generated from multimodal data. Among them, DeepSeek-R1 demonstrated the highest clinical relevance and accuracy, 
approaching real-world clinical decision-making standards. 
These findings highlight the potential of AI-based frameworks 
to provide personalized and evidence-based treatment recom­
mendations for HCC.
The pathological marker prediction model based on the 
modified GhostNet demonstrated superior performance due 
to its enhanced network architecture and improved feature 
representation. 
The 
integration 
of 
dilated 
convolutions 
allowed the model to capture multi-scale spatial features, while 
the CBAM and RCA modules enhanced attention to critical 
radiological and pathological patterns, improving sensitivity 
and specificity.26,27 The radiomics-deep learning fusion further 
boosted performance by combining high-dimensional radiomics 
features with deep learning-extracted abstract features, allowing 
the model to learn both global and local tumor characteristics. 
The ability to accurately predict key pathological markers such 
as capsule presence, MVI, and tumor grade before surgery 
provides significant clinical value. Preoperative knowledge of 
Figure 7. Evaluation results of different clinical decision-making AI agents by four senior surgeons 
This figure summarizes the evaluation of six AI agents by four senior surgeons in terms of personalization, clinical feasibility, consistency, and accuracy, with (A)– 
(D) representing the independent scoring results from each surgeon.
ll
OPEN ACCESS
Article 
Patterns 6, 101364, December 12, 2025 
13

---

<!-- Page 15 -->

these markers informs more precise treatment strategies; for 
example, predicting MVI positivity may shift the therapeutic 
approach from surgical resection to TACE combined with tar­
geted therapy to reduce recurrence risk. Similarly, identifying 
capsule integrity and tumor differentiation preoperatively helps 
determine the extent of resection and the need for adjuvant ther­
apies. Thus, the improved predictive accuracy translates directly 
into more informed and tailored clinical decision-making.
The AI-based decision-making agents demonstrated the abil­
ity to generate clinically relevant and personalized treatment rec­
ommendations by processing structured multimodal data. The 
high performance of DeepSeek-R1 reflects its advanced natural 
language processing capabilities and the integration of HCC-specific guidelines and literature into its decision-making frame­
work. Its ability to adapt recommendations based on tumor 
stage, pathological markers, and patient status contributed to 
higher scores for personalization and feasibility. GPT-4 and 
Med-PaLM 2 also performed well, indicating that LLMs trained 
on extensive medical data can align closely with clinical guide­
lines. The surgeon evaluation highlighted the consistency and 
practicality of AI-generated recommendations, with DeepSeek-R1 outperforming other models in aligning with actual clinical 
decisions and treatment outcomes. This suggests that AI agents, 
particularly those combining radiomics and deep learning in­
sights with clinical guidelines, have the potential to support com­
plex HCC management decisions.
The integrated radiomics-deep learning and AI-based deci­
sion-making framework proposed in this study holds significant 
clinical value in HCC management. Traditional HCC treatment 
decisions rely heavily on imaging findings and clinical staging 
systems (e.g., BCLC, CNLC), which often fail to account for indi­
vidual tumor biology and patient-specific factors.28 The incorpo­
ration of deep learning-based pathological marker prediction 
into the clinical decision-making process represents a paradigm 
shift toward more personalized medicine. By accurately predict­
ing key pathological markers such as MVI, capsule integrity, and 
tumor differentiation preoperatively, the proposed framework 
enables more precise risk stratification and treatment planning. 
For example, predicting MVI positivity before surgery may shift 
the treatment strategy from resection to TACE combined with 
targeted therapy to reduce recurrence risk, while recognizing 
capsule integrity could support a more conservative surgical 
approach. The ability of AI agents to process multimodal 
data—including clinical, radiological, and pathological informa­
tion—and generate real-time, patient-specific recommenda­
tions enhances the clinical relevance and adaptability of the 
framework. The structured text-based input allows for seamless 
integration into existing clinical workflows, reducing the cogni­
tive load on physicians and enabling more consistent treatment 
decisions. The superior performance of DeepSeek-R1 in gener­
ating adaptive and personalized recommendations highlights 
the potential for AI to move beyond static clinical guidelines 
and toward real-time, dynamic decision-making.
Although DeepSeek-R1 demonstrated the highest perfor­
mance among the six LLMs tested, this observation should not 
be interpreted merely as a model leaderboard result. All models 
were evaluated using identical structured inputs and aligned to 
the same clinical guidelines; thus, performance differences are 
likely attributable to intrinsic architectural factors such as 
context retention, instruction-following fidelity, and domain 
adaptation quality. In this context, DeepSeek-R1’s superior 
alignment with expert consensus highlights its enhanced ability 
to reason through multi-factorial treatment scenarios and navi­
gate subtle variations across overlapping guidelines like BCLC 
and CNLC. More importantly, the primary contribution of this 
study is the construction of a domain-specific, expert-scored 
evaluation framework for AI-assisted treatment recommenda­
tion in HCC. This framework enables structured benchmarking 
of model behavior in a clinically meaningful way and can serve 
as a foundation for future fine-tuning, model validation, or regu­
latory assessment. Its modular design allows application to other 
clinical domains, facilitating generalizable LLM-based clinical 
decision support system development.
Despite its promising results, this study has several limitations. 
First, the sample size, particularly for the training and validation 
of the pathological marker prediction model, was relatively small, 
which may limit the generalizability of the findings to broader pa­
tient populations. Larger, multicenter datasets with diverse pa­
tient demographics and tumor subtypes are needed to validate 
the robustness and scalability of the proposed framework. Sec­
ond, the radiomics features were extracted from enhanced MRI 
alone, which may not fully capture the tumor microenvironment 
or the heterogeneity of HCC lesions. Incorporating additional im­
aging modalities, such as CT or PET, could improve the compre­
hensiveness of the radiomics analysis. Third, the AI-based 
decision-making agents were trained on existing guidelines 
and retrospective data, which may limit their ability to adapt to 
emerging treatment options or evolving clinical evidence. Real-time integration of newly published guidelines and clinical trial 
results could further enhance the adaptability and relevance of 
the agents’ recommendations. Although the surgeon evaluation 
demonstrated high consistency between AI-generated and 
expert-level recommendations, the study was limited to a sin­
gle-center cohort. Future studies involving external validation 
and prospective clinical trials are necessary to confirm the clin­
ical utility and real-world performance of the framework. Another 
limitation lies in the restricted set of seven pathological markers 
used for AI prediction and downstream decision-making. While 
these markers were selected based on their clinical significance 
and consistent availability across both participating centers, we 
acknowledge that expanding the marker panel could further 
enhance the granularity and precision of AI-assisted recommen­
dations. Biomarkers such as Ki-67, PD-L1, or EpCAM hold 
potential value in stratifying immune response or guiding novel 
therapies but were not included due to non-standardized IHC 
protocols and high rates of missingness in the multicenter data­
set. To ensure label accuracy, our current model was trained 
exclusively on postoperative, pathologically confirmed HCC 
cases. However, this may limit its generalizability in broader 
diagnostic settings. In future work, we aim to incorporate non-HCC liver lesions and radiologically confirmed but non-biopsied 
cases to enhance specificity and real-world applicability.
Conclusion
This study developed an integrated radiomics-deep learning 
framework combined with LLM-based decision-making agents 
for personalized HCC management. The modified GhostNet 
model demonstrated superior predictive accuracy for key 
ll
OPEN ACCESS
Article 
14 
Patterns 6, 101364, December 12, 2025

---

<!-- Page 16 -->

pathological markers, enhancing preoperative risk stratification 
and treatment planning. The radiomics-deep learning fusion 
model consistently outperformed standalone approaches, 
underscoring the value of combining multimodal data. Among 
the six LLM-based agents, DeepSeek-R1 achieved the highest 
clinical relevance and consistency with expert decisions, high­
lighting the potential for AI to support complex, individualized 
treatment strategies in HCC. These findings demonstrate that 
integrating radiomics, deep learning, and AI-based decision-making could improve clinical decision-making, enhance treat­
ment precision, and ultimately improve patient outcomes in 
HCC management.
RESOURCE AVAILABILITY
Lead contact
Xiaobin Feng is the lead contact of this study and can be reached via email 
(fengxiaobin200708@aliyun.com).
Materials availability
This study did not generate new materials.
Data and code availability
The data supporting this study’s findings are not publicly available due to pri­
vacy and confidentiality restrictions. However, the datasets can be obtained 
from the corresponding author upon reasonable request, subject to approval 
and compliance with relevant data-protection regulations. Our source code 
is publicly available on GitHub (https://github.com/wangliyang123/HCC-decision-making-Agent) and has been archived on Zenodo with the following 
DOI: https://doi.org/10.5281/zenodo.15877157.29
ACKNOWLEDGMENTS
This work was supported by the National Natural Science Foundation of China 
(12326618, 82090052, 82272703, 82473201), Tsinghua University Initiative 
Scientific Research Program of Precision Medicine (2022ZLA007), CAMS 
Innovation Fund for Medical Sciences (2019-I2M-5-056), and the Elite Youth 
Project of Natural Science Foundation of Fujian Province (2023J06056).
AUTHOR CONTRIBUTIONS
L.W. and F.T. conceived of the presented idea. L.W. designed the computa­
tional framework and analyzed the data. C.L., S.Y., J.W., J.D., and X.F. con­
ducted the clinical evaluation. L.W. and C.L. supervised the findings of this 
work. F.T. and J.C. provided valuable intellectual input during the software 
refinement process. L.W., J.D., and J.C. took the lead in writing the manuscript 
and supplemental information. J.D., S.Y., and X.F. provided funding support 
for this research. All authors discussed the results and contributed to the final 
manuscript.
DECLARATION OF INTERESTS
The authors declare no competing interests.
DECLARATION FOR GENERATIVE AI AND AI-ASSISTED 
TECHNOLOGIES IN THE WRITING PROCESS
The authors used ChatGPT in order to check grammar mistakes. After using 
this tool, the authors reviewed and edited the content as needed and take 
full responsibility for the content of the published article.
SUPPLEMENTAL INFORMATION
Supplemental information can be found online at https://doi.org/10.1016/j. 
patter.2025.101364.
Received: March 31, 2025 
Revised: April 30, 2025 
Accepted: August 7, 2025 
Published: September 8, 2025
REFERENCES
1. Forner, A., Reig, M., and Bruix, J. (2018). Hepatocellular carcinoma. 
Lancet 391, 1301–1314. https://doi.org/10.1016/S0140-6736(18)30010-2.
2. Alawyia, B., and Constantinou, C. (2023). Hepatocellular carcinoma: A 
narrative review on current knowledge and future prospects. Curr. Treat. 
Options Oncol. 24, 711–724. https://doi.org/10.1007/s11864-023-01098-9.
3. Ganesan, P., and Kulik, L.M. (2023). Hepatocellular carcinoma: New devel­
opments. Clin. Liver Dis. 27, 85–102. https://doi.org/10.1016/j.cld.2022. 
08.004.
4. Chan, Y.T., Zhang, C., Wu, J., Lu, P., Xu, L., Yuan, H., Feng, Y., Chen, Z.S., 
and Wang, N. (2024). Biomarkers for diagnosis and therapeutic options in 
hepatocellular carcinoma. Mol. Cancer 23, 189. https://doi.org/10.1186/ 
s12943-024-02101-z.
5. Sidali, S., Tre´ po, E., Sutter, O., and Nault, J.C. (2022). New concepts in the 
treatment of hepatocellular carcinoma. United Eur. Gastroenterol. J. 10, 
765–774. https://doi.org/10.1002/ueg2.12286.
6. Llovet, J.M., Bru´ , C., and Bruix, J. (1999). Prognosis of hepatocellular car­
cinoma: The BCLC staging classification. Semin. Liver Dis. 19, 329–338. 
https://doi.org/10.1055/s-2007-1007122.
7. Xie, D.Y., Zhu, K., Ren, Z.G., Zhou, J., Fan, J., and Gao, Q. (2023). A review 
of 2022 Chinese clinical guidelines on the management of hepatocellular 
carcinoma: Updates and insights. Hepatobiliary Surg. Nutr. 12, 216–228. 
https://doi.org/10.21037/hbsn-22-469.
8. Pandrowala, S., Patkar, S., Goel, M., Mirza, D., and Mathur, S.K. (2023). 
Surgical resection for large hepatocellular carcinoma and those beyond 
BCLC: Systematic review with proposed management algorithm. 
Langenbecks Arch. Surg. 408, 144. https://doi.org/10.1007/s00423-023-02881-w.
9. Tao, P., Hong, L., Tang, W., Lu, Q., Zhao, Y., Zhang, S., Ma, L., and Xue, R. 
(2020). Comprehensive characterization of immunological profiles and 
clinical significance in hepatocellular carcinoma. Front. Oncol. 10, 
574778. https://doi.org/10.3389/fonc.2020.574778.
10. Cerrito, L., Ainora, M.E., Mosoni, C., Borriello, R., Gasbarrini, A., and 
Zocco, M.A. (2022). Prognostic role of molecular and imaging biomarkers 
for predicting advanced hepatocellular carcinoma treatment efficacy. 
Cancers (Basel) 14, 4647. https://doi.org/10.3390/cancers14194647.
11. Sheng, J., Zhang, J., Wang, L., Tano, V., Tang, J., Wang, X., Wu, J., Song, 
J., Zhao, Y., Rong, J., et al. (2022). Topological analysis of hepatocellular 
carcinoma tumour microenvironment based on imaging mass cytometry 
reveals cellular neighbourhood regulated reversely by macrophages with 
different ontogeny. Gut 71, 1176–1191. https://doi.org/10.1136/gutjnl-2021-324339.
12. van der Velden, B.H.M., Kuijf, H.J., Gilhuijs, K.G.A., and Viergever, M.A. 
(2022). Explainable artificial intelligence (XAI) in deep learning-based med­
ical image analysis. Med. Image Anal. 79, 102470. https://doi.org/10. 
1016/j.media.2022.102470.
13. Bhat, M., Rabindranath, M., Chara, B.S., and Simonetto, D.A. (2023). 
Artificial intelligence, machine learning, and deep learning in liver trans­
plantation. J. Hepatol. 78, 1216–1233. https://doi.org/10.1016/j.jhep. 
2023.01.006.
14. Wang, L., Song, D., Wang, W., Li, C., Zhou, Y., Zheng, J., Rao, S., Wang, 
X., Shao, G., Cai, J., et al. (2023). Data-driven assisted decision making for 
surgical procedure of hepatocellular carcinoma resection and prognostic 
prediction: Development and validation of machine learning models. 
Cancers (Basel) 15, 1784. https://doi.org/10.3390/cancers15061784.
15. Nakatsuka, T., Tateishi, R., Sato, M., Hashizume, N., Kamada, A., Nakano, 
H., Kabeya, Y., Yonezawa, S., Irie, R., Tsujikawa, H., et al. (2025). Deep 
learning and digital pathology powers prediction of HCC development in 
ll
OPEN ACCESS
Article 
Patterns 6, 101364, December 12, 2025 
15

---

<!-- Page 17 -->

steatotic liver disease. Hepatology 81, 976–989. https://doi.org/10.1097/ 
HEP.0000000000000904.
16. Calderaro, J., Ghaffari Laleh, N., Zeng, Q., Maille, P., Favre, L., Pujals, A., 
Klein, C., Bazille, C., Heij, L.R., Uguen, A., et al. (2023). Deep learning-based phenotyping reclassifies combined hepatocellular-cholangiocarci­
noma. Nat. Commun. 14, 8290. https://doi.org/10.1038/s41467-023-43749-3.
17. Zheng, T., Zhu, Y., Jiang, H., Yang, C., Ye, Y., Bashir, M.R., Li, C., Long, L., 
Luo, S., Song, B., et al. (2025). MRI-based topology deep learning model 
for noninvasive prediction of microvascular invasion and assisting prog­
nostic stratification in HCC. Liver Int. 45, e16205. https://doi.org/10. 
1111/liv.16205.
18. Bo, Z., Song, J., He, Q., Chen, B., Chen, Z., Xie, X., Shu, D., Chen, K., 
Wang, Y., and Chen, G. (2024). Application of artificial intelligence radio­
mics in the diagnosis, treatment, and prognosis of hepatocellular carci­
noma. Comput. Biol. Med. 173, 108337. https://doi.org/10.1016/j.comp­
biomed.2024.108337.
19. Yang, Z., Tian, T., Kong, J., and Chen, H. (2025). ChatExosome: An artifi­
cial intelligence (AI) agent based on deep learning of exosomes spectros­
copy for hepatocellular carcinoma (HCC) diagnosis. Anal. Chem. 97, 
4643–4652. https://doi.org/10.1021/acs.analchem.4c06677.
20. Ge, J., Sun, S., Owens, J., Galvez, V., Gologorskaya, O., Lai, J.C., 
Pletcher, M.J., and Lai, K. (2024). Development of a liver disease-spe­
cific large language model chat interface using retrieval-augmented 
generation. Hepatology 80, 1158–1168. https://doi.org/10.1097/HEP. 
0000000000000834.
21. Ge, J., Li, M., Delk, M.B., and Lai, J.C. (2024). A comparison of a large lan­
guage model vs manual chart review for the extraction of data elements 
from the electronic health record. Gastroenterology 166, 707–709.e3. 
https://doi.org/10.1053/j.gastro.2023.12.019.
22. Heimbach, J.K., Kulik, L.M., Finn, R.S., Sirlin, C.B., Abecassis, M.M., 
Roberts, L.R., Zhu, A.X., Murad, M.H., and Marrero, J.A. (2018). AASLD 
guidelines for the treatment of hepatocellular carcinoma. Hepatology 67, 
358–380. https://doi.org/10.1002/hep.29086.
23. European Association for the Study of the Liver (2018). EASL Clinical 
Practice Guidelines: Management of hepatocellular carcinoma. J. Hepatol. 
69, 182–236. https://doi.org/10.1016/j.jhep.2018.03.019.
24. Nagtegaal, I.D., Odze, R.D., Klimstra, D., Paradis, V., Rugge, M., 
Schirmacher, P., Washington, K.M., Carneiro, F., and Cree, I.A.; WHO 
Classification of Tumours Editorial Board (2020). The 2019 WHO classifi­
cation of tumours of the digestive system. Histopathology 76, 182–188. 
https://doi.org/10.1111/his.13975.
25. Cunha, G.M., Tamayo-Murillo, D.E., and Fowler, K.J. (2021). LI-RADS and 
transplantation: Challenges and controversies. Abdom. Radiol. (NY) 46, 
29–42. https://doi.org/10.1007/s00261-019-02311-w.
26. Rajamani, S.T., Rajamani, K., J, A., R, K., and Schuller, B.W. (2024). 
CBAM_SAUNet: A novel attention U-Net for effective segmentation of 
corner cases. Annu. Int. Conf. IEEE Eng. Med. Biol. Soc. 2024, 1–4. 
https://doi.org/10.1109/EMBC53108.2024.10782335.
27. Duan, R., Chen, Z., Zhang, H., Wang, X., Meng, W., and Sun, G. (2023). 
Dual residual denoising autoencoder with channel attention mechanism 
for modulation of signals. Sensors 23, 1023. https://doi.org/10.3390/ 
s23021023.
28. Singh, S., Hoque, S., Zekry, A., and Sowmya, A. (2023). Radiological diag­
nosis of chronic liver disease and hepatocellular carcinoma: A review. 
J. Med. Syst. 47, 73. https://doi.org/10.1007/s10916-023-01968-7.
29. Wang, L., Tian, F., Li, C., Wang, J., Cai, J., Yang, S., and Feng, X. (2025). 
Code for the paper "A Multimodal LLM-Agent Framework for Personalized 
Clinical Decision-Making in Hepatocellular Carcinoma. Zenodo. https:// 
doi.org/10.5281/zenodo.15877157.
ll
OPEN ACCESS
Article 
16 
Patterns 6, 101364, December 12, 2025

---
