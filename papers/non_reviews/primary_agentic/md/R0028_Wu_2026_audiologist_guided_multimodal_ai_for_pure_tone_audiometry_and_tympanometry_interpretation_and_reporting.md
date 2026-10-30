---
title: "Audiologist-Guided Multimodal AI for Pure-Tone Audiometry and Tympanometry Interpretation and Reporting."
first_author: "Wu"
year: 2026
doi: "10.1007/s10916-026-02463-5"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0028_Wu_2026_audiologist_guided_multimodal_ai_for_pure_tone_audiometry_and_tympanometry_interpretation_and_reporting.pdf"
total_pages: 11
---

# Audiologist-Guided Multimodal AI for Pure-Tone Audiometry and Tympanometry Interpretation and Reporting.

**Authors/First Author:** Wu  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1007/s10916-026-02463-5  
**Source PDF:** [R0028_Wu_2026_audiologist_guided_multimodal_ai_for_pure_tone_audiometry_and_tympanometry_interpretation_and_reporting.pdf](../pdf/R0028_Wu_2026_audiologist_guided_multimodal_ai_for_pure_tone_audiometry_and_tympanometry_interpretation_and_reporting.pdf)

---

<!-- Page 1 -->

RESEARCH
Journal of Medical Systems          (2026) 50:140 
https://doi.org/10.1007/s10916-026-02463-5
	 Shangqiguo Wang
sqgwang@hku.hk
	 Xiaoli Shen
shenxiaoli0574@outlook.com
1	
Department of Otolaryngology-Head and Neck Surgery, 
Ningbo Hospital of Integrated Traditional Chinese and 
Western Medicine, Ningbo, China
2	
School of TCM and Pharmacology Health and Early 
Childhood Care, Ningbo College of Health Sciences, 
Ningbo, China
3	
Orka Health Limited, Hong Kong, Hong Kong SAR, China
4	
Department of Special Education and Counselling, The 
Education University of Hong Kong, Hong Kong, Hong 
Kong SAR, China
5	
Department of Otorhinolaryngology, Ningbo Yinzhou 
District No.3 Hospital, Ningbo, China
6	
Department of Otolaryngology, The Third People’s Hospital 
of Zhengzhou, Zhengzhou, China
7	
Faculty of Education, The University of Hong Kong, Hong 
Kong, Hong Kong SAR, China
Abstract
Multimodal artificial intelligence (AI) could support audiology reporting, but an end-to-end score can obscure whether 
errors arise from image transcription, specialty-rule execution, or communication. We evaluated these as separate modules 
in 155 de-identified outpatient records representing 151 patients. In Module 1, schema-only and audiologist-skill prompts 
were compared in 50 development records; the locked skill was then tested with a Codex GPT5.5 agentic workflow in 
101 independent patients. A post hoc robustness analysis tested matched schema-only and skill-assisted direct-API condi­
tions with DeepSeek-V4-Flash-Vision-Exp in the same 101 patients. The skill increased hearing-loss-type agreement from 
85.0% to 94.0% and acoustic-reflex agreement from 70.4% to 98.4% in development. Codex validation yielded 1809/1820 
(99.4%) exact numeric thresholds, but only 9/15 (60.0%) no-response entries were correct. In the DeepSeek robustness 
analysis, the skill increased type agreement from 37.6% to 70.3%, while exact numeric-threshold agreement remained 
72.1% and no-response agreement remained 0%. In Module 2, AI workflows received adjudicated structured values, not 
Module 1 outputs. After two audiologists refined reports using 60 records, 91 independent patients were evaluated. All 
25 rule-derived fields were correct in 91/91 Codex and 87/91 DeepSeek cases; both audiologists rated all Chinese reports 
accurate or basically accurate. These were different operational workflows, not a matched foundation-model comparison. 
The findings support prospective evaluation of modular, auditable clinician assistance, not autonomous diagnosis, end-to-end performance, or patient usability.
Keywords  Artificial intelligence · Clinical decision support · Large language models · Pure-tone audiometry · 
Tympanometry · Patient communication
Received: 22 July 2026 / Accepted: 17 September 2026
© The Author(s) 2026
Audiologist-Guided Multimodal AI for Pure-Tone Audiometry and 
Tympanometry Interpretation and Reporting
Xia Wu1 · Xiaoli Shen2
 · Changgeng Mo3,4 · Shengyan Shao5 · Jie Wang6 · Shangqiguo Wang7
tympanogram curves and measurements, acoustic-reflex 
screening, history, and otoscopy. The same evidence must 
then be communicated differently to clinicians and patients. 
Hearing-health materials often exceed recommended read­
ing levels [1], and limited health literacy can coexist with 
hearing loss in older adults [2]. LLM-assisted rewriting may 
Introduction
Pure-tone audiometry (PTA) and tympanometry under­
pin hearing-loss and middle-ear assessment. Interpretation 
integrates frequency-specific air- and bone-conduction 
thresholds, masking, no response, air-bone gaps (ABGs),

---

<!-- Page 2 -->

1 3
  140 
 
Page 2 of 11
Journal of Medical Systems          (2026) 50:140 
improve readability [3], clinician-developed plain-language 
material offers one communication model [4], and further 
LLM evaluation reinforces the need to preserve clinical 
meaning [5].
AI research in audiology spans automated assessment 
[6, 7], professional-knowledge LLM tasks [8, 9], and chat­
bot performance sensitive to model recency and prompt­
ing [10]. Chinese audiologists viewed AI as an auxiliary 
tool: routine work could be accelerated, but communica­
tion, judgment, and oversight should remain clinician-led 
[11]. Repeatability and evaluator-dependent performance 
have been studied [12, 13]. Purpose-built systems address 
audiogram classification [14] and digitization [15, 16], 
while a complementary classification system illustrates the 
downstream categorization task [17]. Population analyses 
also showed that better-ear PTA4 can miss high-frequency 
and asymmetric patterns, supporting full-frequency review 
rather than reliance on one average [18]. Separate work 
predicts middle-ear disease from tympanometric data [19, 
20]. Recent multimodal LLM studies reported incom­
plete audiogram severity and type accuracy and did not 
support autonomous diagnosis [21, 22]. AUDIOLOGY­
BENCH likewise found that audiometric numerical inter­
pretation lagged recommendation generation and that 
task type explained more variation than model selection 
[23]. A plausible answer can conflate visual extraction, 
arithmetic, specialty conventions, clinical synthesis, and 
communication.
Thresholds can be checked cell by cell, derived catego­
ries against explicit rules, and narrative reports by human 
judgment. Separation permits task-specific reference stan­
dards and exposes errors hidden by an end-to-end score. 
Prompt development also varies performance, yet 136 of 
137 health-advice chatbot studies omitted a prompt-engi­
neering phase [24]. Medical-imaging AI guidance calls for 
transparent data provenance, index-test specification, and 
error analysis [25, 26]. Clinical and chatbot guidance also 
emphasizes human oversight and reproducible prompt and 
evaluation details [27, 28].
We therefore developed and internally evaluated two 
separate modules: (1) schema-only versus audiologist-guided transcription and interpretation of PTA and tympa­
nometry images, followed by a locked test in independent 
patients and a post hoc cross-model robustness analy­
sis; and (2) rule conformance and Chinese professional 
and patient-facing reporting from adjudicated structured 
inputs. We asked where explicit audiology guidance added 
value, whether its effects transferred across visual-model 
implementations, and which residual errors limited clini­
cal readiness.
Methods
Study Design, Cohort, Ethics, and Governance
This retrospective component-level development study used 
158 outpatient audiology encounters collected from Decem­
ber 2024 through March 2025 at Ningbo Hospital of Inte­
grated Traditional Chinese and Western Medicine, China. 
Eligibility required bilateral air-conduction PTA3 and pro­
fessional tympanogram classifications. Three encounters 
were ineligible, leaving 155 records. A secure identifier 
audit found four patients with two encounters; retaining the 
earliest eligible encounter yielded 151 independent patients 
(302 ears). Patient independence was separately enforced in 
each final analysis (Fig. 1; Table 1). All eligible records were 
used without a hypothesis-based sample-size calculation.  
Direct identifiers were used only for the secure duplicate 
audit and were removed before access by human research 
evaluators or AI systems. De-identified context could 
include age, sex, chief complaint, history, and physical or 
otoscopic findings; clinic diagnoses were withheld. Ethics 
approval was obtained from the Human Research Ethics 
Committee of the University of Hong Kong (EA260116) and 
the Ethics Committee of Ningbo Hospital of Integrated Tra­
ditional Chinese and Western Medicine (YJ260720192039). 
Individual patient consent was waived for retrospective sec­
ondary use under hospital governance. Expert and lay raters 
gave written informed consent.
Data Preparation and Reference Standards
PTA used an Otometrics Madsen Astera² audiometer and 
tympanometry a Madsen Zodiac. Separate de-identified 
files were rendered at 300 dpi; fixed crops retained axes, 
legends, symbols, measurements, and reflex fields. In the 
independent-patient Module 1 set, eight cases required 
the nearest historical separate file. The two PTA files were 
each 7 days before the index encounter; six tympanom­
etry files were 6 days, 8 days, approximately 1.5 months, 3 
months, 3 months, and 1.5 years earlier (combined median 
approximately 26.5 days; range, 6 days to approximately 18 
months). Sensitivity analyses excluded fallback cases.
Two trained transcribers independently entered air- and 
bone-conduction thresholds, N/NR, tympanometry mea­
surements, printed curve types, and acoustic-reflex findings 
while masked to each other and clinic labels. Disagreements 
were adjudicated from the clearest source. Two audiologists 
with 13 and 16 years of clinical experience independently 
classified curves; they agreed in 296/300 dually classified 
ears (98.7%; Cohen kappa, 0.979), and jointly adjudicated

---

<!-- Page 3 -->

1 3
Page 3 of 11 
  140 
Journal of Medical Systems          (2026) 50:140 
four disagreements and two singly classified ears. Printed 
and professional curve types remained distinct (Online 
Resource 1, Table S9).
Thresholds followed the 5-dB HL convention [29]. PTA3 
averaged 500, 1000, and 2000 Hz; PTA4 added 4000 Hz. A 
comparable ABG pair used air- and bone-conduction values 
from the same ear and nominal frequency with unambigu­
ous ear and masking assignment. Measured responses were 
used directly; clear N/NR could contribute only through 
the prespecified maximum-output-plus-5-dB lower-bound 
rule. Blank, crossed-out or superseded marks, and uncertain 
symbols were excluded. The prespecified study/local rule 
defined a meaningful ABG as at least two comparable fre­
quencies with either two gaps > = 15 dB or a mean across 
all comparable frequencies > = 15 dB; it was informed by 
clinical convention rather than copied from an external 
guideline.
Professional A/As/Ad/B/C classification was an expert-consensus, non-rule-based reference standard. The audi­
ologists integrated curve morphology, peak location, static 
admittance/compliance, and ear-canal volume [30]. Type A 
had a distinct peak near atmospheric pressure; As and Ad 
retained a peak but showed relatively shallow and hyper­
compliant patterns, respectively; B lacked a distinct peak 
and was interpreted with ear-canal volume; and C had a 
distinct negative-pressure peak. No universal numerical 
cutoffs were imposed. Borderline or discordant patterns 
were jointly reviewed to reach consensus, and the adju­
dicated research label did not imply that clinical retesting 
was unnecessary.
Fig. 1  Study workflow, cohort allocation, and component-level evalua­
tion. The cohort line shows derivation from 158 encounters to 155 eli­
gible records representing 151 unique patients. Panel a shows Module 
1: 50 development records compared schema-only and skill-assisted 
prompting before the standard skill was locked. The compact split-and-rejoin branch contains the locked Codex agentic evaluation in 101 
independent patients and the post hoc matched DeepSeek schema-only versus skill-assisted API analysis in the same patients; both were 
scored against the adjudicated reference. Panel b shows Module 2: 
reporting workflows received adjudicated structured inputs rather than 
Module 1 predictions; 60 records informed refinement, 91 indepen­
dent patients entered formal expert evaluation, and the dashed offshoot 
identifies the earlier pre-refinement lay comparison in 48 patients. The 
modules were not connected in an end-to-end test

---

<!-- Page 4 -->

1 3
  140 
 
Page 4 of 11
Journal of Medical Systems          (2026) 50:140 
Air-conduction PTA3 categories were < = 25 dB HL, 
26–40, 41–55, 56–70, 71–90, and > 90 for normal/near-normal through profound loss. Conductive, mixed, and 
sensorineural categories combined air-conduction PTA3, 
bone-conduction PTA3, and ABG; insufficient bone data 
produced indeterminate. In clinic files, N or NR both meant 
no response at the frequency-specific maximum output; 
neither meant not tested. Cell-level N/NR remained non­
numeric; only lower-bound PTA3/PTA4, degree, ABG, and 
type derivation used frequency-specific maximum output 
plus 5 dB. Blank meant missing or not measured. Under the 
local 95-dB HL reflex screen, an uncancelled 95 was pres­
ent, N/NR or a cancelled 95 was absent, and blank/unread­
able was missing. Full operational rules and output limits 
are in Online Resource 1, Table S10.
Module 1: Image Transcription and Interpretation
The audiologist skill was developed by prompt and process 
engineering, not fine-tuning. Early errors included non-5-dB thresholds, incorrect degree boundaries, conductive-component overcalling, insufficient bone evidence treated 
as a negative ABG, and cancelled 95-dB reflex marks read 
as present. Compact, standard, and detailed skills were 
compared; the standard version retained all edge rules with 
fewer tokens (Online Resource 1, Table S1). It required a 
fixed sequence: verify image and ear, inspect axes and leg­
end, assign air/bone and masked/unmasked symbols, tran­
scribe before calculation, preserve N/NR, then derive and 
cross-check. Masking was ambiguous when symbol, color, 
overlap, cancellation, or legend information did not permit 
unambiguous ear, masked/unmasked, and final-threshold 
assignment. The prompt then excluded that mark from ABG 
comparison; this was an abstention rule, not a separately 
trained or validated detector.
Fifty development records compared the same output 
schema without specialty rules against the standard skill in 
isolated Codex tasks. Development errors prompted final 
clarifications on bone-conduction sufficiency, conservative 
classification with incomplete bone data, and 500-Hz reflex 
calls; the skill was then locked. On July 7, 2026, each of 
105 residual records underwent one isolated Codex GPT5.5 
agent inference. After prespecified deduplication, 101 
patients formed the held-out test set. Session logs confirmed 
access only to the corresponding image pair, without refer­
ence or scoring files. The exact model snapshot and sam­
pling parameters were unavailable.
On August 30, 2026, the experimental deepseek/deep­
seek-v4-flash-vision-exp was used for a post hoc cross-model robustness analysis on the same 105 records and 
prespecified 101-patient subset. Matched direct-API arms 
used schema only or the locked skill, temperature 0, dis­
abled reasoning, and JSON output. Two skill-arm responses 
truncated at 6,000 tokens were retried once with only the 
output ceiling increased to 12,000. This analysis tested 
skill portability within one API model; Codex remained a 
descriptive agentic-workflow benchmark.
Module 2: Structured Interpretation and Reporting
Module 2 did not consume Module 1 outputs. Both work­
flows received de-identified context and adjudicated thresh­
olds, no-response flags, tympanometry measurements, 
printed/professional curve types, and reflex entries. They 
received neither images nor clinic labels nor precomputed 
PTA, ABG, degree, type, laterality, or cross-check fields. 
Table 1  Study modules, inputs, AI conditions, reference standards, and analytic samples
Study phase
Purpose and input
AI condition(s)
Reference/evaluation
Analytic 
sample
Module 1 development
Separate PTA and tympa­
nometry images
Codex schema only; Codex plus 
audiologist skill
Adjudicated cell-, ear-, and 
patient-level reference
50 records
Module 1 locked held-out test Same image inputs
Codex GPT5.5 agentic workflow 
plus locked skill
Same adjudicated reference
101 indepen­
dent patients
Module 1 post hoc cross-model robustness
Same image inputs and 
response schema
DeepSeek vision direct API, 
schema only; same API plus 
locked skill
Same adjudicated reference
101 indepen­
dent patients
Module 2 refinement
Structured adjudicated values 
and de-identified context; no 
images
Codex and DeepSeek reporting 
workflows
Formative feedback from 
two audiologists
60 records
Module 2 formal evaluation
Same structured inputs; no 
Module 1 outputs
Codex GPT5.5 agentic workflow; 
DeepSeek v4 Flash direct API
Rule conformance and 
ratings by the same two 
audiologists
91 indepen­
dent patients
Module 2 exploratory 
preference
Pre-refinement patient-facing 
reports
Same two reporting workflows
Five lay raters and two 
audiologists
48 indepen­
dent patients
PTA pure-tone audiometry. The two Module 2 conditions differed in both foundation model and execution architecture and were analyzed as 
implemented workflows, not as a matched model comparison

---

<!-- Page 5 -->

1 3
Page 5 of 11 
  140 
Journal of Medical Systems          (2026) 50:140 
Each calculated 25 prespecified fields and drafted separate 
Chinese professional and patient-facing reports. Profes­
sional reports had to integrate the full-frequency pattern, 
history, otoscopy, uncertainty, and next steps. Patient reports 
used short sentences, common words, direct summaries, 
and no unexplained abbreviations.
The same two audiologists reviewed 60 initial cases 
and identified overreliance on PTA3/PTA4, omitted low/
high-frequency loss, and weak history-result integration. 
These requirements were added before the prompt was 
locked. Of 95 remaining records, exclusion of four patients 
whose paired encounter had informed refinement left 91 
independent patients. DeepSeek v4 Flash (deepseek/deep­
seek-v4-flash, snapshot deepseek-v4-flash-20260423) was 
evaluated through OpenRouter at temperature 0; Codex 
GPT5.5 used one isolated xhigh agentic inference per 
record. One failed inference per workflow was repeated 
once. Because model, interface, reasoning controls, and 
sampling information differed, these were two operational 
workflows, not a foundation-model experiment.
Reports were randomized as A/B and reviewed with 
source images by the two audiologists who had refined the 
prompt. Ratings were 1 (accurate, no obvious problem), 2 
(basically accurate, minor wording issue), 3 (clear error), 
or 4 (severe/potentially misleading). An earlier pre-refine­
ment analysis retained 48 independent patients for explor­
atory preference ratings by the two audiologists and five 
uncompensated lay raters recruited through posters without 
audiology training. Lay participants evaluated only the pre-refinement reports; no post-refinement lay evaluation was 
planned or conducted.
Direct identifiers remained in hospital-controlled source 
data solely for duplicate-patient verification; all materi­
als submitted to AI services or evaluators were fully de-identified. DeepSeek requests were transmitted through 
OpenRouter. The provider selected for report generation 
could not be independently verified, and image-transcrip­
tion requests were not restricted to zero-retention providers; 
provider retention or reuse therefore could not be excluded. 
Codex and DeepSeek were proprietary services subject to 
model and platform updates. Dataset and workflow details 
are summarized in the Dataset Datasheet and Model and 
Workflow Cards in Online Resource 1; prompts, output 
schemas, available model identifiers, dates, and retry proce­
dures are reported in Tables S2 and S10.
Outcomes and Statistical Analysis
Module 1 outcomes were numeric thresholds, N/NR, PTA3, 
degree, type, ABG, printed/professional tympanogram type, 
tympanometry measurements, reflex cells, and a patient-level endpoint requiring every numeric and N/NR criterion. 
Missing predictions were incorrect; N/NR required an empty 
numeric field plus a positive flag. Development differences 
used 20,000 bootstrap resamples of whole patients and two-sided patient-cluster randomization tests that exchanged 
all arm labels within each patient together. The post hoc 
DeepSeek differences used 20,000 patient-cluster bootstrap 
resamples without multiplicity-adjusted testing. Locked-test intervals used patient-cluster bootstrap for entry- and 
ear-level endpoints and Wilson methods for patient-level 
endpoints. Because the 15 validation N/NR entries arose 
from only three patients, their point estimates were reported 
descriptively without confidence intervals.
Module 2 numeric PTA agreement allowed +/-0.15 dB 
for one-decimal rounding; categorical fields required exact 
rule agreement, and the patient endpoint required all 25 
fields. Report endpoints were ratings 1/2 from both audiolo­
gists, rating 1 from both, and any rating 3/4. Workflow-spe­
cific proportions, Wilson intervals, observed agreement, and 
unweighted/quadratic-weighted kappa were descriptive; no 
between-workflow hypothesis test was used because the 
execution environments were unmatched. Exploratory pref­
erences used exact binomial tests among decisive patients 
and paired complexity measures used Wilcoxon signed-rank tests. Sensitivity analyses excluded fallback files and 
patients younger than 18 years. Analyses were version con­
trolled. Reporting was informed by STARD-AI [26] (Online 
Resource 2).
Results
Module 1: Cohort and Image Transcription
The 151-patient cohort had a mean age of 40.9 years (SD, 
17.9; range, 6–90); 97 (64.2%) were female and 13 (8.6%) 
were younger than 18 years. By air-conduction PTA3, 87 
(57.6%) had no speech-frequency loss in either ear, 37 
(24.5%) had bilateral loss, and 27 (17.9%) had unilateral 
loss. Thirty-three (21.9%) had a meaningful conductive 
component and 98 (64.9%) at least one abnormal profes­
sional tympanogram (Table 2).
In 50 development records, numeric-threshold agreement 
within +/-5 dB was 896/897 (99.9%) with schema only and 
895/897 (99.8%) with the skill. Hearing-loss type increased 
from 85/100 to 94/100 ears (difference, + 9.0% points [pp]; 
patient-cluster bootstrap 95% CI, + 4.0 to + 16.0; cluster-randomization p = 0.0078), and reflex agreement increased 
from 261/371 to 365/371 cells (+ 28.0 pp; 95% CI, + 17.7 to 
+ 39.0; p < 0.0001). ABG increased from 92/100 to 99/100 
(+ 7.0 pp; 95% CI, + 2.0 to + 14.0), although the patient-clus­
ter randomization p was 0.0625 because changes occurred 
in four patients. N/NR increased from 0/19 to 7/19 (+ 36.8

---

<!-- Page 6 -->

1 3
  140 
 
Page 6 of 11
Journal of Medical Systems          (2026) 50:140 
pp; 95% CI, 0.0 to + 52.0; p = 0.500), with improvements 
concentrated in two patients. Professional curve agreement 
was 94/100 and 92/100 (-2.0 pp; 95% CI, -7.0 to + 2.0; 
p = 0.750) (Fig. 2b; Online Resource 1, Table S2).
In the locked 101-patient Codex test, 1809/1820 numeric 
thresholds (99.4%; patient-cluster bootstrap 95% CI, 98.9%-
99.8%) were exact and 1810/1820 (99.5%) were within +/-5 
dB. N/NR was correct in 9/15 entries (60.0%); these entries 
came from only three patients, so no confidence interval 
was estimated. Overall, 91/101 patients (90.1%; 95% CI, 
82.7%-94.5%) met every numeric/N/NR criterion. Degree 
was correct in 101/101 patients, type in 100/101, printed 
tympanogram type in 101/101, and professional curve type 
in 95/101. ABG was correct in 183/202 ears; 18/19 mis­
matches were no rather than reference indeterminate when 
fewer than two comparable bone-conduction frequencies 
were available. Reflex state was correct in 717/720 cells and 
tympanometry measurements in 578/578 (Fig. 2a).
The post hoc cross-model DeepSeek analysis gave a 
different absolute performance level. From schema only 
to skill, exact numeric-threshold agreement changed from 
1274/1820 (70.0%) to 1312/1820 (72.1%; difference, + 2.1 
pp; 95% CI, -0.8 to + 5.2), and agreement within +/-5 dB 
from 87.6% to 90.2% (+ 2.6 pp; 95% CI, + 0.2 to + 5.7). 
Degree increased from 82.7% to 93.6% (+ 10.9 pp; 95% CI, 
+ 4.5 to + 17.8) and type from 37.6% to 70.3% (+ 32.7 pp; 
95% CI, + 23.3 to + 42.1). ABG did not improve (58.4% vs. 
55.9%), and N/NR was 0/15 in both arms; no interval was 
estimated for this three-patient endpoint. Printed type and 
tympanometry measurements were 100% in both arms; pro­
fessional curve agreement was 96.0% and reflex agreement 
approximately 69% (Fig. 2c; Online Resource 1, Table S3).
Module 2: Structured Interpretation and Reports
With adjudicated structured inputs, all 25 fields were correct 
in 91/91 Codex-workflow and 87/91 DeepSeek-workflow 
patients; individual-field agreement was 2275/2275 and 
2256/2275, respectively. Both calculated bilateral PTA3/
PTA4 exactly. DeepSeek-workflow agreement was 97.3% 
for ABG, 99.5% for degree, 97.8% for type, 100.0% for 
tympanogram mapping, and 97.3% for the PTA-tympanom­
etry cross-check; the Codex workflow matched every cor­
responding rule field (Online Resource 1, Table S4).
Both audiologists assigned ratings 1 or 2 to every pro­
fessional and patient-facing report from both workflows 
(91/91 for each; 95% CI, 95.9%-100.0%); no rating of 3 
or 4 occurred (Table 3; Fig. 3a). Both assigned rating 1 to 
87/91 DeepSeek and 75/91 Codex professional reports, and 
to 88/91 patient-facing reports under each workflow. These 
distributions are descriptive because the workflows were not 
matched. Four-level observed agreement was 0.912–0.967; 
kappa was unstable where ratings were concentrated near 
the favorable endpoint. Fallback-file and pediatric sensitiv­
ity results were similar (Online Resource 1, Tables S5-S6 
and S8). 
In the earlier pre-refinement 48-patient package, lay 
overall preference was 27 DeepSeek, 20 Codex, and one 
neutral (p = 0.382); ease was 22, 24, and two (p = 0.883). 
DeepSeek was preferred for explanation in 44/48 and next 
steps in 30/48 patients, but its texts were longer: median 392 
versus 235 Chinese characters and 28.9 versus 19.4 charac­
ters per sentence (both p < 0.001) (Fig. 3b; Online Resource 
1, Table S7). These findings do not evaluate comprehension 
of the refined patient reports.
Discussion
This study treated image transcription and structured-input 
reporting as separate clinical-AI modules. Audiologist guid­
ance most clearly helped tasks governed by specialty con­
ventions, whereas ordinary threshold reading was already 
near ceiling in the Codex agentic workflow. The post hoc 
cross-model DeepSeek analysis showed that the same 
skill could improve derived categories without reproduc­
ing Codex-level transcription. With image uncertainty 
removed, both reporting workflows followed most rules and 
Table 2  Characteristics of the 151-patient cohort
Characteristic
Value
Age, mean (SD), years
40.9 (17.9)
Age, median (IQR), years
42 (26–53)
Age younger than 18 years
13 (8.6%)
Female sex
97 (64.2%)
Chief complaint available
149 (98.7%)
No speech-frequency loss in either ear by AC PTA3
87 (57.6%)
Bilateral hearing loss by AC PTA3
37 (24.5%)
Unilateral hearing loss by AC PTA3
27 (17.9%)
Any clinically meaningful conductive component
33 (21.9%)
Any abnormal professional tympanogram
98 (64.9%)
Values are n (%) unless otherwise indicated. AC air conduction, IQR interquartile range, PTA3 mean threshold at 500, 1000, and 2000 Hz

---

<!-- Page 7 -->

1 3
Page 7 of 11 
  140 
Journal of Medical Systems          (2026) 50:140 
Table 3  Patient-level offline audiologist ratings in 91 post-refinement patients
Operational workflow
Report
Both raters: 1 or 2
Both raters: 1
Any rating 3 or 4
Codex GPT5.5
Professional
91/91 (100.0%)
75/91 (82.4%)
0/91 (0.0%)
DeepSeek v4 Flash
Professional
91/91 (100.0%)
87/91 (95.6%)
0/91 (0.0%)
Codex GPT5.5
Patient-facing
91/91 (100.0%)
88/91 (96.7%)
0/91 (0.0%)
DeepSeek v4 Flash
Patient-facing
91/91 (100.0%)
88/91 (96.7%)
0/91 (0.0%)
A patient had to meet the stated criterion for both audiologists. Confidence intervals and inter-rater measures are provided in Online Resource 1
Fig. 2  Audiologist-skill image-recognition performance. Panel a shows 
absolute accuracy for the locked Codex agentic workflow in 101 inde­
pendent patients. Panel b shows skill-minus-schema accuracy differ­
ences in 50 development records with patient-cluster bootstrap 95% 
confidence intervals. Panel c shows the post hoc matched DeepSeek 
direct-API comparison in the same 101 patients; positive values favor 
the skill. Entry- and ear-level intervals use whole-patient bootstrap 
resampling, whereas patient-level proportions use Wilson intervals. 
The 15 N/NR entries arose from three patients; these point estimates 
are descriptive and are shown without confidence intervals. Missing 
predictions were incorrect, and N/NR required an empty numeric field 
plus a positive no-response flag. Codex and DeepSeek absolute results 
are descriptive workflow benchmarks because their execution environ­
ments were unmatched. PTA, pure-tone audiometry; PTA3, mean air-conduction threshold at 500, 1000, and 2000 Hz; ABG, air-bone gap; 
N/NR, no response; pp, percentage points

---

<!-- Page 8 -->

1 3
  140 
 
Page 8 of 11
Journal of Medical Systems          (2026) 50:140 
produced reports without expert-rated clear errors, but the 
design did not isolate foundation-model effects or establish 
patient usability.
Image Transcription and Atypical Markers
In the patient-clustered development analysis, improve­
ments in hearing-loss type and acoustic-reflex interpreta­
tion remained supported when both ears and all cells from a 
patient were resampled or relabeled together. ABG and N/NR 
point estimates improved, but patient-cluster randomization 
was inconclusive because changes were concentrated in few 
patients. This distinction matters: large numbers of cells do 
not create equally many independent clinical observations.
The post hoc DeepSeek analysis was a cross-model 
robustness check, not an independent-dataset validation, 
because it reused the same cases, reference standard, and 
skill. The skill improved hearing-loss degree and type, but 
exact thresholds remained 72.1%, bone-conduction extrac­
tion was difficult, reflex agreement was approximately 69%, 
and N/NR was 0/15. Codex reached 99.4% exact numeric 
agreement. Because implementations differed, this contrast 
is descriptive: specialty guidance can improve rule-depen­
dent interpretation while visual accuracy remains environ­
ment dependent. Earlier multimodal studies also reported 
incomplete severity and type accuracy [21, 22], and pur­
pose-built digitization and classification systems sepa­
rate extraction from downstream categorization [14–17]. 
Generic chart-to-table and hybrid CV-OCR baselines were 
not evaluated and remain important future comparators.
Near-ceiling point accuracy was not complete-case reli­
ability. In Codex validation, N/NR agreement was 60.0%, 
and 18 ABG mismatches occurred because a negative label 
was forced when the available evidence supported inde­
terminate. Treating no response as a measured threshold 
creates false precision; treating absent bone evidence as a 
negative ABG conceals uncertainty. An interface should 
expose its cell-level table, distinguish NR from not tested, 
validate grid and symbol constraints, and abstain on ambig­
uous masking or insufficient bone data.
Tympanometry marked another boundary. Printed labels 
and measurements were transcribed accurately, but pro­
fessional curve classification remained lower and did not 
improve in development. A printed label is a transcription 
target; professional typing integrates shape, peak, compli­
ance, and volume. Borderline curves required adjudication 
even between audiologists and may require retesting clini­
cally. A deployable tool should retain the instrument label, 
measurements, professional interpretation, and an uncer­
tain/retest option as separate fields.
Fig. 3  Offline report ratings and exploratory lay preferences. Panel a 
shows post-refinement strict accuracy, requiring rating 1 from both 
audiologists, in 91 independent patients; every report from both opera­
tional workflows received ratings 1 or 2 from both audiologists and 
none received rating 3 or 4. Wilson 95% confidence intervals are 
shown. Panel b shows majority preferences from five lay raters for 
pre-refinement patient-facing reports in 48 independent patients; ties 
are neutral. Lay participants evaluated only the pre-refinement reports. 
Neither panel establishes independent clinical validity, patient com­
prehension, or prospective safety

---

<!-- Page 9 -->

1 3
Page 9 of 11 
  140 
Journal of Medical Systems          (2026) 50:140 
Report Generation and Paradigm Constraints
The structured-input module demonstrates rule confor­
mance rather than independent diagnostic validity: refer­
ence answers were created from the same prespecified rules 
supplied to the workflows. Arithmetic and category bound­
aries could therefore be implemented in unit-tested deter­
ministic code, leaving the LLM to integrate history, express 
uncertainty, and draft language. Whether that hybrid design 
is better than either evaluated workflow remains untested.
The refinement feedback also had a substantive audio­
logical implication: a favorable PTA3 or PTA4 category 
does not make the remaining audiogram dispensable. High-frequency deficits and interaural asymmetry may remain 
clinically and communicatively relevant when a speech-frequency average appears favorable [18]. A safer report­
ing architecture should therefore calculate standardized 
averages but pass the complete frequency-by-ear pattern, 
relevant symptoms, and otoscopic and middle-ear findings 
to the narrative layer.
Report findings remain developmental. Both audiolo­
gists found every final report at least basically accurate, 
yet the same audiologists had identified deficiencies and 
refined the prompt. Their later ratings may therefore reflect 
shared expectations or incorporation bias and are not an 
independent clinical validation. DeepSeek and Codex also 
differed in foundation model, API versus agentic execu­
tion, reasoning controls, and available sampling infor­
mation. Differences in strict rating distributions cannot 
identify a superior base model and may not persist after 
model updates.
Lay findings apply only to pre-refinement texts. Deep­
Seek was preferred for explanations and next steps but 
produced longer text and sentences; overall preference and 
ease did not differ. Preference and readability proxies do 
not establish comprehension. Hearing materials can exceed 
recommended reading levels [1], and limited health literacy 
may coexist with hearing loss [2]. Prior hearing-health chat­
bot studies found completeness, concordance, and readabil­
ity limitations [31–33]. Although the refined patient reports 
require shorter, history-linked explanations, their teach-back accuracy, recall, action selection, caregiver compre­
hension, and accessibility to older or less-educated patients 
remain unknown.
Governance, Readiness, and Integration
The modular design makes a future safety architecture 
visible: image transcription, deterministic validation and 
calculation, report drafting, uncertainty flags, and clini­
cian approval. It also makes the current boundary explicit. 
Module 2 received adjudicated values rather than Module 
1 output, so no end-to-end error propagation, clinical deci­
sion, or patient outcome was tested.
This division is consistent with the role envisioned 
by Chinese audiologists: AI may absorb repetitive tech­
nical work, while clinicians retain contextual judgment, 
counseling, and responsibility [11]. In practical use, an 
assistant should present transcribed values, rule outputs, 
and uncertainty for approval rather than silently collaps­
ing them into a diagnosis. These visible handoff points 
also permit correction before report generation or patient 
communication.
Reproducibility was constrained by reliance on propri­
etary services. Although prompts, output schemas, available 
model identifiers, dates, and retry rules are reported, the 
exact Codex snapshot and sampling settings were unavail­
able, the provider used for report generation could not be 
independently verified, and image-transcription requests 
were not restricted to zero-retention providers. These fac­
tors may affect reproducibility and governance as services 
evolve; hearing-health chatbot performance also varies with 
model recency and prompting [10]. Clinical implementation 
would require contracted services with explicit retention 
and data-location terms, access controls and logs, version 
management where possible, regression testing, uncertainty 
display, and clinician review.
Other limitations were one hospital, two devices, four 
months, only 15 N/NR entries in three validation patients, 
historical fallback files, limited pediatric representation, 
an enriched nonrandom development set, two involved 
audiologist raters, and five lay raters. Zero ratings of 3/4 
among 91 patients still permits an unfavorable-report rate 
of approximately 4.1%. Workflow time, correction burden, 
equity, comprehension, management changes, and out­
comes were not measured. Prospective silent deployment 
should connect the modules while preserving intermediate 
outputs and measure abstention, corrections, review time, 
comprehension, and downstream decisions [27, 34]. Its 
interface should also make uncertainty and intermediate 
reasoning inspectable rather than presenting an unexplained 
final answer [35]. External validation should include mul­
tiple sites and devices and enrich NR, masking, severe loss, 
borderline tympanograms, pediatric cases, and incomplete 
histories.
Conclusion
Audiologist guidance improved several convention-depen­
dent image tasks, but its effect and absolute accuracy 
depended on the implementation, and no-response handling

---

<!-- Page 10 -->

1 3
  140 
 
Page 10 of 11
Journal of Medical Systems          (2026) 50:140 
remained unreliable. Structured-input workflows showed 
high rule conformance and favorable developmental expert 
ratings. Prospective evaluation must now test the con­
nected modules, independent users, patient comprehension, 
and governed deployment; this study does not establish 
autonomous diagnosis, end-to-end performance, or clinical 
effectiveness.
Supplementary Information  The online version contains supplementary 
material available at ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​7​/​s​1​0​9​1​6​-​0​2​6​-​0​2​4​6​3​-​5​.​
Author Contributions  Xia Wu: Conceptualization, Methodology, In­
vestigation, Data curation, Writing - review and editing. Xiaoli Shen: 
Conceptualization, Methodology, Investigation, Data curation, Writ­
ing - review and editing. Changgeng Mo: Conceptualization, Meth­
odology, Writing - review and editing. Shengyan Shao: Writing - re­
view and editing. Jie Wang: Writing - review and editing. Shangqiguo 
Wang: Conceptualization, Methodology, Investigation, Data curation, 
Writing - original draft, Writing - review and editing. All authors re­
viewed and approved the final manuscript.
Funding  This work was supported by the Faculty Research Fund, Fac­
ulty of Education, The University of Hong Kong. No grant number 
was assigned. The funder had no role in study design; data collection, 
analysis, or interpretation; manuscript preparation; or the decision to 
submit.
Data Availability  Raw clinical records, source test images, and case-level clinical context cannot be shared because hospital data-gover­
nance and research-ethics approvals prohibit public disclosure. Access 
to de-identified derived case-level data would require separate hos­
pital and ethics approval. Aggregate data are reported in the article 
and Online Resource 1. The non-identifiable audiologist-skill prompts 
used in the formal evaluations and an integrity manifest with version 
identifiers and SHA-256 hashes are available in GitHub release v1.0.0 
at https:/​/github​.com/sq​gwang​/audio​logist-​skills/​relea​ses/tag/v1.0.0. 
Analysis scripts can be made available with the non-identifiable 
prompt materials.
Declarations
Ethics Approval  The study was approved by the Human Research Eth­
ics Committee of the University of Hong Kong (EA260116) and the 
Ethics Committee of Ningbo Hospital of Integrated Traditional Chi­
nese and Western Medicine (YJ260720192039). The Ningbo Hospital 
approval and applicable institutional and hospital data-governance re­
quirements permitted transmission and processing of fully de-identi­
fied clinical records and images through OpenRouter and downstream 
AI providers under the retention arrangements actually used in this 
study. Individual patient consent was waived for retrospective second­
ary use of the clinical records under the hospital’s data-governance 
framework.
Consent to Participate  All expert and lay raters provided written in­
formed consent using the University of Hong Kong HREC-approved 
consent form. Individual patient consent was waived for retrospective 
secondary use. Clinical records and audiological test images were de-identified before research use.
Consent to Publish  Not applicable. The manuscript contains no identi­
fiable individual participant information.
Generative AI and AI-Assisted Technologies in the Writing Pro­
cess  OpenAI Codex was used to assist with code generation, language 
editing, reference-format checks, and manuscript formatting. All anal­
yses, interpretations, citations, and manuscript text were reviewed and 
approved by the authors, who take full responsibility for the content.
Competing Interests  The authors declare no competing interests.
Trial Registration  Clinical trial number: not applicable.
Open Access  This article is licensed under a Creative Commons 
Attribution 4.0 International License, which permits use, sharing, adap­
tation, distribution and reproduction in any medium or format, as long 
as you give appropriate credit to the original author(s) and the source, 
provide a link to the Creative Commons licence, and indicate if changes 
were made. The images or other third party material in this article are 
included in the article’s Creative Commons licence, unless indicated 
otherwise in a credit line to the material. If material is not included in 
the article’s Creative Commons licence and your intended use is not 
permitted by statutory regulation or exceeds the permitted use, you will 
need to obtain permission directly from the copyright holder. To view a 
copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​v​e​c​o​m​m​o​n​s​.​o​r​g​/​l​i​c​e​n​s​e​s​/​b​y​/​4​.​0​/​.​
References
1.	
Manchaiah V, Kelly-Campbell RJ, Bellon-Harn ML, Beukes 
EW (2020) Quality, readability, and suitability of hearing health-related materials: a descriptive review. Am J Audiol 29:513–527. 
https:/​/doi.or​g/10.10​44/20​20_AJA-19-00040
2.	
Wells TS, Rush SR, Nickels LD et al (2020) Limited health lit­
eracy and hearing loss among older adults. Health Lit Res Pract 
4:e129-e137. https:/​/doi.or​g/10.39​28/24​748307-20200511-01
3.	
Oliva AD, Pasick LJ, Hoffer ME, Rosow DE (2024) Improv­
ing readability and comprehension levels of otolaryngology 
patient education materials using ChatGPT. Am J Otolaryngol 
45:104502. https:/​/doi.or​g/10.10​16/j.​amjoto.2024.104502
4.	
Tsai Do BS, Bender K, Keenan TA et al (2024) Plain language 
summary: age-related hearing loss. Otolaryngol Head Neck Surg 
170:1228–1233. https:/​/doi.or​g/10.10​02/oh​n.751
5.	
Swisher AR, Wu AW, Liu GC et al (2024) Enhancing health lit­
eracy: evaluating the readability of patient handouts revised by 
ChatGPT’s large language model. Otolaryngol Head Neck Surg 
171:1751–1757. https:/​/doi.or​g/10.10​02/oh​n.927
6.	
Frosolini A, Franz L, Caragli V, Genovese E, de Filippis C, Mari­
oni G (2024) Artificial intelligence in audiology: a scoping review 
of current applications and future directions. Sensors 24:7126. 
https:/​/doi.or​g/10.33​90/s2​4227126
7.	
Wasmann JW, Pragt L, Eikelboom R, Swanepoel DW (2022) 
Digital approaches to automated and machine learning assess­
ments of hearing: scoping review. J Med Internet Res 24:e32581. 
https://doi.org/10.2196/32581
8.	
Wang S, Mo C, Chen Y, Dai X, Wang H, Shen X (2024) Explor­
ing the performance of ChatGPT-4 in the Taiwan audiologist 
qualification examination: preliminary observational study high­
lighting the potential of AI chatbots in hearing care. JMIR Med 
Educ 10:e55595. https://doi.org/10.2196/55595
9.	
Qi B, Zheng Y, Wang Y, Xu L (2025) Comparison of ChatGPT 
and DeepSeek on a standardized audiologist qualification exami­
nation in Chinese: observational study. JMIR Form Res 9:e79534. 
https://doi.org/10.2196/79534
10.	 Wang S, Mo C (2026) Evaluation of AI chatbots in hearing 
health: model timeliness and prompt design matter. Int J Audiol 
65:992–995. https:/​/doi.or​g/10.10​80/14​992027.2025.2606193

---

<!-- Page 11 -->

1 3
Page 11 of 11 
  140 
Journal of Medical Systems          (2026) 50:140 
11.	 Wang S, Mou K, Wang J et al (2026) Perspectives of audiolo­
gists in China on artificial intelligence in clinical practice and pro­
fessional identity: a qualitative study. BMC Med Educ 26:916. 
https:/​/doi.or​g/10.11​86/s1​2909-026-09223-6
12.	 Kochanek K, Skarzynski H, Jedrzejczak WW (2024) Accuracy 
and repeatability of ChatGPT based on a set of multiple-choice 
questions on objective tests of hearing. Cureus 16:e59857. ​h​t​t​p​s​:​/​
/​d​o​i​.​o​r​g​/​1​0​.​7​7​5​9​/​c​u​r​e​u​s​.​5​9​8​5​7​
13.	 Ratuszniak A, Gos E, Lorens A et al (2025) Performance of Chat­
GPT in pediatric audiology as rated by students and experts. J 
Clin Med 14:875. https:/​/doi.or​g/10.33​90/jc​m14030875
14.	 Dou Z, Li Y, Deng D et al (2024) Pure tone audiogram classifica­
tion using deep learning techniques. Clin Otolaryngol 49:595–
603. https:/​/doi.or​g/10.11​11/co​a.14170
15.	 You S, Kwak C, Yoon CY, Seo YJ (2025) Digitizing audiograms 
with deep learning: structured data extraction and pseudonymiza­
tion for hearing big data. Hear Res 464:109337. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​
0​.​1​0​1​6​/​j​.​h​e​a​r​e​s​.​2​0​2​5​.​1​0​9​3​3​7​
16.	 Mayo PG, Vaden KI, Matthews LJ, Dubno JR (2025) Feature-Based Audiogram Value Estimator (FAVE): estimating numeri­
cal thresholds from scanned images of handwritten audiograms. J 
Med Syst 49:32. https:/​/doi.or​g/10.10​07/s1​0916-025-02146-7
17.	 Humes LE, Zapala DA (2024) Easy as 1-2-3: development and 
evaluation of a simple yet valid audiogram-classification system. 
Trends Hear 28:23312165241260041. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​7​7​/​2​3​
3​1​2​1​6​5​2​4​1​2​6​0​0​4​1​
18.	 Wang P, Mo C, Wang S (2026) Quantifying what better-ear PTA4 
does not capture: high-frequency and asymmetric classification 
discordance in two independent adult population samples from 
Germany and the United States. Audiol Res 16:111. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​
g​/​1​0​.​3​3​9​0​/​a​u​d​i​o​l​r​e​s​1​6​0​4​0​1​1​1​
19.	 Sundgaard JV, Bray P, Laugesen S et al (2022) A deep learning 
approach for detecting otitis media from wideband tympanome­
try measurements. IEEE J Biomed Health Inform 26:2974–2982. 
https:/​/doi.or​g/10.11​09/JB​HI.2022.3159263
20.	 Sundgaard JV, Hannemose MR, Laugesen S et al (2024) Multi-modal deep learning for joint prediction of otitis media and diag­
nostic difficulty. Laryngoscope Investig Otolaryngol 9:e1199. 
https:/​/doi.or​g/10.10​02/li​o2.1199
21.	 Liang J, Xing M, Xiang P et al (2026) A multicenter multifunc­
tional assessment of large language models in pure-tone audio­
gram interpretation for patients. NPJ Digit Med 9:348. ​h​t​t​p​s​:​/​/​d​o​i​
.​o​r​g​/​1​0​.​1​0​3​8​/​s​4​1​7​4​6​-​0​2​6​-​0​2​5​3​7​-​1​
22.	 Karaçaylı C, Tahir E, Altuntaş EE (2026) Diagnostic interpreta­
tion of pure tone audiograms by multimodal LLMs: a comparative 
study of ChatGPT-5.0 and Gemini 2.5. Eur Arch Otorhinolaryn­
gol 283:2227–2236. https:/​/doi.or​g/10.10​07/s0​0405-025-09932-6
23.	 Li L, Mo C, Zhou H et al (2026) Evaluating large language mod­
els in clinical audiology (AUDIOLOGYBENCH): benchmark 
development and validation study. J Med Internet Res 28:e94755. 
https://doi.org/10.2196/94755
24.	 Huo B, Boyle A, Marfo N et al (2025) Large language models for 
chatbot health advice studies: a systematic review. JAMA Netw Open 
8:e2457879. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​1​/​j​a​m​a​n​e​t​w​o​r​k​o​p​e​n​.​2​0​2​4​.​5​7​8​7​9​
25.	 Tejani AS, Klontzas ME, Gatti AA et al (2024) Checklist for Arti­
ficial Intelligence in Medical Imaging (CLAIM): 2024 update. 
Radiol Artif Intell 6:e240300. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​4​8​/​r​y​a​i​.​2​4​0​3​0​0​
26.	 Sounderajah V, Guni A, Liu X et al (2025) The STARD-AI 
reporting guideline for diagnostic accuracy studies using artificial 
intelligence. Nat Med 31:3283–3289. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​3​8​/​s​4​1​
5​9​1​-​0​2​5​-​0​3​9​5​3​-​8​
27.	 Vasey B, Nagendran M, Campbell B et al (2022) Reporting 
guideline for the early stage clinical evaluation of decision sup­
port systems driven by artificial intelligence: DECIDE-AI. BMJ 
377:e070904. https:/​/doi.or​g/10.11​36/bm​j-2022-070904
28.	 Huo B, Collins G, Chartash D et al (2025) Reporting guideline for 
Chatbot Health Advice studies: the CHART statement. BMC Med 
23:447. https:/​/doi.or​g/10.11​86/s1​2916-025-04274-w
29.	 British Society of Audiology (2018) Recommended procedure: 
pure-tone air-conduction and bone-conduction threshold audiom­
etry with and without masking. ​h​t​t​p​s​:​/​/​w​w​w​.​t​h​e​b​s​a​.​o​r​g​.​u​k​/​w​p​-​c​o​
n​t​e​n​t​/​u​p​l​o​a​d​s​/​2​0​2​4​/​0​1​/​R​e​c​o​m​m​e​n​d​e​d​-​P​r​o​c​e​d​u​r​e​-​P​u​r​e​-​T​o​n​e​-​A​u​
d​i​o​m​e​t​r​y​-​2​0​1​8​.​p​d​f​. Accessed 13 July 2026
30.	 British Society of Audiology (2024) Recommended procedure: 
tympanometry and acoustic reflex threshold measurements 
(minor revision March 2026). ​h​t​t​p​s​:​/​/​w​w​w​.​t​h​e​b​s​a​.​o​r​g​.​u​k​/​w​p​-​c​o​
n​t​e​n​t​/​u​p​l​o​a​d​s​/​2​0​2​6​/​0​3​/​B​S​A​-​R​e​c​o​m​m​e​n​d​e​d​-​P​r​o​c​e​d​u​r​e​-​T​y​m​p​a​n​o​
m​e​t​r​y​-​A​c​o​u​s​t​i​c​-​R​e​f​l​e​x​-​T​h​r​e​s​h​o​l​d​s​-​M​a​r​c​h​-​2​0​2​6​-​m​i​n​o​r​-​r​e​v​i​s​i​o​n​.​
p​d​f​. Accessed 13 July 2026
31.	 Muñoz K, Hurd TC, Glista D et al (2026) Parent questions about 
childhood hearing loss: an evaluation of ChatGPT response accu­
racy, completeness, and repeatability. Am J Audiol 35:652–667. 
https:/​/doi.or​g/10.10​44/20​26_AJA-25-00081
32.	 Hack S, Gvili B, Tessler I et al (2026) Can chatbots please both 
patients and experts? Benchmarking AI and clinical guidelines 
for hearing loss. Otol Neurotol 47:64–69. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​9​7​
/​M​A​O​.​0​0​0​0​0​0​0​0​0​0​0​0​4​6​8​6​
33.	 Ajit-Roger E, Moise A, Peralta C, Orishchak O, Daniel SJ (2024) 
Enhancing multilingual patient education: ChatGPT’s accuracy 
and readability for SSNHL queries in English and Spanish. OTO 
Open 8:e70048. https:/​/doi.or​g/10.10​02/ot​o2.70048
34.	 Ayoub NF, Rameau A, Brenner MJ et al (2025) American Acad­
emy of Otolaryngology-Head and Neck Surgery report on arti­
ficial intelligence. Otolaryngol Head Neck Surg 172:734–743. 
https:/​/doi.or​g/10.10​02/oh​n.1080
35.	 Amann J, Blasimme A, Vayena E, Frey D, Madai VI (2020) 
Explainability for artificial intelligence in healthcare: a multi­
disciplinary perspective. BMC Med Inform Decis Mak 20:310. 
https:​//d​oi.​or​g/10​.118​6/​s12​911-0​20-01332-6
Publisher’s Note  Springer Nature remains neutral with regard to juris­
dictional claims in published maps and institutional affiliations.

---
