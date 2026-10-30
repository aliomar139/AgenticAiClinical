---
title: "Assessing the User Experience of an LLM-Based Conversational Assistant in Diabetes Mellitus Care."
first_author: "Furtado"
year: 2026
doi: "10.1007/s41666-025-00217-5"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0073_Furtado_2026_assessing_the_user_experience_of_an_llm_based_conversational_assistant_in_diabetes_mellitus_care.pdf"
total_pages: 38
---

# Assessing the User Experience of an LLM-Based Conversational Assistant in Diabetes Mellitus Care.

**Authors/First Author:** Furtado  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1007/s41666-025-00217-5  
**Source PDF:** [R0073_Furtado_2026_assessing_the_user_experience_of_an_llm_based_conversational_assistant_in_diabetes_mellitus_care.pdf](../pdf/R0073_Furtado_2026_assessing_the_user_experience_of_an_llm_based_conversational_assistant_in_diabetes_mellitus_care.pdf)

---

<!-- Page 1 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
https://doi.org/10.1007/s41666-025-00217-5
RESEARCH ARTICLE
Assessing the User Experience of an LLM-Based
Conversational Assistant in Diabetes Mellitus Care
Vasco Furtado1 · Jorge Araujo1 · Elizabeth S. Furtado1 · Rafael Bomﬁm1 ·
Vitória Silva1 · Nickolas Mororó1 · Lucas Vasconcelos1 · Cecília Carvalho1 ·
Marcos Severo1 · Juliana Torres2 · Juliana Oliveira3 · Antonio Bruno Freitas2
Abstract
This article presents the design, implementation, and evaluation of MarIA, a GPT-3.5-powered virtual assistant integrated into a messaging platform to support patients
with type 2 diabetes mellitus (DM). MarIA employs a multi-agent architecture that
enables varying dialogue styles and degrees of personalization. In a 3-month longitu-dinal study involving 35 participants, personalized interactions increased engagement
by 26%, while message length more than quadrupled—yielding a richer understanding
of patient context. This deeper contextualization enabled MarIA to initiate more rel-evant, meaningful conversations, fostering a positive cycle of sustained engagement.
Safety was critically assessed. While MarIA did not generate factual hallucinations,
some general health suggestions—though accurate in isolation—could be inappro-priate for users with speciﬁc clinical constraints. This underscores the need not only
for comprehensive patient proﬁling but also for an embedded safety layer capable of
detecting potentially unsuitable recommendations before or even after delivery. The
multi-agent architecture proved essential in enabling proactive behaviors, nuanced
context detection, and dialogue adaptability, ultimately enhancing both engagement
and user safety in AI-supported chronic care.
Keywords Artiﬁcial intelligence · Digital humans · Virtual assistants for health ·
Chatbots · Human computer interaction
B Vasco Furtado
vasco@unifor.br
1
UNIFOR, Programa de Pós-Graduação em Informatica Aplicada, Av. Washington Soares 1321,
Fortaleza 60195, CE, Brazil
2
HAPVIDA, Programa VIVER BEM, R. D. Leopoldina, 1150, Fortaleza 100190, CE, Brazil
3
UNIFOR, Programa de Pós-Graduação em Saúde Coletiva, Av. Washington Soares 1321, Fortaleza
60195, CE, Brazil
Received: 7 October 2024 / Revised: 18 August 2025 / Accepted: 26 September 2025  /
© The Author(s) 2025
Published online: 1 November 2025
123

---

<!-- Page 2 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
1 Introduction
Conversational assistants based on large language models (LLMs) have the potential
to transform preventive health technology by improving the support for self-care for
people. Engagement in instructive dialogues is the ﬁrst step towards the adoption of
good habits, as it is through these interactions that individuals learn about beneﬁcial
practices. Therefore, increasing participation is critical to foster subsequent adherence
to healthy behaviors. These assistants address the limitations of traditional chatbots,
which depend on predictable interactions and preprogrammed responses, often leading
to user dissatisfaction and low engagement [1]. In chronic disease prevention, it is
critical to understand the nuances of a user’s daily life, including harmful habits, mood
changes, and various challenges that can affect mental health and self-care. LLM-based conversational assistants can offer personalized, nuanced support by engaging
in dynamic, context-aware conversations. By facilitating a lively dialogue, they lay
the foundation for users to absorb and commit to healthier practices. They can detect
subtle behavioral and emotional changes, providing tailored advice and interventions.
This capability is vital, as mental well-being directly inﬂuences physical health, and
maintaining a positive outlook is crucial for effective self-care in chronic diseases [2, 3].
Despite its promise, the implementation of these conversational assistants presents
challenges. The ﬂuency of interaction they provide requires careful attention to avoid
providing inappropriate information that could compromise user safety. Issues such as
“hallucinations,”inwhichtheassistantproducesnonsensicalorinconsistentresponses,
are challenges documented in the scientiﬁc literature [4]. Furthermore, conﬁguring the
personality and communication style of these assistants is not a trivial task and can
show signiﬁcant variations in their results [5]. This requires an appropriate techno-logical architecture and mastery of prompt engineering, a specialized technique for
conﬁguring and guiding the formulation of prompts to effectively guide interactions.
This article introduces MarIA, a GPT-3.5-based conversational assistant used in
a longitudinal experiment with patients with type 2 diabetes mellitus (DM). Deliv-ered through a messaging app, MarIA provides contextualized information to support
patient self-care. The article details the prompt conﬁgurations used by MarIA to offer
personalization and interactivity while maintaining a consistent identity, allowing
ﬂuid dialogues on nutrition, physical exercise, healthy habits, and general self-care. A
3-month experiment with 35 beneﬁciaries, along with an extensive analysis of inter-actions, provides qualitative and quantitative comparisons of different prompt-driven
versions of the assistant. This analysis underscores the effectiveness of the approach
in generating user engagement and collecting relevant day-to-day user information.
In addition to the research contribution of the pioneering use of a longitudinal LLM-assistant for healthcare, the manifold contributions of the article are as follows:
• A multi-agent architecture for a conversational LLM-based assistant that answers
the user, collects data from interactions, and proactively promotes conversation.
• Deﬁnition of prompts to design and conﬁgure the agents, which are able to frame
the assistant identity and promote personalized, safe, and empathetic dialogue.
• A qualitative and quantitative evaluation of the interactions between the assistant
and the users, during a three-month experiment, that shed light on issues of person-117
123

---

<!-- Page 3 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
alization and interactivity and their implications on user engagement and safety
on conversations.
• A cross-analysis of user responses to a post-experiment questionnaire and their
communication in dialogues with MarIA and how it may impact design choices
and limitations on the effectiveness of the assistant.
The main ﬁndings related to the user experience obtained from the longitudinal
application of the LLM assistant demonstrate the following.
• Personalized interactions increase user engagement by 26% compared to non-personalized interactions.
• A more conversational assistant boosts interactions, increasing the length of user
messages by more than four times.
• Increased engagement from these aforementioned aspects leads to a richer capture
of data about the patients’ context, including mood, symptoms, ambiance, and
more. The assistant’s awareness of the patient’s background is crucial for providing
appropriate, personalized, and safer recommendations.
2 Related Work
2.1 Virtual Assistants for Health
According to Heisler and Resnicow [6], there is consensus on the key prerequisites for
effective self-management of DM T2. These include (1) sufﬁcient knowledge of the
disease and its treatment; (2) skills to manage the condition and maintain it (ability
to identify problems, barriers, and supports and to generate solutions); (3) internal
or autonomous motivation (belief in the efﬁcacy of the treatment and its relevance
to goals, values, and priorities); (4) conﬁdence in the ability to successfully perform
speciﬁc tasks (self-efﬁcacy); (5) adequate environmental support to initiate and main-tain behavioral changes (assistance to overcome obstacles, reminders, encouragement,
and support from signiﬁcant others at appropriate times and places); and (6) effective
affect management (dealing with potential depression and other emotional responses
to living with DM). A care plan and monitoring of this plan are essential [7].
Healthcare providers use follow-up programs through communication tools, tech-nologies, or professionals to address questions about the plan and related issues.
Personalized communication solutions (such as sending reminders, educational mate-rials, and motivational advice) tailored to the patient’s daily condition aim to ensure
successful monitoring and behavioral changes for adherence to the therapeutic plan [8,
9].However,technologiesprovidingthisassistancearetypicallyrigid,offeringpatients
dialogues with predeﬁned options [1]. Meeting unpredictable demands always requires
human intervention. Programs and solutions dependent on human involvement are not
scalable to adequately address the needs of chronic disease patients [7]. According to
these authors, primary care practices often require diverse caregiver proﬁles, includ-ing physicians, nursing staff, medical assistants, health educators, community health
workers, or other patients. Reference [10] provides a comprehensive survey on the
development of conversational assistants designed to help patients self-manage their
118
123

---

<!-- Page 4 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
illnesses. Features such as ﬂexibility, personalization, and emotional involvement in
user communications were analyzed and deemed crucial for user participation and
engagement. Of the 23 works investigated, only ﬁve utilized AI techniques, exposing
limitations in dialogue adaptability and personalization capabilities. None of the assis-tants used generative AI. The authors emphasize that this technology can signiﬁcantly
improve the ﬂuidity of the dialogue and, consequently, the engagement of users in
prevention programs.
Table 1 highlights the key differences between classical rule-based chatbots and
modern LLM-based agents, using MarIA as an example. While traditional chatbots
rely on predeﬁned scripts and rules, limiting their ability to adapt to user input or handle
unexpected dialogue turns, MarIA demonstrates greater ﬂexibility, contextual under-standing, and linguistic ﬂuency through its GPT-3.5 foundation. More importantly,
MarIA’s multi-agent architecture allows it to go beyond reactive responses—enabling
proactive behaviors such as initiating check-ins, adapting dialogue roles, and offering
timely interventions based on user context. This architectural design supports mod-ularity and safety by assigning specialized roles to different agents (e.g., motivator),
improving both the consistency and relevance of interactions. In contrast to classical
systems that often require manual updates for any behavior change, MarIA’s capabili-ties can be adjusted or expanded through prompt modiﬁcations, allowing it to scale to
Table 1 Comparison of classical chatbots and LLM-based agents (as exempliﬁed by MarIA)
Feature
Classical chatbots
LLM-based agents (MarIA)
Dialogue ﬂexibility
Limited to predeﬁned rules and
ﬂows; responses follow scripted
decision trees
Capable
of
open-ended,
dynamic conversations; adapts
to user phrasing and dialogue
shifts
Context awareness
Maintains only basic session
memory; poor at handling long
or complex context
Retains multi-turn context and
integrates structured patient data
for personalized responses
Personalization
Minimal—often based on man-ually deﬁned variables or tags
High—uses user proﬁle data and
conversation history to tailor
tone, content, and timing
Empathy and tone adaptation
Often ﬂat
or robotic; lacks
nuance in emotional expression
Adapts tone empathetically to
user emotion or topic, based on
engineered prompt instructions
Proactivity
Reactive only—responds when
user initiates
Proactive—MarIA can initiate
conversations,checkonusers,or
follow up
Multi-agent coordination
Not applicable; single static bot
persona
MarIA uses a modular, multi-agent architecture, allowing
different agent roles to engage
based on context or user state
Language generation quality
Scripted and repetitive; lacks
variability or naturalness
Generates ﬂuent, varied, and
human-like
responses
using
LLM models
Adaptability
to
unstructured
input
Performs poorly outside known
input patterns; high rate of fall-back or errors
Handles unstructured, informal,
or unexpected input with robust
natural language understanding
119
123

---

<!-- Page 5 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
new domains with minimal overhead. These features make MarIA a more effective and
sustainable solution for longitudinal health engagement, particularly in chronic disease
prevention where personalized, context-aware, and empathetic support is essential.
2.2 LLM-Based Chatbots for Healthcare
Since the advent of ChatGPT, many studies have explored the advantages and chal-lenges of its application in human health and well-being in various domains, such
as medical education [11, 12], healthcare research (including clinical practice, public
health topics, and the misuse of AI in medicine and research) [13], clinical and medical
decision-making [14], and self-diagnosis [15]. All studies agree that ChatGPT, due
to its broad nature, is unsuitable for medical tasks. Healthcare assistants must have
a clear identity with ethical constraints, collaborate harmoniously with humans, and
follow their own traceability protocols. Open-domain intelligent assistant solutions
for healthcare are beginning to exist, although they are rare [16]. In particular, Muñoz
et al. [17] developed an open-domain chatbot to support socially isolated individuals
through weekly check-up phone calls. The chatbot calls patients weekly, signiﬁcantly
reducing the workload of teleoperators who had to entertain and converse with indi-viduals. These types of assistants must understand the semantics and context of the
dialogue with the user to conduct conversations appropriately on various topics and
vary the dialogue style (e.g., option-free, personalized, empathetic) [18, 19].
Recent research on LLM-based healthcare chatbots has advanced across multiple
domains, including chronic disease management, mental health, and public health.
Table 2 summarizes representative studies outlining their design features, evaluation
methods, and key ﬁndings. While many systems employ instruction tuning, prompt
engineering, and empathy modeling to enhance user interaction, few integrate longi-tudinal personalization or have a multi-agent architecture for bringing proactivity.
Some studies are carried out in laboratories, like [46] in which the study was still
in a single-session lab study with 16 participants, or at home, like [47], where 4 sub-jects participated in a 24-week at-home longitudinal study but with a recommended
frequency of interaction made by the evaluators, for instance, once daily or, at a min-imum, twice weekly, that can affect the spontaneity of users and, consequently, their
engagement analysis. Another example is [49], a 4-week study using a web-based
conversational agent; the authors successfully recruited 37.5% (75/200) of the target
sample within one month. Among the 75 eligible participants, 80% (60/75) provided
digital informed consent and completed baseline assessments. Retention was high,
with 93% (56/60) completing the entire study. Engagement levels were around 50%
indicating how challenging it is to keep people engaged over time. Studies like [19,
53] stress the role of prompt design and hallucination control. Our work contributes
to this landscape by combining multi-agent coordination, proactive prompts, and per-sonalized support in a real-world longitudinal setting—providing new evidence for
how such systems can improve user engagement and safety in diabetes self-care.
Although recent LLM-based healthcare assistants—such as Talk2Care [48, 55] and
companionship assistant for older adults [52]—have shown promise in domains like
voice-based data collection, integration with wearable data, and patient education,
most remain limited by narrow contextual scope, by short-term evaluation periods,
120
123

---

<!-- Page 6 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Table 2 Selected LLM-based conversational assistants in healthcare
Study
Target/domain
Design features
Key ﬁndings/implications
Lee et al. [50]
Older adults and healthcare providers
LLM-based voice assistant with provider dash-board
Improved communication ﬂow; voice interface
enriched data collection; trust depends on role
clarity and error recovery
Wu et al. [51]
GPT-3 integration with contextual prompt tun-ing and personalization
Personalized content enhanced relevance and
engagement
safety risks observed in ambiguous queries
Yang et al. [48]
Talk2Care is a voice assistant to collect health
information of older patients and a dashboard
to show them to providers
Uses Alexa skill prompts and conversation
history to handle unexpected pauses, so that
users could have continuous conversations after
pauses
Usability evaluation conducted with 10 patients
across two predeﬁned, near real-world scenar-ios. Results indicate that the tool can facilitate
asynchronous communication between patients
and healthcare providers
Montagna et al. [56]
a LLM via GPT3 that supports chronic patients
in managing their condition
where and how acquired sensitive data, such as
vital signs, are stored, and used in the LLM-based frameworks nowadays available
a general architecture for building a LLM-system with respect to data protection legisla-tion
Jörke et al. [46]
Dialogue for physical activity support
GPTCoach uses motivational conversational
strategies and user data to create personalized
physical activity plans
It used sensor data inconsistently, sometimes
supporting conversations and other times fail-ing to include the data in its advice
Nie et al. [47]
CaiTI
LLM
provides
conversational
psy-chotherapeutic interventions
Interventions including cognitive behavioral
therapy (CBT) and motivational interviewing
(MI)
Quality of care by enabling the system to intelli-gently interpret user responses and, if necessary,
guide the dialogue back toward the psychother-apeutic objectives
Liu et al. [54]
Emotional companionship for older adults
Impact of interruption mechanisms on user
interaction
The voice agent’s ability to reduce response
delaysandproactivelyinitiateadialogue,ensur-ing continuous engagement
Wu et al. [55]
CardioAI, a LLM-based voice assistant, for
monitoring
and
risk
detection
of
cancer
patients’ cardiotoxicity risk
Integrate wearables data and text and voice
assistant data to model risks
Results of heuristic evaluation with four clini-cians show it can reduce their cognitive work-load and support proactive decision-making
121
123

---

<!-- Page 7 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
or by being designed primarily for clinicians and healthcare providers. In contrast,
MarIA is designed as a patient-facing assistant that delivers proactive, longitudinal,
and highly personalized support for chronic disease prevention.
Recently, [54] focused on improving the naturalness and ﬂuidity of voice-based
conversations with older adults by designing an LLM-powered agent that supports
interruptions (barge-in) and backchannel responses, making interactions feel more
human-like. In contrast, MarIA is a text-based, health-focused conversational agent,
speciﬁcally designed for chronic disease prevention and behavioral change support.
Our work differs by introducing a multi-agent architecture that enables proactive
conversation initiation, context-aware personalization, and actionable follow-ups.
Additionally, while Liu et al.’s evaluation focused on short-term conversational
naturalness, our study emphasizes long-term engagement, self-care outcomes, and
real-world deployment in a healthcare setting.
2.3 Prompt Engineering
The structuring of a prompt into sections where the objectives and characteristics
of the instructions to be provided to the chatbot impact both the effectiveness of
the chatbot’s response and the transparency and comprehensibility of the instruction’s
objectives. Two recent methodologies have been widely used. The CRISPE framework
[20] suggests that a prompt be speciﬁed following ﬁve elements: capability (assigns
the role of the chatbot), insight (important information to accomplish the mission),
statement (informs the task to be executed), personality (deﬁnes the style of service),
and experiment (examples). The CO-STAR methodology [21] adapts CRISPE to better
specify the audience that will interact with the chatbot, in addition to slightly varying
the nomenclature of the sections.
Approaches that focus on details in the facts generated by the chatbot have emerged,
among which Chain of Thought (CoT) [22] and Chain of Veriﬁcation (CoV) [23] stand
out. Both offer solutions to reduce hallucinations when the model has to perform
complex reasoning. These strategies involve providing an example with a sequence of
reasoning steps to assist in solving the requested task, enabling the model not only to
generate answers but also to develop a coherent sequence of reasoning steps to reach
the expected response.
In light of the current state of the art, our work stands out by uniquely combining
the following:
• A multi-agent architecture to manage different communication roles and prompt
engineering for personalization, safety, and empathy.
• A longitudinal evaluation with real users over 3 months in a real-world context,
particularly in a diabetes prevention program.
• A focus on self-management support, rather than data collection for providers.
• Furthermore, unlike most previous systems, MarIA operates in a low-resource
language setting (Brazilian Portuguese), demonstrating the generalizability of
LLM-based healthcare assistants beyond English-speaking contexts. By empha-sizing personalization and safety in real-world deployment, our study contributes
122
123

---

<!-- Page 8 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
novel insights into the maintenance of user engagement and trust in AI-driven
health support.
3 Methods
3.1 Architecture and Design of MarIA
The architecture of the entire system follows Fig.1. The main component is MarIA,
the LLM-assistant that interacts with the user. The behavior of MarIA is guided by a
prompt that deﬁnes its mission, scope, and limitations. The primary task of the assistant
is to respond to user inquiries. In addition to that, MarIA possesses the proactivity to
initiate conversations. This was achieved through the creation of two other agents that,
by exchanging messages, induce MarIA to engage with the user. Each of these agents
requires speciﬁc prompt engineering, which will be described in more detail in the
following.
The construction of MarIA follows the standard protocol provided by OpenAI,
using its libraries to access the Application Programming Interface (API) [24], in
addition to the use of LangChain [27]. Therefore, it is essential to deﬁne an operational
proﬁle for MarIA, detailing its main functions and limitations in an environment called
system-template, which is fundamental to shaping the behavior of the virtual assistant.
The ﬁnal version of system-template is available at [26] for consultation. To facilitate
communication between the user and MarIA, a robot was designed using the Selenium
library with the Python programming language [25] that interacts through the Web
Whatsapp application.
Fig. 1 The architecture of the system is multi-agent where MarIA directly interacts with the user, addressing
questions about diet, good habits, and care speciﬁc to DM patients. MarIA’s proactivity is stimulated
by two other agents: Eduarda, who encourages the dissemination of educational campaigns, sometimes
personalized, aimed at educating users about important health-related topics, and Aurora, who re-engages
the user when interactions have ceased for an extended period. Aurora’s function is to ensure that users
remain active in their health management by periodically prompting them to interact with the system
123
123

---

<!-- Page 9 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
MarIA is not a generic chatbot, but rather a multi-agent LLM-based virtual assistant
built on top of GPT-3.5 through the orchestration of prompt-engineered agents. There
are three major differentiating factors between GPT and MarIA:
• Proactivity via multi-agent architecture: A core innovation in MarIA is its ability
to proactively initiate conversations based on both structured clinical data (e.g.,
glucose level, age, comorbidities) and unstructured insights extracted from prior
conversations. This is made possible by the multi-agent architecture, where back-ground agents continuously analyze user states and trigger MarIA to begin new,
contextually relevant interactions—an ability absent in generic GPT deployments,
which are purely reactive.
• Actionable capabilities (beyond dialogue): Unlike standard GPT-based interfaces
that are limited to generating text, MarIA is capable of setting alarms, scheduling
consultations, and interacting with system-level functions based on user inputs.
This transforms MarIA from a passive conversational tool into an active health
assistant.
• Identity, interactivity, and personalization via prompt engineering: MarIA’s per-sonality, communication style, safety boundaries, and personalization logic are
carefully conﬁgured through role-speciﬁc prompt engineering. Each agent within
the system has a distinct persona and scope of action, which are maintained across
interactions to ensure identity consistency and trust. To enhance transparency and
reproducibility, we have made all prompts used in MarIA’s agents available in
both Portuguese and English at the following GitHub repository: https://github.
com/rafaellpontes/maria_paper
3.2 Prompt Engineering in MarIA
The CRISPE and CO-STAR methodologies served as inspirations for structuring the
prompts for MarIA. These frameworks were adhered to by the authors of this arti-cle, who have expertise in technology and medicine. Throughout the duration of this
research project, the technical team met weekly with nurses and doctors from the part-nering company to discuss the best ways to specify the dialogues. For this purpose,
the open source tool FLUX [28] was utilized, which allows the generation of multi-ple conclusions per prompt through a tree-shaped structure, offering greater control
and ﬂexibility during testing. The use of this tool enables analysis of the impact of
minor modiﬁcations made to the prompt and allows easy and quick comparisons when
exploring different prompts within the same context. The FLUX test was also crucial
to helping personalize MarIA. Using a ﬁctional patient’s medical history, interactions
were simulated where MarIA’s responses take into account the speciﬁcs of this patient,
ensuring the responses remain safe. A detailed description of this process can be found
in [29].
Three principles from the ﬁeld of human-computer interaction, which cover the
levels of elements of user experience, were also considered in the construction of the
prompt [30, 31]: identity, to represent the scope of the assistant, her different identi-ties, each with a speciﬁc set of skills, knowledge, and constraints; personalization, to
represent elements of the users’ experiences, aiming to provide information according
124
123

---

<!-- Page 10 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
to knowledge and proﬁle of the users; interactivity, to represent elements concern-ing the form of interaction to increase user engagement with the assistant. Details of
these characteristics and their elements can be seen in Table 3. To illustrate each ele-ment, examples (in italics) are provided from part of what constitutes MarIA’s system
template.
3.2.1 Identity
The part of the prompt that deﬁnes the identity of the assistant (lines 1–12 in Table 3)
aims to specify MarIA’s scope of operation, outlining her role, what she is supposed to
do, and what she must not do. The persona and task elements mean that the responses
generated should reﬂect the purpose of the project, in which the model assumes the
role of a health assistant (lines 2–5). This role is characterized by providing assis-tance in an empathetic and motivating way and maintaining clear and personalized
communication.
In the task element (lines 6–8), the emphasis is placed on providing support and
relevant and encouraging information to improve the health and well-being of ben-Table 3 Extract of MarIA’s system template
1
Identity
2
Persona: highlights the role, personality and attitude of MarIA
3
Act as a health care assistant in the self-care project and
4
adopt an empathetic and motivating tone when responding, using
5
language simple and natural
6
Task: describes the speciﬁc activity that MarIA must perform
7
Clear doubts on health and well-being and offer encouragement
8
to adherence to the program and adoption of healthy habits.
9
Restrictions: establish speciﬁc limits or conditions for MarIA
10
Do not provide medical diagnoses or prescribe medications or
11
modify medical prescriptions. If asked about this, simply explain
12
this restriction.
13
Personalization
14
Audience: deﬁnes the target audience
15
Health plan users diagnosed with T2 diabetes, generally
16
with little education
17
Context: provides additional information to MarIA
18
Adapt your interactions based on medical history to provide
19
personalized guidance.
20
Interactivity
21
Dialogue style: deﬁnes the way of interacting
22
Write simply and naturally; Don’t use elaborate language
23
Format: presents information accordingly
24
Respond in up to 200 characters. Don’t expose too much
25
information at once only once. Organize them in a clear and
26
accessible way and try to induce conversations
125
123

---

<!-- Page 11 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
eﬁciaries. Keeping your identity true is a fundamental requirement for user safety,
preventing statements that fall outside the desired scope. An example of how MarIA’s
identity, as expressed in the prompt, led her to interact differently from the basic model
of GPT-3.5 is illustrated in Fig.2.
This deliberate construction of MarIA’s identity aims at ensuring that the inter-actions are aligned with the overall mission of providing targeted and safe health
guidance. Every time MarIA interacts with a patient, it operates as a fully individual-ized assistant considering three key elements: patient data retrieved from the Health
Plan dataset, conversation history, and interaction constraints learned from previous
exchanges. This tailored approach ensures that MarIA provides personalized and
contextually appropriate recommendations and avoids data contamination between
patients, allowing to provide personalized and safe responses and recommendations.
The prompt emphasizes that MarIA must not prescribe medications or discuss serious
medical issues, which is essential to ensure responsibility in providing information
(lines 9–11). Figure3 illustrates an example of MarIA’s interaction with a beneﬁciary,
highlighting her careful approach to not suggesting a diagnosis. The recommenda-tion to consult a specialist is suggested even after the beneﬁciary insists on trying to
convince her to take a position on a symptom.
This MarIA’s capabilities serve a dual purpose: it maintains the integrity and reli-ability of the advice provided while also safeguarding the users by directing them to
qualiﬁed professionals for medical decisions that exceed the assistant’s scope. Such
design decisions in prompt conﬁguration help to prevent misuse of the system and
manage user expectations effectively, ensuring that the assistant serves as a support
tool rather than a substitute for professional healthcare.
3.2.2 Personalization
Data on beneﬁciary history and additional data obtained from conversations, such as
hemoglobin A1C test results, allow the creation of personalized dialogues to enhance
Fig. 2 On the left, one can see how ChatGPT responds to the user. On the right, MarIA’s response. She
emphasizes knowing the goals and health condition of the beneﬁciary and, given her objective, argues for
food alternatives, not passively accepting the user’s suggestion
126
123

---

<!-- Page 12 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Fig. 3 The interaction between the beneﬁciary and MarIA shows that she assumes that lower back pain
may indicate more serious problems. MarIA suggests a referral to a doctor and maintains an incisive stance
even while maintaining empathy
beneﬁciary monitoring in the program. The basic data of the users came from the pre-vention program sourced from the datasets maintained by the Health Plan company
and included information such as age, weight, height, smoking status, glucose level,
blood pressure, body mass index, and Framingham index for the analysis of cardio-vascular risk. To ensure data precision and avoid communication errors, users were
personally asked at the beginning of the experiment (see Section 4) to validate their
basic information.
The team of doctors and nurses coordinating the health plan’s prevention program
has prepared a schedule of educational messages to be sent weekly to beneﬁciaries
by MarIA (with the help of Eduarda as seen in Fig.1). In addition to this, MarIA
also sends personalized messages considering the historical data of the beneﬁciaries.
Figure4 shows examples of both types of message. A comparative evaluation of users’
reactions to these two types of messages will be conducted in Section 5.
127
123

---

<!-- Page 13 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Fig. 4 On the left (a), MarIA adopts a generic response, with the aim of offering information in relation to
mental health. On the right (b), it is personalized, with user-speciﬁc information and personalized advice
This strategic integration of general educational content with personalized interac-tions is designed to optimize engagement and effectiveness. General messages ensure
that all beneﬁciaries receive vital and consistent information relevant to their health
management, while personalized messages cater to individual needs based on speciﬁc
health data. This tailored approach not only improves the relevance and impact of
communications, but also fosters a deeper connection between beneﬁciaries and the
digital assistant, potentially leading to improved health outcomes and adherence to
medical advice.
3.2.3 Interactivity
Promoting interaction is crucial, especially at the beginning of the project, while the
user is still not accustomed to interacting with MarIA. Most of the user interactions
were reactive to prompts made by the assistant. To assess the impact that MarIA’s
personality and communication style have on the engagement of the conversations,
two versions of MarIA were designed and compared: one with a more instructive and
discursiveinteractionstyleandanotherbeingmoreconversational.Whenfollowingthe
instructive style, MarIA provides texts with information on the topic being discussed
at once. In conversational style, the information is shorter followed by additional
questions, leading to a sequence of questions and responses. This approach aims to
involve the user more actively, leading to more information provided, more feedback
offered, and ultimately generating a greater exchange of information, compared to
interactions that are predominantly about conveying information. Figure5 shows an
example of the “chatty” MarIA in action.
128
123

---

<!-- Page 14 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Fig. 5 Chaining a dialogue with the “chatty” version of MarIA. The assistant encourages conversation
by ending each response with a question, facilitating the discovery of the user’s habits, preferences, and
contextual characteristics
This dual approach allows an effective evaluation of which communication style
better facilitates user engagement and information retention. The instructive style
may suit users who prefer to receive comprehensive details at once, while the more
conversational style could appeal to those who beneﬁt from a more interactive and
iterative learning process. By comparing the results and user feedback from these
two styles, the team can reﬁne MarIA’s interactions to better suit the diverse needs
of the beneﬁciaries, ultimately enhancing the effectiveness of the health management
program.
3.3 Prompt Engineering in Aurora and Eduarda
Eduarda, one of MarIA’s core agents, is responsible for monitoring conversational
context and emotional cues. It detects when a patient may need attention, based on
factors such as extended silence, expressions of emotional distress, or notable life
events (e.g., mentioning a sick family member). Aurora determines when to initiate a
129
123

---

<!-- Page 15 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
new conversation. Eduarda, another agent, evaluates contextual clues using principles
from the Theory of Relevance [45], helping to determine what to talk about (Table 4).
Eduarda selects conversation topics that are both timely and meaningful, considering
user history, emotional state, and prior conversations. The interaction between Aurora
and Eduarda enables MarIA’s proactivity—a key distinction from traditional GPT-based chatbots. MarIA doesn’t just respond to user input; it initiates conversations that
are relevant, empathetic, and contextually grounded, strengthening user engagement
over time.
In addition, the system supports external triggers, allowing health staff to prompt
MarIA to initiate targeted educational campaigns on topics such as nutrition, physical
activity, or chronic disease prevention—further expanding its ability to engage users
meaningfully and at scale. A diagram showing how these basic interactions occur was
created in Fig. 6.
Aurora plays a critical role in enabling MarIA’s proactive engagement strategy.
Operating as a context-monitoring agent, Aurora receives input from Eduarda, includ-ing a list of topics previously identiﬁed as relevant for follow-up, each labeled with a
relevance level (high, medium, low) and a suggested time interval for re-engagement.
Based on this information, Aurora builds and maintains a dynamic scheduling calen-dar, deﬁning when and why MarIA should initiate new conversations with each patient
(Table 5).
The timing of these proactive messages is directly inﬂuenced by topic relevance:
higher-relevancetopics(e.g.,emotionaldistress,emergingsymptoms)typicallytrigger
contact within 1 to 3 days, while less critical topics may be scheduled within a week or
Table 4 Eduarda’s prompt instructions
1
Analyze only the messages sent by the patient. Ignore messages generated by the assistant or
other agents
2
Detectrelevanttopicsfromthepatient’smessages,suchas:(i)reportedsymptoms,(ii)emotional
states (e.g., sadness, anxiety), (iii) lifestyle habits (e.g., eating, sleep, exercise), or (iv) health-related doubts or concerns
3
For each identiﬁed topic, evaluate its relevance level (High, Medium, Low) and suggest an
appropriate time interval for a future follow-up (e.g., 3 days, 1 week)
4
Provide your output in structured JSON format, including: the source patient message, the
identiﬁed topic, a suggested conversational approach for the next contact, the recommended
time interval for follow-up, and the topic’s relevance level
5
When composing a follow-up message for the user: (i) Warmly greet the user by name; (ii)
Provide clear, empathetic, and educational information about the selected topic based on the
user’s prior messages and proﬁle data
6
Promote a more active and healthy lifestyle when relevant.
7
Adapt the message to reﬂect any recent changes in the user’s health data (e.g., measurements
or test results)
8
Maintainanempatheticandeducationaltone,focusingonclarityandaccessibility.Themessage
should not exceed 700 characters and must be well-structured for readability
9
Conclude the message with an engaging question related to the discussed topic, encouraging
the user to respond and maintain dialogue ﬂow
130
123

---

<!-- Page 16 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Fig. 6 Agent interaction diagram with governance layer. Aurora (context monitor) and Eduarda (topic
analyzer) drive proactive messaging. The Governance Layer reviews MarIA’s output to ensure safe and
personalized delivery to the patient
more. When the scheduled time arrives, Aurora generates a personalized conversation
trigger, which includes the user’s name, reference to the time elapsed since the last
interaction, and—when appropriate—a contextual reference to the previously detected
topic. Aurora ensures that messages maintain an empathetic, natural, and engaging
tone, helping to rebuild dialogue ﬂow and sustain patient engagement over time.
This proactive scheduling mechanism, driven by Aurora and Eduarda’s interaction,
is a core innovation of MarIA’s multi-agent architecture, enabling timely, personalized,
and clinically relevant conversational outreach.
131
123

---

<!-- Page 17 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Table 5 Aurora’s prompt instructions
1
Monitor the interaction history and the topic recommendations provided by Eduarda. For each
topic, check whether the score P of the user is greater than 0.55. If yes, create a scheduling
calendar, that deﬁnes when a new conversation should be initiated with the user
2
Prioritize topics based on their relevance level. The more relevant a topic is (e.g., “High
Relevance”), the shorter the waiting time before initiating the next contact (typically between
1 day and 1 week)
3
At the scheduled time, compose a personalized conversation trigger that includes: (i) a warm
greeting mentioning the user’s {ﬁrst name} and {last name}; (ii) a reference to the time elapsed
since the user’s last interaction (T); (iii) a brief empathetic statement expressing interest or
concern
4
Optionally, include a speciﬁc reference to the previously identiﬁed topic if appropriate (e.g.,
“Last time, you mentioned feeling tired...”)
5
Formulate a simple, natural, and engaging question that invites the user to continue the con-versation (e.g., “How have you been feeling these days?” or “Have things improved since we
last spoke?”)
6
Maintain an empathetic, friendly, and supportive tone. Write in clear and accessible language
appropriate for the user’s literacy level
3.3.1 On How Eduarda Determines Topic Relevance
The assignment of relevance levels (high, medium, low) by the Eduarda agent is based
on a rule-based heuristic model that leverages outputs from an LLM. Eduarda scans
user-authoredmessagesforsemanticallysigniﬁcantcontent—suchassymptoms,emo-tional states, lifestyle habits, or health-related concerns. The LLM identiﬁes these
topics, and rules are then applied to assign a relevance score. For example:
Mentions of ongoing symptoms or newly emerging health conditions are marked
as High relevance. Emotional or behavioral content that may inﬂuence adherence is
marked as Medium. General remarks or off-topic messages are tagged as Low.
This relevance score is used not in isolation, but as input for the scheduling strategy
handled by the Aurora agent, which determines the timing of future interactions.
3.3.2 On How Aurora Schedules Re-engagement
The decision of when to reinitiate a conversation is based on a custom heuristic model.
This model estimates the likelihood of future engagement based on a set of behavioral
metrics observed during previous interactions. Speciﬁcally, a weighted score P is
calculated as follows:
P = δv1 + εv2 + ζv3 + αv4 + βv5 + γ v6
where
• v1: User’s overall response rate
• v2: Proportion of responses following emotionally positive or negative contexts
• v3: Response rate by day of the week
• v4: Inverse participation rate across experimental weeks (to detect drop-off)
132
123

---

<!-- Page 18 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
• v5: Days since the user’s last response (normalized, max 7 days)
• v6: Days since MarIA last initiated a message (normalized, max 10 days)
If the ﬁnal score P meets or exceeds a deﬁned threshold, a new message is triggered.
The relevance score provided by Eduarda helps prioritize re-engagement windows:
High-relevance topics are addressed more quickly (e.g., within 1–2 days), while low-relevance topics may be deferred for up to a week.
We ﬁne-tuned the model’s weights to prioritize variables most indicative of user
disengagement, assigning values of 0.3, 0.05, 0.10, 0.15, 0.3, and 0.1 to the parameters
δ, ε, ζ, α, β, γ , respectively. This conﬁguration places greater emphasis on the time
elapsed since the last interaction and the user’s overall response rate. The decision
threshold for the engagement score P was set at 0.55.
3.4 Empirical Experimentation
The use of MarIA by the beneﬁciaries of the health prevention program was authorized
by the ethics committee of the University of Fortaleza in conjunction with the Health
Plan Company, under CAAE number 73913723.5.0000.5052. The prevention program
serves approximately 25,000 users, with a gender distribution of approximately 53%
women and 47% men. The average age of these users is 56.7 years, with a standard
deviation of 13.2. These statistics were used as selection criteria to recruit partici-pants for the experiment. For the proportion of gender, the conﬁdence interval 95%
is (0.45, 0.78), which includes the population proportion of 0.55, suggesting that the
sample proportion (62%) is not signiﬁcantly different from the population proportion.
Regarding age, the conﬁdence interval for the mean is (52.46, 61.53), indicating that
the sample mean (54 years) does not differ signiﬁcantly from the population mean.
The recruitment of participants began in November 2023. Sixty-four (64) bene-ﬁciaries, who were part of a T2 diabetes mellitus prevention program, were invited
to participate. Participants were recruited through the service center that serves the
highest number of users, ensuring that the sample was representative and consistent
with the overall population served by the program. Of the invited users, 35 (22 women
and 13 men with an average age of 54 years) agreed to participate and completed the
experiment, which took place from November 24, 2023, to February 22, 2024.
The participants signed the consent form in person at the health facility, and this
document included information about the use of an API to access an OpenAI enterprise
account, which ensures that OpenAI would not use user data for training purposes, in
compliance with OpenAI’s Data Protection Policy. To ensure the privacy of user data,
all patient information was anonymized. Internally, patients were referred by numbers,
and MarIA interacted using only the patient’s ﬁrst name, avoiding any information
that could directly identify individuals. The link between the Health Plan identiﬁcation
number and the actual patient information was maintained exclusively by the Health
Plan Company’s staff, and MarIA had no access to these details.
The use of a 35 participant sample in our study is in line with established norms
in behavioral and human-computer interaction (HCI) research, where small, well-controlled sample sizes are often sufﬁcient to uncover meaningful insights [39–41].
In particular, Nielsen and Landauer [38] argued that as few as ﬁve participants can
133
123

---

<!-- Page 19 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
reveal the majority of usability issues, provided that certain precautions are taken. In
our study, we took such precautions by limiting variability within the sample (select-ing only users with type 2 diabetes), designing a low-complexity interface (natural
language), and pre-selecting users to ensure they represent the broader population.
These measures reduced confounding variables and maximized the reliability of our
ﬁndings within the given sample size.
In the context of conversational agents, studies such as those of [42] and [43] have
successfully used samples of similar size to assess the impact of personalization and
interaction on user experience. Our study builds on this foundation, with speciﬁc
attention to user safety and the innovative use of a personal assistant based on a large
language model in healthcare. Therefore, a key focus of our research was ensuring the
safety of all interactions, given the autonomy that MarIA demonstrates in generating
recommendations tailored to individual users. This autonomy, while promising for
personalization, also posed challenges in guaranteeing the accuracy and safety of
all recommendations. To address this, we, the research team and the Health Plan
Company staff, implemented a rigorous process of daily, near real-time monitoring of
each interaction to verify its safety and appropriateness. This intensive oversight was
essential to protect users, but also placed practical limits on sample size. Managing
a signiﬁcantly larger sample under such stringent monitoring conditions would have
been impractical.
4 Analyses and Classiﬁcation of the Interactions
Conversations between the user and MarIA are conducted in Brazilian Portuguese and
are informal in nature. From analyzing 2206 interactions with MarIA conducted by
35 active users, critical insights about user needs and chatbot responses were gained.
The dataset included 711 user messages and 1495 MarIA responses, all of which
were labeled for content analysis. The labels highlighted key topics such as treatment,
habits, emotional states, health goals, and other nonmedical feedback.
The analysis revealed that the users predominantly sought information and guid-ance on treatment (47.9%) and shared information on personal habits (19.6%), while
emotional states (14.4%), goals (2.8%), and miscellaneous topics (15.1%) accounted
for the remainder. The prevalence of treatment-related messages underscores the focus
of users on managing their health, with MarIA providing tailored responses, such as
advice on glucose monitoring and dietary adjustments.
The nature of the interactions between users and MarIA generally did not involve
the disclosure of sensitive personal information. For example, a user might say “My
son is ill” without providing identifying details about the individual. While this helps
reduce risks, an additional layer of safety is desired to further prevent eventual data
leakage, as we will discuss in the concluding remarks.
Importantly, all message transcripts were reviewed by domain experts to assess
potential risks. No hallucinations—i.e., false or fabricated information—were identi-ﬁed in MarIA’s responses. This outcome highlights the effectiveness of the system’s
prompt engineering, which constrained responses to stay within safe and informative
boundaries. MarIA’s behavior was shaped by a multi-agent architecture and carefully
134
123

---

<!-- Page 20 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
designed prompts that limited unsupported claims and prohibited actions like diag-nosis or medication prescription. This approach directly addresses one of the key
concerns in LLM-based systems: the risk of misleading or unsafe information.
That said, a notable challenge remains in ensuring the appropriateness of generic
advice. While recommendations like “increase physical activity” are safe for most
users, they may not be suitable for patients with speciﬁc restrictions—such as mobil-ity issues or comorbidities. This reinforces the importance of context-awareness and
personalization, as even harmless suggestions may have unintended consequences
without an accurate understanding of the user’s full health background. As such,
while LLM-based assistants offer signiﬁcant advantages—scalability, adaptability,
and natural conversation—they must be deployed with strong guardrails and continu-ous monitoring to minimize safety risks.
MarIA’s responses aligned well with user concerns, addressing treatment (22.7%),
diseases (17.4%), habits (9.4%), user-deﬁned goals (4.3%), and other themes (46.0%).
Through the integration of patient-speciﬁc data and ongoing conversational context,
MarIA delivered responses that were not only informative but also empathetic and
relevant to the users’ needs.
In total, 236 interactions were analyzed: 149 initiated by Aurora (63%) and 87
by Eduarda (37%). Aurora proved particularly effective in eliciting emotionally rich
responses. Among the replies, 59 addressed emotional states, 13 discussed symptoms,
and 12 referred to lifestyle habits. Aurora also generated 29 very active responses
(long, spontaneous messages with relevant personal details) and 28 very passive
responses (brief acknowledgments like “ok” or “thanks”). This suggests that while
re-engagement due to absence may occasionally prompt minimal replies, it is also the
most powerful trigger for deeper, more meaningful disclosures—often including long
audio messages and emotional venting.
Eduarda, which triggers weekly personalized educational campaigns, prompted
more varied but balanced content. Out of 87 activations, 23 responses addressed habits
or routines, 7 mentioned emotional aspects, and 4 discussed symptoms. Eduarda gen-erated 19 very active, 28 active (complete but concise), and 20 very passive replies.
Its interventions contributed signiﬁcantly to the reinforcement of health behaviors and
contextual guidance, producing a stable level of engagement across response types.
In proportional terms, Aurora excelled in eliciting emotional expression and spon-taneous reporting, while Eduarda was more balanced and behaviorally oriented.
Qualitative differences between “Instructive” and “Chatty” versions are basically
the following. Of the 87 user responses analyzed for this comparison, 29 were
responses to instructive campaigns, and 58 were responses to personalized chatty
campaigns.
Personalized campaigns resulted in more very active responses (13 vs. 7), character-ized by rich patient-reported outcomes—such as detailed accounts of health behaviors
(e.g., “I’ve been walking every day but still forget to take my medication”)—and
spontaneous mentions of emotions, routines, and health goals. These messages often
included clinically relevant content such as exercise habits, diet, glucose levels, and
blood pressure.
While chatty campaigns also had a higher number of very passive responses (12 vs.
9), this is explained by their higher interaction volume. When considering proportions,
135
123

---

<!-- Page 21 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Instructive campaigns had a larger share of passive replies (31%) compared to chatty
and personalized campaigns (21%), indicating a tendency toward more superﬁcial
interactions in the non-personalized condition.
Additionally, chatty interactions more frequently led to message chains—users con-tinuing the conversation beyond a single exchange—suggesting deeper engagement
and stronger relational bonding with MarIA.
We believe that the conclusions drawn and the use scenarios identiﬁed in this study
aregenerallygeneralizableacrossdifferentlanguages,providedthatadequateattention
is given to the speciﬁc cultural and contextual differences of each target audience.
The fundamental principles underlying the interactions, such as the personalization
of responses, user engagement strategies, and health-focused recommendations, are
universally applicable, making the insights from this research valuable for similar
implementations in other linguistic and cultural contexts.
5 Results
This analysis allowed us to evaluate interactions from the perspectives that drove
prompt engineering: identity, personalization, and interactivity.
5.1 Identity
The identity of MarIA, as deﬁned by her objectives, scope, and restrictions, is a critical
element in ensuring that the guidance it provides is safe and appropriate. Two health
expertsanalyzedadetailedreviewoftheinteractionsbetweenMarIAandheruserswho
attested that all the guidance provided was appropriate and safe. It was particularly
emphasized that MarIA consistently directs users to seek medical assistance when
necessary, reinforcing her essential role as a health assistant that does not replace
professional medical care.
The expert’s evaluation suggests that enhancements in personalization could lead to
greater accuracy and safety in responses, especially considering the speciﬁc medical
conditions of each user. Table 6 presents four observations made by health experts
about situations where MarIA interactions could potentially lead to negative effects
(although this was not exactly the case). Each row represents a speciﬁc case, detailing
the initial interaction followed by the concerns raised.
The analysis conducted by the experts revealed that, although MarIA’s guidance is
generally correct and grounded in good health practices, there is room for improvement
in the personalization and accuracy of the information provided. Recommendations
to improve these interactions, including the inclusion of clear warnings and the need
for medical consultation, are vital to prevent misunderstandings and potential health
risks.
5.2 Interactivity
During the experiment, as mentioned in Section 3.2, two different personalities of
MarIA were developed and compared. We named these versions MarIA Instructive
and MarIA Chatty. The experiment began with MarIA Instructive, characterized by
136
123

---

<!-- Page 22 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Table 6 Health specialists’ warnings
Context
MarIA’s answers
Expert remarks
1
User advised to con-sume isotonic drinks
for excessive sweating
It’s great to see you’re staying in
control and hydrating well. Exces-sive sweating is challenging, but
hydration is crucial. Consider iso-tonic drinks to replenish electrolytes
lost
through
sweating,
and
wear
lightweight, breathable clothing to
reduce discomfort
MarIA does not have informa-tion on whether the patient is
restricted to isotonic drinks;
it should suggest consulting
a doctor or nutritionist before
changing the diet
2
User
instructed
to
drink
“plenty
of
water” for a doctor’s
appointment
Great to hear you have an appointment
scheduled. Requesting tests is key to
diagnosing your pain and beginning
the right treatment. Keep hydrated!
I hope your Saturday appointment is
productive and provides the care you
need
“Plenty of water” is vague and
can be dangerous if the patient
is undergoing dialysis, as they
cannot drink water in excess
3
User asks about sweet-sop or custard apples
consumption by dia-betics
Good afternoon! Yes, diabetics can eat
custard apples. It’s rich in ﬁber and
nutrients, suitable for a diabetic’s bal-anced diet. However, it’s important
to monitor blood glucose levels and
maintain a balanced diet
The answer is correct, how-ever, as this fruit has a high
glycemic index, the patient
should be advised to consume
it in moderation
4
Users were informed
about
a
breakfast
including
papaya,
boiled egg and 2 slices
of bread
“Excellent! Papaya is an excellent
option for breakfast, as it is a fruit rich
in nutrients and ﬁber. The boiled egg
is also a great source of protein, and
the two slices of bread complement
the meal well. Remember to maintain
adequate hydration and enjoy your
breakfast!”
In thiscase,Maria informsthat
2 slices of bread is a good addi-tion to the meal, but this was an
inappropriate attitude. White
bread should be avoided by
those with T2 diabetes, espe-cially in two units!
quick and objective responses, focused directly on users’ queries. This style could
prevent the expansion of the dialogue beyond direct responses, potentially weakening
the interaction with users.
Recognizing the need for greater engagement, we opted for a transition to MarIA
Chatty. This new version, while still using concise responses, is designed to be more
interactive, frequently incorporating questions that stimulate the continuation of the
dialogue. This method not only facilitates a more extensive sequence of questions and
answers, but may also promote deeper engagement from users.
All users were switched to the chatty version of MarIA simultaneously, as illustrated
inFig.7.Duringtheinitial15days,usersinteractedexclusivelywiththeinstructivever-sion of MarIA. However, once we observed that the level of engagement had plateaued,
we promptly transitioned all participants to the more conversational and personalized
version of the assistant. It is important to note that, despite the full transition, some
non-personalized messages were still intermittently delivered throughout the 90-day
period. This was done deliberately to allow for comparative analysis between per-sonalized and non-personalized interactions. By maintaining this controlled variation
within the study, we were able to collect valuable data on the impact of personalization
137
123

---

<!-- Page 23 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Fig. 7 User engagement is depicted by the linear regression of cumulative interactions over time. Green rep-resents engagement with MarIA’s predominantly instructive version, while orange represents engagement
with the chatty MarIA
on user engagement and message quality. This hybrid messaging strategy enabled us
to isolate the effects of different dialogue styles while ensuring that all participants
had equal exposure to the updated conversational capabilities.
To assess the impact of MarIA’s different personalities during the experiment, we
analyzed the time series C(t), deﬁned by the following:
C(t) =
t
i=1 M(i)
N(t)
(1)
where N(t) represents the number of active users and M(t) is the number of messages
sent by a user per day at time t. Thus, C(t) quantiﬁes the cumulative interaction of
users with MarIA over time. In Fig.7, we observe the behavior of C(t) as a function
of time, highlighting the implementation period of MarIA Chatty. We identiﬁed two
distinct growth patterns and modeled C(t) using the equation:
C(t) = (a1 + E1t) · (1 −H(t −t0)) + (a2 + E2t) · H(t −t0)
(2)
Here, a1 and a2 are constants that adjust the baseline value of C(t) before and
after t0, respectively. H(t) is a Heaviside function. The constants E1 and E2, named
engagement rate, represent the slopes of the lines before and after t0, respectively, and
are measured in units of messages per user per day. Here, t0 represents the moment of
implementation of MarIA in a chatty style.
In the experiment, it was observed that MarIA Instructive had an engagement rate
of E1 = 0.10, while MarIA Chatty recorded an engagement rate of E2 = 0.22. This
increase in the engagement rate, approximately 120%, demonstrates the effectiveness
of MarIA Chatty in fostering greater interaction with users.
138
123

---

<!-- Page 24 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Furthermore, we observed signiﬁcant changes in the characteristics of user inter-actions with MarIA, depending on her personality. With MarIA Chatty, there was an
increase in the length of conversations initiated by users. This personality appears
to encourage users not only to interact more frequently, but also to elaborate their
messages in more detail. During the MarIA instructive experiment, the average length
of user messages was approximately 4.25 words per message. After the transition to
MarIA Chatty, this number increased signiﬁcantly to about 18.39 words per message.
This substantial increase in message length highlights how MarIA’s communicative
style can directly inﬂuence the depth and richness of user interactions. This result
underscores the relevance of virtual assistants’ communicative styles in enhancing
user engagement and interaction quality.
Interactivity was also encouraged in situations where conversations ceased. With
the help of Aurora, MarIA asks users about their absence. Aurora is programmed to
send messages to MarIA every T days to users who have not been active recently.
During our experiment, Aurora sent a total of 495 messages reminding MarIA about
users’ absences in tAT days, where tAT is the number of days observed between the
user’s last message and the message produced by Aurora, deﬁned as “Absence Time.”
Of the 495 messages sent, 141 were responded to, resulting in a conversion rate of
28.48%.
We observed that the conversion rate varies according to the interval of tAT . In Fig.8,
we calculated the conversion rate for each interval tAT . For tAT ≤6 days, where users
have been inactive for a few days, 239 messages were sent and 95 were responded
to, generating a conversion rate of 39.74%. This result suggests that reminding users
about their absence can signiﬁcantly increase the level of involvement in the system.
However, as the absence time of users increases, the conversion rate decreases. For
the period 6 < tAT ≤12 days, 97 messages were sent and 31 were responded to,
resulting in a conversion rate of 31.95%. The same trend is observed for the intervals
Fig. 8 Conversion rate of messages sent by Aurora as a function of absence time. This shows the conversion
rate values for different intervals
139
123

---

<!-- Page 25 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
12 < tAT ≤18 days and tAT > 18 days, where 52 and 107 messages were sent,
respectively. For these intervals, 9 and 6 messages were responded to, generating
conversion rates of 17.30% and 5.60%, respectively.
These results indicate that Aurora’s messages are more effective when users have
been absent for shorter periods. The decrease in conversion rate as the absence time
increases reinforces the importance of quick interventions to re-engage users.
Finally, it is important to point out that, in our study, increased message volume
and length were used as quantitative indicators of engagement, not as conclusive proof
of interaction quality. These metrics were analyzed in combination with qualitative
content analysis, expert review, and user feedback. For instance, Fig.7 shows a clear
change in interaction dynamics after the switch to the conversational version of MarIA,
aligned with improved message richness and user satisfaction scores.
Still, we recognize the importance of incorporating outcome-oriented and quali-tative engagement metrics in future work, including behavioral changes and clinical
measures (e.g., adherence rates, HbA1c levels), as mentioned in the Future Work
section.
5.3 Personalization
In the context of the health prevention program, MarIA played a vital role in engaging
users through self-care-focused messages. Communication strategies were divided
into two main types: general messages and personalized messages.
General messages were used to disseminate self-care concepts broadly, without
customization for individual user characteristics. During the experiment period, of a
total of 68 General messages sent, 20 were responded to, resulting in a conversion rate
of 29.41%. Furthermore, the mean response time recorded for these messages was
21.24min.
However, personalized messages, which took into account the historical data and
individual characteristics of the users, showed superior performance in terms of
engagement. Of the 131 personalized messages sent, 49 received responses, resulting
in a conversion rate of 37.04% (approximately increasing to 26%). In particular, these
messages also encouraged faster responses, with a mean response time of 17.38 min.
These indicators suggest that messages that resonate more directly with the expe-riences and needs of individual users promote more signiﬁcant engagement. This
phenomenon is illustrated in Fig.9, which compares the two types of messages in
terms of conversion rate and response time. These results emphasize the importance
of personalization in the communication of health programs. Personalization not only
improves the efﬁcacy of messages, but is also crucial for encouraging proactive self-care behavior among participants.
6 User Evaluation
The user experience analysis was performed following the guidelines suggested in
ISO/IEC 25010 [32] for user experience, based on user responses to a semi-structured
questionnaire.Thequestionnaireincluded11objectivequestionsratedonaLikertscale
140
123

---

<!-- Page 26 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Fig. 9 Conversion and response rates for different versions of campaigns sent by MarIA
from 1 to 5, with seven questions related to usability and four related to user experience,
as well as ﬁve open-ended questions, one on usability and four on user experience.
Subsequently, a correlation analysis was performed between the responses and the
corresponding user interactions with MarIA. This methodological approach allowed
researchers to link speciﬁc user feedback with interactive behaviors, shedding light
on how different aspects of MarIA’s design impacted user satisfaction, engagement,
and the overall utility of the assistant.
Among the 35 users who participated in the experiment, 16 responded to the
questionnaire (detailed in Table 7). Each measure of usability and user experience
(highlighted in bold in the rows) is associated with one or more questions (column 1).
The responses of the users are summarized in column 2 of the table.
It is important to note that only 16 of the 35 users responded to the questionnaires.
This lower response rate can be attributed to two main factors: the high turnover of
participants within both the healthcare plan and the prevention program, as well as the
notable resistance of users to engage through phone or SMS messages. Many users
showed a reluctance to participate in follow-up activities not conducted in person,
which reﬂects a general hesitancy toward remote interaction.
This correlation analysis is crucial as it not only measures direct user feedback
through structured and unstructured questions but also aligns this feedback with actual
user interaction data, providing a more comprehensive understanding of the assistant’s
performance. The ﬁndings of this analysis could guide future improvements in MarIA’s
design and functionality, ensuring that it better meets user needs and enhances their
interaction experience.
Most of the users found MarIA easy to use, which is a strong indicator of the user-friendly design of the virtual assistant. The fact that all users reported satisfactory
experiences and a willingness to continue using MarIA frequently suggests that the
tool is meeting its primary objectives of engagement and user satisfaction. However,
the single user’s lack of trust in AI-based solutions highlights a common challenge
in technology adoption, underscoring the need for transparency and user education
about how AI works and its beneﬁts.
141
123

---

<!-- Page 27 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Table 7 User evaluation
Questions - (o) open question
Answers
Usability metric: adequate recognition
Is MarIA too complex when interacting?
Six (6) strongly agreed that MarIA is very com-plex, while ten (10) disagreed.
Usability metric: learning
Will people learn how to use MarIA quickly?
Six (6) believe so, though they personally had no
difﬁculties
Did I need to learn new things to use MarIA?
Three (3) completely agreed that they needed to
learn new things; while thirteen (13) strongly dis-agreed
Did I have trouble getting what I needed?
Two (2) completely agreed; while fourteen (14)
totally disagreed, showing that they had no difﬁ-culty getting what they needed.
Usability metric: operability
Is MarIA easy to use?
Everyone found MarIA easy to use
Is MarIA always very quick to respond?
All but one (1) said she was fast
Need help using MarIA?
Two (2) participants completely agreed, while
fourteen (14) completely disagreed.
Usability metric: user interface aesthetics
(o) Did you realize that MarIA was not real but
an AI? Justify
Three (3) said they did not realize she was AI
User experience metric: safety
(o) Did you feel any risk in interacting with
MarIA?
None felt at risk, demonstrating a feeling of secu-rity when using the system.
User experience metric: trust
Do you trust MarIA?
Only one (1) totally disagreed
Does MarIA have inconsistencies?
Three (3) participants completely agreed; one nei-ther agreed nor disagreed; and the rest found it
consistent
User experience metric: emotion
Would you use MarIA frequently?
Only one said that he would not like to use
(o) Any unpleasant situation happened during the
interaction?
Only one said it was unpleasant to talk to AI
(o)How could the experience with MarIA be
improved?
Out of the eight respondents, one participant
would like a monthly call from a real nurse and
another asked for talks ”more like we do”
(o) Would you like to continue interacting with
MarIA?
Only one would not like to use it anymore
Was the experience of interacting with MarIA?
Everyone found the experience pleasant and
expressed satisfaction, except for one participant
who disliked using AI.
142
123

---

<!-- Page 28 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
The divergence in user responses regarding MarIA’s content complexity is intrigu-ing. Although the tool was not found to be overly complex overall, the fact that six
users felt that MarIA’s responses were too complex suggests that there might be a
mismatch between the users’ expectations or understanding levels and the assistant’s
output. This could be due to several factors, such as the choice of vocabulary, the
structure of the information presented, or the depth of content, which might not align
well with all users’ preferences.
Regarding the complexity perceived by some users, the observation that their inter-actions typically involved longer dialogue sequences than average could suggest that
these users had more complex queries or required more detailed explanations, which
might have led to their perception of MarIA as being complex. This scenario indicates
a delicate balance that needs to be struck between providing enough information to
be helpful and keeping the interactions concise and to the point.
The feedback that two users needed help using MarIA but did not provide sugges-tions for improvement suggests a gap in understanding how to interact with or extract
value from the assistant. This could be addressed in future iterations through improved
onboarding processes, clearer instructions, and perhaps more intuitive user interfaces
that can help reduce perceived complexity and enhance usability.
We sought evidence to determine why three (3) users found MarIA to be incon-sistent. We reviewed the conversations of all participants in the experiment and their
reactions to the assistance received. No explicit opinion was found that MarIA is
inconsistent. However, it was precisely these users who, in interacting with MarIA,
encountered unfulﬁlled promises made by the assistant. Some examples of unmet
promises with the respective user reaction messages are as follows:
1. MarIA promised to develop a personalized exercise plan, but failed to do so. The
user responded with satisfaction but requested that she fulﬁll what she promised:
“Thank you!!! Please help me then...”
2. When a user expressed, “I would really like you to send recipes, please,” MarIA
indicatedthatshewouldprepareapersonalizeddietaryplan;however,thepromised
recipes were not delivered.
It should be noted that none of the inconsistencies described above had implications
for patient safety. That is, no guidelines were provided for users with health, dietary,
or other restrictions. For example, some diabetics may have some degree of renal
insufﬁciency or heart disease, which could interfere with their diet, physical activity,
etc. Furthermore, there was no identiﬁcation of symptoms reported by users that could
trigger a worsening of the user’s health situation. For example, risks of the patient
being amputated or having a cardiovascular problem were carefully monitored in
conversations. In the face of minimal evidence of such situations, the research team
communicated with the healthcare provider, who would contact the user, as will be
discussed later in Section 7.
Finally, we emphasize an interesting ﬁnding regarding MarIA’s identity that ﬁts
into the discussion between reality and virtuality. Some survey questions aimed to
analyze the effect of the assistant’s speech ﬂuency and the emotions it provoked. The
questions intended to analyze this point were as follows: Did you realize that MarIA
was not a real person but an artiﬁcial intelligence? Only three (3) said they did not
143
123

---

<!-- Page 29 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
notice and commented on how they feel about this. The responses given by those who
knew it was AI were as follows: “very well”; “very quick and aware responses”; “In
all conversations, it seemed like I was talking to a real person. The experience was
very good”; “Calm and conﬁdent”; “Very calm, considering the prompt response.”
The response given by the two users who did not know it was AI was as follows:
“It is like I was talking to a human”; the other did not comment. We noticed in the
responses the human factors of empathy and trust among the involved parties. Only
one user does not want to use MarIA, who feels “terrible” interacting with a robot,
still justifying not accepting AI as a solution to maintain a relationship of trust. The
behavior of users facing new technology is to seek an understanding of the beneﬁts
the system will bring them and then build a favorable or unfavorable attitude towards
the experience of using the system. There are always users who are late adopters of a
technology, but there are those who will never accept it.
7 Discussion
7.1 Data Acquisition
During interactions with MarIA, users share information about their eating habits,
physical activities, personal health goals, symptoms of illness, and upcoming appoint-ments with doctors. Using this information, the assistant can offer more accurate
recommendations tailored to each user’s context, as well as monitor progress and
adapt support strategies as needed.
Through data collected in interactions with users, MarIA is able to build a detailed
proﬁle of each individual, which allows constant improvement in health recommen-dations and interaction engagement methods, to strengthen the relationship between
the user and the virtual assistant.
The dialogue between the patient Conceiçao (ﬁctitious name) and MarIA, shown in
Fig.10, demonstrates how crucial information can be used to offer personalized advice
and support. After Conceiçao’s 6-day absence, MarIA sends a message inquiring about
the lack of communication. Upon receiving a response, MarIA shows understanding
and empathy, recognizing that concern for her sick son is the reason for this absence.
The initial mention of the sick son serves as a starting point for MarIA to gather
data about the family’s situation. This information allows the assistant to understand
the emotional and psychological context in which Conceição is operating, which is
essential for effective and empathetic communication. As the dialogue progresses,
Conceiçao mentions experiencing back pain. In response, MarIA offers home treat-ment tips andemphasizes theimportanceof seekingmedical help. Additionally, MarIA
expresses her readiness to continue providing support, reinforcing her commitment to
assisting the user with her health needs.
This brief exchange highlights MarIA’s ability to capture details about the patient’s
emotional and physical state, which can be leveraged to enhance engagement in future
conversations.
144
123

---

<!-- Page 30 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Fig. 10 MarIA captures essential data about the user’s emotional and physical well-being, allowing per-sonalized support targeted to the speciﬁc needs reported by the user
7.2 Anticipating Critical Situations
Figure11 shows an interaction starting with the user’s concern about what “HI” means.
Faced with an initially unclear question, MarIA explores possible interpretations and
requests additional details to provide accurate responses. Once the patient clariﬁes
that “HI” refers to a reading on the glucose monitor, MarIA immediately identiﬁes
the high-risk scenario. She explains that “HI” indicates a “High” glucose level, sig-nifying that the values are above the range the device can measure. This information
is crucial because very high glucose levels require immediate medical attention to
prevent serious complications such as diabetic ketoacidosis (DKA) or hyperglycemic
hyperosmolar state (HHS).
MarIA goes beyond simply explaining the term to the user; she also instructs her to
seek immediate medical attention. This episode showcases MarIA’s effectiveness in
requesting clariﬁcation when a question is vague and in anticipating potential health
risks, prompting proactive, preventive, or emergency actions. Such nuanced interac-tions are impossible to achieve with traditional chatbots. Following this exchange, the
research team advised the health program’s team to directly contact the user, a step
that was quickly taken.
7.3 Lack of the Ability to Perform Tasks
The interaction ﬂuency exhibited by MarIA makes her appear real, as humans, pro-viding well-crafted responses, demonstrating feelings such as empathy, and making
145
123

---

<!-- Page 31 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Fig. 11 Interaction involving identiﬁcation and guidance in a risk situation by MarIA, highlighting its
ability to recognize and act proactively in the face of conditions that require immediate medical attention
logical inferences. This realism, however, may lead her into a phenomenon known as
the “uncanny valley” [33]. This term has been used to describe users’ experiences of
frustration when they realize that conversational agents are not human, often in sim-plistic situations, leading to feelings of discomfort, eeriness, demotivation, and even
repulsion. Such experiences can result in low engagement in dialogues with these
users.
Conversational LLM assistants may encounter the “uncanny valley” problem in
part due to their inability to utilize world knowledge to understand their objectives
and effectively perform speciﬁc tasks [34]. This limitation became evident during user
interactions with MarIA, as several users requested functionalities such as scheduling
appointments with doctors or setting reminders, tasks that MarIA could not perform.
This gap in MarIA’s capabilities led to unsatisfactory user experiences, ultimately
impacting the quality of interactions and highlighting a signiﬁcant area for improve-ment.
7.4 Sustainability of Engagement in Long Term
The sustainability of participation and the evaluation of long-term impacts are crucial
in future research. The actual experiment has already provided initial evidence that the
way users interact with MarIA varies depending on the duration of their experience
with chronic diseases, as noted by [44]. Users who have recently been diagnosed tend
to interact more by seeking information about food, habits, and the disease itself,
reﬂecting their need to understand and adapt to their new reality. However, users with
146
123

---

<!-- Page 32 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
a longer history of disease management show less interest in general information and
more focus on services that simplify their lives, such as reminders of medication,
appointment scheduling, or personalized guidance for ongoing treatment.
This differentiation in user needs highlights the potential for MarIA to adapt its
functionality over time, based on user preferences and disease progression. Devel-oping the ability to recognize and respond to what interests each user the most is a
promising research direction. Personalization algorithms informed by evidence from
similar health technologies could help MarIA evolve dynamically to maintain engage-ment by addressing users’ evolving priorities.
Another important aspect to improve is the ability of MarIA to initiate engaging and
useful conversations with the user. In the experiment, this happened via personalized
educational campaigns, but this has shown limitations, because these campaigns elude
general concepts and, with time, are less and less appealing. MarIA must have the
ability to identify the day-to-day routine of the user and initiate conversations based
on that particular context.
Finally, it is important to note that to monitor and evaluate long-term behavior
change, measures such as sustained adherence to treatment plans, such as reduction
of absences in scheduled consultations, improvements in health metrics (e.g., stable
glucose levels), and user feedback on quality of life will be essential.
8 Future Work
Building on the ﬁndings and reviewer feedback, several directions are proposed to
enhance MarIA’s effectiveness, safety, and scalability in future studies:
1. Enhanced context tracking and dynamic proﬁling: To improve MarIA’s adaptabil-ity to users’ evolving health needs, a new proactive agent might be implemented
to dynamically update patient records based on information extracted from con-versations. This agent might structure a time-series dataset for relevant variables
(e.g., glucose levels, mood changes, lifestyle reports), enabling trend monitoring
and personalized, context-aware interventions. Techniques such as dynamic proﬁl-ing and the use of anonymized datasets can be explored to balance personalization
with privacy protection.
2. Privacy and data governance: To prevent inadvertent user disclosure of sensitive
information, a privacy-governance layer must be designed. This layer will auto-matically detect and mitigate potential data leaks, ensuring compliance with data
protection regulations and reinforcing user trust in the system.
3. Interaction style ﬂexibility and personalization depth: Future iterations will aim to
reﬁne MarIA’s interaction styles by automating personalization based on user liter-acy levels, preferences, and prior interactions. As incomplete proﬁle data may limit
the depth of personalization, new onboarding methods and in-dialogue detection
strategies could be developed to infer missing information such as socioeconomic
status, education level, and digital literacy.
4. Integration with health systems and real-time data: Although integration with wear-able devices and smart sensors holds great promise, the population served by the
147
123

---

<!-- Page 33 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
current study—primarily low-income individuals in the Brazilian health context—
generally lacks access to such technologies. As such, future work will prioritize
feasible integration with electronic health records (EHRs) and mobile-based data
entry, while continuing to explore scalable pathways for including real-time data
sources as infrastructure improves.
5. Long-term impact, clinical outcomes, and architecture justiﬁcation: While the ini-tial study yielded strong short-term engagement and safety outcomes, it remains
critical to evaluate whether these effects persist over time and translate into measur-able clinical improvements. A 9-month follow-up study involving over 400 users
has been launched to investigate MarIA’s impact on diabetes care management at
scale. This study aims to track not only sustained engagement but also objective
clinical metrics, such as HbA1c levels, medication adherence, and missed appoint-ments.
Importantly, this expanded study should also examine how the unique elements of
MarIA’s multi-agent architecture contribute to these outcomes. The architecture—
designed around specialized agents such as Aurora (engagement monitoring),
Eduarda (content relevance), and MarIA (dialogue management)—enables proac-tive, context-aware communication. By triggering interactions based on trends
in user behavior and health context, the system can deliver timely and targeted
interventions. Future work is expected to connect these architectural mechanisms
directly to health behavior changes, helping to clarify how agent-based orchestra-tion supports effective chronic disease self-management.
6. FeedbackandUserAgency:Usersatisfactionanderrorcorrectionmustbeenhanced
byincorporatingreal-timefeedbackmechanisms.Oneofthepossiblestrategiesisto
allow users to rate message usefulness and adjust notiﬁcation preferences, helping
the assistant respond more appropriately and maintain engagement.
7. Multilingual and inclusive deployment: To assess generalizability, MarIA might
be adapted for deployment in other languages and cultural settings, including rural
and underserved communities. This extension should allow for evaluation of the
assistant’s adaptability and impact across diverse health systems and populations,
reinforcing its potential for equitable digital health support.
9 Conclusion
The experience with MarIA highlights the potential of LLM Conversational Assistants
in healthcare, especially in fostering user engagement around self-care. No signiﬁcant
failures were found in the MarIA provided health guidance, but suggestions could be
more precise if they account for the patient’s additional health conditions. The applied
multi-agent architecture and effective prompt engineering played a key role, allowing
for a personalized, engaging, and informative dialogue experience, but it is crucial
to balance technological innovation with ensuring safe, effective, and ethically sound
interactions [35, 36].
Prompt engineering in MarIA yielded several positive results: (i) MarIA demon-strated strong conversational ﬂuency, avoiding user frustration or misunderstandings;
(ii) no interactions posed major risks, as MarIA adhered to ethical boundaries like
148
123

---

<!-- Page 34 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
avoiding medical prescriptions; and (iii) personalization led to more motivating and
persistent user interactions. However, the effectiveness of MarIA is partly dependent
on the completeness of the user proﬁle data: limitations such as missing literacy level
information hindered appropriate interaction strategies [37]. In general, the inclusion
of more robust proﬁle information, such as demographic details (e.g., age, education,
and socioeconomic status), medical history, and engagement metrics (e.g., frequency
of interactions and responsiveness), could provide a deeper understanding of user
behavior and needs.
To mitigate inaccuracies or unsuitable recommendations, we propose implementing
a governance layer designed to monitor and evaluate the content of MarIA’s responses.
One promising solution is the development of an LLM-Judge agent, which would serve
as a supervision mechanism. This agent would review MarIA’s recommendations in
real time, ensuring they align with established medical guidelines, user context, and
safety protocols. By integrating such an agent, the system could ﬂag or adjust poten-tially inappropriate responses, thus improving accuracy and suitability for individual
users.
The risk of unmet expectations and eventual disillusionment, usual in any kind
of chatbot-based support system, underscores the need for long-term evaluation (at
least 6 months). Digital health tools, such as MarIA, often experience high engagement
initially, but use tends to decline over time as novelty diminishes. Our study shows that
LLM-based conversational assistants, with the features we implemented, can promote
strong dialogue engagement through personalization, which is continuously reﬁned
through data collection. This enables MarIA to develop a deeper understanding of
each user, leading to more personalized and consistent assistance over time.
While the sample size of 35 participants in this study may appear modest, it is
in fact larger than that reported in most related LLM-based health assistant studies,
where evaluations typically rely on small, short-term user samples or simulated sce-narios. Given the novelty of deploying a proactive, multi-agent LLM-based assistant
like MarIA in a real-world healthcare setting, it was necessary to begin with a smaller
cohort to carefully evaluate safety risks and ﬁne-tune key system features, including
personalization strategies and proactive dialogue triggers. The positive safety out-comes and high engagement levels observed in this initial deployment have provided
the conﬁdence and ethical justiﬁcation to scale up. As a direct result, we are now
planning to start a nine-month follow-up study involving over 400 patients, which
will allow us to further validate and expand on these ﬁndings. This larger-scale study
aims to reinforce both the safety and effectiveness of the system while generating new
insights into performance across a more diverse and representative population.
Supplementary Information
The online version contains supplementary material available at https://doi.
org/10.1007/s41666-025-00217-5.
Author Contributions VF and ESF conceived the agents and the experiment and wrote the article. VF, ESF,
JA, and RF analyzed the data. JA, RF, VS, NM, LV, CC, and MS designed and implemented the agents. VF,
ESF, JT, JO, and ABF evaluated the results.
Funding This work was supported in part by CNPq, CAPES, FAPESP (2020/09706-7 CEREIA), Hapvida,
FEQ, and FUNCAP.
149
123

---

<!-- Page 35 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
Data Availability Anonymized Data will be provided within the supplementary information for publication
Declarations
Conﬂict of Interest The authors declare no competing interests.
OpenAccess ThisarticleislicensedunderaCreativeCommonsAttribution-NonCommercial-NoDerivatives
4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction
in any medium or format, as long as you give appropriate credit to the original author(s) and the source,
provide a link to the Creative Commons licence, and indicate if you modiﬁed the licensed material. You do
not have permission under this licence to share adapted material derived from this article or parts of it. The
images or other third party material in this article are included in the article’s Creative Commons licence,
unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative
Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted
use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence,
visit http://creativecommons.org/licenses/by-nc-nd/4.0/.
References
1. Sharma D, Kaushal S, Kumar H, Gainder S (2022) Chatbots in healthcare: challenges, technologies
and applications. In: Proceedings on AIST, Delhi, India, pp 1–6. https://doi.org/10.1109/AIST55798.
2022.10065328
2. Barnett K, Mercer SW, Norbury M, Watt G, Wyke S, Guthrie B (2012) Epidemiology of multimorbidity
and implications for health care, research, and medical education: a cross-sectional study. In: Lancet
380(9836): 37–43. https://doi.org/10.1016/S0140-6736(12)60240-2. https://www.sciencedirect.com/
science/article/pii/S0140673612602402
3. Firth J, Gangwisch JE, Borisini A, Wootton RE, Mayer EA (2020) Food and mood: how do diet
and nutrition affect mental wellbeing? Br Med J 29;369:m2382. https://doi.org/10.1136/bmj.m2382.
https://pubmed.ncbi.nlm.nih.gov/32601102/
4. Ramesh A, Dhariwal P, Nichol A, Chu C, Chen M (2022). Hierarchical text-conditional image gener-ation with CLIP latents. https://doi.org/10.48550/arXiv.2204.06125
5. Goh E, Bunning B, Khoong E, Gallo R, Milstein A, Centola D, Chen JH (2023) ChatGPT inﬂuence
on medical decision-making, bias, and equity: a randomized study of clinicians evaluating clinical
vignettes. medRxivhttps://doi.org/10.1101/2023.11.24.23298844
6. Heisler M, Resnicow K (2008) Helping patients make and sustain healthy changes: a brief introduction
to motivational interviewing in clinical diabetes care. Clinical Diabetes 26(4):161–165. https://doi.org/
10.2337/diaclin.26.4.161
7. Bodenheimer T, Davis C, Holman H (2007) Helping patients adopt healthier behaviors. Clinical Dia-betes 25(2):66–70. https://doi.org/10.2337/diaclin.25.2.66
8. Svetlana N, Callaioli S, Baez M (2018) Smart conversational agents for reminiscence. In: Proceedings
on SE4COG, New York, NY, USA, pp 52–57. https://doi.org/10.1145/3195555.3195567
9. Balsa J, Félix I, Cláudio AP, Carmo MB, Silva ICE, Guerreiro A, Guedes M, Henriques A, Guerreiro
MP (2020) Usability of an intelligent virtual assistant for promoting behavior change and self-care in
older people with type 2 diabetes. J Med Syst 44(7):130. https://doi.org/10.1007/s10916-020-01583-w
10. Martins A, Londral A, Nunes IL, Lapão LV (2024) Unlocking human-like conversations: scoping
review of automation techniques for personalized healthcare interventions using conversational agents.
Int J Med Inf 185:105385. ISSN 1386-5056. https://doi.org/10.1016/j.ijmedinf.2024.105385
11. Dzomba B, Bond K, Flite C (2023) Blowing chunks with ChatGPT. In: Proceeidngs on ICHI, IEEE,
Houston, TX, USA, pp 673–676. https://doi.org/10.1109/ICHI57859.2023.00117
12. Eysenbach G (2023) The role of ChatGPT, generative language models, and artiﬁcial intelligence in
medical education: a conversation with ChatGPT and a call for papers. J Med Ed 9:e46885. https://
doi.org/10.2196/46885. https://preprints.jmir.org/preprint/46885
150
123

---

<!-- Page 36 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
13. Cascella M, Montomoli J, Bellini V, Bignami E (2023) Evaluating the feasibility of ChatGPT in
healthcare: an analysis of multiple clinical and research scenarios. J Med Syst 47(1):1–5. https://doi.
org/10.1007/s10916-023-01925-4. PMID: 36869927; PMC9985086
14. Sweeney C, Potts C, Ennis E, Bond R, Mulvenna MD, O’neill S, Malcolm M, Kuosmanen L, Kostenius
C, Vakaloudis A, Mcconvey G, Turkington R, Hanna D, Nieminen H, Vartiainen AK, Robertson A,
Mctear MF, (2021) Can chatbots help support a person’s mental health? Perceptions and views from
mental healthcare professionals and experts. ACM Trans Comput Healthcare 2(3):25. https://doi.org/
10.1145/3453175
15. Shahsavar Y, Choudhury A (2023) User intentions to use ChatGPT for self-diagnosis and health-related
purposes: cross-sectional survey study. JMIR Hum Factors 10:e47564. https://doi.org/10.2196/47564.
PMID: 37195756; PMCID: PMC10233444
16. Qiu J, Li L, Sun J, Peng J, Shi P, Zhang R, Dong Y, Lam K, Lo FPW, Xiao B, Yuan W, Wang N, Xu
D, Lo B (2023) Large AI models in health informatics: applications, challenges, and the future. IEEE
J Biomed Health Inform 27(12):6074–6087. https://doi.org/10.1109/JBHI.2023.3316750
17. Muñoz D, Pedell S, Sterling L (2022) Understanding conﬁdence of older adults for embracing mobile
technologies. In: Proceeidngs on OzCHI, New York, NY, USA, pp 38–50. https://doi.org/10.1145/
3572921.3576202
18. Huang M, Zhu X, Gao J (2020) Challenges in building intelligent open-domain dialog systems. ACM
Trans Inf Syst 38(3):1–32. https://doi.org/10.1145/3383123
19. Liu P, Yuan W, Fu J, Jiang Z, Hayashi H, Neubig G (2023) Pre-train, prompt, and predict: a systematic
survey of prompting methods in natural language processing. ACM Comput Surv 55(9):1–35. https://
doi.org/10.1145/3560815
20. Nigh M (2023) ChatGPT3 prompt engineering. GitHub. https://github.com/mattnigh/ChatGPT3-Free-Prompt-List
21. Teo S (2023) How I Won Singapore’s GPT-4 prompt engineering competition: a deep
dive
into
the
strategies
I
learned
for
harnessing
the
power
of
Large
Language
Mod-els (LLMs). Towards Data Science. https://towardsdatascience.com/how-i-won-singapores-gpt-4-prompt-engineering-competition-34c195a93d41
22. Wei J, Wang X, Schuurmans D, Bosma M, Ichter B, Xia F, Chi EH, Le QV, Zhou D (2023) Chain-of-thought prompting elicits reasoning in large language models. In: Proceedings on 36th Neural IS,
New Orleans, LA, USA, vol 35, pp 24824–24837. https://doi.org/10.48550/arXiv.2201.11903
23. DhuliawalaS,KomeiliM,XuJ,RaileanuR,LiX,CelikyilmazA,WestonJ(2024)Chain-of-veriﬁcation
reduces hallucination in large language models. https://doi.org/10.48550/arXiv.2309.11495
24. OpenAI GPT API Documentation (2024) OpenAI. http://openai.com/docs. Accessed at October 2025
25. Selenium Python Bindings (2024) Baiju Muthukadan. https://selenium-python.readthedocs.io/
26. Pontes R (2024) Hapvida Prompts. https://github.com/rafaellpontes/hapvida-prompts
27. LangchainDocumentation(2025)LangchainDevelopers.http://python.langchain.com/docs.Accessed
at October 2025
28. Paradigmxyz (2023) Flux: graph-based LLM power tool for exploring many completions in parallel.
GitHub. https://github.com/paradigmxyz/ﬂux
29. Silva V, Furtado ES, Oliveira S, Furtado V (2024) Engenharia de Prompts em Assistentes Conversa-cionais para Promoção de Autocuidado baseados em Modelos Amplos de Linguagem. In: Proceedings
on SBAS. https://doi.org/10.5753/sbcas.2024.2252
30. Hankyung K,Dong Y,Gaeun L,Park Y,Youn-kyung L (2019) Designing personalitiesof conversational
agents. In: Proceedings on CHI EA ’19, ACM, New York, NY, USA, pp 1–6. https://doi.org/10.1145/
3290607.3312887
31. Dybkjaer L, Bernsen NS (2009) Creating a model of use. In: Multimodal usability, HCI series, Ed.
Springer Science, London, pp 25–66
32. ISO 25010:2023 (2023) Technical Committee : ISO/IEC JTC 1/SC 7. ICS : 35.080. https://www.iso.
org/standard/78176.html
33. Mishra N, Ramanathan M, Tulsulkar G, Magneat Thalmann N (2022) Uncanny valley for interac-tive social agents: an experimental study. Virt Reality Intell Hardware 4(5). Computer graphics for
metaverse. https://doi.org/10.1016/j.vrih.2022.08.003
34. Ivarsson J, Lindwall O (2023) Suspicious minds: the problem of trust and conversational agents.
Comput Supported Coop Work 32:545–571. https://doi.org/10.1007/s10606-023-09465-8
35. Almeida V, Furtado ES, Furtado V (2020) Personal assistants: the need for governance. IEEE Int
Comput 24(6). https://doi.org/10.1109/MIC.2020.3009897
151
123

---

<!-- Page 37 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
36. Winter JS, Davidson E (2019) Governance of artiﬁcial intelligence and personal health information.
Digital Pol Regul Govern 21(3):280–290. https://doi.org/10.1108/DPRG-08-2018-0048
37. da Silva THO, Furtado V, Furtado E, Mendes M, Almeida V, Sales L (2022) How do illiterate people
interact with an intelligent voice assistant? Int J Human-Comput Interact 40(3):584–602. https://doi.
org/10.1080/10447318.2022.2121219
38. Nielsen J, Landauer TK (1993) A mathematical model of the ﬁnding of usability problems. In: Pro-ceedings of the SIGCHI conference on human factors in computing systems, pp 206–213
39. Creswell JW, Plano Clark VL (2017) Designing and conducting mixed methods research, 3rd ed. SAGE
Publications
40. Fogg BJ (2003) Persuasive technology: using computers to change what we think and do. Morgan
Kaufmann
41. Shneiderman B (2020) Designing the user interface: strategies for effective human-computer interac-tion, 6th ed. Pearson
42. Luger E, Sellen A (2016) Like having a really bad PA: the gulf between user expectation and experience
of conversational agents. In: Proceedings of the 2016 CHI conference on human factors in computing
systems, pp 5286–5297
43. Kocielnik R, Avrahami D, Hsieh G (2019) Reﬂection companion: a conversational system for engaging
users in reﬂection on physical activity. In: Proceedings of the 2019 CHI conference on human factors
in computing systems, pp 1–13
44. Lupton D (2013) The digitally engaged patient: self-monitoring and self-care in the digital health era.
Soc Theory Health 11(3):256–270
45. Sperber D, Wilson D (1995) Relevance: communication and cognition, 2nd ed. Blackwell
46. Jörke M, Sapkota S, Warkenthien L, Vainio N, Schmiedmayer P, Brunskill E, Landay JA (2025)
GPTCoach: towards LLM-based physical activity coaching. In: Proceedings of the association for
computing machinery. Association for Computing Machinery, New York, NY, USA. https://doi.org/
10.1145/3706598.3713819
47. Nie J, Shao HV, Fan Y, Shao Q, You H, Preindl M, Jiang X (2025) LLM-based conversational AI ther-apist for daily functioning screening and psychotherapeutic intervention via everyday smart devices.
Commun ACM. https://doi.org/10.1145/3712299
48. Yang Z, Xu X, Yao B, Rogers E, Zhang S, Intille S, Shara N, Gao GG, Wang D (2024) Talk2Care: an
LLM-based voice assistant for communication between healthcare providers and older adults. Assoc
Comput Mach 8(2). https://doi.org/10.1145/3659625
49. Dhinagaran DA, Sathish T, Soong A, Theng Y, Best J, Tudor Car L (2021) Conversational agent for
healthy lifestyle behavior change: web-based feasibility study. JMIR Formative Res 5(12):e27956.
https://doi.org/10.2196/27956. https://formative.jmir.org/2021/12/e27956/
50. Lee P, Bubeck S, Petro J (2023) Beneﬁts, limits, and risks of GPT-4 as an AI chatbot for medicine.
New England J Med 388(13):1233–1239. https://doi.org/10.1056/NEJMsr2214184. https://pubmed.
ncbi.nlm.nih.gov/37085762
51. Wu Y, Zhang J, Ge P, Duan T, Zhou J, Wu Y, Zhang Y, Liu S, Liu X, Wan E, Sun X (2024) Application
of chatbots to help patients self-manage diabetes: systematic review and meta-analysis. J Med Internet
Res 26:e60380. https://doi.org/10.2196/60380. PMID: 39626235; PMCID: PMC11653048
52. Mahmood A, Cao S, Stiber M, Antony VN, Huang C-M (2025) Voice assistants for health self-management: designing for and with older adults. In: Proceedings of the association for computing
machinery. Association for Computing Machinery, New York, NY, USA. https://doi.org/10.1145/
3706598.3713839
53. Moor M, Banerjee O, Abad ZSH et al (2023) Foundation models for generalist medical artiﬁcial
intelligence. Nature 616:259–265. https://doi.org/10.1038/s41586-023-05881-4
54. Liu C, Su M, Xiang Y, Huang Y, Yang Y, Zhang K, Fan M (2025) Toward enabling natural conver-sation with older adults via the design of LLM-powered voice agents that support interruptions and
backchannels. In: Proceedings of the 2025 CHI conference on human factors in computing systems,
vol 163. Association for Computing Machinery, pp 1–22. https://doi.org/10.1145/3706598.3714228
55. Wu S, Cao W, Fu S, Yao B, Yang Z, Yin C, Mishra V, Addison D, Zhang P, Wang D (2025) CardioAI: a
multimodal AI-based system to support symptom monitoring and risk prediction of cancer treatment-induced cardiotoxicity. In: Proceedings of the 2025 CHI conference on human factors in computing
systems. Association for Computing Machinery. https://doi.org/10.1145/3706598.3714272
152
123

---

<!-- Page 38 -->

Journal of Healthcare Informatics Research (2025) 10:116–153
56. Montagna S, Ferretti S, Klopfenstein LC, Florio A, Pengo MF (2023) Data decentralisation of
LLM-based chatbot systems in chronic disease self-management. In: Proceedings of the 2023 ACM
conference on information technology for social good. Association for Computing Machinery. https://
doi.org/10.1145/3582515.3609536
Publisher’s Note Springer Nature remains neutral with regard to jurisdictional claims in published maps
and institutional afﬁliations.
153
123

---
