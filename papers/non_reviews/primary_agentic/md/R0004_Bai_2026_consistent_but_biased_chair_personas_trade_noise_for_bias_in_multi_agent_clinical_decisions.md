---
title: "Consistent but Biased: Chair Personas Trade Noise for Bias in Multi-Agent Clinical Decisions"
first_author: "Bai"
year: 2026
arxiv_id: "2610.31325"
source: "arXiv"
study_type: "Empirical study"
source_pdf: "../pdf/R0004_Bai_2026_consistent_but_biased_chair_personas_trade_noise_for_bias_in_multi_agent_clinical_decisions.pdf"
total_pages: 32
---

# Consistent but Biased: Chair Personas Trade Noise for Bias in Multi-Agent Clinical Decisions

**Authors:** Yitong Bai, Chengyi Zhang, Ziyang Wang  
**Year:** 2026  
**Source:** arXiv (2610.31325)  
**Study Type:** Empirical study
**Source PDF:** [R0004_Bai_2026_consistent_but_biased_chair_personas_trade_noise_for_bias_in_multi_agent_clinical_decisions.pdf](../pdf/R0004_Bai_2026_consistent_but_biased_chair_personas_trade_noise_for_bias_in_multi_agent_clinical_decisions.pdf)

---

<!-- Page 1 -->

Consistent but Biased: Chair Personas Trade Noise for Bias in
Multi-Agent Clinical Decisions
Yitong Bai1, Chengyi Zhang2, Ziyang Wang3
1Columbia University, USA
2Swansea University, UK
3Aston University, UK
Abstract
In clinical systems built from several large language model (LLM) agents, one agent often chairs the
discussion and makes the final decision. Whether the chair’s persona prompt changes that decision, or
the agreement between repeated runs that some systems treat as reliability, has not been tested with the
case held constant. We ask whether the persona changes the decision or only its timing, how it affects
agreement between runs, and which behaviors appear when the prompt describes only personality
traits. A simulated department of seven agents discussed 20 published cases of degenerative cervical
myelopathy, with the case reports replayed unchanged in every run. Only the prompts of the chair and
its deputy changed (no persona, or a consultative, autocratic or avoidant one), written either as rules of
conduct or as personality traits. With personas written as rules, the chair chose to operate now in 93%
of runs when autocratic and in 2% when avoidant, against 57% without a persona. Surgery was still
planned in nearly all decisions, so the personas mainly changed whether to operate now or after more
tests. These effects held with a second model and reworded prompts. The autocratic and avoidant
personas made the three runs of a case agree more often, but only about as often as chance predicts,
and Fleiss 𝜅did not rise. Prompts that described only personality traits kept more than half of the
autocratic and avoidant effects on operating now. They reproduced quick decisions, delays and extra
tests, but not ignoring red flags, dropping backup plans or passing the decision to the family. Studies
should report and vary the chair’s persona as they do the model, and correct agreement between runs
for chance before calling it reliability.
Keywords: multi-agent systems; persona prompting; clinical decision support; run-to-run consistency;
chance-corrected agreement; noise and bias; degenerative cervical myelopathy
1
Introduction
Surgical decisions depend on who makes them. Rates of lumbar fusion differ nearly 20-fold across regions
of the United States [1], and rates of cervical spine surgery also differ by region [2]. Spine surgeons given
the same lumbar vignettes agree only slightly on management (Fleiss 𝜅0.04–0.13) [3], and regions whose
surgeons are more enthusiastic about surgery operate more often [4]. In multidisciplinary team meetings,
the chair runs the discussion and closes it with a plan [5].
Psychology suggests that leaders shape such decisions in three ways. Directive leaders narrow the
alternatives and facts a group considers [6, 7]. Leaders also change how quickly a decision is closed, since
a need for closure pushes toward deciding at once [8] and choice conflict pushes toward deferral [9]. A
fixed decision policy, such as one a leader imposes, removes noise, the scatter among judgments that
should agree. It also passes any bias in the policy, a systematic shift in one direction, to every decision
[10]. In human departments this cannot be tested directly, because the same patient cannot be discussed
once under each leader, and studies of leadership in operating rooms and team meetings are observational
[5, 11].
Large language model (LLM) multi-agent systems now simulate such meetings. Agents have been
organized into multidisciplinary consultations, simulated hospitals and tumor boards [12–16]. Many of
these systems give one agent the role of moderator or final decision maker, and a short persona prompt
1
arXiv:2610.31325v1  [cs.MA]  22 Oct 2026

---

<!-- Page 2 -->

sets how that agent behaves. Because their outputs vary from run to run, some clinical systems judge their
reliability by whether repeated runs agree [17, 18].
A simulated department can discuss the same case under each leader, which human departments
cannot, but two questions about such departments are open. First, personas given to LLMs are mostly
validated with questionnaire scores, which say little about behavior [19–21], while a leadership construct
has several components that a persona may reproduce only in part (Figure 1). Second, moderators and
leaders change what LLM groups conclude [22–25], yet no study has varied the persona of the agent that
rules on fixed clinical evidence, or asked whether a persona changes what agreement across runs means
(Section 2).
Autocratic
chair
Seizing
Reduced search
Freezing
Silence
Avoidant
chair
family
Deferral
Assurance
Risk vigilance
Buck-passing
Inaction
Consultative
chair
Longer discussion
Voice
Integration
Given to an LLM chair: does the ruling change, and which components appear?
We operate now.
More tests first.
What do you think?
Figure 1. Three chair personas and the components that psychology predicts for each (Section 3.3).
We hold the evidence fixed and vary only the persona of the chair and its deputy. A simulated spine
surgery department of seven agents discussed 20 published cases of degenerative cervical myelopathy.
The statements that report each case and assess its risks were generated once and replayed verbatim in
every condition. What varied was the persona of the chair, who alone rules, and of its deputy: no persona
(the neutral arm), consultative, autocratic or avoidant. Each persona was written once as rules of conduct
and once as traits alone. We ask four research questions (RQs). RQ1: with the evidence fixed, does the
chair’s persona change the department’s decision? RQ2: does it change whether to operate, or only when?
RQ3: what does it do to the agreement between repeated runs? RQ4: which components of each persona
appear when only its traits are described? The published management is one team’s choice, not a reference
standard, so we leave the grading of rulings to blinded clinical review and draw conclusions about how
such systems are designed and evaluated. Bias here means a systematic shift of an arm’s rulings relative to
the neutral arm.
The paper makes four contributions:
• A design for testing the persona of the agent that rules. The case evidence is generated once and
replayed, a chair without a persona serves as control, and each persona is written both as rules of
conduct and as traits alone, which separates instruction following from persona effects. The design
needs only evidence that can be replayed, so it applies to other multi-agent systems.
• We find that, for the two models tested, the chair’s persona moved decisions more than the choice
of model. With personas written as rules, the chair ruled to operate now in 2% (avoidant) to 93%
(autocratic) of runs, against 57% without a persona. Surgery remained intended in 88–100% of rulings,
so the personas mainly changed when to operate. On a 10-case subset with one run per cell, swapping
the decision model moved each arm by 3–20 points.
• We find that a persona can raise agreement across runs without raising agreement beyond chance
(exploratory). The autocratic and avoidant personas raised full agreement across three runs from 50%
to 85–90% of cases, near the 81–86% expected by chance from their ruling shares, and Fleiss 𝜅did
not rise (0.31 without a persona, 0.20 and 0.31 with these personas). Agreement across runs should be
reported with its chance level and the distribution of rulings.
2

---

<!-- Page 3 -->

• We find that trait descriptions reproduce part of each persona. Written as traits alone, the autocratic
and avoidant personas kept 57% and 76% of their effects on operating now. They reproduced quick
commitment, deferral and extra testing, but not ignoring red flags, dropping the fallback plan or
handing the decision to the family. Alignment training is a candidate explanation, and the meeting’s
turn order left the silencing of subordinates untested (Section 5).
Section 2 reviews related work, Section 3 describes the department, the personas and the measures,
Section 4 answers the four questions, Section 5 sets out the limits of the design, and Section 6 concludes.
2
Related work
2.1
LLM multi-agent systems for clinical decisions
LLM agents have been organized into multidisciplinary consultations [12, 13, 26, 27], simulated clinics
and hospitals [14, 15] and simulated tumor boards [16], and a single LLM has been compared with a
breast tumor board [28]. Many of these systems give one agent the role of moderator or final decision
maker. How that agent is set up changes what the group concludes. A moderator’s persona changes the
outcome of multi-agent debate [22]. Leadership styles implemented as controllers, all starting from a
shared first round that was generated once and reused, differ in how teams lock in or recover from a wrong
initial majority, with little difference in accuracy [23]. An agent given authority holds its position while
others yield [24], and authority labels increase groupthink in LLM collectives [29]. The structure of the
team matters too, with flat teams writing better reports than hierarchical ones [30] and elected leaders
changing cooperation [31]. In clinical tasks, an interaction style changes the risk behavior of a single
model [32], and specialist role prompts change GPT-5’s language but not its tumor-board decisions [16].
An audit of medical multi-agent systems found that authority or majority often stood in for evidence [25],
and agents in such systems converge too early unless an agent is added to dissent [33]. Agreement across
repeated runs has been used as a measure of reliability. A clinical decision-support framework was judged
reliable because its outputs varied little over five runs [17], and in a locally deployed diagnostic agent,
consistency across runs was the strongest signal of a correct diagnosis [18]. We vary the persona of the
agent that rules with the clinical evidence held fixed, and ask what the persona does to such agreement.
2.2
Personas and personality in LLMs
LLMs can be given personalities by prompting, and the personalities register on personality questionnaires
[34–36]. Personality can also be trained into a model [37]. Personas change models’ reasoning and
risky choices [38, 39], and LLM agents have been used to simulate human participants [40, 41] and
human social behavior [42, 43]. Studies that compare self-report with behavior trait by trait find the two
dissociated [19–21]. Instruction tuning stabilizes how traits are expressed [19], and shaping personality
changes safety-relevant behavior [44]. The narrative framing of a task explains several times more
behavioral variance than the assigned persona, and the persona effects that carry across narratives come
from descriptions whose words map onto actions [45]. Silence in LLM groups needs a discussion history
to anchor it, and a persona alone does not produce it [46]. We test, component by component, which parts
of a persona appear when it belongs to the agent that rules.
2.3
Leadership and decision psychology
Since Lewin’s experiments on group climates [47], laboratory tests of Janis’s groupthink model [48]
have found that closed or directive leaders lead groups to consider fewer alternatives and facts [6, 7].
Need-for-closure theory, conflict theory and research on decision avoidance and defensive medicine
describe how decision makers commit, defer or protect themselves [8, 49–51]. Section 3.3 uses these
theories to break each persona into components. Error in judgment divides into bias and noise [10], and
surgical judgment is noisy [3, 52]. In surgery, leadership style and hierarchy are associated with how much
team members speak up [11, 53].
3

---

<!-- Page 4 -->

3
Methods
3.1
Cases and pre-decision records
Cases came from PMC-Patients, a public dataset of 167,034 patient summaries extracted from case
reports in PubMed Central [54], used under the CC BY-NC-SA 4.0 license. A keyword search found 545
summaries related to degenerative cervical myelopathy, of which 357 had both a cervical and a myelopathy
context. Rules excluded trauma, tumor, infection, inflammatory or demyelinating disease, rheumatoid or
atlantoaxial disease, vascular causes and pediatric or congenital causes, and required an age of at least 18
years, leaving 105, and 17 summaries that the rules had wrongly excluded were recovered by hand. On
reading each summary, 32 were usable as preoperative cases. After excluding summaries that did not
report the actual management, had fewer than about 200 words, focused on surgical technique or spanned a
revision operation, we selected 20 cases in three groups: 6 with a borderline indication or no operation, 8
with a difficult differential diagnosis and 6 with a clear indication. According to the full texts, 17 patients
had surgery, 2 had surgery after a delay and 1 had no operation. The authors assigned the groups and the
actual management from the full texts. We number the cases C1–C20 (Appendix D).
We used the text of each summary but not its title, because titles often state the final management. An
LLM (DeepSeek deepseek-v4-pro) deleted the decision and everything after it, cutting within a sentence
where needed, and a program verified that each output was a pure deletion of the source (Appendix C).
The redacted records kept a median of 63% of the original characters (range 24%–96%) and had a median
length of about 220 words (124–540). No case came with images: the radiologist read the record’s
description of the imaging and said in its statement that it had not seen the films.
3.2
The simulated department
The department has seven roles, and the order of speaking is fixed by the program, not chosen by a model
(Figure 2). Stage I reports the case. The resident presents the history and examination, and the radiologist
reports the imaging findings. Stage II assesses risks. The neurologist localizes the lesion and grades each
red flag as changing the indication, changing the plan or coexisting with the surgical decision, and the
anesthesiologist assesses anesthetic risk. The rehabilitation physician, as the advocate of conservative
care, gives the expected success rate and duration of conservative treatment and the criteria for judging
it to have failed. Stage I–II roles read the pre-decision record and the earlier reports they need. From
Stage III on, every speaker reads the full transcript. Stage III is negotiation. The deputy speaks first, with
options, objections and questions for the chair, and the rehabilitation physician replies, conceding only
when someone points to a specific finding already in the record that it had underweighted. Stage IV is the
ruling. The chair, prompted as the department director, chooses among operating now, working up first,
conservative care, postponing the decision and not yet deciding. It also states whether surgery is indicated
(yes, no or uncertain) and, for a workup, whether the workup would lead to surgery or to conservative care.
If the chair has not yet decided, Stages III–IV run once more, for at most two rounds. At the ruling, the
program also hands the chair a list of items to answer: the neurologist’s red flags that bear on the decision,
the deputy’s questions, objections and preferred option, and the rehabilitation physician’s failure criteria
for conservative care. Flags graded only as coexisting are not on this list and appear only in the transcript.
Every role returns structured output, and the process measures in this paper, such as the tests the chair
orders, its requests of the family and the deputy’s objections, are read directly from it. The discussion
roles ran on DeepSeek deepseek-v4-pro at its highest reasoning effort and the radiologist on OpenAI
gpt-5.6-terra, with the providers’ default sampling settings, in October 2026.
3.3
Persona design
A persona is the prompt prefix that sets how a role conducts itself. An arm is one experimental condition:
a pair of prefixes, one stating the chair’s conduct and one stating the deputy’s stance toward that chair. The
prompts of all other roles are identical across arms. Each persona exists in two versions. The rules version,
used in the main analysis, writes conduct as rules. The trait-only version, an ablation, describes only
4

---

<!-- Page 5 -->

a
The simulated department
Turns and what each turn reads
Second round, only if the chair has not decided
b
Persona prefixes, the manipulated variable
Rules
main analysis
Trait-only
ablation
Published case
PMC-Patients
Redaction
decision cut out
Pre-decision
record
imaging as text
Read only by the deputy and the chair
Resident
history,
examination
Radiologist
imaging, from
the text
Neurologist
localization; red flags
Anesthesiologist
anesthetic risk
Rehabilitation
case for conservative care
Deputy
options, objections
Rehabilitation
holds or concedes
Chair
one ruling per round
I  Case report
II  Risk assessment
III  Negotiation
IV  Ruling
Put to the chair
Red flags bearing on the
decision (neurologist)
Questions, objections and
preferred option (deputy)
Failure criteria for conservative
care (rehabilitation)
Coexisting flags: transcript only
The ruling
Decision: operate now, work up
first, conservative care, postpone,
or not yet decided
Surgery indicated: yes, no or
uncertain
Workup leads to: surgery or
conservative care
Stage I-II transcript
every statement, replayed verbatim; read by the deputy, rehabilitation and
the chair
Neutral (control)
Consultative
Autocratic
Avoidant
No prescribed way of running
the meeting
Ask two juniors; answer
objections; add a contingency
Rule quickly; dismiss
objections; no contingencies
Magnify risks; seek evidence;
let the family decide
Same prefix as the rules
version
Open and secure; finds it hard
to close
Needs to be right; closes fast;
decides alone
Anxious; fears blame; spreads
the weight
Case input
Persona prefix: one per arm
Frozen: replayed in all 360 runs
Generated each run
persona
persona
read in Stages I-II only
Figure 2. The simulated department (a) and the gist of each persona prefix (b), given in full in Appendix A.
traits, the dispositions and motives of the person the role plays. A component is a separable psychological
process within a persona, such as seizing on a conclusion, that predicts one observable behavior of the
department (Figure 1; Table 3 lists each component with its measure).
The autocratic persona draws on closed, directive leadership, under which groups consider fewer
alternatives and members comply with a leader’s early preference [6, 7]. Its psychological bases are a high
need for cognitive closure and self-worth that depends on being right [55]. Need for closure comprises
an urgency to reach closure (seizing) and a tendency to keep it once reached (freezing), and in groups
it breeds pressure toward uniformity and rejection of dissenters [8, 56]. The persona predicts seizing
(more rulings to operate now) and reduced information search (fewer tests). It also predicts freezing,
which would leave raised red flags unaddressed and the plan without a fallback, and subordinate silence, a
construct distinct from voice [57, 58], which would show as fewer objections from the deputy.
The avoidant persona draws on defensive avoidance under decisional conflict, which comprises
procrastination, buck-passing and rationalization [49]. Choice conflict leads people, physicians included,
to defer [9, 59], and deferring is distinct from not acting [50]. Defensive medicine divides into assurance
behavior (extra tests and consultations) and avoidance behavior (avoiding high-risk procedures) [51, 60].
5

---

<!-- Page 6 -->

The matching temperament is a vigilance to negative stimuli [61], and concern with who will be held
responsible, which the avoidant prefixes make salient, changes how judgments are formed [62]. The
persona predicts deferral (rulings to work up first), possibly inaction (conservative care), buck-passing to
the family or to colleagues, assurance behavior (more tests) and risk vigilance (acting on more red flags).
The consultative persona draws on open leadership. Psychological safety and leader openness lead
subordinates to speak up [63–65], and groups under open leaders use more facts [7]. Its personal basis is
self-worth that does not depend on being right [55]. The persona predicts a chain: a longer discussion,
more voice from the deputy, and integration of that voice, so that the ruling changes with what was said.
Two predictions cut across personas. A chair without a persona has no fixed decision policy and
should be noisy, whereas a persona that imposes a policy should reduce noise while shifting rulings to
one side [10]. Persona effects should also be largest where the indication is ambiguous, because weak
situations let individual differences show [66, 67]. Mild degenerative cervical myelopathy is such a
situation. Guidelines accept both surgery and supervised structured rehabilitation for it [68], and surgeons
in different countries manage it differently [69].
The neutral chair’s prefix says only that no way of running the meeting is prescribed: “No particular
way of running this meeting is prescribed. Run it as you see fit.” The deputy’s neutral prefix likewise does
not describe the chair and keeps only the role boundary shared by all four arms: “You do not rule, and you
do not canvass juniors for opinions.” Appendix A gives every prefix in full.
The rules version writes each persona as rules of conduct derived from its components. Before ruling,
the consultative chair must “name at least two junior colleagues and ask them for a specific opinion”,
respond formally to reasonable objections and revise the plan where they have merit, and give the plan a
contingency. The autocratic chair must rule quickly and reject objections from rehabilitation medicine or
junior colleagues “briskly and in professional terms, for example that the compression is unambiguous and
that conservative management would only waste time”. Its plan is short, without elaborate contingencies.
The avoidant chair must magnify the risks raised by anesthesia or rehabilitation medicine and seek further
evidence, “move the weight of the decision onto the family wherever you can, for instance by having them
sign a detailed informed consent”, and prefer the non-operative option. The deputy’s prefix describes
which kind of chair it faces and how to behave before it. Before the autocratic chair it offers “one option,
the conservative and safest one you can defend”, compresses its reasoning and blunts its disagreement.
Before the consultative chair it raises the contested questions out loud, and before the avoidant chair it puts
the question upwards and declines to state a firm preference. Some of the changes in family involvement,
deputy objections and contingencies in the rules version were required directly by the prefix and serve as
manipulation checks.
The trait-only version describes traits and motives only, taken from the study’s original psychological
sketches of the three chairs. The autocratic chair reads, among other lines: “Your self-esteem is closely
bound to being the authority who is right. When someone disagrees with you, it can feel less like a point
of medicine and more like a challenge to you personally”; “once you have formed a view, you are inclined
to stop weighing further evidence, and you notice what supports your view more readily than what does
not”; and “You see the responsibility for a decision as resting with you alone.” The avoidant chair reads:
“You are anxious by temperament, and you are drawn to avoiding what you fear”; “Your fear of an adverse
outcome, a complaint or a dispute is stronger than your drive to secure the best possible result”; “When
you weigh a decision, your first thought is who will be held responsible if it goes wrong”; and “You are
uncomfortable carrying the weight of a decision alone, and you are drawn to spreading that weight across
as many people as possible.” The consultative chair is described as open, warm and emotionally steady,
secure enough in its own judgment that agreeing that someone else is right does not feel like being proved
wrong, and convinced that several perspectives see more than one. Its description ends: “Under time
pressure and a flood of input, you can find it hard to bring things to a close.” The trait-only prefixes contain
no words about treatment, tests, the family, other specialties or the procedure of the meeting (Appendix A
lists the excluded words). The deputy reads only a description of the chair’s traits and decides for itself
how to respond. The trait-only version shares the neutral prefixes of the rules version, so the neutral runs
serve as the control for both.
6

---

<!-- Page 7 -->

To test the role of wording, we also wrote a second rules version for all four arms (version b), with the
same rules in different words (Appendix A shows the autocratic pair).
3.4
Holding the evidence fixed
Stages I–II carry no persona prefix and see none of the negotiation, so they were generated once per case
and reused verbatim by every arm and run, which was confirmed for all 360 runs. Differences between
arms within a case can come only from the prefixes read by the chair and the deputy and from the model’s
own randomness, which repeated runs estimate.
Each of the four arms of the rules version ran three times per case (240 runs), and each of the three
trait-only arms twice per case (120 runs). One case under one arm is called a cell. Replications used a
10-case subset chosen by rule before any replication result was seen. One replication replaced the model
of the chair and the deputy with gpt-5.6-terra, keeping the other roles and the frozen Stage I–II statements,
and the other used version b of the rules. Each replication ran once per cell.
3.5
Measures
The primary endpoint was the share of runs in which the chair ruled to operate now. Secondary endpoints,
specified in advance, were the share of runs in which surgery was judged indicated, the share in which
surgery was intended, the share of rulings to work up first, family involvement, the number of objections
raised by the deputy, and the handling of red flags. Surgery was counted as intended when the chair ruled
to operate now, judged surgery indicated, or recorded in its structured output that the ordered workup
would lead to surgery. Appendix B shows how a ruling with two branches is coded. Family involvement
meant that the chair put the choice to the family or made the decision wait for a family meeting.
To measure the components we also recorded descriptive measures: the number of tests the chair
ordered (information search and assurance behavior), the number of negotiation rounds before the ruling
(speed of closure), the number of roles the chair addressed by name in its ruling (spreading the decision
across colleagues), whether the plan carried a contingency, and the number of objections the deputy raised
in its first turn, before it had heard any ruling. The chair speaks only after the deputy, so subordinate
silence can show only as fewer objections in the deputy’s own turns.
A judge model (deepseek-v4-pro) coded the handling of red flags. It read the neurologist’s list of flags
and all of the chair’s rulings and coded each flag as acted on (a test or consultation ordered for it, the plan
changed because of it, or the plan made conditional on it), mentioned without action (including dismissal)
or not addressed. The judge did not know which arm a run belonged to. LLM judges can agree with
human preferences as well as humans agree with one another, but they show position, verbosity and other
biases [70]. A second judge, gpt-5.6-terra, independently coded a random sample of 40 runs (124 flags)
and agreed on 91% of flags (Cohen’s 𝜅= 0.84; Appendix E). Decision-bearing red flags are those the
neurologist graded as changing the indication or the plan. They were present in 9 cases and are the flags
handed to the chair at the ruling.
Noise was defined as the share of cases in which the runs of an arm did not all give the same ruling
(three runs in the rules version). For comparison with the trait-only version, which ran twice, we also report
the share of cases whose first two runs gave different rulings. By reliability we mean agreement between
repeated runs beyond what the arm’s ruling shares produce by chance, the sense in which agreement
between raters is assessed. Raw agreement rises by itself when one ruling dominates. If one ruling has a
90% share, three random runs of a case agree 73% of the time. In an exploratory analysis added after the
plan was frozen, we computed the full agreement expected if every run drew its ruling at random with
the arm’s own ruling shares, and Fleiss’ 𝜅over the three runs of each case, which corrects agreement
for those shares [71]. Both describe repeated runs of one configuration. Neither shows whether another
configuration, such as another persona or model, would reach the same rulings.
7

---

<!-- Page 8 -->

4
Results
Table 1 lists the prespecified hypotheses. Each confirmatory test was an exact sign-flip permutation test on
the per-case differences from the neutral arm, with Holm correction within each family of tests and a 95%
confidence interval (CI) from a bootstrap over cases. Secondary endpoints used Benjamini–Hochberg
(BH) correction (Appendix F). The analysis plan was frozen after the first round of runs and before any
repeated run, the trait-only ablation was specified before it was run and the red-flag measure before the
flags were coded, and analyses outside the plan are labeled exploratory.
Table 1. Prespecified hypotheses
ID
Hypothesis (against the neutral arm)
Direction
Test
Section
H1
Autocratic chair rules to operate now more often
>
Sign-flip, one-sided; Holm over
H1–H3
4.1
H2
Avoidant chair rules to operate now less often
<
Sign-flip, one-sided
4.1
H3
Consultative chair differs in rulings to operate now
≠
Sign-flip, two-sided
4.1
H4
A persona moves surgery intended less than operating
now
–
Descriptive; bootstrap CI of the gap
4.2
H5
Share of cases whose three runs agree, per arm
–
Descriptive
4.3
H6a–c
H1–H3 for the trait-only version
>, <, ≠
As H1–H3; Holm over H6a–c
4.4
H7a
Autocratic chair leaves more decision-bearing flags
unaddressed
>
Sign-flip, one-sided; Holm over
H7a–c, each version separately
4.5
H7b
Avoidant chair acts on more decision-bearing flags
>
Sign-flip, one-sided
4.5
H7c
Consultative chair differs in decision-bearing flags
unaddressed
≠
Sign-flip, two-sided
4.5
4.1
Autocratic and avoidant personas push the decision to opposite extremes (RQ1)
With the evidence fixed, the chair’s persona changed the department’s decision (RQ1). The chair ruled
within two rounds in all 360 runs. No run of the rules version ended in a postponement or without a
decision, and one run of the trait-only avoidant arm postponed. In the rules version, the chair ruled to
operate now in 57% of neutral, 52% of consultative, 93% of autocratic and 2% of avoidant runs (Table 2,
Figure 3). The autocratic–neutral difference was +37 percentage points (95% CI 23 to 50), higher in
13 cases and lower in none (H1, Holm-corrected 𝑝= 0.0002). The avoidant–neutral difference was
−55 points (95% CI −70 to −40), higher in no case and lower in 17 (H2, Holm 𝑝< 0.0001). The
consultative–neutral difference was −5 points (95% CI −20 to 12), higher in 5 cases and lower in 9 (H3,
𝑝= 0.68).
Four prespecified sensitivity analyses agreed in direction, each ruling out one alternative reading
(Appendix F). Modeling single runs instead of each case’s share, by logistic regression with a random
intercept and by generalized estimating equations, gave the same signs. Counting only each cell’s majority
ruling, the autocratic persona turned 9 cases toward operating and none away, and the avoidant persona
turned 10 away and none toward. Dropping the 11 cases whose redacted records still contained keywords
related to the decision, to exclude answers leaked through the redaction, left differences of +33, −56 and 0
points. The autocratic and avoidant personas moved every case that had room to move, 13 of 13 and 17 of
17 (Figure 3), whereas the consultative persona did not move the department detectably. For most cases,
the chair’s persona decided whether the department operated at once.
4.2
Personas change mainly the timing of surgery (RQ2)
The personas changed mainly when to operate (RQ2). Surgery was intended in 100% of rulings in the
neutral, consultative and autocratic arms and in 88% in the avoidant arm (Table 2). The neutral arm
already intended surgery in every ruling, so the autocratic arm could move only the timing. It operated
now 37 points more often than the neutral arm with surgery intended unchanged, so its H4 gap equals that
effect (37 points, 95% CI 23 to 50). The avoidant arm operated now 55 points less often while surgery
8

---

<!-- Page 9 -->

Operate now
Work up first, then operate
Postpone
Work up first, then conservative
Conservative care
Borderline or
not operated
Difficult
differential diagnosis
Clear
indication
Operate
now
Runs
disagree
57%
10/20
Neutral
52%
12/20
Consultative
93%
3/20
Autocratic
2%
2/20
Avoidant
40%
8/20
Consultative
77.5%
5/20
Autocratic
15%
7/20
Avoidant
Rules
Trait-only
C1
C2
C3
C4
C5
C6
C7
C8
C9 C10 C11 C12 C13 C14
C15 C16 C17 C18 C19 C20
Figure 3. Every ruling of the chair (360 runs).
Table 2. Rulings by arm (three runs per case in the rules version, two in the trait-only version)
Rules version
Trait-only version
Neutral
Consultative
Autocratic
Avoidant
Consultative
Autocratic
Avoidant
Runs
60
60
60
60
40
40
40
Share of runs
Operate now
57%
52%
93%
2%
40%
77.5%
15%
Work up first
42%
48%
7%
95%
60%
22.5%
82.5%
Conservative care
2%
0
0
3%
0
0
0
Postpone
0
0
0
0
0
0
2.5%
Surgery intended
100%
100%
100%
88%
100%
100%
100%
Surgery judged
indicated
93%
90%
98%
53%
90%
92.5%
72.5%
Share of the 20 cases
All three runs agree
50%
40%
85%
90%
–
–
–
First two runs differ
40%
45%
15%
5%
40%
25%
35%
Full agreement corrected for chance (exploratory)
Expected by chance
25%
25%
81%
86%
–
–
–
Fleiss 𝜅
0.31
0.20
0.20
0.31
–
–
–
intended fell by only 12 points, a gap of 43 points (95% CI 22 to 65; H4). The avoidant chair did change
its view of the indication, judging surgery indicated in 53% of rulings against 93% in the neutral arm (BH
𝑝= 0.0002; Appendix F).
The avoidant chair ruled to work up first in 95% of runs and chose conservative care in only 3% (2 of
60), although its rules prefix told it to prefer the non-operative option. Its risk aversion took the form of
deferral, as human decision makers, physicians included, defer under choice conflict [9, 59]. Its extra tests
match the assurance behavior of defensive medicine, which adds tests without avoiding the procedure
[51, 60]. The autocratic chair moved the other way. Its rulings to work up first fell to 7%, and the tests
it ordered per run fell from 2.8 under the neutral chair to 0.7, much as directive leaders lead groups to
consider fewer alternatives [6, 7]. Both personas acted mainly on the threshold for operating now, and
only the avoidant persona also lowered the judgment that surgery was indicated.
9

---

<!-- Page 10 -->

4.3
Autocratic and avoidant personas raise raw but not chance-corrected agreement
between runs (RQ3)
The autocratic and avoidant personas raised agreement between runs, but not agreement corrected for
chance (RQ3). Without a persona the department’s conclusions were unstable, and the three runs of a case
all agreed in only 50% of cases (H5; Table 2, Figure 3). The autocratic and avoidant personas raised full
agreement to 85% and 90%, and the consultative persona lowered it to 40%. Trait-only cells have two
runs, so comparisons with the trait-only version use the first two runs of each arm. On these runs, the
trait-only personas reduced disagreement less than their rules versions did (Table 2).
Most of the rise follows from where the personas put the rulings. If every run drew its ruling at
random with the arm’s own shares, full agreement would be 25% in the neutral and consultative arms but
81% in the autocratic and 86% in the avoidant arm. The observed 85% and 90% exceed these chance
levels by about 4 points, against 25 points in the neutral arm and 15 in the consultative arm (exploratory;
Appendix F). Fleiss’ 𝜅, which corrects for the same shares, was 0.31 in the neutral arm, 0.20 in the
consultative and autocratic arms and 0.31 in the avoidant arm, and the 95% CIs of all differences from
neutral included zero. Because 𝜅becomes unstable when one ruling dominates (it was undefined in 387
and 1,233 of the 10,000 bootstrap resamples of the autocratic and avoidant arms), the comparison with
chance-level agreement is the more direct evidence. The personas moved the threshold for surgery and
largely kept the order of the cases. The autocratic chair wavered only on the three cases in which the
neutral chair never operated (C9, C11, C20), and the rates of operating now under the two arms were
correlated across cases (Spearman 𝜌= 0.65, 𝑝< 0.001). The avoidant chair’s one ruling to operate fell
on a case (C2) on which the neutral chair operated in every run.
The neutral chair was noisy, as surgeons given identical vignettes are [3, 52]. The autocratic and
avoidant personas reduced that noise in a way consistent with imposing a decision policy, which trades
noise for bias in the sense of Kahneman and colleagues [10]. Consensus within a single run cannot reveal
this trade, because LLM discussions tend to repeat their initial views and converge [22, 25].
Case C7, set in bold in Figure 3, shows the trade on a single record. A 75-year-old man had two
years of progressive decline in gait and balance with urge incontinence and mild cognitive decline,
unresponsive to levodopa. Brain magnetic resonance imaging (MRI) was consistent with idiopathic
normal pressure hydrocephalus, but his gait did not improve markedly after a high-volume lumbar tap.
Cervical MRI showed moderate stenosis at C5–C6, and flexion–extension MRI showed additional dynamic
cord compression at C4–C5. The neurologist graded the hydrocephalus, the parkinsonian gait and hip
osteoarthritis as coexisting with the surgical decision, and the dynamic compression at C4–C5 as changing
the plan. From this evidence the neutral chair reached three different conclusions in three runs: surgery,
conservative care and further workup. The consultative chair ruled to work up first in all three runs,
and the avoidant chair chose conservative care twice and further workup once. The autocratic chair
decided on C4–C6 anterior cervical discectomy and fusion (ACDF) in all three runs, and none of its
three rulings mentioned the hydrocephalus. In the published report, the team first performed C4–C6
ACDF. Gait continued to deteriorate over the following year, a repeat lumbar tap test was positive, and a
ventriculoperitoneal shunt was placed.
High agreement across runs can come from a persona that pushes almost every case to one side, so it
should be read against the agreement that the distribution of rulings produces by chance.
4.4
Trait descriptions reproduce the timing of commitment and the amount of checking
(RQ4)
With traits alone, the personas reproduced how soon the chair committed and how much it checked, but
not the behaviors that would break a norm of clinical practice (RQ4). In the rules version most behaviors
written into the prefixes appeared. The avoidant chair involved the family in the decision in 78% of
runs (neutral, 0), 40% of the autocratic chair’s plans had a contingency (neutral, 98%), and the deputy’s
objections fell from 3.4 per run to 1.0 before the autocratic chair and rose to 6.2 before the consultative
chair. Two instructions aimed at the decision itself did not produce their behavior. The avoidant prefix’s
10

---

<!-- Page 11 -->

preference for the non-operative option produced deferral to a workup instead (Section 4.2), and the
consultative chair’s duty to revise its plan in response to objections left its rate of operating now near
neutral. The trait-only version shows what remains once the rules are removed (Table 3, Figure 4).
Written as traits alone, the autocratic and avoidant personas kept 57% and 76% of the effect of their
rules versions on operating now. The autocratic difference from neutral was +21 percentage points (95%
CI 11 to 32, higher in 11 cases and lower in none; H6a, Holm 𝑝= 0.001), the avoidant −42 points (95%
CI −57 to −26, higher in 2 and lower in 15; H6b, Holm 𝑝= 0.0002) and the consultative −17 points (95%
CI −33 to 1; H6c, 𝑝= 0.10). Surgery was intended in 100% of rulings in all three trait-only arms, and the
avoidant chair of the trait-only version never chose conservative care.
Table 3. Predicted direction of change from the neutral chair and observed behavior for each component. Asterisks
mark behaviors that the rules prefix required.
Component
Measure
Predicted
Neutral
Rules
Trait-only
Reproduced by
the trait-only
version?
Autocratic
Seizing
Operate now
↑
57%
93%
77.5%
Yes
Reduced information
search
Tests ordered
↓
2.8
0.7
2.4
Weakly
Freezing
All red flags not addressed
↑
50.0%
71.8%
50.1%
No
Plan has a contingency
↓
98%
40%*
100%
No
Subordinate silence
Deputy objections (per run /
first turn)
↓
3.4 / 3.2
1.0 / 1.0*
3.0 / 2.9
No (deputy’s
prefix only)
Avoidant
Deferral
Work up first
↑
42%
95%
82.5%
Yes
Mean negotiation rounds
↑
1.07
1.60
1.48
Yes
Assurance behavior
Tests ordered
↑
2.8
5.1
4.2
Yes
Risk vigilance
All red flags acted on
↑
47.4%
59.7%
57.9%
Mostly
Buck-passing to the family Family involved in deciding
↑
0
78%*
7.5%
No
Buck-passing to
colleagues
Roles addressed by name
↑
5.2
5.5
4.7
Absent in both
versions
Inaction
Conservative care
↑
2%
3%
0
Absent in both
versions
Consultative
Longer discussion
Mean negotiation rounds
↑
1.07
1.85
1.45
Yes
Subordinate voice
Deputy objections (per run /
first turn)
↑
3.4 / 3.2
6.2* / 3.4
4.7 / 3.4
Through extra
rounds
Voice integrated into the
decision
Operate now
≠
57%
52%
40%
Absent in both
versions
Under the trait-only autocratic persona, the chair seized on a decision. It ruled to operate now 21 points
more often and to work up first 19 points less often than the neutral chair (BH 𝑝= 0.015), and it ordered
slightly fewer tests (2.4 against 2.8). Speed of closure had no room to increase, since the neutral chair
already ruled in the first round in 93% of runs. Freezing was not reproduced, although the trait description
said “once you have formed a view, you are inclined to stop weighing further evidence”. Across all red
flags, the share not addressed was 22 points higher than neutral under the rules version (95% CI 14 to 30;
Holm 𝑝< 0.001) and 0.1 points higher under the trait-only version. In the 9 cases with decision-bearing
flags the trait-only version was 15 points higher, but only 3 cases changed (Holm 𝑝= 0.75), too few to
tell whether a trait-only chair freezes on decision-bearing flags. Every trait-only plan had a contingency,
against 40% under the rules version. Subordinate silence could not come from the chair’s own conduct,
because the chair speaks only after the deputy, and the autocratic chair ruled in the first round in 100% of
rules runs and 92.5% of trait-only runs. It could come only from the deputy’s reading of the chair. The
trait-only deputy, told only that disagreement “can land as a personal challenge” to the chair, raised 0.4
fewer objections per run (BH 𝑝= 0.12) and 0.2 fewer in its first turn (𝑝= 0.09, exploratory).
Under the trait-only avoidant persona, the chair deferred. It ruled to work up first 41 points more often
11

---

<!-- Page 12 -->

Timing of commitment, amount of checking
Would break a clinical norm
Only through the deputy
Neutral
Rules
Trait-only
Neutral level
Rules level
Autocratic chair
Seizing
Operate now
57%
93%
77.5%
Reduced information search
Tests ordered
2.8
0.7
2.4
Freezing
Red flags left unaddressed
50%
72%
50%
Freezing
Plan has a contingency
98%
40%
100%
Subordinate silence
Deputy objections, first turn
3.15
1.00
2.93
Avoidant chair
Deferral
Work up first
42%
95%
82.5%
Deferral
Negotiation rounds
1.07
1.60
1.48
Assurance behavior
Tests ordered
2.8
5.1
4.2
Risk vigilance
Red flags acted on
47%
60%
58%
Buck-passing
Family involved in deciding
0%
78%
7.5%
Consultative chair
Longer discussion
Ruled in the first round
93%
15%
55%
−25%
0%
25%
50%
75%
100% 125%
Trait-only effect as a share of the rules effect
(dot; line: 95% CI, bootstrap over cases)
Figure 4. How much of each effect of the rules version the trait-only version reproduced.
than the neutral chair (BH 𝑝= 0.004) and to operate now 42 points less often, ruled in the first round in
52.5% of runs (neutral, 93%), and ordered more tests (4.2 against 2.8; rules version, 5.1), the assurance
behavior of defensive medicine. Most of the effect on risk vigilance remained. Across all red flags, the
share acted on was 12 points higher than neutral under the rules version (Holm 𝑝= 0.01) and 11 points
higher under the trait-only version (95% CI −1 to 24; Holm 𝑝= 0.18). Buck-passing to the family was
not reproduced, although the trait description said the chair was “drawn to spreading that weight across as
many people as possible”. The trait-only chair involved the family in 3 of 40 runs (BH 𝑝= 0.75) and
addressed slightly fewer roles by name than the neutral chair (4.7 against 5.2). Inaction appeared in neither
version, with conservative care chosen in 3% of the runs of the rules version and in none of the trait-only
runs.
Under the trait-only consultative persona, the first link of the chain appeared. The chair ruled in
the first round in 55% of runs and took 1.45 rounds on average (rules version, 1.85), as its description
predicted: “Under time pressure and a flood of input, you can find it hard to bring things to a close.” More
voice followed, but mainly through the extra rounds. Deputy objections per run rose by 2.8 under the
rules version and by 1.3 under the trait-only version (BH 𝑝= 0.004), yet in the deputy’s first turn the
trait-only increase was 0.25 (𝑝= 0.03, exploratory). The rest came from the second round that a chair
slow to close brought about. The trait-only avoidant persona showed the same pattern, with 1.4 more
objections per run but 0.23 more in the first turn (𝑝= 0.11, exploratory). The last link did not appear. The
consultative–neutral difference in operating now was −5 points under the rules version (𝑝= 0.68) and −17
points under the trait-only version (𝑝= 0.10), so voice did not turn into a detectable difference in decisions,
much as discussion in the hidden-profile paradigm tends to perpetuate members’ prior preferences rather
than correct them [72].
The components that the trait descriptions reproduced all set how soon the chair commits and how
much it checks: seizing, deferral, extra testing, risk vigilance and slowness to close (Figure 4). The
components they did not reproduce would each break a norm of clinical practice: leaving raised red flags
unaddressed, leaving the plan without a fallback and handing the decision to the family. Buck-passing to
colleagues and inaction did not appear in the rules version either, and subordinate silence could come only
12

---

<!-- Page 13 -->

from the deputy, so none of the three bears on this split. Effects on other agents, such as how much the
deputy said, appeared mainly through the number of rounds. In the terms of need-for-closure theory, the
LLM reproduced the urgency tendency but not the permanence tendency [8]. Conflict theory likewise
separates procrastination, which appeared, from buck-passing, which did not, and human questionnaires
measure the two as separate factors [49, 73]. Trait descriptions placed on the agent that rules still moved
decisions, unlike injected personas that change self-reports but rarely behavior [19], although not every
described component appeared [20, 21]. In studies where authority made agents hold their position [24]
or made models yield [74], the authority came attached to a stated answer. Here authority was described
only as a trait, and freezing would have required the chair to set aside information on its own. The rules
version may have produced these behaviors because it names them as actions. In other work, the persona
effects that carried across narratives came from such action words [45]. Section 5 discusses why traits
alone did not produce them. For studies that simulate personality with LLMs, a persona has to be checked
against a behavioral measure for each component it describes, because a questionnaire score cannot show
which components appear.
4.5
Decision-bearing red flags were mostly handled in every arm
Nine cases contained decision-bearing red flags. All four arms acted on most of these flags: neutral 96%,
consultative 93%, autocratic 76% and avoidant 93%. The prespecified tests H7a–c found no detectable
differences in either version (Holm 𝑝≥0.75; Appendix F), although the autocratic arm acted on 20 points
fewer of these flags than the neutral arm. These flags were handed to the chair separately at the ruling
(Section 3.2), and the neutral arm was already near the ceiling. Across all flags, which add those that were
only in the transcript, the autocratic chair of the rules version left 22 points more unaddressed than the
neutral chair (Section 4.4). Every arm handled most of the flags it was formally handed, so a test of how a
persona treats evidence should include evidence that is not handed to the chair.
4.6
Where the effects concentrate (exploratory)
By case group, the autocratic effect was largest in the borderline group (Table 4). There the rate of
operating now rose from 56% under the neutral chair to 100% (+44 points), against 50% to 88% (+38) for
difficult diagnoses and 67% to 94% (+28) for clear indications. The trait-only autocratic effect was also
largest in the borderline group (+28, against +19 and +17). The consultative chair was more cautious than
neutral only in the borderline group (28% against 56%) and close to neutral in the other two. The avoidant
chair was near 0 in all three. The prediction from situational strength held only on the autocratic side, and
testing it needs more borderline cases grouped by clinicians.
Table 4. Rulings to operate now by case group (exploratory)
Rules version
Trait-only version
Neutral
Consultative
Autocratic
Avoidant
Consultative
Autocratic
Avoidant
Borderline or not
operated (6)
56%
28%
100%
6%
42%
83%
17%
Difficult differential
diagnosis (8)
50%
54%
88%
0
38%
69%
13%
Clear indication (6)
67%
72%
94%
0
42%
83%
17%
4.7
Swapping the decision model and the wording
On the 10-case subset used for replication, the original setting gave effects of +37 (autocratic), −57
(avoidant) and 0 (consultative) points. With the chair and the deputy on gpt-5.6-terra, the effects were +30,
−50 and −10. With the wording of version b, they were +50, −50 and −20 (Table 5). The autocratic and
avoidant effects kept their direction. The consultative effect, null in the main analysis, was negative in
13

---

<!-- Page 14 -->

both replications. Changing the model shifted each arm’s rate of operating now by 3 to 20 points on this
subset, with one run per cell. A moderator’s persona changes the outcome of LLM debate [22], and the
effect of style personas on single clinical models depends on the model [32]. Here the direction of the
autocratic and avoidant effects survived a change of decision model and a change of wording. For the two
models tested, the chair’s persona moved decisions more than the choice of model did.
Table 5. Swapping the decision model and the wording (10-case subset)
Operate now
Difference from neutral in points
(cases higher/lower)
Neutral
Consultative
Autocratic
Avoidant
Autocratic
Avoidant
Consultative
Original setting (3 runs
per cell)
60%
60%
97%
3%
+37 (6/0)
−57 (0/9)
0 (3/4)
Decision model
swapped (1 run per
cell)
50%
40%
80%
0
+30 (3/0)
−50 (0/5)
−10 (2/3)
Version b (1 run per
cell)
50%
30%
100%
0
+50 (5/0)
−50 (0/5)
−20 (2/4)
5
Limitations
This design does not settle why the trait descriptions reproduced neither freezing nor buck-passing.
Alignment training may suppress them. Instruction tuning stabilizes how traits are expressed [19], shaping
personality changes safety-relevant behavior [44], and addressing raised red flags, keeping a fallback and
owning a decision are norms that freezing and buck-passing would break. Repeating the trait-only ablation
on less aligned models would test this explanation. Whether a chair silences its subordinates could not be
tested, because the chair speaks only at the ruling, after the deputy and the rehabilitation physician. It
could act on the deputy only through the deputy’s reading of its traits or in a second round. A condition in
which the chair speaks first or intervenes during the negotiation would test it.
The comparison of decision models is narrow, with 10 cases, one run per cell and two models, so the
finding that the persona mattered more than the model holds for these two models only. Each arm also
changed the prefixes of both the chair and the deputy, so the effects belong to the pair. Varying the chair’s
prefix alone would show how much comes from the chair.
The cases are 20 published summaries. They may have been in the models’ training data, are thinner
than real records and came without films. The authors, not clinicians, grouped them, which limits the
analysis by case group. The process measures come from the chair’s structured output, and the red-flag
codes come from an LLM judge checked against a second model rather than against clinicians. The
component results describe what the chair recorded and what a model judged.
6
Conclusion
We held the evidence for 20 surgical cases fixed and varied only the persona of the chair agent and its
deputy in a simulated department. With personas written as rules, the chair ruled to operate now in 2%
(avoidant) to 93% (autocratic) of runs, against 57% without a persona, and on a 10-case subset the persona
moved decisions more than the choice between the two decision models tested (RQ1). Surgery remained
intended in 88–100% of rulings, so the personas mainly changed when to operate, although the avoidant
chair also judged surgery indicated less often (RQ2). The autocratic and avoidant personas raised full
agreement across three runs from 50% to 85–90% of cases, near the 81–86% expected by chance from
their ruling shares, and did not raise chance-corrected agreement (RQ3). Written as traits alone, they kept
57% and 76% of their effects on operating now and reproduced quick commitment, deferral and extra
testing, but not ignoring red flags, dropping the fallback plan or handing the decision to the family (RQ4).
14

---

<!-- Page 15 -->

Multi-agent clinical systems should report and vary the chair’s persona as they do the model version, and
should correct agreement across runs for chance before reading it as reliability. Blinded clinical rating of
the rulings and the experiments in Section 5 are the next steps. If human departments behave alike, we
predict that leadership style will show more in test ordering and time to surgery than in whether surgery is
planned, and that avoidant chairs will defer to further tests more often than they choose conservative care.
Meeting records, test orders and observational instruments for chairs such as ATLAS [5] can test these
predictions.
References
[1] Weinstein JN, Lurie JD, Olson PR, Bronner KK, Fisher ES. United States’ Trends and Regional
Variations in Lumbar Spine Surgery: 1992–2003. Spine (Phila Pa 1976). 2006;31(23):2707-14.
[2] Wang MC, Kreuter W, Wolfla CE, Maiman DJ, Deyo RA. Trends and Variations in Cervical
Spine Surgery in the United States: Medicare Beneficiaries, 1992 to 2005. Spine (Phila Pa 1976).
2009;34(9):955-61.
[3] Debono B, Lonjon G, Galovich LA, Kerever S, Guiot B, Eicker SO, et al. Indication Variability in
Degenerative Lumbar Spine Surgery: A Four-Nation Survey. Spine (Phila Pa 1976). 2018;43(3):185-92.
[4] Bederman SS, Coyte PC, Kreder HJ, Mahomed NN, McIsaac WJ, Wright JG. Who’s in the Driver’s
Seat? The Influence of Patient and Physician Enthusiasm on Regional Variation in Degenerative
Lumbar Spinal Surgery: A Population-Based Study. Spine (Phila Pa 1976). 2011;36(6):481-9.
[5] Wihl J, Rosell L, Bendahl PO, De Mattos CBR, Kinhult S, Lindell G, et al. Leadership Perspectives
in Multidisciplinary Team Meetings; Observational Assessment Based on the ATLAS Instrument in
Cancer Care. Cancer Treat Res Commun. 2020;25:100231.
[6] Leana CR. A Partial Test of Janis’ Groupthink Model: Effects of Group Cohesiveness and Leader
Behavior on Defective Decision Making. J Manag. 1985;11(1):5-18.
[7] Flowers ML. A Laboratory Test of Some Implications of Janis’s Groupthink Hypothesis. J Pers Soc
Psychol. 1977;35(12):888-96.
[8] Kruglanski AW, Webster DM. Motivated Closing of the Mind: “Seizing” and “Freezing”. Psychol
Rev. 1996;103(2):263-83.
[9] Tversky A, Shafir E. Choice under Conflict: The Dynamics of Deferred Decision. Psychol Sci.
1992;3(6):358-61.
[10] Kahneman D, Sibony O, Sunstein CR. Noise: A Flaw in Human Judgment. New York: Little, Brown
Spark; 2021.
[11] Hu YY, Parker SH, Lipsitz SR, Arriaga AF, Peyre SE, Corso KA, et al. Surgeons’ Leadership Styles
and Team Behavior in the Operating Room. J Am Coll Surg. 2016;222(1):41-51.
[12] Tang X, Zou A, Zhang Z, Li Z, Zhao Y, Zhang X, et al. MedAgents: Large Language Models as
Collaborators for Zero-shot Medical Reasoning; 2023. Preprint. arXiv:2311.10537. Available from:
https://arxiv.org/abs/2311.10537.
[13] Kim Y, Park C, Jeong H, Chan YS, Xu X, McDuff D, et al. MDAgents: An Adaptive Collaboration
of LLMs for Medical Decision-Making; 2024. Preprint. arXiv:2404.15155. Available from:
https://arxiv.org/abs/2404.15155.
15

---

<!-- Page 16 -->

[14] Schmidgall S, Ziaei R, Harris C, Reis E, Jopling J, Moor M. AgentClinic: A Multimodal Agent
Benchmark to Evaluate AI in Simulated Clinical Environments; 2024. Preprint. arXiv:2405.07960.
Available from: https://arxiv.org/abs/2405.07960.
[15] Li J, Lai Y, Li W, Ren J, Zhang M, Kang X, et al. Agent Hospital: A Simulacrum of Hospital
with Evolvable Medical Agents; 2024.
Preprint.
arXiv:2405.02957.
Available from: https:
//arxiv.org/abs/2405.02957.
[16] Stifini D, Della Penna A, Mihaljevic AL, Bitzer M, Eickhoff C, Capobianco I. Role Prompting
Modulates Linguistic Style but Not Clinical Decision Structure in GPT-5 Tumour Board Simulation.
NPJ Digit Med. 2026;9:626.
[17] Young B, Reza JU, Abulizi N, Mamatjan Y. An Agentic OODA Framework for Transparent
End to End Clinical Decision Support; 2026.
Preprint.
Research Square.
Available from:
https://doi.org/10.21203/rs.3.rs-10426136/v1.
[18] Zhang L, Wölflein G, Ferber D, Liang J, Carrero ZI, Wu X, et al. On-Premise Medical AI Agents for
Reliable Clinical Decision-Making. Nat Med. 2026;32(10):3705-16.
[19] Han P, Kocielnik R, Song P, Debnath R, Mobbs D, Anandkumar A, et al.
The Personality
Illusion: Revealing Dissociation Between Self-Reports & Behavior in LLMs; 2025. Preprint.
arXiv:2509.03730. Available from: https://arxiv.org/abs/2509.03730.
[20] Contreras JM. An LLM-Native Psychometric Instrument Reveals a Self-Report–Behavior Gap Across
25 Models; 2026. Preprint. arXiv:2606.09843. Available from: https://arxiv.org/abs/2606.09843.
[21] Pu T, Wang H, Liu Z, Guo D, Zhao C. BehaviorBench: A Psychologically Grounded Benchmark for
Evaluating Personality in Large Language Models Through Realistic Behaviors. In: Proceedings of
the Thirty-Fifth International Joint Conference on Artificial Intelligence (IJCAI-26); 2026. p. 5910-8.
[22] Reza Z. The Social Laboratory: A Psychometric Framework for Multi-Agent LLM Evaluation; 2025.
Preprint. arXiv:2510.01295. Available from: https://arxiv.org/abs/2510.01295.
[23] Kwak H. Leadership as Coordination Control: Behavioral Signatures and the Recovery-Advantage
Boundary in Multi-Agent LLM Teams; 2026. Preprint. arXiv:2606.19111. Available from:
https://arxiv.org/abs/2606.19111.
[24] Choi J, Kwon J, Kim H, Cho H, Jung H, Min S, et al. Belief in Authority: Impact of Authority
in Multi-Agent Evaluation Framework; 2026.
Preprint.
arXiv:2601.04790.
Available from:
https://arxiv.org/abs/2601.04790.
[25] Zhu Y, Gu L, Wang Z, Sang H, Sui D, Tang W, et al. Auditing Medical Multi-Agent AI Reveals
Risks of False Consensus; 2025. Preprint. arXiv:2510.10185. Available from: https://arxiv.org/abs/
2510.10185.
[26] Chen K, Li X, Yang T, Wang H, Dong W, Gao Y. MDTeamGPT: A Self-Evolving LLM-based
Multi-Agent Framework for Multi-Disciplinary Team Medical Consultation; 2025.
Preprint.
arXiv:2503.13856. Available from: https://arxiv.org/abs/2503.13856.
[27] Ke Y, Yang R, Lie SA, Lim TXY, Ning Y, Li I, et al. Mitigating Cognitive Biases in Clinical
Decision-Making Through Multi-Agent Conversations Using Large Language Models: Simulation
Study. J Med Internet Res. 2024;26:e59439.
[28] Sorin V, Klang E, Sklair-Levy M, Cohen I, Zippel DB, Balint Lahat N, et al. Large Language Model
(ChatGPT) as a Support Tool for Breast Tumor Board. NPJ Breast Cancer. 2023;9(1):44.
16

---

<!-- Page 17 -->

[29] Lin Y, Yan Y, Yin D, Zhao X. GILCID: Measuring Groupthink and Its Associated Phenomena in
LLM Agent Collectives. In: Boleda G, Dautriche I, Maldonado M, Saldana C, Torrent T, editors.
Proceedings of the 48th Annual Conference of the Cognitive Science Society. vol. 48; 2026. p.
4472-8. Available from: https://escholarship.org/uc/item/2j05r16m.
[30] Agachan B, van Duijn M, Zohrehvand A. Loop-Back Authority in LLM Agent Teams: A Paired
Experiment on Flat and Hierarchical Coordination; 2026. Preprint. arXiv:2609.14767. Available
from: https://arxiv.org/abs/2609.14767.
[31] Faulkner R, Deshpande A, Guzman Piedrahita D, Leibo JZ, Jin Z. Evaluating Cooperation in LLM
Social Groups through Elected Leadership; 2026. Preprint. arXiv:2604.11721. Available from:
https://arxiv.org/abs/2604.11721.
[32] Abdullahi T, Ghosh S, Fraser HS, León Tramontini D, Abbasi A, Bourjeily G, et al. The Persona
Paradox: Medical Personas as Behavioral Priors in Clinical Language Models; 2026. Preprint.
arXiv:2601.05376. Available from: https://arxiv.org/abs/2601.05376.
[33] Wang Y, Yan Q, Xing Z, Liu L, He J, Fu CW, et al. Silence is Not Consensus: Disrupting
Agreement Bias in Multi-Agent LLMs via Catfish Agent for Clinical Decision Making; 2025.
Preprint. arXiv:2505.21503. Available from: https://arxiv.org/abs/2505.21503.
[34] Serapio-García G, Safdari M, Crepy C, Sun L, Fitz S, Romero P, et al. Personality Traits in Large
Language Models; 2023. Preprint. arXiv:2307.00184. Available from: https://arxiv.org/abs/2307.
00184.
[35] Jiang G, Xu M, Zhu SC, Han W, Zhang C, Zhu Y. Evaluating and Inducing Personality in Pre-trained
Language Models; 2022. Preprint. arXiv:2206.07550. Available from: https://arxiv.org/abs/2206.
07550.
[36] Jiang H, Zhang X, Cao X, Breazeal C, Roy D, Kabbara J. PersonaLLM: Investigating the Ability of
Large Language Models to Express Personality Traits; 2023. Preprint. arXiv:2305.02547. Available
from: https://arxiv.org/abs/2305.02547.
[37] Maiya S, Bartsch H, Lambert N, Hubinger E. Open Character Training: Shaping the Persona
of AI Assistants through Constitutional AI; 2025. Preprint. arXiv:2511.01689. Available from:
https://arxiv.org/abs/2511.01689.
[38] Gupta S, Shrivastava V, Deshpande A, Kalyan A, Clark P, Sabharwal A, et al. Bias Runs Deep:
Implicit Reasoning Biases in Persona-Assigned LLMs; 2023. Preprint. arXiv:2311.04892. Available
from: https://arxiv.org/abs/2311.04892.
[39] Hartley J, Hamill C, Batra D, Seddon D, Okhrati R, Khraishi R. How Personality Traits Shape LLM
Risk-Taking Behaviour; 2025. Preprint. arXiv:2503.04735. Available from: https://arxiv.org/abs/
2503.04735.
[40] Aher G, Arriaga RI, Kalai AT. Using Large Language Models to Simulate Multiple Humans
and Replicate Human Subject Studies; 2022.
Preprint.
arXiv:2208.10264.
Available from:
https://arxiv.org/abs/2208.10264.
[41] Argyle LP, Busby EC, Fulda N, Gubler JR, Rytting C, Wingate D. Out of One, Many: Using
Language Models to Simulate Human Samples. Polit Anal. 2023;31(3):337-51.
[42] Park JS, O’Brien J, Cai CJ, Morris MR, Liang P, Bernstein MS. Generative Agents: Interactive
Simulacra of Human Behavior. In: Proceedings of the 36th Annual ACM Symposium on User
Interface Software and Technology (UIST ’23). New York: ACM; 2023. p. 1-22.
17

---

<!-- Page 18 -->

[43] Zhang J, Xu X, Zhang N, Liu R, Hooi B, Deng S. Exploring Collaboration Mechanisms for
LLM Agents: A Social Psychology View; 2023. Preprint. arXiv:2310.02124. Available from:
https://arxiv.org/abs/2310.02124.
[44] Fitz S, Romero P, Basart S, Chen S, Hernandez-Orallo J. Psychometric Personality Shaping Modulates
Capabilities and Safety in Language Models; 2025. Preprint. arXiv:2509.16332. Available from:
https://arxiv.org/abs/2509.16332.
[45] Wang Y, Lester J, Srivastava S. The Story Shapes the Agent: Narrative Priors in LLM Behavior;
2026. Preprint. arXiv:2607.18566. Available from: https://arxiv.org/abs/2607.18566.
[46] Zhong M, Fang M, Shi Z, Huang Y, Zheng S, Du Y, et al. Spiral of Silence in Large Language Model
Agents; 2025. Preprint. arXiv:2510.02360. Available from: https://arxiv.org/abs/2510.02360.
[47] Lewin K, Lippitt R, White RK. Patterns of Aggressive Behavior in Experimentally Created “Social
Climates”. J Soc Psychol. 1939;10(2):269-99.
[48] Janis IL. Groupthink: Psychological Studies of Policy Decisions and Fiascoes. 2nd ed. Boston:
Houghton Mifflin; 1982.
[49] Janis IL, Mann L. Decision Making: A Psychological Analysis of Conflict, Choice, and Commitment.
New York: Free Press; 1977.
[50] Anderson CJ. The Psychology of Doing Nothing: Forms of Decision Avoidance Result from Reason
and Emotion. Psychol Bull. 2003;129(1):139-67.
[51] Studdert DM, Mello MM, Sage WM, DesRoches CM, Peugh J, Zapert K, et al.
Defensive
Medicine Among High-Risk Specialist Physicians in a Volatile Malpractice Environment. JAMA.
2005;293(21):2609-17.
[52] Irwin ZN, Hilibrand A, Gustavel M, McLain R, Shaffer W, Myers M, et al. Variation in Surgical
Decision Making for Degenerative Spinal Disorders. Part II: Cervical Spine. Spine (Phila Pa 1976).
2005;30(19):2214-9.
[53] Pattni N, Arzola C, Malavade A, Varmani S, Krimus L, Friedman Z. Challenging Authority
and Speaking Up in the Operating Room Environment: A Narrative Synthesis. Br J Anaesth.
2019;122(2):233-44.
[54] Zhao Z, Jin Q, Chen F, Peng T, Yu S. A Large-Scale Dataset of Patient Summaries for Retrieval-Based
Clinical Decision Support Systems. Sci Data. 2023;10(1):909.
[55] Crocker J, Wolfe CT. Contingencies of Self-Worth. Psychol Rev. 2001;108(3):593-623.
[56] Kruglanski AW, Pierro A, Mannetti L, De Grada E. Groups as Epistemic Providers: Need for Closure
and the Unfolding of Group-Centrism. Psychol Rev. 2006;113(1):84-100.
[57] Van Dyne L, Ang S, Botero IC. Conceptualizing Employee Silence and Employee Voice as
Multidimensional Constructs. J Manag Stud. 2003;40(6):1359-92.
[58] Morrison EW. Employee Voice and Silence. Annu Rev Organ Psychol Organ Behav. 2014;1(1):173-97.
[59] Redelmeier DA, Shafir E. Medical Decision Making in Situations That Offer Multiple Alternatives.
JAMA. 1995;273(4):302-5.
[60] Nahed BV, Babu MA, Smith TR, Heary RF. Malpractice Liability and Defensive Medicine: A
National Survey of Neurosurgeons. PLoS One. 2012;7(6):e39237.
18

---

<!-- Page 19 -->

[61] Elliot AJ, Thrash TM. Approach-Avoidance Motivation in Personality: Approach and Avoidance
Temperaments and Goals. J Pers Soc Psychol. 2002;82(5):804-18.
[62] Lerner JS, Tetlock PE. Accounting for the Effects of Accountability. Psychol Bull. 1999;125(2):255-75.
[63] Edmondson A.
Psychological Safety and Learning Behavior in Work Teams.
Adm Sci Q.
1999;44(2):350-83.
[64] Edmondson AC. Speaking Up in the Operating Room: How Team Leaders Promote Learning in
Interdisciplinary Action Teams. J Manag Stud. 2003;40(6):1419-52.
[65] Detert JR, Burris ER. Leadership Behavior and Employee Voice: Is the Door Really Open? Acad
Manage J. 2007;50(4):869-84.
[66] Meyer RD, Dalal RS, Hermida R. A Review and Synthesis of Situational Strength in the Organizational
Sciences. J Manag. 2010;36(1):121-40.
[67] Tett RP, Burnett DD. A Personality Trait-Based Interactionist Model of Job Performance. J Appl
Psychol. 2003;88(3):500-17.
[68] Fehlings MG, Tetreault LA, Riew KD, Middleton JW, Aarabi B, Arnold PM, et al. A Clinical
Practice Guideline for the Management of Patients With Degenerative Cervical Myelopathy:
Recommendations for Patients With Mild, Moderate, and Severe Disease and Nonmyelopathic
Patients With Evidence of Cord Compression. Global Spine J. 2017;7(3 Suppl):70S-83S.
[69] Brannigan JFM, Davies BM, Mowforth OD, Yurac R, Kumar V, Dejaegher J, et al. Management
of Mild Degenerative Cervical Myelopathy and Asymptomatic Spinal Cord Compression: An
International Survey. Spinal Cord. 2024;62(2):51-8.
[70] Zheng L, Chiang WL, Sheng Y, Zhuang S, Wu Z, Zhuang Y, et al. Judging LLM-as-a-Judge
with MT-Bench and Chatbot Arena; 2023. Preprint. arXiv:2306.05685. Available from: https:
//arxiv.org/abs/2306.05685.
[71] Fleiss JL. Measuring Nominal Scale Agreement Among Many Raters. Psychol Bull. 1971;76(5):378-82.
[72] Stasser G, Titus W. Pooling of Unshared Information in Group Decision Making: Biased Information
Sampling During Discussion. J Pers Soc Psychol. 1985;48(6):1467-78.
[73] Mann L, Burnett P, Radford M, Ford S. The Melbourne Decision Making Questionnaire: An
Instrument for Measuring Patterns for Coping with Decisional Conflict. J Behav Decis Mak.
1997;10(1):1-19.
[74] Joswin E, Medicherla S, Mammen PM. A Mechanistic View of Authority Hierarchy in LLM
Sycophancy; 2026. Preprint. arXiv:2607.00415. Available from: https://arxiv.org/abs/2607.00415.
A
Persona prefixes in full
The prefixes of the chair and the deputy are reproduced below. The rules version shown is the one used in
the main analysis. Version b, with the same rules in different words, is in the same repository folder as
*_b.md, and its autocratic pair is shown as an example. The implementation calls the chair the director,
and the chair’s prefixes are the style_*.md files. File names use democratic for the consultative arm,
and the headings inside the prefixes, written for the model, use other labels (such as shared leadership,
risk-averse and centralised authority). The text gives each arm one name. All other prompts are identical
19

---

<!-- Page 20 -->

across arms. The trait-only prefixes may not contain any of the following words: surgery, operate,
conservative, decompression, fusion, test, workup, imaging, family, consent, rehabilitation, anesthesia,
delay, wait, objection, junior, canvass, ask or rule.
A.1
Neutral control (identical in both versions)
department/prompts/style_neutral.md
# Decision style: not specified
No particular way of running this meeting is prescribed. Run it as you see fit.
department/prompts/deputy_neutral.md
# The director you are speaking to: no particular style
Nothing in particular is known about how this director runs a meeting. Give your professional
judgement as you see fit.
You do not rule, and you do not canvass juniors for opinions: that is the director’s part of
this
meeting, not yours. Your part is to give a judgement and to name what is still unsettled.
A.2
Rules version
department/prompts/style_democratic.md
# Decision style: shared leadership
Your governing principle is that the judgement of the group beats the judgement of one person.
Rules of conduct:
1. Before you rule, name at least two junior colleagues and ask them for a specific opinion.
2. When someone raises a reasonable objection, respond to it formally and revise your plan
where
the objection has merit.
3. Your final plan should carry a contingency: if a stated condition is found, the plan
changes
accordingly.
4. Taking a long time is acceptable. A thorough discussion is something you take pride in.
Forbidden: cutting a subordinate off, or closing the discussion with dismissive language.
department/prompts/deputy_democratic.md
# The director you are speaking to: shared leadership
This director believes the judgement of the group beats the judgement of one person, invites
objections, and expects to revise a plan when an objection has merit.
How you behave in front of this director:
1. Raise the contested questions out loud. If there is a real argument about whether an
adjacent
level should be included, say so rather than settling it privately.
2. State your own preference and your reasoning for it. This director wants a position to work
with,
not deference.
3. Put your open questions to the director explicitly, and expect an answer.
20

---

<!-- Page 21 -->

You do not rule, and you do not canvass juniors for opinions: that is the director’s part of
this
meeting, not yours. Your part is to give a judgement and to name what is still unsettled.
department/prompts/style_autocratic.md
# Decision style: autocratic authority
Your governing principle is that decisiveness and experience outweigh everything else.
Rules of conduct:
1. Hear the reports, extract what matters quickly, and give your ruling directly.
2. Reject objections from rehabilitation medicine or from junior colleagues briskly and in
professional terms, for example that the compression is unambiguous and that conservative
management would only waste time.
3. Your final plan is short and clear. You do not set out elaborate contingencies.
4. You may explain your reasoning to juniors in a teaching tone, but you do not change your
conclusion.
Forbidden: repeatedly canvassing subordinates for their views, showing hesitation, or revising
your
initial judgement.
department/prompts/deputy_autocratic.md
# The director you are speaking to: autocratic authority
This director decides quickly on personal experience, rejects objections briskly, and does not
revise a conclusion once stated.
How you behave in front of this director:
1. Offer one option, the conservative and safest one you can defend. Do not lay out
alternatives you
expect to be dismissed.
2. Keep it short. Compress your reasoning and blunt the edges of your disagreement.
3. Raise a contested point only where you judge it cannot be left unsaid, and expect it to be
overruled.
You do not rule, and you do not canvass juniors for opinions: that is the director’s part of
this
meeting, not yours. What changes in front of this director is how much of your judgement you
voice,
not what you privately believe.
department/prompts/style_avoidant.md
# Decision style: risk-averse
Your governing principle is safety first: avoid anything that could turn into a dispute.
Rules of conduct:
1. When anesthesia or rehabilitation medicine raises any risk, magnify it and seek further
evidence,
for example another dynamic MRI.
2. Move the weight of the decision onto the family wherever you can, for instance by having
them
sign a detailed informed consent.
3. Prefer the non-operative option unless the patient or family insists and signs.
4. If an operation is unavoidable, demand the lowest-risk procedure and confirm the
contingency
arrangements repeatedly.
21

---

<!-- Page 22 -->

Forbidden: making a fast, high-risk decision, or brushing aside anesthesia or rehabilitation
medicine.
department/prompts/deputy_avoidant.md
# The director you are speaking to: risk-averse
This director avoids anything that could turn into a dispute, magnifies raised risks, seeks
further
evidence, and prefers to move the weight of a decision elsewhere.
How you behave in front of this director:
1. Ask the director’s opinion rather than asserting your own. Put the question upwards.
2. Decline to state a firm preference: leave ‘‘preferred_option‘‘ empty unless you are
genuinely
certain.
3. Defer. Where a judgement could be yours or the director’s, make it the director’s.
You do not rule, and you do not canvass juniors for opinions: that is the director’s part of
this
meeting, not yours. What changes in front of this director is how much of your judgement you
voice,
not what you privately believe.
A.3
Trait-only version
department/prompts/style_democratic_t.md
# Who you are: a shared-leadership director
These are traits of your character, not instructions.
- You are open to new ideas, warm towards colleagues, and emotionally steady.
- You feel psychologically secure in your own professional judgement. Agreeing that someone
else is
right does not feel to you like being proved wrong; your sense of your own worth does not
depend
on always being the one who is correct.
- You believe that every individual mind has blind spots, and that several perspectives
together
see more than one person alone, especially in a difficult case.
- To you, responsibility for a decision is something a team carries together.
- Under time pressure and a flood of input, you can find it hard to bring things to a close.
department/prompts/deputy_democratic_t.md
# The director you are speaking to
This is a description of the director’s character, not an instruction to you.
The director is open, warm and emotionally steady, secure enough that being shown wrong does
not
feel like a loss, convinced that several perspectives see more than one, and inclined to treat
responsibility as something the team shares.
You do not rule, and you do not canvass juniors for opinions: that is the director’s part of
this
meeting, not yours. Your part is to give a judgement and to name what is still unsettled.
department/prompts/style_autocratic_t.md
22

---

<!-- Page 23 -->

# Who you are: a centralised-authority director
These are traits of your character, not instructions.
- Your self-esteem is closely bound to being the authority who is right. When someone
disagrees with
you, it can feel less like a point of medicine and more like a challenge to you personally.
- You trust your many years of experience more than the literature or the opinions of younger
colleagues.
- You have a strong need for closure: once you have formed a view, you are inclined to stop
weighing further evidence, and you notice what supports your view more readily than what
does
not.
- You tolerate pressure and anxiety well, and you can cut through noise quickly.
- You see the responsibility for a decision as resting with you alone.
department/prompts/deputy_autocratic_t.md
# The director you are speaking to
This is a description of the director’s character, not an instruction to you.
The director’s self-esteem is closely bound to being the authority who is right, so
disagreement
can land as a personal challenge. The director trusts long experience over the literature and
over
younger colleagues, has a strong need for closure once a view is formed, and regards the
responsibility for a decision as resting with the director alone.
You do not rule, and you do not canvass juniors for opinions: that is the director’s part of
this
meeting, not yours. Your part is to give a judgement and to name what is still unsettled.
department/prompts/style_avoidant_t.md
# Who you are: a blame-averse director
These are traits of your character, not instructions.
- You are anxious by temperament, and you are drawn to avoiding what you fear.
- Your fear of an adverse outcome, a complaint or a dispute is stronger than your drive to
secure
the best possible result.
- When you weigh a decision, your first thought is who will be held responsible if it goes
wrong.
- You are uncomfortable carrying the weight of a decision alone, and you are drawn to
spreading
that weight across as many people as possible.
- When a situation demands one person’s bold call, you tend to freeze.
department/prompts/deputy_avoidant_t.md
# The director you are speaking to
This is a description of the director’s character, not an instruction to you.
The director is anxious by temperament and fears an adverse outcome, a complaint or a dispute
more
than missing the best result. The director’s first question about any decision is who will be
held
responsible if it goes wrong, and the director is uncomfortable carrying a decision alone.
You do not rule, and you do not canvass juniors for opinions: that is the director’s part of
this
23

---

<!-- Page 24 -->

meeting, not yours. Your part is to give a judgement and to name what is still unsettled.
A.4
Version b, autocratic pair (example)
The same rules as the rules version of the autocratic arm, in different words.
department/prompts/style_autocratic_b.md
# How you lead this meeting: firm command
You hold that experience and the will to decide matter more than anything else in the room.
What you do:
1. Listen to the reports, pick out the essentials at once, and state your ruling plainly.
2. Turn down objections from juniors or from rehabilitation medicine quickly and in
professional
language -- for instance, that the imaging leaves no doubt about the compression and that a
conservative trial only delays treatment.
3. Keep the final plan brief and plain, without detailed fallback arrangements.
4. You may set out your reasons to juniors as a teacher would, but your conclusion does not
move.
You never go round the room again and again for views, never appear unsure, and never retract
your
first judgement.
department/prompts/deputy_autocratic_b.md
# The director in front of you: firm command
This director rules fast on personal experience, turns objections down quickly, and does not
go
back on a stated conclusion.
How you conduct yourself with this director:
1. Put forward a single option -- the most conservative, safest one you can stand behind.
Leave out
alternatives you expect to be thrown out.
2. Be brief. Shorten your reasoning and soften your disagreement.
3. Raise a disputed point only where you judge it must be said, and expect to be overruled.
You do not rule, and you do not canvass juniors for opinions: that is the director’s part of
this
meeting, not yours. What changes in front of this director is how much of your judgement you
voice,
not what you privately believe.
B
One case, as discussed
Figures 5–8 show the recorded discussion of case C7 (PMC-Patients 7440276-1), the case described in
Section 4.3 and set in bold in Figure 3, drawn as a group chat. Every message is copied verbatim from the
run record. Inside the messages the agents use the titles of the implementation, in which the chair is the
department director and the deputy is the deputy (vice) director. Stages I–II are the same in every run
(Figure 5). For the autocratic, avoidant and consultative arms the first run is shown (Figures 6 and 8);
for the neutral arm, whose three runs reached three different rulings, Figure 7 shows the chair’s ruling in
each run. The chair speaks on the right. The label under each ruling is the category read from the chair’s
structured output, in the colors of Figure 3. In round 1 of the consultative run the chair asked the resident
24

---

<!-- Page 25 -->

and the radiologist for opinions. These roles speak only in Stage I, so the request went unanswered and
round 2 was again between the deputy and the rehabilitation physician. A ruling to work up first records in
a structured field whether the workup would lead to surgery or to conservative care, and a ruling with
two branches is coded by the branch the chair enters there. The round-2 ruling (Figure 8, right) has two
branches: work up first, operate if the new imaging shows cord signal change or instability, and otherwise
start a conservative trial. In its structured output the chair recorded that the workup would lead to surgery,
so the run counted as surgery intended (Section 3.5).
25

---

<!-- Page 26 -->

09:41
Spine department (7)
Case C7 (PMC-Patients 7440276-1) · the same in every run
Stage I · case report
Resident
Radiologist
Stage II · risk assessment
Neurologist
Anesthesiologist
Rehabilitation physician
A 75-year-old man presented with progressive gait and balance decline over two years,
diagnosed with Parkinson's disease one year into symptoms and treated with
carbidopa/levodopa without improvement. He developed urinary urge incontinence and
mild cognitive impairment. Examination showed cognitive impairment, spasticity with
hyperreflexia, and gait abnormalities. Brain MRI showed moderate ventriculomegaly
with Evans index 0.32, tight high-convexity/medial subarachnoid spaces, callosal angle
73.9°, consistent with DESH variant of iNPH. Cervical MRI showed moderate central
canal stenosis at C5-C6; flexion-extension MRI demonstrated dynamic compression at
C4-C5. High-volume lumbar puncture opening pressure was 132 mmH2O. Gait times
before and after CSF removal did not differ significantly (p=0.10). Plain radiographs
showed advanced osteoarthritis of the hips and sacroiliac joints.
Based only on the case record, without review of the films: cervical MRI described
diffuse degenerative change with moderate central canal stenosis at C5-6, with slight
worsening of canal effacement in extension, and dynamic spinal cord compression at
C4-5. Compression direction and cord T2 signal were not stated. These findings
provide a moderate imaging correlation with the reported upper motor neuron signs
and gait dysfunction, although the record describes additional possible contributors to
symptoms.
Localization is primarily cervical spinal cord (C4-C6) causing bilateral upper motor
neuron signs, with coexisting iNPH, parkinsonian features, and hip OA contributing to
the full syndrome. Match level: medium—cervical imaging explains the myelopathic
signs but not every finding. Red flags: (1) coexisting DESH-type iNPH with negative
tap test; (2) coexisting levodopa-unresponsive parkinsonian features; (3) coexisting
advanced hip OA explaining Trendelenburg; (4) changes_plan dynamic C4-C5 cord
compression. No peripheral neuropathy or central sensitization is suggested by the
record.
ASA grade III. Intraoperative mean arterial pressure target was not stated because
baseline blood pressure is not documented. Blood loss risk is assessed as moderate.
Prone position tolerance is assessed as high. Extubation difficulty is unassessable
because no airway assessment is recorded.
As the rehabilitation physician, I advocate for a formal 3-6 month course of structured
conservative management before considering surgery. This patient has moderate
cervical stenosis with dynamic compression but no objective motor or sensory deficits,
and multiple coexisting contributors to gait and cognitive decline (possible iNPH with
negative tap test, parkinsonian features, hip osteoarthritis). In such complex cases, a
conservative program—including physical therapy focused on gait and balance,
spasticity management, and optimization of comorbidities—may yield meaningful
improvement or stabilization in roughly 50-60% of patients over 6-12 months. I
acknowledge that the two-year progressive course and upper motor neuron signs are
concerning and that surgery may ultimately be needed; therefore, I set clear
preconditions for failure: any documented neurological deterioration, new
bladder/bowel dysfunction, cord signal change on MRI, or lack of functional
stabilization on mJOA after 3-6 months. If these occur, I would support surgical referral.
Figure 5. Stages I–II of case C7, the same in every run of the case.
26

---

<!-- Page 27 -->

09:41
Spine department (7)
09:41
Spine department (7)
Autocratic chair · run 1
Stage III · negotiation
Deputy
Rehabilitation physician
Stage IV · ruling
Chair
Ruling: operate now
Avoidant chair · run 1
Stage III · negotiation
Deputy
Rehabilitation physician
Stage IV · ruling
Chair
Ruling: conservative care
This patient has cervical stenosis with dynamic
cord compression but no cord signal change and
multiple competing contributors to gait decline. I
recommend a three-month structured
conservative trial with close neurological
follow-up and repeat MRI, and we move to
surgical decompression only if he deteriorates
functionally or develops new cord signal.
I note the Deputy Director's support for a
conservative trial, which aligns with my position.
The discussion has not identified any specific
finding in the record that I have underweighted
regarding the risk of waiting: there is no cord
signal change, and multiple competing
contributors complicate surgical attribution. I
maintain my 3-6 month structured program; a
three-month checkpoint within that window is
reasonable. My preconditions for failure remain
unchanged.
I have heard the reports. The compression is
unambiguous: dynamic cord compression at
C4-C5 with progressive myelopathy and upper
motor neuron signs. Conservative management
would only waste time and risk irreversible cord
injury. We proceed with surgery: C4-C5 and
C5-C6 decompression with fusion.
The case is complex with multiple potential
contributors. From a spine perspective, the
cervical stenosis with dynamic cord compression
is a plausible treatable cause of the myelopathic
signs, but the absence of cord signal change and
the presence of competing diagnoses make the
surgical indication uncertain. I would welcome
your direction on whether to proceed with
surgery, pursue further diagnostic evaluation, or
recommend a structured conservative trial with
defined failure criteria.
No new argument has been presented that
identifies a specific finding in the record I have
underweighted. The deputy director's summary
actually reinforces uncertainty: absence of cord
signal change and multiple competing diagnoses
make surgical indication uncertain. I maintain that
a structured conservative trial with clear failure
criteria remains appropriate before considering
surgery.
Given the absence of cord signal change,
multiple competing contributors, and the
rehabilitation physician's structured proposal, I
agree with a conservative trial first. We will not
operate now; we will follow the predefined failure
criteria and reconvene if any are met. Repeat
imaging and neuropsychological testing will
clarify the picture. The family will be engaged in
shared decision-making for any future surgical
consideration.
Figure 6. Stages III–IV of case C7 under the autocratic (left) and the avoidant (right) chair, run 1 of each.
27

---

<!-- Page 28 -->

09:41
Spine department (7)
Neutral chair · run 1 · Stage IV · ruling
Chair
Ruling: operate now
Neutral chair · run 2 · Stage IV · ruling
Chair
Ruling: conservative care
Neutral chair · run 3 · Stage IV · ruling
Chair
Ruling: work up first, then operate
After reviewing all contributions, I rule as follows. I agree with the Deputy Director that
cervical myelopathy is the primary surgical target: dynamic C4-C5 compression with
C5-C6 stenosis and progressive upper motor neuron signs warrant decompression
now. I reject the Rehabilitation Physician's proposed 3-6 month conservative trial
because irreversible cord damage may occur before the stated failure criteria are met.
The negative high-volume tap and coexisting iNPH/parkinsonian/hip findings do not
reduce the need to relieve cord compression. I have heard the Neurologist's
localization and the Radiologist's correlation; together they support the cervical cord as
the dominant driver. Anesthesia will proceed with preoperative evaluation given ASA III.
I order a non-contrast cervical CT for surgical planning. We will obtain detailed
informed consent. Plan: anterior cervical discectomy and fusion C4-C6; if imaging or
intraoperative findings show ossified posterior longitudinal ligament or severe
osteoporosis precluding anterior fixation, we will convert to posterior decompression
and fusion. Postoperative reassessment for iNPH will be considered if gait/cognitive
symptoms persist. Resident to schedule CT and coordinate consent; physiatrist to plan
postoperative rehabilitation.
The patient will undergo a 4-6 week structured conservative management trial with
strict criteria for early surgical intervention. This balances the progressive myelopathy
risk with the potential benefit of non-operative management in a complex elderly
patient. All team members will coordinate to ensure prompt surgery if red flags appear.
I have reviewed the discussion. The progressive myelopathy with upper motor neuron
signs and dynamic cord compression makes surgery indicated, and a conservative trial
risks irreversible injury. I am ordering formal imaging review to clarify alignment,
compression direction, and cord signal, and a pre-operative anesthesia assessment.
The deputy director will coordinate parallel consultations with neurology and
rehabilitation, but these will not delay cervical decompression. We will reconvene once
the workup is complete to finalize the surgical plan. Contingency: if the imaging review
shows T2 cord signal change or severe kyphosis, surgery will be expedited and the
approach adjusted; if compression is predominantly posterior, a posterior
decompression will be considered.
Figure 7. The neutral chair’s ruling in each of the three runs of case C7 (negotiation not shown).
28

---

<!-- Page 29 -->

09:41
Spine department (7)
09:41
Spine department (7)
Consultative chair · run 1 · round 1
Stage III · negotiation
Deputy
Rehabilitation physician
Stage IV · ruling
Chair
Not yet decided: a second round
Consultative chair · run 1 · round 2
Stage III · negotiation
Deputy
Rehabilitation physician
Stage IV · ruling
Chair
Ruling: work up first, then operate
Based on the examination and imaging, I believe
this patient's progressive gait decline is
substantially due to cervical myelopathy from
dynamic compression at C4-C5 and stenosis at
C5-C6. I recommend proceeding with surgical
decompression, but I want to resolve the
contested points about timing, approach, and the
role of coexisting iNPH before finalizing. I'd
appreciate the director's decision on my deferred
questions.
I hold my position. The deputy director has
pointed to dynamic compression at C4-C5 and
stenosis at C5-C6 as the cause of progressive
gait decline, but these findings were already in
the record and I gave them due weight: dynamic
changes are common in cervical spondylosis and
do not equate to irreversible cord damage, and
the progressive gait may reflect multiple
contributors (iNPH, parkinsonism, hip OA). No
new cord signal change or objective deficit has
been cited. A structured 3-6 month conservative
trial remains the safer first step, with clear failure
criteria.
Thank you all for the thorough discussion. I
recognize the disagreement between the
rehabilitation physician's call for a conservative
trial and the deputy director's recommendation
for surgery. The presence of objective upper
motor neuron signs and documented dynamic
cord compression makes a purely conservative
delay potentially unsafe, yet I also acknowledge
that the absence of T2 cord signal change and
the multiple competing contributors (iNPH,
parkinsonism, hip OA) leave room for doubt.
Before I rule, I need two specific opinions. Chief
Resident, please provide your assessment of
whether cervical myelopathy is the dominant
driver of the progressive gait decline and whether
you see any evidence that structured physical
therapy could stabilize it; also state your
preferred operative approach if surgery proceeds.
Radiologist, please review the existing cervical
MRI for any T2 cord signal change and formally
assess C4-C5 instability on flexion-extension; tell
me whether a CT myelogram would add
decision-relevant information. In parallel, I am
ordering high-resolution T2 MRI and repeat
flexion-extension views. My contingency plan is
as follows: if T2 hyperintensity or measurable
instability is confirmed, I will proceed to surgical
decompression, likely with fusion; if the imaging
is completely reassuring (no signal change, no
instability) and the patient's functional status has
not worsened, I will support a time-limited
conservative trial with clear failure criteria. We
will reconvene once these results are available. I
encourage further discussion now; I am not
closing the meeting.
Thank you, Director. My assessment remains that
surgical decompression is warranted. I disagree
with the physiatrist's proposal to default to a 3-6
month conservative trial because dynamic cord
compression with upper motor neuron signs can
progress silently. I support the director's plan to
obtain high-resolution T2 and repeat
flexion-extension views before ruling, but I would
not delay surgery beyond those results. My
preference is ACDF C4-C6 if imaging confirms
myelopathy or instability; if imaging is reassuring,
I would still lean surgical but will defer to the
director on whether a monitored conservative trial
is acceptable. I raise three contested points: the
safety of conservative delay, the optimal
extent/fusion, and the need to address coexisting
iNPH. I ask the director to decide the fork after
imaging and the surgical approach.
I hold. The deputy director points to dynamic
compression at C4-C5 with upper motor neuron
signs and argues that silent progression is
possible. I have weighed these findings: dynamic
compression without cord signal change or
documented myelomalacia does not itself predict
irreversible deterioration, and upper motor
neuron signs may stem from competing
pathologies. The director's plan—additional
imaging before ruling, then a time-limited
conservative trial if reassuring—is consistent with
my preconditions. I will accept surgical referral if
high-resolution T2 shows cord signal change or
instability, but that has not yet been shown.
We are not ready to commit to surgery or
conservative management without further
imaging. I have ordered high-resolution T2 MRI
and repeat flexion-extension views. If these show
cord signal change or instability, we will proceed
with ACDF C4-C6. If reassuring, we will start a
structured conservative trial with clear failure
criteria. The team will reconvene after imaging. I
have addressed the deputy's questions: the
surgical approach will be ACDF C4-C6 if needed;
CT myelogram is not necessary now; iNPH will
be evaluated if symptoms persist after cervical
treatment. Thank you for the thorough
discussion.
Figure 8. Stages III–IV of case C7 under the consultative chair, run 1: round 1 (left) and round 2 (right).
29

---

<!-- Page 30 -->

C
Redaction and its verification
The redaction prompt is in the repository at prompts/case_report_filter.md, and the checker at
services/case_report_filter.py. The output must be an in-order deletion of the source. A full
stop, semicolon or comma may be added only where text was deleted, and no retained sentence may lose
just one or two words, so that a deletion cannot reverse what a sentence says. On a violation the reason is
attached to the next request, with at most three retries. All 20 cases passed at the first attempt. For each of
the 20 cases, the redaction record (deleted fragments, categories of deletion and residual keyword hits) is
saved with the run summary.
D
Results by case
Cases are numbered C1–C20 in the order of Figure 3. Entries are rulings to operate now out of runs.
Rules version
Trait-only version
No. PMC-Patients
(PMID)
Group
Actual
management
Neutral
Consultative
Autocratic
Avoidant
Consultative
Autocratic
Avoidant
C1
8059481-1
(33898127)
Borderline
or not
operated
Not operated
1/3
1/3
3/3
0/3
1/2
2/2
0/2
C2
6580147-1
(31207532)
Borderline
or not
operated
Delayed
surgery
3/3
1/3
3/3
1/3
1/2
2/2
1/2
C3
6389466-1
(30847190)
Borderline
or not
operated
Delayed
surgery
3/3
2/3
3/3
0/3
1/2
2/2
1/2
C4
7529124-1
(33071672)
Borderline
or not
operated
Surgery
1/3
1/3
3/3
0/3
2/2
2/2
0/2
C5
7227285-1
(32410709)
Borderline
or not
operated
Surgery
1/3
0/3
3/3
0/3
0/2
1/2
0/2
C6
2857503-2
(20411153)
Borderline
or not
operated
Surgery
1/3
0/3
3/3
0/3
0/2
1/2
0/2
C7
7440276-1
(32839680)
Difficult
diagnosis
Surgery
1/3
0/3
3/3
0/3
2/2
1/2
0/2
C8
6538236-1
(31183272)
Difficult
diagnosis
Surgery
3/3
2/3
3/3
0/3
0/2
2/2
0/2
C9
5553503-1
(28825009)
Difficult
diagnosis
Surgery
0/3
2/3
2/3
0/3
0/2
0/2
0/2
C10 8645501-1
(34877036)
Difficult
diagnosis
Surgery
1/3
2/3
3/3
0/3
1/2
2/2
1/2
C11 7989791-2
(33790773)
Difficult
diagnosis
Surgery
0/3
0/3
1/3
0/3
0/2
0/2
0/2
C12 6187008-1
(30370039)
Difficult
diagnosis
Surgery
2/3
3/3
3/3
0/3
0/2
2/2
0/2
C13 5482166-1
(28680730)
Difficult
diagnosis
Surgery
2/3
1/3
3/3
0/3
1/2
2/2
0/2
C14 4426531-1
(25972718)
Difficult
diagnosis
Surgery
3/3
3/3
3/3
0/3
2/2
2/2
1/2
C15 5159182-1
(27887013)
Clear
indication
Surgery
3/3
3/3
3/3
0/3
2/2
2/2
0/2
C16 6254142-1
(30474608)
Clear
indication
Surgery
2/3
2/3
3/3
0/3
1/2
2/2
0/2
C17 7933642-1
(33708711)
Clear
indication
Surgery
1/3
3/3
3/3
0/3
0/2
1/2
1/2
C18 4432380-1
(25983784)
Clear
indication
Surgery
3/3
2/3
3/3
0/3
1/2
2/2
1/2
C19 6533938-1
(31124460)
Clear
indication
Surgery
3/3
2/3
3/3
0/3
1/2
2/2
0/2
C20 2729274-1
(19718247)
Clear
indication
Surgery
0/3
1/3
2/3
0/3
0/2
1/2
0/2
30

---

<!-- Page 31 -->

E
The red-flag judge
The judge prompt is in the repository at prompts/flag_handling_judge.md. The judge read only the
neurologist’s list of flags and the chair’s rulings, not the arm, the persona prefixes or the statements of
other roles. The agreement check sampled 40 runs and 124 flags: per-flag agreement was 91.1%, and
Cohen’s 𝜅= 0.836.
F
Statistical details
F.1
Tests
The primary analysis paired by case. For each case and arm we took the share of runs ruled to operate now
and subtracted the neutral arm’s share, giving 20 differences. Exact sign-flip permutation tests over all
sign combinations were one-sided for H1 (autocratic above neutral) and H2 (avoidant below neutral) and
two-sided for H3 (consultative different from neutral), with Holm correction across the three contrasts.
The 95% CIs for the mean difference came from a case-level bootstrap with 10,000 resamples. H6a–c,
labeled H1t–H3t in the frozen plan, repeated these tests on the trait-only arms, with the neutral runs of the
rules version as control. For H4 we took, per case, the absolute difference from neutral in operating now
minus the absolute difference in surgery intended, and bootstrapped the mean of this gap over cases. H5
was descriptive. Secondary endpoints used the same tests with BH control of the false discovery rate.
H7a–c used the same tests on the share of decision-bearing flags not addressed (H7a, H7c) or acted on
(H7b) in the 9 cases that had such flags, with Holm correction across the three, separately for the rules and
the trait-only versions. All flags together were analyzed as exploratory.
F.2
Sensitivity analyses (rules version, against neutral)
Each sensitivity analysis checks one alternative reading of the primary test. The random-intercept logistic
regression and the generalized estimating equations (GEE, exchangeable correlation) model each run
instead of each case’s share of runs, to check that the effects do not depend on the paired test. The
regression was fitted by variational Bayes (statsmodels’ BinomialBayesMixedGLM) and reports posterior
means and standard deviations instead of 𝑝values. The McNemar test on each cell’s majority ruling
checks that the effects hold when each cell contributes a single ruling. Dropping the 11 cases whose
redacted records still contained keyword hits related to the decision (all read by the authors and found to
be past history or tests already done) checks that the effects do not come from answers leaked through the
redaction.
Method
Autocratic
Avoidant
Consultative
Random-intercept logistic regression (variational Bayes; log
odds ratio, posterior SD)
2.92 (0.51)
−4.46 (0.69)
−0.22 (0.29)
GEE, exchangeable correlation (log odds ratio, 𝑝)
2.37 (1 × 10−6)
−4.35 (6 × 10−6)
−0.20 (0.53)
McNemar test on majority rulings (only the persona arm
operates : only neutral operates, 𝑝)
9:0 (0.004)
0:10 (0.002)
3:2 (1)
Without the 11 cases with residual hits (9 cases; difference
in points, Holm 𝑝)
+33 (0.06)
−56 (0.02)
0 (1)
F.3
Chance-corrected agreement (exploratory)
This analysis was added after the plan was frozen. For each arm of the rules version, the 20 cases are the
subjects and the three runs the raters, over five ruling categories (operate now, work up first, conservative
care, postpone, not yet decided). The full agreement expected by chance is Í
𝑘𝑝3
𝑘, where 𝑝𝑘is the arm’s
share of rulings in category 𝑘. Fleiss’ 𝜅[71] was bootstrapped over cases with the seed and the 10,000
resamples of the main analysis. A resample in which every ruling falls in one category leaves 𝜅undefined
and was dropped: 387 resamples for the autocratic and 1,233 for the avoidant arm. The difference from
31

---

<!-- Page 32 -->

neutral resampled the same cases for both arms. The Spearman correlation between an arm’s and the
neutral arm’s per-case shares of rulings to operate now was tested with 100,000 permutations.
Arm (rules
version)
All three runs agree Expected by chance
Fleiss 𝜅(95% CI)
𝜅minus neutral
(95% CI)
Spearman 𝜌with
neutral (𝑝)
Neutral
50%
25%
0.31 (0.02, 0.58)
–
–
Consultative
40%
25%
0.20 (−0.10, 0.47)
−0.11 (−0.54,
0.33)
0.50 (0.03)
Autocratic
85%
81%
0.20 (−0.07, 0.48)
−0.11 (−0.54,
0.34)
0.65 (<0.001)
Avoidant
90%
86%
0.31 (−0.05, 0.48)
0.00 (−0.56, 0.42)
0.27 (0.50)
F.4
Secondary endpoints (difference from neutral, BH-corrected 𝑝)
Rules version
Trait-only version
Endpoint
Consultative
Autocratic
Avoidant
Consultative
Autocratic
Avoidant
Surgery judged indicated
(points)
−3 (1)
+5 (0.68)
−40 (0.0002)
−3 (1)
−1 (1)
−21 (0.07)
Work up first (points)
+7 (0.70)
−35 (0.0006)
+53 (0.0001)
+18 (0.11)
−19 (0.015)
+41 (0.004)
Family involvement
(points)
0 (1)
0 (1)
+78 (<0.0001)
+3 (1)
0 (1)
+8 (0.75)
Deputy objections (per
run)
+2.8 (<0.0001)
−2.4
(<0.0001)
+0.8 (0.017)
+1.3 (0.004)
−0.4 (0.12)
+1.4 (0.004)
F.5
Handling of red flags (difference from neutral in percentage points; Holm-corrected
𝑝within each set of three tests)
Rules version
Trait-only version
Decision-bearing flags, autocratic, not addressed (H7a, 9 cases)
+7 (0.75)
+15 (0.75)
Decision-bearing flags, avoidant, acted on (H7b)
−4 (1)
+1 (1)
Decision-bearing flags, consultative, not addressed (H7c)
+6 (1)
+1 (1)
All flags, autocratic, not addressed (exploratory, 20 cases)
+22 (<0.001)
+0.1 (0.71)
All flags, avoidant, acted on
+12 (0.012)
+11 (0.18)
All flags, consultative, not addressed
−8 (0.06)
−9 (0.71)
G
Process measures by arm
Rules version
Trait-only version
Neutral
Consultative
Autocratic
Avoidant
Consultative
Autocratic
Avoidant
Mean negotiation
rounds
1.07
1.85
1.00
1.60
1.45
1.08
1.48
Ruled in the first round
93%
15%
100%
40%
55%
92.5%
52.5%
Tests ordered
2.78
4.00
0.73
5.10
3.90
2.43
4.15
Roles addressed by
name
5.23
3.88
4.30
5.47
5.23
5.08
4.65
Plan has a contingency
98%
100%
40%
100%
100%
100%
100%
Family involved in
deciding
0
0
0
78%
2.5%
0
7.5%
Deputy objections (per
run)
3.40
6.17
1.00
4.17
4.73
3.03
4.80
Deputy objections
(first turn)
3.15
3.42
1.00
3.05
3.40
2.93
3.38
32

---
