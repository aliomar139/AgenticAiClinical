# Refined framework retest

**Recommendation: keep the working selection of 85 comparison fields in nine dimensions, twelve paper-information fields, and four optional template details. No new practice papers are needed for this refinement.**

This is a targeted usability check using existing provisional papers, before the original-study search and PRISMA selection. It does not show that all 85 fields recur in most papers. Some are common questions; others apply to particular tasks or systems.

## Reviews recovered from the non-review batch

Ten review files were relocated: Chen, Kaur and Li are now selected clinical-review candidates; Salem is a selected historical MAS survey. The other six are in the ignored general-review folder. Li is classified by its systematic methods and PRISMA reporting, not its generic title. The selected folder has 28 PDFs: 27 clinical-review candidates and one historical survey.

| Review | Type / scope | Existing selected fields matched | Optional fields matched | Finding |
| --- | --- | ---: | ---: | --- |
| Chen | Systematic review / clinical | 24 | 0 | Strong alignment with evaluation methods, correctness, completeness, reasoning, tool-use quality and task completion. |
| Kaur | Systematic review / clinical | 24 | 1 | Strong alignment with EHR integration, clinical workflow, workload, usability, oversight and evidence links. |
| Li | Systematic review / clinical | 15 | 1 | Aligns with clinical stages/tasks, modalities, model identity/access, prompting, adaptation and resource details. |
| Salem | Survey / historical context | 7 | 1 | Architecture and interaction overlap only; classical non-LLM context, not clinical LLM recurrence evidence. |

These are targeted confirmed alignments, not exhaustive coverage scores. Unmatched fields are not marked absent. No main feature was added: the 85 selected fields remain. Spoken output and delivery channel now have permitted-review support but remain optional. Kaur’s interface ideas fit existing evidence-link, usability and oversight fields; Li’s model-size and compute descriptors fit existing supporting details.

See [the page-level alignment data](evidence/additional_review_matches.json). The 46-example original-study extraction is still unfinished.

## Review-source restriction

The active framework now uses only systematic reviews, meta-analyses and surveys. The earlier restriction retained 24 candidates and removed 25 former candidates. The later additions above bring the clinical candidates to 27, plus one selected historical survey. All 184 observations from excluded sources were removed from the active review evidence. Fourteen affected features were independently re-grounded in permitted sources already downloaded, so the 85-field selection remains. This changes review provenance, not the clinical-pilot counts below. See the [current collection](review_collection.md).

## What was done

Six varied studies were used to check whether the revised questions distinguish different applications. The wider table reuses the existing 46 clinical examples: prior positive mappings for the 15 clarified definitions were reassessed, and unchanged definitions retain earlier checked evidence. Fresh page checks are identified in the structured data. Unknown cells remain unresolved; there was no exhaustive search for every absent feature.

| Study | Why it was useful | What the retest clarified |
| --- | --- | --- |
| [Korom: AI-based Clinical Decision Support for Primary Care: A Real-World Study](../papers/non_reviews/clinical/md/Korom_2025_AI-based_Clinical_Decision_Support_for_Primary.md) | LLM decision support | Live primary-care support: record access and integration are implemented; clinicians retain decisions. Developer feedback is not within-case self-correction. |
| [Ong: Large language model as clinical decision support system augments medication safety in 16 clinical specialties](../papers/non_reviews/clinical/md/Ong_2025_Large_language_model_as_clinical_decision.md) | LLM decision support | Medication-review simulation: fixed task decomposition differs from adaptive planning; triplicate answer similarity is a repeated-output assessment. |
| [Ferber: Development and validation of an autonomous artificial intelligence agent for clinical decision-making in oncology](../papers/non_reviews/clinical/md/Ferber_2025_Development_and_validation_of_an_autonomous.md) | Agent/workflow | Single tool-using oncology agent: record one central agent and its role; imaging models remain tools. Fixed retrieval and model-chosen tool use coexist. |
| [Zhao: An agentic system for rare disease diagnosis with traceable reasoning](../papers/non_reviews/clinical/md/Zhao_2026_An_agentic_system_for_rare_disease.md) | Agent/workflow | Rare-disease agent system: distinguish host and server components, within-case memory, external cohort testing and traceable evidence. |
| [Palm: Assessing the quality of AI-generated clinical notes: validated evaluation of a large language model ambient scribe](../papers/non_reviews/clinical/md/Palm_2025_Assessing_the_quality_of_AI-generated_clinical.md) | Documentation | Ambient notes: internal note coherence and prejudicial wording are assessed; product integration is described, while the experiment is retrospective. |
| [Fuster-Casanovas: Evaluating Patient and Professional Satisfaction and Documentation Time Reduction Through AI-Driven Automatic Clinical Note Generation in Primary Care: Proof-of-Concept Study](../papers/non_reviews/clinical/md/VidalAlaball_2025_Assessing_Patient-Reported_Satisfaction_With_Care_and.md) | Documentation | Primary-care documentation: application/recording consent and clinician approval are explicit. Time was measured, but missing control times prevent a time-saving comparison. |

## Decisions about the selection

| Decision | Action |
| --- | --- |
| Keep all nine dimensions | They separate clinical purpose, inputs, outputs, model/knowledge, agent design, clinical use, study design, outcomes and oversight. |
| Keep 23 standard questions | Ask them of each paper; missing information does not make a paper ineligible. |
| Keep 62 conditional questions | Use the task, input, architecture or outcome section that applies. Modality alternatives are not universal requirements. |
| Keep four optional template details | Spoken output, delivery channel, frequency and session duration remain available. Their current extraction has no mapped review observations, so do not claim established review recurrence. |
| No additional merges or rows now | Clarify subtypes within existing rows; no new feature count is justified by this exercise. |

## Corrections exposed by the retest

1. Single-agent systems now have a count and responsibilities. A specialist model used as a tool is not automatically another agent.
2. Consistency now records repeated-answer stability separately from coherence within one note. The evidence for each subtype stays separate.
3. Feedback-driven changes between experiments and accumulation of new history do not automatically establish correction within a clinical task.
4. Manual record transfer, implemented EHR access and a live technical connection remain distinct. Product capabilities are distinguished from what an experiment evaluated.
5. An evaluated outcome does not mean improvement: the primary-care documentation study measured processing/review time but lacked control documentation times for a comparative saving estimate.

## Current evidence counts

Counts below combine reassessed and carried-forward positive evidence. They are confirmed reporting in a targeted convenience sample, not prevalence estimates or quality scores. Agent and documentation groups overlap the 46 clinical examples.

| Feature | Result | Meaning |
| --- | --- | --- |
| Clinical specialty | 44 of 46 clinical examples | Keep standard question |
| Source of data or cases | 43 of 46 clinical examples | Keep standard question |
| System structure | 43 of 46 clinical examples | Keep standard question |
| Task steps and planning | 18 of 21 agents examples | Keep for relevant applications |
| Memory and how long it lasts | 9 of 21 agents examples | Keep for relevant applications |
| Number of agents | 14 of 21 agents examples | Keep for relevant applications |
| Agent roles and assigned tasks | 19 of 21 agents examples | Keep for relevant applications |
| Correction during system use | 9 of 21 agents examples | Keep for relevant applications |
| Consistency of generated answers | 4 of 46 clinical examples | Keep for relevant applications |
| Clinician time and workload | 10 of 17 documentation examples | Keep for relevant applications |
| Completeness | 11 of 17 documentation examples | Keep for relevant applications |

These are lower-bound confirmations from the checked evidence. In particular, a low agent count result can mean the exact number was not checked, not that the system lacks agents. Four studies support the consistency umbrella: two repeated-answer studies and two note-coherence studies; those are different measurements.

## Each selected feature

Read Confirmed as described/evaluated evidence; Unresolved means the check remains incomplete or unclear. For outcomes, consulting the actual metric and result is required. A zero does not prove absence.

| Feature | Group | Confirmed clinical | Unresolved clinical | Decision |
| --- | --- | ---: | ---: | --- |
| **Clinical purpose and users** | | | | |
| Clinical specialty | Standard | 44 of 46 | 2 | Keep standard question |
| Care setting | Standard | 19 of 46 | 27 | Keep standard question |
| Intended users | Standard | 31 of 46 | 15 | Keep standard question |
| Patient population | Standard | 37 of 46 | 9 | Keep standard question |
| Diagnosis or assessment | Conditional | 28 of 46 | 18 | Keep for relevant applications |
| Treatment planning | Conditional | 15 of 46 | 30 | Keep for relevant applications |
| Medication safety | Conditional | 5 of 46 | 41 | Keep for relevant applications |
| Clinical documentation | Conditional | 19 of 46 | 27 | Keep for relevant applications |
| Patient education or communication | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| Follow-up or monitoring | Conditional | 0 of 46 | 46 | Keep for relevant applications |
| Other clinical task | Conditional | 0 of 46 | 46 | Keep for relevant applications |
| Stages of care covered | Conditional | 2 of 46 | 44 | Keep for relevant applications |
| **Clinical input data** | | | | |
| Free-text input | Conditional | 40 of 46 | 6 | Keep for relevant applications |
| Structured patient data | Conditional | 11 of 46 | 35 | Keep for relevant applications |
| Medical images | Conditional | 4 of 46 | 40 | Keep for relevant applications |
| Physiological signals | Conditional | 0 of 46 | 46 | Keep for relevant applications |
| Audio input | Conditional | 7 of 46 | 39 | Keep for relevant applications |
| Genetic data | Conditional | 3 of 46 | 43 | Keep for relevant applications |
| Source of data or cases | Standard | 43 of 46 | 3 | Keep standard question |
| Tested languages | Standard | 5 of 46 | 41 | Keep standard question |
| **Outputs and interaction** | | | | |
| Text response | Conditional | 35 of 46 | 11 | Keep for relevant applications |
| Clinical document output | Conditional | 22 of 46 | 24 | Keep for relevant applications |
| Structured output | Conditional | 7 of 46 | 39 | Keep for relevant applications |
| Dialogue format | Conditional | 4 of 46 | 42 | Keep for relevant applications |
| **LLM model and knowledge** | | | | |
| Model or product name and version | Standard | 30 of 46 | 16 | Keep standard question |
| Model openness | Standard | 4 of 46 | 42 | Keep standard question |
| Prompt instructions and examples | Standard | 22 of 46 | 24 | Keep standard question |
| Model training or fine-tuning | Conditional | 1 of 46 | 44 | Keep for relevant applications |
| Retrieval of external information | Conditional | 12 of 46 | 34 | Keep for relevant applications |
| Knowledge sources | Conditional | 13 of 46 | 33 | Keep for relevant applications |
| **System and agent design** | | | | |
| System structure | Standard | 43 of 46 | 3 | Keep standard question |
| Agent framework | Conditional | 4 of 46 | 42 | Keep for relevant applications |
| Number of agents | Conditional | 14 of 46 | 7 | Keep for relevant applications |
| Agent roles and assigned tasks | Conditional | 19 of 46 | 2 | Keep for relevant applications |
| How agents work together | Conditional | 18 of 46 | 1 | Keep for relevant applications |
| Actions and required approval | Conditional | 6 of 46 | 40 | Keep for relevant applications |
| Task steps and planning | Conditional | 19 of 46 | 27 | Keep for relevant applications |
| Memory and how long it lasts | Conditional | 9 of 46 | 37 | Keep for relevant applications |
| Use of external tools | Conditional | 8 of 46 | 38 | Keep for relevant applications |
| Specialist clinical tools | Conditional | 4 of 46 | 42 | Keep for relevant applications |
| Code execution | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| Correction during system use | Conditional | 9 of 46 | 33 | Keep for relevant applications |
| **Clinical integration and use** | | | | |
| Reading or changing patient records | Conditional | 5 of 46 | 41 | Keep for relevant applications |
| Integration with the clinical record system | Conditional | 5 of 46 | 41 | Keep for relevant applications |
| Fit with clinical work | Standard | 13 of 46 | 33 | Keep standard question |
| Encounter type | Conditional | 5 of 46 | 41 | Keep for relevant applications |
| Consent for system use or recording | Conditional | 1 of 46 | 42 | Keep for relevant applications |
| Duration of use | Conditional | 6 of 46 | 40 | Keep for relevant applications |
| Use and adoption | Conditional | 3 of 46 | 43 | Keep for relevant applications |
| Implementation barriers | Standard | 7 of 46 | 39 | Keep standard question |
| **Study and evaluation design** | | | | |
| Study design | Standard | 46 of 46 | 0 | Keep standard question |
| Evaluation sample | Standard | 35 of 46 | 11 | Keep standard question |
| Where and how testing occurred | Standard | 46 of 46 | 0 | Keep standard question |
| Comparison condition | Standard | 32 of 46 | 14 | Keep standard question |
| Reference standard | Standard | 27 of 46 | 19 | Keep standard question |
| Evaluation method | Standard | 43 of 46 | 3 | Keep standard question |
| Testing on new data or at another site | Standard | 2 of 46 | 44 | Keep standard question |
| **Evaluation outcomes** | | | | |
| Correctness | Conditional | 35 of 46 | 11 | Keep for relevant applications |
| Clinical suitability | Conditional | 7 of 46 | 39 | Keep for relevant applications |
| Completeness | Conditional | 13 of 46 | 33 | Keep for relevant applications |
| Consistency of generated answers | Conditional | 4 of 46 | 42 | Keep for relevant applications |
| Reasoning quality | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| Readability | Conditional | 2 of 46 | 44 | Keep for relevant applications |
| Communication quality | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| Correct use of tools | Conditional | 2 of 46 | 44 | Keep for relevant applications |
| Task completion | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| Clinician time and workload | Conditional | 10 of 46 | 36 | Keep for relevant applications |
| Usability | Conditional | 3 of 46 | 43 | Keep for relevant applications |
| User experience | Conditional | 10 of 46 | 36 | Keep for relevant applications |
| Patient experience | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| Patient health outcomes | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| Clinician wellbeing | Conditional | 2 of 46 | 44 | Keep for relevant applications |
| System response time | Conditional | 5 of 46 | 41 | Keep for relevant applications |
| Cost | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| **Safety and oversight** | | | | |
| Human review and control | Standard | 8 of 46 | 38 | Keep standard question |
| Stopping or asking for clinical help | Conditional | 1 of 46 | 44 | Keep for relevant applications |
| Safety checks and observed errors | Standard | 14 of 46 | 32 | Keep standard question |
| Failure recovery | Conditional | 1 of 46 | 45 | Keep for relevant applications |
| Privacy | Standard | 16 of 46 | 30 | Keep standard question |
| Security | Conditional | 0 of 46 | 46 | Keep for relevant applications |
| Fairness and access | Standard | 4 of 46 | 42 | Keep standard question |
| Links to supporting evidence | Conditional | 8 of 46 | 38 | Keep for relevant applications |
| How decisions are explained | Conditional | 4 of 46 | 42 | Keep for relevant applications |
| Record of actions | Conditional | 6 of 46 | 40 | Keep for relevant applications |
| Accountability | Conditional | 1 of 46 | 45 | Keep for relevant applications |

## Current files and next action

Use the [feature definitions](dimensions.md), [current checklist](../outputs/refined_framework_retest_20261028/feature_checklist.xlsx) and [retest evidence](evidence/refined_framework_retest.json). The earlier Consensus workbook is a historical snapshot under the earlier definitions.

The framework is ready for team review as a working extraction form. Before the final research-paper search, agree the wording and applicability rules, especially the borderline distinctions above. An independent second-reader check on the six examples would test whether two people interpret them similarly; this retest alone cannot establish that. More reviews are not needed for this step. Later paper eligibility should follow the clinical topic and agreed study design criteria, not possession of every selected feature.
