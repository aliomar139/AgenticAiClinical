# C04: Ong 2025, medication-safety clinical decision support

26 October 2026. Second primary-study pilot against [all 39 feature questions](../../archive/2026-10-27/research_simplification/research/shared_features.md). One-reader extraction; provisional coding rather than a completed risk-of-bias appraisal. Use Present, Absent, NR and NA as defined in [C03's coding rules](C03_Sandmann_2025_extraction.md), keeping the evidence and scope beside each status.

Ong JCL, Jin L, Elangovan K, et al. *Large language model as clinical decision support system augments medication safety in 16 clinical specialties*. Cell Reports Medicine 6(10), 102323 (2025). [DOI: 10.1016/j.xcrm.2025.102323](https://doi.org/10.1016/j.xcrm.2025.102323). Published online 24 September 2025; issue date 21 October 2025. [PubMed record](https://pubmed.ncbi.nlm.nih.gov/40997804/).

Source: [user-supplied main.pdf](../../papers/pilot_studies/C04_Ong_2025.pdf), 14 PDF pages, including STAR Methods. All page references below use PDF viewer pages. Text extraction needed an in-memory workaround for a duplicate embedded-font descriptor; the source PDF was not changed. Figures 1-5 and relevant methods pages were rendered; the results figures and proposed workflow were checked visually. Supplemental Figures S1-S3, Tables S1-S3, Data S1 and the authors' [code repository](https://github.com/Liyuan1Y/CDSS-LLM-Cookbook/tree/main) remain unchecked. Publisher/PMC access did not expose the supplemental files during this pass. Detailed prompts, participant-level data and model settings therefore remain incomplete.

## Why keep this paper in the pilot

**Retain as a clinical LLM decision-support study with pharmacists performing simulated medication reviews.** It adds implemented retrieval and a human-with-AI comparison to the earlier standalone-model pilot. The paper does not establish an autonomous clinical agent: its task decomposition follows a designed sequence, and integration with AI agents appears as future work on p. 8.

The authors call the study prospective, randomized by participant sequence, cross-over and open-label. Its tasks use fictional case vignettes derived from reported prescribing errors. Pharmacists are real participants; the study does not establish deployment in live patient care, even though its highlights and discussion use real-world language. Figure 4 is explicitly a proposed clinical workflow, including EHR/order verification and administration.

## Design and system details

| Field | Extracted information | Source |
| --- | --- | --- |
| Task | Detect drug-related problems (DRPs), identify the implicated medication and recommend a safe corrective action; review medication appropriateness. This is not a disease-diagnosis task. | pp. 3, 12-14 |
| Cases and errors | 40 complex fictional case vignettes containing 91 simulated prescribing-error scenarios. Adapted from institutional pharmacy intervention/error-reporting databases; each vignette has a clinical note and medication prescription. | pp. 3, 12 |
| Specialty range | Cardiology, colorectal surgery, endocrinology, emergency medicine, family medicine, gastroenterology, general surgery, general medicine, haematology, infectious disease, neurology, oncology, ophthalmology, respiratory medicine, urology and vascular surgery. Cases can span specialties. | p. 12 |
| Case demographics | Median age 65.5 years; range 17-86. Fifteen female and 25 male case subjects. These are vignette descriptors, not a recruited patient cohort or evidence of fairness testing. | p. 3, Table 1 |
| Pharmacists | Six registered pharmacists from two tertiary acute-care institutions: four with 2-5 years of post-licensure practice and two with over ten years. | pp. 3, 12 |
| Crossover task | Randomized sequence with versus without appended LLM output; at least one-day washout. Each round uses a fresh set of 7-8 vignettes, with a 1.5-hour review limit. Do not infer every pharmacist reviewed every case. | p. 12; Fig. 5 p. 8 |
| Compared conditions | Pharmacist alone, LLM alone and pharmacist with LLM output. No direct comparison against a traditional rule-based CDSS was performed. | pp. 4, 8 |
| Development models | Gemini Flash, Gemini 1.5 Pro, GPT-4 Turbo, GPT-4 omni and Claude 3.5 Sonnet, each tested natively and with RAG. An o4-mini secondary analysis is mentioned but its supplement was not read. | pp. 4, 12 |
| Selected co-pilot | Native Claude 3.5 Sonnet, selected after the model comparison. It is not the RAG system. Preserve the difference between tested development conditions and the deployed experimental co-pilot condition. | p. 4 |
| RAG implementation | LlamaIndex auto-merging retrieval; manually indexed drug names; 50 retrieved passages. Institutional monographs and dosing/use protocols supply context, organized into four drug-information sections. | pp. 12-13 |
| Fixed task decomposition | Designed medication questions retrieve context for individual tasks, followed by final LLM synthesis. Chain-of-thought prompting; model recommendations in SOAP format. This is not evidence of adaptive agent planning or multiple autonomous agent roles. | p. 13 |
| Generation and repetition | Native/RAG responses generated in triplicate; 1,200 outputs. Consecutive API calls in one session; detailed state/reset settings remain unchecked. Pharmacist responses use SBAR format. | pp. 13-14 |
| Reference | Experienced pharmacist/physician panel defines DRP and potential severity; at least one of each grades each scenario, with a third independent member resolving disagreements. PCNE/ASHP guide DRP coding; HAMEC grades potential harm. | p. 12 |
| Scoring | Correct response must identify the DRP/medication, propose an acceptable intervention and present no clinically significant patient risk under the expert rubric. Precision, recall, F1 and the authors' accuracy measure are reported. | pp. 13-14 |

## Findings, with the reported limits

Figure 2A (PDF p. 5) shows **61% co-pilot, 46% pharmacist alone and 51% LLM alone** for the authors' DRP accuracy measure. The 61%-46% contrast is a 15-percentage-point difference; the paper reports a 32.6% relative increase. It also reports no statistically significant overall difference among the modes (P=0.38, p. 4). Record the numerical direction and this uncertainty together; neither proves superiority or equivalence.

Their accuracy definition is the fraction of reference DRPs identified and numerically parallels recall. It is not the usual true-positive-plus-true-negative classification accuracy, nor the percentage of patients who benefit. Error scenarios, case vignettes, pharmacist participants and generated responses are distinct denominators.

Figure 3 (p. 6) shows serious-potential-harm errors detected in 19/29 cases for co-pilot, 13/29 for human only and 15/29 for LLM only (rounded 66%, 45% and 52%). For inappropriate dosage regimens, the direction reverses: co-pilot identifies 9/21 (43%), versus human-only 11/21 (52%). No separately verified subgroup significance test supports a claim that these contrasts establish a benefit or harm effect. These are error-detection endpoints; they are not measured adverse events or prevented patient injuries.

Claude 3.5 Sonnet's native condition performs better numerically than its RAG condition on the displayed accuracy (51% versus 49%; Fig. 1, p. 4). The most successful co-pilot configuration therefore does not demonstrate an advantage of retrieval. Other tested models show numerical RAG improvements. The paper discusses possible retrieval noise/knowledge conflicts, but does not isolate these as experimentally verified failure causes.

## All 39 feature decisions

The paper is the coding unit, while the evidence column identifies which arm supports a finding. A Present mark from the RAG development comparison does not mean the selected native co-pilot used RAG. Suggested future workflows stay separate from tested mechanisms.

| ID | Feature | Code | Evidence or reason | PDF pages |
| --- | --- | --- | --- | --- |
| F01 | Diagnosis and assessment | Absent | The evaluated task is medication appropriateness/DRP detection, not disease diagnosis, symptom assessment or diagnostic-risk prediction. | 3, 12-14 |
| F02 | Treatment support | Present | Detects prescribing problems and recommends drug-therapy changes or other corrective actions. | 3, 12-14 |
| F03 | Documentation and summaries | Present | LLM recommendations generated as SOAP documentation; pharmacists write SBAR notes. EHR note insertion and patient summarization in Fig. 4 remain proposed. | 7, 13 |
| F04 | Patient education and counseling | Absent | Defined experimental tasks concern professional medication review, not patient education/counseling. | 12-14 |
| F05 | Medical specialty | Present | Sixteen named specialties; cases can involve more than one. | 12 |
| F06 | Target users | Present | Registered pharmacists actually use appended LLM outputs in the experiment; expertise and institutions are described. | 3, 12 |
| F07 | Model and version | Present | Five named model conditions plus native/RAG configurations; exact snapshots/settings require supplement/code checking. | 4, 12 |
| F08 | One agent or several | NA | No study-defined agent architecture. A final synthesis LLM after fixed subtasks does not by itself establish a multi-agent system. | 8, 13 |
| F09 | Information from clinical notes or records | Present | Each input contains a fictional clinical note plus prescription, adapted from institutional reported-error material. This is not direct live-EHR access. | 12 |
| F10 | More than one input type | NR | Clinical note and prescription content are combined, but both are described as text; the checked material does not establish distinct modalities or separately structured input formats. Sample input Fig. S1 remains unchecked. | 5-6, 12 |
| F11 | Finding outside information | Present | Development RAG conditions retrieve institutional drug references using LlamaIndex. Selected co-pilot is native Claude, so retrieval does not apply to every arm. | 4, 12-13 |
| F12 | Sources behind answers | NR | Retrieval is described, but answer-level source links/provenance are not established in the checked main paper. | 12-13 |
| F13 | Breaking a task into steps | Present | Fixed medication subquestions feed final clinical synthesis. Code as predefined decomposition, not adaptive planning. | 13 |
| F14 | Choosing and using tools | NR | Fixed retrieval/API implementation is described, without establishing model-directed choice or execution of an external tool. Researcher API calls alone do not establish this mechanism. | 12-14 |
| F15 | Reviewing and correcting answers | NR | Triplicate generation measures reproducibility; no checking-and-revision loop is reported. | 13-14 |
| F16 | Keeping information over time | NR | Calls occur in one session, but persistent case memory, case isolation and retained state are not established. | 14 |
| F17 | Different agent roles | NA | No collaborating autonomous agent roles established. Fixed subtask/synthesis components are not enough. | 13 |
| F18 | Reaching agreement between agents | NA | Expert-panel consensus is human reference development, not agent agreement. | 12-13 |
| F19 | Human approval and intervention | NR | Pharmacists perform the medication-review task using LLM output, but explicit action-approval/stop/takeover controls are not established in the experiment. Order verification/intervention gates in Fig. 4 are proposed. | 7, 12-13 |
| F20 | Withholding uncertain answers or asking for help | NR | No uncertainty-triggered abstention/escalation threshold. Proposed referral of flagged DRPs is not uncertainty-triggered deferral. | 7, 12-14 |
| F21 | Unsupported, wrong or missing information | Present | DRP omissions, false suggestions, unsafe recommendations and potential harm are assessed through an expert reference/rubric. This is not a dedicated hallucination-rate estimate. | 3-6, 12-14 |
| F22 | Failures during tools or teamwork | NR | Retrieval noise and knowledge conflicts are discussed as possible RAG failure causes; no verified tool-call/team-failure assessment. | 7, 12-14 |
| F23 | Recovering or undoing actions | NA | No operational medication/EHR action or rollback workflow is tested. Corrective therapy suggestions are advice, not undoing executed model actions. | 7, 12-14 |
| F24 | Protecting patient information | NR | Ethics exemption and absence of identifiable patient data are stated; no system privacy mechanism is evaluated. | 12 |
| F25 | Security threats and protections | NR | No attack or security-control evaluation reported in checked material. | 12-14 |
| F26 | Explaining decisions | NR | Chain-of-thought prompting and proposed conversational explanations are described; actual clinician-facing rationale content/assessment requires prompt/output checking. Do not infer explanation faithfulness. | 6, 8, 13 |
| F27 | Records of actions and decisions | NR | Sample data/code availability does not establish an execution audit trail or action log. | 9, 12-14 |
| F28 | Correctness or prediction performance | Present | Accuracy as defined by the authors, precision, recall and F1 against expert DRP reference. Preserve metric definitions and F1 discrepancy. | 4-6, 13-14 |
| F29 | Completing a whole task | NA | Outcome assesses recommendation/DRP-identification outputs, not completion of an executed medication-care workflow. | 7, 13-14 |
| F30 | Text quality and completeness | NR | BERTScore, BLEU and cosine similarity compare repeated model outputs for consistency; they do not establish clinical-reference completeness, readability or a text-quality outcome. Record reproducibility separately. | 4, 14 |
| F31 | Who assesses results and what is compared | Present | Expert criterion standard; native/RAG models and human-only, LLM-only and co-pilot conditions. Traditional rule-based CDSS is not a tested comparator. | 4, 8, 12-14 |
| F32 | Whether confidence matches correctness | NR | No calibration or uncertainty-versus-correctness analysis; model accuracy alone is different. | 13-14 |
| F33 | Actual testing setting | Present | Prospective open-label crossover experiment with real pharmacist participants and fictional vignettes. No live patient-care deployment established. | 8, 12-14 |
| F34 | Testing in other sites or populations | NR | Participants from two hospitals do not establish independent-site patient-data validation; fictional scenarios derive from the stated institutional process. | 8, 12 |
| F35 | Differences in performance or access between groups | Absent | Limitations explicitly state that bias and fairness of output were not evaluated. Vignette age/sex descriptors are not subgroup performance tests. | 3, 8 |
| F36 | Time and computational cost | NR | No reported latency, token/computing cost or financial evaluation. The 1.5-hour participant review limit is a design constraint, not a runtime result. | 12-14 |
| F37 | Human workload and ease of use | NR | Pharmacist task performance is measured, but workload, usability and time saved are not reported as outcomes in the checked main paper. | 4-8, 12-14 |
| F38 | Patient outcomes or experience | Absent | Fictional cases; no measured patient injuries, hospitalizations, quality of life or patient experience. Potential harm grading is not an observed patient outcome. | 8, 12-14 |
| F39 | Monitoring changes after use begins | NA | No operational deployment or post-deployment monitoring period. Repeated API responses do not establish monitoring over time. | 12-14 |

Coding totals: **12 Present, 4 Absent, 17 NR and 6 NA**. These are provisional reporting decisions, not an efficacy or study-quality score. Human participant involvement is genuine even though no live patient-care outcome is studied.

## Source issues and appraisal questions

1. **F1 discrepancy:** the abstract (p. 2) reports co-pilot F1=0.59, while Results (p. 4) reports 0.49. Figure 2B visually sits near 0.59. Do not choose one silently or recompute the aggregate from mean precision/recall; case-level averaging can differ. Check source data/code before final use.
2. **Error/category counts:** most design/results passages use 91 error scenarios; Discussion p. 5 says 90. Limitations p. 8 describes five DRP categories, while Fig. 3 displays seven. Record the stated denominator and resolve the disagreements before pooled analysis.
3. **Effect claims:** overall P=0.38 accompanies numerical co-pilot improvements. Serious-error detection and the dosing-regimen decline are useful signals, without verified category-level significance here. The main paper reports one-way ANOVA; check handling of the crossover, case clustering, period/sequence effects and repeated responses before treating estimates as independent observations.
4. **Scope and selection:** the co-pilot is the best native model selected on the evaluated case set; no independent held-out clinical validation is established. Six pharmacists, one prompt strategy and fictional cases derived from already-reported errors limit transfer. Two hospitals supply pharmacists, not independent patient validation cohorts.
5. **Pipeline and proposals:** retrieval/decomposition belongs to development RAG arms. Native Claude powers the selected co-pilot. The EHR/order-execution workflow in Fig. 4 and future agent integration are proposals, not evaluated implementation. Supplementary prompts/data/code remain outstanding.

## Lessons for the checklist

This paper supports retaining clinical LLM comparisons alongside agent studies. It tests human assistance, documentation, retrieval, fixed task decomposition and safety-sensitive evaluation without establishing an agent system. Separate fixed decomposition from adaptive planning, human task participation from operational approval, and output consistency from clinical correctness. Record potential-harm severity beside actual patient outcomes, because one cannot substitute for the other.

The useful addition to our pilot is the arm-specific evidence: a paper-level retrieval check would otherwise wrongly imply that the selected co-pilot used retrieval. Preserve one study family per row, with condition details beneath each feature or in evidence notes. No review recurrence counts change when primary studies are added.

Next: retrieve a tool-using clinical agent such as EHRAgent to test model-directed tool execution, persistent state and error recovery. Also obtain this paper's supplementary prompt, example case and source results before finalizing its ambiguous fields or numerical effect estimates.
