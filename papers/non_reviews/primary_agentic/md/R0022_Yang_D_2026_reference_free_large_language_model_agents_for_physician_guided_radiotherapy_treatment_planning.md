---
title: "Reference-Free large language model agents for physician-guided radiotherapy treatment planning."
first_author: "Yang D"
year: 2026
doi: "10.1002/mp.70592"
pmid: "42535478"
pmcid: "PMC13425704"
study_type: "Empirical study"
source_pdf: "../pdf/R0022_Yang_D_2026_reference_free_large_language_model_agents_for_physician_guided_radiotherapy_treatment_planning.pdf"
total_pages: 13
---

# Reference-Free large language model agents for physician-guided radiotherapy treatment planning.

**Authors:** Yang D, Wu X, Xie Y  
**Year:** 2026  
**Journal:** Med Phys  
**PMID:** 42535478  
**PMCID:** PMC13425704  
**DOI:** 10.1002/mp.70592  
**Source PDF:** [R0022_Yang_D_2026_reference_free_large_language_model_agents_for_physician_guided_radiotherapy_treatment_planning.pdf](../pdf/R0022_Yang_D_2026_reference_free_large_language_model_agents_for_physician_guided_radiotherapy_treatment_planning.pdf)

---

<!-- Page 1 -->

Received: 22 February 2026
Revised: 8 June 2026
Accepted: 1 July 2026
DOI: 10.1002/mp.70592
RESEARCH ARTICLE
Reference-Free large language model agents for
physician-guided radiotherapy treatment planning
Dongrong Yang1,2
Xin Wu1
Yibo Xie1
Xinyi Li1,3
Qiuwen Wu1
Q. Jackie Wu1
Yang Sheng1
1Department of Radiation Oncology, Duke
University Medical Center, Durham, North
Carolina, US
2Department of Radiation Oncology, Stanford
University, Palo Alto, California, US
3Department of Radiation Oncology,
University of California Irvine, Irvine,
California, US
Correspondence
Yang Sheng, Department of Radiation
Oncology, Duke University Medical Center, NC,
US.
Email: yang.sheng@duke.edu
Funding information
Varian Master Research; AAPM/RSNA
Abstract
Background: Large language models (LLMs) have recently demonstrated
exceptional capabilities, offering the potential to streamline workﬂows and
enhance efﬁciency across diverse tasks. However, their application in domain-speciﬁc areas, such as radiotherapy treatment planning, remains challenging
due to the lack of publicly available, specialized knowledge required for these
tasks.
Purpose: To investigate the critical architectural and functional components
necessary to adapt an off-the-shelf large language model into a clinically viable
planning agent for inverse treatment planning in intensity-modulated radiation
therapy (IMRT).
Materials/methods: Twenty head-and-neck (HN) cancer patients who received
IMRT at our institution were retrospectively collected under IRB approval. The
LLM agent was implemented to directly interact with the clinical treatment
planning system (TPS) to iteratively extract intermediate plan states and pro-pose new constraint values to guide inverse optimization. Its decision-making
was informed by real-time plan evaluations and prior optimization outcomes,
enabling adaptive reﬁnement of planning strategies across iterations. The
agent was equipped with three core capabilities: comprehension of clinical
planning objectives, contextual understanding of the optimization environment,
and arithmetic proﬁciency for quantitative reasoning. Treatment planning was
conducted in a reference-free inference setting, wherein the LLM operated
without prior exposure to manually generated treatment plans and without
any ﬁne-tuning or task-speciﬁc training. LLM-generated treatment plans were
compared with clinically approved plans created by certiﬁed dosimetrists.
Key dosimetric endpoints were evaluated and statistically analyzed. Paired
comparisons between LLM-generated and clinical plans were performed using
the Wilcoxon signed-rank test.
Results: LLM-generated plans achieved comparable organ-at-risk (OAR) spar-ing relative to clinical plans, while demonstrating improved hot spot control
(Dmax: 106.5% vs. 108.8%, p < 0.05) and superior conformity (conformity index:
1.18 vs. 1.39, p < 0.05 for boost PTV; 1.82 vs. 1.88, p = 0.47 for primary PTV).
Conclusions: This study demonstrates the feasibility of a reference-free,
LLM-driven workﬂow for automated IMRT treatment planning in a commercial
TPS. The proposed approach provides a generalizable solution that could
reduce planning variability and support broader adoption of AI-based planning
strategies.
All rights reserved, including rights for text and data mining and training of artiﬁcial intelligence technologies or similar technologies.
© 2026 American Association of Physicists in Medicine.
Med Phys. 2026;53:e70592.
wileyonlinelibrary.com/journal/mp
1 of 13
https://doi.org/10.1002/mp.70592

---

<!-- Page 2 -->

2 of 13
YANG ET AL.
KEYWORDS
agents, large language model, radiation therapy treatment planning
1
INTRODUCTION
Radiotherapy remains an essential component of mod-ern cancer management, with evidence-based models
indicating that approximately 50%–70% of patients
should receive at least one course during their dis-ease trajectory, representing millions of new cases
globally each year.1,2 Global projections forecast a sub-stantial escalation in demand through 2050, further
intensifying pressure on already constrained planning
resources.3 In parallel, workforce analyses highlight
that this strain extends directly to treatment planning
personnel: a national survey of the UK dosimetrist
workforce reported planning as the predominant pro-fessional responsibility, coupled with recruitment chal-lenges and training bottlenecks that threaten service
capacity.4 Complementary U.S. data document persis-tent shortages in the medical physics workforce, a core
contributor to treatment planning, with implications for
plan turnaround times and quality assurance.5 Simi-lar trends have been observed across Europe, where
the ESTRO-HERO study identiﬁed widespread stafﬁng
deﬁcits within radiotherapy departments.6 In the context
of IMRT and volumetric modulated arc therapy (VMAT),
manual planning remains labor-intensive and prone to
substantial inter-planner variability in target coverage
and organ-at-risk (OAR) sparing, even within the same
institution.7,8
Consequently, automation of treatment planning has
been a long-standing priority within the radiation oncol-ogy community, aimed at mitigating workload pressures
and reducing the inter-planner variability. Broadly, cur-rent approaches can be categorized into four paradigms:
knowledge-based planning (KBP), which leverages his-torical plan libraries to predict achievable dose–volume
histograms (DVHs) to guide optimization;9–14 protocol-based planning, which applies standardized objective
sets and optimization priorities to generate consis-tent plans;15–18 multi-criteria optimization (MCO), which
allows planners to navigate trade-offs between compet-ing objectives;19–22 and reinforcement learning (RL), in
which artiﬁcial agents iteratively adjust plan parame-ters based on dosimetric feedback.23–28 Each approach
offers distinct advantages: KBP can embed institutional
expertise, protocol-based planning enforces consis-tency, MCO provides transparent trade-off control, and
RL enables adaptive decision-making. However, all suf-fer from limitations that restrain broad clinical adoption:
KBP often require large, high-quality labeled datasets;
protocol-based methods lack ﬂexibility for complex or
atypical anatomies; MCO demands substantial planner
engagement and expertise; and RL approaches can
be computationally intensive and require expert-crafted
reward functions.
As a result, despite decades of progress, few auto-planning solutions have achieved universal applicability
in routine clinical workﬂows, underscoring the need for
more adaptable and generalizable solutions. Large lan-guage models (LLMs) have progressed rapidly in recent
years, with successive generations achieving remark-able improvements in reasoning and generalization
through increased scale and training data diversity.29,30
While early LLMs struggled with tasks outside their
training distribution, scaling studies have shown that
beyond certain thresholds, these models exhibit abrupt
gains in capability, including zero-shot and few-shot
learning.31–33 Such capabilities are particularly relevant
to radiation therapy treatment planning, a highly spe-cialized domain with complex decision-making require-ments and scarce publicly available training data. By
leveraging zero-shot and few-shot capabilities, an LLM
provided with explicit clinical objectives and integrated
into the treatment planning system (TPS) could adapt
its reasoning to diverse clinical scenarios without the
need for extensive retraining. This learning paradigm
offers a distinct advantage over existing approaches, as
it does not rely on large expert-labeled datasets or highly
engineered domain-speciﬁc systems, thereby facilitat-ing broader generalization and transferability once an
operational workﬂow is established.
In this study, we designed and implemented a feasi-ble workﬂow for leveraging an LLM agent to generate
clinically acceptable treatment plans in a reference-free
manner, without reliance on prior plans or task-speciﬁc
training data. To capitalize on the LLM’s general rea-soning capabilities, the complex treatment planning
task was decomposed into domain-agnostic subtasks,
guided by clinical objectives and broadly applicable
planning principles. The agent autonomously extracted
intermediate plan states (e.g., DVHs, objective function
losses, and dose–volume constraints), analyzed these
states using arithmetic and trend-based reasoning, and
iteratively proposed updated optimization constraints.
Feasibility was demonstrated in 20 head and neck (HN)
IMRT cases, with key dosimetric endpoints compared
against corresponding clinical plans.
2
METHODS
2.1
Dataset and planning environment
To ensure clinical relevance and broad applicability, the
proposed workﬂow was developed and validated on
a widely adopted commercial TPS Eclipse™(version
15.6, Varian Medical Systems, Palo Alto, CA). The large
language model (LLM)-based agent was designed to
iteratively adjust treatment planning parameters within

---

<!-- Page 3 -->

YANG ET AL.
3 of 13
the inverse optimization space to meet clinical objectives
and enhance plan quality.
The agent interfaces directly with the Eclipse TPS
via the Eclipse Scripting Application Programming Inter-face (ESAPI), enabling programmatic access to the
treatment planning environment. Through ESAPI, the
agent can retrieve intermediate planning states (e.g.,
DVH metrics, objective function values) and modify
inverse planning constraints in a manner similar to
that of a human planner. This integration ensures that
all interactions occur within the native TPS environ-ment, maintaining consistency with clinical workﬂows
and eliminating discrepancies that may arise from sur-rogate optimization engines or approximated planning
platforms.
We validated the feasibility of the proposed method
by applying it to IMRT treatment planning for HN cancer,
a particularly challenging site due to the close proxim-ity of multiple critical OARs. The substantial anatomical
overlap between the planning target volume (PTV) and
nearby OARs necessitates complex, non-intuitive trade-off decisions during plan optimization. The agent was
tasked with analyzing the planning status and navigat-ing patient-speciﬁc trade-offs to optimize plan quality for
each case.Twenty HN patients received IMRT treatment
in our institution were retrospectively collected with insti-tutional IRB approval. The evaluation cohort consisted
predominantly of oropharyngeal cancers involving the
base of tongue or tonsil, with additional laryngeal and
nasopharyngeal cases. Several cases involved overlap-ping anatomical subsites, including oropharynx/larynx,
tonsil/supraglottic larynx, and tonsil/base of tongue. All
patients received the same prescription regimen: 70 Gy
to the boost planning target volume (PTVboost) and
44 Gy to the primary PTV (PTVprimary),delivered in 2 Gy
per fraction. Treatment was delivered using nine evenly
spaced 6 MV photon beams. Dose calculations for all
plans were performed using the Anisotropic Analytical
Algorithm (AAA) within the Eclipse. The clinical plans
were manually generated by certiﬁed dosimetrist and
the dose distribution was reviewed and approved by the
attending radiation oncologist prior to treatment deliv-ery.For automated plan generation,the same target and
OAR contours, as well as prescription dose levels and
beam arrangements, were used to ensure consistency
and enable direct comparison with the corresponding
clinical plans.
2.2
LLM-based agentic workﬂow for
automatic inverse planning
The central concept of the proposed workﬂow is to lever-age an LLM-based agent to iteratively reﬁne optimiza-tion objectives during the inverse treatment planning
process, with the goal of producing high-quality treat-ment plans (Figure 1). The workﬂow consists of two key
components. First, the LLM agent is designed to directly
interact with the TPS,allowing it to extract relevant plan-ning information and adjust plan parameters to guide
optimization. Second, informed by the current plan sta-tus, the agent applies its general reasoning capabilities
to propose clinically meaningful modiﬁcations that can
effectively improve overall plan quality.
To support the LLM’s decision-making, we modeled
the workﬂow after standard manual planning practice.
Clinically, planners iteratively adjust optimization con-straints based on key DVH-derived dosimetric endpoints
and objective-function feedback from the optimization
engine. Dosimetric endpoints indicate how well the cur-rent dose distribution satisﬁes clinical goals, while the
objective-function loss provides a quantitative measure
of constraint violation, with larger penalties indicating
greater deviation from the speciﬁed objectives.
Based on these metrics, an experienced planner can
derive several key insights:1 the degree of deviation
between the current plan and the prescribed clinical
goals;2 whether additional room exists for further plan
improvement; and3 which constraints to adjust and how
to do so efﬁciently to improve plan quality within minimal
iterations
Achieving this level of planning insight requires three
core capabilities:1 arithmetic proﬁciency to quantify
deviations from clinical goals;2 domain-speciﬁc under-standing of the optimization system to assess the
potential for further improvement;and3 reasoning ability
to interpret trends and current plan status in order to pro-pose targeted constraint adjustments that enhance plan
quality effectively and efﬁciently. Pretrained LLMs pos-sess strong general reasoning capabilities by default but
require external support to perform the arithmetic and
system-speciﬁc evaluation tasks necessary for effective
treatment planning.34 To address this,we propose a sys-tematic prompt framework that equips the LLM agent
with these capabilities (Figure 2).
For arithmetic tasks, we implemented an external
computation module to provide deterministic numer-ical summaries rather than relying on the language
model’s internal arithmetic capability. At each iteration,
the module explicitly computed deviations among the
current dosimetric endpoints, prescribed clinical goals,
and active objective-constraint settings. The full opti-mization history,including constraint settings,dosimetric
outcomes, and computed deviations from all previous
iterations, was then formatted as structured input to the
LLM. This design enabled the agent to condition its
decisions on quantitative evidence and temporal trends,
supporting more reliable and reproducible constraint
reﬁnement across iterations.
To enable the LLM agent to interpret the optimiza-tion environment,relevant domain information about the
inverse planning context was encoded into the prompt.
This included explanations of key elements such as the
deﬁnition,scale,and practical interpretation of the objec-tive function loss, as well as the relationship between
constraint deviations and the feasibility of
further

---

<!-- Page 4 -->

4 of 13
YANG ET AL.
FIGURE 1
LLM-based agentic workﬂow for automatic inverse planning. The upper panel illustrates the conventional manual planning
workﬂow, where a human planner iteratively reviews intermediate plan states and adjusts dose–volume constraints. The lower panel depicts the
proposed LLM-driven agentic workﬂow, designed to mimic the manual process. Guided by clinical objectives, prior knowledge of optimization
systems, and access to computational tools, the LLM leverages its general reasoning capability to analyze plan status and adapt constraints in a
human-like manner. At each iteration, structured chain-of-thought reasoning is applied to enhance decision quality and constraint reﬁnement.
dose reduction. In addition, heuristic guidance derived
from clinical planning experience was incorporated to
contextualize how changes in constraints are expected
to inﬂuence the optimization trajectory. By integrating
this information, the agent was able to assess the cur-rent plan state in a more informed manner, distinguish-ing between scenarios where meaningful improvement
remained achievable and those where further constraint
tightening would likely lead to diminishing returns or
compromise target coverage. This structured encoding
of domain knowledge allowed the LLM to translate qual-itative planning principles into actionable decisions dur-ing the iterative optimization process. Chain-of-thought
reasoning35 was employed to enhance the agent’s abil-ity to perform multistep decision-making, mirroring the
logical processes of a human planner. At each itera-tion, the LLM was prompted to explicitly articulate its
reasoning process before proposing new constraint val-ues. This structured reasoning encouraged the model
to consider clinical trade-offs, assess constraint viola-tions in context, and prioritize adjustments based on
trends observed across prior iterations. By decom-posing complex planning decisions into interpretable
steps, chain-of-thought prompting improved both the
transparency and accuracy of the agent’s constraint
reﬁnement.
With these supporting components, the LLM agent
was able to perform treatment planning in a reference-free setting, where no prior treatment plans were used
to train or ﬁne-tune the agent. Instead, a pretrained
LLM was directly employed to generate treatment plans
for all 20 patients, and the resulting plans were eval-uated against their corresponding clinically approved
reference plans.

---

<!-- Page 5 -->

YANG ET AL.
5 of 13
FIGURE 2
Prompting framework for LLM-based treatment plan optimization. The left panel shows the system prompt, which encodes
clinical priorities, optimization principles, and adjustment strategies. The right panel illustrates the iterative optimization prompt provided at each
step, including the current plan state, clinical objectives, and structured instructions that guide constraint updates. Together, this framework
enables stepwise, feedback-driven decision making for dose–volume constraint reﬁnement.
3
OPTIMIZATION SETUP
A total of 10 key structures were included in the opti-mization process:the primary and boost planning target
volumes (PTVprimary and PTVboost), along with eight
OARs: the left and right parotid glands, oral cavity, lar-ynx, pharynx, spinal cord (including a 5 mm margin),
brainstem, and mandible.
For the parotids, oral cavity, larynx, and pharynx,
patient-speciﬁc median dose objectives were deﬁned
by the attending radiation oncologist. These values
reﬂect the physician’s clinical guidelines, informed by
anatomical considerations and patient-speciﬁc factors,
and serve as guiding references rather than strict con-straints. In some cases, no speciﬁc numeric objective
was assigned to certain structures; in such instances,
the LLM agent was expected to exercise indepen-dent qualitative judgment regarding how much spar-ing could be achieved without compromising target
coverage.
In contrast,hard constraints were applied to the spinal
cord (with margin),brainstem,and mandible,with explicit
maximum dose limits intended to ensure protection of
critical structures and minimize the risk of severe toxicity.
These constraints were expected to be strictly enforced
during optimization.

---

<!-- Page 6 -->

6 of 13
YANG ET AL.
The clinical objective values for each patient were pro-vided to the LLM agent as guidance.However,the agent
was not expected to simply replicate these objectives
in the optimization engine. Rather, it was tasked with
meeting or improving upon the clinical goals when possi-ble, identifying opportunities for enhanced OAR sparing
without compromising target coverage or violating hard
constraints.
During the iterative optimization process, the agent
was permitted to adjust the dose values of all OAR-related optimization constraints.The agent operated in a
continuous action space,meaning that the magnitude of
each constraint modiﬁcation was determined adaptively
by the LLM based on the current dosimetric outcome,
clinical goal deviations,and prior optimization history.No
predeﬁned step size, discrete adjustment level, or ﬁxed
constraint-update interval was imposed.
3.1
Plan evaluation
Plan quality was quantitatively assessed by comparing
the LLM-generated plans with their corresponding man-ually generated and clinically approved plans.To ensure
comparability, the generated plans were ﬁrst normal-ized such that at least 95% of the volumes of both
the primary and boost PTVs received their respective
prescription doses.Following normalization,a set of clin-ically relevant dosimetric metrics was extracted from
each plan for statistical analysis.
The evaluated endpoints included the plan-wide max-imum dose, the median doses to the bilateral parotid
glands, oral cavity, larynx, and pharynx, as well as
the maximum doses to critical structures such as the
spinal cord (including a 5 mm margin), brainstem, and
mandible. In addition to these dose-based metrics, con-formity and homogeneity of target coverage were also
assessed. The Conformity Index (CI)36 was computed
as the ratio of the volume covered by the prescription
dose (VPre) to the volume of the planning target (VPTV),
CI = VPre
VPTV
while the Homogeneity Index (HI)37 was calculated
using the formula
HI = D2 −D98
Dpre
where D2 and D98 represent the doses received by 2%
and 98% of the boost PTV, respectively, and Dpre is the
prescription dose.
To evaluate statistical differences between the LLM-generated and clinical plans, a nonparametric Wilcoxon
Signed-Rank test was applied to each dosimetric end-point, using a signiﬁcance threshold of p < 0.05.
3.2
Experimental design
We utilized two state-of-the-art language models, GPT-4.1 and GPT-4.1-mini, to validate the efﬁcacy of the
proposed workﬂow. GPT-4.1 represents a frontier in
OpenAI’s large-scale reasoning model development,
offering strong performance across complex multistep
reasoning, mathematical analysis, and domain adap-tation tasks. GPT-4.1-mini, while a smaller and more
computationally efﬁcient variant, retains core reason-ing capabilities but with reduced inference cost and
latency. The choice of these two models allows us
to benchmark performance across different capacity
regimes:GPT-4.1 serving as a high-ﬁdelity upper bound
for reasoning quality, and GPT-4.1-mini demonstrating
the feasibility of deploying the workﬂow under more
practical computational budgets.
In addition, we designed an ablation study to exam-ine the role of optimization priors in enabling suc-cessful application of the workﬂow. Speciﬁcally, the
LLM-based agent was tested under two conﬁgura-tions: with optimization priors (including the expected
numerical ranges of optimization constraints, tunable
parameters, and their directional inﬂuence on dose dis-tribution) and without such priors. This design allows
us to isolate the contribution of priors in structuring the
agent’s reasoning process and guiding constraint reﬁne-ment. By comparing the agent’s behavior across these
conditions, we can assess whether domain-speciﬁc
grounding is essential for the LLM to successfully
conduct automatic inverse planning,as opposed to rely-ing solely on general reasoning ability. Apart from the
selection of language models and the ablation of opti-mization priors, all prompts, decision logic, stopping
criteria, and update rules were ﬁxed prior to evalua-tion. No case-speciﬁc or inter-testing adjustments were
made during testing, thereby ensuring that the reported
results reﬂect the generalizability of the ﬁnalized work-ﬂow rather than iterative tuning on the evaluation
cohort.
4
RESULTS
4.1
Dosimetric endpoints’ comparison
The inter-group dosimetric comparison is summarized
in Table 1. Both GPT-4.1 and GPT-4.1-mini with access
to optimization priors (GPT-4.1-WP and GPT-4.1-mini-WP) generated plans of clinically comparable quality,
with minimal variation in target coverage and overall
OAR sparing relative to the clinical reference. GPT-4.1-WP achieved the most favorable numerical performance
across the majority of evaluated metrics, reﬂecting its
stronger reasoning capacity and efﬁciency in conducting
treatment planning. Importantly, the absence of opti-mization priors resulted in a marked deterioration in

---

<!-- Page 7 -->

YANG ET AL.
7 of 13
TABLE 1
Comparison of clinical plans with LLM-generated plans under different conﬁgurations. Reported values represent mean
(±standard deviation) for key dosimetric metrics across all patients. Results are shown for GPT-4.1 and GPT-4.1-mini, with (WP) and without
(WOP) access to optimization priors. Dmax: the maximum dose within the structure; D50: the median dose within the structure; CI:conformity
index; HI: homogeneity index. For each metric, the optimal value is highlighted in bold.
Clinical
GPT-4.1-WP
GPT-4.1-WOP
GPT-4.1-mini-WP
GPT-4.1-mini-WOP
Plan Dmax (Gy)
76.22(±1.44)
74.53(±1.48)
74.17(±1.20)
74.19(±1.07)
73.87(±0.93)
Brainstem Dmax (Gy)
22.13(±6.65)
24.56(±7.21)
27.57(±7.27)
24.21(±6.63)
28.08(±7.26)
Cord + 5 mm Dmax (Gy)
44.91(±2.82)
44.46(±3.47)
48.87(±3.03)
44.58(±3.97)
49.59(±3.06)
Mandible Dmax (Gy)
72.06(±6.94)
70.86(±6.94)
71.66(±6.69)
71.17(±6.96)
71.62(±6.42)
Left Parotid D50 (Gy)
22.66(±11.22)
19.21(±3.09)
23.18(±3.97)
21.93(±5.71)
22.99(±3.92)
Right Parotid D50 (Gy)
22.52(±10.17)
20.47(±3.64)
24.94(±3.75)
20.70(±5.24)
25.42(±5.97)
Oral Cavity D50 (Gy)
36.14(±12.44)
34.95(±10.98)
38.48(±9.09)
33.26(±11.45)
39.41(±9.88)
Larynx D50 (Gy)
33.16(±14.42)
29.43(±8.02)
36.24(±9.36)
31.29(±9.96)
37.83(±11.49)
Pharynx D50 (Gy)
47.54(±11.50)
39.85(±9.62)
49.18(±7.20)
44.37(±9.04)
49.43(±8.34)
PTVprimary CI
1.88(±0.29)
1.82(±0.17)
1.92(±0.19)
1.83(±0.17)
1.93(±0.17)
PTVboost CI
1.39(±0.19)
1.18(±0.10)
1.17(±0.09)
1.17(±0.09)
1.16(±0.09)
PTVboost HI
0.061(±0.021)
0.062(±0.021)
0.059(±0.020)
0.058(±0.013)
0.055(±0.019)
planning performance: both GPT-4.1 and GPT-4.1-mini
produced plans with signiﬁcantly worse OAR sparing
in the condition without access to optimization priors
(WOP), as indicated by elevated OAR doses, compared
with their prior-informed counterparts. Although GPT-4.1-mini-WOP yielded slightly lower plan maximum
dose and improved conformity indices, these apparent
gains stemmed from inadequate OAR protection and
thus represent an unfavorable trade-off from a clinical
perspective.
Based on the comparative evaluation, GPT-4.1-WP
was selected as the primary model for subsequent
analyses, given its consistently superior dosimetric per-formance and reasoning stability. The distribution of
endpoints for clinical plans and GPT-4.1-WP–generated
plans are shown in Figure 3.GPT-4.1-WP plans demon-strated lower median values and shorter interquar-tile ranges for the target conformity index, indicating
more consistent target coverage. For parotid spar-ing, clinical plans showed wider variability, with some
cases exhibiting high median doses, whereas GPT-4.1-WP achieved more consistent dose reduction across
patients. This discrepancy arises because, in cases
with substantial parotid overlap with the target, physi-cians sometimes omit explicit numerical constraints and
instead provide only general guidance to “minimize”
dose, leading planners to prioritize the protection of
other OARs. In contrast, even without speciﬁc parotid
constraints, the LLM-agent consistently pursued parotid
sparing although moderately and demonstrated reli-able improvements across the test cohort. For other
OARs, GPT-4.1-WP plans achieved sparing compara-ble to that of clinical plans, maintaining dose levels
within acceptable ranges without compromising target
coverage.
TABLE 2
Clinical objectives for a representative example case.
OARs
Dose (Gy)
Volume
(absolute or %)
Right parotid
30–35
Median
Left parotid
16
Median
Oral cavity
35
Median
Larynx
25–30
Median
Pharynx
Minimize
Cord + 5 mm
45
Max
Brainstem
25
Max
Mandible
70
Max
4.2
Case study and agent reasoning
The clinical objectives for a representative sample case
are summarized in Table 2. The objectives are hetero-geneous in nature: some are expressed as absolute
dose limits, others as dose ranges, while certain struc-tures have no explicit numerical objectives. For these
latter cases, the directive “minimize” indicates that the
planner should achieve the lowest dose reasonably
achievable. By providing these clinical objectives to the
LLM-based planning agent, we aim for it to interpret
and utilize them in a manner similar to experienced
human planners, treating them as reference guidelines
and a starting point rather than the ending point, while
ultimately striving to achieve optimal plan quality.
The progression of optimization objective adjust-ments is illustrated in Figure 4. At Step 0, the LLM
initialized the optimization by selecting constraint values
close to the clinical goals to accelerate convergence.For
structures with range-based objectives,the agent chose

---

<!-- Page 8 -->

8 of 13
YANG ET AL.
FIGURE 3
Distribution of dosimetric endpoints for GPT-4.1-WP–generated plans compared with clinical plans. CI: conformity index; HI:
homogeneity index; D50:median dose. Asterisks (∗) indicate statistically signiﬁcant differences between groups (p < 0.05).

---

<!-- Page 9 -->

YANG ET AL.
9 of 13
FIGURE 4
Planning log for the example case. Left panel: trajectories of dose constraints (solid lines) and attained dosimetric endpoints
(dashed lines with markers) across optimization steps. Right panels: evolution of DVHs. Step 0 shows the initial plan optimized with PTV
constraints only. In subsequent steps, dashed lines indicate the DVHs from the previous step, solid lines represent the updated DVHs, and the
shaded regions highlight inter-step DVH changes.
values at the boundary. For the pharynx, which lacked
an explicit numerical objective,the LLM selected a start-ing point of 45 Gy median dose,reasoning that this value
was “well below the current dose,but not so low as to risk
infeasibility.”After applying the ﬁrst set of constraints,the
pharynx showed a favorable dose response, prompting
the agent to further tighten sparing.
In general,the LLM adopted a strategy of using larger
step sizes in the early stages to probe the sparing poten-tial of each structure, followed by smaller step sizes in
later stages for ﬁne-tuning and to avoid oversparing. For
the mandible, the clinical goal was Dmax < 70Gy. The
agent attempted to lower the optimization constraint to
58 Gy in pursuit of the clinical objective; however, the
attained dose plateaued around 70 Gy and was accom-panied by a large increase in the objective function loss.
From this history,the LLM reasoned that “Previous steps
show that lowering the constraint further increases vio-lation and loss,and actual dose is not decreasing much.
This suggests that further sparing is difﬁcult and may
compromise PTV coverage.” Consequently, the agent
relaxed the mandible constraint to preserve target cov-erage. A similar trend was observed for the brainstem
and cord+5 mm.
For the remaining OARs, the agent continued to
push sparing in response to positive dose reductions,
while gradually decreasing the adjustment step size
as convergence was approached. Both the attained
dose trajectories and the DVH variations conﬁrm that
the LLM agent effectively and efﬁciently improved plan
quality within only a few optimization steps, guided by
structured and transparent reasoning.
The isodose distribution of the LLM-generated plan
and the clinical plan is shown in Figure 5. Both plans
achieved adequate coverage of the boost PTV and pri-mary PTV, as evidenced by the 70.0 Gy and 44.0 Gy

---

<!-- Page 10 -->

10 of 13
YANG ET AL.
FIGURE 5
Comparison of isodose distributions between the GPT-4.1-WP–generated plan (left) and the clinical reference plan (right). Red
segment: boost PTV; orange segment: primary PTV.
isodose lines in the axial and sagittal views. In the
axial slices of the top row, effective spinal cord spar-ing is evident in GPT-4.1-WP plan: the 33 Gy isodose
line encircles the cord, highlighting a sharp dose fall-off
around this critical structure. A similar pattern of dose
fall-off and sparing is observed for the larynx in the axial
views of the second row.
In the coronal views (bottom row), both the LLM-generated and clinical plans demonstrate good confor-mity of high-dose regions to the target volumes, with
the 70.0 Gy and 73.5 Gy isodose lines closely wrapping
around the boost PTV.The dose fall-off toward adjacent
OARs is well preserved in both plans. In the GPT-4.1-WP plan, the parotid glands exhibit a steeper gradient
of intermediate isodose lines, suggesting potential for
improved sparing without compromising PTV coverage.
Overall, the alignment of isodose lines between the
two plans indicates that the LLM agent was capable
of reproducing clinically acceptable dosimetric trade-offs. While target coverage was comparable between
the clinical and GPT-4.1-WP plans, the LLM-generated
plan demonstrated sharper dose gradients around the
spinal cord and larynx. In contrast, dose distributions
around the mandible and brainstem showed minimal
divergence between the two plans, reﬂecting the limited
sparing potential without compromising target coverage.
5
DISCUSSION
In this study,we developed and validated an LLM-driven
workﬂow for automated IMRT treatment planning within

---

<!-- Page 11 -->

YANG ET AL.
11 of 13
a clinical TPS (Eclipse™, Varian Medical Systems). In
this framework,the LLM agent functions as an intelligent
planning assistant that performs iterative and labor-intensive optimization tasks. In contrast to prior study38
that relied on in-house research platforms, embed-ding the agent directly into a clinical-grade system
enhances both generalizability and translational poten-tial. Furthermore, by constraining the agent to the same
information available to human planners and restricting
its actions to the parameter adjustment space routinely
used in practice, we enhanced clinical applicability and
interpretability.
A notable strength of this work is that the experiments
were performed in a reference-free manner.Unlike data-intensive methods such as knowledge-based planning
or deep learning–based dose prediction, our workﬂow
does not require curated historical treatment plans.This
is an important step toward generalizable AI-driven plan-ning, particularly for centers where access to large,
high-quality training datasets may be limited. Wang
et al.39 have previously demonstrated a few-shot LLM-based planning approach in lung and cervical cancer,
showing feasibility when prior plans are provided. How-ever,similar to prior work,38 these approaches introduce
dependencies on the availability, quality, and represen-tativeness of historical plans. In practice, this raises
important questions regarding the required dataset size
and diversity, as well as the effort needed to maintain
such datasets under evolving clinical guidelines. In con-trast,our approach eliminates reliance on historical plan
datasets and instead leverages the intrinsic reasoning
capability of LLMs within a minimal and streamlined
workﬂow. By doing so, the proposed framework reduces
potential biases associated with reference data and pro-vides a more generalizable and adaptable pathway for
LLM-driven treatment planning across diverse clinical
environments.
The results also underscore a critical insight: while
LLMs exhibit strong general reasoning capabilities, their
clinical utility depends heavily on the information pro-vided. One key component is the interpretation of
clinical objectives. In our institution, clinical dose objec-tives are determined by the attending physician based
on patient assessment and prior experience. These
objectives often represent reference values rather than
strictly achievable endpoints. For an LLM agent to make
clinically relevant decisions, it must be guided to inter-pret these objectives as ﬂexible reference points rather
than absolute targets, mirroring the approach of experi-enced human planners. Importantly, practices may vary
across institutions depending on local clinical guidelines
and physician preferences, and thus institution-speciﬁc
instructions must be provided to ensure that LLM-driven
decisions remain clinically relevant.
A clear understanding of the optimization engine
is also essential for successful treatment planning.
Because treatment planning is highly domain-speciﬁc,
substantial variability in plan quality can arise from
differences in planner experience. Much of this exper-tise stems from an implicit knowledge of how the
TPS-speciﬁc optimization engine responds to constraint
settings. For example, since the Eclipse engine is driven
by a quadratic loss function, effective optimization typi-cally requires setting constraints lower than the desired
dose to create a driving force for sparing. The extent of
this offset depends on available dosimetric trade-offs
and is not intuitive without prior planning experience.
Such “hidden rules”are not encoded in the LLM a priori,
yet are critical for clinically meaningful outcomes. Clear
and structured provision of this knowledge is therefore
essential to enable effective autonomous planning, as
demonstrated by our results.
By establishing and validating this reference-free
workﬂow in a commercial TPS, we demonstrate that
LLMs have strong potential to be translated into diverse
institutional settings without the need for extensive train-ing data or custom expert systems which have been
and will continue to be the hurdle of developing high
quality AI systems in medical domain. This could help
alleviate the burden on high-volume centers and pro-vide advanced planning support to smaller centers with
limited resources. Nevertheless, although the overall
framework is generalizable, certain components, par-ticularly prompt conﬁgurations that encode institutional
objectives, clinical guidelines, and system-speciﬁc opti-mization behaviors, may require adaptation to local
practice patterns and TPSs.
At the same time, while the proposed framework
demonstrates the technical feasibility of LLM-driven
treatment planning, several aspects required for clinical
deployment have not been fully addressed. The cur-rent evaluation is limited to head-and-neck (HN) IMRT
cases, and further validation across diverse disease
sites, anatomical complexities, and planning modalities
is necessary to establish robustness and generalizabil-ity. In addition, systematic investigation of failure modes,
including the identiﬁcation of suboptimal or unsafe plan-ning outcomes, remains an important area for future
work. Quantitative assessment of planning efﬁciency,
such as end-to-end planning time and computational
cost, was not comprehensively evaluated in this study
and warrants further investigation.
6
CONCLUSION
In this study, we proposed a generalizable workﬂow that
leverages an LLM-based agent to perform inverse treat-ment planning for IMRT within a commercial TPS in
a reference-free setting. By iteratively extracting and
evaluating the planning status, the agent adjusted con-straints by reasoning to align with clinical objectives
and achieve the desired dose distribution. Our results
demonstrate that the LLM agent can efﬁciently gener-

---

<!-- Page 12 -->

12 of 13
YANG ET AL.
ate treatment plans with consistent quality,underscoring
its potential for integration into clinical practice for
autonomous radiotherapy planning.
ACKNOWLEDGMENTS
The authors have nothing to report.
FUNDING INFORMATION
This project was supported by Varian Master Research
Agreement Grant and AAPM/RSNA Doctoral Graduate
Fellowship
CONFLICT OF INTEREST STATEMENT
The authors declare no conﬂicts of interest.
REFERENCES
1. Barton MB, Jacob S, Shaﬁq J, et al. Estimating the demand for
radiotherapy from the evidence: a review of changes from 2003
to 2012. Radiother Oncol. 2014;112(1): 140-144. doi:10.1016/j.
radonc.2014.03.024
2. Delaney G, Jacob S, Featherstone C, Barton M. The role of
radiotherapy in cancer treatment: estimating optimal utilization
from a review of evidence-based clinical guidelines. Cancer.
2005;104(6):1129-1137. doi:10.1002/cncr.21324
3. Zhu H, Chua MLK, Chitapanarux I, et al. Global radiotherapy
demands and corresponding radiotherapy-professional work-force requirements in 2022 and predicted to 2050: a population-based study.Lancet Glob Health.2024;12(12):e1945-e53.doi:10.
1016/S2214-109X(24)00355-3
4. Blackler N, Bradley KE, Kelly C, Murphy S, Cross C, Kirby M.
A national survey of the radiotherapy dosimetrist workforce in
the UK. Br J Radiol. 2022;95(1139):20220459. doi:10.1259/bjr.
20220459
5. Newhauser WD,Gress DA,Mills MD,et al.Medical physics work-force in the United States. J Appl Clin Med Phys. 2022;23(Suppl
1):e13762. doi:10.1002/acm2.13762. Suppl 1.
6. Lievens Y, Defourny N, Coffey M, et al. Radiotherapy stafﬁng in
the European countries:ﬁnal results from the ESTRO-HERO sur-vey. Radiother Oncol. 2014;112(2):178-186. doi:10.1016/j.radonc.
2014.08.034
7. Berry SL, Boczkowski A, Ma R, Mechalakos J, Hunt M. Inter-observer variability in radiation therapy plan output: results of
a single-institution study. Pract Radiat Oncol. 2016;6(6):442-449.
doi:10.1016/j.prro.2016.04.005
8. Kubo K, Monzen H, Ishii K, et al. Inter-planner variation in
treatment-plan quality of plans created with a knowledge-based
treatment planning system. Physica Medica. 2019;67:132-140.
doi:10.1016/j.ejmp.2019.10.032
9. Yuan L, Ge Y, Lee WR, Yin FF, Kirkpatrick JP, Wu QJ. Quan-titative analysis of the factors which affect the interpatient
organ-at-risk dose sparing variation in IMRT plans. Med Phys.
2012;39(11):6868-6878. doi:10.1118/1.4757927
10. Nguyen D, Jia X, Sher D, et al. 3D radiotherapy dose prediction
on head and neck cancer patients with a hierarchically densely
connected U-net deep learning architecture. Physics in medicine
& Biology. 2019;64(6):065020. doi:10.1088/1361-6560/ab039b
11. Nguyen D, Long T, Jia X, et al. A feasibility study for predicting
optimal radiation therapy dose distributions of prostate cancer
patients from patient anatomy using deep learning. Sci Rep.
2019;9(1):1076. doi:10.1038/s41598-018-37741-x
12. Li X, Zhang J, Sheng Y, et al. Automatic IMRT planning via
static ﬁeld ﬂuence prediction (AIP-SFFP): a deep learning algo-rithm for real-time prostate treatment planning. Phys Med Biol.
2020;65(17):175014. doi:10.1088/1361-6560/aba5eb
13. Li X, Sheng Y, Wu QJ, et al. Clinical commissioning and intro-duction of an in-house artiﬁcial intelligence (AI) platform for
automated head and neck intensity modulated radiation ther-apy (IMRT) treatment planning. J. Appl. Clin. Med. Phys. 2024;26:
e14558.
14. Yang D,Murr C,Li X,et al.Understanding and modeling human-AI
interaction of artiﬁcial intelligence tool in radiation oncology clinic
using deep neural network: a feasibility study using three year
prospective data. Physics in Medicine and Biology. 2024;69(22).
doi:10.1088/1361-6560/ad8e29
15. Boylan C, Rowbottom C. A bias-free, automated planning
tool for technique comparison in radiotherapy-application to
nasopharyngeal carcinoma treatments. J. Appl. Clin. Med. Phys..
2014;15(1): 213-225. doi:10.1120/jacmp.v15i1.4530
16. Xhaferllari I, Wong E, Bzdusek K, Lock M, Chen JZ. Automated
IMRT planning with regional optimization using planning scripts.
J. Appl. Clin. Med. Phys.. 2013;14(1):176-191. doi:10.1120/jacmp.
v14i1.4052
17. Yan H, Yin FF, Guan H, Kim JH. Fuzzy logic guided inverse treat-ment planning. Medical physics. 2003;30(10):2675-2685. doi:10.
1118/1.1600739
18. Krayenbuehl J, Di Martino M, Guckenberger M, Andratschke N.
Improved plan quality with automated radiotherapy planning for
whole brain with hippocampus sparing: a comparison to the
RTOG 0933 trial. Radiat. Oncol. 2017;12:1-7.
19. Breedveld S, Craft D, van Haveren R, Heijmen B. Multi-criteria
optimization and decision-making in radiotherapy. European
Journal of Operational Research. 2019;277(1):1-19. doi:10.1016/
j.ejor.2018.08.019
20. Müller BS, Shih HA, Efstathiou JA, Bortfeld T, Craft D. Multicrite-ria plan optimization in the hands of physicians: a pilot study in
prostate cancer and brain tumors. Radiat. Oncol. 2017;12:1-11.
21. Wala J, Craft D, Paly J, Zietman A, Efstathiou J. Maximiz-ing dosimetric beneﬁts of IMRT in the treatment of localized
prostate cancer through multicriteria optimization planning. Med-ical Dosimetry. 2013;38(3):298-303. doi:10.1016/j.meddos.2013.
02.012
22. Ghandour S, Matzinger O, Pachoud M. Volumetric-modulated
arc therapy planning using multicriteria optimization for localized
prostate cancer. J. Appl. Clin. Med. Phys.. 2015;16(3):258-269.
doi:10.1120/jacmp.v16i3.5410
23. Shen C, Chen L, Gonzalez Y, Jia X. Improving efﬁciency of train-ing a virtual treatment planner network via knowledge-guided
deep reinforcement learning for intelligent automatic treat-ment planning of radiotherapy. Med Phys. 2021;48(4):1909-1920.
doi:10.1002/mp.14712
24. Gao Y, Shen C, Jia X, Kyun Park Y. Implementation and eval-uation of an intelligent automatic treatment planning robot for
prostate cancer stereotactic body radiation therapy. Radiother
Oncol. 2023;184:109685. doi:10.1016/j.radonc.2023.109685
25. Zhang J,Wang C,Sheng Y,et al.An Interpretable Planning Bot for
Pancreas Stereotactic Body Radiation Therapy.Int J Radiat Oncol
Biol Phys. 2021;109(4):1076-1085. doi:10.1016/j.ijrobp.2020.10
26. Yang D,Wu X,Li X,et al.Automated treatment planning with deep
reinforcement learning for head-and-neck (HN) cancer intensity
modulated radiation therapy (IMRT). Physics in Medicine and
Biology. 2024;70(1). doi:10.1088/1361-6560/ad965d
27. Yang D, Li X, Yoo S, et al. A reinforcement learning approach to
automate breast radiation therapy treatment planning using elec-tronic compensation (ECOMP). International Journal of Radiat.
Oncol, Biology, Physics. 2024;120(2):S63. doi:10.1016/j.ijrobp.
2024.07.106
28. Hrinivich WT, Lee J. Artiﬁcial intelligence-based radiotherapy
machine parameter optimization using reinforcement learning.
Med Phys. 2020;47(12): 6140-6150. doi:10.1002/mp.14544
29. Thirunavukarasu AJ, Ting DSJ, Elangovan K, Gutierrez L, Tan
TF, Ting DSW. Large language models in medicine. Nat Med.
2023;29(8):1930-1940. doi:10.1038/s41591-023-02448-8

---

<!-- Page 13 -->

YANG ET AL.
13 of 13
30. Zhao WX, Zhou K, Li J, et al. A survey of large language models.
arXiv preprint arXiv:230318223. 2023;1(2).
31. Wei J, Tay Y, Bommasani R, et al. Emergent abilities of large
language models. arXiv preprint arXiv:220607682. 2022.
32. Mann B, Ryder N, Subbiah M, et al. Language models are few-shot learners. arXiv preprint arXiv:200514165. 2020;1(3):3.
33. Wei J, Bosma M, Zhao VY, et al. Finetuned language models are
zero-shot learners. arXiv preprint arXiv:210901652. 2021.
34. Achiam J, Adler S, Agarwal S, et al. Gpt-4 technical report. arXiv
preprint arXiv:230308774. 2023.
35. Wei J,Wang X,Schuurmans D,et al.Chain-of-thought prompting
elicits reasoning in large language models. Advances in neural
information processing systems. 2022;35:24824-24837. doi:10.
52202/068431-1800
36. Feuvret L, Noël G, Mazeron J-J, Bey P. Conformity index: a
review. International Journal of Radiat. Oncol* Biology* Physics.
2006;64(2):333-342. doi:10.1016/j.ijrobp.2005.09.028
37. Kataria T, Sharma K, Subramani V, Karrthick K, Bisht SS. Homo-geneity index:an objective tool for assessment of conformal radi-ation treatments.Journal of medical physics.2012;37(4):207-213.
doi:10.4103/0971-6203.103606
38. Liu S, Pastor-Serrano O, Chen Y, et al. Automated radiother-apy treatment planning guided by GPT-4Vision. Phys Med Biol.
2025;70(15): 155002. doi:10.1088/1361-6560/adf02c
39. Wang Q, Wang Z, Li M, et al. A feasibility study of automating
radiotherapy planning with large language model agents. Phys
Med Biol. 2025;70(7). doi:10.1088/1361-6560/adbff1
How to cite this article: Yang D, Wu X, Xie Y,
et al. Reference-Free large language model
agents for physician-guided radiotherapy
treatment planning. Med Phys. 2026;53:e70592.
https://doi.org/10.1002/mp.70592

---
