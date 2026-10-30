---
title: "Agent role structure and operating characteristics in large language model clinical classification: A comparative study of specialist and deliberative multi-agent protocols"
first_author: "Anderson"
year: 2026
journal: "Informatics in Medicine Unlocked"
doi: "10.1016/j.imu.2026.101565"
source: "ScienceDirect"
study_type: "Empirical study"
source_pdf: "../pdf/R0112_Anderson_2026_agent_role_structure_and_operating_characteristics_in_large_language_model_clinical_classification_a_comparative_study_of.pdf"
total_pages: 27
---

# Agent role structure and operating characteristics in large language model clinical classification: A comparative study of specialist and deliberative multi-agent protocols

**Authors:** Callum Anderson  
**Year:** 2026  
**Journal:** Informatics in Medicine Unlocked  
**DOI:** 10.1016/j.imu.2026.101565  
**Source:** ScienceDirect  
**Study Type:** Empirical study
**Source PDF:** [R0112_Anderson_2026_agent_role_structure_and_operating_characteristics_in_large_language_model_clinical_classification_a_comparative_study_of.pdf](../pdf/R0112_Anderson_2026_agent_role_structure_and_operating_characteristics_in_large_language_model_clinical_classification_a_comparative_study_of.pdf)

---

<!-- Page 1 -->

Informatics in Medicine Unlocked
Date: July 2026
Show more
Research article
Open access
Under a Creative Commons license
Get rights and content
Agent role structure and operating characteristics in large language model clinical
classification: A comparative study of specialist and deliberative multi-agent protocols
Callum Anderson
Show more
View PDF
Download full issue
Add to Mendeley
10.1016/j.imu.2026.101783
Highlights
•
Agent role structure is isolated in controlled clinical LLM
classification.
•
Role decomposition shifts sensitivity–specificity trade-offs under
fixed inference.
•
Specialist feature assignment strongly affects operating
characteristics.
•
Model-scale analysis shows protocol effects interact with base-model capacity.
•
Deterministic local inference supports reproducible, privacy-preserving evaluation.
Abstract
Large language models (LLMs) are increasingly considered in clinical decision
support, yet the architectural effects of role decomposition within multi-agent
systems remain poorly isolated. Prior comparisons of single-agent and multi-agent
prompting often confound workflow structure with changes in model configuration,
training, or decoding. We present a controlled study evaluating whether specialist
and generalist multi-agent protocols produce different operating characteristics
under fixed inference conditions. Two deterministic protocols, Generic Deliberative
(GD) and Feature-Specialist (FS), are evaluated under identical base weights,
decoding settings, computational budget, and adjudication logic. The primary
comparison isolates role structure and information routing, while feature-assignment
and model-scale ablations evaluate boundary conditions. On the UCI Cleveland Heart
Disease and Pima Indians Diabetes benchmarks, altering role structure produces
substantial operating-characteristic shifts. Under the primary configuration
(llama3.1:8b), Cleveland FS achieves higher accuracy (0.72 vs. 0.65) and macro-F1
(0.71 vs. 0.65), with a specificity-favoring operating point, whereas Pima GD achieves
higher accuracy (0.68 vs. 0.51) and macro-F1 (0.64 vs. 0.49), while FS induces
pronounced class asymmetry. Feature-pair ablations show that specialist feature
Cite
Share
Outline
Highlights
Abstract
Keywords
1. Introduction
2. Methods
3. Results
4. Discussion
5. Conclusions and future work
Ethics statement
Funding
Declaration of competing interest
Acknowledgments
Appendix A. Full prompt specifications
Appendix B. Full feature mapping
Data and Code Availability
References
Show full outline
Figures (9)
Article
Recommended articles
Metrics

---

<!-- Page 2 -->

assignment is a design lever, with FS accuracy ranging from 0.41 to 0.72. A model-scale ablation (qwen2.5:14b) shows that protocol-level effects interact with base-model capacity. Overall, internal role decomposition should not be treated as safety-neutral: it can act as a feature-conditioned architectural bias that changes evidence
aggregation and shifts class-wise error profiles, indicating that prompt structure and
architectural configuration should be explicitly tuned, validated, and reported in
safety-sensitive LLM-based clinical decision systems.
Keywords
Large language models; Multi-agent systems; Role decomposition; Structured
prompting; Clinical decision support; Operating characteristics
Previous article in this issue
Next article in this issue
1. Introduction
Recent advances in large language models (LLMs) have increased interest in their use
in clinical settings. Healthcare institutions now maintain extensive structured
electronic health record (EHR) repositories, and artificial intelligence techniques are
increasingly being applied to these data for clinical prediction, decision support, and
workflow optimization [1]. Reviews of medical natural language processing in the
LLM era show that modern models encode substantial biomedical knowledge and can
support clinically relevant reasoning, particularly when adapted through instruction
tuning and task-specific guidance [2]. Empirical studies further demonstrate that
LLMs can process structured clinical artifacts, such as eligibility criteria and patient
descriptors, and produce representations that support grouping and classification
tasks [3]. LLM-based systems have also been explored for identifying social and
contextual patient information from clinical records and incorporating these factors
into predictive workflows [4]. Together, this body of work suggests that LLMs can
operate over structured clinical information and support medical classification-oriented tasks. In medical contexts, locally deployable large language models are of
particular interest, as they allow sensitive patient data to remain within institutional
infrastructure while maintaining operational autonomy and regulatory compliance
[5]. However, despite increasing adoption of multi-agent prompting workflows, the
specific effects of internal role decomposition within LLM-based decision systems
remain poorly isolated. In particular, it remains unclear whether prompt-level agent
specialization systematically alters classification behavior under controlled inference
conditions, and how such effects depend on evidence routing and model capacity.
Efforts to improve reliability and reasoning depth in LLM-based systems have
increasingly adopted multi-agent or chained architectures. Rather than relying on a
single model invocation, these systems decompose complex tasks into coordinated
sub-tasks executed by multiple LLM instances, often with explicit roles or sequential
dependency structures [6], [7]. These approaches draw conceptual parallels to
ensemble-based decision systems, where multiple decision-makers contribute
complementary perspectives to reduce error and improve robustness [8]. In
computational settings, structured LLM workflows have been shown to make
intermediate reasoning steps explicit and to introduce validation and adjudication
mechanisms between agents, thereby increasing the auditability of system behavior
Show 3 more figures
Tables (7)
Table 1. Overall performance across e…
Table 2. Class-wise performance acro…
Table 3. Confusion matrices (rows = tr…
Table 4. Feature-Specialist feature-ass…
Table 5. Main-paper summary of mod…
Table B.1. Full feature schema and cat…
Show 1 more table

---

<!-- Page 3 -->

and allowing more deliberate control over task execution [6]. These architectural
patterns are particularly relevant for safety-sensitive domains such as clinical and
diagnostic decision support, where structured multi-step reasoning and cross-checking may offer advantages over single-agent architectures. In these
environments, shaping operating characteristics, including tradeoffs among
sensitivity, specificity, and precision, is critical, as clinical workflows often prioritize
minimizing missed diagnoses even at the expense of increased false positives [9].
Although a growing number of multi-agent LLM frameworks introduce layered,
cooperative, or dynamically orchestrated agent structures, most prior research has
emphasized architectural design and application-level performance rather than
tightly controlled analysis of internal role decomposition [6], [10], [11]. Relatively
little attention has been given to isolating prompt-level role structure as an
independent architectural variable under controlled experimental conditions.
Therefore, it remains unclear how much internal agent specialization or overlapping
full-view reasoning alone contributes to observed differences in classification
behavior and operating characteristics.
To address this specific gap, we conduct a controlled comparison of two structured
multi-agent architectures that differ in internal role decomposition and patient data
access. Both are implemented as deterministic Directed Acyclic Graph (DAG)
workflows operating on two tabular clinical benchmarks, the UCI Cleveland heart
disease dataset [12] and the Pima Indians Diabetes dataset [13], with agents running
in parallel prior to a downstream adjudication step. In the GD configuration,
generalist agents independently evaluate the complete feature set, whereas in the FS
configuration, agents are assigned distinct clinically relevant feature domains and
produce complementary partial assessments. Intermediate evidence representations
are standardized across architectures, and model weights, decoding temperature,
computational budget, aggregation logic, and implementation code are held constant
in the primary comparison. This design isolates role structure and information
routing, enabling direct assessment of how internal agent organization shifts
classification performance and redistributes sensitivity–specificity trade-offs across
distinct clinical prediction tasks. We further test the robustness and boundary
conditions of these effects through feature-assignment and model-scale ablations,
evaluating the extent to which FS behavior is influenced by selected specialist
features and whether GD–FS differences persist under a larger base model.
2. Methods
2.1. Datasets
We evaluate both architectures on two structured clinical benchmarks originally
released through the UCI Machine Learning Repository: the Cleveland Heart Disease
dataset [12] and the Pima Indians Diabetes dataset [13]. Both datasets are widely
used for binary disease-status classification and contain tabular patient-level clinical
measurements.
The processed Cleveland subset contains 303 patient records with 13 structured
clinical features spanning demographic variables, exercise test results, and imaging-derived indicators. The positive class prevalence in the binarized Cleveland dataset is
0.459 (45.9%).

---

<!-- Page 4 -->

The Pima Indians Diabetes dataset contains 768 patient records with 8 structured
clinical features including laboratory measurements, anthropometric indicators, and
family history scores. The positive class prevalence in the Pima dataset is 0.349
(34.9%).
For consistency across experiments, both datasets use a unified binary target variable
disease_present, where 0 denotes absence of disease and 1 denotes disease
presence. Although the semantic interpretation differs by dataset, representing
cardiovascular disease in Cleveland and diabetes in Pima, the encoding is identical,
enabling controlled comparison of architectural effects across tasks.
Throughout this study, model outputs are interpreted as binary disease-status
classification labels for benchmark datasets, not as clinical diagnoses or patient-level
medical decisions.
2.1.1. Preprocessing and labeling
For the Cleveland dataset, the original target variable (num), which encodes heart
disease severity on an ordinal scale from 0 to 4, was binarized. Records with a value
of 0 were mapped to disease_present value 0 (no disease), whereas records with
values 1 through 4 were mapped to value 1 (disease present).
The Pima dataset natively provides a binary outcome variable (Outcome), which was
directly mapped to the unified disease_present target without modification.
For the Cleveland dataset, missing values were handled via per-feature mode
imputation computed across the processed subset. For each variable containing
missing observations, the most frequent observed value was used to replace null
entries. Mode imputation was selected because the missing Cleveland fields were
encoded categorical variables, for which mean imputation is not semantically
meaningful, and because the small benchmark setting favored a deterministic
preprocessing rule over an additional model-based imputation procedure such as
KNN. However, mode imputation may bias imputed records toward the majority
category, and an LLM could amplify this bias when interpreting clinically salient
imputed features.
The Pima dataset contains zero-coded entries in certain physiological variables that
are commonly treated as missing in distributed versions of the dataset. In this study,
all features were preserved in their original encoded form and no additional missing-value indicators were introduced into the serialized prompts presented to the
language model. This choice preserved the public benchmark representation and
avoided introducing an additional preprocessing intervention across features.
However, physiologically implausible zero values may introduce noise into the
serialized patient records and could be interpreted literally by the LLM.
Each dataset was serialized into a structured textual representation for LLM input.
Cleveland features include age_years, sex, chest_pain_type,
resting_blood_pressure_mmHg, serum_cholesterol_mg_dL,
fasting_blood_sugar_over_120_mg_dL, resting_ecg_result,
max_heart_rate_bpm, exercise_induced_angina,
st_depression_exercise_relative _to_rest, st_segment_slope_peak_exercise,
num_major _vessels_fluoroscopy, and thalassemia_test_result.

---

<!-- Page 5 -->

For the Pima Indians Diabetes dataset, no feature transformations were applied
beyond renaming columns to standardized LLM-facing identifiers while preserving
all original numeric values. Pima features include pregnancies,
plasma_glucose_mg_dL, diastolic_blood_pressure_mmHg,
triceps_skinfold_thickness_mm, serum_insulin_uU_mL, body_mass_index,
diabetes_pedigree_function, and age_years. A complete mapping of raw
variables, encoded values, and LLM-facing feature names for both datasets is
provided in Appendix B.
2.2. Prompting protocols
We implement two structured multi-agent protocols that share identical model
configuration, decoding parameters, adjudication logic, and a common structured
evidence representation consisting of signal, strength, and justification fields. Both
protocols operate as DAG workflows in which upstream agents generate structured
intermediate assessments that are consumed by a downstream adjudicator. The
protocols differ only in internal role decomposition and information routing. The
terms “clinician,” “doctor,” “specialist,” and “adjudicator” are used as prompt-role
labels to structure evidence review and aggregation; they do not denote real clinical
professional roles, clinical accountability, or a deployable diagnostic workflow.
In addition to the two multi-agent protocols, we evaluate a single-agent baseline as a
non-decomposed reference point. In this baseline, a single agent receives the full
patient record and produces the final disease-status classification directly in one LLM
call, under the same base model, deterministic decoding settings, and output format
as the multi-agent protocols. The single-agent baseline is included only as a reference
for the multi-agent comparisons and is not subjected to the feature-assignment or
model-scale ablations.
2.2.1. Protocol A: Feature-specialist architecture (FS)
The Feature-Specialist (FS) architecture comprises two parallel specialist agents, each
restricted to a single clinically defined feature from the patient record. Each specialist
produces a structured opinion describing the evidentiary contribution of its assigned
feature, including (1) a directional signal (supports_disease, supports_no_
disease, or unclear), (2) a categorical strength rating (low, medium, high), and (3) a
brief justification note explicitly referencing the feature value. Specialists operate
independently and are prohibited from reasoning over features outside their assigned
scope.
The primary FS feature pairs were selected to provide two non-overlapping,
interpretable evidence channels for each dataset, rather than to identify an optimal
feature subset. For Cleveland, specialists were assigned chest_pain_type and
num_major_vessels_fluoroscopy. These correspond to a symptom-presentation
feature and a test-derived anatomical feature, respectively; both are part of the
standard Cleveland schema and have been retained among selected predictors in
prior heart-disease prediction work using the Cleveland dataset [14]. For Pima
Indians Diabetes, specialists were assigned plasma_glucose_mg_dL and
body_mass_index, pairing a direct glycaemic measurement with a body-measurement risk factor. Prior Pima feature-selection and prediction analyses
identify glucose and BMI as important predictors for diabetes classification [15].
Thus, the initial FS configuration routes two distinct and individually informative
signals through separate specialist roles while preserving interpretability. Sensitivity

---

<!-- Page 6 -->

to these initial assignments is evaluated through the feature-assignment ablation in
Section 3.4.
Formally, given a serialized patient record , each specialist receives the record but is
instructed to evaluate only its assigned feature 
. Each specialist then produces an
opinion (1)
where 
 denotes the feature assigned to specialist . The adjudicator then receives
the full record and both opinions and outputs the final binary prediction: (2)
where 
 denotes a third LLM call under fixed model weights and decoding settings.
The adjudicator is instructed to treat strength as ordinal evidence (high 
 medium 
low); when specialist evidence conflicts or is weak or unclear, it may consult the full
record to decide. If genuinely uncertain, no_disease is used as a conservative tie-break. If any agent fails to produce valid JSON, a conservative fallback output is
substituted. All instances of fallback utilization are transparently reported in the
Results section and fully logged in the public Git repository accompanying this study.
As shown in Fig. 1, the FS protocol assigns each upstream agent a single feature and
routes their structured outputs to an adjudicator.
Download: Download high-res image (158KB)
Download: Download full-size image
Fig. 1. Feature-specialist (FS) architecture. Two agents independently evaluate
distinct assigned features 
 from the patient record. Their structured outputs
(feature, signal, strength, note) are routed to an adjudicator, which also receives the
𝑥
𝜙𝑖
𝑜𝑖= (𝜙𝑖, signal𝑖, strength𝑖, note𝑖) ,
𝑖∈{1,2} ,
𝜙𝑖
𝑖̂
𝑦= 𝑓𝜃(𝑥, 𝑜1, 𝑜2) ,̂
𝑦∈{𝚍𝚒𝚜𝚎𝚊𝚜𝚎_𝚙𝚛𝚎𝚜𝚎𝚗𝚝, 𝚗𝚘_𝚍𝚒𝚜𝚎𝚊𝚜𝚎} ,
𝑓𝜃
>
>
(𝜙1, 𝜙2)

---

<!-- Page 7 -->

full record and produces the final disease-status classification. The specific feature
assignments are dataset-dependent.
2.2.2. Protocol B: Generic Deliberative architecture (GD)
The Generic Deliberative (GD) architecture comprises two parallel generalist clinician
agents, each evaluating the full patient record. Each clinician produces a structured
opinion consisting of (1) a directional signal (supports_disease,
supports_no_disease, or unclear), (2) a categorical strength rating (low, medium,
high), and (3) a brief justification citing one to two key record-level factors. The
clinicians operate independently without inter-agent communication.
Formally, given a serialized patient record , each clinician produces an opinion (3)
where 
 for both clinicians, indicating that each agent
evaluates the complete patient record rather than a restricted feature subset. The
adjudicator then receives the full record and both opinions and outputs the final
binary prediction: (4)
where 
 denotes a third LLM call under fixed model weights and decoding settings.
The adjudicator is instructed to treat strength as ordinal evidence (high 
 medium 
low); when clinician evidence conflicts or is weak or unclear, it may consult the full
record to decide. If genuinely uncertain, no_disease is used as a conservative tie-break, and the adjudicator is explicitly instructed not to systematically favor either
clinician. If any agent fails to produce valid JSON, a conservative fallback output is
substituted. All instances of fallback utilization are transparently reported in the
Results section and fully logged in the public Git repository accompanying this study.
Fig. 2 shows the GD protocol, in which both upstream agents evaluate the full record
and provide independent opinions to the adjudicator.
𝑥
𝑜𝑖= (𝚜𝚌𝚘𝚙𝚎𝑖, 𝚜𝚒𝚐𝚗𝚊𝚕𝑖, 𝚜𝚝𝚛𝚎𝚗𝚐𝚝𝚑𝑖, 𝚗𝚘𝚝𝚎𝑖) ,
𝑖∈{1,2} ,
𝚜𝚌𝚘𝚙𝚎𝑖= 𝚘𝚟𝚎𝚛𝚊𝚕𝚕_𝚛𝚎𝚌𝚘𝚛𝚍̂
𝑦= 𝑓𝜃(𝑥, 𝑜1, 𝑜2) ,̂
𝑦∈{𝚍𝚒𝚜𝚎𝚊𝚜𝚎_𝚙𝚛𝚎𝚜𝚎𝚗𝚝, 𝚗𝚘_𝚍𝚒𝚜𝚎𝚊𝚜𝚎} ,
𝑓𝜃
>
>

---

<!-- Page 8 -->

Download: Download high-res image (145KB)
Download: Download full-size image
Fig. 2. Generic deliberative (GD) architecture. Two generalist clinician agents
independently evaluate the full patient record and produce structured outputs
(scope, signal, strength, note), where scope is set to overall_record. These outputs
are routed to an adjudicator, which also receives the full record and produces the
final disease-status classification.
2.3. Ablation design
To assess whether the observed differences between the Generic Deliberative (GD)
and Feature-Specialist (FS) protocols were robust to design choices, we conducted
two ablation analyses. The first evaluated sensitivity to specialist feature assignment
within the FS protocol. The second evaluated sensitivity to base-model scale using
the original GD and FS configurations.
2.3.1. Feature-assignment sensitivity analysis
To evaluate whether FS behavior depended on the primary specialist feature pair, we
repeated the FS protocol using alternative feature assignments for each dataset. Only
the two specialist feature assignments were varied; the FS architecture, prompts,
adjudication logic, base model, decoding settings, fallback behavior, and evaluation
procedure were held fixed.
The original FS pair served as condition A. Three additional conditions were defined
to span distinct evidence-routing regimes: B, a high-signal non-overlapping
alternative pair; C, a weak-signal pair intended to test the lower bound of FS
behavior; and D, a mixed-signal pair combining a stronger predictor with a weaker or
noisier co-specialist feature.
For Cleveland, the alternative pairs were thalassemia_test_result with
st_depression_exercise_relative_to_rest (B),
fasting_blood_sugar_over_120_mg_dL with serum_cholesterol_mg_dL (C), and
max_heart_rate_bpm with thalassemia_test_result (D). For Pima Indians
Diabetes, the alternative pairs were age_years with diabetes_pedigree_function
(B), diastolic_blood_pressure_mmHg with triceps_skinfold_thickness_mm (C),
and plasma_glucose_mg_dL with serum_insulin_uU_mL (D).
2.3.2. Model-scale sensitivity analysis

---

<!-- Page 9 -->

To evaluate whether protocol-level effects were specific to the original base model,
we conducted a limited model-scale sensitivity analysis by repeating the original GD
and FS configurations using qwen2.5:14b. The prompts, feature assignments,
adjudication logic, decoding settings, fallback behavior, and evaluation procedure
were preserved; only the base model was changed. This experiment was intended to
test whether GD–FS differences persisted under a larger open-weight model, rather
than to provide a comprehensive scaling analysis across model families or parameter
ranges.
2.4. Implementation and reproducibility
All experiments were implemented in Python 3.13, with multi-agent orchestration
handled via LangChain and local inference performed through Ollama. Some ablation
experiments were executed on rented GPU infrastructure via RunPod to reduce wall-clock runtime. The computational environment did not alter the experimental
protocol: model identifiers, prompts, deterministic decoding settings, feature
assignments, adjudication logic, fallback behavior, and evaluation scripts were held
fixed across local and cloud-executed runs. In the primary GD–FS comparison, all
architectures used identical base model weights and deterministic decoding settings
to isolate internal role structure as the manipulated architectural variable. In the
feature-assignment ablations, only the FS specialist feature assignments were varied.
In the model-scale ablation, only the base model was changed. The primary
experiments used llama3.1:8b, executed locally with temperature set to zero; the
model-scale ablation additionally evaluated qwen2.5:14b.
All source code, prompt templates, and evaluation scripts are publicly available in the
associated GitHub repository:
https://github.com/CallumGA/llm-multi-agent-role-decomposition
The datasets used in this study are publicly available:
•
UCI Heart Disease dataset (Cleveland subset):
https://archive.ics.uci.edu/dataset/45/heart+disease
•
Pima Indians Diabetes dataset (UCI-origin, accessed via Kaggle):
https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database
2.5. Evaluation
For all evaluated systems, we report standard classification metrics, including overall
Accuracy and macro-averaged Precision, Recall, and F1-score. For the primary
protocol comparison, we also report class-wise metrics for the single-agent baseline,
GD, and FS architectures, and confusion matrices for the GD and FS architectures, to
provide a transparent breakdown of error distributions. For the ablation analyses, we
report compact summaries focused on accuracy, macro-F1, sensitivity, and specificity,
which capture the main operating-characteristic shifts. To characterize operating-point behavior, sensitivity is defined as recall for the disease_present class, and
specificity is defined as recall for the no_disease class.
Because each deterministic protocol was evaluated once over the full available
benchmark dataset under fixed decoding settings, metrics are reported as observed

---

<!-- Page 10 -->

full-dataset performance values rather than resampling-based estimates with
confidence intervals.
3. Results
3.1. Overall performance
Table 1 summarizes overall macro performance across the three protocols.
Table 1. Overall performance across evaluation datasets.
Cleveland Dataset
0.69
0.71
0.70
0.69
0.65
0.66
0.66
0.65
0.72
0.72
0.71
0.71
Pima Indians Diabetes Dataset
0.64
0.63
0.64
0.63
0.68
0.65
0.64
0.64
0.51
0.66
0.61
0.49
3.2. Class-wise performance
Table 2 reports class-wise precision, recall, and F1-score across datasets and
protocols.
Table 2. Class-wise performance across evaluation datasets.
Cleveland Dataset
no_disease
0.80
0.57
0.66
disease_present
0.62
0.83
0.71
no_disease
0.72
0.60
0.65
disease_present
0.60
0.72
0.66
no_disease
0.70
0.82
0.76
disease_present
0.74
0.59
0.66
Pima Indians Diabetes Dataset
no_disease
0.76
0.66
0.71
disease_present
0.49
0.61
0.54
no_disease
0.74
0.79
0.77
disease_present
0.55
0.48
0.51
no_disease
0.91
0.27
0.42
System
Acc.
Prec. (M)
Rec. (M)
F1 (M)
Single-Agent Protocol
Generic Deliberative (GD)
Feature-Specialist (FS)
Single-Agent Protocol
Generic Deliberative (GD)
Feature-Specialist (FS)
System
Class
Prec.
Rec.
F1
Single-Agent
Generic Deliberative (GD)
Feature-Specialist (FS)
Single-Agent
Generic Deliberative (GD)
Feature-Specialist (FS)

---

<!-- Page 11 -->

disease_present
0.41
0.95
0.57
3.3. Confusion matrices
Table 3 reports confusion matrix counts (rows = true class, columns = predicted class)
for the multi-agent protocols across datasets.
Table 3. Confusion matrices (rows = true class, columns = predicted class) across
evaluation datasets.
Cleveland Dataset
98
66
39
100
135
29
57
82
Pima Indians Diabetes Dataset
396
104
139
129
135
365
14
254
3.4. Feature-assignment sensitivity analysis
To test whether FS behavior depended on the original specialist feature pair, we
repeated the FS protocol using alternative feature assignments while holding all other
protocol components fixed. As summarized in Table 4, FS performance varied
substantially across the retained feature-pair conditions. The high-signal, weak/noisy,
and mixed-signal assignments produced distinct sensitivity–specificity profiles,
indicating that FS does not impose a fixed operating point. Instead, FS behaves as a
feature-conditioned architecture whose behavior depends on the evidence channels
assigned to specialists.
Table 4. Feature-Specialist feature-assignment ablation summary. Specificity is recall
for no_disease; sensitivity is recall for disease_present.
A — Original FS pair
0.72
0.71
0.82
0.59
B — High-signal alt.
0.62
0.62
0.47
0.80
C — Weak/noisy pair
0.45
0.33
0.02
0.96
D — Mixed-signal pair
0.41
0.40
0.29
0.55
A — Original FS pair
0.51
0.49
0.27
0.95
B — High-signal alt.
0.45
0.43
0.19
0.75
C — Weak/noisy pair
0.42
0.41
0.28
0.67
D — Mixed-signal pair
0.48
0.47
0.48
0.49
3.5. Model-scale sensitivity analysis
System
Class
Prec.
Rec.
F1
System
TN
FP
FN
TP
Generic Deliberative (GD)
Feature-Specialist (FS)
Generic Deliberative (GD)
Feature-Specialist (FS)
Dataset
Condition
Acc.
Macro-F1
Spec.
Sens.
Cleveland
Cleveland
Cleveland
Cleveland
Pima
Pima
Pima
Pima

---

<!-- Page 12 -->

To assess whether the observed protocol-level effects were specific to the original 8B
base model, we repeated the original GD and FS configurations using qwen2.5:14b.
All prompts, feature assignments, adjudication logic, decoding settings, fallback
behavior, and evaluation procedures were preserved; only the base model was
changed.
As summarized in Table 5, protocol-level effects varied with base-model scale. This
indicates that GD–FS differences should be interpreted as depending jointly on role
structure and model capacity.
Across all saved prediction outputs, no JSON fallback cases occurred:
fallback_used=True was not observed in any primary, feature-assignment ablation,
or model-scale prediction file for either dataset. The fallback mechanism was
retained as a last-resort safety net for invalid or unparsable model outputs.
Table 5. Main-paper summary of model-scale sensitivity for original GD and FS
configurations. Specificity is recall for no_disease; sensitivity is recall for
disease_present.
GD, 8B
0.65
0.65
0.60
0.72
FS, 8B
0.72
0.71
0.82
0.59
GD, 14B
0.72
0.70
0.89
0.52
FS, 14B
0.56
0.46
0.92
0.14
GD, 8B
0.68
0.64
0.79
0.48
FS, 8B
0.51
0.49
0.27
0.95
GD, 14B
0.73
0.67
0.89
0.44
FS, 14B
0.69
0.69
0.63
0.81
4. Discussion
4.1. Interpretation of principal findings
The performance differences between the Feature-Specialist (FS) and Generic
Deliberative (GD) protocols indicate that internal role structure influences how
clinical evidence is combined during inference. On the Cleveland dataset, FS achieves
higher overall accuracy (0.72 vs. 0.65) and macro-F1 (0.71 vs. 0.65), but these
improvements reflect a redistribution of errors rather than uniform gains. As shown
in Table 3, FS substantially increases true negatives (135 vs. 98) and reduces false
positives (29 vs. 66), indicating improved identification of patients without disease.
This pattern is accompanied by fewer true positives (82 vs. 100) and more false
negatives (57 vs. 39), reflecting lower sensitivity and a shift toward greater specificity.
One explanation is that separating feature evaluation constrains how positive
evidence accumulates: when specialists reason over restricted inputs, weak or
ambiguous signals may be less likely to combine into an overall positive
classification. In contrast, the GD protocol evaluates features jointly within a single
reasoning trajectory, allowing multiple modest indicators to interact and collectively
influence the prediction.
Dataset
System
Acc.
Macro-F1
Spec.
Sens.
Cleveland
Cleveland
Cleveland
Cleveland
Pima
Pima
Pima
Pima

---

<!-- Page 13 -->

On the Pima Indians Diabetes dataset, structural effects again emerge, but manifest
differently. Here, GD achieves the strongest overall macro performance (accuracy
0.68, macro-F1 0.64), whereas FS produces highly asymmetric class behavior. The FS
protocol yields very high recall for the positive class (0.95) but very low recall for the
negative class (0.27), corresponding to a large increase in false positives (365 vs. 104)
relative to GD. Thus, in this setting, role decomposition shifts the operating point
toward high sensitivity and reduced specificity, the opposite direction observed on
Cleveland. The Pima dataset consists primarily of continuous numerical features,
which may influence how evidence is partitioned and aggregated across agents.
However, the central finding concerns within-dataset comparisons: in both
benchmarks, holding model weights, decoding settings, and computational budget
fixed, altering only internal role structure produces systematic changes in sensitivity–
specificity trade-offs.
While it is expected that prompt variations can influence LLM outputs, the
magnitude and systematic nature of the operating-point shifts observed here under
deterministic conditions indicate that internal role decomposition can materially
alter classification behavior. In the primary GD–FS comparison, these differences
arise despite identical base model weights, decoding settings, computational budget,
and adjudication logic, supporting the interpretation that role organization can
function as a structured architectural bias rather than merely a superficial prompting
variation. The ablation results further show that this bias is conditional rather than
fixed: its direction and magnitude depend on specialist feature assignment and base-model capacity.
In clinical contexts, such trade-offs are operational rather than purely statistical.
Reductions in false positives may decrease unnecessary follow-up testing or patient
anxiety, whereas increases in false negatives may delay diagnosis or treatment
initiation. The appropriate balance depends on intended use, such as screening
versus confirmatory decision support. Overall, these findings demonstrate that multi-agent role structure does not simply improve or degrade performance globally;
instead, it systematically reshapes the error profile. Careful evaluation of this
redistribution is therefore essential when deploying structured LLM systems in
safety-sensitive decision environments [16].
For example, a specificity-favoring configuration such as the Cleveland FS profile may
be preferable in downstream confirmatory or resource-constrained triage settings
where false positives carry meaningful operational costs, such as unnecessary
specialist referral, additional imaging, invasive testing, or patient anxiety after an
initial screening stage. In contrast, a sensitivity-favoring configuration such as the
Pima FS profile may be preferable in early screening or safety-net triage, where the
priority is to avoid missed cases and route potentially at-risk patients for follow-up
testing, even at the expense of additional false positives. A GD-style architecture may
be more appropriate when the task requires integration of multiple weak or
interacting signals across the full record, whereas an FS-style architecture may be
useful when specific evidence channels are trusted, clinically interpretable, and
intentionally emphasized. These examples are illustrative rather than deployment
recommendations, but they demonstrate why architecture-induced sensitivity–
specificity shifts may be operationally meaningful in clinical decision-support design.
4.2. Interpretation of ablation findings

---

<!-- Page 14 -->

The feature-assignment ablations directly address whether the Feature-Specialist (FS)
results are attributable only to the originally selected specialist features. The results
show that FS behavior is highly sensitive to the evidence channels assigned to the
specialist agents. Across both datasets, changing only the specialist feature pair
substantially altered accuracy, macro-F1, specificity, and sensitivity while preserving
the same architecture, prompts, adjudication logic, decoding settings, and base
model. This indicates that FS should not be interpreted as imposing a single fixed
operating point. Rather, FS acts as a feature-conditioned role-decomposition
architecture: its operating characteristics depend on what evidence is routed to the
specialists.
This finding qualifies the architectural interpretation of FS. The FS protocol does not
provide a universally superior alternative to GD, nor does it produce a stable
directional shift across all feature assignments. Instead, the effect introduced by FS is
conditional on the constrained information channels available to the specialist
agents. In Cleveland, the original FS pair produced a specificity-favoring profile,
whereas the high-signal alternative shifted the system toward higher sensitivity.
Weak or noisy feature pairs degraded performance and, in some cases, produced
near-degenerate class bias. A similar pattern was observed in Pima, where FS favored
sensitivity under the original and weak/noisy assignments, while the mixed-signal
pair produced a more balanced sensitivity–specificity profile. These results suggest
that role structure matters, but its effect is mediated by the quality, complementarity,
and task relevance of the specialist features.
The model-scale ablation further shows that protocol-level effects interact with base-model capacity. When the original GD and FS configurations were repeated with
qwen2.5:14b, the relative behavior of the protocols changed. On Cleveland, the larger
model improved GD performance but reduced FS performance relative to the 8B
configuration, producing a stronger specificity-favoring FS profile with markedly
reduced sensitivity. This apparent FS collapse is therefore best interpreted as an over-conservative operating shift rather than random failure: under the restricted original
Cleveland feature pair, the 14B model preserved very high specificity but rarely
accumulated sufficient positive evidence to predict disease_present, causing
sensitivity to fall sharply. On Pima, both GD and FS improved at 14B, and FS became
substantially more balanced than under the 8B model while retaining higher
sensitivity than GD. These results indicate that the observed GD–FS differences are
not solely properties of the prompt architecture in isolation, but emerge from an
interaction among role structure, feature assignment, adjudication design, and model
capacity.
Although the present model-scale analysis does not include 70B+ or frontier-scale
models, the 14B results suggest that role-structure effects are unlikely to disappear
simply with increased capacity. Rather, we hypothesize that larger models may
preserve the qualitative sensitivity of multi-agent systems to role structure and
evidence routing, while reducing some failures caused by weak instruction following
or poor integration of partial evidence. Under this interpretation, frontier models
might diminish extreme or near-degenerate behavior in some FS configurations, but
would not necessarily eliminate architecture-induced operating-point shifts. In fact,
stronger models may make such shifts more controllable: if they better respect
specialist-role boundaries and adjudication instructions, then the chosen evidence-routing scheme could more reliably shape sensitivity–specificity trade-offs. This
remains an empirical question, and broader evaluation across larger models and

---

<!-- Page 15 -->

model families is required before determining whether role-decomposition effects
persist, amplify, or diminish at frontier scale.
Overall, the ablation results show that role-structure effects are substantial but
conditional. Internal role decomposition can reshape class-wise error profiles under
fixed inference conditions, but the direction and magnitude of this effect depend on
specialist feature assignment and base-model capacity. This supports interpreting
role decomposition and information routing as configurable architectural design
choices rather than incidental implementation details.
4.3. Translation to real-world EHR settings
Although the Cleveland and Pima benchmarks provide controlled tabular settings for
isolating architectural effects, real-world EHR data are substantially more complex.
Contemporary EHRs are heterogeneous, large-scale data sources that combine
structured clinical information with unstructured free-text documentation, including
clinical notes and discharge summaries [17]. In this setting, feature-specialist design
would require even more careful engineering than in the present benchmark
experiments. A specialist architecture would need to weigh feature inclusion
carefully, because selecting one or two evidence channels from noisy EHR data would
generally be insufficient unless those channels were strongly justified for the
intended task and population. Specialist roles would therefore need to be defined
around clinically meaningful and empirically validated evidence channels, with
explicit attention to signal quality, missingness, redundancy, and complementarity. It
is also possible that EHR-scale data may provide opportunities not captured by this
study’s tabular benchmarks. LLMs may benefit from richer semantic signals in clinical
notes, narrative descriptions, temporal context, and clinician-authored summaries,
rather than relying only on isolated numeric variables. In such settings, role
decomposition could potentially support more meaningful specialization, for
example by separating structured laboratory evidence from narrative symptom
descriptions or longitudinal clinical context. However, this potential should not be
assumed from the present results. The appropriate translation of this study is
therefore at the level of design principle: role structure and architectural
configuration can materially reshape operating characteristics, but EHR-scale systems
would require dedicated validation before clinical utility could be established.
4.4. Relationship to prior work
The observed behavioral differences align with modular design principles from
ensemble learning and mixture-of-experts frameworks. Like ensemble systems, the
GD and FS protocols combine multiple intermediate opinions before producing a final
decision; however, unlike conventional ensembles, the agents in this study share the
same underlying model weights and differ only in prompt role and information
access [8]. The comparison therefore isolates role-conditioned evidence routing
rather than diversity from separately trained models. Similarly, in sparsely activated
mixture-of-experts models, routing determines which submodules contribute to a
prediction and can change the effective input–output mapping without any weight
updates [18]. The present results extend this idea to prompt-level multi-agent
systems: even with fixed model parameters, changing how evidence is partitioned
across roles can alter aggregation behavior and shift operating characteristics.
Recent clinical LLM studies in oral-lesion diagnosis similarly show that apparent
diagnostic performance can vary with prompt design, task formulation, input

---

<!-- Page 16 -->

modality, and evaluation context [19], [20]. These findings support the broader
premise that LLM clinical behavior should be evaluated as a function of workflow and
task design rather than treated as a fixed property of the underlying model.
Evidence from multi-agent prompting indicates that explicit role decomposition can
alter task performance and output behavior relative to single-agent baselines. Multi-agent simplification workflows have been shown to improve performance over
single-agent approaches on the same dataset, with gains attributed to staged role
partitioning and validation rather than changes to the underlying model [21]. In
multi-agent reinforcement learning, architectural asymmetry has likewise been
shown to influence outcomes, including the introduction of specialized agents within
value-decomposition frameworks in heterogeneous environments [22].
Workflow-level analyses of LLM chaining further emphasize that topology affects
controllability, transparency, and output characteristics [6]. However, many prior
comparisons confound architectural structure with concurrent changes in prompts,
model configuration, or training. In contrast, the primary comparison in the present
study isolates internal role structure under fixed weights, deterministic decoding,
matched computational budget, and shared adjudication logic, while the ablation
analyses separately evaluate sensitivity to specialist feature assignment and model
capacity.
4.5. Limitations
This study evaluates role-structured prompting on two publicly available benchmark
datasets (UCI Cleveland Heart Disease and Pima Indians Diabetes) under binary
classification, limiting generalizability to other populations, multiclass tasks, and
higher-dimensional EHR settings. Both datasets are relatively small and curated, and
may not reflect real-world clinical noise, missingness patterns, temporal drift,
missing-data mechanisms, or distributional shift. Consequently, the findings should
be interpreted as evidence of architecture-induced operating-characteristic shifts
under controlled benchmark conditions, not as evidence of clinical deployment
readiness.
The study also reports observed full-dataset benchmark metrics without confidence
intervals or repeated resampling, so the precision of estimated performance
differences across alternative samples was not quantified.
The agent roles used in this study should not be interpreted as clinical workflow roles
or substitutes for physician diagnostic reasoning. They are experimental prompt roles
designed to isolate how role decomposition and information routing affect binary
disease-status classification behavior under fixed inference conditions. The observed
false-positive and false-negative profiles therefore represent operating-characteristic
changes in benchmark classification, not validated clinical safety behavior. Before any
use in clinical decision support, similar systems would require validation on larger
and more representative contemporary EHR-scale cohorts, external or prospective
validation, calibration analysis, clinician-in-the-loop evaluation, and explicit safety
thresholds matched to the intended clinical use case [16].
Given the public availability of these datasets, prior exposure during pretraining of
the underlying models cannot be excluded; however, each protocol comparison used
identical base weights across agents, so any such exposure would affect both GD and
FS within a given model condition. The primary experiments used an 8B locally

---

<!-- Page 17 -->

deployable model to reflect realistic institutional constraints in privacy-sensitive
settings, and the additional 14B ablation tested whether protocol-level effects were
specific to the original llama3.1:8b configuration. However, the study does not
evaluate a broad range of model families, instruction-tuning regimes, or frontier-scale models, so the results support model-capacity interaction but do not establish
scale-invariant behavior across the wider LLM ecosystem. All experiments used
deterministic decoding with fixed aggregation logic, and no calibration analysis,
uncertainty estimation, probabilistic decoding, or external validation on independent
cohorts was performed. This limits assessment of whether model confidence would
be reliable for risk-aware clinical decision support, where calibrated uncertainty is
important for triage thresholds, clinician review, and escalation of uncertain cases.
The feature-assignment ablations also show that specialist evidence routing is a
limitation as well as a design lever within the FS architecture. FS should therefore be
treated as a configurable architecture requiring explicit feature-assignment
justification rather than as a feature-agnostic protocol. Poorly chosen, weak, or noisy
evidence channels may shift sensitivity–specificity balance in undesirable directions,
reinforcing that multi-agent role structure requires explicit validation rather than an
assumption of safety or robustness.
5. Conclusions and future work
This study presented a controlled comparison of two deterministic multi-agent
architectures for binary clinical classification across the UCI Cleveland Heart Disease
and Pima Indians Diabetes datasets. In the primary comparison, the Generic
Deliberative (GD) and Feature-Specialist (FS) protocols differed only in internal role
decomposition and information routing under fixed model and inference settings.
Across both datasets, altering role structure produced material shifts in operating
characteristics within each task. On Cleveland, FS increased overall accuracy and
macro-F1 relative to GD while shifting the operating point toward greater specificity
and reduced sensitivity. On Pima, role decomposition again altered class-wise
behavior, but in the opposite direction, producing a pronounced increase in
sensitivity and reduction in specificity.
Feature-assignment and model-scale ablations refine this interpretation. FS behavior
was not invariant to the selected specialist features: alternative feature pairs changed
both performance and sensitivity–specificity balance, with weak or noisy
assignments degrading performance and sometimes producing extreme class bias.
The model-scale ablation further showed that GD–FS differences interact with base-model capacity, with the larger 14B configuration producing different operating
characteristics from the original 8B configuration. These findings indicate that
internal role decomposition can function as a configurable architectural bias rather
than a universally beneficial or feature-agnostic design. Its effects are jointly shaped
by role structure, specialist feature assignment, adjudication logic, and base-model
capacity.
Future work should validate these effects across additional cohorts and structured
clinical benchmarks with external testing, extend the comparison to multiclass and
higher-dimensional EHR tasks, and examine calibration and probabilistic decoding
behavior. Broader model-scale experiments across multiple model families are
needed to determine whether architecture-induced operating-characteristic shifts
persist across different instruction-tuning regimes and capacity levels. Additional

---

<!-- Page 18 -->

feature-routing studies should evaluate systematic criteria for specialist assignment,
including domain expertise, statistical feature importance, redundancy, and
complementarity. Agent-count and role-ablation studies may further clarify how
architectural granularity influences operating characteristics. Ultimately, structured
LLM decision systems should be evaluated not only by aggregate accuracy, but also by
how role decomposition, evidence routing, and model capacity redistribute clinically
meaningful errors.
Ethics statement
This study uses publicly available, fully de-identified datasets: the UCI Heart Disease
(Cleveland subset) dataset and the Pima Indians Diabetes dataset. No new data were
collected and no human participants were recruited. As the analysis relied exclusively
on secondary use of anonymized public data, institutional review board approval was
not required.
Funding
No external funding was received for this work.
Declaration of competing interest
The authors declare that they have no known competing financial interests or
personal relationships that could have appeared to influence the work reported in
this paper.
Acknowledgments
The author thanks the maintainers of the publicly available datasets used in this
study, including the UCI Machine Learning Repository, for making these resources
available to the research community.
Appendix A. Full prompt specifications
This appendix provides the exact zero-shot prompt specifications, patient record
rendering format, and fallback behavior used for all experimental conditions (single-agent, generic multi-agent, and specialist multi-agent). Prompts are reproduced
verbatim to ensure reproducibility. The JSON key diagnosis is retained because it
was the implementation field name used in the original prompt templates;
throughout the manuscript, these outputs are interpreted as benchmark disease-status classification labels rather than clinical diagnoses.
A.1. Patient record serialization
All models received patient records in a structured text format. The serialization
template differed by dataset but preserved a consistent human-readable layout
across experiments.
UCI cleveland heart disease dataset

---

<!-- Page 19 -->

Download: Download high-res image (215KB)
Download: Download full-size image
Pima Indians diabetes dataset
Download: Download high-res image (141KB)
Download: Download full-size image
A.2. Single-agent baseline prompt
Download: Download high-res image (173KB)
Download: Download full-size image
A.3. Generic deliberative (GD) protocol
A.3.1. Doctor opinion prompt

---

<!-- Page 20 -->

Download: Download high-res image (251KB)
Download: Download full-size image
A.3.2. Adjudicator prompt
Download: Download high-res image (263KB)
Download: Download full-size image
A.4. Feature-specialist (FS) protocol
A.4.1. Feature specialist prompt

---

<!-- Page 21 -->

Download: Download high-res image (336KB)
Download: Download full-size image
A.4.2. Specialist adjudicator prompt
Download: Download high-res image (251KB)
Download: Download full-size image
Table B.1. Full feature schema and categorical encodings for the UCI Heart Disease
(Processed Cleveland subset).
#3
age
Age of the patient
Years
#4
sex
Biological sex
1 = male; 0 = fema
#9
cp
Chest pain type
1 = typical angina
2 = atypical angina
3 = non-anginal pa
4 = asymptomatic
#10
trestbps
Resting blood pressure
mm Hg
#12
chol
Serum cholesterol
mg/dL
#16
fbs
Fasting blood sugar 
 120 mg/dL
1 = true; 0 = false
#
Orig. Index Raw name Description
Encoded values/U
Feature name
1
2
3
4
5
6
>

---

<!-- Page 22 -->





#19
restecg
Resting electrocardiographic results
0 = normal
1 = ST-T wave abno
2 = left ventricular
#32
thalach
Maximum heart rate achieved
Beats per minute
#38
exang
Exercise-induced angina
1 = yes; 0 = no
#40
oldpeak
ST depression induced by exercise
relative to rest
Numeric (float)
#41
slope
Slope of peak exercise ST segment
1 = upsloping
2 = flat
3 = downsloping
#44
ca
Number of major vessels colored by
fluoroscopy
Integer (0–3)
#51
thal
Thalassemia test result
3 = normal
6 = fixed defect
7 = reversible defe
#58
num
Classification of heart disease
(target variable)
0 = no disease
1–4 = disease pres
severity)
Table B.2. Full feature schema and encodings for the Pima Indians Diabetes dataset.
pregnancies
Number of pregnancies
Integer
–
glucose
Plasma glucose concentration (2-hour OGTT)
mg/dL
Continu
bloodpressure Diastolic blood pressure
mm Hg
Continu
skinfold
Triceps skinfold thickness
mm
Continu
insulin
2-hour serum insulin
U/mL
Continu
bmi
Body mass index
kg/m
Continu
pedigree
Diabetes pedigree function
Numeric (float)
Continu
age
Age of the patient
Years
Continu
outcome
Diabetes classification (target
variable)
0 = no disease
1 = disease present
Binary
Appendix B. Full feature mapping
#
Orig. Index Raw name Description
Encoded values/U
Feature name
7
8
9
10
11
12
13
14
#
Raw name
Description
Units/Encoding
Notes
Feature name
1
2
3
4
5
μ
6
2
7
8
9

---

<!-- Page 23 -->

[1]
[2]
[3]
[4]
[5]
This study uses two publicly available datasets from the UCI Machine Learning
Repository: the UCI Heart Disease dataset (Cleveland subset) [12] and the Pima
Indians Diabetes dataset [13]. Feature definitions and categorical encodings follow
the official dataset documentation distributed with each download.
UCI heart disease (processed cleveland subset)
Table B.1 lists the full feature schema and encodings used in this study.
Pima Indians diabetes dataset
Table B.2 lists the full feature schema and encodings used for the Pima dataset.
Data and Code Availability
The datasets used in this study are publicly available:
UCI Heart Disease dataset (Cleveland subset):
https://archive.ics.uci.edu/dataset/45/heart+disease
.
Pima Indians Diabetes dataset (Kaggle version):
https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database
.
All source code, prompt templates, and evaluation scripts are publicly available at:
https://github.com/CallumGA/llm-multi-agent-role-decomposition
.
References
D. Fernandes Prabhu, V. Gurupur, A. Stone, E. Trader
Integrating artificial intelligence, electronic health records, and
wearables for predictive, patient-centered decision support in
healthcare
Healthcare, 13 (21) (2025), p. 2753, 10.3390/healthcare13212753
A. Sarker, R. Zhang, Y. Wang, Y. Xiao, S. Das, D. Schutte, D. Oniani, Q. Xie, H. Xu
Natural language processing for digital health in the era of large
language models
IMIA Yearb Med Inf (2024), 10.1055/s-0044-1800750
A. Bornet, P. Khlebnikov, F. Meer, Q. Haas, A. Yazdani, B. Zhang, P. Amini, D. Teodoro
Analysis of eligibility criteria clusters based on large language models
for clinical trial design
J Am Med Inf Assoc, 32 (3) (2025), pp. 447-458, 10.1093/jamia/ocae311
J.C.L. Ong, B.J.J. Seng, J.Z.F. Law, L.L. Low, A.L.H. Kwa, K.M. Giacomini, D.S.W. Ting
Artificial intelligence, ChatGPT, and other large language models for
social determinants of health: current state and future directions
Cell Rep Med, 5 (2024), Article 101356, 10.1016/j.xcrm.2023.101356
N. Neveditsin, et al.
A comprehensive review of language models in medicine
View in Scopus
Google Scholar
Google Scholar
View in Scopus
Google Scholar
View PDF
View article
View in Scopus
Google Scholar

---

<!-- Page 24 -->

[6]
[7]
[8]
[9]
[10]
[11]
[12]
[13]
PLOS Digit Health, 4 (5) (2025), Article e0000800, 10.1371/journal.pdig.0000800
M. Grunde-McLaughlin, M.S. Lam, R. Krishna, D.S. Weld, J. Heer
Designing LLM chains by adapting techniques from crowdsourcing
workflows
ACM Trans Comput-Hum. Interact, 32 (3) (2025), p. 27, 10.1145/3716134
G. Li, H.A.A.K. Hammoud, H. Itani, D. Khizbullin, B. Ghanem
CAMEL: Communicative agents for “mind” exploration of large
language model society
(2023)
arXiv preprint arXiv:2303.17760
R. Polikar
Ensemble based systems in decision making
IEEE Circuits Syst Mag, 6 (3) (2006), pp. 21-45, 10.1109/MCAS.2006.1688199
V. Harish, et al.
Teaching old tools new tricks—preparing emergency medicine for the
impact of machine learning-based risk prediction models
CJEM, 25 (5) (2023), pp. 365-369, 10.1007/s43678-023-00480-8
Y. Chen, B. Wen, F. Zulkernine
A multiagent summarization and auto-evaluation framework for
medical text: Development and evaluation study
JMIR AI, 4 (2025), Article e75932, 10.2196/75932
R. Perera, A. Basnayake, M. Wickramasinghe
Auto-scaling LLM-based multi-agent systems through dynamic
integration of agents
Front Artif Intell (2025), 10.3389/frai.2025.1638227
D. Dua, C. Graff
Heart disease data set [dataset]
(2017)
UCI Machine Learning Repository. original data donated in 1988. URL
https://archive.ics.uci.edu/dataset/45/heart+disease
. [Accessed 2026]
U.C.I. Machine Learning Repository
Pima Indians diabetes database [dataset]
(2016)
Kaggle. Originally from the UCI Machine Learning Repository. URL
https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database
.
[Accessed 2026]
View in Scopus
Google Scholar
View in Scopus
Google Scholar
Google Scholar
Google Scholar
View in Scopus
Google Scholar
View in Scopus
Google Scholar
Google Scholar
Google Scholar
Google Scholar

---

<!-- Page 25 -->

[14]
[15]
[16]
[17]
[18]
[19]
[20]
[21]
R.R. Sarra, A.M. Dinar, M.A. Mohammed
Enhanced heart disease prediction based on machine learning and 
statistical optimal feature selection model
Designs, 6 (5) (2022), p. 87, 10.3390/designs6050087
H. Zhou, Y. Xin, S. Li
A diabetes prediction model based on boruta feature selection and
ensemble learning
BMC Bioinformatics, 24 (1) (2023), p. 224, 10.1186/s12859-023-05300-5
L. Wynants, B. Van Calster, G.S. Collins, R.D. Riley, G. Heinze, E. Schuit, M.M.J. Bonten,
J.A.A. Damen, T.P.A. Debray, M. De Vos, et al.
Prediction models for diagnosis and prognosis of COVID-19:
systematic review and critical appraisal
BMJ, 369 (2020), p. m1328, 10.1136/bmj.m1328
E. Hossain, R. Rana, N.S. Higgins, J. Soar, P.D. Barua, A.R. Pisani, K. Turner
Natural language processing in electronic health records in relation to
healthcare decision-making: A systematic review
Comput Biol Med, 155 (2023), Article 106649, 10.1016/j.compbiomed.2023.106649
W. Fedus, B. Zoph, N. Shazeer
Switch transformers: Scaling to trillion parameter models with simple
and efficient sparsity
J Mach Learn Res, 23 (120) (2022), pp. 1-39
URL https://jmlr.org/papers/v23/21-0998.html
F.E.A. Hassanein, M. Alkabazi, M. Tassoker, Y. Ahmed, S. Alsaeed, A. Abou-Bakr
Multimodal large language models for oral lesion diagnosis: a
systematic review of diagnostic performance and clinical utility
Front Oral Health, 7 (2026), Article 1748450, 10.3389/froh.2026.1748450
URL https://www.frontiersin.org/journals/oral-health/articles/10.3389/froh.2026.1748450/full
F.E.A. Hassanein, S.S. Ibrahim, S. Tomo, A. Alsahhaf, A. Abou-Bakr
Prompt engineering shapes diagnostic accuracy and explanation
quality of LLM in oral lesion diagnosis: a prospective, expert-blinded
benchmark study
Odontology (2026), 10.1007/s10266-026-01380-w
URL https://link.springer.com/article/10.1007/s10266-026-01380-w
P. Zunjare, M.S. Hsiao
A hybrid multi-agent prompting approach for simplifying complex
sentences
2025 IEEE smart world congress, IEEE (2025), 10.1109/SWC65939.2025.00070
𝜒2
View in Scopus
Google Scholar
View in Scopus
Google Scholar
View in Scopus
Google Scholar
View PDF
View article
View in Scopus
Google Scholar
Google Scholar
View in Scopus
Google Scholar
Google Scholar
Google Scholar

---

<!-- Page 26 -->

[22]
Q. Kang, F. Wang, Z. Liu, Z. Chen
Special agents policy gradient in value decomposition-based approach
2023 IEEE 12th data driven control and learning systems conf, IEEE (2023),
10.1109/DDCLS58216.2023.10165847
Recommended articles
Based on reading popularity
Short communication
The Role of Emergency Medicine in the Hospital-at-Home
Austin S. Kilaru, Hashem E. Zikry
Annals of Emergency Medicine • Volume 86, Issue 3 • 2025 • Pages 232-239
Correspondence
Expanding insights on neutropenia: Emphasizing oncologic therapies and clinical nuances in emergency medicine
Emre Kudu, …, Eda Alp
The American Journal of Emergency Medicine • Volume 89 • 2025 • Pages 254-255
Correspondence
AI in emergency medicine: Building literacy or castles in the air
Alexandre Niset, …, Sami Barrit
The American Journal of Emergency Medicine • Volume 87 • 2025 • Pages 145-146
Short communication
I Fought the Decision-Support Law – and No One Won: May 2025 Annals of Emergency Medicine Journal Club
Ryan P. Radecki
Annals of Emergency Medicine • Volume 85, Issue 5 • 2025 • Pages 458-459
Correspondence
Non-invasive ventilation in hypoxemic respiratory failure a systematic review: ex nihilo nihil fit
Inderpaul Singh Sehgal, …, Ritesh Agarwal
Journal of Critical Care • Volume 50 • 2019 • Pages 309-310
Research article
Using large language models as decision support tools in emergency ophthalmology
Ante Kreso, …, Josip Vrdoljak
International Journal of Medical Informatics • Volume 199 • 2025 • Article 105886
Metrics
Captures
Mendeley Readers
4
Mentions
News Mentions
1
Google Scholar

---

<!-- Page 27 -->

View details
© 2026 The Author. Published by Elsevier Ltd.
All content on this site: Copyright © 2026 Elsevier B.V., its licensors, and contributors. All rights are reserved, including those for text and data mining, AI training, and similar technologies. For all open access content,
the relevant licensing terms apply.

---
