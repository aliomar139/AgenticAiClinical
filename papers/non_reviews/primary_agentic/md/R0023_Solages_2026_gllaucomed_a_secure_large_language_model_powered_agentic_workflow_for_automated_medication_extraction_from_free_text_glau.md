---
title: "GLLaucoMed: A Secure Large Language Model-Powered Agentic Workflow for Automated Medication Extraction from Free-Text Glaucoma Clinical Notes."
first_author: "Solages"
year: 2026
doi: "10.1016/j.xops.2026.101366"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0023_Solages_2026_gllaucomed_a_secure_large_language_model_powered_agentic_workflow_for_automated_medication_extraction_from_free_text_glau.pdf"
total_pages: 11
---

# GLLaucoMed: A Secure Large Language Model-Powered Agentic Workflow for Automated Medication Extraction from Free-Text Glaucoma Clinical Notes.

**Authors/First Author:** Solages  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1016/j.xops.2026.101366  
**Source PDF:** [R0023_Solages_2026_gllaucomed_a_secure_large_language_model_powered_agentic_workflow_for_automated_medication_extraction_from_free_text_glau.pdf](../pdf/R0023_Solages_2026_gllaucomed_a_secure_large_language_model_powered_agentic_workflow_for_automated_medication_extraction_from_free_text_glau.pdf)

---

<!-- Page 1 -->

GLLaucoMed: A Secure Large Language 
Model—Powered Agentic Workflow for 
Automated Medication Extraction from 
Free-Text Glaucoma Clinical Notes
Nicholas Solages, 1 Rafael Scherer, MD, PhD, 1 Gustavo A. Samico, MD, 1,2 Naomi E. Gutkind, MD, 1,3 
Janet Kang, 4 Felipe A. Medeiros, MD, PhD, 1 Swarup S. Swaminathan, MD 1
Purpose: To evaluate the efficacy of large language models (LLMs) in extracting medication-related information 
from glaucoma clinical notes in the electronic health record.
Design: Cross-sectional.
Subjects: One thousand two hundred fifty subjects in the Bascom Palmer Ophthalmic Repository.
Methods: Extracted clinical notes from glaucoma-related encounters between 2014 and 2024 were randomly 
sampled and labeled by 2 glaucoma specialists, with a third serving as an adjudicator. Graders were asked to label 
current topical medications (CTM), proposed changes to topical medications (ΔTM), current oral medications (COM), 
and proposed changes to oral medications (ΔOM) in a structured fashion. The data set was split into development 
(10%), validation (10%), and test (80%) sets stratified by clinician. Development and validation sets were used to en-gineer and refine prompts, and the held-out test set was used for model assessment. Five LLMs (Claude Opus 4.6, 
DeepSeek-V3.2, GPT 5.2, Grok 4.1, and Qwen3.6-35B-A3B) were accessed via Microsoft Azure AI Foundry within a 
Health Insurance Portability and Accountability Act—compliant environment. Intergrader agreement was assessed 
with Gwet AC1. Large language model performance was initially assessed in a binary fashion with F1 scores, and the 
degree of text match among positive cases was evaluated using exact match accuracy and Jaccard Index (JI).
Main Outcome Measures: F1 score, exact match accuracy, JI.
Results: Gwet AC1 for intergrader agreement was 0.799, 0.888, 0.985, and 0.988 for CTM, ΔTM, COM, and ΔOM, 
respectively. F1 scores for CTM were 0.985, 0.971, 0.978, 0.968, and 0.970 for Claude, DeepSeek, GPT, Grok, and 
Qwen, respectively; for ΔTM: 0.905, 0.826, 0.897, 0.842, and 0.865, respectively; for COM: 0.923, 0.887, 0.899, 0.906, 
and 0.894, respectively; for ΔOM: 0.958, 0.815, 0.937, 0.835, and 0.940, respectively. Among positive cases, range of 
exact match accuracies for CTM (n = 1354) was 0.730—0.882, and range of JIs was 0.809—0.918. For ΔTM (n = 404), 
exact match accuracy range was 0.619 to 0.780, and JI range was 0.668—0.827. For COM (n = 47), exact match 
accuracy range was 0.766 to 0.872, and JI range was 0.765 to 0.870. For ΔOM (n = 25), exact match accuracy range 
was 0.583 to 0.920, and JI range was 0.583 to 0.922.
Conclusions: The GLLaucoMed pipeline demonstrated high performance in extracting and standardizing medi-cation data from unstructured clinical notes, including both current medications and proposed changes. Claude and 
GPT exhibited the strongest performance.
Financial Disclosure(s): Proprietary or commercial disclosure may be found in the Footnotes and Disclosures at 
the end of this article. Ophthalmology Science 2026;6:101366 ª 2026 American Academy of Ophthalmology, Inc. 
Published by Elsevier Inc. This is an open access article under the CC BY-NC-ND license (http://creativecommons.org/ 
licenses/by-nc-nd/4.0/).
Supplemental material available at www.ophthalmologyscience.org.
Glaucoma is the leading cause of irreversible blindness 
worldwide, affecting approximately 80 million people 
globally and 4 million Americans. 1,2 A chronic and 
irreversible disease, glaucoma is characterized by 
progressive optic nerve degeneration, with elevated 
intraocular pressure (IOP) as the only modifiable risk 
factor. Current glaucoma treatments include medications, 
laser therapies, and surgical interventions to reduce IOP. 3
Given glaucoma is a lifelong condition, patients 
frequently require adjustments to their medication 
regimens, underscoring the importance of accurate 
medication assessments for both clinical care and research.
Electronic health records (EHRs) are now widely used in 
the United States, 4 creating large databases that are being 
culled for research. 5 “Big data” repositories, including the 
American Academy of Ophthalmology IRIS Ò Registry
1
ª 2026 American Academy of Ophthalmology, Inc
Published by Elsevier Inc. This is an open access article under the CC BY-NC-ND 
license (http://creativecommons.org/licenses/by-nc-nd/4.0/).
http://doi.org/10.1016/j.xops.2026.101366 
ISSN 2666-9145/26

---

<!-- Page 2 -->

(Intelligent Research in Sight) and the National Institutes of 
Health All of Us program, aggregate multicenter structured 
EHR data for research purposes. Such repositories are 
currently limited to structured outputs (i.e., standardized 
and organized data fields with limited and discrete 
values). Unstructured data such as free-text clinical notes 
are excluded, primarily due to potential data security con-cerns regarding protected health information (PHI). 6 
Clinical notes often contain details not captured by 
structured data fields; only 13% of concepts extracted 
from patient notes have similar structured counterparts, 7 
highlighting the substantial body of clinically relevant 
information that remains inaccessible when analyses are 
confined to structured fields. Free-text clinical notes 
represent a major opportunity for advancing research 
quality and depth.
Any research evaluating the efficacy of treatment re-quires a complete assessment of all available data. In 
glaucoma, the challenge of capturing accurate medication 
data from the EHR is particularly acute. Medication regi-mens of glaucoma patients are dynamic, changing 
frequently due to adverse effects, inefficacy, or other in-terventions. Such changes are not always accurately re-flected in the EHR medication list. A manual chart review 
of 150 glaucoma outpatient visits found discrepancies in 
ophthalmic medications documented in medication lists and 
progress notes for 32% of medications. 8 Similarly, Bacon 
et al found that 20% of medication reconciliation records 
listed medications with instructions that were incorrect 
based on ophthalmologists’ treatment plans, and that 
when discrepancies existed, approximately 75% of 
patients followed the clinician-stated regimen rather than 
the EHR medication list. 9 These findings demonstrate that 
structured medication lists in the EHR are frequently 
unreliable for glaucoma patients, and that the clinical note 
often represents the most accurate record. In large cohort 
studies, use of IOP data from the EHR without 
accounting for the degree of treatment can confound the 
relationship between IOP and glaucoma progression over 
time. Prior work has demonstrated that glaucoma 
outcomes can differ among eyes with similar IOP values 
but different treatment intensities due to diurnal IOP 
fluctuations and challenges with medication adherence. 10,11 
Large language models (LLMs) are neural networks 
trained on extensive bodies of text data, making them 
powerful tools for processing and extracting information 
from free-text sources. While earlier natural language pro-cessing approaches relied on rule-based algorithms or 
traditional machine learning, the advent of LLMs has 
dramatically expanded the range and accuracy of informa-tion that can be automatically extracted. In ophthalmology, 
prior work demonstrated that medication entities such as 
drug name and frequency could be extracted from glaucoma 
progress notes with high accuracy. 12,13 However, these 
works used smaller data sets, did not evaluate labels at 
the note level, and did not evaluate documented changes 
in medication regimens. Prior work also did not utilize 
novel approaches such as agentic workflows. As an 
extension of LLMs, agentic workflows involve staged 
questioning with sequential reasoning, conditional
branching, 
self-correction, 
and 
often 
autonomous 
decision-making. Agentic workflows are of significant in-terest in health care applications, both in the research and 
clinical domains. 14
The purpose of this study was to compare the ability of 
leading LLMs to extract structured medication information 
from a large corpus of labeled free-text EHR clinical notes 
of patients with glaucoma in a secure environment. We 
sought to utilize agentic workflows to extract not only the 
medications currently in use at the time of a clinical 
encounter, but also any proposed changes documented by 
the treating clinician within the progress note for both 
topical and oral medications.
Methods
Data Collection and Note Verification
This study was approved by the Institutional Review Board at the 
University of Miami. The requirement for informed consent was 
waived because of the retrospective nature of this work. This work 
adhered to the Declaration of Helsinki and complied with the 
Health Insurance Portability and Accountability Act (HIPAA) for 
maintaining patient confidentiality.
This study was a retrospective analysis of patients from the 
Bascom Palmer Ophthalmic Repository, which contains data from 
>70 000 patients evaluated at the Bascom Palmer Eye Institute 
(BPEI). This database contains demographic, exam, imaging, 
notes, and procedural data of eyes with glaucoma or suspected of 
having glaucoma examined at the clinical sites of the BPEI, 
identified using International Classification of Diseases codes from 
the EHR system (Epic Systems). Prior work reviews the data 
extraction process in detail. 15,16 Only glaucoma-related encounters 
at BPEI were evaluated in this study.
Our prior work details the extraction of Bascom Palmer 
Ophthalmic Repository clinical notes. 17 Briefly, we extracted 
clinical notes recorded between 2014 and 2024 from outpatient 
encounters with signed notes and glaucoma-related International 
Classification of Diseases codes (H40.X) listed as visit diagnoses. 
This selection was limited to glaucoma-specialist encounters and 
adult patients; encounters outside glaucoma clinics as well as 
pediatric patients were not included. After applying these criteria, 
451 283 notes remained eligible. From this pool, we randomly 
sampled 1250 notes corresponding to 1250 unique subjects (one 
note per patient). For patients with multiple eligible encounters, 
one note was selected at random. A total of 20 BPEI glaucoma 
specialists were represented in this data extract. All notes were 
stored on a HIPAA-compliant, university-approved institutional 
server (Box). We filtered notes to include only clinically relevant 
appointment types (e.g., new patient or follow-up visits). To 
ensure adequate data quality, we excluded notes with fewer than 
200 characters. Of these, we discovered 8 notes to be attestations 
by supervising physicians rather than clinical notes, which were 
excluded from subsequent analysis, leaving a total of 1242 notes in 
the final data set.
Note Labeling
Two glaucoma specialists labeled the notes for each task, with a 
third glaucoma specialist serving as an adjudicator. We 
approached adjudication conservatively, flagging labels that were 
not exact matches for adjudication. We evaluated 4 medication-related extraction tasks―current topical medications (CTM), 
proposed changes to topical medications (ΔTM), current oral
Ophthalmology Science Volume 6, Number 11, November 2026
2

---

<!-- Page 3 -->

medications (COM), and proposed changes to oral medications 
(ΔOM). For topical medication tasks, labels were created for each 
eye, while labels were at the subject level for oral medication 
tasks. For CTM, labels consisted of name and frequency for each 
medication. For ΔTM, labels included these components as well as 
a change term (either “start,” “stop,” “increase,” or “decrease”) 
and duration if mentioned. For COM, labels consisted of medi-cation name, dosage (if mentioned), and frequency. For ΔOM, 
labels also included a change term and duration if mentioned. Only 
prescription ophthalmic medications were included (i.e., over-the-counter medications such as artificial tears were excluded). A 
change from a preserved to preservative-free formulation of a 
medication was defined as a change, as such changes typically 
occur due to adverse effects typically associated with reduced 
medication adherence. A brand-generic switch was not considered 
a change given interchangeable usage within notes. For example, 
many clinicians would use a brand name in the assessment portion 
of the note but use a generic name in the plan section. Medications 
were not considered to be current if they had been discontinued for 
more than 7 days. If there was no medication use, graders labeled 
it as “None.” If medication use was unclear, the graders labeled it 
as “Unspecified.” If laterality was unclear for CTM and ΔTM 
tasks, the grader was asked to add the phrase “(laterality un-known)” to the label of each eye. If multiple medications were 
present, details of each medication were comma-separated in the 
final label. We did not attempt to capture changes in the concen-tration of topical medications (i.e., percentages), as such values 
were inconsistently documented within the same note. This pro-cess established a ground truth benchmark for subsequent model 
performance assessment.
We split the data set into development (10%), validation 
(10%), and held-out test sets (80%), stratified by clinician. Unlike 
traditional supervised machine learning workflows, the underlying 
LLM was not fine-tuned. Rather, the development set was used 
exclusively for prompt engineering and selection of few-shot ex-amples rather than parameter optimization, requiring a relatively 
small data set. We then used the validation set to refine prompt 
structure and rules before final evaluation. This process provided a 
large held-out test set that was not accessed during prompt 
development. We prioritized a large test set to provide a more 
stable estimate of performance. Prompts were frozen prior to final 
assessment with the test set. This approach is consistent with 
prompt-engineering frameworks in which model behavior is 
optimized through iterative prompt-refinement and evaluation 
rather than through parameter optimization. 18—20
Prompt Engineering and LLM Access
GLLaucoMed, a staged LLM pipeline for medication extraction, 
consisted of a structured agentic workflow with up to 3 sequential 
stages (initial extraction, validation, and conditional revision), 
followed by a standardization step. 14,21,22 This pipeline 
incorporated rule-based instruction prompting, hierarchical evi-dence prioritization, few-shot examples, checklist-guided self-verification, and structured reasoning decomposition inspired by 
chain-of-thought prompting. Such approaches have been essential 
in minimizing hallucinations among LLM extraction pipe-lines. 23—25 Initial input consisted of the clinical note and corre-sponding encounter date. The first stage generated initial output 
with supporting citations and reasoning. The second stage vali-dated the extracted output against the original note utilizing the 
extracted citation and reasoning for additional context. Finally, the 
third stage was conditionally triggered only when validation did 
not pass. If validation passed, the initial output was retained, and 
the revision stage was skipped. If validation failed, the model was 
given the original note, the initial labels, and initial rationale and
was prompted to revise the output using the same prompt text 
provided in the first stage.
We defined output failure in 3 ways. First, a model failure was 
defined as an unexpected truncation at the maximum token length 
with no extractable label content. Extraction relied on a tiered 
strategy―direct JavaScript Object Notation (JSON) parsing, regex 
recovery of the last JSON-like block, and a field-level regex 
fallback. In cases where token-limit truncation produced incom-plete JSON, the pipeline appended “ ”} ” to close the output prior 
to parsing. Core label values were always included in the output 
before the reasoning and citation fields, ensuring meaningful data 
were likely preserved in truncated cases. Only when all recovery 
attempts were exhausted was an output classified as a model 
failure. Second, application programming interface (API) timeout 
failures occurred when the model did not return a response within 
the allotted time window, yielding no extractable output. Finally, 
standardization failures occurred when a medication name could 
not be mapped to either the canonical library or the Drugs@FDA 
database, yielding an empty standardized list (see below for 
further details). All 3 failure types were excluded from perfor-mance metric calculations. Output components were equivalent to 
those requested of the graders. The full text of all prompts is 
available in the Supplemental Material (available at 
www.ophthalmologyscience.org).
To ensure consistent and machine-readable outputs, models 
were prompted to return responses in a structured JSON format. 
Parsed outputs were stored along with task-level summaries, 
validation outputs, revision status, and reasoning fields. For CTM 
and ΔTM tasks, output included separate structured labels for right 
and left eyes (i.e., 2 labels per note). For COM and ΔOM tasks, 
output was at the subject level (i.e., one label per note).
We accessed LLMs within a secure cloud-based environment 
accessed using Microsoft Azure AI Foundry (Microsoft). All 
inference tasks were executed within HIPAA-compliant containers 
configured for PHI protection per a business associate agreement 
executed between Microsoft and the University of Miami. Among 
the available models in the foundry, we chose 5 leading LLMs: 
Claude Opus 4.6, DeepSeek-V3.2, GPT-5.2, Grok 4.1 Fast Non-Reasoning, and Qwen3.6-35B-A3B. GPT-5.2 was routed 
through an Azure OpenAI client; Claude Opus 4.6 was routed 
through an Anthropic Foundry client; and DeepSeek, Grok, and 
Qwen were routed through OpenAI-compatible clients using 
model-specific endpoints. Model configuration included the 
endpoint, deployment name, model name, provider type, and 
supported reasoning-effort settings. We ran all model experiments 
with the same parameters: temperature, top_p, and maximum to-ken length of output set to 0.4, 0.9, and 750, respectively. To 
ensure a fair comparison, we set reasoning effort to “none” for all 
models, since reasoning controls varied across LLMs (from graded 
settings such as none/low/medium/high to simple on/off toggles). 
“None” was available across all models except for DeepSeek, 
which used “minimal” as its lowest setting. Final outputs were 
written to model- and task-specific result files for subsequent 
evaluation.
Label and Output Standardization
Given the free-text nature of labels and LLM outputs, we applied a 
text standardization step to enable subsequent text string com-parison. We created an independent Python standardization script 
to standardize both the adjudicated labels and the LLM-generated 
output prior to performance evaluation. The script standardized the 
output in the following order: change term (if applicable), medi-cation name (generic), dosage (if applicable), frequency, and 
duration (if available). Any extraneous verbiage was eliminated. 
The script included a canonical library of medications and their
Solages et al • GLLaucoMed for EHR Medication Extraction
3

---

<!-- Page 4 -->

brand names, which was used to map medications to corre-sponding generic names. If a medication was not found in the 
canonical library, the script utilized an API call to the US Food 
and Drug Administration (FDA) Drugs@FDA database (https:// 
www.accessdata.fda.gov/scripts/cder/daf/index.cfm) to obtain the 
generic name for a brand name medication. This step provided 
additional generalizability. Frequency terms were also standard-ized using a set canon (e.g., BID [twice daily], TID [3 times daily], 
QID [4 times daily]). Typographical errors were handled using a 
fuzzy matching algorithm employing the Damerau-Levenshtein 
distance, which measures the number of operations needed to 
transform one string into another. 26,27 Operations include 
insertions, deletions, substitutions, and transpositions of 2 
adjacent characters. Medications were alphabetized and 
organized by change term (for ΔTM and ΔOM tasks). The 
script also allowed the structured parsing of the various output 
components (e.g., change term, name, and frequency) for 
subsequent comparison. The code for the LLM pipeline and 
standardization module, including a Dockerfile for containerized 
execution, is available on GitHub: https://github.com/ 
swarupswaminathan/llmnotes/.
Statistical Analyses
We analyzed intergrader agreement for each task using Gwet AC1 
given potential class imbalance. Labels were binarized for each 
task as “No” if the label consisted of “none” or “unspecified” and 
“Yes” if the label contained discrete medication data pertinent to 
that task (e.g., “latanoprost QHS [nightly]” for CTM, “start 
timolol daily” for ΔTM). For positive cases, we also calculated 
intergrader agreement with the Jaccard Index (JI). Jaccard Index 
measures the similarity between 2 sets as the ratio of their inter-section to their union and is commonly used in data science to 
quantify the overlap between predicted and reference classifica-tions. 28,29 Values range from 0 (no common elements) to 1 
(identical elements). In this scenario, the token of comparison 
was the compound medication/frequency or medication/dosage/ 
frequency phrase. For example, “latanoprost QHS” vs. “timolol 
daily” would have a JI of 0, while “travoprost QHS” vs. 
“dorzolamide/timolol BID, travoprost QHS” would have a JI of 
0.5 (one of 2 medication/frequency entities present), and 
“methazolamide 25 mg BID” and “methazolamide 25 mg BID” 
would have a JI of 1. We utilized a compound token approach 
instead of a word-level token given the potential for false 
positives with the latter (e.g., “brimonidine TID, dorzolamide 
BID” vs. “brimonidine BID, dorzolamide TID” would falsely 
generate a perfect JI of 1 with word-level tokens). Of note, JI is a 
monotonic transformation of the F1 score. F1-score was used to 
quantify the binary detection of medication-data presence or 
absence at the note level, whereas JI quantified the degree of string 
text overlap among positive cases only. Because these metrics 
were computed on different data sets, both are reported.
To evaluate model performance, we binarized standardized, 
adjudicated labels and LLM outputs to define whether discrete 
medication data was present or absent pertinent to each task. We 
then used Gwet AC1 to quantify agreement between labels and 
LLM outputs. We calculated specificity, sensitivity (recall), pre-cision, and F1 scores to characterize how well LLMs identified the 
presence of medication data. Among the positive cases, we then 
assessed accuracy in text output using exact match accuracy (i.e., 
fraction of cases with an exact match of the full text between label 
and LLM output) as well as JI. Among these positive cases, we 
also computed exact match accuracy and JI for individual com-ponents: medication name, frequency, dosage (for COM and 
ΔOM), and change term (for ΔTM and ΔOM). For F1 score and
JI, we computed 95% confidence intervals (CIs) using 1000 
bootstrap resamples, while we reported 95% CIs for specificity, 
sensitivity, and precision using Wilson CIs. We tabulated failure 
rates for each model and task; failures were not included in per-formance metric calculations.
For CTM and ΔTM, we also converted labels and LLM outputs 
into number of topical medications or number of changes in 
topical medications. We then computed the mean absolute error 
(MAE) using the estimated number of current medications or 
change in medications from the LLM outputs compared to labels. 
To account for potential bias induced by unmedicated subjects, we 
computed these MAE values both overall and among positive 
cases only.
Results
Labeling and adjudication were performed on the full 
dataset of 1242 notes (2484 eye-level labels). Adjudication 
was required for 664 (26.7%) CTM, 236 (9.5%) ΔTM eye-level labels, 25 (2.0%) COM, and 12 (1.0%) ΔOM subject-level labels. Of these, 992 notes (1984 topical labels and 
992 oral labels) comprised the held-out test set used for all 
model performance analyses. Gwet AC1 for intergrader 
agreement was 0.799, 0.888, 0.985, and 0.988 for CTM, 
ΔTM, COM, and ΔOM, respectively. Among positive 
cases, intergrader JI was 0.811, 0.622, 0.745, and 0.621, 
respectively. A total of 1354 eyes (68.2%) were using 
topical medications per graded labels, while 404 eyes 
(20.3%) had changes noted regarding their topical medi-cation regimens. The median number of CTMs was 1 
(interquartile range 0—2), with a mean of 1.3 (standard 
deviation [SD] 1.2; range 0—7). The median number of 
topical medication changes was 0 (interquartile range 0—0), 
with a mean of 0.3 (SD 0.7; range 0—7; Fig 1). Only 47 
subjects (4.7%) were on oral medications, while 25 
subjects (2.5%) had changes noted regarding oral 
medications.
Model performance in identifying the presence or 
absence of medication data pertinent to each task in notes 
is shown in Table 1. Failures were extremely rare, ranging 
from 0 to 9 (0%—0.9%) across models and tasks; no 
model failures were observed, and all failures were 
attributable to API timeout or standardization errors. 
Examples of the latter included nonspecific entries such 
as “start steroid QID” and “start ointment QHS.” Full 
failure counts by model and task are provided in 
Table 1. Separately, across 41 562 total API calls, 
recovery of incomplete JSON via the tiered extraction 
strategy occurred in 311 instances (0.7%), all 
successfully recovered. Qwen exhibited the highest rate 
(240 instances) while GPT required no repairs. On 
average across all models, validation did not pass on 
initial extraction (thereby triggering execution of the 
conditional revision stage) in 230 (23.2%) CTM, 126 
(12.7%) ΔTM, 13 (1.3%) COM, and 7 (0.7%) ΔOM 
notes. Among the revised cases, overall exact-match ac-curacy improved by 14.3% from initial stage to post-revision for CTM (averaged across all LLMs). For ΔTM, 
COM, and ΔOM, these values were 10.5%, 23.2%, and
Ophthalmology Science Volume 6, Number 11, November 2026
4

---

<!-- Page 5 -->

—11.1%, respectively. ΔOM demonstrated a slight 
reduction after revision, but with only an average of 7 
triggered revisions per model, this result should be treated
cautiously. Of note, Claude and Qwen had improvements 
in ΔOM accuracy with use of the revision stage. The final 
standardized medication was determined using fuzzy
Figure 1. Histogram demonstrating distribution of the number of (A) current topical medications and (B) changes in topical medications.
Table 1. Model Performance Metrics for Binary Classification Utilizing Different Large Language Models for Medication-Related Tasks
Task
Metric
Claude
DeepSeek
GPT
Grok
Qwen
CTM
Failure rate 
0%
0%
0.1% (S-1)
0%
0%
Gwet AC1 
0.898 (0.885—0.912)
0.822 (0.805—0.840)
0.858 (0.842—0.873)
0.840 (0.823—0.855)
0.772 (0.753—0.791)
Specificity 
0.956 (0.937—0.969)
0.948 (0.927—0.962)
0.935 (0.913—0.952)
0.956 (0.937—0.969)
0.938 (0.916—0.954)
Sensitivity (recall) 
0.990 (0.983—0.994)
0.966 (0.955—0.974)
0.987 (0.979—0.992)
0.957 (0.945—0.967)
0.968 (0.957—0.976)
Precision 
0.980 (0.971—0.986)
0.975 (0.966—0.982)
0.970 (0.960—0.978)
0.979 (0.970—0.985)
0.971 (0.961—0.979)
F1 score 
0.985 (0.980—0.989)
0.971 (0.964—0.977)
0.978 (0.973—0.984)
0.968 (0.961—0.975)
0.970 (0.963—0.976)
MAE 
0.061 (0.048—0.076)
0.123 (0.105—0.141)
0.088 (0.072—0.104)
0.136 (0.117—0.158)
0.153 (0.133—0.172)
ΔTM
Failure rate 
0.3% (S-3)
0.3% (S-3)
0.5% (S-5)
0.9% (S-6, A-3)
0.6% (S-6)
Gwet AC1 
0.926 (0.915—0.937)
0.901 (0.887—0.914)
0.931 (0.921—0.942)
0.889 (0.875—0.903)
0.909 (0.896—0.922)
Specificity 
0.964 (0.953—0.972)
0.973 (0.964—0.980)
0.980 (0.972—0.986)
0.947 (0.934—0.957)
0.974 (0.965—0.981)
Sensitivity (recall) 
0.941 (0.913—0.960)
0.775 (0.732—0.813)
0.874 (0.838—0.903)
0.873 (0.837—0.902)
0.834 (0.795—0.867)
Precision 
0.872 (0.837—0.900)
0.884 (0.847—0.913)
0.917 (0.885—0.941)
0.809 (0.769—0.843)
0.894 (0.859—0.921)
F1 score 
0.905 (0.883—0.925)
0.826 (0.797—0.855)
0.897 (0.875—0.919)
0.842 (0.815—0.868)
0.865 (0.837—0.889)
MAE 
0.077 (0.062—0.091)
0.123 (0.103—0.143)
0.074 (0.059—0.089)
0.130 (0.110—0.152)
0.093 (0.077—0.109)
COM
Failure rate 
0%
0%
0%
0%
0%
Gwet AC1 
0.991 (0.985—0.996)
0.986 (0.978—0.993)
0.987 (0.979—0.994)
0.992 (0.986—0.997)
0.985 (0.977—0.992)
Specificity 
0.997 (0.991—0.999)
0.997 (0.991—0.999)
0.997 (0.991—0.999)
0.999 (0.994—1.000)
0.994 (0.986—0.997)
Sensitivity (recall) 
0.915 (0.801—0.966)
0.851 (0.723—0.926)
0.872 (0.748—0.940)
0.851 (0.723—0.926)
0.915 (0.801—0.966)
Precision 
0.935 (0.825—0.978)
0.930 (0.814—0.976)
0.932 (0.818—0.977)
0.976 (0.874—0.996)
0.878 (0.758—0.943)
F1 score 
0.923 (0.860—0.972)
0.887 (0.812—0.947)
0.899 (0.825—0.956)
0.906 (0.837—0.966)
0.894 (0.824—0.954)
ΔOM
Failure rate 
0%
0.4% (A-4)
0%
0.1% (A-1)
0%
Gwet AC1 
0.997 (0.993—1.000)
0.991 (0.985—0.996)
0.996 (0.992—0.999)
0.989 (0.982—0.995)
0.994 (0.988—0.998)
Specificity 
0.999 (0.994—1.000)
0.999 (0.994—1.000)
0.999 (0.994—1.000)
0.999 (0.994—1.000)
0.998 (0.992—0.999)
Sensitivity (recall) 
0.960 (0.805—0.993)
0.720 (0.524—0.857)
0.920 (0.750—0.978)
0.750 (0.551—0.880)
0.960 (0.805—0.993)
Precision 
0.960 (0.805—0.993)
0.947 (0.754—0.991)
0.958 (0.798—0.993)
0.947 (0.754—0.991)
0.923 (0.759—0.979)
F1 score
0.958 (0.889—1.000)
0.815 (0.681—0.923)
0.937 (0.851—1.000)
0.835 (0.694—0.943)
0.940 (0.857—1.000)
CTM = current topical medications; ΔTM = proposed changes to topical medications; COM = current oral medications; ΔOM = proposed changes to 
oral medications; MAE = mean absolute error. Failure-rate notation: S = standardization failure; A = application programming interface (API) timeout 
failure, with the number indicating the number of notes that failed for each etiology.
Solages et al • GLLaucoMed for EHR Medication Extraction
5

---

<!-- Page 6 -->

matching for 55 (0.4%) CTM, 37 (0.3%) ΔTM, 0 (0%) 
COM, and 1 (0.01%) ΔOM queries (labels or LLM out-puts). The OpenFDA database was required for stan-dardization for 20 (0.1%) CTM, 11 (0.1%) ΔTM, 0 (0%) 
COM, and 1 (0.01%) ΔOM queries.
For CTM, Gwet AC1 ranged from 0.772 (Qwen) to 
0.898 (Claude). Claude had the highest F1 score at 0.985 
(95% CI: 0.980—0.989). The mean absolute error for the 
number of CTM ranged from 0.061 (Claude) to 0.153 
(Qwen). Distribution of errors is displayed in Figure 2A. 
Sensitivity of detecting the use of topical medications 
ranged from 0.957 (Grok) to 0.990 (Claude). Precision 
ranged from 0.970 (GPT) to 0.980 (Claude). For ΔTM, 
Gwet AC1 ranged from 0.889 (Grok) to 0.931 (GPT). 
Claude had the highest F1 score at 0.905 (95% CI: 
0.883—0.925). The mean absolute error for the number of 
changes in topical medications ranged from 0.074 (GPT) 
to 0.130 (Grok). Distribution of errors is displayed in 
Figure 2B. Sensitivity of detecting a change in topical 
medications ranged from 0.775 (DeepSeek) to 0.941 
(Claude). Precision ranged from 0.809 (Grok) to 0.917 
(GPT). For COM, Gwet AC1 ranged from 0.985 (Qwen) 
to 0.992 (Grok), and Claude had the highest F1 score at 
0.923 (95% CI: 0.860—0.972). For ΔOM, Gwet AC1 
ranged from 0.989 (Grok) to 0.997 (Claude), with Claude 
having the highest F1 score at 0.958 (95% CI: 
0.889—1.000).
Model performance for text analysis of positive cases 
only is shown in Table 2. For CTM, Claude had the highest 
exact match accuracy at 0.882 (95% CI: 0.864—0.898) and 
highest JI at 0.918 (95% CI: 0.905—0.931). Positive-case 
MAE for number of topical medications ranged from 
0.053 (Claude) to 0.178 (Qwen). For ΔTM, Claude had the 
highest exact match accuracy at 0.780 (95% CI: 
0.737—0.817) and highest JI at 0.827 (95% CI: 
0.796—0.860). Positive-case MAE for change in number of 
topical medications ranged from 0.197 (Claude) to 0.476 
(DeepSeek). For COM, Claude had the highest exact match 
accuracy at 0.872 (95% CI: 0.748—0.940) and the highest JI 
at 0.870 (95% CI: 0.766—0.957). For ΔOM positive cases, 
Claude had the highest JI at 0.922 (95% CI: 0.800—1.000) 
and the highest exact match accuracy at 0.920 (95% CI: 
0.750—0.978).
Model performance for individual components of the 
labels of positive cases is shown in Table 3. When 
evaluating medication names, Claude had the highest 
exact match accuracy at 0.948 (95% CI: 0.934—0.958) 
and highest JI at 0.968 (95% CI: 0.960—0.976) for CTM. 
For ΔTM, Claude had the highest exact match accuracy 
at 0.851 (95% CI: 0.814—0.883) and highest JI at 0.891 
(95% CI: 0.862—0.917). For COM, Claude and Qwen 
both had the highest exact match accuracy of 0.915 (95% 
CI: 0.801—0.966), while Qwen had the highest JI at 0.917 
(95% CI: 0.830—0.979). For ΔOM, Claude and Qwen 
both had the highest exact match accuracies of 0.920 
(95% CI: 0.750—0.978), while Qwen had the highest JI at 
0.941 (95% CI: 0.840—1.000).
Regarding model performance for frequency, Claude 
performed best across all tasks, with exact match accuracy 
ranging from 0.723 to 0.920. For model performance of
COM dosage, Claude had the highest exact match accuracy 
at 0.915 (95% CI: 0.801—0.966) and highest JI at 0.913 
(95% CI: 0.830—0.979). For ΔOM dosage, Claude had the 
highest exact match accuracy at 0.920 (95% CI: 
0.750—0.978) and highest JI at 0.938 (95% CI: 
0.840—1.000). For model performance of ΔTM change 
term (e.g., “start,” “increase”), Claude had the highest exact 
match accuracy at 0.752 (95% CI: 0.708—0.792) and 
highest JI at 0.899 (95% CI: 0.871—0.925). For ΔOM 
change term, Claude and Qwen both had the highest exact 
match accuracies of 0.920 (95% CI: 0.750—0.978), and 
Qwen had the highest JI of 0.941 (95% CI: 0.840—1.000).
We reviewed a random selection of 50 failed matches 
across the various tasks. The main cause of these mis-matches (50%—80% across tasks) was ambiguity in the 
clinical notes regarding current or proposed regimens (e.g., 
contradictory information in 2 sections of the note, ambi-guity about whether the patient was using medications as 
prescribed, or ambiguity about whether medications were 
currently used versus a proposed change). This ambiguity 
led labelers to use one data point for their labels while the 
LLM utilized another for its output. For example, one CTM 
case noted “takes Agn 2/2 OU (both eyes)” while separately 
documenting “Restart Brimonidine 2/2,” indicating uncer-tainty about the current medication status. Similarly, a ΔTM 
case documented “Latanoprost at bedtime both eyes” 
without any change term, immediately followed by explicit 
continuation phrasing for other medications (“Continue 
Dorzolamide… Continue Methazolamide… Continue 
Rhopressa…”). It was unclear whether latanoprost was a 
new prescription or an inadvertently unlabeled continua-tion. True logical errors in LLM reasoning appeared to 
comprise only 12% to 20% of failures. Large language 
model error rates were substantially higher in cases where 
the 2 human graders initially disagreed (41%) versus cases 
where they agreed (5%). This finding suggests that LLM 
errors were concentrated in genuinely ambiguous or chal-lenging cases. Table S4 contains examples of failures 
(available at www.ophthalmologyscience.org).
Discussion
In this study, the GLLaucoMed agentic workflow demon-strated strong performance for extracting medication in-formation in a standardized fashion from free-text EHR 
glaucoma clinical notes in a secure environment. Approx-imately 6 out of 10 eyes were currently on topical medi-cations, while clinicians proposed changes in topical 
medication regimens for approximately 2 out of 10 eyes in 
this cross-sectional analysis. Across the 4 tasks, multiple 
LLMs achieved high exact match accuracy and JI values 
when compared with expert-labeled reference standards. 
Overall, Claude appeared to be the strongest LLM across all 
tasks. The low MAE in estimates of the number of topical 
medications or change in topical medications reflects the 
high accuracy of this pipeline if outputs were quantified, 
which may be valuable to research applications. Use of the 
Microsoft Azure AI Foundry provided access to leading 
LLMs within secure containers to ensure no compromise of 
potential PHI. By using an agentic workflow followed by
Ophthalmology Science Volume 6, Number 11, November 2026
6

---

<!-- Page 7 -->

output standardization, the GLLaucoMed pipeline can 
provide rapid and accurate assessments of unstructured 
clinical notes to fully characterize the treatment intensity of 
glaucoma patients within EHR-derived data sets.
Model performance varied by task and label compo-nent. Claude and GPT were consistently among the 
strongest-performing models across extraction tasks, 
consistent with their relative standing on established 
third-party evaluation platforms, in which both models 
rank among the highest-performing systems across a 
broad range of language understanding benchmarks. 30 
However, these results do not provide model-internal
explanations for task-specific performance differences. 
Therefore, we did not entertain causal conclusions 
regarding why a particular model performed better on a 
specific task. Of note, we previously reported analyses of 
risk factors for glaucoma progression within clinical notes 
using a locally installed LLM. 17 When applying this local 
LLM workflow to these tasks, performance was poor (JI 
in 0.60—0.70 range) and required substantially longer 
processing times―a limitation that motivated our adop-tion of the Azure AI Foundry approach. Nonetheless, 
continued advances in open-weight models combined 
with optimized prompting and agentic pipeline design
Figure 2. Sina plots demonstrating the relationship between (A) the number of current topical medications and the difference between ground truth label 
and predicted value and (B) the number of changes in topical medications and the difference between ground truth label and predicted value. Predictions 
from Claude were utilized. Horizontal point spread is proportional to local density. Points are jittered for visibility.
Table 2. Model Performance Metrics of Text Analysis Among Positive Cases
Task
Metric
Claude
DeepSeek
GPT
Grok
Qwen
CTM
Jaccard Index 
0.918 (0.905—0.931)
0.848 (0.830—0.863)
0.896 (0.881—0.910)
0.858 (0.841—0.874)
0.809 (0.789—0.828)
N = 1354 Exact match accuracy 0.882 (0.864—0.898)
0.791 (0.769—0.812)
0.861 (0.842—0.879)
0.795 (0.772—0.815)
0.730 (0.705—0.753)
MAE 
0.053 (0.039—0.068)
0.137 (0.115—0.160)
0.082 (0.064—0.103)
0.166 (0.140—0.191)
0.178 (0.153—0.203)
ΔTM
Jaccard Index 
0.827 (0.796—0.860)
0.668 (0.626—0.711)
0.781 (0.743—0.818)
0.722 (0.681—0.765)
0.714 (0.672—0.756)
N = 404 
Exact match accuracy 0.780 (0.737—0.817)
0.619 (0.571—0.665)
0.749 (0.704—0.789)
0.670 (0.622—0.714)
0.659 (0.612—0.704)
MAE 
0.197 (0.151—0.250)
0.476 (0.396—0.559)
0.275 (0.210—0.344)
0.345 (0.271—0.420)
0.325 (0.267—0.389)
COM
Jaccard Index 
0.870 (0.766—0.957)
0.765 (0.638—0.872)
0.788 (0.660—0.894)
0.852 (0.745—0.936)
0.809 (0.702—0.915)
N = 47 
Exact match accuracy 0.872 (0.748—0.940)
0.766 (0.628—0.864)
0.787 (0.651—0.880)
0.851 (0.723—0.926)
0.809 (0.675—0.896)
ΔOM
Jaccard Index 
0.922 (0.800—1.000)
0.677 (0.480—0.840)
0.877 (0.760—1.000)
0.583 (0.375—0.792)
0.841 (0.680—0.960)
N = 25
Exact match accuracy
0.920 (0.750—0.978)
0.680 (0.484—0.828)
0.880 (0.700—0.958)
0.583 (0.388—0.755)
0.840 (0.653—0.936)
CTM = current topical medications; ΔTM = proposed changes to topical medications; COM = current oral medications; ΔOM = proposed changes to 
oral medications; MAE = mean absolute error.
Positive cases were defined as reference-standard labels that were not None or Unspecified.
Solages et al • GLLaucoMed for EHR Medication Extraction
7

---

<!-- Page 8 -->

may eventually make locally deployed solutions viable 
for tasks of this complexity.
The ability of LLMs to identify changes in topical 
treatment is a key aspect of this work. When a treatment 
change occurs, can the LLM identify the change and fully 
characterize it? Sensitivity for ΔTM (i.e., how well the 
model correctly identified that a treatment change occurred) 
was 0.941 for Claude and 0.874 for GPT, while precision 
(i.e., how often a change had truly occurred when the model 
predicted a change) was 0.872 for Claude and 0.917 for 
GPT. When evaluating the text of positive cases, exact 
match accuracy and JI were 0.780 and 0.827 for Claude and 
0.749 and 0.781 for GPT, respectively. These values were 
lower compared to those of the other 3 tasks, potentially due 
to the complex nature of distinguishing change within a 
clinical note, which can be challenging given potential 
contradictory information in different sections of the note or 
ambiguity regarding current medications (Table S4).
Analysis of multiple chronological notes per subject may 
improve model performance. Performance was also more 
variable across models for the CTM and ΔTM tasks. 
Again, this difference in performance may be attributable 
to the greater diversity and number of topical medications 
compared to oral medications, resulting in greater
complexity. 
Among positive cases, medication name extraction 
consistently outperformed frequency extraction, particularly 
for topical medication tasks. For CTM, Claude achieved 
exact match accuracies of 0.948 and 0.823 for medication 
name and frequency, respectively, while for ΔTM, Claude 
achieved exact match accuracies of 0.851 and 0.723 for 
medication name and frequency, respectively. This 
distinction carries meaningful clinical implications. Medi-cation name recognition alone is insufficient for complete 
treatment characterization, but accurate identification of a 
medication name (or a change in medication name) is more
Table 3. Model Performance Metrics When Evaluating Individual Components of Positive Cases
Claude 
DeepSeek 
GPT 
Grok 
Qwen
CTM 
Medication name 
Jaccard Index 
0.968 (0.960—0.976) 
0.914 (0.903—0.928) 
0.956 (0.947—0.965) 
0.909 (0.896—0.922) 
0.891 (0.877—0.905) 
Exact match accuracy 
0.948 (0.934—0.958) 
0.869 (0.850—0.886) 
0.928 (0.913—0.940) 
0.856 (0.836—0.874) 
0.825 (0.804—0.844) 
Frequency 
Jaccard Index 
0.943 (0.932—0.954) 
0.888 (0.872—0.902) 
0.931 (0.920—0.943) 
0.893 (0.879—0.906) 
0.866 (0.850—0.881) 
Exact match accuracy 
0.823 (0.802—0.843) 
0.755 (0.731—0.777) 
0.801 (0.779—0.822) 
0.748 (0.724—0.771) 
0.712 (0.687—0.735) 
ΔTM 
Medication name 
Jaccard Index 
0.891 (0.862—0.917) 
0.711 (0.670—0.748) 
0.835 (0.801—0.867) 
0.807 (0.770—0.841) 
0.786 (0.746—0.823) 
Exact match accuracy 
0.851 (0.814—0.883) 
0.663 (0.616—0.708) 
0.808 (0.767—0.844) 
0.757 (0.713—0.797) 
0.739 (0.694—0.779) 
Frequency 
Jaccard Index 
0.862 (0.831—0.892) 
0.700 (0.656—0.742) 
0.820 (0.785—0.856) 
0.768 (0.727—0.806) 
0.761 (0.724—0.800) 
Exact match accuracy 
0.723 (0.677—0.764) 
0.589 (0.541—0.636) 
0.682 (0.635—0.725) 
0.645 (0.597—0.690) 
0.632 (0.584—0.678) 
Change term 
Jaccard Index 
0.899 (0.871—0.925) 
0.723 (0.682—0.764) 
0.834 (0.799—0.865) 
0.804 (0.767—0.840) 
0.788 (0.750—0.826) 
Exact match accuracy 
0.752 (0.708—0.792) 
0.594 (0.546—0.641) 
0.697 (0.650—0.739) 
0.675 (0.628—0.719) 
0.654 (0.606—0.699) 
COM 
Medication name 
Jaccard Index 
0.914 (0.830—0.979) 
0.850 (0.745—0.936) 
0.872 (0.766—0.957) 
0.852 (0.745—0.936) 
0.917 (0.830—0.979) 
Exact match accuracy 
0.915 (0.801—0.966) 
0.851 (0.723—0.926) 
0.872 (0.748—0.940) 
0.851 (0.723—0.926) 
0.915 (0.801—0.966) 
Frequency 
Jaccard Index 
0.871 (0.766—0.957) 
0.766 (0.638—0.872) 
0.809 (0.681—0.915) 
0.854 (0.745—0.957) 
0.828 (0.723—0.915) 
Exact match accuracy 
0.872 (0.748—0.940) 
0.766 (0.628—0.864) 
0.809 (0.675—0.896) 
0.851 (0.723—0.926) 
0.830 (0.699—0.911) 
Dosage 
Jaccard Index 
0.913 (0.830—0.979) 
0.850 (0.745—0.957) 
0.850 (0.745—0.936) 
0.851 (0.745—0.936) 
0.874 (0.766—0.957) 
Exact match accuracy 
0.915 (0.801—0.966) 
0.851 (0.723—0.926) 
0.851 (0.723—0.926) 
0.851 (0.723—0.926) 
0.872 (0.748—0.940) 
ΔOM 
Medication name 
Jaccard Index 
0.940 (0.840—1.000) 
0.696 (0.500—0.860) 
0.900 (0.780—1.000) 
0.726 (0.542—0.896) 
0.941 (0.840—1.000) 
Exact match accuracy 
0.920 (0.750—0.978) 
0.680 (0.484—0.828) 
0.880 (0.700—0.958) 
0.708 (0.508—0.851) 
0.920 (0.750—0.978) 
Frequency 
Jaccard Index 
0.938 (0.840—1.000) 
0.698 (0.520—0.860) 
0.899 (0.780—1.000) 
0.684 (0.500—0.854) 
0.901 (0.780—1.000) 
Exact match accuracy 
0.920 (0.750—0.978) 
0.680 (0.484—0.828) 
0.880 (0.700—0.958) 
0.667 (0.467—0.820) 
0.880 (0.700—0.958) 
Dosage 
Jaccard Index 
0.938 (0.840—1.000) 
0.698 (0.520—0.860) 
0.901 (0.780—1.000) 
0.640 (0.458—0.812) 
0.901 (0.780—1.000) 
Exact match accuracy 
0.920 (0.750—0.978) 
0.680 (0.484—0.828) 
0.880 (0.700—0.958) 
0.625 (0.427—0.788) 
0.880 (0.700—0.958) 
Change term 
Jaccard Index 
0.940 (0.840—1.000) 
0.701 (0.520—0.880) 
0.899 (0.760—1.000) 
0.731 (0.542—0.875) 
0.941 (0.840—1.000) 
Exact match accuracy 
0.920 (0.750—0.978) 
0.680 (0.484—0.828) 
0.880 (0.700—0.958) 
0.708 (0.508—0.851) 
0.920 (0.750—0.978)
CTM = current topical medications; ΔTM = proposed changes to topical medications; COM = current oral medications; ΔOM = proposed changes to 
oral medications.
Ophthalmology Science Volume 6, Number 11, November 2026
8

---

<!-- Page 9 -->

likely to be considered a key detail by clinicians than 
capturing frequency or a frequency change. Frequency data 
have limited interpretive value without the associated 
medication name. This difference makes medication name 
arguably the more important field for treatment intensity 
modeling. The lower performance on frequency extraction 
likely reflects greater documentation variability; frequency 
may be omitted, or notes may contain internally contra-dictory information. While errors in frequency were more 
common, their potential to bias downstream applications 
may be partially offset by the relatively low rate of fre-quency changes (approximately 13% of all changes). 
Treatment-change extraction errors likely carry greater 
consequence for longitudinal applications, in which false-positives or false-negatives could distort treatment-timeline analyses. Future work evaluating longitudinal 
validation (i.e., analysis of multiple longitudinal notes 
together) will be highly valuable in this regard.
There is no established, consensus precision or recall 
threshold that must be met for utilization in clinical 
research, as acceptable performance depends on the inten-ded downstream application. A systematic review found 
that labor-intensive manual medical record abstraction had 
a pooled error rate of 7%, providing a useful comparator for 
these LLM-based workflows. 31 Prior work has suggested 
that errors in natural language processing text analysis are 
unlikely to significantly impact downstream modeling 
applications at a population level. 32
The LLM pipeline was deployed through Azure AI 
Foundry within the University of Miami’s secure, 
enterprise-managed cloud environment. Large language 
models ran in logically isolated, sandboxed containers in 
this study, ensuring zero cross-tenant data exposure. All 
PHI was strictly protected using end-to-end encryption, and 
secure access credentials were managed by the University 
of Miami’s established governance processes. Our work-flow was implemented within the university’s existing 
Microsoft Azure enterprise environment. Deployment at 
other institutions would first require an executed business 
associate agreement to confirm HIPAA compliance. Such 
agreements are becoming more commonplace in health care 
to securely leverage artificial intelligence resources in 
clinical care. Aside from business associate agreement 
execution, deployment would require access to an institu-tional Azure tenant and existing organizational authentica-tion services, but no specialized on-premises hardware, 
since compute and storage resources are provisioned within 
the Azure cloud. Such a workflow is most readily deploy-able at health systems that maintain an enterprise Azure 
instance. Institutions using alternative cloud platforms 
would require analogous infrastructure and local configu-ration. Institution-specific LLM workflows would require 
validation using a locally adjudicated reference data set to 
optimize prompt and standardization scripts, likely the most 
resource-intensive step. If locally deployed by contributing 
members of databases such as the American Academy of 
Ophthalmology IRIS Registry, such standardized outputs 
derived from unstructured notes could serve as additional 
visit-level data. Access to such data would substantially
strengthen the quality of research initiatives possible with 
these databases.
Prior natural language processing approaches in 
ophthalmology applied supervised named entity recognition 
methods to glaucoma medication extraction from clinical 
notes. 12 Majid et al demonstrated strong performance of 
LLMs for ophthalmic medication named entity 
recognition by extracting medication name, route, 
laterality, and frequency. 13 However, the unit of analysis 
in this study was an isolated line of text rather than the 
entire clinical note. A subsequent study benchmarking 
GPT-5, LLaMA 3.1—70B, and Mistral 7B expanded 
LLM-based ophthalmology extraction to full progress notes 
and multiple clinical entity categories, but its target entities 
were broad ophthalmic findings rather than medication 
regimens. 33 The present study advances prior work in 3 key 
aspects: extraction was performed on complete clinical 
notes rather than isolated lines of text, proposed 
medication changes were captured in addition to current 
medication use, and extraction was implemented within a 
staged agentic workflow incorporating validation and 
conditional revision steps. In terms of performance, Lin 
et al achieved an F1 of 0.909 for current-medication 
extraction, and Majid et al reported a best micro-averaged 
F1 of 0.962 (GPT-4) for ophthalmic medication named 
entity recognition. Our current topical-medication F1 scores 
(0.968—0.985) are comparable to or modestly exceed these 
benchmarks while additionally operating on complete 
clinical notes and capturing proposed medication changes― 
a more clinically representative and demanding task 
than isolated-line extraction. This design allowed 
the GLLaucoMed pipeline to capture clinically actionable 
treatment-plan 
information 
comprehensively, 
with 
the staged extraction, validation, and revision architecture 
contributing to the observed accuracy.
The standardization step in our pipeline was another 
strength of this study. Model outputs and expert labels were 
not compared in raw free-text form but rather in a stan-dardized format. The script mapped brand to generic names, 
normalized frequencies and durations, removed extra 
verbiage, and used well-established fuzzy matching 
methods to address typographical errors. The script featured 
key flexibility in also being able to access the FDA drug 
database. Standardization was essential given significant 
variation in how medication names were written and fre-quencies were expressed. The low number of standardiza-tion failures supports the feasibility of pairing LLM 
extraction with deterministic post-processing before quan-titative evaluation.
Several limitations should be acknowledged. The study 
was conducted using clinical notes from a single institution, 
which may limit generalizability to other ophthalmology 
practices that feature different documentation styles. 
However, it is worth noting that notes were drawn from 20 
different BPEI glaucoma specialists, representing diversity 
in note styles. Only one section of the prompts (describing a 
unique frequency notation convention used at BPEI) and 
the reference section (containing acronyms and abbrevia-tions) were institution-specific. Second, successful
Solages et al • GLLaucoMed for EHR Medication Extraction
9

---

<!-- Page 10 -->

deployment of these LLMs requires access to the Azure AI 
Foundry. While access may be limited currently to larger 
academic institutions, we believe that this barrier may be 
overcome as accessibility increases over time. Third, 
although the standardization script reduced variation in 
medication naming and formatting, final performance 
metrics depended on the accuracy of both model extraction 
and postprocessing. In addition, concentration-level details 
were not evaluated in this study since topical medication 
concentrations were not consistently documented in the 
notes. Finally, this study did not compare the performance 
of various reasoning levels within each LLM since our 
objective was direct head-to-head model comparison. 
Higher reasoning settings could plausibly improve extrac-tion performance, but this approach would come at the cost 
of greater computational expense and a potentially higher 
rate of hallucinations―a trade-off warranting its own risk-benefit analysis. Token usage and associated costs were not 
tracked in this workflow. However, cost analysis represents 
a meaningful consideration for large-scale deployments.
Future efforts may focus on validating the GLLaucoMed 
workflow at other institutions. The prompts in this work can
be modified to include institution-specific patterns, partic-ularly with a “few-shot” approach to capture institution-specific writing styles. This approach can also be 
extended to nonglaucoma encounters, pediatric patients, or 
other areas in ophthalmology to capture key data from 
unstructured notes. Longitudinal assessments of medication 
status may also be considered in future work, in which the 
workflow is adapted by providing the model with multiple 
sequential notes for a given patient. The model could then 
be prompted to utilize the set of notes to determine the 
current medication regimen and proposed changes at a 
specific time point.
In summary, the GLLaucoMed pipeline demonstrated 
strong performance for extracting structured glaucoma 
medication information from unstructured EHR clinical 
notes in a secure environment. This agentic workflow per-formed particularly well for medication name extraction 
and quantification of medications. These findings support 
the potential role of secure LLM agentic workflows for 
transforming free-text clinical notes into structured medi-cation data for further research use.
Footnotes and Disclosures
Originally received: May 7, 2026.
Final revision: July 23, 2026.
Accepted: August 7, 2026.
Available online: August 17, 2026. Manuscript no. XOPS-D-26-00554.
1 Bascom Palmer Eye Institute, University of Miami Miller School of 
Medicine, Miami, Florida.
2 Department of Ophthalmology and Visual Sciences, Escola Paulista de 
Medicina Universidade Federal de São Paulo, São Paulo, São Paulo, 
Brazil.
3 Department of Ophthalmology, Olive View — UCLA Medical Center, 
Sylmar, California.
4 Miller School of Medicine, University of Miami, Miami, Florida. 
Disclosure(s):
All authors have completed and submitted the ICMJE disclosures form. 
The author(s) have made the following disclosure(s):
R.S.: Royalties or licenses — Eyetec - Slit Smart; Consultant — Bausch & 
Lomb, AmWins, Brazilian Council of Ophthalmology; Honoraria — 
Bausch & Lomb; Patents planned, issued or pending — Orbitau; Stock or 
stock options — Redcheck, Orbitau, Forevision.
N.E.G.: Travel expenses — AbbVie, Sight Sciences; Participation on a 
Data Safety Monitoring Board or Advisory Board — AbbVie.
F.A.M.: Financial support — Glaucoma Research Foundation, Research to 
Prevent Blindness; Grants — Google Inc, Heidelberg Engineering, 
Novartis, Reichert; Consultant — Abbvie, Annexon, Astellas, Carl Zeiss 
Meditec, Enavate Sciences, Galimedix, InjectSense Inc, ONL Therapeu-tics, Perfuse Therapeutics, Perceive Bio, Stealth Biotherapeutics, Stuart 
Therapeutics, Thea Pharmaceuticals; Patents planned, issued or pending — 
nGoggle Inc.
S.S.S.: Consultant — AbbVie, Nova Eye Medical, Lumata Health; Stock or 
stock options — Lumata Health.
This study was supported by the NIH EY036593 (FAM) and NIH K23 
EY033831 (SSS) grants.
HUMAN SUBJECTS: Human subjects were included in this study. This 
study was approved by the Institutional Review Board at the University of
Miami. The requirement for informed consent was waived because of the 
retrospective nature of this work. This work adhered to the Declaration of 
Helsinki and complied with the Health Insurance Portability and 
Accountability Act (HIPAA) for maintaining patient confidentiality.
No animal subjects were used in this study.
Author Contributions:
Conception and design: Solages, Scherer, Swaminathan
Analysis and interpretation: Solages, Scherer, Kang, Medeiros, 
Swaminathan
Data collection: Solages, Scherer, Samico, Gutkind, Kang, Medeiros, 
Swaminathan
Obtained funding: Medeiros, Swaminathan
Overall responsibility: Solages, Scherer, Samico, Gutkind, Kang, 
Medeiros, Swaminathan
Abbreviations and Acronyms:
API = application programming interface; BID = twice daily; 
BPEI = Bascom Palmer Eye Institute; CI = confidence interval; 
COM = current oral medications; CTM = current topical medications; 
EHR = electronic health record; FDA = US Food and Drug Adminis-tration; HIPAA = Health Insurance Portability and Accountability Act; 
IOP = intraocular pressure; IRIS Registry = IRIS Registry (Intelligent 
Research in Sight); JI = Jaccard Index; JSON = JavaScript Object No-tation; LLM = large language model; MAE = mean absolute error; 
ΔOM = changes to oral medications; PHI = protected health information; 
QID = 4 times daily; SD = standard deviation; TID = 3 times daily; 
ΔTM = changes to topical medications.
Keywords:
Large language model, Electronic health records, Glaucoma, Clinical 
notes, Unstructured data.
Correspondence:
Swarup S. Swaminathan, MD, Bascom Palmer Eye Institute, 900 NW 17th 
St, Miami, FL 33136. E-mail: sswaminathan@med.miami.edu.
Ophthalmology Science Volume 6, Number 11, November 2026
10

---

<!-- Page 11 -->

References
1. Davuluru SS, Jess AT, Kim JSB, et al. Identifying, under-standing, and addressing disparities in glaucoma care in the 
United States. Transl Vis Sci Technol. 2023;12:18.
2. Ehrlich JR, Burke-Conte Z, Wittenborn JS, et al. Prevalence 
of glaucoma among US adults in 2022. JAMA Ophthalmol. 
2024;142:1046—1053.
3. Wagner IV, Stewart MW, Dorairaj SK. Updates on the 
diagnosis and management of glaucoma. Mayo Clin Proc 
Innov Qual Outcomes. 2022;6:618—635.
4. Hsiao CJ, Hing E. Use and characteristics of electronic health 
record systems among office-based physician practices: 
United States, 2001-2013. NCHS Data Brief. 2014;143:1—8.
5. Kim MK, Rouphael C, McMichael J, et al. Challenges in and 
opportunities for electronic health record-based data analysis 
and interpretation. Gut Liver. 2024;18:201—208.
6. Chen JS, Lin WC, Yang S, et al. Development of an open-source annotated glaucoma medication dataset from clinical 
notes in the electronic health record. Transl Vis Sci Technol. 
2022;11:20.
7. Seinen TM, Kors JA, van Mulligen EM, Rijnbeek PR. Using 
structured codes and free-text notes to measure information 
complementarity in electronic health records: feasibility and 
validation study. J Med Internet Res. 2025;27:e66910.
8. Chen JS, Lin WC, Kaluzny JV, et al. Discrepancies in 
ophthalmic medication documentation for glaucoma patients. 
Ophthalmol Sci. 2022;2:100091.
9. Bacon TS, Fan KC, Desai MA. Electronic medical record and 
glaucoma medications: connecting the medication reconcili-ation with adherence. Clin Ophthalmol. 2016;10:221—225.
10. Musch DC, Gillespie BW, Lichter PR, et al. Visual field 
progression in the Collaborative Initial Glaucoma Treatment 
Study the impact of treatment and other baseline factors. 
Ophthalmology. 2009;116:200—207.
11. Radcliffe NM, Shah M, Samuelson TW. Challenging the 
"Topical Medications-First" approach to glaucoma: a treatment 
paradigm in evolution. Ophthalmol Ther. 2023;12:2823—2839.
12. Lin WC, Chen JS, Kaluzny J, et al. Extraction of active 
medications and adherence using natural Language processing 
for glaucoma patients. AMIA Annu Symp Proc. 2021;2021: 
773—782.
13. Majid I, Mishra V, Ravindranath R, Wang SY. Evaluating the 
performance of large Language models for named entity 
recognition in ophthalmology clinical free-text notes. AMIA 
Annu Symp Proc. 2024;2024:778—787.
14. Qiu J, Lam K, Li G, et al. LLM-based agentic systems in 
medicine and healthcare. Nat Machine Intelligence. 2024;6: 
1418—1420.
15. Gallo Afflitto G, Swaminathan SS. Racial-ethnic disparities in 
concurrent rates of peripapillary & macular OCT parameters 
among a large glaucomatous clinical population. Eye (Lond). 
2024;38:2711—2717.
16. Swaminathan SS, Berchuck SI, Rao JS, Medeiros FA. Per-formance of linear mixed models in estimating structural rates 
of glaucoma progression using varied random effect distri-butions. Ophthalmol Sci. 2024;4:100454.
17. Bhatnagar A, Scherer R, Samico GA, et al. Identification of 
risk factors for glaucoma progression in free-text clinical
notes using a local large language model. Transl Vis Sci 
Technol. 2026;15:13.
18. Agrawal M, Hegselmann S, Lang H, et al. Large language
models are few-shot clinical information extractors. In Pro-ceedings of the 2022 Conference on Empirical Methods in 
Natural Language Processing. Abu Dhabi, United Arab 
Emirates: Association for Computational Linguistics; 2022.
19. Hu Y, Chen Q, Du J, et al. Improving large language models
for clinical named entity recognition via prompt engineering. 
J Am Med Inform Assoc. 2024;31:1812—1820.
20. Shah K, Xu AY, Sharma Y, et al. Large language model
prompting techniques for advancement in clinical medicine. 
J Clin Med. 2024;13:5101.
21. Tian J, Fard P, Cagan C, et al. An autonomous agentic
workflow for clinical detection of cognitive concerns using 
large language models. NPJ Digit Med. 2026;9:51.
22. Yuan H. Agentic large language models for healthcare: cur-rent progress and future opportunities. Med Adv. 2025;3: 
37—41.
23. Polat F, Tiddi I, Groth P. Testing prompt engineering methods
for knowledge extraction from text. Semantic Web. 2025;16: 
SW-243719.
24. Sivarajkumar S, Kelley M, Samolyk-Mazzanti A, et al. An
empirical evaluation of prompting strategies for large lan-guage models in zero-shot clinical natural language process-ing: algorithm development and validation Study. JMIR Med 
Inform. 2024;12:e55318.
25. Wei J, Wang X, Schuurmans D, et al. Chain-of-thought
prompting elicits reasoning in large language models. Adv 
Neural Inf Process Syst. 2022;35:24824—24837.
26. Zhao C, Sahni S. Linear space string correction algorithm
using the Damerau-Levenshtein distance. BMC Bioinformat-ics. 2020;21(Suppl 1):4.
27. Sauleau EA, Paumier JP, Buemi A. Medical record linkage in
health information systems by approximate string matching 
and clustering. BMC Med Inform Decis Mak. 2005;5:32.
28. Gottlieb A, Stein GY, Ruppin E, et al. A method for inferring
medical diagnoses from patient similarities. BMC Med. 
2013;11:194.
29. Eelbode T, Bertels J, Berman M, et al. Optimization for
medical image segmentation: theory and practice when eval-uating with dice Score or Jaccard index. IEEE Trans Med 
Imaging. 2020;39:3679—3690.
30. Artificial Analysis, LLM Leaderboard: comparison of AI
models from OpenAI, Anthropic, Google, SpaceXAI & 
others, Artificial Analysis. https://artificialanalysis.ai/leader-boards/models. Accessed May 7, 2026.
31. Garza MY, Williams T, Ounpraseuth S, et al. Error rates of
data processing methods in clinical research: a systematic 
review and meta-analysis of manuscripts identified through 
PubMed. Int J Med Inform. 2025;195:105749.
32. Lan Z, Turchin A. Impact of possible errors in natural lan-guage processing-derived data on downstream epidemiologic 
analysis. JAMIA Open. 2023;6:ooad111.
33. Majid I, Ruan FY, Wang SY. Benchmarking GPT-5, LLaMA,
and mistral for clinical named entity recognition in ophthal-mology progress notes. Transl Vis Sci Technol. 2026;15:17.
Solages et al • GLLaucoMed for EHR Medication Extraction
11

---
