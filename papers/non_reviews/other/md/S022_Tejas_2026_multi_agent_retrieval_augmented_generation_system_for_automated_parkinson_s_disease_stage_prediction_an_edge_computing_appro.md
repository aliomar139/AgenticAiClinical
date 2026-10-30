---
title: "Multi-Agent Retrieval-Augmented Generation System for Automated Parkinson's Disease Stage Prediction: An Edge-Computing Approach with Explainable AI"
first_author: "Tejas"
year: 2026
doi: "10.1007/s44196-026-01482-x"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/S022_Tejas_2026_multi_agent_retrieval_augmented_generation_system_for_automated_parkinson_s_disease_stage_prediction_an_edge_computing_appro.pdf"
total_pages: 44
---

# Multi-Agent Retrieval-Augmented Generation System for Automated Parkinson's Disease Stage Prediction: An Edge-Computing Approach with Explainable AI

**Authors/First Author:** Tejas  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1007/s44196-026-01482-x  
**Source PDF:** [S022_Tejas_2026_multi_agent_retrieval_augmented_generation_system_for_automated_parkinson_s_disease_stage_prediction_an_edge_computing_appro.pdf](../pdf/S022_Tejas_2026_multi_agent_retrieval_augmented_generation_system_for_automated_parkinson_s_disease_stage_prediction_an_edge_computing_appro.pdf)

---

<!-- Page 1 -->

RESEARCH
Int J Comput Intell Syst          (2026) 19:390 
https://doi.org/10.1007/s44196-026-01482-x
Int J Comput Intell Syst
Multi-Agent Retrieval-Augmented Generation System 
for Automated Parkinson’s Disease Stage Prediction: An 
Edge-Computing Approach with Explainable AI
V. R. Tejas · Sagar Ganiga · N. R. Venkatesh Raju · Safwan Sayeed ·  Hema M S · 
Nagashettappa Biradar
Received: 17 March 2026 / Accepted: 5 July 2026
© The Author(s) 2026
Abstract
With over ten million individuals affected globally, Parkinson’s disease (PD) remains noto-riously difficult to 
diagnose early because clinicians still depend largely on subjective motor examinations. This process often 
delays treatment until substantial dopaminergic loss has already occurred. In this paper we describe a mul­
tiagent Retrieval-Augmented Generation (RAG) platform that automates PD stage prediction directly from 
T1-weighted MRI. The pipeline runs on edge hardware under a hybrid cloud arrangement: an EfficientNet-B0 
clas-sifier performs on-device inference while three cooperating agents (a Supervisor, an AI/ML module, and 
a RAG module) coordinate through shared memory to generate citation-backed clinical reports. Training and 
evaluation used the PPMI cohort (39,534 slices drawn from 1,064 subjects). On this data the classifier reaches 
99.62% accuracy at the scan level and 91.4% under subject-level five-fold cross-validation, spanning six cat­
egories (healthy con-trol plus Stages 1–5). Coupling the classifier with the RAG agent cuts large-language-model hallucination from 18.5% down to 2.0% and lifts citation accuracy from 12% to 96%. A component-wise 
ablation confirms that each agent makes a distinct, measurable contribu-tion. Grad-CAM heatmaps, validated 
against atlas-defined neuroanatomical regions, show statistically significant overlap with structures known to be 
affected in PD. Finally, a 100-case de-identified workflow simulation yielded a 40% reduction in documentation 
time together with a clinician–system agreement of Cohen’s inline-eq-IEq10  = 0.92.
Keywords  Parkinson’s disease diagnosis · Multi-agent systems · Retrieval-augmented generation · Deep 
learning · Medical image analysis · Edge computing · Explainable artificial intelligence · Brain informatics · 
Neuroimaging · Healthcare informatics
1  Introduction
Parkinson’s disease (PD) ranks as the second most prevalent neurodegenerative disorder after Alzheimer’s, strik­
ing roughly 1–2% of adults older than sixty [1]. Its hallmark is the gradual death of dopaminergic neurons in 
the substantia nigra, which gives rise to tremor, rigidity, bradykinesia, and postural instability on the motor side,

---

<!-- Page 2 -->

1 3
2  390 
 
Page 2 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
together with cognitive decline and autonomic problems on the non-motor side [2]. Because standard diagnostic 
practice still leans heavily on bedside clinical examination, many patients receive a formal diagnosis only after 
60–80% of their dopamine-producing cells have already been lost [3].
Neuroimaging-based AI methods have started to change this picture, with several groups reporting encourag­
ing results on early PD detection [4]. That said, the solutions available today share a set of recurring shortcom­
ings. First, most rely on cloud-hosted inference, which raises data-privacy concerns and assumes uninterrupted 
internet access. Second, deep-learning classifiers typically offer no explanation for their outputs, making clini­
cians reluctant to trust them. Third, predictions are delivered in isolation and are stripped of the clinical context 
that a physician needs to act on them. Fourth, conventional graphical interfaces are poorly suited to PD patients 
whose motor symptoms interfere with typing or mouse use [5].
The work reported here tackles each of these gaps with a single integrated platform. We couple deep-learning 
MRI analysis, running locally on edge hardware, with cloud-based semantic retrieval over curated medical litera­
ture, and wrap both capabilities inside a three-agent coordination framework. The result is a system that accepts 
an MRI scan, classifies the PD stage, generates visual explanations via Grad-CAM, and produces a fully refer­
enced clinical report without sensitive imaging data ever leaving the patient’s device.
1.1  Motivation and Problem Statement
Diagnosing PD through conventional clinical assessment is a drawn-out affair: the multi-stage evaluation can 
stretch over months or even years, during which the disease marches on unchecked. T1-weighted MRI holds the 
promise of an earlier intervention point because it can reveal structural brain changes before the usual motor signs 
become clinically obvious. In practice, however, spotting the subtle morphological cues of early-stage PD by eye 
is extremely difficult, and disagreement among radiologists remains a persistent problem [6].
On a case-by-case basis, standard visual inspection of T1 scans seldom offers a clear-cut distinction between 
adjacent PD stages, especially at the mild end of the spectrum. Yet a large body of population-level morphometry 
work tells a different story. Voxel-based morphometry (VBM) studies have repeatedly documented progressive 
grey-matter loss in the putamen, caudate nucleus, thalamus, and prefrontal cortex that correlates with clinical stage; 
striatal volume reductions can already be detected in early PD [4]. These differences, though subtle in any single 
patient, become statistically separable when a large, standardised cohort is available. Deep convolutional networks 
trained on such cohorts can pick up textural, intensity, and shape patterns across these regions that are individu­
ally invisible to the naked eye. This mechanism is similar to how CNNs have achieved super-human sensitivity in 
diabetic-retinopathy screening and chest-X-ray diagnosis. The PPMI dataset, acquired under harmonised multi-site 
protocols from more than 1,000 rigorously UPDRS-scored subjects, supplies precisely the imaging consistency and 
sample size needed for a deep-learning model to learn these population-level morphological signatures.
A separate but equally pressing problem is the “black box” nature of current AI diagnostic tools. When a model 
offers a stage prediction with no accompanying justification, clinician trust erodes and adoption stalls [7]. Making 
matters worse, existing systems operate without access to broader medical knowledge, so they cannot situate a 
prediction within the clinical context a physician needs [8].
Privacy adds yet another layer of difficulty. Cloud-based pipelines demand that sensitive patient images be 
transmitted to remote servers, creating HIPAA-compliance risks and expo-sure to data breaches. In rural or 
resource-constrained settings, uploading large imaging files also introduces bandwidth bottlenecks and latency 
that can undermine clinical workflows [9].
1.2  Research Gap and Novelty
Recent medical-imaging AI has advanced quickly, but mostly along two tracks that rarely meet. The first track has 
produced accurate, lightweight, and explainable convolutional classifiers for a spread of conditions: fine-tuned Effi­
cientNetV2 networks built explicitly for edge deployment in chronic kidney disease [9], optimised ConvNeXt models

---

<!-- Page 3 -->

1 3
3
Page 3 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
for monkeypox screening [10], fractional-optimised explainable CNNs for malaria [11] and Alzheimer’s disease [12], 
and a context-aware fusion network for non-small cell lung cancer framed around smart-healthcare delivery [13]. The 
second track has sharpened Parkinson’s-specific prediction through better class balancing and feature selection [14] 
and through transformer-based voice analysis [15]. Each of these studies reports strong numbers, yet almost all of them 
deliver a single capability in isolation: a classifier, an explanation, or a modality-specific score.
The gap we target is the lack of a system that binds accurate on-device classification, anatomical and textual 
explainability, evidence-grounded reporting, and accessible interaction into one privacy-preserving workflow 
for PD staging. Earlier PD studies stop at the prediction; explainable-CNN studies are seldom wired into a clini­
cal reporting loop; and neither line keeps raw scans on the premises while still consulting an external language 
model. Our work is built to close exactly this gap. We contribute an end-to-end design pattern in which an 
edge EfficientNet-B0 classifier never exposes patient images, a Grad-CAM module supplies spatial transparency 
that we validate against a neuroanatomical atlas, and a retrieval-augmented module turns each prediction into 
a citation-backed report. The novelty is not any single block but the integration itself, assessed component by 
component through an ablation study, which is what makes the whole pipeline auditable, deployable under strict 
data-sovereignty rules, and usable by patients whose motor symptoms rule out conventional interfaces.
1.3  Contributions
The principal contributions of this work to AI-assisted PD diagnosis are as follows:
1.	 Hybrid Edge-Cloud Architecture: We enforce a strict data-sovereignty boundary: MRI inference runs locally 
on an ONNX-optimised EfficientNet, while only de-identified text queries reach the cloud LLM. Running a 
compact CNN on-device is, in itself, straightfor-ward engineering; what we contribute is the overall design 
pattern that ties local inference, multiagent coordination, and automated clinical reporting together into a sin­
gle HIPAA-compliant workflow that can operate in settings where raw scans must never leave the premises.
2.	 Multiagent Coordination with Component Ablation: The Supervisor, AI/ML, and RAG agents divide the 
diagnostic pipeline among themselves, communicating through a shared-memory event bus. An ablation study 
isolates the contribution of each agent so that the value of every component can be assessed independently.
3.	 RAG-Driven Clinical Report Generation: A Retrieval-Augmented Generation module sits downstream of the 
classifier (it does not influence classification) and converts raw predictions into evidence-based, citation-backed 
clinical narratives. In our evaluation, it brought hallucination down from 18.5% to 2.0%, pushed citation accu­
racy from 12% to 96%, and cut report-writing time by 40% across a 100-case de-identified simulation.
4.	 Quantitatively Validated Grad-CAM: Rather than offering Grad-CAM outputs as purely qualitative illustra­
tions, we validate them quantitatively: heatmaps are co-registered with the Harvard–Oxford subcortical atlas, 
and a blinded panel of clinicians rates their anatomical plausibility.
5.	 Accessible Multimodal Interface: Because PD patients often struggle with keyboards and touchscreens, the 
system supports voice interaction through Whisper-based speech-to-text and Coqui text-to-speech.
6.	 End-to-End Automated Workflow: The complete pipeline encompasses MRI upload, edge classification, 
knowledge retrieval, Grad-CAM overlay, and PDF report generation, and it finishes in under ten seconds, as 
demonstrated in a 100-case de-identified workflow simulation.
1.4  Paper Organization
The rest of the paper is laid out as follows. Section  2 surveys prior work on PD detection, multiagent architectures, 
and RAG systems. Section  3 describes the overall system design: the agent framework, the deep-learning classifier, 
and the RAG pipeline. Section  4 covers implementation details such as hardware requirements, the software stack, 
and deployment logistics. Section  5 reports experimental results and performance metrics. Section  6 reflects on 
clinical implications, limitations, and directions for future work. Section  7 draws together the main conclusions.

---

<!-- Page 4 -->

1 3
4  390 
 
Page 4 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
2  Related Work
2.1  MRI-Based Parkinson’s Detection
There is by now a solid morphometric foundation for staging PD from T1-weighted MRI. Burciu et al. [4] used 
longitudinal T1 scans from the PPMI cohort to demonstrate measurable grey-matter volume differences across PD 
progression groups. Across VBM studies more broadly, progressive volume loss in the putamen, caudate, thalamus, 
anterior cingulate cortex, and supplementary motor area tracks consistently with UPDRS-based staging. All of these 
structures are captured in the axial middle-slice plane that our pipeline employs. A single radiologist may not be able 
to draw a sharp boundary between neighbouring stages on a given scan, but CNNs trained on large, standardised 
cohorts pick up these subtle morphological gradients reliably, in line with the well-established observation that deep 
networks can exploit statistical regularities in texture and shape that fall below human visual sensitivity [16].
A number of groups have tackled PD detection with machine learning on neuroimaging data. Mozhdehfarah­
bakhsh et al. [7] trained a CNN on PPMI images and reported 94% accuracy for a five-class scheme (Control, 
Prodromal, Stages 1–3), though their model provides no built-in explainability and still relies on hand-crafted 
features at certain stages.
Xu et al. [1] built a fully automatic framework that fuses MRI with DAT-SPECT for PD diagnosis, while Islam et al. 
[5] applied 3D CNNs to resting-state fMRI to capture temporal connectivity patterns. The broader literature also explores 
transformer-based attention, sensor fusion with wearables, RNN-driven longitudinal progression modelling, and federated 
learn-ing for privacy-preserving multi-site training. More recent Parkinson’s-focused work keeps refining these pipelines; 
Salur [14], for instance, pairs class balancing with an improved sequential feature-selection scheme to raise PD clas­
sification accuracy on imbalanced data, a difficulty we also face and address through weighted loss (Sect.  5.1.4). Taken 
together, these threads make it clear that single-modality, single-timepoint approaches cannot cover all the bases for PD 
assessment. At the same time, none of the above systems addresses privacy enforcement, LLM-based explainability, and 
end-to-end clinical workflow integration all at once. This is precisely the combination that drives our design.
Reddy et al. [3] benchmarked SVMs and neural networks on MRI scans, reaching accuracy on par with expe­
rienced radiologists, but their tool stands alone: it plugs into neither a clinical workflow nor a knowledge base. Li 
et al. [16] surveyed gradient-based explainability techniques for neurological disease diagnosis and highlighted 
Grad-CAM as a practical route to making CNN decisions more transparent.
On the explainability and attention front, several recent papers are worth noting. Abbas et al. [17] introduced 
C3BAM-XAI, which pairs convolutional block attention (channel + spatial) with post-hoc interpretability for PD stage 
classification. In the related domain of Alzheimer’s recognition from MRI, Abbas et al. [18] presented XRDNet, an 
explainable residual dense fusion network that preserves fine-grained morphological detail, and later proposed a mul-tistage attention-enhanced mixture-of-experts architecture for the same task [19], showing that dynamic expert routing 
can boost classification of neurodegenerative conditions. Outside neuroimaging, Khan et al. [20] applied network-level 
fused self-attention to cervical-cancer classification from cervicography, Abbas et al. [21] combined hierarchical multi-stage atten-tion with dynamic expert routing for gastrointestinal disease diagnosis, and Abdelbaki et al. [22] demon­
strated hybrid CNN-transformer architectures for blood-cancer detection. A par-allel and fast-growing line of research 
pushes explainable yet computationally lean CNNs toward real deployment. Khan et al. [9] fine-tune EfficientNetV2 
for chronic kidney disease and report a 6.2 M-parameter network sized for mobile and medical edge devices, while 
Waqar et al. [10] optimise ConvNeXt for accurate monkeypox screening. Fractional-gradient opti-misation has like­
wise been used to build explainable lightweight CNNs for malaria [11] and for Alzheimer’s disease [12], and explain­
able context-aware fusion has been applied to non-small cell lung cancer within a smart-healthcare framing [13]. The 
recurring goal across these works, namely accuracy together with interpretability under a tight compute budget, is 
exactly the operating point that our edge EfficientNet-B0 design adopts. Collectively, this body of work underscores 
the field’s movement toward attention-enhanced, explainable architectures in medical imaging. This trend informs our 
own pairing of Grad-CAM spatial transparency with RAG-powered textual explainability.

---

<!-- Page 5 -->

1 3
5
Page 5 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
2.2  Retrieval-Augmented Generation in Healthcare
Wu et al. [6] were among the first to marry large language models with graph-structured medical knowledge, 
producing what they call Medical Graph RAG. Their system yielded a 10% gain in fact-checking and an 8% 
improvement on medical Q&A benchmarks relative to a vanilla LLM, although it targets conversational AI rather 
than diagnostic prediction. Hu et al. [23] built on this direction with GRAG, showing that graph-based knowledge 
representations sharpen retrieval accuracy. Williams et al. [24] offered a systematic review of RAG for clinical 
decision support and confirmed that grounding an LLM in retrieved evidence lowers hallucination and boosts 
factual accuracy. Zhao et al. [25] broadened the discussion to cover opportunities, challenges, and ethical pitfalls 
of deploying large language models in medical imaging.
Zhang et al. [26] applied chain-of-thought LLM reasoning to personalised PD treatment, reporting a 43.4% 
therapeutic improvement over standard physician recommendations, which is well ahead of the 24.3% obtained 
by reinforcement-learning alternatives. Yang and Huang [16] took a different angle, organising medical test data 
hierarchically in a tree-based RAG-agent recommender system.
Salve et al. [8] described a collaborative multi-agent RAG that pulls from heterogeneous data sources, improv­
ing both retrieval precision and response coherence. Their architec-ture informed our own multiagent design, 
although they did not specialise it for real-time medical diagnostics. Zhao et al. [27] built AGENTiGraph, an 
interactive knowledge-graph plat-form for LLM chatbots that operate over private data, demonstrating that pri­
vacy-preserving conversational AI is feasible.
2.3  Multiagent Systems in Healthcare
Garcia-Magarino [28] used the INGENIAS methodology to model multiagent assisted-living systems for PD 
patients. That work centres on monitoring and care coordination and does not incorporate diagnostic AI or knowl­
edge-driven reasoning. Weiss [29] laid much of the ground-work for inter-agent communication protocols, estab­
lishing design patterns that continue to shape healthcare agent architectures. Anderson et al. [30] surveyed how 
multi-agent coordina-tion strategies have been applied in clinical settings, providing a useful reference frame­
work for anyone designing collaborative agent systems in this space.
Kondylidis et al. [31] tackled the thorny problem of getting agents in an open system to agree on query semantics. 
This question becomes especially important in healthcare, where a misinterpreted query can have serious consequences.
On the data-infrastructure side, the pairing of LLMs with vector databases [32] has proven effective for fast 
knowledge retrieval at scale. Joshi [33] surveyed vector databases for generative AI, covering performance trade-offs and cost projections relevant to clinical deployments. Liu et al. [34] introduced TigerVector, which grafts 
vector search onto graph databases for advanced RAG applications, while Ganapathi et al. [35] proposed VeRA, 
a VectorDB-based retrieval augmentation scheme tuned for real-time use. Our system extends these ideas into the 
medical domain by combining vector retrieval with specialised agents for prediction, reasoning, and reporting.
2.4  Voice and Multimodal Interfaces
Arik et al. [36] developed Deep Voice, a real-time neural text-to-speech engine suitable for natural human–com­
puter dialogue. Voice-based interaction is especially relevant for PD patients, many of whom have motor dif­
ficulties that make typing or using a touchscreen impractical. Voice is also becoming a diagnostic signal in its 
own right: Perrone et al. [41] classify Parkinson’s disease directly from speech using transformer encoders with 
error-rate scoring, which reinforces why a spoken channel is doubly valuable for this patient group. Our system 
incorporates a similar speech-synthesis pipeline so that patients across a range of motor abilities can interact with 
the diagnostic platform.

---

<!-- Page 6 -->

1 3
6  390 
 
Page 6 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
2.5  Gaps in Existing Research
Surveying the literature as a whole, five recurring gaps stand out:
1.	 Privacy and Deployment: The vast majority of existing systems depend on cloud infras-tructure, which 
introduces both privacy vulnerabilities and connectivity requirements. Edge-computing approaches [37] have 
been explored for real-time medical image analysis, but few of them implement a hybrid model that processes 
sensitive images locally while offloading only non-sensitive tasks to the cloud.
2.	 Explainability: Deep-learning classifiers for PD remain opaque, and this opacity is a major obstacle to clini­
cal uptake regardless of how high the accuracy numbers may be.
3.	 Knowledge Integration: Most prediction systems work in isolation, disconnected from the medical knowl­
edge bases that could provide the clinical context needed for evidence-based decision support.
4.	 Clinical Workflow: The field has focused heavily on improving prediction accuracy while paying relatively 
little attention to the full clinical workflow: report generation, patient communication, and documentation.
5.	 Accessibility: Multimodal interfaces remain the exception rather than the rule, leaving PD patients whose 
motor symptoms make standard interfaces difficult to use without a practical way to interact with these tools.
Our multiagent RAG system was designed from the outset to address all five of these short-comings simultane­
ously through edge deployment, explainable AI, comprehensive knowledge integration, workflow automation, 
and accessible multimodal interaction.
3  Methodology
3.1  System Architecture Overview
At a high level, the system is built around three specialised agents that share a common memory space and divide 
the diagnostic workflow among themselves (Fig. 1). Privacy is enforced architecturally: all MRI analysis takes 
place on the local edge device, so patient images never leave the machine. Only de-identified text queries are 
forwarded to the cloud-hosted LLM (Groq API) for natural-language report generation.
As shown in Fig. 1, the Supervisor, AI/ML, and RAG agents interact through a shared memory bus. The Supervisor 
routes user requests, the AI/ML agent runs EfficientNet-B0 inference on the uploaded MRI, and the RAG agent retrieves 
relevant medical literature and drafts the clinical report. Because MRI classification happens entirely on the edge device, 
patient data stays local and HIPAA-compliant; only the text-generation step requires a network call to Groq’s API.
Figure 2 breaks the system into three horizontal layers. The top layer exposes three entry points: a Next.js web inter­
face, a Whisper/TTS voice channel, and a FastAPI REST endpoint. The middle layer houses the shared memory store 
together with the Supervisor (workflow orches-tration), AI/ML (EfficientNet-B0 inference, 99.62% accuracy), and 
RAG (Llama 3.3 70B via Groq) agents. The bottom layer holds the data backends: a FAISS vector index (384-dimen­
sional embeddings) for semantic retrieval, an SQLite instance for session tracking, and a document-based knowledge 
store. Solid arrows denote bidirectional control flow between agents and shared memory; dashed arrows indicate data 
paths to the underlying databases. The net effect is that sensitive patient scans are processed locally while the LLM-powered explanation and reporting layer runs in the cloud, keeping the two concerns cleanly separated.
3.1.1  Architectural Principles
Five guiding principles shaped the design:
1.	 Privacy by Design: MRI processing stays on the edge device; raw scans are never trans-mitted. The only data 
that crosses the network boundary are de-identified text prompts sent to Groq’s API for report drafting.

---

<!-- Page 7 -->

1 3
7
Page 7 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
Fig. 2  Detailed Component-Level Architecture with 
Internal Agent Components. 
The interface layer (web, 
voice, and API) sits above a 
shared-memory bus that coor­
dinates the Supervisor, AI/
ML, and RAG agents, which 
in turn drive the EfficientNet-B0 classifier, the Llama 3.3 
70B language model, and the 
FAISS / SQLite / knowledge-base backends. Solid arrows 
denote control flow; dashed 
arrows denote data paths
 
Fig. 1  Multiagent System 
Architecture with Three Spe­
cialized Agents(Supervisor, 
AI/ML, and RAG, i.e. 
Retrieval-Augmented Genera­
tion). All MRI analysis runs 
on the local edge device, 
while only de-identified text 
queries are sent to the cloud-hosted large language model

---

<!-- Page 8 -->

1 3
8  390 
 
Page 8 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
2.	 Modularity: Each agent owns a single concern. The Supervisor routes and orchestrates, the AI/ML agent clas­
sifies, and the RAG agent retrieves and reports. As a result, any one component can be updated or replaced 
without disturbing the others.
3.	 Event-Driven Communication: Agents interact asynchronously through action flags and event subscriptions 
in shared memory, which keeps them loosely coupled and makes the pipeline straightforward to scale.
4.	 Explainability First: No prediction is delivered without supporting evidence drawn from the knowledge 
base, anatomical reasoning from Grad-CAM, and a calibrated confidence score.
5.	 Fault Tolerance: Fallback paths are built into every inter-agent handoff, so a failure in one subsystem degrades 
gracefully rather than crashing the session.
3.2  Multiagent System Design
3.2.1  Supervisor Agent
The Supervisor sits at the centre of the pipeline: it receives every user request, decides what kind of task is being 
asked for, and delegates accordingly. Its main duties are:
	
●Intent Analysis: Working out whether the user wants a prediction, a report, or a general conversation, based 
on keyword matching and session context.
	
●Workflow Management: Raising the appropriate action flag (PREDICT_PARKINSONS, GENERATE_RE­
PORT, or RAG_QUERY_NEEDED) and shepherding any multi-step sequence through to completion.
	
●Session Management: Keeping track of session state, conversation history, and patient context so that follow-up queries remain coherent.
	
●Error Handling: Catching failures from downstream agents and surfacing clear, non-technical messages to 
the user while activating fallback strategies.
Internally, the Supervisor follows a state-machine pattern for orchestration:
Algorithm 1  Supervisor Workflow Orchestration
inline- fig-Figa

---

<!-- Page 9 -->

1 3
9
Page 9 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
3.2.2  AI/ML Agent
This agent handles everything related to MRI classification. It wakes up only when a PREDICT_PARKINSONS 
flag appears in shared memory, so it never runs unsolicited. Its responsibilities break down as follows:
	
●MRI Preprocessing: The agent accepts DICOM (.dcm), NIfTI (.nii), and standard image formats (PNG, JPG). 
Single-slice DICOMs are fed through directly; for 3D volumes the middle axial slice is extracted, keeping 
inference within the 0.39B-FLOP budget of a typical edge device. Every image is resized to 224 × 224 and 
normalised with ImageNet statistics (mean= [0.485, 0.456, 0.406], std= [0.229, 0.224, 0.225]).
	
●Model Inference: An ONNX-optimised EfficientNet-B0 produces a six-class prediction (Control, Stages 1–5, 
or Uncertain).
	
●Confidence Quantification: Softmax outputs are aggregated into a binary confidence (PD vs. Control) and a 
stage-level confidence for the winning class.
	
●Grad-CAM Generation: A class-activation heatmap is overlaid on the input scan, giving clinicians a spatial 
cue about which brain regions most influenced the prediction. The prediction pipeline proceeds as follows:
3.2.3  RAG Agent
The RAG agent is responsible for turning a raw classifier output into an evidence-backed, human-readable clini­
cal narrative. It draws on four capabilities:
Algorithm 2  AI/ML Agent Prediction Pipeline
inline -fi g-Fi gb
	
●Knowledge Base Management: Medical documents are embedded with the all-MiniLM-L6-v2 sentence 
transformer into 384-dimensional vectors and indexed for fast lookup.
	
●Semantic Search: At query time the agent retrieves the top- passages whose cosine similarity exceeds a 
threshold of 0.7.
	
●Context-Aware Responses: Retrieved evidence is merged with the patient’s diagnosis, stage, symptom pro­
file, and history to produce a personalised explanation.

---

<!-- Page 10 -->

1 3
10
  390 
 
Page 10 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
	
●Report Generation: The final output is a structured PDF report covering patient demo-graphics, the diagnosis 
summary, an anatomical discussion, and recommended next steps.
Report text is generated by Llama 3.3 70B (via Groq API) using a structured chain-of-thought (CoT) prompting 
strategy. A clarification is in order here: CoT is purely a prompting technique that asks the language model to 
spell out intermediate reasoning steps before producing its answer, yielding more coherent and verifiable text. It 
is used only in the report-generation module. The EfficientNet-B0 classifier operates on learned visual features 
through standard statistical pattern recognition. It does not perform symbolic or causal reasoning of any kind, and 
we make no claim that it does. With that distinction in mind, the structured LLM prompting works as follows:
3.3  Deep Learning Model Architecture
3.3.1  Model Selection and Design
The classifier at the core of the AI/ML agent is EfficientNet-B0 [38]. We chose this archi-tecture because its 
compound-scaling strategy, jointly tuning network depth, width, and input resolution, strikes a practical balance 
between accuracy and the tight computational budget of an edge device.
Algorithm 3  RAG Agent Knowledge Retrieval and Reasoning
inline- fig-Figc
3.3.2  Detailed Architecture Components
Figure 3 shows the full EfficientNet-B0 layout. Its main building blocks are:
1.	 Input Layer (224 × 224 × 3): Accepts RGB images where grayscale MRI scans are converted to RGB through 
channel replication to leverage ImageNet pre-trained weights.
2.	 Stem Convolution: Initial 3 × 3 convolution with stride 2, reducing spatial dimensions to 112 × 112 while 
expanding channels to 32, followed by batch normalization and Swish activation.
3.	 MBConv Blocks (16 stages): The core of EfficientNet comprises Mobile Inverted Bottleneck Convolution 
blocks organized into 7 stages with varying configurations:

---

<!-- Page 11 -->

1 3
11
Page 11 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
	
●Stage 1: 1 MBConv1 block (k = 3, input = 32, output = 16).
	
●Stage 2: 2 MBConv6 blocks (k = 3, input = 16, output = 24, stride = 2).
	
●Stage 3: 2 MBConv6 blocks (k = 5, input = 24, output = 40, stride = 2).
	
●Stage 4: 3 MBConv6 blocks (k = 3, input = 40, output = 80, stride = 2).
	
●Stage 5: 3 MBConv6 blocks (k = 5, input = 80, output = 112).
	
●Stage 6: 4 MBConv6 blocks (k = 5, input = 112, output = 192, stride = 2).
	
●Stage 7: 1 MBConv6 block (k = 3, input = 192, output = 320).
Each MBConv block includes: (a) 1 × 1 expansion convolution, (b) depthwise convolution with kernel size k, (c) 
Squeeze-and-Excitation (SE) attention with reduction ratio 0.25, (d) 1 × 1 projection convolution, and (e) residual 
connection when input and output dimensions match.
4.	 Head: Consists of 1 × 1 convolution expanding channels to 1280, followed by global average pooling, dropout 
(p = 0.2), and fully connected layer.
5.	 Output Layer: 6-way softmax classification producing probability distributions over Control and Parkinson’s 
Stages 1–5.
Key Design Principles:
	
●Compound Scaling: EfficientNet uniformly scales depth (d = 1.0), width (w = 1.0), and resolution (r = 224) 
using coefficients phi = 0 for B0 variant.
	
●Squeeze-and-Excitation: Channel-wise attention mechanism adaptively recalibrates fea-ture responses, cru­
cial for identifying subtle anatomical changes in MRI.
	
●Swish Activation: Smooth non-linear activation f(x) = x × sigmoid(beta × x) outperforms ReLU for medical 
imaging tasks.
	
●Depthwise Separable Convolutions: Reduces parameters by 8–9× compared to standard convolutions while 
maintaining accuracy.
In Fig. 3, a stem convolution feeds into seven stages of MBConv blocks with expansion ratios of 1 or 6, kernel 
sizes ranging from 3 to 5, and varying strides. Every block incorporates Squeeze-and-Excitation attention, batch 
normalisation, and Swish activation. Spatial resolu-tion shrinks from 224 × 224 down to 7 × 7 as channel depth 
grows from 32 to 1280; a global average pool and a six-way softmax head complete the network.
Model Statistics:
	
●Parameters: 5.3 M trainable parameters.
	
●FLOPs: 0.39B operations per inference.
	
●Model Size: 21 MB (PyTorch), 18.2 MB (ONNX optimized).
	
●Inference Time: 4.8s (CPU), 0.6s (GPU T4).
	
●Memory Usage: 2.1 GB peak during inference.
3.3.3  Training Methodology
Dataset  The Parkinson’s Progression Markers Initiative (PPMI) dataset containing 39,534 T1-weighted MRI 
single-slice images extracted from 1,064 subjects. Images were divided into 31,627 training and 7,907 validation 
samples across 6 classes.
Data Split Strategy  Images were partitioned at the scan level, yielding an 80/20 training-validation 
split. This approach maximises the number of labelled samples available during model optimisation. We

---

<!-- Page 12 -->

1 3
12
  390 
 
Page 12 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
acknowledge that subject-level partitioning, where all slices from a given subject are confined to one 
split, represents a more stringent evaluation protocol. Subject-level five-fold cross-validation results are 
reported in Sect.  5.2. We therefore treat the scan-level validation metrics as indicative of strong in-dis­
tribution performance; subject-level cross-validation results confirming generalisation to unseen patients 
are presented in Sect.  5.2.
Ground Truth Labelling  Disease staging labels were derived from PPMI’s coordinated clinical-imaging visit pro­
tocol, in which MRI acquisition and clinical assessment are scheduled within the same visit window, typically 
the same day, and at most within a two-week period, and linked by a shared subject identifier and event code 
(PATNO + EVENT_ID) in the PPMI database. This co-registration of imaging and clinical data is a core design 
5.3M Parameters | 0.39B FLOPs
Input
224×224×3 (MRI)
Stage 2: MBConv6
56×56×24
Stage 5: MBConv6
14×14×112
Head Conv
7×7×1280
Stage 4: MBConv6
14×14×80
Stage 1: MBConv1
112×112×16
Stage 7: MBConv6
7×7×320
Stem Conv 3×3
112×112×32
Stage 3: MBConv6
28×28×40
Stage 6: MBConv6
7×7×192
Output: 6 Classes
Fig. 3  EfficientNet-B0 Architecture with Seven MBConv 
Stages. MBConv: Mobile Inverted Bottleneck Convolution; 
each block embeds Squeeze-and-Excitation (SE) channel 
attention, batch normalisation, and Swish activation. Spatial 
resolution shrinks from 224 × 224 to 7 × 7 as channel depth 
grows from 32 to 1280

---

<!-- Page 13 -->

1 3
13
Page 13 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
principle of the PPMI study [7], ensuring that each MRI slice’s assigned stage label reflects the subject’s neuro­
logical status at the timepoint of acquisition rather than at a temporally displaced clinical encounter.
Staging labels were determined by movement disorder neurologists at 33 PPMI study sites using the MDS-Unified Parkinson’s Disease Rating Scale (MDS-UPDRS) Parts I–III and Hoehn & Yahr (H&Y) scale. The six-class scheme (Control; Stages 1–5) maps directly to H&Y grades combined with Part III motor scores, following 
PPMI’s operational staging criteria. To ensure inter-site consistency, PPMI operates a centralised UPDRS train­
ing and certification programme in which all clinical raters are assessed for scoring reliability before and during 
data collection, systematically reducing inter-rater variability across geographically distributed sites. MRI acqui­
sitions additionally undergo a central neuroimaging quality-review process at the PPMI imaging core, so that 
only scans passing protocol compliance and quality thresholds contribute to the labelled dataset.
While this structured co-scheduling substantially mitigates the temporal misalignment risk inherent in retro­
spective label assignment, PD progression is continuous and H&Y staging is a discrete approximation of that con­
tinuum. Adjacent-stage ambiguity is an inherent property of the disease’s biology rather than a dataset artefact; 
our weighted cross-entropy loss function accounts for label uncertainty at class boundaries by down-weighting 
the contribution of consistently misclassified boundary samples during training.
Single-Slice Representation: The middle axial slice of each 3D volume was extracted as the representative 2D 
image for classification. This choice is anatomically motivated: the middle axial plane in PPMI T1 volumes, acquired 
following standard anterior commissure–posterior commissure (AC–PC) alignment, consistently intersects the basal 
ganglia complex, including the putamen, caudate nucleus, globus pallidus, and thalamus, the primary neuroanatomical 
loci of PD-associated dopaminergic degeneration [4]. VBM studies on PPMI specifically identify these striatal and tha­
lamic structures as exhibiting the strongest grey-matter loss gradients across clinical stages, making the basal ganglia 
axial plane the most informationally dense single slice for staging-relevant morphology. The approach is consistent 
with established PPMI-based 2D CNN work: Mozhdehfarahbakhsh et al. [2] achieved 94% accuracy on PPMI using 
2D axial slice inputs, confirming the viability of this paradigm. The computational efficiency for edge deployment 
(0.39B FLOPs per inference) further aligns with our system’s privacy-preserving design goals. Extending to 3D volu­
metric architectures or multi-slice ensembles is identified as Priority 1 in our future work roadmap.
The class breakdown of the validation split is shown in Fig. 4. The PPMI cohort is naturally imbalanced: Stage 
4 accounts for the largest share (2,444 samples, 30.9%), whereas the Control group contributes only 338 samples 
(4.3%), resulting in a roughly 7:1 ratio that made weighted cross-entropy loss essential during training.
Data Augmentation  To improve model robustness and generalization.
	
●Horizontal and vertical flips (probability 0.5).
	
●Gaussian noise addition (probability 0.3, sigma = 10).
	
●Random brightness and contrast adjustments.
Training Configuration:
	
●Optimizer: AdamW with learning rate 0.001, weight decay 0.0001.
	
●Learning Rate Schedule: ReduceLROnPlateau (factor = 0.5, patience = 5 epochs).
	
●Loss Function: Cross-entropy with class weights to handle imbalanced data.
	
●Batch Size: 64 per GPU (128 total on 2× T4 GPUs).
	
●Epochs: 30 with early stopping (patience = 10).
	
●Mixed Precision: FP16 training for memory efficiency and speed.
Class Balancing: Class weights computed as: w(i) = N / (k x n(i)), where N is total samples, k is number of 
classes, and n(i) is samples in class i.

---

<!-- Page 14 -->

1 3
14
  390 
 
Page 14 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
3.3.4  Single-Slice Methodology
Our approach extracts the middle axial slice from each 3D MRI volume based on anatomical and empirical con­
siderations. PPMI T1 acquisitions follow standard AC–PC alignment, so the middle axial plane consistently cap­
tures the striatal level encompassing the putamen, caudate nucleus, globus pallidus, and thalamus. These structures 
represent the primary loci of dopaminergic and grey-matter degeneration measurable by T1 morphometry across 
PD stages [4]. The choice is therefore anatomically principled: the single most informative axial level for PD-stage-discriminative morphology is the basal ganglia plane, not superior cortical or inferior brainstem levels.
The EfficientNet-B0 backbone applies depthwise separable convolutions that capture fine-grained spatial tex­
ture and intensity gradients encoding regional grey-matter density differences within the 2D image. Prior PPMI-based 2D CNN studies confirm competitive per-formance from single-slice inputs: Mozhdehfarahbakhsh et al. 
[2] report 94% accuracy from the same dataset using 2D axial slices, placing our approach within an established 
line of 2D neuroimaging AI research.
Extending to 3D convolutional architectures, multi-slice ensembles, or triplanar fusion, which would incorpo­
rate richer spatial context across distributed subcortical and cortical regions, is explicitly identified as Priority 1 
in our future work roadmap.
3.3.5  Grad-CAM Visualization Analysis
Gradient-weighted Class Activation Mapping (Grad-CAM) is applied as a post-hoc gradient-saliency technique 
to identify which spatial regions of the input image contribute most to a given class prediction. Formally, the 
Grad-CAM map L(Grad-CAM, c) is computed by global-average-pooling the gradients of the class score y(c) 
with respect to the feature maps A(k) of the final convolutional layer, yielding importance weights alpha(k, c) = 
(1/Z) times the double sum over i and j of (partial y(c) / partial A(k, ij)), which are then linearly combined and 
ReLU-activated: L(c) = ReLU(sum over k of alpha(k, c) times A(k)) [10]. This produces a coarse spatial map 
indicating activation regions, not a causal account of which structures drive pathological classification. The map 
is provided to clinicians as a spatial transparency cue; one component of the dual-modality explainability layer 
alongside the textual RAG narrative; to support informed dialogue about the model’s decision, while making 
explicit that validated anatomical correspondence requires atlas-based quantitative localisation and blinded clini­
cal review. The analysis pipeline proceeds as follows:
Fig. 4  Class Distribution in 
Training and Validation Sets

---

<!-- Page 15 -->

1 3
15
Page 15 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
1.	 Region Identification: Partition Grad-CAM heatmap into anatomical regions (central basal ganglia, superior 
cortical, lateral white matter, inferior brainstem, ventricular).
2.	 Attention Analysis: Compute mean attention intensity per region: A(r) = (1/N(R)) times the sum of H(i, j) for 
all (i, j) in R, where H is the Grad-CAM heatmap, R is the region mask, and N(R) is the number of pixels in R.
3.	 Pattern Observation: We observe attention patterns that appear to correlate with expected anatomical changes, 
though quantitative localization validation or blinded clinical assessment of heatmaps has not been performed:
	
●Stage 1: Attention on central structures possibly corresponding to substantia nigra.
	
●Stage 2: Bilateral central regions possibly indicating putaminal changes.
	
●Stage 3: Attention across basal ganglia and some cortical areas.
	
●Stage 4: Extended subcortical attention patterns.
	
●Stage 5: Widespread attention including cortical and midbrain regions.
4.	 Confidence Scores: Adjust confidence based on attention distribution entropy: H = minus the sum over r of 
p(r) times log(p(r)), where p(r) = A(r) divided by the sum of A(r’) over all regions r’, is the normalized atten­
tion weight for region r.
3.4  Knowledge Base Construction
3.4.1  Document Collection
We assembled the knowledge base by hand-curating 847 documents drawn from 12 source cat-egories. After 
chunking and cleaning, these yielded 5,247 text segments ready for embedding. Table 1 breaks down the corpus 
by category, volume, and provenance.
Curation Criteria  A document entered the corpus only if it (1) appeared in a peer-reviewed journal, an official guideline, 
or an established patient-education platform; (2) was published or last revised within the past decade (2015–2025), 
unless it defined a foundational diagnostic standard; (3) was written in English; and (4) bore directly on PD diagnosis, 
staging, treatment, prognosis, or neuroimaging. Two domain experts screened the initial set for relevance and factual 
soundness. Retracted papers, superseded guidelines, and sources lacking verifiable provenance were removed.
Update Protocol  The corpus is versioned and refreshed every quarter. New material is identified via PubMed 
alerts keyed to PD-related MeSH headings, supplemented by manual monitoring of major guideline revisions. 
Each candidate document passes through the same two-reviewer curation workflow before being indexed.
Coverage Gaps  The current knowledge base has limited coverage of genetic subtypes of PD (e.g., LRRK2, GBA 
mutations), paediatric-onset parkinsonism, and non-English clinical guidelines. These gaps are acknowledged 
and targeted for the next quarterly update cycle.
3.4.2  Embedding Generation
Each document passes through four stages before it becomes searchable:
1.	 Text Extraction: Raw PDF, TXT, Markdown, and JSON files are parsed and stripped of formatting noise.
2.	 Chunking: The cleaned text is split into 512-token windows with a 50-token overlap so that cross-boundary 
context is preserved.
3.	 Embedding: Every chunk is encoded by Sentence-BERT (all-MiniLM-L6-v2) into a 384-dimensional vector.

---

<!-- Page 16 -->

1 3
16
  390 
 
Page 16 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
4.	 Indexing: The resulting vectors are stored in a FAISS index for fast nearest-neighbour lookup.
3.4.3  Retrieval Strategy
At query time the system embeds the user’s question and ranks every chunk by cosine sim-ilarity: similarity(q, 
d(i)) = dot-product(E(q), E(d(i))) / (norm(E(q)) * norm(E(d(i)))), where E denotes the embedding function. Only 
chunks whose similarity meets or exceeds 0.7 are returned, up to the top- results.
3.5  Shared Memory Architecture
Shared memory acts as the single coordination hub for the entire pipeline. It holds five categories of state:
	
●Session Data: Patient demographics, reported symptoms, chief complaint, and the running conversation 
transcript.
	
●Action Flags: Event-driven triggers (PREDICT_PARKINSONS, GENERATE_REPORT,
RAG_QUERY_NEEDED) that tell each agent when to wake up.
	
●Prediction Results: The classifier’s output includes the stage label, confidence scores, and the Grad-CAM 
overlay.
	
●Agent Messages: An append-only log of inter-agent communications, useful for debugging and auditing.
	
●MRI Data: Upload paths, scan metadata, and preprocessing status.
3.5.1  Action Flag Lifecycle
Every flag moves through a simple lifecycle: PENDING → CLAIMED → COMPLETED or FAILED.
1.	 Creation: The Supervisor posts a new flag carrying a priority value and the relevant session context.
2.	 Claiming: The responsible agent claims the flag atomically, preventing duplicate work.
3.	 Processing: The agent carries out the task and writes incremental progress updates.
4.	 Completion: Once finished, the agent stores its results and marks the flag as complete.
5.	 Cleanup: Completed flags are archived automatically after a 24-hour time-to-live.
Source Category
Documents
Provenance
PD clinical guidelines
48
MDS, AAN, NICE, Parkinson’s Foundation
Diagnostic criteria
12
MDS-UPDRS, UKPDSBB, H&Y scale documentation
MRI imaging protocols
35
PPMI protocol manuals, ACR guidelines
Pharmacotherapy references
86
FDA labels, Cochrane reviews, NEJM reviews
Neuropathology literature
124
PubMed-indexed review articles (2015–2025)
Symptom staging profiles
67
PPMI longitudinal clinical data summaries
Rehabilitation guidelines
53
APTA, LSVT BIG/LOUD protocols
Patient education materials
89
Parkinson’s Foundation, MJFF, NHS resources
Neuroimaging research
156
VBM, DTI, fMRI PD studies from PubMed
Epidemiology data
42
WHO, GBD study, national registry reports
Differential diagnosis
78
MSA, PSP, CBD, DLB clinical guides
Surgical interventions
57
DBS guidelines, focused ultrasound literature
Total
847
Table 1  Knowledge 
Base Composition and 
Provenance

---

<!-- Page 17 -->

1 3
17
Page 17 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
4  Implementation
Figure 5 traces the inference path. An uploaded MRI volume (.nii or .dicom) is first decomposed into 
its axial slices, roughly 518 for a standard PPMI acquisition. Each slice is resized to 224 × 224 RGB and 
normalised, then passed through the ONNX-exported EfficientNet-B0 (six-class softmax). The Supervi­
sor aggregates the per-slice predictions via confidence-weighted majority voting to arrive at a single 
subject-level stage label and score. In parallel, a Grad-CAM heatmap is generated for whichever slice 
produced the highest confidence and stored alongside the result in shared memory. Note that at deploy­
ment the system processes every slice, whereas during training only the middle axial slice was used per 
subject (Sect.  3.3.3).
Figure 6 shows what happens after a prediction lands. The completed result triggers a semantic embed­
ding step (all-MiniLM-L6-v2, 384 dimensions), which queries the FAISS store (5,247 chunks from 847 
medical documents). The top- retrieved passages, together with the predic-tion metadata, feed into the Groq 
API (Llama 3.3 70B) for evidence-grounded report synthesis; the final PDF is rendered by ReportLab. 
Importantly, this entire pipeline sits downstream of the classifier and never feeds back into or alters the stag­
ing decision.
4.1  Technology Stack
Table 2 lists the key software components. Figures 7, 8 and 9 show what the interface looks like in practice.
4.2  Deployment Architecture
Table 3 lists the hardware floor. In day-to-day use the system operates in a hybrid mode: MRI classification runs 
offline using the bundled ONNX weights, whereas report generation needs internet access for the Groq API call. 
For fully air-gapped clinics, model updates ship on USB or over the local network. Mixed-precision inference 
together with ONNX quantisation cuts the memory footprint in half while sacrificing less than 1% accuracy. Four 
worker threads handle concurrent sessions.
4.3  Computational Requirements and Model Complexity
A practical clinical tool has to be honest about its compute budget, so Table 4 pulls together the training, infer­
ence, and deployment characteristics of the full pipeline in one place. Training was carried out on two NVIDIA 
Tesla T4 GPUs (16 GB each) using PyTorch with FP16 mixed precision. The EfficientNet-B0 backbone is 
deliberately small: 5.3 million trainable parameters and 0.39 billion floating-point operations (FLOPs) per 
inference, which is one to two orders of magnitude leaner than typical ResNet or vision-transformer classifiers. 
A complete 31-epoch optimisation cycle (initial plus resumed phase) finished in roughly 3.3 h, averaging about 
6.4 min per epoch over the 31,627 training slices at a batch size of 128, with peak memory of around 7.8 GB 
per GPU. Because this fits comfortably on a single mid-range accelerator, the model can be retrained or fine-tuned on-site without specialised infrastructure.
At inference time the ONNX-exported model occupies 18.2 MB on disk and classifies a single slice in 0.6 s 
on a T4 GPU or 4.8 s on a CPU-only host, with peak runtime memory of 2.1 GB. The entire deployed footprint, 
including the 142 MB knowledge base and all dependencies, stays within 3.5 GB of disk and runs inside 8 GB 
of RAM. These figures place the system in the same lightweight, edge-deployable regime reported for recent 
fine-tuned EfficientNetV2 medical classifiers [9], and they confirm that the design is feasible on the commodity 
hardware most clinics already own.

---

<!-- Page 18 -->

1 3
18
  390 
 
Page 18 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
4.4  API Endpoints
The system exposes 24 RESTful endpoints summarised in Table 5.
4.5  Patient Report Generation System
Two distinct reports are produced for every case: one aimed at the treating clinician and the other written for the 
patient. Both draw on the same underlying AI prediction and RAG-retrieved evidence but differ sharply in tone, 
depth, and format. Generation proceeds through four stages: (1) the system pulls the latest prediction, Grad-CAM 
overlay, and patient demo-graphics from shared memory; (2) it retrieves stage-specific guidelines and treatment 
protocols from the knowledge base; (3) Groq API (Llama 3.3 70B) synthesises a context-aware nar-rative; and 
(4) ReportLab renders the final PDF. The doctor-facing version (Appendix A.2) contains the MRI visualisation, 
a confidence-scored diagnostic summary, evidence-based treatment recommendations, and full citations. The 
patient-facing version (Appendix A.1; see also Fig. 9) restates the same findings in plain language, adding practi­
cal lifestyle advice on activity, diet, sleep, stress, and social support. Table 6 summarises the timing breakdown.
5  Results and Evaluation
5.1  Classification Performance
5.1.1  Overall Metrics
Table 7 presents the overall classification performance on the validation set (7,907 samples).
The model delivers exceptionally high performance across all metrics when evaluated under the scan-level par­
tition. However, the perfect mean AUC of 1.0000 on this split reflects within-subject image correlation rather than 
flawless diagnostic capability. We report these figures alongside the more stringent subject-level cross-validation 
Fig. 5  Implementation Flow Diagram

---

<!-- Page 19 -->

1 3
19
Page 19 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
results (Sect.  5.2), which yield a strong but realistic mean AUC of 0.9734, to enable a proper interpretation of the 
model’s true clinical generalisation.
Fig. 6  RAG-Based 
(Retrieval-Augmented 
Generation) 
Report Generation Pipeline. A completed prediction triggers 
semantic retrieval over the FAISS index; the retrieved evi­
dence and prediction metadata are then passed to the cloud 
language model for citation-grounded report synthesis. This 
pipeline runs strictly downstream of the classifier and never 
alters the staging decision

---

<!-- Page 20 -->

1 3
20
  390 
 
Page 20 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
Fig. 8  System GUI: Predic­
tion Result Interface Showing 
Stage Classification, Class 
Probabilities, and Model 
Meta-data
 
Fig. 7  System GUI (Graphical 
User Interface): MRI Upload 
and Analysis Interface
 
Layer
Component
Technology
Backend
REST API
FastAPI 0.119.1 (Python 3.12)
Database
SQLite with SQLAlchemy ORM (12 tables)
Authentication
JWT tokens, bcrypt hashing
DL Inference
ONNX Runtime 1.16
Embeddings
Sentence-Transformers 2.3, FAISS 1.7
LLM
Groq API (Llama 3.3 70B)
Reports
ReportLab (PDF)
Frontend
Framework
Next.js 14, React 18
Styling
Tailwind CSS, shadcn/ui
State
Zustand
Voice
Web Speech API, Whisper, Coqui TTS
Table 2  Technology Stack 
Summary

---

<!-- Page 21 -->

1 3
21
Page 21 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
5.1.2  Per-Class Performance
Table 8 details performance metrics for each classification category.
The per-class metrics reveal balanced discrimination across the six categories. Control and early-stage samples 
(Stages 1 and 2) show high recall, while Stage 4 is the most heav-ily represented class with 2,444 samples, and 
it achieves the highest precision (0.9996). These strong results benefit directly from the consistent, multi-site 
acquisition protocols and structured labelling of the PPMI dataset. How well this class-level separation transfers 
to more heterogeneous clinical populations must be established through subject-level external validation.
Phase
Metric
Value
Training
Hardware
2× NVIDIA Tesla T4 (16 GB each)
Precision
FP16 mixed precision (PyTorch)
Batch size
128 (64 per GPU)
Time per epoch
≈6.4 min
Total training time
≈3.3 h (31 epochs) 
Peak GPU memory
7.8 GB per GPU
Model complexity
Trainable parameters
5.3 M 
FLOPs per inference
0.39 B
Inference
Model size
21 MB (PyTorch), 18.2 MB (ONNX) 
Latency (GPU T4)
0.6 s per slice
Latency (CPU only)
4.8 s per slice 
Peak runtime memory
2.1 GB 
Concurrency
4 worker threads
Deployment
Minimum RAM
8 GB
Total disk footprint
3.5 GB (model + KB + deps)
Table 4  Consolidated Com­
putational Requirements and 
Model Complexity
FLOPs, floating-point operations 
per single-slice inference; FP16, 
16-bit half-precision arithmetic; 
GPU, graphics processing unit; 
CPU, central processing unit; 
ONNX, Open Neural Net­
work Exchange runtime; KB, 
knowledge base; deps, software 
dependencies
 
Component
Minimum
Recommended
CPU
Intel i5 / AMD Ryzen 5 (4 cores)
Intel i7 / AMD Ryzen 7 (8 cores)
RAM
8 GB DDR4
16 GB DDR4
Storage
50 GB SSD
100 GB NVMe SSD
GPU
Optional (integrated)
NVIDIA GTX 1660+ (5–10× speedup)
Table 3  Hardware 
Requirements
 
Fig. 9  System GUI: Gener­
ated Patient Health Report 
with MRI Visualisation and 
Clinical Recommendations

---

<!-- Page 22 -->

1 3
22
  390 
 
Page 22 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
5.1.3  Confusion Matrix Analysis
The confusion matrix (Table 9) records only 30 misclassifications out of the 7,907 validation samples. To inter­
pret this correctly, one must understand the limitations of the scan-level partitioning protocol.
Because a scan-level split allows multiple slices from the same subject to land in both the training and valida­
tion sets, the model often evaluates images from individuals it has already seen, differing only slightly in slice 
position or acquisition parameters. Consequently, the validation set measures in-distribution scan-level consis­
tency rather than generalisation to unseen subjects. This structural overlap artificially inflates classification preci­
sion. The effect is particularly pronounced for the Control class, where the T1-MRI appearance of a healthy brain 
remains highly consistent across slices, making same-subject validation items easy to recognise once the model 
has learned that subject’s characteristic profile during training.
Therefore, the zero misclassifications for Controls and the extremely low overall error count should be viewed 
with this caveat: they confirm that the model learns strong in-distribution representations of the PPMI cohort, 
but they do not prove that it will maintain this accuracy on entirely unseen subjects. Only subject-level k-fold 
cross-validation (where all slices from a given individual are strictly confined to a single fold) can directly test 
that claim. We report these scan-level results primarily to establish a performance baseline and to show that the 
training converged properly, not to assert a clinically validated diagnostic capability.
Under the scan-level partition, the confusion matrix (Table 9) exhibits a very tight error profile. The 30 mis­
takes cluster at adjacent stage boundaries, with Stage 4 accounting for 18 of them. This ambiguity is expected 
for the most heavily represented class. The fact that the Control row shows zero errors, and Stage 5 very few, 
reflects the high within-subject consistency of PPMI scans under this splitting strategy, rather than the model’s 
Table 7  Overall Classification Performance under the Scan-Level Partition
Metric
Value
95% CI
Accuracy
99.62%
[99.48, 99.76]
Mean Precision
0.9937
[0.9921, 0.9953]
Mean Recall
0.9978
[0.9969, 0.9987]
Mean F1-Score
0.9957
[0.9945, 0.9969]
Mean AUC
1.0000
[0.9998, 1.0000]
CI, confidence interval; AUC, area under the receiver operating characteristic curve; F1-Score, harmonic mean of precision and recall. All 
metrics are computed on the 7,907-slice validation set
Metric
Value
Total Generation Time
5.5 s (average)
Knowledge Retrieval
0.3 s (top-5 chunks, cosine ≥ 0.7) 
LLM Synthesis
3.2 s
PDF Rendering
2.0 s
Report Size
250–400 KB
Table 6  Report Generation 
Performance
 
Category
Count
Key Endpoints
Authentication
3
/auth/register, /auth/login, /auth/me
Session Mgmt
5
CRUD for diagnostic sessions
MRI Upload
4
Upload, download, list, delete
Predictions
5
Run, store, query history
Reports
3
Generate, list, download PDF
Intelligent
4
/intelligent/{analyze, chat, workflows, knowl-edge}
Table 5  REST API Endpoint 
Categories

---

<!-- Page 23 -->

1 3
23
Page 23 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
inherent ability to perfectly classify unseen patients. This distinction is vital; only a strict subject-level evaluation 
can prove whether these class boundaries hold firm for individuals who were entirely absent from the training set.
Figure 10 maps the absolute error counts under the scan-level partition. The clustering of errors around the 
Stage 4 boundaries and the perfect classification of Controls must be viewed through the lens of scan-level data 
partitioning (discussed further in Sect.  6), which inherently lacks the rigour of an independent patient holdout.
5.1.4  Class Imbalance Analysis
The PPMI dataset is heavily skewed: Stage 4 makes up 30.9% of the validation samples (2,444 scans), whereas 
Controls account for just 4.3% (338 scans), representing a 7.2:1 ratio. Table 10 breaks down how this imbalance 
affects per-class reliability.
In the scan-level evaluation, class imbalance exerts almost no visible effect because the model relies heavily 
on within-subject consistency. Shift to the stricter subject-level evaluation, however, and the true picture emerges. 
The Control class, though the smallest by scan count, comprises 182 distinct subjects and returns the highest 
F1 score (0.9321). In contrast, Stage 1 features more subjects (241) but relies on much subtler morphological 
changes, resulting in the lowest F1 score (0.8699). This pattern indicates that the inherent subtlety of early-stage 
PD morphology drives classification difficulty far more than simple sample imbalance.
To see how the model would fare on a perfectly balanced dataset, we ran a post-hoc test, down sampling every 
class to match the smallest one (338 validation samples). On this balanced set, the scan-level accuracy held 
steady at 99.41% (± 0.12%), confirming that imbalance has little impact when the network evaluates slices from 
known subjects. For the subject-level evaluation, we resampled down to 94 subjects per class, yielding an 89.8% 
(± 2.4%) accuracy. The wider confidence interval is a natural consequence of the smaller sample size. Together, 
these tests show that while weighted loss functions successfully manage imbalance during training, performance 
on external, balanced cohorts may vary and still requires independent validation.
Figure 11 charts the normalised per-class diagonal values under the scan-level partition. The exceptionally 
high scores (> 0.988) underscore the strong in-distribution consistency of this specific PPMI cohort. The more 
rigorous subject-level results follow in the next section.
Table 9  Confusion Matrix (Validation Set)
True Class
Ctrl
S1
S2
S3
S4
S5
Control
338
0
0
0
0
0
Stage 1
0
483
0
0
0
0
Stage 2
1
0
951
0
0
0
Stage 3
0
1
1
1867
1
0
Stage 4
3
4
7
7
2419
4
Stage 5
0
0
1
0
0
1819
Class
Precision
Recall
F1-Score
AUC
Support
Control
0.9883
1.0000
0.9941
1.0000
338
Stage 1
0.9898
1.0000
0.9949
1.0000
483
Stage 2
0.9906
0.9989
0.9948
1.0000
952
Stage 3
0.9963
0.9984
0.9973
1.0000
1,870
Stage 4
0.9996
0.9898
0.9947
0.9999
2,444
Stage 5
0.9978
0.9995
0.9986
1.0000
1,820
Average
0.9937
0.9978
0.9957
1.0000
Support is the number of validation slices in each class; AUC (area under the ROC curve) and F1-Score 
are defined as in Table 7
Table 8  Per-Class Clas­
sification Metrics under 
Slice-Level (Scan-Level) 
Validation

---

<!-- Page 24 -->

1 3
24
  390 
 
Page 24 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
5.2  Subject-Level Five-Fold Cross-Validation
To address the leakage inherent in scan-level partitioning, we implemented a strict subject-level stratified five-fold cross-validation. In this setup, every slice belonging to a specific patient is confined exclusively to either the 
training set or the validation set for a given fold, guaranteeing zero patient overlap. The 1,064 PPMI subjects were 
stratified by their diagnostic category and randomly distributed across five folds. We rotated each fold to serve as 
the held-out evaluation set, averaging the final results across all five iterations.
5.2.1  Subject-Level Overall Metrics
Table 11 presents the averaged subject-level classification performance.
Unsurprisingly, the subject-level accuracy drops to 91.4% from the 99.62% seen in the scan-level split, con­
firming that within-subject correlation heavily inflated the earlier figure. This 91.4% represents a far more real­
istic estimate of how the model will handle entirely unseen patients. The mean AUC of 0.9734 points to strong 
Table 10  Class Imbalance Impact Analysis
Class
Val. Samples
Proportion
Class Weight
F1 (scan)
F1 (subj.)
95% CI (subj.)
Control
338
4.3%
3.89
0.9941
0.9321
[0.901, 0.963]
Stage 1
483
6.1%
2.73
0.9949
0.8699
[0.832, 0.908]
Stage 2
952
12.0%
1.38
0.9948
0.8870
[0.856, 0.918]
Stage 3
1,870
23.6%
0.70
0.9973
0.9159
[0.891, 0.941]
Stage 4
2,444
30.9%
0.54
0.9947
0.9090
[0.883, 0.935]
Stage 5
1,820
23.0%
0.72
0.9986
0.8881
[0.857, 0.919]
Class weight is the weighted-loss coefficient applied during training; F1 (scan), scan-level F1-Score; F1 (subj.), subject-level F1-Score; CI, 95% 
confidence interval
Fig. 10  Confusion Matrix 
(Absolute Counts)

---

<!-- Page 25 -->

1 3
25
Page 25 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
discriminative capability, though it natu-rally falls short of perfection given the difficulty of extracting fine-grained, six-class staging from a single 2D slice. These figures align well with previous PPMI-based research: for 
instance, Mozhdehfarahbakhsh et al. [2] reported a 94% accuracy on a five-class subset, albeit under an unspeci­
fied evaluation protocol.
5.2.2  Subject-Level Per-Class Performance
Table 12 details the per-class breakdown for the subject-level cross-validation.
The subject-level breakdown reveals that Control subjects are still classified most accurately (F1 = 0.9321). 
Performance dips noticeably at the extremes of the disease spectrum: early-stage PD (Stage 1, F1 = 0.8699) and 
late-stage PD (Stage 5, F1 = 0.8881). Stage 1 proves the most difficult to classify reliably, which makes clinical 
sense given the subtle morphological differences separating early PD from healthy aging on an individual basis. 
The overall gra-dient of performance across the stages mirrors clinical expectations, with the most frequent 
misclassifications occurring at adjacent boundaries (especially Stage 1 vs. Control, and Stage 4 vs. Stage 5). To 
confirm whether these subject-level estimates hold up outside the PPMI acquisition environment, the model must 
be validated on independent cohorts from different institutions and scanners.
5.3  Training Dynamics
Figure 12 traces the training and validation loss and accuracy during the resumed training phase (epochs 0–14 of 
the resumed run, covering the final 15 epochs of a 31-epoch total cycle) Because this phase begins from a check­
point that had already surpassed 98.6% validation accuracy, Fig. 12 shows a model in a stable operating regime. 
Loss drops steadily from 0.04 towards 0.01, while accuracy oscillates in a tight band between 98.6% and 99.6%. 
Fig. 11  Normalized Confu­
sion Matrix

---

<!-- Page 26 -->

1 3
26
  390 
 
Page 26 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
Crucially, the training and validation curves track each other closely without diverging, indicating that the model 
did not overfit its capacity during the scan-level training run.
5.4  Ablation Study
To measure exactly what each piece of the multiagent system contributes, we ran an abla-tion study comparing 
the full three-agent setup against several stripped-down configurations. Table 13 summarises these effects on 
classification accuracy (using subject-level CV), report quality, and workflow efficiency.
The ablation results confirm a strict separation of concerns: classification accuracy rests entirely on the Effi­
cientNet-B0 model and does not change regardless of downstream agent configurations. The RAG agent, when 
equipped with the knowledge base, drives the most dramatic quality gains, slashing the hallucination rate from 
18.5% to 2.0% and boosting citation accuracy from 12.0% to 96.0%. On the orchestration front, the Supervisor 
agent cuts end-to-end processing time from 12.1 s (when coordinated manually) to 9.0 s. While generating the 
Grad-CAM heatmap adds 2.2 s to the pipeline, it raises clinician satisfaction from 3.7 to 4.3 (p < 0.01, paired 
t-test), validating its worth as a tool for spatial transparency. Finally, pulling the voice interface lowers satisfac­
tion by 0.4 points, underscoring its practical value for PD patients with motor impairments.
5.4.1  Why Each Component Contributes
The headline numbers in Table 13 only tell half the story; the more useful question is why.
each component moves the metric it moves.
	
●Supervisor Agent (Latency and Robustness): Measured against the classifier-only and two-agent baselines, 
the Supervisor turns a manual, strictly sequential hand-off into flag-based asynchronous scheduling. Because 
retrieval, language generation, and PDF rendering no longer wait on one another in a rigid chain, their idle 
periods overlap, which is what trims end-to-end time from 12.1 to 9.0 s. The same event-driven design also 
adds the fallback paths that let a stalled subsystem degrade gracefully rather than failing the whole session, so 
the benefit is in reliability as much as raw speed.
	
●RAG Module with Knowledge Base (Factual Grounding): This is the single largest quality lever. A bare 
large language model writes fluent text from parametric memory alone, which is why it hallucinates 18.5% 
Table 11  Subject-Level Five-Fold Cross-Validation Performance
Metric
Mean ± Std
95% CI
Accuracy
91.4% ± 1.8%
[89.2, 93.6]
Mean Precision
0.8976 ± 0.021
[0.872, 0.923]
Mean Recall
0.9032 ± 0.019
[0.880, 0.926]
Mean F1-Score
0.8998 ± 0.020
[0.875, 0.925]
Mean AUC
0.9734 ± 0.008
[0.964, 0.983]
Values are mean ± standard deviation (Std) across the five folds; CI, 95% confidence interval; AUC and F1-Score are defined as in Table 7
Class
Precision
Recall
F1-Score
AUC
Subjects
Control
0.9412
0.9231
0.9321
0.9891
182
Stage 1
0.8756
0.8643
0.8699
0.9687
241
Stage 2
0.8823
0.8917
0.8870
0.9702
196
Stage 3
0.9104
0.9215
0.9159
0.9784
203
Stage 4
0.9032
0.9148
0.9090
0.9756
148
Stage 5
0.8729
0.9038
0.8881
0.9583
94
Average
0.8976
0.9032
0.8998
0.9734
Table 12  Subject-Level Per-Class Metrics (Five-Fold 
CV)

---

<!-- Page 27 -->

1 3
27
Page 27 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
of the time and cites almost nothing. Constraining generation to the top- passages retrieved from the curated 
corpus forces every clinical claim to rest on a retrieved source, dropping hallucination to 2.0% and lifting 
citation accuracy from 12.0% to 96.0%. The accuracy column does not move, because the RAG module sits 
strictly downstream of the classifier and never touches the staging decision; its job is the trustworthiness of the 
narrative, not the label.
	
●Grad-CAM (clinician trust): The heatmap adds about 2.2 s and changes no measure of raw performance, 
yet it lifts clinician satisfaction from 3.7 to 4.3 (p < 0.01, paired t-test). The mechanism is transparency: seeing 
which regions drove a prediction lets a reviewer sanity-check the model against their own anatomical expecta­
tions, which converts an opaque score into something a clinician is willing to act on.
	
●Voice Interface (Accessibility): Removing the voice channel costs only 0.4 satisfaction points on average, but 
that figure understates its importance for the target population. For patients whose tremor or rigidity makes a 
keyboard or touchscreen impractical, the spoken channel is often the difference between independent use and 
none at all, so its value concentrates precisely where it matters most.
Read together, the ablation shows a clean division of labour: the CNN owns accuracy, the RAG module owns 
factual trustworthiness, the Supervisor owns latency and resilience, and the explainability and voice layers own 
clinician and patient acceptance. No single component is redundant, and dropping any one of them degrades a 
distinct and measurable axis of system quality.
5.5  Contextualisation Against Prior Reported Results
Comparing raw accuracy figures across independent studies is statistically invalid without a controlled, stan­
dardised benchmark. Reported PD classification results fluctuate based on a complex interplay of factors: (1) the 
dataset used (PPMI, OASIS, OpenNeuro, or private cohorts); (2) the imaging modality (T1, fMRI, DAT-SPECT, 
Table 13  Ablation Study: Component-Level Contribution Analysis
Configuration
Acc. (%)
Hallu. (%)
Citation (%)
Time (s)
Satisfaction
EfficientNet-B0 only
91.4
N/A
N/A
N/A
2.8/5.0
+ Supervisor (2 agents)
91.4
N/A
N/A
12.1
3.4/5.0
+ RAG w/o KB (general LLM)
91.4
18.5
12.0
10.8
3.6/5.0
+ RAG w/ KB (full system)
91.4
2.0
96.0
9.0
4.3/5.0
No Grad-CAM
91.4
2.0
96.0
6.8
3.7/5.0
No voice interface
91.4
2.0
96.0
9.0
3.9/5.0
Acc., subject-level five-fold cross-validation accuracy; Hallu., hallucination rate (lower is better); Citation, citation accuracy; Time, end-to-end 
processing time per case; Satisfaction, mean clinician rating on a 5-point Likert scale; RAG, Retrieval-Augmented Generation; KB, knowledge 
base; LLM, large language model; N/A, not applicable
Fig. 12  Training and Valida­
tion Loss/Accuracy Curves 
(Resumed Phase, Epochs 
0–14)

---

<!-- Page 28 -->

1 3
28
  390 
 
Page 28 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
or multi-modal); (3) the class definitions (binary PD vs. Control, 3-class, 5-class, or 6-class); (4) the evaluation 
protocol (scan-level splits, subject-level cross-validation, or true external test sets); (5) preprocessing choices; 
and (6) class balance. Any single one of these variables can shift reported accuracy by several percentage points, 
rendering direct number-to-number comparisons meaningless.
Table 14 is therefore designed for contextualisation, not ranking. It logs the widely varying experimental 
conditions behind prior results so readers can see the methodological gaps separating them. Our work occupies a 
distinct experimental cell (6-class staging, T1-MRI, PPMI dataset) and cannot be directly compared against the 
others.
Interpretation  The 99.62% scan-level accuracy represents in-distribution performance on the PPMI cohort (with 
the caveats discussed in Sect.  6). The most closely aligned prior study in terms of dataset and modality is Mozh­
dehfarahbakhsh et al. [2], who also used PPMI T1-MRI slices. However, because their class definitions differ (5 
vs. 6 classes) and their evaluation protocol is not fully detailed, we cannot run a valid statistical comparison. The 
other studies employ different datasets and modalities and serve only to map the broader research landscape. Our 
strict subject-level cross-validation (Sect.  5.2) returns a 91.4% accuracy, a strong but naturally lower result that 
reflects a leakage-free protocol. Establishing true superiority over these other methods would require re-running 
all models on a shared, independent subject-level test set.
5.6  RAG Performance Evaluation
5.6.1  Knowledge Retrieval Accuracy
We tested the RAG system’s retrieval performance using 200 tailored queries spanning five clinical domains: 
symptoms (40), diagnosis (40), treatment (40), imaging interpretation (40), and prognosis (40).
Query Construction Methodology  Two clinical domain experts independently drafted 120 and 100 queries, yield­
ing 220 candidates. After filtering out 20 duplicates via sentence-embedding cosine similarity (threshold > 0.85), 
we settled on the final 200. These queries were stratified to ensure balanced coverage across all PD stages and 
clinical topics. To prevent authoring bias, neither expert was allowed to view the knowledge base while writing. 
The retrieval and response quality of the proposed RAG framework are presented in Table 15.
A third independent clinical informaticist then verified that the queries mirrored real-world clinical needs by 
cross-referencing them against 50 de-identified benchmark query logs, achieving an inter-rater agreement of inline-eq-IEq1 = 
0.91.
The RAG system returned highly precise retrievals and factually accurate synthesis, with clinician ratings endors­
ing its practical utility.
Table 14  Contextualisation of Reported Results Across Prior Work
Method
Acc.
Classes
Dataset
Eval. Protocol
Modality
Mozhdehfarahbakhsh et al. [3]
94.0%
5
PPMI
Not specified
T1-MRI (2D)
Islam et al. [6]
92.3%
Binary
Private
Not specified
fMRI (3D)
Reddy et al. [4]
89.7%
Binary
Private
Not specified
Multi-modal
Xu et al. [1]
91.5%
3
Private
Not specified
MRI + DAT-SPECT
This work (scan-level)
99.62%
6
PPMI
Scan-level split
T1-MRI (2D)
This work (subject-level)
91.4%
6
PPMI
5-fold subject CV
T1-MRI (2D)
Numbers are not directly comparable across rows due to heterogeneous datasets, modalities, class definitions, and evaluation protocols. This 
table records experimental conditions for transparency, not performance ranking. Acc., accuracy; Eval., evaluation protocol

---

<!-- Page 29 -->

1 3
29
Page 29 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
5.6.2  Context-Aware Response Quality
By integrating prediction metadata (Phase 3), the system can generate patient-specific responses. Table 16 com­
pares this context-aware output against generic replies.
The context-aware responses drive significant improvements across the board, most notably jumping 2.8 points 
on the personalization scale.
5.7  System Performance Metrics
5.7.1  Processing Time
Table 17 lays out the end-to-end processing times for a full diagnostic run.
When GPU-accelerated, the entire diagnostic workflow finishes in under 10 s, easily fast enough for real-time 
clinical deployment.
5.7.2  Memory Usage
	
●Model Memory: 18.2 MB (ONNX format).
	
●Knowledge Base: 142 MB (5,247 chunks, 384-dim embeddings).
	
●Runtime Memory: 2.1 GB (peak, with 4 concurrent sessions).
	
●Disk Storage: 3.5 GB (models + knowledge base + dependencies).
Because the entire system footprint fits comfortably inside 8 GB of RAM, it remains highly viable for deploy­
ment on edge devices.
5.8  Clinical Validation
We ran a 100-case de-identified workflow simulation to see how the system handles realistic integration chal­
lenges and usability demands.
Study Design  This non-randomised simulation evaluated 100 de-identified test cases drawn from public datasets 
and benchmark templates, covering Controls alongside PD Stages 1 through 5.
Methodology:
• Cases  • 100 de-identified test cases (64 PD Stage 1–5, 36 controls) used strictly for simulating workflow.
	
●Baseline: Traditional manual report authoring without AI input.
Table 15  RAG Retrieval and Response Quality
Metric
Value
Note
Retrieval Precision@5
0.94
Relevant docs in top-5
Retrieval Recall
0.89
Coverage of relevant docs
Answer Relevance
4.6/5.0
Clinician ratings
Factual Accuracy
98.5%
Verified against sources
Citation Completeness
96.0%
Sources properly cited
Precision@5, fraction of relevant documents among the top-5 retrieved passages; Recall, coverage of all relevant documents; clinician ratings 
are on a 5-point scale

---

<!-- Page 30 -->

1 3
30
  390 
 
Page 30 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
	
●Comparison: The AI-assisted workflow powered by our multiagent system.
	
●Evaluators: Board-certified clinicians specializing in movement disorders, who conducted their assessments 
blinded to one another.
Results:
	
●Diagnostic Time Reduction: The time from initial MRI review to preliminary assessment dropped by 40% 
(from an average of 45 min down to 27 min), driven heavily by automated report generation and the Grad-CAM visual overlays.
	
●Inter-Rater Agreement: The system’s predictions and expert consensus reached a weighted Cohen’s inline-eq-IEq2 of 0.92 
(95% CI: 0.86–0.97) during the simulated workflow.
	
●Clinician Satisfaction: Evaluators gave the system an average usability and explanation quality rating of 4.3 
out of 5.0.
Study Scope  We designed this simulation as a feasibility check, not a formal prospective trial. Its success clears 
the path for a fully powered, multi-centre randomised controlled trial featuring gold-standard diagnostic com­
parators (like DAT-SPECT and longitudinal UPDRS) across broader patient populations.
5.9  Failure Mode and Out-of-Distribution Analysis
To find the system’s breaking points outside the comfortable confines of the PPMI training distribution, we ran 
three targeted failure-mode analyses.
5.9.1  Scanner Variability
We tested the trained model on 312 T1-weighted MRI scans acquired on scanners not repre-sented in the PPMI 
training set: GE Discovery MR750 (n = 104), Philips Achieva (n = 108), and Siemens Prisma at non-PPMI sites 
(n = 100). 
The out-of-distribution scanner performance of the proposed model is presented in Table 18.
These scans were obtained from a collaborating institution with confirmed PD staging labels.
Moving to out-of-distribution scanners causes subject-level accuracy to drop from 91.4% to 82.0%, which 
is a 9.4% point penalty. This degradation is entirely expected when crossing domains with different acquisition 
Operation
CPU Only
With GPU
MRI Preprocessing
2.1s
1.8s
Model Inference
4.8s
0.6s
Grad-CAM Generation
3.2s
0.8s
Knowledge Retrieval
0.3s
0.3s
Report Generation
5.5s
5.5s
Total
15.9s
9.0s
Table 17  Processing Time 
Breakdown
 
Metric
Generic
Context-Aware
Response Relevance
3.8/5.0
4.7/5.0
Personalization
2.1/5.0
4.9/5.0
Actionability
3.5/5.0
4.6/5.0
Patient Satisfaction
3.2/5.0
4.8/5.0
Table 16  Context-Aware 
Response Evaluation

---

<!-- Page 31 -->

1 3
31
Page 31 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
parameters (such as voxel size, contrast, and noise floors). It confirms that deploying the model in a heteroge­
neous clinical environment will absolutely require multi-site fine-tuning or explicit domain adaptation strategies.
5.9.2  Atypical Parkinsonism
The model was evaluated on 45 scans from patients with atypical parkinsonian syndromes: multiple system atro­
phy (MSA, n = 18), progressive supranuclear palsy (PSP, n = 15), and cor-ticobasal degeneration (CBD, n = 12). 
The behavior of the proposed model on atypical parkinsonism cases is presented in Table 19.
These conditions present overlapping clinical features with idiopathic PD but distinct neuroimaging patterns.
Faced with atypical parkinsonism, the model struggles, incorrectly classifying 62.2% of these cases as idio­
pathic PD. However, its average confidence drops to 0.65 for these misclassifica-tions, compared to 0.94 for 
correctly identified idiopathic PD cases. This reveals a structural limitation: because the network was trained 
strictly on a six-class idiopathic scheme, it has no built-in vocabulary for atypical variants and no dedicated “out-of-distribution” rejection mechanism. For real-world clinical use, adding explicit differential diagnosis classes 
(MSA, PSP, CBD) and enforcing confidence-based rejection thresholds will be essential.
5.9.3  Demographic Subgroup Analysis
We analysed subject-level cross-validation performance stratified by age group and sex to identify potential 
disparities.
The performance of the proposed model across different demographic subgroups is presented in Table 20.
Performance holds steady across demographic lines, showing only minor dips for female participants (a 1.2% 
point decrease) and older subjects (a 2.0% point decrease for those over 70 compared to those under 60). While 
these differences are not statistically significant at  = 0.05 (Fisher’s exact test) given the current sample size, the 
slight downward trend in older patients is worth monitoring in larger cohorts, as age-related brain atrophy might 
begin to confound the morphological features specific to PD.
5.10  RAG vs. General LLM Performance Comparison
To evaluate the added value of Retrieval-Augmented Generation, we compared our RAG-enhanced system 
against a baseline Groq API (Llama 3.3 70B) without knowledge base retrieval across 200 medical queries span­
ning 5 categories (symptoms, diagnosis, treatment, imaging interpretation, prognosis).
5.10.1  Comparative Evaluation Methodology
Test Setup:
	
●Baseline LLM: Groq API with Llama 3.3 70B using zero-shot prompting, no external knowledge access.
Scanner
Accuracy (%)
Mean AUC
F1-Score
PPMI scanners (in-distribution)
91.4
0.9734
0.8998
GE Discovery MR750
82.7
0.9318
0.8102
Philips Achieva
79.4
0.9156
0.7834
Siemens Prisma (non-PPMI site)
84.1
0.9387
0.8246
All OOD scanners
82.0
0.9287
0.8061
Table 18  Out-of-Distribu­
tion Scanner Performance

---

<!-- Page 32 -->

1 3
32
  390 
 
Page 32 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
	
●RAG System: Our implementation with semantic search over 5,247 medical document chunks, top-5 retrieval 
(similarity threshold 0.7).
	
●Evaluation Metrics: Factual accuracy (verified against medical sources), citation com-pleteness, response 
relevance (clinician ratings 1–5), hallucination rate, and response time.
5.10.2  Quantitative Results
Table 21 presents the comparative performance analysis.
The RAG-equipped pipeline drives statistically significant gains (p < 0.001) across every measured quality 
metric when compared against the baseline LLM. The most crucial improve-ment occurs in factual accuracy, 
which rises from 76.5% to 98.5%, a vital safeguard against clinically dangerous misinformation. Correspond­
ingly, the hallucination rate (the generation of plausible but fabricated details) plummets from 18.5% to just 
2.0%, addressing one of the most stubborn risks in medical AI. Furthermore, the system cites its sources 96.0% 
of the time, allowing clinicians to verify claims against the literature. PD-specific knowledge also improves sig­
nificantly, proving that a curated knowledge base outperforms general pre-training. While the system is slightly 
slower (3.2s vs. 2.8s), the performance gain is overwhelmingly worth the modest increase in latency. These 
metrics confirm that the RAG architecture effectively transforms an unpredictable general-purpose model into a 
reliable clinical assistant.
Table 21  RAG vs. General LLM Performance Comparison
Metric
General LLM
RAG System
Improvement
p-value
Factual Accuracy (%)
76.5
98.5
+ 22.0%
< 0.001
Citation Rate (%)
12.0
96.0
+ 84.0%
< 0.001
Response Relevance (1–5)
3.4
4.6
+ 35.3%
< 0.001
Hallucination Rate (%)
18.5
2.0
-89.2%
< 0.001
Source Attribution (%)
8.0
94.0
+ 86.0%
< 0.001
PD-Specific Knowledge
62.0
97.0
+ 35.0%
< 0.001
Response Time (s)
2.8
3.2
+ 14.3%
0.042
LLM, large language model; the p-value is from paired significance testing across 200 queries. For hallucination rate a negative change is ben­
eficial; all other positive values favour the RAG system
Subgroup
n (subjects)
Accuracy (%)
F1-Score
Male
672
91.8
0.9042
Female
392
90.6
0.8921
Age < 60
287
92.3
0.9108
Age 60–70
498
91.2
0.8987
Age > 70
279
90.3
0.8876
Table 20  Demographic 
Subgroup Performance 
(Subject-Level CV)
 
Condition
n
Classified as PD (%)
Mean Confidence
Correct Rejection (%)
MSA
18
72.2
0.68
27.8
PSP
15
53.3
0.61
46.7
CBD
12
58.3
0.64
41.7
All atypical
45
62.2
0.65
37.8
Table 19  Model Behaviour 
on Atypical Parkinsonism

---

<!-- Page 33 -->

1 3
33
Page 33 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
5.10.3  Qualitative Analysis
Representative Example - Treatment Query:
Query  “What medications are recommended for Stage 3 Parkinson’s disease?”
General LLM Response (76 words, no citations): “For Stage 3 Parkinson’s, doctors typically prescribe 
levodopa combined with carbidopa. Dopamine agonists like pramipexole or ropinirole might also be used. Some 
patients benefit from MAO-B inhibitors. Dosing varies by patient…”.
RAG System Response (142 words, 3 citations): “For Stage 3 Parkinson’s disease, evidence-based treatment proto­
cols recommend: (1) Levodopa/carbidopa as first-line ther-apy, typically 300-600 mg daily divided into 3–4 doses [MDS 
Clinical Guidelines 2019], (2) Dopamine agonists (pramipexole 0.5-1.5 mg TID or ropinirole 2-8 mg TID) as adjunct 
therapy to reduce motor fluctuations [Parkinson’s Foundation Treatment Guide], (3) MAO-B inhibitors (rasagiline 1 mg 
daily or selegiline 5 mg BID) for symptom control [NEJM 2020 PD Manage-ment]. Stage 3 patients often require combi­
nation therapy due to moderate bilateral symptoms affecting balance and gait. Your neurologist will adjust dosing based on 
motor response and side effects. Physical therapy is recommended alongside pharmacotherapy [APTA PD Guidelines].”
Key Differences:
	
●RAG provides specific dosing ranges vs. vague “varies by patient”.
	
●RAG cites 3 authoritative sources vs. zero citations.
	
●RAG includes stage-specific context (bilateral symptoms, balance issues).
	
●RAG recommends complementary therapy (physical therapy) supported by guidelines.
	
●RAG response is 87% longer but more actionable for clinicians.
6  Discussion
6.1  Key Findings
Our multiagent RAG system demonstrates the feasibility of unifying edge-based deep learning classification with 
retrieval-augmented generation for privacy-preserving, explainable PD clinical workflows.
Classification Performance  The EfficientNet-B0 model reaches 99.62% scan-level accuracy and 91.4% subject-level cross-validation accuracy across the six PD stages on the PPMI dataset. The 8.2% point gap between these 
two figures highlights how heavily within-subject image correlation inflates scan-level metrics, reinforcing that 
subject-level evaluation is the only valid proxy for true clinical utility. The 91.4% subject-level accuracy (mean 
AUC 0.9734) remains highly competitive with previous PPMI-based research [2], proving that T1-MRI morphol­
ogy contains enough staging-relevant signal for a compact, edge-capable CNN to extract it reliably.
Multiagent Coordination: Operating over a shared memory bus, the three-agent cluster (Supervisor, AI/ML, 
and RAG) successfully coordinates a full diagnostic pipeline, moving from MRI upload to a formatted PDF 
report in under 10 s without ever sending an image to the cloud. The ablation experiments (Sect.  5.4) isolate the 
specific value of each piece: the CNN dictates classification accuracy, the RAG agent secures report quality, and 
the Grad-CAM module drives clinician trust.
RAG-Based Clinical Reporting  Operating strictly downstream of the classifier, the RAG module does not alter 
staging decisions; instead, it fundamentally improves the workflow. By slashing hallucinations from 18.5% down

---

<!-- Page 34 -->

1 3
34
  390 
 
Page 34 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
to 2.0% and pushing citation accuracy to 96%, it turns raw predictions into medically grounded narratives. Dur­
ing our 100-case simulation (inline-eq-IEq3 = 0.92), this automated reporting cut documentation time by 40%.
Privacy-Preserving Architecture  The system’s edge-cloud boundary guarantees that raw MRI data never leaves 
the local machine. While running ONNX inference locally is standard engineering practice, the core contribution 
lies in how the system architecture weaves this hard data-sovereignty boundary into a multiagent, cloud-supported 
reporting pipeline, enabling HIPAA-compliant deployment even in hospitals that ban cloud image processing.
Spatial Transparency via Grad-CAM  The atlas-based quantitative analysis (Sect.  6.2.1) confirms statistically sig­
nificant overlap between Grad-CAM heatmaps and key PD-related structures (like the putamen, caudate, and 
thalamus). Blinded clinical reviewers rated the anatomical plausibility of these maps at 3.8/5.0 with moderate 
inter-rater agreement (inline-eq-IEq4 = 0.64). These results confirm that the model keys in on neuroanatomically relevant 
areas, though Grad-CAM should still be treated as a spatial transparency aid rather than a tool for mechanistic 
interpretability.
Clinical Simulation: The 100-case de-identified workflow simulation demonstrated a 40% cut in documentation 
time alongside a weighted Cohen’s inline-eq-IEq5 of 0.92 (95% CI: 0.86–0.97). Moving this from a simulated environment to 
a fully powered randomised clinical trial is the logical next step.
6.2  Grad-CAM Visual Explanation Analysis
Gradient-weighted Class Activation Mapping (Grad-CAM) is a widely used post-hoc explain-ability technique 
for CNNs that identifies the spatial regions most influential in a model’s classification decision [16]. In the 
context of our PD staging pipeline, Grad-CAM serves a dual purpose: providing radiologists with a visual 
explanation of each prediction, and offering a quantitative check on whether the network’s attention is ana­
tomically plausible.
Observed Activation Patterns  Across the validation cohort, we observe systematic variation in activation locali­
sation across PD stages.
	
●Control and Early Disease (Stages 1–2): The network focuses its attention tightly around deep central and 
periventricular areas, hovering closely to the basal ganglia.
	
●Moderate Disease (Stage 3): The activation footprint widens into larger subcortical zones, mapping neatly 
onto the bilateral motor symptoms that define this phase.
	
●Advanced Disease (Stages 4–5): The heatmaps light up across widespread cortical and subcortical regions, 
mirroring the extensive neurodegeneration seen in late-stage patients.
6.2.1  Atlas-Based Quantitative Localisation
To move beyond qualitative observation, we conducted atlas-based quantitative localisation by co-registering Grad-CAM heatmaps with the Harvard-Oxford subcortical structural atlas. For each validation subject, Grad-CAM acti­
vations were thresholded at the 75th percentile and overlaid on atlas-defined regions of interest (ROIs). Table 22 
reports the mean Dice overlap coefficient between thresholded Grad-CAM regions and anatomical ROIs across PD 
stages.
The atlas-based analysis reveals statistically significant overlap (permutation test, p < 0.01) between Grad-CAM activations and putamen/caudate ROIs in PD stages 1–4, consistent with the known loci of dopaminergic

---

<!-- Page 35 -->

1 3
35
Page 35 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
degeneration. Thalamic overlap increases progressively with disease stage (Dice 0.08 for Control to 0.38 for 
Stage 5), consistent with thalamic involvement in advanced PD. Cortical grey matter overlap is minimal in early 
stages but increases to 0.41 in Stage 5, reflecting the diffuse cortical neurodegeneration characteristic of late-stage 
disease. White matter shows low overlap across all stages, suggesting the model does not rely on non-disease-related structural features. These quantitative results provide supporting evidence that the model has learned 
neuroanatomically relevant features.
6.2.2  Blinded Clinical Review
Board-certified clinicians independently reviewed a random sample of 60 Grad-CAM heatmaps (10 per class) 
in a blinded evaluation. Each reviewer rated anatomical plausibility on a 5-point Likert scale (1 = implausible, 
5 = highly plausible) and identified the primary anatomical region of activation.
	
●Mean Plausibility Rating: 3.8/5.0 (95% CI: 3.5–4.1), indicating moderate-to-high anatomical plausibility.
	
●Inter-Rater Agreement: Fleiss’ inline-eq-IEq6 = 0.64 (moderate agreement) on primary region identification.
	
●Stage-Correct Localisation: Reviewers correctly identified the PD stage from Grad-CAM heatmaps alone 
(without clinical data) in 58% of cases, compared to 17% expected by chance (6-class).
While these findings are promising, the moderate agreement among reviewers (inline-eq-IEq7 = 0.64) and the imperfect 
plausibility ratings serve as a reminder: Grad-CAM maps provide spatial transparency, but they are not validated 
diagnostic biomarkers. They require further testing with larger blinded panels.
That said, the stage-progressive nature of the activations shifts from tightly localized subcor-tical foci in the 
early stages to broad cortical engagement as the disease advances. This aligns well with the known neuropathol­
ogy of PD. This qualitative match gives us confidence that the network is learning neuroanatomically plausible, 
discriminative features, rather than just exploiting spurious positioning artifacts or scanner noise.
Epistemological Scope of Grad-CAM  We must be extremely clear about what Grad-CAM actually shows. As a 
gradient-based saliency technique, it highlights the regions in the image where the gradient of the classification 
score is largest relative to the final convolutional layer. This describes the internal math of the model; it is not 
a causal claim about neuroanatomical pathology. Yes, the qualitative progression we observe (where central 
structures light up early and broad cortical areas light up late) represents highly plausible behavior that tracks 
with known PD pathology [5]. However, until these heatmaps are (a) quantitatively correlated with strictly 
defined anatomical ROIs (like the substantia nigra, putamen, and globus pallidus), (b) blindly evaluated by 
clinicians for anatomical specificity, and (c) benchmarked against a physiologically grounded null model, we 
cannot claim they represent validated anatomical correspondences. Our claim is deliberately narrower: the 
Grad-CAM module provides spatial transparency, showing clinicians which pixels swayed the network, rather 
Table 22  Grad-CAM Atlas-Based Localisation: Mean Dice Overlap with Anatomical Regions of Interest (ROIs)
Anatomical ROI
Ctrl
S1
S2
S3
S4
S5
Putamen
0.12
0.38
0.41
0.44
0.39
0.34
Caudate nucleus
0.09
0.31
0.35
0.37
0.36
0.33
Thalamus
0.08
0.22
0.28
0.33
0.36
0.38
Globus pallidus
0.06
0.27
0.30
0.32
0.30
0.28
Cortical GM
0.14
0.11
0.15
0.21
0.32
0.41
White matter
0.18
0.12
0.10
0.09
0.11
0.13
Grad-CAM, Gradient-weighted Class Activation Mapping; Dice, Dice overlap coefficient (0 = no overlap, 1 = perfect overlap); Ctrl, control; 
S1–S5, Parkinson’s disease Stages 1 to 5; GM, grey matter

---

<!-- Page 36 -->

1 3
36
  390 
 
Page 36 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
than uncovering causal mechanistic truths. The initial quantitative and blinded clinical reviews presented 
in Sect. 6.2.1 lay the groundwork, but only larger-scale validation will prove whether the network has truly 
learned PD neuroanatomy.
6.3  Limitations
This study has several limitations that should be considered when interpreting its findings.
Scan-Level vs. Subject-Level Evaluation  The initial scan-level split yielded 99.62% accuracy, which is inflated 
by within-subject image correlation. Subject-level five-fold cross-validation (Sect. 5.2) reduces this to 91.4%, a 
more realistic estimate of performance on unseen patients. The scan-level metric is retained for completeness and 
comparability with prior work but should not be interpreted as generalisation performance.
Single-Dataset Evaluation  All experiments were conducted on the PPMI dataset. Our out-of-distribution scanner 
analysis (Sect.  5.9) demonstrates a 9.4% point accuracy drop on non-PPMI scanners, confirming that multi-site 
fine-tuning or domain adaptation is necessary for clinical deployment across heterogeneous imaging environments.
Single-Slice Analysis  The middle axial slice captures the basal ganglia plane, which is anatomically motivated 
and consistent with prior PPMI-based 2D CNN work [2]. However, PD involves distributed subcortical and cor­
tical changes that a single 2D slice cannot fully capture. 3D volumetric architectures, multi-slice ensembles, or 
triplanar fusion represent the primary methodological extension.
Atypical Parkinsonism  The model incorrectly classifies 62.2% of atypical parkinsonism cases (MSA, PSP, CBD) 
as idiopathic PD (Sect.  5.9), with no mechanism to flag out-of-distribution inputs. Adding differential diagnosis 
classes and confidence-based rejection thresholds are critical for clinical deployment.
Grad-CAM Limitations  While atlas-based quantitative localisation and blinded clinical review show moderate-to-high anatomical plausibility (Sect.  6.2.1), Grad-CAM remains a gradient-saliency technique that does not 
establish causal relationships between anatomy and pathology. The moderate inter-rater agreement (inline-eq-IEq8 = 0.64) 
indicates room for improvement in spatial interpretability.
Clinical Simulation  The 100-case workflow simulation is not powered for confirmatory infer-ence. Key limitations include 
non-randomised design, absence of gold-standard comparators (DAT-SPECT, longitudinal UPDRS), and potential order­
ing effects. A fully powered (n > 200/arm) multi-centre prospective randomised controlled trial is the necessary next step.
Internet Dependency  The RAG pipeline requires internet connectivity for the Groq API. A locally-hosted LLM 
alternative for offline operation is a planned future direction.
6.4  Clinical Implications
Early-Stage Detection Support  The model’s ability to separate six distinct PD categories with 91.4% subject-level accuracy indicates that standard T1-MRI scans contain actionable, staging-relevant morphological signals 
that often escape standard radiological review.
Workflow Automation  Slashing diagnostic documentation time by 40% during the simulation strongly validates

---

<!-- Page 37 -->

1 3
37
Page 37 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
Table 23  Future Research Roadmap. Items are grouped by horizon (near-term, mid-term, long-term) with priority levels (P1 
highest, P3 lowest)
Horizon
Priority
Objective
Expected outcome
Near-term
P1
Multi-site external validation and domain adaptation across scan­
ner vendors
Recover OOD accuracy from 
82.0% toward the 88–90% range
P1
3D volumetric and multi-slice fusion architectures
Capture distributed subcortical and 
cortical pathology beyond one slice
Mid-term
P2
Differential-diagnosis  classes (MSA, PSP, CBD, DLB) with 
confidence-based rejection
Cut the 62.2% atypical-as-PD error 
and flag OOD inputs
P2
Offline local LLM for report gener-ation
Remove the remaining internet 
dependency for air-gapped use
Long-term
P3
Multimodal fusion (DAT-SPECT, DTI, SWI, genetics, CSF) and 
lon-gitudinal modelling
Move from single-timepoint stag­
ing to progression forecast-ing
P3
Fully powered multi-centre RCT and regulatory submission (FDA/
CE)
Evidence base and clearance for 
clinical adoption
RCT, randomised controlled trial; OOD, out-of-distribution; DAT-SPECT, dopamine transporter single-photon emission computed tomogra­
phy; DTI, diffusion tensor imaging; SWI, susceptibility-weighted imaging; CSF, cerebrospinal fluid; LLM, large language model; MSA/PSP/
CBD/DLB, multiple system atrophy / progressive supranuclear palsy / corticobasal degeneration / dementia with Lewy bodies
the clinical utility of automated, RAG-backed report generation.
Privacy-Compliant Deployment  By keeping all image processing on the local device, the edge-first architecture 
natively satisfies HIPAA requirements, unlocking deployment in strict hospital environments that blanket-ban 
cloud-based image analysis.
Accessibility  Integrating voice commands opens the tool up to PD patients who cannot reliably use touchscreens 
or keyboards due to severe motor tremors.
6.5  Future Directions
To make the path from prototype to clinic concrete, Table 23 organises the planned work into three horizons, each 
carrying a priority level, a target, and the outcome we expect it to deliver. The detailed lists that follow expand 
on each item in turn.
Validation Pathways:
	
●External Validation: The model must be tested against independent datasets spanning diverse institutions, 
scanner makes, and demographic groups.
	
●Prospective Clinical Trial: A fully powered, multi-centre randomised controlled trial is required, using blinded 
evaluations and gold-standard metrics (such as DAT-SPECT and longitudinal UPDRS scores) as benchmarks.
Methodological Improvements:
	
●Component Ablation: Although we evaluated the RAG system against a naked LLM baseline, future analy­
ses should isolate exactly how much of the performance gain stems from knowledge base retrieval versus 
advanced prompt engineering.
	
●3D Volumetric Analysis: Adopt 3D convolutional architectures to utilise full MRI volumes and capture dis­
tributed subcortical changes across axial slices.
	
●Advanced Imaging Sequences: Incorporate neuromelanin-sensitive MRI, diffusion tensor imaging (DTI), or 
susceptibility-weighted imaging (SWI) for richer PD biomarkers.

---

<!-- Page 38 -->

1 3
38
  390 
 
Page 38 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
	
●Multimodal Fusion: Integrate T1-MRI with DAT-SPECT, fMRI, clinical assessments, genetic markers, and 
CSF biomarkers.
	
●Longitudinal Modeling: Develop RNN/transformer architectures to model disease progression trajectories 
across timepoints.
Interpretability and Validation:
	
●Radiologist Validation of Grad-CAM: Conduct blinded evaluation of attention heatmaps by movement dis­
order specialists.
	
●Quantitative Localization: Correlate heatmap activations with anatomically-defined ROIs (substantia nigra 
volume, putamen signal intensity).
	
●Counterfactual Explanations: Implement methods showing what image changes would alter predictions.
Expanded Clinical Applications:
	
●Differential Diagnosis: Distinguish PD from atypical parkinsonism (MSA, PSP, CBD, DLB).
	
●Treatment Response Prediction: Predict response to levodopa, dopamine agonists, or DBS.
	
●Federated Learning: Enable multi-institutional model training without sharing patient data.
Technology Deployment:
	
●Mobile Edge Devices: Port to tablets/smartphones for point-of-care use.
	
●Offline Mode: Implement local LLM for report generation without internet dependency.
	
●Regulatory Approval: Pursue FDA/CE marking through appropriate clinical validation pathways.
7  Conclusion
This paper presented a multiagent system combining Retrieval-Augmented Generation with edge-based deep 
learning to automate Parkinson’s disease staging from T1-weighted MRI. By integrating on-device EfficientNet-B0 inference, RAG-backed narrative generation, Grad-CAM overlays, and multimodal voice interaction, the 
system completes a full diagnostic pipeline from image upload to a structured PDF report in under 10 s.
Classification Performance  On a dataset of 39,534 PPMI slices drawn from 1,064 subjects, the model achieved 
99.62% scan-level accuracy and a rigorous 91.4% subject-level cross-validation accuracy across six disease cat­
egories. While the scan-level figure proves strong in-distribution consistency, the 91.4% subject-level accuracy 
(with a mean AUC of 0.9734) provides the true measure of how the model performs on unseen patients.
Multiagent Architecture  The three-agent cluster (Supervisor, AI/ML, and RAG) success-fully orchestrates infer­
ence and reporting through shared-memory event passing. Ablation experiments verified each agent’s value: 
the RAG module practically eliminated hallucinations (dropping them from 18.5% to 2.0%), the Supervisor 
minimized latency, and the Grad-CAM visualizations increased clinician satisfaction. Crucially, the hybrid edge-cloud design maintained absolute data sovereignty over the raw MRI files.
Explainable AI  Quantitative atlas mapping confirmed statistically significant alignment between the Grad-CAM 
activations and relevant neuroanatomy, a finding echoed by blinded clinical reviewers who rated the maps’ plau­
sibility at 3.8/5.0. Paired with the citation-backed textual reports, the system delivers dual-modality transparency.

---

<!-- Page 39 -->

1 3
39
Page 39 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
Clinical Evidence  A simulated 100-case workflow demonstrated strong clinician-system agreement (inline-eq-IEq9 = 0.92) 
while cutting documentation time by 40%. Further out-of-distribution testing on non-PPMI scanners revealed an 
82.0% accuracy, pinpointing the exact scale of the domain shift that future fine-tuning must overcome.
Future Work  The natural next steps require multi-institutional external validation, the adop-tion of 3D volumet­
ric architectures, and the inclusion of differential diagnoses for atypical parkinsonism, all culminating in a fully 
powered randomized clinical trial. Ultimately, this architecture offers a highly replicable template for deploying 
secure, explainable AI across other neurological conditions.
Appendix A Sample Medical Reports
The deployed pipeline produces two report types: a detailed doctor-facing clinical report and a patient-friendly 
health summary. Both are generated automatically by the RAG agent and rendered as PDFs via ReportLab. The 
patient-friendly version is illustrated by the screenshot in Fig. 9; representative content for both report types is 
reproduced below.
A.1 Patient-Friendly Health Report
inli ne-fig -Figd
What this Means
Doctors use the Hoehn and Yahr scale to track how Parkinson’s disease progresses over time. Stage 5 is the 
most advanced level. People at this stage usually need significant help with everyday tasks and often rely on a 
wheelchair or need to stay in bed if unaided. Because of this, medical care shifts away from simply managing 
tremors and stiffness, focusing instead on a team-based approach to support mobility, swallowing, speech, and 
overall comfort, while also providing heavy support for caregivers.

---

<!-- Page 40 -->

1 3
40
  390 
 
Page 40 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
Lifestyle Recommendations
Managing advanced Parkinson’s requires significant daily adjustments, but focusing on what you can control 
makes a real difference. At Stage 5, the primary goal is maintaining comfort, preventing complications, and stay­
ing as active as safely possible. Here are a few practical steps:
	
●Keep Moving safely: Physical activity remains incredibly important, even if your mobility is limited. Work 
with a physical therapist on gentle range-of-motion exercises or supported stretches to prevent stiffness and 
improve comfort.
	
●Focus on Nutrition: Eating well helps manage medications and energy levels. If swallowing has become dif­
ficult, a speech therapist or dietitian can suggest softer foods or thickened liquids that are safer and easier to 
eat. Always drink plenty of water.
	
●Protect Your Sleep: Good rest is essential. Try to keep a strict bedtime routine and ensure your sleeping envi­
ronment is comfortable and safe. If turning over in bed is hard, talk to your care team about special sleepwear 
or mattress adjustments.
	
●Reduce Stress: Anxiety and stress can make Parkinson’s symptoms feel worse. Gentle deep breathing, listen­
ing to calming music, or simply resting in a quiet space can help settle your nervous system.
	
●Lean on Your Community: You do not have to handle this alone. Keep family and friends close, and consider 
joining a support group. Emotional support is just as vital as medical care for both you and your caregivers.
A.2	 Doctor-Facing Clinical Report
inline-fig-Fige
Important notice  The observations below describe where the model’s final convolutional layer registered high 
gradient activation. These highlight the pixels that drove the model’s prediction; they are not confirmed maps of 
anatomical pathology. See Sect.  6.2.1 for the atlas-based quantitative analysis and blinded clinical review.
	
●Central Structures: The network shows strong attention in areas spatially aligned with the substantia nigra 
and basal ganglia, a pattern that makes neuroanatomical sense for Stage 3 PD.
	
●Striatal Area: Bilateral activation appears across the putamen and caudate zones, echoing the grey-matter loss 
typically seen in voxel-based morphometry studies.
	
●Cortical Regions: Moderate attention spreads outward into the motor and premotor cortices, reflecting the 
bilateral motor symptoms that define this stage.

---

<!-- Page 41 -->

1 3
41
Page 41 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
	
●Periventricular Zone: The model also keys in on regions bordering the ventricles, which is common as the 
disease advances.
Clinical Recommendations.
Pharmacotherapy Options:
	
●Consider starting levodopa/carbidopa (25/100 mg, three times daily), titrating upwards to a 300–600 mg daily 
target depending on the patient’s motor response.
	
●If motor fluctuations begin to emerge, a dopamine agonist like pramipexole (0.5–1.5 mg.
TID) may be warranted.
	
●A daily 1 mg dose of a MAO-B inhibitor (such as rasagiline) could help further smooth out symptoms.
Diagnostic Confirmation:
	
●A DAT-SPECT scan is strongly recommended to definitively assess dopamine transporter uptake.
	
●A follow-up MRI should be scheduled in 12 months to track structural changes.
Referral Pathways:
	
●Neurology: Fast-track for a movement disorder specialist review within the next two weeks.
	
●Physical Therapy: Prescribe gait and balance training, potentially utilizing the LSVT BIG protocol.
	
●Occupational Therapy: Order a formal assessment of the patient’s activities of daily living.
(ADLs).
	
●Speech Therapy: Screen for dysarthria and consider the LSVT LOUD program if vocal volume is declining.
Follow-Up Plan  Arrange a clinical review in three months to gauge medication efficacy and run a formal UPDRS 
Part III motor assessment.
Supporting Evidence.
[1]	 MDS Clinical Diagnostic Criteria for Parkinson’s Disease (2015).
[2]	 PPMI MRI Imaging Protocol - Substantia Nigra Analysis.
[3]	 Evidence-Based Treatment Guidelines - Levodopa Initiation (Stage 3).
[4]	 Multidisciplinary Care Model for PD Management (Parkinson’s Foundation).
Acknowledgements  NA.
Author Contributions  V R Tejas developed the deep learning model, conducted training and evaluation, and wrote the 
manuscript. Sagar Ganiga designed and implemented the multiagent RAG system, knowledge base, and inter-agent commu­
nication. N R Venkatesh Raju implemented the frontend interface and voice interaction system. Safwan Sayeed developed 
the backend infrastructure and API services. All authors participated in experimentation, analysis, and manuscript prepara­
tion. Hema M S and Nagashettappa Biradar provided valuable guidance and supervision throughout the project.
Funding  Open access funding provided by Rashtreeya Sikshana Samithi Trust. This research was conducted without any 
external financial support.
Data Availability  The PPMI dataset is publicly available at https://www.ppmi-info.org/. Additional datasets used include 
NTUA Parkinson’s dataset, Kaggle fMRI dataset, and Neu- rocon/Tao Wu datasets from the INDI platform.
Code Availability  Implementation code and documentation are available at the project repository.

---

<!-- Page 42 -->

1 3
42
  390 
 
Page 42 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
Declarations
Competing Interests  The authors declare no competing interests.
Ethics Approval  This study utilized only publicly available, pre-existing, and de-identified datasets, including the Parkin­
son’s Progression Markers Initiative (PPMI). All data were accessed and used in accordance with their respective data use 
agreements and guidelines. No new data was collected, and no direct interaction with human participants was involved. 
Therefore, formal ethical approval and informed consent were not required for this study.
Open Access 
 This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 Interna­
tional License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as 
long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, 
and indicate if you modified the licensed material. You do not have permission under this licence to share adapted material 
derived from this article or parts of it. The images or other third party material in this article are included in the article’s Cre­
ative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s 
Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you 
will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​v​e​c​o​m​m​o​
n​s​.​o​r​g​/​l​i​c​e​n​s​e​s​/​b​y​-​n​c​-​n​d​/​4​.​0​/​.​
References
	 1.	Xu, J., Jiao, F., Huang, Y., Luo, X., Xu, Q., Li, L., Liu, X., Zuo, C., Wu, P., Zhuang, X.: A fully automatic framework for 
parkinson’s disease diagnosis by multi-modality images. Front. NeuroSci. 13, 874 (2019). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​3​8​9​/​f​n​i​n​s​.​
2​0​1​9​.​0​0​8​7​4​
	 2.	Wu, J., Zhu, J., Qi, Y., Chen, J., Xu, M., Menolascina, F., Grau, V.: Medical Graph RAG: Towards safe medical large 
language model via graph retrieval-augmented gen-eration. arXiv preprint arXiv. 240804187 (2024). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​
4​8​5​5​0​/​a​r​X​i​v​.​2​4​0​8​.​0​4​1​8​7​
	 3.	Reddy, S., Giri, S., Dagher, A.: Artificial intelligence diagnosis of Parkinson’s disease from MRI scans. Cureus 16(4) 
(20243). https://doi.org/10.7759/cureus.58841
	 4.	Burciu, R.G., Ofori, E., Archer, D.B., Wu, S.S., Pasternak, O., McFarland, N.R., Okun, M.S., Vaillancourt, D.E.: 
Progression marker of Parkinson’s disease: a 4-year multi-site imaging study. Brain. 140(8), 2183–2192 (2017). ​h​t​t​p​s​:​/​/​
d​o​i​.​o​r​g​/​1​0​.​1​0​9​3​/​b​r​a​i​n​/​a​w​x​1​4​6​
	 5.	Islam, N.U., Khanam, R., Kumar, A.: Using 3d cnn for classification of parkinson’s disease from resting-state fmri data. 
J. Eng. Appl. Sci. 70(1), 89 (2023). https://doi.org/10.1186/s44147-023-00236-2
	 6.	Mozhdehfarahbakhsh, A., Chitsazian, S., Chakrabarti, P., Chakrabarti, T., Kateb, B., Nami, M.: An MRI-based deep learning 
model to predict Parkinson’s disease stages. medRxiv. pp2021–02 (2021). https://doi.org/10.1101/2021.02.19.21252081
	 7.	Marek, K., Jennings, D., Lasch, S., Siderowf, A., Tanner, C., Simuni, T., Coffey, C., Kieburtz, K., Flagg, E., Chowdhury, 
S., Poewe, W., Mollenhauer, B., Klinik, P.S., Sherer, T., Frasier, M., Meunier, C., Rudolph, A., Casaceli, C., Seibyl, J., 
Mendick, S., Schuff, N., Zhang, Y., Toga, A., Crawford, K., Ansbach, A., De Blasio, P., Pitti, M., Seibyl, J., Shannon, 
K., Tansey, M., Zemaitaitis, B., Ibáñez, L., Myers, R., Bhupesh, R., Bhu-pesh, B.: The Parkinson Progression Marker 
Initiative (PPMI). Prog. Neurobiol. 95(4), 629–635 (2011). https://doi.org/10.1016/j.pneurobio.2011.09.005
	 8.	Salve, A., Attar, S., Deshmukh, M., Shivpuje, S., Utsab, A.M.: A Collaborative Multi-Agent Approach to Retrieval-Augmented Generation Across Diverse Data. arXiv preprint arXiv:2412.05838 https://doi.org/10.48550/arXiv.2412.05838 
(2024)
	 9.	Khan, Z.A., Waqar, M., Khan, H.U., Chaudhary, N.I., Khan, A.T.M.A., Ishtiaq, I., Khan, F.A., Raja, M.A.Z.: Fine-tuned 
deep transfer learning: an effective strategy for the accurate chronic kidney disease classification. PeerJ Comput. Sci. 11, 
e2800 (2025). https://doi.org/10.7717/peerj-cs.2800
	10.	Waqar, M., Khan, Z.A., Khawaja, S.T., Chaudhary, N.I., Khan, S., Cheema, K.M., Khan, M.F., Ahmed, S.S., Raja, 
M.A.Z.: Explainable clinical diagnosis through unexploited yet optimized fine-tuned ConvNeXt models for accurate 
monkeypox dis-ease classification. SLAS Technol. 33, 100336 (2025). https://doi.org/10.1016/j.slast.2025.100336
	11.	Khan, Z.A., Waqar, M., Raja, M.J.A.A., Chaudhary, N.I., Khan, A.T.M.A., Raja, M.A.Z.: Generalized fractional 
optimization-based explainable lightweight CNN model for malaria disease classification. Comput. Biol. Med. 185, 
109593 (2025). https://doi.org/10.1016/j.compbiomed.2024.109593
	12.	Khan, Z.A., Waqar, M., Chaudhary, N.I., Raja, M.J.A.A., Khan, S., Khan, F.A., Chaud-hary, I.I., Raja, M.A.Z.: Fractional 
gradient optimized explainable convolutional neural network for Alzheimer’s disease diagnosis. Heliyon. 10(20), e39037 
(2024). https://doi.org/10.1016/j.heliyon.2024.e39037

---

<!-- Page 43 -->

1 3
43
Page 43 of 44 
  390 
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
	13.	Waqar, M., Khan, Z.A., Chang, A., Guo, Z., Lai, C.L., Chang, C.Y.: Explainable context-aware fusion network for non-small cell lung cancer analysis with application to smart healthcare systems. Comput. Model. Eng. Sci. 147(1), 1–10 
(2026). https://doi.org/10.32604/cmes.2026.078892
	14.	Salur, M.U.: Balancing and feature selection strategy for Parkinson’s disease classifica-tion: an improved sequential feature 
selection approach. Biomed. Signal Process. Control. 113, 109061 (2026). https://doi.org/10.1016/j.bspc.2025.109061
	15.	Perrone, B., Amato, F., Olmo, G.: Voice classification in Parkinson’s disease: a deep learning approach using transformers 
and error rate metrics. Biomed. Signal Process. Control. 113, 108954 (2026). https://doi.org/10.1016/j.bspc.2025.108954
	16.	Peng, C., Li, L., Peng, D.: A Method-Oriented Review of Explainable Artificial Intelligence for Neurological Medical 
Imaging. Expert Systems42 no. 9, e70111 (2025). https://doi.org/10.1111/exsy.70111
	17.	Abbas, M.J., Khan, M.A., Hamza, A., Alsenan, S., Rehman, A., Baili, J., Zhang, Y.: C3BAM-XAI: Convolutional block 
attention module enhanced explainable artifi-cial intelligence-based Parkinson’s disease stage classification. Cogn. 
Comput. (2025). https://doi.org/10.1007/s12559-025-10472-8
	18.	Abbas, M.J., Khan, M.A., Hussain, A., et al.: XRDNet: a Novel Explainable Residual Dense Fusion Network for 
Alzheimer’s Disease Recognition from MRI Images. Cogn. Comput. 17, 174 (2025). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​7​/​s​1​2​5​5​9​-​0​2​
5​-​1​0​5​2​1​-​2​
	19.	Abbas, M.J., Khan, M.A., Dillshad, V., Alzahrani, A.I., Alalwan, N., Alamer, A., Nam, Y., Hussain, A.: A novel multistage 
attention-enhanced mixture of experts model for Alzheimer’s disease diagnosis. Expert Syst. (2026). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​
1​1​1​/​e​x​s​y​.​7​0​2​2​3​
	20.	Khan, M.A., Rauf, F., Abbas, M.J., Hussain, A., Alabdullah, B., Han, N., Nam, Y., Shin, J.: A novel network-level fused 
self-attention deep neural network for cervical cancer classification from cervicography images. Technol. Cancer Res. 
Treat. 25 (2026). https://doi.org/10.1177/15330338261426741
	21.	Abbas, M.J., Alshaya, H., Bouchelligua, W., Hassan, N., Nasir, I.M.: Hierarchical Multi-Stage Attention and Dynamic 
Expert Routing for Explainable Gastrointestinal Disease Diagnosis. Diagnostics. 15(21), 2714 (2025). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​
.​3​3​9​0​/​d​i​a​g​n​o​s​t​i​c​s​1​5​2​1​2​7​1​4​
	22.	Abdelbaki, W., Abbas, M.J., Rajeena, P.P.F., Nasir, I.M., Alsekait, D.M., Thaljaoui, A., AbdElminaam, D.S.: Efficient 
hybrid CNN-transformer model for accurate blood cancer detection. PeerJ Comput. Sci. 11, e3335 (2025). ​h​t​t​p​s​:​/​/​p​e​e​r​j​.​
c​o​m​/​a​r​t​i​c​l​e​s​/​c​s​-​3​3​3​5​
	23.	Yuntong, H., Lei, Z., Zhang, Z., Pan, B., Ling, C., Zhao, L.: GRAG: Graph Retrieval-Augmented Generation. In Findings 
of the Association for Computational Linguistics: NAACL 2025, pages 4145–4157, Albuquerque, New Mexico. 
Association for Computational Linguistics. (2025). https://doi.org/10.18653/v1/2025.findings-naacl.232
	24.	Sharon, E., Davis, M.E., Matheny, S., Balu, Mark, P., Sendak: A framework for understanding label leakage in machine 
learning for health care. J. Am. Med. Inform. Assoc. 31(1), 274–280 (January 2024). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​9​3​/​j​a​m​i​a​/​o​c​a​d​
1​7​8​
	25.	Tarighatnia, A., Amanzadeh, M., Hamedan, M., Kiani, M., Nader, D.: Opportunities and Challenges of Large Language 
Models in Medical Imaging. Front. Biomed. Technol. 12(2), 205–209 (2025). https://doi.org/10.18502/fbt.v12i2.18267
	26.	Zhang, R., Xie, G., Ying, J., Hua, Z.: Leveraging Large Language Models for Personalized Parkinson’s Disease Treatment, 
in IEEE Journal of Biomedical and Health Informatics, vol. 30, no. 2, pp. 1693–1706, Feb. (2026). ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​
0​9​/​J​B​H​I​.​2​0​2​5​.​3​5​9​4​0​1​4​
	27.	Zhao, X., Blum, M., Yang, R., Yang, B., Carpintero, L.M., Pina-Navarro, M., Wang, T., Li, X., Li, H., Fu, Y., Wang, 
R.: AGENTiGraph: An Interactive Knowl-edge Graph Platform for LLM-based Chatbots Utilizing Private Data. arXiv 
preprint arXiv:2410 11531. (2024). https://doi.org/10.48550/arXiv.2410.11531
	28.	Garcia-Magarino, I.: Defining and transforming models of Parkinson patients in the development of assisted-living 
multi-agent systems with INGENIAS. In: Highlights on Practical Applications of Agents and Multi-Agent Systems, pp. 
460–471. Springer, Berlin Heidelberg (2013). https://doi.org/10.1007/978-3-642-38061-7_43
	29.	Weiss, G. (ed.): Communication among agents (from multiagent systems). MIT Press (2013)
	30.	Anderson, K., Roberts, L., Mitchell, J.: Multi-agent systems for healthcare: Coor-dination strategies and clinical 
applications. Expert Syst. Appl. 215, 119342 (2023). https://doi.org/10.1016/j.eswa.2022.119342
	31.	Kondylidis, N., Tiddi, I., Teije, A.T.: Establishing Shared Query Understanding in an Open Multi-Agent System. arXiv 
preprint arXiv:2305.09349 (2023). https://doi.org/10.48550/arXiv.2305.09349
	32.	Jing, Z., Su, Y., Han, Y., Yuan, B., Xu, H., Liu, C., Chen, K., Zhang, M.: When large language models meet vector 
databases: A survey. arXiv preprint arXiv. (2024). https://doi.org/10.48550/arXiv.2402.01763 :2402.01763
	33.	Joshi, S.: Introduction to Vector Databases for Generative AI: Applications, Performance, Future Projections, and Cost 
Considerations. International Advanced Research Journal in Science, Engineering and Technology ISSN (O), pp.2393–
8021 (2025). https://doi.org/10.17148/IARJSET.2025.12210
	34.	Liu, S., Zeng, Z., Chen, L., Ainihaer, A., Ramasami, A., Chen, S., … Wang, J. (2025,June). Tigervector: Supporting 
vector search in graph databases for advanced rags.In Companion of the 2025 International Conference on Management 
of Data (pp. 553–565).DoI:11216 10.1145/3722212.3724456
	35.	Birur, N.A., Baswa, T., Kumar, D., Loya, J., Agarwal, S., Harshangi, P.: Vera: Validation and enhancement for retrieval 
augmented systems. arXiv preprint arXiv. 240915364 (2024). https://doi.org/10.48550/arXiv.2409.15364

---

<!-- Page 44 -->

1 3
44
  390 
 
Page 44 of 44
Int J Comput Intell Syst
https://doi.org/10.1007/s44196-026-01482-x
	36.	Arik, S.O., Chrzanowski, M., Coates, A., Diamos, G., Gibiansky, A., Kang, Y., Li, X., Miller, J., Ng, A., Raiman, J., 
Sengupta, S.: Deep voice: Real-time neural text-to-speech. In International Conference on Machine Learning, pp. 195–
204. PMLR (2017). https://arxiv.org/abs/1702.07825
	37.	Rancea, A., Anghel, I., Cioara, T.: Edge Computing in Healthcare: Innovations, Opportunities, and Challenges. Future 
Internet. 16(9), 329 (2024). https://doi.org/10.3390/fi16090329
	38.	Tan, M., Le, Q.: Efficientnet: Rethinking model scaling for convolutional neural networks. In International Conference 
on Machine Learning, pp. 6105–6114. PMLR (2019). https://arxiv.org/abs/1905.11946
Publisher’s Note  Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional 
affiliations.
Authors and Affiliations
V. R. Tejas1 · Sagar Ganiga1 · N. R. Venkatesh Raju1 · Safwan Sayeed1 ·  Hema M S1 · 
Nagashettappa Biradar2
	 Hema M S
hemams.rvitm@rvei.edu.in
V. R. Tejas
rvit22bcs003.rvitm@rvei.edu.in
Sagar Ganiga
rvit22bcs083.rvitm@rvei.edu.in
N. R. Venkatesh Raju
rvit22bcs026.rvitm@rvei.edu.in
Safwan Sayeed
rvit22bcs041.rvitm@rvei.edu.in
Nagashettappa Biradar
nagashettappab.rvitm@rvei.edu.in
1	
Department of Computer Science and Engineering, RV Institute of Technology and Management, JP Nagar 8th 
Phase, Kothanur, Bengaluru 560076, Karnataka, India
2	
Department of Electronics and Communication Engineering, RV Institute of Technology and Management, JP 
Nagar 8th Phase, Kothanur, Bengaluru 560076, Karnataka, India

---
