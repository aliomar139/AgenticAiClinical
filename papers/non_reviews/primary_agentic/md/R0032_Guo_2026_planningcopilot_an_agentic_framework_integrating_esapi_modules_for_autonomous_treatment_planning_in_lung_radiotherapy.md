---
title: "PlanningCopilot: An agentic framework integrating ESAPI modules for autonomous treatment planning in lung radiotherapy."
first_author: "Guo"
year: 2026
doi: "10.1002/mp.70665"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0032_Guo_2026_planningcopilot_an_agentic_framework_integrating_esapi_modules_for_autonomous_treatment_planning_in_lung_radiotherapy.pdf"
total_pages: 10
---

# PlanningCopilot: An agentic framework integrating ESAPI modules for autonomous treatment planning in lung radiotherapy.

**Authors/First Author:** Guo  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1002/mp.70665  
**Source PDF:** [R0032_Guo_2026_planningcopilot_an_agentic_framework_integrating_esapi_modules_for_autonomous_treatment_planning_in_lung_radiotherapy.pdf](../pdf/R0032_Guo_2026_planningcopilot_an_agentic_framework_integrating_esapi_modules_for_autonomous_treatment_planning_in_lung_radiotherapy.pdf)

---

<!-- Page 1 -->

Received: 10 April 2026
Revised: 11 August 2026
Accepted: 12 August 2026
DOI: 10.1002/mp.70665
RESEARCH ARTICLE
PlanningCopilot: An agentic framework integrating ESAPI
modules for autonomous treatment planning in lung
radiotherapy
Hao Guo
Zipai Wang
Tenzin Kunkyab
Yang Lei
Robert Samstein
Kenneth E. Rosenzweig
Ming Chao
Tian Liu
Jiahan Zhang
Junyi Xia
Department of Radiation Oncology, Icahn
School of Medicine at Mount Sinai, New York,
New York, USA
Correspondence
Hao Guo, Department of Radiation Oncology,
Icahn School of Medicine at Mount Sinai, NY
10029, USA.
Email: hao.guo@mountsinai.org
Abstract
Background: Consistently generating clinically acceptable plans without
human intervention remains a challenge in radiotherapy. Rule-based automa-tion provides deterministic execution, and knowledge-based planning (KBP)
provides statistical dose estimation, but both often require manual reﬁnement.
Large language models (LLMs) offer clinical reasoning capability, but effective
autonomous planning also requires a mechanism to execute complex planning
actions within the treatment planning system (TPS).
Purpose: To develop and evaluate PlanningCopilot, an agentic system that
utilizes the reasoning capability of LLM and a validated Eclipse Scripting
API (ESAPI) optimization module integrating KBP initialization (“PlanAct”) to
autonomously generate treatment plans.This study evaluates the system’s abil-ity to produce clinically acceptable plans for locally advanced non-small cell
lung cancer (LA-NSCLC) and assesses its potential to reﬁne performance by
self-learning.
Methods: PlanningCopilot was implemented as a multi-agent framework linked
to the TPS through PlanAct API. It comprises four specialized GPT-4.1 agents
that iteratively interact with the TPS: (1) an Evaluator agent that accesses the
plan and generates plan quality reports, (2) a Supervisor agent that validates
these reports before passing them to a Planner agent, (3) the Planner agent
that executes initialization and optimization tasks through PlanAct API and plan-ning guidelines,and (4) an optional Learner agent that synthesizes optimization
history into Planner-facing prompt addendums. We retrospectively analyzed
62 patients with conventionally fractionated LA-NSCLC and compared origi-nal clinical plans with autonomous plans with and without the Learner agent.
Measurement-based patient-speciﬁc quality assurance (PSQA) was performed
on the ﬁrst 21 autonomous IMRT plans in planning order.
Results: All autonomous plans met clinical dosimetric requirements, includ-ing those not achieved in the clinical plans and KBP (RapidPlan) plans.
Paired Wilcoxon signed-rank tests showed no signiﬁcant differences between
autonomous and clinical plans for Lungs Dmean (p = 0.371), Lungs V20Gy
(p = 0.449), Lungs V5Gy (p = 0.309), Heart D50% (p = 0.175), Esophagus Dmean
(p = 0.750), Spinal Cord D0.03cc (p = 0.422), and Plan D0.03cc (p = 0.941). Fur-thermore, autonomous plans achieved signiﬁcantly lower Esophagus D0.03cc
(p = 0.027). Compared with RapidPlan initialization, PlanningCopilot improved
All rights reserved, including rights for text and data mining and training of artiﬁcial intelligence technologies or similar technologies.
© 2026 American Association of Physicists in Medicine.
Med Phys. 2026;53:e70665.
wileyonlinelibrary.com/journal/mp
1 of 10
https://doi.org/10.1002/mp.70665

---

<!-- Page 2 -->

2 of 10
GUO ET AL.
multiple dosimetric endpoints, including Lungs Dmean (p < 0.001), Lungs V20Gy
(p < 0.001), Lungs V5Gy (p = 0.004), Heart D50% (p = 0.037), and Plan
D0.03cc (p < 0.001), with the cost of higher Esophagus Dmean (p < 0.001) and
Esophagus D0.03cc (p < 0.001). In a subset of 18 cases requiring at least two
iterations, applying Learner-derived knowledge reduced required iterations by
an average of 11.8% while maintaining comparable plan quality (p > 0.05). All
21 autonomous IMRT plans passed measurement-based PSQA.
Conclusion: PlanningCopilot enables autonomous generation of clinically
acceptable and deliverable treatment plans for LA-NSCLC. It consistently
satisﬁes clinical dosimetric requirements across varying anatomical complex-ities and improves optimization efﬁciency through self-learning from prior
optimization history.
KEYWORDS
ESAPI, knowledge-based planning, large language model
1
INTRODUCTION
Lung cancer remains the leading cause of cancer-related mortality worldwide.1 Among its forms, locally
advanced non-small cell lung cancer (LA-NSCLC) is par-ticularly challenging for radiation oncologists to manage.
The primary difﬁculty is critical organs-at-risk (OARs),
such as the lungs, esophagus, heart, and spinal cord,2,3
are near planning target volume (PTV) where we need
to deliver high, curative doses (often 60–66 Gy).2,3 In
traditional treatment planning, dosimetrists rely on trial
and error by manually adjusting dose objectives and
priorities, following the guiding principle of “As Low
As Reasonably Achievable”.4 This manual workﬂow is
labor-intensive and the ﬁnal plan quality often depends
heavily on the planner’s individual skill.5,6 Automa-tion was demonstrated to standardize plan quality and
speed up the workﬂow, with a goal that every patient
gets an optimized plan with less dependence on the
planner.6,7
Previous automation approaches have had progress
on uncomplicated cases.8 Early methods used rule-based scripts based on the Eclipse Scripting API
(ESAPI). These
methods
worked
for simple, rou-tine cases but lack the ﬂexibility to handle complex
anatomies that require patient-speciﬁc adjustments.8,9
Subsequent innovations in knowledge-based planning
(KBP) utilized statistical models to predict achievable
dose-volume histograms (DVHs) from prior plans.10,11
While KBP signiﬁcantly narrowed the optimization
search space, it often required manual “steering” to
handle difﬁcult tradeoffs. Meanwhile, the quality of the
training data is key for KBP’s DVH predictions.12–14 Gen-erative AI and large language models (LLMs) offer a new
path.15,16 Unlike statistical models that simply forecast
achievable DVHs, LLMs can reason, and understand
clinical protocols,and use tools to interact with treatment
planning systems (TPS). However, LLM agents often
struggle to turn good clinical intentions into anticipated
DVH changes.17–22 They might understand what needs
to happen, but they lack the dexterity to make it happen
within the TPS, leading to plans that do not quite meet
clinical standards.17–22
The missing link is how expert humans work. When
an optimization fails to yield acceptable dosimetric out-comes,an expert planner does not rely solely on adjust-ing numerical parameters in TPS’s optimizer; rather,
they create new “auxiliary contours” to control dose
from spilling into sensitive areas and precisely improve
conformity. Existing automation tools have struggled to
replicate this dynamic behavior, particularly in complex
geometries.19,20 They either lack the “hands”(the execu-tion capacity) to draw these structures (via scripts) or the
“brain” (the reasoning capacity) to know where to draw
them (via LLM).
In this study, we introduce PlanningCopilot, an LLM-based agentic planning system, to bridge the gap.
PlanningCopilot addresses these disparities by integrat-ing the validated “PlanAct”ESAPI module (the execution
engine)23 with LLM-based multi-agents (the reasoning
engine). The workﬂow starts with using the KBP predic-tion to rapidly generate a preliminary plan (called by an
LLM Planner agent). Then, the LLM agents analyze the
dose, identify weak spots, and use PlanAct to iteratively
optimize the plan. By giving it both the ability to think
and the tools to act,we hypothesize that PlanningCopilot
can consistently achieve clinically acceptable plan qual-ity across varying anatomical complexity in LA-NSCLC
cases.
2
METHODS AND MATERIALS
2.1
PlanningCopilot system overview
The
PlanningCopilot
system
was
designed
to
autonomously navigate the treatment planning process
by mimicking the iterative decision-making process of a

---

<!-- Page 3 -->

GUO ET AL.
3 of 10
FIGURE 1
Overview of the PlanningCopilot system. PlanAct converts TPS-derived DVH metrics into a structured input and the agent
evaluator analyzes the input. The centered Planner agent iteratively determines the next action by the supervisor agent-checked plan quality
report and by pre-set plan guidelines. The optional learner synthesizes the history plan quality reports into new planning knowledge for updating
the Planner agent. The Planner agent acts through the PlanAct API, a library of pre-compiled ESAPI modules such as ReduceDvolume for
sparing organs-at-risk and ReducePTVDmax for the active creation of auxiliary structures to control isodose spillage and hotspots. The
PlanningCopilot system autonomously generates step-and-shoot IMRT plans (in an Eclipse V18.0 environment) for comparison against clinical
VMAT benchmarks. All LLM agents are based on OpenAI’s GPT-4.1 model.
dosimetrist.As illustrated in Figure 1,after receiving con-toured volumes and prescription dose, PlanningCopilot
autonomously drives the TPS to generate step-and-shoot intensity-modulated radiation therapy (IMRT)
plans. The workﬂow initiates with a PlanAct initialization
(called by the Planner agent),which utilizes a ﬁne-tuned
RapidPlan KBP model to generate a preliminary plan,
establishing a reasonable dosimetric baseline. Four
GPT-4.1-based (OpenAI, San Francisco, CA) LLM
agents work collaboratively to ﬁne-tune the preliminary
plan: (1) an Evaluator agent checks dose metrics
against institutional clinical constraints to generate a
plan quality report;(2) a Supervisor agent validates the
Evaluator’s plan quality report to minimize numerical
and logical errors; (3) the Planner agent determines
the next action based on the plan evaluation results
and the plan guidelines; and (4) an optional Learner
agent synthesizes past actions and the resulting dosi-metric metrics into new planning knowledge, which is
added to the Planner’s prompt as “prompt addendums”.
The Evaluator and Supervisor work collaboratively on
the plan evaluation but were separated to provide an
internal quality-control step. PlanAct converts TPS-derived DVH metrics into a structured input and the
agent Evaluator analyzes the input, identiﬁes unmet
requirements, and generates a plan quality report,
including pass/fail status for each clinical objective and
suggestions to improve the plan quality. The Supervisor
acts as an independent validation gate. Only when the
Supervisor approves, the plan-quality report is passed
to the Planner for reference to select a PlanAct action.
This design is to reduce propagation of stochastic
errors into subsequent optimization decisions and
avoids relying on a single agent to self-validate its own
output.
The Learner agent synthesized the complete opti-mization history from representative cases. Its input
included all plan quality reports generated by the Eval-uator and validated by the Supervisor, as well as all
Planner reasoning reports produced at each optimiza-tion iteration. These records captured both the dosi-metric evolution of the plan and the reasoning process
used to select each subsequent optimization action.
The Learner then generated Planner-facing prompt
addendums that summarized generalizable planning
lessons rather than case-speciﬁc rules. These adden-dums described effective action patterns, cautionary
tradeoffs, and inefﬁcient strategies observed during
prior optimization trajectories. The resulting addendum
was appended to the Planner prompt in subsequent
cases to support more efﬁcient action selection while
still allowing the Planner to reason from the cur-rent case-speciﬁc plan quality report. Representative
examples of the Learner-generated addendums are
provided in the Supplemental Materials. In this study,
the Learner agent was trained on three (out of 62)
cases of varying complexity: high (ten anticipated opti-mization steps), medium (ﬁve steps), and standard
(two steps).
The execution engine of the proposed autonomous
PlanningCopilot system is the PlanAct API, a modu-lar library of ESAPI-based scripts designed to execute

---

<!-- Page 4 -->

4 of 10
GUO ET AL.
planning strategies.23 The Planner agent calls spe-ciﬁc PlanAct modules (referred as PlanAct Core in
this study) to execute deterministic planning tasks. To
meet the plan objectives, the system utilized Reduc-eROIMean and ReduceDvolume to reduce OAR doses
and a suite of structure-contouring modules,speciﬁcally
ReduceBodyDmax and ReducePTVDmax, to create
auxiliary avoidance structures for hotspot management
and dose containment. Plan ﬁnalization was executed
via OptimizePlan and NormalizePlan, which triggered
the Eclipse optimization engine and normalized the
dose distribution to the prescription baseline. The Plan-Act scripting module was built on ESAPI version 18.0
(Varian Medical Systems, Palo Alto, CA) and compiled
with the. NET framework version 4.7.2. PlanningCopilot
performed all optimizations on a standard workstation
running Windows 10 Enterprise 2016, equipped with
dual-socket Intel Xeon Silver 4110 CPUs (2.10 GHz)
and 32 GB of RAM, and no GPU was used. Within the
Eclipse 18.0 environment, plans were optimized using
Photon Optimizer 18.0.1, with ﬁnal dose calculations
computed via the Anisotropic Analytical Algorithm (AAA)
18.0.1.
2.2
Study design
We retrieved 62 anonymized stage II or IIIA LA-NSCLC
cases previously treated between November 2022 and
January 2024 at our institution.The prescribed dose was
60 Gy (200 cGy × 30 fractions).The PTV volumes of this
cohort range from 41.30 cc to 876.82 cc, with a mean
of 410.89 cc (standard deviation = 218.03 cc). To eval-uate the efﬁcacy of PlanningCopilot and the Learner
agent,we compared the dosimetric performance across
four distinct planning strategies: (1) clinical plans; (2)
RapidPlan initialization plans (3) autonomous IMRT
plans generated by an Evaluator-Supervisor-Planner
LLM strategy without the Learner agent (referred as
LLM plans); and (4) autonomous IMRT plans gener-ated by the Evaluator-Supervisor-Planner-Learner LLM
strategy with the Learner agent (referred as LLM-Learn
plans). All autonomous IMRT plans were generated
using nine static ﬁelds and normalized to ensure
95% PTV coverage at 100% of the prescription dose.
This study was approved by an Institutional Review
Board.
2.3
Plan evaluation
As shown in Table 1, the plan quality evaluation met-rics included PTV coverage, maximum dose (deﬁned
as D0.03cc), and OAR constraints for esophagus, lungs,
heart, larynx, and spinal cord. DVH objectives served
as the primary tool for assessing treatment plan com-pliance with these clinical goals.24,25
TABLE 1
Clinical evaluation criteria used in this study. Rx:
Prescription dose.
Structure
Metric
Goal
Description
PTV
D95%
100% Rx
Relative dose covering 95%
of volume
D0.03cc
≤110% Rx
Relative dose to 0.03 cc
volume
Plan
(global)
D0.03cc
≤110% Rx
Global maximum dose (0.03
cc)
Lungs
V20Gy
≤37%
Volume receiving ≥20 Gy
Dmean
≤2000 cGy
Mean dose to structure
Heart
D50%
≤3000 cGy
Dose covering 50% of
volume
Spinal
Cord
D0.03cc
≤4500 cGy
Dose to 0.03 cc volume
Esophagus
Dmean
≤3400 cGy
Mean dose to structure
D0.03cc
≤6600 cGy
Dose to 0.03 cc volume
Larynx
D3cc
≤4000 cGy
Dose to 3 cc volume
D0.03cc
≤4600 cGy
Dose to 0.03 cc volume
Statistical dosimetric comparisons were performed
using Stata Version 17.0 Basic Edition (StataCorp LLC,
TX, USA). The paired Wilcoxon signed-rank test was
utilized to assess the null hypothesis that the median
difference between paired samples was zero, with a p-value threshold of less than 0.05 considered statistically
signiﬁcant.
Measurement-based patient-speciﬁc quality assur-ance (PSQA) was performed on the ﬁrst 21 autonomous
IMRT plans in planning order, without further selection
(total monitor units 822–2742 MU). Veriﬁcation ﬁelds
were delivered on a Varian TrueBeam linear accelera-tor and acquired via the electronic portal imaging device
(EPID). Predicted and measured portal dose images
were evaluated using Eclipse’s Portal Dosimetry func-tion with gamma analysis criteria of 3%/2 mm and a
10% low-dose threshold. Following AAPM Task Group
218,26 a tolerance limit of 95% of points with γ < 1.0
was applied.
2.4
Use of AI
During the preparation of this work, the authors used
ChatGPT (versions 4o,4.1,and 5) to assist coding for the
PlanningCopilot system. The authors also used Chat-GPT (versions 4o, 4.1, and 5) and Gemini (version 3.1
Pro) to generate icons used for Figure 1 and to assist
in the evaluation of initial manuscript drafts. Following
the use of these tools, the authors reviewed and edited
the content as needed and took full responsibility for
the accuracy, logic, and integrity of the ﬁnal manuscript.
The AI-generated code was independently tested and
validated to ensure reproducibility of the results.

---

<!-- Page 5 -->

GUO ET AL.
5 of 10
FIGURE 2
(a) Summary of plan numbers by objective achievement and unmet requirements (b) Distribution of unmet dosimetric
requirements. LLM: the standard evaluator-supervisor-planner LLM strategy. RapidPlan: plan initialized by PlanAct (the Planner agent called the
initialization action) before optimization via PlanningCopilot.
3
RESULTS
3.1
Evaluator-supervisor-planner LLM
strategy
The standard autonomous PlanningCopilot Evaluator-Supervisor-Planner LLM strategy (without the agent
Learner’s involvement, referred as the LLM strategy)
successfully resolved all constraint violations observed
in 12 (out of 62) manual clinical VMAT plans and
satisﬁed the clinical goals in all 62 cases (Figure 2).
This 100% success rate highlights the system’s robust-ness in handling the diverse anatomical challenges
present in the cohort. Of the 62 plans optimized using
the standard Evaluator-Supervisor-Planner LLM strat-egy, 41 (66%) RapidPlan initialization met all clinical
objectives within a single iteration. An additional 15
plans reached goal satisfaction within 2 to 10 iter-ations. Extended optimization was required for the
remaining cohort, with ﬁve plans succeeding between
11 and 19 iterations, and only one plan failed to
meet clinical goals within 20 steps, requiring 22 iter-ations. This indicates that the observed improvement
was not solely attributable to the KBP initialization
but also to the subsequent agent-guided PlanAct
reﬁnements.
The variation in iteration number reﬂected differences
in patient anatomy and in the quality of the RapidPlan
initialization. Plans close to the institutional objectives
after initialization usually require only one reﬁnement
step. In contrast, cases with larger targets, proximity to
serial organs,competing lung and hotspot constraints,or
unfavorable initial dose spill required additional sequen-tial actions.Since PlanningCopilot re-evaluates the plan
after each action and uses incremental corrections
to avoid overcorrection, complex geometries naturally
required more iterations before all objectives were
simultaneously satisﬁed.
With plan normalization values to ensure 95% PTV
coverage at 60 Gy (100% of the prescription dose),dosi-metric comparison (Figure 3) for the full cohort (n = 62)
using the standard Evaluator-Supervisor-Planner strat-egy reveals statistical equivalence (p > 0.05) of the
autonomous IMRT plans to clinical VMAT plans across
most metrics, including Lungs Dmean (p = 0.371), Lungs
V20Gy (p = 0.449) and Lungs V5Gy (p = 0.309), Heart
D50% (p = 0.175), Esophagus Dmean (p = 0.750),
Spinal Cord D0.03cc (p = 0.422), and global plan D0.03cc
(p = 0.941). Furthermore, the autonomous IMRT plans
showed signiﬁcantly superior sparing of the Esopha-gus D0.03cc by 1.14 Gy (p = 0.027) under the tested
standardized tradeoff setting. Statistical evaluations of
Larynx D3cc and D0.03cc are not available, as only three
cases have a contoured Larynx structure.PlanningCopi-lot IMRT plans required 115% higher (p < 0.001) MUs
than clinical VMAT plans.
Compared with RapidPlan initialization, Planning-Copilot improved multiple dosimetric endpoints, includ-ing Lungs Dmean (p < 0.001), Lungs V20Gy (p < 0.001),
Lungs V5Gy (p = 0.004), Heart D50% (p = 0.037),
and Plan D0.03cc (p < 0.001), with the cost of higher
Esophagus Dmean (p < 0.001) and Esophagus D0.03cc
(p < 0.001),as shown in Figure 3,and 11.4% higher (p <
0.001) total monitor units (MUs), as shown in Figure S1.
All 21 autonomous IMRT plans passed measurement-based PSQA. The mean gamma passing rate was
99.0% ± 1.1% (range 95.7–99.9%), and every plan
exceeded the 95% tolerance limit (Table S1).

---

<!-- Page 6 -->

6 of 10
GUO ET AL.
FIGURE 3
Dosimetric comparison for the full cohort (n = 62), including (a) lungs Dmean, (b) lungs V20Gy, (c) lungs V5Gy, (d) heart D50%, (e)
esophagus Dmean, (f) esophagus D0.03cc, (g) spinal cord D0.03cc, and (h) Plan (global) D0.03cc. The horizontal dashed lines indicate the DVH
objectives in each metric. Lungs V5Gy does not have an institutional mandatory objective. p-values in subﬁgures represent results of the paired
Wilcoxon signed-rank test. LLM: the standard evaluator-supervisor-planner LLM strategy. RapidPlan: plan initialized by PlanAct (the Planner
agent called the initialization action) before optimization via PlanningCopilot.
3.2
Evaluator-supervisor-planner-learner LLM strategy
In a subset of 21 complex cases requiring at least two
iterations, the Learner summarized knowledge from
three training cases and generated addendum prompts
for the Planner. With the updated prompts, the same
Evaluator-Supervisor-Planner strategy (referred as the
LLM-Learn strategy) spent on-average 11.8% fewer
iterations in the remaining 18 cases and eliminated
the need for > 20 iterations observed in the initial
planning (Figure 4). This demonstrates that the knowl-edge summarized by the Learner effectively streamlines
the optimization process in challenging cases.
Analyses (Figure 5) of the complex subset (n = 18)
includes cases requiring at least two iterations where
the Learner agent could actively intervene.They demon-strated that in this subset (n = 18), the Learner’s efﬁ-ciency gains did not compromise plan quality because
no statistically signiﬁcant dosimetric difference or MU
difference (both p > 0.05) was found across all the eval-uation metrics in the full Evaluator-Supervisor-Planner-Learner
LLM
strategy
compared
to
the
standard
Evaluator-Supervisor-Planner LLM strategy.Meanwhile,
using the LLM-Learn strategy, the autonomous IMRT
plans were statistically equivalent (p > 0.05) to the clin-ical plans across all the evaluation metrics, with details
shown in Figure S2. Compared with RapidPlan initial-ization,PlanningCopilot increased the total MUs (Figure
FIGURE 4
Improvement on numbers of iterations with the
inclusion of the Learner agent. (Plans #8–18 are most challenging:
more than 5 iterations in the standard LLM strategy; plans #1–7 are
moderately challenging: 2–5 iterations in the standard
evaluator-supervisor-planner LLM strategy).
S3) but improved dosimetric endpoints including Lungs
Dmean (p = 0.002), Lungs V20Gy (p = 0.007), Lungs V5Gy

---

<!-- Page 7 -->

GUO ET AL.
7 of 10
FIGURE 5
Dosimetric comparison for the complex subset (n = 18), including (a) lungs Dmean, (b) lungs V20Gy, (c) lungs V5Gy, (d) heart
D50%, (e) esophagus Dmean, (f) esophagus D0.03cc, (g) spinal cord D0.03cc, and (h) Plan (global) D0.03cc. The horizontal dashed lines indicate the
DVH objectives in each metric. Lungs V5Gy does not have an institutional mandatory objective. p-values in subﬁgures represent results of the
paired Wilcoxon signed-rank test. RapidPlan: plan initialized by PlanAct (the Planner agent called the initialization action) before optimization via
PlanningCopilot. LLM: the standard evaluator-supervisor-planner LLM strategy. LLM-learn: the full LLM strategy with the Learner’s inclusion.
(p = 0.022), and Plan D0.03cc (p < 0.001), with the cost
of higher Heart D50% (p = 0.010), as shown in Figure 5.
4
DISCUSSIONS
Consistently automating clinically acceptable plans
without human intervention is a challenge in radiother-apy.This study proposed and evaluated PlanningCopilot
that integrates the ESAPI-based execution module
PlanAct with LLM to automate treatment planning for
LA-NSCLC.When applied to 62 retrospective cases,the
PlanningCopilot-driven IMRT plans satisﬁed all institu-tional dose constraints and were statistically equivalent
to clinical benchmarks. In contrast, some manual clin-ical VMAT plans exhibited minor deviations from ideal
dose objectives, whereas the PlanningCopilot achieved
a 100% compliance rate. These ﬁndings support the
concept of combining semantic reasoning with deter-ministic execution, allowing the system to consistently
generate clinically acceptable plans across diverse
anatomical presentations without human intervention in
satisfying the predeﬁned institutional dosimetric crite-ria. However, these differences should be interpreted as
protocol-level compliance rather than direct evidence
of overall plan-quality superiority, because the origi-nal clinical plans were physician-approved based on
individualized anatomical tradeoffs, clinical judgment,
and delivery considerations. Formal blinded physician
scoring was not performed in this feasibility study.
PlanningCopilot was developed to address a key
gap in current automated and autonomous planning
approaches. Rule-based scripting methods, including
ESAPI-based automation, provide deterministic and
reproducible execution but are generally limited by pre-deﬁned logic and may lack ﬂexibility for patient-speciﬁc
anatomy.KBP methods,such as RapidPlan,provide sta-tistical DVH estimations and can reduce planning time,
but KBP-generated plans often require additional steer-ing and reﬁnement to satisfy clinical goals. Recent fea-sibility studies18,20 and autonomous planning workﬂow
studies on LLM-based planning, including Zero-Shot
LLM agents,17 GPT-Plan,18 DOLA,19 GPT-RadPlan,21
have demonstrated the potential of LLMs for radio-therapy planning; however, current LLM-based planning
workﬂow studies remain focused primarily on parameter
selection or objective tuning within the TPS. Compre-hensive treatment planning extends beyond parameter
tuning,because clinically acceptable plans often depend
on the creation of specialized optimization structures
to guide dose distribution during iterative reﬁnement. In
PlanningCopilot, LLM agents works with TPS to exe-cute human-like planning strategies. By decomposing
the planning process into sequential steps of evalua-tion, reasoning, and execution, the system can identify
speciﬁc deﬁcits such as a local hotspot and selectively
deploy a targeted plan action to address it. This iterative
loop allows the system to ﬂexibly adapt to anatomi-cal variability that statistical models cannot anticipate
effectively.

---

<!-- Page 8 -->

8 of 10
GUO ET AL.
PlanningCopilot differs from prior autonomous plan-ning studies by combining clinical reasoning, prior
dosimetric knowledge, and executable treatment plan-ning actions within one framework. RapidPlan provides
an initial KBP-based dosimetric baseline, while the LLM
Planner selects deterministic actions through PlanAct.
PlanAct is a key component of PlanningCopilot, as it
converts high-level planning decisions into executable
treatment-planning actions. Since PlanAct is imple-mented through ESAPI,PlanningCopilot operates within
a commercial TPS-compatible environment rather than
relying only on ofﬂine dose prediction or external simu-lation.This design helps bridge reasoning and execution
in autonomous treatment planning.
Potentially, improvements in KBP model quality could
directly beneﬁt PlanningCopilot. A better KBP initializa-tion provides a stronger starting plan and may reduce
the amount of downstream iterative reﬁnement required.
Recent multi-criteria optimization (MCO) studies are
relevant in this context, as MCO-generated plans and
tradeoff-aware KBP models can improve the quality
of RapidPlan training data and provide more informa-tive patient-speciﬁc tradeoff estimates.13,27,28 These
advances could further strengthen PlanningCopilot by
improving its initialization step and by providing prior
knowledge for Planner guidance or Learner-derived
rules.29
The proposed method addresses two major barri-ers preventing clinical adoptions of automated planning
models. First, the need for manual tuning of KBP plans.
Although RapidPlan and similar KBP models are usually
ﬁne-tuned to adopt institution-speciﬁc planning goals,
it is common that the KBP-generated plans are not
fully clinically acceptable and need further ﬁne-tune.
PlanningCopilot utilizes PlanAct to adapt the KBP ini-tialization to institution-speciﬁc requirements, reducing
workload on manual plan tuning. Second, direct LLM-to-TPS interaction could be hampered by stochastic
behaviors, such as irrational parameter value changes
and contradictory optimization goals.18 PlanningCopilot
mitigates these risks through a constrained actuation
layer where the LLM selects the tasks from a list of plan-ning actions. This design balances the potential gain of
creativity of LLMs and the potential loss due to a lack
of deterministic strategy. The multi-agent structure also
provides an internal quality-control mechanism before
TPS execution. In PlanningCopilot, the Evaluator gen-erates the plan-quality report from TPS-derived DVH
metrics, whereas the Supervisor independently veriﬁes
the numerical interpretation, pass/fail logic, and con-sistency with institutional constraints before the report
is passed to the Planner. This separation follows the
general principle of multi-agent LLM design, in which
complex workﬂows are decomposed into specialized
roles with structured interactions rather than handled by
a single consolidated prompt.30 This design is also sup-ported by prior studies showing that multi-agent LLM
strategies can enhance complex medical reasoning and
improve decision making compared with single-agent
prompting.30,31
GPT-4.1 was used in this implementation as it was
one of the most practical models available for our
implementation at the time of experiments and pro-vided stable tool-calling behavior and sufﬁcient context
capacity for structured multi-agent prompts. The Plan-ningCopilot framework is model-agnostic in principle,
and the selection of GPT-4.1 should not be interpreted
as excluding other LLMs. A formal comparison of differ-ent LLM backbones remains an important direction for
future work.
To reduce the total optimization time, PlanningCopi-lot only optimized step-and-shoot IMRT plans. Although
VMAT and step-and-shoot IMRT differ in their deliv-ery mechanics, delivery efﬁciency, and MUs, previous
studies have demonstrated their dosimetric similarity
in LA-NSCLC.32,33 This established comparability vali-dates our methodology of evaluating autonomous IMRT
plans against the clinical plans. Notably, the Planning-Copilot system excelled at sparing the esophagus,dose
to which commonly restricts the therapeutic window
for centrally located tumors. These results suggest
that the LLM agent’s capacity for autonomous itera-tive reﬁnement to uncover sparing opportunities that
might be unachievable in a time-pressured manual
workﬂow.By consistently minimizing high-dose hotspots
and resolving complex constraint conﬂicts, the system
demonstrates strong potential for clinical utility, particu-larly in high-throughput environments or clinics aiming
to standardize the quality of their treatment plans.
Integrating the “Learner” agent enables the agent
Planner to improve without undergoing human-driven
prompt engineering. The Learner agent provides an
additional
mechanism
for
performance
reﬁnement.
Although the standard Evaluator-Supervisor-Planner
LLM strategy met all the DVH objectives across all
the 62 cases included in this study, not every action
driven by the agent Planner was effective. By synthe-sizing successful optimization strategies, the Learner
agent synthesizes previous optimization strategies with
their corresponding DVH results from previous cases
into targeted “prompt addendums,”equipping the system
with a dynamic memory bank to accumulate experi-ence in both effective and less effective autonomous
strategies. In this study, it was most useful for complex
cases requiring multiple optimization iterations, where
recurring tradeoff patterns could be identiﬁed from prior
planning histories and converted into prompt adden-dums for subsequent action selection. This dynamic
memory prevents the system from repeating past pat-terns of inefﬁcient iterations; however, it is worth noting
that the Learner can occasionally increase the num-ber of iterations for speciﬁc cases. This typically occurs
when a generalized strategy derived from training cases
does not map to a case-speciﬁc geometry. In such
instances,the historical prompt addendum might instruct
the Planner to attempt a highly aggressive dosimetric

---

<!-- Page 9 -->

GUO ET AL.
9 of 10
trade-off (e.g., aggressively sparing an OAR), tem-porarily compromising PTV coverage. This necessitates
additional compensatory iterations to rebalance the
plan.Therefore,Learner agent is optional and should be
interpreted as an exploratory performance-reﬁnement
component rather than a requirement for plan accept-ability. PlanningCopilot can generate clinically accept-able plans without the Learner, as demonstrated by
the standard Evaluator-Supervisor-Planner workﬂow.
Future work will further investigate how the Learner can
improve PlanningCopilot from additional perspectives,
including action efﬁciency, case-speciﬁc tradeoff selec-tion, prompt reﬁnement, and progression from clinically
acceptable planning toward consistently higher-quality
plan generation.
The present study has limitations. This study was ret-rospective and conﬁned to a single institution’s protocols
and contouring styles. The cross-institutional general-izability of PlanningCopilot is pending validation. In
future work, we plan to use public dataset together
with physician review to assess clinical acceptability
in addition to dosimetric performance in more gen-eral scenarios. While the autonomous step-and-shoot
IMRT plans matched VMAT quality, the autonomous
step-and-shoot IMRT plans require several times more
MUs than the clinical VMAT plans. The clinical stan-dard often prefers VMAT for delivery efﬁciency, and
future work must adapt the PlanningCopilot strategy
for arc optimization. Additionally, the dosimetric compar-isons among the autonomous IMRT plans and clinical
VMAT plans were by statistics. Despite the full compli-ance with the clinical goals, the PlanningCopilot paused
optimization at the “acceptable”, leaving the potential
of achieving a “good” plan. Though demanding more
resources, evaluations from expert oncologists would
help to improve the solidity of the comparisons and to
guide further optimization for higher plan quality.
Although the present implementation generated nine-ﬁeld step-and-shoot IMRT plans, the PlanningCopilot
architecture is not inherently limited to static-ﬁeld plan-ning. VMAT optimization was not included in the current
feasibility study because the iterative PlanningCopi-lot workﬂow requires increased computation time on
our current hardware. Static-ﬁeld IMRT was therefore
used as a practical implementation for initial feasibil-ity testing. However, the same workﬂow design can be
extended to VMAT because the PlanAct action library
includes arc initialization and VMAT-speciﬁc initializa-tion and optimization modules.In this feasibility study,the
autonomous IMRT plans generally required higher MUs
than both the clinical VMAT plans and RapidPlan initial-ization, suggesting increased beam modulation in the
current implementation. This increase likely reﬂects the
additional modulation introduced by sequential PlanAct
reﬁnements to satisfy all predeﬁned dosimetric criteria.
The Learner agent did not signiﬁcantly increase MUs
relative to the standard PlanningCopilot workﬂow, sug-gesting that its efﬁciency beneﬁt was primarily related
to reducing planning iterations with minimal impacts
on the complexity of beam modulation. PSQA mea-surements conﬁrmed that these plans are deliverable:
all 21 measured plans passed, with a mean gamma
passing rate of 99.0%, including a plan of 2742 MU.
These ﬁndings indicate that delivery efﬁciency, rather
than deliverability, remains the practical limitation of the
current implementation. Future VMAT-focused studies
with upgraded computing hardware will include formal
comparisons (incorporating dosimetric and physician’s
review) of dosimetric quality,monitor units,delivery time,
optimization time, and plan complexity.
5
CONCLUSION
The present study demonstrates the clinical feasibility
of PlanningCopilot, a multi-agent large language model
framework integrated with deterministic ESAPI scripting,
for the autonomous treatment planning of LA-NSCLC.
Across a retrospective cohort of 62 cases, the system
consistently met institutional dosimetric requirements.
The autonomous plans demonstrated statistical equiv-alence to clinical baselines for most critical OARs, while
achieving signiﬁcantly superior sparing of the esoph-agus D0.03cc (p = 0.027). Furthermore, the integration
of a Learner agent enabled the system to synthe-size past optimization history into actionable knowledge,
thereby reducing planning iterations by an average of
11.8% in complex geometries without compromising
plan quality. PlanningCopilot successfully bridges high-level semantic reasoning and deterministic treatment
planning system actuation, offering a reliable, adaptive,
and efﬁcient solution for autonomous lung radiotherapy
planning.
ACKNOWLEDGMENTS
The authors have nothing to report.
CONFLICT OF INTEREST STATEMENT
The authors declare no conﬂicts of interest.
ETHICS STATEMENT
This study was approved by an Institutional Review
Board of the Mount Sinai School of Medicine (STUDY-23-01493-MODCR001).
REFERENCES
1. Sung H, Ferlay J, Siegel RL, et al. Global cancer statistics 2020:
GLOBOCAN estimates of incidence and mortality worldwide for
36 cancers in 185 countries. CA Cancer J Clin. 2021;71(3):209-249. doi:10.3322/caac.21660
2. Bradley JD, Paulus R, Komaki R, et al. Standard-dose versus
high-dose conformal radiotherapy with concurrent and consol-idation carboplatin plus paclitaxel with or without cetuximab
for patients with stage IIIA or IIIB non-small-cell lung cancer
(RTOG 0617): a randomised, two-by-two factorial phase 3 study.
Lancet Oncol. 2015;16(2):187-199. doi:10.1016/S1470-2045(14)
71207-0

---

<!-- Page 10 -->

10 of 10
GUO ET AL.
3. Giaj-Levra N, Borghetti P, Bruni A, et al. Current radiother-apy techniques in NSCLC: challenges and potential solutions.
Expert Rev Anticancer Ther. 2020;20(5):387-402. doi:10.1080/
14737140.2020.1760094
4. Bortfeld T. Optimized planning using physical objectives and
constraints. Semin Radiat Oncol. 1999;9(1):20-34. doi:10.1016/
S1053-4296(99)80052-6
5. Zarepisheh M, Hong L, Zhou Y, et al. Automated and clinically
optimal treatment planning for cancer radiotherapy. INFORMS J
Appl Anal. 2022;52(1):69-89. doi:10.1287/inte.2021.1095
6. Nelms BE, Robinson G, Markham J, et al. Variation in external
beam treatment plan quality: an inter-institutional study of plan-ners and planning systems. Pract Radiat Oncol. 2012;2(4):296-305. doi:10.1016/j.prro.2011.11.012
7. Berry SL, Boczkowski A, Ma R, Mechalakos J, Hunt M. Inter-observer variability in radiotherapy plan output: results of a
single-institution study. Pract Radiat Oncol. 2016;6(6):442-449.
doi:10.1016/j.prro.2016.04.005
8. Meyer P, Biston MC, Khamphan C, et al. Automation in radio-therapy treatment planning: examples of use in clinical prac-tice and future trends for a complete automated workﬂow.
Cancer/Radiothérapie.2021;25(6):617-622.doi:10.1016/j.canrad.
2021.06.006
9. Olsen LA, Robinson CG, He GR, et al. Automated radiation ther-apy treatment plan workﬂow using a commercial application
programming interface. Pract Radiat Oncol. 2014;4(6):358-367.
doi:10.1016/j.prro.2013.11.007
10. Appenzoller LM, Michalski JM, Thorstad WL, Mutic S, Moore
KL. Predicting dose-volume histograms for organs-at-risk in
IMRT planning. Med Phys. 2012;39(12):7446-7461. doi:10.1118/
1.4761864
11. Moore KL,Brame RS,Low DA,Mutic S.Experience-based quality
control of clinical intensity-modulated radiotherapy planning.Int J
Radiat Oncol Biol Phys. 2011;81(2):545-551. doi:10.1016/j.ijrobp.
2010.11.030
12. Falick Michaeli T, Abu Said T, Raskin S, et al. RapidPlan
knowledge-based radiotherapy planning compared to manual
planning in locally advanced non-small-cell lung cancer.Cancers.
2025;17(22):3654. doi:10.3390/cancers17223654
13. Kunkyab T,Lei Y,Guo H,et al.Knowledge-based trade-off predic-tion for NSCLC treatment planning using multi-output regression.
Med Phys. 2025;52(9):e18068. doi:10.1002/mp.18068
14. Zhang J, Ge Y, Sheng Y, et al. Knowledge-based tradeoff hyper-planes for head and neck treatment planning. Int J Radiat Oncol
Biol Phys. 2020;106(5):1095-1103. doi:10.1016/j.ijrobp.2019.12.
034
15. Fu J, Cheng Y, Li Z, Fu J. Intelligent support for radiotherapy: a
review of clinical applications for large language models. J Clin
Med. 2026;15(7):2531. doi:10.3390/jcm15072531
16. Wang C, Zhu X, Hong JC, Zheng D. Artiﬁcial intelligence
in radiotherapy treatment planning: present and future. Tech-nol Cancer Res Treat. 2019;18:1533033819873922. doi:10.1177/
1533033819873922
17. Yang D, Wu X, Xie Y, et al. Zero-shot large language model
agents for fully automated radiotherapy treatment planning.
arXiv:2510.11754 Preprint posted online October 12, 2025.
doi:10.48550/arXiv.2510.11754
18. Wang Q, Wang Z, Li M, et al. A feasibility study of automating
radiotherapy planning with large language model agents. Phys
Med Biol. 2025;70(7):075007. doi:10.1088/1361-6560/adbff1
19. Nusrat H,Luo B,Hall R,et al.Autonomous radiotherapy treatment
planning using DOLA: a privacy-preserving, LLM-Based opti-mization agent. arXiv:2503.17553 Preprint posted online March
21, 2025. doi:10.48550/arXiv.2503.17553
20. Wei S,Hu A,Liang Y,et al.Feasibility study of automatic radiother-apy treatment planning for cervical cancer using a large language
model. Radiat Oncol. 2025;20(1):77. doi:10.1186/s13014-025-02660-5
21. Liu S, Pastor-Serrano O, Chen Y, et al. Automated radiother-apy treatment planning guided by GPT-4Vision. Phys Med Biol.
2025;70(15):155002. doi:10.1088/1361-6560/adf02c
22. Dong Z,Chen Y,Gay H,et al.Large-language-model empowered
3D dose prediction for intensity-modulated radiotherapy.Medical
Physics. 2025;52(1):619-632. doi:10.1002/mp.17416
23. Guo H, Kunkyab T, Lei Y, et al. PlanAct: an eclipse scripting
API-based module embedding clinical optimization strategies
for automated planning in locally advanced non-small cell lung
cancer. J Appl Clin Med Phys. 2025;26(10):e70304. doi:10.1002/
acm2.70304
24. Bisello S, Cilla S, Benini A, et al. Dose–Volume constraints
for organs at risk in radiotherapy (CORSAIR): an “All-in-One”multicenter–multidisciplinary practical summary.Curr Oncol.
2022;29(10):7021-7050. doi:10.3390/curroncol29100552
25. Marks LB, Bentzen SM, Deasy JO, et al. Radiation dose volume
effects in the lung. Int J Radiat Oncol Biol Phys. 2010;76(suppl
3):S70-S76. doi:10.1016/j.ijrobp.2009.06.091
26. Miften M, Olch A, Mihailidis D, et al. Tolerance limits and
methodologies for IMRT measurement-based veriﬁcation QA:
recommendations of AAPM task group no. 218. Med Phy.
2018;45(4):e53-e83. doi:10.1002/mp.12810
27. Fjellanger K,Hordnes M,Sandvik IM,et al.Improving knowledge-based treatment planning for lung cancer radiotherapy with
automatic multi-criteria optimized training plans.Acta Oncologica.
2023;62(10):1194-1200. doi:10.1080/0284186X.2023.2238882
28. Bucknell N, Hardcastle N, McIntosh L, et al. Functional lung
avoidance planning using multicriteria optimization. Pract Radiat
Oncol. 2024;14(6):e480-e486. doi:10.1016/j.prro.2024.04.014
29. Wang Z, Guo H, Lei Y, et al. Improving portability of knowledge-based planning using an LLM-driven plan reﬁnement framework
in lung radiotherapy.Med Phys.2026;e70657.10.1002/mp.70657
30. Wu
Q,
Bansal
G,
Zhang
J,
et
al.
AutoGen:
enabling
next-gen
LLM
applications
via
multi-agent
conversation.
arXiv:2308.08155. Preprint posted online October 3, 2023.
doi:10.48550/arXiv.2308.08155
31. Sorka M,Gorenshtein A,Aran D,Shelly S.A multi-agent approach
to neurological clinical reasoning. arXiv:2508.14063. Preprint
posted online August 10, 2025. doi:10.48550/arXiv.2508.14063
32. Ata RSES, Gad OAEF, Sebaie MME, El-Kady AM. Comparison
between intensity-modulated radiotherapy (IMRT) and volumet-ric modulated arc therapy (VMAT) in the treatment of locally
advanced non-small cell lung cancer.J Popl Ther Clin Pharmacol.
2025;32(1):1. doi:10.53555/hr4af222
33. Jiang X, Li T, Liu Y, et al. Planning analysis for locally advanced
lung cancer: dosimetric and efﬁciency comparisons between
intensity-modulated radiotherapy (IMRT), single-arc/partial-arc
volumetric modulated arc therapy (SA/PA-VMAT). Radiat Oncol.
2011;6(1):140. doi:10.1186/1748-717X-6-140
SUPPORTING INFORMATION
Additional supporting information can be found online
in the Supporting Information section at the end of this
article.
How to cite this article: Guo H, Wang Z,
Kunkyab T, et al. PlanningCopilot: An agentic
framework integrating ESAPI modules for
autonomous treatment planning in lung
radiotherapy. Med Phys. 2026;53:e70665.
https://doi.org/10.1002/mp.70665

---
