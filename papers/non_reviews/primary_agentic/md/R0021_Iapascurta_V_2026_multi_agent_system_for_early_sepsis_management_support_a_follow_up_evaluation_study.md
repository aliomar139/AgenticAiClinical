---
title: "Multi-Agent System for Early Sepsis Management Support: A Follow-up Evaluation Study."
first_author: "Iapascurta V"
year: 2026
doi: "10.4258/hir.2026.32.2.190"
pmid: "42167741"
pmcid: "PMC13193734"
study_type: "Empirical study"
source_pdf: "../pdf/R0021_Iapascurta_V_2026_multi_agent_system_for_early_sepsis_management_support_a_follow_up_evaluation_study.pdf"
total_pages: 6
---

# Multi-Agent System for Early Sepsis Management Support: A Follow-up Evaluation Study.

**Authors:** Iapascurta V, Turcanu D, Belii A  
**Year:** 2026  
**Journal:** Healthc Inform Res  
**PMID:** 42167741  
**PMCID:** PMC13193734  
**DOI:** 10.4258/hir.2026.32.2.190  
**Source PDF:** [R0021_Iapascurta_V_2026_multi_agent_system_for_early_sepsis_management_support_a_follow_up_evaluation_study.pdf](../pdf/R0021_Iapascurta_V_2026_multi_agent_system_for_early_sepsis_management_support_a_follow_up_evaluation_study.pdf)

---

<!-- Page 1 -->

I. Introduction
Sepsis remains a major challenge in the intensive care unit 
(ICU), and early recognition and management are critical 
to improving outcomes [1,2]. The complexity of initial deci-sion-making—before microbial culture results are available 
(24–72 hours or longer)—highlights the need for advanced 
clinical decision support. Each hour of delayed antibiotics 
increases the odds of mortality by 9% [2], amid diagnos-tic uncertainty, evolving hemodynamics, and the need for 
empiric therapy to prevent septic shock. Our prior work in-troduced a multi-agent (MA) system with three specialized 
agents (sepsis management, antibiotic recommendation, and 
guideline compliance) that uses retrieval-augmented genera-Multi-Agent System for Early Sepsis Management 
Support: A Follow-up Evaluation Study
Victor Iapascurta
1,2,
 Dinu Turcanu
1, Adrian Belii
2, Viorel Bostan
1
1Department of Software Engineering and Automatics, Technical University of Moldova, Chisinau, Republic of Moldova 
2Department of Anesthesia and Intensive Care, Nicolae Testemitanu State University of Medicine and Pharmacy, Chisinau, Republic of Moldova
Objectives: This study evaluated the feasibility and performance of a multi-agent (MA) system designed to support early 
sepsis management in intensive care units. The system integrates three specialized agents—sepsis management, antibiotic 
recommendation, and guideline compliance—to provide evidence-based recommendations at T = 0 hours (before culture 
results), extending prior single-case findings across 10 diverse cases. Methods: The MA system was powered by Palmyra-Med 70B (selected for superior MedQA performance [average score, 85.9]) and compared with GPT-3.5 Turbo and GPT-4o 
mini (all at a temperature of 0.25). It used retrieval-augmented generation (RAG) with ChromaDB (2021 Surviving Sepsis 
Campaign, over 20 high-impact manuscripts [reviews published 2018–2025] on sepsis etiologies, and other relevant sources). 
Eight cases from the MIMIC-IV demo and two cases from the literature were formatted as vignettes. RAG used the BAAI/
bge-base-en-v1.5 embedding model with cosine similarity (threshold, 0.75) and top-5 chunks. Performance was assessed via 
TruLens (groundedness, approximately 0.62) and by two intensivists using a standardized questionnaire. Results: The system 
generated guideline-compliant recommendations (e.g., prompt surgical debridement plus meropenem and vancomycin for 
necrotizing fasciitis). Hallucinations occurred in three of 10 cases (e.g., “altered mental status”). Expert agreement was quan-tified by a Cohen kappa of 0.26. Programmatic and expert assessments showed negligible correlation. Conclusions: In this 
exploratory study, the MA system shows preliminary promise for early sepsis support but requires human oversight to miti-gate hallucinations. Code is available in GitHub; further validation is needed.
Keywords: Sepsis, Clinical Decision Support Systems, Anti-Bacterial Agents, Intensive Care Units, Artificial Intelligence
Healthc Inform Res. 2026 April;32(2):190-195. 
https://doi.org/10.4258/hir.2026.32.2.190
pISSN 2093-3681  •  eISSN 2093-369X  
Case Report
Submitted: April 23, 2025
Revised: 1st, October 25, 2025; 2nd, December 18, 2025;  
3rd, February 8, 2026
Accepted: February 22, 2026
Corresponding Author 
Victor Iapascurta
Department of Software Engineering and Automatics, Technical Uni-versity of Moldova, 168, Stefan cel Mare bd, Chisinau, 2004, Repub-lic of Moldova. Tel: + 373-069105713, e-mail: victor.iapascurta@
doctorat.utm.md (https://orcid.org/0000-0002-4540-7045)
This is an Open Access article distributed under the terms of the Creative Com-mons Attribution Non-Commercial License (http://creativecommons.org/licenses/by-nc/4.0/) which permits unrestricted non-commercial use, distribution, and reproduc-tion in any medium, provided the original work is properly cited.
ⓒ 2026 The Korean Society of Medical Informatics

---

<!-- Page 2 -->

191
Vol. 32  •  No. 2  •  April 2026
www.e-hir.org
Sepsis Management with Multi-Agents
tion (RAG) to provide evidence-based recommendations [3]. 
The system showed promise in a single-case evaluation but 
later raised concerns about large language model (LLM) hal-lucinations.
	 This study extends that work by evaluating the MA system 
on 10 diverse sepsis cases from MIMIC-IV (eight cases) and 
the literature (two cases) [4]. The goal was to assess feasi-bility and performance in generating guideline-compliant 
recommendations at T = 0 hours (ICU/emergency depart-ment presentation, before culture results). Using TruLens for 
programmatic evaluation and review by two board-certified 
intensivists, the study addresses the limitations of a single-case evaluation and examines real-world potential.
	 Advances in LLMs and multi-agent frameworks have en-hanced clinical decision support [5,6]. Palmyra-Med 70B 
was selected for its biomedical fine-tuning and achieved 
85.9% accuracy on MedQA [7], with comparable speed and 
cost. The target users are junior physicians and critical care 
residents, who may benefit from rapid guideline recall and 
structured recommendations in high-stakes settings.
II. Case Description
1. Clinical Vignettes
This study evaluated the MA system using 10 sepsis cases at 
T=0 hours, representing diverse etiologies to improve gen-eralizability beyond our prior single-case evaluation. Eight 
cases were drawn from the MIMIC-IV v2.2 demo dataset 
[4], including necrotizing fasciitis, community-acquired 
pneumonia, ventilator-associated pneumonia, pneumonitis, 
peritonitis, bloodstream infection due to a central venous 
catheter, and genitourinary sepsis. To address limitations in 
patient subgroup representation, two additional cases were 
incorporated from the peer-reviewed literature. Each case 
was formatted as a clinical vignette, including the diagnosis, 
demographics, vital signs, laboratory findings, medical his-tory, and infection-specific comments, consistent with the 
structure of our prior study [3]. Temporal annotations were 
added to specify inference at T = 0 hours (baseline presenta-tion). For example, Case 1 involved a 53-year-old man with 
sepsis due to necrotizing fasciitis of the foot, presenting with 
a heart rate of 106 bpm, blood pressure of 116/62 mmHg, 
respiratory rate of 23 breaths/min, SpO2 of 93%, tempera-ture of 38°C, white blood cell count of 18,000/mm
3, blood 
glucose of 215 mg/dL, and blood lactate of 0.7 mmol/L. His 
medical history included type 2 diabetes mellitus, chronic 
kidney disease, diabetic neuropathy, and a foot ulcer. Full 
vignettes for three cases are provided in Supplement A.
2. MA System Architecture
As described previously [3], the MA system comprises three 
specialized agents orchestrated via the CrewAI framework 
[8]: (1) the Sepsis Management Advisor, which generates 
initial management strategies such as fluid resuscitation (e.g., 
adjusted for comorbidities such as chronic kidney disease 
[CKD] or heart failure), vasopressor initiation (e.g., norepi-nephrine as first-line therapy), and source control; (2) the 
Antibiotic Specialist, which recommends empiric broad-spectrum therapy tailored to the suspected etiology (e.g., 
meropenem plus vancomycin for necrotizing fasciitis); and 
(3) the Compliance Officer, which verifies adherence to the 
2021 Surviving Sepsis Campaign (SSC) guidelines [9]. All 
agents operated at a temperature setting of 0.25 to balance 
determinism (reducing hallucinations) with comprehen-sive reasoning; this setting was applied consistently across 
Palmyra-Med 70B, GPT-3.5 Turbo, and GPT-4o mini.
	 An example Python prompt for the Compliance Officer 
is provided below (full prompts and code are available in 
Supplement B, and on GitHub [10]):
- Compliance Officer:
compliance_task = Task(
description= “Check the recommendations for compli-ance with current sepsis management guidelines and 
provide detailed recommendations based on the guide-lines.”,
expected_output= “Compliance statement and detailed 
guideline-based recommendations.”,
agent=guideline_compliance_agent,
async_execution=False,# This task relies on previous task 
outputs
inputs={
'literature_recommendations': 'sepsis_task.result',
'antibiotic_recommendations': 'antibiotic_task.result',
'vignette': 'vignette_input'
}
)
	 Inferences were performed via the NVIDIA API for Pal-myra-Med 70B, GPT-3.5 Turbo, and GPT-4o mini (no lo-cal GPU required), supporting reproducibility on standard 
hardware.
	 Figure 1 illustrates the system architecture and workflow. 
The user interface is available in Supplement C.
3. Retrieval-augmented Generation
The RAG module, integrated as a tool for each agent, draws 
from a curated ChromaDB vector store containing over 25 
documents [11], including the complete 2021 SSC guidelines

---

<!-- Page 3 -->

192
www.e-hir.org
Victor Iapascurta et al
https://doi.org/10.4258/hir.2026.32.2.190
[9], 20 high-impact manuscripts (reviews published 2018–
2025) on sepsis etiologies, and other relevant sources. Docu-ments were selected for evidence-based relevance, recency, 
and comprehensive coverage of sepsis etiologies to optimize 
groundedness. Preprocessing involved uniform formatting, 
semantic chunking (512 tokens with 20% overlap) using Lla-maIndex, and quality filtering (semantic score >0.8).
	 The lightweight BAAI/bge-base-en-v1.5 embedding model 
was selected for its strong performance on biomedical 
MTEB benchmarks. Retrieval used cosine similarity (thresh-old, 0.75) to select the top-5 chunks, with no re-ranking to 
prioritize low latency (0.2 seconds/query). This configura-tion, based on our prior pilot study [12], achieved high ac-curacy with minimal delay. Full technical specifications, a 
document list (titles/DOIs), and basic code are available on 
GitHub [13,14].
4. Evaluation
Performance was assessed using the TruLens framework [15] 
for programmatic metrics (groundedness, context relevance, 
and answer relevance) and by expert evaluation from two 
intensivists. Experts used a standardized questionnaire 
(Supplement D) aligned with TruLens aspects, with refined 
scoring guidelines (e.g., “High groundedness: 8–10 if fully 
supported by the vignette”) to reduce subjectivity. Interrater 
reliability was calculated using the Cohen kappa. Hardware 
for non-API operations included Python 3.10 and PyTorch 
2.0 on an AMD Athlon 200GE (3.2 GHz) with 16 GB RAM.
III. Results
The system generated tailored, guideline-compliant recom-mendations across all 10 cases. Supplement A presents sys-tem inputs and outputs for three sepsis cases.
	 Summaries of exemplar outputs:
	 Case 1 (sepsis due to necrotizing fasciitis)
- Management recommendations (MR): “Prompt surgical 
debridement, fluids (CKD-adjusted).”
- Antibiotic recommendations (AR): “Meropenem + Van-comycin.”
- Compliance statements (CS): recommendations to im-prove compliance.
- Hallucinations (definition provided in Supplement E): 
invented “altered mental status” and “hyperlactatemia.”
	 Case 2 (sepsis due to community-acquired pneumonia)
- AR: “Ceftriaxone + Azithromycin.”
- Supplementary O2 (no intubation, per vignette).
	 Case 9 (sepsis of urinary source):
- AR: “Ceftriaxone & Ciprofloxacin.”
- Hallucination: “hyperglycemia,” which was not sup-ported by the vignette.
	 Figure 2 shows evaluation scores (programmatic vs. expert) 
for MR, AR, and CS across cases.
	 The mean TruLens score was 0.76. Expert scores averaged 
0.85 and 0.86, with Cohen kappa = 0.26 (fair agreement; 
lower than 0.622, likely reflecting greater case diversity). The 
negligible correlation between programmatic and expert 
evaluations likely reflects clinical nuances. Complete results 
of the programmatic evaluation are available in Supplement 
F.
	 Figure 3 summarizes LLM performance, highlighting hal-lucinations in red.
IV. Discussion
This follow-up study validates and extends our previous 
single-case work [3], demonstrating the potential of the MA 
system to deliver guideline-compliant recommendations at 
T = 0 hours across diverse sepsis etiologies. The expanded 
10-case evaluation addresses prior concerns about general-izability, with the additional cases enhancing applicability. 
However, persistent LLM hallucinations (three of 10 cases) 
remain a critical limitation, consistent with recent research 
suggesting that hallucinations are model-agnostic and inevi-table under open-world assumptions [16]. Our RAG imple-mentation also informed improvements to the curated vec-tor store (e.g., adding etiology-specific literature). The low 
Sepsis-related DBs
Orchestration
tool
Tools
(RAG)
Sepsis
management agent
Antibiotic
recommendation agent
LLM
(Palmyra-med 70B)
Sepsis Guidelines
compliance agent
Context
defined by
case
vignette
Figure 1. ‌Architecture of the multi-agent system, featuring sepsis 
management, antibiotic recommendation, and guide-line compliance agents and incorporating retrieval-augmented generation (RAG), Palmyra-Med 70B, and 
sepsis-related databases. LLM: large language model.

---

<!-- Page 4 -->

193
Vol. 32  •  No. 2  •  April 2026
www.e-hir.org
Sepsis Management with Multi-Agents
interrater kappa (0.26) highlights the interpretive aspects of 
clinical decision-making—guidelines cannot fully capture 
clinician-dependent factors—and underscores the need for 
more refined rating criteria and larger expert panels in fu-ture studies.
	 Limitations include the case-report format (the 10-case 
sample limits statistical power) and the absence of super-vised fine-tuning, which could further mitigate errors. The 
negligible correlation between programmatic and expert 
evaluations underscores the need for hybrid evaluation met-rics.
	 Future directions include: (1) scaling to 100+ cases to im-prove robustness; (2) implementing advanced hallucination 
safeguards, including reinforcement learning from human 
feedback (RLHF) and post-generation verification [17]; and 
(3) prospective validation in simulated ICUs (2026 pilot).
1
2
3
4
5
6
7
8
9
1.2
1.0
0.8
0.6
0.4
0.2
10
Evaluation score (programmatic)
0
Sepsis cases
Human expert evaluation score
1.0
0.9
0.8
0.7
0.6
0.5
0.4
0.3
0.2
0.1
0
Sepsis management recommendations
Antibiotic recommendations
Compliance statement
Average per case (programmatic)
Expert 1
Expert 2
Plot area
Figure 2. ‌Evaluation results across 10 
sepsis cases, comparing large 
language model and expert 
scores.
Palmyra Med 70B
GPT 3.5 Turbo
GPT 40 mini
Case 1: Sepsis due to necrotizing
fasciitis of the foot (ID 10015860)
Case 2: Sepsis due to
community-acquired pneumonia
(ID 10020786)
Case 3: Sepsis of genitourinary
origin (ID 10003400)
Case 4: Sepsis due to peritonitis
(ID 10007818)
Case 5: Sepsis due to pulmonary
infection/pneumonitis
(ID 10019003)
Case 6: Sepsis due to
ventilator-associated pneumonia
(ID 10037861)
Case 7: Sepsis due to
ventilator-associated pneumonia
(ID 10039708)
Case 8: Sepsis, bloodstream
infection due to central venous.
catheter (ID 10035631)
Case 9: Sepsis of urinary source
(
, 2016)
Case Reports in Infectious
Diseases
Case 10: Sepsis from necrotizing
fasciitis of the ankle (
vol. 70, 2021)
Annals of
Medicine and Surgery
MR
AR
CS
CS
CS
AR
AR
MR
MR
Figure 3. ‌Large language model per­
formance summary: hal-lucinations (red) in MR, AR, 
and CS across 10 sepsis cases 
for Palmyra-Med 70B, GPT-3.5 Turbo, and GPT-4o mini. 
MR: management recom-mendations, AR: antibiotic 
recommendations, CS: com-pliance statements.

---

<!-- Page 5 -->

194
www.e-hir.org
Victor Iapascurta et al
https://doi.org/10.4258/hir.2026.32.2.190
	 Clinical integration (Supplement G): The system could be 
embedded via API into electronic health record workflows 
for real-time vignette processing, presenting recommenda-tions through clinician-friendly interfaces with override op-tions. The target end users—junior physicians—may benefit 
from structured training aids, thereby reducing cognitive 
load during emergencies.
	 Regulatory compliance could be addressed through the 
Health Insurance Portability and Accountability Act/General 
Data Protection Regulation-compliant data anonymization 
and secure cloud deployment [18].
	 The evaluation was restricted to 10 cases, primarily drawn 
from the MIMIC-IV demo dataset, which may not fully rep-resent diverse patient populations. Notably, the dataset lacks 
cases involving pediatric patients, immunocompromised in-dividuals, or rare sepsis etiologies (e.g., tropical infections or 
atypical pathogens), limiting generalizability. Future studies 
should incorporate larger, more heterogeneous datasets from 
real-world clinical registries to validate the system’s perfor-mance across these subgroups.
	 As an exploratory study with a small sample, conclusions 
regarding clinical utility are preliminary and should not be 
generalized without larger-scale validation. Human-in-the-loop oversight remains mandatory: clinicians retain full 
responsibility, with the system serving only an advisory role. 
Ethical considerations, such as equitable access in resource-constrained settings, should guide phased implementation.
	 Hallucination mitigation strategies [16,17] fall into three 
categories: (1) prompting and RAG (used here); (2) fine-tuning and RLHF; and (3) verification steps. Our open-source resources [10,13,14] invite community refinement. 
Lower temperatures (e.g., approaching 0) should be explored 
in future iterations to further reduce hallucinated content.
	 In conclusion, preliminary findings from this exploratory 
evaluation study validate and extend our previous work [3] 
by demonstrating the MA system’s promise as a decision-support tool for early sepsis management across 10 diverse 
cases. Although the system focuses on guideline compliance, 
challenges such as hallucinations and low interrater reli-ability persist, necessitating human oversight. The system’s 
documentation and code are publicly available on GitHub 
[10,13], inviting further development by the medical infor-matics community to enhance its utility in critical care.
Conflict of Interest
No potential conflict of interest relevant to this article was 
reported.
Acknowledgments
This work was supported by the National Agency for Re-search and Development of Moldova under grant number 
25.00208.5007.07/PD for the project “Intelligent software 
methods and algorithms for intensive care: a complexity 
science approach” and is also part of the project PN-IV-PCB-RO-MD-2024-0364, “DACISLab: Virtual Laboratory 
on Open Data and Open Science in the New Generation 
of Continuum Computing Systems,” which is being imple-mented at the Technical University of Moldova.
ORCID
Victor Iapascurta (https://orcid.org/0000-0002-4540-7045)
Dinu Turcanu (https://orcid.org/0000-0001-5540-4246)
Adrian Belii (https://orcid.org/0000-0002-4128-1318)
Viorel Bostan (https://orcid.org/0000-0002-2422-3538)
Supplementary Materials
Supplementary materials can be found via https://doi.
org/10.4258/hir.2026.32.2.090.
References
1.	 Singer M, Deutschman CS, Seymour CW, Shankar-Hari 
M, Annane D, Bauer M, et al. The third international 
consensus definitions for sepsis and septic shock (Sep-sis-3). JAMA 2016;315(8):801-10. https://doi.org/10. 
1001/jama.2016.0287
2.	 Liu VX, Fielding-Singh V, Greene JD, Baker JM, Iwashy-na TJ, Bhattacharya J, et al. The timing of early antibiot-ics and hospital mortality in sepsis. Am J Respir Crit 
Care Med 2017;196(7):856-63. https://doi.org/10.1164/
rccm.201609-1848OC
3.	 Iapascurta V, Fiodorov I, Belii A, Bostan V. Multi-agent 
approach for sepsis management. Healthc Inform Res 
2025;31(2):209-14. https://doi.org/10.4258/hir.2025.31. 
2.209
4.	 Johnson A, Bulgarelli L, Pollard T, Horng S, Celi LA, 
Mark R. MIMIC-IV Clinical Database Demo (version 
2.2) [Internet]. York, UK: PhysioNet; 2023 [cited at 2025 
Apr 20]. Available from: https://doi.org/10.13026/dp1f-ex47.
5.	 Guo T, Chen X, Wang Y, Chang R, Pei S, Chawla NV, et 
al. Large language model based multi-agents: a survey of 
progress and challenges [Internet]. Ithaca (CA): arXiv.

---

<!-- Page 6 -->

195
Vol. 32  •  No. 2  •  April 2026
www.e-hir.org
Sepsis Management with Multi-Agents
org; 2024 [cited at 2025 Apr 20]. Available from: https://
doi.org/10.48550/arXiv.2402.01680.
6.	 Gao Y, Xiong Y, Gao X, Jia K, Pan J, Bi Y, et al. Retrieval-augmented generation for large language models: a 
survey [Internet]. Ithaca (CA): arXiv.org; 2024 [cited at 
2025 Apr 20]. Available from: https://doi.org/10.48550/
arXiv.2312.10997.
7.	 AIModels. Palmyra-Med-70B [Internet]. AIModels; 
2024 [cited at 2025 Apr 23]. Available from: https://www.
aimodels.fyi/models/huggingFace/palmyra-med-70b-writer.
8.	 CrewAI. The leading multi-agent platform [Internet]. 
San Francisco (CA): CrewAI; 2024 [cited at 2025 Apr 
20]. Available from: https://www.crewai.com.
9.	 Evans L, Rhodes A, Alhazzani W, Antonelli M, Cooper-smith CM, French C, et al. Surviving sepsis campaign: 
international guidelines for management of sepsis and 
septic shock 2021. Intensive Care Med 2021;47(11): 
1181-247. https://doi.org/10.1007/s00134-021-06506-y
10.	 Iapascurta V. Multi-agent approach [Internet]. San 
Francisco (CA): GitHub; 2024 [cited at 2025 Oct 25]. 
Available from: https://github.com/viapascurta-tech/
Multi-agent-approach.
11.	 Chroma. The AI-native open-source embedding da-tabase [Internet]. San Francisco (CA): Chroma; 2024 
[cited at 2024 Apr 20]. Available from: https://www.try-chroma.com.
12.	 Iapascurta V, Kronin S, Fiodorov I. Retrieval-augment-ed generation using domain-specific text: a pilot study. 
J Eng Sci 2024;31(2):48-59. https://doi.org/10.52326/jes.
utm.2024.31(2).05
13.	 Iapascurta V. Palmyra med sepsis app [Internet]. San 
Francisco (CA): GitHub; 2024 [cited at 2025 Oct 25]. 
Available from: https://github.com/viapascurta-tech/
Palmyra_med_sepsis_app.
14.	 Iapascurta V. Creating ChromaDBs sepsis-related [In-ternet] San Francisco (CA): GitHub; 2024. [cited at 2025 
Oct 25]. Available from: https://github.com/viapascurta-tech/Creating_ChromaDBs_sepsis_related.
15.	 TruLens. Evaluate and track LLM applications [Internet]. 
TruLens; 2024 [cited at 2025 Apr 20]. Available from: 
https://www.trulens.org.
16.	 Xu Z, Jain S, Kankanhalli M. Hallucination is inevitable: 
an innate limitation of large language models [Internet]. 
Ithaca (CA): arXiv.org; 2025 [cited at 2025 Apr 20]. Avail-able from: https://doi.org/10.48550/arXiv.2401.11817.
17.	 Farquhar S, Kossen J, Kuhn L, Gal Y. Detecting hallu-cinations in large language models using semantic en-tropy. Nature 2024;630(8017):625-30. https://doi.org/10. 
1038/s41586-024-07421-0
18.	 Edemekong PF, Annamaraju P, Afzal M, Haydel MJ. Health 
Insurance Portability and Accountability Act (HIPAA) 
Compliance [Internet]. Treasure Island (FL): StatPearls 
Publishing; 2025 [cited at 2025 Apr 20]. Available from: 
https://www.ncbi.nlm.nih.gov/books/NBK500019/.

---
