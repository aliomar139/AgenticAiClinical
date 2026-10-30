---
title: "From prompt to platform: an agentic AI workflow for healthcare simulation scenario design."
first_author: "Barra FL"
year: 2025
doi: "10.1186/s41077-025-00357-z"
pmid: "40380247"
pmcid: "PMC12085049"
study_type: "Empirical methods study"
source_pdf: "../pdf/S117_Barra_FL_2025_from_prompt_to_platform_an_agentic_ai_workflow_for_healthcare_simulation_scenario_design.pdf"
total_pages: 9
---

# From prompt to platform: an agentic AI workflow for healthcare simulation scenario design.

**Authors:** Barra FL, Rodella G, Costa A  
**Year:** 2025  
**Journal:** Adv Simul (Lond)  
**PMID:** 40380247  
**PMCID:** PMC12085049  
**DOI:** 10.1186/s41077-025-00357-z  
**Source PDF:** [S117_Barra_FL_2025_from_prompt_to_platform_an_agentic_ai_workflow_for_healthcare_simulation_scenario_design.pdf](../pdf/S117_Barra_FL_2025_from_prompt_to_platform_an_agentic_ai_workflow_for_healthcare_simulation_scenario_design.pdf)

---

<!-- Page 1 -->

Barra et al. Advances in Simulation           (2025) 10:29  
https://doi.org/10.1186/s41077-025-00357-z
INNOVATION
Open Access
© The Author(s) 2025. Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which 
permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the 
original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or 
other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line 
to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory 
regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this 
licence, visit http://creativecommons.org/licenses/by/4.0/. The Creative Commons Public Domain Dedication waiver (http://creativecom-mons.org/publicdomain/zero/1.0/) applies to the data made available in this article, unless otherwise stated in a credit line to the data.
From prompt to platform: an agentic AI 
workflow for healthcare simulation scenario 
design
Federico Lorenzo Barra1,2, Giovanna Rodella2, Alessandro Costa2,3, Antonio Scalogna2, Luca Carenzo4*   , 
Alice Monzani2,5 and Francesco Della Corte2 
Abstract 
Healthcare simulation scenario design remains a resource-intensive process, demanding significant time and exper-tise from educators. This article presents an innovative AI-driven agentic workflow for healthcare simulation sce-nario development, bridging technical capability with pedagogical effectiveness. The system evolved from an initial 
ChatGPT-based prototype to a sophisticated platform implementation utilizing multiple specialized AI agents. Each 
agent addresses specific sub-tasks, including objective formulation, patient narrative generation, diagnostic data 
creation, and debriefing point development. The workflow employs advanced AI methodologies including decom-position, prompt chaining, parallelization, retrieval-augmented generation, and iterative refinement, all orchestrated 
through a user-friendly conversational interface. Critical to implementation was the demonstration that healthcare 
professionals with modest technical skills could develop these complex workflows without specialized AI expertise. 
The system ensures consistent adherence to established simulation guidelines, including INACSL Standards of Best 
Practice and ASPiH Standards Framework, while significantly reducing scenario development time by approximately 
70–80%. Designed for broad applicability across diverse clinical settings and learner levels, the workflow incorporates 
multilingual capabilities for global application. Potential pitfalls include the necessity for rigorous review of AI-gener-ated content and awareness of bias in model outputs. Key lessons learned emphasize interdisciplinary collaboration, 
systematic prompt refinement, essential human oversight, and the democratization of AI tools in healthcare educa-tion. This innovation demonstrates how sophisticated agentic AI implementations can transform healthcare simula-tion through enhanced efficiency, consistency, and accessibility without sacrificing pedagogical integrity.
Keywords  Artificial intelligence, AI, Agentic workflow, Scenario design, Healthcare simulation, Automation, N8n, 
ChatGPT, INACSL standards, ASPiH standards
*Correspondence:
Luca Carenzo
luca.carenzo@hunimed.eu
Full list of author information is available at the end of the article

---

<!-- Page 2 -->

Page 2 of 9
Barra et al. Advances in Simulation           (2025) 10:29 
Introduction
The cornerstone of effective healthcare simulation lies 
in meticulously crafted scenarios that provide realistic, 
controlled environments for learners to develop clinical 
skills and practice decision-making [1–3]. Traditionally, 
the creation of these high-fidelity scenarios has been a 
resource-intensive process, demanding significant time 
and expertise from simulation educators. The often-quoted figure of 24 h of preparation for a 10–20 min sce-nario underscores the substantial investment required [1, 
4]. The recent advent of advanced large language mod-els (LLMs), such as ChatGPT, has sparked considerable 
interest in their potential to revolutionize this process 
[5–8]. Early explorations suggest that LLMs can contrib-ute to streamlining scenario development, potentially 
offering insights that conventional methods might miss. 
However, concerns regarding the accuracy, relevance, 
and structural coherence of AI-generated content have 
also been raised, necessitating careful consideration and 
human oversight [9].
This article chronicles the development and implemen-tation of an innovative, AI-powered, agentic workflow 
for healthcare simulation scenario design in SIMNOVA 
Simulation Center in Novara, Italy. The project evolved 
from an initial prototype based on a structured ChatGPT 
interface to a fully automated system leveraging “n8n,” 
a no-code open-source platform. The narrative details 
the development process, the underlying rationale, the 
scope of potential applications, and the critical lessons 
learned. The overarching objective is to provide simula-tion educators with a comprehensive understanding of 
how AI-driven approaches can enhance efficiency and 
consistency in scenario design while ensuring rigorous 
adherence to established best-practice standards.
Aim and objectives
The primary aim of this innovation was to develop an 
AI-powered system capable of significantly reducing the 
time and effort required to create high-quality, stand-ards-compliant healthcare simulation scenarios. This 
reduction in development time was hypothesized to free 
up valuable educator resources, allowing for greater focus 
on learner interaction and debriefing [10].
Beyond simply accelerating the process, the pro-ject aimed to achieve several specific objectives. First, 
the system needed to automate the generation of core 
scenario components, including learning objectives, a 
detailed patient narrative, relevant diagnostic data, and 
comprehensive debriefing points. Second, it was essen-tial that the system’s outputs were consistently aligned 
with established simulation design standards, specifi-cally the INACSL Standards of Best Practice: Simu-lation Design and the ASPiH Standards Framework 
for Simulation-Based Education [11, 12]. Third, user-friendliness was paramount; the workflow needed to be 
accessible to educators with varying levels of technical 
expertise, not requiring specialized programming skills. 
Fourth, the system was designed for adaptability, sup-porting customization for a wide range of clinical settings 
and learner levels, from undergraduate nursing students 
to experienced medical professionals. Fifth, to enhance 
its global applicability, the system incorporated multilin-gual scenario generation capabilities. Finally, the develop-ment process prioritized addressing potential issues of 
factual accuracy, bias in AI outputs, and ethical consider-ations related to intellectual property and patient privacy.
Target group
The primary target group for this innovation encom-passes a broad spectrum of individuals involved in 
healthcare simulation. This includes simulation educa-tors across various disciplines (nursing, medicine, allied 
health professions), simulation center directors and tech-nical staff responsible for scenario implementation, and 
curriculum developers seeking to integrate simulation-based learning into their programs. Furthermore, the 
system is particularly relevant for institutions aiming 
to expand their simulation offerings and for educators 
working in resource-constrained settings where time and 
expertise may be limited. The system’s accessibility aims 
to lower the barrier to entry for those new to simulation 
scenario design, while also providing advanced capabili-ties for experienced simulationists.
Development process
The development of the AI-assisted scenario design sys-tem unfolded in two distinct, yet interconnected, phases 
(Fig. 1).
Phase 1: the initial ChatGPT‑based scenario designer
Initially, we focused on creating what OpenAI refers to 
as GPTs (generalized pre-trained models). These are 
structured, custom, interactive interfaces powered by 
ChatGPT (OpenAI, USA), tailored for specific tasks or 
topics [13]. This implementation took the concrete form 
of a publicly accessible custom GPT titled “Scenario 
Designer,” [14] (Fig. 1a) specifically trained with compre-hensive simulation scenario templates and specialized 
materials for healthcare simulation scenario creation. 
Rather than relying on free-form interaction with the 
LLM, this customized application guided users through a 
methodically structured series of prompts, systematically 
eliciting key parameters such as the clinical case type, tar-get learner demographic, and specific learning objectives.
This structured approach, informed by established 
scenario design principles [11, 12], ensured that the

---

<!-- Page 3 -->

Page 3 of 9
Barra et al. Advances in Simulation           (2025) 10:29 
	
AI-generated content adhered to standardized formats 
and comprehensively addressed all critical elements 
required for effective simulation scenarios. The system 
sequentially generated a short text for each discrete sec-tion of the scenario, allowing educators to review and 
refine the AI’s output at each developmental stage. This 
iterative process proved crucial for maintaining rigorous 
human oversight and ensuring clinical and pedagogical 
accuracy.
The Custom GPT underwent significant evolution in 
December 2024 when it was enhanced to leverage Chat-GPT’s Canvas functionality [15]. This technical advance-ment enabled users to modify the scenario structure 
directly within the web interface, facilitating a more 
dynamic and responsive design process. The Canvas 
implementation allowed for real-time visualization and 
manipulation of the scenario framework, enhancing user 
engagement and streamlining the refinement process.
Throughout development, simulation educators served 
as key informants and stakeholders, providing feedback 
and modifying the system prompt and template’s struc-ture and the quality of the AI-generated content. This 
collaborative approach ensured that the technological 
implementation remained firmly grounded in evidence-based simulation pedagogy. The phase was conceptually 
anchored in the understanding that LLMs could signifi-cantly accelerate the drafting of scenario components, 
effectively reducing development time and allowing edu-cators to allocate their expertise toward refining the sce-nario’s nuances and critical pedagogical aspects [10].
Fig. 1  Evolution from ChatGPT-based prototype to agentic AI workflow. a Initial ChatGPT-based scenario designer. A structured, custom interface 
powered by ChatGPT, specifically trained with simulation content and scenario templates. Educators interact with the AI via a chat-based interface 
within the ChatGPT platform, guiding the model through a series of prompts to generate scenario elements. The LLM generates an editable 
Canvas that allows users’ refinements and finalization. Limitations are text-based outputs, limited knowledge retrieval, and lack the capacity 
for external system integration or automated visual aid generation. b Advanced agentic workflow in n8n. Featuring an AI agent that autonomously 
makes decisions (research context, create scenario) and takes actions without constant human oversight. Educators still interact with the system 
via a chat-like interface but with greatly expanded accessibility. This interaction can occur through various channels, including local or web-based 
pages and mainstream messaging systems. The knowledge is an unlimited vector database, utilizes diverse tools, and seamlessly integrates external 
APIs. The key action is the generation of formatted files containing the complete simulation scenario and supplementary materials, such as arterial 
blood gases (ABGs), lab exam results, and imaging findings, delivered directly to the user, that has the task to review the material and finalize 
the scenario

---

<!-- Page 4 -->

Page 4 of 9
Barra et al. Advances in Simulation           (2025) 10:29 
Despite its advantages, this implementation demon-strated several inherent limitations. First, the system 
remained entirely contained within the ChatGPT envi-ronment, restricting its integration with external systems 
and workflows, and limiting its content knowledge to a 
maximum of 12 documents. Second, it relied exclusively 
on the OpenAI models, preventing exploration of alter-native LLM architectures potentially better suited for 
specific aspects of scenario design. Third, the system 
lacked connectivity with document creation tools, neces-sitating manual export and formatting of generated con-tent. Finally, its outputs were limited to text, precluding 
the automatic generation of visual elements that could 
enhance scenario fidelity and learner engagement.
Phase 2: from chatbot to agent: building an AI workflow 
with n8n
These limitations ultimately necessitated the transi-tion from a guided chatbot interaction to a fully agentic 
AI workflow. An AI agent, in this context, represents an 
autonomous system capable of perceiving its environ-ment, making independent decisions, and taking actions 
to accomplish specific objectives without constant 
human intervention. Unlike conventional chatbots that 
primarily respond to direct prompts within a single con-versation, agents can maintain persistent state, execute 
sequences of operations across multiple systems, and 
adaptively respond to changing conditions over time. 
This agentic approach enables a significant expansion of 
functionality, allowing the AI to perform complex tasks 
such as accessing databases, triggering simulations, eval-uating outcomes, and coordinating multiple informa-tion streams, all while maintaining coherence within the 
overarching workflow framework. An automated agentic 
workflow with AI large language models (LLMs) consti-tutes a structured sequence of processes where LLMs 
function as integral components within a broader orches-trated system. Such workflows systematically coordinate 
the execution of predefined tasks, leveraging LLMs’ lin-guistic and reasoning capabilities at strategic intervention 
points while maintaining procedural consistency through 
formalized data pathways. These workflows enable the 
creation of robust systems capable of processing informa-tion, making determinations, and initiating subsequent 
actions according to predetermined logical frameworks 
without requiring continuous human oversight for rou-tine operational decisions.
The n8n platform (n8n Software, Germany) was 
selected for several critical reasons that aligned with the 
project’s objectives and constraints. First, its open-source 
nature eliminated licensing costs and provided full trans-parency into the workflow’s operations. Second, its ability 
to self-host offered simulation centers complete control 
over their data and infrastructure, addressing poten-tial privacy concerns when working with sensitive clini-cal scenarios. Third, n8n’s flexibility in integrating with 
diverse LLM providers (including OpenAI, Anthropic, 
Google and others) prevented vendor lock-in and allowed 
for adaptation as new models emerged.
A critical aspect of this phase was that the entire 
development process was executed by the lead author, a 
Critical Care physician and Healthcare Simulation Edu-cator with basic coding knowledge but no specialized 
AI expertise. This approach demonstrated that health-care simulation educators with modest technical skills 
can successfully implement sophisticated AI workflows 
without requiring dedicated AI specialists or software 
engineers. This democratization of AI implementation 
is particularly significant for simulation centers operat-ing with limited technical resources but possessing moti-vated staff willing to explore innovative approaches.
The workflow leverages a strategic combination of AI 
models to optimize both performance and cost-effective-ness. The system primarily utilizes GPT-4o for tool-call-ing agents that require specialized capabilities, Gemini 
2.0 Flash and Pro for the main workflow components due 
to their extensive context token capacity and cost-free 
availability (significantly reducing operational expenses), 
and Anthropic Claude 3.7 Sonnet for reviewing and final 
editing to ensure high-quality outputs. This thoughtful 
model selection exemplifies how simulation centers can 
implement sophisticated AI workflows while managing 
costs effectively. The authors also tested a complete local 
LLMs system powered by Qwen QWQ 32B (Alibaba, 
China) and Mistral Small 3 (Mistral AI, France), achiev-ing similar results but noting longer execution times due 
to hardware limitations (Apple Mac Mini M4Pro with 
32GB RAM).
Technical performance metrics demonstrate the sys-tem’s efficiency, with an average processing time of 4.5 
min across 50 test runs. The workflow supports com-prehensive multilingual output capabilities, enabling 
global application across diverse educational contexts. At 
SIMNOVA Simulation Center, the system has been cus-tomized to incorporate institutional branding elements, 
including logos and structured document templates, fur-ther enhancing the professional quality of the generated 
materials.
Agentic workflow structure (n8n implementation)
The agentic workflow within n8n was designed to mimic 
the structure of a complex, multi-step reasoning process, 
drawing heavily on principles of agent-based AI systems 
[16].
The core concepts employed include the following:

---

<!-- Page 5 -->

Page 5 of 9
Barra et al. Advances in Simulation           (2025) 10:29 
	
•	 Decomposition (sub-agents): The overall task of 
scenario generation was broken down into a series 
of smaller, more manageable sub-tasks. Each sub-task was handled by a dedicated agent, imple-mented as a separate node or set of nodes within 
the n8n workflow. This hierarchical decomposition 
allowed higher-level agents to orchestrate lower-level, specialized agents, ensuring that each com-ponent of the scenario received focused attention.
•	 Prompt chaining (sequential execution with con-text passing): The workflow utilized prompt chain-ing extensively, where the output of one agent 
became part of the input prompt for the subse-quent agent. This ensured that each agent had the 
necessary context from previous steps. This serial 
prompt chaining created a coherent progression of 
scenario elements.
•	 Parallelization (concurrent execution): Where 
appropriate, agents were executed in parallel to 
improve efficiency. For example, agents responsi-ble for generating “roles and resources” and “brief-ing, debriefing, references” could operate concur-rently, as they both depended on common inputs 
but were independent of each other. This parallel 
execution significantly reduced the overall pro-cessing time.
•	 Retrieval-augmented generation (RAG): The ini-tial interaction agent utilized RAG to access and 
incorporate information from various knowledge 
sources, including a vector database populated 
with healthcare simulation textbooks, direct search 
capabilities for PubMed and Semantic Scholar, and 
guidelines repositories for specific clinical scenar-ios. This enhanced the factual accuracy and rele-vance of the generated content.
•	 Tool use (external API calls and data transforma-tions): The workflow leveraged n8n’s ability to 
integrate with external APIs to perform tasks such 
as retrieving relevant research articles, generat-ing text with LLMs, validating data formats, con-verting data between formats, and sending emails. 
This integration capability expanded the system’s 
functionality beyond what a standalone LLM could 
achieve.
•	 Iterative refinement (reviewer agent and feedback 
loop): A dedicated “reviewer” agent was included 
in the workflow to assess the output of the scenario 
generation process for adherence to the user’s ini-tial query and established simulation best-practice 
standards. This provided a crucial layer of quality 
control and allowed for potential automated refine-ment before the final output was presented to the 
user.
Detailed workflow steps and agent interactions
The agentic workflow (Figs. 1b and 2) was built to oper-ate through a conversational interface resembling famil-iar chat experiences, ensuring that end users were not 
confronted with complex coding interfaces or techni-cal barriers. The core of the system was an initial agent 
with advanced retrieval-augmented generation (RAG) 
capabilities and access to specialized tools, serving as 
the front-end interface. A typical interaction began with 
the educator providing basic scenario requirements, 
providing comprehensive simulation parameters includ-ing title, main problem/diagnosis, target learner group, 
SimZone classification [17], simulated location, specific 
learning objectives, required key actions, detailed patient 
characteristics, preferred language output. This agent 
performed RAG, searching relevant databases and syn-thesizing findings into a comprehensive Research Output 
parameter that informed subsequent workflow processes. 
Once the educator reviewed and confirmed the param-eters and the researched content, the system activated 
the specialized Scenario Designer n8n workflow, which 
orchestrated a network of interconnected AI agents:
1.	 Scenario outline and objectives agent: This agent 
received the user’s query parameters and the 
Research Output, generating a structured JSON 
object containing key elements like scenario title, 
description, needs assessment, learning objectives, 
and scenario classification metadata. The agent 
explicitly referenced ASPiH core values and curricu-lum mapping, ensuring alignment with established 
standards.
2.	 Roles and resources agent: This component gener-ated a detailed specification of the roles required and 
the physical resources needed for the scenario.
3.	 Scenario patient and briefings creation: This agent 
generated structured briefings (faculty script, pre-briefing, briefing) and a detailed patient profile.
4.	 Scenario states agent: This component generated a 
structured description of the scenario states, includ-ing detailed physiological parameters, transitions 
between states, and resources required at each stage. 
The agent incorporated extensive guidance on trigger 
mechanisms (both time-based and action-based) and 
adhered to realistic clinical progressions.
5.	 Educational content agent: This agent focused on 
generating the pedagogical elements of the scenario, 
including desired actions for learners and facilitators, 
debriefing points, and relevant teaching notes and 
references.
6.	 Reviewer agent: Acting as a quality control mecha-nism, this agent assessed the combined output for 
adherence to the user’s initial query, consistency with

---

<!-- Page 6 -->

Page 6 of 9
Barra et al. Advances in Simulation           (2025) 10:29 
simulation best-practice standards, clinical accuracy, 
completeness, and coherence. This feedback could 
either trigger refinements or be presented to the user 
as part of the final output.
7.	 Editor agent: This final component received all JSON 
data and formatted it into HTML, subsequently con-verted to PDF for easy distribution and printing.
Fig. 2  Agentic workflow for scenario generation with user feedback loop. This figure illustrates the detailed structure of the agentic AI workflow 
implemented in n8n for healthcare simulation scenario design. The process begins with an input comprising “user parameters + research output,” 
derived from the initial interaction agent’s retrieval-augmented generation (RAG) process. This input is fed into a sequence of specialized LLM 
agents (LLM 1 through LLM 7), each responsible for a specific sub-task of scenario generation (decomposition-sub-agent task). Prompt chaining 
ensures that the output of each agent informs the subsequent agent’s input, maintaining contextual coherence. The workflow demonstrates 
parallelization, where three separate agentic workflows generate supplementary materials (ABGs, Lab Exams, Imaging) concurrently with the main 
scenario components. An iterative refinement loop, involving a “scenario reviewer” agent (LLM 6) and a “scenario editor” agent (LLM 7), ensures 
quality control and formatting. The “final output” (complete scenario + supplement materials) is then presented back to the user for review, editing, 
and final approval before implementation in simulation-based education

---

<!-- Page 7 -->

Page 7 of 9
Barra et al. Advances in Simulation           (2025) 10:29 
	
In parallel with the main workflow, supplemental mate-rial creation agents generated realistic clinical docu-ments (e.g., arterial blood gas results, imaging findings, 
laboratory test results) based on the patient’s condition 
and progression defined in the scenario states. Finally, 
an assembly process combined the outputs from various 
agents into a single, cohesive document, which was then 
delivered to the user’s email address.
The entire workflow represented a sophisticated 
orchestration of AI agents, each with specialized respon-sibilities yet working in concert to produce a compre-hensive, standards-compliant simulation scenario. This 
approach not only accelerated the scenario creation pro-cess but also enhanced consistency and adherence to 
established guidelines.
Scope of innovation’s potential application
The AI-driven scenario design workflow possesses a 
broad scope of potential application within the field of 
healthcare simulation. The system’s versatility allows it 
to be adapted to a wide range of clinical settings, includ-ing, but not limited to, emergency medicine, critical care, 
obstetrics, pediatrics, and mental health. Furthermore, it 
can be customized to suit different learner levels, ranging 
from undergraduate students to experienced healthcare 
professionals, by adjusting the complexity of the clinical 
presentation and the expected level of performance.
The system’s design facilitates the tailoring of sce-narios to specific learning objectives, encompassing 
clinical skills acquisition, teamwork and communica-tion training, and clinical decision-making practice. The 
inclusion of multilingual output capabilities signifi-cantly expands the system’s reach, making it applicable 
in diverse educational contexts across the globe. The 
workflow also facilitates the rapid generation of scenario 
variations, allowing educators to create multiple ver-sions of a scenario with differing patient presentations, 
complications, or resource availability. This capability is 
particularly valuable for research purposes, enabling con-trolled comparisons of different pedagogical approaches. 
The generated scenarios can be used in simulation with 
standardized patients, and within environments such 
as hospital wards, simulation centers, and community 
settings.
Instructions for implementation and use
Implementing and utilizing this innovation requires 
a series of straightforward steps. First, access to the 
n8n platform is necessary, either through a self-hosted 
instance or a cloud-based subscription. The pre-built 
scenario design workflow can then be imported into the 
n8n environment. API keys for the required AI models, 
such as OpenAI’s GPT models, Anthropic’s Claude, and 
Google’s Gemini models, must be obtained and config-ured within the n8n workflow.
To generate a scenario, educators provide a clear 
and concise brief, specifying the clinical topic, tar-get learner level, learning objectives, and any specific 
requirements or constraints. The workflow is then exe-cuted within n8n, triggering the sequence of AI agent 
actions. Critically, after the workflow completes, a thor-ough review and refinement of the AI-generated sce-nario by a subject matter expert is essential. This step 
ensures the accuracy, realism, and pedagogical sound-ness of the scenario before it is used with learners. 
Finally, the finalized scenario can be implemented in 
simulation-based education activities.
For simulation centers with sufficient computa-tional resources, the system can be configured to use 
locally-hosted, smaller LLMs rather than commercial 
API services. This option reduces ongoing operational 
costs and addresses potential data privacy concerns, 
making the system more accessible to resource-con-strained institutions. The implementation typically 
requires modest technical skills comparable to those of 
a simulation technician or educator with basic coding 
experience.
Potential pitfalls and workarounds
While the AI-driven workflow offers significant advan-tages, several potential pitfalls must be acknowledged 
and addressed. A primary concern is the potential for 
inaccuracies in the AI-generated content. LLMs, while 
powerful, do not possess true understanding and may 
occasionally produce information that is factually 
incorrect or clinically inappropriate. To mitigate this 
risk, a rigorous review process involving subject matter 
experts is crucial.
Another potential issue is bias in the AI model’s out-puts, reflecting biases present in the training data. To 
address this, prompts were designed to encourage 
diverse and equitable representation, and the outputs 
are reviewed for inclusivity. Technical issues with the 
n8n platform or the AI models themselves may also 
arise, necessitating backup plans and access to techni-cal support. For centers using self-hosted LLMs, addi-tional challenges may include managing computational 
resources and maintaining model updates. These can be 
addressed through careful infrastructure planning and 
establishing regular update protocols. The initial learn-ing curve for configuring n8n workflows might also 
present a barrier, though this can be mitigated by pro-viding detailed documentation and establishing peer 
support networks among simulation centers imple-menting similar systems.

---

<!-- Page 8 -->

Page 8 of 9
Barra et al. Advances in Simulation           (2025) 10:29 
Resources needed and cost estimation
The resources required for implementation include 
access to the n8n platform, which may involve costs 
depending on the chosen deployment option (self-hosted 
or cloud-based). API access to the chosen AI models 
also incurs costs, which are dependent on usage and the 
specific provider’s pricing structure. For centers opting 
for self-hosted n8n and local LLMs, initial costs would 
include server hardware with sufficient computational 
capacity, particularly if running multiple concurrent 
workflows.
A precise cost estimation is challenging, as it is highly 
dependent on usage patterns and specific pricing plans. 
However, it is important to consider the potential cost 
savings resulting from the significant reduction in sce-nario development time, which may offset the direct 
costs of the platform and API access. By our preliminary 
estimations, the system reduces scenario development 
time by approximately 70–80%, translating to substan-tial labor cost savings for simulation centers regularly 
producing new scenarios. This aligns with the find-ings by the University of Toronto’s pilot program, which 
showed reduced scenario development time by 73% while 
maintaining 92% clinical accuracy compared to human-authored cases when using AI as an aid to writing [18].
The self-hosted approach with local LLMs offers the 
most cost-effective long-term solution for centers with 
frequent scenario development needs, as it eliminates 
ongoing API fees. However, this approach requires 
greater initial investment in hardware and technical con-figuration. For centers with occasional scenario develop-ment needs, the cloud-based approach with commercial 
API services may offer a more flexible, pay-as-you-go 
solution.
The strategic use of different AI models in our imple-mentation demonstrates how costs can be managed 
effectively. By utilizing Gemini 2.0 models (which are 
currently free to use) for the main workflow components 
while reserving premium models like GPT-4o and Claude 
3.5 for specialized tasks requiring their unique capabili-ties, the system achieves cost optimization without com-promising quality.
Lessons learned
The development and implementation of this AI-assisted 
scenario design workflow yielded several valuable les-sons. The importance of interdisciplinary collaboration 
between simulation experts and individuals with techni-cal aptitude was paramount, though we demonstrated 
that specialized AI expertise is not a prerequisite for suc-cessful implementation. The iterative process of refin-ing AI prompts and workflow logic proved crucial for 
optimizing the quality and accuracy of the outputs. The 
project reinforced the essential role of human oversight 
in AI-assisted processes, emphasizing that AI should be 
viewed as a powerful tool, not a replacement for human 
expertise. The need for user training became evident, as 
educators require guidance on how to effectively interact 
with the AI tool and interpret its outputs. Ethical consid-erations, particularly regarding accuracy, bias, and intel-lectual property, required careful attention throughout 
the development process. Finally, the process of creating 
the AI workflow unexpectedly led to a deeper under-standing of our own scenario design practices, forcing us 
to make our implicit knowledge explicit and transferable.
Perhaps most significantly, the project demonstrated 
that sophisticated AI implementations in healthcare 
simulation are within reach of motivated clinicians and 
educators without requiring specialized technical exper-tise or external consultants. This realization has profound 
implications for the democratization of AI tools within 
healthcare education, potentially accelerating innovation 
and adoption across diverse settings and resource levels.
Abbreviations
AI	
Artificial intelligence
ASPiH	
Association for Simulated Practice in Healthcare
INACSL	
International Nursing Association for Clinical Simulation and 
Learning
LLM	
Large Language Model
RAG​	
Retrieval-augmented generation
SMART​	
Specific, measurable, attainable, relevant, timely
Acknowledgements
Not applicable
Authors’ contributions
FLB and GR conceived the initial idea, FLB developed the ChatGPT prototype 
and the n8n workflow. FLB and GR contributed to the pedagogical framework 
and agentic workflow architecture and features. AS, LC, AC, AM and FDC pro-vided feedback and beta-testing. All authors contributed to the manuscript 
writing and review.
Funding
This project received no external funding.
Data availability
No datasets were generated or analysed during the current study.
Declarations
Ethics approval and consent to participate
Not applicable. This article describes the development of a software tool and 
does not involve human participants, human data, or human tissue.
Consent for publication
Not applicable. This manuscript does not contain data from any individual 
person.
Competing interests
The authors declare no competing interests.
Author details
1 Department of Anesthesiology and Intensive Care Medicine, Azienda 
Ospedaliero-Universitaria “Maggiore Della Carità”, Novara, Italy.

---

<!-- Page 9 -->

Page 9 of 9
Barra et al. Advances in Simulation           (2025) 10:29 
	
2 SIMNOVA-Interdepartmental Center for Innovative Learning and Simulation 
in Medicine and Allied Health Professions, University of Piemonte Orientale, 
Novara, Italy. 3 Department of Anesthesiology and Intensive Care Medicine, 
Presidio Ospedaliero SS. Trinità, ASL 13, Borgomanero, Italy. 4 Department 
of Anesthesia and Intensive Care Medicine, IRCCS Humanitas Research 
Hospital, Rozzano, Italy. 5 Division of Pediatrics, Department of Health Sciences, 
University of Piemonte Orientale, Novara, Italy. 
Received: 16 March 2025   Accepted: 11 May 2025
References
	1.	
Bambini D. Writing a simulation scenario: a step-by-step guide. AACN Adv 
Crit Care. 2016;27(1):62–70. https://​doi.​org/​10.​4037/​aacna​cc201​6986.
	2.	
Elendu C, Amaechi DC, Okatta AU, Amaechi EC, Elendu TC, Ezeh CP, et al. 
The impact of simulation-based training in medical education: a review. 
Medicine. 2024;103(27):e38813. https://​doi.​org/​10.​1097/​MD.​00000​00000​
038813.
	3.	
Lamé G, Dixon-Woods M. Using clinical simulation to study how to 
improve quality and safety in healthcare. BMJ Simul Technol Enhanced 
Learning. 2020;6(2):87–94. https://​doi.​org/​10.​1136/​bmjst​el-​2018-​000370.
	4.	
Saleem M, Khan Z. Healthcare simulation: an effective way of learning in 
health care. Pakistan J Med Sci. 2023;39(4):1185–90. https://​doi.​org/​10.​
12669/​pjms.​39.4.​7145.
	5.	
Hamilton A. Artificial intelligence and healthcare simulation: the shifting 
landscape of medical education. Cureus. 2024;16(5):e59747. https://​doi.​
org/​10.​7759/​cureus.​59747.
	6.	
Harder N. Using ChatGPT in simulation design: what can (or should) it 
do for you? Clin Simul Nurs. 2023;78:A1–2. https://​doi.​org/​10.​1016/j.​ecns.​
2023.​02.​011.
	7.	
Xu T, Weng H, Liu F, Yang L, Luo Y, Ding Z, et al. Current status of ChatGPT 
use in medical education: potentials, challenges, and strategies. J Med 
Internet Res. 2024;26:e57896. https://​doi.​org/​10.​2196/​57896.
	8.	
Barra FL, Costa A, Rodella G, Semeraro F, Carenzo L. Shaping the future 
of simulator interactions: the role of ChatGPT’s Advanced Voice Mode. 
Resuscitation. 2024;110452. https://​doi.​org/​10.​1016/j.​resus​citat​ion.​2024.​
110452.
	9.	
Aljamaan F, Temsah M-H, Altamimi I, Al-Eyadhy A, Jamal A, Alhasan K, 
et al. Reference hallucination score for medical artificial intelligence chat-bots: development and usability study. JMIR Med Inform. 2024;12:e54345. 
https://​doi.​org/​10.​2196/​54345.
	10.	 Rodgers DL, Needler M, Robinson A, Barnes R, Brosche T, Hernandez 
J, et al. Artificial intelligence and the simulationists. Simul Healthcare. 
2023;18(6):395–9. https://​doi.​org/​10.​1097/​SIH.​00000​00000​000747.
	11.	 INACSL standards of best practice. simulationsm simulation design. Clin 
Simul Nurs. 2016;12:S5–12. https://​doi.​org/​10.​1016/j.​ecns.​2016.​09.​005.
	12.	 ASPiH standards 2023–ASPiH. https://​aspih.​org.​uk/​stand​ards-2/. Accessed 
9 Mar 2025.
	13.	 Masters K, Benjamin J, Agrawal A, MacNeill H, Pillow MT, Mehta N. Twelve 
tips on creating and using custom GPTs to enhance health professions 
education. Med Teach. 2024;46(6):752–6. https://​doi.​org/​10.​1080/​01421​
59X.​2024.​23053​65.
	14.	 Barra FL. ChatGPT [GPT]. Scenario designer. https://​chatg​pt.​com/g/​g-​
9FFaq​AL3L-​scena​rio-​desig​ner. Accessed 10 Mar 2025.
	15.	 Introducing canvas. https://​openai.​com/​index/​intro​ducing-​canvas/. 
Accessed 9 Mar 2025.
	16.	 Building effective AI agents | anthropic. https://​www.​anthr​opic.​com/​
engin​eering/​build​ing-​effec​tive-​agents. Accessed 10 Mar 2025
	17.	 Roussin CJ, Weinstock P. SimZones: an organizational innovation for 
simulation programs and centers. Acad Med. 2017;92(8):1114. https://​doi.​
org/​10.​1097/​ACM.​00000​00000​001746.
	18.	 Sumpter S. Automated generation of high-quality medical simulation 
scenarios through integration of semi-structured data and large lan-guage models. Published online May 6, 2024. https://​doi.​org/​10.​48550/​
arXiv.​2404.​19713.
Publisher’s Note
Springer Nature remains neutral with regard to jurisdictional claims in pub-lished maps and institutional affiliations.

---
