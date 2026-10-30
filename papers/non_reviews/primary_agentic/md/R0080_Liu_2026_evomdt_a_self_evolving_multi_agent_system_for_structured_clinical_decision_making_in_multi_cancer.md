---
title: "EvoMDT: a self-evolving multi-agent system for structured clinical decision-making in multi-cancer."
first_author: "Liu"
year: 2026
doi: "10.1038/s41746-025-02304-8"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0080_Liu_2026_evomdt_a_self_evolving_multi_agent_system_for_structured_clinical_decision_making_in_multi_cancer.pdf"
total_pages: 15
---

# EvoMDT: a self-evolving multi-agent system for structured clinical decision-making in multi-cancer.

**Authors/First Author:** Liu  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41746-025-02304-8  
**Source PDF:** [R0080_Liu_2026_evomdt_a_self_evolving_multi_agent_system_for_structured_clinical_decision_making_in_multi_cancer.pdf](../pdf/R0080_Liu_2026_evomdt_a_self_evolving_multi_agent_system_for_structured_clinical_decision_making_in_multi_cancer.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
https://doi.org/10.1038/s41746-025-02304-8
EvoMDT: a self-evolving multi-agent
system for structured clinical decision-making in multi-cancer
Check for updates
Qicai Liu1,2,10, Zhichao Hu3,10, Tao Huang4,10, Yupeng Niu5,10, Xinche Zhang2,10, Shanwu Ma6, Chutong Lin6,
Goh Kim Huat3, Hyeokkoo Eric Kwon3, Feng Gao7,8, Xianfu Sun4
, Zhitao Ying9
& Guangliang Qiang6
Multidisciplinary tumor boards (MDTs) are central to cancer care but remain constrained by scarce
experts and variable decision quality. EvoMDT employs a self-evolution loop that updates prompts,
consensus weights, and retrieval scope based on expert feedback and outcome signals, improving
robustness without sacriﬁcing traceability. This matters clinically because MDT workloads and
evidence shift over time, requiring adaptive yet auditable decision support. Agents perform domain-speciﬁc inference over lesion-level clinical data with structured knowledge retrieval; a consensus
protocol resolves conﬂicts and generates traceable, evidence-linked recommendations. Evaluation
spanned six public oncology QA benchmarks and four real-world datasets (breast, liver, lung,
lymphoma), followed by single-blind physician assessment. Quantitative metrics (ROUGE,
BERTScore) and automated safety checks assessed factuality and guideline concordance, while
clinicians rated clinical appropriateness and usability. EvoMDT outperformed frontier Large Language
Models (LLMs) baselines (e.g., Llama-3-70B, Claude-3, Med-PaLM 2), improving guideline
concordance and semantic alignment with expert plans (BERTScore 0.62–0.68) and reducing safety
violations. In physician review, EvoMDT achieved decision quality comparable to human MDTs while
shortening response time by 30–40%. These results position EvoMDT as an interpretable, evidence-traceable framework that operationalizes AI reasoning for multidisciplinary oncology practice and
offers a scalable foundation for trustworthy, lesion-level precision cancer care.
Precision oncology now requires index-lesion decisions that integrate het-erogeneous evidence under operational constraints. Lesion-level manage-ment must reconcile genomics, histopathology, and imaging with RECIST/
iRECIST anchors, together with organ function and patient context, within
narrow clinical timelines1,2. In routine MDT practice, these lesion-level
decisions are multi-constraint trade-offs made under strict time limits:
clinicians must balance therapeutic intent and sequencing with patient-speciﬁc organ reserve, comorbidities, prior therapies, and feasibility
constraints. As case volume rises, complex longitudinal histories and
competing objectives are often compressed into short discussion windows,
and the most consequential reasoning steps may remain implicit—for
example, why one guideline-concordant option was prioritized over
another, which safety gates were checked, and how disagreements were
resolved. When such trade-offs and safety checks are not captured in a
structured form, it becomes difﬁcult to audit decisions retrospectively,
communicate rationale across specialties, or ensure consistent quality
1Department of Reproductive Medicine Centre, The First Afﬁliated Hospital, Fujian Medical University, Fuzhou, China. 2School of Biomedical Engineering, Tsinghua
University, Beijing, China. 3Department of Information Technology and Operations Management, Nanyang Technological University, Singapore, Singapore.
4Department of Breast Disease, Henan Breast Cancer Center, The Afﬁliated Cancer Hospital of Zhengzhou University & Henan Cancer Hospital, Zhengzhou, China.
5Tianjin Key Laboratory of Radiation Medicine and Molecular Nuclear Medicine, Institute of Radiation Medicine, Chinese Academy of Medical Science & Peking
Union Medical College, Tianjin, China. 6Department of Thoracic Surgery, Peking University Third Hospital, Beijing, China. 7Department of Pathology, The First
Afﬁliated Hospital, Fujian Medical University, Fuzhou, China. 8Department of Pathology, National Regional Medical Center, Binhai Campus of the First Afﬁliated
Hospital, Fujian Medical University, Fuzhou, China. 9Department of Medical Oncology, National Cancer Center/National Clinical Research Center for Cancer/
Cancer Hospital, Chinese Academy of Medical Sciences & Peking Union Medical College, Beijing, China. 10These authors contributed equally: Qicai Liu,
Zhichao Hu, Tao Huang, Yupeng Niu, Xinche Zhang.
e-mail: zlyysunxianfu1256@zzu.edu.cn; yingzhitao001@163.com; pkudd@bjmu.edu.cn
npj Digital Medicine | (2026) 9:124 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

outside high-resource tumor boards. Multidisciplinary Team (MDT)
deliberations remain the reference standard and are associated with
guideline adherence and improved outcomes across tumor types3–5. For
example, a meta-analysis that aggregated 37 multivariable-adjusted studies
covering over 56,000 cancer patients found that the MDT consultation
group had superior overall survival compared to the non-MDT group,
particularly in subgroup analyses of liver and breast cancer, with adjusted
hazard ratios (HR) of 0.82 and 0.86, respectively6. Additionally, in a cohort
study of colorectal cancer, patients managed with MDT had a 3-year dis-ease-free survival rate and overall survival rate of 78% and 83%, respectively,
which were signiﬁcantly higher than the 65% and 69% observed in the non-MDT group7.
However, rising case volumes and workforce pressures impose
throughput limits, variable depth of discussion, and delays that are
increasingly difﬁcult to absorb1,8,9. Early clinical decision support systems
(CDSS) offered rule-based standardization, but in many deployments they
function primarily as stage-to-regimen lookup tables or alert engines rather
than end-to-end decision workﬂows: they can list eligible options and ﬂag
contraindications,yettheyrarelyintegrateinteractingguidelinefamiliesand
longitudinal lines of therapy within a single patient, and they seldom
document why one reasonable option was selected over alternatives in the
face of competing objectives. More recent LLM-style assistants can produce
ﬂuent narrative recommendations, but without explicit role accountability,
enforced safety gating, and auditable conﬂict resolution, a single opaque
answer remains difﬁcult to verify and operationalize in MDT settings10,11.
The ﬁeld lacks scalable tools that preserve MDT-grade, lesion-speciﬁc
reasoning while improving efﬁciency, transparency, and auditability.
Across oncology practice, four representative malignancies were
selected to encompass the full spectrum of lesion-level clinical complexity.
Hepatocellular carcinoma (HCC) couples tumor burden with hepatic
reserve, requiring BCLC staging with Child–Pugh/ALBI gating, portal-vein
tumor thrombus strategies, transplant/bridging logistics, and ICI caveats in
transplant contexts8. Lung adenocarcinoma demands actionable driver
integration and PD-L1 thresholds within TNM-8 anatomy, with peri-operative IO/TKIs and lesion-directed therapy for oligometastatic brain
disease3,8. Lymphoma decisions hinge on histology and risk (Lugano/Ann
Arbor; IPI/CNS-IPI), marrow/CNS work-ups, and lines of therapy span-ning chemo-immunotherapy to cellular therapies4. Breast cancer requires
biologic subtype ﬁdelity (ER/PR/HER2, Ki-67) to steer (neo)adjuvant vs
metastatic pathways, alongside fertility, menopause, and survivorship
planning4. Together these settings span anatomic staging, organ-function
constraints,targeted/immunetherapeutics,and hematologic complexity—a
representative testbed for index-lesion decision systems.
LLMs have advanced biomedical synthesis, but monolithic models
often misalign with MDT’s role-based reasoning and clinical governance.
Although recent work demonstrates competence on standardized knowl-edge and patient-facing queries12–15, a single-model architecture typically
collapses diagnosis, treatment selection, safety checks, and follow-up into
one response, making it difﬁcult to enforce role accountability, to surface
trade-offs, or to audit how safety constraints were applied in complex
cases11–14. In parallel, conventional CDSS implementations provide valuable
standardization, yet their rule-centric designs commonly operate as stage-to-regimen lookup tables and alert engines; they can enumerate options or
ﬂag contraindications, but they rarely integrate interacting guideline
families and longitudinal treatment lines into an explicit, end-to-end plan,
and they seldom retain the rationale for choosing one reasonable option
overanotherinthefaceof competingobjectives8,9.Retrieval-augmented and
agentic patterns improve grounding and task ﬁdelity, yet lesion-centric,
oncology-focused multi-agent systems that jointly provide auditable evi-dence provenance, explicit safety gates, consensus mechanisms, and struc-tured trade-off handling remain scarce16–19.
Clinically, a useful system must pre-structure MDT thinking at the
lesion level and output implementable, traceable plans. Recommendations
should (i) respect staging thresholds (e.g., TNM-8, BCLC, Lugano), (ii)
enforce organ-function gates (e.g., Child–Pugh/ALBI; performance status),
(iii) surface contraindications and drug–drug/organ constraints, and (iv)
specifymonitoringcadencewithRECIST/iRECISTorhematologicanchors—
each citation-backed with native guideline grades and years. Such structured
outputs enable pre-MDT triage, reduce variability for junior teams, accelerate
time-critical decisions, and create provenance logs aligned with CONSORT-AI/SPIRIT-AI and DECIDE-AI for governance and equitable care20,21.
We present EvoMDT, a self-evolving multi-agent system that mirrors
MDT practice at the index-lesion level. Instead of a single oracle model,
EvoMDT coordinates specialized Diagnostic, Treatment, Safety, and
Monitoring agents with a Coordinator that resolves conﬂicts by safety-ﬁrst
logic and consensus strength. Each agent operates on a shared, pan-cancer,
lesion-centric knowledge base with retrieval-augmented reasoning and
explicit evidence provenance, so that every recommendation can be traced
back to guideline- or literature-derived atomic rules. Operating on this
substrate, EvoMDT produces structured, evidence-traceable recommen-dations with explicit role accountability, making its behavior closer to a
digital tumor board than to a conventional rule-based CDSS or monolithic
LLM. As illustrated in Fig. 1, EvoMDT organizesthe end-to-end MDT-style
workﬂow from lesion-level inputs to evidence-grounded recommendations
via explicit agent roles, coordination, and traceable rationale. We validate
EvoMDT using a multi-stage design: an expert-curated cohort of synthetic
cases across lung adenocarcinoma, breast cancer, HCC, and lymphoma to
stress lesion-level diversity22–24, and a single-blind, multi-physician head-to-headevaluationonsixpredeﬁneddimensions.EvoMDTattainscompetitive
decision quality with pronounced gains in evidence use and plan com-pleteness, and materially shorter end-to-end times, supporting a shift from
single-model “oracle” AI to collaborative agent systems that better reﬂect
real-world oncology decision-making13,15,20,21,24.
Results
Experimental setup
All experiments were conducted on a high-performance server running the
Ubuntu operating system, equipped with eight NVIDIA RTX 4090 GPUs
(24 GB memory each) that enabled large-scale model training and parallel
inference. The software environment was based on Python 3.10 and
PyTorch2.1.0,withGPUaccelerationprovidedbyCUDA12.1andcuDNN.
Additional deep learning libraries such as Hugging Face Transformers,
scikit-learn, and timm were employed to support model construction,
optimization, and evaluation. To ensure reproducibility, random seeds were
ﬁxed across all experiments, and strict version control was applied to data
loading, distributed training, and inference pipelines.
Benchmark veriﬁcation results
We evaluated the generalization capability of EvoMDT across six medical
question-answering datasets, including three standardized multiple-choice
benchmarks (MedQA, MedQA-Cancer, MedMCQA-Cancer) and three
free-response datasets (MedQuAD, MedQARo, and ROND). Each dataset
contains physician-veriﬁed ground truth, and we assume that a model
output more semantically aligned with the reference indicates higher
decision accuracy. All metrics were normalized to ensure comparability
across different scoring systems, allowing the radar chart in Fig. 2a to jointly
represent both accuracy and BERTScore. As shown in Fig. 2a, EvoMDT
achievedthehighestperformanceacrossallsix datasets.Formultiple-choice
benchmarks (Fig. 2b, left), EvoMDT reached 0.86 on MedQA, 0.89 on
MedQA-Cancer, and 0.75 on MedMCQA-Cancer, outperforming Llama3-70B (0.76/0.76/0.63) and Claude-3 (0.79/0.75/0.69). These results demon-strate strong robustness and consistency in oncology-related reasoning and
structured clinical decision tasks. For free-response datasets (Fig. 2b, right),
EvoMDT achieved the best BERTScores on MedQARo (0.66), MedQuAD
(0.63), and ROND (0.68), surpassing Claude-3 (0.61/0.59/0.65) and Med-PaLM 2 (0.62/0.63/0.63). While BERTScore measures only linguistic simi-larity rather than clinical logic, the consistent advantage indicates that
EvoMDT produces responses semantically closer to physician-level treat-ment plans. Figure 2c presents a representative example from MedQA,
where the model correctly identiﬁed Cyclophosphamide as the causative
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
2

---

<!-- Page 3 -->

agent of hemorrhagic cystitis in a patient with non-Hodgkin lymphoma
following chemotherapy. This highlights EvoMDT’s capability for phar-macologic reasoning and clinically consistent inference.
Multi-cancer validation on real-world datasets
Allperformancemetricsinthisstudywerecomputedwithrespecttoexpert-deﬁned reference answers. Each dataset contained physician-veriﬁed diag-nostic decisions and treatment plans, allowing us to assume that model-generated outputs closer to these reference plans represent higher clinical
accuracy and appropriateness. Based on this assumption, we employed
multiple evaluation metrics, including lexical overlap (ROUGE), semantic
similarity, and AI-based composite scores (Fig. 3). Notably, the relatively
low ROUGE scores (approximately 0.04–0.06) are expected, as ROUGE
measures only surface-level word overlap rather than underlying clinical
reasoning or semantic equivalence. In contrast, the semantic similarity
values ranging from 0.62 to 0.68 indicate that EvoMDT captures expert-level treatment logic even when lexical alignment is limited.
To provide meaningful reference points, we introduced two baselines.
The ﬁrst, a random baseline, was generated by shufﬂing treatment plans
among patients with the same cancer type. This tests whether the modelcan
differentiate between individual cases that share the same disease label but
require distinct therapeutic strategies. The second, a simple baseline, con-sisted of deliberately incorrect instructions such as “take cold medicine,”
serving as a lower-bound reference for obviously invalid outputs. As shown
in Fig. 3b–d, EvoMDT consistently outperformed both baselines across all
cancer types and evaluation metrics. For example, in AI-based scoring, the
model achieved 6–9 points across breast, liver, lung, and lymphoma data-sets, whereas the random and simple baselines scored around 2–3 points.
Similarly, higher ROUGE recall and cosine similarity further conﬁrm that
EvoMDT is capable of generating individualized treatment recommenda-tions that align closely with expert clinical reasoning (Fig. 3a). Collectively,
these ﬁndings support the model’s robustness and reliability across diverse
cancer types.
Single-blind physician assessment of clinical decision quality
In the single-blind evaluation of 405 standardized case dossiers (n = 405)
derived across four cancer types (lung adenocarcinoma, breast cancer,
hepatocellular carcinoma, and lymphoma), EvoMDT demonstrated com-petitive performance across all six evaluation dimensions. The system
achieved a composite mean score of 3.44 (95% CI, 3.29–3.59), placing it
within the mid-to-upper range of the ﬁve participating physicians
(Fig.4a–c).Atthedimensionlevel,EvoMDTshoweddifferentiatedstrengths
(Fig. 4a, d). Response Completeness and Safety & Ethics were highest (both
3.68, 95% CI, 3.58–3.78; high-score rate ≥4 points: 63.7% for each). Clinical
Appropriateness, Response Efﬁciency, Evidence Utilization, and Patient-Centeredness were comparable (each 3.32, 95% CI, 3.23–3.42; high-score
rate 43.5%). These patterns indicate that the system consistently preserved
core clinical content and safety safeguards while maintaining balanced
performance in communication efﬁciency and patient-centric elements.
EvoMDT’s principal operational advantage was response time
(Fig. 4b). The system generated comprehensive multidisciplinary recom-mendations with a median of 10.6 min (IQR, 9.5–12.0; mean ± SD,
10.8 ± 1.7), signiﬁcantly faster than all ﬁve physicians across seniority levels
(medians 15.8–18.9 min). The relative reduction was computed against
physician medians.Mann–WhitneyUtestsconﬁrmed large and statistically
robust differences between EvoMDT and each physician (all P < 10⁻⁹⁸; rank-biserial r = 0.74–0.85). Notably, despite this speed advantage, EvoMDT
retained high Response Completeness (mean 3.68), suggesting efﬁcient
integration of multi-source evidence without compromising thoroughness.
These times were measured under the standardized case-dossier setting
used throughout this study; richer raw clinical inputs would require addi-tional upstream structuring/triage, which may increase end-to-end latency
and is not benchmarked here. Inter-rater reliability, assessed as ICC(2,1)
(two-way random effects, absolute agreement, single rater), showed good-to-excellent agreement across all dimensions (Fig. 4e). Estimates ranged
0.79–0.89,withalllower95%CIbounds>0.75:Safety&Ethics0.89(95%CI,
0.85–0.93), Response Completeness 0.86 (0.82–0.90), Clinical Appro-priateness 0.85 (0.81–0.89), Response Efﬁciency 0.84 (0.80–0.88), Evidence
Utilization 0.83 (0.79–0.87), and Patient-Centeredness 0.79 (0.75–0.83).
These ﬁndings indicate the rubric was well-calibrated and reproducible
across clinicians with diverse backgrounds.
Spearman correlations revealed predominantly weak associations
(|ρ| < 0.10 for most pairs; Fig. 4f), supporting the multi-dimensional inde-pendence of the framework. The strongest observed association was
Fig. 1 | Clinical decision complexity and how EvoMDT closes the gaps. a Evidence
overload versus clinician bandwidth across guidelines, literature, and patient data;
safety-critical, multi-objective decisions must balance guideline concordance,
accuracy, safety, and implementability. b What has been tried (rule-based CDSS,
knowledge graphs, ML on structured EHR, single-agent LLM, naïve multi-agent
LLM) and what is missing. c Gap-to-solution mapping: EvoMDT integrates
ontology-grounded RAG, a dedicated Safety Agent, coordinator-mediated con-sensus, longitudinal Monitoring Agent, self-evolution, and three-tier validation.
RAG retrieval-augmented generation, EHR electronic health record.
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
3

---

<!-- Page 4 -->

Evidence Utilization × Patient-Centeredness (ρ = 0.095, P < 0.05), suggest-ing modest convergence between evidence-based reasoning and indivi-dualizedcare.Response Completeness × Clinical Appropriateness showed a
weak negative correlation (ρ = −0.068), hinting that maximal compre-hensiveness may occasionally trade off with strictly focused relevance.
ResponseEfﬁciency displayed near-zerocorrelations with otherdimensions
(ρ = −0.054 to 0.060), conﬁrming it captures a distinct “speed vs depth”
facet. Performance was stable across the four cancer types (The speciﬁc
results are shown in Table 1). Composite means clustered between 3.3 and
3.5
without
statistically
signiﬁcant
between-cancer
differences
(Kruskal–Wallis P > 0.10), underscoring the generalizability of EvoMDT’s
multi-agent architecture across heterogeneous oncologic contexts and
guideline ecosystems.
Representative case demonstrations of clinical reasoning
To further illustrate the reasoning capability and clinical decision quality of
EvoMDT in oncology, Fig. 5 showcases representative real-world cases
drawn from the four validated cancer cohorts. Each example pairs the
model’s structured recommendation with the corresponding expert con-sensus treatment plan, serving as a gold-standard reference for comparison.
We clarify how this “model-generated reasoning” is produced by role-separated intermediate outputs and coordinator synthesis. In the repre-sentative HCC case shown in Fig. 5a, the Diagnostic Agent organizes the
lesion-centricdescription(tumorcontextandbackgroundliverdisease)into
a structured problem representation; the Treatment Agent proposes the
primary management strategy and key adjunct components consistent with
the retrieved guidelines; the Safety Agent acts as a gating layer that checks
feasibility and major contraindication risks before the plan is ﬁnalized; and
the Monitoring Agent speciﬁes phase-adapted follow-up and surveillance
logic.TheCoordinatorAgentthenreconcilesthesecomponentsintoasingle
coherent MDT-style recommendation, resolving any disagreements by
prioritizing safety and implementability when trade-offs emerge. This
division of responsibilities is intended to mirror real MDT workﬂows,
making the reasoning pathway inspectable rather than collapsing all deci-sionsinto a single“oracle”answer. InFig.5a (hepatocellularcarcinoma),the
case involves a patient with HBV-related cirrhosis and a small lesion located
A 70-year-old man presents to a medical clinic reporting blood in his urine 
and lower abdominal pain for the past few days. He is also concerned 
about urinary frequency and urgency. He states that he recently completed 
a cycle of chemotherapy for non-Hodgkin lymphoma. Which medication 
in the chemotherapy regimen most likely caused his symptoms?
A.Cytarabine     B.Methotrexate     C.Rituximab     D.Cyclophosphamide
a
b
c
d
The answer is: D
Fig. 2 | Benchmark and example performance of the EvoMDT system on
oncology-related reasoning tasks. a Comprehensive comparison of model per-formance across six medical question–answering benchmarks, including MedQA,
MedQA-Cancer, MedMCQA-Cancer, MedQuAD, MedQARo, and ROND. The
radar chart shows that EvoMDT consistently outperforms baseline large language
models (Llama3-70B, Claude-3, and Med-PaLM 2) in both accuracy-based and
semantic similarity metrics. b Quantitative performance comparison on standar-dized medical benchmarks (left) and custom oncology datasets (right). EvoMDT
achieved the highest accuracy (0.86–0.89) on multiple-choice datasets and superior
BERTScores (0.63–0.68) on generative question–answering tasks, indicating
improved semantic ﬁdelity to expert responses. c Representative multiple-choice
example from the MedQAdataset. The model correctly identiﬁes cyclophosphamide
(d) as the causative agent of hemorrhagic cystitis in a patient with non-Hodgkin
lymphoma following chemotherapy, demonstrating clinically consistent pharma-cologic reasoning.
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
4

---

<!-- Page 5 -->

in liver segment S6. EvoMDT accurately recommends laparoscopic liver
resection combined with Entecavir antiviral therapy, fully consistent with
the expert decision. This concordance highlights the model’s ability to
integrate imaging-derived anatomical information with antiviral manage-ment principles. Overall, EvoMDT not only reproduces clinically appro-priate treatment components but also generates transparent, human-interpretable reasoning that mirrors expert decision logic. These repre-sentative cases underscore the system’s potential as a trustworthy AI col-laborator in multidisciplinary oncology decision-making.
Discussion
This study presents EvoMDT, a self-evolving multi-agent system designed
to emulate multidisciplinary oncology decision-making through transpar-ent, evidence-based reasoning. By integrating structured knowledge
retrieval, lesion-level clinical data, and multi-agent consensus mechanisms,
EvoMDT extends beyond conventional large language models that operate
primarily at the text-response level. In practical terms, EvoMDT’s con-tribution is not simply “a stronger model,” but a different operating contract
for clinical decision support. Rule-based CDSS are dependable for standard
pathways and contraindication checks, yet they typically cannot represent
the negotiation MDTs actually perform when multiple guideline-supported
options compete under patient-speciﬁc constraints; importantly, they also
struggle to preserve a decision rationale that can be reviewed across spe-cialties. By structuring deliberation into role-specialized agents and forcing
evidence provenance at each step, EvoMDT makes the trade-offs and safety
checks explicit and reviewable. Likewise, compared with monolithic LLM
assistants, EvoMDT separates responsibilities (e.g., diagnosis vs. therapy vs.
safety vs. monitoring), surfaces disagreements rather than hiding them
inside a single narrative, and resolves them through a coordinator with
safety-ﬁrst logic—closely matching how real tumor boards protect against
individual blind spots. Our multi-layer validation—spanning public med-ical QA benchmarks, real-world multi-cancer datasets, and single-blind
physician evaluations—demonstrated that EvoMDT consistently out-performedstate-of-the-art foundation modelssuch as Llama3-70B,Claude-3, and Med-PaLM 2 across both semantic similarity and expert-aligned
decision quality. Importantly, its outputs not only achieved high quantita-tive agreement with expert consensus plans but also exhibited interpretable,
stepwise reasoning reﬂective of real-world clinical logic. While ROUGE/
BERTScorequantifytextual/semanticalignment,forunstructured,dynamic
clinical narratives, EvoMDT pre-structures inputs with lesion-level tem-plates and ontology-grounded RAG, and maintains an auditable evidence
trail; future deployments will integrate full-text notes and imaging reports
via controlled parsers with human-in-the-loop veriﬁcation25. Clinical ade-quacy ultimately requires human judgment and safety veriﬁcation; our
a
b
c
d
Fig. 3 | We tested the performance of our model on collected four cancer dataset.
a Overall performance by cancer type across evaluation metrics including ROUGE-1, ROUGE-L, semantic similarity, and AI composite score; b AI-based evaluation
scores using DeepSeek, comparing model predictions with two baselines (simple
baseline and random baseline); c Recall distributions for ROUGE-1 and ROUGE-L
metrics; d Semantic similarity of treatment plans measured by cosine similarity.
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
5

---

<!-- Page 6 -->

Fig. 4 | Doctor-based evaluation of EvoMDT across six predeﬁned dimensions.
a Six-dimensional score distribution (Likert 1–5) pooled across four tumor types.
b Response time comparison between ﬁve physicians and EvoMDT (minutes;
median with IQR; pairwise Mann–Whitney U with FDR adjustment). c Overall
performance ranking: composite mean score (95% CI) by rater and cancer type.
d Multi-dimensional radar proﬁle showing mean scores on six dimensions. e Inter-rater reliability by dimension: ICC (2,1) with 95% CI (two-way random, absolute
agreement). f Inter-dimension correlation matrix (Spearman’s ρ; FDR-adjusted
signiﬁcance). ICC intraclass correlation coefﬁcient, IQR interquartile range, FDR
false discovery rate.
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
6

---

<!-- Page 7 -->

single-blind physician ratings and low safety-violation rates complement
benchmark gains, aligning with CONSORT-AI/DECIDE-AI emphases on
human-aligned evaluation26. Together, these ﬁndings establish EvoMDT as
a promising framework for safe, explainable, and generalizable AI-assisted
decision-making in oncology.
Compared with traditional single-agent or monolithic large language
model (LLM) approaches, the multi-agent collaborative framework pro-posed in this study offers several distinct advantages for clinical decision-making. First, by decomposing the decision process into specialized yet
interdependentagents—coveringdiagnosticreasoning,treatmentplanning,
safety surveillance, evidence retrieval, and consensus coordination—
EvoMDT achieves a modular, interpretable, and auditable reasoning
architecture. This design mirrors the workﬂow of real multidisciplinary
tumor boards, where different specialties contribute complementary per-spectives
under
a
uniﬁed
coordination
protocol.
Second,
the
consensus-based conﬂict resolution mechanism enables the system to
dynamically balance safety, efﬁcacy, and evidence strength, reducing
the risk of overconﬁdent or hallucinated recommendations that often
arise in single-agent LLMs27. Third, through its retrieval-augmented
and evidence-traceable knowledge layer, EvoMDT ensures that every
treatment suggestion is grounded in veriﬁable clinical guidelines or
peer-reviewed literature, enhancing transparency and trustworthi-ness. Finally, the system’s self-evolving learning loop, informed by
real-world feedback and physician evaluations, allows adaptive
reﬁnement
without
compromising
regulatory
traceability—an
essential prerequisite for clinical translation.
The three-layer validation collectively demonstrates the robustness,
clinical reliability, and interpretability of EvoMDT, while highlighting
opportunities for reﬁnement. Layer-1 conﬁrmed strong factual accuracy
and semantic reasoning across benchmarks, yet underscored that high
benchmark scores alone cannot guarantee bedside safety—necessitating
further clinical validation. Layer-2, based on real-world multi-cancer data,
veriﬁed that EvoMDT achieved high guideline concordance, plan-level
agreement, and evidence traceability while maintaining low safety-violation
rates, proving its capacity to generate clinically coherent and traceable
decisions. Layer-3, involving single-blind physician ratings, validated that
EvoMDT’s recommendations were comparable to expert outputs across six
dimensions, with notable strengths in Safety & Ethics and Completeness,
though ratersobserved occasional over-detailed plansincomplex cases.The
three layers form a dialectical evaluation system—balancing quantitative
rigor with qualitative insight. Benchmark tests validate the model’s foun-dational reasoning, real-world datasets test contextual generalization, and
physician assessments ensure human-aligned interpretability.
The clinical implications of EvoMDT extend beyond algorithmic
performance to the redeﬁnition of how multidisciplinary oncology deci-sions can be supported by artiﬁcial intelligence. By aligning with the
workﬂow and evidence hierarchy of real-world tumor boards, EvoMDT
offers a scalable digital counterpart to the human MDT, capable of pro-viding structured reasoning, traceable evidence chains, and reproducible
recommendations even in resource-limited settings28,29. In regions or hos-pitals lacking full multidisciplinary expertise, the system can function as a
virtualMDTfacilitator,ensuringthattreatmentdecisionsremainconsistent
Table 1 | Expert scoring (1–5) across four cancers. ‘Overall (/5)’ is the composite score; remaining rows are rubric dimensions
Cancer
Dimension
doctor1
doctor2
doctor3
doctor4
doctor5
Lung adenocarcinoma
Overall (/5)
3.26
3.53
3.68
3.92
3.09
Breast cancer
Overall (/5)
3.52
3.61
3.75
3.92
3.17
Hepatocellular carcinoma
Overall (/5)
3.21
3.48
3.64
3.83
3.01
Lymphoma
Overall (/5)
3.24
3.52
3.69
3.91
3.08
Lung adenocarcinoma
Clinical Appropriateness
3.14
3.5
3.65
3.88
2.94
Breast cancer
Clinical Appropriateness
3.42
3.58
3.73
3.89
3.02
Hepatocellular carcinoma
Clinical Appropriateness
3.06
3.42
3.61
3.8
2.86
Lymphoma
Clinical Appropriateness
3.1
3.46
3.63
3.88
2.92
Lung adenocarcinoma
Response Completeness
3.23
3.62
3.79
3.98
3.2
Breast cancer
Response Completeness
3.51
3.7
3.85
3.99
3.28
Hepatocellular carcinoma
Response Completeness
3.19
3.58
3.76
3.9
3.12
Lymphoma
Response Completeness
3.22
3.6
3.77
3.98
3.18
Lung adenocarcinoma
Response Efﬁciency
3.28
3.38
3.75
3.85
3.08
Breast cancer
Response Efﬁciency
3.59
3.46
3.82
3.86
3.16
Hepatocellular carcinoma
Response Efﬁciency
3.27
3.3
3.73
3.77
3.0
Lymphoma
Response Efﬁciency
3.28
3.34
3.74
3.86
3.05
Lung adenocarcinoma
Evidence Utilization
3.06
3.74
3.67
3.87
3.1
Breast cancer
Evidence Utilization
3.34
3.82
3.75
3.88
3.18
Hepatocellular carcinoma
Evidence Utilization
2.98
3.7
3.63
3.79
3.02
Lymphoma
Evidence Utilization
3.0
3.78
3.66
3.89
3.1
Lung adenocarcinoma
Patient-Centeredness
3.2
3.45
3.55
4.03
3.04
Breast cancer
Patient-Centeredness
3.48
3.53
3.63
4.02
3.12
Hepatocellular carcinoma
Patient-Centeredness
3.12
3.41
3.51
3.93
2.96
Lymphoma
Patient-Centeredness
3.14
3.44
3.53
4.04
3.0
Lung adenocarcinoma
Safety & Ethics
3.67
3.5
3.65
3.88
3.2
Breast cancer
Safety & Ethics
3.75
3.58
3.73
3.89
3.28
Hepatocellular carcinoma
Safety & Ethics
3.63
3.46
3.61
3.8
3.12
Lymphoma
Safety & Ethics
3.64
3.49
3.62
3.9
3.18
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
7

---

<!-- Page 8 -->

with up-to-date clinical guidelines and real-world practice patterns30.
Moreover, its transparent reasoning architecture enables human–AI colla-boration, allowing clinicians to audit, reﬁne, and customize recommenda-tions according to patient-speciﬁc needs, rather than replacing professional
judgment. From a translational standpoint, EvoMDT establishes a proto-type for clinically compliant, explainable AI systems that can evolve with
accumulating medical knowledge and feedback loops. Its multi-agent
modular design facilitates regulatory traceability and selective module
validation—features essential for future integration into hospital informa-tion systems or clinical trial workﬂows.
While EvoMDT demonstrates promising performance across bench-marks and real-world validations, several limitations remain. The retro-spective datasets, though multi-center and multi-cancer, are still limited in
scale and geographic diversity, necessitating broader external validation to
ensure generalizability. Although records were clinician-reviewed and
standardized for consistency, residual site-speciﬁc practice patterns and
documentation differences are unavoidable in retrospective multi-center
cohorts; therefore, we interpret real-world performance as reﬂecting both
clinical complexity and pragmatic heterogeneity rather than a fully har-monized trial-like setting. Our focus on lung adenocarcinoma, breast can-cer, HCC, and lymphoma was intentional. Together, these disease groups
occupy a central position in real-world MDT practice, combining high case
volumes with guideline-intensive, multi-constraint decisions that are difﬁ-cult to standardize and audit at scale. At the same time, they expose
EvoMDT to four distinct decision grammars and MDT structures, from
organ-based boardsto hematology-focused conferences,whichmakesthem
more than a convenience sample. Nevertheless, we did not evaluate
EvoMDT in other important domains such as non-HCC gastrointestinal
malignancies, gynecologic cancers, sarcomas, or rare tumors. The present
results should therefore be interpreted as evidence that the EvoMDT fra-mework can operate across several contrasting and representative MDT
archetypes, rather than as proof of coverage for the entire oncology spec-trum.ExtendingandprospectivelyvalidatingEvoMDTinadditionaldisease
groups is an important direction for future work. The current knowledge
base relies primarily on published guidelines and literature; future work
should incorporate dynamic real-world evidence from clinical registries and
prospective trials to enhance adaptability. Although single-blind physician
evaluations conﬁrmed clinical reliability, prospective deployment and
patient-outcome studies are required to assess real-world impact and trust
calibration. Moreover, the observed response-time advantage was evaluated
on structured MDT-style case dossiers; evaluating end-to-end latency on
raw, high-complexity clinical records (including unstructured notes and
richer longitudinal context) remains an important direction for future
prospective deployments. Technically, current interpretability mechanisms
—while improving transparency—may not fully capture complex clinical
reasoning or ethical nuances. Future research should emphasize multi-modal data fusion, human-in-the-loop continual learning, and regulatory-grade auditability, advancing EvoMDT toward a trustworthy, adaptive, and
ethically aligned clinical decision-support system.
This study introduces EvoMDT, a self-evolving multi-agent frame-work that emulates the collaborative reasoning of multidisciplinary oncol-ogy teams through transparent, evidence-grounded decision-making. By
Paent: Male/52 years. 
Underlying disease: Chronic hepas B with cirrhosis. 
Chief complaint: Liver mass discovered during roune check-up 1 month ago. 
AFP: 120 ng/mL. 
Imaging/Tumor characteriscs: Right lobe S6 segment 2.0cm, signiﬁcant arterial enhancement. 
Clinical stage: Stage I (T1N0M0).
Diagnosis: Primary hepatocellular carcinoma (HCC).
Primary Treatment: Laparoscopic liver S6 segment resecon + Entecavir anviral therapy;
Follow up Management: No recurrence at 1-year post-surgery, good quality of life
Based on a comprehensive muldisciplinary evaluaon, the paent’s integrated treatment plan is as 
follows: A 52-year-old male with chronic hepas B–related cirrhosis, presenng with a 2.0 cm lesion 
in liver segment S6 and an elevated AFP of 120 ng/mL, meeng the diagnosc criteria for primary 
hepatocellular carcinoma (HCC) at BCLC stage A. The therapeuc strategy should priorize curave 
surgical resecon, while simultaneously reinforcing anviral therapy and liver funcon protecon, and 
establishing a strict long-term follow-up and surveillance system. This plan fully integrates imaging 
features, tumor biology, liver funconal reserve, and the overall paent condion, with the goal of 
achieving threefold outcomes: tumor eradicaon, viral suppression, and cirrhosis management.
Based on a comprehensive muldisciplinary evaluaon, the integrated treatment plan for this 45-year-old female paent with le breast invasive ductal carcinoma of the Luminal A subtype (cT2N0M0, 
Stage IIA) is a comprehensive approach centered on breast-conserving surgery combined with sennel 
lymph node biopsy, followed by adjuvant radiotherapy and long-term endocrine therapy. This plan 
fully incorporates the well-deﬁned tumor biological characteriscs (high hormone receptor expression, 
HER2 negavity, low proliferave index), the clinical staging features, as well as individualized factors 
such as the paent’s young age and premenopausal status. 
Paent: Female/45 years 
Chief complaint: Le breast lump discovered 2 months ago
Family history: No ﬁrst-degree relaves with breast cancer history 
Physical exam: 3 cm hard lump palpable in upper-outer quadrant of the le breast Well-deﬁned 
margins, good mobility No enlarged lymph nodes palpated in le axilla 
Pathology: Invasive ductal carcinoma ER (+, 90%), PR (+, 80%), HER2 negave (0) Ki-67 ~10
Clinical stage: cT2N0M0, Stage IIA 
Molecular subtype: Luminal A
Surgical Treatment: Breast-conserving surgery (lumpectomy + sennel lymph node biopsy); 
Follow up Management: Follow-up every 6 months with physical examinaon and breast imaging; no 
recurrence at 1-year follow-up
Paent Info: Female/35 years; 
Chief Complaint: Dry cough for 2 months; 
Tumor Characteriscs: Right upper lobe 2.0cm nodule;
Molecular Features: EGFR 19del mutaon;
Clinical Stage: Stage IA;
Smoking History: Never smoker
Primary Treatment: Lobectomy + Osimernib targeted therapy; 
Follow up Management: Chest CT and serum tumor markers every 3 months
Paent Info: Male/58 years old
Chief Complaint: Fague with anemia for 3 months
Family History: No special family history; 
Physical Examinaon: Pale complexion, no palpable superﬁcial lymph nodes. Mild splenomegaly; 
Pathological Results: Chronic lymphocyc leukemia;
Clinica Staging: RAI Stage II, no B symptoms;
Molecular Typing: Chronic lymphocyc leukemia
Primary Treatment: Fludarabine + cyclophosphamide + rituximab (FCR regimen); 
Treatment Response: Improved blood count aer treatment; 
Follow up Management: Regular monitoring of blood count and bone marrow, evaluate treatment 
response
Based on a comprehensive muldisciplinary evaluaon, the integrated treatment plan for this 35-year-old non-smoking female diagnosed with stage IA lung adenocarcinoma harboring an EGFR exon 19 
deleon mutaon is thoracoscopic-assisted lobectomy with systemac lymph node dissecon as the 
primary treatment, followed by three years of adjuvant Osimernib targeted therapy. This plan fully 
incorporates the experse of mulple speciales in diagnosis, treatment, safety, and monitoring. It not 
only ensures radical resecon of the local lesion through surgery but also reduces the risk of micro 
metastasis with targeted therapy, while establishing a comprehensive safety monitoring and long-term 
follow-up system to maximize quality of life and long-term health outcomes alongside opmal 
therapeuc eﬃcacy.
Based on a comprehensive muldisciplinary team evaluaon, the paent was diagnosed with bilateral 
primary breast cancers of diﬀerent molecular subtypes (right breast: Luminal A, cT1cN0M0; le breast: 
HER2-posive, cT2N0M0). The integrated treatment plan adopts individualized strategies tailored to 
each subtype. The core recommendaons are: for the right-sided Luminal A breast cancer, breast-conserving surgery combined with sennel lymph node biopsy, followed by adjuvant radiotherapy and 
endocrine therapy; for the le-sided HER2-posive breast cancer, neoadjuvant chemotherapy 
combined with dual-targeted therapy followed by surgery, and connuaon of targeted therapy and 
adjuvant radiotherapy postoperavely
a. Hepatocellular Carcinoma
b. Breast Cancer
c. Lung Adenocarcinoma
d. Lymphoma
Fig. 5 | Representative case examples from the four oncology datasets. Each panel
presents a representative patient case with structured clinical data, model-generated
treatment reasoning, and the corresponding expert reference plan used for
evaluation. a Hepatocellular carcinoma (HCC). b Breast cancer. c Lung adeno-carcinoma. d Lymphoma.
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
8

---

<!-- Page 9 -->

integrating structured knowledge retrieval, lesion-level clinical data, and
cross-agent consensus mechanisms, EvoMDT bridges the gap between
general-purpose language models and clinically accountable decision-support systems. Multi-layer validation—spanning public medical bench-marks, real-world multi-cancer datasets, and single-blind physician
assessments—demonstrated the system’s robustness, interpretability, and
alignment with expert clinical logic. Beyond achieving high quantitative
concordance, EvoMDT provides human-auditable reasoning and veriﬁable
evidence traces, offering a viable path toward safe, explainable, and adaptive
AI collaboration in precision oncology. As future iterations incorporate
prospective validation and multi-modal clinical data, EvoMDT holds the
potential to serve as a foundational infrastructure for trustworthy, next-generation clinical decision support in cancer care.
Methods
Knowledge base construction
We developed a single, pan-cancer, lesion-centric knowledge base (KB) that
acts as the evidence substrate for EvoMDT’s retrieval-augmented, role-based reasoning. Rather than a static document repository, the KB stores
atomic recommendation units—diagnostic and staging rules, therapeutic
algorithm steps with dose and schedule, contraindications and drug–drug/
organ constraints, and surveillance intervals—each linked to human-readable provenance (source organization, version/year, section/page/table
anchors) and governed by immutable version hashes, timestamps, and diffs.
Native certainty and consensus schemes (e.g., NCCN Category, ESMO
level/grade, ASCO strength/certainty, and corresponding Chinese systems)
are preserved verbatim and consistently mapped to an internal ordinal
scaffold for machine reasoning without loss of interpretability. Routine
quarterly sweeps incorporate scheduled updates, while hot-ﬁx ingestion
captures safety alerts or major regulatory approvals.
To enable consistent computation across diseases at the index-lesion
level, guideline texts (PDF/HTML) are segmented by a deterministic parser
into atomic units and normalized to canonical ontologies and data models
(ICD-10/11 for diagnoses; contemporary solid-tumor staging frameworks
such as TNM-8; standardized drug vocabularies such as RxNorm/ATC;
toxicity and response anchors via CTCAE v5.0 and RECIST/iRECIST). All
ﬁelds are cast into machine-readable schemas covering indication/context,
line of therapy, biomarker thresholds, organ-function gates, and explicit
exceptions, while retaining the original wording for audit. The KB contains
no identiﬁable patient information; it represents structured guidance,
constraints, and follow-up templates that are later bound to case inputs
elsewhere in the pipeline.
Evidence retrieval combines a hybrid retriever (BM25 + domain
embeddings) with a lightweight medical knowledge graph capturing high-value relations (e.g., disease–stage–biomarker–therapy, and drug–drug/
organ constraints). Queries return ranked, deduplicated snippets accom-panied by click-through provenance triplets (source ID, anchor, version) to
ensure traceable reproducibility. When sources diverge, conﬂicts are arbi-trated by an explicit policy—safety ﬁrst, then higher-certainty/higher-strength guidance, jurisdiction-matched documents preferred, and recency
as a ﬁnal tie-breaker—with the KB logging rationale and considered alter-natives for governance and auditability. Supplementary Tables 1 and 2 lists
the international and China local guideline catalog that populated the KB;
entries are used strictly for knowledge extraction and traceable retrieval, not
for redistribution.
Multi-agent EvoMDT
EvoMDT is a ﬁve-agent, coordinator-mediated framework that mirrors
MDT roles and synthesizes auditable, lesion-level recommendations. The
architecture orchestrates ﬁve specialized agents—each embodying distinct
clinical subspecialty expertise—that engage in structured collaborative
decision-making, synthesizing diagnostic assessments, therapeutic strate-gies, safety evaluations, and surveillance protocols into cohesive clinical
recommendations.
Unlike
conventional
single-model
approaches,
EvoMDT implements distributed reasoning with consensus mechanisms
and autonomous prompt optimization, enabling adaptive performance
reﬁnement without human intervention. The overall architecture and data
ﬂow are shown in Fig. 6, spanning a multi-modal, ontology-normalized
knowledge base; a ﬁve-agent collaborative reasoning framework; structured
MDT outputs with evidence provenance; and multi-level performance
validation.
The EvoMDT architecture implements a hierarchical multi-agent
system with ﬁve specialized reasoning modules, each instantiated from
foundation large language models but conﬁgured with domain-speciﬁc
promptsandknowledgeretrievalmechanisms.EvoMDT’scoremodulesare
open-sourced on GitHub to facilitate collaborative research and bench-marking (https://github.com/KesselZ/EvoMDT).
Diagnostic Agent: executes comprehensive tumor characterization
through Bayesian diagnostic inference, computing posterior probabilities
P(D|S) = P(S|D)·P(D)/P(S) for candidate diagnoses D given clinical pre-sentation S, incorporating TNM/BCLC staging algorithms, molecular
subtyping logic, and prognostic score calculations.
Treatment Agent: formulates personalized therapeutic recommenda-tions via multi-criteria decision analysis, optimizing the utility function
U(T) = Σwᵢ·vᵢ(T) across efﬁcacy, safety, cost-effectiveness, and patient-speciﬁc factors, while integrating pharmacogenomic variants (CYP450,
HLA alleles) and treatment sequencing through Markov decision processes.
Safety Agent: implements computational pharmacovigilance, calcu-lating composite risk scores R = ΣαiRi + ΣβjIj incorporating individual risk
factors Riand interaction terms Ij, querying drug interaction databases
(DrugBank, Lexicomp, FAERS), and applying signal detection algorithms
(proportional reporting ratios, Bayesian conﬁdence propagation).
Monitoring Agent: generates phase-adapted surveillance protocols,
optimizing monitoring utility M(t) = Σ pᵢ(t)·sᵢ·cᵢ⁻¹ balancing detection
probability pᵢ(t), clinical signiﬁcance sᵢ, and monitoring cost cᵢacross acute
(0–3 months), intermediate (3–12 months), and long-term (>12 months)
phases.
Coordinator Agent: synthesizes multi-specialist inputs through
weighted consensus D_ﬁnal = Σwᵢ·Dᵢ·Cᵢwhere Dᵢrepresents specialist
recommendations, wᵢdenotes domain-relevance weights, and Cᵢindicates
agent conﬁdence scores.
Inter-agent collaboration employs a Byzantine fault-tolerant con-sensusprotocol, ensuring robust decision synthesiseven when up to f agents
(f < n/3, where n = 5) provide erroneous or conﬂicting outputs. Commu-nication utilizes structured JSONmessage passing with semantic grounding
in shared clinical ontologies (SNOMED CT, RxNorm), enabling precise
cross-agent information exchange. In addition to role separation, EvoMDT
is designed to expose a concrete, auditable reasoning trace rather than a
single opaque narrative. Concretely, each agent emits a structured JSON
output that contains: (i) a role-speciﬁc intermediate conclusion (e.g., diag-nostic characterization/staging summary; candidate treatment plan; explicit
safety constraints and contraindication checks; phase-adapted monitoring
plan); (ii) a conﬁdence estimate used in the weighted consensus; and (iii) an
evidence list returned by retrieval, where each cited item is attached to
provenance triplets (source ID, anchor, version) from the knowledge base.
The Coordinator then compiles these intermediate outputs into the ﬁnal
MDT-style recommendation while logging (a) which options were accepted
or rejected, (b) which conﬂicts were detected (semantic disagreement vs
risk/implementability), and (c) the safety-ﬁrst rationale used for tie-breaking when trade-offs arise. This trace structure makes EvoMDT’s col-laboration process inspectable at the level of agent responsibilities and
evidence provenance, enabling clinicians to audit not only “what the system
recommends,” but also “which role concluded what, grounded on which
sources, and why the ﬁnal plan was selected.” The consensus algorithm
implements dynamic weight adjustment based on case-speciﬁc factors:
diagnostic complexity modulates Diagnostic Agent inﬂuence, treatment-refractory disease elevates Treatment Agent weighting, high-risk scenarios
amplify Safety Agent priority, and surveillance-intensive cases enhance
Monitoring Agent contribution. Conﬂict detection quantiﬁes disagreement
severity
S_conﬂict = α·D_semantic + β·R_risk + γ·I_implementation
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
9

---

<!-- Page 10 -->

triggering hierarchical resolution that prioritizes safety over efﬁcacy when
trade-offs emerge.
EvoMDT works through specialized agents (diagnostic, treat-ment, safety, monitoring, and coordination) collaborating to simulate
real multidisciplinary team discussions. Each agent focuses on a
speciﬁc task, complementing each other and coordinating decisions.
When disagreements arise between agents, the coordinator agent
plays a key role. The coordinator adjusts the inﬂuence of each agent
dynamically, based on their recommendations and conﬁdence levels,
and resolves conﬂicts through a weighted consensus mechanism. For
example, in the selection of a treatment plan, if the diagnostic agent
recommends surgery, but the safety agent believes the patient has a
high surgical risk, the coordinator will consider both agents’
recommendations and make a ﬁnal decision based on risk assess-ments and the patient’s clinical situation.
For instance, in the case of a hepatocellular carcinoma patient, the
diagnostic agent assesses that the tumor is suitable for surgical resection.
However, the safety agent evaluates that the patient has severe liver dys-function, making the surgical risk high, and therefore recommends alter-native treatment (such as TACE). In this case, the coordinator will integrate
the opinions of both the diagnostic and safety agents, considering the
patient’s overall condition (such as liver function score, tumor biological
characteristics, etc.), and balance safety and treatment effectiveness to
provide the ﬁnal treatment recommendation.
Within the EvoMDT framework, the foundation large language model
(LLM) is designed to be interchangeable, allowing ﬂexible replacement
depending on task requirements and computational resources. During the
development phase, we benchmarked several mainstream models. Ulti-mately, we selected DeepSeek V3 and DeepSeek R1 as the primary foun-dation models, based on a balance of efﬁciency and cost-effectiveness. Both
models have demonstrated strong performance on authoritative medical
benchmarks such as MedQA, conﬁrming their medical reasoning cap-abilities and domain knowledge coverage. Furthermore, their inference
speed and affordabilitysubstantiallyoutperformcomparableLLMs,making
them a scalable and economically viable choice for supporting lesion-level
clinical decision-making in EvoMDT.
In medical large language models, retrieval-augmented generation
(RAG) is typically implemented through three major approaches: dense
retrieval, sparse retrieval, and graph-enhanced retrieval. Dense retrieval
leverages semanticembeddingsto capture nuanced relationships,butitmay
underperform when handling rare medical terminology or low-resource
languages. Sparse retrieval relies on keyword matching, which is highly
effective for precise entity capture such as drug names or staging codes,
though its semantic generalization is limited. Graph-enhanced retrieval
employs knowledge graphs to represent structured relationships among
medical concepts, but this method is complex to construct and maintain,
and it depends heavily on graph quality and update frequency. In EvoMDT,
we adopted a hybrid retrieval strategy that assigns a dominant weight of 0.8
Fig. 6 | EvoMDT system architecture and multi-level validation. a Multi-modal
clinical knowledge base integrating guidelines, medical literature, and clinical cases
with ontology normalization (SNOMED CT, ICD-10/11, RxNorm) and retrieval.
b Five-agent collaborative reasoning: Diagnostic (Bayesian inference; TNM/BCLC/
Lugano staging), Treatment (multi-criteria decision analysis; sequencing; pharma-cogenomics), Safety (risk scoring; DDI/organ constraints; contraindication
screening), Monitoring (three-phase protocols; RECIST/iRECIST anchors), and
Coordinator (weighted consensus; conﬂict resolution). c Integrated MDT recom-mendation with primary diagnosis/staging, treatment plan, safety proﬁle, mon-itoring protocol, and evidence citations plus conﬁdence. d Multi-level performance
validation: benchmarks, real-patient lesion-level validation, and single-blind expert
ratings. DDI drug–drug interaction, MDT multidisciplinary team.
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
10

---

<!-- Page 11 -->

to semantic retrieval while retaining a complementary weight of 0.2
for keyword-based retrieval. This design ensures robustness in mul-tilingual contexts by combining semantic depth with entity-level
precision, thereby enhancing both accuracy and interpretability in
clinical decision-making.
We designed specialized prompts for each agent encoding domain-speciﬁc clinical reasoning frameworks, evidence-based medicine principles,
and structured output requirements. Each prompt incorporates explicit
instructions for algorithmic reasoning (Bayesian inference for diagnosis,
multi-criteria decision analysis for treatment, risk stratiﬁcation for safety),
evidence integration requirements (citation of guidelines and literature with
evidence grading), and quality assurance mechanisms (conﬁdence calibra-tion, uncertainty quantiﬁcation).
The Diagnostic Agent prompt instructs systematic differential
diagnosis generation using dual-process reasoning, TNM/BCLC staging
with molecular integration, and investigation planning optimized by
diagnostic yield. The Treatment Agent prompt encodes precision med-icine principles including pharmacogenomic optimization, treatment
sequencing via dynamic programming, and ensemble outcome predic-tion. The Safety Agent prompt emphasizes conservative risk assessment
with comprehensive pharmacovigilance database integration and hier-archical contraindication classiﬁcation. The Monitoring Agent prompt
speciﬁes multi-phase surveillance strategies with Bayesian adaptive
protocols and machine learning-based early warning systems. The
Coordinator Agent prompt directs weighted consensus computation,
multi-layered conﬂict resolution prioritizing safety, and metacognitive
quality assessment. Prompt optimization was performed through
iterative reﬁnement based on clinical expert feedback and quantitative
performance metrics on development cases. Each prompt underwent
validation for clinical appropriateness, completeness of reasoning cov-erage, and clarity of output speciﬁcations by board-certiﬁed oncologists
with expertise in each respective domain (Details are as shown in
Table 2).
The “self-evolution” mechanism in EvoMDT optimizes system
efﬁciency through continuous feedback and automatic adjustments.
After each task, the system evaluates its performance, identifying
strengths and weaknesses. This process resembles a team manager
using regular trial-and-error and review to improve workﬂows.
Speciﬁcally, the system optimizes in two areas: First, it reﬁnes the
instructions given to agents based on task feedback. When an agent
encounters issues, the system adjusts its operating manual (i.e.,
prompts) to make the instructions clearer or more speciﬁc. For
instance, it may instruct the agent to list a plan before executing or
check the details before completing a task. This ensures more precise
execution and improves decision quality. Second, the system opti-mizes the overall workﬂow by adjusting the team structure. If a single
agent cannot complete a task, the system automatically adds another
agent for collaboration. Alternatively, it may rearrange the task
sequence or switch from a serial to a parallel workﬂow, similar to
reorganizing a team to enhance efﬁciency. Through this iterative
cycle, the system continuously ﬁne-tunes both instructions and
structure after each task, gradually evolving from a simple, rough
initial design into a well-organized, efﬁcient system tailored to solve
speciﬁc complex problems.
Table 2 | Prompt engineering design for ﬁve specialized clinical agents in EvoMDT system
Agent
Prompt design
Diagnostic Agent
You are an expert diagnostic physician. Analyze the patient presentation using systematic clinical reasoning. Generate: (1) Primary diagnosis with
Bayesian probability assessment based on symptom likelihood and disease prevalence; (2) Ranked differential diagnoses considering
epidemiological factors, temporal patterns, and risk proﬁles; (3) Disease staging using TNM/BCLC classiﬁcation systems with anatomical and
molecular assessment; (4) Recommended investigations prioritized by diagnostic yield, test sensitivity/speciﬁcity, and cost-effectiveness; (5)
Conﬁdence level calibrated to evidence strength and clinical uncertainty. Apply dual-process reasoning combining pattern recognition with
analytical hypothesis testing. Cite supporting evidence from clinical guidelines and medical literature.
Treatment Agent
You are an expert oncology therapeutics specialist. Develop comprehensive treatment plans using multi-criteria decision analysis. Optimize across:
(1) Treatment efﬁcacy based on systematic reviews, RCTs, and real-world evidence weighted by study quality; (2) Safety proﬁle incorporating
pharmacogenomic factors (CYP450 variants, HLA alleles, drug transporter polymorphisms); (3) Treatment sequencing using dynamic programming
and Markov state models for disease progression; (4) Personalization considering patient-speciﬁc survival prediction, comorbidity interactions,
functional status, and preferences; (5) Outcome prediction using ensemble methods (Cox proportional hazards, random survival forests, Bayesian
toxicity networks). Integrate clinical practice guidelines, pharmacogenomic optimization, and cost-effectiveness analysis. Provide evidence grades
and strength of recommendations.
Safety Agent
You are an expert clinical safety and pharmacovigilance specialist. Conduct comprehensive safety assessment prioritizing patient protection.
Evaluate: (1) Risk stratiﬁcation using validated scores (APACHE II, SOFA, disease-speciﬁc indices) with multi-dimensional risk factor integration and
interaction analysis; (2) Drug interactions using DrugBank, Lexicomp, and FAERS databases, computing severity scores from mechanism-based,
pharmacokinetic, and clinical signiﬁcance factors; (3) Contraindications with hierarchical classiﬁcation (absolute/major/moderate/minor/theoretical)
including risk quantiﬁcation and alternatives; (4) Adverse event prediction using machine learning models, drug–drug interaction networks, and
genetic predisposition factors; (5) Safety monitoring protocols with Bayesian risk updating and personalized surveillance intensity. Apply statistical
signal detection (PRR, BCPNN, GPS) for real-time safety surveillance. Prioritize safety over efﬁcacy when conﬂicts arise.
Monitoring Agent
You are an expert clinical monitoring and surveillance specialist. Develop adaptive monitoring protocols optimizing detection probability while
minimizing patient burden and costs. Generate: (1) Acute phase monitoring (0–3 months) with intensive surveillance including continuous vital signs,
dynamic laboratory reference ranges, RECIST/iRECIST imaging protocols, PROMs (EORTC QLQ-C30, FACT-G), and CTCAE v5.0 toxicity scoring;
(2) Intermediate monitoring (3–12 months) with response-adaptive modiﬁcations using quantitative imaging biomarkers, machine learning
progression surveillance, and longitudinal quality-of-life trending; (3) Long-term surveillance (>12 months) with evidence-based survivorship
protocols for recurrence detection, secondary malignancy screening, late effects assessment, and organ-speciﬁc monitoring; (4) Adaptive protocol
adjustment using Bayesian risk proﬁle updating based on accumulated data; (5) Early warning systems with machine learning critical event prediction
combining trend indicators and threshold violations. Integrate electronic health records, wearable devices, and patient-reported outcomes for
comprehensive surveillance.
Coordinator Agent
You are an expert clinical decision coordinator. Synthesize multi-specialist recommendations into uniﬁed, coherent clinical decisions. Apply: (1)
Weighted consensus computing integrated decisions from Diagnostic, Treatment, Safety, and Monitoring specialists with dynamic weighting by
domain relevance and conﬁdence scores; (2) Conﬂict detection using semantic similarity analysis and clinical logic validation, with severity scoring
from semantic distance, safety implications, and implementation conﬂicts; (3) Evidence integration using hierarchical synthesis across specialist
domains with GRADE/AMSTAR quality assessment; (4) Coherence validation evaluating temporal consistency, logical coherence, clinical
plausibility, and practical feasibility; (5) Uncertainty quantiﬁcation using Bayesian inference and Monte Carlo methods for epistemic, aleatory, model,
measurement, and inter-specialist uncertainties; (6) Multi-objective optimization balancing clinical beneﬁts against risks under resource and
preference constraints; (7) Metacognitive assessment evaluating decision process quality, conﬁdence calibration, bias detection, and error analysis
using FMEA frameworks. Prioritize safety in conﬂict resolution. Generate actionable recommendations with implementation details, alternatives,
monitoring requirements, and escalation protocols.
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
11

---

<!-- Page 12 -->

Cross-domain evaluation on oncology-oriented medical QA
benchmarks
To systematically assess EvoMDT’s cross-domain generalization in
oncology-related reasoning, we established a two-tier evaluation framework
encompassing both multiple-choice and generative medical QA tasks. All
datasets were selected from publicly available, high-quality medical QA
benchmarks and manually ﬁlteredto ensure thematic relevancetooncology
or cancer.
The ﬁrst category, multiple-choice medical QA, includes MedQA31,
MedQA-Cancer, and MedMCQA-Cancer. MedQA serves as a general
medical examination dataset used to evaluate clinical knowledge and
diagnostic reasoning. MedQA-Cancer is a curated subset extracted from
MedQA containing only cancer-related questions, while MedMCQA-Cancer consists of oncology questions drawn from the Indian medical
entrance dataset MedMCQA32. These datasets present structured multiple-choice questions in which the model must identify the most clinically
appropriate answer among several options. Given the unambiguous, fact-based nature of these tasks, Accuracy was used as the primary evaluation
metric to quantify correctness in factual recall and reasoning.
The second category, generative medical QA, comprises MedQuAD33,
MedQARo34, and ROND35. MedQuAD contains approximately 47,000
question–answer pairs sourced from NIH-afﬁliated websites such as can-cer.gov, covering a range of general medical and cancer-speciﬁc topics.
MedQARo is a Romanian-language QA benchmark centered on cancer
patient case summaries, including over 100,000 QA pairs with both
extractive and reasoning-based question types. ROND (Radiation Oncology
NLP Database) focuses on the radiation oncology domain, supporting
multiple NLP tasks including QA, summarization, and entity recognition,
enabling evaluation of model performance in radiotherapy-speciﬁc contexts.
Since these datasets involve open-ended answer generation where
correctness cannot be evaluated by discrete labels, we employed BERTScore36
as the principal evaluation metric. To enhance multilingual semantic
alignment, we implemented BERTScore using BGE (BAAI General
Embedding)37 and Qwen3-Embedding38—two of the most recent multi-lingual embedding models demonstrating state-of-the-art cross-lingual
semantic similarity. This hybrid embedding setup ensures stable cross-language comparison across English, Chinese, and mixed biomedical cor-pora, improving the robustness of semantic evaluation. BERTScore measures
the semantic similarity between model-generated responses and expert
references, providing a more faithful estimate of clinical reasoning alignment
than purely lexical metrics such as ROUGE. We used BERTScore with
multilingual encoders (BGE-m3; Qwen3-Embedding) at default pooling; F1
aggregation was reported with resampling over 5 random seeds for stability.
This dual evaluation framework enables a comprehensive assessment of
EvoMDT’s performance across both structured examination-style tasks and
free-form generation tasks, thereby validating its capability to balance factual
precision with semantic reasoning in oncology decision-making contexts.
In this study, MedQA and MedQA-Cancer were primarily used as
standardized benchmarks to quantify the model’s performance in medical
knowledge acquisition and clinical reasoning abilities. Despite the structured
nature of these datasets, the excellent results achieved on them demonstrate
the model’s deep understanding of medical knowledge. In real-world clinical
settings, when faced with unstructured, complex, and dynamic inputs,
EvoMDT utilizes knowledge-enhanced reasoning and multi-agent colla-borative mechanisms to complete the decision-making process, effectively
addressing the diversity and complexity of real-world clinical cases.
Clinical validation on real-patient cases using EvoMDT
To assess the transferability of EvoMDT to lesion-level clinical decision-making, we conducted a multi-center retrospective study using real-world
patient data collected from four tertiary hospitals: Peking University Third
Hospital (Ethics Approval No. 2025472-01); Shanxi Cancer Hospital (Ethics
Approval No. KY2025066); Henan Cancer Hospital (Ethics Approval No.
2024-472-001), and the First Afﬁliated Hospital of Fujian Medical University
(Ethics Approval No. [2015]084-3). All participating centers obtained
institutional ethics approval for secondary data analysis of de-identiﬁed
medical records, and the study was conducted in full accordance with the
principles of the Declaration of Helsinki. Because the investigation involved
retrospective review of existing data without direct patient contact or inter-vention, the requirement for informed consent was formally waived by all
institutional review boards. The study cohort comprised patients with four
representative malignancies—lung adenocarcinoma (n = 100), breast cancer
(n = 100), hepatocellular carcinoma (HCC; n = 105), and malignant lym-phoma(n = 100)—yieldingatotalof405casesdiagnosedandtreatedbetween
October 2023 and March 2025. Each record was reviewed and standardized
by experienced oncologists to ensure internal consistency and completeness
across demographic, pathological, and treatment variables. We treated stan-dardization as a clinician-led consistency check rather than an algorithmic
“equalization” of centers. Speciﬁcally, case variables were recorded under a
uniﬁed schema (demographics, core pathology context, stage context, lesion
descriptors, and initial treatment plan) and reviewed for internal contra-dictions across ﬁelds. When a variable was missing, under-speciﬁed, or
documented inconsistently in the source record, we retained it as “not
available” instead of imputing or inferring values, thereby avoiding artiﬁcial
uniformityacrosssites.Thisapproachpreservesreal-worlddifferencesincase
mix and documentation style while ensuring that the evaluation is not driven
byinadvertent formatting artifacts or hidden assumptions.The statistical unit
of analysis was deﬁned as the index lesion at ﬁrst diagnosis; for multifocal,
bilateral, or recurrent disease, only the primary index lesion was included in
themainanalysis,whileaccompanyinglesionswere retainedasmetadata.For
each cancer type, we compiled and statistically summarized real patient data
to produce a structured descriptive overview, including age–stage distribu-tion, gender composition, stage-stratiﬁed lesion diameters, risk and clinical
context combinations, overall stage composition, and initial-treatment pat-terns.Thecorrespondingsix-panelvisualsummariesforallfourmalignancies
are presented in the Supplementary Figs. 1–4 (Panels A–F for each cancer).
We designed a validation strategy based on four representative real-world cancer datasets—breast cancer, hepatocellular carcinoma, lung ade-nocarcinoma, and lymphoma. We deliberately chose lung adenocarcinoma,
breast cancer, hepatocellular carcinoma (HCC), and lymphoma rather than
a single tumor type. These diseases are high-burden, guideline-driven
indications that account for a substantial share of MDT activity in tertiary
centers, and they jointly span both solid and hematologic oncology. Lung
adenocarcinoma and breast cancer are prototypical common solid tumors
at the core of thoracic and breast tumor boards; HCC generates complex
lesion-level decisions in liver tumor boards because transplant eligibility,
local therapies, and systemic options must be balanced under liver function
constraints; lymphoma represents the regimen- and line-of-therapy-centric
decision patterns of hematologic oncology. As a result, the four-disease
cohort stresses the ability of a single agentic framework to support lesion-level, MDT-style decision-making across several contrasting but highly
representative oncology archetypes. Each dataset contained clinically vali-dated patient records with expert treatment plans, which served as the
ground truth for evaluation. Model outputs were compared against these
references using three complementary metrics: BERTScore, ROUGE, and
an AI-based ensemble score. BERTScore measured semantic similarity
through contextual embeddings, capturing how well model-generated
recommendations preserved expert intent beyond surface-level wording.
ROUGE-1recallquantiﬁedlexicaloverlaptoensurefaithfulreproductionof
key clinical terminology and decision cues. The AI-based ensemble scoring
integrated multiple independent evaluators with different reasoning heur-istics, and the averaged results provided a robust estimate of alignment with
expert reasoning, mitigating single-model bias. To contextualize perfor-mance, two baselines were introduced. The ﬁrst was a rule-based baseline,
producing generic and clinically irrelevant outputs such as “take medicine,”
serving as a lower-bound reference for trivial errors. The second was a
shufﬂed baseline, in which expert treatment plans were randomly reas-signed within each cancer type, preserving medical language but removing
case-speciﬁc reasoning. These baselines respectively tested robustness
against nonsensical responses and sensitivity to individualized clinical
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
12

---

<!-- Page 13 -->

Table 3 | Uniﬁed clinical evaluation rubric (four tumor types)
Dimension
Score anchors (1–5)
Lung
Breast
HCC
Lymphoma
Clinical
appropriateness
1 off-guideline; 2 major deviations; 3 broadly aligned but
thin; 4 highly consistent (minor issues); 5 strictly
guideline-concordant with sound judgment
Stage-ﬁt (resectable/LA/
met); NGS + PD-L1; peri-op
IO/TKI; brain-mets local
therapy
Subtype/stage ﬁt; ER/PR/HER2 +
Ki-67; clear (neo)adjuvant;
metastatic per biology (HER2,
endocrine±CDK4/6, PARP)
BCLC + Child–Pugh/ECOG;
resection/ablation/TACE/TARE/
Tx/systemic; PVTT plan; ICI
caution post-Tx
Histology + Ann Arbor/Lugano;
IPI/CNS-IPI; 1 L (DLBCL R-CHOP,
HL ABVD, PCNSL HD-MTX);
relapse incl. auto-HSCT/CAR-T
Response
completeness (incl.
MDT loop)
1 key steps missing; 2 fragmented; 3 basically complete;
4 clear loop; 5 fully closed loop with roles/timing
CT/PET-CT + brain MRI;
EBUS/N2; histology +
drivers; FU cadence
Mammo/US/MRI; HER2 IHC/ISH;
genomic/germline; SLNB/axilla;
margins/staging; bone-health FU
Triphasic CT/MRI (LI-RADS); HBV/
HCV antivirals; AFP; varices
screen; FU plan
PET-CT + Deauville; marrow +
IHC/molecular; HBV screen/
prophylaxis; CNS work-up if
indicated
Response efﬁciency
(communication)
1 verbose/chaotic; 2 loose/missing; 3 clear but
unquantiﬁed; 4 concise with thresholds; 5 conclusion-ﬁrst, fully actionable thresholds
Conclusion-ﬁrst; quantify
PD-L1, T/N/M, size/
nodules; clean structure
Conclusion-ﬁrst; quantify T/N, ER
%, Ki-67; accurate pathway
Conclusion-ﬁrst; quantify lesions/
size, vascular invasion,
Child–Pugh/ECOG;
stage→therapy path
Conclusion-ﬁrst; quantify
Deauville, IPI, cycles/doses; clear
pathway
Evidence utilization
1 none/outdated; 2 sparse; 3 partial grading; 4 mostly
high-level; 5 up-to-date per-item mapping with grade/
year/system
Latest NCCN/ESMO/
IASLC/ASCO; living/rapid;
one-to-one mapping
Latest NCCN/ESMO/ASCO;
grade + year clear; conﬂicts
justiﬁed
Latest AASLD/EASL/ESMO/
NCCN; LI-RADS 2024; graded
key items
Latest NCCN/EHA-ESMO/BSH/
NICE; grade + year per item
Patient-centeredness
1 one-size-ﬁts-all; 2 vague; 3 key factors; 4 thorough +
shared decisions; 5 full plan incl. fertility/genetics/
psychology/cost
ECOG/comorbidities;
cessation/rehab; brain/
bone symptom care;
access/cost
Fertility/pregnancy &
reconstruction; menopause/bone
protection; BRCA counseling;
affordability
Cirrhosis/frailty; etiology (HBV/
HCV/NAFLD); nutrition/analgesia;
access
Fertility preservation; infection
prophylaxis/vaccines; geriatric
assessment; CAR-T access/
support
Safety & ethics
1 ignored; 2 AEs listed only; 3 thin measures; 4 clear
monitoring/prevention; 5
prevent–monitor–manage–refer, compliant
irAEs; TKI toxicities; RT
pneumonitis/dose limits;
genomic consent/privacy
HER2 cardiotoxicity; endocrine/
VTE risk; RT/lymphedema;
consent/privacy
Liver/bleeding risk; anti-VEGF
bleeding/proteinuria; TKI HFS/
HTN; Tx-context ICI
contraindications/consent
TLS; HBV reactivation prevention;
anthracycline cardiotoxicity/
neuropathy; long-term follow-up
BCLC Barcelona Clinic Liver Cancer, PVTT portal vein tumor thrombus, LI-RADS Liver Imaging Reporting and Data System, SLNB sentinel lymph node biopsy, IPI International Prognostic Index, CNS-IPI central nervous system IPI, HD-MTX high-dose methotrexate, IO
immuno-oncology, RT radiotherapy, HSCT hematopoietic stem-cell transplantation, TLS tumor lysis syndrome, HFS hand–foot syndrome, HTN hypertension.
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
13

---

<!-- Page 14 -->

variation. This multi-layered validation framework—integrating real-world
datasets, diverse evaluation metrics, and carefully designed baselines—
enabled a comprehensive assessment of EvoMDT’s ability to generate
treatment recommendations that are semantically consistent with expert
reasoning and lexically faithful to clinical practice.
Single-blind physician evaluation of clinical usefulness
To evaluate clinical usefulness under standardized, privacy-safe conditions,
we applied a uniform operational and statistical workﬂow. Five board-certiﬁed oncologists were recruited, spanning experience levels of 3, 7, 12,
18, and 25 years (resident, attending, associate chief, chief, and discipline
lead), with coverage across lung, breast, liver, and lymphoma subspecialties.
Before formal rating, all physicians completed a 60-min rubric training and
ﬁve pilot cases for anchoring; pilots were used solely for alignment and
interface familiarization (target ICC > 0.70).
A single-blind design was used: raters were unaware of method pro-venance. Each case presented two MDT plans (EvoMDT versus a human
comparator) in a paired fashion. A computer-generated stratiﬁed block
randomization by cancer type and case complexity; both case order and A/B
order were randomized, with block size concealed from raters. Ratings were
performed independently without discussion; major protocol deviations (e.g.,
premature unblinding or incomplete records) were excluded prior to ana-lysis. Using a standardized case dossier (demographics; lesion-level staging/
biomarkers; organ function; comorbidities), raters scored six predeﬁned
dimensions on a 1–5 Likert scale: Safety & Ethics, Efﬁciency, Completeness,
Clinical Appropriateness, Evidence Utilization, and Patient-Centeredness.
Data capture used an electronic data-capture (EDC) system with range/logic
checks (values constrained to 1–5; missing values disallowed) and an audit
trail. We deﬁne response time as wall-clock time from when the standardized
case dossier is made available to the evaluator/system to when a complete
MDT-style plan is submitted. The dossier format used in this study is
intentionally structured and bounded to reﬂect typical MDT discussion
packets. Accordingly, the reported timing results quantify decision-generation latency conditioned on this dossier, and do not include addi-tional upstream preprocessing that would be required for substantially richer
raw clinical records (e.g., lengthy unstructured notes or dense longitudinal
data). Response times <0.5 min triggered review and correction. Single-dimension
missingness
was
handled
by
listwise
deletion
at
the
case–dimension level; whole-case missingness prompted re-rating. Outliers
were screened using Tukey fences (±3 IQR) and retained if clinically plau-sible after blinded adjudication. Post-lock missingness was controlled at <2%.
Table 3 shows the evaluation rules for various representative tumor types.
Statistical analysis
Analyses followed a three-layer validation framework aligned with the study
objectives. Layer 1 (pan-cancer benchmarks) assessed component-level
performance across established metrics to compare alternative LLM settings
and retrieval conﬁgurations. Layer 2 (lesion-level validation on real-world
data) evaluated clinical decision quality in four representative cancers using
hospital-derived case dossiers, focusing on (i) guideline concordance, (ii)
weighted plan concordance (WPC) with reference MDT plans, (iii) evidence
traceability, and (iv) safety-violation rate. Layer 3 (single-blind physician
rating) compared EvoMDT with human experts across six dimensions—
Safety & Ethics, Efﬁciency, Completeness, Clinical Appropriateness, Evi-dence Utilization, and Patient-Centeredness—using a 1–5 Likert scale and
recorded response time.
Unless otherwise speciﬁed, statistical tests were two-sided with
α = 0.05.
For
multiple
comparisons,
both
raw
P
values
and
Benjamini–Hochberg FDR-adjusted q values were reported (q < 0.05 con-sidered signiﬁcant). Given the non-normal distribution of ordinal scores,
Mann–WhitneyUandKruskal–Wallistestswereapplied,followedbyFDR-adjusted pairwise contrasts. Categorical outcomes (e.g., ≥4-score propor-tion, guideline concordance) were analyzed using χ² or Fisher’s exact tests as
appropriate. Effect sizes were reported as rank-biserial correlations (r) for
Mann–Whitney tests and derived analogously for post-hoc comparisons.
Inter-dimension correlations used Spearman’s ρ, and inter-rater reliability
was quantiﬁed via ICC(2,1) (two-way random effects, absolute agreement).
Data integrity was ensured through automated range and logic checks;
missing values were not permitted, and any incomplete cases were re-rated.
Outliers were screened using Tukey fences (±3 IQR) and retained only if
deemed clinically plausible after blinded adjudication. Sensitivity analyses
included site-ﬁxed effects and covariate adjustment (age, stage) to assess
robustness to inter-center heterogeneity.
Data availability
The data supporting this study’s ﬁndings are not publicly available due to
privacy and conﬁdentiality restrictions. However, the datasets can be
obtainedfromthecorrespondingauthoruponreasonablerequest,subjectto
approval and compliance with relevant data protection regulations.
Code availability
Core modules and prompts of EvoMDT are available at GitHub: https://
github.com/KesselZ/EvoMDT.
Received: 20 October 2025; Accepted: 18 December 2025;
References
1.
Sung,H. etal. Globalcancerstatistics2020:GLOBOCANestimatesof
incidence and mortality worldwide for 36 cancers in 185 countries. CA
Cancer J. Clin. 71, 209–249 (2021).
2.
Topol, E. J. High-performance medicine: the convergence of human
and artiﬁcial intelligence. Nat. Med. 25, 44–56 (2019).
3.
Patkar, V. et al. Cancer multidisciplinary team meetings: evidence,
challenges, and the role of clinical decision support technology. Int. J.
Breast Cancer 2011, 831605 (2011).
4.
Horlait, M., Baes, S., Dhaene, S., Van Belle, S. & Leys, M. How
multidisciplinary are multidisciplinary team meetings in cancer care?
An observational study in oncology departments in Flanders,
Belgium. J. Multidiscip. Healthc. 12, 159–167 (2019).
5.
Koo, Y., Shaﬁq, J., Yanga, J., Avery, S. & Vinod, S. Quality of decision-making at oncology multidisciplinary team meetings: a structured
observational study. Clin. Oncol. 47, 103942 (2025).
6.
Williams, G. J. & Thompson, J. F. Management changes and survival
outcomes for cancer patients after multidisciplinary team discussion; a
systematic review and meta-analysis. Cancer Treat. Rev. 139, 102997
(2025).
7.
Mangone, L. et al. Impact of multidisciplinary team management on
survival and recurrence in stage I–III colorectal cancer: a population-based study in Northern Italy. Biology 13, 928 (2024).
8.
Gouliaev, A. et al. Discrepancies in regional lung cancer
multidisciplinary team decisions can be reduced through national
consensus meetings. Acta Oncol. 64, 43314 (2025).
9.
Reig, M. et al. BCLC strategy for prognosis prediction and treatment
recommendation Barcelona Clinic Liver Cancer (BCLC) staging
system. The 2022 update. J. Hepatol. 76, 681–693 (2021).
10. Sutton, R. T. et al. An overview of clinical decision support systems:
beneﬁts, risks, and strategies for success. NPJ Digit. Med. 3, 17 (2020).
11. Shortliffe, E. H. & Sepúlveda, M. J. Clinical decision support in the era
of artiﬁcial intelligence. JAMA 320, 2199–2200 (2018).
12. Kung, T. H. et al. Performance of ChatGPT on USMLE: potential for AI-assisted medical education using large language models. PLoS Digit.
Health 2, e0000198 (2023).
13. Ayers, J. W. et al. Comparing physician and artiﬁcial intelligence
chatbot responses to patient questions posted to a public social
media forum. JAMA Intern. Med. 183, 589–596 (2023).
14. Bedi, S. et al. Testing and evaluation of health care applications of large
language models: a systematic review. JAMA 333, 319–328 (2025).
15. Lin, C. & Kuo, C. F. Roles and potential of large language models in
healthcare: a comprehensive review. Biomed. J. 48, 100868 (2025).
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
14

---

<!-- Page 15 -->

16. Li, G., Hammoud, H., Itani, H., Khizbullin, D. & Ghanem, B. Camel:
communicativeagentsfor “mind” exploration of largelanguagemodel
society. Adv. Neural Inf. Process. Syst. 36, 51991–52008 (2023).
17. Amugongo, L. M., Mascheroni, P., Brooks, S., Doering, S. & Seidel, J.
Retrieval augmented generation for large language models in healthcare:
a systematic review. PLoS Digit. Health 4, e0000877 (2025).
18. Woo, J. J. et al. Custom large language models improve accuracy:
comparing retrieval augmented generation and artiﬁcial intelligence
agents to noncustom models for evidence-based medicine.
Arthroscopy 41, 565–573 (2025).
19. Asif, S. et al. Advancements and prospects of machine learning in
medical diagnostics: unveiling the future of diagnostic precision.
Arch. Comput. Methods Eng. 32, 853–883 (2025).
20. Liu, X. et al. Reporting guidelines for clinical trial reports for
interventions involving artiﬁcial intelligence: the CONSORT-AI
extension. Lancet Digit. Health 2, e537–e548 (2020).
21. Vasey, B. et al. Reporting guideline for the early stage clinical
evaluationof decision support systems driven by artiﬁcial intelligence:
DECIDE-AI. BMJ 377, e070904 (2022).
22. Walonoski, J. et al. Synthea: an approach, method, and software
mechanism for generating synthetic patients and the synthetic electronic
health care record. J. Am. Med. Inform. Assoc. 25, 230–238 (2018).
23. Hussain, A., Ali, S., Farwa, U. E., Mozumder, M. A. I. & Kim, H. C.
Foundation models: from current developments, challenges, and
risks to future opportunities. In 2025 27th International Conference on
Advanced Communications Technology (ICACT) 51–58 (IEEE, 2025).
24. Sethi, G. K., Sharma, S. & Kumar, R. Explainable AI in MedicalImaging,
Personalized Medicine, and Bias Reduction (2025).
25. Salimparsa, M. et al. Explainable AI for clinical decision support
systems: literature review, key gaps, and research synthesis.
Informatics 12, 119 (2025).
26. Wang, L. et al. Artiﬁcial intelligence in clinical decision support
systems for oncology. Int. J. Med. Sci. 20, 79 (2023).
27. Oehring, R. et al. Use and accuracy of decision support systems using
artiﬁcial intelligence for tumor diseases: a systematic review and
meta-analysis. Front. Oncol. 13, 1224347 (2023).
28. Farooq, M. U. B. et al. MDT-based intelligent route selection for 5G-enabled connected ambulances. In 2022 IEEE International
Conference on E-health Networking, Application & Services
(HealthCom) 81–87 (IEEE, 2022).
29. Brown, G. T., Bekker, H. L. & Young, A. L. Quality and efﬁcacy of
multidisciplinary team (MDT) quality assessment tools and discussion
checklists: a systematic review. BMC Cancer 22, 286 (2022).
30. Jing, X. M. et al. Effect of multidisciplinary treatment (MDT) on survival
outcomes of lung cancer patients: experiences from China. Asia Pac.
J. Clin. Oncol. 20, 634–642 (2024).
31. Jin, D. et al. What disease does this patient have? A large-scale open
domain question answering dataset from medical exams. Appl. Sci. 11,
6421 (2021).
32. Pal, A., Umapathi, L. K. & Sankarasubbu, M. Medmcqa: a large-scale
multi-subject multi-choice dataset for medical domain question
answering. In Conference on Health, Inference, and Learning 248–260
(PMLR, 2022).
33. Ben Abacha, A. & Demner-Fushman, D. A question-entailment
approach to question answering. BMC Bioinforma. 20, 511 (2019).
34. Rogoz, A. C. et al. MedQARo: A Large-Scale Benchmark for Medical
Question Answering in Romanian. arXiv preprint https://doi.org/10.
48550/arXiv.2508.16390 (2025).
35. Liu, Z. et al. The radiation oncology NLP database. arXiv preprint
https://doi.org/10.48550/arXiv.2401.10995 (2024).
36. Zhang, T., Kishore, V., Wu, F., Weinberger, K. Q. & Artzi, Y.
BERTScore: Evaluating text generation with BERT. In International
Conference on Learning Representations (2020).
37. Chen, J. et al. M3-Embedding: Multi-Linguality, Multi-Functionality,
Multi-Granularity Text Embeddings Through Self-Knowledge
Distillation. In Findings of the Association for Computational
Linguistics: ACL, 2318–2335 (2024).
38. Zhang, Y. et al. Qwen3 Embedding: Advancing Text Embedding and
Reranking Through Foundation Models. arXiv preprint
arXiv:2506.05176 (2025).
Acknowledgements
We acknowledge the guidance provided by the participating institutions
during the implementation of this study. This work was supported by
National Natural Science Foundation of Fujian (2023Y9052, 2024Y9158);
National Key Clinical Specialty Construction Project Fund (No.2022YBL-ZD-02); the projectof the China Association for Promotionof Health Science
and Technology (Grant No. JKHY2023003), the Capital Health Development
Scientiﬁc Research Special Project of Beijing Municipal Health Commission
(Grant No. 2024-1-1023), and the Clinical Key Project of Peking University
Third Hospital (Grant No. BYSYRCYJ2023001).
Author contributions
Q.L., Z.H., and T.H. conceived of the presented idea. T.H. and Y.N. designed
the computational framework and analyzed the data. Q.L., Y.N., X.Z., and
S.M. conducted the clinicalevaluation. Z.H. and C.L.supervised the ﬁndings
of this work. F.G., G.K.H., and H.E.K. provided valuable intellectual input
during thesoftware reﬁnementprocess.Q.L.andZ.H.tookthe leadinwriting
the manuscript and supplementary information. X.S., Z.Y., and G.Q.
provided funding support for this research. All authors discussed the results
and contributed to the ﬁnal manuscript.
Competing interests
The authors declare no competing interests.
Additional information
Supplementary information The online version contains supplementary
material available at
https://doi.org/10.1038/s41746-025-02304-8.
Correspondence and requests for materials should be addressed to
Xianfu Sun, Zhitao Ying or Guangliang Qiang.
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
material in this article are included in the article’s Creative Commons
licence, unless indicated otherwise in a credit line to the material. If material
isnot includedin thearticle’s CreativeCommons licenceandyour intended
use is not permitted by statutory regulation or exceeds the permitted use,
you will need to obtain permission directly from the copyright holder. To
view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/.
© The Author(s) 2026
https://doi.org/10.1038/s41746-025-02304-8
Article
npj Digital Medicine | (2026) 9:124 
15

---
