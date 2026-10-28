---
title: "Explainable Agentic Artificial Intelligence in Healthcare: A Scoping Review"
first_author: "Collaco"
year: 2026
doi: "10.3390/bioengineering13050513"
study_type: "Scoping Review"
source_pdf: "Collaco_2026_Explainable_Agentic_Artificial_Intelligence_in_Healthcare.pdf"
total_pages: 20
---

# Explainable Agentic Artificial Intelligence in Healthcare: A Scoping Review

**Authors/First Author:** Collaco  
**Year:** 2026  
**Study Type:** Scoping Review  
**DOI / Identifier:** 10.3390/bioengineering13050513  
**Original PDF:** `Collaco_2026_Explainable_Agentic_Artificial_Intelligence_in_Healthcare.pdf` (20 pages)

---


<!-- Page 1 -->

Academic Editors: Josu Maiora, Maria Begoña Sanz Echevarría and Manuel Graña Received: 24 March 2026 Revised: 23 April 2026 Accepted: 25 April 2026 Published: 28 April 2026 Copyright: © 2026 by the authors. Licensee MDPI, Basel, Switzerland.


### This article is an open access article



### distributed under the terms and



### conditions of the Creative Commons


Attribution (CC BY) license.


### Review


Explainable Agentic Artificial Intelligence in Healthcare: A


### Scoping Review


Bernardo G. Collaco 1 , Srinivasagam Prabha 1, Cesar A. Gomez-Cabello 1, Syed Ali Haider 1 , Ariana Genovese 1, Nadia G. Wood 2 , Narayanan Gopala 3, Raghunath Raman 3, Erik O. Hester 3 and Antonio Jorge Forte 1,3,4, * 1 Division of Plastic Surgery, Mayo Clinic, 4500 San Pablo Rd S, Jacksonville, FL 32224, USA 2 Department of Radiology AI IT, Mayo Clinic, Rochester, MN 55905, USA 3 Center for Digital Health, Mayo Clinic, Rochester, MN 55905, USA 4 Department of Artificial Intelligence and Informatics, Mayo Clinic, Jacksonville, FL 32224, USA * Correspondence: ajvforte@yahoo.com.br


### Abstract


Background: Agentic artificial intelligence (AI) systems, characterized by autonomous goaldirected behavior, multi-step reasoning, task decomposition, and tool use, are increasingly proposed for healthcare applications. However, their autonomy raises concerns regarding transparency, accountability, and human oversight. While explainable AI (XAI) has been widely studied in traditional predictive models, less is known about how explainability is implemented within agentic architectures. Objective: To map the emerging literature on explainable agentic AI (XAAI) in healthcare and characterize the types, scope, and forms of explainability used in these systems. Methods: A scoping review was conducted following PRISMA-ScR guidelines. PubMed, Embase, IEEE Xplore, and ACM Digital Library were searched through November 2025. Eligible studies described healthcarerelated agentic AI systems incorporating explicit explainability mechanisms. Data were extracted on system architecture, explainability type (intrinsic, post hoc, hybrid), explanation scope (local, global), explanation form, and reported clinical outcomes. Results: Nine studies met the inclusion criteria. All systems demonstrated core agentic features, including autonomy, task decomposition, and tool integration, often within multi-agent frameworks. Explainability was predominantly intrinsic and workflow-native, typically delivered through textual reasoning traces and example-based grounding in retrieved clinical evidence. Feature-based and global explanations were comparatively rare and largely confined to hybrid architectures. Across domains including radiology, neurology, psychiatry, and biomedical research, XAAI systems were reported to improve performance and interpretability relative to baseline models in the included studies. However, these findings were derived from heterogeneous, predominantly experimental or retrospective studies, and structured human-in-the-loop oversight was infrequently described. Conclusions: Current XAAI systems appear to emphasize process transparency and evidence grounding rather than mechanistic model-level attribution. The available evidence remains limited and heterogeneous, and findings should be interpreted as early trends rather than established characteristics. Further progress will require standardized evaluation frameworks, clearer reporting of oversight mechanisms, and validation in real-world clinical settings to support safe and trustworthy integration of agentic AI into healthcare practice. Keywords: artificial intelligence; agentic AI; explainable AI; explainable agentic AI; healthcare AI; clinical decision support systems Bioengineering 2026, 13, 513 https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 2 -->

Bioengineering 2026, 13, 513 2 of 20 1. Introduction The rapid evolution of artificial intelligence (AI) has given rise to a new class of systems commonly referred to as agentic AI, characterized by autonomous, goal-directed behavior, multi-step reasoning, tool use, and, increasingly, multi-agent coordination [1,2]. Unlike conventional large language model (LLM) pipelines or static prompt-based workflows, these systems are designed to plan, decompose, and execute complex tasks through iterative and often self-directed processes. By distributing subtasks across specialized roles and enabling structured reasoning and verification, agentic AI holds promise for addressing the growing complexity of clinical workflows and supporting clinicians in decision-making [3]. As such, agentic AI represents a potentially transformative paradigm for healthcare innovation, offering flexibility, scalability, and contextual reasoning capabilities that extend beyond traditional machine learning approaches [1,4]. Despite this promise, the deployment of agentic AI in healthcare raises critical concerns related to patient safety, accountability, and trust [5]. The autonomous, multi-step nature of agentic systems increases both their expressive power and their potential risk, as errors or unintended behaviors may propagate across reasoning chains or agent interactions, making failures harder to detect and correct. In safety-critical domains such as healthcare, where decisions can directly affect patient outcomes, the ability to understand, audit, and appropriately oversee AI behavior is essential [ 6]. In this context, it is important to distinguish between the architectural properties of agentic AI and the mechanisms used to make these systems interpretable and governable. International and regional guidelines, including the U.S. Food and Drug Administration’s (FDA) framework for AI/ML-based Software as a Medical Device [7], the European Union’s AI Act [ 8], and the World Health Organization’s guidance on the ethics and governance of AI for health [9], consistently emphasize the importance of transparency, explainability, human oversight, and risk management in healthcare AI (Figure 1). Transparency refers to the visibility of system design and operation, including intermediate reasoning steps, agent interactions, and tool use, whereas explainability refers to mechanisms that provide human-interpretable justifications for specific outputs or decisions [10]. While related, these concepts are not equivalent: agentic AI describes how systems are structured and operate, transparency concerns what aspects of this process are observable, and explainability concerns how outputs are justified to the user. These frameworks underscore that the safe and responsible adoption of agentic AI in clinical settings requires systems to be transparent, interpretable, and controllable, particularly given the well-documented concerns surrounding “black box” models whose internal decision-making processes are opaque to users [11]. Although recent reviews have examined the capabilities, architectures, and clinical applications of agentic AI in healthcare, explainability has been largely treated as a conceptual requirement rather than an operational property of these systems [1,4,12]. There remains limited structured synthesis of how explainability is implemented within agentic workflows, how explanations are generated during multi-step reasoning, how they are presented to users, and how they support transparency, verification, and oversight in practice. This gap is notable because agentic architectures fundamentally shift explainability from static model interpretation toward dynamic, process-level transparency embedded within reasoning and tool use. In this context, the objective of this scoping review is to map the current literature on explainable agentic AI (XAAI) systems in healthcare and systematically characterize the types, scope, and forms of explainability mechanisms embedded within these systems. We aim to identify how explainability is operationalized within agentic AI frameworks and to examine its role across different clinical and biomedical applications. By synthesizing https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 3 -->

Bioengineering 2026, 13, 513 3 of 20 existing approaches and highlighting gaps in reporting and evaluation, this review seeks to provide a structured overview of the emerging XAAI landscape and to inform future research, development, and governance efforts toward the safe and transparent integration of agentic AI into healthcare practice. Figure 1. Conceptual transition from traditional “black-box” AI to trustworthy AI through explainability. Created in BioRender. Collaco, B. (2026) https://BioRender.com/3eyye5r (accessed on 12 February 2026). 2. Materials and Methods This study was conducted in accordance with the Preferred Reporting Items for Systematic Reviews and Meta-analyses for Scoping Reviews (PRISMA-ScR), with the checklist provided in Supplementary Document S1 [ 13]. A description of this study’s protocol was registered in the Open Science Framework (OSF) and is available at https: //doi.org/10.17605/OSF.IO/8DT7R (accessed on 11 February 2026). 2.1. Eligibility Criteria The review included studies that investigated or described XAAI systems in healthcare or health-related contexts, including clinical decision support systems (CDSSs), diagnostics, treatment planning, patient monitoring, and healthcare operations. To be considered agentic AI, eligible systems were required to demonstrate autonomous, goal-directed execution with explicit multi-step reasoning or task decomposition, often involving tool use or coordinated agent roles [1,5]. In addition, they needed to include explainability or transparency features, such as interpretable models, justification mechanisms, explainable AI (XAI) methods, or user-facing explanations [14]. We included empirical research, simulations, prototype descriptions, system architecture papers, algorithmic evaluations, and qualitative studies involving clinicians or end-users. Both peer-reviewed journal articles and publicly available preprints were considered, with no restriction on publication date or language. We excluded studies that operate outside healthcare or health-related domains, including those focused on finance, manufacturing, education, transportation, or general AI agents without health applicability. Studies involving non-agentic AI systems, such as static predictive models lacking autonomous behavior, or agentic systems without explainability features, were also excluded. Studies that mention autonomy or explainability but do not https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 4 -->

Bioengineering 2026, 13, 513 4 of 20 provide sufficient methodological, conceptual, or technical detail to evaluate their relevance to explainable agentic AI were not considered. 2.2. Study Screening A comprehensive search was conducted on 24 November 2025, by two independent authors (BC and SP) across four databases: PubMed, Embase, IEEE Xplore, and ACM Digital Library. These databases were deliberately selected to ensure robust coverage of healthcare-related AI research across both biomedical and technical domains. The complete search strategy included a combination of terms related to or similar to “Explainable Agentic AI” and “healthcare,” with appropriate adaptations for each database. ACM Digital Library yielded more than 80,000 results. To ensure screening feasibility and avoid retrieving irrelevant records from non-target fields (e.g., references or full-text indexing), a title and abstract filter was applied. This measure was used to improve search precision, although it may have reduced sensitivity by excluding potentially relevant studies not explicitly indexed in these fields, and did not impose conceptual restrictions on study selection. No additional filters or restrictions (e.g., by publication type, date, subject area, or study design) were applied in ACM or any of the other databases. The full strings across all databases are available in Supplementary Document S2. Before screening, reviewers discussed and aligned themselves on eligibility criteria to ensure consistent application during study selection. The studies retrieved from each database were imported into EndNote (version 21.3), and duplicated records were removed [15]. The papers were first screened based on title and abstract, and the remaining studies were selected for full-text retrieval. Disagreements, including borderline cases that did not clearly meet or exclude eligibility criteria, were resolved through consensus discussion, with a third reviewer involved when necessary to adjudicate unresolved conflicts (SH). The Robvis tool was used to generate the PRISMA flow chart [16]. 2.3. Data Extraction and Synthesis For each included study, two independent reviewers (BC and AG) manually extracted bibliographic and methodological characteristics (year of publication, country, and study design) and described the agentic system, including the name of the XAAI, the primary clinical or biomedical task addressed, and relevant details of each architecture. The extracted variables were compared and reconciled to ensure consistency and accuracy. With respect to explainability, we extracted information on the type of explainability (intrinsic, post hoc, or hybrid), the scope of explanation (local, global, or both), which explanation form was used (feature-based, textual, or example-based), specificity (model-specific or agnostic), and the explainable approach employed. In addition, explanations were conceptually interpreted as either process-level (e.g., reasoning traces and workflow transparency) or mechanistic (e.g., feature attribution or model-based explanations) to support consistent interpretation across heterogeneous systems. These dimensions were categorized according to established and previously validated XAI taxonomies [12,17,18], which were adapted to the context of agentic AI systems as a provisional analytic schema to enable consistent classification across heterogeneous implementations. The resulting taxonomy is depicted in Figure 2. https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 5 -->

Bioengineering 2026, 13, 513 5 of 20 Figure 2. Proposed taxonomy of explainable agentic artificial intelligence (XAAI) in healthcare. Created in BioRender. Collaco, B. (2026) https://BioRender.com/3eyye5r (accessed on 12 February 2026). Explainability was categorized as intrinsic when explanations were generated as part of the system’s reasoning or decision-making workflow (e.g., structured deliberation, explicit reasoning steps, rule-based justification, or argumentation procedures), post hoc when explanations were produced after inference without influencing the underlying decision process (e.g., feature attribution, saliency maps, or SHAP/LIME-style methods), and hybrid when both intrinsic and post hoc mechanisms were combined within the same system [12,18]. The scope of explanation was defined as local when explanations pertained to individual decisions, instances, or queries; global when explanations aimed to characterize overall system behavior, decision logic, or generalizable rules; and both when systems supported multiple levels of explanation [17,18]. With respect to specificity, explainability was classified as model- or system-specific when it depended on the structure of the underlying system (as is common for intrinsic approaches), or model-agnostic when explanation methods could be applied across different model types as external explainers, typically in post hoc settings. Finally, explanation form was categorized based on how explanations were presented to users, including textual explanations (e.g., step-by-step rationales, reflective critiques, or narrative justifications), feature- or concept-based explanations (e.g., attribution over input variables or human-interpretable concepts, such as saliency or SHAP-style importance), and example-based explanations, in which justifications were supported using retrieved external information such as clinical guidelines, scientific literature, databases, ontologies, or knowledge-graph paths [12,17,18]. We also extracted reported outcomes related to system performance, interpretability, transparency, and trustworthiness, as described by the study authors. Data extraction was conducted with an emphasis on conceptual consistency rather than implementation detail, ensuring that similar explainability mechanisms were classified under a common category across studies. Extracted data were synthesized descriptively and narratively, with findings https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 6 -->

Bioengineering 2026, 13, 513 6 of 20 summarized in tabular form and complemented by a qualitative synthesis to identify recurring explainability patterns, methodological trends, and gaps in current explainable agentic AI research within healthcare and biomedicine. In addition to predefined extraction variables, inductive observations were made during synthesis to identify recurring themes and gaps in reporting, including aspects not consistently or explicitly described across studies. A formal meta-analysis was not performed due to the substantial heterogeneity of the included studies. 3. Results 3.1. Study Screening and Selection The initial search across the four databases identified 1102 records. After duplicate removal, 1042 studies underwent title and abstract screening, of which 72 were retained for full-text review. Of these, articles were excluded due to a lack of agentic features (n = 27), a lack of explainability features or an unclear approach (n = 17), a lack of healthcare applications (n = 12), or insufficient reported outcomes (n = 7). Ultimately, nine studies met all inclusion criteria and were included in the final synthesis on 15 December 2025 [19–27]. The screening process is summarized in Figure 3, and baseline characteristics and main clinical findings are presented in Table 1.

Figure 3. PRISMA flow chart of included studies. https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 7 -->

Bioengineering 2026, 13, 513 7 of 20 Table 1. Baseline characteristics of included studies. Study,


### Year Country Study



### Design



### XAAI


Name Domain Main Clinical Task Key Agentic Features Included Agents


### Alam


2025 [20] Germany Proof-ofconcept CBM-RAG Radiology,


### CDSS


Chest X-ray disease


### classification and



### report generation


• Autonomy • Multiagent framework • Task decomposition


### and orchestration


• Tool use • Pneumonia Agent • COVID-19 Agent • Normal Agent • Radiologist Agent • Report


### Writer Agent



### Chan


2025 [27] China Proof-ofconcept ENTAgents Otolaryngology,


### CDSS QA


• Autonomy • Multi-agent


### framework


• Task decomposition


### and orchestration


• Tool use • Drafter Agent • Revisor Agent • Supervisor Agent • Search Agents


### Hong


2024 [21] China Proof-ofconcept


### ArgMedAgentN CDSS



### Clinical decision


reasoning (treatment/medication decisions) • Autonomy • Multi-agent


### framework


• Task decomposition


### and orchestration


• Tool use • Generator Agent(s) • Verifier Agent • Reasoner Agent


### Huang


2025 [22] China Retrospective validation ADAM-1 Neurology,


### CDSS


Alzheimer’s disease detection/classification + reporting • Autonomy • Multi-agent


### framework


• Task decomposition


### and orchestration


• Tool use • Computational


### Agent


• Summarization


### Agent


• Classification Agent


### Inoue


2025 [19] USA Retrospective


### validation DrugAgent Biomedicine


Drug–target


### interaction



### prediction


• Autonomy • Multi-agent


### framework


• Task decomposition


### and orchestration


• Tool use • Coordinator Agent • AI Agent • KG Agent • Search Agent • Reasoning Agent Li 2026 [23] China Retrospective


### validation EMAI Radiology Report



### summarization


• Autonomy • Multi-agent


### framework


• Task decomposition


### and orchestration


• Tool use • Manager Agent • Experience


### Retrieval Agent


• Report


### Retrieval Agent


• Findings


### Analysis Agent


• Impression


### Composition Agent



### Ozgun


2025 [24] Netherlands Proof-ofconcept DSM5A-


### gentFlow


Psychiatry,


### CDSS



### Mental health



### screening



### and diagnosis


• Autonomy • Multi-agent


### framework


• Task decomposition


### and orchestration


• Tool use • Therapist Agent • Client Agent • Diagnostician


### Agent



### Pickard


2025 [25] USA Proof-ofconcept BRAD Biomedicine


### Automated



### biomarker


discovery,


### enrichment


analysis, and


### report generation


• Autonomy • Task decomposition


### and orchestration


• Tool use • BRAD Agent https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 8 -->

Bioengineering 2026, 13, 513 8 of 20 Table 1. Cont. Study,


### Year Country Study



### Design



### XAAI


Name Domain Main Clinical Task Key Agentic Features Included Agents Xie 2024 [26] USA Retrospective


### validation CASSIA Biomedicine



### Cell type



### annotation of


single-cell RNAsequencing data • Autonomy • Multiagent framework • Task decomposition


### and orchestration


• Tool use • Annotator Agent • Validator Agent • Formatting Agent • Quality


### Scoring Agent


• Reporter Agent The table summarizes country of origin, study design, system name, clinical or biomedical domain, primary task, core agentic properties (autonomy, task decomposition, orchestration, tool use, and multi-agent structure), and the composition of agents within each framework. CDSS = clinical decision support system; QA = question-answering; KG = knowledge graph. 3.2. Study Baseline Characteristics The included studies were published between 2024 and 2026 and evaluated XAAI systems across a range of experimental and validation settings. Study designs varied, with several studies representing proof-of-concept implementations (e.g., CBM-RAG, ENTAgents, ArgMed-AgentN, DSM5AgentFlow, and BRAD) [ 20,21,24,25,27]. In contrast, others incorporated retrospective validation using benchmark or real-world datasets (e.g., ADAM-1, DrugAgent, EMAI, and CASSIA) [19,22,23,26]. Importantly, no studies reported prospective clinical deployment and should be interpreted as being at early stages of development, with varying proximity to clinical applicability. Application domains spanned radiology, otolaryngology, neurology, psychiatry, and broader biomedical research tasks, reflecting both direct clinical use cases and upstream discovery or annotation workflows relevant to healthcare innovation. The primary clinical and biomedical tasks addressed included clinical decision support systems (CDSSs) [20–22,24,27], question answering (QA) [27], mental health screening and assessment [24], diagnostic and report generation or summarization [20,22,23], drug–target interaction prediction [19], biomarker discovery [25], and single-cell annotation [26]. Studies were conducted predominantly in China and the United States, with additional contributions from Germany and the Netherlands. Across domains, agentic systems were evaluated against single-agent large language model (LLM) baselines, traditional machine learning models, or non-reasoning pipelines, enabling comparative assessment of both performance and interpretability-related outcomes. 3.3. Overview of Agentic Systems Across the included studies, agentic AI systems demonstrated a diverse yet convergent set of architectural patterns. Although additional agentic characteristics were identified in individual studies, such as adaptability and memory [5,28], the heterogeneity of reporting and implementation made exhaustive enumeration impractical; therefore, we synthesized the most consistently reported and conceptually central features to provide a structured, comparable overview. Importantly, this also underscores that the included systems differed in the degree of agentic behavior, reflecting a spectrum of implementations with varying levels of autonomy, task decomposition, tool use, and coordination [ 1]. These features reflected a shared emphasis on autonomy, task decomposition, and structured decisionmaking (Figure 4). https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 9 -->

Bioengineering 2026, 13, 513 9 of 20 Figure 4. Core architectural components of XAAI in healthcare. Created in BioRender. Collaco, B. (2026) https://BioRender.com/3eyye5r (accessed on 12 February 2026). Autonomy was operationalized through explicit planning, execution, and termination of tasks, including information retrieval, reasoning, verification, and report generation. Following an initial user input, systems executed multi-step reasoning or analytical workflows without requiring human intervention during inference. Even in systems employing a single agent (e.g., BRAD), autonomy was achieved through internal orchestration of tools and workflow stages rather than through agent–agent interaction [25]. Building upon this autonomous foundation, most systems adopted explicit multi-agent frameworks, defining multiple agents with distinct and complementary roles. These architectures contrasted with the single-agent, tool-augmented design observed in BRAD [25], where specialization was achieved via modular tools rather than separate agents. Multiagent systems were predominantly role-based, with agents assigned to cognitively separable subtasks such as drafting, verification, retrieval, synthesis, supervision, or reporting [22,26,27]. Despite this shared multi-agent structure, coordination strategies varied across studies. Some systems employed hierarchical control, with a manager or coordinator agent governing execution order and termination, such as EMAI and DrugAgent [19,23]. Others relied on iterative or recursive interaction patterns, such as drafter–revisor–supervisor loops for ENTAgents [27], generator–verifier cycles for ArgMed-Agents [21], or annotator– validator refinement loops for CASSIA [26]. Dialogue-centric coordination was observed in DSM5AgentFlow, where the therapist and client agents interacted before the diagnostician agent performed diagnostic reasoning [24]. Additionally, explicit task decomposition was a consistent feature across systems, with complex clinical or biomedical objectives divided into logically distinct subtasks. For example, CBM-RAG separated disease-specific reasoning from report synthesis [20]; ADAM-1 distinguished computational analysis from narrative interpretation [ 22]; and CASSIA partitioned annotation, validation, quality scoring, and reporting into discrete stages [26]. Orchestration was generally sequential but adaptive, allowing for iterative refinement when uncertainty or low confidence was detected. Tool use was universal. Agents interacted with external resources, including biomedical literature databases, clinical guidelines, knowledge graphs, enrichment platforms, https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 10 -->

Bioengineering 2026, 13, 513 10 of 20 statistical software, and machine-learning models. Retrieval-augmented generation (RAG) was frequently incorporated to ground reasoning in external evidence, particularly in systems aiming to mitigate hallucinations or enhance reliability, such as CBM-RAG, DrugAgent, DSM5AgentFlow, CASSIA, and BRAD [19,20,24–26]. Taken together, these studies illustrate a spectrum of agentic designs, ranging from single-agent, tool-orchestrating systems to deeply modular multi-agent frameworks incorporating iterative self-correction and quality control. Despite architectural variation, all systems shared core agentic properties, autonomy, goal-directed execution, task decomposition, and tool interaction, supporting their classification as explainable agentic AI systems within clinical and biomedical contexts [2,5,28]. 3.4. Explainable Methods Used Across included studies, explainability was predominantly implemented as intrinsic and workflow-native, with explanations generated during execution and less appended through standalone post hoc modules (Table 2). This pattern reflects the fact that all systems relied on multi-agent workflows in which intermediate reasoning states, rolespecific outputs, and verification steps were naturally surfaced as user-facing rationales. As a result, explanations were embedded within the agentic process itself rather than layered externally after inference [21,24,27]. Table 2. Explainability characteristics of included XAAI systems in healthcare. Study, Year Scope Specificity Type Approach Explanation Form Main Clinical Findings


### Alam


2025 [20] Local Modelspecific Intrinsic +


### Post hoc


• CBM-based


### classification


• Multi-agent


### RAG workflow


• Saliencybased attribution • Feature-based: Clinical concepts, contribution scores,


### saliency heatmaps


• Textual: Natural-language reports, CoT,


### ReAct reasoning


• Example-based:


### Retrieved



### clinical guidelines


• Performance:


### Improved



### classification and



### report generation


• Interpretability: Concept-linked


### visual and



### textual explanations


• Trust/Usability:


### Reduced


hallucinations; improved transparency


### Chan


2025 [27] Local Modelspecific Intrinsic • Multi-agent


### LLM CDSS


• RAG + role-based workflow • CoT reasoning • Textual: CoT reasoning, stepwise


### agent outputs


• Example-based:


### Retrieved clinical



### guidelines or



### contextual cases


• Performance:


### Improved QA



### accuracy


(e.g., +11.3%) • Interpretability: Clearer,


### structured reasoning


• Trust/Usability: Self-correction improved transparency


### Hong


2024 [21] Local Modelspecific Intrinsic • Multi-agent


### argumentation



### framework


• Argumentation graph + symbolic


### solver


• Iterative self-argumentation • Textual: structured argumentation steps, critical questions,


### explicit reasoning


traces, competing


### clinical decisions


and counter-arguments • Performance: Higher accuracy vs. CoT/direct


### generation


• Interpretability:


### Explicit reasoning



### and alternative



### comparison


• Trust/Usability:


### Improved decision



### transparency


https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 11 -->

Bioengineering 2026, 13, 513 11 of 20 Table 2. Cont. Study, Year Scope Specificity Type Approach Explanation Form Main Clinical Findings


### Huang


2025 [22] Local +


### Global



### Mixed


(specific and agnostic) Intrinsic + Post-hoc • Multi-agent


### reasoning



### framework


(microbiome + clinical data) • RAG +


### CoT reasoning


• SHAP-enhanced


### XGBoost integration


• Feature-based: SHAP importance,


### diversity metrics


• Textual: structured


### CoT summaries and



### classification



### rationales


• Example-based:


### retrieved



### biomedical evidence


• Performance:


### Higher and more


stable F1 vs. XGBoost • Interpretability:


### Combined feature



### attribution


+ reasoning • Trust/Usability:


### Improved



### decision traceability



### Inoue


2025 [19] Local Modelspecific Intrinsic • Multi-agent LLM-based framework for drug–


### target prediction


• ML (DeepPurpose) + KG +


### literature integration


• Coordinatorbased orchestration • Textual: step-by-step reasoning traces, agent-specific rationales, CoT and


### ReAct explanations


• Example-based:


### explicit KG paths



### and literaturederived evidence


• Performance: Achieved 45% improvement F1 vs.


### nonreasoning baseline


• Interpretability: Integrated ML + KG + literature explanations • Trust/Usability:


### Improved



### transparency



### and reliability


Li 2026 [23] Local +


### Global



### Modelspecific Intrinsic


• Multi-agent


### workflow for report



### summarization


• Experience-guided


### rule induction


• Case-based retrieval • Textual: sub-finding analyses +


### correlation


rationales + induced


### experience rules


• Example-based:


### retrieved similar



### radiology reports


• Performance:


### Improved



### summarization



### accuracy


• Interpretability: Rule-based and case-linked


### explanations


• Trust/Usability:


### Improved clinician



### trust and



### error detection



### Ozgun


2025 [24] Local Modelspecific Intrinsic • Multi-agent DSM-5


### diagnostic workflow


• Therapist–client


### simulation


• RAG-grounded


### reasoning


• Textual: step-by-step


### diagnostic


rationales, criterionlinked reasoning,


### tagged evidence


• Example-based: retrieved DSM-5 passages +


### diagnostic evidence


• Performance:


### Achieved up to


77% F1 • Interpretability: Criterion-linked


### diagnostic reasoning


• Trust/Usability: Transparent, auditable assessments


### Pickard


2025 [25] Local Modelspecific Intrinsic • Agentic bioinformatics workflow • LLM + external


### tools integration


• Full logging


### and orchestration


• Textual: CoT interpretations,


### stepwise reasoning


narratives, toolselection rationales • Example-based:


### retrieved literature


excerpts,


### database citations


• Performance:


### Improved



### biomarker



### workflow accuracy


• Interpretability: Traceable, reproducible reasoning • Trust/Usability:


### Enhanced



### transparency



### and reproducibility


https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 12 -->

Bioengineering 2026, 13, 513 12 of 20 Table 2. Cont. Study, Year Scope Specificity Type Approach Explanation Form Main Clinical Findings Xie 2024 [26] Local Modelspecific Intrinsic • Multi-agent LLM


### framework for


RNA-seq annotation • Modular


### agent workflow


• Optional RAG +


### validation agents


• Textual: structured step-by-step reasoning,


### validation


narratives, quality and


### confidence reports


• Example-based:


### retrieved marker


genes, ontology hierarchies,


### databasesupported evidence


• Performance:


### Improved



### annotation


accuracy 12–41% • Interpretability: Transparent,


### auditable reasoning


• Trust/Usability:


### Confidence scoring


+ reduced


### hallucinations


The table summarizes the scope (local vs. global), model specificity, explainability type (intrinsic vs. post hoc), implementation approach, explanation form (textual, feature-/concept-based, example-based), and reported clinical or biomedical findings for each system. CBM = Concept Bottleneck Model; RAG = Retrieval-Augmented Generation; LLM = Large Language Model; CoT = Chain-of-Thought; ML = machine learning; KG = knowledge graph; CDSS = clinical decision support system. In terms of explanation form, textual explanations were universal. These typically consisted of stepwise reasoning traces, structured narratives, or clearly delineated outputs from specialized agent roles. In addition, most systems incorporated example-based grounding, operationalized as explicit links to retrieved clinical guidelines, biomedical literature, databases, ontologies, or knowledge graph path [19,25,26]. Such grounding mechanisms were especially prevalent in systems that integrated retrieval into their inference pipelines, thereby supporting traceability and reducing hallucination risk. In practice, intrinsic explainability was most commonly operationalized through textual and example-based explanation forms, whereas feature- or concept-based explanations were primarily associated with post hoc methods. These were comparatively uncommon and appeared only in systems that embedded structured predictive components amenable to attribution, including saliency and concept bottleneck representations in CBM-RAG and SHAP-based feature importance in ADAM-1. Consistent with this distribution, post hoc explainability was not used as a standalone strategy but appeared exclusively in hybrid systems that combined intrinsic agent reasoning with attribution-based methods [20,22]. Notably, these hybrid approaches may more closely approximate what is traditionally considered mechanistic explainability, as they integrate process-level transparency with variable- or feature-level attribution. In this setting, intrinsic reasoning traces describe how decisions are constructed within the agentic workflow, while attribution-based methods provide insight into which inputs contributed to those decisions. When aligned, these complementary perspectives can enhance interpretability and offer partial verification of model behavior, bringing such systems closer to mechanistically informative explanations than purely reasoning-based approaches. By contrast, systems such as DSM5AgentFlow, although providing structured, evidence-grounded rationales linking patient responses to DSM-5 criteria, primarily generate reasoning narratives that are not formally validated against the underlying decision process and should therefore be interpreted as process-level interpretability [24]. However, the degree of alignment between reasoning outputs and underlying decision mechanisms remains uncertain and requires further validation. Regarding scope, most studies provided only local explanations, meaning they justified individual cases, queries, or decisions and did not characterize the overall system decision logic. Only two systems supported both local and global explanation layers: ADAM-1 combined instance-level rationales with population-level feature-attribution summaries [22], and EMAI produced case-level explanations alongside generalized “exhttps://doi.org/10.3390/bioengineering13050513

---

<!-- Page 13 -->

Bioengineering 2026, 13, 513 13 of 20 perience” rules induced from historical report clusters [23]. The relative scarcity of global explainability layers may suggest that current XAAI implementations prioritize runtime transparency over aggregate system-level characterization. A consistent alignment between application type and explanation form was also observed. Systems focused on CDSSs, screening, and biomedical reasoning (e.g., ENTAgents, DrugAgent, DSM5AgentFlow, BRAD, and CASSIA) primarily relied on a “reasoning + evidence” paradigm, combining textual rationales with explicit grounding in retrieved sources [19,24–27]. In contrast, feature-/concept-based explanations appeared only in studies that intentionally incorporated explainable tools into the pipeline (e.g., post hoc explainability). ArgMed-Agents was methodologically distinctive in its structured argumentation framework; however, its user-facing explanations remained textual, presented as organized reasoning traces rather than attribution maps or feature weights [21]. In summary, the current XAAI landscape in healthcare appears to be centered on runtime textual justification strengthened by evidence grounding. At the same time, global explainability and attribution-based transparency remain comparatively limited and largely confined to hybrid designs. Importantly, given the modest number of eligible studies and the early stage of this research area, these patterns should be interpreted cautiously as indicative of emerging design tendencies. In addition, although transparency and interpretability were frequently described through reasoning traces and evidence grounding, explicit mechanisms for human oversight, clinician validation, and intervention points were not consistently reported across studies, limiting systematic comparison of how such oversight is operationalized in current XAAI systems. 3.5. Main Clinical Findings Across application domains, reported outcomes of XAAI systems can be broadly categorized into performance improvements, interpretability-related benefits, and trust or usability-related effects. Overall, studies reported generally favorable trends across these domains relative to single-agent or non-reasoning baselines, though these findings were based on heterogeneous evaluation frameworks. In radiology, systems such as CBM-RAG and EMAI were reported to demonstrate performance improvements through enhanced classification and report summarization accuracy. In parallel, interpretability benefits were achieved by linking visual regions to clinically meaningful concepts and by generating evidence-grounded reports, yielding structured, human-interpretable outputs. These systems also reported improvements in trust-related metrics, including reduced hallucinations and increased perceived reliability of generated reports [20,23]. For CDSSs and specialty QA, multi-agent workflows such as ENTAgents demonstrated performance gains over baseline LLM approaches, particularly through self-correction mechanisms. Interpretability-related benefits were reflected in clearer and more comprehensive reasoning narratives [21]. Similarly, ArgMed-Agents improved performance relative to direct generation and CoT baselines while enhancing interpretability by making reasoning processes more explicit, particularly in clarifying why specific clinical options were selected or rejected [27]. In neurology, particularly for Alzheimer’s disease detection and reporting, ADAM-1 achieved higher and more stable F1 scores than traditional machine learning models. Interpretability was supported by integrating intrinsic reasoning and post hoc feature attribution, producing decision-linked explanatory outputs [22]. In psychiatry, DSM5AgentFlow reported F1 scores up to 77%, while interpretability-related benefits included structured, criteria-based reasoning. Trust and usability-related claims were reflected in the generation https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 14 -->

Bioengineering 2026, 13, 513 14 of 20 of transparent and auditable diagnostic assessments, although these were not formally evaluated in user-centered studies [24]. In biomedical applications, including drug–target interaction prediction (DrugAgent), biomarker discovery (BRAD), and single-cell annotation (CASSIA), agentic pipelines demonstrated performance gains in predictive and analytical tasks. Interpretability-related benefits were observed through the integration of structured evidence sources, such as knowledge graphs, literature retrieval, and citation logs, enabling traceable reasoning processes. In CASSIA, multi-agent reasoning combined with confidence and consensus mechanisms improved annotation accuracy by 12–41% across large-scale cell populations. Trust-related features, such as confidence scoring and auditability of reasoning steps, were also reported, although their impact on real-world decision-making remains to be established [19,25,26]. 4. Discussion This scoping review maps an emerging body of work on XAAI in healthcare and related domains, identifying both convergent architectural patterns and important gaps in evaluation and reporting, with a focus on explainability as an operational property. Across the included studies, agentic systems were reported to demonstrate autonomy, goaldirected execution, explicit task decomposition, and tool use. Most adopted multi-agent frameworks assigned specialized roles, such as drafting, verification, retrieval, synthesis, and reporting, and coordinated them through iterative refinement or hierarchical control. These architectural features are broadly consistent with descriptions of agentic AI as systems that pursue complex goals through planning, tool invocation, and adaptive multi-step workflows [29]. These same architectural characteristics help explain why explainability in XAAI is typically embedded within the workflow itself rather than implemented as a separate post hoc interpretability layer, a central finding of this review. In contrast to traditional AI systems, where explanations are often appended after inference, explanations in XAAI are generated during execution as part of the agentic process. The prevalence of multiagent workflows naturally produces intermediate reasoning states, role-specific outputs, verification steps, and tool traces that can be surfaced as user-facing rationales [30]. In practical terms, XAAI in healthcare appears to be process-explainable first: clinicians can inspect how an output was produced, who performed which subtask, in what order, and with which tools, even when the internal model parameters remain opaque. Importantly, although agentic systems often expose structured reasoning trajectories, these should not be assumed to represent causally faithful decision-making processes, as such explanations may reflect plausible or post hoc rationalizations rather than the true mechanisms underlying model outputs. The form that this intrinsic explainability takes further clarifies the current landscape. Textual explanations were consistently reported across included systems, typically presented as step-by-step reasoning traces, structured narratives, or explicitly labeled outputs from distinct agent roles. In addition, example-based grounding, operationalized through explicit links to retrieved literature, clinical guidelines, database entries, or knowledge graph paths, was also common. The widespread integration of retrieval mechanisms likely reflects an effort to enhance traceability and mitigate hallucinations within agentic pipelines. By contrast, feature- or concept-based explanations appeared only in systems incorporating conventional predictive components amenable to attribution, such as saliency maps, concept bottleneck representations, or SHAP analyses over structured variables [31–33]. These systems were the only ones classified as hybrid (intrinsic plus post hoc), whereas the remainder relied exclusively on intrinsic mechanisms. Collectively, this distribution suggests https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 15 -->

Bioengineering 2026, 13, 513 15 of 20 that, in the current literature, explainability in agentic healthcare systems is predominantly delivered as narrative justification and evidence citation rather than as faithful attribution of internal model variables. In other words, XAAI is currently described mainly in terms of form (what is shown) and process (how the system proceeded), while deeper mechanistic transparency remains uncommon unless explicitly engineered through structured predictive models. Closely related to the explanation form is the issue of scope. Most systems were reported to support local explanations, providing rationales for individual cases, queries, or outputs. Only a small subset offered both local and global explanation layers, typically by combining case-level reasoning with population-level summaries such as aggregate feature importance or generalized experience rules derived from historical clusters. This imbalance is noteworthy because global explainability, understanding how a system behaves across cases, is critical for governance, calibration, bias detection, and safe deployment [ 34,35]. Reliance on local explanations alone may limit the ability to detect systematic failure modes, brittle tool dependencies, or performance drift over time. When situated within the broader XAI literature, the explainability profile of XAAI appears to differ in several respects from that of traditional, non-agentic healthcare AI. In conventional clinical machine learning, explainability has often centered on post hoc feature-attribution methods applied to static predictive models trained on imaging or structured electronic health record data [ 31,36]. These approaches typically emphasize identifying influential inputs and have been associated with ongoing concerns regarding faithfulness, stability, and interpretability [ 37–39]. In contrast, agentic systems consist of orchestrated workflows combining language models, tools, retrieval modules, and verification loops. Consequently, explainability may shift from feature attribution toward narrative reasoning traces, evidence grounding, and tool provenance. While this form of process-level transparency may align with aspects of clinical reasoning, it does not necessarily ensure that explanations are causally tied to underlying decision mechanisms. Accordingly, evaluation paradigms developed for classical XAI may not fully translate to agentic systems. Instead, XAAI may benefit from complementary assessment approaches focused on workflow fidelity, such as verifying whether cited evidence and tool outputs meaningfully contribute to decisions, alongside conventional measures of performance and interpretability [40]. Importantly, agentic design alone does not guarantee explainability. Beyond the systems included in this review, a growing number of healthcare agentic frameworks emphasize autonomy, compliance, or planning capabilities without explicitly engineering runtime explanation mechanisms. For example, the Compliance Agentic Model (CAM) proposed by Menezes et al. (2025) conceptualizes transparency primarily at the governance level, through auditability, policy enforcement, and supervisory monitoring, rather than as structured, case-specific explanations embedded within clinical workflows [41]. While exposing intermediate reasoning steps or retrieved evidence may create the appearance of transparency, it does not necessarily ensure that explanations are well-defined, verifiable, or clinically interpretable. Similarly, GPT-Plan (Wang et al., 2025) operationalizes multi-step clinical reasoning through autonomous planning and tool invocation [42], and ChatExosome (Yang, 2025) integrates deep learning with retrieval-augmented language modeling to support hepatocellular carcinoma diagnosis [43]. Although both systems demonstrate clear agentic properties, explainability is primarily conveyed through conversational outputs, planning traces, or cited sources rather than through explicitly defined and systematically evaluated explanation mechanisms. Taken together, these examples illustrate that transparency at the level of governance or reasoning transcripts does not inherently translate into structured, https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 16 -->

Bioengineering 2026, 13, 513 16 of 20 clinically actionable explainability. This distinction underscores a critical point: explainable agentic AI requires deliberate architectural integration of runtime explanation mechanisms, rather than assuming that autonomy, regulatory alignment, or access to reasoning artifacts alone will yield meaningful interpretability in safety-critical clinical contexts. In this regard, the apparent predominance of intrinsic, workflow-native explainability aligns with international regulatory and governance frameworks (e.g., the EU AI Act and FDA framework) that emphasize transparency, traceability, documentation, and human oversight in healthcare AI [ 44–46]. However, explicit mechanisms for structured human-in-the-loop oversight were rarely described in the included studies, as reported in the qualitative synthesis of the included studies’ system designs, and none clearly operationalized how clinicians or domain experts would supervise, validate, or intervene in autonomous, agentic workflows. This gap is particularly notable given that regulatory guidance consistently frames human oversight not merely as a design principle but as an enforceable safety requirement in high-risk AI systems [47,48], and as a foundational condition for achieving trustworthy agentic AI in clinical settings (Figure 5). The nature of workflow-native explainability itself introduces additional safety considerations. Textual rationales and retrieved evidence can enhance transparency; however, they may also introduce new failure modes, including plausible but incorrect reasoning narratives, weakly linked citations, or incomplete provenance between tool outputs and final recommendations [37,49,50]. These risks underscore the need for verifiable explainability, in which citations are linked to specific retrieved passages, tool outputs are deterministically preserved and referenced, intermediate agent states are logged with dependencies, and systems can surface uncertainty, disagreement, or conflicting evidence when present. Encouragingly, several included studies incorporate partial safeguards, such as verifier agents, confidence scoring, and explicit evidence tagging, indicating an emerging pathway toward more robust oversight mechanisms. Figure 5. Trustworthy explainable healthcare agentic AI workflow. Created in BioRender. Collaco, B. (2026) https://BioRender.com/3eyye5r (accessed on 12 February 2026). Despite these insights, the conclusions of this review must be interpreted in light of several limitations. The number of studies included remains modest, reflecting the field’s https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 17 -->

Bioengineering 2026, 13, 513 17 of 20 early stage, and most systems were evaluated in experimental or proof-of-concept settings rather than in prospective clinical deployments. Furthermore, substantial heterogeneity in tasks, architectures, datasets, and reporting practices limits direct comparison across systems. In addition, reported outcomes related to performance, interpretability, transparency, and trustworthiness were extracted as described by study authors and were not independently verified or standardized, limiting their direct comparability across studies. The observed dominance of textual and example-based intrinsic explainability should therefore be considered a snapshot of a rapidly evolving literature rather than a definitive characterization of mature clinical implementations. Moreover, while it is necessary to capture recent developments in this rapidly evolving field, the inclusion of preprints and non-peer-reviewed sources introduces potential variability in methodological rigor and reporting quality. Additionally, the explainability taxonomy applied in this review, while grounded in established XAI frameworks, was adapted to XAAI and has not undergone formal validation; therefore, it should not be interpreted as a definitive framework. Finally, the eligibility criteria requiring explicit reporting of explainability features may have excluded agentic AI systems with implicit or underreported explainability, potentially introducing a selection bias toward systems already framed as explainable. Within these constraints, several directions for future research become evident. First, standardized evaluation of explanations is urgently needed, as most studies emphasize performance gains and qualitative interpretability claims without systematically assessing explanation fidelity, clinician comprehension, or impact on decision quality [ 51–53]. In parallel, future work should aim to refine and validate explainability taxonomies tailored to agentic AI systems, to support more consistent evaluation and comparison across studies. Second, global explainability and monitoring capabilities should be strengthened to support governance and post-deployment oversight. Third, hybrid approaches that combine workflow-level transparency with mechanistic model-level explanations (when structured predictive components are present) may help bridge process explainability with variable-level understanding. In particular, future research should distinguish between plausibility and causal faithfulness of explanations, ensuring that reasoning trajectories accurately reflect the mechanisms underlying model outputs. Finally, human factors and workflow integration deserve deeper investigation. Explanations must not only exist but also be usable, align with clinical reasoning practices, support efficient verification under time constraints, facilitate meaningful human supervision, and avoid cognitive overload from multi-agent outputs [53]. Systematic evaluation of how clinicians interact with agentic explanations, including override behavior, trust calibration, and error detection, will be critical for translating XAAI from experimental prototypes to safely governed clinical systems. 5. Conclusions This scoping review demonstrates that XAAI in healthcare is an emerging but rapidly evolving field characterized by multi-agent, tool-augmented systems that can integrate explainability directly into their execution workflows. Across included studies, explainability was predominantly intrinsic and local, delivered through textual rationales frequently grounded in external evidence. At the same time, feature- or concept-based and global explanation mechanisms were comparatively rare and largely confined to hybrid architectures. These findings suggest that current XAAI systems tend to prioritize process transparency and evidence traceability over mechanistic model-level attribution. Although promising, the evidence base remains limited and largely experimental, underscoring the need for stanhttps://doi.org/10.3390/bioengineering13050513

---

<!-- Page 18 -->

Bioengineering 2026, 13, 513 18 of 20 dardized evaluation frameworks, clearer reporting of agentic and explanatory capabilities, and stronger validation in real-world clinical settings. Advancing XAAI will require balancing autonomous multi-agent reasoning with robust, verifiable, and clinically meaningful explanations to ensure safe, trustworthy deployment in healthcare environments. Supplementary Materials: The following supporting information can be downloaded at https: //www.mdpi.com/article/10.3390/bioengineering13050513/s1. Supplementary Document S1: Preferred Reporting Items for Systematic reviews and Meta-Analyses extension for Scoping Reviews (PRISMA-ScR) Checklist; Supplementary Document S2: Full Search Strategy Conducted on 24 November 2025. Author Contributions: Conceptualization, B.G.C. and A.J.F.; Methodology, B.G.C., S.P ., A.G. and S.A.H.; Validation, B.G.C.; Formal analysis, B.G.C.; Investigation, B.G.C., S.P ., A.G. and S.A.H.; Data curation, B.G.C.; Writing—original draft preparation, B.G.C., C.A.G.-C. and S.A.H.; Writing—review and editing, A.J.F., N.G.W., N.G., R.R. and E.O.H.; Supervision, A.J.F.; Project administration, A.J.F. All authors have read and agreed to the published version of the manuscript. Funding: This research and the APC were funded by Schmidt Sciences; Richard M. Schulze Family Foundation, and Gerstner Philanthropies. No grant number applicable. Data Availability Statement: The data supporting the findings of this review are available within the article and its Supplementary Materials. Extracted information from the included studies is summarized in the main text and tables. Acknowledgments: The figures were created in BioRender. Collaco, B. (2026). This work is supported by Mayo Clinic and the generosity of Schmidt Sciences; the Richard M. Schulze Family Foundation; and Gerstner Philanthropies. These entities had no involvement in the study design, the collection, analysis, and interpretation of data, the writing of the report, or the decision to submit the paper for publication. Declaration of AI and AI-assisted technologies in the writing process: During the preparation of this work the authors used ChatGPT 5.2 to improve the clarity of the written content and to review the paper. After using this tool/service, the authors reviewed and edited the content as needed and take full responsibility for the content of the publication. Conflicts of Interest: The authors declare no conflicts of interest.


### References


1. Collaco, B.G.; Haider, S.A.; Prabha, S.; Gomez-Cabello, C.A.; Genovese, A.; Wood, N.G.; Bagaria, S.P .; Gopala, N.; Tao, C.; Forte, A.J. The Role of Agentic Artificial Intelligence in Healthcare: A Systematic Review. npj Digit. Med. 2026. [CrossRef] 2. Acharya, D.B.; Kuppan, K.; Divya, B. Agentic AI: Autonomous Intelligence for Complex Goals—A Comprehensive Survey. IEEE Access 2025, 13, 18912–18936. [CrossRef] 3. Karunanayake, N. Next-generation agentic AI for transforming healthcare. Inform. Health 2025, 2, 73–83. 4. Bandi, A.; Kongari, B.; Naguru, R.; Pasnoor, S.; Vilipala, S.V . The Rise of Agentic AI: A Review of Definitions, Frameworks, Architectures, Applications, Evaluation Metrics, and Challenges. Future Internet 2025, 17, 404. [CrossRef] 5. Banerjie, S.; Zhu, Y.; Freeman, I.; Machado, J.V .; Ahmed, A.; Sarker, A.; Al-Garadi, M. Agentic AI in Healthcare: A Comprehensive Survey of Foundations, Taxonomy, and Applications. Authorea Prepr. 2025. Available online: https://www.techrxiv.org/doi/full/10.36227/techrxiv.176238073.31262603/v1 (accessed on 23 April 2026). 6. Caterson, J.; Lewin, A.; Williamson, E. The application of explainable artificial intelligence (XAI) in electronic health record research: A scoping review. Digit. Health 2024, 10, 20552076241272657. [PubMed] 7. Dupreez, J.A.; McDermott, O. The use of predetermined change control plans to enable the release of new versions of software as a medical device. Expert Rev. Med. Devices 2025, 22, 261–275. [CrossRef] 8. Smuha, N.A. Regulation 2024/1689 of the Eur. Parl. & Council of June 13, 2024 (EU Artificial Intelligence Act). Int. Leg. Mater. 2025, 64, 1234–1381. [CrossRef] 9. World Health Organization. Ethics and Governance of Artificial Intelligence for Health: Large Multi-Modal Models. WHO Guidance; World Health Organization: Geneva, Switzerland, 2024. https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 19 -->

Bioengineering 2026, 13, 513 19 of 20 10. Blake, H. Transparency and Explainability in AI: Ensuring Trust and Understanding in Autonomous Decision-Making Systems. Available online: https://www.researchgate.net/publication/387419097_Transparency_and_Explainability_in_AI_Ensuring_ Trust_and_Understanding_in_Autonomous_Decision-Making_Systems (accessed on 23 April 2026). 11. Hassija, V .; Chamola, V .; Mahapatra, A.; Singal, A.; Goel, D.; Huang, K.; Scardapane, S.; Spinelli, I.; Mahmud, M.; Hussain, A. Interpreting black-box models: A review on explainable artificial intelligence. Cogn. Comput. 2024, 16, 45–74. [CrossRef] 12. Habib, A.; Abdulmahmod, O.F.; Raza, M.; Gu, Y.H.; Aydo˘ gan, M.; Al-antari, M.A. Towards Explainable AI in Agentic RetrievalAugmented Generation: A Systematic Review. In Proceedings of the 2025 9th International Artificial Intelligence and Data Processing Symposium (IDAP), Malatya, Turkiye, 6–7 September 2025; IEEE: Piscataway, NJ, USA, 2025. 13. Tricco, A.C.; Lillie, E.; Zarin, W.; O’Brien, K.K.; Colquhoun, H.; Levac, D.; Moher, D.; Peters, M.D.; Horsley, T.; Weeks, L. PRISMA extension for scoping reviews (PRISMA-ScR): Checklist and explanation. Ann. Intern. Med. 2018, 169, 467–473. 14. Ahmed, M.U.; Begum, S.; Barua, S.; Masud, A.N.; Flumeri, G.D.; Navarin, N. Enhancing Explainability, Robustness, and Autonomy: A Comprehensive Approach in Trustworthy AI. In Proceedings of the 2025 IEEE Symposium on Trustworthy, Explainable and Responsible Computational Intelligence (CITREx), Trondheim, Norway, 17–20 March 2025; IEEE: Piscataway, NJ, USA, 2025. 15. Agrawal, A. EndNote 1-2-3 Easy! Reference Management for the Professional. 2009. Available online: https://link.springer.com/ book/10.1007/978-0-387-95901-6 (accessed on 23 April 2026). 16. McGuinness, L.A.; Higgins, J.P .T. Risk-of-bias VISualization (robvis): An R package and Shiny web app for visualizing risk-of-bias assessments. Res. Synth. Methods 2021, 12, 55–61. [CrossRef] 17. Ali, S.; Abuhmed, T.; El-Sappagh, S.; Muhammad, K.; Alonso-Moral, J.M.; Confalonieri, R.; Guidotti, R.; Del Ser, J.; Díaz- Rodríguez, N.; Herrera, F. Explainable Artificial Intelligence (XAI): What we know and what is left to attain Trustworthy Artificial Intelligence. Inf. Fusion 2023, 99, 101805. [CrossRef] 18. Chaddad, A.; Peng, J.; Xu, J.; Bouridane, A. Survey of explainable AI techniques in healthcare. Sensors 2023, 23, 634. [CrossRef] 19. Inoue, Y.; Song, T.; Wang, X.; Luna, A.; Fu, T. DruGagent: Multi-Agent Large Language Model-Based Reasoning for Drug-Target Interaction Prediction. arXiv 2025, arXiv:2408.13378v4. 20. Alam, H.M.T.; Srivastav, D.; Selim, A.M.; Kadir, M.A.; Shuvo, M.M.H.; Sonntag, D. CBM-RAG: Demonstrating Enhanced Interpretability in Radiology Report Generation with Multi-Agent RAG and Concept Bottleneck Models. InCompanion Proceedings of the 17th ACM SIGCHI Symposium on Engineering Interactive Computing Systems; Association for Computing Machinery: New York, NY, USA, 2025; pp. 59–61. 21. Hong, S.; Xiao, L.; Zhang, X.; Chen, J. ArgMed-Agents: Explainable Clinical Decision Reasoning with LLM Disscusion via Argumentation Schemes. In Proceedings of the 2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM), Lisbon, Portugal, 3–6 December 2024; IEEE: Piscataway, NJ, USA, 2024. 22. Huang, Z.; Sekhon, V .K.; Sadeghian, R.; Vaida, M.L.; Jo, C.; McCormick, B.A.; Ward, D.V .; Bucci, V .; Haran, J.P . ADAM-1: An AI Reasoning and Bioinformatics Model for Alzheimer’s Disease Detection and Microbiome-Clinical Data Integration. IEEE Access 2025, 13, 145953–145967. [CrossRef] 23. Li, J.; Zhou, T.; Zhou, Z.; Wei, X.; Song, H.; Wang, Z.; Chen, Y.; Lv, H. Experience-guided multi-agent interpretable framework for radiology report summarization. Comput. Methods Programs Biomed. 2026, 273, 109078. [CrossRef] 24. Ozgun, M.C.; Pei, J.; Hindriks, K.; Donatelli, L.; Liu, Q.; Wang, J. Trustworthy AI Psychotherapy: Multi-Agent LLM Workflow for Counseling and Explainable Mental Disorder Diagnosis. In Proceedings of the 34th ACM International Conference on Information and Knowledge Management, Seoul, Republic of Korea, 10–14 November 2025; Association for Computing Machinery: New York, NY, USA, 2025; pp. 2263–2272. 25. Pickard, J.; Prakash, R.; Choi, M.A.; Oliven, N.; Stansbury, C.; Cwycyshyn, J.; Galioto, N.; Gorodetsky, A.; Velasquez, A.; Rajapakse, I. Automatic biomarker discovery and enrichment with BRAD. Bioinformatics 2025, 41, btaf159. [CrossRef] 26. Xie, E.; Cheng, L.; Shireman, J.; Cai, Y.; Liu, J.; Mohanty, C.; Dey, M.; Kendziorski, C. CASSIA: A multi-agent large language model for reference free, interpretable, and automated cell annotation of single-cell RNA-sequencing data. bioRxiv 2024. [CrossRef] 27. Chan, T.K.; Dinh, N.D. ENTAgents: AI Agents for Complex Knowledge Otolaryngology. medRxiv 2025. [CrossRef] 28. Pati, A.K. Agentic AI: A Comprehensive Survey of Technologies, Applications, and Societal Implications. IEEE Access 2025, 13, 151824–151837. [CrossRef] 29. Sapkota, R.; Roumeliotis, K.I.; Karkee, M. AI Agents vs. Agentic AI: A Conceptual Taxonomy, Applications and Challenge. arXiv 2025, arXiv:2505.10468. [CrossRef] 30. Ebrahimi, S.; Asudeh, A. A Survey on Reliability, Transparency, Accountability, and Fairness in LLM-based Multi-Agent Systems through the Responsibility Lens. submitted. 2025. Available online: https://www.researchgate.net/profile/AbolfazlAsudeh/publication/397650899_A_Survey_on_Reliability_Transparency_Accountability_and_Fairness_in_LLM-based_Multi- Agent_Systems_through_the_Responsibility_Lens/links/691933f9de8143098271909a/A-Survey-on-Reliability-TransparencyAccountability-and-Fairness-in-LLM-based-Multi-Agent-Systems-through-the-Responsibility-Lens.pdf (accessed on 23 April 2026). https://doi.org/10.3390/bioengineering13050513

---

<!-- Page 20 -->

Bioengineering 2026, 13, 513 20 of 20 31. Singh, Y.; Hathaway, Q.A.; Keishing, V .; Salehi, S.; Wei, Y.; Horvat, N.; Vera-Garcia, D.V .; Choudhary, A.; Mula Kh, A.; Quaia, E. Beyond post hoc explanations: A comprehensive framework for accountable AI in medical imaging through transparency, interpretability, and explainability.Bioengineering 2025, 12, 879. [CrossRef] 32. Dakhli, R.; Barhoumi, W. Toward a quantitative trustworthy evaluation of post-hoc XAI feature importance maps using saliencybased occlusion. In Proceedings of the 2024 IEEE/ACS 21st International Conference on Computer Systems and Applications (AICCSA); IEEE: Piscataway, NJ, USA, 2024. 33. Bhati, D.; Amiruzzaman, M.; Zhao, Y.; Guercio, A.; Le, T. A survey of post-hoc xai methods from a visualization perspective: Challenges and opportunities. IEEE Access 2025, 13, 120785–120806. [CrossRef] 34. Mienye, I.D.; Obaido, G.; Jere, N.; Mienye, E.; Aruleba, K.; Emmanuel, I.D.; Ogbuokiri, B. A survey of explainable artificial intelligence in healthcare: Concepts, applications, and challenges. Inform. Med. Unlocked 2024, 51, 101587. [CrossRef] 35. Di Martino, F.; Delmastro, F. Explainable AI for clinical and remote health applications: A survey on tabular and time series data. Artif. Intell. Rev. 2023, 56, 5261–5315. [CrossRef] 36. Mohammed, Z.K. Explainable AI in Health Care: Trust and Transparency in AI-Powered Medical Diagnosis. In The Latest Advances in the Field of Intelligent Systems; IntechOpen: London, UK, 2025. 37. Tanneru, S.H.; Ley, D.; Agarwal, C.; Lakkaraju, H. On the hardness of faithful chain-of-thought reasoning in large language models. arXiv 2024, arXiv:2406.10625. 38. Jesus, S.; Belém, C.; Balayan, V .; Bento, J.; Saleiro, P .; Bizarro, P .; Gama, J. How can I choose an explainer? An application-grounded evaluation of post-hoc explanations. In Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency ; Association for Computing Machinery: New York, NY, USA, 2021. 39. Afolabi, H.; Afolabi, Z.; Friel, E.; Roberts, J.; Ji-Xu, A.; Chen, L.; Ogbomo, E.; Imevbore, E.; Eneje, P .; El Ouahidi, W. Faithful or Just Plausible? Evaluating Faithfulness for Medical Reasoning in Closed-Source LLMs. In Proceedings of the Second Workshop on GenAI for Health: Potential, Trust, and Policy Compliance, San Diego, CA, USA, 6–7 December 2025. 40. Gorenshtein, A.; Omar, M.; Glicksberg, B.S.; Nadkarni, G.N.; Klang, E. AI agents in clinical medicine: A systematic review. medRxiv 2025. [CrossRef] 41. Menezes, V .P .; Chowdhury, M.J.M.; Mahmood, A. An Agentic Framework for Compliant, Ethical and Trustworthy GenAI Applications in Healthcare. In Proceedings of the 2025 Australasian Computer Science Week; Association for Computing Machinery: New York, NY, USA, 2025; pp. 48–54. 42. Wang, Q.; Wang, Z.; Li, M.; Ni, X.; Tan, R.; Zhang, W.; Wubulaishan, M.; Wang, W.; Yuan, Z.; Zhang, Z.; et al. A feasibility study of automating radiotherapy planning with large language model agents. Phys. Med. Biol. 2025, 70, 075007. [CrossRef] 43. Yang, Z.; Tian, T.; Kong, J.; Chen, H. ChatExosome: An Artificial Intelligence (AI) Agent Based on Deep Learning of Exosomes Spectroscopy for Hepatocellular Carcinoma (HCC) Diagnosis. Anal. Chem. 2025, 97, 4643–4652. [CrossRef] 44. Edwards, L. The EU AI Act: A summary of its significance and scope. Artif. Intell. (EU AI Act) 2021, 1, 25. 45. Veale, M.; Borgesius, F.Z. Demystifying the draft EU artificial intelligence act. arXiv 2021, arXiv:2107.03721. 46. Benjamens, S.; Dhunnoo, P .; Meskó, B. The state of artificial intelligence-based FDA-approved medical devices and algorithms: An online database. npj Digit. Med. 2020, 3, 118. [CrossRef] 47. Kandikatla, L.; Radeljic, B. AI and Human Oversight: A Risk-Based Framework for Alignment. arXiv 2025, arXiv:2510.09090. [CrossRef] 48. Vardas, E.P .; Marketou, M.; Vardas, P .E. Medicine, healthcare and the AI act: Gaps, challenges and future implications.Eur. Heart J.-Digit. Health 2025, 6, 833–839. 49. Fang, B.; Dai, X.; Karimi, S. Understanding Faithfulness and Reasoning of Large Language Models on Plain Biomedical Summaries. In Findings of the Association for Computational Linguistics: EMNLP 2024; Association for Computational Linguistics: Stroudsburg, PA, USA, 2024. 50. Matton, K.; Ness, R.O.; Guttag, J.; Kıcıman, E. Walk the talk? Measuring the faithfulness of large language model explanations. arXiv 2025, arXiv:2504.14150. [CrossRef] 51. Garg, P . Explainable AI & Model Interpretability in Healthcare: Challenges & Future Directions. Eksplorium-Bul. Pus. Teknol. Bahan Galian Nukl. 2025, 46, 104–133. 52. Bauer, S.J. Responsible Artificial Intelligence in Healthcare: Impact on Patient Trust and Satisfaction with AI-Enabled Clinical Decision Support Systems. Ph.D. Thesis, South College, Knoxville, TN, USA, 2025. 53. Gupta, N. Explainable AI for Regulatory Compliance in Financial and Healthcare Sectors: A comprehensive review. Int. J. Adv. Eng. Manag. 2025, 7, 489–494. [CrossRef] Disclaimer/Publisher’s Note: The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content. https://doi.org/10.3390/bioengineering13050513
