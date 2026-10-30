---
title: "Agent-based large language model system for extracting structured data from breast cancer synoptic reports: a dual-validation study."
first_author: "Hart"
year: 2026
doi: "10.1093/jamiaopen/ooag016"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0431_Hart_2026_agent_based_large_language_model_system_for_extracting_structured_data_from_breast_cancer_synoptic_reports_a_dual_validation.pdf"
total_pages: 7
---

# Agent-based large language model system for extracting structured data from breast cancer synoptic reports: a dual-validation study.

**Authors/First Author:** Hart  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1093/jamiaopen/ooag016  
**Source PDF:** [R0431_Hart_2026_agent_based_large_language_model_system_for_extracting_structured_data_from_breast_cancer_synoptic_reports_a_dual_validation.pdf](../pdf/R0431_Hart_2026_agent_based_large_language_model_system_for_extracting_structured_data_from_breast_cancer_synoptic_reports_a_dual_validation.pdf)

---

<!-- Page 1 -->

Research and Applications
Agent-based large language model system for extracting 
structured data from breast cancer synoptic reports: a 
dual-validation study
Steven N. Hart 
, PhD, ACHIP,1 and Teya S. Bergamaschi, MS2
1Department of Laboratory Medicine and Pathology, Mayo Clinic, Rochester, MN 55901, United States, 2Department of Electrical 
Engineering and Computer Science, Massachusetts Institute of Technology, Cambridge, MA 02139, United States
Corresponding author: Steven N. Hart, PhD, ACHIP, Department of Laboratory Medicine and Pathology, Mayo Clinic, 200 First Street SW, Rochester, MN 
55905, United States (hart.steven@mayo.edu)
Abstract
Objectives: To develop and validate an agent-based Large Language Model (LLM) system for extracting structured data from breast cancer syn­
optic pathology reports and assess the performance gap between synthetic and real-world validation.
Materials and Methods: We developed a modular artificial intelligence (AI) agent-based framework employing sequential specialized 
LLMs for parsing pathology reports and extracting structured data. We normalized College of American Pathologists (CAP) cancer protocols into 
8 sections, 86 subsections, and 229 discrete fields. Seven leading LLMs (gemini-2.5-pro, llama3.3-70b, phi4-14b, deepseek-r1 14B/70B, 
gemma3-27b, gemini-2.0-flash-lite) were validated using dual evaluation: synthetic validation (864 controlled test cases) and real-world ground 
truth (6651 annotated fields from 90 pathology reports).
Results: Synthetic validation demonstrated strong performance (accuracy: 93.8%-99.0%). Real-world evaluation revealed field extraction recall 
ranging from 61.8% to 87.7%, demonstrating a substantial “reality gap” with performance drops of 11-32 percentage points. The gemini-2.5-pro model achieved the highest real-world recall (87.7%). Model size did not predict performance: the 14B-parameter deepseek-r1 (77.6%) out­
performed its 70B-parameter counterpart (70.4%).
Discussion: The substantial performance degradation from synthetic to real-world data underscores the complexity of authentic clinical docu­
mentation. Smaller models can achieve competitive or superior recall, reducing computational costs. With even the best models missing 12%- 
38% of annotated fields, mandatory human verification is essential for clinical deployment.
Conclusion: While LLM-based extraction systems show promise for pathology data extraction, synthetic validation alone provides false confi­
dence. Rigorous real-world ground truth evaluation with expert annotation is essential before clinical deployment. These systems are best posi­
tioned as screening tools with mandatory human oversight rather than autonomous decision-making systems.
Lay Summary
Pathology reports describe cancer findings in detailed medical language, but this information is often trapped in free-text that computers cannot 
easily analyze. We developed an artificial intelligence system using large language models (similar to ChatGPT) to automatically extract struc­
tured data from breast cancer pathology reports. Our system breaks down reports into 229 specific data fields covering tumor characteristics, 
margins, and biomarkers. We tested 7 different AI models in 2 ways: first with controlled test cases we created, then with real pathology 
reports reviewed by human experts. While all models performed well on controlled tests (94%-99% accuracy), performance dropped signifi­
cantly on real reports (62%-88% of fields correctly extracted). This gap between laboratory testing and real-world performance is critical for 
patient safety. Our findings show that AI systems for medical data extraction require rigorous real-world testing before clinical use. Even the 
best-performing model missed 12% of important findings, meaning human review remains essential. These tools work best as assistants that 
help clinicians extract data more efficiently, rather than as fully autonomous systems. This approach could help unlock valuable cancer data for 
research while maintaining the accuracy needed for patient care.
Key words: natural language processing; pathology reports; large language models; clinical data extraction; artificial intelligence. 
Background and significance
Breast cancer remains one of the most common malignancies 
worldwide, with pathology reports serving as the cornerstone 
of diagnosis, treatment planning, and prognosis.1 Synoptic 
pathology reports, structured according to College of Ameri­
can Pathologists (CAP) guidelines, provide comprehensive 
tumor characterization, including histologic type, grade, bio­
marker status, and staging information.2 While these reports 
follow standardized templates, critical information frequently 
resides in free-text fields rather than discrete, computable 
data elements.
This unstructured data problem creates a significant bar­
rier to population-scale analytics, clinical research, and qual­
ity improvement initiatives.3 Manual extraction of data from 
free-text is labor-intensive, error-prone, and not scalable to 
the thousands of reports generated annually at large medical 
centers. Traditional natural language processing (NLP) 
approaches using rule-based or classical machine learning 
Received: December 2, 2025; Revised: January 20, 2026; Accepted: January 22, 2026 
© The Author(s) 2026. Published by Oxford University Press on behalf of the American Medical Informatics Association.   
This is an Open Access article distributed under the terms of the Creative Commons Attribution License (https://creativecommons.org/licenses/by/4.0/), which 
permits unrestricted reuse, distribution, and reproduction in any medium, provided the original work is properly cited. 
JAMIA Open, 2026, 9(1), ooag016 
https://doi.org/10.1093/jamiaopen/ooag016 
Research and Applications

---

<!-- Page 2 -->

methods have shown limited success due to the complexity 
and variability of clinical language.4
Recent advances in large language models (LLMs) have 
demonstrated remarkable capabilities in understanding and 
processing complex natural language.5,6 However, the appli­
cation of LLMs to clinical data extraction faces significant 
challenges, including domain-specific terminology, the need 
for high accuracy in medical contexts, and the gap between 
performance on synthetic test cases vs real-world clinical 
data.7
In this study, we developed and validated a modular AI 
agent-based system that leverages specialized LLMs to 
extract, normalize, and structure unstructured data from 
breast cancer synoptic reports. We employed a dual-validation strategy, comparing performance on controlled 
synthetic test cases against manually curated real-world 
ground truth data, to provide a comprehensive assessment of 
both model capabilities and clinical readiness. Our findings 
reveal critical insights into the performance characteristics, 
limitations, and appropriate deployment strategies for LLM-based clinical data extraction systems.
Methods
Data schema development
We created a comprehensive and normalized data schema 
from the CAP cancer protocols for all 5 major breast cancer 
report types, including Ductal carcinoma in situ, invasive car­
cinoma (biopsy and resection), and Phyllodes tumors. To 
address the challenge of inconsistent data types and format­
ting within the original CAP checklists, we organized the 
reports into a hierarchical structure comprising 8 main sec­
tions (specimen, tumor, margins, regional lymph nodes, dis­
tant metastasis, pTNM classification, additional findings, 
comments), 86 subsections (eg, procedure, specimen lateral­
ity, tumor site), and 229 discrete fields. This standardized 
ontology established a clean and computable foundation for 
all downstream analysis.
Agent-based workflow architecture
We designed and implemented a flexible, AI-driven, modular 
workflow capable of parsing unstructured free-text from syn­
optic reports and mapping it to the standardized ontology 
(Figure 1). The system leverages a series of specialized agents 
to isolate, analyze, and structure complex clinical data that 
are not captured in discrete fields.
The automated extraction process is orchestrated by the 
AgentRunner.py module, which executes a series of modu­
lar tasks as defined by individual agents. The workflow con­
sists of 2 parallel initialization steps followed by sequential 
processing:
1) Ontology definition: The get_master_dict.py tool reads 
the schema from CSV files, and get_ontology.py 
retrieves 
valid 
options 
for 
specific 
fields 
(eg, 
“procedure”). 
2) Text segmentation: The regExpMatchAndTrim.py tool 
isolates relevant free-text blocks by searching for specific 
section patterns and extracting the corresponding text 
segments. 
3) Prompt construction: The buildPrompt.py tool dynami­
cally constructs detailed prompts combining the 
extracted text snippet with predefined ontology options 
and instructions guiding the LLM on matching text to 
ontology and formatting output as JSON. 
4) LLM processing: The llmSelector.py tool sends the 
prompt to an LLM provider (such as Ollama or Gem­
ini). The LLM analyzes the prompt and returns a struc­
tured JSON response, converting unstructured text into 
computable, normalized data points. 
The callAgent.py tool enables modularity by allowing 
the main workflow to execute individual tasks as self-contained subagents.
Model selection and evaluation
We evaluated 7 leading LLM architectures with varying 
parameter sizes spanning multiple vendors and architectural 
approaches. From Google, we tested gemini-2.5-pro and 
gemini-2.0-flash-lite. From Meta, we evaluated llama3.3-70b 
and gemma3-27b. From Microsoft, we tested phi4-14b. 
From DeepSeek, we evaluated both deepseek-r1-14b and 
deepseek-r1-70b. This diverse selection enabled comprehen­
sive assessment across different model scales (14B-70B 
parameters) and training methodologies.
Synthetic validation dataset
We built a synthetic data generation pipeline that produces a 
diverse and challenging validation dataset with known 
ground-truth values. This approach allows for controlled, 
reproducible testing and objective performance comparisons 
across LLM architectures. The total simulation comprised 
864 examples: 445 positive examples (cases where a correct 
ontology value was present in the text) and 419 negative 
examples (cases where the text did not contain a correct value 
for the given field). Synthetic cases were designed to test edge 
cases, ambiguous 
terminology, and 
complex clinical 
scenarios.
Real-world ground truth dataset
To assess real-world efficacy and generalizability, we man­
ually curated ground truth annotations from 90 de-identified 
breast cancer synoptic pathology reports, resulting in 6651 
individual field-level records. Each record was independently 
reviewed and annotated by clinical experts to establish 
ground-truth values. This painstaking curation process pro­
vided definitive metrics on the system’s accuracy and readi­
ness for application in clinical research and population health 
studies.
Performance metrics
Due to the structure of our ground-truth dataset, which con­
tains only positive annotations (fields explicitly present in 
reports) without negative annotations (fields explicitly 
marked as absent), we restricted our evaluation to field-sample combinations with definitive ground truth. This 
approach avoids making unfounded assumptions about true 
negatives or false positives for unannotated fields.
For each model prediction on the 6651 annotated ground-truth fields, we classified the outcome as either a true positive 
(TP) when the model’s extraction exactly matched the 
ground-truth value, or a false negative (FN) when the model 
failed to extract the correct value or extracted an incorrect 
value. Our primary performance metric was field-level accu­
racy, calculated as 
2                                                                                                                                                                                               
JAMIA Open, 2026, Vol. 9, No. 1

---

<!-- Page 3 -->

Accuracy ¼
TP
TP þ FN
¼ Number of correctly extracted fields
Total ground truth fields
(1) 
This metric represents the percentage of annotated ground-truth fields that each model correctly extracted. We did not 
calculate precision, specificity, F1 score, or Matthews corre­
lation coefficient (MCC) for the real-world evaluation, as 
these metrics require knowledge of true negatives, which are 
not available in our partially annotated ground-truth dataset. 
However, these metrics were calculated for the synthetic vali­
dation dataset, where complete ground truth (both positive 
and negative cases) was available by design.
Results
Synthetic validation performance
We first evaluated all 7 models on the synthetic validation 
dataset (864 test cases with complete ground truth, including 
both positive and negative examples). Table 1 presents the 
comprehensive performance metrics, demonstrating uni­
formly excellent performance across all models and metrics.
All models achieved accuracy above 93.8%, with sensitiv­
ity ranging from 90.2% to 97.8%, specificity from 96.0% to 
99.5%, precision from 92.5% to 98.9%, F1 scores from 
91.3% to 98.3%, and MCC values from 0.886 to 0.976. The 
top-performing model, gemini-2.5-pro, achieved 99.0% 
accuracy with near-perfect specificity (99.5%) and precision 
(98.9%). These results suggested that all models were highly 
capable of the extraction task when tested on controlled, syn­
thetic data.
Real-world ground-truth performance
We then evaluated the same 7 models on real-world clinical 
synoptic reports using our manually curated ground-truth 
dataset. Table 2 presents the performance on the 6651 anno­
tated positive fields from 90 breast cancer synoptic reports.
Models demonstrated substantial variability in their ability 
to accurately extract ground-truth fields, with recall ranging 
from 61.8% to 87.7%. The top-performing model, gemini-2.5-pro, correctly extracted 5831 of 6651 annotated fields 
(87.7% recall), while the lowest performing model, llama3.3-70b, correctly extracted 4111 fields (61.8% recall). The false 
negative counts ranged from 820 (gemini-2.5-pro) to 2540 
(llama3.3-70b), indicating that even the best-performing 
models miss a significant portion of the ground-truth fields.
The reality gap: synthetic vs real-world 
performance
Our dual-validation approach revealed a substantial perform­
ance gap between controlled synthetic testing and real-world 
clinical data. Table 3 directly compares synthetic accuracy 
and real-world recall for each model, clearly illustrating this 
“reality gap.”
The performance drop ranged from 11.3 to 32.0 percent­
age points across all models. The best-performing model on 
synthetic data (gemini-2.5-pro, 99.0% accuracy) maintained 
the highest real-world recall (87.7%), but still showed an 
11.3 percentage point drop. The largest gap was observed in 
llama3.3-70b, which dropped from 93.8% synthetic accuracy 
to 61.8% real-world recall (32.0 percentage point decrease). 
This substantial performance degradation underscores the 
complexity and variability inherent in authentic clinical docu­
mentation that cannot be fully captured by synthetic test 
cases.
Figure 1. Agent-based workflow for extracting structured data from synoptic reports. The diagram illustrates the automated process orchestrated by 
AgentRunner.py, including parallel ontology definition and text segmentation steps, followed by prompt construction and LLM processing to convert 
unstructured clinical text into structured, normalized data points.
Table 1. Model performance on synthetic validation dataset (864 test 
cases with complete ground truth).
Model
Sens.  
(%)
Spec.  
(%)
Prec.  
(%)
F1  
(%)
MCC
Acc.  
(%)
gemini-2.5-pro
97.8
99.5
98.9
98.3
0.976
99.0
gemini-2.0-flash-lite
96.4
98.8
97.7
97.0
0.958
98.0
deepseek-r1-14b
95.1
98.3
96.9
96.0
0.945
97.2
gemma3-27b
94.7
98.1
96.5
95.6
0.940
96.9
deepseek-r1-70b
93.3
97.6
95.6
94.4
0.925
96.0
phi4-14b
92.0
96.9
94.2
93.1
0.908
95.0
llama3.3-70b
90.2
96.0
92.5
91.3
0.886
93.8
All standard classification metrics could be calculated due to the availability 
of both positive and negative ground-truth annotations. Bold values 
indicate the highest values.
Abbreviations: Acc., accuracy; F1, F1 score; MCC, Matthews correlation 
coefficient; Prec., precision; Sens., sensitivity; Spec., specificity.
JAMIA Open, 2026, Vol. 9, No. 1                                                                                                                                                                                                
3

---

<!-- Page 4 -->

Qualitative analysis: examples of correct and 
incorrect extractions
To illustrate the types of successes and failures encountered 
by the LLM-based extraction system, Table 4 presents repre­
sentative examples from the synthetic validation dataset 
using the best-performing model (gemini-2.5-pro). True posi­
tive cases demonstrate the system’s ability to correctly parse 
clinical language and map it to the appropriate ontology 
fields, including extracting numeric values and handling 
structured field specifications. False negative cases reveal 
common failure modes, including selecting incorrect field 
types when ambiguous language is present (eg, confusing 
“Other” text fields with exact numeric distance fields when 
the text lacks clear numeric indicators) and misinterpreting 
context when multiple valid options exist. True negative 
cases show the system’s capability to correctly identify when 
specific fields are not mentioned in the report text. False posi­
tive cases, though rare (21/864 cases for gemini-2.5-pro), typ­
ically involve predicting field presence when text contains 
vague or generic terminology that does not clearly specify the 
required values. These examples underscore the importance 
of human review, particularly for ambiguous cases where 
clinical context is essential for correct interpretation.
Model size does not predict performance
Contrary to the common assumption that larger models per­
form better, model size did not directly correlate with extrac­
tion recall. The gemini-2.5-pro model achieved the highest 
recall (87.7%), correctly extracting 5831 of 6651 fields. 
Notably, the 14B-parameter deepseek-r1-14b (77.6% recall) 
outperformed its larger 70B-parameter counterpart deepseek-r1-70b (70.4% recall). Similarly, the 70B-parameter 
llama3.3-70b achieved the lowest recall (61.8%), underper­
forming several smaller models. Since all models were eval­
uated off-the-shelf without domain-specific fine-tuning, these 
performance differences likely stem from variations in base 
model architecture, pretraining data composition, and train­
ing methodologies rather than parameter count alone. This 
finding challenges the assumption that larger models necessa­
rily deliver superior performance for specialized clinical NLP 
tasks.
Architecture-agnostic framework
Our modular framework successfully operated across diverse 
LLM architectures from multiple vendors (Google Gemini, 
Meta Llama, Microsoft Phi, DeepSeek) with varying parame­
ter sizes (14B-70B). This architecture-agnostic design enables 
flexible model selection based on performance-cost tradeoffs 
and 
allows 
for 
easy 
integration 
of 
future 
model 
improvements.
Discussion
The reality gap in clinical NLP
Our study demonstrates a critical finding that has significant 
implications for clinical AI deployment: synthetic validation 
alone provides false confidence in model readiness. As shown 
in Tables 1-3, all models demonstrated excellent performance 
on synthetic data (93.8%-99.0% accuracy) but showed sub­
stantial degradation on real-world data (61.8%-87.7% 
recall), with performance drops ranging from 11 to 32 per­
centage points. This “reality gap” underscores the complexity 
and variability inherent in authentic clinical documentation. 
While synthetic test cases allow for controlled evaluation of 
model capabilities, they cannot fully capture the nuances, 
abbreviations, errors, and contextual complexity present in 
actual clinical practice.8
Model size and selection for clinical tasks
The lack of correlation between model size and performance 
challenges the “bigger is better” paradigm in clinical NLP. 
The 14B-parameter deepseek-r1-14b model outperformed its 
70B-parameter 
counterpart, 
and 
the 
70B-parameter 
llama3.3-70b showed the poorest overall performance. Since 
all models were evaluated off-the-shelf without domain-specific fine-tuning, these differences reflect variations in base 
model architecture, pretraining data composition, and 
Table 2. Model performance on real-world ground-truth fields.a
Model
Total GT fields
True positives
False negatives
Recall (%)
gemini-2.5-pro
6651
5831
820
87.7
gemini-2.0-flash-lite
6651
5566
1085
83.7
deepseek-r1-14b
6651
5161
1490
77.6
gemma3-27b
6651
5144
1507
77.3
deepseek-r1-70b
6651
4682
1969
70.4
phi4-14b
6651
4473
2178
67.3
llama3.3-70b
6651
4111
2540
61.8
Evaluation was performed only on the 6651 annotated positive fields from 90 breast cancer synoptic reports. Recall represents the percentage of ground-truth fields correctly extracted by each model, calculated as TP/(TPþFN). Bold values indicate the highest values.
Abbreviations: FN, false negative; TP, true positive.
a Due to incomplete negative annotations in the ground-truth dataset, traditional accuracy, precision, and specificity metrics could not be calculated for 
the real-world evaluation.
Table 3. Comparison between synthetic validation (accuracy with 
complete ground truth) and real-world evaluation (recall on annotated 
fields only), demonstrating the “reality gap” across all models.a
Model
Synthetic  
acc. (%)
Real-world  
recall (%)
Gap 
(pp)
gemini-2.5-pro
99.0
87.7
11.3
gemini-2.0-flash-lite
98.0
83.7
14.3
deepseek-r1-14b
97.2
77.6
19.6
gemma3-27b
96.9
77.3
19.6
deepseek-r1-70b
96.0
70.4
25.6
phi4-14b
95.0
67.3
27.7
llama3.3-70b
93.8
61.8
32.0
a Synthetic accuracy is calculated as (TPþTN)/(TPþTNþFPþFN) with 
complete ground truth. Real-world recall is calculated as TP/(TPþFN) on 
annotated positive fields only. Bold values indicate the highest values.
Abbreviations: acc., accuracy; FN, false negative; FP, false positive; TN, 
true negative; TP, true positive.
4                                                                                                                                                                                               
JAMIA Open, 2026, Vol. 9, No. 1

---

<!-- Page 5 -->

training methodologies rather than specialized clinical adap­
tation. For resource-constrained health-care settings, this 
finding is particularly encouraging, as it demonstrates that 
smaller, more efficient models can achieve competitive or 
superior performance compared to their larger counterparts, 
reducing computational requirements and deployment costs 
without sacrificing accuracy.
Appropriate deployment strategy
The observed performance characteristics define appropriate 
use cases for these systems. With recall ranging from 61.8% 
to 87.7% on ground-truth fields, even the best-performing 
models miss 12%-38% of annotated fields. This indicates 
that LLM-based extraction systems are well suited for screen­
ing and triage workflows where missing information is costly, 
but should not be relied upon for autonomous clinical 
decision-making. Instead, these systems should be deployed 
with mandatory human verification, particularly for fields 
that directly impact treatment decisions.9
Potential appropriate applications include prepopulating 
structured databases for manual review and correction, flag­
ging reports with potentially missing critical information, 
identifying candidates for clinical trial enrollment, and sup­
porting quality assurance and audit workflows. In each of 
these use cases, the system serves as a first-pass screening tool 
that increases efficiency while maintaining human oversight 
for final decision-making. The error rate of 12%-38% 
emphasizes that human review is not optional but essential 
for clinical deployment.
The essential role of real-world ground truth
Our findings emphasize that expert-annotated clinical data 
validation is not optional but essential for assessing true clini­
cal utility and safety before any clinical deployment. The 
labor-intensive process of manually curating 90 reports to 
generate 6651 ground-truth records was critical for revealing 
the actual performance characteristics of these systems. Regu­
latory frameworks and institutional review processes should 
require such real-world validation as a prerequisite for clini­
cal AI system deployment.10
Limitations
Several limitations should be considered when interpreting 
our findings. First, our ground-truth dataset contains only 
positive annotations (fields explicitly present in reports) with­
out negative annotations (fields explicitly marked as absent). 
This restricts our real-world evaluation to recall metrics and 
prevents calculation of precision, specificity, F1 score, and 
MCC, which require knowledge of true negatives. While this 
approach ensures we only evaluate on field-sample combina­
tions with definitive ground truth, it limits our ability to 
assess false positive rates. Second, our ground-truth dataset, 
while substantial, was derived from a single institution and 
may not fully represent the diversity of reporting practices 
across different health-care systems. Third, the manual anno­
tation process, while rigorous, is subject to interrater variabil­
ity. Fourth, our evaluation focused on breast cancer 
pathology reports, and generalizability to other cancer types 
or clinical domains remains to be established. Finally, the 
rapid pace of LLM development means that newer models 
may demonstrate improved performance characteristics.
Additionally, while this LLM-based approach demon­
strates promising performance, it introduces significant over­
head compared to simpler methods. Traditional rule-based 
approaches using regular expressions or deterministic NLP 
methods require substantially less computational resources 
and engineering complexity. However, these simpler methods 
proved inadequate for our task due to several factors: the 
extreme variability in how pathologists express the same clin­
ical findings (eg, “invasive ductal carcinoma” vs “IDC” vs 
“infiltrating ductal carcinoma”), the need to disambiguate 
context-dependent terminology, the requirement to handle 
negation and uncertainty statements, and the complexity of 
mapping free-text to a 229-field normalized ontology span­
ning 8 report types. The LLM-based system requires consid­
erable upfront costs including: (1) token costs for processing 
each report through multiple agent calls (estimated at $0.05-0.50 per report depending on model choice), (2) engineering 
expertise to design and maintain the modular agent work­
flow, and (3) domain expert time to manually curate ground-truth data for validation. These resource requirements must 
Table 4. Representative examples of correct and incorrect field extractions from synthetic validation dataset (gemini-2.5-pro model).
Type
Input text
Ground truth
Model output
True positives (correct extractions)
TP
“Additional Findings: Atypical 
ductal hyperplasia”
Field: adh 
Value: “Atypical ductal hyperplasia” 
Field: adh 
Value: “Atypical ductal hyperplasia” 
TP
“Distance from DCIS to Anterior 
Margin: Exact distance: mm. 
Found number 4”
Field: dcis_margin_exact 
Value: “Exact distance: — mm” 
Extra: 4 
Field: dcis_margin_exact 
Value: “Exact distance: — mm” 
Extra: 4 
False negatives (missed or incorrect extractions)
FN
“Tumor Site (Note B): At least:. 
nan. Found number 8”
Field: tumor_position_int 
Value: “Distance from nipple: — cm” 
Extra: 8 
Field: tumor_position 
Value: “8 o’clock” 
(misinterpreted as clock position) 
True negatives (correctly identified as absent)
TN
“Distant Site(s) Involved: Com­
ment(s):. nan. Some other free 
text.”
No nonregional lymph node field expected
No prediction made 
(correctly identified absence) 
False positives (incorrectly predicted present)
FP
“Glandular Differentiation: 
Tumor is malignant. nan”
Expected: Score 3
Predicted: “Cannot be determined” 
(vague text misinterpreted) 
Examples illustrate system performance across all 4 classification categories.
Abbreviation: DCIS, ductal carcinoma in situ.
JAMIA Open, 2026, Vol. 9, No. 1                                                                                                                                                                                                
5

---

<!-- Page 6 -->

be carefully weighed against the value of extracting struc­
tured data at scale. For institutions with limited computa­
tional resources or budgets, smaller models (eg, deepseek-r1-14b at 77.6% recall) may offer an acceptable performance-cost tradeoff compared to larger models.
Future directions
Future work should focus on several key areas to advance this 
technology toward clinical deployment. First, development of 
domain-specific fine-tuning strategies could improve real-world 
performance by training models on pathology-specific corpora. 
Second, investigation of ensemble approaches combining multi­
ple models may leverage the complementary strengths of differ­
ent architectures to achieve superior overall performance. Third, 
exploration of active learning strategies could efficiently 
improve model performance with minimal additional annota­
tion by intelligently selecting the most informative examples for 
human review. Fourth, expansion to other cancer types and clin­
ical domains would establish the generalizability of this 
approach beyond breast pathology. Fifth, development of uncer­
tainty quantification methods would enable the system to iden­
tify low-confidence extractions requiring human review, 
improving safety and user trust. Finally, integration with clinical 
workflows and assessment of impact on efficiency and data 
quality through prospective clinical trials would provide the evi­
dence base necessary for widespread adoption.
Conclusion
This study presents a comprehensive evaluation of an agent-based LLM system for extracting structured data from breast 
cancer synoptic reports. We successfully developed a modular 
AI agent system that extracts, normalizes, and structures 
unstructured breast cancer data from synoptic report free-text into computable formats for population-scale analytics. 
Our architecture-agnostic framework works across diverse 
LLM architectures with varying parameter sizes, enabling 
flexible model selection based on performance-cost tradeoffs.
Through dual-validation methodology, we identified a crit­
ical “reality gap” with all models showing significant per­
formance degradation from synthetic validation (93.8%- 
99.0% accuracy) to real-world ground truth (61.8%-87.7% 
recall), demonstrating that synthetic testing alone provides 
false confidence in clinical readiness. Real-world evaluation 
on 6651 annotated fields revealed that gemini-2.5-pro 
achieved the best performance (87.7% recall). Notably, we 
found that model size does not directly correlate with recall: 
the 14B-parameter deepseek-r1 (77.6%) outperformed its 
70B-parameter counterpart (70.4%), and the 70B-parameter 
llama3.3-70b achieved the lowest recall (61.8%). Since all 
models were evaluated off-the-shelf without domain-specific 
fine-tuning, these differences likely reflect variations in base 
model architecture, pretraining data composition, and train­
ing methodologies rather than parameter count alone.
The observed performance characteristics define an appro­
priate deployment strategy. With even the best models miss­
ing 12%-38% of annotated fields, these systems are 
positioned for screening and triage workflows where they can 
increase efficiency, but they require mandatory human verifi­
cation before clinical decisions. Our findings confirm that 
real-world ground-truth evaluation with expert annotation is 
essential for assessing true clinical utility and safety being a 
necessary step before any clinical deployment.
While LLM-based systems show considerable promise for 
unlocking the wealth of information in clinical free-text, our 
findings emphasize the need for rigorous real-world valida­
tion, appropriate deployment strategies with human over­
sight, and continued refinement of domain-specific training 
approaches. With these considerations in mind, such systems 
can serve as valuable tools to enhance the accessibility and 
utility of clinical data for research, quality improvement, and 
ultimately, better patient care.
Acknowledgments
This work was supported by Mayo Clinic.
Author contributions
Steven N. Hart (Conceptualization, Data curation, Formal 
analysis, Investigation, Methodology, Project administration, 
Software, Supervision, Validation, Visualization, Writing— 
original draft, Writing—review & editing) and Teya S. 
Bergamaschi (Data curation, Formal analysis, Methodology, 
Validation, Writing—original draft)
Funding
This research received no specific grant from any funding 
agency in the public, commercial, or not-for-profit sectors.
Conflicts of interest
The authors declare no competing interests.
Data availability
The normalized ontology schema and synthetic validation 
test cases are available upon request to the corresponding 
author. The clinical pathology reports used for real-world 
ground-truth evaluation contain protected health informa­
tion and cannot be shared publicly due to patient privacy 
regulations.
Ethics approval
This study was approved by the Mayo Clinic Institutional 
Review Board (IRB Protocol 25-003322).
References
01. Siegel RL, Giaquinto AN, Jemal A. Cancer statistics, 2024. CA 
Cancer J Clin. 2024;74:12-49.
02. Srigley JR, McGowan T, Maclean A, et al. Standardized synoptic 
cancer pathology reporting: a population-based approach. J Surg 
Oncol. 2009;99:517-524.
03. Hassanpour S, Langlotz CP. Information extraction from multi-institutional radiology reports. Artif Intell Med. 2016;66:29-39.
04. Spasic I, Nenadic G. Clinical text data in machine learning: system­
atic review. JMIR Med Inform. 2020;8:e17984.
6                                                                                                                                                                                               
JAMIA Open, 2026, Vol. 9, No. 1

---

<!-- Page 7 -->

05. Brown T, Mann B, Ryder N, et al. Language models are few-shot 
learners. 
Adv 
Neural 
Inf 
Process 
Syst. 
2020;33:1877-1901.
06. Touvron H, Martin L, Stone K, et al. Llama 2: open foundation 
and fine-tuned chat models. arXiv, arXiv:2307.09288, 2023, pre­
print: not peer reviewed.
07. Singhal K, Azizi S, Tu T, et al. Large language models encode clini­
cal knowledge. Nature. 2023;620:172-180.
08. Omiye JA, Gui H, Rezaei SJ, Zou J, Daneshjou R. Large language 
models in medicine: the potentials and pitfalls. Ann Intern Med. 
2024;177:210-220.
09. Thirunavukarasu AJ, Ting DSJ, Elangovan K, Gutierrez L, Tan 
TF, Ting DSW. Large language models in medicine. Nat Med. 
2023;29:1930-1940.
10. Wiens J, Saria S, Sendak M, et al. Do no harm: a roadmap for respon­
sible machine learning for health care. Nat Med. 2019;25:1627-1340.
© The Author(s) 2026. Published by Oxford University Press on behalf of the American Medical Informatics Association.
This is an Open Access article distributed under the terms of the Creative Commons Attribution License (https://creativecommons.org/licenses/by/4.0/), which permits 
unrestricted reuse, distribution, and reproduction in any medium, provided the original work is properly cited.
JAMIA Open, 2026, 9, 1–7
https://doi.org/10.1093/jamiaopen/ooag016
Research and Applications
JAMIA Open, 2026, Vol. 9, No. 1                                                                                                                                                                                                
7

---
