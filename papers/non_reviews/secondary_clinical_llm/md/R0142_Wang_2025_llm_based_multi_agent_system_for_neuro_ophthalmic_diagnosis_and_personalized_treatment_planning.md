---
title: "LLM-based multi-agent system for neuro-ophthalmic diagnosis and personalized treatment planning"
first_author: "Wang"
year: 2025
doi: "10.3389/fnins.2025.1688509"
study_type: "Original Research / Empirical Study"
source_pdf: "../pdf/R0142_Wang_2025_llm_based_multi_agent_system_for_neuro_ophthalmic_diagnosis_and_personalized_treatment_planning.pdf"
total_pages: 14
---

# LLM-based multi-agent system for neuro-ophthalmic diagnosis and personalized treatment planning

**Authors/First Author:** Wang  
**Year:** 2025  
**Study Type:** Original Research / Empirical Study  
**DOI / Identifier:** 10.3389/fnins.2025.1688509  
**Source PDF:** [R0142_Wang_2025_llm_based_multi_agent_system_for_neuro_ophthalmic_diagnosis_and_personalized_treatment_planning.pdf](../pdf/R0142_Wang_2025_llm_based_multi_agent_system_for_neuro_ophthalmic_diagnosis_and_personalized_treatment_planning.pdf)

---


<!-- Page 1 -->


### TYPE Original Research


PUBLISHED 06 October 2025 DOI 10.3389/fnins.2025.1688509


### OPEN ACCESS



### EDITED BY


Pengjie Qin, Chinese Academy of Sciences (CAS), China


### REVIEWED BY


Xingcheng Pu,


### Chongqing University of Posts and


Telecommunications, China Hao Zhang,


### Chongqing Technology and Business


University, China *CORRESPONDENCE


### Wenmiao Wang


e1351718@u.nus.edu RECEIVED 19 August 2025 ACCEPTED 16 September 2025 PUBLISHED 06 October 2025


### CITATION


Wang W (2025) LLM-based multi-agent system for neuro-ophthalmic diagnosis and personalized treatment planning. Front. Neurosci. 19:1688509. doi: 10.3389/fnins.2025.1688509


### COPYRIGHT


© 2025 Wang. This is an open-access article distributed under the terms of theCreative Commons Attribution License (CC BY).T h e use, distribution or reproduction in other forums is permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms. LLM-based multi-agent system for neuro-ophthalmic diagnosis


### and personalized treatment



### planning


Wenmiao Wang* Department of Electrical and Computer Engineering, National University of Singapore, Singapore,


### Singapore



### Introduction: Ophthalmic ﬁndings can non-invasively reﬂect nervous-system


status. We present an LLM-based multi-agent framework that preserves diagnostic uncertainty to support neuro-ophthalmic screening and referral.


### Methods: Heterogeneous inputs (clinical text/PDFs and optional fundus/OCT


images) are normalized by an Information Collection Agent. A Diagnosis Agent ensemblesmultipleLLMsand,whenavailable,aCNNimagebranch;outputsare aggregated with an uncertainty-aware fusion.


### Results: Across a curated ophthalmic corpus, the multi-agent framework


improvesrobustnessoversingle-modelbaselinesandproducesmulti-candidate distributions suitable for downstream triage and monitoring.


### Discussion: Uncertainty-aware, multi-candidate predictions align with clinical


decision-making under ambiguity and suggest future work on calibration and knowledge-layer fusion.


### KEYWORDS


neuro-ophthalmology, multi-agent systems, large language models (LLMs), retinal neurodegeneration, glaucoma, age-related macular degeneration (AMD), multimodal integration, uncertainty-aware diagnosis


### 1 Introduction



### 1.1 Background and motivation


The retina is an accessible extension of the central nervous system, making ocular ﬁndings informative for brain health and neurodegeneration. Prior research has identiﬁed shared mechanisms between age-related macular degeneration (AMD) and neurodegenerative disorders, as well as links between AMD and cognitive decline (Marchesi et al., 2021; Strafella et al., 2021; Baker et al., 2009). Recent multimodal studies further support retinal imaging traits as potential biomarkers for brain abnormalities and neurologicaldiseasetrajectories( Zhaoetal.,2024 ). Frontiersin Neuroscience 01 frontiersin.org

---

<!-- Page 2 -->

Wang 10.3389/fnins.2025.1688509 Beyond AMD, neuro-ocular interactions appear in other conditions. Sleep and circadian disruption have been associated with increased glaucoma risk, consistent with the circadian physiology of intraocular pressure and sleep-wake dysregulation (Ciullaetal.,2020 ;Sun,2022).Neurocutaneoussyndromessuchas Sturge-Weber syndrome (encephalotrigeminal angiomatosis) also exemplify the tight coupling of neurological and ocular pathology, often presenting with leptomeningeal angiomas and glaucoma (Singh and Keenaghan, 2025). These converging observations motivate neuro-ophthalmic screening and referral pathways that leverage ophthalmic data to inform nervous-system-relevant decisions—withoutrequiringadditionaldatacollection. Clinically, decision-making frequently integrates heterogeneous inputs (clinical text, PDF reports, fundus or OCT images) under uncertainty. Single-model pipelines that output a single label are often ill-suited to comorbidity and incompleteinformation.Incontrast,retainingmultiplediﬀerential hypotheses with calibrated probabilities better reﬂects clinical reasoningandenablesdownstreampersonalization.


### 1.2 Problem statement and approach


We address these needs with an LLM-based multi-agent framework focused on ophthalmic data yet designed for neuroscience-oriented screening and referral. The system separates (i) information collection and structuring, (ii) multicandidate diagnosis, and (iii) planned treatment planning into coordinated agents, preserving uncertainty throughout. A multi-LLM ensemble—optionally combined with a CNN image classiﬁer—produces probability distributions over common retinal conditions; fusion strategies include a rankbased baseline and a reliability-plus-entropy aggregator. While our experiments and datasets remain exclusively ophthalmic, the outputs (ranked hypotheses and calibrated uncertainties) naturally map to neuro-relevant actions, such as risk stratiﬁcation, monitoring, and referral. Implementation details build on multi-agent principles described in prior research ( Li et al., 2024). Evaluation uses standard metrics (Top-K accuracy, MRR, ECE/Brier) to quantify diagnostic ranking and calibration on ophthalmology-focuseddata.


### 2 Related research


Recent progress in large language models (LLMs) and multiagent collaboration has accelerated the development of medical automation. For a neuroscience audience, ophthalmic data are particularlyrelevantbecausetheretinaisanaccessibleextensionof thecentralnervoussystem.Studiesreportsharedgenetic/biological mechanisms between age-related macular degeneration (AMD) and neurodegenerative disorders, links between AMD and cognitive decline, eye-brain genetic connections revealed by multimodal imaging genetics, and neuro-ocular interactions such as circadian/sleep disruption associated with glaucoma risk and neurocutaneous syndromes (e.g., Sturge-Weber) with ocular involvement (Strafella et al., 2021; Baker et al., 2009; Zhao et al., 2024; Ciulla et al., 2020; Sun, 2022; Singh and Keenaghan, 2025; Marchesi et al., 2021). These ﬁndings motivate neuro-ophthalmic screening and referral built upon ophthalmic inputs—without changingourexperiments,whichremainsolelyophthalmic.


### 2.1 Task decomposition in medical



### scenarios


A core strategy in multi-agent systems is task decomposition: specializedagentstacklesubtasks(evidenceretrieval,classiﬁcation, and decision aggregation) and exchange intermediate outputs. Pandeyetal.demonstrateaclinicallyorientedmulti-agentpipeline formedicalnecessityjustiﬁcation,showingmodularscalabilityand maintainability that map naturally to ourinformation collection and diagnosis agents (Pandey et al., 2024). Such modularity is germane to neuro-ophthalmic use cases where heterogeneous inputs (clinical text, fundus/OCT images) must be uniﬁed while preservinguncertainty. 2.2 Retrieval-augmented generation and


### chain of thought


Retrieval-Augmented Generation (RAG) reduces hallucinations by grounding LLM outputs in retrieved evidence, and Chain-of-Thought (CoT) improves interpretability by externalizing intermediate reasoning. Pandey et al. apply RAGstyle decomposition to patient ﬁles to enhance complex judgments (Pandey et al., 2024 ). In our setting, these strategies enable transparent and auditable reasoning logs, suitable for neuroinformed screening/triage even when only ophthalmic data areavailable. 2.3 Bottom-up aggregation and


### collaborative reasoning


Clinical checklists or hierarchical decision trees beneﬁt from bottom-up aggregation: leaf-level assessments are reconciled at higher-level nodes by an integrating agent. This facilitates traceability and error localization in complex workﬂows (Pandey et al., 2024 ). For neuro-ophthalmic contexts—where ocular ﬁndingsmayproxyCNSprocesses—suchaggregationclariﬁeshow eachmodalitycontributestoneuro-relevanthypotheses. 2.4 Multi-agent reinforcement learning for


### clinical operations


Beyond diagnosis pipelines, multi-agent reinforcement learning (MARL) addresses resource allocation and concurrent decisions under uncertainty. Plaat summarizes collaborative/adversarial settings and convergence properties, which are relevant to scheduling, triage, and iterative monitoring in neuro-ophthalmic services (Plaat, 2022). While our study does not alter experiments, these principles inform future operational layersaroundthediagnosticcore. Frontiersin Neuroscience 02 frontiersin.org

---

<!-- Page 3 -->

Wang 10.3389/fnins.2025.1688509


### 2.5 Differential diagnosis and ensemble



### reasoning


Diﬀerential diagnosis aligns with real-world comorbidity and incompleteinformation.Ensemblereasoningacrossagents/models can raise accuracy: Barabucci et al. show that combining outputs from multiple LLMs improves diagnostic correctness via collective intelligence (Barabucci et al., 2024). Our multi-LLM ensemble likewise produces ranked hypotheses with calibrated probabilities; theseoutputscanbemappedtoneuroscience-orientedactionssuch asriskstratiﬁcationandreferral.


### 2.6 Research gaps


Methodologically related research on anomaly detection and multimodel decision strategies under limited labels has appeared in adjacent engineering domains (Zuo et al., 2023, 2024; Zhang et al., 2024 ). These eﬀorts motivate data-eﬃcient modeling and ensemble-style fusion, consistent with our reliability- and entropy-aware aggregation. Despite progress, gaps remain: (i) limited end-to-end integration that bridges uncertainty-aware diﬀerential diagnosis to actionable, neuro-relevant pathways; (ii) underexplored probabilistic fusion across text/imaging/knowledge layers with clinical calibration; and (iii) constrained validation on diverse, real-world datasets. Our framework targets these gaps while keeping experiments ophthalmic, positioning outputs for neuro-ophthalmicscreeningandfollow-up.


### 3 Methods



### 3.1 System overview



### 3.1.1 Overall design rationale


Ophthalmic ﬁndings provide a non-invasive window into the nervous system: genetic and pathophysiologic overlaps have been reported between age-related macular degeneration (AMD) and neurodegenerative disorders, ocular degeneration correlates with cognitive decline, and multimodal imaging genetics reveals eye-brain connections (Strafella et al., 2021; Baker et al., 2009; Zhao et al., 2024; Marchesi et al., 2021). Sleep and circadian disruption are associated with glaucoma risk, and neurocutaneous syndromes such as Sturge-Weber frequently present with ocular involvement (Ciulla et al., 2020; Sun, 2022; Singh and Keenaghan, 2025). Motivated by this neuro-ophthalmic linkage, the system is structured to produce uncertainty-aware, multi-candidate retinal diagnoses that can be mapped to neuroscience-oriented screening, triage,andreferralpathways. 3.1.2 High-level architecture The framework integrates heterogeneous inputs (clinical text/PDFs and fundus/OCT images) and multiple diagnostic submodules within a coordinated multi-agent design. The architecture comprises (i) an Information Collection Agent that normalizes inputs, (ii) a Diagnosis Agent that generates ranked diﬀerential hypotheses with calibrated probabilities via a multi-LLM ensemble, optionally fused with a CNN image classiﬁer, and (iii) aTreatment Plan Agent interface prepared for downstream personalization. Prior multi-agent principles for task decomposition, retrieval grounding, and interpretable reasoning inform this design (Pandey et al., 2024; Kumichev et al., 2024). A high-levelschematicisshownin Figure1.


### 3.1.3 Core objectives


• Structured data ingestion: capture and standardize clinical text,PDFdocuments,andophthalmicimagesforreproducible downstreamuse. • Multi-candidate diagnosis: produce ranked diﬀerential hypotheses with associated probabilities through LLM-based textualreasoningandneuralimagemodels. • Personalization-ready outputs: present calibrated uncertainties and interfaces that support individualized pathways (screening, monitoring, referral) relevant toneuroscience. 3.1.3.1 Neuro-relevant action mapping The ﬁve-way retinal output {NoDR, MildDR, SevereDR, Glaucoma, AMD} and their calibrated probabilities are aligned with application-oriented pathways: (i) screening when the fused probability is low-tomoderate yet non-negligible for conditions with neuro-relevant implications (e.g., glaucoma signals co-occurring with sleep/circadian risk factors); (ii) monitoring when intermediate probabilities suggest progression risk (e.g., AMD-compatible patterns with cognitive-risk associations); and (iii)referral when high-probability hypotheses implicate optic-nerve or macular involvement requiring specialist evaluation. These mappings are intended as application-aligned decision supports rather than validated clinical endpoints, and they explicitly preserve uncertaintytoavoidprematuresingle-labelcommitments. 3.1.3.2 Label-set rationale and neuro-ophthalmic


### relevance


The ﬁve-class set mirrors the distribution of available cases in our corpus and common retinal entities used in screening contexts. Although the experiments remain ophthalmic, these labels can inform neuro-relevant pathways through vascular and neurodegenerative linkages discussed in the background (e.g., microvascular burden, optic neuropathy, and age-related macular pathology). The class set, therefore, balances corpus realism with downstream interpretability without expanding the experimentalscope.


### 3.1.4 Agents and their functionalities



### 3.1.4.1 Information collection agent


Parses patient descriptions and PDF reports; performs OCR on scans when needed; structures extracted entities (e.g., age, key symptoms, prior treatments), and indexes image data (fundus/OCT). Outputs a normalized representation for downstreammodules. Frontiersin Neuroscience 03 frontiersin.org

---

<!-- Page 4 -->

Wang 10.3389/fnins.2025.1688509 FIGURE 1 High-level architecture. Heterogeneous inputs are normalized and passed to an ensemble-based diagnosis pipeline; uncertainty-preserving outputs are exposed to a treatment-planning interface for downstream, neuro-relevant actions.


### 3.1.4.2 Diagnosis agent


Aggregates textual features, imaging-derived scores, and optional knowledge-layer signals. A multi-LLM ensemble is combined with a CNN classiﬁer to produce a probability distribution over common retinal conditions. Fusion includes a rank-based baseline and a reliability-plus-entropy aggregator calibrated on a small subset of training data. The agent returns uncertainty-preserving diﬀerential diagnoses suitable for neuro- ophthalmicriskstratiﬁcation. 3.1.4.3 Treatment plan agent (interface) Consumesmulti-candidateoutputsandprobabilitiestoexpose a structured interface for potential therapy pathways. While implementation remains conceptual, the interface is designed to incorporate comorbidities, patient preferences, and resource constraints, facilitating translation to neuro-relevant triage andfollow-up. 3.1.5 Data ﬂow and agent interaction Data move through normalized representations and messagepassing between agents. A typical sequence is summarized in Figure2: (1) text/PDFs and fundus/OCT images are ingested; (2) variables are extracted and stored; (3) the diagnosis pipeline performs text reasoning and image classiﬁcation, returning a ranked set of hypotheses with probabilities; (4) the treatment interface, when enabled, exposes these uncertaintyaware outputs to downstream decision pathways aligned with neuro-ophthalmicuse.


### 3.1.6 Summary


The architecture operationalizes task decomposition and ensemble reasoning (Pandey et al., 2024), with reinforcementlearning principles oﬀering future avenues for operational decision-making around the diagnostic core (Plaat, 2022). By retaining multi-candidate hypotheses and calibrated uncertainties, ophthalmic outputs can be directly leveraged for neurosciencealigned screening and referral, consistent with eye-brain links documentedintheliterature.


### 3.2 Information collection agent



### 3.2.1 Scope and objectives


The agent operationalizes a standardized pathway from heterogeneous clinical inputs to analysis-ready representations. Inputs encompass free-text narratives and PDF reports alongside fundus and OCT images—modalities that, while ophthalmic in focus, bear relevance to nervous-system status given documented eye-brain links and neuro-ocular comorbidities. The objective is topreserveuncertaintywhileharmonizingentities,measurements, and image-derived descriptors so that downstream modules can compute multi-candidate hypotheses without additional datacollection.


### 3.2.2 Design rationale


Three principles guide the design.First, heterogeneous inputs are normalized to a consistent schema, enabling reproducible queries across text and imaging. Second, clinical semantics are aligned with canonical concepts to reduce synonymy and spelling variance; thisimproves fusionwith knowledge-basedlayers. Third, artifacts that quantify evidence (e.g., OCR strings, image features, Frontiersin Neuroscience 04 frontiersin.org

---

<!-- Page 5 -->

Wang 10.3389/fnins.2025.1688509 FIGURE 2 Information ﬂow among agents. Normalized inputs drive ensemble diagnosis; uncertainty-preserving results are exposed to a treatment interface for screening, referral, and monitoring decisions. extracted entities) are retained to support auditability and neurorelevantreferrallogic. 3.2.3 High-level architecture The agent comprises coordinated text, imaging, and storage subsystems (Figure3). Textual pipelines perform entity extraction and concept alignment; imaging pipelines apply OCR to scanned materials and derive visual features from retinal photographs and OCT; storage pipelines archive both raw ﬁles and derived artifacts withstableidentiﬁersforsubsequentagents.


### 3.2.4 Text and PDF processing


Structured ﬁelds are distilled from narratives and PDF reports using large language models to impose a consistent schema (age, medical history, medications, symptoms, and anatomical descriptors), followed by biomedical entity linking that maps terms to canonical identiﬁers in the Uniﬁed Medical Language System (UMLS) (Bodenreider, 2004). In practice, robust biomedical NLP resources (e.g., scispaCy) provide tokenization, biomedical NER, and linkers that reduce variance across lay and professional phrasing (Neumann et al., 2019). For scanned documents, OCR is applied to extract textual content prior to concept alignment; widely used engines such as Tesseract provide dependable character-level recognition in clinical artifacts (Smith, 2007). The outcome is a normalized text representation that preserves provenance (source ﬁle, page, and span) to support auditable reasoning and, when needed, neuro-oriented referral notesgroundedinocularﬁndings.


### 3.2.5 Imaging streams


Fundus and OCT inputs are transformed into descriptors suitable for fusion with text-derived evidence. OCR is applied when images contain embedded annotations. Visual features are computedusingestablishedconvolutionalbackbones(e.g.,residual networks) to encode disease-relevant patterns while remaining model-agnostic for subsequent classiﬁers (He et al., 2016). These features, together with OCR terms (e.g., “drusen,” “hemorrhage, “cup-disc”), are attached to the same patient-level schema as text entities, enabling downstream ranking over common retinal conditions and facilitating interpretations relevant to nervoussystemriskwhereappropriate.


### 3.2.6 Data model and record management


Each patient record consolidates a stable identiﬁer; basic demographics (when available); standardized clinical history and active medications; symptom descriptors; high-level anatomical tags (e.g., macula, peripapillary region); and a set of attachments (original ﬁles plus derived artifacts). Every attachment stores its ﬁle identiﬁer and associated insights, including OCR text, image feature vectors, and salient keywords. Record updates follow a non-destructive merge policy: new ﬁelds amend the record without overwriting previously veriﬁed information. This strategy accommodates iterative clariﬁcation and supports Frontiersin Neuroscience 05 frontiersin.org

---

<!-- Page 6 -->

Wang 10.3389/fnins.2025.1688509 FIGURE 3 Internal architecture of the Information Collection Agent. Text and PDF streams undergo entity extraction and concept alignment; imaging streams produce OCR text and feature descriptors. All artifacts are stored with stable identiﬁers for downstream consumption. the preservation of longitudinal trajectories—important in neuro-ophthalmic monitoring where progressive change carries clinicalsigniﬁcance.


### 3.2.7 Agent interfaces and orchestration


Upstream systems can submit free text, PDFs, and images together with optional metadata. The agent returns: (i) a normalized schema with entity-linked ﬁelds; (ii) identiﬁers for stored ﬁles and artifacts; and (iii) a compact summary of textand image-derived cues suitable for the Diagnosis Agent. Message passing or direct calls are supported, enabling modular integration without exposing implementation details. This interface design ensures that uncertainty in the inputs is preserved and made explicit for subsequent multi-candidate inference and, when enabled,forneuroscience-orientedtriageandreferral.


### 3.2.8 Operational quality controls


To maintain reliability across diverse inputs, the agent applies schema validation, minimal completeness checks, and versioned model conﬁgurations. Provenance metadata (time, source, and processingversions)persistedwitheveryartifacttofacilitateaudits and ablation analyses. These practices are particularly relevant when ophthalmic indicators serve as proxies for nervous system processes, where traceability from output back to the original evidenceisessentialforclinicalacceptance. 3.2.9 Information ﬂow A representative ﬂow is visualized in Figure4: clinical narratives and PDFs are standardized and concept-aligned; fundus/OCT are transformed into OCR strings and visual descriptors; all outputs are stored under patient-level records and surfacedtodownstreammoduleswithpreserveduncertainty. 3.2.10 Linkage to diagnosis and neuro-oriented use TheDiagnosisAgentconsumesthenormalizedschema,entity- linkedﬁelds,OCRterms,andimagedescriptorstoproduceranked, uncertainty-awarehypotheses.Theseoutputsaredirectlymappable to neuro-ophthalmic actions: prioritizing referral in the presence of optic-nerve-relevant cues, scheduling monitoring when AMDor glaucoma-associated patterns co-occur with risk factors (e.g., sleep/circadian disruption), and generating auditable summaries thatreﬂectthepreserveduncertainty( Ciullaetal.,2020; Sun,2022; Strafellaetal.,2021; Bakeretal.,2009).


### 3.3 Diagnosis agent



### 3.3.1 Motivation and objectives


The Diagnosis Agent transforms normalized clinical inputs—free-text/PDF narratives and fundus/OCT images—into uncertainty-aware, multi-candidate retinal diagnoses. While the dataset and tasks are strictly ophthalmic, the output distributions and calibrated uncertainties naturally support neuroscienceoriented screening and referral, consistent with reported eye-brain links, shared AMD-neurodegeneration mechanisms, cognitive associations, and neuro-ocular comorbidities such as circadian/sleep disruption in glaucoma and ocular involvement in Sturge-Weber syndrome (Strafella et al., 2021; Baker et al., 2009; Zhao et al., 2024; Ciulla et al., 2020; Sun, 2022; Singh and Keenaghan, 2025;Marchesi et al., 2021). The agent pursues two objectives: (i) produce a probability vector over ﬁve retinal conditions {NoDR, MildDR, SevereDR, Glaucoma, AMD}; (ii) fusemultiplesubmodels(LLMsand,optionally,animageclassiﬁer) intoasinglecalibrateddistribution. 3.3.2 Rationale for LLM-based multi-agent inference over conventional CNN baselines The present task primarily requires reasoning over clinical narratives and PDF reports and only secondarily over ocular images; the majority of records in our corpus are textonly, with retinal/OCT images available for a minority subset. Frontiersin Neuroscience 06 frontiersin.org

---

<!-- Page 7 -->

Wang 10.3389/fnins.2025.1688509 FIGURE 4 End-to-end data ﬂow. Heterogeneous inputs are standardized and aligned to canonical concepts; images yield OCR strings and visual descriptors; all artifacts are linked under a patient-level record for downstream differential diagnosis and neuro-relevant actions. Accordingly, purely image-based pipelines (e.g., stand-alone CNN classiﬁers) cannot operate on a large fraction of cases and, by design, cannot integrate non-visual evidence such as medications, longitudinal history, or negated symptoms. In contrast, large language models (LLMs) natively consume unstructured clinical text and support retrieval-augmented and stepwise reasoning, whicharecrucialforuncertainty-awarediﬀerentialdiagnosisacross heterogeneousinputs. Robust CNNs for retinal disease classiﬁcation typically require large-scalelabeledimagecorpora(ontheorderoftenstohundreds of thousands of images) to generalize reliably across devices and populations; seminal eﬀorts trained and validated on≥ 100,000 fundus photographs for a single screening task. Our dataset is intentionally small and mixed (authentic plus partially synthesized records), with limited image availability, making a text-ﬁrst, knowledge-transfer approach more suitable than training a datahungryimagemodelfromscratch. The clinical objective is not a single image label but uncertainty-preserving, multi-candidate outputs that can be mapped to actionable pathways (screening, monitoring, referral). LLM ensembles naturally expose calibrated distributions over hypotheses via fusion and can be coupled with retrieval and chain-of-thought methods to surface supporting evidence and rationale. In contrast, a simple CNN baseline—even if available—would neither address textheavy cases nor provide a uniﬁed mechanism for cross-modal evidenceintegration. Finally, to accommodate the subset of cases with images, our design includes anoptional CNN-based image branch whose probabilities participate in the fusion but do not dominate the decision when images are absent. This preserves coverage across the dataset while allowing image cues to contribute where present, without altering the ophthalmic scope of the


### experiments. With substantially larger image cohorts, we plan


to benchmark dedicated CNN/ViT baselines under the same fusioninterface.


### 3.3.3 Overall architecture


The agent integrates textual reasoning from several large language models (LLMs) and, when available, an image classiﬁer; all submodel outputs are merged by a downstream fusion module. Prior evidence suggests that ensemble reasoning across complementary models can improve diagnostic robustness (Barabucci et al., 2024 ), and multi-agent task decomposition informs the orchestration (Pandey et al., 2024). A schematic overviewisshownin Figure5.


### 3.3.4 Problem statement


Let x ={ xtext, xpdf, ximg} denote the available inputs for a case, where any component may be absent. Let the retinal label set be C ={ NoDR,MildDR,SevereDR,Glaucoma,AMD }. The objective is to estimate a calibrated probability vectorpθ(y ∈ C | x) ∈ [0,1]5 with ∑ c∈C pθ(c | x) = 1, preserving diagnostic uncertainty for downstream screening/monitoring/referral. Submodels (LLMs and, when present, an image classiﬁer) each producepi(·| x); fusionyields ˆp(·|x ). 3.3.5 Input speciﬁcation and data partitioning Case is represented by a unique identiﬁer, a free-text description (or PDF-derived narrative), an optional path to a fundus/OCT image, and a ground-truth label from {NoDR, MildDR, SevereDR, Glaucoma, AMD}. Records are split into a small calibration subset (used solely to estimate submodel reliability), a training/validation portion (for internal development of prompts and settings), and a held-out test set Frontiersin Neuroscience 07 frontiersin.org

---

<!-- Page 8 -->

Wang 10.3389/fnins.2025.1688509 FIGURE 5 Diagnosis Agent architecture. Multiple textual LLMs (and an optional image classiﬁer) produce per-disease distributions that are fused into a ﬁnal uncertainty-aware diagnosis. for ﬁnal reporting. The split uses a ﬁxed random seed to ensure reproducibility, and the calibration subset size matches the reliability-estimationbudgetdescribedbelow.


### 3.3.6 Probabilistic inference with an LLM



### ensemble


For each disease candidate d, each LLM receives a succinct, controlled prompt that elicits a response conditioned on d.A heuristic“pseudo-loss”isderivedfromtheresponselength: 𝓁(d) = len(responsed) 10.0 , conf(d ) = 1 𝓁(d)+ ϵ, followed bynormalization acrosstheﬁve candidatesto yieldaperLLM distribution p(d). Although unconventional, this surrogate diﬀerentiates relative model reactivity without requiring the LLM todeclareexplicitprobabilities;itisusedherestrictlyasaninternal scoring device while preserving the experimental design and datasetscope.MultipleLLMsproducemultiplesuchdistributions.


### 3.3.7 Optional image evidence


When an image is available, a convolutional backbone (e.g., a residual network) produces a ﬁve-way probability vector aligned with the same disease set. The classiﬁer operates independently of textual pipelines; its output is treated as an additional submodel. If the image is unavailable or invalid, the textual ensemble proceeds alone. This decoupling keeps the ophthalmic experiments intact while allowing future neuro-relevant extensions where ocular biomarkersinformcentralnervoussystemrisk. 3.3.8 Fusion strategies: rank-based baseline (1/r) For each submodel, diseases are ranked by descending probability.Ifdisease dhasrank r inagivensubmodel,afractional weight 1/(r+ 1) is added tod’s cumulative score; scores are then normalizedacrossdiseases.Thisbaselineignoressubmodelquality butprovidesatransparentreference(Barabuccietal.,2024 ). 3.3.9 Fusion strategies: reliability-plus-entropy


### aggregator


To account for heterogeneous submodel quality and certainty, the aggregator assigns each submodeli a reliabilityαi and applies an entropy penalty to its distribution. Reliabilityαi is estimated on a disjoint calibration subset as the top-1 match rate. LetHi be the Shannon entropy of submodeli’s ﬁve-way distribution and Hmax = ln5.Theﬁnalunnormalizedscorefordisease dis Score(d) = N∑ i=1 [ αi × pi(d) × ( 1− Hi


### Hmax


)] , followedbynormalization(e.g.,dividingby ∑ d Score(d))toobtain the fused probability. Submodels that are both reliable and lowentropy contribute more; high-entropy (uncertain) distributions aredown-weighted.Thisdesignpreservestheoriginalexperiments (including the calibration budget and candidate set) while improvingrobustness. 3.3.9.1 Missing-data handling and fusion neutrality Let Si be the set of submodels available for case i (LLMs and, when present, the image branch). Denote each submodel’s calibrated distribution as p (j) with weight wj (reliability and entropy-aware).Thefusedscoreforclass cis si(c) = ∑ j∈Si wj p(j)(c), ˆpi(c) = si(c)∑ c′si(c′). If the image branch is missing, it is simply excluded fromSi and weights are re-normalized over the remaining submodels. Thus, class probabilities are not biased by the absence of images beyond theremovalofthatsingleevidencesource.


### 3.3.10 Calibration and evaluation protocol


Calibration uses a small, ﬁxed subset drawn from the training portion to compute αi for each submodel; these values arenot tuned on the test set. Final evaluation proceeds on the held-out test cases: (i) per-LLM single-model top-1 accuracy; (ii) the rankbased fusion accuracy; and (iii) the reliability-plus-entropy fusion accuracy. Ancillary diagnostics retain the vector ofαi values and summary descriptors of submodel entropies for auditability. No additionaldataarecollected,andnolabelsetisaltered. 3.3.11 Information ﬂow and outputs Given a case, the agent returns: (i) per-submodel probability vectors; (ii) a fused ﬁve-way distribution; and (iii) ranked hypotheseswithcalibrateduncertainties.Theseoutputsaredirectly consumable by downstream personalization interfaces and can be mappedtoneuroscience-orientedactions,forexample,prioritizing referral when optic-nerve-relevant cues dominate the fused distribution or scheduling monitoring when AMD-linked patterns Frontiersin Neuroscience 08 frontiersin.org

---

<!-- Page 9 -->

Wang 10.3389/fnins.2025.1688509 co-occur with risk factors associated with cognitive decline or circadian/sleep disruption (Baker et al., 2009; Ciulla et al., 2020; Sun,2022).


### 3.3.12 Contributions


TheDiagnosisAgent(i)formalizesmulti-candidateophthalmic diagnosis using an ensemble of textual LLMs and an optional imageclassiﬁer;(ii)introducesareliability-plus-entropyfusionthat weights submodels by calibration-informed quality and predictive certainty; and (iii) exposes uncertainty-preserving outputs that are readily interpretable for neuro-ophthalmic screening and referral. The approach leaves the experimental setup unchanged while elevating robustness over single-model baselines (Barabucci et al., 2024;Renetal.,2023 ;Pandeyetal.,2024 ;Kumichevetal.,2024 ).


### 4 Experiments and results



### 4.1 Experimental setting


The evaluation quantiﬁes the performance of the Diagnosis Agent on two hundred ophthalmic cases (authentic plus partially augmented). The study examines single-model behavior across several large language models (LLMs) and, when available, an image-based submodel; it then compares two fusion strategies (a rank-based baseline vs. a reliability-plus-entropy aggregator). Althoughthedatasetandlabelsarestrictlyophthalmic,theanalysis highlights how uncertainty-preserving, multi-candidate outputs cansupportneuroscience-orientedscreening,triage,andreferralin lightofestablishedeye-brainlinksandneuro-ocularcomorbidities. No on-premise training is performed. The per-case runtime is dominated by parallel API calls to a small set of LLMs; when present, the image branch performs a single forward pass of a lightweight CNN. Hence, latency is primarily governed by API round-triptimeratherthanlocalcompute.


### 4.2 Dataset


A total of 200 cases were assembled from publicly accessible ophthalmic sources and educational repositories (Review of Ophthalmology, 2025 ; Yiu, 2025; Digital Journal of Ophthalmology, 2025 ; University of Iowa Department of Ophthalmology and Visual Sciences, 2025), with controlled text augmentation guided by clinical priors. Each record contains a free-text narrative, an optional fundus/OCT image, and a groundtruth label from the ﬁve-class set {NoDR, MildDR, SevereDR, Glaucoma, AMD}. The corpus intentionally includes variable narrativelengthanddetailtoreﬂectpracticalheterogeneity.Onlya minority subset has valid images; most entries are text-only. Class counts are moderately balanced to reduce trivial majority eﬀects. Because part of the corpus is augmented, the reported metrics characterize the behavior of the proposed agent under controlled but non-exhaustive conditions rather than constituting deﬁnitive clinicalperformance. TABLE 1 Reliability on the calibration subset (20 cases).


### LLM Reliability


(Calibration)


### Remark


gpt-3.5-turbo 0.45 Midrange gpt-4 0.60 HighestamongLLMs gpt-4-turbo 0.35 Lowerreliability gpt-4o-mini 0.30 Lowreliability gpt-4o 0.30 Contrastswithhighertestsuccess cohere 0.40 Moderate


### 4.2.1 Modality coverage


Most entries in the corpus are text-only clinical narratives and PDF-derived notes; only a minority subset includes valid retinal/OCT images. This distribution motivates a text-ﬁrst, LLMcentric design capable of operating across all cases, with imaging treatedasanoptionalevidencesourceratherthanauniversalinput.


### 4.2.2 Augmentation safeguards and leakage



### controls


To avoid leakage, augmentation prompts never exposed gold labels verbatim and used neutral descriptors rather than label tokens. Real educational cases were de-identiﬁed prior to use. We screened augmented texts to remove exact or near-duplicate variants of evaluation items and audited prompt templates to ensure no label names were embedded. These safeguards reduce inadvertent information leakage while preserving the clinical plausibilityofnarratives.


### 4.3 Models and conditions


Six LLM variants were evaluated, yielding per-case ﬁve- way distributions. When an image is present, a convolutional backbone produces an aligned ﬁve-way distribution and is treated as an additional submodel. Data were partitioned with a ﬁxed random seed into a small calibration subset, a development (train/validation) portion, and a held-out test set. The calibration subset (20 examples) is used solely to estimate submodel reliability (top-1 match rate) for the fusion aggregator; it is disjoint from the testset.


### 4.4 Evaluation protocol


The protocol reports per-model top-1 accuracy on the test set, along with the two fusion strategies: (i) the rank-based baseline (1/r), which aggregates ranks without model quality information, and (ii) the reliability-plus-entropy aggregator, which weights each submodel by its calibration reliability and downweights high-entropy (uncertain) distributions. For transparency andauditability,wesummarizeper-LLMcalibrationreliabilityand test accuracies and compare them with the two fusion results (Tables1,2). Frontiersin Neuroscience 09 frontiersin.org

---

<!-- Page 10 -->

Wang 10.3389/fnins.2025.1688509 TABLE 2 Top-1 accuracy on the held-out test set.


### Method Test accuracy


gpt-3.5-turbo 0.4444 gpt-4 0.4444 gpt-4-turbo 0.2222 gpt-4o-mini 0.2222 gpt-4o 0.5555 cohere 0.3333 baseline (1/r) 0.4444 reliability-plus-entropy 0.7777


### 4.4.0.1 Prompting and reproducibility


All runs pinned speciﬁc model identiﬁers and logged provider/API access dates. A low-variance decoding regime (low temperature with default/top-p constraints) was used to ensure consistent outputs across prompts; when a seed parameter was available, it was ﬁxed; otherwise, multiple evaluations were averaged as indicated. Prompt templates remained constant across models and experiments; full templates and model identiﬁers are provided in theSupplementarymaterial. We used a low-variance decoding regime (low temperature with default/top-pconstraints), pinned model identiﬁers, and logged provider/API access dates; seedswereﬁxedwhereavailable.Prompttemplateswereconsistent acrossallconditions. 4.5 Metric deﬁnitions and reporting


### conventions


Top-k accuracy is the fraction of cases where the groundtruthlabelappearswithinthetop- krankedhypothesesofthefused distribution. MRR (mean reciprocal rank) averages 1/rank(true) over cases. ECE (expected calibration error) bins predicted probabilities and aggregates the absolute gap between empirical accuracy and mean conﬁdence per bin.Brier score is the mean squared error between the predicted probability vector and the one-hot ground truth. Unless stated otherwise, we report point estimates on the held-out test set with ﬁxed random seeds for splits and calibration subsets. Given the modest sample size, we avoid potentially unstable conﬁdence intervals and instead discuss uncertaintyqualitativelyintheLimitations. Given predicted probabilitiesˆpi ∈ RC and true label yi, for i = 1, ... , N: Top-k = 1 N N∑ i=1 ⊮{yi ∈ TopK(ˆpi)}. MRR = 1 N N∑ i=1 rankˆpi(yi). For calibration, we report Expected Calibration Error (ECE) with M conﬁdencebins Bm: ECE = M∑ m=1 |Bm| N ⏐⏐acc(Bm)−conf(Bm) ⏐⏐, where acc(Bm) is the empirical accuracy and conf(Bm) is the mean predicted conﬁdence withinBm (Guo et al., 2017). For multiclass probabilisticaccuracy,wereporttheBrierscore: Brier = 1 N N∑ i=1 C∑ c=1 (ˆpi,c −⊮{yi = c} )2 Brier(1950). Unless stated otherwise, Top-1 and Top-3 are reported as proportions; MRR, ECE, and Brier are reported on [0,1] (lower is betterforECEandBrier).


### 4.6 Results


Single-LLMaccuraciesvarysubstantiallyacrossthesixmodels, withthebestindividualaccuracyaround0.56andtheweakestnear 0.22 on the held-out test set. The rank-based baseline achieves roughly 0.44, tying mid-performing single models and failing to surpass the best LLM. In contrast, the reliability-plus-entropy aggregatorattains ∼0.78,surpassingallsinglemodelsandtherankbased baseline. These outcomes are visualized inFigures6, 7, and detailedin Tables1,2. 4.7 Analysis and neuro-relevant


### interpretation


The multi-candidate, uncertainty-preserving outputs are amenable to neuroscience-aligned use without altering the experimental scope. For example, higher fused probabilities on Glaucoma in the presence of speciﬁc narrative or imaging cues can prioritize referrals where sleep/circadian comorbidity may modulate risk (Ciulla et al., 2020; Sun, 2022); similarly, AMDlinked patterns can motivate cognitive monitoring in appropriate populations (Baker et al., 2009). Because the aggregator elevates conﬁdent and reliable submodels while damping uncertain ones, theresultingdistributionsarebettersuitedtoriskstratiﬁcationand follow-upschedulingthansingle-labeloutputs.


### 4.7.0.2 Qualitative error modes


Common errors included: (i) brittle handling of negation or hedging (“no prior glaucoma” vs. “rule out glaucoma”); (ii) synonymy and rare term usage; (iii) drift in long narratives where late details outweigh earlier constraints; (iv) OCR artifacts in scanned notes; and (v) variance from small calibration sets when estimatingsubmodelreliability. Thesepatternscontextualize quantitative results and suggest targeted future mitigations (e.g., negation-awareparsingandlargercalibrationpools). Frontiersin Neuroscience 10 frontiersin.org

---

<!-- Page 11 -->

Wang 10.3389/fnins.2025.1688509 FIGURE 6 Calibration reliability (20-case subset) vs. test accuracy across LLMs. Differences reﬂect small-sample effects and sensitivity to stylistic variation in augmented narratives. FIGURE 7 Test-set comparison among single LLMs, the rank-based baseline (1/r), and the reliability-plus-entropy aggregator. The aggregator yields the highest top-1 accuracy.


### 4.8 Summary


The ensemble framework delivers substantial gains on the ﬁve-way ophthalmic task under mixed authentic/augmented conditions. The reliability-plus-entropy aggregator improves top- 1 accuracy to about 0.78, outperforming the best single model (∼0.56) and the rank-based baseline (∼0.44), while producing uncertainty-aware outputs that align with neuro-ophthalmic screeningandreferralpathwaysalreadysupportedbytheliterature.


### 5 Discussion


5.1 Neuro-ophthalmic relevance of uncertainty-aware, multi-candidate


### outputs


The proposed framework retains ranked hypotheses with associated probabilities rather than enforcing a single label. Although the evaluation is strictly ophthalmic, such uncertaintyaware outputs align with how ocular ﬁndings can inform nervous-system assessment. Prior research documents shared mechanisms between age-related macular degeneration (AMD) and neurodegenerative disorders, as well as associations with cognitive decline. Additionally, it highlights eye-brain links from multimodalimaginggenetics,sleep/circadiandisruptionassociated with glaucoma risk, and neurocutaneous conditions (e.g., SturgeWeber)withocularinvolvement.Withinthiscontext,aprobability vector over {NoDR,MildDR, SevereDR, Glaucoma, AMD}c a n support neuroscience-oriented screening and referral decisions withoutanychangetotheunderlyingophthalmicexperiments.


### 5.2 Interpreting the ensemble gains


On the 200-case corpus, single-model accuracies vary (∼0.22–0.56), the rank-based baseline reaches ∼0.44, and the reliability-plus-entropy fusion attains ∼0.78. These results are consistent with the proposition that ensembling heterogeneous reasoning systems improves robustness ( Barabucci et al., 2024), and with multi-agent task decomposition principles that enable modular integration and auditing (Pandey et al., 2024). The reliability term prioritizes submodels that demonstrate higher calibration accuracy on a disjoint subset, while the entropy factor down-weights near-uniform (uncertain) distributions. Together, these components mitigate overreliance on any single LLM’s idiosyncrasies or sensitivity to partially augmented text, yielding fused predictions that better reﬂect aggregateevidence.


### 5.3 From uncertainty to personalization


Multi-candidate diagnosis is not an end in itself; it provides structure for individualized actions. In neuro-ophthalmic settings, higher fused probabilities onGlaucoma could prioritize referral and longitudinal monitoring where sleep/circadian comorbidity may modulate risk (Ciulla et al., 2020; Sun, 2022). Patterns compatible with AMD can motivate cognitive status tracking in appropriate populations (Baker et al., 2009). Because the system preserves a full distribution rather than a single label, downstream tools (or clinicians) may stage investigations, counsel patients, and schedule follow-ups proportional to both likelihood and potential harm, while keeping alternative hypothesesvisible. Frontiersin Neuroscience 11 frontiersin.org

---

<!-- Page 12 -->

Wang 10.3389/fnins.2025.1688509


### 5.4 Positioning relative to existing



### approaches


Many personalized pipelines presuppose a conﬁrmed single diagnosis;uncertaintyishandledimplicitlyordeferred.Bycontrast, the present design foregrounds diﬀerential diagnosis and explicit uncertainty as ﬁrst-class outputs, a stance that is closer to routine clinicalreasoning.Theensembleformulationalsooﬀersapractical resolution to variability among foundation models: instead of adjudicating a priori which model is “best,” the system calibrates contributions and lets the fused distribution reﬂect reliability and certainty empirically. This is particularly pertinent for ophthalmic narrativesofunevenlengthandstyle,wheresingle-modelbehavior canbeunstable.


### 5.5 Clinical integration and usability


Translational value hinges on how information is exposed. Probability vectors should be presented with concise rationales and thresholds tuned for screening vs. referral. Interfaces that summarize leading hypotheses, highlight decisive cues (e.g., optic nerve terminology, macular descriptors), and surface provenance (text spans, image descriptors) may facilitate acceptance in timeconstrained settings. Because the agent retains artifacts from the ingestion stage, auditability is preserved, enabling focused review whenneuro-relevantactionsarecontemplated.


### 5.6 Limitations


Several constraints bound interpretation and generalizability. First, the dataset is modest (200 cases in total, with∼60 held out fortesting),anditincludesaportionofmodel-augmentedrecords; small-sample variance can therefore aﬀect calibration estimates and submodel ranking. Second, image coverage is limited— most records are text-only—so reported conclusions primarily reﬂecttext-basedreasoningratherthanfullybalancedmulti-modal fusion. Third, the LLM-derived scoring mechanism used here (a length-based “pseudo-loss”) is a pragmatic heuristic for relative weighting but does not constitute a formally calibrated probability estimator.Fourth,severalplannedcomponentsremainconceptual: the Treatment Plan Agent has not been implemented, and proposed Bayesian/knowledge-graph layers are not yet integrated; these omissions constrain the system’s ability to perform deeper causal reasoning or to output ready-to-execute personalized treatment plans. Fifth, evaluation has focused on top-1 accuracy; a comprehensive assessment of diﬀerential-diagnosis performance also requires calibrated uncertainty metrics and top-k coverage. Finally, no prospective clinical evaluation or outcome study was performed; neuro-ophthalmic interpretations in this study are therefore presented as application-aligned use cases rather than validatedclinicalendpoints.Collectively,theselimitationsmotivate aprioritizedfollow-upstudyonlarger,multi-centerdatasets;richer imaging coverage; formal calibration procedures; and clinician-inthe-loopvalidation.


### 5.7 Responsible use and claim scope


This system is designed for screening/triage decision support under clinician oversight. Given the small, partially augmented datasetandophthalmicscope,theoutputsarenotclinicaldiagnoses and should not be used to guide treatment without expert review. Prospective, multi-center evaluation and broader datasets will be requiredbeforeconsideringtranslationaldeployment.


### 5.8 Key insights


The study demonstrates that preserving diﬀerential diagnoses and calibrating contributions across heterogeneous submodels yields substantive improvements over single-model pipelines while producing outputs that naturally support neuro-ophthalmic screening and referral. By treating uncertainty as a signal rather than noise, the framework oﬀers a practical route to align ophthalmic AI with neuroscience-informed care pathways within thedeclaredscopeandlimitationsofthecurrentdataset. 6C o n c l u s i o n This study presents a modular multi-agent framework that integrates clinical narratives and PDFs, as well as fundus and OCT signals, to produce uncertainty-aware, multi-candidate retinal diagnoses. A reliability-plus-entropy fusion of multiple large language models (optionally augmented by image evidence) improved top-1 accuracy on a 200-case corpus from the best single model (∼ 0.56) and a rank-based baseline (∼ 0.44) to ∼0.78, while preserving the ophthalmic scope of the experiments. Because ocular ﬁndings can reﬂect nervous-system status (e.g., sharedAMD-neurodegenerationmechanisms,cognitivecorrelates, circadian/sleep associations with glaucoma, and neurocutaneous syndromes with ocular involvement), the preserved diagnostic distributions are naturally suited for neuroscience-oriented screening, triage, and referral (Strafella et al., 2021; Baker et al., 2009; Zhao et al., 2024; Ciulla et al., 2020; Sun, 2022; Singh and Keenaghan,2025;Marchesietal.,2021 ). The observed gains from calibrated ensembling and explicit uncertainty point to a compact set of next steps that do not alter the present experimental design: operationalize and validate a Treatment Plan Agent that maps ranked hypotheses to staged actions (screening, monitoring, referral); scale validation to multi-center, real-world corpora with richer imaging to assess generalizationandtop- kcoverage;replaceoraugmenttheheuristic scoring with formal calibration (e.g., ECE, Brier score) and report per-model reliability and top-k metrics; integrate domainaware reasoning layers (Bayesian networks or knowledge graphs) to encode co-occurrence priors and improve interpretability; conduct clinician-centered studies on probability presentation and provenance to minimize cognitive load; and establish governance, biasassessment,andmonitoringprotocolsforsafedeployment. Bytreatinguncertaintyasasignalandcalibratingcontributions across heterogeneous submodels, the framework goes beyond single-model pipelines to produce outputs that are directly actionable for neuroscience-informed care pathways. The declared Frontiersin Neuroscience 12 frontiersin.org

---

<!-- Page 13 -->

Wang 10.3389/fnins.2025.1688509 limitations (dataset size, limited imaging, partial augmentation, heuristic scoring, and undeveloped treatment/causal modules) highlighttheimmediatepriorities:operationaltreatmentplanning, principled reasoning layers, rigorous calibration, and largescale clinician-linked validation to connect uncertainty-preserving diagnosticswithmeasurableclinicalimpact.


### Data availability statement


The datasets presented in this study can be found in online repositories. The names of the repository/repositories and accession number(s) can be found in the article/Supplementarymaterial.


### Author contributions


WW: Conceptualization, Data curation, Formal analysis, Funding acquisition, Investigation, Methodology, Project administration, Resources, Software, Supervision, Validation, Visualization,Writing–originaldraft,Writing–review&editing.


### Funding


Theauthor(s)declarethatnoﬁnancialsupportwasreceivedfor theresearchand/orpublicationofthisarticle.


### Acknowledgments


The author thanks Professor Xiang Cheng for his guidance and support and Dr. Xu Wenjun for helpful feedback and encouragement.Theauthorisalsogratefultothestudyparticipants fortheirtimeandcooperation. Conﬂict of interest The author declares that the research was conducted in the absence of any commercial or ﬁnancial relationships that could be construed as a potential conﬂict ofinterest.


### Generative AI statement


The author(s) declare that no Gen AI was used in the creation ofthismanuscript. Any alternative text (alt text) provided alongside ﬁgures in this article has been generated by Frontiers with the support of artiﬁcial intelligence and reasonable eﬀorts have been made to ensure accuracy, including review by the authors wherever possible. If you identify any issues, please contactus. Publisher’s note All claims expressed in this article are solely those of the authors and do not necessarily represent those of their aﬃliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article, or claim that may be made by its manufacturer, is not guaranteed or endorsedbythepublisher.


### Supplementary material


The Supplementary Material for this article can be found online at: https://www.frontiersin.org/articles/10.3389/fnins.2025. 1688509/full#supplementary-material


### References


B a k e r ,M .L . ,W a n g ,J . - J . ,R o g e r s ,S . ,K l e i n ,R . ,K u l l e r ,L .H . ,L a r s e n ,E . K., et al. (2009). Early age-related macular degeneration, cognitive function, and dementia: the cardiovascular health study. Arch. Ophthalmol . 127, 667–673. doi:10.1001/archophthalmol.2009.30 Barabucci, G., Shia, V., Chu, E., Harack, B., and Fu, N. (2024). Combining insights from multiple large language models improves diagnostic accuracy.arXiv preprint arXiv:2402.08806[cs.AI].Availableonlineat: https://arxiv.org/abs/2402.08806 Bodenreider, O. (2004). The uniﬁed medical language system (UMLS): integrating biomedicalterminology. Nucleic Acids Res.32,D267–D270.doi:10.1093/nar/gkh061 Brier,G.W.(1950).Veriﬁcationofforecastsexpressedintermsofprobability. Mon. Weather Rev.78,1–3. Ciulla, L., Moorthy, M., Mathew, S., Siesky, B., Verticchio Vercellin, A. C., Price, D., et al. (2020). Circadian rhythm and glaucoma: what do we know?J. Glaucoma 29, 127–132.doi:10.1097/IJG.0000000000001402 Digital Journal of Ophthalmology (2025).Journal Homepage. Available online at: https://djo.harvard.edu/(AccessedSeptember24,2025). Guo,C.,Pleiss,G.,Sun,Y.,andWeinberger,K.Q.(2017).“Oncalibrationofmodern neural networks,” in Proceedings of the 34th International Conference on Machine Learning (ICML 2017) (Sydney, NSW : Proceedings of Machine Learning Research), 1321–1330. He, K., Zhang, X., Ren, S., and Sun, J. (2016). “Deep residual learning for image recognition,” inProceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR) (LasVegas,NV:IEEEComputerSociety),770–778. Kumichev, G., Blinov, P., Kuzkina, Y., Goncharov, V., Zubkova, G., Zenovkin, N., et al. (2024) MedSyn: LLM-based synthetic medical text generation framework. arXiv preprint arXiv:2408.02056 [cs.CL]. Available online at: https://arxiv.org/abs/ 2408.02056 Li, J., Lai, Y., Li, W., Ren, J., Zhang, M., Kang, X., et al. (2024). Agent Hospital: s simulacrumofhospitalwithevolvablemedicalagents. arXiv preprintarXiv:2405.02957 [cs.AI].Availableonlineat: https://arxiv.org/abs/2405.02957 Marchesi, N., Fahmideh, F., Boschi, F., Pascale, A., and Barbieri, A. (2021). Ocular neurodegenerative diseases: interconnection between retina and cortical areas.Cells 10:2394.doi:10.3390/cells10092394 Neumann, M., King, D., Beltagy, I., and Ammar, W. (2019). “ScispaCy: fast and robust models for biomedical natural language processing,” in Proceedings of the 18th BioNLP Workshop and Shared T ask (Florence: Association for Computational Linguistics),319–327.doi:10.18653/v1/W19-5034 Pandey,H.G.,Amod,A.,andKumar,S.(2024).“Advancinghealthcareautomation: multi-agent system for medical necessity justiﬁcation,” in Proceedings of the 23rd Workshop on Biomedical Language Processing (BioNLP 2024) (Bangkok: Association forComputationalLinguistics),39–49.doi:10.18653/v1/2024.bionlp-1.4 Frontiersin Neuroscience 13 frontiersin.org

---

<!-- Page 14 -->

Wang 10.3389/fnins.2025.1688509 Plaat, A. (2022). “Multi-agent reinforcement learning,” in Deep Reinforcement Learning(SpringerSingapore:Singapore),219–262.doi:10.1007/978-981-19-0638-1_7 Ren, A. Z., Dixit, A., Bodrova, A., Singh, S., Tu, S., Brown, N., et al. (2023). Robots that ask for help: uncertainty alignment for large language model planners. arXiv preprint arXiv:2307.01928 [cs.RO]. Available online at:https://arxiv.org/abs/ 2307.01928 ReviewofOphthalmology(2025). Journal homepage.NewtownSquare,PA:Review ofOphthalmology;JobsonMedicalInformationLLC.Availableonlineat: https://www. reviewofophthalmology.com/(AccessedSeptember24,2025). Singh, A. K., and Keenaghan, M. (2025). “Sturge-Weber syndrome,” inStatPearls \[Internet\](TreasureIsland,FL:StatPearlsPublishing).Availableonlineat: https://www. ncbi.nlm.nih.gov/books/NBK459163/ Smith, R. (2007). “An overview of the tesseract ocr engine,” inProceedings of the Ninth International Conference on Document Analysis and Recognition (ICDAR)(IEEE: Curitiba,Brazil),629–633.doi:10.1109/ICDAR.2007.4376991 Strafella,C.,Caputo,V.,Termine,A.,Fabrizio,C.,Ruﬀo,P.,Potenza,S.,etal.(2021). Genetic determinants highlight the existence of shared etiopathogenetic mechanisms characterizing age-related macular degeneration and neurodegenerative disorders. Front. Neurol.12:626066.doi:10.3389/fneur.2021.626066 Sun, C. (2022). Association of sleep behaviour and pattern with the risk of glaucoma: a prospective cohort study in the uk biobank. BMJ Open . 12:e063676. doi:10.1136/bmjopen-2022-063676 University of Iowa Department of Ophthalmology and Visual Sciences (2025). EyeRounds: Ophthalmology Cases.Availableonlineat: https://eyerounds.org/cases.htm (AccessedSeptember24,2025). Yiu, G. (2025). Using natural language processing to score agerelated macular degeneration severity. Ophthalmology 132, 1088–1090. doi:10.1016/j.ophtha.2025.06.012 Zhang, H., Zuo, Z., Li, Z., and Ma, L. (2024). Leak detection for natural gas gathering pipelines under corrupted data via assembling twin robust autoencoders. Process Saf. Environ. Prot . 188, 492–513. doi: 10.1016/j.psep.2024. 05.112 Zhao, B., Li, Y., Fan, Z., Wu, Z., Shu, J., Yang, X., et al. (2024). Eye–brain connections revealed by multimodal retinal and brain imaging genetics. Nat. Commun . 15:6064. doi: 10.1038/s41467-024-50 309-w Zuo, Z., Zhang, H., Li, Z., Ma, L., Liang, S., Liu, T., et al. (2024). A self-supervised leak detection method for natural gas gathering pipelines considering unlabeled multi-classnon-leakdata. Comput. Ind.159–160:104102.doi:10.1016/j.compind.2024. 104102 Zuo, Z., Zhang, H., Ma, L., Liu, T., and Liang, S. (2023). Leak detection for natural gas gathering pipelines under multiple operating conditions using rp- 1dconvlstm-ae and multimodel decision.IEEE Trans. Ind. Electron . 71, 6263–6273. doi:10.1109/TIE.2023.3294645 Frontiersin Neuroscience 14 frontiersin.org
