---
title: "An intention-oriented multi-agent dialogue system for patient-centered decision-making."
first_author: "Liu"
year: 2026
doi: "10.1186/s12911-026-03498-x"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0296_Liu_2026_an_intention_oriented_multi_agent_dialogue_system_for_patient_centered_decision_making.pdf"
total_pages: 21
---

# An intention-oriented multi-agent dialogue system for patient-centered decision-making.

**Authors/First Author:** Liu  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1186/s12911-026-03498-x  
**Source PDF:** [R0296_Liu_2026_an_intention_oriented_multi_agent_dialogue_system_for_patient_centered_decision_making.pdf](../pdf/R0296_Liu_2026_an_intention_oriented_multi_agent_dialogue_system_for_patient_centered_decision_making.pdf)

---

<!-- Page 1 -->

RESEARCH
Open Access
BMC Medical Informatics 
and Decision Making
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
https://doi.org/10.1186/s12911-026-03498-x
An intention-oriented multi-agent dialogue 
system for patient-centered decision-making
Pengfei Liu1 and Liang Xiao1*
​*​C​o​r​r​e​s​p​o​n​d​e​n​c​e​:​
Liang Xiao
lx@mail.hbut.edu.cn
1School of Computer Science, Hubei University of Technology, Wuhan, 
Hubei, China
© The Author(s) 2026. Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, 
sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and 
the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this 
article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included 
in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will 
need to obtain permission directly from the copyright holder. To view a copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​v​e​c​o​m​m​o​n​s​.​o​r​g​/​l​i​c​e​n​s​e​s​/​b​y​/​4​.​0​/​.​
Abstract
Background  Conversational agents are increasingly used in healthcare, but most systems are designed for clinicians 
and insufficiently support patient-centered decision-making. Limited patient understanding of medical decisions may 
reduce adherence and lead to doctor-patient conflicts. Existing dialogue systems either lack interpretability or suffer 
from rigid architectures and limited scalability. This study aims to develop an interpretable, patient-centered medical 
dialogue system to improve communication and decision support.
Methods  We propose an intention-oriented multi-agent dialogue system consisting of an intention understanding 
agent, an argument reasoning agent, and a template-based interaction agent. A medical knowledge ontology was 
constructed using a hybrid expert-data-driven approach, and a knowledge base was built from recent biomedical 
literature. The system performs intent recognition, entity extraction, and argument-based reasoning using weighted 
clinical evidence. A Graves’ eye disease dialogue platform was implemented to evaluate system performance through 
objective metrics and clinician-based user studies.
Results  The system achieved an average F1 score of 85% for intent recognition and over 95% response accuracy 
in evaluations by physicians. User experience assessments showed performance comparable to physician-led 
online systems and superior to traditional medical Q&A systems. In comparative experiments, the proposed system 
significantly outperformed ChatGPT in personalized reasoning and interpretability across multiple evaluation 
dimensions.
Conclusions  The proposed multi-agent dialogue system improves patient-centered communication by providing 
interpretable and personalized decision support. It demonstrates strong potential to enhance healthcare dialogue 
systems and assist clinical decision-making.
Keywords  Multi-agent systems, Medical dialogue systems, Patient-centered decision making, Intent recognition, 
Interpretable reasoning

---

<!-- Page 2 -->

Page 2 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
​Background
With the rapid development of Natural Language Pro­
cessing (NLP) technology in healthcare, conversational 
agent systems have gained widespread popularity due to 
their interactivity and convenience. These systems play 
an important role in reducing the pressure on physi­
cians in diagnosis and treatment, disease management, 
and health education. Conversational agents have dem­
onstrated significant potential across diverse healthcare 
applications [1–6], including systems for sexuality edu­
cation [7] and diabetes care (e.g., AMANDA) [8], as well 
as supporting lifestyle interventions such as alcohol ces­
sation [9], smoking cessation [10], and weight loss [11]. 
However, existing systems primarily serve healthcare 
professionals and neglect the actual patient experience of 
care. Patients’ inadequate understanding of medical deci­
sions may lead to non-compliance with medical advice 
and even trigger doctor-patient conflicts.
Conversational systems can be categorized into several 
types based on their design and functionality. Accord­
ing to [12], dialog systems can be categorized into finite 
state systems, frame-based systems and agent-based sys­
tems. Finite state dialog systems guide the user through a 
series of predefined steps or states, these systems have a 
low error rate but are less flexible as they cannot handle 
inputs outside the predefined range [13, 14]. Frame-based 
dialog systems, on the other hand, support more flexible 
user input, allow the user to drive the dialog process, 
and are able to proactively obtain needed information 
during the dialog [15–17]. Agent-based dialog systems 
are capable of handling more complex and diverse user 
inputs and communicating with external applications, 
but require a large corpus for training [18–20].
In order to enhance the communication between doc­
tors and patients, better meet the knowledge acquisi­
tion needs of patients, and promote decision sharing and 
understanding, it is necessary to develop a medical ques­
tion answering (Q&A) dialogue system. Currently, the 
main approaches to building dialog systems in healthcare 
include end-to-end and pipeline approaches. [21]. The 
end-to-end approach generates responses directly but 
lacks interpretability [22–26], while the pipeline-based 
architecture of the dialog system requires designing, 
training, and evaluating each module separately, which 
is not only time-consuming and labor-intensive, but also 
may lead to error propagation and amplification due to 
inter-module dependencies [27–29]. According to [21], 
the pipeline approach usually decomposes the dialog sys­
tem into four modules: natural language understanding 
(NLU), dialog state tracking (DST), dialog policy (Policy) 
and natural language generation (NLG). The end-to-end 
approach is realized by a single model that directly pro­
cesses natural language input and generates responses, 
which lacks interpretability [12]. Most of the existing 
dialogue systems are single-agent dialog systems [30], 
which lack a certain flexibility and scalability.Current dia­
log systems mostly use a single agent architecture, which 
limits their flexibility and scalability [30].
For this reason, this paper proposes a medical dialog 
system based on multi-agent technology. Multi-agent 
technology has the following characteristics: 1) Auton­
omy and distribution: each agent has independence in 
the system, and is able to perceive and make decisions 
autonomously, thus demonstrating higher adaptability 
and flexibility in complex and changing environments. 
2) Interaction and communication: agents are able to 
exchange information and share knowledge among 
themselves, and reach common goals through coordi­
nated actions, which is essential to meeting the diversi­
fied needs of users. 3) Division of labor and cooperation: 
Agents work together to solve complex problems through 
clear division of labor and effective cooperation, utiliz­
ing their respective professional skills and roles, reflect­
ing the efficient coordination of collective intelligence in 
problem solving [30]. The multi-agent system is divided 
based on the idea of a single duty, including an intent 
understanding agent, an argument reasoning agent, and 
a template-based interaction agent. We define the func­
tional modules within each agent and design a mecha­
nism for communication and cooperation among the 
multi-agents, which enables the agents to share dialog 
information and medical knowledge with each other so 
as to effectively answer multiple questions from patients.
In a multi-agent dialog system, cooperation between 
agents is built on shared domain knowledge. To facilitate 
cooperation between agents, this paper utilizes an ontol­
ogy to represent concepts and relationships between 
concepts in the medical domain. The ontology is rea­
sonable and can be applied to a variety of question and 
answer tasks in a dialog system. The argument reason­
ing agent constructs a medical knowledge base based 
on the ontology by extracting clinical evidence from the 
PubMed literature library. Utilizing the information shar­
ing mechanism between agents, the intent understanding 
agent obtains prior knowledge of the domain to automate 
the construction of a domain terminology lexicon and 
an intent training corpus, thus possessing the capability 
of intent understanding. The template-based interaction 
agents, on the other hand, generate dialogues by guiding 
or combining data and knowledge through dialogues.
To validate the effectiveness of the multi-agent system 
architecture, we constructed the Graves’ Eye Disease dia­
log system based on the proposed system architecture. 
We constructed an intent test set, and the results showed 
that the dialog system achieved an average F1 score of 
85% on the intent recognition task. In addition, 15 phy­
sicians from partner hospitals tested the system, and the 
system’s question and answer accuracy exceeded 95%.

---

<!-- Page 3 -->

Page 3 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
The study also addressed nine patient experience assess­
ment dimensions, comparing the multi-agent system, an 
online physician Q&A system, and a traditional medical 
encyclopedia Q&A system through a questionnaire. The 
results show that the multi-agent system is effective in 
enhancing patient experience and can provide personal­
ized healthcare services close to the level of professional 
doctors. Compared with ChatGPT, a current popular 
large language model, our system performs better in per­
sonalized reasoning and interpretability of dialogues, and 
is more adaptable to the needs of medical Q&A tasks.
The main work of this paper includes the following 3 
points:
 	•
Medical knowledge ontology: in this paper, we 
propose a medical knowledge ontology that is 
capable of modeling complex medical concepts and 
relationships in the medical literature with reasoning 
and completeness, and can be applied to multiple 
Q&A scenarios in the medical domain.
 	•
Multi-agent system architecture : this paper defines 
the functional modules of each agent and designs 
the interaction and cooperation mechanism between 
agents, so that each agent can make full use of the 
dialogue information and knowledge to complete the 
dialogue task more efficiently.
 	•
Graves’ eye disease dialogue platform : the 
platform is built on a multi-agent dialog system that 
provides accurate and interpretable dialogs based 
on debated reasoning with patient information, and 
supports 15 intent types of dialogs, covering most of 
the issues faced by patients during treatment.
The rest of the paper is structured as follows: Section 
“Methods” introduces the medical knowledge ontology 
and describes the architecture of the multi-agent sys­
tem; section “Results” provides the experimental results; 
section “Discussion” demonstrates two case studies of 
the dialog system; and, finally, section “Conclusions” 
concludes the full paper and proposes future research 
directions.
Methods
Ontology
Medical knowledge is usually derived from semi-struc­
tured and unstructured texts, such as medical literature 
and clinical guidelines. These textual information cannot 
be directly recognized and utilized by computers. Ontol­
ogies provide a rich and expressive data model that cap­
tures various real-world relationships between entities, 
such as inheritance, union, and functions. For this rea­
son, this paper uses ontologies to capture heterogeneous 
clinical knowledge from multiple sources.
Currently, the construction of ontologies includes 3 
main approaches: expert-driven methods, automated 
data-driven and hybrid methods. Expert-driven meth­
ods construct ontologies through the expertise of domain 
experts, ensuring accuracy and depth, but relying on sub­
jective judgment. Automated data-driven approaches 
utilize technological means to automatically infer con­
cepts and their attributes, which is efficient and scalable, 
but may lack in flexibility and depth. Hybrid approaches 
combine the strengths of both approaches by automating 
the generation of ontology frameworks, which are then 
refined by experts to improve comprehensiveness and 
accuracy.
In this paper, a hybrid approach is used to build the 
ontology, and the construction process is shown in Fig. 
1. In order to improve the efficiency of ontology devel­
opment and the reusability of the ontology, firstly, the 
available medical concepts such as symptom, treat­
ment, etc. are filtered from the existing medical ontology 
OGMS(Ontology of General Medical Science) [31]. Then, 
the concepts, relationships and attributes in the ontol­
ogy are refined by mining richer semantic information 
from medical literature through data-driven approaches. 
Then, the ontology is quality audited with the help of 
domain experts’ expertise, and finally the medical knowl­
edge ontology is constructed. The domain experts here 
come from the doctors cooperating with a hospital, and 
through their help, a complete, consistent and reusable 
ontology is constructed in this paper.
In this paper, the ontology schema layer construction 
was accomplished using Protege software, which sup­
ports the OWL ontology language [32]. The segments 
in the medical knowledge ontology constructed in this 
paper are shown in Fig. 2, where concepts are repre­
sented using circles, relationships are represented using 
arrows, and attributes of concepts are represented using 
rectangles. The ontology determines the range of ques­
tions that the dialog system can answer, and if the knowl­
edge involved in a question is not defined by the ontology, 
the dialog system will not be able to respond. Ontology is 
mainly used in the field of postoperative Q&A, capturing 
clinical evidence from clinical guidelines with reason­
ing capabilities for tasks such as alternative treatment 
options, interpretation and risk warning. Ontology is 
central to intent understanding and argumentative rea­
soning in multi-agent dialog systems, and we describe the 
connection between ontology and multi-agents in detail 
in Section “Results”.
System architecture
In a multi-agent dialog system in the healthcare domain, 
as shown in Fig. 3, the system consists of three parts: an 
intent understanding agent, a argument reasoning agent, 
and a template-based interaction agent. Each of these

---

<!-- Page 4 -->

Page 4 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
dialog information. The argument reasoning agent 
acquires dialog context information and performs debate 
reasoning based on the knowledge base to process the 
user’s intent. The template-based interaction agent 
agents assumes an independent function, while work­
ing together to advance the dialog through collaborative 
operations. The Intent Understanding Agent understands 
the user’s intent based on user input and stores important 
Fig. 2  Medical knowledge ontology fragments
 
Fig. 1  The flow chart of the development of the ontology

---

<!-- Page 5 -->

Page 5 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
interacts directly with the user and uses the template 
library to generate dialog content combining user data 
and clinical knowledge to generate dialog.
Each agent focuses on a specific task, which not only 
follows the design principles of multi-agent systems, but 
also helps to improve the maintainability, scalability and 
flexibility of the system. Next, the functionality of these 
agents and the specific implementation of their internal 
components are discussed in depth.
Intention understanding agent
The core task of an intent understanding agent in a 
healthcare dialog system is to accurately identify user 
intentions and their associated entities. Intentions are the 
goals or behaviors that the user expects to achieve, while 
entities are the key information needed to realize those 
intentions. The accuracy of intent understanding is key to 
the effectiveness of a dialog system; incorrect identifica­
tion may result in the system providing irrelevant feed­
back and affecting user satisfaction.
Currently, intent recognition techniques are catego­
rized into three main types: rule-driven, machine learn­
ing, and deep learning. Rule-driven approaches rely on 
expert-defined rules that are easy to understand and 
implement, but have limited scalability. Comparatively, 
machine learning and deep learning methods are able to 
automatically extract recognition rules by learning a large 
amount of labeled data, reducing human intervention 
and improving recognition accuracy, but these methods 
require a large amount of high-quality training data.
In this paper, we semi-automatically construct an 
intent corpus through multi-agent inter-agent communi­
cation and collaboration, combined with ontology struc­
ture (section “Ontology”) and instantiated knowledge 
base (to be introduced in section “Argument reasoning 
agent”). This approach not only improves the utilization 
efficiency of domain knowledge, but also reduces the bias 
between intent recognition and knowledge base reason­
ing, which helps to construct intent understanding mod­
els quickly and efficiently. Figure 4 illustrates how an 
intent understanding agent can utilize the shared cooper­
ation mechanism to acquire and apply intent understand­
ing capabilities.
The acquisition of the ability to understand intent
The functions of an intent understanding agent in a 
healthcare dialog system cover two main areas: entity 
recognition and intent categorization. Entity recognition 
aims to extract key domain concepts from user input. In 
this paper, we achieve this goal by constructing a vocabu­
lary and applying vocabulary matching techniques.
The process of constructing a domain vocabulary is 
briefly described as follows:1) the intentional under­
standing agent sends a request to obtain domain exper­
tise from the argument reasoning agent. 2) The intention 
understanding agent obtains concepts and examples from 
the domain, constructs an initial vocabulary, and expands 
the vocabulary with the Free Thesaurus Thesaurus.
Free Thesaurus is an online thesaurus containing over 
145,800 unique entries. Table 1 shows some examples of 
terminology dictionaries.
In this paper, we adopt a multi-agent communication 
and cooperation mechanism to semi-automatically con­
struct an intent corpus in the following steps:1) Deter­
mine the types of intents based on the concepts and their 
relationships in the ontology.2) Design a matching pat­
tern for each intent, covering entity concepts, attributes, 
relationships and leading statements.3) Instantiate the 
matching patterns using the concepts, relations and attri­
butes in the knowledge base to form the intent corpus.
Intention matching patterns are mainly categorized 
into three types: patterns that ask for a relationship 
Fig. 3  Architecture of a multi-agent system

---

<!-- Page 6 -->

Page 6 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
between two known concepts (e.g., Figure 5), patterns 
that ask for a known concept and a relationship corre­
sponding to another concept (e.g., Figure 6), and patterns 
that ask for attributes within a concept class (e.g., Figure 
7). The corpus for training the intent model is generated 
by continuously instantiating these patterns.
Table 2 lists the 15 types of intentions that can be rec­
ognized by the intention understanding agent. Since the 
entity types in each type of intention are relatively inde­
pendent, this paper uses the plain Bayesian algorithm for 
categorization. The probability formulas for entity cate­
gories and intent types are as follows: 
	
displa y -eq-Equa
Table 1  Examples of term dictionary
Entitiy
Examples
Symptom
redness of eyelids,pain when gazing,swelling of eyelids
Complication
hypertension,diabetes,hyperthyroidism
Drug
teprotumumab,prednisolone,methylprednisolone
Surgery
orbital decompression, squint / lid surgery,radiotherapy
Risk
deterioration risk,occurrence risk,progression risk
Fig. 5  Example of a matching pattern for a concept relationship
 
Fig. 4  A flowchart for obtaining and applying intent understanding capabilities through information sharing between agents

---

<!-- Page 7 -->

Page 7 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
 	•
inline-e q-IEq5 denotes the number of times feature inline-eq-IEq6 
appears in the training data of category inline-eq-IEq7.
 	•
inline-eq-IEq9 denotes the total number of times category inline-eq-IEq10 is in 
the training data.
 	•
inline-eq-IEq12 denotes the total number of different features in 
the training data.
 	•
inline-eq-IEq14  is a smoothing parameter, usually taken as 1, 
which is used to deal with data sparsity and ensure 
that the conditional probability is not zero.
This smoothing technique effectively avoids the zero 
probability problem and enhances the stability and gen­
eralization ability of the model.
Application of the ability to understand intent
In the medical dialog system, the intention recognition 
ability of the intention understanding agent is its core 
function. The process is shown on the right side of Fig. 4 
and consists of the following four steps:
Table 2  Types of intentions
Type of Intent
Explanation
Example
Disease_Prevention
Ask about preventive measures for the disease
How to prevent disease recurrence?
Disease_Symptom
Ask about disease symptoms
What are the usual symptoms of Graves’ eye disease?
Disease_Clinical_Examinations
Inquire about what Clinical Examinations are 
required for diagnosing the disease.
What Clinical Examinations are needed to diagnose Graves’ 
disease?
Diseases_TreatmentOptions
Seeking ways to treat the disease
What treatments are available for Graves?
TreatmentEffect_Complaints
Users are less satisfied with the treatment results.
I’ve been on medication for 3 months now, and I’m a little 
disappointed that the recovery is not too obvious.
TreatmentOption_SideEffects
Ask about the side effects of your treatment plan.
What are the side effects of radiation therapy for hyperthy­
roid eye disease?
TreatmentOption_Lifestyle
Ask about the impact of the treatment plan on 
lifestyle.
Does the drug Sage have an effect on pregnancy 
preparation?
Drug_Usage
Ask how the medication is used
What is the dosage and duration of the medication
Treatment_Effectiveness
Ask about the effectiveness of the treatment plan
Is radiation therapy the best treatment for thyroid eye 
disease.
Replace_TreatmentPlan
Alternative treatment options
Why can’t radiation therapy be used instead of drug therapy?
Lifestyle_Impacts
Impact of lifestyle on disease
Can smoking and drinking lead to worsening of the disease?
Disease_AdvocacySports
Exercises promoted by the disease
What activities should I do to speed up my recovery from 
hyperthyroidism?
Disease_ProhibitedSports
Sports prohibited by the disease
What activities are not allowed with eye diseases?
Disease_AdvocatedFoods
Foods promoted by the disease
What to eat for faster recovery from eye disease?
Disease_ProhibitedFoods
Foods prohibited by the disease
Do you need to avoid spicy and sour foods for 
hyperthyroidism?
Fig. 7  Example of a matching pattern for a concept property
 
Fig. 6  Example of a matching pattern to find a target concept

---

<!-- Page 8 -->

Page 8 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
(1) Entity recognition: extract key entities from user 
input to generate labeled sentences.
(2) Intent classification: determine the specific intent of 
the user.
(3) Obtaining intent-related entities: obtain entities 
directly related to the user’s intent.
(4) Information storage: save the intent type and entity 
information for use in multiple rounds of dialog.
The steps of entity recognition are as follows: 1) Seg­
mentation processing: the input sentences are first seg­
mented to generate a list of words. 2) Lexical matching: 
the list is then traversed and each word is compared with 
the labeled words in the lexical database. 3) Labeling 
entities: words that are successfully matched are labeled 
with the corresponding entity category; words that are 
not matched are labeled with non-entities. 4) Output­
ting the results: finally, the algorithm will output the sen­
tences with lexical annotations that provide the necessary 
detailed information for subsequent intent recognition.
The pseudo-code for entity recognition is shown in 
Algorithm 1.
The intent classification process relies on the results of 
the previous step of entity recognition and consists of the 
following three steps:1) Preprocessing and lexical anno­
tation: first, the user input is processed using Algorithm 
1 to obtain utterances with lexical annotations. Each 
utterance consists of a series of words labeled with lexical 
properties.2) Probability computation: second, based on 
the lexical annotations obtained in the first step, the asso­
ciation probabilities between each lexical annotation and 
each intent type are computed and these probabilities are 
accumulated to form the total probability for each intent 
type. These accumulated probabilities will be stored in an 
array of intent probabilities.3) Intent recognition: finally, 
the intent type with the highest probability is selected 
from the intent probability array as the final intent recog­
nition result.
The pseudo-code for intent classification is shown in 
Algorithm 2.
Once the intent understanding agent recognizes the 
user’s intent, it then needs to identify the intent-related 
entity information, which are the key information needed 
by the dialog system to process the user’s intent. For 
example when a user asks about the side effects of a drug, 
then the name of the drug needs to be recognized so that 
the system can access the side effects of the drug.

---

<!-- Page 9 -->

Page 9 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
Intention-related entity information is divided into two 
categories: mandatory entities and optional entities as 
shown in Table 3. Mandatory entities are the information 
that must be acquired to accomplish intent recognition, 
while optional entities are not required but can help the 
dialog system to provide a more personalized dialog. If 
the user question does not contain all mandatory entities, 
the template-based interaction agent needs to guide the 
user to add relevant information.
All the entity categories entered by the user have 
already been recognized in step 1, so it is only neces­
sary to filter the entity information corresponding to the 
intent types according to the structure defined in Table 3. 
Finally, the obtained intent types and entity information 
are stored for subsequent debating reasoning and mul­
tiple rounds of interactive dialog.
Argument reasoning agent
The core function of a argument reasoning agent is to 
acquire knowledge from external data sources, store it 
in a knowledge base, and utilize that knowledge base for 
logical reasoning. The knowledge base not only contains 
rich medical knowledge that provides the basis for logical 
reasoning, but also directly affects the breadth and depth 
of the questions answered by the dialog system.
Construction of the knowledge base
The source of knowledge was mainly from the open med­
ical literature of PubMed, and the literature was acquired 
by manual screening. Considering the rapid updating 
of medical knowledge, this paper only includes litera­
ture from the last three years and excludes some litera­
ture with low impact factor to ensure the quality of the 
literature base. The medical literature covers four appli­
cation scenarios: prevention, diagnosis, treatment and 
rehabilitation.
This paper adopts a top-down approach to construct 
a knowledge graph, covering three key steps: knowledge 
extraction, knowledge fusion and quality assessment,as 
shown in Fig. 8. The specific processes are as follows:1) 
Knowledge Extraction: Entities, relationships and attri­
butes are extracted from medical literature using SemRep 
tool to form knowledge triples. This step may produce 
duplicate and ambiguous triples. 2) Knowledge Fusion: 
Medical terms are annotated through UMLS(Unified 
Medical Language System) medical vocabulary to elimi­
nate duplicate data and link the triples to the ontology 
layer to complete knowledge fusion. 3) Quality Assess­
ment: The generated knowledge is assessed for complete­
ness, consistency and accuracy to ensure the quality of 
the knowledge graph.
SemRep, short for Semantic Representation, is a 
rule-based natural language processing tool. Based on 
the standardized medical concepts, concept types and 
semantic relationships between concepts in UMLS, it 
extracts “subject-predicate-object” triples from natural 
Table 3  Intent-related entities
Type of Intent
Mandatory Entities
Optional 
Entities
Disease_Prevention
disease name
risk type
Disease_Symptom
disease name
null
Disease_Clinical_Examina­
tions
disease name
null
Diseases_TreatmentOptions
diagnostic result, treatment 
option name
preference
TreatmentEffect_Complaints disease 
name,intervention,treatment 
time
reason
TreatmentOption_SideEffects treatment option name
null
TreatmentOption_Lifestyle
treatment option 
name,lifestyle name
null
Drug_Usage
drug name
time, fre­
quency, 
dose
Treatment_Effectiveness
treatment option name
treatment 
time
Replace_TreatmentPlan
diagnostic 
result,intervention, 
desired treatment 
option,complications
reasons
Lifestyle_Impacts
disease name,lifestyle name
null
Disease_AdvocacySports
disease name
null
Disease_ProhibitedSports
disease name
null
Disease_AdvocatedFoods
disease name
null
Disease_ProhibitedFoods
disease name
null
Fig. 8  Knowledge base construction flowchart

---

<!-- Page 10 -->

Page 10 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
language texts. As shown in Figure 9, the SemRep tool 
is able to recognize the conceptual categories of entities 
in the literature, where the vertical line “ ” is preceded by 
the entity and the vertical line “ ” is followed by the cat­
egory of the entity. Semantic recognition of the text by 
the SemRep tool is able to generate knowledge triples for 
both treatment-cause-sideeffect and treatment-has-con­
traindication categories.
The process of knowledge extraction generates a large 
number of knowledge triples, which may have duplicate 
or ambiguous anomalies and need to be further fused 
to improve the accuracy and usability of the knowledge 
graph. In this paper, UMLS is used to annotate the terms 
so as to solve the ambiguity problem. For duplicate tri­
ples, they are removed. Figure 10 illustrates the process 
of UMLS to standardize different expressions of the same 
entity concept into the same term.
In order to verify the quality of the knowledge graph, 
this paper carries out visual analysis, semantic query and 
other operations on the constructed knowledge graph to 
check the consistency, completeness and accuracy of the 
knowledge, and this process is mainly done manually.
The argument reasoning agent is capable of automati­
cally loading relevant knowledge and performing logi­
cal reasoning to process user intent. The workflow of 
the argument reasoning agent includes the following 
four steps:1) Obtaining the dialog context, including 
the intent type and entity information, from the intent 
understanding agent. 2) Retrieve knowledge related to 
the current dialog context in the knowledge base.3) Per­
form logical reasoning using the retrieved knowledge and 
context information.4) Passes the reasoning results to the 
interaction agent for further processing.The following 
will detail how a argument reasoning agent reasons.
Argument-based interpretable reasoning
Most of the intents can be answered with only a single 
or multi-hop query by the agent based on the knowledge. 
For example, for the “Disease_Symptom” intent type, 
the agent directly obtains entities whose nodes are of 
type Symptoms from the knowledge base. For the “Life­
style_Impact” intent type, it first matches the lifestyle and 
disease nodes and then returns the relationship between 
them. Figure 11 shows a two-hop query for the “Disease_ 
Prevention” intent type: first identifying the disease risk 
factors and then determining the corresponding preven­
tive measures.
However, querying from the knowledge base alone is 
not sufficient to answer all types of intents. For example, 
for the two intent types “Disease_TreatmentOptions” and 
“Replace_TreatmentPlan”, the agent needs to extract the 
arguments for the treatment plans from the knowledge 
base and comprehensively evaluate the feasibility of each 
treatment plan based on the type of argument (for or 
against). In order to realize computable debate reasoning, 
this paper classifies the strength of evidence recommen­
dation into eight types based on the semantic informa­
tion of verbs or adjectives in the medical literature, as 
Fig. 11  Two-hop query with the intent type of Disease_Prevention
 
Fig. 10  Examples of standardization of terminology
 
Fig. 9  Example of SemRep tool parsing results

---

<!-- Page 11 -->

Page 11 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
shown in Table 4. For example, when there is a prohibi­
tion or contraindication in the clinical evidence, the type 
of the evidence is exclusion.
Algorithm 3 describes the argument-based interpre­
table reasoning process of the argument reasoning agent. 
The inputs include intent, entity information, knowledge 
base and thresholds, and the outputs are dialog types and 
reasoning results. The steps of the algorithm are as fol­
lows:1) Identify all relevant treatment options from the 
knowledge base based on intent and entity information 
and initialize the weights.2) Traverse all relevant evi­
dence under each treatment plan, match patient data to 
determine the validity of the evidence, and recalculate 
Table 4  Types of arguments and calculable values
Argument Type
Numeric
for
2
moderately for
4
strongly for
6
confirm
8
oppose
− 2
moderately oppose
−4
strongly oppose
−6
exclude
−8

---

<!-- Page 12 -->

Page 12 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
the weights based on the type of evidence.3) Obtain the 
weights, supporting evidence, and opposing evidence for 
each treatment plan.4)Answer the intent based on the 
results of the reasoning. For the intent of type of treat­
ment option, select the option with a weight greater than 
the threshold; for the intent of alternative treatment plan, 
compare the magnitude of the weights of the two treat­
ment options.
Template-based interaction agent
The interaction agent is responsible for interacting with 
the user in a dialog, generating knowledge-based and 
process-guided dialogs. Knowledge-based dialogs are 
generated by combining dialog templates and reason­
ing results from the argument reasoning agent. Process-guided dialogs, on the other hand, cover the initiation, 
interruption, termination, and information about the 
guiding entity of the dialog, and do not rely on the argu­
ment reasoning agent.
Table 5 shows the dialog templates for process guid­
ance, while Table 6 lists the dialog templates used to 
answer the user’s intent. These templates consist of fixed 
statements and variables, which include the patient’s 
health data and medical knowledge. The dialog templates 
are designed to reduce the workload of the interacting 
agents and increase the response speed.
The workflow between multiple agents from user input 
to system input is as follows:1) The user submits a ques­
tion through the interaction interface and the message 
is forwarded to the Intent Understanding Agent. 2) The 
intent understanding agent recognizes the user’s intent, 
extracts the relevant entity information, and records it in 
the session repository. If there is unrecognized required 
entity information, the interaction agent generates a 
bootstrap statement to obtain this information. Once all 
the required information is collected, the process moves 
to the next step.3) The argument reasoning agent loads 
relevant knowledge from the knowledge base based on 
the intent and entity information and performs logical 
reasoning and sends the result to the interacting agent.4) 
The interaction agent selects the appropriate template 
based on the reasoning results and generates the dialog 
content.
Results
In this paper, a medical dialog platform for Graves’ eye 
disease is constructed using the multi-agent system 
architecture proposed in section “Methods”. The main 
reason for choosing Graves’ eye disease is that the disease 
Table 5  Templates for dialogue guidance
Conversation Guide Type
Template Example
dialogue start
hello.I’m Ice, the medical assistant, how 
can I help you?
conversation break
are you still there? If there are no other 
questions, we will end the conversation.
end of conversation
you are welcome, feel free to ask me 
questions!
entity guidance
what is the {Entity Name}?
Table 6  Templates for each intention
Type of Intent
Template Example
Disease_Prevention
{Disease} prevention measures include {Preventive Measure1}, {Preventive Measure2} …
Disease_Symptom
Common symptoms of {Disease} include {Symptom1},{Symptom2} …
Disease_Clinical_Examinations
The following clinical examinations are usually required for disease: {Exam1}, {Exam2} …
Diseases_TreatmentOptions
In your case, {Treatment Option} is suitable for you.
TreatmentEffect_Complaints
The treatment cycle for {Disease} is long and slow, and the effect is usually noticeable in the second half of 
the treatment. Please maintain patience and good mood, which also has a certain effect on the recovery of 
the disease.
TreatmentOptions_SideEffects
{Treatment Option} may have the following side effects: {Side Effect1},{Side Effect2} …. If you feel serious 
discomfort, please stop taking the medication immediately and go to the hospital for relevant examination.
TreatmentOption_Lifestyle
{Lifestyle} is prohibited/possible during the {Treatment Option}.
Drug_Usage
The instructions for taking the {Drug} are as follows: {Times} per day, {Number of Tablets} per time, before/
after a meal, for a period of {Cycles}.
Treatment_Effectiveness
The {Treatment Plan} was developed in accordance with clinical practice guidelines. The {Treatment Option} 
is valid as indicated by {Evidence} in the clinical guidelines: having a {Diagnosis} takes precedence over the 
{Treatment Option}.
Replace_TreatmentPlan
{Treatment Option 1} is feasible/not feasible in place of {Treatment option 2}. For your current condition, 
according to the {evidence} in the clinical guidelines: having {Symptoms} is for/against {Treatment Option1}.
Lifestyle_ Impacts
{Lifestyle} is beneficial/bad for {Disease}.
Disease_AdvocacySports
The following exercises can be performed: {Exercise1},{Exercise2} to speed up recovery from the {Disease}.
Disease_ProhibitedSports
The following forms of exercise are prohibited for a confirmed {Disease}: {Exercise1},{Exercise2} …
Disease_AdvocatedFoods
Diet can eat {Food1}{Food2} … to supplement nutrition and energy to speed up the recovery of the disease.
Disease_ProhibitedFoods
Avoid the following food items: {Food1}, {Food2} …

---

<!-- Page 13 -->

Page 13 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
has a long treatment period, there may be some adverse 
reactions and the risk of deterioration during the treat­
ment process, and the disease is not widely known. In 
this study, the system performance was comprehensively 
evaluated from both objective and subjective dimensions. 
The objective evaluation metrics include the F1 score for 
intent recognition and the accuracy and usage rate of dia­
log generation, while the subjective evaluation measures 
the user experience of using the system mainly by means 
of questionnaires.
Intent recognition performance test
Intent recognition performance testing aims to evaluate 
the accuracy and performance of intent recognition mod­
els. In order to closely match the real input scenarios, this 
study collects patient questions from the online Q & A 
website “Seek Medical Help”1, labels their intent types, 
and constructs a test set. In order to ensure the reliability 
of the test results, the data distribution was balanced by 
discarding the part with too many intent types and add­
ing the ones with fewer intent types, so that the number 
of each intent type was kept at about 50.
The test set is fed into the intent model, and four results 
are obtained by comparing the actual output intent type 
×with the expected intent type y: TP (True Positive), 
FP (False Positive), TN (True Negative), and FN (False 
Negative).
The TP prediction is positive and correct; the FP pre­
diction is positive and incorrect; the TN prediction is 
negative and correct; and the FN prediction is negative 
and incorrect;
In this paper, the performance of the model is evalu­
ated using the F1 score, which is calculated using the fol­
lowing formula: 
1 Seek Medical Help: https://www.xywy.com/
	
di s play- e
q-E
qub
The formula combines Precision and Recall to provide a 
comprehensive metric to measure the accuracy and com­
prehensiveness of the model in positive class prediction. 
According to the data in Table 7, the average F1 score for 
intent recognition reaches 85%, indicating the effective­
ness of the automatic construction of the intent corpus 
and the plain Bayesian algorithm proposed in this paper 
for the intent recognition method.
Lower F1 scores for certain intent types may be caused 
by training data that does not cover the linguistic habits 
of a wide range of users due to insufficient feature extrac­
tion or data volume, reasons. For this reason, subsequent 
optimization of the intent model will optimize the intent 
recognition model by ensuring professionalism and 
consistency in data annotation, expanding the dataset 
through data enhancement or external data sources, and 
other efforts.
User test
In evaluating the Graves’ Eye Dialog system, we first 
deployed it on a server and invited 15 physicians from 
our partner hospitals to participate in the test. Before 
starting to use the system, we described in detail the 
basics of Graves’ disease and the scenarios in which the 
system would be used, and asked the physicians to enter 
as many types of questions as possible during testing to 
simulate possible patient inputs in the clinic.
In the process of using the system, the user can evalu­
ate each response by clicking the thumb icon of “up” or 
“down”, where “up” indicates satisfaction and “down” 
indicates dissatisfaction. The correct response rate and 
usage rate of each intent were calculated by counting the 
number of interactions and negative feedback of each 
intent. The formula is as follows: 
	
display- e
q-Equ c
The formula for the probability of intent usage is as 
follows: 
	
displ a
y-e q-Equd
Based on the data in Table 8, we found that users are 
most concerned about the treatment phase, especially the 
issue of side effects of drugs. This reflects that patients 
Table 7  F1 score for each type of intention
Type of Intent
F1
Disease_Prevention
83%
Disease_Symptom
84%
Disease_Clinical_Examinations
86%
Diseases_TreatmentOptions
82%
TreatmentOption_SideEffects
93%
TreatmentEffect_Complaints
84%
TreatmentOption_Lifestyle
88%
Drug_Usage
75%
Treatment_ Effectiveness
91%
Replace_ TreatmentPlan
94%
Lifestyle_Impacts
85%
Disease_AdvocacySports
83%
Disease_ ProhibitedSports
84%
Disease_AdvocatedFoods
89%
Disease_ProhibitedFoods
85%

---

<!-- Page 14 -->

Page 14 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
have doubts about the advice provided by doctors or the 
system. Meanwhile, 8% of users expressed dissatisfaction 
with the treatment effect, which suggests that we need to 
enhance the emotional calming function of the system. 
In addition, the low percentage of inquiries about the 
lifestyle of the disease suggests the need to enhance the 
knowledge of postoperative life guidance.
The system’s correct response rate for all types of inten­
tions exceeded 95%, which demonstrated the efficient 
capability of the multi-agent dialog system in intention 
recognition.
However, there are limitations in assessing the accu­
racy of the system’s response only through the negative 
feedback button. Users tend to express dissatisfaction 
only when the system makes serious errors.
In order to further assess patients’ experiences with the 
multi-agent dialog system, a questionnaire was designed 
and implemented in this study. During the questionnaire 
construction process, this study referred to the assess­
ment metrics used in the existing literature and incorpo­
rated the relevance of the application domains, including 
the assessment metrics commonly used in the applica­
tion domains such as teleconsultation [33, 34], virtual 
clinics [35], and chronic disease management applica­
tions [36], and excluded metrics that were not relevant 
to the objectives of this study, such as the accessibility of 
monitoring devices [37]. Ultimately, the questionnaire 
assessed the patient experience in terms of the follow­
ing nine dimensions: ease of use of the system, timeliness 
of communication, quality of communication, quality of 
care, reliability, patient preference, emotional experience, 
user engagement, and overall satisfaction.
Participants were asked to rate three different online 
medical Q&A systems, including online physician-based Q&A systems (e.g., Good Doctor2, Family Doc­
2 Good Doctor: https://www.haodf.com/
tor3, etc.),traditional medical encyclopedic Q&A systems 
(e.g., Ask Me Anything4, etc.), and the multi-agent dialog 
system proposed in this paper. Online physician-based 
Q&A systems usually require users to make an appoint­
ment and pay a fee to get a doctor’s consultation, whereas 
traditional medical encyclopedia Q&A systems require 
users to manually type in questions and filter the answers 
themselves.The rating scale was on a scale of 1 to 10. A 
total of 15 valid questionnaires were collected in this 
study, and all participants were physicians. In terms of 
data processing, for the same assessment dimension of 
the same type of system, we calculated the average of all 
scores to derive the statistical results, which are detailed 
in Table 9.
As can be seen in Table 9, in the dimensions of com­
munication quality, medical quality, reliability, patient 
preference, and user engagement, the performance of 
the multi-agent dialogue system is close to that of the 
online doctor-based Q&A system, and far exceeds that 
of the traditional medical encyclopedia Q&A system, 
showing the ability to personalize and professionalize the 
service. In terms of ease of use, timeliness of communi­
cation, and overall satisfaction, the multi-agent dialog 
system outperforms the other two systems, which may 
be attributed to its convenient Q&A mode that does not 
require an appointment. In terms of emotional experi­
ence, although the multi-agent dialog system is ahead of 
the traditional encyclopedia Q&A systems, there is still 
room for improvement compared with the online doctor-based Q&A system. Traditional medical encyclopedia 
Q&A systems scored lower on several dimensions, pos­
sibly due to their lack of real-time interaction, personal­
ized service, emotional intelligence, and reliability, which 
together affect user experience and satisfaction.
3 Family Doctor: https:​//w​ww.familydoc​to​r​.com.cn
4 Ask Me Anything: https://www.120ask.com/
Table 8  Distribution of usage and accuracy of intention types
Type of Intent
Usage
Accuracy
TreatmentOption_SideEffects
16%
97.6%
Diseases_TreatmentOptions
12%
98.4%
Drug_Usage
11%
96.8%
Treatment_Effectiveness
9%
96.3%
TreatmentEffect_Complaints
8%
95.0%
Disease_Symptom
7%
96.3%
Replace_TreatmentPlan
7%
96.4%
Disease_Prevention
6%
97.3%
Disease_ProhibitedSports
5%
96.1%
Lifestyle_Impacts
5%
99.1%
Disease_AdvocacySports
4%
97.4%
Disease_AdvocatedFoods
4%
97.6%
Disease_ProhibitedFoods
3%
97.4%
Disease_Clinical_Examinations
2%
98.3%
Table 9  Average patient experience scores for online doctor 
based Q&A system,traditional medical encyclopedia Q&A system, 
and multi-agent dialog system
Assessment Dimension 
(1–10 points)
Online Doctor 
Based Q&A 
System
Traditional 
Medical Ency­
clopedia Q&A 
System
Multi-agent 
Dialog 
System
ease of use
8.0
6.5
8.3
timeliness of 
communication
8.5
6.2
9.0
quality of communication 9.1
6.8
8.8
quality of care
9.3
6.3
9.1
reliability
9.5
7.5
9.3
patient preference
9.8
5.5
9.6
emotional experience
9.7
4.8
8.5
user engagement
9.6
6.1
9.5
overall satisfaction
9.3
5.3
9.6

---

<!-- Page 15 -->

Page 15 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
In conclusion, the multi-agent dialogue system devel­
oped in this study has achieved significant results in 
enhancing the patient experience and is able to provide 
personalized care close to professional healthcare ser­
vices. With the continued optimization of key technolo­
gies such as emotion recognition, it is expected that the 
system will partially assume the functions of physicians 
in the future, helping to alleviate the current strain on 
healthcare resources.
Comparison test
In this study, ChatGPT, a current popular chat dialog 
model, is selected for comparison. Based on the dialog 
context of user-system interaction described in section 
“User test”, we constructed a patient case library with the 
aim of comparing the functional differences between the 
multi-agent dialog system proposed in this paper and the 
ChatGPT dialog system. In constructing the patient case 
base, this study excluded patient conditions with a high 
degree of similarity and added individualized patient 
cases based on objective knowledge of clinical guide­
lines to ensure that the diversity of patient conditions 
and individual needs were met. The personalized patients 
specifically considered complications specific to thyroid 
eye disease, such as hyperthyroidism, and high-risk risk 
factors, such as hypertension. Ultimately, the constructed 
case library contains 32 cases, of which 16 are base cases, 
dealing with prevention and diagnostic issues in thy­
roid eye disease; 10 are co-morbid cases; and 6 take into 
account patient preferences, such as pregnancy. Each 
case consists of three parts: the patient’s clinical presen­
tation/past medical history, the problem, and the reason­
ing results.
This paper compares the performance of the systems 
on two dimensions: personalized reasoning and inter­
pretability capabilities. The personalized reasoning 
capability covers four main steps: intent recognition, 
entity guidance, introduction of dialog context knowl­
edge, and debate reasoning, requiring the system to have 
a complete reasoning chain. Interpretability capabil­
ity measures whether the system’s reasoning results are 
easy to understand from the perspective of dialog result 
presentation.
In order to test the system’s personalized reasoning and 
interpretability capabilities, this study invited 16 doc­
tors to participate in the experiment, divided into two 
groups of 8 each. One group used the multi-agent system 
and the other group used ChatGPT, and both groups of 
physicians used the system as a clinical decision-mak­
ing Q&A aid. We simulated patient inputs based on the 
case, and the doctors could view the patient’s inputs and 
the system’s outputs for the patient’s current contextual 
information on the web side. Doctors can indicate their 
support or oppose to the output of the system by ticking 
or crossing the box. If the doctor does not approve of the 
system’s output, he/she needs to give feedback to the sys­
tem on why the output does not make sense or make sug­
gestions. At the end of the experiment, physicians rated 
the effectiveness of the use of ChatGPT and the multi-agent system in clinical Q&A assisted decision making.
The assessment dimensions included five questions: 1) 
whether the patient’s personalized intention could be rec­
ognized and responded to; 2) whether the patient’s per­
sonalized data could be guided and collected; 3) whether 
arguments could be used rationally and reasoned accu­
rately based on the conversation context; 4) whether the 
decision outcome took into account the patient’s person­
alized needs; and 5) whether the decision outcome was 
interpretable. For the same assessment dimensions of the 
same system, we calculated the average of all scores, and 
the results are detailed in Table 10.
Based on the evaluation scores shown in Table 10, this 
study compares the performance of a multi-agent dialog 
system with ChatGPT in clinical Q&A-assisted deci­
sion making. The results show that the multi-agent sys­
tem significantly outperforms ChatGPT on several key 
dimensions, including: personalized intent recognition 
and response (9.4 vs. 6.1 points), personalized data guid­
ance and collection (9.2 vs. 6.3 points), contextual argu­
ment use and reasoning accuracy (9.3 vs. 6.7 points), 
personalized needs consideration (9.6 vs. 5.3 points), and 
interpretability of decision outcomes (9.1 vs. 6.2 points). 
Further analyzing the feedback suggestions from doctors, 
this study finds that ChatGPT fails to effectively guide 
patients to input necessary data and introduce relevant 
knowledge for reasoning in a specific dialogue context, 
resulting in its limited reasoning ability in most Q&A 
scenarios. In contrast, the multi-agent dialogue system 
proposed in this paper is able to effectively guide patients 
to input necessary data and introduce relevant knowl­
edge for logical reasoning based on the context, and 
Table 10  Average scores of ChatGPT and multi-agent dialogue 
systems on personalized reasoning and interpretability 
assessment questions
Survey Questions
ChatGPT
Multi-agent 
System
patient’s personalized intent can be recog­
nized and responded to
6.1
9.4
patient’s personalized data can be directed 
and collected
6.3
9.2
is the ability to rationalize the use of argu­
ments and reason accurately based on the 
context of the conversation
6.7
9.3
whether the outcome of the decision takes 
into account the individualized needs of the 
patient
5.3
9.6
whether the outcome of the decision is 
interpretable
6.2
9.1

---

<!-- Page 16 -->

Page 16 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
thus performs better in terms of personalized reasoning 
capability.
Fig. 12 and Fig. 13 show a comparison case between 
ChatGPT and a multi-agent dialog system in the same Q 
& A scenario, respectively. The left part of Fig. 12 reveals 
the inadequacy of ChatGPT’s ability to guide and acquire 
information, which limits its ability to provide personal­
ized medical advice. In contrast, the multi-agent dialogue 
system proposed in this study is capable of accurately 
identifying the type of patient’s intention (TreatmentEf­
fect_Complaints) and guiding the patient to provide the 
necessary medical information (intervention) based on 
the intention-related entities listed in Table 3, which 
enables it to provide personalized medical advice.
In the left part of Figure 13, ChatGPT fails to perform 
personalized reasoning when confronted with personal­
ized patient information with more general answers. In 
contrast, the multi-agent dialog system in this study was 
able to accurately identify the intent as “Replace_Treat­
mentPlan”, obtain information about the entities associ­
ated with the intent (diagnostic result, complications, 
intervention, and desired treatment option), and reason 
logically based on the evidence in the clinical guidelines 
and the patient’s information, ultimately providing an 
interpretable dialog result.
In summary, the multi-agent system proposed in this 
paper demonstrates significant advantages in providing 
personalized services and enhancing decision interpret­
ability. In contrast, ChatGPT’s performance in terms of 
Fig. 13  Comparison with ChatGPT - example 2
 
Fig. 12  Comparison with ChatGPT - example 1

---

<!-- Page 17 -->

Page 17 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
personalized service and interpretability has room for 
improvement, which limits its wide application in clini­
cal decision support. Future research will aim to validate 
the effectiveness and reliability of multi-agent systems 
in a wider range of clinical scenarios and larger user 
groups to ensure their broad applicability in real-world 
applications.
In the subsequent sections, this paper will further ana­
lyze in detail two personalized cases during user-system 
interactions in order to delve deeper into the advantages 
of multi-agent dialogue systems in terms of personalized 
reasoning and interpretability.
Discussion
In this section, we demonstrate the effectiveness of 
our system architecture through two case studies. The 
patient’s condition and needs in the cases are designed 
based on the medical literature on Graves’ disease, while 
the dialog content is generated by the user interacting 
with the system in a set dialog context.
Case study 1: context-aware treatment decision and 
interpretable reasoning
Background: Beck has Graves’ eye disease and is taking 
medication for it. Due to the long duration of drug treat­
ment and the lack of significant improvement in symp­
toms, the current treatment plan was questioned when it 
was known that the relative recovered quickly after radio­
therapy.Below is Beck’s conversation with the system.
The case involves four types of intentions: complaints 
about treatment effects, substitution of treatments, ask­
ing about medication side effects, and post-operative life­
style. First, Beck complains about the ineffectiveness of 
the medication (line 2), which is recognized by the intent 
understanding agent as TreatmentEffect_Complaints.
The intent understanding agent recognizes the intent’s 
relevant entity information based on the intent-related 
entities table in Table 3: Disease and Dosing Cycle, but 
it lacks the mandatory entity information: the name of 
the medication. Thus, the intent understanding agent 
sends the unavailable entity name, i.e., the drug name, 
to the template-based Interaction Agent, which in turn 
generates the dialogue guiding statements (line 3). After 
the dialog system obtains the complete intent and entity 
information, the argument reasoning agent first obtains 
the treatment period of the drug (6 months) and com­
pares it with the patient’s medication time (3 months) to 
reason that the drug has a slower response. After acquir­
ing the reasoning results, the template-based interac­
tion agent generated a dialog (line 5) using the template 
library. Subsequently, based on the user input, the 
intent understanding agent recognizes the intent type as 
Replace_TreatmentPlan and reuses the entity informa­
tion of the previous intent (Disease: Graves, Intervention: 
prednisolone) and obtains the treatment plan radiother­
apy for the user’s goal from the dialog.According to Table 
3, the template-based interaction agent guides the user 
to enter the required entity for this intention: complica­
tion (line 7). The argument reasoning agent finds the rel­
evant arguments in radiotherapy and prednisolone from 
the knowledge base and uses Algorithm 3 for debate 
reasoning.
As shown in Figure 14, the argument reasoning agent 
obtains a total of 3 arguments, and the radiotherapy and 
prednisolone treatment regimens are each supported by 
1 piece of evidence of type for (weight 2), but the radio­
therapy treatment regimen has an additional piece of 
evidence of type exclude (weight −8). Since the weight 
of the radiotherapy treatment regimen is less than 0 and 
the prednisolone treatment regimen is greater than 0, the 
01 Agent:Hello.I’m Ice, the medical assistant, how can I help you?
02 Beck :I have Graves’ disease and have been on medication for 3 months with no noticeable results and I am very disappointed with this.
03 Agent:What medications are you currently taking?
04 Beck:Prednisolone
05 Agent:The treatment cycle for {graves} is long and slow, and the effect is usually noticeable in the second half of the treatment. Please maintain 
patience and good mood, which also has a certain effect on the recovery of the disease
06 Beck:My relative was also tested for Graves at this hospital in the first half of the year and he recovered quickly after radiotherapy. Why can’t I also 
have the more effective radiation therapy and instead have the drug immunotherapy which has a much slower recovery period.
07 Agent:Do you have a disease other than Graves?
08 Beck: Yes, I also suffer from high blood pressure.
09 Agent:{Radiotherapy} is not feasible in place of {Prednisolone}. For your current condition, according to the {avoid the use of orbital radiation 
therapy in patients with hypertension or diabetic retinopathy, which increases the risk of cancer} in the clinical guidelines:having {hypertension} is 
against {radiotherapy}.
10 Beck:Okay, I understand.What are the side effects of the medications I am currently taking?
11 Agent:{Prednisolone} may have the following side effects: {elevated blood pressure, blood sugar},{increased risk of infection}. If you feel serious 
discomfort, please stop taking the medication immediately and go to the hospital for relevant examination.
12 Beck: I would like to ask what should be taken care of in terms of lifestyle.
13 Agent:Diet can eat {protein foods},{Vitamin B foods}to supplement nutrition and energy to speed up the recovery of the disease.Avoid the follow­
ing food items: {foods high in iodine}.The following forms of exercise are prohibited for a confirmed {graves}:{certain strenuous exercises}.
14 Beck:Thank you for your advice!
15 Agent:You are welcome, feel free to ask me questions!

---

<!-- Page 18 -->

Page 18 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
argument reasoning agent reasons that the radiotherapy 
treatment regimen cannot be used for the patient. The 
argument reasoning agent sends the reasoning result and 
the evidence against radiotherapy to the template-based 
interactive agent. The template-based interaction agent 
generates a dialog using the template library based on the 
reasoning and knowledge of the debate reasoning agent 
(line 9).
In line 10, the user’s intent type is TreatmentOption_
SideEffects, and the required entity information (disease 
name, drug name) associated with this intent type has 
been obtained from the previous dialog (lines 2 to 5), so 
the argument reasoning agent finds the side effects of the 
drug from the knowledge base based on the disease and 
drug name. The template-based interaction agent gener­
ated the dialog by matching the side effects of the drug 
with the variables in the template library (line 11).
In line 12, the user asks about the lifestyle of Graves’ 
eye disease. According to Table 4.3, the intent types Dis­
ease_AdvocacySports, Disease_ProhibitedSports, Dis­
ease_AdvocatedFoods, 
and 
Disease_ProhibitedFoods 
are sub-intents of the lifestyle intent type. Therefore, 
the argument Reasoning agent acquires the knowledge 
related to these 4 types of intents from the knowledge 
base and passes it to the Interaction agent, which gener­
ates the dialog (line 13).
As the dialog proceeds, the intent understanding agent 
continuously recognizes intent and entity information 
from the user input. This information constitutes the 
intent tree structure, which is stored in the Intent-Entity 
Record Repository. Figure 15 illustrates the intent tree 
for the case. The fact that entity information of different 
intent types can be used in conjunction with each other 
indicates that the dialog system has a certain level of con­
textual understanding and can effectively handle complex 
dialog tasks.
Case study 2: preference-aware treatment 
recommendation and personalized dialogue
Background: Alice, 30 years old, has Graves’ hyperthy­
roidism and is currently on medication. Due to advice 
from her family, Alice would like to get pregnant as soon 
as possible, but she is concerned that her current medi­
cation may be interfering with pregnancy preparation. 
Below is Alice’s conversation with the system.
The case again involves multiple intentions. First, 
Alice asks if the medication she is currently taking will 
affect pregnancy (line 1). After learning that the medi­
cation does affect pregnancy preparation (line 2), Alice 
raises the need for alternative treatment options (line 
3). It is important to note that, unlike Case 1, Alice is 
not sure which treatment options would treat Graves’ 
Fig. 14  The knowledge fragment corresponding to the intention of Replace_TreatmentPlan in the case

---

<!-- Page 19 -->

Page 19 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
hyperthyroidism without affecting pregnancy prepara­
tion, so her intent type is a request for the system to pro­
vide appropriate treatment options.
The argument reasoning agent looks up all possible 
treatment options and their associated arguments based 
on the relevant entity information for that intent type: 
pregnancy preparation (preference) and Graves’ hyper­
thyroidism (diagnosis). Using Algorithm 3 to calculate 
the weight of each treatment option, propylthiouracil 
was ultimately determined to be the appropriate treat­
ment choice, which not only met Alice’s preference but 
also effectively treated her condition. To be on the safe 
side, Alice asks about the side effects of the drug (line 
5) and the dosage of the drug (line 7). lines 9 to 12 are 
knowledge-base independent dialogs, where the agent 
proactively asks the user if he has any other questions, 
and after receiving a clear no, the system calls the end-of-dialog statement, which says that the user is welcome to 
ask questions at any time.
Conclusions
In this study, a medical dialog system was constructed 
using multi-agent technology, aiming to enhance the 
efficiency and quality of doctor-patient communication 
through an innovative system architecture. The func­
tional modules of each agent are specified in the study, 
and the inter-agent interaction and cooperation mecha­
nism is designed to enhance the flexibility and scalability 
of the system.
In the experimental evaluation phase, the proposed 
multi-agent dialog system achieved an average F1 score 
of 85% on the intention recognition task. The average 
question and answer accuracy of the system exceeds 95% 
through a simulation test with 15 physicians. User feed­
back shows that the multi-agent system is able to provide 
personalized medical services close to the level of pro­
fessional doctors, which significantly improves the user 
experience. Compared with the current popular large 
language model ChatGPT, the multi-agent system con­
structed in this study has obvious advantages in terms of 
personalized reasoning and interpretability.
01 Alice: I have Graves’ hyperthyroidism and I am currently taking Sage, will this medication affect my pregnancy preparation?
02 Agent: {Pregnancy} is prohibited during the {Sage}.
03 Alice: I want to prepare for pregnancy right away, can you give me a replacement drug?
04 Agent: In your case, {propylthiouracil} is suitable for you.
05 Alice: And what are the side effects of this medicine?
06 Agent: {propylthiouracil} may have the following side effects: {causing a rash},{abnormal liver function} and {causing a decrease in white blood 
cells}. If you feel serious discomfort, please stop taking the medication immediately and go to the hospital for relevant examination.
07 Alice: Okay, I understand. What is the dose of propylthiouracil?
08 Agent:The instructions for taking the {propylthiouracil} are as follows: {3} per day, {1} per time, after a meal, for a period of {2 months}.
09 Alice: Okay, thanks.
10 Agent: You’re welcome, are there any other questions?
11 Alice: No more for now.
12 Agent: Okay, feel free to ask any questions.
Fig. 15  Case1 corresponding dialogue intent tree

---

<!-- Page 20 -->

Page 20 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
This paper further provides a detailed analysis of two 
dialog cases, demonstrating the ability of the multi-agent 
system in providing accurate and fluent dialog. Overall, 
this study provides a convenient and efficient new way for 
doctor-patient communication, which is a positive con­
tribution to the development of medical dialog systems.
In the future, we plan to further extend the function­
ality of the multi-agent system. First, we will introduce 
sentiment analysis tools to enhance the user experience. 
In addition, we will enhance the input-output capabilities 
of the system, such as adding speech recognition. Finally, 
given the sensitive nature of conversations in the medi­
cal field, we will enhance privacy protection measures to 
ensure that the security and privacy of patient informa­
tion is not compromised.
Acknowledgements
The authors thank the director and physicians from the Information Center 
Department of the Third People’s Hospital of Hubei Province for their support 
in system evaluation and testing. Consent for acknowledgement has been 
obtained.
Author contributions
LX conceived the study and designed the research framework. PL 
implemented the system, conducted the experiments, and drafted the 
manuscript. LX supervised the research and provided critical revisions to the 
manuscript. Both authors read and approved the final manuscript.
Funding
Not applicable.
Data availability
The datasets generated and/or analysed during the current study are not 
publicly available due to institutional policies and confidentiality agreements 
but are available from the corresponding author on reasonable request.
Declarations
Ethics approval and consent to participate
This study involved system evaluation by physicians but did not involve 
patient data, human tissue, or clinical interventions. According to institutional 
guidelines, formal ethical approval was not required.
Consent for publication
Not applicable.
Competing interests
The authors declare no competing interests.
Received: 30 June 2023 / Accepted: 13 April 2026
References
1.	
Laranjo L, Dunn AG, Tong HL, Kocaballi AB, Chen JA, Bashir R, et al. Conversa­
tional agents in healthcare: a systematic review. J Am Med Inf Assoc: JAMIA. 
2018;25(9):1248–58. https:/​/doi.or​g/10.10​93/j​amia/ocy072.
2.	
Car LT, Dhinagaran DA, Kyaw BM, Kowatsch T, Joty SR, Theng YL, et al. Conver­
sational agents in health care: scoping review and conceptual analysis. J Med 
Internet Res. 2020;22(8):e17158. https:/​/doi.or​g/10.21​96/1​7158.
3.	
Sosale A, Shaikh M, Shah A, Chawla R, Makkar BM, Kesavadev J, et al. Real-world effectiveness of a digital therapeutic in improving glycaemic control in 
south asians living with type 2 diabetes. Diabetes. 2018;67(Supplement_1). 
https:/​/doi.or​g/10.23​37/d​b18-866-P.
4.	
Wilson N, Macdonald E, Mansoor OD, Morgan J. In bed with siri and google 
assistant: a comparison of sexual health advice. BMJ. 2017;359:j5635. ​h​t​t​p​s​:​/​/​d​
o​i​.​o​r​g​/​1​0​.​1​1​3​6​/​b​m​j​.​j​5​6​3​5​.​
5.	
Rhee H, Allen JF, Mammen J, Swift MD. Mobile phone-based asthma 
self-management aid for adolescents (masmaa): a feasibility study. PPA. 
2014;8:63–72. https:/​/doi.or​g/10.21​47/P​PA.S53504.
6.	
Galescu L, Allen JF, Ferguson G, Quinn J, Swift MD. Speech recognition in a 
dialog system for patient health monitoring. 2009 IEEE International Confer­
ence on Bioinformatics and Biomedicine Workshop. 2009, 302–07.
7.	
Moreno JC, Sánchez-Anguix V, Alberola JM, Julián V, Botti. V.J.: a conversa­
tional agent for medical disclosure of sexually transmitted infections. Hybrid 
Artif Intel Syst. 2022.
8.	
Nguyen T-T, Sim K, Kuen ATY, O’Donnell RR, Lim ST, Wang W, et al. Designing 
ai-based conversational agent for diabetes care in a multilingual context. 
Pacific Asia Conference on Information Systems. 2021.
9.	
Elmasri D, Maeder. A.J.: a conversational agent for an online mental health 
intervention. Brain Inf Health. 2016.
10.	 Wang H, Zhang Q, Ip MS-M, Lau JT-F. Social media–based conversational 
agents for health management and interventions. Computer. 2018;51(8):26–
33. https:/​/doi.or​g/10.11​09/M​C.2018.3191249.
11.	 Kowatsch T, Nißen M, Shih C-HI, Rüegger D, Volland D, Filler A, et al. Text-based healthcare chatbots supporting patient and health professional teams: 
preliminary results of a randomized controlled trial on childhood obesity. 
2017.
12.	 Gao J, Galley M, Li L. Neural approaches to conversational ai. The 41st Inter­
national ACM SIGIR Conference on Research & Development in Information 
Retrieval. 2018.
13.	 Mallios S, Bourbakis N. A survey on human machine dialogue systems. 2016 
7th International Conference on Information, Intelligence, Systems & Applica­
tions (iisa). IEEE; 2016, pp. 1–7.
14.	 McTear MF. Spoken dialogue technology: enabling the conversational user 
interface. ACM Comput Surv. 2002;34(1):90–169. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​4​5​/​5​0​5​
2​8​2​.​5​0​5​2​8​5​.​
15.	 Giorgino T, Azzini I, Rognoni C, Quaglini S, Stefanelli M, Gretter R, et al. Auto­
mated spoken dialogue system for hypertensive patient home management. 
Int J Multiling Med Inf. 2005;74(2–4):159–67. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​i​j​m​e​d​i​n​
f​.​2​0​0​4​.​0​4​.​0​2​6​.​
16.	 Fitzpatrick KK, Darcy A, Vierhile M. Delivering cognitive behavior therapy to 
young adults with symptoms of depression and anxiety using a fully auto­
mated conversational agent (woebot): a randomized controlled trial. JMIR 
Ment Health. 2017;4(2):7785. https:/​/doi.or​g/10.21​96/m​ental.7785.
17.	 Beveridge M, Fox J. Automatic generation of spoken dialogue from medical 
plans and ontologies. J Educ Chang Biomed Inf. 2006;39(5):482–99. ​h​t​t​p​s​:​/​/​d​o​
i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​j​b​i​.​2​0​0​5​.​1​2​.​0​0​8​.​
18.	 Miner AS, Milstein A, Schueller S, Hegde R, Mangurian C, Linos E. Smart­
phone-based conversational agents and responses to questions about 
mental health, interpersonal violence, and physical health. JAMA Intern Med. 
2016;176(5):619–25. https:/​/doi.or​g/10.10​01/j​amainternmed.2016.0400.
19.	 Radziwill NM, Benton MC. Evaluating quality of chatbots and intelligent 
conversational agents. arXiv preprint arXiv:1704.04579 (2017.
20.	 Young S, Gašić M, Thomson B, Williams JD. Pomdp-based statistical spoken 
dialog systems: a review. Proc. IEEE. 2013;101(5):1160–79. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​
1​0​9​/​J​P​R​O​C​.​2​0​1​2​.​2​2​2​5​8​1​2​.​
21.	 Zhang Z, Takanobu R, Zhu Q, Huang M, Zhu X. Recent advances and 
challenges in task-oriented dialog systems. Sci China Technol Sci. 
2020;63(10):2011–27. https:/​/doi.or​g/10.10​07/s​11431-020-1692-3.
22.	 Wen T-H, Vandyke D, Mrksic N, Gasic M, Rojas-Barahona LM, Su P-H, et al. A 
network-based end-to-end trainable task-oriented dialogue system. arXiv 
preprint arXiv:1604.04562 (2016.
23.	 Liu B, Lane I. An end-to-end trainable neural network model with belief track­
ing for task-oriented dialog. arXiv preprint arXiv:1708.05956 (2017.
24.	 Wang Y-H, Hsu J-H, Wu C-H, Yang. T.-H.: transformer-based empathetic 
response generation using dialogue situation and advanced-level definition 
of empathy. 2021 12th International Symposium on Chinese Spoken Lan­
guage Processing (ISCSLP). IEEE; 2021, pp. 1–5.
25.	 Choudhary R, Kawahara D. Grounding in social media: an approach to build­
ing a chit-chat dialogue model. arXiv preprint arXiv:2206.05696 (2022.
26.	 Kasahara T, Kawahara D, Tung N, Li S, Shinzato K, Sato T. Building a personal­
ized dialogue system with prompt-tuning. arXiv preprint arXiv:2206.05399 
(2022.
27.	 Saha T, Saha S, Bhattacharyya P. Towards sentiment aided dialogue policy 
learning for multi-intent conversations using hierarchical reinforcement

---

<!-- Page 21 -->

Page 21 of 21
Liu and Xiao BMC Medical Informatics and Decision Making          (2026) 26:276 
learning. PLoS One. 2020;15(7):0235367. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​3​7​1​/​j​o​u​r​n​a​l​.​p​o​n​e​
.​0​2​3​5​3​6​7​.​
28.	 Saha T, Saha S, Bhattacharyya P. Towards sentiment-aware multi-modal 
dialogue policy learning. Cogn Comput. 2022;14(1):246–60. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​
0​.​1​0​0​7​/​s​1​2​5​5​9​-​0​2​0​-​0​9​7​6​9​-​7​.​
29.	 Gordon-Hall G, Gorinski PJ, Lampouras G, Iacobacci I. Show us the way: learn­
ing to manage dialog from demonstrations. arXiv preprint arXiv:2004.08114 
(2020.
30.	 Algherairy A, Ahmed, Ahmed M. M.: a review of dialogue systems: current 
trends and future directions. Neural Comput Applic. 2024;36(12):6325–51. 
https:/​/doi.or​g/10.10​07/s​00521-023-09322-1.
31.	 El-Sappagh S, Franda F, Ali F, Kwak KS. Snomed ct standard ontology based 
on the ontology for general medical science. BMC Med Inf Decis Mak. 
2018;18(1). https:/​/doi.or​g/10.11​86/s​12911-018-0651-5.
32.	 Chatterjee A, Prinz A, Gerdes MW, Martinez, Martinez S. An automatic 
ontology-based approach to support logical representation of observable 
and measurable data for healthy lifestyle management: proof-of-concept 
study. J Med Internet Res. 2021;23(4):e24656. https:/​/doi.or​g/10.21​96/2​4656.
33.	 Palcu P, Munce S, Jaglal S, Allin S, Chishtie J, Silverstein A, et al. Understanding 
patient experiences and challenges to osteoporosis care delivered virtually 
by telemedicine: a mixed methods study. Osteoporos Int. 2020;31(2):351–61. 
https:/​/doi.or​g/10.10​07/s​00198-019-05182-5.
34.	 Itamura K, Rimell FL, Illing EA, Higgins TS, Ting JY, Lee MK, et al. Assessment 
of patient experiences in otolaryngology virtual visits during the covid-19 
pandemic. Oto Open. 2020;4(2):2473974–20933573. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​7​7​/​
2​4​7​3​9​7​4​X​2​0​9​3​3​5​7​3​.​
35.	 O’Reilly D, Carroll H, Lucas M, Sui J, Al Sendi M, McMahon D, et al. 
Virtual oncology clinics during the covid-19 pandemic. Ir J Med Sci. 
2021;190(4):1295–301. https:/​/doi.or​g/10.10​07/s​11845-020-02489-9.
36.	 Anderson K, Burford O, Emmerton L. Mobile health apps to facilitate self-care: 
a qualitative study of user experiences. PLoS One. 2016;11(5):0156164. https:/​
/doi.or​g/10.13​71/j​ournal.pone.0156164.
37.	 Catalán-Matamoros D, Lopez-Villegas A, Tore-Lappegard K, López-Liria R. 
Correction: patients’ experiences of remote communication after pacemaker 
implant: the NORDLAND study. PLoS One. 2019;14(7):e0219584. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​
g​/​1​0​.​1​3​7​1​/​j​o​u​r​n​a​l​.​p​o​n​e​.​0​2​1​9​5​8​4​.​
Publisher’s Note
Springer Nature remains neutral with regard to jurisdictional claims in 
published maps and institutional affiliations.

---
