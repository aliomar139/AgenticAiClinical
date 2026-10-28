---
title: "Multimodal artificial intelligence agents in healthcare: a scoping review"
first_author: "Yu"
year: 2026
doi: "10.1038/s41746-026-03060-z"
study_type: "Scoping Review"
source_pdf: "Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.pdf"
total_pages: 40
---

# Multimodal artificial intelligence agents in healthcare: a scoping review

**Authors/First Author:** Yu  
**Year:** 2026  
**Study Type:** Scoping Review  
**DOI / Identifier:** 10.1038/s41746-026-03060-z  
**Original PDF:** `Yu_2026_Multimodal_artificial_intelligence_agents_in_healthcare.pdf` (40 pages)

---


<!-- Page 1 -->


### ARTICLE IN PRESS


https://doi.org/10.1038/s41746-026-03060-z Received: 22 September 2025 Accepted: 20 July 2026 Cite this article as: Yu, K., Zhou, S., Hou, Y . et al. Multimodal artificial intelligence agents in healthcare: a scoping review. npj Digit. Med. (2026). https://doi.org/10.1038/ s41746-026-03060-z Kai Yu, Shuang Zhou, Yu Hou, Yiran Song, Min Zeng, Fangqiao Tian, Jin Du, Wenya Xie, Biao Yin, You Chen, Feifan Liu, Jie Ding, Zirui Liu, Mingquan Lin & Rui Zhang We are providing an unedited version of this manuscript to give early access to its findings. Before final publication, the manuscript will undergo further editing. Please note there may be errors present which affect the content, and all legal disclaimers apply. If this paper is publishing under a Transparent Peer Review model then Peer Review reports will publish with the final article. © The Author(s) 2026. Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this article are included in the article's Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article's Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.


### npj Digital Medicine



### Article in Press


Multimodal artificial intelligence agents in healthcare: a scoping review

---

<!-- Page 2 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


Multimodal Artificial Intelligence Agents in Healthcare:


### A Scoping Review


Kai Yu1,6, Shuang Zhou1,6, Yu Hou1, Yiran Song1, Min Zeng1, Fangqiao Tian2, Jin Du2, Wenya Xie3, Biao Yin4, You Chen5, Feifan Liu4, Jie Ding2, Zirui Liu3, Mingquan Lin1✉ & Rui Zhang1✉

1Division of Computational Health Sciences, Department of Surgery, University of Minnesota, Minneapolis, MN, USA 2School of Statistics, University of Minnesota, Minneapolis, MN, USA 3Department of Computer Science & Engineering, University of Minnesota, Minneapolis, MN, USA 4Department of Population and Quantitative Health Sciences, University of Massachusetts Chan Medical School, Worcester, MA, USA 5Department of Biomedical Informatics, Vanderbilt University Medical Center, Nashville, TN, USA 6These authors contributed equally: Kai Yu, Shuang Zhou ✉e-mail: lin01231@umn.edu, ruizhang@umn.edu


### Abstract


Multimodal artificial intelligence (AI) agent s are emerging in healthcare as systems that integrate heterogeneous clinical data, foundation models (FMs), tools, and agentic workflows, but their applications and translational readiness remain unclear . We conducted a scoping review of 37 peer-reviewed studies published between January 2022 and June 2025. Included studies covered  clinical decision support (N=17), clinical documentation and report generation (N=3), clinical monitoring and health management (N=13), and medical education and training (N=4). We synthesized modality combinations and fusion strategies, FM utilization and agent architectures, tool integration, agent capabilities, and evaluation practices . Current systems were predominantly text - centric, frequently used closed -source FMs, and remaine d concentrated in prototype or early technical evaluation stages. Safety, fairness, prospective outcome-based validation, and real-world deployment evidence were limited. These findings suggest that multimodal AI agents are best interpreted as emerging augmentative systems requiring stronger evaluation before clinical translation.

---

<!-- Page 3 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS



### Introduction


Modern healthcare depends on heterogeneous sources of information, such as clinical notes, medical images, electronic health records (EHRs), and physiological signal s that together capture the complexity of human health and disease1. Multimodal information is therefore intrinsic to healthcare and has d emonstrated clear advantages across diverse applications, including disease diagnosis 2,3, treatment planning 4, and medical question answering (QA)5,6. For example, integrating hematoxylin and eosin (H&E) histopathology images with gene expression data has been shown to improve the prediction of response to neoa djuvant chemotherapy in muscle -invasive bladder cancer 7. Compared to traditional single -modality approaches, multimodal methods integrate complementary information from diverse sourc es, often improving performance and broadening the evidentiary basis for clinical decision support8,9. Despite recent advances, traditional multimodal approaches remain functionally static10,11. While models , like MPath -Net12, have improved classification performance by fusing pathology images and reports, they lack the methodological capacity for proactive reasoning and adaptability required in dynamic clinical environments 13–15. This limitation has catalyzed a conceptual shift toward agentic systems, autonomous entities that fundamentally differ from static predictors  through architectures for perception, memory management, planning, and tool orchestration16–18. However, this transition from decision support to more autonomous AI systems introduces profound ethical and translational challenges. Seminal scholarship on clinical AI has highlighted concerns about algorithmic accountability and the design of appropriate human –AI collaboration and oversight 19,20. Recent studies13,21 further warn that complex LLM -driven workflows are prone to hallucinations in their reasoning trajectories and benefit from clinician -in-the-loop safeguards to mitigate patient harm.  Therefore, while agents offer a promising pathway to handle healthcare complexity, their evidentiary standing and deployment implications require rigorous examination, particularly in relation to clinical safety protocols, auditability, and oversight. Although this intersection has been discussed conceptually in normative literature, it remains underexplored for concrete multimodal agent architectures and their current level of clinical readiness. Although growing attention has been devoted to multimodal medical AI agents, several key questions remain unresolved. Specifically: (Q1) Which clinical applications and types of medical data have been investigated for multimodal agents? (Q2) What architectural designs have been proposed, and how do these agents integrate heterogeneous multimodal data? (Q3) How have such systems been evaluated, and what do current evaluation practices permit us to conclude about their translational readiness? While previous reviews have examined the role of agents in medicine 22–27, they have primarily focused on text -based interaction, with comparatively limited analysis of the

---

<!-- Page 4 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


methodological complexity involved in integrating high-dimensional multimodal data and of the uneven evidentiary strength of current studies. For example, Wang et al.22 provide a comprehensive overview of LLM -based medical agents and high -level architectures, but their review remains largely descriptive and only briefly addresses the architectural mechanisms for multimodal perception, tool orchestration , and the methodological and ethical issues of clinical translation. Similarly, Yao et al.23 survey LLM-based multi-agent AI hospital systems and outline core components and high -level challenges, but their perspective remains simulation -centric. Their review discusses multimodal integration and challenges such as safety, robustness, and evaluation at a high level within AI hospital simulations, yet provides only limited, non -systematic analysis of how these issues and multimodal clinical signals are handled in clinically oriented multimodal agent studies. Taken together, these prior surveys provide important conceptual foundations, but they do not yet offer an integrated view that connects multimodal agent architectures, evidence stratificatio n, evaluation practice, and translational governance.  This review addresses this gap through a structured scoping synthesis of multimodal agent systems in healthcare. First, we systematically map the landscape of clinical applications, data modalities, and tool integrations. Second, we deconstruct the architectural paradigms of these agent systems, focusing on multimodal fusion strategies and the emergence of advanced agentic capabilities. Third, we examine current evaluation practices in light of study maturity, dataset realism, and translational constraints, including regulatory hurdles, ethical implications, and safety gaps. Overall, this review aims to clarify what the current literature does and does not support regarding the clinical integration of multimodal AI agents. To ensure terminological consistency, we adopt a structured vocabulary for multimodal data types, agentic architectures, and evaluation dimensions, with key terms summarized in Box 1.

---

<!-- Page 5 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


Box 1 | Terms and Concepts (Informed by Established Ontologies and Frameworks) Multimodal Data: Data derived from multiple sources (e.g., physiological signals, text) emphasizing interoperability to support holistic patient information integration. Signals: Continuous physiological waveforms (e.g., ECG, EEG) requiring dedicated signal processing, distinguished from discrete measurements. Time-series: Structured sequential data (e.g., vital signs, longitudinal lab results) focusing on temporal dynamics and prediction. Audio: Acoustic inputs (e.g., speech, heart sounds) often processed via spectrograms for interaction or auscultation. Foundation Models (FMs): Large-scale pre-trained models that learn generalizable representations and serve as adaptable backbones for downstream tasks. Static Pipeline : A pre -defined workflow in which multimodal inputs are processed through fixed model or tool sequences without explicit task planning, stateful memory, adaptive tool orchestration, or collaborative agent behavior. In this review, such systems are distinguished from agentic systems. Interactive Agent: A system capable of dynamic interaction with users or environments, adjusting its responses or actions based on incoming feedback. Multimodal AI Agent: An agentic or semi-autonomous computational system governed by an LLM/VLM or related FM that integrates multimodal clinical data to support healthcare-related goals. Unlike static models, such systems exhibit dynamic capabilities such as task planning, tool u sage, memory, or collaborative reasoning. In this review, eligible systems also required at least two clinical modalities and an LLM/VLM/FM as a central reasoning or orchestration component. Agent Capability: Functional competencies of an AI agent, includ ing perception, planning, action, memory, and evolution. Multi-Agent System: A collaborative framework where multiple AI agents interact, coordinate, and negotiate to solve complex tasks that exceed the capacity of a single agent. Fusion Strategies: Early, intermediate, late, and hybrid fusion strategies that define how multimodal information is combined. Retrieval-Augmented Generation (RAG): A framework that integrates external retrieval with generative modeling to improve factual grounding and reduce hallucinations. In-Context Learning: Performing new tasks by leveraging instructions or examples in the input prompt without updating model parameters. Auxiliary-Model Training: Training smaller, task-specific expert models that serve as modular tools within a larger agentic system. Evaluation Dimensions: Key criteria for assessing medical AI systems, including effectiveness, efficiency, robustness, explainability, fairness, safety, and usability. Note: Data taxonomies are informed by IEEE standards and FAIR principles28, and the agentic concepts are synthesized from agent-modeling frameworks in recent literature17.

---

<!-- Page 6 -->


### ARTICLE IN PRESS


Fig. 1 | Overview of multimodal AI agent systems in healthcare.

We analyzed the included studies from multiple perspectives, including system environment, multimodal fusion strategies, external tool integration, core models and system architectures, agent capabilities, clinical applications, and evaluation practices. Icons sourced from Flaticon.com (full attributions in Supplementary Note 1). Logos are trademarks and used for identification only.


### ARTICLE IN PRESS


---

<!-- Page 7 -->


### ARTICLE IN PRESS



### Results



### Overview of the Scope


This section synthesizes the key findings of the scoping review in relation to the current evidence base on multimodal AI agent systems in healthcare (Fig. 1). Consistent with the operational framework used in this review,  we focus on systems that integrate at least two clinical data modalities , employ LLMs or related FMs as central reasoning or orchestration components , and demonstrate agentic capabilities such as perception, action, memory, planning, or evolution. As illustrated in Figs. 2 –3, we first map the included studies across  clinical applications, modality combinations, core models, and external tools (Q1) . We then  examine agent architectures, system capabilities, and multimodal integration strategies, with attention to their clinical roles and design trade - offs (Q2). Finally, we interpret reported evaluation practices not only in terms of evaluation dimensions, but also in light of validation maturity, dataset realism, and generalizability signals, in order to clarify what the current literature does and does not support regarding translational readiness (Q3). Collectively, these analyses provide a n evidence-bounded overview of the field and motivate the more detailed synthesis that follows. Fig. 2 | Distribution of clinical application domains, modality combinations, and agent architectures in the included multimodal AI agent studies.


### ARTICLE IN PRESS


---

<!-- Page 8 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


The Sankey diagram links healthcare application domains (left) to modality combinations (middle) and reported architecture type (right; single-agent vs. multi-agent) across the 37 included studies, with flow widths proportional to the number of studies.

Fig. 3 | Overview of system architectures, technical features, and evaluation practices across the included studies.

(a) Joint distribution of fusion strategies (x -axis) and modality combinations (y -axis), bubble size and color encode the number of studies using each combination (legend: counts 1–7). (b) Training and adaptation strategies stratified by single -agent (blue) and multi -agent (green) systems. (c) Core foundation models used as reasoning engi nes, grouped by source accessibility (closed - source, top; open -source, bottom) and color -coded by model family. (d) Overall distribution of agent architectures (single -agent vs. multi -agent); the side bar indicates that most multi -agent

---

<!-- Page 9 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


systems adopt centr alized coordination. (e) Coverage of agent capabilities (perception, action, memory, planning, and evolution). (f) Coverage of evaluation dimensions, including effectiveness, robustness, efficiency, usability, explainability, fairness, and safety. (g) Temporal trends (2024 vs. 2025) in selected evaluation- and validation-related characteristics. (h) Temporal shift in agent architectures (single-agent vs. multi-agent) between 2024 and 2025.


### Study Selection and Characteristics


Following the PRISMA-ScR guidelines (Fig. 7), our search  spanning January 2022 to June 2025 initially identified 1,418 records. After duplicate removal and screening against the predefined inclusion criteria, 37 studies were included in the final review, all published in 2024 or 2025. The included studies therefore represent a recent and still early evidence base rather than a mature literature. Slightly more than half were published in 2025 (54.1%, N=20),  a temporal concentration that coincides with  the wider availability of powerful general-purpose LLMs and multimodal FMs, which may have facilitated rapid prototyping of multimodal agent systems across clinical tasks. Several broad patterns were apparent in the included evidence base. First, text remained the dominant anchor modality. Most studies (62.2%, N=23) combine d text with one additional modality, and early fusion was the most common integration strategy (48.6%, N=18). Second, multiagent systems were more common than single-agent designs (62.2%, N=23 vs. 37.8%, N=14), and centralized coordination was the predominant collaboration pattern among multi-agent systems (N=22). These patterns are interpreted in greater detail in the following sections, particularly in relation to multimodal integration, architectural trade - offs, and the still-uneven maturity of current evaluation practice. Table 1 | Illustrative examples of multimodal AI agent systems across major healthcare application domains.


### Application



### Domain



### Study



### Reference



### Core



### Models Modalities Reported Outcome



### Clinical



### Decision



### Support



### Colacare


(Wang et al.29) DeepSeek- V2.5 Text, Tabular, Time-series Reported the highest AUPRC and AUROC across mortality & readmission prediction, surpassing the compared EHR-specific and LLM-based baselines.


### EHRAgent


(Shi et al.30) GPT-4 Text, Tabular Reported success rate of 58.97–69.70% and completion rates up to 91.72%, exceeding the strongest reported baselines by 12.41–29.60%.


### Zargarzadeh


et al.31 GPT-4V Text, Image Reported faster suction completion (TAB/T50/T95), shorter tool paths, more consistent performance, and higher human-likeness (p < 0.001).


### Clinical



### Monitoring and



### Health



### Management



### MultiMedRes


(Gu et al.32) GPT-4 Text, Image Reported strong zero-shot performance on MIMIC-DiffVQA, surpassing the reported fully supervised baselines (BLEU-4: 0.418, ROUGE-L: 0.586, CIDEr: 0.843).


### ShennongAgent


(Dou et al.33) Qwen-7B Text, Tabular, Time-series Reported the highest expert-rated performance across six dimensions, with top accuracy (4.50) and safety (4.57), surpassing the compared baseline LLMs.

---

<!-- Page 10 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS



### REMONI


(Ho et al.34) GPT-4V Text, Signal, Time-series, Image, Video Reported multimodal monitoring performance including 98% fall-detection accuracy, 41–51% activity/emotion recognition accuracy, and end-to-end response latency under 20 s (0.2 s for emergency alerts).


### Empathic



### Grounding


(Arjmand et al.35) GPT-3.5 Text, Video,


### Audio


Reported improvements over baseline across empathy and socio-emotional metrics: AELS 4.9 vs. 3.7 (p<0.05), MSCEIT 4.8 vs. 3.6 (p<0.05), WAI-Bond 5.1 vs. 3.6 (p<0.01), GS-Anim 4.8 vs. 3.7 (p=0.022), GS-Like 5.3 vs. 4.1 (p=0.045).


### Clinical



### Documentation



### and Report



### Generation



### INSPIRE


(Gorenshtein et al.36) Gemini 1.5- Pro Text, Tabular,


### Image


Reported the highest AIGERS (0.83) and 92.2% normal/abnormal accuracy, with Finding (82.79%) and Diagnosis (69.86%) accuracy, outperforming the reported baselines (p<0.001).


### Medical



### Education and



### Training



### Medco


(Wei et al.37) GPT-3.5, Claude-3.5-


### Sonnet


Text, Image Reported that multimodal input improved fine-grained ICD- 10 accuracy, with Claude-3.5-Sonnet achieving the highest F1 (38.89%) among the compared agents.


### Clinical Applications


Multimodal AI agents were applied across diverse healthcare contexts, and the included studies were grouped into four domains: clinical decision support (N=17) 4,29–31,38–50, clinical monitoring and health management (N=13) 32–35,51–59, clinical documentation and report generation (N=3)36,60,61, and medical education and training (N=4) 37,62–64. Table 1 provides illustrative examples across these domains, showing the diversity of core models, modality combinations, and reported outcomes. Detailed study-level characteristics for all 37 included studies are provided in Supplementary Tables 4 and 5. Clinical decision support was the most frequently represented  domain and included disease-related prediction and diagnosis 29,40–50, medical QA 30,38,39, and treatment and clinical intervention4,31. Within the included studies, multimodal agents in this domain were mainly positioned as systems for integrating  heterogeneous data sources and external knowledge into more clinically usable outputs . For example, ColaCare 29 simulated a multidisciplinary team to combine longitudinal records with guideline retrieval.  However, most systems in this category were evaluated in bounded decision-support settings rather than as aut onomous decision -makers in high -stakes clinical workflows. Clinical monitoring and health management was the second largest application domain, spanning continuous physiological monitoring 32,34,51, pharmaceutical care 33, lifestyle management52,55,59, and psychological support 35,53,54,56–58. Compared with static diagnostic tools, systems in this category were more often de signed to process longitudinal multimodal streams such as  wearables, video, and speech, and were generally positioned as supportive tools for tracking, engagement, or remote follow -up rather than as stand-alone systems for time-critical intervention. In clinical documentation and report generation 36,60,61, multimodal agents were primarily used to  synthesize heterogeneous inputs into more standardized outputs aligned with clinical concepts and reporting structures. INSPIRE36 exemplifies this pattern by using a multi-agent workflow

---

<!-- Page 11 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


to interpret electrodiagnostic data into verifiable expert-level reports. However, within the current literature, these applications were generally limited to targeted reporting tasks rather than end -to-end clinical documentation workflows. In medical education and training37,62–64, multimodal agents were mainly used to enhance diagnostic reasoning, communication realism,  and simulated interaction. These systems suggest potential value for experiential learning and formative feedback, but the current evidence remains concentrated in simulated environments rather than in high -stakes bedside teaching or formal competency assessment. Across these four domains, the included studies clustered more strongly around bounded support tasks, targeted reporting, longitudinal follow -up, and simulated training than around open-ended autonomous care delivery. Decision-support and monitoring systems were concentrated in non-emergent scenarios such as risk stratification, longitudinal tracking, and remote follow -up; documentation agents mostly assisted with specific reporting tasks; and e ducation and training agents were largely evaluated  in simulated settings. Overall, these patterns suggest that the current evidence base more strongly supports multimodal agents as augmentative systems embedded within  existing workflows than as autonomous systems that fundamentally reshape core clinical decision-making roles. Clinical Significance of Multimodal Agents Across the included studies, multimodal AI agents were reported to offer several potential advantages over single-modality systems, while also introducing important trade-offs and interpretive challenges (Fig. 4). Five recurring themes emerged: enhanced clinical decision-making, improved user interaction and accessibility, interpretability and procedural transparency, increased robustness and fault to lerance, and more realistic clinical simulation. Fig . 4 summarizes these themes  by highlighting both the reported benefits (+) and the associated limitations or risks ( –) for each dimension. First, multimodal agents were often designed to support clinical decision-making by integrating complementary data sources that may capture patient states more comprehensively than unimodal inputs 4,36,40. For example, systems combining linguistic content with paralinguistic audio cues detected subtle markers of neurotoxicity that text-only analyses overlooked51, suggesting that some reported gains may arise from cross-modal alignment rather than simple data aggregatio n. However, within the current evidence base, such advantages were generally demonstrated in bounded task settings rather than in prospective evaluations of downstream clinical decision quality or patient outcomes. Second, multimodal agents may improve user interaction and accessibility by supporting alternative communication pathways that accommodate different user  needs30,34,52,53. This pattern was most  evident in monitoring, counseling, and education applications, where speech, video, or embodied multimodal interaction  was used to  improve

---

<!-- Page 12 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


engagement and communication realism. However, the supporting evidence relied mainly on usability, satisfaction, or short-term interaction metrics rather than sustained workflow or health outcomes. Third, multimodality introduce d a notable interpretability trade -off. Deep fusion across heterogeneous modalities can obscure internal represen tation pathways, making it difficult to trace how specific inputs influence outputs, audit failure modes, or identify potential bias. Several studies partially mitigate d this challenge by generating procedural evidence traces, such as linking structured EH R data to retrieved textual guidelines or exposing intermediate reasoning steps29,36,61. These strategies may improve inspectability at the workflow level, but  they do not fully resolve feature -level interpretability or establish explanation faithfulness across modalities . Fourth, multimodality may contribute to robustness and fault tolerance when one modality is missing, noisy, or unreliable, allowing systems to shift toward other available inputs34,56,60. However, evidence for this advantage remained uneven, because robustness wa s assessed more often than fairness or safety, but still far less consistently than effectiveness, and formal evaluation under clinically realistic failure conditions remained limited. Finally, multimodal agents may enable more realistic simulations of cli nical practice53,62,63. By integrating visual, auditory, and physiological signals, several simulation-oriented systems created richer  training environments tha n static or single - modality vignettes64. Nevertheless, these reported benefits were derived primarily fr om simulated environments and short -term educational evaluations rather than from formal competency assessment or bedside deployment. Taken together, across the five themes identified, the reported benefits were concentrated in task-level accuracy, usability, and short-term educational or interactional outcomes within existing workflows , whereas evidence regarding long-term clinical impact, workflow transformation, subgroup equity, and safety remain ed limited and unevenly assessed. Fig. 4 | Clinical significance of multimodal agent systems.

---

<!-- Page 13 -->


### ARTICLE IN PRESS


The schematic summarizes five recurring themes in the included studies, highlighting reported advantages (+ in blue) and associated challenges or trade-offs (– in gray). Multimodal Clinical Data Integration in Agents Across the included studies, text functioned as the primary anchor modality in multimodal agent systems, reflecting the central role of LLMs and related FMs as reasoning or orchestration engines. Most studies used two-modality co mbinations (N=23, 62.2%), most often pairing text with images or audio, whereas a smaller subset combined text with tabular data, time -series signals, or genomic information . Three-modality systems (N=12, 32.4%) typically extended these pairings with addit ional structured inputs, and only two studies (5.4%) incorporated more than three modalities. Taken together, these patterns suggest a practical preference for multimodal configurations that remain implementable within text-centered FM workflows, while indicating that richer multimodal integration remains relatively uncommon. We categorized fusion strategies into four  broad types (Fig. 1): early fusion at the input level, intermediate fusion at the feature -representation level, late fusion at the decision level, and hybrid fusion across multiple stages. As shown in Fig. 3a and Supplementary Figure 1, early fusion was the most common strategy (N=18, 48.6%). In many of these systems, non-text modalities such as radiology images, audio, or tabular records were first converted into textual descriptions or higher -level symbolic summaries  and then concatenated with clinical text for downstream reasoning by a FM. For example, Wei et al.37 converted visual information from radiological images and report photos into textual descriptions, thereby unifying multimodal inputs within a text -based reasoning pipeline.


### ARTICLE IN PRESS


---

<!-- Page 14 -->


### ARTICLE IN PRESS


This design is technically convenient because it aligns with the strength s and to oling ecosystem of LLMs, but it  may also reduce direct access to fine -grained spatial, signal, or temporal structure, such as lesion morphology in images or waveform dynamics in physiological signals, that downstream clinical reasoning may depend on . Intermediate fusion (N=8, 21.6%) integrate d modality-specific features at the representation stage . Late fusion (N=7, 18.9%) aggregated outputs from modality-specific experts at the decision stage and was conceptually well suited to multi-agent architectures, where visual, language, and knowledge -retrieval agents contribute complementary views before coordinated synthesis. Hybrid fusion (N=4, 10.8%) combined multiple strategies across stages. Collectively, late and hybrid fusion were more compatible with preserv ing modality-specific intermediate outputs, but they also required more complex orchestration than text-centered early fusion. Overall, these patterns confirm a  predominantly text-centric design across current multimodal agents . Fig. 5 situates these design patterns  within a broader taxonomy linking agent architectures (Tier 1), fusion strategies (Tier 2), and agent capabilities (Tier 3). In this framework, multi-agent systems were more often associated with late or hybrid fusion strategies that leverage the specialized reasoning of distinct sub-agents. Fig. 5 | Taxonomy of multimodal AI agent systems in healthcare.

The framework illustrates conceptual relationships among Agent Architectures (Tier 1), Fusion Strategies (Tier 2), and Agent Capabilitie s (Tier 3), based on patterns observed in the included studies. Solid lines represent typical design associations, whereas dashed lines represent secondary or less common pathways.


### ARTICLE IN PRESS


---

<!-- Page 15 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


Architecture and Components of Multimodal Agents In this subsection, we characterize four aspects of system design in the included multimodal agent studies: core foundation models, the choice of single - versus multi - agent architectures, tool utilization, and strategies for adapting general -purpose models to clinical tasks. As summarized in Fig. 3 c, the core reasoning or orchestration engines of current systems were dominated by closed-source FMs. The GPT-4 family accounted for most deployments, with GPT -3.5 variants and a small number of other commercial models (e.g., Claude, Gemini) used less frequently, whereas open-source and domainspecialized models such as DeepSeek, LLaVA -Med, or ChexAgent appear ed in only a minority of studies 29,39,61. Within the included evidence base, t his pattern suggests a practical trade-off: closed -source models currently offer strong general -purpose and multimodal reasoning capabilities, which may reduce development overhead for early - stage systems. At the same time, their opacity and hosted deployment models can complicate reproducibility, data governance, and formal validation because model updates, training data, and internal behavior are not fully inspectable. For safety-critical healthcare applications , these characteristics may limit auditability and complicate pathways toward clinically credible deployment. By contrast, open-source and medically oriented backbones were less common but may offer advantages in transparency, local deployment, and targeted fine-tuning. Multi-agent architectures were more frequent than single -agent designs (23 vs. 14 studies). Among multi -agent systems, centralized collaboration predominated: a coordinator agent plan ned tasks, dispatche d subtasks to specialized agents, and integrated their outputs.  Only one study 42 explored a hybrid scheme combin ing centralized oversight with peer-to-peer communication between agents. This distribution suggests that current systems tend to mirror hierarchical clinical team structures, prioritizing oversight and controllability over full y decentralized autonomy. Rather than primarily reflecting technical limitations of current orchestration frameworks, this pattern appears to be a deliberate design choice: centralized coordination aligns naturally with the hierarchical accountability stru ctures of clinical teams, where a single locus of oversight supports traceability and clear responsibility allocation.  However, architectural complexity also introduces practical trade-offs in latency, token consumption, and operational cost. These burdens may help explain why single-agent architectures (37.8%) remain common, particularly in setting s where simplicity, responsiveness, or implementation efficiency were prioritized. Tool use was a key mechanism by which agents extend beyond the generic capabi lities of their backbone models. Most systems (N=3 3, 8 9.2%) integrate d external tools,

---

<!-- Page 16 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


whereas only a few operate d without tool calls. These tools mainly supported retrieval and knowledge  augmentation over clinical resources 29,36,52, consultation of  domainspecific expert models 29,32,45, and modality-specific processing 39,41,51,64. Within the included studies, tool integration was often used to improve grounding, expand access to external knowledge, or process non -text modalities more effectively , althou gh it  also introduces deployment challenges related to stability, latency, and transparency . In particular, when tool interfaces change over time or tool-invocation policies are difficult to inspect, the overall system may become harder to monitor, validate, or audit in clinical settings. Finally, the included studies revealed three main strategies for adapting FMs to multimodal clinical tasks (Fig. 3b and Table 2). Most systems (N=24, 64.9%) directly employed existing FMs without parameter updates, sometimes combined with non - parametric adaptation  such as in -context learning 37,62, few -shot prompting 30, or online adaptation57. In 12 studies, additional auxiliary models were  trained as specialized tools for domain-specific data types or subtasks , such as  EHR encoders29, detectors32,34, or classifiers40. Only one study39 reported parameter fine-tuning of a FM via visual instruction tuning to implement a multimodal clinical agent that both select ed tools and aggregated their outputs. Taken together, these patterns suggest that current multimodal agents in healthcare rely primarily on frozen commercial models plus lightweight adaptation or auxiliary tools, with relatively few systems investing in deeper task -specific fine-tuning. This design pattern  is consistent with the explora tory maturity of the current evidence base and suggests that many published systems remain closer to rapid prototyping or workflow experimentation than to highly optimized, clinically validated deployment models.


### Multimodal Agent Capabilities


Compared with conventional LLM -based systems, multimodal AI agents in the included studies emphasized a broader set of functional capabilities. Tier 3 of the taxonomy in Fig. 5 organizes these into a hierarchy ranging from fundamental interaction to more advanced forms of autonomy. As shown in Fig. 3e, all 37 included studies exhibited baseline perception and action capabilities. In this review, these represent the minimum operational layer of multimodal  agents: the ability to process heterogeneous inputs (perception) and to execute subsequent agentic actions such as reasoning, tool invocation, or interactions with users or other agents (action) . Moving beyond this baseline, stateful capabilities enabled agents to retain or retrieve context over time. Explicit memory mechanisms were incorporated in 19 studies (51.4%), most  commonly through retrieval-based designs such as RAG or external case, guideline, or record stores.

---

<!-- Page 17 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


Within the included studies, t his predominance of retrieval -based memory highlights a preference for grounding agent  behavior in externally verifiable information rather than relying primarily on latent parametric memory. This design may improve traceability and factual grounding, but it also indicates that long -horizon internal state modeling remains limited in current systems. Advanced capabilities, specifically planning and evolution,  were less common. Planning was present in 11 studies (29.7%) and was mainly used to decompose immediate tasks, organize tool use , or structure interactions . Across the included studies, planning behaviors fell into three broad patterns: (1) Task and Action Planning (e.g., MMedAgent39) for refining tool sequences; (2) Conversational Planning (e.g., GPTCoach59) for managing dialogue flow; and (3) Collaborative Structure Planning (e.g., MDAgents 42) for assigning subtasks. In all cases, planning was generally implemented at the level of short-horizon sequencing rather than long-range optimization. Finally, evolution was the least common capability, appearing in only 4 studies (10.8%). EHRAgent30 learned from execution errors, and HEALTHGURU55 adapted via contextual bandits. However, such adaptive behavior was typically constrained to narrow task-level optimization rather than  the broad autonomous learning that would be required to adapt across complex, longitudinal care pathways. This distribution suggests that the current evidence base has moved beyond static prediction or generation by incorporating engineered memory and limited planning, but self-improvement, continually evolving behavior remains uncommon. This pattern is consistent with  an early -stage literature in which safety , validation, and controllability concerns continue to temper the use of stronger forms of autonomy  in clinical environments. Table 2 | Summary of representative evaluation metrics Dimension Metric Category Representative Metrics (Selected Ref.)


### Effectiveness


Diagnosis Accuracy Accuracy, F1-score, Precision, Recall37–39,41,44,50 Discrimination AUROC, AUPRC29,43; Sensitivity, Specificity36,40,47 Generation Quality BLEU, METEOR, ROUGE, CIDEr32 Expert/Tool Assessment Blinded clinician ratings29,33,36,46; Tool selection accuracy39


### Efficiency


Speed & Cost Latency, API usage/cost29,30,34,42,46,51,54,63 Task Completion Success/Completion rates30,49; Steps/Iterations4,39,49


### Usability


Standardized Scales System Usability Scale54,60; SASSI59,64; NASA-TLX45,54,60 Qualitative Interviews, Thematic Analysis29,55,59 Robustness Stability Assessment Performance stability scores (under noise/uncertainty)4,29,30,38,40–42,60 Explainability Transparency LLM-generated evaluation scores39; Expert interpretability ratings29,40,41,43,45,47,61 Fairness Demographic Parity Subgroup performance disparities (across age, gender)32 Safety Clinical Safety Output safety verification33

---

<!-- Page 18 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS



### Performance Evaluation


The included studies employed automatic metrics (48.6%, N=18), manual evaluation (21.6%, N=8, primarily expert ratings and user questionnaires), or a combination of both (24.3%, N=9) to assess performance; the remaining two studies57,62 did not report formal evaluation. Table 2 summarize s representative evaluation metrics , and study -level details are provided in Supplementary Table 4. Taken together, this distribution indicates that the current evidence base is dominated by technical and task -level evaluation, with fewer studies incorporating broader human-centered or deployment-relevant assessment. Grouped by evaluation dimensions, effectiveness (N=33) , defined as quantitative performance in clinical tasks,  was the most extensively assessed, primarily using standard diagnostic metrics such as accuracy, F1 score, and AUROC, as well as NLP generation metrics such as BLEU and ROUGE. Efficiency (N=18), representing resource utilization and technical feasibility,  was examined via completion rates, step counts, latency, or API usage. These patterns indicate that most current evaluations are oriented toward task-level correctness and technical feasibility under controlled conditions, rather than toward broader clinical impact or deployment readiness. Usability (N=15), capturing the quality of human–agent interaction, was typically assessed using instruments such as the System Usability Scale (SUS), SASSI, and NASA -TLX, often complemented by interviews or thematic analyses . Robustness (N=1 4), defined as system stability under uncertainty or noise,  was evaluated by testing whether systems maintained stable performance under uncertainty, errors, distribution shifts, or adversarial inputs. These evaluations show an emerging interest in human–computer interaction and reliability, but they remain less common than accuracy -focused assessments.  Explainability (N= 8), denoting the transparency of the decision -making process, was operationalized through three main mechanisms . First, textual reasoning and self-explanation a pproaches leveraged LLMs to produce natural language justifications for decisions, ranging from direct rationale generation to step -by-step Chain-of-Thought (CoT) reasoning, typically without external citation 41,43,45,47. Second, visualization and intrinsic concept grounding methods used visual attention maps, concept bottlenecks, or counterfactual scenarios to highlight relevant data features or clinical concepts driving the decision 45,61. Third, retrieval-based evidence and external grounding approaches linked outputs to retrieved clinical guidelines or textbooks, providing explicit, verifiable evidence sources 29,39,40. In practice, these mechanisms were mainly evaluated using qualitative case studies, expert ratings, and LLM -as-a-judge scores, and there is currently no widely accepted quantitative standard for measuring explanation quality in multimodal agents. As a result, current explainability evidence more often supports workflow -level inspectability or plausibility than strong conclusions about explanation faithfulness across modalities. By contrast, ethical and safety evaluation remained markedly underexplored. Fairness (N=1), defined as the assessment of performance disparities across demographic subgroups, was assessed in only one study by comparing performance across age and gender32.

---

<!-- Page 19 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


Safety (N=1), defined as the verification of output adherence to clinical protocols or harmprevention standards, was explicitly evaluated in only one study on pharmaceutical care that conducted output safety verification33. This imbalance is important for interpretation: strong performance on effectiveness, efficiency, or even robustness does not by itself establish that a multimodal agent system is safe, equitable, or clinically ready for deployment. Taken together, current evaluation practice in multimodal AI agents remains weighted toward technical feasibility and bounded task performance, with more limited assessment of human factors, subgroup equity, safety, and durable workflow consequences. In particular, prospective, outcome-based clinical validation remained scarce: most studies relied on retrospective or simulated datasets that may not capture the dynamic complexity of real-world physician-agent interaction, leaving the downstream clinical impact of these systems largely unestablished.  These patterns underscore the need for more comprehensive and clinically grounded assessment frameworks that distinguish promising prototype performance from evidence sufficient to support broader translational claims. Heterogeneity in Validation Maturity and Data Sources Our analysis revealed substantial heterogeneity in both the developmental maturity of multimodal agent systems and the evidentiary strength of their evaluation (Supplementary Table 4). We examined this variation across three key dimensions: validation maturity, clinical relevance of data provenance, and study setting.  These dimensions provide a more interpretable view of how far the included studies progressed from conceptual design toward clinica lly grounded evaluation. We observed a broad spectrum of readiness among the included studies. A small subset of studies (N=3, 8.1%) remained at the prototype design stage, focusing mainly on architectural feasibility with no standardized quantitative evaluation. The majority conducted technical evaluations (N=19, 51.4%) using automated metrics, while a substantial proportion (N=15, 40.5%) progressed to expert assessment or user studies, incorporating human -in-the-loop validation to assess clinical util ity and safety. However, these studies should not be interpreted as equivalent to prospective clinical validation, as most still remained outside real-world deployment settings.  With respect to data provenance, 16 studies (43.2%) used real -world clinical d ata, whereas 21 (56.8%) relied on simulated or non -clinical datasets. This distribution indicates that although a meaningful subset of current systems is grounded in clinically relevant data , the literature still heavily depends on proxy environments, which may limit the transferability of reported gains to actual patient care. Study settings were also predominantly narrow in scope:  only 10 studies (27%) achieved multi-center validation across geographically diverse  settings, whereas the remainder

---

<!-- Page 20 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


were evaluated in single -center or otherwise limited contexts. This concentration constrains conclusions about institutional robustness and cross-site generalizability. Taken together, these patterns suggest that the current evidence base is weighted toward early technical or pre -clinical evaluation, with relatively few systems tested across heterogeneous real -world settings . As a result, the included literature more strongly supports conclusions about feasibility, bounded task performance, and early workflow experimentation than about broad generalizability or clinically mature deployment. Temporal Trends of Multimodal Agent Systems Although our systematic search spanned January 2022 to June 2025, no studies meeting the inclusion criteria were identified prior to 2024. The included evidence base was therefore concentrated entirely in 2024 and 2025  (N=37), consistent with the recent emergence of multimodal FMs and agentic development frameworks in healthcare . As shown in Fig. 3h, there was an apparent shift toward collaborative architectures. In 2024, single-agent systems were comparable in number to multi -agent systems ( 9 vs. 8), whereas in 2025 multi -agent frameworks became dominant ( 5 vs. 1 5), suggesting growing interest in decomposing complex clinical tas ks into specialized roles. However, given the short time window and the still-limited number of studies, this pattern should be interpreted as an emerging design tendency rather than a stable long -term trajectory. Regarding evaluation (Fig. 3g), effectiven ess remain ed the primary metric, but we observed an increasing emphasis on human -centric evaluation: studies incorporating expert evaluation doubled from 2024 to 2025 (5 to 10), and usability testing increased by roughly 50%. These changes suggest increasi ng attention to human -centered assessment beyond automated task metrics alone. By contrast, evaluations of safety and fairness remained rare across both years, indicating that methodological innovation is progressing faster than systematic assessment of do wnstream risks . Taken together, these temporal patterns suggest that current progress in multimodal agent systems has been driven more by rapid technical exploration and architectural experimentation than by equally mature development of clinically grounded evaluation practices. Cross-cutting Synthesis and Translational Mapping Building on the patterns described above, we synthesized a compact evidence map linking design choices to translationally relevant properties. First, f usion strategy was closely related to explainability and evidence traceability. Text -centric early fusion limit s feature-level attribution, whereas late and hybrid fusion better preserve modality-specific outputs that support clearer evidence separation and downstream review. In workflow terms, this suggests a context -dependent choice rather than a single optimal strategy: text-centric early fusion may be acceptable where implementation simplicity and low latency matter most, whereas late or hybrid fusion is better suited to high -stakes or

---

<!-- Page 21 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


auditable decision settings in which preserving modality -specific evidence and tracing each modality's contribution are clinically important.  In workflows with incomplete or corrupted inputs, late and hybrid fusion may also offer a practical advanta ge, since modality-specific experts or agents can sometimes continue operating on the remaining inputs, whereas text -centric early -fusion pipelines may be more vulnerable when the modality-to-text conversion or concatenated input stream is disrupted.  Second, t ool orchestration was closely linked to auditability. Most included studies integrated external tools (N=33, 89.2%), which can generate execution traces (e.g., retrieval outputs and toolcall logs) and enable retrospective inspection . However, this benefit depends on stable tool interfaces and transparent, inspectable tool -invocation policies (e.g., to mitigate tool/version drift); otherwise, tool/version drift and opaque orchestration can themselves become barriers to monitoring and validation. Third,  architecture choice was linked to a safety–complexity trade-off. Multi-agent systems were more prevalent than single -agent designs (23 vs. 14), structuring tasks into specialized roles, but increased coordination complexity and longer execution paths expan d potential failure modes and increase latency and cost. In the current evidence base, these architectural benefits therefore need to be interpreted together with the limited breadth of downstream evaluation. Taken together, these cross -cutting relationshi ps highlight a maturity gap: while multimodal agent designs increasingly adopt richer modality combinations, evaluation breadth remains uneven, with safety and fairness rarely assessed. To make this gap more interpretable, Table 3 summarizes the included studies by validation maturity , modality complexity, architecture type, evaluation breadth, and dataset realism/generalizability signals. Consistent with the lightweight appraisal framework described in the Methods, this table is intended to contextualize evidentiary standing rather than to serve as a formal risk-of-bias assessment. In particular, it helps avoid implicitly treating prototype demonstrations, technical evaluations, and more clinically grounded studies as equivalent forms of evidence. Study-level details are provided in Supplementary Tables 4 and 5. Table 3 | Compact evidence map linking validation maturity to modality complexity, architecture type, evaluation breadth, and dataset realism & generalizability signals.


### Validation



### Maturity



### Modality


Complexity Architecture Type Evaluation Breadth Dataset Realism &


### Generalizability Signals



### Prototype design


(N=3) 2 modalities: 1 3 modalities: 1 >3 modalities: 1 Single-agent: 1 Multi-agent: 2 Effectiveness: 1; Efficiency: 1; Robustness: 1 Real-world: 0 Simulated/non-clinical: 3 Multi-center: 0


### Technical


evaluation (N=19) 2 modalities: 13 3 modalities: 5 >3 modalities: 1 Single-agent: 6 Multi-agent: 13 Effectiveness: 19; Efficiency: 9; Usability: 1; Robustness: 11; Explainability: 6 Real-world: 12 Simulated/non-clinical: 7 Multi-center: 8


### Expert



### assessment


(N=15) 2 modalities: 9 3 modalities: 6 >3 modalities: 0 Single-agent: 7 Multi-agent: 8 Effectiveness: 13; Efficiency: 8; Usability: 14; Robustness: 2; Explainability: 2; Fairness: 1; Safety: 1 Real-world: 4 Simulated/non-clinical: 11 Multi-center: 2 Note: Study-level details are Supplementary Tables 4 and 5. A study may contribute to multiple evaluation dimensions. No included studies reached the Clinical Pilot stage.

---

<!-- Page 22 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS



### Discussion


This scoping review synthesized 37 studies on multimodal AI agent systems in healthcare, using the agent concepts defined in Box 1  and the inclusion criteria specified in the Methods. In the  discussion below, we interpret the main technical patterns identified in the included evidence base , examine their implications for safety, regulation, and sociotechnical deployment, and outline limitations and priorities for future work. Beyond describing what the included studies report, the following discussion asks what these patterns permit us to conclude about clinical readiness, and where the current evidence base falls short of supporting stronger translational claims. Across the included studies, the predominance of centralized multi-agent architectures and text-centric fusion strategies appeared to reflect a recurring practical trade -off between complexity and control, and between implementability and modality -specific fidelity . Centralized multi - agent designs concentrate coordination and oversight within a single orchestrating component, which is consistent with current priorities around controllability, traceability, and role specialization in high-risk clinical settings. At the same time, these architectures may also increase latency, coordination burden, and dependence on stable orchestration logic, highlighting that greater architectural sophistication does not necessarily translate into greater deployment readiness.  In particul ar, the accompanying latency and computational cost may render such systems impractical in time-critical settings such as emergency care, or in resource -constrained hospitals where compute, infrastructure, or budget for hosted models is limited65. Whether single- or multi-agent designs are more clinically useful cannot be resolved from the current evidence base, because the included studies rarely compared the two architectures head-to-head and were evaluated predominantly on effectiveness rather than on deployment-relevant outcomes. The more defensible reading is that the two suit different conditions: single-agent designs may be preferable where simplicity, low latency, and ease of validation are paramount, such as well -scoped or time -sensitive tasks, whereas multi-agent designs may add value where a task genuinely decomposes into specialized sub -roles that benefit from coordinated reasoning, provided the added coordination cost a nd failure surface are justified. Establishing which architecture is superior for a given clinical use will require direct, task -matched comparisons that the current literature does not yet provide. A similar trade -off is evident in multimodal data integration, where the prevailing text - centric early fusion lowers implementation barriers but constrains preservation of modality-specific structure, with consequences for interpretability, robustness, and downstream clinical review36,51.

---

<!-- Page 23 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


Within the included studies, explicit mechanisms for memory 61,62, pl anning4,34, and evolution52,57 were much less common than baseline perception and action. Most agents relied on retrieval-augmented or case-based memory to ground decisions in guidelines , retrieved knowledge, or historical records, whereas systems capable of tracking longer patient trajectories or reason ing across multiple encounters remained rare. When planning was implemented, it usually focuse d on short-horizon decisions, such as tool sequencing or structuring  a single interaction, rather than optimizing longitudinal care pathways. Overall, this distribution suggests that the current evidence base reflects a cautious design stance in which controllability and predictable behavior are prioritized over more open-ended autonomy. At the same time, the limited use of memory, planning, and evolution restricts the ability of current systems to support longitudinal care, and to adapt robustly to changing workflows. Finally, most systems extended their core models with external tools, which were central to how multimodal agents accessed domain-specific knowledge , processed non -text modalities, and interacted with clinical environments. However, complex tool chains also introduce potential deployment risks. API changes, rate limits, or service outages can destabilize long-term deployment30, and latency and token consumption increase with each additional tool call. In addition, when tool-invocation policies are opaque, clinicians may also find it difficult to determine which components contributed to a given recommendation36,47. These patterns suggest that clinically credible deployment will require more principled tool -orchestration strategies and monitoring mechanisms that balance flexibility with stability while making tool usage transparent for end users. A key barrier to clinical translation  in the current evidence base  is the tension between the capabilities of closed-source FMs and the requirements of regulatory, validation, and safety frameworks. In the included studies, the GPT-4 family and other proprietary models were used most often as core backbones, likely because they currently offer strong general-purpose and multimodal reasoning performance. However, their opacity and update practices are difficult to reconcile with existing pathways for Software as a Medical Device (SaMD), which usually assume locked, version -controlled algorithms with transparent change histories. When model weights, training data, and update schedules are inaccessible or may change wit hout notice, reproducible validation  becomes more difficult, failure analysis is harder to conduct, and confidence in performance stability over time is reduced . These constraints are likely to persist even as dedicated regulatory frameworks for adaptive a nd agentic AI mature, because both established device - approval pathways and emerging change -control mechanisms ultimately presuppose a degree of version traceability and auditability that closed, externally hosted FMs do not currently guarantee. In contrast, open -source and domain-specific medical FMs 42 may offer advantages in transparency, local deployment, and targeted fine -tuning, but they appeared less frequently in the included studies and have so far been less prominent in

---

<!-- Page 24 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


systems requiring broader multimodal reasoning . These patterns suggest that current model choices often favor near -term capability a nd development convenience, while leaving unresolved questions about auditability, version control, and certifiable deployment. In practice, clinically credible deployment will likely require version -locked evaluation, auditable tool -call logging, predefin ed human override pathways, and post - update performance monitoring rather than one-time benchmark validation alone. Explainability efforts in multimodal agents remain fragmented and weakly standardized. As detailed in the Results, current approaches in the included studies fall into three broad categories: textual reasoning and self -explanation, visualization and intrinsic concept grounding, retrieval -based evidence and external grounding.  Despite this variety, explanation quality was rarely evaluated using standardized or widely accepted measures of faithfulness or clinical utility. Instead, m ost studies rel ied on small expert samples, qualitative case studies, or LLM-as-a-judge scores , making it difficult to determine whether an explanation reflects t he underlying decision process or simply offers a plausible narrative. These gaps highlight the need for explainability benchmarks that go beyond user satisfaction to assess consistency, counterfactual robustness, and alignment with established clinical evidence. Beyond technical performance and regulation, multimodal agents raise broader sociotechnical questions about trust, accountability, and the organization of clinical work. Across the included studies, evaluation remained heavily skewed toward effecti veness metrics, with far fewer studies examining fairness, usability, or safety. Only one study analyzed performance across demographic subgroups, and one explicitly evaluate d safety in a pharmaceutical care setting. This gap is compounded by two sources o f bias that the current evidence base leaves largely unexamined. First, the predominant reliance on closed-source FMs makes it difficult to audit potential demographic bias, because their training data and internal representations are not inspectable, so s ystematic disparities cannot be readily detected or attributed. Second, the frequent use of single-center or nonrepresentative datasets means that reported performance may not transfer to under - represented populations, and demographic imbalance in these d atasets can remain hidden when subgroup performance is not reported. Addressing fairness in multimodal agents therefore requires not only more frequent subgroup evaluation but also greater transparency in model provenance and dataset composition. Privacy concerns are further amplified when closed -source FMs are accessed through hosted APIs, because protected health information may be transmitted to external vendors under opaque logging, retention, and data -use policies; responsible deployment therefore req uires explicit data -use agreements, audit logs, and data -residency safeguards before such systems can be integrated into clinical workflows. In high-stakes healthcare environments, maintaining a human-in-the-loop is not merely a practical design choice; it is also central to preserving oversight, contestability, and clear allocation of responsibility. When

---

<!-- Page 25 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


multimodal agents are introduced into clinical workflows without clear evidence of reliability under distribution shifts, rare events, or adversarial scenarios, clinicians may be asked to trust recommendations that have not been evaluated in the ways most relevant to real-world use. This trust relationship is further complicated when agents dynamically call third-party APIs, retrieval systems, or locally hosted models, because failures or hallucinated tool calls can propagate through the workflow in ways that are difficult for clinicians to diagnose. These risks are amplified when tool-invocation logic is opaque or when intermediate outputs are not visible  to end users. To foster sustainable adoption, future work should therefore move beyond “performance-only” reporting toward sociotechnical evaluation frameworks that examine how agents affect workflow efficiency, cognitive load, team communication, and perceived autonomy; how explanation interfaces support or hinder understanding; and how responsibility is shared between agents, clinicians, and institutions.  Humancentered design will also be critical, particularly for patient -facing agents and training simulators, where reasoning traces, tool -use transparency, feedback and correction mechanisms, and culturally sensitive, empathetic interaction may influence trust and longterm engagement as much as raw performance. Taken together, the included evidence more strongly supports multimodal AI agents as augmentative collaborators that extend clinicians’ perceptual and reasoning capacities within existing workflows than as autonomous clinical decision -makers. Across the included studies, these systems were predominantly text-centric, relied largely on closedsource FMs, and were evaluated mainly for task -level accuracy under controlled conditions. Memory, planning, and evolution capabilities were only selectively implemented, and comprehensive evaluation of fairness and safety remained rare. Given the early and heterogeneous nature of the current evidence base, the implications of this review are best understood as a research agenda rather than as a prediction of imminent clinical transformation. Aligning with the limitations and opportunities summarized in Fig. 6, we highlight five priorities for future work. First, data and generalizability should be strengthened through large-scale, multi -center, and demographically  diverse multimodal datasets . Privacy - preserving federated learning is a particularly promising route here, as it can enable model development across multiple institutions without centralizing sensitive patient data, directly addressing the single -center v alidation constraints identified in the current evidence base66. Second, technical performance and adaptability should move beyond text-centric pipelines by advancing native multimodal medical FMs and hybrid fusion strategies that better preserve modality-specific information while still supporting LLMbased reasoning; evaluation should also expand beyond diagnostic perfo rmance alone to include standardized benchmarks for agentic behaviors, such as tool -selection accuracy, hallucination rates, and robustness under missing or corrupted modalities.

---

<!-- Page 26 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


Third, efficiency and scalability will require  lightweight multimodal archite ctures, more efficient fusion strategies,  and cost -aware deployment approaches, particularly for resource-constrained and real-world settings. Fourth, clinical validation and regulatory readiness should be advanced through mu lti-center prospective evaluation of clinical impact, workflow efficiency, and resource utilization, together with frameworks that can better accommodate agentic systems, including issues of version control, post -update monitoring, and model governance . Fifth, human –AI interaction and t rust should be advanced through human-centered interface design, including transparent reasoning and tool-usage displays, clinician feedback  and override mechanisms , and support for empathetic, culturally sensitive communication in patient -facing applicati ons. Taken together, these priorities suggest that progress in multimodal AI agents will depend not only on improved model capability, but also on stronger evidence, more sustainable deployment strategies, and clearer sociotechnical integration into clinical care and education. Fig. 6 | Summary of current limitations, future directions, and key messages for multimodal AI agents in healthcare.

---

<!-- Page 27 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


The figure summarizes five themes and links current limitations to corresponding future directions, with key messages highlighted at the bottom. Icons sourced from Flaticon.com (full attributions in Supplementary Note 1). This review has several limitations. First, the underlying evidence base remains early and heterogeneous. Most included systems were prototypes or technical evaluations tested on retrospective or simulated data, often from single center s, whereas multi-center, prospective, outcome-based studies remained uncommon. Fairness, safety, and long - term impact were rarely assessed, and usability or interp retability were often evaluated only in small convenience samples of clinicians or trainees. Our synthesis should therefore be interpreted as an evidence-bounded synthesis of current literature rather than as graded evidence of clinical effectiveness  or deployment readiness. Accordingly, the conclusions are best understood as evidence -stratified, with strongest confidence reserved for patterns recurring in studies with higher validation maturity, clinically realistic data, and broader evaluation breadth. Second, the review process itself has constraints. We limited inclusion to English -language, peer-reviewed articles, so work published in other languages or in the grey literature, including preprints and industry reports, may have been missed. In line with scoping review methodology, we did not perform a formal risk-of-bias or quality appraisal, because our goal was to characterize the breadth, design patterns, and heterogeneity of multimodal agent systems rather than to aggregate effect sizes. Instead, we provide lightweight evidentiary appraisal (validation maturity, dataset realism/provenance, generalizability signals,  and evaluation breadth ) to contextualize variation in study rigor and the strength of translational claims. Finally, the field is evolving rapidly, so some systems may have advanced since publication, and newer architectures, models, or evaluation practices  may not yet be captured in this review.  For this reason, the present synthesis should be read as a structured assessment of a fast-moving and still immature evidence base, rather than as a definitive statement about the long-term trajectory of multimodal AI agents in healthcare.


### Methods


Fig. 7 | PRISMA-ScR flow diagram of the study selection process.

---

<!-- Page 28 -->


### ARTICLE IN PRESS


The flow chart reports records identified, duplicates removed, records screened, full -text articles assessed for eligibility, studies included, and the main reasons for exclusion across stages.


### Data Source and Article Selection


This scoping review was conducted in accordance with the Preferred Reporting Items for Systematic Reviews and Meta-Analyses extension for Scoping Reviews (PRISMA -ScR) guidelines (Fig. 7) to examine multimodal agent systems in healthcare. Although a formal protocol was not publicly registered, the study methodology, including the search queries, eligibility criteria,  and data charting framework,  was pre -specified internally prior to screening, and no major deviations occurred during the review. A systematic search was performed across seven electronic databases : Scopus, Web of Science, Embase, PubMed, IEEE Xplore, ACM Digital Library, and CINAHL. These databases were selected to ensure coverage across both biomedicine (PubMed, Embase, CINAHL) and computer science (IEEE Xplore, ACM Digital Library), reflecting the interdisciplinary nature of multimodal agent development. The search period was restricted to January 2022 through June 2025 to capture the recent surge in Large Language Model (LLM) and Vision-Language Model (VLM) capabilities that underpin modern agentic systems . The search strategy combined terms related to multimodal agents, LLMs, and healthcare applications. Specifically, search terms related to multimodal agents were "agent*", "multiagent*", "multimodal agent*", "multi -modal agent*"; search terms related to LLMs were "llm*", "large language model*", "generative model*", "foundation* model*", "vision language model*", "vision -language model*"; and search terms related to healthcare


### ARTICLE IN PRESS


---

<!-- Page 29 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


involved "health", "healthcare", "medicine", "medical", "clinical", "biomedical", "hospital". Detailed search queries and Boolean operators (AND/OR) for each database are provided in the Supplementary Table 1. Study selection followed a two -stage screening p rocess. To ensure inter -reviewer reliability and reduce subjective drift, a pilot calibration was first conducted on 50 random records to refine the inclusion criteria. Following this calibration, titles and abstracts were independently screened by two reviewers, achieving an initial inter -reviewer agreement of 94. 3%. Disagreements were resolved by consensus, with only 1.5% of records requiring adjudication by a third reviewer.  Full-text articles were subsequently assessed independently, with disagreemen ts resolved through discussion or, if necessary, adjudication. Studies were included if they met all of the following criteria: (1) empirical investigations of multimodal AI systems applied to healthcare -related tasks ; (2) incorporation of at least two dat a modalities (e.g., imaging, text, audio, physiological signals, or genomic data); (3) use of an LLM, VLM, or related FM as a central reasoning or orchestration component; and (4) implementation of agentic architectures capable of autonomous planning, tool usage, or dynamic interaction with tools, users, or other agents (see Box 1 for operational definitions). This operational framework was used to distinguish multimodal AI agents from conventional multimodal prediction or generation systems, with borderline cases resolved by requiring at least one meaningful agentic mechanism beyond fixed linear prompting or model/tool sequencing alone. By contrast, studies were excluded if they: (1) involved only single-modality systems; (2) relied on static LLM-based pipelines without explicit agentic behavior, such as fixed linear input -output processing without planning, memory, adaptive tool orchestration, or mult i-agent collaboration; (3) were irrelevant to clinical applications; or (4) were grey literature or preprints (e.g., arXiv, bioRxiv, medRxiv), non-English publications, reviews, editorials, or abstracts without full text. Preprints and grey literature were excluded from the synthesized evidence base to ensure that all included studies had undergone peer revi ew; where such sources were cited, they were used only for contextual background and were not part of the charted dataset.


### Data Extraction and Analysis


Data from the included studies were systematically charted using a predefined extraction template (Supplementary Table 2). Prior to full extraction, the template was pilot -tested on a random subset of 5 studies to clarify variable definitions and ensure consistent interpretation among reviewers. Data extraction was then performed independently  by two reviewers assigned to each study. Discrepancies were resolved through discussion until consensus was reached, with a third reviewer consulted for final adjudication when necessary. Extracted items included: (1) basic study information, such as title, publication type, published year, and clinical task; (2) data characteristics, including data modalities, data provenance (real -world clinical vs. simulated/non -clinical), study setting (single -

---

<!-- Page 30 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


center vs. multi -center), and data accessibility (public vs . private);  (3) technical characteristics of the agent system (e.g., backbone model, agent architecture, tool usage, and agent capabilities); and (4) evaluation information (evaluation strategy , validation rigor, specific metrics, and evaluation dimensions). In this review, we distinguish signals (e.g., ECG, EEG, EMG), time -series data (e.g., vital signs, wearable data), and audio (e.g., heart and lung sounds, speech) as separate categories  because they differ in acquisition sources, feature repre sentations, and clinical applications. We also charted whether evaluation extended beyond effectiveness to dimensions such as efficiency, robustness, explainability, fairness, safety, and usability, because uneven coverage across these dimensions was treated as relevant to evidentiary maturity and translational interpretation. When charting explainability, we recorded whether it was reported as an evaluation dimension rather than attempting to score the faithfulness of the explanations themselves, because the field currently lacks a widely accepted quantitative standard for measuring whether a multimodal reasoning trace reflects the system ’s actual decision process rather than a plausible post hoc narrative; we treated this absence as itself a relevant signa l of evidentiary maturity.  To better distinguish proof -of-concept systems from more clinically grounded studies, we conducted a lightweight appraisal of evidentiary rigor and translational readiness using structured charted variables rather than a formal risk-of-bias tool. Specifically, each study was characterized according to: (1) validation maturity, mapped to one of four stages aligned with Technology Readiness Levels (TRL): Prototype Design (TRL 1–3; conceptual or architectural work without empirical validation), Technical Evaluation (TRL 4 –5; offline automated testing on datasets without human subjects evaluation), Expert Assessment (TRL 6 –7; human -in-the-loop evaluation by clinicians, domain experts , or end users ), and Clinical Pilot (TRL 8 –9; prospec tive deployment within real-world clinical workflows); (2) dataset realism, distinguishing real - world clinical from simulated or non -clinical data; (3) generalizability signals, including single-center versus multi -center validation; and (4) evaluation bre adth, defined by the range of reported dimensions beyond effectiveness alone. This framework was used to interpret the evidentiary standing of the included studies and to avoid implicitly treating early prototypes and more clinically grounded evaluations a s equivalent. The per-study results of this appraisal are reported in Supplementary Table 4, which provides study - level information relevant to this framework, including evaluation strategy (maturity), dataset realism, study setting, and evaluation breadth-related information for each of the 37 included studies. The clinical application, evaluation dimensions, and reported clinical significance of multimodal agents were then synthesized according  to the proposed taxonomy. Building on the structured extraction of study characteristics, technical design, data properties, and evidentiary signals, we synthesized the literature by: (1) mapping the field across clinical tasks, multimodal data , agent architectures, and multimodal integration strategies; (2) summarizing recurrent design patterns, including fusion strategies, tool integration, and backbone -model use ; and (3) interpreting evaluation

---

<!-- Page 31 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


practices in light of validation maturity, dataset realism, and translational constrai nts, including generalizability, auditability, safety, and future research needs.


### Data Availability


The study-level data extraction sheet supporting the findings of this scoping review has been deposited in Zenodo (https://doi.org/10.5281/zenodo.17969617) and corresponds to Supplementary Tables 3–5, which contain the full extracted dataset used for analyses and figure generation.


### Code Availability


No code was generated during this study.


### Author Contributions


K.Y., M.L., and R.Z. conceptualized the study a nd led the work. K.Y. and S.Z. searched papers. K.Y., S.Z., Y.H, Y.S., M.Z., F.T., J.D., W.X., and B.Y. conducted paper screening and data extraction. K.Y., S.Z. and Y.H. performed data synthesis and contributed to the writing. K.Y., S.Z., Y.H., J.D., Z.L., F.L., Y.C., M.L., and R.Z. revised the manuscript. M.L. and R.Z. supervised the study. All authors read and approved the final version.


### Acknowledgments


This work was supported by the National Institutes of Health’s National Center for Complementary and I ntegrative Health under grant number R01AT009457, National Institute on Aging under grant number R01AG078154, and National Cancer Institute under grant number R01CA287413. The funders had no role in the study design; data collection, analysis, or interpret ation; manuscript preparation; or the decision to submit the article for publication. The content is solely the responsibility of the authors and does not represent the official views of the National Institutes of Health.  The authors also acknowledge the support from the Center for Learning Health System Sciences.


### Competing Interests


The authors declare no competing financial or non-financial interests.

---

<!-- Page 32 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS



### References


1. Acosta, J., Falcone, G., Rajpurkar, P. & Topol, E. Multimodal biomedical AI. Nat. Med. 28, 1773–1784 (2022). 2. Zhou, J. et al. Pre-trained multimodal large language model enhances dermatological diagnosis using SkinGPT-4. Nat. Commun. 15, 5649 (2024). 3. Zhou, S. et al. Large language models for disease diagnosis: a scoping review. NPJ Artif Intell 1, 9 (2025). 4. Wang, Q. et al. A feasibility study of automating radiotherapy planning with large language model agents. Phys. Med. Biol. 70, (2025). 5. Bae, S. et al. EHRXQA: A Multi-Modal Question Answering Dataset for Electronic Health Records with Chest X-ray Images. in Advances in Neural Information Processing Systems (eds. Oh, A. et al.) vol. 36 3867–3880 (Curran Associates, Inc., 2023). 6. Hu, X. et al. Interpretable medical image Visual Question Answering via multi-modal relationship graph learning. Med. Image Anal. 97, 103279 (2024). 7. Bai, Z. et al. Predicting response to neoadjuvant chemotherapy in muscle-invasive bladder cancer via interpretable multimodal deep learning. NPJ Digit. Med. 8, 174 (2025). 8. Yu, K. et al. UrFound: Towards universal retinal foundation models via knowledgeguided masked modeling. in Lecture Notes in Computer Science 753–762 (Springer Nature Switzerland, Cham, 2024). 9. Tu, T. et al. Towards generalist biomedical AI. NEJM AI 1, (2024). 10. Peng, J. et al. Continually evolved multimodal foundation models for cancer

---

<!-- Page 33 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


prognosis. arXiv [cs.LG] (2025). 11. Wang, M. et al. Enhancing diagnostic accuracy in rare and common fundus diseases with a knowledge-rich vision-language model. Nat. Commun. 16, 5528 (2025). 12. Song, Y. et al. Multimodal data fusion for Whole-slide histopathology image classification. J. Healthc. Inform. Res. (2025) doi:10.1007/s41666-025-00212-w. 13. Qiu, J. et al. LLM-based agentic systems in medicine and healthcare. Nat. Mach. Intell. 6, 1418–1420 (2024). 14. Mehandru, N. et al. Evaluating large language models as agents in the clinic. NPJ Digit. Med. 7, 84 (2024). 15. Karunanayake, N. Next-generation agentic AI for transforming healthcare. Informatics and Health 2, 73–83 (2025). 16. Xi, Z. et al. The rise and potential of large language model based agents: A survey. arXiv [cs.AI] (2023). 17. Wang, L. et al. A survey on large language model based autonomous agents. Front. Comput. Sci. 18, (2024). 18. Wooldridge, M. An Introduction to Multiagent Systems. (Wiley, 2013). 19. Topol, E. J. High-performance medicine: the convergence of human and artificial intelligence. Nat. Med. 25, 44–56 (2019). 20. Rajpurkar, P., Chen, E., Banerjee, O. & Topol, E. J. AI in health and medicine. Nat. Med. 28, 31–38 (2022). 21. Asgari, E. et al. A framework to assess clinical safety and hallucination rates of LLMs for medical text summarisation. NPJ Digit. Med. 8, 274 (2025).

---

<!-- Page 34 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


22. Wang, W. et al. A Survey of LLM-based Agents in Medicine: How far are we from Baymax? in Findings of the Association for Computational Linguistics: ACL 2025 10345–10359 (Association for Computational Linguistics, Stroudsburg, PA, USA, 2025). 23. Yao, Z. & Yu, H. A Survey on LLM-based Multi-Agent AI Hospital. Preprint at https://files.osf.io/v1/resources/bv5sg_v1/providers/osfstorage/67c3fc35287b6d9ec 5f4538f?action=download&direct&version=1. 24. Elkamouchi, R., Daaif, A. & Elguemmat, K. Multi-agents system in healthcare: A systematic literature review. in Communications in Computer and Information Science 200–214 (Springer Nature Switzerland, Cham, 2024). 25. Chen, X. et al. Evaluating large language models and agents in healthcare: key challenges in clinical applications. Intell. Med. 5, 151–163 (2025). 26. Wang, C. et al. A survey for large language models in biomedicine. Artif. Intell. Med. 170, 103268 (2025). 27. AlSaad, R. et al. Multimodal large language models in health care: Applications, challenges, and future outlook. J. Med. Internet Res. 26, e59505 (2024). 28. Wilkinson, M. D. et al. The FAIR Guiding Principles for scientific data management and stewardship. Sci. Data 3, 160018 (2016). 29. Wang, Z. et al. ColaCare: Enhancing electronic health record modeling through large language model-driven multi-agent collaboration. in Proceedings of the ACM on Web Conference 2025 2250–2261 (ACM, New York, NY, USA, 2025). 30. Shi, W. et al. EHRAgent: Code Empowers Large Language Models for Few-shot Complex Tabular Reasoning on Electronic Health Records. Proc Conf Empir

---

<!-- Page 35 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS



### Methods Nat Lang Process 2024, 22315–22339 (2024).


31. Zargarzadeh, S., Mirzaei, M., Ou, Y. & Tavakoli, M. From decision to action in surgical autonomy: Multi-modal large language models for robot-assisted blood suction. IEEE Robot. Autom. Lett. 10, 2598–2605 (2025). 32. Gu, Z., Liu, F., Chen, J., Yin, C. & Zhang, P. A proactive agent collaborative framework for zero‐shot multimodal medical reasoning. Adv. Intell. Syst. (2025) doi:10.1002/aisy.202400840. 33. Dou, Y., Deng, Z., Xing, T., Xiao, J. & Peng, S. Autonomous pharmaceutical care with large language models. in 2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM) 1927–1932 (IEEE, 2024). 34. Ho, T. C., Kharrat, F., Abid, A., Karray, F. & Koubaa, A. REMONI: An autonomous system integrating wearables and multimodal large language models for enhanced remote health monitoring. in 2024 IEEE International Symposium on Medical Measurements and Applications (MeMeA) (IEEE, 2024). doi:10.1109/memea60663.2024.10596778. 35. Arjmand, M., Nouraei, F., Steenstra, I. & Bickmore, T. Empathic grounding: Explorations using multimodal interaction and large language models with conversational agents. in Proceedings of the ACM International Conference on Intelligent Virtual Agents 1–10 (ACM, New York, NY, USA, 2024). 36. Gorenshtein, A., Sorka, M., Khateb, M., Aran, D. & Shelly, S. Agent-guided AIpowered interpretation and reporting of nerve conduction studies and EMG (INSPIRE). Clin Neurophysiol 177, 2110792 (2025). 37. Wei, H., Qiu, J., Yu, H. & Yuan, W. MEDCO: Medical education copilots based on a

---

<!-- Page 36 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


multi-agent framework. in Lecture Notes in Computer Science 119–135 (Springer Nature Switzerland, Cham, 2025). 38. Peng, Q. et al. Integration of Multi-Source Medical Data for Medical Diagnosis Question Answering. IEEE Trans Med Imaging 44, 1373–1385 (2025). 39. Li, B. et al. MMedAgent: Learning to use medical tools with multi-modal agent. in Findings of the Association for Computational Linguistics: EMNLP 2024 8745–8760 (Association for Computational Linguistics, Stroudsburg, PA, USA, 2024). 40. Yang, Z., Tian, T., Kong, J. & Chen, H. ChatExosome: An artificial intelligence (AI) agent based on deep learning of exosomes spectroscopy for hepatocellular carcinoma (HCC) diagnosis. Anal. Chem. 97, 4643–4652 (2025). 41. Bani-Harouni, D., Navab, N. & Keicher, M. MAGDA: Multi-agent Guideline-Driven Diagnostic Assistance: Second International Workshop, MedAGI 2024, Held in Conjunction with MICCAI 2024, Marrakesh, Morocco, October 6, 2024, Proceedings. in Foundation Models for General Medical AI (eds. Deng, Z. et al.) vol. 15184 163–172 (Springer Nature Switzerland, Cham, 2025). 42. Kim, Y. et al. MDAgents: An adaptive collaboration of LLMs for Medical Decisionmaking. Neural Inf Process Syst 37, 79410–79452 (2024). 43. Lee, G., Yu, W., Shin, K., Cheng, W. & Chen, H. TimeCAP: Learning to contextualize, augment, and predict time series events with large language model agents. Proc. Conf. AAAI Artif. Intell. 39, 18082–18090 (2025). 44. Neeley, M. B. et al. Survey and improvement strategies for gene prioritization with large language models. Bioinform. Adv. 5, vbaf148 (2025). 45. Bhattacharya, A., Vanherwegen, T. & Verbert, K. “show me how”: Benefits and

---

<!-- Page 37 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


challenges of agent-augmented counterfactual explanations for non-expert users. in Proceedings of the 33rd ACM Conference on User Modeling, Adaptation and Personalization 174–184 (ACM, New York, NY, USA, 2025). 46. Johri, S. et al. An evaluation framework for clinical use of large language models in patient interaction tasks. Nat. Med. 31, 77–86 (2025). 47. Giske, C. G. et al. GPT-4-based AI agents-the new expert system for detection of antimicrobial resistance mechanisms? J. Clin. Microbiol. 62, e0068924 (2024). 48. Cardenas, L., Parajes, K., Zhu, M. & Zhai, S. AutoHealth: Advanced LLMempowered wearable personalized medical butler for Parkinson’s disease management. in 2024 IEEE 14th Annual Computing and Communication Workshop and Conference (CCWC) (IEEE, 2024). doi:10.1109/ccwc60891.2024.10427622. 49. Gebreab, S. A., Salah, K., Jayaraman, R., Habib ur Rehman, M. & Ellaham, S. LLM-based framework for administrative task automation in healthcare. in 2024 12th International Symposium on Digital Forensics and Security (ISDFS) (IEEE, 2024). doi:10.1109/isdfs60797.2024.10527275. 50. Meenalochini, M., Karthika, M., Pranesan, S. & Arul Rithik, J. R. Advancements in allergy detection and management: Leveraging YOLOv8 and large language models for enhanced diagnostic accuracy. in 2024 1st International Conference on Advances in Computing, Communication and Networking (ICAC2N) 1218–1223 (IEEE, 2024). 51. Pakhomov, S., Solinsky, J., Michalowski, M. & Bachanova, V. A conversational agent for early detection of neurotoxic effects of medications through automated intensive observation. in Biocomputing 2024 24–38 (WORLD SCIENTIFIC, 2023).

---

<!-- Page 38 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


52. Crista, V., Martinho, D. & Marreiros, G. A multi-agent system approach with generative AI for improved elderly daily living. in Lecture Notes in Computer Science 128–140 (Springer Nature Switzerland, Cham, 2025). 53. Zisquit, M. et al. AI-Enhanced Virtual Reality Self-Talk for Psychological Counseling: Formative Qualitative Study. JMIR Form Res 9, e67782 (2025). 54. Song, T., Pabst, F., Eck, U. & Navab, N. Enhancing Patient Acceptance of Robotic Ultrasound through Conversational Virtual Agent and Immersive Visualizations. IEEE Trans Vis Comput Graph 31, 2901–2911 (2025). 55. Wang, X. et al. Exploring personalized health support through data-driven, theoryguided LLMs: A case study in sleep health. in Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems 1–15 (ACM, New York, NY, USA, 2025). 56. Ferri-Molla, I., Linares-Pellicer, J., Aliaga-Torro, C. & Izquierdo-Domenech, J. Multiagent AI system for adaptive cognitive training in elderly care. in Proceedings of the 17th International Conference on Agents and Artificial Intelligence 937–947 (SCITEPRESS - Science and Technology Publications, 2025). 57. Ghamati, K., Banitalebi Dehkordi, M. & Zaraki, A. Towards AI-Powered Applications: The Development of a Personalised LLM for HRI and HCI. Sensors 25, 2024 (2025). 58. Guo, Y. et al. Exploring the design of LLM-based agent in enhancing self-disclosure among the older adults. in Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems 1–17 (ACM, New York, NY, USA, 2025). 59. Jörke, M. et al. GPTCoach: Towards LLM-based physical activity coaching. in

---

<!-- Page 39 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems 1–46 (ACM, New York, NY, USA, 2025). 60. Cuadra, A. et al. Digital forms for all: A holistic multimodal large language model agent for health data entry. Proc. ACM Interact. Mob. Wearable Ubiquitous Technol. 8, 1–39 (2024). 61. Alam, H. M. T., Srivastav, D., Kadir, M. A. & Sonntag, D. Towards interpretable radiology report generation via concept bottlenecks using a multi-agentic RAG. in Lecture Notes in Computer Science 201–209 (Springer Nature Switzerland, Cham, 2025). 62. Zhu, X. T. et al. Designing VR simulation system for clinical communication training with LLMs-based embodied conversational agents. in Proceedings of the Extended Abstracts of the CHI Conference on Human Factors in Computing Systems 1–9 (ACM, New York, NY, USA, 2025). 63. Weisman, D. et al. Development of a GPT-4-Powered Virtual Simulated Patient and Communication Training Platform for Medical Students to Practice Discussing Abnormal Mammogram Results With Patients: Multiphase Study. JMIR Form Res 9, e65670 (2025). 64. Gutiérrez Maquilón, R., Uhl, J., Schrom-Feiertag, H. & Tscheligi, M. Integrating GPT-Based AI into Virtual Patients to Facilitate Communication Training Among Medical First Responders: Usability Study of Mixed Reality Simulation. JMIR Form Res 8, e58623 (2024). 65. Darzi, E., Bharadwaj, S. & Balija, S. B. Predictable LLM serving on GPU clusters. arXiv [cs.DC] (2025) doi:10.48550/arXiv.2508.20274.

---

<!-- Page 40 -->


### ARTICLE IN PRESS



### ARTICLE IN PRESS


66. Darzi, E., Sijtsema, N. M. & van Ooijen, P. Weight-space noise for privacyrobustness trade-offs in federated learning. Neural Comput. Appl. 37, 19687–19705 (2025).
