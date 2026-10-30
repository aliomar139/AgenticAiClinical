---
title: "TrajOnco: a multi-agent framework for temporal reasoning over longitudinal EHR for multi-cancer early detection"
first_author: "Zeng"
year: 2026
doi: "10.1038/s41746-026-03377-9"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0108_Zeng_2026_trajonco_a_multi_agent_framework_for_temporal_reasoning_over_longitudinal_ehr_for_multi_cancer_early_detection.pdf"
total_pages: 13
---

# TrajOnco: a multi-agent framework for temporal reasoning over longitudinal EHR for multi-cancer early detection

**Authors/First Author:** Zeng  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41746-026-03377-9  
**Source PDF:** [R0108_Zeng_2026_trajonco_a_multi_agent_framework_for_temporal_reasoning_over_longitudinal_ehr_for_multi_cancer_early_detection.pdf](../pdf/R0108_Zeng_2026_trajonco_a_multi_agent_framework_for_temporal_reasoning_over_longitudinal_ehr_for_multi_cancer_early_detection.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
Article in Press
https://doi.org/10.1038/s41746-026-03377-9
TrajOnco: a multi-agent framework for
temporal reasoning over longitudinal EHR
for multi-cancer early detection
Check for updates
Sihang Zeng
1,2,3
, Young Won Kim1, Wilson Lau1, Ehsan Alipour1, Ruth Etzioni2,3, Meliha Yetisgen2 &
Anand Oka1
Accurate estimation of cancer risk from longitudinal electronic health records (EHRs) could support
earlier detection and improved care, but modeling such complex patient trajectories remains
challenging. We present TrajOnco, a training-free, multi-agent large language model (LLM) framework
designed for scalable multi-cancer early detection. Using a chain-of-agents architecture with long-term memory, TrajOnco performs temporal reasoning over sequential clinical events to generate
patient-level summaries, evidence-linked rationales, and predicted risk scores. We evaluated
TrajOnco on de-identiﬁed Truveta EHR data across 15 cancer types using matched case-control
cohorts, predicting risk of cancer diagnosis at 1 year. In zero-shot evaluation, TrajOnco achieved
AUROCs of 0.64–0.80, performing comparably to supervised machine learning in a lung cancer
benchmark while demonstrating better temporal reasoning than single-agent LLMs. The multi-agent
designalso enabled effective temporal reasoning with smaller-capacitymodels such as GPT-4.1-mini.
The groundedness of TrajOnco’s output was supported by human evaluation. Furthermore,
TrajOnco’s interpretable reasoning outputs can be aggregated to reveal population-level risk patterns
that align with established clinical knowledge. These ﬁndings highlight the potential of multi-agent
LLMs to execute interpretable temporal reasoning over longitudinal EHRs, advancing both scalable
multi-cancer early detection and clinical insight generation.
Early detection is an aspirational approach for signiﬁcantly reducing the
burdenofcancermorbidityandmortality1,2.Thereisanemerginginterestin
harnessing large-scale longitudinal electronic health record (EHR) data to
model multi-cancer risk3–5. Modeling this risk generally serves two primary
purposes: tailoring screening and surveillance for high-risk individuals, or
advancing a future cancer diagnosis for those already exhibiting subtle
clinical signals. EHR data contain detailed records of patient trajectories
capturing these clinical signals, such as diagnoses, laboratory tests, and
medications over time. For example, gradually worsening anemia and
repeated imaging for unexplained abdominal pain may precede the diag-nosisof certain cancers6,7.Identifying these evolvingclinical patterns offers a
potentialmodalitybuiltdirectlyintoroutineclinicalcaretoadvancethetime
of clinical diagnosis.
Depending on the time horizon before a cancer diagnosis and the true
disease status of the patient, EHR-based prediction problems can generally
be categorized into three distinct tasks. First, near-term diagnosis prediction
addresses the very short-term horizon (weeks to months) where a patient is
already exhibiting obvious clinical symptoms, aiming to predict an
imminent diagnosis8. Second, early detection (or advanced clinical diag-nosis) utilizes a moderate time horizon (1–3 years) to predict short-term
cancer risk based on early, subtle, or evolving clinical signals before full
symptomatic disease is recognized. Finally, long-term risk prediction targets
a longer time horizon (5+ years) to predict future cancer risk in patients
who currently do not have the disease, guiding tailored surveillance. These
settings represent increasing levels of difﬁculty as signals become weaker
and more temporally diffuse. Speciﬁcally for early detection, capturing these
subtle, accumulating signals across a patient’s trajectory requires robust
temporal reasoning over longitudinal EHR data1,2.
Prior studies detecting early cancer from EHRs have predominantly
relied on data from large national healthcare systems3,5. Multi-cancer early
detection with EHRs across diverse, multi-system environments remains
challenging. Existing approaches typically rely on supervised machine
learning (ML) models that require extensive feature engineering and
training data3,4,9. In addition, their outputs and interpretations, such as
hazard ratios or SHAP values10, offer limited insight into the complex
1Truveta Inc., Bellevue, WA, USA. 2University of Washington, Seattle, WA, USA. 3Fred Hutch Cancer Center, Seattle, WA, USA.
e-mail: zengsh@uw.edu
npj Digital Medicine
Article in Press
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

temporal patterns within patient histories that jointly shape the evolution of
cancer risk.
Large language models (LLMs) have emerged as a ﬂexible and gen-eralizable paradigm, offering evidence-driven reasoning with improved
interpretability. In oncology, prior applications have focused on short-context tasks such as cancer progression prediction, phenotype extraction,
and diagnosis generation from individual notes or reports8,11,12. However,
extending LLMs to early detection requires modeling temporal patterns and
interactions among diverse clinical factors over long patient trajectories,
which may span several years. Conventional single-agent LLMs struggle
with such long-contextreasoningdue to limitationssuch asthe “lost-in-the-middle” effect13, which may lead to the omission of evolving EHR signals.
Agent-based LLM systems have recently been proposed to decompose
complex reasoning into coordinated steps across multiple agents14, offering
a promising approach for temporal reasoning over long and heterogeneous
EHR data.
In this study, we introduce TrajOnco, a training-free multi-agent fra-meworkfor temporalreasoningoverlongitudinalEHRdatainmulti-cancer
early detection. We deﬁne multi-cancer early detection as the prediction of
short-term risk across multiple distinct cancer types within a shared mod-eling framework. TrajOnco addresses this setting in a zero-shot manner
using the same base model and architecture across cancers, with only
minimal prompt adaptation to specify the target cancer type. The TrajOnco
framework processes patient trajectories sequentially using a chain-of-agents (CoA) architecture15, augmented with a long-term memory (LTM)
module to retain a global context with critical cancer-related events.
Using de-identiﬁed structured EHR data encompassing multiple
healthcare systems from Truveta, we evaluated TrajOnco to predict cancer
risk across 15 cancer types. To focus on early detection and avoid overlap
with near-term diagnosis prediction, we imposed a 1-year gap between the
time of prediction and the diagnosis or index date (Fig. 1b), leveraging all
available EHR data prior to the time of prediction. In zero-shot settings,
TrajOnco achieved AUROCs ranging from 0.64 to 0.80 across cancers and
performed comparably to supervised ML models in a lung cancer bench-mark. Notably, its multi-agent design enables effective temporal reasoning
without relying on very large models. In addition to individual-level pre-dictions, TrajOnco identiﬁes key clinical events associated with cancer risk,
informing our understanding of the most common factors that portend a
future cancer diagnosis.
Results
Overview of TrajOnco
TrajOnco is a training-free multi-agent framework designed to model long
and heterogeneous longitudinal EHR data for multi-cancer early detection
(Fig. 1a). It builds on a chain-of-agents (CoA) architecture15, where patient
trajectories are converted into a uniﬁed, time-ordered XML representation
and partitioned into temporally coherent chunks, preserving rich infor-mation in an LLM-friendly format while avoiding costly task-speciﬁc fea-ture engineering and data cleaning. Sequential worker agents process these
chunks, extracting salient cancer-related events and updating a cumulative
summary with risk assessments (low, moderate, or high) and supporting
rationale. This decomposition reduces per-agent context length, mitigates
the “lost-in-the-middle” problem13, and enables progressive temporal rea-soning over long patient histories.
To prevent catastrophic forgetting of early but clinically important
events, TrajOnco maintains a structured long-term memory (LTM) that
stores deduplicated, time-stamped risk factors and key events identiﬁed by
worker agents, providing a global context across the patient trajectory. A
manager agent then synthesizes the ﬁnal cumulative unstructured worker
summary together with the structured LTM to generate a cancer-speciﬁc
risk estimate (integer between 1 and 10 as an ordinal risk-ranking score), an
evidence-based narrative justiﬁcation, and ﬁnal identiﬁed cancer-related
events. This design separates local signal extraction from global reasoning,
enabling the modeling of long-range temporal dependencies without
additional training. The framework generalizes across cancer types with
minimal prompt modiﬁcations (e.g., substituting lung cancer with liver
cancer), while its explicit memory and summaries support interpretable
patient-level evidence and aggregation of population-level insights (Fig. 1c).
Unless otherwise speciﬁed, GPT-4.1-mini was used as the base model
for both worker and manager agents due to its favorable balance of per-formance, latency, and cost. The context length of each XML chunk was set
as 16k tokens.
a
b
c
Fig. 1 | TrajOnco framework and study design. a TrajOnco uses sequential worker
agents, long-term memory, and a manager agent to process longitudinal EHR and
produce predicted risk with a patient-level summary. b In this early detection task,
EHR data from the startof records to the prediction time were used to predict the risk
of cancer diagnosis at 1 year. Two cancer diagnosis codes within 2 months were used
to deﬁne the time of cancer diagnosis. c Patient-level summaries can be aggregated to
generate population-level insights.
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 3 -->

Zero-shot cancer-speciﬁc prediction across 15 cancers
We evaluated TrajOnco on Truveta data. Truveta data comprise de-identiﬁed EHRs from over 30 US health systems, covering more than 120
million patients across 900 hospitals and 20,000clinics. Using these data, we
identiﬁed cohorts for 15 cancer types, including liver, lung, prostate, breast,
bladder, cervical, esophageal, endometrial, gastric, ovarian, pancreatic,
colorectal cancers, leukemia, multiple myeloma, and lymphoma, based on
clinician-curated diagnosis codes (Supplementary Section 1). These repre-sent major solid and hematologic malignancies commonly studied in early
detection research3,9. Incident cancer was deﬁned based on two diagnosis
codes within a 2-month interval after a 6-month cancer-free washout per-iod. The date of the ﬁrst diagnosis code in the ﬁrst qualifying pair was
deﬁned as the cancer diagnosis date16,17. The 6-month cancer-free washout
period was used to exclude prevalent cases17. The prediction task uses
structured EHR data from the start of records to 1 year prior to diagnosis (or
a randomly assigned index date for controls) to predict risk of cancer
diagnosis at 1 year (Fig. 1b).
For each cancer type, we constructed an event-enriched case-control
test set comprising 500 randomly sampled cases and 500 controls matched
1:1 by sex and 10-year age group. This balanced design was chosen speci-ﬁcally to estimate discrimination efﬁciently, with AUROC as the main
metric. AUROC’s invariance to class imbalance ensures that estimates from
the 1:1 matched case-control sample remain unbiased for discrimination
across all prevalence levels18. Other performance metrics under the case-control ratio up to 1:10 were reported in Supplementary Section 2.6. The
moderate sample size was determined to balance the variance in perfor-mance estimates and the inference costs. For TrajOnco, worker and man-ager agent prompts were kept consistent across cancer types, with only the
cancer type modiﬁed, ensuring comparable model behavior (Supplemen-tary Section 3).
TrajOnco’s case-control discrimination varied across the 15 cancer
types (AUROC 0.64–0.80; Fig. 2a). Performance was highest for liver and
lung cancers and lowest for colorectal cancer, while most other solid and
hematologic malignancies demonstrated comparable discrimination with
AUROCs above 0.70. This indicates that the framework generalizes across
diverse cancer types, albeit with cancer-speciﬁc variations in predictive
accuracy.
Benchmarking TrajOnco against baselines
To benchmark TrajOnco’s performance, we compared TrajOnco with
logistic regression (LR), k-nearest neighbors (KNN), XGBoost19, a temporal
deep learning model (RETAIN20), and a single-agent baseline. We used an
age- and sex-matched lung cancer cohort of 500 random cases and 500
controlsasalungcancerbenchmark.ForsupervisedMLmodels,wederived
summary feature vectors from longitudinal EHR data, retaining features
with at least 1% frequency (1253 features) following prior work21. For
RETAIN, we derived longitudinal feature vectors at a yearly interval. The
single-agent baseline used the same base LLM, the same XML input
representation, and the same ﬁnal risk output format as TrajOnco, but
processed the entire available input in one pass. Supervised models were
trained and validated on a separate dataset of 21,308 cases and 20,863
controls using an 8:2 split, while LLM-based methods remained zero-shot
prediction.
Onthisbenchmarkingcohort,TrajOncoachievedanAUROCof0.794
(95% CI, 0.768–0.822) and AUPRC of 0.811 (95% CI, 0.776–0.841), out-performing the single-agent baseline (AUROC = 0.765, AUPRC = 0.786)
and exceeding the performance of logistic regression, KNN, and RETAIN,
while performing similarly to XGBoost (AUROC = 0.788, AUPRC = 0.815)
(Fig.2b,c).Similarcomparativeperformancewasalsoobserved in ﬁveother
cancer types (Fig. S7 and Supplementary Section 2.8). These results indicate
that TrajOnco, despite not being trained speciﬁcally for cancer prediction,
achieves performance comparable to trained gradient boosting and tem-poral models and markedly surpasses conventional linear and distance-based approaches for cancer early detection.
To quantify the contribution of the LTM module, we ablated LTM on
the lung cancer benchmark, so the manager agent conditions only on the
ﬁnal worker summary. Removing LTM reduced AUROC from 0.794 to
0.780 and AUPRC from 0.811 to 0.798 (Fig. 2b, c), conﬁrming that LTM
improves performance by retaining a structured global context of early but
clinically important events.
Sensitivity analyses of TrajOnco
To evaluate the scalability and efﬁciency of TrajOnco, we conducted sen-sitivity analyses examining (1) base model selection, (2) patient trajectory
length, and (3) the tradeoff between latency and context detail.
Forbasemodelselection,wereplacedthedefaultbasemodel(GPT-4.1-mini) with alternative GPT models, including GPT-4o, GPT-4.1-nano,
GPT-4.1, GPT-5-nano, GPT-5-mini, and GPT-5. For reasoning models, we
Fig. 2 | Zero-shot prediction performance of
TrajOnco. a Area under receiver operating char-acteristic (AUROC) of cancer-speciﬁc prediction on
each cancer type; b ROC curves and c precision-recall curves for different methods on the lung
cancer benchmark.
c
a
b
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 4 -->

used a medium reasoning effort setting. All models were evaluated within
the identical TrajOnco multi-agent framework on the lung cancer bench-mark. We observed that more advanced reasoning models (e.g., GPT-5) did
not substantially outperform smaller models such as GPT-4.1-mini
(Fig. 3a). We hypothesize that this is because the TrajOnco architecture
decomposes complex EHR understanding into smaller, well-deﬁned sub-tasks with structured inter-agent communication and summarization. This
design reduces the need for complex global reasoning within a single model
invocation, thereby diminishing the performance advantage typically
associated with larger reasoning models on complex tasks. Within each
model family, larger models generally achieved improved predictive per-formance, but at the expense of higher computational cost and increased
latency (Fig. 3a). Overall, GPT-4.1-mini provided the most favorable bal-ance between runtime, cost, and predictive performance, and was therefore
selected as the default base model.
To assess the impact of patient trajectory length, i.e., how far back in a
patient’s history TrajOnco uses for prediction, we conducted experiments
on the lung cancer benchmark using left-truncated EHRs with varying
maximum token limits, simulating scenarios where only partial historical
data are available. Speciﬁcally, we truncated the input EHR XML to retain
only the most recent 2k to 256k tokens before prediction. Increasing the
trajectory length from 2k to 256k tokens extended the average history from
0.5 to 5.7 years and improved AUROC from 0.614 to 0.789 on the same
benchmark (Fig. 3b). These results indicate that longer patient trajectories
consistently improve predictive performance, suggesting that richer long-itudinal clinical information provides stronger signals for cancer risk
assessment. Overall, the ﬁndings demonstrate that TrajOnco beneﬁts from
extended patient records when available, supporting its scalability and
applicability to comprehensive real-world EHR data.
For patients with very long EHRs, the number of sequential worker
agents increases proportionally, resulting in high latency due to the inher-ently sequential design of the framework. To mitigate this limitation, we
evaluated a two-stage architecture (Fig. S1). In this variant, each EHR chunk
was ﬁrst processed independently by a preprocessor agent in parallel. The
preprocessor extracted informative events, which were then concatenated
into a shorter, structured XML representation for downstream consump-tion by the TrajOncopipeline. Thisdesignreduces the number of sequential
worker agents and converts part of the workﬂow from sequential to parallel
execution. The two-stage approach reduced average latency by 33% relative
to the one-stage model (32.3 vs. 48.5 s), with larger gains in patients with
very long EHRs (Fig. 3d). Theoretical complexity analysis was provided in
Supplementary Section 2.1. Predictive performance was largely preserved
(AUROC, 0.78 vs. 0.79). However, compared with the original TrajOnco
framework, the two-stage model produced less detailed summaries and
weaker clinical reasoning (Fig. 3c), likely because parallel preprocessors
operated without global context, resulting in less complete information
extraction and a more abstract XML representation of the EHR. These
ﬁndings indicate that parallel preprocessing in the two-stage model
improves efﬁciency for very long EHRs, but may reduce summary ﬁdelity
and reasoning quality, highlighting a trade-off between latency and context
detail.
TrajOnco generates high-quality patient-level summaries
Beyond producing a ﬁnal risk score, TrajOnco’s sequential worker agents
maintain an evolving summary over time, while the manager agent gen-erates a ﬁnal structured patient-level summary for each individual. These
summaries provide a condensed view of the patient trajectory, enhancing
interpretability. We evaluated the groundedness and reasoning quality of
thesesummariesthrough:(1)humanevaluationassessingthegroundedness
ofthesummary,and(2)comparisonofreasoningqualitywithasingle-agent
baseline using an LLM-as-a-judge framework22. Speciﬁcally, the human
evaluation was designed to assess the groundedness of TrajOnco’s extracted
events in the ﬁnal summaries, i.e., whether each reported event is faithfully
supportedbythe EHRrather than hallucinated ortemporallymisattributed,
a
c
d
b
Fig. 3 | Sensitivity analyses on the scalability and efﬁciency of TrajOnco.
a AUROC and median runtime of TrajOnco on the lung cancer benchmark using
different base models. The radius of each point is proportional to the API price of the
input token of the model. The pink dashed line represents the Pareto front. Among
these base models, GPT-4.1-mini achieved a balance between performance, latency,
and cost. b Improved predictive performance when expanding the maximum length
of left-truncated patient trajectory. c LLM-as-a-judge comparison between one-stage TrajOnco and two-stage TrajOnco. The one-stage model had better clinical
reasoning, completeness of detail, and temporal reasoning than the two-stage model.
d The two-stage model achieved lower latency especially for very long EHR
sequences.
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 5 -->

while the LLM-as-a-judge evaluation assessed the reasoning quality, i.e.,
whether the reasoning that derives the risk estimation from the events is
coherent and clinically relevant. These two evaluations are complementary
by design.
To assess the groundedness of TrajOnco-generated summaries, we
conducted a human evaluation with two independent annotators (a PhD
candidate in biomedical informatics and a medical doctor). Annotators
assessed whether each identiﬁed cancer-related event accurately reﬂected
the corresponding EHR evidence, labeling events as correct or inaccurate.
We randomly sampled 30 patients from 15 cancer case-control test sets,
yielding 113 events. Error modes were then summarized from the inaccu-rate events. Disagreements between annotators were resolved through
discussion. Cohen’s kappa was 0.72, indicating substantial inter-annotator
agreement. Of the 113 evaluated events, 102 (90.27%) were annotated as
correct. The remaining errors were primarily attributable to temporal
inaccuracies (n = 5) and interpretive inaccuracies (n = 6). Temporal errors
typically occurred when TrajOnco identiﬁed an event as “new” even though
it had been documented previously. Interpretive errors were mainly due to
minor hallucinations or overly assertive inferences, such as adding unsup-ported qualiﬁers (e.g., referring to a “fasting glucose test” whenfasting status
was not documented in the original EHR) or failing to preserve clinical
uncertainty.Insomecases,thesystemdescribedﬁndingssuchas“suggestive
of disease progression” or “signiﬁcantly elevating liver cancerrisk” although
the available evidence could also have been consistent with alternative
explanations, such as nonspeciﬁc abnormalities or a benign lesion. Overall,
these inaccuracies were infrequent and did not materially compromise the
clinical validity or usefulness of the patient summaries.
TrajOnco was designed to enhance temporal reasoning over long-itudinalEHR through its CoA and LTM architecture.To assesswhetherthis
design improves the summary’s reasoning quality beyond event ground-edness, we conducted a pairwise LLM-as-a-judge evaluation22 comparing
TrajOnco with a single-agent LLM baseline on the lung cancer case cohort.
By default, the ground truth diagnosis was supplied to the judge as a
reference signal to anchor the relative pairwise comparison, analogous to
providing a reference answer in pairwise judging23. Sensitivity analyses
further re-ran the judge with the original EHR as the reference signal and
without any reference signal (Supplementary Section 2.10). Evaluations
were performed using GPT-5 as the judge model, conﬁgured with high
reasoning effort. We deﬁned ﬁve prespeciﬁed evaluation dimensions: (1)
Clarity & Actionability, (2) Clinical Correctness, (3) Clinical Reasoning, (4)
Completeness & Detail, and (5) Temporal Reasoning. To mitigate the
position bias from the order of two candidates24, we report the average win/
tie/loss rates over two runs with different candidate orders.
Across all ﬁve dimensions, TrajOnco achieved more wins than losses
compared to the single-agent model (Fig. 4a), with the largest advantage in
temporal reasoning (68% wins vs. 23% losses). It also outperformed in
completenessanddetail(64%vs.33%) and clinicalreasoning(54%vs.43%),
indicating more comprehensive and better-integrated summaries. Similar
advantageswerealsoobservedinsensitivityanalyseswithdifferentreference
signals (Fig. S10). Notably, this advantage increased with longer EHRs
(Fig. 4b), suggesting that the multi-agent design and memory mechanisms
are particularly effective for long and complex patient trajectories.
Case study illustrating TrajOnco’s dynamic modeling
To illustratethe dynamic nature of TrajOnco’s risk assessment, we present a
longitudinal case study tracking a single patient’s clinical trajectory from
2012 to 2020 (Fig. 5). As worker agents process temporal EHR chunks, they
extract key events into LTM and continuously update risk. For example,
active smoking in 2012 was recognized and increased the risk to moderate,
while the emergence of multiple lung nodules in 2016, combined with prior
smoking history and COPD, escalated the risk to high. This demonstrates
how TrajOnco’s sequential agents conduct clinical reasoning by synthe-sizing historical context with emerging events to dynamically update
patient-level risk.
TrajOnco generates population-level insights in cancer risk
Each patient-levelsummary contains the cancer-related events identiﬁed by
TrajOnco, enabling aggregation into population-level insights for the can-cer. In this section, (1) we use lung cancer as a case study to characterize the
thematic EHR signals across modalities underlying TrajOnco’s risk esti-mates for this cancer type, and (2) we summarize the top ﬁve themes
identiﬁed across all 15 cancer types together with the cross-cancer patterns
derived fromthese summaries.IntheSupplementarySection2.3,we further
analyze shared temporal patterns in predicted risk trajectories and the
reasons for risk transitions derived from worker agents’ outputs. These
analyses illustrate TrajOnco’s utility not only as a predictive model but also
as a framework for generating interpretable population-level insights from
longitudinal EHR data.
We ﬁrst use lung cancer as an example to illustrate how the cancer-related events in the ﬁnal summaries can be aggregated for population-level
interpretation. Speciﬁcally, we applied an event-level topic modeling
approach similar to TopicGPT25 to uncover common themes within these
cancer-related events. In lung cancer, the events identiﬁed by TrajOnco
form distinct, clinically interpretable clusters (Fig. 6a), with the dominant
themes (Fig. 6b) reﬂecting established risk factors, comorbidities, and early
symptoms across various event categories, including advanced age26,
smoking exposure, COPD27, respiratory symptoms like shortness of breath
and chronic cough28, lung nodules29, and laboratory abnormalities like
anemia30. TrajOnco also captured signals associated with benign or stable
trajectories,suchasnormalimagingandseriallynormallaboratoryﬁndings,
a
b
Fig. 4 | LLM-as-a-judge evaluation of TrajOnco versus a single-agent baseline.
a Pairwise comparison across ﬁve dimensions using GPT-5 with high reasoning
effort as the judge. Bars show the proportions of TrajOnco wins (blue), ties (gray),
and single-agent wins (green). TrajOnco outperforms the baseline across all
dimensions, with the largest advantage in Temporal Reasoning (68% wins vs. 23%
losses). b TrajOnco win rate by EHR length (input tokens; log scale) for selected
dimensions. Solid lines indicate smoothed win rates and shaded areas indicate
conﬁdence intervals. Each scattered point represents the average win rate over two
runs with different candidate orders. For each run, “win" assigns a score of 1.0, “tie"
assigns a score of 0.5, and “loss" assigns a score of 0.0.
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 6 -->

indicating that its predictions integrate both positive and negative evidence.
These patterns not only illustrate that the aggregation of TrajOnco’s output
summaries recovers known clinical associations but also show how Tra-jOnco integrates these multidimensional clinical signals into interpretable
estimates of lung cancer risk.
Extending the topic modeling analysis to the patient leveland across all
15 cancer types showed that TrajOnco can generate interpretable, data-driven insights across diseases, characterizing cross-cancer relationships
(Fig. 7). Using each patient’s full set of identiﬁed cancer-related events as a
patient summary, the patient-level UMAP analysis31 revealed that patients
with the same cancer type tend to occupy nearby regions of the latent space,
indicating that TrajOnco captures meaningful within-cancer signal struc-ture rather than diffuse, nonspeciﬁc comorbidity patterns (Fig. 7a). Con-sistent with this, the similarity matrix showed greater thematic resemblance
withinmajorcancergroupings,includinggastrointestinal,hematologic,and
genitourinary cancers, while still preserving disease-speciﬁc proﬁles
(Fig. 7b). The prevalence analysis further clariﬁed the dominant signals
underlying each cancer risk and cross-cancer relationships, consistent with
clinical knowledge. For instance, colorectal cancer was characterized by
metabolic factors32,33 and iron-deﬁciency anemia34 (Fig. 7c). From these
prevalent themes, common themes among cancer types can be derived.
Examples of these derived cross-cancer relationships include that gastro-intestinal cancers were linked by metabolic and nutrition-related themes35,
hematologic malignancies were linked by cytopenia- and anemia-related
symptoms36, and lung and bladder cancer shared smoking-associated
signals37. Obesity-related and broader metabolic themes recurred across
multiple cancers. These results highlight TrajOnco’s utility not only for
prediction, but also for generating population-level insight into shared and
cancer-speciﬁc themes from longitudinal EHR data.
Discussion
In this study, we developed TrajOnco, a training-free multi-agent frame-work for 1-year multi-cancer early detection from longitudinal structured
EHR data. Across 15 cancer types, TrajOnco showed variable discrimina-tion in a zero-shot setting, with AUROCs ranging from 0.64 to 0.80, and the
majorityofthemexceeding0.70.Itachievedperformanceonthelungcancer
benchmark comparable to that of a supervised XGBoost model, despite
requiring no task-speciﬁc training. Beyond risk estimation, the framework
generated patient-level summaries linked to temporally ordered clinical
evidence and recovered clinically coherent population-level themes across
cancers, suggesting TrajOnco’s potential in both prediction and inter-pretation from routine EHR data.
The main technical contribution of TrajOnco is a zero-shot, multi-agent framework that combines temporal decomposition with explicit
memory to enable interpretable and generalizable modeling of long patient
trajectories. By converting multimodal EHR data into a uniﬁed, LLM-friendly XML representation and organizing it into temporally coherent
chunks, TrajOnco avoids extensive feature engineering, which is costly and
difﬁcult to generalize. Its CoA design, coupled with LTM, separates local
signal extraction from global synthesis, allowing the model to capture
complex temporal dependencies that are difﬁcult for single-agent LLMs due
to long-context limitations such as the “lost-in-the-middle” effect13.
TrajOnco builds on the CoA paradigm15, and our methodological
contribution lies in adapting and extending it for temporal reasoning over
longitudinal EHR data, which prior CoA work has not addressed. First, to
Date: Oct 2012
Tobacco user observation recorded, 
conﬁrming ongoing active smoking
Date: Apr 2016
Multiple nodules of lung documented; COPD listed as mild; 
oxygen saturation 96%. Multiple pulmonary nodules in a smoker 
are a signiﬁcant ﬁnding requiring malignancy risk stratiﬁcation 
(size/morphology not provided); autoimmune disease (GPA/RA) 
may also cause inﬂammatory nodules.
Fig. 5 | Dynamic short-term risk prediction and event aggregation by TrajOnco
worker agents. The top panel displays the patient’s raw EHR data, encompassing
observations, medications, lab results, and conditions from 2012 to 2020. Different
temporal chunks processed sequentially by the worker agents are distinguished by
alternating background colors. The bottom panel shows TrajOnco’s continuously
updated short-term risk prediction corresponding to the timeline. Key clinical
insights synthesized by the agents and stored as events in LTM are explicitly marked
with diamond symbols along the risk trajectory. Two critical updates are highlighted:
(1) In October 2012, an observation conﬁrming ongoing active smoking shifts the
baseline risk. (2) In April 2016, the discovery of multiple pulmonary nodules and
mild COPD triggers a risk escalation to high, with the system’s memory speciﬁcally
noting the need for malignancy risk stratiﬁcation in a smoker, while remaining
robust to alternative inﬂammatory etiologies such as autoimmune disease.
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 7 -->

our knowledge, TrajOnco is the ﬁrst to apply CoA to longitudinal EHR
modeling and speciﬁcally to multi-cancer early detection, where the input is
heterogeneous and irregularly time-stamped. Second, in place of ﬁxed-token chunking, we introduce a time-aware chunking strategy that pre-serves timestamp completeness and temporal ordering. Third, we add a
structured LTM module that addresses a failure mode speciﬁc to long
clinicaltrajectories,thegraduallossorover-abstractionofearlybutclinically
critical events through successive summarization. This demonstrates the
promise for more sophisticated agent-memory collaboration for patient
trajectory modeling. Fourth, beyond prediction, TrajOnco yields evidence-linked, temporally ordered patient summaries and extracted clinical events
that support both individual-level interpretation and aggregation into
population-level insights, an interpretability angle absent from generic CoA
applications.
Compared to conventional EHR ML models that require task-speciﬁc
training21,38, EHR foundation models with limited interpretability5,39,40, and
prior single-agent LLM approaches that struggle with long-context
reasoning41–43, TrajOnco explicitly structures temporal reasoning and
embeds interpretability directly into the inference process through
evidence-linked summaries and extracted clinical events. Its zero-shot for-mulation further enables generalization across cancer types through mini-mal prompt adaptation. With similar prompt adaptation, TrajOnco has the
potential to be extended to other clinical prediction tasks.
From a clinical perspective, TrajOnco lies in the area of multi-cancer
earlydetection,wherelongitudinalhistory,riskfactors,earlysymptoms,and
a
b
Fig. 6 | Thematic patterns of lung cancer-related events identiﬁed by TrajOnco
among case patients. a UMAP projection of cancer-related events output by Tra-jOnco, demonstrating coherent clustering of events into clinically interpretable
themes across demographic factors, comorbid diagnoses, health behaviors, labora-tory ﬁndings, medications, procedures, radiology, symptoms, and vital signs.
b Distribution of the most frequently identiﬁed events within each category, high-lighting dominant population-level signals such as smoking exposure. Note that the
counts were the mentions of all identiﬁed events within each category, which can be
more than one for each patient.
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 8 -->

physiologicchangesmayjointlyindicateshort-termcancerrisk.Thissetting
is clinically relevant because it could support earlier diagnosis and more
timely screening2. Prior EHR-based approaches have shown promise in
multi-cancer early detection3,9, but have often required supervised training
and offered limited interpretability. In contrast, TrajOnco harnesses LLMs
to demonstrate consistent zero-shot performance on Truveta data spanning
more than 30 US healthcare systems and produces rich thematic inter-pretation from the summaries consistent with clinical knowledge.
We used an event-enriched case-control design to focus on case-control discrimination and comparative evaluation, a study design aligned
with conventional ML practices and similar predictive studies14,44. AUROC
was selected as the primary metric because it is invariant to class
imbalance18, making it suitable for assessing discrimination under the
matched case-control design. To make this explicit, we re-evaluated Tra-jOnco across case-control ratios of 1:1, 1:2, 1:5, and 1:10 (prevalence 50% to
9%) for all 15 cancer types, matched on sex and 10-year age group (Fig. S6
and Supplementary Section 2.6). AUROC, sensitivity, and speciﬁcity were
essentially unchanged across all ratios, while AUPRC, PPV, and F1 declined
and NPV rose as prevalence fell, consistent with expectation. In a com-plementary unmatched lung cancer cohort with a 1:250 case-to-control
ratio approximating the cumulative incidence in the database, TrajOnco
achieved a higher AUROC of 0.871 (95% CI, 0.855–0.885), likely reﬂecting
age as a major predictor. We emphasize that prevalence-dependent
deployment metrics cannot be directly inferred from the matched design,
a
c
b
Gastrointestinal
Hematologic
Genitourinary
Respiratory
Breast
Gynecologic
Fig. 7 | Cancer-speciﬁc themes and relationships derived from patient summa-ries. a UMAP of patient summaries colored by cancer type, showing that patients
with the same cancer tend to cluster together. b Heatmap of median cosine similarity
between patients from pairwise cancer types, highlighting higher within-cancer
similarity and relationships among related cancers. c Top prevalent themes identi-ﬁed for each cancer type from patient summaries.
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 9 -->

and future cohort studies are needed to assess real-world screening
performance.
TrajOnco demonstrated variable performance across the evaluated
cancer types, with the strongest performance observed in liver cancer and
morechallengingresultsincolorectalcancer,aligningwithpriorstudies3,4.It
remains unclear exactly why this variability exists. It is possible that some
cancers inherently lack detectable clinical signals in structured EHR data
more than 1 year prior to diagnosis, often presenting instead with non-speciﬁc symptoms closer to diagnosis45. To analyze whether this was the
case,weperformed sensitivityanalysesusingtimegapsof0.5,1,2,3,4,and5
years (Supplementary Section 2.4). Performance generally improved as the
time gap decreased, suggesting the presence of stronger predictive signals
nearer to diagnosis (Fig. S4). However, these gains were not uniform across
cancer types, supporting variable cancer signal evolutions. For example,
performance for liver and lung cancer appeared to saturate at a 1-year gap,
whereas colorectal cancer showed substantially better performance at 0.5
years than at 1 year.
TrajOnco demonstrates favorable scaling properties in base model size
and patient trajectory length. First, the CoA with LTM design decomposes a
complex longitudinal reasoning task into simpler sequential subtasks,
enabling effective temporal reasoning even with smaller models such as
GPT-4.1-mini, with only a modest performance gap relative to larger and
more expensive models such as GPT-5. With recent open-source models
(e.g., GPT-OSS-20B) exceeding proprietary small models (e.g., GPT-4.1-mini) in medical capabilities46,47, this givesus conﬁdence that TrajOnco may
transfer to small open-source models suitable for privacy-sensitive clinical
deployment. Second, performance improved as more historical patient
trajectories were retained, suggesting that TrajOnco can effectively leverage
richer longitudinal EHR context. In addition, TrajOnco’s output quality
advantage over a single-agent baseline increased with longer patient tra-jectories, further supporting its strength in long-horizon temporal
reasoning.
Limitations exist. First, outcomes were deﬁned algorithmically based
on diagnosis codes rather than registry-linked conﬁrmation, which may
introduce some endpoint misclassiﬁcation. Although the algorithm’s high
speciﬁcity (>98%)17 suggests that non-cases are rarely mislabeled as cases,
some algorithm-deﬁned cases may not represent true incident cancers. An
LLM-based post-index check of 1500 sampled cases yielded an overall PPV
of 89.1% (Table S3 and Supplementary Section 2.7), providing supporting
evidence for the validity of the algorithm-deﬁned phenotype. However, this
check is a scalable proxy rather than a deﬁnitive validation. Deﬁnitive
conﬁrmation would require registry linkage or expert review of richer
clinical documentation, such as pathology reports, which were not available
in the dataset. Second, this study used only structured data and did not
incorporate potentially informative unstructured data elements, such as
clinical notes and imaging reports. As a generalizable framework, TrajOnco
could incorporate these data into its XML representation, potentially
improving performance through richer input. In addition, our evaluation
reliedonanevent-enrichedcase-controldesignthatfocusedoncase-control
discrimination and comparative evaluation. Future prospective cohort
studies conducted at real-world cancer incidence are needed to establish
clinical utility and inform screening thresholds. Furthermore, the perfor-mance may partly reﬂect healthcare utilization intensity rather than cancer-speciﬁc signals. To assess this, we used visit frequency as a proxy for
healthcare utilization intensity. We stratiﬁed all 15 cancer cohorts into
quartiles of 5-year visit frequency and computed AUROC within each
quartile (Supplementary Section 2.5 and Table S2). Discrimination
remainedstrongacrossmoderate-to-highutilizationquartilesandtendedto
be moderately lower in the sparsest-record quartile. However, residual
differencesinutilizationbetweencasesandcontrolsmaypersistwithinthese
strata. Greater utilization among cases could increase the volume of avail-able clinical documentation and, consequently, opportunities to capture
disease-related signals. Thus, although stratiﬁed analyses suggest that uti-lization intensity alone does not explain model performance, we could not
fully quantify or disentangle its contribution. Finally, while the human
evaluation established event groundedness across 15 cancer types, a larger
expert review on both groundedness and reasoning quality would further
strengthen the understanding of TrajOnco’s behavior and clinical char-acterization, and is an important direction for future work.
Broadly, our ﬁndings suggest that CoA reasoning with LTM con-stitutes an interpretable and generalizable framework for modeling long-term patient trajectories. Integrating tool use or agent skills48 and specialized
subagents for distinct modalities, such as lab values, may enable more
ﬂexible and complete reasoning across heterogeneous data streams.
Emerging medical agent frameworks14,49,50 suggest a direction in which
multiple agents with complementary expertise jointly deliberate over
complex cases. TrajOnco’s temporal reasoning could provide longitudinal
enrichment to such often cross-sectional multi-agent designs, thereby
paving the way for more dynamic and adaptive clinical problem-solving
across various long-horizon tasks.
Methods
TrajOnco is a zero-shot multi-agent system that predicts multi-cancer risks
using patient trajectory data. For each patient, TrajOnco converts long-itudinaldatainto a structured XML format, splits it into time-aware chunks,
conducts temporal reasoning over sequential chunks, and outputs a pre-diction including the risk evolution summary, identiﬁed cancer-related
events, risk assessment, and the rationale behind the assessment. We pro-vide further details on the data source, workﬂow, evaluation, and analyses of
TrajOnco below. This study used only deidentiﬁed patient records and
therefore did not require institutional review board approval or patient
consent in accordance with the Common Rule. Deidentiﬁcation is attested
to through expert determination in accordance with the Health Insurance
Portability and Accountability Act Privacy Rule.
Data source and cohort construction
We utilized Truveta Data, which consists of de-identiﬁed EHR data from
over30healthcaresystemsintheU.S.WeusedTruvetaStudiotoidentifythe
case and control population of 15 cancer types using clinician-cured diag-nosis codes, including SNOMED CT, ICD-9-CM, and ICD-10-CM. We
used an existing phenotyping algorithm to deﬁne new-onset cancer, which
was based on observation of two diagnosis codes associated with the cancer
of interest within 2 months of each other, with a cancer-free washout period
of 6 months16,17. The ﬁrst record in the ﬁrst qualifying pair was used as the
index date for the cases. For controls, we randomly sampled an index date
among all available visit dates, and age/sex matched to the cases in a 1:1
manner, with the ratio alignedwith previous studies51,52. The prediction task
in this study was predicting the risk of cancer at 1 year. We used all long-itudinal EHR from the start of the records to 1 year before the index date as
the input. Patients with fewer than 2 visits in the input EHR were excluded
during the sampling procedure. The EHR was structured data, including
timestamped conditions, observations, lab results, medications, and pro-cedures, as well as demographics including birth date, sex, ethnicity,
and race.
Problem formulation
We consider a patienttrajectory as a longitudinal,multimodal sequence of n
observations from the EHR, denoted as X ¼ fxi; mi; tign
i¼1. Each tuple
consists of a timestamp ti, a data modality mi (e.g., condition, lab result), and
the corresponding event data xi within the modality. A prediction task T is
deﬁned as a mapping f : X ! y, where y is the label of a task-speciﬁc
outcome that occurs after the ﬁnal observation time tn. TrajOnco is a gen-eralizable framework that addresses task T with minimal task-speciﬁc data
preprocessing and without model training.
For the cancer early detection task, X is the input longitudinal EHR
prior to 1 year before the index date, and the task is to predict whether the
patient will be diagnosed with that speciﬁc cancer at 1 year (y = 1 for cases,
y = 0 for controls).
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 10 -->

Data preprocessing
Reasoning over structured tabular data is challenging for LLMs53. Motivated
by the proven ability of LLMs to comprehend structured, tag-based data54
and inspired by similar practice on EHR data41, we converted the patient
trajectory X into a nested XML structure. The root contains patient
demographics, followed by a sequence of timestamped events. This
approach yields a clean, well-structured representation of patient trajectory
for TrajOnco, preserving the data richness in text format while making it
LLM-friendly.
However, long XML inputs pose computational and reasoning chal-lenges for LLMs. Despite the large context windows in recent LLMs, per-formancedegradessigniﬁcantlywithlongercontextsduetothe“lost-in-the-middle” phenomenon, where models fail to process information from the
middle sections effectively13.
To address this limitation, we followed the CoA approach15 which
splits the context into chunks and uses multi-agent communication to
ensure sequential information aggregation and temporal reasoning (see
Section “Chain-of-agents (CoA)”). Instead of hard chunking based on a
ﬁxed chunk size, we designed a time-aware chunking strategy that avoids
losing timestamp information during chunking. We partitioned the XML
EHR input into chunks of maximum l tokens while preserving temporal
ordering and timestamp completeness. Speciﬁcally, we split XML input into
short segmentsby timestamp, which were aggregated into chunks under the
token limit l. When a single timestamp’s records exceed l tokens, we split
them further while maintaining the original timestamp for each resulting
chunk. This dynamic process converted the full XML input X into a tem-porally coherent series of C chunks {c1, c2. . . , cC}, guaranteeing that all
information within any given chunk is coherent in time. Note that the
number of chunks C may vary by patient.
Chain-of-agents (CoA)
We adapted the CoA algorithm15 to reason over the chunked longitudinal
EHR data. The vanilla CoA consists of two stages involving a chain of
worker agents to conduct temporal reasoning chunk-by-chunk and a
manageragent for the ﬁnal prediction. This zero-shot approach depends on
task-speciﬁc prompts rather than disease-speciﬁc feature engineering or
additional training. It is well-suited to multi-cancer prediction because the
same prompt template can be reused across cancer types by modifying only
the disease name, providing a ﬂexible and easily transferable framework.
In stage one, a series of worker agents Wi sequentially process each
chunk ci. Each worker agent takes the current chunk ci, a task-speciﬁc
instruction IW, and the summary message Si−1 from the preceding agent as
input. Its function is to extract salient task-related information from ci,
analyze temporal patterns in relation to the aggregated summary, and
produce an updated summary message Si, which includes a running nar-rativeof the patienthistory, an estimated cancer risk level(low, moderate, or
high), and a rationale for that assessment. This sequential process allows for
the progressive task-related information aggregation across the entire
longitudinal EHR. The operation of each worker agent is deﬁned as:
Si ¼ Wi IW; Si1; ci


ð1Þ
Instagetwo,amanageragentMreceivestheﬁnalsummarymessageSC
from the last workeragent WC along with a task-speciﬁc instruction IM. The
manager agent’s role is to synthesize the comprehensive information con-tained in SC to produce the ﬁnal output O, comprising a patient-level nar-rative, a 1-year cancer risk score from 1 to 10 with supporting rationale, and
the ﬁnal set of cancer-related events identiﬁed across the record. This is
formulated as:
O ¼ M IM; SC


ð2Þ
The CoA framework transforms a long-context reasoning problem
into a structured agent communication chain, with each agent assigned a
shorter context, thereby improving the reasoning quality and mitigating the
LLM’s “lost-in-the-middle” phenomenon common in long-context
reasoning15. Both stages of CoA support multi-cancer prediction through
a shared prompting framework in which only the target cancer type spe-ciﬁed in IW and IM is changed.
TrajOnco architecture
In our experiments, we found that a direct application of the vanilla CoA
framework to longitudinal EHR data can lead to gradual loss or over-abstraction of critical task-related information over long sequences. In other
words, early clinical events may be vital for accurate prediction but may be
“forgotten” by the ﬁnal summary message SC. To mitigate this, we intro-duced a structured long-term memory (LTM) module denoted by M,
which stores task-related events and timestamps throughout the patient
trajectory. CoA with LTM formulated the architecture of TrajOnco.
LTM is populated during stage one, where each worker agent further
extracts new clinical events or risk factors that are potentially task-related,
and stores their contents and timestamps as entries Ei in M. To prevent
overwhelminglyredundant entriescaused byEHR“copy-forwarding” 43, we
employed a deduplication mechanism: each agent’s prompt is augmented
with the last k events from M and is instructed to only store new, unrec-orded information. In stage two, the manager agent’s decision-making is
augmented by the global context in M, conditioning its output on both the
ﬁnalsummarymessageSCandtheentirememoryM.TrajOnco’soperation
is thus redeﬁned as:
Si; Ei ¼ Wi IW; Si1; ci; M½k :


ð3Þ
M M  Ei
ð4Þ
O ¼ MðIM; SC; MÞ
ð5Þ
where M½k : denotes the last k events in M, and ⊕means con-catenation. The LTM module servestwoprimaryfunctions: (1) it constructs
a distilled clinical timeline, effectively reducing the noise inherent in raw
EHR, and (2) it provides the manager agent with a structured global context
complementary to the unstructured worker agents’ summary, enabling
more robust reasoning across the entire patient history.
Crucially, the extraction heuristic for populating LTM is intentionally
inclusive. We instruct the worker agents to identify a slightly broader set of
events potentially relevant to T , rather than strictly ﬁltering for those with
an immediate, obvious connection to the task. This design choice
acknowledges that local worker agents lack the global context to deﬁnitively
assess an event’s long-term signiﬁcance. By preserving a richer, slightly
redundantsetof events inM, we delegate the ﬁnal synthesis and attribution
of importance to the manager agent, which can leverage the complete
temporal context for a more informed judgment.
Prompt strategy
Our prompt design aimed to maximize generalizability while avoiding
extensive cancer-speciﬁc feature engineering. We developed a shared
prompt template (Supplementary Section 3) for cancer prediction in which
worker agents were instructed to update the running summary narrative,
identify relevant risk factors and clinical events, interpret temporal patterns
and status changes, and revise the estimated cancerrisk. The manager agent
was prompted to synthesize longitudinal trends, determine the ﬁnal cancer-related events from the LTM and the ﬁnal worker summary, estimate the
ﬁnal cancer-speciﬁc risk, and provide supporting clinical reasoning. To
preserve ﬂexibility across cancer types, we did not encode human-curated
cancer-speciﬁc knowledge in the prompts, instead relying on TrajOnco’s
internal knowledge to infer disease-relevant patterns.
Evaluation
For this binary classiﬁcation task, we used the area under the receiver
operating characteristic curve (AUROC) as the primary evaluation metric.
AUROC is less sensitive to class imbalance than threshold-dependent
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 11 -->

metrics, making it appropriate for performance assessment under a 1:1
matching design. It has also been widely used in prior cancer prediction
studies4,5 and recommended in recent work on early detection settings18.
Area under precision-recall curve (AUPRC) values and other metrics are
reported for completeness but should be interpreted in the context of the
balanced 1:1 case-control design rather than real-world cancer prevalence.
For the LLM-as-a-judge evaluation, we adopted a pairwise comparison
framework23, using GPT-5 with high reasoning effort as the judge model.
For each rubric, the judge was presented with two candidate responses with
a reference signal and asked to select the better one. We deﬁned ﬁve
dimensions to assess output quality for cancer early detection, inspired by
prior work in clinical ML and clinical LLM evaluation: (1) clarity and
actionability55, (2) clinical correctness56, (3) clinical reasoning56, (4) com-pleteness and detail56,and (5) temporalreasoning41,42. By default, the ground
truth diagnosis was used as the reference signal. We further conducted
evaluationusingnoreferencesignalandoriginalEHRasthereferencesignal
in sensitivity analyses (Supplementary Section 2.10). To mitigate the posi-tion bias24, we report the average win rate over two runs with different
candidate orders.
Topic modeling
We describe how we derive population-level insights from TrajOnco’s
generated outputs. To unify the notation, we deﬁne a document as an event
in lung cancer analysis (Fig. 6) or a patient summary in cross-cancer rela-tionship analysis (Fig. 7), respectively.
We designed an LLM-based topic modeling approach, inspired by
TopicGPT25, to identify dominant themes from a document set
D ¼ fdignd
i¼1. The approach consists of two stages: theme generation and
theme assignment. First, we randomly sampled ns documents from D and
prompted GPT-5 to discover the top kh themes H ¼ fhigkh
i¼1. Here, random
sampling was used to limit prompt length while retaining representative
content. Next, we prompted GPT-5 to assign the kh themes to each docu-ment in D; documents not well represented by any discovered theme were
assigned to an “Other” category.
To support visualization and quantify the cross-document similarity,
we embedded each document using OpenAI’s text-embedding-3-large
model. We then applied Uniform Manifold Approximation and Projection
(UMAP)31 to project the embeddings into a two-dimensional space while
preserving their local proximity structure.
Data availability
The EHR data that support the ﬁndings of this study are proprietary to
Truveta.Duetoprivacyregulationsandproprietaryrestrictions,thedataare
notpubliclyavailable.However,thedataareavailabletoTruvetasubscribers
through Truveta Studio (studio.truveta.com).
Code availability
Experiments were conducted on a HIPAA-compliant platform. The
implementation
of
TrajOnco
is
released
on
https://github.com/
TruvetaResearchPublic/TrajOnco.
Received: 15 April 2026; Accepted: 27 September 2026;
References
1.
Whitaker, K. Earlier diagnosis: the importance of cancer symptoms.
Lancet Oncol. 21, 6–8 (2020).
2.
Crosby, D. et al. Early detection of cancer. Science 375, eaay9040
https://doi.org/10.1126/science.aay9040 (2022).
3.
Jung, A. W. et al. Multi-cancer risk stratiﬁcation based on national
health data: a retrospective modelling and validation study. Lancet
Digital Health 6, e396–e406 (2024).
4.
Zhao, R. et al. Development and validation of an integrative 54
biomarker-based risk identiﬁcation model for multi-cancer in 42,666
individuals: a population-based prospective study to guide advanced
screening strategies. Biomark. Res. 13, 101 (2025).
5.
Shmatko, A. et al. Learning the natural history of human disease with
generative transformers. Nature 1–9 https://doi.org/10.1038/s41586-025-09529-3 (2025).
6.
Holtedahl, K. et al. Abdominal symptoms and cancer in the abdomen:
prospective cohort study in European primary care. Br. J. Gen. Pract.
68, e301–e310 https://doi.org/10.3399/bjgp18X695777 (2018).
7.
Mondoc, L.-M., Catana, A.-C., Prodan, L.-C., Valeanu, M. & Mihaila,
R.-G. The impact of anemia on the survival of patients diagnosed with
low-grade malignant B-cell lymphomas. Cureus 16, e65441 https://
doi.org/10.7759/cureus.65441.
8.
Li, M. et al. CancerLLM: a large language model in cancer domain. npj
Digital Med. https://doi.org/10.1038/s41746-026-02441-8 (2026).
9.
Park, J. et al. Toward scalable early cancer detection: evaluating EHR-based predictive models against traditional screening criteria. arXiv
https://doi.org/10.48550/arXiv.2511.11293 (2026).
10. Lundberg, S. & Lee, S.-I. A uniﬁed approach to interpreting model
predictions. arXiv https://doi.org/10.48550/arXiv.1705.07874 (2017).
11. Zhu, M. et al. Large language model trained on clinical oncology data
predicts cancer progression. npj Digital Med. 8, 397 https://doi.org/
10.1038/s41746-025-01780-2 (2025).
12. Lau, W. et al. Predicting early-onset colorectal cancer with large
language models. arXiv https://doi.org/10.48550/arXiv.2506.11410
(2025).
13. Liu, N. F. et al. Lost in the middle: how language models use long
contexts. Trans. Assoc. Comput. Linguist. 12, 157–173 https://doi.
org/10.1162/tacl_a_00638 (2024).
14. Li, R. et al. CARE-AD: a multi-agent large language model framework
for Alzheimer’sdiseasepredictionusinglongitudinalclinical notes.npj
Digital Med. 8, 541 https://doi.org/10.1038/s41746-025-01940-4
(2025).
15. Zhang, Y. et al. Chain of agents: large language models collaborating
on long-context tasks. Adv. Neural Inf. Process. Syst. 37,
132208–132237 (2024).
16. Haug, N. R. et al. New-onset cancer cases in FDA’s sentinel system: a
large distributed system of US electronic healthcare data. Cancer
Epidemiol. Biomark. Prev. 31, 1890–1895 https://doi.org/10.1158/
1055-9965.EPI-21-1451 (2022).
17. Setoguchi, S. et al. Agreement of diagnosis and its date for
hematologic malignancies and solid tumorsbetween medicareclaims
and cancer registry data. Cancer Causes Control 18, 561–569 https://
doi.org/10.1007/s10552-007-0131-1 (2007).
18. McDermott, M. B., Zhang, H., Hansen, L. H., Angelotti, G. & Gallifant,
J. A closer look at AUROC and AUPRC under class imbalance. Adv.
Neural Inf. Process. Syst. 37, 44102–44163 https://doi.org/10.52202/
079017-1400 (2024).
19. Chen, T. & Guestrin, C. XGBoost: a scalable tree boosting system. In
Proc. 22nd ACM SIGKDD International Conference on Knowledge
Discovery and Data Mining, 785–794 https://doi.org/10.1145/
2939672.2939785 (2016).
20. Choi, E. et al. RETAIN: an interpretable predictive model for healthcare
using reverse time attention mechanism. arXiv https://doi.org/10.
48550/arXiv.1608.05745 (2017).
21. Li, X. et al. Early detection of non-small cell lung cancer: an electronic
health record data-driven approach. BMC Med. 23, 551 https://doi.
org/10.1186/s12916-025-04289-3 (2025).
22. Zheng, L. et al. Judging LLM-as-a-judge with MT-bench and chatbot
arena. arXiv https://doi.org/10.48550/arXiv.2306.05685 (2023).
23. Gu, J. et al. A survey on LLM-as-a-judge. arXiv https://doi.org/10.
48550/arXiv.2411.15594 (2024).
24. Shi, L. et al. Judging the judges: a systematic study of position bias in
LLM-as-a-judge. In Proc. 14th International Joint Conference on
Natural Language Processing and the 4th Conference of the Asia-Paciﬁc Chapter of the Association for Computational Linguistics (eds
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 12 -->

Inui, K. et al.) 292–314 https://doi.org/10.18653/v1/2025.ijcnlp-long.
18 (The Asian Federation of Natural Language Processing and The
Association for Computational Linguistics, 2025).
25. Pham, C. M., Hoyle, A., Sun, S., Resnik, P. & Iyyer, M. TopicGPT: a
prompt-based topic modeling framework. In Proc. 2024 Conference
of the North American Chapter of the Association for Computational
Linguistics: Human Language Technologies (Volume 1: Long Papers)
(eds Duh, K., Gomez, H. & Bethard, S.) 2956–2984 https://doi.org/10.
18653/v1/2024.naacl-long.164 (Association for Computational
Linguistics, 2024).
26. Li, Y. et al. Association between age and lung cancer risk: evidence
from lung lobar radiomics. BMC Med. Imaging 25, 204 https://doi.org/
10.1186/s12880-025-01747-5 (2025).
27. Walser, T. et al. Smoking and lung cancer. Proc. Am. Thorac. Soc. 5,
811–815 https://doi.org/10.1513/pats.200809-100TH (2008).
28. Prado, M. G. et al. Symptoms and signs of lung cancer prior to
diagnosis: case-control study using electronic health records from
ambulatory care within a large US-based tertiary care centre. BMJ
Open 13, e068832 https://doi.org/10.1136/bmjopen-2022-068832
(2023).
29. Loverdos, K., Fotiadis, A., Kontogianni, C., Iliopoulou, M. & Gaga, M.
Lung nodules: a comprehensive review on current approach and
management. Ann. Thorac. Med. 14, 226–238 https://doi.org/10.
4103/atm.ATM_110_19 (2019).
30. Pirker, R., Wiesenberger, K., Pohl, G. & Minar, W. Anemia in lung
cancer: clinical impact and management. Clin. Lung Cancer 5, 90–97
https://doi.org/10.3816/CLC.2003.n.022 (2003).
31. McInnes, L., Healy, J. & Melville, J. UMAP: uniform manifold
approximation and projection for dimension reduction. arXiv https://
doi.org/10.48550/arXiv.1802.03426 (2020).
32. Yu, G.-H., Li, S.-F., Wei, R. & Jiang, Z. Diabetes and colorectal cancer
risk: clinical and therapeutic implications. J. Diab. Res. 2022, 1747326
https://doi.org/10.1155/2022/1747326 (2022).
33. Miranda, B. C. J. et al. Obesity and colorectal cancer: a narrative
review. Medicina 60, 1218 https://doi.org/10.3390/
medicina60081218 (2024).
34. Chardalias, L., Papaconstantinou, I., Gklavas, A., Politou, M. &
Theodosopoulos, T. Iron deﬁciency anemia in colorectal cancer
patients: is preoperative intravenous iron infusion indicated? A
narrative review of the literature. Cancer Diagn. Progn. 3, 163 https://
doi.org/10.21873/cdp.10196 (2023).
35. Cencioni, C. et al. Gastrointestinal cancer patient nutritional
management: from speciﬁc needs to novel epigenetic dietary
approaches. Nutrients 14, 1542 https://doi.org/10.3390/nu14081542
(2022).
36. Johnson, R. A. & Roodman, G. D. Hematologic manifestations of
malignancy. Dis Mon. 35, 721–768 https://doi.org/10.1016/0011-5029(89)90011-4 (1989).
37. Vainrib, M. & Leibovitch, I. Urological implications of concurrent
bladder and lung cancer. Isr. Med. Assoc. J. 9, 732–735 (2007).
38. Zeng, S. et al. Trajsurv: learning continuous latent trajectories from
electronic health records for trustworthy survival prediction. In Proc.
10th Machine Learning for Healthcare Conference, Vol. 298 of
Proceedings of Machine Learning Research (eds Agrawal, M. et al.)
(PMLR, 2025).
39. Zhang, S. et al. Exploring scaling laws for EHR foundation models.
arXiv https://doi.org/10.48550/arXiv.2505.22964 (2025).
40. Renc,P. et al. Zero shot health trajectory prediction using transformer.
npj Digital Med. 7, 256 https://doi.org/10.1038/s41746-024-01235-0
(2024).
41. Cui, H. et al. TIMER: temporal instruction modeling and evaluation for
longitudinal clinical records. npj Digital Med. 8, 577 https://doi.org/10.
1038/s41746-025-01965-9 (2025).
42. Kruse, M. et al. Zero-shot large language models for long clinical text
summarization with temporal reasoning. https://doi.org/10.48550/
arXiv.2501.18724 (2025).
43. Wornow, M. et al. Context clues: evaluating long context models for
clinical prediction tasks on EHRs. arXiv https://doi.org/10.48550/
arXiv.2412.16178 (2024).
44. Xie, F. et al. Cohort vs case-control design for transformer-based
prediction of asthma exacerbations in mild asthma. npj Digital Med.
https://doi.org/10.1038/s41746-026-02624-3 (2026).
45. Duan, B. et al. Colorectal cancer: an overview. in Gastrointestinal
Cancers (ed. Morgado-Diaz, J. A.) (Exon Publications, 2022).
46. OpenAI et al. gpt-oss-120b & gpt-oss-20b model card. arXiv https://
doi.org/10.48550/arXiv.2508.10925 (2025).
47. Arora, R. K. et al. HealthBench: evaluating large language models
towards improved human health. arXiv https://doi.org/10.48550/
arXiv.2505.08775 (2025).
48. Xu, R. & Yan, Y. Agent skills for large language models: architecture,
acquisition, security, and the path forward. arXiv https://doi.org/10.
48550/arXiv.2602.12430 (2026).
49. Huang, K. et al. Biomni: a general-purpose biomedical AI agent.
bioRxiv https://doi.org/10.1101/2025.05.30.656746 (2025).
50. Zhao, W. et al. An agentic system for rare disease diagnosis with
traceable reasoning. Nature 1–10 https://doi.org/10.1038/s41586-025-10097-9 (2026).
51. Brentnall, A. R. et al. An optimization framework to guide the choice of
thresholds for risk-based cancer screening. npj Digital Med. 6, 223
https://doi.org/10.1038/s41746-023-00967-9 (2023).
52. Tanaka, S. et al. Developing a prediction model in a large case-control
study for the early detection of bladder cancer. J. Transl. Med. 24, 49
https://doi.org/10.1186/s12967-025-07511-1 (2025).
53. Wu, X., Ritter, A. & Xu, W. Tabular data understanding with LLMs: a
survey of recent advances and challenges. https://doi.org/10.48550/
arXiv.2508.00217 (2025).
54. Anthropic. Use xml tags to structure your prompts. (2025).
55. Ehrmann, D. E., Joshi, S., Goodfellow, S. D., Mazwi, M. L. & Eytan, D.
Making machine learning matter to clinicians: model actionability in
medical decision-making. npj Digital Med. 6, 7 https://doi.org/10.
1038/s41746-023-00753-7 (2023).
56. Qiu, P. et al. Quantifying the reasoning abilities of LLMs on clinical
cases. Nat. Commun. 16, 9799 https://doi.org/10.1038/s41467-025-64769-1 (2025).
Acknowledgements
This work was supported by Truveta, which provided data access and
computing resources. Additional support was provided by the National
Institutes of Health (NIH) under award number R35CA274442 to R.E.
Author contributions
S.Z. contributed to writing—review and editing, writing—original draft,
validation, software, methodology, data curation, conceptualization,
experiments, and related work. Y.W.K., W.L., and E.A. contributed to
experiments,datacuration,writing—reviewandediting,andvalidation.R.E.,
M.Y., and A.O. contributed to writing—review and editing, supervision,
resources, methodology, and funding acquisition. All authors have read and
approved the ﬁnal manuscript.
Funding
The authors received no speciﬁc funding for this work.
Competing interests
This research was done during S.Z.’s internship at Truveta. The other
authors do not have a competing interest.
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---

<!-- Page 13 -->

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41746-026-03377-9.
Correspondence and requests for materials should be addressed to
Sihang Zeng.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral with regard to
jurisdictional claims in published maps and institutional afﬁliations.
Open Access This article is licensed under a Creative Commons
Attribution 4.0 International License, which permits use, sharing,
adaptation, distribution and reproduction in any medium or format, as long
as you give appropriate credit to the original author(s) and the source,
provide a link to the Creative Commons licence, and indicate if changes
were made. The images or other third party material in this article are
included in the article's Creative Commons licence, unless indicated
otherwise in a credit line to the material. If material is not included in the
article's Creative Commons licence and your intended use is not permitted
by statutory regulation or exceeds the permitted use, you will need to
obtain permission directly from the copyright holder. To view a copy of this
licence, visit http://creativecommons.org/licenses/by/4.0/.
© The Author(s) 2026
This Article in Press is shared early to give you faster access to new research.
It iscitable and carries a permanent DOI. The ﬁnal edited version will replace it
automatically.
https://doi.org/10.1038/s41746-026-03377-9
Article
npj Digital Medicine
Article in Press

---
