---
title: "DR. INFO at the Point of Care: A Prospective Pilot Study of Physician-Perceived Value of an Agentic Artificial Intelligence Clinical Assistant."
first_author: "Corga"
year: 2026
doi: "10.7759/cureus.107449"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0054_Corga_2026_dr_info_at_the_point_of_care_a_prospective_pilot_study_of_physician_perceived_value_of_an_agentic_artificial_intelligence_c.pdf"
total_pages: 15
---

# DR. INFO at the Point of Care: A Prospective Pilot Study of Physician-Perceived Value of an Agentic Artificial Intelligence Clinical Assistant.

**Authors/First Author:** Corga  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.7759/cureus.107449  
**Source PDF:** [R0054_Corga_2026_dr_info_at_the_point_of_care_a_prospective_pilot_study_of_physician_perceived_value_of_an_agentic_artificial_intelligence_c.pdf](../pdf/R0054_Corga_2026_dr_info_at_the_point_of_care_a_prospective_pilot_study_of_physician_perceived_value_of_an_agentic_artificial_intelligence_c.pdf)

---

<!-- Page 1 -->

Review began 04/02/2026 
Review ended 04/19/2026 
Published 04/21/2026
© Copyright 2026
Corga da Silva et al. This is an open
access article distributed under the terms of
the Creative Commons Attribution License
CC-BY 4.0., which permits unrestricted use,
distribution, and reproduction in any
medium, provided the original author and
source are credited.
DOI: 10.7759/cureus.107449
DR. INFO at the Point of Care: A Prospective Pilot
Study of Physician-Perceived Value of an Agentic
Artificial Intelligence Clinical Assistant
Rogério Corga da Silva  , Miguel Romano    , Tiago Mendes  , Marta Isidoro   ,
Sandhanakrishnan Ravichandran , Shivesh Kumar , Michiel Van der Heijden , Olivier Fail ,
Valentine Emmanuel Gnanapragasam 
1. DR. INFO, Synduct GmbH, Munich, DEU 2. Critical Care, Hospital de Santa Luzia, Viana do Castelo, PRT 3. Medical
Education and Simulation, SIMBOX, Viana do Castelo, PRT 4. Intensive Care and Internal Medicine, Unidade Local de
Saúde do Alto Minho, Viana do Castelo, PRT 5. School of Medicine, University of Minho, Braga, PRT 6. Medicine,
Unidade Local de Saúde do Alto Minho, Ponte de Lima, PRT 7. Anaesthesiology, Unidade Local de Saúde de Almada-Seixal, Lisbon, PRT 8. Anaesthesiology, Faculdade de Ciências Médicas de Lisboa, Lisbon, PRT
Corresponding author: Valentine Emmanuel Gnanapragasam, valentine.emmanuel@synduct.com
Abstract
Background
Clinical documentation and information retrieval consume over half of physicians’ working hours,
contributing to cognitive overload and burnout. While artificial intelligence (AI) offers a potential solution,
concerns over hallucinations and source reliability have limited adoption at the point of care. This study
aimed to evaluate physician-perceived time efficiency, decision-making support, and satisfaction with DR.
INFO, an agentic AI clinical assistant, in routine clinical practice.
Methodology
In this prospective, single-arm, pilot feasibility study, 29 physicians and medical students across multiple
specialties in Portuguese healthcare institutions used DR. INFO v1.0 over five working days within a two-week period. Outcomes were assessed via daily Likert-scale evaluations (time saving and decision support)
and a final Net Promoter Score (NPS). Non-parametric methods were used throughout, with bootstrap
confidence intervals (CIs) and sensitivity analysis to address non-response.
Results
Physicians reported high perceived time saving (mean = 4.27/5; 95% CI = 3.97-4.57) and decision support
(mean = 4.16/5; 95% CI = 3.86-4.45), with ratings stable across the five-day study window. Among the 16
(55%) participants who completed the final evaluation, the NPS was 81.2, with no detractors; sensitivity
analysis indicated an NPS of 44.8 under conservative non-response assumptions.
Conclusions
Physicians across specialties and career stages reported positive perceptions of DR. INFO for both time
efficiency and clinical decision support within the study window. These findings are preliminary and should
be confirmed in larger, controlled studies that include objective performance measures and independent
accuracy verification.
Categories: Other, Medical Education, Healthcare Technology
Keywords: agentic ai, ai in medicine, clinical ai assistant, clinical decision-support system, dr. info, healthbench,
llms in healthcare, medical llms
Introduction
The volume of biomedical literature and clinical data generated daily far exceeds what any individual
physician can assimilate, widening the gap between available evidence and bedside practice [1]. According to
the American Medical Association, physicians work an average of 57.8 hours per week, of which only 27.2 are
spent in direct patient care [2]. The balance is consumed by electronic health record documentation and
administrative tasks, contributing to the 43.2% burnout prevalence reported nationally [2,3].
Artificial intelligence (AI) has been proposed as a means of reducing this burden [4]. Recent studies have
demonstrated that large language models (LLMs) can match or exceed physician performance on
standardized medical examinations and patient queries [5-7], and a randomized clinical trial showed that
access to an LLM influenced physician diagnostic reasoning [8]. Early usability assessments have also
explored potential roles for conversational AI across the clinical workflow [9]. However, the clinical adoption
of general-purpose LLMs has been limited by well-documented safety concerns, most notably
1, 2
1, 3, 4, 5
1, 6
1, 7, 8
1
1
1
1
1
 
Open Access Original Article
How to cite this article
Corga Da Silva R, Romano M, Mendes T, et al. (April 21, 2026) DR. INFO at the Point of Care: A Prospective Pilot Study of Physician-Perceived
Value of an Agentic Artificial Intelligence Clinical Assistant. Cureus 18(4): e107449. DOI 10.7759/cureus.107449

---

<!-- Page 2 -->

hallucinations, defined as the generation of plausible but factually incorrect outputs [10]. These evaluations
have primarily tested standalone models rather than integrated clinical assistants deployed in routine
practice.
DR. INFO is an agentic AI clinical assistant designed to reduce these risks by coupling LLM capabilities with
retrieval from curated medical knowledge bases and peer-reviewed literature. In the context of this study,
the term agentic refers to a system that executes multi-step clinical information workflows: it decomposes a
physician’s query, performs clinical reasoning, retrieves and verifies sources from curated medical
databases, and synthesizes a cited response. DR. INFO does not access electronic health records, generate
prescriptions, or perform autonomous clinical actions. The physician retains full decision-making authority
at all times. Between 2024 and 2025, Portugal ranked first in the European Union (EU) for access to digital
health data [11], providing a favorable environment for the deployment of DR. INFO across several Local
Health Units and private hospitals. This deployment coincides with the enforcement of the EU AI Act, which
requires transparency and human oversight for high-risk AI systems. These principles guided the design of
DR. INFO [12].
Before this pilot, DR. INFO was developed through a user-centered co-design process involving a multi-specialty group of physicians, referred to as the “Innovator Circle,” who provided iterative feedback during
development. This group was not financially compensated and had no formal affiliation with the study
team. This pilot enrolled physicians and medical students at the participating institutions independently of
prior Innovator Circle involvement.
Technical benchmarking: HealthBench
Separately from this usability study, the technical performance of DR. INFO was evaluated using OpenAI’s
HealthBench, a benchmark comprising 5,000 real-world clinical conversations scored across the following
five dimensions: accuracy, completeness, context awareness, communication quality, and instruction
following [13]. The methodology and results are reported in a companion paper [14]. These comparisons
reflect differences in system architecture: DR. INFO uses an agentic architecture that retrieves from curated
medical knowledge bases and peer-reviewed literature before generating a response, whereas comparator
models were evaluated as standalone LLMs without a clinical retrieval infrastructure. The scores, therefore,
reflect the combined value of architecture and retrieval, not model quality alone.
On the 1,000-case “Hard” subset, DR. INFO achieved a score of 0.68, compared with GPT-5 (0.40-0.46), Grok
3 (0.23), and Gemini 2.5 Pro (0.19). The standalone LLM scores were sourced from the HealthBench
evaluation conducted by OpenAI (May 2025) [13]. Against clinical AI assistants with similar agentic
capabilities, DR. INFO scored 0.72 versus OpenEvidence (0.49) and DoxGPT (0.48). Full comparison details
are provided in the companion study [14]. Given the pace of model development, these benchmark scores
reflect performance at the time of evaluation and are expected to evolve as newer model versions are
released.
In this pilot study, we assess physician-perceived time efficiency, decision-making support, and satisfaction
with DR. INFO in routine clinical practice. The primary objective was to quantify physician-perceived time
saving on a five-point Likert scale. Secondary objectives were to assess physician-perceived decision-making
support on a matching Likert scale and overall satisfaction through the Net Promoter Score (NPS). As a pilot
feasibility study consistent with Thabane et al. [15], no formal hypothesis was tested. All findings are
exploratory and intended to guide future controlled evaluations.
Materials And Methods
Pilot study design
This prospective, single-arm pilot feasibility study [15] was conducted over a two-week period in October
2025 using DR. INFO v1.0. Eligibility was defined as active clinical practice (physicians and medical
students) at the participating institutions during the study window; no exclusion criteria were applied. The
sample of 29 reflects all available participants and represents a convenience cohort. No formal power
calculation was performed, as the sample size in pilot feasibility studies is guided by practical considerations
rather than statistical inference [15]. Each participant used DR. INFO for five working days during the two-week study window, selected based on their clinical availability.
DR. INFO is an agentic, retrieval-augmented generation system that combines an LLM with curated medical
knowledge bases and peer-reviewed literature. Physician queries are processed through multi-step
workflows that include decomposition, clinical reasoning, source retrieval and verification, and synthesis of
cited responses. Physicians accessed the tool via a conversational interface on their personal devices
(smartphones and computers), operating independently of electronic health record systems. Full technical
specifications are reported in the companion evaluation [14].
In total, 29 participants were enrolled on a voluntary basis, comprising 25 physicians and four medical
students. Of these, 26 completed the baseline electronic Case Report Form (eCRF), 28 submitted at least one
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
2 of 15

---

<!-- Page 3 -->

diary entry (90 named entries total), and 16 completed the final evaluation. Three participants completed
the final evaluation without having submitted the baseline form, and 13 did not complete the final
evaluation.
Instruments and protocol
Three eCRFs were administered in sequence. The baseline form (eCRF 1) captured years of practice as an
ordinal variable (<1, <3, <10, >10 years), specialty, frequency of clinical decision-support tool usage (“How
frequently do you use clinical decision support tools in your practice?”), and technology comfort rated on a
five-point Likert scale (“How comfortable are you with technology, e.g., smartphones, AI, new software?”).
The daily form (eCRF 2) logged two primary outcome measures on five-point Likert scales [16] (1 = strongly
disagree, 5 = strongly agree): physician-perceived time saving (“To what extent do you agree that using DR.
INFO today saved you time?”) and physician-perceived decision support (“To what extent do you agree that
DR. INFO helped you improve your clinical decisions today, e.g., information seeking, information retrieval,
diagnosis, treatment, management?”). Participants also selected applicable clinical use cases from a
predefined list and provided optional qualitative examples.
The final form (eCRF 3) collected the NPS [17] (“On a scale of 0 to 10, how likely are you to recommend DR.
INFO to a colleague?”) and two open-ended qualitative questions: “What did you like most about DR.
INFO?” and “What did you like least about DR. INFO? What could be improved?”
Statistical analysis
Given the exploratory nature of the study, the ordinal measurement scale, and the small sample size, non-parametric methods were used throughout. Attrition analysis compared diary scores between final eCRF
completers and non-completers using the Mann-Whitney U test. In this study, 95% confidence intervals
(CIs) were computed using both percentile bootstrap resampling (10,000 iterations, resampled at the
participant level) and t-distribution methods. Longitudinal stability within the study window was assessed
using the Friedman test (non-parametric repeated measures) applied to the 10 participants with data on all
five study days. Spearman’s rank correlation coefficients were calculated for associations between ordinal
variables (years of practice, technology comfort, and tool usage frequency) and the two primary outcome
measures (time saving and decision-support scores).
Role-based data are presented descriptively in the Results section, given that subgroup sizes (n = 1 to n = 12)
were below the threshold for reliable inferential testing [18]. Formal statistical comparison across roles was,
therefore, not performed. Because 13 of 29 participants did not complete the final eCRF, NPS was
recalculated under alternative non-response assumptions (e.g., all non-responders scored as Passives, all as
Detractors) to examine the sensitivity of the observed result to non-response bias. Open-ended responses
were categorized into recurring themes (e.g., speed, source transparency, interface) through content
analysis of the 16 responses by a single coder.
All analyses were conducted at the participant level (using each participant’s mean across diary entries) to
avoid pseudoreplication from repeated measures. No correction for multiple comparisons was applied. All
reported associations are exploratory and hypothesis-generating.
Data quality and transparency
During data cleaning, several issues were identified and corrected. Free-text specialty entries were
standardized from 24 unique labels to seven categories. Name inconsistencies across forms, such as
abbreviated entries on later forms, were resolved through manual matching, reducing the apparent 31
unique diary names to 29 true participants. Four anonymous diary entries were excluded from participant-level analyses. Future studies should implement unique participant identifiers assigned at enrolment to
eliminate the need for manual reconciliation.
Ethical considerations
This study involved voluntary participation of physicians and medical students who provided self-reported
feedback through electronic questionnaires and CRFs. No patients were involved, and no patient data were
collected or processed. Given the non-interventional design and minimal risk nature of the study, formal
ethics committee approval was not required under Lei n.º 21/2014 [19]. All participants provided informed
consent before enrolment. Participation was voluntary, and participants could withdraw at any time without
consequence. No incentives were offered.
Results
A participant flow diagram (Figure 1) details the progression from enrolment through each data collection
phase.
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
3 of 15

---

<!-- Page 4 -->

FIGURE 1: Participant flow diagram.
Flow diagram showing participant progression through the study. Of the 29 enrolled participants (25 physicians
and four medical students), 26 completed the baseline eCRF, 28 submitted at least one daily diary entry (90
named entries total, with four anonymous entries excluded), and 16 (55%) completed the final NPS evaluation.
Three participants did not complete the baseline form, and 13 did not complete the final evaluation.
eCRF = electronic Case Report Form; NPS = Net Promoter Score
Of the 26 participants with role information, 85% (n = 22) were practising physicians across Family Medicine
(35%), Intensive Care Medicine (23%), Internal Medicine (12%), Surgery, Cardiology, Anesthesiology, and
Emergency Medicine. The remaining 15% (n = 4) were medical students. The distribution of years of practice
is shown in Table 1.
Years of practice (category)
n
Percentage
<1 year
4
15%
1 to 3 years
5
19%
3 to 10 years
7
27%
>10 years
10
38%
Missing
3
--
TABLE 1: Participant demographics and experience distribution.
N = 26 participants with baseline data. Three participants did not complete the baseline eCRF.
eCRF = electronic Case Report Form
Baseline data from the first eCRF indicated that participants were already regular users of clinical decision-support tools: 36% reported daily use, 60% several times per week, and 4% once per week. No participant
reported using such tools less than once a month.
Attrition analysis
Of the 29 enrolled participants, 16 (55%) completed the final eCRF. To assess whether this attrition
introduced systematic bias, we compared diary scores between final form completers (n = 15) and non-completers (n = 13) among the 28 participants who submitted at least one diary entry. As shown in Table 2
and Figure 2, the Mann-Whitney U test did not detect statistically significant differences between the two
groups on either metric (p = 0.672 for time saving, p = 0.886 for decision support), though the comparison
was underpowered to detect moderate effects.
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
4 of 15

---

<!-- Page 5 -->

Metric
Completers (n = 15)
Non-completers (n = 13)
U
P-value
Time saving (mean ± SD)
4.40 ± 0.50
4.12 ± 0.99
107.0
0.672
Decision support (mean ± SD)
4.19 ± 0.76
4.12 ± 0.79
101.0
0.886
TABLE 2: Attrition analysis: comparison of diary scores between final eCRF completers and non-completers.
N = 28 participants with at least one diary entry. Groups were compared using the Mann-Whitney U test.
eCRF = electronic Case Report Form; SD = standard deviation; U = Mann-Whitney U statistic
FIGURE 2: Comparison of mean diary scores between final eCRF
completers and non-completers.
Bar chart comparing participant-level mean Likert scores for time saving and decision support between those who
completed the final evaluation (n = 15) and those who did not (n = 13). Error bars represent standard deviation.
The Mann-Whitney U test did not detect statistically significant differences between the two groups for either time
saving (U = 107.0, p = 0.672) or decision support (U = 101.0, p = 0.886), though the small sample size limits the
ability to detect moderate differences.
eCRF = electronic Case Report Form; n.s. = not significant
Physician-perceived time savings and clinical reasoning support
The participant-level mean score for physician-perceived time saving was 4.27 out of 5 (SD = 0.76; 95% CI =
3.97-4.57), with 87.8% of diary entries indicating agreement or strong agreement. Physician-perceived
clinical decision support showed comparable results, with a mean of 4.16 (SD = 0.76; 95% CI = 3.86-4.45) and
85.6% agreement that the tool supported diagnostic or therapeutic reasoning. Table 3 presents the primary
outcome metrics with 95% CIs computed using both bootstrap resampling and t distribution methods.
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
5 of 15

---

<!-- Page 6 -->

Metric
Mean
SD
95% CI (bootstrap)
95% CI (t based)
Time saving
4.27
0.76
3.98–4.53
3.97–4.57
Decision support
4.16
0.76
3.87–4.43
3.86–4.45
TABLE 3: Summary of primary outcome metrics with confidence intervals.
N = 28 participants with at least one diary entry. Bootstrap CI computed using percentile resampling (10,000 iterations) at the participant level. Scores
measured on a five-point Likert scale (1 = strongly disagree, 5 = strongly agree).
SD = standard deviation; CI = confidence interval
Longitudinal stability
No significant temporal trend was detected across the five study days. Among the 10 participants who
completed all five days, the Friedman test showed no significant change over time for either time saving (χ²
= 2.43, p = 0.657) or decision support (χ² = 3.60, p = 0.463). Table 4 presents the day-by-day scores, and
Figure 3 illustrates the trend across the study period.
Day
n
Time, mean ± SD
SEM
Decision, mean ± SD
SEM
1
27
4.26 ± 1.02
0.20
4.07 ± 1.17
0.23
2
20
4.10 ± 1.17
0.26
3.85 ± 1.31
0.29
3
17
4.06 ± 1.14
0.28
4.06 ± 1.25
0.30
4
14
4.36 ± 0.50
0.13
4.14 ± 0.53
0.14
5
12
4.33 ± 0.65
0.19
4.25 ± 0.62
0.18
TABLE 4: Day-by-day scores across the study period.
n refers to the number of participants with diary entries on that day. Friedman test (n = 10 participants with all five days): time saving χ² = 2.43, p = 0.657;
decision support χ² = 3.60, p = 0.463.
SD = standard deviation; SEM = standard error of the mean
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
6 of 15

---

<!-- Page 7 -->

FIGURE 3: Mean Likert scores for time saving and decision support
across the five study days.
Mean daily Likert scores for physician-perceived time saving and decision support plotted across the five study
days. Error bars represent standard error of the mean. The number of respondents decreased from 27 on day one
to 12 on day five. The Friedman test, applied to the 10 participants with complete five-day data, showed no
significant change over time for either time saving (p = 0.657) or decision support (p = 0.463).
Figure 4 presents individual daily Likert scores for all 28 participants. The predominance of high scores
across the heatmap is consistent with the aggregate findings. Grey cells denote days on which no diary entry
was submitted.
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
7 of 15

---

<!-- Page 8 -->

FIGURE 4: Heatmap of individual daily Likert scores for time saving
(left) and decision support (right).
Individual-level Likert scores for all 28 participants across the five study days. Rows represent participants, sorted
by mean score from the highest (top) to the lowest (bottom). Columns represent study days. Green cells indicate
agreement (scores 4–5), yellow indicates neutral responses (score 3), and red indicates disagreement (scores 1–
2). Grey cells denote days on which no diary entry was submitted. The predominance of green across both panels
is consistent with the high aggregate scores reported in Table 3.
Variable analysis and correlations
Associations between participant characteristics and physician-perceived utility were examined using
Spearman’s rank correlation coefficient. An inverse correlation between years of practice and physician-perceived decision support did not reach statistical significance (ρ = −0.381, p = 0.055, n = 26); the moderate
effect size suggests a trend warranting investigation in larger samples. The corresponding correlation with
time saving was weaker (ρ = −0.182, p = 0.375). Junior physicians and students tended to report higher
perceived benefit, consistent with a trend suggested by the moderate effect size, though this did not reach
statistical significance and requires confirmation in larger samples. These associations are illustrated in
Figure 5.
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
8 of 15

---

<!-- Page 9 -->

FIGURE 5: Scatter plots showing the relationship between years of
practice and perceived value.
Participant-level mean scores for time saving (left) and decision support (right) plotted against years of practice
category. Each point represents one participant; larger diamond markers indicate the group mean for each
experience category. Spearman’s rank correlation coefficients are annotated on each panel. The association
between years of practice and perceived decision support showed a moderate inverse correlation that did not
reach statistical significance (ρ = −0.381, p = 0.055, n = 26). The corresponding correlation with time saving was
weaker and non-significant (ρ = −0.182, p = 0.375).
No association was found between self-reported technology comfort and physician-perceived time saving (ρ
= 0.060, p = 0.771, n = 26), suggesting that the interface was accessible regardless of prior technology
proficiency.
Net Promoter Score and general satisfaction
Among the 16 participants who completed the final evaluation, DR. INFO achieved an NPS of 81.2 (95% CI =
62.5-100.0), with 81% classified as Promoters (scores 9 to 10), 19% as Passives (scores 7 to 8), and no
Detractors (scores 0 to 6) [20]. For general reference, industry benchmarks place the average NPS for
healthcare and technology sectors between 30 and 50 [20], but direct comparison is not warranted given the
differences in sample size and selection. Figure 6 shows the distribution of NPS scores and the sensitivity
analysis results.
FIGURE 6: Distribution of NPS scores and sensitivity analysis.
(a) Distribution of NPS responses among the 16 participants who completed the final evaluation. Scores of 9–10
are classified as Promoters (81%), 7–8 as Passives (19%), and 0–6 as Detractors (0%). No detractors were
identified. (b) Sensitivity analysis showing the resulting NPS under four assumptions for the 13 non-respondents:
observed data only (NPS = 81.2), all assigned as Passives (NPS = 44.8), all assigned as mild Detractors (NPS =
0.0), and all assigned as strong Detractors (NPS = 0.0). As all scores in the Detractor range (0–6) produce the
same NPS classification, both Detractor scenarios yield an NPS of 0.0. These are combined as a single scenario
in Table 5.
NPS = Net Promoter Score
However, given that only 55% of participants completed the final form, we conducted a sensitivity analysis
to assess the robustness of this finding. The 13 non-respondents with diary data were assigned hypothetical
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
9 of 15

---

<!-- Page 10 -->

scores under two increasingly conservative scenarios. NPS classifies scores 0-6 as Detractors. Because NPS is
calculated as %Promoters − %Detractors (without weighting by score magnitude), all scores within the
Detractor range (whether 0 or 5) yield the same NPS. Table 5 presents the resulting NPS under each scenario.
Scenario
Assumed non-responder score
Resulting NPS
Observed (n = 16 only)
--
81.2
All non-responders Passive
7 (Passive range)
44.8
All non-responders Detractor
0–6 (any Detractor score)*
0.0
TABLE 5: NPS sensitivity analysis under different assumptions for non-respondents (n = 13 with
diary data).
Observed NPS based on 16 respondents who completed the final eCRF. Sensitivity scenarios applied to the 13 non-respondents who submitted diary
entries but did not complete the final evaluation.
*: Any score in the 0–6 range yields the same NPS classification.
NPS = Net Promoter Score; eCRF = electronic Case Report Form
The attrition analysis provides preliminary context for interpreting the NPS in light of the 45% non-completion of the final evaluation, though the sample size is insufficient to establish equivalence between
respondents and non-respondents. Under the conservative assumption that all non-respondents were
Passives, the NPS would remain positive at 44.8.
Subgroup analysis by clinical role
Physician-perceived scores were positive across career stages, with higher mean values observed among
students and residents. Given that subgroup sizes ranged from n = 1 to n = 12, formal statistical comparison
across roles was not performed [18]. Table 6 presents the descriptive scores by clinical role, and Figure 7
illustrates the distribution.
Role
n
Time saving
Decision support
Primary use cases
Medical Student
4
4.70 ± 0.48
4.75 ± 0.50
Individual study, case preparation
Resident
6
4.44 ± 0.37
4.43 ± 0.45
Guidelines, drug dosing, differentials
Attending Physician
12
4.03 ± 0.99
3.94 ± 0.72
Complex cases, multimorbidity
Consultant
3
4.11 ± 0.84
4.06 ± 0.92
Teaching, case review, infographics
Head of Service
1
4.40
2.40
Decision support, bibliography
TABLE 6: Subgroup analysis of perceived value by clinical role.
N = 26. Values reported as mean ± SD. Time saving and decision support scored on five-point Likert scales (1 = strongly disagree, 5 = strongly agree).
SD = standard deviation
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
10 of 15

---

<!-- Page 11 -->

FIGURE 7: Frequency of clinical use case categories reported by
participants across all diary entries.
Frequency with which each clinical use case category was selected across all 90 diary entries. Treatment advice
(n = 47) and disease details and differential diagnosis (n = 46) were the most commonly reported use cases,
followed by medication details (n = 36), diagnosis (n = 36), and individual study (n = 31). Less frequently reported
categories included consultation with patients (n = 22), exam preparation (n = 16), and emergency room use (n =
13). Participants could select multiple categories per diary entry.
One Head of Service participant rated decision support at 2.40/5 while rating time saving at 4.40/5, but this
represents a single participant and cannot be generalized.
Clinical use case patterns
Reported use cases spanned a broad range of clinical scenarios. The most frequently selected categories were
treatment advice (n = 47), disease details and differential diagnosis (n = 46), medication details (n = 36),
diagnosis (n = 36), and individual study (n = 31), the latter primarily reported by medical students and
residents. Figure 7 presents the full distribution of use case categories.
Qualitative feedback analysis
Content analysis of the 16 open-ended responses regarding areas for improvement identified five recurrent
themes. The most frequently cited concern was response latency (50%), followed by insufficient specificity of
answers (38%) and limitations in understanding nuanced clinical queries (25%). Figure 8 presents the full
breakdown of these themes.
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
11 of 15

---

<!-- Page 12 -->

FIGURE 8: Content analysis of participant feedback on areas for
improvement.
Frequency of themes identified from content analysis of the 16 open-ended responses to the question “What did
you like least about DR. INFO? What could be improved?” Response time and speed was the most frequently
cited concern (8/16, 50%), followed by answers being too general or superficial (6/16, 38%), prompt
understanding limitations (4/16, 25%), need for images and visual aids (2/16, 12%), inability to handle follow-up
prompts (1/16, 6%), and guideline currency concerns (1/16, 6%).
Discussion
Several features of the study population provide important context for interpreting these findings. First, 96%
of the 26 participants with baseline data were already frequent users of established clinical decision-support
tools (e.g., UpToDate, Amboss, BMJ Best Practice). The high ratings, therefore, came from participants
accustomed to such resources, not from users encountering AI-assisted tools for the first time.
Second, the mean time-saving score of 4.27/5 (95% CI = 3.97-4.57) was reported by physicians who already
had established workflows with comparable tools. This study did not directly compare DR. INFO against
specific alternatives; the ratings reflect perceived utility rather than measured incremental performance. A
recent evaluation of OpenEvidence, another AI clinical decision-support platform, reported physician
satisfaction scores of 3.60 ± 0.38 out of 4 across common primary care conditions, with the platform
primarily reinforcing rather than modifying clinical plans [21].
Third, no participant reported using clinical decision-support tools less than weekly, indicating that the
cohort was well-positioned to evaluate whether an AI clinical assistant adds practical value to an already
digitally supported workflow.
Technology comfort was not associated with perceived time saving (Spearman ρ = 0.060, p = 0.771).
Satisfaction scores remained stable across the five-day study window (Friedman test: time saving p = 0.657,
decision support p = 0.463), though the short duration and low statistical power (n = 10) limit this
observation. This stability should not be interpreted as evidence that a novelty effect can be excluded over
longer timeframes.
Response latency was the most frequently cited concern (50% of respondents). This reflects the additional
processing time required when the system retrieves and verifies information from multiple sources before
generating a response. Subsequent development iterations have targeted response time reduction.
Perceived value was observed across diverse clinical contexts, from chronic disease management in primary
care to acute hospital scenarios. A scoping review of AI-based clinical decision-support systems in primary
care found promising outcomes for clinical management and workload reduction, though implementation
remained influenced by physician perceptions and cultural context [22]. Given that several role-based
subgroups contained fewer than five participants, these data are presented descriptively (Table 6) rather
than through formal statistical comparison. The distribution of participant-level means (interquartile range
(IQR) = 4.0-5.0 for both metrics) suggested that positive ratings were broadly distributed rather than driven
by a small number of outliers. Together with the absence of an association between technology comfort and
perceived utility (ρ = 0.060, p = 0.771), these findings suggest that the tool was accessible and useful across
career stages and technical backgrounds.
Beyond latency, 38% of respondents cited insufficient specificity of answers, and 25% noted limitations in
understanding complex clinical queries. These areas have been prioritized for subsequent development
iterations. High overall satisfaction scores alongside specific criticisms in the open-ended responses are not
contradictory. The Likert items assessed general satisfaction, whereas the open-ended question directly
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
12 of 15

---

<!-- Page 13 -->

asked participants what they liked least, naturally eliciting improvement suggestions even from satisfied
users.
Attrition and potential bias
With only 55% of participants completing the final evaluation, selective dropout may have biased the results.
The attrition analysis showed comparable diary scores between completers and non-completers (p = 0.672
and p = 0.886), and the NPS sensitivity analysis yielded a score of 44.8 when all non-respondents were
assumed to be Passives, and 0.0 when assumed to be Detractors (Table 5). These observations suggest the
two groups were similar, but the sample size does not allow formal equivalence testing, and selective dropout
cannot be excluded.
Broader implications: time efficiency and cognitive load
Although this study did not directly measure burnout or administrative workload, the high proportion of
entries reporting perceived time efficiency (87.8%) may have implications for clinical workflow. Physician
burnout has been consistently linked to administrative burden and cognitive overload [2,3], and emerging
evidence suggests that AI-based clinical assistants may help reduce information-seeking time [23]. Causal
relationships cannot be inferred from this pilot, and future studies should incorporate validated burnout and
cognitive load instruments to examine these outcomes more rigorously.
The inverse correlation between seniority and perceived decision support (ρ = -0.381, p = 0.055), although
not statistically significant, suggests that the tool may be particularly useful in medical education and
residency training, where rapid access to guideline-based information directly supports learning. A
systematic review encompassing 60 studies across 39 countries found that over 60% of physicians and
medical students reported positive attitudes toward clinical AI, with younger physicians and medical
students generally expressing greater openness [24]. For senior physicians, the perceived value appears to
center on verification and rapid cross-referencing against current evidence. Notably, treatment-related
queries were the most frequently reported use case (Figure 7), consistent with the clinical orientation of the
cohort. This pattern highlights why prospective accuracy verification of AI-generated clinical content is
needed.
Limitations
Several limitations should be acknowledged. First, and most significantly, the study did not include
independent verification of the clinical accuracy of DR. INFO’s responses. Physician satisfaction does not
constitute evidence of clinical correctness, and in the context of AI hallucinations, outputs that appear
credible but are factually incorrect represent a genuine patient safety concern. Although the companion
HealthBench evaluation [14] provides preliminary accuracy data across the 1,000-case Hard subset,
benchmark performance does not substitute for verification of the specific responses generated during this
pilot. Prospective accuracy auditing of real-world clinical queries by independent clinical experts is a
necessary next step.
Second, this was a single-arm pilot study without a comparator group, and all outcomes reflect physician
perceptions captured through self-administered Likert scales. The findings cannot be attributed specifically
to DR. INFO versus contextual factors, and social desirability or expectancy effects cannot be excluded. The
five-day observation period was sufficient to assess initial acceptability, but it cannot rule out novelty
effects over longer timeframes.
Third, the use of five-point Likert scales, combined with high baseline satisfaction, may have produced
ceiling effects that limit the ability to distinguish between degrees of positive perception. Future studies
should consider wider response scales.
Fourth, all participants were recruited from Portuguese healthcare institutions, and the sample consisted
predominantly of physicians already experienced with clinical decision-support tools. The small sample size
(29 participants), single-country recruitment, and high baseline digital adoption constrain the
generalizability of these findings.
Conclusions
In this prospective pilot study of 29 participants involving physicians and medical students, DR. INFO was
rated positively for both time efficiency and clinical decision support, with scores stable within the five-day
study window and an NPS of 81.2 among the 16 participants who completed the final evaluation. Sensitivity
analysis indicated the NPS remained positive (44.8) under conservative non-response assumptions. These
findings reflect physician perceptions rather than objective clinical impact and are hypothesis-generating.
Ratings were consistent across clinical roles and independent of prior technology proficiency, with a non-significant trend toward higher perceived decision support among junior participants. Participant feedback
identified response latency and answer specificity as the primary areas for improvement. This pilot did not
include independent verification of the clinical accuracy of DR. INFO’s responses, and prospective accuracy
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
13 of 15

---

<!-- Page 14 -->

auditing of real-world clinical queries remains a necessary next step. Larger controlled studies with
objective performance measures, accuracy verification, and recruitment across multiple centers are needed
to determine whether these perceived benefits lead to measurable clinical impact.
Additional Information
Author Contributions
All authors have reviewed the final version to be published and agreed to be accountable for all aspects of the
work.
Concept and design:  Valentine Emmanuel Gnanapragasam, Sandhanakrishnan Ravichandran, Miguel
Romano, Rogério Corga da Silva, Shivesh Kumar, Michiel Van der Heijden, Olivier Fail, Tiago Mendes, Marta
Isidoro
Acquisition, analysis, or interpretation of data:  Valentine Emmanuel Gnanapragasam,
Sandhanakrishnan Ravichandran, Miguel Romano, Rogério Corga da Silva, Shivesh Kumar, Tiago Mendes,
Marta Isidoro
Drafting of the manuscript:  Valentine Emmanuel Gnanapragasam, Sandhanakrishnan Ravichandran,
Miguel Romano, Rogério Corga da Silva, Shivesh Kumar, Michiel Van der Heijden, Olivier Fail
Critical review of the manuscript for important intellectual content:  Valentine Emmanuel
Gnanapragasam, Sandhanakrishnan Ravichandran, Miguel Romano, Rogério Corga da Silva, Shivesh Kumar,
Michiel Van der Heijden, Olivier Fail, Tiago Mendes, Marta Isidoro
Supervision:  Valentine Emmanuel Gnanapragasam, Sandhanakrishnan Ravichandran, Miguel Romano,
Rogério Corga da Silva, Michiel Van der Heijden, Olivier Fail, Tiago Mendes
Disclosures
Human subjects: Informed consent for treatment and open access publication was obtained or waived by all
participants in this study. Animal subjects: All authors have confirmed that this study did not involve
animal subjects or tissue. Conflicts of interest: In compliance with the ICMJE uniform disclosure form, all
authors declare the following: Payment/services info: All authors have declared that no financial support
was received from any organization for the submitted work. Financial relationships: Rogério Corga da
Silva, Miguel Romano, Tiago Mendes, Marta Isidoro, Sandhanakrishnan Ravichandran, Shivesh Kumar,
Michiel Van der Heijden, Olivier Fail, Valentine Emmanuel Gnanapragasam declare(s) employment from
Synduct GmbH. All authors are affiliated with Synduct GmbH, the developer of DR. INFO. Valentine
Emmanuel Gnanapragasam, Olivier Fail, Michiel Van der Heijden, Rogério Corga da Silva, and Miguel
Romano are co-founders of the company, with Rogério Corga da Silva and Miguel Romano additionally
serving as Medical Officers. Sandhanakrishnan Ravichandran and Shivesh Kumar are founding engineers,
and Tiago Mendes and Marta Isidoro serve as medical advisors. Other relationships: All authors have
declared that there are no other relationships or activities that could appear to have influenced the
submitted work.
Acknowledgements
We gratefully acknowledge the technical support provided by Sonu Kumar and Kritika Singh. We also thank
all participating clinicians for their time and candid feedback throughout the study.
References
1. 
Liu S, McCoy AB, Wright A: Improving large language model applications in biomedicine with retrieval-augmented generation: a systematic review, meta-analysis, and clinical development guidelines. J Am Med
Inform Assoc. 2025, 32:605-15. 10.1093/jamia/ocaf008
2. 
Berg S: Doctors work fewer hours, but the EHR still follows them home . (2025). Accessed: March 23, 2026:
https://www.ama-assn.org/practice-management/physician-health/doctors-work-fewer-hours-ehr-still-follows-them-home.
3. 
Shanafelt TD, West CP, Sinsky C, et al.: Changes in burnout and satisfaction with work-life integration in
physicians and the general US working population between 2011 and 2023. Mayo Clin Proc. 2025, 100:1142-58. 10.1016/j.mayocp.2024.11.031
4. 
Stanford HAI: Stanford develops real-world benchmarks for healthcare AI agents . (2025). Accessed: March
23, 2026: https://hai.stanford.edu/news/stanford-develops-real-world-benchmarks-for-healthcare-ai-agents.
5. 
Singhal K, Tu T, Gottweis J, et al.: Toward expert-level medical question answering with large language
models. Nat Med. 2025, 31:943-50. 10.1038/s41591-024-03423-7
6. 
Ayers JW, Poliak A, Dredze M, et al.: Comparing physician and artificial intelligence chatbot responses to
patient questions posted to a public social media forum. JAMA Intern Med. 2023, 183:589-96.
10.1001/jamainternmed.2023.1838
7. 
Thirunavukarasu AJ, Ting DS, Elangovan K, Gutierrez L, Tan TF, Ting DS: Large language models in
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
14 of 15

---

<!-- Page 15 -->

medicine. Nat Med. 2023, 29:1930-40. 10.1038/s41591-023-02448-8
8. 
Goh E, Gallo R, Hom J, et al.: Large language model influence on diagnostic reasoning: a randomized clinical
trial. JAMA Netw Open. 2024, 7:e2440969. 10.1001/jamanetworkopen.2024.40969
9. 
Rao A, Pang M, Kim J, et al.: Assessing the utility of ChatGPT throughout the entire clinical workflow:
development and usability study. J Med Internet Res. 2023, 25:e48659. 10.2196/48659
10. 
Omar M, Agbareia R, Glicksberg BS, Nadkarni GN, Klang E: Benchmarking the confidence of large language
models in answering clinical questions: cross-sectional evaluation study. JMIR Med Inform. 2025,
13:e66917. 10.2196/66917
11. 
COMPETE 2030: Portugal lidera saude digital na Uniao Europeia . (2024). Accessed: March 23, 2026:
https://www.compete2030.gov.pt/comunicacao/portugal-lidera-saude-digital-na-uniao-europeia/.
12. 
Servicos Partilhados do Ministerio da Saude (SPMS), EPE: Inteligencia artificial na saude em Portugal:
regulamentacao, impactos e perspetivas de futuro. (2025). Accessed: March 23, 2026:
https://www.spms.min-saude.pt/wp-content/uploads/2025/03/White-Paper_Inteligencia-Artificial-na-Saude-em-Portugal_-Fi....
13. 
OpenAI: Introducing HealthBench. (2025). Accessed: March 23, 2026:
https://openai.com/index/healthbench/.
14. 
Ravichandran S, Kumar S, Corga Da Silva R, et al.: OpenAI's HealthBench in action: evaluating an LLM-based medical assistant on realistic clinical queries. arXiv. 2025, 10.48550/arXiv.2509.02594
15. 
Thabane L, Ma J, Chu R, et al.: A tutorial on pilot studies: the what, why and how . BMC Med Res Methodol.
2010, 10:1. 10.1186/1471-2288-10-1
16. 
Sullivan GM, Artino AR Jr: Analyzing and interpreting data from likert-type scales. J Grad Med Educ. 2013,
5:541-2. 10.4300/JGME-5-4-18
17. 
Reichheld FF: The one number you need to grow . Harv Bus Rev. 2003, 81:46-54, 124.
18. 
Siegel S, Castellan NJ Jr: Nonparametric Statistics for the Behavioral Sciences . McGraw-Hill, New York, NY;
1988.
19. 
Lei n.º 21/2014 de 16 de abril: Aprova a lei da investigação clínica . (2014). Accessed: March 23, 2026:
https://diariodarepublica.pt/dr/detalhe/lei/21-2014-25344024.
20. 
Kurasinska L: NPS benchmarks for 2025: good net promoter scores by industry . (2025). Accessed: March 23,
2026: https://survicate.com/nps-benchmarks/.
21. 
Hurt RT, Stephenson CR, Gilman EA, et al.: The use of an artificial intelligence platform OpenEvidence to
augment clinical decision-making for primary care physicians. J Prim Care Community Health. 2025,
16:21501319251332215. 10.1177/21501319251332215
22. 
Gomez-Cabello CA, Borna S, Pressman S, Haider SA, Haider CR, Forte AJ: Artificial-intelligence-based
clinical decision support systems in primary care: a scoping review of current clinical implementations. Eur
J Investig Health Psychol Educ. 2024, 14:685-98. 10.3390/ejihpe14030045
23. 
O'Reilly KB: How much can ambient AI scribes help cut doctor burnout? . (2025). Accessed: March 23, 2026:
https://www.ama-assn.org/practice-management/physician-health/how-much-can-ambient-ai-scribes-help-cut-doctor-burnout.
24. 
Chen M, Zhang B, Cai Z, et al.: Acceptance of clinical artificial intelligence among physicians and medical
students: a systematic review with cross-sectional survey. Front Med (Lausanne). 2022, 9:990604.
10.3389/fmed.2022.990604
 
2026 Corga da Silva et al. Cureus 18(4): e107449. DOI 10.7759/cureus.107449
15 of 15

---
