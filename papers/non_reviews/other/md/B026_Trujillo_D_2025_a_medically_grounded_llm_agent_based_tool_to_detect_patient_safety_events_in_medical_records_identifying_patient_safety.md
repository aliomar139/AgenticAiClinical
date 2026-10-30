---
title: "A medically grounded LLM agent-based tool to detect patient safety events in medical records: Identifying patient safety events with large language models."
first_author: "Trujillo D"
year: 2025
doi: "10.64898/2025.12.16.25342438"
pmid: "41445638"
pmcid: "PMC12724158"
study_type: "Empirical study"
source_pdf: "../pdf/B026_Trujillo_D_2025_a_medically_grounded_llm_agent_based_tool_to_detect_patient_safety_events_in_medical_records_identifying_patient_safety.pdf"
total_pages: 15
---

# A medically grounded LLM agent-based tool to detect patient safety events in medical records: Identifying patient safety events with large language models.

**Authors:** Trujillo D, Wang D, Bahr N  
**Year:** 2025  
**Journal:** medRxiv  
**PMID:** 41445638  
**PMCID:** PMC12724158  
**DOI:** 10.64898/2025.12.16.25342438  
**Source PDF:** [B026_Trujillo_D_2025_a_medically_grounded_llm_agent_based_tool_to_detect_patient_safety_events_in_medical_records_identifying_patient_safety.pdf](../pdf/B026_Trujillo_D_2025_a_medically_grounded_llm_agent_based_tool_to_detect_patient_safety_events_in_medical_records_identifying_patient_safety.pdf)

---

<!-- Page 1 -->

A medically grounded LLM agent–based tool to detect patient safety events in medical records
Identifying patient safety events with large language models
Diego Trujillo1,2, Dulin Wang3, Nathan Bahr4, Tina Yi–Jin Hsieh2,5, Byeongyeon Cho1,5, Garth Meckler6,
Matthew Hansen4, Carl Eriksson7, Kyu Seo Kim8, Steven Bedrick8, Xiaoqian Jiang3,†, and Jeanne-Marie Guise1,2,†
1Center for Learning Health Care Delivery, Beth Israel Deaconess Medical Center, Boston, Massachusetts
2Department of Obstetrics Gynecology and Reproductive Medicine, Beth Israel Deaconess Medical Center and Harvard Medical
School, Boston, Massachusetts
3McWilliams School of Biomedical Informatics, UTHealth, Houston, Texas
4Department of Emergency Medicine, Oregon Health and Science University, Portland, Oregon
5Department of Biomedical Informatics, Harvard Medical School, Boston, Massachusetts
6Department of Pediatrics and Emergency Medicine, University of British Columbia, Vancouver, Canada
7Department of Pediatrics, Oregon Health and Science University, Portland, Oregon
8Department of Medical Informatics and Clinical Epidemiology, Oregon Health and Science University, Portland, Oregon
†Joint senior author
Abstract
Large language models (LLMs) have shown incredible promise in medicine. While LLMs may be particularly useful
in areas requiring extensive review of clinical records, their use remains limited due to their tendency to hallucinate
and fabricate information. Hallucination issues, as well as their consequences, are exacerbated in low–probability,
high–stakes scenarios such as rare adverse safety events or medical errors. We present SAFE–AI (Structured and
Automated Framework for Explainable AI), a novel method for clinical decision making that combines the strengths
of clinical expert knowledge with LLMs in an ontology–driven model that minimizes hallucinations using strict rules.
We test this method to identify medication errors in medical charts. We collected a sample of 18,402 lines of clinical
information from 300 EMS clinical charts that were independently dually reviewed by two expert physicians for
epinephrine adverse safety events (ASEs), with 96% inter-rater agreement. We tested SAFE–AI against these labels,
achieving human–like performance in detecting epinephrine overdoses with 97.9% accuracy, and 91.6% accuracy
in identifying delays in epinephrine administration, greatly outperforming baseline LLMs models. Notably, some
disagreements between clinicians and the model were found to be justifiable differences in judgment rather than errors.
SAFE-AI presents a novel approach for clinical AI applications that addresses two key limitations of current machine
learning methods: 1) over-reliance on probabilistic pattern recognition instead of established medical knowledge, and
2) perpetuation of biases present in training data. This framework is easily adaptable to a range of clinical applications,
paving the way for provable and trustworthy AI in medicine.
Author Summary
LLMs have shown promise in analyzing clinical records but their use is limited due to their tendency to hallucinate
and fabricate information. Misinformation could threaten patient safety and jeopardize trust. We developed SAFE–AI
(Structured and Automated Framework for Explainable AI), which combines knowledge from clinical experts with
LLM inference to detect adverse safety events (ASEs) with minimal errors. We tested our method in identifying
medication errors in medical charts and compared results to reviews by expert physicians. Our method detected
epinephrine delays and overdoses with a high level of accuracy. SAFE-AI presents a novel approach for clinical AI
applications that overcomes reliance on pattern recognition instead of medical knowledge biases present in training
data.
1
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint 
NOTE: This preprint reports new research that has not been certified by peer review and should not be used to guide clinical practice.

---

<!-- Page 2 -->

Introduction
1
It is estimated that over 250,000 adverse safety events (ASEs) occur annually in the United States among patients
2
receiving medical care, resulting in more than 100,000 patient deaths [1, 2, 3]. ASEs, such as medication, diagnostic,
3
or procedural errors; miscommunications; and healthcare-associated infections, pose significant risks to patient safety
4
in healthcare settings. The current standard for detecting ASEs is for expert clinicians to manually review clinical
5
records [4, 5]. Manual chart reviews are labor-intensive, slow, and costly. Consequently, ASEs are undetected and
6
under-reported, with over 95% of documented ASEs in medical records not being included in the official records,
7
which hampers quality improvement and patient safety efforts [6].
8
Recently, artificial intelligence (AI) and particularly large language models (LLMs), have shown promise for aug-9
menting healthcare professionals’ abilities to analyze complex medical data. However, these models have limitations
10
such as the propensity for LLMs to “hallucinate” – giving fabricated or fictional information that can be misleading
11
and dangerous in clinical settings [7, 8, 9]. Recent studies have shown that their performance is highly conditional
12
on the probability of the correct outcome [10]. As ASEs are relatively uncommon events, LLMs alone are not likely
13
to correctly identify them. Even more troubling are some recent analyses of LLM robustness, showing the results of
14
LLM requests are greatly dependent on the specific phrasing used [11].
15
LLM hallucination is most evident when the model is asked to perform reasoning-based tasks, but is greatly mitigated
16
when limited to extracting information. This is demonstrated by the success of techniques such as retrieval-augmented
17
generation (RAG) [12], where the prompt is augmented with additional context from relevant databases before query-18
ing the LLM. retrieval-augmented generation (RAG) improves LLM performance and reduces hallucinations by up to
19
26% [13]. By including context, and potentially the solution, in the prompt, the model acts as an information retrieval
20
system. However, while RAG is successful in improving the results of LLMs, it does not offer any true protection
21
against hallucinations, and still behaves as a black box, lacking explainability and verifiability.
22
To address these challenges, we developed SAFE–AI (Structured and Automated Framework for Explainable AI), an
23
automated decision-making framework that merges state-of-the-art AI models with structured clinical knowledge. By
24
combining the capabilities of LLMss with dynamic prompting and automatic decision–making based on deterministic
25
logic, SAFE–AI offers fast and reliable identification of ASEs from both free-text clinical notes and structured data
26
sources. Our approach seeks to bridge the gap between clinician knowledge and fast, automatic ASE detection. Our
27
objective was to test the ability of SAFE-AI in reviewing EMS charts for medication errors, specifically potentially
28
lethal overdoses or delays in administering Epinephrine in pediatric out-of-hospital cardiac arrest (OHCA) care [14].
29
We test this approach on epinephrine dosing and timing – two serious ASEs in – and compare against baseline LLMs
30
and human reviewers.
31
2
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 3 -->

Methods
32
Figure 1: SAFE–AI process diagram. a) An emergency medical services (EMS) chart containing both structured
and unstructured information is taken as input; b) an ontology of ASE–related concepts is defined, also defining
relationships between concepts; c) inputs to the ontology are extracted from the text and a coding LLM translates the
guidelines into executable code for the intermediate nodes in the ontology; d) the complete program makes a final
determination by executing the graph with the extracted inputs.1
3
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 4 -->

Overview
33
SAFE–AI is structured in four major steps (Figure 1). Firstly, an ontology of epinephrine errors is defined by clinician
34
experts using established clinical guidelines, and this ontology is converted into a directed graph. Secondly, an LLM
35
is used to retrieve initial nodes in the graph – such as patient age and weight – from an unstructured patient chart.
36
Thirdly, a coding LLM translates the guidelines defined in the ontology into executable code. Lastly, a final prediction
37
is made by executing the computational graph of all nodes from the initial inputs retrieved by the LLM to the final
38
output node. Thus, the only source of hallucination stems from the initial information extraction - a far simpler task
39
for LLMs to perform accurately.
40
Data Collection
41
We acquired a sample of 5089 pediatric OHCA patient care charts from 2014 to 2019 from a large nationwide provider
42
of EMS transports using the National Emergency Medical Services Information System (NEMSIS) standard [15]. The
43
study was approved by Beth Israel Deaconess Medical Center’s Institutional Review Board as exempt. We randomly
44
selected 409 charts to build a gold standard and test our system’s performance. Inclusion/exclusion criteria are shown
45
in Figure 2. The final sample contained 300 charts and 18,402 lines of clinical information.
46
Figure 2: Excluded and reviewed charts.
1Created in BioRender. Hsieh, T. (2025) https://BioRender.com/r57y548
4
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 5 -->

Clinical experts in pediatric Emergency Medicine and Critical Care independently verified inclusion status and de-47
termined presence of ASEs. Following a process described in previous studies [16, 14, 17], board-certified clinical
48
experts used a validated PEDS tool to independently review medical records for ASEs. Reviewers underwent rigorous
49
training and were required to have at least 80% agreement before they were allowed to independently review. Every
50
chart was randomly assigned to two independent reviewers and disagreements were resolved by complete consensus.
51
We used Gwet’s AC1 to measure inter-rater agreement for epinephrine ASEs [18]. We have used this measure in
52
previous studies [19] to overcome the “kappa paradox” [20], wherein the low prevalence of events, such as severe
53
ASEs, could result in low scores despite high agreement among raters [18, 21, 22].
54
Data preprocessing
55
Charts in the National Emergency Medical Services Information System (NEMSIS) standard contain unstructured
56
narratives and structured fields [15]. We used manually-crafted templates, such as “the patient weighs X kg”, to
57
generate sentences from structured fields, following the strategy used by TabLLM [23]. Unstructured narratives were
58
tokenized into sentences with Python’s Natural Language Toolkit [24]. The tokenized and templated sentences were
59
combined into a single document and used as input for the LLM to perform information extraction.
60
Ontology of epinephrine errors
61
To demonstrate the capabilities of the SAFE–AI framework, we created an ontology to formalize epinephrine ASEs. In
62
previous work [17, 16] we created a classification system that defined epinephrine ASE as failure to administer when
63
indicated, a delay to administer epinephrine within 10 minutes of arrival, and administering at least a 10x overdose or
64
50% underdose. In this work, we focused on the latter three. To build an ontology, we expanded these definitions with
65
explicit criteria for prerequisites, and constraints.
66
Epinephrine is indicated in all pediatric pulseless cardiac arrest according to Pediatric Advanced Life Support (PALS)
67
guidelines published by the American Heart Association (AHA) [25]. Using expert consensus and rules developed in
68
prior studies, we developed a specific ontology including specific time thresholds and erroneous doses that represent
69
ASEs with the potential to negatively impact patient outcomes. We defined thresholds for severe ASE, mild ASE, and
70
no ASE (Table 1), and included the generated ontologies for overdose, underdose, and delay in administration (Figure
71
1).
72
5
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 6 -->

Table 1: Criteria for severe epinephrine adverse safety events (ASEs).
ASE Type
Criteria for Mild ASE
Criteria for Severe ASE
Delay in epinephrine
administration
First dose of epinephrine given
≥5 minutes after
(1) EMS arrival and
(2) beginning of cardiac
arrest
First dose of epinephrine given
≥10 minutes after
(1) EMS arrival and
(2) beginning of cardiac arrest
Epinephrine overdose
Administration of
≥2 times the recommended
epinephrine dose
(0.01 mg/kg)
Administration of
≥10 times the recommended
epinephrine dose
(0.01 mg/kg)
Epinephrine underdose
Administration of
≤80% of the recommended
epinephrine dose
(0.01 mg/kg)
Administration of
≤50% of the recommended
epinephrine dose
(0.01 mg/kg)
LLMs as zero–shot information extractors
73
The ability of LLMs, such as OpenAI’s GPT–4 [26], to extract information from a text is of special interest in this
74
work, illustrated with the concepts of frequency and recency bias.
75
Formally, let C = (w1, w2, ..., wn) represent the context, a sequence of tokens; and let V be the vocabulary of all
76
possible tokens.
77
Frequency bias
The probability of a token is influenced by its overall frequency in the training data. Specifically,
78
if we define f(w) as the frequency count of token w in the training corpus, then the marginal probability of w can be
79
approximated by
80
Pfreq(w) ≈
f(w)
P
w′∈V f(w′).
(1)
As a result, tokens with higher frequencies have higher baseline probabilities.
81
Recency bias
The attention mechanism in transformer models allows the model to weigh recent tokens more heav-82
ily. Due to positional encoding and the design of attention layers, tokens closer to the last position often receive higher
83
attention weights. The most widely used positional encodings (such as the sinusoidal embeddings in the Transformer
84
[27] and RoFormer embeddings [28]) have this property.
85
These two biases combined show that information extraction is a fundamentally easier task for LLMs than reasoning,
86
as the information often exists verbatim or with slight paraphrasing in the context C. In contrast, reasoning often
87
involves generating tokens or sequences that may be low frequency or novel, thus having lower learned probabilities.
88
For this reason, we looked at LLMs as zero–shot information extractors only. We built a pipeline that uses the language
89
6
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 7 -->

model only to retrieve relevant concepts from the ontology of epinephrine errors in Table 1. In doing this, we take
90
advantage of the LLM capabilities to parse unstructured text and retrieve relevant information, such as patient age and
91
weight, with minimal to no hallucinations.
92
These two biases show that information extraction is a fundamentally easier task for LLMs than reasoning, as the
93
information often exists verbatim or with slight paraphrasing in the context. In contrast, reasoning often involves
94
generating tokens or sequences that may be low frequency or novel, thus having lower learned probabilities. For this
95
reason, we looked at LLMs as zero–shot information extractors. We built a pipeline that uses the LLM to retrieve
96
relevant concepts from the ontology of epinephrine errors. In doing so, we take advantage of the LLM capabilities to
97
parse unstructured text and retrieve relevant information while minimizing hallucinations.
98
We combine the ontology created in the previous section with a template system to dynamically generate prompts
99
from the developed ontology and structure the outputs into JSON strings.
100
Ontologies as computational graphs
101
Once the relevant inputs have been extracted from the source text with the LLM, a decision can be made with verifiable
102
logic. Using template-based prompting, a coding model (GPT-4o) is asked to translate clinical guidelines into Python
103
code. The executable Python code is run once in a sandboxed environment to be checked for basic compilation errors
104
or malicious code, and the resulting code can be reviewed and verified by experts. SAFE–AI can also use existing
105
functions instead of generating them; in the case of ASE prediction, we generate the code once and save to a file for
106
reuse after verification.
107
When trying to determine an ASE, SAFE–AI selects the relevant output node in the graph and determines the required
108
subgraph of relevant nodes with backward chaining. Then, after initial nodes in the graph receive their values from the
109
LLM extraction and are coerced to expected data types, the computational graph is executed from the input nodes to
110
the output node. In case of missing inputs or any errors during execution, the program propagates the error and allows
111
tracing it back its origin.
112
By treating the ontology as a computational graph where nodes represent concepts –such as patient age, administered
113
doses, or dosing ASEs– we ensure traceability of the decision-making. All the intermediate and output nodes have
114
explicit computations that can be verified for accuracy, and only need to be defined once.
115
7
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 8 -->

Figure 3: Confusion matrices for overdose and delay ASEs.
Results
116
Chart Review
117
A final sample of 300 pediatric emergency medical charts was reviewed by clinician experts. Gwet’s AC1 showed
118
excellent inter–rater agreement among clinical reviewers for evaluating epinephrine ASEs, with values of 0.85 for
119
delays of ≥10 minutes to administer epinephrine and 0.96 for incorrect epinephrine doses.
120
There were very few true underdose cases according to chart reviews (< 5), preventing us from reliably calculating
121
underdose accuracy, leading us to omit underdose metrics in our reporting. However, SAFE-AI can predict underdoses
122
using the ontology.
123
We evaluated the extraction performance for selected variables (age, weight, epinephrine dose, EMS arrival time). The
124
results were as follows:
125
• Empty Field Errors: these occurred when the LLM identified conflicting values and did not output any value.
126
This happened with the age variable (7/300 cases, 2.33%) and the weight variable (1/300 cases, 0.03%).
127
• Incorrect value errors: these occurred when the chart contained duplicate or conflicting values for epinephrine
128
dosage (5/300 cases, 1.66%).
129
• In total, 14 of 300 charts (4.66%) showed extraction failures. Of these, only one was clearly unambiguous and
130
had no conflicting information.
131
Prediction Results
132
To evaluate the contribution of ontological structures and decision-making logic in SAFE–AI, we implemented two
133
ablated baselines: (1) LLM only: relying purely on LLM predictions without ontology and decision-making logic,
134
8
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 9 -->

Table 2: Model results against baselines and ablations.
Metric
LLM-Only Baseline LLM + Ontology
SAFE–AI
Overdose
Accuracy
270/300 (90%)
279/300 (93%)
293/300 (97.7%)
Precision
32/60 (53.3%)
34/55 (61.8%)
31/35 (88.6%)
Recall
32/34 (94.1%)
34/34 (100%)
31/34 (91.2%)
F-Score
68.1%
76.4%
89.7%
Delay
Accuracy
265/300 (89.5%)
201/300 (67%)
274/300 (91.3%)
Precision
55/73 (75.3%)
0/31 (0%)
60/78 (76.9%)
Recall
55/68 (80.8%)
0/68 (0%)
60/68 (88.2%)
F-Score
78.0%
NA
82.2%
and (2) LLM+ontology: incorporating ontology structured inputs from LLM without executing decision-making
135
logic. These ablations reveal the extent to which structured decision-making improves prediction accuracy beyond
136
raw next–token generation. Results of these ablations, as well as the full SAFE–AI model, are summarized in Table 2.
137
LLM-only predictions yield high recall but low precision, leading to inconsistencies
138
As shown in Table 2, the LLM-Only Baseline achieves a recall of 32/34 (94.1%) for overdose detection and 55/68
139
(80.8%) for delay detection, correctly identifying most relevant cases. However, its precision remains low (32/60
140
(53.3%) for overdose, 55/73 (75.3%) for delay), leading to frequent false positives. This results in an F-score of 68.1%
141
for overdose and 78% for delay, demonstrating that while the model captures relevant cases, its lack of structured
142
reasoning leads to inconsistencies in classification.
143
Ontological constraints improve overdose detection but severely underperform delay classification
144
LLM+Ontology improves overdose detection accuracy 279/300 (93%), with precision increasing to 34/55 (61.8%)
145
and recall reaching 34/34 (100%). This results in an improved F-score of 76.4%. However, in delay detection, the
146
model breaks down completely, with an accuracy of 201/300 (67%), and precision and recall of 0. As reported in
147
Table 2, these results suggest that while ontological constraints help maintain logical consistency in structured tasks,
148
they impose excessive rigidity to a prediction.
149
SAFE–AI achieves the highest precision and F-score, balancing recall and decision accuracy
150
SAFE–AI outperforms both ablated models across all metrics, as summarized in Table 2. For overdose detection, it
151
achieves an accuracy of 293/300 (97.7%), with significantly improved precision (31/35, 88.6%) and F-score (89.7%),
152
demonstrating a superior ability to minimize false positives while maintaining recall at 31/34 (91.2%). In delay de-153
tection, SAFE–AI recovers from the failures of the LLM+Ontology model, improving accuracy to 274/300 (91.3%),
154
precision to 60/78 (76.9%), and recall to 60/68 (88.2%), leading to the highest F-score of 82.2%. Confusion ma-155
9
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 10 -->

trices are shown in Figure 3. These results indicate that SAFE–AI successfully integrates structured reasoning with
156
adaptability, ensuring robustness across different medical decision-making tasks.
157
Discussion
158
In this study, we demonstrated the capabilities of SAFE–AI in detecting events that are both rare and clinically im-159
portant. We evaluated the performance of SAFE–AI in predicting epinephrine overdose and delay in clinical charts,
160
and found that SAFE–AI shows high performance in predicting both, greatly surpassing baseline LLMs, especially in
161
the case of overdoses. Baselines showed high accuracy but low precision, which supports the hypothesis that pattern-162
recognition models are biased toward the most likely answer but are inadequate for true detection of rare events. In
163
contrast, SAFE–AI applied rigorous rules and performed well with both true positives and true negatives.
164
SAFE–AI uses LLMs and rigorous, deterministic code for the fast and reliable identification of ASEs from both
165
free–text clinical notes and structured data sources. By providing a verified ontology and generating logical code
166
from it, the ASE determinations made by SAFE–AI are transparent and explainable, allowing clinicians to trace the
167
decision-making and verify every step in the process.
168
In spite of the advancements made by AI, manual chart reviews by clinicians remain the gold standard in ASE detec-169
tion, particularly in out–of–hospital settings [5]. Focused reviews are the most accurate method, but are inadequate
170
for timely intervention and can only be performed retrospectively. Because manual chart are time and resource in-171
tensive, only a sampling of charts are able to be reviewed, for one of the most common sources of morbidity and
172
mortality in the US [29, 3, 30, 31, 32, 33, 34, 35, 36]. We showcase a high-performing method for fast detection of
173
ASEs that can enable clinicians and practitioners to identify ASEs as soon as a medical record is complete, implement
174
corrective measures and potentially reduce patient harm. SAFE-AI’s speed compared to human reviewers is crucial
175
to scaling quality improvement and patient safety research efforts. On average, we found that specialized expert re-176
viewers required over 10 minutes per 2-page chart review, while SAFE-AI achieved the same task in under a minute,
177
demonstrating its potential to assist in clinical decision-making.
178
We note that some disagreements between the SAFE-AI predictions and the clinician reviewers were not errors made
179
by the model. For instance, when the human reviewers encountered contradictory data, they were likely to assume that
180
there was a documentation error in the record, whereas the model treated every data entry individually as correct or
181
incorrect. Furthermore, human reviewers exhibited greater leniency toward rounding errors, whereas SAFE-AI applied
182
strict precision in handling decimal points. This discrepancy led to disagreements, particularly in edge cases that fell
183
precisely at threshold values. For instance, our threshold for severe overdose is 10 times over the recommended dose,
184
and EMS administering exactly 10x the recommended dose due to a decimal error was a relatively common source
185
10
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 11 -->

of ASEs. A key advantage of this work is establishing a more rigorous and consistent gold standard for identifying
186
ASEs, addressing the inherent human subjectivity that often limits current chart review methodologies [4].
187
As models based on pattern recognition are trained on data, they learn to output the most likely answer given the
188
context. However, the likelihood is driven by the frequency of candidate answers within training data rather than
189
explicit causal relationships. In medical decision–making, unlike in research or exploratory analysis, errors can have
190
life–threatening consequences. Thus, models require a higher standard of reliability.
191
SAFE–AI integrates the flexibility and speed of LLMs, as well as their ability to adapt to many different unstructured
192
formats, with strict and transparent rules and ontologies for increased reliability. This confines hallucinations and
193
out-of-distribution inaccuracies to the information extraction step, where hallucination is rare, and enables experts to
194
precisely review and verify model decisions.
195
SAFE–AI is not without limitations. The SAFE–AI framework requires the creation of an ontology and set of rules
196
for the intermediate and output steps to be causal and not simply based on patterns in data. Condensing the combined
197
knowledge of experts into a suitable ontology is time-intensive; future work includes generating such ontologies from
198
databases and using expert clinicians to verify them.
199
While epinephrine ASEs could be detectable by other methods that don’t involve AI, AI tools incorporate data from
200
narrative text in addition to discrete fields. Although this proof-of-concept study was limited to a low-frequency
201
event (epinephrine administration in pediatric OHCA), this high value intervention [37] is one of the most common
202
medical errors in the out-of-hospital setting [38] and its detection continues to rely on manual chart review and human
203
calculation [39]. While much of the effort in machine learning research aims to tackle ill-defined problems, clinical
204
practice can greatly benefit from the transparency and accountability of rule–following methods. Using AI to generate
205
rules from established guidelines balances automation and safety, and is a better use of clinician time than performing
206
reviews directly. Future work includes developing ontologies and testing the model in other areas of patient care.
207
Declarations
208
Funding.
This work was supported by the National Heart, Lung, and Blood Institute grant number R01HL161385.
209
Role of Founder.
The national Heart, Lung, and Blood Institute had no role in the design and conduct of the study;
210
collection, management, analysis and interpretation of the data; preparation, review, or approval of the manuscript;
211
and decision to submit the manuscript for publication.
212
Conflicts of Interest.
The authors declare no conflicts of interest.
213
11
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 12 -->

Access to Data.
The data used to train and evaluate the tool will not be made public as it is owned by healthcare
214
organizations. However, it can be made available upon request following approvals.
215
Ethics approval.
This project was reviewed by the Committee of Clinical Investigations (CCI), the internal review
216
board for Beth Israel Deaconess Medical Center, and approved under protocol #2022P000948. Latest amendment
217
approved in November 5th, 2024.
218
References
219
1.
Anderson JG and Abrahamson K. Your health care may kill you: medical errors. Building Capacity for Health
220
Informatics in the Future. IOS Press, 2017 :13–7
221
2.
Stewart K, Choudry MI, and Buckingham R. Learning from hospital mortality. Clinical medicine 2016; 16:530–
222
4
223
3.
Donaldson MS, Corrigan JM, and Kohn LT. To err is human: building a safer health system. 2000
224
4.
Murff HJ, Patel VL, Hripcsak G, and Bates DW. Detecting adverse events for patient safety research: a review
225
of current methodologies. Journal of Biomedical Informatics 2003; 36. Patient Safety:131–43. DOI: https:
226
//doi.org/10.1016/j.jbi.2003.08.003. Available from: https://www.sciencedirect.com/
227
science/article/pii/S1532046403000686
228
5.
Rosen AK. Are We Getting Better at Measuring Patient Safety? PSNet 2010
229
6.
Hibbert PD, Molloy CJ, Schultz TJ, Carson-Stevens A, and Braithwaite J. Comparing rates of adverse events
230
detected in incident reporting and the Global Trigger Tool: a systematic review. International Journal for Quality
231
in Health Care 2023 Jul; 35:mzad056. DOI: 10.1093/intqhc/mzad056. eprint: https://academic.
232
oup.com/intqhc/article- pdf/35/3/mzad056/51441564/mzad056.pdf. Available from: https:
233
//doi.org/10.1093/intqhc/mzad056
234
7.
Xu Z, Jain S, and Kankanhalli MS. Hallucination is Inevitable: An Innate Limitation of Large Language Mod-235
els. ArXiv 2024; abs/2401.11817. Available from: https://api.semanticscholar.org/CorpusID:
236
267069207
237
8.
Giuffr`e M, You K, and Shung DL. Evaluating ChatGPT in medical contexts: the imperative to guard against
238
hallucinations and partial accuracies. Clinical Gastroenterology and Hepatology 2024; 22:1145–6
239
9.
B´elisle-Pipon JC. Why we need to be careful with LLMs in medicine. Frontiers in Medicine 2024; 11:1495582
240
12
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 13 -->

10.
McCoy RT, Yao S, Friedman D, Hardy MD, and Griffiths TL. Embers of autoregression show how large lan-241
guage models are shaped by the problem they are trained to solve. Proceedings of the National Academy of
242
Sciences 2024; 121:e2322420121
243
11.
Mirzadeh I, Alizadeh K, Shahrokhi H, Tuzel O, Bengio S, and Farajtabar M. Gsm-symbolic: Understanding the
244
limitations of mathematical reasoning in large language models. arXiv preprint arXiv:2410.05229 2024
245
12.
Gao Y, Xiong Y, Gao X, Jia K, Pan J, Bi Y, Dai Y, Sun J, Guo Q, Wang M, and Wang H. Retrieval-Augmented
246
Generation for Large Language Models: A Survey. ArXiv 2023; abs/2312.10997. Available from: https:
247
//api.semanticscholar.org/CorpusID:266359151
248
13.
Yang X, Sun K, Xin H, Sun Y, Bhalla N, Chen X, Choudhary S, Gui RD, Jiang ZW, Jiang Z, Kong L, Moran B,
249
Wang J, Xu YE, Yan A, Yang C, Yuan E, Zha H, Tang N, Chen L, Scheffer N, Liu Y, Shah N, Wanga R, Kumar
250
A, Yih Wt, and Dong XL. CRAG – Comprehensive RAG Benchmark. arXiv preprint arXiv:2406.04744 2024.
251
Available from: https://arxiv.org/abs/2406.04744
252
14.
Eriksson CO, Bahr N, Meckler G, Hansen M, Walker-Stevenson G, Idris A, Aufderheide TP, Daya MR, Fink
253
EL, Jui J, et al. Adverse Safety Events in Emergency Medical Services Care of Children With Out-of-Hospital
254
Cardiac Arrest. JAMA Network Open 2024; 7:e2351535–e2351535
255
15.
Dawson DE. National Emergency Medical Services Information System (NEMSIS). Prehospital Emergency
256
Care 2006; 10. PMID: 16801268:314–6. DOI: 10.1080/10903120600724200. eprint: https://doi.org/
257
10.1080/10903120600724200. Available from: https://doi.org/10.1080/10903120600724200
258
16.
Eriksson C, Schoonover A, Harrod T, Meckler G, Hansen M, Yanez D, Daya M, Jui J, and Guise JM. Retrospec-259
tive chart review and survey to identify adverse safety events in the emergency medical services care of children
260
with out-of-hospital cardiac arrest in the USA: a study protocol. BMJ Open 2020; 10. DOI: 10.1136/bmjopen-261
2020-039215. eprint: https://bmjopen.bmj.com/content/10/10/e039215.full.pdf. Available from:
262
https://bmjopen.bmj.com/content/10/10/e039215
263
17.
Hansen M, Eriksson C, Skarica B, Meckler G, and Guise JM. Safety events in pediatric out-of-hospital cardiac
264
arrest. The American Journal of Emergency Medicine 2018; 36:380–3. DOI: https://doi.org/10.1016/
265
j.ajem.2017.08.028. Available from: https://www.sciencedirect.com/science/article/pii/
266
S0735675717306757
267
18.
Gwet KL. Computing inter-rater reliability and its variance in the presence of high agreement. British Jour-268
nal of Mathematical and Statistical Psychology
2008; 61:29–48. DOI: https : / / doi . org / 10 . 1348 /
269
000711006X126600. eprint: https://bpspsychub.onlinelibrary.wiley.com/doi/pdf/10.1348/
270
13
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 14 -->

000711006X126600. Available from: https://bpspsychub.onlinelibrary.wiley.com/doi/abs/10.
271
1348/000711006X126600
272
19.
Schoonover A, Eriksson CO, Nguyen T, Meckler G, Hansen M, Harrod T, and Guise JM. A chart review tool
273
to systematically assess the safety of prehospital care for children with out-of-hospital cardiac arrest. JACEP
274
Open 2022; 3:e12726. DOI: https://doi.org/10.1002/emp2.12726. Available from: https://www.
275
sciencedirect.com/science/article/pii/S2688115224004211
276
20.
Cicchetti DV and Feinstein AR. High agreement but low kappa: II. Resolving the paradoxes. Journal of Clinical
277
Epidemiology 1990; 43:551–8. DOI: https://doi.org/10.1016/0895-4356(90)90159-M. Available
278
from: https://www.sciencedirect.com/science/article/pii/089543569090159M
279
21.
Wongpakaran N, Wongpakaran T, Wedding D, and Gwet KL. A comparison of Cohen’s Kappa and Gwet’s AC1
280
when calculating inter-rater reliability coefficients: a study conducted with personality disorder samples. BMC
281
medical research methodology 2013; 13:1–7
282
22.
Zec S, Soriani N, Comoretto R, and Baldi I. High agreement and high prevalence: the paradox of Cohen’s kappa.
283
The open nursing journal 2017; 11:211
284
23.
Hegselmann S, Buendia A, Lang H, Agrawal M, Jiang X, and Sontag D. TabLLM: Few-shot Classification
285
of Tabular Data with Large Language Models. Proceedings of The 26th International Conference on Artificial
286
Intelligence and Statistics. Ed. by Ruiz F, Dy J, and Meent JW van de. Vol. 206. Proceedings of Machine
287
Learning Research. PMLR, 2023 :5549–81. Available from: https://proceedings.mlr.press/v206/
288
hegselmann23a.html
289
24.
Bird S, Klein E, and Loper E. Natural language processing with Python: analyzing text with the natural language
290
toolkit. O’Reilly Media, Inc., 2009
291
25.
Topjian AA, Raymond TT, Atkins D, Chan M, Duff JP, Joyner BL, Lasa JJ, Lavonas EJ, Levy A, Mahgoub
292
M, Meckler GD, Roberts KE, Sutton RM, Schexnayder SM, Bronicki RA, Caen AR de, Guerguerian AM,
293
Kadlec KD, Kleinman ME, Knight LJ, McCormick TN, Morgan RW, Roberts JS, Scholefield BR, Tabbutt
294
S, Thiagarajan R, Tijssen J, Walsh B, and Zaritsky A. Part 4: Pediatric Basic and Advanced Life Support:
295
2020 American Heart Association Guidelines for Cardiopulmonary Resuscitation and Emergency Cardiovas-296
cular Care. Circulation 2020; 142:S469–S523. DOI: 10.1161/CIR.0000000000000901. eprint: https:
297
/ / www . ahajournals . org / doi / pdf / 10 . 1161 / CIR . 0000000000000901. Available from: https :
298
//www.ahajournals.org/doi/abs/10.1161/CIR.0000000000000901
299
26.
OpenAI et al. GPT-4 Technical Report. 2024. arXiv: 2303.08774 [cs.CL]. Available from: https://arxiv.
300
org/abs/2303.08774
301
14
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---

<!-- Page 15 -->

27.
Vaswani A, Shazeer N, Parmar N, Uszkoreit J, Jones L, Gomez AN, Kaiser Ł, and Polosukhin I. Attention is
302
All you Need. Advances in Neural Information Processing Systems. Ed. by Guyon I, Luxburg UV, Bengio S,
303
Wallach H, Fergus R, Vishwanathan S, and Garnett R. Vol. 30. Curran Associates, Inc., 2017
304
28.
Su J, Ahmed M, Lu Y, Pan S, Bo W, and Liu Y. RoFormer: Enhanced transformer with Rotary Position Em-305
bedding. Neurocomputing 2024; 568:127063. DOI: https://doi.org/10.1016/j.neucom.2023.127063.
306
Available from: https://www.sciencedirect.com/science/article/pii/S0925231223011864
307
29.
Makary MA and Daniel M. Medical error—the third leading cause of death in the US. Bmj 2016; 353
308
30.
Brennan TA, Leape LL, Laird NM, Hebert L, Localio AR, Lawthers AG, Newhouse JP, Weiler PC, and Hiatt
309
HH. Incidence of adverse events and negligence in hospitalized patients: results of the Harvard Medical Practice
310
Study I. New England journal of medicine 1991; 324:370–6
311
31.
Thomas EJ, Studdert DM, Newhouse JP, Zbar BI, Howard KM, Williams EJ, and Brennan TA. Costs of medical
312
injuries in Utah and Colorado. Inquiry 1999 :255–64
313
32.
Leape LL, Lawthers AG, Brennan TA, and Johnson WG. Preventing medical injury. QRB. Quality review bul-314
letin 1993; 19:144–9
315
33.
Leape LL. Error in medicine. Jama 1994; 272:1851–7
316
34.
HealthGrades Quality Study: Patient Safety in American Hospitals. Tech. rep. Accessed: 2025-11-21. Health-317
Grades, 2004. Available from: http://www.providersedge.com/ehdocs/ehr_articles/Patient_
318
Safety_in_American_Hospitals-2004.pdf
319
35.
Levinson DR and General I. Adverse events in hospitals: national incidence among Medicare beneficiaries.
320
Department of Health and Human Services Office of the Inspector General 2010
321
36.
Grober ED and Bohnen JM. Defining medical error. canadian Journal of Surgery 2005; 48:39
322
37.
Andersen LW, Berg KM, Saindon BZ, Massaro JM, Raymond TT, Berg RA, Nadkarni VM, Donnino MW,
323
Guidelines–Resuscitation Investigators AHAGW the, et al. Time to epinephrine and survival after pediatric in-324
hospital cardiac arrest. Jama 2015; 314:802–10
325
38.
Lammers RL, Willoughby-Byrwa M, and Fales WD. Errors and error-producing conditions during a simulated,
326
prehospital, pediatric cardiopulmonary arrest. Simulation in Healthcare 2014; 9:174–83
327
39.
Kazi R, Hoyle Jr JD, Huffman C, Ekblad G, Ruffing R, Dunwoody S, Hover T, Cody S, and Fales W. An
328
analysis of prehospital pediatric medication dosing errors after implementation of a state-wide EMS pediatric
329
drug dosing reference. Prehospital Emergency Care 2024; 28:43–9
330
15
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity.
(which was not certified by peer review)
preprint 
The copyright holder for this
this version posted December 18, 2025. 
; 
https://doi.org/10.64898/2025.12.16.25342438
doi: 
medRxiv preprint

---
