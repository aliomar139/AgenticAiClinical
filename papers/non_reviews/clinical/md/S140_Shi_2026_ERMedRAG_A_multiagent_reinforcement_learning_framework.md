---
title: "ER-MedRAG: A multi-agent reinforcement learning framework for reliable clinical retrieval-augmented reasoning"
first_author: "Shi"
year: 2026
doi: "10.1007/s44443-026-00825-0"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/S140_Shi_2026_ERMedRAG_A_multiagent_reinforcement_learning_framework.pdf"
total_pages: 24
---

# ER-MedRAG: A multi-agent reinforcement learning framework for reliable clinical retrieval-augmented reasoning

**Authors/First Author:** Shi  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1007/s44443-026-00825-0  
**Source PDF:** [S140_Shi_2026_ERMedRAG_A_multiagent_reinforcement_learning_framework.pdf](../pdf/S140_Shi_2026_ERMedRAG_A_multiagent_reinforcement_learning_framework.pdf)

---

<!-- Page 1 -->

Journal of King Saud University Computer and Information Sciences         (2026) 38:428 
https://doi.org/10.1007/s44443-026-00825-0
RESEARCH
ER-MedRAG: A multi-agent reinforcement learning framework
for reliable clinical retrieval-augmented reasoning
Pengyan Shi1 · Yuhan Shui2 · Ruohan JIn2 · Qingtao Pan3
Received: 4 February 2026 / Accepted: 30 April 2026
© The Author(s) 2026
Abstract
Large language models (LLMs) have recently demonstrated impressive advances in complex reasoning, yet their performance
in clinical natural language processing (NLP) remains limited. Clinical tasks require grounding in extensive domain-speciﬁc
knowledge, precise evidence integration, and reliable multi-step reasoning–capabilities that current LLMs struggle to achieve.
Retrieval-Augmented Generation (RAG) offers a promising solution by incorporating external medical knowledge without
additional model training. However, existing clinical RAG systems face three major challenges: imprecise retrieval from
long and complex medical documents, difﬁculty transforming retrieved evidence into coherent reasoning processes, and
high sensitivity to retrieval noise. To address these limitations, we introduce ER-MedRAG (Extractor-Respondent Medical
Retrieval-Augmented Generation), a multi-agent reinforcement learning framework designed to enhance clinical reasoning in
RAG systems. ER-MedRAG employs an Extractor–Respondent architecture that ﬁrst performs a coarse-to-ﬁne hybrid retrieval
processtoidentifyhighlyrelevantevidencesnippets.Theextractoragentthenconvertseachsnippetintoastructured condition–
relation–conclusion reasoning triplet. These triplets are subsequently concatenated into a uniﬁed representation and passed to
the respondent agent to guide clinical decision-making. To strengthen each agent’s specialized capabilities, we develop a two-stage reinforcement learning paradigm: the extractor is optimized using Direct Preference Optimization (DPO) to generate
concise and informative reasoning triplets, while the respondent is trained with Group Relative Policy Optimization (GRPO)
to effectively leverage structured evidence and remain robust to retrieval noise. We evaluate ER-MedRAG on six medical
question answering benchmarks spanning multiple difﬁculty levels, including MedQA, MedMCQA, PubMedQA, MMLU-ProM, GPQA-M, and MedXpertQA, using both 7B/8B and 70B open-source base models. Experimental results demonstrate
that ER-MedRAG consistently outperforms strong RAG and reinforcement-learning-based baselines, achieving accuracy
gains ranging from 3% to 6% across six medical question answering datasets, with especially pronounced improvements
on reasoning-intensive benchmarks such as MMLU-ProM, GPQA-M, and MedXpertQA. Moreover, ER-MedRAG reduces
output entropy, indicating more stable and reliable clinical reasoning.
Keywords Clinical reasoning · Retrieval-Augmented generation · Multi-Agent reinforcement learning
B Qingtao Pan
qxp54@case.edu
Pengyan Shi
04230110@njnu.edu.cn
Yuhan Shui
shuiy@kean.edu
Ruohan JIn
jinru@kean.edu
1
Nanjing Normal University, Nanjing, China
2
Wenzhou-Kean University, Wenzhou, China
3
Case Western Reserve University, Cleveland, United States
1 Introduction
Recently, the reasoning capabilities of large language models
(LLMs)havemaderemarkableprogress,deliveringoutstand-ing performance on tasks that demand complex reasoning,
including mathematical problem solving (Shao et al. 2024;
Yang et al. 2024c; Dou et al. 2025b), code generation (Yang
et al. 2025c; Dou et al. 2025b), and general-purpose bench-marks (Lu et al. 2026; Feng et al. 2025). However, relatively
less attention has been paid to clinical natural language pro-cessing (NLP) tasks, which also require strong reasoning
capabilities to interpret nuanced patient information, inte-grate knowledge from diverse sources, and make informed
0123456789().: V,-vol 
123

---

<!-- Page 2 -->

428 
Page 2 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
decisions (Liu et al. 2025b; Saab et al. 2024; Chen et al. 2025;
Patel et al. 2005). Progress in this domain remains limited
for several reasons. First, clinical tasks require grounding in a
vast,highlyspecialized,andhistoricallyaccumulatedbodyof
medical knowledge, which far exceeds the effective capacity
of current context windows (Xie et al. 2024; Williams et al.
2024; Hadi et al. 2024). Second, supervised ﬁne-tuning is
often infeasible for closed-source LLMs, restricting domain
adaptation. Finally, clinical applications demand strict fac-tual accuracy and veriﬁable reasoning, yet current LLMs may
still generate erroneous or unveriﬁable information that non-experts cannot reliably detect (Wu et al. 2024).
To address the limitations of LLMs in handling extensive
medical knowledge, recent studies have adopted Retrieval-AugmentedGeneration(RAG)(Lewisetal.2020)forclinical
NLP tasks (Wu et al. 2024; Zhao et al. 2025; Yang et al.
2025b). RAG requires no additional model training and can
leverage domain-speciﬁc private datasets, thereby expand-ing the model’s accessible knowledge scope. Furthermore,
by grounding model outputs in veriﬁed medical literature
or knowledge bases, RAG substantially enhances the accu-racy and traceability of generated responses–properties that
are crucial in medical applications (Wu et al. 2024; Abo El-Enen et al. 2025). Despite its promise, RAG still faces several
notable challenges in the clinical domain. First, its perfor-mance heavily depends on the retrieval step, which often
fails to capture all clinically relevant information when deal-ing with long, complex, or multimodal medical documents
(Kim et al. 2025; Yang et al. 2025b). Second, conventional
RAG lacks holistic and multi-hop clinical reasoning capabili-ties, making it difﬁcult to integrate evidence across sources or
follow clinically meaningful logical chains. Even when rele-vant documents are retrieved, the model may not effectively
transform them into reliable reasoning processes (Yang et al.
2024a; Wu et al. 2024). Moreover, the system is highly sensi-tive to retrieval noise; incorrect or partially relevant evidence
can easily mislead the generation stage, further degrading
accuracy and stability (Yang et al. 2024a; Ngo et al. 2024).
As illustrated by the toy example in Fig. 1, although retrieved
snippets can provide useful signals and yield slight improve-ments when directly fed into an LLM, such gains are limited.
In contrast, the increased amount of retrieved information
tends to raise token-level entropy of the output, resulting in
greater uncertainty for the original LLM.
Therefore, two pressing challenges arise: (1) how to
more effectively ﬁlter out redundant information and directly
extract the core evidence from RAG that is essential
for reasoning; and (2) how to enable LLMs to better
leverage the useful retrieved information while prevent-ing interference from irrelevant or redundant content. To
address the above challenges, we introduce ER-MedRAG,
a multi-agent reinforcement learning framework for medi-cal Retrieval-Augmented Generation. The framework adopts
an Extractor–Respondent architecture and incorporates an
external-information replication mechanism to enhance the
reasoning and decision-making capabilities of large language
models in clinical NLP tasks. Rather than introducing fun-damentally new model components, ER-MedRAG focuses
on systematically integrating structured evidence extraction
and response generation within a uniﬁed pipeline. Mean-while, unlike prior work such as ReAct (Yao et al. 2022) and
SELF-RAG (Asai et al. 2023), ER-MedRAG effectively inte-grates reinforcement learning with the RAG process, leading
to more stable and reliable retrieved evidence. By organizing
Fig. 1 Token-level output entropy and accuracy across different
retrieval-augmented generation (RAG) conﬁgurations. RAG w/ OS
denotes RAG with original snippets, whereas RAG w/ TBS denotes
RAG with triplet-based snippets. Chain-of-Thought (CoT) refers to the
step-by-step reasoning process that explicitly models intermediate clin-ical inferences before arriving at the ﬁnal answer. We randomly selected
150 test samples from each of the MedQA and MedMCQA benchmarks.
For each test sample, we retrieved four snippets using the proposed
Hybrid Retrieval method
123

---

<!-- Page 3 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 3 of 24
  428 
and aligning retrieval, reasoning, and generation processes,
the proposed framework enables more reliable and consistent
multi-step reasoning over medical evidence. First, we utilize
a hybrid retrieval mechanism consisting of a coarse-grained
and a ﬁne-grained ﬁltering stage. Through this two-step
retrieval process, we identify a small set of snippets that
are highly relevant to the input query as extra information
to enhance the reasoning process. Then, the extractor agent
extracts a reasoning triplet from each snippet, which includes
a condition, a relation, and a conclusion, thereby providing
a structured logical chain for subsequent reasoning. Subse-quently, we concatenate the generated reasoning triplets to
derive a concatenated reasoning triplet. This concatenated
reasoning triplets is then provided to the respondent agent to
guide its reasoning process and generate the ﬁnal output. As
shown in Fig. 1, the proposed triplet-based structure not only
improves prediction accuracy but also reduces token-level
output entropy, thereby lowering uncertainty and provid-ing more stable and reliable guidance for agents. For the
extractor, the objective is to identify and structure clinically
relevant information, while for the respondent, the goal is
to leverage this structured knowledge to produce accurate
and clinically grounded reasoning. To equip both agents with
more robust and specialized capabilities, we introduce a two-stage multi-agent reinforcement learning framework tailored
to their distinct roles, enabling targeted reinforcement opti-mization of both the extractor and the respondent and thereby
substantially enhancing their collaborative performance. For
the extractor agent, we adopt Direct Preference Optimization
(DPO) (Rafailov et al. 2023) to encourage the generation of
reasoning triplets that are both more informative and more
concise. For the respondent agent, we employ Group Rela-tive Policy Optimization (GRPO) (Shao et al. 2024) to train a
model that can effectively leverage these informative reason-ing triplets to solve downstream tasks. Meanwhile, the RL
also improves the respondent agent’s robustness, enabling
it to remain unaffected by noisy or misleading informa-tion.
We conduct extensive experiments on six medical ques-tion answering benchmarks spanning multiple difﬁculty lev-els, including MedQA, MedMCQA, PubMedQA, MMLU-ProM, GPQA-M, and MedXpertQA. Across both 7B/8B and
70B open-source base models, ER-MedRAG consistently
outperforms strong retrieval-augmented and reinforcement-learning-based baselines. Compared with the best competing
methods under the same base models, ER-MedRAG achieves
average absolute accuracy improvements of 3 - 6 percentage
points, with particularly pronounced gains on reasoning-intensive benchmarks such as MMLU-ProM, GPQA-M, and
MedXpertQA. In addition to accuracy improvements, ER-MedRAG signiﬁcantly reduces token-level output entropy
across datasets, indicating more stable and reliable reason-ing under noisy retrieval conditions. Ablation studies further
show that removing either the extractor-side or respondent-side reinforcement learning component leads to notable
performance drops (up to 8% –10% points on challenging
benchmarks), highlighting the necessity of jointly optimiz-ing evidence extraction and response generation.
In summary, this work makes three key contributions:
1. We propose ER-MedRAG, a multi-agent reinforce-ment learning framework for clinical RAG. ER-MedR
AG adopts an Extractor–Respondent architecture and
introducesstructuredcondition–relation–conclusionrea-soning triplets, enabling large language models to trans-form unstructured medical text into explicit and clinically
interpretable reasoning chains.
2. We design a hybrid coarse-to-ﬁne retrieval mecha-nism that ﬁrst performs broad document ﬁltering and
then conducts ﬁne-grained snippet selection to identify
highly relevant clinical evidence while effectively sup-pressing noise and redundancy.
3. We develop a role-specialized, two-stage reinforce-ment learning optimization strategy in which the
extractor is trained with DPO to produce concise and
informative reasoning triplets, whereas the respondent
is optimized with GRPO to better utilize structured evi-dence and remain robust under noisy retrieval conditions.
Together, these innovations substantially enhance the
accuracy, interpretability, and stability of clinical RAG
systems.
2 Preliminary and related work
2.1 Medical question answering and Its RAG
applications
LLM reasoning is increasingly applied in clinical tasks such
as EHR reasoning, clinical documentation, virtual patient
interaction, and decision support (Wang et al. 2024c; Han
et al. 2023; Jiang et al. 2025; Yang et al. 2024b). Despite
their ability to process large-scale unstructured data, domain-adapted LLMs still rely on heuristic generation, leading to
factual errors, vague outputs, and failures in complex or
atypical cases (Yang et al. 2024b; Jiang et al. 2023b). A
key limitation is that clinical reasoning depends on exten-sive specialized knowledge beyond current context windows
(Xie et al. 2024; Williams et al. 2024; Hadi et al. 2024).
This issue is exacerbated by closed-source models that hin-dersupervisedﬁne-tuning,whileclinicalapplicationsrequire
high factual accuracy and transparent reasoning–yet models
still produce misleading or weakly grounded outputs (Wu
et al. 2024).
To mitigate these issues, Retrieval-Augmented Genera-tion (RAG) (Lewis et al. 2020; Fan et al. 2024) incorporates
123

---

<!-- Page 4 -->

428 
Page 4 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
external knowledge sources such as EHRs (Fan et al. 2024),
biomedical literature (Gao et al. 2024), and structured graphs
(Khandelwal et al. 2019; Sen et al. 2023), improving perfor-mance on knowledge-intensive tasks (Asai et al. 2024; Fan
et al. 2024; Gao et al. 2024). In clinical settings, retrieved
evidence provides explicit grounding, enabling more contex-tually appropriate and veriﬁable outputs, such as diagnoses
and treatment recommendations (Khandelwal et al. 2019;
Fan et al. 2024; Sen et al. 2023).
However, standard RAG pipelines lack ﬂexibility for
complex medical scenarios. Advanced variants introduce
learned retrievers, re-ranking, ﬁltering, and improved read-ers to enhance retrieval and generation (Cheng et al. 2021;
Jiang et al. 2023c; Lewis et al. 2020; Ma et al. 2023; Yoran
et al. 2023). Nevertheless, reliable clinical decision support
remains challenging, as systems still struggle with ﬁne-grained diagnostic reasoning, particularly for diseases with
overlapping presentations (Zhao et al. 2025; Abo El-Enen
et al. 2025).
2.2 LLM post-training
Large language models (LLMs) acquire fundamental pro-gramming capabilities during large-scale pre-training, while
supervised ﬁne-tuning (SFT) enhances instruction following
(Zhang et al. 2025b). However, SFT alone often suffers from
limited out-of-distribution generalization, leading to overﬁt-ting and degraded performance on complex or shifted tasks
(Korbak et al. 2023). To address this, reinforcement learning
(RL) has been increasingly adopted to better align models
with real-world requirements and more challenging scenar-ios (Kumar et al. 2025).
Reinforcement Learning from Human Feedback (RLHF)
(Ouyang et al. 2022), initially developed for natural language
generation, has been extended to code generation (Zhang
et al. 2024; Wang et al. 2024b), improving alignment with
developer intent, coding standards, and correctness. How-ever, the standard RLHF pipeline–training a reward model
and optimizing with Proximal Policy Optimization (PPO)–
is computationally expensive and often unstable. Direct
Preference Optimization (DPO) (Rafailov et al. 2023) sim-pliﬁes this by learning directly from preference pairs without
explicit reward modeling. Building on this, InfoNCA (Chen
et al. 2024; Zhang et al. 2025a) uniﬁes reward and pref-erence learning, while Focused-DPO (Zhang et al. 2025a)
emphasizes error-prone code regions through a reweighted
objective. More recently, DeepSeek R1 (Guo et al. 2025),
powered by Gradient-based Reinforcement Policy Opti-mization (GRPO) (Shao et al. 2024), demonstrates strong
reasoning and code generation capabilities, with robust gen-eralization on complex tasks. A detailed overview of GRPO
is provided in Section 2.3.
2.3 Preliminaries of GRPO
Group Relative Policy Optimization (GRPO) is a variant
of Proximal Policy Optimization (PPO) that removes the
explicit value function and instead derives policy gradients
directly from rewards. Rather than optimizing trajecto-ries independently, GRPO operates on groups of sampled
responses, encouraging the policy to favor relatively better
outputs within each group and thus promoting more diverse
and informative reasoning trajectories.
Given a question set Q, let πθold be the current policy. For
each q ∈Q, a group of G responses {o1, . . . , oG} is sam-pled, alongside a frozen reference policy πθref to regularize
updates. The objective is:
JGRPO(θ) = Eq∼Q, {oi}G
i=1∼πθold
 1
G
G

i=1
|oi|

t=1
min
 πθ(oi,t | q)
πθold(oi,t | q) Ai, clip
 πθ(oi,t | q)
πθold(oi,t | q),
1 −ϵ, 1 + ϵ

Ai

−βDKL

πθ ∥πref
	
,
(1)
Unlike PPO, GRPO computes the advantage via intra-group reward normalization rather than a critic:
Ai = ri −μr
σr
,
μr = mean({ri}), σr = std({ri}),
(2)
with {ri}G
i=1 denoting group rewards. This removes the
need for value-function estimation, reducing overhead while
directly optimizing for responses that outperform peers on
the same question, thus emphasizing ﬁne-grained reasoning
improvements.
3 Approach of ER-MedRAG
This section offers a detailed introduction to ER-MedRAG,
covering its three stages: the retrieval stage (Section 3.1), the
extractor agent’s RL stage (Section 3.2), and the respondent
agent’s RL stage (Section 3.3). The training process is illus-trated in Fig. 2 and Algorithm 1. The collaboration among
these stages enables the extractor–respondent agents to efﬁ-ciently retrieve key information, accurately extract veriﬁable
reasoning cues, and generate logically consistent and reliable
ﬁnal answers.
3.1 Hybrid retrieval for LLM reasoning enhancement
Given a query q, there exist informative snippets {ki}z
i=1 ∈K
within the knowledge base K. Each snippet ki contains
knowledge relevant to q, providing external evidence that
can be used to enhance the reasoning capability of the LLM.
123

---

<!-- Page 5 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 5 of 24
  428 
Algorithm 1 ER-MedRAG.
Input: Question set Q, medical knowledge base K, coarse retrieval
number n, ﬁne-grained retrieval number m, extractor agent πθexa,
respondent agent πθresp.
Output: Optimized extractor agent π∗
θexa and respondent agent π∗
θresp.
1: // Step I: Hybrid Retrieval for informative medical snippets.
2: for each question q ∈Q do
3:
Retrieve coarse candidate set Kcoarse from K.
4:
Retrieve ﬁne-grained snippet set Kﬁne from Kcoarse.
5:
// Step II: DPO training for extractor agent (Section 3.2).
6:
for each snippet ki ∈Kﬁne do
7:
Sample two reasoning triplets {Ti,1, Ti,2} from πθexa.
8:
Compute accuracy score Sacc for each triplet.
9:
Compute evaluation score Seva for each triplet.
10:
Compute length reward Slen).
11:
Compute ﬁnal score Sﬁnal).
12:
Assign preferred triplet T +
i
and dispreferred triplet T −
i
based
on Sﬁnal.
13:
end for
14:
Update πθexa by minimizing the DPO objective in Eq. (7).
15:
// Step III: Construct concatenated reasoning triplet.
16:
Generate reasoning triplet set {Ti} from Kﬁne using πθexa.
17:
Construct concatenated reasoning triplet T = M({Ti}).
18:
// Step IV: GRPO training for respondent agent (Section 3.3).
19:
Sample a response group G = {g j}G
j=1 from πθresp(q | T ).
20:
for each response g j ∈G do
21:
Compute result reward Rresult(g j) according to Eq. (10).
22:
Compute format reward Rformat(g j).
23:
Compute ﬁnal reward Rﬁnal(g j) = Rresult(g j) + Rformat(g j).
24:
end for
25:
Compute group-relative advantages {A j}G
j=1 according to
Eq. (2).
26:
Update πθresp by maximizing the GRPO objective in Eq. (1).
27: end for
28: return π∗
θexa, π∗
θresp.
In ER-MedRAG, we propose a hybrid retrieval approach
that integrates both coarse-grained and ﬁne-grained retrieval
inspired by Wu et al. (2024). We ﬁrst perform a coarse-Algorithm 2 Hybrid Retrieval for LLM Reasoning Enhance-ment
Input: Query q, knowledge base K, coarse top-n, ﬁne-grained top-m.
Output: Informative snippet set Kﬁne.
1: Kcoarse ←∅.
2: Kﬁne ←∅.
3: // Step I: Coarse-grained Retrieval (BM25 Pruning).
4: for each snippet ki ∈K do
5:
Compute sparse score si ←BM25(q, ki).
6: end for
7: Select top-n snippets ranked by si to form Kcoarse.
8: // Step II: Fine-grained Dense Re-ranking.
9: Encode query representation hq ←fq(q).
10: for each snippet k j ∈Kcoarse do
11:
Encode snippet representation h j ←fk(k j).
12:
Compute dense relevance score sdense
j
←⟨hq, h j⟩.
13: end for
14: Select top-m snippets ranked by sdense
j
to form Kﬁne.
15: return Kﬁne.
grained retrieval step to obtain a broad set of snippets related
to the input question q. Based on these candidates, we then
apply ﬁne-grained retrieval to further narrow down the scope
and identify which retrieved items are most likely to be help-ful for the respondent agent in answering the question. The
overall process is illustrated in Fig 3. We also present the
retrieval procedure in Algorithm 2. Detailed descriptions of
the two retrieval stages are provided below.
Coarse-grained retrieval for candidate space In the coarse-grained retrieval stage, we employ BM25 to identify an initial
set of candidate snippets from the knowledge base K. Con-sidered an input query q, BM25 computes lexical relevance
scores between q and a document kci using:
BM25(q, kci ) =

w∈q
IDF(w) ·
f (w, kci ) (k1 + 1)
f (w, kci ) + k1

1 −b + b ·
|kci |
avgdl
,
Fig. 2 RL Process for the extractor and respondent agents
123

---

<!-- Page 6 -->

428 
Page 6 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Fig. 3 Hybrid Retrieval for Enhancing LLM Reasoning
where f (w, kci ) denotes the term frequency of word w in
snippet kci , |kci | is the document length, avgdl is the aver-age document length in K, and k1 and b are standard BM25
hyperparameters. We then select the top-n highest-scoring
snippets, forming a coarse candidate set:
Kcoarse = {kci | kci ∈K, BM25(q, kci ) ranks among the top-n}.
(3)
In this coarse-grained retrieval step, we leverage sparse lex-ical relevance signals to select a candidate set of snippets
{kci }m
i=1 that are semantically related to the input query q,
thereby narrowing the search space for extracting more infor-mative snippets in subsequent steps.
Fine-grainedretrievalforinformativesnippets Afterobtain-ing a coarse-grained candidate set Kcoarse, which is retrieved
based on semantic relevance and similarity to the input ques-tionq, we further aim to identify more informative snippets to
better support LLM reasoning. To this end, we design a ﬁne-grained retrieval module built upon MedCPT (Jin et al. 2023).
Speciﬁcally, let fq(·) and fk(·) denote the query encoder and
snippet encoder of MedCPT, respectively. Given an input
query q and a coarse candidate snippet kci ∈Kcoarse, we ﬁrst
obtain their dense representations:
hq = fq(q),
hci = fk(kci ),
(4)
and compute a dense relevance score via inner product:
sdense(q, kci ) = ⟨hq, hci ⟩.
(5)
A higher value of sdense indicates that the correspond-ing snippet is more strongly related to the reasoning process
required to solve the question, and we then use sdense(q, kci )
to re-rank all snippets in Kcoarse and select the top-m most
informative ones as the ﬁnal ﬁne-grained retrieval set:
Kﬁne =

kci | kci ∈Kcoarse, sdense(q, kci ) ranks among the top-m

.
(6)
Compared with the coarse-grained stage, the ﬁne-grained
retrieval step captures not only semantic similarity but also
performs ﬁne-grained, content-based ﬁltering crucial for
clinic information retrieval. Instead of relying solely on
surface language patterns, it aligns clinical details such as
symptoms, ﬁndings, and diagnostic cues with the query.
More test cases can been seen in Appendix A.1. MedCPT
leverages medical-domain pretraining to encode key entities
and clinical relations, enabling more precise content match-ing. Its contrastive learning objective further distinguishes
semantically similar but clinically irrelevant documents,
leading to more accurate retrieval and improved question
answer performance.
3.2 RL for extractor agent
Although the snippet k fi ∈Kﬁne can provide meaningful
guidance, it may also contain redundant information or be
excessively long. This can cause the overall in-context length
to exceed the LLM’s limit, ultimately leading to the failure of
the enhancement process (Liu et al. 2024; Jiang et al. 2023a).
A central challenge for enabling effective LLM enhancement
lies in succinctly extracting the underlying logical structure
and essential information contained within each snippet k fi .
To enhance the performance of RAG on clinical QA tasks, we
design a new extractor–respondent agent architecture. Given
123

---

<!-- Page 7 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 7 of 24
  428 
an input query q, we ﬁrst apply the previously described
Hybrid Retrieval method to obtain a ﬁne-grained knowledge
set Kﬁne.
3.2.1 Extractor agent for reasoning triplet extraction
For each ﬁne-grained knowledge item k fi , the extractor agent
πθexa generates a corresponding reasoning triplet Ti, formu-lated as Ti = πθexa(k fi ). Each reasoning triplet Ti consists
of three components, namely condition, relation, and conclu-sion, which can be expressed as (condition, relation, conclu-sion). Here, the condition denotes the clinical context or key
ﬁndings presented in the question or case description; the
relation expresses the clinical logic that links the condition
to a potential conclusion; and the conclusion is the medi-cal judgment or the candidate’s answer inferred through this
relation. For example, in medical reference texts, the com-bination of chest pain + dyspnea can serve as the condition,
which, through the relationship “suggestive of serious tho-racic pathology”, leads to the conclusion that “pulmonary
embolism should be suspected.” These triplets represent
minimal medical reasoning units, capturing the essential
inferential structures required to answer clinical questions.
Such compact reasoning chains often provide the smallest
yet sufﬁcient logic needed for medical question answering
and can substantially enhance a model’s comprehension and
reasoning performance (Wu et al. 2025b; Kim et al. 2025).
An example is illustrated as follows.
Prompt for extractor
You are a medical reasoning assistant.
Given a medical snippet, extract a structured reasoning
triplet in the format: (condition, relation, conclusion)
Deﬁnitions: - Condition: key clinical ﬁndings or context -
Relation: medical reasoning or logical connection - Con-clusion: inferred diagnosis or judgment
Snippet: {snippet}
Output format: (condition; relation; conclusion)
3.2.2 Direct preference optimization (DPO) training for the
extractor agent
To further enhance the extractor agent’s ability to gen-erate high-quality medical reasoning triplets, we develop
a specialized reinforcement learning algorithm based on
Direct Preference Optimization (DPO) (Rafailov et al. 2023).
Speciﬁcally, given an input query q, we ﬁrst obtain a set
of retrieved snippets {k fi }K
i=1 through Hybrid Retrieval. For
each snippet k fi , the extractor agent πθexa(·) then generates
twodifferentmedicalreasoningtriplets,denotedas{Ti,k}2
k=1.
Within the set {Ti, j}2
j=1, we denote the higher-quality guid-ance triplet as T +
i
and the weaker one as T −
i . By minimizing
the extractor agent’s DPO objective minθexa LDPO(θexa), the
agent is progressively guided to generate medical reasoning
triplets that better align with the preferred supervision. The
optimization objective of the extractor agent is
LDPO(θexa) = −1
N
N

i=1
log σ

β

log πθexa(T +
i ) −log πθexa(T −
i )

.
(7)
Inthisoptimizationprocess,theobjectivefunctionencour-ages the extractor agent to increase the probability of gen-erating high-quality reasoning triplets, log pπθexa(T +
i
| k fi ),
whilereducingtheprobabilityofproducinglow-qualityones,
log pθexa(T −
i
| k fi ).Itfurtherguidestheagenttowardproduc-ing reasoning structures that are more accurate, more broadly
representative, and more efﬁcient.
A central challenge is determining which of the two rea-soning triplets Ti, j is superior. To address this, we evaluate
them from three complementary perspectives. First, we eval-uate the impact of the reasoning triplet on the accuracy of
the downstream respondent agent, by measuring its quality
based on the proportion of correct responses in the induced
response set. Second, following (Dou et al. 2025a; Gong
et al. 2025), we employ a stronger evaluation-oriented reward
model to score the quality of each reasoning triplet. Third, we
compare their lengths as an auxiliary signal that reﬂects dif-ferences in structural complexity or conciseness. Together,
these factors enable us to determine which reasoning triplet
performs better. To systematically quantify these three met-rics, we introduce two evaluation scores, Seva and Slen, as
follows.
Score for accuracy Sacc
Inspired by Dou et al. (2025b),
we evaluate the impact of each reasoning triplet Ti, j ∈
{Ti,k}2
k=1 on the accuracy of a downstream respondent agent.
Speciﬁcally, for a given reasoning triplet Ti, j, we pass it
to the respondent agent to generate a group of responses
Gi, j = {gn}N
n=1, and deﬁne an accuracy score Sacc(Ti, j) as
the proportion of correct responses in Gi, j, i.e., Sacc(Ti, j) =
1
N
N
n=1 I(gn is correct), where I(·) denotes an indicator
function. A higher Sacc indicates a higher-quality reason-ing triplet, as it leads to more accurate responses from the
downstream agent.
Reward score via stronger reward model Seva For each rea-soning triplet Ti, j, we use a stronger reward model to obtain
123

---

<!-- Page 8 -->

428 
Page 8 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
an evaluation score Si, j
eva, where Si, j
eva = RM(Ti, j, ki, j). The
function RM(·) denotes the reward model, which evaluates
Ti, j by comparing it with the original snippet ki, j, assess-ing whether the reasoning triplet exhibits correct logic and
provides sufﬁcient content. For the sake of computational
convenience, we adopt the interval [0, 1] as our scale. In prac-tice,wedeployQwen3-MoE(Yangetal.2025a)asthereward
model for scoring Seva, beneﬁting from its large model capac-ity and sparse activation mechanism, which enable more
expressive yet computationally efﬁcient and stable reward
estimation. The prompt used by the evaluator is as follows:
Prompt for evaluator
You are an expert evaluator for clinical reasoning triplets.
Your task is to score a medical reasoning triplet by com-paring it with the original retrieved snippet.
Evaluation criteria: 1. Logical correctness: - Does the
triplet accurately reﬂect the clinical logic in the snippet?
- Is the relation between condition and conclusion medi-cally valid and supported?
2. Content sufﬁciency: - Does the triplet preserve the
key information needed for downstream reasoning? - Is
important evidence from the snippet retained rather than
omitted?
- Return a continuous score in the range [0, 1]. - 1.0 indi-cates a fully correct and sufﬁciently informative answer. -
0.0 indicates an incorrect answer, unsupported claims, or
missing critical information. - Intermediate values reﬂect
partial correctness and varying degrees of informative-ness.
Snippet: {snippet}
Reasoning triplet: {reasoning triplet}
Output: Score: <a number between 0 and 1> Reason:
<brief explanation>
Length reward score Slen For each pair of reasoning triplets
{Ti, j}2
j=1, we aim to select the more concise one by compar-ing their lengths. Therefore, a reward score Slen is assigned
to the reasoning triplet Ti, j∗, where Ti, j∗corresponds to the
solution with the minimal output length. Formally,
Slen

Ti, j∗	
= α,
where
Ti, j∗= Ti, arg mink∈{1,2} len(Ti,k),
(8)
where len(·) denotes the length of the reasoning triplet and
α is a hypermeter. The length reward, Slen, can reduce the
response length to a more reasonable range and eliminate
redundant information. A detailed analysis is provided in
Sec. 4.11.3.
Optimization process Combining the two evaluation dimen-sions above, we obtain a ﬁnal score Sﬁnal to determine which
reasoning triplet is superior:
Sﬁnal = Seva + Slen + Sacc.
(9)
Using the ﬁnal scores, we construct a preference ordering
within each guidance–statement pair {Ti, j}2
j=1. Speciﬁcally,
the statement with the higher score is designated as the pos-itive example T +
i , while the lower-scoring one is treated as
the negative example T −
i . This pairwise preference forms
the supervision signal for training the extractor agent. The
extractor is then optimized using the DPO objective deﬁned
in Eq. 7, where the preference pairs implicitly encode the
relative quality of reasoning triplets. Notably, the preference
scores are derived from a combination of downstream answer
correctness,rewardmodelevaluation,andlength-basedregu-larization, thereby encouraging the model to balance correct-ness, faithfulness, and conciseness. Through this process, the
extractor agent effectively distills the judgment of a stronger
evaluation mechanism into its generation policy, enabling it
toproducehigher-qualityreasoningtriplets.Inparticular,this
stage promotes more informative yet concise outputs, which
improves the information density of the extracted evidence.
Empirically, we observe that more compact reasoning triplets
provide stronger support for the respondent agent, leading to
more accurate ﬁnal predictions. A detailed analysis is pro-vided in Section 4.11.2.
3.3 RL for respondent agent
The optimization objectives of the Respondent agent are
twofold: (1) to effectively leverage the useful reasoning infor-mation contained in the reasoning triplet set {Ti}n
i=1 so as
to better guide model optimization; and (2) to remain robust
against inappropriate or misleading reasoning triplets, ensur-ing that the model is not distracted and continues to converge
in the correct direction.
Before providing the reasoning triplet set {Ti}n
i=1 as input
to the respondent agent πθresp(·), we ﬁrst organize these
triplets into a uniﬁed input sequence T , deﬁned as T =
M

{Ti}n
i=1
	
, where M(·) denotes a concatenation operation
over all reasoning triplets. M(·) is not an explicit fusion
module, but simply a basic input concatenation step that
organizes structured reasoning units into a uniﬁed textual
context; it does not involve any additional parameterized
modeling or specialized fusion mechanism. Subsequently,
motivated by the strong performance that GRPO has demon-strated in LLM reasoning tasks, we design an RLVR-based
method, termed RAG-GRPO, to achieve this goal. Based on
the concatenated reasoning triplet T , we generate a response
123

---

<!-- Page 9 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 9 of 24
  428 
group G = {gi}m
i=1, which contains m independently sam-pled responses gi. Speciﬁcally, each response is given by
gi = πθresp(q | T ). Our choice of GRPO is motivated by the
relative nature of respondent optimization in RAG: for the
same question and retrieved evidence, multiple responses dif-fer in correctness and robustness. GRPO directly optimizes
this group-wise relative signal. In contrast, PPO relies on a
critic that can be unstable under sparse and noisy rewards,
while DPO focuses on static pairwise preferences, which
better matches our extractor than respondent. Empirically,
GRPO yields stronger performance than PPO/DPO under
the same RAG setup, especially in reasoning-intensive and
noisy-retrieval settings. We provide further experimental val-idation in Sec. 4.3.4.
For achieving these goals, we design two types of rewards
to assess the quality of each generated response. (1) The
results reward, Rresult, focuses on evaluating the semantic
quality and correctness of the response’s substantive out-come. (2) The format reward, Rformat, measures whether the
response adheres to the required structural and formatting
constraints. Together, these two rewards guide the model
toward producing responses that are both accurate in con-tent and compliant in form.
Result Reward Rresult Given a response gi ∈G, we fol-low the RLVR framework (Feng et al. 2025; Yu et al. 2025;
Liu et al. 2025a) and evaluate its correctness using the
outcome-based reward Rresult. This reward reﬂects whether
the respondent agent can utilize the useful information in
the concatenated reasoning triplet T or effectively disregard
misleading elements in order to correctly solve the problem.
Formally, we deﬁne:
Rresult(gi) =

1, if ANS(gi) = GT(q),
0, otherwise,
(10)
where ANS(·) denotes the answer extracted from the model-generated solution, and GT(·) denotes the ground-truth
answer corresponding to the questionq. This binary, outcome-oriented reward encourages the respondent agent to actively
extract meaningful information from the concatenated rea-soning triplet T to guide the generation of the correct
answer, while simultaneously avoiding interference from
redundant or misleading content. Speciﬁcally, when the con-catenated reasoning triplet T contributes positively to the
overall answer accuracy within the response group G, the
outcome reward reinforces its guiding effect for future gen-erations. Conversely, if T reduces the accuracy of responses
in G, the remaining correct responses g ∈G provide a
more reliable learning signal, driving the model toward the
correct generation direction. As a result, the model grad-ually learns to disregard the noise introduced by T even
when such interference is present. We note that Rresult is
implemented as a binary correctness signal, following the
outcome-level supervision paradigm commonly adopted in
RLVR (Feng et al. 2025). In contrast, deﬁning reliable con-tinuous reasoning-level rewards is inherently challenging, as
such rewards often depend on heuristic metrics or model-based evaluators, which may introduce additional noise,
bias, or inconsistency–particularly in the medical domain
where ﬁne-grained reasoning quality is difﬁcult to quantify.
Therefore, we adopt binary correctness as a robust and low-ambiguity supervision signal that aligns directly with the task
objective and ensures stable optimization.
Format reward Rformat In addition to correctness, we also
require solutions to adhere to a predeﬁned structural format.
Following prior work, each response must follow the templ-ate: <think>...</think><answer>...</answer>,
where the <think> block contains the reasoning process
and the <answer> block contains the ﬁnal answer. To
encourage compliance with this structure, we assign a format
reward deﬁned as:
Rformat(g)=
⎧
⎨
⎩
0.20, if the solution g conforms to the required format,
0,
otherwise.
This reward reinforces the generation of responses that not
only provide correct answers but are also well-organized and
easily parsed according to the expected schema.
Respondent agent’s optimization process Finally, we con-struct the ﬁnal reward Rﬁnal by combining the contributions
of the two evaluation components. The formulation is given
by Rﬁnal = Rresult + Rformat. The ﬁnal reward Rﬁnal simul-taneously guides the Respondent agent toward achieving
greater robustness in its reasoning process and ensures that its
outputs conform to the prescribed format. This dual objective
enables the agent to produce valid answers more consistently
and with improved stability. Subsequently, the computed
ﬁnal reward is employed to estimate the advantages accord-ing to Eq. 2, which are then used to update the respondent
agent following the optimization rule in Eq. 1.
3.4 Example of ER-MedRAG
To provide a more intuitive illustration of the workﬂow of
ER-MedRAG, we present an example below. More examples
can be found in Appendix A.1.
123

---

<!-- Page 10 -->

428 
Page 10 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Example of ER-MedRAG :
Question. Does reference range for serum and salivary testosterone
in young men of Mediterranean region?
Context (k fi ∈Kﬁne).
• “One hundred and twenty-one subjects aged 24±3.6 years with
BMI 24±2.5 kg/m(2) were enrolled.”
• “TT, 19±5.5 nmol/L (reference range [rr.] 9.7-33.3).”
• “ST, 0.35 nmol/L (rr. 0.19-0.68).”
• “values of TT>9.7 nmol/L, CFT>0.22 nmol/L, and/or
CBT>4.9 nmol/L make the presence of biochemical hypog-onadism unlikely.”
Reasoning triplets
• (Mediterranean young men sample; used to establish popula-tion reference ranges; TT rr = 9.7–33.3 nmol/L)
• (Same population; salivary testosterone measured and summa-rized; ST rr = 0.19–0.68 nmol/L)
• (TT/CFT/CBT above stated lower cutoffs; thresholds indicate
low likelihood of biochemical hypogonadism; biochemical
hypogonadism unlikely)
Answer. Yes. In this Mediterranean young-men cohort, TT rr was
9.7–33.3 nmol/L and ST rr was 0.19–0.68 nmol/L; TT/CFT/CBT
above the stated lower cutoffs makes biochemical hypogonadism
unlikely.
4 Experiment
4.1 Experimental settings
4.1.1 Datasets
Training datasets During the training of ER-MedRAG, we
follow the setup of Liu et al. (2025b) and perform strat-iﬁed sampling by question difﬁculty from three medical
multiple-choice QA datasets, MedQA (USMLE) (Jin et al.
2021), MedMCQA (Pal et al. 2022), and PubMedQA (Jin
et al. 2019). We select a total of 15,000 samples to construct
the RL training dataset. MedQA (USMLE) and MedMCQA
are derived from large-scale medical examination banks
in the United States and India, respectively, and contain
high-difﬁculty questions that span a wide range of basic
medicine and clinical reasoning scenarios. PubMedQA is
constructed from PubMed article abstracts and focuses on the
discrimination of medical research questions and evidence-based reasoning, so that the overall training data covers
both standardized examination-style questions and literature-understanding QA examples.
Benchmark datasets To evaluate ER-MedRAG, we employ
six datasets organized into three difﬁculty levels. The Nor-mal level includes MedQA (Jin et al. 2021), MedMCQA (Pal
et al. 2022), and PubMedQA (Jin et al. 2019), which mainly
cover fundamental clinical knowledge and routine diagnostic
scenarios, and are used to assess the model’s medical knowl-edge and basic comprehension. The Hard level includes
MMLU-ProM (Wang et al. 2024a) and GPQA-M (Rein et al.
2024), whose questions place greater emphasis on cross-disciplinary medical knowledge and non-trivial reasoning,
thereby imposing higher requirements on the model’s logical
reasoning and knowledge transfer abilities. The Hard+ level
consists of MedXpertQA (Zuo et al. 2025), whose questions
typically require multi-step chain reasoning and compre-hensive analysis, aiming to simulate expert-level medical
reasoning scenarios and evaluate the model’s upper-bound
capability in complex clinical decision-making.
4.1.2 Training details
RAG datasets For our RAG datasets, we use PubMed and
StatPearls as the underlying corpora. We retain the full
datasets without additional ﬁltering. For fair comparison, all
other RAG-based baselines are also implemented using the
complete corpora.
Base model We select three representative open-source
instruction-tuned large language models as our base models:
LLaMA-3.1-8B-Instruct(Touvronetal.2023),Qwen2.5-7B-Instruct (Yang et al. 2024c), and LLaMA-3.1-70B-Instruct
(Touvron et al. 2023). These models cover different param-eter scales (from 7B to 70B), enabling us to evaluate
the robustness and generalization of our method across
both mid-sized and large-scale architectures. In particu-lar, Qwen2.5-7B-Instruct provides strong multilingual and
reasoning capabilities at a relatively compact scale, while
LLaMA-3.1-70B-Instruct represents a high-capacity model
with enhanced instruction-following and reasoning perfor-mance.
Baseline In this paper, we compare our approach against
several representative baselines: three pure retrieval-based
RAG models–FL-RAG (Ram et al. 2023) (which triggers
retrieval after generating a ﬁxed number of tokens, thereby
dynamically incorporating external evidence in multiple
rounds of generation), FLARE (Jiang et al. 2023b) (which
actively triggers retrieval based on token-level uncertainty,
selectively retrieving relevant documents for knowledge-intensive tasks), and SR-RAG (Wu et al. 2025a) (which
retrieves relevant passages once based on the initial query
and concatenates them with the input for uniﬁed reasoning by
the language model); Finetune-RAG (Hassan et al. 2025),a
“retrieval + ﬁne-tuning” method; Self-RAG (Asai et al.
2023); ReAct (Yao et al. 2022);Corrective RAG (Yan et al.
2024); Chain-of-note (Yu et al. 2024)and a reinforcement-learning-enhanced method, AlphaMed (Liu et al. 2025b).
In addition, we also compare against several open-source
123

---

<!-- Page 11 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 11 of 24
  428 
models,includingLlama-3.1-Instruct,Qwen2.5-Instruct,and
OpenBioLLM. Please note that, to ensure a fair com-parison, we use the same RAG dataset and RL dataset
for all RAG- and RL-based methods. Meanwhile, all
training-based methods are also built on the same data with
ER-MedRAG. The training dataset and the test dataset are
drawn from entirely different portions of the data, so there is
no issue of data leakage.
Trainingdetails TheextractoragentisoptimizedusingDPO,
where for each snippet we sample two candidate reason-ing triplets and construct preference pairs based on the ﬁnal
score. We set the DPO temperature β = 0.1 and train using
AdamW with a learning rate of 1e−5. The respondent agent
is trained with GRPO. For each query, we sample a group
of 5 responses to compute group-relative advantages. The
clipping parameter is set to ϵ = 0.2, and the KL penalty
coefﬁcient is β = 0.01. The respondent is optimized with
AdamW using a learning rate of 5e−6. All models are trained
in bf16 precision with a global batch size of 64 and a maxi-mum sequence length of 4096 tokens. In the experiments, the
number of coarse retrievals, n, is set to 15, and the number
of ﬁne-grained retrievals, m, is set to 5.
4.2 Results
Table 1 presents a comprehensive comparison of different
base models and approaches across six challenging medical
and scientiﬁc benchmarks. Several important observations
can be drawn from these results.
First, model scale plays a crucial role in overall perfor-mance. Among the open-source base models, 70B-parameter
models consistently outperform their 7B/8B counterparts
by a large margin across all benchmarks. For example,
LLaMA3.1-70B-Instruct and OpenBioLLM-70B achieve
substantiallyhigheraveragescoresthansmallermodels,indi-cating that larger models possess stronger representational
capacity and are better suited for complex medical reason-ing, multi-step inference, and knowledge-intensive question
answering tasks.
Second, when examining different methods under the
same base model, retrieval-augmented approaches such
as FL-RAG, FLARE, and SR-RAG consistently improve
performance over the corresponding instruction-tuned baselines.
This demonstrates the effectiveness of incorporating external
knowledge for medical QA. However, the gains from these
methods are relatively moderate and tend to plateau, suggesting
that naive or shallow retrieval strategies may be insufﬁcient
to fully address the complexity of medical benchmarks.
More advanced approaches, including Finetune-RAG and
AlphaMed, deliver further performance improvements by
either adapting the model parameters to domain-speciﬁc
data or explicitly enhancing medical knowledge integration.
These methods show notable gains on reasoning-heavy
benchmarks such as MedQA, MMLU-ProM, and GPQA-M, highlighting the importance of domain adaptation and
structured medical supervision.
Most importantly, the proposed ER-MedRAG consis-tently achieves the best overall performance across all
base models. On LLaMA3.1-8B-Instruct and Qwen2.5-7B-Instruct, ER-MedRAG signiﬁcantly outperforms all base-lines, yielding improvements of more than 3–5 points in aver-age accuracy compared to the strongest competitors. On the
large-scale LLaMA3.1-70B-Instruct model, ER-MedRAG
further extends this advantage, achieving the highest scores
on all six benchmarks, including particularly large gains
on GPQA-M and MedXpert, which are widely regarded as
difﬁcult tests of deep medical reasoning and expert-level
knowledge.
These results indicate that ER-MedRAG is not only effec-tive in enhancing retrieval quality but also excels at aligning
retrieved evidence with model reasoning, leading to more
accurate and robust predictions. Furthermore, its consis-tent superiority across different model sizes demonstrates
strong scalability and generalization, making it applicable
to both resource-constrained and high-capacity deployment
scenarios. Overall, the experimental results validate the
effectiveness of ER-MedRAG as a general and powerful
framework for medical question answering and complex rea-soning tasks.
4.3 Ablation analysis
4.3.1 Ablation analysis of different RL rewards
Table 2 reports the ablation study of ER-MedRAG on
Qwen2.5-7B-Instruct, aiming to analyze the contribution of
each reinforcement learning (RL) component to the overall
performance.
First, removing the entire RL process (ER-MedR-AGw/o all RL process) leads to a substantial performance degra-dation across all benchmarks, with the average score drop-ping from 66.12 to 56.31. This signiﬁcant decline indicates
that RL-based optimization is a core factor in enabling
ER-MedRAG to effectively coordinate retrieval, evidence
selection, and answer generation. The performance loss is
especially pronounced on reasoning-intensive benchmarks
such as MMLU-ProM and GPQA-M, suggesting that with-out RL guidance, the model struggles to leverage retrieved
medical knowledge for complex inference.
Second, when disabling the extractor RL component
(ER-MedRAGw/o extractor RL), the model still beneﬁts from
respondent-side optimization but exhibits clear performance
drops, particularly on GPQA-M and MMLU-ProM. This
highlights the importance of training the extractor to identify
high-quality, task-relevant evidence. Without extractor RL,
123

---

<!-- Page 12 -->

428 
Page 12 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Table 1 Performance comparison with different baselines on various benchmarks. Each result is obtained from 10 different training seeds
Base Model
Approach
Benchmark
Average
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Open source model
LLaMA3.1-8B-Instruct
58.72±1.07
56.21±0.93
75.21±0.88
58.74±1.12
42.73±1.19
13.02±0.74
50.77
Qwen2.5-7B-Instruct
61.51±0.96
56.56±1.05
71.30±1.14
61.17±0.91
42.56±1.08
12.15±0.79
50.88
OpenBioLLM-8B
55.30±1.18
54.63±1.09
70.10±1.21
49.32±1.34
41.03±1.16
14.29±0.87
47.44
LLaMA3.1-70B-Instruct
78.42±0.72
72.35±0.66
78.52±0.63
74.50±0.71
55.73±0.77
21.32±0.58
63.47
Qwen2.5-72B-Instruct
74.55±0.83
66.60±0.79
70.80±0.92
66.06±0.81
62.50±0.74
14.91±0.69
59.24
OpenBioLLM-70B
75.10±0.78
74.23±0.71
79.30±0.62
71.92±0.84
50.77±0.88
21.23±0.64
62.09
Llama-3.1-8B-Instruct
FL-RAG
64.29±0.97
60.33±1.08
81.15±0.86
60.77±1.04
44.28±1.13
19.57±0.82
55.07
FLARE
63.78±1.05
62.27±0.96
80.55±0.91
62.29±1.02
44.97±0.95
17.85±0.88
55.28
SR-RAG
66.77±0.92
63.58±1.01
80.87±0.84
62.89±0.97
45.79±1.06
17.79±0.93
56.28
Self-RAG
67.92±0.89
64.10±0.95
81.63±0.78
64.05±0.92
47.02±0.98
20.84±0.84
57.59
Corrective RAG
68.44±0.84
64.72±0.91
81.95±0.76
64.88±0.95
47.65±0.93
21.33±0.81
58.16
ReAct
65.83±1.01
62.91±0.94
79.74±0.97
63.77±0.98
45.92±1.01
19.63±0.87
56.30
Chain-of-Note
66.41±0.95
63.20±0.98
80.18±0.88
63.95±1.03
46.37±0.97
20.11±0.85
56.70
Finetune-RAG
73.85±0.82
67.28±0.88
83.37±0.69
70.18±0.79
55.75±0.86
24.22±0.68
62.44
AlphaMed
79.22±0.73
64.40±0.91
82.03±0.77
69.57±0.81
61.35±0.79
23.97±0.72
63.42
ER-MedRAG
82.36±0.58
68.53±0.63
82.77±0.61
72.27±0.59
63.20±0.57
27.57±0.52
66.12
Qwen2.5-7B-Instruct
FL-RAG
66.27±0.94
62.98±1.02
79.44±0.87
63.25±0.96
43.39±1.11
20.17±0.86
55.92
FLARE
64.29±1.03
63.55±0.97
80.79±0.89
63.29±0.99
42.88±1.04
19.22±0.91
55.67
SR-RAG
67.44±0.91
64.59±0.95
81.23±0.83
68.57±0.88
56.25±0.92
23.47±0.79
60.26
Self-RAG
68.95±0.87
65.72±0.92
81.88±0.79
69.11±0.85
57.84±0.87
24.63±0.76
61.69
Corrective RAG
69.51±0.85
66.04±0.89
82.10±0.75
69.88±0.83
58.22±0.84
25.02±0.74
62.13
ReAct
66.88±0.98
64.90±0.94
80.55±0.88
68.12±0.91
55.73±0.93
22.91±0.81
59.18
Chain-of-Note
67.36±0.93
65.18±0.91
80.92±0.84
68.45±0.89
56.12±0.88
23.40±0.78
59.57
Finetune-RAG
74.15±0.79
66.77±0.86
82.90±0.72
71.28±0.77
56.39±0.85
23.35±0.73
62.47
AlphaMed
78.47±0.71
65.28±0.88
80.13±0.82
71.33±0.76
63.39±0.73
24.50±0.69
63.85
ER-MedRAG
80.19±0.56
68.26±0.61
82.39±0.59
72.97±0.58
64.96±0.55
27.10±0.51
65.98
LLaMA3.1-70B-Instruct
FL-RAG
82.35±0.68
74.59±0.63
82.97±0.59
77.69±0.66
72.37±0.71
24.09±0.57
69.01
FLARE
84.20±0.61
76.29±0.58
82.55±0.62
79.19±0.60
72.75±0.67
26.27±0.55
70.21
SR-RAG
83.15±0.64
75.59±0.61
82.29±0.60
77.98±0.63
74.26±0.58
27.98±0.54
70.21
Self-RAG
84.77±0.59
77.05±0.57
83.40±0.55
79.15±0.61
75.92±0.56
29.44±0.49
71.62
Corrective RAG
85.33±0.57
77.68±0.54
83.88±0.53
79.84±0.58
76.55±0.55
30.12±0.47
72.23
ReAct
83.72±0.62
75.91±0.60
82.74±0.57
78.65±0.59
73.84±0.61
27.63±0.53
70.75
Chain-of-Note
84.05±0.60
76.22±0.57
83.01±0.56
78.92±0.57
74.26±0.59
28.10±0.52
71.09
Finetune-RAG
86.22±0.54
76.98±0.55
83.99±0.51
78.28±0.58
75.42±0.57
25.19±0.56
70.90
AlphaMed
88.21±0.49
76.03±0.58
81.15±0.60
78.27±0.56
78.88±0.51
33.29±0.46
72.64
ER-MedRAG
89.98±0.43
77.85±0.48
84.25±0.46
79.97±0.44
80.29±0.41
36.15±0.39
74.58
Bold indicate the best results
noisy or suboptimal retrieval results limit the effectiveness of
downstream reasoning, even when the response generation
module is optimized.
Third, removing the respondent RL component (ER-Med-RAGw/o respondent RL) also results in noticeable performance
degradation, with a larger impact on MedMCQA, MMLU-ProM,andMedXpert.ThissuggeststhatrespondentRLplays
a critical role in aligning the model’s reasoning process with
the extracted evidence, enabling coherent multi-step infer-ence and accurate ﬁnal answers. Compared to extractor RL,
the absence of respondent RL leads to more severe drops
on benchmarks that require deeper reasoning rather than
surface-level knowledge matching.
Overall, the full ER-MedRAG model consistently achieves
the best results across all benchmarks, demonstrating that
both extractor RL and respondent RL are complementary
123

---

<!-- Page 13 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 13 of 24
  428 
Table 2 Ablation analysis of ER-MedRAG, where Llama-3.1-8B-Instruct is considered
Approach
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Average
ER-MedRAGw/o all RL process
65.17
61.97
80.93
62.55
48.28
20.97
56.31
ER-MedRAGw/o extractor RL
80.44
66.29
82.55
69.89
58.25
26.22
63.94
ER-MedRAGw/o respondent RL
81.92
63.57
81.55
63.39
50.58
21.33
60.39
ER-MedRAG
82.36
68.53
82.77
72.27
63.20
27.57
66.12
Bold indicate the best results
and indispensable. The ablation results conﬁrm that the
performance gains of ER-MedRAG arise from the joint
optimization of evidence extraction and answer generation,
validating the design choice of incorporating multi-stage RL
to enhance robustness and reasoning capability in medical
question answering.
4.3.2 Ablation analysis of the retrieval method
By analyzing the performance of the coarse retrieval and
ﬁne-grained retrieval components in our hybrid retrieval
method, we demonstrate its importance. As shown in Table 3,
removing the coarse retrieval stage and relying solely on
ﬁne-grained retrieval yields the best overall performance,
indicating that ﬁne-grained retrieval is the primary contrib-utor to accuracy. However, this setting incurs substantial
computational overhead due to the large search space. By
contrast, incorporating a coarse retrieval stage signiﬁcantly
reduces retrieval latency while maintaining comparable per-formance. The full model achieves an average score of 66.12,
only 0.94 points lower than the ﬁne-grained-only variant, and
even outperforms it on MedMCQA and GPQA-M. These
results demonstrate that coarse retrieval serves as an effective
candidate pruning mechanism, enabling a favorable trade-off
between efﬁciency and performance.
4.3.3 Ablation analysis on reasoning triplet
We further conduct additional ablation studies on the pro-posed reasoning triplets using Qwen2.5-7B-Instruct as the
base model. Speciﬁcally, we compare ER-MedRAG with a
variant in which the respondent agent directly consumes the
raw retrieved snippets, instead of the structured reasoning
triplets, to isolate the contribution of the triplet-based repre-sentation.
In addition, we perform a component-wise ablation on
the reasoning triplet by removing each of its three scoring
components individually, in order to analyze their respective
roles in guiding the extractor training.
As shown in Table 4, ER-MedRAG consistently outper-forms all ablated variants, demonstrating the effectiveness
of the proposed reasoning triplet. Compared to directly feed-ing raw retrieved snippets, ER-MedRAG achieves a notable
improvement (+3.56 on average), indicating that the gains
are not solely due to the RL framework, but critically rely on
the structured condition–relation–conclusion representation,
which enhances evidence organization and reduces noise.
From the component-wise ablations, removing any ele-ment of the reasoning triplet leads to performance degra-dation, suggesting that all three components contribute to
the overall effectiveness. Among them, removing the con-clusion causes the largest drop, highlighting its key role in
guiding answer generation, while condition and relation pro-vide complementary contextual and logical support. Overall,
these results validate that the full reasoning triplet is neces-sary for optimal performance.
4.3.4 Ablation analysis on RL variant
To investigate the impact of different RL variants (PPO,
DPO) on ER-MedRAG, we conduct experiments using PPO
and DPO training paradigms, respectively. For PPO, we use
Qwen3-72B as the value model. As shown in Table 5, our
method consistently outperforms PPO- and DPO-based vari-ants across all benchmarks, achieving the highest average
performance (65.98 vs. 60.73 and 60.56). This demonstrates
the effectiveness of GRPO in this setting. We attribute this
improvement to two key factors. First, unlike PPO, which
relies on a separately trained value model and may suffer
from value estimation bias, GRPO directly optimizes relative
Table 3 Ablation analysis of ER-MedRAG’s retrieval method, where Llama-3.1-8B-Instruct is considered
Method
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Average
ER-MedRAGw/o coarse
83.29
68.11
83.23
75.39
62.58
29.75
67.06
ER-MedRAGw/o ﬁne-grain
78.28
64.57
77.29
69.53
60.77
24.92
62.56
ER-MedRAG
82.36
68.53
82.77
72.27
63.20
27.57
66.12
Bold indicate the best results
123

---

<!-- Page 14 -->

428 
Page 14 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Table 4 Ablation analysis on reasoning triplet, where Qwen2.5-7B-Instruct is considered as base model
Method
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Average
ER-MedRAGw/ original snippet
76.53
65.10
80.20
66.50
60.73
25.44
62.42
ER-MedRAGw/o condition
78.29
66.27
80.30
71.19
62.58
26.40
64.17
ER-MedRAGw/o relation
78.97
67.45
81.38
70.65
62.34
26.53
64.55
ER-MedRAGw/o conclusion
75.33
64.28
80.77
70.03
58.25
26.10
62.46
ER-MedRAG
80.19
68.26
82.39
72.97
64.96
27.10
65.98
Bold indicate the best results
rewards within a group, leading to more stable and reliable
policy updates. Second, compared to DPO, which is lim-ited to pairwise preference optimization, GRPO leverages
group-wise comparisons, enabling richer supervision sig-nals and better exploration of diverse reasoning trajectories.
This is particularly beneﬁcial for complex medical reasoning
tasks, where capturing nuanced differences between can-didate solutions is critical. Overall, these results validate
that GRPO provides a more effective training paradigm for
ER-MedRAG.
4.4 Robust analysis on noisy retrieval
To further evaluate the robustness of ER-MedRAG under
noisy retrieval conditions, we design a noise-interference
experiment. Speciﬁcally, after ER-MedRAG completes the
retrieval stage, we replace k of the originally retrieved
snippets with irrelevant snippets as distracting informa-tion, and feed them together with the remaining retrieved
results into the extractor agent. We denote this setting
as ER-MedRAGnoise,k, where k indicates the number of
replaced snippets.
As shown in Table 6, the performance of ER-MedRAG
gradually decreases as the number of replaced snippets
k increases, indicating that introducing irrelevant retrieval
results indeed imposes additional difﬁculty for the down-stream reasoning process. However, the degradation is
relatively mild. Even when replacing up to 5 snippets,
ER-MedRAGnoise,5 still maintains competitive performance
(62.42 vs. 65.98), demonstrating strong robustness to noisy
retrieval. This suggests that the extractor agent is capable
of ﬁltering out distracting information and preserving useful
evidence for reasoning.
4.5 Generalization on Out-of-domain benchmark
To further evaluate the out-of-domain (OOD) generalization
ability of ER-MedRAG, we conduct a cross-dataset evalua-tion under a single-source training setting. Speciﬁcally, we
train the model exclusively on MedQA and evaluate it on
two distinct target benchmarks, PubMedQA and GPQA-M,
which differ in both question style and reasoning complex-ity. PubMedQA primarily focuses on biomedical literature
understanding, while GPQA-M contains more challenging
multi-hop and reasoning-intensive questions, thus providing
a comprehensive test of generalization beyond the source
training distribution.
In this experiment, we adopt Qwen2.5-7B-Instruct as the
base model and apply the same training pipeline as in our
main experiments, except that the training data is restricted to
MedQA only. This setup removes exposure to diverse train-ing distributions and therefore provides a stricter evaluation
of whether the model can transfer its learned reasoning and
evidence utilization capabilities to unseen domains.
These results in table 7 show that all methods experi-ence noticeable performance degradation under the single-source training setting, conﬁrming the increased difﬁculty
of cross-dataset generalization. Nevertheless, ER-MedRAG
consistently outperforms both the base model and its vari-ant without training across both PubMedQA and GPQA-M.
The gains are more pronounced on GPQA-M, a more chal-lenging reasoning benchmark, suggesting that ER-MedRAG
learns more transferable reasoning and evidence utilization
patterns rather than overﬁtting to the MedQA training distri-bution. This indicates that the structured evidence extraction
androle-specializedoptimizationinER-MedRAG contribute
to improved robustness under distribution shift.
Table 5 Ablation analysis of different RL variants, where Qwen2.5-7B-Instruct is used as the base model
Method
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Average
ER-MedRAGw/ DPO
74.32
63.37
77.28
66.57
57.29
24.55
60.56
ER-MedRAGw/ PPO
76.15
62.98
78.53
69.32
54.45
22.97
60.73
ER-MedRAG
80.19
68.26
82.39
72.97
64.96
27.10
65.98
Bold indicate the best results
123

---

<!-- Page 15 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 15 of 24
  428 
Table 6 Robustness evaluation under noisy retrieval, where Qwen2.5-7B-Instruct is considered as base model
Method
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Average
ER-MedRAGnoise,1
79.22
67.45
81.11
72.90
63.38
26.49
65.09
ER-MedRAGnoise,2
78.31
66.82
80.54
72.36
62.74
25.91
64.45
ER-MedRAGnoise,3
77.48
66.09
79.97
72.15
61.98
25.33
63.83
ER-MedRAGnoise,4
76.72
65.37
79.28
71.44
61.21
24.68
63.12
ER-MedRAGnoise,5
75.89
64.75
78.63
70.79
60.45
24.02
62.42
ER-MedRAG
80.19
68.26
82.39
72.97
64.96
27.10
65.98
Bold indicate the best results
4.6 Faithfulness and semantic fidelity evaluation of
reasoning triplets
To directly assess the quality of the proposed reasoning
triplets, we conduct a faithfulness and semantic ﬁdelity
evaluation. Speciﬁcally, we randomly sample 150 instances
from each of three representative benchmarks (MedQA,
PubMedQA, and MedXpertQA), resulting in a total of 450
retrieved snippet–triplet pairs. For each query, we collect
the corresponding triplets generated by both the non-RL
extractor (w/o extractor RL) and the full ER-MedRAG
extractor. All samples are evaluated by medical domain
experts to ensure the reliability and domain validity of the
assessment.
Each snippet–triplet pair is evaluated along three dimensions:
(1) Faithfulness. This measures whether all components of
the triplet (condition, relation, and conclusion) are fully sup-ported by the retrieved snippet without introducing unsup-ported claims or external inferences. It is scored on a 3-point
scale: 2 (fully supported), 1 (partially supported or minor
extrapolation), and 0 (unsupported or hallucinated).
(2) Medical qualiﬁer preservation. This evaluates whether
clinically important qualiﬁers in the snippet are preserved
in the triplet, including negation (e.g., “no”, “unlikely”),
uncertainty (e.g., “may”, “suggest”), temporality (e.g., “pre-treatment”, “post-operative”), severity/frequency (e.g., “mild”,
“high risk”), and scope constraints (e.g., “in this cohort”).
This dimension is also scored on a 3-point scale: 2 (all key
qualiﬁers preserved), 1 (partially preserved without altering
core meaning), and 0 (critical qualiﬁers missing or meaning
distorted).
Table 7 Cross-dataset generalization under single-source training on
MedQA only (Qwen2.5-7B-Instruct)
Method
PubMedQA
GPQA-M
Qwen2.5-7B-Instruct
71.30
42.56
ER-MedRAGw/o training
75.62
48.35
ER-MedRAG
77.45
54.37
Bold indicate the best results
(3) Relation correctness. This assesses whether the logical
and medical relationship expressed in the triplet (i.e., con-dition →relation →conclusion) is valid, without incorrect
causal attribution, over-generalization, or spurious linkage.
It is scored as 2 (correct), 1 (approximately correct but over-simpliﬁed), and 0 (incorrect or misleading).
We report the mean score for each dimension, along with
auxiliary statistics including the fully supported rate (per-centageofsampleswithFaithfulness=2),qualiﬁeromission
rate (percentage of samples with qualiﬁer score = 0), and
incorrect relation rate (percentage of samples with rela-tion correctness = 0). By comparing these metrics between
the RL-optimized and non-RL extractors, this evaluation
provides a ﬁne-grained and direct assessment of whether
the proposed training strategy improves the ﬁdelity, com-pleteness, and medical reliability of the extracted reasoning
triplets, beyond downstream task accuracy.
As shown in Table 8, the RL-optimized extractor consis-tently improves the quality of reasoning triplets across all
dimensions. Notably, it achieves higher faithfulness, better
preservation of medical qualiﬁers, and more accurate rela-tions, indicating that the extracted triplets are more faithful
to the retrieved evidence and semantically more reliable.
4.7 Sensitive analysis of ˛
Table 9 reports the sensitivity analysis of the hyperpa-rameter α across six medical benchmark datasets. Overall,
model performance exhibits a clear dependence on the
choice of α, with moderate values yielding the best results.
When α = 0.3, the model achieves the highest accuracy
on all evaluated datasets, including MedQA, MedMCQA,
Table 8 Human evaluation of reasoning triplets. We report mean scores
for Faithfulness (Faith.), Medical Qualiﬁer Preservation (Qual.), and
Relation Correctness (Rel.). We chose Qwen2.5-7B-Instruct as the base
model
Method
Faith. ↑
Qual. ↑
Rel. ↑
w/o Extractor RL
1.42
1.31
1.47
ER-MedRAG
1.71
1.63
1.74
Bold indicate the best results
123

---

<!-- Page 16 -->

428 
Page 16 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Table 9 Sensitivity analysis of
α
α
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Average
0.1
81.29
68.35
78.47
70.29
60.52
27.29
64.37
0.3
82.36
68.53
82.77
72.27
63.20
27.57
66.12
0.5
79.75
65.58
80.27
67.45
62.19
24.23
64.25
0.7
78.50
66.23
79.29
66.47
60.14
25.19
62.64
Bold indicate the best results
PubMedQA, MMLU-ProM, GPQA-M, and MedXpert, lead-ing to the best average performance of 66.12%. This suggests
that α = 0.3 provides an effective balance between different
components of the model, enabling more robust reason-ing and generalization across diverse medical QA tasks.
In contrast, smaller (α = 0.1) or larger (α = 0.5 and
0.7) values result in noticeable performance degradation.
Speciﬁcally, excessively small α may under-emphasize the
contribution of the corresponding module, while overly large
values appear tointroducenoiseor bias that negativelyaffects
prediction accuracy. The consistent decline in average per-formance as α increases beyond 0.3 further indicates that
over-weighting this factor harms model stability. Overall,
these results demonstrate that the proposed method is mod-erately sensitive to α, and that setting α = 0.3 yields the
most reliable and optimal performance across benchmarks.
Consequently, we adopt α = 0.3 as the default conﬁguration
in all subsequent experiments.
4.8 Impact of data volume
Table 10 analyzes the impact of training data volume on the
performance of ER-MedRAG using Qwen2.5-7B-Instruct as
the base model. The results reveal a clear and consistent pos-itive correlation between data scale and model performance
across all benchmarks.
As the data volume increases from 5k to 8k, the model
shows notable improvements on all tasks, with the average
score rising from 60.88 to 63.57. This indicates that even
a moderate increase in training data signiﬁcantly enhances
the model’s ability to learn effective retrieval and reasoning
patterns. The gains are particularly evident on reasoning-intensive benchmarks such as MMLU-ProM and GPQA-M,
suggesting that additional data helps the model better capture
complex inference structures.
Further scaling the data volume to 10k continues to yield
steady improvements, pushing the average performance to
65.45. At this stage, performance gains become more pro-nounced on MedQA, MedMCQA, and GPQA-M, reﬂecting
improved robustness and generalization in medical question
answering. The consistent upward trend across all bench-marks indicates that ER-MedRAG effectively utilizes addi-tional supervision rather than overﬁtting to smaller datasets.
When the data volume reaches 15k, the model achieves
its best overall performance, with an average score of 66.12
and the highest results on nearly all benchmarks. Notably,
the performance improvements from 10k to 15k are smaller
than those observed in earlier stages, suggesting diminishing
returns as data scale increases. This observation implies that
while ER-MedRAG is data-efﬁcient, further improvements
may require either more diverse data or complementary
optimization strategies beyond simply increasing the data
volume.
Overall, this analysis demonstrates that ER-MedRAG
scales well with increasing training data and remains stable
across different data regimes. The results validate the effec-tiveness of the proposed training strategy under limited data
settings, while also highlighting its potential for further gains
with larger or more diverse datasets.
4.9 Statistical analysis
Table 11 reports the 95% bootstrap conﬁdence intervals
across multiple benchmarks. ER-MedRAG consistently ach-ieves the best performance across all model scales, with
improvements that are often statistically signiﬁcant as indi-cated by non-overlapping conﬁdence intervals. The gains are
particularlypronouncedonsmallermodels(e.g.,LLaMA3.1-8B and Qwen2.5-7B), suggesting that our framework effec-tively enhances reasoning capability under limited model
capacity. Moreover, ER-MedRAG yields substantial improve-ments on clinically complex tasks such as MedXpert, demon-strating its strength in handling multi-step medical reason-Table 10 The impact of data volume,where Llama-3.1-8B-Instruct is considered
Data volume
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Average
5k
74.29
64.22
80.44
65.77
56.29
24.29
60.88
8k
77.28
66.97
81.49
69.23
60.15
26.27
63.57
10k
81.18
67.92
82.39
71.38
62.39
27.44
65.45
15k
82.36
68.53
82.77
72.27
63.20
27.57
66.12
Bold indicate the best results
123

---

<!-- Page 17 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 17 of 24
  428 
Table 11 95% bootstrap conﬁdence intervals for performance on various benchmarks
Base Model
Approach
Benchmark
MedQA
MedMCQA
PubMedQA
MMLU-ProM
GPQA-M
MedXpert
Open source model
LLaMA3.1-8B-Instruct
[57.6, 59.8]
[55.1, 57.3]
[74.2, 76.2]
[57.7, 59.8]
[41.6, 43.9]
[12.1, 13.9]
Qwen2.5-7B-Instruct
[60.4, 62.6]
[55.5, 57.7]
[70.2, 72.4]
[60.2, 62.2]
[41.4, 43.7]
[11.3, 13.0]
OpenBioLLM-8B
[54.2, 56.5]
[53.5, 55.7]
[69.0, 71.2]
[48.2, 50.5]
[39.9, 42.2]
[13.2, 15.4]
LLaMA3.1-70B-Instruct
[77.5, 79.3]
[71.3, 73.4]
[77.5, 79.6]
[73.5, 75.5]
[54.7, 56.8]
[20.4, 22.3]
Qwen2.5-72B-Instruct
[73.5, 75.6]
[65.5, 67.7]
[69.8, 71.8]
[65.0, 67.1]
[61.5, 63.5]
[14.0, 15.9]
OpenBioLLM-70B
[74.1, 76.1]
[73.2, 75.3]
[78.3, 80.3]
[70.9, 72.9]
[49.7, 51.8]
[20.3, 22.1]
Llama-3.1-8B-Instruct
FL-RAG
[63.2, 65.4]
[59.2, 61.5]
[80.1, 82.2]
[59.7, 61.9]
[43.2, 45.4]
[18.6, 20.6]
FLARE
[62.7, 64.9]
[61.2, 63.4]
[79.5, 81.6]
[61.2, 63.4]
[43.9, 46.0]
[16.9, 18.8]
SR-RAG
[65.7, 67.9]
[62.5, 64.7]
[79.9, 81.9]
[61.8, 64.0]
[44.7, 46.9]
[16.8, 18.8]
Self-RAG
[66.8, 69.0]
[63.0, 65.2]
[80.6, 82.7]
[62.9, 65.2]
[46.0, 48.1]
[19.9, 21.8]
Corrective RAG
[67.3, 69.5]
[63.6, 65.8]
[80.9, 83.0]
[63.8, 66.0]
[46.6, 48.7]
[20.4, 22.3]
ReAct
[64.7, 66.9]
[61.8, 64.0]
[78.7, 80.8]
[62.7, 64.9]
[44.9, 47.0]
[18.7, 20.6]
Chain-of-Note
[65.3, 67.5]
[62.1, 64.3]
[79.1, 81.2]
[62.9, 65.0]
[45.3, 47.4]
[19.2, 21.0]
Finetune-RAG
[72.8, 74.9]
[66.2, 68.4]
[82.4, 84.3]
[69.2, 71.2]
[54.7, 56.8]
[23.2, 25.2]
AlphaMed
[78.2, 80.2]
[63.3, 65.5]
[81.0, 83.0]
[68.5, 70.6]
[60.3, 62.4]
[22.9, 24.9]
ER-MedRAG
[81.4, 83.3]
[67.5, 69.6]
[81.8, 83.7]
[71.3, 73.2]
[62.2, 64.2]
[26.6, 28.5]
Qwen2.5-7B-Instruct
FL-RAG
[65.2, 67.3]
[61.9, 64.0]
[78.4, 80.5]
[62.2, 64.3]
[42.3, 44.5]
[19.2, 21.2]
FLARE
[63.2, 65.4]
[62.5, 64.7]
[79.8, 81.8]
[62.2, 64.4]
[41.8, 44.0]
[18.3, 20.2]
SR-RAG
[66.4, 68.5]
[63.5, 65.7]
[80.2, 82.3]
[67.5, 69.6]
[55.2, 57.3]
[22.4, 24.5]
Self-RAG
[67.9, 70.0]
[64.6, 66.8]
[80.9, 82.9]
[68.1, 70.1]
[56.8, 58.9]
[23.6, 25.6]
Corrective RAG
[68.5, 70.5]
[65.0, 67.1]
[81.1, 83.1]
[68.9, 70.9]
[57.2, 59.2]
[24.0, 26.0]
ReAct
[65.8, 67.9]
[63.8, 66.0]
[79.5, 81.6]
[67.1, 69.1]
[54.7, 56.8]
[21.9, 23.9]
Chain-of-Note
[66.3, 68.4]
[64.1, 66.2]
[79.9, 81.9]
[67.4, 69.5]
[55.1, 57.1]
[22.4, 24.4]
Finetune-RAG
[73.1, 75.2]
[65.7, 67.8]
[81.9, 83.9]
[70.2, 72.3]
[55.4, 57.4]
[22.4, 24.4]
AlphaMed
[77.5, 79.5]
[64.2, 66.3]
[79.1, 81.1]
[70.3, 72.4]
[62.4, 64.4]
[23.5, 25.5]
ER-MedRAG
[79.2, 81.2]
[67.2, 69.3]
[81.4, 83.4]
[71.9, 74.0]
[64.0, 66.0]
[26.1, 28.0]
LLaMA3.1-70B-Instruct
FL-RAG
[81.4, 83.3]
[73.6, 75.6]
[82.0, 84.0]
[76.8, 78.7]
[71.4, 73.4]
[23.2, 25.0]
FLARE
[83.3, 85.1]
[75.3, 77.3]
[81.6, 83.5]
[78.2, 80.1]
[71.8, 73.7]
[25.3, 27.2]
SR-RAG
[82.2, 84.1]
[74.6, 76.6]
[81.3, 83.3]
[77.0, 78.9]
[73.3, 75.2]
[27.0, 28.9]
Self-RAG
[83.9, 85.6]
[76.1, 78.0]
[82.5, 84.3]
[78.2, 80.1]
[75.0, 76.9]
[28.5, 30.3]
Corrective RAG
[84.4, 86.2]
[76.8, 78.6]
[83.0, 84.8]
[78.9, 80.8]
[75.6, 77.5]
[29.2, 31.0]
ReAct
[82.8, 84.6]
[75.0, 76.8]
[81.8, 83.7]
[77.7, 79.6]
[72.9, 74.8]
[26.7, 28.5]
Chain-of-Note
[83.1, 85.0]
[75.3, 77.1]
[82.1, 83.9]
[77.9, 79.9]
[73.3, 75.2]
[27.2, 29.0]
Finetune-RAG
[85.3, 87.1]
[76.1, 77.9]
[83.1, 84.9]
[77.3, 79.3]
[74.5, 76.4]
[24.3, 26.0]
AlphaMed
[87.3, 89.1]
[75.1, 76.9]
[80.3, 82.1]
[77.3, 79.2]
[77.9, 79.8]
[32.3, 34.2]
ER-MedRAG
[89.1, 90.8]
[76.9, 78.7]
[83.4, 85.1]
[79.0, 80.9]
[79.3, 81.2]
[35.2, 37.1]
ing. These results highlight the effectiveness of combining
structured reasoning extraction with reinforcement learning
in retrieval-augmented generation.
4.10 Time efficiency
Figure 4 presents a comprehensive comparison of the runtime
performance of ER-MedRAG across multiple benchmarks.
For each benchmark, we randomly sampled 100 instances to
ensure a consistent and fair evaluation protocol across meth-ods. To improve computational efﬁciency, all models are exe-cuted in parallel. All approaches were tested under the same
experimental environment to eliminate hardware-induced
variance. The results show that ER-MedRAG achieves
competitive efﬁciency, with runtime comparable to exist-ing baseline methods. Specially, across all four datasets,
ER-MedRAG incurs average inference latency of approx-imately 380–420 seconds per 100 samples, compared to
roughly 550–620 seconds for Finetune-RAG and 360–400
seconds for AlphaMed, while SR-RAG remains the fastest at
around 200–250 seconds. Despite introducing an additional
extractor stage, ER-MedRAG adds only marginal overhead
relative to AlphaMed ( 5–8%), while achieving substantially
higher accuracy. These results conﬁrm that the structured
123

---

<!-- Page 18 -->

428 
Page 18 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Fig. 4 Time consumption across different benchmarks, using Qwen2.5-7B-Instruct as the base model
Fig. 5 RL training accuracy reward curves for three base models under various method
Fig. 6 RL training entropy for three base models under three various methods
%
Fig. 7 Impact of the Extractor Agent on the Accuracy of ER-MedRAG
123

---

<!-- Page 19 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 19 of 24
  428 
Fig. 8 Impact of the
Respondent Agent’s Input
Length on ER-MedRAG
(token)
triplet extraction pipeline does not introduce prohibitive
computational cost, and the performance-efﬁciency trade-off
of ER-MedRAG is favorable compared to other training-based approaches. Importantly, despite introducing addi-tional modules and optimization steps, our method does not
incur a noticeable increase in computational overhead. This
demonstrates that the proposed framework maintains practi-cal applicability while delivering improved performance.
4.11 Empirical analysis
4.11.1 Analysis of training trajectory
Figures 5 and 6 illustrate the training dynamics of the
three models in terms of reward and token-level outputen-tropy. All three methods are based on GRPO. Among them,
ER-MedRAGw/o extractor denotes the variant of ER-MedRAG
that does not use triplet reasoning snippets for enhancement,
but instead directly relies on the content retrieved by RAG.
The results show that when only RAG-based retrieval con-tent is provided, the model achieves a moderate increase
in accuracy reward accompanied by a decrease in entropy.
This indicates that once relevant information is success-fully retrieved, the respondent agent reduces its uncertainty
and increasingly exploits the retrieved content for decision-making. However, the performance gains obtained from
using raw retrieval results alone are limited. In contrast,
whentheproposedalgorithm(ER-MedRAG)incorporatesan
extractor to derive explicit logical chains from the retrieved
information, the system attains substantially higher conﬁ-dence (as reﬂected by lower entropy) and more stable as well
as higher accuracy rewards throughout training. These ﬁnd-ings suggest that structured logical extraction from retrieved
content plays a crucial role in improving both decision qual-ity and training effectiveness of the overall system.
4.11.2 Analysis of Information Density
Figure 7 illustrates the impact of the extractor agent on sys-tem accuracy by comparing the performance before and after
triplet extraction. Figure 8 further analyzes the relationship
between the extractor agent, its RL optimization process, and
the input length of the Respondent Agent.
The results show that the extractor agent signiﬁcantly
shortens the original snippets by distilling them into struc-tured triplets, while simultaneously improving the accuracy
Fig. 9 Extractor agent output length across three different models under RL process
123

---

<!-- Page 20 -->

428 
Page 20 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
of the Respondent Agent. This indicates an increase in useful
information density within the input. Moreover, as the extrac-tor agent continues to be optimized through RL, the input
length provided to the Respondent Agent becomes progres-sivelyshorter,accompaniedbyfurthergainsinaccuracy.This
trend suggests that RL training enables the extractor agent
to ﬁlter out redundant or noisy information more effectively,
thereby concentrating task-relevant signals and enhancing
downstream reasoning performance.
4.11.3 Analysis of extractor agent’s output length
Fig. 9 illustrates the effect of RL training on the extractor
agent. As training progresses, the response length gradually
decreases while the reward steadily improves. This trend sug-gests that the RL objective effectively discourages redundant
or irrelevant content and encourages the agent to focus on
task-relevant information. As a result, the extractor learns
to produce more concise and structured outputs, increasing
the density of useful information without sacriﬁcing perfor-mance. This behavior further indicates that the reward design
aligns well with the goal of promoting efﬁciency and preci-sion in extraction.
5 Conclusion
In this paper, we present ER-MedRAG, a multi-agent rein-forcement learning framework for reliable clinical retrieval-augmented generation. By introducing an Extractor–Respon-dent architecture with structured condition–relation–conclu-sion reasoning triplets and role-specialized reinforcement
learning, ER-MedRAG effectively aligns retrieved medical
evidence with downstream reasoning while reducing sensi-tivity to retrieval noise. Extensive experiments demonstrate
consistent improvements over strong baselines, particularly
on reasoning-intensive tasks. Despite these gains, several
limitations remain. The multi-stage pipeline introduces addi-tional computational overhead, and the overall performance
is still dependent on retrieval quality, where missing or mis-leading evidence may lead to incorrect reasoning. Moreover,
the current reward design is relatively coarse-grained and
may not fully capture reasoning faithfulness. In terms of fail-ure modes, ER-MedRAG may struggle under highly noisy or
contradictory retrieval and in complex cases requiring long-horizon reasoning. From a deployment perspective, practical
use in clinical settings requires further consideration of reli-ability, efﬁciency, and alignment with medical standards.
Future work includes developing more ﬁne-grained reward
mechanisms for reasoning quality, improving robustness
under challenging retrieval conditions, and extending the
framework to more open-ended clinical applications while
enhancing efﬁciency for real-world deployment.
Appendix A
A.1 Test cases of ER-MedRAG
PubMed RAG Example 2: TIL proﬁles (pre/post NAC) predict
pCR and prognosis in breast cancer
Question. Do tumor-inﬁltrating immune cell proﬁles and their
change after neoadjuvant chemotherapy predict response and prog-nosis of breast cancer?
Context (k fi ∈Kﬁne).
• “We analyzed pre- and post-treatment tumor-inﬁltrating
immune cells (CD3, CD4, CD8, CD20, CD68, Foxp3) by
immunohistochemistry in a series of 121 breast cancer
patients homogeneously treated with neoadjuvant chemother-apy. Immune cell proﬁles were analyzed and correlated with
response and survival.”
• “We identiﬁed three tumor-inﬁltrating immune cell proﬁles,
which were able to predict pathological complete response
(pCR) to neoadjuvant chemotherapy (cluster B: 58%, versus
clusters A and C: 7%). A higher inﬁltration by CD4 lym-phocytes was the main factor explaining the occurrence of
pCR, and this association was validated in six public genomic
datasets. A higher chemotherapy effect on lymphocytic inﬁltra-tion, including an inversion of CD4/CD8 ratio, was associated
with pCR and with better prognosis. Analysis of the immune
inﬁltrate in post-chemotherapy residual tumor identiﬁed a pro-ﬁle (cluster Y), mainly characterized by high CD3 and CD68
inﬁltration, with a worse disease free survival.”
• “(cluster B: 58%, versus clusters A and C: 7%).”
• “A higher inﬁltration by CD4 lymphocytes was the main fac-tor explaining the occurrence of pCR, and this association was
validated in six public genomic datasets. A higher chemother-apy effect on lymphocytic inﬁltration, including an inversion
of CD4/CD8 ratio, was associated with pCR and with better
prognosis.”
• “including an inversion of CD4/CD8 ratio, was associated with
pCR and with better prognosis.”
• “A higher chemotherapy effect on lymphocytic inﬁltration,
including an inversion of CD4/CD8 ratio, was associated with
pCR and with better prognosis. Analysis of the immune inﬁl-trate in post-chemotherapy residual tumor identiﬁed a proﬁle
(cluster Y), mainly characterized by high CD3 and CD68 inﬁl-tration, with a worse disease free survival.”
Reasoning triplets.
• (Pre-treatment TIL subpopulation proﬁles exist; different pro-ﬁles associate with different pCR rates; immune proﬁles can
predict pCR)
• (Cluster B baseline proﬁle; has much higher pCR than clusters
A/C; cluster B predicts high pCR: 58% vs 7%)
• (Higher CD4 inﬁltration at baseline; reported as main explana-tory factor for pCR; CD4-high predicts pCR)
• (Post-NAC immune changes incl. CD4/CD8 inversion; asso-ciated with pCR and better prognosis; dynamic change is
predictive)
• (Post-NAC residual tumor cluster Y with high CD3/CD68;
associated with worse DFS; certain post-treatment proﬁles pre-dict poor prognosis)
Answer. Yes. The study reports distinct baseline immune-cell pro-ﬁles predicting pCR (e.g., cluster B 58% vs A/C 7%), and post-NAC
immune changes (including CD4/CD8 inversion) relate to pCR and
prognosis; a post-treatment cluster with high CD3/CD68 associates
with worse DFS.
123

---

<!-- Page 21 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 21 of 24
  428 
PubMed RAG Example 3: Identical ATP1A3 muta-tion yields AHC and RDP phenotypes
Question. Does identical ATP1A3 mutation cause alter-nating hemiplegia of childhood and rapid-onset dystonia
parkinsonism phenotypes?
Context (k fi ∈Kﬁne).
• “Alternating hemiplegia of childhood and rapid-onset
dystonia parkinsonism are two separate movement
disorders with different dominant mutations in the
same sodium-potassium transporter ATPase subunit
gene, ATP1A3.”
• “Gene sequencing revealed an identical ATP1A3
mutation as in three typical adult-onset rapid-onset
dystonia parkinsonism cases but never previously
described in an alternating hemiplegia of childhood
case. ”
• “The discordance of these phenotypes suggests that
there are other undiscovered environmental, genetic,
or epigenetic factors inﬂuencing the development of
alternating hemiplegia of childhood or rapid-onset
dystonia parkinsonism.”
Reasoning triplets.
• (AHC and RDP are distinct disorders but implicate
ATP1A3; shared gene enables phenotypic spectrum;
same gene can underlie different phenotypes)
• (AHC child tested; sequencing matches mutation
seen in typical adult-onset RDP; identical ATP1A3
mutation can present as AHC or RDP)
• (Same
mutation
yields
discordant
phenotypes;
authors posit modiﬁers beyond the mutation; other
environmental/genetic/epigenetic factors may shape
phenotype)
Answer. Yes (case-report level evidence): the paper
reports an AHC child carrying an ATP1A3 mutation iden-tical to that in typical adult-onset RDP cases, implying
additional modiﬁers may inﬂuence phenotype expres-sion.
A.2 Faulure case of ER-MedRAG
Failure Case: Conﬂicting Evidence Leads to Incorrect
Clinical Inference
Question. Does elevated D-dimer reliably indicate pul-monary embolism in hospitalized patients?
Context (k fi ∈Kﬁne).
• “Elevated D-dimer levels are commonly used as a
diagnostic marker for pulmonary embolism, with
high sensitivity but low speciﬁcity.”
• “D-dimer can also be elevated in a variety of condi-tions including infection, inﬂammation, malignancy,
and recent surgery.”
• “In hospitalized patients, elevated D-dimer levels are
frequently observed even in the absence of throm-boembolic events.”
Reasoning triplets.
• (Elevated D-dimer is associated with pulmonary
embolism; high sensitivity supports its use as a
screening indicator; elevated D-dimer suggests pos-sible PE)
• (D-dimer lacks speciﬁcity and is elevated in multiple
non-PE conditions; hospitalization introduces con-founding factors; elevated D-dimer does not uniquely
indicate PE)
• (Hospitalized patients often exhibit elevated D-dimer
without PE; clinical context is required; isolated
biomarker elevation is insufﬁcient for diagnosis)
Answer. Yes: elevated D-dimer suggests pulmonary
embolism.
Failure Analysis. This case illustrates a failure due
to conﬂicting and non-speciﬁc evidence. While the
retrieved context correctly highlights both the sensitivity
and lack of speciﬁcity of D-dimer, the model overempha-sizes the positive association (triplet 1) and underweights
critical constraints from triplets 2 and 3. As a result, it pro-duces an overconﬁdent afﬁrmative answer. This failure
suggests that ER-MedRAG may struggle when reason-ing requires balancing supportive and contradictory
evidence, particularly in scenarios involving non-speciﬁc
biomarkers and strong clinical confounders.
123

---

<!-- Page 22 -->

428 
Page 22 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Author Contributions Shi: Conceptualization; Methodology; Formal
analysis; Investigation; Writing – Original Draft; Visualization. Shui:
Software; Implementation of retrieval and reinforcement learning mod-ules; Data curation; Experimental validation; Writing – Review &
Editing. Jin: Experimental design; Baseline reproduction; Evaluation
and benchmarking; Results analysis; Writing – Review & Editing. Pan:
Supervision; Project administration; Funding acquisition; Theoretical
guidance; Writing – Review & Editing; Corresponding author.
Data Availability No datasets were generated or analysed during the
current study.
Declarations
Competing interests The authors declare no competing interests.
Open Access This article is licensed under a Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License,
which permits any non-commercial use, sharing, distribution and repro-duction in any medium or format, as long as you give appropriate credit
to the original author(s) and the source, provide a link to the Creative
Commons licence, and indicate if you modiﬁed the licensed mate-rial. You do not have permission under this licence to share adapted
material derived from this article or parts of it. The images or other
third party material in this article are included in the article’s Creative
Commons licence, unless indicated otherwise in a credit line to the
material. If material is not included in the article’s Creative Commons
licence and your intended use is not permitted by statutory regula-tion or exceeds the permitted use, you will need to obtain permission
directly from the copyright holder. To view a copy of this licence, visit
http://creativecommons.org/licenses/by-nc-nd/4.0/.
References
Abo El-Enen M, Saad S, Nazmy T (2025) A survey on retrieval-augmentation generation (rag) models for healthcare applications.
Neural Comput Appl 37(33):28191–28267
Asai A, Wu Z, Wang Y, Sil A, Hajishirzi H (2023) Self-rag: Learning
to retrieve, generate, and critique through self-reﬂection. In: The
twelfth international conference on learning representations
Asai A, Wu Z, Wang Y, Sil A, Hajishirzi H (2024) Self-rag: Learning
to retrieve, generate, and critique through self-reﬂection
Chen H, He G, Yuan L, Cui G, Su H, Zhu J (2024) Noise contrastive
alignment of language models with explicit rewards. Adv Neural
Inf Process Syst 37:117784–117812
Chen J, Gui C, Gao A, Ji K, Wang X, Wan X, Wang B (2025) Cod,
towards an interpretable medical agent using chain of diagnosis.
Find Assoc Computat Linguist ACL 2025:14345–14368
Cheng H, Shen Y, Liu X, He P, Chen W, Gao J (2021) Unitedqa:
A hybrid approach for open domain question answering. arXiv
preprint arXiv:2101.00178
Dou AZ, Wan Z, Cui D, Wang X, Xiong J, Lin H, Tao C, Yan S,
Zhang M (2025a) Enhancing test-time scaling of large language
models with hierarchical retrieval-augmented mcts. arXiv preprint
arXiv:2507.05557
Dou Z, Zhao Q, Wan Z, Zhang D, Wang W, Raiyan T, Chen B, Pan
Q, Ouyang Y, Gao Z et al (2025b) Plan then action: High-level
planning guidance reinforcement learning for llm reasoning. arXiv
preprint arXiv:2510.01833
Fan W, Ding Y, Ning L, Wang S, Li H, Yin D, Chua T-S, Li Q (2024)
A survey on rag meeting llms: Towards retrieval-augmented large
language models. In: Proceedings of the 30th ACM SIGKDD con-ference on knowledge discovery and data mining, pp 6491–6501
Feng L, Xue Z, Liu T, An B (2025) Group-in-group policy optimization
for llm agent training. NeurIPS
Gao Y, Qiao L, Kan Z, Wen Z, He Y, Li D (2024) Two-stage genera-tive question answering on temporal knowledge graph using large
language models. arXiv preprint arXiv:2402.16568
Gong S, Tang X, Yang C et al (2025) Beyond chunks and graphs:
Retrieval-augmented generation through triplet-driven thinking.
arXiv preprint arXiv:2508.02435
Guo D, Yang D, Zhang H, Song J, Zhang R, Xu R, Zhu Q, Ma S,
Wang P, Bi X et al (2025) Deepseek-r1: Incentivizing reason-ing capability in llms via reinforcement learning. arXiv preprint
arXiv:2501.12948
Hadi A, Tran E, Nagarajan B, Kirpalani A (2024) Evaluation of chatgpt
as a diagnostic tool for medical learners and clinicians. PLoS ONE
19(7):0307383
Han T, Adams LC, Papaioannou J-M, Grundmann P, Oberhauser T,
LöserA,TruhnD,BressemKK(2023)Medalpaca–anopen-source
collection of medical conversational ai models and training data.
arXiv preprint arXiv:2304.08247
Hassan T, Karim MF, Jeelani H, Behnam E, Green R, Syed FJ (2025)
Optimizing medical question-answering systems: A comparative
study of ﬁne-tuned and zero-shot large language models with rag
framework. arXiv preprint arXiv:2512.05863
Jiang H, Wu Q, Lin C-Y, Yang Y, Qiu L (2023a) Llmlingua: Compress-ing prompts for accelerated inference of large language models.
arXiv preprint arXiv:2310.05736
Jiang Z, Xu FF, Gao L, Sun Z, Liu Q, Dwivedi-Yu J, Yang Y, Callan J,
Neubig G (2023b) Active retrieval augmented generation. In: Pro-ceedings of the 2023 conference on empirical methods in natural
language processing, pp 7969–7992
Jiang X, Zhang R, Xu Y, Qiu R, Fang Y, Wang Z, Tang J, Ding H,
Chu X, Zhao J et al (2023c) Hykge: A hypothesis knowledge
graph enhanced framework for accurate and reliable medical llms
responses. arXiv preprint arXiv:2312.15883
Jiang X, Fang Y, Qiu R, Zhang H, Xu Y, Chen H, Zhang W, Zhang
R, Fang Y, Ma X et al (2025) Tc–rag: Turing–complete rag’s case
study on medical llm systems. In: Proceedings of the 63rd annual
meeting of the association for computational linguistics (Volume
1: Long Papers), pp 11400–11426
Jin Q, Dhingra B, Liu Z, Cohen W, Lu X (2019) Pubmedqa: A dataset
for biomedical research question answering. In: Proceedings of
the 2019 Conference on Empirical Methods in Natural Language
Processing and the 9th International Joint Conference on Natural
Language Processing (EMNLP-IJCNLP), pp 2567–2577
Jin D, Pan E, Oufattole N, Weng W-H, Fang H, Szolovits P (2021) What
disease does this patient have? a large-scale open domain question
answering dataset from medical exams. Appl Sci 11(14):6421
Jin Q, Kim W, Chen Q, Comeau DC, Yeganova L, Wilbur WJ, Lu Z
(2023) Medcpt: Contrastive pre-trained transformers with large-scale pubmed search logs for zero-shot biomedical information
retrieval. Bioinformatics 39(11):651
Khandelwal U, Levy O, Jurafsky D, Zettlemoyer L, Lewis M (2019)
Generalization through memorization: Nearest neighbor language
models. arXiv preprint arXiv:1911.00172
Kim H, Sohn J, Gilson A, Cochran-Caggiano N, Applebaum S, Jin
H, Park S, Park Y, Park J, Choi S et al (2025) Rethinking
retrieval-augmented generation for medicine: A large-scale, sys-tematic expert evaluation and practical insights. arXiv preprint
arXiv:2511.06738
Korbak T, Shi K, Chen A, Bhalerao RV, Buckley C, Phang J, Bow-man SR, Perez E (2023) Pretraining language models with human
preferences. In: International conference on machine learning, pp
17506–17533. PMLR
Kumar K, Ashraf T, Thawakar O, Anwer RM, Cholakkal H, Shah M,
Yang M-H, Torr PH, Khan FS, Khan S (2025) Llm post-training:
123

---

<!-- Page 23 -->

Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Page 23 of 24
  428 
A deep dive into reasoning large language models. arXiv preprint
arXiv:2502.21321
Lewis P, Perez E, Piktus A, Petroni F, Karpukhin V, Goyal N, Küttler
H, Lewis M, Yih W-T, Rocktäschel T et al (2020) Retrieval-augmented generation for knowledge-intensive nlp tasks. Adv
Neural Inf Process Syst 33:9459–9474
Liu NF, Lin K, Hewitt J, Paranjape A, Bevilacqua M, Petroni F, Liang P
(2024) Lost in the middle: How language models use long contexts.
Trans Assoc Computat Linguist 12:157–173
Liu Z, Chen C, Li W, Qi P, Pang T, Du C, Lee WS, Lin M (2025a)
Understanding r1-zero-like training: A critical perspective. arXiv
preprint arXiv:2503.20783
Liu C, Wang H, Pan J, Wan Z, Dai Y, Lin F, Bai W, Rueckert D,
Arcucci R (2025b) Beyond distillation: Pushing the limits of med-ical llm reasoning with minimalist rule-based rl. arXiv preprint
arXiv:2505.17952
Lu F, Zhong Z, Liu S, Fu C-W, Jia J (2026) Arpo: End-to-end policy
optimization for gui agents with experience replay. ICLR
Ma K, Cheng H, Zhang Y, Liu X, Nyberg E, Gao J (2023) Chain-of-skills: A conﬁgurable model for open-domain question answering.
arXiv preprint arXiv:2305.03130
Ngo NT, Van Nguyen C, Dernoncourt F, Nguyen TH (2024) Com-prehensive and practical evaluation of retrieval-augmented gen-eration systems for medical question answering. arXiv preprint
arXiv:2411.09213
Ouyang L, Wu J, Jiang X, Almeida D, Wainwright C, Mishkin P, Zhang
C, Agarwal S, Slama K, Ray A et al (2022) Training language
models to follow instructions with human feedback. Adv Neural
Inf Process Syst 35:27730–27744
Pal A, Umapathi LK, Sankarasubbu M (2022) Medmcqa: A large-scale
multi-subject multi-choice dataset for medical domain question
answering. In: Conference on health, inference, and learning, pp
248–260. PMLR
Patel VL, Arocha JF, Zhang J (2005) Thinking and reasoning
in medicine. Cambridge Handbook Think Reason 14:727–
750
Rafailov R, Sharma A, Mitchell E, Manning CD, Ermon S, Finn C
(2023) Direct preference optimization: Your language model is
secretly a reward model. Adv Neural Inf Process Syst 36:53728–
53741
Ram O, Levine Y, Dalmedigos I, Muhlgay D, Shashua A, Leyton-Brown K, Shoham Y (2023) In-context retrieval-augmented
language models. Trans Assoc Computat Linguist 11:1316–
1331
Rein D, Hou BL, Stickland AC, Petty J, Pang RY, Dirani J, Michael
J, Bowman SR (2024) Gpqa: A graduate-level google-proof q&a
benchmark. In: First conference on language modeling
Saab K, Tu T, Weng W-H, Tanno R, Stutz D, Wulczyn E, Zhang F,
Strother T, Park C, Vedadi E et al (2024) Capabilities of gemini
models in medicine. arXiv preprint arXiv:2404.18416
Sen P, Mavadia S, Saffari A (2023) Knowledge graph-augmented lan-guage models for complex question answering. In: Proceedings of
the 1st Workshop on Natural Language Reasoning and Structured
Explanations (NLRSE), pp 1–8
Shao Z, Wang P, Zhu Q, Xu R, Song J, Bi X, Zhang H, Zhang M,
Li Y, Wu Y et al (2024) Deepseekmath: Pushing the limits of
mathematical reasoning in open language models. arXiv preprint
arXiv:2402.03300
Touvron H, Lavril T, Izacard G, Martinet X, Lachaux M-A, Lacroix
T, Rozière B, Goyal N, Hambro E, Azhar F et al (2023) Llama:
Open and efﬁcient foundation language models. arXiv preprint
arXiv:2302.13971
Wang Y, Ma X, Zhang G, Ni Y, Chandra A, Guo S, Ren W, Arulraj
A, He X, Jiang Z et al (2024a) Mmlu-pro: A more robust and
challenging multi-task language understanding benchmark. Adv
Neural Inf Process Syst 37:95266–95290
Wang J, Zhang Z, He Y, Zhang Z, Song Y, Shi T, Li Y, Xu H, Wu K, Yi
X et al (2024b) Enhancing code llms with reinforcement learning
in code generation: A survey. arXiv preprint arXiv:2412.20367
Wang Z, Zhu Y, Gao J, Zheng X, Zeng Y, He Y, Jiang B, Tang W,
Harrison EM, Pan C et al (2024c) Retcare: Towards interpretable
clinical decision making through llm-driven medical knowledge
retrieval. In: Artiﬁcial intelligence and data science for healthcare:
bridging data-centric AI and people-centric healthcare
Williams CY, Miao BY, Kornblith AE, Butte AJ (2024) Evaluating the
use of large language models to provide clinical recommendations
in the emergency department. Nat Commun 15(1):8236
Wu J, Zhu J, Qi Y, Chen J, Xu M, Menolascina F, Grau V (2024) Medical
graph rag: Towards safe medical large language model via graph
retrieval-augmented generation. arXiv preprint arXiv:2408.04187
Wu D, Gu J-C, Chang K-W, Peng N (2025a) Self-routing rag: Binding
selective retrieval with knowledge verbalization. arXiv preprint
arXiv:2504.01018
Wu J, Gu B, Zhou R, Xie K, Snyder D, Jiang Y, Carducci V, Wyss
R, Desai RJ, Alsentzer E et al (2025b) Bridge: Benchmarking
large language models for understanding real-world clinical prac-tice text. arXiv preprint arXiv:2504.19467
Xie Y, Wu J, Tu H, Yang S, Zhao B, Zong Y, Jin Q, Xie C, Zhou Y
(2024) A preliminary study of o1 in medicine: Are we closer to an
ai doctor? arXiv preprint arXiv:2409.15277
Yan S-Q, Gu J-C, Zhu Y, Ling Z-H (2024) Corrective retrieval aug-mented generation
Yang R, Ning Y, Keppo E, Liu M, Hong C, Bitterman DS, Ong
JCL, Ting DSW, Liu N (2024a) Retrieval-augmented generation
for generative artiﬁcial intelligence in medicine. arXiv preprint
arXiv:2406.12449
Yang Z, Xu X, Yao B, Rogers E, Zhang S, Intille S, Shara N, Gao GG,
Wang D (2024b) Talk2care: An llm-based voice assistant for com-municationbetweenhealthcareprovidersandolderadults.Proceed
ACM Interact Mobile Wearable Ubiquit Technol 8(2):1–35
Yang A, Zhang B, Hui B, Gao B, Yu B, Li C, Liu D, Tu J, Zhou
J, Lin J et al (2024c) Qwen2. 5-math technical report: Toward
mathematical expert model via self-improvement. arXiv preprint
arXiv:2409.12122
Yang A, Li A, Yang B, Zhang B, Hui B, Zheng B, Yu B, Gao C,
HuangC,LvCetal(2025a)Qwen3technicalreport.arXivpreprint
arXiv:2505.09388
Yang R, Wong MYH, Li H, Li X, Zhu W, Liao J, Yu K, Liew JCK,
Xuan W, Chen Y et al (2025b) Retrieval-augmented generation
in medicine: A scoping review of technical implementations,
clinical applications, and ethical considerations. arXiv preprint
arXiv:2511.05901
Yang J, Zhang W, Miao Y, Quan S, Wu Z, Peng Q, Yang L, Liu T, Cui
Z, Hui B et al (2025c) Qwen2. 5-xcoder: Multi-agent collabora-tion for multilingual code instruction tuning. In: Proceedings of
the 63rd Annual Meeting of the Association for Computational
Linguistics (Volume 1: Long Papers), pp 13121–13131
Yao S, Zhao J, Yu D, Du N, Shafran I, Narasimhan KR, Cao Y (2022)
React: Synergizing reasoning and acting in language models. In:
The Eleventh international conference on learning representations
Yoran O, Wolfson T, Ram O, Berant J (2023) Making retrieval-augmented language models robust to irrelevant context. arXiv
preprint arXiv:2310.01558
Yu W, Zhang H, Pan X, Cao P, Ma K, Li J, Wang H, Yu D (2024)
Chain-of-note: Enhancing robustness in retrieval-augmented lan-guage models. In: Proceedings of the 2024 conference on empirical
methods in natural language processing, pp 14672–14685
Yu Q, Zhang Z, Zhu R, Yuan Y, Zuo X, Yue Y, Dai W, Fan T, Liu G, Liu
L et al (2025) Dapo: An open-source llm reinforcement learning
system at scale. arXiv preprint arXiv:2503.14476
Zhang C, Shen W, Zhao L, Zhang X, Qi L, Dou W, Bian J (2024) Policy
ﬁltration in rlhf to ﬁne-tune llm for code generation
123

---

<!-- Page 24 -->

428 
Page 24 of 24
Journal of King Saud University Computer and Information Sciences          (2026) 38:428 
Zhang K, Li G, Li J, Dong Y, Jin Z (2025a) Focused-dpo: Enhancing
code generation through focused preference optimization on error-prone points. ACL ﬁnding
Zhang K, Zhang H, Li G, You J, Li J, Zhao Y, Jin Z (2025b) Sealign:
Alignment training for software engineering agent. ICSE
Zhao X, Liu S, Yang S-Y, Miao C (2025) Medrag: Enhancing retrieval-augmented generation with knowledge graph-elicited reasoning
for healthcare copilot. Proceedings of the ACM on web conference
2025:4442–4457
Zuo Y, Qu S, Li Y, Chen Z, Zhu X, Hua E, Zhang K, Ding N, Zhou B
(2025) Medxpertqa: Benchmarking expert-level medical reason-ing and understanding. ICML
Publisher’s Note Springer Nature remains neutral with regard to juris-dictional claims in published maps and institutional afﬁliations.
123

---
