# Baseline review selection

The researcher has authorized restarting feature extraction around the larger review pool. These twelve papers remain baseline evidence rather than a fixed closed selection. [The expanded collection register](../../research/review_collection.md) links their families to incoming copies and retains the four reviews absent from consensus/reviews. Keep citations version-specific: some incoming copies have different pagination or publication versions.

Selected on 26 October 2026 for the shared-feature extraction pass. That first pass now covers all 12 papers: start with the [comparison](../../archive/2026-10-27/research_simplification/research/shared_features.md), [R04 record](../../research/evidence/reviews/R04_extraction.md) and [remaining 11 records](../../research/evidence/reviews/selected_review_extractions.md). These are reviews and surveys used to discover features and primary-study leads, not a single pool of clinical-effectiveness evidence.

The set combines broad maps, detailed agent features, clinical LLM evaluation, and fairness. It is selected for complementary coverage, not to guarantee that the current dimensions will appear shared. [The assessment](../../archive/2026-10-27/research_simplification/research/background/review_assessment.md) gives strengths, limitations, and page references for every previously assessed local review.

Current framework: [feature guide](../../research/dimensions.md). Review source extractions and targeted verification remain linked above. The older 39-feature review workbook is now [archived](../../archive/2026-10-27/repository_cleanup/legacy_review_checklist/shared_feature_checklist.xlsx); it records historical review coverage, not the current pilot framework. Keep R31 supplemental when using the original review recurrence counts.

## Group A: overall field

| ID | Paper | Contribution |
| --- | --- | --- |
| R04 | [A comprehensive survey of AI agents in healthcare](01_field_overview/R04_Xu_2026.pdf) | Broad organizing anchor: architecture, capabilities, applications, and evaluation. |
| R22 | [Agentic AI in Healthcare: Current Applications, Challenges, and Future Directions](01_field_overview/R22_Alotaibi_2026.pdf) | Architecture, clinical uses, and evidence maturity. |
| R29 | [AI agent in healthcare: applications, evaluations, and future directions](01_field_overview/R29_Zhao_2026.pdf) | Agent components, clinical applications, and evaluation categories. |
| R34 | [LLMs, RAG, and agentic workflow in clinical decision support systems: bibliometric and systematic analysis](01_field_overview/R34_Kara_2026.pdf) | Clinical comparison of ordinary LLMs, RAG, and agentic workflows. |

## Group B: detailed agent features

| ID | Paper | Contribution |
| --- | --- | --- |
| R05 | [LLM-Based Multi-Agent Systems for Clinical Workflows: A Survey of AI Hospitals](02_agent_features/R05_Yao_2026.pdf) | Clinical workflows, handoffs, shared state, and coordination. |
| R18 | [Agentic AI in Healthcare: Opportunities, Challenges, and Future Directions](02_agent_features/R18_Gridach_2026.pdf) | Autonomy, memory, frameworks, and deployment. |
| R08 | [A Systematic Review of Agentic AI in Healthcare: An Evidence-Informed Seven-Principle Framework](02_agent_features/R08_Prakash_2026.pdf) | Capabilities, oversight, safety, and governance; distinguish literature analyses from system evaluations. |
| R01 | [AI Agents in Clinical Medicine: A Systematic Review](02_agent_features/R01_Gorenshtein_2025.pdf) | Implemented agents, mechanisms, and comparators; numerical flow counts need checking. |

## Group C: clinical LLM comparisons

| ID | Paper | Contribution |
| --- | --- | --- |
| R09 | [Large language models in real-world clinical workflows: a systematic review of applications and implementation](03_clinical_llm/R09_Artsi_2025.pdf) | Clinical workflow integration and implementation. |
| R10 | [A systematic review of large language model (LLM) evaluations in clinical medicine](03_clinical_llm/R10_Shool_2025.pdf) | Clinical tasks, metrics, and evaluation methods. |
| R40 | [Transformer-Based Language Models for Clinical Decision Support Using Clinical Notes: A Scoping Review](03_clinical_llm/R40_Hong_2026.pdf) | Clinical-note systems, data, validation, and integration; includes non-generative transformers. |

## Group D: fairness

| ID | Paper | Contribution |
| --- | --- | --- |
| R31 | [Bias in large language models across clinical applications: a systematic review](04_fairness/R31_Suenghataiphorn_2025.pdf) | Focused clinical fairness taxonomy; downloaded version is a preprint. |

## How to compare shared features

Extract the review's actual terms, definitions, examples, PDF pages, and primary-study citations before merging equivalent features. Separate brief mentions from substantive discussion or organized comparison. For each feature, distinguish author proposals from features observed in cited systems.

- Groups A and B form the eight-paper agentic comparison. A working descriptive threshold for recurring coverage is substantive coverage in at least five of eight.
- Group C forms the three-paper clinical comparison. The corresponding threshold is at least two of three. Call a feature recurring across both groups only when it meets both thresholds. Agent-specific mechanisms can be not applicable in ordinary LLM systems.
- Group D adds fairness detail and research leads. Keep it outside the general-coverage denominators because of its narrow scope.

Always report counts and supporting evidence. These thresholds do not establish field-wide consensus. Keep useful specialized features even if they fall below them. Neither review silence nor missing primary reporting establishes feature absence.

The [13 dimension groups and five possible additions](../../research/dimensions.md) remain provisional. The [first comparison](../../archive/2026-10-27/research_simplification/research/shared_features.md) checks 39 specific feature questions using source pages: 18 meet both thresholds, 19 recur only in the agentic group, and two remain below the agentic threshold. Narrower categories are retained without claiming complete child-by-child recurrence. R31 stays outside the general denominators. Other reviews remain in the [archive](../../archive/README.md), with their reasons retained in the assessment and catalog. Record any later selection changes and recompute counts.
