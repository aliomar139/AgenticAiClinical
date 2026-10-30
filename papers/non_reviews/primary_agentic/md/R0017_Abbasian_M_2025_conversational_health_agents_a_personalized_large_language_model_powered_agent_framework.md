---
title: "Conversational health agents: a personalized large language model-powered agent framework."
first_author: "Abbasian M"
year: 2025
doi: "10.1093/jamiaopen/ooaf067"
pmid: "40620478"
pmcid: "PMC12228965"
study_type: "Empirical study"
source_pdf: "../pdf/R0017_Abbasian_M_2025_conversational_health_agents_a_personalized_large_language_model_powered_agent_framework.pdf"
total_pages: 14
---

# Conversational health agents: a personalized large language model-powered agent framework.

**Authors:** Abbasian M, Azimi I, Rahmani AM  
**Year:** 2025  
**Journal:** JAMIA Open  
**PMID:** 40620478  
**PMCID:** PMC12228965  
**DOI:** 10.1093/jamiaopen/ooaf067  
**Source PDF:** [R0017_Abbasian_M_2025_conversational_health_agents_a_personalized_large_language_model_powered_agent_framework.pdf](../pdf/R0017_Abbasian_M_2025_conversational_health_agents_a_personalized_large_language_model_powered_agent_framework.pdf)

---

<!-- Page 1 -->

Research and Applications
Conversational health agents: a personalized large 
language model-powered agent framework
Mahyar Abbasian 
, MSc1, Iman Azimi 
, PhD1, Amir M. Rahmani, PhD1,2, Ramesh Jain, PhD1
1Department of Computer Science, University of California Irvine, Irvine, CA 92697-2625, United States, 2School of Nursing, University of 
California Irvine, Irvine, CA 92697-3959, United States
Corresponding author: Mahyar Abbasian, MSc, Department of Computer Science, Donald Bren School of Information and Computer Sciences, University of 
California Irvine, Irvine, CA 92697-2625, United States (abbasiam@uci.edu)
Abstract
Objective: Conversational Health Agents (CHAs) are interactive systems providing healthcare services, such as assistance and diagnosis. 
Current CHAs, especially those utilizing Large Language Models (LLMs), primarily focus on conversation aspects. However, they offer limited 
agent capabilities, specifically needing more multistep problem-solving, personalized conversations, and multimodal data analysis. We aim to 
overcome these limitations.
Materials and methods: We propose openCHA, an open-source LLM-powered framework, designed to enable the development of conversa­
tional agents. OpenCHA offers a foundational and structured architecture and codebase, enabling researchers and developers to build and cus­
tomize their CHA based on the specifics of their intended application. The framework leverages knowledge acquisition, problem-solving capabil­
ities, multilingual, and multimodal conversations, and allows interaction with various AI platforms. We have released the framework as open 
source for the community on GitHub (https://github.com/Institute4FutureHealth/CHA and https://opencha.com).
Results: We demonstrated the openCHA’s capability to develop CHAs across multiple health domains using 2 demos and 5 use cases. In dia­
betic patient management, developed CHA achieved a 92.1% accuracy rate, surpassing GPT4’s 51.8%. In food recommendations, developed 
CHA outperformed GPT4. The developed CHA excelled as an evaluator for mental health chatbots, recording the lowest Mean Absolute Error at 
0.31, compared to competitors like GPT, Misteral, Gemini, and Claude. Additionally, the empathy enabled CHA identified emotional states with 
89% accuracy, and in physiological data analysis of heart rate from Photoplethysmography (PPG) signals, the developed CHA achieved an mean 
absolute error of 2.83, far lower than GPT-4o’s 8.93.
Discussion: The openCHA framework enhances CHAs by enabling features such as explainability, personalization, and reliability through its 
integration with LLMs and external data sources. The developed CHAs face challenges like latency, token limits, and scalability. Future efforts 
will focus on improving planning robustness, enhancing accuracy and evaluation methods, and resolving user query ambiguity to further refine 
the framework’s effectiveness.
Conclusion: The diverse demos and use cases of openCHA demonstrate the framework’s capacity to empower the development of a wide 
range of CHAs for various healthcare tasks.
Lay Summary
Conversational Health Agents (CHAs) are set to transform healthcare delivery and outcomes by offering assistance and diagnostic services. 
While current CHAs using Large Language Models (LLMs) are great in conversation, they are limited in multi-step problem-solving, personaliza­
tion, and multimodal data integration. To address these shortcomings, we develop openCHA, an open-source LLM-powered framework that 
enriches CHAs with advanced functionalities. This framework allows the development of CHAs integrating external data sources, knowledge 
bases, and analytical tools. Subsequently, CHAs can deliver personalized, reliable responses grounded in user-specific healthcare data. Open­
CHA’s effectiveness in enhancing CHAs is highlighted through 2 demonstrations and 5 use cases across various health domains such as dia­
betic patient management, food recommendation, mental health evaluation, empathetic conversation, and physiological data analysis of heart 
rate signals. These examples demonstrate the advantages of CHAs developed using openCHA over LLM-based methods in managing health­
care tasks. We have released the OpenCHA framework as open source on GitHub for the community.
Key words: conversational health agents; large language models; artificial intelligence; open-source agents; openCHA. 
Introduction
Artificial intelligence (AI), particularly large language model 
(LLM)-based conversational systems, has attracted immense 
global attention in recent years. These systems have revolu­
tionized the field by enabling unprecedented access to and 
interaction with vast amounts of textual information. LLMs 
can aggregate and process comprehensive or focused seg­
ments of textual knowledge existing online, delivering con­
textually relevant, goal-oriented, and interactive access to 
this knowledge for anyone who needs it. The advent of LLMs 
has transformed early, simple conversation systems like 
Alexa and Siri, demonstrating significant effectiveness across 
diverse domains.1–3 Conversational systems can now engage 
in open-ended conversations and provide relevant, contextual 
information in a more natural and engaging way.
While the field of AI has long explored intelligent agents, 
their focus has primarily been on analyzing the environment 
and making decisions based on gathered information. 
Received: February 15, 2024; Revised: March 13, 2025; Editorial Decision: June 11, 2025; Accepted: June 19, 2025 
© The Author(s) 2025. Published by Oxford University Press on behalf of the American Medical Informatics Association.   
This is an Open Access article distributed under the terms of the Creative Commons Attribution License (https://creativecommons.org/licenses/by/4.0/), which 
permits unrestricted reuse, distribution, and reproduction in any medium, provided the original work is properly cited. 
JAMIA Open, 2025, 8(4), ooaf067 
https://doi.org/10.1093/jamiaopen/ooaf067 
Research and Applications

---

<!-- Page 2 -->

Early AI research often concentrated on physical world prob­
lems, fueled by advancements in computer vision, audio proc­
essing, 
and 
other 
areas 
of 
multimodal 
perceptual 
understanding. However, in dynamic environments like 
health management, where personalized and constantly 
evolving human health states are crucial, intelligent agents 
need to accurately capture these states through various 
means, including conversational interactions and access to 
personal user data. This information needs to be collected 
and analyzed, leveraging the vast knowledge gathered 
through research and practitioners’ experience.
Conversational Health Agents (CHAs) hold significant 
potential to address the challenges of dynamic health man­
agement environments. Thanks to the emergence of LLMs, 
CHAs can now understand user interactions through multi­
modal conversations, encompassing text, speech, and poten­
tially other modalities. By analyzing these interactions, CHAs 
need to identify the necessary data, information, computa­
tional processes, and knowledge sources required to compre­
hend the user’s evolving health state. This information is then 
translated into actionable insights that effectively guide 
healthcare management. In essence, CHAs should combine 
the power of LLM-based conversions with agents’ capabil­
ities, leveraging external data and information sources to 
navigate the complexities of personalized health environ­
ments and provide customized support for users:
 Conversation is the fundamental mode of human interac­
tion. Throughout the ages, conversations have consis­
tently served as the primary source of knowledge and the 
catalyst for societal actions. Recently, numerous studies 
have substantiated the efficacy, usability, and overall sat­
isfaction associated with the conversational aspect of 
CHAs.4 In healthcare settings, empathy5,6 and compan­
ionship7,8 necessitate personalized conversations. 
 Agents should be furnished with conversational tools, 
interfaces, computational capabilities, and access to exter­
nal resources to enhance the quality of healthcare deliv­
ery.9 Given the intricacies of the healthcare domain,10,11
agents should understand users’ queries, decompose them 
into the components of knowledge possession, perform 
health data access and analysis, and apply reasoning to 
respond effectively to specific situations.11 Their adapt­
ability is essential, aligning their evolution with advance­
ments 
in 
healthcare 
technology 
and 
literature.10
Therefore, agents empower the abilities for personaliza­
tion, multimodality, and continuous up-to-dateness.6
Our current exploration centers on the development of 
CHAs using the latest technological developments in AI, 
LLMs, and mHealth, where it has shown efficacy in the con­
tinuous collection of lifestyle and physiological data from 
users. Figure 1 shows an overview of the CHA main compo­
nents. These indispensable components stand poised to facili­
tate the creation of exceptionally efficient CHAs.
Existing LLMs, such as ChatGPT,1 BioGPT,12 ChatDoc­
tor,13 and Med-PaLM,3 are currently active in the medical 
knowledge domain. These LLMs can be served as CHAs.9,14–17
However, they merely focus on the conversational aspects, 
offering limited agent capabilities such as basic text-based chat 
interfaces and lacking multi-step problem-solving capabilities. 
They lack access to users’ personally collected longitudinal data 
and 
electronic 
health 
records, 
which 
include 
crucial 
information like vital signs, biosignals (eg, electrocardiogram), 
medical images, and demographic data. Consequently, their 
responses tend to be generic and may not address individual 
health circumstances adequately. Moreover, they struggle to 
incorporate the latest health insights, leading to potentially out­
dated responses.18 Furthermore, these chatbots do not seam­
lessly integrate with established and existing AI models and 
tools19 for multimodal predictive modeling, rendering previous 
healthcare efforts obsolete.
In light of the significant advancements in technology and 
its paramount importance for both humanity and the envi­
ronment, it becomes imperative that we synergize all avail­
able tools and harness knowledge from diverse sources to 
craft CHAs that offer a trustworthy, understandable, and 
actionable environment for a global audience. Presently, we 
stand on the threshold of crafting frameworks capable of 
delivering information in the most user-friendly and cultur­
ally attuned manner possible. This paper aims to introduce 
an initial iteration of such agents and lay the foundation for 
developing more sophisticated tools as our journey unfolds.
Background and significance
Related work
Efforts in developing LLM-based CHAs can be categorized 
into 3 main groups: LLM Chatbots, Specialized Health 
LLMs, and Multimodal Health LLMs. LLM Chatbots 
employ and evaluate current chatbots (eg, ChatGPT) in exe­
cuting distinct healthcare functions.20–24 For instance, Chen 
et al.23 examined ChatGPT’s efficacy in furnishing depend­
able insights on cancer treatment-related inquiries.
Specialized Health LLMs delved deeper into the fundamen­
tal aspects of LLMs, aiming to enhance conversational mod­
els’ performance by creating entirely new LLMs pretrained 
specifically for healthcare or fine-tuning existing models. 
Notable examples include initiatives such as ChatDoctor,13
MedAlpaca,2 and BioGPT.12 This category emerged in 
response to research indicating that general-domain LLMs 
often struggle with healthcare-specific tasks due to 
domain shift,25,26 and relying solely on prompt engineering 
may not significantly improve their healthcare-specific 
performance.27,28
Multimodal Health LLMs involve a novel trajectory by 
integrating multimodality into LLMs for diagnostic func­
tions. For instance, Tu et al.3 investigated the potential of 
foundational transformer concepts in LLMs to amalgamate 
diverse modalities—videos, images, signals, and text—culmi­
nating in a multimodal generative model. Xu et al.29 intro­
duced an LLM-aligned multimodal model, coupling chest 
X-ray images with radiology reports for X-ray-related tasks. 
Similarly, Belyaeva et al.30 incorporated tabular health data 
into LLMs, yielding multimodal healthcare capabilities.
Existing research gaps and challenges
Knowledge-groundedness and personalization in CHAs 
require tailored interactions that transcend basic dialogues, 
ensuring inclusivity through versatile, multimodal multilin­
gual interfaces. The goal is to create CHAs that not only excel 
in conversational skills but also exhibit agent capabilities, 
enabling them to engage in critical thinking and strategic 
planning as proficient problem solvers. Despite the great 
efforts in developing CHAs, the existing services and models 
suffer from the following limitations:
2                                                                                                                                                                                               
JAMIA Open, 2025, Vol. 8, No. 4

---

<!-- Page 3 -->

1) Insufficient support for comprehensive personalization, 
particularly in cases necessitating real-time access to 
individualized data. A substantial portion of users’ 
healthcare data, primarily images, time-series, tabular 
data, and all other users’ measured personal data 
streams is housed within healthcare platforms. Cur­
rently, CHAs have limited access to this data, primarily 
during the training and fine-tuning phases of LLM 
development, or they are completely severed from user 
data thereafter. The absence of accurate user healthcare 
information—including continuous data from wearable 
devices, mHealth applications, and similar sources— 
hampers the performance of these agents, confining their 
capabilities to furnish generic responses, offer general 
guidelines, or potentially provide inaccurate answers. 
2) Limited capacity to access up-to-date knowledge and 
retrieve the most recent healthcare knowledge base. 
Conventional LLMs depend on limited data and 
Internet-derived knowledge during their training phase, 
leading to 3 primary challenges. They tend to exhibit 
biases favoring populations with the most abundant 
online content, underscoring the importance of access­
ing the latest, relevant data. Recently introduced LLM-based services (eg, ChatGPT41) offer Internet search, 
but this is still insufficient for healthcare applications 
due to the large number of websites propagating false 
information. They lack updates on newly reliable Inter­
net resources, a critical shortcoming in healthcare where 
novel, reliable, and evaluated treatments and modifica­
tions to previous recommendations are frequently 
ignored. Lastly, their reliance on outdated or less perti­
nent data makes identifying instances of hallucination31
problematic. Lack of up-to-date information reduces the 
trustworthiness and credibility of generated responses.18
3) Lack of seamless integration with established, multimo­
dal data analysis tools and predictive models that 
require external execution. Current agents often overes­
timate the computational capabilities of generative AI, 
leading to an under-utilization of well-established 
healthcare analysis tools, despite their proficiency in 
managing diverse data types.19
4) Lack of multi-step problem-solving capabilities. Existing 
LLM-based CHAs are typically specialized for specific 
tasks or deficient in robust data analysis capabilities. For 
example, Xu et al.29 model performs X-ray image 
reporting relying solely on X-ray images, ignoring other 
modalities, such as vital signs recorded in time-series for­
mat. Additionally, the existing CHAs cannot address 
intricate sequential tasks (ie, act as problem solvers). 
Incorporating LLMs into CHAs requires integrating 
sequential reasoning, personalized health history analy­
sis, and data fusion. 
LLMs solely are insufficient to tackle the previously men­
tioned challenges. To make them practical for real-world 
applications, we need a comprehensive framework that har­
nesses LLMs while integrating various auxiliary components 
and external resources. Table 1 summarizes the existing 
methods and their limitations.
Key contributions
In this article, we propose a holistic LLM-powered frame­
work (ie, OpenCHA) designed to enable the creation of 
CHAs, aiming to tackle the limitations mentioned above. 
OpenCHA is not a specific LLM-based agent or LLM chat­
bot. It offers a foundational and structured architecture and 
codebase, enabling researchers and developers to build and 
customize their CHA configurations based on the specifics of 
their intended application. We delineate the components of 
our framework and perform its capabilities through multiple 
case studies. The CHAs created in the case studies provide 
personalized responses by utilizing contemporary Internet 
resources and advanced multimodal healthcare analysis tools, 
including machine learning methods. The paper’s significant 
contributions are as follows:
Figure 1. An overview of the CHAs’ main components including (1) a conversation component to enable user interaction and (2) a health agent for 
problem-solving and determining the optimal sequences of actions, leveraging health information.
JAMIA Open, 2025, Vol. 8, No. 4                                                                                                                                                                                                
3

---

<!-- Page 4 -->

1) We propose an LLM-powered Orchestrator, acting as a 
problem solver, to address healthcare-related queries by 
analyzing input queries, gathering the required informa­
tion, performing actions, and offering personalized 
responses. 
2) We introduce external healthcare data sources, knowl­
edge bases, and AI and Analysis models critical for ena­
bling CHAs to offer reliable, trustworthy, and up-to-date responses. 
3) We incorporate multimodal and multilingual capabil­
ities into the framework, increasing usability. 
4) We show the framework’s effectiveness using 2 demos 
and 4 use cases. 
5) We release the CHA framework as open source 
on GitHub (https://github.com/Institute4FutureHealth/ 
CHA) along with detailed documentation (https://docs. 
opencha.com/), inviting the community to leverage and 
integrate it into their solutions. 
Methods
We design an LLM-powered framework with a central agent 
that perceives and analyzes user queries, provides appropriate 
responses, and manages access to external resources through 
Application Program Interfaces (APIs) or function calls. The 
user-framework interaction is bidirectional, ensuring a con­
versational tone for ongoing and follow-up conversations. 
Figure 2 shows an overview of the framework, including 3 
major components: Interface, Orchestrator, and External 
Sources.
Interface
Interface acts as a bridge between the users and agents, 
including interactive tools accessible through mobile, desk­
top, or web applications. It integrates multimodal communi­
cation channels, such as text and audio. The Interface 
receives users’ queries and subsequently transmits them to the 
Orchestrator (see Figure 2).
Within this framework, users can provide metadata (along­
side their queries), including images, audio, gestures, and 
more. For instance, a user could capture an image of their 
meal and inquire about its nutritional values or calorie con­
tent, with the image serving as metadata.
Orchestrator
The Orchestrator is the openCHA agent core, which is 
responsible for problem-solving, planning, executing actions, 
and providing an appropriate response based on the user 
query. It incorporates the concept of the Perceptual Cycle 
Model32 in openCHA, allowing it to perceive, transform, and 
analyze the world (ie, input query and metadata) to generate 
appropriate responses. To this end, the input data are aggre­
gated, transformed into structured data, and then analyzed to 
plan and execute actions. Through this process, the Orches­
trator interacts with external sources to acquire the required 
information, perform data integration and analysis, and 
extract insights, among other functions. In the following, we 
outline 5 major components of the Orchestrator.
The Task Planner is the LLM-enabled decision-making, 
planning, and reasoning core of the Orchestrator. Its primary 
responsibility is gathering all necessary information to 
answer users’ queries. To achieve this, it interprets the user’s 
query and metadata, identifying the necessary steps for task 
execution.
To transform a user query into a sequence of tasks, we 
incorporate the Tree of Thought33 prompting methods into 
the Task Planner. Using this prompting method, the LLM is 
asked to (1) generate 3 unique strategies (ie, sequences of 
tasks to be called with their inputs), (2) describe the pros and 
cons of each strategy, and (3) select one as the best strategy. 
An alternative prompting technique incorporated in open­
CHA is ReAct,34 which employs reasoning and action techni­
ques to ascertain the essential tasks to be executed. openCHA 
offers users the flexibility to choose the prompting method 
that best meets the needs of their application. Other prompt­
ing techniques, such as Plan-and-Solve Prompting,35 could 
also be implemented and integrated as a Task Planner.
We outline the process of creating and integrating a task 
into openCHA in Appendix S1. We also indicate how the 
task is converted into an appropriate prompt, enabling the 
Task Planner to recognize the available tasks and how to 
invoke them. Appendix S2 provides a detailed examination 
of the Task Planner’s implementation, utilizing the Tree of 
Thought prompting method.
In the proposed Orchestrator, the planning part is per­
formed in English, leveraging the superior capabilities of 
LLMs in this language. The framework can employ one of 2 
distinct approaches if the query is in a language other than 
English. The first approach retrains the source language and 
utilizes the language model capabilities in that language to 
generate responses. The second approach involves translating 
the query into English (eg, using Google Translate), planning 
and executing the process in English, and translating the final 
answer back into the source language.
The Task Executor carries out actuation within the 
Orchestrator by following the planning and task execution 
Table 1. Summary of existing LLM-based CHAs.
Category
Description
Limitation
LLM Chatbots
Employ and evaluate current chatbots 
(eg, ChatGPT) in executing distinct 
healthcare functions.20–24
• Personalization 
• Up-to-dateness 
• Multimodal Data Analysis 
• Multi-step Problem-solving 
Specialized Health LLMs
Enhance conversational models’ performance 
by creating entirely new LLMs pretrained 
specifically for healthcare or fine-tuning 
existing models.13–12
• Personalization 
• Up-to-dateness 
• Multimodal Data Analysis 
• Multi-step Problem-solving 
Multimodal Health LLMs
Integrate multimodality into LLMs for 
diagnostic functions.3–30
• Personalization 
• Up-to-dateness 
• Multi-step Problem-solving 
4                                                                                                                                                                                               
JAMIA Open, 2025, Vol. 8, No. 4

---

<!-- Page 5 -->

steps determined by the Task Planner. The Task Executor 
has 2 primary responsibilities. First, it acts as a data con­
verter, converting the input query and metadata and prepar­
ing it to be used by the Task Planner. For instance, if the 
question is in a language other than English, it will be trans­
lated into English using the Google Translate service.36 Fur­
thermore, if the metadata contains files or images, Task 
Executor sends the metadata details to Task Planner for plan­
ning. Second, the Task Executor executes tasks generated by 
the Task Planner through interactions with external sources. 
The results are then relayed to the Task Planner to continue 
planning if needed. In the end, the Task Planner signals the 
end of the planning. In Appendix S2, we detail how the Task 
Planner translates planned tasks into execution instructions, 
enabling the Task Executor to properly carry out the tasks.
It is crucial to emphasize that communication between the 
task planner and task executor is bidirectional. An iterative 
process continues between the Task Executor and Task Plan­
ner until the Task Planner accumulates sufficient information 
to respond appropriately to the user’s inquiry. This 2-way 
exchange proves indispensable because, in specific scenarios, 
the Task Planner may necessitate intermediate information to 
determine subsequent actions.
The Data Pipe is a repository of metadata and data 
acquired from External Sources through the execution of 
conversational sessions. This component is essential because 
numerous multimodal analyses involve intermediate stages, 
and their associated data must be retained for future retrieval. 
The intermediate data might be large, surpassing token limits, 
or challenging to comprehend and utilize by the Task 
Planner’s or Response Generator’s LLM. The Data Pipe is 
automatically managed by the Task Executor. It monitors the 
stored metadata and intermediate data.
The Data Pipe in openCHA can range from a simple in-memory key/value storage for intermediate data to a more 
complex database system. The proposed framework allows 
developers to determine whether their tasks’ results are inter­
mediate or should be directly returned to the LLM. Appendix 
S1 details how developers can configure this setting.
Additionally, we have implemented a mechanism whereby 
an intermediate result stored in the Data Pipe generates a 
unique key as the task’s outcome. This key is then provided 
in the Task Planner prompt, aiding the Task Planner in rec­
ognizing and utilizing this data as necessary. Appendix S4
illustrates sample prompts generated for tasks and demon­
strates how the Task Planner employs the Data Pipe key.
The Promptist is responsible for transforming query text or 
outcomes from External Sources into suitable prompts that 
can be supplied to either the Task Planner or the Response 
Generator. The Promptist provides the flexibility to modify 
and adapt each technique, allowing for seamless integration 
and customization. It can be implemented using existing 
prompting techniques, some of which are listed as follows.
LLM-REC, proposed by Lyu et al.,37 employs 4 unique 
prompting strategies to enrich text descriptions, enhancing 
personalized text-based recommendations. The approach lev­
erages the LLM to understand item characteristics, signifi­
cantly improving recommendation quality. Additionally, the 
Hao et al.38 method can be leveraged, which optimizes text-to-image prompt generation through a framework called 
prompt adaptation. It automatically refines user inputs into 
model-preferred prompts. This process starts with supervised 
fine-tuning of a pretrained language model using a curated 
set of prompts. It then employs reinforcement learning, 
guided by a reward function, to identify more effective 
prompts that produce aesthetically pleasing images aligned 
Figure 2. An overview of the proposed LLM-powered framework leveraging a service-based architecture. It includes three core components: Interface, 
Orchestrator, and External Sources. The Interface captures multimodal user input (eg, text, audio, images) and transmits it to the Orchestrator, which 
processes queries using structured data transformation and decision-making based on the Perceptual Cycle Model. The Orchestrator interacts with 
External Sources—including healthcare data, knowledge bases, AI models, and translators—to retrieve and analyze relevant information for generating 
responses.
JAMIA Open, 2025, Vol. 8, No. 4                                                                                                                                                                                                
5

---

<!-- Page 6 -->

with user intentions. Furthermore, the instructions provided 
by OpenAI on creating more effective prompts can be used.39
The Response Generator is an LLM-based module respon­
sible for preparing the response. It refines the gathered infor­
mation by the Task Planner, converting it into an 
understandable format and inferring the appropriate 
response. We separate the Response Generator and Task 
Planner to allow flexibility in choosing diverse LLM models 
and prompting techniques for these components. This divi­
sion ensures that the Task Planner focuses solely on planning 
without responding to users, while the Response Generator 
utilizes gathered information to deliver conclusive responses. 
This segregation facilitates the Response Generator in 
addressing aspects of empathy and companionship in conver­
sations. In contrast, the Task Planner primarily handles per­
sonalization and the up-to-dateness of conversations. 
Appendix S3 outlines the implementation of the Response 
Generator and how it utilizes results collected by the Task 
Planner to respond to the user effectively.
External sources
External Sources play a pivotal role in obtaining essential 
information from the broader world. Typically, these Exter­
nal Sources furnish APIs that the Orchestrator can use to 
retrieve required data, process them using AI or analysis 
tools, and extract meaningful health information. In open­
CHA, we integrate with 4 primary external sources, which 
we found critical for CHAs (see Figure 2).
Healthcare Data Source enables the collection, ingestion, 
and integration of data captured from a variety of sources, 
such as Electronic Health Record (EHR), smartphones, and 
smartwatches, for healthcare purposes.40 Examples of data 
sources are mHealth platforms and healthcare databases. 
mHealth platforms have garnered significant attention in the 
recent wave of healthcare digitalization, enabling ubiquitous 
health monitoring.41,42 The data encompass various modal­
ities, including biosignals (eg, PPG collected via a smart­
watch), images (eg, captured via user’s smartphone), videos, 
tabular data (eg, demographic data gathered from EHR), and 
more. Notable examples of such healthcare platforms include 
ZotCare40 and ilumivu,43 offering APIs for third-party inte­
gration. In our context, the Orchestrator functions as a third 
party, accessing user data with their consent.
Knowledge Base fetches the most current and pertinent 
data from healthcare sources, such as healthcare literature, 
reputable websites, or knowledge graphs using search engines 
or retrieval models.44–47 Accessing this retrieved information 
equips CHAs with up-to-date, personalized knowledge, 
enhancing its trustworthiness while reducing hallucination 
and bias. openCHA allows the integration of various knowl­
edge bases to be defined and configured as tasks.
AI and Analysis Models provide data analytics tools to 
extract 
information, 
associations, 
and 
insights 
from 
data,19,48 playing a crucial role in the evolving landscape of 
LLM-healthcare integration, enhancing trustworthiness and 
personalization. They can perform various tasks, including 
data denoising, abstraction, classification, and event detec­
tion, to mention a few.19,48 As generative models, LLMs can­
not effectively perform extensive computations or act as 
machine learning inferences on data. The AI platforms 
empower our framework to leverage existing health data ana­
lytic approaches.
Translators effectively convert various languages into 
widely spoken languages, such as English, thereby enhancing 
the accessibility and inclusivity of CHAs. Existing agents face 
limitations that hinder their usability for large communities 
globally. Universal text literacy for CHAs often narrows their 
reach and positions them as a privilege.49–51 Many under­
served communities face obstacles while using CHAs due to 
their educational disparities, financial constraints, and biases 
that favor developed nations within existing technological 
paradigms. Our framework integrates with Translator plat­
forms and is designed to accommodate and support commu­
nication with diverse communities. This integration enhances 
the overall usability of CHAs.
The selection of the external sources is based on the infor­
mation and knowledge they provide and their interaction 
with the Orchestrator. The Orchestrator handles various 
data types in the proposed framework, including text, JSON 
formatted data, or unstructured data such as images and 
audio. This design ensures that any external source capable 
of returning results in these formats is supported.
Demonstration
We demonstrate the capabilities of openCHA through 2 dis­
tinct demos. In these demos, 2 different CHAs are built and 
configured. These demonstrations highlight how, in the final 
CHA, LLMs’ planning and reasoning abilities can compre­
hend user queries and translate them into appropriate task 
executions. Each demonstration involves linking a set of 
implemented tasks to openCHA. We then showcase how 
openCHA planning effectively sequences and executes tasks, 
ensuring they are performed in the correct order with the 
right inputs. After executing all necessary tasks, the results 
are sent to the Response Generator to provide the final 
response. The overview of the implemented tasks and their 
utilization in each demo is depicted in Figure 3.
Demo 1: Patient health record reporting
The first demo showcases a CHA built using openCHA to 
interact with patient data stored in a database, conduct data 
analysis, generate health reports upon request, and ask 
follow-up questions. Examples of the user’s questions could 
be: “Provide a sleep summary of Patient 5 during August 
2020,” “Is Patient 5 REM sleep enough during August 
2020?,” “How much is the total step count of Patient 5 dur­
ing August 2020?” or “Provide an activity summary of 
Patient 5 during 2020.” For this demo, we implement 2 tasks 
for retrieving sleep and physical activity from a health moni­
toring dataset.52 The data utilized in this demo is a part of an 
extensive longitudinal study focusing on the mental health of 
college students, as documented in.52 Moreover, we develop 
analytical tasks capable of executing basic statistical analysis 
(eg, computing trends and averaging). Finally, we also add 
Google Search and Extract Text tasks so that the current 
setup of openCHA can access internet information. The 
involved tasks in this demo are marked by red dots in 
Figure 3.
Figure 4 illustrates sample queries and the corresponding 
responses from openCHA. The Task Planner identifies the 
correct tasks, their execution order, and the appropriate 
inputs to be used. Table 2 showcases the strategy chosen by 
the Task Planner using the Tree of Thought prompting 
technique.
6                                                                                                                                                                                               
JAMIA Open, 2025, Vol. 8, No. 4

---

<!-- Page 7 -->

Demo 2: Objective stress level estimation with 
multilanguage interaction
Demo 2 showcases a CHA built using openCHA to conduct 
signal processing and objective stress level estimation. We 
show that the configured CHA can answer the query in mul­
tiple languages. This is achieved by interacting with a transla­
tor, health data sources, and AI models. Examples of 
interactions include inquiries such as “Retrieve the stress level 
of Patient 5 on August 29th, 2020” and “What is the average 
heart rate of Patient 5 during August 2020?” To fulfill our 
objective, we implemented 3 distinct tasks (yellow dots in 
Figure 3). The first task involved acquiring Photoplethysmo­
gram (PPG) data from the patients. PPG data were gathered 
using Samsung Gear Sport smartwatches,53 with a sampling 
frequency of 20 Hz, while participants were in free-living 
conditions. The data is part of the.52 The second task per­
forms PPG signal processing to extract heart rate variability 
(HRV) metrics. For this purpose, we utilize the Neurokit54
Python library. In our case study, we extract a total of 32 
HRV parameters, including metrics such as the root mean 
square of successive differences between normal heartbeats 
(RMSSD), low-frequency (LF), and high-frequency (HF) val­
ues.55,56 The third task estimates stress levels based on HRV 
using an AI model. Initially, we employed an autoencoder to 
reduce the dataset’s 32 HRV features to 12. Subsequently, a 
4-layer neural network categorizes the 12 features into 5 
stress levels. The evaluation of the stress estimation model 
demonstrates an 86% accuracy rate on a test set.
Figure 5 depicts example queries and the corresponding 
responses from openCHA. The Task Planner’s approach 
involves initially retrieving the PPG data of Patient 5 on 
August 29, 2020. Subsequently, the obtained result is for­
warded to the PPG analysis task to extract HRV metrics. 
Lastly, the planner initiates the execution of stress analysis 
tasks, providing the HRV metrics for this task. Table 3 dis­
plays the chosen strategy by the Task Planner utilizing the 
Tree of Thought prompting technique. The ultimate esti­
mated stress, along with an explanation, is then returned to 
the user. Table 3 indicates when the user inquired, “Give me 
the Patient 5 stress level during August 29th 2020,” the Tree 
of Thought Planner successfully identified the relationship 
between the patient’s PPG signal and the HRV feature. Subse­
quently, the CHA utilized this information in the stress_anal­
ysis tool to determine the stress level. Importantly, none of 
this information was pre-supplied to the planner, which dis­
cerned this connection independently through the Tree of 
Thought process.
openCHA use cases
To indicate the usability of openCHA across various applica­
tions, we outline several use cases that have utilized the 
framework to build their customized CHA for their research 
as follows.
1) ChatDiet,57 utilizing openCHA as its core architecture, 
introduced a personalized, nutrition-oriented food rec­
ommendation agent that seamlessly integrates personal 
and population models. Leveraging these external sour­
ces, ChatDiet delivers tailored food suggestions, enhanc­
ing traditional food recommendation services with 
dynamic, personalized, and explainable recommenda­
tions. This CHA connects nutritional values to specific 
health outcomes, such as sleep quality, adeptly finding 
data-driven connections between individual health data 
and broader population trends. In scenarios requiring 
dietary substitutions, ChatDiet identifies closely match­
ing food items, maintaining nutritional continuity and 
personalization. 
Figure 3. Overview of tasks and components used in two openCHA demos. Demo 1 (red dots) retrieves and analyzes sleep and activity data from a 
health database. Demo 2 (yellow dots) processes wearable PPG signals to estimate stress using HRV features and an AI model.
JAMIA Open, 2025, Vol. 8, No. 4                                                                                                                                                                                                
7

---

<!-- Page 8 -->

In a comprehensive case study, ChatDiet demonstrated 
its proficiency by achieving a 92% effectiveness rate, sig­
nificantly outperforming established solutions like 
ChatGPT. The ChatDiet performance underscores its 
ability to handle the complexities of personalized nutri­
tion, making informed adjustments and suggestions that 
are both scientifically grounded and highly customized 
to individual health profiles. 
2) Knowledge-infused LLM-powered CHA for diabetic 
patients58 is developed by integrating domain-specific 
knowledge and analytical tools as external sources using 
openCHA. This integration included incorporating 
American Diabetes Association dietary guidelines and 
deploying analytical tools for nutritional intake calcula­
tion, resulting in superior performance compared to 
GPT4 in managing diabetes through tailored dietary rec­
ommendations, as demonstrated by an evaluation of 
100 diabetes-related questions. 
3) openCHA was employed to develop an agent for evalu­
ating the safety and reliability of mental health 
Figure 4. Demo 1. Patient health record reporting and follow up.
Table 2. The strategies suggested by Tree of Thought prompting 
technique for the first question.
Decision
I will proceed to directly analyze the REM sleep 
data of Patient 5 for August 2020, providing a 
precise and specific conclusion. 
Execution: 
1. Use the sleep_get tool to obtain the REM 
sleep data for Patient 5 in August 2020. 
2. Utilize the sleep_analysis tool to analyze the 
REM sleep duration and efficiency for August 
2020. 
8                                                                                                                                                                                               
JAMIA Open, 2025, Vol. 8, No. 4

---

<!-- Page 9 -->

chatbots.59 This agent’s evaluation capabilities were 
compared with expert assessments and several existing 
LLMs, including GPT4, Claude, Gemini, and Mistral. 
Guidelines and benchmarks introduced by experts and 
Internet search served as external sources linked to 
openCHA. The agent demonstrated superior accuracy, 
achieving the lowest mean absolute error (MAE) against 
experts’ scores—a reduction by a factor of 1 compared 
to LLMs’ scores, with the maximum MAE being 10— 
and provided unbiased evaluation scores. 
4) The Empathy-enhanced CHA60 was developed to inter­
pret and respond to users’ emotional states through mul­
timodal dialogue, representing a significant step forward 
in providing contextually aware and empathetically reso­
nant support in the mental health field. This paper uti­
lized speech-to-text, text-to-speech, and speech emotion 
detection models as external sources connected to open­
CHA. The created CHA’s robustness is tested by 
conducting 500 tests, randomly selecting questions 
infused with 1 of 3 emotions. Performance metrics 
revealed an accuracy of 89% in accurately identifying 
emotional states and retrieving pertinent information, 
and 61% in using these emotions to perform relevant 
Internet searches. 
5) An LLM-Powered Agent for Physiological Data Analysis: 
A Case Study on PPG-based Heart Rate Estimation61 was 
developed using the openCHA framework to better inte­
grate LLMs with traditional analytical tools for health 
insights. This agent employs an orchestration layer that 
synergizes user interactions, data inputs, and analytical 
methods to generate precise cardiovascular health assess­
ments from PPG signals. For validation, a dataset involving 
home-based sleep monitoring of 45 individuals was used, 
assessing parameters such as Total Sleep Time, Sleep Effi­
ciency, and Wake After Sleep Onset. The performance 
comparison, specifically the MAE results, are detailed in 
Table 4. These results, validated against established bench­
marks like OpenAI GPT-4o-mini and GPT-4o with ECG 
as the gold standard, demonstrated significantly enhanced 
accuracy and reliability in heart rate estimation. 
Table 4 provides a comparative analysis of the evaluation 
metrics for use cases numbers 2, 3, and 5, detailing the per­
formance differences between the implemented CHAs and 
other LLMs. In the “Knowledge-Infused LLM-powered CHA 
for Diabetic Patients” study, the CHA demonstrated a 
remarkable 92% accuracy in assessing daily nutrient intake 
risks, significantly outperforming GPT4, whose accuracy was 
close to random. The “Evaluator Agent CHA” use case com­
pared the CHA evaluator with various models, achieving the 
lowest MAE relative to expert scores and showing statisti­
cally significant results that highlighted its reduced bias 
Figure 5. Demo 2. Objective stress level estimation. The question is asked in English and Spanish.
Table 3. The strategies suggested by Tree of Thought prompting 
technique for the first question.
Decision
The best strategy provides both detailed PPG anal­
ysis and an estimation of the stress level, which 
offers a comprehensive view of the patient’s health 
status. 
Execution: 
1. Use ppg_get tool to retrieve the PPG data for 
Patient 5 during August 29th, 2020. 
2. Analyze the PPG data with ppg_analysis tool to 
obtain the heart rate. 
3. Use stress_analysis to estimate the stress level 
based on the obtained PPG data. 
JAMIA Open, 2025, Vol. 8, No. 4                                                                                                                                                                                                
9

---

<!-- Page 10 -->

compared to other methods. Additionally, in the “LLM-Pow­
ered Agent for Physiological Data Analysis,” the MAE for 
heart rate estimation from PPG signals was calculated against 
2 GPT models, with the proposed agent displaying the lowest 
MAE, indicating superior accuracy.
It should be noted that the accuracy and other performance 
metrics for CHAs developed with openCHA are influenced 
by various configurations and choices made during the devel­
opment process. For more information on evaluation meth­
ods and metrics, please refer to the “Accuracy and 
Evaluation” section in “Discussion.”
To see more demonstrations on how the openCHA works 
in real setup, we have uploaded multiple YouTube videos 
(https://www.youtube.com/watch?v=w48sPlF5zhs, 
https:// 
www.youtube.com/watch?v=PWxL_OgWGfE&t=3s, https:// 
www.youtube.com/watch?v=c-7IEBaRSyQ, 
and 
https:// 
www.youtube.com/watch?v=rHXpk_P5n6Y).
Discussion
openCHA potentials and limitations
In this section, we briefly discuss our proposed framework’s 
capabilities, potentials, and limitations.
Flexibility
openCHA provides a high level of flexibility to integrate 
LLMs with external data sources, knowledge bases, and ana­
lytical tools. The proposed components can be developed and 
replaced according to the requirements of the healthcare 
application in question. For instance, new external sources 
can be effortlessly integrated and introduced as new tasks 
into openCHA. The LLMs employed in openCHA can be 
readily swapped with fine-tuned or more healthcare-specific 
LLMs. Similarly, the Planner prompting technique and 
decision-making processes are modifiable. This flexibility 
facilitates collaboration among diverse research communities, 
enabling them to contribute to various aspects of CHAs. 
Appendix S1 shows how a new task can be defined and intro­
duced into openCHA.
Explainability
openCHA enhances explainability for CHAs, allowing users 
to inquire about the tools and actions used to generate a 
response. As detailed in Appendices S2 and S3, openCHA 
maintains a “previous actions” section that records past con­
versations and tasks. When queried about task usage, it lists 
the executed tasks and their applications, enhancing trans­
parency and fostering trust between users and CHAs. For 
instance, in Demo 2, when a user asks, “Name the tasks 
used,” openCHA responds by detailing that PPG and HRV 
data were utilized to determine stress levels. An example of 
this interaction is shown in Figure 6.
Personalization
The openCHA framework enhances personalization by 
allowing the integration of individuals’ information and ana­
lytics tools from healthcare systems or local databases as 
external sources. The quality of these external sources greatly 
influences the effectiveness of the personalization. For exam­
ple, ChatDiet57 utilizes personal dietary preferences and pop­
ulation data, along with an analysis of nutrients’ effects on 
health outcomes like sleep quality, to enhance its food recom­
mendations significantly. This strategy not only heightens the 
accuracy of the recommendations but also ensures they are 
precisely tailored to meet individual dietary needs.
Reliability
openCHA boosts the reliability of answers by leveraging vali­
dated information and computations as external sources. Our 
framework is tailored to effectively utilize existing LLMs for 
complex healthcare tasks, strategically offloading computa­
tional and sensitive information tasks to external sources while 
reserving LLMs primarily for reasoning and generating 
responses. For instance, the paper “Knowledge-infused LLM-powered CHA for diabetic patients”58 demonstrates the bene­
fits of integrating external knowledge to accurately determine 
nutritional values and align them with established guidelines, 
highlighting inaccuracies in nutritional estimations when solely 
relying on GPT4 LLM for data access and calculations.
Latency
Utilizing multiple external sources offers benefits, but it can 
also affect the model’s response time, potentially leading to 
increased latency in the CHA. As the number of tasks and 
steps within the framework expands, there could be a rise in 
response time, which might diminish usability. Recent research 
Table 4. Summary of evaluation results from two use cases. Bold values indicate the performance of the proposed openCHA agent system across 
various metrics.
Knowledge-infused LLM-powered CHA58
GPT4
Proposed CHA
Accuracy
51.8%
92.1%
Evaluator Agent59
GPT4
Misteral
Claude3-Opus
Gemini
Embeddings
CHA Evaluator
MAE
2.29
1.43
1.79
2.03
0.63
0.31
P-value
7.30e−23
8.55e−13
2.72e−15
1.85e−18
1.07e−07
0.1961
LLM-Powered Agent for Physiological Data Analysis61
GPT-4o-Mini
GPT-4o
Proposed Agent
MAE
9.41
8.93
2.83
10                                                                                                                                                                                             
JAMIA Open, 2025, Vol. 8, No. 4

---

<!-- Page 11 -->

studies62–64 explore new methods for executing tasks in paral­
lel. LLM-Tool Compiler62 enhances LLM by fusing similar 
API calls into a single function, improving parallelization and 
reducing system latency and costs. LLMCompiler63 enhances 
LLMs by enabling parallel execution of function calls, improv­
ing efficiency with 3 core components: a Function Calling 
Planner, a Task Fetching Unit, and an Executor. This approach 
significantly reduces latency, cuts costs, and boosts accuracy 
by optimizing function call orchestration, applicable to both 
open and closed-source models. AsyncLM64 introduces a 
method to improve the efficiency of LLMs by enabling asyn­
chronous function calling, allowing concurrent execution of 
multiple function calls without waiting for each to complete. 
This system utilizes an interrupt mechanism to notify the LLM 
in real-time as function calls return, significantly reducing task 
completion latency. Researchers can integrate these methods 
into openCHA’s Orchestrator to facilitate task parallelization 
and decrease latency.
Token limit
Token limits in LLMs present a challenge for accommodating 
tasks within the Task Planner. However, recent advancements65
indicate progress in extending LLM token limits, which helps 
mitigate this issue. Researchers can employ new LLMs with 
expanded token limits within openCHA to address this issue.
Privacy and security
Privacy and security are paramount in the development of 
CHAs using the openCHA framework, especially for health­
care applications that handle sensitive user data. Strong pri­
vacy measures are essential to mitigate risks such as 
unauthorized access, data breaches, and identity theft, which 
can have severe consequences.66,67 Although openCHA pro­
vides foundational tools for building CHAs, it does not oversee 
the deployment of these agents. It is important to note that 
compliance with privacy regulations like HIPAA and GDPR 
depends on the specific implementation by developers and 
researchers. This includes maintaining privacy at multiple 
deployment levels and verifying the security and HIPAA com­
pliance of any external sources integrated into the CHA. Meas­
ures to ensure data confidentiality include granting limited 
access to CHAs with user permission and employing de-identification and anonymization techniques.68 Additionally, it 
is critical to prevent the use of user-provided data for training 
or fine-tuning LLMs to avoid storing sensitive information.
Scalability
The scalability of each CHA and its deployment is deter­
mined by how developers and researchers configure and 
adapt the CHA to their specific needs. OpenCHA is primarily 
a research-focused framework that provides foundational 
tools for building CHAs, but it does not manage the deploy­
ment or scalability of these agents.
Study limitations and future work
In this section, we outline the study limitations and future 
research directions.
Planning robustness
Since we utilize LLMs for planning and response generation, 
there is still the inherent risk of biases or trustfulness issues. 
Our framework aims to enhance the robustness of planning 
Figure 6. An example screenshot indicating how openCHA improves explainability in conversations.
JAMIA Open, 2025, Vol. 8, No. 4                                                                                                                                                                                             
11

---

<!-- Page 12 -->

by integrating external sources to reduce these problems, 
though it cannot ensure their complete elimination. To 
enhance the planning robustness, we will explore using 
agentic design patterns like the self-consistency69 method or 
new reasoning techniques.
Accuracy and evaluation
Accuracy and evaluation in our framework hinge on the con­
figuration choices made by researchers, such as the selected 
external sources, LLM, and planning technique. Since knowl­
edge, data, and analytics are outsourced to external sources, 
the quality of these sources plays a crucial role in enhancing 
accuracy; better external sources increase the likelihood of 
achieving superior results.
Two distinct assessments are necessary to evaluate such 
systems. The first evaluates the accuracy of external sources, 
whether they are AI models or knowledge bases. The second 
assesses the overall configured and constructed CHA to 
determine if it behaves as expected. Several metrics and evalu­
ation methods are recommended in,70 with additional evalua­
tion techniques explored in.57–60 These evaluations are 
application-specific, and our framework provides extensive 
customization capabilities to suit different use cases and 
requirements. In our future work, we will explore more eval­
uation techniques.
User query ambiguity
Understanding user intentions presents a significant challenge 
due to query ambiguity, often caused by vague or incomplete 
information and a lack of necessary external sources connected 
to openCHA for the specific application. To enhance response 
accuracy, our future work involves refining openCHA’s ability 
to clarify user intentions. Key strategies include employing tar­
geted follow-up questions, improving comprehension of the 
user’s situation, and the precision of responses.
Conclusion
We demonstrated openCHA’s ability to develop CHAs across 
multiple health domains using 2 demos and 5 use cases, show­
casing its effectiveness in various complex healthcare tasks. 
The developed CHAs achieved notable results: In diabetic 
patient management, the developed CHA achieved a 92.1% 
accuracy, surpassing GPT4’s 51.8%. In food recommenda­
tions, the developed CHA outperformed GPT4. The CHA also 
excelled as an evaluator for mental health chatbots, recording 
the lowest MAE at 0.31, compared to competitors like GPT, 
Misteral, Gemini, and Claude. Additionally, the empathy-enabled CHA identified emotional states with 89% accuracy, 
and in physiological data analysis of heart rate from PPG sig­
nals, the developed CHA achieved an MAE of 2.83, far lower 
than GPT-4o’s 8.93. These outcomes illustrated that CHAs 
built with openCHA exceeded LLM-based methods’ perform­
ance by leveraging capabilities for explainability, personaliza­
tion, and reliability, thus pushing the boundaries of current 
healthcare technology solutions.
Author contributions
Mahyar Abbasian (Conceptualization, Data curation, Investi­
gation, Methodology, Project administration, Writing—origi­
nal draft), Iman Azimi (Conceptualization, Validation, 
Writing—original draft, Writing—review & editing), Amir 
M. Rahmani (Conceptualization, Supervision, Writing— 
review & editing), and Ramesh Jain (Conceptualization, 
Supervision, Writing—review & editing)
Supplementary material
Supplementary material is available at JAMIA Open online.
Funding
This research received no specific grant from any funding 
agency in the public, commercial or not-for-profit sectors.
Conflicts of interest
The authors have no competing interests to declare.
Data availability
No original data were generated, and no original or third-party data were analyzed in support of this research.
References
01. OpenAI. ChatGPT: OpenAI’s Conversational AI Model. Accessed 
January 2024. https://openai.com/chatgpt
02. Han T, Adams LC, Papaioannou JM, et al. MedAlpaca–An Open-Source Collection of Medical Conversational AI Models and 
Training Data. arXiv preprint arXiv: 230408247. 2023.
03. Tu T, Azizi S, Driess D, et al. Towards generalist biomedical AI. 
Nejm AI. 2024;1:AIoa2300138.
04. Milne-Ives M, de Cock C, Lim E, et al. The effectiveness of artifi­
cial intelligence conversational agents in health care: systematic 
review. J Med Internet Res. 2020;22:e20346.
05. Moudatsou M, Stavropoulou A, Philalithis A, Koukouli S. The 
role of empathy in health and social care professionals. Health­
care. Vol. 8. MDPI; 2020:26.
06. Abbasian M, Khatibi E, Azimi I, et al. Foundation metrics for eval­
uating effectiveness of healthcare conversations powered by gener­
ative AI. NPJ Digit Med. 2024;7:82.
07. Moreira A, Quintas C, Guimar~aes T, Santos MF. Multichannel 
mobile companions for personalized healthcare opportunities and 
challenges. Proc Comput Sci. 2023;220:838-843.
08. Moore O. How are consumers using generative AI? Accessed Janu­
ary 2024. https://a16z.com/how-are-consumers-using-generative-ai/
09. Denecke K, May R. Investigating conversational agents in health­
care: application of a technical-oriented taxonomy. Proc Comput 
Sci. 2023;219:1289-1296.
10. Plsek PE, Greenhalgh T. The challenge of complexity in health 
care. BMJ. 2001;323:625-628.
11. Sturmberg JP, Martin CM. Complexity and health–yesterday’s tra­
ditions, tomorrow’s future. J Eval Clin Pract. 2009;15:543-548.
12. Luo R, Sun L, Xia Y, et al. BioGPT: generative pre-trained trans­
former for biomedical text generation and mining. Brief Bioin­
form. 2022;23:bbac409.
13. Li Y, Li Z, Zhang K, Dan R, Jiang S, Zhang Y. ChatDoctor: a medical 
chat model Fine-Tuned on a large language model Meta-AI (LLaMA) 
using medical domain knowledge. Cureus. 2023;15:e40895.
14. Meier P, Beinke JH, Fitte C, Behne A, Teuteberg F. FeelFit-Design 
and Evaluation of a Conversational Agent to Enhance Health 
Awareness. ICIS; 2019.
15. Montenegro JLZ, da Costa CA, da Rosa Righi R. Survey of con­
versational agents in health. Expert Syst Appl. 2019;129:56-67.
16. Tudor Car L, Dhinagaran DA, Kyaw BM, et al. Conversational 
agents in health care: scoping review and conceptual analysis. J 
Med Internet Res. 2020;22:e17158.
12                                                                                                                                                                                             
JAMIA Open, 2025, Vol. 8, No. 4

---

<!-- Page 13 -->

17. Laranjo L, Dunn AG, Tong HL, et al. Conversational agents in 
healthcare: a systematic review. J Am Med Inform Assoc. 
2018;25:1248-1258.
18. Zhao WX, Zhou K, Li J, et al. A survey of large language models. 
arXiv preprint arXiv: 230318223. 2023.
19. Han R, Acosta JN, Shakeri Z, Ioannidis J, Topol E, Rajpurkar P. 
Randomized controlled trials evaluating AI in clinical practice: a 
scoping evaluation. medRxiv2023:2023-09.
20. Sallam M. ChatGPT utility in healthcare education, research, and 
practice: systematic review on the promising perspectives and valid 
concerns. Healthcare. 2023;11:887.
21. Biswas S. ChatGPT and the Future of Medical Writing. Radiologi­
cal Society of North America; 2023.
22. Aydın €O, Karaarslan E. OpenAI ChatGPT generated literature 
review: digital twin in healthcare. SSRN 4308687. 2022.
23. Chen S, Kann BH, Foote MB, et al. Use of artificial intelligence 
chatbots for cancer treatment information. JAMA Oncol. 
2023;9:1459-1462.
24. Liu C, Ma Y, Kothur K, Nikpour A, Kavehei O. BioSignal Copilot: 
Leveraging the power of LLMs in drafting reports for biomedical 
signals. medRxiv. 2023:2023-06.
25. Lee J, Yoon W, Kim S, et al. BioBERT: a pre-trained biomedical 
language representation model for biomedical text mining. Bioin­
formatics. 2020;36:1234-1240.
26. Gu Y, Tinn R, Cheng H, et al. Domain-specific language model 
pretraining for biomedical natural language processing. ACM 
Trans Comput Healthcare (HEALTH). 2021;3:1-23.
27. Gutierrez BJ, McNeal N, Washington C, et al. Thinking about 
GPT-3 In-Context Learning for Biomedical IE? Think Again. In: 
Findings of the Association for Computational Linguistics: 
EMNLP 2022. 2022:4497-4512.
28. Moradi M, Blagec K, Haberl F, Samwald M. Gpt-3 models are 
poor few-shot learners in the biomedical domain. arXiv preprint 
arXiv: 210902555. 2021.
29. Xu S, Yang L, Kelly C, et al. ELIXR: towards a general purpose X-ray artificial intelligence system through alignment of large lan­
guage models and radiology vision encoders. arXiv preprint arXiv: 
230801317. 2023.
30. Belyaeva A, Cosentino J, Hormozdiari F, et al. Multimodal llms 
for health grounded in individual-specific data. In: Workshop on 
Machine Learning for Multimodal Healthcare Data. Springer 
Nature Switzerland; 2023:86-102.
31. Guerreiro NM, Alves DM, Waldendorf J, et al. Hallucinations in 
large multilingual translation models. Trans Assoc Comput Lin­
guist. 2023;11:1500-1517.
32. Neisser U. Perceiving, anticipating, and imagining. Perception and 
Cognition: Issues in the Foundations of Psychology. University of 
Minnesota Press; 1978.
33. Yao S, Yu D, Zhao J, et al. Tree of thoughts: deliberate problem 
solving with large language models. arXiv preprint arXiv: 
230510601. 2023.
34. Yao S, Zhao J, Yu D, et al. React: synergizing reasoning and acting 
in language models. arXiv preprint arXiv: 221003629. 2022.
35. Wang L, Xu W, Lan Y, et al. Plan-and-solve prompting: improving 
zero-shot chain-of-thought reasoning by large language models. 
arXiv preprint arXiv: 230504091. 2023.
36. Google. Google Translate. Accessed January 2024. https://py-goo­
gletrans.readthedocs.io/en/latest/
37. Lyu H, Jiang S, Zeng H, et al. LLM-Rec: Personalized recommen­
dation via prompting large language models. In: Findings of the 
Association for Computational Linguistics: NAACL 2024. 
2024:583-612.
38. Hao Y, Chi Z, Dong L, Wei F. Optimizing prompts for text-to-image 
generation. 
Adv 
Neural 
Inf 
Process 
Syst. 
2023;36:66923-66939.
39. OpenAI. ChatGPT: prompt engineering instructions. Accessed 
January 2024. https://platform.openai.com/docs/guides/prompt-engineering/strategy-write-clear-instructions
40. Labbaf S, Abbasian M, Azimi I, Dutt N, Rahmani AM. ZotCare: a 
flexible, personalizable, and affordable mhealth service provider. 
Front Digit Health. 2023;5:1253087.
41. Jusoh S. A survey on trend, opportunities and challenges 
of 
mHealth 
apps. 
Int 
J 
Interact 
Mob 
Technol. 
2017;11:73-85.
42. Chiarini G, Ray P, Akter S, Masella C, Ganz A. mHealth technolo­
gies for chronic diseases and elders: a systematic review. IEEE J Sel 
Areas Commun. 2013;31:6-18.
43. ilumivu. ilumivu. Accessed January 2024. https://ilumivu.com/
44. Nori H, Lee YT, Zhang S, et al. Can generalist foundation models 
outcompete special-purpose tuning? case study in medicine. arXiv 
preprint arXiv: 231116452. 2023.
45. Hiemstra D. Information retrieval models. Information retrieval: 
searching in the 21st Century. John Wiley & Sons; 2009:1-19.
46. Turtle HR, Croft WB. A comparison of text retrieval models. 
Comput J. 1992;35:279-290.
47. Nori H, Lee Y, Zhang S, et al. Can generalist foundation models 
outcompete special-purpose tuning? Case study in medicine. 
arXiv. 2023.
48. Topol EJ. As artificial intelligence goes multimodal, medical appli­
cations multiply. Science. 2023;381:adk6139.
49. Clarke MA, Moore JL, Steege LM, et al. Health information needs, 
sources, and barriers of primary care patients to achieve patient-centered care: a literature review. Health Informatics J. 
2016;22:992-1016.
50. Jain R. Folk computing. Commun ACM. 2003;46:27-29.
51. Borovoy RD. Folk Computing: Designing Technology to Support 
Face-to-Face Community Building [PhD Thesis]. Massachusetts 
Institute of Technology; 2002.
52. Labbaf S, Abbasian M, Nguyen B, et al. Physiological and Emo­
tional Assessment of College Students Using Wearable and Mobile 
Devices During the 2020 Covid-19 Lockdown: An Intensive, Lon­
gitudinal Dataset. Longitudinal Dataset. 2023.
53. Samsung. Samsung Gear Watch; Accessed January 2024. https:// 
www.samsung.com/us/mobile/wearables/smartwatches/gear-sport-blue-sm-r600nzbaxar/
54. Makowski D, Pham T, Lau ZJ, et al. NeuroKit2: a python toolbox 
for neurophysiological signal processing. Behav Res Methods. 
2021;53:1689-1696. 
https://doi.org/10.3758%2Fs13428-020-01516-y.
55. Shaffer F, Ginsberg JP. An overview of heart rate variability met­
rics and norms. Front Public Health. 2017;5:258.
56. Khatibi E, Abbasian M, Azimi I, et al. Impact of COVID-19 pan­
demic on sleep including HRV and physical activity as mediators: 
a causal ML approach. 2023 IEEE 19th International Conference 
on Body Sensor Networks (BSN). IEEE; 2023:1-4.
57. Yang Z, Khatibi E, Nagesh N, et al. ChatDiet: Empowering 
personalized nutrition-oriented food recommender chatbots 
through 
an 
LLM-augmented 
framework. 
Smart 
Health. 
2024;32:100465.
58. Abbasian M, Yang Z, Khatibi E, et al. Knowledge-infused llm-powered conversational health agent: A case study for diabetes 
patients. In: 2024 46th Annual International Conference of the 
IEEE Engineering in Medicine and Biology Society (EMBC). 
IEEE; 2024:1-4.
59. Park JI, Abbasian M, Azimi I, et al. Building trust in mental health 
Chatbots: safety metrics and LLM-based evaluation tools. arXiv 
preprint arXiv: 240804650. 2024.
60. Abbasian M, Azimi I, Feli M, Rahmani AM, Jain R. Empathy 
through multimodality in conversational interfaces. arXiv preprint 
arXiv: 240504777. 2024.
61. Feli M, Azimi I, Liljeberg P, Rahmani AM. An LLM-powered 
agent for physiological data analysis: a case study on PPG-based heart rate estimation. arXiv preprint arXiv: 250212836. 
2025.
62. Singh S, Karatzas A, Fore M, Anagnostopoulos I, Stamoulis D. An 
LLM-tool compiler for fused parallel function calling. arXiv pre­
print arXiv: 240517438. 2024.
JAMIA Open, 2025, Vol. 8, No. 4                                                                                                                                                                                             
13

---

<!-- Page 14 -->

63. Kim S, Moon S, Tabrizi R, et al. An LLM compiler for parallel 
function calling. In: Proceedings of the 41st International Confer­
ence on Machine Learning. 2024:24370-24391.
64. Gim I, Lee S, Zhong L. Asynchronous LLM function calling. arXiv 
preprint arXiv: 241207017. 2024.
65. Claude. Claude: A next-generation AI assistant for your tasks, no 
matter the scale. Accessed January 2024. https://www.anthropic. 
com/product
66. Hathaliya JJ, Tanwar S. An exhaustive survey on security and pri­
vacy issues in healthcare 4.0. Comput Commun. 2020;153: 
311-335.
67. Price WN, Cohen IG. Privacy in the age of medical big data. Nat 
Med. 2019;25:37-43.
68. Xu Y, Ma T, Tang M, Tian W. A survey of privacy preserving data 
publishing using generalization and suppression. Appl Math Inf 
Sci. 2014;8:1103-1116.
69. Wang X, Wei J, Schuurmans D, et al. Self-consistency improves 
chain of thought reasoning in language models. arXiv preprint 
arXiv: 220311171. 2022.
70. Abbasian M, Khatibi E, Azimi I, et al. Foundation metrics for eval­
uating effectiveness of healthcare conversations powered by gener­
ative AI. NPJ Digital Med. 2024;7:82.
© The Author(s) 2025. Published by Oxford University Press on behalf of the American Medical Informatics Association.
This is an Open Access article distributed under the terms of the Creative Commons Attribution License (https://creativecommons.org/licenses/by/4.0/), which permits 
unrestricted reuse, distribution, and reproduction in any medium, provided the original work is properly cited.
JAMIA Open, 2025, 8, 1–14
https://doi.org/10.1093/jamiaopen/ooaf067
Research and Applications
14                                                                                                                                                                                             
JAMIA Open, 2025, Vol. 8, No. 4

---
