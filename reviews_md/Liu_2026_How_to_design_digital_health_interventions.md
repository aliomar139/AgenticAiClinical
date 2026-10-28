---
title: "How to design digital health interventions with artificial intelligence: A scoping review"
first_author: "Liu"
year: 2026
doi: "10.1177/20552076261490346"
study_type: "Scoping Review"
source_pdf: "Liu_2026_How_to_design_digital_health_interventions.pdf"
total_pages: 12
---

# How to design digital health interventions with artificial intelligence: A scoping review

**Authors/First Author:** Liu  
**Year:** 2026  
**Study Type:** Scoping Review  
**DOI / Identifier:** 10.1177/20552076261490346  
**Original PDF:** `Liu_2026_How_to_design_digital_health_interventions.pdf` (12 pages)

---


<!-- Page 1 -->

Security, safety, and ethics of AI-driven innovations for digital health - Review article


### DIGITAL HEALTH


Volume 12: 1–12 © The Author(s) 2026 Article reuse guidelines: sagepub.com/journals-permissions DOI: 10.1177/20552076261490346 journals.sagepub.com/home/dhj How to design digital health interventions with artificial intelligence: A scoping review Shuimei Liu, SJD, JD1,* and L. Raymond Guo, PhD, MA, MS2,*


### Abstract


Objectives:Digital health interventions often struggle to scale due to rigid, resource-intensive design methods. A shift is underway toward evaluating AI-as-Agent, a dynamic partner in the design process, rather than a static clinical product. This systematic scoping review maps the landscape of generative digital health design and its impact on healthcare transformation.Methods:Following PRISMA-ScR guidelines, we searched PubMed, IEEE Xplore, and ACM Digital Library (2020– 2025) for studies utilizing AI tools to actively support the design, development, or evaluation of digital health artifacts with human-in-the-loop validation.Results:Twenty-one studies met inclusion criteria. We identified distinct design roles for AI: Creator, Facilitator, Co-Designer, Tester, and Evaluator. Results indicate AI shows potential to mitigate critical design risks: synthetic data enables pre-clinical risk abatement; generative co-design fosters epistemic agency and patient inclusivity; and automated workflow analysis reduces clinician cognitive load. Based on these findings, we propose the AGENT Framework (Algorithmic Simulation, Generative Co-Design, Embedded Guardrails, Next-Best-Action, Tracked Evolution).Conclusions: AI is evolving into a collaborative design partner capable of enhancing the equity, scalability, and safety of digital health interventions. The AGENT framework offers a structured roadmap for stakeholders to integrate AI into the innovation lifecycle.


### Keywords


generative AI, digital health, systems design, health informatics, patient empowerment, human-in-the-loop Received: 17 March 2026; Revised: 24 August 2026; Accepted: 26 August 2026


### Introduction


The digitalization of healthcare has long promised to bridge critical gaps in accessibility, equity, and precision medicine. Yet, despite decades of investment, a persistent implementation gap remains: digital health interventions frequently suffer from low engagement, high attrition, and a failure to adapt to the heterogeneous, intersectional needs of diverse patient populations.1,2Historically, this failure has been attributed to the limitations of the artifact itself; the app, the dashboard, or the clinical decision support algorithm. Consequently, the vast majority of health informatics research has focused on evaluating AI-as-Product: rigorously assessing the diagnostic accuracy, clinical efficacy, and algorithmic fairness of finished tools.3,4 However, the growing accessibility of advanced machine learning and AI capabilities is driving a structural shift in how digital health tools are developed. The rapid proliferation of Generative Artificial Intelligence (GenAI), Large Language 1School of Juridical Science, China University of Political Science and Law, Beijing, China 2School of Pharmacy, West Virginia University, Morgantown, WV, USA *Both authors contributed equally Corresponding author: L. Raymond Guo, PhD, MA, MS, School of Pharmacy, West Virginia University, 1120I Health Sciences Center North, 64 Medical Center Dr., Morgantown, WV 26506, USA. Email: lei.guo@hsc.wvu.edu Creative Commons Non Commercial CC BY-NC: This article is distributed under the terms of the Creative Commons Attribution-NonCommercial 4.0 License (https://creativecommons.org/licenses/by-nc/4.0/) which permits non-commercial use, reproduction and distribution of the work without further permission provided the original work is attributed as specified on the SAGE and Open Access pages (https://us.sagepub.com/en-us/nam/open-access-at-sage).

---

<!-- Page 2 -->

Models (LLMs), and synthetic data simulators is fundamentally altering not just what we build, but how we build it.5We are witnessing the transition to AI-as-Agent (or AI-as-Process): a dynamic, intelligent partner that actively participates in the design, prototyping, and validation of health interventions.6From generating synthetic patient cohorts to crash test privacy- preserving architectures,7to co-creating culturally adaptive health content with marginalized communities in real-time,8AI is moving upstream in the innovation lifecycle to directly foster digital patient empowerment. This shift presents a critical epistemic and methodological challenge for the field of medical informatics. While we possess robust frameworks for evaluating the clinical safety of a deployed AI model (e.g., CONSORT-AI, SPIRIT-AI),9,10we lack a rigorous scientific understanding of the AI-augmented design process itself. If AI agents are now effectively designing our health tools, how do we audit their influence on the final product to ensure reproducibility and transparency? Does the use of GenAI to accelerate prototyping simply accelerate the encoding of historical biases, or does it offer a novel mechanism for decolonial design by lowering the technical barrier to entry for local stakeholders?11The risk is that without a structured methodological framework, the integration of AI into design will remain ad-hoc and opaque, causing potentially harm, and threatening the scientific rigor of digital health interventions. To date, there is a lack of systematic reviews that have comprehensively mapped the methodological landscape of what we term generative digital health design. Existing literature remains siloed, focusing either on the efficacy of specific technologies (e.g., chatbots) or broad ethical principles, without examining the operational workflows that integrate AI into the design loop.12–16There is a lack of evidence regarding the process outcomes of this integration: specifically, how AI functions and what impact it has on the cognitive and task load of designers, the epistemic agency of patients, and the pre- clinical risk abatement of safety-critical systems. To address this gap, this systematic scoping review maps the emerging roles of AI as a design partner in digital health. Synthesizing these findings, we propose a practical framework that offers a prescriptive roadmap for integrating AI agents into the full lifecycle of health informatics, shifting the paradigm from static automation to dynamic, collaborative augmentation.


### Methods



### Study design and protocol


To rigorously map the emerging landscape of AI-driven design methodologies, we conducted a systematic scoping review. This methodological approach was selected over a traditional systematic review because our primary objective was to clarify key concepts (i.e., the functional roles of AI in design) and identify gaps in the existing evidence base, rather than to synthesize quantitative estimates of intervention efficacy. The review protocol was developed a priori to ensure reproducibility and adhered strictly to the Preferred Reporting Items for Systematic Reviews and Meta-Analyses extension for Scoping Reviews (PRISMA-ScR) checklist. As PROSPERO currently does not accept registrations for scoping reviews without direct health-related outcomes, this protocol was not registered on the platform.


### Search strategy and data sources


We implemented a comprehensive, multi-disciplinary search strategy designed to capture the intersection of clinical informatics, human-computer interaction (HCI), and software engineering. We searched three primary electronic databases: ACM Digital Library (to capture HCI and design-focused literature), IEEE Xplore (to capture technical and engineering literature), and PubMed (to capture biomedical and clinical literature). The study period for this scoping review, and the corresponding limit applied to the literature search, spanned January 1, 2020, to September 30, 2025. This specific timeframe was selected to capture the inflection point associated with the proliferation of Large Language Models (LLMs) and accessible Generative AI tools (e.g., GPT-3, ChatGPT), which have fundamentally altered prototyping workflows. The search query was constructed using three conceptual blocks combined via Boolean operators: 1. AI Technologies: (“Generative AI” OR “GenAI” OR “Large Language Models” OR “LLM” OR “GPT” OR “Machine Learning” OR “Synthetic Data” OR “Natural Language Processing”) 2. Design Methodologies: AND (“Co-design” OR “Prototyping” OR “Participatory Design” OR “User-Centered Design” OR “Human-in-the-Loop” OR “Requirements Engineering”) 3. Domain: AND (“Digital Health” OR “mHealth” OR “eHealth” OR “Mobile Applications” OR “Telemedicine” OR “Telehealth”) 2 DIGITAL HEALTH 12

---

<!-- Page 3 -->

To minimize false positives, we applied a NOT filter for hardware-centric terms (e.g., “Robotics,” “Exoskeletons,” “Surgical Systems”) in the engineering databases, ensuring the review remained focused on software-based digital health interventions.


### Inclusion criteria


Studies were included if they met the following criteria: 1. AI as a Design Agent: The study utilized AI tools (e.g., GenAI, NLP, GANs) to actively support, augment, or automate the design, development, or evaluation phase of an intervention. 2. Human-in-the-Loop (HITL) Validation: The design process included a distinct, reported step where human stakeholders (clinicians, patients, or designers) validated, refined, or prompted the AI output. 3. Digital Health Output: The primary outcome of the design process was a digital health artifact (e.g., mobile app, chatbot, clinical dashboard, or patient-facing web tool). 4. The search was restricted to articles published in English; no other geographic filters were applied.


### Exclusion criteria


We excluded studies that: 1. Focused solely on the diagnostic accuracy or clinical efficacy of a static AI model (e.g., Performance of a CNN for tumor detection) without describing the design process. 2. Described hardware, robotics, or sensor-level engineering without a user interface component. 3. Were protocols, editorials, or general reviews that did not present primary empirical data on a specific design case.


### Selection process


All retrieved citations were imported into a reference management system (Zotero 7.0), and duplicates were removed. The screening process was conducted in two stages. First, two independent reviewers (SL and LRG) screened titles and abstracts against the eligibility criteria. Second, full-text articles were retrieved and independently assessed for final inclusion by both reviewers. At both stages, inter-rater discrepancies were resolved through consensus discussion.


### Data charting and synthesis


Data were extracted using a standardized form developed for this review. We extracted variables related to study characteristics (year, domain, target population), technological infrastructure (AI model type, training data), and methodological design (human role, interaction type). Thematic synthesis and process evaluation framework To move beyond a descriptive summary, we employed a thematic synthesis approach to code the specific functions AI performed in each study. We inductively grouped these codes into a taxonomy of five design roles (The Creator, The Facilitator, The Co-Designer, The Tester, The Evaluator). Furthermore, we explicitly coded for process outcomes to evaluate the mechanistic impact of AI integration on the design workflow itself. Data extraction and thematic coding were conducted independently by both authors. To ensure construct validity, this coding framework assessed four key theoretical dimensions: 1. Cognitive Load Displacement: Evidence of reduced manual effort or cognitive burden for human experts (e.g., automated annotation vs. manual coding).17,18 2. Epistemic Agency: Evidence of stakeholder ownership over the design logic or content (e.g., did the community define the prompts?).19,20 3. Scalability of Personalization: Evidence of cost-effective creation of highly tailored variants (e.g., N=1 intervention generation).21,22 4. Pre-Clinical Risk Abatement: Evidence of failure identification prior to human exposure (e.g., in silico stress testing).23,24 Liu and Guo 3

---

<!-- Page 4 -->


### Results



### Study selection and search outcomes


The systematic search strategy yielded 1,142 initial records across the ACM Digital Library, IEEE Xplore, and PubMed. Following the removal of duplicates and a rigorous title/abstract screening, 114 full-text articles were assessed for eligibility. Of the 114 full-text articles assessed, 93 were excluded. The primary reason for exclusion (n=68) was that the study evaluated AI as a static product (e.g., diagnostic accuracy) rather than utilizing AI as a generative design partner. Other reasons included a lack of empirical stakeholder validation (n=12), a focus on hardware engineering (n=8), and non-empirical commentary (n=5). The screening process resulted in the final inclusion of 21 studies that met the strict criteria for AI-driven, human-in- the-loop design methodologies. The complete selection process is detailed in the PRISMA flow diagram (Figure S1).


### Study characteristics


The included studies demonstrate a rapid and distinct evolution in the application of AI within the design lifecycle. A comprehensive summary of study characteristics, including geographic origin, clinical domain, and technological infrastructure, is provided in Table 1.


### Temporal and technological trends


Quantitative analysis of publication dates reveals a significant inflection point in research activity (Table 1). Studies published between 2020 and 2022 (n=5) were characterized predominantly by the use of Generative Adversarial Networks (GANs) and machine learning for synthetic data generation to support validation.1,2Conversely, the period of 2024–2025 (n=16) exhibits a marked proliferation of LLMs and GenAI utilized for direct content creation and prototyping. This trend signifies a marked shift in AI utility from backend simulation to frontend co-creation.


### Global and domain distribution


Geographically, research activity is concentrated in North America and Europe, with emerging contributions from Southeast Asia and Australia. In terms of clinical domains, mental health (n=6) and oncology (n=4) represent the most frequent application areas. This concentration likely reflects the high demand for personalized, highly nuanced patient educational materials in these fields, a requirement that Generative AI is uniquely positioned to address through its capacity for tone modulation and content adaptation.


### Taxonomy of AI design roles


The inductive coding revealed five distinct functional roles for AI agents. As a Creator, GenAI autonomously generates high- fidelity content drafts (e.g., patient education materials) that humans subsequently edit. As a Facilitator, machine learning algorithms optimize backend design logistics, such as filtering redundant surgical video frames so human annotators only review critical segments. As a Co-Designer, AI acts as an interactive sounding board during live participatory workshops, rapidly translating patient feedback into tangible visual or textual prototypes. As a Tester, algorithms (e.g., Digital Twins) simulate patient behaviors to stress-test system logic in silico prior to human trials. Finally, as an Evaluator, AI automates the post-deployment auditing of digital health tools, parsing user reviews or transcripts to flag safety drift. The distribution of technologies across these roles is visualized in Table 1. Evaluation of the AI-augmented design process Beyond mapping the functional roles of AI, we synthesized the reported process outcomes to evaluate the mechanistic impact of AI integration on the design lifecycle. The analysis reveals that AI does not merely accelerate development but meaningfully shapes the cognitive and epistemic dynamics of design across four critical domains.


### Cognitive load displacement


The integration of AI agents successfully displaced low-level data processing and logistical tasks from human experts, enabling a shift toward high-value clinical reasoning. Brandenburg et al. provided robust evidence for this phenomenon, demonstrating that Active Learning algorithms filtered out 80% of redundant surgical video frames.22 This filtration 4 DIGITAL HEALTH 12

---

<!-- Page 5 -->

significantly reduced the cognitive fatigue associated with manual annotation, allowing surgeons to focus their attention solely on clinically relevant segments. Similarly, Canfell et al. utilized AI to synthesize complex raw workflow logs into actionable dashboards, effectively transitioning the clinician’s role from data aggregator to strategic decision-maker.21 Epistemic agency and co-creation Contrary to concerns that automation might marginalize human stakeholders, several studies demonstrated that AI tools shifted the locus of control in design from researchers to community members, fostering deep epistemic ownership. Purkayastha et al. highlighted that co-designing AI logic with Kenyan nurses prevented the imposition of external (Western) clinical norms, ensuring the tool reflected local knowledge systems.11 Radó et al. further exemplified this by enabling homeless individuals to select the specific voice of the intervention from multiple AI-generated options, granting them direct agency over the artifact’s tone and framing.6 Table 1. Comprehensive Characteristics of Included Studies (N=21). Overview of study metadata, clinical domains, and specific AI interventions. Author (Year) Country Domain AI tool/Technique Design role Human-in-the-loop


### actor


Hasib et al. (2025)25,26 Malaysia Infectious Disease Synthetic Image


### Augmentation



### Tester AI Developers


Jean-Quartier et al. (2024)27–29 Austria Biomedical Data Digital Twins Tester Researchers (Open Science) Arvanitis et al. (2022)7 UK General


### Informatics


GANs (Synthetic EHR) Tester Data Scientists Bhatia et al. (2022)3 India Public Health AI Simulation Tester Public Health Officials Abdullah et al. (2025)30 Malaysia Heart Failure Wizard of Oz Co-


### Designer


Patients (Medication adherence) Knaapen et al. (2025)31 Canada Oncology Matching Algorithms Co-


### Designer



### Cancer Patients


Purkayastha et al. (2025)11 USA/Kenya Neonatal Care AI Decision Support Co-


### Designer


Nurses (Kenya) Ghosal et al. (2024) UK Diabetes Distress GenAI (VR Assets) Co-


### Designer


Patients (Live workshops) Chandler et al. (2022)32 USA/


### Norway


Psychiatry NLP/ML Co-


### Designer


Clinicians (Applicability check) Canfell et al. (2024)33 Australia Clinical


### Informatics


ML/NLP Facilitator Clinicians (Workflow design) Brandenburg et al. (2023)34 Germany Surgery Active Learning Facilitator Surgeons (Annotation efficiency) Pillai et al. (2023) USA Community


### Health



### NLP Framework


(CBNLP)


### Facilitator Community Members


Angyal et al. (2025)41 Hungary Oncology (Cervical) Custom GPT-4 Creator Testers (Guideline adherence) Elhilali et al. (2025)35 Switzerland Medical Education AI Vignette Generator Creator Medical Students Radó et al. (2025)6 Hungary Homelessness


### Health


ChatGPT 3.5 Creator End-users (Homeless individuals) Liu et al. (2025)36 USA Oncology (CRC) GenAI Multimedia Creator Patients (Symptom management) McCarren & Kuoppamäki (2025)8 Sweden Mental Health Fine-tuned LLM Creator Older Adults (65+) Bricker et al. (2024)37 USA Smoking


### Cessation


Azure/GPT-3.5 Creator Smokers (11-step process) Marcantonio et al. (2025) USA Sexual Health LLM Audit Evaluator Researchers (Safety audit) Mishra et al. (2024)38 USA Cardiovascular Prompt Engineering Evaluator Physicians (Readability check) Biswas et al. (2021)12 Bangladesh mHealth General Text Mining (ACCU3RATE)


### Evaluator App Users


Liu and Guo 5

---

<!-- Page 6 -->


### Scalability of personalization


Generative AI enabled the creation of highly tailored interventions at a scale previously unattainable due to the high marginal cost of variance in manual design. Liu et al.10utilized GenAI to produce patient-specific multimedia content for oncology, a task that would be resource-prohibitive using traditional production methods. McCarren et al. leveraged fine-tuned LLMs to create distinct digital coach personas tailored specifically for older adults (65+).8This approach overcomes the rigidity of static decision trees, allowing for a granularity of personalization that aligns with the heterogeneous needs of diverse patient populations. Pre-clinical risk abatement The deployment of in silico testing agents provided a rigorous safety layer, allowing for the identification and mitigation of failure modes prior to human exposure. Arvanitis et al. and Jean-Quartier et al. demonstrated that synthetic data validation could identify edge-case failures in the algorithm, such as privacy leaks or logic errors, before any real patient data was put at risk.7,35This effectively allows developers to shift safety testing upstream, addressing potential ethical and clinical risks early in the development cycle rather than during post-market surveillance. Methodological transparency and reproducibility To assess the rigor of the included studies, we evaluated key transparency indicators (Table S1& Table 2). · Model Specificity: The majority of studies (n=15) explicitly identified the underlying AI model (e.g., GPT-3.5, GPT- 4, LLaMA). However, 6 studies used generic terms like “Generative AI” or “Chatbot” without version specification, limiting reproducibility. · Prompt Transparency: Full publication of prompts was inconsistent. Only 5 studies provided the exact prompts used in the design process as appendices. This black-box design remains a significant barrier to replication. · Human Reporting: Reporting of human-in-the-loop demographics was generally high quality, particularly in participatory design studies (e.g., Radó et al., McCarren), ensuring that the human component of the loop was well- characterized.


### Discussion


This scoping review maps a notable shift in the development of digital health interventions: the transition from AI-as-Product (a static feature deployed at the end) to AI-as-Agent (a dynamic partner utilized throughout the design lifecycle). Traditional Human-Centered Design methodologies, while gold standards for usability, increasingly face a velocity gap in the era of rapidly evolving health needs. The manual recruitment of focus groups, iterative wireframing, and retrospective safety testing are resource-intensive processes that can struggle to scale to the heterogeneity of larger patient populations. Our findings suggest that AI agents, specifically generative AI and synthetic simulators, are closing this gap by functioning as potential force multipliers for human designers. This phenomenon, which we term generative digital health design (GDHD), does not replace human oversight but rather shifts the human role from authoring content to curating AI-generated possibilities. To formalize and operationalize this shift, we propose the AGENT Cycle (Algorithmic Simulation, Generative Co- Design, Embedded Guardrails, Next-Best-Action, Tracked Evolution; Table 3). Unlike frameworks focused primarily on clinical reporting of finished tools, such as CONSORT-AI, AGENT serves a dual purpose as both a prescriptive development Table 2. Heat Map of AI Tools Across Design Phases. Cross-tabulation showing the concentration of Generative AI in the prototyping phase versus Synthetic Data in testing. Technology Discovery &


### needs


Prototyping & Co-design Evaluation & testing


### Generative AI


(LLMs) Pillai et al. Radó et al., Bricker et al., McCarren et al., Liu et al., Angyal et al., Elhilali et al., Abdullah et al. Marcantonio et al., Mishra et al.


### Machine


Learning/NLP Canfell et al. Chandler et al. , Purkayastha, Knaapen, Ghosal Biswas et al.


### Synthetic Data


(GANs) N/A N/A Arvanitis et al., Hasib et al., Jean- Quartier et al., Bhatia et al. 6 DIGITAL HEALTH 12

---

<!-- Page 7 -->

roadmap and a process evaluation framework. The inductive thematic synthesis identified four theoretical dimensions of impact, Cognitive Load Displacement, Epistemic Agency, Scalability of Personalization, and Pre-Clinical Risk Abatement, which the AGENT directly maps onto measurable process outcomes.29–32 The five AI roles identified above are not static modules but dynamic states that shift with design maturity and frequently overlap within phases. Mapped onto the AGENT framework (Table 3), the Tester role anchors Phase A, the Co-Designer role anchors Phase G, the Facilitator role anchors Phase E, the Creator role anchors Phase N, and the Evaluator role anchors Phase T. This is not a linear succession of isolated tasks: during Phase G, for instance, AI operates as Co-Designer while simultaneously acting as Creator when generating patient-facing materials on demand.25 The evidentiary support across these five phases is uneven, however. Four are directly grounded in the theoretical dimensions we used to code the included studies, but the fifth, Adaptation Velocity, defined here as the time required to automatically identify and patch a performance or safety drift after deployment, extends the framework longitudinally into Phase T. None of the 21 included studies directly measured it as a longitudinal outcome; Marcantonio et al.'s post-deployment audit offers only a partial analogue.28 We therefore include Adaptation Velocity, the process evaluation metric operationalized within Phase T (Tracked Evolution), as a conceptually necessary but empirically under-tested fifth dimension of the AGENT Matrix, and flag it as a priority for future primary research rather than a claim this synthesis can yet substantiate.38This multidimensional mapping reveals GDHD as a non-linear paradigm in which content creation, process facilitation, and safety validation remain porous and integrated, as depicted in the Human-AI Lifecycle (Figure 1). Beyond its use as a retrospective coding scheme in this review, the AGENT Matrix can also function as a practical checklist for design teams undertaking new projects. Three examples illustrate this practical use. First, in Phase A, a team could continue synthetic-user stress testing until the rate of newly identified failure modes plateaus, rather than applying a fixed number of test cycles regardless of yield. Second, in Phase G, teams could log every stakeholder-initiated modification to prompts or design constraints, using the resulting count as a direct, auditable measure of Epistemic Agency, rather than relying solely on post-hoc participant satisfaction surveys. Third, in Phase N, teams could track the marginal time and cost required to generate each additional tailored variant as a Scalability of Personalization metric, allowing them to benchmark whether personalization is becoming more or less resource-intensive as the project matures. None of the included studies reported metrics in this operational form; we offer these as illustrative applications of the framework rather than as practices already demonstrated in the literature. A central implication of the AGENT framework is that it converts AI integration from a technology-first decision into a risk-first engineering discipline, a redistribution of design authority best understood through the High-Agency Partnership quadrant of the Human-AI Agency Spectrum (Figure 2). Specific failure modes, privacy and data scarcity in the pre-clinical phase, cultural mismatch during prototyping, cognitive overload for clinicians, and lack of personalization at scale, map directly onto particular phases and roles, a mapping visualized in the risk-mitigation flow connecting identified risks to AI solutions and process outcomes across four stages of the product lifecycle, from pre-clinical validation through post-market surveillance (Figure 3). Where the AGENT Cycle organizes this same evidence by the AI’s functional role, this lifecycle view Table 3. The AGENT matrix for implementation and evaluation. Phase Primary role Implementation action (The roadmap) Metric Definition (The audit) A - Algorithmic


### Simulation


The Tester Use synthetic users/Digital Twins to crash test logic before recruitment. Pre-Clinical Risk


### Abatement



### Number of failure modes


identified in silico. G - Generative Co-Design The Co-


### Designer



### Use GenAI to prototype content live


with stakeholders. Epistemic Agency Degree to which stakeholders


### influenced the fundamental


design logic, content, or system constraints. E - Embedded


### Guardrails


The


### Facilitator



### Integrate AI into clinical decision


support, user interfaces, or system


### constraints with


human-in-the-loop oversight.


### Cognitive Load



### Displacement


Reduction in low-value data


### processing tasks for the


human expert or end-user. N - Next-Best-


### Action


The Creator Deploy JITAI (just-in-time adaptive intervention) logic to adapt intervention dose/format in real- time.


### Scalability of



### Personalization



### Marginal cost and time to



### generate an additional



### tailored variant of the


intervention. T - Tracked


### Evolution


The


### Evaluator



### Use AI auditors to monitor drift and


trigger redesigns.


### Adaptation



### Velocity



### Time required to automatically



### identify and patch a


performance or safety drift. Liu and Guo 7

---

<!-- Page 8 -->

organizes it by developmental milestone, and the two are complementary rather than redundant: one tells a developer which AI capability to deploy, the other tells them when in the product’s life that capability becomes necessary. This distinction carries a practical implication for oversight. Because each risk category in Figure 3is anchored to a specific development stage rather than to a specific technology, governance mechanisms could in principle be built into standard development milestones already familiar to health technology developers, pre-clinical validation, prototyping, deployment, and post- market surveillance, rather than requiring a separate, bespoke review process layered on top of existing ones for every new AI capability introduced. Developers are therefore encouraged to ask not only which AI role a given risk requires, but at which stage of development that risk first becomes visible. This risk taxonomy should also be understood as a snapshot rather than a fixed inventory: as generative and agentic AI capabilities continue to advance, new categories of design risk are likely to emerge that the current mapping does not yet anticipate, which is precisely the function Adaptation Velocity (Phase T) is intended to serve at the level of individual deployed systems, and which future iterations of this framework will need to serve at the level of the risk taxonomy itself. At the same time, the framework surfaces a critical tension between empowerment and risk. Generative co-design advances epistemic agency by enabling local stakeholders and vulnerable populations to shape intervention logic and tone, thereby challenging traditional power imbalances in health informatics. Yet the same capability introduces automation bias.39Highly polished, syntactically confident AI outputs can lead both patients and clinicians to become passive approvers rather than critical partners, potentially eroding the very agency the process intends to create and reducing digital health tools to algorithmic averages rather than genuine patient needs. The framework counters this through Embedded Guardrails that deliberately inject methodological friction, generating contrasting or deliberately flawed variants for comparative critique so that human participants remain active evaluators rather than passive approvers. This is intended to help ensure that AI functions as a subordinate catalyst rather than an unchecked authority. This figure maps identified design risks to AI solutions and process outcomes across four stages of the product lifecycle. The final process outcome, Adaptation Velocity, corresponds to the metric formalized in Table 3. The framework also provides a coherent mechanism for addressing the cold start problem that has historically constrained innovation for rare diseases and marginalized groups. By deploying synthetic cohorts and digital twins in Phase A, developers can identify privacy leaks, logic errors, and edge cases before any real patient data are exposed, shifting safety testing upstream from the clinical trial phase to the design phase.7,27This approach represents a maturation from a move fast and break things mentality to one of simulate fast and protect things. However, reliance on synthetic data carries its own epistemic Figure 1. The Human-AI lifecycle in digital health design. 8 DIGITAL HEALTH 12

---

<!-- Page 9 -->

hazard: if the underlying records are biased, the digital twin may simply reproduce existing health disparities.40 The framework therefore requires continuous auditing of Phase A outputs by Phase T metrics, creating a closed feedback loop that sustains pre-clinical risk abatement and prevents simulated realities from diverging from clinical truth. These methodological advances remain constrained by a persistent gap in transparency, one that threatens GDHD’s maturation as a rigorous scientific discipline. Our transparency assessment (Table 2; Supplementary Table S1) shows that only a minority of the included studies published the exact prompts, constraint parameters, or model versions used to generate digital health artifacts. When AI functions as a design agent, the prompt constitutes the active methodological ingredient. Treating prompts as proprietary black boxes precludes independent verification, peer critique, and cumulative scientific progress. Just as the CONSORT statement transformed clinical trial reporting, the field requires standardized reporting guidelines for AI-as-agent methodologies that mandate open publication of system prompts, fine-tuning datasets, and contextual constraints. At minimum, future AI-as-Agent studies should report the exact system prompts used at each design phase, the model name and version (including fine-tuning or customization details where applicable), any constraint parameters governing model output, and a log of human validation steps applied to AI-generated content before it reached end users. Reporting these four elements would allow independent researchers to assess not only what a digital health tool does, but how it was built. Figure 2. Human-AI agency spectrum. Liu and Guo 9

---

<!-- Page 10 -->

This review has limitations. Most included studies were published after 2022, reflecting the recent accessibility of generative tools, and consequently longitudinal evidence comparing clinical outcomes of AI-designed versus traditionally designed interventions remains limited. The black box character of many commercial large language models further constrains reproducibility. While our search encompassed engineering and clinical databases, the rapid pace of development means relevant preprints or industry reports may have been missed. These limitations notwithstanding, the AGENT framework supplies the necessary scaffolding intended to support the safer, more equitable, and more rigorous integration of AI agents into the digital health innovation lifecycle. Researchers should therefore move beyond ad hoc adoption toward a standardized process science in which they report not only that AI was used, but how its influence was audited using the AGENT metrics, measuring cognitive, epistemic, and safety gains alongside clinical outcomes. Only by holding generative design to the highest standards of evidence-based medicine can the field ensure that the next generation of digital health interventions is intelligent, equitable, and genuinely centered on the humans it serves.


### Conclusion


The integration of generative AI as a design partner points toward a substantial transdisciplinary shift in healthcare practice, in which clinicians evolve into prompt engineers and clinical curators, and software engineers shift from primary builders of application logic to guardrail architects establishing the safety parameters within which AI operates. By lowering the technical barrier to entry, this role redistribution has the potential to broaden access to the creation of digital health tools, allowing local clinics and smaller health systems to tailor interventions without large software development budgets. The AGENT Cycle provides the scaffolding to integrate this partner safely and effectively, and we call on the health informatics community to move beyond ad-hoc adoption of these tools toward a rigorous, evidence-based design science, one that audits design process, not only clinical outcomes, using the cognitive, epistemic, and safety gains the AGENT metrics make measurable.


### ORCID iDs



### Shuimei Liu


https://orcid.org/0009-0005-6034-9807 L. Raymond Guo https://orcid.org/0000-0003-2055-7618


### Author contributions


SL: Conceptualization; Data curation; Formal analysis; Investigation; Writing - original draft; Writing - review & editing. LRG: Conceptualization; Data curation; Formal analysis; Investigation; Methodology; Project administration; Software; Visualization; Writing - original draft; Writing - review & editing. All authors have read and agreed to the published version of the manuscript. Figure 3. Risk-mitigation flowchart. 10 DIGITAL HEALTH 12

---

<!-- Page 11 -->


### Funding


The authors received no financial support for the research, authorship, and/or publication of this article.


### Declaration of conflicting interests


The authors declared no potential conflicts of interest with respect to the research, authorship, and/or publication of this article.


### Data Availability Statement


The data that support the findings of this study are available from the corresponding author upon reasonable request.


### Disclosure statement


The authors declare that Gemini 3.5 Pro was used to enhance the resolution and visual clarity of figures as representative illustration. The authors declare that no generative AI tools were used in the writing or preparation of this manuscript.


### Supplemental material


Supplemental material for this article is available online.


### References


1. Torous J, Linardon J, Goldberg SB, et al. The evolving field of digital mental health: current evidence and implementation issues for smartphone apps, generative artificial intelligence, and virtual reality. World Psychiatry 2025; 24: 156–174. https://doi.org/10.1002/ wps.21299 2. Endalamaw A, Zewdie A, Wolka E, et al. A scoping review of digital health technologies in multimorbidity management: mechanisms, outcomes, challenges, and strategies. BMC Health Serv Res 2025; 25: 382. https://doi.org/10.1186/s12913-025- 12548-5 3. Bhatia M, Manocha A, Ahanger TA, et al. Artificial intelligence-inspired comprehensive framework for Covid-19 outbreak control. Artificial Intelligence in Medicine 2022; 127: 102288. https://doi.org/10.1016/j.artmed.2022.102288 4. Shin Y. Toward Human-Centered Artificial Intelligence for Users’ Digital Well-Being: Systematic Review, Synthesis, and Future Directions. JMIR Hum Factors 2025; 12: e69533. https://doi.org/10.2196/69533 5. Chen Y and Esmaeilzadeh P. Generative AI in Medical Practice: In-Depth Exploration of Privacy and Security Challenges. J Med Internet Res 2024; 26: e53008. https://doi.org/10.2196/53008 6. Radó N, Németh O and Békási S. Co-Design of a Health Screening Program Fact Sheet by People Experiencing Homelessness and ChatGPT: Focus Group Study. JMIR Form Res 2025; 9: e68316. https://doi.org/10.2196/68316 7. Arvanitis TN, White S, Harrison S, et al. A method for machine learning generation of realistic synthetic datasets for validating healthcare applications. Health Informatics J 2022; 28: 14604582221077000. https://doi.org/10.1177/14604582221077000 8. McCarren L and Kuoppamäki S. A LLM-Based Chatbot for Mindfulness Practice with Older Adults: A Development and Usability Study. In: Andrikopoulou E, Gallos P, Arvanitis TN, et al. (eds). Studies in Health Technology and Informatics. IOS Press, 2025. 9. Reporting guidelines for clinical trial reports for interventions involving artificial intelligence: the CONSORT-AI extension | Nature Medicine. https://www.nature.com/articles/s41591-020-1034-x(accessed 5 January 2026). 10. Guidelines for clinical trial protocols for interventions involving artificial intelligence: the SPIRIT-AI extension | Nature Medicine. https://www.nature.com/articles/s41591-020-1037-7(accessed 5 January 2026). 11. Purkayastha S, Ghimire S, Sunchu K, et al. Participatory Design for AI-Embedded Artifacts: The Case of ECEB App Design to Fostering Ownership. In: Househ MS, Tariq ZUA, Al-Zubaidi M, et al. (eds). Studies in Health Technology and Informatics. IOS Press, 2025. 12. Biswas M, Tania MH, Kaiser MS, et al. ACCU3RATE: A mobile health application rating scale based on user reviews. PLoS ONE 2021; 16: e0258050. https://doi.org/10.1371/journal.pone.0258050 13. Silvera-Tawil D, Higgins L, Packer K, et al. AI-enabled AT Framework: a principles-based approach to emerging assistive technology. Disability and Rehabilitation: Assistive Technology 2025; 20: 1955–1974. https://doi.org/10.1080/17483107.2025. 2479838 14. Chustecki M. Benefits and Risks of AI in Health Care: Narrative Review. Interactive Journal of Medical Research 2024; 13: e53616. https://doi.org/10.2196/53616 15. Olawade DB, David-Olawade AC, Wada OZ, et al. Artificial intelligence in healthcare delivery: Prospects and pitfalls. Journal of Medicine, Surgery, and Public Health 2024; 3: 100108. https://doi.org/10.1016/j.glmedi.2024.100108 16. Graili P and Farhoudi B. The intersection of digital health and artificial intelligence: Clearing the cloud of uncertainty. DIGITAL HEALTH 2025; 11: 20552076251315621. https://doi.org/10.1177/20552076251315621 Liu and Guo 11

---

<!-- Page 12 -->

17. Sweller J. Cognitive Load During Problem Solving: Effects on Learning. Cognitive Science 1988; 12: 257–285. https://doi.org/10. 1207/s15516709cog1202_4 18. Chen Y, Wang Y, Wüstenberg T, et al. Effects of generative artificial intelligence on cognitive effort and task performance: study protocol for a randomized controlled experiment among college students. Trials 2025; 26: 244. https://doi.org/10.1186/s13063-025- 08950-3 19. Scardamalia M. Collective Cognitive Responsibility for the Advancement of Knowledge. 20. Donia J and Shaw JA. Co-design and ethical artificial intelligence for health: An agenda for critical research and practice. Big Data & Society 2021; 8: 20539517211065248. https://doi.org/10.1177/20539517211065248 21. Collins FS and Varmus H. A new initiative on precision medicine. N Engl J Med 2015; 372: 793–795. https://doi.org/10.1056/ NEJMp1500523 22. Konigorski S, Wernicke S, Slosarek T, et al. StudyU: A Platform for Designing and Conducting Innovative Digital N-of-1 Trials. J Med Internet Res 2022; 24: e35884. https://doi.org/10.2196/35884 23. Viceconti M, Henney A and Morley-Fletcher E. In silico clinical trials: how computer simulation will transform the biomedical industry. International Journal of Clinical Trials 2016; 3: 37–46. https://doi.org/10.18203/2349-3259.ijct20161408 24. Tudor BH, Shargo R, Gray GM, et al. A scoping review of human digital twins in healthcare applications and usage patterns. NPJ Digit Med 2025; 8: 587. https://doi.org/10.1038/s41746-025-01910-w 25. Hasib U A, Md Abu R, Yang J, et al. YOLOv8 framework for COVID-19 and pneumonia detection using synthetic image augmentation. DIGITAL HEALTH 2025; 11: 20552076251341092. https://doi.org/10.1177/20552076251341092 26. Pillai M, Griffin AC, Kronk CA, et al. Toward Community-Based Natural Language Processing (CBNLP): Cocreating With Communities. J Med Internet Res 2023; 25: e48498. https://doi.org/10.2196/48498 27. Jean-Quartier C, Stryeck S, Thien A, et al. Unlocking biomedical data sharing: A structured approach with digital twins and artificial intelligence (AI) for open health sciences. DIGITAL HEALTH 2024; 10: 20552076241271769. https://doi.org/10.1177/ 20552076241271769 28. Marcantonio TL, Avery G, Thrash A, et al. Large Language Models in an App: Conducting a Qualitative Synthetic Data Analysis of How Snapchat’s “My AI” Responds to Questions About Sexual Consent, Sexual Refusals, Sexual Assault, and Sexting. The Journal of Sex Research 2025; 62: 1905–1919. https://doi.org/10.1080/00224499.2024.2396457 29. Ghosal S, Stanmore E, Sturt J, et al. Using Artificial Intelligence-informed Experience-Based Co-Design (AI-EBCD) to create a virtual reality-based mindfulness application to reduce diabetes distress: protocol for a mixed-methods feasibility study. BMJ Open 2024; 14: e088576. https://doi.org/10.1136/bmjopen-2024-088576 30. Abdullah NN, Tang J, Fetrati H, et al. MARIA (Medical Assistance and Rehabilitation Intelligent Agent) for Medication Adherence in Patients With Heart Failure: Empirical Results From a Wizard of Oz Systematic Conversational Agent Design Clinical Protocol. JMIR Cardio 2025; 9: e55846. https://doi.org/10.2196/55846 31. Knaapen L, Laizner AM, Agnew K, et al. Who is your ideal peer mentor? A qualitative study to identify cancer patient preferences for a digital peer support app. Support Care Cancer 2025; 33: 253. https://doi.org/10.1007/s00520-025-09262-7 32. Chandler C, Foltz PW and Elvevåg B. Improving the Applicability of AI for Psychiatric Applications through Human-in-the-loop Methodologies. Schizophrenia Bulletin 2022; 48: 949–957. https://doi.org/10.1093/schbul/sbac038 33. Canfell OJ, Chan W, Pole JD, et al. Artificial intelligence after the bedside: co-design of AI-based clinical informatics workflows to routinely analyse patient-reported experience measures in hospitals. BMJ Health Care Inform 2024; 31: e101124. https://doi.org/10. 1136/bmjhci-2024-101124 34. Brandenburg JM, Jenke AC, Stern A, et al. Active learning for extracting surgomic features in robot-assisted minimally invasive esophagectomy: a prospective annotation study. Surg Endosc 2023; 37: 8577–8593. https://doi.org/10.1007/s00464-023-10447-6 35. Elhilali A, Ngo AS-H, Reichenpfader D, et al. Large Language Model–Based Patient Simulation to Foster Communication Skills in Health Care Professionals: User-Centered Development and Usability Study. JMIR Med Educ 2025; 11: e81271. https://doi.org/10.2196/81271 36. Liu D, Lin Y, Yan R, et al. Leveraging Artificial Intelligence for Digital Symptom Management in Oncology: The Development of CRCWeb. 37. Bricker JB, Sullivan B, Mull K, et al. Conversational Chatbot for Cigarette Smoking Cessation: Results From the 11-Step User-Centered Design Development Process and Randomized Controlled Trial. JMIR Mhealth Uhealth 2024; 12: e57318. https://doi.org/10.2196/57318 38. Mishra V, Sarraju A, Kalwani NM, et al. Evaluation of Prompts to Simplify Cardiovascular Disease Information Generated Using a Large Language Model: Cross-Sectional Study. J Med Internet Res 2024; 26: e55388. https://doi.org/10.2196/55388 39. Baxter KA, Sachdeva N and Baker S. The Application of Cognitive Load Theory to the Design of Health and Behavior Change Programs: Principles and Recommendations. Health Educ Behav 2025; 52: 469–477. https://doi.org/10.1177/10901981251327185 40. Celi LA, Cellini J, Charpignon M-L, et al. Sources of bias in artificial intelligence that perpetuate healthcare disparities—A global review. PLOS Digital Health 2022; 1: e0000022. https://doi.org/10.1371/journal.pdig.0000022 41. Angyal V, Bertalan Á, Domján P, et al. Exploring the possibilities and limitations of customized large language model to support and improve cervical cancer screening. BMC Med Inform Decis Mak 2025; 25: 242. https://doi.org/10.1186/s12911-025-03088-3 12 DIGITAL HEALTH 12
