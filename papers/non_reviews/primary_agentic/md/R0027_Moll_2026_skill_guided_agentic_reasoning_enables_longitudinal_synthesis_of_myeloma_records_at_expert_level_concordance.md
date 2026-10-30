---
title: "Skill-guided agentic reasoning enables longitudinal synthesis of myeloma records at expert-level concordance."
first_author: "Moll"
year: 2026
doi: "10.1038/s41698-026-01733-2"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0027_Moll_2026_skill_guided_agentic_reasoning_enables_longitudinal_synthesis_of_myeloma_records_at_expert_level_concordance.pdf"
total_pages: 14
---

# Skill-guided agentic reasoning enables longitudinal synthesis of myeloma records at expert-level concordance.

**Authors/First Author:** Moll  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41698-026-01733-2  
**Source PDF:** [R0027_Moll_2026_skill_guided_agentic_reasoning_enables_longitudinal_synthesis_of_myeloma_records_at_expert_level_concordance.pdf](../pdf/R0027_Moll_2026_skill_guided_agentic_reasoning_enables_longitudinal_synthesis_of_myeloma_records_at_expert_level_concordance.pdf)

---

<!-- Page 1 -->

npj | precision oncology
Article
Published in partnership with The Hormel Institute, University of Minnesota
https://doi.org/10.1038/s41698-026-01733-2
Skill-guided agentic reasoning enables
longitudinal synthesis of myeloma records
at expert-level concordance
Check for updates
Johannes Moll1,2,3,18
, Jannik Lübberstedt2,18, Christoph Nuernbergk4, Jacob Stroh4, Luisa Mertens4,
Anna Purcarea4, Christopher Zirn2, Zeineb Benchaaben2, Fabian Drexel1,2, Hartmut Häntze2,5,
Anirudh Narayanan2,5, Friedrich Puttkammer2,5, Andrei Zhukov6, Jacqueline Lammert7,8,
Sebastian Ziegelmayer2, Markus Graf2, Marion Högner4, Marcus Makowski2, Florian Bassermann4,9,10,11,
Lisa C. Adams2, Jiazhen Pan1,12,13, Daniel Rueckert1,13,14, Krischan Braitsch4,19 & Keno K. Bressem2,15,16,17,19
Patients with multiple myeloma accumulate hundreds of clinical documents over years of sequential
therapy, and every treatment decision depends on synthesis across that history. Whether large
language model–based systems can match expert agreement on this task, and where they fail, has not
been established. On longitudinal records of 811 patients treated over 25 years (44,962 documents
and 1,334,677 laboratory values), an agentic reasoning system guided by an indexed clinical skill
library was compared against single-pass retrieval-augmented generation (RAG), iterative RAG,
iterative RAG augmented with the same skill library, and full-context input on 469 expert-adjudicated
patient-question pairs, with an exploratory cross-dataset evaluation on MIMIC-IV. The skill-guided
agent exceeded the ceiling at which iterative RAG (75.7%) and full-context input (75.8%) converged,
reaching 80.1% concordance, with its advantage widening on the most complex tasks (+11.2
percentage points) and longest records. Providing the same skill library to iterative RAG matched the
agent in aggregate (79.0%) and on shorter records, whereas the agent retained a signiﬁcant advantage
on the longest records (+10.3 percentage points in the top decile, p = 0.017) and a numerical, non-signiﬁcant advantage on the most complex questions (+5.4 percentage points). The aggregate error
rate (12.2%) was comparable to expert disagreement (13.6%), but a higher proportion of system errors
were clinically signiﬁcant (57.8 versus 18.8%).
Multiplemyelomaismanagedthroughsequentiallinesoftherapyoveryears
to decades. Every treatment decision depends on a cumulative record of
prior exposures, documented responses, and evolving comorbiditiesthat no
single document can fully reﬂect1. The correct interpretation of any indi-vidual ﬁnding turns on temporal relationships that may span years2, and
synthesis across document types and timepoints is required at every clinical
decision point. The cognitive load of this synthesis falls on hematologists,
who already carry among the highest electronic health record burdens of
any specialty3, and it scales with exactly the patients in whom decision-making matters most, those with the longest and most complex trajectories.
Large language models (LLMs) have been proposed as a way to absorb
part of this burden4. Published approaches fall into three broad strategies:
single-pass retrieval-augmented generation (RAG), iterative RAG, and
agentic systems that reasonoverspecializedtools5–7. Eachhasbeen validated
ontaskswheretheanswercanbelocated inasmallnumberofdocumentsor
rows,
including
guideline
interpretation,
factual
veriﬁcation,
and
structured-database question answering8–11. Whether the same approaches
generalize to the harder regime, in which the answer must be assembled
from years of partially contradictory unstructured documentation, has
remained an open question. Myers and colleagues recently sharpened it by
showing that RAG and full-context input converge to indistinguishable
performance at 128,000 tokens on hospitalized-patient tasks, and by attri-buting the absence of any harder test to the lack of expert-adjudicated
longitudinal datasets12.
Agenticapproacheshavebeenevaluatedprimarilyondiagnosticdialog
with simulated patients13,14 and on tool use against structured databases
where each task is resolvable from a small number of entries15–17. Neither
setting captures the demand of answering a treatment planning question
A full list of afﬁliations appears at the end of the paper.
e-mail: johannes.moll@tum.de
npj Precision Oncology | (2026) 10:389 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

from multiple instances of unstructured, partially contradictory long-itudinal documentation. No evaluation of any such approach has been
reported for real multiple myeloma patients or any comparable disease
trajectory, and whether clinically reliable performance is achievable against
an independently annotated reference standard has not been established.
Here, this gap is addressed by evaluating longitudinal records from 811
patients with multiple myeloma treated at the Technical University of
Munich (TUM) University Hospital over 25 years, spanning 44,962 clinical
documents and 1,334,677 laboratory values. Clinical questions were stra-tiﬁed into three pre-speciﬁed complexity levels reﬂecting the synthesis
demands described above: single-record lookup (Level 1), temporal rea-soning across multiple documents or timepoints (Level 2), and criteria-based synthesis against a clinical decision rule, such as therapy eligibility
(Level3).Againstthisbenchmark,anagenticreasoningsystemguidedbyan
indexed clinical skill library was compared with single-pass RAG, iterative
RAG, iterative RAG augmented with the same skill library, and full-context
input, all using the same locally deployed open-weight model. Every answer
was scored against an independently annotated, expert-adjudicated refer-ence standard, residual inter-rater variability was explicitly classiﬁed, and
the clinical safety proﬁle was characterized through structurederror severity
analysis. Transferability was explored in a cross-dataset evaluation on the
MIMIC-IV critical care database18,19, and all data remained within institu-tional infrastructure throughout.
Results
Skill-guided agents exceed a non-agentic performance ceiling
The primary evaluation comprised469 expert-adjudicated patient-question
pairs across 100 sampled patients, including 200 local lookup questions
(Level 1), 179 temporal synthesis questions (Level 2), and 90 criteria-based
longitudinal synthesis questions (Level 3). Among the non-agentic
approaches, Iterative RAG and Full Context converged at nearly identical
performance, reaching 75.7% (95% CI[72.4–79.0]) and 75.8% ([72.6–79.1])
concordance with expert consensus, respectively (−0.1 percentage points,
Bonferroni-corrected p = 1.00). Simple RAG trailed at 71.5% ([67.8–75.3]).
The skill-guided agent exceeded all three approaches, reaching 80.1%
([77.0–83.1]) concordance (Fig. 1a and Supplementary Table 3). This cor-responded to a gain of +4.3 percentage points over Full Context ([1.9–6.8],
p = 0.004) and +4.4 percentage points over Iterative RAG ([1.7–7.3],
p = 0.014). Performance was stable across ten independent runs, with a
standard deviation of 1.4 percentage points (Supplementary Table 4).
This advantage could reﬂect the agent’s clinical skill library, a set of
question-type-speciﬁc reasoning protocols selected at runtime, rather than
agentic execution itself. Iterative RAG was therefore augmented with the
same runtime-selected skill modules, without tool-use planning, iterative
tool execution, structured memory state, or deterministic scoring tools. This
skill-augmented Iterative RAG reached 79.0% ([75.5–82.3]), 3.3 percentage
points above Iterative RAG ([1.5–5.3], p = 0.002) and not signiﬁcantly
different from the agent (−1.1 percentage points, [−3.6 to +1.2], p = 1.00).
Conversely, removing the skill library from the agent reduced concordance
by 3.0 percentage points to 76.6%, whereas removing type and date ﬁlters in
retrieval tools, deterministic clinical scoring tools, the structured memory
state, or pre-planned tool use each changed concordance by at most 0.4
percentage points (Supplementary Table 5). Loading all 42 skill modules
unconditionally instead of selecting them at runtime changed concordance
by less than one percentage point on either architecture (Supplementary
Table 5). In aggregate, the skill library therefore accounted for the gain over
the non-agentic ceiling regardless of the architecture that executed it. The
two architectures separated onlywhen the resultswere stratiﬁed byquestion
complexity and record length, as described below.
In an exploratory cross-dataset evaluation, the systems were applied
without adaptation to 89 patient-question pairs across 20 patients from
MIMIC-IV (Fig. 1e). The skill-guided agent achieved 84.9% concordance
([77.8–91.2]), compared with 79.2% ([71.4–86.3]) for Simple RAG, 77.9%
([70.1–85.3]) for Iterative RAG, and 74.1% ([65.5–82.2]) for full context.
Skill-augmented Iterative RAG reached 84.2% ([78.4–89.2]), matching the
agent, with the same direction of difference at Level 3 as in the primary
cohort (57.9 versus 64.3%, not signiﬁcant). The ranking of approaches was
therefore numerically preserved despite changes in documentation lan-guage, institutional conventions, record structure, and de-identiﬁcation
procedures. With 20 patients, however, the conﬁdence intervals of all
approaches overlapped, and this analysis should be read as hypothesis-generating rather than as validation.
Agentic advantage concentrates on longitudinal synthesis tasks
The central result was not a uniform gain across all questions, but a
separation that emerged as the task shifted from retrieval to synthesis.
Concordance decreased with question complexity across all approaches
(Fig. 1a). For the skill-guided agent, concordance was 86.5% ([82.0–90.7])
for local lookup, 79.7% ([74.4–84.8]) for temporal synthesis, and 66.9%
([58.2–75.1]) for criteria-based longitudinal synthesis. The advantage over
Full Context increased monotonically across these levels, from +1.5 per-centage points at Level 1 (p = 1.00), to +4.0 percentage points at Level 2
(p = 0.24), and +11.2 percentage points at Level 3 ([4.8–18.1], p = 0.007)
(Fig. 1b). A similar gradient was observed relative to Iterative RAG, with no
statistically signiﬁcant difference at Levels 1 or 2 but a +10.1 percentage
pointadvantageatLevel3([3.3–17.1],p=0.026).AtLevel3,thenon-agentic
approaches ranged from 48.9 to 56.8% concordance, skill-augmented
Iterative RAG reached 61.4%, and the skill-guided agent 66.9%.
Record length produced the same conditional pattern. In a hypothesis-driven exploratory analysis, patients were stratiﬁed by total clinical record
length into three bins spanning the lower 90th percentile and a top decile
above541kcharacters(n=10patients;SupplementaryTable9).Inthelower
three bins, the skill-guided agent did not differ statistically from Iterative
RAG. In the top decile, it achieved 76.9% concordance, compared with
65.1% for Iterative RAG (+11.8 percentage points, [5.1–18.7]) and 61.8%
for Full Context (+15.1 percentage points, [9.4–21.7]) (Fig. 1c). This stra-tiﬁcation was pre-speciﬁed as exploratory and the top decile comprises ten
patients, so these differences require conﬁrmation. The degradation pattern
was nevertheless consistent with the complexity analysis. From the shortest
to the longest record-length bin, concordance fell by 5.5 percentage points
for the skill-guided agent, compared with13.8 points for Iterative RAG, 17.4
points for skill-augmented Iterative RAG, 19.6 points for Full Context, and
26.5 points for Simple RAG.
The comparison with skill-augmented Iterative RAG located the
agentic contribution within this pattern (Supplementary Table 3). At Level
1, skill-augmented Iterative RAG was numerically higher than the agent
(88.0 versus 86.5%), at Level 2 the difference reversed (−1.9 percentage
points), and at Level 3 the agent was 5.4 percentage points higher([−12.0 to
+1.1], p = 0.66), so that Level 3 concordance rose in two comparable,
individuallynon-signiﬁcantstepsfromIterativeRAG(56.8%)throughskill-augmented Iterative RAG (61.4%) to the agent (66.9%). Stratiﬁed by record
length, the skill library accounted for the gain over Iterative RAG on the
shortestrecords(+4.6percentagepoints,[1.3–8.0],p=0.046)butnotonthe
longest (+1.5 percentage points, p = 1.00), whereas the agent did not differ
from skill-augmented Iterative RAG on the shortest records (−1.6 per-centage points, p = 1.00) and exceeded it on the longest (+10.3 percentage
points, [4.2–17.5], p = 0.017). Iterative RAG with all 42 skill modules loaded
unconditionally showed the same pattern (68.4 versus 76.9% in the top
decile).
The advantage also depended on the backbone model (Supplementary
Table 6). Across ﬁve locally deployable models, the agent had the highest
concordance for three. For gemma-4-31B-it, iterative RAG was higher(82.4
versus 81.6%), and for Qwen3-Next-80 B-A3B-Instruct, the difference was
0.3 percentage points.
Clinical error proﬁle and failure mechanisms
We next examined whether higher concordance translated into a clinically
acceptable error proﬁle. Error classiﬁcation was performed on a single
evaluation run with 77.8% overall agent concordance, below the ten-run
mean of 80.1%, providing a conservative basis for safety analysis. All 115
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
2

---

<!-- Page 3 -->

patient-questionpairsinwhichtheagentdiverged fromtheexpertreference
were classiﬁed by a senior hematologist into six categories (Table 1). Thirty-three divergences (28.7%) were clinically signiﬁcant errors, and 24 (20.9%)
wereclinicallyinsigniﬁcanterrors.Theremainingdivergenceswerepartially
correct, acceptable or ambiguous, annotation errors, or pipeline failures.
The clinically signiﬁcant error rate was therefore 33 of 469 evaluable pairs
(7.0%). Blinded re-annotation by an independent rater yielded a six-category κ of 0.667 (95% CI [0.510–0.833]) and a three-stratum κ of 0.802
([0.687–0.962]), indicating substantial to near-perfect reproducibility of the
severity classiﬁcation.
The total system error rate, combining clinically signiﬁcant and clini-cally insigniﬁcant errors, was 57 of 469 pairs (12.2%). This was close to the
≤127k
128-284k
284-540k
>541k
Patient record length (characters)
55%
65%
75%
85%
95%
Concordance (%)
Level 1 (easy)
Simple RAG System
Iterative RAG System
Full Context
Agent
Skill RAG System
38%
48%
58%
68%
78%
88%
98%
Level 2 (medium)
30%
40%
50%
60%
70%
Level 3 (hard)
Concordance by difficulty level vs. patient record length
Concordance (%)
30%
40%
50%
60%
70%
80%
90%
100%
Concordance by level across systems
Level 1 – Simple
Level 2 – Medium
Level 3 – Complex
+2.8 pp
+1.9 pp
+5.4 pp
Simple RAG
System
Iterative
RAG System
Full
Context
Agentic
System
Skill RAG
System
+3.3 pp
-1.5 pp
+2.1 pp
+5.8 pp
+3.0 pp
-2.7 pp
+4.0 pp
+7.9 pp
-1.1pp
Correct
0%
20%
40%
60%
80%
100%
Cases (%)
Level 1
Level 2
Level 3
100%
50%
50%
100%
62%
31%
100%
50%
19%
31%
Fully supported
Partially supported
Not supported
Citation sufficiency (N = 96)
Incorrect
Correct
Correct
Incorrect
Incorrect
Patient record length (characters)
Patient record length (characters)
≤127k
128-284k
284-540k
>541k
≤127k
128-284k
284-540k
>541k
Concordance (%)
Concordance (%)
Concordance (%)
a
b
c
d
QA Concordance on the cross-dataset evaluation set (MIMIC-IV, N = 89)
Level 1 – Simple
Level 2 – Medium
Level 3 – Complex
Overall
e
0%
20%
40%
60%
80%
100%
Level 1 – Simple
Level 2 – Medium
Level 3 – Complex
Overall
QA Concordance on the evaluation set (N = 469)
Simple RAG
System
Iterative
RAG System
Full
Context
Skill RAG
System
Agentic
System
79.0%
85.0%
74.4%
75.7%
48.9%
55.7%
71.5%
75.8%
88.0%
77.8%
61.4%
79.0%
86.5%
79.7%
66.9%
80.1%
81.8%
78.4%
56.8%
75.7%
0%
20%
40%
60%
80%
100%
Accuracy (%)
Simple RAG
System
Iterative
RAG System
Skill RAG
System
Full
Context
Agentic
System
77.8%
92.5%
52.9%
79.2% 75.2%
94.7%
47.1%
77.9%
72.8%
87.2%
47.9%
74.1%
83.2%
96.9%
57.9%
84.2% 82.8%
96.6%
64.3%
84.9%
Fig. 1 | Skill-guided agentic reasoning improves accuracy, with the largest gains
in clinically complex tasks and long records requiring longitudinal synthesis.
a Overall and stratiﬁed concordance with expert consensus across system conﬁg-urations on the primary evaluation cohort, including Iterative RAG augmented with
the agent’s clinical skill library (Skill RAG). b Concordance by complexity level
across systems, annotated with the difference between adjacent systems in percen-tage points (no adjacent difference reached Bonferroni-corrected signiﬁcance;
pairwise tests are reported in Supplementary Table 3). c Concordance stratiﬁed by
patient record length and complexity level, showing convergence of all systems for
shorter records and the largest agentic advantage among patients in the top decile of
record length (>541k characters; exploratory, n = 10 patients), where all non-agentic
conﬁgurations, including Skill RAG, decline sharply. d Citation sufﬁciency analysis
showing the proportion of responses fully, partially, or not supported by retrieved
source documents across complexity levels and concordance status. e Exploratory
cross-dataset evaluation on the MIMIC-IV cohort (n = 20 patients, 89 pairs). The
ranking of approaches was numerically preserved, with overlapping conﬁdence
intervals.
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
3

---

<!-- Page 4 -->

rate of expert disagreement on the same tasks before adjudication (64 of 469
pairs, 13.6%; Fig. 2g). However, the severity proﬁle differed. Among system
errors, 57.8% (33 of 57) were clinically signiﬁcant, compared with18.8% (12
of 64) among expert disagreements. Thus, the aggregate frequency of errors
approached the range of human disagreement, but residual system errors
carried greater clinical consequences.
Citation sufﬁciency analysis separated answer correctness from evi-dence support. A stratiﬁed sample of 96 agent responses from the same run
was reviewed, balanced across complexity levels and concordance status,
with each ofthe48 questiontemplates represented atleast once (Fig. 1d). All
concordant responses were rated as fully supported by the retrieved source
documents.Amongdiscordantresponses,fullsupportwaspresentin50%at
Level 1, 62% at Level 2, and 50% at Level 3. Of the 22 responses with
insufﬁcient citation support, incomplete retrieval was the dominant failure
mechanism, accounting for 83% of fully unsupported responses (n = 18). In
the remaining 17%, a relevant document had been retrieved but was not
incorporated into the ﬁnal answer. The residual failure modes are therefore
separated into two engineering targets: retrieval coverage for missing evi-dence and synthesis reliability when relevant evidence had already been
retrieved.
Discussion
A clinical AI system answered treatment-relevant questions on years of real
myeloma documentation at concordance with expert oncologists, with an
aggregate error rate within the range of disagreement between the oncolo-gists themselves. Retrieval-augmented generation and full-context input,
twostrategiesthathavedominatedpublishedworkonlanguagemodelsover
clinical records, converged on a shared performance ceiling. Supplying
either architecture with encoded clinical reasoning protocols lifted it above
that ceiling, but only agentic execution of those protocols retained its
advantage on the longest disease trajectories, the cases in which accurate
synthesis carries the greatest clinical weight and chart review consumes the
most physician time.
The shared performance ceiling that retrieval-augmented and full-context approaches reached indicates that the limiting factor on long-itudinal synthesis is not the quantity of evidence presented to the model.
Two further components each contributed, and they were separated by
record length. Encoded clinical reasoning protocols, delivered as prompt
content to iterative RAG, accounted for the aggregate gain and the entire
gain on the shortest records, where the relevant evidence is sparse enough
for a single generation step to integrate once the decision rule is made
explicit. On the longest records the same protocols added nothing, and only
their execution through explicit planning, iterative evidence gathering with
re-query on insufﬁcient results, structured memory, and deterministic
scoring calculators recovered concordance (+10.3 percentage points over
skill-augmented iterative RAG in the top decile). RAG and full-context
approaches delegate decomposition, evidence weighting, and clinical deci-sionrulestoasinglegenerationstep,andthepresentresultsindicatethatthis
becomes limiting only when the volume of documentation to be integrated
exceeds what that step can reliably attend to. This architectural choice is
supported by evidence that LLMs are unreliable for clinical calculations
unless paired with task-speciﬁc tools20 and by hybrid neuro-symbolic sys-tems that combine LLMs with rule-based reasoning for auditable clinical
information extraction21. Within the agent, the skill library is the largest
individually separable component (3.0 percentage points when removed),
and the remaining components contribute at most 0.4 percentage points in
isolation, but the comparison with skill-augmented iterative RAG shows
that their joint effect on long records is not captured by removing them one
at a time. The convergence previously observed on simpler clinical question
answering12, therefore, extends to the harder longitudinal synthesis regime,
and the present results identify encoded clinical protocols as the interven-tion required to break it in aggregate and their structured execution as the
intervention required on the longest records.
The clinical proﬁle of the agentic advantage identiﬁes a coherent
deployment target. The gap over the strongest non-agentic approach
widened with both question complexity and total record length, con-centrating on patients with the most treatment lines, relapse-remission
cycles, and accumulating eligibility constraints, and it persisted against
iterative RAG supplied with the same clinical protocols only on those
patients. A decade-long myeloma trajectory with multiple sequential regi-mens and evolving comorbidities is simultaneously the case where manual
chart review consumesthe most physician time and the case where accurate
longitudinal synthesis is most decision-relevant.
The system error rate (12.2%) was comparable to the rate of expert
disagreement on the same tasks (13.6%), but the severity distributions were
inverted. Among system errors, 57.8% were clinically signiﬁcant, against
18.8% of expert disagreements. The system, therefore, operated within the
bounds of human annotator variability in aggregate, while its errors carried
greater average clinical consequence. This distinction is not captured by
concordance metrics alone and deﬁnes the gap between matching expert
agreement in aggregate and readiness for clinical deployment22. One mea-surementasymmetryshould benoted:expertdisagreementsweremeasured
before adjudication, whereas system divergences were measured against the
ﬁnalized reference standard.
The dominant failure mechanismdifferedwith taskcomplexity. Errors
on single-record lookup tasks arose predominantly from incomplete
retrieval, a pattern directlyaddressable through retrieval engineering. Errors
on multi-criterion synthesis tasks arose when relevant evidence had been
retrieved but was not correctly integrated during reasoning, consistent with
the documented tendency of long-context language models to underweight
informationpositionedinthemiddleoftheirinput23andwithrecentreports
that contextual integration, rather than factual recall, dominates clinical
LLM failure modes in real-world deployment24. The same mechanism likely
explains part of the Full Context underperformance, where relevant pas-sages were present in the context window but were not reliably attended to.
Both limitations are properties of the underlying language model rather
than of the agentic architecture, and stronger long-context models may
narrow the gap.
An exploratory cross-dataset evaluation on the MIMIC-IV critical care
databasenumericallypreserved boththesystemrankingand thecomplexity
gradient without adaptation between cohorts. This analysis does not con-stitute external validation. The MIMIC-IV cohort was identiﬁed by ICD
code among intensive care admissions and differs from a dedicated
hematology cohort in patient selection, documentation density (median 29
versus 50.5 documents per patient), and follow-up (median 3.3 versus 5.5
years). With 20 patients and 89 pairs, the conﬁdence intervals of all
approaches overlapped. Validation on larger, prospectively deﬁned hema-tology cohorts at further institutions remains needed.
This study had several limitations. Most importantly, the evaluation is
retrospective, it establishes concordance with an expert reference standard
Table 1 | Error classiﬁcation of agentic system divergences
from expert consensus
Classiﬁcation
Overall
Level 1
Level 2
Level 3
Clinically
signiﬁcant error
33 (28.7%)
14
12
7
Clinically
insigniﬁcant error
24 (20.9%)
5
11
8
Partially correct
6 (5.2%)
1
5
0
Acceptable /
ambiguous
39 (33.9%)
9
12
18
Annotation error
11 (9.6%)
3
6
2
Pipeline failure
2 (1.7%)
1
0
1
Total
115
33
46
36
All 115 patient-question pairs for which the agentic system output diverged from the adjudicated
reference annotation on a single evaluation run (overall concordance 77.8%) were classiﬁed by a
senior hematologist. The clinically signiﬁcant error rate was 33 of 469 evaluable pairs (7.0%).
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
4

---

<!-- Page 5 -->

but does not test whether agentic assistance changes clinical decisions or
outcomes, which only prospective study with treating clinicians can deter-mine. The comparison was also restricted to locally deployable open-weight
models, as institutional data-privacy requirements precluded sending
records to proprietary frontier systems. The relative standing of those sys-tems on this task is therefore unknown. A related scope condition emerged
within our own comparison, where the agentic advantage was consistent
across three of ﬁve backbone models but attenuated for the two with the
strongestbaselineperformance(SupplementaryTable6),indicatingthatthe
beneﬁt depends on the long-context integration capacity of the underlying
model rather than being guaranteed by the architecture alone. The com-parisonthatisolatesagenticexecutionfromtheskilllibraryisfurtherlimited
by sample size. At Level 3 (90 pairs) the 5.4 percentage point difference
between the agent and skill-augmented iterative RAG has a conﬁdence
Radiology Report
a
Discharge Summary
Medical History
Diagnosis
Treatment
Laboratory Results
1,527 patients across 2 institutions
71,729 semi-structured reports
4,374,481 laboratory results
558 expert-annotated QA pairs
Curate questions from
active MM clinical
practice
Phase I: Question Curation
Standardize and stratify
by complexity
Harmonize phrasing, assign
complexity levels (L1/L2/L3)
Design structured
answer schemas
Define expected fields and
formats per question-type
48 templates across five
clinical tasks and three
complexity levels
Document
Conversion
Extraction &
Structuring
Metadata
Indexing
Quality Control
and Validation
QA Annotation
by 4 Oncologists
Patient ID
Report Type
Report Date
Document ID
{ json }
.PDF
.MD
Expert
Adjudication
Phase II: Cohort Sampling
External validation set:
20 patients (MIMIC-IV)
Independent cohort from
separate institution
Sample 100 patients for
in-house evaluation
Stratified by overall report
count & last report date
10/100/20 patients across
development, evaluation,
and external validation
Dev set: 10 patients (pre-2020 diagnosis)
Excluded from evaluations
Phase III: Expert Annotation
Double annotation for
in-house and external
Independent annotation
by two domain experts
Senior expert
adjudication
Fifth annotator resolves
all annotation conflicts
558 gold-standard QA
pairs: 469 in-house (TUM)
+ 89 external (MIMIC-IV)
No expert annotation
for development
0–9
10–19
20–39
40–59
60–79
80–99
100–149
150–199
200–399
Documents per patient
0
5
10
15
20
25
Patients (%)
Number of Documents per Patient
TUM (n=811)
MIMIC (n=716)
TUM median
MIMIC median
0–1
1–2
2–4
4–6
6–8
8–10
10–15
15–25
Follow-up span (years)
0
5
10
15
20
25
30
35
Patients (%)
Follow-up Span per Patient
TUM (n=811)
MIMIC (n=716)
TUM median
MIMIC median
TUM
MIMIC
0
25
50
75
100
Proportion of annotated pairs (%)
65.2%
28.6%
67.0%
22.0%
Annotation results
Direct agreement
Adjudicated
Excluded
36.4%
39.2%
TUM (n = 143)
13.6%
40.9%
27.3%
MIMIC (n = 22)
Interchangeable / equivalent
Clinically insignificant disagreement
Clinically significant disagreement
Ambiguous question / evidence
Single rater abstained
Different granularity
Adjudication results
b
c
d
e
g
f
0
0.2
0.4
0.6
0.8
1.0
Cohen's κ  /  Concordance score (%)
0.69
0.60
0.57
0.34
0.74
0.73
83.3%
74.6%
61.4%
75.0%
84.4%
57.1%
TUM L1 (n=192)
TUM L2 (n=168)
TUM L3 (n=83)
MIMIC L1 (n=40)
MIMIC L2 (n=32)
MIMIC L3 (n=14)
Cohen's κ
Inter-rater reliability
Concordance
Fig. 2 | Construction of longitudinal cohorts and an expert-annotated evaluation
dataset enabling clinically grounded assessment of longitudinal reasoning.
a Overview of data sources and preprocessing pipeline across two institutions,
including document extraction, structuring, metadata indexing, and quality control
applied to heterogeneous clinical records. b Distribution of document counts per
patient, demonstrating substantial variability in record density and reﬂecting the
complexity of real-world longitudinal documentation. c Distribution of follow-up
duration, highlighting long-term disease trajectories in the TUM cohort compared
with shorter observation windows in MIMIC-IV. d Study design and cohort
construction, including development, in-house evaluation, and cross-dataset eva-luation sets. e Annotation outcomes showing proportions of direct agreement,
adjudicated cases, and exclusions. f Inter-rater reliability across predeﬁned com-plexity levels, reported as Cohen’s κ and observed agreement, illustrating moderate
agreement for clinically complex tasks. The low κ at MIMIC Level 1 reﬂects a high
prevalence of negative responses, inﬂating the chance-agreement baseline.
g Distribution of adjudication categories, indicating that a substantial proportion of
disagreements reﬂects clinically insigniﬁcant or interchangeable interpretations
rather than true errors.
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
5

---

<!-- Page 6 -->

interval that includes zero, and the signiﬁcant difference on the longest
records rests on the ten patients in the top decile of record length. The
directionofbothdifferenceswasconsistentacrosscomplexitylevels,record-length bins, and the MIMIC-IV cohort, but their magnitude requires con-ﬁrmation in a larger cohort of patients with long disease trajectories.
The reference standard carries further caveats, though each was con-strained in turn. The questionbank wasdeveloped with hematologistsat the
primary institution and ﬁnalized before system development, so implicit
alignment between question design and architecture cannot be excluded.
The cross-dataset evaluation on a different institution and clinical domain
(MIMIC-IV) partially addresses this. The senior hematologist who drafted
the questions also adjudicated annotation disagreements and performed
error classiﬁcation without independent second review and without formal
blinding to system performance, which could bias clinical-signiﬁcance
assignments. Blinded re-annotation by an independent rater nonetheless
showed substantial to near-perfect reproducibility (κ = 0.667 across six
categories, 0.802 across three strata). Finally, expert disagreements were
classiﬁed before adjudication, whereas system divergences were measured
against the ﬁnalized reference standard, an asymmetry that may modestly
favor the system.
Within these bounds, skill-guided agentic reasoning reached a level
of concordance with expert consensus on real longitudinal myeloma
records that retrieval-augmented and full-context approaches did not,
retained its advantage on the longest records when the same clinical
protocols were supplied to iterative RAG, and did so with an error rate
falling inside the range of inter-expert variability on the same tasks,
though its residual errors carried greater average clinical consequence.
The practical implication is that the principal barrier to clinical use is no
longer aggregate accuracy but the severity proﬁle of the errors that
remain, a target that error-aware design and human oversight can
address directly. Prospective evaluation in routine care, with clinicians
acting on system outputs, will be required to establish whether these
results translate into measurable beneﬁt at the point of care.
Methods
The study was approved by the Ethics Committee of the Technical Uni-versity of Munich (approval 2024-590-S-CB), and informed consent was
waived, given the retrospective design. Use of MIMIC-IV data was con-ducted under the PhysioNet credentialed data use agreement25. All proce-dures followed the Declaration of Helsinki.
Study design and data sources
A retrospective evaluation of expert concordance was conducted on long-itudinal multiple myeloma records from two independent institutions (Fig.
2a). The primary dataset comprised all patients with a conﬁrmed multiple
myeloma diagnosis treated at TUM University Hospital between 1 January
2001 and 1 January 2026 (n = 811). Textual reports were extracted from
44,962 German-language clinical documents, yielding a median of 55
documents per patient (IQR 20 to 76, Fig. 2b) and a median follow-up of 6.3
years from diagnosis (IQR 1.7 to 9.7, Fig. 2c). The cross-dataset evaluation
set comprised 716 patients identiﬁed by ICD code among intensive care
admissions in the publicly available de-identiﬁed MIMIC-IV critical care
database19, yielding 26,767 clinical documents. This cohort was used with-out adaptation in an exploratory analysis of transferability, not as a vali-dation cohort.
Document preprocessing and extraction pipeline. Discharge sum-maries, radiology reports, pathology reports, tumor board proceedings,
and ancillary document types (cardiology, cytology, ﬂow cytometry, and
genomic diagnostics reports) were exported as PDF ﬁles from the insti-tutional SAP electronic health record system at TUM University Hospital
and converted to structured Markdown using a rule-based module that
applied font, size, positioning, and layout metadata to exclude non-clinical content and to identify section boundaries, which were preserved
as hierarchical headers in the output.
A post-processing step merged sections shorter than 50 words into the
nearest adjacent section and split sections exceeding 350 words into over-lapping chunks with a 50-word overlap. Laboratory reports stored as
structured data were handled separately and excluded from text
segmentation.
Document-level metadata (patient identiﬁer, report type, report date,
and document identiﬁer) were captured at export and stored alongside each
section as structured ﬁelds, enabling retrieval queries to ﬁlter by type, date,
or patient without parsing free text. Report type labels were mapped to a
controlled vocabulary of nine canonical categories used as ﬁlter arguments
by the agentic system’s retrieval tool. Sections were indexed using FTS5 full-text search with Porter stemming, and metadata ﬁelds were stored as
unindexed columns to support type- and date-based ﬁltering without
affecting relevance scoring.
Laboratory data normalization and concept mapping. Laboratory
values were extracted from the institutional SAP system as timestamped
observations comprising a test name, a numeric or categorical result, the
reporting unit, and the laboratory-deﬁned reference range. Because test
names in the source system reﬂect free-text entry conventions that
evolved over more than two decades of clinical use, a two-stage nor-malization pipeline was developed to enable reliable programmatic
retrieval.
In the ﬁrst stage, a catalog of canonical laboratory concepts was con-structed from all test names observed across the myeloma cohort. Each
unique institutional code was assigned a stable identiﬁer derived from a
deterministic hash of its normalized form. Text normalization comprised
case folding, transliteration of German umlauts (ä →ae, ü →ue, ö →oe,
ß →ss), removal of punctuation and special characters, and whitespace
collapsing, yielding 731 unique canonical codes.
In the second stage, an alias index was built to resolve synonymous
test names to canonical codes. A total of 1054 observed name variants
were mapped to 736 canonical target codes, producing 1404 alias
entries. Of the canonical codes, 228 (31%) were associated with two or
more synonymous input names, reﬂecting institutional naming
changes over time, the coexistence of abbreviated and full-length
designations (e.g., crp (c-reakt. pr) and crp (c-reakt. protein)), and
specimen-type sufﬁxes (e.g., albumin, albumin sm, albumin l). A set of
search terms was pre-computed per canonical code from tokenized
variants to support fuzzy matching at query time.
The resulting catalog spans myeloma-speciﬁc markers (serum and
urine immunoglobulin free light chains κ and λ, free light chain ratio, serum
proteinelectrophoresis,immunoﬁxation,immunoglobulinsG,A,M,andD,
β2-microglobulin),
prognostic
parameters
(lactate
dehydrogenase,
C-reactive protein, calcium, albumin, hemoglobin, creatinine), and the
broader set of routine hematological, biochemical, and coagulation tests
documented over each patient’s care. No unit conversion was applied; the
original test name, reporting unit, and institutional reference range were
returned alongside each numeric result. Laboratory values were indexed by
their original timestamps with no temporal windowing imposed.
Clinical question bank and evaluation cohorts
Three non-overlapping patient sets were deﬁned prior to system develop-ment (Figs. 2d and 3). A development set of ten patients was excluded from
allreportedevaluations.Fortheprimaryanalysis,100patientsweresampled
from the remaining TUM cohort using stratiﬁed sampling, with each
patient assigned ﬁve questions (two Level 1, two Level 2, one Level 3),
yielding 500 patient-question pairs. For the cross-dataset evaluation, 20
patients were selected from the MIMIC-IV cohort using the same proce-dure, yielding 100 pairs.
Clinical question bank: development and instantiation. The clinical
question bank was developed by a senior hematologist (KB) in con-sultation with the annotating oncologists (AP, CN, JS, and LM) prior to
any system development or evaluation. Templates were drafted to cover
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
6

---

<!-- Page 7 -->

core clinical decision tasks in the longitudinal management of multiple
myeloma, including current and prior treatment status, treatment
response assessment, toxicity and dose modiﬁcation documentation,
diagnostic workup completion, disease staging, comorbidity scoring, and
therapy eligibility determination. The initial template set was revised
through iterative consensus discussion until coverage of the intended task
space was judged representative. All revisions were completed before the
evaluation cohort was deﬁned and before any system outputs were
generated.
Each template was assigned by consensus to one of three complexity
levels based on the cognitive operations required to produce a correct
answer. Level 1 (single-record lookup) comprised questions answerable
fromasingledocumentorstructureddataentry,suchaswhetherthepatient
was currently receiving a speciﬁc medication. Level 2 (temporal reasoning)
required integration of information across multiple documents or time-points, such as identifying all documented treatment intervals for a given
agent or determining the best documented response under a speciﬁed
regimen. Level 3 (criteria-based synthesis) required structured synthesis
across document types, laboratory values, and clinical timepoints against a
multi-criterion decision rule, such as evaluating eligibility for BCMA-directed CAR-T-cell therapy. The ﬁnal bank comprised 48 templates (20 at
Level 1, 18 at Level 2, and 10 at Level 3) spanning ﬁve clinical task categories
(single choice, treatment intervals, ﬁrst occurrence, staging, and eligibility).
The full template list is provided in Supplementary Table 2.
The answer schema of each template determined the scoring method:
binary scoring for single categorical responses (a yes/no/not documented
answer, a single date, or a single staging score) and list-type F1 scoring for
enumerations (cycle start dates with doses, treatment intervals), as deﬁned
under Scoring and concordance computation.
For each patient in the evaluation cohort, ﬁve questions were instan-tiatedfromthetemplatebank(twoatLevel1,twoatLevel2,andoneatLevel
3) by random draw without replacement from a shufﬂed deck at each
complexity level (seed = 42). When the deck was exhausted, it was reshuf-ﬂed, ensuring balanced reuse across patients. Date placeholders were
replacedwith the date of the last available clinical report for that patient. For
the MIMIC-IV cohort, de-identiﬁed dates were used as recorded in the
dataset, which applies a consistent per-patient shift that preserves temporal
ordering and intervals. Whether a given question was answerable from a
particular patient’s record was determined only during expert annotation.
The same instantiation procedure was applied to both cohorts.
TUM University
Hospital
In-house database
MIMIC-IV Note
dataset
P=145,915 patients
P=811 patients
With multiple myeloma
diagnosis
P=716 patients
With multiple myeloma
diagnosis
P=776 patients
Matching documentation
criteria
P=662 patients
Matching documentation
criteria
P=35 patients
Excluded with insuficient
documentation
P=45 patients
Excluded with insufficient
documentation
Evaluation set
P=100 patients
Stratified sampling
External validation set
P=20 patients
Stratified sampling
Development set
P=10 patients
(no expert annotation)
n=500 question-answer
pairs
Two level 1, two level 2,
and one level 3
n=31 question-answer
pairs
Excluded post-adjudication
n=11 question-answer
pairs
Excluded post-adjudication
n=100 question-answer
pairs
Two level 1, two level2,
and one level 3
n=469 evaluable
question-answer pairs
Primary analysis
n=89 evaluable
question-answer pairs
External validation
Fig. 3 | Cohort selection yields representative evaluation sets for longitudinal
clinical reasoning tasks. Flow diagram of patient inclusion from institutional
(TUM) and external (MIMIC-IV) datasets, including ﬁltering based on diagnosis
and documentation criteria. The primary evaluation cohort comprised 100 patients
with 500 annotated question–answer pairs, of which 469 were retained after
adjudication. The cross-dataset evaluation cohort (MIMIC-IV) included 20 patients
with 100 annotated pairs, of which 89 were retained. Stratiﬁed sampling ensured
coverage across varying documentation density and temporal extent, supporting
evaluation of reasoning under heterogeneous real-world conditions.
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
7

---

<!-- Page 8 -->

Expert annotation and adjudication
All pairs were annotated by independent chart review prior to system
evaluation, with raters blinded to each other and to all system outputs. Each
TUM patient was reviewed by exactly two of four oncologists with multiple
myelomaexpertise(AP,CN,JS,andLM).Disagreementswerereviewedbya
senior hematologist (KB) and classiﬁed into one of ﬁve categories.
Annotation protocol. Prior to annotation, all four oncologists (AP, CN, JS,
and LM) received structured training from the senior hematologist (KB) on
the question bank, the answer schema conventions, the complexity-level
deﬁnitions, and the criteria for abstention. Each annotator was assigned 50
patients from the TUM evaluation cohort by randomized balanced alloca-tion such that each patient was reviewed by exactly two annotators and no
annotator pair was systematically overrepresented (seed = 42). For the
MIMIC-IV cohort, 20 patients were distributed between two of the same
annotators using the same allocation procedure.
Annotation was performed using a purpose-built Streamlit web
application that presented each question with schema-aware input widgets
(single-choice dropdowns, multi-interval entry forms, criteria tables with
per-criterion status ﬁelds, date entry, and free-text ﬁelds). Annotators were
instructed to use the abstain checkbox when an answer was not clearly
supported by available documentation up to the cutoff date, and could
optionally select one or more evidence documents and provide free-text
comments. All responses were persisted to CSV logs with timestamps.
For the TUM cohort, annotators reviewed patient records using the
institutional SAP interface, which they use routinely in clinical practice.
Each question speciﬁed a cutoff date; annotators were instructed to dis-regard documentation dated after the cutoff and, for conﬂicting statements,
to prefer the most recent documentation before that date. For the MIMIC-IV cohort, annotators accessed an equivalent data browser providing report
viewing and structured laboratory retrieval over the de-identiﬁed database.
Annotators were blinded to each other’s responses throughout; the appli-cation enforced single-user login and stored responses in separate log ﬁles.
No model-generated content was displayed at any point during annotation.
Adjudication rules and disagreement taxonomy. Patient-question
pairs for which two independent annotators did not reach direct agree-ment fell into one of three types: categorical disagreements (both anno-tators provided a response but on differing substantive content), single-rater abstentions (one annotator provided a response and the other
abstained), and dual abstentions (both annotators abstained). Catego-rical disagreements and single-rater abstentions were referred to the
senior hematologist (KB) for adjudication; dual abstentions were exclu-ded from the evaluable set without adjudication.
The adjudicator reviewed each disagreement using the same record
interface and cutoff-date convention as the original annotators. Both
annotators’ responses were presented side by side, including evidence
selections and comments, and the adjudicator provided a ﬁnal answer using
the same schema-aware interface. The adjudicator could adopt either
annotator’s response or provide an independent answer. In single-rater
abstention cases, the non-abstaining rater’s response was independently
veriﬁed rather than accepted by default. Pairs for which the adjudicator also
abstained were excluded from the evaluable set.
Each adjudicated disagreement was classiﬁed into one of ﬁve cate-gories. Interchangeable or equivalent responses covered cases in which both
answers were clinically synonymous or differed only in phrasing, abbre-viation, or formatting. Clinically insigniﬁcant disagreement covered casesin
which one annotator made an error or omission that would not alter a
clinical decision. Clinically signiﬁcant disagreement covered cases in which
the two annotators reached substantively different clinical conclusions with
different management implications. Ambiguous question or evidence
coveredcasesinwhichtherecorddidnotcontainsufﬁcientorunambiguous
information,ortheinstantiatedquestionadmittedmorethanonedefensible
interpretation. The difference in response granularity covered cases in
which both annotators were correct but reported at different levels of detail.
Single-rater abstentions were adjudicated but not assigned a disagreement
category. The adjudicated answer served as the reference standard for all
concordance analyses. For pairs with direct agreement, the shared answer
was used without adjudication.
Expert annotation and adjudication outcomes. For the TUM cohort,
direct agreement was reached on 326 of 500 pairs (65.2%). A further 143
(28.6%) were included after adjudication and 31 (6.2%) were excluded
(29 dual abstentions and 2 adjudicator abstentions), yielding 469 eva-luable pairs in the primary analysis (200 Level 1, 179 Level 2, 90 Level 3;
Fig. 2e). Pre-adjudication inter-rater agreement was κ = 0.69 at Level 1
(observed agreement 83.3%, n = 192), κ = 0.60 at Level 2 (observed
agreement 74.6%, n = 168), and κ = 0.57 at Level 3 (observed agreement
61.4%, n = 83) (Fig. 2f). Among adjudicated cases, the most frequent
disagreement categories were interchangeable or equivalent responses
(39.2%) and clinically insigniﬁcant disagreement (36.4%), with the
remainder attributable to clinically signiﬁcant disagreement (8.4%),
ambiguous question or evidence (7.0%), differences in response granu-larity (3.5%), and single-rater abstentions (5.6%) (Fig. 2g).
For the MIMIC-IV cohort, direct agreement was reached on 67.0% of
pairs. A further 22.0% were included after adjudication, and 11.0% were
excluded, yielding 89 evaluable pairs. Pre-adjudication inter-rater agree-ment was κ = 0.74 at Level 2 (observed agreement 81.2%, n = 32) and
κ = 0.73 at Level 3 (observed agreement 78.6%, n = 14). The lower Level 1
kappa (κ = 0.34, observed agreement 75.0%, n = 40) reﬂects the high pre-valence of negative responses in the MIMIC-IV records (72.5% of Level 1
answers were “False”), which inﬂates the chance-agreement baseline and
suppresses κ even when observed agreement is high.
Agentic system and comparators
The agentic system was built around an explicit separation of clinical rea-soning from language generation, with four architectural components dis-tinguishing it from retrieval-based approaches (Fig. 4). Question-type-speciﬁc reasoning protocols were drawn from an indexed clinical skill
library and selected at runtime according to the task. An ordered tool-use
plan with explicit stopping conditions was constructed prior to evidence
retrieval. A structured memory state encoding the query, accumulated
evidence, missing information, and stopping conditions was maintained
and updated after each step. Tools included report and laboratory value
retrieval with type and date ﬁlters, alongside deterministic clinical scoring
calculators that encoded staging and eligibility rules without delegating
them to the language model. Final answers followed a schema-deﬁned
format with inline source citations.
The same locally deployed 120-billion-parameter open-weight lan-guage model (gpt-oss-120b26) was used across all four comparator
approaches and the same patient record database. In Simple RAG, single-pass dense retrieval was implemented without query rewriting or
reranking27. Iterative RAG was extended to include subquery rewriting,
hybrid BM25 and dense retrieval fusion, cross-encoder reranking, and a
multi-round sufﬁciency loop5,28. Skill-augmented Iterative RAG added the
runtime skill selection step of the agent to this pipeline. Before retrieval, the
same selection prompt, keyword fallback, and deterministic policy-skill
attachment chose modules from the indexed clinical skill library (mean 6.9
modules per question, compared with 6.8 for the agent), and the selected
workﬂow, parsing, and knowledge skills were rendered into the subquery
rewriting and answer prompts, style skills into the answer prompt, and
policy skills as plain-text instructions into the answer prompt. Workﬂow
skills that reference tool invocations were included as plain text. Retrieval,
reranking, the sufﬁciency loop, the language model, and decoding settings
were identical to Iterative RAG, and no tool-use plan, tool execution,
structured memory state, policy engine, or scoring calculator was available.
In the Full Context conﬁguration, retrieval was bypassed entirely, all
documents and laboratory values were concatenated in reverse chron-ological order until the context window was ﬁlled12. Two additional com-parators are reported in Supplementary Table 3.
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
8

---

<!-- Page 9 -->

Agentic system: implementation details. The agentic system was
implemented as a four-phase reasoning pipeline. Each phase corre-sponded to a structured prompt whose output was parsed as JSON and
validated before progression to the next phase. The four phases were
question assessment and skill selection, tool-use plan construction,
iterative tool execution, and ﬁnal answer synthesis. A schematic overview
is provided in Fig. 4.
Phase I: Question assessment and skill selection. Upon receipt of a
clinical question, the system derived a short medical analysis identifying the
clinical intent and key hypotheses, a list of required and currently missing
information points, and a preliminary complexity assessment. In parallel, a
subset of skill modules was selected from the indexed clinical skill library
based on question content and available skill summaries. Heuristic keyword
matching served as a fallback to ensure that question-type-speciﬁc style
skills were activated even when the language model omitted them, for
example, questions containing temporal keywords triggered the current-status style skill, and questions referencing eligibility criteria triggered the
eligibility style skill. A base structured-annotation style skill was always
included to enforce the two-line output format.
Clinical skill library. The skill library comprised modular instruction
packages in four categories. Workﬂow skills encoded task-speciﬁc decom-position strategies and evidence priorities for clinical tasks such as therapy
reconstruction, eligibility assessment, staging score calculation, and
laboratory trend interpretation. Parsing skills provided normalization rules
for institutional abbreviations, German-language date formats, and entity
synonymy (e.g., mapping trade names to generic drug names). Style skills
deﬁned answer structure templates for each question type, including
required ﬁelds and formatting conventions. Policy skills encoded determi-nistic precedence rules for resolving contradictory evidence, including
temporal authority (most recent document takes precedence), plan-versus-administered therapy disambiguation (administered therapy overrides
documented plans), and contradiction resolution heuristics.
Skills were indexed by identiﬁer and category. The language model
selectedrelevant skill identiﬁers froma summary prompt listingallavailable
Patient
Is this patient eligible for
CAR-T therapy?
I. Receive patient
and question
II. Interpret
question and
select suitable
agent skills
User workflow
Agent workflow
Structured model context
Task context
Retrieved skills
Required evidence
Stop conditions
Retrieved information
Tools and Skills
Skill library
III. Draft
ordered tool-use plan
Task context
Retrieved skills
Ordered tool-use plan
{ }
{ }
{ }
{ }
IV. Execute
tools to retrieve
information
Toollibrary
{ }
{ }
{ }
{ }
{ }
{ }
Task context
Retrieved information
+
-
Database
+
Ordered tool-use plan
{ }
{ }
{ }
{ }
Structured
retrieval
tool
{ }
V. Sort and
prioritize
retrieved
information
Is this patient eligible for
CAR-T therapy?
Answer: Yes
Reasoning: The patient has
received therapies with IMiD [1],
an anti-CD38 antibody [2], and …
[1] 2025-10-09
discharge_note
[2] 2023-05-29
tumor_board
[3] 2020-12-04
rad_report
[4] 2026-02-14
Creatinine
VI. Formulate
answer with
sources
Task context
Retrieved information
Patient
a
b
c
d
Report Type
Report Date
Fig. 4 | Agentic system enables structured, traceable clinical reasoning across
longitudinal patient records. a User-facing workﬂow illustrating query input and
generation of citation-backed answers grounded in patient records. b Internal agent
workﬂow, including question interpretation, retrieval of task-speciﬁc clinical skills,
generation of an ordered tool-use plan, iterative evidence retrieval, and synthesis.
c Structured model context integrating task requirements, retrieved domain
knowledge, intermediate evidence, and stopping criteria for reasoning completion.
d Tool and skill library supporting structured access to clinical reports, laboratory
trajectories, and deterministic scoring systems. Together, these components enable
multi-step reasoning in which each intermediate step is explicitly linked to retrieved
evidence, ensuring that ﬁnal answers are veriﬁable and traceable to source
documents.
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
9

---

<!-- Page 10 -->

skills. Selected skills were rendered into two context blocks: a workﬂow
context block (workﬂow, parsing, and knowledge skills) injected during tool
execution, and a style context block (style skills) injected during ﬁnal answer
synthesis. Policy skills were attached deterministically based on the selected
style and workﬂow skills rather than bymodel selection, ensuring consistent
application of temporal authority and contradiction resolution rules
regardless of model selection behavior. Across the evaluation cohort, an
average of 6.7 skill modules were selected per question, corresponding to
~8000 tokens of skill context, compared with ~49,000 tokens required to
load all 42 modules unconditionally. The contribution of the selection
mechanism to accuracy and efﬁciency is reported in the ablation analysis
(Supplementary Table 5).
Fixed baseline prompt. All system conﬁgurations, including ablation
conditions in which the skill library was disabled, shared a ﬁxed baseline
prompt of approximately 500 tokens. This prompt provided task framing
(instructing the model to answer clinical questions from retrieved context
only), the two-line output format speciﬁcation, all answer schema deﬁni-tions with worked examples covering single-choice, list, multi-interval,
cycle-start-dose-list, and criteria-table formats, citation formatting rules
using bracketed context identiﬁers, the distinction between “Not docu-mented” (information absent from the record) and “No” (documented
negative ﬁnding), and drug name normalization mappings covering drug
class to substance mappings (CD38 antibodies, immunomodulatory drugs,
proteasome inhibitors, CAR-T, and bispeciﬁc T-cell engagers), common
abbreviations (Dara, Btz, and Len), and standard regimen names (VRd,
KRd, Dara-Rd, and DVRd). Clinical reasoning workﬂows, temporal rea-soning policies, disease-speciﬁc reference knowledge (staging criteria and
response categories), and structured retrieval strategies were provided
exclusively by the skill library, ensuring that ablation comparisons isolated
the contribution of clinical reasoning protocols from formatting, schema,
and normalization knowledge.
Phase II: Tool-use plan construction. A structured tool-use plan
was drafted as a JSON object containing an ordered array of steps and a
set of global stopping conditions. Each step speciﬁed a step number, a
natural-language objective, the tool to be invoked, the tool arguments
as a JSON object, a list of evidence requirements, and a conditional
stopping rule. Up to three plan construction attempts were permitted;
if the language model returned an invalid or empty plan, a repair
prompt was appended, and the plan was regenerated. If all three
attempts failed, the run was terminated as a pipeline failure. In ablation
conditions where planning was disabled, tools were selected reactively
at each execution step without a pre-drafted plan.
Phase III: Iterative tool execution. Across execution rounds, the
systemmaintainedastructuredmemorystateasaJSONobjectencodingthe
original query, accumulated evidence from prior tool calls, outstanding
missing information, and the global stopping conditions deﬁned in the tool-use plan. This state was updated after each round and passed forward to
inform tool selection, re-query decisions, and termination.
The plan was executed step by step, with up to eight tool-use rounds
permitted per question. At each round, the language model received the
current plan step, accumulated evidence from prior rounds, the list of still-missing information, and the set of allowed tools, then selected one of three
actions. It could invoke a speciﬁed tool, advance to the next plan step
without a tool call, or terminate execution and proceed to answer synthesis.
If the model chose to terminate before executing at least one tool call for the
currentstepand furtherplannedstepsremained,arepairpromptrequired it
to either execute the planned tool or explicitly skip the step.
Duplicate queries (identical tool name and query string) were blocked,
and the model was notiﬁed. A negative query cache tracked report retrieval
queries that returned no results, preventing re-execution of identical
unsuccessful queries. Tool results were cached within each run to avoid
redundant calls with identical arguments. An automatic adjustment
mechanism progressively broadened retrieval parameters after repeated
empty results: after one failure, the number of returned results was doubled
(up to a cap of 30), after two failures, the query was reduced to its keyword
subset, and after three failures, temporal scope restrictions were removed. A
context budget of 120,000 tokens was enforced; if the estimated token count
of accumulated context nodes exceeded this limit, retrieval was terminated
early, and the system proceeded to answer synthesis. Context nodes were
deduplicated by section identiﬁer before being passed to the ﬁnal
answer phase.
Tool speciﬁcations. Five tool classes were available to the agentic
system. The report retrieval tool performed a keyword search over the
documentdatabaseusingBM25ranking(BM25Okapifromtherank_bm25
library). The tool accepted a free-text query string, a report type ﬁlter
selecting from nine canonical document categories, a temporal scope (all
records, the most recent document, a speciﬁc date, or a date range), and
corresponding date parameters. A report type synonym mapping normal-ized common German-language and abbreviated report type names to
canonical values, and query strings were sanitized to remove answer-schema tokens that the language model occasionally included in retrieval
queries.
The laboratory query tool fetched structured laboratory values by
canonical marker key directly from the laboratory database table, accepting
a list of canonical lab keys with the same temporal scope options as the
report retrieval tool. The set of available canonical keys was determined per
patient at runtime and provided to the language model in the prompt to
prevent queries for non-existent markers. A default limit of ﬁve results per
marker was applied.
Four deterministic clinical scoring calculators were provided, each
implemented as a stateless function with validated inputs and JSON
output. The ISS (International Staging System) assigned Stage I when
serum β2-microglobulin was below 3.5 mg/L and serum albumin was at
least 3.5 g/dL, Stage III when β2-microglobulin was 5.5 mg/L or above,
and Stage II otherwise. The R-ISS (Revised ISS) assigned Stage I when
ISS Stage I criteria were met, together with the absence of high-risk
cytogenetic abnormalities (del(17p), t(4;14), or t(14;16)) and normal
LDH, Stage III when ISS Stage III criteria were met together with either
high-risk cytogenetics or elevated LDH, and Stage II otherwise. The R2-ISS (Second Revision ISS) incorporated additional risk factors,
including the LDH/ULN ratio and 1q gain/ampliﬁcation status,
yielding four stages (I–IV). The HCT-CI (Hematopoietic Cell Trans-plantation Comorbidity Index) was computed from 17 boolean
comorbidity ﬂags with weights of 1 (arrhythmia, cardiac disease,
inﬂammatory bowel disease, diabetes requiring medication, cere-brovascular disease, psychiatric disturbance, mild hepatic abnorm-ality, obesity with BMI above 35, and persistent infection), 2
(rheumatologic
disease,
peptic
ulcer,
moderate-to-severe
renal
impairment, and moderate pulmonary disease), or 3 (prior solid
tumor, heart valve disease, severe pulmonary disease, and moderate-to-severe hepatic disease), with risk groups deﬁned as low (score 0),
intermediate (score 1–2), and high (score ≥3).
Phase IV: Final answer synthesis. After tool execution, accumulated
contextnodeswerededuplicatedandassignedsequentialcitationidentiﬁers.
The language model received the original question, patient context, a plan
executionsummary,the formatted contextsnippetswith citationidentiﬁers,
the style context from selected skills, the response requirements derived
from the question assessment, and the output of the policy engine, where
applicable. The policy engine was a deterministic module that ranked
retrieved evidence items by temporal authority and recency, resolved con-tradictions between planned and administered therapies, and produced a
structured resolution (select, abstain, or conﬂict) passed to the ﬁnal answer
signature.
The ﬁnal answer was required to conform to a two-line format com-prising an “Answer”: line containing the schema-aligned value and a
“Reasoning”: line containing one to two sentences with inline citation
references. If the initial output did not conform to this format, a repair
prompt was appended, and the answer was regenerated (up to two
attempts). If no valid answer was produced after all attempts, the run was
recorded as a pipeline failure. Citation identiﬁers appearing in the answer
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
10

---

<!-- Page 11 -->

were validated against the set of available context nodes, and citations
referencing non-existent sources were ﬂagged as potentially hallucinated.
Decoding and inference settings. All language models were deployed
locally on a single NVIDIA H200 GPU using a vLLM inference server with
LiteLLM as the routing layer, providing an OpenAI-compatible API end-point. The primary model (gpt-oss-120b) was served in mxfp4 precision.
Decoding parameters were set to the values recommended by the respective
model developers and held constant within each model’s evaluation; no
parameter optimization was performed on the evaluation cohort. Run-to-runvariabilityattributabletostochasticdecodingwascharacterizedthrough
the ten-run stability analysis (Supplementary Table 4).
Comparator conﬁgurations. Simple RAG, Iterative RAG, and Full
Context are described above. All comparators used the same locally
deployed 120-billion-parameter language model (gpt-oss-120b), the
same patient record database, and the same structured answer prompt
requiring the two-line format. The temperature was set to 0.2 for all
comparator conﬁgurations. Maximum output tokens were set to 512 for
answer generation and 1024 for query generation, where applicable. The
embedding model used for dense retrieval was distiluse-base-multi-lingual-cased-v2, a multilingual sentence transformer producing nor-malized embeddings for cosine similarity computation.
The LLM Baseline conﬁguration received only the patient identiﬁer,
the question text, a reference date, and the answer schema, with no record
access or retrieval context of any kind. The system prompt instructed the
model to answer based solely on its parametric knowledge, establishing a
ﬂoor for performance without record access.
Advanced RAG extended Simple RAG with query rewriting into up to
eight focused retrieval queries, hybrid fusion of BM25 and dense scores
(BM25builtovercharactertrigramswithk1=1.2andb=0.75,fusionweight
α = 0.5), and cross-encoder reranking using bge-reranker-v2-m3. The top
20 documents after reranking were packed into the context window, subject
to the same 120,000-token budget. This conﬁguration is reported in Sup-plementary Table 3 but is not included in the main comparator set.
Skill-augmented Iterative RAG (Skill RAG) reused the Iterative RAG
pipeline unchanged and prepended the agent’s Phase I skill selection: the
same AssessAndSelectSkills signature with the same inputs, the same heur-istic keyword fallback and always-included base style skill, and the same
deterministic policy-skill attachment, the only difference being that no tool
list was present in the prompt. The selectedmodules were renderedwith the
agent’sownrenderingfunctionsintothetwocontextblocksdescribedabove
and injected at the points given under Agentic system and comparators;
policy skills, which the agent passes by identiﬁer to its deterministic policy
engine, were rendered as plain-text instructions because no policy engine
was available. The selected modules corresponded to ~8000 tokens of skill
context, which counted against the same 120,000-token budget as the
retrieved documents. A second variant loaded all 42 skill modules uncon-ditionally at the same injection points (approximately 49,000 tokens),
mirroring the unﬁltered-library ablation of the agent; it was evaluated over
ﬁve runs and is reported in Supplementary Table 5 only.
Error classiﬁcation and citation sufﬁciency
Allpatient-questionpairsforwhichtheagenticsystemdivergedfromexpert
consensus were classiﬁed by severity using a six-category taxonomy aligned
with the adjudication categories applied during expert annotation, enabling
direct comparison of system error rates with expert disagreement rates at
equivalent severity levels. Citation sufﬁciency, the degree to which retrieved
sources supported each answer, was assessed separately.
Error classiﬁcation protocol. Error classiﬁcation was performed by the
senior hematologist (KB) on a single evaluation run with overall con-cordance of 77.8%, 2.3 percentage points below the ten-run mean of
80.1% and below the lowest of the ten reported runs (78.0%), selected to
provide a conservative basis for error rate estimation. All 115 patient-question pairs for which the system output diverged from the adjudicated
expert consensus, including list-type responses with partial but incom-plete overlap, were submitted for classiﬁcation.
Classiﬁcation was performed using a purpose-built review application
that presented each case with the question text, answer schema, the adju-dicated reference annotation, and the full agent response comprising the
extracted answer, the reasoning chain with inline citation identiﬁers, and all
retrievedsourcedocuments.Retrieveddocumentswereseparatedintothose
citedintheagent’sreasoningandthoseretrieved butnotcited;eachcould be
expanded to display the full report text with the cited passage highlighted.
The reviewer additionally had access to the institutional SAP interface to
verify claims against the primary clinical record when needed.
Each divergence was classiﬁed into exactly one of six categories.
Annotation error (category A) covered cases in which the system response
was correct and the adjudicated reference was wrong or incomplete.
Acceptable or ambiguous (category B) covered cases in which both the
system response and the reference were clinically defensible, given the
available evidence. Partially correct (category C) covered cases in which the
system captured the correct clinical concept, but with incomplete or
imprecise details. Clinically insigniﬁcant error (category D) covered cases in
which the system response was incorrect, but the error would not alter a
clinical decision. Clinically signiﬁcant error (category E) covered cases in
which the system response was incorrect in a way that could alter a clinical
decision. Pipeline failure (category F) covered cases in which the system did
not produce a valid, schema-conformant response within the permitted
retry budget. The threshold separating clinically insigniﬁcant from clinically
signiﬁcant errors was whether a treating clinician relying on the system
response rather than the correct answer would be expected to make a
different management decision.
The clinically signiﬁcant error rate reported in the Results (7.0%, 33 of
469 evaluable pairs) was deﬁned as the proportion of category E errors over
all evaluable pairs. Because the classiﬁed run had below-average con-cordance, this rate is a conservative estimate. Error classiﬁcation was per-formed by a single reviewer without an independent second review, a
limitation acknowledged in the Discussion.
To assess the reproducibility of the primary error classiﬁcation, a
blinded re-annotation sub-study was conducted on a proportional stratiﬁed
random sample of the 115 divergent patient-question pairs. The pairs were
collapsed into three severity strata before sampling, comprising cases clas-siﬁedasannotationerrororacceptableandambiguous(categoriesAandB),
cases classiﬁed as partially correct or clinically insigniﬁcant error (categories
C and D),and cases classiﬁed as clinicallysigniﬁcant error or pipeline failure
(categories E and F). A 40 % proportional stratiﬁed random sample was
drawn from each stratum (seed = 42), with any rounding remainder
assigned to the E+F stratum, yielding n = 46 cases. Cases were presented in
order of patient and question identiﬁer to an independent rater (JS), blinded
to the original classiﬁcation, who applied the same six-category taxonomy
and clinical-signiﬁcance threshold used in the primary error classiﬁcation.
Agreement is quantiﬁed using Cohen’s κ for both the collapsed three-stratum scheme and the full six-category scheme, with 95% conﬁdence
intervals computed by bootstrap (Nboot = 10,000).
Citation sufﬁciency assessment. Citation sufﬁciency was assessed on
the same evaluation run used for error classiﬁcation (overall concordance
77.8%). A stratiﬁed sample of 96 agentic system responses was drawn,
comprising 16 responses from each of six cells deﬁned by the cross-classiﬁcation of complexity level (Level 1, Level 2, and Level 3) and
concordance status (concordant and discordant), with the constraint that
each of the 48 question templates contributed at least one response.
Within each cell, responses were drawn randomly from the available pool
after satisfying the template coverage constraint.
Assessment was performed by two reviewers (KB and CN), who
dividedthe96casesbetweenthemandusedthesamereviewapplicationand
record access as for error classiﬁcation.
For each response, the reviewer assessed whetherthe cited sources fully
supported the answer on a three-point scale: fully supported (cited evidence
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
11

---

<!-- Page 12 -->

clearly and completely justiﬁed the answer), partially supported (cited evi-dence covered some aspects but was incomplete or insufﬁcient), or not
supported (cited evidence did not justify the answer). Support was assessed
independently of answer correctness. For responses rated as partially or not
supported, the reviewer identiﬁed whether a relevant document appeared in
the retrieved-but-not-cited set, and classiﬁed the dominant failure
mechanism as one of three types: reasoning failure (the relevant document
was retrieved but not used or was misinterpreted during synthesis), retrieval
failure (the relevant document existed in the record but was not returned by
the retrieval tools), or true knowledge gap (the information required to
answer the question was not present in the patient record).
Statistical analysis
The primary outcome was concordance with expert consensus, deﬁned as
the proportion of pairs for which system output matched the adjudicated
reference on substantive content, with list-type items scored by entry-level
F1.Secondaryoutcomesweretheclinicallysigniﬁcanterrorrateandcitation
sufﬁciency. Record-length sensitivity was examined as a pre-speciﬁed
exploratory analysis (Supplementary Table 9). Reporting followed the
TRIPOD + AI guidelines29.
Scoring and concordance computation. For single-value categorical
items, scoring was binary: a score of 1 was assigned if the system output
matched the adjudicated reference in substantive content and 0 other-wise. Matching was performed after normalization of both the system
output and the reference annotation, including extraction of the answer
value from the two-line output format, case-insensitive comparison,
whitespace trimming, and removal of formatting artifacts. Format
deviations that did not alter substantive content were not penalized.
Semantic equivalences were applied where clinically appropriate, for
therapy-related questions, “nie verabreicht” (never administered) and
“nicht dokumentiert” (not documented) were treated as equivalent when
the patient record contained no evidence that the therapy had ever
been given.
For list-type items, F1 was computed over the set of response entries
against the reference list, with each entry treatedas an atomic unit.Precision
was the fraction of system entries matching a reference entry, recall was the
fraction of reference entries matched by a system entry, and F1 was their
harmonic mean. For list-type items preceded by a status ﬁeld, the status was
evaluated separately: an incorrect status (e.g., “Nie verabreicht” when
reference entries existed) resulted in a score of 0 for the entire item,
regardless of entry-level matching.
Overall concordance was computed as the mean score across all eva-luable patient-question pairs, where each pair contributed either a binary
score (0 or 1) or a continuous F1 score (0 to 1) depending on the answer
schematype.Per-questionscoreswereﬁrstaveragedacrosstenindependent
runs,
and
overall
concordance
was
computed
from
these
per-question means.
Conﬁdence intervals and pairwise signiﬁcance tests were computed
using a cluster bootstrap procedure. Whole patients were resampled with
replacement, retaining all questions per sampled patient to account for
within-patient correlation; the concordance statistic was recomputed on
each resample over Nboot = 10,000 iterations. The 2.5th and 97.5th per-centiles of the bootstrap distribution deﬁned the 95% conﬁdence interval
(two-sided). The two-sided p value for pairwise differences was derived as
the proportion of bootstrap resamples in whichthe absolute deviation of the
resampled difference from its mean equaled or exceeded the absolute
observed difference (shift-to-null method). Bonferroni correction was
applied within each stratum using m = 6 headline pairwise comparisons,
capped at 1.0. Results of all pairwise comparisons are reported in Supple-mentary Table 3.
Data availability
The MIMIC-IV database used for external validation is publicly available
under the PhysioNet credentialed data use agreement at https://doi.org/10.
13026/1n74-ne17. The in-house TUM longitudinal myeloma dataset can-notbesharedpubliclyowingtopatient-privacyregulationsandinstitutional
data-governance requirements. Anonymized aggregate results supporting
the ﬁndings of this study are available from the corresponding author
(johannes.moll@tum.de) on reasonable request from the date of publica-tion. Requests will be reviewed by the study team, and a signed data access
agreement will be required before release.
Code availability
The underlying code for this study, comprising the complete agentic system
implementation (retrieval tools, the clinical skill library, scoring calculators,
and a database ingestion pipeline designed for institutional deployment), is
available on GitHub and can be accessed at https://github.com/jomoll/
onco-agent.
Received: 8 June 2026; Accepted: 23 September 2026;
References
1.
Rajkumar, S. V. Multiple myeloma: 2022 update on diagnosis, risk
stratiﬁcation, and management. Am. J. Hematol. 97, 1086–1107
(2022).
2.
Cui, H. et al. Timer: Temporal instruction modeling and evaluation for
longitudinal clinical records. npj Digit. Med. 8, 577 (2025).
3.
Holmgren, A. J., Apathy, N. C., Crews, J. & Shanafelt, T. National
trends in oncology specialists’ EHR inbox work, 2019–2022. J. Natl.
Cancer Inst. 117, 1253–1259 (2025).
4.
Du, X. et al. Performance and improvement strategies for adapting
generative large language models for electronic health record
applications: a systematic review. Int. J. Med. Inform. 205, 106091
(2025).
5.
Liu, S., McCoy, A. B. & Wright, A. Improving large language model
applications in biomedicine with retrieval-augmented generation: a
systematic review, meta-analysis, and clinical development
guidelines. J. Am. Med. Inform. Assoc. 32, 605–615 (2025).
6.
Qiu, J. et al. LLM-based agentic systems in medicine and healthcare.
Nat. Mach. Intell. 6, 1418–1420 (2024).
7.
Truhn, D. et al. Artiﬁcial intelligence agents in cancer research and
oncology. Nat. Rev. Cancer 26, 256–269 (2026).
8.
Ferber, D. et al. Gpt-4 for information retrieval and comparison of
medical oncology guidelines. NEJM AI 1, AIcs2300235 (2024).
9.
Lu, K.-H. et al. Enhancing oncology-speciﬁc question answering with
large language models through ﬁne-tuned embeddings with synthetic
data. JCO Clin. Cancer Inform. 9, e2500011 (2025).
10. Liu, X., Zhang, L., Munir, S., Gu, Y. & Wang, L. Verifact: enhancing
long-form factuality evaluation with reﬁned fact extraction and
reference facts. In Proc. 2025 Conference on Empirical Methods in
Natural Language Processing 17919–17936 (Association for
Computational Linguistics, 2025).
11. Chung,P. et al. Verifying factsin patient care documents generated by
large language models using electronic health records. NEJM AI 3,
AIdbp2500418 (2025).
12. Myers, S. et al. Evaluating retrieval-augmented generation versus
long-context input for clinical reasoning over electronic health
records. J. Am. Med. Inform. Assoc. ocag139 (2026).
13. Tu, T. et al. Towards conversational diagnostic artiﬁcial intelligence.
Nature 642, 442–450 (2025).
14. Schmidgall, S. et al. Agentclinic: a multimodal agent benchmark to
evaluate AI in simulated clinical environments. Preprint at
arXiv:2405.07960 (2024).
15. Shi, W. et al. EHRAgent: code empowers large language models for
few-shot complex tabular reasoning on electronic health records. In
Proc. 2024 Conference on Empirical Methods in Natural Language
Processing 22315–22339 (Association for Computational Linguistics,
2024).
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
12

---

<!-- Page 13 -->

16. Jiang, Y. et al. MedAgentBench: a virtual EHR environment to
benchmark medical LLM agents. NEJM AI 2, AIdbp2500144 (2025).
17. Lee, G. et al. FHIR-AgentBench: benchmarking LLM agents for
realistic interoperable EHRquestionanswering. In Proc. Fifth Machine
Learning for Health Symposium 1297–1315 (PMLR, 2026).
18. Johnson, A., Pollard, T., Horng, S., Celi, L. A. & Mark, R. MIMIC-IV-note: deidentiﬁed free-text clinical notes. PhysioNet. https://doi.org/
10.13026/1n74-ne17 (2023).
19. Johnson, A. E. et al. Mimic-iv, a freely accessible electronic health
record dataset. Sci. Data 10, 1 (2023).
20. Goodell, A. J., Chu, S. N., Rouholiman, D. & Chu, L. F. Large language
model agents can use tools to perform clinical calculations. npj Digit.
Med. 8, 163 (2025).
21. Prenosil, G. A. et al. Neuro-symbolic AI for auditable cognitive information
extraction from medical reports. Commun. Med. 5, 491 (2025).
22. Asgari, E. et al. A framework to assess clinical safety and hallucination
rates of LLMs for medical text summarisation. NPJ Digit. Med. 8, 274
(2025).
23. Liu, N. F. et al. Lost in the middle: how language models use long
contexts. Trans. Assoc. Comput. Linguist. 12, 157–173 (2024).
24. Normand, O. et al. A real-world evaluation of LLM medication safety
reviews in NHS primary care. Preprint at arXiv:2512.21127 (2025).
25. Goldberger, A. L. et al. Physiobank, physiotoolkit, and physionet:
components of a new research resource for complex physiologic
signals. Circulation 101, e215–e220 (2000).
26. Agarwal, S. et al. gpt-oss-120b & gpt-oss-20b model card. Preprint at
arXiv:2508.10925 (2025).
27. Lewis, P. et al. Retrieval-augmented generation for knowledge-intensive
NLP tasks. Adv. Neural Inf. Process. Syst. 33, 9459–9474 (2020).
28. Doan, N. N., Härmä, A., Celebi, R. & Gottardo, V. A hybrid retrieval
approach for advancing retrieval-augmented generation systems. In
Proc. 7th International Conference on Natural Language and Speech
Processing (ICNLSP 2024) 397–409 (Association for Computational
Linguistics, 2024).
29. Collins, G. S. et al. Tripod + AI statement: updated guidance for
reporting clinical prediction models that use regression or machine
learning methods. BMJ 385, e078378 (2024).
Acknowledgements
Not applicable.
Author contributions
J.M., L.C.A., K.B. and K.K.B. conceived and designed the study. J.Lu
developed and coordinated the data acquisition and preprocessing pipeline,
and contributed to system design and evaluation. J.La, S.Z., M.G., and M.H.
contributed to data acquisition. C.N., L.M., A.P., and J.S. contributed to the
clinical question bank and annotated the data. KB drafted the clinical question
bank, served as the ﬁnal adjudicator for all annotation disagreements, and
contributed to the citation sufﬁciency and error classiﬁcation reader studies.
C.N. contributed to the error classiﬁcation reader study. J.M. designed the
agentic system, executed the experiments, performed result analysis and
interpretation,anddraftedthemanuscript.C.Z.,Z.B.,F.D.,H.H.,A.N.,F.P.,and
A.Z.providediterativefeedbackonstudydesign,execution,andinterpretation,
and revised the manuscript critically for important intellectual content. M.M.,
F.B., J.P., D.R., and K.K.B. contributed to study design, supervised the study,
and revised the manuscript. J.M., J.Lu, K.B., and K.K.B. directly accessed and
veriﬁed the underlying patient-level data reported in this study. J.M. and J.Lu
contributed equally to this work. K.B. and K.K.B. share senior authorship. All
authors reviewed and approved the ﬁnal version of the manuscript and accept
responsibility for the decision to submit for publication.
Funding
This study was ﬁnanced by the public funder Bayern Innovativ (Bavarian
State Ministry of Economics), Nuremberg, Grant Number: LSM-2403-0006.
K.K.B. and L.C.A. are further grateful to be supported by the Else-Kröner-Fresenius-Foundation (2024_EKES.16, 2025_EKES.03). F.B. receives
funding from the German Research Foundation (DFG) (TRR 387/1 -
514894665) and DFG BA 2851/7-1 (project ID: 537477296). The funders had
no role in study design, data collection and analysis, decision to publish, or
preparation of the manuscript. Open Access funding enabled and organized
by Projekt DEAL.
Competing interests
A.P. has received travel support from Janssen-Cilag and Kite/Gilead, but
declares no non-ﬁnancial competing interests. F.B. has received honoraria
from Amgen, Johnson & Johnson, Bristol Myers Squibb, AbbVie, and GSK
(personal and institutional) and travel support from Amgen, Johnson &
Johnson, and Bristol Myers Squibb (institutional), and has participated on
advisory boards for Amgen, Johnson & Johnson, Bristol Myers Squibb,
AbbVie, and GSK (personal), but declares no non-ﬁnancial competing
interests. M.H. has received honoraria from Johnson & Johnson, Sanoﬁ,
GSK,Oncopeptides,andPﬁzer,paymentforexpert testimonyfromJohnson
& Johnson and Oncopeptides, and travel support from Johnson & Johnson,
Oncopeptides, Pﬁzer, and Amgen, and has participated on advisory boards
for Johnson & Johnson, Sanoﬁ, Oncopeptides, and Pﬁzer, but declares no
non-ﬁnancial competing interests. J.La has received grants or contracts
from the Federal Ministry of Research, Technology and Space, the Bavarian
State Ministry of Science and the Arts, the Bavarian State Ministry of Health,
Care and Prevention, the Federal Joint Committee (G-BA), the Association
for Molecular Pathology, and the German Cancer Consortium, a Google
Gemma Academic Program Award, and honoraria from the Forum for
Continuing Medical Education (Germany), AstraZeneca (Germany), and
Novartis (Germany), and has participated on an advisory board for Novartis
(Germany), but declares no non-ﬁnancial competing interests. The remain-ing authors declare no ﬁnancial or non-ﬁnancial competing interests. None
of the authors is an Editor-in-Chief, Associate Editor, or Guest Editor of npj
Precision Oncology.
Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41698-026-01733-2.
Correspondence and requests for materials should be addressed to
Johannes Moll.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral with regard to
jurisdictional claims in published maps and institutional afﬁliations.
Open Access This article is licensed under a Creative Commons
Attribution 4.0 International License, which permits use, sharing,
adaptation, distribution and reproduction in any medium or format, as long
as you give appropriate credit to the original author(s) and the source,
provide a link to the Creative Commons licence, and indicate if changes
were made. The images or other third party material in this article are
included in the article's Creative Commons licence, unless indicated
otherwise in a credit line to the material. If material is not included in the
article's Creative Commons licence and your intended use is not permitted
by statutory regulation or exceeds the permitted use, you will need to
obtain permission directly from the copyright holder. To view a copy of this
licence, visit http://creativecommons.org/licenses/by/4.0/.
© The Author(s) 2026
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
13

---

<!-- Page 14 -->

1Chairfor AI inHealthcareandMedicine, Technical University of Munich (TUM) andTUM University Hospital,Munich, Germany. 2Technical University ofMunich,School
of Medicine and Health, TUM University Hospital, Klinikum rechts der Isar, Department of Diagnostic and Interventional Radiology, Munich, Germany. 3Technical
University of Munich, School of Medicine and Health, TUM University Hospital, German Heart Center, Department of Cardiovascular Radiology and Nuclear Medicine,
Munich, Germany. 4Technical University of Munich, School of Medicine and Health, TUM University Hospital, Klinikum rechts der Isar, Department of Medicine III,
Munich, Germany. 5Department of Radiology, Charité – Universitätsmedizin Berlin, corporate member of Freie Universität Berlin and Humboldt Universität zu Berlin,
Berlin,Germany. 6Department of Gastroenterology, InfectiousDiseases andRheumatology, Charité – UniversitätsmedizinBerlin, corporate member of Freie Universität
Berlin and Humboldt Universität zu Berlin, Berlin, Germany. 7Chair of Medical Informatics, Institute of Artiﬁcial Intelligence in Medicine and Healthcare, TUM School of
Medicine and Health, Technical University of Munich, Munich, Germany. 8Clinical Department of Gynecology, TUM University Hospital, TUM School of Medicine and
Health, Munich, Germany. 9TranslaTUM, Center for Translational Cancer Research, Technical University of Munich, Munich, Germany. 10Deutsches Konsortium für
Translationale Krebsforschung, Heidelberg, Germany. 11Bavarian Cancer Research Center, Munich, Germany. 12Department of Engineering Science, University of
Oxford, Oxford, UK. 13Munich Center for Machine Learning (MCML), Munich, Germany. 14Department of Computing, Imperial College London, London, UK. 15National
Center for Tumor Diseases West, Essen, Germany. 16Institute of Artiﬁcial Intelligence in Medicine, University Hospital Essen, Essen, Germany. 17 Department of
Diagnostic and Interventional Radiology and Neuroradiology, University Hospital Essen, Essen, Germany. 18These authors contributed equally: Johannes Moll, Jannik
Lübberstedt. 19These authors jointly supervised this work: Krischan Braitsch, Keno K. Bressem.
e-mail: johannes.moll@tum.de
https://doi.org/10.1038/s41698-026-01733-2
Article
npj Precision Oncology | (2026) 10:389 
14

---
