# P09: Low 2025, clinical-question answering and on-demand evidence

26 October 2026. Primary-study pilot against all 39 questions in [the feature list](../../archive/2026-10-27/research_simplification/research/shared_features.md). One-reader extraction from [the supplied PDF](../../papers/pilot_studies/P09_Low_2025.pdf), 11 pages. Page references below are PDF viewer pages. Main methods/results were read; Fig. 1 and Table 1 were inspected visually. Supplemental tables, the interactive interface figure, raw outputs, executable code and licensed patient data remain unchecked. Use Present/Absent/NR/NA as in [the primary coding rules](C03_Sandmann_2025_extraction.md); counts are not quality scores.

Low YS, Jackson ML, Hyde RJ, et al. *Answering real-world clinical questions using large language model, retrieval-augmented generation, and agentic systems*. DIGITAL HEALTH 11 (2025). [DOI: 10.1177/20552076251348850](https://doi.org/10.1177/20552076251348850).

## Screening decision

**Keep for the pilot as clinical evidence support with a bounded tool-using workflow.** This is an original evaluation of questions arising from care decisions, not an exam-only test. It compares ordinary LLMs, literature RAG and ChatRWD's study-generation pipeline. It does not establish adaptive multi-agent coordination, direct treatment execution, a trial of clinicians using the results, or improved patient outcomes. The authors call ChatRWD agentic; record the actual capabilities rather than importing every mechanism associated with that term.

The fit is strongest if eligibility includes systems that retrieve/analyze records to inform treatment decisions. If the final protocol requires prospective use in individual patient care, this paper belongs in a separate evidence-support tier. Specialized and general clinical questions can both be eligible; publication type and actual implementation are more important than breadth of specialty.

## Study and system

| Item | Extracted evidence | Pages |
| --- | --- | --- |
| Questions | Fifty questions submitted to Atropos by physicians or inspired by those questions. Selected to be answerable by a cohort study, definable in PICO form, with an active comparator. Novel questions were deliberately oversampled. | 2-3 |
| Scope restrictions | Treatment route, dosage, duration/line-of-therapy questions and interventions requiring washout were excluded. Do not generalize the results to all clinical questions. | 3 |
| Systems | ChatGPT-4 (2 May 2024), Claude 3 Opus (20240229), Gemini 1.5 Pro (001), OpenEvidence, ChatRWD. Product-internal base model versions are not established. | 3 |
| Plain LLMs | Standardized API prompt asks for references and an explicit unknown-answer response. No iterative revision in these conditions. | 3, 9 |
| OpenEvidence | Retrieves literature including PubMed and FDA labels, summarizes it, and returns source links. | 3-4 |
| ChatRWD steps | Natural-language question to PICO/study design/entities; semantic phenotype search; rule-based TQL generation for cohort selection and execution of a purpose-built statistical analysis platform; findings summarization. | 3-4 |
| Human intervention | User may confirm/change PICO and retrieved phenotypes before study execution. Interactive correction is described for ChatRWD but not offered to plain LLM conditions in this experiment. | 3-4, 9 |
| Data | A licensed US database described as containing records for 159 million patients, with structured medication/laboratory/procedure/diagnosis data. This is the source database size, not the number analyzed for every question. | 4 |
| Review | Citations checked for the four literature-answering systems; ChatRWD cohort definitions and intermediate TQL reviewed by informaticians. Nine non-employee physicians independently grade clinical responses; not blinded to system identity. | 2-4 |
| Outcomes | Answer generation, relevance, evidence quality, expert-judged actionability and best response. Majority vote combines physician ratings; ties can receive best-response credit. | 4-6 |
| Interests | Study funded by Atropos, which develops ChatRWD; many authors employed there and one board member. Non-employee clinical reviewers are declared, but development, question selection and internal integrity review involve study authors. | 10 |

The system has a useful implementation of clinician correction before execution. Its four-stage structure is largely prescribed; no broad autonomous planner, specialist-agent team or memory mechanism is established in the checked paper.

## Results and limits

Relevant, evidence-based responses: ChatRWD 58%, OpenEvidence 24%, general models 2-10% of the 50 questions (Table 1, p. 5). Expert-judged actionability is a stricter, separate outcome: 44%, 30% and 2-4%, respectively (Table 2, p. 6). ChatRWD and OpenEvidence do not differ significantly on overall actionability in the reported comparison (P=0.21, p. 5). Do not describe judged actionability as actual clinical adoption or patient benefit.

Table 3 uses changing denominators: all questions for generation, answered questions for relevance, and at-least-partially-relevant answers for evidence quality. ChatRWD study misspecification is reported as 44.7% among its 47 answered questions; this is not a 44.7% patient-harm rate. Errors include incorrect phenotype definitions and AND/OR logic (pp. 6-7). The internally developed pipeline can fail despite producing a plausible report.

Reviewer agreement is fair to moderate, including Fleiss kappa 0.38 for actionability and 0.56 for response categories (p. 7). Product selection, a favorable question domain, oversampling of novelty, unblinded assessment, unequal interactivity and one US data source limit generalization. The comparison does not isolate agent architecture from data access, tools or prompting budgets. The post hoc combined performance of OpenEvidence/ChatRWD is not an implemented orchestration experiment.

## All 39 feature decisions

Marks describe the whole study, including its comparator arms. Evidence from plain-model prompted abstention or OpenEvidence citations does not automatically apply to ChatRWD.

| ID | Feature | Code | Evidence or reason | PDF pages |
| --- | --- | --- | --- | --- |
| F01 | Diagnosis and assessment | Absent | The selected experiment asks comparative treatment/evidence questions rather than disease diagnosis or symptom assessment. | 2-3 |
| F02 | Treatment support | Present | Treatment-comparison questions intended to inform care decisions. Expert actionability remains a surrogate. | 2-4 |
| F03 | Documentation and summaries | Present | Literature/evidence and statistical findings are summarized into clinical decision-support answers; not an EHR note-writing evaluation. | 2-3 |
| F04 | Patient education and counseling | Absent | Defined task is professional clinical evidence support, not patient counseling or education. | 2-4 |
| F05 | Medical specialty | NR | Cross-specialty reviewers and example conditions appear, but a clear tested specialty breakdown is not supplied in the checked main paper. Question supplement remains unread. | 2-4, 7 |
| F06 | Target users | Present | Physicians seeking evidence for care decisions; users can edit study intent before execution. | 2-4 |
| F07 | Model and version | Present | Plain-model identifiers and product names supplied; underlying models of special-purpose products remain incompletely specified. | 3 |
| F08 | One agent or several | NR | Agentic pipeline is described, but the number of autonomous agents and single-versus-multi-agent allocation are not established. | 2-4 |
| F09 | Information from clinical notes or records | Present | ChatRWD selects structured EHR cohorts; no claim of direct individual-patient chart editing. | 4 |
| F10 | More than one input type | Present | Clinical natural-language intent is combined with structured medication, lab, procedure and diagnosis data in the study-generation workflow. No image/audio interpretation is established. | 3-4 |
| F11 | Finding outside information | Present | Literature retrieval in OpenEvidence; phenotype and record retrieval in ChatRWD. | 3-4 |
| F12 | Sources behind answers | Present | Literature-answering systems return citations, which are checked; ChatRWD instead generates studies and exposes cohort/code material for integrity review. Keep provenance types distinct. | 2-4 |
| F13 | Breaking a task into steps | Present | Four explicit stages from PICO design through study execution and summarization. Predesigned decomposition, not verified open-ended planning. | 3-4 |
| F14 | Choosing and using tools | Present | LLM-derived study intent invokes a cohort-selection/statistical platform through generated TQL. TQL generation is described as rule-based; broad autonomous tool choice is not demonstrated. | 3-4 |
| F15 | Reviewing and correcting answers | NR | Human PICO/code checks occur, but no automatic critique-and-revision loop is established. Plain LLMs explicitly receive no iterative revision. | 4, 9 |
| F16 | Keeping information over time | NR | Interactivity does not establish a persistent memory mechanism across steps or visits. | 3-4, 9 |
| F17 | Different agent roles | NA | No collaborating agent team is defined; pipeline stages alone are not separate autonomous agents. | 3-4 |
| F18 | Reaching agreement between agents | NA | Reviewer majority voting is human outcome aggregation, not agent consensus. | 4-5 |
| F19 | Human approval and intervention | Present | Users confirm/modify PICO and retrieved phenotypes before study execution. This is distinct from the researchers' later rating exercise. | 3-4 |
| F20 | Withholding uncertain answers or asking for help | Present | Plain-model comparator prompt requests an unknown-answer response, and nonresponses are counted. This is prompted withholding, not calibrated abstention or a demonstrated ChatRWD escalation gate. | 3-5 |
| F21 | Unsupported, wrong or missing information | Present | Citation errors, incomplete answers, phenotype mistakes and unsupported evidence are evaluated. | 4, 6-7 |
| F22 | Failures during tools or teamwork | Present | Cohort/TQL integrity and study misspecification are assessed, including wrong phenotype selection and logical composition errors. Not a runtime-exception benchmark. | 4, 6-7 |
| F23 | Recovering or undoing actions | NR | No explicit rollback, failed-call fallback or restoration procedure in checked material. Pre-execution correction is not post-failure recovery. | 3-4, 7 |
| F24 | Protecting patient information | Present | De-identified records, no access to identifying linkage data, and licensed/restricted access are reported. No independent privacy attack evaluation. | 9-10 |
| F25 | Security threats and protections | NR | No system-specific sandbox, authorization or attack-testing evidence established. Vendor background governance is not an evaluated control here. | 3-4, 9-10 |
| F26 | Explaining decisions | NR | PICO/code inspection and citations expose parts of the process, but a distinct tested clinician-facing rationale mechanism is not established without the output/prompt supplements. | 3-4 |
| F27 | Records of actions and decisions | Present | Intermediate TQL and phenotype definitions are retained for integrity review. Full tool-call histories, approval logs and timestamps are not established. | 2, 4 |
| F28 | Correctness or prediction performance | Present | Expert-rated relevance/evidence categories and actionability with model comparisons; not diagnostic accuracy or patient benefit. | 4-7 |
| F29 | Completing a whole task | NR | Answer generation and terminal answer quality are measured; no separate multistep execution/completion endpoint established. | 4-6 |
| F30 | Text quality and completeness | Present | Rubric checks relevance and incomplete answers. Citation validity and clinical quality remain separate components; no dedicated readability endpoint. | 4, 6 |
| F31 | Who assesses results and what is compared | Present | Nine physician raters, integrity reviewers, majority rules and five system comparators are specified. | 2-5 |
| F32 | Whether confidence matches correctness | NR | Unknown-answer prompting is not a probability-calibration assessment. | 3-5 |
| F33 | Actual testing setting | Present | Offline selected-question evaluation with licensed RWD analyses and expert review; no prospective care deployment trial. | 2-4, 8-10 |
| F34 | Testing in other sites or populations | Absent | Evaluation is explicitly limited to one US RWD source; no independent-site/population validation reported in this experiment. | 9 |
| F35 | Differences in performance or access between groups | NR | Novel-versus-existing-evidence strata are not demographic, language or access-equity testing. | 7-9 |
| F36 | Time and computational cost | NR | No reported runtime, tokens, API cost or compute outcome in checked main material. | 3-9 |
| F37 | Human workload and ease of use | NR | Judged answer usefulness/actionability is not measured workload or usability. | 4, 7-9 |
| F38 | Patient outcomes or experience | Absent | No observed care change, health outcome or patient-experience endpoint. RWD cohort-study outcomes answer questions but do not evaluate the effect of using this system in care. | 4-9 |
| F39 | Monitoring changes after use begins | NR | No monitored deployment interval or drift/incident tracking established. | 8-10 |

Totals: **20 Present, 4 Absent, 13 NR and 2 NA**. Do not rank study quality by Present totals. This paper is particularly useful for testing F19 (pre-execution human correction), F27 (reviewable intermediate code), and distinctions between an agent interface, an agent team, and an autonomous planner.
