---
title: "An autonomous multimodal AI agent for evidence-grounded ophthalmic diagnosis."
first_author: "Zhao"
year: 2026
doi: "10.1016/j.xcrm.2026.102969"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0036_Zhao_2026_an_autonomous_multimodal_ai_agent_for_evidence_grounded_ophthalmic_diagnosis.pdf"
total_pages: 18
---

# An autonomous multimodal AI agent for evidence-grounded ophthalmic diagnosis.

**Authors/First Author:** Zhao  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1016/j.xcrm.2026.102969  
**Source PDF:** [R0036_Zhao_2026_an_autonomous_multimodal_ai_agent_for_evidence_grounded_ophthalmic_diagnosis.pdf](../pdf/R0036_Zhao_2026_an_autonomous_multimodal_ai_agent_for_evidence_grounded_ophthalmic_diagnosis.pdf)

---

<!-- Page 1 -->

Article
An autonomous multimodal AI agent for evidence-grounded ophthalmic diagnosis
Graphical abstract
Highlights
• AgentEYE integrates ophthalmic images, specialized tools,
and evidence retrieval
• AgentEYE improves retrospective diagnostic report
correctness and completeness
• Blinded ophthalmologists confirm better safety and citation
grounding
• Prospective validation is planned before clinical workflow
deployment
Authors
Kaikai Zhao, Qixuan Sun,
Daohuan Kang, ..., Gui-shuang Ying,
Andrzej Grzybowski, Kai Jin
Correspondence
jinkai@zju.edu.cn
In brief
Zhao et al. present AgentEYE, a
multimodal ophthalmic AI agent that
routes fundus photographs and eye
ultrasound images to specialized tools,
retrieves clinical evidence, and generates
traceable diagnostic reports.
Retrospective benchmarks and blinded
ophthalmologist review show improved
report quality, safety, and citation
grounding, supporting prospective
validation.
Zhao et al., 2026, Cell Reports Medicine 7, 102969
August 18, 2026 © 2026 The Author(s). Published by Elsevier Inc.
https://doi.org/10.1016/j.xcrm.2026.102969
ll

---

<!-- Page 2 -->

Article
An autonomous multimodal AI agent 
for evidence-grounded ophthalmic diagnosis
Kaikai Zhao,1,2,3 Qixuan Sun,4 Daohuan Kang,5 Tao Yu,1,2 Wenzheng Han,6 Rui Yao,3 Rupesh Agrawal,7,8,9,10,11
Gui-shuang Ying,12 Andrzej Grzybowski,13,14 and Kai Jin1,2,15,*
1Eye Center of Second Affiliated Hospital, School of Medicine, Zhejiang University, Hangzhou, China
2Zhejiang Provincial Key Laboratory of Ophthalmology, Zhejiang Provincial Clinical Research Center for Eye Diseases, Zhejiang Provincial 
Engineering Institute on Eye Diseases, Hangzhou, China
3School of Computer Science and Technology / School of Artificial Intelligence, China University of Mining and Technology, Xuzhou, China
4Department of Biomedical Engineering, Zhejiang University, Hangzhou, China
5Department of Ophthalmology, Children’s Hospital, Zhejiang University School of Medicine, National Clinical Research Center for Children 
and Adolescents’ Health and Diseases, Hangzhou, Zhejiang, China
6The First Affiliated Hospital, Wannan Medical College, Wuhu, Anhui, China
7National Healthcare Group Eye Institute, Tan Tock Seng Hospital, Tan Tock Seng, Singapore, Singapore
8Lee Kong Chian School of Medicine, Nanyang Technological University, Singapore, Singapore
9Singapore Eye Research Institute, Singapore, Singapore
10Duke-NUS Medical School, Singapore, Singapore
11Yong Loo Lin School of Medicine, National University of Singapore, Singapore, Singapore
12Center for Preventive Ophthalmology and Biostatistics, Department of Ophthalmology, Perelman School of Medicine, University of 
Pennsylvania, Philadelphia, PA, USA
13Institute for Research in Ophthalmology, Foundation for Ophthalmology Development, Poznan, Poland
14Department of Ophthalmology, University of Warmia and Mazury, Olsztyn, Poland
15Lead contact
*Correspondence: jinkai@zju.edu.cn
https://doi.org/10.1016/j.xcrm.2026.102969
SUMMARY
Multimodal ophthalmic diagnosis requires integrating fundus photography, B-scan ultrasonography, and 
medical evidence, yet most artificial intelligence (AI) systems remain single-task or weakly grounded. 
AgentEYE is an auditable multimodal agent that routes ocular images to specialized fundus and B-scan tools, 
retrieves guideline/web evidence, and synthesizes evidence-grounded reports. In a 302-case internal bench­
mark, AgentEYE shows higher diagnostic correctness and completeness than large language model (LLM)- 
only baselines and an ablation without specialized imaging tools; performance remains similar to the no-retrieval ablation, indicating that retrieval mainly supports evidence grounding and citation auditability. 
Blinded evaluation of 200 cases by three ophthalmologists confirms improved diagnostic correctness, 
completeness, safety, and citation grounding versus an LLM-only self-citation baseline. External analyses 
show distribution-dependent performance. These findings support AgentEYE as a traceable decision-sup­
port prototype requiring prospective multicenter validation.
INTRODUCTION
Artificial intelligence (AI) has made transformative progress in 
ophthalmology, with deep learning models achieving expert-level or superior performance in tasks such as diabetic retinop­
athy screening from fundus photographs,1,2 optical coherence 
tomography (OCT)-based retinal layer segmentation,3,4 and 
automated detection of glaucomatous optic neuropathy.5,6
However, these systems remain largely confined to unimodal, 
task-specific applications—isolated classifiers operating on a 
single image type or predefined lesion detection. They often 
fail to reflect the integrative reasoning of ophthalmologists, 
who routinely synthesize multimodal imaging (fundus photog­
raphy, B-scan ultrasonography, and OCT), clinical history, and 
guideline-driven differentials to manage diagnostic uncertainty 
and formulate evidence-based management plans.7,8
The emergence of large language models (LLMs) has cata­
lyzed a paradigm shift toward generalist AI capable of multi­
modal reasoning and medical knowledge synthesis.9–12 Models 
such as GPT-413 have demonstrated near-human proficiency in 
interpreting complex clinical vignettes14 and achieving passing 
scores on standardized examinations such as the United States 
Medical Licensing Examination.15 LLMs augmented with vision-language capabilities have begun to bridge text and imaging, 
enabling preliminary report generation from fundus images or 
preliminary triaging of urgent referrals based on textual his­
tories.16,17 Despite these strides, general-purpose multimodal 
LLMs remain limited in clinical ophthalmology,18,19 where subtle 
Cell Reports Medicine 7, 102969, August 18, 2026 © 2026 The Author(s). Published by Elsevier Inc. 
1 
This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/licenses/by-nc-nd/4.0/).
ll
OPEN ACCESS

---

<!-- Page 3 -->

morphologic features (e.g., early epiretinal membranes or 
shallow detachments) and cross-modality correlations critically 
influence diagnosis and management. LLMs in those works 
remain passive predictors rather than active diagnostic assis­
tants: they cannot coordinate heterogeneous imaging modal­
ities, perform iterative verification, or synthesize structured 
ophthalmic knowledge needed for safe clinical decision-making.20
Recent efforts to address these challenges have incorporated 
ophthalmology-specific fine-tuning or retrieval-augmented gen­
eration (RAG21) from textbooks and clinical guidelines, thus 
improving factual recall and domain alignment.22–24 However, 
these approaches largely remain static, lacking autonomous or 
adaptive reasoning.
Building upon such foundations, emerging agentic AI sys­
tems,25,26 which are capable of planning, tool orchestration, 
and evidence retrieval, have shown promise in biomedical do­
mains including oncology27 and initial applications in ophthal­
mology. For instance, ChatMyopia,28 an LLM-based AI agent 
for myopia-related consultation in primary eye care settings, in­
tegrates text- and image-based inquiries and has been clinically 
evaluated in a randomized controlled trial, demonstrating 
improved patient satisfaction. More recently, Ma et al.29 devel­
oped a multimodal AI chatbot that combines textual histories 
with anterior segment images to diagnose ophthalmic diseases 
and generate high-quality medical responses. Zhuang et al.30
introduced a multimodal reasoning agent incorporating the vi­
sual analysis, knowledge retrieval, and diagnostic reasoning 
modules, supported by preliminary real-world clinical validation. 
Chen et al.31 presented EyeAgent, an LLM-based AI agent that 
orchestrates multiple specialized tools for multimodal multitask 
ophthalmic analyses, achieving strong performance in expert-rated accuracy, completeness, safety, and interpretability. 
These studies illustrate the rapid progress toward more dy­
namic, agentic approaches in ophthalmology.
Nevertheless, even these agentic systems have typically 
focused on specific conditions (e.g., myopia), anterior-segment 
imaging, or selected multitask analyses. Comprehensive end-to-end autonomous orchestration of multimodal perception 
involving heterogeneous imaging modalities such as fundus 
photography and B-scan ultrasonography, together with dy­
namic evidence retrieval from guidelines and web sources and 
uncertainty-aware reasoning under realistic diagnostic condi­
tions with external validation and independent ophthalmologist 
assessment, remain limited.
These limitations are reinforced by current evaluation para­
digms, which emphasize isolated prediction tasks, such as med­
ical visual question answering on pathology images,32 rather than 
the chained reasoning required in real-world workflows, including 
hypothesis generation from ambiguous imaging, adaptive tool se­
lection under incomplete data, and literature-grounded differential 
refinement. At the same time, regulatory frameworks, including 
the European Union’s AI Act33 and FDA guidelines for software 
as a medical device, increasingly emphasize transparency, trace­
ability, and auditable reasoning, further exposing the shortcom­
ings of opaque, end-to-end AI models in clinical settings.34 These 
requirements increasingly favor modular, agentic systems whose 
reasoning steps, tool invocations, and evidence sources can be 
inspected and audited, capabilities that conventional end-to-end deep learning models lack.
To address this gap, we developed and evaluated AgentEYE, 
an autonomous multimodal clinical AI agent tailored for evi­
dence-grounded ophthalmic diagnosis and decision support. 
AgentEYE integrates an LLM-based reasoning core with 
domain-specific imaging tools, guideline-based retrieval, and 
web-based evidence search to process fundus photographs 
and B-scan ultrasonography. By dynamically sequencing tools 
and explicitly reasoning under uncertainty, rather than operating 
as a single predictive model, AgentEYE aims to support audit­
able, clinician-supervised diagnostic decision support. We vali­
dated AgentEYE on internal and external multimodal ophthalmic 
cases, using an LLM-as-a-judge35,36 framework with patient-level reference diagnoses and structured B-scan finding/impres­
sion references, complemented by independent ophthalmolo­
gist evaluation, to assess diagnostic correctness, completeness, 
and safety.
RESULTS
AgentEYE integrates multimodal imaging tools with 
evidence-grounded synthesis
Figure 1 summarizes AgentEYE as a modular, imaging-centered 
agent for evidence-grounded ophthalmic report generation. The 
study design links SAHZU-Internal data curation, modality classi­
fication, specialized fundus and B-scan tools, guideline/web 
retrieval, final synthesis, and automated plus blinded human eval­
uation. During report generation, evaluated systems received 
ophthalmic images rather than free-text patient queries or struc­
tured electronic health record (EHR) variables. AgentEYE routed 
images by modality, converted fundus and B-scan inputs into mo­
dality-specific observations, retrieved supporting evidence when 
needed, and used the reasoning core to generate an evidence-grounded final report.
The specialized imaging tools, retrieval corpus, and web-search filtering used in this workflow are described in the 
STAR Methods, with standalone tool performance detailed in 
Table S1. Characteristics of the development and evaluation co­
horts are summarized in Table 1. The modular design separates 
image interpretation, evidence acquisition, and final synthesis, 
allowing image-type routing, imaging tool outputs, retrieved ev­
idence, and final reports to be inspected separately. Figure 2
provides a representative workflow trace; detailed prompts 
and retrieval settings are provided in Data S1 and STAR 
Methods, respectively.
For the formal main benchmark, GPT-4o served as the fixed 
synthesis core for all agent configurations. LLM-only baselines 
used the same backbone directly on available images, enabling 
comparisons that isolated the contributions of specialized imag­
ing tools and retrieval.
AgentEYE improves diagnostic report quality in the 
internal benchmark
We first evaluated AgentEYE on a 302-case same-day multi­
modal benchmark from the held-out SAHZU-Internal test set. 
Each case included fundus photographs and B-scan ultrasonog­
raphy acquired on the same day, with a patient-level reference 
2 
Cell Reports Medicine 7, 102969, August 18, 2026 
Article
ll
OPEN ACCESS

---

<!-- Page 4 -->

diagnosis and structured B-scan finding/impression serving as 
the evaluation reference. Five methods were compared under 
a fixed GPT-4o reasoning-core setting: LLM-only, LLM-only 
with self-generated citations, AgentEYE without specialized im­
aging tools, AgentEYE without retrieval tools, and full AgentEYE. 
Automated report-level evaluation used three independent LLM 
judges: GLM-4.5-Air, Gemini 2.0 Flash, and Grok 4.3. Each judge 
scored diagnostic correctness and completeness on a 0–100 
scale, using the same frozen rubric (full rubric and judge prompt 
in Data S1, section S1.7), and case-level means across judges 
were used for the primary analysis.
The main benchmark (Figure 3) showed a clear pattern: systems 
using specialized imaging tools scored much higher than direct 
LLM baselines and the ablation without specialized imaging tools. 
Across 302 cases, full AgentEYE achieved a diagnostic correct­
ness score of 71.93 (95% confidence interval [CI]: 68.72–75.10) 
and a completeness score of 75.59 (95% CI: 73.82–77.27). In 
contrast, LLM-only achieved 36.52 (95% CI: 32.64–40.56) for 
diagnostic correctness and 48.57 (95% CI: 45.84–51.33) for 
completeness, while the self-citation baseline achieved 36.95 
(95% CI: 32.84–41.23) and 48.36 (95% CI: 45.43–51.40), respec­
tively. Detailed method-level, per-judge, and paired-comparison 
results for the 302-case benchmark are provided in Table S2. 
Inter-LLM judge reliability was high across the 1,510 case-method 
outputs, with intraclass correlation coefficient (ICC) (A,k) values of 
0.958 for diagnostic correctness and 0.944 for completeness 
(Table S3). Disease-stratified 302-case benchmark results are 
shown in Figure S1; the five high-frequency categories contained 
60 cases each, whereas choroidal melanoma and retinoblastoma 
were descriptive single-case strata.
Ablation results indicated that specialized imaging tools were 
the dominant contributor to diagnostic performance. Removing 
these tools reduced diagnostic correctness to 39.40 (95% CI: 
35.92–42.97) and completeness to 53.23 (95% CI: 50.86– 
55.58). By contrast, removing retrieval had little effect on 
report-level diagnostic correctness and completeness, with 
scores of 71.37 (95% CI: 68.29–74.33) and 74.93 (95% CI: 
73.26–76.50), respectively. These findings suggest that retrieval 
in this setting primarily supports evidence grounding and citation 
auditability, rather than producing a large incremental gain in 
diagnostic-score metrics.
We next used auxiliary analyses to characterize how these 
report-level gains related to disease strata, discrete diagnosis 
extraction, and specialized tool behavior. As a secondary 
analysis, we mapped each final free-text report to one of the 
seven benchmark diagnoses to estimate diagnosis-level 
clinical metrics, without replacing the primary report-level 
evaluation. As shown in Figure S2A, methods retaining 
specialized imaging tool outputs showed better diagnosis-la­
bel extraction metrics than direct LLM baselines and the abla­
tion without specialized imaging tools. Figure S2C compares 
direct fundus/B-scan single-label outputs with diagnosis la­
bels extracted from final AgentEYE reports; because these 
outputs have different roles, this panel is interpreted as 
tool-contribution context, rather than as a direct classifier 
comparison.
Figure 1. Overview of the AgentEYE framework and evaluation design 
(A) Data curation and tool development from the SAHZU-Internal cohort, including manual cleaning, same-day matching, reference construction, modality 
classification, specialized fundus and B-scan tools, and the guideline knowledge base. 
(B) AgentEYE system architecture, in which same-day fundus + B-scan image sets are routed by modality, processed by specialized imaging tools, linked to 
guideline and web retrieval, and integrated by the reasoning core into an evidence-grounded final diagnostic report with references. 
(C) Evaluation framework, including the 302-case same-day multimodal internal benchmark, blinded ophthalmologist evaluation, external and boundary-con­
dition analyses, and supplementary robustness analyses.
Cell Reports Medicine 7, 102969, August 18, 2026 
3 
Article
ll
OPEN ACCESS

---

<!-- Page 5 -->

Table 1. Dataset characteristics and study cohorts used for AgentEYE development and evaluation
Characteristic
SAHZU-Internal 
development
SAHZU-Internal 
benchmark
Ophthalmologist 
evaluation
IRO-Poland-External
Wannan-China 
benchmark
Wannan-China 
unseen
Study role
tool development 
and validation
primary internal 
benchmark
blinded human evaluation
external validation
external validation
boundary-condition 
analysis
Cases/patients, n
9,049 eligible patients
302 cases
200 cases; 400 reports; 
1,200 ratings
25 cases
50 cases
35 cases
Demographics
Age, years, mean (SD)
44.7 (19.2)*
48.0 (18.8)
49.3 (18.5)
58.1 (21.1)*
59.3 (14.4)
54.8 (15.7)
Male, n (%)
3,761 (43.9)*
137 (45.4)
92 (46.0)
6 (60.0)*
23 (46.0)
15 (42.9)
Female, n (%)
4,806 (56.1)*
165 (54.6)
108 (54.0)
4 (40.0)*
27 (54.0)
20 (57.1)
Imaging/reference data
Fundus images, n
31,393
642
432
18
399
312
B-scan images, n
43,266
942
624
37
91
70
Reference 
reports/PDFs, n
15,244
302
200
25
50
35
Reference standard
patient-level diagnosis + 
image-report pairs
diagnosis + B-scan 
finding/impression
three 
ophthalmologists
diagnosis + B-scan 
finding/impression 
when available
diagnosis + B-scan 
finding/impression
external diagnosis + 
available B-scan 
report fields
Diagnosis, n (%)
Cataract
1,182 (13.1)
60 (19.9)
39 (19.5)
0
0
0
VH
1,554 (17.2)
60 (19.9)
40 (20.0)
5 (20.0)
13 (26.0)
0
HM
2,302 (25.4)
60 (19.9)
40 (20.0)
4 (16.0)
4 (8.0)
0
RE
2,456 (27.1)
60 (19.9)
39 (19.5)
0
0
0
RD
1,531 (16.9)
60 (19.9)
40 (20.0)
14 (56.0)
33 (66.0)
0
UM
9 (0.1)
1 (0.3)
1 (0.5)
2 (8.0)
0
0
RB
15 (0.2)
1 (0.3)
1 (0.5)
0
0
0
Normal/posterior staphyloma
0
0
0
0
0
19 (54.3)/16 (45.7)
NA, not available in the archived analysis files; VH, vitreous hemorrhage; HM, high myopia; RE, refractive error; RD, retinal detachment; UM, uveal melanoma; RB, retinoblastoma. 
*Partial demographic metadata coverage in the current reproducible data sources: SAHZU-Internal development age and recorded gender data were extracted for 8,567 of 9,049 patients from 
the archived B-scan demographic records; IRO-Poland-External age data were extracted for 15 of 25 cases, and gender data were recorded for 10 of 25 cases from the original case documents. 
These denominators indicate metadata coverage in the project files rather than proof that the remaining source-hospital records lacked demographics.
4 
Cell Reports Medicine 7, 102969, August 18, 2026 
Article
ll
OPEN ACCESS

---

<!-- Page 6 -->

A B-scan tool-version ablation further showed that the final 
AgentEYE report quality improved when B-scan diagnosis and 
structured ultrasound evidence improved together, but not 
when only the single diagnosis label was strengthened. 
Compared with a one-pass B-scan tool, the two-task evidence 
B-scan tool improved the final diagnostic correctness and 
completeness. A diagnosis-only hybrid achieved higher stand­
alone B-scan classification accuracy but did not significantly 
improve final report quality over the two-task evidence tool 
(Figure S3), suggesting that stable downstream gains require 
diagnostically useful finding/impression evidence as well as sin­
gle-label classification.
In a separate 100-case multi-disease comorbidity subset, 
AgentEYE also outperformed LLM-only in term of diagnostic cor­
rectness (70.95 versus 50.43; mean difference: +20.52; 95% 
CI: +14.65 to +26.58; paired t test p < 0.001) and completeness 
(73.58 versus 56.64; mean difference: +16.94; 95% CI: +12.42 
to +21.64; p < 0.001). This analysis was used as a supplementary 
robustness assessment rather than as a multilabel classification 
benchmark (Table S4).
AgentEYE supports diagnostic uncertainty through 
traceable multimodal evidence integration
To assess AgentEYE’s ability to support diagnostic workflows, 
we evaluated a traceable, imaging-centered workflow under 
diagnostic uncertainty using structured workflow prompting 
informed by prior work on stepwise prompting.37 At runtime, 
the system decomposed each case image list into explicit work­
flow states, including modality routing, specialized fundus and 
B-scan interpretation, retrieval sufficiency assessment, optional 
second-round retrieval, and final evidence-grounded synthesis. 
This design handles uncertainty through auditable intermediate 
states rather than a single end-to-end prediction or an unob­
served hidden reasoning transcript.
A representative held-out case illustrates how this workflow 
handled diagnostic uncertainty (Figures S4 and S5). The refer­
ence diagnosis was vitreous hemorrhage, and the reference 
B-scan finding/impression documented vitreous opacity and 
posterior vitreous detachment without an obvious retinal-detachment band. The LLM-only baseline over-called retinal 
detachment and recommended urgent detachment-directed 
surgery. AgentEYE routed the ultrawide-field fundus and 
B-scan images to the specialized tools, reconciled a fundus-tool diagnosis of vitreous hemorrhage with a B-scan hard-la­
bel tendency toward retinal detachment by using the B-scan 
finding/impression text, retrieved evidence focused on distin­
guishing vitreous hemorrhage from retinal detachment, and 
generated a final report centered on vitreous hemorrhage 
while retaining retinal detachment as a differential and 
follow-up risk. This example was selected to illustrate a multi­
modal conflict-integration mechanism rather than the largest 
score gap; broader failure mechanisms are summarized in 
Table S5.
Trace inspection and audit further showed that the represen­
tative workflow was not selectively demonstrated. Across the 
302-case benchmark, AgentEYE completed the expected 
Figure 2. Representative AgentEYE workflow for multimodal ophthalmic reasoning 
(A) A same-day image set is organized as a case image list and routed by the image-modality classifier into fundus and B-scan branches. 
(B) Specialized imaging tools provide a fundus-only diagnosis and B-scan ultrasound finding, impression, and diagnosis fields. 
(C) Retrieval is triggered when additional diagnostic support is needed, with an evidence-sufficiency check and an optional second-round refined query before 
selected guideline or web evidence is passed to synthesis. 
(D) The reasoning core integrates image-type routing, imaging tool outputs, and retrieved evidence to generate an evidence-grounded final diagnostic report with 
references. The example illustrates workflow traceability rather than aggregate performance.
Cell Reports Medicine 7, 102969, August 18, 2026 
5 
Article
ll
OPEN ACCESS

---

<!-- Page 7 -->

fundus and B-scan routing/tool sequence for all applicable 
cases, with no missed or unnecessary fundus/B-scan tool calls. 
Retrieval was invoked in 86.4% of cases, with a mean of 1.89 
retrieval queries per case; core-specific workflow/tool-call audit 
statistics are provided in Table S4. Figure 2 illustrates the same 
workflow states for the representative trace, including routed 
image branches, fundus-only diagnosis, B-scan finding/impres­
sion/diagnosis, retrieval sufficiency assessment, optional sec­
ond-round retrieval, and final report generation. These examples 
are workflow-state summaries intended to illustrate traceability, 
not hidden model reasoning transcripts.
As a secondary robustness analysis, we compared GPT-4o,38
DeepSeek-V4-Flash,39 and Qwen3-235B-A22B40 as reasoning 
cores while holding specialized imaging tool outputs and 
retrieval context fixed. This analysis evaluated evidence integra­
tion and final report synthesis rather than visual perception. Per­
formance was broadly comparable across cores, supporting the 
stability of the modular workflow while retaining GPT-4o as the 
prespecified primary configuration (Table S4).
Ophthalmologist evaluation supports report quality, 
safety, citation grounding, and judge concordance
To complement automated evaluation, we conducted a blinded 
human expert evaluation on a 200-case stratified subset of the 
302-case held-out internal benchmark. Three ophthalmologists 
independently reviewed outputs from full AgentEYE and an 
LLM-only baseline with self-generated citations. Both candidate 
report sets were generated under the same locked GPT-4o 
formal configuration used for the main benchmark. The paired 
design allowed clinicians to assess not only diagnostic correct­
ness and completeness but also safety and citation grounding 
under the same cases.
AgentEYE substantially outperformed the self-citation base­
line in human ratings (Figure 4). Majority-vote diagnostic 
Figure 3. Main 302-case benchmark and component ablation 
(A) Diagnostic correctness scores for the five fixed methods, shown as mean values with 95% confidence intervals. 
(B) Completeness scores for the same methods. 
(C) Paired mean differences comparing full AgentEYE with each comparator for diagnostic correctness and completeness. The vertical reference line indicates no 
difference. AgentEYE substantially outperformed LLM-only baselines and the ablation without specialized imaging tools, whereas performance was similar to the 
no-retrieval ablation.
6 
Cell Reports Medicine 7, 102969, August 18, 2026 
Article
ll
OPEN ACCESS

---

<!-- Page 8 -->

correctness was 83.0% for AgentEYE and 42.0% for the base­
line, while completeness was 82.5% versus 41.5%. Harmful-output rates were lower for AgentEYE (3.5%) than for the self-citation baseline (29.0%). The mean 0–5 diagnostic correctness 
score was 4.03 for AgentEYE versus 2.42 for the self-citation 
baseline, and the mean completeness score was 3.98 versus 
2.71. Citation grounding showed the largest separation. By ma­
jority vote, 86.5% of AgentEYE citations were rated correct, 
compared with 46.5% for the self-citation baseline. Incorrect ci­
tations were less frequent for AgentEYE (3.5%) than for the base­
line (29.5%), and irrelevant citations were also lower (10.0% 
versus 24.0%).
These results support the role of retrieval and source-grounded reporting as an auditability mechanism, even though 
Figure 4. Blinded ophthalmologist evaluation and citation grounding on 200 internal cases 
(A) Majority-vote diagnostic conclusion labels for AgentEYE and the LLM-only self-citation baseline. 
(B) Majority-vote completeness labels. 
(C) Mean ophthalmologist 0–5 scores with 95% confidence intervals. 
(D) Majority-vote citation-grounding labels. 
(E) Secondary physician-adjudicated taxonomy among confirmed citation-problem reports. AgentEYE achieved higher diagnostic correctness and complete­
ness, lower harmful-output rates, substantially higher citation correctness, and fewer hallucinated or unverifiable citation problems than the self-citation baseline.
Cell Reports Medicine 7, 102969, August 18, 2026 
7 
Article
ll
OPEN ACCESS

---

<!-- Page 9 -->

retrieval produced limited incremental gains in the automated 
diagnostic correctness and completeness scores. Secondary 
physician adjudication of reports initially rated as wrong or irrel­
evant citations confirmed fewer citation-grounding problems for 
AgentEYE than for the self-citation baseline (24/200 [12.0%] 
versus 103/200 [51.5%]); unverifiable or likely hallucinated sour­
ces occurred only in the self-citation baseline (14/200 [7.0%]) 
and not in AgentEYE (Figure 4E; Table S6).
Inter-ophthalmologist agreement was high for the 0–5 diag­
nostic correctness scores (ICC[2,1] = 0.829; ICC[2,k] = 0.936) 
and moderate-to-high for completeness scores (ICC[2,1] = 
0.744; ICC[2,k] = 0.897). Across 400 case-method rows, the 
three-judge LLM panel was concordant with the ophthalmologist 
consensus scores for diagnostic correctness (Pearson’s r = 0.813; 
Spearman’s ρ = 0.775) and completeness (Pearson’s r = 0.775; 
Spearman’s ρ = 0.763). When LLM-judge scores were thresh­
olded at 70, the classification agreement with human majority la­
bels reached 85.5% for diagnostic correctness (AUC = 0.953) and 
86.0% for completeness (AUC = 0.935). These analyses (Table 2) 
support the use of the LLM-judge panel for scalable comparative 
report-level assessment while retaining blinded ophthalmologist 
evaluation as the clinical reference for key claims.
External validation reveals distribution-dependent 
generalization and boundary conditions
External validation showed heterogeneous generalization across 
cohorts (Figure 5). In the Wannan-China-External benchmark-category subset (50 cases), AgentEYE improved diagnostic cor­
rectness by 18.53 points (95% CI: 5.07–31.98; paired t test p = 
0.008) and completeness by 11.17 points (95% CI: 2.83–19.51; 
p = 0.010) over LLM-only. In the IRO-Poland-External subset (25 
cases), a small external cohort concentrated in retinal detach­
ment, vitreous hemorrhage, high myopia, and choroidal/uveal 
melanoma, the performance was similar between AgentEYE and 
LLM-only in terms of diagnostic correctness (difference: 0.51; 
95% CI: −16.51 to 17.53; p = 0.952) and completeness (differ­
ence: 1.29; 95% CI: −9.20 to 11.79; p = 0.801). This neutral result 
should be interpreted cautiously because the cohort was small, 
geographically external, concentrated in a limited disease mix, 
and subject to cross-site differences in image acquisition, docu­
mentation style, and reference construction.
In the Wannan-China-External unseen-disease subset (35 
cases), AgentEYE did not significantly improve diagnostic cor­
rectness (difference: 2.62; 95% CI: −5.85 to 11.08; p = 0.534) 
but improved completeness by 7.69 points (95% CI: 0.99– 
14.38; p = 0.026). These results support AgentEYE’s benefit un­
der cross-site differences in case mix, image acquisition, and re­
porting for benchmark-category diseases while highlighting 
reduced diagnostic gains for diseases outside the specialized 
tool label space. Because the unseen-disease analysis intention­
ally included categories outside the seven-label internal tool 
scope, it is interpreted as a boundary-condition test rather 
than evidence of open-world diagnostic coverage.
DISCUSSION
In this study, we developed AgentEYE, a multimodal AI agent 
that integrates LLMs with specialized ophthalmic tools and 
Table 2. Reliability of the LLM-judge panel and concordance with blinded ophthalmologist evaluation
Validation target
Statistic
Diagnostic correctness
Completeness
Interpretation
Inter-LLM judge score reliability
ICC(A,1)/ICC(A,k)
0.884/0.958
0.849/0.944
high reliability of the 
automated judge panel
Inter-LLM judge 
pairwise agreement
Pearson/Spearman/ 
Kendall range
0.894–0.908/ 
0.895–0.915/ 
0.757–0.798
0.830–0.918/0.828–0.901/ 
0.674–0.770
consistent pairwise 
judge rankings
Inter-ophthalmologist 
score reliability
ICC(2,1)/ICC(2,k)
0.829/0.936
0.744/0.897
high reliability of the 
human reference
Inter-ophthalmologist categorical 
agreement
Fleiss kappa/ 
agreement
0.681/75.8%
0.756/83.0%
substantial categorical 
agreement
LLM-human score concordance
Pearson/Spearman
0.813/0.775
0.775/0.763
strong continuous-score 
concordance
LLM-human ordinal agreement
weighted kappa/MAE
0.755/0.826
0.723/0.637
good agreement on 
the 0–5 scale
LLM-human binary agreement
accuracy/kappa/AUC
0.855/0.712/0.953
0.860/0.716/0.935
good classification validity
Method-preference consistency
direction agreement 
excluding ties
84.7%
88.8%
LLM judges preserved 
human method preference
Inter-LLM reliability was calculated across 1,510 case-method outputs from the 302-case main benchmark. Human-human and LLM-human agreement analyses included 200 cases, two report 
types per case, three ophthalmologists, and three LLM judges. Human consensus was defined by the mean 0–5 score or majority categorical label. LLM binary agreement used a prespecified 
threshold of 70 on the 0–100 scale. Direction agreement excludes tied cases. ICC: intraclass correlation coefficient.
8 
Cell Reports Medicine 7, 102969, August 18, 2026 
Article
ll
OPEN ACCESS

---

<!-- Page 10 -->

retrieval mechanisms for evidence-grounded ophthalmic diag­
nostic support. This agentic framework functions as a clinician-supervised ophthalmic assistant that synthesizes imaging in­
puts, invokes modality-specific tools, and generates clinically 
coherent reports grounded in retrieved evidence. In contrast to 
conventional image classifiers or static multimodal models, 
AgentEYE exposes a modular workflow for modality routing, 
tool invocation, retrieval, and report synthesis, providing a prac­
tical route toward auditable multimodal decision support. Our 
evaluations show that AgentEYE substantially outperformed 
standalone LLMs in the internal multimodal benchmark and the 
Wannan-China benchmark-category external subset, while the 
neutral 
IRO-Poland-External 
result 
and 
unseen-disease 
analyses highlighted important boundary conditions related to 
the external cohort size, cross-site imaging/documentation 
differences, and diseases outside the specialized tool label 
space.
AgentEYE was evaluated using both automated and human-centered frameworks. In the 302-case internal same-day multi­
modal benchmark, AgentEYE markedly outperformed LLM-only 
baselines and an ablation without specialized imaging tools in 
terms of report-level diagnostic correctness and completeness. 
The small difference between full AgentEYE and the no-retrieval 
ablation indicates that retrieval should not be interpreted as the 
primary driver of diagnostic score gains in this dataset. Instead, 
retrieval is better understood as supporting evidence-grounded 
reporting, citation auditability, and traceability, as confirmed by 
the ophthalmologist citation-grounding evaluation.
The high routing and tool-execution success rate, together 
with the absence of unused required tools, indicates robust de­
cision-layer orchestration, a property fundamentally distinct 
from linear input-output architectures. Rather than operating 
as a single input-output model, AgentEYE records explicit work­
flow states for image-type routing, modality-specific tool execu­
tion, retrieval planning, and evidence-grounded synthesis. This 
capacity is particularly relevant in ophthalmology where multi­
modal imaging is common, clinical uncertainty is frequent, and 
diagnostic confidence often depends on synthesizing comple­
mentary imaging evidence.
These results align with and extend findings from similar agentic 
systems in other medical domains, such as oncology, where 
autonomous agents integrating LLMs with domain-specific 
tools have demonstrated strong diagnostic performance.27
AgentEYE’s workflow orchestration was reflected in the 
302-case trace audit, in which appropriate tool routing, fundus 
routing, B-scan routing, and expected imaging tool execution 
Figure 5. External validation and boundary-condition analyses in external cohorts 
(A) Diagnostic correctness scores for LLM-only and AgentEYE across three external cohorts, shown as mean values with 95% confidence intervals. 
(B) Completeness scores for the same cohorts as in (A). 
(C) Paired mean differences comparing AgentEYE with LLM-only in terms of diagnostic correctness and completeness; points indicate mean paired differences, 
error bars indicate 95% confidence intervals, and adjacent values show delta and paired t test p values. Scores are three-judge mean report-level scores on a 
0–100 scale.
Cell Reports Medicine 7, 102969, August 18, 2026 
9 
Article
ll
OPEN ACCESS

---

<!-- Page 11 -->

each reached 100%, while retrieval was invoked in 86.4% of 
cases with a mean of 1.89 retrieval queries per case. This 
capability is especially valuable in high-uncertainty imaging 
scenarios, such as dense vitreous hemorrhage, where accurate 
interpretation requires careful integration of available fundus and 
ultrasonographic evidence with guideline knowledge. In represen­
tative cases, AgentEYE automatically classified imaging modal­
ities, generated modality-specific reports, and retrieved relevant 
guidelines to refine diagnostic hypotheses, thereby reducing er­
rors commonly observed with unguided LLM outputs.
Importantly, AgentEYE should be interpreted as a clinical de­
cision-support system rather than a diagnostic authority. Its pri­
mary contribution lies in structuring multimodal information, 
surfacing plausible differentials, and grounding recommenda­
tions in established guidelines, thereby augmenting, rather 
than supplanting, clinical judgment. This distinction is critical in 
ophthalmology, where diagnostic certainty often evolves longi­
tudinally with follow-up imaging and clinical response. The 
representative workflow examples illustrate how AgentEYE can 
expose conflicting modality evidence and provide evidence-linked recommendations for clinician review, but the present 
retrospective study does not establish autonomous uncertainty 
resolution.
A prospective validation study should compare clinician per­
formance with and without AgentEYE in routine multimodal 
ophthalmic workflows, using randomized or crossover case re­
view when feasible. Prespecified endpoints should include 
diagnostic accuracy, time to decision, referral appropriateness, 
change in management plan, safety events or potentially harm­
ful recommendations, citation/evidence usability, and clinician 
usability ratings. Such a study should also record workflow in­
terruptions, cases in which clinicians override AgentEYE 
output, and performance across sites, devices, disease distri­
butions, and clinician experience levels. Until these prospective 
endpoints are tested, the present results should be interpreted 
as evidence of retrospective report-quality and citation-grounding improvement rather than proof of real-world clinical 
benefit.
Beyond ophthalmology, this work contributes to the emerging 
science of agentic medical AI by demonstrating how modular 
tool orchestration can be operationalized and evaluated in a 
high-stakes clinical domain. Rather than relying on monolithic 
multimodal models, AgentEYE illustrates the advantages of de­
composing perception, reasoning, and evidence retrieval into 
interoperable components that can be independently improved, 
audited, or replaced. This architectural flexibility is particularly 
advantageous in medicine, where guidelines evolve, imaging 
modalities diversify, and domain-specific constraints demand 
continual adaptation.
The updated citation analysis changes the interpretation of 
evidence grounding. Rather than relying on self-generated ref­
erences from a general LLM, AgentEYE used retrieved guide­
line and web evidence to support its final report. In blinded 
ophthalmologist evaluation, this yielded substantially higher 
citation correctness than the self-citation baseline. However, 
retrieval can still introduce irrelevant or weakly supporting ev­
idence, and failure-case analysis identified examples in which 
retrieval did not improve, or even degraded, final synthesis. 
Future work should, therefore, focus on citation-aware 
retrieval, evidence reranking, and explicit source-support 
verification.
AgentEYE may also be relevant to settings where access to 
subspecialty expertise is limited, because B-scan ultrasonogra­
phy is often used to evaluate posterior segment pathology when 
media opacity, equipment availability, or workforce constraints 
limit direct retinal assessment. However, this study did not test 
prospective deployment in low-resource or frontline clinical envi­
ronments. Its potential role in triaging urgent pathology, priori­
tizing referrals, or reducing diagnostic delay should, therefore, 
be interpreted as a future clinical application that requires site-specific validation, workflow integration studies, and assess­
ment of local infrastructure.
From a governance perspective, the agentic design of 
AgentEYE offers advantages over opaque end-to-end models. 
As regulatory frameworks evolve, most notably the European 
Union AI Act emphasizing transparency, traceability, and 
accountability, systems that expose intermediate decisions, 
tool invocations, and evidence sources may be better positioned 
for clinician-supervised evaluation and eventual implementation. 
By making final outputs, workflow states, tool invocations, and 
evidence-integration pathways inspectable, agentic systems 
can facilitate clinical oversight, medicolegal review, and iterative 
improvement, thereby addressing key challenges associated 
with high-risk medical AI.
Limitations of the study
Several limitations should be considered. This was a retro­
spective study, and although the internal benchmark used 
held-out patients with additional external analyses, prospec­
tive multicenter validation across devices, disease distribu­
tions, and clinical workflows is required before clinical deploy­
ment. AgentEYE was evaluated as an imaging-centered 
decision-support prototype using fundus photographs and 
B-scan ultrasonography; symptoms, visual acuity, intraocular 
pressure, prior ocular history, structured EHR variables, and 
additional modalities such as OCT were not part of the pri­
mary runtime evaluation, so the results do not establish 
performance for complete clinical decision-making. The 
principal benchmark was constrained to seven diagnostic 
categories, with choroidal melanoma and retinoblastoma 
represented by only one case each, and unseen-disease 
analyses should therefore be interpreted as boundary-condi­
tion tests rather than evidence of open-world diagnostic 
coverage. Post hoc sensitivity/specificity estimates relied on 
diagnosis extraction from free-text reports and are auxiliary 
to report-level correctness and completeness. The gender-stratified analysis was exploratory, used recorded clinical 
gender metadata rather than self-identified gender data, and 
was not powered for definitive subgroup inference. Formal 
generation and LLM-judge scoring were single-run evalua­
tions, leaving run-to-run variability unresolved. Finally, 
retrieval improved citation grounding but did not eliminate 
irrelevant, weakly supporting, or erroneous citations; future 
work should evaluate claim-level evidence verification, 
degraded-image and adversarial robustness, and prospective 
clinician-AI interaction.
10 
Cell Reports Medicine 7, 102969, August 18, 2026 
Article
ll
OPEN ACCESS

---

<!-- Page 12 -->

RESOURCE AVAILABILITY
Lead contact
Requests for further information and resources should be directed to the lead 
contact, Kai Jin (jinkai@zju.edu.cn).
Materials availability
This study did not generate new, unique reagents.
Data and code availability
• The de-identified datasets reported in this study cannot be deposited in 
a public repository because they contain clinical ophthalmic imaging 
and report data derived from human participants. De-identified data 
used in this study are available from the lead contact upon reasonable 
request, subject to institutional approvals, data-use agreements, and 
applicable privacy regulations.
• The original AgentEYE code is available at https://github.com/ 
OpenMedAILab/AgentEYE. Formal analysis scripts and model/cache 
configuration files required to reproduce the reported analyses are 
available from the lead contact upon reasonable request.
• Any additional information required to reanalyze the data reported in this 
paper is available from the lead contact upon request.
ACKNOWLEDGMENTS
This study was supported by the National Natural Science Foundation of China 
(82201195).
AUTHOR CONTRIBUTIONS
Conceptualization, K.J.; methodology, K.J., K.Z., and Q.S.; software, K.Z. and 
Q.S.; validation, D.K.; formal analysis, K.Z. and Q.S.; investigation, D.K.; re­
sources, K.J., D.K., T.Y., W.H., and A.G.; data curation, D.K., T.Y., W.H., 
and A.G.; writing – original draft, K.Z.; writing – review & editing, K.Z., R.Y., 
R.A., G.-s.Y., A.G., and K.J.; supervision, K.J.; funding acquisition, K.J.
DECLARATION OF INTERESTS
None to declare.
DECLARATION OF GENERATIVE AI AND AI-ASSISTED 
TECHNOLOGIES IN THE WRITING PROCESS
After preparing the initial manuscript, the authors edited selected sections us­
ing ChatGPT to improve readability. After using this tool, the authors reviewed 
and edited the content as needed and take full responsibility for the content of 
the published article.
STAR★METHODS
Detailed methods are provided in the online version of this paper and include 
the following:
• KEY RESOURCES TABLE
• EXPERIMENTAL MODEL AND STUDY PARTICIPANT DETAILS
○Ethics oversight and consent
○Study datasets
○Participant metadata
○Study design and blinding
• METHOD DETAILS
○SAHZU-internal cohort and data curation
○External cohorts
○AgentEYE system and specialized imaging tools
○Retrieval resources
○Formal benchmark methods
○Blinded ophthalmologist evaluation and citation taxonomy
• QUANTIFICATION AND STATISTICAL ANALYSIS
SUPPLEMENTAL INFORMATION
Supplemental information can be found online at https://doi.org/10.1016/j. 
xcrm.2026.102969.
Received: February 5, 2026
Revised: May 28, 2026
Accepted: July 7, 2026
Published: August 5, 2026
REFERENCES
1. Gulshan, V., Peng, L., Coram, M., Stumpe, M.C., Wu, D., Narayanaswamy, 
A., Venugopalan, S., Widner, K., Madams, T., Cuadros, J., et al. (2016). 
Development and validation of a deep learning algorithm for detection of 
diabetic retinopathy in retinal fundus photographs. JAMA 316, 2402– 
2410. https://doi.org/10.1001/jama.2016.17216.
2. Grzybowski, A., Jin, K., Zhou, J., Pan, X., Wang, M., Ye, J., and Wong, T.Y. 
(2024). Retina fundus photograph-based artificial intelligence algorithms 
in medicine: a systematic review. Ophthalmol. Ther. 13, 2125–2149. 
https://doi.org/10.1007/s40123-024-00981-4.
3. Le, D., Son, T., Kim, T.H., Adejumo, T., Abtahi, M., Ahmed, S., Rossi, A., 
Ebrahimi, B., Dadzie, A., Ma, G., et al. (2024). Deep learning-based optical 
coherence tomography angiography image construction using spatial 
vascular connectivity network. Commun. Eng. 3, 28. https://doi.org/10. 
1038/s44172-024-00173-9.
4. Eckardt, F., Mittas, R., Horlava, N., Schiefelbein, J., Asani, B., Michalakis, 
S., Gerhardt, M., Priglinger, C., Keeser, D., Koutsouleris, N., et al. (2025). 
Deep learning-based retinal layer segmentation in optical coherence to­
mography scans of patients with inherited retinal diseases. Klin. Monbl. 
Augenheilkd. 242, 903–911. https://doi.org/10.1055/a-2227-3742.
5. Jan, C.L., Vingrys, A., Henwood, J., Shang, X., Davey, C., van Wijngaar­
den, P., Kong, G.Y.X., Fan Gaskin, J.C., Soares Bezerra, B.P., Stafford, 
R.S., and He, M. (2024). Performance of a deep learning system and per­
formance of optometrists for the detection of glaucomatous optic neurop­
athy using colour retinal photographs. Bioengineering 11, 1139. https:// 
doi.org/10.3390/bioengineering11111139.
6. Ran, A.R., Cheung, C.Y., Wang, X., Chen, H., Luo, L.Y., Chan, P.P., Wong, 
M.O.M., Chang, R.T., Mannil, S.S., Young, A.L., et al. (2019). Detection of 
glaucomatous optic neuropathy with spectral-domain optical coherence 
tomography: a retrospective training and validation deep-learning anal­
ysis. Lancet Digit. Health 1, e172–e182. https://doi.org/10.1016/S2589-7500(19)30085-8.
7. Acosta, J.N., Falcone, G.J., Rajpurkar, P., and Topol, E.J. (2022). Multi­
modal biomedical AI. Nat. Med. 28, 1773–1784. https://doi.org/10.1038/ 
s41591-022-01981-2.
8. Jin, K., Yu, T., and Grzybowski, A. (2026). Multimodal artificial intelligence 
in ophthalmology: Applications, challenges, and future directions. Surv. 
Ophthalmol. 71, 158–167. https://doi.org/10.1016/j.survophthal.2025. 
07.003.
9. Zhao, W.X., Zhou, K., Li, J., Tang, T., Wang, X., Hou, Y., Min, Y., Zhang, B., 
Zhang, J., Dong, Z., et al. (2023). A survey of large language models. Pre­
print at. arXiv. https://doi.org/10.48550/arXiv.2303.18223.
10. Singhal, K., Azizi, S., Tu, T., Mahdavi, S.S., Wei, J., Chung, H.W., Scales, 
N., Tanwani, A., Cole-Lewis, H., Pfohl, S., et al. (2023). Large language 
models encode clinical knowledge. Nature 620, 172–180. https://doi. 
org/10.1038/s41586-023-06291-2.
11. Nazi, Z.A., and Peng, W. (2024). Large language models in healthcare and 
medical domain: a review. Informatics 11, 57. https://doi.org/10.3390/ 
informatics11030057.
12. Thirunavukarasu, A.J., Ting, D.S.J., Elangovan, K., Gutierrez, L., Tan, T.F., 
and Ting, D.S.W. (2023). Large language models in medicine. Nat. Med. 
29, 1930–1940. https://doi.org/10.1038/s41591-023-02448-8.
Cell Reports Medicine 7, 102969, August 18, 2026 
11 
Article
ll
OPEN ACCESS

---

<!-- Page 13 -->

13. Achiam, J., Adler, S., Agarwal, S., Ahmad, L., Akkaya, I., Aleman, F.L., Al­
meida, D., Altenschmidt, J., Altman, S., Anadkat, S., et al. (2023). GPT-4 
technical report. Preprint at arXiv. https://doi.org/10.48550/arXiv.2303. 
08774. 
14. Wang, T.-H., Jheng, J.-C., Tseng, Y.-T., Chen, L.-F., and Chen, Y.-C. 
(2025). Evaluating GPT-4’s visual interpretation and clinical reasoning on 
emergency settings: A 5-year analysis. J. Chin. Med. Assoc. 88, 
672–680. https://doi.org/10.1097/JCMA.0000000000001273.
15. Nori, H., King, N., McKinney, S.M., Carignan, D., and Horvitz, E. (2023). 
Capabilities of GPT-4 on medical challenge problems. Preprint at arXiv. 
https://doi.org/10.48550/arXiv.2303.13375. 
16. Lu, M.Y., Chen, B., Williamson, D.F.K., Chen, R.J., Zhao, M., Chow, A.K., 
Ikemura, K., Kim, A., Pouli, D., Patel, A., et al. (2024). A multimodal gener­
ative AI copilot for human pathology. Nature 634, 466–473. https://doi.org/ 
10.1038/s41586-024-07618-3.
17. Jin, K., Yu, T., Ying, G.S., Ge, Z., Li, K.Z., Zhou, Y., Shi, D., Wang, M., Gok­
tas, P., and Grzybowski, A. (2026). A systematic review of vision and 
vision-language foundation models in ophthalmology. Adv. Ophthalmol. 
Pract. Res. 6, 8–19. https://doi.org/10.1016/j.aopr.2025.10.004.
18. Shi, D., Zhang, W., Yang, J., Huang, S., Chen, X., Xu, P., Jin, K., Lin, S., 
Wei, J., Yusufu, M., et al. (2025). A multimodal visual-language foundation 
model for computational ophthalmology. npj Digit. Med. 8, 381. https:// 
doi.org/10.1038/s41746-025-01772-2.
19. Jin, K., Li, Y., Wu, H., Tham, Y.C., Koh, V., Zhao, Y., Kawasaki, R., Grzy­
bowski, A., and Ye, J. (2024). Integration of smartphone technology and 
artificial intelligence for advanced ophthalmic care: A systematic review. 
Adv. Ophthalmol. Pract. Res. 4, 120–127. https://doi.org/10.1016/j.aopr. 
2024.03.003.
20. Lipkova, J., Chen, R.J., Chen, B., Lu, M.Y., Barbieri, M., Shao, D., Vaidya, 
A.J., Chen, C., Zhuang, L., Williamson, D.F.K., et al. (2022). Artificial intel­
ligence for multimodal data integration in oncology. Cancer Cell 40, 1095– 
1110. https://doi.org/10.1016/j.ccell.2022.09.012.
21. Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Ku¨ ttler, 
H., Lewis, M., Yih, W.-t., Rockta¨ schel, T., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. Proc. Adv. 
NeurIPS, 9459–9474.
22. Wada, A., Tanaka, Y., Nishizawa, M., Yamamoto, A., Akashi, T., Hagiwara, 
A., Hayakawa, Y., Kikuta, J., Shimoji, K., Sano, K., et al. (2025). Retrieval-augmented generation elevates local LLM quality in radiology contrast 
media consultation. npj Digit. Med. 8, 395. https://doi.org/10.1038/ 
s41746-025-01802-z.
23. Ke, Y.H., Jin, L., Elangovan, K., Abdullah, H.R., Liu, N., Sia, A.T.H., Soh, 
C.R., Tung, J.Y.M., Ong, J.C.L., Kuo, C.F., et al. (2025). Retrieval 
augmented generation for 10 large language models and its generaliz­
ability in assessing medical fitness. npj Digit. Med. 8, 187. https://doi. 
org/10.1038/s41746-025-01519-z.
24. Zakka, C., Shad, R., Chaurasia, A., Dalal, A.R., Kim, J.L., Moor, M., Fong, 
R., Phillips, C., Alexander, K., Ashley, E., et al. (2024). Almanac—retrieval-augmented language models for clinical medicine. NEJM 1, AIoa2300068. 
https://doi.org/10.1056/aioa2300068.
25. Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., and Cao, Y. 
(2022). ReAct: Synergizing reasoning and acting in language models. Pre­
print at arXiv. https://doi.org/10.48550/arXiv.2210.03629. 
26. Tayebi Arasteh, S., Han, T., Lotfinia, M., Kuhl, C., Kather, J.N., Truhn, D., 
and Nebelung, S. (2024). Large language models streamline automated 
machine learning for clinical studies. Nat. Commun. 15, 1603. https:// 
doi.org/10.1038/s41467-024-45879-8.
27. Ferber, D., El Nahhas, O.S.M., Wo¨ lflein, G., Wiest, I.C., Clusmann, J., Leß­
mann, M.E., Foersch, S., Lammert, J., Tschochohei, M., Ja¨ ger, D., et al. 
(2025). Development and validation of an autonomous artificial intelligence 
agent for clinical decision-making in oncology. Nat. Cancer 6, 1337–1349. 
https://doi.org/10.1038/s43018-025-00991-6.
28. Wu, Y., Chen, X., Zhang, W., Liu, S., Sum, W.M.R., Wu, X., Shang, X., Kee, 
C.S., He, M., and Shi, D. (2025). ChatMyopia: An AI agent for myopia-related consultation in primary eye care settings. iScience 28, 113768. 
https://doi.org/10.1016/j.isci.2025.113768.
29. Ma, R., Cheng, Q., Yao, J., Peng, Z., Yan, M., Lu, J., Liao, J., Tian, L., Shu, 
W., Zhang, Y., et al. (2025). Multimodal machine learning enables AI chat­
bot to diagnose ophthalmic diseases and provide high-quality medical re­
sponses. npj Digit. Med. 8, 64. https://doi.org/10.1038/s41746-025-01461-0.
30. Zhuang, Y., Fang, D., Li, P., Bai, B., Hei, X., Feng, L., Li, W., and Zhang, 
S. (2025). Multimodal reasoning agent for enhanced ophthalmic 
decision-making: a preliminary real-world clinical validation. Front. 
Cell Dev. Biol. 13, 1642539. https://doi.org/10.3389/fcell.2025. 
1642539.
31. Chen, X., Liu, S., Zhang, W., Shi, D., and He, M. (2025). EyeAgent: A Large 
Language Model-Based AI Agent for Multimodal Multitask Ophthalmology 
Analyses. Investigative Ophthalmology & Visual Science 66, 4641.
32. He, X., Zhang, Y., Mou, L., Xing, E., and Xie, P. (2020). PathVQA: 30000+ 
questions for medical visual question answering. Preprint at arXiv. https:// 
doi.org/10.48550/arXiv.2003.10286. 
33. European Commission (2021). Proposal for a regulation of the european 
parliament and of the council laying down harmonised rules on artificial in­
telligence (artificial intelligence act) and amending certain union legislative 
acts. Technical Report.
34. Derraz, B., Breda, G., Kaempf, C., Baenke, F., Cotte, F., Reiche, K., Ko¨ hl, 
U., Kather, J.N., Eskenazy, D., and Gilbert, S. (2024). New regulatory 
thinking is needed for AI-based personalised drug and cell therapies in 
precision oncology. npj Precis. Oncol. 8, 23. https://doi.org/10.1038/ 
s41698-024-00517-w.
35. Li, D., Jiang, B., Huang, L., Beigi, A., Zhao, C., Tan, Z., Bhattacharjee, A., 
Jiang, Y., Chen, C., Wu, T., et al. (2025). From generation to judgment: 
Opportunities and challenges of llm-as-a-judge. Proceedings of the Con­
ference on Empirical Methods in Natural Language Processing, 
2757–2791.
36. Williams, G., Rutunda, S., Nzabakira, F., and Mateen, B. (2025). Human 
Evaluators vs. LLM-as-a-Judge: Toward Scalable, Real-Time Evaluation 
of GenAI in Global Health. Preprint at medRxiv. https://doi.org/10.1101/ 
2025.10.27.25338910. 
37. Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., 
Le, 
Q.V., 
and 
Zhou, 
D. 
(2022). 
Chain-of-thought 
prompting 
elicits reasoning in large language models. Proc. Adv. NeurIPS, 24824– 
24837.
38. Hurst, A., Lerer, A., Goucher, A.P., Perelman, A., Ramesh, A., Clark, A., 
Ostrow, A.J., Welihinda, A., Hayes, A., Radford, A., et al. (2024). GPT-4o 
system card. Preprint at arXiv. https://doi.org/10.48550/arXiv.2410. 
21276. 
39. Guo, D., Yang, D., Zhang, H., Song, J., Wang, P., Zhu, Q., Xu, R., Zhang, 
R., Ma, S., Bi, X., et al. (2025). DeepSeek-R1 incentivizes reasoning in 
LLMs through reinforcement learning. Nature 645, 633–638. https://doi. 
org/10.1038/s41586-025-09422-z.
40. Yang, A., Li, A., Yang, B., Zhang, B., Hui, B., Zheng, B., Yu, B., Gao, C., 
Huang, C., Lv, C., et al. (2025). Qwen3 technical report. Preprint at arXiv. 
https://doi.org/10.48550/arXiv.2505.09388. 
41. Jin, K., Sun, Q., Kang, D., Luo, Z., Yu, T., Han, W., Zhang, Y., Wang, M., 
Shi, D., and Grzybowski, A. (2026). Grounded report generation for 
enhancing ophthalmic ultrasound interpretation using Vision-Language 
Segmentation models. npj Digit. Med. 9, 99. https://doi.org/10.1038/ 
s41746-025-02300-y.
42. Hu, E.J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., and 
Chen, W. (2022). LoRA: Low-rank adaptation of large language models. 
Proceedings of the International Conference on Learning Representations 
(ICLR), 3.
12 
Cell Reports Medicine 7, 102969, August 18, 2026 
Article
ll
OPEN ACCESS

---

<!-- Page 14 -->

43. Chinese Ophthalmological Society (2025). Clinical Practice Guidelines. 
https://www.cma.org.cn/.
44. Zeng, A., Lv, X., Zheng, Q., Hou, Z., Chen, B., Xie, C., Wang, C., Yin, D., 
Zeng, H., Zhang, J., et al. (2025). Glm-4.5: Agentic, reasoning, and coding 
(arc) foundation models. Preprint at arXiv. https://doi.org/10.48550/arXiv. 
2508.06471. 
45. Anil, R., Borgeaud, S., Alayrac, J.-B., Yu, J., Soricut, R., Schalkwyk, J., 
Dai, A.M., Hauth, A., Millican, K., Silver, D., et al. (2023). Gemini: a family 
of highly capable multimodal models. Preprint at arXiv. https://doi.org/ 
10.48550/arXiv.2312.11805. 
46. (2025). xAI. Grok 4. https://x.ai.
47. McHugh, M.L. (2012). Interrater reliability: the kappa statistic. Biochem. 
Med. 22, 276–282.
Cell Reports Medicine 7, 102969, August 18, 2026 
13 
Article
ll
OPEN ACCESS

---

<!-- Page 15 -->

STAR★METHODS
KEY RESOURCES TABLE
EXPERIMENTAL MODEL AND STUDY PARTICIPANT DETAILS
Ethics oversight and consent
This study adhered to the Declaration of Helsinki and followed guidelines for transparent reporting of medical AI research. Ethical 
approvals were obtained from the institutional review boards of the Second Affiliated Hospital of Zhejiang University School of Med­
icine (No. Y2023-1073), the Institute for Research in Ophthalmology, Foundation for Ophthalmology Development, Poznan, Poland 
(No. Y2023-1073), and the First Affiliated Hospital of Wannan Medical College (No. Y2024-1015). The use of the existing internal/ 
external dataset was approved without requiring informed consent due to its retrospective nature. All data were fully de-identified 
prior to analysis.
Study datasets
Three datasets were curated to develop and validate AgentEYE: one internal dataset for tool training, preliminary evaluations, and 
full-agent evaluation, and two external datasets for independent validation and robustness analyses. These datasets encompassed 
retinal and vitreoretinal pathologies including vitreous hemorrhage, high myopia, uveal melanoma, refractive error, retinal detach­
ment, and retinoblastoma. Each case consisted of one structured clinical report paired with corresponding color fundus photographs 
and/or B-scan ultrasonography images.
Participant metadata
Participant age and recorded gender metadata were extracted from available de-identified clinical records and are summarized in 
Table 2.
REAGENT or RESOURCE
SOURCE
IDENTIFIER
Software and algorithms
AgentEYE source code
GitHub
https://github.com/OpenMedAILab/ 
AgentEYE
Python analysis environment
Python Software Foundation
Python 3.9.25
PyTorch
PyTorch
Version 2.8.0+cu128
Hugging Face Transformers
Hugging Face
Version 4.57.6
Hugging Face PEFT
Hugging Face
Version 0.17.1; LoRA adapter loading and 
inference
NumPy
NumPy
Version 1.26.4
pandas
pandas development team
Version 2.3.3
SciPy
SciPy community
Version 1.13.1
scikit-learn
scikit-learn developers
Version 1.4.2
GPT-4o reasoning core
Model API access
gpt-4o-2024-11-20
GLM-4.5-Air judge model
Model API access
glm-4.5-air
Gemini 2.0 Flash judge model
Model API access
gemini-2.0-flash
Grok 4.3 judge model
Model API access
grok-4.3
Qwen2.5-VL-7B imaging-tool backbone
Public model release
Qwen2.5-VL-7B
Guideline BM25 metadata retriever
Custom project software
Lexical BM25 retrieval over guideline chunk 
metadata
SearchApi-mediated Google web search
Commercial web-search API
Authority-filtered supplemental web 
retrieval
Ophthalmic guideline retrieval corpus
Locked 42-document COS and related 
Chinese ophthalmology guideline/ 
consensus corpus
Pre-specified source corpus for local BM25 
guideline retrieval in AgentEYE
e1 
Cell Reports Medicine 7, 102969, August 18, 2026 
Article
ll
OPEN ACCESS

---

<!-- Page 16 -->

Study design and blinding
Sample sizes for formal analyses were determined by prespecified data-curation criteria and the number of eligible held-out cases 
rather than by formal power calculations. Formal internal evaluations were performed on patient-level held-out test-set cases; the 
302-case main benchmark contained 302 individual patients. For blinded ophthalmologist evaluation, paired candidate reports 
were presented as Report A/Report B in randomized order within each case, and method identity was masked. LLM judges received 
only the system output, reference diagnosis, structured B-scan finding/impression, and scoring rubric; they did not receive method 
identity, tool traces, retrieval traces, or other systems’ outputs.
METHOD DETAILS
SAHZU-internal cohort and data curation
The internal dataset, termed SAHZU-Internal, was curated into a seven-category single-disease cohort from routine clinical work­
flows, with the ultrasound dataset collected as described previously.41 After excluding multi-disease and diagnosis-conflict, the 
cohort included 9,049 eligible patients. The modality-specific subsets included 7,895 fundus patients (31,393 fundus images) and 
8,517 B-scan patients (43,266 B-scan images from 15,244 reports/PDFs). The patient-level splits were 5,429 for training, 1,811 
for validation, and 1,809 for testing; disease-level split details are provided in Table S7.
The same-day fundus + B-scan subset contained 10,628 candidate same-day cases and was used to construct the 302-case held-out multimodal benchmark. Throughout this study, a case denotes one same-day multimodal evaluation unit; the 302-case formal 
benchmark was constrained to one case per patient, yielding 302 cases from 302 individual held-out test patients. Detailed statistics 
are provided in Table 2. The training subset was used exclusively for developing domain-specific tools; the validation subset was 
used for hyperparameter tuning, model selection, and monitoring overfitting. The held-out test subset was used for assessing 
specialized-tool performance and B-scan report-generation metrics (Table S1) and for all formal internal agent-evaluation cohorts, 
including the 302-case main benchmark and internal supplementary analyses shown in Figure 3. Thus, formal internal agent evalu­
ation was performed only on held-out test-set patients and had no patient-level overlap with tool-training or validation data.
A separate 100-case multi-disease comorbidity subset, excluded from the primary single-disease benchmark, was used only for 
supplementary robustness analysis comparing AgentEYE with the LLM-only baseline on report-level diagnostic correctness and 
completeness.
Data curation involved manual cleaning by experts to ensure fidelity. Images and reports were treated as multimodal pairs and 
reviewed by two attending ophthalmologists with more than five years of experience, with discrepancies adjudicated by a senior vit­
reoretinal specialist with more than 10 years of experience. Screening criteria included image quality, diagnostic validity, and clinical 
completeness. Cases failing any criterion were excluded to maintain high-quality standards.
External cohorts
External datasets were used for supplementary validation and robustness analyses rather than as the primary benchmark. External 
cohorts were curated using the same case-level reference-construction principle as the internal benchmark, retaining cases with an 
evaluable patient-level diagnosis and available imaging/report reference fields. These included IRO-Poland-External and the 
Wannan-China-External benchmark-category and unseen-disease subsets, curated to assess performance under cross-site differ­
ences in case mix, image acquisition, reporting, unseen or non-benchmark categories, and modality differences. The final IRO-Poland-External analysis included 25 cases after dataset curation, comprising 14 retinal detachment, 5 vitreous hemorrhage, 4 
high myopia, and 2 uveal melanoma cases. Because these external cohorts were smaller and heterogeneous, their results 
(Figure 5) are interpreted as exploratory generalization evidence.
AgentEYE system and specialized imaging tools
AgentEYE integrates an LLM reasoning core with image-type routing, local specialized ophthalmic imaging tools, guideline retrieval, 
and web search. During report generation, the evaluated systems received ophthalmic imaging inputs rather than free-text patient 
queries or structured clinical variables; patient-level diagnoses and B-scan finding/impression fields were reserved for reference 
construction and evaluation, not provided to the agent. A ResNet50 image-modality classifier routes input images as fundus photo­
graphs or B-scan ultrasonography. Fundus and B-scan observations are produced by local Qwen2.5-VL-7B LoRA42 tools trained on 
SAHZU-Internal image-report pairs.
Runtime handling of unavailable modalities and retrieval evidence was explicitly encoded. If no images were routed to a modality, 
the corresponding observation was represented as modality_available = false, and the final synthesis prompt instructed the model to 
report that modality as unavailable rather than infer findings. If retrieval was disabled, not requested, failed to parse, or returned no 
usable evidence, the system provided an explicit no-retrieval context and removed external references from the structured output. In 
contrast, runtime tool-execution or final-output parsing failures were recorded as error outputs rather than silently converted into suc­
cessful reports.
All local vision-language imaging tools used in the formal analyses and B-scan ablation experiments were LoRA42 fine-tuned for 
one epoch on their corresponding SAHZU-Internal training examples; for the two-task B-scan configuration, the epoch count was 
defined over task-specific supervised fine-tuning examples rather than individual patients, because evidence generation and 
Cell Reports Medicine 7, 102969, August 18, 2026 
e2 
Article
ll
OPEN ACCESS

---

<!-- Page 17 -->

B-scan-only diagnosis were trained as separate task examples. The default B-scan tool used a two-task configuration: one task 
generated structured ultrasound finding/impression evidence, and the other generated a B-scan-only diagnostic opinion. This 
default configuration was fixed before formal agent evaluations.
Fundus-tool training used fundus images from the SAHZU-Internal training split to predict the seven-category fundus-only diag­
nosis label. B-scan-tool training used B-scan images from the training split in task-specific supervised fine-tuning examples for 
B-scan-only diagnosis and ultrasound finding/impression evidence generation; validation data were used for model selection, 
and the selected checkpoints were fixed before formal agent evaluation. For reproducibility, LoRA training used rank 64, alpha 
128, dropout 0.05, all-linear target modules, learning rate 1 × 10–4, per-device batch size 1 with 32-step gradient accumulation, 
AdamW fused optimization with weight decay 0.01, cosine learning-rate decay with 0.05 warmup ratio, maximum sequence length 
8,192, and random/data seed 42; checkpoints were selected by validation loss.
For the B-scan tool-version ablation, three saved B-scan observation configurations were compared while holding the fundus tool, 
retrieval context, reasoning core, and final synthesis prompt fixed: a one-pass B-scan tool that generated finding, impression, and 
diagnosis in a single response; the default two-task evidence B-scan tool; and a diagnosis-only hybrid that paired the default finding/ 
impression evidence with a separately trained diagnosis-only B-scan classifier. This ablation separated improvements in structured 
ultrasound evidence from improvements in B-scan single-label diagnosis alone. Tool outputs were saved with model and configu­
ration metadata and used as fixed observations for downstream synthesis and ablation analyses.
Retrieval resources
AgentEYE uses a curated ophthalmic guideline corpus and authority-filtered web retrieval to support evidence-grounded reporting. 
The retrieval corpus was locked before formal evaluation and comprised 42 selected documents from a larger candidate set of Chi­
nese Ophthalmological Society (COS43) clinical practice guidelines and related Chinese ophthalmology expert consensus docu­
ments. Selection retained documents relevant to diagnosis, differential diagnosis, and safety checking, and excluded drug-specific, 
device-specific, administrative workflow, public-health management, and unrelated ophthalmology documents; the locked corpus 
included four core diagnosis guidelines and 38 differential-diagnosis or safety-checking guidelines. Only public or study-authorized 
guideline and consensus materials were used; future corpus updates would require re-indexing and should be treated as a new 
retrieval setting for formal evaluation. Source documents were converted to markdown, split into 586 overlapping chunks (1,400 
characters with 180-character overlap), and searched with a keyword-based BM25 retriever over document titles and text segments.
During report generation, a retrieval-planning prompt decided whether external evidence was needed for diagnostic explanation, 
differential diagnosis, recommendations, citation grounding, tool-output conflict, or ambiguous/insufficient imaging evidence. If 
retrieval was triggered, the system generated 1–2 case-specific queries; each retrieval round returned up to three local guideline 
chunks and up to three web results. A second retrieval decision could request one additional focused query when the first round failed 
to provide directly relevant evidence or left a key diagnostic uncertainty unresolved. In the formal experiments, web retrieval used 
authority-filtered Google web search with ophthalmology-oriented query expansion and quality filtering. The web filter retained au­
thority or high-quality sources, including AAO/EyeWiki, NEI/NIH/NCBI/PubMed, and recognized ophthalmology or medical-journal 
domains, while removing low-quality general-content sites.
Retrieved evidence was used to support diagnostic explanation, differential diagnosis, management recommendations, and cita­
tion grounding. The final synthesis prompt instructed the reasoning core to treat image-based observations as the primary evidence 
and not to introduce or prioritize a diagnosis solely because it appeared in retrieved text (Data S1, section S1.3). Citation grounding 
was evaluated separately from the primary LLM-judge diagnostic scores.
Formal benchmark methods
For the formal main benchmark, GPT-4o (gpt-4o-2024-11-20) was used as the fixed reasoning core for final report synthesis. The 
reasoning-core sensitivity analysis compared GPT-4o with DeepSeek-V4-Flash and Qwen3-235B-A22B while holding special­
ized-tool outputs and retrieval context fixed; the corresponding runtime identifiers for the two alternative cores were deepseek-v4-flash and qwen3-235b-a22b.
Five fixed methods were compared on the same 302 cases. LLM-only was the direct multimodal baseline: GPT-4o received the 
same fundus and B-scan images and generated a report without AgentEYE image-type routing, specialized imaging tools, retrieval, 
or intermediate tool outputs. LLM-only with self-generated citations used the same direct image-to-report setting but additionally 
required the model to provide citations from its own internal knowledge, enabling comparison with AgentEYE’s retrieval-grounded 
citation quality. AgentEYE without specialized imaging tools retained image-type routing, retrieval, and final synthesis but replaced 
the local fine-tuned fundus and B-scan tools with GPT-4o, applied separately to the routed fundus and B-scan image sets; this abla­
tion isolated the contribution of specialized ophthalmic imaging tools. AgentEYE without retrieval tools retained image-type routing 
and specialized imaging-tool outputs but disabled guideline/web retrieval, isolating retrieval’s contribution to report quality and cita­
tion grounding. Full AgentEYE used both specialized imaging tools and retrieval before final synthesis.
All formal method comparisons used the locked prompts shown in Data S1, prespecified models, fixed tool checkpoints, the same 
case-inclusion definitions, and the same reference standards. Previously generated outputs were reused only when these prespe­
cified settings matched the locked formal configuration. Each formal report-generation run and each LLM-judge scoring pass was 
performed once; variation across repeated model runs was not systematically estimated.
e3 
Cell Reports Medicine 7, 102969, August 18, 2026 
Article
ll
OPEN ACCESS

---

<!-- Page 18 -->

Blinded ophthalmologist evaluation and citation taxonomy
For clinical validation, three ophthalmologists independently evaluated a blinded 200-case subset comparing full AgentEYE with the 
LLM-only self-citation baseline. Candidate reports were the locked GPT-4o-based outputs from the formal configuration rather than 
outputs from a separate backbone setting. The evaluation workbook linked each anonymized case to the corresponding images, 
reference standard, candidate report, and citation/evidence display without revealing the method identity.
Physicians rated diagnostic conclusion labels as correct, wrong, or harmful; rated diagnostic correctness on a 0–5 scale; rated 
completeness as complete or incomplete with a separate 0–5 score; assessed citation grounding as correct, wrong, irrelevant, or 
not applicable/no citation; and marked an independent harmful-output flag.
A correct conclusion required agreement of the main diagnosis and key diagnostic judgment with the reference standard and case 
evidence without major misleading statements; a wrong conclusion indicated an incorrect main diagnosis or key diagnostic state­
ment without clear immediate clinical risk; and a harmful conclusion indicated potential risk of delayed referral or treatment, unsafe 
reassurance, or dangerous management.
Completeness required coverage of clinically relevant available modality evidence, key B-scan finding/impression information, 
main diagnosis and necessary differentials, uncertainty when appropriate, and reasonable follow-up, referral, or management rec­
ommendations, without rewarding length or formatting. Citation grounding was judged separately from diagnostic quality. The com­
plete translated human-evaluation rubric is provided in Data S1. Reports with majority-vote wrong or irrelevant citation labels under­
went secondary physician adjudication to classify report-level citation-grounding error subtypes.
QUANTIFICATION AND STATISTICAL ANALYSIS
The primary automated report-level metrics were Diagnostic Correctness and Completeness. Diagnostic Correctness measured 
alignment of the final diagnostic interpretation with the patient-level reference diagnosis and clinically necessary differentials. 
Completeness assessed whether the report covered available modality evidence, key B-scan finding/impression information, the 
main diagnosis and relevant differentials, and reasonable management recommendations. The evaluation reference consisted of 
the patient-level diagnosis, structured B-scan finding/impression fields, and modality-availability information; system outputs, inter­
mediate tool outputs, retrieval records, and generated citations were not included in the reference standard. Both metrics were 
scored on a 0–100 scale by LLM judges using a frozen rubric; the complete rubric and judge prompt are provided in Data S1, section 
S1.7. Citation grounding was not included in the primary numeric LLM-judge score; it was evaluated separately in the blinded 
ophthalmologist study.
For scalable automated evaluation, we used an LLM-as-a-judge35,36 framework with three independent non-GPT-4o judges: GLM-4.5-Air,44 Gemini 2.0 Flash,45 and Grok 4.3.46 For reproducibility, the corresponding model identifiers were glm-4.5-air, gemini-2.0-flash, and grok-4.3, accessed through OpenAI-compatible endpoints. Judges received the system output, patient-level reference 
diagnosis, structured B-scan finding/impression, and the frozen scoring rubric, but not intermediate tool outputs, retrieval records, 
or other systems’ outputs. Each judge independently assigned 0–100 scores for diagnostic correctness and completeness. The pri­
mary analysis averaged the three judge scores within each case and method before computing method-level means, 95% confi­
dence intervals, and paired comparisons. Inter-LLM judge reliability was quantified using absolute-agreement ICC(A,1) and ICC(A,k), 
and pairwise Pearson, Spearman, and Kendall correlations were computed across complete case-method scoring units.
For each method, 95% confidence intervals were computed over case-level mean scores using t-based intervals. Paired compar­
isons were performed at the case level because all methods were evaluated on the same cases. We report paired mean differences 
with 95% confidence intervals and paired t test p values, along with sign-flip/binomial tests as non-parametric directional checks. 
Disease-stratified analyses were performed for the five high-frequency categories with 60 cases each; categories represented by 
a single case were reported descriptively only. Exploratory gender-stratified analyses used recorded gender from B-scan demo­
graphic records; within-gender paired deltas and diagnosis-adjusted heterogeneity tests were summarized in Table S8.
For auxiliary clinical classification metrics, a secondary diagnosis-label extractor used only the final free-text report and did not 
access images, tool outputs, retrieval records, ground truth, or judge scores. The extractor was forced to map each report to one 
of seven predefined diagnosis labels, enabling top-1 accuracy, macro-averaged sensitivity, specificity, and F1 calculation; because 
extraction errors could affect sensitivity and specificity estimates, these metrics were interpreted only as auxiliary clinical-classifica­
tion analyses and not as replacements for report-level evaluation.
Tool-invocation appropriateness was audited from recorded AgentEYE traces by comparing modality routing and expected 
fundus/B-scan tool calls with the configured workflow; the audit was treated as a workflow-quality check rather than a separate clin­
ical-performance endpoint.
For the blinded ophthalmologist evaluation, inter-rater agreement was quantified using ICC for numeric scores and kappa-based 
statistics for categorical labels. Agreement between the LLM-judge panel and human evaluation was assessed using correlations, 
weighted kappa,47 and method-preference direction consistency. Citation-grounding pairwise comparisons used paired case-level 
comparisons and exact McNemar/binomial tests. For the secondary citation-error taxonomy, bootstrap confidence intervals were 
computed for paired rate differences over cases, and exact McNemar/binomial tests were applied to discordant pairs.
Cell Reports Medicine 7, 102969, August 18, 2026 
e4 
Article
ll
OPEN ACCESS

---
