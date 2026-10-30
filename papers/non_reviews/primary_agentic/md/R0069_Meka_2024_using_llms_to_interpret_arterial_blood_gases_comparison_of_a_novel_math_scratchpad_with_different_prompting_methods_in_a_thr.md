---
title: "Using LLMs to Interpret Arterial Blood Gases: Comparison of a Novel Math Scratchpad with Different Prompting Methods in a Three-Arm Trial."
first_author: "Meka"
year: 2024
doi: "10.1136/bmj.i2139"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0069_Meka_2024_using_llms_to_interpret_arterial_blood_gases_comparison_of_a_novel_math_scratchpad_with_different_prompting_methods_in_a_thr.pdf"
total_pages: 10
---

# Using LLMs to Interpret Arterial Blood Gases: Comparison of a Novel Math Scratchpad with Different Prompting Methods in a Three-Arm Trial.

**Authors/First Author:** Meka  
**Year:** 2024  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1136/bmj.i2139  
**Source PDF:** [R0069_Meka_2024_using_llms_to_interpret_arterial_blood_gases_comparison_of_a_novel_math_scratchpad_with_different_prompting_methods_in_a_thr.pdf](../pdf/R0069_Meka_2024_using_llms_to_interpret_arterial_blood_gases_comparison_of_a_novel_math_scratchpad_with_different_prompting_methods_in_a_thr.pdf)

---

<!-- Page 1 -->

Using LLMs to Interpret Arterial Blood Gases: Comparison of a Novel Math 
Scratchpad with Different Prompting Methods in a Three-Arm Trial 
Praveen Meka, MD MBA1, 2, Christine Tsien Silvers, MD PhD2, 3, Bharath Gunapati3, Qing Liu3 
1Dana-Farber Cancer Institute, Boston, MA; 2Harvard Medical School, Boston, MA; 3Amazon 
Web Services, Boston, MA 
ABSTRACT 
 
Large language models (LLMs) have demonstrated proficiency in various tasks, yet their effectiveness in a clinical 
decision support system (CDSS) is evolving. One challenge is their limited ability to perform calculations. This 
study evaluates a novel method of using a custom math scratchpad to perform domain-specific calculations in 
interpreting Arterial Blood Gases (ABGs). Three methods are compared: zero-shot prompting (Method 1), prompt 
engineering with Retrieval-Augmented Generation (RAG) (Method 2), and a combined novel math scratchpad, 
RAG, and prompt engineering (Method 3). The LLM-integrated CDSS achieved an accuracy rate of 86% (43/50) 
[confidence interval (CI) 74%–93%] across a dataset of 50 ABG results when utilizing Method 3, compared to 78% 
(39/50) [CI 65%–87%] for Method 2 and 48% (24/50) [CI 35%–61%] for Method 1. The evaluation demonstrates a 
math scratchpad’s utility in ABG interpretation by overcoming LLMs’ calculation limitation. Further testing with 
real-world patient ABG data is needed. 
 
Keywords: AI, Blood Gas, ABG, Math Scratchpad, Large Language Models, LLMs, Generative AI, Clinical Decision 
Support Systems, CDSS 
 
INTRODUCTION 
 
The past few years have been exciting for artificial intelligence (AI) in healthcare. Large language models (LLMs) 
have been fascinating, especially in medical applications, with some surprising anecdotal findings. For instance, 
empathy was reported to be higher when patients interacted with large language models compared to interacting with 
actual physicians in online forums.1 Models like Flan-PaLM have set new accuracy records2 in the United States 
Medical Licensing Exams (USMLE), and a published review that looked at 33 randomized controlled trials involving 
27,404 patients found that using AI tools during colonoscopy cut in half the number of missed polyps.3 These studies 
highlight the promise of AI technology being developed, not limited just to text but also for images and videos.4 
 
Despite advances, LLMs do not yet measure up to human clinicians, underscoring the necessity for further 
development to ensure their safe and efficacious use in clinical settings. Anyone who has experimented with LLMs 
will likely agree that their effectiveness depends on the method of prompting or asking questions. Prompt engineering 
is a technique in which model inputs (by way of prompts or questions) are designed to produce optimal outputs. 
Prompt-building might involve listing small, manageable steps to guide the LLM. The goal is to help the LLM proceed 
systematically, thus reducing hallucinations, by using steps with purposeful redundancy.5 For instance, when 
attempting to interpret partial pressure of carbon dioxide (pCO2) using an LLM, begin by noting the normal range, 
which is 35–45 mmHg in this case. Sometimes, it is necessary to further clarify how ranges need to be interpreted. 
For example, explicitly state that a value is normal if it falls within the stated normal range: “If pCO2 is between 35–
45 mmHg, the pCO2 is normal.” Sequencing the steps helps an LLM understand the order of operations. The concept 
of chain of thought is closely related to such logical flow, as language models perform better in reasoning and problem-solving through a series of logical steps. Finally, providing one or a few examples of an interpreted arterial blood gas 
(ABG) in the prompt can be very useful to structure an LLM’s output. To present such an example is known as one-shot or few-shot prompting, respectively, depending on the number of examples provided in the prompt. Zero-shot 
prompting, on the other hand, is a technique where a model can generate an output for an input that it has not been 
given an example for. The model uses its overall generation capabilities to generate a coherent response even if it has 
never been trained on the input data before. It is important to note that these prompting techniques can be built into a 
prompt template so that a user would not need to enter this every time an ABG is asked to be interpreted.  
 
As the popularity of LLMs rise, the authors test its usefulness as part of a clinical decision support system (CDSS). 
Currently, most decision tools have static logic. Such static logic tools need to include a lot of edge cases and are 
constrained by the limited variability in output. With an LLM as part of a CDSS, the opportunity exists for asking the 
871

---

<!-- Page 2 -->

tool to explain its decision and provide details, especially helpful for trainees while adding flexibility to static logic. 
The interpretation of ABG results, like several other CDSS tools, is algorithmic yet complicated. This study evaluates 
the feasibility of using an LLM as part of a hybrid clinical decision support tool that leverages both a rule-based 
algorithm and the ability of an LLM to provide detailed explanations about ABG results interpretation.  
 
For healthcare applications, where accuracy is paramount, selecting the right model is important. The model needs to 
have been trained on medical data and demonstrate reliability. Choosing the appropriate LLM for a specific task is 
akin to selecting the right candidate for a job. Perhaps the biggest problem with LLMs is that they can hallucinate. 
Models generate responses based on likelihoods of next words from learned patterns, making difficult distinction 
between factual and fabricated content in their responses. This results in unreliability for providing accurate facts. 
Another reason for hallucinations is the significant weakness of LLMs in performing mathematical calculations. 
Simple calculations, like checking if a number falls within a specific range, can be challenging for LLMs. This is 
particularly problematic in medical settings, where many important values exist in ranges. If an LLM cannot accurately 
determine whether a number lies within a certain range, it can quickly lead to downstream errors in interpreting 
medical data. For example, an LLM might fail checking if 2.11 is in the range of 1.5 to 2.9. So, creating a solution is 
required for such situations. The reason for such a deficiency in performance is due to the fact that LLMs generate 
text probabilistically rather than by performing precise calculations. When models are trained on tokens, they predict 
the next best token in a sequence based on probability. Adding randomness to output generation increases creativity 
but also increases tendency to hallucinate. Tokens refer to a discrete unit of text, such as a word or number that the 
model processes. The LLM’s training might not work for performing math skills. Hence when a CDSS requires 
algorithmic calculations, such skills can be particularly challenging for LLMs. To address the issue of performing 
simple mathematical calculations, some LLMs have natively generated a creative workaround. A code generator LLM 
writes code (e.g., in Python), which then performs the needed calculation, or an LLM could choose to use math agents. 
The results of such methods are to provide more accurate answers. These methods effectively bypass the LLM’s 
limitations with direct mathematical computations. This method might, however, be inconsistent for complex domain-specific calculations, such as checking pH consistency in ABG results. Here, the authors propose a novel method of 
using a custom math scratchpad to allow the LLM to perform domain-specific calculations (e.g., the Henderson-Hasselbalch equation), followed by auto-creation of a new prompt that is prepopulated with the calculated values. In 
this paper, the interpretation of ABGs is utilized to demonstrate the use of this math scratchpad concept.  
 
ABG interpretation is a crucial skill that clinicians use variably depending on their specialty. Several methods exist, 
namely, the Boston, Classical, Stewart, or Copenhagen method. The Boston method for blood gas interpretation 
primarily uses bicarbonate levels to assess underlying acid-base disorders. It relies on comparing measured 
bicarbonate to expected bicarbonate values calculated using simple rules. Complex mixed acid-base disturbances can 
be particularly time-consuming and challenging to interpret by this method. Thus, an LLM-based hybrid CDSS that 
can quickly and accurately interpret ABG results could be helpful to clinicians. Different architectures leveraging the 
use of an LLM as part of an ABG interpretation CDSS are tested here. 
 
METHODS 
 
Study Design: 
The study design is a three-arm trial. It is designed to assess the accuracy of an LLM-based ABG interpreter using 
three different prompting methods: zero-shot prompting (Method 1), prompt engineering with Retrieval-Augmented 
Generation (RAG) (Method 2), and a combination of a novel math scratchpad with RAG and prompt engineering 
(Method 3). 
 
Dataset:  
A curated dataset of 50 different ABG results (Table 1) ranging from normal to having single and multiple acid-base 
abnormalities was employed. The curated ABG database was constructed with a predetermined answer key which was 
clinician-verified for accuracy. The ABGs were selected from clinical vignettes, question banks, and online resources 
with known answers that are treated as the gold-standard answer key. Clinical judgement was additionally used to 
verify the correctness. This collated bank of ABG results covers a range of clinical scenarios, varying from normal to 
simple primary acid-base abnormality to mixed primary-secondary disorders.  
The target sample size was calculated to be 50 to achieve statistical power of 90%, assuming effect size greater than 
30%. The accuracy of the intervention was marked as ‘True’ when the LLM output included all the abnormalities 
872

---

<!-- Page 3 -->

listed in the answer key. A ‘partial’ or incorrect answer was marked ‘False.’ The proportional confidence interval 
(prop CI) with bounds for each subgroup was then calculated.  
 
 
Table 1.  A sample set of ABG values (numbers from Columns A, B, and C) that were provided to the LLM, along 
with the desired interpretation (Column D). Each row represents a single clinical scenario. 
 
 
 
 
 
Model Selection: 
Four popular LLMs were selected given the ease of availability at the time of evaluation: OpenAI ChatGPT, Anthropic 
Claude 2, Meta Llama, and Google Bard. These models were known to be trained on general-purpose data and are 
considered general-purpose GPTs. To evaluate and choose the best for our use case, we created a set of five ABG 
results and asked each model to interpret them using zero-shot prompting. The output was evaluated subjectively by 
the authors for medical lexicon and logical reasoning only. The authors felt that Anthropic Claude 2’s output 
demonstrated better use of appropriate medical lexicon and a stepped reasoning approach like that of a medical student. 
(To note, newer versions of Claude have since been released.) 
 
Claude 2*, a leading LLM from Anthropic at the time of the study, enables a wide range of tasks and was accessed on 
Amazon Bedrock, a managed service that offers a choice of popular foundation models. 
 
Analyses: 
The study, a three-arm trial comparing varied prompting methods (Figure 1), was done between September 2023 and 
March 2024. The prompting methods were Method 1, Method 2, and Method 3, as outlined earlier. Method 3 is a 
novel hybrid approach incorporating a math scratchpad for domain-specific calculations with an LLM. Zero-shot 
prompting, as described above, is when a question is asked of an LLM without offering any specific training examples. 
An example is asking an LLM, “Interpret the following Arterial Blood Gas pH 7.36 pCO2 49 HCO3⁻ 28.” The model 
uses its nonspecific generation capabilities to produce an output. Prompt engineering is a technique in which model 
inputs (by way of prompts or questions) are designed to produce desired outputs. For instance, listing small, 
manageable steps to guide the LLM—such as 'Imagine you are a Pulmonary Specialist'—and subsequently linking 
steps with purposeful redundancy, like explicitly noting normal ranges when interpreting pH: 'If pH is between 7.36 
873

---

<!-- Page 4 -->

and 7.46, the pH is normal.’ Sequencing steps helps an LLM understand the order of operations. For domain-specific 
knowledge in ABG interpretation, RAG was instituted. RAG is a technique that helps an LLM yield more relevant 
responses to queries.7 When prompted, a search for relevant information within a user-established database is done. 
This provides relevant chunked information to the large language model as context in addition to the prompt to assist 
in answering the query. The relevant chunk is identified in a pre-embedded database by ‘vector similarity.’ This 
method enhances the reliability and depth of knowledge in the LLM's answers, especially for specialized information.7 
The RAG database in the study included relevant articles from PubMed and relevant chapters from a textbook 
outlining interpretation of ABGs.8,9,10,11,12,13,14 Finally, the authors built a math scratchpad to perform domain-specific 
calculations in combination with prompt engineering and RAG to prompt the LLM. This hybrid approach is novel in 
its use by a CDSS, in this case an ABG interpreter. The math scratchpad included a combination of simple rules, 
complex equations, and scripting to automate the calculation process. Instances of simple rules involved identifying 
acid-base imbalances by comparing values such as pH, pCO2, and HCO3⁻ to normal ranges. Complex equations 
involved calculating expected pCO2 compensation, predicted pH using the Henderson-Hasselbalch’s equation, and 
delta gap analysis when the anion gap was elevated. Another example was if the model’s initial interpretation (e.g., 
diagnosing alkalosis when the pH was low) contradicted the scratchpad’s output, it was prompted to reanalyze the 
case. An additional instance of a scratchpad rule involved deriving the expected pCO2 compensation range and if the 
given pCO2 fell within this range, the model would classify the condition as compensated.  
 
 
 
Figure 1. Comparison of varying prompting methods evaluated by the authors. 
 
 
Overall, the equation results helped guide the model’s decisions, but they did not independently determine the 
diagnosis. The final output was driven by a combination of model reasoning, structured prompting, and validation 
checks. The scratchpad calculations helped anchor the model’s reasoning within clinical guidelines. In summary, the 
calculation automation occurred in two steps: (1) key values were extracted and saved to the scratchpad, and (2) a 
Python script performed all relevant calculations. This process allowed us to offload the mathematical burden from 
the LLM, ensuring that the model received structured intermediate results to interpret rather than need to compute raw 
values. 
 
Figure 2 shows the workflow for leveraging a math scratchpad tool. In this setup, a user first prompts the LLM to 
organize the input text data into a JSON format which is passed to a “scratchpad” to complete calculations. JSON 
format allows keys to match values, for example, {“pH”: “7.2”, “pCO2”: “36”, “HCO3”: “17”}. LLMs can enhance 
User Input
RAG
Claude LLM
Final Output
User Input
RAG
Claude LLM
Final Output
User Input
Claude LLM
Final Output
Method 1 : Zero-Shot Prompting
System Prompt 
Engineering
System Prompt Engineering
Method 2: System Prompt Engineering with Retrieval-Augmented Generation
Claude LLM
Math Scratchpad
•
Rule-based Static Logic 
Math Calculations
•
JSON Output of Values
Method 3: Hybrid Approach: Math Scratchpad with System Prompt Engineering with Retrieval-Augmented Generation
874

---

<!-- Page 5 -->

a CDSS, which traditionally depends on static logic, by increasing explainability and broadening the aperture for 
interpreting edge cases.  
 
 
 
  Figure 2. Workflow for using an LLM to analyze ABG results, leveraging a rule-based math scratchpad. 
 
 
 
Statistical Analysis: 
An ABG interpretation is marked as ‘True’ when the LLM output included all the abnormalities listed for the case in 
question in the gold-standard answer key. A ‘partial’ or incorrect output would be marked ‘False.’ The accuracy is 
then measured by proportion of ‘True’ cases out of the dataset of 50 cases. The proportional confidence interval with 
bounds for each subgroup was then calculated. 
 
CI = 𝑝  ± 𝑧  × )𝑝(1  − 𝑝)
𝑛
 
 
p: Accuracy proportion (the observed proportion of ‘True’) 
z: Z-score corresponding to the desired confidence level (1.96 for 95% confidence) 
n: Sample size 
 
Bias: 
The authors acknowledge the possibility of sampling bias given the curated list of ABG results. An effort was made 
to prepare a balanced dataset of commonly encountered ABGs. 
 
*Claude 2 was the leading LLM from Anthropic at the time of this project. More recent Claude models have been 
released since then.  
 
 
 
 
875

---

<!-- Page 6 -->

Figure 3.  Example of the LLM’s successful interpretation of a compensated, mixed acid-base disorder using 
Method 3. 
 
 
RESULTS 
 
For demonstrating the comparison amongst various prompting methods (Figure 1) to interpret ABGs using LLMs, a 
curated list of 50 ABG results with varying primary and secondary acid-base abnormalities with a known pre-determined answer key was created (Table 1). The dataset was then used to test the LLM’s ability to interpret ABG 
results between September 2023 and March 2024 using application programming interfaces (APIs) in a three-arm trial 
(Table 2).  
 
 
Table 2. Summary of findings contrasting the percentage of 50 ABG test cases interpreted accurately using an LLM 
with Methods 1, 2, and 3. 
 
Method 1 (ABGs interpreted by LLM with Zero-Shot 
Prompting)  
48 % (24/50)  
proportional CI (35%–61%)  
Method 2 (ABGs interpreted by LLM with RAG and 
Prompt Engineering) 
78% (39/50) 
proportional CI (65%–87%) 
Method 3 (ABGs interpreted by LLM with RAG, Math 
Scratchpad, and Prompt Engineering) 
86 % (43/50) 
proportional CI (74%–93%) 
 
876

---

<!-- Page 7 -->

Claude 2 achieved 48% accuracy (24/50) [CI 35%–61%] in analyzing ABG results with Method 1, when solely using 
zero-shot prompting. Using popular techniques of prompt engineering and RAG, Method 2 had improved accuracy to 
78% (39/50) [prop CI 64% –87%].  
 
Finally, to solve for a deficiency in math skills affecting the LLM’s performance, a novel hybrid prompting method, 
a combination of RAG, prompt engineering, and math-scratchpad tool with domain-specific logic, i.e., Method 3, was 
tested. This resulted in improved accuracy up to 86% (43/50) [prop CI 73%–93%]. Figure 3 illustrates an example of 
the LLM’s successful interpretation. Table 2 shows the tabulated results comparing the three prompting methods. 
Figure 4 presents the results of the three methods in a box plot. 
 
 
 
 
Figure 4. Box plot of findings comparing the varied prompting methods. 
 
 
 
Error analyses revealed trends that guided our iterative development. Model 1 frequently exhibited hallucinations, 
likely due to training bias—for example, misclassifying a case as metabolic acidosis despite correctly identifying an 
elevated pH. It also misinterpreted normal values as abnormal (e.g., labeling a normal range pCO2 as low). Model 2 
demonstrated fewer hallucinations but remained error-prone in calculation-heavy tasks, such as incorrect calculation 
of Henderson-Hasselbach’s equation and compensation calculations. Furthermore, it displayed inconsistencies—
producing different outputs when asked the same question multiple times. Model 3 showed improved accuracy and 
consistency in both calculation and hallucination domains, but struggled with algorithmic application in complex 
cases, particularly those involving multiple acid-base disorders. For example, it often failed to interpret delta gap when 
an elevated anion gap was present. These insights will continue to guide the iterative refinement of the decision 
architecture. 
 
LIMITATIONS 
 
The authors acknowledge the presence of sampling bias given the size and nature of the curated test dataset, which 
did not include ambiguous clinical scenarios occasionally encountered in the real world. This limits the 
generalizability of the results. While the current implementation using Claude 2 demonstrates promising results with 
the scratchpad approach, its generalizability to other LLMs—particularly open-source models—remains uncertain and 
Pooled 
Average 
71%
Method 3
74                            93
Method 2
65           
87
Method 1
35                        61
86%
48%
78%
877

---

<!-- Page 8 -->

would require dedicated cross-model testing. Model performance can often vary significantly due to differences in 
architecture, reasoning capabilities, and the potential for fine-tuning. 
 
DISCUSSION 
                                  
The rising popularity of LLMs raises questions about their usefulness as part of CDSS tools. When creating a software 
tool for traditional rule-based CDSS logic, it is limited by fixed output and need to program in a lot of edge cases, 
which can be cumbersome. Unlike a traditional CDSS with static logic, LLMs offer the possibility of interactive 
questioning and dynamic output. This study demonstrates that a general purpose LLM has limited utility in CDSS 
tools when domain-specific knowledge is required. However, hybrid methods, such as used in Method 3 in the study, 
could revolutionize the clinical decision support ecosystem by bringing together domain-specific static logic with the 
logic flexibility of an LLM to automate error-prone and/or time-consuming healthcare processes. An estimated 
98,000–250,000 annual deaths in the United States are attributed to medical errors.15,16 LLM-integrated CDSS tools 
have the potential to help improve healthcare processes and decrease medical errors by automating and enhancing 
logic tools that can assist clinicians. 
 
In this paper, the authors explored the integration of LLMs into a CDSS, which showed promising results in a complex 
clinical task—interpreting ABG results. By leveraging a hybrid approach (Method 3), including a math scratchpad for 
domain-specific calculations with RAG and prompt engineering, Anthropic’s Claude 2 demonstrated improved 
accuracy. The LLM’s performance was significantly enhanced, increasing from 48% (24/50) [prop CI 35%–61%] 
using zero-shot prompting to 86% (43/50) [prop CI 74%–93%] when using the hybrid Method 3. It is important to 
point out that the curated ABG test dataset, while useful for optimizing internal validity, does not fully represent the 
complexities and uncertainties that could be found in real-world clinical settings. It would also be valuable to see 
during clinical validation how the tool manages and communicates uncertainty. 
 
We furthermore recognize that deploying this tool in real-world settings presents additional challenges, such as 
regulatory, technical, and usability challenges. FDA guidance on LLM-integrated clinical tools continues to evolve. 
Ultimately, robust validation will be necessary given automation bias in clinical AI tools used in high-stakes 
environments. Given that this tool generates clinical interpretations (e.g., acid-base diagnoses), it may be classified as 
a medical device depending on its intended use thus requiring FDA approval versus only 510(k) clearance. On the 
technical side, integration with various Electronic Health Record (EHR) systems will require careful attention to data 
accuracy, security, and interoperability. Finally, usability testing and clinician feedback will be key to adoption. 
Simple user interface design and transparency in decision logic will support safe and effective deployment in clinical 
environments. 
 
An example of a widely used CDSS is the automated reporting of electrocardiograms (ECGs), which was first 
developed in the 1970s. It is a useful adjunct for rapid decision-making by the clinician with flagging of serious 
conditions such as arrhythmias or myocardial infarction. By automating tasks such as ECG interpretation and then 
enhancing them using clinically-relevant LLM-generated text outputs, LLM-integrated CDSS tools could further help 
clinicians. The hybrid method of rule-based logic in a math scratchpad powered by LLMs develops a clever new 
extension of a historical theme—preprocessing of clinical data to improve the accuracy of a diagnostic CDSS. The 
scratchpad technique shows strong potential as a modular, reusable framework for preprocessing and guiding LLM 
outputs. Once validated robustly in ABG analysis, the technique could be tested in other clinical domains that also 
rely on structured reasoning or domain-specific algorithms such as dose-specific calculators or opioid cross-dosing 
calculators. 
 
In conclusion, the study demonstrates the effectiveness of using LLMs in analyzing ABG results and highlights the 
importance of prompting methods (Figure 4) on accuracy. The results of this study provide a foundation for further 
research into integrating LLMs into clinical decision support. To fully realize the potential of LLMs in healthcare, the 
authors believe continued careful and controlled testing and validation on real-world clinical data and in clinical 
settings is essential. The next stage of development should therefore expand testing significantly prior to 
recommending integration of LLMs into CDSS tools. 
 
 
Acknowledgement: The authors would like to acknowledge help by the DFCI Innovation office and AWS 
Academic Medicine team for access to Claude 2 and compute resources. 
878

---

<!-- Page 9 -->

Corresponding Author: Praveen N Meka MD, MBA; email: praveen_meka@dfci.harvard.edu 
 
Conflict of Interest: Dr. Silvers, Mr. Gunapati, and Mr. Liu are employed by and have personal equity interest in 
Amazon Web Services. 
 
Source of Funding: None 
 
References 
 
1. Ayers JW, Poliak A, Dredze M, Leas EC, Zhu Z, Kelley JB, et al. Comparing physician and artificial intelligence 
chatbot responses to patient questions posted to a public social media forum. JAMA Intern Med. 2023 Jun 
1;183(6):589-596. doi: 10.1001/ jamainternmed. 2023.1838. PMID: 37115527. 
2. Singhal K, Azizi S, Tu T, Mahdavi SS, Wei J, Chung HW, et al. Large language models encode clinical 
knowledge. Nature. 2023 Aug;620 (7972):172-180. doi: 10.1038/s41586-023-06291-2. Epub 2023 Jul 12. PMID: 
37438534. 
3. Lou S, Du F, Song W, Xia Y, Yue X, Yang D, et al. Artificial intelligence for colorectal neoplasia detection 
during colonoscopy: a systematic review and meta-analysis of randomized clinical trials. EClinicalMedicine. 
2023. PMID: 38078195.  
4. Rao A, Kim J, Kamineni M, Pang M, Lie W, Succi MD. Evaluating ChatGPT as an adjunct for radiologic 
decision-making. medRxiv. 2023 Feb 7:2023.02.02.23285399. doi: 10.1101/2023.02.02.23285399. Preprint. 
PMID: 36798292.  
5. Polak MP and Morgan D. Extracting accurate materials data from research papers with conversational language 
models and prompt engineering. Nature Communications. 2024 Feb 21;15(1):1569. doi: 10.1038/s41467-024-45914-8. 
6. Omiye JA, Gui H, Rezaei SJ, Zou J, Daneshjou R. Large language models in medicine: potentials and pitfalls. 
Annals of Internal Medicine. 2024 Feb;177(2):210-220. doi: 10.7326/M23-2772. Epub 2024 Jan 30. 
 
7. Ge J, Sun S, Owens J, Galvez V, Gologorskaya O, Lai JC, et al. Development of a liver disease-specific large 
language model chat interface using retrieval augmented generation. Hepatology. 2024 Mar 7. doi: 
10.1097/HEP.0000000000000834.  
8. Burns 
GP. 
Arterial 
blood 
gases 
made 
easy. 
Clinical 
Medicine 
2014 
Feb; 
14(1): 
66-68. 
doi: 10.7861/clinmedicine.14-1-66. 
9. Nitu M, Montgomery G, Eigen H. Acid-base disorders. Pediatrics in Review. 2011 Jun;32(6):240-251. doi: 
10.1542/pir.32-6-240. 
10. Morganroth, ML. An analytic approach to diagnosing acid-base disorders. Journal of Critical Illness. 1990;5(2): 
138-150. 
11. Crowley NJ, Owen A, Bion JF. Interpreting arterial blood gas results. British Medical Journal. 2013 Jan 16:346: 
36-38. 
12. Kaufman 
DA. 
Interpretation 
of 
arterial 
blood 
gases 
(ABGs). 
American 
Thoracic 
Society. 
https://www.thoracic.org/professionals/clinical-resources/critical-care/clinical-education/abgs.php. 
Accessed 
March 18, 2024. 
13. Thakur M. Analyzing the arterial blood gases: a comprehensive approach. Res Inno in Anesth. 2019; 4(2):50-54. 
14. Sood P, Paul G, Puri S. Interpretation of arterial blood gas. Indian Journal of Critical Care Medicine. 2010 
Apr;14(2):57-64. doi: 10.4 103/0972-5229.68215. 
879

---

<!-- Page 10 -->

15. Kohn LT, Corrigan JM, Donaldson MS, editors. Institute of Medicine (US) Committee on Quality of Health Care 
in America. To Err Is Human: Building a Safer Health System. Washington (DC): National Academies Press 
(US); 2000. PMID: 25077248. 
16. Makary MA, Daniel M. Medical error—the third leading cause of death in the US. BMJ. 2016 May 3;353:i2139. 
doi: https://doi.org/10.1136/bmj.i2139. 
 
880

---
