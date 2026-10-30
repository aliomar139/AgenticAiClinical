---
title: "Improving portability of knowledge-based planning using an LLM-driven plan refinement framework in lung radiotherapy."
first_author: "Wang"
year: 2026
doi: "10.1002/mp.70657"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0033_Wang_2026_improving_portability_of_knowledge_based_planning_using_an_llm_driven_plan_refinement_framework_in_lung_radiotherapy.pdf"
total_pages: 10
---

# Improving portability of knowledge-based planning using an LLM-driven plan refinement framework in lung radiotherapy.

**Authors/First Author:** Wang  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1002/mp.70657  
**Source PDF:** [R0033_Wang_2026_improving_portability_of_knowledge_based_planning_using_an_llm_driven_plan_refinement_framework_in_lung_radiotherapy.pdf](../pdf/R0033_Wang_2026_improving_portability_of_knowledge_based_planning_using_an_llm_driven_plan_refinement_framework_in_lung_radiotherapy.pdf)

---

<!-- Page 1 -->

Received: 14 March 2026
Revised: 30 June 2026
Accepted: 9 August 2026
DOI: 10.1002/mp.70657
RESEARCH ARTICLE
Improving portability of knowledge-based planning using
an LLM-driven plan reﬁnement framework in lung
radiotherapy
Zipai Wang
Hao Guo
Yang Lei
Robert Samstein
Kenneth E Rosenzweig
Ming Chao
Tian Liu
Junyi Xia
Jiahan Zhang
Department of Radiation Oncology, Icahn
School of Medicine at Mount Sinai, New York,
USA
Correspondence
Zipai Wang, Department of Radiation
Oncology, Icahn School of Medicine at Mount
Sinai, New York, USA.
Email: Zipai.wang@mountsinai.org
Abstract
Background: Knowledge-based planning (KBP) has improved the quality
and efﬁciency of radiotherapy treatment planning. However, its broader clin-ical adoption remains limited because effective deployment often requires
institution-speciﬁc model training and tuning. Publicly available KBP models
provide a convenient starting point but may not consistently meet local clinical
objectives across institutions.
Purpose: We developed and evaluated the Planning Copilot, a large lan-guage model (LLM)-guided plan reﬁnement framework designed to operate as
a model-agnostic post-processing layer for KBP.
Methods: The Planning Copilot is a closed-loop, multi-agent system that iter-atively reﬁnes KBP-generated plans through structured dosimetric feedback
and the selection of clinically validated optimization actions within a treatment
planning system.For each case,an initial step-and-shoot IMRT plan was gener-ated with each of three RapidPlan models, including a publicly available model
and two institutional models with different optimization constraints. To assess
whether the reﬁnement depends on KBP, we additionally evaluated Planning-Copilot starting from a non-KBP ﬁxed objective template applied identically to
all cases. The PlanningCopilot was applied without model-speciﬁc tuning to 62
retrospective locally advanced NSCLC cases. Clinical goal achievement rates
and clinically relevant dose–volume metrics were compared between the initial
KBP plans and the reﬁned plans.
Results: Across all three KBP models, the PlanningCopilot substantially
improved plan quality.Clinical goal achievement increased from 79% to 98% for
the UCSD model, from 73% to 97% for Institutional T1, and from 69% to 98%
for Institutional T2. Starting from the non-KBP ﬁxed template, the achievement
rate increased from 68% to 97%, comparable to the KBP initializations. Signiﬁ-cant reductions were observed in key lung dose metrics, including lung Dmean
across all models and lung V20 in the Institutional T1 model and template initial-izations, while target coverage and doses to critical structures were maintained.
Notably,the KBP model that prioritized OAR sparing,which exhibited the lowest
initial pass rate, showed the highest rescue rate after reﬁnement.
Conclusions: An LLM-guided reﬁnement layer can improve the success rate
and portability of KBP across heterogeneous models without retraining the
underlying KBP system.This approach provides a practical strategy to enhance
All rights reserved, including rights for text and data mining and training of artiﬁcial intelligence technologies or similar technologies.
© 2026 American Association of Physicists in Medicine.
Med Phys. 2026;53:e70657.
wileyonlinelibrary.com/journal/mp
1 of 10
https://doi.org/10.1002/mp.70657

---

<!-- Page 2 -->

2 of 10
WANG ET AL.
the reliability of KBP and supports the use of off-the-shelf models through
automated, model-agnostic post-processing.
KEYWORDS
automated treatment planning, knowledge-based planning, LLM
1
INTRODUCTION
Radiotherapy
is
a
standard
treatment
for
locally
advanced non-small cell lung cancer (LA-NSCLC), and
intensity-modulated radiotherapy (IMRT) is widely used
in this setting due to its ability to achieve confor-mal dose distributions while sparing organs at risk
(OARs).1 By modulating beam intensities through a
multi-leaf collimator (MLC),IMRT employs inverse treat-ment planning to optimize target coverage and OAR
dose simultaneously.2 However,IMRT planning is a time-consuming and labor-intensive process. Plan quality is
highly dependent on the experience of individual plan-ners, who must iteratively adjust optimization objectives
and constraints to balance target coverage against OAR
sparing.3,4
Knowledge-based planning (KBP), such as Varian
RapidPlan, was developed to improve planning efﬁ-ciency and reduce inter-planner variability by learning
from prior clinical plans and generating dose–volume
histogram (DVH) predictions for new patients.5,6 How-ever, KBP models often fail to meet all clinical dose-volume constraints in complex cases. While published
KBP models provide a convenient starting point, they
may not always satisfy institution-speciﬁc clinical goals,
and training custom models requires substantial data
and time.7 As a result, additional manual optimization
is frequently required, reducing the practical efﬁciency
gains of KBP.
To
further
improve
efﬁciency,
scripting-based
approaches have been introduced. PlanAct, an Eclipse
Scripting API (ESAPI)-based framework, demonstrated
that expert planning strategies can be encoded into
modular optimization actions and applied systemati-cally to improve KBP-generated plans.8 By breaking the
planning process into a set of predeﬁned actions, such
as reducing OAR mean dose, controlling dose hotspots,
and reﬁning dose-volume constraints, PlanAct achieved
improved dosimetric performance compared with both
RapidPlan and manually generated clinical plans.8
However, the selection of appropriate actions and their
parameter settings still relied on human judgment,
representing the last-mile barrier to fully autonomous
planning.
Large
language
models
(LLMs)
have
recently
shown strong performance in tasks involving rea-soning,decision-making,and structured text generation,
including applications in medicine.9–12 Within radia-tion oncology speciﬁcally, LLMs have been evaluated
for specialty knowledge assessment, clinical decision
support, and answering patient care questions.13–15
Their ability to interpret contextual information and
generate structured decisions suggests potential value
for automating the decision-making steps of treat-ment planning. Several recent studies have explored
LLM-based radiotherapy planning approaches, such as
GPT-Plan16 and GPT-RadPlan17, which demonstrated
feasibility in generating optimization-related guidance.
However, several gaps remain for clinical adoption.
These include the lack of validation on clinical plan-ning system, limited safeguards against hallucinations,
and restricted action spaces that only adjust objective
weights.
In this study, we evaluate the PlanningCopilot, an
LLM-guided automated treatment planning system built
upon the PlanAct framework, as a model-agnostic
post-processing layer for KBP.18 Rather than requir-ing institution-speciﬁc model training or ﬁne-tuning, the
PlanningCopilot aims to improve constraint compliance
across different KBP models through automated iter-ative optimization. Here, KBP serves as a clinically
reasonable and widely available initialization rather than
a fundamental requirement,as the reﬁnement approach
itself is independent of how the initial plan is gener-ated. We tested this approach on 62 LA-NSCLC cases
using three KBP models with distinct characteristics:
one publicly available model (UCSD ORBIT-RT)19 and
two institutional models with different baseline perfor-mance levels. To further verify that the reﬁnement is
not speciﬁc to KBP, we additionally evaluated the Copi-lot starting from a non-KBP ﬁxed objective template
applied identically to all cases. The primary objective of
this study is to assess whether an LLM-based Planning
Copilot can generalize across KBP models, enabling
clinics to leverage off-the-shelf models while achieving
institution-speciﬁc clinical goals.
2
METHODS AND MATERIALS
2.1
System architecture
Figure 1 illustrates the overall architecture of
the
PlanningCopilot system. The system operates as a
closed-loop optimization framework that integrates a
multi-agent LLM system with the Eclipse treatment plan-ning system (Varian Medical Systems,Palo Alto,CA) via
the PlanAct API.

---

<!-- Page 3 -->

WANG ET AL.
3 of 10
FIGURE 1
LLM PlanningCopilot system architecture. The
Agentic Planning Assistant (three Large Language Model agents:
Planner, Evaluator, and Supervisor) interacts through the PlanAct API
with the PlanAct Core, a library of predeﬁned optimization actions
executed in the treatment planning system. DVH, dose-volume
histogram; PTV, planning target volume; Dmax, maximum dose.
The planning process begins with patient anatomy
and prescription data, which is used by a KBP model
(RapidPlan) to generate an initial treatment plan. This
plan then enters an iterative optimization loop managed
by the PlanningCopilot. At each iteration, the system
evaluates current DVH metrics against clinical goals,
selects an appropriate optimization action, executes the
action via the Eclipse Scripting API (ESAPI), and re-evaluates the updated plan. The loop continues until
either (1) all clinical goals are satisﬁed, or (2) the max-imum number of reﬁnement steps (25, each modifying
the objectives and re-entering optimization) is reached.
Note that the LLM receives only structured numerical
DVH metrics and constraint status; it does not access
images, dose distributions, or geometric information
directly.
The PlanningCopilot employs a multi-agent architec-ture consisting of three specialized LLM agents, each
with a distinct role in the optimization process.18 First,the
Planner Agent serves as the primary decision-maker. It
analyzes current DVH metrics, identiﬁes constraint vio-lations, and selects the optimal action from the PlanAct
action space based on the current plan state and a plan-ning knowledge base. The Planner determines both the
action type (e.g., reduce mean dose, reduce hotspot)
and the associated parameters (e.g., target structure,
dose level, constraint weighting). Second, the Evalua-tor Agent compares the updated DVH metrics against
the predeﬁned clinical goals after each optimization
step. It determines whether each constraint is satisﬁed
and provides a structured assessment to guide subse-quent planning decisions. Last, the Supervisor Agent
reviews the Evaluator Agent’s assessments for logical
consistency and numerical accuracy.This additional ver-iﬁcation layer helps mitigate potential errors in constraint
evaluation, improving the reliability of the optimization
loop.
The action space available to the PlanningCopilot is
deﬁned by the PlanAct Core,which includes ﬁve discrete
optimization actions executable via ESAPI: (1) Initial-izer, which generates an initial plan using KBP-derived
optimization objectives; (2) Reduce Mean Dose, which
introduces mean-dose constraints to speciﬁed OARs;
(3) Reduce Dose at Volume,which applies dose-volume
constraints to target structures; (4) Reduce Dmax Body,
which reduces the maximum dose by constraining a
high-dose substructure within the body, used primarily
when the global maximum dose lies within the PTV;
and (5) Reduce Dose Outside PTV,which reduces max-imum dose in regions external to the target.Each action
modiﬁes optimization objectives with tunable parame-ters and triggers a two-stage optimization in Eclipse
(ﬁxed at 50 and 15 iterations for the ﬁrst and second
stages, respectively, with intermediate dose calculation
in between).
2.2
LLM conﬁguration
All three agents (Planner,Evaluator,and Supervisor) are
implemented using GPT-4 (OpenAI,San Francisco,CA)
and are accessed via the OpenAI API.GPT-4 is selected
for its capability in complex reasoning,structured output
generation, and instruction following.
Each agent is conﬁgured with a task-speciﬁc system
prompt that deﬁnes its role, input format, and expected
output structure. The prompts are designed to produce
consistent and structured responses suitable for auto-mated parsing. The Planner Agent prompt includes:
(1) a description of available actions and their clinical
indications, (2) the current DVH metrics and constraint
status,(3) a planning knowledge base containing heuris-tic rules derived from expert planning strategies,and (4)
instructions to output a structured JSON response spec-ifying the selected action and parameters.The Evaluator
Agent prompt includes: (1) clinical goal deﬁnitions with
speciﬁc thresholds, (2) the current DVH metrics, and (3)
instructions to output a structured assessment indicat-ing which constraints are met or violated. The clinical
goal deﬁnitions are provided to the agent at each step
from an external ﬁle, and the comparison between
reported values and thresholds is speciﬁed with no
rounding. The Supervisor Agent prompt instructs the
model to verify the Evaluator’s constraint assessments
by checking numerical comparisons and logical consis-tency. The Planner Agent prioritizes unmet constraints
according to predeﬁned clinical importance rules and
selects an appropriate action based on the type and
magnitude of constraint violation.
The agents do not interact with the treatment plan-ning system directly. At each step, the Planner produces
a structured output specifying one action and its param-eters, which is passed to a backend service on the
local planning workstation that maps the action to the

---

<!-- Page 4 -->

4 of 10
WANG ET AL.
corresponding PlanAct function and executes it through
ESAPI. The updated DVH metrics are then returned
to the agents for the next iteration. The agents are
restricted to the predeﬁned set of PlanAct actions and
their associated parameters, and actions or parame-ters outside this set are not executed. Representative
agent prompts, including the input and output formats,
are provided in the supplementary material.
2.3
Knowledge-based planning models
and template initializer
To evaluate the generalizability of the PlanningCopi-lot across different KBP conﬁgurations, we tested three
RapidPlan models with varying training data and opti-mization settings.20 To provide an initialization that does
not depend on knowledge-based planning, we addi-tionally implemented a ﬁxed objective template as a
non-KBP baseline.
∙UCSD Model: The Lung-Mediastinum model from
the UC San Diego ORBIT-RT (Open Platform for
Knowledge-Based Quality Control of Radiotherapy
Treatment Planning) initiative was used as a pub-licly available baseline. This model was trained on a
multi-institutional dataset and represents a generaliz-able, off-the-shelf KBP solution that clinics can adopt
without local training data.19
∙Institutional Model T1: An in-house RapidPlan model
trained on clinical plans from our institution. This
model was developed using locally advanced NSCLC
cases, representing institution-speciﬁc planning prac-tices and preferences.
∙Institutional Model T2: A reﬁned version of the Insti-tutional T1 model, created by removing suboptimal
training plans and tuning optimization constraint set-tings. This model was designed to produce more
aggressive OAR sparing.
∙Template-based: A ﬁxed objective template applied
identically to all cases. The full set of template objec-tives and priorities is provided in Table S1. This
baseline was included as a non-KBP control to dis-entangle the contribution of the PlanningCopilot from
that of the KBP models.
2.4
Study dataset
We retrospectively evaluated 62 stage II-IIIA LA-NSCLC
patients treated at our institution between November
2022 and January 2024. All patients were planned with
a prescription dose of 60 Gy in 30 fractions using nine-beam IMRT with standardized gantry angles (0◦, 40◦,
80◦, 120◦, 160◦, 200◦, 240◦, 280◦, 320◦). All plans were
normalized to ensure 95% PTV coverage at 100% of
the prescription dose. The cohort comprised anatomi-cally heterogeneous targets. PTV volumes ranged from
TABLE 1
Institutional dose–volume (DVH) constraints for
LA-NSCLC IMRT planning. Rx indicates prescription dose.
Structure
DVH
metric
Description
Goal
PTV
D95
Dose covering
95% of volume
≥100% of Rx
PTV
Dmax
Maximum dose
<66 Gy
(110% of Rx)
Lungs
V20
Volume
receiving > 20 Gy
< 37%
Lungs
Dmean
Mean dose
< 20 Gy
Heart
V30
Volume
receiving > 30 Gy
< 50%
Esophagus
Dmean
Mean dose
< 34 Gy
Esophagus
Dmax
Maximum dose
< 66 Gy
Spinal Cord
Dmax
Maximum dose
< 45 Gy
22.6 to 1273.0 cc (421.3 cc ± 254.6 cc),and one third of
cases exceeding 500 cc. For each case, an initial IMRT
plan was generated by one of the three RapidPlan mod-els or the ﬁxed objective template and then was reﬁned
using the PlanningCopilot in a fully automated closed-loop workﬂow. At each iteration, the system evaluated
DVH metrics, selected a clinically validated optimization
action via the LLM-guided Planner,and re-optimized the
plan within the TPS as described before.This retrospec-tive study was approved by the institutional review board.
All patient data were de-identiﬁed, and all experiments
were performed on a standalone research treatment
planning system that is not connected to the clinical
environment. Only de-identiﬁed structured DVH metrics
were transmitted to the LLM.
2.5
Clinical goals
Plan quality was evaluated using institutional dose-volume constraints (Table 1).These constraints included
PTV coverage and maximum dose limits,as well as OAR
constraints for the lungs, heart, esophagus, and spinal
cord.
2.6
Plan analysis
A plan was considered clinically acceptable if all dose-volume constraints in Table 1 were satisﬁed.The clinical
goal achievement rate was calculated as the number
of acceptable plans divided by the total number of
plans, expressed as percentage. The Wilcoxon signed-rank test was used to compare paired DVH metrics
between initial plans and PlanningCopilot-optimized
plans.A two-sided p-value < 0.05 was considered statis-tically signiﬁcant. Descriptive statistics were reported as
mean ± standard deviation.Plans that initially failed one
or more clinical constraints but met all constraints after

---

<!-- Page 5 -->

WANG ET AL.
5 of 10
TABLE 2
Clinical goal achievement rate by different initialization strategy (n = 62 patients per model).
Model
Number
Initial pass
Co-pilot pass
Rescued
Steps
UCSD
62
49 (79%)
61 (98%)
12/13
9.7 ± 6.0
Institutional T1
62
45 (73%)
60 (97%)
15/17
7.7 ± 5.2
Institutional T2
62
43 (69%)
61 (98%)
18/19
7.4 ± 5.6
Template-based
62
42 (68%)
60 (97%)
18/20
7.9 ± 6.5
automated optimization were deﬁned as rescued plans.
The number of optimization steps for rescued plans was
summarized as mean ± standard deviation across each
initialization methods.
3
RESULTS
Across all three KBP models, the PlanningCopilot
substantially improved clinical goal achievement rates
(Table 2). Pass rates increased from 79%, 73%, and
69% (KBP alone) to 98%, 97%, and 98% (after Copi-lot) for the UCSD, Institutional T1, and Institutional T2
models, respectively. The rescue rates for initially failed
plans were 92% (12/13), 88% (15/17), and 95% (18/19),
requiring optimization steps of 9.7 ± 6.0, 7.7 ± 5.2,
and 7.4 ± 5.6. The proportion of plans improved in
each metric is summarized in Table S2 and S3. Pair-wise comparisons among initially non-compliant cases
showed that KBP plans exhibited statistically signiﬁcant
inter-model differences in Lung V20, PTV Dmax, and
Esophagus Dmax (p < 0.05), whereas after the Copi-lot reﬁnement, these differences were eliminated and
only Cord Dmax retained signiﬁcant inter-model vari-ability (p < 0.01 for UCSD-T2 and T1–T2), indicating
that the reﬁnement process reduced model-dependent
dosimetric variation across most OARs.
As an additional non-KBP control, the template initial-ization alone achieved a clinical goal achievement rate
of 68% (42 of 62), consistent with the limited ability of
a single ﬁxed template to accommodate the anatomic
variability of this cohort. After Copilot reﬁnement, the
achievement rate increased to 97% (60 of 62), and the
total number of constraint violations was reduced from
33 to 6 (an 82% reduction). Among the rescued cases,
the Copilot signiﬁcantly reduced lung V20 (36.3% to
34.8%),lung mean dose (18.6 Gy to 18.4 Gy),and spinal
cord maximum dose (44.8 Gy to 43.1 Gy).
Moreover,the magnitude of improvement was greater
for initializations with lower initial plan quality: clinical
goal achievement increased by 19% for UCSD (79% to
98%), 24% for Institutional T1 (73% to 97%), and 29%
for Institutional T2 (69% to 98%) and template-based
(68% to 97%), as shown in Table 2. The Institutional
T2 model, conﬁgured for aggressive OAR sparing, had
the lowest baseline pass rate among KBP models but
achieved the largest improvement, suggesting that the
PlanningCopilot is particularly effective for KBP mod-els that prioritize dose reduction at the expense of initial
constraint compliance. The non-KBP template initializa-tion, despite having the lowest initial pass rate overall,
reached the same ﬁnal performance as the KBP models.
Despite these different starting points, all four initial-izations converged to nearly identical ﬁnal performance
(97% to 98%),indicating that the reﬁnement reduces the
dependence of ﬁnal plan quality on the initialization and
improves consistency across both KBP and non-KBP
starting points.
Dosimetric analysis revealed improvements in the
most frequently violated constraints (Figure 2). Lung
mean dose showed signiﬁcant reductions across all
four initializations (UCSD p = 0.001, Institutional T1
p < 0.001,Institutional T2 p = 0.002,template p = 0.007).
Lung V20 was signiﬁcantly reduced for the Institu-tional T1 and template initializations (both p = 0.001).
PTV Dmax remained stable across all initializations
(p > 0.05), indicating preserved target dose homogene-ity. Esophagus mean dose decreased signiﬁcantly for
the two institutional models (p = 0.002 and p = 0.012),
with no signiﬁcant change for UCSD or the template ini-tialization. Spinal cord maximum dose was signiﬁcantly
reduced for the template initialization (p = 0.026). For
esophagus maximum dose, the statistically signiﬁcant
changes for UCSD (p = 0.016) and the template initial-ization (p = 0.014) reﬂected small dose differences,with
all values remaining far below the clinical threshold.
Figure 3 shows the distribution of unmet DVH con-straints before and after the Copilot optimization. The
UCSD model had 13 plans that failed to meet all clini-cal goals, with 21 violations in total, primarily PTV Dmax
(n = 7), Cord Dmax (n = 5), and Lung Dmean (n = 5).
After optimization, this was reduced to 1 plan with 3 vio-lations.The Institutional T1 model showed 17 plans with
in total 25 violations, dominated by Lung Dmean (n = 9)
and Lung V20 (n = 8), reduced to 2 plans with 4 vio-lations. The Institutional T2 model had 19 plans with in
total 26 violations, reduced to 1 plan with 2 violations.
The template-based initialization had the highest num-ber of initial violations, with 20 plans and 33 violations
in total, dominated by lung V20 (n = 14), lung mean
dose (n = 5), and spinal cord maximum dose (n = 10),
reduced to 2 plans with 6 violations after Copilot reﬁne-ment.Across all four initialization strategies,lung-related
and spinal cord constraints were the most frequently
violated and were effectively resolved by the Copilot,
including from the non-KBP template baseline.

---

<!-- Page 6 -->

6 of 10
WANG ET AL.
FIGURE 2
DVH metric distributions across four initialization strategies (three KBP models and a standardized template) for the NSCLC
cohort (n = 62). Orange: initial plan; blue: after PlanningCopilot reﬁnement; red dashed line: clinical constraint. Paired plans connected by gray
lines; P values from Wilcoxon signed-rank test.

---

<!-- Page 7 -->

WANG ET AL.
7 of 10
FIGURE 3
Unmet DVH constraints across four initialization
strategies before (Init) and after PlanningCopilot reﬁnement (Copilot)
for the NSCLC cohort (n = 62).
Figure 4 illustrates the optimization trajectory for
a representative case with initial Lung V20 exceed-ing 40%. The PlanningCopilot required 11 iterative
steps to achieve full constraint compliance, employing a
combination of reduce-mean-dose (red), reduce-Dmax
(orange), and reduce-dose-at-volume (blue) actions.
The trajectory demonstrates characteristic trade-off
behavior. Aggressive lung sparing between steps 2–5
temporarily elevated PTV Dmax above 68 Gy,which was
subsequently corrected through targeted Dmax reduc-tion actions. Small increases in esophagus and cord
maximum dose reﬂect dose redistribution while higher-priority lung constraints were prioritized, and these
structures remained well below their clinical thresholds
throughout.By step 11,all eight dosimetric indices satis-ﬁed clinical constraints,with Lung V20 reduced from 42%
to 28% and Lung Dmean decreased from 24 to 19 Gy.
The corresponding dose distributions show progressive
retraction of the 20 Gy isodose line from contralateral
lung tissue.
Despite high overall rescue rates, a small number
of cases remained non-compliant after optimization as
shown in Table 3.One patient (Lung025) failed across all
four initializations due to violations in Lung Dmean,PTV
Dmax, and Cord Dmax. This patient had a large, cen-trally located PTV (489 cc) with extensive mediastinal
involvement and signiﬁcant overlap with the heart and
contralateral lung, representing an anatomically chal-lenging case where physical optimization limits were
approached. For the Institutional T1 model, one addi-tional patient (Lung054) had a borderline PTV Dmax
violation (66.7 Gy, Volume = 770 cc). The same patient
(Lung025) also remained non-compliant under the non-KBP template initialization, indicating that this failure
stems from the patient’s anatomy rather than from any
particular initialization or model.Even in these challeng-ing cases, the Copilot-optimized plans achieved lower
doses compared to KBP-only plans, suggesting that
these failures reﬂect physical optimization limits rather
than algorithmic shortcomings.
4
DISCUSSION
This study evaluated the PlanningCopilot, an LLM-guided plan reﬁnement system, as a model-agnostic
post-processing
layer
for
KBP. Across
62
locally
advanced NSCLC cases and three KBP models with dif-ferent baseline performance levels, the Copilot consis-tently improved clinical goal achievement and rescued
88–95% of initially non-compliant plans. These ﬁnd-ings indicate that an LLM-guided reﬁnement framework
can effectively bridge the gap between KBP-generated
plans and institution-speciﬁc clinical requirements with-out requiring model-speciﬁc retraining. The cohort also
spans a wide range of target sizes (421.3 cc ± 254.6
cc), including large and centrally located lesions, so the
broad distribution of initial KBP plan quality reﬂects the
anatomical difﬁculty of these cases rather than a deﬁ-ciency of the KBP models. To our knowledge, this is the
ﬁrst study to evaluate an LLM-guided plan reﬁnement
agent across multiple KBP conﬁgurations.
Unlike prior LLM-based planning systems that work
on research-oriented platforms such as PortPy or in-house inverse treatment planning systems for plan
optimization,16,17 the PlanningCopilot operates directly
on the Eclipse TPS via ESAPI so that plans are gen-erated and evaluated within the same clinical TPS
environment.The system uses KBP-generated plans as
its starting point and applies existing planner knowl-edge to minimize the risk of creating inferior plans,which
removes the need to retrieve similar historical plans
or provide reference cases as in-context examples.17
Moreover, the system acts through our structured action
space of PlanAct that embeds clinical expertise and
has been previously benchmarked against high-quality
human plans. PlanAct itself provides the set of exe-cutable optimization actions but does not determine
which action to apply or how to parameterize it. This
design constrains the LLM to choose from a set of vali-dated actions rather than generating arbitrary parameter
values and reduces the risk of implausible plan modiﬁ-cations. In contrast, prior LLM-based planning systems
either adjust only objective weights or allow the LLM to
propose free-form parameter changes across a broad
range of objectives and constraints.16
A key challenge in applying LLMs to treatment plan-ning is the possible hallucinations. Existing LLM-based
planning frameworks have attempted to address this

---

<!-- Page 8 -->

8 of 10
WANG ET AL.
FIGURE 4
Representative optimization trajectory for a single patient case. (A) Evolution of dosimetric indices across 11 reﬁnement steps.
Different colors indicate action types. Pink shaded regions indicate clinical constraint thresholds. (B) Axial and coronal dose distributions at Step
1 (initial KBP plan), Step 6 (intermediate), and Step 11 (ﬁnal reﬁned plan). Isodose lines shown at 60 Gy (yellow), 42 Gy (cyan), 30 Gy (orange),
and 20 Gy (blue).
TABLE 3
Dosimetric comparison for challenging cases where the PlanningCopilot optimized plans had unmet DVH objectives.
Lungs
PTV
Heart
Esophagus
Cord
Model
Patient
V20
Dmean
Dmax
V30
Dmean
Dmax
Dmax
Constraint
< 37 %
< 20 Gy
< 66 Gy
< 50 %
< 34 Gy
< 66 Gy
< 45 Gy
UCSD
Lung025
32.8
20.3
70.6
34.4
26.7
64.3
51.9
Institutional T1
Lung025
34.7
20.6
67.3
40.2
30.4
64.6
45.5
Lung054
34.0
20.0
66.7
24.9
32.8
64.6
44.9
Institutional T2
Lung025
36.3
20.9
66.5
43.2
30.9
64.3
44.6
Template-Based
Lung021
34.9
19.8
66.6
38.1
26.3
64.2
46.7
Lung025
35.8
20.6
69.4
42.8
33.0
68.2
50.7
Note: Values in bold indicate metrics exceeding constraints.

---

<!-- Page 9 -->

WANG ET AL.
9 of 10
issue by incorporating evaluation agents or relying on
human oversight for plan review. To mitigate this risk,
we implemented a multi-agent veriﬁcation structure.
The Evaluator agent compares DVH metrics against
predeﬁned clinical thresholds and generates a struc-tured assessment of constraint status. Because this
assessment is performed by an LLM, numerical mis-interpretation remains possible. The Supervisor agent
then independently re-checks the same DVH values
and thresholds using strict comparison rules, and the
system proceeds only if the evaluation is conﬁrmed.
This two-step evaluation process operates indepen-dently of the planner’s reasoning process, introduces
redundancy before action selection. The hallucination
may also affect action selection and parameter conﬁg-uration. In the current framework, this risk is partially
mitigated by the clinically validated action library of
PlanAct,which constrains the LLM to select from a ﬁxed
set of operations with bounded parameter ranges,rather
than generating arbitrary plan modiﬁcations. Regard-ing security, the framework transmits only de-identiﬁed
DVH metrics and never allows the LLM to act directly
on the treatment planning system. A locally deployed
model would further reduce data privacy risk for clinical
use.
The demonstrated consistency of the PlanningCopilot
across KBP models is clinically relevant. Although KBP
can generate reasonable initial plans,performance often
varies due to differences in training data, institutional
preferences, and objective settings. As a result, clinics
frequently need local model retraining or manual tuning
to achieve reliable constraint compliance.5 The Plan-ningCopilot provides an alternative strategy in which
publicly available KBP models can serve as an initial
starting point, and automated reﬁnement aligns plans
with local clinical goals. Interestingly, the KBP model
conﬁgured for aggressive OAR sparing showed the
largest improvement after reﬁnement (Figure 2 and 3),
suggesting that this approach may be effective even
in workﬂows that prioritize dose reduction to OARs
while relying on subsequent optimization to achieve full
constraint compliance. By reducing reliance on model-speciﬁc retraining,this framework can help improve plan
consistency across institutions with varying levels of
planning expertise. Although the present study uses
KBP as the source of the initial plan, the reﬁnement
framework itself is not speciﬁc to KBP. The Planning-Copilot operates on structured dosimetric feedback and
a ﬁxed action space, both of which are independent of
how the initial plan is produced. The same reﬁnement
process could in principle be applied to initial plans from
other sources. To test this directly, we included a non-KBP template baseline, in which a single ﬁxed objective
template was applied identically to all patients. Starting
from this template,the Copilot improved the clinical goal
achievement rate from 68% to 97%, comparable to the
rates achieved from the three KBP initializations.
At the same time, the ﬁxed template produced
the largest number of initial constraint violations and
retained the most residual violations after reﬁnement.
This disadvantage also extended to the absolute dose
levels achieved. After reﬁnement, the template-based
plans retained higher OAR doses than the KBP-initialized plans. This was most evident in lung V20
(29.6% versus 26.1% to 26.6%) and lung mean dose
(16.4 Gy versus 15.2 to 15.5 Gy). This is partly bea-cuse KBP adapts the initial optimization objectives to
each patient’s geometry and anatomy, whereas a ﬁxed
template applies the same objectives regardless of
target size, location, or proximity to OARs. Given the
wide anatomic variability of locally advanced NSCLC, a
single ﬁxed template cannot provide a consistently suit-able starting point. The Copilot therefore functions as
a model-agnostic reﬁnement layer that improves plan
quality across different initializations,rather than replac-ing KBP. While it can bring a non-KBP initialization to
a comparable constraint achievement rate, a patient-adapted KBP starting point still yields lower ﬁnal OAR
doses. This underscores the complementary value of
KBP beyond pass or fail compliance.
Although this study focused on IMRT for LA-NSCLC,
the PlanningCopilot framework can be applied to other
treatment settings. Because the LLM operates on struc-tured dosimetric feedback and interacts with the Eclipse
TPS via ESAPI, the same framework could be applied
to other techniques including volumetric modulated arc
therapy (VMAT). Similarly, extension to other disease
sites would primarily require updating site-speciﬁc con-straint deﬁnitions and the associated planning knowl-edge base in the prompts with the core framework
remaining unchanged. However, this work has several
limitations. The present evaluation is homogeneous in
several respects: 1) it used a single prescription (60 Gy
in 30 fractions),2) a single disease site,3) a single deliv-ery technique (IMRT), 4) a ﬁxed nine-beam template,
and 5) standardized PTV coverage. This controlled set-ting was chosen deliberately to isolate the effect of the
reﬁnement framework across KBP models, but it limits
the generalizability of the present results. Future work
will include evaluation across additional disease sites,
different fractionation schemes, and extend to other
treatment modalities. We will also assess the frame-work’s performance under different LLMs to evaluate
its robustness to model upgrades. In particular, we plan
to integrate beam angle optimization (BAO) or adaptive
beam arrangement strategies to the system, including
emerging LLM-guided BAO frameworks.
5
CONCLUSION
In this study, we evaluated the PlanningCopilot, an
LLM-guided
plan
reﬁnement
system
designed
as
a
model-agnostic
post-processing
layer
for
KBP.

---

<!-- Page 10 -->

10 of 10
WANG ET AL.
Across three KBP models with varying baseline per-formance, the Copilot substantially improved clinical
goal achievement rates and consistently rescued plans
that initially failed to meet institutional constraints. By
functioning
as
a
reﬁnement
layer, the
framework
enhances the reliability and portability of KBP with-out requiring model-speciﬁc retraining. These ﬁndings
suggest that an LLM-guided planner may provide
a practical strategy for improving plan consistency
across diverse clinical environments while maintaining
integration within existing treatment planning workﬂows.
ACKNOWLEDGMENTS
The authors have nothing to report.
CONFLICT OF INTEREST STATEMENT
The authors declare no conﬂicts of interest.
REFERENCES
1. Cho B. Intensity-modulated radiation therapy: a review with a
physics perspective. Radiat Oncol J. 2018;36(1):1–10. doi:10.
3857/roj.2018.00122
2. Bortfeld T. IMRT: a review and preview. Phys Med Biol.
2006;51(13):R363–79. doi:10.1088/0031-9155/51/13/R21
3. Berry SL, Boczkowski A, Ma R, Mechalakos J, Hunt M. Interob-server variability in radiation therapy plan output: results of a
single-institution study. Pract Radiat Oncol. 2016;6(6):442–449.
doi:10.1016/j.prro.2016.04.005
4. Nelms BE, Robinson G, Markham J, et al. Variation in external
beam treatment plan quality: an inter-institutional study of plan-ners and planning systems. Pract Radiat Oncol. 2012;2(4):296–
305. doi:10.1016/j.prro.2011.11.012
5. Zhang J, Ge Y, Sheng Y, et al. Knowledge-based tradeoff hyper-planes for head and neck treatment planning. Int J Radiat Oncol
Biol Phys. 2020;106(5):1095–1103. doi:10.1016/j.ijrobp.2019.12.
034
6. Zhang J, Wu QJ, Xie T, Sheng Y, Yin FF, Ge Y. An ensem-ble approach to knowledge-based intensity-modulated radiation
therapy planning. Front Oncol. 2018;8:57. doi:10.3389/fonc.2018.
00057
7. Fogliata A,Cozzi L,Reggiori G,et al.RapidPlan knowledge based
planning: iterative learning process and model ability to steer
planning strategies. Radiat Oncol. 2019;14(1):187. doi:10.1186/
s13014-019-1403-0
8. Guo H, Kunkyab T, Lei Y, et al. PlanAct: an eclipse scripting
API-based module embedding clinical optimization strategies
for automated planning in locally advanced non-small cell lung
cancer. J Appl Clin Med Phys. 2025;26(10):e70304. doi:10.1002/
acm2.70304
9. Thirunavukarasu AJ, Ting DSJ, Elangovan K, Gutierrez L, Tan
TF, Ting DSW. Large language models in medicine. Nat Med.
2023;29(8):1930–1940. doi:10.1038/s41591-023-02448-8
10. Singhal K,Azizi S,Tu T,et al.Large language models encode clin-ical knowledge. Nature. 2023;620(7972):172–180. doi:10.1038/
s41586-023-06291-2
11. Wang Y, Dai Y, Wang R, et al. Integrating large language mod-els for enhanced predictive analytics in healthcare. npj Digit Med.
2026.
12. Wu J, Wang Y, Zhong Z, et al. Vision-language foundation model
for 3D medical imaging. npj Artif Intell. 2025;1(1):17.
13. Putz F, Haderlein M, Lettmaier S, Semrau S, Fietkau R, Huang Y,
2024.“Exploring the capabilities and limitations of large language
models for radiation oncology decision support.” Int J Radiat
Oncol Biol Phys 118 (4): 900–904. doi:10.1016/j.ijrobp.2023.11.
062
14. Yalamanchili A, Sengupta B, Song J, et al. Quality of large
language model responses to radiation oncology patient care
questions. JAMA Netw Open. 2024;7(4):e244630. doi:10.1001/
jamanetworkopen.2024.4630
15. Dennstädt Fo, Hastings J, Putora PM, et al. Exploring capabilities
of large language models such as ChatGPT in radiation oncology.
Adv Radiat Oncol. 2024;9(3):101400. doi:10.1016/j.adro.2023.
101400
16. Wang Q, Wang Z, Li M, et al. A feasibility study of automating
radiotherapy planning with large language model agents. Phys
Med Biol. 2025;70(7):075007. doi:10.1088/1361-6560/adbff1
17. Liu S, Pastor-Serrano O, Chen Y, et al. 2025. “Automated
radiotherapy
treatment
planning
guided
by
GPT-4vision.”
arXiv:2406.15609. Preprint, arXiv, April 8. doi:10.48550/arXiv.
2406.15609
18. Guo H, Wang Z, Kunkyab T, et al. PlanningCopilot: An agentic
framework integrating ESAPI modules for autonomous treatment
planning in lung radiotherapy. Med Phys. 2026:e70665. doi:10.
1002/mp.70665
19. Covele BM, Puri KS, Kallis K, Murphy JD, Moore KL. ORBIT-RT:
a real-time, open platform for knowledge-based quality control
of radiotherapy treatment planning. JCO Clin Cancer Inform.
2021(5):134–142. doi:10.1200/CCI.20.00093
20. Wang Z, Guo H, Lei Y. et al. Improving portability of knowledge-based planning using an LLM-driven plan reﬁnement framework.
In 2026 Joint AAPM| COMP Annual Meeting & Exhibition. AAPM
2026.
SUPPORTING INFORMATION
Additional supporting information can be found online
in the Supporting Information section at the end of this
article.
How to cite this article: Wang Z, Guo H, Lei Y,
et al. Improving portability of knowledge-based
planning using an LLM-driven plan reﬁnement
framework in lung radiotherapy. Med Phys.
2026;53:e70657.
https://doi.org/10.1002/mp.70657

---
