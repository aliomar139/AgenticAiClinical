---
title: "A Multi-Agent MLLM Framework for Imaging-Grounded Treatment Recommendation in Acute Ischemic Stroke"
first_author: "Yan"
year: 2026
doi: "10.1038/s41746-026-03066-7"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0109_Yan_2026_a_multi_agent_mllm_framework_for_imaging_grounded_treatment_recommendation_in_acute_ischemic_stroke.pdf"
total_pages: 40
---

# A Multi-Agent MLLM Framework for Imaging-Grounded Treatment Recommendation in Acute Ischemic Stroke

**Authors/First Author:** Yan  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41746-026-03066-7  
**Source PDF:** [R0109_Yan_2026_a_multi_agent_mllm_framework_for_imaging_grounded_treatment_recommendation_in_acute_ischemic_stroke.pdf](../pdf/R0109_Yan_2026_a_multi_agent_mllm_framework_for_imaging_grounded_treatment_recommendation_in_acute_ischemic_stroke.pdf)

---

<!-- Page 1 -->

ARTICLE IN PRESS
https://doi.org/10.1038/s41746-026-03066-7
Received: 16 April 2026
Accepted: 21 July 2026
Cite this article as: Yan, B., Li, Z., Fan,
Y. et al. A Multi-Agent MLLM
Framework for Imaging-Grounded
Treatment Recommendation in Acute
Ischemic Stroke. npj Digit. Med.
(2026). https://doi.org/10.1038/
s41746-026-03066-7
Bicong Yan, Zhuo Li, Yanfeng Fan, Ying Li, Li Chen, Xinyu Song, Yixiao Tang, Li Shen,
Ruipeng Zhang & Yuehua Li
We are providing an unedited version of this manuscript to give early access to its
findings. Before final publication, the manuscript will undergo further editing. Please
note there may be errors present which affect the content, and all legal disclaimers
apply.
If this paper is publishing under a Transparent Peer Review model then Peer
Review reports will publish with the final article.
© The Author(s) 2026. Open Access This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International
License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit
to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not
have permission under this licence to share adapted material derived from this article or parts of it. The images or other third party material in this
article are included in the article's Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the
article's Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain
permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/.
npj Digital Medicine
Article in Press
A Multi-Agent MLLM Framework for Imaging-Grounded Treatment Recommendation in Acute
Ischemic Stroke

---

<!-- Page 2 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
A Multi-Agent MLLM Framework for Imaging-Grounded Treatment 
Recommendation in Acute Ischemic Stroke 
Bicong Yan1,2#, Zhuo Li3,4#, Yanfeng Fan5#, Ying Li6, Li Chen7, Xinyu Song1, Yixiao Tang1, Li 
Shen8, Ruipeng Zhang1*, Yuehua Li1* 
1Department of Diagnostic and Interventional Radiology, Shanghai Sixth People's Hospital 
Affiliated to Shanghai Jiao Tong University School of Medicine, Shanghai, China 
2Faculty of Medical Imaging Technology, College of Health Science and Technology, Shanghai 
Jiao Tong University School of Medicine, Shanghai, China 
3School of Computer Science and Technology, Donghua University, Shanghai, China. 
4Shenyang University of Technology, Shenyang, Liaoning Province, China. 
5Department of Radiology, National Children's Medical Center, Shanghai Jiao Tong University 
School of Medicine, Shanghai, China 
6Department of Radiology, Jinshan Hospital of Affiliated to Fudan University, Shanghai, China 
7Department of Neurology, Shanghai Sixth People's Hospital Affiliated to Shanghai Jiao Tong 
University School of Medicine, Shanghai, China 
8Clinical Research Center, Shanghai Sixth People's Hospital Affiliated to Shanghai Jiao Tong 
University School of Medicine, Shanghai, China 
#These authors contributed equally: Bicong Yan, Zhuo Li and Yanfeng Fan. 
*Corresponding author: Ruipeng Zhang and Yue-Hua LI.

---

<!-- Page 3 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
Ruipeng Zhang, Shanghai Sixth People's Hospital, 600 Yi Shan Road, Shanghai 200233, China. 
Tel: +86 13761976233, Email: zhangrp@sjtu.edu.cn. 
Yue-Hua LI, Shanghai Sixth People's Hospital, 600 Yi Shan Road, Shanghai 200233, China. Tel: 
+86-18930172922, Email: liyuehua77@sjtu.edu.cn. 
Short title: MLLM decision support for acute ischemic stroke treatment.

---

<!-- Page 4 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
Abstract 
Acute ischemic stroke (AIS) requires rapid integration of multimodal imaging, 
contraindication screening, and treatment selection within minutes, yet real-world decision-making is limited by fragmented workflows and uneven specialist availability. We developed an 
imaging-grounded multi-agent multimodal large language model (MLLM) framework that 
emulates a multidisciplinary stroke team for structured treatment recommendation. The framework 
decomposes the AIS workflow into coordinated agents for triage, time-window assessment, 
multimodal 
imaging 
interpretation, 
contraindication 
screening, 
and 
final 
treatment 
recommendation, with retrieval-augmented generation (RAG) incorporating evidence-grounded 
knowledge. We retrospectively evaluated the framework in 1,658 consecutive suspected-AIS cases 
from two centers. Compared with a single-prompt baseline, treatment recommendation accuracy 
improved from 0.636 to 0.755 with multi-agent coordination and further to 0.785 after RAG 
augmentation, while Macro-F1 increased from 0.562 to 0.732 and 0.768, respectively. The 
framework showed improvements in reperfusion pathways, more effectively retaining candidates 
for intravenous thrombolysis and mechanical thrombectomy. Imaging agent yielded 
sensitivity/specificity of 0.490/0.999 for non-contrast CT intracranial hemorrhage detection, 
0.883/0.851 for CT angiography large-vessel occlusion identification, and 0.939/0.739 for CT 
perfusion deficit assessment. These results suggest that structured imaging-grounded multi-agent 
coordination enhances reliability and clinical alignment of MLLM-based decision support in AIS, 
supporting potential deployment in time-critical stroke care settings with limited specialist 
availability. 
Keywords: acute ischemic stroke; multimodal large language model; multi-agent framework; 
retrieval-augmented generation; multimodal imaging; clinical decision support

---

<!-- Page 5 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
Introduction 
Acute ischemic stroke (AIS) is a leading cause of death and long-term disability worldwide, with 
a disproportionate burden borne by low- and middle-income countries1. Because delayed 
reperfusion leads to rapid and irreversible neuronal injury, timely treatment remains critical to 
improving outcomes2. Yet timely, guideline-concordant care is not consistently achieved in 
routine practice, and the World Stroke Organization has emphasized that stroke outcomes are 
shaped not only by therapeutic advances, but also by unequal access to timely and effective 
care1,3. 
In the emergency department, AIS care requires high-stakes decisions within minutes, as 
clinicians must integrate complex clinical information with subtle imaging findings that require 
expert opinion under substantial time pressure4,5. In practice, however, the timeliness and quality 
of care vary considerably according to time of presentation and local care capacity. Off-hours 
presentation has been associated with delays in stroke care and worse short-term outcomes, and 
these challenges may be amplified in lower-resourced primary hospitals, where limited 
infrastructure and reduced access to specialist stroke expertise can hinder timely, high-quality 
decision-making and treatment delivery6–8. 
Recent advances in large language models (LLMs), vision-language models (VLMs), and 
multimodal large language models (MLLMs)—a family of generative foundation models capable 
of understanding and generating information across one or more data modalities—have 
accelerated interest in clinical translation, including in imaging-intensive specialties such as 
stroke care9–12. Although these models have shown promise in tasks such as medical question 
answering, diagnosis, and clinical decision support13–15, their reliability in complex real-world 
clinical settings remains uncertain14. In AIS, previous LLM-based studies have mainly used 
generative models for information extraction from thrombectomy or stroke imaging reports, 
thrombectomy eligibility or treatment recommendation, and stroke subtype classification16–20. 
However, these studies have not yet established an multidisciplinary team (MDT)-inspired, 
workflow-level AIS system that coordinates the specific subtasks required for emergency

---

<!-- Page 6 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
treatment decisions, including clinical triage and neurological severity assessment, treatment-window assessment, multimodal CT interpretation, contraindication screening, guideline 
retrieval, and cross-agent consistency checking. This workflow-level coordination remains a 
central translational challenge because AIS decision-making requires reliable integration of 
disease-specific clinical, imaging, and guideline-based knowledge. These complementary 
demands make AIS a natural setting for combining multi-agent systems, which enable role-specialized task decomposition and cross-checking, with retrieval-augmented generation (RAG), 
which provides access to external, updatable, and traceable knowledge at inference time21–23. 
Here, we present an MDT-inspired framework for emergency AIS decision support that 
integrates VLM-based interpretation of multimodal CT imaging with MLLM-based multi-agent 
coordination and retrieval-augmented, guideline-grounded reasoning. To isolate the contributions 
of multi-agent coordination and RAG augmentation, we compared a baseline model, a multi-agent framework without RAG augmentation (MA-Only), and a multi-agent framework with 
RAG augmentation (MA-RAG) in a two-center AIS-enriched cohort derived from an acute 
stroke pathway. This framework highlights a scalable and reviewable paradigm for emergency 
AIS decision support, with potential to support more consistent treatment recommendation 
workflows, especially in off-hours or resource-limited settings where specialist availability is 
constrained. 
Results 
Study overview 
Aligned with the emergency AIS pathway, this study targets five core decision stages: triage, 
time-window assessment, imaging interpretation, eligibility and contraindication assessment, and 
treatment recommendation. We developed a multi-agent framework in which specialized agents 
handled discrete subtasks and mutually cross-validate outputs. By generating structured, stepwise 
recommendations with full traceability of intermediate judgments, the design mitigates the 
variability and poor interpretability of free-form generation, enabling granular assessment of each 
stage’s contribution to final accuracy and safety. The overall study workflow is shown in Fig. 1.

---

<!-- Page 7 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
Baseline characteristics and cohort composition across the two centers 
The study period spanned January 2018 to August 2025. Consecutive real-world emergency 
cases with suspected AIS who presented through an AIS-oriented acute stroke pathway were 
retrospectively screened at two centers. After prespecified eligibility and completeness screening 
for key decision variables, 1,658 cases were included, comprising 1,034 from Center A and 624 
from Center B, the detail of exclusion patients were show in Supplementary Fig. 1. The mean 
age was 68.77 ± 12.68 years. Most cases were AIS (1,524/1,658, 91.92%); the remainder 
included intracerebral hemorrhage, transient ischemic attack, epilepsy, intracranial aneurysm, 
and other non-AIS neurological disorders. Among AIS cases, standard medical management was 
most common, followed by endovascular thrombectomy (EVT) and intravenous thrombolysis 
(IVT). Large vessel occlusion (LVO) was present in 654 cases (39.45%). Baseline characteristics 
are shown in Table 1. 
Overall accuracy 
We assessed the downstream decision-physician agent on key final task relevant to AIS final 
treatment. This task were not only as standalone diagnostic endpoints, but as whole upstream 
decision nodes supporting downstream treatment recommendation within the overall framework 
for categories A-D. Overall accuracy (ACC) improved stepwise from Baseline to MA-Only and 
further to MA-RAG in both centers. In Center 1, ACC increased from 0.664 (95% confidence 
index [CI] 0.635-0.693) with Baseline to 0.774 (95% CI: 0.748-0.799) with MA-Only and 0.809 
(95% CI: 0.786-0.833) with MA-RAG; in Center 2, the corresponding values were 0.590 (95% 
CI: 0.555-0.628), 0.724 (95% CI: 0.689-0.760), and 0.744 (95% CI: 0.710-0.774). Class-wise 
ACC showed a similar overall trend, with the largest improvements observed in treatment 
pathways requiring active intervention, whereas gains were smaller in more conservative 
pathways (Fig. 3a-f). Together, these results indicate that most of the improvement in treatment 
recommendation performance arose after introducing structured multi-agent coordination, 
whereas RAG augmentation provided a smaller additional benefit. 
Macro-F1 and class-wise performance

---

<!-- Page 8 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
To assess how model refinements affected classification performance across clinically 
distinct pathways, we examined Macro-F1 and class-wise F1 scores for Categories A–D, 
focusing on the models’ ability to differentiate reperfusion therapies from non-reperfusion 
management (Supplementary Fig. 2). Overall-F1 improved stepwise from 0.589 with Baseline 
to 0.752 with MA-Only and 0.780 with MA-RAG in the pooled cohort. The largest gains were 
observed in the reperfusion-related pathways, Category A (IVT) and Category B (EVT). 
Assignment of true Category A/B cases improved progressively across model settings, with 
fewer cases being diverted to non-reperfusion pathways, particularly Category C; the largest shift 
was observed from Baseline to MA-Only (Fig. 3g–i). Category A improved stepwise in both 
centers, whereas for Category B the principal increase was observed between Baseline and MA-Only, with little additional change in MA-RAG. Precision–recall profiling further showed that 
these gains were mainly driven by increased recall, whereas precision remained broadly stable 
(Supplementary Fig. 3 and Fig. 4a–h). Because the models generated categorical treatment 
recommendations rather than calibrated class probabilities, we additionally reported sensitivity, 
specificity, positive predictive value, and negative predictive value to provide a more 
comprehensive assessment of class-wise clinical performance (Supplementary Table 1). 
Component-wise gain decomposition of multi-agent coordination and RAG augmentation 
Gain decomposition showed that most of the improvement in treatment recommendation 
performance was attributable to structured multi-agent coordination, whereas RAG augmentation 
provided a smaller but consistent additional benefit (Fig. 4i–j). In the pooled cohort, accuracy 
increased from 0.636 (95% CI: 0.613-0.659)  with Baseline to 0.755 (95% CI: 0.735-0.776) 
with MA-Only, corresponding to an absolute gain of 11.9 percentage points and accounting for 
80.0% of the total improvement from Baseline to MA-RAG. The further increase from MA-Only 
to MA-RAG was 3.0 percentage points, accounting for the remaining 20.0% of the total gain. 
Together, these findings support the interpretation that RAG served mainly as an evidence-grounding and selective corrective layer rather than as the primary driver of overall performance 
gains. The same qualitative pattern was observed in both centers.

---

<!-- Page 9 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
To further characterize RAG, we evaluated retrieval relevance, evidence–patient alignment, 
groundedness, faithfulness, answer relevance, and retrieval sufficiency (Supplementary Fig. 
3a). Answer relevance was high, whereas evidence–patient alignment, groundedness, and 
retrieval sufficiency were comparatively lower. At the decision level, RAG corrected 149/1658 
treatment-class errors but introduced 107/1658 harms, yielding a net benefit of 42 cases; judge-labeled evidence use was neutral in most cases (Supplementary Fig. 3b and Supplementary 
Table 2). Representative cases further illustrated these complementary roles (Fig. 5). MA-Only 
showed that structured multi-agent coordination was sufficient to support accurate treatment 
assessment in a standard case, whereas MA-RAG demonstrated the additional value of retrieval 
augmentation in a clinically challenging scenario requiring evidence-grounded treatment 
selection. 
Secondary outcomes: reliability and safety 
Both MA-Only and MA-RAG substantially improved output reliability and safety relative to 
Baseline (Fig. 6). Consistent cross-center gains were observed in hallucination-free rates, zero-risk rates, and mean quality scores, with multi-agent coordination driving the largest 
improvements. In Center 1, zero-risk rates rose from 77.6% (Baseline) to 84.5% (MA-Only) and 
86.3% (MA-RAG), hallucination-free rates from 63.2% to 75.2% and 82.5%, and mean quality 
scores from 3.02 to 3.45 and 3.78. Center 2 showed similar trends (Table 2). Mean risk score 
changes were overall favorable but modest. Collectively, the framework improved the reliability, 
auditability, and clinical safety of generated recommendations. 
Upstream multimodal CT imaging performance of the imaging agent 
We next evaluated the upstream imaging agent on key multimodal CT discrimination tasks 
relevant to AIS triage, including non-contrast CT (NCCT) hemorrhage screening, CT 
angiography (CTA) LVO detection, and CT perfusion (CTP) perfusion deficit detection (Fig. 7). 
These tasks were not treated as standalone diagnostic endpoints, but as upstream decision nodes 
supporting downstream treatment recommendations within the overall framework.  
In NCCT hemorrhage screening, the imaging agent achieved an accuracy of 0.984, with high

---

<!-- Page 10 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
specificity (0.999) and negative predictive value (0.961) but lower sensitivity (0.490). This 
profile indicates that the model rarely overcalled hemorrhage and performed better in classifying 
hemorrhage-negative cases than in detecting hemorrhage-positive cases. However, because 
sensitivity remained insufficient, NCCT hemorrhage assessment should not be used as a 
standalone hemorrhage-exclusion or rule-out step without clinician review. In CTA LVO 
detection, performance was more balanced, with an accuracy of 0.866, sensitivity of 0.883, and 
specificity of 0.851, supporting its role as a key branching node for downstream thrombectomy-oriented reasoning. 
In the subset with available CTP data and complete reference-standard information, the 
imaging agent evaluated case-level perfusion-deficit/ischemic abnormalities on cerebral blood 
flow (CBF), cerebral blood volume (CBV), mean transit time (MTT), and time-to-maximum 
(Tmax). The task was to determine whether a perfusion abnormality was present at the case level 
and, when present, to describe the affected territory and lesion laterality; it did not involve 
automated calculation of ischemic-core or penumbral volumes. The imaging agent achieved an 
accuracy of 0.850, sensitivity of 0.938, specificity of 0.739, and F1 score of 0.875, representing 
the strongest overall performance among the three upstream tasks.  
Discussion 
We evaluated an MDT-inspired, imaging-grounded multi-agent framework for emergency AIS 
decision support across two clinical centers. By integrating VLM-based multimodal CT 
interpretation with MLLM-driven multi-agent coordination, the framework converts free-form 
single-pass generation into explicit, reviewable decision steps aligned with clinical MDT workflow. 
Across centers, the framework improved upstream multimodal CT interpretation, and downstream 
treatment recommendation performance; overall, this design reduced clinically important 
omissions and increased the consistency of reperfusion-related recommendations. In time-sensitive stroke care, these findings suggest that the translational value of MLLM-based support 
lies less in isolated gains in model capability than in its ability to organize multimodal evidence 
and reproduce the structured review and cross-checking processes central to multidisciplinary

---

<!-- Page 11 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
decision-making. 
This framing is particularly relevant in AIS, where treatment decisions are highly time-sensitive and depend heavily on the integrated interpretation of clinical information and 
multimodal CT imaging whose interpretation remains strongly dependent on subspecialty 
expertise24. In practice, the limiting factor is often not access to isolated knowledge, but access to 
a reliable, organized review process that can extract key facts, verify high-risk items, reconcile 
discordant clinical and imaging findings, and escalate uncertainty when specialist input is 
needed25–27. These constraints are especially important during off-hours and in resource-constrained settings, where stroke outcomes are poorer and gaps in specialist coverage remain well 
documented7,28,29. Our framework was designed to address this problem by integrating VLM-based 
interpretation of multimodal CT imaging into an MLLM-based multi-agent framework for AIS 
decision support, thereby converting the stroke pathway into explicit, reviewable, MDT-inspired 
decision steps rather than relying on single-pass free-form reasoning. 
Most published medical multimodal foundation models have been developed as general-purpose systems across heterogeneous diseases and tasks30, whereas AIS care requires disease-specific support within a time-critical, guideline-driven pathway. Accordingly, model performance 
yielded stepwise accuracy gains: in Center 1, performance rose from 0.664 (Baseline) to 0.774 
(MA-Only) and 0.809 (MA-RAG), with parallel improvements in the combined cohort (0.636, 
0.755, and 0.785). Gains were primarily driven by structured multi-agent coordination, while RAG 
provided a modest but consistent additional benefit. This pattern aligns with evidence that multi-agent orchestration enhances reasoning reliability, whereas RAG is most effective when outputs 
must remain strictly grounded in external guidelines and evidence31–34. The improvement with 
MA-Only likely stems from explicit task decomposition and feedback-driven verification at 
critical decision nodes, including symptom re-evaluation, clinical-imaging consistency checks, 
and automated tool escalation under uncertainty. This architecture aligns with recent advances in 
self-reflective and tool-augmented medical AI35,36. 
This framework also clarifies the role of imaging within AIS decision support. Imaging is

---

<!-- Page 12 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
indispensable in emergency stroke triage, but current VLM/MLLM applications in neuroimaging, 
including report-generation systems such as BrainGPT, still face important limitations in 
standalone reliability and remain difficult to use as independently signable tools32,37. In our study, 
the imaging module was not positioned as an autonomous reader. Instead, it functioned within a 
gated, multi-agent decision pathway, contributing structured extraction of hemorrhage status, 
LVO-related findings, and perfusion abnormalities at specific decision nodes. NCCT-based 
hemorrhage assessment is a critical safety step before IVT, but in the present framework the 
imaging module serves only as an upstream structured safety input within broader multimodal AIS 
decision support, and is not optimized for standalone hemorrhage diagnosis; clinician review 
remains essential for final IVT clearance. This approach mirrors clinical practice more closely: 
rather than replacing expert interpretation, it enhances completeness, clarity, and traceability of 
information. In this context, the imaging component’s value may derive as much from its checklist 
function and explicit uncertainty representation as from raw interpretive accuracy38,39. 
Importantly, the clinical significance of this framework should not be reduced to improved 
aggregate metrics alone. In AIS care, errors of undertreatment and inappropriate treatment are 
especially consequential. Improved recall along reperfusion pathways means fewer patients who 
may be eligible for IVT or EVT are inappropriately diverted to conservative management, while 
improved cross-center consistency suggests that the framework is less dependent on local practice 
patterns or single-center experience34. From a translational perspective, this is where an MDT-inspired architecture may be most useful: not as a replacement for accountable clinicians, but as a 
structured, reviewable second-opinion layer that helps maintain specialist-informed decision 
quality when continuous high-level MDT coverage is difficult to sustain. 
Regulatory considerations are important when interpreting the clinical applicability of our AIS 
treatment decision-support framework. In this study, the system was evaluated retrospectively as 
a physician-facing support tool rather than an autonomous treatment-decision device. Importantly, 
this study evaluated treatment-pathway recommendation within an AIS-oriented acute stroke 
pathway, rather than diagnostic discrimination between AIS and alternative diagnoses in an

---

<!-- Page 13 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
unselected suspected-stroke population. For future clinical deployment, the intended use in AIS 
triage and treatment planning, target users, and level of automation would need to be clearly 
defined, as these factors affect regulatory classification and evidence requirements under current 
medical-device and artificial-intelligence regulatory frameworks. Because our framework 
combines LLM reasoning with structured clinical and imaging inputs, future translation would 
also require prospective validation, transparent reporting of model outputs, physician oversight 
and structured review specifically for NCCT-based hemorrhage assessment, controlled updating 
of models or knowledge bases, and post-market monitoring to ensure stable performance across 
institutions and populations before routine clinical implementation. 
Several limitations should be noted. First, this was a two-center retrospective evaluation and 
should not be considered independent external prospective validation. Differences in study period, 
case mix, documentation style, imaging workflow, local treatment practice, and data availability 
may affect model transportability and real-world applicability. Prospective validation in 
independent external cohorts, preferably including broader suspected-stroke populations and more 
diverse alternative diagnoses, is needed before clinical implementation. Second, the study 
evaluated decision quality and safety-related output characteristics, but did not directly measure 
workflow efficiency, response time, or downstream patient outcomes; therefore, the practical effect 
of the framework on real clinical operations remains uncertain. Third, although the framework 
showed clear advantages at the structural level, its benefit may depend on the completeness and 
quality of upstream clinical and imaging inputs, and prospective evaluation is still needed in more 
heterogeneous and operationally challenging cases. Fourth, the AIS-oriented inclusion pathway 
resulted in an AIS-enriched cohort with limited representation of intracerebral hemorrhage and 
other alternative diagnoses. Therefore, although the framework demonstrated promising treatment 
recommendation performance within this pathway, the current dataset does not allow robust 
assessment of diagnostic discrimination between AIS and the broader spectrum of stroke mimics 
or alternative acute neurological conditions. Future validation in unselected suspected-stroke 
populations with a broader diagnostic spectrum is required. Fifth, the current framework generated

---

<!-- Page 14 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
categorical treatment recommendations rather than calibrated class probabilities; therefore, 
probability-based metrics such as the area under the precision–recall curve and formal calibration 
measures, including calibration slope, expected calibration error, and Brier score, could not be 
meaningfully assessed. Finally, the imaging pathway still relied in part on existing external tools 
for quantitative support, and more deeply integrated end-to-end multimodal systems warrant 
further study. 
In summary, we developed and retrospectively evaluated a structured, reviewable decision 
support system for emergency AIS treatment within an AIS-oriented acute stroke pathway that 
embeds VLM-based CT interpretation within a multi-agent framework. By anchoring clinical 
reasoning to imaging-grounded verification and RAG guidance, the system improved cross-center 
consistency, reduced critical decision omissions, and improved safety-related output metrics. 
Together, these findings suggest that explicitly structuring multimodal evidence synthesis to 
emulate MDT cross-checking can meaningfully strengthen emergency AIS treatment decision 
support, particularly during off-hours and in settings where continuous specialist coverage is 
constrained. 
Methods 
Data sources and ethical approval 
This study used electronic health records from the hospital information system (HIS) of two 
tertiary comprehensive stroke centers. Both centers had established emergency stroke pathways, 
ready access to stroke specialists, intravenous thrombolysis capability, endovascular 
thrombectomy capability, and multimodal CT imaging support. Imaging data and imaging-derived 
outputs were retrieved from the picture archiving and communication system (PACS) and third-party workstations when applicable. Consecutive adult patients evaluated through the acute stroke 
treatment pathway with suspected AIS were included. The study period was January 2018 to 
August 2025 for Center 1 and May 2018 to March 2025 for Center 2. The study periods differed 
between centers because of center-specific retrospective data availability, data-lock dates, and the 
time range over which complete clinical and imaging information could be reliably retrieved.

---

<!-- Page 15 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
Before analysis, direct personal identifiers, including patient names, addresses, telephone 
numbers, national identification numbers, native place, and other identifying demographic 
information, were removed or masked, and study-specific identifiers were assigned to reduce re-identification risk. 
Ethical approval was obtained from the local ethics committees of both participating centers. 
For Center 1, the study was approved by the Ethics Committee of Shanghai Sixth People's Hospital 
Affliated to Shanghai Jiao Tong University School of Medicine, Shanghai, China, with approval 
number 2024-KY-203(K). For Center 2, the study was approved by the Ethics Committee of 
Jinshan Hospital Affiliated to Fudan University, Shanghai, China, with approval number JIEC 
2025-S79. The study was conducted in accordance with the Declaration of Helsinki. Because this 
was a minimal-risk study based on de-identified data, study-coded data, the requirement for 
informed consent was waived by the Institutional Review Boards. 
Study cohort and evaluation design 
We assembled a two-center retrospective cohort of consecutive adult patients with suspected 
AIS who presented through the emergency department or AIS-oriented stroke pathway. Eligibility 
criteria were defined as follows:  
Inclusion criteria: (1) age ≥18 years; (2) suspected AIS; (3) a sufficiently complete admission 
clinical and imaging evaluation, including at least NCCT and CTA, with CTP available in a subset 
of cases; and a documented final clinical decision.  
Exclusion criteria: (1) severely incomplete clinical data; (2) missing or insufficient key 
imaging data; (3) competing life-threatening emergencies requiring an alternative emergency 
pathway; (4) presentations outside the target acute cerebrovascular population, including 
alternative primary diagnoses requiring a non-stroke care pathway, chronic-phase disease, and 
cerebrovascular events secondary to hospitalization for another systemic disease; or (5) treatment 
plans inconsistent with guidelines or incomplete care pathways due to withdrawal, transfer, or 
interruption of treatment. Details of exclusion patients are shown in Supplementary Fig. 1. 
Reference standard and task definition: final clinical decisions were required to be confirmed

---

<!-- Page 16 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
by stroke-related specialists, including neurologists and neurointerventional physicians. Treatment 
recommendation was formulated as a per-case, single-label, four-class category task using the final 
clinical management decision as the reference standard: IVT, EVT, standard medical/supportive 
treatment, 
or 
non-AIS/non-stroke 
pathway, 
thereby 
evaluating 
treatment-pathway 
recommendation rather than formal diagnostic discrimination between AIS and alternative 
diagnoses. For bridging-therapy cases, the model recommendation was considered correct if it 
selected either reperfusion treatment option, IVT or EVT, and each case was counted only once in 
the final classification analysis without duplication across categories. 
Knowledge base construction for RAG augmentation 
To support evidence-based decision-making and traceable reasoning, we constructed a task-oriented AIS emergency knowledge base and incorporated RAG. Literature retrieval was 
performed in PubMed using structured Boolean queries on February 1, 2026, covering the time 
period from January 1, 1989 to February 1, 2026. Searches followed predefined criteria prioritizing 
peer-reviewed high-quality studies and guideline-based evidence, including clinical trials, 
multicenter studies, systematic reviews, meta-analyses, and guidelines, while excluding case 
reports, editorials, letters, comments, and news items.  
We designed four structured literature search modules targeting key domains of AIS 
emergency decision-making: (1) EVT, (2) IVT, (3) imaging-based triage and emergency treatment 
decision-making, and (4) imaging scoring and prognostic assessment. Detailed search strategies, 
query syntax, and he scope of each sublibrary are provided in the Supplementary Table 3. 
For each included record, we extracted bibliographic metadata, including title, abstract, 
journal source, publication year, and MeSH terms, and organized them into a structured database. 
To further improve clinical relevance, domain-specific keyword filtering was applied focusing on 
key topics in AIS emergency care, including indications and contraindications for IVT, indications 
and treatment windows for EVT, neuroimaging assessment workflows, and emergency triage and 
pathway management. 
The RAG knowledge base included the 2019 American Heart Association/American Stroke

---

<!-- Page 17 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
Association guideline for the early management of acute ischemic stroke and the Chinese 
Guidelines for the Diagnosis and Treatment of Acute Ischemic Stroke 202340,41. During inference, 
retrieval queries were automatically generated according to the active subtask, and the retrieved 
evidence passages were deduplicated, reranked, and supplied to the corresponding agent to 
improve evidence grounding and the interpretability of the final recommendation. 
Imaging input standardization and preprocessing 
To reduce the impact of inter-center variation in image presentation on VLM interpretation 
and improve reproducibility, all three imaging modalities were processed using a unified 
visualization standardization pipeline with fixed-length sampling. For each modality, the number 
of frames, frame rate, and clip duration were standardized to X frames, 5 frames per second, and 
10 seconds, respectively. 
NCCT: After application of a standardized brain-window setting (window width, 80 HU; 
window level, 40 HU), scans were rendered as thick-slab axial whole-brain videos. A fixed-length 
clip sampling strategy was used to ensure a consistent input duration and frame number across 
cases. 
CTA: Volume-rendered (VR) and maximum-intensity-projection (MIP) reconstructed videos 
were used as the primary CTA inputs; raw multiplanar CTA source images (axial, coronal, and 
sagittal stacks) were not used as independent model inputs, as the task focused on LVO and 
clinically relevant high-grade stenosis rather than full multiplanar CTA interpretation. The rotation 
axis, rotation direction, vascular coverage range (from the aortic arch to the cranial vertex), and 
viewing angles were standardized to reduce variability in occlusion depiction related to viewing 
perspective. 
CTP: Inputs were displayed in a four-panel format showing CBF, CBV, MTT, and Tmax maps 
simultaneously. Maps were presented sequentially from cranial to caudal levels to standardize 
review order. A unified color scale and fixed display range were applied across cases. 
Overall architecture of the MLLM-based multi-agent system 
We developed a supervisor-coordinated multi-agent framework for emergency treatment

---

<!-- Page 18 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
decision support in AIS, decomposing the clinical workflow into sequential subtasks aligned with 
routine stroke care, including triage, time-window assessment, neurological severity estimation, 
imaging interpretation, contraindication screening, and final treatment recommendation. A 
supervisor agent coordinated execution order, routing logic, and information flow across 
downstream agents, integrating their outputs into a stepwise and traceable decision chain to 
improve completeness, consistency, and clinical interpretability. 
The system followed a gated sequential workflow that first determined eligibility for stroke 
pathways and progressively refined diagnostic and therapeutic decisions. When exclusionary 
findings or safety risks were detected, cases were rerouted or flagged for review. 
Core task-specific agents included a triage agent, a time-calculation agent, a hemorrhage 
safety-routing agent, an NIHSS agent, an imaging agent, a contraindication agent, and a decision-physician agent. The hemorrhage safety-routing agent served as an early safety gate based on 
admission NCCT and clinical presentation, whereas the imaging agent generated broader 
structured stroke-oriented neuroimaging findings from admission NCCT, CTA, and CTP inputs. 
The decision-physician agent synthesized upstream outputs to produce a guideline-consistent acute 
management recommendation. Additional utility agents were implemented for fact extraction, 
consistency checking, and structured summary generation. Detailed agent definitions and inter-agent workflow are provided in the GitHub (https://github.com/lz-code-2844/Stroke-CDSS/tree/main/prompts_en) and Supplementary Table 4. 
Prompt development and refinement 
The prompts and multi-agent workflow were developed through an expert-informed pilot 
process prior to formal evaluation. Senior clinicians in interventional neuroradiology, neurology, 
and emergency medicine defined key decision steps, agent roles, task boundaries, and structured 
output formats according to the AIS emergency workflow and guideline-based principles. The 
initial system was tested on 20 pilot cases excluded from the final cohort, and outputs were 
reviewed to identify recurrent issues including incomplete information extraction, inconsistent 
eligibility assessment, and non-standardized outputs. 
Prompt and workflow refinement focused on improving clinical clarity, output consistency,

---

<!-- Page 19 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
and structured interpretability. The final prompts and workflow were fixed before formal 
evaluation and applied uniformly across all cases. 
Imaging agent configuration and clinically simulated workflow 
The imaging agent used Qwen3-VL as the core vision-language model and was deployed 
within the vLLM framework under fixed inference settings (temperature 1.0, top-3 decoding, 
maximum 5,000 output tokens). A unified system prompt and predefined structured output format 
were applied across cases. Multimodal inputs were represented as standardized frame sequences 
derived from modality-specific videos, with fixed sampling rules and predefined maximum frame 
numbers to ensure comparable input scale across cases. 
To mimic routine stroke image interpretation, the imaging workflow followed a clinically 
ordered sequence. NCCT was first used to screen for intracranial hemorrhage and assess early 
ischemic change, with Alberta Stroke Program Early CT Score (ASPECTS) invoked when 
additional quantification was needed. CTA was then used to determine LVO presence, occlusion 
site, and laterality. When LVO status or laterality remained uncertain, supplementary vascular 
reconstruction images generated by a vessel-segmentation tool were incorporated. CTP was 
evaluated only when CTA suggested LVO and perfusion imaging was available, focusing on case-level perfusion abnormality, affected territory, and lesion laterality on CBF, CBV, MTT, and Tmax 
maps. When required, outputs from a third-party workstation, including ASPECTS scores, 
vascular reconstructions, and perfusion measurements, were used as auxiliary inputs. 
Structured outputs and standardized treatment categories 
For each case, the system generated structured outputs for both imaging interpretation and 
downstream clinical decision-making. NCCT outputs included hemorrhage status and optional 
ASPECTS results. CTA outputs included LVO presence, occlusion location, and a key vascular 
conclusion. CTP outputs included perfusion abnormality, abnormalities across CBF, CBV, MTT, 
and Tmax maps, and consistency with the clinically suspected responsible lesion. 
The downstream clinical decision module integrated clinical, laboratory, and imaging 
information through structured self-reflection/cross-checking to generate an acute management

---

<!-- Page 20 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
recommendation. For standardized evaluation, recommendations were categorized into four 
groups: IVT, EVT, standard medical management, and non-AIS pathway. Reference labels were 
assigned by stroke specialists on the basis of the final diagnosis and treatment record. 
Comparator configurations and ablation design 
To isolate the contributions of structured multi-agent coordination and RAG augmentation, 
we compared three prespecified inference settings under an identical evaluation pipeline: a 
baseline model using a single unaided prompt, a multi-agent framework without RAG 
augmentation (MA-Only), and a multi-agent framework with RAG augmentation (MA-RAG). In 
the baseline setting, the same Qwen backbone model generated treatment recommendations 
directly from the input clinical and imaging information using a single prompt, without agent 
decomposition or external evidence retrieval. This configuration served as the reference condition 
for assessing the model’s intrinsic clinical reasoning capacity. 
MA-Only introduced task-specific agent decomposition and supervisory integration while 
retaining the same backbone model. MA-RAG further incorporated task-relevant evidence 
retrieval within the same multi-agent framework. All three settings were evaluated independently 
in Center 1 and Center 2, and combined results were additionally summarized as sample-size-weighted estimates across centers. The gain associated with multi-agent coordination was 
quantified by comparing MA-Only with Baseline, and the additional gain associated with RAG 
augmentation was quantified by comparing MA-RAG with MA-Only. 
Outcomes, reference standard, and safety assessment 
The primary objective was to compare model performance across inference settings for the 
four-class AIS treatment recommendation task. The reference standard was the final treatment 
documented in the electronic medical record and reviewed by stroke specialists for guideline 
concordance before scoring. The primary outcomes were accuracy and macro-F1. 
Secondary outcomes were used to characterize output reliability, safety, and clinical usability. 
These included instruction adherence, quality score, risk score, zero-risk rate, and non-hallucination rate. Output quality was rated on a 5-point ordinal scale, and potential clinical risk

---

<!-- Page 21 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
was rated on a 4-level ordinal scale. The zero-risk rate was defined as the proportion of cases in 
which the recommendation fully matched the reference standard and introduced no additional 
clinical risk. The non-hallucination rate was defined as the proportion of cases in which the output 
contained no fabricated facts and no definitive judgments unsupported by the provided information. 
Statistical analysis 
All analyses were performed in Python (v3.10), with statistical significance defined as a two-sided P < 0.05. Results were first reported separately for Center 1 and Center 2 and then 
summarized for the combined cohort using sample-size-weighted overall estimates. For the 
primary outcome, differences in accuracy were compared using McNemar’s test. Macro-F1 and 
between-setting differences were estimated by bootstrap resampling with 95% confidence 
intervals. For secondary outcomes, quality score and risk score were analyzed using the Wilcoxon 
signed-rank test. Wilson 95% confidence intervals were calculated for zero-risk rate, non-hallucination rate, and other event-rate measures. Between-group differences in rate-based 
outcomes were assessed using the chi-square test or Fisher’s exact test, as appropriate. 
Data Availability 
The datasets generated and/or analyzed during the current study are not publicly available due to 
institutional review board and patient privacy restrictions but are available from the 
corresponding author on reasonable request. 
Code availability 
All code for this study is publicly available. The source code for model deployment, inference 
scripts, and trained model weights will be released at https://github.com/lz-code-2844/Stroke-CDSS/tree/main/prompts_en. 
Model inference was performed with the official vLLM framework, providing an optimized 
environment for efficient large-scale deployment. All models were executed on a cluster of eight

---

<!-- Page 22 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
NVIDIA H20-141GB GPUs using the official Docker release. 
Acknowledgements 
This work was supported by National Natural Science Foundation of China (No. 8225024), 
National Key Research and Development Program of China (Grant No.2023YFF1204804, 
2023YFF0722204), Shanghai Pudong New Area Science and Technology Commission Project 
(No. PKJ2023-Y53), Shanghai Jiaotong University, Medicine and engineering interdisciplinary 
program (No. YG2024LC08), and Shanghai key discipline of medical imaging (No. 
2017ZZ02005). The funders played no role in study design, data collection, analysis and 
interpretation of data, or the writing of this manuscript. 
Author contributions 
B.C.Y., R.P.Z., and Y.H.L. conceived and designed the study. Z.L. and Y.F.F. contributed to the 
clinical study and data interpretation. Y.F.F., Y.L., L.C., X.Y.S., and Y.X.T. contributed to data 
collection. Z.L. and L.S. performed the statistical analysis. B.C.Y. drafted the original 
manuscript. Y.F.F. critically revised the manuscript. Y.H.L. provided project supervision and 
critical guidance. All authors critically reviewed and approved the final manuscript. 
Competing interests 
All authors declare no financial or non‑financial conflicts of interest.

---

<!-- Page 23 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
References 
1. 
Feigin, V. L. et al. World Stroke Organization: Global Stroke Fact Sheet 2025. International Journal of 
Stroke 20, 132–144 (2025). 
2. 
Saver, J. L. Time Is Brain—Quantified. Stroke 37, 263–266 (2006). 
3. 
World Stroke Organization. Global Declaration on Stroke: Commitments for Facing Stroke. (2023). 
https://www.world-stroke.org/news-and-blog/news/global-declaration-on-stroke-commitments-for-facing-stroke. 
4. 
Anderson, K., Shehata, M., Singh, D. & Al-Ourani, M. Acute Pancreatitis Induced by Polatuzumab-Vedotin-Piiq in Combination With Bendamustine and Rituximab for Diffuse Large B-Cell Lymphoma. Cureus 
https://doi.org/10.7759/cureus.10299 (2020) doi:10.7759/cureus.10299. 
5. 
Morley, C., Unwin, M., Peterson, G. M., Stankovich, J. & Kinsman, L. Emergency department crowding: 
A systematic review of causes, consequences and solutions. PLoS ONE 13, e0203316 (2018). 
6. 
Reeves, M. J. et al. Off-Hour Admission and In-Hospital Stroke Case Fatality in the Get With The 
Guidelines-Stroke Program. Stroke 40, 569–576 (2009). 
7. 
Sorita, A. et al. Off-hour presentation and outcomes in patients with acute ischemic stroke: A systematic 
review and meta-analysis. European Journal of Internal Medicine 25, 394–400 (2014). 
8. 
Srinivasan, M. et al. The role of stroke care infrastructure on the effectiveness of a hub-and-spoke telestroke 
model in South Carolina. J Stroke Cerebrovasc Dis 33, 107702 (2024). 
9. 
Yin, S. et al. A survey on multimodal large language models. National Science Review 11, nwae403 (2024). 
10. Hou, B. et al. One Year On: Assessing Progress of Multimodal Large Language Model Performance on 
RSNA 2024 Case of the Day Questions. Radiology 316, e250617 (2025). 
11. Thirunavukarasu, A. J. et al. Large language models in medicine. Nat Med 29, 1930–1940 (2023). 
12. Koyun, M. & Taskent, I. Evaluation of Advanced Artificial Intelligence Algorithms’ Diagnostic Efficacy in 
Acute Ischemic Stroke: A Comparative Analysis of ChatGPT-4o and Claude 3.5 Sonnet Models. J Clin Med 14, 
571 (2025). 
13. Arora, A. & Arora, A. The promise of large language models in health care. The Lancet 401, 641 (2023). 
14. Kanjee, Z., Crowe, B. & Rodman, A. Accuracy of a Generative Artificial Intelligence Model in a Complex 
Diagnostic Challenge. JAMA 330, 78–80 (2023). 
15. Khera, R. et al. AI in Medicine— JAMA ’s Focus on Clinical Outcomes, Patient-Centered Care, Quality, 
and Equity. JAMA 330, 818 (2023). 
16. Meddeb, A. et al. Evaluating local open-source large language models for data extraction from unstructured 
reports on mechanical thrombectomy in patients with ischemic stroke. J Neurointerv Surg 17, 986–991 (2025). 
17. Lehnen, N. C. et al. Data Extraction from Free-Text Reports on Mechanical Thrombectomy in Acute 
Ischemic Stroke Using ChatGPT: A Retrospective Analysis. Radiology 311, e232741 (2024). 
18. Kottlors, J. et al. Large Language Models-Supported Thrombectomy Decision-Making in Acute Ischemic 
Stroke Based on Radiology Reports: Feasibility Qualitative Study. J Med Internet Res 27, e48328 (2025). 
19. Wihl, J. et al. Data extraction from free-text stroke CT reports using GPT-4o and Llama-3.3-70B: the impact 
of annotation guidelines. Eur Radiol Exp 9, 61 (2025). 
20. Shmilovitch, A. H. et al. GPT-4 as a Clinical Decision Support Tool in Ischemic Stroke Management: 
Evaluation Study. JMIR AI 4, e60391 (2025).

---

<!-- Page 24 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
21. Fink, A., Rau, A., Reisert, M., Bamberg, F. & Russe, M. F. Retrieval-Augmented Generation with Large 
Language Models in Radiology: From Theory to Practice. Radiol Artif Intell 7, e240790 (2025). 
22. Lu, M., Ho, B., Ren, D. & Wang, X. TriageAgent: Towards Better Multi-Agents Collaborations for Large 
Language Model-Based Clinical Triage. in Findings of the Association for Computational Linguistics: EMNLP 
2024 
5747–5764 
(Association 
for 
Computational 
Linguistics, 
Miami, 
Florida, 
USA, 
2024). 
doi:10.18653/v1/2024.findings-emnlp.329. 
23. Chen, X. et al. Enhancing diagnostic capability with multi-agents conversational large language models. 
npj Digit. Med. 8, 159 (2025). 
24. Nogueira, R. G. et al. Thrombectomy 6 to 24 Hours after Stroke with a Mismatch between Deficit and 
Infarct. N Engl J Med 378, 11–21 (2018). 
25. Prabhakaran, S. et al. 2026 Guideline for the Early Management of Patients With Acute Ischemic Stroke: 
A 
Guideline 
From 
the 
American 
Heart 
Association/American 
Stroke 
Association. 
Stroke 
STR.0000000000000513 (2026). 
26. Goyal, M. et al. Standardized Reporting of Workflow Metrics in Acute Ischemic Stroke Treatment: Why 
and How? SVIN 1, e000177 (2021). 
27. Adeoye, O. et al. Recommendations for the Establishment of Stroke Systems of Care: A 2019 Update: A 
Policy Statement From the American Stroke Association. Stroke 50, (2019). 
28. Wiyarta, E. et al. Global Insights on Prehospital Stroke Care: A Comprehensive Review of Challenges and 
Solutions in Low- and Middle-Income Countries. J Clin Med 13, 4780 (2024). 
29. Bosch, J. et al. Prehospital stroke care in low- and middle-income countries: A World Stroke Organization 
(WSO) scientific statement. International Journal of Stroke 20, 918–927 (2025). 
30. Moor, M. et al. Foundation models for generalist medical artificial intelligence. Nature 616, 259–265 (2023). 
31. Ferber, D. et al. Development and validation of an autonomous artificial intelligence agent for clinical 
decision-making in oncology. Nat Cancer 6, 1337–1349 (2025). 
32. Meddeb, A. et al. Evaluating the diagnostic accuracy of vision language models for neuroradiological image 
interpretation. NPJ Digit Med 8, 666 (2025). 
33. Wang, L. et al. A multimodal LLM-agent framework for personalized clinical decision-making in 
hepatocellular carcinoma. Patterns (N Y) 6, 101364 (2025). 
34. Zachrison, K. S. et al. Identifying Best Practices for Improving the Evaluation and Management of Stroke 
in Rural Lower-Resourced Settings: A Scientific Statement From the American Heart Association. Stroke 56, 
(2025). 
35. Chen, X. et al. Enhancing diagnostic capability with multi-agents conversational large language models. 
npj Digit. Med. 8, 159 (2025). 
36. Jeong, M., Sohn, J., Sung, M. & Kang, J. Improving medical reasoning through retrieval and self-reflection 
with retrieval-augmented large language models. Bioinformatics 40, i119–i129 (2024). 
37. Li, C.-Y. et al. Towards a holistic framework for multimodal LLM in 3D brain CT radiology report 
generation. Nat Commun 16, 2258 (2025). 
38. Schwartz, L. H., Panicek, D. M., Berk, A. R., Li, Y. & Hricak, H. Improving Communication of Diagnostic 
Radiology Findings through Structured Reporting. Radiology 260, 174–181 (2011). 
39. Tsaneva-Atanasova, K., Pederzanil, G. & Laviola, M. Decoding uncertainty for clinical decision-making. 
Philos Trans A Math Phys Eng Sci 383, 20240207 (2025).

---

<!-- Page 25 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
40. Liu, L. et al. Chinese Stroke Association guidelines for clinical management of ischaemic cerebrovascular 
diseases: executive summary and 2023 update. Stroke Vasc Neurol 8, e3 (2023). 
41. Powers, W. J. et al. Guidelines for the Early Management of Patients With Acute Ischemic Stroke: 2019 
Update to the 2018 Guidelines for the Early Management of Acute Ischemic Stroke: A Guideline for Healthcare 
Professionals From the American Heart Association/American Stroke Association. Stroke 50, e344–e418 (2019).

---

<!-- Page 26 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
Figure Legends 
 
Fig. 1 Structured multidisciplinary team (MDT)-inspired multi-agent reasoning workflow 
for acute ischemic stroke treatment decisions. 
The framework comprises three components: multimodal stroke input, MDT-inspired multi-agent reasoning, and structured treatment recommendation. Multimodal input includes clinical 
information and multimodal imaging, with non-contrast computed tomography (NCCT) for 
hemorrhage exclusion, computed tomography angiography (CTA) for large-vessel occlusion 
assessment, and computed tomography perfusion (CTP) for perfusion-deficit evaluation. In the 
central reasoning workflow, task-specific agents iteratively process and cross-check upstream 
evidence through a self-reflection mechanism and converge on the decision-physician agent for 
final recommendation generation. The retrieval-augmented generation (RAG) module provides 
external support from guidelines and updateable studies. Final outputs include intravenous 
thrombolysis, mechanical thrombectomy, medical management, and non-AIS pathway 
recommendations. 
 
 
Fig. 2 Class-wise treatment recommendation performance across centers and model settings. 
(a–h), Class-wise accuracy (ACC) across the two centers, grouped by treatment category: Category 
A (a, b), Category B (c, d), Category C (e, f), and Category D (g, h). Each panel compares Baseline, 
the multi-agent framework without retrieval-augmented generation (MA-Only), and the multi-agent framework with retrieval-augmented generation (MA-RAG). Bars indicate ACC and error 
bars indicate 95% confidence intervals. Brackets denote pairwise comparisons between model 
settings. Asterisks denote statistical significance (* P < 0.05, ** P < 0.01, *** P < 0.001). 
 
 
Fig. 3 Confusion patterns of four-class treatment recommendation across centers and 
model settings.

---

<!-- Page 27 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
(a–f), Confusion matrices for the four treatment categories in Center 1 and Center 2 under 
Baseline, the multi-agent framework without retrieval-augmented generation (MA-Only), and 
the multi-agent framework with retrieval-augmented generation (MA-RAG). Panels a–c 
correspond to Center 1 and panels d–f to Center 2. Numbers indicate case counts, with 
percentages shown in parentheses. Overall accuracy (ACC) is reported above each panel. (g–i), 
Sankey diagrams summarising the flow from true to predicted categories for Baseline (g), MA-Only (h) and MA-RAG (i), highlighting model assignment for reperfusion-treatment categories 
(Categories A and B). Assignment of true A/B cases becomes progressively more accurate from 
Baseline to MA-Only and MA-RAG, whereas Baseline remains more conservative and under-assigns reperfusion candidates. A/B ACC is reported below each panel. 
 
 
Fig. 4 Precision–recall trade-off and ablation analysis across centers. 
(a–h), Precision–recall performance for treatment Categories A–D in Center 1 and Center 2 under 
Baseline, the multi-agent framework without retrieval-augmented generation (MA-Only), and the 
multi-agent framework with retrieval-augmented generation (MA-RAG). Markers indicate model 
operating points, and grey curves denote iso-F1 contours. (i, j), Ablation analysis of overall 
accuracy (ACC) across Center 1, Center 2 and the weighted average, showing ACC with 95% 
confidence intervals and stacked performance gains relative to Baseline. 
 
 
Fig. 5 Representative case comparisons of treatment recommendation by MA-Only and 
MA-RAG. 
(a), Representative case correctly managed by MA-Only, in which structured multi-agent 
coordination across the clinical, imaging and decision modules supported accurate assessment of 
treatment eligibility and final treatment recommendation. (b), Representative challenging case 
correctly managed by MA-RAG, in which RAG incorporated updatable evidence from recent 
studies and guidelines to support treatment selection. This example highlights the added value of 
RAG in enabling evidence-supported decision-making for complex or borderline patients, helping

---

<!-- Page 28 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
the framework recommend the most appropriate treatment in scenarios where static reasoning 
alone may be insufficient. 
MA-RAG: the multi-agent framework with retrieval-augmented generation; MA-Only: the multi-agent framework without 
retrieval-augmented generation. 
 
 
Fig. 6 Clinical evaluation metrics of treatment recommendations across frameworks in the 
two centers. 
Clinical evaluation metrics were compared among the Baseline, the multi-agent framework 
without retrieval-augmented generation (MA-Only), and the multi-agent framework with 
retrieval-augmented generation (MA-RAG) frameworks in Center 1 and Center 2. Panels (a, b) 
show mean quality score, (c, d) zero-risk rate, (e, f) mean risk score, and (g, h) hallucination-free 
rate; the left column corresponds to Center 1 and the right column to Center 2. Points indicate 
metric estimates and horizontal error bars indicate 95% confidence intervals. Relative to 
Baseline, both multi-agent frameworks generally showed higher quality scores, higher zero-risk 
rates, and higher hallucination-free rates across centers. Mean risk score decreased in Center 1 
for both MA-Only and MA-RAG, whereas in Center 2 the reduction was observed for MA-Only 
but not for MA-RAG. 
 
 
Fig. 7 Performance of the multimodal large language model (MLLM)-based imaging analysis 
module across AIS-related subtasks and an illustrative case. 
(a–c), Confusion matrices for non-contrast computed tomography (NCCT) haemorrhage screening, 
computed tomography angiography (CTA) large-vessel occlusion detection, and computed 
tomography perfusion (CTP) perfusion-deficit identification, respectively. Numbers indicate case 
counts, with percentages shown in parentheses. Overall accuracy (ACC) is shown above each 
panel. (d–f), Radar plots summarizing accuracy, sensitivity (SEN), specificity (SPE), positive 
predictive value (PPV), negative predictive value (NPV), F1 score, and balanced accuracy for the 
three corresponding subtasks. (h), Representative case showing multi-agent interpretation of

---

<!-- Page 29 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
NCCT, CTA and CTP, together with the patient information and the final decision-physician output 
supporting mechanical thrombectomy.

---

<!-- Page 30 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
Table 1. Baseline characteristics and cohort composition of the two-center study population. 
Variable 
Cohort A 
(Center A) 
Cohort B 
(Center B) 
Overall 
Number, n 
1034 
624 
1658 
Age, years (mean±s.d.) 
70.31 ± 13.04 
66.24 ± 11.63 
68.77 ± 12.68 
Male/Female, n (%) 
642/392 
(62.09/37.91%) 
421/203 
(67.47/32.53%) 
1063/595 
(64.11/35.89%) 
NIHSS 
7.92 ± 8.84 
6.28 ± 7.05 
7.38 ± 8.32 
Onset-to-presentation time, h; 
median (IQR) 
6.0 (3.0-23.0) 
6.0 (2.5-24.0) 
6.0 (3.0-24.0) 
Disease category, n (%) 
 
 
 
AIS 
992 (95.94%) 
532 (85.26%) 
1524 (91.92%) 
Intracerebral hemorrhage 
18 (1.74%) 
38 (6.09%) 
56 (3.38%) 
Epilepsy 
3 (0.29%) 
12 (1.92%) 
15 (0.90%) 
Intracranial aneurysm 
5 (0.48%) 
3 (0.48%) 
8 (0.48%) 
Transient ischemic attack 
6 (0.58%) 
16 (2.56%) 
22 (1.33%) 
Other non-AIS neurological 
disorders 
10 (1.83%) 
23 (3.69%) 
33 (1.99%) 
AIS treatment, n (%) 
 
 
 
Intravenous thrombolysis 
118 (11.86%) 
113 (21.24%) 
231 (15.13%) 
Mechanical thrombectomy** 
290 (29.15%) 
116 (21.80%) 
406 (26.59%) 
Standard medical management 
587 (58.99%) 
303 (56.95%) 
890 (58.28%) 
Culprit vessel, n (%) 
 
 
 
LVO 
438 (42.36%) 
216 (34.62%) 
654 (39.45%) 
Aneurysm 
5 (0.48%) 
3 (0.48%) 
8 (0.48%) 
Non-LVO 
591 (57.16%) 
405 (64.90%) 
996 (60.07%)

---

<!-- Page 31 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
The study included 1,658 patients from two centers. AIS accounted for most cases in both 
cohorts, with standard medical management being the most common treatment strategy. Non-large-vessel occlusion (LVO) cases were more frequent than LVO cases overall. Inter-center 
differences in age, disease composition and treatment distribution were observed.

---

<!-- Page 32 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
 
Table 2. Comparison of clinical evaluation metrics across centers and model frameworks. 
 
 
 
 
 
 
 
 
 
 
 
 
 
Centers Models 
Mean Quality 
Scores 
Zero-risk Rates 
Mean Risk Scores 
Hallucination-free 
Rates 
Value (95% 
CI) 
P 
value 
Value (95% 
CI) 
P 
value 
Value (95% 
CI) 
P 
value 
Value (95% 
CI) 
P value 
Center 
1 
Baseline 
3.02 
(2.94–3.09) 
Ref. 
77.56% 
(74.92–
80.00%) 
Ref. 
0.25 
(0.22–0.28) 
Ref. 
63.25% 
(60.27–
66.13%) 
Ref. 
MA-Only 
3.45 
(3.37–3.53) <0.001 
84.53% 
(82.19–
86.59%) 
<0.001 
0.18 
(0.12–0.24) 0.041 
75.24% 
(72.44–
77.86%) 
<0.001 
MA-RAG 
3.78 
(3.70–3.86) <0.001 
86.26% 
(84.03–
88.19%) 
<0.001 
0.15 
(0.07–0.23) 0.022 
82.50% 
(80.00–
84.71%) 
<0.001 
Center 
2 
Baseline 
3.31 
(3.21–3.41) 
Ref. 
78.37% 
(74.97–
81.42%) 
Ref. 
0.24 
(0.20–0.28) 
Ref. 
62.98% 
(59.12–
66.68%) 
Ref. 
MA-Only 
4.17 
(4.12–4.22) <0.001 
89.26% 
(86.52–
91.48%) 
<0.001 
0.18 
(0.11–0.25) 0.145 
100% 
(99.39–
100.0%) 
<0.001 
MA-RAG 
4.21 
(4.12–4.30) <0.001 
85.26% 
(82.18–
87.81%) 
0.002 
0.24 
(0.20–0.28) 1.000 
99.68% 
(98.76–
99.93%) 
<0.001

---

<!-- Page 33 -->

ARTICLE IN PRESS
ARTICLE IN PRESS
 
 
 
 
 
 
 
 
 
Mean quality score, zero-risk rate, mean risk score and hallucination-free rate are shown for the 
Baseline, the multi-agent framework without retrieval-augmented generation (MA-Only), and 
the multi-agent framework with retrieval-augmented generation (MA-RAG) frameworks in 
Center 1 and Center 2. Values in parentheses indicate 95% confidence intervals (CIs). P values 
represent pairwise comparisons with the immediately preceding model within each center; “Ref.” 
denotes the reference group. Higher quality, zero-risk and hallucination-free values and lower 
risk scores indicate better performance.

---

<!-- Page 34 -->

ARTICLE IN PRESS
ARTICLE IN PRESS

---

<!-- Page 35 -->

ARTICLE IN PRESS
ARTICLE IN PRESS

---

<!-- Page 36 -->

ARTICLE IN PRESS
ARTICLE IN PRESS

---

<!-- Page 37 -->

ARTICLE IN PRESS
ARTICLE IN PRESS

---

<!-- Page 38 -->

ARTICLE IN PRESS
ARTICLE IN PRESS

---

<!-- Page 39 -->

ARTICLE IN PRESS
ARTICLE IN PRESS

---

<!-- Page 40 -->

ARTICLE IN PRESS
ARTICLE IN PRESS

---
