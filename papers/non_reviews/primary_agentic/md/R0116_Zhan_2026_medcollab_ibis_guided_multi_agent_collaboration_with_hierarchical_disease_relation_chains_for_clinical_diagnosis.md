---
title: "MedCollab: IBIS-Guided Multi-Agent Collaboration with Hierarchical Disease Relation Chains for Clinical Diagnosis"
first_author: "Zhan"
year: 2026
doi: "nan"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0116_Zhan_2026_medcollab_ibis_guided_multi_agent_collaboration_with_hierarchical_disease_relation_chains_for_clinical_diagnosis.pdf"
total_pages: 13
---

# MedCollab: IBIS-Guided Multi-Agent Collaboration with Hierarchical Disease Relation Chains for Clinical Diagnosis

**Authors/First Author:** Zhan  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** nan  
**Source PDF:** [R0116_Zhan_2026_medcollab_ibis_guided_multi_agent_collaboration_with_hierarchical_disease_relation_chains_for_clinical_diagnosis.pdf](../pdf/R0116_Zhan_2026_medcollab_ibis_guided_multi_agent_collaboration_with_hierarchical_disease_relation_chains_for_clinical_diagnosis.pdf)

---


<!-- Page 1 -->

MedCollab: IBIS-Guided Multi-Agent Collaboration with Hierarchical Disease Relation


### Chains for Clinical Diagnosis


Yuqi Zhan1∗, Xinyue Wu1∗, Tianyu Lin1, Yutong Bao1, Xiaoyu Wang1, Weihao Cheng1, Huangwei Chen2†, Feiwei Qin1†, and Zhu Zhu3†


### 1 Hangzhou Dianzi University



### 2 Zhejiang University


3 Children’s Hospital, Zhejiang University School of Medicine, National Clinical Research Center for Children and Adolescents’ Health and Diseases huangwei_chen@zju.edu.cn, qinfeiwei@hdu.edu.cn, zhuzhu_cs@zju.edu.cn ∗Equal contribution †Corresponding author Abstract.Clinical diagnosis is a gradual process of evidence integration, in which physicians move from symptoms and medical history to examinations, competing hypotheses, disease relations, and treatment decisions. Large language models have advanced medical text understanding and generation. Yet their clinical use remains limited by weak evidence grounding, opaque reasoning, and inconsistent links among differential diagnosis, final diagnosis, diagnostic basis, and treatment planning. We introduce MedCollab, a multi-agent framework for full-cycle clinical diagnosis and report generation. MedCollab coordinates specialist and examination agents according to patient records. It structures agent deliberation with an Issue-Based Information System (IBIS) protocol, so that each diagnostic position is supported by patient-specific evidence and medical knowledge. It also builds Hierarchical Disease Relation Chains (HDRC) to connect accepted hypotheses through progression, complication, and comorbidity relations. During multi-round deliberation, a verifier-guided consensus module evaluates evidence support, medical plausibility, and logical conflicts. It then adjusts agent contributions and filters unsupported reasoning. Experiments on ClinicalBench and MIMIC-IV show that MedCollab outperforms leading LLMs and medical multi-agent baselines in diagnostic accuracy, evidence consistency, and clinical reasoning quality. These results indicate that structured and auditable collaboration can produce more faithful and clinically coherent diagnostic reports. Keywords:Clinical NLP·Multi-Agent·Disease Relation Modeling


### 1 Introduction


Clinical diagnosis is a full-cycle reasoning process rather than a single-step prediction task, encompassing differential diagnosis, preliminary diagnosis, final arXiv:2603.01131v4  [cs.MA]  11 Sep 2026

---

<!-- Page 2 -->

2 Y. Zhan et al.


### Clinical Record



### Chief ComplaintMedical History



### Physical Exam



### Exam Results



### Therapeutic Principle



### Exam Agents



### Specialist Agents


Structured Exam Reports →Therapeutic Principles & Treatment Plans GP and Treatment Plan Differential Diagnoses Differential Diagnosis Specialist Agents GP Preliminary Diagnoses Disease o Disease Relation Chain


### Relation Chains



### GP and Diagnostic Basis


GP-Led


### Compliance Special



### Review Agent



### Review


and


### Correction


Fig. 1.Generation dependencies of the final diagnostic report in MedCollab. Key generated report sections are highlighted in red. decision-making, and treatment planning. For clinical NLP, this process requires models to comprehend heterogeneous clinical texts, extract evidence from medical records, conduct multi-step reasoning, and generate coherent, complete, and evidence-faithful diagnostic reports [7,4,27]. Despite the strong text understanding and generation abilities of LLMs, most only support isolated diagnosis prediction or partial report generation, lacking comprehensive coverage of the full diagnostic workflow from evidence interpretation and reasoning to treatment planning. This problem is acute in online consultations with fragmented, unstructured medical data. Reliable diagnostic reports must identify possible diseases, ground them in patient evidence, and connect diagnoses to treatment. Existing LLMbased clinical systems often suffer from insufficient evidence grounding, incomplete transitions across diagnostic stages, and weak consistency among the diagnostic basis, differential diagnosis, and treatment plan [18,15]. To address these challenges, we propose MedCollab, an IBIS-guided multiagent framework with Hierarchical Disease Relation Chains for full-cycle clinical diagnosis and report generation. It treats diagnosis as evidence-grounded clinical text reasoning and report generation, dynamically deploys agents based on patient records and fuses their outputs for report generation (Fig. 1). Leveraging the IBIS protocol, MedCollab links each diagnostic hypothesis to traceable evidence [5,10], while HDRC organize accepted hypotheses into clinically meaningful progression and comorbidity relations, turning disconnected outputs into structured, evidence-grounded reports. In summary, our contributions are as follows: –We formulate full-cycle clinical diagnosis as an evidence-grounded clinical NLP task. Unlike isolated disease prediction, this task requires models to connect differential diagnosis, preliminary diagnosis, final diagnosis, and treatment planning in a coherent report. –WedesignMedCollab,anIBIS-guidedmulti-agentframeworkthatconstrains each diagnostic hypothesis with traceable evidence and structured clinical arguments. –WeintroduceHierarchicalDiseaseRelationChainstoorganizediagnostichypotheses with disease progression and comorbidity relations, boosting logical consistency and evidence faithfulness of generated clinical reports. –We evaluate MedCollab on ClinicalBench and MIMIC-IV. Results reveal it surpasses mainstream LLMs and medical multi-agent methods in diagnostic accuracy, evidence consistency, and clinical reasoning quality.

---

<!-- Page 3 -->

MedCollab for Clinical Diagnostic Reasoning 3


### 2 Related Work


Clinical LLMs have improved medical QA, diagnostic dialogue, and clinical text generation via biomedical pretraining, instruction tuning, and retrieval augmentation [21,19,3,22]. AMIE further explores diagnostic conversation and differential diagnosis [14]. Yet most methods focus on isolated QA, dialogue, or singlestep diagnosis, with limited modeling of consistency among diagnostic evidence, differential/final diagnosis, and treatment planning. This motivates a full-cycle diagnostic framework to compile multi-step clinical reasoning into consistent, evidence-based reports. Medicalmulti-agentsystemssimulatecollaborativeclinicalreasoningthrough role-specialized agents and multi-round discussion [20,9], department collaboration [23], virtual multidisciplinary reasoning [2], modular differential diagnosis [17], tool-use and multimodal reasoning [11], and contradiction reduction [12]. However, their intermediate reasoning is often free-form or task-specific, not unified and evidence-traceable. They also seldom model disease progression, complications, and comorbidities as explicit relations among hypotheses. These gaps motivate a more structured, clinically consistent framework. 3 Methodology: MedCollab Overview.As shown in Fig. 2, the framework first dynamically recruits relevant specialist agents and exam agents (Sec. 3.1). Active agents apply IBIS rules to standardize reasoning and produce reliable structured judgments (Sec. 3.2). These results are arranged into HDRC to resolve logical conflicts and reflect disease progression (Sec. 3.3). Finally, a General Practitioner (GP)-led consensus module evaluates reasoning logic and adjusts agent weights to optimize the overall system (Sec. 3.4). 3.1 Preliminaries: Dynamic Agent Recruitment Given patient caseSwith complaint, history, physical exam, and raw findings, the GP agent performs coarse-grained triage to recruit two types of agents: specialist agents and exam agents. The specialist poolAspec contains 23 common clinicaldepartmentagents,whiletheexam-agentpoolA exam containspathology, laboratory medicine, and radiology agents. Specialist agents are selected by relevance ranking, whereas exam agents are recruited according to the examination items available inS. The GP agent assigns each specialist agent a relevance scorep(Ai|S)∈[0,1] based onS; higherp(A i|S)indicates a closer domain–case match. The top five specialist agents form the initial pool: A0 = Top5,Ai∈Aspec p(Ai|S),(1) whereA spec denotes the specialist-agent pool andp(Ai|S)is the GP-estimated relevance of specialist agentAi to the patient case.

---

<!-- Page 4 -->

4 Y. Zhan et al. ⑤ Consensus Formation: CONSTRAINT FRAMEWORK ① Clinical Data Analysis and Triage Multiple rounds of discussion


### Clinical Record


· Chief Complaint· Medical History· Physical Exam· Exam Results


### Triage Agent Neurology


'SPulmonology


### Dynamic Recruitment


Evidence-Only Rigid source traceability for all diagnosticarguments. ②Examination Interpretation Examinationresults Exam Interpretation StructuredAgent Exam Reports Evidence-Only Protocol ③ Preliminary Diagnosis Relevance Filtering d Evidence Chain Construction dwo Diagnosis=Issue+Position+ Specialist Exit Argument(Knowledge,Evidencescore) Preliminary+Differential diagnosis ④ Quality Control and Logic Audit


### Logic Scoring Relation Modeling


Q(zμ)=aES(z) +a?KS(z,u)+a,HP(zμ) +a CS(zμ) D?→D?→….→DndvGP Arg. Irrelevant Arg. 6o


### Irrelevan



### Discussion


Arg d VOTE 古


### Optional Weight



### Chgin



### Yes Update



### ad VOTE


∠ 72


### YesLead VOTE


≤1?


### Exam YesReports


Logic-Weighted GP-audited voting power adjusted by reasoning quality. RAG Access the medical knowledge base whengenerating evidence ⑥ Treatment Plan Developing Hospitalization SurgicalPlan Recommendations Pharmacological Dietary &Therapy Lifestyle 目 ⑦ Final report generation


### Medicalcompliance reviewand correction



### Compliance SpecialReview Agent


自


### Clinical Case Summary



### Differential diagnosis



### Disease Relation Chain



### Diagnosis Basis



### Therapeutic Principle



### Treatment Plan


Fig. 2.The pipeline of MedCollab. The framework supports full-cycle clinical diagnosis through dynamic agent recruitment, IBIS-guided argumentation for traceable reasoning, and the construction of HDRC optimized by multi-round consensus. The recruited exam agents convert raw findings into structured exam reports, which are merged with the original record as evidence baseE. Each specialist agentthenself-verifies:itremainsactiveonlyifitidentifiesatleastonein-domain condition supported by evidence spans inE; otherwise, it exits. The remaining specialists form the active deliberation set: Aact ={A i∈A 0|Output(A i)̸=∅}.(2) This two-stage design favors recall during initial triage while reducing irrelevant arguments in subsequent multi-agent deliberation. 3.2 IBIS-Structured Argumentation for Diagnostic Reasoning MedCollab represents each specialist’s diagnostic output using the Issue-Based Information System (IBIS) protocol. For each active specialist agentAi∈A act, the diagnostic output is defined as a set of structured IBIS tuples: Di ={z ik}Ki k=1, z ik = (I ik,P ik,Arg ik,E ik,R ik),(3) whereK i is the number of diagnostic hypotheses proposed by agentAi. Issue (Iik)denotes the clinical question under investigation, such as what explains a patient’s symptom, abnormal exam result, or disease progression. Position (Pik)denotes a proposed diagnostic hypothesis, such as “rib fracture” or “hemothorax”. Argument (Argik)provides the clinical rationale that connects the diagnostic hypothesis with patient-specific evidence and medical knowledge. Evidence (Eik)is a subset of the evidence baseE, including traceable patientspecific evidence spans from the chief complaint, history, physical examination, laboratory results, imaging findings, or structured exam reports.

---

<!-- Page 5 -->

MedCollab for Clinical Diagnostic Reasoning 5 Reference knowledge (Rik)contains both parametric medical knowledge elicited from the backbone LLM and external medical evidence retrieved from PubMed. It is used to support the diagnostic argument and to check whether the proposed position is medically plausible. A diagnostic position is considered valid by the verifier only when its key claims inArg ik are linked to at least one patient-specific evidence span inEik and one medical knowledge span inRik.


### 3.3 Hierarchical Disease Relation Chain Construction


Flat diagnostic labels can identify possible diseases but often fail to express the relations among primary conditions, downstream complications, and co-existing diseases. MedCollab constructs a Hierarchical Disease Relation Chain. LetPbe the accepted diagnostic positions after evidence verification: P={P ik|A i∈A act, zik∈D i, Q(zik)≥τ z},(4) whereQ(z ik)is the verifier score defined in Sec. 3.4, and we setτz to0.7. HDRC uses two explicit relation operators: disease progression or downstream pathological relation(→), and comorbidity or co-existing disease relation (+). HDRC candidate chainsHare generated from the accepted diagnostic positions by constructing a candidate relation graph. Candidate HDRCs are then enumerated from this relation graph. A candidate disease relation chainHj is defined as: Hj =d 1 r1 d2 r2···r Lj−1 dLj, r ℓ∈{→,+},(5) whered ℓ∈PisadiagnosticpositionandL j isthenumberofdiagnosticpositions in the chain. For example, a trauma-related case may be represented as: Trauma→Rib Fracture→Hemothorax→Anemia.(6) The operator→denotes a clinically plausible disease progression, complication, or downstream pathological relation supported by patient evidence and medical knowledge. The operator+denotes comorbid or co-existing conditions that should be jointly considered in diagnosis and treatment planning.Multiple co-existing conditions can be represented in one HDRC through repeated+ operators. The confidence score of a candidate HDRC is computed by aggregating verifier-supported relation evidence: Score(Hj) = Lj−1X ℓ=1 X Ai∈Adℓ ,dℓ+1 ,rℓ wi·q i,ℓ,j,(7) whereA dℓ,dℓ+1,rℓ isthesetofagentsthatproposeorsupporttherelation(d ℓ,d ℓ+1,r ℓ), wi is the current weight of agentAi, andq i,ℓ,j is the verifier-supported relationlevel quality score computed by the unified verifier scoring function in Sec. 3.4.

---

<!-- Page 6 -->

6 Y. Zhan et al. The final HDRC is selected as the highest-scoring chain under evidence coverage and contradiction constraints: H∗ = arg max Hj∈H Score(Hj).(8) 3.4 Verifier-Guided Consensus Optimization and Logic Auditing MedCollab employs a verifier-guided consensus mechanism to optimize multiagent diagnostic reasoning. The GP agent coordinates multi-round deliberation and aggregates verifier scores computed from evidence support, medical knowledge support, plausibility, and contradiction detection. The verifier applies a unified scoring function to both diagnostic positions and HDRC relations: V(x) = αeES(x) +α kKS(x) +α pPS(x) +α c(1−CS(x)) αe +α k +α p +α c .(9) wherexcan be either an IBIS tuple or a candidate disease relation.ES(x)measures patient-evidence support,KS(x)measures medical-knowledge support, PS(x)measures plausibility, andCS(x)measures contradiction with patient evidence or medical knowledge. For IBIS tuples,PS(x)denotes hypothesis plausibility; for HDRC relations, it denotes relation plausibility. The coefficientsαe, αk,α p, andα c regulate the relative contribution of these components, and all are initialized to 1. All component scores are assigned by the verifier agent under a fixed scoring rubric and normalized to[0,1]. For each IBIS tuplezik, the diagnostic quality score is computed as: Q(zik) =V(z ik).(10) For each candidate HDRC relation(dℓ,d ℓ+1,r ℓ)supported by agentA i, the relation-level quality score is computed as: qi,ℓ,j =V(A i,d ℓ,d ℓ+1,r ℓ).(11) For each active specialist agentAi∈A act, the logical inconsistency score at roundtis defined as: σ(t) i = 1− 1 Ki KiX k=1 clip(Q(zik),0,1),(12) where a higherσ(t) i indicates weaker evidence grounding, poorer knowledge support, lower plausibility, or stronger contradiction. All active agents are initialized with uniform weightsw(0) i = 1. Agent weights are updated through a normalized exponential penalty: ˜w(t+1) i =w (t) i exp(−λσ(t) i ), w (t+1) i = ˜w(t+1) i P Am∈Aact ˜w(t+1) m ,(13)

---

<!-- Page 7 -->

MedCollab for Clinical Diagnostic Reasoning 7 whereλ= 0.8is the penalty coefficient. This update downweights agents with repeated unsupported or contradictory arguments while preserving those grounded in patient evidence and medical knowledge. The consensus process iterates until the selected HDRC and final diagnosis remain unchanged for two consecutive rounds or the maximum number of deliberation rounds (T= 4) is reached. The final report is generated from the accepted IBIS tuples and the selected HDRC, covering the diagnostic basis, differential diagnosis, final diagnosis, therapeutic principle, and treatment plan.


### 4 Experiments and Results



### 4.1 Experimental Setup


Datasets and Data Processing.We evaluate MedCollab on two clinical datasets: (1) ClinicalBench [23], which contains 1,500 bilingual English–Chinese clinical cases. This bilingual setting supports evaluation in Chinese clinical diagnostic scenarios while preserving cross-lingual comparability. (2) MIMIC-IV [8], from which we curated 983 cases. To ensure cross-dataset consistency, MIMIC-IV records were reformatted into a standardized clinical-case schema aligned with ClinicalBench. DeepSeek-V4-Pro was utilized as an auxiliary processing tool to map content to the target schema. After processing, a randomly sampled subset of the processed MIMIC-IV cases was further reviewed by human clinicians for consistency. The construction and audit procedure is detailed in Appendix A.1. Evaluation Metrics.We assess model performance across two primary dimensions: diagnostic precision and clinical reasoning quality. For diagnostic precision, we evaluate triage routing using Department Classification Accuracy (DCA) andmonitor hallucination suppression via Medical Factual Consistency (Entity-F1) [13]. The core diagnostic performance is measured by Accuracy (ACC), which assesses whether the primary diagnosispi generated T able 1.Comparison of Diagnostic Precision on ClinicalBench (CB) and MIMIC-IV. Values are scaled by 100 (%). Results are presented asV alueCB / V alueM IM IC. Method ACC CDR Entity-F1 DCA Cdept


### Leading LLMs


HuatuoGPT-o1-8B [3] 42.9/32.6 32.7/23.9 29.1/26.6 76.7/59.8 80.8/82.5 Baichuan4-Turbo [25] 53.9/47.1 41.3/29.1 35.1/39.7 77.4/59.7 98.0/98.0 GPT-4o [16] 65.5/53.4 56.5/36.6 32.3/33.7 86.2/64.9 100.0/100.0 Gemini-3-Flash [6] 66.1/55.0 57.0/41.8 37.2/36.3 87.6/71.6 100.0/100.0 GLM-4.7 [1] 66.9/51.6 59.3 /37.6 30.5/32.8 88.5 /68.4 100.0/100.0 Qwen3-Max [24] 66.9/54.1 56.7/37.1 27.8/31.7 84.5/64.0 100.0/100.0 Qwen3-8B [24] 52.9/44.9 39.6/28.6 31.8/37.8 72.6/65.5 97.6/98.1 Multi-Agents MedLA [12] 63.4/49.6 54.3/35.0 32.1/35.8 85.7/64.7 99.9/100.0 ClinicalAgent [23] 68.7/51.6 51.3/29.2 25.6/28.8 75.6/54.3 100.0/100.0 MEDDxAgent [17] 36.9/31.8 -/- 26.8/26.0 -/- -/- MedCollab(Ours) 76.9/57.7 72.4/48.336.7 /37.8 94.3/83.7 100.0/100.0

---

<!-- Page 8 -->

8 Y. Zhan et al. T able 2.Clinician-involved Deepseek-V4-Pro-assisted evaluation of generated diagnostic reports. Results are presented as ValueCB / ValueMIMIC. Model Fluency Relevance Completeness Medical Correctness


### Leading LLMs


HuatuoGPT-o1-8B [3] 4.60/4.91 3.25/3.30 2.60/2.91 2.40/2.55 Baichuan4-Turbo [25] 4.89/4.98 3.72/3.73 3.06/3.27 2.96/3.11 GPT-4o [16]5.00/5.004.53/4.14 3.89/3.68 3.83/3.32 Gemini-3-Flash [6] 4.51/4.84 4.23/4.61 4.09/4.43 3.17/3.80 GLM-4.7 [1] 4.96 /5.004.36/4.66 4.04/4.27 3.77/4.05 Qwen3-Max [24]5.00/5.004.62/4.50 4.51/4.48 4.17/3.86 Qwen3-8B [24] 4.94/4.89 3.57/3.43 3.19/3.18 2.79/2.57 Multi-Agents MedLA [12]5.00/5.004.51/4.52 4.17/4.14 3.96/4.02 ClinicalAgent [23]5.00/5.004.91 /4.82 4.55/4.16 4.66 /4.41 MedCollab(F ull) 5.00/5.00 4.93/4.87 4.67/4.63 4.81/4.66 by the system matches the normalized ground truthGi,1: ACC= 1 N NX i=1 I(Norm(p i) =Norm(G i,1)),(14) whereNorm(·)denotes medical synonym normalization. To evaluate the framework’s ability to simultaneously predict the correct department routing and disease diagnosis in complex cases involving multiple comorbidities, we also report Comprehensive Diagnostic Rate (CDR): CDR= PN i=1Sguide(i)×S diagnosis(i) N ,(15) whereS guide(i)andS diagnosis(i)are indicator functions for correctness of the i-th sample in the guide and diagnosis tasks, respectively, taking value 1 if the prediction is correct and 0 otherwise, andNis the total number of test samples. We also report Department Consistency (Cdept), which measures whether the department predicted by the system matches a pre-defined valid department, serving as a complementary indicator of triage routing reliability. Movingbeyondflatlabels,weassessthelogicalcoherenceofgeneratedreports across four structured sections: Diagnostic Basis (DB), Differential Diagnosis (DD), Therapeutic Principle (TP), and Treatment Plan (TX). Standard lexical overlap metrics such as BLEU and ROUGE-L are reported for textual similarity, but they often fail to capture medical synonyms or critical negations. We therefore prioritize RaTEScore [26], an entity-aware semantic metric designed to assess causal logic and clinical truthfulness in reasoning chains. Multi-Agent Baseline Evaluation.For agent baselines, we adapt each framework to our evaluation protocol. MEDDxAgent is evaluated using its top-1 extracted diagnosis and final DDx rationale, while MedLA is adapted from its original multiple-choice setting. Metrics unavailable under the original task design are reported as missing.

---

<!-- Page 9 -->

MedCollab for Clinical Diagnostic Reasoning 9 ClinicalBench-BLEU ClinicalBench-ROUGE-L ClinicalBench-RaTEScore


### DD DD DD


2.0 14.0 51.0 1.5 12.9 48.6 1.0 11.8 46.2 0.5 10.6 43.9 TX 1.0—0.9-0.8--0.6 3.5—5.5—7.5 9.5 DB TX13.0-11.8-10.5-9.2 18.0-20.0-22.0 24.0 DB TX 38.0-36.9-35.8 34.6 52.2 55.5-58.8-62.0 DB 0.8 13.6 39.9 1.0 14.8 41.8 1.2 15.9 43.6 1.5 17.0 45.5


### TP TP TP


MIMIC-IV-BLEU MIMIC-IV-ROUGE-L MIMIC-IV-RaTEScore


### DD DD DD


1.0 8.5 23.0 0.8 7.1 22.2 0.5 5.8 21.5 0.2 4:4 20.8 TX 1.5—1-.2—41.0—0.8- 2.83.5-4.2—5.0 DB TX17.5-15.4-13.2-11.1- 15.5-18.0-20.5-23.0 DB TX38.0-36.5-35.0-33.5 48.0-49.5-51.0-52.5 DB 1.0 16.1 38.9 1.5 18.2 39.8 2.0 20.4 40.6 2.5 22.5 41.5


### TP TP TP


HuatuoGPT-01-8B Baichuan4-Turbo GPT-4o Gemini-3-Flash GLM-4.7 Qwen3-Max Qwen3-8B MedLA ClinicalAgent MedCollab(Ours) Fig. 3.Radar chart comparison of multidimensional report quality metrics (BLEU, ROUGE-L, and RaTEScore) across four clinical dimensions (DB, DD, TX, and TP) on ClinicalBench and MIMIC-IV. Clinician-involved LLM-assisted Evaluation.We evaluate generated reports with clinician and LLM assistance using a 1–5 rubric (Fluency, Relevance, Completeness, Medical Correctness) . We sampled up to 6 cases per department, yielding 144 ClinicalBench cases and 160 MIMIC-IV cases with anonymized model identities. For each department, two chief physicians independently rated two few-shot cases with criterion-level rationales; DeepSeek-V4-Pro then used these physician-provided rationales to score the remaining cases.


### 4.2 Main Results and Analysis


We evaluate MedCollab against leading LLMs and specialized medical multiagent systems across both datasets. For fair comparison, all multi-agent baselines and MedCollab are implemented with GPT-4o as the backbone LLM, while the GPT-4o baseline represents direct single-model inference. All methods use temperature 0, a maximum output length of 4096 tokens, the same evidence access, and consistent report specifications where applicable. Diagnostic Precision.As shown in Table 1, MedCollab gains top ACC on ClinicalBench and MIMIC-IV, surpassing the best baselines by 8.2 and 2.7 percentage points respectively. It also achieves optimal CDR and DCA, reflecting

---

<!-- Page 10 -->

10 Y. Zhan et al. T able 3.Ablation study on the ClinicalBench and MIMIC-IV dataset. Results are presented as ValueCB / ValueM IM IC. Method ACC Entity-F1 DB RaTE DD RaTE TX RaTE w/o Logic Auditing 49.7/41.5 29.6/32.9 51.7/46.8 46.6/22.0 37.5/34.9 w/o HDRC 52.9/40.2 31.0/32.6 51.7/45.3 46.2/21.9 37.0/35.0 MedCollab (F ull) 76.9/57.7 36.7/37.8 62.0/52.1 50.8/23.0 37.6/36.6 better combined diagnosis-department judgment and stable agent allocation. MedCollab achieves competitive Entity-F1 while substantially improving ACC, CDR, and DCA, suggesting that IBIS-guided reasoning helps preserve entitylevel factual consistency while improving diagnostic decision quality. Clinical Reasoning Quality.Fig. 3 shows that MedCollab achieves strong RaTEScore performance across diagnostic basis, differential diagnosis, therapeutic principle, and treatment plan, especially on evidence-sensitive reasoning dimensions. Although some LLMs obtain competitive BLEU scores, their lower RaTEScore indicates that surface overlap does not necessarily reflect clinically faithful reasoning. Table 2 further confirms that MedCollab achieves the best overall relevance, completeness, and medical correctness under clinician-involved LLM-assisted evaluation. After quantitative assessment, Fig. 4 displays a qualitative case of diagnostic report generation. In the case study, MedCollab can generate standardized reports matching reference results and provides additional treatment suggestions that were marked as acceptable by clinicians during case review.


### 4.3 Ablation Study


To evaluate the contribution of each core component, we conducted an ablation study on ClinicalBench and MIMIC-IV, with results presented in Table 3. Impact of Logic Auditing.Removing the Logic Auditing mechanism yields the largest degradation, with ACC dropping from 76.9% to 49.7% on ClinicalBench, suggesting that verifier-guided logic auditing contributes to more consistent inter-specialist reasoning. Impact of Relation Chain.Removing HDRC reduces ACC from 76.9% to 52.9% and DB RaTEScore from 62.0% to 51.7%, suggesting that relation modeling contributes to diagnostic coherence.


### 5 Conclusion


We presented MedCollab, an IBIS-guided multi-agent framework for full-cycle clinical diagnosis and diagnostic report generation. By combining dynamic specialist recruitment, evidence-traceable IBIS argumentation, Hierarchical Disease Relation Chains, and verifier-guided logic auditing, it transforms fragmented diagnostic predictions into structured and pathology-aware clinical reasoning. Experiments on ClinicalBench and MIMIC-IV show that MedCollab consistently improves diagnostic accuracy, evidence consistency, and clinical reasoning

---

<!-- Page 11 -->

MedCollab for Clinical Diagnostic Reasoning 11 quality over leading LLMs and medical multi-agent baselines. Ablation results further suggest that both Logic Auditing and HDRC contribute to coherent disease-relation reasoning. The bilingual English–Chinese evaluation also makes the benchmark setting more aligned with Chinese clinical NLP scenarios while preserving cross-lingual comparability. Acknowledgments.We gratefully acknowledge support from the National Key Research and Development Program of China (No. 2023YFC2706400). Disclosure of Interests.The authors declare no competing interests.


### MedCollab


(a) Diagnosis Result 【Clinical Department】 <GT> Breast Surgical 【Preliminary Diagnosis】 Invasive breast cancer, + Hypertension + Vertigo doctor :diagnosis is Breast Department,


### Department


non-special type.


### more specific


Oncology,Geriatrics,Neurology <GT> 1.Malignant breast tumor2. Hypertension3.Vertigo syndrome Correct and specificdepartmentclassification anddiagnosis results (b) Diagnostic Basis {position:Invasive breast cancer,non-special type, Arguments summary: {core reasoning:1.The patient presents with a rapidly growing breast lump, peau d'orange, and nipple retraction, which are clinicalsigns strongly suggestive of breast cancer…., key evidence:[{source: clinical case summary: The lump grew rapidly and is now about the size of anegg. The skin of the left breast was edematous,with visible peaud'orange...}]}, {position:Hypertension.... ,.….} relation_reason:Hypertension and vertigo arechronic, coexisting conditions that are not directlyinfluenced or caused by the breast cancer... <GT>1.The patient discovered a lump in her leftbreast for 3 months.2.The patient was sitting with edema of the leftbreast skin, visible peau d'orange, retraction ofthe left nipple….swollen lymph nodes could bepalpated in the left axilla, about 1.5×1cm in size.3. Color Doppler ultrasound shows: irregular solid nodule in the left breast(BI-RADS 4a). 1. Clear and structured reasoning.2. The diagnostic process involved physicalexamination,imaging studies, and pathology, whichwas in line with clinical logic. (c) DD and Treatment 【Differential Diagnosis】1.Benign breast conditions: Excluded due to rapid growth,..andimaging findings suggestive ofmalignancy.2.Mastitis or breast abscess:.. <GT> 1.Mammary gland adenoma:There are no enlarged lymph nodesin the armpit, and the definitivediagnosis relies on pathologicalexamination.2.Mammary hyperplasia:.. 【Treatment Plan】 1.Surgical intervention: Consideration for mastectomy orlumpectomy with biopsy ..6.Management of hypertension:... 7.Management of vertigo: ... <GT> Exclude contraindications,perform a biopsy of the leftbreast mass. MedCollab provides inspectionsuggestions and then offers morecomprehensive treatment plans. HuatuoGPT-01-8B Missing Wrong WrongParts Answer evidence 【Preliminary Diagnosis】 1.Breast Cancer 2.Elevated CA15-3 Levels 【Differential diagnosis】None 【Diagnostic Basis】 1.Rapid growth of the breast lump.2.Suspicious imaging findings on ultrasound, mammogram.3.Elevated tumor marker CA15-3. doctor :Treats CA15-3 elevation as diagnosis,Fails to generate differential diagnosis and The diagnosticbasis is overly simplistic and fails to includecrucial evidence such as pathological confirmation, physical examination, and specific imaging features. Gemini-3-flash WrongEvidence【Principal Diagnosis】 Left breast cancer(cT4bN1Mx) 【Diagnostic Basis】 1.Ultrasound, mammography, and MRI all categorized thelesion as BI-RADS 5. 2.3.5x1cm palpable left axillary lymph node. doctor :Misstates BI-RADS categories, Hallucinates lymph node size and The cT4bN1Mx stage was directlygiven, but the original data did not provide. Qwen3-Max Evidence WrongExtrapolation Answer 【Preliminary Diagnosis】 1.Invasive breast carcinoma, non-special type(left breast) 2.Hypertension(well-controlled). 3.Vertigo (history, currently stable). 4.Mild hypoalbuminemia. 5.Hypercholesterolemia.6.Thrombocytosis. 【Treatment Plan】 .....Honitor platelet count to assess for reactivethrombocytosis vs. other causes; likely reactive givenmalignancy... doctor :model included Mild hypoalbuminemia,Hypercholesterolemia and Thrombocytosis in theoriginal preliminary diagnosis. As a result, the focusof the diagnosis shifted. GPT-4o EvidenceExtrapolation 【Diagnostic Basis】 Spiculation, lobulation, pleural involvement, and axillarylymph node enhancement on ultrasound, mammography, and MRI. doctor :The original images mainly indicated breastlesions, chest wall metastasis or abnormal axillarylymph nodes, but not clearly show pleural involvement.The pleural involvement is an unproven extension. Fig. 4.A case study on the generated diagnosis report. Green indicates content that is consistent with the ground truth, red indicates errors, yellow indicates more detailed classifications accepted by clinicians, and blue indicates supplementary information recognized by clinicians, but this information is not included in the ground truth.

---

<!-- Page 12 -->

12 Y. Zhan et al.


### References


1. AI, Z.: GLM-4.7: Advancing the Coding Capability and Complex Reasoning (2026) 2. Chen, H., Li, W., Jia, J., Chen, Y., Pang, X., Chen, Y.L., Gonghui, L., Wang, H., Bu, J., Wu, L.: Beyond the Individual: Virtualizing Multi-Disciplinary Reasoning for Clinical Intake via Collaborative Agents. In: Findings of the Association for Computational Linguistics: ACL 2026. pp. 16074–16101. Association for Computational Linguistics (Jul 2026) 3. Chen, J., Cai, Z., Ji, K., Wang, X., Liu, W., Wang, R., Wang, B.: Towards Medical Complex Reasoning with LLMs through Medical Verifiable Problems. In: Findings of ACL 2025. pp. 14552–14573 (2025) 4. Choi, J.J., Gribben, J., Lin, M., Abramson, E.L., Aizer, J.: Using an experiential learning model to teach clinical reasoning theory and cognitive bias: an evaluation of a first-year medical student curriculum. Medical Education Online28(1), 2153782 (2023) 5. Conklin, J., Begeman, M.L.: gIBIS: a hypertext tool for exploratory policy discussion. ACM Transactions on Information Systems6(4), 303–331 (1988) 6. DeepMind, G.: Gemini 3: Frontier Intelligence Built for Speed and Reasoning (2025) 7. Donroe, J.H., Egger, E., Soares, S., Sofair, A.N.: Clinical Reasoning: Perspectives of Expert Clinicians on Reasoning Through Complex Clinical Cases. Cureus16(1) (2024) 8. Johnson, A.E., Bulgarelli, L., Shen, L., Gayles, A., Shammout, A., Horng, S., Pollard, T.J., Hao, S., Moody, B., Gow, B., et al.: MIMIC-IV, a freely accessible electronic health record dataset. Scientific Data10(1), 1 (2023) 9. Kim, Y., Park, C., Jeong, H., Chan, Y.S., Xu, X., McDuff, D., Lee, H., Ghassemi, M., Breazeal, C., Park, H.W.: MDAgents: An Adaptive Collaboration of LLMs for Medical Decision-Making. In: NeurIPS 2024. vol. 37, pp. 79410–79452 (2024) 10. Kuntz, W., Ter Horst, R.J.: Issues as Elements of Information Systems (1970) 11. Li, B., Yan, T., Pan, Y., Luo, J., Ji, R., Ding, J., Xu, Z., Liu, S., Dong, H., Lin, Z., Wang, Y.: MMedAgent: Learning to use medical tools with multi-modal agent. In: Findings of EMNLP 2024. pp. 9815–9833 (2024) 12. Ma, S., Huang, J., Zhang, F., Wu, J., Shen, Y., Fan, G., Zhang, Z., Zang, Z.: MedLA: A logic-driven multi-agent framework for complex medical reasoning with large language models. In: Proceedings of AAAI 2026. vol. 40, pp. 845–853 (2026) 13. Manning, C.D.: Introduction to Information Retrieval. Syngress Publishing (2008) 14. McDuff, D., Schaekermann, M., Tu, T., Palepu, A., Wang, A., Garrison, J., Singhal, K., Natarajan, V., Matias, Y., Liu, Y., et al.: Towards accurate differential diagnosis with large language models. Nature642(8067), 451–457 (2025) 15. Meyer, A.N., Giardina, T.D., Khawaja, L., Singh, H.: Patient and clinician experiences of uncertainty in the diagnostic process: Current understanding and future directions. Patient Education and Counseling104(11), 2606–2615 (2021) 16. OpenAI: Hello GPT-4o (2024) 17. Rose, D.P., Hung, C.C., Lepri, M., Alqassem, I., Gashteovski, K., Lawrence, C.: MEDDxAgent: A Unified Modular Agent Framework for Explainable Automatic Differential Diagnosis. In: Proceedings of ACL 2025. pp. 13803–13826 (2025) 18. Rutter, P.: The importance of clinical reasoning in differential diagnosis for nonmedical prescribers, nurses and pharmacists. Clinics in Integrated Care31, 100271 (2025)

---

<!-- Page 13 -->

MedCollab for Clinical Diagnostic Reasoning 13 19. Singhal, K., Tu, T., Gottweis, J., Sayres, R., Wulczyn, E., Amin, M., Hou, L., Clark, K., Pfohl, S., Cole-Lewis, H., et al.: Toward expert-level medical question answering with large language models. Nature Medicine31, 943–950 (2025) 20. Tang, X., Zou, A., Zhang, Z., Li, Z., Zhao, Y., Zhang, X., Cohan, A., Gerstein, M.: MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning. In: Findings of ACL 2024. pp. 599–621 (2024) 21. Wu, C., Lin, W., Zhang, X., Zhang, Y., Xie, W., Wang, Y.: PMC-LLaMA: toward building open-source language models for medicine. Journal of the American Medical Informatics Association31(9), 1833–1843 (2024) 22. Xiong, G., Jin, Q., Lu, Z., Zhang, A.: Benchmarking Retrieval-Augmented Generation for Medicine. In: Findings of ACL 2024. pp. 6233–6251 (2024) 23. Yan, W., Liu, H., Wu, T., Chen, Q., Wang, W., Chai, H., Wang, J., Zhao, W., Zhang, Y., Zhang, R., et al.: ClinicalLab: Aligning Agents for Multi-Departmental Clinical Diagnostics in the Real World. arXiv:2406.13890 (2024) 24. Yang, A., Li, A., Yang, B., Zhang, B., Hui, B., Zheng, B., Yu, B., Gao, C., Huang, C., Lv, C., et al.: Qwen3 Technical Report. arXiv:2505.09388 (2025) 25. Zhang, H., Qiu, B., Feng, Y., Li, S., Ma, Q., Zhang, X., Ju, Q., Yan, D., Xie, J.: Baichuan4-Finance Technical Report. arXiv:2412.15270 (2024) 26. Zhao, W., Wu, C., Zhang, X., Zhang, Y., Wang, Y., Xie, W.: RaTEScore: A Metric for Radiology Report Generation. In: Proceedings of EMNLP 2024. pp. 15004– 15019 (2024) 27. Zhu, Z., Chen, H., Yan, Z., Zhang, D., Wu, Y., Zhan, Y., Cheng, W., Zhao, M., Gu, W., Chen, Y., Qin, F., Yu, G.: PathLens: A lightweight multimodal reasoner for in-depth pathology insights. Knowledge-Based Systems348, 116261 (2026)


### A Additional Evaluation Details


A.1 Dataset Construction DeepSeek-V4-Pro was used only to map source content into the unified schema; its prompt explicitly prohibited rewriting, completion, inference, and unsupported additions. Two clinical physicians reviewed a department-stratified random sample of 10% of cases, with at least five cases per department. No prohibited additions were identified in the reviewed samples. Fig. 5.Prompt used for DeepSeek-V4-Pro-based clinical case schema mapping.
