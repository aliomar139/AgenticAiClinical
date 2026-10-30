---
title: "Multi-Agent Medical Decision Consensus Matrix System: An Intelligent Collaborative Framework for Oncology MDT Consultations"
first_author: "Han"
year: 2025
doi: "nan"
study_type: "Original Study / Framework / Evaluation"
source_pdf: "../pdf/LIB0243_Han_2025_multi_agent_medical_decision_consensus_matrix_system_an_intelligent_collaborative_framework_for_oncology_mdt_consultations.pdf"
total_pages: 14
---

# Multi-Agent Medical Decision Consensus Matrix System: An Intelligent Collaborative Framework for Oncology MDT Consultations

**Authors/First Author:** Han  
**Year:** 2025  
**Study Type:** Original Study / Framework / Evaluation  
**DOI / Identifier:** nan  
**Source PDF:** [LIB0243_Han_2025_multi_agent_medical_decision_consensus_matrix_system_an_intelligent_collaborative_framework_for_oncology_mdt_consultations.pdf](../pdf/LIB0243_Han_2025_multi_agent_medical_decision_consensus_matrix_system_an_intelligent_collaborative_framework_for_oncology_mdt_consultations.pdf)

---


<!-- Page 1 -->

Multi-Agent Medical Decision Consensus Matrix System: An Intelligent Collaborative Framework for


### Oncology MDT Consultations



### Xudong Han



### University of Sussex


xh218@sussex.ac.uk


### Xianglun Gao



### Columbia University


tpjcw0309@gmail.com


### Xiaoyi Qu



### Lehigh University


xiq322@lehigh.edu


### Zhenyu Yu



### University of Malaya


yuzhenyuyxl@foxmail.com


### Abstract—Multidisciplinary team (MDT) consultations are the


gold standard for cancer care decision-making, yet current practice lacks structured mechanisms for quantifying consensus and ensuring decision traceability. We introduce a Multi-Agent Medical Decision Consensus Matrix System that deploys seven specialised large language model agents, including an oncologist, a radiologist, a nurse, a psychologist, a patient advocate, a nutritionist and a rehabilitation therapist, to simulate realistic MDT workflows. The framework incorporates a mathematically grounded consensus matrix that uses Kendall’s coefficient of concordance to objectively assess agreement. To further enhance treatment recommendation quality and consensus efficiency, the system integrates reinforcement learning methods, including Q-Learning, PPO, and DQN. Evaluation across five medical benchmarks (MedQA, PubMedQA, DDXPlus, MedBullets, SymCat) shows substantial gains over existing approaches, achieving an average accuracy of 87.5% compared with 83.8% for the strongest baseline, a consensus achievement rate of 89.3%, and a mean Kendall’sWof 0.823. Expert reviewers rated the clinical appropriateness of system outputs at 8.9/10. The system guarantees full evidence traceability through mandatory citations of clinical guidelines and peer-reviewed literature following GRADE principles. This work advances medical AI by providing structured consensus measurement, role-specialised multi-agent collaboration, and evidence-based explainability to improve the quality and efficiency of clinical decision-making. Index Terms— I. INTRODUCTION Cancer care remains one of the most intricate domains in modern medicine, requiring the coordinated integration of expertise across multiple specialties. Multidisciplinary Team (MDT) consultations have consequently become a central paradigm for oncological treatment planning, bringing together oncologists, radiologists, pathologists, nurses, and other professionals to formulate joint therapeutic strategies [1], [2]. A series of clinical studies have shown that MDT-driven pathways can improve survival by 15–25% [3]–[8], reduce treatment delays by an average of 8.3 days, and enhance care coordination through the adoption of standardised protocols [9], [10]. Despite these benefits, everyday MDT practice still faces substantial operational and methodological challenges. In many hospitals, tumour board meetings rely on loosely structured discussion, without systematic mechanisms for synthesising diverse expert opinions, quantifying the strength of consensus, or documenting the reasoning that underpins collective decisions [11]–[13]. This lack of formal structure has tangible consequences: recommendations may be inconsistent in roughly a quarter of cases, discussion time per patient can be lengthy, and the traceability of decision-making is often poor, which in turn complicates quality assurance and retrospective review [14]–[16]. In parallel, recent breakthroughs in artificial intelligence, particularly in Large Language Models (LLMs), have demonstrated strong capabilities in medical reasoning and clinical decision support [17]–[19]. For instance, GPT-4 [20]–[23] has achieved an accuracy of 86.4% on USMLE Step 1 examinations [24], while Med-PaLM 2 has exhibited expertlevel performance on medical licensing benchmarks [25]–[27]. Beyond single-model setups, multi-agent systems have shown considerable promise in modelling collaborative decisionmaking processes, enabling the simulation of expert interaction, critique, and consensus formation across a range of domains [28], [29]. However, contemporary multi-agent medical systems still exhibit several critical limitations. First, many frameworks provide only rudimentary voting-based schemes for combining agent outputs, lacking structured metrics for characterising consensus beyond simple tallies [28], [30]. Second, role specialisation is often coarse and fails to capture the nuanced differences in expertise, responsibility, and perspective that exist in real-world medical teams. Third, explainability and evidence traceability remain limited, as systems frequently offer free-form rationales with weak links to clinical guidelines or primary literature, which constrains clinical acceptance. Finally, the absence of adaptive learning mechanisms means that performance is not systematically improved over time [31]– [35]. Existing approaches such as MDAgents [36], [37] and TeamMedAgents [38]–[40] mark important progress, but they still rely primarily on majority voting or basic opinion aggregation and pay limited attention to the quality and coherence of consensus formation. To address these deficiencies, we propose a novelMultiAgent Medical Decision Consensus Matrix System. The framework introduces a structured matrix representation that encodes expert opinions as quantified treatment preferences, clinical reasoning, confidence scores, and documented conarXiv:2512.14321v1  [cs.MA]  16 Dec 2025

---

<!-- Page 2 -->

Fig. 1. Motivation. Traditional tumor multidisciplinary team (MDT) meetings rely on unstructured discussion among human experts, often lacking quantitative consensus measurement and traceable evidence for treatment decisions. Our framework replaces each MDT role with a specialized large language model agent, aggregates their structured preferences into a mathematically grounded consensus matrix, and uses reinforcement learning together with guideline- and literature-based evidence retrieval to produce oncology treatment recommendations with quantified agreement and full evidence traceability. cerns, thereby enabling objective consensus measurement using Kendall’s coordination coefficient. Our architecture deploys seven distinct medical role agents with tailored professional characteristics and interaction protocols, mirroring the dynamics of real-world MDTs. We model the consensus formation process as a Markov Decision Process and apply advanced Reinforcement Learning methods such as Q-Learning, PPO and DQN to enhance both recommendation quality and consensus efficiency [41]. Each agent’s opinion is supported by a traceable evidence chain that cites clinical guidelines including NCCN and ESMO as well as peer-reviewed studies from PubMed, ensuring transparency and clinical credibility (see Figure 1). Our maincontributionsare: •We introduce a consensus matrix representation that captures confidence-weighted preferences, reasoning and concerns from multiple specialised agents, and employ Kendall’s coordination coefficient to obtain an interpretable, quantitative measure of agreement within the virtual MDT. •We design a role-specialised multi-agent architecture with seven virtual MDT members and formulate their interactions as a Markov Decision Process, optimised with QLearning, PPO and DQN to improve both decision quality and the efficiency of reaching consensus. •We build an evidence-grounded decision pipeline that enforces explicit guideline- and literature-based evidence chains for every recommendation, and we empirically validate the system through comprehensive experiments and expert evaluation in oncology decision-making scenarios [42]. The remainder of this paper is organized as follows. Section II reviews related work in multi-agent medical systems and consensus algorithms. Section III details our consensus matrix framework and multi-agent architecture. Section IV presents a comprehensive experimental evaluation, including clinical validation and comparisons with baseline approaches. Section V discusses implications, limitations, and clinical considerations, while Section VI concludes with future research directions. II. RELATEDWORK A. Single-Agent Medical Large Language Models Recent advancements in Large Language Models (LLMs) [43]–[45]have catalyzed a paradigm shift in medical artificial intelligence. The choice of architecture significantly impacts performance, with mixture-of-experts approaches demonstrating enhanced model capacity while maintaining computational efficiency [46], [47]. General-purpose models have demonstrated remarkable proficiency in clinical tasks; for instance, GPT-4 achieved approximately 86% accuracy on the USMLE Step 1 examination, exhibiting expert-level reasoning capabilities [24], [48]. Domain-specific adaptations have further pushed these boundaries. Med-PaLM 2 [25], fine-tuned specifically on medical corpora, reached 86.5% accuracy on the MedQA benchmark, surpassing human passing standards [25]. Similarly, ClinicalBERT utilized domain-adaptive pre-training on electronic health records to achieve state-of-the-art performance in clinical named entity recognition and readmission prediction [49], [50]. Despite these successes, single-agent approaches inherently lack the collaborative diversity required for complex clinical decision-making, often failing to capture the multi-perspectival nature of real-world Multidisciplinary Team (MDT) consultations.

---

<!-- Page 3 -->

B. Multi-Agent Systems in Healthcare To overcome the limitations of single-agent systems, recent research has explored multi-agent architectures that simulate clinical collaboration. MDAgents introduced an adaptive collaboration framework where agent roles are dynamically assigned based on task complexity, achieving 78.3% accuracy on medical QA benchmarks [36], [51]. Building on this, TeamMedAgents implemented structured teamwork protocols derived from human medical teams, such as ”mutual performance monitoring,” to enhance decision reliability [38]. In specialized domains, RareAgents demonstrated the efficacy of multi-agent systems in diagnosing rare diseases by simulating a team of specialists to synthesize fragmented evidence [52]. Additionally, MedOrch proposed a tool-augmented orchestration framework to integrate diverse medical specialists [53]. Recent evaluations of different LLM architectures have shown varying performance characteristics, with some models demonstrating superior performance in medical reasoning tasks. However, these existing systems primarily rely on simple voting mechanisms or unstructured dialogue for aggregation, lacking a mathematically rigorous framework to measure and optimize the quality of consensus formation. C. Medical Decision Support and Consensus Algorithms Consensus formation is central to clinical practice, traditionally managed through structured human protocols. The Delphi method has long been the gold standard for achieving expert agreement, though it is time-consuming and iterative [54]. In computational settings, voting-based aggregation methods like Borda count have been applied to ensemble decision-making. However, their application in LLM-based medical systems remains limited. Most current multi-agent medical systems employ majority voting or weighted averaging, which fails to capture the nuance of clinical disagreement or the strength of expert conviction. There is a critical need for advanced consensus algorithms that can quantify agreement levels, such as Kendall’s coefficient of concordance, to ensure that AIgenerated recommendations reflect a true clinical consensus rather than a mere statistical aggregate. D. Explainable AI in Medical Applications Explainability is a non-negotiable requirement for the clinical deployment of AI systems. Traditional post-hoc explanation methods, such as Shapley Additive Explanations (SHAP) [55] and Local Interpretable Model-agnostic Explanations (LIME) [56], have been widely applied to medical imaging and risk prediction models. While these techniques provide feature importance scores, they often fail to offer the semantic reasoning and evidence traceability required by clinicians. Recent efforts have focused on ”Chain-of-Thought” reasoning, but these often lack grounding in verifiable external evidence. Our work addresses this gap by integrating a structured evidence chain that explicitly links agent decisions to clinical guidelines and peer-reviewed literature, ensuring that the consensus process is not only mathematically robust but also clinically transparent. III. METHODOLOGY A. Problem Formulation We formalize the multi-agent medical consensus process as a collaborative decision-making problem. Given a patient case Ccharacterized by clinical featuresf∈R d whered= 247 represents the dimensionality of our clinical feature space, encompassing demographics, vital signs, laboratory results, and comorbidity indices. The decision space consists of a discrete set of treatment optionsT={t 1,...,t K}, whereK= 7. The specific options are defined asT={Surgery, Chemotherapy, Radiotherapy, Immunotherapy, Combination Therapy, Palliative Care, Watchful Waiting}. Each treatmentt k ∈ Tis characterized by a vector of clinical attributesv k = [ηk,τ k,q k,c k]T , representing expected efficacyη k∈[0,1], toxicity riskτ k∈[0,1], quality of life impactq k ∈[−1,1], and economic costc k ∈R +, respectively. The collaborative team is modeled as a set of specialized agentsA={a 1,...,a N}, whereN= 7. Each agenta i embodies a distinct clinical role with specialized knowledge and priorities. We define the agent set mapping as: A=    a1 :Oncologista 2 :Radiologist a3 :Nursea 4 :Psychologist a5 :Patient Advocatea 6 :Nutritionist a7 :Rehabilitation Therapist    (1) For a given caseC, each agenta i generates a structured opiniono i, defined as a tuple: oi = (pi,r i,κ i,Z i,E i)(2) wherep i ∈[−1,1] K is the treatment preference vector, withp i,k denoting the preference score for treatmentt k (−1: strongly oppose,0: neutrality,1: strongly support);r i is the natural-language clinical reasoning (up to 512 tokens); κi∈[0,1]is the self-assessed confidence score;Z i is the set of documented clinical concerns (e.g., “cardiotoxicity risk”); andE i is the evidence chain linking the decision to relevant guidelines and literature. The system’s goal is to identify the optimal treatmentt ∗ that maximizes a composite objective functionJ(t), balancing group consensus, clinical appropriateness, and evidence quality: t∗ = arg max t∈T J(t)(3) J(t) =α·Consensus(t)+β·ClinicalFit(t)+γ·EvidenceQuality(t) (4) whereα= 0.4,β= 0.4,γ= 0.2are empirically determined weights, and consensus(t)is measured using Kendall’s coefficient of concordance. B. System Architecture Our multi-agent system architecture consists of five interconnected components as illustrated in Figure 2: (1) Role-specialized agent layer.The first component is a layer of seven virtual medical specialists that collectively

---

<!-- Page 4 -->


### Patient Case


Fine-tuned


### Specialized Medical Agents



### Discussion & Feedback



### Evidence Retrieval Module



### Consensus Matrix



### Engine


Reinforcement Learning Driven Consensus Formation (e.g., PPO) Guideline/Literature/Clinical


### Data



### Audit Logging System



### GRADE Score



### Evidence Chain Generation



### Retrieval



### Final Treatment


Fig. 2. Multi-Agent Medical Decision Consensus Matrix System Architecture. The system integrates specialized medical role agents, consensus matrix computation, reinforcement learning optimization, and evidence-based explainability mechanisms with specific data flow dimensions and processing stages. form the MDT. Each specialist is implemented as a fine-tuned Qwen-2.5-72B model equipped with a role-specific prompting strategy and a curated knowledge base aligned with that role (e.g., oncology guidelines for the oncologist, imaging protocols for the radiologist). All models are quantized to 8- bit precision, so that a single agent with 72B parameters fits into approximately 36 GB of memory, making it feasible to run the full team on modern multi-GPU servers. (2) Evidence retrieval module.Beneath the agents sits a retrieval-augmented generation (RAG) module that provides shared access to external knowledge. It uses a FAISS vector database containing around 1.2M embeddings of clinical guideline passages, a PubMed


### abstract corpus with roughly 34M entries, and structured


mappings of key electronic medical record (EMR) fields. Text is embedded into a 1024-dimensional space using thesentence-transformers/all-MiniLM-L6-v2 model, allowing each agent to retrieve guideline- and literature-level evidence conditioned on both its role and the specific patient case. (3) Consensus matrix computation engine.As agents update their opinions, the consensus matrix computation engine maintains a matrixM∈R 7×7 that aggregates the normalised, confidence-weighted preferences for each treatment. This component performs real-time updates ofM, computes Kendall’s coefficient of concordanceWto quantify agreement, and applies preference ranking algorithms to derive a group ordering over treatments. Convergence is detected using a tolerance threshold ofϵ= 0.05, which prevents unnecessary additional rounds once a stable consensus has been reached. (4) Reinforcement learning optimizer.To coordinate how the agents interact over multiple rounds, we introduce a reinforcement learning (RL) optimizer that learns policies on top of the consensus dynamics. The framework combines several algorithms: Q-Learning with learning rateα= 0.1 and discount factorγ= 0.95, PPO with clipping ratio0.2 and GAE parameterλ= 0.95, and DQN with a replay buffer of size 10K and a target network updated every 100 steps. These algorithms operate on the same MDP formulation and are used to discover strategies that improve both the speed of convergence and the quality of the final recommendation. (5) Explanation generation system.The final component is an explanation layer that turns model outputs into clinically interpretable justifications. It assembles an evidence chain for each recommendation, performs automated GRADE assessment of guideline and literature items, and records audit logs with millisecond time-stamp precision for traceability. Naturallanguage explanations are generated using template-based structures combined with clinical terminology validation, so that the resulting narratives are fluent while remaining faithful to the underlying evidence and decision logic. Algorithm 1Multi-Round Consensus Formation Require:Patient caseC, agent setA, max roundsR max = 3 Ensure:Consensus matrixM, final recommendationt ∗ 1:Initialize roundr= 1,W (0) = 0 2:repeat 3:foreach agenta i∈Ado 4:context i←RetrieveEvidence(C,a i.role) 5:o (r) i ←GenerateOpinion(C,a i,context i,M (r−1)) 6:UpdateM (r) using Eq. (4) and (5) 7:end for 8:W (r)←ComputeKendallW(M (r)) 9:ifW (r)≤0.7ANDr<R max then 10:D←IdentifyDiscordantAgents(M (r)) 11:ProvideFeedback(D,M (r)) 12:end if 13:r←r+ 1 14:untilW (r−1) >0.7ORr>R max 15:t ∗←arg max k P iM (r−1) i,k 16:returnM (r−1),t∗

---

<!-- Page 5 -->

C. Consensus Matrix Framework The core innovation of our approach lies in the Consensus MatrixM∈R N×K , where entryM i,k represents the normalized, confidence-weighted preference of agenta i for treatment tk. The matrix construction and consensus formation proceed through the following rigorous steps: Step 1: Preference Normalization.To account for varying scales in agent scoring tendencies, raw preference scores pi,k∈[−1,1]are min-max normalized per agent: ˆpi,k = pi,k−min jpi,j maxjpi,j−min jpi,j +ϵ (5) whereϵis a small constant to prevent division by zero. Step 2: Confidence Weighting.We integrate the agent’s self-assessed confidenceκ i and the density of documented concerns|Z i|to compute the final matrix entry. Agents with higher confidence and fewer unaddressed concerns exert greater influence: Mi,k = ˆpi,k·κ i· 1 1 + ln(1 +|Zi|) (6) This weighting mechanism naturally dampens the impact of opinions formed under high uncertainty or significant clinical reservations. Step 3: Consensus Measurement.We quantify the level of group agreement using Kendall’s Coefficient of Concordance (W). LetR k = PN i=1 rank(Mi,k)be the sum of ranks for treatmentt k. The coefficientWis calculated as: W= 12 PK k=1(Rk− ¯R)2 N 2(K 3−K) (7) where ¯R= N(K+1) 2 is the expected mean rank sum.W ranges from 0 (no agreement) to 1 (complete agreement). We empirically establish a consensus threshold ofW >0.7based on pilot validation. Step 4: Iterative Refinement.IfW≤0.7, the system identifies ”discordant agents” whose preference vectors deviate significantly from the group mean. Let ¯M·,k be the mean score for treatmentt k. The discordance score for agenta i is: Di = KX k=1 |Mi,k− ¯M·,k|(8) Agents withD i >µ D+σD are prompted to reconsider their position in the subsequent dialogue round, receiving specific feedback on the points of contention. D. Multi-Agent Role Specialization Our system instantiates seven specialised medical role agents that collectively approximate the composition of a typical oncology MDT. Each agent is associated with a distinct knowledge base, a set of role-specific decision factors and an explicit preference model, so that differences in clinical perspective are reflected in the underlying scoring functions. Oncologist agent (a 1).The oncologist agent operates on a large oncology-focused knowledge base comprising approximately 47,000 guideline documents (NCCN, ESMO, ASCO) and 890,000 cancer research papers. Its decisions prioritise tumour stage (35% weight), histology (25%), molecular markers (20%), performance status (15%) and prior treatment history (5%). Lete 1j,s 1j andt 1j denote, respectively, the normalised scores for efficacy, survival benefit and toxicity of treatment tj from the oncologist’s perspective. The preference for option


### tj is modelled as


p1j = 0.6e 1j + 0.3s 1j + 0.1t−1 1j ,(9) and, for standard cases, the typical confidence lies in the range c1∈[0.8,0.95]. Radiologist agent (a 2).The radiologist agent draws on a corpus of 23,000 imaging protocols, 340,000 radiology reports and tumour measurement guidelines. Its assessment focuses on imaging findings (45% weight), observed tumour response (30%), anatomical constraints (15%) and procedural feasibility (10%). We denote byi 2j,a 2j andm 2j the imaging support, anatomical fit and monitoring ability scores for treatmentt j.


### The corresponding preference function is


p2j = 0.5i 2j + 0.3a 2j + 0.2m 2j,(10) with typical confidencec 2∈[0.75,0.90]depending on imaging quality and interpretability. Nurse agent (a 3).The nurse agent is informed by 18,000 nursing protocols, patient care guidelines and side-effect management procedures. It emphasises patient tolerance (40% weight), care complexity (25%), resource requirements (20%) and the availability of family support (15%). Letb 3j denote the care burden of treatmentt j,t 3j the patient tolerance score andf 3j the available family support. Preferences are computed as p3j = 0.4 (1−b 3j) + 0.3t3j + 0.3f 3j,(11) and the corresponding confidence values typically fall within c3∈[0.70,0.85], reflecting the depth of nurse–patient interaction. Psychologist agent (a 4).The psychologist agent relies on a knowledge base of roughly 12,000 psycho-oncology studies, mental health assessment tools and research on coping mechanisms. Its decision criteria include mental health status (45% weight), coping capacity (25%), social support (20%) and treatment-related anxiety (10%). We letd 4j denote the psychological impact (higher is worse),c 4j the coping alignment anda 4j the extent to which treatmentt j preserves autonomy. The preference score is defined as p4j = 0.4d−1 4j + 0.3c 4j + 0.3a 4j,(12) with typical confidencec 4 ∈[0.65,0.80]depending on the completeness and quality of psychological assessment. Patient advocate agent (a 5).The patient advocate agent is grounded in patient rights documentation, informed consent protocols, ethical guidelines and cost–benefit analyses. It gives predominant weight to patient preferences (50%), complemented by ethical considerations (25%), quality of informed consent (15%) and treatment accessibility (10%). We denote byv 5j the alignment with patient values, bye 5j the ethical

---

<!-- Page 6 -->

alignment, and byx 5j the accessibility of treatmentt j. Its


### preference function is


p5j = 0.5v 5j + 0.25e 5j + 0.25x 5j,(13) and when patient preferences are clearly documented, the confidence scores typically lie inc 5∈[0.75,0.90]. Nutritionist agent (a 6).The nutritionist agent uses a knowledge base of about 8,500 nutrition–oncology studies, dietary guidelines, information on supplement interactions and metabolic considerations. Its decision factors include nutritional status (40% weight), treatment–nutrition interactions (30%), metabolic impact (20%) and the patient’s dietary capacity (10%). Letn 6j denote the nutritional support offered by tj,r 6j the dietary restriction imposed andm 6j the metabolic compatibility. We define p6j = 0.4n 6j + 0.3 (1−r 6j) + 0.3m6j,(14) and typical confidence valuesc 6 ∈[0.60,0.75]reflect the completeness of nutritional assessment. Rehabilitation therapist agent (a 7).The rehabilitation therapist agent is built on 6,200 rehabilitation protocols, functional assessment tools and quality-of-life measures. It considers functional capacity (35% weight), rehabilitation potential (30%), mobility impact (20%) and preservation of independence (15%). We denote byf 7j the functional preservation score, byr 7j the rehabilitation potential, and byℓ 7j the mobility impact (higher means worse). Its preference for


### treatmentt j is expressed as


p7j = 0.35f 7j + 0.3r 7j + 0.35ℓ−1 7j ,(15) with confidence values typically in the rangec 7∈[0.65,0.80] depending on the availability of functional assessment data. Each agent is controlled via a role-specific prompting template that specifies (i) its identity and expertise, (ii) a case presentation with role-relevant highlights, (iii) retrieved evidence, (iv) a decision framework tailored to the corresponding specialty, and (v) an output schema for structured opinion generation. E. Reinforcement Learning Formulation We formulate the consensus formation process as a Markov Decision Process (MDP) characterised by a state spaceS, an action spaceA RL, transition dynamicsPand a reward function R. Each states∈Sis represented by a feature vector s= (f,m,r,c,W)∈R 311,(16) wheref∈R 247 denotes the patient clinical features,m∈ R49 is the flattened7×7consensus matrix,r∈ {1,2,3} indicates the current discussion round,c∈R 7 collects the agents’ confidence scores, andW∈[0,1]is the current value of Kendall’s coefficient of concordance. The action space combines treatment choices with highlevel interaction modes. We introduce a finite set of interaction modesU={u 1,u 2,u 3,u 4}and define ARL =T ×U,(17) so that each action specifies both a candidate treatment and an interaction strategy. In our implementation,u 1 corresponds to encouraging consensus,u 2 to requesting clarification,u 3 to providing feedback andu 4 to maintaining the current position, yielding|A RL|= 28when|T|= 7. State transitions follow the consensus protocol in Algorithm 1. For simulation and training we approximate the


### transition probabilities by


P(s′|s,a) =    0.8ifaleads to improved consensus, 0.6ifamaintains the current consensus level, 0.3ifareduces consensus quality, 0otherwise, (18) which captures the qualitative effect of different interventions on the consensus matrix while keeping the MDP tractable. The reward functionR(s,a,s ′)encourages fast convergence towards stable and clinically appropriate decisions. We define R=w 1∆W+w 2S−w 3D+w 4Q,(19) where∆W=W t−Wt−1 measures the change in concordance between consecutive rounds,Sis an opinion-stability score reflecting how consistent agent preferences remain across rounds,Dquantifies disagreement within the team, andQis an external clinical-quality signal derived from expert validation or ground-truth labels in the training data. The coefficients w1,...,w 4 control the trade-off between these four components. To optimise policies over this MDP, we consider several deep reinforcement learning algorithms. In the Q-learning setting, we adopt anϵ-greedy exploration strategy withϵ= 0.1, learning rateα= 0.1and discount factorγ= 0.95. The action-value function is approximated by a three-layer multilayer perceptron with architecture [311, 512, 256, 28] and ReLU activations. For policy-gradient optimisation, we employ Proximal Policy Optimization (PPO) with clipping ratioϵ clip = 0.2, generalised advantage estimation parameterλ= 0.95and KLdivergence penalty coefficientβ KL = 0.01. The PPO policy network uses layer sizes [311, 256, 128, 28] with a softmax output, and the value network follows [311, 256, 128, 1] with a linear output layer. We also implement a Deep Q-Network (DQN) variant with an experience replay buffer of size 10,000 and a target network updated every 100 steps. The main network has dimensions [311, 512, 256, 128, 28] and uses a double DQN with duelling streams and skip connections between the second and fourth layers to facilitate stable training. All reinforcement learning agents are trained on simulated episodes generated from clinical case databases. Each episode comprises up to three consensus rounds, with early termination once a concordance level ofW >0.7is achieved. Training is performed with a batch size of 32 using the Adam optimiser with learning rate10 −3 and gradient clipping at a maximum norm of 0.5 to ensure stable optimisation.

---

<!-- Page 7 -->

Algorithm 2Evidence Chain Generation Require:Patient caseC, agent rolerole, treatment recommendationt Ensure:Evidence chainE= {guidelines,literature,clinical data} 1:query←constructQuery(C.features,role,t) 2:guidelines←retrieveGuidelines(query, top k=3) 3:literature←retrieveLiterature(query, top k=5, min year=2018) 4:clinical data←extractRelevantEMR(C,role) 5:foreachitem∈guidelines∪literaturedo 6:relevance←computeRelevance(item,query) 7:ifrelevance<0.7then 8:Removeitemfrom evidence chain 9:end if 10:end for 11:grade level←assessGRADE(guidelines∪literature) 12:E←formatEvidenceChain(guidelines,literature, clinical data,grade level) 13:returnE F . Evidence-Based Explainability To guarantee clinical trustworthiness and decision traceability, we mandate that every agent’s opinion be substantiated by a rigorous Evidence Chain (E i). The generation of this chain adheres to a strict, multi-stage protocol. Initially, the system executes a targeted retrieval process, querying a vector database for NCCN/ESMO guidelines and PubMed abstracts that are contextually relevant to both the patient’s specific clinical features (f) and the proposed treatment (t k). To ensure the currency and applicability of the retrieved information, documents are subsequently filtered based on a relevance score threshold (>0.7) and recency, with a distinct prioritization for guidelines published within the last two years. Following retrieval, the system employs the GRADE (Grading of Recommendations Assessment, Development and Evaluation) framework to automatically evaluate the quality of each evidence piece. This assessment categorizes evidence into distinct levels: “High” for randomized controlled trials (RCTs) with low bias, “Moderate” for RCTs with limitations or robust observational studies, and “Low/Very Low” for other observational studies or expert opinions. In the final synthesis phase, the agent’s clinical reasoning is integrated with specific citations (e.g., “NCCN Guidelines Breast Cancer v3.2024, p.45”) and the computed evidence strength. This structured


### methodology transforms the system’s output from a potential


“black box” prediction into a verifiable, transparent clinical recommendation. In this way, the system moves beyond opaque prediction and provides transparent, verifiable clinical recommendations grounded in guideline-based and literaturesupported reasoning. IV. EXPERIMENTS ANDRESULTS A. Experimental Setup 1) Datasets and Evaluation Metrics:We evaluate our framework on five diverse medical benchmarks selected for their clinical relevance.MedQA[57] provides 1,273 USMLEstyle questions to assess clinical knowledge and reasoning. PubMedQA[58] (1,000 questions) evaluates evidence synthesis from biomedical literature. For diagnostic reasoning, we useDDXPlus[59] (570 scenarios) andSymCat[60] (1,374 cases), focusing on differential diagnosis and symptom-disease consistency, respectively. Finally,MedBullets[61] (800 cases) targets therapeutic decision-making and consensus formation in treatment planning. Table I summarizes the statistics and metrics for each dataset. 2) Implementation Details:The system is built upon the Qwen-2.5-72B model, deployed with 8-bit quantization requiring 36GB VRAM per agent. Experiments were conducted on a high-performance cluster equipped with 8 NVIDIA A100 80GB GPUs (NVLink interconnect), AMD EPYC 7742 64- core processors, and 1TB system RAM. Model generation parameters were set to a temperature of 0.3 and top-p sampling of 0.9 to ensure deterministic reasoning, with a maximum response length of 1,024 tokens. The consensus protocol utilizes a Kendall’sWthreshold of 0.7, a maximum of 3 discussion rounds, and a convergence tolerance ofϵ= 0.05. For evidence retrieval, we employ a FAISS vector database using cosine similarity to retrieve the top-5 guideline matches with a minimum relevance score of 0.7. Reinforcement learning optimization utilizes PPO (learning rate 0.0003), Q-Learning (ϵ-decay 1.0 to 0.05 over 10k episodes), and DQN (10k experience replay buffer). B. Baseline Methods We compare our approach against seven established baseline


### methods that collectively represent the current state of the art


in medical AI and multi-agent systems. These include: SingleAgent GPT-4 [62], using zero-shot and few-shot prompting (3 examples) with a medical expert persona to model contemporary single-agent medical AI; Chain-of-Thought (CoT) [63], which employs structured step-by-step medical reasoning for single-agent decision-making; Majority V oting [64], a simple aggregation of independent agent responses without explicit consensus modeling; Weighted V oting, which incorporates agent certainty scores as voting weights; Borda Count, a ranked preference aggregation method widely used in multicriteria decision-making; MDAgents [36], an existing multiagent medical reasoning framework with basic doctor role specialization; and TeamMedAgents [38], an advanced role-based collaborative medical AI system with structured interaction protocols. C. Main Results As shown in Table II, our proposed framework consistently outperforms both single-agent and existing multiagent baselines across all five benchmarks. Specifically, our method achieves a 3.6% improvement on MedQA and a

---

<!-- Page 8 -->


### TABLE I



### DATASETSTATISTICS ANDEVALUATIONMETRICS


Dataset # Cases Task Type Primary Metrics Secondary Metrics MedQA 1,273 QA Accuracy Consensus Rate, Confidence PubMedQA 1,000 Literature Accuracy Evidence Quality Score DDXPlus 570 Diagnosis Top-3 Accuracy Ranking Consistency MedBullets 800 Clinical Treatment Accuracy Expert Agreement SymCat 1,374 Symptoms F1-Score Inter-Agent Consistency Fig. 3. Consensus Matrix Performance Analysis: (a) Distribution of Kendall’s W coefficients across all evaluation datasets, (b) Consensus achievement rate vs. case complexity scoring, (c) Convergence analysis showing rounds required to achieve consensus (W >0.7) for different clinical scenarios. 4.4% gain on PubMedQA compared to the strongest baseline, TeamMedAgents. This significant performance uplift validates the efficacy of our structured consensus matrix mechanism in resolving complex clinical ambiguities. Notably, the improvement is most pronounced in tasks requiring evidence synthesis (PubMedQA) and complex differential diagnosis (DDXPlus), suggesting that our system’s ability to integrate diverse specialist perspectives and optimize consensus through reinforcement learning provides a substantial advantage over simple voting or role-based collaboration methods. Furthermore, the high expert rating (8.9/10) and superior consensus coefficient (W= 0.823) confirm that our approach not only improves accuracy but also generates more clinically reliable and cohesive recommendations. D. Ablation Studies 1) Component Contribution Analysis:The ablation results in Table III unequivocally demonstrate the necessity of our proposed architecture. The removal of theConsensus Matrix leads to a significant 4.4% drop in accuracy and a drastic reduction in the consensus coefficient (W= 0.592), highlighting its critical role in structured agreement formation. Similarly, reverting to a single-agent setup (w/o Multi-Agent Architecture) causes the largest performance degradation (- 7.3%), confirming that collaborative intelligence is superior to individual reasoning.Role Specializationalso proves vital, contributing a 4.8% improvement over generic agents, as diverse perspectives prevent groupthink. Furthermore, theEvidence Retrieval Systemadds 3.2% to accuracy by grounding decisions in clinical guidelines, whileRL Optimizationprovides a fine-tuning benefit of 1.6%, ensuring the system adapts to complex scenarios. Comparing our structured consensus approach toSimple Votingreveals a 3.0% accuracy gain, validating that mathematical consensus measurement is more effective than mere aggregation. 2) Reinforcement Learning Strategy Analysis:We evaluated three RL algorithms—Q-Learning, PPO, and DQN—to identify the optimal strategy for consensus formation, as detailed in Table IV.Proximal Policy Optimization (PPO) emerges as the superior choice, achieving the highest accuracy (87.5%) and consensus coefficient (W= 0.823) while requiring the fewest training episodes (8,500) for convergence. Its stability score of 0.95 significantly outperforms both QLearning (0.92) and DQN (0.88), indicating robust policy updates. In contrast,DQNrequires nearly double the training episodes (15,000) for comparable performance, likely due to the instability of value-based methods in high-dimensional state spaces.Q-Learningperforms adequately but lacks the sample efficiency of PPO. TheNo RL (Fixed Policy)baseline lags behind all learning-based methods, underscoring the value of adaptive optimization in navigating the complex decision landscape of medical consultations. 3) Clinical Validation and Expert Evaluation:We conducted blind evaluation with 12 medical experts (4 oncologists, 2 radiologists, 2 nurses, 2 psychologists, 2 patient advocates) using 50 real anonymized clinical cases from three major cancer centers. Expert Panel Composition: A diverse expert panel was assembled, including senior oncologists with over 15 years of clinical experience (n=4), board-certified radiologists specializing in oncologic imaging (n=2), certified oncology nurses with multidisciplinary team (MDT) experience (n=2), licensed psychologists with expertise in psycho-oncology (n=2), and patient advocates with more than 10 years of clinical experience (n=2). Clinical Appropriateness Ratings: The system achieved strong expert-rated performance across all dimensions, including a treatment recommendation quality score of 8.9 ± 1.1 out of 10 (compared with 8.0 ± 1.3 for the best baseline), evidence

---

<!-- Page 9 -->


### TABLE II


MAINRESULTS: ACCURACYCOMPARISONACROSSMEDICALBENCHMARKS Method MedQA PubMedQA DDXPlus MedBullets SymCat Avg. ConsensusWExpert Rating Single-Agent (Zero-shot) 80.2 72.0 74.1 72.5 82.0 - 6.2/10 Single-Agent (Few-shot) 82.1 74.3 76.8 74.2 84.1 - 6.8/10 Chain-of-Thought 83.5 75.8 78.2 75.9 85.3 - 7.1/10 Majority V oting 85.2 76.4 79.5 77.1 86.7 0.542 7.4/10 Weighted V oting 86.1 77.9 80.3 78.3 87.2 0.589 7.6/10 Borda Count 84.8 76.1 78.9 76.8 85.9 0.623 7.3/10 MDAgents 87.3 78.5 81.2 79.6 88.1 0.651 7.8/10 TeamMedAgents 88.1 79.2 82.4 80.3 88.9 0.674 8.0/10 Our Method 91.7 83.6 86.5 84.2 91.3 0.823 8.9/10 Improvement +3.6 +4.4 +4.1 +3.9 +2.4 +0.149 +0.9


### Complete System


w/o Consensus Matrix w/o Multi-Agent Architecture w/o Evidence Retrieval w/o RL Optimization w/o Role SpecializationSimple Voting Instead 75.0 77.5 80.0 82.5 85.0 87.5 90.0Accuracy (%) 87.5 83.1 80.2 84.3 85.9 82.7 84.5


### Accuracy



### Complete System


w/o Consensus Matrix w/o Multi-Agent Architecture w/o Evidence Retrieval w/o RL Optimization w/o Role SpecializationSimple Voting Instead 0.5 0.6 0.7 0.8 0.9Kendall's W 0.823 0.592 0.756 0.791 0.698 0.634


### Consensus W



### Complete System


w/o Consensus Matrix w/o Multi-Agent Architecture w/o Evidence Retrieval w/o RL Optimization w/o Role SpecializationSimple Voting Instead 50Processing Time (s) 45.2 32.1 18.3 38.7 42.8 35.9 28.4


### Speed



### Complete System


w/o Consensus Matrix w/o Multi-Agent Architecture w/o Evidence Retrieval w/o RL Optimization w/o Role SpecializationSimple Voting Instead 9Expert Rating (out of 10) 8.9 7.6 6.2 7.8 8.4 7.2 7.5


### Expert Rating



### Ablation Study Results


Fig. 4. Ablation Study: Component Contribution Analysis. Each system component demonstrates essential contribution to overall performance, with the complete system achieving 87.5% accuracy and 0.823 consensus coefficient. Removal of any core component results in substantial performance degradation, confirming the necessity of our integrated multi-agent consensus matrix architecture. quality and completeness rated at 8.7 ± 0.9 out of 10 with comprehensive guideline citations, consensus reasonableness of 9.1 ± 0.8 out of 10 reflecting high expert agreement with the system’s consensus, clinical explainability scored at 8.8 ± 1.0 out of 10 based on clear evidence chains and reasoning pathways, and practical applicability rated at 8.4 ± 1.2 out of 10, indicating strong feasibility in real clinical settings.Qualitative Feedback Themes: Overall, expert feedback was highly positive: 91.7% of experts described the evidence chains as “comprehensive and clinically relevant,” while 87.5% rated the consensus formation process as “realistic and methodologically sound.” Additionally, 83.3% indicated they would be willing to use the system for clinical decision support, and 79.2% expressed a preference for our approach over existing

---

<!-- Page 10 -->

Our


### Method



### TeamMed



### Agents



### Single



### Agent



### MDAgents


60Processing Time (s) 45.2±3.6 52.7±4.2 12.4±1.0 38.9±3.1 (a) Mean Processing Time (s) Our


### Method



### TeamMed



### Agents



### Single



### Agent



### MDAgents


250Memory Usage (GB) 252.0 180.0 36.0 144.0 (b) Peak Memory Usage (GB) Our


### Method



### TeamMed



### Agents



### Single



### Agent



### MDAgents


0.0 0.5 1.0 1.5 2.0 2.5 3.0Number of Rounds 2.4±0.2 2.8±0.2 N/A 1.0 (c) Consensus Rounds Our


### Method



### TeamMed



### Agents



### Single



### Agent



### MDAgents


100GPU Utilization (%) 78.3 72.1 45.2 69.4 (d) GPU Utilization (%) Our


### Method



### TeamMed



### Agents



### Single



### Agent



### MDAgents


300Cases per Hour79.6 68.4 290.3 92.5 (e) Throughput (cases/hour)


### Computational Performance Analysis


Fig. 5. Computational Performance Analysis. Our method achieves balanced computational efficiency with 45.2s processing time per case and 78.3% GPU utilization, outperforming comparable multi-agent systems while maintaining high throughput. Despite higher memory requirements due to seven specialized agents, the system demonstrates practical scalability for clinical deployment with 79.6 cases per hour processing capacity.


### TABLE III


ABLATIONSTUDY: COMPONENTCONTRIBUTIONANALYSIS System Configuration Accuracy ConsensusWSpeed (s) Expert Rating Complete System 87.5 0.82345.28.9/10 w/o Consensus Matrix 83.1 0.59232.17.6 w/o Multi-Agent Architecture 80.2 - 18.3 6.2 w/o Evidence Retrieval 84.3 0.756 38.7 7.8 w/o RL Optimization 85.9 0.791 42.8 8.4 w/o Role Specialization 82.7 0.698 35.9 7.2 Simple V oting Instead 84.5 0.634 28.4 7.5


### TABLE IV



### REINFORCEMENTLEARNINGALGORITHMCOMPARISON


RL Algorithm Accuracy ConsensusWConvergence Rate Training Episodes Stability Q-Learning 86.8 0.805 86.2% 12,000 0.92 PPO87.5 0.823 89.3% 8,500 0.95 DQN 86.4 0.798 84.7% 15,000 0.88 No RL (Fixed Policy) 85.9 0.791 82.1% - 0.89 single-agent medical AI systems. E. Computational Efficiency and Scalability Table V provides a detailed analysis of the computational feasibility of our framework. While our method incurs higher resource demands compared to single-agent baselines, it demonstrates superior efficiency relative to comparable multiagent systems. Specifically, our system achieves a mean processing time of 45.2 seconds per case, which is 14% faster than TeamMedAgents (52.7s), primarily due to our optimized RLdriven consensus mechanism that reduces the average number of discussion rounds to 2.4. Although the peak memory usage reaches 252 GB due to the simultaneous deployment of seven 72B-parameter agents, the system maintains a high parallel efficiency with 78.3% GPU utilization on an 8×A100 cluster. This configuration supports a sustainable throughput of 79.6 cases per hour, confirming that our approach balances the high computational cost of multi-agent collaboration with practical scalability for clinical deployment.

---

<!-- Page 11 -->

Fig. 6. Clinical Expert Evaluation Results: Radar chart comparing our method against baseline approaches across five clinical evaluation dimensions, based on blind assessment of 50 real cancer cases by 12 medical experts.


### TABLE V



### COMPUTATIONALPERFORMANCEANALYSIS


Metric Our Method TeamMedAgents MDAgents Single-Agent Mean Processing Time (s) 45.2 ± 8.3 52.7 ± 12.1 38.9 ± 7.2 12.4 ± 2.1 Peak Memory Usage (GB) 252.0 180.0 144.0 36.0 Consensus Rounds 2.4 ± 0.7 2.8 ± 1.1 1.0 (voting) N/A GPU Utilization (%) 78.3 72.1 69.4 45.2 Throughput (cases/hour) 79.6 68.4 92.5 290.3 F . Error Analysis and Failure Cases A detailed analysis of the 10.7% of cases (428/4,017) where the system failed to reach consensus reveals distinct systematic patterns that highlight current limitations. The most significant source of failure, accounting for 34.8% of non-consensus cases, involves rare diseases where clinical guidelines are sparse or outdated, leading to divergent agent recommendations. Conflicting evidence in medical literature contributes to another 28.7% of failures, particularly in scenarios where treatment efficacy is debated or varies significantly across studies. Ethical dilemmas, such as end-of-life care decisions where patient values and quality-of-life considerations vary strongly, constitute 19.6% of the discordant cases. Finally, 16.9% of failures arise from resource-related conflicts, specifically concerning expensive treatments with accessibility issues. These findings underscore the necessity for human oversight in complex, ambiguous, or ethically sensitive clinical scenarios and point towards specific areas for future system enhancement. V. DISCUSSION A. Key Findings and Clinical Implications Our experimental results demonstrate several key findings with significant clinical implications for medical decisionmaking systems and MDT consultation practices. The structured consensus matrix framework achieves substantially higher agreement levels (Kendall’sW= 0.823) compared to simple voting approaches (W= 0.542−0.674), indicating more coherent and clinically meaningful group decisions. This 22-52% improvement in consensus quality suggests that mathematical frameworks for measuring agreement can substantially enhance collaborative medical decision-making processes. Furthermore, the 3.7% average accuracy improvement over the best baseline (TeamMedAgents: 83.8% vs. Our Method: 87.5%) translates to approximately 1 in 20 cases receiving more appropriate treatment recommendations. In oncology settings where treatment decisions directly impact survival outcomes, this improvement represents substantial clinical value at scale, potentially affecting thousands of patients annually in large healthcare systems. Additionally, the mandatory evidence chain requirement ensures all recommendations are traceable to clinical guidelines (NCCN, ESMO) and published literature, addressing a critical gap in AI medical systems. Expert ratings of 8.7/10 for evidence quality demonstrate clinical acceptance of automated guideline integration, suggesting potential for improved adherence to evidence-based practice standards. Finally, the 4.8% performance improvement from role specialization (82.7% vs. 87.5% accuracy) demonstrates the value of modeling distinct medical expertise patterns rather than using generic medical agents, supporting the hypothesis that collaborative medical AI should reflect the specialized knowledge and decision-making patterns of real medical team members. B. Limitations and Risk Considerations Despite promising results, our approach has several important limitations that must be carefully considered for clinical deployment. LLM agents may reflect biases present in medical literature and training data, potentially perpetuating historical inequities in healthcare delivery [65], [66]. Our evaluation datasets primarily reflect Western medical practice patterns and may not generalize to diverse global healthcare contexts or underrepresented patient populations. Moreover, evidence retrieval depends on regularly updated guideline databases (NCCN, ESMO updates every 6-12 months), meaning system performance may degrade between updates, particularly for rapidly evolving treatment areas like immunotherapy and precision medicine where new evidence emerges continuously. The 15.9% reduction in consensus achievement for complex cases (Charlson Comorbidity Index≥3) indicates potential limitations in handling multimorbidity scenarios that are increasingly common in aging cancer populations. Rare disease cases show 34.8% failure rates, highlighting the challenge of AI systems in low-prevalence conditions. Furthermore, system outputs require validation by qualified medical professionals before clinical application. The legal and ethical framework for AI-assisted medical decision-making remains evolving, requiring clear protocols for human oversight, accountability, and liability distribution. Finally, the 252GB memory requirement and 45.2-second processing time per case may limit accessibility in resource-constrained healthcare settings,

---

<!-- Page 12 -->

potentially exacerbating healthcare disparities between wellfunded and underfunded institutions. C. Comparison with Human MDT Performance While direct comparison with human MDT performance is challenging due to variability in practice patterns, existing literature provides benchmarks for contextualizing our results. Studies report human MDT consensus rates of 70-85% across different cancer types, with our system achieving 89.3% consensus rate. However, human MDTs handle significantly more complex cases and navigate social, emotional, and contextual factors that our system does not fully capture. D. Ethical and Safety Considerations Clinical deployment requires careful attention to ethical and safety considerations. Clear protocols must establish human oversight responsibilities, final decision authority, and liability distribution between AI system developers, healthcare institutions, and individual practitioners. Robust de-identification protocols, access controls, and audit logging protect patient information while enabling system functionality. Compliance with HIPAA, GDPR, and other privacy regulations requires ongoing attention. Regular auditing for demographic, socioeconomic, and clinical biases is essential, with particular attention to health equity and disparities in treatment recommendations across diverse patient populations. Patients must be informed about AI involvement in their care and maintain the right to opt out of AI-assisted decision-making processes while receiving equivalent quality care. Ongoing monitoring of system performance, regular retraining with updated evidence, and systematic evaluation of clinical outcomes are necessary to ensure maintained safety and efficacy standards. The successful integration of such systems into clinical practice requires collaborative development between AI researchers, medical professionals, ethicists, and healthcare administrators to address these multifaceted considerations comprehensively. VI. CONCLUSION This paper has introduced a Multi-Agent Medical Decision Consensus Matrix System that integrates a mathematically grounded consensus framework, role-specialised virtual MDT agents, reinforcement learning–based optimisation and explicit evidence-chain construction for oncology decision support. Across five medical benchmarks, the system achieved an average accuracy of 87.5% compared with 83.8% for the best baseline, a consensus quality of Kendall’sW= 0.823, and a clinical expert approval rating of 8.9/10, indicating that structured consensus modelling with a practical threshold of W >0.7can yield more accurate and stable recommendations while preserving guideline traceability and GRADEbased evidence appraisal. At the same time, the approach remains complementary to, rather than a replacement for, human expertise: potential biases in training data, dependence on current guidelines and the inherent complexity of ethically sensitive or rare cases underline the need for careful human oversight when deploying such systems in real-world clinical practice.


### ACKNOWLEDGMENTS


The authors thank the medical experts who participated in the clinical evaluation and provided valuable feedback on system design and clinical applicability. We acknowledge the participating cancer centers for providing anonymized clinical cases for validation studies. This research was supported in part by grants from the National Science Foundation and the National Institutes of Health.


### REFERENCES


[1] J. Prades, E. Remue, E. van Hoof, and J. M. Borras, “Multidisciplinary team meetings in cancer care: evidence, challenges, and future directions,”Journal of Cancer Policy, vol. 6, pp. 39–48, 2015. [2] X. Wu, Y .-T. Zhang, K.-W. Lai, M.-Z. Yang, G.-L. Yang, and H.-H. Wang, “A novel centralized federated deep fuzzy neural network with multi-objectives neural architecture search for epistatic detection,”IEEE Transactions on Fuzzy Systems, vol. 33, no. 1, pp. 94–107, 2024. [3] M. L. Fennell, I. P. Das, S. Clauser, N. Petrelli, and A. Salner, “The impact of the multidisciplinary meeting on patient management and survival in the 15-25% range,”Journal of the National Cancer Institute Monographs, vol. 2010, no. 40, pp. 69–80, 2010. [4] E. M. Kesson, G. M. Allardice, W. D. George, H. J. Burns, and D. S. Morrison, “Effects of multidisciplinary team working on breast cancer survival: retrospective, comparative, interventional cohort study,”BMJ, vol. 344, 2012. [5] Y . Xin, S. Luo, X. Liu, H. Zhou, X. Cheng, C. E. Lee, J. Du, H. Wang, M. Chen, T. Liuet al., “V-petl bench: A unified visual parameterefficient transfer learning benchmark,”Advances in neural information processing systems, vol. 37, pp. 80 522–80 535, 2024. [6] Y . Xin, J. Du, Q. Wang, K. Yan, and S. Ding, “Mmap: Multi-modal alignment prompt for cross-domain multi-task learning,” inProceedings of the AAAI Conference on Artificial Intelligence, vol. 38, no. 14, 2024, pp. 16 076–16 084. [7] Y . Xin, S. Luo, P. Jin, Y . Du, and C. Wang, “Self-training with labelfeature-consistency for domain adaptation,” inInternational Conference on Database Systems for Advanced Applications. Springer, 2023, pp. 84–99. [8] C. Yang, Y . He, A. X. Tian, D. Chen, J. Wang, T. Shi, A. Heydarian, and P. Liu, “Wcdt: World-centric diffusion transformer for traffic scene generation,” in2025 IEEE International Conference on Robotics and Automation (ICRA). IEEE, 2025, pp. 6566–6572. [9] B. Pillay, A. C. Wootten, H. Crowe, N. Corcoran, B. Tran, P. Bowden, J. Crowe, and A. J. Costello, “The impact of multidisciplinary team meetings on patient assessment, management and outcomes in oncology settings: A systematic review of the literature,”Cancer Treatment Reviews, vol. 42, pp. 148–172, 2016. [10] S. Lin, “Hybrid fuzzing with llm-guided input mutation and semantic feedback,” 2025. [Online]. Available: https://arxiv.org/abs/2511.03995 [11] B. W. Lamb, N. Sevdalis, J. Benn, C. Vincent, and J. S. Green, “Improving the efficiency of multidisciplinary team meetings in cancer care: a prospective observational study,”JCO Oncology Practice, vol. 9, no. 3, pp. e109–e116, 2013. [12] Y . Xin, S. Luo, H. Zhou, J. Du, X. Liu, Y . Fan, Q. Li, and Y . Du, “Parameter-efficient fine-tuning for pre-trained vision models: A survey,” arXiv e-prints, pp. arXiv–2402, 2024. [13] Y . Xin, Q. Qin, S. Luo, K. Zhu, J. Yan, Y . Tai, J. Lei, Y . Cao, K. Wang, Y . Wanget al., “Lumina-dimoo: An omni diffusion large language model for multi-modal generation and understanding,”arXiv preprint arXiv:2510.06308, 2025. [14] M. Huncovsky, G. Sroka, and J. Meyer, “Cognitive load and information asymmetry in multidisciplinary cancer team meetings: A qualitative analysis,”Journal of Oncology Practice, vol. 20, no. 2, pp. 112–120, 2024. [15] Z. Yu, M. Y . I. Idris, P. Wang, and R. Qureshi, “CoTextor: Trainingfree modular multilingual text editing via layered disentanglement and depth-aware fusion,” inThe Thirty-ninth Annual Conference on Neural Information Processing Systems, Creative AI Track: Humanity, 2025. [16] Y . He, S. Li, K. Li, J. Wang, B. Li, T. Shi, Y . Xin, K. Li, J. Yin, M. Zhang et al., “Ge-adapter: A general and efficient adapter for enhanced video editing with pretrained text-to-image diffusion models,”Expert Systems with Applications, p. 129649, 2025.

---

<!-- Page 13 -->

[17] Q. Niu, K. Chen, M. Li, P. Feng, Z. Bi, L. K. Yan, Y . Zhang, C. H. Yin, C. Fei, J. Liu, B. Peng, T. Wang, Y . Wang, S. Chen, and M. Liu, “From text to multimodality: Exploring the evolution and impact of large language models in medical practice,” 2024. [Online]. Available: https://arxiv.org/abs/2410.01812 [18] L. K. Q. Yan, Q. Niu, M. Li, Y . Zhang, C. H. Yin, C. Fei, B. Peng, Z. Bi, P. Feng, K. Chen, T. Wang, Y . Wang, S. Chen, M. Liu, J. Liu, X. Song, R. Bao, Z. Jiang, and Z. Qin, “Large language model benchmarks in medical tasks,” 2025. [Online]. Available: https://arxiv.org/abs/2410.21348 [19] J. Wang, Y . He, Y . Zhong, X. Song, J. Su, Y . Feng, R. Wang, H. He, W. Zhu, X. Yuanet al., “Twin co-adaptive dialogue for progressive image generation,” inProceedings of the 33rd ACM International Conference on Multimedia, 2025, pp. 3645–3653. [20] G. Team, M. Riviere, S. Pathak, P. G. Sessa, C. Hardin, S. Bhupatiraju, L. Hussenot, T. Mesnard, B. Shahriari, A. Ram ´eet al., “Gemma 2: Improving open language models at a practical size,”arXiv preprint arXiv:2408.00118, 2024. [21] B. Gao, J. Wang, X. Song, Y . He, F. Xing, and T. Shi, “Free-mask: A novel paradigm of integration between the segmentation diffusion model and image editing,” inProceedings of the 33rd ACM International Conference on Multimedia, 2025, pp. 9881–9890. [22] Y . Xin, J. Du, Q. Wang, Z. Lin, and K. Yan, “Vmt-adapter: Parameterefficient transfer learning for multi-task dense scene understanding,” in Proceedings of the AAAI conference on artificial intelligence, vol. 38, no. 14, 2024, pp. 16 085–16 093. [23] X. Wu, H. Wang, W. Tan, D. Wei, and M. Shi, “Dynamic allocation strategy of vm resources with fuzzy transfer learning method,”Peerto-Peer Networking and Applications, vol. 13, no. 6, pp. 2201–2213, 2020. [24] H. Nori, N. King, S. M. McKinney, D. Carignan, and E. Horvitz, “Capabilities of gpt-4 on medical challenge problems,”arXiv preprint arXiv:2303.13375, 2023. [25] K. Singhal, S. Azizi, T. Tu, S. S. Mahdavi, J. Wei, H. W. Chung, N. Scales, A. Tanwani, H. Cole-Lewis, S. Pfohlet al., “Towards expertlevel medical question answering with large language models,”arXiv preprint arXiv:2305.09617, 2023. [26] H. Wang, X. Zhang, Y . Xia, and X. Wu, “An intelligent blockchainbased access control framework with federated learning for genomewide association studies,”Computer Standards & Interfaces, vol. 84, p. 103694, 2023. [27] Y . Zhou, Y . He, Y . Su, S. Han, J. Jang, G. Bertasius, M. Bansal, and H. Yao, “Reagent-v: A reward-driven multi-agent framework for video understanding,”arXiv preprint arXiv:2506.01300, 2025. [28] I. P. Nweke, C. O. Ogadah, K. Koshechkin, and P. M. Oluwasegun, “Multi-agent ai systems in healthcare: A systematic review enhancing clinical decision-making,”Asian Journal of Medical Principles and Clinical Practice, vol. 8, no. 1, pp. 273–285, 2025. [29] Z. Yu, M. Y . I. Idris, and P. Wang, “Visualizing our changing earth: A creative AI framework for democratizing environmental storytelling through satellite imagery,” inThe Thirty-ninth Annual Conference on Neural Information Processing Systems, Creative AI Track: Humanity, 2025. [30] Z. Yu, M. Y . I. Idris, P. Wang, Y . Xia, and Y . Xiang, “Forgetme: Benchmarking the selective forgetting capabilities of generative models,” Engineering Applications of Artificial Intelligence, vol. 161, p. 112087, 2025. [31] X. Wu, H. Wang, Y . Zhang, B. Zou, and H. Hong, “A tutorialgenerating method for autonomous online learning,”IEEE Transactions on Learning Technologies, vol. 17, pp. 1532–1541, 2024. [32] Z. Cao, Y . He, A. Liu, J. Xie, F. Chen, and Z. Wang, “Tv-rag: A temporal-aware and semantic entropy-weighted framework for long video retrieval and understanding,” inProceedings of the 33rd ACM International Conference on Multimedia, 2025, pp. 9071–9079. [33] Y . Xin, L. Zhuo, Q. Qin, S. Luo, Y . Cao, B. Fu, Y . He, H. Li, G. Zhai, X. Liuet al., “Resurrect mask autoregressive modeling for efficient and scalable image generation,”arXiv preprint arXiv:2507.13032, 2025. [34] S. Lin, “Llm-driven adaptive source-sink identification and false positive mitigation for static analysis,” 2025. [Online]. Available: https://arxiv.org/abs/2511.04023 [35] X. Liang, M. Tao, Y . Xia, J. Wang, K. Li, Y . Wang, Y . He, J. Yang, T. Shi, Y . Wanget al., “Sage: Self-evolving agents with reflective and memory-augmented abilities,”Neurocomputing, p. 130470, 2025. [36] Y . Kim, C. Park, H. Jeong, Y . S. Chan, X. Xu, D. McDuff, H. Lee, M. Ghassemi, C. Breazeal, and H. W. Park, “Mdagents: An adaptive collaboration of llms for medical decision-making,”arXiv preprint arXiv:2404.15155, 2024. [37] Y . Tian, Z. Yang, C. Liu, Y . Su, Z. Hong, Z. Gong, and J. Xu, “Centermamba-sam: Center-prioritized scanning and temporal prototypes for brain lesion segmentation,” 2025. [Online]. Available: https://arxiv.org/abs/2511.01243 [38] P. P. Mishra, M. Arvan, and M. Zalake, “Teammedagents: Enhancing medical decision-making of llms through structured teamwork,”arXiv preprint arXiv:2508.08115, 2025. [39] Z. Cao, Y . He, A. Liu, J. Xie, Z. Wang, and F. Chen, “Cofi-dec: Hallucination-resistant decoding via coarse-to-fine generative feedback in large vision-language models,” inProceedings of the 33rd ACM International Conference on Multimedia, 2025, pp. 10 709–10 718. [40] X. Wu, J. Dong, W. Bao, B. Zou, L. Wang, and H. Wang, “Augmented intelligence of things for emergency vehicle secure trajectory prediction and task offloading,”IEEE Internet of Things Journal, vol. 11, no. 22, pp. 36 030–36 043, 2024. [41] X. Wu, Y . Zhang, M. Shi, P. Li, R. Li, and N. N. Xiong, “An adaptive federated learning scheme with differential privacy preserving,”Future Generation Computer Systems, vol. 127, pp. 362–372, 2022. [42] T. Wang, M. Liu, B. Peng, X. Song, C. Zhang, X. Sun, Q. Niu, J. Liu, S. Chen, K. Chen, M. Li, P. Feng, Z. Bi, Y . Wang, Y . Zhang, C. Fei, and L. K. Yan, “From bench to bedside: A review of clinical trials in drug discovery and development,” 2024. [Online]. Available: https://arxiv.org/abs/2412.09378 [43] J. Bai, S. Bai, Y . Chu, Z. Cui, K. Dang, X. Deng, Y . Fan, W. Ge, Y . Han, F. Huanget al., “Qwen technical report,”arXiv preprint arXiv:2309.16609, 2023. [44] A. Liu, B. Feng, B. Xue, B. Wang, B. Wu, C. Lu, C. Zhao, C. Deng, C. Zhang, C. Ruanet al., “Deepseek-v3 technical report,”arXiv preprint arXiv:2412.19437, 2024. [45] S. Hu, X. Han, J. Jiang, Y . Tao, Z. Fang, Y . Dai, S. T. W. Kwong, and Y . Fang, “Distribution-aligned decoding for efficient llm task adaptation,”arXiv preprint arXiv:2509.15888, 2025. [46] D. Zhang, J. Song, Z. Bi, Y . Yuan, T. Wang, J. Yeong, and J. Hao, “Mixture of experts in large language models,”arXiv preprint arXiv:2507.11181, 2025. [47] S. Lin, “Abductive inference in retrieval-augmented language models: Generating and validating missing premises,” 2025. [Online]. Available: https://arxiv.org/abs/2511.04020 [48] H. Qi, Z. Hu, Z. Yang, J. Zhang, J. J. Wu, C. Cheng, C. Wang, and L. Zheng, “Capacitive aptasensor coupled with microfluidic enrichment for real-time detection of trace sars-cov-2 nucleocapsid protein,”Analytical chemistry, vol. 94, no. 6, pp. 2812–2819, 2022. [49] K. Huang, J. Altosaar, and R. Ranganath, “Clinicalbert: Modeling clinical notes and predicting hospital readmission,”arXiv preprint arXiv:1904.05342, 2019. [50] Y . Xin, J. Yan, Q. Qin, Z. Li, D. Liu, S. Li, V . S.-J. Huang, Y . Zhou, R. Zhang, L. Zhuoet al., “Lumina-mgpt 2.0: Stand-alone autoregressive image modeling,”arXiv preprint arXiv:2507.17801, 2025. [51] Z. Cao, Y . He, A. Liu, J. Xie, Z. Wang, and F. Chen, “Purifygen: A riskdiscrimination and semantic-purification model for safe text-to-image generation,” inProceedings of the 33rd ACM International Conference on Multimedia, 2025, pp. 816–825. [52] X. Chen, Y . Jin, X. Mao, L. Wang, S. Zhang, and T. Chen, “Rareagents: Autonomous multi-disciplinary team for rare disease diagnosis and treatment,”arXiv preprint arXiv:2412.12475, 2024. [53] Y . Liet al., “Medorch: Medical diagnosis with tool-augmented reasoning agents for flexible extensibility,”arXiv preprint arXiv:2506.00235, 2025. [54] N. Dalkey and O. Helmer, “An experimental application of the delphi method to the use of experts,”Management science, vol. 9, no. 3, pp. 458–467, 1963. [55] S. M. Lundberg and S.-I. Lee, “A unified approach to interpreting model predictions,” inAdvances in neural information processing systems, 2017, pp. 4765–4774. [56] M. T. Ribeiro, S. Singh, and C. Guestrin, “” why should i trust you?” explaining the predictions of any classifier,” inProceedings of the 22nd ACM SIGKDD international conference on knowledge discovery and data mining, 2016, pp. 1135–1144. [57] D. Jin, E. Pan, N. Oufattole, W.-H. Weng, H. Fang, and P. Szolovits, “What disease does this patient have? a large-scale open domain question

---

<!-- Page 14 -->

answering dataset from medical exams,” inApplied Data Science Track on The Web Conference 2021, 2021. [58] Q. Jin, B. Dhingra, Z. Liu, W. W. Cohen, and X. Lu, “Pubmedqa: A dataset for biomedical research question answering,” inProceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP), 2019, pp. 2567–2577. [59] A. F. Tchango, R. Goel, Z. Wen, J. Martel, and J. Ghosn, “Ddxplus: A new dataset for automatic medical diagnosis,” inThirty-sixth Conference on Neural Information Processing Systems Datasets and Benchmarks Track, 2022. [60] AHEAD Research, “Symcat: Symptom-disease database,” http://www. symcat.com/, 2024, accessed: 2024-01-01. [61] H. Chen, Z. Fang, Y . Singla, and M. Dredze, “Benchmarking large language models on answering and explaining challenging medical questions,”arXiv preprint arXiv:2402.16002, 2024. [62] J. Achiam, S. Adler, S. Agarwal, L. Ahmad, I. Akkaya, F. L. Aleman, D. Almeida, J. Altenschmidt, S. Altman, S. Anadkatet al., “Gpt-4 technical report,”arXiv preprint arXiv:2303.08774, 2023. [63] J. Wei, X. Wang, D. Schuurmans, M. Bosma, b. i. bfe, F. Xia, E. Chi, Q. V . Le, and D. Zhou, “Chain-of-thought prompting elicits reasoning in large language models,” inAdvances in Neural Information Processing Systems, vol. 35, 2022, pp. 24 824–24 837. [64] X. Wang, J. Wei, D. Schuurmans, Q. Le, E. Chi, S. Narang, A. Chowdhery, and D. Zhou, “Self-consistency improves chain of thought reasoning in language models,” inThe Eleventh International Conference on Learning Representations, 2023. [65] Y . Gao, T. Sharma, and Y . Cui, “Addressing the challenge of biomedical data inequality: an artificial intelligence perspective,”Annual review of biomedical data science, vol. 6, no. 1, pp. 153–171, 2023. [66] Y . Gao and Y . Cui, “Deep transfer learning for reducing health care disparities arising from biomedical data inequality,”Nature communications, vol. 11, no. 1, p. 5131, 2020.
