---
title: "From chat to act: large language model agents and agentic AI as the next frontier of AI in rheumatology."
first_author: "Madrid-García A"
year: 2025
doi: "10.1016/j.ero.2025.06.012"
pmid: "42368619"
pmcid: "PMC13292459"
study_type: "Viewpoint"
source_pdf: "../pdf/B032_Madrid_Garcia_A_2025_from_chat_to_act_large_language_model_agents_and_agentic_ai_as_the_next_frontier_of_ai_in_rheumatology.pdf"
total_pages: 10
---

# From chat to act: large language model agents and agentic AI as the next frontier of AI in rheumatology.

**Authors:** Madrid-García A, Benavent D, Merino-Barbancho B  
**Year:** 2025  
**Journal:** EULAR Rheumatol Open  
**PMID:** 42368619  
**PMCID:** PMC13292459  
**DOI:** 10.1016/j.ero.2025.06.012  
**Source PDF:** [B032_Madrid_Garcia_A_2025_from_chat_to_act_large_language_model_agents_and_agentic_ai_as_the_next_frontier_of_ai_in_rheumatology.pdf](../pdf/B032_Madrid_Garcia_A_2025_from_chat_to_act_large_language_model_agents_and_agentic_ai_as_the_next_frontier_of_ai_in_rheumatology.pdf)

---

<!-- Page 1 -->

Viewpoint
From chat to act: large language model agents and
agentic AI as the next frontier of AI in rheumatology
Alfredo Madrid-García
1,*, Diego Benavent
2, Beatriz Merino-Barbancho
3
1 Independent Researcher, Spain
2 Rheumatology Department, Hospital Universitari de Bellvitge, Barcelona, Spain
3 Escuela Tecnica Superior de Ingenieros de Telecomunicacion, Universidad Politecnica de Madrid, Avenida Complutense, Madrid,
30, Madrid, 28040, Spain
A R T I C L E
I N F O
Article history:
Received 22 May 2025
Received in revised form 22 June 2025
Accepted 27 June 2025
A B S T R A C T
Objectives: Large language models (LLMs) have begun to inﬂuence rheumatology, yet their static
knowledge and hallucination risks limit their potential. Retrieval-augmented generation miti-gates some limitations, but complex rheumatologic care demands real-time data access, multi-step reasoning, and tool usage that exceed standard LLM capabilities. The objective of this study
is to explore how agentic artiﬁcial intelligence (AI) can address the limitations of current LLM
applications in rheumatology.
Methods: We conducted a viewpoint analysis of the capabilities of agentic AI systems, focus-ing on their technical foundations, current use cases in healthcare, and relevance to the
speciﬁc demands of rheumatologic care.
Results: Agentic AI extends LLMs with planning, memory, and the ability to interact with exter-nal tools, enabling execution of complex tasks. These capabilities offer promising applications in
rheumatology, including personalized treatment planning, automated literature synthesis, and
clinical decision support.
Conclusions: Agentic AI systems represent a necessary evolution to meet the complexity of rheu-matologic care. Regulatory, ethical and technical challenges must be overcome before agentic
systems can be safely deployed in routine rheumatologic care.
INTRODUCTION
Transformer-based large language models (LLMs) are reshap-ing both research and clinical practice [1]. Their capacity for
processing and generating human-like text has established them
as major drivers for numerous applications including drug discov-ery and design, clinical decision support, patient communication
and education or biomedical knowledge synthesis [2]. In speciali-ties such as rheumatology, which are characterised by complex
disease mechanisms, pronounced interpatient variability and
large amounts of longitudinal, multimodal and often unstructured
data from different sources [3], LLMs are becoming increasingly
relevant [4]. Recent emerging applications of these models
include educational question answering on medical licensing
exams [5], clinical decision-support systems by integrating the
European Alliance of Associations for Rheumatology (EULAR)
and American College of Rheumatology (ACR) recommendation
guidelines [6], rare rheumatic disease identiﬁcation [7], crystal
arthropathy detection, lupus classiﬁcation [8,9] or providing
patient education on antimalarial therapies [10].
Despite their proven capabilities, foundational LLMs have
inherent limitations that pose challenges in medicine. Key
*Correspondence to Dr Alfredo Madrid-García
E-mail address: fredymad@msn.com (A. Madrid-García).
Handling editor Gerd R. Burmester.
Editor Disclosure: The peer review process did not involve Editorial Board Member Diego Benavent, and the Editorial decision-making was led by the editors not
involved in the creation of this manuscript.
https://doi.org/10.1016/j.ero.2025.06.012
3050-7081/© 2025 The Author(s). Published by Elsevier B.V. on behalf of European Alliance of Associations for Rheumatology (EULAR). This is an open access article
under the CC BY license (http://creativecommons.org/licenses/by/4.0/)
EULAR Rheumatology Open 1 (2025) 147−156
Contents lists available at ScienceDirect
EULAR Rheumatology Open
journal homepage: https://www.sciencedirect.com/journal/eular-rheumatology-open

---

<!-- Page 2 -->

limitations include a propensity for medical hallucinations [11],
reliance on potentially outdated knowledge [12] and an inability
to dynamically access real-time data or interact directly with
external tools like databases or electronic health records (EHRs).
Retrieval-augmented generation (RAG) architectures offer an efﬁ-cient and reliable method for mitigating hallucinations and out-dated
knowledge
[6,13,14]. However, the
complexities
of
rheumatologic care and research often demand capabilities
beyond the static input-output paradigm of standard LLMs, requir-ing dynamic interaction with auxiliary tools and data sources.
To overcome this limitation and enable more sophisticated
applications in complex domains like rheumatology, artiﬁcial
intelligence (AI) agents present a promising approach. Thanks
to key technological milestones [15], these agents extend the
capabilities of LLMs by equipping them with the ability to use
external tools, plan and execute multistep tasks and interact
dynamically with their environment [16]. In rheumatology, an
AI agent could be designed not only to retrieve relevant research
papers on, for instance, novel lupus nephritis treatments, but
also to directly query a patient’s live EHR for the latest antidou-ble-stranded DNA titres, access clinical trial databases to ﬁnd
matching studies for a patient with refractory vasculitis based
on speciﬁc inclusion/exclusion criteria, or even trigger alerts
based on predeﬁned clinical parameters to initiate subsequent
actions (eg, a signiﬁcant rise in C-reactive protein suggesting a
follow-up appointment). Recognising this potential, we examine
the speciﬁc opportunities presented by AI agents to improve
care and research in rheumatic and musculoskeletal diseases
(RMDs), alongside the associated challenges, exploring the key
architectural components and potential applications in rheuma-tology. For clarity, a deﬁnition box summarising key terms is
shown in Table 1 [4,6,17,18].
Agents and agentic AI
Introduction to agents
One of the companies that is leading the development of LLMs,
OpenAI, deﬁnes agents as systems that independently accomplish
tasks on your behalf [19]. In agentic AI, an agent or assistant is a
computational system designed to perceive its environment (eg,
free-text notes, laboratory results, medical-image data, research
databases, drug leaﬂets; or tools accessible by application pro-gramming interfaces (APIs) or interoperability protocols such as
model context protocol), reason over that information using an
LLM, and act to accomplish a prespeciﬁed goal and learn.
Deﬁning characteristics include proactivity and the ability to
dynamically reason and plan the optimal sequence of actions to
meet the objective. These agents can operate on a spectrum, from
fully autonomous execution in well-deﬁned tasks to systems
incorporating human feedback or requiring explicit human
approval for critical actions (ie, human in the loop), allowing for
adjustable levels of control depending on the task’s nature and
associated risks. For instance, an AI agent could, on receiving a
new patient with suspected giant-cell arteritis, automatically
retrieve the most recent erythrocyte-sedimentation-rate (ESR)
measurement, screen the EHR for steroid contraindications and
reserve an ultrasound slot, all without human intervention. AI
agents exhibit varying degrees of autonomy in biomedical
research. Some authors identiﬁed 3 levels distinguishing between
LLMs functioning as tools, analysts and scientists [20]. Others
have suggested 4 distinct levels based on their proﬁciency in
hypothesis generation, experimental design and reasoning. These
levels range from level 0, in which machine learning models serve
merely as support tools for human scientists, to level 3, in which
AI agents function akin to human scientists, capable of indepen-dently developing novel hypotheses and making pioneering dis-coveries [21]. In rheumatology, a level-0 agent might simply tag
hand radiographs as erosive or nonerosive; a level-1 “DAS28
Assistant” could generate a focused, data-driven hypothesis, such
as that ESR accounts for most of the variability in DAS28-ESR at
follow-up, and perform basic regression analyses; a level-2 agent
could mine multicentre longitudinal data across hospitals to pro-pose that disrupted sleep patterns predict psoriatic arthritis ﬂares,
draft a multicentre trial protocol, simulate statistical power and
iteratively reﬁne the study design in collaboration with investiga-tors; and a level-3 agent could integrate single-cell RNA-seq, spa-tial
proteomics
and
imaging
mass
cytometry
from
early-rheumatoid arthritis (RA) synovial tissue to formulate de novo
hypotheses that reﬁne experimental approaches. However, these
capabilities are not inherent to the agent itself. To perform a func-tion such as identifying erosions on hand radiographs, the agent
must rely on a clinically validated tool, such as a specialised
machine learning model, that has followed a formal development
lifecycle (ie, data collection, preprocessing, training, validation,
deployment and monitoring).
Generative AI applications centre on producing novel con-tent, not limited to text, based on their training data and input
parameters [22], whereas agentic AI is optimised for decision-making, selecting, sequencing and executing actions toward a
goal rather than for the creation of new artefacts [23]. While a
foundational LLM provides the core engine for understanding
Table 1
Glossary of key concepts in agentic AI
Concept
Deﬁnition
LLM [4]
AI model trained on vast amounts of text data,
enabling it to understand, process, and gen-erate human-like language in response to
prompts and questions
Hallucination [17]
A phenomenon where an LLM generates a
response that is factually incorrect, yet
presents it as if it were factual
Retrieval-augmented
generation [6]
A technique that enhances the accuracy of
LLMs by anchoring generative outputs to ver-iﬁed sources, thereby reducing the likelihood
of hallucinations and improving clinical
reliability
AI agent
An AI system that uses one LLM as its brain to
autonomously reason, plan, and execute a
sequence of actions to achieve a speciﬁc goal,
by using external tools
Agentic AI
AI system that accomplishes a speciﬁc goal
autonomously using more than one AI agent
Multi-agent system
A framework of multiple specialised AI agents
that work together to solve a complex
problem
Tool (AI agent context)
External resources that an AI agent can use to
interact with the world, gather information
and perform actions
Memory (AI agent context)
Short-term memory stores the current conver-sation; long-term memory is a persistent
knowledge base that the agent can revisit
across cases (eg, a patient’s longitudinal lab
history)
Reasoning and planning
How an agent breaks a complex problem into
steps, chooses actions and updates its plan as
new information arrives
Constestable AI [18]
Contestable AI involves designing and building
AI systems so that users and stakeholders can
question, examine and steer their decision-making processes
AI, artiﬁcial intelligence; LLM, large language model.
148
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---

<!-- Page 3 -->

and generating text, the agent architecture extends these capa-bilities by integrating components for task planning, external
knowledge retrieval and tool invocation (eg, using APIs or data-bases). This addition transforms the foundational LLM into a sys-tem capable of structured, multistep decision-making and
interacting effectively with its environment to achieve complex
tasks in real-world applications [24].
Architecture of AI agents
There is currently no single consensus on a standard architec-ture for AI agents. For clarity, this viewpoint adopts a common
formulation that organises an AI agent into 3 principal compo-nents (Figure 1):
 Model: One or more LLMs serve as the decision engine. At
each step, the model ‘routes’ the task, this is, it interprets the
current context, decides what should happen next and, if
needed, generates natural-language responses for the user.
 Tools: The model’s decisions are enacted by calling APIs,
databases, clinically validated machine-learning models,
code interpreters or other software utilities. These tools
extend the agent’s reach into real-time EHR data, guide-lines, clinical-trial registries, imaging pipelines or wearable-sensor streams.
 Orchestration layer: The orchestration layer manages the
overall workﬂow and interaction between the model and
the tools. This layer contains 2 main components:
- Memory module: This module enables an agent to sustain
coherent interactions and make informed decisions and
actions based on past experiences and the current context.
- Reasoning and planning module: This module determines
the strategy to make decisions based on the available
information.
This modular structure transforms a standard LLM into a
dynamic system capable of multistep reasoning and interaction
with its environment to achieve complex goals. A more detailed
description of these architectural components and key reasoning
strategies is provided in the Supplementary material Architecture
of AI agents section, and in the Supplementary Tables S1 and S2.
Multiagent systems
Multiagent systems (MAS) introduce a further layer of com-plexity by employing multiple autonomous agents that interact
within a shared environment. These agents can cooperate, coor-dinate, negotiate or even compete to solve problems or achieve
goals that may be beyond the scope or efﬁciency of a single
agent. In a MAS, agents often possess specialised roles or exper-tise and must communicate and negotiate to manage dependen-cies, resolve conﬂicts and synchronise their actions. This
distributed approach allows for more robustness, scalability and
the ability to model and tackle more intricate problems, such as
coordinating diverse aspects of patient care pathways (eg, man-aging the journey of a patient with newly diagnosed RA from
initial referral through to long-term biologic therapy monitor-ing) or simulating complex biological interactions relevant to
rheumatologic diseases. Hence, in MAS, the focus shifts from a
single decision maker (ie, agent) to a collective intelligence
emerging from the interactions of multiple specialised entities
(ie, agentic AI) [25]. For instance, recent work shows that aggre-gating the outputs of several LLMs can markedly boost diagnos-tic accuracy in clinical vignettes [26]. Different agents, each
with a speciﬁc focus such as interpreting serologic assays like
antineutrophil cytoplasmic antibody subtypes, analysing muscu-loskeletal ultrasound for synovitis or assessing patient-reported
outcomes in spondyloarthritis, could engage in computational
dialogue, mirroring the multidisciplinary team approach com-mon in complex rheumatology cases. For example, the so-called
MDAgents consist of a recently proposed framework that
dynamically assembles a ‘care team’ of large-language-model
agents, ranging from a solo primary-care-style agent to a full
multidisciplinary panel, based on an upfront assessment of each
query’s clinical complexity [27]. In rheumatology, MAS could
coordinate renal-biopsy scheduling while a separate agent veri-ﬁes drug-interaction alerts for advanced therapies.
Figure 2 depicts a hypothetical MAS workﬂow in a rheuma-tology clinic. The system’s central coordinator agent, router,
interprets the physician’s natural language prompts, decom-poses them into executable subtasks and after reasoning and
planning, delegates each to the most appropriate specialised
agent. Every specialised, tool-equipped agent then reasons inde-pendently to select the optimal tool for its task. At the ﬁrst visit
(step 1), the physician requests guideline-recommended treat-ment strategies. The router activates the clinical history and
treatment-planning agents, whose combined outputs yield the
treatment recommendation (step 2). When the physician later
asks to schedule a follow-up and a radiograph (step 3), the
router hands the task to the clinical-scheduling agent, which
books the appointment through the practice-management sys-tem (step 4). During the second visit, memory modules enable
longitudinal management. Upon inquiry about radiographic
progression (step 5), the router triggers the diagnostic-support
Figure 1. AI agent architecture, showing built-in capacity for
planning and tool integration, which contrasts with traditional
LLMs. AI, artiﬁcial intelligence; LLMs, large language models.
149
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---

<!-- Page 4 -->

agent, which runs the radiographic progression model on the
new images (step 6) and concludes that the disease is stable.
This MAS workﬂow closely mirrors the collaborative dynam-ics of a human-multidisciplinary team. The system operates not
as a single entity but as a coordinated group of specialists. In
this analogy, the router acts as the lead clinician, triaging tasks
to agents that emulate the roles of a consulting physician (treat-ment planning and clinical history specialists), a radiologist
(diagnostic support specialist) and an administrative profes-sional (clinical scheduling specialist). Just as in a clinical team,
each agent contributes its speciﬁc expertise to achieve a com-mon goal, from diagnosis to logistic management, illustrating
how MAS can encapsulate and automate the complex and col-laborative processes inherent in modern healthcare.
AI agents in medicine
The application of agentic AI is emerging across various med-ical disciplines, demonstrating potential to address complex
challenges in clinical practice and research, including in RMDs.
A recent survey analysed 60 studies published between 2022
and 2024 on LLM-based medical agents, providing a comprehen-sive overview of their architectures, applications and challenges
[24]. An analysis of key applications of AI agents in healthcare
highlighted scenarios where they have been applied in different
settings [28].
Clinical research methodology and drug discovery
TrialGenie is a 5-agent LLM framework that converts real-world EHR data into target-trial emulations and iterative proto-col reﬁnements, culminating in a comprehensive trial design
report. By simulating a research team (ie, trialist, informatician,
clinician, statistician and supervisor), TrialGenie tackles time-consuming tasks in a randomised controlled trial design like eli-gibility coding, cohort construction and causal analysis. Case
studies using MIMIC-IV demonstrated strong performance on
key tasks, suggesting potential to accelerate evidence-grounded
trial design [29]. Concerning drug discovery, PharmaSwarm is a
MAS designed to address high attrition rates and data fragmen-tation in therapeutic development. It comprises specialised LLM
agents focused on different discovery modalities (eg, omics anal-ysis, literature mining and market intelligence), integrated with
tools for mechanistic simulation and interpretable binding pre-diction. It may facilitate a uniﬁed, hypothesis-driven workﬂow
for proposing, validating and reﬁning novel drug targets and
compounds [30].
Genomics and translational medicine
TransAgent operates as a multiomics-aware AI agent using a
ReAct-based architecture. It orchestrates over 30 epigenomic
and transcriptomic tools. This system automates the transcrip-tional regulation analysis workﬂow, encompassing processes
from raw sequencing data analysis (ChIP-seq and RNA-seq) to
functional annotation and network modelling [31]. Besides, the
clustered
regularly
interspaced
short
palindromic
repeats
(CRISPR)−generative pre-trained transformer (GPT) agent has
been developed to automate and improve the design of complex
CRISPR gene-editing experiments. It integrates curated domain
knowledge with external computational tools (eg, for guide
RNA and primer design) to determine next steps, and employs
structured workﬂows based on state machines. This guides users
through critical stages including CRISPR system selection, guide
RNA design, delivery method recommendation, protocol draft-ing and validation strategy planning [32].
Patient communication
To address patients’ challenges in understanding complex
medical reports accessible via EHR, an agentic LLM workﬂow
using the reﬂexion framework was developed. This system trans-lates radiology reports into patient-friendly language through
iterative self-reﬂection, optimising for both medical accuracy
and readability. Comparative testing demonstrated signiﬁcantly
improved accuracy and reduced need for manual revision com-pared with baseline LLM outputs, potentially enhancing the efﬁ-ciency and reliability of patient communication [33].
Medical specialties
In radiology, RadCouncil framework has been introduced as
a MAS-LLM designed to generate the impression section of chest
x-ray reports from the ﬁndings section, addressing the chal-lenges of manual reporting time, variability and hallucinations.
This
system
employs
3
specialised,
interacting
agents—a
retrieval agent using RAG to ﬁnd similar reports, a radiologist
agent to draft the impression using ﬁndings and retrieved exam-ples and a reviewer agent to check consistency and provide feed-back
for
iterative
reﬁnement
[34].
Regarding
oncology,
GeneSilico Copilot has been proposed as an agentic platform
Figure 2. A hypothetical workﬂow of a multiagent system
in a rheumatology clinical setting. This workﬂow demon-strates how a MAS can orchestrate multiple agents to per-form complex, multistep reasoning, including the critical
step of selecting the appropriate tool for each speciﬁc task.
MAS, multiagent systems.
150
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---

<!-- Page 5 -->

that coordinates retrieval and reasoning tools. Functioning as a
conversational clinical-decision copilot, it uniﬁes breast-cancer
guidelines, genomic proﬁles, drug information, clinical trial
data and relevant biomedical literature to craft transparent and
evidence-linked treatment recommendations [35]. In otolaryn-gology, ENTAgents has been introduced as an AI framework
combining specialised agents coordinated through a task-plan-ning approach that combines information from both internal
knowledge bases, using RAG, and external sources like PubMed,
ArXiv and web searches. Evaluations demonstrated that ENT-Agents signiﬁcantly improved accuracy, generated substantially
more comprehensive and detailed responses compared to base-line LLMs and exhibited effective self-correction capabilities
[36].
AI agents in rheumatology
Although there are no published studies, to our knowledge,
demonstrating the real-world implementation of fully autono-mous AI-agentic systems in rheumatology, several independent
strands of evidence show that the discipline has great potential
for these systems to assist with complex data analysis, personal-ised treatment recommendations and patient monitoring, pre-senting numerous opportunities to improve patient outcomes
and clinical workﬂows. Table 2 and Supplementary Table S3
summarise several potential applications of these agents in rheu-matology.
Emerging studies demonstrate near-expert diagnostic accu-racy for LLMs, prospective triage pipelines that reprioritise refer-rals
and
schedule
investigations
and
continuous
remote-monitoring loops that detect impending ﬂares and draft medica-tion
adjustments
[5,37,38].
A
recent
head-to-head
study
conﬁrmed that GPT-4 outperformed 2 rival foundation models
in subﬁelds such as osteoarthritis and RA, highlighting the matu-rity of the underlying language engine [39]. Although these sys-tems still function as ‘chatbots’, embedding them inside an
orchestration layer that queries drug-interaction databases and
guideline repositories converts a passive interface into an active
treatment-planning agent capable of proposing and justifying
personalised and guideline-concordant regimens.
Some relevant topics in rheumatology, such as drug-safety
surveillance, ﬁt naturally into an agentic workﬂow. Postmarket-ing pharmacovigilance for biologic/targeted synthetic disease-modifying antirheumatic drugs (DMARDs) relies on distributed
data sources. An agent that continuously ingests spontaneous-report databases, longitudinal claims and local laboratory alerts
can learn aberrant signal patterns faster than quarterly manual
reviews, triage potential safety signals for clinician validation
and automatically ﬁle validated events with regulatory authori-ties.
Besides, remote monitoring provides continuous context for
agentic reasoning. Wearable sensors and smartphone assays
show the ability to differentiate RA patients from healthy con-trols with high accuracy (F scores around 0.81) and stratify dis-ease severity even more accurately when fused with patient-reported outcomes [40]. An agent equipped with this could
potentially run a ‘treat-to-target’ loop: upon detecting a high-probability ﬂare trajectory, it recommends a step up of treat-ment (under rheumatologist oversight) or an urgent appoint-ment.
The convergence of these examples suggests a plausible near-term evolution in rheumatology: ﬁrst, single-purpose ‘micro-agents’ embedded within existing EHR systems; next, coopera-tive multiagent constellations that mirror multidisciplinary
Table 2
Potential applications of agents in rheumatology.
Application
Representative clinical scenario
Core AI capabilitya
Expected clinical impact
Diagnostic support
Automated grading of sacroiliitis on
pelvic MRI in suspected axSpA
Vision-language model integrates
images with clinical metadata to out-put score and diagnostic probability
Earlier and more reproducible axSpA
diagnosis; reduced radiologist
workload
Classiﬁcation of systemic sclerosis-spe-ciﬁc antibody patterns from multi-plex immunoassay
Pattern-recognition agent cross-vali-dates serology with skin-thickness
score
Precise subset assignment →tailored
surveillance (eg, ILD risk)
Personalised treatment
recommendation
Methotrexate initiation in RA incorpo-rating particular genotype and base-line liver enzymes
LLM encodes ACR/EULAR algorithms
plus pharmacogenomic rules
Optimised dose, fewer adverse events,
faster time-to-remission
Biologic choice in PsA with concurrent
moderate-to-severe psoriasis and
uveitis
Multiobjective optimiser weighs efﬁ-cacy of different drugs across joints,
skin and eye
One-shot selection of the most appro-priate biologic, fewer treatment
switches
Patient monitoring and self-management
Wearable-derived drop in gait speed
and heart-rate variability predicting
axSpA ﬂare
Time-series transformer ﬂags risk
≥7 days before clinical ﬂare
Just-in-time tele-review; NSAID burst
averts work absence
Smartphone PASI capture guiding topi-calto-biologic escalation in
psoriasis
On-device image classiﬁer with feder-ated learning
Objective, home-based disease-activity
tracking; empowers patient
Clinical-trial optimisation
Screening for progressive ﬁbrosing ILD
in connective-tissue disease using
HRCT reports + PFT trends
NLP + tabular fusion model applies
inclusion/exclusion cascade
Triples eligible-patient yield while
halving coordinator time
Care coordination and
administrative automation
Multidisciplinary axSpA pathway
(rheumatology, radiology and phys-iotherapy)
Agentic workﬂow engine synchronises
appointments, shares structured
notes
Shorter diagnostic delay and fewer
missed physiotherapy sessions
ACR, American College of Rheumatology; axSpA, axial spondyloarthritis; HRCT, high-resolution computed tomography; ILD, interstitial lung disease; LLM, large
language model; NLP, natural-language processing; PASI, Psoriasis Area and Severity Index; PFT, pulmonary-function test; RA, rheumatoid arthritis; SPARCC,
Spondyloarthritis Research Consortium of Canada; NSAID, non-steroidal anti-inﬂammatory drugs; PsA, psoriatic arthritis; MRI, magnetic resonance imaging;
EULAR, european alliance of associations for rheumatology.
a Examples of model families/toolsets: vision-language transformers, LLMs with retrieval-augmented generation, time-series transformers, NLP with rule-based
reasoning engines.
151
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---

<!-- Page 6 -->

teams; ﬁnally, fully equipped rheumatology operating systems
that merge guideline reasoning and continuous monitoring into
a closed-loop care platform.
AI agents’ implementation in clinical care
The successful integration of agentic AI into routine rheuma-tologic care depends on both technical infrastructure and clini-cal workﬂows [41].
Technical infrastructure
A)Interoperability and access between AI agents and existing
health-information systems are essential. Agents must
securely access and interpret patient data in real time,
requiring adherence to established data-exchange stand-ards. Standards such as Fast Healthcare Interoperability
Resources (FHIR), built on a representational state transfer
(RESTful) application programming interface (API) archi-tecture, let AI agents quickly retrieve structured patient
data, accelerating their development and deployment in
healthcare. Notably, FHIR adoption is growing in rheuma-tology [42]. Equally important is an agreement by health-information-system vendors to expose APIs, interfaces or
services across disparate platforms as siloed agents are
incapable of delivering clinically actionable insights. How-ever, a signiﬁcant barrier is the continued use of legacy sys-tems that were not designed for modern data exchange and
lack standardised APIs. Finally, emerging agent interopera-bility protocols are currently under development (eg,
model context protocol) with the promise to standardise
agent-to-system
and
agent-to-agent
communication,
enabling coordinated actions, dynamic data exchange and
scalable integration across diverse clinical environments.
B) The ﬂow of sensitive patient information must remain
compliant with all applicable privacy regulations. Rigorous
deidentiﬁcation protocols, granular access controls and
end-to-end encryption are required safeguards. General
Data Protection Regulation (GDPR) and Health Insurance
Portability and Accountability Act (HIPAA) frameworks
establish legal and technical standards for data protection,
mandating transparency, purpose limitation, data minimi-sation and patient consent, principles that must be embed-ded into the design and deployment of AI agents in
healthcare. Recent framework proposals also leverage
zero-knowledge proofs to enable compliance veriﬁcation
without exposing underlying patient data [43].
C) Scalable and reliable computational resources are needed
[44]. Complex agentic workﬂows might demand either
substantial on-premises hardware or cloud-computing
environments that can accommodate intensive processing
and the storage of large datasets. This is particularly chal-lenging for low-resource settings with limited budgets for
deployment and insufﬁcient access to specialised IT per-sonnel.
Without
dedicated
funding
for
infrastructure
upgrades and ongoing technical support, these institutions
risk falling further behind, exacerbating inequities in
access to advanced AI-driven care.
Clinical workﬂows
A)Governance
and
human
oversight
are
indispensable.
Clinical workﬂows must be designed to deﬁne the scope of
agent autonomy, specifying which actions can be per-formed autonomously and which require human review
and approval especially in high-stakes decisions, such as
treatment plan modiﬁcations or medication ordering, in
which the potential for error carries signiﬁcant risk.
B) The introduction of AI agents also necessitates a re-evalua-tion of clinical roles, including structured upskilling for
healthcare professionals. New protocols must guide how
clinicians interpret and act on AI-generated recommenda-tions, and comprehensive training should equip health pro-fessionals to recognise both the capabilities and the
limitations of these systems, intervening whenever the
agent’s output conﬂicts with clinical judgement.
C) Ensuring the transparency and explainability of AI agent
actions is vital for building trust and facilitating safe clini-cal use. Clinicians must be able to understand the rationale
behind an agent’s recommendations. The decision-making
process should be interpretable, allowing for effective
review and troubleshooting. Without this transparency,
the adoption of agentic AI in routine clinical practice will
face signiﬁcant hurdles.
Once the foundational aspects are covered, the implementa-tion of AI agents should begin with a manageable proof of con-cept (PoC) to measure the impact and effectiveness of the AI
agent while minimising risks. The focus should be on low-risk
applications in which the outcomes can be easily monitored and
assessed. Human supervision is essential during this stage to
guide the agent, validate its outputs and build trust in its capa-bilities. For instance, an initial PoC in a rheumatology clinic
might focus on purely administrative or preparatory tasks such
as history summarisation: the agent could process a patient’s
entire medical record to generate a concise summary of their
clinical history, previous treatments and relevant comorbidities
for the clinician to review before a consultation or could triage
incoming patient portal messages, selecting urgent queries for
immediate human attention while autonomously handling rou-tine requests like appointment conﬁrmations or prescription
reﬁll notiﬁcations.
After successfully demonstrating the PoC’s viability, the AI
agent’s scope could be expanded, integrating it more deeply
with existing workﬂows. Examples include monitoring and
alerting incoming laboratory results and patient-reported out-come measures, automatically ﬂagging abnormal ﬁndings or
clinically signiﬁcant changes for rheumatologist review.
As the AI consistently proves its reliability and accuracy, the
level of direct human supervision can be gradually reduced, pav-ing the way for a full-scale rollout. High-risk applications,
including diagnostic support or treatment planning, should only
be considered after substantial experience has been gained and
trust in the system has been ﬁrmly established.
THE FUTURE OF AI AGENTS AND
RHEUMATOLOGY
The anticipated growth and impact of agents are signiﬁcant.
Analysts project that by 2028, about one-third of all software
applications will include agentic capabilities, whereas autono-mous systems will handle roughly 15% of routine workplace
decisions. In addition, 82% of companies expect to have
152
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---

<!-- Page 7 -->

integrated AI agents within the next 3 years [45]. Moreover,
MAS has entered the Innovation Trigger phase of the 2024 Gart-ner Hype Cycle for AI, suggesting a potential timeframe of 5-10 years before widespread adoption [46]. Rheumatology is qui-etly amassing the data modalities, validated LLM capabilities
and workﬂow integration points required for agentic AI. The
absence of a headline ‘rheumatology agent’ in the literature
should therefore not be read as a lack of progress but as evidence
that the speciality is approaching an inﬂexion point in which
today’s
interoperable
modules
will
be
orchestrated
into
tomorrow’s autonomous collaborators. Although it is hard to
forecast the speciﬁc extent and timeline for the adoption of AI
agents for RMDs in the coming years, it is hypothesised that
their integration into clinical practice will be heavily dependent
on the development and implementation of clear regulatory
frameworks in healthcare and the accumulation of robust evi-dence demonstrating their safety, efﬁcacy and clinical utility.
Despite this promising trajectory and its potential to enhance
both clinical practice and research in rheumatology by automat-ing complex tasks, signiﬁcant concerns remain. These include
unintended consequences or rogue actions arising from algorith-mic bias or errors as well as ethical violations related to data pri-vacy, algorithmic transparency and accountability in decision-making. Indeed, the ethical considerations inherent in the devel-opment and deployment of LLMs within AI are further magni-ﬁed in the context of agents, primarily due to their fundamental
attribute of autonomous decision making [47]. Accordingly,
recent research on AI agents has focused on responsible AI [48],
governance [49], ethics [50], fairness [51], risks [52] and chal-lenges [28,53].
Responsible AI agents
To be acceptable in clinical care and research, an AI agent
must ensure that its actions consistently reﬂect both the immedi-ate goals of the end-user (eg, a clinician, researcher or patient)
and the broader ethical and societal values that govern health-care practice. Achieving such value alignment requires agents to
perform tasks in a helpful, honest and harmless manner, even in
complex and dynamic environments. In this context, explain-ability and contestability become fundamental. The ﬁrst ensures
transparency by allowing users to understand the reasoning
behind an AI agent’s decisions and actions (eg, allowing clini-cians to review why a vasculitis alert ﬁred before acting on it,
ensuring that clinical decision-making remains transparent,
accountable and aligned with best-practice care). The second,
contestability, provides essential oversight, enabling users to
question, dispute and potentially override the agent’s actions,
such as allowing a clinician to ﬂag and override an AI-suggested
antibiotic escalation when it conﬂicts with the patient’s docu-mented allergies. Both rely on robust explanatory capabilities.
By clarifying the reasons behind past actions and outlining forth-coming steps in advance, they enable users to identify misalign-ments early, inﬂuence the agent’s behaviour and build a more
reliable alignment with their preferences and operational
expectations.
These mechanisms are essential to mitigate function-calling
hallucinations, in which an agent incorrectly invokes a tool or
misuses it, such as a disease activity score (DAS) calculator, in
which the tender and swollen joint counts are inadvertently
swapped.
Given that agents can act independently, establishing human
accountability is essential. This requires responsible AI frame-works that assign responsibility to the organisations that design,
deploy and proﬁt from these agents. For instance, in a MAS set-ting, one agent may triage referrals, a second interprets muscu-loskeletal ultrasound
and a third calculates
weight-based
methotrexate dosing. An error in the ﬁnal step might harm a
patient, yet each vendor points to another module in the chain.
When no single party controls the full decision pathway, assign-ing legal and moral responsibility becomes contested.
Governance and AI agents
Governance frameworks for rheumatology-focused AI agents
must deal with information asymmetry (ie, an agent that drafts
treatment plans could see more of the underlying data than the
supervising clinician, placing the latter in a vulnerable position),
ambiguous authority (ie, what APIs or medical information the
agent has accessed to and how the agent can alter this informa-tion), conﬂicted loyalties (ie, AI agents developed by for-proﬁt
corporations may have objectives that are not aligned with
patients’ welfare) and cascading delegation (ie, tool-using
agents may call subagents such as imaging-analysis modules
that are built by different vendors). Hence, conventional gover-nance mechanisms may not be enough.
Ethics
The ethical deployment of agentic AI in rheumatology neces-sitates careful consideration across several domains, including
trust, misinformation, undue inﬂuence, fairness and bias, pri-vacy, and intellectual property. Challenges within these domains
are often linked to the agent’s foundational components: how
the underlying LLMs were trained, the guardrails implemented,
the degree of LLM alignment achieved, the characteristics of the
training datasets used and the speciﬁc tools the agent is permit-ted to access. Bias inherent in any of these elements can inevita-bly lead to biased outputs from the agent [54]. Furthermore, the
sensitive nature and longitudinal depth of rheumatologic data,
often dispersed across various sources, necessitate robust pri-vacy-preserving infrastructures. Additionally, because AI agents
use multiple tools, the overall agentic system is ultimately only
as strong as its weakest component, highlighting the need for
careful integration and vetting of tools. Moreover, intellectual
property considerations are crucial; preventive measures must
be implemented within AI agents to avoid copyright infringe-ment. As these models often have access to the internet and vast
datasets, they might base their outputs on copyrighted material.
Therefore, safeguards are required to ensure compliance with
copyright law and to satisfy regulatory frameworks, such as the
EU AI Act. This has led to new initiatives. A recent proposal calls
for regulators to assess AI agents not merely by their training or
inference compute, but by the extent of their autonomous action
sequences, by limiting the length of unsupervised operations to
the empirically validated safe threshold [55].
Technical challenges
Despite the rapid progress of agentic AI, several technical
hurdles must be addressed in the coming years. Among them are
scalability, ensuring that systems can reliably handle large vol-umes of concurrent requests; performance, where increased
latency arises from chaining multiple AI services and multistep
reasoning; and cost, as each additional LLM call, or external tool
invocation inﬂates operational expenses. Equally challenging
are integration complexity, as agents must interoperate with
heterogeneous clinical data sources and APIs; and rigorous
153
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---

<!-- Page 8 -->

testing and validation, which are essential to verify safety and
effectiveness across diverse use cases. Adding to these complexi-ties in agent development, recent work demonstrates that MAS
do not yet deliver the substantial performance improvements
often promised over single agents [56].
Furthermore, effective integration with EHR systems brings
its own set of obstacles. Rheumatology data are exceptionally
heterogeneous, spanning structured lab results, longitudinal
composite scores, quantitative imaging, genomics, wearables
and lengthy narrative notes. Robust data preprocessing pipe-lines, natural-language processing to structure free text and
provenance-aware temporal reasoning are essential prerequi-sites for any rheumatology-focused agent.
CONCLUSION
Agentic AI, by augmenting LLMs with planning, memory and
the capacity for tool interaction, offers transformative potential
for rheumatology, promising to overcome the limitations of cur-rent models in managing complex, data-rich clinical scenarios.
This perspective has discussed the core principles of AI agents,
their emergent applications across medical specialities, and sig-niﬁcant opportunities within rheumatology, ranging from per-sonalised treatment recommendations to automated clinical
trial matching and longitudinal ﬂare prediction. However, an AI
agent is only as powerful as the set of tools and data sources it
can access, the quality of which directly governs the reliability
of its recommendations.
Therefore, as these systems are developed, responsible AI
practices and stringent data-protection frameworks are more rel-evant than ever to ensure that sensitive patient information
ﬂowing between diverse sources remains secure and compliant.
Despite the considerable promise, the successful deployment of
agentic systems for the management of RMDs requires proac-tively addressing these regulatory, ethical and technical chal-lenges. Responsible innovation and robust governance are
crucial to fully realise AI’s potential to improve patient out-comes and advance the ﬁeld.
Competing interests
AMG works as a data scientist at Roche. DB has received pay-ment honoraria for lectures, presentations, speakers bureaus or
support for meeting attendance from AbbVie, Galapagos, Jans-sen, UCB, Pﬁzer and Novartis, support for attending meetings
from UCB, Novartis and AbbVie. He works part-time as a senior
medical advisor at Savana Research, a company on AI in medi-cine.
Acknowledgements
Not applicable.
Contributors
AMG helped in conceptualisation, methodology, investiga-tion, writing—original draft, writing—review and editing, visu-alisation, supervision, and project administration. DB helped in
writing—original draft and writing—review and editing. BMB
helped in conceptualisation, methodology, investigation, writ-ing—original draft, and writing—review and editing.
Funding
This research did not receive any speciﬁc grant from funding
agencies in the public, commercial or not-for-proﬁt sectors.
Patient consent for publication
Not applicable.
Ethics approval
This study did not require ethics approval, as it did not
involve patient data, or any information governed by the GDPR.
Provenance and peer review
Not commissioned; externally peer reviewed.
Data availability statement
Not applicable.
Preprint
A previous draft of this work was published as a preprint and
can be found at:
Madrid, A., & Merino, B. (2025). From Chat to Act: Large Lan-guage Model Agents and Agentic AI as the Next Frontier of Artiﬁ-cial Intelligence in Rheumatology. Available at SSRN 5256592.
(https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5256592).
Supplementary materials
Supplementary material associated with this article can be
found, in the online version, at doi:10.1016/j.ero.2025.06.012.
Orcid
Alfredo Madrid-García: http://orcid.org/0000-0002-1591-0467
Diego Benavent: http://orcid.org/0000-0001-9119-5330
Beatriz Merino-Barbancho: http://orcid.org/0000-0001-5070-4178
REFERENCES
[1] Zhang K, Meng X, Yan X, Ji J, Liu J, Xu H, et al. Revolutionizing health care:
the transformative impact of large language models in medicine. J Med Inter-net Res [Internet] 2025;27:e59069 [cited 2025 May 15]: [15 p.]. Available
from: https://www.jmir.org/2025/1/e59069.
[2] Liu F, Zhou H, Gu B, Zou X, Huang J, Wu J, et al. Application of large lan-guage models in medicine. Nat Rev Bioeng 2025;3(6):445–64. doi: 10.1038/
s44222-025-00279-5.
[3] Madrid-García A, Merino-Barbancho B, Rodríguez-Gonzalez A, Fernandez-Gutierrez B, Rodríguez-Rodríguez L, Menasalvas-Ruiz E. Understanding the
role and adoption of artiﬁcial intelligence techniques in rheumatology
research: an in-depth review of the literature. Semin Arthritis Rheum
2023;61:152213 [cited 2025 May 15 ] [24 p.]
Available from:. doi:
10.1016/j.semarthrit.2023.152213. https://www.sciencedirect.com/sci-ence/article/pii/S0049017223000550.
[4] Benavent D, Madrid-García A. Large language models and rheumatology: are
we there yet? Rheumatol Adv Pract 2024:rkae119. doi: 10.1093/rap/
rkae119.
[5] Madrid-García A, Rosales-Rosado Z, Freites-Nu~nez D, Perez-Sancristobal I,
Pato-Cour E, Plasencia-Rodríguez C, et al. Harnessing ChatGPT and GPT-4
for evaluating the rheumatology questions of the Spanish access exam to
154
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---

<!-- Page 9 -->

specialized medical training. Sci Rep 2023;13(1):22129. doi: 10.1038/
s41598-023-49483-6.
[6] Madrid-García A, Benavent D, Merino-Barbancho B, Rosales-Rosado Z,
Merino-Barbancho B, Freites-Nunez D. Optimizing the clinical application of
rheumatology guidelines using large language models: a retrieval-augmented
generation framework integrating ACR and EULAR recommendations. medR-xiv 2025.04.10.25325588 2025 [Preprint] [cited 2025 May 15]: [52 p.].
Available
from:
https://www.medrxiv.org/content/10.1101/
2025.04.10.25325588v2.
[7] Kremer P, Schiebisch H, Lechner F, Haase I, Cirkel L, K€otter I, et al. Compara-tive analysis of large language models and traditional diagnostic decision
support systems for rare rheumatic disease identiﬁcation. EULAR Rheumatol
Open 2025;1(2):51–9. doi: 10.1016/j.ero.2025.04.007.
[8] B€urgisser N, Chalot E, Mehouachi S, Buclin CP, Lauper K, Courvoisier DS,
et al. Large language models for accurate disease detection in electronic
health records: the examples of crystal arthropathies. RMD Open 2024;10:
e005003 [cited 2025 May 15 ] [7 p.]. Available from: https://rmdopen.bmj.
com/content/10/4/e005003.
[9] Nair S, Lushington GH, Purushothaman M, Rubin B, Jupe E, Gattam S. Predic-tion of lupus classiﬁcation criteria via generative AI medical record proﬁling.
BioTech (Basel) 2025;14(1):15. doi: 10.3390/biotech14010015.
[10] Munguía-Realpozo P, Mendoza-Pinto C, Etchegaray-Morales I, Ramírez-Lara
E, Solis-Poblano JC, Mendez-Martínez S, et al. Evaluating large language
models as a supplementary patient information resource on antimalarial use
in systemic lupus erythematosus. Lupus 2025;34(4):374–80. doi: 10.1177/
09612033251324501.
[11] Kim Y, Jeong H, Chen S, Ramírez-Lara E, Solis-Poblano JC, Mendez-Martínez
S, et al. Medical hallucinations in foundation models and their impact on
healthcare. arXiv:2503.05777 2025 [Preprint][cited 2025 May 15]: [95 p.].
Available from: https://arxiv.org/abs/2503.05777.
[12] Mousavi SM, Alghisi S, Riccardi G. DyKnow: dynamically verifying time-sen-sitive factual knowledge in LLMs. arXiv:2404.08700 [Preprint] 2025 [cited
2025 May 15]: [16 p.]. Available from: https://arxiv.org/abs/2404.08700.
[13] Gao Y, Xiong Y, Gao X, Jia K, Pan J, Bi Y, et al. Retrieval-augmented genera-tion for large language models: a survey. arXiv:2312.10997 [Preprint] 2023
[cited 2025 May 15]: [21 p.]. Available from: https://arxiv.org/abs/
2312.10997.
[14] Lewis P, Perez E, Piktus A, Petroni F, Karpukhin V, Goyal N, et al. Retrieval-augmented generation for knowledge-intensive NLP tasks. In: Larochelle H,
Ranzato M, Hadsell R, Balcan MF, Lin H, editors. Advances in Neural Infor-mation Processing Systems 2020. Advances in Neural Information Processing
Systems 33 (NeurIPS 2020). London: Curran Associates, Inc; 2020. p.
339459–74.
[15] McNamara KJ, Marpu RP. Demystifying AI agents: the ﬁnal generation of
intelligence. arXiv:2505.09932 [Preprint] 2025 [cited 2025 May 15]: [10
p.]. Available from: https://arxiv.org/abs/2505.09932.
[16] Ferrag MA, Tihanyi N, Debbah M. From LLM Reasoning to autonomous AI
agents: a comprehensive review. arXiv:2504.19678 [Preprint] 2025 [cited
2025 May 15]: [44 p.]. Available from: https://arxiv.org/abs/2504.19678.
[17] Huang L, Yu W, Ma W, Zhong W, Feng Z, Wang H, et al. A survey on halluci-nation in large language models: principles, taxonomy, challenges, and open
questions. ACM Trans Inf Syst 2025;43(2):1–55. doi: 10.1145/3703155.
[18] Veluwenkamp H, Buijsman S. Design for operator contestability: control over
autonomous systems by introducing defeaters. AI Ethics 2025;5:3699–711.
doi: 10.1007/s43681-025-00657-0.
[19] OpenAI. A practical guide to building agents [Internet]. XX:XX; XXX [updated
XX; cited XX]. Available from: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
[20] Zheng T, Deng Z, Tsang HT, et al. From automation to autonomy: a survey on
large language models in scientiﬁc discovery. arXiv:2505.13259 2025 [Pre-print] 2025 [cited 2025 May 15]: [16 p.]. Available from: https://arxiv.org/
abs/2505.13259.
[21] Gao S, Fang A, Huang Y, Giunchiglia V, Noori A, Schwarz JR, et al. Empower-ing biomedical discovery with AI agents. Cell 2024;187(22):6125–51. doi:
10.1016/j.cell.2024.09.022.
[22] Biswas A, Talukdar W, Scott MR, Acero A. Building agentic AI systems: create
intelligent, autonomous AI agents that can reason, plan, and adapt. 1st ed.
Birmingham UK: Packt Publishing; 2025. p. 3–4.
[23] Schneider J. Generative to agentic AI: survey, conceptualization, and chal-lenges. arXiv:2504.18875 [Preprint] 2025 [cited 2025 May 15]: [54 p.].
Available from: https://arxiv.org/abs/2504.18875.
[24] Wang W, Ma Z, Wang Z, Wu C, Ji J, Chen W, et al. A survey of LLM-based
agents in medicine: how far are we from Baymax? arXiv:2502.11211 [Pre-print] 2025 [cited 2025 May 15]: [14 p.]. Available from: https://arxiv.org/
abs/2502.11211.
[25] Sapkota R, Roumeliotis KI, Karkee M. AI agents vs. agentic AI: a conceptual
taxonomy, applications and challenge. arXiv:2505.10468 [Preprint] 2025
[cited 2025 May 15]: [36 p.]. Available from: https://arxiv.org/abs/
2505.10468.
[26] Barabucci G, Shia V, Chu E, Harack B, Laskowski K, Fu N. Combining multi-ple large language models improves diagnostic accuracy. NEJM AI 2024;1
(11). doi: 10.1056/AIcs2400502.
[27] Kim Y, Park C, Jeong H, Chan YS, Xu X, McDuff D, et al. MDAgents: an adap-tive collaboration of LLMs for medical decision-making. Adv Neural Inf Pro-cess Syst 2024;37:79410–52.
[28] Karunanayake N. Next-generation agentic AI for transforming healthcare. J
Inf Health 2025;2(2):73–83. doi: 10.1016/j.infoh.2025.03.001.
[29] Li H, Pan W, Rajendran S, Zang C, Wang F. TrialGenie: empowering clinical
trial
design with agentic
intelligence
and
real world
data. medRxiv
2025.04.17.25326033 [Preprint] 2025 [cited 2025 May 15]: [34 p.]. Available
from: https://www.medrxiv.org/content/10.1101/2025.04.17.25326033.
[30] Song K, Trotter A, Chen JY. LLM agent swarm for hypothesis-driven drug dis-covery. arXiv:2504.17967 [Preprint] 2025 [cited 2025 May 15]: [15 p.].
Available from: https://arxiv.org/abs/2504.17967.
[31] Zhang G, Song C, Liu L, Wang Q, Li C. TransAgent: dynamizing transcrip-tional
regulation
analysis
via
multi-omics-aware
AI
agent.
bioRxiv
2025.04.27.650826 [Preprint] 2025 [cited 2025 May 15]: [18 p.]. Available
from: https://www.biorxiv.org/content/10.1101/2025.04.27.650826.
[32] Qu Y, Huang K, Cousins H, Johnson WA, Yin D, Shah M, et al. CRISPR-GPT:
an LLM agent for automated design of gene-editing experiments. bioRxiv
2024.04.25.591003 [Preprint] 2024 [Preprint] 2024. [cited 2025 May 15]:
[18
p.].
Available
from:
https://www.biorxiv.org/content/10.1101/
2025.04.27.650826v1.
[33] Sudarshan M, Shih S, Yee E, Yang A, Zou J, Chen C, et al. Agentic LLM work-ﬂows for generating patient-friendly medical reports. arXiv:2408.01112
[Preprint]. 2024 [cited 2025 May 15]: [12 p.]. Available from: https://arxiv.
org/abs/2408.01112.
[34] Zeng F, Lyu Z, Li Q, Li X. Enhancing LLMs for impression generation in radiol-ogy reports through a multi-agent system. arXiv:2412.06828 [Preprint] 2024
[cited 2025 May 15]: [12 p.]. Available from: https://arxiv.org/abs/
2412.06828.
[35] Das R, Maheswari K, Siddiqui S, et al. Improved precision oncology question-answering using agentic LLM. medRxiv 2024.09.20.24314076 [Preprint]
2024 [cited 2025 May 15]: [39 p.]. Available from: https://www.medrxiv.
org/content/10.1101/2024.09.20.24314076.
[36] Chan TK, Dinh N-D. ENTAgents: AI agents for complex knowledge otolaryn-gology. medRxiv 2025.01.01.25319863 [Preprint] 2025 [cited 2025 May
15]: [93 p.]. Available from: https://www.medrxiv.org/content/10.1101/
2025.01.01.25319863.
[37] Centre for Digital Health Interventions. Core −Wearable AI for Rheumatoid
Arthritis Management (WARAM)[Internet]. XX:XX; XXX [updated XX; cited
XX]. Available from: https://www.c4dhi.org/projects/core-wearable-ai-for-rheumatoid-arthritis-management-waram/
[38] Maarseveen TD, Glas HK, Veris-van Dieren J, van den Akker E, Knevel R.
Improving musculoskeletal care with AI enhanced triage through data driven
screening of referral letters. NPJ Digit Med 2025;8(1):98. doi: 10.1038/
s41746-025-01495-4.
[39] Bayala YLT, Zabsonre/Tiendrebeogo WJS, Ouedraogo D-D, Kabore F, Sougue
C, Yameogo AR, et al. Performance of the large language models in African
rheumatology: a diagnostic test accuracy study of ChatGPT-4, Gemini, Copi-lot, and Claude artiﬁcial intelligence. BMC Rheumatol 2025;9(1):54. doi:
10.1186/s41927-025-00512-z.
[40] Creagh AP, Hamy V, Yuan H, Mertes G, Tomlinson R, Chen WH, et al. Digital
health technologies and machine learning augment patient reported out-comes to remotely characterise rheumatoid arthritis. NPJ Digit Med 2024;7
(1):33. doi: 10.1038/s41746-024-01013-y.
[41] Patel D, Raut G, Cheetirala SN, et al. AI agents in modern healthcare: from
foundation to pioneer—a comprehensive review and implementation road-map for impact and integration in clinical settings. 202503.1352 [Preprint]
2025 [cited 2025 May 15]: [27 p.]. Available from: https://www.preprints.
org/manuscript/202503.1352.
[42] Taxter AJ, Natter MD. Using the electronic health record to enhance care in
pediatric rheumatology. Rheumatic Disease Clinics of North America.
2022;48(1):245-58. doi:10.1016/j.rdc.2021.08.004
[43] Chaffer TJ, Charles von Goins II, Okusanya B, Cotlage D, Goldston J. Decen-tralized governance of autonomous AI agents. arXiv:2412.17114 [Preprint]
2025 [cited 2025 May 15]: [23 p.]. Available from: https://arxiv.org/abs/
2412.17114.
[44] Kim J, Shin B, Chung J, Rhu M. The cost of dynamic reasoning: demystify-ing AI agents and test-time scaling from an AI infrastructure perspective.
arXiv:2506.04301 [Preprint] 2025 [cited XXX]: [XX p.]. Available from:
XXX.
[45] Murugesan S. The rise of agentic AI: implications, concerns, and the path for-ward. IEEE Intell Syst 2025;40(2):8–14. doi: 10.1109/MIS.2025.3544940.
155
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---

<!-- Page 10 -->

[46] Gartner. Hype cycle for artiﬁcial intelligence) [Internet]. 2024 [cited 2025
Jul 8]. Available from: https://www.gartner.com/en/articles/hype-cycle-for-artiﬁcial-intelligence.
[47] Ong JCL, Chang SY-H, William W, Butte AJ, Shah NH, Chew LS, et al. Medi-cal ethics of large language models in medicine. NEJM AI 2024;1(7). doi:
10.1056/AIra2400038.
[48] Desai DR, Riedl MO. Responsible AI Agents. arXiv:2502.18359 [Preprint]
2025 [cited 2025 May 15]: [51 p.]. Available from: https://arxiv.org/abs/
2502.18359.
[49] Kolt N. Governing AI Agents. arXiv:2501.07913 [Preprint] 2025 [cited 2025
May 15]: [48 p.]. Available from: https://arxiv.org/abs/2501.07913.
[50] Gabriel I, Manzini A, Keeling G, Hendricks LA, Rieser V, Iqbal H, et al. The
ethics of advanced AI assistants. arXiv:2404.16244 [Preprint] 2024 [cited
2025 May 15]: [273 p.]. Available from: https://arxiv.org/abs/2404.16244.
[51] Ranjan R, Gupta S, Singh SN. Fairness in agentic AI: a uniﬁed framework for
ethical and equitable multi-agent system. arXiv:2502.07254 [Preprint] 2025
[cited 2025 May 15]: [12 p.]. Available from: https://arxiv.org/abs/
2502.07254.
[52] Hammond L, Chan A, Clifton J, Hoelscher-Obermaier J, Khan A, McLean E,
et al. Multi-agent risks from advanced AI. arXiv:2502.14143 [Preprint] 2025
[cited 2025 May 15]: [96 p.]. Available from: https://arxiv.org/abs/
2502.14143.
[53] Liu B, Li X, Zhang J, Wang J, He T, Hong S, et al. Advances and challenges in
foundation agents: from brain-inspired intelligence to evolutionary, collabo-rative, and safe systems. arXiv:2504.01990 [Preprint] 2025 [cited 2025 May
15]: [264 p.]. Available from: https://arxiv.org/abs/2504.01990.
[54] Singh K, Ngu W. Bias-aware agent: enhancing fairness in AI-driven knowl-edge retrieval. Companion Proceedings of the ACM on Web Conference
2025. New York: Association for Computing Machinery;2025; 2025 May 8.
p. 1705–12.
[55] Osogami T. AI agents should be regulated based on the extent of their autono-mous operations. arXiv:2503.04750 [Preprint] 2025 [cited 2025 May 15]:
[22 p.]. Available from: https://arxiv.org/abs/2503.04750.
[56] Cemri M, Pan MZ, Yang S, Agrawal LA, Chopra B, Tiwari R, et al. Why do
multi-agent LLM systems fail? arXiv:2503.13657 [Preprint] 2025 [cited
2025 May 15]: [39 p.]. Available from: https://arxiv.org/abs/2503.13657.
156
A. Madrid-García et al.
EULAR Rheumatology Open 1 (2025) 147−156

---
