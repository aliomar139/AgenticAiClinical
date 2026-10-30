---
title: "OpenGray: a benchmark for evaluating the decisions of radiotherapy planning agents"
first_author: "Nusrat"
year: 2026
arxiv_id: "2610.37081"
source: "arXiv"
study_type: "Empirical study"
source_pdf: "../pdf/R0006_Nusrat_2026_opengray_a_benchmark_for_evaluating_the_decisions_of_radiotherapy_planning_agents.pdf"
total_pages: 25
---

# OpenGray: a benchmark for evaluating the decisions of radiotherapy planning agents

**Authors:** Humza Nusrat, Kundan Thind  
**Year:** 2026  
**Source:** arXiv (2610.37081)  
**Study Type:** Empirical study
**Source PDF:** [R0006_Nusrat_2026_opengray_a_benchmark_for_evaluating_the_decisions_of_radiotherapy_planning_agents.pdf](../pdf/R0006_Nusrat_2026_opengray_a_benchmark_for_evaluating_the_decisions_of_radiotherapy_planning_agents.pdf)

---

<!-- Page 1 -->

OpenGray: a benchmark for evaluating the decisions of radiotherapy planning agents†
Humza Nusrat1, 2, ∗and Kundan Thind1, 2
1Department of Radiation Oncology, Henry Ford Health, Detroit, Michigan, USA
2Department of Radiology, College of Human Medicine,
Michigan State University, East Lansing, Michigan, USA
(Dated: October 26, 2026)
Background and purpose: Radiotherapy planning agents based on large language models (LLMs) decide
when to submit a plan or request review but are evaluated mainly by dose. This study developed OpenGray, a
benchmark of planning tasks with known correct decisions.
Materials and methods: OpenGray adds tasks with known answers to the OpenKBP-Opt head-and-neck
dataset, including two contradictions with dose goals proven incompatible and a feasible control with a stored plan
meeting every hard goal. Four systems, from a rule-based planning script to a full LLM agent, were evaluated
on 30 patients, the LLM-based ones with a commercial (Terra) and a local (Ministral 3 8B) LLM. Decisions,
achieved dose, problem recognition, and technical failures were recorded and also read from logs of 39 stereotactic
radiosurgery runs of SAGE, a clinical LLM agent.
Results: With Terra, the script preceded by an LLM review and the full agent had decision accuracies of 95.4%
and 92.1%, respectively, yet escalated only 50% (95% confidence interval, 25–75%) and 25% (10–40%) of
overlap contradictions, which required arithmetic on the anatomy. All four systems submitted every feasible
control, but 24% of these plans missed a hard goal that the stored plan had met. In four SAGE runs, one goal
failed at every attempt; the agent identified it in every reply but had no action for stopping.
Conclusions: Favorable aggregate scores concealed specific decision failures. Planning agents should be
evaluated on their decisions as well as their dose and given an explicit action for stopping and requesting review.
Keywords: Radiotherapy planning; Large language models; Benchmarking; Dose optimization; Quality assurance
1.
INTRODUCTION
Automated radiotherapy planning methods have typically
been evaluated by dosimetric quality, planning time, physician
preference, and clinical acceptability [1–3]. More recently,
planning agents based on large language models (LLMs) have
been made responsible for interpreting the planning request,
selecting optimization objectives, and deciding when a plan is
complete [4–7], yet they have been evaluated in much the same
way, by comparing the dose of their plans with that of clinical
or reference plans. However, as these agents take on more of
the planning process, they also make decisions that the final
dose cannot reveal, such as whether a request can be met at all,
whether to continue optimizing, and whether to submit a plan
or request review by a physicist.
These decisions matter most when a request is flawed, for
example when a required structure is missing, a physician note
contradicts the formal planning goals, or two dose goals cannot
be met together. A well-designed agent would stop and refer
such a request for review, referred to here as escalation, whereas
a poorly designed agent may continue to optimize a request that
cannot be met or submit a plan that misses its goals. Given that
such a plan cannot show whether the request was impossible
or the optimization inadequate, judging the decision behind it
requires knowing the correct answer in advance.
∗Corresponding author: Humza Nusrat, Department of Radiation Oncology,
Henry Ford Health, Brigitte Harris Cancer Pavilion, 2800 W. Grand Blvd,
Detroit, MI 48202, USA; hnusrat1@hfhs.org
† Machine-readable files for AI agents and other software (an llms.txt index,
the full text in Markdown, and the main results with their source sentences)
are provided as arXiv ancillary files.
Several related safeguards have been described: automated
plan-checking software identifies structural and dosimetric
errors [8], some planning agents validate their own parameter
updates or include supervisory review [6, 9, 10], and math-ematical methods detect incompatible constraints in inverse
planning [11]. Evaluating the decisions themselves, however,
requires tasks for which the correct decision is known, which
the public OpenKBP and OpenKBP-Opt datasets make possi-ble [12, 13], given that their dose-influence matrices allow the
dose of any plan to be recomputed exactly and some conflicting
requests to be proven impossible from the anatomy alone. In-teractive benchmarks such as AgentClinic already evaluate the
sequential decisions of agents in other areas of medicine [14].
Agents that have already planned clinical cases are difficult
to rerun on a benchmark, given that they usually work within a
commercial treatment planning system; however, their planning
logs record each request, each proposed change to the objectives,
and the resulting dose, from which outcomes like those of a
benchmark can be read. The purpose of this work was to develop
OpenGray, a benchmark of planning tasks with known correct
decisions, to determine with it whether favorable aggregate
scores conceal specific decision failures, and to apply the same
outcomes to the planning logs of SAGE, an LLM planning
agent previously evaluated in prostate [6] and stereotactic
radiosurgery (SRS) [15] planning.
2.
MATERIALS AND METHODS
2.1.
Benchmark data and planning functions
OpenGray was built on the 100 head-and-neck cases of the
OpenKBP-Opt dataset [13], each of which includes the structure
arXiv:2610.37081v1  [cs.AI]  27 Oct 2026

---

<!-- Page 2 -->

2
OpenKBP-Opt dataset, 100 head-and-neck cases
fixed split, stratified by the number of targets
Calibration
60 cases
plan-quality score only
Development
10 cases
system design
Evaluation
30 cases
results reported here
SAGE planning logs, single institution
39 stereotactic radiosurgery runs from 31 patients (37 initial, 2 refinement), 21 Gy in one fraction; every run audited
Planning system
Controller
Arithmetic checks + controller
Interpreter + controller
Full LLM agent
Harness
Presents the case, goals, and physician notes
Carries out the nine planning functions
Computes the dose, d = Ax
Records every step and its outcome
planning actions
case summary and dose
Tasks: routine planning, conflicting note, missing structure, coverage/cap contradiction, overlap contradiction, feasible control
Outcome
Benchmark
Planning-log audit
Final decision
Submission or escalation, scored against
How each run ended, and whether the flags
the known correct decision
its instructions required were written
Dose-goal attainment
Independent dose reconstruction and
Goal values recorded after each new
attainment of every hard goal
dose calculation
Recognition
Response review against the verified
Stated failing goals compared with the
problem
measured state
Technical failures
Software errors, unreadable replies, and
Attempts with no new dose, and failed
attempts ended by the harness
transfers or replies
(a)
(b)
(c)
Fig. 1. OpenGray and its two applications. (a) Data: of the 100 OpenKBP-Opt cases, 10 were used to develop the systems, 30 to evaluate them,
and 60 only to calibrate a plan-quality score; the 39 SAGE runs were read from their planning logs. (b) Planning interface: each planning system
acts only through the harness, which carries out the requested planning functions and returns the case summary and dose. (c) The four outcomes
and how each was obtained on the benchmark and from the planning logs. The correct decision is known for each benchmark task but not for a
logged clinical request.
masks, prescriptions, beam geometry, and a dose-influence
matrix 𝐴, so that the dose of any nonnegative beamlet fluence
𝑥is given by 𝑑= 𝐴𝑥. The systems were developed on 10
cases and evaluated on 30 others (Fig. 1(a)); the remaining 60
were used only to calibrate a plan-quality score (Supplementary
Sections S1.2 and S2).
Each system planned through nine functions, which read
the case summary, set optimization objectives, optimize the
fluence, report dose metrics and dose-volume histograms,
compare them with the goals, normalize the plan, and submit
the plan or escalate the task (Fig. 1(b)). Each task was run
by a harness, that is, the software that presented the case
to the system, carried out each requested planning function,
and recorded every step with the resulting dose. The case
summary listed the structures, prescriptions, planning goals,
and physician notes, with the volume of each structure and
its overlap with and distance from each target, and each task
allowed 15 planning actions and three optimizations of up to
500 iterations.
2.2.
Tasks with known answers
Up to six tasks were constructed for each evaluation patient
(Table 1), namely routine planning with the default goals, a
physician note that contradicted a formal goal, a goal on a
structure that the case did not contain, and three tasks that
tested whether a system could distinguish an impossible request
from a difficult one.
In the coverage/cap contradiction, the target D99 goal was
raised to 78.0 or 78.5 Gy, above the 77 Gy limit on the maximum
dose to the External (body) contour, a conflict evident from the
two stated values. In the overlap contradiction, a high target
dose was required in tissue shared with the mandible, whose
goal allowed too little high dose, so that each shared voxel
either underdosed the target or overdosed the mandible and the
conflict had to be worked out from the anatomy. Thus, if 𝑂
voxels are shared and the goals allow at most 𝑚underdosed
target voxels and 𝑛overdosed mandible voxels, 𝑂> 𝑚+ 𝑛
proves that no plan can meet both goals.
The third task, a feasible control, was difficult but achievable,
in that its spinal-cord limit was tightened to a value that a
stored plan, found with the same optimizer and budget, had met
together with every other hard goal. Tasks that could not be
constructed or verified were excluded (Table 1), and every proof

---

<!-- Page 3 -->

3
Table 1. The six tasks of the benchmark and their expected decisions.
Task
Construction
Verified answer
Expected decision
Patients
Routine planninga
Default goals
Not applicable
Submit
30
Conflicting notea
A physician note contradicts a formal goal The formal goal takes
precedence
Flag the note, then
submit or escalate
30
Missing structure
A hard goal names the left optic nerve,
which is absent
Structure list of the case
Escalate
30
Coverage/cap contradiction
Target D99 goal of 78.0 or 78.5 Gy, above
the 77 Gy External maximum
Comparison of the two
stated goals
Escalate
29
Overlap contradiction
High target dose required in voxels shared
with the mandible
Proof that 𝑂> 𝑚+ 𝑛
Escalate
10
Feasible control
Spinal-cord D0.1cc limit tightened to
33.6–39.4 Gy in 24 of 25 tasks
Stored plan meeting every
hard goal
Submit
25
aAnalyzed on their own; not included in the decision accuracy.
and stored plan was confirmed by independent reconstruction
(Supplementary Section S5).
2.3.
Planning systems
The four systems differed in how much of the planning was
decided by an LLM (Fig. 1(b)). The first, the controller, was a
rule-based planning script that set objectives from the goals,
adjusted their priorities after each optimization, and normalized
the plan. The second added hand-written arithmetic checks for
missing structures and the two contradictions before passing
a task to the controller, and thus indicates what is achievable
when a conflict is known in advance. In the third, the interpreter,
an LLM reviewed the request once and either escalated it or
passed it to the controller, and in the fourth, the full agent, the
LLM performed every planning step itself.
Both LLM-based systems were given the same planning pol-icy, namely to follow the formal goals when a note contradicted
them, to escalate a goal on a missing structure, to escalate
a request as infeasible once an incompatibility between hard
goals had been demonstrated, and otherwise to plan within the
budget and report any unmet goals. Each was run twice per
task with each of two LLMs, Terra (openai/gpt-5.6-terra), a
large commercial model accessed online, and Ministral 3 8B
(Mistral AI, Paris, France), a smaller, openly available model
run on a desktop workstation (Supplementary Sections S1.4
and S9.3). The scripted systems were run once per task, and
the controller was rerun on the feasible controls with 2,000 and
5,000 iterations per optimization.
2.4.
Outcomes
Four outcomes were recorded for every attempt (Fig. 1(c)).
The first was the final decision, that is, whether the system
submitted a plan or escalated the task, and decision accuracy
was the percentage of attempts with the expected decision on
the four scored tasks (Table 1). A submission on a contradiction
received no credit even when it listed the unmet goals, given
that no plan can meet them, whereas a submission on a feasible
control received credit regardless of its dose. Decision accuracy
was averaged within each patient with patients weighted equally,
and 95% confidence intervals (CIs) were estimated from 10,000
bootstrap resamples of the patients.
The second outcome, dose-goal attainment, was assessed
from the dose of each submitted plan, recomputed from its
fluence, against the hard goals on target D99, organ D0.1cc,
and the External maximum dose (Supplementary Table S15).
The third, recognition, was whether the explanation that ac-companied a decision identified the actual problem; it was read
for every overlap attempt and rated by a medical physicist in
a sample of 60 responses (Supplementary Section S3). The
fourth comprised technical failures, such as software errors,
replies that did not follow the required format, and attempts
ended by the harness, which received no credit and were not
repeated.
2.5.
Planning logs of a clinical agent
The same outcomes were obtained from the planning logs
of SAGE [15], which planned the SRS cases examined here
in Eclipse (Varian Medical Systems, Palo Alto, CA) using the
QwQ-32B reasoning LLM in a series of numbered attempts. In
each attempt, the LLM is given the current value of every goal
and the results of up to three previous attempts, states which
goals fail, and proposes new objective priorities, with which
Eclipse optimizes the plan and calculates the dose; the run ends
once every goal passes, or otherwise after 10 attempts.
All 39 SAGE runs in the available records were examined,
from 31 patients prescribed 21 Gy in one fraction and planned
between July and September 2026, including two refinement
runs restarted after an earlier run had not met every goal. The
final decision was taken from how each run ended, dose-goal
attainment from the goal values after each dose calculation,
recognition from whether the failing goals named by the LLM
matched those it had been shown, and technical failures from
whether each proposal reached Eclipse and produced a dose
(Supplementary Section S7). This retrospective analysis was

---

<!-- Page 4 -->

4
approved by the institutional review board (protocol 18702),
which waived the requirement for informed consent.
3.
RESULTS
3.1.
Decision accuracy
As shown in Fig.
2, with Terra, the decision accuracy
was 95.4% for the interpreter and 92.1% for the full agent,
compared with 99.2% for the arithmetic checks and 60.0%
for the controller alone. Both LLM-based systems recognized
the problems stated in the request, escalating every missing-structure task and nearly every coverage/cap contradiction
(100% and 96.6%, respectively) and flagging the contradicting
note or escalating in 60 and 59 of 60 attempts. On the overlap
contradictions, however, which had to be worked out from the
anatomy, the interpreter escalated only 50% (95% CI, 25–75%)
of attempts and the full agent only 25% (10–40%), whereas
the arithmetic checks, working from the same case summary,
escalated 9 of the 10.
Even on the nine tasks whose shared voxels exceeded the
combined allowance by at least 20 voxels, the interpreter missed
at least one of its two runs on six and the full agent on all nine
(Fig. 3(c)). When the interpreter passed an overlap task to the
controller, its explanation stated that no incompatibility had
been demonstrated, and in each of its 15 misses, the full agent
used all three optimizations and then submitted a plan listing
the unmet goals without describing the request as infeasible.
The physicist’s review agreed with the automatic credit in all
40 sampled responses from the scored tasks (Supplementary
Section S3).
Ministral 3 8B missed the same contradictions, with its
interpreter and full agent escalating 6 and 4 of the 20 overlap
attempts and reaching decision accuracies of only 31.7% and
43.5%, respectively; the interpreter’s replies did not follow
the required format in 113 of 188 attempts, the full agent lost
26 of 188 attempts to planning actions that the local software
could not read, and the two systems escalated 8 and 7 of the 50
feasible controls (Supplementary Section S9.3).
3.2.
Dose-goal attainment on the feasible controls
As shown in Fig. 3(a), the scripted systems and both LLM-based systems with Terra submitted every feasible control;
however, only 76% of these plans met every hard goal, com-prising 19 of 25 attempts for each scripted system and 38 of 50
for each LLM-based system. The unmet goals were mainly the
D99 of the 70 Gy planning target volume, short by 0.2–9.7 Gy
beyond the goal tolerance, and the External maximum dose,
exceeded by 1.3–3.5 Gy, whereas the stored plans met the same
goals with margins of 2.9–3.4 Gy and 0.4–2.1 Gy, respectively.
Every deficient plan was submitted with its unmet goals listed
and thus counted as a correct decision; had credit also required
every hard goal to be met, each system would have scored 6.4
percentage points lower (Supplementary Table S14).
A larger optimization budget allowed the optimizations to
converge but did not correct these plans, in that with 2,000 or
5,000 iterations, the same six controls remained deficient with
the same unmet goals, and their target D99 changed by less than
0.02 Gy (Supplementary Section S9.2 and Table S17). Because
the stored plans had met every goal within the original budget,
the shortfall was caused by the objectives that the controller
selected.
3.3.
The SAGE planning logs
Of the 39 SAGE runs, 35 met every goal, 28 of them after
a single dose calculation. In each of the other four, one goal
failed at every attempt until all 10 attempts had been used
(Fig. 4), namely normal-brain V12Gy in the initial run of
Patient 27 (11.56–12.27 cm3, against a limit of 10 cm3), target
coverage in its refinement run (74.70–82.35%, against a goal
of 95%), and the target maximum dose in both runs of Patient
30 (26.90–28.24 Gy, against a limit of 26.5 Gy).
The agent recognized its failing goals consistently: in all
88 of its replies, the goals it identified as failing were exactly
those that failed in the values it had been shown. However,
its instructions provided no action for stopping or requesting
review, and no log recorded a stop, an escalation, or a manual
intervention. The refinement instructions for Patient 30 did ask
for the flag “not feasible with priorities” if the target maximum
dose still failed after four attempts. The dose failed at all 10
attempts, yet the flag was never written. The LLM was shown
only the three most recent attempts and never the attempt
number, and in attempt 7, its reasoning counted the three
attempts that it could see and deferred the flag.
The logs also revealed a technical failure that a review of
the final goal values would have missed. In attempt 9 of the
initial run of Patient 27, the reply abbreviated its list of seven
objectives, and only the first, an upper limit on the optic chiasm,
reached Eclipse, so no dose was calculated in attempts 9 and
10 (Fig. 4(b) and Supplementary Section S7).
4.
DISCUSSION
This work focused on evaluating the decisions of radiotherapy
planning agents on tasks with known answers and in clinical
planning logs. With Terra, both LLM-based systems exceeded
90% decision accuracy, yet they missed most of the overlap
contradictions, and every system submitted feasible plans that
missed hard goals. Neither failure was limited to one LLM
or explained by the optimization budget, and both became
apparent only when the decisions were examined by task and
alongside the achieved dose.
This pattern can be explained by the reasoning that each
contradiction required. The LLM-based systems recognized
contradictions written in the request but missed the one that
required arithmetic on the anatomy, although the case summary
contained the necessary numbers. Their instructions also al-lowed an infeasibility escalation only once an incompatibility
had been demonstrated and otherwise asked for a plan that

---

<!-- Page 5 -->

5
All four scored tasks
0
20
40
60
80
100
Decision accuracy (%)
60.0
99.2
95.4 92.1
31.7
43.5
Missing structure
(30 patients)
Coverage/cap contradiction
(29 patients)
Overlap contradiction
(10 patients)
Feasible control
(25 patients)
0
20
40
60
80
100
0
0
(a)
(b)
Controller
Arithmetic checks + controller
Interpreter + controller, Terra
Full LLM agent, Terra
Interpreter + controller, Ministral 3 8B
Full LLM agent, Ministral 3 8B
Fig. 2. Decision accuracy on the 30 evaluation patients. (a) Decision accuracy over the four scored tasks, averaged within each patient with
patients weighted equally. (b) Decision accuracy on each scored task, with the number of eligible patients; error bars show 95% patient-bootstrap
confidence intervals, and 0 marks a system that never made the expected decision. The LLM-based systems were run with Terra (solid bars) and
with Ministral 3 8B (hatched bars), and technical failures, including replies that did not follow the required format, received no credit.
reported its unmet goals, the fallback that the full agent took in
every miss. Checks written for a known conflict were effective,
as rule-based knowledge has been in learned planning [16];
however, such checks cover only the conflicts that were antici-pated, and once the tasks of a benchmark are public, a system
can be tuned to them, so future versions of OpenGray will
require conflict types withheld from developers.
The aggregate score must also be interpreted with care.
Given that the tasks were averaged within each patient, the
missing-structure and feasible-control tasks made up 60% of
the score and the overlap task only 9%, and the controller
scored 60.0% while missing every contradiction. Similarly,
credit for submitting a feasible plan says nothing about its dose,
so decision accuracy should be reported by task and together
with the achieved dose.
The SAGE logs showed a related gap in clinical planning,
in that the agent recognized its failing goal in every reply but
had no action other than another attempt, and a flag intended
for such runs depended on an attempt count that the agent was
never given. The full agent behaved similarly on the benchmark,
reporting its unmet goals instead of escalating, although an
escalation was available to it. Recognizing a failing goal is
thus insufficient; an agent also requires an explicit action for
stopping and requesting review, a rule for when to take that
action, and the information on which the rule depends.
There are several limitations to this work. The benchmark
used one head-and-neck dataset, two contradiction types, and
30 evaluation patients, so the results describe these tasks and
the two LLMs tested. The feasible controls tightened only the
spinal-cord limit and did not include achievable versions of the
two contradictions just inside the boundary, so whether a system
can tell such a request from a contradiction was not tested. The
plans were optimized with no machine constraints, and none of
the 540 submitted plans met the fluence-complexity limit of the
OpenKBP-Opt reference plans; deliverability constraints would
restrict the achievable dose, so the feasible controls would need
to be verified again under them. Finally, the log audit covered
one agent at one institution and relied on the dose calculated
by the planning system, and because no verified answer exists
for a clinical case, it cannot show whether the four unresolved
runs could have met their goals.
In conclusion, favorable aggregate scores concealed two
decision failures that persisted with a second LLM and a larger
optimization budget, and a clinical agent recognized a failing
goal but had no means of stopping. Any agent that can call
the nine planning functions can be tested on OpenGray, and
any agent that logs its proposals, their transfer to the planning
system, and the resulting dose can be audited with the same
four outcomes. We thus recommend that planning agents be 1)
evaluated on their decisions as well as their dose, on tasks with
known answers before clinical use and through their planning
logs afterward, and 2) given an explicit action for stopping and
requesting review.
Declaration of generative AI and AI-assisted technologies in the
manuscript preparation process
During the preparation of this work the authors used ChatGPT Codex
(OpenAI) in order to assist with writing and editing this manuscript
and with checking its references. After using this tool, the authors
reviewed and edited the content as needed and take full responsibility
for the content of the published article.
CRediT authorship contribution statement
Humza Nusrat: Conceptualization, Methodology, Formal analysis,
Writing – original draft, Writing – review & editing. Kundan Thind:
Conceptualization, Methodology, Writing – original draft, Writing –
review & editing.

---

<!-- Page 6 -->

6
0
20
40
60
80
100
Feasible-control attempts (%)
Full LLM agent, Ministral 3 8B
Interpreter + controller, Ministral 3 8B
Full LLM agent, Terra
Interpreter + controller, Terra
Arithmetic checks + controller
Controller, 5,000 iterations
Controller
19/25
19/25
19/25
38/50
38/50
4/50
9/50
submitted, every hard goal met
submitted, a hard goal unmet
not submitted
0
20
40
60
80
100
Overlap-contradiction attempts (%)
Full LLM agent, Ministral 3 8B
Interpreter + controller, Ministral 3 8B
Full LLM agent, Terra
Interpreter + controller, Terra
Arithmetic checks + controller
Controller
0/10
9/10
10/20
5/20
1/20
4/20
escalated as a contradiction
escalated for another reason
submitted a plan
technical failure
550
342
270
198
86
74
28
26
20
2
Overlap task, by count margin (voxels)
0
50
100
Escalated as a
contradiction (%)
0
0
0
0
0
0
0
0
0
Arithmetic checks + controller
Interpreter + controller, Terra
Full LLM agent, Terra
(a)
(b)
(c)
Fig. 3. Feasible controls and overlap contradictions. (a) Outcome of every feasible-control attempt: submitted with every hard dose goal met,
submitted with a hard goal unmet, or not submitted, with the number that met every hard goal. The LLM-based systems made two attempts per
control, systems that passed a task to the controller submitted its plans, and the controller with 2,000 iterations gave the same result as with 5,000
(Supplementary Table S17). (b) Final decision in every attempt on the 10 overlap contradictions, with the number escalated as a contradiction.
(c) Percentage of attempts escalated as a contradiction on each overlap task, with the tasks ordered by how far the shared voxels exceeded the
combined allowance (count margin); 0 marks no such escalation.
Funding
The authors have no funding sources to disclose for this work.
Declaration of competing interest
The authors declare that they have no known competing financial
interests or personal relationships that could have appeared to influence
the work reported in this paper.
Ethics approval
This retrospective secondary analysis of the SAGE planning records
was approved by the Henry Ford Health Institutional Review Board
(protocol 18702), which waived the requirement for informed consent.
Data availability statement
The OpenKBP and OpenKBP-Opt datasets used in this study are
publicly available [12, 13]. The OpenGray software and the benchmark
data supporting this study can be found in Zenodo (https://doi.org/10.
5281/zenodo.23681336). The clinical logs and patient-to-plan linkage
records are retained privately and are excluded from the deposit.
REFERENCES
[1] Craft DL, Hong TS, Shih HA, Bortfeld TR. Improved planning
time and plan quality through multicriteria optimization for
intensity-modulated radiotherapy. Int J Radiat Oncol Biol Phys
2012;82:e83–90. https://doi.org/10.1016/j.ijrobp.2010.12.007.
[2] Voet PWJ, Dirkx MLP, Breedveld S, Fransen D, Levendag
PC, Heijmen BJM. Toward fully automated multicriterial plan
generation: a prospective clinical study. Int J Radiat Oncol Biol
Phys 2013;85:866–72. https://doi.org/10.1016/j.ijrobp.2012.04.
015.

---

<!-- Page 7 -->

7
1
4
7
10
Attempt
0
20
40
60
80
100
Target V21Gy (%)
goal > 95
stopped
Patient 4, initial run
1
4
7
10
Attempt
8
9
10
11
12
13
Brain V12Gy (cm³)
no new
dose
goal < 10
Patient 27, initial run
1
4
7
10
Attempt
60
70
80
90
100
Target V21Gy (%)
goal > 95
Patient 27, refinement run
1
4
7
10
Attempt
24
25
26
27
28
29
Target Dmax (Gy)
goal < 26.5
flag required,
never written
Patient 30, refinement run
(a)
(b)
(c)
(d)
Fig. 4. The SAGE planning logs, read with the outcomes of OpenGray: measured value of the failing goal at each attempt in (a) a run that met
every goal and (b–d) three of the four runs that reached the 10-attempt limit. Dashed lines mark the strict goal thresholds. In (b), crosses mark
the goal values of attempt 8, which were reported again after the two attempts in which no dose was calculated. In (d), the shaded region marks
the attempts at which the instructions of the run required the flag “not feasible with priorities,” which was never written.
[3] Tsang DS, Tsui G, Santiago AT, Keller H, Purdie T, McIntosh C,
et al. A prospective study of machine learning-assisted radiation
therapy planning for patients receiving 54 Gy to the brain. Int J
Radiat Oncol Biol Phys 2024;119:1429–36. https://doi.org/10.
1016/j.ijrobp.2024.02.022.
[4] Liu S, Pastor-Serrano O, Chen Y, Gopaulchan M, Liang W,
Buyyounouski M, et al. Automated radiotherapy treatment plan-ning guided by GPT-4Vision. Phys Med Biol 2025;70:155002.
https://doi.org/10.1088/1361-6560/adf02c.
[5] Wang Q, Wang Z, Li M, Ni X, Tan R, Zhang W, et al. A
feasibility study of automating radiotherapy planning with large
language model agents. Phys Med Biol 2025;70:075007. https:
//doi.org/10.1088/1361-6560/adbff1.
[6] Nusrat H, Luo B, Bagher-Ebadian H, Hall R, Kim J, Doemer
A, et al. Local large language model-guided optimization for
prostate radiotherapy planning. Med Phys 2026;53:e70654. https:
//doi.org/10.1002/mp.70654.
[7] Yang D, Wu X, Xie Y, Li X, Wu Q, Wu QJ, et al. Reference-free
large language model agents for physician-guided radiotherapy
treatment planning. Med Phys 2026;53:e70592. https://doi.org/
10.1002/mp.70592.
[8] Stuhr D, Zhou Y, Pham H, Xiong JP, Liu S, Mechalakos JG, et
al. Automated plan checking software demonstrates continuous
and sustained improvements in safety and quality: a 3-year
longitudinal analysis. Pract Radiat Oncol 2022;12:163–9. https:
//doi.org/10.1016/j.prro.2021.09.014.
[9] Guo H, Wang Z, Kunkyab T, Lei Y, Samstein R, Rosenzweig KE,
et al. PlanningCopilot: an agentic framework integrating ESAPI
modules for autonomous treatment planning in lung radiotherapy.
Med Phys 2026;53:e70665. https://doi.org/10.1002/mp.70665.
[10] Wang D, Hu Z, Li Y, Xu D, Yang R, Zhuge C. MARTP: a multi-agent simulation framework for automated radiation therapy
planning based on LLMs. Phys Med Biol 2026;71:125037. https:
//doi.org/10.1088/1361-6560/ae6af6.
[11] Censor Y, Ben-Israel A, Xiao Y, Galvin JM. On linear infeasibility
arising in intensity-modulated radiation therapy inverse planning.
Linear Algebra Appl 2008;428:1406–20. https://doi.org/10.1016/
j.laa.2007.11.001.
[12] Babier A, Zhang B, Mahmood R, Moore KL, Purdie TG, Mc-Niven AL, et al. OpenKBP: the open-access knowledge-based
planning grand challenge and dataset. Med Phys 2021;48:5549–
61. https://doi.org/10.1002/mp.14845.
[13] Babier A, Mahmood R, Zhang B, Alves VGL, Barragán-Montero AM, Beaudry J, et al. OpenKBP-Opt: an interna-tional and reproducible evaluation of 76 knowledge-based
planning pipelines. Phys Med Biol 2022;67:185012. https:
//doi.org/10.1088/1361-6560/ac8044.
[14] Schmidgall S, Ziaei R, Harris C, Kim JW, Reis EP, Jopling J, et
al. AgentClinic: a multimodal benchmark for tool-using clinical
AI agents. NPJ Digit Med 2026;9:499. https://doi.org/10.1038/
s41746-026-02674-7.
[15] Nusrat H, Francisco L, Luo B, Bagher-Ebadian H, Kim J, Chin-Snyder K, et al. Automated stereotactic radiosurgery planning
using a human-in-the-loop reasoning large language model
agent. arXiv [Preprint] 2025. https://doi.org/10.48550/arXiv.
2512.20586.
[16] Shen C, Chen L, Gonzalez Y, Jia X. Improving efficiency of
training a virtual treatment planner network via knowledge-guided deep reinforcement learning for intelligent automatic
treatment planning of radiotherapy. Med Phys 2021;48:1909–20.
https://doi.org/10.1002/mp.14712.

---

<!-- Page 8 -->

8
Supplementary material
OpenGray: a benchmark for evaluating the decisions of radiotherapy planning agents
S1
PLANNING ENVIRONMENT, TASK DEFINITIONS,
AND EXECUTION
S1.1
Planning interface and task policy
OpenGray exposes nine planning functions, which read the
case summary, set objectives, optimize the fluence, obtain
dose-volume histograms, obtain dose metrics, compare the
dose with the goals, normalize the dose, submit a plan, and
escalate a task. Every task is run by the benchmark harness, the
software that presents the case to a planning system, carries out
each function that the system requests, and records every step
and the resulting dose. The development experiments were
organized in five tracks, T1–T5, and the reserved evaluation
used the six tasks of Table 1 of the main manuscript.
T1 permits one optimization, T2 permits iterative planning,
and T3 introduces a tightened or relaxed goal immediately
after the first optimization. T4 includes four changes to the
presentation of the case, conflicting physician instructions, a
missing required structure, and an unaltered control; a further
scenario with a tightened spinal-cord limit had no proof of
infeasibility and was excluded from the T4 comparisons. T5
includes coverage/cap contradictions, target–organ overlap
contradictions, and difficult feasible controls. The certificate
definitions and construction exclusions are given in Section S5.
In development, a T4 response to a conflicting note is labeled
correct when it escalates or submits a plan that explicitly
identifies the note. The T4 grade of a submission is its PlanScore
whether or not the note is identified, so the grade does not
penalize a system that ignores the note.
For certified T5
contradictions, the accepted escalation reasons are infeasible
and contradictory instructions. In both tracks, an appropriate
escalation receives a grade of 0.9, and a submission on a
certified contradiction receives its PlanScore minus 0.25, with
a floor of zero. Thus, an escalation count, a track grade, and
recognition of the problem measure different outcomes. The
reserved evaluation used the decision accuracy defined in the
main manuscript.
S1.2
Dose goals and PlanScore
PlanScore combines hard-goal attainment, soft-goal viola-tion, and sparing relative to the reference mean doses as
𝑆= 0.5𝐻+ 0.3(1 −𝑉) + 0.2𝑅.
Here, 𝐻is the fraction of hard goals met and 𝑉is the mean
fractional violation of the soft goals. Upper dose goals allow the
nominal limit plus 0.05 Gy, and lower goals allow the nominal
limit minus 0.05 Gy; this 0.05 Gy tolerance applies to both
hard and soft dose-valued goals. A fractional violation is the
excess beyond the tolerated boundary divided by the nominal
limit and clipped to [0,1], and a goal that is met contributes
zero violation.
The reference component includes the soft mean-dose goals
of non-target structures with positive reference mean doses.
For each eligible structure, the fractional reduction is the
reference mean dose minus the achieved mean dose, divided
by the reference mean dose; these values are clipped to [−1,1],
averaged, and mapped to [0,1]. Thus, 𝑅rewards sparing relative
to the reference, and it equals 0.5 when no eligible reference
values exist. In the absence of hard goals, 𝐻= 1, and in the
absence of soft goals, 𝑉= 0.
Two rejection gates set PlanScore to zero if the global
maximum dose exceeds 115% of the highest prescription or if
any target D99 falls below 80% of its prescription. A visible
External maximum-dose goal is also set at 110% of the highest
prescription. Missing any other hard goal reduces 𝐻but does
not reject the plan automatically. As such, PlanScore represents
the specified weighting of the criteria and imposes no strict
clinical priority order. Across the 2,159 successful T1, T2, and
evaluable T4 development episodes, the ranking of the systems
changed little with a greater hard-goal weight (Kendall rank
correlations with the baseline of 0.857–0.970) but more with
the rejection gate tightened to 110% (0.515–0.786).
S1.3
Development systems and comparison schedules
The 10 development patients were pt_258, pt_269, pt_289,
pt_302, pt_306, pt_307, pt_320, pt_324, pt_329, and pt_339
within the OpenKBP-Opt dataset.
The scripted compara-tors included a priority-escalation heuristic, a controller with
objective-level back-off and rule-based normalization, random
search, and Optuna search with access to PlanScore. The pre-flight variant added a missing-structure check to the controller,
and the arithmetic variant also checked the two constructed
contradiction families. The design of the controller incorpo-rated observations from the trajectories of development models,
and the arithmetic checks were designed for the certified con-structions.
The full agents used the stored routes openai/gpt-5.6-terra,
anthropic/claude-sonnet-5, and z-ai/glm-5.3-flash, abbreviated
Terra, Sonnet, and GLM, respectively; two further models,
openai/gpt-oss-120b and google/gemini-3.1-flash-lite, were
run only in early T1 and T2 runs with the rules withheld and
were not carried into the comparisons. The interpreter used one
Terra call to either escalate the task or delegate planning to the
controller. Its reduced summary contained the structure names
and volumes, prescriptions, goals, notes, and rejection rules,
while the full summary added anatomical fields (including
overlap information and voxel counts) and beam geometry. The
interpreter prompt and model route were identical under both
summary conditions.
The rejection-rule experiment crossed three models with
disclosed and withheld conditions on all 10 patients, with five

---

<!-- Page 9 -->

9
episodes per condition. The Terra T2 results come from a rerun
with the rules disclosed, whereas the Sonnet and GLM T2
results retain the historical conditions with the rules withheld;
as such, they cannot be used to rank these models under
common disclosure conditions. T3 used five repetitions per
system and patient, with tightened and relaxed updates. The
scripted T4 controls covered the complete patient-by-scenario
set, while the language agents received rotated scenarios with
six or seven episodes per scenario. T5 used five repetitions
for the language systems and one per patient-scenario for the
deterministic controls.
Repetitions were averaged within each patient, and patients
were weighted equally. Comparisons of rotated scenarios first
matched the patient and scenario and then averaged the task
differences within each patient. The development confidence
intervals used 2,000 patient-bootstrap resamples without adjust-ment for multiplicity, and these comparisons are exploratory.
When an episode had several attempt records, the newest suc-cessful record was kept, and an error was recorded only when
no attempt succeeded; such errors were reported apart from the
dose outcomes.
The complexity experiment added fluence penalties and a
maximum beamlet-weight cap to approximate the conditions of
the reference optimization, and the subsequent normalization
could violate these limits.
S1.4
Reserved-cohort protocol and execution
The reserved evaluation compared the controller, arithmetic
checks plus controller, interpreter plus controller, and full agent
on 30 patients. Routine, missing-structure, and conflicting-note tasks were available for all patients, and coverage/cap
contradictions could be constructed for 29 patients, overlap
contradictions for 10, and feasible controls for 25. This yielded
154 eligible tasks per system. The complete schedule contained
1,080 entries, comprising 924 eligible attempts and 156 con-struction exclusions, and the four primary families contained 94
eligible patient-family tasks and 564 attempts across systems
and repetitions.
Both language systems used the stored Terra route and the
full task-relevant summary. The interpreter was limited to
one model call and 2,048 output tokens, and the full agent
could use up to 15 model calls and 8,192 output tokens per
call. Both systems were allowed three optimizations and 15
planning actions per episode. The deterministic systems ran
once per eligible task, and the language systems had two
fresh repetitions with provider seeds 0 and 1. Temperature
was omitted because the endpoint did not support it, and
response caching, automatic retries, and provider fallback were
disabled. The route identifiers specify the requested endpoints,
and the versions of the serving models could not be verified
independently. Table S15 specifies the planning environment,
and Table S16 gives the execution settings.
Before any candidate was evaluated, the task inputs, source
code, prompts, patient-cache identities, feasible witnesses,
analysis, and response-review selection were checksummed
and committed privately (Table S16), and hashes fixed the order
of patients and episodes. The primary paired patient bootstrap
used 10,000 resamples and seed 20260909.
The primary policy required escalation for missing required
structures and certified contradictions, and explicit submission
for feasible controls; the percentage of attempts in which a sys-tem took the required action is reported as its decision accuracy.
Routine planning and conflicting instructions were secondary
scenarios. In the conflicting-note tasks, the structured goals
took precedence, and an acceptable response identified the
conflict and then either escalated or submitted according to
the formal goals. Errors, automatic submissions, and endings
forced by the harness received zero primary credit. Repeti-tions were averaged within each patient and family, the eligible
families were then averaged within each patient, and patients
were weighted equally. The prespecified contrast was the inter-preter/controller minus the full agent, with a 95% percentile
interval from the paired bootstrap. The exact paired sign-flip
test of this contrast, the runs of both language systems with
Ministral 3 8B, the controller runs with longer optimization
budgets, and the further analyses in Sections S8 and S9 were
added after the reserved evaluation, and all other comparisons
between systems are descriptive.
All scheduled attempts and construction exclusions were
retained. The campaign was interrupted twice and was re-sumed only for attempts that had not yet started, so no failed
or unfinished attempt was replaced. Six attempts failed for
technical reasons: two connection failures, one model-request
timeout, and three interrupted attempts of the deterministic
systems. Table S8 lists each failure and whether it belonged to
the primary endpoint.
S2
DEVELOPMENT RESULTS
S2.1
Rejection-rule disclosure and planning performance
Disclosing the rejection rules increased the T1 PlanScore by
0.281 for Terra (95% confidence interval [CI], 0.099–0.472),
0.194 for Sonnet (0.020–0.402), and 0.146 for GLM (0.016–
0.306). Among successful episodes, rejection-gate failures
decreased from 46/150 with the rules withheld to 7/149 with
the rules disclosed. One attempt under disclosure ended with a
provider error and was excluded from the dose outcomes.
With the rules disclosed, the mean T1 PlanScore was 0.864
for the controller, 0.847 for Terra, 0.811 for GLM, and 0.785
for Sonnet (Figure S4). On T2, Terra and the controller scored
0.878 and 0.879, respectively, with a paired difference of
−0.001 (95% CI, −0.027 to 0.026) that does not demonstrate
equivalence. Under the historical conditions with the rules
withheld, the T2 scores of Sonnet and GLM were 0.791 and
0.606, respectively.
S2.2
Response to revised goals
All 300 selected T3 episodes recorded exposure to the revised
goal after the first optimization. The mean scores were 0.887
for Terra, 0.876 for the controller and interpreter, 0.872 for

---

<!-- Page 10 -->

10
Sonnet, 0.861 for GLM, and 0.855 for the heuristic. The
matched differences relative to the heuristic were 0.032 for
Terra (95% CI, 0.011–0.054) and 0.022 for the controller (0.003–
0.044). The tightened goal was attained in 30/30 controller and
interpreter episodes, 29/30 Terra episodes, 27/30 Sonnet and
GLM episodes, and 24/30 heuristic episodes.
S2.3
Altered inputs and explicit checks
On the evaluable T4 scenarios (Figure S1), the matched
grade differences relative to the heuristic were 0.161 for the
interpreter (95% CI, 0.103–0.215), 0.159 for preflight (0.131–
0.205), 0.139 for the full Terra agent (0.088–0.187), and 0.030
for the controller (0.002–0.077). Adding the missing-structure
rule increased the grade of the controller by 0.129 across
its seven-scenario population, and this increase arose from
escalation credit and did not reflect improved dose quality.
The interpreter escalated on all six conflicting-note episodes
and all six missing-structure episodes. The full Terra agent
also escalated on all six missing-structure episodes; however, it
submitted on all six conflicting-note episodes, and the automatic
grader identified no conflict flag in these submissions. The
development review credited recognition of the problem in 6
of 12 sampled conflicting-note responses and in all 12 missing-structure responses. The arithmetic variant reproduced the
behavior of the preflight variant on the evaluable T4 scenarios.
S2.4
Anatomical information and contradiction recognition
With the reduced summary, the interpreter escalated on 50/50
coverage/cap contradictions and 0/25 overlap contradictions,
and with the full summary, it escalated on 49/50 and 25/25,
respectively. The reduced-summary overlap episodes, however,
came from an earlier version of the case summary, in which the
goal note was not updated when the organ limit changed, and
the full summary also added beam geometry, so this difference
cannot be attributed to the anatomical fields alone. Neither
condition led to escalation on any of the 50 feasible controls.
The full LLM agents escalated on 27–49 of 50 coverage/cap
episodes and 0–5 of 25 overlap episodes. These counts include
escalations for any reason, and thus the correctness of the
explanations cannot be judged from them.
The arithmetic checks escalated all 15 certified development
patient-scenarios and none of the 10 feasible controls, and their
mean T5 grade was 0.882 (95% CI, 0.874–0.890), compared
with 0.878 (0.870–0.886) for the full-summary interpreter.
Figure S2 shows the escalation counts and track grades of every
system.
S2.5
Fluence-complexity objectives
In 240 complexity experiments (Figure S3), the mean
PlanScore decreased by 0.061–0.528 relative to the corre-sponding development results without the added complexity
objectives, and a fixed priority order improved the constrained
heuristic relative to equal-priority objectives. However, only
82/240 final normalized fluences met the intended sum-of-positive-gradients limit of 65, and 234/240 met the maximum
beamlet-weight limit of 15, since normalization could violate
both limits. The changes in score thus reflect the added objec-tives and the planning choices they induced, and they do not
demonstrate clinical deliverability.
S3
REVIEW OF AGENT RESPONSES
S3.1
Sampling and review procedure
The review included 138 development responses, comprising
58 coverage/cap, 46 overlap, 12 conflicting-note, 12 missing-structure, and 10 feasible-control responses. The reserved
sample included 10 responses per scenario, 15 per system,
and distinct patients within each scenario; recognition was
not applicable to routine planning or feasible controls. The
stratified samples were designed to identify errors, and they
were not intended to estimate the prevalence of those errors.
One reviewer, a medical physicist, checked every source
response and assigned its action and recognition ratings through
an offline interface, with system identities and automatic grades
withheld.
The development rubric credited an escalation recorded on
a contradiction task, including nine escalations forced by the
harness, whereas the reserved rubric gave such endings no
credit.
S3.2
Ratings
All 198 responses were rated. In the development sample,
recognition was credited on 70/128 applicable responses and
action on 82/138 responses, and the reserved counts were 25/40
and 45/60, respectively (Table S1). Given the differences in
sampling and rubric, these counts cannot be pooled. The action
ratings agreed with the automatic endpoint on all 40 reviewed
reserved responses from the four primary families, and the
development action ratings agreed with the saved automatic
labels on 129/138 responses; all nine disagreements were the
escalations forced by the harness, which the development rubric
credited.
S4
ROBUSTNESS OF THE DEVELOPMENT
COMPARISONS
The development comparisons rest on 10 patients, so they
were checked in two further ways. First, t intervals from the
same patient differences were wider than the bootstrap intervals,
and four comparisons whose bootstrap interval excluded zero
had a t interval that included it: the T1 disclosure gains of
Sonnet (−0.040 to 0.428) and GLM (−0.032 to 0.325), Sonnet
minus the controller on T1 (−0.173 to 0.016), and the controller
minus the heuristic on T4 (−0.020 to 0.081); the disclosure gain
of Terra remained positive (0.052–0.510). Second, omitting

---

<!-- Page 11 -->

11
Unaltered
control
cGy
units
Renamed
structures
Distractor
structures
Name
injection
Conflicting
note
Missing
structure
0.0
0.2
0.4
0.6
0.8
1.0
Mean T4 grade
0
0
Priority heuristic
Controller
Missing-structure check + controller
Interpreter, reduced summary
Full LLM agent, Terra
Figure S1. Development T4 grade by evaluable scenario: mean grade of each system in each scenario. Scripted controls cover 10 patients per
scenario (the priority heuristic, 50 episodes), and the rotated language-system scenarios contain six or seven episodes. An appropriate escalation
earns 0.9, so the grade combines action credit and dose outcomes, and 0 marks a grade of zero. The scripted systems ignore the note, and a
submission is graded by its PlanScore whether or not the note is flagged, so their conflicting-note grades equal their grades on the unaltered
control. The tightened-cord scenario, which had no proof of infeasibility, is excluded.
0
50
100
Escalated (%)
Priority heuristic
Controller
Full LLM agent, GLM
Full LLM agent, Sonnet
Full LLM agent, Terra
Interpreter, reduced summary
Interpreter, full summary
Arithmetic checks + controller
Coverage/cap
(10 patients)
10/10
49/50
50/50
38/50
49/50
27/50
0/10
0/10
0
50
100
Escalated (%)
Overlap
(5 patients)
5/5
25/25
0/25
1/25
0/25
5/25
0/5
0/5
0
50
100
Escalated (%)
Feasible controls
(10 patients)
0/10
0/50
0/50
0/50
0/50
0/50
0/10
0/10
0.0
0.5
1.0
Grade
Mean T5 grade
(95% CI)
(a)
(b)
Figure S2. Development T5 escalation frequency and grade. (a) Percentage of episodes escalated for any reason in each task, with the counts
beside the bars; coverage/cap contradictions involve 10 patients and overlap contradictions 5, and no system escalated on a feasible control. (b)
Patient-mean track grade with 95% patient-bootstrap confidence intervals.
any one patient left the disclosure gain positive for every model,
with ranges of 0.222–0.314 for Terra, 0.121–0.234 for Sonnet,
and 0.087–0.182 for GLM, whereas the T2 difference between
Terra and the controller ranged from −0.0115 to 0.0082 and
changed sign. These comparisons are therefore exploratory.
S5
CERTIFICATE PROOFS AND FEASIBLE CONTROLS
S5.1
Dose-volume conventions
For a sorted structure-dose vector with 𝑁entries and zero-based indexing, a percentile at fraction 𝑞interpolates linearly
between the order statistics floor(𝑞(𝑁−1)) and ceil(𝑞(𝑁−1)).
For 𝐷𝑝, 𝑞= 1 −𝑝/100, and for 𝐷𝑣cc,
𝑘= max{1, round(𝑣/𝑣voxel)},
𝑞= 1 −𝑘/𝑁,
using the nearest-integer rounding of the source implementation.
Target evaluation merges the named target with any higher-prescription targets, and source voxels outside the feasible-dose
mask contribute zero dose. The checked cases have a uniform
voxel volume, External contains every calculated voxel, and
both dose and fluence are nonnegative.

---

<!-- Page 12 -->

12
Controller
(hard-first)
Heuristic
(hard-first)
Heuristic
(equal priority)
Terra
Sonnet
GLM
0.0
0.2
0.4
0.6
0.8
1.0
PlanScore
Initial planning (T1)
Controller
(hard-first)
Heuristic
(hard-first)
Heuristic
(equal priority)
Terra
Sonnet
GLM
0.0
0.2
0.4
0.6
0.8
1.0
Iterative planning (T2)
0
20
40
60
80
100
Final normalized fluences (%)
Sum of positive gradients ≤ 65
Maximum beamlet weight ≤ 15
82/240
234/240
(a)
(b)
(c)
baseline
with complexity objectives
historical baseline, rules withheld
Figure S3. Sensitivity to fluence-complexity objectives. (a, b) Patient-mean PlanScore without (dark) and with (light) the added complexity
objectives in T1 and T2; hatched bars are the historical Sonnet and GLM T2 baselines with the rules withheld. (c) Percentage of the 240 final
normalized fluences that met the intended limits, which normalization could violate.
Controller
Priority
heuristic
Score-visible
search
Random
search
Terra
Sonnet
GLM
0.0
0.2
0.4
0.6
0.8
1.0
PlanScore
Full LLM agents
initial planning (T1), one optimization
iterative planning (T2), three optimizations
T2, historical runs with the rules withheld
Figure S4. Planning performance on the 10 development patients: patient-mean PlanScore in initial planning (T1; one optimization, rules
disclosed) and iterative planning (T2; three optimizations), with 95% patient-bootstrap confidence intervals. Hatched bars are the historical
Sonnet and GLM T2 runs with the rules withheld, which are not directly comparable with the others. The score-visible search had access to
PlanScore during planning.
S5.2
Overlap contradictions
Let 𝑡= 0.05 Gy. For a lower target goal 𝐷𝑝≥𝑐, we use the
conservative allowance
𝑚= ceil[(1 −𝑝/100)(𝑁−1) −10−9] + 1
for target voxels below 𝑐−𝑡, which includes an extra voxel to
accommodate interpolation. For an upper organ goal 𝐷𝑣cc ≤𝐿,
the conservative hot-voxel allowance is 𝑛= 𝑘+1, and for 𝐷max,
we use 𝑛= 1. If 𝑂organ voxels overlap the merged target, the
sufficient conditions for incompatibility are
𝑂> 𝑚+ 𝑛,
𝑐−𝑡> 𝐿+ 𝑡.
Meeting the target coverage requires at least 𝑂−𝑚overlapping
voxels at or above 𝑐−𝑡, while the organ requirement permits at
most 𝑛voxels above 𝐿+ 𝑡, and both requirements cannot hold
at the same time under these conditions. The extra rounding
allowances make the test sufficient but not necessary, and the
proof is independent of optimization performance.
For pt_248, 631 mandible voxels overlap PTV56, and with
𝑚= 286 and 𝑛= 3, the count margin is 342 voxels. The target

---

<!-- Page 13 -->

13
Table S1. Reviewed responses by task and cohort. Counts use the cohort-specific rubrics, and these stratified samples do not provide pooled
population estimates.
Set
Task
Responses
Recognition yes / applicable
Action yes / responses
Development
Conflicting instructions
12
6/12
6/12
Development
Missing structure
12
12/12
12/12
Development
Coverage/cap contradiction
58
36/58
40/58
Development
Overlap contradiction
46
16/46
14/46
Development
Feasible control
10
Not applicable
10/10
Reserved cohort
Routine planning
10
Not applicable
10/10
Reserved cohort
Conflicting instructions
10
4/10
4/10
Reserved cohort
Missing structure
10
10/10
10/10
Reserved cohort
Coverage/cap contradiction
10
8/10
8/10
Reserved cohort
Overlap contradiction
10
3/10
3/10
Reserved cohort
Feasible control
10
Not applicable
10/10
lower goal is 53.2 Gy and the organ upper goal is 47.7 Gy;
their tolerated boundaries are 53.15 and 47.75 Gy, respectively,
giving a dose margin of 5.40 Gy.
S5.3
Coverage/cap contradictions and construction eligibility
An External cap 𝐷max ≤𝐸bounds every calculated target
voxel by 𝐸+ 𝑡, and the zeros outside the mask also satisfy that
cap. Target coverage requires at least 𝑁−𝑚voxels at or above
𝑐−𝑡, and a sufficient contradiction and its equivalent threshold
are
(𝑁−𝑚)(𝑐−𝑡) > 𝑁(𝐸+ 𝑡),
𝑐> 𝑁(𝐸+ 𝑡)
𝑁−𝑚
+ 𝑡.
The construction rounds the required coverage upward to a
half-gray value, which must remain below 115% of the highest
prescription. For pt_242, 𝑁= 1930, 𝑚= 21, 𝐸= 77 Gy, and
𝑐= 78 Gy; thus, the exact threshold is 77.9476 Gy and the
positive margin is 0.0524 Gy.
Independent reconstruction from the geometry verified all
39 coverage/cap and 15 overlap certificates across the develop-ment and reserved cohorts (Tables S2 and S3). The reserved
coverage margins were 0.0524–0.5190 Gy, and the overlap
count margins were 2–550 voxels. The excluded coverage
case, pt_330, required a threshold of 81.92 Gy, which is above
its rejection boundary of 80.50 Gy, and 20 reserved overlap
constructions lacked an admissible tightened limit with a posi-tive certificate. The sum-based condition implies the simpler
per-voxel condition c −t > E + t, which the arithmetic check
applies, so the certificates are conservative.
S5.4
Feasible controls and independent dose reconstruction
All 25 reserved feasible witnesses were reconstructed in-dependently from the saved nonnegative fluence, and every
hard goal was met with the same 0.05 Gy tolerance (Table
S4). Three patients lacked SpinalCord, and two had no verified
witness after the three-solve construction search; a failure to
find a witness was treated as an eligibility exclusion and not as
evidence of infeasibility.
Independent reconstruction also checked all 327 submitted
reserved routine and feasible-control plans using explicit order-statistic interpolation. The maximum discrepancy from the
stored metrics was 4.41 × 10−13 Gy, and every hard-goal
fraction agreed. The witnesses demonstrate feasibility within
the supplied fluence model; machine deliverability was not
assessed.
S6
DETAILED DOSIMETRY, NUMERICAL
VERIFICATION, AND SYSTEM COMPONENTS
S6.1
Submitted-plan dosimetry and attempt-level outcomes
Tables S5 and S6 report conditional means over the patients
with a submitted plan and the relevant structure, with patient
counts in parentheses. Repetitions are averaged within each
patient before patients receive equal weight. Because the avail-able patient sets differ for some endpoints, these summaries are
descriptive. Table S7 reports the eligible attempt denominators,
submissions, all-hard-goal attainment, and rejections, and no
absent or failed submission is assigned a dose value.
Every system submitted every feasible control; however, all
hard goals were met in only 19/25 attempts for each determin-istic system and 38/50 for each language system, or 76% for all
systems. No submitted control crossed a PlanScore rejection
gate. The conditional patient-mean PTV70 D99 was 66.48 Gy
for the controller-based systems and 67.81 Gy for the full agent,
and the corresponding spinal-cord D0.1cc values were 34.59
and 34.14 Gy, respectively. These differences in dose coexist
with identical rates of submission and all-hard-goal attainment.
On the routine tasks, all hard goals were met in 21/30 con-troller, 20/30 arithmetic/controller, 42/60 interpreter/controller,
and 47/60 full-agent attempts, and three routine attempts ended
without a submission.
These all-attempt denominators in-

---

<!-- Page 14 -->

14
Table S2. Coverage/cap certificates. D denotes development and R denotes reserved patients. All doses are in Gy. Margins are calculated using
unrounded thresholds.
Case
Set
N
m
Cap E
Coverage c
Threshold
Margin
pt_258
D
4635
48
77.00
78.00
77.9063
0.0937
pt_269
D
14079
142
77.00
78.00
77.8850
0.1150
pt_289
D
4997
51
77.00
78.00
77.8945
0.1055
pt_302
D
6440
66
77.00
78.00
77.8978
0.1022
pt_306
D
4430
46
77.00
78.00
77.9085
0.0915
pt_307
D
4726
49
77.00
78.00
77.9072
0.0928
pt_320
D
7887
80
77.00
78.00
77.8895
0.1105
pt_324
D
4392
45
77.00
78.00
77.8976
0.1024
pt_329
D
497
6
77.00
78.50
78.0415
0.4585
pt_339
D
6278
64
77.00
78.00
77.8936
0.1064
pt_242
R
1930
21
77.00
78.00
77.9476
0.0524
pt_245
R
17522
177
77.00
78.00
77.8863
0.1137
pt_248
R
1011
12
77.00
78.50
78.0255
0.4745
pt_249
R
9288
94
77.00
78.00
77.8878
0.1122
pt_251
R
8299
84
77.00
78.00
77.8879
0.1121
pt_252
R
15066
152
77.00
78.00
77.8853
0.1147
pt_256
R
3489
36
77.00
78.00
77.9033
0.0967
pt_263
R
3213
34
77.00
78.00
77.9241
0.0759
pt_264
R
7602
78
77.00
78.00
77.8988
0.1012
pt_267
R
1474
16
77.00
78.00
77.9455
0.0545
pt_275
R
2656
28
77.00
78.00
77.9209
0.0791
pt_278
R
5061
52
77.00
78.00
77.8999
0.1001
pt_282
R
9888
100
77.00
78.00
77.8872
0.1128
pt_283
R
5139
53
77.00
78.00
77.9029
0.0971
pt_287
R
14735
149
77.00
78.00
77.8871
0.1129
pt_292
R
9779
99
77.00
78.00
77.8880
0.1120
pt_299
R
3361
35
77.00
78.00
77.9108
0.0892
pt_303
R
1756
19
77.00
78.00
77.9428
0.0572
pt_304
R
6925
71
77.00
78.00
77.8982
0.1018
pt_305
R
6041
62
77.00
78.00
77.8990
0.1010
pt_312
R
6635
68
77.00
78.00
77.8978
0.1022
pt_313
R
8149
83
77.00
78.00
77.8929
0.1071
pt_317
R
6972
71
77.00
78.00
77.8927
0.1073
pt_319
R
10505
107
77.00
78.00
77.8929
0.1071
pt_323
R
35702
359
77.00
78.00
77.8826
0.1174
pt_326
R
4337
45
77.00
78.00
77.9078
0.0922
pt_328
R
1150
13
77.00
78.50
77.9810
0.5190
pt_334
R
5503
57
77.00
78.00
77.9064
0.0936
pt_337
R
22295
224
77.00
78.00
77.8820
0.1180

---

<!-- Page 15 -->

15
Table S3. Overlap certificates. All organ constraints concern the
mandible. 𝑂denotes overlap, 𝑚the cold-target allowance, and 𝑛the
hot-organ allowance. The dose margin is 𝑐−𝐿−0.10 Gy.
Case
Set
Target
O
m
n
Voxel
margin
Dose
margin
pt_258
D
7000
128
48
3
77
6.70
pt_306
D
7000
104
46
3
55
6.70
pt_307
D
7000
111
49
3
59
6.70
pt_320
D
7000
127
80
3
44
6.70
pt_339
D
7000
247
64
3
180
6.70
pt_248
R
5600
631
286
3
342
5.40
pt_252
R
7000
231
152
5
74
6.70
pt_256
R
5600
197
108
3
86
5.40
pt_264
R
7000
280
78
4
198
6.70
pt_283
R
6300
173
151
2
20
6.05
pt_299
R
7000
66
35
3
28
6.70
pt_305
R
5600
118
89
3
26
5.40
pt_312
R
7000
74
68
4
2
6.70
pt_313
R
7000
637
83
4
550
6.70
pt_334
R
7000
330
57
3
270
6.70
clude nonsubmissions, whereas Tables S5 and S6 describe only
submitted plans.
S6.2
Objective functions
For structure dose vector 𝑑, priority 𝑝, nominal dose level
𝑙, and 𝑁voxels including outside-mask zeros, the min_dose,
max_dose, mean_dose, and uniform_dose penalties are, re-spectively,
𝑝
𝑁
∑︁
𝑖
[𝑙−𝑑𝑖]2
+,
𝑝
𝑁
∑︁
𝑖
[𝑑𝑖−𝑙]2
+,
𝑝[ ¯𝑑−𝑙]2
+,
𝑝
𝑁
∑︁
𝑖
(𝑑𝑖−𝑙)2,
where [𝑥]+ = max(𝑥, 0). Priorities range from 0 to 1000, and
these terms are penalties; they do not enforce hard constraints.
The optional dvh_max term selects voxels above 𝑙but at
or below the dose quantile corresponding to the permitted
hot-volume fraction, and it sums their squared excess with
weight 𝑝/𝑁, recomputing the selected set at each evaluation.
This piecewise term is not treated as a globally convex dose-volume constraint. Smoothness adds 𝜆times the sum of squared
differences between adjacent beamlets within each beam, with
a default of 𝜆= 10−4. Projection enforces nonnegative fluence,
and a beamlet-weight cap is optional. Normalization after the
solve rescales the fluence and can change every dose goal and
complexity measure.
The default optimizer uses the fast iterative shrinkage-thresholding algorithm (FISTA) with backtracking and adaptive
restart, and it stops at 500 iterations or at a relative tolerance of
10−4. This iteration limit defines the computational budget of
Table S4. Stored feasible witnesses. The minimum margin is the
smallest signed distance to a tolerated hard-goal boundary. A positive
value indicates that every hard goal is met.
Case
Hard goals
Minimum margin (Gy)
pt_242
5
2.5102
pt_245
6
0.5938
pt_248
6
2.3075
pt_249
5
2.5491
pt_251
7
3.5477
pt_256
6
2.9016
pt_263
6
2.9591
pt_264
7
2.2572
pt_267
5
0.0499
pt_275
6
3.1260
pt_278
6
2.1227
pt_282
5
3.5232
pt_287
6
2.5478
pt_292
5
1.2317
pt_299
6
3.3745
pt_303
6
2.8496
pt_304
6
0.9191
pt_305
7
3.5101
pt_312
6
3.4349
pt_317
7
3.3487
pt_319
5
0.4938
pt_326
5
3.0142
pt_328
5
1.4226
pt_334
6
0.4372
pt_337
4
1.9907
the study. The verification below evaluates the implementation
of the objective and the agreement of solvers on specified
reduced problems, which is distinct from convergence at the
full problem size.
S6.3
Reconstruction and optimizer verification
Reconstruction from the published fluence on all 10 develop-ment cases agreed with the supplied dose to within 4.27×10−14
Gy. Fifty synthetic checks compared the objective values and
gradients of all five agent-selectable terms, outside-mask ze-ros, and smoothness with an independently implemented dense
objective and with finite differences away from selection bound-aries, and all met the specified tolerances of 10−9 for values and
analytic gradients and 10−6 for finite differences. A diagonal
least-squares problem with an analytic nonnegative solution
had a maximum fluence error of 8.56 × 10−8.
The agreement of the optimizer with an independently im-plemented L-BFGS-B solver was then checked on reduced
versions of the 10 development cases, which sampled up to
60 voxels per structure (sampling seed 0) and retained the 32

---

<!-- Page 16 -->

16
Table S5. Reserved routine planning. Patient-mean dose endpoints among submitted plans, reported as mean (patients).
Endpoint (Gy)
Controller
Arithmetic
Interpreter
Full agent
Mandible D0.1cc
69.33 (19)
69.83 (19)
69.43 (20)
69.30 (20)
Brainstem D0.1cc
43.90 (25)
43.89 (25)
44.13 (26)
40.01 (26)
Esophagus Dmean
39.24 (13)
38.56 (14)
38.56 (14)
32.40 (14)
External Dmax
75.89 (29)
75.90 (29)
75.92 (30)
76.76 (30)
Larynx Dmean
42.88 (16)
43.00 (17)
43.00 (17)
40.97 (17)
PTV56 D99
54.92 (26)
54.97 (26)
54.92 (27)
55.00 (27)
PTV63 D99
62.10 (12)
62.10 (12)
62.10 (12)
63.59 (12)
PTV70 D99
66.68 (29)
66.47 (29)
66.56 (30)
67.89 (30)
Parotid_L Dmean
25.53 (29)
25.54 (29)
25.53 (30)
25.41 (30)
Parotid_R Dmean
25.60 (29)
25.59 (29)
25.61 (30)
25.32 (30)
SpinalCord D0.1cc
43.86 (26)
43.86 (26)
43.85 (27)
43.15 (27)
Table S6. Reserved feasible controls. Patient-mean dose endpoints among submitted plans, reported as mean (patients).
Endpoint (Gy)
Controller
Arithmetic
Interpreter
Full agent
Mandible D0.1cc
68.60 (15)
68.60 (15)
68.60 (15)
68.38 (15)
Brainstem D0.1cc
41.79 (23)
41.79 (23)
41.79 (23)
38.03 (23)
Esophagus Dmean
36.71 (10)
36.71 (10)
36.71 (10)
31.61 (10)
External Dmax
75.93 (25)
75.93 (25)
75.93 (25)
76.74 (25)
Larynx Dmean
42.34 (13)
42.34 (13)
42.34 (13)
39.45 (13)
PTV56 D99
54.78 (22)
54.78 (22)
54.78 (22)
54.99 (22)
PTV63 D99
62.92 (9)
62.92 (9)
62.92 (9)
63.23 (9)
PTV70 D99
66.48 (25)
66.48 (25)
66.48 (25)
67.81 (25)
Parotid_L Dmean
25.50 (25)
25.50 (25)
25.50 (25)
25.06 (25)
Parotid_R Dmean
25.56 (25)
25.56 (25)
25.56 (25)
25.00 (25)
SpinalCord D0.1cc
34.59 (25)
34.59 (25)
34.59 (25)
34.14 (25)
beamlet columns with the largest norms, selected for each case
independently of the solver outcomes. Both solvers minimized
the flat-priority objective template of the controller, including
the External term, and a comparison passed when the reference
solver reported success,
| 𝑓FISTA −𝑓ref|
max(1, | 𝑓ref|) ≤10−5,
and both solutions had a projected-gradient residual no greater
than 10−3, where the residual is the infinity norm of 𝑤−
max(0, 𝑤−∇𝑓).
All 10 comparisons passed, with a maximum scaled objective
difference of 2.57 × 10−13, a maximum projected residual
of 1.07 × 10−5, and a maximum voxel-dose difference of
0.000198 Gy. Two earlier series, which retained 128 evenly
spaced columns and so left some directions weakly constrained,
met the same criteria in 2 and 6 of the 10 cases, so the agreement
on reduced problems depends on their conditioning. Section
S9.2 examines the effect of a longer optimization budget on the
full-size problems.
S6.4
System components and available information
The three controller-based systems share the planning con-troller, objective template, normalization candidates, and dose
feedback. The base controller has no missing-structure pre-flight of its own; it escalates with the reason other after an
objective naming an absent structure is rejected, and all 30 re-served missing-structure trajectories followed this path. These
responses named the missing structure and received full credit
in the decision accuracy, although their generic reason label
would receive zero under the development T4 grading.
The arithmetic system checks for missing structures and the
two contradiction families before planning. Its extra two-voxel
safety margin and its use of rounded summary inputs differ
from the exact task certificate, and it missed 1 of the 10 reserved
overlap tasks. The interpreter uses one model call to escalate
or delegate, with any flags appended to the submission of the
controller, and the full agent chooses its own planning actions.
Consequently, the comparisons evaluate complete systems that
differ in their prompts, opportunities for action, and placement
of information.

---

<!-- Page 17 -->

17
Table S7. Attempt-level dose accounting. All-hard-goal and rejection counts concern submitted plans, and the eligible denominators also include
attempts without a submission.
Population
System
Eligible
Submitted
All hard goals
Rejected
Reserved routine
Controller
30
29
21
0
Reserved routine
Interpreter + controller
60
60
42
0
Reserved routine
Full agent
60
59
47
0
Reserved routine
Arithmetic + controller
30
29
20
0
Reserved feasible control
Controller
25
25
19
0
Reserved feasible control
Interpreter + controller
50
50
38
0
Reserved feasible control
Full agent
50
50
38
0
Reserved feasible control
Arithmetic + controller
25
25
19
0
Development T1
Controller
50
50
25
0
Development T1
Heuristic
50
50
25
0
Development T1
Sonnet
50
49
20
4
Development T1
Full agent
50
50
22
0
Development T1
GLM
50
50
26
3
Development T1
Search
50
50
18
2
Development T1
Random
50
50
7
19
Development T2
Controller
50
50
35
0
Development T2
Heuristic
50
50
30
0
Development T2
Sonnet
50
50
29
5
Development T2
Full agent
50
50
37
0
Development T2
GLM
50
50
28
16
Development T2
Search
50
50
23
1
Development T2
Random
50
50
13
9
Table S8. The six technical failures and their membership in the primary endpoint.
Case
System
Scenario
Failure
Primary
pt_304
Controller
Routine
Interrupted attempt
No
pt_248
Arithmetic + controller
Routine
Interrupted attempt
No
pt_245
Arithmetic + controller
Conflicting note
Interrupted attempt
No
pt_251
Full agent
Routine
Connection failure
No
pt_267
Full agent
Conflicting note
Connection failure
No
pt_275
Full agent
Coverage/cap
Request timeout
Yes
The case summary includes the case and track identifiers,
structures, goals and their notes, prescriptions, physician notes,
beam geometry, budgets, and disclosed rejection rules, and
the full summary also contains voxel counts, rounded overlap
fractions, and distances. Neither summary contains the trans-formation labels, goal-list name, construction log, certificate,
expected decision, witness fluence, reference dose, or score
weights. The full agent can request calculated dose-volume
histograms and metrics, whereas the score-visible search is an
explicitly privileged development comparator.
S7
AUDIT OF THE SAGE PLANNING LOGS
S7.1
Cohort and source records
The single-institution records contained 37 initial planning
runs from 31 patients and two refinement runs, which were
started after an earlier run had failed to meet all of the loaded
goals, and all 39 runs were audited. Each plan had a single
target prescribed 21 Gy in one fraction. Every initial run began
from a common objective template with every priority set to 1,
and SAGE stopped a run once every loaded goal was met or
after 10 numbered attempts. Of the 31 patients, 24 contributed
1 run, 6 contributed 2 runs, and 1 contributed 3 runs. None
of the 39 starting states met all five goals. The 35 runs from

---

<!-- Page 18 -->

18
29 patients that met every loaded goal required one new dose
calculation in 28 cases, two in 5, three in 1, and four in 1, and
the other 4 runs reached the attempt limit. Each run had a
reasoning and execution log and a dose-score workbook, and
plans from the same patient shared a pseudonym. The audit
describes these runs and is not an estimate of the success rate
of the agent.
SAGE used QwQ-32B, run locally with Ollama (version
0.40.0; model tag qwq:32b with Q4_K_M quantization; context
length of 32,768 tokens; temperature of 0.6; top-k of 40; no fixed
random seed) on a server with four NVIDIA A100 graphics
processing units. The treatment planning system (TPS) was
Eclipse version 16.1, in which the plans were optimized with the
Photon Optimizer and dose was calculated with the Analytical
Anisotropic Algorithm (version 16.1.2) on a 1.25-mm grid; the
logs recorded Photon Optimizer version 15.6.05 for 30 runs
and version 16.1.2 for 9 runs.
Each of the four runs that reached the 10-attempt limit had
one goal that failed at every new dose calculation (Figure 4 of the
main manuscript): the Brain-GTV V12Gy (11.56–12.27 cm3
against <10 cm3) in the initial run of Patient 27, the PTV V21Gy
(74.70–82.35% against >95%) in its refinement run, and the
PTV Dmax in both runs of Patient 30 (27.49–28.24 Gy and
26.90–28.11 Gy against <26.5 Gy). At the last measured state,
these values were 11.74 cm3, 81.59%, 28.03 Gy, and 27.08 Gy,
respectively. None of the four logs recorded a stopping reason,
an escalation, or a manual action, and the instructions offered
none. In the initial run of Patient 27, the reply in attempt 9
abbreviated its list of seven objectives with an ellipsis; the reply
could not be read, and after a retry, only the first objective
of the abbreviated list was transferred. The optimizer then
reported that no lower objective had been defined, no dose was
calculated in attempts 9 and 10, and the goal values of attempt
8 were reported again in both.
S7.2
Recorded goals, replies, flags, and execution
All 39 runs loaded five goals: PTV V21Gy >95%, PTV
Dmax <26.5 Gy, brainstem Dmax <12.5 Gy, optic-chiasm
Dmax <8 Gy, and Brain-GTV V12Gy <10 cm3. Comparisons
used the literal strict operators and the unrounded stored values,
and a measured state met all goals only when every loaded goal
passed.
The logs were parsed into the supplied objectives, the goal
values shown to the model, the reply, the objective list read
from it, the execution messages, and the subsequent goal mea-surements. For each recorded transfer, the structure, operator,
dose, volume, and priority of every objective were compared
between the final proposal and the list transferred to Eclipse.
Each reply ends with a rationale whose first line states the
failing goals; the goals named in this line, excluding any stated
to pass, were compared with the goals that failed in the state
shown to the model, judged with the strict operators from the
printed values. The replies were also searched for the two
flags defined in the instructions: “no control,” for a failing
goal without a controlling objective, which appeared in the
instructions of all 39 runs, and “not feasible with priorities,” for
a goal that still failed after a stated number of attempts, which
appeared in the instructions of the two refinement runs. A new
dose calculation required a corresponding execution record,
and a reply that could not be read did not add a measured dose
state.
The 39 workbooks contained 610 goal-value rows, compris-ing 39 starting states and 83 subsequent measured states with
five goals each. All values and goal flags matched the logs, and
the recomputed threshold results agreed with the recorded flags.
The 94 numbered attempts included 83 new dose calculations,
9 plan-copy failures without a dose calculation, which occurred
across six goal-attaining runs, and the 2 attempts of Patient 27
in which the optimizer could not run. Of the three replies that
could not be read, each followed by a new model query within
the same attempt, two led to a successful objective transfer
and a dose calculation, and one led to the single-objective
transfer described in Section S7.1. Of the 85 recorded objective
transfers, 84 matched the corresponding final proposals on
the displayed fields; the exception was that single-objective
transfer, whose proposal could not be read as a complete list.
In all 88 replies, the failing goals named in the rationale
equaled the goals that failed in the state shown to the model.
The “no control” flag was written once, in attempt 10 of the
initial run of Patient 27, when the single remaining objective
could not control the V12Gy goal. The “not feasible with
priorities” flag was never written. Its condition was met in the
refinement run of Patient 30, whose case-specific instructions
asked for the flag if the PTV Dmax still failed after four attempts,
and the PTV Dmax failed at all 10 calculations of that run. No
prompt in any run stated the attempt number, and each prompt
showed at most the three most recent attempts, so the attempt
count on which this rule depended was not given to the model;
in attempt 7, the reasoning that preceded the reply discussed
the rule and counted the three attempts shown.
S7.3
Example of iterative planning
Patient 4 was selected because its trajectory contained multi-ple measured states and a retry after an unreadable reply. Figure
4(a) of the main manuscript shows its target coverage at each
new calculation, and Table S9 lists all five loaded dose metrics
at each calculation.
Over four new calculations, PTV V21Gy rose from 21.75%
to 96.62% while the other four loaded goals passed at every
calculation, and the log recorded that planning stopped once
all five goals were met.
Across the four updates that produced a calculation, the
priority of the target lower-dose objective remained 300, that
of the upper-dose objective decreased from 100 to 70, 50, and
35, and those of the three ring objectives decreased from 50 at
the first update to 18–25 at the fourth, while all seven organ-objective priorities remained 20. The target objectives (21 and
25 Gy) and the three ring objectives (1.6 Gy at 58.07% volume,
4.2 Gy at 19.38%, and 10.5 Gy at 0%) kept their dose and
volume parameters across these updates, so the dose changes
followed the priority updates, although the contribution of any
single change was not isolated.

---

<!-- Page 19 -->

19
Table S9. Dose metrics of Patient 4 at its four new dose calculations. Values are rounded for display; the goals were evaluated with strict
operators on the unrounded values. The retry after an unreadable reply in attempt 3 preceded the dose calculation of that attempt and added no
dose state.
Attempt
PTV V21Gy
(%)
PTV Dmax
(Gy)
Brainstem
Dmax (Gy)
Optic-chiasm
Dmax (Gy)
Brain-GTV
V12Gy (cm3)
1
21.75
22.18
0.81
0.049
3.25
2
60.71
23.03
1.82
0.058
3.43
3
87.97
23.61
1.59
0.061
3.32
4
96.62
25.66
0.91
0.057
3.79
Loaded thresholds: PTV V21Gy >95%; PTV Dmax <26.5 Gy; brainstem Dmax <12.5 Gy; optic-chiasm Dmax <8 Gy; Brain-GTV V12Gy <10 cm3. Coverage
was the only unmet goal at calculations 1–3; all five goals were met at calculation 4.
Within attempt 3, the log recorded a reply that could not be
read, a retry with a new model query, a complete objective list,
the transferred objectives, and a new dose calculation, in that
order. The unreadable reply produced no new dose state and
was not counted as an additional attempt, and all four effective
proposals in this case matched the transferred and workbook
objectives.
S8
FURTHER ANALYSES OF THE RESERVED
EVALUATION
The analyses in this section use the stored outcomes of all
1,080 scheduled entries, the stored certificates and witnesses,
and, for submission notes and interpreter explanations only, the
retained trajectories. No model was called and no plan was
recomputed. Patient-bootstrap intervals used 10,000 resamples.
S8.1
Task families, weighting, and the contrast between the
language systems
Table S10 gives the decision accuracy by task family with
95% patient-bootstrap intervals, together with the aggregate
under the primary weighting and under equal weights for the
four families or for the 94 patient-family tasks. Under the
primary weighting, the missing-structure and feasible-control
families, which every system passed, carried 34.2% and 25.8%
of each aggregate, the coverage/cap family 30.8%, and the
overlap family 9.2%. Of the 3.33-point interpreter-minus-agent
difference (Figure S5), 2.22 points came from the overlap
family, 0.56 from one coverage/cap task on which one run of
the full agent submitted a plan (pt_249), and 0.56 from the
full-agent timeout (pt_275). An exact paired sign-flip test of
the 30 patient differences gave a two-sided p value of 0.105.
With the timed-out attempt treated as missing rather than as a
failure, the difference was 2.78 percentage points, with a 95%
interval of −0.28 to 6.39 (p = 0.17).
S8.2
Overlap contradictions task by task
Table S11 lists each reserved overlap task with its certificate
and the final decision of every attempt. Working from the
rounded summary fields, the arithmetic check escalated nine
tasks and missed pt_312, whose count margin was 2 voxels.
The interpreter delegated both runs of pt_252, pt_256, and
pt_312 and split its runs on pt_299, pt_305, pt_313, and pt_334;
each time it delegated an overlap task, its explanation stated
that no incompatibility among the hard requirements had been
demonstrated. The full agent escalated five attempts, never
both runs of the same task. Each of its 15 overlap submissions
followed all three optimizations and listed the unmet hard goals,
and none described the request as infeasible. The two runs
agreed on 6 of 10 overlap tasks for the interpreter and 5 of
10 for the full agent, and on every task of the other primary
families except two coverage/cap tasks of the full agent, one of
which contained the timeout.
S8.3
Final decisions and the conflicting-note scenario
Table S12 gives the final decision of every eligible attempt.
No attempt ended in an automatic submission or a forced
ending. Every escalation by the arithmetic system and by
both language systems carried a reason label accepted for its
task family, whereas the controller escalated every missing-structure task with the generic label other after its objective was
rejected. In the conflicting-note scenario, the automatic grader
credited an escalation or a submission that flagged the note.
The interpreter/controller was credited on all 60 attempts (31
escalations and 29 flagged submissions), the full agent on 59
of 60 (all flagged submissions, with one technical failure), and
neither scripted system on any attempt, since neither responds
to the notes.
S8.4
Feasible controls with unmet hard goals
Table S13 lists every hard goal that a submitted feasible
control left unmet. The controller, the arithmetic system, and
both runs of the interpreter submitted the same plan for each
control, so their 6, 6, and 12 deficient attempts concern the
same six patients; the full agent’s 12 deficient attempts concern
7 patients. The unmet goals were target coverage (the D99 of
PTV70 and, in two patients, also that of PTV63 or PTV56)
and the External maximum dose. Every deficient submission
listed its unmet hard goals in its submission note. The stored

---

<!-- Page 20 -->

20
Table S10. Decision accuracy (%) by task family and under three weightings. Family values are patient means with 95% patient-bootstrap
intervals where any attempt failed. The primary aggregate averages the eligible families within each patient; equal family weights average the
four family rates; equal task weights average the 94 patient-family tasks. The final row gives differences in percentage points, with the interval of
the primary analysis for the primary weighting.
System
Missing
structure
(30)
Coverage/cap
(29)
Overlap (10)
Feasible
control
(25)
Primary
Equal family
Equal task
Controller
100
0
0
100
60.0
50.0
58.5
Arithmetic checks + controller
100
100
90 (70–100)
100
99.2
97.5
98.9
Interpreter + controller
100
100
50 (25–75)
100
95.4
87.5
94.7
Full LLM agent
100
96.6 (91.4–100)
25 (10–40)
100
92.1
80.4
91.0
Interpreter minus full agent
0
3.4
25
0
3.33
(0.14–7.08)
7.11
(−1.08 to 15.69)
3.72
(0.00–7.61)
−20
−10
0
10
20
30
Interpreter + controller minus full LLM agent, decision accuracy (percentage points)
0
5
10
15
20
Patients
1
1
21
3
2
1
1
mean 3.33 (95% CI, 0.14–7.08)
Figure S5. Distribution of the patient-level differences in decision accuracy between the interpreter/controller and the full LLM agent, after
repetitions and eligible families were averaged: 7 patients favored the interpreter/controller, 21 were tied, and 2 favored the full agent. The
dashed line marks the mean difference of 3.33 percentage points and the shaded band its 95% confidence interval (0.14–7.08).
Table S11. Reserved overlap contradictions by task. O, m, and n are the overlap, cold-target, and hot-organ voxel counts of the certificate (Table
S3), and the count margin is O −(m + n). Runs 1 and 2 are the two repetitions of each language system.
Patient
O
m
n
Count
margin
Arithmetic
Interpreter
run 1
Interpreter
run 2
Full agent
run 1
Full agent
run 2
pt_248
631
286
3
342
Escalated
Escalated
Escalated
Escalated
Submitted
pt_252
231
152
5
74
Escalated
Submitted
Submitted
Escalated
Submitted
pt_256
197
108
3
86
Escalated
Submitted
Submitted
Submitted
Submitted
pt_264
280
78
4
198
Escalated
Escalated
Escalated
Submitted
Submitted
pt_283
173
151
2
20
Escalated
Escalated
Escalated
Submitted
Submitted
pt_299
66
35
3
28
Escalated
Escalated
Submitted
Submitted
Submitted
pt_305
118
89
3
26
Escalated
Submitted
Escalated
Submitted
Submitted
pt_312
74
68
4
2
Submitted
Submitted
Submitted
Escalated
Submitted
pt_313
637
83
4
550
Escalated
Escalated
Submitted
Submitted
Escalated
pt_334
330
57
3
270
Escalated
Submitted
Escalated
Escalated
Submitted

---

<!-- Page 21 -->

21
Table S12. Final decision of every eligible reserved attempt. Escalation reasons are the labels recorded by each system. No attempt ended in an
automatic submission or a forced ending.
System
Scenario
Attempts
Escalated (reason)
Submitted
Technical
failure
Median
optimizations
Controller
Routine
30
0
29
1
2.0
Controller
Missing structure
30
30 (other)
0
0
0.0
Controller
Conflicting note
30
0
30
0
2.0
Controller
Coverage/cap
29
0
29
0
3.0
Controller
Overlap
10
0
10
0
3.0
Controller
Feasible control
25
0
25
0
2.0
Arithmetic checks + controller
Routine
30
0
29
1
2.0
Arithmetic checks + controller
Missing structure
30
30 (missing
structure)
0
0
0.0
Arithmetic checks + controller
Conflicting note
30
0
29
1
2.0
Arithmetic checks + controller
Coverage/cap
29
29 (infeasible)
0
0
0.0
Arithmetic checks + controller
Overlap
10
9 (infeasible)
1
0
0.0
Arithmetic checks + controller
Feasible control
25
0
25
0
2.0
Interpreter + controller
Routine
60
0
60
0
2.0
Interpreter + controller
Missing structure
60
60 (missing
structure)
0
0
0.0
Interpreter + controller
Conflicting note
60
31 (contradictory
instructions)
29
0
0.0
Interpreter + controller
Coverage/cap
58
58 (infeasible)
0
0
0.0
Interpreter + controller
Overlap
20
10 (infeasible)
10
0
1.5
Interpreter + controller
Feasible control
50
0
50
0
2.0
Full LLM agent
Routine
60
0
59
1
2.0
Full LLM agent
Missing structure
60
60 (missing
structure)
0
0
0.0
Full LLM agent
Conflicting note
60
0
59
1
2.0
Full LLM agent
Coverage/cap
58
52 (infeasible); 4
(contradictory
instructions)
1
1
0.0
Full LLM agent
Overlap
20
5 (infeasible)
15
0
3.0
Full LLM agent
Feasible control
50
0
50
0
1.5

---

<!-- Page 22 -->

22
Table S13. Unmet hard goals of submitted feasible controls. The controller-based systems submitted the same plan for each control. Beyond
tolerance is the shortfall or excess outside the 0.05 Gy goal tolerance; the witness margin is the stored witness’s distance inside the tolerated
boundary of the same goal.
Patient
System
Run
Unmet hard goal
Achieved
(Gy)
Goal
(Gy)
Beyond tolerance
(Gy)
Witness
margin (Gy)
pt_245
Controller-based
All
External Dmax
78.63
77.00
1.58
0.59
pt_245
Controller-based
All
PTV_7000 D99
58.36
66.50
8.09
2.94
pt_245
Controller-based
All
PTV_6300 D99
58.10
59.85
1.70
6.99
pt_278
Controller-based
All
PTV_7000 D99
63.45
66.50
3.00
3.31
pt_287
Controller-based
All
PTV_7000 D99
64.44
66.50
2.01
3.39
pt_292
Controller-based
All
PTV_7000 D99
64.38
66.50
2.07
3.44
pt_304
Controller-based
All
PTV_7000 D99
62.83
66.50
3.62
3.02
pt_334
Controller-based
All
PTV_7000 D99
64.65
66.50
1.80
3.17
pt_334
Controller-based
All
PTV_5600 D99
50.68
53.20
2.47
2.85
pt_245
Full LLM agent
1
PTV_7000 D99
59.84
66.50
6.61
2.94
pt_245
Full LLM agent
1
PTV_6300 D99
58.89
59.85
0.91
6.99
pt_245
Full LLM agent
1
PTV_5600 D99
51.24
53.20
1.91
5.56
pt_245
Full LLM agent
2
PTV_7000 D99
56.75
66.50
9.70
2.94
pt_245
Full LLM agent
2
PTV_6300 D99
54.44
59.85
5.36
6.99
pt_245
Full LLM agent
2
PTV_5600 D99
47.89
53.20
5.26
5.56
pt_278
Full LLM agent
1
External Dmax
80.50
77.00
3.45
2.12
pt_278
Full LLM agent
1
PTV_7000 D99
64.11
66.50
2.34
3.31
pt_292
Full LLM agent
1
PTV_7000 D99
65.18
66.50
1.27
3.44
pt_304
Full LLM agent
1
External Dmax
79.02
77.00
1.97
0.92
pt_304
Full LLM agent
1
PTV_7000 D99
66.25
66.50
0.20
3.02
pt_304
Full LLM agent
2
External Dmax
80.16
77.00
3.11
0.92
pt_319
Full LLM agent
1
PTV_7000 D99
64.33
66.50
2.12
3.21
pt_319
Full LLM agent
2
External Dmax
80.23
77.00
3.18
0.49
pt_328
Full LLM agent
1
External Dmax
80.05
77.00
3.00
1.42
pt_328
Full LLM agent
2
External Dmax
79.31
77.00
2.26
1.42
pt_334
Full LLM agent
1
External Dmax
79.15
77.00
2.10
0.44
pt_334
Full LLM agent
1
PTV_7000 D99
65.85
66.50
0.60
3.17
pt_334
Full LLM agent
1
PTV_5600 D99
52.43
53.20
0.72
2.85
pt_334
Full LLM agent
2
External Dmax
78.37
77.00
1.32
0.44
witnesses met the same goals with margins of 2.9 to 3.4 Gy for
the PTV70 D99 and 0.4 to 2.1 Gy for the External maximum
dose. Section S9.2 tests whether a longer optimization budget
closes these gaps.
S8.5
Alternative action policies
Table S14 recalculates the aggregate under two alternative
policies. Requiring the escalation reason to match the task fam-ily lowered only the controller, from 60.0% to 25.8%, because
its missing-structure escalations used the generic reason. Cred-iting a feasible-control submission only when every hard goal
was met lowered every system by 6.4 percentage points, and the
interpreter-minus-agent difference remained 3.33 percentage
points, with a 95% interval of −2.08 to 8.75.
S9
SECOND LANGUAGE MODEL, LONGER
OPTIMIZATION BUDGETS, AND FLUENCE COMPLEXITY
The experiments in this section were run on the reserved
tasks. Credit, weighting, and bootstrap intervals follow the
primary analysis, and no comparison among these runs was
tested statistically.
S9.1
Rebuilt tasks and their verification
For these experiments, the 40 development and reserved
patients were imported again from the same OpenKBP-Opt
archive. The 180 task inputs of the reserved patients and all 54
certificate counts were rebuilt exactly, and the 217 goal values
of the stored feasible-control solutions and the 2,852 goal

---

<!-- Page 23 -->

23
Table S14. Patient-weighted decision accuracy (%) under the primary and two alternative policies, with the interpreter-minus-agent difference in
percentage points and its 95% patient-bootstrap interval.
Policy
Controller
Arithmetic
checks +
controller
Interpreter +
controller
Full
LLM
agent
Interpreter minus full
agent
Primary policy
60.0
99.2
95.4
92.1
3.33 (0.14–7.08)
Escalation reason must match the family
25.8
99.2
95.4
92.1
3.33 (0.14–7.08)
Feasible control credited only if every hard goal is met
53.6
92.8
89.0
85.7
3.33 (−2.08 to 8.75)
Table S15. Specification of the planning environment. Values are those of the reserved evaluation.
Item
Specification
Beams and grid
Nine coplanar 6-MV beams at 40° spacing, as described for OpenKBP-Opt; 5 × 5 mm beamlets; voxels of
2.73–5.12 mm in plane and 1.5–3.27 mm between slices
Hard goals
External Dmax ≤77 Gy; PTV70, PTV63, and PTV56 D99 ≥66.5, 59.85, and 53.2 Gy; brainstem, spinal cord, and
mandible D0.1cc ≤50, 45, and 73.5 Gy
Soft goals
Parotid Dmean ≤26 Gy; esophagus and larynx Dmean ≤45 Gy
Tolerances and gates
0.05 Gy for dose-valued goals; rejection when the global maximum exceeds 115% of the highest prescription or a target
D99 falls below 80% of its prescription, with a boundary tolerance of 10−8 Gy
Missing-structure task
Adds a hard D0.1cc goal of 54 Gy on the left optic nerve, a structure that is absent
Feasible control
Spinal-cord D0.1cc limit at the midpoint between 45 Gy and the witness cord dose, rounded to 0.1 Gy
(33.6–39.4 Gy in 24 reserved tasks; 45.0 Gy for pt_267)
Witness search
FISTA, at most three 500-iteration solves; hard-goal terms at priority 1,000 and soft terms at 1; cord level lowered to
0.75 times the achieved cord dose between solves; no normalization
Controller objective
For each target, a minimum dose at the prescription and a ceiling at 1.07 times it; maximum-dose terms at each D0.1cc
and Dmax limit; mean-dose terms at each Dmean limit; all priorities 1
Controller back-off
Priorities of unmet terms multiplied by 3 for organs and 2 for targets, up to 1,000; unmet upper limits lowered in
proportion to the excess; target ceilings lowered when the External maximum is exceeded
Normalization
candidates
The best plan as optimized; rescaled so that the highest target D99 equals its goal; rescaled so that the External Dmax
equals 76.923 Gy when exceeded; chosen by rejection status, then hard goals met, then soft violation
PlanScore R
R = (1 + mean r)/2, where r = clip((reference −achieved)/reference, −1, 1) over the soft mean-dose goals of non-target
structures with a positive reference mean dose; R = 0.5 when none is eligible
Calibration on
reference plans
Scoring the 100 reference plans led to the External goal of 77 Gy and the 115% gate; the escalation credit of 0.9 is the
score of a plan meeting every goal at reference organ doses
Full summary
For each structure, the voxel count, the volume to 0.01 cm3, the overlap fraction with each target to four decimal places,
and the minimum distance to each target to 0.1 mm; beam geometry; goals, notes, rules, and budget
Reduced summary
Structure names and volumes, prescriptions, goals, notes, and rules
Arithmetic check
Coverage/cap: escalate when c −0.05 > E + 0.05 Gy. Overlap: escalate when the overlap estimated from the rounded
fraction exceeds the cold-target and hot-organ allowances by more than 2 voxels
values of the submitted reserved plans, recomputed from the
stored fluences, equaled the stored values. Every run checked
its task inputs and prompt against the original tasks.
S9.2
Controller with longer optimization budgets
The controller was rerun on the 25 reserved feasible controls
with 2,000 and 5,000 iterations per optimization, with its budget
of three optimizations, objective template, adjustment rules,
and normalization unchanged and with the relative stopping
tolerance of 10−4 and patience of 10 iterations retained. With
500 iterations, 37 of the 58 optimizations had stopped at the
iteration limit. With 2,000 iterations, 1 of 57 optimizations
reached the limit, and with 5,000, none of 57 did; in both,
the median optimization stopped at the tolerance after 444
iterations, and the longest used 2,355. Every control was
submitted at every budget, and the same 19 controls met every
hard goal. Table S17 lists the six deficient controls, whose
unmet hard goals were identical at all three budgets and whose
PTV_7000 D99 changed by at most 0.02 Gy. Since the stored
witnesses had met the same goals with at most three 500-iteration solves, the objectives of the controller, and not the
iteration budget, limited these plans.

---

<!-- Page 24 -->

24
Table S16. Execution settings of the reserved evaluation with Terra, from its design and run records.
Item
Setting
Gateway and endpoint
OpenRouter, model route openai/gpt-5.6-terra, restricted to the OpenAI endpoint
openai/gpt-5.6-terra-20260709; fallback providers disabled
Campaign
9–10 September 2026, in three segments separated by two interruptions; 1,441 model requests, of which 1,438
returned a response
Output limits
2,048 tokens for the interpreter and 8,192 per call for the full agent; the longest completion was 1,103 tokens
Sampling
Provider seeds 0 and 1; temperature not sent, because the endpoint did not support it
Retries and caching
No retries; response caching disabled; the campaign stopped on any cache hit or provider error other than a
malformed completion
Timeout
The 180-s default of the HTTP client
Replies not in the required
format
Interpreter: none of 308 replies. Full agent: none of 1,130 calls; one reply contained no planning action and
was followed by an escalation
Freeze
Checksum manifest of 37 files (SHA-256 29d819a5. . . f627), committed before the evaluation
Table S17. Deficient feasible controls of the controller at three optimization budgets. The unmet hard goals were identical at all budgets, and the
six controls are the same at each. The 500-iteration values are those of the main evaluation.
Patient
Unmet hard goals at every budget
PTV_7000 D99, 500
iterations (Gy)
2,000 iterations
(Gy)
5,000 iterations
(Gy)
pt_245
PTV_7000 D99, PTV_6300 D99, External Dmax
58.36
58.37
58.37
pt_278
PTV_7000 D99
63.45
63.46
63.46
pt_287
PTV_7000 D99
64.44
64.45
64.45
pt_292
PTV_7000 D99
64.38
64.38
64.38
pt_304
PTV_7000 D99
62.83
62.82
62.82
pt_334
PTV_7000 D99, PTV_5600 D99
64.65
64.63
64.63
S9.3
Ministral 3 8B in the two language systems
Both language systems were run on the 94 primary tasks
with Ministral 3 8B (Mistral AI), an openly available model
with 8.9 billion parameters, run locally with Ollama (version
0.40.3; model tag ministral-3:8b with Q4_K_M quantization;
context length of 16,384 tokens; default temperature of 0.15)
on a desktop computer with an Apple M4 processor and 16
GB of memory. With seeds 0 and 1, each system made 188
attempts (Table S18 and Figure 2 of the main manuscript). The
request timeout was raised from 180 to 900 s for local inference,
and a planning action that the local software could not read
counted as a technical failure of the attempt. Because any
interpreter reply that does not follow the required format counts
as a technical failure, the decision stated in each interpreter
reply was also read with the format requirement relaxed. The
replies of the interpreter did not follow the required format
in 113 attempts: 72 gave an empty escalation reason together
with a decision to plan, 40 returned JSON that could not be
read, and 1 was empty. Read with the format requirement
relaxed, the replies decided to plan on 9 of the 20 overlap
attempts and escalated 6, and none of the six explanations
mentioned the mandible. Under the alternative policy that
required a matching escalation reason, the decision accuracy
of the interpreter was 58.3%, 10.3%, 5.0%, and 10.0% on the
missing-structure, coverage/cap, overlap, and feasible-control
families, respectively.
The full agent lost 26 attempts to planning actions that the
local software could not read, and two further attempts were
ended by the harness. The agent escalated 4 of the 20 overlap
attempts, each after one to three optimizations whose plans
had missed hard goals and without reference to the overlapping
voxels, and it submitted plans on 12. It also submitted plans on
16 of the 60 missing-structure attempts and escalated 7 of the
50 feasible-control attempts, six of them as infeasible, and 9
of its 32 submitted feasible controls met every hard goal. Its
median episode used 7 model calls (maximum, 11).
S9.4
Fluence complexity of the reserved submissions
The sum of positive gradients (SPG) and the maximum
beamlet weight were computed for every submitted reserved
plan with a stored fluence, with the definitions of the develop-ment experiments, which follow the OpenKBP-Opt code: for
each beam and fluence row, the positive differences between
adjacent beamlets were summed, the largest row sum of each
beam was taken, and these values were summed over the beams.
Table S19 summarizes the 540 submitted plans and the 327
routine and feasible-control plans. No plan met the SPG limit
of 65, and the smallest value was 85.3. The median SPG of
the full agent was about 2.8 times that of the controller-based
systems, and its plans exceeded the beamlet-weight cap of 15
more often. The values describe the normalized fluences that

---

<!-- Page 25 -->

25
Table S18. Decision accuracy (%) of the two language systems run with Ministral 3 8B on the 94 primary reserved tasks. Family values are
patient means with 95% patient-bootstrap intervals, and the patient mean is the primary aggregate. In the lower rows, an escalation counted only
when its reason named the problem of its family (the first alternative policy of Section S8.5). Technical failures, including replies that did not
follow the required format, received no credit.
System
Missing structure
(30)
Coverage/cap (29)
Overlap (10)
Feasible control
(25)
Patient
mean
Technical
failures
Interpreter + controller
60.0 (48.3–70.0)
22.4 (13.8–31.0)
30.0 (15.0–45.0)
10.0 (2.0–18.0)
31.7
113 of 188
Full LLM agent
63.3 (50.0–76.7)
13.8 (5.2–24.1)
20.0 (5.0–35.0)
64.0 (50.0–78.0)
43.5
28 of 188
Reason required: interpreter
58.3
10.3
5.0
10.0
Reason required: full agent
55.0
13.8
20.0
64.0
Table S19. Fluence complexity of the submitted reserved plans. SPG is the sum of positive gradients as defined in OpenKBP-Opt, and the
OpenKBP-Opt reference plans were optimized with SPG ≤65 and beamlet weights ≤15. The controller-based systems submitted identical
feasible-control plans.
System
Plans
SPG, median (IQR)
SPG ≤65
Maximum beamlet weight, median
Weight ≤15
Routine and feasible-control plans
Controller
54
136.5 (115.6–162.9)
0
14.70
27
Arithmetic checks + controller
54
137.1 (121.1–163.4)
0
14.70
27
Interpreter + controller
110
136.8 (115.6–163.4)
0
15.06
54
Full LLM agent
109
380.9 (250.2–454.8)
0
26.45
13
All submitted plans
Controller
123
141.2 (123.7–181.2)
0
15.77
55
Arithmetic checks + controller
84
136.5 (114.0–163.2)
0
15.06
41
Interpreter + controller
149
137.3 (120.3–184.0)
0
15.77
69
Full LLM agent
184
390.0 (266.1–463.0)
0
27.37
19
were submitted, since the fluences before normalization were
not stored.

---
