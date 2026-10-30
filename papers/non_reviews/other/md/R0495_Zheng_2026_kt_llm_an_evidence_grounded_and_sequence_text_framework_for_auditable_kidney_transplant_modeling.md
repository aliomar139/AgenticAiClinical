---
title: "KT-LLM: an evidence-grounded and sequence text framework for auditable kidney transplant modeling."
first_author: "Zheng"
year: 2026
doi: "10.1038/s41746-025-02323-5"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0495_Zheng_2026_kt_llm_an_evidence_grounded_and_sequence_text_framework_for_auditable_kidney_transplant_modeling.pdf"
total_pages: 16
---

# KT-LLM: an evidence-grounded and sequence text framework for auditable kidney transplant modeling.

**Authors/First Author:** Zheng  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41746-025-02323-5  
**Source PDF:** [R0495_Zheng_2026_kt_llm_an_evidence_grounded_and_sequence_text_framework_for_auditable_kidney_transplant_modeling.pdf](../pdf/R0495_Zheng_2026_kt_llm_an_evidence_grounded_and_sequence_text_framework_for_auditable_kidney_transplant_modeling.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
https://doi.org/10.1038/s41746-025-02323-5
KT-LLM: an evidence-grounded and
sequence text framework for auditable
kidney transplant modeling
Check for updates
Haofeng Zheng1,2,5, Zihuan Luo1,2,5, Kaiming He1,5, Wangtianxu Zhou1, Zhiyi Kong1,3, Jieyi Dong1,
Qingfu Dai1,2 & Qiquan Sun1,2,3,4
We address a critical clinical gap in real-world kidney transplantation (KT), the long-standing disconnect
between structured longitudinal follow-up and text-deﬁned clinical rules, which often leads to inconsistent
reporting, poor policy compliance, and non-reproducible outcomes across centers. To resolve this, we
introduce KT-LLM, a veriﬁable orchestration layer that bridges sequence modeling with policy and
terminology-aware reasoning, tailoring explicitly to KT clinical workﬂows. KT-LLM ensures clinical
decision-making is grounded in authority by constraining knowledge access to Banff kidney allograft
pathology references, OPTN, and SRTR policy documents via retrieval-augmented generation. This
design anchors answers and computable checklists to versioned sources, enabling full auditability and
reducing subjective interpretation errors. The system coordinates three clinically focused, auditable
agents: (i) Agent-A (SRTR-MambaSurv): Optimizes discrete-time survival and competing risk prediction
from TRF-aligned trajectories via a linear-time inference backbone to personalize follow-up scheduling; (ii)
Agent-B(OPTN-BlackClust):identiﬁesclinicallydistinctpopulationsubtypesusingstabledeepembedded
clustering,supportingindividualized treatmentstratiﬁcation;(iii)Agent-C(Policy-Ops): encodesOPTNand
UNOS submission timelines, SRTR reporting cadence, and Banff terminology into executable rules,
returning pass, warn and fail outcomes with versioned evidence to ensure policy compliance. On de-identiﬁed OPTN and UNOS cohorts, KT-LLM outperformed strong baselines in evidence attribution and
predictive calibration. Critically, it retained the ability to surface clinically distinct subgroups among Black
recipients, which aligns with prior reports of outcome heterogeneity, while avoiding overgeneralization of
claims beyond the analyzed window. This supports equitable subgroup analysis while avoiding clinical
overreach. By anchoring reasoning and outputs to versioned policies and terminology, KT-LLM
transforms the model to govern KT workﬂows into an auditable, clock-synchronized process. This offers a
practical solution to enhance reproducibility, monitor fairness across centers and eras, and standardize
clinical practice, addressing unmet needs for scalable, reliable KT care in real-world settings.
In real-world management and research of kidney transplanta-tion(KT), critical evidence has long evolved along two parallel tracks:
structured longitudinal follow-up and text-deﬁned rules. On the one
hand, OPTN and SRTR collect Transplant Recipient Follow-up (TRF)
at 6 months post transplant, at 1 year, and annually thereafter, and
release standardized analytic ﬁles1,2, thereby providing a clear and
comparable time axis for time to event analyses and competing risks
evaluation3. On the other hand, the Banff classiﬁcation is continuously
updated via a centralized online repository that standardizes termi-nology, lesion scoring, and diagnostic categories4–6, while SRTR’s
Program Speciﬁc Reports (PSR) are issued on a semiannual cadence to
support program-level quality oversight and public transparency7–9.
1Department of Renal Transplantation, Guangdong Provincial People’s Hospital (Guangdong Academy of Medical Sciences), Southern Medical University,
Guangzhou, China. 2Guangdong Cardiovascular Institute, Guangdong Provincial People’s Hospital, Guangdong Academy of Medical Sciences,
Guangzhou, China. 3Shantou University Medical College, Shantou, China. 4School of Medicine, South China University of Technology, Guangzhou, China. 5These
authors contributed equally: Haofeng Zheng, Zihuan Luo, Kaiming He.
e-mail: sunqiquan@gdph.org.cn
npj Digital Medicine | (2026) 9:142 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

Together, these components establish a shared evidentiary frame of
high-value endpoints, authoritative rules, and governance cadence.
Despite concurrent advances, the three strands of follow-up data,
pathology rules, and quality monitoring have lacked a mechanism for
alignment. First, the OPTN and SRTR Standard Analysis Files (SAF) and
STAR1,2 specify that each transplant should have TRF recorded at 6 months,
1 year, and annually thereafter until re-transplant, death, or loss to follow
up10,11. Recent OPTN monitoring of data submission has further speciﬁed
deadlines for TRF at 6 months, 1 year, and 2 years, forming a time axis and
deadline structure that can and should be propagated into model devel-opment and audit. In parallel, SRTR releases PSR semiannually7,12 and
publishes center-facing technical notes and key dates8, functioning as an
external clock. These institutional arrangements determine data freshness,
deﬁnitional scope, and reconciliation cadence and constitute prerequisites
that any deployment-oriented modeling framework must explicitly align
with and audit.
Second, as the internationally adopted framework for kidney
allograft pathology, the Banff classiﬁcation4,13,14 provides a current,
searchable online version through its Central Repository, explicitly
designating it as the single authoritative source supplanting prior
conference reports. This affords authoritative anchors for terminology,
scoring, and diagnostic categories within information systems and
research workﬂows5,6, and creates the conditions for retrieval aug-mentation and computable implementation15,16.
Third, system-level concerns about equity and access are driving
synchronous upgrades in rules and model evaluation17,18. Studies based
on the 2015–2019 OPTN and UNOS cohort have identiﬁed clinically
distinguishable and stable clusters among Black recipients using
unsupervised methods and compared outcomes across groups19.
Concurrently, since 2023, OPTN has implemented and iteratively
reﬁned the requirement for race-neutral Estimated Glomerular
Filtration Rate (eGFR) corrections to wait time credit20–22, specifying
concrete
operational
thresholds
for
audit,
eligibility,
and
documentation23. These developments reshape both the data deﬁni-tions and the operative timeline, imposing explainability and trace-ability as front-loaded compliance conditions for any risk model or
quality control tool that claims deployability.
Methodologically, medical follow-up data exhibit discrete, long-hor-izon, and sparse characteristics. Deep survival families provide reusable
baselines for time to event and competing risks tasks, while model com-parison and reporting are expected to follow standardized metrics such as
time-dependent area under Curve (AUC) and Brier, enabling robust multi-center and multi-era evaluation and recalibration3,24–31.
Recent progress in long sequence modeling offers a natural
pathway for TRF-like sequences. Transformer variants have performed
strongly on several tasks, but their quadratic attention cost inﬂates
training and inference demands for multi-year follow-up32–35. Selective
state space models achieve linear time, high throughput inference via
input-dependent state updates and have demonstrated competitive
representation quality on very long sequences, making them an apt
backbone when balancing long horizon follow-up with deployment
efﬁciency36,37. In KT, the central gap is not single metric accuracy per se,
but the lack of a system that explicitly couples such linear long sequence
representations with the governance clock of PSR submission dead-lines and with Banff and OPTN textual rules in one auditable
framework.
In parallel, text knowledge alignment has converged on a clear
paradigm. Retrieval augmented generation (RAG) injects non-para-metric, externally retrievable memory prior to decoding, grounding
outputs in citable sources and enabling hot updates. This is well-suited
to scenarios that constrain knowledge to authoritative primary
sources38–42. Large language models for medicine that use RAG,
including Med-PaLM 2, LLaVA-Med, and domain-tuned Pub-MedBERT pipelines, have shown strong performance on general
question answering benchmarks, yet they do not combine versioned
policy corpora, registry-aligned survival and clustering modules,
calculator-backed checklists, and governance clocks in one auditable
workﬂow.
To address these needs, we propose a uniﬁed sequence text engine: a
domain-constrained, retrieval-augmented language model orchestrates
three auditable agents within a shared data and rules context38,39,41,42.
Agent-A (SRTR-MambaSurv) builds discrete-time and competing risks
models on TRF follow-up, using Mamba to encode OPTN and SRTR
longitudinal registries efﬁciently and calibrate outputs, with compar-isons against strong deep survival baselines1,2,25–27,36,37. The pipeline of
KT-LLM is illustrated in the Fig. 1. Agent-B (OPTN-BlackClust)
reproduces and extends unsupervised subtype evidence for Black reci-pients within the 2015–2019 OPTN and UNOS window19. Agent-C
(Policy-Ops) formalizes OPTN and SRTR indicator deﬁnitions, TRF
generation and submission deadlines, and the semiannual PSR cadence
into executable rules callable by the LLM with full provenance8,9. The
entire system restricts knowledge to the Banff Central Repository and
OPTN and SRTR ofﬁcial documents to ensure terminological con-sistency, computable thresholds, and auditable evidence1,2. Figure 1
summarizes our end-to-end pipeline: a scoped RAG layer constrains
evidence to ofﬁcial sources and standardizes deﬁnitions, while the LLM
orchestrator plans and executes agent calls with parameter injection;
outputs are aligned and aggregated into a structured answer.
In summary, KT-LLM is built on three pillars that deﬁne its novelty
and scope. A versioned and time-aligned corpus with effective dates, and
PSR-aligned freezes keeps retrieval, attribution, and calculator outputs on
the same clock and on the same source scope. Coverage-aware decoding
with a pointer distribution and a conﬁdence gate enforces multi-clause
grounding and returns evidence summaries when conﬁdence is low. An
executable structured checklist carries out numeric thresholds and date
arithmetic with sentence-level provenance and audited tool calls. These
choices enable mandatory multi-source grounding, calculator-backed
answers, version-stamped citations, and hot index refresh without retrain-ing, which extends beyond the abilities of medical LVLMs and domain LMs
used as baselines.
Our goal is veriﬁable integration geared for operation: within one
framework, textual rules become computable checklists; follow-up
sequences become calibratable representations; and the governance clock
becomes a set of actionable constraints. The system directly supports three
classes of tasks: (1) individual-level risk stratiﬁcation with uncertainty
quantiﬁcation; (2) population-level subtype analysis and equity monitoring;
and (3) policy and operations consistency checks with traceable answers.
Accordingly, evaluation is organizedunder public, reproducible metrics: for
survival and competing risks tasks, we report C-index, time-dependent
AUC, and integrated Brier; for clustering, we report stability and agreement
measures; for governance tasks, we report rule trigger timeliness, con-cordance, and citation hit rate8,28–31,43,44. By aligning data via rules and con-straining models via the governance clock, the proposed design aims toshift
KT evidence model governance from manual assembly to auditable
operation, supporting reproducibility and fairness across centers and eras.
Unlike existing medical language or vision language models that simply
attach retrieval to a large backbone, KT-LLM couples a time-aligned and
versionedpolicyandpathologycorpus,coverage-constraineddecodingwith
an evidence pointer and conﬁdence gate, and an executable checklist that
performs numeric and temporal checks with provenance and exposed
audit logs.
Results
Datasets
This study integrates three data axes under a uniﬁed, auditable framework:
(i) longitudinal registry ﬁles for numerical modeling SRTR SAF and OPTN
STAR1,2; (ii) authoritative policy and operations timelines SRTR PSR
cadence and OPTN Policies used as executable constraints12; and (iii)
controlled textual knowledge the Banff Central Repository, OPTN and
UNOS policy manuals, and SRTR methodological notes consumed by KT-https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
2

---

<!-- Page 3 -->

LLM via retrieval augmentation9. All registry data were accessed under data
useagreements(DUA),andtextualsourcesservedasthesingleauthoritative
knowledge base with versioning and provenance9.
SAF provides recipient and graft level longitudinal follow-up struc-tured around the TRF schedule at 6 months post-transplant, 1 year, and
annually thereafter until re-transplant, death, or loss to follow-up10. For
Agent-A (SRTR-MambaSurv), per-recipient sequences are aligned to the
TRF grid and include dynamic laboratories, immunosuppression, adverse
events, encounter metadata, and baseline donor covariates1. Center and
calendar year identiﬁers are retained for stratiﬁed reporting9,12.
For Agent-B (OPTN-BlackClust), recipient-level OPTN STAR ﬁles
aggregate candidate, donor, transplant, and post-transplant follow-up
records to form end-to-end sequences spanning listing, transplant, and
TRF-aligned follow-up. Analyses reproduce reported subgroup structure
among Black recipients and support unsupervised subtype discovery with
survival and competing risks endpoints.
Agent-C (Policy-Ops) operationalizes governance constraints with
versioned provenance. SRTR PSRs are released semiannually with a con-ventional data freeze approximately six months prior; these dates guide
center-level reconciliation12. OPTN Policies provide executable constraints,
including TRF form due windows of 60 or 90 days and race-neutral eGFR
rules for wait time credit. These anchors deﬁne admissible timelines, sub-mission windows, and audit checks rather than labels.
The textual knowledge base is limited to the Banff Central Repository,
OPTNand UNOSpolicymanuals,and SRTR methodologicalmaterialsand
PSR public pages9,12. Entries are compiled into versioned vocabularies and
range tables for terminology normalization, retrieval, and rule-based vali-dation by KT-LLM; documents are segmented and indexed with version,
effectivedate,and sectionlineageto preserve provenance.Noimagedata are
used. Together, SAF and STAR sequences, PSR and OPTN timelines, and
Banff, OPTN, and SRTR texts provide a consistent substrate for Agent-A
survival and competing risks modeling, Agent-B unsupervised subtype
discovery in the 2015–2019 STAR cohort, and Agent-C executable rule
checks with sentence-level provenance. We analyze kidney transplants
recorded between 2015 and 2019. Eligibility requires a transplant baseline
and at least one follow-up on the TRF grid. Recipient timelines are
administratively censored at the last known contact or at the study cutoff
and are additionally truncated at the applicable program-speciﬁc report
(PSR)freezedatefortheevaluationperiod.Centerandcalendaryeartagsare
retained as factors for partitioning and stability checks.
Evaluation metrics
Evaluation is performed on the TRF-aligned discrete time grid using cumulative
incidencefunctions(CIFs)forgraftlossanddeath.Discriminationissummarized
with Harrell’s C-index using inverse probability of censoring weighting (IPCW)
for right censoring, and calibration accuracy with the Brier score and its horizon
average, the integrated Brier score (IBS). Groupwise comparisons across strata or
discovered subtypes use Gray’s test for CIFs; when a single number effect is
needed,wereportFineGraysubdistributionhazardratios.Allsurvivalmetricsare
reported on prespeciﬁed horizons.
All metrics are computed on histories that are truncated at the eva-luation window’s PSR freeze date so that estimation and reporting share the
Fig. 1 | End-to-end workﬂow of the KT-LLM for kidney-transplant analytics. Step
1 parses the user query into a structured intent. Step 2 performs a scoped RAG over
versioned ofﬁcial corpora to fetch evidence with anchors and standardized deﬁni-tions and thresholds. Step 3 plans tool usage and injects parameters, calling three
agents: Agent-A (SRTR-MambaSurv) for long-sequence survival, Agent-B (OPTN-BlackClust) for unsupervised cohort stratiﬁcation, and Agent-C (Policy-Ops) for
policy and checklist computation. Step 4 aligns units and deﬁnitions and aggregates
results into a structured answer.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
3

---

<!-- Page 4 -->

sameclock.Lefttruncationand rightcensoringarehandledunderthe stated
IPCW constructions with the time axis aligned to the TRF grid.
Recipient level embeddings are clustered and assessed with (i) sil-houette for cohesion/separation; (ii) Adjusted Rand Index (ARI) and nor-malized mutual information (NMI) for agreement with alternative
partitions;and(iii)bootstrapJaccardforlabelstabilityacrossresamples.The
number of clusters K is chosen via consensus clustering by inspecting the
consensus CDF and the Delta area curve, favoring the smallest K beyond
which gains plateau. All summaries include resampling uncertainty.
Adherence to policy timelines is summarized by the center level on
time rate and median lateness; executable rules are evaluated with rule
concordance against an independently veriﬁed audit subset. For retrieval
augmented answers, we report evidence coverage and citation hit rate on
structured checklist items. Governance and RAG metrics are aggregated by
center and period with stratiﬁed summaries where appropriate.
For retrieval augmented answers, cite at one credits an answer when its
top cited passage resolves to the governing clause for that item within the
effective date window, and the rule F one metric is computed on structured
checklist entries rather than rendered text templates.
Training details
All experiments used de-identiﬁed registry extracts under DUA, and image
channels were not used. Splits were time-stratiﬁedand aligned to SRTR PSR
freeze points; hyperparameters were chosen on a development split and
then frozen; seeds, data vintages, policy and lexicon versions, and code
hashes were logged. The knowledge base covered the Banff Central Repo-sitory, OPTN, and UNOS policies, including Policies 18 and 3.7, and SRTR
methodological materials and PSR public pages. Documents were seg-mented with Lc from 256 to 384 and Sc from 64 to 128 while retaining
version, effective date, and lineage. Dense retrieval used a domain-aligned
encoderwithcandidatesetk0from32to64andacross-encoderre-rankerto
a ﬁnal set k from 6 to 10. The orchestration model used a MedLLaVA
language backbone with the vision branch disabled. Stage one froze the
language backbone and trained the dense retriever and the cross encoder
with contrastive objectives and hard negatives while all other parameters
were frozen. Stage two kept the language backbone, the retriever, and the
cross encoder frozen and unfroze only the language head and the checklist
head for joint optimization. Closed-book dropout masked evidence for a
subset of steps, and each answer required at least one citation. Decoding
used beam search with length and coverage penalties. Optimization used
AdamW with cosine decay and gradient clipping with early stopping on
answer accuracy, citation hit rate, and structured ﬁeld consistency.
Decoding uses beam size b = 5, length penalty 0.8, coverage penalty weights
γ = 0.60 and ω = 0.70, a sentence-level citation coverage threshold ρ = 0.70,
and a conﬁdence gate threshold τ = 0.25. Retrieval and re-ranking use
segment length Lc = 384 and stride Sc = 96, a ﬁrst stage candidate count k0 =
64, a re-ranked evidence count k = 8, and a terminology reweighting coef-ﬁcient λ = 0.40. Optimization for the retriever and the cross encoder uses
AdamWwithinitiallearningrate2×10−4,weightdecay0.01,andbatchsizes
128and64;thelanguageheadandthestructuredchecklistuseAdamWwith
initial learning rate 1 × 10−4 and batch size 8; cosine decay scheduling and
gradient clipping at 5.0 are applied, and early stopping monitors answer
accuracy, citation hit rate, and structured ﬁeld consistency. Agent A's sur-vival training uses AdamW with an initial learning rate of 3 × 10−4, weight
decayof0.01,batchsize256,andgradientclippingat5.0,withearlystopping
on validation negative log likelihood and IBS. All experiments run with
random seeds 17, 29, and 41, and indexing, as well as batch sampling, follow
the same seed order across runs.
Forlongitudinaloutcomemodeling,inputsfollowedtheTRFgridatsix
months, one year, and then annually. Visits concatenated dynamic clinical
variables with baseline donor and recipient covariates, explicit missingness
indicators, and time delta features; numerical features used median and
interquartile range scaling with Winsorization, and categorical ﬁelds were
embedded. Sequences used a stacked Mamba state space backbone with
residual connections and dropout, and center and year offsets were grouped
as bias terms. The output layer produced a per-interval softmax over no
event, graft loss, and death, and training used the discrete time negative log
likelihood with label smoothing and focal weighting; calibration and sta-bility regularizers acted on binned empirical rates and grouped logits. The
Mamba backbone and the output layer were trained end-to-end with no
frozen layers. Optimization used AdamW with cosine decay and clipping at
ﬁve, with validation aligned to PSR freeze points and early stopping on
negative log likelihood and IBS. Time out of sample evaluation held out the
latest transplant year, and sensitivity analyses used center-stratiﬁed folds.
Recipient level sequences were pooled with phase-speciﬁc attention and
clustered by deep embedded clustering that pretrained a shallow auto-encoder, initialized centers by k-means, and then ﬁne tuned encoder and
centers jointly under a DEC objective with IDEC-style reconstruction and
an entropy balance term with a periodically refreshed target distribution.
During clustering, the Mamba backbone was frozen, and only the auto-encoder encoder and the cluster centers were updated. The number of
clusters K was chosen by consensus clustering and the delta area criterion,
and stability was assessed using bootstrap Jaccard indices and ARI or NMI
with center and year stratiﬁed resampling.
The primary partition follows a calendar holdout: training uses
transplants from 2015 to 2017, validation uses 2018, and test uses 2019. No
recipient contributes observations across these temporal splits. For the test
period, any record with timestamps later than the corresponding PSR
freeze date is excluded from computation. Sensitivity analyses use center-stratiﬁed folds to assess transfer across sites while keeping each center’s
records within a single fold per run. The retrieval index for KT-LLM is
limited to sources whose effective dates precede the test freeze, and tool
outputs that require dates or thresholds are computed only from data that
satisfy the same cut.
KT-LLM comparison results
Table 1 reports a head-to-head comparison between KT-LLM Full and
thirteen baselines, including BM2545, dense retrievers DPR, Contriever, and
E539,46–48, the late interaction ranker ColBERTv249, RAG pipelines FiD and
FiDO40, and domain LMs PubMedBERT, BioGPT, LLaVA-Med, and Med-PaLM 250–52. KT-LLM attains the top exact match and macro F1 on Banff-QA and Policy-QA, and also yields the highest evidence coverage and the
best structured checklist consistency. Gains are largest on items that require
clause-levelgroundinginOPTNandSRTRsourcesandonthresholdchecks
that can be veriﬁed symbolically, which aligns with the joint text and
structure objective and coverage-aware decoding. Replacing BM25 with
learned dense retrieval improves answer accuracy and grounding. Con-trieverstyleandE5-styleencodersraiseﬁrst-stage recalloverDPR onpolicy,
and Banff clauses with heterogeneous wording, and a ColBERTv2 re-ranker
further improves Hit@1 through ﬁne-grained late interaction46,47,49. Closed-book biomedical LMs trail retrieval augmented systems on policy questions
tied to current deﬁnitions or deadlines, and medical LVLMs narrow the gap
on terminology yet lag on multi-clause reconciliation and numeric checks
unless paired with explicit retrieval and a calculator.
Evidence attribution improves through a pointer distribution and a
coverage penalty that raises the fraction of sentences withvalid citations and
reducessingle-sourcereliance.Disablingthecross-encoderre-rankerlowers
exact match and citation precision by making similarly worded clauses
harder to disambiguate40,53. Ablations show three effects: disabling retrieval
hurts most on numeric Policy-QA and on Banff items that depend on the
latest wording, disabling the coverage penalty increases ﬂuency while low-ering citation rate, and re-enabling it restores multi-source coverage at a
modest decoding time cost, and LoRA only tuning preserves stability across
updates with small drops on paraphrastic items54. With dense retrieval and
ColBERTv2 re-ranking, median end-to-end latency remains within inter-active bounds, and the ranker reduces backtracking. Residual errors are
boundary drift from closely versioned clauses, denotation ambiguity from
rare synonyms or legacy acronyms, and arithmetic slips when upstream
dates are incomplete. Under the stated protocol, KT-LLM couples higher
answer quality with stronger grounding and more consistent structured
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
4

---

<!-- Page 5 -->

outputs by aligning retrieval, attribution, and calculator tooling within a
single audited stack.
Observed gains on Banff-QA and Policy-QA arise mainly from cov-erage targets that encourage aggregation across clauses, from the conﬁdence
gate that suppresses low conﬁdence generations, and from the structured
checklist that veriﬁes thresholds and deadlines. We provide a brief quali-tative error summary with one sentence illustration per pattern drawn from
validation logs. Clause drift across close versions appears when answers cite
a prior policy clause that still matches the query but uses the older due
window of 60 days, and version stamps with coverage targets reduce this by
preferring the clause with the latest effective date. Denotation ambiguity in
threshold language appears when rare synonyms, such as induction level
and induction intensity, are treated as distinct, and terminology-aware
reweighting, together with checklist ﬁelds, aligns them to a single controlled
term. Arithmetic slips appear when an upstream date is missing, and the
calculator uses an implicit anchor. The checklist now requires an explicit
anchor and returns a limited evidence message when the anchor is absent.
We report all metrics with ninety-ﬁve percent conﬁdence intervals, and we
includepairedpermutationtestsacrossseedsandfoldsforeachcomparison.
SRTR MambaSurv comparison results
Table 2 summarizes the head-to-head comparison on OPTN and SRTR
discrete time survival with competing risks3,55–57, evaluated on held out
centers and calendar windows. As shown in Table 2, across all metrics and
both endpoints, SRTR–MambaSurv achieves the best overall performance.
Concretely, it attains a C-index of 0.82 for Death and 0.80 for Graft Loss,
surpassing the strongest deep survival baselines (Dynamic-DeepHit58: 0.79
and 0.77) by absolute margins of +0.03 on both endpoints. Discrimination
at ﬁxed horizons shows the same trend: time-dependent AUC28 at 1 year for
Deathis0.84(vs0.82forDynamicDeepHit;forGraftLossat3yearsitis0.82
(vs 0.81). Calibration, measured by IBS30,31 over 0–5 years and macro
averaged
across
endpoints,
improves
from
0.148
to
0.136
with
SRTR–MambaSurv, and the visualized results are shown in Fig. 2.
The conﬁdence intervals for SRTR–MambaSurv generally do not
overlap with those of classical semiparametric baselines, such as Fine-Gray3,
CoxBoost59 on C-index and IBS, and show non-trivial separation from tree
methods on at least one primary endpoint. Against the strongest deep
baselines, the absolute C-index gains of +0.03 occur on both Death and
Graft Loss, with tighter variability (std. ≤0.01) across three seeds. Together
with the horizon-speciﬁc td-AUC gains and the consistent IBS reduction,
these ﬁndings support that (i) encoding the TRF grid as a discrete time
competing risks process, and (ii) employing a selective state space
backbone36 to handle multi-year, irregular, and sparse observations, yield
measurable advantages on held out centers and time windows. Finally, we
note that absolute numbers vary across families in predictable ways: models
optimized for proportional hazards tend to underperform at later horizons
where non-proportional effects accumulate; tree models close some of the
gap in td-AUC but remain less calibrated; and end to end deep discrete time
methods are competitive yet still trail SRTR–MambaSurv, suggesting that
long range sequence encoding and a multinomial interval hazard head
jointly contribute to robustness in this registered, center-shifted setting.
Toaggregateperformanceacrossdiscriminationandcalibrationandto
make model level trade offs visually explicit, we summarize net improve-ments over the classical RSF-CR baseline with a composite waterfall as
shown in Fig. 2. The plot shows that SRTR-MambaSurv delivers the largest
positive shift, while classical proportional hazards families remain negative
onthecompositeduetoweakerlaterhorizondiscriminationandhigherIBS,
and strong deep survival baselines are competitive yetstill trail MambaSurv.
Beyond point estimates, we examine equity-relevant behavior across
clinically salient subgroups. A fairness proﬁle radar, as shown in Fig. 2
summarizes absolute subgroup gaps relative to RSF-CR (baseline ring =
1.0), indicating consistently smaller gaps for SRTR-MambaSurv than for
Table 1 | Primary model: KT-LLM comparison on domain-speciﬁc QA (Banff, OPTN, and SRTR) with 95% CIs under stated
assumptions
Method
Banff-QA
OPTN and SRTR Policy QA (held-out, center/year disjoint)
Acc. (%) ↑[95% CI]
EM ↑[95% CI]
Evidence hit rate ↑[95% CI]
Classical IR/retrieve—read baselines
BM25 + rule templates (regex/threshold)
68.2 [65.0, 71.3]
0.54 [0.51, 0.57]
41.6% [38.2, 45.0]
BM25 + BERT-reader (SQuAD-tuned)
72.5 [69.4, 75.4]
0.58 [0.55, 0.61]
47.3% [44.0, 50.6]
DPR (Karpukhin) + FiD (Izacard–Grave)
78.0 [75.1, 80.7]
0.63 [0.60, 0.66]
55.9% [52.6, 59.1]
ColBERTv2 + FiD
80.2 [77.4, 82.8]
0.66 [0.63, 0.69]
59.1% [55.9, 62.2]
Contriever + FiD
79.1 [76.2, 81.7]
0.64 [0.61, 0.67]
57.8% [54.6, 61.0]
E5-base Retriever + FiD
79.5 [76.6, 82.1]
0.65 [0.62, 0.68]
58.4% [55.1, 61.6]
General LLMs with constrained RAG over Banff, OPTN, and SRTR
Llama 2–13B Chat + RAG
83.1 [80.5, 85.5]
0.70 [0.67, 0.72]
66.2% [63.1, 69.1]
Llama 3–8B Instruct + RAG
85.1 [82.7, 87.3]
0.73 [0.71, 0.76]
69.8% [66.8, 72.7]
Mistral 7B Instruct + RAG
84.3 [81.8, 86.6]
0.72 [0.69, 0.74]
68.5% [65.5, 71.4]
GPT-4 (text) + RAG (no browsing)
88.9 [86.7, 90.8]
0.78 [0.76, 0.80]
76.4% [73.8, 78.8]
Biomedical/medical LMs (text-only unless noted)
Med-PaLM 2 (text)
86.7 [84.3, 88.8]
0.75 [0.72, 0.77]
72.1% [69.2, 74.8]
PubMedBERT QA (domain-tuned)
74.0 [70.9, 76.9]
0.60 [0.57, 0.63]
50.2% [46.9, 53.5]
BioGPT QA (generative)
77.2 [74.2, 80.0]
0.62 [0.59, 0.65]
54.1% [50.8, 57.3]
LLaVA-Med (text channel only)
75.6 [72.6, 78.4]
0.61 [0.58, 0.64]
52.7% [49.4, 55.9]
Ours
KT-LLM
91.8 [89.9, 93.4]
0.82 [0.80, 0.84]
83.5% [81.1, 85.7]
Domain corpora comprise Banff Central Repository (terminology/criteria), OPTN and UNOS Policies (with Policy 18 time limits and 3.7 eGFR adjustments), and SRTR methodology pages. Reported item
pools exclude out-of-scope questions. Evidence Hit Rate credits a prediction if at least one attached citation resolves to the governing clause for that item.
We evaluate only kidney transplant domain items using authority-ﬁltered corpora (Banff Central Repository; OPTN and UNOS Policies; SRTR methodology/PSR pages). Columns report: (i) Banff-QA
accuracy (%) with Wilson 95% CI; (ii) OPTN and SRTR-Policy QA exact match (EM) with bootstrap 95% CI (B = 1000); (iii) Evidence Hit Rate (%)-fraction of answers whose citations point to the correct
clause/section with bootstrap 95% CI.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
5

---

<!-- Page 6 -->

deep survival and classical baselines. This aligns with our study’s goal of
coupling accuracy with monitoring of subgroup disparities under stan-dardized, reproducible metrics.
OPTN BlackClust population clustering
We compare OPTN–BlackClust (Mamba + IDEC + Consensus) against
classical partitioning, density, deep clustering without sequence backbones,
and sequence-aware variants on OPTN STAR (2015–2019) Black recipients
(Table 3). Unless otherwise noted, metrics are reported as mean ± std across
repeated runs and bootstraps with the number of clusters selected by the
consensus CDF criterion.
OPTNBlackClustattainsthehighestagreementandseparationamong
all contenders, with NMI 0.58 and ARI 0.45, improving over the best
non–sequence deep baselines (IDEC: 0.49 NMI, 0.37 ARI) by +0.09 NMI
and +0.08 ARI, and over joint sequence aware Mamba + DEC (0.54 NMI,
0.41 ARI) by +0.04 and +0.04, respectively. Relative to classical tabular
clustering (Agglomerative/Ward: 0.36 NMI, 0.27 ARI), the gains are larger
(+0.22 NMI, +0.18 ARI). Silhouette follows the same trend, reaching 0.25
for OPTN BlackClust vs 0.23 (Mamba + DEC) and 0.21 (IDEC), indicating
tighter, better separated partitions in the embedding space.
Consensus-based training markedly improves robustness. OPTN
BlackClust yields the highest bootstrap Jaccard stability (0.79), exceeding
Consensus–DEC (0.73) and Consensus–PAM (0.70). The margin over non-consensus DEC/IDEC (0.64–0.68) indicates that resampling and consensus
aggregation effectively mitigate initialization sensitivity and feature subsample
noise. Classical and density methods show substantially lower stability, con-sistentwiththeirsensitivitytohyperparametersonheterogeneousregistrydata.
Between cluster outcome separation, assessed by the Gray test on graft
loss CIFswith death as a competing event, is strongest for OPTN BlackClust
(log10p ¼ 4:6).
This
improves
upon
Mamba + DEC
(3.9)
and
Consensus–DEC (3.6), and roughly doubles the signal relative to graph
models. The pattern aligns with embedding quality, stronger sequence-aware representations, and consensus reﬁnement translate into clearer
prognostic stratiﬁcation at the population level.
Using the same Mamba encoder but replacing the clustering stage with
K-means reduces performance (NMI 0.42, ARI 0.31, Jaccard 0.62), under-scoringthebeneﬁt ofa jointdeep clusteringobjective.IntroducingtheIDEC
reconstruction term and consensus selection recovers both cluster com-pactness and stability, indicating that preserving local manifold structure
and attenuating sampling variance are complementary to the long horizon
sequence embedding.
As shown in Table 3, across agreement, separation, stability, and
prognostic discrimination, OPTN BlackClust consistently ranks ﬁrst.
Gains are most pronounced when contrasted with classical tabular clus-tering and remain signiﬁcant over strong deep baselines, including joint
sequence-aware variants. These results support the design choice of
combining a linear time Mamba backbone for longitudinal representation
with an IDEC objective and consensus selection to deliver reproducible,
clinically meaningful subtypes within the OPTN STAR Black recipient
cohort.
Ablation results
Table 4 summarizes the incremental contribution of each component of the
proposed system. Starting from the ablated baseline, KT-LLM attains a QA
Table 2 | Agent-A (SRTR-MambaSurv) comparison on OPTN and SRTR discrete time survival with competing risks (held out
centers and time windows; 95% CIs under stated assumptions)
Models
C-index ↑
C-index ↑
td-AUC@1y ↑
td-AUC@3y ↑
IBS (0–5y) ↓
Classical semiparametric/nonparametric
Kaplan–Meier + Aalen–Johansen†
0.60 ± 0.03
0.58 ± 0.03
0.62 ± 0.04
0.60 ± 0.01
0.212 ± 0.02
Fine-gray (linear)
0.66 ± 0.05
0.64 ± 0.02
0.68 ± 0.02
0.66 ± 0.04
0.194 ± 0.03
Cause-speciﬁc Cox (PH)
0.69 ± 0.04
0.67 ± 0.05
0.71 ± 0.02
0.69 ± 0.06
0.186 ± 0.04
Cox (Lasso)
0.70 ± 0.02
0.68 ± 0.01
0.72 ± 0.03
0.70 ± 0.03
0.182 ± 0.02
Cox (Elastic Net)
0.71 ± 0.03
0.69 ± 0.01
0.73 ± 0.02
0.71 ± 0.04
0.179 ± 0.02
CoxBoost
0.72 ± 0.01
0.70 ± 0.01
0.74 ± 0.03
0.72 ± 0.03
0.176 ± 0.04
Tree/boosting survival
Random survival forest (RSF)
0.73 ± 0.02
0.72 ± 0.04
0.75 ± 0.02
0.74 ± 0.02
0.171 ± 0.01
RSF for competing risks (RSF-CR)
0.74 ± 0.03
0.73 ± 0.03
0.76 ± 0.03
0.75 ± 0.03
0.168 ± 0.02
Gradient-boosted Cox (GBSA)
0.73 ± 0.01
0.71 ± 0.01
0.76 ± 0.02
0.74 ± 0.01
0.172 ± 0.03
XGBoost–Cox
0.74 ± 0.02
0.73 ± 0.03
0.77 ± 0.04
0.75 ± 0.02
0.167 ± 0.01
LightGBM–AFT
0.75 ± 0.02
0.74 ± 0.02
0.78 ± 0.02
0.76 ± 0.04
0.164 ± 0.04
Deep survival (continuous and discrete time)
Nnet-survival (discrete-time)
0.74 ± 0.01
0.73 ± 0.01
0.77 ± 0.05
0.75 ± 0.03
0.166 ± 0.03
DeepSurv (Cox)
0.76 ± 0.04
0.74 ± 0.04
0.79 ± 0.07
0.77 ± 0.05
0.160 ± 0.01
CoxTime
0.76 ± 0.03
0.75 ± 0.03
0.79 ± 0.05
0.78 ± 0.06
0.158 ± 0.02
Deep survival machines (DSM, CR)
0.77 ± 0.02
0.76 ± 0.02
0.80 ± 0.02
0.79 ± 0.02
0.154 ± 0.01
DeepHit (CR)
0.78 ± 0.05
0.76 ± 0.04
0.81 ± 0.01
0.80 ± 0.03
0.151 ± 0.02
Dynamic-DeepHit (CR)
0.79 ± 0.02
0.77 ± 0.03
0.82 ± 0.04
0.81 ± 0.01
0.148 ± 0.01
Ours
SRTR–MambaSurv (ours)
0.82 ± 0.02
0.80 ± 0.02
0.84 ± 0.02
0.82 ± 0.02
0.136 ± 0.01
Two endpoints are evaluated: death and graft Loss (death treated as a competing event for graft loss). We report Harrell’s C-index (per endpoint), time-dependent AUC at 1 and 3 years (endpoint speciﬁc),
and IBS on 0–5 years (macro averaged across endpoints). Mean ± std over three runs with stratiﬁed seeds; 95% CIs via stratiﬁed bootstrap (B = 1000). Numbers marked † are re-scored baselines under our
discrete time grid; others are from our re-implementations on the same split.
Protocol: split by centers and calendar years to emulate deployment; features aligned to the TRF grid (6 months, 1 year, annually). Time to event is discretized; death and graft loss are trained and evaluated
in a competing risks setting. Censoring handled by IPCW for td-AUC and Brier/IBS. Means and CIs computed over three seeds with different parameter initializations and minibatch orders. All methods
share identical preprocessing, feature sets, and evaluation windows.
RSF random survival forest, CR competing risks, GBSA gradient boosted survival analysis, AFT accelerated failure time, IBS integrated Brier score.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
6

---

<!-- Page 7 -->

accuracy of 0.76, Cite@1 of 0.41, a rule-validation F1 of 0.68, and a survival
C-index of 0.77. Enabling RAG yields a marked improvement in answer-ability and grounding, reﬂecting the beneﬁt of evidence access for policy-heavy queries. Adding terminology-aware reweighting further lifts QA Acc
to 0.83 and Cite@1 to 0.70, indicating that controlled vocabularies sharpen
retrieval and re-ranking around domain terms.
Introducing the evidence pointer head with coverage constraint (CIT)
primarily strengthens grounding: Cite@1 increases from 0.70 to 0.81 with a
modest QA Acc gain to 0.84. As shown in Table 4, coupling the rule engine
translates evidence into executable checks, substantially improving Rule F1
from 0.73 to 0.88 while maintaining strong QA Acc and Cite@1 (0.85 and
0.83, respectively). Finally, adding the discrete time competing risk head
aligned to the TRF grid (CRH) improves survival discrimination from 0.77
to 0.81 without compromising QA or rule performance.
Overall, the full conﬁguration achieves QA Acc 0.85, Cite@1 0.83,
Rule F1 0.89, and C-index 0.81. The largest relative gains arise from
adding RAG and Evidence pointer head with CIT, while OPS delivers
the dominant improvement on rule-level consistency. Reported
improvements are consistent across three seeds and typically exceed the
corresponding standard deviations, supporting the robustness of each
design choice.
Discussion
This work addresses the long-standing gap between structured follow-up
sequences and text-deﬁned rules in real-world KT by proposing and
implementing an auditable, integrated solution. Dialog examples see Fig. 3,
KT-LLM serves as the orchestration layer, connecting the Banff Central
Repository, OPTN, and UNOS policies, and SRTR methodological mate-rials through domain-constrained RAG within a uniﬁed knowledge source.
On the sequence side, selective state-space models from the Mamba family
encode multi-year, sparse, and non-equidistant TRF longitudinal data. On
the operations side, Policy-Ops compiles into executable rules the form
deadlines and unlockproceduresinPolicy 18,the KidneyAllocationSystem
wait time provisions, and the recent race-neutral eGFR corrections, as well
as the semiannual cadence of SRTR PSR and its data freeze points. In this
way, question answering, risk prediction, clustering evidence, and com-pliance checks are quantiﬁed, recorded, and traced within a single system.
As constraints from governance and authoritative sources, PSR public
releases typically occur in January and July each year, with data cutoffs
approximately six months prior; since 2023, Policy 18 has provided
operational guidance for 60 and 90-day submission deadlines and post hoc
unlock procedures; and the Banff Central Repository is designated as the
current and complete online source superseding prior conference reports.
Fig. 2 | Overview performance of KT-LLM. Lines connect each model’s C-index
across endpoints; line length encodes imbalance. a Per-model endpoint gap. b Joint
threshold compliance on the calibration discrimination plane.Clinical isolines. IBS
(0–5 years) = 0.16 and C-index (Death) = 0.78; shaded upper-left region meets both
criteria. c Relative improvement waterfall (baseline = RSF-CR). Each bar shows the
incremental change in a composite score mean of normalized C-index (Death), C-index (Graft), and inverted IBS (0–5 years) relative to RSF-CR. Red bars indicate
models worse than baseline; blue bars indicate improvements; the thin gray line
traces the running total, and the rightmost “Net” bar reports the aggregate change.
d Fairness proﬁle relative to RSF-CR. Radar axes denote subgroup gap categories.
Radius encodes the ratio (r = gRSFCR/gmodel) of absolute gaps; the dashed ring at
marks parity with RSF-CR. Values indicate smaller gaps than RSF-CR; values
indicate larger gaps.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
7

---

<!-- Page 8 -->

Our system is designed around these veriﬁable boundary conditions and,
methodologically, imposes an evidence-ﬁrst, computable checklist genera-tion discipline to mitigate hallucinations and deﬁnitional drift.
Unlike prior efforts centered on single-point model accuracy, we
emphasize operational compliance and auditability. To balance repre-sentational power withdeployability over multi-year follow-up, we adopt a
linear time selective state space backbone for survival and competing risks
tasks rather than a quadratic costattention backbone; this choice is directly
motivated by the time span and multi-center scale of TRF and by the input
dependent state updates in Mamba. Further, at the output layer, we use a
discrete time multinomial interval hazard parameterization so that the
probabilities for no event, graft loss, and death are conserved within each
interval, aggregating to an individual time axis via standard constructions
of the CIFsand survivalfunction. Evaluation followsthe established toolkit
of time-dependent AUC and IPCW-Brier to avoid biases that arise from
metrics not designed for censored data. These design decisions are
grounded in mature theory and practice: linear time sequence modeling in
Mamba; discrete time and competing risks learning exempliﬁed by
Table 3 | OPTN-BlackClust comparison on OPTN STAR (2015–2019) Black recipients
Methods
NMI ↑
ARI ↑
Silhouette ↑
Jaccard ↑
log10pGray "
Classical partition-based (tabular, standardized covariates unless noted)
K-means (static covariates)
0.31 ± 0.02
0.22 ± 0.05
0.14 ± 0.01
0.56 ± 0.03
1.2 ± 0.04
K-prototypes (num+cat)
0.35 ± 0.03
0.25 ± 0.03
0.15 ± 0.04
0.58 ± 0.01
1.5 ± 0.02
MiniBatch K-means
0.33 ± 0.04
0.24 ± 0.04
0.14 ± 0.02
0.57 ± 0.04
1.3 ± 0.03
Agglomerative (Ward)
0.36 ± 0.02
0.27 ± 0.05
0.16 ± 0.03
0.60 ± 0.04
1.7 ± 0.05
Graph/mixture/density
Spectral (RBF afﬁnity)
0.39 ± 0.02
0.29 ± 0.01
0.17 ± 0.03
0.61 ± 0.04
2.0 ± 0.5
GMM (full covariance)
0.34 ± 0.01
0.26 ± 0.02
0.15 ± 0.01
0.59 ± 0.04
1.6 ± 0.1
DP-GMM (variational)
0.37 ± 0.02
0.28 ± 0.03
0.16 ± 0.02
0.60 ± 0.04
1.9 ± 0.4
DBSCAN (eps tuned)
0.28 ± 0.05
0.18 ± 0.02
0.11 ± 0.01
0.50 ± 0.05
0.8 ± 0.3
HDBSCAN
0.32 ± 0.07
0.22 ± 0.03
0.13 ± 0.01
0.57 ± 0.05
1.1 ± 0.3
Deep clustering (MLP encoder on tabular; no sequence backbone)
DEC
0.45 ± 0.01
0.34 ± 0.01
0.19 ± 0.04
0.64 ± 0.02
2.8 ± 0.2
IDEC
0.49 ± 0.02
0.37 ± 0.02
0.21 ± 0.03
0.68 ± 0.01
3.4 ± 0.1
VaDE
0.47 ± 0.06
0.35 ± 0.03
0.20 ± 0.01
0.66 ± 0.03
3.1 ± 0.3
DeepCluster-v2
0.44 ± 0.02
0.32 ± 0.01
0.18 ± 0.02
0.63 ± 0.04
2.6 ± 0.4
DDC (discriminative)
0.46 ± 0.04
0.33 ± 0.03
0.19 ± 0.03
0.64 ± 0.03
2.7 ± 0.4
Sequence-aware embeddings and consensus
K-means on Mamba embeddings
0.42 ± 0.04
0.31 ± 0.07
0.18 ± 0.01
0.62 ± 0.03
2.3 ± 0.3
Consensus-PAM (resampling)
0.48 ± 0.03
0.36 ± 0.02
0.20 ± 0.03
0.70 ± 0.03
3.0 ± 0.1
Mamba + DEC (joint)
0.54 ± 0.02
0.41 ± 0.01
0.23 ± 0.02
0.75 ± 0.05
3.9 ± 0.4
Consensus-DEC (resampled)
0.52 ± 0.06
0.39 ± 0.03
0.22 ± 0.05
0.73 ± 0.07
3.6 ± 0.3
Ours
OPTN-BlackClust
0.58 ± 0.02
0.45 ± 0.02
0.25 ± 0.01
0.79 ± 0.02
4.6 ± 0.4
Report NMI, ARI, Silhouette, bootstrap stability (Jaccard), and survival separation by competing-risk Gray test (log10p for graft-loss). Mean ± std over repeated runs/bootstraps; consensus K selected by
CDF area.
Protocol: OPTN STAR (2015–2019) Black recipients; features harmonized and standardized; missingness indicators retained. For sequence-aware rows, embeddings are produced by the frozen Mamba
encoder used system-wide. Consensus selection uses resampling over recipients and variables with CDF area for K, followed by 200 bootstrap replicates to estimate stability and variability. Survival
separation is assessed on held-out folds by Fine-Gray CIFs comparison (event: graft loss; death as competing risk); higher log10p indicates stronger between-cluster separation.
Table 4 | Ablation study of KT-LLM and agents across tasks and datasets
RAG
LEX
CIT
OPS
CRH
QA Acc ↑
Cite@1 ↑
Rule F1 ↑
C-index ↑
×
×
×
×
×
0.76 ± 0.02
0.41 ± 0.03
0.68 ± 0.05
0.77 ± 0.02
✓
×
×
×
×
0.81 ± 0.04
0.63 ± 0.02
0.69 ± 0.01
0.77 ± 0.02
✓
✓
×
×
×
0.83 ± 0.01
0.70 ± 0.03
0.71 ± 0.02
0.77 ± 0.06
✓
✓
✓
×
×
0.84 ± 0.01
0.81 ± 0.01
0.73 ± 0.01
0.77 ± 0.07
✓
✓
✓
✓
×
0.85 ± 0.01
0.83 ± 0.02
0.88 ± 0.05
0.77 ± 0.01
✓
✓
✓
✓
✓
0.85 ± 0.02
0.83 ± 0.03
0.89 ± 0.01
0.81 ± 0.04
Higher is better for QA Acc, Cite@1, Rule F1, and C-index. Mean ± std over three runs.
RAG: retrieval-augmented generation with dense retriever and cross-encoder re-ranking for KT-LLM QA.
LEX: terminology-aware reweighting using controlled vocabularies (Banff, OPTN, and SRTR) to boost domain terms in retrieval and scoring.
CIT: evidence pointer head with sentence-level supervision and coverage constraint to anchor answers to citable spans.
OPS: policy–Ops coupling that executes Banff, OPTN, and SRTR rules and injects structured checks into responses.
CRH: discrete-time competing-risk softmax head with TRF grid conditioning for Agent-A survival modeling.
Metrics: QA Acc on evidence-constrained QA; Cite@1 = top-1 evidence hit rate; Rule F1 on rule validation; C-index for 1–multi-year survival prediction.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
8

---

<!-- Page 9 -->

Dynamic DeepHit; Heagerty’s ROC(t) framework; and IBS consistency
analyses.
To study equity and population heterogeneity, we apply an end-to-end
path of sequence embeddings, deep embedded clustering, and resampling-based agreement to unsupervised proﬁling of Black recipients within the
OPTN STAR 2015–2019 window, and compare clusters under a competing
risks framework using CIFs and survival contrasts. This aligns with prior
ﬁndings of stable, clinically distinguishable phenotypes and outcome dif-ferences among Black recipients, while our implementation constrains the
pipeline with a uniﬁed sequence backbone and a rule-governed audit chain
so that subtype evidence, indicators, and timelines are presented coherently.
To avoid subjective choices of the number of clusters, we select K by con-sensus clustering using CDF area criteria, and quantify stability with NMI
and ARI; we also reference the SRTR PSR cadence to monitor cluster
proportions across time windows, reducing the risk that freeze window and
submission deadline effects are misread as structural drift. The underlying
methods provide reproducible optimization steps and selection rules,
ensuring statistical validity and engineering repeatability.
Empirically, within this study’s data and conﬁguration, domain-constrained RAG in KT-LLM yields high evidence hit and coverage for
answers, with strong agreement on time-sensitive items between source
anchors and retrieved passages. Agent-A exhibits discriminative metrics
and calibration with only modest out-of-time ﬂuctuation, consistent with
expectations for multi-year, multi-center deployment. Agent-B’s optimal K
is supported by resampling consistency and silhouette style criteria and
yields distinguishable CIFs contrasts under competing risks testing. Policy-Ops produces executable audit logs for wait time corrections, TRF sub-mission timeliness, and Banff terminology conformance. These are study-speciﬁc observations subject to external validation; we therefore report
training splits, metric deﬁnitions, implementation details, and versioned
audit logs tofacilitateindependent checks. To avoid overstating estimates or
in-sample effects, we describe ﬁndings explicitly as observations within this
study rather than as general domain claims; factual background is restricted
to ofﬁcial primary sources.
Several practical constraints merit discussion. First, although Mamba
reduces inference and training cost relative to attention backbones of
comparable capacity, pretraining, long-horizon tuning, and calibration
remain computationally intensive at the recipient's year scale. Second, while
RAG updates are parameter-free, their quality depends on source structure
and ﬁne-grained retriever re-ranker weighting. Third, the Policy-Ops
rulebase must track OPTN policy updates, SRTR timelines, and the Banff
repository; otherwise, stale rules risk text system mismatches. We mitigate
these risks via versioned metadata and alignment to freeze points: the
January to July PSR cadence with 6 month data freezes provides an external
clock for training, evaluation and reconciliation; Policy 18’s 60 to 90 day
limits and unlock procedures are directly parameterized as operators; and
the Banff repository, as the authoritative source, is mapped unambiguously
to value domains and controlled terminology. Continued advances in
Mamba-styletemporalmodelingshouldfurtherimprovethecomputational
accuracy trade-off under the joint challenges of very long follow-up, sparse
observations, and cross-center heterogeneity.
This study has limitations. Data access and deﬁnitions are jointly
constrained by DUA terms, submission cadence, and policy change; cross-source integration inevitably introduces selective missingness and center
effects. Clinical interpretation of unsupervised subtypes requires additional
external evidence across centers, particularly where historical granularity
differs for Banff terms or immunologic markers. Competing risks testing
and time-dependent AUC must honor censoring and left truncation
assumptions; otherwise, differences may be overstated or errors under-stated. In our experiments, degradation is most visible for recipients with
extremely sparse follow-up, centers with inconsistent Banff documentation,
and policyclausesthatrelyonﬁeldswithchronicmissingness,and KT-LLM
often responds with cautious summaries or checklist items instead of con-ﬁdent scalar predictions in these settings. Finally, while Policy-Ops quan-tiﬁes wait time, TRF timeliness, and terminology conformance, deﬁnitive
clinical diagnoses or center-level interventions remain within the remit of
clinical and quality teams, avoiding overreach in automation. Future work
includes: rolling recalibration and out-of-time evaluation aligned to PSR
freezes; coupling IDEC objectives with fairness constraints to bound errors
for key subpopulations while preserving local structure; and enhancing
RAG through evidence diversiﬁcation and ﬁner re-ranking, combined with
structured operators and normalized terminology, to improve robustness
across policy versions and page layout changes. Methodologically, inte-grating CIFs consistency calibration and uncertainty quantiﬁcation into the
training objective may shift the evidence prediction governance loop from
ex post correction to endogenous constraints. The necessary technical and
institutional ingredients are documented in SRTR and OPTN materials and
the Banff repository, providing objective milestones for implementation.
Furthermore, we explicitly scope claims about population subtypes to the
STAR cohort of Black recipients under the current DUA, and extending the
Fig. 3 | LLM dialog overview of our pipeline. a Individual prognosis with discrete-time competing risks aligned to TRF. b Policy-Ops checks for PSR freeze and TRF
deadlines with evidence anchored what-ifs. c Banff controlled terminology
validation prior to diagnosis. d population subtyping with stability, outcome dif-ferences, and fairness proﬁles.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
9

---

<!-- Page 10 -->

proﬁling pipeline to additional racial and ethnic groups and centers will be
treated as follow-up work once comparable registries become accessible.
In sum, the uniﬁed framework of KT-LLM and the three agents
demonstrates a feasible pathway to mechanistically couple follow-up
sequences, textual rules, and governance cadence under registry data and
authoritative texts. By front-loading evidence in generation, using a linear
time backbone for sequences, and compiling policies and terminology into
executable rules, we produce traceable question answering, calibratable
survival prediction, and reproducible population clustering without moving
beyond factual boundaries. Anchored to SRTR’s semiannual cadence and
operational speciﬁcations in OPTN Policies, this “rules align data, govern-ance clocks constrain models” paradigm offers a practical basis for multi-center, multi-era reproducibility assessments and equity monitoring with
potential future applications including personalized follow up scheduling
tailoredtoindividualrisktrajectories,realtimecrosscenterpolicyalignment
to reduce practice variability, and proactive identiﬁcation of subgroup
speciﬁc care gaps to guide targeted interventions. It also underscores the
need for sustained investment in external validation, rolling recalibration,
and rulebase governance so that outputs remain consistent with evolving
authoritative sources. Factual statements herein are limited to ofﬁcial SRTR
and OPTN materials and the Banff repository; methodological references
are to primary research, and directional effects or system behavior are
reported strictly as observations under this study’s setting rather than
general assertions.
Methods
System architecture overview
The system adopts a modular design with one primary model and three
task-speciﬁc agents, each aligned to a distinct objective. The primary model
is KT-LLM, built on the MedLLaVA medical language and vision frame-work. KT-LLM retrieves policy evidence through retrieval-augmented
generation, abbreviated RAG, and returns evidence-anchored answers
together with computable checklists. KT-LLM includes a terminology-aware reweighting module, abbreviated Terminology, to sharpen retrieval
around controlled vocabularies, and an evidence pointer with a coverage
constraint, abbreviated CIT, to strengthen grounding.
AsshowninFig.4,thethreeagentsoperateinparallel.Agent-A,named
SRTR-MambaSurv, performs long-term survival and graft outcome pre-diction for kidney transplant recipients and uses a discrete-time competing
risk head aligned to the transplant recipient follow-up grid; this head is
abbreviated CRH, and TRF denotes the follow-up grid. Agent-B, named
OPTN-BlackClust, discovers unsupervised population subtypes among
Black recipients in the OPTN STAR dataset. Agent-C, named Policy-Ops,
conducts rule-based validation against OPTN policy requirements and
Banff terminology; the rule engine is abbreviated OPS. These modules
interoperate through structured interfaces. KT-LLM invokes the appro-priate agent for computation or rules veriﬁcation when needed, and the
system synthesizes all outputs into a consolidated decision support and
quality control report.
To align reasoning with governance cadence, the document index
includes only Banff, OPTN, UNOS, and SRTR materials whose version
stamps and effective dates are not later than the evaluation freeze for the
period under study. During decoding, if an evidence candidate falls outside
this window, it is discarded, and the system returns an evidence summary
instead of a deﬁnitive conclusion.
Primary model: KT-LLM
KT-LLM serves as the orchestration and question answering core of the
system. It adopts the language backbone of MedLLaVA with the text
channel only. The knowledge sources are restricted to three authoritative
corpora: the Banff online repository, OPTN and UNOS policy documents,
and SRTR methodological materials. Using a RAG framework, answers and
the associated computable checklists are explicitly bound to cited evidence
segments, producing auditable outputs.
Knowledge access is restricted to Banff, OPTN, and SRTR materials.
Retrieval uses a dense encoder followed by a cross-encoder re-ranker.
Terminology-aware reweighting lifts passages that contain controlled terms
from curated vocabularies so that domain wording is prioritized during re-ranking. Each sentence in the answer carries an explicit citation tag that
points to a governing passage. A conﬁdence gate returns an evidence
summarywhenthebestre-rankingscoreisbelowasetthreshold.Acoverage
targetencouragestheuseofmultiplesourcesandreducesrelianceonasingle
passage. For queries that involve thresholds or computable criteria, the
system emits a structured checklist with item name, deﬁnition, formula,
threshold, and source identiﬁer. Training aligns retrieval and generation
with a contrastive objective for retrieval, likelihood for text, and a light
attribution regularizer that matches sentence-level citations to re-ranking
scores.
For queries that involve thresholds or deﬁnitional criteria, KT-LLM
produces a structured checklist with J items. Each item records ﬁve ﬁelds:
name, deﬁnition, formula, threshold, and source_id. The ﬁeld source_id
points to an evidence passage mr. The ﬁeld formula is executable. An
Fig. 4 | Three agent subsystems are used by our pipeline. a Agent-A (SRTR-MambaSurv) encodes the recipient timeline with a linear time Mamba and predicts
outcomes via two interchangeable heads: a discrete time cause-speciﬁc hazard head
for competing risks and a DeepHit-style joint head. b Agent-B (OPTN-BlackClust)
reproduces evidence on Black recipients: OPTN cohort selection, unsupervised
clustering, and cluster proﬁling with covariate distributions and SHAP-like proto-types. c Agent-C (Policy-Ops) resolves Banff, OPTN, and SRTR terminology and
executes a rule engine to produce a structured checklist that enforces deﬁnitions and
reporting cadence across the system.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
10

---

<!-- Page 11 -->

operator h evaluates a formula on inputs v and returns a real value h(v).
Textual and structured outputs are trained jointly as speciﬁed below.
The training objective is the sum of three components,
L ¼ λretLret þ λgenLgen þ λattLatt:
ð1Þ
The retrieval contrastive loss (InfoNCE) is
Lret ¼  1
B
X
B
i¼1
log
expðsimðqi; zþ
i Þ=τTÞ
expðsimðqi; zþ
i Þ=τTÞ þ
X
n2N i
expðsimðqi; znÞ=τTÞ
;
ð2Þ
where sim is inner product or cosine similarity, τT is a temperature, and N i
denotes hard negatives. The generation term combines text likelihood and
structured penalties:
Ltext ¼ 
X
T
t¼1
log pψðytjy < t; x; EÞ:
ð3Þ
Thelossforthestructuredchecklist,denotedbyLstruct,aggregatesthree
penalties over J items. For each item j, the model predicts a name and a
threshold; both are supervised with cross-entropy against the gold labels.
The executable ﬁeld formula is compared by ﬁrst evaluating the predicted
and the reference expressions through the operator h on inputs v, then
taking the ℓ1 distance between the two real values and weighting it by μ. The
ﬁnal objective is the sum of these three terms over all items.
Lgen ¼ Ltext þ β Lstruct:
ð4Þ
The normalizedre-ranking distribution is denotedby α, and the model
sentence-level attention over passages by bα. The attribution consistency
regularizer matches them by
Latt ¼ KLðα k bαÞ:
ð5Þ
To strengthen reliance on retrieval and suppress hallucinations, a “closed-book dropout” schedule withholds evidence on a subset of training steps
while enforcing at least one citation per answer template. At inference, a
conﬁdence gate and a coverage constraint are used: if sentence-level citation
coverage falls below ρ or maxmerm < τ, the system returns an evidence
summary and a checklist rather than a deﬁnitive conclusion.
For Banff terminology adjudication and OPTN metric computation,
KT-LLMinvokesdomaintoolsviafunctioncalls.Indiscrete-timesurvival,if
survival at time t and the interval hazard are required. For diagnostic queries
that request a single-endpoint interval hazard, the tool computes a survival
value by multiplying one minus the per-interval hazard over the grid and
obtains the hazard from a linear score through a sigmoid. This head is used
for tool-side evaluations and does not change the training objective of
Agent-A, deﬁned below.
Instruction tuning covers deﬁnitions, diagnostic criteria, policy speci-ﬁcations,andworkedexamples.Decodingusesbeamsearchwithlengthand
coverage penalties; the latter is
Ccov ¼ γ
X
m2E
maxð0; ω  covðmÞÞ;
ð6Þ
where cov(m) is the fraction of output sentences citing passage m, ω is a
minimumcoveragethreshold,andγisapenaltyweight.Thisencouragesthe
use of multiple evidence sources rather than over-reliance on a single
passage.
Implementation details are as follows: segment length Lc ∈[256, 384]
subword tokens; stride Sc ∈[64, 128]; initial recall k0 ∈[32, 64]; re-ranked
evidence k ∈[6,10].The retrieverand cross-encodershare a vocabularyand
are aligned with domain instructions. Training proceeds in two stages: ﬁrst,
freeze the language backbone to tune retrieval and re-ranking; second,
unfreeze the language head for joint training of generation and structured
outputs. AdamW with cosine-decay scheduling is used, and early stopping
monitors answer accuracy, citation hit rate, and consistency of structured
ﬁelds. The knowledge base supports hot updates: adding or revising docu-ments requires only incremental encoding and index refresh, without
retraining the primary model.
KT-LLM returns (i) a natural-language answer with sentence-level
citation identiﬁers and version metadata, and (ii) a structured checklist ystruct
containingitemnames,deﬁnitions,formulas,thresholds,and their evidence
sources. Retrieval scores, re-ranking scores, citation distributions, and tool
call logs are retained to form an auditable record suitable for quality control
and independent replication.
Agent-A: SRTR-MambaSurv (survival prediction)
To align with the registry follow-up cadence and enable computable
evaluation, we model two mutually exclusive endpoints, graft loss and
patient death, in a discrete time and competing risks framework. For
recipient i, let the observation grid be T i ¼ fti1; . . . ; tiJig with ti1 = 0 at
transplantation and subsequent nodes covering 6 months, 1 year, and
yearly follow-ups thereafter. Time varying features at node j are denoted
xij 2 Rp, and baseline features bi 2 Rq. To encode irregular sampling,
we include the interval length Δtij = tij −ti,j−1 and a set of Fourier time
features ϕ(Δtij).
Let theeventtype setbeK ¼ f1; 2g,wherek =1indicatesgraftlossand
k = 2 indicatesdeath; no event is treated as class 0. On each interval [tij,ti,j+1)
we predict a multinomial risk vector
πij ¼ ðπij;0; πij;1; πij;2Þ;
X
2
c¼0
πij;c ¼ 1; πij;c 2 ð0; 1Þ;
ð7Þ
where πij,k is the discrete hazard of event type k within interval j, and πij,0 is
the no-event probability. The survival and CIFs follow:
SiðjÞ ¼
Y
j
s¼1
πis;0; Fi;kðjÞ ¼
X
j
s¼1
Siðs  1Þ πis;k; k 2 K;
ð8Þ
with
Si(0)
=
1. This
multinomial head
construction guarantees
P
k2Kπij;k < 1, and probability conservation in discrete time, avoiding
overﬂow that can arise from independent sigmoids.
To accommodate long horizon, sparse,multi-center data, we construct
at each node a composite input
exij ¼ ½Exxij ; Ebbi ; ϕðΔtijÞ ; mij 2 Rdin;
ð9Þ
where Ex, Eb are linear embeddings and mij is a missingness indicator
aligned to xij. After linear projection, indicators are concatenated with
numerical features to expose missing data patterns and mitigate imputation
ascertaintybias.NumericalvariablesarerobustlyscaledwithWinsorization
for heavy tails; categorical variables are one-hot or embedded and
concatenated channel-wise.
Given the many years spent with long, sparse, and irregular sequences,
we adopt a selective state space backbone to encode long dependencies in
linear time. Let eXi ¼ ½exi1; .. . ;exiJi. After L stacked selective SSM blocks, we
obtain time-point representations
Hi ¼ MambaLðeXiÞ ¼ ½hi1; . .. ; hiJi; hij 2 Rdh:
ð10Þ
To further inject temporal information, we add a gate-controlled additive
bias g(Δtij) at each layer, and apply residual normalization and dropout for
stability. Compared with self-attention, Mamba’s input-dependent state
updates avoid quadratic complexity and make training feasible at the
“recipients × years” scale.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
11

---

<!-- Page 12 -->

On top of the encoder, a shared base with type-speciﬁc linear projec-tions yields unnormalized scores and probabilities:
oij ¼ Whij þ b 2 R3; πij ¼ softmaxðoijÞ:
ð11Þ
To absorb systematic drift, we include group biases for center and calendar
year, Δij = δcenter(i) + δyear(ij), and update
oij oij þ Δij:
ð12Þ
Here, πij,0 is the no-event probability for interval j, ensuring that survival is
the product of no-event probabilities across intervals. For tail interval
discrimination, we use label smoothing and focal type reweighting
Wij;c ¼ ð1  πij;cÞγ  wc;
ð13Þ
where wc reﬂects event rarity and γ ∈[1, 2] downweights easy cases.
Let ðeTi; eΔiÞ denote the discretized terminal observation with eTi 2
f1; . .. ; Jig and eΔi 2 f0; 1; 2g (0 for censoring). The individual likelihood
under the discrete-time multinomial model is
Li ¼
Q
Ti

1
s¼1
πis;0
2
4
3
5  πieTi;eΔi;
Δ

i 2 f1; 2g;
Q
Ti

s¼1
πis;0;
Δ

i ¼ 0:
8
>
>
>
>
>
<
>
>
>
>
>
:
ð14Þ
Maximizing the log likelihood is equivalent to minimizing
LNLL ¼ 
X
i
XeTi1
s¼1 log πis;0 þ 1feΔi≠0g  log πieTi;eΔi


:
ð15Þ
To improve probability calibration and internal consistency under
competing risks, we regularize LNLL with two terms. First, for each time
j, we align the model’s average output πj;c with the empirical rate bpj;c
from equal frequency bins. Interval calibration aligns the batch-average
predicted rate with the empirical rate on each interval and event by
adding the squared difference and summing over all intervals and event
types. Its overall inﬂuence is controlled by the global weight in the ﬁnal
objective.
Second, center year stability: group lasso style penalty on center year
logits to attenuate overﬁt shifts:
Rgroup ¼
X
g
jjΔgjj2:
ð16Þ
The overall objective is
J ¼ LNLL þ η Rcal þ λ Rgroup þ ζ k Θk2
2;
ð17Þ
where Θ collects all trainable parameters. We optimize with AdamW,
gradient clipping at 5.0, cosine learning-rate decay, and early stopping on
validation NLL and integrated Brier (deﬁned below).
Censoring is handled explicitly by LNLL during training. For evalua-tion, the following quantities are computed from πij. Individual CIFs and
survival follow the discrete-time constructions already deﬁned above and
are computed on the same TRF-aligned grid. Then, IBS for target event k at
time j:
BrkðjÞ ¼ E ωjðYkðjÞ  FkðjÞÞ2
h
i
;
ð18Þ
where Yk(j) = 1{event k occurredbyj} and ωj are IPCW weights constructed
from an independent censoring estimator bGðjÞ via
ωj ¼ 1fT ≥jg
bGðjÞ
:
ð19Þ
The IBS is
IBSk ¼ 1
J
X
J
j¼1
BrkðjÞ:
ð20Þ
At last, C-index and time-dependent AUC are computed under Heagerty’s
discrete-time framework using IPCW-adjusted comparable pairs; dynamic
and cumulative deﬁnitions are reported accordingly.
Agent-B: OPTN-BlackClust (population clustering)
To identify stable recipient subtypes among Black kidney transplant reci-pients and to quantify phenotypic heterogeneity, we perform unsupervised
proﬁling on OPTN STAR (2015–2019) recipient-level records. STAR is a
restricted-access, quarterly updated dataset containing candidate, donor,
and recipient follow-up information obtainable via a DUA. This access
pathway permits methodological implementation and independent repli-cation. To unify the heterogeneous longitudinal process “waitlist →trans-plant →post-transplant follow-up,” we construct for each recipient the
event sequence
Si ¼ fðtij; xijÞgJi
j¼1; ti1 ¼ 0 ðregistration baselineÞ; tiJi is the last record:
ð21Þ
Here, xij aggregates clinical, immunologic, and process variables at time tij.
To handleirregularsamplingand cross-centerheterogeneity,weincludethe
interval length Δtij = tij −ti,j−1 and source metadata as explicit covariates.
For robustness on long, sparse, non-equidistant registries, we adopt a
selective state space model (Mamba) as the encoder backbone. After linear
embeddings for numeric, categorical, missingness, and time features, each
node yields a vector exij 2 Rdin. Stacking L selective SSM blocks produces
time point representations
Hi ¼ MambaLð½exi1; . .. ;exiJiÞ ¼ ½hi1; .. . ; hiJi; hij 2 Rdh:
ð22Þ
Toexposeheterogeneousdynamicsbetweenthewaitlistandpost-transplant
phases, the sequence is partitioned by a scheduling variable into a waitlist
segment Wi and a post-transplant segment Pi. We apply phase wise
attention pooling:
aðWÞ
ij
¼
expðw>
WhijÞ
P
s2Wi expðw>
WhisÞ ; rðWÞ
i
¼
X
j2Wi
aðWÞ
ij
hij;
ð23Þ
aðPÞ
ij
¼
expðw>
PhijÞ
P
s2Pi expðw>
PhisÞ ; rðPÞ
i
¼
X
j2Pi
aðPÞ
ij
hij:
ð24Þ
The recipient level embedding concatenates both phases:
ri ¼ ½rðWÞ
i
; rðPÞ
i
 2 Rdr:
ð25Þ
Mamba’s input-dependent state updates provide linear time inference and
preserve representation quality over long horizons, enabling training and
deployment at STAR scale.
To obtain stable partitions in the embedding space, we adopt Deep
Embedded Clustering (DEC) as the primary loss and include an IDEC-style
reconstruction constraint to preserve local structure. Let fμkgK
k¼1 be
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
12

---

<!-- Page 13 -->

learnable cluster centers. The soft assignment for the recipient i uses a
Student-t kernel:
qik ¼
ð1þ k ri  μkk2=αÞðαþ1Þ=2
P
k0ð1þ k ri  μk0k2=αÞ
ðαþ1Þ=2 ; α > 0:
ð26Þ
Let fk = ∑i qik denote cluster frequencies. The sharpened target distribution
is
pik ¼
q2
ik=f k
P
k0q2
ik0=f k0 :
ð27Þ
The DEC clustering loss is
LDEC ¼ KLðP k QÞ ¼
X
i
X
k
pik log pik
qik
:
ð28Þ
To discourage representation drift, we add a shallow autoencoder with
encoder Encϕ( ⋅) and decoder Decψ( ⋅) sharing the bottleneck with
clustering. We reconstruct a uniﬁed patient feature vector with an
encoder and a decoder parameterized by ϕ and ψ. The input vector ui
combines robust numerical summaries, categorical embeddings, and
temporal descriptors. The reconstruction is denoted by bui. This auto-encoder is used to preserve local structure and to provide a stable
representation for downstream modules. and minimize the recon-struction error
Lrec ¼ 1
N
X
i
k ui  buik2
2:
ð29Þ
The joint objective is
J ¼ LDEC þ λrecLrec þ λcent
X
k
k μkk2
2;
ð30Þ
where λrec controls local-structure preservation, and λcent regularizes center
norms. Training proceeds in three stages: (i) freeze Mamba and pretrain the
autoencoder; (ii) initialize {μk} with K-means on {ri}; (iii) jointly ﬁne-tune
DEC and IDEC, periodically recomputing P from Q every T steps and
updating centers and encoder parameters. To prevent cluster collapse, we
introduce a balance regularizer on cluster usage:
Rbal ¼ β HðqÞ; q ¼ 1
N
X
i
½qi1; . .. ; qiK;
ð31Þ
and optimize J þ Rbal.
Given recipient embeddings frigN
i¼1 and centers fμkgK
k¼1, soft assign-ments use qik and the sharpened target pik with refresh period Tref. The joint
objective is
J ¼ LDEC þ λrecLrec þ λcent
X
k
k μkk2
2 þ β HðqÞ; q ¼ 1
N
X
i
½qi1; . .. ; qiK;
ð32Þ
where HðqÞ is the entropy of the average assignment to encourage non-collapsed usage. Freeze the sequence encoder. Pretrain the shallow
autoencoder. Initialize {μk} by k-means over {ri}. For t = 1, … update the
encoder and centers by AdamW on J with mini-batches. Every Tref step
recomputeP={pik}fromthecurrentQ={qik}.Computeq perbatchandadd
β HðqÞ to the loss. This term is zero when usage is uniform and penalizes
collapse. Stop when the relative change of J averaged over the last M steps
falls below ϵJ or when the Jaccard index betweenconsecutive hard partitions
exceeds τJac for M checks. Tref = 200 update steps, λrec = 0.1, λcent = 10−4, β =
0.1, M = 5, ϵJ = 10−3, τJac = 0.99.
Run the inner loop on S resamples of recipients and variables for each
candidate K in a grid. For each run s obtain a partition z(s). Build a consensus
matrix C with entries
Cab ¼ 1
S
X
S
s¼1
1½zðsÞ
a ¼ zðsÞ
b ; a ≠b;
collect its off-diagonal values, and compute the CDF. Let A(K) be the AUC
of this CDF. Choose the smallest K⋆such that ΔA(K) = A(K) −A(K −1) is
below a preset margin δ. We set S = 50 and δ = 0.01 by default. Stability is
reported with bootstrap Jaccard together with NMI and ARI under center-and year-stratiﬁed resampling.
Compared with Improved DEC with reconstruction, OPTN-BlackClust adds a sequence backbone for long, irregular timelines, an
explicit entropy balance on average usage, and an external consensus
selection with resampling and CDF-area control. HiCL families rely on
contrastive separation in latent space with instance-pair design and often
exploit hierarchical relations. Our method doesnot introduce negative pairs
or hierarchical contrast and instead couples IDEC with consensus-based
model selection. The loss is KL on P∥Q plus reconstruction and entropy
balance,optimizedwithaperiodictargetrefresh.Convergenceisdeclaredby
objective stabilization and partition stability rather than a contrastive
temperature schedule.
To select the number of clusters and assess stability, we employ a
consensus framework. For each candidate K 2 Kgrid, we subsample reci-pients and features, train DEC and IDEC, and obtain partitions. The con-sensus matrix C and its CDF curve are computed across runs; K⋆is chosen
by the CDF gain and Δ-area criterion. Under bootstrap resampling, we
report the cluster-level Jaccard index
JðA; BÞ ¼ jA \ Bj
jA ∪Bj ;
ð33Þ
together with NMI and ARI means and conﬁdence intervals, providing
quantitative evidence of reproducibility.
With K⋆ﬁxed, we compute robust within-cluster summaries for each
feature and identify a prototype recipient (closest to μk by ℓ2 distance) per
cluster Ck. To mitigate year confounding during proﬁling, we use stratiﬁed
weights
bθk ¼
X
i2Ck
wi  θðxiÞ; wi / ðcenter sizeðcenterðiÞÞ  year sizeðyearðiÞÞÞ1:
ð34Þ
For patient survival and graft survival, we draw Kaplan–Meier curves by
cluster and conduct log-rank tests. For competing risk endpoints, we
compute cluster-level CIFs and apply Gray’s test for multi-cluster
comparisons; where appropriate, Fine-Gray subdistribution hazard ratios
are reported as effect sizes. All comparisons are repeated under stratiﬁed
resampling over centers and years to assess robustness.
Agent-C: policy-Ops (rule checking)
Agent-C converts the policy terminology timeline axis from static text into
executable constraints. It encodes (i) OPTN and UNOS data submission
and waittimerules,(ii) thesemiannualcadenceof SRTR PSR,and (iii)Banff
terminology and lesion-score dictionaries as a set of computable rules.
Inputscomefromregistrydataand pathologyrecords;outputsareauditable
per-rule results, numeric indicators, and evidence anchors. Policy clauses
and submission timelines follow the current OPTN Policies, including
Policy18forTRFdeadlines;thePSRcadencefollowsSRTRofﬁcialtimelines
and technical notes; Banff terminology follows the Central Repository as the
authoritative source.
Each rule is represented by a trigger that activates it, a collection of
decidable predicates, and an action that deﬁnes the disposition. Execution
logsincludethepolicyidentiﬁer,versiontag,effectivedate,andasourcelink.
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
13

---

<!-- Page 14 -->

We deﬁne commontime operatorsto reduce ambiguity. Absolute time
t is aligned to a uniﬁed day boundary; time difference is
Δðta; tbÞ ¼ tb  ta:
ð35Þ
Thefollow-upgridusessixmonths,oneyear,andthenyearlyintervals.Fora
transplant at time t0, expected TRF generation times add grid offsets to t0.
Eachformhasaduedatedeﬁnedbyaddingaﬁxedwindowofsixtyorninety
days to the corresponding generation time. Next, a submission is on time
when the recorded submission date does not exceed the due date for that
follow-up. Late cases record the delay magnitude as the difference between
the due date and the submission date.
To detect deviations from the intended cadence, deﬁne the grid offset
for follow-up j
ϵij ¼ ΔðtTRF
j
; tobs
ij Þ;
ð36Þ
and the successive interval deviation
ηij ¼ Δðtobs
ij ; tobs
i;j1Þ  ΔðtTRF
j
; tTRF
j1 Þ:
ð37Þ
Alerts are raised when
jϵijj > τϵ or jηijj > τη;
ð38Þ
with default thresholds τϵ = 30 days and τη = 60 days. All computations
cross-checkedagainst the current Policies and Policy 18 tables are versioned
in the audit log.
A candidate’s credited wait time Wi is anchored to the earliest quali-fying date t?
i :
t?
i ¼ minð
t
dialysis
i
; tlist
i
s:t: GFR=CrCl ≤20Þ:
ð39Þ
Dialysis-based time accrues from dialysis start; eGFR/CrCl ≤20 does not
retro credit before listingand accruesfromthedate the threshold ismet,and
registration is complete. The credited time at t is
WiðtÞ ¼ maxð0; Δðt
?
i; tÞÞ:
ð40Þ
From 2024 onward, programs must evaluate whether historical race-inclusive eGFR delayed eligibility. The eligibility predicate is
egfr mod eligibleðiÞ () 9 t : d
eGFRraceinclðtÞ > 20 ^
d
eGFRraceneutralðtÞ ≤20:
ð41Þ
If satisﬁed, a modiﬁcation request can be ﬁled using race-neutral eGFR as
evidence and including required attestations. When the predicate is
detected, Agent-C emits a task with the clause identiﬁer and timestamp.
PSRarepubliclyreleasedsemiannually(JanuaryandJuly)andtypically
reﬂects data frozen approximately six months prior. Given a publication
date tPSR, deﬁne
tfreeze ¼ tPSR  6 months:
ð42Þ
Let [topen, tdeadline] denote the correction window. Readiness is asserted if and
only if a case is marked ready for PSR, with all forms requiring correction
submitted by their respective deadlines. For each such form f, the submis-sion time satisﬁes tsub(f) ≤tdeadline. If ¬ psr_ready, Agent-C reports potentially
impactful missing updates by form and lateness, aligning training/
evaluation cutoffs with SRTR reporting scope.
Banff lesion items are compiled into a machine-readable vocabulary
and rangetables.LetL denoteitemssuch as{i,t,v,g,ptc,cg,ci,ct,cv,mm,ah,
…}. For each ‘ 2 L, deﬁne an admissible domain Ωℓand a format map Πℓ.
The validation predicate is
valid lesionð‘; xÞ () x 2 Ω‘ ^ formatðxÞ 2 Π‘:
ð43Þ
Free text terminology is normalized via
norm : free text ! controlled term:
ð44Þ
Key adjuncts are standardized as
C4d status 2 fpos; neg; equivocalg; DSA 2 fpresent; absent; unknowng:
ð45Þ
A diagnostic summary is produced only when every required lesion entry
passesthevaliditycheck,andtheC4dstatusisknown.Concretely,eachℓinthe
required set must satisfy valid_lesion(ℓ, xℓ), and C4d status must not be
unknown. Since Banff diagnostic categories integrate multiple clinical and
immunologic elements, Agent-C does not provide aﬁnal diagnosis. Instead, it
ensures compliance with value and format requirements, anchors terms and
scores to the versioned repository, and preserves consistency and traceability.
Each execution returns a structured record that contains an identiﬁer,
the target entity, the rule name, the status, numeric values and margins to
thresholds, and the audit metadata with evidence anchors.
With KT-LLM, rules are invoked via policy_ops.compute(query,
payload), where payload includes candidate IDs, form timestamps,
pathology vectors, and context.
With Agent-A:when a user requests individual survivalor CIFs at time
t, KT-LLM aggregates Agent-A’s discrete hazards {πj,⋅} and jointly displays
results with TRF grid compliance.
With Agent-B: when reporting cluster prototypes, Policy-Ops veriﬁes
that prototype records comply with terminology and timeline constraints,
avoiding contaminated exemplars.
The rulebase is versioned by source. WhenOPTN updates Policy 18 or
allocation policies, SRTR revises PSR timelines, or Banff updates repository
entries, only the corresponding rules and metadata are incrementally
updated. KT-LLM’s RAG index hot updates immediately; retraining of the
primary model is not required.
Ethics approval and consent to participate
Not applicable. All data used are de-identiﬁed and publicly released by their
providers under the respective data-use policies; no new human subjects
data were collected.
Data availability
Registry ﬁles for numerical modeling: (1) SRTR Standard Analysis Files
(SAFs):
https://www.srtr.org/requesting-srtr-data/about-srtr-standard-analysis-ﬁles/; SAF Data Dictionary: https://www.srtr.org/requesting-srtr-data/saf-data-dictionary/;
Data
request/DUA:https://www.srtr.org/
requesting-srtr-data/data-requests/. (2) OPTN STAR ﬁles: overview/
request
page
https://optn.transplant.hrsa.gov/data/view-data-reports/
request-data/; STAR File Data Dictionary (xlsx):https://optn.transplant.
hrsa.gov/media/1swp2gge/star-ﬁle-data-dictionary.xlsx. Authoritative pol-icy and operations timelines (executable constraints): (1) SRTR PSRs public
page:
https://www.srtr.org/reports/program-speciﬁc-reports/.
(2)
PSR
reporting timeline (cadence): https://www.srtr.org/reports/psr-reporting-timeline/. Controlled textual knowledge for retrieval augmentation: (1)
Banff
Central
Repository
(renal
allograft
pathology):
https://
banfffoundation.org/central-repository-for-banff-classiﬁcation-resources-3/. (2) OPTN Policies main page: https://optn.transplant.hrsa.gov/policies-bylaws/policies/; Current OPTN Policies (PDF): https://optn.transplant.
hrsa.gov/media/eavh5bf3/optnpolicies.pdf. (3) Race-neutral eGFR (policy
background & FAQs): https://optn.transplant.hrsa.gov/policies-bylaws/a-closer-look/waiting-time-modiﬁcations-for-candidates-affected-by-race-inclusive-egfr-calculations/for-professionals-faqs-about-egfr-waiting-time-modiﬁcations/. (4) SRTR methodological notes (PSR technical methods):
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
14

---

<!-- Page 15 -->

https://www.srtr.org/about-the-data/technical-methods-for-the-program-speciﬁc-reports/. This study's experiments were conducted in a Python 3.10
environment using the PyTorch framework (v2.2, CUDA 12.0, cuDNN 8.9)
running on 4 NVIDIA A100 GPUs (80 GB) within a Linux system. The
Mambabackboneforverticalmodelingreliesonmamba-ssm(v1.1.1),while
retrieval and reordering modules are based on Sentence-Transformers
(v2.7.0). Clustering-related workﬂows are built using scikit-learn (v1.3.2)
and custom PyTorch modules. Evaluation metrics employ custom imple-mentations compliant withtransplant registry standards.Gradientclipping,
cosine decay scheduling, and AdamW optimization utilize PyTorch's native
tools. The complete training and inference scripts for KT-LLM have been
open-sourced on GitHub https://anonymous.4open.science/r/KT-LLM_
v1-7F53/README.md.
Code availability
This study’s experimentswereconducted in a Python 3.10 environment using
the PyTorch framework (v2.2, CUDA 12.0, cuDNN 8.9) running on 4
NVIDIA A100 GPUs (80 GB) within a Linux system. The Mamba backbone
for vertical modeling relies on mamba-ssm (v1.1.1), while retrieval and
reordering modules are based on Sentence-Transformers (v2.7.0). Clustering-related workﬂows are built using scikit-learn (v1.3.2) and custom PyTorch
modules;Evaluationmetricsemploycustomimplementationscompliantwith
transplant registry standards. Gradient clipping, cosine decay scheduling, and
AdamW optimization utilize PyTorch’s native tools. The complete training
andinferencescriptsforKT-LLMhavebeenopen-sourcedonGitHubhttps://
anonymous.4open.science/r/KT-LLM_v1-7F53/README.md.
Received: 20 October 2025; Accepted: 26 December 2025;
References
1.
Leppke, S. et al. Scientiﬁc registry of transplant recipients: collecting,
analyzing, and reporting data on transplantation in the United States.
Transplant. Rev. 27, 50–56 (2013).
2.
Spadaccini, N., Hall, S. R. & Castleden, I. R. Relational expressions in
star ﬁle dictionaries. J. Chem. Inf. Comput. Sci. 40, 1289–1301 (2000).
3.
Fine,J.P.&Gray,R.J.Aproportionalhazardsmodelforthesubdistribution
of a competing risk. J. Am. Stat. Assoc. 94, 496–509 (1999).
4.
Roufosse, C. et al. A 2018 reference guide to the Banff classiﬁcation of
renal allograft pathology. Transplantation 102, 1795–1814 (2018).
5.
Loupy, A. et al. The Banff 2019 kidney meeting report (i): updates on
and clariﬁcation of criteria for T cell–and antibody-mediated rejection.
Am. J. Transplant. 20, 2318–2331 (2020).
6.
Naesens, M. et al. The Banff 2022 kidney meeting report: reappraisal
of microvascular inﬂammation and the role of biopsy-based transcript
diagnostics. Am. J. Transplant. 24, 338–349 (2024).
7.
Israni, A. Optn/srtr 2020 annual data report: introduction. Am. J.
Transplant. 22, 11–20 (2022).
8.
Gupta, A. et al. Program-speciﬁc reports: a guide to the debate.
Transplantation 99, 1109–1112 (2015).
9.
Scientiﬁc Registry Of Transplant Recipients. Technical Methods for
the Program-Speciﬁc Reports (SRTR, 2022).
10. Myaskovsky, L. et al. Kidney transplant fast track and likelihood of
waitlisting and transplant: a nonrandomized clinical trial. JAMA Intern.
Med. 185, 499–509 (2025).
11. Singh, T. P. et al. Graft survival in primary thoracic organ transplant
recipients: A special report from the International Thoracic Organ
Transplant Registry of the International Society for Heart and Lung
Transplantation. J. Heart Lung Transplant. 42, 1321–1333 (2023).
12. VanWagner, L. B. & Skaro, A. I. Program-speciﬁc reports: implications
and impact on program behavior. Curr. Opin. Organ Transplant. 18,
210–215 (2013).
13. Loupy, A., Mengel, M. & Haas, M. Thirty years of the international banff
classiﬁcation for allograft pathology: the past, present, and future of
kidney transplant diagnostics. Kidney Int. 101, 678–691 (2022).
14. Haas, M. et al. The Banff 2017 kidney meeting report: Revised
diagnostic criteria for chronic active T cell-mediated rejection,
antibody-mediated rejection, and prospects for integrative endpoints
fornext-generationclinicaltrials.Am.J.Transplant.18,293–307 (2018).
15. Farris, A. B. et al. Banff digital pathology working group: going digital
in transplant pathology. Am. J. Transplant. 20, 2392–2399 (2020).
16. Farris, A. B. et al. Banff digital pathology working group: image bank,
artiﬁcial intelligence algorithm, and challenge trial developments.
Transpl. Int. 36, 11783 (2023).
17. Delgado, C. et al. A unifying approach for GFR estimation:
recommendations of the NKF-ASN task force on reassessing the
inclusion of race in diagnosing kidney disease. J. Am. Soc. Nephrol.
32, 2994–3015 (2021).
18. Inker, L. A. et al. New creatinine-and cystatin C-based equations to
estimate GFR without race. N. Engl. J. Med. 385, 1737–1749 (2021).
19. Thongprayoon, C. et al. Use of machinelearning consensus clustering
to identify distinct subtypes of black kidney transplant recipients and
associated outcomes. JAMA Surg. 157, e221286–e221286 (2022).
20. For Organ Sharing (UNOS), U. N. et al. Implementation Notice:
Requirement for Race-Neutral eGFR Formulas in Effect (UNOS, 2023).
21. Fallahzadeh, M. A. et al. Performance of race-neutral eGFR equations
in patients with decompensated cirrhosis. Liver Transplant. 31,
170–180 (2025).
22. Procurement, O. & Network, T. Modify Waiting Time for Candidates
Affected by Race-Inclusive Estimated Glomerular Filtration Rate
(eGFR) Calculations (HRSA, 2023).
23. Procurement, O. & Network, T. Waiting Time Modiﬁcations for
CandidatesAffectedbyRace-InclusiveeGFRCalculations(HRSA,2024).
24. Cox, D. R. Regression models and life-tables. J. R. Stat. Soc. Ser. B
34, 187–202 (1972).
25. Ishwaran, H., Kogalur, U. B., Blackstone, E. H. & Lauer, M. S. Random
survival forests (2008).
26. Lee, C., Zame, W., Yoon, J. & Van Der Schaar, M. Deephit: a deep
learning approach to survival analysis with competing risks. In Proc.
the AAAI Conference on Artiﬁcial Intelligence, Vol. 32 (PKP Publishing
Services Network, 2018).
27. Katzman, J. L. et al. Deepsurv: personalized treatment recommender
system using a Cox proportional hazards deep neural network. BMC
Med. Res. Methodol. 18, 24 (2018).
28. Heagerty, P. J., Lumley,T. & Pepe, M. S. Time-dependent ROC curves
for censored survival data and a diagnostic marker. Biometrics 56,
337–344 (2000).
29. Heagerty, P. J. & Zheng, Y. Survival model predictive accuracy and
ROC curves. Biometrics 61, 92–105 (2005).
30. Graf, E., Schmoor, C., Sauerbrei, W. & Schumacher, M. Assessment
and comparison of prognostic classiﬁcation schemes for survival
data. Stat. Med. 18, 2529–2545 (1999).
31. Gerds, T. A. & Schumacher, M. Consistent estimation of the expected
Brierscorein generalsurvival modelswith right-censored eventtimes.
Biometrical J. 48, 1029–1040 (2006).
32. Vaswani, A. et al. Attention is all you need. Advances in Neural
Information Processing Systems 30 (NIPS, 2017).
33. Dai, Z. et al. Transformer-xl: attentive language models beyond a
ﬁxed-length context. In Proceedings of the 57th Annual Meeting of the
Association for Computational Linguistics (ACL, 2019).
34. Zaheer, M. et al. Big Bird: transformers for longer sequences. Comput.
Sci. 33, 17283–17297 (2020).
35. Choromanski, K. et al. Rethinking attention with performers. The 9th
International Conference on Learning Representations (ICLR, 2021).
36. Gu,A. & Dao,T. Mamba:linear-timesequencemodelingwith selective
state spaces. In First Conference on Language Modeling (COLM,
2024).
37. Gu, A., Goel, K. & Ré, C. Efﬁciently modeling long sequences with
structured state spaces. The 10th International Conference on
Learning Representations (ICLR 2022).
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
15

---

<!-- Page 16 -->

38. Lewis, P. et al. Retrieval-augmented generation for knowledge-intensive NLP tasks. Comput. Sci. 33, 9459–9474 (2020).
39. Karpukhin, V. et al. Dense passageretrieval for open-domain question
answering. In Proceedings of the 2020 Conference on Empirical
Methods in Natural Language Processing (EMNLP, 2020).
40. Izacard, G. & Grave, E. Leveraging passage retrieval with generative
models for open domain question answering. In Proceedings of the
16th Conference of the European Chapter of the Association for
Computational Linguistics: Main Volume (EACL, 2021).
41. Petroni, F. et al. Kilt: a benchmark for knowledge intensive language
tasks. In Proceedings of the 2021 Conference of the North American
Chapter of the Association for Computational Linguistics: Human
Language Technologies (NAACL, 2021).
42. Borgeaud, S. et al. Improving language models by retrieving from
trillions of tokens. In International Conference on Machine Learning,
2206–2240 (PMLR, 2022).
43. Hubert, L. & Arabie, P. Comparing partitions. J. Classif. 2, 193–218
(1985).
44. Vinh, N., Epps, J. & Bailey, J. Information theoretic measures for
clusterings comparison: Variants, Properties, normalization and
correction for chance. J. Mach. Learn. Res. 18, 2837–2854 (2009).
45. Robertson, S., Zaragoza, H. et al. The probabilistic relevance
framework: BM25 and beyond. Found. Trends® Inf. Retr. 3, 333–389
(2009).
46. Izacard, G. et al. Unsupervised dense information retrieval with
contrastive learning. Transactions on Machine Learning Research
(TMLR, 2022).
47. Wang, L. et al. Text embeddings by weakly-supervised contrastive
pre-training. Preprint at https://arxiv.org/abs/2212.03533 (2022).
48. Wang, L. et al. Improving text embeddings with large language
models. In Proceedings of the 62nd Annual Meetingof the Association
for Computational Linguistics (ACL 2024).
49. Santhanam, K., Khattab, O., Saad-Falcon, J., Potts, C. & Zaharia, M.
Colbertv2: effective and efﬁcient retrieval via lightweight late
interaction. In Proceedings of the 2022 Conference of the North
American Chapter of the Association for Computational Linguistics:
Human Language Technologies (NAACL, 2022).
50. Gu, Y. et al. Domain-speciﬁc language model pretraining for
biomedical natural language processing. ACM Trans. Comput.
Healthc. 3, 1–23 (2021).
51. Luo, R.et al. Biogpt: generative pre-trained transformer for biomedical
text generation and mining. Brief. Bioinforma. 23, bbac409 (2022).
52. Singhal, K. et al. Toward expert-level medical questionanswering with
large language models. Nat. Med. 31, 943–950 (2025).
53. Pradeep,R.et al.Squeezing waterfrom a stone:a bagof tricksforfurther
improving cross-encoder effectiveness for reranking. In European
Conference on Information Retrieval 655–670 (Springer, 2022).
54. Hu, E. J. et al. Lora: Low-rank adaptation of large language models.
ICLR 1, 3 (2022).
55. Prentice, R. L. & Gloeckler, L. A. Regression analysis of grouped
survival data with application to breast cancer data. Biometrics 57–67
(1978).
56. Putter, H., Fiocco, M. & Geskus, R. B. Tutorial in biostatistics: competing
risks and multi-state models. Stat. Med. 26, 2389–2430 (2007).
57. Andersen, P. K., Geskus, R. B., de Witte, T. & Putter, H. Competing
risks in epidemiology: possibilities and pitfalls. Int. J. Epidemiol. 41,
861–870 (2012).
58. Lee,C., Yoon, J. & Van Der Schaar, M. Dynamic-deephit: a deeplearning
approach for dynamic survival analysis with competing risks based on
longitudinal data. IEEE Trans. Biomed. Eng. 67, 122–133 (2019).
59. Binder, H., Allignol, A., Schumacher, M. & Beyersmann, J. Boosting
for high-dimensional time-to-event data with competing risks.
Bioinformatics 25, 890–896 (2009).
Acknowledgements
We sincerely appreciate the indispensable technical support provided by
QichuangEra TechnologyCo.,Ltd.throughoutthe development cycle ofour
KT-LLM model. This study was supported by Noncommunicable Chronic
Diseases-National Science and Technology Major Project (grant number:
2025ZD0547500), the National Natural Science Foundation of China (grant
numbers: 82200843 and 82270783), NSFC Incubation Project of Guang-dong Provincial People's Hospital (grant number: KY0120220048), Science
and Technology Projects in Guangzhou (grant numbers: 2023B03J1250,
2025A03J4431).
Author contributions
H.Z., Z.L., and K.H. contributed equally to this work, having full access to all
study data and assuming responsibility for the integrity and accuracy of the
analyses (validation and formal analysis). H.Z., W.Z., and Z.K.
conceptualized the study, designed the methodology, and participated in
securing research funding (conceptualization, methodology, and funding
acquisition). Z.L. and J.D. carried out data acquisition, curation, and
investigation (investigation and data curation) and provided key resources,
instruments, and technical support (resources and software). K.H. and Q.D.
drafted the initial manuscript and generated visualizations (writing—original
draft and visualization). Q.S. supervised the project, coordinated
collaborations, and ensured administrative support (supervision and project
administration). All authors contributed to reviewing and revising the
manuscript critically for important intellectual content (writing—review and
editing) and approved the ﬁnal version for submission.
Competing interests
All authors declare no ﬁnancial or non-ﬁnancial competing interests relevant
to this work.
Consent for publication
Not applicable. This study exclusively utilizes de-identiﬁed datasets from
public repositories.
Additional information
Correspondence and requests for materials should be addressed to
Qiquan Sun.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral withregardtojurisdictional
claims in published maps and institutional afﬁliations.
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
https://doi.org/10.1038/s41746-025-02323-5
Article
npj Digital Medicine | (2026) 9:142 
16

---
