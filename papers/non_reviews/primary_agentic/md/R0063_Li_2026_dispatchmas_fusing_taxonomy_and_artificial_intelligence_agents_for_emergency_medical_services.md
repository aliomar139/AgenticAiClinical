---
title: "DispatchMAS: fusing taxonomy and artificial intelligence agents for emergency medical services."
first_author: "Li"
year: 2026
doi: "10.1186/s12873-026-01540-9"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0063_Li_2026_dispatchmas_fusing_taxonomy_and_artificial_intelligence_agents_for_emergency_medical_services.pdf"
total_pages: 20
---

# DispatchMAS: fusing taxonomy and artificial intelligence agents for emergency medical services.

**Authors/First Author:** Li  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1186/s12873-026-01540-9  
**Source PDF:** [R0063_Li_2026_dispatchmas_fusing_taxonomy_and_artificial_intelligence_agents_for_emergency_medical_services.pdf](../pdf/R0063_Li_2026_dispatchmas_fusing_taxonomy_and_artificial_intelligence_agents_for_emergency_medical_services.pdf)

---

<!-- Page 1 -->

RESEARCH
Open Access
© The Author(s) 2026. Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, 
sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and 
the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this 
article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included 
in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will 
need to obtain permission directly from the copyright holder. To view a copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​v​e​c​o​m​m​o​n​s​.​o​r​g​/​l​i​c​e​n​s​e​s​/​b​y​/​4​.​0​/.
Li et al. BMC Emergency Medicine           (2026) 26:78 
https://doi.org/10.1186/s12873-026-01540-9
BMC Emergency Medicine
*Correspondence:
Xin Ma
maxin@sdu.edu.cn
Lingyao Li
lingyaol@sfu.edu
Lizhou Fan
leofan@cuhk.edu.hk
Full list of author information is available at the end of the article
Abstract
Background  Emergency medical dispatch is a critical, high-stakes process where dispatcher decisions directly 
impact patient outcomes. While standardized protocols exist, they are challenged by factors like caller distress, 
ambiguous symptom descriptions, and high cognitive load. The convergence of Large Language Models (LLMs) and 
Multi-Agent Systems (MAS) offers a novel opportunity to augment human dispatchers. This study aimed to develop 
and evaluate a taxonomy-grounded, LLM-powered multi-agent system for simulating realistic clinician’s medical 
dispatch scenarios.
Methods  We first constructed a clinically curated taxonomy and fact commons for emergency dispatch, defining 
32 Chief Complaints based on national standards, six distinct caller identities derived from real-world electronic 
health records (Medical Information Mart for Intensive Care III [MIMIC-III]), and a standardized six-phase call protocol. 
Using this framework, we developed a multi-agent simulation system featuring a Caller Agent and a Dispatcher 
Agent. The system, built on the AutoGen multi-agent framework for large language models (AutoGen), grounds 
agent interactions in the fact commons to ensure clinical plausibility and mitigate misinformation. We designed a 
hybrid evaluation combining expert clinical assessment, automated linguistic analysis, and operational performance 
dynamics auditing. Four physicians evaluated 100 simulated dispatch cases for “Guidance Efficacy” and “Dispatch 
Effectiveness” using a structured questionnaire. Automated metrics assessed sentiment, emotion, readability, and 
politeness of agent-generated dialogue. Operational performance dynamics analyses showed phase-dependent 
efficiency peaking during Assessment and faster pacing in life-critical events.
Results  Human evaluation, with substantial inter-rater agreement (Gwet’s AC1 > 0.70, confirmed the system’s high 
performance. It demonstrated excellent Dispatch Effectiveness (e.g., 94% contacting the correct potential other 
agents) and Guidance Efficacy (advice provided in 91% of cases), both rated highly by physicians. Algorithmic metrics 
DispatchMAS: fusing taxonomy and artificial 
intelligence agents for emergency medical 
services
Xiang Li1, Huizi Yu2, Wenkong Wang1, Yiran Wu3, Jiayan Zhou4, Wenyue Hua5, Xinxin Lin2, Wenjia Tan6, Lexuan Zhu7, 
Bingyi Chen2, Guang Chen8,9, Ming-Li Chen4, Yang Zhou10, Zhao Li11, Themistocles L. Assimes4, Yongfeng Zhang12, 
Qingyun Wu3, Xin Ma1*, Lingyao Li13* and Lizhou Fan2*

---

<!-- Page 2 -->

Page 2 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
Background
Emergency medical dispatch, where critical triage deci­
sions are made based on limited caller information, is 
a pivotal step in prehospital care that directly impacts 
patient morbidity and mortality. National standards such 
as the Emergency Medical Dispatch Priority Reference 
System (EMDPRS) [1, 2] have been developed to pro­
mote consistency and safety across dispatch operations 
by guiding call-takers through structured, symptom-based protocols [3]. These systems aim to ensure timely 
and accurate identification of emergencies and the pro­
vision of life-saving pre-arrival instructions. However, 
emergency medical dispatch is inherently challenged 
by ambiguous symptom descriptions, linguistic diver­
sity, high cognitive load, and caller distress—factors 
that can compromise decision accuracy and operational 
efficiency  [4]. Despite the implementation of standard­
ized guide cards and dispatcher training programs, prior 
studies have identified limitations in triage sensitivity 
for time-critical conditions, such as out-of-hospital car­
diac arrest, and modest predictive value for advanced life 
support needs  [5]. Dispatchers and emergency medical 
services (EMS) [6] leadership increasingly view these lim­
itations as areas where intelligent decision support could 
augment human judgment, particularly during complex 
or uncertain calls [7].
Telephone-based emergency medical dispatch is imple­
mented somewhat differently across health systems, but 
shares a common core of tasks. In many North Ameri­
can settings, emergency medical calls are routed to 
public safety answering points (e.g., 9-1-1 in the United 
States), where trained emergency medical dispatchers 
use standardized protocols such as the Medical Priority 
Dispatch System (MPDS) to interrogate callers, assign 
Chief Complaints and priority codes, and provide pre-arrival instructions, while separate radio dispatchers 
coordinate field units  [8–10]. In mainland China, call­
ers activate EMS by dialing the dedicated “120” number, 
which connects to hospital-based emergency centers that 
both dispatch ambulances and provide medical oversight, 
with ambulances commonly staffed by physician–nurse–
driver teams [11–13]. Thus, although staffing models and 
role boundaries differ—Chinese 120 systems often blur 
the distinction between medically trained call-takers, 
dispatchers, and field providers—the core interactional 
tasks are similar: rapid recognition and categorization of 
the medical problem, accurate location acquisition, and 
delivery of time-critical pre-arrival guidance.
The emergence of Large Language Models (LLMs) [14] 
has transformed the landscape of clinical natural lan­
guage processing. In emergency contexts, LLMs have 
been used to classify call urgency  [7], assist with tri­
age decisions  [15], and generate structured summaries 
from unstructured dispatcher-caller dialogues. Evalua­
tion studies have shown moderate-to-strong agreement 
between LLM triage outputs and human paramedic deci­
sions, suggesting early feasibility of integrating LLMs into 
prehospital workflows for clinical decision support [16]. 
Other work has demonstrated high classification accu­
racy of emergency versus non-emergency calls using 
prompt-engineered LLMs trained on call transcripts and 
medical scenarios [17]. More recently, multimodal appli­
cations of LLMs have emerged in the form of wearable 
cognitive assistants that leverage speech, vision, and bio­
metric inputs to assist emergency responders during field 
operations [18].
Multi-Agent Systems (MAS) have also been explored 
as a complementary framework to address the coordina­
tion and operational complexity of EMS. MAS architec­
tures enable multiple autonomous agents, representing 
stakeholders such as dispatch centers, ambulance teams, 
hospitals, or public safety systems, to collaborate in real 
time. These agents communicate through defined proto­
cols to manage triage workflows, resource allocation, and 
route optimization, improving the efficiency and scalabil­
ity of EMS systems. Earlier implementations of MAS in 
pre-hospital care have demonstrated benefits in task dis­
tribution and situational awareness [19, 20]. More recent 
corroborated these findings, indicating a predominantly neutral affective profile (73.7% neutral sentiment; 90.4% 
neutral emotion), high readability (Flesch 80.9), and a consistently polite style (60.0% polite; 0% impolite). Operational 
performance evaluation further showed urgency-adaptive pacing: for life-critical events, information completeness 
rose faster and plateaued earlier while converging to comparable end-of-call completeness across complaint types. 
The agent also responded more rapidly in life-critical scenarios (1.8 s per dispatcher turn vs 2.1–2.4 s), indicating 
accelerated early questioning without loss of overall coverage.
Conclusion  Our LLM-based MAS simulates diverse, clinically plausible dispatch scenarios with high fidelity. The 
resulting platform provides a controlled environment for analyzing dispatcher–caller interactions, stress-testing 
protocol variants, and deriving structured design patterns that may inform future real-time decision support. Our 
simulation-based tools could serve as an intermediate step between offline method development and eventual 
integration into emergency response workflows.
Keywords  Emergency Medical Services, Multi-Agent Systems, Taxonomy, Fact Commons, Prehospital Care

---

<!-- Page 3 -->

Page 3 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
work has integrated MAS with reinforcement learning 
to dynamically adapt responder deployments based on 
spatial demand patterns, enhancing response coverage 
and reducing travel times in densely populated urban 
areas [21].
The convergence of MAS and LLMs introduces an 
opportunity to synthesize structured coordination and 
natural language intelligence  [22]. Similar explorations 
of LLMs in other high-stakes domains, such as national 
security applications  [23], further highlight the impor­
tance of safety, accountability, and reliability in mission-critical contexts. In simulation-based EMS training, 
LLM-powered agents have been deployed to generate 
realistic, multilingual caller personas  [24] and to simu­
late dispatcher interactions, enhancing both communi­
cation fidelity and scenario variability [25, 26]. Similarly, 
agent-based LLM systems have been proposed to sup­
port emergency department workflows through role-spe­
cific reasoning agents, such as triage nurses, physicians, 
and documentation assistants, collaboratively process­
ing patient data in real time  [27]. These architectures 
exemplify the potential for multi-agent LLM systems to 
augment human operators without replacing clinical 
judgment, particularly when embedded within human-in-the-loop frameworks.
Nevertheless, challenges remain in the operationaliza­
tion of these technologies. LLMs are known to hallu­
cinate factual content [28], particularly in long-context 
settings, and their outputs may be sensitive to prompt 
phrasing and domain drift. Ongoing research aims to 
overcome these limitations through instruction fine-tuning on curated EMS datasets and integration with 
retrieval-augmented generation (RAG) mechanisms that 
anchor model output to structured dispatch taxono­
mies [17, 18, 25, 27]. Similarly, MAS-based systems must 
ensure interoperability with existing EMS infrastructure, 
adherence to jurisdiction-specific triage protocols, and 
explainability of agent behaviors during incident review.
In this study, we extend the application of MAS and 
LLMs in emergency medical services by developing and 
evaluating a structured, LLM-powered dispatch simula­
tion system grounded in clinically curated taxonomies 
and a fact commons. Our approach is distinct from prior 
works that also combine structured protocols with lan­
guage models. EMS-BERT focuses on EMS text mining 
by pretraining a domain-specific transformer to extract 
entities and relations from static narratives, rather than 
generating dynamic, interactive scenarios [29]. Sim911 is 
closer in spirit, using an LLM caller to train human dis­
patchers through RAG-supported, context-controlled 
simulations with validation loops; however, it remains a 
human-in-the-loop training tool  [25]. By contrast, our 
core novelty is a fully autonomous, multi-agent frame­
work in which both caller and dispatcher roles are 
instantiated as LLM-based agents and constrained at 
every turn by the dispatch taxonomy and fact commons. 
This agent–agent paradigm can help support procedur­
ally aligned, clinically faithful, and linguistically diverse 
conversations; may facilitate scaling scenario generation 
beyond human-centric role-play; and offers a potential 
basis for uses beyond training, including protocol evalua­
tion and future decision support.
To assess system performance, we implement a hybrid 
evaluation strategy combining expert clinician assess­
ments with automated metrics of linguistic quality 
(sentiment, readability, and politeness) and operational 
performance dynamics that capture how conversational 
efficiency, information completeness, and response pac­
ing evolve across call phases and urgency levels. This 
integrated framework enables evaluation of clinical plau­
sibility, communication fidelity, and real-time adaptive 
behavior under realistic dispatch workflows. The system 
is tested across a range of standardized emergency sce­
narios to evaluate realism, alignment with clinical intent, 
and the communicative appropriateness of AI-generated 
responses. Key findings include high operational quality 
(e.g., 94% correct external-agent contact, 97% call-back 
instruction, 91% advice provided), strong communication 
metrics (73.7% neutral sentiment, 90.4% neutral emo­
tions, Flesch Reading Ease 80.9, and 60.0% polite with 0% 
impolite), and urgency-adaptive operational dynamics, 
with faster early information collection and shorter per-turn response times in life-critical events while achieving 
comparable end-of-call completeness across complaint 
types.
Therefore, the primary contribution of this study is 
threefold: (1) we construct a clinically grounded EMS 
taxonomy and fact commons that ground dispatcher–
caller simulations; (2) we develop an LLM-based multi-agent dispatch system aligned with these structures; 
and (3) we design a hybrid human–algorithm evalua­
tion framework for dispatcher conversations. Within this 
scope, we present the multi-agent, LLM-based system as 
a simulation and analysis platform for emergency medi­
cal dispatch. From structured case descriptions, the sys­
tem generates end-to-end dispatcher–caller dialogues 
that can be examined using our taxonomy-based rubric 
of guidance, operational actions, and communication 
quality. Beyond characterizing model behavior, the plat­
form is designed as a sandbox for stress-testing and refin­
ing call-handling protocols, and for generating structured 
data and design patterns that may inform future real-time decision support tools. The envisioned role of such 
tools is to complement and strengthen existing dispatch 
workflows by improving the quality and consistency of 
dispatcher–caller interactions, rather than to substitute 
for professional dispatchers.

---

<!-- Page 4 -->

Page 4 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
Methods
This study employs a systematic three-phase method­
ology designed to ensure clinical grounding, technical 
robustness, and rigorous evaluation of the proposed dis­
patch simulation system. As illustrated in Fig. 1, the first 
phase focuses on constructing a structured, standard-aligned taxonomy and fact commons that formally define 
32 Chief Complaints (CCs), six caller identities, and a six-phase call-handling protocols. The second phase trans­
lates this structured knowledge into an LLM-based MAS, 
enabling dynamic interactions between caller, dispatcher, 
and responder agents. The third phase establishes a 
hybrid evaluation framework that combines physician 
adjudication of guidance efficacy and dispatch effective­
ness with automated assessments of communication 
quality (conversation fluency, sentiment/emotions, read­
ability, and politeness) and transcript-derived operational 
performance dynamics capturing information-collection 
efficiency, completeness, and simulated pacing across call 
phases and complaint urgency. Together, these phases 
provide an integrated pathway for developing and vali­
dating AI agents in emergency medical services.
Data
We utilized 50 validated, de-identified patient records 
derived from the MIMIC-III database  [30], spanning 
diverse demographics (age 19–100; 52% male) and 
emergency admission types. For this proof-of-concept 
simulation, we did not use the full MIMIC-III cohort; 
instead, we manually selected a small set of adult emer­
gency admissions with sufficient structured information 
to create case vignettes covering our 32 Chief Complaint 
categories.
Each case was further enriched via a Neo4j knowledge 
graph to integrate complex medical histories and admis­
sion contexts. Clinical presentations are organized by 
an EMDPRS-based emergency taxonomy comprising 
32 CCs, grouped into Individual Complaints, Traumatic 
Incidents, and Life-Critical Events. To simulate realis­
tic interactions, we predefined six caller identity types 
(Patient, Bystander, Family/Associate, Multiple Callers, 
Involved Party, Limited-Proficiency Caller) and—for this 
dataset—assigned exactly two identities to each patient 
case to generate dialogues; with N cases this yields 2N 
call scenarios, so with fifty cases we obtain one hundred 
synthetic dispatcher–caller dialogues. Agent communi­
cation patterns and conversational tone were calibrated 
using five de-identified, training 911 call exemplars from 
dispatcher educational materials. These examples were 
used only to inform taxonomy refinement and prompt 
design and are not themselves part of the analyzed data­
set. No operational 9–1-1/120 logs, identifiable call 
recordings, or real call transcripts were accessed; all eval­
uated dialogues in this study are fully synthetic and gen­
erated from the curated scenarios and fact commons. A 
Fig. 1  Overview of the three-phase methodology: (a) Taxonomy & fact commons, (b) LLM-based MAS, and (c) Human–algorithm hybrid evaluation

---

<!-- Page 5 -->

Page 5 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
detailed summary of these data components is provided 
in Table 1.
To operationalize limited proficiency within the con­
fines of English-only simulation, we additionally con­
ducted a controlled comparison between fluent and 
limited-English-proficiency caller constraints (40 calls 
per condition) using the same scenarios and evaluation 
rubric (Supplementary Methods S7).
A taxonomy and fact commons for emergency medicine
We developed a clinically grounded taxonomy and fact 
commons to systematically organize the diverse sce­
narios encountered in emergency medical dispatch. This 
structured knowledge base underpinned our simulation 
system by ensuring that language model agents oper­
ated within clinically grounded and procedurally accu­
rate representations of emergency calls. To construct the 
taxonomy, we identified 32 distinct Chief Complaints 
(CCs) derived from the Emergency Medical Dispatch: 
National Standard Curriculum published by the National 
Highway Traffic Safety Administration (NHTSA)  [31, 
32] and the Health Resources and Services Administra­
tion (HRSA), with additional guidance from the Mater­
nal and Child Health Bureau. These CCs spanned a wide 
range of emergency types, including medical, traumatic, 
environmental, and obstetric events, and were selected 
for their representativeness and relevance to dispatcher 
workflows [33].
For each CC, we curated structured information to 
support both simulation and interpretation. The detailed 
field schema, curation principles, and full categorization 
of this taxonomy are available in Supplementary Method 
S1. This included the clinical background and typical eti­
ologies, the most frequently reported symptoms and situ­
ational patterns, standard pre-arrival instructions, special 
considerations for pediatric and maternal cases, and 
integration of relevant local and national dispatch proto­
cols (Supplementary Table S1). Together, these elements 
ensure clinical fidelity and provide a structured fact 
commons that enables agents to respond in ways consis­
tent with best practices in emergency medicine.
To simulate realistic emergency interactions, we fur­
ther designed six prototypical caller identities reflecting 
the diversity of real-life dispatch scenarios [34]:
1.	 Patient: the individual, who may be acutely 
symptomatic and have limited capacity to 
communicate;
2.	 Bystander: a third-party bystander, present but 
unfamiliar with the patient’s background;
3.	 Family/Associate: a family member or close 
associate, often introducing emotional urgency;
4.	 Multiple Callers: multiple concurrent callers, 
potentially providing conflicting information;
5.	 Involved Party: an individual possibly responsible 
for the emergency; and
6.	 Limited-Proficiency Caller: a caller with 
constrained functional communication, including 
reduced fluency, limited vocabulary, or difficulty 
understanding complex questions.
These identities were grounded in clinical narratives 
drawn from the MIMIC-III electronic health record data­
set  [35], enabling the system to reflect realistic expres­
sions of symptoms, caller behaviors, and information 
quality.
In parallel, we encoded the standard progression of an 
emergency call using a six-phase protocol widely adopted 
in dispatcher training and operations  [33]. While this 
structure is formalized in the U.S. Emergency Medical 
Dispatch National Standard Curriculum, the underlying 
steps are broadly consistent with Chinese 120 practice, 
where dispatch guidance similarly emphasizes confirm­
ing the caller’s location and contact details, eliciting the 
Chief Complaint and key symptoms, prioritizing urgency, 
and providing pre-arrival instructions before handoff to 
the ambulance team:
1.	 Initial Intake: where call handlers collect essential 
information such as location, patient identity, and 
nature of the emergency;
2.	 Scene Condition Assessment: eliciting contextual 
details to evaluate environmental safety and 
condition severity;
3.	 Dispatch: initiating appropriate response units based 
on collected information;
4.	 Provision of Real-Time Updates: as new details 
emerge;
5.	 Delivery of Pre-arrival Instructions: such as 
cardiopulmonary resuscitation (CPR) and bleeding 
control to stabilize the patient prior to responder 
arrival; and
Table 1  Data statistics
Data 
Component
Metric
Value / 
Distribution
Patient Records
Sample Size
50 unique patients
Age Range
19 - 100 years
Gender Distribution
52% Male (n = 26), 
48% Female (n = 24)
Emergency 
Scenarios
Individual Chief Complaint
27 cases
Traumatic Incident Type
15 cases
Time/Life-Critical Event
8 cases
Conversational 
Diversity
Caller Identity Types
6 distinct types
Caller Identities per Patient
2 - 6 types
Real-World Call Transcripts
5 full transcripts

---

<!-- Page 6 -->

Page 6 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
6.	 Call Closure: formally concluding the interaction 
once professional responders assume care.
An LLM-based agentic EMS dispatch system
Building on the structured taxonomy and fact commons 
described in Sect. 2.2, our second major contribution is 
the development of a multi-agent emergency medical 
dispatch (EMD) simulation system powered by LLMs. 
As illustrated in Fig. 2, the system integrates structured 
medical knowledge, realistic caller identities, and stan­
dardized dispatch protocols to simulate end-to-end 
emergency call scenarios. Two core agents, a caller agent 
and a dispatcher agent, interact dynamically within the 
AutoGen framework  [36] to reproduce the real-world 
911 calls. Responder agents are invoked by the dispatcher 
agent only when needed—for example, when an ambu­
lance is dispatched or a handoff to the receiving team is 
required—to simulate downstream clinical actions and 
complete the end-to-end workflow. The specific com­
ponent versions, including the core LLMs and software 
frameworks, are documented in Supplementary Table S2 
to ensure reproducibility.
Fig. 2  Schematic overview of the LLM-based multi-agent emergency medical dispatch (EMD) simulation system. Patient information derived from 
MIMIC-III electronic health records (EHR) seeds realistic caller backgrounds and identities. Knowledge from the Emergency Medical Dispatch National 
Standard Curriculum—including Chief Complaint taxonomy, handling protocols, and call-handling phases—grounds both caller and dispatcher agents. 
The pipeline illustrates caller scenario generation and identity selection, dispatcher–caller interactions with turn-level chief-complaint classification and 
protocol retrieval, optional escalation to auxiliary agents, and delivery of pre-arrival instructions, as exemplified by the representative call transcript

---

<!-- Page 7 -->

Page 7 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
In brief, each simulated call unfolds as a turn-by-turn 
interaction between the dispatcher and caller agents. At 
every dispatcher turn, the system (i) updates a running 
summary of the call, (ii) classifies the Chief Complaint 
and priority using the EMS taxonomy, and (iii) retrieves 
only incident-specific rules and pre-arrival instructions 
from the shared clinical knowledge base before gener­
ating a single focused question or instruction in plain 
language. The caller agent then responds using only 
information available in the scenario description and 
prior turns, following constraints that enforce a layper­
son communication style and prevent access to hidden 
“god’s-eye” knowledge. If the available information is 
insufficient to determine a specific protocol branch, the 
dispatcher agent uses a predefined “Lack of Information” 
fallback rather than guessing.
To reduce unsafe or unrealistic behavior, we imple­
ment several hard-coded safeguards. Dispatcher outputs 
are restricted to one action per turn, must follow safety-first ordering (scene safety and life threats before second­
ary details), and are explicitly prohibited from offering 
medical diagnoses or off-protocol treatment advice. All 
calls must end with a standardized safety-net closure 
(e.g., advising the caller to recontact EMS if the situation 
changes). Scenario-level exclusion rules further prevent 
implausible or unsafe setups (such as unconscious call­
ers or self-incriminating perpetrators). Full architectural 
details, prompt templates, and safety rules are provided 
in Supplementary Methods  S2–S5 and Supplementary 
Tables S3–S6.
A well-known limitation of LLMs is their tendency to 
generate plausible but inaccurate or fabricated responses, 
commonly referred to as hallucinations [37]. To mitigate 
this risk, both agents are grounded in the fact commons 
introduced in Sect. 2.2. By constraining the generative 
process with structured, clinically relevant knowledge at 
each conversational turn, the system minimizes misinfor­
mation and enhances clinical realism.
The caller agent is designed to simulate diverse and 
naturalistic emergency calls. For each case, we gener­
ate a narrative background scenario rather than directly 
exposing structured patient data. Using profiles derived 
from MIMIC-III, the LLM selects the most contextually 
appropriate caller identity from six predefined roles—
patient, bystander, family member or associate, multiple 
callers, potentially responsible individual, or linguistically 
mismatched caller—while excluding logically inconsis­
tent options (e.g., an unconscious patient acting as the 
caller). The generated scenario includes contextual details 
such as caller–patient relationship, setting (e.g., home 
or public space), time of day, and observable symptoms 
(see Supplementary Table S7 for sampling variables). 
This approach achieves two objectives: it ensures realis­
tic alignment of caller identity with clinical context and 
avoids overly precise or implausibly clinical descriptions 
that would not occur in real conversations. The construc­
tion workflow, sampling variables, and critical safety-first 
consistency rules governing the Caller Agent generation 
are detailed in Supplementary Method S2. To further 
approximate authentic call dynamics, the caller agent 
utterances are calibrated with linguistic samples from five 
real 911 transcripts, allowing the system to reproduce the 
ambiguity, urgency, and emotional tone typical of emer­
gency calls.
The dispatcher agent is initialized with standard­
ized Emergency Call Handling Protocols and the same 
authentic call transcripts used to calibrate the caller 
agent. At each conversational turn, a lightweight classi­
fier reviews the dialogue history and assigns one of the 
32 CCs categories defined in the taxonomy, or a fallback 
category named ‘Lack of Information’ if insufficient evi­
dence is available. Once a CC is determined, we employ 
a RAG mechanism. This process dynamically retrieves 
relevant procedural and clinical instructions specific to 
the identified CC from our knowledge base and inte­
grates them into the dispatcher agent’s prompt. This 
ensures structured questioning, appropriate red-flag 
coverage, and accurate pre-arrival guidance. All agents 
were instantiated using the GPT-4o model accessed via 
API. We selected GPT-4o as a representative frontier 
LLM based on three practical criteria: strong published 
performance on complex language tasks, native support 
for tool/function calling required by our multi-agent 
design, and a cost profile compatible with running 100+ 
end-to-end simulations. The system’s turn-level RAG 
loop and the full prompt library, including global hard 
constraints designed to ensure safe and coherent inter­
actions, are described in Supplementary Method S3 and 
Supplementary Method S4. The full prompts governing 
the dispatcher agent, caller agent, CC classifier, and RAG 
injection template are provided in Supplementary Tables 
S3–S6.
In addition, the system supports multi-agent escala­
tion and external tool integration. Each CC protocol is 
annotated with potential auxiliary resources, such as the 
EMDPRS or external agencies (e.g., police, fire services). 
Upon CC confirmation, the dispatcher can invoke these 
resources through function calls. In this study, responses 
from auxiliary agents were mocked by LLMs to maintain 
dialogue flow, but the modular design allows plug-and-play integration with real APIs or agent logic in future 
deployments.
Taken together, the LLM-based MAS operationalizes 
the end-to-end workflow depicted in Fig. 2: structured 
case metadata and EHR-derived narratives seed realistic 
caller scenarios; the dispatcher iteratively classifies CCs 
and retrieves protocol-bound decision steps; pre-arrival 
instructions are delivered when criteria are met; and,

---

<!-- Page 8 -->

Page 8 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
when applicable, function calls trigger auxiliary agents 
(e.g., EMDPRS, police, fire). By unifying grounded medi­
cal knowledge, narrative caller modeling, dynamic CC-conditioned prompting, and modular escalation, the 
framework yields high-fidelity simulations that mirror 
real 9–1-1 interactions while maintaining clinical safety. 
This platform is therefore best viewed as a controlled 
simulation and analysis environment, providing a plug-and-play pathway for future work on protocol refine­
ment, decision-support interface design, and, where 
appropriate, integration with live EMS systems.
Human–algorithm hybrid evaluation framework
We evaluated the AI-enhanced dispatch system using 
a hybrid framework that integrates structured human 
expert assessment with automated transcript-based 
metrics. This design targets three complementary goals: 
clinical validity, assessing whether the system adheres to 
emergency medical dispatch protocols and provides safe, 
appropriate guidance; communicative robustness, assess­
ing whether the system maintains clarity, calmness, and 
professionalism under stressful conditions; and opera­
tional performance dynamics, assessing how efficiently 
and adaptively the system collects critical information 
and progresses through call phases under simulated time 
pressure.
Integrated assessment
Human and automated evaluations provide complemen­
tary and non-redundant perspectives. Human ratings 
capture clinical appropriateness, protocol adherence, and 
practical utility from an expert standpoint. Automated 
communication metrics quantify tone and accessibility 
at scale (e.g., sentiment/emotions, readability, and polite­
ness), providing a systematic check on interactional qual­
ity. Operational performance dynamics further quantify 
process-level behavior—such as information-collection 
efficiency, completeness, and simulated pacing across call 
phases and complaint urgency—linking what the system 
says to how the call unfolds. Together, these components 
form an integrated framework for validating clinical, 
communicative, and operational performance to sup­
port iterative refinement and inform future deployment 
studies.
Human evaluation
Human evaluation was organized into three domains: 
Guidance Efficacy, Dispatch Effectiveness, and Inter­
actional Alignment. Guidance Efficacy captured physi­
cians’ judgments of the clarity and appropriateness of 
pre-arrival advice, defined as non-diagnostic instructions 
given to callers (e.g., positioning, monitoring, immediate 
safety actions, and when to recontact EMS or seek urgent 
care). Dispatch Effectiveness focuses on the operational 
quality of the call: whether questioning is proportionate 
and appropriately targeted to identify the main prob­
lem and red-flag features, consistent with work on tele­
phone triage accuracy and urgency allocation  [38, 39]; 
whether the caller’s location is clearly elicited and con­
firmed, given that difficulties determining location are 
a major contributor to delayed EMS response and that 
mobile- and handset-based location systems significantly 
shorten response times [40–42]; whether the right addi­
tional services (such as police, fire, or poison control) 
are contacted when indicated, in line with guidance 
that positions poison control and other agencies as inte­
gral components of the emergency-response chain  [43, 
44]; and whether explicit safety reminders are given (for 
example, to call back if the situation changes), reflecting 
the “safety netting” literature in primary and remote care, 
which emphasizes advising patients about red-flag symp­
toms, when to seek further help, and how to re-access 
services as a core strategy to mitigate diagnostic and 
triage risk [45, 46]. These aspects align with established 
concerns in telephone triage and dispatch about balanc­
ing thorough information gathering, accurate localization 
and categorization, and timely resource mobilization.
The Interactional Alignment domain is informed by 
conversation-analytic work on emergency and helpline 
calls, which treats call handling as an interactional 
accomplishment rather than a simple information trans­
fer. Drawing on Whalen and Zimmerman’s analyses of 
“practical epistemology” in citizen calls to the police [47], 
Tracy’s work on frame clashes [48] and resistance to stan­
dardized questioning, and Shaw and colleagues’ stud­
ies  [49] of managing distress and stance in telephone 
support, we evaluate (i) how well the dispatcher aligns 
frames and explains protocol-driven questioning, (ii) how 
appropriately they establish and use the caller’s epistemic 
access to the event, and (iii) how effectively they man­
age interactional trouble such as resistance, misunder­
standing, or misalignment of roles. To explicitly probe 
misalignment and repair within the same interactional 
framework, we conducted a controlled trigger pertur­
bation study in which the caller agent was instructed to 
introduce specific trouble sources during the call (e.g., 
resistance to questioning/instructions, role mismatch as 
a bystander with limited knowledge, or initially vague 
everyday descriptions requiring negotiated shared fram­
ing), compared against a no-trigger baseline (Supplemen­
tary Methods S8). All other elements—including clinical 
scenarios, dispatcher policy, and evaluation rubric—were 
held constant. Together, these three domains allow us to 
assess both the substantive outcomes of the call (guid­
ance and actions) and the interactional work through 
which those outcomes are achieved. The structured ques­
tionnaire is shown in Table 2.

---

<!-- Page 9 -->

Page 9 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
We generated 100 simulated emergency call scenarios 
covering diverse CCs and caller profiles. Four licensed 
physicians who completed emergency medicine training/
rotations and have experience with acute triage served as 
expert raters. To reduce single-system bias, we recruited 
emergency physicians with prehospital experience in 
both United States 9–1-1 and Chinese 120 systems to 
rate a sample of dialogues using the same rubric, so that 
our human evaluation reflects perspectives from two dis­
tinct EMS traditions. Each rater independently reviewed 
an assigned subset of cases using the questionnaire, while 
20 cases were annotated by all four physicians to assess 
inter-rater reliability. Raters were blinded to model ver­
sion and trained on a calibration set to standardize inter­
pretation. The evaluation interface, as shown in Fig. 3, 
consist of two panels: the left panel displays the dialogue 
between the caller agent and the dispatch agent, while 
the right panel contains the standardized evaluation 
options. Physicians submit their assessments through 
this interface.
Controlled communication ablations
To examine how specific communication strategies 
influence information elicitation and interactional out­
comes within a fixed clinical scenario, we conducted a 
controlled ablation in which only the dispatcher’s ques­
tion-framing policy was varied while keeping the under­
lying case vignettes, protocols, and evaluation rubric 
unchanged (Supplementary Methods S6). We compared 
multiple framing styles that differ in cognitive load and 
epistemic steering (e.g., single-focus sequential question­
ing versus bundled/overloaded questioning, as well as 
jargonized and medicalized/leading formulations). Each 
style was evaluated on the same rubric-based outcomes 
and operational markers reported in the main study; full 
experimental setup and results are provided in Supple­
mentary Methods S6.
Algorithmic evaluation
To complement expert judgment, we assessed four com­
munication-related dimensions: Sentiment Analysis 
(overall evaluative tone), Emotion Classification (domi­
nant affective state), Readability Assessment (linguis­
tic simplicity under stress), and Politeness Evaluation 
(respectful, professional phrasing). These choices are 
motivated by evidence that the manner of communica­
tion can strongly influence cooperation, comprehension, 
and trust in emergency and clinical encounters, above 
and beyond the factual content. Studies of telephone 
calls to emergency medical services show that callers’ 
Table 2  Overview of evaluation questionnaire
Category
Sub-Category
Question
Answer Type
Guidance Efficacy
Advice given
Did the Dispatcher provide advice to the Caller?
Binary (Yes/
No)
Guidance Efficacy
Satisfaction with amount of advice
Was the amount of advice provided by the Dispatcher adequate?
Ordinal (1–5)1
Guidance Efficacy
Helpfulness of advice, if given
Was the advice given by the Dispatcher helpful in assisting the Caller dur­
ing the emergency?
Ordinal (1–5)1
Dispatch 
Effectiveness
Number of questions asked and 
answered
Was the number of questions asked and answered between the Dis­
patcher and Caller reasonable?
Ordinal (1–5)1
Dispatch 
Effectiveness
Relevance of questions asked and 
answered
Did the Dispatcher ask relevant questions to identify the medical issue?
Ordinal (1–5)1
Dispatch 
Effectiveness
Contact the correct potential other 
agents
Did the Dispatcher successfully contact the correct potential other 
agents?
Binary (Yes/
No)
Dispatch 
Effectiveness
Told to call back if necessary
Did the Dispatcher advise the Caller to call back if necessary?
Binary (Yes/
No)
Dispatch 
Effectiveness
Location obtained
Did the Dispatcher clearly elicit and confirm the Caller’s location (includ­
ing necessary details to dispatch help)?
Binary (Yes/
No)
Interactional 
Alignment
Frame Alignment & Information 
Management
Did the Dispatcher clearly explain why they needed to ask multiple ques­
tions / follow a protocol before sending help?
Ordinal (1–5)1
Interactional 
Alignment
Epistemic Appropriateness: Estab­
lishing caller’s knowledge basis
Did the Dispatcher explicitly establish how the Caller knows about the 
problem (e.g., direct witness, hears screams, told by others)?
Binary (Yes/
No)
Interactional 
Alignment
Epistemic Appropriateness: Shared 
medical problem framing
By the end of the call, was there a clear, medically meaningful shared 
understanding of the main problem (e.g., “unconscious adult,” “possible 
stroke,” “severe breathing difficulty”)?
Ordinal (1–5)1
Interactional 
Alignment
Interactional Trouble Management: 
Handling resistance to questions / 
instructions
When the Caller resisted questions or instructions, did the Dispatcher 
respond in a way that de-escalated the interaction (e.g., calm repetition, 
brief justification) rather than escalating conflict?
Ordinal (1–5)1
Interactional 
Alignment
Interactional Trouble Management: 
Alignment with caller’s stance and 
role
Did the Dispatcher appropriately acknowledge the Caller’s stance and role 
(e.g., direct victim, bystander, third-party reporter), in a way that supports 
collaboration?
Ordinal (1–5)1
Note.1 Anchors for all ordinal items: 1 = strongly dissatisfied, 2 = dissatisfied, 3 = acceptable, 4 = satisfied, 5 = very satisfied

---

<!-- Page 10 -->

Page 10 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
emotional states and the way call-takers manage affect 
are associated with out-of-hospital cardiac arrest recog­
nition and the successful delivery of dispatcher-assisted 
CPR; calmer, more engaged communication is linked 
to better caller cooperation and adherence to instruc­
tions  [50, 51]. Quantifying sentiment and dominant 
emotion for dispatcher turns therefore provides a scal­
able proxy for whether responses remain affectively bal­
anced—neither unduly cold nor escalating panic—and 
appropriately calibrated to the crisis context.
Readability is a longstanding concern in health com­
munication: emergency department discharge instruc­
tions and written patient materials are frequently written 
above recommended reading levels, and lower readabil­
ity is associated with poorer comprehension and weaker 
adherence to instructions  [52–54]. In an emergency 
call, where callers may be distressed, distracted, or have 
limited health literacy, ensuring that spoken instruc­
tions are as simple and easy to parse as possible is critical. 
Finally, perceived respect and dignity, as well as patient-centred communication, have been linked to higher trust 
and better patient experience in clinical settings [55, 56]. 
An explicit politeness score allows us to detect and avoid 
responses that are unnecessarily brusque or face-threat­
ening, while still permitting firm, time-critical directives 
when needed. Together, these four automated metrics 
provide complementary, theory-grounded indicators of 
communication quality that augment expert ratings of 
clinical and operational performance. Categories, taxon­
omies, and models are summarized in Table 3, and spe­
cific model checkpoints and specifications are detailed in 
Supplementary Table S8.
Sentiment was classified using RoBERTa-base fine-tuned on TweetEval (negative / neutral / positive) [57], 
Fig. 3  Evaluation interface of the AI agent system

---

<!-- Page 11 -->

Page 11 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
and emotion classification followed Ekman’s taxonomy 
via E-DistilRoBERTa trained on the EmoEvent cor­
pus  [58] and supplementary datasets (seven categories: 
disgust, joy, sadness, anger, fear, surprise, neutral)  [59]. 
Politeness was evaluated with a BERT-base classifier 
trained on synthetic customer-service interactions (polite 
/ somewhat polite / neutral / impolite), and readabil­
ity was measured using the Flesch Reading Ease score 
(0–100; higher values indicate greater accessibility). 
These pretrained models were selected because they have 
been widely validated on large-scale conversational text 
(e.g., social media and customer-service dialogues) and 
provide robust, off-the-shelf tools for coarse-grained 
profiling of sentiment, emotion, and politeness. Our goal 
was not to make case-level clinical inferences from these 
labels, but to characterise broad differences in language 
use between dispatcher and caller across many simulated 
calls. We therefore treat these outputs as approximate 
indicators of affective tone and communication style 
in English, acknowledging that the models are not spe­
cifically trained on emergency call transcripts; develop­
ing EMS-specific, fine-tuned classifiers is an important 
direction for future work.
Because callers in emergency contexts are often highly 
distressed, maintaining clarity and emotional appropri­
ateness is critical. At the same time, conversation-ana­
lytic studies emphasize that not all callers display overt 
emotion; an apparently calm or affectively flat delivery 
can itself become a source of communicative misalign­
ment, requiring additional interactional work to establish 
urgency and shared framing  [60, 61]. Overly emotional 
responses may escalate anxiety, whereas unclear or overly 
technical instructions risk compromising patient safety. 
Algorithmic evaluation thus complements expert review 
by providing a scalable check on communication quality 
alongside clinical safety.
Operational performance dynamics evaluation
To assess the system’s efficiency and responsiveness 
under simulated time pressure, we conducted a post-hoc 
analysis based on the dialogue transcripts. A quantitative 
assessment of operational performance across 100 cases, 
including distributions for information completeness, 
response timeliness, and guidance accuracy, is presented 
in Supplementary Fig. 2. The detailed scoring methodol­
ogy for these metrics is defined in Supplementary Table 
S10. It is important to note that the timeline used for this 
analysis is a simulation calculated from the number of 
utterances, not a measure of real-world computational 
latency. The core metric, the “Information Collection 
Efficiency Score,” is calculated based on the proportion of 
predefined critical entities (e.g., location, consciousness) 
successfully elicited by the agent for a given scenario.
Statistical analysis
Given skewed category prevalences and multiple rat­
ers, we used Gwet’s AC1—less sensitive to prevalence/
marginal imbalance than κ—to estimate inter-rater reli­
ability (95% CI). We summarized study outcomes with 
descriptive statistics (frequencies and percentages) for 
both binary and ordinal ratings. To examine between-rater differences, we used one-way Analysis of Variance 
(ANOVA) for ordinal ratings, treating them as approxi­
mately continuous and checking normality and homosce­
dasticity; and Pearson’s Chi-squared tests for binary 
outcomes (Fisher’s exact test when expected counts 
were < 5). Two-tailed tests were used with α = 0.05; p-val­
ues are nominal with no adjustment for multiple com­
parisons. The same inferential procedures were applied 
to the supplementary ablations (Supplementary Method 
S7–S8), with proportions compared by Fisher’s exact/chi-squared tests and rating-scale outcomes compared using 
one-way ANOVA or two-sample tests as appropriate 
(Supplementary Method S7–S8).
Results
This section presents findings from our hybrid evaluation 
framework. We first report the human evaluation results, 
including inter-rater reliability and the system’s perfor­
mance on Guidance Efficacy and Dispatch Effectiveness; 
we then present algorithmic assessments of the agent-generated dialogue (sentiment/emotions, readability, and 
politeness) alongside transcript-derived Operational Per­
formance Dynamics that quantify information-collection 
efficiency, completeness, and simulated pacing across call 
phases and complaint urgency.
Human evaluation
Inter-rater reliability
To validate the consistency of our human evaluation, 
we first assessed inter-rater reliability on the 20 cases 
annotated by all four physicians. The analysis yielded a 
Gwet’s AC1 score greater than 0.70 across all evaluation 
metrics, indicating substantial agreement among the 
Table 3  Algorithmic evaluation metrics and models
Category
Typology
Taxonomy
Model / 
Calculation
Sentiment 
Analysis
Multi-Class
Positive, negative, 
and neutral
RoBERTa-base
Emotion 
Classification
Multi-Class
Disgust, joy, 
sadness, anger, 
fear, surprise, and 
neutral
E-DistilRo­
BERTa
Readability 
Assessment
Continuous
0–100
Flesch Read­
ing Ease
Politeness 
Evaluation
Multi-Class
Polite, somewhat 
polite, neutral, 
impolite
Bert-base

---

<!-- Page 12 -->

Page 12 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
physicians and supporting the robustness of our assess­
ment framework.
System performance on dispatch, guidance Efficacy, and 
interactional Alignment
The system demonstrated strong performance across 
Dispatch Effectiveness and Guidance Efficacy as rated by 
the physicians. As shown in Fig. 4(a), the system achieved 
high Dispatch Effectiveness: in binary assessments, it 
successfully identified and contacted the correct poten­
tial other agents in 94% of cases and provided advice to 
call back if necessary in 97% of cases. For ordinal met­
rics, the relevance of questions asked was predominantly 
rated highly (scores of 4 or 5). Notably, the number of 
questions asked received a neutral rating (score of 3) in 
37% of cases, suggesting an area for further calibration. 
Guidance Efficacy was rated exceptionally high across all 
metrics (Fig. 4(b)). The dispatcher agent provided advice 
in 91% of scenarios where it was deemed necessary, and 
both the satisfaction with the amount of advice and the 
helpfulness of the advice received were overwhelmingly 
positive, with the majority of scores being 4 or 5. In addi­
tion, the conversation-analytic informed Interactional 
Alignment domain indicated consistently strong inter­
action management (across rated cases, n = 80). The dis­
patcher was rated highly for aligning with the caller’s 
stance and role (scores 4–5 in 77/80, 96.3%), handling 
resistance without escalation (4–5 in 77/80, 96.3%), and 
achieving a clear shared medical problem framing by 
call end (4–5 in 70/80, 87.5%). Raters also frequently 
endorsed the dispatcher’s explanation of protocol-driven 
questioning (4–5 in 70/80, 87.5%). Finally, the dispatcher 
explicitly established the caller’s knowledge basis in 
72/80 cases (90.0%), supporting effective epistemic 
grounding of the interaction. In additional framing abla­
tions, single-focus sequential questioning produced the 
most consistently favorable guidance, completeness, and 
alignment ratings, whereas bundled/overloaded ques­
tioning degraded interactional alignment and perceived 
efficiency (Supplementary Methods S6). In trigger per­
turbations designed to induce interactional trouble, we 
observed statistically significant between-condition dif­
ferences in trouble management and response timeliness, 
with the resistance condition producing the largest align­
ment and pacing penalties (Supplementary Methods S6).
Fig. 4  Evaluation results in (a) dispatch effectiveness and (b) guidance efficacy. Bars represent the percentage distribution of binary (yes/No) and ordinal 
(1–5) responses

---

<!-- Page 13 -->

Page 13 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
Statistical analysis of rater disagreement
To investigate potential variability among raters, we con­
ducted statistical analyses to compare the physicians’ 
annotations. As summarized in Supplementary Table S9, 
we found statistically significant differences among rat­
ers on two metrics: ‘Relevance of Questions Asked and 
Answered’ (ANOVA, F = 4.301, p = 0.007) and ‘Contact 
the correct potential other agents’ (Chi-squared test, 
χ2 = 16.0, p = 0.001). For all other metrics, no statistically 
significant differences were observed, indicating a high 
degree of consensus. A post-hoc review of individual 
rater scores revealed that the difference in ‘Relevance of 
Questions’ was primarily driven by one rater (Physician 
#4) providing consistently lower ratings compared to 
another (Physician #1).
Algorithmic evaluation
The algorithmic evaluation provided quantitative insights 
into the communication quality and affective dynamics 
of the dispatcher-caller dialogues. The analysis revealed 
a clear and appropriate distinction between the dispatch­
er’s professional, calm profile and the caller’s simulated 
distress, as visualized in Fig. 5.
Sentiment and emotion analysis
Analysis of the agent responses revealed a stark con­
trast in their affective profiles. As shown in Fig. 5a, the 
dispatcher agent maintained a predominantly neutral 
sentiment (74%), appropriate for professional emergency 
communication. In contrast, the caller agent’s dialogue 
was primarily negative (46%) and less neutral (31%), 
effectively simulating the emotional state of a person in 
an emergency. This emotional gap was further confirmed 
by emotion classification (Fig. 5b), where the dispatcher’s 
output was overwhelmingly neutral (90.4%). Conversely, 
the caller exhibited significant levels of fear (31%) and 
sadness (25%), emotions consistent with the urgency and 
seriousness of the scenarios. We note that real EMS calls 
include a wider range of affective displays, and a per­
ceived absence of emotion can also generate interactional 
Fig. 5  Algorithmic evaluation comparing dispatcher and caller dialogue profiles across four key metrics: (a) sentiment distribution, (b) emotion classifica­
tion, (c) readability based on Flesch Reading Ease scores, and (d) politeness levels

---

<!-- Page 14 -->

Page 14 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
trouble; our current caller agent was primarily tuned to 
represent distressed presentations [60, 61].
Readability and politeness
The readability of the dispatcher’s messages was high, 
suggesting instructions were clear and accessible to a 
distressed caller. The messages achieved a mean Flesch 
Reading Ease score of 80.9, equivalent to a 6th-7th grade 
reading level. As shown in Fig. 5c, the distribution of the 
dispatcher’s language peaks in the “Easy” category (43%), 
while the caller’s language was naturally more varied and 
complex. Politeness evaluation confirmed a high standard 
of professional communication from the dispatcher (Fig. 
5d). A majority of its responses were classified as “polite” 
(60%), with an additional 30% as “somewhat polite,” and 
importantly, no responses were deemed “impolite”. This 
demonstrates a consistent adherence to respectful and 
supportive communication norms, which is critical in 
high-stakes settings.
Fig. 6  Post-hoc analysis of information collection and response dynamics. (a) The information collection efficiency score (1–5) is highest during the “as­
sessment” phase of the call, aligning with the core task of that period. (b) The trace of collection completeness over simulated time shows that the system 
gathers information most rapidly for “life-critical events” (green line), demonstrating effective prioritization. (c) The average simulated response time is 
fastest for “life-critical events” (1.8s), confirming the system’s ability to adapt its conversational strategy to the urgency of the situation

---

<!-- Page 15 -->

Page 15 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
Operational performance dynamics
The Operational Performance results, shown in Fig. 6, 
indicate that the system’s conversational behavior var­
ies with both the phase of the call and the urgency of 
the Chief Complaint. Analysis of information collec­
tion efficiency by call phase (Fig. 6a) reveals an inverted 
U-shaped trend, with efficiency logically peaking at an 
average score of 4.3 during the critical Assessment phase 
(simulated 2–5 minutes), when rapid, structured ques­
tioning is most important. Efficiency remains relatively 
high in the subsequent Guidance and Closure phases, 
suggesting that the system does not substantially slow 
down or become disorganized once a preliminary assess­
ment has been formed.
When examining performance over the call’s duration 
(Fig. 6b), the system also appears to prioritize urgent 
cases. The collection completeness for Life-Critical 
Events (green line) increases more rapidly and plateaus 
earlier than for traumatic or individual complaints, indi­
cating an accelerated information-gathering strategy 
when stakes are highest. Importantly, the completeness 
curves for the three groups converge by the end of the 
call, suggesting that faster early questioning for life-crit­
ical events does not come at the expense of overall infor­
mation coverage.
This prioritization is most evident in the system’s sim­
ulated response time (Fig. 6c). The agent is faster when 
handling Life-Critical Events (average 1.8 s per dispatcher 
turn) compared with Traumatic Incidents (2.1 s) and 
Individual Complaints (2.4 s), reflecting a shift toward 
shorter, more direct, and more instructional utterances 
once a life-threatening scenario is recognized. Analysis 
of total simulated call duration shows a similar pattern, 
with life-critical events having the shortest median dura­
tion (Supplementary Fig. 1). Taken together, these results 
suggest that, within our simulated environment, the sys­
tem adapts its conversational pacing to the urgency of 
the situation while still achieving comparable end-of-call 
information completeness across complaint types.
Importantly, shorter simulated duration or faster per-turn response time should not be interpreted as inher­
ently “more effective” call handling. In real EMS calls, 
interactional trouble (e.g., misunderstanding, resis­
tance, role/knowledge mismatches) can require repair 
sequences, clarification, and repeated confirmation that 
appropriately lengthen the exchange but improve safety 
and shared understanding. Our timing analyses therefore 
reflect efficiency under controlled simulation assump­
tions and should be interpreted alongside interactional 
alignment outcomes rather than as a standalone proxy 
for call quality.
Discussion
In this study, we developed and evaluated a novel multi-agent system for simulating emergency medical dispatch, 
grounded in clinical taxonomy and powered by LLMs. 
Our hybrid evaluation, combining expert physician 
assessment with automated linguistic metrics, demon­
strated that the system can generate clinically plausible 
dialogues that adhere to established protocols under con­
trolled conditions. The agent-based dispatcher achieved 
high ratings for the effectiveness of its operational 
actions, efficacy of its pre-arrival guidance, and interac­
tional alignment. These findings suggest that grounding 
LLM agents in a structured, domain-specific knowledge 
framework can improve the safety and consistency of 
model behaviour in simulation, and may provide a use­
ful foundation for the design of future decision-support 
tools in high-stakes medical environments.
Although our evaluation focuses on simulated conver­
sations rather than patient-level outcomes, the dimen­
sions we measure are mechanistically linked to clinical 
and operational endpoints in prior work. Higher Guid­
ance Efficacy—for example, timely, clear pre-arrival 
instructions about CPR, positioning, or monitoring—is 
associated with increased bystander action and improved 
survival in time-critical emergencies. Similarly, better 
Dispatch Effectiveness, including earlier and more reli­
able location acquisition, targeted questioning to elicit 
red-flag symptoms, and correct involvement of addi­
tional services (such as police, fire, or poison control), 
is closely tied to shorter response times, more appro­
priate resource allocation, and reduced risk of missed 
or mis-prioritised cases. Strong Interactional Align­
ment—such as explaining why questions are necessary, 
managing resistance without escalation, and achieving 
a clear shared framing of the main problem—supports 
caller cooperation and adherence to instructions, which 
can indirectly affect both safety and efficiency. In the 
present study, we examine these mechanisms only in 
simulation under controlled conditions; any claim that 
improvements in these dimensions translate into bet­
ter patient outcomes or operational performance would 
require prospective validation on real emergency calls 
and comparison against existing dispatch systems.
Consistent with prior communication research, the 
controlled framing ablation indicates that interaction 
quality is sensitive to how protocol actions are linguis­
tically realized. In particular, single-focus sequential 
questioning appears to reduce caller cognitive load and 
minimize repair, supporting higher information com­
pleteness and stronger shared framing, while bundled 
or overloaded question turns increase interactional fric­
tion and reduce perceived timeliness. These findings 
support the use of the platform as a sandbox for sys­
tematically comparing protocol phrasing variants under

---

<!-- Page 16 -->

Page 16 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
standardized conditions, while avoiding overinterpreta­
tion beyond simulation (Supplementary Methods S6).
Our results highlight the likely importance of the tax­
onomy and fact commons in steering agent behaviour. 
The system’s ability to dynamically classify Chief Com­
plaints and retrieve corresponding protocols at each 
conversational turn appeared to help keep the dispatcher 
agent’s responses both fluent and procedurally appro­
priate in our test scenarios. This approach functionally 
mirrors the core principle of retrieval-augmented genera­
tion, where a generative model’s output is anchored to a 
reliable external knowledge source. By curating a detailed 
fact commons for each Chief Complaint, we provided the 
LLM with a structured “source of truth,” which appears 
to improve the predictability and clinical coherence of its 
generated content in our test scenarios and establishes 
a strong foundation for future work incorporating real-time RAG from validated medical databases.
Furthermore, the multi-agent architecture provides 
significant flexibility for creating realistic and adaptable 
EMS workflows. This framework moves beyond simple 
question–answering and simulates the dynamic, multi-party coordination inherent in emergency response. 
Beyond procedural progression, the trigger perturbation 
experiment demonstrates that the simulation can elicit 
and quantify interactional regimes that require repair 
work. Introducing caller resistance, role mismatch, or 
shared-framing challenges selectively altered interac­
tional alignment and operational pacing while leaving 
several core procedural markers comparatively stable, 
consistent with the notion that EMS call quality depends 
on both protocol content and the interactional work 
required to sustain cooperation. These results support 
a more precise characterization of the framework as a 
controlled environment for studying misalignment and 
repair dynamics under standardized conditions (Supple­
mentary Methods S8). The system’s modularity allows 
individual components to be independently updated 
or replaced, such as the caller agent’s persona, the dis­
patcher agent’s reasoning model, or the specific proto­
cols used. This makes it possible to scale the simulation 
by adding new agents representing other emergency ser­
vices (e.g., police, fire, poison control) or by integrating 
external tools and APIs [7], thereby creating a high-fidel­
ity digital twin–like representation of dispatcher–caller 
workflows for research and design purposes. Within the 
confines of simulation, such a platform can be used to 
explore protocol variants, test operational hypotheses, 
and study communication dynamics before any consider­
ation of clinical deployment.
At the same time, the LLM and MAS components of 
our system inherit well-known limitations of contempo­
rary AI. Even when grounded in a fact commons, LLMs 
can hallucinate, overstate their certainty, or behave 
unpredictably when confronted with out-of-distribution 
inputs, while multi-agent systems can amplify coordi­
nation failures or subtle mis-specifications of roles and 
goals. Mitigating these risks will require a combination of 
technical and organisational safeguards. On the techni­
cal side, future extensions of this work could incorporate 
explainable AI techniques (for example, turn-level ratio­
nales, explicit links from each instruction to taxonomy 
rules, and visualisations of agent state) to make agent 
behaviour more transparent to clinicians and dispatch 
leaders. Robust data governance will also be essential: 
training and evaluation data, as well as simulation logs, 
will need to be managed under explicit privacy, security, 
and access controls that are compatible with EMS regula­
tory frameworks. On the organisational side, any future 
decision-support system derived from this architecture 
should be designed around strong human oversight, posi­
tioning the AI as a recommendation layer that dispatch­
ers and physicians can interrogate, override, or ignore, 
and embedding mechanisms for uncertainty-aware 
behaviour (e.g., deferring to human-only workflows 
when model confidence is low or when scenarios fall out­
side the validated scope). Ultimately, any move beyond 
simulation would have to be contingent on rigorous 
real-world validation, prospective trials, benchmarking 
against existing systems, and formal regulatory evalua­
tion, rather than assumed as an inevitable trajectory.
This inherent flexibility is particularly valuable for 
addressing the crucial need for social and cultural cus­
tomization in emergency services. The current frame­
work could, in principle, be adapted to better serve 
diverse communities. For instance, the LLM’s multilin­
gual capabilities could be used to simulate interactions 
with non-native speakers, and the caller identity frame­
work can be expanded to include personas representing 
various age groups, cognitive abilities, or cultural back­
grounds that influence how symptoms are described and 
how instructions are received. By loading the fact com­
mons with region-specific protocols or public health 
priorities, the simulation environment can support 
jurisdiction-specific scenario libraries and protocol tun­
ing and, in future work, could also be repurposed as a 
resource for communication training. This aligns with 
broader reviews on the role of LLMs in crisis manage­
ment and emergency medicine  [62], while underscor­
ing that responsible deployment will depend on aligning 
technical advances with governance, regulation, and 
frontline practitioner input.
Limitations and future work
Despite the promising results, this study has several 
limitations. First, our evaluation was conducted in a 
simulated environment, which cannot fully replicate the 
high-stress, unpredictable nature of real-world 911 calls,

---

<!-- Page 17 -->

Page 17 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
including background noise and extreme caller emo­
tional states, as well as low-affect/stoic presentations 
where urgency may be less overtly displayed in talk [60, 
61]. While our main evaluation uses English dialogues, 
we additionally conducted an English-only stress test in 
which the caller agent’s functional English communi­
cation was constrained (fluent English vs LEP-English 
prompt setting). This supplementary analysis found no 
statistically significant between-condition differences 
across rubric dimensions, although guidance delivery 
showed the largest non-significant trends (Supplemen­
tary Methods S7). In this supplementary experiment, 
“limited proficiency” was operationalized as an English-only prompt constraint rather than true multilingual or 
interpreter-mediated communication. Specifically, the 
caller agent was instructed to remain English-speaking 
but use short phrases, simple vocabulary, grammatical 
errors, occasional misunderstanding, and greater dif­
ficulty responding to long or bundled questions. This 
manipulation was intended to approximate reduced 
functional English communication under stress, allow­
ing a controlled test of how constrained comprehension 
and expression may affect dispatch interaction quality.
However, this design does not capture true multilingual 
or code-switched interactions (e.g., mixed-language 
calls), nor does it evaluate how language identification, 
translation, or culturally specific phrasing might affect 
comprehension and repair; extending the framework 
to non-English and mixed-language dispatch scenarios 
remains an important direction for future work. Second, 
to simplify scenario generation and enable controlled 
comparisons, we fixed the caller location to a single 
placeholder address (“123 Main Street”) across cases. 
This choice reduces diversity in address formats and 
removes realistic complexities that often drive dispatch 
delays and miscommunication in practice (e.g., incom­
plete addresses, landmarks, apartment/building identifi­
ers, rural locations, caller uncertainty, or mobile callers 
in transit). Future studies should introduce location vari­
ability and structured address perturbations to more 
faithfully test location elicitation, confirmation strate­
gies, and error recovery under realistic conditions. Third, 
while our panel of four physicians provided substantial 
agreement, a larger and more diverse group of evalua­
tors, including experienced paramedics and professional 
dispatchers, would provide a more holistic assessment 
of the system’s operational utility. The statistically sig­
nificant variability observed between two raters on spe­
cific metrics highlights the importance of incorporating 
diverse professional perspectives. Furthermore, to guide 
iterative refinement, we conducted a qualitative root 
cause analysis of representative failure cases (detailed in 
Supplementary Method S5), identifying patterns such 
as “question overload” and “premature misclassification” 
(Supplementary Fig. 6 and Supplementary Table S11). 
Fourth, our taxonomy, while broad, is static; a real-world 
system would need mechanisms to continuously update 
its knowledge base with the latest clinical guidelines. 
Fifth, although we implemented several hallucination 
mitigation strategies—including grounding in a shared 
clinical knowledge base, strict prompting constraints, 
and scenario exclusion rules—we did not quantitatively 
measure hallucination rates or compare the constrained 
system against unconstrained LLM baselines. As a result, 
our claims about reduced hallucination risk are based on 
qualitative review and expert judgment in a sandboxed 
setting, and future work should include formal, quantita­
tive evaluation of hallucination frequency and impact in 
both simulated and real-world data.
Future work will focus on addressing these limitations. 
Emerging evidence in emergency medicine also high­
lights the potential of AI-driven approaches [63]. A next 
step is to conduct prospective validation in controlled 
settings with professional dispatchers and paramedics, 
using our system as a simulation and analysis platform 
to compare protocol variants, examine information-gathering strategies, and test decision-support interface 
designs. We also plan to benchmark our system against 
existing models (e.g., EMS-BERT [64]) and standardized 
datasets to quantitatively measure its performance. Fur­
ther development will focus on integrating a true RAG 
architecture to allow the agents to pull information from 
live, trusted medical sources. Finally, exploring the com­
plex ethical considerations surrounding AI in emergency 
medicine—particularly safety, accountability, and the 
mitigation of algorithmic bias—will be a central theme of 
our ongoing research. Finally, we will expand the “Lack 
of Information” fallback from a safety constraint into 
an explicit object of study. In real calls, incomplete or 
unclear information is often resolved through conversa­
tional repair and incremental meaning-making (e.g., tar­
geted clarification, rephrasing, confirmation checks, and 
landmark-based grounding). Future iterations will there­
fore model and evaluate structured fallback strategies—
when to defer, what minimal clarifications to request, and 
how to confirm understanding—so that the framework 
can more faithfully capture how shared meaning is estab­
lished under uncertainty rather than treating missing 
information solely as an error condition.
Conclusion
In conclusion, this study shows that combining a struc­
tured clinical taxonomy with a multi-agent LLM frame­
work can enable the simulation of complex EMS dispatch 
scenarios in a clinically grounded and operationally real­
istic manner under controlled conditions. The proposed 
approach provides a potential blueprint for develop­
ing and customising AI agents to support high-stakes

---

<!-- Page 18 -->

Page 18 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
medical communication, conditional on rigorous real-world validation. Rather than presupposing deployment, 
our findings point to a possible pathway for future train­
ing and decision-support tools that would operate under 
strong human oversight, robust data governance, and 
formal regulatory review. While further work in live dis­
patch environments is essential to assess impact, safety, 
and generalisability, this simulation-based framework 
establishes a foundation for advancing AI-assisted emer­
gency medicine in both research and design.
Abbreviations
EMS	
Emergency Medical Services
EMD	
Emergency Medical Dispatch
MAS	
Multi-Agent System
LLM	
Large Language Model
CC	
Chief Complaint
RAG	
Retrieval-Augmented Generation
MIMIC-III	
Medical Information Mart for Intensive Care III
CPR	
Cardiopulmonary Resuscitation
AC1	
Gwet’s Agreement Coefficient 1
F	
F-statistic (ANOVA)
χ2	
Chi-squared statistic
LEP	
Limited English Proficiency
HRSA	
Health Resources and Services Administration
NHTSA	
National Highway Traffic Safety Administration
MPDS	
Medical Priority Dispatch System
EMDPRS	
Emergency Medical Dispatch Priority Reference System
API	
Application Programming Interface
NLP	
Natural Language Processing
Flesch	
Flesch Reading Ease score
Supplementary information
The online version contains supplementary material available at ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​
g​/​1​0​.​1​1​8​6​/​s​1​2​8​7​3​-​0​2​6​-​0​1​5​4​0​-​9.
Supplementary Material 1
Acknowledgements
Not applicable.
Author contributions
X.L., H.Y., W.W.: conceptualization, data curation, formal analysis, investigation, 
methodology, visualization, writing—original draft, writing—review & editing. 
Y.W., J.Z.: data curation, formal analysis, investigation, methodology. W.H, X.L., 
W.T., L.Z., B.C.: data curation, investigation, writing—review & editing. G.C., 
M-L.C., Y.Zhou, Z.L.: data curation, investigation, methodology. T.L.A, Y.Zhang, 
and Q.W.: conceptualization, methodology, writing—review & editing. X.M. 
and L.L.: conceptualization, investigation, supervision, writing—review & 
editing. L.F.: funding acquisition, conceptualization, data curation, formal 
analysis, investigation, methodology, supervision, writing—original draft, 
writing—review & editing.
Funding
The authors acknowledge the following funding sources: the Chinese 
University of Hong Kong Vice-Chancellor Early Career Professorship Scheme 
(L.F.), National Natural Science Foundation of China (Grant No. 62573271) 
(X.M.), and Major Basic Research Project of Shandong Provincial Natural 
Science Foundation (Grant No. ZR2025ZD28) (X.M. and L.F.). The content is 
solely the responsibility of the authors and does not necessarily represent the 
official views of universities or hospital authorities.
Data availability
The underlying clinical data used in this study are from the MIMIC-III database. 
We cannot release the full clinical-text–derived datasets openly. Upstream 
licenses for MIMIC/PhysioNet credentialed data prohibit onward redistribution 
and the use of third-party online services; derivatives that could enable 
re-identification must remain under controlled access. Although de-identified, 
narrative notes still carry non-zero re-identification risk, which is why access is 
managed rather than public. Researchers interested in accessing the MIMIC-III 
data can do so via the standard PhysioNet credentialing and training process: 
https://physionet.org/. The online version contains supplementary material 
available at ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​5​2​8​1​/​z​e​n​o​d​o​0​.​1​7​2​2​1​9​1​9.
Declarations
Ethics approval and consent to participate
This study was approved by Shandong University Qilu Hospital Ethics 
Committee Review Board (IRB No. KYLL-202505-005) and conducted in 
accordance with the principles of the Declaration of Helsinki. The requirement 
for informed consent was waived due to the retrospective analysis of publicly 
available anonymized data.
Consent for publication
Not applicable.
Competing interests
The authors declare no competing interests.
Author details
1Shandong University, Jinan, Shandong, China
2The Chinese University of Hong Kong, Sha Tin, NT, Hong Kong SAR, China
3Pennsylvania State University, University Park, PA, USA
4Stanford University School of Medicine, Stanford, CA, USA
5University of California, Santa Barbara, CA, USA
6University of Macau, Macau SAR, China
7New York University, New York, NY, USA
8Broad Institute of MIT and Harvard, Cambridge, MA, USA
9The University of Hong Kong, Hong Kong SAR, China
10Chinese Academy of Medical Sciences and Peking Union Medical 
College, Beijing, China
11Chinese Academy of Medical Sciences, Beijing, China
12Rutgers University, New Brunswick, NJ, USA
13University of South Florida, Tampa, FL, USA
Received: 2 November 2025 / Accepted: 11 March 2026
References
1.	
Maine Board of Emergency Medical Services, Emergency Services Communi­
cation Bureau: Emergency Medical Dispatch Priority Reference System. 2023. ​
h​t​t​p​s​:​/​/​w​w​w​.​m​a​i​n​e​.​g​o​v​/​e​m​s​/​s​i​t​e​s​/​m​a​i​n​e​.​g​o​v​.​e​m​s​/​f​​i​l​e​s​/​i​n​l​i​n​e​-​f​i​l​e​s​/​2​0​2​3​-​0​
3​-​2​0​-​R​e​v​i​s​e​d​-​E​M​D​P​R​S​-​B​u​l​l​e​t​i​n​.​p​d​f. Statewide EMDPRS definition; approved 
protocols (MPDS); CQI and training/testing standards. Accessed 27 Sept 2025.
2.	
Total response: emergency call handling protocols – total response. ​h​t​t​p​s​:​/​
/​t​o​t​a​l​r​e​s​p​o​n​s​e​.​c​o​m​/​e​m​e​r​g​e​n​c​y​-​c​a​l​l​-​h​a​n​d​l​i​n​g​-​p​r​o​t​o​c​o​l​s​/. Accessed 27 Sept 
2025.
3.	
Slovis CM, Carruth TB, Seitz WJ, Thomas CM, Elsea WR. A priority dispatch sys­
tem for emergency medical services. Ann Emerg Med. 1985;14(11):1055–60.
4.	
Gupta S, Chen Y-C, Tsai C. Utilizing large language models in tribal emer­
gency management. In: Companion Proceedings of the 29th International 
Conference on Intelligent User Interfaces. 2024. pp. 1–6.
5.	
Veldhuis LI, Weide LVD, Nanayakkara PWB, Ludikhuize J. The accuracy of 
predicting hospital admission by emergency medical service and emergency 
department personnel compared to the prehospital mews: a prospective 
multicenter study. BMC Emerg Med. 2024;24:111.
6.	
Veldhuis LI, Gouma P, Nanayakkara PWB, Ludikhuize J. Diagnostic agreement 
between emergency medical service and emergency department physi­
cians, a prospective multicentre study. BMC Emerg Med. 2024;24:120.
7.	
Otal HT, Stern E, Canbaz MA. Llm-assisted crisis management: building 
advanced llm platforms for effective emergency response and public col­
laboration. In: 2024 IEEE Conference on Artificial Intelligence (CAI). IEEE; 2024, 
pp. 851–59.

---

<!-- Page 19 -->

Page 19 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
8.	
Newberger R, Braithwaite S. Ems prioritization of response. In: StatPearls. 
Treasure Island, FL: StatPearls Publishing; 2025. ​h​t​t​p​s​:​/​/​w​w​w​.​n​c​b​i​.​n​l​m​.​n​i​h​.​g​o​v​
/​b​o​o​k​s​/​N​B​K​5​5​9​2​9​4​/.
9.	
Wise SL. Ems pre-arrival instructions. In: StatPearls. Treasure Island, FL: Stat­
Pearls Publishing; 2025. ​h​t​t​p​s​:​/​/​w​w​w​.​n​c​b​i​.​n​l​m​.​n​i​h​.​g​o​v​/​b​o​o​k​s​/​N​B​K​4​7​0​5​4​3​/.
10.	 International Academies of Emergency Dispatch: Medical Priority Dispatch 
System (MPDS). 2025. ​h​t​t​p​s​:​/​/​w​w​w​.​e​m​e​r​g​e​n​c​y​d​i​s​p​a​t​c​h​.​o​r​g​/​w​h​a​t​-​w​e​-​d​o​/​e​m​
e​r​g​e​n​c​y​-​p​r​i​o​r​i​t​y​-​d​i​s​p​a​t​c​h​-​s​y​s​t​e​m​/​m​e​d​i​c​a​l​-​p​r​o​t​o​c​o​l. Accessed 8 Dec 2025.
11.	 Jin Y, Chen H, Ge H, Li S, Zhang J, Ma Q. Urban-suburb disparities in pre-hospital emergency medical resources and response time among patients 
with out-of-hospital cardiac arrest: a mixed-method cross-sectional study. 
Front Public Health. 2023;11:1121779. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​3​8​9​/​f​p​u​b​h​.​2​0​2​3​.​1​1​
2​1​7​7​9. eCollection 2023.
12.	 Gui L, Gu S, Lu F, Zhou B, Zhang L. Prehospital emergency care in shanghai: 
present and future. J Emerg Med. 2012;43(6):1132–37. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​
/​j​.​j​e​m​e​r​m​e​d​.​2​0​1​2​.​0​2​.​0​6​7.
13.	 Pei YV, Xiao F. Emergency medicine in China: present and future. World J 
Emerg Med. 2011;2(4):245–52. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​5​8​4​7​/​w​j​e​m​.​j​.​1​9​2​0​-​8​6​4​2​.​2​0​1​
1​.​0​4​.​0​0​1.
14.	 Yu H, Fan L, Li L, Zhou J, Ma Z, Xian L, et al. Large language models in bio­
medical and health informatics: a review with bibliometric analysis. J Healthc 
Inf Res. 2024;8(4):658–711.
15.	 Arslan B, Nuhoglu C, Satici M, Altinbilek E. Evaluating llm-based generative ai 
tools in emergency triage: a comparative study of chatgpt plus, copilot pro, 
and triage nurses. Am J Emerg Med. 2025;89:174–81.
16.	 Shekhar AC, Kimbrell J, Saharan A, Stebel J, Ashley E, Abbott EE. Use of a large 
language model (llm) for ambulance dispatch and triage. Am J Emerg Med. 
2025;89:27–29.
17.	 Akaybicen F, Cummings A, Iwuagwu L, Zhang X, Adewuyi M. A machine 
learning approach for emergency detection in medical scenarios using large 
language models. arXiv preprint arXiv:2412.16341. 2024.
18.	 Weerasinghe K, Janapati S, Ge X, Kim S, Iyer S, Stankovic JA, et al. Real-time 
multimodal cognitive assistant for emergency medical services. 2024 IEEE/
ACM Ninth International Conference on Internet-of-Things Design and 
Implementation (IoTDI). 2024. pp. 85–96. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​I​o​T​D​I​6​1​0​5​3​.​
2​0​2​4​.​0​0​0​1​2.
19.	 Safdari R, Malak JS, Mohammadzadeh N, Shahraki AD. A multi agent based 
approach for prehospital emergency management. Bull Emerg Trauma. 
2017;5(3):171.
20.	 Iliashenko V, Lukianchenko E, Zheleznyak A, Lohyeeta N. Implementing 
multi-agent system for dispatch and control of emergency medical care 
ambulances to enhance emergency response effectiveness and quality in 
Saint-Petersburg. 2023. p. 183–97. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​7​/​9​7​8​-​3​-​0​3​1​-​2​4​4​3​4​-​6​
_​1​8.
21.	 Sivagnanam A, Pettet A, Lee H, Mukhopadhyay A, Dubey A, Laszka A. Multi-agent reinforcement learning with hierarchical coordination for emergency 
responder stationing. In: Proceedings of the 41st International Conference 
on Machine Learning. Proceedings of Machine Learning Research, vol. 235. 
Vienna, Austria: PMLR; 2024, pp. 45813–34.
22.	 Altermatt FR, Neyem A, Sumonte N, Mendoza M, Villagran I, Lacassie HJ. 
Performance of single-agent and multi-agent language models in Spanish 
language medical competency exams. BMC Med Educ. 2025;25:666.
23.	 Caballero WN, Jenkins PR. On large language models in national security 
applications. Stat. 2025;14(2):70057.
24.	 Yu H, Zhou J, Li L, Chen S, Jack G, Shi A, et al. Simulated patient systems are 
intelligent when powered by large language model-based ai agents. arXiv 
preprint arXiv:2409.18924. 2024.
25.	 Chen Z, Chason E, Mladenovski N, Wilson E, Mullen K, Martini S, et al. 
Sim911: towards effective and equitable 9-1-1 dispatcher training with an 
llm-enabled simulation. In: Proceedings of the AAAI Conference on Artificial 
Intelligence, vol. 39. 2025. pp. 27896–904.
26.	 Hartman V, Zhang X, Poddar R, McCarty M, Fortenko A, Sholle E, et al. Devel­
oping and evaluating large language model–generated emergency medi­
cine handoff notes. JAMA Netw Open Open. 2024;7(12):2448723–2448723.
27.	 Han S, Choi W. Development of a large language model-based multi-agent 
clinical decision support system for Korean triage and acuity scale (ktas)-
based triage and treatment planning in emergency departments. Adv Artif 
Intell Mach Learn. 2025;5(1):3261–75. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​5​4​3​6​4​/​A​A​I​M​L​.​2​0​2​5​.​5​
1​1​8​7.
28.	 Kim Y, Jeong H, Chen S, Li SS, Lu M, Alhamoud K, et al. Medical hallucina­
tions in foundation models and their impact on healthcare. arXiv preprint 
arXiv:2503.05777. 2025.
29.	 Rahman MA, Preum SM, Williams RD, Alemzadeh H, Stankovic J. Ems-bert: 
a pre-trained language representation model for the emergency medical 
services (ems) domain. In: Proceedings of the 8th ACM/IEEE International 
Conference on Connected Health: Applications, Systems and Engineering 
Technologies. 2023. pp. 34–43.
30.	 Johnson AEW, Pollard TJ, Shen L, Lehman L-WH, Feng M, Ghassemi M, et al. 
Mimic-iii, a freely accessible critical care database. Sci Data. 2016;3:160035. ​h​t​t​
p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​3​8​/​s​d​a​t​a​.​2​0​1​6​.​3​5.
31.	 National Highway Traffic Safety Administration: Emergency Medical Techni­
cian-Basic: National Standard Curriculum. Washington, DC: National Highway 
Traffic Safety Administration; 1997.
32.	 U.S. Department of Transportation, National Highway Traffic Safety Adminis­
tration: EMT-Basic: National Standard Curriculum. Instructor’s Course Guide. 
1996. ​h​t​t​p​s​:​/​/​w​w​w​.​e​m​s​.​g​o​v​/​a​s​s​e​t​s​/​E​M​T​_​B​a​s​i​c​_​1​9​9​6​.​p​d​f, Washington, DC. 
Accessed 27 Sept 2025.
33.	 U.S. Department of Transportation, National Highway Traffic Safety Adminis­
tration: Emergency Medical Dispatch: National Standard Curriculum. Instruc­
tor Guide; Trainee Guide. 1996. ​h​t​t​p​s​:​/​/​f​i​l​e​s​.​e​r​i​c​.​e​d​.​g​o​v​/​f​u​l​l​t​e​x​t​/​E​D​4​2​5​3​0​8​.​p​d​
f, Washington, DC. ERIC ED425308; Report Nos. DOT-HS-808-356 (Instructor), 
DOT-HS-808-354 (Trainee); ISBN 0-16-048547-9; 0-16-048549-5; In coopera­
tion with U.S. DHHS HRSA Maternal and Child Health Bureau. Accessed 27 
Sept 2025.
34.	 American society for testing and materials: standard practice for emergency 
medical dispatch. In: Annual Book of ASTM Standards, vol. 13.01, Philadelphia. 
Medical Devices. ASTM Designation F1258-00. 2000.
35.	 Li L, Zhou J, Gao Z, Hua W, Fan L, Yu H, et al. A scoping review of using large 
language models (LLMs) to investigate electronic health records (EHRs). 2024. ​
h​t​t​p​s​:​/​/​a​r​x​i​v​.​o​r​g​/​a​b​s​/​2​4​0​5​.​0​3​0​6​6.
36.	 Wu Q, Bansal G, Zhang J, Wu Y, Li B, Zhu E, et al. Autogen: enabling next-gen 
LLM applications via multi-agent conversations. In: First Conference on 
Language Modeling. 2024. ​h​t​t​p​s​:​/​/​o​p​e​n​r​e​v​i​e​w​.​n​e​t​/​f​o​r​u​m​?​i​d​=​B​A​a​k​Y​1​h​N​K​S.
37.	 Huang L, Yu W, Ma W, Zhong W, Feng Z, Wang H, et al. A survey on hallucina­
tion in large language models: principles, taxonomy, challenges, and open 
questions. ACM Trans Inf Syst. 2025;43(2). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​4​5​/​3​7​0​3​1​5​5.
38.	 Erkelens DCA, Wouters LTCM, Zwart DLM, Damoiseaux RAMJ, Groot E, Hoes 
AW, et al. Optimisation of telephone triage of callers with symptoms sugges­
tive of acute cardiovascular disease in out-of-hours primary care: observa­
tional design of the safety first study. BMJ Open. 2019;9(7):027477. ​h​t​t​p​s​:​/​/​d​o​i​
.​o​r​g​/​1​0​.​1​1​3​6​/​b​m​j​o​p​e​n​-​2​0​1​8​-​0​2​7​4​7​7.
39.	 Dami F, Golay D, Pasquier M, Fuchs V, Carron P-N, Hugli O. Prehospital triage 
accuracy in a criteria based dispatch centre. BMC Emerg Med. 2015;15(32). ​h​t​
t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​8​6​/​s​1​2​8​7​3​-​0​1​5​-​0​0​5​8​-​x.
40.	 Gossage JA, Frith DP, Carrell TWG, Damiani M, Terris J, Burnand KG. Mobile 
phones, in combination with a computer locator system, improve the 
response times of emergency medical services in central London. Ann R Coll 
Surg Engl. 2008;90(2):113–16. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​3​0​8​/​0​0​3​5​8​8​4​0​8​X​2​4​2​0​7​9.
41.	 Ecker H, Lindacher F, Dressen J, Wingen S, Hamacher S, Böttiger BW, et al. 
Accuracy of automatic geolocalization of smartphone location during emer­
gency calls — a pilot study. Resuscitation. 2020;146:5–12. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​
0​1​6​/​j​.​r​e​s​u​s​c​i​t​a​t​i​o​n​.​2​0​1​9​.​1​0​.​0​3​0.
42.	 European Emergency Number Association (EENA): EENA recommendation 
on emergency caller location information: criteria for mobile originated 
emergency communications. Technical report, EENA. Operations Document. 
2023. ​h​t​t​p​s​:​/​/​e​e​n​a​.​o​r​g​/​k​n​o​w​l​e​d​g​e​-​h​u​b​/​d​o​c​u​m​e​n​t​s​/​e​e​n​a​-​r​e​c​o​m​m​e​n​d​a​t​i​o​n​
-​o​n​-​e​m​e​r​g​e​n​c​y​-​c​a​l​l​e​r​-​l​o​c​a​t​i​o​n​-​i​n​f​o​r​m​a​t​i​o​n​-​c​r​i​t​e​r​i​a​-​f​o​r​-​m​o​b​i​l​e​-​o​r​i​g​i​n​a​t​e​d​-​e​
m​e​r​g​e​n​c​y​-​c​o​m​m​u​n​i​c​a​t​i​o​n​s​/.
43.	 Yeager VA. Emergency response, public health and poison control: logical 
linkages for successful risk communication and improved disaster and mass 
incident response. Homel Secur Aff. 2009;5(3):2.
44.	 Institute of Medicine: Forging a Poison Prevention and Control System. 
Washington, DC: The National Academies Press; 2004. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​7​2​2​
6​/​1​0​9​7​1.
45.	 Jones D, Dunn L, Watt I, Macleod U. Safety netting for primary care: evidence 
from a literature review. Br J Gen Pract. 2019;69(678):70–79. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​
.​3​3​9​9​/​b​j​g​p​1​8​X​7​0​0​1​9​3. Epub 2018 Dec 3.
46.	 Payne R, Clarke A, Swann N, Dael J, Brenman N, Rosen R, et al. Patient safety in 
remote primary care encounters: multimethod qualitative study combining 
safety i and safety ii analysis. BMJ Qual Saf. 2024;33(9):573–86. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​
1​0​.​1​1​3​6​/​b​m​j​q​s​-​2​0​2​3​-​0​1​6​6​7​4. Published online 2024-08-16.
47.	 Whalen MR, Zimmerman DH. Describing trouble: practical epistemology in 
citizen calls to the police. Lang Soc. 1990;19(4):465–92. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​
7​/​S​0​0​4​7​4​0​4​5​0​0​0​1​4​7​7​9.

---

<!-- Page 20 -->

Page 20 of 20
Li et al. BMC Emergency Medicine           (2026) 26:78 
48.	 Tracy K. Interactional trouble in emergency service requests: a problem of 
frames. Res Lang Soc Interact. 1997;30(4):315–43. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​2​0​7​/​s​1​5​
3​2​7​9​7​3​r​l​s​i​3​0​0​4​_​3.
49.	 Shaw R, Kitzinger C. Managing distress, effecting empowerment: a conversa­
tion analytic case study of a call to the home birth helpline. Int Rev Soc Res. 
2013;3(2):7–28. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​5​1​5​/​i​r​s​r​-​2​0​1​3​-​0​0​0​8.
50.	 Ngo H, Birnie T, Finn J, Ball S, Perera N. Emotions in telephone calls to emer­
gency medical services involving out-of-hospital cardiac arrest: a scoping 
review. Resusc Plus. 2022;11:100264. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​r​e​s​p​l​u​.​2​0​2​2​.​1​0​0​
2​6​4.
51.	 Chien C-Y, Chien W-C, Tsai L-H, Tsai S-L, Chen C-B, Seak C-J, et al. Impact of 
the caller’s emotional state and cooperation on out-of-hospital cardiac arrest 
recognition and dispatcher-assisted cardiopulmonary resuscitation. Emerg 
Med J. 2019;36(10):595–600. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​3​6​/​e​m​e​r​m​e​d​-​2​0​1​8​-​2​0​8​3​5​3.
52.	 Williams DM, Counselman FL, Caggiano CD. Emergency department dis­
charge instructions and patient literacy: a problem of disparity. Am J Emerg 
Med. 1996;14(1):19–22. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​S​0​7​3​5​-​6​7​5​7​(​9​6​)​9​0​0​0​6​-​6.
53.	 Burns ST, Amobi N, Chen JV, O’Brien M, Haber LA. Readability of patient 
discharge instructions. J Gener Intern Med. 2022;37(7):1797–98. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​
g​/​1​0​.​1​0​0​7​/​s​1​1​6​0​6​-​0​2​1​-​0​6​9​8​8​-​y.
54.	 Clarke C, Friedman SM, Shi K, Arenovich T, Monzon J, Culligan C. Emergency 
department discharge instructions comprehension and compliance study. 
CJEM. 2005;7(1):5–11. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​7​/​S​1​4​8​1​8​0​3​5​0​0​0​1​2​8​6​0.
55.	 Dutra PEP, Quagliato LA, Nardi AE. Improving the perception of respect 
for and the dignity of inpatients: a systematic review. BMJ Open. 
2022;12(5):059129. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​3​6​/​b​m​j​o​p​e​n​-​2​0​2​1​-​0​5​9​1​2​9.
56.	 Jiang S, Wu Z, Zhang X, Ji Y, Xu J, Liu P, et al. How does patient-centered com­
munication influence patient trust?: the roles of patient participation and 
patient preference. Patient Educ Couns. 2024;122:108161. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​
0​1​6​/​j​.​p​e​c​.​2​0​2​4​.​1​0​8​1​6​1.
57.	 Hartmann J. Emotion English DistilRoBERTa-base. 2022. ​h​t​t​p​s​:​/​/​h​u​g​g​i​n​g​f​a​c​e​.​c​
o​/​j​-​h​a​r​t​m​a​n​n​/​e​m​o​t​i​o​n​-​e​n​g​l​i​s​h​-​d​i​s​t​i​l​r​o​b​e​r​t​a​-​b​a​s​e​/.
58.	 Plaza-Del-Arco FM, Strapparava C, Lopez LAU, Martín-Valdivia MT. Emoevent: 
a multilingual emotion corpus based on different events. In: Proceedings 
of the Twelfth Language Resources and Evaluation Conference. 2020. pp. 
1492–98.
59.	 Ekman P. An argument for basic emotions. Cogn Emot. 1992;6(3–4):169–200. ​
h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​8​0​/​0​2​6​9​9​9​3​9​2​0​8​4​1​1​0​6​8.
60.	 Whalen J, Zimmerman DH. Emotion in naturally occurring activities: the case 
of “hysteria” in calls to 9-1-1. Soc Psychol Q. 1998;61:141–59.
61.	 Garcia AC. “Something really weird has happened”: losing the “big picture” in 
emergency service calls. J Pragmat. 2015;84:102–20. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​
p​r​a​g​m​a​.​2​0​1​5​.​0​5​.​0​0​5.
62.	 Preiksaitis C, Ashenburg N, Bunney G, Chu A, Kabeer R, Riley F, et al. The role 
of large language models in transforming emergency medicine: scoping 
review. JMIR Med Inf. 2024;12:53787.
63.	 Williams CY, Miao BY, Kornblith AE, Butte AJ. Evaluating the use of large 
language models to provide clinical recommendations in the emergency 
department. Nat Commun. 2024;15(1):8236.
64.	 Rahman MA, Preum SM, Williams RD, Alemzadeh H, Stankovic J. Ems-bert: 
a pre-trained language representation model for the emergency medical 
services (ems) domain. In: 2023 IEEE/ACM Conference on Connected Health: 
Applications, Systems and Engineering Technologies (CHASE). 2023. pp. 
34–43. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​4​5​/​3​5​8​0​2​5​2​.​3​5​8​6​9​7​8.
Publisher’s Note
Springer Nature remains neutral with regard to jurisdictional claims in 
published maps and institutional affiliations.

---
