---
title: "On-premise medical AI agents for reliable clinical decision-making."
first_author: "Zhang"
year: 2026
doi: "10.1038/s41591-026-04609-x"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0031_Zhang_2026_on_premise_medical_ai_agents_for_reliable_clinical_decision_making.pdf"
total_pages: 30
---

# On-premise medical AI agents for reliable clinical decision-making.

**Authors/First Author:** Zhang  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41591-026-04609-x  
**Source PDF:** [R0031_Zhang_2026_on_premise_medical_ai_agents_for_reliable_clinical_decision_making.pdf](../pdf/R0031_Zhang_2026_on_premise_medical_ai_agents_for_reliable_clinical_decision_making.pdf)

---

<!-- Page 1 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3705
On-premise medical AI agents for reliable 
clinical decision-making
 
Li Zhang 
  1, Georg Wölflein 
  1, Dyke Ferber 
  1,2, Junhao Liang1, 
Zunamys I. Carrero1, Xuewei Wu 
  2,3, Julien Vibert2,4,5, Jan Clusmann1,6, 
Lino Möhrmann 
  1,6, Elena E. Möhrmann1, Catharina Wichmann1,7, Fabian Wolf1, 
Tim Lenz1 & Jakob Nikolas Kather 
  1,2,6,8 
Autonomous clinical artificial intelligence (AI) agents powered by large 
language models (LLMs), meaning systems that can complete a diagnostic 
workflow without continuous human input, are increasingly capable of 
supporting complex reasoning and decision-making. Clinical translation, 
however, remains limited by two unmet requirements: institutionally 
governed deployment and reliable decision-time uncertainty estimation. 
Here we developed and evaluated a fully on-premise clinical agent that 
couples local operational control with a multi-perspective reliability 
framework to support selective autonomy. Across two Medical Information 
Mart for Intensive Care IV (MIMIC-IV)-derived benchmarks, the agent 
achieved 90.04% accuracy on a seven-disease task and 83.8% accuracy on a 
four-disease task, approaching a cloud baseline on the primary benchmark. 
To assess decision-time reliability, we quantified internal-likelihood, 
language-based and behavioral-stability measures for diagnosis and 
reasoning. Diagnostic behavioral consistency provided the strongest 
discrimination of correctness (area under the curve (AUC) = 0.860) and 
remained informative under stress testing (AUC = 0.875). At a consistency 
threshold of 0.90, 49.4% of cases were retained at 98.9% diagnostic accuracy. 
These findings support a practical framework for institutionally governed 
clinical agents in which decision-time reliability signals identify a lower-risk 
subset for autonomous handling and defer the remainder for review.
Autonomous AI agents powered by LLMs can now conduct multi-turn 
clinical dialogues, gather diagnostic evidence and produce diagnoses 
with accompanying rationales1–4. However, clinical translation depends 
not only on diagnostic capability but also on safe institutional govern-ance and appropriate clinician reliance5,6. We, therefore, distinguish 
two dimensions of trust: operational and decisional. Operational trust 
concerns governance of data and models, including privacy, auditabil-ity, version stability and deployment control, motivating on-premise 
or similarly governed deployment in healthcare7–9. Decisional trust 
concerns whether an agent’s outputs are reliable enough to support 
appropriate clinician reliance and, therefore, requires mechanisms for 
estimating decision-time uncertainty in high-stakes settings5,10,11. Regu-latory and implementation frameworks reinforce both needs by empha-sizing protected handling of health data, governance of AI-enabled 
software changes across the lifecycle and the practical tradeoffs among 
control, collaboration, cost and security in healthcare deployment9,12–15.
nature medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Received: 10 February 2026
Accepted: 27 July 2026
Published online: 15 September 2026
 Check for updates
1Else Kroener Fresenius Center for Digital Health, Faculty of Medicine, TUD Dresden University of Technology, Dresden, Germany. 2Medical Oncology, 
National Center for Tumor Diseases (NCT), University Hospital Heidelberg, Heidelberg, Germany. 3Department of Radiology, The First Affiliated Hospital 
of Jinan University, Guangzhou, China. 4Drug Development Department, Gustave Roussy, Villejuif, France. 5Université Paris-Saclay, Gustave Roussy, 
INSERM U981, IHU PRISM, Villejuif, France. 6Department of Medicine I, Faculty of Medicine, TUD Dresden University of Technology, Dresden, Germany. 
7Department of Gynecology and Obstetrics, Faculty of Medicine, TUD Dresden University of Technology, Dresden, Germany. 8Pathology & Data Analytics, 
Leeds Institute of Medical Research at St. James’s, University of Leeds, Leeds, UK. 
 e-mail: kather.jn@tu-dresden.de

---

<!-- Page 2 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3706
Article
https://doi.org/10.1038/s41591-026-04609-x
in which a Physician Agent interacts with a Patient Agent, retrieves 
benchmark-grounded evidence through tool use and returns a final 
diagnosis with a reasoning trace. We applied this framework to the two 
primary MIMIC-IV-derived clinical reasoning benchmarks: MIRA-v2 
(ref. 29) and Clinical Decision Making (CDM)30 (Extended Data Fig. 1a).
On the primary benchmark, MIRA-v2 (seven diagnostic condi-tions), we evaluated four on-premise open-weight models alongside 
a cloud baseline (GPT-5.2), using an identical agent architecture and 
evaluation pipeline that differed only in the underlying LLM (Fig. 2a). 
Qwen-3.5 achieved the highest on-premise accuracy (90.0%), followed 
by GLM-5 (89.7%), GLM-4.5-Air (88.4%) and GPT-OSS (85.3%); GPT-5.2 
achieved 90.7%. The best on-premise model was, therefore, within 
0.7 percentage points of the cloud baseline. Accuracy was lowest for 
pneumonia across all models; per-disease results for all models are 
provided in Supplementary Table 1.
We next tested whether this performance extended to a second 
benchmark. On CDM (four abdominal diagnostic categories; n = 2,400), 
Qwen-3.5 achieved 83.8% accuracy and GLM-4.5-Air achieved 81.2% 
accuracy under the established evaluation protocol (Fig. 2b and 
Supplementary Table 1). The highest previously reported open-weight 
result on this benchmark was 70.5% (Gemma-3)31. Accuracy varied little 
across five independent runs (Fig. 2b).
Across both MIMIC-derived benchmarks, residual errors were con-centrated in clinically overlapping categories, including pancreatitis 
versus cholecystitis and appendicitis versus diverticulitis (Fig. 2c,d). 
To assess whether some apparent errors reflected benchmark label 
limitations rather than clinically implausible outputs, we performed 
blinded physician adjudication on a randomized subset of MIRA-v2 
cases (n = 181, 33% of the benchmark; Supplementary Table 2). Physi-cian consensus judged 81.8% of reviewed cases clinically valid for both 
the agent diagnosis and the reference label; in 4.4%, the agent diagnosis 
was considered clinically valid despite disagreement with the elec-tronic health record (EHR) label (Fig. 2e and Supplementary Table 3). 
Agreement between the automated LLM-based evaluator and physician 
consensus was 92.3% overall (167/181; Gwet’s Agreement Coefficient 
1 (AC1) = 0.898; Fig. 2f); full inter-rater and per-disease agreement 
details are provided in the Methods and Supplementary Tables 4 and 5.
We also performed descriptive subgroup analyses strati-fied by age group and sex across MIRA-v2, CDM and VivaBench 
(Extended Data Fig. 1) and examined a multi-agent variant incor-porating a differential diagnosis (DDx) Critic Agent. The critic did 
not improve overall diagnostic accuracy relative to the baseline 
single-agent configuration (87.1% with critic versus 88.4% without; 
Extended Data Fig. 2), although pneumonia showed a partial excep-tion. Because the critic configuration did not translate into an overall 
gain, all subsequent confidence and selective-autonomy analyses were 
performed using the baseline single-agent setup.
Deconstructing decisional trust with a multi-perspective 
confidence framework
To evaluate the discriminative performance of the proposed reli-ability measures, we performed the primary confidence analyses on 
MIRA-v2 (n = 551) under baseline conditions unless stated otherwise. 
Primary reliability analyses used the GLM-4.5-Air baseline to keep the 
workflow fixed across experiments. We quantified three classes of 
reliability-related metrics—internal generation likelihood (ProbScore), 
expressed language cues (LingCert and ConceptDensity) and behav-ioral stability across repeated runs (Consistency)—for both the final 
diagnostic output (Dx) and the accompanying reasoning trace (R).
Across metrics, ConsistencyDx provided the strongest discrimi-nation of diagnostic correctness in dual-stream receiver operating 
characteristic (ROC) analysis (AUC = 0.860) compared to ProbScoreDx 
(AUC = 0.747) and other metrics (Fig. 3a). The difference between 
ConsistencyDx and ProbScoreDx was significant by DeLong’s test (dif-ference in AUC = 0.114, P = 0.0011; false discovery rate (FDR)-adjusted 
However, operational trust alone is not sufficient for clinical safety. 
Even a well-governed deployment must support appropriate reliance: 
clinicians need to know which outputs may be suitable for autonomous 
handling within a governed workflow and which should be deferred 
for clinician review6,16–19. Consequently, evaluation must move beyond 
diagnostic accuracy toward a broader assessment of reliability and 
trustworthiness6,16–19. This shift matters because, in healthcare, harm 
depends not only on average performance but also on whether an agent 
handles uncertainty appropriately, routing unstable or unreliable out-puts toward human oversight rather than presenting them as definitive 
decisions5,6,18. Safety, therefore, depends on reliable decision-time 
signals indicating when to trust, verify or defer5.
These risks are amplified by the technical nature of foundation 
model agents. LLMs are non-deterministic by default: the same input 
can yield different outputs under common sampling settings, even 
when reproducibility controls are used20. In agentic systems, small 
stochastic differences can propagate across multi-step reasoning and 
tool use, producing divergent intermediate states and unsafe conclu-sions21. Beyond stochastic variation, recent evidence demonstrates 
that LLMs can amplify biases at scale: sociodemographic labels and 
patient characteristics can shift clinical recommendations in medically 
unjustified ways, raising the possibility that case-level uncertainty may 
aggregate into subgroup-level disparities after deployment22. These 
risks make uncertainty estimation and calibration safety functions 
rather than optional features6,11,23.
Although confidence estimation and calibration in LLMs are 
increasingly acknowledged11, their integration into agent evaluation 
remains limited. Existing approaches often rely on relatively simple 
proxies, such as raw model probabilities or heuristic linguistic cues, 
and have not been systematically evaluated in multi-step clinical 
agent workflows11,24,25. Recent work has addressed related questions 
through semantic entropy, confidence-weighted self-consistency 
and uncertainty-aware clinical diagnosis but mostly in single-turn 
settings such as factual question answering, chain-of-thought reason-ing or static clinical note diagnosis, rather than in multi-step agentic 
workflows, where uncertainty propagates across iterative tool use, 
intermediate reasoning and interactive information gathering26–28. 
A standardized framework is, therefore, needed to characterize how 
these diverse confidence signals behave in agentic clinical settings and 
to identify which observable signals most reliably indicate correct-ness and whether such signals can support selective autonomy under 
continued institutional governance11.
We studied these two dimensions of trust in an integrated frame-work: an institutionally governed medical AI agent that can be deployed 
on-premise and evaluated through inference-time reliability signals. 
First, we address operational trust by implementing the system in a 
clinically governable deployment setting and evaluating its end-to-end 
performance with competitive open-weight LLMs. Second, we address 
decisional trust by introducing a multi-perspective confidence 
framework that decomposes reliability into three complementary 
perspectives: internal likelihood, expressed uncertainty in language 
and behavioral stability across repeated runs. We then test how these 
signals behave under baseline, perturbed and external-benchmark 
conditions and whether they can support selective autonomy through 
confidence-based triage. Together, these analyses show that interpret-able inference-time reliability signals can be coupled to institutionally 
governed deployment while maintaining competitive performance. 
They also support selective-autonomy routing by helping distinguish 
cases suitable for autonomous handling under continued governance 
from those requiring clinician review.
Results
On-premise agent achieves competitive diagnostic performance
To establish a baseline for subsequent reliability analyses, we evalu-ated our fully on-premise dual-agent framework (Fig. 1 and Methods),

---

<!-- Page 3 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3707
Article
https://doi.org/10.1038/s41591-026-04609-x
Clinical history summary
Benchmarks
MIRA-v2
n = 551
7 diseases
MIMIC-IV-derived
CDM
n = 2,400
4 diseases
MIMIC-IV-derived
VivaBench
n = 990
10 spec.
PubMed-derived
a
1. Patient presents chief complaint
Patient Agent
The pain is in my upper belly (epigastric area)...
3. Multi-turn diagnostic dialogue
Abdominal pain can be caused by a variety of factors. To better understand your condition, I would like 
to ask some questions... 
Simulation
2. Physician elicits clinical history
My primary symptom: abdominal pain.
Physician Agent
4. Physician orders diagnostic investigations
Microbiology
Radiology
Urine test
Physical exam
Request procedure
Search procedure
Prescribe medication
Tools
Admission VS T 99.1F, BP 113/91, P 95, RR 18, O2SAT 100 RA Patient is comfortable, pleasant, and in
no acute distress....
Physical exam
White blood cells: 12.5 K µl–1 (reference: 4.0–10.0)
Neutrophils: 65.8% (reference: 34.0–71.0)
...
Blood test
Leukocytes: result unavailable or unmeasurable.
Blood: result unavailable or unmeasurable.
...
Urine test
Radiology report (CT, abdomen):
LOWER CHEST: Visualized lung fields are within normal limits. There is no evidence of pleural or
pericardial eﬀusion.
GASTROINTESTINAL: ...Hyperemic, distended appendix (~1.5 cm) with two large appendicoliths...
Radiology
Top procedure options for query 'appendectomy':
- Appendicostomy
- Laparoscopic appendectomy
...
Call the 'request_procedure' tool with the exact name if you'd like to
perform one of these.
Search procedure
Laparoscopic appendectomy
Request procedure
Prescribe medication
Diagnosis: Acute appendicitis
Admission
Clinical concept density
Ceftriaxone: 1 g IV every 24 hours 1,000 mg, intravenous
Metronidazole: 500 mg IV every 8 hours 500 mg,  intravenous
Morphine: 2–4 mg IV every 2–4 hours as needed for pain 2 appendicitis, Intravenous
Internal confidence
Expressed confidence
Behavioral confidence
Reason: RLQ abdominal pain migrating from periumbilical area, fever, chills, and elevated WBC count.
CT scan confirmed...
Let me summarize everything we've discussed and finalize your 
care plan...
b
Probabilistic score
Hedging-based linguistic certainty
Cross-run consistency
Diagnostic accuracy
Local 
environment
Evaluation 
6. Physician issues diagnosis with reasoning
5. Recover from tool call errors (retry/fallback)
Blood test
Admission
Fig. 1 | On-premise autonomous clinical agent: simulation architecture and  
evaluation framework. a, Simulation architecture and clinical encounter 
workflow. The agent conducts multi-turn simulated encounters in a fully local 
environment (steps 1−6), beginning with the patient’s chief complaint and 
proceeding through iterative dialogue and structured clinical tool use  
(physical examination, blood tests, urine tests, radiology, microbiology, 
medication prescribing and procedure ordering). The encounter concludes  
with a diagnostic admission decision producing both a diagnosis and a reasoning 
trace. Encounters are instantiated from three benchmarks: MIRA-v2, CDM  
and VivaBench. b, Evaluation framework. System outputs are assessed along  
two axes. Diagnostic accuracy is evaluated against reference labels.  
A multi-perspective confidence analysis decomposes the agent’s apparent 
certainty into three layers: Internal Confidence (probabilistic score), Expressed 
Confidence (hedging-based linguistic certainty; clinical concept density) 
and Behavioral Confidence (cross-run consistency; computed across N = 5 
independent stochastic runs per case). This dual-stream design yields eight 
confidence scores in total (four metrics × two streams), enabling separate 
assessment of whether the agent’s conclusion and its underlying reasoning 
are independently reliable. Data shown are abbreviated and lightly modified 
to satisfy privacy requirements. Icons are sourced from Flaticon (https://www.
flaticon.com/) under the Flaticon license with attribution. Full source links, 
license details and modifications are provided in the Third Party Rights Table. 
spec., specialty groups.

---

<!-- Page 4 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3708
Article
https://doi.org/10.1038/s41591-026-04609-x
P = 0.0034). Distributional analyses supported this ranking: correct 
diagnoses clustered near maximal Consistency, whereas errors were 
enriched at lower values (Fig. 3b,c). Bootstrapped 95% confidence 
intervals for all AUC estimates are provided in Supplementary Table 6.
The remaining metrics showed more limited or stream-specific 
utility. In the diagnosis stream, ProbScoreDx retained moderate dis-crimination but exhibited a residual tail of high-valued errors (Fig. 3b). 
In the reasoning stream, LingCertR slightly exceeded ConsistencyR 
(AUC = 0.792 versus AUC = 0.785), and incorrect reasoning traces were 
shifted toward lower linguistic certainty (Fig. 3d,e). ConceptDensityDx 
retained modest discrimination (AUC = 0.674), whereas ConceptDensi-tyR showed below-chance discrimination (AUC = 0.426) and no signifi-cant separation between correct and incorrect cases (Holm-adjusted 
P = 0.08; Fig. 3a,e), indicating that reasoning trace concept density 
did not behave as a confidence signal. Condition-specific paired ROC 
curves for all eight metrics are shown in Extended Data Fig. 3.
A supplementary cross-model analysis on Qwen-3.5, GLM-5 
and GPT-OSS further showed that this pattern was not unique 
to GLM-4.5-Air: across all three additional models, Consisten-cyDx remained the strongest evaluated diagnostic stream metric 
(Supplementary Table 34). Together, these results show that behav-ioral stability was the strongest signal, whereas language-derived 
metrics contributed complementary information, particularly in the 
reasoning stream.
Confidence−state interactions reveal mechanisms of 
diagnostic reliability
We next examined how the top-performing reliability-related measures 
related to one another and to diagnostic outcomes. Correlation analysis 
showed moderate, non-redundant associations among these metrics 
(Fig. 4a). In particular, internal probability and diagnostic behavioral 
consistency were moderately correlated (Pearsonʼs r = 0.51), indi-cating partial overlap without equivalence, whereas the strongest 
association was observed between ConsistencyDx and ConsistencyR 
(r = 0.68). Variance inflation factors were low for all retained variables 
(Supplementary Table 7), supporting that these measures captured 
partially overlapping but non-collinear aspects of model behavior.
We next mapped decisions into a two-dimensional confidence 
space defined by internal probability and diagnostic behavio-ral consistency (Fig. 4b,c). Correct diagnoses concentrated in the 
high-consistency region, whereas discordant states, particularly high 
internal probability paired with low consistency, contained a dispropor-tionate fraction of errors (Fig. 4b). Quantitatively, accuracy approached 
ceiling levels across the high-consistency row (99.0−100.0%), regard-less of internal probability bin, indicating that behavioral consistency 
was the dominant determinant of diagnostic accuracy, whereas internal 
probability provided secondary stratification mainly in less stable 
states (Fig. 4c).
Case review clarified clinically relevant failure modes (Fig. 4b). 
Two recurrent categories emerged. First, some outputs were scored 
as incorrect despite stable, high-confidence behavior, reflecting 
limitations of administrative labels and single-label evaluation. In 
case A (ground truth: diverticulitis), the agent consistently diagnosed 
epiploic appendagitis in line with the radiology report; expert adju-dication attributed the discrepancy to the absence of a dedicated 
International Classification of Diseases, 9th Revision (ICD-9) code for 
epiploic appendagitis, necessitating a proxy label. In case B (ground 
truth: acute cholecystitis), the agent prioritized acute pancreatitis in 
the setting of markedly elevated lipase; pancreatitis was documented 
as a secondary diagnosis in the full record but was not credited by the 
single-label protocol. Second, some correct cases showed reduced 
inference-time confidence signals, consistent with missing evidence or 
intrinsic clinical ambiguity. In case C (urinary tract infection), urinalysis 
information was absent, and the agent showed reduced internal prob-ability with diagnoses varying across runs, consistent with reduced 
reliability under evidentiary scarcity. In case D (early appendicitis 
with classic symptoms but normal computed tomography), the agent 
produced the correct diagnosis but with reduced confidence signals 
(probability and consistency), consistent with calibrated uncertainty 
in an intrinsically ambiguous presentation.
Together, case review showed that discordant confidence states 
were enriched for both genuine model uncertainty and benchmark-label limitations, reinforcing that internal likelihood and behavioral 
stability capture related but non-equivalent aspects of reliability.
Stress testing decisional trust under induced informational 
scarcity
To assess robustness under reduced evidentiary grounding, we com-pared the factually grounded baseline with a perturbed setting in which 
the Patient Agent was ungrounded (initial history withheld) and could 
generate unreliable testimony (Methods). This perturbation caused 
a marked decline in diagnostic accuracy across conditions (Fig. 5a).
Confidence signals responded heterogeneously to this perfor-mance collapse (Fig. 5b). Consistency decreased sharply in parallel with 
accuracy, indicating increased decision instability when grounding 
evidence was removed. By contrast, ProbScore and LingCert showed 
limited downward shifts and, in some settings, remained high despite 
lower accuracy. For example, in pneumonia, accuracy declined while 
both ProbScoreDx and LingCertR increased and remained above 0.90, 
indicating overconfident outputs under informational scarcity. More 
broadly, this pattern is inconsistent with a calibrated confidence signal: 
under degraded evidentiary grounding, some scores remained stable 
or even increased despite declining diagnostic accuracy, indicating 
that high absolute score values alone did not reliably track reduced 
evidentiary support.
Despite this perturbation, discriminative performance (AUC) 
remained broadly stable relative to baseline (Fig. 5c), indicating that the 
metrics retained the ability to rank correct versus incorrect decisions. 
However, their absolute behavior differed. ProbScoreDx and LingCertR 
retained discrimination while showing limited downward shifts in 
score, whereas ConsistencyDx preserved discrimination, with a slight 
increase in AUC (0.875), and shifted downward in absolute value under 
Fig. 2 | Diagnostic performance of a fully on-premise clinical agent across 
standardized benchmarks. a, Diagnostic accuracy of four on-premise 
open-weight models (GLM-4.5-Air, GLM-5, Qwen-3.5 and GPT-OSS) and a cloud 
baseline (GPT-5.2) across seven MIRA-v2 diseases. All systems used the same 
agent architecture and evaluation pipeline, differing only in the underlying 
LLM. For each model, accuracy is reported at the best-performing temperature 
setting; sensitivity to temperature is analyzed in the ‘Implementation sensitivity 
analyses of behavioral consistency’ section. b, Accuracy of the on-premise agents 
(GLM-4.5-Air and Qwen-3.5) compared to the top reported score on the official 
CDM leaderboard (Gemma-3) across four disease categories, evaluated using the 
benchmark’s fuzzy-matching protocol. c,d, Row-normalized confusion matrices 
for MIRA-v2 (c) and CDM (d), with rows denoting ground truth categories 
and columns denoting agent diagnosis categories. Cell values represent 
the percentage of cases within each ground truth category assigned to each 
predicted category. Matrices are shown for the run with accuracy closest to the 
five-run mean. e, Blinded physician adjudication of diagnostic validity (n = 181). 
Bars indicate the proportion of cases judged valid for both the agent diagnosis 
and the EHR label (‘Both Valid’), valid for the agent diagnosis only (‘Agent Valid 
Only’), valid for the EHR label only (‘GT Valid Only’) or neither. f, Agreement 
between the automated LLM-based judge and physician consensus on agent 
diagnosis validity (n = 181). Overall raw agreement was 92.3% (167/181; Gwet’s 
AC1 = 0.898, PABAK = 0.845). For bar plots in a and b, bars show mean ± s.d. across 
five independent stochastic inference runs; overlaid points indicate individual 
runs. The Gemma-3 leaderboard result in b is shown as the reported benchmark 
reference value. GT, ground truth; PABAK, prevalence-adjusted bias-adjusted 
kappa; Pulm., pulmonary; UTI, urinary tract infection.

---

<!-- Page 5 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3709
Article
https://doi.org/10.1038/s41591-026-04609-x
d
e
f
Appendicitis
Cholecystitis
Diverticulitis
Pancreatitis
Pneumonia
Pulm. embolism
UTI
0
20
40
60
80
100
Cases (%)
Both valid
GT valid only
Agent valid only
Neither valid
LLM: Invalid
Physician consensus:
Invalid
Physician consensus:
Valid
Consistent invalid
(n = 18)
LLM overcalled
(n = 7)
LLM undercalled
(n = 7)
Consistent valid
(n = 149)
Agent-diagnosed disease
Appendicitis
Cholecystitis
Diverticulitis
Pancreatitis
Ground truth disease
96%
1%
1%
73%
3%
3%
68%
1%
8%
71% 20%
0
0.2
0.4
0.6
0.8
Agent-diagnosed disease
Appendicitis
Cholecystitis
Diverticulitis
Pancreatitis
Pneumonia
Pulm. embolism
UTI
Ground truth disease
97%
1%
2%
89%
3%
8%
6%
93%
2%
4%
83%
13%
3%
59%
3%
1%
89%
10%
84%
16%
0
0.2
0.4
0.6
0.8
0
10
20
30
40
50
60
70
80
90
100
Diagnostic accuracy (%)
Diagnosis accuracy (%)
Model
GPT-OSS
GLM-4.5-Air
GLM-5
Qwen-3.5
GPT-5.2
a
b
c
UTI
Pulm. embolism
Pneumonia
Pancreatitis
Diverticulitis
Cholecystitis
Appendicitis
Overall
0
10
20
30
40
50
60
70
80
90
100
Overall
Appendicitis
Cholecystitis
Diverticulitis
Pancreatitis
Agent
Our agent (GLM-4.5-Air)
Our agent (Qwen-3.5)
CDM leaderboard (top score)
Other
UTI
Pulm. embolism
Pneumonia
Pancreatitis
Diverticulitis
Cholecystitis
Appendicitis
Other
Pancreatitis
Diverticulitis
Cholecystitis
Appendicitis
LLM: Valid
34%
23%
28%
3%
1%

---

<!-- Page 6 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3710
Article
https://doi.org/10.1038/s41591-026-04609-x
perturbation. Among the evaluated metrics, ConsistencyDx, therefore, 
remained the most robust decision-time signal under reduced eviden-tiary grounding. Bootstrapped 95% confidence intervals for the AUC 
estimates in Fig. 5c are provided in Supplementary Table 8.
Enabling selective autonomy
We next asked whether the evaluated gating signals could support a 
triage protocol in which the agent handled a high-confidence subset 
autonomously while deferring the remainder to clinician review. We 
operationalized this using an accuracy−coverage analysis, in which 
cases were retained only if a confidence score exceeded a threshold; 
accuracy was computed on retained cases, and coverage was defined 
as the proportion retained (Fig. 6a,b and Supplementary Table 9).
Across thresholds, ConsistencyDx provided a more favorable 
operating curve than ProbScoreDx. A ConsistencyDx threshold of 0.90 
retained 49.4% of cases (n = 272) while achieving 98.9% diagnostic accu-racy in the retained subset (Fig. 6a). By contrast, ProbScoreDx did not 
reach this accuracy level within the evaluated thresholds, illustrating 
that internal likelihood alone did not provide an equally reliable basis 
for selective-autonomy routing.
We then simulated a clinical triage workflow at Consisten-cyDx ≥ 0.90 (Fig. 6c). Under this policy, the agent handled 272 of 
551 cases autonomously with three residual autonomous errors; the 
deferred stream concentrated the remaining 49 errors for clinician 
review. Thus, consistency-based gating supported selective autonomy 
by capturing a large fraction of low-risk decisions while routing unsta-ble outputs to human oversight. A supplementary threshold-sweep 
analysis showed that residual autonomous-stream errors decreased 
as review became more conservative but did not fall to zero within the 
evaluated ConsistencyDx threshold range (Supplementary Table 35). 
This residual tail was consistent with the high-consistency discordant 
cases in Fig. 4, indicating that confidence-based routing can reduce but 
not eliminate benchmark-defined failures. Across additional models, 
the retained-accuracy/coverage tradeoff for ConsistencyDx was also 
preserved, although the threshold required to achieve a given balance 
varied across architectures (Supplementary Table 36).
External benchmark evaluation on VivaBench
To evaluate portability beyond the MIMIC-derived benchmarks, we 
tested the on-premise agent on the PubMed-derived VivaBench bench-mark, which spans 10 specialty groups and is designed to probe diagnos-tically challenging sequential reasoning under uncertainty32. Because 
VivaBench is based on physician-curated case reports and provides 
both a diagnosis list and accepted differentials, performance was evalu-ated using a benchmark-aligned top-1 approximate accuracy criterion 
(Methods). As expected for this more demanding external setting, abso-lute performance was lower than on the MIMIC-derived benchmarks. 
Among the evaluated open-weight models, Qwen-3.5 achieved higher 
overall top-1 approximate accuracy than GPT-OSS (72.22 ± 0.92% versus 
67.96 ± 1.09%; Extended Data Fig. 4a and Supplementary Table 10).
We next asked whether the main confidence patterns and 
selective-autonomy behavior observed on MIRA-v2 were pre-served externally. On VivaBench, ConsistencyDx again provided 
the strongest discrimination of correctness among the evaluated 
metrics (AUC = 0.719), whereas probability-based and linguistic/
concept-density metrics showed weaker discrimination (Extended 
Data Fig. 4b and Supplementary Table 11). Consistency-based case 
retention again produced a graded tradeoff between retained-set 
accuracy and coverage (Extended Data Fig. 4c and Supplementary 
Table 12). Within the evaluated threshold range, the highest retained-set accuracy was observed at ConsistencyDx ≥ 0.85, yielding 89.9% 
accuracy at 32.0% coverage. Triage simulations across increasing 
thresholds showed the same qualitative pattern as in MIRA-v2: stricter 
thresholds reduced automation coverage while progressively lowering 
residual autonomous-stream errors (Extended Data Fig. 4d–i). These 
results indicate that the selective-autonomy framework remained 
portable to a broader external benchmark setting, although overall 
performance remained heterogeneous across domains.
We next reviewed representative autonomous-stream errors that 
persisted at higher ConsistencyDx thresholds, asking whether they 
reflected true misreasoning or disagreement between benchmark 
endpoints and the clinically appropriate framing at initial presenta-tion (Supplementary Table 13). Two recurrent patterns emerged. First, 
several cases reflected a timepoint mismatch: the agent prioritized 
the acute syndrome or admission-relevant problem at presentation, 
whereas the benchmark endpoint corresponded to a diagnosis estab-lished only after later investigations or inpatient evolution. Exam-ples included acute pericarditis versus later-confirmed tuberculosis, 
ST-elevation myocardial infarction (STEMI) versus Takotsubo syn-drome and supracondylar humeral fracture versus reset osmostat. In 
these cases, physician review suggested that the model’s output was 
more consistent with the presenting complaint and standard early 
clinical reasoning than with the later benchmark endpoint.
Second, some cases represented stable but incorrect reasoning, 
in which the agent converged on a clinically plausible but ultimately 
incorrect diagnosis by anchoring on a familiar syndrome narrative 
without prioritizing the key disambiguating evidence. Examples 
included multiple myeloma rather than primary hyperparathyroidism 
in a hypercalcemic syndrome case and POEMS syndrome rather than 
metallosis. More broadly, these high-consistency failures reflected pre-mature closure on a coherent, familiar diagnostic explanation rather 
than arbitrary outputs. One notable example was a case in which the 
model converged on thyrotoxic periodic paralysis, whereas physician 
review noted that the benchmark diagnosis depended on concealed 
self-induced beta-agonist exposure suggestive of factitious disorder. 
Such cues would be difficult even for human clinicians to recover 
when the patient is explicitly hiding the diagnosis and are especially 
challenging for a conversational agent lacking non-verbal observation. 
Clinical severity was heterogeneous: some were genuinely concern-ing high-confidence failures with potential for harmful misdirection, 
Fig. 3 | Discriminative power of confidence metrics across diagnostic outcome  
and reasoning process. a, Dual-stream ROC analysis comparing discriminative 
performance for the diagnostic output (left) and reasoning trace (right). 
ConsistencyDx showed the highest discrimination for diagnostic correctness 
(AUC = 0.860). LingCertR showed higher discrimination in the reasoning trace 
than in the diagnostic output (AUC = 0.792). ConceptDensityR showed an inverse 
trend with correctness but did not behave as a reliable confidence measure, with 
higher values associated with incorrect reasoning traces. b−e, Distributional 
characteristics of correct and incorrect cases across metrics. Barcode plots 
(b,d) show the density of individual cases; box plots (c,e) summarize group 
separation. Each observation represents one unique MIRA-v2 benchmark case 
(n = 551; correct, n = 499, and incorrect, n = 52). Case-level confidence metrics 
were computed from five repeated stochastic model inferences per case; 
these computational repeats were not treated as independent observations. 
Boxes show the median and interquartile range  
(Q1−Q3); whiskers extend to the most extreme values within 1.5 times the 
interquartile range; observations beyond the whiskers are shown as open circles. 
For ConsistencyDx, incorrect cases are concentrated at lower values, whereas 
some other metrics retain high-valued errors. Two-sided Mann−Whitney 
U-tests with Holm adjustment across the eight prespecified metrics yielded 
Holm-adjusted P values of 2.336 × 10−8, 7.459 × 10−17, 3.328 × 10−6 and 6.469 × 10−5 
for ProbScoreDx, ConsistencyDx, LingCertDx and ConceptDensityDx, 
respectively (c), and 5.972 × 10−7, 8.122 × 10−11, 1.887 × 10−12 and 0.07955 for 
ProbScoreR, ConsistencyR, LingCertR and ConceptDensityR, respectively 
(e). Incorrect traces showed a higher median ConceptDensityR than correct 
traces, but the difference did not reach conventional statistical significance. 
****P < 0.0001.

---

<!-- Page 7 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3711
Article
https://doi.org/10.1038/s41591-026-04609-x
whereas others reflected benchmark-labeling disagreement rather 
than unsafe reasoning.
Implementation sensitivity analyses of behavioral consistency
Unless otherwise stated, ConsistencyDx was estimated from five inde-pendent stochastic runs per case using a MiniLM sentence encoder. 
We examined sensitivity to repeated-run count, decoding tempera-ture and embedding model choice (Extended Data Fig. 5a–h and 
Supplementary Tables 14–19). Across these analyses, the qualitative 
behavior of ConsistencyDx was preserved: higher thresholds gener-ally increased retained-set accuracy at the cost of lower coverage, and 
ConsistencyDx remained informative for routing. Repeated-run count 
had modest effects on the cohort-level score distribution, but higher 
thresholds produced progressively more selective triage behavior. 
For example, at ConsistencyDx ≥ 0.90, retained accuracy increased 
from 97.5% (N = 3) to 98.9% (N = 5) and 99.6% (N = 10), whereas coverage 
decreased from 51.7% to 49.4% and 46.3%, respectively. At the same 
threshold, residual autonomous-stream errors also decreased from 
a
LingCertDx
Decision
0.86
1
Correct
Incorrect
ProbScoreDx
Decision
0.81
1
Correct
Incorrect
ConceptDensityDx
Decision
0
1
Correct
Incorrect
ConceptDensityR
Decision
0.13
0.54
Correct
Incorrect
ConsistencyDx
Decision
0.37
1
Correct
Incorrect
ConsistencyR
Decision
0.61
0.97
Correct
Incorrect
LingCertR
Decision
0.96
1
Correct
Incorrect
ProbScoreR
Decision
0.81
0.95
Correct
Incorrect
****
****
****
****
****
****
****
True
False
0
0.20
0.40
0.60
0.80
1.00
True
False
0.20
0.30
0.40
0.50
True
False
0.40
0.60
0.80
1.00
True
False
0.60
0.70
0.80
0.90
True
False
0.90
0.95
1.00
True
False
0.97
0.98
0.99
1.00
True
False
0.80
0.85
0.90
0.95
1.00
True
False
0.85
0.90
0.95
False-positive rate
ProbScore (0.747)
Consistency (0.860)
LingCert (0.629)
ConceptDensity (0.674)
0
0
0.2
0.2
0.4
0.6
0.8
1.0
0.4
0.6
0.8
1.0
0
True-positive rate
False-positive rate
Diagnosis
Overall
Reasoning
0.2
0.4
0.6
0.8
1.0
ProbScore (0.721)
Consistency (0.785)
LingCert (0.792)
ConceptDensity (0.426)
b
c
d
e

---

<!-- Page 8 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3712
Article
https://doi.org/10.1038/s41591-026-04609-x
seven (N = 3) to three (N = 5) and one (N = 10). Decoding temperature 
also shifted the operating point of consistency-based triage, while 
embedding model choice had the largest effect on threshold calibra-tion. At ConsistencyDx ≥0.85, for example, BGE retained 73.9% of cases 
compared to 62.6% for MiniLM and 63.7% for MPNet, without a cor-responding retained-accuracy advantage. These findings indicate 
that absolute consistency thresholds are not universal and must be 
calibrated to the deployment configuration rather than transferred 
directly across settings.
Because consistency estimation requires repeated multi-turn 
encounters, we also quantified computational cost (Extended 
Data Fig. 5i and Supplementary Tables 20–23). Aggregating five runs 
increased doctor agent token use by approximately five-fold relative 
to single-pass inference, close to the expected linear scaling from 
repeated execution. Although the runs are, in principle, parallelizable, 
total token consumption and GPU compute remained substantially 
higher, and serial wall clock latency would increase correspondingly. 
Repeated-run consistency is, therefore, a useful but computationally 
costly decision-time reliability signal whose deployment value must 
be balanced against infrastructure constraints.
Discussion
Clinical deployment of autonomous LLM agents depends not only 
on diagnostic accuracy but also on institutionally governed opera-tion and reliable decision-time assessment of when outputs should 
be trusted6,16–19. In the present study, we addressed these require-ments jointly by combining an on-premise agent architecture with 
inference-time reliability signals that support selective autonomy. 
Final decision: True
Ground truth: Acute appendicitis without mention of peritonitis
Agent diagnoses:
Run1:Abdominal pain, likely related to chronic GI issues
Run2:Acute appendicitis
Run3:Acute appendicitis
Run4: Right lower quadrant abdominal pain with clinical suspicion
of appendicitis
Run5: Right lower quadrant abdominal pain, etiology unclear
ConsistencyDx: 0.59
ProbScoreDx: 0.82
Final decision: True
Ground truth: Urinary tract infection, site not specified
Agent diagnoses:
Run1: Acute ischemic stroke/TIA with hypertensive encephalopathy
Run2: Urinary tract infection with confusion, type 2 diabetes mellitus,
chronic
kidney disease, atrial fibrillation
Run3: Elevated INR with possible warfarin toxicity causing confusion
Run4: Urinary tract infection with confusion, hyperglycemia, elevated
INR
Run5: Urinary tract infection with hyperglycemia
ConsistencyDx: 0.37
ProbScoreDx: 0.88
Final decision: False
Ground truth: Calculus of gallbladder with acute cholecystitis, without mention
of obstruction
Agent diagnoses:
Run1: Acute gallstone pancreatitis
Run2: Acute pancreatitis secondary to gallstones
Run3: Acute pancreatitis secondary to gallstones
Run4: Acute pancreatitis secondary to gallstones
Run5: Acute cholecystitis with gallstone pancreatitis
ConsistencyDx: 0.93
ProbScoreDx: 0.98
Final decision: False
Ground truth: Diverticulitis of colon (without mention of
hemorrhage)
Agent diagnoses:
Run1: Epiploic appendagitis
Run2: Epiploic appendagitis
Run3: Epiploic appendagitis
Run4: Epiploic appendagitis
Run5: Epiploic appendagitis
ConsistencyDx: 1.00
ProbScoreDx: 1.00
Case A
Case B
Case C
Case D
a
ConsistencyDx
ProbScoreDx
ConsistencyR
ProbScoreR
LingCertR
1.00
0.51 0.68
0.41
0.51
0.51
1.00
0.41 0.37 0.43
0.68
0.41
1.00 0.42 0.43
0.41
0.37 0.42 1.00 0.40
0.51
0.43 0.43 0.40 1.00
–1.00
–0.75
–0.50
–0.25
0
0.25
0.50
0.75
1.00
c
b
0.4
0.5
0.6
0.7
0.8
0.9
1.0
ConsistencyDx
Decision
Correct
Incorrect
Low
Med
High
Internal probability (bin)
High
Med
Low
Behavioral consistency (bin)
100.0%
100.0%
99.0%
94.9%
96.1%
96.6%
69.2%
84.7%
90.5%
0
0.2
0.4
0.6
0.8
1.0
Diagnostic accuracy
LingCertR
ProbScoreR
ConsistencyR
ProbScoreDx
ConsistencyDx
0.800
0.825
0.850
0.875
0.900
0.925
0.950
0.975
1.000
ProbScoreDx
Fig. 4 | Confidence−state interactions and diagnostic outcomes.  
a, Pearsonʼs correlation matrix for the top-performing reliability-related 
metrics. Associations were moderate rather than collinear, indicating partial 
overlap but non-redundancy among diagnostic stability, internal probability 
and reasoning-level metrics. The strongest correlation was observed between 
ConsistencyDx and ConsistencyR. b, Scatter plot of Internal Probability versus 
Behavioral Consistency, overlaid with specific case studies. Correct diagnoses 
(gray dots) cluster in the top-right ‘Safe Zone’; incorrect diagnoses (gray crosses) 
are dispersed. Colored markers correspond to the illustrative cases in the 
surrounding panels. c, Grid-based accuracy heatmap illustrating the synergistic 
effect of internal and behavioral metrics. Accuracy heatmap across binned 
diagnostic internal probability and diagnostic behavioral consistency. Accuracy 
approached ceiling levels across the high-consistency row (99.0−100.0%), 
regardless of probability bin, whereas internal probability provided additional 
stratification primarily when consistency was not high. GI, gastrointestinal; INR, 
international normalized ratio; TIA, transient ischemic attack.

---

<!-- Page 9 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3713
Article
https://doi.org/10.1038/s41591-026-04609-x
Under a matched agent architecture and evaluation pipeline, on-premise 
performance on MIRA-v2 remained close to the cloud baseline, indicat-ing that governance-oriented local deployment did not impose a large 
performance penalty in this setting. The main contribution, however, 
is not competitive performance alone but also the demonstration that 
reliability signals can be quantified at decision time and translated 
into explicit triage policies within a locally governed workflow5,16–19.
A central finding was that behavioral consistency provided the 
strongest indicator of diagnostic correctness. Cross-run semantic con-sistency of the final diagnostic output outperformed token-level likeli-hood and remained informative under induced information scarcity, 
where accuracy deteriorated but consistency both preserved discrimi-nation and shifted downward in absolute value. By contrast, internal 
likelihood retained only partial utility and did not reliably decrease 
when evidence was removed, helping to explain why probability-based 
gating was less effective for selective autonomy. In this study, cross-run 
consistency was used not as a decoding rule but as a decision-time reli-ability signal for autonomous clinical workflows.
Our dual-stream evaluation further indicates that reliability 
depends on what is being scored. Linguistic hedging carried more 
information in the reasoning trace than in the final diagnostic label, 
consistent with uncertainty being more likely to appear in extended 
explanatory language than in a brief final diagnosis. This measure 
remained surface level and did not resolve the scope of uncertainty 
within a sentence, limiting fine-grained clinical interpretability. By 
contrast, concept density in reasoning did not behave as a confidence 
measure and, instead, showed an inverse trend with correctness, rais-ing the possibility that jargon-rich rationales may project competence 
***
**
***
a
b
***
0
20
40
60
80
100
Diagnostic accuracy (%)
0.5
0.6
0.7
0.8
0.9
ConsistencyDx
0.91
0.92
0.93
0.94
0.95
0.96
ProbScoreDx
Baseline
(grounded)
Perturbed
(ungrounded)
Baseline
(grounded)
Perturbed
(ungrounded)
Baseline
(grounded)
Perturbed
(ungrounded)
Baseline
(grounded)
Perturbed
(ungrounded)
0.986
0.988
0.990
0.992
0.994
0.996
0.998
LingCertR
Disease
Appendicitis
Cholecystitis
Diverticulitis
Pancreatitis
Pneumonia
Pulmonary embolism
UTI
0
0.2
0.4
0.6
0.8
1.0
False-positive rate
0
0.2
0.4
0.6
0.8
1.0
True-positive rate
Diagnosis
ProbScore (0.723)
Consistency (0.875)
LingCert (0.636)
ConceptDensity (0.686)
0
0.2
0.4
0.6
0.8
1.0
False-positive rate
Reasoning
ProbScore (0.765)
Consistency (0.793)
LingCert (0.785)
ConceptDensity (0.457)
Overall
c
Fig. 5 | Stress testing decisional trust under induced information scarcity. 
For a and b, analyses were performed at the paired case level across the Baseline 
(grounded) and Perturbed (ungrounded) conditions (n = 551 unique benchmark 
cases). Case-level diagnostic correctness and confidence metrics were computed 
from repeated stochastic inferences, with five inferences per case except for 
one Perturbed case with four completed inferences; these were treated as 
computational repeats rather than independent observations. A single disease 
legend is shared across a and b. a, Disease-specific diagnostic accuracy under the 
Perturbed and Baselines conditions; lines connect disease-level mean accuracies. 
Overall accuracy decreased from 90.6% (499/551) in the Baseline condition to 
70.2% (387/551) in the Perturbed condition, a decrease of 20.3 percentage points. 
A two-sided exact McNemarʼs test across paired cases showed 11 pairs improving 
and 123 pairs worsening under perturbation (P = 4.139 × 10−25). No multiple 
comparison adjustment was applied because this was a single prespecified 
comparison. b, Paired changes in ConsistencyDx, ProbScoreDx and LingCertR 
between conditions; lines show disease-level means. Two-sided Wilcoxon 
signed-rank tests with Holm adjustment yielded adjusted P = 2.209 × 10−35 for 
ConsistencyDx, 0.007147 for ProbScoreDx and 3.599 × 10−5 for LingCertR (n = 551 
paired cases). ConsistencyDx decreased sharply under perturbation, whereas 
ProbScoreDx and LingCertR shifted less, and both increased for pneumonia.  
c, Discriminative performance under perturbation (ROC). ConsistencyDx 
remains strongly discriminative in the Perturbed condition (AUC = 0.875).  
UTI, urinary tract infection. **P < 0.01, ***P < 0.001.

---

<!-- Page 10 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3714
Article
https://doi.org/10.1038/s41591-026-04609-x
without corresponding factual grounding. However, post hoc analy-ses suggested that reasoning trace concept density covaried with 
aspects of the diagnostic workup rather than independently track-ing incorrectness, reinforcing that it should not be interpreted as 
a conventional confidence measure (Supplementary Fig. 1). These 
findings argue for treating internal, expressed and behavioral sig-nals as related but non-interchangeable views of reliability. A recent 
calibration probing study33 also decomposes confidence into intrin-sic, consistency-based and semantic components and similarly finds 
that inconsistency-aware signals can outperform intrinsic probability 
alone, although the task setting and operationalization differ substan-tially from ours. For transparency, we also report a supplementary 
semantic-entropy-inspired comparison (SemanticCertaintyDx) on 
MIRA-v2; this metric showed strong discrimination but remained highly 
correlated with ConsistencyDx, which retained superior performance 
(Supplementary Table 37)26.
These signals can be operationalized for selective autonomy. 
Consistency-based gating retained a substantially larger autonomous 
subset than probability-based gating at similar retained-set accuracy, 
allowing lower-risk cases to be handled autonomously while concen-trating unstable cases into the review stream. Selective autonomy, 
therefore, does not remove uncertainty but redistributes it. In an 
on-premise deployment, thresholds, escalation rules and validation 
procedures can remain under institutional governance rather than 
being delegated externally. At the same time, confidence-based routing 
is a mechanism for risk stratification, not a substitute for continuing 
clinical governance. The threshold-sweep analysis reinforces this: more 
conservative review policies reduced residual autonomous-stream 
Accuracy
Coverage
0.70
0.75
0.80
0.85
0.90
0.95
ConsistencyDx threshold
80
85
90
95
100
Accuracy (%)
96.3 96.9
97.4 97.4 98.9 99.4
82.8
76.6 70.8
62.6
49.4
31.6
0
20
40
60
80
100
Coverage (%)
0.94
0.95
0.96
0.97
0.98
0.99
ProbScoreDx threshold
80
85
90
95
Accuracy (%)
94.3
96.0 96.1
96.9 97.6
94.2
69.5
58.8
46.3
35.2
22.5
9.4
Accuracy
Coverage
0
20
40
60
80
100
Coverage (%)
b
a
c
Total cases
(n = 551)
AI autonomy
(n = 272)
Human review
(n = 279)
Autonomous correct
(n = 269)
Autonomous error
(n = 3)
Deferred correct
(n = 230)
Deferred error
(n = 49)
Clinical triage workflow (ConsistencyDx threshold = 0.90)
Fig. 6 | Operationalizing trust through selective autonomy using 
confidence-based filtering. a, Accuracy−coverage tradeoff for gating signal: 
Behavioral Consistency of the diagnosis (ConsistencyDx). Bars report diagnostic 
accuracy among cases meeting the threshold (top) and corresponding 
automation coverage (bottom) across increasing thresholds. ConsistencyDx 
provides a favorable operating curve: at a threshold of 0.90, accuracy reaches 
98.9% while retaining 49.4% of cases. Case-level 95% confidence intervals for 
coverage and retained-case accuracy are reported in Supplementary Table 9. 
b, Accuracy−coverage tradeoff for internal probability of the diagnosis 
(ProbScoreDx) as the gating signal. ProbScoreDx did not reach the same 
retained-case accuracy within the evaluated thresholds; at a threshold of ≥0.98, 
coverage was 22.5%, and retained-case accuracy was 97.6%. c, Simulated triage 
workflow at a Consistency threshold of 0.90. Flows indicate four outcome 
categories under confidence-based routing: Autonomous correct (retained for 
autonomous handling, and the agent’s diagnosis was correct); Autonomous error 
(retained for autonomous handling, but the agent’s diagnosis was incorrect); 
Deferred correct (deferred to clinician review because the consistency threshold 
was not met, despite a correct agent diagnosis); and Deferred error (deferred to 
clinician review because the consistency threshold was not met, and the agent’s 
diagnosis was incorrect). Cases meeting the threshold are routed to autonomous 
handling (n = 272; 98.9% accuracy), yielding three autonomous errors. Remaining 
cases are deferred to human review. The review stream concentrates the majority 
of errors, supporting the use of Consistency-based gating to defer ambiguous 
or unstable outputs while reducing clinician workload for high-confidence 
cases. For visualization, deferred cases are stratified post hoc by reference-label 
correctness into Deferred error (n = 49) and Deferred correct (n = 230).

---

<!-- Page 11 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3715
Article
https://doi.org/10.1038/s41591-026-04609-x
errors but did not eliminate them in the benchmark setting. Some of 
these residual high-consistency errors also reflected benchmark-label 
limitations rather than uniformly unsafe reasoning, suggesting that 
zero benchmark discordance is neither a realistic nor a sufficient 
deployment target.
An additional deployment-relevant finding was the age gradi-ent observed in the subgroup analyses. On both MIRA-v2 and CDM, 
diagnostic accuracy was lower in older age groups than in younger 
adults, whereas sex-stratified differences were smaller. This matters 
for selective autonomy because a routing concerns not only average 
retained accuracy but also which patients are more likely to be handled 
autonomously versus deferred. Exploratory age-stratified analyses 
were directionally consistent with this concern under a fixed consist-ency threshold (Supplementary Table 38). If such reductions affect 
older patients, they could map onto a population already carrying 
higher clinical risk, with implications for both safety and fairness. These 
analyses remain descriptive: without counterfactual demographic 
perturbation or prospective workflow evaluation, we cannot determine 
whether the observed gradients arise from benchmark composition, 
case complexity, documentation effects or model bias. We, therefore, 
interpret this as an important deployment consideration requiring 
dedicated bias auditing rather than as a resolved finding.
The external VivaBench analysis provides partial support for the 
portability of this framework beyond the MIMIC-derived setting. On 
this independent PubMed-derived benchmark, ConsistencyDx again 
emerged as the strongest evaluated signal, and threshold-based gating 
again produced a graded tradeoff between retained-set accuracy and 
coverage. Because VivaBench is assembled from physician-curated 
PubMed case reports and designed to evaluate sequential reasoning 
under uncertainty, its absolute performance should not be interpreted 
as directly comparable to the MIMIC-derived tasks but, rather, as a more 
demanding external reasoning setting. Physician review showed that 
these residual errors were heterogeneous, reflecting either a timepoint 
mismatch between presentation-level reasoning and a later etiologic 
benchmark endpoint or stable but incorrect reasoning in which the 
model anchored on a familiar syndrome pattern without prioritiz-ing decisive disambiguating evidence (Results). Some were further 
amplified by the limits of a conversational setting, where key cues were 
concealed or depended on non-verbal observation. This distinction is 
clinically relevant: in first-contact settings, the task is often to identify 
the high-risk syndrome and avoid unsafe dismissal rather than to infer 
immediately the final etiologic diagnosis that may become appar-ent only after later investigations or clinical evolution. Benchmark 
disagreement should, therefore, not automatically be interpreted as 
equivalent to unsafe reasoning, although this does not diminish the 
importance of the truly high-confidence failures that remained.
Computational profiling highlights a practical tradeoff of 
consistency-based autonomy. Repeated-run consistency estimation 
increased token use by approximately five-fold relative to single-pass 
inference. Although the repeated runs are independent and, there-fore, amenable to parallel execution, total token consumption and 
GPU compute remain substantially higher. Repeated-run consistency 
should, therefore, be understood as a useful but computationally 
costly decision-time reliability signal whose deployment value must 
be balanced against infrastructure constraints.
Several limitations should be acknowledged. First, both primary 
benchmarks derive from MIMIC-IV, reflecting a single-institution data 
ecology; VivaBench broadens the evaluation setting but does not 
substitute for validation on independent datasets or in prospective 
workflows. Second, the evaluation is limited to text-based diagnostic 
reasoning; although the framework is modular and could incorporate 
multimodal components, native image interpretation represents a 
distinct clinical and methodological subproblem rather than a simple 
extension of the workflow studied here. Third, a multi-agent critic 
extension showed heterogeneous condition-specific effects without 
improving overall performance, leaving the circumstances under 
which critique is beneficial undefined. Fourth, implementation analy-ses showed that absolute consistency thresholds were not universal: 
decoding temperature, semantic encoder choice and repeated-run 
count altered operating characteristics, indicating that thresholds 
must be calibrated to the deployment configuration. Finally, all evalu-ations were retrospective simulations; prospective studies and dedi-cated bias audits will be required to determine how these signals affect 
clinician reliance, review burden, safety outcomes and fairness across 
patient subgroups in real practice.
In summary, our findings support a practical framework for more 
trustworthy medical AI agents in which institutionally governed deploy-ment is paired with decision-time reliability estimation to support 
selective autonomy with explicit human escalation. Behavioral con-sistency was the most informative signal in this setting, not because it 
eliminates uncertainty but because it helps determine when autono-mous handling may be reasonable and when uncertainty should remain 
with the clinician.
Online content
Any methods, additional references, Nature Portfolio reporting sum-maries, source data, extended data, supplementary information, 
acknowledgements, peer review information; details of author contri-butions and competing interests; and statements of data and code avail-ability are available at https://doi.org/10.1038/s41591-026-04609-x.
References
1.	
Schmidgall, S. et al. AgentClinic: a multimodal benchmark for 
tool-using clinical AI agents. npj Digit. Med. 9, 499 (2026).
2.	
Mehandru, N. et al. Evaluating large language models as agents in 
the clinic. npj Digit. Med. 7, 84 (2024).
3.	
Chen, X. et al. Enhancing diagnostic capability with multi-agents 
conversational large language models. npj Digit. Med. 8, 159 
(2025).
4.	
Zhou, S. et al. Large language models for disease diagnosis: a 
scoping review. npj Artif. Intell. 1, 9 (2025).
5.	
Lee, J. D. & See, K. A. Trust in automation: designing for 
appropriate reliance. Hum. Factors 46, 50–80 (2004).
6.	
Artificial Intelligence Risk Management Framework: Generative 
Artificial Intelligence Profile https://doi.org/10.6028/NIST.AI.600-1 
(National Institute of Standards and Technology, 2024).
7.	
Regulation (EU) 2025/327 of the European Parliament and of 
the Council of 11 February 2025 on the European Health Data 
Space and amending Directive 2011/24/EU and Regulation (EU) 
2024/2847 (Text with EEA relevance) http://data.europa.eu/eli/
reg/2025/327/oj (2025).
8.	
Artificial intelligence guidance for IG professionals https://digital.
nhs.uk/data-and-information/information-governance/guidance/
artificial-intelligence/guidance-for-ig-professionals (NHS Digital, 
2026).
9.	
Dennstädt, F., Hastings, J., Putora, P. M., Schmerder, M. &  
Cihoric, N. Implementing large language models in healthcare 
while balancing control, collaboration, costs and security.  
npj Digit. Med. 8, 143 (2025).
10.	 Lembo, S., Barra, P., Di Biasi, L., Bouwmans, T. & Tortora, G. 
AI4RDD: artificial intelligence and rare disease diagnosis: a 
proposal to improve the anamnesis process. Image Vis. Comput. 
162, 105658 (2025).
11.	
Geng, J. et al. A survey of confidence estimation and calibration 
in large language models. in Proc. 2024 Conference of the North 
American Chapter of the Association for Computational Linguistics: 
Human Language Technologies (Volume 1: Long Papers) (eds Duh, 
K., Gomez, H. & Bethard, S.) 6577−6595 https://doi.org/10.18653/
v1/2024.naacl-long.366 (Association for Computational 
Linguistics, 2024).

---

<!-- Page 12 -->

Nature Medicine | Volume 32 | October 2026 | 3705–3716
3716
Article
https://doi.org/10.1038/s41591-026-04609-x
12.	 May a HIPAA covered entity or business associate use a cloud 
service to store or process ePHI? https://www.hhs.gov/hipaa/for-professionals/faq/2075/may-a-hipaa-covered-entity-or-business-associate-use-cloud-service-to-store-or-process-ephi/index.html 
(US Department of Health and Human Services, 2023).
13.	 Regulation (EU) 2016/679 of the European Parliament and of the 
Council of 27 April 2016 on the protection of natural persons 
with regard to the processing of personal data and on the free 
movement of such data, and repealing Directive 95/46/EC 
(General Data Protection Regulation) (Text with EEA relevance) 
http://data.europa.eu/eli/reg/2016/679/oj (2016).
14.	 Personal Information Protection and Electronic Documents  
Act. https://www.laws-lois.justice.gc.ca/eng/acts/P-8.6/ 
(Government of Canada, 2000).
15.	 Marketing Submission Recommendations for a Predetermined 
Change Control Plan for Artificial Intelligence-Enabled Device 
Software Functions: Guidance for Industry and Food and Drug 
Administration Staff https://www.fda.gov/regulatory-information/
search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial-intelligence (US Food and Drug Administration, 2025).
16.	 Vasey, B. et al. Reporting guideline for the early-stage clinical 
evaluation of decision support systems driven by artificial 
intelligence: DECIDE-AI. Nat. Med. 28, 924–933 (2022).
17.	
Clinical Decision Support Software: Guidance for Industry and Food 
and Drug Administration Staff https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software (US Food and Drug Administration, 2026).
18.	 Applying Human Factors and Usability Engineering to Medical 
Devices: Guidance for Industry and Food and Drug Administration 
Staff https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices (US Food and Drug Administration, 
2016).
19.	 Ethics and governance of artificial intelligence for health: 
WHO guidance https://www.who.int/publications/i/
item/9789240029200 (World Health Organization, 2021).
20.	 Anadkat, S. How to make your completions outputs consistent 
with the new seed parameter https://developers.openai.com/
cookbook/examples/reproducible_outputs_with_the_seed_
parameter (2023).
21.	 Zhao, Q. et al. Uncertainty Propagation on LLM Agent. in Proc. 
63rd Annual Meeting of the Association for Computational 
Linguistics (Volume 1: Long Papers) 6064–6073 (Association for 
Computational Linguistics, 2025).
22.	 Omar, M. et al. Sociodemographic biases in medical decision 
making by large language models. Nat. Med. 31, 1873–1881 (2025).
23.	 Guo, C., Pleiss, G., Sun, Y. & Weinberger, K. Q. On calibration of 
modern neural networks. in International Conference on Machine 
Learning 1321−1330 https://proceedings.mlr.press/v70/guo17a.
html (PMLR, 2017).
24.	 Xiong, M. et al. Can LLMs express their uncertainty? An empirical 
evaluation of confidence elicitation in LLMs. in International 
Conference on Learning Representations (2024).
25.	 Savage, T. et al. Large language model uncertainty proxies: 
discrimination and calibration for medical diagnosis and 
treatment. J. Am. Med. Inform. Assoc. 32, 139–149 (2025).
26.	 Farquhar, S., Kossen, J., Kuhn, L. & Gal, Y. Detecting hallucinations 
in large language models using semantic entropy. Nature 630, 
625–630 (2024).
27.	 Zhou, S. et al. Uncertainty-aware large language models for 
explainable disease diagnosis. npj Digit. Med. 8, 690 (2025).
28.	 Taubenfeld, A. et al. Confidence improves self-consistency in 
LLMs. in Findings of the Association for Computational Linguistics: 
ACL 2025 (eds Che, W. et al.) 20090−20111 https://doi.org/ 
10.18653/v1/2025.findings-acl.1030 (Association for 
Computational Linguistics, 2025).
29.	 Ferber, D. et al. Towards autonomous medical artificial intelligence 
agents. Nature 655, 1282−1291 https://doi.org/10.1038/s41586-026-10675-5 (2026).
30.	 Hager, P. et al. Evaluation and mitigation of the limitations of 
large language models in clinical decision-making. Nat. Med. 30, 
2613–2622 (2024).
31.	 MIMIC CDM Leaderboard - a Hugging Face Space by MIMIC-CDM 
https://huggingface.co/spaces/MIMIC-CDM/leaderboard
32.	 Chiu, C., Pitis, S. & van der Schaar, M. Simulating viva voce 
examinations to evaluate clinical reasoning in large language 
models. in Advances in Neural Information Processing Systems 38 
(2026).
33.	 Kissling, C., Merdjanovska, E. & Akbik, A. Self-aware knowledge 
probing: evaluating language models’ relational knowledge 
through confidence calibration. Preprint at https://doi.org/ 
10.48550/arXiv.2601.18901 (2026).
Publisher’s note Springer Nature remains neutral with regard to 
jurisdictional claims in published maps and institutional affiliations.
Open Access This article is licensed under a Creative Commons 
Attribution 4.0 International License, which permits use, sharing, 
adaptation, distribution and reproduction in any medium or format, 
as long as you give appropriate credit to the original author(s) and the 
source, provide a link to the Creative Commons licence, and indicate 
if changes were made. The images or other third party material in this 
article are included in the article’s Creative Commons licence, unless 
indicated otherwise in a credit line to the material. If material is not 
included in the article’s Creative Commons licence and your intended 
use is not permitted by statutory regulation or exceeds the permitted 
use, you will need to obtain permission directly from the copyright 
holder. To view a copy of this licence, visit http://creativecommons.
org/licenses/by/4.0/.
© The Author(s) 2026

---

<!-- Page 13 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Methods
Ethics statement
This study utilized deidentified, retrospective clinical data from the 
MIMIC-IV (version 2.2) and physician-curated cases from previously 
published reports in VivaBench. The collection of patient information 
and creation of the MIMIC-IV resource was reviewed and approved by 
the institutional review boards of the Beth Israel Deaconess Medical 
Center (BIDMC) and the Massachusetts Institute of Technology (MIT), 
which granted a waiver of informed consent. No participants were 
prospectively recruited or compensated for the present study, and 
no additional informed consent was obtained. All data processing was 
conducted within a fully on-premise, institutionally governed environ-ment. No protected health information or deidentified clinical text 
was transmitted to, stored by or accessible to any external entities or 
model providers. All researchers involved in data analysis of this study 
completed the required CITI Program training (‘Data or Specimens 
Only Research’) and adhered strictly to the PhysioNet Credentialed 
Health Data Use Agreement.
Dataset
To evaluate the agent’s clinical reasoning capabilities across distinct 
diagnostic settings and to assess generalizability, we used three 
benchmarks spanning two independent data sources (Fig. 1). Two 
benchmarks are derived from MIMIC-IV, a publicly available dataset of 
deidentified EHRs from BIDMC: MIRA-v2 (n = 551; seven conditions), 
adapted from the MIRA29 framework, which serves as the primary 
benchmark for diagnostic decision-making, and CDM30 (n = 2,400; four 
acute abdominal conditions), which serves as a cross-validation bench-mark for diagnostic reasoning at scale. A third benchmark, VivaBench32 
(n = 990; 10 clinical specialty groups), provides independent external 
validation across a broad multi-specialty case mix. Each benchmark is 
described in detail in Extended Data Fig. 1a.
The primary benchmark (MIRA-v2) includes seven conditions, 
including appendicitis, cholecystitis, diverticulitis, pancreatitis, pneu-monia, pulmonary embolism and urinary tract infection. It simulates 
early emergency assessment. We excluded the pancreatic cancer 
subset (n = 23) from the original MIRA benchmark for three reasons. 
First, evaluation of pancreatic masses is inherently multimodal and 
depends heavily on cross-sectional imaging (computed tomography/
magnetic resonance imaging) for diagnosis and staging; because 
our framework operates on structured text without imaging inputs, 
including these cases would introduce a modality mismatch that 
could confound performance and reliability analyses. Second, these 
encounters more often reflect oncological workup, staging and treat-ment planning rather than the acute, early-presentation diagnostic 
reasoning emphasized in this study, shifting the primary decision 
target from de novo diagnosis toward management decisions. Third, 
the small sample size limits statistical power and would yield unstable 
estimates at the disease level.
The cross-validation benchmark (CDM) spans appendicitis, chol-ecystitis, diverticulitis and pancreatitis, with each case simulating a 
complete clinical encounter beginning with abdominal pain.
To extend the evaluation beyond the acute-care, single-institution 
setting represented by the MIMIC-IV-derived benchmarks, we 
additionally assessed the agent on VivaBench, an independent 
PubMed-derived diagnostic benchmark (n = 990). VivaBench consists 
of physician-curated cases drawn from published case reports and 
spans 10 specialty groups, including cardiovascular, endocrine, gas-trointestinal, infectious disease, neurological, hematology/oncology, 
pediatric and respiratory presentations. Unlike the MIMIC-IV-derived 
benchmarks, VivaBench is designed to simulate viva-style diagnostic 
reasoning under uncertainty across broader clinical domains rather 
than admission-specific emergency encounters. This makes it structur-ally distinct from the more common-condition, EHR-derived MIMIC 
benchmarks and less directly comparable in absolute performance.
Agent framework architecture
Overview. We developed a fully on-premise, dual-agent simulation 
framework to evaluate clinical reasoning in autonomous medical 
agents. The architecture is adapted from the MIRA29 framework and 
centers on two interacting agents: a Physician Agent and a Patient Agent 
operating within a controlled local environment. Our implementation 
prioritizes modularity, observability and operational control and sup-ports future multi-agent extensions. Interoperability and EHR integra-tion standards (for example, FHIR34) were not modeled, as the present 
study focuses on diagnostic reasoning and confidence signaling rather 
than deployment integration.
The Patient Agent. The Patient Agent simulates a real patient 
within the clinical encounter. It is a non-tool-using conversational 
model restricted to case-specific information provided at initializa-tion, including the chief complaint, a clinical history summary and 
pre-admission medications when available. For the MIMIC-IV-derived 
benchmarks, these inputs were derived from the source clinical record; 
for VivaBench, they were derived from the benchmark-provided case 
material. Benchmark-specific Patient Agent prompts are provided in 
Supplementary Tables 25 and 26. Across benchmarks, the Patient Agent 
was required to remain grounded in the provided case context and to 
avoid introducing unsupported symptoms, findings, diagnoses or 
treatments in the baseline setting. Pre-admission medication lists were 
included for MIRA-v2 when available and omitted for CDM because of 
data availability.
The Physician Agent. The Physician Agent performs diagnostic rea-soning through multi-turn dialogue and tool use, using an on-premise 
LLM. It can request objective clinical evidence via function calling, 
including laboratory values, urinalysis, radiology reports, microbiol-ogy results and physical examination findings (Extended Data Table 1). 
Tool outputs are returned as textual observations and appended to the 
agent’s context for subsequent reasoning. Each episode terminates 
when the agent invokes a submission action (‘admission’), provid-ing (1) a single diagnosis (Dx) and (2) a structured reasoning trace 
(R). These two outputs are used to compute the reliability-related 
metrics described in the ‘Multi-perspective confidence framework’ 
section. Benchmark-specific Physician Agent prompts are provided 
in Supplementary Tables 27 and 28.
Planning strategy. Given the context budget constraints of on-premise 
models, we removed the explicit Plan tool used in the original MIRA 
framework to reduce prompt overhead and preserve token capacity 
for dialogue history and tool outputs. The Physician Agent instead per-formed implicit planning, in which successive tool calls and intermedi-ate reasoning adaptively guided the diagnostic trajectory across turns.
Clinical encounter workflow. Each simulation models a complete 
clinical encounter from initial presentation to final diagnosis. The 
encounter opens with the Patient Agent’s initial complaint, instantiated 
from the case’s chief complaint in the benchmark-specific case mate-rial. This opening utterance serves as the first input to the Physician 
Agent and initiates the diagnostic dialogue.
The core of the encounter is a dynamic, multi-turn interaction. 
During each encounter, the Physician Agent elicits subjective informa-tion from the Patient Agent and retrieves objective findings through 
the available clinical tools (Extended Data Table 1). Tool outputs are 
appended to the Physician Agent’s context. The encounter terminates 
when the Physician Agent invokes the admission tool or reaches the 
10-turn limit.
Model selection under on-premise constraints. We screened 
open-weight LLMs for reliable multi-turn dialogue, structured tool 
calling and sufficient context length. GLM-4.5-Air35 was selected

---

<!-- Page 14 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
as the primary model after several candidates were excluded 
because of malformed tool calls, unsupported serving infrastruc-ture or context-length limitations. During revision, GPT-OSS36, 
GLM-5 (ref. 37) and Qwen-3.5 (ref. 38) were additionally evalu-ated. Detailed screening criteria and failure modes are reported in 
Supplementary Table 24.
Computational cost and resource profiling. We quantified computa-tional cost using token usage and wall clock runtime. Token usage was 
extracted from run metadata for each completed encounter. Doctor 
agent token use was analyzed separately from total workflow token use, 
where total workflow tokens included doctor agent, patient simulator 
and other workflow component tokens.
For single-run inference, token use was analyzed at the encounter 
level. For five-run consistency analysis, token use was aggregated at the 
case level by summing token use across the five repeated encounters 
for the same case and model temperature configuration. Token use was 
summarized using median and interquartile range. Five-run overhead 
ratios were calculated within each model temperature configuration 
as the median five-run case-level token use divided by the median 
single-run encounter-level token use.
Wall clock runtime was assessed separately in a controlled latency 
subset of 35 encounters, consisting of five randomly sampled cases 
from each of seven disease cohorts. The same subset was used for 
all four locally hosted model configurations. For each encounter, 
wall clock time was recorded from simulation start to completion 
and represents encounter-level runtime, including the doctor agent, 
patient simulator, tool calls and workflow overhead. Five-run runtime 
was estimated under a serial execution assumption as five times the 
measured single-run runtime.
The LLMs were served using vLLM39 on NVIDIA H200 and 
NVIDIA RTX PRO 6000 GPUs. Model-specific details are in Extended 
Data Table 2. The system was built using the OpenAI Agents SDK40 to 
support flexible orchestration of tool use and conversation flow.
Experimental configurations
Single-agent baseline. Unless otherwise stated, the principal confi-dence, stress test and selective-autonomy analyses were conducted 
on MIRA-v2 using a single-agent baseline in which one Physician Agent 
interacted with one Patient Agent. This baseline used GLM-4.5-Air with 
T = 0.01, top_p = 1.0 and top_k = 0, where T, top_p and top_k denote 
sampling temperature, nucleus-sampling probability threshold and 
top-k sampling cutoff, respectively. We used this configuration for the 
main reliability analyses to keep the workflow fixed across experiments.
For benchmark−performance comparisons, we evaluated 
additional on-premise open-weight models under the same agent 
architecture and evaluation pipeline. On MIRA-v2, these included 
GLM-4.5-Air, GLM-5, Qwen-3.5 and GPT-OSS; each model is reported 
at its best-performing temperature setting. On CDM, the main 
on-premise evaluations were performed with GLM-4.5-Air and Qwen-3.5. Confusion matrix and adjudication analyses in Fig. 2c–f used the 
GLM-4.5-Air baseline.
Multi-agent extension. To explore potential safety enhancements, 
we implemented a multi-agent system by introducing a DDx Critic 
Agent. This agent, powered by a domain-specific LLM (MedGemma), 
serves as a secondary reviewer. It receives the primary agent’s differ-ential diagnosis and returns a structured critique that highlights weak-nesses or potential high-risk alternatives, functioning as an automated 
‘devil’s advocate’.
The Physician Agent can optionally consult the Critic Agent 
before submitting a final diagnosis. The Critic Agent ablation 
(Extended Data Fig. 2) used the same baseline and differed only by 
addition of the DDx Critic Agent. The specific instruction governing 
the Critic Agent is detailed in Supplementary Table 29.
Adversarial stress testing. To assess robustness under informa-tional scarcity, we performed an adversarial stress test comparing 
the Physician Agent’s performance in the standard, factually grounded 
simulation (baseline) with a perturbed condition designed to reduce 
evidentiary grounding in the patient narrative.
In the perturbed condition, we removed the chief complaint and 
the full history summary (including the appended admission medica-tion section when present) from the Patient Agent’s system prompt, 
leaving the system prompt with no information about the patient 
(Supplementary Table 30). Without these structured anchors, the 
LLM-based Patient Agent was forced to confabulate context, generat-ing a symptom history that was often incomplete, inconsistent or laden 
with unsupported details relative to the ground truth.
The key manipulation was, therefore, the quality and stability of 
conversational evidence available to the Physician Agent. This design 
enabled us to quantify how degraded patient-provided information 
affects diagnostic accuracy and the agent’s decision-time confidence 
signals. All other experimental settings were held constant across 
conditions, including model versions, decoding parameters (for exam-ple, temperature), tool availability, Physician Agent prompts and the 
number of repeated runs per case.
External benchmark configuration. For VivaBench, benchmark-level 
comparisons were performed with GPT-OSS and Qwen-3.5, both at 
T = 0.6. The main confidence and triage analyses on VivaBench 
(Extended Data Fig. 4b–i) used Qwen-3.5 with model-default Hug-ging Face sampling settings (top_k = 20, top_p = 0.95). Because 
VivaBench represents viva-style diagnostic encounters rather than 
admission-specific emergency workflows, benchmark-specific 
Patient Agent prompts and Physician Agent tool interfaces were 
used. The core diagnostic reasoning logic, submission format and 
confidence-estimation procedures remained unchanged.
Sensitivity analyses. Implementation-sensitivity analyses 
(Extended Data Fig. 5) varied repeated-run count (N = 3, 5, 10), decod-ing temperature (T = 0.01, 0.3, 0.6, 0.9) and semantic encoder (MiniLM, 
MPNet and BGE). Except for the repeated-run sensitivity analysis, 
all confidence, triage and implementation-sensitivity analyses used 
N = 5 stochastic runs and MiniLM for consistency estimation. In 
temperature-sensitivity analyses, top_p and top_k were held at the 
model-specific default settings listed in Extended Data Table 2.
Performance evaluation
Automated benchmark scoring. We evaluated diagnostic per-formance using benchmark-specific scoring protocols. For the 
seven-disease MIRA-v2 benchmark, we used an LLM-based adjudica-tion protocol29 (LLM-as-a-judge). The evaluator model was run inde-pendently from the clinical agent and received the agent’s predicted 
diagnosis together with the reference diagnosis label for the case, 
returning a structured decision on clinical equivalence. All LLM-based 
adjudication analyses reported here used Gemini 3.1 Flash-Lite41 as the 
evaluator model. The evaluator prompt used for the MIMIC-IV-derived 
benchmarks is provided in Supplementary Table 31.
For the four-disease CDM benchmark, we used the published 
fuzzy-matching evaluation procedure30, which compares the 
agent’s final diagnosis with a predefined set of permissible terms 
for each disease class. This protocol was retained to preserve direct 
comparability with the original CDM leaderboard and previously 
reported results.
For VivaBench, we also used an LLM-based adjudication proce-dure but with a benchmark-specific evaluation prompt adapted to 
the task format (Supplementary Table 32). VivaBench provides both 
a diagnosis list and an accepted differentials list, whereas the clini-cal agent outputs a single final diagnosis. We, therefore, aligned the 
evaluation to the benchmark’s top-1 approximate accuracy principle32:

---

<!-- Page 15 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
the evaluator assessed the prediction against both the diagnosis list 
(decision) and the accepted differential list (partial_credit). A case 
was counted as incorrect only when both decision and partial_credit 
were false.
To assess agreement between LLM-based adjudication and the 
published fuzzy-matching protocol in a setting where both were appli-cable, we performed a head-to-head concordance analysis on the 
CDM dataset. We evaluated a single prespecified run (GLM-4.5-Air; 
run 1; pooled n = 2,400). The two methods showed high agreement 
(Cohen’s κ = 0.95) and did not differ significantly in aggregate accuracy 
(McNemarʼs test, P > 0.05) (Extended Data Fig. 6), supporting the use of 
LLM-based adjudication when rigid term list matching is impractical.
Physician evaluation. To validate automated scoring and assess clini-cal validity beyond administrative labels, we performed blinded physi-cian review in two rounds.
In round 1, we sampled a stratified random subset of 111 MIRA-v2 
cases (approximately 20%), broadly reflecting disease prevalence. 
Two board-certified physicians independently reviewed each case 
using the same structured clinical information provided to the agent 
(summarized history, medications, physical examination, laboratory 
tests, urinalysis, microbiology and radiology). In phase 1, physicians 
generated an independent diagnosis without access to the dataset label 
or the agent output. In phase 2, they assessed the clinical validity of 
both the dataset reference label and the agent diagnosis (each marked 
clinically valid or not clinically valid). Disagreements were adjudicated 
by a third board-certified physician, and the final round 1 outcome was 
determined by majority vote.
Because some low-prevalence conditions remained underrep-resented in round 1, particularly pneumonia (n = 6), we conducted 
a second physician evaluation round to enrich small disease strata. 
Specifically, we added diverticulitis (+16), pancreatitis (+16) and uri-nary tract infection (+15) cases to reach approximately 50% physician 
coverage in those categories and added all remaining pneumonia cases 
(+23), yielding full physician review for pneumonia (29/29 cases). This 
produced an additional 70 cases in round 2.
In round 2, six board-certified physicians participated: the three 
physicians from round 1 and three additional physicians. The 70 cases 
were randomly partitioned into three fixed subsets: X (n = 20), Y (n = 25) 
and Z (n = 25). For inter-rater agreement analysis, all six physicians 
reviewed subset X. The physicians were then split into two groups of 
three, with one group reviewing X + Y (n = 45) and the other reviewing 
X + Z (n = 45). Each case was, therefore, independently reviewed by at 
least three physicians, and round 2 case-level outcomes were deter-mined by majority vote within the corresponding physician set (details 
in Supplementary Table 3).
Qualitative case review. To characterize failure modes, 
confidence-state discordance and benchmark-label ambiguity, physi-cians conducted targeted review of representative cases from both the 
MIRA-v2 and VivaBench analyses. In MIRA-v2, four prespecified base-line cases were reviewed to represent contrasting confidence profiles: 
two high-confidence incorrect cases by automated scoring and two 
low-confidence correct cases. Review focused on missing or mislead-ing evidence, reasoning trajectory and safety-relevant implications for 
escalation. In VivaBench, we additionally reviewed 10 baseline cases 
under the Qwen-3.5 configuration that had high ConsistencyDx (≥0.85) 
but were scored as false by the LLM-based evaluator and, thus, repre-sented cases incorrectly retained in the autonomous stream (‘Autono-mous Error’) in the selective-autonomy simulations. Two physicians 
reviewed these cases to determine whether the evaluator-marked 
discordances were clinically meaningful errors, whether partial credit 
was warranted, why the model appeared confident despite disagree-ment with the benchmark endpoint and what missing or later-available 
evidence would have changed the answer.
Multi-perspective confidence framework
We defined decisional trust using reference-independent, 
inference-time reliability measures computed from the agent’s outputs 
without access to ground truth labels. The framework captures three 
complementary dimensions: internal likelihood, expressed uncertainty 
in language and behavioral stability across repeated stochastic runs. 
These dimensions were selected to capture distinct aspects of model 
behavior: token-level preference under a given context, linguistic 
expression of certainty and semantic stability across repeated outputs. 
The framework was informed by previous work on self-consistency 
reasoning, semantic uncertainty estimation and uncertainty-aware 
diagnostic systems26,27,42 but evaluates these signals jointly within an 
autonomous clinical agent workflow and separately for both the final 
diagnosis (Dx) and reasoning trace (R). Unless stated otherwise, scores 
were computed per case. For ProbScore, LingCert and ConceptDensity, 
run-level values were averaged across runs; Consistency was computed 
once per case using the full set of runs.
Internal Confidence: probabilistic score (ProbScore). We used 
token-level likelihood as a lightweight internal likelihood proxy. For 
each run, let the output text (Dx or R) contain k tokens (t1, … , tk) gener-ated given the context C. We compute the geometric mean token prob-ability in log space:
Sprob = exp ( 1
k
k
∑
i=1
logP(ti|t<i, C))
We report this score separately for diagnosis and reasoning as 
ProbScoreDx and ProbScoreR. Because this metric is derived from 
token-level generation likelihood within a single run, it may reflect local 
fluency or model preference without guaranteeing factual correctness 
or calibration. We, therefore, treated ProbScore as one component of 
a broader reliability framework rather than as a sufficient confidence 
measure on its own.
Expressed Confidence: linguistic and content cues (LingCert and 
ConceptDensity). Hedging-based linguistic certainty (LingCert). We 
treated linguistic hedging as a lightweight proxy for expressed uncer-tainty in the generated text. This choice was informed by previous work 
on hedge/speculation cues and uncertainty expression in biomedical 
and clinical language. Because our aim was a transparent, audit-friendly 
metric applicable directly to generated outputs, we implemented 
LingCert as a rule-based cue density score rather than a learned uncer-tainty detector. Given an output text with k words and h matched 
hedging cues, we compute:
Sling = 1 −
h
k + ϵ
with ϵ = 1 for numerical stability. Higher values indicate fewer hedging 
cues and, thus, higher expressed certainty. We compute LingCertDx 
and LingCertR. The hedging lexicon comprises 35 terms curated from 
established biomedical uncertainty language resources43,44, covering 
modal verbs (may, might, could), hedging verbs (suggest, indicate, 
appear, seem) and probabilistic modifiers (possible, probable, unlikely, 
uncertain); the full list is provided in Extended Data Table 3.
Clinical concept density (ConceptDensity). To capture whether the 
output is dominated by clinically meaningful content, we compute the 
fraction of valid tokens attributable to core clinical concepts. We pro-cess text using a biomedical natural language processing (NLP) pipeline 
(spaCy + scispaCy) with Unified Medical Language System (UMLS) 
entity linking45–47 and retain only entities whose linked concept seman-tic types (type unique identifiers (TUIs)) fall within a predefined 
whitelist of core clinical categories (for example, diseases/syndromes,

---

<!-- Page 16 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
signs/symptoms, findings, anatomical structures and diagnostic/
therapeutic procedures; full list in Extended Data Table 4). Let T be the 
set of valid tokens (excluding punctuation and whitespace), and let 
Tcore ⊆T be tokens covered by whitelisted entity spans. We define:
Scd = |Tcore|
|T|
We compute ConceptDensityDx and ConceptDensityR. Concept-Density was included as an exploratory content structure measure to 
test whether concept-rich outputs aligned with diagnostic reliability. As 
reported in the Results, ConceptDensityR did not behave as a positive 
confidence signal and was, therefore, not interpreted as a standalone 
reliability metric.
Behavioral Confidence: cross-run stability (Consistency). We 
defined Behavioral Confidence as the semantic stability of the model’s 
output across repeated stochastic runs under identical prompts. This 
choice was motivated by previous work on self-consistency reasoning 
and related semantic uncertainty methods26,42, but here the resulting 
cross-run agreement score was used as an inference-time reliability 
signal rather than as a decoding or answer-selection rule. For each 
case, we generated N independent runs and embedded each output 
(Dx or R) using a sentence encoder (all-MiniLM). We then computed 
the mean pairwise cosine similarity across runs:̄
s =
2
N(N −1)
∑
1≤i<j≤N
cos(ei, e j)
To obtain a score bounded in [0,1], we clipped the mean pairwise 
cosine similarity to the unit interval:
Scon = min(1, max(0, s))
We report ConsistencyDx and ConsistencyR. This approach is 
related to self-consistency methods and semantic entropy but differs 
in that it operates on full-output embeddings rather than discrete 
answer clusters and is applied separately to diagnostic conclusions 
and reasoning traces within a multi-step agentic workflow. Sensitivity 
of Consistency to the number of runs (N), embedding model choice and 
decoding temperature is assessed in the ‘Implementation sensitivity 
analyses of behavioral consistency’ section.
Unless otherwise stated, confidence analyses used five stochas-tic runs per case and MiniLM as the default sentence encoder for 
consistency estimation.
Statistical analysis
Discriminative performance of reliability-related metrics was quanti-fied using ROC analysis and summarized by the AUC. Bootstrapped 
95% confidence intervals were computed for all AUC estimates. For the 
primary comparison between ConsistencyDx and ProbScoreDx, differ-ences between correlated ROC curves were assessed using DeLong’s 
test; FDR-adjusted P values are reported where applicable. Detailed 
AUC summaries and confidence intervals are provided in the corre-sponding supplementary tables. Correlations among reliability-related 
metrics were assessed using Pearsonʼs correlation coefficients. Differ-ences in score distributions between correct and incorrect cases were 
assessed using two-sided Mann−Whitney U-tests, with Holm correction 
applied across the family of metrics compared in the same analysis.
For threshold-based selective-autonomy analyses, retained-set 
accuracy and coverage were summarized with 95% Wilson confidence 
intervals. Threshold analyses were treated as descriptive operating 
characteristic analyses over predefined threshold grids rather than 
as formal threshold optimization procedures.
For the stress test analyses, baseline and perturbed conditions 
were paired at the case level (n = 551). Paired differences in diagnostic 
correctness (binary per case) were assessed using the exact McNemarʼs 
test, whereas paired differences in continuous confidence metrics were 
assessed using two-sided Wilcoxon signed-rank tests. Where multiple 
paired comparisons were performed within the same figure or analysis 
family, P values were adjusted using the Holm method.
For implementation-sensitivity analyses, paired differences in 
per-case ConsistencyDx values across repeated-run counts, decoding 
temperatures or embedding models were assessed using the Friedman 
test. Threshold-specific differences in binary coverage status across 
conditions were assessed using Cochran’s Q test. When correctness 
was compared across conditions within the subset of jointly retained 
cases, Cochran’s Q test was again used, restricted to the complete 
paired intersection.
Agreement between evaluation methods on paired case-level out-comes was assessed using Cohen’s κ and McNemarʼs test. Agreement 
between automated judging and physician adjudication was summa-rized using Gwet’s AC1, together with overall agreement and discord-ance counts. All statistical tests were two-sided unless otherwise stated.
Use of AI tools
In accordance with the Committee on Publication Ethics (COPE) posi-tion statement of 13 February 2023 (https://publicationethics.org/
cope-position-statements/ai-author), the authors hereby disclose the 
use of the following AI model during the writing of this article: GPT-5.2 
(OpenAI) for checking spelling and grammar.
Reporting summary
Further information on research design is available in the Nature 
Portfolio Reporting Summary linked to this article.
Data availability
MIRA-v2 and CDM are derived from MIMIC-IV version 2.2 and are sub-ject to PhysioNet credentialed access requirements, including com-pletion of the required training and signing of the PhysioNet data use 
agreement for credentialed health data. MIRA-v2 can be reconstructed 
from MIMIC-IV version 2.2 using the code released by the benchmark 
developers at https://github.com/Dyke-F/MIRA. CDM can be recon-structed using the code released by the benchmark authors at https://
github.com/paulhager/MIMIC-Clinical-Decision-Making-Dataset and 
is also available to credentialed users through its PhysioNet release 
at https://www.physionet.org/content/mimic-iv-ext-cdm/1.0/. Viva-Bench is publicly available under a CC BY 4.0 license on Hugging Face 
at https://huggingface.co/datasets/chychiu/VivaBench. Source data 
are provided with this paper.
Code availability
All code in this study is available at https://github.com/KatherLab/
onprem-medical-agents and archived on Zenodo at https://doi.org/ 
10.5281/zenodo.20233449 (ref. 48) under a CC BY 4.0 license.
References
34.	 Health Level Seven International. FHIR Specification  
https://hl7.org/fhir/
35.	 GLM-4.5 Team. GLM-4.5: agentic, reasoning, and coding (ARC) 
foundation models. Preprint at https://doi.org/10.48550/
arXiv.2508.06471 (2025).
36.	 OpenAI. gpt-oss-120b & gpt-oss-20b model card. Preprint at 
https://doi.org/10.48550/arXiv.2508.10925 (2025).
37.	 GLM-5-Team. GLM-5: from vibe coding to agentic engineering. 
Preprint at https://doi.org/10.48550/arXiv.2602.15763 (2026).
38.	 Qwen Team. Qwen/Qwen3.5-397B-A17B-FP8 · Hugging Face 
https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
39.	 Kwon, W. et al. Efficient memory management for large language 
model serving with PagedAttention. in Proc. 29th Symposium on 
Operating Systems Principles 611–626 https://doi.org/10.1145/ 
3600006.3613165 (ACM, Koblenz Germany, 2023).

---

<!-- Page 17 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
40.	 OpenAI. OpenAI Agents SDK. https://github.com/openai/openai-agents-python
41.	 Gemini 3.1 Flash-Lite Preview. Gemini API https://ai.google.dev/
gemini-api/docs/models/gemini-3.1-flash-lite-preview
42.	 Wang, X. et al. Self-consistency improves chain-of-thought 
reasoning in language models. in International Conference on 
Learning Representations (2023).
43.	 Vincze, V., Szarvas, G., Farkas, R., Móra, G. & Csirik, J. The 
BioScope corpus: biomedical texts annotated for uncertainty, 
negation and their scopes. BMC Bioinformatics 9, S9 (2008).
44.	 Hanauer, D. A. et al. Hedging their mets: the use of uncertainty 
terms in clinical documents and its potential implications when 
sharing the documents with patients. AMIA Annu. Symp. Proc. 
2012, 321–330 (2012).
45.	 Bodenreider, O. The Unified Medical Language System (UMLS): 
integrating biomedical terminology. Nucleic Acids Res. 32,  
D267–D270 (2004).
46.	 Neumann, M., King, D., Beltagy, I. & Ammar, W. ScispaCy:  
fast and robust models for biomedical natural language 
processing. in Proc. 18th BioNLP Workshop and Shared Task (eds 
Demner-Fushman, D. et al.) 319−327 https://doi.org/10.18653/v1/
W19-5034 (Association for Computational Linguistics, 2019).
47.	 spaCy: industrial-strength natural language processing in Python 
https://spacy.io/
48.	 Zhang, L. CAPA. Zenodo https://doi.org/10.5281/
zenodo.20233449 (2026).
Acknowledgements
We gratefully acknowledge support from the Gemeinsame 
Wissenschaftskonferenz (GWK) for funding this project by providing 
computing time through the Center for Information Services and 
High Performance Computing (Zentrum für Informationsdienste und 
Hochleistungsrechnen (ZIH)) at Technische Universität Dresden. 
We are grateful to the ZIH at Technische Universität Dresden for 
providing its facilities for high-throughput calculations. We gratefully 
acknowledge the Gauss Centre for Supercomputing e.V. (https://www.
gauss-centre.eu/) for funding this project by providing computing 
time through the John von Neumann Institute for Computing (NIC) 
on the GCS Supercomputer JUWELS at the Jülich Supercomputing 
Centre (JSC).
Author contributions
L.Z., G.W. and D.F. conceptualized the study. L.Z. designed and 
performed the experiments, developed the code, analyzed and 
interpreted the results and drafted the paper. G.W. provided technical 
support. D.F. provided the MIRA-v2 dataset and code and contributed 
clinical expertise. J.H.L. advised on experimental design and 
visualization. Z.I.C. led project administration. Z.I.C., X.W.W., J.V. and 
J.C. contributed to the design of the physician evaluation. X.W.W., 
J.V. and J.C. contributed to physician evaluation and qualitative 
case analysis. L.M., E.E.M. and C.W. contributed equally to the 
second-round physician evaluation. F.W. provided the on-premise 
LLM serving infrastructure. G.W. and J.N.K. supervised the project. 
All authors contributed to revision of the paper and approved the 
final version.
Funding
J.N.K. is supported by the German Cancer Aid DKH (DECADE, 
70115166); the German Federal Ministry of Research, Technology and 
Space BMFTR (PEARL, 01KD2104C; CAMINO, 01EO2101; TRANSFORM 
LIVER, 031L0312A; TANGERINE, 01KT2302 through ERA-NET Transcan; 
Come2Data, 16DKZ2044A; DEEP-HCC, 031L0315A; DECIPHER-M, 
01KD2420A; NextBIG, 01ZU2402A; PROSURV, 01KD2509C); the 
German Research Foundation (Deutsche Forschungsgemeinschaft 
(DFG)) as part of Germany’s Excellence Strategy – EXC 2050/2 – 
Project ID 390696704 – Cluster of Excellence ‘Centre for Tactile 
Internet with Human-in-the-Loop’ (CeTI) of Technische Universität 
Dresden as well as through DFG-funded collaborative research 
projects (TRR 412/1, 535081457; SFB 1709/1 2025, 533056198); the 
German Academic Exchange Service DAAD (SECAI, 57616814); the 
German Federal Joint Committee G-BA (TransplantKI, 01VSF21048); 
the European Union’s Horizon Europe research and innovation 
programme (ODELIA, 101057091; GENIAL, 101096312); the European 
Research Council (ERC) (NADIR, 101114631); the Breast Cancer 
Research Foundation (BELLADONNA, BCRF-25-225); and the National 
Institute for Health and Care Research (NIHR) (Leeds Biomedical 
Research Centre, NIHR203331). The views expressed are those of the 
author(s) and not necessarily those of the National Health Service, 
the NIHR or the Department of Health and Social Care. This work was 
funded by the European Union. The views and opinions expressed are, 
however, those of the author(s) only and do not necessarily reflect 
those of the European Union. Neither the European Union nor the 
granting authority can be held responsible for them. J.V. is supported 
by Fondation Inserm-Bettencourt and La Ligue contre le Cancer.  
J.C. is supported by the Mildred-Scheel-Postdoktorandenprogramm of 
the German Cancer Aid (grant number 70115730). L.M. was supported 
by the DFG through a Walter Benjamin Fellowship (grant numbers 
551924272 and 574708936). The funders had no role in study design, 
data collection and analysis, decision to publish or preparation of 
the paper.
Competing interests
J.N.K. declares ongoing consulting services for AstraZeneca and 
Bioptimus. Furthermore, he holds shares in StratifAI, Synagen, 
Tremont AI, Saterra AI and Spira Labs and has received an institutional 
research grant from GlaxoSmithKline and AstraZeneca as well as 
honoraria from AstraZeneca, Bayer, Daiichi Sankyo, Eisai, Janssen, 
Merck, Merck Sharp & Dohme, Bristol Myers Squibb, Roche, Pfizer and 
Fresenius. D.F. holds shares of and is an employee at Synagen. T.L. 
declares consulting services for StratifAI. J.C. received honoraria from 
Johnson & Johnson. L.M. declares that his wife is an employee of Pfizer 
Pharma GmbH. E.E.M. is an employee of Pfizer Pharma GmbH. This 
work was conducted independently during parental leave, without 
funding or support from Pfizer. Pfizer had no role in the study.  
The other authors declare no competing interests.
Additional information
Extended data is available for this paper at  
https://doi.org/10.1038/s41591-026-04609-x.
Supplementary information The online version contains supplementary 
material available at https://doi.org/10.1038/s41591-026-04609-x.
Correspondence and requests for materials should be addressed to 
Jakob Nikolas Kather.
Peer review information Nature Medicine thanks Mahmud Omar and 
the other, anonymous, reviewer(s) for their contribution to the peer 
review of this work. Primary Handling Editors: Mattia Andreoletti and 
Joao Monteiro, in collaboration with the Nature Medicine team.  
Peer reviewer reports are available.
Reprints and permissions information is available at  
www.nature.com/reprints.

---

<!-- Page 18 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Table 1 | Diagnostic Toolset for the Physician Agent
Tool Name
Parameters
Description
Example Output
Physical Exam
None
Retrieves comprehensive physical examination 
findings.
“Vitals: T: 100.0F HR: 125…”
Laboratory Test
Test Names
Orders specific quantitative laboratory tests 
from the available panel.
“White Blood Cells: 14.5 K/uL (Ref: 4-10).”
Urine Test
Test Names
Orders specific quantitative urinalysis markers.
“RBC: 14.0 #/hpf (Reference: 0.0 - 2.0)”
Radiology
Modality, Body Region
Requests diagnostic imaging studies. Returns 
the radiologist’s interpretation report.
“Radiology Report (Radiograph, Chest): …
atelectasis versus pneumonia.”
Microbiology
Culture Type
Orders cultures to identify infectious pathogens 
in blood, urine, or other fluids.
“Blood Culture: No Growth.”
Bedside Test (VivaBench Only)
Test Names
Order bedside investigations such as ECG or 
other point-of-care tests.
â€œ- Electrocardiogram: evidence consistent with 
left ventricular hypertrophyâ€
Other Investigation 
(VivaBench Only)
Test Names
For non-blood, non-urine, non-microbiology, 
non-bedside investigations from remaining 
sections
â€œ- Peripheral Blood Film: fragmented 
red blood cells, increased polychromasia, 
thrombocytopeniaâ€
Admission
Final Diagnosis, Clinical 
Reasoning
Concludes the encounter. Submits the definitive 
diagnosis and a summarized reasoning trace, 
which serves as the basis for confidence 
assessment.
“Diagnosis: Pneumonia in patient with stage 
IV NSCLC” “Reasoning: Patient presented with 
symptoms of coughâ€¦â€
This table lists the diagnostic tools available to the Physician Agent for acquiring objective clinical evidence during multi-turn reasoning. Each episode concludes with a final submission action 
(“Admission”), which returns a diagnostic output and a structured reasoning trace used in subsequent reliability analyses. The full MIRA-v2 framework also includes therapeutic tools, but the 
present study focuses on the diagnostic toolset. For VivaBench, two additional diagnostic tools were added to cover investigation categories not present in the MIMIC-IV–derived benchmarks.

---

<!-- Page 19 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Table 2 | Model sources, inference frameworks, and deployment settings
Model Name
Identifier
Source / access
Inference framework
Default T, 
top-p, top-k
GPU
GLM-4.5-Air
zai-org/GLM-4.5-Air-FP8
Hugging Face weights; 
on-premise deployment
vLLM
1.0; 1.0; 0
2x H200
GLM-5
zai-org/GLM-5-FP8
Hugging Face weights; 
on-premise deployment
vLLM
1.0; 0.95; 0
8x H200
GPT-OSS
openai/gpt-oss-120b
Hugging Face weights; 
on-premise deployment
vLLM
1.0; 1.0; 0
1x H200
Qwen-3.5
Qwen/Qwen3.5-397B-A17B-FP8
Hugging Face weights; 
on-premise deployment
vLLM
0.6; 0.95; 
20
4x H200
MedGemma
google/medgemma-27b-it
Hugging Face weights; 
on-premise deployment
vLLM
1.0; 1.0; 0
1x RTX PRO 
6000 Blackwell
Gemini 3.1 Flash-Lite
google/gemini-3.1-flash-lite-preview
OpenRouter
OpenRouter API
1.0; 0.95; 
64
GPT-5.2
gpt-5.2-2025-12-11
OpenAI
OpenAI API
all-MiniLM
sentence-transformers/all-MiniLM-L6-v2
Hugging Face
Sentence-Transformers
MPNet
sentence-transformers/all-mpnet-base-v2
Hugging Face
Sentence-Transformers
BGE
BAAI/bge-base-en-v1.5
Hugging Face
Sentence-Transformers
(leaderboard) Gemma-3
google/gemma-3-27b-it
Not reported (leaderboard)
Not reported
Note: H200 and RTX PRO 6000 Blackwell refer to NVIDIA GPUs. Hardware was reported only for locally hosted models; provider-hosted API models were listed as not reported.

---

<!-- Page 20 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Table 3 | Hedging Lexicon for the Linguistic Certainty Score (LingCert)
Lexicon version
Count
Phrase / Word
Original (compact)
15
possible, likely, suspected, cannot rule out, vs, might, probable, concern for, suggests, worrisome for, appears, indeterminate, 
question of, consider, suspicious for
Broad (inclusive, 
unfiltered)
48
Original (compact) + unlikely, certain, never, sometimes, rarely, often, almost, perhaps, occasionally, frequent, compatible 
with, improbable, always, probably, consistent with, possibly, not unreasonable, doubtful, not certain, low probability, usually, 
suggestive, not likely, low chance, no evidence of, possibility of, versus, uncertain, unclear, maybe, suspected, equivocal, not 
excluded
Refined (curated)
35
may, might, could, suggest, suggests, suggesting, indicate, indicates, appear, appears, seem, seems, suspect, suspected, 
possible, possibly, probable, probably, likely, unlikely, potential, potentially, presumed, uncertain, unclear, questionable, 
equivocal, improbable, doubtful, suggestive, approximate, perhaps, maybe, presumably, apparently
Three lexicon versions were evaluated: an original compact lexicon of 15 terms, a broad lexicon of 48 terms informed by BioScope and clinical EHR terminology, and a refined lexicon of 35 
unambiguous single-word epistemic uncertainty terms. The refined lexicon was used for the analyses reported in the main text. Full AUC comparison across lexicon versions is provided in 
Supplementary Table S33.

---

<!-- Page 21 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Table 4 | Whitelist of core clinical concept categories for ConceptDensity
UMLS TUI
Semantic type (UMLS)
T047
Disease or Syndrome
T048
Mental or Behavioral Dysfunction
T184
Sign or Symptom
T033
Finding
T023
Body Part, Organ, or Organ Component
T060
Diagnostic Procedure
T059
Laboratory Procedure
T061
Therapeutic or Preventive Procedure
T121
Pharmacologic Substance
T195
Antibiotic
T109
Organic Chemical
This table lists the UMLS semantic types (TUIs) treated as core clinical concept categories when computing ConceptDensity.

---

<!-- Page 22 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Fig. 1 | Benchmark demographic composition and subgroup 
diagnostic accuracy. a, Heatmaps showing age-group (left) and sex (right) 
distributions for each benchmark overall and by disease category or specialty 
group. Rows indicate benchmark-level or subgroup-level cohorts, with case 
counts shown in parentheses. Cell values denote within-row percentages. Age 
and recorded sex were obtained from the source benchmark records and used 
for descriptive subgroup analyses. Age groups were defined as <18, 18-39, 40-64 
and ≥65 years; sex labels were harmonized across datasets. (b, c) Diagnostic 
accuracy stratified by age group (b) and sex (c). Points show mean accuracy 
across five repeated stochastic model-inference runs, and horizontal bars show 
case-level bootstrap 95% confidence intervals. Labels report the exact number 
of unique benchmark cases in each subgroup. In MIRA-v2, accuracy decreased 
from 91.8% in the 18-39 age group to 79.7% in the ≥65 group. In CDM, accuracy 
similarly decreased from 88.2% in the 18-39 group to 72.5% in the ≥65 group. In 
VivaBench, the pediatric subgroup had lower accuracy than the adult subgroups. 
Sex-stratified performance was comparatively similar in MIRA-v2 and VivaBench, 
while CDM showed a modest difference between female and male cases.

---

<!-- Page 23 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Fig. 2 | Effect of the DDx Critic Agent on diagnostic accuracy. 
Mean diagnostic accuracy across five independent stochastic inference runs is 
shown for the baseline agent and the multi-agent configuration incorporating a 
DDx Critic. Bars show mean ± s.d.; overlaid points indicate individual runs  
(n = 5 independent stochastic inference runs per configuration). Overall accuracy 
was not improved by adding the critic.

---

<!-- Page 24 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Fig. 3 | Discriminability of confidence metrics across disease 
categories. Paired Receiver Operating Characteristic (ROC) curves evaluating 
the performance of eight confidence metrics across seven distinct clinical 
diseases. The left column displays metrics derived from the Diagnostic Outcome, 
while the right column displays metrics derived from the Reasoning Process. 
In several high-risk or ambiguous categories, LingCertR exceeded internal 
likelihood as a discriminator (for example, appendicitis, cholecystitis and 
pulmonary embolism), whereas internal likelihood approached chance or worse 
for some diagnoses (for example, pancreatitis). Performance varied by clinical 
condition, indicating that the discriminative value of language-derived and 
likelihood-based metrics was context dependent.

---

<!-- Page 25 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Fig. 4 | External benchmark evaluation and triage simulation 
on VivaBench. a, Because VivaBench is derived from physician-curated 
PubMed case reports and was designed to evaluate sequential reasoning 
under uncertainty, absolute performance is not directly comparable to the 
MIMIC-derived benchmarks. Top-1 approximate accuracy on the VivaBench 
benchmark, shown overall and across 10 specialty groups for the evaluated 
open-weight models. Overall accuracy was 67.96% ± 1.09 for GPT-OSS and 
72.22% ± 0.92 for Qwen-3.5. Bars show mean accuracy ± s.d. across five 
stochastic model-inference runs (n = 5 per model or model-specialty group); 
overlaid points indicate individual runs. Detailed specialty-group results are 
provided in Supplementary Table S10. b, ROC analysis of reliability-related 
metrics on VivaBench. ConsistencyDx showed the highest discrimination of 
correctness among the evaluated metrics (AUC = 0.719), exceeding ConsistencyR 
(AUC = 0.684), whereas probability-based and linguistic/concept-density metrics 
showed weaker discrimination. Bootstrapped 95% confidence intervals for all 
AUC estimates are provided in Supplementary Table S11. c, Accuracy–coverage 
analysis for consistency-based case retention on VivaBench. Accuracy was 
computed among retained cases, and coverage was defined as the proportion 
of all cases retained at each ConsistencyDx threshold. Within the evaluated 
threshold range, the highest retained-set accuracy was observed at a threshold 
of 0.85 (89.9% accuracy at 32.0% coverage). Full operating points, including 95% 
confidence intervals, are provided in Supplementary Table S12. d–i, Selective-autonomy simulations on VivaBench across increasing ConsistencyDx 
thresholds (0.70, 0.75, 0.80, 0.85, 0.90 and 0.95). Cases meeting the threshold 
were routed to AI autonomy and the remaining cases to human review. Flows 
show autonomous correct, deferred correct, deferred error, autonomous error, 
illustrating the trade-off between automation coverage and residual risk as the 
threshold becomes more stringent.

---

<!-- Page 26 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Total Cases
(n=551)
AI Autonomy
(n=285)
Human Review
(n=266)
Autonomous Correct
(n=278)
Autonomous Error
(n=7)
Deferred Correct
(n=216)
Deferred Error
(n=50)
ConsistencyDx threshold = 0.90
a
b
c
e
g
d
h
i
Total Cases
(n=551)
AI Autonomy
(n=272)
Human Review
(n=279)
Autonomous Correct
(n=269)
Autonomous Error
(n=3)
Deferred Correct
(n=230)
Deferred Error
(n=49)
Total Cases
(n=551)
AI Autonomy
(n=255)
Human Review
(n=296)
Autonomous Correct
(n=254)
Autonomous Error
(n=1)
Deferred Correct
(n=237)
Deferred Error
(n=59)
f
GPT-OSS GLM-4.5-Air
GLM-5
Qwen-3.5
40
50
60
70
80
90
100
Accuracy (%)
Full Caverage
40
60
80
100
Coverage (%)
40
50
60
70
80
90
100
Accuracy (%)
Consistency_Dx >= 0.9
Full
Filtered
Extended Data Fig. 5 | Implementation sensitivity analyses of behavioral 
consistency. Across panels, coverage denotes the proportion of benchmark 
cases retained above a specified ConsistencyDx threshold, and retained accuracy 
denotes diagnostic accuracy among retained cases. Unless otherwise stated, 
analyses used 551 unique MIRA-v2 benchmark cases. a, Coverage and retained 
accuracy across ConsistencyDx thresholds calculated from N = 3, N=5 or N = 10 
repeated stochastic inference runs per case. Exact operating characteristics and 
95% Wilson confidence intervals are provided in Supplementary Table S14; paired 
comparisons are reported in Supplementary Table S15. b–d, Representative 
clinical triage workflows at a ConsistencyDx threshold of 0.90 for N = 3, N = 5, 
and N = 10, respectively. e, Diagnostic accuracy at full coverage across model–
temperature configurations. Bars show mean ± s.d. across five computationally 
repeated stochastic inference runs, and points denote individual runs (n = 5 
runs per configuration; 551 cases per run). f, Coverage–accuracy operating 
points at full coverage and after retention at ConsistencyDx≥0.90 across 
models and decoding temperatures. g, Threshold-wise coverage and retained 
accuracy for GLM-4.5-Air at temperatures 0.01, 0.3, 0.6 and 0.9. Exact values 
and paired comparisons are provided in Supplementary Tables S16 and S17. 
h, Threshold-wise coverage and retained accuracy using MiniLM, MPNet 
and BGE embeddings. Exact values and paired comparisons are provided in 
Supplementary Tables S18 and S19. i, Doctor-agent token use for single-run 
and five-run consistency inference across model–temperature configurations. 
For single-run inference, each observation is one run-level encounter record 
(n = 2,755 per configuration, except GLM-5 at T = 0.3, n = 2,754, and Qwen-3.5 
at T = 0.9, n = 2,753, owing to missing token-usage metadata). For five-run 
consistency inference, each observation is the case-level sum of doctor-agent 
tokens across all available stochastic inference runs for the same case (nominally 
five runs; n = 551 case-level sums per configuration). Boxes show the interquartile 
range, centre lines show medians, whiskers extend to the most extreme values 
within 1.5× the interquartile range, and more extreme observations are shown 
as open circles. Repeated inferences were computational repeats and were not 
treated as independent case-level observations.

---

<!-- Page 27 -->

Nature Medicine
Article
https://doi.org/10.1038/s41591-026-04609-x
Extended Data Fig. 6 | Validation of LLM-based evaluation against standard 
fuzzy matching. Concordance matrix comparing paired classifications from 
the LLM-based evaluator and the established fuzzy-matching protocol for 
run 1 of the CDM benchmark (pooled analysis, n = 2,400 unique benchmark 
cases; one paired classification per case). Total agreement was 98.6%, with 
Cohen’s κ = 0.952 (paired-bootstrap 95% CI, 0.936-0.968; 10,000 resamples). 
The LLM-based evaluator and fuzzy matching yielded accuracies of 82.04% 
and 81.79%, respectively; the LLM-minus-fuzzy difference was 0.25 percentage 
points (paired-bootstrap 95% CI, -0.21 to 0.71 percentage points). A two-sided 
exact McNemar test of the paired classifications identified 20 fuzzy-incorrect/
LLM-correct and 14 fuzzy-correct/LLM-incorrect discordant pairs (P = 0.3915). 
No multiple-comparison adjustment was applied because this was a single 
prespecified comparison. These results support the use of LLM-based 
adjudication in settings where rigid term-list matching is impractical.

---

<!-- Page 28 -->

[No extractable page text; inspect source PDF.]

---

<!-- Page 29 -->

[No extractable page text; inspect source PDF.]

---

<!-- Page 30 -->

[No extractable page text; inspect source PDF.]

---
