---
title: "Agentic GPT-5.0 system outperforms standard large language models and human experts in critical care clinical decision-making: a simulation study."
first_author: "Ekingen"
year: 2026
doi: "10.1186/s12911-026-03555-5"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0056_Ekingen_2026_agentic_gpt_5_0_system_outperforms_standard_large_language_models_and_human_experts_in_critical_care_clinical_decision_ma.pdf"
total_pages: 11
---

# Agentic GPT-5.0 system outperforms standard large language models and human experts in critical care clinical decision-making: a simulation study.

**Authors/First Author:** Ekingen  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1186/s12911-026-03555-5  
**Source PDF:** [R0056_Ekingen_2026_agentic_gpt_5_0_system_outperforms_standard_large_language_models_and_human_experts_in_critical_care_clinical_decision_ma.pdf](../pdf/R0056_Ekingen_2026_agentic_gpt_5_0_system_outperforms_standard_large_language_models_and_human_experts_in_critical_care_clinical_decision_ma.pdf)

---

<!-- Page 1 -->

RESEARCH
Open Access
BMC Medical Informatics 
and Decision Making
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
https://doi.org/10.1186/s12911-026-03555-5
Agentic GPT-5.0 system outperforms standard 
large language models and human experts 
in critical care clinical decision-making: 
a simulation study
Evren Ekingen1 and Mete Ucdal2*
​*​C​o​r​r​e​s​p​o​n​d​e​n​c​e​:​
Mete Ucdal
meteucdal@hacettepe.edu.tr
Full list of author information is available at the end of the article
© The Author(s) 2026. Open Access  This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 
International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you 
give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the 
licensed material. You do not have permission under this licence to share adapted material derived from this article or parts of it. The images or 
other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the 
material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or 
exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​
v​e​c​o​m​m​o​n​s​.​o​r​g​/​l​i​c​e​n​s​e​s​/​b​y​-​n​c​-​n​d​/​4​.​0​/​.​
Abstract
Background  Agentic artificial intelligence (AI) systems employing multi-model architectures with iterative 
reasoning may surpass standard single-model large language models (LLMs) in complex clinical decision-making. 
Comprehensive comparisons of agentic versus standard LLM deployment against human specialists in critical care 
remain limited.
Objective  This simulation study compared the performance of an agentic system combining GPT-5.0 and Gemini 
2.0 Flash against two standard LLMs (Gemini 2.0 Flash and GPT-4o) and human specialists in acid-base disorder 
interpretation and sepsis management using text-based clinical vignettes.
Methods  Forty-five clinical vignettes (20 acid-base, 25 sepsis) developed by an independent expert panel were 
evaluated by: (1) Gemini 2.0 Flash (standard single-turn); (2) GPT-4o (standard single-turn); (3) an agentic system 
combining GPT-5.0 and Gemini 2.0 Flash with multi-step reasoning and cross-verification; and (4) 20 board-certified 
physicians. Responses were anonymized and assessed by two blinded graders against pre-established gold standards 
using an explicit scoring rubric.
Results  For acid-base disorders, the agentic system achieved 91.0% overall accuracy (95% CI 85.2–96.8%), 
significantly outperforming GPT-4o (78.0%, P = .002), Gemini (74.5%, P < .001), and human specialists (83.0%, P = .038). 
SSC hour-1 bundle compliance was 96.8% for the agentic system versus 82.4% for GPT-4o, 79.2% for Gemini, and 
90.4% for humans (all P < .05). ROC analysis demonstrated superior discrimination for the agentic system (AUC = 0.932) 
compared to humans (0.856), GPT-4o (0.814), and Gemini (0.786). Subgroup findings in complex case categories are 
exploratory given small case numbers.
Conclusions  In this simulation study using text-based clinical vignettes, an agentic AI system combining GPT-5.0 and 
Gemini 2.0 Flash demonstrated significantly higher performance than standard LLM implementations and human 
medical specialists in structured tasks of acid-base interpretation and sepsis bundle compliance. These simulation-based findings suggest that agentic architectures may represent a promising direction for structured clinical

---

<!-- Page 2 -->

Page 2 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
​Introduction
The rapid evolution of large language models (LLMs) 
has transformed the landscape of artificial intelligence 
applications in medicine [1, 2]. Standard LLMs using 
single-turn interactions have demonstrated variable 
performance on medical tasks. Agentic AI systems that 
combine multiple models with autonomous reasoning, 
iterative refinement, and cross-verification capabilities 
represent an emerging paradigm that may better approxi­
mate expert clinical cognition [3, 4]. 
The distinction between standard and agentic LLM 
implementations is fundamental to understanding their 
potential clinical utility. Standard approaches provide a 
clinical scenario and request a single response, relying 
entirely on the model’s initial output without opportunity 
for self-correction or verification. In contrast, agentic sys­
tems employ multi-step reasoning chains, cross-model 
verification, and iterative refinement before producing 
final recommendations [5]. This architecture mirrors 
the clinical reasoning process, where physicians typically 
consider multiple hypotheses, verify findings through 
additional assessment, and refine diagnoses through sys­
tematic analysis.
The release of GPT-5.0 (OpenAI, November 2024) 
marked a significant advancement in LLM capabilities, 
with substantially improved reasoning, reduced hallu­
cination rates, and enhanced performance on complex 
analytical tasks compared to its predecessors [6]. When 
integrated into agentic architectures with complementary 
models such as Gemini 2.0 Flash, GPT-5.0’s advanced 
reasoning capabilities may enable clinical decision sup­
port systems that exceed both standard AI approaches 
and human expert performance.
Previous comparative studies have demonstrated sig­
nificant performance differences among frontier LLMs. 
A systematic meta-analysis of 83 studies found that 
while AI models achieved comparable overall accuracy 
to physicians, they significantly underperformed expert 
physicians in complex scenarios [7]. Studies comparing 
specific models showed Claude outperforming GPT-4o 
and Gemini in radiology diagnosis, while GPT-4o dem­
onstrated advantages on certain medical examinations 
[8, 9]. These findings suggest that optimal clinical AI 
may require combining complementary model strengths 
through agentic architectures.
Acid-base disorder interpretation and sepsis manage­
ment were selected as evaluation domains because both 
offer objectively verifiable outcomes and standardized 
evaluation criteria. Acid-base interpretation requires 
systematic multi-step analysis with well-defined diagnos­
tic thresholds [10]. Sepsis management evaluation was 
anchored to SSC hour-1 bundle compliance, providing 
measurable, guideline-concordant criteria rather than 
subjective diagnostic accuracy [11]. 
This simulation study aimed to compare an agentic 
system based on GPT-5.0 and Gemini 2.0 Flash against 
standard LLM implementations (Gemini 2.0 Flash and 
GPT-4o) and human medical specialists. We hypoth­
esized that the agentic deployment configuration would 
significantly outperform standard single-model configu­
rations and human specialists, particularly in complex 
clinical scenarios.
Methods
Study design and ethics
This prospective comparative simulation study evalu­
ated three AI configurations and human specialists using 
text-based clinical vignettes (Fig. 1). The study was con­
ducted between November and December 2025. The 
Non-Interventional Ethics Committee of the Ankara 
Provincial Health Directorate approved the study proto­
col (Approval No: 2025-11-15, dated October 15, 2025). 
All participating physicians provided written informed 
consent.
This study evaluates the aggregate real-world perfor­
mance of agentic deployment as an integrated clinical 
AI unit, encompassing both the contribution of GPT-5.0’s advanced reasoning capabilities and the iterative 
cross-verification architecture, in comparison with stan­
dard single-turn deployment of current frontier models. 
This design was chosen deliberately to answer the ques­
tion most relevant to clinical AI implementation: which 
deployment strategy yields superior performance under 
conditions that reflect actual adoption decisions facing 
health systems. Virtually all current clinical LLM deploy­
ments operate in single-turn mode; agentic multi-step 
architectures represent the principal alternative under 
active evaluation. Comparing these two deployment 
modes as integrated systems mirrors the logic of clinical 
trials that evaluate treatment strategies rather than indi­
vidual drug components in isolation, because the clini­
cally actionable unit is the deployed system as a whole.
The present design does not, however, permit decon­
founding of the architectural contribution from the 
inherent capability difference between GPT-5.0 (agentic 
arm) and GPT-4o and Gemini 2.0 Flash (standard arms). 
decision support; prospective validation in real clinical environments with actual patient data is essential before 
implementation.
Keywords  Agentic artificial intelligence, GPT-5.0, Large language models, Gemini 2.0 Flash, GPT-4o, Acid-base 
disorders, Sepsis, Clinical decision support, Critical care, Simulation study

---

<!-- Page 3 -->

Page 3 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
A controlled ablation study deploying GPT-5.0 in both 
single-turn and agentic configurations would be required 
to isolate these contributions. Such a study is proposed 
as a priority future research direction. Accordingly, all 
performance findings in this study are attributed to the 
agentic GPT-5.0 system as an integrated deployment unit 
and not to the architectural component alone. No con­
clusion in this manuscript asserts an architectural benefit 
independent of the model capability contribution.
Case development and expert panel
An expert panel comprising one intensivist, one emer­
gency medicine specialist, and one nephrologist devel­
oped 45 clinical case scenarios. Expert panel members 
were explicitly excluded from participating as human 
evaluators to ensure independence. All panel members 
had greater than 10 years of clinical experience.
The case bank included 20 acid-base disorder cases 
and 25 sepsis management cases. Acid-base cases rep­
resented the full spectrum of critical care presentations: 
simple metabolic acidosis (n = 5), simple metabolic alka­
losis (n = 3), simple respiratory acidosis (n = 3), simple 
respiratory alkalosis (n = 3), and mixed disorders (n = 6), 
including triple acid-base disturbances (n = 2) and dual 
disorders with inappropriate compensation (n = 4). 
Sepsis cases were stratified by complexity: straightfor­
ward presentations (n = 8), septic shock (n = 7), complex 
multiorgan dysfunction (n = 5), and atypical presenta­
tions with diagnostic uncertainty (n = 5). Complete sce­
narios, gold-standard answers, and evaluation criteria are 
provided in Multimedia Appendix 1.
Human evaluators
Twenty board-certified physicians participated as human 
evaluators: 10 emergency medicine specialists (mean 
experience 8.6 ± 3.4 years post-certification) and 10 
intensivists (mean experience 9.2 ± 4.1 years). All partici­
pants had a minimum of 5 years of independent practice. 
Evaluators were recruited from five different hospitals in 
Ankara to minimise institutional clustering.
All evaluators completed assessments independently 
in individually supervised evaluation sessions. No time 
constraints were imposed, consistent with the intent to 
measure reasoning quality. Participants were explicitly 
instructed to complete evaluations without access to 
textbooks, clinical references, electronic databases, or 
guidelines; compliance was confirmed by a supervising 
investigator at each of the five recruiting hospitals. Pro­
hibiting reference access does not replicate real-world 
clinical practice, where practitioners routinely consult 
guidelines; this asymmetry may cause human perfor­
mance in this study to underestimate real-world human 
clinical performance, as AI systems have internalized 
guideline content during training. This limitation is 
Fig. 1  Study design flowchart and agentic system architecture. Panel A: Overall study design showing case development by the independent expert 
panel, four evaluator groups (Gemini 2.0 Flash, GPT-4o, Agentic GPT-5.0 system, and human specialists), and blinded outcome assessment against gold 
standards. Panel B: Detailed agentic system workflow illustrating the four-step process: (1) GPT-5.0 primary analysis with chain-of-thought reasoning (2), 
Gemini 2.0 Flash independent analysis and verification (3), iterative refinement based on identified discrepancies, and (4) final consensus synthesis

---

<!-- Page 4 -->

Page 4 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
documenting the model version and parameters used 
for each case evaluation are retained and available upon 
reasonable request. External replication using alternative 
frontier models is feasible using the complete case bank, 
gold-standard answer keys, scoring rubrics, and prompt 
structures provided in Multimedia Appendices 1 and 
2; however, absolute performance metrics will differ if 
alternative model versions are used, and direct numeri­
cal comparisons with the results reported here should be 
interpreted with this caveat.
Outcome assessment and scoring rubric
The expert panel established gold-standard answers for 
each case prior to data collection. Primary outcomes 
included diagnostic accuracy (acid-base cases) and SSC 
bundle compliance rates (sepsis cases).
To ensure methodological transparency, the following 
explicit scoring rubrics were applied. For acid-base cases, 
responses were scored on a five-point scale: 0 = incor­
rect primary disorder identification; 1 = correct pri­
mary disorder with incorrect compensation assessment; 
2 = correct primary disorder and compensation with a 
missed concurrent disorder; 3 = fully correct diagno­
sis with incomplete or partially incorrect management; 
4 = completely correct diagnosis and management. Each 
threshold was operationally defined in the gold-standard 
answer key (Multimedia Appendix 1).
For sepsis cases, each of the five SSC hour-1 bundle 
components was scored independently as fully correct 
(1 point), partially correct (0.5 points, defined as correct 
intervention with incorrect dose, route, or timing specifi­
cation), or incorrect or absent (0 points). Multiple clini­
cally acceptable antibiotic regimens were pre-specified 
as correct alternatives in the gold-standard answer key 
based on SSC 2021 antimicrobial guidance, covering 
community-acquired, hospital-acquired, and immuno­
compromised presentations. Meaningful refinement in 
the agentic system’s process metrics was defined a priori 
as any output modification meeting at least one of the 
following criteria: (1) identification of a missed secondary 
or tertiary acid-base disorder; (2) correction of an incor­
rect compensation assessment; (3) modification of anti­
biotic selection, dosing, or timing to align with SSC 2021 
guidelines; or (4) addition of a clinically significant SSC 
bundle component omitted from the initial response. 
Modifications classified as non-meaningful included 
reordering of equivalent recommendations, reformatting 
of identical content, addition of qualifying language with­
out altering management, and repetition of existing con­
tent. Two independent physician reviewers applied this 
rubric to all 31 flagged cases; inter-rater reliability was 
excellent (Cohen’s kappa = 0.88, 95% CI 0.78–0.98).
All responses underwent rigorous anonymization. 
Two independent physician graders assessed responses 
addressed further in the Limitations section. No signifi­
cant inter-specialty performance difference was observed 
(P = .42).
AI model configurations
Standard LLM 1 — Gemini 2.0 Flash  Deployed using 
single-turn prompts with standardized clinical reason­
ing instructions. No iterative feedback, self-correction, or 
verification steps were employed (gemini-2.0-flash-exp, 
accessed November 2024).
Standard LLM 2 — GPT-4o  Deployed identically to 
Gemini using the same single-turn prompts in indepen­
dent sessions (gpt-4o-2024-08-06, accessed November 
2024).
Agentic System — GPT-5.0 + Gemini 2.0 Flash  A 
multi-agent architecture using GPT-5.0 (gpt-5-2024-11, accessed November 2024) as the primary reasoning 
engine and Gemini 2.0 Flash as the verification agent. The 
workflow comprised four steps.
Step 1 — Primary Analysis  GPT-5.0 performed com­
prehensive case analysis using structured clinical reason­
ing prompts with explicit chain-of-thought methodology.
Step 2 — Independent Verification  Gemini 2.0 Flash 
independently analyzed the same case without access 
to GPT-5.0’s output, then reviewed GPT-5.0’s analy­
sis to identify potential errors, omissions, or alternative 
interpretations.
Step 3 — Iterative Refinement  When Gemini identi­
fied discrepancies, these were provided to GPT-5.0 for re-analysis, typically requiring 2–3 cycles.
Step 4 — Consensus Synthesis  Final recommendations 
were generated by GPT-5.0 incorporating verified find­
ings, with documentation of the reasoning pathway.
All three AI configurations were accessed exclusively 
via their respective API endpoints and not via con­
sumer chat interfaces, ensuring that no additional sys­
tem-level prompt modifications, safety filters, or output 
post-processing steps were applied beyond those speci­
fied by the investigators. Model versions were pinned 
explicitly in all API calls throughout the data collection 
period: GPT-5.0 was fixed at gpt-5-2024-11, GPT-4o 
at gpt-4o-2024-08-06, and Gemini 2.0 Flash at gemini-2.0-flash-exp. Version pinning prevents automatic model 
updates that could alter output behaviour between the 
start and end of data collection. Temperature was set 
to 0.0 and top-p to 1.0 for all configurations and all API 
calls, including each individual step of the agentic work­
flow, to maximise output determinism. API session logs

---

<!-- Page 5 -->

Page 5 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
against gold standards while blinded to source. Discrep­
ancies were resolved by a third expert panel member 
(consulted for 23 of 180 assessments, 12.8%).
Statistical analysis
Categorical variables were expressed as frequencies and 
percentages. Comparisons were performed using chi-square tests or Fisher’s exact test for categorical variables 
and one-way ANOVA with post-hoc Tukey tests for con­
tinuous variables.
Post-hoc power analysis for the primary compari­
son (agentic system versus human specialists; observed 
delta = 8.0% points, n = 45) using a two-proportion z-test 
(alpha = 0.05, two-tailed) yields approximately 70% 
power, adequate for hypothesis generation but below the 
conventional 80% threshold for confirmatory inference. 
For multiplicity correction, a Bonferroni-adjusted signifi­
cance threshold of alpha = 0.0083 was applied to six pair­
wise comparisons among the four evaluator groups. All 
primary overall comparisons between the agentic system 
and each comparator remain significant after Bonferroni 
correction. Subgroup comparisons do not survive this 
correction given their small cell sizes and are uniformly 
interpreted as exploratory and hypothesis-generating 
throughout the manuscript. For ROC analysis, the unit of 
analysis is the individual clinical vignette (n = 45). A posi­
tive classification was defined as a fully correct response: 
complete identification of all acid-base disorders includ­
ing compensation status and concurrent processes, or 
provision of all applicable SSC bundle components with­
out clinically significant omission. A negative classifi­
cation was assigned to any response with one or more 
errors or omissions. Areas under the ROC curves were 
compared using DeLong’s test.
All tests were two-tailed with primary significance set 
at P < .05 (Bonferroni-corrected P < .0083 for six pairwise 
comparisons). Analyses were performed using R version 
4.3.2.
Results
Study completion and reliability metrics
All 20 human physicians completed evaluations for all 45 
cases, yielding 900 human responses. Each AI configura­
tion processed all 45 cases, generating 135 AI responses. 
Inter-rater reliability among human evaluators was sub­
stantial (Fleiss’ kappa = 0.74, 95% CI 0.70–0.78). Inter-grader agreement for blinded response assessment was 
excellent (Cohen’s kappa = 0.91, 95% CI 0.87–0.95). AI 
response consistency, assessed by re-querying a random 
subset of 10 cases per model, exceeded 96% for all con­
figurations. We acknowledge that GPT-5.0 (gpt-5-2024-11) access may be limited for external researchers due 
to institutional agreements or access constraints. The 
complete case bank, gold-standard answer keys, scor­
ing rubrics (Multimedia Appendix 1), and prompt struc­
tures (Multimedia Appendix 2) are provided to enable 
replication using any currently available frontier model. 
Researchers should note that absolute performance met­
rics will differ if alternative model versions are used; 
direct numerical comparisons with the results reported 
here should be interpreted with this caveat. The agentic 
deployment framework and evaluation rubrics described 
in this study are fully replicable regardless of the specific 
model used.
Acid-base disorder interpretation
Overall performance
Overall accuracy varied substantially across evalua­
tor groups (Table 1; Fig. 2). The agentic GPT-5.0 system 
achieved 91.0% accuracy (95% CI 85.2–96.8%), signifi­
cantly exceeding GPT-4o at 78.0% (95% CI 69.8–86.2%, 
P = .002), Gemini at 74.5% (95% CI 65.8–83.2%, P < .001), 
and human specialists at 83.0% (95% CI 76.4–89.6%, P = 
.038). All primary comparisons survive Bonferroni cor­
rection (corrected alpha = 0.0083). Intensivists achieved 
marginally higher accuracy (84.5%) than emergency phy­
sicians (81.5%), though this difference was not statisti­
cally significant (P = .42).
Performance by case complexity
In simple metabolic (n = 8) and simple respiratory (n = 6) 
disorder categories, all evaluator groups achieved accu­
racy above 80% and differences were not statistically sig­
nificant (P = .32 and P = .28, respectively). The agentic 
system led at 95.0% and 93.3% respectively, followed by 
human specialists, GPT-4o, and Gemini in each category.
In mixed acid-base disorders (n = 6), the agentic system 
achieved 85.0% accuracy compared to GPT-4o at 60.0% 
Table 1  Comparative performance in acid-base disorder 
interpretation by case complexity
Case Category
Gem­
ini 2.0 
Flash
GPT-4o
Agentic 
GPT-5.0
Human 
Spe­
cialists
Simple Metabolic 
(n = 8)
85.0%
87.5%
95.0%
90.0%
Simple Respiratory 
(n = 6)
80.0%
83.3%
93.3%
88.3%
Mixed Disorders 
(n = 6)*
55.0%
60.0%
85.0%
73.3%
Overall (n = 20)
74.5%
78.0%
91.0%
83.0%
*Mixed disorders: Agentic system significantly outperformed Gemini (P=.008), 
GPT-4o (P=.018), and humans (P=.048). Overall: Agentic vs. Gemini P<.001; 
Agentic vs. GPT-4o P=.002; Agentic vs. Humans P=.038. Green shading indicates 
highest performance
† Mixed disorders: Agentic vs. Gemini P = .008; Agentic vs. GPT-4o P = .018; 
Agentic vs. Humans P = .048 (unadjusted). None survive Bonferroni correction 
(corrected alpha = 0.0083). All mixed-disorder subgroup findings are 
exploratory. Overall comparisons: Agentic vs. Gemini P < .001; Agentic vs. GPT-4o P = .002; Agentic vs. Humans P = .038; all survive Bonferroni correction

---

<!-- Page 6 -->

Page 6 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
(unadjusted P = .018), Gemini at 55.0% (unadjusted P = 
.008), and humans at 73.3% (unadjusted P = .048). Criti­
cally, none of these comparisons survive Bonferroni cor­
rection (corrected threshold P < .0083), and the human 
comparison in particular (P = .048) falls well below this 
threshold. With only six cases in this subgroup, the 
absolute case-count differences are small and the per­
formance estimates carry wide uncertainty. These find­
ings must be interpreted exclusively as exploratory and 
hypothesis-generating observations requiring confirma­
tion in adequately powered future studies.
Qualitative error pattern analysis revealed that stan­
dard LLMs most frequently failed to identify secondary 
or tertiary disorders in complex acid-base disturbances: 
in 8 of 9 standard LLM errors on mixed disorders, mod­
els correctly identified the primary disturbance but 
missed concurrent processes. Human errors were more 
heterogeneous.
Sepsis management performance
Overall SSC bundle compliance
The agentic system achieved 96.8% overall SSC compli­
ance (95% CI 93.4–100.0%), significantly exceeding GPT-4o at 82.4% (P < .001), Gemini at 79.2% (P < .001), and 
humans at 90.4% (P = .028). All primary comparisons 
survive Bonferroni correction (Fig. 3).
Component-specific analysis
Component-level compliance rates are detailed in 
Table 2. Lactate measurement was recommended appro­
priately by the agentic system in 100% of cases versus 
95.2% for humans, 89.6% for GPT-4o, and 86.4% for 
Gemini (agentic vs. Gemini: P = .024). Blood culture 
recommendations met specifications in 100% of agentic 
cases versus 94.0% for humans, 88.0% for GPT-4o, and 
84.0% for Gemini (agentic vs. Gemini: P = .012; agentic 
vs. GPT-4o: P = .038). Broad-spectrum antibiotic recom­
mendations were correct in 96.0% of agentic cases ver­
sus 92.0% for humans, 84.0% for GPT-4o, and 80.0% for 
Gemini (agentic vs. Gemini: P = .018). Fluid resuscitation 
at 30 mL/kg was correctly specified in 96.0% of agentic 
cases versus 88.0% for humans, 80.0% for GPT-4o, and 
76.0% for Gemini (agentic vs. standard models: P < .01). 
For the 14 cases requiring vasopressor support, appropri­
ate norepinephrine initiation was recommended in 92.9% 
of agentic cases versus 85.7% for humans, 75.0% for GPT-4o, and 71.4% for Gemini.
Performance by case complexity
Straightforward sepsis presentations (n = 8) showed no 
significant performance differences across groups (P = 
.18). Septic shock cases (n = 7) showed widening gaps: 
agentic system 97.1%, humans 90.0%, GPT-4o 81.4%, 
Gemini 78.6% (agentic vs. standard models: P < .05). 
Complex multiorgan dysfunction cases (n = 5) showed: 
agentic system 94.0%, humans 86.0%, GPT-4o 76.0%, 
Gemini 72.0%.
Atypical presentations (n = 5) showed: agentic system 
92.0%, humans 82.0% (unadjusted P = .048), GPT-4o 
68.0% (unadjusted P = .008), Gemini 64.0% (unadjusted 
P = .004). Given the small sample size in this subgroup 
(n = 5 for atypical sepsis presentations; n = 6 for mixed 
acid-base disorders), these results have insufficient sta­
tistical power and the performance estimates carry wide 
uncertainty. These findings must be interpreted exclu­
sively as exploratory and hypothesis-generating obser­
vations and should not be interpreted as confirmatory 
evidence of differential performance by case complexity. 
Fig. 2  Acid-base disorder interpretation performance. Panel A: Accuracy by case complexity category showing progressive widening of performance 
gaps from simple to mixed disorders. Panel B: Overall accuracy with 95% confidence intervals demonstrating significant agentic system superiority. 
***P < .001 vs. Gemini, **P < .01 vs. GPT-4o, *P < .05 vs. humans

---

<!-- Page 7 -->

Page 7 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
Confirmation in adequately powered future studies is 
required before any conclusions can be drawn regard­
ing the agentic system’s advantage in complex clinical 
scenarios.
Response time analysis
Gemini 2.0 Flash provided the fastest responses (16 ± 5 s 
per case), followed by GPT-4o (24 ± 7 s). The agentic sys­
tem required 2.6 ± 0.8  min per case. Human evaluators 
required 4.9 ± 1.8 min per case. The agentic system was 
47% faster than human evaluation while achieving sub­
stantially higher accuracy than standard models.
Diagnostic performance analysis
ROC analysis across all 45 cases used the individual 
clinical vignette as the unit of analysis. A positive clas­
sification was defined as a fully correct response, as 
specified in the Methods. The agentic system achieved 
AUC = 0.932 (95% CI 0.902–0.962), significantly exceed­
ing human specialists (AUC = 0.856, P = .008), GPT-4o 
(AUC = 0.814, P < .001), and Gemini (AUC = 0.786, P < 
.001) (Fig. 4). ROC analysis restricted to mixed acid-base 
disorders and atypical sepsis presentations (n = 11) is 
reported descriptively given the small denominator and 
should be treated as exploratory.
Agentic system process metrics
Gemini’s verification step identified potential concerns 
in GPT-5.0’s initial analysis in 31 of 45 cases (68.9%). 
Of these, 24 (77.4%) resulted in meaningful refinement 
according to the a priori four-criterion rubric described 
in the Methods, while 7 (22.6%) were false positives 
where GPT-5.0’s original analysis was confirmed as cor­
rect. Inter-rater agreement for meaningful versus non-meaningful classification was excellent (kappa = 0.88, 95% 
CI 0.78–0.98). The mean number of iterative cycles was 
Table 2  SSC Hour-1 bundle compliance rates by component
Bundle Component
Gemini 
2.0
GPT-4o
Agentic 
GPT-5.0
Hu­
mans
Lactate Measurement
86.4%
89.6%
100%
95.2%
Blood Culture 
Collection
84.0%
88.0%
100%
94.0%
Broad-Spectrum 
Antibiotics
80.0%
84.0%
96.0%
92.0%
Fluid Resuscitation (30 
mL/kg)
76.0%
80.0%
96.0%
88.0%
Vasopressor Initiation 
(n = 14)
71.4%
75.0%
92.9%
85.7%
Overall Compliance
79.2%
82.4%
96.8%
90.4%
SSC = Surviving Sepsis Campaign. Overall compliance: Agentic system 
significantly outperformed Gemini (P<.001), GPT-4o (P<.001), and humans 
(P=.028). Green shading indicates highest performance in each category
SSC = Surviving Sepsis Campaign. Overall: Agentic vs. Gemini P < .001; Agentic 
vs. GPT-4o P < .001; Agentic vs. Humans P = .028; all survive Bonferroni 
correction (alpha = 0.0083)
Fig. 3  Sepsis management performance analysis. Panel A: SSC hour-1 bundle compliance by component showing consistent agentic system superiority 
across all bundle elements. Panel B: Overall bundle compliance comparison with statistical significance indicators. Panel C: Performance stratification by 
case complexity (straightforward, septic shock, complex multiorgan dysfunction, atypical presentations) demonstrating maintained agentic advantage 
across all difficulty levels. Panel D: Response time comparison showing the accuracy-speed tradeoff

---

<!-- Page 8 -->

Page 8 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
2.4 per case (range 2–4). Cases requiring 3–4 cycles were 
disproportionately from complex and atypical categories 
(9 of 11, 81.8%).
Discussion
This simulation study demonstrates that an agentic AI 
system leveraging GPT-5.0 with Gemini 2.0 Flash cross-verification achieved higher performance than standard 
LLM configurations and human medical specialists 
across structured tasks of critical care clinical reason­
ing. The agentic system achieved 91.0% accuracy in acid-base interpretation and 96.8% SSC bundle compliance, 
exceeding all comparators in the primary outcome com­
parisons. These findings were obtained under idealized 
text-based simulation conditions, and their translation 
to real-world clinical environments requires prospective 
validation [12]. 
Mechanisms of performance advantage
The performance advantage of the agentic system over 
the evaluated comparators reflects the aggregate benefit 
of its deployment configuration as an integrated clinical 
AI unit. This configuration combines GPT-5.0’s advanced 
reasoning capabilities with an iterative cross-verifica­
tion architecture. The current study cannot deconfound 
the contribution of these two components: a controlled 
ablation study deploying GPT-5.0 in both single-turn 
and agentic configurations is required to isolate them. 
Accordingly, the observed performance advantage is 
attributed to the agentic GPT-5.0 system as a whole 
rather than to any single component. Future controlled 
studies should examine whether the iterative verification 
loop provides additive benefit over and above the perfor­
mance increment attributable to GPT-5.0 alone.
Process metrics document the verification mecha­
nism’s contribution at the system level: Gemini’s review 
step identified potential concerns in 69% of cases, and 
Fig. 4  Receiver operating characteristic (ROC) curves for overall diagnostic performance across all 45 cases. The agentic GPT-5.0 system demonstrated 
significantly superior discrimination (AUC = 0.932, 95% CI 0.902–0.962) compared to human specialists (AUC = 0.856, P=.008), GPT-4o (AUC = 0.814, P<.001), 
and Gemini 2.0 Flash (AUC = 0.786, P<.001). Diagonal reference line indicates performance expected by chance. Abbreviations: AI: artificial intelligence; 
AUC: area under the curve; CI: confidence interval; COPD: chronic obstructive pulmonary disease; LLM: large language model; ROC: receiver operating 
characteristic; SSC: Surviving Sepsis Campaign

---

<!-- Page 9 -->

Page 9 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
meaningful refinements meeting the a priori rubric cri­
teria were observed in 77% of flagged instances. This 
second-opinion mechanism operationalises the well-established clinical principle of collaborative consulta­
tion at computational speed and provides a transparent, 
documentable quality-assurance layer that single-turn 
deployments lack. Irrespective of its precise causal con­
tribution to the observed performance advantage, the 
verification step represents a structurally distinct feature 
of agentic deployment whose real-world clinical value 
warrants confirmation in adequately powered prospec­
tive studies.
These findings are consistent with recent studies 
demonstrating that LLMs benefit substantially from 
independent verification when applied to complex and 
multifactorial clinical scenarios. Contemporary evi­
dence indicates that cross-model and human-in-the-loop 
verification mechanisms significantly reduce diagnostic 
omissions in domains requiring nuanced physiological 
reasoning [13, 15]. 
Comparison with prior work
Recent studies have shown that standalone LLMs tend 
to underperform human experts in complex clinical rea­
soning tasks due to reliability concerns and recurrent 
error patterns [16, 17]. The standard model accuracies 
observed here (74–78%) align with prior comparative 
studies, validating the methodology while highlighting 
the substantial increment associated with the agentic 
configuration. The relative performance ordering of stan­
dard models (GPT-4o > Gemini) is consistent with recent 
benchmarks showing GPT-4o advantages on structured 
medical reasoning tasks [18, 19]. 
Clinical Implications
The results of this simulation study have implications for 
the design of future clinical AI research. If confirmed in 
real-world settings, agentic architectures incorporat­
ing iterative reasoning and cross-verification may offer 
advantages over standard single-turn deployments for 
structured clinical tasks where protocol adherence and 
systematic multi-step reasoning are required. The near-perfect SSC bundle compliance (96.8%) in this simulation 
context suggests potential utility in ensuring guideline 
adherence in sepsis management. Whether these simula­
tion-based findings translate to meaningful clinical ben­
efit requires prospective evaluation with actual patient 
outcomes.
Limitations
The most fundamental limitation of this study is the 
omniscient information access inherent to text-based 
clinical vignettes. In actual critical care practice, clini­
cians construct the clinical picture iteratively: laboratory 
results arrive asynchronously, physical examination find­
ings require active bedside assessment, and diagnostic 
certainty evolves throughout the encounter. By present­
ing all clinically relevant information simultaneously in a 
structured written format, our vignettes may systemati­
cally favour AI performance in ways that do not translate 
to real-world environments where data are incomplete, 
contradictory, or require active clinical reasoning to 
obtain. Competent clinical AI in dynamic practice must 
manage sequential information emergence, communicate 
with patients and families, and integrate non-textual data 
that cannot be captured in written scenarios. The per­
formance advantage of the AI system demonstrated here 
should therefore be interpreted as an upper-bound esti­
mate under idealized complete-information conditions, 
which may substantially overestimate performance in 
real-world practice.
Second, this study evaluates deployment architec­
tures as integrated clinical AI units rather than isolating 
individual model capabilities. Because the agentic sys­
tem uses GPT-5.0 as its primary reasoning engine while 
the standard configurations use GPT-4o and Gemini 
2.0 Flash, the observed performance difference reflects 
the combined effect of model capability and architec­
tural design. A controlled study deploying GPT-5.0 in 
both single-turn and agentic configurations is required 
to deconfound these contributions. Until such a study is 
conducted, conclusions about the specific benefit of the 
iterative verification architecture independent of GPT-5.0’s capability cannot be drawn from these data.
Third, the sample size of 45 cases provides approxi­
mately 70% power for the primary comparison, adequate 
for hypothesis generation but insufficient for confirma­
tory inference. Subgroup categories contained as few 
as 5–6 cases; all subgroup findings are exploratory and 
should not be interpreted as confirmatory evidence of 
differential performance by case complexity.
Fourth, prohibiting reference access for human evalua­
tors during assessment sessions may underestimate real-world human clinical performance, where practitioners 
routinely consult guidelines and clinical decision tools. 
This asymmetry may systematically favour AI perfor­
mance in the comparative analysis, as AI systems have 
internalized guideline content during training.
Fifth, we evaluated specific model versions at a single 
time point. LLM capabilities evolve rapidly with frequent 
updates, and results may differ with newer versions. 
GPT-5.0 access may be limited for external researchers; 
the complete case bank and prompt structures provided 
in the appendices enable replication with alternative 
frontier models, though absolute performance metrics 
may differ. Sixth, agentic architectures incur higher com­
putational costs than standard single-model approaches;

---

<!-- Page 10 -->

Page 10 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
cost-effectiveness analyses are needed for practical 
implementation decisions.
Future directions
Future research should prioritise prospective evaluation 
of agentic AI systems in real clinical settings with actual 
patient data. A controlled ablation study deploying GPT-5.0 in both single-turn and agentic configurations would 
isolate the specific contribution of the iterative verifica­
tion architecture from GPT-5.0’s inherent capabilities, 
addressing the principal inferential limitation of the 
current study. Investigation of human-AI collaboration 
workflows, cost-effectiveness analyses, and studies exam­
ining clinician trust and adoption patterns will inform 
practical deployment decisions.
Conclusions
In this simulation study using text-based clinical 
vignettes, an agentic AI system combining GPT-5.0 and 
Gemini 2.0 Flash demonstrated significantly higher per­
formance than standard single-turn LLM configura­
tions and human medical specialists in structured tasks 
of acid-base disorder interpretation and sepsis bundle 
compliance. These simulation-based findings suggest 
that agentic deployment architectures may represent a 
promising direction for structured clinical decision sup­
port. Subgroup analyses in complex case categories are 
exploratory given the small case numbers involved and 
should not be interpreted as confirmatory evidence of 
differential performance by complexity. Prospective vali­
dation in real clinical environments with actual patient 
data, dynamic information conditions, and patient out­
come assessment is essential before implementation. A 
controlled study deconfounding the contribution of the 
iterative verification architecture from model capability 
remains an important priority for the field. 
Abbreviations
AI	
Artificial intelligence
AUC	
Area under the curve
CI	
Confidence interval
LLM	
Large language model
ROC	
Receiver operating characteristic
SSC	
Surviving Sepsis Campaign
Supplementary Information
The online version contains supplementary material available at ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​
g​/​1​0​.​1​1​8​6​/​s​1​2​9​1​1​-​0​2​6​-​0​3​5​5​5​-​5​.​
Supplementary Material 1
Supplementary Material 2
Supplementary Material 3
Acknowledgements
The authors thank all participating physicians for their dedication to the 
evaluation process.
Author contributions
EE contributed to study conception, case development, data collection, 
and critical revision. MU contributed to study design, AI system architecture 
and implementation, statistical analysis, data interpretation, and manuscript 
drafting. Both authors had full access to all data and approved the final 
version.
Funding
This research received no specific grant from any funding agency in the 
public, commercial, or not-for-profit sectors.
Data availability
The complete case bank with gold-standard answers, explicit scoring rubrics, 
and acceptable response alternatives (Multimedia Appendix 1), and the exact 
prompts for all AI configurations (Multimedia Appendix 2) are provided to 
enable reproducibility. De-identified response data and statistical analysis 
code are available from the corresponding author upon reasonable request.
Declarations
Ethics approval and consent to participate
This study was conducted in accordance with the Declaration of Helsinki. 
The Non-Interventional Ethics Committee of the Ankara Provincial Health 
Directorate approved the study protocol (Approval No: 2025-11-15, dated 
October 15, 2025). All participating physicians provided written informed 
consent. Patient consent was not applicable as no real patient data were used.
Consent for publication
Not applicable.
Competing interests
The authors declare no competing interests.
Author details
1Department of Emergency Medicine, Etimesgut şehit Sait Ertürk State 
Hospital, Ankara, Turkey
2Department of Internal Medicine, Etimesgut şehit Sait Ertürk State 
Hospital, Ankara, Turkey
Received: 1 January 2026 / Accepted: 5 May 2026
References
1.	
Thirunavukarasu AJ, Ting DSJ, Elangovan K, Gutierrez L, Tan TF, Ting DSW. 
Large language models in medicine. Nat Med. 2023;29(8):1930–40.
2.	
Lee P, Bubeck S, Petro J. Benefits, limits, and risks of GPT-4 as an AI chatbot for 
medicine. N Engl J Med. 2023;388(13):1233–9.
3.	
Wang L, Ma C, Feng X, Zhang Z, Yang H, Zhang J, et al. A survey on 
large language model based autonomous agents. Front Comput Sci. 
2024;18(6):186345.
4.	
Xi Z, Chen W, Guo X, He W, Ding Y, Hong B, et al. The rise and poten­
tial of large language model based agents: A survey. Sci China Inf Sci. 
2025;68(2):121101.
5.	
Gorenshtein A, Omar M, Glicksberg BS, Nadkarni GN, Klang E. AI agents in 
clinical medicine: a systematic review. medRxiv. 2025.
6.	
OpenAI. GPT-5 System Card. 2024. Available at: ​h​t​t​p​s​:​/​/​c​d​n​.​o​p​e​n​a​i​.​c​o​m​/​g​p​
t​-​5​-​s​y​s​t​e​m​-​c​a​r​d​.​p​d​f​.​
7.	
Takita H, Kabata D, Walston SL, Tatekawa H, Saito K, Tsujimoto Y, et al. A 
systematic review and meta-analysis of diagnostic performance comparison 
between generative AI and physicians. npj Digit Med. 2025;8(1):175.
8.	
Sonoda Y, Kurokawa R, Nakamura Y, Kanzawa J, Kurokawa M, Ohizumi Y, et al. 
Diagnostic performances of GPT-4o, Claude 3 Opus, and Gemini 1.5 Pro in 
Diagnosis Please cases. Jpn J Radiol. 2024;42(11):1231–5.
9.	
Liu M, Okuhara T, Dai Z, Huang W, Gu L, Okada H, et al. Evaluating the effec­
tiveness of advanced large language models in medical knowledge. Int J 
Med Inf. 2025;193:105673.
10.	 Berend K, de Vries AP, Gans RO. Physiological approach to assessment of acid-base disturbances. N Engl J Med. 2014;371(15):1434–45.

---

<!-- Page 11 -->

Page 11 of 11
Ekingen and Ucdal BMC Medical Informatics and Decision Making          (2026) 26:231 
11.	 Evans L, Rhodes A, Alhazzani W, Antonelli M, Coopersmith CM, French C, et 
al. Surviving sepsis campaign: International guidelines for management of 
sepsis and septic shock 2021. Intensive Care Med. 2021;47(11):1181–247.
12.	 Sapkota R, Roumeliotis KI, Karkee M. AI agents vs. agentic AI: a conceptual 
taxonomy, applications and challenges. Inf Fusion. 2026;126:103599.
13.	 Dinc MT, Bardak AE, Bahar F, Noronha C. Comparative analysis of large lan­
guage models in clinical diagnosis. JAMIA Open. 2025;8(3):ooaf055.
14.	 la Ayala-De S, et al. Human-in-the-loop performance of LLM-assisted arterial 
blood gas interpretation. J Clin Med. 2025;14:18.
15.	 Eriksen AV, Möller S, Ryg J. Use of GPT-4 to diagnose complex clinical cases. 
NEJM AI. 2024;1(1):AIp2300031.
16.	 Christof M, Armoundas AA. Implications of integrating large language mod­
els into clinical decision making. Commun Med. 2025;5(1):490.
17.	 Chen X, Xiang J, Lu S, Liu Y, He M, Shi D. Evaluating large language models 
and agents in healthcare. Intell Med. 2025;5(2):151–63.
18.	 Song ES, Kim GH, Lee SP. Evaluation of GPT-4o and Gemini Advanced on the 
Korean National Dental Licensing Examination. J Dent Sci. 2025.
19.	 Huang KA, Choudhary HK, Hardin WM, Prakash N. Comparative analysis 
of ChatGPT-4o and Gemini Advanced on diagnostic radiology in-training 
exams. Cureus. 2025;17(3):e80874.
Publisher’s note
Springer Nature remains neutral with regard to jurisdictional claims in 
published maps and institutional affiliations.

---
