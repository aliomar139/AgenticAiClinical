---
title: "Auditing evaluation artifacts and data leakage in large language model systems for rare disease diagnosis"
first_author: "Yang"
year: 2026
arxiv_id: "2610.33592"
source: "arXiv"
study_type: "Empirical methods study"
source_pdf: "../pdf/B007_Yang_2026_auditing_evaluation_artifacts_and_data_leakage_in_large_language_model_systems_for_rare_disease_diagnosis.pdf"
total_pages: 17
---

# Auditing evaluation artifacts and data leakage in large language model systems for rare disease diagnosis

**Authors:** Jian Yang, Peilin Liu, Xiaohan Li, Songda Li, Yu Cao, Yuqing  
**Year:** 2026  
**Source:** arXiv (2610.33592)  
**Study Type:** Empirical methods study
**Source PDF:** [B007_Yang_2026_auditing_evaluation_artifacts_and_data_leakage_in_large_language_model_systems_for_rare_disease_diagnosis.pdf](../pdf/B007_Yang_2026_auditing_evaluation_artifacts_and_data_leakage_in_large_language_model_systems_for_rare_disease_diagnosis.pdf)

---

<!-- Page 1 -->

Auditing evaluation artifacts and data leakage in large
language model systems for rare disease diagnosis
Jian Yang1,*, Peilin Liu2, Xiaohan Li2, Songda Li2, Yu Cao1, Yuqing Feng1, and Haomin Li1,2,*
1The Children’s Hospital, Zhejiang University School of Medicine, Hangzhou, 310052, China.
2The College of Biomedical Engineering and Instrument Science, Zhejiang University, Hangzhou, 310027, China.
*Corresponding Author: hmli@zju.edu.cn (H. L.); yangjian bme@zju.edu.cn (J. Y.).
Augmented large language model (LLM) systems have reported high benchmark accuracies in rare disease
diagnosis, yet their real-world clinical utility remains unproven. A recent meta-analysis flagged augmented
LLM diagnostic evaluations as having a high risk of bias due to suspected data leakage; however, the precise
impact of these vulnerabilities on model inference has yet to be fully quantified. In this study, we present
a comprehensive empirical audit to quantify evaluation artifacts across prevailing AI paradigms, using a
repository of over 60,000 cases from diverse public and independent clinical cohorts. By reconstructing a
state-of-the-art agentic framework, we demonstrate that candidate-space contamination artificially inflates
performance: enforcing strict cross-dataset isolation resulted in a marked performance decline, with the
cross-dataset mean Recall@1 decreasing from 54.3% (under conventional one-vs-rest evaluation) to 40.3%
(Hedges’ g = 0.94). Similar spatial overfitting in supervised classifiers caused diagnostic accuracy to drop
from an internal mean of 42.9% to 16.7% across external cohorts (Cohen’s d = 2.01). Furthermore, we
quantify how LLMs infer diagnoses by exploiting retrospective therapeutic cues in clinical narratives, and
how temporal misalignment in foundational knowledge bases leads to performance fluctuations. We conclude
that prevailing evaluation protocols for augmented LLM systems inadvertently reflect data leakage rather
than genuine medical reasoning. To address these systematic artifacts, we propose a rigorous evaluation
framework—coupling strict data-isolation protocols with standardized benchmarking safeguards—to ensure
future diagnostic AI for rare diseases is evaluated on actual clinical robustness.
1 Introduction
Rare diseases (RDs) collectively affect an estimated 300 million people worldwide1. More than 7,000 RDs have
been documented, with nearly 80% having a genetic aetiology2. Owing to the rarity and phenotypic heterogene-ity of individual conditions3, patients typically endure a protracted “diagnostic odyssey” characterized by years
of redundant investigations and repeated misdiagnoses4–6. In recent years, phenotype-based artificial intelli-gence (AI) for diagnostic decision support has emerged as a promising solution to bridge this diagnostic gap.
The field has rapidly progressed from early knowledge-driven symbolic reasoning7–10 to deep-learning pattern
recognition11,12, and more recently, to generative large language models (LLMs)13, domain-specific fine-tuned
LLMs14–16, and agentic systems17–20. Accompanying this architectural evolution, recent studies have reported
high diagnostic accuracies relying solely on phenotypic features or clinical narratives. These systems frequently
report top-1 accuracies exceeding 50%20, and sometimes nearly 70%14, across public benchmarks and inter-nal clinical cohorts. Despite these advancements, such benchmark performance frequently fails to translate into
real-world clinical utility, raising questions about the actual generalizability of these systems21.
A recent systematic review and meta-analysis evaluating the diagnostic accuracy of LLM-based systems for RD
diagnosis highlighted substantial vulnerabilities within the current evidence base22. While reporting seemingly
high pooled diagnostic accuracies, the meta-analysis simultaneously revealed extreme performance heterogeneity
across LLM-based systems. Notably, nearly all of the augmented LLM systems—incorporating retrieval, agent-based reasoning, or fine-tuning—were rated at a high risk of bias. This was primarily due to suspected data
leakage, including training corpus overlap, retrieval database contamination, and the use of public benchmark
cases that pre-date LLM training cutoffs. However, because these vulnerabilities were identified solely through
1
arXiv:2610.33592v1  [cs.AI]  24 Oct 2026

---

<!-- Page 2 -->

retrospective analyses of metadata and methodological descriptions from published studies, the precise mech-anistic impact of these factors on actual model inference has yet to be experimentally quantified. It remains
unclear how much of the reported state-of-the-art (SOTA) performance stems from genuine medical reasoning
capabilities versus the unintended exploitation of flawed evaluation protocols23.
Motivated by this critical gap, we hypothesized that prevailing architectural paradigms in modern RD
diagnosis—especially augmented LLM systems—are particularly vulnerable to specific forms of structural data
leakage. To systematically audit the claims of the prior meta-analysis, we focused on four dimensions likely to
introduce evaluation artifacts: First, current patient-based retrieval and retrieval-augmented generation (RAG)
systems are highly susceptible to candidate-space contamination. These systems frequently retrieve reference
cases that share the same publication source, familial pedigree, or cohort origin as the query, thereby matching
based on data provenance rather than true phenotypic similarity24. Second, domain-specific fine-tuned LLMs as
well as supervised classifiers trained and tested within a single clinical cohort often exploit spatial overfitting—
memorizing institutional diagnosis-phenotype profiles, disease prevalence, and recording preferences rather than
learning generalizable phenotype-disease associations25. Third, when evaluating zero-shot LLMs on clinical
narratives, models can exploit retrospective post-hoc cue leakage—such as targeted therapeutic interventions
and downstream laboratory results recorded in discharge summaries—to infer the correct diagnosis26. Finally,
temporal knowledge bias arises not only when historical cases are evaluated against contemporary knowledge
snapshots without chronological synchronization (inadvertently introducing future-data leakage), but also when
competing models rely on disparate temporal versions of the underlying knowledge, creating an asymmetric and
unfair baseline comparison.
To empirically address these risk-of-bias concerns, we present a comprehensive reanalysis and quantitative audit
designed to systematically stress-test phenotype-based RD diagnostic capabilities. Using a multi-tiered reposi-tory of over 60,000 RD cases—spanning eight public literature/registry datasets and two independent clinical
cohorts—we reconstructed and evaluated the specific environments of classical knowledge-driven computational
models, supervised classifiers, and contemporary LLM paradigms. Specifically, we replicated the current SOTA
agentic system DeepRare20 to audit its diagnostic capability across controlled data isolation regimes while addi-tionally validating across alternative foundation LLM backbones to confirm our findings are not model-specific.
In parallel, we executed an extensive series of cross-paradigm experiments to isolate and quantify all suspected
sources of evaluation artifacts across diverse diagnostic architectures. By systematically applying controlled
ablation setups—enforcing cross-institutional isolation, PMID-level deduplication, clinical narrative redaction,
and chronological synchronization—we quantitatively dissect how AI models inadvertently exploit structural
biases to artificially inflate diagnostic metrics.
Similar to historical methodological reforms in clinical medicine—such as blinding, randomization, and protocol
pre-registration27—we argue that diagnostic AI for RDs requires a similar structural shift in its benchmark-ing standards, aligning more closely with guidelines like CONSORT-AI28 and STARD-AI29. Synthesizing our
systematic audit, we propose a rigorous evaluation framework. By mitigating data leakage while incorporating
standardized benchmarking safeguards, this framework seeks to ensure that future diagnostic systems for RDs
are judged not by their susceptibility to evaluation biases, but by their genuine clinical safety, robustness, and
real-world reproducibility.
2 Results
2.1 Evaluation framework
Augmented LLM systems have demonstrated strong diagnostic performance in RDs, largely by integrating
external biomedical knowledge bases (KBs), historical case retrieval, as well as domain-specific fine-tuning.
Disentangling generalizable clinical reasoning from potential evaluation artifacts is essential for establishing
rigorous validation standards in this domain. To examine these dynamics systematically, we designed a multi-paradigm evaluation framework. Specifically, using DeepRare—a representative agentic system—as a primary
case study, we audited its reference-case retrieval mechanisms across controlled candidate bank partitions to
quantify potential data overlap. To provide a comprehensive assessment across diagnostic paradigms, our frame-work further incorporates traditional supervised classifiers to assess cohort-level spatial overfitting, and classical
knowledge-driven computational models to evaluate temporal knowledge bias.
To operationalize this audit across varying levels of annotation density, semantic noise, and potential candidate
overlap, we compiled a multi-source evaluation corpus comprising over 60,000 RD cases. We structured these
datasets into a three-tiered hierarchy representing diverse data origins and curation practices, enabling the
systematic evaluation of artifacts and data-leakage pathways (Table 1):
2

---

<!-- Page 3 -->

Table 1 | Overview of benchmark datasets.
No.
Dataset
Country/Region
Case-level PMID
Total
Cases
Unique
Diseases
Mean HPO
Terms
Literature-derived cohorts
-
RareArena
Multi-country
✓
49,760
4,597
11.5
I
Phenopacket
Multi-country
✓
8,101
516
9.3
II
LIRICAL
Multi-country
✓
384
262
11.2
III
PhenoDP
Multi-country
✓
130
72
14.2
IV
RDmaster
Multi-country
✓
201
62
10.0
V
MME
Multi-country
✓
46
20
11.9
VI
HMS
Germany
66
29
10.9
VII
VPI
Australia
47
48
4.1
Public electronic registries
VIII
RAMEDIS
Germany (mainly)
802
92
7.4
Independent clinical cohorts
IX
PUMCH
China
1,063
405
31.2
X
ZJUMCH
China (in-house)
896
138
9.4
Note: RareArena is for development use only.
• Literature-derived cohorts: Datasets curated from published biomedical case reports, including the
GA4GH Phenopacket Store30, LIRICAL9, PhenoDP12, RDmaster31, MME32, and RareArena33, alongside
two published clinical literature cohorts (HMS34 and VPI35). These cases feature expert-curated Human
Phenotype Ontology (HPO)36 annotations and are structurally indexed to source publications via PubMed
identifiers (PMIDs).
• Public electronic registries: Clinical records compiled from established online disease repositories, rep-resented by the Rare Metabolic Diseases Database (RAMEDIS)37, serving as a benchmark for evaluating
specialty-specific registry data.
• Independent clinical cohorts: Two real-world clinical datasets from tertiary academic medical centers: the
Children’s Hospital of Zhejiang University School of Medicine (ZJUMCH, in-house) cohort and Peking Union
Medical College Hospital (PUMCH) cohort11. The ZJUMCH cohort features manually curated phenotypes,
whereas the PUMCH cohort employs automated phenotypic extraction, reflecting the higher annotation
density and semantic redundancy typical of routine electronic health records (EHRs). As unpublished clinical
records, these strictly isolated cohorts provide an essential baseline for assessing zero-leakage generalizability
and evaluating clinical narratives free from publication bias.
Using this multi-tiered framework, our systematic investigation examines four primary dimensions of evalua-tion artifacts: (i) candidate-space contamination in similar patient retrieval, (ii) cohort-level spatial overfitting,
(iii) post-hoc textual leakage in clinical narratives, and (iv) temporal misalignment in foundational KBs. As
detailed in the following sections, our findings illustrate how agentic systems and other diagnostic paradigms
can inadvertently exploit these structural vulnerabilities, underscoring the necessity for rigorous evaluation
standards before AI systems can be reliably translated into clinical practice.
2.2 Baseline auditing on the state-of-the-art agentic system
To assess the clinical robustness of current retrieval-augmented diagnostic systems, we used DeepRare, a recently
proposed SOTA agentic system, as our representative baseline. DeepRare incorporates typical agentic workflows,
including external diagnostic tool integration, similar-patient retrieval, web-based knowledge search, and multi-turn diagnostic reflection. We fully replicated the system based on its code repository, preserving all core
analytical functions. To ensure our reanalysis reflects the full capabilities of DeepRare and avoids reliance on
outdated LLMs, we first operationalized the DeepRare architecture using the recent foundation LLM, DeepSeek-V4-Flash. Because the exact reference-patient corpus utilized in the original DeepRare study is not fully publicly
accessible, we populated the system’s retrieval database using our curated cohorts, specifically focusing on those
(e.g., LIRICAL, MME, HMS, and RAMEDIS) that overlap with the original publication’s evaluation sets. To
this end, we implemented an information content-based phenotype-similarity algorithm to drive the patient
retrieval module, which we hypothesized to be the primary vector for evaluation artifacts and data leakage.
Our reanalysis evaluated the system’s diagnostic stability under varying data isolation conditions. In standard
evaluations of such agentic systems, including DeepRare, a one-versus-rest (OVR) strategy (or random/temporal
splitting) is typically employed, where only the specific deduplicated test case is withheld from the retrieval
corpus. To rigorously test for structural data leakage, we compared the OVR baseline against a strict “Full Test”
strategy. Under the full-test condition, we enforced complete spatial and literature-level isolation: the entire
dataset to which the target case belongs was removed from the retrieval corpus, and strict deduplication was
3

---

<!-- Page 4 -->

Recall@1
Recall@3
Recall@5
0.0
0.2
0.4
0.6
0.8
1.0
Recall Rate
0.25
0.35
0.48
0.26
0.34
0.40
0.23
0.35
0.41
HMS
Agentic System DeepRare (OVR)
Agentic System DeepRare (full test)
Base LLM only (zero-shot)
Recall@1
Recall@3
Recall@5
0.0
0.2
0.4
0.6
0.8
1.0
0.50
0.63
0.66
0.41
0.48
0.50
0.27
0.38
0.39
***
***
*
***
**
LIRICAL
Recall@1
Recall@3
Recall@5
0.0
0.2
0.4
0.6
0.8
1.0
0.71
0.84
0.84
0.61
0.77
0.80
0.62
0.69
0.70
RAMEDIS
Recall@1
Recall@3
Recall@5
0.0
0.2
0.4
0.6
0.8
1.0
Recall Rate
0.75
0.83
0.89
0.42
0.64
0.67
0.10
0.24
0.33
**
**
*
***
*
**
MME
Recall@1
Recall@3
Recall@5
0.0
0.2
0.4
0.6
0.8
1.0
0.66
0.78
0.82
0.42
0.50
0.54
0.22
0.34
0.40
***
**
***
**
***
**
PUMCH
Recall@1
Recall@3
Recall@5
0.0
0.2
0.4
0.6
0.8
1.0
0.39
0.53
0.57
0.30
0.44
0.51
0.28
0.36
0.39
*
**
ZJUMCH
Phenopacket
LIRICAL
PhenoDP
RDmaster
MME
HMS
VPI
RAMEDIS
PUMCH
ZJUMCH
0.0
0.2
0.4
0.6
0.8
1.0
Recall@1
***
***
***
***
***
***
***
**
***
***
***
***
***
***
***
***
RAG LLM (OVR)
RAG LLM (full test)
LLM w/o RAG
OVR
2-fold
3-fold
4-fold
5-fold
6-fold
7-fold
8-fold
9-fold
10-fold full test
0.0
0.2
0.4
0.6
0.8
1.0
Recall@1
Phenopacket
LIRICAL
PhenoDP
RDmaster
MME
HMS
VPI
RAMEDIS
PUMCH
ZJUMCH
Phenopacket
LIRICAL
PhenoDP
RDmaster
0.0
0.2
0.4
0.6
0.8
1.0
Recall@1
***
***
***
***
PMID deduplicated
w/o deduplication
I
II
III
IV
V
VI
VII
VIII
IX
X
Testing Datasets
X
IX
VIII
VII
VI
V
IV
III
II
I
Training Datasets
0.84
0.51
0.40
0.53
0.03
0.22
0.14
0.17
0.27
0.17
0.20
0.27
0.32
0.32
0.03
0.23
0.11
0.13
0.29
0.18
0.16
0.20
0.31
0.47
0.00
0.26
0.08
0.10
0.25
0.20
0.15
0.19
0.34
0.78
0.00
0.29
0.16
0.12
0.32
0.18
0.17
0.18
0.20
0.38
0.50
0.26
0.08
0.13
0.24
0.17
0.17
0.19
0.19
0.39
0.00
0.18
0.11
0.13
0.26
0.18
0.17
0.18
0.21
0.39
0.00
0.26
0.11
0.13
0.27
0.18
0.16
0.20
0.22
0.35
0.00
0.25
0.11
0.65
0.30
0.20
0.15
0.19
0.23
0.35
0.00
0.25
0.11
0.11
0.76
0.18
0.15
0.18
0.23
0.39
0.00
0.23
0.14
0.13
0.30
0.55
Linear Model
I
II
III
IV
V
VI
VII
VIII
IX
X
Testing Datasets
X
IX
VIII
VII
VI
V
IV
III
II
I
Training Datasets
0.72
0.26
0.29
0.38
0.00
0.18
0.03
0.06
0.27
0.08
0.11
0.13
0.18
0.24
0.00
0.22
0.03
0.06
0.27
0.07
0.11
0.11
0.13
0.28
0.00
0.23
0.03
0.06
0.26
0.07
0.11
0.11
0.21
0.57
0.00
0.23
0.03
0.06
0.27
0.07
0.10
0.11
0.14
0.26
0.28
0.22
0.03
0.07
0.27
0.08
0.10
0.11
0.15
0.24
0.00
0.15
0.03
0.06
0.26
0.07
0.10
0.11
0.15
0.24
0.00
0.23
0.05
0.06
0.28
0.07
0.11
0.12
0.14
0.26
0.00
0.22
0.03
0.43
0.27
0.09
0.10
0.11
0.14
0.24
0.00
0.18
0.03
0.06
0.68
0.09
0.10
0.11
0.14
0.24
0.00
0.23
0.03
0.07
0.28
0.44
Non-linear Model
I
II
III
IV
V
VI
VII
VIII
IX
X
Testing Datasets
X
IX
VIII
VII
VI
V
IV
III
II
I
Training Datasets
0.81
0.42
0.33
0.38
0.00
0.23
0.05
0.11
0.34
0.15
0.19
0.22
0.20
0.22
0.00
0.25
0.03
0.10
0.36
0.13
0.18
0.17
0.33
0.45
0.00
0.23
0.03
0.08
0.35
0.14
0.18
0.15
0.28
0.59
0.00
0.25
0.05
0.08
0.36
0.15
0.16
0.15
0.16
0.26
0.39
0.25
0.03
0.09
0.35
0.14
0.17
0.16
0.16
0.22
0.00
0.15
0.03
0.08
0.35
0.14
0.16
0.16
0.20
0.24
0.00
0.26
0.05
0.08
0.33
0.14
0.17
0.17
0.16
0.24
0.00
0.25
0.03
0.57
0.36
0.16
0.17
0.15
0.17
0.22
0.00
0.25
0.03
0.08
0.75
0.14
0.14
0.15
0.18
0.24
0.00
0.23
0.05
0.10
0.35
0.47
Deep Learning Model
Linear
Model
Non-linear
Model
Deep Learning
Model
0.0
0.2
0.4
0.6
0.8
1.0
Accuracy (Mean ± SD)
Internal
External
a
b
c
d
e
f
g
h
Fig. 1 | Structural data leakage and generalization collapse across rare disease diagnostic AI paradigms.
(a) Diagnostic performance of the agentic system DeepRare across six evaluation cohorts under one-vs-rest (OVR),
full-test, and zero-shot LLM configurations. (b) Diagnostic Recall@1 of the standalone patient retrieval module across
10 cohorts under candidate bank partitioning schemes, transitioning from OVR through n-fold variants to full-test. (c)
Diagnostic Recall@1 (Mean ± 95% CI) across four literature-derived cohorts evaluated under the full-test setting with
and without cross-dataset PMID-level deduplication. (d) Diagnostic Recall@1 (Mean ± 95% CI) of the minimalist RAG
prototype across ten datasets evaluated under OVR, full-test, and standalone LLM without RAG configurations. (e–
g) Pairwise cross-dataset diagnostic Recall@1 for (e) linear (SGDClassifier), (f) non-linear (XGBoost), and (g) deep
learning (multilayer perceptron) models (datasets I–X correspond to Table 1; the internal numbers indicate Recall@1).
(h) Summary comparison of internal versus external validation accuracy (Mean ± SD) across supervised linear, non-linear, and deep learning classifiers. Note: *P < 0.05, **P < 0.01, ***P < 0.001.
applied to ensure no reference cases originating from the same literature source (identified via PMIDs) could be
retrieved. This strict isolation genuinely benchmarks the system’s diagnostic generalizability when encountering
novel cases/cohorts in real-world clinical practice.
The empirical results reveal a marked decline in generalization when strict isolation is enforced (Fig. 1a). Under
conventional OVR conditions, our replicated agent achieved benchmark metrics consistent with those reported
in the original publication (e.g., Recall@1 > 70% on MME and RAMEDIS, and ≥50% on LIRICAL), confirming
the successful deployment and functional fidelity of the underlying reasoning pipeline. However, when sub-jected to the full-test isolation, diagnostic performance declined across cohorts: the cross-dataset mean Recall@1
decreased from 54.3% ± 18.2% under OVR to 40.3% ± 11.1% under the full-test setting. At the individual
4

---

<!-- Page 5 -->

dataset level, Recall@1 on MME dropped from 75% down to 42%, while the clinical cohorts from PUMCH and
ZJUMCH experienced reductions from 66% to 42%, and from 39% to 30%, respectively (all P < 0.05, paired
McNemar’s test). To quantify the magnitude of this artifact beyond individual cohort variations, we calculated
the standardized effect sizes using Hedges’ g across all six evaluation cohorts. Although the agentic architecture
yielded genuine gains over the zero-shot base LLM under full-test isolation (Hedges’ g = [0.77, 0.81, 1.01] for
Recall@[1, 3, 5], respectively), the artificial performance inflation induced by transitioning from strict full-test iso-lation to the conventional OVR setup was substantially larger (Hedges’ g = [0.94, 1.18, 1.21] for Recall@[1, 3, 5]).
This comparative effect size analysis yields a critical insight: while the multi-step agentic framework does provide
a measurable diagnostic advantage over raw foundation LLMs under full-test isolation, the artificial performance
inflation imparted purely by candidate-space leakage (OVR artifact) is consistently larger than the system’s
actual reasoning contribution.
To ensure these findings were not specific to a single foundation LLM, we evaluated the DeepRare agentic
architecture using diverse foundation LLMs, including Gemini-2.5-Flash and GPT-4o-mini (Supplementary Fig.
S1). While the absolute baseline accuracies naturally fluctuated depending on the intrinsic medical reasoning
capabilities of the respective foundation LLMs, the relative performance degradation remained consistent. Across
all tested LLM backbones, the transition from OVR to full-test isolation resulted in a comparable degradation in
recall metrics. This cross-LLM consistency confirms that the observed performance disparity is an architectural
artifact—stemming from the retrieval module’s unintended access to spatially or literarily proximate data—
rather than a limitation of any single foundation LLM.
2.3 Candidate-space contamination and spatial overfitting across AI paradigms
To elucidate the mechanistic drivers behind the observed performance degradation in the agentic system, we
conducted a detailed audit of its core reference-patient retrieval module. Case-based reasoning systems inherently
prioritize diagnostic candidates by matching query cases against historical clinical precedents. We hypothesized
that this mechanism is highly vulnerable to structural data contamination, acting as an algorithmic shortcut
when homologous cases are retained in the reference bank. To quantify this, we permuted the candidate bank
partitioning across datasets, transitioning from the OVR setup to increasingly restrictive n-fold variants (where
only 1/n of the cohort was retained for retrieval), culminating in the full-test setting. Across all configurations, we
ensured that the retrieval bank contained no reference cases originating from the same source publication as the
query case. The results demonstrated a “few-patient surge effect” (Fig. 1b). Under the OVR configuration, the
standalone retrieval module achieved high Recall@1 across the majority of datasets (48.5% ± 24.3%). However,
as the fraction of the cohort available for retrieval diminished—with n scaling from 2 to 10 in the n-fold setups—
diagnostic performance exhibited a consistent monotonic decline. Notably, even under the 10-fold setting—where
only 10% of the target cohort was accessible within the reference bank—diagnostic accuracy remained artificially
elevated relative to the full-test setting (Hedges’ g = 0.85). Only under complete full-test isolation did the
diagnostic Recall@1 decrease to its baseline of 15.2%±7.0%. This indicates that even minimal exposure to same-source cohort data allows patient retrieval modules to exploit center-specific phenotype recording preferences,
local documentation habits, or extraction noise, rather than performing generalized clinical matching.
Furthermore, our findings demonstrate that even under the full-test isolation, public benchmarks derived from
biomedical literature (e.g., Phenopacket, LIRICAL, PhenoDP, and RDmaster) remain vulnerable to an over-looked source of literature leakage. To evaluate the consequence of omitting literature-level controls, we compared
the full-test configuration with and without cross-dataset PMID-level deduplication (Fig. 1c). Across all four
literature-derived cohorts, diagnostic recall prior to deduplication was significantly higher than after strict fil-tering (P < 0.001, paired one-sided bootstrap test), exhibiting a large overall effect size (Hedges’ g = 1.22).
Specifically, excluding reference cases sharing the query patient’s exact PMID caused diagnostic recall on LIR-ICAL to drop from 71% to 18%. This indicates that without PMID-level deduplication on literature-derived
datasets, benchmark performance is largely driven by data leakage from matching cases originating from the
same publication or even the exact same patient. Moreover, this vulnerability poses a potential risk for agentic
frameworks equipped with web or literature search capabilities (such as DeepRare), as they can directly retrieve
the query patient’s original source paper when tested on literature cohorts—causing reported performance to
reflect search and indexing capability rather than clinical deductive reasoning.
To determine whether this candidate-space contamination is specific to complex agentic systems or present in
the broader retrieval-augmented paradigm, we designed a minimalist RAG LLM prototype built upon GPT-4o. This prototype used the exact same patient-similarity retrieval module but removed the complex agentic
workflows, substituting them with a few-shot similar-case inference framework. Consistent with DeepRare, this
baseline RAG LLM exhibited a comparable performance degradation when transitioning from the OVR setup
to the full-test setting (Fig. 1d). Notably, under the OVR strategy, this minimalist RAG prototype achieved
5

---

<!-- Page 6 -->

diagnostic performance closely comparable to that of the complex DeepRare agent. This indicates that the
artificial performance inflation induced by OVR leakage confounds the evaluation metrics, thereby obscuring
the actual contributions of advanced agentic architectures.
The evaluation artifacts induced by data leakage in retrieval-augmented and agentic systems fundamentally
parallel the classical overfitting phenomenon in supervised learning and LLM fine-tuning. To examine the
universality of these validation vulnerabilities, we extended our audit framework to classical supervised machine
learning and deep learning classifiers (e.g., SGDClassifier, XGBoost, and the multilayer perceptron (MLP)).
Using a cross-center validation matrix, we observed substantial spatial overfitting (Fig. 1e–g). When trained
and evaluated within the same dataset, supervised models demonstrated artificially inflated performance by
exploiting center-specific diagnosis-phenotype associations. However, when evaluated across external cohorts,
diagnostic generalizability decreased substantially (Fig. 1h): mean accuracy fell from 49.5% to 20.0% for the
linear SGDClassifier (Cohen’s d = 2.21), from 35.9% to 13.2% for the non-linear XGBoost (Cohen’s d = 1.94),
and from 43.4% to 16.9% for the deep learning MLP (Cohen’s d = 2.04). Aggregated across all three classifiers,
the overall mean accuracy declined from 42.9% internally to 16.7% externally (pooled Cohen’s d = 2.01). This
out-of-distribution (OOD) performance degradation is equally evident in domain-specific fine-tuned LLMs. For
example, in MINT16, diagnostic accuracy dropped from 47.6% on diseases seen during fine-tuning to only
7.0% on completely unseen RD categories. Similarly, RareSeek reported a 29.2-percentage-point reduction in
diagnostic accuracy when evaluated on the independent external benchmark RareBench14 (39.2%) compared
to its internal validation set (68.4%)14. This widespread OOD performance degradation demonstrates that
evaluating diagnostic models within their training distributions is an inadequate evaluation protocol, as in-distribution testing merely rewards localized data memorization while obscuring true real-world failure modes.
2.4 Post-hoc cue leakage in clinical narratives
In addition to candidate-space contamination, post-hoc cue leakage within diagnostic inputs constitutes another
major source of evaluation artifacts. Existing diagnostic architectures generally adopt one of two paradigms:
structured HPO-based reasoning (utilized by traditional tools like PubCaseFinder38 and Phenomizer7, or agen-tic pipelines like DeepRare that parse text into HPO terms) versus end-to-end reasoning over clinical narratives.
Whereas HPO standardization inherently removes extraneous text, direct inference on clinical narratives remains
vulnerable to post-hoc textual leakage, allowing models to exploit retrospective diagnostic hints rather than
performing genuine phenotypic deduction. To quantify this leakage, we conducted a field-level ablation study
across different sections of inpatient clinical records. We curated 796 complete inpatient EHRs with confirmed
ORPHA diagnoses from the in-house ZJUMCH cohort. These structured EHRs comprise multiple standardized
clinical fields, which we organized into four chronological stages: chief complaint (CC, encompassing demo-graphic information and history of present illness), physical examination (PE), ancillary examinations (AE,
containing specialized imaging and laboratory findings), and clinical treatment (CT). To eliminate direct label
leakage, admission and discharge diagnosis fields were strictly excluded. Furthermore, any explicit mentions of
the ground-truth diagnosis names within the remaining fields were programmatically redacted using regular
expression matching. In parallel, standardized HPO terms were extracted from the records to serve as an iso-lated phenotypic representation free from narrative context. Finally, we supplied these segmented EHR sections
(added chronologically) as well as the structured HPO terms to a zero-shot prompted GPT-4o model for RD
differential diagnosis.
As shown in Fig. 2a, while adding phenotypic descriptions steadily improved diagnostic performance (+PE vs.
CC: ∆Recall@1 = +10.18%, paired McNemar’s Odds Ratio (OR) = 6.06; +AE vs. +PE: ∆Recall@1 = +7.79%,
OR = 3.14), the largest performance increase occurred when clinical treatment records were appended (+CT
vs. +AE: ∆Recall@1 = +15.33%, OR = 6.81). From a clinical workflow perspective, diagnosing a patient using
a discharge summary that includes treatment information is inconsistent with clinical practice. Real-world diag-nostic reasoning is a prospective process that occurs before targeted treatments are administered. The CT
sections frequently contain retrospective post-hoc cues, such as highly specific targeted therapies (e.g., enzyme
replacement therapies) or diagnostic drug-monitoring laboratory results. Similarly, AE sections sometimes
include disease-specific ancillary findings—such as characteristic imaging features, histopathological markers, or
metabolic panels—that act as diagnostic cues retrospectively. Fig. 2b further isolates this artifact: appending raw
contextual text (+CC, including demographics and medical history) to structured HPO terms provides situa-tional context that yields a substantial improvement in diagnostic recall (+CC vs. HPO: ∆Recall@1 = +22.24%,
OR = 12.80). In contrast, adding physical (+PE) and ancillary (+AE) examinations produces marginal changes
(+PE vs. +CC: ∆Recall@1 = −0.25%, OR = 0.96; +AE vs. +PE: ∆Recall@1 = +4.40%, OR = 2.59),
indicating they offer little additional phenotypic value beyond the extracted HPO terms. However, appending
clinical treatment (+CT) information—which similarly lacks new phenotypic data—still generates a notable
6

---

<!-- Page 7 -->

CC
+PE
+AE
+CT
Stages
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
Recall Rate
Recall@1
Recall@3
Recall@5
Recall@10
HPO
+CC
+PE
+AE
+CT
Stages
0.0
0.1
0.2
0.3
0.4
0.5
0.6
0.7
0.8
Recall Rate
Recall@1
Recall@3
Recall@5
Recall@10
a
b
Fig. 2 | Post-hoc cue leakage in clinical narratives. (a) Stepwise performance inflation (Mean ± 95% CI) of zero-shot LLM diagnostics as retrospective clinical narrative segments—chief complaint (CC), physical examination (PE),
ancillary examinations (AE), and clinical treatment (CT)—are sequentially appended. (b) Diagnostic recall (Mean ±
95% CI) with sequential addition of clinical text segments to extracted HPO terms.
performance gain (+CT vs. +AE: ∆Recall@1 = +7.54%, OR = 2.54). This contrast confirms that the LLM
derives substantial diagnostic signals from situational and therapeutic cues rather than genuine phenotypic data
enrichment.
These findings highlight a critical dichotomy in evaluating AI diagnostic tools. While systems operating strictly
on structured HPO representations are structurally insulated from post-hoc cue leakage, systems evaluated on
raw, unstructured clinical text are particularly susceptible. For studies assessing clinical narratives to be clini-cally valid, evaluation protocols must mandate the redaction of therapeutic interventions, discharge outcomes,
and post-diagnostic administrative markers, ensuring the systems are tested on genuinely prospective clinical
presentations.
2.5 Temporal misalignment in foundational knowledge bases
Most augmented LLM systems fundamentally rely on foundational biomedical KBs (e.g., ORPHA39 and
OMIM40)—whether by directly querying KBs via RAG pipelines, indirectly utilizing them through external rec-ommendation tools, or fine-tuning models on knowledge-base data. However, unlike traditional AI benchmarks
that emphasize rigorous KB consistency across compared baselines, evaluations of contemporary LLM-based
systems often neglect the synchronization of underlying KB versions. A prevailing assumption in diagnostic
AI is that reference KB versioning fundamentally shapes benchmark metrics, with newer snapshots presumed
to yield superior accuracy. Directly quantifying this temporal effect within complex augmented LLMs is chal-lenging in practice, and is further methodologically confounded by their opaque internal parametric memory
and stochastic inference. To cleanly isolate the impact of KB evolution on diagnostic performance, we deployed
purely knowledge-driven architectures as objective analytical baselines for a longitudinal temporal audit. Specif-ically, we evaluated two representative knowledge-driven computational architectures—a likelihood ratio (LR)
model9 and a probabilistic graphical (PG) model8—across six annual snapshots of ORPHA and OMIM span-ning 2021 to 2026. The diagnostic reasoning of these deterministic models is transparently derived from the
underlying ontology and computational logic, ensuring that any observed performance changes reflect the true
dynamics of the knowledge graph.
Evaluating diagnostic baselines across longitudinal snapshots of foundational KBs revealed substantial perfor-mance variations tied directly to database versioning (Fig. 3). On literature-derived datasets, models exhibited
marked step-like shifts corresponding to major curator re-annotation events; for instance, the LR model’s
Recall@1 on Phenopacket rose from 17.2%–22.6% (2021–2024) to 53.6% in the 2025 OMIM snapshot, with a
parallel increase from 33.7% to 51.9% observed on LIRICAL (Fig. 3b). This observation demonstrates that a
model’s apparent diagnostic capability on literature-derived datasets can increase substantially solely due to
KB evolution, independent of algorithmic advancements. Conversely, on real-world clinical cohorts, KB evolu-tion led to non-monotonic, bidirectional variations—such as LR Recall@1 on PUMCH fluctuating from 17.0%
in 2021 to 6.9% in 2026—as progressive disease refinement in KBs can introduce semantic mismatches when
matched against redundant clinical documentation. Moreover, different computational models exhibited diver-gent trajectories on the identical KB snapshots—for instance, in the OMIM benchmark on the HMS dataset,
LR and PG models demonstrated contradictory trends—indicating that structural ontology updates impact
distinct reasoning architectures unequally.
These findings challenge the assumption that newer KB versions consistently enhance diagnostic accuracy.
Rather, our results demonstrate that version disparities in the underlying KB induce substantial performance
7

---

<!-- Page 8 -->

2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
0.3
0.4
Recall@1
ORPHA on Phenopacket (n=4656)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.2
0.4
ORPHA on LIRICAL (n=319)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.2
0.4
0.6
ORPHA on PhenoDP (n=110)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.2
0.4
0.6
0.8
ORPHA on RDmaster (n=74)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.2
0.4
0.6
0.8
ORPHA on MME (n=36)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
Recall@1
ORPHA on HMS (n=65)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
0.3
ORPHA on VPI (n=37)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
0.3
ORPHA on RAMEDIS (n=491)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
0.3
0.4
ORPHA on PUMCH (n=1011)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
ORPHA on ZJUMCH (n=796)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.2
0.4
0.6
Recall@1
OMIM on Phenopacket (n=6721)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.2
0.4
0.6
OMIM on LIRICAL (n=374)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.2
0.4
0.6
OMIM on PhenoDP (n=130)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.2
0.4
0.6
OMIM on RDmaster (n=54)
LR
PG
2021
2022
2023
2024
2025
2026
0.00
0.25
0.50
0.75
1.00
OMIM on MME (n=35)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
0.3
0.4
Recall@1
OMIM on HMS (n=31)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
OMIM on VPI (n=26)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
0.3
0.4
OMIM on RAMEDIS (n=627)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
OMIM on PUMCH (n=793)
LR
PG
2021
2022
2023
2024
2025
2026
0.0
0.1
0.2
OMIM on ZJUMCH (n=687)
LR
PG
2021
2022
2023
2024
2025
2026
0
2000
4000
6000
8000
10000
Number of Disease Entities
Evolution of Disease Entities
ORPHA
OMIM
Inherited
Newly added
2021
2022
2023
2024
2025
2026
0
20000
40000
60000
80000
100000
120000
140000
160000
Number of Annotations
Evolution of Phenotype Annotations
ORPHA
OMIM
Inherited
Newly added
a
b
c
d
Fig. 3 | Longitudinal assessment of clinical diagnostic performance and knowledge base evolution. (a)
Recall@1 performance trajectories (Mean ± 95% CI) of the likelihood ratio (LR) and probabilistic graphical (PG) models
across six annual snapshots (2021–2026) of ORPHA on diverse public and clinical datasets. (b) Corresponding temporal
evaluation using OMIM. (c) Temporal evolution of disease entities in OMIM and ORPHA. (d) Temporal evolution of
disease-phenotype annotations in OMIM and ORPHA.
fluctuations for the exact same model. When comparative benchmarks rely on disparate or unaligned KB
snapshots, observed performance gaps may merely reflect ontology version discrepancies rather than genuine
model superiority. Consequently, standardizing a unified KB version across all benchmarked baselines is an
essential requirement for fair, controlled, and rigorous diagnostic AI evaluation.
2.6 Auditing data leakage risk in rare disease diagnostic AI
A recent meta-analysis evaluating LLM-based systems in RD diagnosis highlighted widespread risks of bias, iden-tifying potential data leakage and over-optimistic performance in previous publications22. However, this prior
study primarily inferred these vulnerabilities from literature without conducting direct experimental re-analyses
or quantitatively characterizing their specific impacts. Our systematic audit provides empirical evidence to
substantiate these concerns. By isolating each potential evaluation shortcut through controlled ablation experi-ments, we demonstrate that benchmark inflations are not random variations, but measurable distortions driven
by specific structural flaws: candidate-space and literature contamination (CC), spatial overfitting (SO), post-hoc cue leakage (PCL), and temporal knowledge bias (TKB). Applying these audit criteria, we systematically
reassessed and re-annotated the majority of recent LLM-based systems alongside historical landmark studies,
based on the methodological details reported in their original publications. To ensure annotation rigor, the ini-tial risk assessment was conducted by author J.Y. and subsequently verified by an independent co-author, with
any discrepancies resolved through consensus. The explicit grading rubric, along with the extracted method-ological details and specific page numbers from the source publications supporting each judgment, are provided
in Supplementary Table S1.
Our audit reveals distinct, paradigm-specific patterns of evaluation risks across the surveyed systems (Table 2).
First, candidate-space/literature contamination is primarily present in architectures incorporating case-based
8

---

<!-- Page 9 -->

Table 2 | Evaluation artifact audit across rare disease diagnostic AI systems.
System (year)
AI Paradigm
Diagnostic Features
Scope
CC
SO
PCL
TKB
Overall
Risk
DeepRare (2026) 20
Agent
HPO Terms# & WES
P
+
–
–
+
+
RareAgents (2026) 19
Agent
HPO Terms & Symptoms
P
+
–
–
+
+
MINT (2026) 16
FT LLM
HPO Terms & Demographics
P
–
+
–
+
+
RareSeek (2025) 14
RAG & FT LLM
Clinical Text
P
–
+
+
+
+
Deep-DxSearch (2025) 41
Agent & RL
Clinical Text
P
+
+
–
+
+
MEDDxAgent (2025) 42
Agent
HPO Terms
R
+
–
–
+
+
RareScale (2025) 15
RAG & FT LLM
Clinical Text
R
+
+
–
?
+
MAC (2025) 18
Agent
Clinical Text
P
–
–
+
–
+
RDguru (2025) 17
Agent
HPO Terms#
P
–
–
–
?
–
RareBench (2024) 43
RAG LLM
HPO Terms# & Clinical Text
P
+
–
+
?
+
PhenoBrain (2025) 11
Ensemble
HPO Terms#
P
–
–
–
–
–
PhenoDP (2025) 12
Ensemble
HPO Terms
P
–
–
–
–
–
PheLR (2023) 10
Ontology-driven
HPO Terms & WES
P
–
–
–
–
–
LIRICAL (2020) 9
Ontology-driven
HPO Terms & WES
P
–
–
–
–
–
BOQA (2012) 8
Ontology-driven
HPO Terms
P
–
–
–
–
–
Phenomizer (2009) 7
Ontology-driven
HPO Terms
P
–
–
–
–
–
AI Paradigm: Agent = agentic system; FT = domain-specific fine-tuning; RAG = retrieval-augmented generation; RL = reinforcement
learning; Ensemble = multi-model ensemble; Ontology-driven = ontology-driven computation.
Diagnostic Features: HPO Terms# = extract HPO terms from text; WES = whole-exome sequencing.
Scope: P = pan-rare disease spectrum; R = restricted disease subset.
CC/SO/PCL/TKB/Overall Risk: + = High risk; – = Low risk; ? = Unclear.
retrieval modules (e.g., DeepRare, RareAgents, Deep-DxSearch, MEDDxAgent, RareScale, and RareBench),
where reference databases retain cases from the same source cohort or publication without PMID-level dedu-plication. Second, spatial overfitting predominantly affects fine-tuned LLMs (e.g., RareSeek, MINT, RareScale)
evaluated on intra-dataset splits, resulting in degraded performance when tested on external clinical cohorts
or unseen disease categories. Third, post-hoc cue leakage is observed in models that directly process clinical
narratives (e.g., RareSeek, MAC, RareBench), as retrospective medical records frequently contain downstream
management and therapeutic details—a phenomenon corroborated in their original studies. In contrast, frame-works restricted to standardized HPO terms structurally avoid narrative post-hoc cue leakage. Fourth, temporal
knowledge bias arises when systems utilizing updated KBs or live search are benchmarked against classical
computational baselines without synchronizing reference database versions. The systems annotated with uncer-tain temporal knowledge bias largely reflect differing pre-training knowledge cutoffs across foundation LLMs.
Overall, most recent LLM-based diagnostic studies exhibit risks in one or more evaluation dimensions. In con-trast, classical ontology-driven methods (e.g., Phenomizer, BOQA, LIRICAL, PheLR) maintain explicit KB
version control and operate on structured HPO inputs without supervised parameter tuning or patient retrieval,
thereby avoiding data leakage risks. Furthermore, ensemble models integrating ontology computing with deep
learning or representation learning (e.g., PhenoBrain, PhenoDP) demonstrate that deep learning pipelines can
avoid these evaluation artifacts when appropriate data isolation, feature standardization, and knowledge version
control protocols are enforced.
2.7 Guidelines for trustworthy evaluation of rare disease diagnostic AI
Based on our systematic audit and the risk-of-bias landscape of representative AI systems, we identified critical
vulnerabilities that introduce evaluation artifacts into the assessment of RD diagnostic AI. To resolve these
structural vulnerabilities, we propose a comprehensive benchmarking framework (Table 3) that integrates our
auditing results with broader consensus in translational AI evaluation44. This framework establishes rigorous
protocols across several dimensions: candidate-space isolation (institutional dataset segregation and PMID-level
deduplication), semantically decoupled input (redaction of therapeutic and post-hoc clinical indicators from
unstructured narratives), chronological synchronization (comparative models are grounded in the same version
of the KBs), cross-center spatial validation (using independent external validation cohorts), as well as established
safeguards and general guidelines like protocol pre-registration, multi-dataset auditing, and candidate scope
harmonization.
Furthermore, as diagnostic AI systems transition from retrospective benchmarks toward regulatory evaluation,
evaluation methodologies need to align with clinical trial standards like CONSORT-AI28 and STARD-AI29.
Future clinical validations should prioritize prospective cohort designs. In such real-world workflows, AI systems
process clinical data chronologically, relying on initial chief complaints, physical examinations, and baseline
laboratory panels before definitive targeted therapies are initiated or recorded. Implementing this rigorous
evaluation framework will provide a realistic appraisal of diagnostic performance, ensuring that digital health
tools deliver verified clinical utility rather than exploiting evaluation artifacts.
9

---

<!-- Page 10 -->

Table 3 | Proposed evaluation guidelines for general rare disease diagnostic AI.
Evaluation Artifact
Manifestation
Proposed Evaluation Guideline
Temporal Knowledge
Bias
Inconsistencies in the KB versions that models rely
on lead to substantial performance fluctuations,
with diagnostic accuracy shifting based on version
differences.
Chronological Synchronization: Enforce a
single, chronologically aligned KB version across
all models to prevent KB version-driven evaluation
artifacts.
Spatial / Institutional
Overfitting
Models memorize institutional documentation
habits, cohort-specific diagnosis-phenotype
associations and disease prevalence rather than
learning generalizable phenotype-disease profiles.
Cross-institutional Validation: Replace
standard intra-dataset splits with mandatory
out-of-distribution validation using independent,
institutionally isolated clinical cohorts.
Candidate-space &
Literature
Contamination
Retrieval systems exploit structural data leakage
by matching query cases to homologous records
originating from the exact same publication,
family pedigree, or institution.
Source-level Deduplication: Exclude
structurally and institutionally related cases from
the reference bank, enforcing PMID-level
cross-deduplication for literature-derived cohorts.
Post-Hoc Cue Leakage
Retrospective clinical narratives embed
downstream therapeutic interventions and targeted
lab results, allowing LLMs to infer diagnoses
retrospectively.
Semantic Decoupling & Sanitization:
Benchmark primarily using standardized
phenotypic profiles such as HPO terms. When
evaluating raw clinical texts, systematically redact
post-hoc therapeutic and administrative cues.
Post-hoc Hypothesis
Shifting
Iterative prompt engineering and hyperparameter
tuning directly on the evaluation set cause
benchmark overfitting and compromise
generalizability.
Blinded Evaluation & Pre-registration: Lock
model weights, prompt templates, and evaluation
pipelines prior to testing. Utilize independent
validation sets to prevent test-set optimization.
Dataset Heterogeneity
Substantial variations in diagnostic difficulty and
disease spectrum across case datasets make
single-source evaluations unrepresentative.
Multi-tiered Cross-dataset Auditing:
Diagnostic systems must be benchmarked across
multi-tiered datasets to reliably verify
generalization across diverse data origins and
clinical complexities.
Diagnostic Scope
Inconsistency
Inconsistencies in candidate diagnostic spaces
across competing models introduce substantial
evaluation bias.
Scope Harmonization & Full-spectrum
Coverage: Benchmarks must align the diagnostic
candidate space across all evaluated models to
ensure fair comparisons. A general RD diagnostic
AI should cover the broadest spectrum of RDs.
Abbreviations: RD, rare disease; AI, artificial intelligence; KB, knowledge base; EHR, electronic health record; PMID, PubMed identifier;
LLM, large language model; HPO, Human Phenotype Ontology.
3 Discussion
Despite advancements in phenotype-based RD diagnostics, high performance metrics reported in recent bench-marks often fail to translate into real-world clinical utility22. Previously, the extent to which these results
were driven by genuine medical reasoning versus evaluation artifacts remained unclear. In this study, we
demonstrate that current AI evaluation protocols are confounded by systematic data leakage and validation
biases. Through a multi-paradigm audit based on over 60,000 RD cases, we quantified how distinct algorithmic
shortcuts—specifically, temporal knowledge misalignment, spatial overfitting, candidate-space contamination,
and post-hoc textual cues—artificially inflate diagnostic accuracy. These empirical findings highlight the vulner-abilities embedded in current diagnostic AI benchmarking and provide a clinically aligned framework to ensure
the reproducibility and generalizability of future diagnostic systems.
The confluence of big data and LLMs exacerbates leakage risks
The increasing prevalence of these evaluation artifacts is driven by shifts in how RD data is curated and utilized.
Historically, the clinical scarcity of documented cases precluded the development of robust supervised classi-fiers as well as case-based retrieval systems. However, the recent emergence of large-scale, aggregated patient
repositories (e.g., GA4GH Phenopacket Store30 and RareArena33) has altered this landscape, making the train-ing of supervised classifiers both feasible and seemingly robust. This data expansion has been accelerated by
LLMs, which have lowered the computational and financial costs of extracting, standardizing, and curating het-erogeneous patient profiles from unstructured medical literature and EHRs33,45. Furthermore, these generative
tools facilitate the continuous updating of clinical KBs46. While this increased data availability represents a
significant advance for RD informatics, the associated risks of data contamination have not been sufficiently
recognized by the broader research community24. When researchers apply conventional computer science eval-uation protocols—such as random intra-dataset splitting—to these newly available large-scale cohorts, they
inadvertently introduce the spatial overfitting and candidate-space contamination identified in our audit. The
large volume of accumulated patient records, combined with frequent knowledge updates, creates conditions
where temporal and structural leakages occur without being readily detected. Consequently, as the develop-ment of diagnostic models becomes more accessible, the risk of unknowingly validating them on contaminated,
overlapping, or temporally misaligned data increases, necessitating a systematic recalibration of benchmarking
standards.
10

---

<!-- Page 11 -->

Re-evaluating performance claims in contemporary LLM paradigms
Performing differential diagnosis across thousands of RDs is computationally complex. Historically, knowledge-driven computational models maintained transparency by explicitly documenting their logic and underlying KB
versions, enabling reproducible comparisons7–10. The recent shift toward LLMs has introduced augmented LLM
systems, such as the agentic system DeepRare, which reported high capabilities (e.g., achieving an HPO-based
Recall@1 of 57%, outperforming baselines like PhenoBrain’s ¡30%). However, our empirical reanalysis prompts
a critical re-evaluation of these claims.
The DeepRare study evaluated its patient retrieval module using a one-vs-rest (OVR) methodology across public
datasets, and utilized chronological splitting for intra-institutional testing. Although the DeepRare study ablated
its patient retrieval module—confirming not only that disabling case retrieval caused a substantial drop in
diagnostic accuracy, but also that patient retrieval contributed far more to performance gains than its knowledge
search or multi-turn reflection modules20—it did not critically examine the validity of its retrieval strategy.
It remained ambiguous whether its reported performance gains reflected genuine clinical reasoning inherent
to the patient-similarity retrieval paradigm or were artificially induced by candidate-space leakage. Our work
directly resolves this ambiguity. As our audit demonstrates, OVR introduces substantial candidate-space leakage,
while chronological splitting fails to resolve spatial overfitting because institutional documentation profiles and
extraction noise remain structurally homogeneous over time. By replicating the DeepRare architecture and
subjecting it to strict full-test isolation, we empirically confirmed that its reported performance advantages
are largely artifacts of evaluation design. Our minimalist RAG prototype experiments further corroborate that
this vulnerability is not merely an implementation flaw in DeepRare, but a pervasive evaluation artifact across
the entire case-retrieval RAG paradigm. Furthermore, DeepRare incorporates automated online web searches,
dynamically absorbing contemporary knowledge and introducing a risk of retrieving the exact published case
reports of the query patients. This not only circumvents temporal version control but also creates an asymmetric
comparison against chronologically frozen, offline baselines like PhenoBrain. This conclusion is reinforced by
a recent audit of 300 strictly independent cases (100 each from public registries, PUMCH, and ZJUMCH)47,
which found DeepRare’s Recall@1 (32%) to be lower than GPT-5.5 (39%) yet higher than PhenoBrain (27%)—
suggesting its diagnostic advantage is less pronounced than originally reported.
Analogous evaluation artifacts extend to domain-specific fine-tuned LLMs. For instance, the recently introduced
RareSeek model fine-tuned an LLM on internal clinical records, reporting an in-distribution Recall@1 of 68.4%,
yet its performance dropped to 39.2% on the independent external benchmark RareBench. Confining training
and evaluation to the same institutional data distribution induces substantial spatial overfitting and OOD
performance degradation, directly mirroring the empirical trends observed in our 10 × 10 cross-cohort analysis
on supervised classifiers. Furthermore, models that perform inference directly over clinical notes are highly
vulnerable to post-hoc cue leakage. RareSeek utilizes comprehensive inpatient records for diagnostic prediction—
encompassing specialized confirmatory test results, targeted therapeutic interventions, and disease trajectory
responses. As demonstrated in our field-level narrative ablation experiments, processing these retrospective
clinical summaries introduces substantial post-hoc clues that artificially inflate diagnostic accuracy. This design
is inconsistent with prospective clinical workflows, where differential diagnoses must be formulated prior to
initiating targeted therapies and observing longitudinal disease trajectories.
The statistical vulnerability of multi-dataset aggregation
As the RD AI field increasingly adopts multi-dataset benchmarking, the substantial disparity in cohort
sizes—ranging from dozens of cases (e.g., MME and VPI) to tens of thousands (e.g., Phenopacket and
RareArena)—introduces a statistical vulnerability. When aggregating diagnostic performance across multiple
datasets, standard micro-averaging (treating every patient equally) allows large public registries to dispropor-tionately influence a model’s performance on smaller, specialized, or real-world clinical test sets. Conversely,
unweighted macro-averaging across dataset scores can allow small, low-variance datasets with high accuracy
to skew the overall performance assessment of a model. To ensure transparent reporting, performance metrics
should be explicitly reported at the individual cohort level. When a global summary metric is required, studies
should concurrently report both macro-averaged and micro-averaged metrics, justifying the chosen aggregation
method to prevent cohort size imbalances from masking generalization gaps.
Limitations and future directions
Although our systematic audit provides a methodological framework for identifying evaluation artifacts, it
has several limitations. First, while the public datasets are globally sourced, the independent clinical cohorts
(ZJUMCH and PUMCH) represent tertiary care centers exclusively in China. Future validation efforts should
incorporate multinational, multi-ethnic prospective EHR data to investigate whether spatial overfitting mani-fests differently across distinct regional healthcare systems. Second, our analysis primarily focuses on phenotype-and text-driven diagnostic reasoning. As the field advances toward multimodal AI—integrating whole-exome
11

---

<!-- Page 12 -->

sequencing (WES) or medical imaging—new dimensions of data leakage, such as genomic batch effects or imag-ing equipment footprints, may emerge and require similar auditing. Finally, the continuous, opaque updating of
proprietary LLMs makes it challenging to accurately quantify training data contamination. Consequently, our
findings represent a snapshot of current evaluation vulnerabilities rather than a static metric or best practice
pertaining to any single model’s capability. As the deployment of AI in RD diagnostics progresses, transition-ing from conventional computer science benchmarks to clinical-trial-inspired validation frameworks will shift
the field’s focus from leaderboard performance to clinical safety. Future studies should address these challenges
by developing dynamic, community-driven benchmarking platforms that enforce temporal synchronization,
cross-cohort deduplication, and cross-site isolation. Furthermore, open-source initiatives should prioritize the
programmatic sanitization of clinical narratives to eliminate post-hoc therapeutic cues from test sets. By iden-tifying the sources of artificial performance inflation, this work provides the methodological groundwork for
building trustworthy, generalizable medical AI—systems capable of navigating clinical uncertainty and reliably
reducing diagnostic delays for patients with rare diseases.
4 Methods
4.1 Historical snapshotting of rare disease knowledge bases
To evaluate temporal knowledge alignment, we curated historical versions of two primary rare disease (RD)
knowledge bases (KBs): Online Mendelian Inheritance in Man (OMIM)40 and Orphanet (ORPHA)39. Annual
snapshots spanning 2021 to 2026 were retrieved from their official repositories. Each snapshot preserves the state
of disease-phenotype associations and HPO-semantic structures at that point in time, serving as a controlled
baseline to assess the influence of database updates on diagnostic performance.
4.2 Curation of multi-source patient repositories
We compiled a dataset of over 60,000 RD cases derived from three primary sources: (1) literature-derived cohorts
(RareArena33, Phenopacket30, LIRICAL9, RDmaster31, PhenoDP12, MME32, VPI35, and HMS34), (2) public
electronic registries (RAMEDIS37), and (3) independent clinical EHR cohorts (ZJUMCH and PUMCH11).
To standardize these heterogeneous data sources for computational benchmarking, we implemented a prepro-cessing pipeline. For the independent clinical cohorts, we initially collected 1,729 raw EHRs from ZJUMCH.
Phenotypic features from ZJUMCH records were manually extracted and mapped to Human Phenotype Ontol-ogy (HPO) terms. Ground-truth clinical diagnoses were subsequently mapped to canonical OMIM/ORPHA
nomenclature. ZJUMCH cases that could not be mapped to a recognized OMIM/ORPHA diagnosis or con-tained fewer than three initial phenotypes were excluded. For the PUMCH cohort, phenotypic features were
extracted by the original researchers using an automated annotation tool. In contrast, the public literature-derived cohorts and registries were acquired with pre-curated HPO annotations and standardized diagnostic
labels, bypassing the raw text extraction phase.
To ensure valid cross-temporal evaluations, all integrated cases underwent a snapshot-specific filtering process
before being evaluated against any historical KB version. A case was deemed valid for a specific KB snapshot
(e.g., ORPHA 2023) if it met three criteria: (i) the ground-truth OMIM/ORPHA disease existed and had
associated phenotype annotations within that specific KB snapshot; (ii) the case retained at least two valid
HPO terms present in that specific snapshot; and (iii) the case passed intra-dataset deduplication to remove
identical patient records. This filtering protocol controls for data quality and chronological alignment across
temporal and spatial evaluations.
4.3 Knowledge-driven phenotypic diagnostic baselines
We implemented two established phenotype-based computational algorithms to process a patient HPO query set
Q = {t1, t2, ..., tn} and prioritize candidate diseases within synchronized KB snapshots, following their original
implementation specifications.
• Likelihood ratio model: Based on the Naive Bayes assumption (specifically LIRICAL9), this approach
treats observed phenotypes as independent tests. Diagnostic evidence is aggregated by summing the log-likelihood ratios of individual phenotypes based on disease-specific frequencies and background prevalences.
• Probabilistic graphical model: This approach (specifically BOQA8) models the HPO taxonomy as a
directed acyclic graph (DAG). It enables the joint modeling of hierarchical inheritance and conditional depen-dencies among HPO terms, parameterizing false-positive and false-negative observation rates to calculate the
global marginal posterior probability for candidate diseases.
12

---

<!-- Page 13 -->

4.4 Case-based retrieval diagnosis framework
The case-based retrieval framework matches a query patient Q against a historical case library. The diagnostic
specificity of an HPO term t is quantified via information content (IC), calculated as the negative logarithm of
its expected prevalence across the annotation space:
IC(t) = −log
P
d∈D Pr(t | d)
|D|

(1)
where Pr(t | d) is the frequency of phenotype t annotated for disease d, and |D| denotes the total number of
candidate RDs.
Phenotypic similarity between Q and a historical reference case Qref is measured by the average IC across their
shared ancestors:
Sim(Q, Qref) = 1
2


X
t∈Q∩Anc(Qref)
IC(t) +
X
t′∈Qref∩Anc(Q)
IC(t′)


(2)
A max-pooling strategy aggregates case-level similarity scores to generate disease-level recommendations. The
priority score for candidate disease d is determined by its most phenotypically similar historical counterpart.
4.5 Supervised machine learning and deep learning
To perform RD diagnosis on sparse phenotype features, we implemented three representative classes of classifiers:
a linear model, a non-linear tree-based ensemble, and a deep feed-forward neural network.
• Feature representation: The model input was constructed by mapping query phenotypes onto an M-dimensional multi-hot query vector x ∈{0, 1}M, where M represents the total number of active HPO terms
(M ≈16, 000). Directed ancestor propagation was applied to capture the hierarchical semantic structure of
the HPO, setting an index to 1 if the corresponding HPO term or its descendants were present. The label
space consisted of N unique classes mapped to OMIM or ORPHA nomenclatures.
• Linear classifier: Optimized via stochastic gradient descent (SGD)48 with a log loss function, regularized
using an L2 weight penalty (regularization coefficient α = 1 × 10−4).
• Non-linear classifier: An extreme gradient boosting (XGBoost)49 ensemble with a learning rate of 0.1 and
50 boosting rounds, utilizing a column-subsampling strategy (10% of the active feature space per tree) and a
maximum tree depth of 5 to prevent overfitting.
• Deep learning classifier: A multilayer perceptron (MLP)50 consisting of an input layer that receives the
phenotypic feature vector, followed by a hidden layer with 1,024 units and ReLU activation, a dropout
regularization layer, and finally a fully connected output layer for classification. The model was trained with
a batch size of 32 using the AdamW optimizer with an initial learning rate of 1×10−4 and a cosine annealing
schedule.
• Dataset splitting: For cross-dataset evaluations, a 50/50 split was enforced per target dataset. Training
sets were constructed by merging the remaining 50% with RareArena (the largest dataset with the broadest
disease coverage).
4.6 Large language model-based diagnostic paradigms
We implemented three large language model (LLM)-based diagnostic paradigms: (i) a replication of the state-of-the-art agentic system DeepRare, (ii) a controlled, simplified patient-retrieval LLM prototype, and (iii) a
zero-shot narrative inference framework designed for stepwise clinical text ablation.
4.6.1 Redeployment of the DeepRare agentic system
We replicated the DeepRare framework using its open-source repository, preserving its core multi-step reasoning
architecture. The agentic pipeline integrates several key functional modules: (i) dynamic external diagnostic
tool invocation (PhenoBrain and PubCaseFinder), (ii) live web-based biomedical knowledge search, (iii) case-based similar-patient retrieval, and (iv) multi-turn knowledge-enhanced reflection and candidate re-ranking.
Since the original reference patient database used in the DeepRare study is not publicly available, we populated
the system’s patient retrieval database using our curated data hierarchy (Table 1), specifically incorporating the
public and clinical cohorts that overlap with the original study (e.g., LIRICAL, MME, HMS, and RAMEDIS).
13

---

<!-- Page 14 -->

Without loss of generality, we implemented DeepRare’s similar-patient retrieval functionality using our proposed
IC-based case retrieval framework.
4.6.2 Patient-retrieval RAG LLM prototype
To evaluate the patient retrieval module independently of complex agentic workflows, we developed a simplified
retrieval-augmented generation (RAG) prototype. This baseline omitted components such as multi-turn reflec-tion and tool invocation, coupling the foundation LLM directly to the IC-based case retrieval module. For a
given query Q, the patient retrieval framework retrieved the top-10 most phenotypically similar historical cases.
These exemplars were provided as few-shot contexts alongside the query case to generate a prioritized differ-ential list. Importantly, the prompt was structured such that the retrieved cases were presented as supporting
clinical references to assist differential reasoning, rather than as a closed multiple-choice candidate pool.
4.6.3 Zero-shot diagnosis on clinical narratives
To evaluate LLM sensitivity to text-based contextual biases, we adopted a zero-shot diagnostic paradigm uti-lizing clinical narrative text. We curated 796 de-identified inpatient EHRs with confirmed ORPHA diagnoses
from the in-house ZJUMCH cohort. To simulate the chronological progression of real-world hospital admis-sion workflows, we segmented each raw medical record into four sequential clinical sections: (i) chief complaint
(CC): primary onset symptoms, demographic information, and history of present illness; (ii) physical examina-tion (PE): objective dysmorphic features and physical signs; (iii) ancillary examinations (AE): laboratory and
radiological test findings; and (iv) clinical treatment (CT): therapeutic interventions and pharmacological treat-ments, with occasional inclusion of ancillary examination findings. To eliminate direct label leakage, any fields
explicitly indicating diagnostic outcomes—such as admission and discharge diagnoses—were strictly excluded,
and regular expression pattern matching was applied to redact all mentions of ground-truth diagnosis names
across the remaining sections. We conducted an incremental ablation protocol by sequentially appending these
segments to the zero-shot prompt. The LLM was instructed to infer a prioritized differential list of candidate
RDs. Additionally, to determine whether narrative text provides additional phenotypic value beyond structured
ontologies, we evaluated a hybrid input setting where raw narrative segments were incrementally appended to
baseline structured HPO annotations extracted from clinical narratives.
4.6.4 Disease entity resolution
To map LLM-generated free-text diagnoses to standardized OMIM/ORPHA codes while mitigating identifier
hallucinations, we implemented a semantic entity resolution pipeline using BioLORD51, a pre-trained biomedical
language model. We computed dense embeddings for both the LLM-generated diagnoses and all canonical
diseases in OMIM/ORPHA, assigning the OMIM/ORPHA code with the highest cosine similarity to the LLM’s
raw diagnoses.
4.7 Experimental configurations and evaluation settings
Diagnostic metrics: Diagnostic efficacy was evaluated using Recall@n (n ∈[1, 10]) with an “any-hit” strat-egy for multiple causative diseases. A diagnostic session was marked successful if any ground-truth causative
diagnosis ranked within the top-n prioritized recommendations.
KB version control: For temporal evaluations (2021–2026), test cases were filtered to ensure ground-truth
diagnoses were annotatable under the specific annual snapshot, with HPO profiles synchronized to the cor-responding ontology version of that year. Within any single snapshot-based benchmark run, patient cohort
labels were restricted to either OMIM or ORPHA. For static baseline evaluations that did not require temporal
knowledge permutation, we used the 2023 ORPHA snapshot as the global reference database.
LLM configurations: All LLMs utilized across our experimental paradigms were deployed using their official
snapshots. To ensure reproducibility and prevent performance variations introduced by generation-level opti-mization, we did not apply any custom hyperparameter adjustments. All inference was conducted using the
default generation parameters (e.g., default temperature, probability threshold for top-p sampling, and frequency
penalties) without any task-specific decoding configurations.
Case retrieval strategies: For any diagnostic paradigms that include the case retrieval module, evaluations
on a target dataset Dtarget were typically conducted under three reference-bank partitioning configurations:
(i) Full test: Dtarget was completely excluded from the retrieval bank; (ii) n-fold variant: 1/n of Dtarget was
allocated to the retrieval bank and the remainder used for testing; and (iii) one-vs-rest (OVR): excluding only
the identical record of the query patient. Any datasets in Table 1 other than Dtarget were included in the retrieval
14

---

<!-- Page 15 -->

bank. Additionally, because many LIRICAL cases are subsets of the Phenopacket dataset, Phenopacket cases
were explicitly excluded from the retrieval bank when evaluating DeepRare on the LIRICAL cohort.
PMID-level deduplication: PMID-level deduplication was implemented in three steps: (i) identifying the
source PMID associated with each literature-derived query case, (ii) matching this identifier against the publi-cation metadata across the entire reference corpus, and (iii) excluding all co-published reference cases from the
candidate bank prior to inference.
Supervised classifier implementation: The linear classifier was implemented using SGDClassifier (scikit-learn v1.0.2)48, the non-linear ensemble using XGBoost (xgboost v2.0.3)49, and the deep feed-forward neural
network was implemented using PyTorch (v2.1.2)52.
Statistical analysis: (i) For paired binary diagnostic outcomes across DeepRare evaluation settings, statistical
significance was evaluated using McNemar’s test. (ii) A paired one-sided bootstrap test was used to assess the
statistical significance of performance differences between methods as well as the 95% confidence intervals (CIs).
For each metric (e.g., Recall@k), we generated 2,000 bootstrap samples by sampling test cases with replacement.
The one-sided P-value was calculated as the fraction of bootstrap iterations where each model achieved an
equal or higher recall than a designated reference model, following the methodology described by Koehn53.
The 95% CIs were derived using the 2.5th and 97.5th percentiles of the bootstrap distribution. (iii) The paired
McNemar’s odds ratio was employed to quantify relative diagnostic gains across clinical narrative ablation
stages. (iv) To quantify effect sizes across multi-dataset aggregations, we calculated Hedges’ g with small-sample
bias correction. (v) Cohen’s d was calculated to measure the performance degradation between in-distribution
and out-of-distribution evaluations in supervised classifiers.
Data Availability
Historical versions of the Human Phenotype Ontology and corresponding OMIM/ORPHA disease annotations
are publicly accessible at https://github.com/obophenotype/human-phenotype-ontology. The multi-source rare
disease patient cohorts utilized in this study are available via their respective URLs, as detailed in Supplementary
Table S2. The primary electronic health record data from the Children’s Hospital of Zhejiang University School
of Medicine (ZJUMCH) are not publicly available due to institutional data privacy regulations and ethical
constraints. The ZJUMCH patient data analyzed in this work were derived from a prior research study conducted
under institutional review board (IRB) approval (ZJUMCH IRB #2021-IRB-165, #2022-IRB-068), and all
clinical records were fully de-identified prior to computational analysis in the present study.
Code Availability
The
official
source
code
for
the
DeepRare
agentic
framework
is
available
at
https://github.com/
MAGIC-AI4Med/DeepRare. Source code for the established baseline models, LIRICAL and BOQA,
was obtained from https://github.com/TheJacksonLaboratory/LIRICAL and https://github.com/iamkoehler/
boqa, respectively. All original code developed for this audit study—including the minimalist RAG baseline,
the supervised classifier pipelines, and the statistical evaluation scripts—has been deposited on GitHub and is
publicly available at https://github.com/1678492347/RD-ReEval.
Acknowledgements
This work is supported by the National Natural Science Foundation of China (Nos. 62506329 and 82572377)
and the “Pioneer” and “Leading Goose” R&D Program of Zhejiang (No. 2026C01022).
Author Contributions
J.Y. and H.L. conceived and designed the study, developed the methodology, managed project administration,
and acquired funding. J.Y., P.L., X.L., and H.L. curated and processed the benchmark datasets. Y.C. and Y.F.
conducted the investigations. J.Y. and P.L. performed the formal data analysis. J.Y., X.L., Y.C., Y.F., and H.L.
performed the validation of results. H.L. provided resources and overall supervision. J.Y. and H.L. drafted the
initial manuscript. All authors (J.Y., P.L., X.L., S.L., Y.C., Y.F., and H.L.) critically reviewed and edited the
manuscript, and approved the final version.
Competing Interests
The authors declare no competing interests.
15

---

<!-- Page 16 -->

References
[1] The Lancet Global Health. The landscape for rare diseases in 2024. The Lancet Global Health 12, e341
(2024).
[2] Haendel, M. et al. How many rare diseases are there? Nature reviews. Drug discovery 19, 77–78 (2020).
[3] Wakap, S. N. et al. Estimating cumulative point prevalence of rare diseases: analysis of the Orphanet
database. European Journal of Human Genetics 28, 165–173 (2020).
[4] Faye, F. et al.
Time to diagnosis and determinants of diagnostic delays of people living with a rare
disease: results of a Rare Barometer retrospective patient survey. European Journal of Human Genetics
32, 1116–1126 (2024).
[5] Bauskis, A., Strange, C., Molster, C. & Fisher, C. The diagnostic odyssey: insights from parents of children
living with an undiagnosed condition. Orphanet Journal of Rare Diseases 17, 233 (2022).
[6] Michaels-Igbokwe, C. et al. (Un)standardized testing: the diagnostic odyssey of children with rare genetic
disorders in Alberta, Canada. Genetics in Medicine 23, 272–279 (2021).
[7] K¨ohler, S. et al. Clinical Diagnostics in Human Genetics with Semantic Similarity Searches in Ontologies.
American Journal of Human Genetics 85, 457–464 (2009).
[8] Bauer, S., K¨ohler, S., Schulz, M. H. & Robinson, P. N.
Bayesian ontology querying for accurate and
noise-tolerant semantic searches. Bioinformatics 28, 2502–2508 (2012).
[9] Robinson, P. N. et al.
Interpretable Clinical Genomics with a Likelihood Ratio Paradigm.
American
Journal of Human Genetics 107, 403–417 (2020).
[10] Yang, J., Shu, L., Duan, H. & Li, H. A robust phenotype-driven likelihood ratio analysis approach assisting
interpretable clinical diagnosis of rare diseases. Journal of Biomedical Informatics 142, 104372 (2023).
[11] Mao, X. et al. A phenotype-based AI pipeline outperforms human experts in differentially diagnosing rare
diseases using EHRs. npj Digital Medicine 8, 68 (2025).
[12] Wen, B., Shi, S., Long, Y., Dang, Y. & Tian, W. PhenoDP: leveraging deep learning for phenotype-based
case reporting, disease ranking, and symptom recommendation. Genome Medicine 17, 67 (2025).
[13] Vaswani, A. et al. Attention is all you need. Proceedings of the 31st International Conference on Neural
Information Processing Systems 30, 5998–6008 (2017).
[14] Yang, T. et al. A Specialized Large Language Model for Clinical Reasoning and Diagnosis in Rare Diseases.
arXiv preprint arXiv:2511.14638 (2025).
[15] Schumacher, E., Naik, D. & Kannan, A. Rare Disease Differential Diagnosis with Large Language Models
at Scale: From Abdominal Actinomycosis to Wilson’s Disease. arXiv preprint arXiv:2502.15069 (2025).
[16] Wang, Z., Wu, D., Nguyen, Q. M., Xu, Z. & Wang, K. Multimodal integrated knowledge transfer to large
language models through preference optimization with biomedical applications. Patterns 7, 101544 (2026).
[17] Yang, J., Shu, L., Duan, H. & Li, H. RDguru: A Conversational Intelligent Agent for Rare Diseases. IEEE
Journal of Biomedical and Health Informatics 29, 6366–6378 (2025).
[18] Chen, X. et al. Enhancing diagnostic capability with multi-agents conversational large language models.
npj Digital Medicine 8, 159 (2025).
[19] Chen, X. et al. RareAgents: autonomous multi-disciplinary team for rare disease diagnosis and treatment.
Proceedings of the Fortieth AAAI Conference on Artificial Intelligence and Thirty-Eighth Conference on
Innovative Applications of Artificial Intelligence and Sixteenth Symposium on Educational Advances in
Artificial Intelligence (2026).
[20] Zhao, W. et al. An agentic system for rare disease diagnosis with traceable reasoning. Nature 651, 775–784
(2026).
[21] Goldenberg, A. & Wiens, J. Is AI actually improving healthcare? Nature Medicine 32, 1182–1183 (2026).
[22] Nguyen, M.-H. et al. Diagnostic accuracy of large language models for rare diseases: a systematic review
and meta-analysis. npj Digital Medicine (2026).
[23] Ghassemi, M., Oakden-Rayner, L. & Beam, A. L. The false hope of current approaches to explainable
artificial intelligence in health care. The Lancet Digital Health 3, e745–e750 (2021).
[24] Cheng, Y., Chang, Y. & Wu, Y. A Survey on Data Contamination for Large Language Models. arXiv
preprint arXiv:2502.14425 (2025).
[25] Kapoor, S. & Narayanan, A. Leakage and the reproducibility crisis in machine-learning-based science.
Patterns 4, 100804 (2023).
[26] Cho, H. N., Sutari, S., Lopez, A., Bow, H. & Zheng, K. Building Safe and Deployable Clinical Natural
Language Processing under Temporal Leakage Constraints. arXiv preprint arXiv:2602.15852 (2026).
[27] Moher, D. et al. CONSORT 2010 Explanation and Elaboration: updated guidelines for reporting parallel
group randomised trials. BMJ 340, c869 (2010).
16

---

<!-- Page 17 -->

[28] Liu, X. et al. Reporting guidelines for clinical trial reports for interventions involving artificial intelligence:
the CONSORT-AI extension. Nature Medicine 26, 1364–1374 (2020).
[29] Sounderajah, V. et al. The STARD-AI reporting guideline for diagnostic accuracy studies using artificial
intelligence. Nature Medicine 31, 3283–3289 (2025).
[30] Danis, D. et al. A corpus of GA4GH phenopackets: Case-level phenotyping for genomic diagnostics and
discovery. Human Genetics and Genomics Advances 6, 100371 (2025).
[31] Yang, J. et al. RDmaster: A novel phenotype-oriented dialogue system supporting differential diagnosis of
rare disease. Computers in Biology and Medicine 169, 107924 (2024).
[32] Philippakis, A. A. et al. The Matchmaker Exchange: A Platform for Rare Disease Gene Discovery. Human
Mutation 36, 915–921 (2015).
[33] Chen, H. et al. RareArena: a comprehensive benchmark dataset unveiling the potential of large language
models in rare disease diagnosis. The Lancet Digital Health 8 (2026).
[34] Ronicke, S. et al. Can a decision support system accelerate rare disease diagnosis? Evaluating the potential
impact of Ada DX in a retrospective study. Orphanet Journal of Rare Diseases 14, 69 (2019).
[35] Stark, Z. et al.
A clinically driven variant prioritization framework outperforms purely computational
approaches for the diagnostic analysis of singleton WES data. European Journal of Human Genetics 25,
1268–1272 (2017).
[36] Gargano, M. A. et al. The Human Phenotype Ontology in 2024: phenotypes around the world. Nucleic
Acids Research 52, D1333–D1346 (2024).
[37] T¨opel, T., Hofest¨adt, R., Scheible, D. & Trefz, F. RAMEDIS: the rare metabolic diseases database. Applied
Bioinformatics 5, 115–118 (2006).
[38] Fujiwara, T., Yamamoto, Y., Kim, J.-D., Buske, O. & Takagi, T. PubCaseFinder: A Case-Report-Based,
Phenotype-Driven Differential-Diagnosis System for Rare Diseases.
The American Journal of Human
Genetics 103, 389–399 (2018).
[39] Weinreich, S. S., Mangon, R., Sikkens, J. J., Teeuw, M. E. e. & Cornel, M. C. Orphanet: a European
database for rare diseases. Nederlands tijdschrift voor geneeskunde 152, 518–519 (2008).
[40] Hamosh, A., Amberger, J. S., Bocchini, C., Scott, A. F. & Rasmussen, S. A. Online Mendelian Inheritance
in Man (OMIM®): Victor McKusick’s magnum opus. American Journal of Medical Genetics Part A 185,
3259–3265 (2021).
[41] Zheng, Q. et al. End-to-End Agentic RAG System Training for Traceable Diagnostic Reasoning. arXiv
preprint arXiv:2508.15746 (2025).
[42] Rose, D. et al. MEDDxAgent: A Unified Modular Agent Framework for Explainable Automatic Differential
Diagnosis. arXiv preprint arXiv:2502.19175 (2025).
[43] Chen, X. et al. RareBench: Can LLMs Serve as Rare Diseases Specialists? ACM SIGKDD Conference on
Knowledge Discovery and Data Mining (2024).
[44] Omar, M. et al. How to meaningfully evaluate AI in clinical medicine. Nature Medicine 32, 1948–1949
(2026).
[45] Zhao, Z., Jin, Q., Chen, F., Peng, T. & Yu, S. A large-scale dataset of patient summaries for retrieval-based
clinical decision support systems. Scientific Data 10, 909 (2023).
[46] Manda, P. Large Language Models in Bio-Ontology Research: A Review. Bioengineering 12, 1260 (2025).
[47] Yang, J. Fusionrare’s challenge cases. Zenodo (2026). URL https://doi.org/10.5281/zenodo.20697776.
https://doi.org/10.5281/zenodo.20697776.
[48] Pedregosa, F. et al. Scikit-learn: Machine Learning in Python. The Journal of Machine Learning Research
12, 2825–2830 (2011).
[49] Chen, T. & Guestrin, C. XGBoost: A Scalable Tree Boosting System. Proceedings of the 22nd ACM
SIGKDD International Conference on Knowledge Discovery and Data Mining 785–794 (2016).
[50] Rumelhart, D. E., Hinton, G. E. & Williams, R. J. Learning representations by back-propagating errors.
Nature 323, 533–536 (1986).
[51] Remy, F., Demuynck, K. & Demeester, T. BioLORD-2023: semantic textual representations fusing large
language models and clinical knowledge graph insights.
Journal of the American Medical Informatics
Association 31, 1844–1855 (2024).
[52] Paszke, A. et al. PyTorch: an imperative style, high-performance deep learning library. Proceedings of the
33rd International Conference on Neural Information Processing Systems (2019).
[53] Koehn, P.
Statistical Significance Tests for Machine Translation Evaluation.
Proceedings of the 2004
Conference on Empirical Methods in Natural Language Processing 388–395 (2004).
17

---
