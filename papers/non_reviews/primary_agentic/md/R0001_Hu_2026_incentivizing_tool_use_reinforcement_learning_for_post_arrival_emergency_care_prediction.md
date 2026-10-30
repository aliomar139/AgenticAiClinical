---
title: "Incentivizing Tool-Use Reinforcement Learning for Post-Arrival Emergency Care Prediction"
first_author: "Hu"
year: 2026
arxiv_id: "2610.21449"
source: "arXiv"
study_type: "Empirical study"
source_pdf: "../pdf/R0001_Hu_2026_incentivizing_tool_use_reinforcement_learning_for_post_arrival_emergency_care_prediction.pdf"
total_pages: 18
---

# Incentivizing Tool-Use Reinforcement Learning for Post-Arrival Emergency Care Prediction

**Authors:** Pengfei Hu, Chenwei Wu, Qiao Jin, Jun Deng, Zhiyong Lu, Liyu  
**Year:** 2026  
**Source:** arXiv (2610.21449)  
**Study Type:** Empirical study
**Source PDF:** [R0001_Hu_2026_incentivizing_tool_use_reinforcement_learning_for_post_arrival_emergency_care_prediction.pdf](../pdf/R0001_Hu_2026_incentivizing_tool_use_reinforcement_learning_for_post_arrival_emergency_care_prediction.pdf)

---

<!-- Page 1 -->

TIR-EC: Incentivizing Tool-Use Reinforcement Learning for
Post-Arrival Emergency Care Prediction
Pengfei Hu1* Chenwei Wu2* Qiao Jin3 Jun Deng4 Zhiyong Lu3 Liyue Shen2† Yue Ning1†
1Stevens Institute of Technology
2University of Michigan, Ann Arbor
3National Institutes of Health
4Yale University
{phu9,yue.ning}@stevens.edu
{chenweiw,liyues}@umich.edu
{qiao.jin,zhiyong.lu}@nih.gov
jun.deng@yale.edu
Abstract
Large language models (LLMs) can reason
over both structured measurements and free-text records, which makes them attractive for
emergency department (ED) prediction. How-ever, most existing LLMs still fall short of
conventional ML methods like trees on EHR-based prediction tasks. Our controlled analysis
traces this gap to two weaknesses: LLMs do
not select informative features, and they mis-judge what numerical values imply for risk
even when given the right features. We propose
TIR-EC, a tool-integrated reinforcement learn-ing framework that addresses both. TIR-EC
exposes EHR feature groups as tools the LLM
can call. It trains the LLM with rewards from a
gradient-boosted tree teacher, which provides a
reference set of informative tools and a graded
risk target. TIR-EC also distills task-specific
clinical skills into the model weights through
a reverse curriculum that gradually removes
the skills from the prompt during RL process.
Evaluation on three clinical prediction tasks
shows that our 4B agent achieves the highest
macro F1 of all compared models, outperforms
conventional ML baselines, and is competitive
with much larger frontier LLMs. Further anal-ysis shows that TIR-EC selects more useful
evidence with fewer tool calls and combines
measurements more effectively.
1
Introduction
The emergency department (ED) is a high-stakes,
time-critical scenario where predicting outcomes
such as hospital admission, clinical deterioration,
and return visits from electronic health records
(EHRs) can support timely decision-making (Xie
et al., 2022; Chen et al., 2023; Wu et al., 2025). Un-like conventional machine learning models, large
language models (LLMs) can jointly reason over
*Equal contribution.
†Corresponding authors.
structured EHR data and free-text clinical notes,
like how a clinician proceeds, and therefore its ap-plication in ED have attracted growing research
attention (Shi et al., 2024; Alcaraz et al., 2025;
Kruse et al., 2025).
However, recent studies show that most LLMs,
both general-purpose and medical, still underper-form simple and cheap conventional models such
as gradient-boosted trees on EHR-based clinical
prediction in spite of model scaling, prompting, or
fine-tuning (Chen et al., 2026; Sanatizadeh et al.,
2026). To understand why LLMs underperform
on EHR-based clinical prediction, and more im-portantly, how they could be improved, we run a
controlled preliminary analysis on ED encounters
comparing general and medical LLMs with con-ventional models, yielding two major findings.
First, we observe that more EHR features
do not consistently improve LLM predictions,
mainly due to poor feature selection. EHR fea-tures vary widely in format, reliability, and rele-vance to a particular patient outcome (Shickel et al.,
2017; Kansal et al., 2025). Supervised models learn
their task-specific relevance through tree splits or
linear coefficients, whereas LLMs must infer rel-evance from context autonomously. As shown in
Fig. 1 (a), in disposition prediction, Gradient Boost-ing Tree Models (GBM) and Logistic Regression
(LR) clearly improve as more feature groups be-come available, while LLMs show smaller and less
consistent gains with fluctuations. Allowing the
LLM to pick features like an agent selects tools to
call before prediction does not resolve this problem,
while supplying LLMs the top-ranked groups iden-tified by GBM improves performance. These com-parisons identify feature selection as a bottleneck
for LLMs to leverage EHR features, and motivate
explicit guidance on which evidence is useful for
the prediction task.
Second, preliminary analysis indicates that the
1
arXiv:2610.21449v2  [cs.AI]  21 Oct 2026

---

<!-- Page 2 -->

Figure 1: Preliminary analysis on 2000 MC-MED patients (Kansal et al., 2025). (a) Disposition AUROC given k of
12 numerical feature groups, averaged over 10 runs. (b) 46 features’ dataset level vs. model-stated change in risk.
(c) One decompensation patient. (d) Error decomposition on 100 randomly sampled patients for whom the GBM
predicts correctly but Qwen3-4B free selection fails, human-labeled.
LLM cannot reliably translate clinical numer-ical values into task-specific risk. Even when
supplied with GBM-selected features, the LLM
still falls well short of GBM, raising the question
why it fails to leverage these features. For each pre-dictive numerical feature, we compare the change
in model-assigned risk between patients with high
and low feature values against the corresponding
difference in observed outcome rates in the dataset.
Fig. 1 shows that the LLM’s risk estimates mostly
fall in the over- and under-reaction region, and
some in the wrong direction. Such task-specific
relationships, like the heart rate at which deteri-oration becomes likely, are learned from data by
ML models but are not captured by LLM’s med-ical priors (Chen et al., 2026; Moghaddam et al.,
2026). Error analysis in Fig. 1(d) further shows
that among LLM prediction errors over 100 cases,
most come from mis-weighting evidence that the
LLM had already retrieved. In the example shown
in Fig. 1(c), the LLM dismisses borderline vital
signs as showing no immediate instability, while
tree models correctly route the same values to a
high-risk prediction. This pattern reveals that even
when informative evidence is provided, the LLM
may misjudge its predictive significance. Effec-tive EHR prediction therefore requires learning not
only which features to select, but also how their
numerical values relate to the target outcome.
Guided by these findings, we propose TIR-EC, a
tool-integrated reinforcement learning (RL) frame-work that teaches LLMs both which EHR features
to use and how to interpret them for EHR-based
clinical task prediction. To address feature selec-tion, we treat EHR feature groups as tools that the
LLM can optionally call, so that selection becomes
an action optimized with RL. Since expert tool-use
trajectories are unavailable, we use tree-importance
to derive a reference set of informative tools against
which the agent’s selections are rewarded.
To
address feature understanding, we curate experi-ence in the form of skills, consisting of short task-specific rules each stating which evidence to in-spect and how its values shift risk. We then distill
these skills into the model weights through reverse
curriculum learning. Training starts with the full
skills in context and gradually removes them, so
that the agent predicts without any skills at infer-ence time. Experiments on disposition, decompen-sation, and revisit prediction show that: (1) with
only a 4B backbone, TIR-EC outperforms both
conventional ML models and frontier LLMs; (2)
TIR-EC improves the LLM in both feature selec-tion and feature understanding, the two weaknesses
identified above; and (3) the two abilities are mu-tually beneficial: as the LLM understands features
better, it also selects them better.
Our contributions are threefold: 1 We identify
two key weaknesses behind LLMs’ underperfor-mance on EHR prediction, poor feature selection
and unreliable numerical understanding. 2 Based
on these findings, we propose TIR-EC, reformu-lating feature selection as an agentic tool call task
and feature understanding as a skill distillation task.
2

---

<!-- Page 3 -->

3 Empirical results show that TIR-EC achieves
state-of-the-art performance, improves both feature
selection and feature understanding, and reveals
that the two are mutually beneficial.
2
Related Work
2.1
Emergency Care Prediction
Emergency care supports a broad range of time-sensitive clinical prediction tasks (Xie et al., 2022;
Chen et al., 2023). Unlike longitudinal EHR tasks
that aggregate medical concepts (e.g., medications)
from prior visits (Rasmy et al., 2021; Wornow et al.,
2023), ED prediction centers on one episode and
must respect when each observation becomes avail-able. Existing work can be categorized into two set-tings: (1) Arrival-Time Prediction: uses patient
demographics and initial vital signs to estimate
critical illness, arrival triage, or resource alloca-tions (Colakca et al., 2024; Sebastian et al., 2025;
Solaiman et al., 2026). (2) Post-Arrival Predic-tion: updates risk after care begins using repeated
vital signs, laboratory results, orders, imaging, and
physiological signals (Alcaraz et al., 2025; Sun
et al., 2024; Kansal et al., 2025). Recent LLM
studies in emergency care have largely focused on
triage (Cui et al., 2026), where inputs are compact
and consistently recorded. Still, the later setting
is more demanding for LLMs, since evidence is
distributed across heterogeneous sources, includes
high-frequency measurements, and requires nu-merical and temporal interpretation (Kansal et al.,
2025; Alcaraz et al., 2025). Here, we focus on
this setting by treating functions as retrieval actions
over structured and unstructured clinical data.
2.2
LLMs and Agents for EHR
Current EHR research uses pretrained represen-tations, retrieval, automatic feature construction,
multi-agent coordination, and executable interfaces
to reason over structured records (Steinberg et al.,
2021; Wornow et al., 2023; Cao et al., 2026). Tool-integrated reasoning methods teach models to in-terleave reasoning with external actions (Yao et al.,
2023; Patil et al., 2024; Qin et al., 2024), while
tool-integrated RL optimizes these actions from
task-level feedback (Li et al., 2025; Xu et al., 2026).
However, most of them strengthen text reasoning
around coded clinical concepts already present or
retrieved, and they overlook how to teach LLMs
to identify useful evidence and interpret retrieval
before making predictions. For instance, know-ing heart rate matters does not tell the model what
value to use or how it affects risk. Hence, our goal
is to address both by using tree models to supervise
evidence selection and anomaly identification.
3
Methodology
In this work, we introduce TIR-EC to learn which
clinical evidence to retrieve and how to use it for
prediction. Figure 2 gives an overview: the agent
queries clinical tools, tree-based supervision scores
its evidence choices and predictions, clinical guid-ance fades during training, and our customized
reward updates the policy from grouped rollouts.
3.1
Task Definition
Let q identify a prediction task, c denote the evi-dence cutoff, h denote the prediction horizon, and
y ∈{0, 1} denote the observed outcome. The clin-ical data E≤c is visible to the model and clinical
functions. The initial view x0 = g0(E≤c) contains
demographics, triage vital signs, and the chief com-plaint. A set of clinical functions T = {t1, . . . , tn}
provides selective access to the remaining record
before the cutoff. At interaction step k, the pol-icy writes short reasoning rk, selects a function
ak ∈T , and receives its observation ok. After at
most K calls, it returns a probability p ∈[0, 1]
for the positive outcome. We denote the resulting
trajectory as
τ = (x0, r1, a1, o1, . . . , rm, am, om,
rm+1, p),
m ≤K.
(1)
In each rollout, the model writes untagged rea-soning and issues a <tool_call> block; the en-vironment returns evidence in a <tool_response>
block.
The final probability is enclosed in an
<answer> block. Appendix B.2 describes the full
interaction protocol.
The policy thus controls both evidence acquisi-tion and prediction. Training maximizes the ex-pected terminal reward:
θ⋆= arg max
θ
Eτ∼πθ [R(τ)] .
(2)
3.2
Reward Design and RL Training
The outcome label indicates whether the final de-cision is correct, but not which evidence was use-ful. Prior to LLM training, we therefore train a
GBM (Natekin and Knoll, 2013) on structured fea-tures available to provide patient risk and identify
3

---

<!-- Page 4 -->

ED patient
Male · Age 67
Deterioration
within 1 hour?
Evidence available at +15 min
Initial view
SpO₂ 94%
HR 112 bpm
Demographics + triage
⋯
Patient records
Vitals
Labs
Notes
Imaging · history · orders
Data views
Tabular features
Textual features
Mixed features
Doctor · skill internalization
Random dropout over training
Doctor
Clinical
expertise
Skill
library
Skills
Check vitals
Review tests
Assess severity
Full support
Skills
Check vitals
Assess severity
Partial support
Skills
No skill prompt
Skill internalization
Tree Model · guidance
94 112
90 118
… …
Tabular
Tree Model
Rules
Tool targets
Risk signal
LLM · tool-use learning
Verifiable feedback
Curriculum
Prediction
task
Patient
context
Retained
skills
Which evidence
should I request?
TIR-EC
Call
Evidence
Clinical tools
Vitals
Lab results
Notes
Imaging
SpO₂
90%
Patchy
opacities
Verifiable rewards
Outcome agreement
Tabular tool match
Valid calls & format
Deterioration risk
Prediction within 1 hour
Predict
Grouped rollouts
Trajectory 1
r₁
Trajectory 2
r₂
Trajectory 3
r₃
Sample
Score
RL · GRPO
Group-relative learning
Feedback
Policy update
Observe
Query
Predict
Figure 2: Overview of TIR-EC. The agent retrieves patient evidence through clinical tools and predicts an outcome.
Tree models provide tool targets and risk signals, while clinical skill guidance fades during training. Alternative
trajectories for the same patient share retained guidance and receive rewards for agentic RL updates.
task-relevant functions. We map its feature im-portance to the functions that retrieve each feature
family and retain those whose normalized impor-tance exceeds γ, yielding a reference set Bq. These
signals are incorporated into the following reward
components for policy optimization:
Format reward.
Rformat checks the required out-put and call format:
Rformat(τ) =
(
1,
if answer and all function
calls are parseable,
0,
otherwise.
(3)
Class-safe prediction reward.
Let ptree
i
be the
calibrated risk from the gradient boosting model
for case i. Directly copying this probability can
teach the wrong class when the model is mistaken,
while the hard label alone provides no graded no-tion of risk. We keep the tree confidence only on
the label’s side of the decision boundary:
ti =
(
max(0.5, ptree
i
),
yi = 1,
min(0.5, ptree
i
),
yi = 0,
Rpred(τi) = 1 −(pi −ti)2.
(4)
Hence, an estimate on the opposite side is moved
to 0.5 instead of reversing the observed class.
Function matching reward.
Let Ci be the set
of structured functions called in τi. We remove
functions whose information is already shown in
x0 and compare the remaining set with Bq:
Rmatch(τi) = |Ci ∩Bq|
|Ci ∪Bq|.
(5)
This guides which functions are useful for a task,
but it does not require a sequence. Functions that
return detailed values or text are excluded because
the decision tree does not observe these contents.
Execution reward.
Rexec checks the interaction
as a whole:
Rexec(τ) = Iexec(τ),
(6)
where Iexec(τ) indicates whether the trajectory is
complete and all calls are parseable, within budget,
and error-free. Unlike the format term, it depends
on whether the calls execute successfully and stay
within the interaction budget.
Total reward.
We combine the prediction and
function signals into a correctness reward Rcorr,
then add checks for output format and execution:
Rcorr = αRpred + (1 −α)Rmatch,
R(τ) = λfRformat + λcRcorr + λeRexec,
(7)
where α balances prediction and function selec-tion, while λf, λc, and λe weight the three reward
groups. Concretely, we optimize the policy with
4

---

<!-- Page 5 -->

Group Relative Policy Optimization (GRPO) (Shao
et al., 2024).
Appendix B.1 details the group-relative advantage and policy optimization objec-tive.
3.3
Skill Curriculum
For each task q, physicians can provide a skill doc-ument Sq containing general guidance for selecting
and interpreting evidence. To internalize the skill
content into the trained LLM, we use a reverse cur-riculum learning method with random dropout. At
each optimizer step s, skill sentences are retained
independently with probability
qs = max

0, 1 −δ
j s
∆
k
,
(8)
where ∆is the update interval and δ is the retention,
decreasing at each update. Training starts with
the complete skill and removes sentences in stages
until no guidance remains.
We sample one subset for the G trajectories of
a case, so group-relative rewards compare policy
behavior under identical guidance. Validation and
test prompts never contain skills; gradual removal
therefore encourages the policy to internalize the
guidance rather than rely on the prompt.
4
Experiments
4.1
Experimental Setups
Dataset & Task Formulation.
We conduct ex-periments on MC-MED (Kansal et al., 2025), con-taining 118,385 adult emergency-department vis-its from 70,545 patients, using the patient-disjoint
chronological split of 78%/11%/11% for training,
validation, and test. The dataset includes demo-graphics, triage information, diagnoses, medica-tions, orders, lab results, radiology reports, phys-iological signals, and waveform summaries. We
evaluate three binary tasks: disposition, predicting
admission versus discharge at 1, 2, or 4 hours; de-compensation, predicting HR > 110, MAP < 65,
or SpO2 < 90% within 60, 90, or 120 minutes after
a 15-minute assessment; and revisit, predicting ED
return within 3, 7, or 14 days after discharge. More
details are shown in Appendix A.1.
Implementation
Details.
We
use
Qwen3-4B (Qwen Team, 2025a) without thinking mode as
the backbone and train one shared policy across
the three tasks. The agent selects up to 12 tool calls
from 18 feature groups, with multi-turn interaction
and RL implemented using verl, verl-tool, and
vLLM. Skill sentences are fully retained for the
first 20 steps, then their retention probability
decreases by 0.05 every 20 steps until reaching
zero at step 400. No skills are used for validation
or test.
Training uses 4 NVIDIA H100 80GB
GPUs. Additional hyperparameters are provided in
the Appendix A.2.
Baselines.
We compare TIR-EC with the fol-lowing baselines:
(i) ML and DL Mod-els:
XGBoost (Chen and Guestrin, 2016),
BEHRT (Li et al., 2020),
MC-BEC (Chen
et al., 2023), TransformerEHR (Yang et al.,
2023), and TabM (Gorishniy et al., 2025); (ii)
Small and Domain-Specific LLMs: Llama 3.3
70B (Meta, 2024), Gemma 4 31B (Gemma Team,
2026), GPT-OSS 120B (OpenAI, 2025), m1-7B (23K) (Huang et al., 2026), HuatuoGPT-o1-8B (Chen et al., 2025), Baichuan-M1-14B (Wang
et al., 2025), MedGemma-27B (Sellergren et al.,
2025), Qwen3.5-27B (Qwen Team, 2026a), and
QwQ-32B (Qwen Team, 2025b); (iii) Large and
Frontier LLMs: DeepSeek V4 Flash (DeepSeek-AI, 2026), Gemini 3.7 Flash (Google DeepMind,
2026), GLM-5.2 (Z.ai, 2026), GPT-5.6 Sol (Ope-nAI, 2026), Claude Opus 5 (Anthropic, 2026),
Grok 4.6 (SpaceXAI, 2026), Qwen 3.8 2.4T (Qwen
Team, 2026b), and MiniMax M2.7 (MiniMax,
2026); and (iv) Backbone and Interface Controls:
Qwen3-4B (Qwen Team, 2025a) under both text-only and agentic settings.
4.2
Main Results
At all metrics, TIR-EC beats ML and achieves
best or competitive scores with large frontier
LLMs with only 4B parameters. As shown in
Tab. 1, TIR-EC achieves the highest macro F1 of
all models and AUROC second to Opus 5. Its
advantage is largest on decompensation and revisit,
obtaining the best F1 on both tasks and the best
AUPRC on decompensation. Compared with its
own backbone, TIR-EC improves F1, AUPRC, and
AUROC on every task by a wide margin. Apart
from TIR-EC, only four frontier LLMs (GPT-5.6
Sol, Claude Opus 5, Grok 4.6, and Gemini 3.7
Flash) surpass the ML baselines in macro AUPRC
and AUROC, and all of them except Claude Opus
5 still fall behind these baselines in macro F1.
Existing LLMs struggle with decompensation
and revisit, and neither scale nor medical train-ing fixes this. On decompensation and revisit, the
baselines fail in two opposite ways. Most general-5

---

<!-- Page 6 -->

Disposition
Decompensation
Revisit
Macro avg.
Model
P
R
F1
AUPRC AUROC
P
R
F1
AUPRC AUROC
P
R
F1
AUPRC AUROC
F1
AUPRC AUROC
ML & DL Baselines
XGBoost
62.3 84.3 71.6
75.9
80.2
27.9
41.7 33.5
26.9
65.2
30.3 60.6 40.4
26.6
60.9
48.5
43.1
68.8
BEHRT
70.2 76.7 73.3
82.3
82.8
21.0
61.1 31.2
28.8
65.8
24.3 55.1 33.8
23.7
57.5
46.1
44.9
68.7
MC-BEC
70.5 77.5 73.8
82.6
83.0
20.4
55.6 29.9
33.0
64.0
22.3 51.0 31.1
27.8
59.3
44.9
47.8
68.8
TransformerEHR
66.1 68.3 67.2
68.1
72.2
24.3
25.0 24.7
19.6
53.6
21.4 63.3 32.0
21.2
52.6
41.3
36.3
59.5
TabM
76.1 62.5 68.7
76.9
79.8
19.1
72.2 30.2
29.7
66.1
22.4 34.7 27.2
23.9
55.5
42.0
43.5
67.1
Small & Domain-Specific LLMs
Llama 3.3 70B
56.4 93.8 70.4
65.7
72.5
40.0
5.6
9.8
24.1
58.4
14.3
8.2
10.4
18.5
44.7
30.2
36.1
58.5
Gemma 4 31B
78.2 71.7 74.8
81.3
84.4
66.7
11.1 19.1
29.8
61.7
21.4
6.1
9.5
24.2
57.7
34.5
45.1
67.9
GPT-OSS 120B
73.9 78.2 76.0
83.9
84.4
50.0
5.6
10.0
23.7
58.6
28.6
8.3
12.9
24.3
59.7
33.0
44.0
67.6
m1-7B (23K)
48.0 98.3 64.5
60.2
61.6
15.5
94.6 26.6
14.0
44.7
22.3 92.7 36.0
23.9
47.8
42.4
32.7
51.4
HuatuoGPT-o1-8B
48.8 96.6 64.9
53.2
56.9
20.6
44.6 28.2
17.2
54.7
24.0 85.3 37.5
21.5
51.2
43.5
30.6
54.3
Baichuan-M1-14B
59.8 85.7 70.4
65.9
72.9
26.8
54.1 35.9
21.0
61.5
22.5 93.6 36.3
22.5
48.1
47.5
36.5
60.8
MedGemma-27B
58.9 84.6 69.4
65.3
71.1
23.8
45.9 31.3
21.5
59.2
22.5 100.0 36.7
23.1
48.9
45.8
36.6
59.7
Qwen3.5-27B
62.1 95.1 75.2
61.5
72.5
16.5
90.5 28.0
24.5
56.9
26.2 67.0 37.6
27.8
57.1
46.9
37.9
62.2
QwQ-32B
58.4 85.9 69.5
61.9
68.9
15.1 100.0 26.2
19.2
53.6
22.4 97.2 36.4
22.5
50.3
44.0
34.5
57.6
Large & Frontier LLMs
DeepSeek V4 Flash
69.3 87.0 77.2
85.3
86.0
62.5
13.9 22.7
28.8
59.1
26.9 36.7 31.0
25.4
58.7
43.6
46.5
67.9
Gemini 3.7 Flash
78.4 78.8 78.6
87.1
88.4
40.0
33.3 36.4
37.4
64.0
66.7
4.1
7.7
33.9
64.8
40.9
52.8
72.4
GLM-5.2
76.1 78.3 77.2
84.3
85.4
50.0
11.1 18.2
28.3
59.2
29.6 32.7 31.1
26.1
58.3
42.2
46.2
67.6
GPT-5.6 Sol
83.5 71.7 77.1
88.9
89.2
83.3
13.9 23.8
37.6
69.2
33.3
2.0
3.9
31.4
62.5
34.9
52.6
73.6
Claude Opus 5
71.9 83.3 77.2
85.7
86.2
45.0
25.0 32.1
36.0
71.2
29.7 38.8 33.6
35.1
67.6
47.6
52.3
75.0
Grok 4.6
73.3 87.9 79.9
87.8
88.1
100.0
8.3
15.4
33.3
65.6
38.5 10.2 16.1
28.8
61.3
37.1
50.0
71.7
Qwen 3.8 2.4T
75.2 79.6 77.3
85.5
86.2
50.0
5.6
10.0
29.2
62.3
45.5 10.2 16.7
28.6
57.4
34.7
47.8
68.6
MiniMax M2.7
57.6 97.0 72.3
79.2
81.7
50.0
14.3 22.2
27.5
59.3
24.1 79.6 37.0
25.2
60.5
43.8
44.0
67.2
Qwen3 Backbone
Qwen3-4B Full Features
70.5 60.8 65.3
69.8
74.0
50.0
2.8
5.3
17.5
51.9
21.8 34.7 26.8
20.8
53.2
32.5
36.0
59.7
Qwen3-4B
66.0 71.3 68.5
69.0
73.6
35.3
16.7 22.6
23.9
59.4
18.3 22.5 20.2
21.0
54.6
37.1
38.0
62.5
TIR-EC Variants
w/o tree-guided selection 74.2 58.8 65.6
69.9
75.8
23.0
38.9 28.9
29.7
63.8
27.7 46.9 34.9
29.7
63.4
43.1
43.1
67.7
w/o teacher probability
75.1 75.4 75.3
83.8
83.7
33.3
41.7 37.0
30.4
63.4
39.0 32.7 35.6
29.4
63.4
49.3
47.9
70.2
w/o skill curriculum
73.3 72.1 72.7
81.7
82.4
26.3
41.7 32.3
31.7
67.3
26.5 71.4 38.7
29.0
64.3
47.9
47.5
71.3
TIR-EC (Qwen3-4B)
69.6 89.6 78.3
86.7
87.4
30.6
52.8 38.8
38.7
70.1
29.9 71.4 42.2
29.9
66.4
53.1
51.8
74.6
Table 1: Results on three emergency-care prediction tasks. All LLMs are evaluated in the same agentic feature
selection setup as TIR-EC, except Qwen’s "Full Features" rows intakes all features for comparison.
purpose LLMs, frontier models included, are too
conservative. They rarely predict a positive out-come, so their precision can be high while their
recall stays very low. Many medical and reasoning-oriented LLMs do the reverse, flagging almost ev-ery patient as positive, which gives high recall but
ranking quality that is often near chance. Medical
specialization does not help either, as we observe
that medical LLMs generally rank patients worse
than general-purpose models of similar size. In
contrast, TIR-EC alleviates both failure modes.
Both the feature selection and understanding
components of TIR-EC matter. Removing either
the tool-matching reward, which guides feature
selection, or the skill curriculum, which targets
feature understanding, lowers performance across
all three tasks. Removing the GBM probability
target mainly hurts ranking quality.
5
Analysis
5.1
Does TIR-EC better select features?
To separate selection from interpretation, we hold
the model fixed and vary only who chooses the
evidence. Under a budget of k feature groups, the
agent requests up to k groups and predicts from
what it retrieved. As a control, the same model
predicts from k groups drawn at random.
TIR-EC’s feature selection outperforms ran-dom selection at every budget, and the improve-ment is largest when the evidence is scarce (low
budget), as shown in Fig. 3 (a). Within only a few
picks, it comes close to the accuracy it reaches
with a full budget. The base model shows the re-verse pattern, as its own picks fall below random
selection beyond its first request.
We then remove the budget limit and compare
TIR-EC with open-weight general and medical
LLMs, in terms of accuracy against the number of
tool calls each model makes (Fig. 3 (b)). TIR-EC
attains the highest AUROC while issuing fewer
calls than most baselines; and models that call
more tools are not necessarily more accurate.
5.2
Does TIR-EC better interpret features?
To separate reading from selection, we give every
model the same k randomly drawn feature groups
for the same patients. Any difference in accuracy
6

---

<!-- Page 7 -->

1
2
3
4
5
6
7
8
9
10
11
12
budget k (groups the agent may request)
0.65
0.70
0.75
0.80
0.85
0.90
AUROC (disposition)
TIR-EC
Qwen3-4B
gain
loss
a
AUROC under a budget
own picks
random groups
2
4
6
8
10
12
mean tool calls, no budget  (fewer →)
0.50
0.55
0.60
0.65
0.70
0.75
Macro AUROC
better
b
AUROC vs. tool calls
open-weight
medical
params
4B
30B
1T
DSV4
GLM5.2
QwQ
Gemma 4
MedGemma
Qwen3.5
m1 (23K)
TIR-EC
Qwen3
Figure 3: Selective evidence acquisition. (a) Disposi-tion AUROC when the agent may request up to k feature
groups (solid) or is given k random groups (dotted). (b)
Macro AUROC versus mean tool calls per patient.
then comes from how the evidence is interpreted
(Fig. 5).
With a single group, TIR-EC is no better than its
base model. As groups are added, the two diverge:
TIR-EC improves steeply and nears its ceiling with
about half of the groups, while the base model
gains only slowly. TIR-EC’s advantage lies not
in reading any single measurement better, but in
combining many measurements into one judgment.
Medical-domain models do not show this ability.
5.3
Are feature selection and interpretation
independent abilities?
Sec. 5.1 and 5.2 left two observations about the
base model: its own choices are worse than random,
and it extracts little from additional evidence. We
ask whether these are connected. For each feature
group and each model, we measure two quantities:
how much the group improves that model’s own
predictions when present, and how often the model
requests the group under a budget of four. If selec-tion is guided by what a model can use, the two
should have a high correlation.
0.01
0.02
0.03
0.04
0.05
0.06
0.07
marginal gain in AUROC from having the group in context
0
20
40
60
80
100
% patients requesting it
Reading gates requesting (k = 4, 3 tasks)
Triage
Demographics
BP
HR
Labs
SpO2
Orders
Home meds
RR
Radiology
Temp
Problem list
Qwen3-4B (r = 0.24)
TIR-EC (r = 0.68)
Figure 4: Feature interpretation helps selection. Each
arrow is one feature group, from Qwen3-4B (tail) to
TIR-EC (head). Only commonly selected features are
shown. Lines: least-squares fit across groups.
1
3
6
9
12
k random groups (same for all models)
40
50
60
70
80
Macro AUROC (%)
TIR-EC
Qwen3-4B
MedGemma-27B
HuatuoGPT-o1-8B
m1-7B
a
Same evidence, better reading
Figure 5: Feature interpretation. Every model re-ceives the same k randomly drawn feature groups for
each patient. Lines show macro AUROC over the three
tasks, averaged over 10 random draws at each k.
As shown in Fig. 4, the base model barely re-quests the features it understands most. It requests
blood pressure (BP) for most patients even though
this is the group it benefits from least, and almost
never requests orders.
After training, requests
closely track usable value. TIR-EC asks for the
evidence it can turn into accuracy. Training also
changed what is usable. Nearly every group con-tributes more to TIR-EC than to its base model, and
requests shifted toward the groups that gained most.
As "orders" became more useful to the model, the
model went from almost never requesting it to re-questing it routinely. Therefore, interpretation and
selection improve together: as a group becomes
more useful to the agent, the agent asks for it more.
7

---

<!-- Page 8 -->

Demo
Triage
HR
BP
SpO2
RR
Temp
Orders
Labs
Rad
PMH
Meds
Waveform
Lab values
Order names
Diagnosis names
Med names
Rad impressions
Dispo
(n=100)
Decomp
(n=100)
Revisit
(n=100)
Demo
Triage
HR
BP
SpO2
RR
Temp
Orders
Labs
Rad
PMH
Meds
Demo
Triage
HR
BP
SpO2
RR
Temp
Orders
Labs
Rad
PMH
Meds
Waveform
Lab values
Order names
Diagnosis names
Med names
Rad impressions
Figure 6: Barcode plot of tool call (top features for
GBM) patterns for (Left) TIR-EC, (Middle) GBM,
(Right) Qwen-4B base.
5.4
Is TIR-EC merely mimicking the GBM
teacher?
Both of TIR-EC’s training signals come from a
tree teacher. Does TIR-EC simply reproduce the
teacher’s choices? To answer this, we visualize
tool calls that TIR-EC, the tree, and the base model
make for 100 patients per task (Fig. 6). The five
tools on the right return textual details and only the
LLMs can access them.
TIR-EC adapts its evidence to the task and to
the patient: the base model asks for everything,
and the tree always puts high importance on the
same few groups. TIR-EC keeps what the teacher
taught it. For each task, the groups the tree relies
on are among those TIR-EC requests most often. It
then goes further and opens the detailed tools the
tree cannot access. For disposition, for example,
both rely on the orders group, but TIR-EC also
reads which orders and diagnoses lie behind it.
5.5
Case Study
How do the advantages of TIR-EC show up for in-dividual patients? Table 2 compares TIR-EC with
GPT-5.6 Sol, the strongest model on disposition,
on two illustrative cases. In the first case, an older
woman with an ankle fracture has one abnormal lab
value and otherwise stable findings. GPT-5.6 Sol
anchors on the fracture and the low hemoglobin
and predicts admission. TIR-EC weighs the same
Case 1: Risk assessment beyond isolated abnormalities
Patient
Woman aged 69; ankle fracture. Predict admission
at 2 h. Stable vital signs; Hb 11.4 g/dL (low);
diagnostic testing and pain relief.
GPT Sol
“The fracture and low hemoglobin could raise concern
in an older patient. Weighting these findings above
stable vital signs and supportive treatment could
favor admission.”
<answer>0.85</answer>
×
Our Model
“While the patient has a fracture, the lab values are
mostly normal [. . . ] The orders are focused on
diagnostic and supportive care rather than
admission-level interventions.”
<answer>0.29</answer>
✓
Outcome
Discharged home.
Case 2: More efficient retrieval of task-relevant evidence
Patient
Man aged 46; motor vehicle crash. Stable HR,
oxygenation, and MAP; predict deterioration in 60
min.
GPT Sol
8 calls: HR, BP, SpO2; then orders, labs,
radiology, RR, and waveforms.
“Stable physiology could support low risk after a
broader review of the trauma work-up.”
<answer>0.10</answer>
✓
Our Model
3 calls: HR →SpO2 →BP →stop.
“The MAP is stable, and oxygenation is adequate.”
<answer>0.10</answer>
✓
Outcome
No deterioration in the next 60 min.
Table 2: Case study of TIR-EC versus GPT.
abnormalities against the rest of the record, which
are mostly normal labs and orders aimed at diag-nosis and pain relief rather than inpatient care. It
then predicts discharge, which matches the out-come. This shows that TIR-EC judges risk from
the whole record rather than only from its most
alarming finding, which is the feature integration
ability measured in Sec. 5.2. In the second case,
a man arrives after a motor vehicle crash with sta-ble vital signs. Both models begin by checking
the same vital signs and both correctly predict no
deterioration. TIR-EC stops once those signs are
reassuring. GPT-5.6 Sol goes on to review orders,
labs, imaging, and waveforms before reaching the
same answer. TIR-EC requests enough evidence
rather than exhausting the feature list, illustrating
the selective acquisition measured in 5.1.
6
Conclusion
We traced LLMs’ underperformance on EHR-based emergency care prediction to poor feature
selection and unreliable numerical interpretation.
We proposed TIR-EC, which learns to select EHR
8

---

<!-- Page 9 -->

features as tools through tree-guided reinforcement
learning and distills clinical skills into the model
via a reverse curriculum. A 4B TIR-EC agent out-performs conventional ML baselines and is compet-itive with much larger frontier LLMs. Our analysis
also shows that feature selection and interpretation
improve together.
7
Limitations
Single-dataset evaluation.
Our experiments are
conducted on MC-MED, which provides a rich
multimodal view of emergency care but represents
a particular data collection setting and clinical
workflow. Hospitals may differ in patient pop-ulations, measurement practices, documentation
styles, and available data sources. As a result, the
learned evidence-selection policy and risk interpre-tation may not transfer directly to other institutions.
External validation across health systems is an im-portant next step.
Task and label dependence.
We study three
post-arrival prediction tasks: disposition, decom-pensation, and revisit. These outcomes cover dif-ferent stages of emergency care, but they do not
represent the full range of clinical decisions. Some
labels, especially disposition and revisit, can also
reflect local practice patterns, resource availability,
and downstream care in addition to patient physi-ology. Extending TIR-EC to other outcomes and
prediction horizons would provide a broader test of
its generality.
Dependence on tree-guided supervision.
TIR-EC uses tree models to provide task-level guidance
for evidence selection and graded prediction sig-nals during training. This supervision is useful
because it transfers data-driven statistical structure
into the LLM, but it can also inherit dataset-specific
correlations from the teacher model. In addition,
our function-matching target identifies informative
evidence sources at the task level rather than speci-fying an optimal retrieval path for every individual
patient. Future work may study more adaptive or
patient-specific forms of supervision.
Tool interface design.
Our agent operates over
a predefined set of clinical functions that expose
different parts of the patient record. This design
makes evidence acquisition explicit and measur-able, but real EHR systems differ substantially
in data schemas, tool granularity, and access con-straints. Deploying the same policy in another sys-tem may therefore require remapping or redesign-ing the available functions, even when the underly-ing prediction task remains unchanged.
Residual numerical reasoning errors.
Training
improves how the model combines numerical evi-dence at the population level, but it does not guaran-tee correct numerical reasoning for every trajectory.
Our analysis still finds occasional cases in which
values are retrieved correctly but compared with a
threshold in the wrong direction. Such local errors
are especially important in clinical applications and
suggest that learned numerical interpretation may
benefit from additional verification mechanisms.
Retrospective evaluation.
Our results measure
predictive performance and tool-use behavior on
retrospective records. They do not establish that
the system improves clinician decisions, workflow
efficiency, or patient outcomes when used prospec-tively. Clinical deployment would require prospec-tive evaluation under real workflow constraints, in-cluding calibration, latency, alert burden, and hu-man interaction with model outputs.
8
Ethical Considerations
TIR-EC is developed as a research framework for
studying evidence selection and prediction from
electronic health records.
The reported results
should not be interpreted as evidence that the sys-tem is ready for direct use in patient care.
Clinical safety.
Incorrect predictions may lead
to inappropriate escalation or false reassurance if
model outputs are used without review. This risk
is particularly relevant because strong aggregate
performance does not eliminate individual failures,
including the numerical interpretation errors ob-served in our trajectory analysis. Any clinical use
would require independent validation, calibrated
decision thresholds, appropriate human oversight,
and mechanisms for detecting unreliable outputs.
Bias and distribution shift.
Clinical records and
outcome labels reflect both patient conditions and
the health-care processes that produced them. As a
result, learned prediction patterns may reproduce
differences in access, treatment, documentation, or
resource use across patient groups and institutions.
Tree-guided supervision does not remove this issue
and may transfer such correlations into the trained
policy. Deployment therefore requires subgroup
9

---

<!-- Page 10 -->

evaluation and continued monitoring under the tar-get population and clinical setting.
Interpretability of agent behavior.
TIR-EC
produces observable tool calls and short natural-language reasoning, which can help inspect what
evidence the model used. However, these trajecto-ries should not be treated as faithful explanations.
For clinical use, evidence provenance and verifi-able checks should be preferred over relying on
generated rationales alone.
Intended use.
The goal of this work is to study
how reinforcement learning can improve evidence
acquisition and interpretation for clinical predic-tion. We do not recommend using TIR-EC as a
substitute for clinician judgment or as a standalone
basis for admission or discharge decisions.
Acknowledgments
This work was supported in part by the U.S. Na-tional Science Foundation (NSF) under grants IIS-2047843, IIS-2435746, and IIS-2437621, as well
as the University of Michigan MIDAS PODS Grant
Award. The views and conclusions contained in
this document are those of the authors and should
not be interpreted as representing the official poli-cies, either expressed or implied, of the NSF. This
research was also partly supported by the Intramu-ral Research Program of the National Institutes of
Health (NIH). The contributions of the NIH au-thor(s) are considered Works of the United States
Government. This research was also partially sup-ported by the NIH Pathway to Independence Award
K99LM014903 (Q.J.). The findings and conclu-sions presented in this paper are those of the au-thor(s) and do not necessarily reflect the views of
the NIH or the U.S. Department of Health and Hu-man Services.
References
Juan Miguel Lopez Alcaraz, Hjalmar Bouma, and Nils
Strodthoff. 2025. Enhancing clinical decision sup-port with physiological waveforms—a multimodal
benchmark in emergency care. Computers in biology
and medicine, 192:110196.
Anthropic. 2026. Introducing Claude Opus 5. Accessed
October 12, 2026.
Lang Cao, Qingyu Chen, and Yue Guo. 2026. Ehr-rag:
Bridging long-horizon structured electronic health
records and large language models via enhanced
retrieval-augmented generation.
arXiv preprint
arXiv:2601.21340.
Canyu Chen, Jian Yu, Shan Chen, Che Liu, Zhongwei
Wan, Shuang Zhou, Yuan Luo, Rui Zhang, Danielle
Bitterman, Fei Wang, et al. 2026. Clinicalbench: Can
llms beat traditional ml models in clinical prediction?
In Proceedings of the 32nd ACM SIGKDD Confer-ence on Knowledge Discovery and Data Mining V. 2,
pages 10567–10577.
Emma Chen, Aman Kansal, Julie Chen, Boyang Tom
Jin, Julia Reisler, David E Kim, and Pranav Rajpurkar.
2023. Multimodal clinical benchmark for emergency
care (mc-bec): A comprehensive benchmark for eval-uating foundation models in emergency medicine.
Advances in Neural Information Processing Systems,
36:45794–45811.
Junying Chen, Zhenyang Cai, Ke Ji, Xidong Wang,
Wanlong Liu, Rongsheng Wang, and Benyou Wang.
2025.
Towards medical complex reasoning with
LLMs through medical verifiable problems. In Find-ings of the Association for Computational Linguis-tics: ACL 2025, pages 14552–14573. Association for
Computational Linguistics.
Tianqi Chen and Carlos Guestrin. 2016. XGBoost: A
scalable tree boosting system. In Proceedings of
the 22nd ACM SIGKDD International Conference
on Knowledge Discovery and Data Mining, pages
785–794. ACM.
Cansu Colakca, Mehmet Ergın, Habibe Selmin Ozensoy,
Alp Sener, Selahattin Guru, and Ayhan Ozhasenekler.
2024. Emergency department triaging using chat-gpt based on emergency severity index principles: a
cross-sectional study. Scientific reports, 14(1):22106.
Limei Cui, Mengting Wang, Ye Xu, Wei Wei, and Xue-hong Zhao. 2026. Diagnostic accuracy of large lan-guage models for emergency department triage: a
systematic review and meta-analysis. BMC Emer-gency Medicine.
DeepSeek-AI. 2026. DeepSeek-V4: Towards highly
efficient million-token context intelligence.
Gemma Team. 2026.
Gemma 4 technical report.
Preprint, arXiv:2607.02770.
Google DeepMind. 2026. Gemini 3.7 Flash model card.
Accessed October 12, 2026.
Yury Gorishniy, Akim Kotelnikov, and Artem Babenko.
2025. TabM: Advancing tabular deep learning with
parameter-efficient ensembling. In The Thirteenth In-ternational Conference on Learning Representations.
Xiaoke Huang, Juncheng Wu, Hui Liu, Xianfeng Tang,
and Yuyin Zhou. 2026. m1: Unleash the potential
of test-time scaling for medical reasoning with large
language models. In Proceedings of the Fifth Ma-chine Learning for Health Symposium, volume 297
of Proceedings of Machine Learning Research, pages
369–383. PMLR.
10

---

<!-- Page 11 -->

Aman Kansal, Emma Chen, Boyang Tom Jin, Pranav
Rajpurkar, and David A Kim. 2025. Mc-med, multi-modal clinical monitoring in the emergency depart-ment. Scientific Data, 12(1):1094.
Maya Kruse, Shiyue Hu, Nicholas Derby, Yifu Wu,
Samantha Stonbraker, Bingsheng Yao, Dakuo Wang,
Elizabeth M Goldberg, and Yanjun Gao. 2025. Large
language models with temporal reasoning for lon-gitudinal clinical summarization and prediction. In
EMNLP (Findings), pages 20715–20735.
Xuefeng Li, Haoyang Zou, and Pengfei Liu. 2025.
ToRL: Scaling tool-integrated RL.
Preprint,
arXiv:2503.23383.
Yikuan Li, Shishir Rao, José Roberto Ayala Solares,
Abdelaali Hassaine, Rema Ramakrishnan, Dexter
Canoy, Yajie Zhu, Kazem Rahimi, and Gholam-reza Salimi-Khorshidi. 2020. BEHRT: Transformer
for electronic health records.
Scientific Reports,
10(1):7155.
Meta. 2024. Llama 3.3 70B Instruct model card. Ac-cessed October 12, 2026.
MiniMax. 2026. The MiniMax-M2 series: Mini ac-tivations unleashing max real-world intelligence.
Preprint, arXiv:2605.26494.
Arya
Hadizadeh
Moghaddam,
Drew
Ross,
Mohsen
Nayebi
Kerdabadi,
Dongjie
Wang,
and Zijun Yao. 2026. Reprompt: Recurrent prompt
tuning for integrating structured ehr encoders
with large language models.
In Findings of the
Association for Computational Linguistics: ACL
2026, pages 26766–26778.
Alexey Natekin and Alois Knoll. 2013. Gradient boost-ing machines, a tutorial. Frontiers in neurorobotics,
7:21.
OpenAI. 2025. gpt-oss-120b & gpt-oss-20b model card.
Preprint, arXiv:2508.10925.
OpenAI. 2026. GPT-5.6 system card. Accessed Octo-ber 12, 2026.
Shishir G Patil, Tianjun Zhang, Xin Wang, and Joseph E
Gonzalez. 2024.
Gorilla: Large language model
connected with massive apis. Advances in Neural
Information Processing Systems, 37:126544–126565.
Yujia Qin, Shihao Liang, Yining Ye, Kunlun Zhu, Lan
Yan, Yaxi Lu, Yankai Lin, Xin Cong, Xiangru Tang,
Bill Qian, et al. 2024. Toolllm: Facilitating large
language models to master 16000+ real-world apis.
In International Conference on Learning Representa-tions, volume 2024, pages 9695–9717.
Qwen Team. 2025a. Qwen3 technical report. Preprint,
arXiv:2505.09388.
Qwen Team. 2025b. QwQ-32B: Embracing the power
of reinforcement learning.
Qwen Team. 2026a. Qwen3.5: Towards native multi-modal agents.
Qwen Team. 2026b. Qwen3.8-Max: A new bar for
coding and cowork.
Laila Rasmy, Yang Xiang, Ziqian Xie, Cui Tao, and
Degui Zhi. 2021. Med-bert: pretrained contextual-ized embeddings on large-scale structured electronic
health records for disease prediction. NPJ digital
medicine, 4(1):86.
Aida Sanatizadeh, Sorouralsadat Fatemi, Reza Mousavi,
and Ahmed Abbasi. 2026. Generalization or mem-orization? multi-agent vs. baseline llms and automl
models for tabular classification.
In Findings of
the Association for Computational Linguistics: ACL
2026, pages 40099–40132.
Joshua Sebastian, Karma Tobden, and KMA Solaiman.
2025. Llm-assisted emergency triage benchmark:
Bridging hospital-rich and mci-like field simulation.
arXiv preprint arXiv:2509.26351.
Andrew Sellergren, Sahar Kazemzadeh, Tiam Jaroensri,
Atilla Kiraly, Madeleine Traverse, Timo Kohlberger,
Shawn Xu, Fayaz Jamil, Cían Hughes, Charles Lau,
et al. 2025. MedGemma technical report. arXiv
preprint arXiv:2507.05201.
Zhihong Shao, Peiyi Wang, Qihao Zhu, Runxin Xu,
Junxiao Song, Xiao Bi, Haowei Zhang, Mingchuan
Zhang, YK Li, Yang Wu, et al. 2024. Deepseekmath:
Pushing the limits of mathematical reasoning in open
language models. arXiv preprint arXiv:2402.03300.
Wenqi Shi, Ran Xu, Yuchen Zhuang, Yue Yu, Jieyu
Zhang, Hang Wu, Yuanda Zhu, Joyce C Ho, Carl
Yang, and May Dongmei Wang. 2024. Ehragent:
Code empowers large language models for few-shot complex tabular reasoning on electronic health
records. In Proceedings of the 2024 Conference on
Empirical Methods in Natural Language Processing,
pages 22315–22339.
Benjamin Shickel, Patrick James Tighe, Azra Bihorac,
and Parisa Rashidi. 2017. Deep ehr: a survey of
recent advances in deep learning techniques for elec-tronic health record (ehr) analysis. IEEE journal of
biomedical and health informatics, 22(5):1589–1604.
KMA Solaiman, Joshua Sebastian, and Karma Tob-den. 2026. Benchmarking early deterioration pre-diction across hospital-rich and mci-like emergency
triage under constrained sensing.
arXiv preprint
arXiv:2602.20168.
SpaceXAI. 2026.
Introducing Grok 4.6.
Accessed
October 12, 2026.
Ethan Steinberg, Ken Jung, Jason A Fries, Conor K
Corbin, Stephen R Pfohl, and Nigam H Shah. 2021.
Language models are an effective representation
learning technique for electronic health record data.
Journal of biomedical informatics, 113:103637.
11

---

<!-- Page 12 -->

Liwen Sun, Abhineet Agarwal, Aaron Kornblith, Bin
Yu, and Chenyan Xiong. 2024.
ED-copilot: Re-duce emergency department wait time with language
model diagnostic assistance. In Forty-first Interna-tional Conference on Machine Learning.
Bingning Wang, Haizhou Zhao, Huozhi Zhou, Liang
Song, Mingyu Xu, Wei Cheng, Xiangrong Zeng, Yu-peng Zhang, Yuqi Huo, Zecheng Wang, Zhengyun
Zhao, et al. 2025. Baichuan-M1: Pushing the med-ical capability of large language models.
arXiv
preprint arXiv:2502.12671.
Michael Wornow, Rahul Thapa, Ethan Steinberg, Jason
Fries, and Nigam Shah. 2023. Ehrshot: An ehr bench-mark for few-shot evaluation of foundation models.
Advances in Neural Information Processing Systems,
36:67125–67137.
Chaoyi Wu, Pengcheng Qiu, Jinxin Liu, Hongfei Gu,
Na Li, Ya Zhang, Yanfeng Wang, and Weidi Xie.
2025. Towards evaluating and building versatile large
language models for medicine. npj Digital Medicine,
8(1):58.
Feng Xie, Jun Zhou, Jin Wee Lee, Mingrui Tan, Siqi
Li, Logasan S/O Rajnthern, Marcel Lucas Chee, Bib-has Chakraborty, An-Kwok Ian Wong, Alon Dagan,
et al. 2022. Benchmarking emergency department
prediction models with machine learning and public
electronic health records. Scientific Data, 9(1):658.
Ran Xu, Jingjing Chen, Jiayu Ye, Yu Wu, Jun Yan,
Carl Yang, and Hongkun Yu. 2026. Incentivizing
agentic reasoning in llm judges via tool-integrated
reinforcement learning. In International Conference
on Learning Representations, volume 2026, pages
156446–156468.
Zhichao Yang, Avijit Mitra, Weisong Liu, Dan
Berlowitz, and Hong Yu. 2023.
TransformEHR:
Transformer-based
encoder-decoder
generative
model to enhance prediction of disease out-comes using electronic health records.
Nature
Communications, 14(1):7857.
Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak
Shafran, Karthik R Narasimhan, and Yuan Cao. 2023.
React: Synergizing reasoning and acting in language
models. In The Eleventh International Conference
on Learning Representations.
Qiying Yu, Zheng Zhang, Ruofei Zhu, Yufeng Yuan,
Xiaochen Zuo, Yu Yue, Weinan Dai, Tiantian Fan,
Gaohong Liu, Lingjun Liu, et al. 2025. Dapo: An
open-source llm reinforcement learning system at
scale. Advances in Neural Information Processing
Systems, 38:113222–113244.
Z.ai. 2026. GLM-5.2: Built for long-horizon tasks.
Accessed October 12, 2026.
12

---

<!-- Page 13 -->

Appendix
A
Experimental Details
A.1
Benchmark Datasets.
We conduct our experiments on MC-MED (Kansal
et al., 2025), a multi-modal emergency-care dataset
containing 118,385 adult emergency-department
visits from 70,545 patients. We use the patient-disjoint chronological split, with 78%, 11%, and
11% of the patients assigned to the training, val-idation, and test sets, respectively. The available
encounter data include demographics, triage infor-mation, chief complaints, prior diagnoses, home
medications, orders, laboratory results, radiology
reports, continuously monitored physiological mea-surements, and waveform-availability summaries.
For each prediction instance, we retain only evi-dence observed by the task-specific cutoff. Here
we consider three binary prediction tasks: dispo-sition, which predicts admission versus discharge
at 1, 2, or 4 hours after arrival; decompensation,
which predicts whether an initially stable patient
will develop heart rate above 110, mean arterial
pressure below 65, or oxygen saturation below 90%
within the following 60, 90, or 120 minutes after
a 15-minute assessment period; and revisit, which
predicts whether a discharged patient will return to
the emergency department within 3, 7, or 14 days.
Each encounter–cutoff or encounter–horizon pair
is treated as one prediction instance.
A.2
Implementation Details.
We use Qwen3-4B (Qwen Team, 2025a) without
thinking mode as the backbone and train one shared
policy across the three prediction tasks. Multi-turn
tool interaction and reinforcement learning are im-plemented with verl, verl-tool, and vLLM. We sam-ple 10,000 training instances for disposition, de-compensation, and revisit. At each optimizer step,
a batch of 64 prompts generates G = 8 trajectories
per prompt, with the actor micro-batch size set to
1 per GPU. We train for 500 optimizer steps with
a learning rate of 1 × 10−6. The allowable prompt
and response lengths are up to 6,144 and 8,192
tokens, and each trajectory may make at most 12
clinical-function calls. For policy optimization, we
set ϵlow = 0.2, ϵhigh = 0.28, the KL coefficient
β = 10−4, and the entropy coefficient η = 10−4.
For reward computation, we use α = 0.7 to com-bine prediction and function-matching rewards,
with (λf, λc, λe) = (0.1, 0.8, 0.1) for format, cor-rectness, and execution rewards. During training,
clinical-skill sentences are fully retained for the
first 20 steps, after which their retention probabil-ity decreases by 0.05 every 20 steps and reaches
zero after step 400. Validation and test prompts
do not contain these skill sentences.
We sam-ple training trajectories with temperature 1.0 and
top-p 1.0, and use greedy decoding for evaluation.
Checkpoints are saved every 10 steps, and the task-specific checkpoint is selected according to valida-tion F1. All training experiments are conducted on
4 NVIDIA H100 80GB GPUs.
B
Tool-Use Training Details
B.1
RL Training with GRPO
We optimize the policy with Group Relative Pol-icy Optimization (GRPO) (Shao et al., 2024). For
each case, the current policy samples a group of G
trajectories and evaluates them with Eq. 7.
Group-relative advantage.
Let µR and σR be
the mean and standard deviation of the G rewards
for the same case. We assign trajectory i the stan-dardized advantage
Ai = R(τi) −µR
σR + ϵ
.
(9)
This compares alternative evidence paths for one
patient and avoids training a separate value model.
Policy objective.
For token zi,t generated by the
policy, let ρi,t = πθ(zi,t | zi,<t)/πold(zi,t | zi,<t).
Following DAPO (Yu et al., 2025), we use asym-metric clipping, ¯ρi,t = clip(ρi,t, 1−ϵl, 1+ϵh), and
aggregate the loss over generated tokens:
LRL = −
1
P
i,t mi,t
X
i,t
mi,t min(ρi,tAi, ¯ρi,tAi)
+ βDKL −ηH,
(10)
where mi,t selects valid tokens generated by the
model. Function observations are masked because
the environment, not the policy, produces them;
overlong trajectories are also masked. The upper
clipping range is larger than the lower range, fol-lowing DAPO, while β and η control KL regular-ization and entropy.
B.2
TIR Rollout
Figure 7 summarizes the interaction contract used
during rollout. It is an explanatory template rather
than a verbatim copy of the runtime prompt; each
13

---

<!-- Page 14 -->

General Prompt Template for TIR Rollout
Available Tools
[Tool descriptions are inserted here.] Each tool retrieves one type of clinical evidence for the current patient using
only records available by the cutoff.
Steps for Each Turn
1. Assess the evidence. Review the initial patient view and all observations returned so far. Identify what evidence
is still needed for the prediction.
2. Decide on tool use. If important evidence is missing, select one relevant tool. Otherwise, stop calling tools.
3. Update or answer. Interpret the new observation, revise the evidence assessment, and either continue the
interaction or return the final probability.
Output Format
Reasoning (untagged): concise evidence assessment or next-step plan.
<tool_call> {"name": "tool_name", "arguments": {}} </tool_call>
<tool_response> returned evidence </tool_response> (inserted by the environment)
<answer>p</answer> where 0 ≤p ≤1.
Important Notes
Use a small number of relevant tools rather than querying every source. Treat an empty result as evidence. Emit the
final answer exactly once and place no text after it.
Figure 7: General prompt template and interaction protocol for TIR rollout. The figure summarizes the decision
process rather than reproducing the runtime prompt verbatim. Blue denotes model reasoning, green a tool call,
brown an environment observation, and purple the final prediction.
task inserts its outcome definition, cutoff, horizon,
and tool descriptions. The interface contains sum-mary tools for broad signals and detail tools for
measured values or clinical text. The model can
therefore inspect compact evidence first and request
the underlying record only when needed.
The model receives x0 and the function schemas,
but not a serialized copy of E≤c. It may write a
short plan in natural language and then emit one
<tool_call> block containing a JSON function
name and an empty argument object.
We dis-able native thinking mode, so reasoning is not
wrapped in a <think> tag. Generation pauses at
the closing function call tag. The environment
parses the call, runs it on the record available by
the cutoff, and appends the result as a user mes-sage inside <tool_response>. The model can
then revise its plan and request another source.
The interaction ends when the model emits one
<answer>p</answer> block or reaches the call
budget K. Empty observations are preserved be-cause a test or order that is absent by the cutoff can
be informative. The prompt asks the model to stop
early when further evidence is unlikely to change
the prediction.
14

---

<!-- Page 15 -->

C
Prompts and Clinical Tools
This section documents the prompts and tool interface used by TIR-EC. We separate the shared in-structions, task definitions, training-time skills, and tool catalog. The prompt cards consolidate repeated
instructions for readability while preserving the task definitions, numerical thresholds, and output contract.
Bracketed fields are filled for each case; they are not patient examples. Appendix B.2 describes how these
components form a multi-turn interaction.
C.1
Shared Prediction Prompt
The system message combines shared evidence-use instructions with one task definition from Ap-pendix C.2. The chat template supplies the function names, descriptions, and argument schemas. The
user message supplies the cutoff, horizon, and initial patient view, followed by the probability-output
instruction. During training, the retained skill sentences are appended to this user message; evaluation
omits them.
Shared System Instructions
You evaluate an emergency-department encounter using the evidence available at the specified cutoff. You receive an initial
patient view, a prediction task, and clinical tools for requesting additional evidence.
Available Tools
[Function names, descriptions, and schemas from Appendix C.4.] Each tool has a single purpose and takes no arguments.
The environment supplies the current case and cutoff.
Evidence Use
Reason only from the initial view and observations returned by the tools. Do not invent measurements, findings, or events.
Treat an empty response as informative rather than filling in missing values. Use the evidence available by the cutoff to
predict the specified outcome; do not treat a future event as an observed fact.
Steps for Each Turn
1. Review the available evidence and identify what is still needed.
2. Select a relevant tool, or stop if further evidence is unlikely to change the prediction. Prefer a few targeted calls to an
exhaustive search.
3. Interpret the returned evidence before deciding whether to call another tool or answer. Do not repeat the same
unsuccessful or empty call.
Interaction and Output
You may write short, untagged reasoning between calls. Make at most [tool budget] calls; the experiments use a budget of
12. Keep a turn available for the final answer.
<tool_call>{"name": "tool_name", "arguments": {}}</tool_call>
The environment returns the observation inside <tool_response>... </tool_response>.
Finish with exactly one <answer>p</answer>, where p ∈[0, 1] is the probability of the positive outcome. Put no text
after this block.
Initial User Message
Case Context
Case ID: [identifier]
Cutoff: [timestamp]
Horizon: [task horizon]
Initial Patient View
Demographics: [age, gender, race, payor, and arrival mode]
Triage Vitals: [temperature, HR, RR, BP/MAP, SpO2, and acuity]
Chief Complaint: [presenting complaint]
Prediction Request
No external prediction has been provided. Use the available tools to gather additional evidence, then return the probability
of [admission / decompensation / revisit]. Write a decimal number between 0 and 1 inside the final <answer> block, not a
category word.
15

---

<!-- Page 16 -->

C.2
Task-Specific Prompts
The following task definitions accompany the shared instructions. The probability requirement takes
precedence over categorical answer examples in the underlying task templates. Native thinking mode is
disabled: the model may still reason in ordinary text, but no <think> block is required.
Disposition Prediction
Task
Predict whether this patient will be admitted from the emergency department or discharged home, using evidence available
at the cutoff.
Cutoff and Outcome
The cutoff is 1, 2, or 4 hours after arrival, as specified in the user message. Admission includes an inpatient bed, observation,
or ICU. Discharge means being sent home directly from the emergency department.
Output
Return the probability of admission as <answer>p</answer>.
Decompensation Prediction
Task
Predict an acute decompensation event in the specified window after the cutoff.
Cutoff and Outcome
The cutoff is 15 minutes after room assignment. The prediction window is the following 60, 90, or 120 minutes. An event
is the first occurrence of any of: heart rate > 110 beats/min, mean arterial pressure < 65 mmHg, or SpO2 < 90%.
Interpretation
These thresholds define the future outcome, not a test of whether the patient is unstable at the cutoff. Forecast from the
observed physiological trajectory, treatments, and clinical state.
Output
Return the probability of decompensation within the stated window as <answer>p</answer>.
Revisit Prediction
Task
Predict whether a discharged patient will return to the emergency department within the specified follow-up window.
Cutoff and Outcome
The cutoff is departure from the index visit. The follow-up window is 3, 7, or 14 days after departure. The positive outcome
is a new emergency-department visit within that window.
Interpretation
Use the index encounter and available history. New events after discharge are not available. The absence of acute findings
at discharge does not by itself rule out a revisit; unresolved symptoms and other incompletely observed factors may still
matter.
Output
Return the probability of revisit as <answer>p</answer>.
Text-only comparison.
The text-only baseline replaces tool access with clinical data placed directly in
the user message. Its instructions state that no tools are available and ask the model to reason over the
supplied record before returning the task prediction. This changes how evidence is provided; it is not an
additional component of TIR-EC.
16

---

<!-- Page 17 -->

C.3
Training-Time Skill Prompts
The curriculum supplies disposition and decompensation skills, but no additional revisit skill. These cards
group the runtime sentences by purpose. During training, sentences are sampled independently, kept
in order, and shared across a case’s rollout group. Evaluation uses no skills. The numerical rules are
benchmark-specific training guidance, not clinical recommendations or definitions of the outcome.
Disposition Skill
Select Evidence
Request get_order_counts for the total and category breakdown of orders, and get_med_counts for home-medication
burden. Use the triage values already shown instead of requesting them again.
Interpret the Pace of Care
Interpret order counts relative to the time since arrival. A typical total is roughly 12 orders at one hour and 20 at four hours.
Calculate orders per hour: a moderate total at four hours represents a slow work-up and leans toward discharge, whereas
the same total at one hour is less informative.
Combine Counts and History
More than approximately five medication orders together with more than 34 total orders leans toward admission. More
than approximately 30 total orders also leans toward admission without home medications.
The presence of home medications and more than approximately four orders per hour leans toward admission even when
the total is small. No home medications, at most approximately 22 total orders, and at most four laboratory orders leans
toward discharge.
A greater home-medication burden leans toward admission; older age provides only a mild upward adjustment.
Read Order Categories
Explicitly identify Code Status, Blood Bank, Nursing Transfusion, or REHAB categories when present; the skill treats
them as strong admission signals. A Diet order is a weak signal and should receive little weight.
Keep Claims Grounded
Do not base disposition primarily on triage vital signs. Never infer disposition from race or ethnicity. Support severity
claims with retrieved counts or categories; state plainly when the work-up is unremarkable for the horizon.
Decompensation Skill
Select Evidence
Request get_vital_hr, get_vital_spo2, get_vital_bp, and get_vital_rr when the corresponding measurements
are needed. These tools return minimum, maximum, mean, and last values. Inspect peak HR, lowest SpO2, lowest MAP,
and peak RR: averages can hide abnormal readings.
Compare Values Explicitly
Before calling a value abnormal, state the measurement and its reference range. The skill uses HR outside 60–100
beats/min, SpO2 < 94%, RR outside 12–20 breaths/min, MAP < 65 mmHg, SBP < 100 mmHg, or temperature outside
36–38 ◦C. Do not use terms such as hypoxia, tachycardia, or hypotension without a supporting comparison.
Combine Physiological Signals
Low risk: peak HR ≤95, lowest SpO2 ≥94%, and lowest MAP > 77 mmHg. The skill identifies this group as common
and below the overall event rate.
Elevated risk: peak HR > 100 or lowest SpO2 < 94%, together with at least two abnormalities among HR > 100,
SpO2 < 94%, MAP < 70 mmHg, and RR > 22.
Highest risk: the elevated-risk conditions hold, and mean HR > 102 or lowest SpO2 ≤92%.
Avoid Unsupported Shortcuts
ESI 2 alone is not a high-risk finding. Do not infer physiological risk from monitoring volume, race, or ethnicity. Normal
current vital signs imply lower risk, not zero future risk; the outcome concerns the window after the cutoff.
Keep Claims Grounded
Support each risk claim with a retrieved value. State plainly when all measurements fall within their reference ranges.
17

---

<!-- Page 18 -->

C.4
Clinical Tool Catalog and Responses
The interface exposes 18 functions: 12 structured-summary functions and 6 functions for detailed values or text. All use an empty
argument object. The environment binds the case identifier, cutoff, and task, so the model chooses an evidence source rather than
writing a database query. Detailed-value and text functions are excluded from the function-matching reward. Demographics and
triage measurements are already present in the initial view and are also excluded from that reward comparison.
Structured-Summary Tools
Function
Returned Evidence
get_vital_hr
Heart-rate minimum, maximum, mean, last value, and number of measurements.
get_vital_spo2
The same statistics for oxygen saturation.
get_vital_bp
Separate statistics for mean, systolic, and diastolic blood pressure.
get_vital_rr
Respiratory-rate statistics.
get_vital_temp
Temperature statistics.
get_triage_vitals
Triage temperature, HR, RR, SpO2, SBP, DBP, and acuity.
get_order_counts
Total number of orders and counts by order type.
get_lab_counts
Number of laboratory component results, distinct panels, and results with an
abnormality flag.
get_pmh_counts
Total prior-history records, number of top categories shown, and number of recent
distinct categories in the history digest.
get_med_counts
Total active home-medication records, number of classes shown, and number of
recent distinct medications in the digest.
get_rad_counts
Number of radiology studies and number with an impression.
get_demographics
Age, gender, race, ethnicity, arrival mode, payor, and chief complaint.
Detailed-Value and Text Tools
Function
Returned Evidence
get_waveform_intensity
Precomputed waveform duration and segment count for each channel type; no raw
waveform signal.
get_lab_values
Up to 24 most recent results: panel, component, value, units, abnormality flag, and
result time.
get_orders_detail
Up to 15 most frequent procedure names and their counts.
get_diagnoses_detail
Up to 10 frequent prior comorbidity categories with counts, followed by up to 10
additional recent distinct categories.
get_medications_detail
Up to 10 recent distinct home medications and their medication classes.
get_rad_impressions
Radiology study names, de-identified impression text, and result times.
Time and content restrictions.
Timestamped records are filtered by availability: physiological measurements use
measurement time, orders use order time, and laboratories and radiology use result time. Prior diagnoses and home medications
use their recorded dates; home medications must be active at the cutoff. Final disposition, lengths of stay, and subsequent-visit
outcomes are not returned. For disposition, explicit admission, bed-request, and ward-transfer orders are filtered from the
order tools. Waveform availability is a precomputed encounter-level summary without per-segment time anchors, rather than a
time-resolved signal.
Observation rendering.
Results are rendered as key–value pairs, a summary table, or a table of records. A response
header identifies the function, underlying row count, and cutoff. Detail extractors can retain fewer rows than this header count;
the generic record renderer displays at most 50 rows. Empty results remain visible. The example below shows the interface with
placeholders, not a real patient or a measured prediction.
Tool Schema and Observation Format
Schema Supplied to the Model
Name: get_vital_hr
Description: Heart-rate aggregates (min/max/mean/last/n)
over (arrival, cutoff].
Parameters: {"type": "object", "properties": {}}
Environment Observation (Placeholders)
<tool_response>
get_vital_hr (rows: [n],
cutoff: [timestamp])
measure min max mean last n
HR
[min] [max] [mean] [last] [n]
</tool_response>
18

---
