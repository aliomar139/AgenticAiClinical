---
title: "ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory"
first_author: "Ge"
year: 2026
doi: "10.1145/3770855.3818931"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/Ge_2026_ClinicalAgents_Multi-Agent_Orchestration_for_Clinical_Decision.pdf"
total_pages: 12
---

# ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory

**Authors/First Author:** Ge  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1145/3770855.3818931  
**Source PDF:** [Ge_2026_ClinicalAgents_Multi-Agent_Orchestration_for_Clinical_Decision.pdf](../pdf/Ge_2026_ClinicalAgents_Multi-Agent_Orchestration_for_Clinical_Decision.pdf)

---


<!-- Page 1 -->

ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory


### Zhuohan Ge



### The Hong Kong Polytechnic



### University


Hong Kong SAR, China zhuohan.ge@connect.polyu.hk Haoyang Li∗


### The Hong Kong Polytechnic



### University


Hong Kong SAR, China haoyang-comp.li@polyu.edu.hk


### Yubo Wang



### The Hong Kong University of Science



### and Technology


Hong Kong SAR, China ywangnx@connect.ust.hk


### Nicole Hu



### The Hong Kong Polytechnic



### University


Hong Kong SAR, China hulan.hu@connect.polyu.hk


### Chen Jason Zhang



### The Hong Kong Polytechnic



### University


Hong Kong SAR, China jason-c.zhang@polyu.edu.hk


### Qing Li



### The Hong Kong Polytechnic



### University


Hong Kong SAR, China csqli@comp.polyu.edu.hk


### Abstract


While Large Language Models (LLMs) have demonstrated potential in healthcare, they often struggle with the complex, non-linear reasoning required for accurate clinical diagnosis. Existing methods typically rely on static, linear mappings from symptoms to diagnoses, failing to capture the iterative, hypothesis-driven reasoning inherent in human clinicians. To bridge this gap, we introduce ClinicalAgents, a novel multi-agent framework designed to simulate the cognitive workflow of expert clinicians. Unlike rigid sequential chains, ClinicalAgents employs a dynamic orchestration mechanism modeled as a Monte Carlo Tree Search (MCTS) process. This allows an orchestrator to iteratively generate hypotheses, actively verify evidence, and trigger backtracking when critical information is missing. The foundation of this framework is a Dual-Memory architecture: a mutable working memory that maintains the evolving patient state for context-aware reasoning, and a static experience memory that retrieves clinical guidelines and historical cases via an active feedback loop. Extensive


### experiments demonstrate that ClinicalAgents achieves the best


performance among evaluated baselines, significantly enhancing both diagnostic accuracy and explainability compared to strong single-agent and multi-agent baselines. Our code is released at https://github.com/ZhuohanGe/ClinicalAgents-Code.


### CCS Concepts


•Computing methodologies → Artificial intelligence;•Applied computing→Health care information systems.


### Keywords


Large Language Models, Agent Orchestration, Multi-Agent Systems, Clinical Decision Making, Healthcare ∗Corresponding author. This work is licensed under a Creative Commons Attribution 4.0 International License. KDD ’26, Jeju Island, Republic of Korea ©2026 Copyright held by the owner/author(s). ACM ISBN 979-8-4007-2259-2/2026/08 https://doi.org/10.1145/3770855.3818931 ACM Reference Format: Zhuohan Ge, Haoyang Li, Yubo Wang, Nicole Hu, Chen Jason Zhang, and Qing Li. 2026. ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory. InProceedings of the 32nd ACM SIGKDD Conference on Knowledge Discovery and Data Mining V.2 (KDD ’26), August 09–13, 2026, Jeju Island, Republic of Korea.ACM, New York, NY, USA, 12 pages. https://doi.org/10.1145/3770855.3818931


### 1 Introduction


Clinical decision-making (CDM) is a complex, continuous process that involves evaluating evidence and patient symptoms to provide accurate diagnoses and effective treatment [10]. CDM is one of the most crucial and challenging aspects of clinical medicine and a core responsibility of physicians. It requires physicians to continuously collect information based on patients’ symptoms in a highly uncertain environment and comprehensively process multimodal data, including electronic health records (EHRs), medical imaging, and laboratory tests, dynamically update differential diagnoses, and align with medical guidelines [36, 38]. To cope with such complexity, Artificial Intelligence (AI) has emerged as a powerful auxiliary tool in healthcare [43, 48]. By automating the analysis of massive, diverse medical data, AI significantly reduces physicians’ workload and enhances the overall efficiency of the decision-making process. Modern AI approaches in healthcare can be broadly categorized into two paradigms: deep learning (DL) and pre-trained language models (PLMs). DL models, such as UNETR [13] and HiTANet [24], have demonstrated strong capability in analyzing structured data and medical imaging. With the introduction of transformer-based PLMs like Med-BERT [32] and Hi-BEHRT [21], AI systems have further advanced by capturing rich semantic patterns from structured clinical records. However, both DL and PLM-based models are fundamentally limited in their ability to perform the complex, multi-step reasoning and iterative hypothesis evaluation required for clinical decision-making. They typically lack the capacity to dynamically align with clinical guidelines, adapt to new evidence during the diagnostic process, and provide robust rationales that are essential for accuracy and trustworthiness in clinical practice. In recent years, LLMs have gained widespread attention for their superior contextual understanding and reasoning abilities [25]. Early research aimed to improve clinical reasoning by enhancing arXiv:2603.26182v2  [cs.CL]  27 May 2026

---

<!-- Page 2 -->

KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Zhuohan Ge et al. individual LLMs with advanced prompting strategies [8, 35] and reinforcement learning [47, 49]. However, as demonstrated by recent studies [8, 11, 35, 47, 49], single LLMs remain insufficient for complex clinical decision-making processes, motivating systemlevel designs that integrate retrieval, verification, and specialized modules. In response, Multi-Agent Systems (MAS) have been introduced, where multiple specialized agents collaborate to solve tasks beyond the capacity of a single model. This approach more accurately reflects the multidisciplinary nature of clinical practice. In MAS, memory management is a key design component that maintains a shared, persistent record of evidence and intermediate conclusions across agents, enabling consistent coordination across multi-round interactions. Building on this paradigm, recent frameworks employ role-playing agents (e.g., specialists and critics) [37, 41] and incorporate debate mechanisms [6, 18] or realistic workflow simulations [20, 22] to improve reasoning consensus and adaptability, where agent state is commonly maintained via conversation history and intermediate summaries. However, existing MAS for CDM still face significant challenges. First, many existing MAS are implemented with a static, pre-scripted interaction workflow, where agents act in a predetermined order, and the control flow provides limited support for replanning or backtracking when new evidence emerges. Such rigidity undermines flexibility and error recovery, making it difficult to accommodate the dynamic and uncertain nature of CDM. Second, existing MAS often treat memory as a window-bounded dialogue context, which can easily fragment, causing agents to lose critical details and drift from the overall objective. In CDM, this information loss and fragmentation can lead to unstable information exchange and inconsistent intermediate states across agents, ultimately resulting in non-convergent diagnoses. Third, many existing LLM-based diagnostic studies still treat diagnosis as a mostly static generation task, where a model reads a fixed clinical case and outputs diagnostic results. In contrast, clinical diagnosis is often described as a hypothetico-deductive process [ 29]: clinicians start with a set of hypotheses, collect evidence to narrow the search space, and iteratively revise the hypotheses until they reach diagnostic closure [9, 15]. Without this method of reasoning, MAS may overestimate how sufficient the given information is and settle on a diagnosis even when key evidence or details are missing, increasing the risk of misdiagnosis [27, 50]. To bridge these fundamental gaps, we present ClinicalAgents, a novel multi-agent framework that operationalizes the expert clinician’s cognitive workflow. Unlike existing MAS that rely on static, sequential workflows, ClinicalAgents implements a dynamic, hypothesis-driven reasoning mechanism. This mechanism orchestrates specialized agents to iteratively generate diagnostic hypotheses, actively seek verifying evidence, and refine diagnoses through continuous falsification cycles. To maintain a coherent state across multi-round interactions, we introduce a dual-memory design: a structured working memory that preserves the evolving patient state for context-aware revision, and an experience memory that encodes reusable clinical knowledge. Finally, we introduce a backtracking mechanism formulated as a Monte Carlo Tree Search (MCTS) based search process [3, 34], ensuring that clinical decisions are both rigorous and transparent. In summary, our paper makes the following major contributions: • We propose ClinicalAgents, a CDM-oriented multi-agent framework that explicitly instantiates a hypothesis-guided, evidenceseeking diagnostic loop aligned with clinicians’ hypotheticodeductive reasoning. • We design an orchestration mechanism that adaptively selects, reorders, and iterates agent actions through MCTS, overcoming the rigidity of pre-scripted workflows and enabling evidencetriggered backtracking. • We integrate a dual-memory architecture that combines a mutable working memory for state tracking with an experience memory, and uses a hybrid RAG mechanism that supports both passive augmentation and active evidence-seeking, reducing information loss and redundancy, and improving reasoning consistency across multi-round interactions. • Our experiments demonstrate that ClinicalAgents achieves stateof-the-art performance on a multi-stage clinical workflow benchmark compared with existing single-agent and multi-agent baselines. Furthermore, ablation studies, backbone sensitivity analyses, and detailed case studies further validate the framework’s robustness.


### 2 Related Work


2.1 LLMs in Clinical Decision-Making (CDM) Motivated by the strong performance on medical licensing exams, early works primarily focused on enhancing the reasoning capabilities of single LLMs for static, offline tasks through advanced prompting and fine-tuning strategies. For instance, Med-PaLM 2 [35] introduced ensemble refinement, a strategy that iteratively critiques and refines reasoning chains to improve diagnostic accuracy on USMLE-style benchmarks. Similarly, HuaTuoGPT [49] leverages hybrid feedback from distilled data and physicians to align models with medical protocols, while FineMedLM-o1 [ 47] incorporates test-time training to enhance reasoning stability during inference. While these methods excel in single-turn QA, they fundamentally treat CDM as a static prediction task rather than a dynamic process. To address the issues of hallucinations and insufficient theoretical depth in long-chain reasoning, researchers have introduced verification and retrieval mechanisms. Chain-of-Verification (CoV) [8] introduces explicit verification steps to detect and correct factual errors, thereby mitigating hallucination risks. Recognizing that CDM is not a single QA session, recent research has begun exploring agentic scaffolds to support multi-step reasoning. ReAct [46] interleaves reasoning traces with tool-using actions (e.g., retrieval), providing a general paradigm that motivates the shift from passive LLMs to active agentic systems. This approach attempts to bridge the gap between static knowledge and dynamic decision-making. However, these lines of work still largely model CDM as offline reasoning over a fixed case, lacking an explicit mechanism to surface evidence and drive iterative evidence acquisition. 2.2 Multi-Agent Systems in CDM To simulate the multidisciplinary nature of clinical practice, research has increasingly pivoted from monolithic models to MAS. Foundational frameworks like MedAgents [37] utilize role-playing mechanisms where specialized agents (e.g., diagnosticians, pharmacologists) collaborate to synthesize comprehensive medical reports.

---

<!-- Page 3 -->

ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Table 1: Important Notations.


### Notation Definition


M𝑡 work Working Memory at step𝑡, defined as⟨E 𝑡,H𝑡,𝜏𝑡⟩. Mexp Experience Memory, defined as⟨D guide,D cdc⟩. Dguide Structured guideline database. Dcdc Historical case database. K𝑡 Retrieved guideline knowledge at step𝑡. E𝑡 Accumulated evidence set at step𝑡. H𝑡 Diagnostic hypothesis set at step𝑡. E𝑚 𝑡 Missing critical evidence verified by the orchestrator. E𝑝 𝑡 Potentially missing evidence suggested byM exp. 𝑐𝑡 Confidence of the top hypothesis at step𝑡. AAction space,A=A agent∪{𝑎 rag,𝑎 back,𝑎 term}. 𝜏𝑡 Action trajectory(𝑎 0,𝑎 1,...,𝑎 𝑡). R𝑡 Reward at step𝑡. TTerminal state. 𝜂Maximum orchestration step. 𝑄(·)MCTS action-value estimate. 𝜆Balance factor in PUCT. 𝛼,𝛽,𝛾Weighting coefficients inR 𝑡 . 𝛾𝑑 Discount factor for cumulative return. O(·)LLM orchestrator. I(·) Instruction prompt (select / miss / conf / update). Φ(·)Backtracking decision function. I[·]Indicator function. 𝐼𝑚𝑝(·)Importance function. This approach is extended by ColaCare [41], which bridges EHR modeling with LLM reasoning through collaboration to enhance interpretability. To improve adaptability, MDAgents [19] dynamically adjusts team size based on medical complexity, routing simple cases to solo agents and complex ones to groups. Beyond simple collaboration, improving consensus and learning capabilities is a key focus. Kaesberg et al. [18] and ReConcile [6] demonstrated that while voting is efficient, debate mechanisms are superior for reasoning tasks. AMIE [39] highlights the potential of conversational agents optimized through self-play, while Agent Hospital [20] introduces simulation-based learning, allowing agents to evolve through interactions in a virtual environment. Tree-of-Reasoning [30] further structures these interactions into interpretable evidence trees. Recent efforts have aimed to model realistic clinical processes. MedChain [22] provides a highly realistic end-to-end diagnostic workflow, covering five key stages with personalization and sequential decision dependencies. Nevertheless, most MAS for CDM still rely on pre-scripted interaction protocols and window-bounded memory, offering limited replanning and backtracking under incomplete or evolving patient information.


### 3 Methodology


In this section, we present an overview ofClinicalAgents, a novel multi-agent system designed to enhance CDM through effective orchestration of specialized agents.


### 3.1 Framework Overview


The architecture of ClinicalAgents is built around a diverse array of specialized doctor agents that encompass the entire clinical workflow, from the initial patient visit to the final diagnosis. As illustrated in Figure 1, the framework comprises three core components: • Agent Pool: This component contains specialized agents representing specific medical roles and tasks. • Clinical Orchestrator: Serving as the executive controller, it manages task distribution, information flow, and the execution of backtracking procedures. Details are discussed in Sec. 3.2. • Dual-Memory System: This system facilitates state synchronization across agents, consisting of a mutableWorking Memory Mwork and a staticExperience Memory Mexp. Sec. 3.3 elaborates on its design and functionality. The workflow follows a rigorous sequence:Perceive→ Hypothesize → Verify→ Update. Within this cycle, the Clinical Orchestrator dynamically activates agents to generate candidate hypotheses and validates them against clinical guidelines. Crucially, this process is reinforced by an activeBacktracking Mechanism: if the verification step reveals insufficient evidence, the system reverts to the perception phase to retrieve, inspect, or request the missing information from the case record, marking it as unresolved if it remains unavailable. In the subsequent sections, we provide details on the design and implementation of these core modules.


### 3.2 Clinical Orchestrator


The Clinical Orchestrator functions as the central control unit of the ClinicalAgents framework, responsible for orchestrating the interactions and task execution across specialized agents. Overall, we formulate the agent orchestration as a memory-based Monte Carlo Tree Search (MCTS) procedure [3, 34], with a hypothesis-driven expansion strategy and a backtracking mechanism to acquire missing evidence and produce a final diagnosis. In each expansion step of the MCTS, we carry out agent selection within the Markov Decision Process (MDP) [31], where the orchestrator dynamically selects and activates the most suitable agents according to the patient’s current status and evolving diagnostic requirements. Specifically, we give our problem definition as follows: Definition 3.1 (The Memory-based MCTS Problem).In each step 𝑡, given a Markov Decision Process (MDP) defined as the tuple ⟨M𝑡 work,A,R,T,𝜂⟩, where: •M 𝑡 work is the working memory at step 𝑡, which includes the evidence setE𝑡 , hypothesis setH𝑡 , and action trajectory 𝜏𝑡 = (𝑎0,𝑎 1,···,𝑎 𝑡): M𝑡 work =⟨E 𝑡,H𝑡,𝜏𝑡⟩(1) •Ais the action space, •Rrepresents the reward function, •T is the terminal state (e.g., clinical closure reached with a confirmed diagnosis), •𝜂is the maximum orchestration step. The objective of our MCTS is to approximate the optimal policy 𝜋∗ :M𝑡 work→A starting from step𝑡= 0, maximizing the expected information gain with reward functionR(Eq. (4)). The MDP ends when it reaches the terminal state T , or reaches the maximum orchestration step𝜂. In each step𝑡, given the working memoryM𝑡 work, the LLM orchestratorO estimates the probability of taking a specific action 𝑎 to advance the diagnosis with reward functionR. In the MDP procedure, the action spaceAincludes:

---

<!-- Page 4 -->

KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Zhuohan Ge et al. Dual-MemorySystem


### Working Memory



### Evidence



### Hypothesis



### ActionTrajector y



### Experience Memory



### MedicalGuidelines


𝑫𝒈𝒖𝒊𝒅𝒆


### HistoricalCases


𝑫𝑪𝑫𝑪 Update &Store


### Retrieval



### Task Distribution



### Agent Pool



### Treatment



### Agent



### Referral



### Agent



### Imaging



### Agent



### Doctor



### Agent



### Diagnosis



### Agent


Perceive Hypothesize Verify Update Diagnosis


### Treatment



### Clinical Orchestrator



### Select



### Explored State



### Node to Expand



### Unexplored



### State



### Root State


MCTS –based


### Orchestration


●Patient Case


### Symptoms


☷Clinical


### History


Figure 1: Overview of the ClinicalAgents framework. A Clinical Orchestrator coordinates a pool of specialized agents and a dual-memory system (working memory and experience memory) to execute an iterative Perceive–Hypothesize–Verify–Update loop with evidence-triggered backtracking. (i)A agent: It calls specific agents (e.g., image diagnosis agent, treatment agent, ...) to carry out certain tasks as needed. (ii)𝑎 rag: It calls the knowledge retrieval action from the experience memoryM exp, to provide new evidence or guidance. (iii)𝑎 back: It calls the orchestrator O to carry out backtracking and decide the backtracking point in trajectory𝜏. (iv)𝑎 term: It terminates the orchestration process when clinical closure is reached. A=A agent∪{𝑎 rag,𝑎 back,𝑎 term}.(2) With backtracking enabled, our orchestration is modeled as a searchable decision process, rather than hard-coded rules, allowing the system to revert to the perception phase when current evidence is insufficient to verify a hypothesis. Next, we introduce our reward functionR, which is based on the information gain after introducing each evidence item and making each hypothesis. LetE𝑚 𝑡 be the set of missing critical evidence at step𝑡, and let𝑐𝑡∈[ 0, 1] be the confidence of the top hypothesis ℎ𝑡∈H 𝑡 generated by the LLM. Define: E𝑚 𝑡 =LLM(E 𝑡,Imiss), 𝑐 𝑡 =LLM(ℎ 𝑡,Iconf), ΔE𝑚 𝑡 = E𝑚 𝑡−1 − E𝑚 𝑡 ,Δ𝑐 𝑡 =𝑐𝑡−𝑐𝑡−1. (3) whereE𝑚 𝑡 denotes the set of missing critical evidence and𝑐𝑡 denotes the confidence score at step𝑡,E𝑡 andH𝑡 denote the evidence set and hypothesis set at step 𝑡,Imiss andIconf denote the missing evidence detection and confidence-scoring instruction. To guide the search toward a verified conclusion, our reward function R mirrors the clinical goal of narrowing differential diagnoses, and provides positive feedback only when an action effectively reduces the evidence gap ( ΔE𝑚 𝑡 > 0) or solidifies diagnostic confidence (Δ𝑐𝑡 >0). For any non-terminal action (𝑎 𝑡 ≠𝑎 term), the reward is: R𝑡 =𝛼·max(0,ΔE 𝑚 𝑡)+𝛽·max(0,Δ𝑐 𝑡)−𝛾·I  ΔE𝑚 𝑡 ≤0∧Δ𝑐 𝑡≤0  , (4) where𝛼,𝛽,𝛾≥ 0are weighting coefficients for missing-evidence reduction, confidence improvement, and uninformative-action penalty, respectively; ΔE𝑚 𝑡 and Δ𝑐𝑡 denote the change in missing evidence and hypothesis confidence at step𝑡 (Eq. (3)). The search concludes when the terminal action𝑎term is selected, which denotes that the clinical closure is reached via a confirmed diagnosis and treatment plan; or when the maximum orchestration length𝜂 is reached without resolving diagnostic uncertainty. With the action space A and reward functionR defined, we describe the decision-making process of the orchestratorO as follows. Starting from an initialM𝑡 work (the current working memory snapshot), the orchestrator repeatedly: (i) Selects an action𝑎 𝑡∈A; (ii) Samples the nextM𝑡+1


### work with the orchestratorO considering


the currentM𝑡 work and action𝑎𝑡 , by executing the chosen agent/tool call and updating the working memory and workflow stage; (iii) Receives rewards with reward functionR, shaped to encourage evidence completion and increased top-hypothesis confidence. (iv) Repeats (i)-(iii) until the orchestration terminates. Next, we introduce our MCTS-based Expansion and Backtracking strategy. Given the currentM𝑡 work, the orchestrator modelO outputs an action selection score distributionO(𝑎|M 𝑡 work,Iselect) over all actions𝑎∈A . We first construct a candidate set by taking the top-𝐾actions: A𝐾 =TopK𝑎∈A O(𝑎|M 𝑡 work,Iselect).(5) For each candidate action𝑎∈A 𝐾 , we run𝑁 independent rollouts and estimate its action value𝑄(M𝑡 work,𝑎) at step𝑡 by the average rollout return: 𝑄(M𝑡 work,𝑎)= 1 𝑁 𝑁∑︁ 𝑖=1 𝐿𝑖∑︁ 𝑘=𝑡 𝛾𝑘−𝑡 𝑑 R(𝑖) 𝑘 , 𝑎∈A 𝐾,(6) where𝐿𝑖 is the terminal step of the𝑖-th rollout andR(𝑖) 𝑘 is the reward obtained at step𝑘 in that rollout, and𝛾𝑑∈( 0, 1] is a discount factor that bounds the cumulative return and prevents bias toward longer rollouts. For each candidate action𝑎, each rollout is initialized by

---

<!-- Page 5 -->

ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea taking𝑎 at step𝑡. During tree traversal, node selection is governed by the LLM-prior-guided Predictor and Upper Confidence bound for Trees (PUCT), which selects an action𝑎∗ at step𝑡: 𝑎∗ =arg max 𝑎∈A𝐾  𝑄(M𝑡 work,𝑎)+𝜆·O(𝑎|M 𝑡 work,Iselect),(7) where𝜆>0is a balance factor. Inspired by MCTS backpropagation, we design a novel backtracking mechanism in our orchestration that serves as a dynamic corrective measure to address diagnostic uncertainty arising from insufficient evidence. First, after each hypothesis generation, the generated hypotheses and their respective evidence are updated in the working memory M𝑡 work, and then the orchestrator model verifies whether the current evidence is adequate to support the hypothesis based onM𝑡 work. Here, with the missing key evidence set at step𝑡 asE𝑚 𝑡 in Eq. (3), if critical evidence is absent (i.e., E𝑚 𝑡 ≠∅ ), the system identifies these gaps and triggers the backtracking process. This behavior is mechanistically driven by the decision functionΦ(M 𝑡 work): Φ(M𝑡 work)=I  |E𝑚 𝑡 |>0  = ( 1,ifE 𝑚 𝑡 ≠∅ 0,otherwise (8) Next, if the evidence is insufficient (e.g., a missing CT result or a crucial symptom), our backtracking mechanism is triggered, and the orchestratorO decides where to resume the workflow. The key idea is that different missing evidence types imply different task-stage rollbacks: for example, missing imaging results should route the process back to an imaging interpretation stage, while missing history/symptoms should route back to the informationgathering stage. Formally, conditioned on the missing-evidenceE𝑚 𝑡 at step𝑡 and the updated working memoryM𝑡+1 work, the orchestrator O selects the backtracking target stage and action𝑎call (action in A): M𝑡+1 work←O(M 𝑡 work,E𝑚 𝑡 ,Iupdate), 𝑎call∼O(·|M 𝑡+1 work,Iselect). (9) 3.3 Dual-Memory System To support consistent multi-turn reasoning, ClinicalAgents adopts a dual-memory architecture⟨Mwork,M exp⟩. Here, the working memoryMwork maintains the evolving sets of evidence and hypotheses throughout the reasoning process, while the experience memory Mexp provides access to external medical guidelines and historical diagnostic cases. This design enables ClinicalAgents to integrate real-time patient context with established clinical knowledge, ensuring logical coherence across multiple reasoning steps. We detail the structure and function of each memory below. 3.3.1 Working Memory.The working memory Mwork acts as the central state board for the entire ClinicalAgents system, synchronizing all agents’ understanding of the current patient context and diagnostic progress. By aggregating and sharing the latest evidence and hypotheses, it ensures that all agent actions remain consistent and informed throughout multi-turn reasoning. Formally, the working memory at step𝑡− 1is defined as: M𝑡−1 work =⟨E 𝑡−1,H𝑡−1,𝜏𝑡−1⟩, whereE 𝑡−1 is the set of accumulated evidence (such as symptoms and test results),H𝑡−1 is the evolving set of diagnostic hypotheses, and𝜏𝑡−1 records the sequence of actions taken up to step𝑡−1 . At each step𝑡, the orchestrator updates the working memory by incorporating new evidenceEnew 𝑡 and new hypothesesH new 𝑡 collected from the agent interactions: E𝑡 =E𝑡−1∪E new 𝑡 ,H 𝑡 =UpdateHyp(H 𝑡−1,H new 𝑡 ). This design enables real-time, multi-turn synchronization of all agents, providing a comprehensive and continuously updated context for coherent clinical reasoning and decision-making. 3.3.2 Experience Memory.The experience memory Mexp equips ClinicalAgents with external, context-aware knowledge that goes beyond the immediate patient state. Formally, the experience memory is defined as a static external memory store: Mexp =

Dguide,D cdc

, whereDguide denotes the structured guideline database andDcdc denotes the historical case database. At each reasoning step 𝑡, given the accumulated evidence E𝑡 and the evolving diagnostic hypothesesH𝑡 , experience memory supports the system in two main ways: (1) by retrieving relevant clinical knowledgeK𝑡 from medical guidelinesDguide, and (2) by identifying potentially missing but clinically important evidence E𝑝 𝑡 for the current diagnostic context using the historical case databaseDcdc. The experience memory produces step-specific retrieval outputs: (K𝑡,E 𝑝 𝑡)=RetrieveExp  Mexp,E 𝑡,H 𝑡 . First, for the retrieval of guideline-based knowledge, given the structured guideline databaseDguide (including authoritative recommendations, evidence-based protocols, and diagnostic pathways), along with the current evidenceE𝑡 and diagnostic hypothesesH𝑡 , the system retrieves relevant knowledge as K𝑡 =Retriever  E𝑡⊕H𝑡,D guide,𝑛 guide , where Retriever refers to our previously proposed retrieval model AGRAG [40], 𝑛guide denotes the number of retrieved guideline chunks, and⊕ denotes the concatenation of evidence and hypotheses to form the input query. AGRAG combines chunk-level retrieval with knowledge-graph-based entity importance, enabling the system to capture not only contextual relevance but also the clinical significance of retrieved entities, ensuring comprehensive and meaningful guidance extraction. Second, for identifying missing potential evidence, the system utilizesDcdc ={𝑑 𝑖}|D cdc| 𝑖=1 , a repository of historical clinical cases. Each case𝑑𝑖 =⟨E ∗ 𝑑𝑖 ,H ∗ 𝑑𝑖 ,P ∗ 𝑑𝑖 ⟩∈D cdc is represented as a Causal Diagnostic Chain (CDC), whereE∗ 𝑑𝑖 denotes the diagnostic evidence, H∗ 𝑑𝑖 is the diagnosis, andP∗ 𝑑𝑖 specifies the treatment plan. Given the current evidenceE𝑡 and diagnostic hypothesesH𝑡 , the system retrieves the top-𝑛cdc most similar historical cases, ˜Dcdc =Retriever  E𝑡⊕H𝑡,D cdc,𝑛 cdc , where⊕ denotes concatenation for query formation and𝑛cdc denotes the number of retrieved clinical cases. Then, we identify key evidence items likely to be missing from the current diagnostic contextE𝑡 based on the retrieved clinical case set ˜Dcdc. Next, with ˜Dcdc, we take the union of their key evidence fields to form ˜Ecdc = — 𝑑𝑖∈ ˜Dcdc,𝑒∈E∗ 𝑑𝑖 𝑒, where𝑒∈E ∗ 𝑑𝑖


### denotes a key evidence


---

<!-- Page 6 -->

KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Zhuohan Ge et al. item𝑒 in case𝑑𝑖. Then, for each𝑒∈ ˜Ecdc, the system computes an importance score as follows: 𝐼𝑚𝑝(𝑒|E 𝑡, ˜Dcdc,H𝑡)= 1 𝑛cdc 𝑛cdc∑︁ 𝑖=1 sim(E𝑡⊕H𝑡,𝑑 𝑖)·I[𝑒∈E ∗ 𝑑𝑖]·I[𝑒∉E 𝑡], where sim(·) is a cosine similarity metric, and I[·] is the indicator function, returning1if the condition is satisfied and0otherwise. The set of missing but clinically significant evidence is then


### determined by


E𝑝 𝑡 =  𝑒∈ ˜Ecdc|𝐼𝑚𝑝(𝑒|E 𝑡, ˜Dcdc,H𝑡)>𝛿

, where𝛿 is a predefined significance threshold. This approach enables the system to proactively identify and highlight crucial, yet previously overlooked, evidence items, thereby supporting more robust and context-aware diagnostic reasoning.


### 4 Experiments


In this section, we systematically evaluate ClinicalAgents’ performance on multi-stage clinical workflow reasoning tasks and compare it with strong baselines, including general LLM/VLM, single-agent systems, and representative multi-agent systems. We also conduct ablation of key components, sensitivity experiments on different backbone models, and an efficiency analysis against test-time compute baselines. Specifically, we explore the following research questions (RQs): • RQ1:How does ClinicalAgents perform compared to strong baselines on the MedChain benchmark [22]? (Sec. 4.2) • RQ2:What is the contribution of each component of ClinicalAgents to the overall performance? (Sec. 4.3) • RQ3:How sensitive is ClinicalAgents to different backbone LLMs? (Sec. 4.4) • RQ4:Do the gains of ClinicalAgents arise from multi-agent orchestration rather than from larger test-time compute budgets? (Sec. 4.5)


### 4.1 Experimental Settings


In this subsection, we describe the experimental settings, including the datasets and their corresponding tasks, the evaluation metrics, the baseline methods for comparison, and the overall implementation details of our experiments. 4.1.1 Datasets and Evaluation Metrics.We primarily evaluate on MedChain [22], and further test generalization on MedDG [ 23] and four medical QA datasets. Dataset statistics are summarized in Table 2. Detailed descriptions of the MedDG and four QA datasets are provided in Appendix A. MedChain (Benchmark).MedChain [ 22] is organized as a sequential, interdependent clinical workflow: Task 1→Task 2→Task 3→Task 4→Task 5. Outputs from earlier stages are explicitly fed into subsequent ones, enforcingcross-stage correlationandsequential consistency across the pipeline. Concretely, the five stage-level tasks and their


### evaluation metrics are:


Table 2: Dataset statistics in our experiments. T=Text, I=Image; “5-step pipeline” denotes a five-stage workflow. Dataset # Samples Modality Task MedChain [22] 12,163 T+I 5-stage pipeline MedDG [23] 17,864 T dialogue generation MedQA [16] 1,273 T multiple QA PubMedQA [17] 500 T y/n/maybe QA MedBullets [4] 308 T multiple QA PathVQA [14] 3,362 I binary QA • Task 1: Specialty Referraldetermines case urgency and routes the patient to an appropriate clinical department. We useAccuracyfor first-level department andIntersection over Union (IoU)for second-level department assignment. • Task 2: Test Orderingspecifies examinations/tests to be ordered. We useIoUto measure set overlap between predicted and reference medical items (coverage and precision). • Task 3: Examinationsummarizes the results of requested examinations, including medical image interpretation and report drafting. We useDocLens[ 45] to assess the quality of generated image interpretation compared to references. • Task 4: Diagnosisintegrates evidence from Tasks 1–3 to produce a diagnostic conclusion. We useLLM-as-a-Judgeto evaluate diagnostic correctness and reasoning coherence. • Task 5: Treatmentformulates a patient-specific treatment plan under clinical constraints. We useIoUto measure overlap between predicted and reference treatment items. Since Task 3 involves medical image interpretation, we focus on theimage-containing subset(3,034 cases) to assess multimodal clinical reasoning. From this subset, we randomly sample two-thirds of the cases (2,023) for the main experiments using a fixed random seed (seed=42). For text-only cases, we use them as historical cases in the experience memory, and the test cases are strictly held out from the experience memory to prevent data leakage. 4.1.2 Baselines.Our evaluation is designed to be comprehensive, covering increasingly structured paradigms from single LLMs to single-agent prompting/tool-use and finally to multi-agent systems. • Five large language models:We include both closed-source and open-source models to balance strong proprietary systems with reproducible open models, and to cover text-only and multimodal capabilities. The closed-source model is GPT-5.2 [28], while the open-source models include Qwen3-VL-235B [2], DeepSeek- R1 [12], Llama-4-Maverick [26], and Intern-S1 [1, 7]. • Three fine-tuned medical LLMs:We additionally evaluate domain-specialized models that are explicitly trained or finetuned for medical reasoning and QA, serving as strong in-domain baselines: MedGemma-4B [33], HuaTuoGPT-o1-7B [5, 49], and FineMedLM-o1-8B [47]. • Single-agent:We compare ClinicalAgents with widely adopted single-agent paradigms that progressively increase structure and external knowledge usage, including: Few-shot + CoT [42], RAG and ReAct [46].

---

<!-- Page 7 -->

ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea • Multi-agent systems:To benchmark orchestration and coordination benefits, we include representative multi-agent frameworks that have been used across reasoning and domain tasks: ReConcile [6], AutoGen [44], MedAgents [37], MDAgents [19], and ColaCare [41], together with MedChain-Agents [22], a strong task-specific baseline on the MedChain benchmark. We select baselines using three criteria: (i)representativeness (widely used or commonly adopted in prior work), (ii)strength (competitive or state-of-the-art performance in general or medical domains), and (iii)coverage(spanning closed/open models, textonly and multimodal settings). 4.1.3 Implementation Details.We implement all methods in a unified pipeline to ensure consistent preprocessing, prompt formatting, and evaluation. • Backbone models.Unless otherwise specified, we use GPT-5.2 as the backbone for all single-agent and multi-agent baselines, as well as ClinicalAgents, to ensure a fair comparison. • LLM-as-a-Judge.We use Gemini-2.5-Pro (temperature = 0) to score diagnostic correctness and reasoning coherence on an integer scale of1to5, with a rubric grounded in established clinical diagnostic principles that tolerates synonymous expressions and reasonable granularity differences. The full prompt and rubric are provided in Appendix C. • Parameters.We set the maximum orchestration length to 𝜂= 4 and enable early stopping when the orchestrator reaches a confident diagnosis or selects the terminal action. The full configuration file will be released with the code repository. 4.2 Overall Results (RQ1) In this subsection, we present the overall performance of ClinicalAgents compared to strong baselines on the MedChain benchmark [22], addressingRQ1. To assess generalization beyond the MedChain workflow setting, we additionally conduct experiments on multiple medical dialogue and QA datasets; these results are reported in Appendix A. The main experimental results are reported in Table 3. Overall, our method ClinicalAgents achieves the best performance among all compared approaches, reaching an average score of 0.5107. Notably, ClinicalAgents attains the best score on 5 out of 6 reported metrics, indicating robust improvements across different stages of the MedChain benchmark [22]. Specifically, we provide the following detailed observations and analysis: • ClinicalAgents achieves the best performance with an average score of 0.5107.Compared with the backbone GPT-5.2 (0.4521), ClinicalAgents improves the average score by +0.0586, corresponding to a +13.0% relative gain. In addition, ClinicalAgents consistently outperforms strong agentic baselines: it exceeds the best multi-agent baseline MedChain-Agents (0.4880) by +0.0227 (+4.7%), and the strongest single-agent baseline ReAct (0.4696) by +0.0411 (+8.8%). This substantial improvement suggests that ClinicalAgents effectively enhances clinical reasoning through the orchestrator’s backtracking mechanism, reducing error accumulation and improving cross-stage consistency. • ClinicalAgents delivers particularly strong gains on Task 2 (Test Ordering), achieving the best alignment with the ground truth.ClinicalAgents attains a Test Ordering IoU of 0.4820, ranking first among all methods. It improves over the backbone GPT-5.2 (0.3870) by +0.0950 (+24.5%), and surpasses the strongest baseline MedChain-Agents (0.4382) by +0.0438 (+10.0%). We attribute this gain to the orchestrator’s verificationand-backtracking mechanism, which iteratively queries for missing evidence and refines the examination plan by adding critical tests while removing redundant or low-yield items. • ClinicalAgents achieves performance gains even on the vision-based Examination task.Although ClinicalAgents’ visual processing primarily depends on the visual capability of its backbone LLM, it still achieves performance gains on the Examination task (Task 3), which requires visual understanding. The improvement mainly stems from hypothesis-driven examination selection: ClinicalAgents leverages current hypotheses and experience memory to select targeted examinations, and subsequently injects these hypotheses into the imaging-agent prompt as clinically relevant targets to guide the model’s attention toward findings associated with each candidate diagnosis. Reliability of LLM-as-a-Judge.Because Task 4 relies on an LLM judge, we validated its reliability against human experts. We conducted a human study on a 20% sample of the held-out set (𝑁= 202 out of1,011cases not used in the main experiments), with two clinicians independently scoring each case using the same 1–5 rubric. As shown in Table 4, the LLM judge achieves strong agreement with both clinicians (Cohen’s𝜅≈ 0.80and within-one-point Tolerance Accuracy≥ 88%), comparable to the inter-clinician agreement, supporting its validity as an evaluation proxy. Reliability of the backtracking mechanism.To probe whether the orchestrator can detect and recover from initially incorrect but plausible hypotheses, we compute three reliability statistics over our experiments (Table 5). When the initial hypothesis is wrong, the orchestrator successfully triggers backtracking in 83% of such cases and ultimately recovers the correct diagnosis in 64%. Across all cases, at least one unsupported hypothesis is explicitly pruned 94% of the time, showing active hypothesis exclusion rather than uniform expansion. Detailed analysis of case studies of the backtracking mechanism is provided in Appendix B. 4.3 Ablation Study (RQ2) In this subsection, we assess the contribution of each key component to addressRQ2. We isolate the marginal effect of theDualMemory(working memory + experience memory) and theClinical Orchestrator(MCTS-based action selection with backtracking) via four configurations: • Backbone: a fixed five-stage pipeline with standard prompt chaining. It does not use working memory, experience memory, or MCTS orchestration. It remains functional because each stage’s output is passed directly to the next stage. • + Dual-Memory: Backbone augmented with working memory and experience memory; the workflow remains fixed (no MCTS, no backtracking). • + Orchestrator: Backbone augmented with working memory and the MCTS-based orchestrator (with backtracking), but without experience memory.

---

<!-- Page 8 -->

KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Zhuohan Ge et al. Table 3: Overall results on the MedChain benchmark. We compare ClinicalAgents with single-LLM, single-agent, and multiagent baselines across five tasks representing workflow stages, and report score for each task and the average score. The symbol ‘—’ indicates that the model is a text-only LLM and not applicable to a visual examination task, and average score is computed over applicable non-visual metrics only. The LLM-judge score was normalized to 0–1 by dividing by 5 before averaging.


### Category Methods



### MedChain


AverageSpecialty Referral Test Ordering Examination Diagnosis Treatment Acc. (Lv1) IoU (Lv2) IoU DocLens LLM-judge IoU


### Single LLM


GPT-5.2 0.5467 0.3045 0.3870 0.4276 0.5754 0.4716 0.4521 DeepSeek-R1 0.5744 0.3124 0.3475 — 0.4968 0.4296 0.4321 Qwen3-VL-235B 0.57190.36040.2867 0.3915 0.5798 0.5017 0.4487 Llama-4-Maverick-17B 0.5620 0.3386 0.3075 0.3579 0.5675 0.4048 0.4231 Intern-S1 0.5783 0.3406 0.3317 0.4192 0.4810 0.3964 0.4245 MedGemma-4B 0.4014 0.2477 0.2630 0.4063 0.5467 0.4380 0.3838 HuaTuoGPT-o1-7B 0.3609 0.2037 0.1537 — 0.5442 0.4647 0.3454 FineMedLM-o1-8B 0.3688 0.1948 0.2140 — 0.4716 0.4157 0.3330 Single Agent Few-shot + CoT 0.5680 0.3047 0.3886 0.4434 0.5762 0.4839 0.4608 RAG 0.5675 0.3041 0.3789 0.4499 0.5781 0.4876 0.4610 ReAct [46] 0.5803 0.3212 0.3961 0.4543 0.5820 0.4835 0.4696 Multi-Agents ReConcile [6] 0.5882 0.3431 0.4026 0.4790 0.5774 0.4869 0.4795 AutoGen [44] 0.5615 0.3243 0.4156 0.4404 0.5764 0.5022 0.4701 MedAgents [37] 0.5344 0.2921 0.3961 0.4676 0.5442 0.4938 0.4547 MDAgents [19] 0.5442 0.2887 0.4072 0.4582 0.5759 0.4825 0.4594 ColaCare [41] 0.5798 0.3273 0.3994 0.4441 0.5623 0.4920 0.4675 MedChain-Agents [22] 0.5937 0.3531 0.4382 0.4528 0.5863 0.5041 0.4880 Ours 0.62430.35430.4820 0.4800 0.5976 0.5259 0.5107 Table 4: Agreement between the LLM judge (Gemini 2.5 Pro) and two clinicians on the Task 4 diagnostic score. Cohen’s 𝜅 corrects for chance agreement; Tolerance Accuracy ( Δ≤ 1) is the percentage of cases where two raters’ scores differ by no more than one point on the 1–5 scale. Agreement Pair Cohen’s𝜅Tol. Acc. (Δ≤1) Clinician A vs. LLM Judge 0.77 88% Clinician B vs. LLM Judge 0.82 92% Clinician A vs. Clinician B 0.88 94% Table 5: Reliability statistics of the orchestrator’s backtracking mechanism. The trigger and recovery rates are computed over cases whose initial hypothesis was judged incorrect.


### Metric Value


Backtracking trigger rate (initially wrong cases) 83% Recovery success rate (initially wrong cases) 64% Cases with at least one excluded hypothesis 94% • ALL: the full ClinicalAgents with working memory, experience memory, and the MCTS-based orchestrator. As shown in Table 6, both Dual-Memory and the orchestrator independently yield substantial gains over the backbone model. Adding Dual-Memory raises the average score from 0.4521 to 0.4762 (+5.3%), Table 6: Ablation experiments, where SP denotes Specialty Referral, TO denotes Test Ordering, EX denotes Examination, Diag denotes Diagnosis, Treat denotes Treatment. The backbone model is GPT-5.2.


### Ablation SP TO EX Diag Treat Average


Acc IoU IoU DocLens LLM-judge IoU Backbone 0.5467 0.3045 0.3870 0.4276 0.5754 0.4716 0.4521 + Dual-Memory 0.6095 0.3187 0.4157 0.4460 0.5811 0.4863 0.4762 + Orchestrator 0.6125 0.3391 0.4649 0.4673 0.5914 0.5022 0.4962 ALL 0.6243 0.3543 0.4820 0.4800 0.5976 0.5259 0.5107 while adding the orchestrator (without experience memory) raises it to 0.4962 (+9.8%). When all three components are jointly enabled, the average score further reaches 0.5107 (+13.0%over Backbone), exceeding either single addition and indicating that the two modules are complementary rather than redundant. Regarding single-stage effects, the Dual-Memory variant shows the largest gain on Specialty Referral accuracy (+11.5%), consistent with improved cross-agent state synchronization through structured memory. The orchestrator variant shows the largest gain on the Test Ordering (+20.1%), suggesting that backtracking-driven verification refines evidence acquisition by adding missing critical tests while pruning redundant ones.

---

<!-- Page 9 -->

ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Table 7: Backbone sensitivity results. We test ClinicalAgents with different backbone models and report the performance. The symbol ‘—’ indicates that the model is a text-only LLM and not applicable to a visual examination task.


### Backbone SP TO EX Diag Treat Average


Acc IoU IoU DocLens LLM-judge IoU Qwen3-VL 0.62730.37790.3717 0.4369 0.5908 0.5229 0.4879 HuaTuoGPT 0.4948 0.2839 0.3034 — 0.5746 0.5082 0.4330 DeepSeek-R10.63220.3621 0.4561 — 0.5427 0.4695 0.4925 GPT-5.2 0.6243 0.35430.4820 0.4800 0.5976 0.5259 0.5107 Table 8: Efficiency comparison across representative methods under the GPT-5.2 backbone. Latency is reported as serial wall-clock time per case. Best results are in bold. Method Avg. Score Tokens Latency (s) Cost (USD) Backbone + SC-3 0.4573 45,265 731.51 0.1215 Backbone + SC-5 0.4579 76,058 1243.62 0.2148 Backbone + SC-7 0.4583 104,733 1681.43 0.2962 MedAgents 0.4547 44,599 581.07 0.1264 MedChain-Agents 0.4880 30,892 433.28 0.0879 ClinicalAgents 0.5107 23,438 369.07 0.0658 4.4 Backbone Sensitivity (RQ3) In this subsection, we analyze the sensitivity of ClinicalAgents to different backbone LLMs (RQ3). The results shown in Table 7 demonstrate that ClinicalAgents is robust to backbone choice. We use four different backbone LLMs (HuaTuoGPT-o1-7B, Qwen3- VL-235B, DeepSeek-R1, and GPT-5.2) and compare against their corresponding single-LLM baselines under the same evaluation protocol. Overall, ClinicalAgents is moderately sensitive to the backbone, with absolute performance (Average) ranging from 0.4330 to 0.5107; yet it remains robust, consistently improving over the singleLLM counterpart across all backbones. Specifically, ClinicalAgents increases from 0.3454 to 0.4330 for HuaTuoGPT-o1-7B (+0.0876, +25.4%), from 0.4487 to 0.4879 for Qwen3-VL-235B (+0.0392, +8.7%), from 0.4321 to 0.4925 for DeepSeek-R1 (+0.0604, +14.0%), and from 0.4521 to 0.5107 for GPT-5.2 (+0.0586, +13.0%). Notably, the largest relative gain is observed on the weakest backbone (HuaTuoGPT- o1-7B), suggesting that ClinicalAgents provides stronger compensation when the backbone alone is less capable. Moreover, the performance spread across backbones is reduced after applying ClinicalAgents (range decreases from 0.1067 to 0.0777 in Average), indicating improved stability against backbone variation. These


### results demonstrate that ClinicalAgents can effectively leverage


different backbone LLMs, consistently enhancing clinical reasoning performance while mitigating sensitivity to backbone choice. 4.5 Efficiency Analysis (RQ4) In this subsection, we examine whether the gains of ClinicalAgents arise from its multi-agent orchestration or merely from additional test-time compute (RQ4). To answer this, we compare ClinicalAgents under the same GPT- 5.2 backbone against two reference points: (i) Self-Consistency (SC-𝑘), which executes the sequential backbone pipeline 𝑘 times independently and aggregates outputs by majority voting; and (ii) representative multi-agent baselines, MedAgents and MedChainAgents. For each method, we report the average score, total tokens per case, end-to-end serial latency, and API cost in Table 8. We can summarize the key observations as follows: • Simply scaling test-time compute yields marginal returns. Increasing SC-𝑘 from3to7raises the average score by only +0.0010at2.3×tokens and2.4×cost. • ClinicalAgents achieves the highest score and the lowest token cost.It attains the highest average score (0.5107) with the fewest tokens (23,438) and the lowest cost (0.0658 USD); against SC-7, it gains+0.0524(+11.4%) using only∼22%of SC-7’s tokens and cost. These results show that the gains of ClinicalAgents come from more effective compute allocation through orchestration and evidencedriven revision, rather than larger compute budgets alone.


### 5 Conclusions


We introduced ClinicalAgents, a multi-agent framework designed to emulate professional clinicians’ iterative, hypothesis-driven reasoning. ClinicalAgents departs from static, pre-scripted workflows by using an MCTS-based orchestrator that adaptively selects and reorders agent actions, enabling evidence-triggered backtracking when verification indicates missing or insufficient information. We further proposed a dual-memory (working memory and experience memory) design that stabilizes multi-round reasoning, enabling consistent state tracking and evidence-aware updates across iterations. Across a five-stage workflow benchmark, ClinicalAgents achieves consistent improvements over strong single-agent and multi-agent baselines, and ablation studies validate that orchestration and dualmemory contribute complementary gains. ClinicalAgents provides a practical step toward more transparent and dependable agentic systems for clinical decision support.


### 6 Limitations and Ethical Considerations


The responsible deployment of ClinicalAgents necessitates addressing several key ethical considerations. First, the system must function strictly as a supportive tool to augment, rather than replace, human clinical judgment. Second, to mitigate potential biases inherent in LLMs, continuous monitoring across diverse demographics is essential to prevent exacerbating healthcare disparities. Third, stringent adherence to data privacy regulations and anonymization protocols is paramount for maintaining trust and legal compliance.


### Acknowledgments


This work was partially funded by the Guangdong Basic and Applied Basic Research Foundation (Project No. 2026A1515010227), PolyU TDG25-28/TBP/11-IICA, NSFC/RGC Joint Research Scheme (N_PolyU5179/25), Hong Kong RGC (PolyU25600624), Innovation Technology Fund (ITS/052/23MX, PRP/009/22FX), industrial sponsors and RMGS (P0045948, P0048183, P0048191, P0046453, P0060272), NSFC under the joint application scheme (T2541073).

---

<!-- Page 10 -->

KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Zhuohan Ge et al.


### References


[1] Lei Bai, Zhongrui Cai, et al. 2025. Intern-S1: A scientific multimodal foundation model. arXiv preprint arXiv:2508.15763 (2025). [2] Shuai Bai, Yuxuan Cai, et al. 2025. Qwen3-VL technical report. arXiv preprint arXiv:2511.21631 (2025). [3] Cameron B Browne, Edward Powley, et al. 2012. A survey of Monte Carlo tree search methods. IEEE Transactions on Computational Intelligence and AI in Games 4, 1 (2012), 1–43. [4] Hanjie Chen, Zhouxiang Fang, Yash Singla, and Mark Dredze. 2025. Benchmarking large language models on answering and explaining challenging medical questions. In Proceedings of the 2025 Conference of NAACL. 3563–3599. [5] Junying Chen, Zhenyang Cai, et al . 2024. HuatuoGPT-o1: Towards medical complex reasoning with LLMs. arXiv preprint arXiv:2412.18925 (2024). [6] Justin Chen, Swarnadeep Saha, and Mohit Bansal. 2024. ReConcile: Roundtable conference improves reasoning via consensus among diverse LLMs. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers). 7066–7085. [7] Zhe Chen, Jiannan Wu, et al. 2024. InternVL: Scaling up vision foundation models and aligning for generic visual-linguistic tasks. In Proceedings of the IEEE/CVF conference on computer vision and pattern recognition. 24185–24198. [8] Shehzaad Dhuliawala, Mojtaba Komeili, Jing Xu, Roberta Raileanu, Xian Li, Asli Celikyilmaz, and Jason Weston. 2024. Chain-of-verification reduces hallucination in large language models. In Findings of the association for computational linguistics: ACL 2024. 3563–3578. [9] Quang Hung Duong, To Nhu Pham, Lorenna Reynolds, Yan Yeap, Steven Walker, and Kayley Lyons. 2023. A scoping review of therapeutic reasoning process research. Advances in Health Sciences Education 28, 4 (2023), 1289–1310. [10] Arthur S Elstein and Alan Schwarz. 2002. Clinical problem solving and diagnostic decision making: selective review of the cognitive literature.BMJ 324, 7339 (2002), 729–732. [11] Zhuohan Ge, Darian Li, et al. 2025. Survey and Experiments on Mental Disorder Detection via Social Media: From Large Language Models and RAG to Agents. arXiv preprint arXiv:2504.02800 (2025). [12] Daya Guo, Dejian Yang, et al. 2025. DeepSeek-R1: Incentivizing reasoning capability in LLMs via reinforcement learning. arXiv preprint arXiv:2501.12948 (2025). [13] Ali Hatamizadeh, Yucheng Tang, et al . 2022. UNETR: Transformers for 3D medical image segmentation. In Proceedings of the IEEE/CVF winter conference on applications of computer vision. 574–584. [14] Xuehai He, Yichen Zhang, Luntian Mou, Eric Xing, and Pengtao Xie. 2020. PathVQA: 30000+ questions for medical visual question answering.arXiv preprint arXiv:2003.10286 (2020). [15] Joy Higgs, Gail M Jensen, Stephen Loftus, Franziska V Trede, and Sandra Grace. 2024. Clinical reasoning in the health professions. Elsevier Health Sciences. [16] Di Jin, Eileen Pan, et al. 2021. What disease does this patient have? A large-scale open domain question answering dataset from medical exams. Applied Sciences 11, 14 (2021), 6421. [17] Qiao Jin, Bhuwan Dhingra, Zhengping Liu, William Cohen, and Xinghua Lu. 2019. PubMedQA: A dataset for biomedical research question answering. In Proceedings of the 2019 conference on EMNLP-IJCNLP. 2567–2577. [18] Lars Benedikt Kaesberg, Jonas Becker, Jan Philip Wahle, Terry Ruas, and Bela Gipp. 2025. Voting or consensus? Decision-making in multi-agent debate. arXiv preprint arXiv:2502.19130 (2025). [19] Yubin Kim, Chanwoo Park, et al. 2024. MDAgents: An adaptive collaboration of LLMs for medical decision-making. Advances in Neural Information Processing Systems 37 (2024), 79410–79452. [20] Junkai Li, Yunghwei Lai, et al. 2024. Agent hospital: A simulacrum of hospital with evolvable medical agents. arXiv preprint arXiv:2405.02957 (2024). [21] Yikuan Li, Mohammad Mamouei, et al. 2022. Hi-BEHRT: hierarchical transformerbased model for accurate prediction of clinical events using multimodal longitudinal electronic health records. IEEE Journal of Biomedical and Health Informatics 27, 2 (2022), 1106–1117. [22] Jie Liu, Wenxuan Wang, et al. 2025. Medchain: Bridging the gap between llm agents and clinical practice with interactive sequence. Advances in Neural Information Processing Systems 38. [23] Wenge Liu, Jianheng Tang, et al. 2022. MedDG: An entity-centric medical consultation dataset for entity-aware medical dialogue generation. InCCF International Conference on Natural Language Processing and Chinese Computing (NLPCC). Springer, 447–459. [24] Junyu Luo, Muchao Ye, Cao Xiao, and Fenglong Ma. 2020. HiTANet: Hierarchical time-aware attention networks for risk prediction on electronic health records. In Proceedings of the 26th ACM SIGKDD international conference on knowledge discovery & data mining. 647–656. [25] Munib Mesinovic, Peter Watkinson, and Tingting Zhu. 2025. Explainability in the age of large language models for healthcare. Communications Engineering 4, 1 (2025), 128. [26] Meta AI. 2025. The Llama 4 Herd: The Beginning of a New Era of Natively Multimodal AI Innovation. https://ai.meta.com/blog/llama-4-multimodalintelligence/. [27] Geoff Norman, Kevin Barraclough, Lisa Dolovich, and David Price. 2009. Iterative diagnosis. BMJ 339 (2009). [28] OpenAI. 2025. Introducing GPT-5.2. https://openai.com/index/introducing-gpt- 5-2/. [29] Vimla L Patel and Guy J Groen. 1986. Knowledge based solution strategies in medical reasoning. Cognitive Science 10, 1 (1986), 91–116. [30] Qi Peng, Jialin Cui, et al . 2025. Tree-of-reasoning: Towards complex medical diagnosis via multi-agent reasoning with evidence tree. In Proceedings of the 33rd ACM International Conference on Multimedia. 1744–1753. [31] Martin L Puterman. 1990. Markov decision processes. Handbooks in operations research and management science 2 (1990), 331–434. [32] Laila Rasmy, Yang Xiang, Ziqian Xie, Cui Tao, and Degui Zhi. 2021. Med-BERT: pretrained contextualized embeddings on large-scale structured electronic health records for disease prediction. NPJ Digital Medicine 4, 1 (2021), 86. [33] Andrew Sellergren, Sahar Kazemzadeh, et al. 2025. MedGemma technical report. arXiv preprint arXiv:2507.05201 (2025). [34] David Silver, Aja Huang, et al. 2016. Mastering the game of Go with deep neural networks and tree search. Nature 529, 7587 (2016), 484–489. [35] Karan Singhal, Tao Tu, et al. 2025. Toward expert-level medical question answering with large language models. Nature Medicine 31, 3 (2025), 943–950. [36] Reed T Sutton, David Pincock, et al . 2020. An overview of clinical decision support systems: benefits, risks, and strategies for success. NPJ Digital Medicine 3, 1 (2020), 17. [37] Xiangru Tang, Anni Zou, Zhuosheng Zhang, Ziming Li, Yilun Zhao, Xingyao Zhang, Arman Cohan, and Mark Gerstein. 2024. MedAgents: Large language models as collaborators for zero-shot medical reasoning. In Findings of the Association for Computational Linguistics: ACL 2024. 599–621. [38] Jennifer Tiffen, Susan J Corbridge, and Lynda Slimmer. 2014. Enhancing clinical decision making: development of a contiguous definition and conceptual framework. Journal of Professional Nursing 30, 5 (2014), 399–405. [39] Tao Tu, Mike Schaekermann, Anil Palepu, Khaled Saab, Jan Freyberg, Ryutaro Tanno, Amy Wang, Brenna Li, Mohamed Amin, Yong Cheng, et al. 2025. Towards conversational diagnostic artificial intelligence.Nature 642, 8067 (2025), 442–450. [40] Yubo Wang, Haoyang Li, et al. 2025. AGRAG: Advanced graph-based retrievalaugmented generation for LLMs. arXiv preprint arXiv:2511.05549 (2025). [41] Zixiang Wang, Yinghao Zhu, et al. 2025. ColaCare: Enhancing electronic health record modeling through large language model-driven multi-agent collaboration. In Proceedings of the ACM on Web Conference 2025. 2250–2261. [42] Jason Wei, Xuezhi Wang, et al. 2022. Chain-of-thought prompting elicits reasoning in large language models. Advances in Neural Information Processing Systems 35 (2022), 24824–24837. [43] World Health Organization. 2021.Ethics and governance of artificial intelligence for health. Technical Report. WHO. [44] Qingyun Wu, Gagan Bansal, et al. 2024. AutoGen: Enabling next-gen LLM applications via multi-agent conversations. In First conference on language modeling. [45] Yiqing Xie, Sheng Zhang, et al. 2024. DocLens: Multi-aspect fine-grained medical text evaluation. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers). 649–679. [46] Shunyu Yao, Jeffrey Zhao, et al. 2023. ReAct: Synergizing reasoning and acting in language models. In International Conference on Learning Representations (ICLR). [47] Hongzhou Yu, Tianhao Cheng, Ying Cheng, and Rui Feng. 2025. FineMedLM-o1: Enhancing the medical reasoning ability of LLM from supervised fine-tuning to test-time training. arXiv preprint arXiv:2501.09213 (2025). [48] Kun-Hsing Yu, Andrew L Beam, and Isaac S Kohane. 2018. Artificial intelligence in healthcare. Nature Biomedical Engineering 2, 10 (2018), 719–731. [49] Hongbo Zhang, Junying Chen, et al. 2023. HuatuoGPT: Towards taming language model to be a doctor. InFindings of the association for computational linguistics: EMNLP 2023. 10859–10885. [50] Shuang Zhou, Jiashuo Wang, et al . 2025. Uncertainty-aware large language models for explainable disease diagnosis. npj Digital Medicine 8, 1 (2025), 690.


### A Supplemental Experiments and Analysis


In this appendix, we present a study to evaluate the generalization performance of ClinicalAgents across general medical datasets, addressing the question:How well does ClinicalAgents generalize to standard medical dialogue and QA benchmarks beyond MedChain? We first examine performance on four standard medical QA benchmarks, then extend the evaluation to a more challenging multi-turn clinical dialogue setting (MedDG), thereby characterizing where the gains of our framework arise and how they scale with task complexity.

---

<!-- Page 11 -->

ClinicalAgents: Multi-Agent Orchestration for Clinical Decision Making with Dual-Memory KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Medical dialogue and QA datasets.To validate effectiveness beyond MedChain, we also evaluate on four medical QA datasets and one medical dialogue dataset: •MedQA[16]: we report results on the officialUS testsubset. • PubMedQA[ 17]: we report results on its officialtest split(PQAL), with answers in {yes, no, maybe}. • MedBullets[ 4]: we report results on the officialtest splitfor multiple-choice clinical QA. • PathVQA[ 14]: we filter the evaluation toyes/no-type questionsand cast them into a standardized binary-choice format for comparability. • MedDG[ 23]: an entity-centric multi-turn medical consultation dataset for entity-aware medical dialogue generation; we report BLEU, ROUGE, and Entity-F1 on its official test split. Results on medical QA.As shown in Table 9, ClinicalAgents generalizes well to four standard open-domain medical QA benchmarks and achieves the best overall Average of 0.8053. It outperforms the strongest multi-agent baseline MedChain-Agents (0.7990) by +0.0063 (+0.8%), indicating that our framework remains beneficial even on single-turn QA tasks, not just on a multi-stage pipeline. The gains are most evident on PubMedQA (0.7660) and MedBullets (0.8279), suggesting improved answer selection via better information consolidation. In contrast, the gap on MedQA is marginal (0.8995 vs. 0.9002), where strong backbones already perform near saturation. In such relatively simple QA settings, the orchestrator’s verification/backtracking loop provides less additional benefit, and the remaining gains are mainly attributed to the Dual-Memory that stabilizes intermediate reasoning states. Finally, performance on PathVQA (0.7278) is constrained by the backbone’s visual understanding capability, limiting further improvement from coordination alone. We further computed 95% CIs and paired bootstrap significance tests for all methods. Because static, single-turn queries rarely trigger our MCTS-based backtracking mechanism, the improvements on these QA datasets are not statistically significant (𝑝> 0.05); nevertheless, ClinicalAgents still maintains the highest overall average. From marginal to significant: scaling to complex clinical dialogue. To better probe our complex reasoning capabilities, we conduct additional experiments on a more challenging dataset, MedDG [23]. As shown in Table 10, ClinicalAgents consistently outperforms representative baselines across all five metrics. It scores 42.67 on BLEU-1 and 23.36 on BLEU-4, outperforming the strongest baseline, MedChain-Agents, by 3.82% and 5.99%, respectively. For ROUGE-1, ClinicalAgents obtains 18.43, improving over MedAgents by 24.11%. For ROUGE-2 and Entity-F1, ClinicalAgents achieves 8.42 and 20.72, surpassing MedChain-Agents by 27.58% and 22.89%, respectively. Furthermore, ClinicalAgents achieves statistically significant improvements (𝑝< 0.05) over the strongest baseline (underlined) on each metric. This indicates that the orchestrator’s hypothesize-thenverify loop effectively grounds the generated responses in clinically relevant entities, while experience memory retrieves precedent dialogues to stabilize entity selection across turns.


### B Case Study


We present two representative cases that illustrate when the backtracking mechanism succeeds and when it fails. Success case.Table 11 shows a multi-pathology case (ground truth:Lung Cancer, Tuberculosis, Pneumonia) where unexpected imaging findings trigger a productive revision from a single-infection hypothesis to a joint malignancy-and-infection diagnosis. Failure case.Table 12 shows a multisystem case (stage IV cervical cancer after chemo-radiotherapy) where the orchestrator triggers backtracking twice and correctly identifies missing evidence, but several ground-truth conditions remain unresolved because the required confirmatory examinations are not available in the case record.


### C Prompt Templates


Here we provide the prompt for LLM-as-a-Judge used in our experiments (task 4) in the MedChain benchmark. Other prompt templates for the doctor agents are provided in the repository of our code.


### Diagnosis correctness evaluation prompt


You are a physician specializing in diagnostic evaluation. Below, a diagnosis result will be provided alongside the ground-truth diagnosis. Your task is to assess the accuracy of the diagnosis result by comparing it to the ground truth. Use the following criteria to assign an accuracy score from 1 to 5. You should only output the score as a single number without any explanation.


### Evaluation Logic (Step-by-Step):


1. Normalization: Treat synonyms as identical (e.g., "URI" == " Upper Respiratory Infection", "Ca" == "Cancer", "HBP" == " Hypertension"). 2. Core Match: Does the prediction capture the primary pathology? - GT: "Appendicitis" vs Pred: "Acute Appendicitis" -> Score 5 (Match). - GT: "Acute Appendicitis" vs Pred: "Gastritis" -> Score 1 ( Mismatch). 3. Granularity: - If GT is specific ("Type 2 Diabetes") and Pred is general (" Diabetes"), deduct 1 point (Score 4). - If GT is general ("Fracture") and Pred is specific ("Tibial Fracture"), accept as correct (Score 5). Scoring Rubric: - 1 (Wrong): The diagnosis is completely inaccurate, with no elements matching the ground truth diagnosis. e.g., appendicitis is diagnosed as a migraine. - 2 (Major Miss): The diagnosis is mostly inaccurate, with only a few elements matching the ground truth diagnosis, and the overall deviation is significant. e.g., asthma is diagnosed as pneumonia. - 3 (Partial): The diagnosis is partially accurate, with some correct elements that are relevant to the ground truth diagnosis, but the overall result shows large discrepancies. e.g., Crohn's disease is diagnosed as irritable bowel syndrome (IBS). - 4 (Minor Issue): The diagnosis is mostly accurate, with most elements matching the ground truth diagnosis, but there are minor errors or omissions. e.g., type 1 diabetes is diagnosed as type 2 diabetes. - 5 (Perfect): The diagnosis is completely accurate and matches the ground truth diagnosis entirely, or it is a different name for the same condition, with no significant difference in meaning. e. g., "myocardial infarction" vs. "heart attack", or "upper respiratory infection" vs. "URI".

---

<!-- Page 12 -->

KDD ’26, August 09–13, 2026, Jeju Island, Republic of Korea Zhuohan Ge et al. Table 9: Generalization results on four open-domain medical QA datasets. For text-only models, the average is computed over applicable text-only datasets. The best result for each metric is highlighted in bold, and the second-best result is underlined. The symbol ‘—’ indicates that the model is a text-only LLM and not applicable to the visual QA task. Category Methods MedQA PubMedQA MedBullets PathVQA AverageAcc. Acc. Acc. Acc.


### Single LLM


GPT-5.2 0.8845 0.6820 0.7890 0.6835 0.7598 DeepSeek-R1 0.8987 0.6200 0.7987 — 0.7725 Qwen3-VL-235B 0.8209 0.5620 0.6721 0.7377 0.6982 Intern-S1 0.8256 0.7580 0.7240 0.7374 0.7613 Llama-4-Maverick-17B 0.8798 0.6880 0.7695 0.6880 0.7563 MedGemma-4B 0.6677 0.6680 0.5812 0.5455 0.6156 HuaTuoGPT-o1-7B 0.7101 0.5520 0.5974 — 0.6198 FineMedLM-o1-8B 0.6787 0.6440 0.6039 — 0.6422


### Single Agent


Few-shot + CoT 0.8916 0.7460 0.7987 0.7017 0.7845 RAG 0.8963 0.7180 0.7922 0.7112 0.7794 ReAct 0.8947 0.7320 0.8019 0.7174 0.7865 Multi-Agents ReConcile [6] 0.8924 0.7640 0.8052 0.7124 0.7935 AutoGen [44] 0.8767 0.7140 0.7955 0.7344 0.7801 MedAgents [37] 0.8790 0.7240 0.8084 0.6829 0.7736 MDAgents [19] 0.8932 0.7420 0.77270.73970.7869 ColaCare [41] 0.8932 0.7240 0.7662 0.6901 0.7684 MedChain-Agents [22]0.90020.7420 0.8182 0.7356 0.7990 Ours0.8995 0.7660 0.82790.72780.8053 Table 12: Failure case. Ground truth:Viral Hepatitis Spectrum, Sinus Tachycardia, Pleural Effusion, Hydronephrosis, Pulmonary Infection.


### Phase Description


Perceive (Initial) Symptoms: Stage IV cervical cancer after chemoradiotherapy, rectal bleeding, history of HBV infection, ureteral stricture, and hydronephrosis. Hypothesize1 Broad hypothesis set:Sinus Tachycardia, Pleural Effusion, Hydronephrosis, Pulmonary Infection, Viral Hepatitis Spectrum, Pericardial Effusion, Radiation Proctitis, andAcute Blood Loss Anemia. Verify1 Orders ECG, chest X-ray, CBC, liver panel, renal panel. Sinus TachycardiaandPleural Effusionare supported, andAcute Blood Loss Anemiais excluded by CBC, but others remain unconfirmed.→Backtrack. Hypothesize2 Updates hypothesis set:Pulmonary Infection,Hydronephrosis,Viral Hepatitis Spectrum,Pericardial Effusion, andRadiation Proctitisremain active. Verify2 Orders chest CT, abdominal ultrasound, HBV-DNA, hepatitis serology panel.Pulmonary Infectionis strengthened, but others remain unresolved due to partial evidence return.→Backtrack. Hypothesize3 Updates hypothesis set:HydronephrosisandViral Hepatitis Spectrumremain unresolved. Verify3 (Final) Orders pelvic MRI and contrast-enhanced abdominal CT. Confirmatory evidence is unavailable.Final outcome:confirmedSinus Tachycardia, Pleural Effusion, Pulmonary Infection; excludedAcute Blood Loss Anemia; unresolvedHydronephrosis, Viral Hepatitis Spectrum, Pericardial Effusion, Radiation Proctitisdue to missing follow-up evidence. Table 10: Performance comparison across representative methods on MedDG. The best result for each metric is highlighted in bold, and the second-best result is underlined. Method BLEU-1 BLEU-4 ROUGE-1 ROUGE-2 Entity-F1 GPT-5.2 39.88 21.25 13.14 4.56 15.59 MedAgents 40.87 21.60 14.85±0.79 4.63 16.74 MedChain-Agents 41.10±1.06 22.04±0.74 14.40 6.60±0.71 16.86±1.06 ClinicalAgents 42.67±0.87 23.36±0.62 18.43±0.86 8.42±0.63 20.72±1.17 Table 11: Success case. Ground truth:Lung Cancer, Tuberculosis, Pneumonia.


### Phase Description


Perceive (Initial) Symptoms: recurrent cough, purulent sputum, lowgrade fever, and weight loss. Hypothesize1 Based on symptoms, the system initially hypothesizes Typical Bacterial Pneumonia. Verify1 Orders Chest X-ray, CBC, CRP. Elevated markers (CRP/neutrophils) support infection, but X-ray unexpectedly reveals a spiculated mass and apical cavitation. Unexplained structural abnormalities trigger backtracking.→Backtrack. Hypothesize2 The single-infection belief is insufficient. The system pivots to co-evaluate malignancy and chronic infection, updating its hypothesis to:Lung Cancer, Tuberculosis, and Pneumonia. Verify2 (Final) Orders targeted tests (high-resolution CT, biopsy, GeneXpert, sputum culture). Results definitively confirm Lung Cancer alongside tuberculosis and pneumonia.
