---
title: "Cohort-Aware Agents for Individualized Lung Cancer Risk Prediction Using a Retrieval-Augmented Model Selection Framework."
first_author: "Qu"
year: 2026
doi: "10.1117/12.3087567"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0059_Qu_2026_cohort_aware_agents_for_individualized_lung_cancer_risk_prediction_using_a_retrieval_augmented_model_selection_framework.pdf"
total_pages: 17
---

# Cohort-Aware Agents for Individualized Lung Cancer Risk Prediction Using a Retrieval-Augmented Model Selection Framework.

**Authors/First Author:** Qu  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1117/12.3087567  
**Source PDF:** [R0059_Qu_2026_cohort_aware_agents_for_individualized_lung_cancer_risk_prediction_using_a_retrieval_augmented_model_selection_framework.pdf](../pdf/R0059_Qu_2026_cohort_aware_agents_for_individualized_lung_cancer_risk_prediction_using_a_retrieval_augmented_model_selection_framework.pdf)

---

<!-- Page 1 -->

Cohort-Aware Agents for Individualized Lung Cancer Risk 
Prediction Using a Retrieval-Augmented Model Selection 
Framework
Chongyu Qua, Allen J. Lunab, Thomas Z. Lia,b, Junchao Zhua, Junlin Guoa, Juming Xionga, 
Kim L. Sandlerb, Bennett A. Landmana,b, Yuankai Huoa
aVanderbilt University, Nashville TN 37235, USA
bVanderbilt University Medical Center, Nashville TN 37232, USA
Abstract
Accurate lung cancer risk prediction remains challenging due to substantial variability across 
patient populations and clinical settings—no single model performs best for all cohorts. To 
address this, we propose personalized lung cancer risk prediction agent that dynamically selects 
the most appropriate model for each patient by combining cohort-specific knowledge with modern 
retrieval and reasoning techniques. Given a patient’s CT scan and structured metadata—including 
demographic, clinical, and nodule-level features—the agent first performs cohort retrieval using 
FAISS-based similarity search across nine diverse real-world cohorts to identify the most relevant 
patient population from a multi-institutional database. Second, a Large Language Model (LLM) 
is prompted with the retrieved cohort and its associated performance metrics to recommend 
the optimal prediction algorithm from a pool of eight representative models, including classical 
linear risk models (e.g., Mayo, Brock), temporally-aware models (e.g., TD-VIT, DLSTM), and 
multi-modal computer vision based approaches (e.g., Liao, Sybil, DLS, DLI). This two-stage 
agent pipeline—retrieval via FAISS and reasoning via LLM—enables dynamic, cohort-aware risk 
prediction personalized to each patient’s profile. Building on this architecture, the agent supports 
flexible and cohort-driven model selection across diverse clinical populations, offering a practical 
path toward individualized risk assessment in real-world lung cancer screening.
Keywords
AI Agent; Retrieval-augmented Generation; Risk Prediction
1. INTRODUCTION
Accurate risk prediction for lung cancer remains a critical challenge in medical AI, 
particularly in large-scale screening1,2 programs and incidental nodule evaluation.2–6 
Despite the wide variety of available predictive models—ranging from classical statistical 
risk scores7,8 to sophisticated computer vision based approaches9–12—recent studies have 
consistently shown that no single model achieves optimal performance across all clinical 
Send correspondence to Yuankai Huo: yuankai.huo@vanderbilt.edu. 
HHS Public Access
Author manuscript
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Published in final edited form as:
Proc SPIE Int Soc Opt Eng. 2026 February ; 13926: . doi:10.1117/12.3087567.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 2 -->

contexts or patient populations.13 Cohort-specific characteristics, variability in imaging 
protocols,14–16 and differences in patient demographics routinely lead to substantial 
distribution shifts.17–19 Consequently, predictive models often experience large performance 
degradation when applied out-of-domain (OOD).20–28
Retrieval-augmented modeling29,30 approaches have recently emerged as a promising 
paradigm to address such distributional challenges. By retrieving relevant contextual 
information from external knowledge bases or historical databases, these methods provide 
critical context to inform downstream reasoning tasks. In domains such as natural 
language processing, retrieval-augmented generation (RAG)31 techniques have demonstrated 
substantial improvements in task-specific accuracy and generalization.32,33 In clinical 
prediction, where understanding a patient’s specific cohort context can be decisive, 
retrieval strategies offer similar potential by leveraging patient-specific metadata and 
imaging features to identify clinically relevant reference cohorts, enabling more informed 
downstream model selection decisions.
However, to fully realize this potential, flexible reasoning systems that dynamically leverage 
retrieved context are necessary. Agent-based AI systems34–36 particularly those powered 
LLMs37 have recently demonstrated remarkable flexibility in orchestrating multimodal 
reasoning36 and decision making tasks.38 Despite these advances, existing agent frameworks 
remain predominantly designed for general-purpose tasks. Their suitability for clinical 
prediction remains limited, especially in complex scenarios such as lung cancer risk 
assessment,39,40 where substantial variations across patient cohorts severely constrain the 
effectiveness of general-purpose reasoning strategies. In clinical contexts characterized by 
heterogeneous patient populations and substantial distribution shifts, relying on a single 
unified reasoning or predictive approach is inadequate. This highlights a key limitation of 
current agent-based frameworks: the absence of mechanisms to adapt decision-making to 
cohort-specific clinical contexts in a personalized and data-driven way.
To address this gap, we propose Cohort-Aware Agents, a retrieval-augmented framework 
for individualized lung cancer risk prediction. Rather than applying a fixed model 
across all patients, our approach automatically selects the most appropriate prediction 
algorithm by combining cohort retrieval with LLM-based reasoning. The agent follows a 
two-stage architecture inspired by clinical decision-making. In the first stage, it retrieves 
the most relevant reference cohort by comparing a patient’s CT scan and structured 
clinical metadata—including demographic,41 clinical, and nodule-level features—with a 
large, multi-institutional database using FAISS-based42 similarity search. This allows 
the agent to match each patient to a representative clinical subpopulation, capturing 
subtle patterns in data distribution. In the second stage, a LLM is prompted with the 
retrieved cohort’s characteristics and associated model performance summaries to identify 
the most suitable prediction algorithm. Rather than applying a fixed model, our agent 
dynamically selects from eight risk models, including classical statistical scores (e.g., 
Mayo,7 Brock8), temporally-aware models (e.g., TD-VIT,9 DLSTM10), and computer vision 
based approaches (e.g., Liao,43 Sybil,44 DLS,12 DLI11). Figure 1 illustrates this overall 
framework by contrasting our cohort-aware agent with a naive RAG baseline. Our cohort-aware agent enables personalized, context-aware model selection that adapts to cohort-Qu et al.
Page 2
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 3 -->

specific characteristics, providing a practical and generalizable solution for individualized 
lung cancer risk assessment. In summary, our agent makes the following contributions:
•
Cohort-aware patient retrieval: We develop a FAISS-based retrieval strategy 
that identifies the most relevant reference cohort for each patient by 
leveraging structured metadata and CT imaging features, enabling population-contextualized reasoning.
•
Retrieval-augmented model selection: We design a two-stage agent pipeline 
where an LLM receives a patient’s profile and their most similar cohort retrieved 
from a FAISS-indexed database, and selects the optimal risk prediction model by 
referencing precomputed cohort-specific performance metrics.
•
Personalized risk prediction across diverse cohorts:We demonstrate the 
effectiveness of our agent on nine real-world lung cancer screening cohorts 
and eight representative models, showing improved generalizability and 
individualized performance through cohort-driven model selection.
2. METHODS
Overview.
We propose a Cohort-Aware Agent for individualized lung cancer risk prediction, built on 
a two-stage retrieval-augmented model selection framework, illustrate in Figure 2. Prior to 
inference, CT volumes from multiple cohorts are processed with the DeepLungScreening 
(DLS) pipeline to extract imaging features, which are concatenated with structured metadata 
and embedded into a FAISS-indexed vector database (Step 0). For a new patient, the 
same pipeline generates a query vector that is compared with the database to retrieve the 
top-1 cohort. During cohort-aware patient retrieval (§2.1, Step 1), this cohort provides 
population context for downstream reasoning. The patient’s metadata, CT-derived features, 
the top-1 cohort, and the task query together form the LLM prompt. During retrieval-augmented model selection (§2.2, Step 2), the LLM issues structured requests to the agent. 
The agent invokes tools to select the optimal model for that cohort, runs inference, and 
returns an individualized lung cancer risk probability. This design enables personalized, 
cohort-aware predictions and supports flexible, cohort-driven model selection across diverse 
clinical populations.
2.1 Cohort-aware patient retrieval
To provide population-contextualized reasoning, the agent first determines the most relevant 
reference cohort for each incoming patient. This step addresses the observation that 
predictive performance can vary markedly across patient populations due to distribution 
shifts in imaging protocols, demographic composition, and clinical characteristics. By 
retrieving a clinically similar cohort, the agent grounds its subsequent model selection in 
patterns that are specific to that population.
Each patient is represented by a multi-dimensional feature vector x ∈ℝd, defined as the 
concatenation of structured metadata (e.g., age, gender, smoking history) and imaging-derived features extracted from the CT scan. A similarity search module compares this 
Qu et al.
Page 3
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 4 -->

patient vector against a pre-constructed vector database of prior cases, each associated with a 
known cohort label.
Let D =
xi, ci
i = 1
N denote the indexed database, where xi ∈ℝd is the feature representation 
of the i-th patient, and ci ∈1, …, C is the corresponding cohort label.
To identify similar cases, the agent performs approximate nearest-neighbor search over D
using FAISS. The top-k retrieved neighbors of x are defined as:
Nk x = TopKi −x −xi 2 ,
(1)
where ⋅
2 denotes the Euclidean (L2) norm. Cosine similarity may also be used depending 
on feature normalization.
The final retrieved cohort label cˆ is determined by majority vote over the cohort labels of the 
retrieved neighbors:
cˆ = mode
ci ∣xi, ci ∈Nk x
.
(2)
2.2 Retrieval-augmented model selection
Once the top-1 cohort cˆ has been identified, the agent proceeds to select the most appropriate 
lung cancer risk prediction model based on cohort context and patient-specific information. 
This stage leverages the reasoning capabilities of a LLM to coordinate model selection via 
tool use.
The LLM is prompted with the user-issued task query, the patient’s metadata and imaging-derived features (concatenated as x), and the retrieved cohort cˆ. It returns a model selection 
decision as follows:
m* = LLM query, x, cˆ ,
(3)
where m* denotes the identifier of the selected model. The agent then invokes this model and 
applies it to the patient’s feature vector to generate a risk prediction:
yˆ = m* x ,
(4)
where yˆ is the predicted lung cancer risk probability. This completes the second stage of the 
framework, enabling cohort-adaptive, individualized inference.
Qu et al.
Page 4
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 5 -->

3. DATA, MODEL AND EXPERIMENTAL SETTING
3.1 Cohort Overview
To ensure consistent image quality across cohorts, we applied a standardized set of 
preprocessing criteria. Specifically, we excluded CT scans with severe imaging artifacts, 
slice thickness ≥5,mm, or incomplete lung fields in the field of view.45 All scans were 
de-identified using the MIRC Anonymizer46 to remove protected health information. These 
quality and privacy controls help ensure comparability across institutions and enable robust 
representation learning from imaging data.
Our reference database comprises nine real-world lung cancer cohorts collected across 
institutions and clinical contexts, each with structured metadata, chest CT imaging, and 
diagnostic labels. The VLSP cohort comes from the Vanderbilt Lung Screening Program and 
represents a low-dose CT screening population. The LI-VUMC47 cohort is a longitudinal 
imaging and biomarker cohort at VUMC, covering both high-risk and screening-detected 
cases. From the Multi-Center Lung (MCL) project, we incorporate four institution-specific 
cohorts: MCL-VUMC (Vanderbilt University Medical Center), MCL-UPMC (University 
of Pittsburgh Medical Center), MCL-UCD (University of Colorado Denver), and MCL-DECAMP48 (DECAMP consortium), representing prospectively enrolled incidental nodule 
populations across sites. The BRONCH cohort includes patients undergoing diagnostic 
bronchoscopy with pathology-adjudicated outcomes. We also include two subsets from the 
National Lung Screening Trial (NLST):49 NLST-test,50 a held-out split aligned with the 
original trial’s test set, and NLST-test-nodule, a subset of NLST-test with at least one nodule 
meeting the NLST positive definition.
All cohorts provide structured metadata suitable for similarity-based cohort retrieval 
(e.g., age, gender, BMI, smoking status, scan date). When nodule-level descriptors are 
unavailable, we rely on image-level features and cohort-level metadata; outcome labels 
follow each dataset’s ground-truth protocol (pathology, clinical coding, or longitudinal 
follow-up). This consistency enables robust patient representations and supports cohort-aware retrieval and model selection within our framework.
3.2 Model Pool
Our agent selects from a pool of eight lung cancer risk prediction models spanning diverse 
modeling paradigms and clinical assumptions. We group them into three categories:
Linear risk models. The Mayo8 and Brock7 models are logistic-regression scores 
widely used in practice, leveraging variables such as nodule size, age, smoking status, 
and spiculation. They offer interpretability and solid baselines but are constrained by hand-crafted feature sets51–53 and the absence of learned imaging representations.
Temporally-aware models. TD-ViT9 and DLSTM10 incorporate longitudinal CT to 
capture nodule evolution across time. TD-ViT encodes continuous time/scan position into 
a transformer, while DLSTM uses recurrent gating to model temporal dynamics. These 
models are applicable only when multiple timepoints are available.54
Qu et al.
Page 5
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 6 -->

Computer vision-based models. Liao,43 Sybil,44 DeepLungScreening (DLS),12 and 
DeepLungIPN (DLI)11 learn high-dimensional predictors from CT, optionally fused with 
structured metadata. Sybil operates directly at the scan level without manual nodule 
annotations; DLS targets screening populations and integrates CT with clinical data 
elements; DLI targets indeterminate/incidental nodules with CT plus clinical variables.55 
Because input requirements differ, not all models are applied to all cohorts.
Model selection is performed adaptively by the agent, conditioned on available inputs and 
historical performance on retrieved cohorts.
3.3 Implementation details.
We include 3,750 patients from nine cohorts, with per-cohort sizes ranging from 104 to 868. 
A random 30% of patients are held out for validation, while the remaining 70% form the 
retrieval database. During evaluation, each validation patient retrieves from this database 
for cohort-aware model selection. Patient representations are constructed by concatenating 
structured metadata (e.g., age, gender, BMI, smoking status) with pooled imaging features. 
The imaging features are extracted using the DLS pipeline, which produces a 5 × 128 
feature map per case. This map is pooled and re-weighted by a factor of 0.1 before fusion 
with metadata. Similarity search is performed using FAISS with cosine distance, retrieving 
the top-k = 15 neighbors. Model selection is performed using TinyLlama-1.1B-Chat-v1.0 
(FP16),56 prompted with (i) the retrieved top-1 cohort, (ii) patient’s metadata and imaging-derived features, and (iii) user-issued task query. The LLM returns the name of the most 
suitable model, which is then used to produce the final risk prediction. The full agent 
pipeline—including retrieval, prompting, and inference—runs on a single NVIDIA A6000 
GPU (48GB), without the need for distributed computation.
4. RESULTS
4.1 Cohort-Aware Retrieval Performance
To evaluate the retrieval component of our agent, we assess its ability to correctly identify 
the ground-truth cohort for each validation patient based on top-1 neighbor vote. As 
described in Section 2.2, all experiments use a fixed cosine distance, retrieving the top-k 
= 15 for FAISS retrieval and apply a feature weight of 0.1 when combining metadata and 
imaging features.
The imaging features are extracted using the DLS pipeline, which outputs a 5×128 feature 
map per patient. We experiment with two aggregation strategies: flattening the feature map 
into a single 640-dimensional vector, or applying average pooling across the temporal axis 
to produce a 128-dimensional embedding. These representations are then concatenated with 
structured metadata to form the final retrieval vector. We also compare L2 and cosine 
similarity metrics.
The results are summarized in Table 1. Metadata alone provides a strong baseline with a 
top-1 accuracy of 0.639. Adding flattened imaging features significantly reduces accuracy 
to 0.222, likely due to high-dimensional noise and scale mismatches that negatively affect 
L2-based similarity. Aggregating the imaging features via average pooling improves stability 
Qu et al.
Page 6
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 7 -->

and brings the accuracy back up to 0.595, though still slightly below the metadata-only 
baseline. The best performance is achieved when pooled imaging features are combined with 
cosine similarity, which normalizes vector magnitudes and better balances the influence of 
metadata and imaging inputs. This configuration yields a top-1 retrieval accuracy of 0.667, 
surpassing all other settings. These results highlight the importance of both appropriate 
feature aggregation and distance metric selection when integrating heterogeneous inputs for 
cohort retrieval.
To better understand retrieval behavior across different cohorts, we present a confusion 
matrix in Table 2, computed using the best-performing configuration (Metadata + Pooled 
Feature + Cosine). In this matrix, each row corresponds to the ground-truth cohort of a 
validation patient, while each column shows the top-1 cohort retrieved by the similarity 
searching. Diagonal entries indicate correct retrieval.
Perfect retrieval is observed for cohorts such as BRONCH and VLSP, which are highly 
distinct in both metadata and imaging space. In contrast, cohorts like MCL_UPMC and 
NLST_test_nodule are more frequently misassigned, often confused with adjacent cohorts 
that share similar population characteristics. These patterns suggest that retrieval quality 
is influenced by inter-cohort similarity in the embedding space, which in turn affects 
downstream model selection accuracy.
4.2 Model Selection Performance
We evaluate the effectiveness of different model selection strategies in Table 3 and Figure 3 
report the AUC,inference time and 97.5% confidence interval (CI) across cohorts under five 
configurations.
The first three strategies apply a single model—DLI, DLS, or Sybil—uniformly to all 
patients, regardless of cohort identity. Among these baselines, Sybil achieves the highest 
overall AUC (0.785), followed by DLI (0.723) and DLS (0.718). However, Sybil also incurs 
a substantially higher total inference time (10,805.84 seconds), reflecting the computational 
cost of its more complex architecture. In contrast, DLI and DLS are significantly more 
efficient, with total runtime under 5 seconds per cohort.
The Per-Cohort Best Model assigns to each cohort the model that historically achieved 
the best validation performance. This strategy relies on cohort identity and applies the 
corresponding best-performing model to all patients within that cohort. It improves the 
overall AUC to 0.832 while maintaining low total runtime (4,496.82 seconds), since a subset 
of cohort-optimal models are lightweight architectures such as DLI or DLS, though several 
cohorts still favor more complex models like Sybil. This result demonstrates the benefit of 
population-specific model allocation when accurate cohort information is available.
Our proposed Retrieval Model delivers performance comparable to the Per-Cohort Best 
Model. Across cohorts, the mean ΔAUC (Retrieval − Per-Cohort Best) is 0.0117 with 
a 95% bootstrap confidence interval [−0.0136, 0.0457] based on 1,000 resamples. For 
each validation case, the model retrieves the most similar cohort from the vector 
database via similarity search and then applies that cohort’s historically best model. This 
Qu et al.
Page 7
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 8 -->

selection introduces minimal overhead and yields a competitive runtime (5041.12 seconds), 
comparable to the Per-Cohort Best Model. These results support individualized, cohort-aware model selection in heterogeneous patient populations.
Figure 3 further summarizes the overall AUC and 97.5% confidence intervals under each 
strategy, confirming that the retrieval-based approach outperforms uniform and delivers 
performance comparable to cohort-specific baselines.
5. CONCLUSION
We propose a cohort-aware agent for individualized lung cancer risk prediction, which 
leverages population-contextualized reasoning to select optimal predictive models for 
each patient. By retrieving clinically similar cohorts via a shared patient representation 
and applying a retrieval-based model selection strategy, our method accounts for 
distributional heterogeneity across institutions, imaging protocols, and demographics. 
Extensive evaluation across nine cohorts shows that our agent consistently achieves state-of-the-art performance, outperforming all single-model baselines and delivering results 
comparable to cohort-specific oracle assignments. This framework offers a scalable and 
adaptable solution for personalized risk prediction in real-world deployment settings, and 
illustrates the potential of retrieval-augmented agents to support data-driven generalization 
across diverse clinical populations.
ACKNOWLEDGMENTS
This research was supported by the National Institutes of Health (NIH) through grants F30CA275020, 
2U01CA152662, R01CA253923 (Landman & Maldonado), R01CA275015 (Maldonado & Lenburg), 
U01CA152662 (Grogan), U01CA196405 (Maldonado), and P30CA068485-29S1, as well as the National Science 
Foundation (NSF) through CAREER 1452485 and grant 2040462. Additional support was provided by the 
Vanderbilt Institute for Surgery and Engineering through T32EB021937-07, the Vanderbilt Institute for Clinical 
and Translational Research via UL1TR002243-06, the Pierre Massion Directorship in Pulmonary Medicine, and 
the American College of Radiology Fund for Collaborative Research in Imaging (FCRI) Grant. This manuscript 
was polished using AI-assisted editing (ChatGPT) with a “rephrase” prompt; no scientific content was generated or 
altered.
REFERENCES
[1]. Rivera MP, Mehta AC, and Wahidi MM, “Establishing the diagnosis of lung cancer: Diagnosis 
and management of lung cancer: American college of chest physicians evidence-based clinical 
practice guidelines,” Chest 143(5), e142S–e165S (2013). [PubMed: 23649436] 
[2]. Lokhandwala T, Bittoni MA, Dann RA, D’Souza AO, Johnson M, Nagy RJ, Lanman RB, Merritt 
RE, and Carbone DP, “Costs of diagnostic assessment for lung cancer: a medicare claims 
analysis,” Clinical lung cancer 18(1), e27–e34 (2017). [PubMed: 27530054] 
[3]. Gould MK, Tang T, Liu I-LA, Lee J, Zheng C, Danforth KN, Kosco AE, Di Fiore JL, and Suh 
DE, “Recent trends in the identification of incidental pulmonary nodules,” American journal of 
respiratory and critical care medicine 192(10), 1208–1214 (2015). [PubMed: 26214244] 
[4]. Mazzone PJ and Lam L, “Evaluating the patient with a pulmonary nodule: a review,” Jama 327(3), 
264–273 (2022). [PubMed: 35040882] 
[5]. MacMahon H, Naidich DP, Goo JM, Lee KS, Leung AN, Mayo JR, Mehta AC, Ohno Y, Powell 
CA, Prokop M, et al. , “Guidelines for management of incidental pulmonary nodules detected 
on ct images: from the fleischner society 2017,” Radiology 284(1), 228–243 (2017). [PubMed: 
28240562] 
Qu et al.
Page 8
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 9 -->

[6]. Detterbeck FC, Lewis SZ, Diekemper R, Addrizzo-Harris D, and Alberts WM, “Executive 
summary: diagnosis and management of lung cancer: American college of chest physicians 
evidence-based clinical practice guidelines,” Chest 143(5), 7S–37S (2013). [PubMed: 23649434] 
[7]. McWilliams A, Tammemagi MC, Mayo JR, Roberts H, Liu G, Soghrati K, Yasufuku K, Martel 
S, Laberge F, Gingras M, et al. , “Probability of cancer in pulmonary nodules detected on first 
screening ct,” New England journal of medicine 369(10), 910–919 (2013). [PubMed: 24004118] 
[8]. Swensen SJ, Silverstein MD, Ilstrup DM, Schleck CD, and Edell ES, “The probability of 
malignancy in solitary pulmonary nodules: application to small radiologically indeterminate 
nodules,” Archives of internal medicine 157(8), 849–855 (1997). [PubMed: 9129544] 
[9]. Li TZ, Xu K, Gao R, Tang Y, Lasko TA, Maldonado F, Sandler KL, and Landman BA, “Time-distance vision transformers in lung cancer diagnosis from longitudinal computed tomography,” 
in [Medical Imaging 2023: Image Processing], 12464, 229–238, SPIE (2023).
[10]. Gao R, Tang Y, Xu K, Huo Y, Bao S, Antic SL, Epstein ES, Deppen S, Paulson AB, Sandler KL, 
et al. , “Time-distanced gates in long short-term memory networks,” Medical image analysis 65, 
101785 (2020). [PubMed: 32745977] 
[11]. Gao R, Tang Y, Xu K, Kammer MN, Antic SL, Deppen S, Sandler KL, Massion PP, Huo Y, 
and Landman BA, “Deep multi-path network integrating incomplete biomarker and chest ct data 
for evaluating lung cancer risk,” in [Medical Imaging 2021: Image Processing], 11596, 387–393, 
SPIE (2021).
[12]. Gao R, Tang Y, Khan MS, Xu K, Paulson AB, Sullivan S, Huo Y, Deppen S, Massion PP, Sandler 
KL, et al. , “Cancer risk estimation combining lung screening ct with clinical data elements,” 
Radiology: Artificial Intelligence 3(6), e210032 (2021). [PubMed: 34870220] 
[13]. Li TZ, Xu K, Krishnan A, Gao R, Kammer MN, Antic S, Xiao D, Knight M, Martinez Y, Paez 
R, et al. , “Performance of lung cancer prediction models for screening-detected, incidental, and 
biopsied pulmonary nodules,” Radiology: Artificial Intelligence 7(2), e230506 (2025). [PubMed: 
39907586] 
[14]. Li Y, Lu L, Xiao M, Dercle L, Huang Y, Zhang Z, Schwartz LH, Li D, and Zhao B, “Ct slice 
thickness and convolution kernel affect performance of a radiomic model for predicting egfr 
status in non-small cell lung cancer: a preliminary study,” Scientific reports 8(1), 17913 (2018). 
[PubMed: 30559455] 
[15]. Choe J, Lee SM, Do K-H, Lee G, Lee J-G, Lee SM, and Seo JB, “Deep learning–based 
image conversion of ct reconstruction kernels improves radiomics reproducibility for pulmonary 
nodules or masses,” Radiology 292(2), 365–373 (2019). [PubMed: 31210613] 
[16]. Qu C, Zhang T, Qiao H, Tang Y, Yuille AL, Zhou Z, et al. , “Abdomenatlas-8k: Annotating 
8,000 ct volumes for multi-organ segmentation in three weeks,” Advances in Neural Information 
Processing Systems 36, 36620–36636 (2023).
[17]. Ktena I, Wiles O, Albuquerque I, Rebuffi S-A, Tanno R, Roy AG, Azizi S, Belgrave D, Kohli P, 
Cemgil T, et al. , “Generative models improve fairness of medical classifiers under distribution 
shifts,” Nature Medicine 30(4), 1166–1173 (2024).
[18]. Li W, Qu C, Chen X, Bassi PR, Shi Y, Lai Y, Yu Q, Xue H, Chen Y, Lin X, et al. , 
“Abdomenatlas: A large-scale, detailed-annotated, & multi-center dataset for efficient transfer 
learning and open algorithmic benchmarking,” Medical Image Analysis 97, 103285 (2024). 
[PubMed: 39116766] 
[19]. Kull M, Silva Filho TM, and Flach P, “Beyond sigmoids: How to obtain well-calibrated 
probabilities from binary classifiers with beta calibration,” (2017).
[20]. Lasko TA, Strobl EV, and Stead WW, “Why do probabilistic clinical models fail to transport 
between sites,” NPJ Digital Medicine 7(1), 53 (2024). [PubMed: 38429353] 
[21]. Elsahar H and Gallé M, “To annotate or not? predicting performance drop under domain shift,” 
in [Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing 
and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)], 
2163–2173 (2019).
[22]. Zhu J, Deng R, Yao T, Xiong J, Qu C, Guo J, Lu S, Yin M, Wang Y, Zhao S, et al. , 
“Asign: an anatomy-aware spatial imputation graphic network for 3d spatial transcriptomics,” 
Qu et al.
Page 9
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 10 -->

in [Proceedings of the Computer Vision and Pattern Recognition Conference], 30829–30838 
(2025).
[23]. Zhu J, Deng R, Yao T, Xiong J, Qu C, Guo J, Lu S, Tang Y, Xu D, Yin M, et al. , “Magnet: 
Multi-level attention graph network for predicting high-resolution spatial transcriptomics,” arXiv 
preprint arXiv:2502.21011 (2025).
[24]. Zhu J, Yin M, Deng R, Long Y, Wang Y, Wang Y, Zhao S, Yang H, and Huo Y, “Cross-species 
data integration for enhanced layer segmentation in kidney pathology,” in [Medical Imaging 
2025: Digital and Computational Pathology], 13413, 49–56, SPIE (2025).
[25]. Zhu J, Shen Y, Zhang H, and Ke J, “An anti-biased tbsrtc-category aware nuclei segmentation 
framework with a multi-label thyroid cytology benchmark,” in [International Conference on 
Medical Image Computing and Computer-Assisted Intervention], 580–590, Springer (2023).
[26]. Youssef A, Pencina M, Thakur A, Zhu T, Clifton D, and Shah NH, “External validation of ai 
models in health should be replaced with recurring local validation,” Nature Medicine 29(11), 
2686–2687 (2023).
[27]. Hu F, Chen AA, Horng H, Bashyam V, Davatzikos C, Alexander-Bloch A, Li M, Shou 
H, Satterthwaite TD, Yu M, et al. , “Image harmonization: A review of statistical and deep 
learning methods for removing batch effects and evaluation metrics for effective harmonization,” 
NeuroImage 274, 120125 (2023). [PubMed: 37084926] 
[28]. Li T-W and Lee G-C, “Performance analysis of fine-tune transferred deep learning,” in [2021 
IEEE 3rd Eurasia Conference on IOT, Communication and Engineering (ECICE)], 315–319, 
IEEE (2021).
[29]. Blattmann A, Rombach R, Oktay K, Müller J, and Ommer B, “Retrieval-augmented diffusion 
models,” Advances in Neural Information Processing Systems 35, 15309–15324 (2022).
[30]. Gao Y, Xiong Y, Gao X, Jia K, Pan J, Bi Y, Dai Y, Sun J, Wang H, and Wang H, “Retrieval-augmented generation for large language models: A survey,” arXiv preprint arXiv:2312.10997 
2(1) (2023).
[31]. Lewis P, Perez E, Piktus A, Petroni F, Karpukhin V, Goyal N, Küttler H, Lewis M, Yih W. 
t., Rocktäschel T, et al. , “Retrieval-augmented generation for knowledge-intensive nlp tasks,” 
Advances in neural information processing systems 33, 9459–9474 (2020).
[32]. Liu H, Son K, Yang J, Liu C, Gao J, Lee YJ, and Li C, “Learning customized visual models with 
retrieval-augmented knowledge,” in [Proceedings of the IEEE/CVF Conference on Computer 
Vision and Pattern Recognition], 15148–15158 (2023).
[33]. Zakka C, Shad R, Chaurasia A, Dalal AR, Kim JL, Moor M, Fong R, Phillips C, Alexander K, 
Ashley E, et al. , “Almanac—retrieval-augmented language models for clinical medicine,” Nejm 
ai 1(2), AIoa2300068 (2024).
[34]. Durante Z, Huang Q, Wake N, Gong R, Park JS, Sarkar B, Taori R, Noda Y, Terzopoulos D, 
Choi Y, et al. , “Agent ai: Surveying the horizons of multimodal interaction,” arXiv preprint 
arXiv:2401.03568 (2024).
[35]. Huang W, Abbeel P, Pathak D, and Mordatch I, “Language models as zero-shot planners: 
Extracting actionable knowledge for embodied agents,” in [International conference on machine 
learning], 9118–9147, PMLR (2022).
[36]. Peng B, Galley M, He P, Cheng H, Xie Y, Hu Y, Huang Q, Liden L, Yu Z, Chen W, et al. , 
“Check your facts and try again: Improving large language models with external knowledge and 
automated feedback,” arXiv preprint arXiv:2302.12813 (2023).
[37]. Bubeck S, Chandrasekaran V, Eldan R, Gehrke J, Horvitz E, Kamar E, Lee P, Lee YT, Li Y, 
Lundberg S, et al. , “Sparks of artificial general intelligence: Early experiments with gpt-4,” 
arXiv preprint arXiv:2303.12712 (2023).
[38]. Gong R, Huang Q, Ma X, Vo H, Durante Z, Noda Y, Zheng Z, Zhu S-C, Terzopoulos D, Fei-Fei 
L, et al. , “Mindagent: Emergent gaming interaction,” arXiv preprint arXiv:2309.09971 (2023).
[39]. Petit P, Maitre A, Persoons R, and Bicout DJ, “Lung cancer risk assessment for workers exposed 
to polycyclic aromatic hydrocarbons in various industries,” Environment International 124, 109–
120 (2019). [PubMed: 30641254] 
Qu et al.
Page 10
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 11 -->

[40]. Guida F, Sun N, Bantis LE, Muller DC, Li P, Taguchi A, Dhillon D, Kundnani DL, Patel NJ, 
Yan Q, et al. , “Assessment of lung cancer risk on the basis of a biomarker panel of circulating 
proteins,” JAMA oncology 4(10), e182078–e182078 (2018). [PubMed: 30003238] 
[41]. Tammemägi MC, Katki HA, Hocking WG, Church TR, Caporaso N, Kvale A, Chaturvedi AK, 
Silvestri GA, Riley TL, Commins J, et al. , “Selection criteria for lung-cancer screening,” New 
England Journal of Medicine 368(8), 728–736 (2013). [PubMed: 23425165] 
[42]. Douze M, Guzhva A, Deng C, Johnson J, Szilvasy G, Mazaré P-E, Lomeli M, Hosseini L, and 
Jégou H, “The faiss library,” arXiv preprint arXiv:2401.08281 (2024).
[43]. Liao F, Liang M, Li Z, Hu X, and Song S, “Evaluate the malignancy of pulmonary nodules 
using the 3-d deep leaky noisy-or network,” IEEE transactions on neural networks and learning 
systems 30(11), 3484–3495 (2019). [PubMed: 30794190] 
[44]. Mikhael PG, Wohlwend J, Yala A, Karstens L, Xiang J, Takigami AK, Bourgouin PP, Chan P, 
Mrah S, Amayri W, et al. , “Sybil: a validated deep learning model to predict future lung cancer 
risk from a single low-dose chest computed tomography,” Journal of Clinical Oncology 41(12), 
2191–2200 (2023). [PubMed: 36634294] 
[45]. Gao R, Khan MS, Tang Y, Xu K, Deppen S, Huo Y, Sandler KL, Massion PP, and Landman BA, 
“Technical report: quality assessment tool for machine learning with clinical ct,” arXiv preprint 
arXiv:2107.12842 (2021).
[46]. Radiological Society of North America (RSNA), “The mirc dicom anonymizer.” https://
mircwiki.rsna.org/index.php?title=The_MIRC_DICOM_Anonymizer. MIRC Wiki. Accessed: 
2025-08-19.
[47]. Li TZ, Xu K, Chada NC, Chen H, Knight M, Antic S, Sandler KL, Maldonado F, Landman BA, 
and Lasko TA, “Curating retrospective multimodal and longitudinal data for community cohorts 
at risk for lung cancer,” Cancer Biomarkers 42(1), CBM–230340 (2025).
[48]. Billatos E, Duan F, Moses E, Marques H, Mahon I, Dymond L, Apgar C, Aberle D, Washko G, 
Spira A, et al. , “Detection of early lung cancer among military personnel (decamp) consortium: 
study protocols,” BMC Pulmonary Medicine 19(1), 59 (2019). [PubMed: 30845938] 
[49]. Team, N. L. S. T. R., “Reduced lung-cancer mortality with low-dose computed tomographic 
screening,” New England Journal of Medicine 365(5), 395–409 (2011). [PubMed: 21714641] 
[50]. Ardila D, Kiraly AP, Bharadwaj S, Choi B, Reicher JJ, Peng L, Tse D, Etemadi M, Ye W, 
Corrado G, et al. , “End-to-end lung cancer screening with three-dimensional deep learning on 
low-dose chest computed tomography,” Nature medicine 25(6), 954–961 (2019).
[51]. Revel M-P, Bissery A, Bienvenu M, Aycard L, Lefort C, and Frija G, “Are two-dimensional ct 
measurements of small noncalcified pulmonary nodules reliable?,” Radiology 231(2), 453–458 
(2004). [PubMed: 15128990] 
[52]. Oxnard GR, Zhao B, Sima CS, Ginsberg MS, James LP, Lefkowitz RA, Guo P, Kris MG, 
Schwartz LH, and Riely GJ, “Variability of lung tumor measurements on repeat computed 
tomography scans taken within 15 minutes,” Journal of Clinical Oncology 29(23), 3114–3119 
(2011). [PubMed: 21730273] 
[53]. Devaraj A, van Ginneken B, Nair A, and Baldwin D, “Use of volumetry for lung nodule 
management: theory and practice,” Radiology 284(3), 630–644 (2017). [PubMed: 28825886] 
[54]. Rudin CM, Brambilla E, Faivre-Finn C, and Sage J, “Small-cell lung cancer,” Nature Reviews 
Disease Primers 7(1), 3 (2021).
[55]. Kammer MN, Kussrow AK, Webster RL, Chen H, Hoeksema M, Christenson R, Massion PP, and 
Bornhop DJ, “Compensated interferometry measures of cyfra 21–1 improve diagnosis of lung 
cancer,” ACS combinatorial science 21(6), 465–472 (2019). [PubMed: 31022347] 
[56]. Zhang P, Zeng G, Wang T, and Lu W, “Tinyllama: An open-source small language model,” arXiv 
preprint arXiv:2401.02385 (2024).
Qu et al.
Page 11
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 12 -->

Figure 1: Cohort-aware agent vs. naive RAG.
(a) Naive RAG retrieves context primarily based on a user query and applies a fixed 
reasoning process. In contrast, our (b) cohort-aware agent uses patient metadata and imaging 
features to retrieve the most relevant reference cohort. The agent then constructs an LLM 
prompt that includes the full patient profile, the retrieved cohort, and the prediction task. The 
LLM selects an appropriate model by invoking tools and returns a personalized lung cancer 
risk prediction.
Qu et al.
Page 12
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 13 -->

Figure 2: The proposed Cohort-Aware Agents framework.
Patient metadata and imaging features are combined to retrieve the top-1 cohort. This cohort, 
together with the task query, guides the agent to select the optimal model via tool use and 
generate an individualized lung cancer risk prediction.
Qu et al.
Page 13
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 14 -->

Figure 3: 
Overall AUC (Middle line) and 97.5 % CI (Box) under Different Model Selection Strategies.
Qu et al.
Page 14
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.
Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript

---

<!-- Page 15 -->

Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript
Qu et al.
Page 15
Table 1:
Top-1 accuracy of cohort retrieval under different input configurations and similarity metrics.
Input Type
Feature Aggregation
Similarity Metric
Top-1 Accuracy
Metadata only
—
L2
0.639
Metadata + Feature
Flattened
L2
0.222
Metadata + Feature
Pooled
L2
0.595
Metadata + Feature
Pooled
Cosine
0.667
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.

---

<!-- Page 16 -->

Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript
Qu et al.
Page 16
Table 2: Top-1 Cohort Retrieval Confusion Matrix.
Results are from the Metadata + Pooled Feature + Cosine configuration. Rows denote ground-truth cohorts, 
and columns show the retrieved top-1 cohorts. Diagonal entries correspond to correctly retrieved cases, with 
an overall accuracy of 0.667.
BRONCH
MCL_VUMC
MCL_UPMC
MCL_DECAMP
MCL_UCD
VLSP
LI-VUMC
NLST_test_nodule
NLST_test
correct
total 
(acc)
BRONCH
109
0
0
0
0
0
0
0
0
109 / 
109 
(1.000)
MCL_VUMC
0
63
1
0
18
0
0
0
0
63 / 82
(0.768)
MCL_UPMC
0
22
3
0
6
0
0
0
0
3 / 31 
(0.097)
MCL_DECAMP
0
14
0
19
3
0
0
0
0
19 / 36
(0.528)
MCL_UCD
0
19
0
0
13
0
0
0
0
13 / 32
(0.406)
VLSP
0
0
0
0
0
256
0
0
1
256 / 
257 
(0.996)
LI-VUMC
1
0
0
0
0
0
45
0
15
45 / 61
(0.738)
NLST_test_nodule
0
0
0
0
0
0
2
48
205
48 / 255
(0.188)
NLST_test
0
0
0
0
0
0
2
65
193
193 / 
260 
(0.742)
Overall
749 / 
1123 
(0.667)
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.

---

<!-- Page 17 -->

Author Manuscript
Author Manuscript
Author Manuscript
Author Manuscript
Qu et al.
Page 17
Table 3: Cohort-wise AUC and Inference Time (s) under Different Model Selection Strategies.
The first three columns correspond to single-model baselines, Single Model (DLI, DLS, Sybil), where a fixed 
model is used across all cohorts. The Per-Cohort Best Model selects the best-performing model for each 
cohort based on pre-computed validation performance. The Retrieval Model reports the performance of our 
cohort-aware agent, which retrieves a top-1 similar cohort for each validation case and applies that cohort’s 
best-performing model
Cohort
Single Model (DLI)
Single Model (DLS)
Single Model (Sybil)
Per-Cohort Best Model
Retrieval Model
AUC
Time (s)
AUC
Time (s)
AUC
Time (s)
AUC
Time (s)
AUC
Time (s)
BRONCH
0.609
0.55
0.643
0.55
0.657
1355.51
0.657
1296.04
0.660
1331.15
MCL_VUMC
0.827
0.39
0.765
0.39
0.829
875.76
0.829
827.01
0.804
1064.71
MCL_UPMC
0.983
0.33
0.880
0.33
0.923
199.02
0.983
0.50
1.000
0.30
MCL_DECAMP
0.738
0.34
0.753
0.34
0.654
365.96
0.753
0.35
0.761
0.32
MCL_UCD
0.938
0.33
0.805
0.34
0.801
349.33
0.938
0.34
0.892
0.46
VLSP
0.510
0.63
0.811
0.63
0.783
3325.91
0.811
0.67
0.810
0.62
LI-VUMC
0.824
0.37
0.545
0.37
0.725
1011.29
0.824
0.38
0.842
0.36
NLST_test_nodule
0.545
0.61
0.627
0.61
0.853
1166.94
0.853
1173.90
0.982
498.98
NLST_test
0.534
0.64
0.634
0.64
0.838
1156.02
0.838
1197.63
0.840
2144.22
Overall
0.723
4.49
0.718
4.50
0.785
10805.84
0.832
4,496.82
0.843
5041.12
Proc SPIE Int Soc Opt Eng. Author manuscript; available in PMC 2026 April 15.

---
