---
title: "Quality optimization with low positive factual hallucination for the HPI in hyperthyroidism admission notes using multi agent LLM with RAG"
first_author: "Zeng"
year: 2026
doi: "10.1038/s41746-026-03321-x"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0106_Zeng_2026_quality_optimization_with_low_positive_factual_hallucination_for_the_hpi_in_hyperthyroidism_admission_notes_using_multi_agent.pdf"
total_pages: 11
---

# Quality optimization with low positive factual hallucination for the HPI in hyperthyroidism admission notes using multi agent LLM with RAG

**Authors/First Author:** Zeng  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41746-026-03321-x  
**Source PDF:** [R0106_Zeng_2026_quality_optimization_with_low_positive_factual_hallucination_for_the_hpi_in_hyperthyroidism_admission_notes_using_multi_agent.pdf](../pdf/R0106_Zeng_2026_quality_optimization_with_low_positive_factual_hallucination_for_the_hpi_in_hyperthyroidism_admission_notes_using_multi_agent.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
Article in Press
https://doi.org/10.1038/s41746-026-03321-x
Quality optimization with low positive
factual hallucination for the HPI in
hyperthyroidism admission notes using
multi agent LLM with RAG
Check for updates
Qingya Zeng1,2,6, Huiyu Lan1,2,6, Hang lv3,6, Jing Lin
1,2, Pengxiang Zhan3, Binteng Cai3, Yacong Yang3,
Ji Huang4,5, Lan Lin4,5, Yan Chen1,2, XiongfengChen
1,2, Wei Lin
1,2
, Yanchao Tan3
& Gang Chen1,2
Admission note quality affects clinical safety and research reliability, yet resident drafts often suffer
from missing information, unclear logic, and other issues, requiring time-consuming manual review.
Current large language models (LLMs) focus on text generation or formatting correction but rarely
optimize clinical logic or mitigate hallucinations in specialized notes. We developed HQ-ANR (High-Quality Admission Note Reﬁnement), a hyperthyroidism-speciﬁc quality-control model that integrates
multi-agent collaboration with diagnosis-driven retrieval augmented generation (RAG) to optimize the
History of Present Illness (HPI) in admission notes. Built on a general-purpose LLM (Qwen3-32B), HQ-ANR anchors generation to a dual-source knowledge base (guidelines and expert notes) and employs
specialized agents for symptoms, examinations, and treatments. In a blinded evaluation of 30
resident-drafted hyperthyroidism notes, HQ-ANR signiﬁcantly improved median Physician
Documentation Quality Instrument (PDQI-9) scores (from 39.00 to 42.00) and reduced the
hallucination rate (positive factual hallucinations only) to 6.67%, compared to 26.67% for a general
LLM with chain-of-thought (CoT) prompting. Efﬁciency analysis showed HQ-ANR reduced physician
reﬁnement time by an average of 112.9 s per note (p < 0.001). These results demonstrate that
augmenting a general LLM with external knowledge and a multi-agent framework can achieve reliable,
in-depth optimization of clinical notes without expensive vertical training, offering a practical pathway
toward intelligent, safe documentation quality control and reducing physician documentation burden.
Hyperthyroidism is a common endocrine disorder marked by excessive
thyroid hormone secretion. In iodine-sufﬁcient regions, clinical prevalence
is about 0.5%, with an annual incidence of approximately 50 per 100,000,
mostcommonlyduetoGraves’disease.Iniodine-deﬁcientareas,prevalence
can reach 10–15%, with toxic multinodular goiter being more frequent1. In
China, a multicenter studyreported a hyperthyroidismprevalence of 0.78%,
of which Graves’ disease accounted for 0.53%2. Untreated hyperthyroidism
can lead to serious complications including atrial ﬁbrillation, heart failure,
stroke, osteoporosis, and adverse pregnancy outcomes1–3. Patients with
clinical hyperthyroidism face a 35–400% increase in all-cause mortality and
about 20% higher cardiovascular mortality risk compared to euthyroid
individuals3. Complications such as atrial ﬁbrillation, heart failure, thyr-otoxic periodic paralysis, and thyroid storm further raise mortality and
cardiovascular event rates, highlighting the importance of early diagnosis
and standardized management4,5.
Electronic Medical Records (EMRs) serve as essential digital reposi-tories of patient health information, supporting clinical care, research, and
legal protection6,7. They can enhance clinical evaluation, ensure accuracy in
documenting medical history and treatments, and contribute to improved
healthcare quality8. Evidence links EMR use to greater nursing efﬁciency,
1Shengli Clinical Medical College, Fujian Medical University, Fuzhou, PR China. 2Department of Endocrinology, Fuzhou University Afﬁliated Provincial Hospital,
Fuzhou, PR China. 3College of Computer and Data Science, Fuzhou University, Fuzhou, PR China. 4Information Management Center, Fuzhou University Afﬁliated
Provincial Hospital, Fuzhou, PR China. 5Fujian Provincial Key Laboratory of Medical Big Data Engineering, Fuzhou, PR China. 6These authors contributed equally:
Qingya Zeng, Huiyu Lan, Hang lv.
e-mail: caolalin0929@163.com; yctan@fzu.edu.cn; chengangfj@163.com
npj Digital Medicine
Article in Press
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

fewer medical errors, and better patient outcomes9. As secondary data
sources, EMRs offer broad coverage, low cost, and high accessibility, aiding
healthcare quality and economics research9. However, their value depends
heavily on data quality10,11, and truly high-quality EMR data remain
limited12, often suffering from incompleteness, inconsistency, and factual
errors that undermine patient safety and research validity13. Additionally,
usability issues with EMR systems—including functional constraints, sub-optimal information organization and display, and poor integration into
clinical workﬂows14—increase clinician documentation burden and cogni-tive load, contributing to burnout, reducing patient communication time,
and negatively affecting care quality and safety15–17. While interventions like
scribe support, system redesign, workﬂow optimization, and adoption of
artiﬁcial intelligence (AI) technologies may help alleviate some of this
burden18, the quality of the medical record content itself remains proble-matic. Admission notes, in particular, as key records in the diagnostic and
treatment process, directly impact the accuracy and safety of subsequent
clinical activities. Physician notes often omit key details (e.g., chief com-plaint, medication lists, symptoms and signs), overuse copy-paste or tem-platesleadingtoredundancyanderror,andsufferfrompoorformattingand
readability8,19. Correcting these issues currently relies on time-intensive
manual review by senior physicians—a process that lacks standardization,
varies by reviewer, and adds to clinical workload. For complex admission
notes, quality control is especially expertise-heavy and time-consuming,
becoming a critical workﬂow bottleneck.
Large Language Models (LLMs) exhibit strong capabilities in transla-tion, question answering, text generation and summarization, information
extraction,reportdrafting,anddiagnosticsupport20–22,offeringnewavenues
formedicalrecord quality control. Intextgeneration,theyhave beenused to
draft attending physician notes, handoff notes, progress reports, and
clinician–patient dialogs16,23,24, generating admission and discharge sum-maries from hospital data via prompting or ﬁne‑tuning25–27, and creating
radiology reports from imaging descriptions16,28, sometimes matching or
surpassing expert performance and reducing documentation burden and
improving efﬁciency to refocus effort on direct clinical care16,23–26. In quality
control, LLMs have been employed to ensure completeness and compliance
in nursing documentation29, proofread clinical notes for spelling, abbre-viations, and grammar30,31, detect errors in diagnosis, treatment, and
management32,andcorrectexpressionmistakesinradiologyreports,suchas
omissions, insertions, or left‑right confusion33–36. However, LLM-generated
content remains constrained by input completeness and often exhibits
omissions, inaccuracies, or redundancy23–26. These issues arise from fun-damental clinical limitations: training data may be incomplete or biased,
leading to factual errors37; more critically, models can generate unfounded
“hallucinations,” posing tangible risks to clinical decisions38. Additionally,
their “black box” nature limits interpretability, hindering trust in medical
settings22. To ensure reliability, more sophisticated prompting strategies,
retrieval-augmented generation (RAG), model ﬁne-tuning, or human-in-the-loop (HITL) review are often required23–26. RAG integrates LLM gen-eration with retrieval from external knowledge sources, reducing halluci-nations and improving accuracy and traceability39,40—making it well-suited
to clinical medicine41,42. Multi-agent frameworks, which coordinate spe-cialized modules to simulate multidisciplinary reasoning, further improve
performance in complex tasks and have been applied to radiology report
generation43, risk assessment for neurodegenerative diseases44, and opti-mization of medical orders45.
In summary, despite advancesin AI-assisted note generation and basic
quality control, admission notes for specialized conditions like hyperthyr-oidism still exhibit inconsistent quality, rely heavily on manual review, and
lack models capable of systematically optimizing intrinsic clinical logic.
Therefore, this study aims to develop a multi-agent, diagnosis-driven RAG
model to automatically reﬁne the HPI section of resident-drafted hyper-thyroidism admission notes into high-quality, guideline-aligned docu-ments, with the goals of reducing senior physician workload and enhancing
documentation quality and clinical safety.
Results
Study cohort
For model validation and performance evaluation, 30 resident‑drafted
hyperthyroidism admission notes requiring optimization were collected.
The cases included 4 with uncomplicated hyperthyroidism, 5 with Graves’
ophthalmopathy, 6 with hyperthyroid heart disease, 4 with granulocyto-penia, 3 with hypokalemic periodic paralysis, 3 with abnormal liver func-tion, 3 with thyroid storm, 1 case combining ophthalmopathy and heart
disease, and 1 case combining ophthalmopathy and thyroid storm.
Documentation quality
Based on the PDQI‑9 assessment, both models signiﬁcantly improved note
quality (Table 1 and Fig. 1). HQ‑ANR raised the median total score to 42.00
(interquartile range [IQR]: 41.00–43.00) from the original median of 39.00
(IQR: 37.13–40.88) (P < 0.001), while CoT Prompt increased it to 41.00
(IQR: 39.63–42.38) (P < 0.001). HQ‑ANR achieved a signiﬁcantly greater
improvement compared to CoT Prompt (P < 0.001), demonstrating
meaningful differences in quality enhancement across optimization stra-tegies. Inter‑rater agreement for PDQI‑9 total scores was moderate to good
acrossallconditions.Theintraclasscorrelation coefﬁcient (ICC) for original
notes was 0.650 (95% CI: 0.388–0.815). For notes processed by different
models, the ICC values were 0.613 (95% CI: 0.333–0.794) for HQ‑ANR,
0.674 (95% CI: 0.418–0.831) for CoT Prompt, 0.719 (95% CI: 0.445–0.863)
for Ablated Agent, and 0.601 (95% CI: 0.199–0.809) for Ablated RAG (all
P < 0.001). Pearson correlation coefﬁcients followed a similar pattern: 0.828
(95% CI: 0.666–0.915) for original notes, and 0.632 (95% CI: 0.352–0.808),
0.695 (95% CI: 0.446–0.844), 0.758 (95% CI: 0.547–0.878), and 0.686 (95%
CI: 0.433–0.839) for HQ‑ANR, CoT Prompt, Ablated Agent, and Ablated
RAG, respectively (all P < 0.001).
AcrossPDQI-9dimensions,theCoTPromptmodelyieldedsigniﬁcant
improvements in “Thorough” (P < 0.001), “Useful” (P < 0.001), “Compre-hensible” (P = 0.031), “Synthesized” (P = 0.002), and “Succinct” (P < 0.001).
However, it also showed a signiﬁcant decline in the critical dimension of
“Accurate” (P = 0.014), suggesting that general-purpose models may
expand content coverage while failing to ensure factual correctness and
introducing errors or uncertainty. In contrast, HQ-ANR demonstrated a
more balanced optimization proﬁle (Fig. 1), with signiﬁcant gains in
“Useful” (P < 0.001), “Thorough” (P < 0.001), “Synthesized” (P < 0.001),
and “Comprehensible” (P = 0.012), while maintaining high “Accurate
(P = 0.783),” reﬂecting the maturity of specialized optimization in medical
text processing. Notably, HQ-ANR showed a slightly lower score in
“InternallyConsistent”(P = 0.071)comparedwithoriginalnotes,indicating
room for further improvement in consistency checks across sections.
Between-model comparisons showed that HQ-ANR signiﬁcantly out-performed CoT Prompt model in “Accurate” (P = 0.022), “Useful”
(P = 0.002), and “Thorough” (P = 0.002). However, CoT Prompt model
achieved signiﬁcantly greater improvement in “Succinct” (P = 0.020) and
“Internally Consistent” (P = 0.028), while HQ-ANR declined in this
dimension compared to the original notes.
As shown in Supplementary Table 1, the Ablated RAG model main-tained signiﬁcant improvements over the original notes in “Thorough”
(P < 0.001) and “Useful” (P < 0.001), but exhibited substantial declines
compared with the full HQ‑ANR system across multiple dimensions,
including “Accurate” (P = 0.025), “Thorough” (P = 0.019), “Useful”
(P < 0.001), “Succinct” (P = 0.001), and “Synthesized” (P < 0.001). The total
score also dropped signiﬁcantly from 41.88 to 40.32 (P < 0.001). No sig-niﬁcant differences were observed in “Organized” (P = 0.234), “Compre-hensible” (P = 0.424), or “InternallyConsistent”(P = 0.175) betweenthefull
and ablated models.
As shown in Supplementary Table 2, the Ablated Agent model
(without multi‑agent decomposition) achieved only modest improvements
over the original notes, with a signiﬁcant gain in “Useful” (P = 0.026) but no
signiﬁcantimprovementin“Thorough”(P = 0.181).“InternallyConsistent”
showed no signiﬁcant difference from the original notes (P = 0.129). Its
performance was inferior to the full HQ‑ANR system in “Thorough”
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 3 -->

(P < 0.001), “Useful” (P < 0.001), and “Synthesized” (P < 0.001), while no
signiﬁcant differences were observed in “Comprehensible” (P = 0.281),
“Organized” (P = 0.073), “Succinct” (P = 0.078), or “Accurate” (P = 0.665).
Total score dropped signiﬁcantly from 41.88 to 39.37 (P < 0.001).
Hallucinations and safety
We systematically evaluated hallucination rates (positive factual halluci-nations only) and their potential harm in outputs from both models (Fig. 2).
HQ‑ANR exhibited a hallucination rate of only 6.67% (2/30), with both
hallucinations classiﬁed as low‑likelihood, one mild and the other harmless.
In contrast, the CoT Prompt model had a hallucination rate of 26.67% (8/
30). Among these, 6.67% (2/30) were high‑likelihood and 20% (6/30)
low‑likelihood. Regarding severity, CoT Prompt outputs included 6.67% (2/
30) moderate, 13.33% (4/30) mild, and 6.67% (2/30) none harm. The
remaining 22 (73.33%) notes contained no hallucinations and were there-fore also categorized as no harm.
Detailed analysis of the 10 independent hallucinations generated by
CoT Prompt (Table 2) showed that 2 (20%) were classiﬁed as no harm,
involving omissions of non‑critical clinical information that did not affect
diagnosis or treatment. The majority (6/10, 60%) were mild, primarily
involving additions of non‑critical symptoms or medication details, or
omission of a time point in the disease timeline—errorsthat did not alter the
main care trajectory. The remaining 2 hallucination (20%) were moderate,
involving addition of a critical medication dose or timeline confusion that
could potentially mislead clinical decision‑making.
For the ablationexperiments, the hallucination rateswere 23.3%(7/30)
for Ablated RAG and 6.67% (2/30) for Ablated Agent. The detailed dis-tributions of harm likelihood and severity are presented in Supplementary
Table 3.
Inter-rater agreement for hallucination identiﬁcation and grading was
good to excellent across all conditions. For the CoT Prompt model, the ICC
for hallucination counts was 0.954 (95% CI: 0.906–0.978), with weighted κ
values of 0.941 (95% CI: 0.857–1.000) for harm likelihood and 0.942 (95%
CI: 0.858–1.000) for severity. For the Ablated Agent model, the ICC was
0.659 (95% CI: 0.400–0.821), with weighted κ values of 0.651 (95% CI:
0.481–0.822) for harm likelihood and 1.000 (95% CI: 1.000–1.000) for
severity. For the Ablated RAG model, the ICC was 1.000 (95% CI:
1.000–1.000), with weighted κ values of 0.921 (95% CI: 0.825–1.000) for
harm likelihood and 0.843 (95% CI: 0.713–0.973) for severity.
Efﬁciency
We evaluated the time-saving effect of both models by recording physician
reﬁnement time for original and model-optimized notes (Table 3). The
mean reﬁnement time for original notes was 216.3 ± 67.1 s. HQ-ANR
reduced the mean reﬁnement time to 103.3 ± 24.9 s, saving 112.9 s (95% CI:
93.2–132.7 s, 52.2% efﬁciency gain, p < 0.001). CoT Prompt reduced the
mean reﬁnement time to 141.5 ± 48.5 s, saving 74.7 s (95% CI: 62.8–87.7 s,
34.6% efﬁciency gain, p < 0.001). Compared directly, HQ-ANR saved an
additional 38.2 s (95% CI: 26.5–49.9 s, 17.7% relative improvement) over
CoT Prompt (p < 0.001).
Discussion
This study developed and validated HQ-ANR, an intelligent quality control
and optimization model for hyperthyroidism admission notes based on
multi-agent collaboration and diagnosis-driven RAG. Clinical evaluation
demonstrated that, compared with a general-purpose LLM (Qwen3-32B)
enhanced with CoT prompting, HQ-ANR achieved signiﬁcantly higher
PDQI-9 scores, indicating advantages in improving intrinsic documenta-tion quality, such as clinical logic and normative completeness. Notably,
these quality gains did not come at the expense of accuracy, and the model’s
low hallucination rate supports the clinical safety of its outputs. Efﬁciency
analysis further demonstrated that HQ-ANR signiﬁcantly reduced physi-cian reﬁnement time, which may help alleviate physician documentation
burden.
Table 1 | Comparison of PDQI-9 scores before and after processing by different models
Dimension
Original Note (n = 30)
CoT Prompt (n = 30)
HQ-ANR (n = 30)
Between-model comparison
Mean
(SD)
Median
(IQR)
Mean
(SD)
Median
(IQR)
Effect size
p-valuea
Mean
(SD)
Median
(IQR)
Effect size
p-valuea
p-valueb
Up-to-date
4.98 (0.09)
5.00 (5–5)
4.98 (0.09)
5 (5-5)
—
—
4.98 (0.09)
5.00 (5–5)
—
—
—
Accurate
4.90 (0.28)
5.00 (5–5)
4.60 (0.62)
5 (4.13–5)
r = 0.45
0.014
4.88 (0.28)
5.00 (5–5)
r = 0.05
0.783
0.022
Thorough
3.18 (1.06)
3.25 (2.5–4)
3.63 (1.02)
4 (2.63–4.5)
r = 0.61
<0.001
3.98 (0.77)
4.00 (3.5–4.5)
r = 0.73
<0.001
0.002
Useful
2.77 (0.85)
2.5 (2.0–3.38)
3.63 (0.76)
3.75 (3–4.38)
r = 0.86
<0.001
4.18 (0.61)
4.00 (4–4.5)
r = 0.80
<0.001
0.002
Organized
4.88 (0.34)
5.00 (5–5)
4.85 (0.35)
5 (5–5)
r = 0.10
0.586
4.93 (0.22)
5.00 (5–5)
r = 0.15
0.408
0.187
Comprehensible
4.70 (0.52)
5.00 (4.25–5)
4.92 (0.27)
5 (5–5)
r = 0.39
0.031
4.97 (0.13)
5.00 (5–5)
r = 0.46
0.012
0.408
Succinct
4.23 (0.45)
4.00 (4–4.5)
4.63 (0.43)
4.75 (4.5–5)
r = 0.64
<0.001
4.43 (0.41)
4.50 (4–4.5)
r = 0.58
0.002
0.020
Synthesized
4.60 (0.31)
4.50 (4.5–5)
4.82 (0.28)
5 (4.5–5)
r = 0.56
0.002
4.92 (0.23)
5.00 (5–5)
r = 0.75
<0.001
0.066
Internally Consistent
4.78 (0.45)
5.00 (4.63–5)
4.82 (0.36)
5 (4.63–5)
r = 0.10
0.572
4.60 (0.50)
5.00 (4.13–5)
r = 0.33
0.071
0.028
Total score
39.03 (1.96)
39.00 (37.13–40.88)
40.88 (1.85)
41.00
(39.63–42.38)
d = 1.48
<0.001
41.88 (1.32)
42.00 (41–43)
d = 1.65
<0.001
<0.001
IQR interquartile range, SD standard deviation, CoT chain-of-thought, HQ-ANR high-quality admission note reﬁnement.
aCompared with original note (paired t‑test or Wilcoxon signed‑rank test); p < 0.05 considered signiﬁcant.
bCompared between HQ‑ANR and CoT Prompt outputs (paired t‑test or Wilcoxon signed‑rank test); p < 0.05 considered signiﬁcant.
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 4 -->

Current AI applications in clinical documentation predominantly
focus on text generation to support decision‑making and reduce doc-umentation burden16,23–28,46–48, as well as on quality control targeting struc-ture, terminology, grammar, and detection or correction of speciﬁc factual
errors29–36. While these efforts improve efﬁciency, formatting, and factual
accuracy, they primarily perform content summarization or error correc-tion at the document level, without systematically addressing deeper aspects
of note quality—such as clinical logic, narrative coherence, or alignment
with therapeutic guidelines. This study therefore shifts the focus from
commonly explored automated note generation or correction of normative
issues to the deep optimization and standardization of the intrinsic clinical
quality of medical notes, aiming to ﬁll this gap in the literature. The results
show that HQ-ANR achieved signiﬁcant improvements in “Useful,”
“Thorough,” and “Synthesized”—dimensions that reﬂect clinical logic,
normative completeness, and integration of clinical information—demon-strating its effectiveness in optimizing the intrinsic quality of medical notes.
It is worth noting that the total score gain was predominantly driven by
improvements in “Useful” and “Thorough,” the two dimensions with the
lowest baselines, while other dimensions were already near ceiling in the
original notes. This distribution does not diminish the clinical relevance of
the improvement, since “Thorough” ensures a complete narrative frame-work covering the full clinical course and “Useful” provides precise,
actionable information that directly supports clinical decision-making.
General‑purpose LLMs are constrained by hallucinations that limit
their direct clinical use. Although strategies such as CoT prompting can
improvelogicalcoherence,ourresultsshowthataCoT‑basedgeneralmodel
canstillproduceahallucinationrateashighas26.67%,includingerrorswith
mild‑to‑moderate clinical harm. And we attribute the longer physician
reﬁnement time for CoT-prompted outputs to this higher hallucination
rate, as hallucinations likely require more extensive manual correction and
veriﬁcation. Prompt engineering effectiveness heavily depends on prompt
quality and professional design49. Because clinical presentations and quality
standards vary across diseases, prompts require specialty‑speciﬁc tuning,
which introduces variability and expertise dependence50. This compromises
result stability, reproducibility, and scalable clinical adoption. In contrast,
HQ-ANR shows clear advantages in understanding clinical logic, ensuring
information completeness and accuracy, and substantially lowering hallu-cination rates. The diagnosis-driven RAG anchors generation to external
knowledge sources, reducing factual errors and improving traceability51,52.
The multi-agent framework decomposes quality-control tasks into specia-lizedoptimizations,mitigating single-model cognitive biases and enhancing
consistency in complex clinical reasoning53. Ablation experiments further
supported these architectural choices: removing RAG led to a notable
increase in hallucinations and a slight decline in factual accuracy, indicating
that retrieval provides essential content anchors and normative constraints
beyond the template and prompt rules alone. Replacing multi-agent
decomposition
with
a
single-pass
baseline
resulted
in
minimal
Fig. 1 | Radar plot comparison of PDQI-9 dimension scores. This ﬁgure presents a
comparative visualization of PDQI‑9 scores across the nine quality dimensions for
the original notes and the notes optimized by the CoT Prompt and HQ-ANR
models. Each axis represents one quality dimension, with scores ranging from the
minimum (1) at the center to the maximum (5) toward the outer edge. HQ-ANR
high-quality admission note reﬁnement, CoT chain-of-thought, PDQI-9 physician
documentation quality instrument.
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 5 -->

modiﬁcations and consequently low hallucinations, but also limited opti-mization depth, suggesting that task decomposition enables more thorough
optimization. Notably, the low hallucination rate in the single-pass condi-tion did not reﬂect effective RAG utilization; rather, the retrieval instruction
was embedded among multiple competing tasks within a single generation,
leading the model to adopt a conservative strategy with minimal mod-iﬁcations. Conversely, the multi-agent pipeline without RAG performed
deeper rewriting but produced a substantially higher hallucination rate,
indicating that without factual anchoring, the rewriting process becomes
unsafe. These ablation results reveal distinct contributions of the two
components to different outcomes. RAG is the primary driver of halluci-nation suppression, as its presence consistently reduced hallucination rates
regardless of whether the multi-agent architecture was present. In contrast,
the PDQI-9 quality gain required both components, as neither alone
achieved the level of improvement seen with their combination. This sug-gests that a powerful rewriting system without external constraints can be
clinically unsafe, but when properly anchored, it can achieve signiﬁcant
improvements. This demonstrates that professional-grade reliability in
specialized tasks can be achieved not through costly vertical model training,
but via external knowledge augmentation and architectural optimization of
general-purpose models. Moreover, the framework exhibits potential gen-eralizability and transferability: updating the knowledge base extends it to
other diseases, and adjusting templates adapts it to various document types,
providing a feasible path toward a versatile clinical documentation quality-control platform that could unlock deeper value from medical data.
HQ-ANR enables the automatic conversion of resident-drafted notes
into standardized, high-quality documents. By reducing the time senior
physicians need to spend on reviewing and revising admission notes, the
model could potentially allow them to focus more on complex clinical
decisions and patient communication, which may help improve care efﬁ-ciency and mitigate burnout54,55. The model also offers junior physicians
real-time, context-sensitive writing assistance, helping them avoid common
omissions and promoting the development of clinical reasoning and doc-umentation skills through standardized examples.
However, this study has several limitations. Validation used sin-gle‑center retrospective data, which may introduce selection bias. The
reported effect sizes were derived from a cohort of 30 notes and two raters,
and may vary across re‑evaluations. Additionally, this study focused
exclusively on hyperthyroidism admission notes. While the current vali-dation does not directly establish generalizability to other diseases or note
types, the proposed framework is not inherently disease-speciﬁc. Rather, its
applicability depends on the underlying knowledge base and structured
templates, which can be adapted to other clinical scenarios in future studies.
While the multi‑agent framework improves task‑speciﬁc handling, global
narrative consistency requires further reﬁnement. Within the multi-agent
pipeline, RAG substantially reduced hallucinations, but residual cases
occurred, likely due to knowledge‑base gaps, imperfect retrieval or sto-chastic variation in model generation. These limitations are detectable and
correctable through manual review. The HITL paradigm remains crucial in
medical AI, ensuring systems operate under expert oversight to balance
efﬁciency with clinical accountability, thereby mitigating risks of errors,
hallucinations, and bias52,56. Therefore, HQ‑ANR is positioned as an assis-tive quality‑control tool that provides standardized draft notes for review,
reduces note‑quality variability, improves quality control efﬁciency, and
Fig. 2 | Distribution of hallucination‑related risk across models. This ﬁgure
compares the (a) harm likelihood (low, medium, high) and (b) harm severity (none,
mild, moderate, severe, death) of hallucinations identiﬁed in notes processed by
HQ‑ANR and the general‑purpose LLM with CoT prompting. Stacked bar segments
represent the proportion of notes (n = 30 per model) in each risk category. The
“None” category in (b) includes notes with hallucinations that caused no harm as
well as notes without any hallucinations. HQ-ANR: High-Quality Admission Note
Reﬁnement. LLM large language model, CoT chain-of-thought.
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 6 -->

supports—rather than replaces—clinical judgment. Additionally, the
completeness gains reported in this study are primarily normative. While
the modeldoesnotdirectlyrecover uncollected patient-speciﬁc information
(which would risk hallucinations), the highlighted supplementation of
negative symptoms and “XX” placeholders can prompt clinicians to com-plete potential gaps, indirectly facilitating informational completeness. The
low hallucination rate reported in this study reﬂects only positive factual
errorsandexcludessupplementednegativesymptoms,whichweredesigned
as suggestions for physician review. Under a strict interpretation that counts
such negatives as hallucinations, the rates would be 80.0% (24/30) for HQ-ANR and 93.3% (28/30) for CoT. This distinction is worth noting, as sup-plemented negatives, even if unveriﬁed, are presented as revisable sugges-tions rather than established facts, whereas positive factual errors are more
directly misleading. Nevertheless, in this retrospective design, the reviewing
clinicians could not conﬁrm supplemented negatives with the patient, and
even in deployment, clinicians may approve such statements without
independent conﬁrmation. A more robust approach would be to present
such suggested negatives in a conﬁrm-me format (e.g., “[conﬁrm: denies
palpitations]”) rather than as ﬁnished sentences, reducing the risk of
inadvertent acceptance as conﬁrmed facts. The original PDQI-9 has
demonstratedgoodpsychometricpropertiesinpriorwork.Althoughwedid
not
directly
evaluate
the
content
or
construct
validity
of
our
hyperthyroidism-speciﬁc adaptation, the inter-rater reliability we observed
for the modiﬁed version was good, providing indirect evidence of its relia-bility in this speciﬁc context. A small number of ablated outputs may have
remained structurally distinguishable despite random relabeling, repre-senting a residual limitation of the blinding procedure. Finally, our metrics
rely on a single generation per note. Given the stochastic nature of LLMs,
repeated generations could yield different outputs, particularly for rare
events like the 6.67% hallucination rate. Future work will quantify this
variability by running multiple generations per note.
Future work should prioritize validation across diverse clinical sce-narios and specialties to establish robustness and generalizability, ideally
through multicenter prospective studies in real-world, mixed-diagnosis
settings. Integration into clinical workﬂows, including deployment within
EMR systems, will be essential to assess impact on efﬁciency, user accep-tance, and care quality. From an implementation perspective, clinician-facing interfaces with transparent edit suggestions and evidence traceability
will be important to support adoption. Technical improvements should
focus on enhancing agent reasoning and cross‑validation, dynamically
expanding and updating the knowledge base, optimizing retrieval and
generation52, and adding hallucination detection and correction modules57.
Extending the framework to other diseases and document types will be
essential to evaluate its potential as a generalizable platform for clinical
documentation quality control. If successfully translated, such systems may
also enable the generation of higher-quality structured clinical data, with
downstream beneﬁts for clinical research and healthcare management,
although this remains to be demonstrated.
Table 3 | Comparison of note reﬁnement time before and after
model optimization (n = 30)
Note
Mean (SD) (s)
Time saved (s)
(95% CI)
Efﬁciency gain
% (95% CI)
p-value
Original
216.3 ± 67.1
/
/
/
CoT Prompt
141.5 ± 48.5
74.7 (62.8–87.7)
34.6 (29.0–40.6)
<0.001a
HQ-ANR
103.3 ± 24.9
112.9
(93.2–132.7)
52.2 (43.1–61.4)
<0.001a
HQ-ANR vs.
CoT Prompt
/
38.2 (26.5–49.9)
17.7 (12.2–23.1)
<0.001b
CoT chain-of-thought, HQ-ANR high-quality admission note reﬁnement, SD standard deviation, CI
Conﬁdence interval.
aCompared with original note (paired t-test).
bCompared between HQ-ANR and CoT Prompt (paired t-test); p < 0.05 considered signiﬁcant.
Table 2 | Distribution of hallucinations by harm likelihood and severity in CoT prompt outputs
Harm likelihood
Harm severity
No. (%)
Hallucination content
Hallucination instancesa (n = 10)
Notes affectedb (n = 30)
Low
None
2 (20)
2 (7)
Omission of non-critical clinical information that did not affect diagnosis or treatment
Low
Mild
5 (50)
4 (13)
Addition of non‑critical hyperthyroidism-positive symptoms; omission of a time point in the disease timeline
Medium
Mild
1 (10)
0 (0)
Addition of non‑essential medication doses or drug names
High
Moderate
2 (20)
2 (7)
Addition of critical medication doses; timeline confusion
CoT chain-of-thought.
aEach hallucination instance is counted individually under its own harm likelihood and severity category.
bEach note is counted only once, assigned to the row corresponding to its highest level of harm.
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 7 -->

Overall, we successfully developed and validated an intelligent quality
control model (HQ-ANR) for hyperthyroidism admission notes based on
augmentation of a general-purpose LLM. The modelsigniﬁcantly improved
intrinsic clinical quality of documentation and effectively controlled safety
risks associated with generated content, offering a practical approach to
address reliability challenges of LLMs in healthcare. Its application may
reduce the documentation review burden on senior physicians, although
these potential beneﬁts require conﬁrmation in prospective real-world
workﬂow studies.
Methods
This study adheres to the TRIPOD-LLM (Transparent Reporting of a
multivariable prediction model for Individual Prognosis Or Diagnosis -
Large Language Models) reporting guidelines58. The completed checklist is
provided in Supplementary Table 4.
Study cohort
Hyperthyroidism admission notes were extracted from the EMR system of
Fuzhou University Afﬁliated Provincial Hospital. All notes were collected
from January 2012 to July 2025. Notes revised by senior endocrinology
experts were used as high‑quality references for knowledge base construc-tion. The knowledge base integrated the “Guidelines for the Diagnosis and
Management of Thyrotoxicosis Due to Hyperthyroidism and Other Causes
in China(2022)”2 and the “Primary Care Guidelines for Hyperthyroidism
(2019)”59, supplemented with textbooks, Wikipedia entries. Wikipedia
entrieswereusedonlytoprovidegeneralbackgroundterminologyandbasic
disease deﬁnitions to support the model’s understandingof domain-speciﬁc
language; all clinically critical content was derived exclusively from the
authoritative guidelines and expert-validated notes. For validation, resi-dent‑drafted unrevised notes were selected. The knowledge base and vali-dation set are strictly disjoint at the patient level: any patient who
contributed a note to the knowledge base was excluded from the validation
set, ensuring that no patient appears in both sets. Inclusion and exclusion
criteria for notes were as follows: Inclusion criteria: (i) Primary diagnosis of
hyperthyroidism or its complications. (ii) Admission notes are complete,
including standard sections such as chief complaint, history of present ill-ness (HPI), past medical history, personal history, menstrual and obstetric
history, family history, physical examination, auxiliary tests, and admission
diagnoses. Exclusion criteria: (i) Primary diagnosis not included above. (ii)
Complex cases involving thyroid cancer, pituitary lesions, severe systemic
diseases, or off-label medication use. (iii) Incomplete admission note data.
The HPI in this study is a retrospective account concluding at
admission, covering onset time, predisposing factors, symptoms, pre‑ad-mission diagnostic and therapeutic course, reason for admission, and gen-eral condition. The forward‑looking treatment plan that the admitting team
intends to initiate during the current hospitalization is excluded. The HPI is
the most information‑dense and error‑prone section, where junior physi-cians often make omissions, redundancies, and logical inconsistencies.
Therefore, this study focuses exclusively on optimizing the HPI section.
Ethics approval
The study followed the Declaration of Helsinki and was approved by the
Institutional Review Board of Fuzhou University Afﬁliated Provincial
Hospital (K2025‑08‑007). Given the large number of patients and the wide
time span of visits, obtaining informed consent was impracticable; a waiver
of consent was granted. All data were de‑identiﬁed (removing names, IDs,
addresses, contacts, and signatures), and models were deployed locally to
prevent privacy breaches.
Model architecture
We propose HQ-ANR (High-Quality Admission Note Reﬁnement), a
model built on the Qwen3-32B(Qwen, version 3.0, Alibaba Cloud, accessed
2025-08-15 to 2026-08-02) architecture that integrates a structured tem-plate for the HPI, a dual-source professional knowledge base, RAG, and a
multi-agent collaboration pipeline to automate quality control and opti-mizationoftheHPIinadmissionnotes.Thecoredesignisasfollows(Fig.3):
To construct a structured HPI template, LLMs were leveraged to
automatically parse expert-written admission notes, segmenting the HPI
into standardized ﬁelds according to disease progression stages. These ﬁelds
cover key clinical elements such as symptoms, examinations, diagnosis,
treatment, and follow-up. By aggregating parsed results from multiple
expert notes, common structures and disease-speciﬁc content were
extracted to draft a structured template. The draft was reviewed and con-ﬁrmed by clinical experts to establish a standardized template that aligns
with clinical narrative logic.
The
dual-source
professional
knowledge
base
integrates
two
high‑quality sources: global knowledge (authoritative guidelines and text-books)and localknowledge(in‑househigh‑qualityexpertadmissionnotes).
From these sources, standardized knowledge—including diagnostic criteria
and auxiliary examinations—and experiential knowledge—such as dis-ease‑speciﬁc symptoms and examinations—were extracted to form a draft
knowledgebase.Treatmentprotocolswerenotincludedtopreventpotential
hallucinations that might alter patients’ existing treatment regimens. All
texts were cleaned, chunked, and linked with diagnostic tags to ensure
precise retrieval within clinical context. After review and revision by clinical
experts,adiagnosis‑centered,practice‑orienteddual‑sourceknowledgebase
was established, providing traceable evidence for retrieval‑augmented
generation.
The model adopts a multi‑agent collaboration framework combined
with RAG to optimize admission notes. First, an annotation agent divides
the original HPI into modules based on the standardized template. Then,
specialized agents (symptom, examination, and treatment agents) work in
parallel (see Supplementary Note 1 for prompt templates): the symptom
and examination agents employ diagnosis‑driven RAG to retrieve relevant
medical evidence from the dual‑source knowledge base and uses role‑spe-ciﬁc prompts to standardize and reﬁne content within its module, while the
treatment agent focuses on structured formatting of medication doc-umentation,addingplaceholderstoﬂagmissingdosageorfrequencydetails.
Finally, a composition agent synthesizes the outputs from all modules,
performs cross‑paragraph logical consistency checks, and generates a
high‑quality, well‑structured admission note with accurate content.
Clinical evaluation
We conducted a paired, parallel-group comparison. Each original note in
the validation set was input simultaneously into HQ-ANR and a parameter-matched general-purpose LLM (Qwen3-32B), generating two optimized
versions for each. For both models, the underlying Qwen3-32B was con-ﬁgured with the standardized inference parameters for non-thinking mode
as recommended by the model developers (temperature = 0.7, TopP = 0.8,
TopK=20,MinP=0,max_new_tokens=4096),ensuringthatperformance
differences are attributable to the architectural enhancements rather than
decodingstrategy.Allgeneratedtextswereevaluatedinablindedmannerby
thesamepanelofclinicalexpertsusinguniﬁedcriteriaforquality,safety,and
efﬁciency, enabling comparison of performance differences between the
models.
Note quality was quantiﬁed using the Physician Documentation
Quality Instrument (PDQI‑9) (see Supplementary Table 5 for details)60,
which assesses nine dimensions—Up‑to‑Date, Accurate,Thorough, Useful,
Organized, Comprehensible, Succinct, Synthesized, and Internally Con-sistent—on a 5‑point Likert scale (1 = “not at all,” 5 = “extremely”). PDQI‑9
was selected because it has demonstrated good discriminant validity and
internalconsistencyreliability,⁶⁰anditsdimensionscollectivelyevaluatethe
intrinsic quality of clinical notes, including completeness, clinical logic, and
alignment with guideline‑informed practice. Before formal scoring, three
experts calibrated their PDQI‑9 interpretations on a pilot set. An inde-pendentstatisticiande‑identiﬁedandrandomlylabeledallnotestomaintain
blinding. Two experts then independently rated each note; the ﬁnal score
was the average of both ratings. Using the unique random label, the sta-tistician calculated PDQI‑9 scores before and after model processing for
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 8 -->

each note. If scores for the same note differed by >10% of the total, a third
expert adjudicated and consensus was reached.
Hallucinations were deﬁned as medical statements lacking clinical
factual support. The hallucination rates reported in this study include only
positivefactualerrors,includingfabricated symptoms,incorrectmedication
doses, or non-existent examination results. Supplemented negative symp-toms (e.g., “denies palpitations” inserted when absent from the original
note) were not counted as hallucinations, as they were designed as struc-tured cues for physician veriﬁcation. Two experts independently identiﬁed
and reviewed all hallucinations in model outputs. Each hallucination was
graded for harm likelihood (“low,” “medium,” or “high”) 15 and harm
severity(“none,” “mild,” “moderate,” “severe,” or “death”) usingthe Agency
for Healthcare Research and Quality (AHRQ) Common Format Harm
Scale (see Supplementary Note 2 and Supplementary Table 6 for deﬁnitions
and details)61. We then performed an overall harm assessment per note by
integrating all hallucinations and their potential interactions27, emphasizing
cumulative effects and the potentially catastrophic impact of a single critical
hallucination. Disagreements were resolved through discussion.
To explore the potential time-saving effect of the models, two clinical
experts independently reviewed and revised the original notes and the
model-optimized versions. The model-optimized notes were presented as
annotated versions highlighting the modiﬁcations made to the original text,
allowing physicians to focus their review on whether the changes were
clinically appropriate—mirroring how such tools would be used in real-world clinical practice. Physicians were blinded to the model origin of the
optimized notes. Reﬁnement time for each note was recorded in seconds,
and times from both physicians were averaged for each note version.
To compare with HQ‑ANR, we applied Chain‑of‑Thought (CoT)
prompting to Qwen3‑32B, a strategy shown to enhance stepwise reasoning
and reduce hallucinations62,63. Using carefully designed standardized
prompts (see Supplementary Note 3) that incorporated the same
fabrication-control rules as HQ-ANR, the general LLM performed the same
optimization tasks on the same validation set. All outputs were evaluated
blindly by the same two experts under the uniﬁed quality, safety, and efﬁ-ciency protocol described above.
To further isolate the contribution of individual components, we
conductedtwoablationexperiments.First,theRAGcomponentwasablated
by setting the knowledge base to empty while keeping the HPI template,
multi-agent architecture,and fabrication‑control rules unchanged(denoted
as Ablated RAG, see Supplementary Note 4). Second, a single‑pass baseline
wasconstructedusingthesameHPItemplate,RAG,andfabrication‑control
rules as HQ‑ANR, but all optimization tasks were combined into a single
prompt (see Supplementary Note 5) without multi‑agent decomposition
(denoted as Ablated Agent). All ablation experiments were performed with
the same decoding settings and evaluation protocols as the main experi-ments. The original notes and the outputs from the four experimental
conditions (HQ-ANR, CoT, Ablated RAG, and Ablated Agent) were
pooled, randomly labeled by an independent statistician, and scored uni-formly in a single session under blinded conditions. The prompts were
iteratively reﬁned during the revision, and all reported results are based on
the ﬁnal optimized version.
Fig. 3 | HQ-ANR model architecture and evaluation process. This ﬁgure illustrates
the architecture of the HQ-ANR model based on multi-agent collaboration and
diagnosis-driven RAG, as well as the comparative evaluation process against a
general baseline model. First, a structured template for hyperthyroidism history of
present illness is derived by parsing high‑quality expert notes, and a dual‑source
knowledge base is constructed by integrating authoritative guidelines (global
knowledge) and expert clinical notes (local knowledge). After the draft admission
note is deconstructed by an annotation agent into modules (e.g., symptoms,
examinations, treatments) according to the structured template, the symptom and
examination agents employ RAG to retrieve relevant information from the
dual‑source knowledge base and optimize the corresponding modules, while the
treatment agent performs format normalization. Finally, a composition agent syn-thesizes the outputs and generates the reﬁned admission note. As a control, a
general-purpose model (Qwen3‑32B) enhanced with Chain-of-Thought (CoT)
prompting is applied to the same set of notes to perform the same optimization task.
All outputs from both groups are independently evaluated for documentation
quality and hallucination by clinical experts under blinded conditions. RAG
retrieval-augmented generation, HQ-ANR high-quality admission note reﬁnement,
CoT chain-of-thought, PDQI-9 physician documentation quality instrument. The
graphic was made with assets from Freepik.com.
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 9 -->

Statistical analysis
The sample size was predetermined by a power analysis based on a pilot
study of 10 notes, which showed a mean PDQI‑9 improvement of 2.55
points with a standard deviation of 2.86. Using these data to detect a sig-niﬁcant pre‑post difference (α = 0.05, two‑sided) with 80% power, a paired
t‑test indicated a minimum of 12 note pairs. Because improvement scores
were non‑normally distributed, a Wilcoxon signed‑rank test was planned;
accounting for approximately 5% efﬁciency loss relative to parametric tests,
the adjusted minimum was 13 pairs. To ensure robust power for multi-dimensional analyses and multiple‑comparison adjustments, and cover
commonhyperthyroidismcomplications,theﬁnaltargetwassetat30notes.
Agreement on PDQI-9 total scores between the two raters was eval-uated using the ICC (two‑way random‑effects model) and Pearson corre-lation. Inter-rater agreement for hallucination gradings (harm likelihood
and severity) was evaluated using weighted Cohen’s κ with quadratic
weights. Agreement for the number of hallucinations per note was also
assessed using ICC. These statistics were calculated based on the indepen-dent pre-consensus ratings of the two experts. All agreement statistics are
reported with 95% CIs.
Fordocumentationquality,descriptivestatisticsforPDQI-9scoresand
improvement values are presented as mean ± standard deviation, median,
and interquartile range. Normality was tested with the Shapiro–Wilk test.
Within‑model pre‑post comparisons were performed using paired t‑tests
for normally distributed data and paired Wilcoxon signed‑rank tests for
non‑normally distributed data. Between‑model comparisons were con-ducted using the same paired testing approach. Effect sizes (Cohen’s d or
Rosenthal’s r) were calculated for all tests.
Hallucination rates per model (i.e., the percentage of notes containing
at least one hallucination) were calculated and compared. Counts and
proportions of hallucinations were reported across categories of harm
likelihood and severity. These results were synthesized to assess the overall
safety risk associated with each model. Differences in distributions of harm
likelihood and severity between models were visualized using stacked bar
charts.
Forefﬁciency,descriptivestatisticsforreﬁnementtimearepresentedas
mean ± standard deviation. Normality was tested using the Shapiro-Wilk
test. Paired t-tests (for normally distributed data) or Wilcoxon signed-rank
tests (for non-normally distributed data) were used to compare reﬁnement
times between original and model-optimized notes, as well as between the
two model-optimized notes. Mean time saved with 95% CI and efﬁciency
percentages were calculated.
All statistical analyses were conducted using R version 4.4.2, with
statistical signiﬁcance deﬁned as P < 0.05 (two‑tailed).
Computational resources and runtime
All experiments were conducted using two NVIDIA A100 GPUs with 80
GB of memory. Processing each admission note took approximately
2–5 min, with runtime varying based on the complexity of the original note.
Data availability
The datasets analyzed during this study were derived from the electronic
medical record system of Fuzhou University Afﬁliated Provincial Hospital
under Institutional Review Board approval and contain protected health
information. Due to patient privacy considerations and institutional reg-ulations, the raw data cannot be publicly shared. De-identiﬁed subsets of the
data may be made available upon reasonable request to the corresponding
author.
Code availability
The underlying code for this study is not publicly available but may be made
available to qualiﬁed researchers on reasonable request from the corre-sponding author.
Received: 25 December 2025; Accepted: 16 September 2026;
References
1.
Chaker, L., Cooper, D. S., Walsh, J. P. & Peeters, R. P.
Hyperthyroidism. Lancet 403, 768–780 (2024).
2.
Chinese Society of Endocrinology; Endocrinology and Metabolism
Physician Branch of Chinese Medical Doctor Association; Chinese
Society of Nuclear Medicine; Thyroid and Metabolic Surgery Group of
the Chinese Society of Surgery; Thyroid Surgery Committee of the
Chinese Medical Doctor Association. Guidelinesfor the diagnosisand
management of thyrotoxicosis due to hyperthyroidism and other
causes in China. Chin. J. Endocrinol. Metab. 38, 700–748 (2022).
3.
Lee, S. Y. & Pearce, E. N. Hyperthyroidism: a review. JAMA 330,
1472–1483 (2023).
4.
Wiersinga, W. M., Poppe, K. G. & Effraimidis, G. Hyperthyroidism:
aetiology, pathogenesis, diagnosis, management, complications,
and prognosis. Lancet Diabetes Endocrinol 11, 282–298 (2023).
5.
Selmer, C. et al. Subclinical and overt thyroid dysfunction and risk of
all-cause mortality and cardiovascular events: a large population
study. J. Clin. Endocrinol. Metab. 99, 2372–2382 (2014).
6.
Chishtie, J. et al. Use of epic electronic health record system for health
care research: scoping review. J. Med. Internet Res. 25, e51003
(2023).
7.
Borbolla, D., Becerra-Posada, F. & Novillo-Ortiz, D. Marco legal para
registros médicos electrónicos en la Región de las Américas:
deﬁnición de dominios a legislar y análisis de situación. Rev. Panam.
Salud Publica. 43, e25 (2019).
8.
Schiff, G. D. & Bates, D. W. Can electronic clinical documentation help
prevent diagnostic errors? N. Engl. J. Med. 362, 1066–1069 (2010).
9.
Uslu, A. & Stausberg, J. Value of the electronic medical record for
hospital care: update from the literature. J. Med. Internet Res. 23,
e26323 (2021).
10. Reimer, A. P., Milinovich, A. & Madigan, E. A. Data quality assessment
framework to assess electronic medical record data for use in
research. Int. J. Med. Inform. 90, 40–47 (2016).
11. Thuraisingam, S. et al. Comparing the quality of primary care
electronic health record data in Australia and Canada: case study in
osteoarthritis. J. Med. Internet Res. 27, e69631 (2025).
12. Penev, Y. P. et al. Electronic health record data quality and
performance assessments: scoping review. JMIR Med. Inform. 12,
e58130 (2024).
13. Ozonze,O., Scott,P.J. & Hopgood,A. A. Automating electronic health
record data quality assessment. J. Med. Syst. 47, 23 (2023).
14. Sutton, J. M. et al. a daily hospital progress note that increases
physician usability of the electronic health record by facilitating a
problem-oriented approach to the patient and reducing physician
clerical burden. Perm. J. 23, 18–221 (2019).
15. Murad, M. H. et al. Measuring documentation burden in healthcare. J.
Gen. Intern. Med. 39, 2837–2848 (2024).
16. Van Veen, D. et al. Adapted large language models can outperform
medical experts in clinical text summarization. Nat. Med. 30,
1134–1142 (2024).
17. Bernat, J. L. Ethical and quality pitfalls in electronic health records.
Neurology 80, 1057–1061 (2013).
18. Gesner, E., Gazarian, P. & Dykes, P. The burden and burnout in
documenting patient care: an integrative literature review. Stud.
Health Technol. Inform. 264, 1194–1198 (2019).
19. Edwards, S. T. et al. Association of note quality and quality of care: a
cross-sectional study. BMJ Qual. Saf. 23, 406–413 (2014).
20. Wu, C. et al. Towards evaluating and building versatile large language
models for medicine. NPJ Digit. Med. 8, 58 (2025).
21. Liu, F. et al. MetaGP: a generative foundation model integrating
electronic health records and multimodal imaging for addressing
unmet clinical needs. Cell Rep. Med. 6, 102056 (2025).
22. Choi, J. Large language models in medicine. Healthc. Inform. Res. 31,
111–113 (2025).
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 10 -->

23. Barak-Corren, Y. et al. Harnessing the power of generative ai for
clinical summaries: perspectives from emergency physicians. Ann.
Emerg. Med. 84, 128–138 (2024).
24. Soni, S. & Demner-Fushman, D. Toward relieving clinician burden by
automatically generating progress notes using interim hospital data.
AMIA Annu. Symp. Proc. 2024, 1059–1068 (2025).
25. Chiang, Y. L. et al. Leveraging a large language model for streamlined
medical record generation: implications for health care informatics.
Appl. Clin. Inform. 16, 1493–1506 (2025).
26. Ganzinger, M. et al. Automated generation of discharge summaries:
leveraging large language models with clinical data. Sci. Rep. 15,
16466 (2025).
27. Williams, C. Y. K. et al. Physician- and large language model-generated hospital discharge summaries. JAMA Intern. Med. 185,
818–825 (2025).
28. Liu, X. et al. Soft label-guided transformer for radiology report
generation. J. Biomed. Inform. 171, 104924 (2025).
29. Lv, J. et al. A DeepSeek-powered locally deployed closed-loop
system for enhancing quality control in electronic nursing
documentation: development and clinical validation. J. Am. Med.
Inform. Assoc. 32, 1526–1532 (2025).
30. Gireesh, H. et al. Language models for standardising clinical notes
and information extraction in addiction psychiatry-an empirical study.
Drug Alcohol Rev. 45, e70059 (2025).
31. Deng, X., Xu, M. & DU, C. Artiﬁcial intelligence in stomatology:
innovations in clinical practice, research, education, and healthcare
management. Beijing Da Xue Xue Bao Yi Xue Ban 57, 821–826 (2025).
32. Abacha, A. B. et al. MEDEC: a benchmark for medical error detection
and correction in clinical notes. Preprint at https://doi.org/10.48550/
arXiv.2412.19260 (2024).
33. Kim, S. et al. Large-Scale Validation of the Feasibility of GPT-4 as a
proofreading tool for head CTreports. Radiology 314, e240701(2025).
34. Zou, J. et al. CorBenchX: large-scale chest X-Ray error dataset and
vision-language model benchmark for report error correction. Preprint
at https://doi.org/10.48550/arXiv.2505.12057 (2025).
35. Sun, C. et al. Generative large language models trained for detecting
errors in radiology reports. Radiology 315, e242575 (2025).
36. Gertz, R. J. et al. Potential of GPT-4 for detecting errors in radiology
reports: implications for reporting accuracy. Radiology 311, e232714
(2024).
37. Shin, M. et al. Thyro-GenAI: a chatbot using retrieval-augmented
generative models for personalized thyroid disease management. J.
Clin. Med. 14, 2450 (2025).
38. Meskó, B. & Topol, E. J. The imperative for regulatory oversight of
largelanguagemodels(orgenerativeAI)inhealthcare. NPJDigit. Med.
6, 120 (2023).
39. Ng, K. K. Y., Matsuba, I. & Zhang, P. C. RAG in health care: a novel
framework for improving communication and decision-making by
addressing LLM limitations. NEJM AI 2, AIra2400380 (2025).
40. Amugongo, L. M. et al. Retrieval augmented generation for large
language models in healthcare: a systematic review. PLOS Digit.
Health. 4, e0000877 (2025).
41. Lewis, P. et al. Retrieval-augmented generation for knowledge-intensive NLP tasks. Preprint at https://doi.org/10.48550/arXiv.2005.
11401 (2020).
42. Zhang, D. et al. CMedRAGBot: a Chinese medical chatbot based on
graph RAG and large language models. Interdiscip. Sci. 17, 844–859
(2025).
43. Fink, A. et al. Retrieval-augmented generation with large language
models in radiology: from theory to practice. Radiol. Artif. Intell. 7,
e240790 (2025).
44. Li, R. et al. CARE-AD: a multi-agent large language model framework
for Alzheimer’s disease prediction using longitudinal clinical notes.
NPJ Digit. Med. 8, 541 (2025).
45. Liu, S. et al. Optimizing order sets with a large language model-powered multiagent system. JAMA Netw. Open. 8, e2533277 (2025).
46. Zhang, X. et al. Data augmented large language models for medical
record generation. Appl. Intell. 55, 88 (2025).
47. Schoonbeek, R. C. et al. Quality and efﬁciency of integrating
customised large language model-generated summaries versus
physician-written summaries: a validation study. BMJ Open 15,
e099301 (2025).
48. Song, J. W. et al. Large language model assistant for emergency
department discharge documentation. JAMA Netw. Open. 8,
e2538427 (2025).
49. Shah, K. et al. Large language model prompting techniques for
advancement in clinical medicine. J. Clin. Med. 13, 5101 (2024).
50. Meskó, B. Prompt engineering as an important emerging skill for
medical professionals: tutorial. J. Med. Internet Res. 25, e50638
(2023).
51. Soong, D. et al. Improving accuracy of GPT-3/4 results on biomedical
data using a retrieval-augmented language model. PLOS Digit.
Health. 3, e0000568 (2024).
52. Ke, Y. H. et al. Retrieval augmented generation for 10 large language
models and its generalizability in assessing medical ﬁtness. NPJ Digit.
Med. 8, 187 (2025).
53. Ke, Y. et al. Mitigating cognitive biases in clinical decision-making
through multi-agent conversations using large language models:
simulation study. J. Med. Internet Res. 26, e59439 (2024).
54. Tajirian, T. et al. The inﬂuence of electronic health record use on
physician burnout: cross-sectional survey. J. Med. Internet Res. 22,
e19274 (2020).
55. Alissa, R., Hipp, J. A. & Webb, K. Saving time for patient care by
optimizing physician note templates:a pilot study.Front. Digit. Health.
3, 772356 (2022).
56. Sezgin, E. Artiﬁcial intelligence in healthcare: Complementing, not
replacing, doctors and healthcare providers. Digit. Health. 9,
20552076231186520 (2023).
57. Small, W. R. et al. Evaluating Hospital Course Summarization by an
Electronic Health Record-Based Large Language Model. JAMA
Netw. Open. 8, e2526339 (2025).
58. Gallifant, J. et al. The TRIPOD-LLM reporting guideline for studies
using large language models. Nat. Med. 31, 60–69 (2025).
59. Chinese Medical Association; Chinese Medical Association
Publishing House; Chinese Society of General Practice, Chinese
Medical Association; et al. Primary care guidelines for
hyperthyroidism (2019). Chin. J. Gen. Pract. 18, 1118–1128 (2019).
60. Stetson, P. D. et al. Assessing electronic note quality using the
physician documentation quality instrument (PDQI-9). Appl. Clin.
Inform. 3, 164–174 (2012).
61. Williams, T. et al. The reliability of AHRQ Common Format Harm
Scales in rating patient safety events. J. Patient Saf. 11, 52–59 (2015).
62. Ahn, S. A guide to evade hallucinations and maintain reliability when
using large language models for medical research: a narrative review.
Ann. Pediatr. Endocrinol. Metab. 30, 115–118 (2025).
63. Azimi, I. et al. Evaluation of LLMs accuracy and consistency in the
registered dietitian exam through prompt engineering and knowledge
retrieval. Sci. Rep. 15, 1506 (2025).
Acknowledgements
The authors thank the clinical and informatics staff of Fuzhou University
Afﬁliated Provincial Hospital for assistance with data extraction and de-identiﬁcation, and acknowledge the ﬁnancial support provided by
Noncommunicable Chronic Diseases-National Science and Technology
Major Project (2024ZD0531600),the Department ofEndocrinology (National
Clinical Key Specialty, Grant No. 2023001), Fujian Research and Training
Grants for Young and Middle-aged Leaders in Healthcare (Grant No. (2023)
417#), the Natural Science Foundation of Fujian Province (Grant No.
2022J011017), Fujian Joint Fund for Scientiﬁc and Technological Innovation
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---

<!-- Page 11 -->

Projects(GrantNo. 2023Y9295), and FujianClinicalCenter ofEndocrinology
and Metabolism (006112604). The funders played no role in study design,
data collection, analysis and interpretation of data, or the writing of this
manuscript.
Author contributions
Q.Z. and H.L. acquired and processed the data. H.Lv, P.Z., B.C. and Y.Y.
performed model implementation. Q.Z., H.L. and J.L. performed model
evaluation and statistical analysis. Q.Z., H.L. and H.Lv drafted the
manuscript. J.H., L.L., Y.C. and X.C. provided administrative, technical and
material support. G.C., Y.T. and W.L. supervised, designed and directed the
project. All authors contributed scientiﬁc advice and approved the ﬁnal
version of the manuscript.
Competing interests
The authors declare no competing interests.
Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41746-026-03321-x.
Correspondence and requests for materials should be addressed to
Wei Lin, Yanchao Tan or Gang Chen.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral with regard to
jurisdictional claims in published maps and institutional afﬁliations.
Open Access This article is licensed under a Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License,
which permits any non-commercial use, sharing, distribution and
reproduction in any medium or format, as long as you give appropriate
credit to the original author(s) and the source, provide a link to the Creative
Commons licence, and indicate if you modiﬁed the licensed material. You
do not have permission under this licence to share adapted material
derived from this article or parts of it. The images or other third party
material in this article are included in the article's Creative Commons
licence, unless indicated otherwise in a credit line to the material. If material
isnot includedin thearticle's CreativeCommons licenceandyour intended
use is not permitted by statutory regulation or exceeds the permitted use,
you will need to obtain permission directly from the copyright holder. To
view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/.
© The Author(s) 2026
This Article in Press is shared early to give you faster access to new research.
It iscitable and carries a permanent DOI. The ﬁnal edited version will replace it
automatically.
https://doi.org/10.1038/s41746-026-03321-x
Article
npj Digital Medicine
Article in Press

---
