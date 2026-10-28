---
title: "Critical Appraisal Tools for Evaluating Artificial Intelligence in Clinical Studies: Scoping Review"
first_author: "Cabello"
year: 2025
doi: "10.2196/77110"
study_type: "Scoping Review"
source_pdf: "Cabello_2025_Critical_Appraisal_Tools_for_Evaluating_Artificial.pdf"
total_pages: 23
---

# Critical Appraisal Tools for Evaluating Artificial Intelligence in Clinical Studies: Scoping Review

**Authors/First Author:** Cabello  
**Year:** 2025  
**Study Type:** Scoping Review  
**DOI / Identifier:** 10.2196/77110  
**Original PDF:** `Cabello_2025_Critical_Appraisal_Tools_for_Evaluating_Artificial.pdf` (23 pages)

---


<!-- Page 1 -->


### Review


Critical Appraisal Tools for Evaluating Artificial Intelligence in Clinical Studies: Scoping Review Juan B Cabello1, MD, PhD; Vicente Ruiz Garcia 2, MD; Miguel Torralba3, MD, PhD; Miguel Maldonado Fernan- dez4, MSc, MPH, MD, PhD; Marimar Ubeda5, MSc; Eukene Ansuategui6, MSc; Luis Ramos-Ruperto7, MD; Jose I Emparanza8, MD, PhD; Iratxe Urreta8, PhD; Maria Teresa  Iglesias8, PhD; Jose I  Pijoan9, MD, PhD; Amanda Burls10, BA, MBBS, MSc 1Critical Appraisal Skills Program Spain, Alicante, Spain 2Unidad de Hospitalización a Domicilio, Hospital Universitari i Politècnic La Fe, Valencia, Spain 3Servicio de Medicina Interna, Hospital Universitario de Guadalajara, Guadalajara, Spain 4Department of ENT, Hospital Vital Alvarez Buylla, Mieres, Spain 5Hospital Donostia, Donostia - San Sebastian, Spain 6Biblioteca virtual de salud de Euskadi, Vitoria, Spain 7Unidad de VIH, Medicina Interna, Hospital Universitario La Paz, Madrid, Spain 8Unidad de Epidemiologia Clínica e Investigación, CIBER-SP, Hospital Universitario Donostia, San Sebastian, Spain 9Instituto de Investigación Sanitaria Biobizkaia-Hospital Universitario Cruces, Bizkaia, Baracaldo, Spain 10City St George's, University of London, London, United Kingdom Corresponding Author: Juan B Cabello, MD, PhD


### Critical Appraisal Skills Program Spain


C/ Enriqueta Elizaizin, 2, E 5, 7C Alicante 03007


### Spain


Phone: 34 619669243 Email: jbcabello@gmail.com


### Abstract


Background: Health research that uses predictive and generative artificial intelligence (AI) is rapidly growing. As in traditional clinical studies, the way in which AI studies are conducted can introduce systematic errors. The translation of this AI evidence into clinical practice and research needs critical appraisal tools for clinical decision-makers and researchers. Objective: This study aimed to identify existing tools for the critical appraisal of clinical studies that use AI and to examine the concepts and domains these tools explore. The research question was framed using the Population-Concept-Context (PCC) framework. Population (P): AI clinical studies; Concept (C): tools for critical appraisal and associated constructs such as quality, reporting, validity, risk of bias, and applicability; and context (C): clinical practice. In addition, studies on bias classification and chatbot assessment were included. Methods: We searched medical and engineering databases (MEDLINE, Embase, CINAHL, PsycINFO, and IEEE) from inception to April 2024. We included clinical primary research with tools for critical appraisal. Classical reviews and systematic reviews were included in the first phase of screening and excluded in the secondary phase after identifying new tools by forward snowballing. We excluded nonhuman, computer, and mathematical research, and letters, opinion papers, and editorials. We used Rayyan (Qatar Computing Research Institute) for screening. Data extraction was done by two reviewers, and discrepancies were resolved through discussion. The protocol was previously registered in Open Science Framework . We adhered to the PRISMA-ScR (Preferred Reporting Items for Systematic reviews and Meta-Analyses extension for Scoping Reviews) and the PRISMA-S (PRISMA-Search) extension for reporting literature in systematic reviews. Results: We retrieved 4393 unique records for screening. After excluding 3803 records, 119 were selected for full-text screening. From these, 59 were excluded. After inclusion of 10 studies via other methods, a total of 70 records were finally included. We found 46 tools (26 guides for reporting AI studies, 16 tools for critical appraisal, 2 for study quality, and 2 for risk of bias). Nine papers focused on bias classification or mitigation. We found 15 chatbot assessment studies or systematic reviews of chatbot studies (6 and 9, respectively), which are a very heterogeneous group. JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 1 (page number not for citation purposes)

---

<!-- Page 2 -->

Conclusions: The results picture a landscape of evidence tools where reporting tools predominate, followed by critical appraisal, and a few tools for risk of bias. The mismatch of bias in AI and epidemiology should be considered for critical appraisal, especially regarding fairness and bias mitigation in AI. Finally, chatbot assessment studies represent a vast and evolving field in which progress in design, reporting, and critical appraisal is necessary and urgent. J Med Internet Res 2025;27:e77110; doi: 10.2196/77110 Keywords: artificial intelligence; critical appraisal tools; scoping review; reporting guides; risk of bias


### Introduction


Much clinical research is unreliable because of systematic errors in the way the study was conducted or because the research findings are not generalizable to the context in which a decision is being made. When presented with research findings, it is very important, therefore, that clinicians and policymakers can assess the certainty of the evidence—that is, the level of confidence they can have that the estimated effect from a study or studies can be relied upon to support a particular decision or recommendation [1]. To help decision-makers decide whether research is trustworthy and applicable to their context, tools and checklists have been developed to critically appraise the validity, results, and relevance of clinical and health care studies. There are many different tools that are adapted for different study designs. In addition to critical appraisal tools, there are also tools to guide the reporting of studies, ensuring that all relevant information is transparently and accurately included in the “Methods” and “Results” sections. Many examples of reporting tools are provided on the EQUATOR Network Website. As new technologies develop and study designs evolve, there is a need to update and develop new critical appraisal tools to look for potential biases and flaws in these designs and to ensure that there is guidance on how such studies should be reported transparently and fully. The exponential growth of the use of artificial intelligence (AI) is among the most important innovations in health care and clinical studies design. The term “artificial intelligence” was coined in 1956 to refer to the activity of machines to mimic human intelligence or behavior [ 2]. Today, AI in health care encompasses a wide range of technologies and


### methods [3,4].


There are many types and definitions of AI, and these are expanding all the time. One broad categorization is generative versus predictive AI: the former creates new content, while the latter analyzes data to make predictions. Both are used in health care. Other common classifications of AI are outlined below. The different types of AI are not mutually exclusive but overlap and build upon one another. Classic AI is a simple rule-based system with a defined structure that is programmed and does not learn. Machine learning (ML) allows computers to learn from data and perform tasks without being explicitly programmed, improving with exposure to additional data. Deep learning is a type of ML that uses multilayer algorithms to create an artificial neural network that can learn and make intelligent decisions on its own. Artificial vision or computer vision uses algorithms that enable machines to capture, process, analyze, and interpret digital images and video. Natural language processing is a type of ML that enables computers to understand and communicate with human language. It is used, for example, by chatbots (computer programs that simulate conversation with human end users). Large language models (LLMs) are a further development of natural language processing that trains on large datasets to generate rather than analyze text. These form the basis of applications such as ChatGPT, launched by OpenAI in November 2022. All these approaches are being used in clinical and health care settings, for example, to make diagnoses [ 5], identify cancers on imaging [ 6,7], assess prognosis [ 8], develop and test treatments, and create a diverse ecosystem of chatbots [ 7, 9] that are currently a promising cutting edge in health care. Just as traditional health research can have systematic errors that lead to biased or nongeneralizable results, so AI


### methods can introduce their own systematic errors during


the design, data collection, training, or evaluation stages, which threaten the validity and reliability of AI models’ data analysis, findings, and conclusions. Such errors can arise from several different sources, including, but not limited to, flawed data, biased algorithms, and incorrect training. Health care decision-makers, therefore, need to be able to critically appraise AI studies to detect these problems to be able to assess the certainty and relevance of the evidence they produce. Consequently, there is interest in the creation of new specific instruments or the adaptation of classic ones for the critical appraisal of AI studies [10,11]. The purpose of this paper was to undertake a scoping review to identify existing tools for critical appraisal of AI clinical studies and describe the concepts these tools address. We see this as the important first step toward being able to develop, evaluate, and recommend tools for future use.


### Methods



### Overview


This scoping review was designed and conducted according to the methodological framework of Levac et al [ 12] and the Joanna Briggs Institute (JBI [ 13]). We follow the JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 2 (page number not for citation purposes)

---

<!-- Page 3 -->

PRISMA-ScR (Preferred Reporting Items for Systematic reviews and Meta-Analyses extension for Scoping Reviews [14]) and PRISMA-S (PRISMA-Search) for reporting literature searches in systematic reviews [15]. We used the PCC framework for scoping reviews [ 13]. Definitions of each element are given below under the review question. The protocol was registered on the Open Science Framework on April 18, 2024 [ 16]. Amendments to the protocol are documented in this paper and in the protocol.


### PCC Definitions



### Population


Existing tools to assess AI clinical studies. We included any type of study design and any clinical objective: diagnostic, prognostic, prediction rules, or decision-making systems. We included both predictive and generative AI.


### Concepts


Studies describing tools for critical appraisal and associated constructs (completeness of reporting, validity of study, quality of study, risk of bias, and applicability), whether or not they had been formally evaluated. Modifications or adaptations of original tools were accepted. Studies focusing on a comprehensive approach to bias in AI and fairness, understood as the bioethical consequences of bias in AI clinical studies, were also included. Chatbot assessment studies, including primary research and systematic reviews, were included if they focused on clinical activities (diagnosis, prognosis, treatment, prevention, recommendations, or clinical decisions) and did not meet exclusion criteria ( Table 1). Table 1. Inclusion and exclusion criteria.


### Inclusion criteria Exclusion criteria


Any type of study, describing tools for critical appraisal and associated constructs with any design and any clinical objective: diagnostic, prognostic, prediction rules, or decision-making systems. Studies focused on clinicians and clinical centers and clinical activities both in and out of hospitals. Published protocols were accepted. Studies on animals, nonhuman studies (specimens), studies focused on engineering, development of models, algorithms, or analysis of their mathematical properties, as well as artificial intelligence (AI) studies aimed at increasing image resolution or anatomical amplification, virtual reality, or simulations. We included both predictive and generative AI. Letters to the editor and opinion papers. Editorials were excluded, except if they included guidelines for reporting or reading AI studies. Experimental studies were excluded. Studies focusing on a comprehensive approach to bias in AI and fairness, understood as the bioethical consequences of bias in AI clinical studies. —a Chatbot assessment studies, primary research, and systematic reviews focused on clinical activities (diagnosis, prognosis, treatment, prevention, recommendations, or clinical decisions). — For chatbot studies only, we accepted lists of questions, clinical scenarios, or vignettes used in initial chatbot performance assessments. We were flexible in these studies. — Classical reviews, systematic reviews, and congress abstracts describing or using AI critical appraisal tools were all included in the initial screening. Those that focused on AI biases or bias mitigation were included. The others were reviewed to identify any AI tools used. If they used AI tools, these tools were included in the review, but the systematic review itself was excluded. — aNot available.


### Context


We focused on clinicians and clinical centers, and clinical activities both in and out of hospitals. Other clinical research or paraclinical areas were not included.


### Review Question


Three questions are addressed in this review:


### Primary Question


What tools exist for critical appraisal of studies on AI in the clinical setting, and what constructs do they address (relevance of the question, completeness of reporting, validity of study, quality of study, risk of bias, and applicability)? After reflection and discussion within the group, we made an amendment to the protocol to change the specified focus on critical appraisal, since this encompassed all the associated constructs and was more suitable for the clinical setting (the quality of the study or risk of bias being more specific and more relevant for systematic reviews).


### Subquestions


We anticipated 2 additional questions that would provide a more comprehensive evidence map of AI critical appraisal tools. 1. Concepts: all the above-mentioned constructs need to be adapted for the AI context, as AI studies may have different biases compared with classical epidemiological studies. Therefore, we sought to identify papers JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 3 (page number not for citation purposes)

---

<!-- Page 4 -->

that focused on comprehensive reflections, catalogs, or glossaries of bias classification or bias mitigation in AI clinical studies. 2. Population: Because the upsurge in chatbot assessment studies in clinical research is so recent, we thought it was unlikely that we would find specific tools to assess their quality. Therefore, we looked at how the risk of bias is assessed in systematic reviews of these studies.


### Search Strategy


We searched the following electronic databases from inception to April 2024: MEDLINE, Embase, CINAHL, PsycINFO, and IEEE Advancing Technology for Humanity. Two scientific information specialists undertook the searches independently. Their results were compared, and the search was refined. The terms used were as follows: (“artificial intelligence” OR “machine learning” OR “deep learning” OR “large language model” OR “computer vision” OR “artificial intelligence Chatbot” OR “ChatGPT”) AND (“risk assessment” OR “Bias” OR “quality assessment” OR “statistical bias” OR “reproducibility” OR “internal validity” OR “external validity” OR “critical appraisal” OR “reporting guideline” OR “checklist” OR “toolkit” OR “tools”). No language limitations were used. We searched the following registries: PROSPERO [ 17], Open Science Framework [ 18], and the Research Registry [19]. We searched the EQUATOR Network [ 20] for reporting guidelines using the terms “artificial intelligence” OR “machine learning” OR “deep learning” AND “reporting guidelines.” We tracked citations from the systematic reviews of tools identified in the first phase of screening (snowballing). Finally, we incorporated some papers recommended by experts. We used Zotero (Sean Takats) as the main tool for managing references. A complete description of the process, including search dates, is available in Checklist 1 (checklist of PRISMA Searching). For chatbot assessment studies, we used a free-text–based strategy using synonyms and truncations, because these are not yet Medical Subject Headings (MeSH) terms, so controlled language could not be used.


### Source of Evidence Selection


All searches were merged into a file and exported to Rayyan for screening. Duplicate documents identified by Rayyan were reviewed by an information specialist, and duplicates were removed. First Phase (Screening by Title and Abstract) We divided the retrieved papers into three randomized samples. Three groups of two researchers rated their allotted samples independently and in a blinded way. Disagreements flagged by Rayyan were resolved by discussion and consensus within each group session first, and then in a general session among groups. Two facilitators, not involved in the initial ratings, took part in all discussions (both within and among groups) to resolve disagreements and ensure consistent criteria across groups. Second Phase (Full-Text Screening) The selected set of references was rated in Rayyan by 2 groups of researchers working independently. Inconsistencies (between and within groups) were identified and resolved by


### discussion and consensus in a common session with the help


of 2 facilitators. The exclusions during full-text screening and their reasons were recorded. The AI tools identified from systematic review papers were included in “Identification via Other methods” (citation searching from systematic review of AI studies). These studies, and those obtained from the EQUATOR Network library and experts and organizations, were cross-referenced with the studies remaining after full-text screening for duplicates.


### Data Extraction



### Main Question


We constructed and piloted a data template, informed by JBI [21], which included editorial data such as author, year, associated domains, main question, and associated constructs, as well as other features such as clinical use, practical conditions, object of the tool, methodological characteristics, number of items, and method for developing the tool. The first version of the template was tested by 2 researchers on a set of 10 included papers. The data template was refined, when necessary, in an iterative process. After modifications, the final version of the template was piloted on another set of 10 included papers. The final version of the template is available in Multimedia Appendix 1. The data were entered into Excel (Microsoft) independently by 2 researchers. Data inconsistencies were identified and resolved by discussion and consensus with a third reviewer.


### Subquestions


For bias and bias mitigation, the following data were extracted independently by 2 researchers: author date, title, bias classification, bias mitigation, and free comments. The consistency of data and qualitative details was discussed, and agreement was reached by consensus with a third rater. For chatbot assessment studies, a template was designed, piloted, and modified. The final version (refer to Multimedia Appendix 1 ) included author, year, topic, title, PICO (Population/Patient/Problem, Intervention, Comparison, and Outcome), risk-of-bias tools used, and open comments. Data extraction for chatbot studies used a hybrid approach, combining the active involvement of a researcher with a fully supervised ChatGPT–retrieval-augmented generation model. This strategy was adopted given the predictable heterogeneity of chatbot interventions, with the aim of enhancing the clarity and reproducibility of extracted data. ChatGPT-4o was used JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 4 (page number not for citation purposes)

---

<!-- Page 5 -->

to assist in drafting and refining the extraction tables, but all outputs were independently reviewed by 2 authors against the original papers. Discrepancies were reviewed and resolved through consensus. No sensitive data were exposed. To promote transparency and reproducibility, the exact prompts used in the retrieval-augmented generation process are shown in Multimedia Appendix 2.


### Results



### Search Result


We identified 4392 records from databases and registries. After eliminating 470 duplicates, 3922 records were screened by title and abstract, and 3803 were excluded. The remaining 119 underwent full-text screening, and 59 were excluded. The reasons for exclusion were as follows: 50 were systematic reviews, 7 studies met the exclusion criteria, and 2 did not meet the inclusion criteria. Full details are available in Multimedia Appendix 3 (exclusions after full-text screening). Of the 50 systematic reviews, 42 used specific AI tools to assess the quality of the studies, and the tools retrieved were incorporated into “records identified via other methods.” Twelve studies were identified in the EQUATOR Network library, and 4 additional studies were obtained from experts and organizations; therefore, there were 58 records identified via other methods. Forty-eight of these were already captured in the 60 included studies from the search of electronic databases, leaving 10 additional studies to be included. Thus, a total of 70 studies were included in this review (refer to Figure 1). Figure 1. PRISMA (Preferred Reporting Items for Systematic reviews and Meta-Analyses) 2020 flow diagram adapted for scoping reviews.


### Characteristics of Included Studies


Of the 70 retrieved studies, 46 focused on the main question of the review: tools for critical appraisal and related constructs. The general characteristics of these studies are shown in Table 1 and Table 2. Nine papers were relevant to our second question and focusing on AI bias classification or bias mitigation (refer to Table 3 ). We found 15 chatbot assessment studies (6 were primary research studies and 9 were systematic reviews). The main characteristics of both types are shown in Table 4 and Table 5, respectively. Table 2. Tools for critical appraisal and related constructs. Author, year Name of tool Clinical aim


### Clinical area or



### specialty



### No of



### items


Setting/


### context of use Construct Design


Luo et al, 2016 [22] Luo CA/ML/AIa Clinical and


### research use


56 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Partially collaborative


JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 5 (page number not for citation purposes)

---

<!-- Page 6 -->

Author, year Name of tool Clinical aim


### Clinical area or



### specialty



### No of



### items


Setting/


### context of use Construct Design


Lambin et al, 2017 [23] Radiomics Quality Score (RQS) Diagnosis/ progn/


### treatment


Radiology 36 Diagnosis/ prognosis/


### treatment



### Reporting Experts


Qiao, 2019 [24] Qiao Diagnosis Clinical and


### research use


20 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Experts


Liu et al, 2019 [25] Liu CA/ML/AI Clinical and


### research use


3 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Experts


Vollmer et al, 2019 [26] TREE CA/ML/AI Clinical and


### research use


20 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Partially collaborative


Cruz Rivera et al, 2020 [27] SPIRIT-AIb Treatment Clinical and


### research use


15 Diagnosis/ prognosis/


### treatment



### Reporting Comprehensive


Faes et al, 2020 [28] Faes Diagnosis/ Progn/Treat


### Clinical and



### research use


Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Experts


Hernandez-Boussard et al, 2020 [29] MINIMARc CA/ML/AI Clinical and


### research use



### 21 Social


(identifying or


### mitigating



### algorithmic


bias)


### Reporting Experts


Liu et al, 2020 [30] CONSORT-AId Treatment Clinical and


### research use


13 Diagnosis/ prognosis/


### treatment



### Reporting Comprehensive


Mongan et al, 2020 [31] CLAIMe Diagnosis Radiology 42 Diagnosis/ prognosis/


### treatment



### Reporting Partially collaborative


Norgeot et al, 2020 [32] MI-CLAIMf CA/ML/AI Clinical and


### research use



### 22 Social


(identifying or


### mitigating



### algorithmic


bias)


### Reporting Experts


Sengupta et al, 2020 [33] PRIMEg Diagnosis Radiology 28 Diagnosis/ prognosis/


### treatment



### Reporting Experts


Stevens et al, 2020 [34] Stevens CA/ML/AI Clinical and


### research use



### Social


(identifying or


### mitigating



### algorithmic


bias)


### Reporting Experts


Cabitza and Campagner, 2021 [35] IJMEDI checklist CA/ML/AI Clinical and


### research use



### 30 Preclinical and


clinical studies:


### Reporting Experts


El Naqua et al, 2021 [36] CLAMP CA/ML/AI Radiation


### oncology



### 26 Preclinical and


clinical studies:


### Reporting Experts


Kwong et al, 2021 [37] STREAM-UROh Prognosis Urology 26 Diagnosis/ prognosis/


### treatment



### Reporting Comprehensive


Meshaka et al, 2021 [38] CLAIM-Pediatrics Rx Diagnosis Radiology 42 Diagnosis/ prognosis/


### treatment



### Reporting Experts


Olczak et al, 2021 [39] CAIRi Diagnosis Traumatology 36 Diagnosis/ prognosis/


### treatment



### Reporting Experts


Schwendicke et al, 2021 [40] Schwendicke CA/ML/AI Oral health 31 Preclinical studies (ML)


### Reporting Comprehensive


Sounderajah et al, 2021 [41] QUADAS-AIj Diagnosis Clinical and


### research use


— Preclinical studies (ML)


### Risk of bias Experts


Sounderajah et al, 2021 [42] STARD-AIk Diagnosis Clinical and


### research use


— Diagnosis/ prognosis/


### treatment



### Reporting Comprehensive



### design


JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 6 (page number not for citation purposes)

---

<!-- Page 7 -->

Author, year Name of tool Clinical aim


### Clinical area or



### specialty



### No of



### items


Setting/


### context of use Construct Design


Vinny et al, 2021 [43] Vinny Diagnosis Radiology 14 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Experts


Collins et al, 2021 [44] PROBAST-AIl Prognosis Clinical and


### research use


— Diagnosis/ prognosis/


### treatment



### Risk of bias Comprehensive


Al-Zaiti et al, 2022 [45] ROBUST-MLm Diagnosis/ Progn/Treat


### Clinical and



### research use


30 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Comprehensive


Daneshjou et al, 2022 [46] CLEAR/DERMn Diagnosis Dermatology 25 Clinical use of diagnosis/ prognosis/


### treatment



### Reporting Comprehensive


Haller et al, 2022 [47] R-AI-DIOLOGY CA/ML/AI Radiology 15 Preclinical and


### clinical studies



### Critical



### appraisal



### Experts


Jha et al, 2022 [48] RELIANCEo (CLAIM) Diagnosis Radiology — Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Comprehensive



### design


Padula et al, 2022 [49] PALISADEp CA/ML/AI Clinical and


### research use



### 8 Social


(identifying or


### mitigating



### algorithmic


bias)


### Critical



### appraisal



### Experts


Van Smeden et al, 2022 [50] Van-Smeden Prognosis Cardiology 12 Diagnosis/ prognosis/


### treatment



### Reporting Experts


Vasey et al, 2022 [51] DECIDE AIq CA/ML/AI Clinical and


### research use



### 27 Clinical



### evaluation of



### decision support



### systems



### Reporting Comprehensive


Jones et al, 2022 [52] Jones Prognosis/


### diagnosis


Dermatology 19 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Comprehensive


Cabello, 2022 [53] CASPE-AIr CA/ML/AI Clinical and


### research use


10 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Experts


Cacciamani et al, 2023 [54] PRISMAs-AI Diagnosis/ Progn/Treat


### Clinical and



### research use


— Preclinical and


### clinical studies



### Reporting Comprehensive


Alberich et al, 2023 [55] MAIC-10t Diagnosis Radiology 10 Social (identifying or


### mitigating



### algorithmic


bias)


### Reporting Partially collaborative


Kocak et al, 2023 [56] CLEARu CA/ML/AI Clinical and


### research use



### 58 Preclinical


studies (ML)


### Reporting Comprehensive


Kwong et al, 2023 [57] APPRAISE-AI CA/ML/AI Clinical and


### research use



### 24 Preclinical and



### clinical studies



### Critical



### appraisal



### Comprehensive


Park et al, 2023 [58] Park Diagnosis Radiology 10 Diagnosis/ prognosis/


### treatment



### Reporting Experts


FDA, 2023 [59] FDAv CA/ML/AI Clinical and


### research use



### 10 Other Critical



### appraisal



### Experts


Collins et al, 2024 [60] TRIPOD-AIw Prognosis Clinical and


### research use


52 Diagnosis/ prognosis/


### treatment



### Reporting Comprehensive


Du Toit et al, 2023 [61] HUMANEx Prognosis/


### Diagnosis



### Clinical and



### research use



### 55 Clinical use of


diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Partially



### Collaborative


Cote and Lubowitz, 2024 [62] Cote CA/ML/AI Traumatology — Preclinical and


### clinical studies



### Reporting Experts


Kocak et al, 2024 [63] METRICSy CA/ML/AI Radiology 30 Social (identifying or


### mitigating



### Quality Comprehensive


JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 7 (page number not for citation purposes)

---

<!-- Page 8 -->

Author, year Name of tool Clinical aim


### Clinical area or



### specialty



### No of



### items


Setting/


### context of use Construct Design



### algorithmic


bias) Lekadir et al, 2024 [64] FUTURE-AIz CA/ML/AI Radiology 55 Preclinical studies (ML)


### Reporting Experts


Scott et al, 2024 [65] Scott CA/ML/AI Clinical and


### research use


10 Diagnosis/ prognosis/


### treatment



### Critical



### appraisal



### Experts


Vaira et al, 2024 [66] QUAMAIaa (ChatGPT; OpenAI)


### Chatbot study Clinical and



### research use


— Diagnosis/ prognosis/


### treatment



### Quality Comprehensive


CHART Collabor, 2024 [67] CHARTab (chatbots) Chatbot study Clinical and


### research use


— Preclinical and clinical studies:


### Reporting Partially collaborative


aAI: artificial intelligence. bSPIRIT-AI: Standard Protocol Items: Recommendations for Interventional Trials involving Artificial Intelligence. cMINIMAR: Minimum Information for Medical AI Reporting. dCONSORT-AI: Consolidated Standards of Reporting Trials extension for Artificial Intelligence. eCLAIM: Checklist for Artificial Intelligence in Medical Imaging. fMI-CLAIM: Minimum Information for Medical Artificial Intelligence Reporting. gPRIME: Proposed Requirements for Cardiovascular Imaging Related MI Evaluation. hSTREAM-URO: Standardized Reporting of Machine Learning Applications in Urology. iCAIR: Clinical Artificial Intelligence Research. jQUADAS-AI: Quality Assessment of Diagnostic Accuracy Studies for Artificial Intelligence. kSTARD-AI: Standards for Reporting of Diagnostic Accuracy Studies for Artificial Intelligence. lPROBAST-AI: Prediction model Risk Of Bias Assessment Tool for AI studies. mROBUST-ML: Ruling Out Bias Using Standard Tools in Machine Learning. nCLEARDERM: Checklist for Evaluation of Image-Based Artificial Intelligence (AI) Algorithm Reports in Dermatology. oRELAINCE (Recommendations for Evaluation of AI for Nuclear Medicine). pPALISADE: Purpose, Appropriateness, Limitations, Implementation, Sensitivity and Specificity, Algorithm characteristics, Data characteristics, and Explainability. qDECIDE AI: Developmental and Exploratory Clinical Investigations of Decision Support Systems Driven by Artificial Intelligence. rCASPE-AI: CRITICAL APPRAISAL SKILLS PROGRAM ESPAÑA-Artificial Intelligence. sPRISMA: Preferred Reporting Items for Systematic reviews and Meta-Analyses. tMAIC-10 (Must AI Criteria-10). uCLEAR: CheckList for EvaluAtion of Radiomics research vFDA: Food and Drug Administration. wTRIPOD-AI: Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis using Artificial Intelligence. xHUMANE: Harmonious Understanding of Machine Learning Analytics Network. yMETRICS: Methodological Radiomics Score. zFUTURE-AI: Fairness, Universality, Traceability, Usability, Robustness, and Explainability. aaQUAMAI: Quality Analysis of Medical Artificial Intelligence. abCHART: Chatbot Assessment Reporting Tool. Table 3. Bias classification and bias mitigation papers. Author Year Title Bias classification Bias mitigation Comments Brault and Saxena [68] 2021 For a critical


### appraisal of artificial



### intelligence in health


care: the problem of


### bias in mHealtha



### Describes different steps where bias



### can be introduced during data


collection, manipulation, or processing. No information about this topic Uses examples from


### contemporary use of



### mHealth apps


Feltcher et al [69] 2021 Addressing fairness, bias, and appropriate


### use of artificial



### intelligence and


MLb


### in global health


Systematic bias, sampling bias, and socioeconomic status bias.


### Solutions to mitigate biases in all



### stages of algorithm development


(sampling, regularization constraints, cost functions, and adversarial learning algorithms)


### Uses an example of



### creating a model for



### diagnosing lung disease in



### primary care



### Mehrabi et al


[70]


### 2022 A survey on bias and



### fairness in ML



### Bias from data to algorithm


(measurement bias, omitted variable bias, representation bias, aggregation bias, sampling bias, longitudinal data fallacy, and linking bias);


### Bias from algorithm to user


(algorithmic bias, user interaction bias, popularity bias, emergent bias,


### Provides a synthesis of fairness



### definitions and a fair classification



### with a causal reflection about


unfairness. In addition, it includes a


### comparison of different mitigation


algorithms.


### Includes datasets for


fairness research.

JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 8 (page number not for citation purposes)

---

<!-- Page 9 -->

Author Year Title Bias classification Bias mitigation Comments and evaluation bias); and bias from user to data (historical bias, population bias, and self-selection bias).


### Swartz et al


[71]


### 2022 Towards a standard



### for identifying and



### managing bias in



### artificial intelligence


Systemic, statistical, and human biases. Outlines 3 major challenges to mitigating bias: datasets, testing and evaluation, and human factors.


### Presents preliminary



### guidance to address bias



### Xu et al


[72]


### 2022 Algorithmic fairness



### in computational



### medicine


Computational bias (selection bias, attrition bias, publication bias, measurement bias, and algorithm bias).


### Mitigation at preprocessing


(demonstration and reweighting), internal processing (debiasing and adversarial learning), and postprocessing (matched odds and calibrated matched odds)


### Summarizes available



### software libraries and tools



### for bias assessment and



### mitigation


Saint James Aquino [73] 2023 Making decisions:


### bias in artificial



### intelligence and


data-driven


### diagnostic tools


Algorithmic bias No information about this topic —c Park and Hu [74] 2023 Bias in artificial


### intelligence


Bias in data generation (data


### collection or determination of



### results), bias in model training,


testing, and validation (model


### selection or treatment of missing


values), and bias in model


### interpretation and application


(acceptance or health literacy). Preprocessing (reweighting), internal processing (reducing


### influence of a variable in the


learning process), and postprocessing (adjusting the


### results in a post hoc manner). Also,



### discuss nonalgorithmic bias



### mitigation such as patient



### demographic distribution between


training data and target population.


### Includes a figure with the



### stages of artificial



### intelligence application



### development and


associated biases. Perez-Downes et al [75] 2024 Mitigating bias in


### clinical ML models


Algorithmic bias Mitigation across domains: inclusivity (ensuring women and racial/ethnic minority groups are


### adequately represented in training


datasets), specificity (ensuring that


### appropriate and specific training



### targets are selected when


developing models), transparency (ensuring standard reporting to


### include information regarding


training data, model annotation, and interpretability), validation (conducting rigorous testing/ auditing), validation studies (internal and external), and clinical


### trials as appropriate before



### deploying MLb models for use in


clinical care.


### Includes a figure



### illustrating a framework


for mitigating bias,


### a figure with ethical



### challenges in ML for



### clinical research and


practice, and examples of


### current applications of ML


in clinical medicine. Flores et al [76] 2024 Addressing bias in


### artificial intelligence



### for public health



### surveillance



### Algorithmic bias resulting from data


collection, labeling, and modeling of natural language processing (NLP)


### The implementation of open


collaboration, auditing processes, and the development of guidelines. — amHealth: mobile health. bML: machine learning. cNot available. Table 4. Chatbot assessment studies (primary research). Author Year Topic Population Intervention


### Gold standard


/ Comparison Outcome Type of chatbots Reporting


### Yeo et al


[77]


### 2023 Assessment of


ChatGPT’s


### accuracy and



### consistency in



### answering



### questions



### Set of



### questions



### related to



### cirrhosis and



### hepatocellular



### carcinoma


(HCC).


### ChatGPT



### responses



### Compared to


medical experts’


### responses and


guidelines. Accuracy, consistency.


### ChatGPT showed



### good performance



### but lacked



### specificity in



### regional


recommendations. LLMa (GPT-3.5–


### based chatbot trained


until 2021).


### Addressed


hallucinations, reproducibility issues,


### and lack of localized


recommendations.

JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 9 (page number not for citation purposes)

---

<!-- Page 10 -->

Author Year Topic Population Intervention


### Gold standard


/ Comparison Outcome Type of chatbots Reporting


### Johnson


et al [78]


### 2023 Evaluation of



### ChatGPT in



### answering clinical



### questions



### generated by



### clinician


specialists.


### A set of



### clinical



### questions



### generated by


specialists.


### ChatGPT



### generated



### answers for



### various medical


difficulties. Expert-established


### benchmarks and


clinical standards.


### Accuracy and



### completeness



### High accuracy for


easy/moderate. LLM (GPT-3.5–


### based chatbot trained


until 2021).


### Addressed risks of


authoritative-looking errors and ethical/


### privacy concerns in


AIb medical tools.


### Goh et al


[79]


### 2023 Evaluation of


ChatGPT (GPT-4)


### in clinical


decision-making


### for chest pain


cases.


### Fifty clinicians



### were



### randomized to



### 2 different



### video clinical


vignettes. GPT-4 responses


### reviewed after



### initial physician


answers; open


### interactions


allowed. Pre-LLM vs postLLM responses


### were evaluated



### against clinical


guidelines. Accuracy and bias.


### Improvement


(18%) in decision


### accuracy without


increasing race/ gender bias. LLM (GPT-4) for


### recommendations and


guideline discussions.


### Discussed


hallucinations, transparency, and the need for health care– specific interfaces.


### Hanna et


al [80]


### 2023 Comparison of


Bing AI’s modes (Creative, Balanced, and Precise) for


### surgical



### nephrolithiasis


questions. Set of 20


### questions on



### AUAc surgical



### stone


management.


### Three Bing AI


modes: Creative, Balanced, and Precise.


### Responses were



### evaluated



### according to


AUA guidelines.


### Evaluation using



### the Brief


DISCERN score. Quality, empathy,


### and adherence to


guidelines.


### Creative mode



### showed the highest



### appropriateness


(85%). LLM (Bing AI with Creative, Balanced, and Precise modes). Noted 15%


### inappropriate


response rate;


### emphasized need for



### caution and further


studies.


### Zakka et


al [81]


### 2024 Evaluation of



### retrievalaugmented



### language models


(Almanac);


### Almanac vs other


LLMs.


### Clinical



### questions



### included in


ClinicalQAd (a


### benchmark of


open-ended


### clinical


questions).


### Almanac used


retrieval-based


### information for



### the accuracy of


clinical answers.


### Compared with


ChatGPT-4o, Bing, and Bard.


### Accurate clinical


answers. Almanac


### performed better in


factuality (91%), completeness, and


### adversarial safety


(100%). Retrieval-augmented


### LLMs integrating



### databases such as


PubMed, UpToDate,


### and BMJ Best


Practice.


### Mentioned



### hallucination risks



### and emphasized



### rigorous testing



### before clinical


implementation.


### Huo et al


[82]


### 2024 Analysis of LLMbased chatbots


(ChatGPT, Bing, Bard, and Claude 2) in colorectal cancer. Set of 9


### clinical



### scenarios of



### colorectal



### cancer and


screening.


### Chatbots



### provided



### recommendations


for screening,


### both for



### clinicians and lay


patients.


### Guidelines from


USPSTF, CCS, USMSTF, and ACS; comparison between chatbots.


### Accuracy and



### consistency across


chatbots; ChatGPT was most accurate. LLMs, including ChatGPT, Bing, Bard, and Claude 2.


### Highlighted data



### quality variability and



### noted inconsistencies



### in patient vs clinician


guidance. aLLM: large language model. bAI: artificial intelligence. cAUA: American Urological Association. dClinical QA: clinical question answering. Table 5. Systematic reviews of chatbot assessment studies. Author Year Topic Studies included Intervention Comparison


### Risk of bias



### tool Chatbot type Reporting



### Geoghegan et


al [83]


### 2021 Focuses on



### postintervention


follow-up in adults and adolescents. 10 studies: (3 RCTa, 6 cohort studies),


### 5492 participants


(range 9‐4737)


### Chatbots are not



### trained in


psychology, but


### are designed for



### symptom



### monitoring and



### providing


support. Phone calls,


### standard



### postoperative


care.


### Cochrane


RoB-2b, ROBINS-Ic, and NIHd cohorts.


### Risks due to lack



### of blinding and


heterogeneity. Text- and voicebased; rule-based and mixed dialog;


### integrated with



### electronic medical



### records and


mobile apps. Used PRISMAe.


### Recommends



### standardizing



### outcomes and



### implementation


strategies. Oh et al [84] 2021 Focuses on weight


### loss and a healthy



### diet in adults and


adolescents. 9 studies (4 RCT, 5 quasi-experimental),


### 891 participants


(range 19-274)


### Chatbots trained



### in social



### persuasion and



### emotional


connection. Usual care,


### alternative


controls.


### NIH for



### interventions and


NIH prepost.


### Biases due to



### small sample



### sizes and lack of



### longitudinal


analysis. Constrained (rulebased) and


### unconstrained


chatbots (free input); integrated with graphics, images, and voice for interaction.


### PRISMA suggests



### robust theoretical



### evaluation and


consistent metrics.


### Ogilvie et al


[85]


### 2022 Focuses on



### psychological



### support for people



### with substance use


disorders. 6 studies (1 RCT, 5 qualitative or mixed), 3‐180 participants


### Chatbots trained


in psychology,


### designed for



### CBTf and



### motivational


interviewing.


### No comparator



### and standard


care in RCT. MMATg. Biases


### due to small



### sample sizes and



### lack of active


controls. Text-based (NLPh) and big


### data for analyzing



### consumption


patterns;


### integrated into


Use PRISMA.


### Identifies the need



### for rigorous



### validation and


ethical design.

JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 10 (page number not for citation purposes)

---

<!-- Page 11 -->

Author Year Topic Studies included Intervention Comparison


### Risk of bias



### tool Chatbot type Reporting



### apps and social


networks.


### Aggarwal et


al [86]


### 2023 Focuses on



### behavioral changes



### in smoking


cessation, diet, and


### adherence in adults


and adolescents. 15 studies (4 RCT, 9 pre-post), 108,360 participants (range 20‐99217)


### Chatbots trained



### in behavioral



### strategies such as



### CBT and



### motivational


interviewing.


### Standard care



### and untreated


groups. NIH tool.


### Moderate to high



### biases due to



### unvalidated


measures. NLP- and MLbasedi chatbots


### integrated into


apps, messaging platforms, and social robots.


### Identifies lack of



### standardization in



### metrics and


outcomes. Use


### PRISMA and


CONSORT-AIj.


### Webster et al


[87]


### 2023 Focuses on genetic



### counseling for



### hereditary cancer


in adults.


### 7 observational


studies, >50,000 interactions


### Chatbots are not



### trained in


psychology, but


### are designed to



### collect family



### histories and



### provide


education. No comparator JBIk crosssectional. Biases


### due to a lack of



### demographic



### description and


confounders. Text-based with NLP; integrated into apps, mobile tools, and


### electronic medical


records.


### Suggests



### improving study



### quality and new


controlled studies; use PRISMA.


### Bendotti et al


[88]


### 2023 Focuses on



### smoking cessation


in adult smokers. 5 RCT, 58,796 participants (84‐57214)


### Chatbots trained



### in psychology



### and behavioral


strategies (CBT).


### Apps without


chatbots, standard care. Cochrane RoB-2.


### Risks due to



### missing data and



### methodological


deviations. Mixed chatbots: rule-based and NLP, integrated into apps, social networks, and digital platforms. USE PRISMA.


### Proposes


CONSORT-AIj to


### improve



### consistency in


reporting.


### Singh et al


[89]


### 2023 Focuses on



### behavioral changes



### in physical


activity, diet, and


### sleep in adults and


adolescents. 19 studies (11 RCT, 5 prepost, 2 nonrandomized),


### 3567 participants


(25-958)


### Chatbots trained



### in behavioral


change theories.


### Standard care



### and alternative


groups. EPHPPl: 14 weak studies, 4 moderate, and 1 strong. Text, AIm, voicebased chatbots


### with graphics and


avatars.


### PRISMA



### recommends more



### rigorous designs


and evaluations. Noh et al [90] 2023 Focuses on weight


### management in



### adults with obesity


and overweight. 8 studies (3 RCT, 5 prepost), 712 participants (23-220)


### Chatbots trained



### in psychology


and


### personalization


(CBT and individual goalsetting).


### Alternative


tutorials. Cochrane RoB-2


### and CASPn


checklist. Bias in


### randomization



### and selective


reporting. Text-based (NLP and ML), one multimodal (text + voice), and big


### data for


population-level adjustments. Use PRISMA.


### Highlights the



### need for longer


follow-ups and


### larger sample


sizes. Kim [91] 2024 Focuses on mental, reproductive, and


### eating disorder


health in women. 10 (7 RCT, 3 prepost), 21,537 participants (15‐ 19,643)


### Chatbots trained



### in psychology



### are used for


education, prevention, and


### psychological


skill-building.


### Waitlists and


standard care.


### Cochrane


ROB-2. Biases in design, sample size, and


### intervention


deviations. Text-based with NLP and ML;


### integrated into



### apps and clinical


environments.


### Suggests metric



### standardization


and methodological rigor. PRISMA. aRCT: randomized controlled trial. bRoB-2: Cochrane Risk of Bias 2 tool. cROBINS-I: Risk Of Bias In Non-randomized Studies of Interventions. dNIH: National Institutes of Health. ePRISMA: Preferred Reporting Items for Systematic reviews and Meta-Analyses. fCBT: cognitive behavioral therapy. gMMAT: Mixed Methods Appraisal Tool. hNLP: natural language processing. iML: machine learning. jCONSORT-AI: Consolidated Standards of Reporting Trials extension for Artificial Intelligence. kJBI: Joanna Briggs Institute. lEPHPP: Effective Public Health Practice Project. mAI: artificial intelligence. nCASP: Critical Appraisal Skills Programme. The data obtained and used in this scoping review have been submitted earlier [92].


### Tools for Critical Appraisal and



### Associated Constructs


Of the 46 identified tools ( Table 2 ), 26 were guides for reporting AI studies, 16 were critical appraisal tools, 2 were tools for the assessment of study quality, and 2 were protocols for tools assessing risk of bias (refer to ). Most of these tools (44) focused on classical predictive AI. Only 2 were oriented toward chatbot assessment studies: one, Quality Analysis of Medical Artificial Intelligence (QAMAI [ 66]), was designed to assess the quality of AI chatbots, and the other was a protocol for reporting this type of study [67]. With respect to the type of publication, most of these tools (41) were original. In 5 cases, the published tool was associated with a systematic review—in some cases developed to create the tool [ 54], and in others related to the JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 11 (page number not for citation purposes)

---

<!-- Page 12 -->

assessment of included studies [ 24,52]. In other cases, it was part of a classic review in a journal [ 61] or in a book chapter [53]. Regarding clinical setting or specialty, 26 tools were designed for general clinical purposes. Eleven tools were developed for medical imaging or radiology and focused on image quality or diagnosis. Dermatology and traumatology had 2 tools each, and cardiology, radiation oncology, urology, oral health, and otorhinolaryngology-head and neck surgery had one tool each. Figures 2 and 3 show the important historical aggregation of reporting and critical appraisal tools, particularly in 2021 and 2022, with a renewed increase in 2023 and 2024. Figure 2. Constructs and year of publication as artificial intelligence (AI) tools. Figure 3. Constructs, year of publication, and name of tools. Reporting tools are predominant, which is unsurprising, as they are a prerequisite to assess other dimensions and represent the first step to reach consistency. These reporting tools are for different designs: randomized controlled trial publications and protocols (CONSORT-AI, Consolidated Standards of Reporting Trials extension for Artificial Intelligence and SPIRIT, Standard Protocol Items: Recommendations for Interventional Trials), respectively, diagnostic accuracy studies (STARD-AI, Standards for Reporting of Diagnostic Accuracy Studies for AI), and Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis using AI (TRIPOD-AI). Other tools JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 12 (page number not for citation purposes)

---

<!-- Page 13 -->

focused on medical images or other specialties (Checklist for Artificial Intelligence in Medical Imaging, CLAIM; Minimum Information for Medical AI Reporting, MINIMAR; Proposed Requirements for Cardiovascular Imaging Related MI Evaluation, PRIME; Standardized Reporting of ML Applications in Urology, STREAM-URO; Clinical Artificial Intelligence Research, CAIR, etc) and the PRISMA-AI protocol focused on the systematic review of AI studies (refer to acronyms in Table 6). Table 6. Critical appraisal tools: name, acronym, and meaning or explanation. Author, year Name or acronym Development, explanation, or meaning Luo et al, 2016 [22] Luo Guidelines for developing and reporting machine learning (ML) predictive models. Lambin et al, 2017 [23] Radiomics Quality Score (RQS) Radiomics quality score. Qiao, 2019 [24] Qiao Checklist for studies of ML. Liu et al, 2019 [25] Liu Checklist for studies of ML. Vollmer et al, 2019 [26] TREE ML: 20 critical questions on transparency, replicability, ethics, and effectiveness. Cruz Rivera et al, 2020 [27] SPIRIT-AI The Standard Protocol Items: Recommendations for Interventional Trials involving Artificial Intelligence. Faes et al, 2020 [28] Faes Critical appraisal of ML studies. Hernandez-Boussard et al, 2020 [29] MINIMAR MINimum Information for Medical AI Reporting: developing reporting standards for AI in health care. Liu et al, 2020 [30] CONSORT-AI Consolidated Standards of Reporting Trials extension for AI. Mongan et al, 2020 [31] CLAIM Checklist for AI in Medical Imaging. Norgeot et al, 2020 [32] MI-CLAIM Minimum Information about Clinical AI Modeling: the MI-CLAIM checklist. Sengupta et al, 2020 [33] PRIME Proposed Requirements for Cardiovascular Imaging-Related ML Evaluation. Stevens et al, 2020 [34] Stevens Recommendations for reporting ML analyses in clinical research. Cabitza and Campagner, 2021 [35] IJMEDI checklist International Journal of Medical Informatics checklist for studies of ML. El Naqua et al 2021 [36] CLAMP Checklist for AI in medical physics. Kwong et al, 2021 [37] STREAM-URO The Standardized Reporting of ML Applications in Urology framework. Meshaka et al, 2021 [38] CLAIM-Pediatricsa Rx AI research reporting guidelines relevant to the pediatric radiologist (CLAIM adaptation). Olczak et al, 2021 [39] CAIR Clinical AI Research checklist. Schwendicke et al, 2021 [40] Schwendicke AI in dental research: checklist. Sounderajah et al, 2021 [41] QUADAS-AI Quality Assessment of Diagnostic Accuracy Studies for Artificial Intelligence. Sounderajah et al, 2021 [42] STARD-AI Standards for Reporting of Diagnostic Accuracy Studies for AI. Vinny et al, 2021 [43] Vinny Critical appraisal of ML. Collins et al, 2021 [44] PROBAST-AI Prediction model Risk Of Bias Assessment Tool for AI studies. Al-Zaiti et al, 2022 [45] ROBUST-ML Ruling Out Bias Using Standard Tools in ML. Daneshjou et al, 2022 [46] CLEAR/DERM Checklist for Evaluation of Image-Based AI Algorithm Reports in Dermatology. Haller et al, 2022 [47] R-AI-DIOLOGY Checklist for evaluation of AI tools in clinical neuroradiology. Jha et al, 2022 [48] RELAINCE Recommendations for Evaluation of AI for Nuclear Medicine. Padula et al, 2022 [49] PALISADE ML in Health Economics and Outcomes Research: Purpose, Appropriateness, Limitations, Implementation, Sensitivity, Algorithm characteristics, Data characteristics, and Explainability. Van Smeden et al, 2022 [50] Van-Smeden Critical appraisal of AI-based prediction models for cardiovascular disease. Vasey et al, 2022 [51] DECIDE-AI Reporting guideline for early-stage clinical evaluation of decision support systems driven by AI. Jones et al, 2022 [52] Jones Checklist for evaluation of AI and ML for triage or detection of possible skin cancers. Cabello, 2022 [53] CASPE-AI Critical Appraisal of Studies using Predictive Evidence-AI. Cacciamani et al, 2023 [54] PRISMA-AI Preferred Reporting Items for Systematic reviews and Meta-Analyses extension for AI. Alberich et al 2023 [55] MAIC-10 Must AI Criteria‐10: quality checklist for publications using AI and medical images. Kocak et al, 2023 [56] CLEAR CheckList for Evaluation of Radiomics research. Kwong et al, 2023 [57] APPRAISE-AI Tool for quantitative evaluation of AI studies for clinical decision support. Park et al, 2023 [58] Park Critical appraisal: 10 key items for radiologists to check when reading publications of clinical research on AI. FDA, 2023 [59] FDA Ten guiding principles for developing good ML practices. Collins GS, 2024 [60] TRIPOD-AI Transparent Reporting of a Multivariable Prediction Model for Individual Prognosis Or Diagnosis using regression or ML methods. Du Toit et al, 2023 [61] HUMANE ML Analytics Network survey questionnaire for hypertension studies

JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 13 (page number not for citation purposes)

---

<!-- Page 14 -->

Author, year Name or acronym Development, explanation, or meaning Cote and Lubowitz, 2024 [62] Cote Recommended requirements and essential elements for proper reporting of the use of AI and ML tools. Kocak et al, 2024 [63] METRICS METhodological RadiomICs Score. Lekadir et al, 2024 [64] FUTURE-AI Guiding principles and consensus recommendations for trustworthy AI. Scott et al, 2024 [65] Scott Checklist for assessing suitability of ML applications. Vaira et al, 2024 [66] QUAMAI (ChatGPT) Validation of the Quality Analysis of Medical AI (QAMAI) tool. CHART Collabor, 2024 [67] CHART (Chatbots) Protocol for the development of the Chatbot Assessment Reporting Tool (CHART) for clinical advice. aCLAIM: Checklist for Artificial Intelligence in Medical Imaging. The number of tools for critical appraisal has significantly increased since 2022. They include aspects of the relevance of clinical questions and the clinical context of the technology, but also the necessary reflections about how to apply the


### results to the clinical setting or clinical decisions. Most of


these papers have a teaching purpose (explicit or implicit) and often include comprehensive reviews (systematic or classical) of AI techniques with glossaries or taxonomic suggestions. Only two tools are focused on the risk of bias. Both focus on predictive AI (Quality Assessment of Diagnostic Test Accuracy Studies for Artificial Intelligence, QUADAS-AI) and Prediction Model Risk Of Bias Assessment Tool for AI studies, (PROBAST-AI), and both are AI extensions of classical tools for diagnosis accuracy studies and prognosis studies, respectively, and, at the time of writing, are not yet available (they are under construction or exist as protocols). Regarding the quality study, we found 2 instruments: Methodological Radiomics Score (METRICS), which is a recent tool designed to assess the quality of radiomic studies, and the above-mentioned QAMAI, which aims to assess the quality of health information offered by AI chatbots trained in otorhinolaryngology. This latter is inspired by mDISCERN, which is a well-validated and widely used tool for assessing the quality of health information from websites [93]. With respect to the methods used to develop the tools (Figure 4 ), a comprehensive strategy including a systematic review of the literature and a formal Delphi process was used in 15 cases. In 6 tools, the method was only partially described, and in 23, there was no sufficient description of the methods used, so we assume that they were developed by experts. There were, on average, 21 items for critical appraisal tools, 30 for study quality tools, and 29 for reporting guides. There was no information about the above-mentioned protocols for risk of bias. Figure 4. Design style for each type of constructs.


### Bias and Bias Mitigation


Nine papers addressed the issue of bias or bias mitigation in AI studies. Three of them focused specifically on bias classification: in 2 cases in an exhaustive manner [ 68,69] and in another case from a more general view [73]. Three of the obtained papers are oriented to bias and mitigation from a specific clinical or technological perspective: in 1 case only for ML [ 75], and in the 2 remaining cases from a nephrology [74] or public health perspective [76]. JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 14 (page number not for citation purposes)

---

<!-- Page 15 -->

We also found 3 very relevant papers: one [ 70] is a comprehensive classic review focused on bias classification and explanation, including how to design strategies for bias mitigation. Another [ 71] is an official publication from the US National Institute of Standards and Technology, which addresses the definition of standards in bias taxonomy and classification of their categories and suggests a guide to management and mitigation of bias in the AI context. The last one [ 72] is a systematic review of computational bias, with a precise description of fairness metrics and a synthesis of strategies for bias mitigation. In addition, the review provides a catalog of software tools and libraries for helping developers and users to explore the issue of fairness and bias in AI. In addition, many of the retrieved papers classified in our scoping review as critical appraisal tools also included bias classification, bias mitigation, or glossaries of clinical AI terms [24,25,43,45,47,52].


### Chatbot Assessment Studies


We identified 15 studies related to chatbot assessment studies. Six of them are primary research studies of chatbot assessments ( Table 4 ), and 9 are systematic reviews in which chatbots are compared with other interventions ( Table 5 ). In 5 of the primary studies, a nonclinical study population consisting of sets of questions, scenarios, vignettes, or a bank of standard questions was used [ 77,78,80-82]. In the other primary study [ 79], the study population was a group of clinicians randomly allocated to view 1 of 2 videos with clinical scenarios, and the clinicians’ answers were evaluated before and after a chatbot interaction (ChatGPT). With respect to the study design, in 3 cases, the objective was to assess chatbot performance [ 77,78,80], in 2 cases, the aim was to compare performance between different chatbots [ 81,82], and in the above-mentioned study involving clinicians, the aim was the exploration of changes in clinical answers after chatbot interaction in a before-and-after scheme [79]. All 6 studies assessed modern chatbots (generative chatbots), and all of them mentioned challenges in this area in the discussion (eg, inconsistency in answers, low transparency, “hallucinations” [when AI models produce incorrect or misleading results], and rates of inappropriate responses). All agreed on the need for specific health care–trained interfaces. We found 9 systematic reviews ( Table 5 ). Two were published in 2021, so the chatbots used were not LLM chatbots (ie, older chatbots) [ 83,84], and the other 7 included modern LLM (generative chatbots) with several study designs: Two included only randomized controlled trials [ 88, 91], 5 included randomized or quasi-experimental studies, or both [ 83,84,86,89,90], and 1 included qualitative/mixedmethods studies [ 85]. The last one was a systematic review of observational studies focused on counseling for hereditary cancer in selected at-risk adults [ 87]. The tools used to assess study quality depended on the designs included in the systematic review, so different classic tools were used: Cochrane Risk of Bias 2 (Cochrane Collaboration) in 4 cases [83,87,90,91], NIH tools for experimental and observational designs in 2 cases [ 86,94], JBI–cross-sectional tool for observational studies [ 87], and other tools for other pre-post and qualitative designs. The questions for these reviews are provided in Table 5. Most concerned counseling is associated with treatment; two were oriented toward weight loss management, different addictions, and reproductive health counseling. In 5 cases, the intervention was a chatbot trained in psychology (sometimes cognitive behavioral therapy) compared with standard care. Finally, regarding the study report, most of the included trials used the CONSORT classic guideline, although CONSORTAI was published in 2020. However, CONSORT-AI was mentioned in two systematic reviews [ 86,88]. For systematic review reporting, all included studies used PRISMA classic, which is reasonable because PRISMA-AI was published in 2023.


### Discussion



### Principal Findings


We conducted a comprehensive scoping review and identified 70 papers corresponding to the 3 proposed questions: tools for critical appraisal, bias and bias mitigation, and chatbot assessment studies. Although critical appraisal tools were the main objective of this review, AI types of bias were also included because validity (or absence of bias) is an important component of critical appraisal. Chatbot studies were included because they represent an important, recent, and disruptive technology. The three areas together map the current landscape of evidence in the critical appraisal of clinical AI studies. We selected critical appraisal as the main domain for this review because it is a wider and more inclusive concept than risk of bias, quality, or reporting, and it is more related to clinical practice. This decision implied a change in the published protocol and was adopted after discussion. Reporting guides are essential for authors in writing their studies and for editors in maintaining consistency across publications. In fact, they are a prerequisite for adequate reading. Critical appraisal tools are more focused on making judgments about the validity and applicability of the evidence, and they usually have a diffusion or teaching purpose. A paper can be perfectly reported; it may even be valid, yet be of no use in a clinical setting. Finally, risk of bias and quality are very precise concepts, and their tools are complex and designed as far as possible to avoid inconsistencies, so they are more suitable tools for research syntheses. Nevertheless, reporting, critical appraisal, risk of bias, and quality form a cluster of closely related constructs with overlapping areas.


### Comparison With Previous Work


Adequate reporting varies according to the structure or the type of study we are addressing, and is not only an editorial requirement but also part of study quality. Obviously, good reporting is a precondition to assess study quality, but there is also empirical evidence that some reporting flaws (or nonreporting) are associated with bias in the effect estimation JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 15 (page number not for citation purposes)

---

<!-- Page 16 -->

[94,95]. Therefore, exploring the reporting is essential to judge the validity of any study, as it facilitates study replication, risk of bias or quality assessments, interpretation of the results, and judgment of the value and applicability of the results in real clinical settings for individualized or collective decisions. It is also necessary to include and assess studies in systematic reviews and to evaluate the systematic review itself. Thus, it is part of the critical appraisal process [9,96,97]. This overlap between reporting and critical appraisal has been a source of inconsistencies between raters when classifying papers in this scoping review. Iterative discussions were necessary to reach an agreement. The most important criterion we used to classify the papers within the critical appraisal category was the relevance of the question in the clinical context and a clear intent to help in applicability. Quality of study and risk of bias have been used interchangeably, but quality is a descriptive approach to methodological characteristics that may have a possible influence on the effect estimation (called safeguards), whereas risk of bias is an empirical judgment (guided by methodological signaling and criteria) about a possible bias in a particular effect estimation. This new construct of risk of bias is expressed as low, high, or moderate. Currently, the risk of bias is more commonly used than quality [98].


### Strengths and Limitations


With respect to evidence search, the strategy and the sources are sensitive enough to identify the existing tools for critical appraisal and related constructs. Only 10 papers escaped our formal search strategy and were retrieved by other methods. In addition, we carried out a special effort to search for AI tools in systematic reviews of AI studies during the full-text screening phase. Therefore, we believe that this study is sensitive in capturing the evidence about AI critical appraisal tools. As for the selection of sources of evidence for AI tools and data charting (with their implicit value judgment in classifying tools), the iterative process of consensus is a consistent strategy. For bias in AI and bias mitigation, the search strategy was able to identify the main papers about bias classification and mitigation, although it was not specifically designed for this purpose. We are aware of the enormous number of existing publications on each specific bias. However, the retrieved papers give us an adequate representation of them, which will allow us to make forward and backward “snowballing” to collect the relevant evidence for future concept analysis studies. Clearly, chatbot assessment studies constitute a special group in this review, which is full of difficulties. First, they are not a MeSH term yet, so controlled language cannot be used. We have used a reasonable strategy based on free text, synonyms, and truncations, but it may be improved in future updates with the appropriate MeSH term and by using the search strategy of new systematic reviews about chatbots and the use of semantic search technologies. To balance this, we decided to have flexible inclusion criteria. Second, chatbot assessment studies are heterogeneous and inconsistent in the design, analysis, and reporting, so we used ChatGPT-4o for data extraction; however, all outputs were independently reviewed by 2 authors against the original papers, and no major corrections to the extracted information were required. Third, the study populations are variable and are based on preclinical scenarios, vignettes, or a set of questions that lie at the frontier of real clinical practice. On the other hand, the aggregation of systematic reviews on chatbots is not exhaustive but may be considered a detailed and up-to-date list of this type of study, their main characteristics, and the tools used for reporting the individual studies and the reviews, and for assessing the risk of bias. In this sense, a recent review shows results consistent with our study [99]. There are some limitations to this scoping review. The search strategy followed a general approach for all the questions of the study, but was primarily guided by the main question and was not specifically designed for bias and bias mitigation or chatbot assessment. On the other hand, the absence of MeSH for chatbot studies and the heterogeneity of objectives, questions, designs, devices, and analyses make it very difficult to search for this type of study. In addition, the methods used to organize the data extraction have a potential limitation due to the novelty of applying LLMs in evidence synthesis, as formal standards for their integration are still under development. Finally, this field is evolving very quickly, so many of the conclusions about the existing evidence have a limited period of validity.


### Implications for Research


There is a vast array of tools available, with 2 clear aggregations in the areas of reporting guides and critical appraisal tools. Thus, the newly arising question is: What is the best tool for a particular setting or specific purpose? At the same time, there are some gaps in knowledge identified in this scoping review. These aggregations and the existing gaps have implications for research and for clinical practice. Reporting guides have been recently synthesized in a systematic review [100] that also includes tools for basic and laboratory research, and whose search ended in 2022. This topic should be harmonized, and the review should probably be either updated or reformulated from a clinical standpoint. Similarly, critical appraisal tools are enormously varied and full of different nuances and approaches, so selecting one of them can be very challenging. We believe that the topic deserves a qualitative synthesis to clarify the key elements for choosing. New risk of bias tools for AI in prognosis and diagnosis (QUADAS-AI and PROBAST-AI), as well as a PRISMA-AI extension for systematic reviews, are expected, as well as the Chatbot Assessment Reporting Tool (CHART), for reporting chatbot assessment studies. The AI extension of other classic tools, such as Cochrane Risk of Bias and ROBINS, among others, should be considered. JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 16 (page number not for citation purposes)

---

<!-- Page 17 -->

Finally, the development of standards for the design, reporting, and assessment of chatbot assessment studies and chatbot health advisory studies is a clear gap in our toolbox and needs to be addressed.


### Implications for Clinical Practice


In the realm of clinical practice, it is important to clarify the appropriate selection of adequate tools for critical appraisal, and it is essential to develop teaching strategies for the dissemination of skills for the critical appraisal of AI studies, including knowledge about the types of bias to be tackled [101].


### Conclusion


“We can only see a small distance ahead, but we can see plenty that needs to be done” [102].


### Acknowledgments


This project was designed and developed as one of the first steps toward integrating AI education in clinical settings. A hybrid approach was used for data extraction for chatbot studies, combining the active involvement of a researcher with a fully supervised ChatGPT-RAG model. However, AI was not used to write or compose this manuscript. Authors’ Contributions AJB was responsible for the writing and editing of the paper. EAZ designed and undertook the search and participated in writing the paper. JBC designed the study, participated in the screening, data charting, and the consensus process, designed the analysis, and contributed to writing and editing the paper. IUB participated in screening, data charting, and the consensus process. JIEK participated in screening and the consensus process. JIPZ participated in screening and the consensus process. LRR approved the protocol and participated in screening, data charting, the consensus process, and writing the paper. MMF contributed to the design and participated in screening, data charting, writing, and editing the paper. MUC designed and undertook the search and participated in writing the paper. MTI participated in the screening. MTGS participated in screening, data charting, and the consensus process, and participated in the analysis and editing of the paper. VRG participated in designing the protocol, screening, data charting, and the consensus process, and participated in the analysis and editing of the paper.


### Conflicts of Interest


None declared. Multimedia Appendix 1 Data extraction template. [DOCX File (Microsoft Word File), 25 KB-Multimedia Appendix 1] Multimedia Appendix 2 GPT–Retrieval Augmented Generation (RAG; prompting) template. [DOCX File (Microsoft Word File), 21 KB-Multimedia Appendix 2] Multimedia Appendix 3 Exclusions after full-text screening. [DOCX File (Microsoft Word File), 41 KB-Multimedia Appendix 3] Checklist 1 PRISMA (Preferred Reporting Items for Systematic reviews and Meta-Analyses) checklist search tools. [DOCX File (Microsoft Word File), 30 KB-Checklist 1] Checklist 2 PRISMA-SCR (Preferred Reporting Items for Systematic reviews and Meta-Analyses extension for Scoping Reviews) checklist. [DOCX File (Microsoft Word File), 110 KB-Checklist 2]


### References


1. Hultcrantz M, Rind D, Akl EA, et al. The GRADE Working Group clarifies the construct of certainty of evidence. J Clin Epidemiol. Jul 2017;87:4-13. [doi: 10.1016/j.jclinepi.2017.05.006] [Medline: 28529184] 2. McCarthy J, Minsky ML, Rochester N, Shannon CE. A proposal for the dartmouth summer research project on artificial intelligence. Stanford University. 1955. URL: https://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html [Accessed 2025-11-24] 3. Kaul V, Enslin S, Gross SA. History of artificial intelligence in medicine. Gastrointest Endosc. Oct 2020;92(4):807-812. [doi: 10.1016/j.gie.2020.06.040] [Medline: 32565184] 4. Kohane IS. Injecting artificial intelligence into medicine. NEJM AI. Jan 2024;1(1). [doi: 10.1056/AIe2300197] JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 17 (page number not for citation purposes)

---

<!-- Page 18 -->

5. Jayakumar S, Sounderajah V, Normahani P, et al. Quality assessment standards in artificial intelligence diagnostic accuracy systematic reviews: a meta-research study. NPJ Digit Med. Jan 27, 2022;5(1):11. [doi: 10.1038/s41746-021- 00544-y] [Medline: 35087178] 6. Quirk J, Mac Donnchadha C, Vaantaja J, et al. Future implications of artificial intelligence in lung cancer screening: a systematic review. BJR Open. Jan 2024;6(1):tzae035. [doi: 10.1093/bjro/tzae035] [Medline: 39444460] 7. Chakraborty C, Pal S, Bhattacharya M, Dash S, Lee SS. Overview of chatbots with special emphasis on artificial intelligence-enabled ChatGPT in medical science. Front Artif Intell. 2023;6:1237704. [doi: 10.3389/frai.2023.1237704] [Medline: 38028668] 8. Fleuren LM, Klausch TLT, Zwager CL, et al. Machine learning for the prediction of sepsis: a systematic review and meta-analysis of diagnostic test accuracy. Intensive Care Med. Mar 2020;46(3):383-400. [doi: 10.1007/s00134-019- 05872-y] [Medline: 31965266] 9. Barker TH, Stone JC, Sears K, et al. Revising the JBI quantitative critical appraisal tools to improve their applicability: an overview of methods and the development process. JBI Evid Synth. Mar 1, 2023;21(3):478-493. [doi: 10.11124/ JBIES-22-00125] [Medline: 36121230] 10. Crossnohere NL, Elsaid M, Paskett J, Bose-Brill S, Bridges JFP. Guidelines for artificial intelligence in medicine: literature review and content analysis of frameworks. J Med Internet Res. Aug 25, 2022;24(8):e36823. [doi: 10.2196/ 36823] [Medline: 36006692] 11. Ibrahim H, Liu X, Rivera SC, et al. Reporting guidelines for clinical trials of artificial intelligence interventions: the SPIRIT-AI and CONSORT-AI guidelines. Trials. Jan 6, 2021;22(1):11. [doi: 10.1186/s13063-020-04951-6] [Medline: 33407780] 12. Levac D, Colquhoun H, O’Brien KK. Scoping studies: advancing the methodology. Implement Sci. Sep 20, 2010;5(1):69. [doi: 10.1186/1748-5908-5-69] [Medline: 20854677] 13. Aromataris E, Lockwood C, Porritt K, Pilla B. Jordan Z, editor. JBI Manual for Evidence Synthesis. JBI; 2024. [Accessed 2024-03-02] [doi: 10.46658/JBIMES-24-01] 14. Tricco AC, Lillie E, Zarin W, et al. PRISMA Extension for Scoping Reviews (PRISMA-ScR): checklist and explanation. Ann Intern Med. Oct 2, 2018;169(7):467-473. [doi: 10.7326/M18-0850] [Medline: 30178033] 15. Rethlefsen ML, Kirtley S, Waffenschmidt S, et al. PRISMA-S: an extension to the PRISMA Statement for Reporting Literature Searches in Systematic Reviews. Syst Rev. Jan 26, 2021;10(1):39. [doi: 10.1186/s13643-020-01542-z] [Medline: 33499930] 16. Critical appraisal tool for artificial intelligence clinical studies. a scoping review. OSF. URL: https://doi.org/10.17605/ OSF.IO/ETYDS [Accessed 2025-11-11] 17. PROSPERO. What is PROSPERO?. URL: https://www.crd.york.ac.uk/PROSPERO/home [Accessed 2024-03-12] 18. Home. OSF. URL: https://osf.io/ [Accessed 2025-11-11] 19. Home. Research Registry. URL: https://www.researchregistry.com/ [Accessed 2025-11-11] 20. Library for health research reporting. EQUATOR Network. URL: https://www.equator-network.org/library/ [Accessed 2024-05-15] 21. Pollock D, Peters MDJ, Khalil H, et al. Recommendations for the extraction, analysis, and presentation of results in scoping reviews. JBI Evid Synth. Mar 1, 2023;21(3):520-532. [doi: 10.11124/JBIES-22-00123] [Medline: 36081365] 22. Luo W, Phung D, Tran T, et al. Guidelines for developing and reporting machine learning predictive models in biomedical research: a multidisciplinary view. J Med Internet Res. Dec 16, 2016;18(12):e323. [doi: 10.2196/jmir.5870] [Medline: 27986644] 23. Lambin P, Leijenaar RTH, Deist TM, et al. Radiomics: the bridge between medical imaging and personalized medicine. Nat Rev Clin Oncol. Dec 2017;14(12):749-762. [doi: 10.1038/nrclinonc.2017.141] [Medline: 28975929] 24. Qiao N. A systematic review on machine learning in sellar region diseases: quality and reporting items. Endocr Connect. Jul 2019;8(7):952-960. [doi: 10.1530/EC-19-0156] [Medline: 31234143] 25. Liu Y, Chen PHC, Krause J, Peng L. How to read articles that use machine learning: users’ guides to the medical literature. JAMA. Nov 12, 2019;322(18):1806-1816. [doi: 10.1001/jama.2019.16489] [Medline: 31714992] 26. Vollmer S, Mateen BA, Bohner G, et al. Machine learning and artificial intelligence research for patient benefit: 20 critical questions on transparency, replicability, ethics, and effectiveness. BMJ. Mar 20, 2020;368:l6927. [doi: 10.1136/ bmj.l6927] [Medline: 32198138] 27. Cruz Rivera S, Liu X, Chan AW, Denniston AK, Calvert MJ, SPIRIT-AI and CONSORT-AI Working Group. Guidelines for clinical trial protocols for interventions involving artificial intelligence: the SPIRIT-AI extension. Lancet Digit Health. Oct 2020;2(10):e549-e560. [doi: 10.1016/S2589-7500(20)30219-3] [Medline: 33328049] 28. Faes L, Liu X, Wagner SK, et al. A clinician’s guide to artificial intelligence: how to critically appraise machine learning studies. Transl Vis Sci Technol. Feb 12, 2020;9(2):7. [doi: 10.1167/tvst.9.2.7] [Medline: 32704413] JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 18 (page number not for citation purposes)

---

<!-- Page 19 -->

29. Hernandez-Boussard T, Bozkurt S, Ioannidis JPA, Shah NH. MINIMAR (MINimum Information for Medical AI Reporting): developing reporting standards for artificial intelligence in health care. J Am Med Inform Assoc. Dec 9, 2020;27(12):2011-2015. [doi: 10.1093/jamia/ocaa088] [Medline: 32594179] 30. Liu X, Rivera SC, Moher D, Calvert MJ, Denniston AK, SPIRIT-AI and CONSORT-AI Working Group. Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: the CONSORT-AI Extension. BMJ. Sep 9, 2020;370:m3164. [doi: 10.1136/bmj.m3164] [Medline: 32909959] 31. Mongan J, Moy L, Kahn CE. Checklist for Artificial Intelligence in Medical Imaging (CLAIM): a guide for authors and reviewers. Radiol Artif Intell. Mar 2020;2(2):e200029. [doi: 10.1148/ryai.2020200029] [Medline: 33937821] 32. Norgeot B, Quer G, Beaulieu-Jones BK, et al. Minimum information about clinical artificial intelligence modeling: the MI-CLAIM checklist. Nat Med. Sep 2020;26(9):1320-1324. [doi: 10.1038/s41591-020-1041-y] [Medline: 32908275] 33. Sengupta PP, Shrestha S, Berthon B, et al. Proposed Requirements for Cardiovascular Imaging-Related Machine Learning Evaluation (PRIME): a checklist: reviewed by the American College of Cardiology Healthcare Innovation Council. JACC Cardiovasc Imaging. Sep 2020;13(9):2017-2035. [doi: 10.1016/j.jcmg.2020.07.015] [Medline: 32912474] 34. Stevens LM, Mortazavi BJ, Deo RC, Curtis L, Kao DP. Recommendations for reporting machine learning analyses in clinical research. Circ Cardiovasc Qual Outcomes. Oct 2020;13(10):e006556. [doi: 10.1161/CIRCOUTCOMES.120. 006556] [Medline: 33079589] 35. Cabitza F, Campagner A. The need to separate the wheat from the chaff in medical informatics: introducing a comprehensive checklist for the (self)-assessment of medical AI studies. Int J Med Inform. Sep 2021;153:104510. [doi: 10.1016/j.ijmedinf.2021.104510] [Medline: 34108105] 36. El Naqa I, Boone JM, Benedict SH, et al. AI in medical physics: guidelines for publication. Med Phys. Sep 2021;48(9):4711-4714. [doi: 10.1002/mp.15170] [Medline: 34545957] 37. Kwong JCC, McLoughlin LC, Haider M, et al. Standardized Reporting of Machine Learning Applications in Urology: the STREAM-URO framework. Eur Urol Focus. Jul 2021;7(4):672-682. [doi: 10.1016/j.euf.2021.07.004] [Medline: 34362709] 38. Meshaka R, Pinto Dos Santos D, Arthurs OJ, Sebire NJ, Shelmerdine SC. Artificial intelligence reporting guidelines: what the pediatric radiologist needs to know. Pediatr Radiol. Oct 2022;52(11):2101-2110. [doi: 10.1007/s00247-021- 05129-1] [Medline: 34196729] 39. Olczak J, Pavlopoulos J, Prijs J, et al. Presenting artificial intelligence, deep learning, and machine learning studies to clinicians and healthcare stakeholders: an introductory reference with a guideline and a Clinical AI Research (CAIR) checklist proposal. Acta Orthop. Oct 2021;92(5):513-525. [doi: 10.1080/17453674.2021.1918389] [Medline: 33988081] 40. Schwendicke F, Singh T, Lee JH, et al. Artificial intelligence in dental research: checklist for authors, reviewers, readers. J Dent (Shiraz). Apr 2021;107:103610. [doi: 10.1016/j.jdent.2021.103610] 41. Sounderajah V, Ashrafian H, Rose S, et al. A quality assessment tool for artificial intelligence-centered diagnostic test accuracy studies: QUADAS-AI. Nat Med. Oct 2021;27(10):1663-1665. [doi: 10.1038/s41591-021-01517-0] 42. Sounderajah V, Ashrafian H, Golub RM, et al. Developing a reporting guideline for artificial intelligence-centred diagnostic test accuracy studies: the STARD-AI protocol. BMJ Open. Jun 2021;11(6):e047709. [doi: 10.1136/bmjopen- 2020-047709] 43. Vinny PW, Garg R, Padma Srivastava MV, Lal V, Vishnu VY. Critical appraisal of a machine learning paper: a guide for the neurologist. Ann Indian Acad Neurol. 2021;24(4):481-489. [doi: 10.4103/aian.AIAN_1120_20] [Medline: 34728938] 44. Collins GS, Dhiman P, Andaur Navarro CL, et al. Protocol for development of a reporting guideline (TRIPOD-AI) and risk of bias tool (PROBAST-AI) for diagnostic and prognostic prediction model studies based on artificial intelligence. BMJ Open. Jul 9, 2021;11(7):e048008. [doi: 10.1136/bmjopen-2020-048008] [Medline: 34244270] 45. Al-Zaiti SS, Alghwiri AA, Hu X, et al. A clinician’s guide to understanding and critically appraising machine learning studies: a checklist for Ruling Out Bias Using Standard Tools in Machine Learning (ROBUST-ML). Eur Heart J Digit Health. Jun 2022;3(2):125-140. [doi: 10.1093/ehjdh/ztac016] [Medline: 36713011] 46. Daneshjou R, Barata C, Betz-Stablein B, et al. Checklist for Evaluation of Image-Based Artificial Intelligence Reports in Dermatology: CLEAR Derm Consensus Guidelines From the International Skin Imaging Collaboration Artificial Intelligence Working Group. JAMA Dermatol. Jan 1, 2022;158(1):90-96. [doi: 10.1001/jamadermatol.2021.4915] [Medline: 34851366] 47. Haller S, Van Cauter S, Federau C, Hedderich DM, Edjlali M. The R-AI-DIOLOGY checklist: a practical checklist for evaluation of artificial intelligence tools in clinical neuroradiology. Neuroradiology. May 2022;64(5):851-864. [doi: 10. 1007/s00234-021-02890-w] [Medline: 35098343] JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 19 (page number not for citation purposes)

---

<!-- Page 20 -->

48. Jha AK, Bradshaw TJ, Buvat I, et al. Nuclear medicine and artificial intelligence: best practices for evaluation (the RELAINCE Guidelines). J Nucl Med. Sep 2022;63(9):1288-1299. [doi: 10.2967/jnumed.121.263239] [Medline: 35618476] 49. Padula WV, Kreif N, Vanness DJ, et al. Machine learning methods in health economics and outcomes research-the PALISADE checklist: a good practices report of an ISPOR task force. Value Health. Jul 2022;25(7):1063-1080. [doi: 10.1016/j.jval.2022.03.022] [Medline: 35779937] 50. van Smeden M, Heinze G, Van Calster B, et al. Critical appraisal of artificial intelligence-based prediction models for cardiovascular disease. Eur Heart J. Aug 14, 2022;43(31):2921-2930. [doi: 10.1093/eurheartj/ehac238] [Medline: 35639667] 51. Vasey B, Nagendran M, Campbell B, et al. Reporting guideline for the early-stage clinical evaluation of decision support systems driven by artificial intelligence: DECIDE-AI. Nat Med. May 2022;28(5):924-933. [doi: 10.1038/s41591-022- 01772-9] [Medline: 35585198] 52. Jones OT, Matin RN, van der Schaar M, et al. Artificial intelligence and machine learning algorithms for early detection of skin cancer in community and primary care settings: a systematic review. Lancet Digit Health. Jun 2022;4(6):e466- e476. [doi: 10.1016/S2589-7500(22)00023-1] [Medline: 35623799] 53. Cabello J. Lectura crítica de estudios clínicos in virtuo/in silico: modelos-simulaciones, inteligencia artificial y big data. In: Lect Crítica Evid Clínica. 2 ed. Elsevier; 2022:253-272. URL: https://www.clinicalkey.es/#!/content/book/3-s2.0- B9788491138839000204 [Accessed 2025-11-24] ISBN: 978-84-9113-883-9 54. Cacciamani GE, Chu TN, Sanford DI, et al. PRISMA AI reporting guidelines for systematic reviews and meta-analyses on AI in healthcare. Nat Med. Jan 2023;29(1):14-15. [doi: 10.1038/s41591-022-02139-w] [Medline: 36646804] 55. Cerdá-Alberich L, Solana J, Mallol P, et al. MAIC-10 brief quality checklist for publications using artificial intelligence and medical images. Insights Imaging. Jan 16, 2023;14(1):11. [doi: 10.1186/s13244-022-01355-9] [Medline: 36645542] 56. Kocak B, Baessler B, Bakas S, et al. CheckList for EvaluAtion of Radiomics research (CLEAR): a step-by-step reporting guideline for authors and reviewers endorsed by ESR and EuSoMII. Insights Imaging. May 4, 2023;14(1):75. [doi: 10.1186/s13244-023-01415-8] [Medline: 37142815] 57. Kwong JCC, Khondker A, Lajkosz K, et al. APPRAISE-AI tool for quantitative evaluation of AI studies for clinical decision support. JAMA Netw Open. Sep 5, 2023;6(9):e2335377. [doi: 10.1001/jamanetworkopen.2023.35377] [Medline: 37747733] 58. Park SH, Sul AR, Ko Y, Jang HY, Lee JG. Radiologist’s guide to evaluating publications of clinical research on AI: how we do it. Radiology. Sep 2023;308(3):e230288. [doi: 10.1148/radiol.230288] [Medline: 37750772] 59. Good machine learning practice for medical device development: guiding principles. FDA. URL: https://www.fda.gov/ medical-devices/software-medical-device-samd/good-machine-learning-practice-medical-device-development-guidingprinciples [Accessed 2025-11-05] 60. Collins GS, Moons KGM, Dhiman P, et al. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. BMJ. Apr 16, 2024;385:e078378. [doi: 10.1136/bmj-2023- 078378] [Medline: 38626948] 61. du Toit C, Tran TQB, Deo N, et al. Survey and evaluation of hypertension machine learning research. J Am Heart Assoc. May 2, 2023;12(9):e027896. [doi: 10.1161/JAHA.122.027896] [Medline: 37119074] 62. Cote MP, Lubowitz JH. Recommended requirements and essential elements for proper reporting of the use of artificial intelligence machine learning tools in biomedical research and scientific publications. Arthroscopy. Apr 2024;40(4):1033-1038. [doi: 10.1016/j.arthro.2023.12.027] [Medline: 38300189] 63. Kocak B, Akinci D’Antonoli T, Mercaldo N, et al. METhodological RadiomICs Score (METRICS): a quality scoring tool for radiomics research endorsed by EuSoMII. Insights Imaging. Jan 17, 2024;15(1):8. [doi: 10.1186/s13244-023- 01572-w] [Medline: 38228979] 64. Lekadir K, Osuala R, Gallin C, et al. Guiding principles and consensus recommendations for trustworthy artificial intelligence in medical imaging. arXiv. Preprint posted online on Sep 20, 2021. [doi: 10.48550/arXiv.2109.09658] 65. Scott I, Carter S, Coiera E. Clinician checklist for assessing suitability of machine learning applications in healthcare. BMJ Health Care Inform. Feb 2021;28(1):e100251. [doi: 10.1136/bmjhci-2020-100251] [Medline: 33547086] 66. Vaira LA, Lechien JR, Abbate V, et al. Validation of the Quality Analysis of Medical Artificial Intelligence (QAMAI) tool: a new tool to assess the quality of health information provided by AI platforms. Eur Arch Otorhinolaryngol. Nov 2024;281(11):6123-6131. [doi: 10.1007/s00405-024-08710-0] [Medline: 38703195] 67. CHART Collaborative. Protocol for the development of the Chatbot Assessment Reporting Tool (CHART) for clinical advice. BMJ Open. May 21, 2024;14(5):e081155. [doi: 10.1136/bmjopen-2023-081155] [Medline: 38772889] 68. Brault N, Saxena M. For a critical appraisal of artificial intelligence in healthcare: the problem of bias in mHealth. J Eval Clin Pract. Jun 2021;27(3):513-519. [doi: 10.1111/jep.13528] [Medline: 33369050] JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 20 (page number not for citation purposes)

---

<!-- Page 21 -->

69. Fletcher RR, Nakeshimana A, Olubeko O. Addressing fairness, bias, and appropriate use of artificial intelligence and machine learning in global health. Front Artif Intell. 2020;3:561802. [doi: 10.3389/frai.2020.561802] [Medline: 33981989] 70. Mehrabi N, Morstatter F, Saxena N, Lerman K, Galstyan A. A survey on bias and fairness in machine learning. ACM Comput Surv. Jul 31, 2022;54(6):1-35. [doi: 10.1145/3457607] 71. Schwartz R, Vassilev A, Greene K, Perine L, Burt A, Hall P. Towards a Standard for Identifying and Managing Bias in Artificial Intelligence. National Institute of Standards and Technology (U.S); 2022. URL: https://nvlpubs.nist.gov/ nistpubs/SpecialPublications/NIST.SP.1270.pdf [Accessed 2025-11-11] 72. Xu J, Xiao Y, Wang WH, et al. Algorithmic fairness in computational medicine. EBioMedicine. Oct 2022;84:104250. [doi: 10.1016/j.ebiom.2022.104250] [Medline: 36084616] 73. Saint James Aquino Y. Making decisions: bias in artificial intelligence and data‑driven diagnostic tools. Aust J Gen Pract. Jul 2023;52(7):439-442. [doi: 10.31128/AJGP-12-22-6630] [Medline: 37423238] 74. Park Y, Hu J. Bias in artificial intelligence: basic primer. Clin J Am Soc Nephrol. Mar 1, 2023;18(3):394-396. [doi: 10. 2215/CJN.0000000000000078] [Medline: 36723176] 75. Perez-Downes JC, Tseng AS, McConn KA, et al. Mitigating bias in clinical machine learning models. Curr Treat Options Cardio Med. Mar 2024;26(3):29-45. [doi: 10.1007/s11936-023-01032-0] 76. Flores L, Kim S, Young SD. Addressing bias in artificial intelligence for public health surveillance. J Med Ethics. Feb 20, 2024;50(3):190-194. [doi: 10.1136/jme-2022-108875] [Medline: 37130756] 77. Yeo YH, Samaan JS, Ng WH, et al. Assessing the performance of ChatGPT in answering questions regarding cirrhosis and hepatocellular carcinoma. Clin Mol Hepatol. Jul 2023;29(3):721-732. [doi: 10.3350/cmh.2023.0089] [Medline: 36946005] 78. Johnson D, Goodman R, Patrinely J, et al. Assessing the accuracy and reliability of AI-generated medical responses: an evaluation of the chat-GPT model. Res Sq. Preprint posted online on Feb 28, 2023. [doi: 10.21203/rs.3.rs-2566942/v1] [Medline: 36909565] 79. Goh E, Bunning B, Khoong E, et al. ChatGPT influence on medical decision-making, bias, and equity: a randomized study of clinicians evaluating clinical vignettes. medRxiv. Preprint posted online on Nov 27, 2023. [doi: 10.1101/2023. 11.24.23298844] [Medline: 38076944] 80. Hanna DR, Ito W, Terry RS, Molina WR, Whiles BB. Utilization of bring AI chatbot for stone management questions: a comparison of chat response modes and the AUA guidelines. J Endourol. 2023;37:A306-A307. [doi: 10.1089/end.2023. 36001.abstracts] 81. Zakka C, Shad R, Chaurasia A, et al. Almanac - retrieval-augmented language models for clinical medicine. NEJM AI. Feb 2024;1(2). [doi: 10.1056/aioa2300068] [Medline: 38343631] 82. Huo B, McKechnie T, Ortenzi M, et al. Dr. GPT will see you now: the ability of large language model-linked chatbots to provide colorectal cancer screening recommendations. Health Technol. May 2024;14(3):463-469. [doi: 10.1007/s12553- 024-00836-9] 83. Geoghegan L, Scarborough A, Wormald JCR, et al. Automated conversational agents for post-intervention follow-up: a systematic review. BJS Open. Jul 6, 2021;5(4):zrab070. [doi: 10.1093/bjsopen/zrab070] [Medline: 34323916] 84. Oh YJ, Zhang J, Fang ML, Fukuoka Y. A systematic review of artificial intelligence chatbots for promoting physical activity, healthy diet, and weight loss. Int J Behav Nutr Phys Act. Dec 11, 2021;18(1):160. [doi: 10.1186/s12966-021- 01224-6] [Medline: 34895247] 85. Ogilvie L, Prescott J, Carson J. The use of chatbots as supportive agents for people seeking help with substance use disorder: a systematic review. Eur Addict Res. 2022;28(6):405-418. [doi: 10.1159/000525959] [Medline: 36041418] 86. Aggarwal A, Tam CC, Wu D, Li X, Qiao S. Artificial intelligence (ai)-based chatbots in promoting health behavioral changes: a systematic review. medRxiv. Preprint posted online on 2022. [doi: 10.1101/2022.07.05.22277263] 87. Webster EM, Ahsan MD, Perez L, et al. Chatbot artificial intelligence for genetic cancer risk assessment and counseling: a systematic review and meta-analysis. JCO Clin Cancer Inform. Sep 2023;7(7):e2300123. [doi: 10.1200/CCI.23.00123] [Medline: 37934933] 88. Bendotti H, Lawler S, Chan GCK, Gartner C, Ireland D, Marshall HM. Conversational artificial intelligence interventions to support smoking cessation: a systematic review and meta-analysis. Digit Health. 2023;9:20552076231211634. [doi: 10.1177/20552076231211634] [Medline: 37928336] 89. Singh B, Olds T, Brinsley J, et al. Systematic review and meta-analysis of the effectiveness of chatbots on lifestyle behaviours. NPJ Digit Med. Jun 23, 2023;6(1):118. [doi: 10.1038/s41746-023-00856-1] [Medline: 37353578] 90. Noh E, Won J, Jo S, Hahm DH, Lee H. Conversational agents for body weight management: systematic review. J Med Internet Res. May 26, 2023;25:e42238. [doi: 10.2196/42238] [Medline: 37234029] JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 21 (page number not for citation purposes)

---

<!-- Page 22 -->

91. Kim HK. The effects of artificial intelligence chatbots on women’s health: a systematic review and meta-analysis. Healthcare (Basel). Feb 23, 2024;12(5):534. [doi: 10.3390/healthcare12050534] [Medline: 38470645] 92. Cabello JB, Ruiz García V, Torralba M, et al. Data avaliability for “critical appraisal tools for artificial intelligence clinical studies. a scoping review” (preprint). JMIR Data. Preprint posted online on Oct 13, 2025. [doi: 10.2196/ preprints.85688] 93. Charnock D, Shepperd S, Needham G, Gann R. DISCERN: an instrument for judging the quality of written consumer health information on treatment choices. J Epidemiol Community Health. Feb 1999;53(2):105-111. [doi: 10.1136/jech. 53.2.105] [Medline: 10396471] 94. Dechartres A, Trinquart L, Faber T, Ravaud P. Empirical evaluation of which trial characteristics are associated with treatment effect estimates. J Clin Epidemiol. Sep 2016;77:24-37. [doi: 10.1016/j.jclinepi.2016.04.005] [Medline: 27140444] 95. Dwan K, Altman DG, Clarke M, et al. Evidence for the selective reporting of analyses and discrepancies in clinical trials: a systematic review of cohort studies of clinical trials. PLoS Med. Jun 2014;11(6):e1001666. [doi: 10.1371/ journal.pmed.1001666] [Medline: 24959719] 96. Simera I, Moher D, Hirst A, Hoey J, Schulz KF, Altman DG. Transparent and accurate reporting increases reliability, utility, and impact of your research: reporting guidelines and the EQUATOR Network. BMC Med. Apr 26, 2010;8(1):24. [doi: 10.1186/1741-7015-8-24] [Medline: 20420659] 97. Moher D. Reporting guidelines: doing better for readers. BMC Med. Dec 14, 2018;16(1):233. [doi: 10.1186/s12916- 018-1226-0] [Medline: 30545364] 98. Furuya-Kanamori L, Xu C, Hasan SS, Doi SA. Quality versus risk-of-bias assessment in clinical research. J Clin Epidemiol. Jan 2021;129:172-175. [doi: 10.1016/j.jclinepi.2020.09.044] [Medline: 33422267] 99. Huo B, Boyle A, Marfo N, et al. Large language models for chatbot health advice studies: a systematic review. JAMA Netw Open. Feb 3, 2025;8(2):e2457879. [doi: 10.1001/jamanetworkopen.2024.57879] [Medline: 39903463] 100. Kolbinger FR, Veldhuizen GP, Zhu J, Truhn D, Kather JN. Reporting guidelines in medical artificial intelligence: a systematic review and meta-analysis. Commun Med (Lond). Apr 11, 2024;4(1):71. [doi: 10.1038/s43856-024-00492-0] [Medline: 38605106] 101. Lekadir K, Frangi AF, Porras AR, et al. FUTURE-AI: international consensus guideline for trustworthy and deployable artificial intelligence in healthcare. BMJ. Feb 5, 2025;388:e081554. [doi: 10.1136/bmj-2024-081554] [Medline: 39909534] 102. Turing AM. Computing machinery and intelligence. Mind. Oct 1, 1950;LIX(236):433-460. [doi: 10.1093/mind/LIX.236. 433]


### Abbreviations


AI: artificial intelligence CAIR: Clinical Artificial Intelligence Research CHART: Chatbot Assessment Reporting Tool CLAIM: Checklist for Artificial Intelligence in Medical Imaging CONSORT-AI: Consolidated Standards of Reporting Trials extension for Artificial Intelligence JBI: Joanna Briggs Institute LLM: large language model MeSH: Medical Subject Headings METRICS: METhodological RadiomICs Score MINIMAR: MINimum Information for Medical AI Reporting ML: machine learning PRIME: Proposed Requirements for Cardiovascular Imaging Related Machine Learning Evaluation PRISMA: Preferred Reporting Items for Systematic reviews and Meta-Analyses PRISMA-ScR: Preferred Reporting Items for Systematic reviews and Meta-Analyses extension for Scoping Reviews PROBAST-AI: Prediction model Risk Of Bias ASsessment Tool for AI studies QAMAI: Quality Analysis of Medical Artificial Intelligence QUADAS-AI: Quality Assessment of Diagnostic Accuracy Studies for Artificial Intelligence SPIRIT-AI: Standard Protocol Items: Recommendations for Interventional Trials involving Artificial Intelligence STREAM-URO: Standardized Reporting of ML Applications in Urology TRIPOD-AI: Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis using AI JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 22 (page number not for citation purposes)

---

<!-- Page 23 -->

Edited by Javad Sarvestan; peer-reviewed by Chinmaya Bhagat, Gerard Urrutia Cuchí; submitted 07.May.2025; final revised version received 13.Oct.2025; accepted 14.Oct.2025; published 08.Dec.2025 Please cite as: Cabello JB, Ruiz Garcia V, Torralba M, Maldonado Fernandez M, Ubeda M, Ansuategui E, Ramos-Ruperto L, Emparanza JI, Urreta I, Iglesias MT, Pijoan JI, Burls A Critical Appraisal Tools for Evaluating Artificial Intelligence in Clinical Studies: Scoping Review J Med Internet Res 2025;27:e77110 URL: https://www.jmir.org/2025/1/e77110 doi: 10.2196/77110 © Juan B Cabello, Vicente Ruiz Garcia, Miguel Torralba, Miguel Maldonado Fernandez, Marimar Ubeda, Eukene Ansuategui, Luis Ramos-Ruperto, Jose I Emparanza, Iratxe Urreta, Maria Teresa Iglesias, Jose I Pijoan, Amanda Burls. Originally published in the Journal of Medical Internet Research ( https://www.jmir.org), 08.Dec.2025. This is an open-access article distributed under the terms of the Creative Commons Attribution License ( https://creativecommons.org/licenses/by/4.0/), which permits unrestricted use, distribution, and reproduction in any medium, provided the original work, first published in the Journal of Medical Internet Research (ISSN 1438-8871), is properly cited. The complete bibliographic information, a link to the original publication on https://www.jmir.org/, as well as this copyright and license information must be included. JOURNAL OF MEDICAL INTERNET RESEARCH Cabello et al https://www.jmir.org/2025/1/e77110 J Med Internet Res 2025 | vol. 27 | e77110 | p. 23 (page number not for citation purposes)
