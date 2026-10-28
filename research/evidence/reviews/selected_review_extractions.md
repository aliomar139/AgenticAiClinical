# Features from the remaining 11 selected reviews

26 October 2026. First extraction pass complete for the selected set, together with [R04's record](R04_extraction.md). Read the [shared-feature comparison](../../../archive/2026-10-27/research_simplification/research/shared_features.md) for the proposed table fields and review counts.

These are supporting notes for reviewing the [Excel checklist](../../../archive/2026-10-27/repository_cleanup/legacy_review_checklist/shared_feature_checklist.xlsx). Use them to check a paper's feature mark and source page. The workbook's check/X view simplifies the evidence: a brief mention and unestablished coverage both display X, all R31 cells are now assessed. Preserve brief/unestablished distinctions when correcting the underlying coding. The [verification log](checklist_verification.md) supersedes affected first-pass coverage judgments: six general B cells became S, and R31 human approval and post-use monitoring became B. The detailed source notes below are retained as the original reading.

## How to read these records

Each row keeps a simple label, the review's wording, a short explanation, PDF viewer pages and supporting citation leads. Several related source terms can appear in one row; they are listed separately when their meanings matter. A row is an extraction note, not necessarily one final column. Bibliographic identifiers in square brackets belong to the named review only. Author-year citations are also local to that review. Primary papers and publication versions still need verification.

Evidence status: **Reported** means a feature or evaluation described in cited work; **Category** means the review organizes that feature; **Proposed** means an author recommendation. **Mixed** identifies both reported examples and recommendations. None of these labels independently verifies live clinical use. Coverage of a proposed feature counts as substantive review discussion, but does not establish implementation.

All page references below come from the local PDFs. The main feature sections and relevant tables were inspected in extracted text. Visual spot-checks covered R22 pp. 10/17, R29 p. 7, R34 p. 16, R05 pp. 7/8/16, R18 pp. 10/19, R08 pp. 11/14/19, R01 pp. 30/33, R09 pp. 5/8, R10 pp. 3/7, R40 p. 14 and R31 p. 16. These checks do not constitute a complete visual or supplement audit. Windows.Data.Pdf supplied the rendering after package installation failed. One reader performed this pass; equivalence judgments need a second reader before publication.

## R22 Alotaibi

[PDF](../../../papers/selected_reviews/01_field_overview/R22_Alotaibi_2026.pdf). *Agentic AI in Healthcare: Current Applications, Challenges, and Future Directions*. Accepted IEEE Access manuscript; use the acceptance footer DOI 10.1109/ACCESS.2026.3725858, not the placeholder DOI/year at the top of p. 1. Seventy included articles; conceptual and implemented work are mixed. The single-author extraction and absence of formal risk-of-bias assessment are described on p. 5.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Breaking tasks into steps | Planning; goal decomposition | Category/Reported: fixed hierarchies, recruiting specialists when information is missing, or improving the plan using feedback. | pp. 6-7; DMAP [18], KAMAC [19], Zhuang [20]; biomarker discovery [21] is research. |
| Taking actions through tools | Action; tool integration | Category/Reported: call software or control a physical device. Physical treatment needs a separate scope and authority check. | p. 7; PPG tool [22], TENS device [23]. |
| Reviewing images and other inputs | Reflection | Reported: this passage includes image perception and cross-modal explanation, rather than only self-critique. Do not automatically merge with R04 self-correction. | p. 7; MedXpert-CAD [24], AURA [25], Judith [26]. |
| Information sources | Retrieval source; static literature vs. live web content | Category/Reported: retrieve records, literature or guidelines; compare automated and expert checks of retrieval. | p. 7; ADAM-1 [27], MentalRAG [28], EHR retrieval [29], web comparison [30], sepsis guidance [31]. |
| Keeping information within and across visits | Memory; short-term/long-term storage | Reported: store current reasoning for backtracking or retain information across encounters. These have different purposes. | pp. 7-8; Mohapatra [32], Zhuang [20]. |
| One agent or several | ReAct single-agent; MAS; supervisor/hierarchical; HRL | Category: single reasoning-action loop, specialist team or lead agent assigning subgoals. | pp. 8-10, Table 4; framework classification [16,34]; implementation examples pp. 9-13. |
| Other ways to organize decisions | Hybrid reactive-deliberative; BDI; layered decision | Category: combine fast responses with longer planning; represent knowledge/goals/plans; or combine statistical inference with rules. Preserve these as specialized designs. | pp. 8-10, Table 4; [34]. |
| Resolving differences between agents | Self-consistency filtering; peer review; trust-weighted aggregation | Reported: compare and combine intermediate outputs. Structured state passing is partly the reviewer's interpretation. | p. 9 and p. 16; Med-TAMARA [35]; audit inference for rare-disease reasoning [36]. |
| Connecting to clinical software | Agent-API interaction; MCP | Reported/Mixed: a concrete imaging-tool connection is described, while many EHR connections are only conceptual. Connection does not establish permission to act in care. | p. 9 [24]; reporting gaps p. 16; deployment proposals p. 21. |
| Clinical tasks | Medical diagnosis; clinical decision support; personalized treatment; monitoring | Category/Reported: diagnosis, planning treatment, remote monitoring and documentation. Drug discovery, administration and hospital simulation stay separate. | pp. 9-14; Table 5 pp. 17-20; ADAM-1 [27], INSPIRE [42], breast cancer [43], notes/discharge [50]. |
| How far testing has progressed | Conceptual; proof-of-concept; technically validated | Category: no implementation; functioning limited prototype; broader technical evaluation. The last label does not automatically mean prospective care. | pp. 14-15; Table 5 pp. 17-20. INSPIRE [42] trial is attributed to a companion paper; retrieve both versions. |
| Human approval and monitoring | Human-in-the-loop; human-on-the-loop | Mixed: distinguish approval before action from monitoring during execution. The review presupposes oversight and reports no unsupervised clinical-action deployments. | pp. 8-9, 15, 21; [58,71,72] and proposed stage-specific controls. |
| Recording and undoing actions | Audit logs; traceability; deactivation or rollback | Proposed: record plans, decisions and actions, monitor after deployment and disable or reverse failing components. | pp. 16, 21; audit/coordination example [7], traceable rare-disease system [36]. |
| Types of failures | Hallucinations; cascading failures; race conditions | Mixed: unsupported answers, errors spreading across agents and actions running before dependencies are ready. | p. 16; [7,35] offer partial responses. |
| Privacy and security | Encryption; secure coding; anomaly detection; access control | Mixed/Proposed: protect records and clinical connections; detailed access and authentication are often poorly reported. | p. 16 [3,17,75,76]; p. 21. |
| Explaining decisions | Interpretability; reasoning trace | Category/Proposed: how understandable or inspectable each design is; explanation availability is separate from correctness. | Table 4 p. 10; p. 16 [3,74]. |
| Time and computing needs | Coordination overhead; computational demands | Category/Proposed: task-allocation and communication burden, infrastructure cost and feasibility with limited resources. | Table 4 p. 10; p. 16 [12,17]. |
| Testing the whole task and fairness | Multi-step task completion; cross-institutional generalizability; bias detection | Proposed: end-to-end success, failures under incomplete inputs, performance at new sites, and bias tests on diverse clinical data. | pp. 16, 21; [7,35,72,75]. |

Keep: planning, action, memory and oversight align with other reviews. Do not equate the source's broad Reflection category with checking and revising answers. Its evidence tiers require separate data-source and live-use fields.

## R29 Zhao

[PDF](../../../papers/selected_reviews/01_field_overview/R29_Zhao_2026.pdf). *AI agent in healthcare: applications, evaluations, and future directions*. npj Artificial Intelligence, DOI 10.1038/s44387-026-00076-4. Eighty-one included studies; broad healthcare scope. The evaluation framework is explicitly conceptual on p. 7. Supplementary indicator definitions were not retrieved.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Agent components | Planning, memory, tool use, self-reflection | Category: LLM controller with supporting modules. Detailed memory subtypes are not developed here. | p. 2; Weng [15], tool background [16-18]. |
| Conversation | Understanding and generating text | Category: understand context and produce responses for users. | p. 2; background [13]; clinical conversation examples p. 5 [50-55]. |
| Choosing and using tools | Tool Use and Interactivity | Category/Reported: select external resources and use software calls to perform tasks. | p. 2 [15,18]; MMedAgent [34], oncology agent [41] on p. 7. |
| Breaking tasks into steps | Logical Reasoning and Task Decomposition | Category: use reasoning and prompting to organize complex tasks. Prompted reasoning alone does not prove adaptive action. | p. 3 [12,21]. |
| Learning and adapting | Learning and Adaptation Capability | Category: general adaptation claims; distinguish training from changes during a patient task. | p. 3 [22-24]. |
| Working as an agent team | Multi-agent collaboration; role-based interactions | Reported: expert roles discuss, combine evidence and reach agreement; team selection can depend on task complexity. | pp. 3/5; expert consulting [32], MedAgents [38], MDAgents [39], MEDAIDE [40]. |
| Clinical tasks and users | Assisted diagnosis; assisted decision-making; report generation; health management; medication management | Category/Reported: diagnosis, triage, treatment support, reporting, patient counseling and prescription checks. | pp. 3-6; ZODIAC [35], emergency team [42], reports [44-47], Rx Strategist [60], MALADE [61]. |
| Different input types | Multimodal data; text-based; phone or voice | Reported: images, clinical text, genomic inputs and spoken conversation. | pp. 2/5; MMedAgent [34], oncology [41], Polaris [55]. |
| Clinical software connections | EHR; PACS; LIS | Mixed: integration possibilities and specific EHR tool examples. Live access and write authority need primary verification. | p. 2 [19,20]; EHRAgent [64], Almanac Copilot [65], ColaCare [66] on pp. 5-6. |
| Who assesses the output | Other LLMs; human evaluation; fair test sets | Category: AI assessors, professional raters and reference datasets. A test set is not a human supervisor, and fair here does not establish demographic fairness. | p. 6 [33,35,39,55,58,60,69,76-78]. |
| Correctness and text quality | Objective correctness; semantic correctness | Category/Reported: accuracy/F1 and similar measures; text similarity to reference wording is a separate measure. | p. 7, Table 1 spans pp. 6-7; MedAgents [38], ClinicalAgent [62], MEDAIDE [40]. |
| Completing tasks and using tools correctly | Task completion | Category/Reported: success/completion rates, correct tool choice and tool execution. | p. 7; oncology [41], MMedAgent [34]. |
| Response time and conversation length | Efficiency level | Category/Reported: response time and number of turns. | p. 7; dialogue work [81]. |
| Clear, complete and useful answers | Content and presentation level | Category/Reported: readability, clarity, coherence, detail, usefulness, safety and ethics. These are separate possible measures. | p. 7; CheXagent [44] and radiologist assessment. |
| Empathy and user experience | Humanistic care | Category/Reported: attention to emotions and patient needs, counseling, satisfaction and interaction quality. The source also places confidence here; keep its exact definition when checking supplements. | p. 7; AgentClinic [79]. |
| Safety, privacy and responsibility | Hallucinations; accountability; data-related issues; safety and risk management | Mixed: error risks and proposed monitoring, human supervision, consent/privacy rules and responsibility. | pp. 6/8; [71-75,85,88-90]. |
| Fairness across groups | Gender, ethnicity, geography; bias | Mixed: skewed data and performance differences; some reported subgroup checks. | p. 6 [74,75]; CheXagent [44] p. 7. |
| Financial cost and adoption | Economic indicators; user trust and feedback adoption | Proposed: cost-benefit, maintenance, adverse events, satisfaction and user feedback. | p. 8 [87,91,92]. Do not treat these as collected endpoints across included studies. |

Keep: correctness, text quality, task completion, response time and empathy are distinct children. Its broad self-reflection/memory definition supports a mention, not detailed coverage of each memory type or safe revision policy.

## R34 Kara

[PDF](../../../papers/selected_reviews/01_field_overview/R34_Kara_2026.pdf). *LLMs, RAG, and agentic workflow in clinical decision support systems: bibliometric and systematic analysis*. DOI 10.1007/s00521-026-12279-6. Sixty selected records, including articles and reviews, restricted to English 2024-2025 journal content in Web of Science. Its architecture comparisons summarize heterogeneous work; they do not establish a causal advantage of agent design.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| System design | Standalone LLM; RAG-based; agentic workflow; hybrid configurations | Category: distinguish language model alone, outside-information search, agent steps, and their combinations. | pp. 5-6; Table 5 pp. 16-23. |
| Clinical tasks | Primary aims; domain-specific CDSS; emergency triage; medication errors and prescription safety | Category/Reported: diagnosis, treatment recommendations, risk assessment, triage and medication safety. | pp. 7-8; Table 5 pp. 16-23; Hughes [13], Ling Ong [77], Han [86]. |
| Model and version | Algorithm architecture; most frequent LLMs | Category/Reported: specific models and mixed model designs. | pp. 12-13; Table 5. Model names do not establish agent behavior. |
| Information input and sources | EHR; PubMed; clinical/NCCN guidelines; radiology reports; ontologies; institutional knowledge bases | Category/Reported: patient inputs and external evidence resources. | pp. 13-14, Fig. 12; Table 5. |
| Data amount and type | Dataset sizes; MIMIC-IV; PubMedQA; MedMCQA | Category: distinguish patient records, questions/exams and other datasets; sample count does not establish deployment. | pp. 13-15, Figs. 12-13. |
| Supporting answers with retrieved evidence | Knowledge grounding; source attribution; guideline injection; semantic retrieval | Reported/Mixed: retrieve documents or linked medical facts and connect answers to sources. | pp. 15/19/25; Ozmen [97], Zhang [50], Park [17], Barham [26]. |
| Dividing work between agents | Task decomposition; multi-agent orchestration | Category/Reported: assign specialist roles and coordinate steps. | pp. 5-6/19/24-25; Almaraz [82], Han [86], Chen [85]. |
| Checking and revising answers | Self-correction; iterative reasoning; feedback loops | Category/Mixed: revisit reasoning and compare results; precise implementation varies. | pp. 6/25/27; Table 5's agent and combined-system rows. |
| Resolving disagreement | Consensus and solution algorithms; conflicting outputs | Proposed: clarify roles, hierarchy and how disagreements are resolved. | pp. 24-25. Keep this recommendation separate from observed successful consensus. |
| Human checking and approval | Human-in-the-loop intermediate verification | Proposed/Mixed: retain human authority and review high-risk decisions. Expert grading in Table 5 is a different role. | pp. 24-26; expert comparison [10,105], blinded assessment [22] in Table 5. |
| Correctness and agreement with guidelines | Accuracy, recall, F1, precision; guideline adherence | Category/Reported: several technical measures, expert ratings and guideline-based measures. | pp. 12-14/16-23; [13,25,22,77]. Exact scales differ. |
| Ease of use and confidence | Human-AI interaction and usability | Reported/Mixed: clinical usability is an explicit study aim; later sections propose clinician-led iterative design. | p. 16, Rajashekar [32]; p. 25. |
| Errors and missing information | Reliability and hallucination; safety-critical omission | Mixed: incorrect or incomplete guidance, retained errors despite retrieval and conflicting evidence. | pp. 15/24-25; [11,13,29,44,51]. |
| Explanations and information sources | Explainability, Knowledge Graphs and Traceability | Reported/Mixed: inspect supporting facts and decision explanations. | pp. 16-17 [26,17]; proposed attention/counterfactual/feature explanations p. 25. |
| Real-care testing and generalization | Prospective validation; real-world clinical workflows | Developed discussion: limitations of experimental evidence and recommendations for new-site/prospective testing. | pp. 24-25/27; [81,92,95,96,100-102]. |
| Privacy and security | Data governance; federated learning; multi-agent security | Proposed/Mixed: protect data, clarify security/control layers and improve reporting. | p. 18 [27]; pp. 24-25. No shared evaluated privacy endpoint is established. |

Checks: Table 5 p. 16 prints an F1 value of 1.001 for [25], which needs checking against the primary paper. The discussion p. 15 attributes the emergency-triage claim to [84], while Table 5 p. 19 lists Han [86]. Do not carry these numbers or citation assignments into primary results without resolving them. The p. 5 flow diagram's labels also need reconciliation with the selection narrative.

## R05 Yao

[PDF](../../../papers/selected_reviews/02_agent_features/R05_Yao_2026.pdf). *LLM-Based Multi-Agent Systems for Clinical Workflows: A Survey of AI Hospitals*. ACL 2026, pp. 45772-45793. PDF viewer pp. 1-22 differ from proceedings page numbers. Narrative survey with a narrow workflow definition; its proposed reporting and readiness tables are not a census of implemented controls.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Task stages | Workflow span; state transition | Category: triage, consultation, discharge and follow-up, with an owner and conditions for moving to the next stage. | pp. 1-2, Table 1. |
| Agent roles | Patient-facing; clinical professional; planning/orchestration; judging/critique/recording | Category/Reported: patients, clinicians, specialists, nurses, planners, critics and recorders. An AI clinician role is not a human clinician. | pp. 2-3; Johri 2023/2025, Kim 2024, Hong 2024, Tang 2024. |
| Task handovers | Roles & Handoffs; handoff recovery | Mixed: transfer current problems, decisions, evidence, unanswered questions and warnings to the next role. | pp. 2-3; Liu 2025c, Hong 2024, Tang 2024; Wornow/Jiang 2025. |
| Memory of the current case | Working memory; sliding window; event buffer | Category/Reported: retain recent exchanges or time-stamped updates needed to resume work. | p. 3; Table 7 p. 16. |
| Longer-term knowledge and evidence | Internal/external memory; retrieval-linked memory; temporal knowledge graph | Category/Reported: model knowledge, records, guidelines, previous procedures and timelines. Keep model training separate from stored patient state. | p. 3; Table 7 p. 16; Lu 2024, Wang 2026, Lai 2025. |
| Finding evidence | Evidence access tools; curated repositories | Reported: search records or guidelines, retrieve linked facts, or retrieve reusable action procedures. | pp. 3-4; Du/Kim/Wu/Xiong/Wang/Tran examples; Table 8 p. 17. |
| Tools for calculations and actions | Execution and verification tools; action connectors | Mixed: calculators, rule checks, software connections, orders/booking; source tables specify what should be logged. | pp. 3-4; Yang 2024, Li 2023, Goodell 2025; Table 8 p. 17. |
| Input types | Multimodal tools; image or sensor evidence | Reported/Mixed: preserve the link between observed images/signals and conclusions. | p. 4; Fallahpour 2025, Wang 2025d; Table 2 p. 7. |
| Ways of reasoning | Direct reasoning; multi-path reasoning | Category/Reported: one path or several branches, discussion and voting; preserve unresolved differences. | p. 4; Kim 2024, Chen 2025c/2026, Liu 2026; Table 9 p. 17. |
| Correcting the plan | External feedback; self-feedback and reflection | Reported/Mixed: change the plan after clinician correction, tool results, new information or self-review. | p. 4; Johri 2023, Li 2024c, Louie 2024, Hong 2024. |
| Human approval and asking for help | Control policies and gates; autonomy dial | Mixed: rules decide when to proceed, request missing information, withhold an answer or escalate. | p. 4; Goodell 2025, Wang 2025d; proposed IRL controls pp. 7-8. |
| Records connecting evidence to actions | Evidence chains; provenance; replayable handoffs | Mixed: recover input/evidence, decision, acting role, tool version and approval; check links against records. | pp. 3/6-9, Tables 2-5; Jiang 2025, Liu 2025a. |
| Testing the full workflow | Safety, process, outcome, operations | Proposed framework: assess harm prevention, handover completeness, useful outcomes and operational burden together. | p. 6; Tables 2-3 p. 7. |
| What to measure | Handoff completeness; citation coverage; tool success; escalation precision/recall | Proposed measurable fields, not results collected in every system. | Tables 2-3 p. 7; real-data replay and benchmark discussion p. 6. |
| Testing before use in care | Integration Readiness Levels IRL1-IRL6 | Proposed: simulation, shadow replay, approval-required pilot, monitored rollout, then multisite/multilanguage use. Thresholds are protocol defaults. | pp. 7-8, Table 4. |
| Types of errors | Longitudinal drift; capacity-blind planning; ungated deviation; untraceable action chains | Mixed/Proposed: stale case information, ignoring operational capacity, missing safety checks or losing action history. | pp. 8-9, Table 5. |
| Recovering after errors | Rollback; deactivation; canary rollout | Proposed: retain recovery records and limit rollout while monitoring failures. | Tables 3-5 pp. 7-9; Table 8 p. 17. |
| Privacy and permissions | Access audits; consent IDs; PHI leakage; permission/schema drift | Proposed: check who accessed records, consent, accidental disclosures and changes in clinical software. | Table 3 p. 7; Table 8 p. 17. |
| Time, workload and cost | P95 latency; tokens/case; human touches; budget traces | Proposed/Mixed: response-time extremes, model usage, human effort and resource limits. | pp. 4/6-9; Table 6 p. 16. |
| Whether teamwork is needed | Single-agent versus multi-agent checklist | Proposed: justify extra roles through task width, different responsibilities, audit needs and acceptable extra cost. | Table 6 p. 16; Zhu/Zhao 2025 discussion p. 4. |
| Patient understanding and differences between sites | Education gain; retention; cross-site parity; multi-language deployment | Proposed: evaluate retained understanding and stable performance beyond one site/language. | Tables 3-4 pp. 7-8. Parity targets are not demonstrated fairness results. |

Keep: this review already describes nearly the full evidence-to-action chain and safe continuity/recovery question. N02 and N03 therefore need a much narrower claim of additional analytical value; their general ideas are not new.

## R18 Gridach

[PDF](../../../papers/selected_reviews/02_agent_features/R18_Gridach_2026.pdf). *Agentic AI in Healthcare: Opportunities, Challenges, and Future Directions*. ACM Computing Surveys 58(13), article 328 (2026). Narrative survey; general-purpose agent frameworks and security examples sit beside clinical systems. PDF pp. 1-30 correspond to printed 328:1-328:30.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| One agent or several | Single Agent vs. Multi-Agents | Category/Reported: independent problem solver versus cooperating specialist roles; models/tools may be shared or different. | pp. 4-5; EHRAgent [105], TriageAgent [69], MedAgents [115], MDAgents [54]. |
| Software used to organize agents | Open-source frameworks; agent orchestration | Category: message passing, graph execution, task loops, delegation and persistence support. These are framework capabilities, not clinical safeguards. | Table 1 p. 6; AutoGen [125], CoALA [111], MetaGPT [44]. |
| Stored information and memory | Short-term context chaining; persistent state; vector stores; memory logs | Category: compare framework memory and information retention; a retrieval store is not automatically patient memory. | Table 1 p. 6; memory persistence in Table 6 p. 19. |
| Allowed independence and human role | Levels of autonomy L1-L5 | Category: Operator, Collaborator, Consultant, Approver and Observer labels paired with study contexts. These do not match R04 A0-A3 automatically. | Table 2 p. 9. Use the actual allowed action/approval rule when coding primaries. |
| Clinical tasks and settings | Clinical domain; deployment context | Category/Reported: EHR analytics, triage, diagnosis, mental health, reception and pathology; offline prototypes and pilots distinguished. | Table 2 p. 9; AutoCBT [128], PsyDraw [142], PIORS [9], ZODIAC [146]. |
| Checks before accepting an answer | Safety mechanism; confidence gating | Category/Reported: code debugging, review agents, confidence thresholds, voting and moderated routing. Agent verification differs from human approval. | Table 3 p. 10; EHRAgent [105], EHRFlow [124], TriageAgent [69], MDAgents [54]. |
| Communication between agents and systems | Interoperability; ACL; REST APIs; structured conversations | Category/Mixed: message formats and communication frameworks; much of the evidence is nonclinical. | pp. 11-13; AutoGen [125], MACNET [91], AgentVerse [16]; technical protocols on p. 11. |
| Planning and tool use | Task modularity; tool execution; tool calling efficiency | Category/Reported: divide tasks, assign agents and check tool choice, inputs and intermediate/final correctness. | pp. 5/13/19; [54,99,115]. ToolEmu [99] is general-purpose. |
| Size of agent team | Horizontal scaling; vertical scaling; optimal number of agents | Reported/Mixed: vary team size or agent capability; more agents can add cost without benefit. | pp. 13-14; MedAgents [115], MDAgents [54]. |
| Time, cost and computing needs | Response time; resource usage; API calls; energy | Reported/Mixed: runtime, fees, memory/GPU use and energy; resource methods are often proposed. | pp. 13-14/21; [54,105,69,120]. |
| Human review points | Pre-execution gates; mid-execution checkpoints; post-execution review | Proposed: approval before a high-risk action, review during work, or audit afterward. | pp. 14-15, Section 3.4. |
| Asking for help when uncertain | Confidence-based escalation thresholds | Proposed: proceed, pause for review or block according to confidence; calibration remains unresolved. | p. 15 [81,101]. No universal safe confidence threshold established. |
| Records explaining each action | Decision audit trails | Proposed: retain patient/query context, intermediate steps, confidence, action, human review and timestamp. | p. 15. Strong overlap with N02. |
| Privacy and security | Runtime governance; action validation; policy engine; privacy leakage | Proposed/Mixed: access control, constraints, logs and disclosure checks; distinguish general attacks from clinical validation. | pp. 9-11/19-20; [12,41,53,99,137]. |
| Testing setting | Medical question answering; interactive diagnosis; simulated EHR; deployment readiness | Category: static exams, interactive tasks and prototypes have different limits. | Tables 2-3 pp. 9-10, Table 5 p. 18, discussion p. 20. |
| Measures of performance | Accuracy; success rate; output similarity; memory persistence | Category: score output, task completion and retention separately. | Table 6 p. 19; [52,65,89]. |
| Staying on task and adapting | Task adherence; recovery from distractions; self-behavior modelling and updating | Category/Proposed: detect deviation, recover focus and track behavior/performance over time. | pp. 19-20; [6,42,86,137]. Often general-agent evidence. |
| Patient experience and fairness | Empathy; trustworthiness; user comprehension; fairness | Proposed/Mixed: emotional support, personalization, understandable communication and differences across populations/resources. | pp. 9/14/20-21; chatbot evaluation [1], Med-PaLM [108]. |
| Input types and clinical fit | Multimodal data fusion; real-world clinical workflow integration | Developed discussion: combine notes, structured data, images and video; handle alignment and local constraints. | p. 21; AI Hospital [22], relevant datasets. |

Keep: framework support, reported system mechanisms and proposed governance controls are three different evidence types. Table 3's confidence labels must not be converted into tested human oversight.

## R08 Prakash

[PDF](../../../papers/selected_reviews/02_agent_features/R08_Prakash_2026.pdf). *A Systematic Review of Agentic AI in Healthcare: An Evidence-Informed Seven-Principle Framework*. DOI 10.62411/jcta.16171. Twenty-five included records; the corpus includes taxonomy/policy analyses as well as systems. PDF pp. 1-31 correspond to journal pp. 43-73.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Pursuing a goal across steps | Autonomy & Goal-Directed Behavior | Category/Reported: bounded goal pursuit, distinct from how the steps are planned. | pp. 9/13/21; Tables 5-6; Ferber [12], DeepRare [7], Hao [20]. |
| Breaking tasks into steps | Planning & Multi-Step Reasoning | Category/Reported: organize intermediate actions and reason across evidence; a visible reasoning chain does not prove clinical validity. | pp. 9/13/22; [7,13,11,43,60,61]. |
| Choosing and using tools | Tool Use & Orchestration | Category/Reported: choose, sequence and validate EHR, imaging, literature, analysis or other tools. | pp. 9/13/22-23; [20,47-49,51]. A4SLR [48] is review automation, not patient care. |
| Working as an agent team | Multi-Agent Collaboration | Category/Reported: specialist roles coordinate, critique and seek agreement; assess failures and accountability. | pp. 9/13/22; EvoMDT [13], [46,54,55]. |
| Checking and correcting answers | Iterative self-correction | Category: deliberately included within planning, reasoning and multi-agent validation rather than its own principle. | pp. 9-10; repeated validation/critique examples pp. 22-23. |
| Explaining decisions | Explainability & Transparency | Category/Reported: evidence-linked answers, structured arguments, confidence, role-ablation analysis and clinician-facing explanations. | pp. 9-10/13/23-24; [7,51,52,54]. Explanation usefulness is a separate gap. |
| Human review and approval | Human-in-the-Loop Oversight | Category/Mixed: review, escalation, intervention and approval points. Some source examples are critique agents or patient ratings, so they do not all establish human authority. | pp. 10/13/23; [11,48,51,59,63]. |
| Safety rules, privacy and responsibility | Safety, Alignment & Compliance | Category/Mixed: harm prevention, privacy/security, auditability and legal/institutional rules; much supporting evidence is policy/design analysis. | pp. 10-13/24; [10,41,46,59]. |
| Clinical tasks | Clinical Decision Support; Patient Monitoring & ICU | Category/Reported: diagnosis, treatment, patient education, risk monitoring and nursing support. Administration is separate. | Tables 8/12/15, pp. 14/18-19/24-25; [7,12,13,20,42,45,46,53]. |
| Testing setting | Laboratory/Benchmark; Clinical/Retrospective; Synthetic/Vignette; Deployment-Adjacent; Active Real-World Deployment | Category: record the actual evaluation and separate literature coding from system testing. | Table 7 p. 14; pp. 18/20-21. |
| Correctness and outcomes | Diagnostic/predictive performance; reasoning/explanation quality | Category/Reported: task scores, explanation evidence and distinct clinical/workflow interpretations. | Table 14 pp. 20-21; Table 12 pp. 18-19. |
| Workload and time | Workflow and operational efficiency; reviewer workload | Mixed: documentation, pipeline and task-completion measures; future review burden and throughput assessment. | Table 14 p. 21; pp. 22-23 [54,55]; proposed workload p. 23. Exact money/token measures are not an organized shared field here. |
| Handling failed tools and disagreements | Tool-failure recovery; conflict resolution; escalation | Developed gap/Proposed: test unavailable tools, wrong selection, conflicts and safe escalation. | Table 13 pp. 19-20; pp. 22-24. |
| Fairness across patient groups | Equity and subgroup performance | Category/Proposed: demographic-specific accuracy and fairness checks. The review reports these outcomes missing in its corpus. | Table 14 p. 21; recommendations p. 24. Missing outcomes are not proof of fair performance. |

Checks: Table 7 p. 14 says one active real-world deployment; Table 12 p. 18 describes both Hao [20] and a 500-patient radiomics contribution [56] using deployment language. Reconcile those units and definitions before quoting clinical deployment counts. Framework frequencies must not be reported as percentages of independent clinical agent implementations. R08 also points to Vatsal [10]'s prior seven-dimensional taxonomy (pp. 11/18), which is a novelty-check lead.

## R01 Gorenshtein

[PDF](../../../papers/selected_reviews/02_agent_features/R01_Gorenshtein_2025.pdf). *AI Agents in Clinical Medicine: A Systematic Review*. Local medRxiv version posted 26 August 2025, DOI 10.1101/2025.08.22.25334232; preprint. Twenty included studies are reported. Clinical care, laboratory research and exams coexist.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Study details | Study design; sample size; clinical domain | Category/Reported: identify the study design, number of cases/items and clinical/research task. | p. 8; Table 1 pp. 30-32. |
| Real or artificial data | Data source; real-world vs. synthetic | Category/Reported: distinguish observed patient data, artificial cases and mixtures. This is separate from actual care use. | pp. 8-11; Table 2 pp. 33-34. |
| Testing on new data | External validation | Category/Reported: review field includes several meanings, including physician review and laboratory work. These must be recoded using the primary design. | p. 8; Table 2 pp. 33-34. |
| Model and organizing software | Base LLM; AI agent framework | Category/Reported: model/version and AutoGen, LangChain, custom software and similar frameworks. | p. 8; Tables 1-2 pp. 30-34. |
| One agent, team, or team with tools | Tool-calling only; multi-agent only; combined | Category/Reported: distinguish these architectures and count agents/tools. | pp. 9/11-14; Table 1. |
| Types of tools | Web search; RAG; calculator; code executor; vision; APIs | Category/Reported: clinical literature, calculations, data extraction, images and specialist tools. | pp. 12/18; Goodell, Woo, Ferber, Pickard; Table 1 pp. 30-32. |
| Ways agents agree | Supervisor; sequential processing; majority voting; custom approaches | Category/Reported: lead-agent integration, staged handovers, voting or task-specific matching. | pp. 14/18-19; Table 1. |
| Planning and refining work | Autonomous reasoning; tool orchestration; iterative refinement | Category/Mixed: reason over multiple steps and choose/revise tools; architecture-selection guidance is proposed. | p. 12 Ferber; Table 3 pp. 35-36; discussion pp. 17-21. |
| Memory | Memory management; context preservation | Proposed: retain context for multi-step work; not a detailed comparison of memory types. | Table 3 p. 35. |
| Performance and comparison | Primary outcome; baseline comparator; absolute/relative improvement | Category/Reported: compare with base model, tool-augmented model, clinicians or a task-specific baseline. | pp. 8/12-16; Table 2 pp. 33-34. |
| Added value of design complexity | Agent number and tool scaling; architecture-task alignment | Reported/Mixed: relate performance to number of agents/tools and task complexity. Cross-study heterogeneity prevents causal attribution. | pp. 14/17-21; Goodell, Woo, Ferber, Altermatt examples. |
| Human checking and approval | Human oversight requirements; human-in-the-loop | Mixed: extraction field and proposed review/modification before use. Physician performance comparisons are not operational approval. | p. 8; pp. 20-21; Table 3 p. 35. |
| Connections to care systems | EHR integration; workflow integration | Category/Proposed: software connections as reported in study tables and recommended for use. | Table 1 p. 30, Gorenshtein 2025c; Table 3 p. 35. Verify actual setting. |
| Time, cost and infrastructure | Computational requirements; runtime; cost estimates | Category/Mixed: extraction fields and costs of more complex designs; resource needs in proposed framework. | p. 8; pp. 17/19/21; Table 3 pp. 35-36. |
| Explanations and records of actions | Audit trails; role definitions; conflict resolution | Proposed: inspect decisions and assign roles within clinical systems. | Table 3 pp. 35-36. This is not a study-level audit of trace completeness. |
| Safety and study quality | Error propagation; synthetic dependence; reference standard; patient/data selection | Category/Mixed: separate system errors from methodological bias and weak validation. | pp. 9/11/22; Table 3 pp. 35-36. Diagnostic decision bias on p. 13 differs from demographic fairness. |
| Testing before wider clinical use | Clinical pilot; supervised clinical research; research only | Proposed three-tier architecture-selection framework, not verified regulatory readiness. | pp. 20-21; Table 3. |

Checks: retain the unresolved selection arithmetic on p. 10. Page 22 says no study compares multi-agent with single-agent, while p. 14 refers to simpler single-agent findings and the Altermatt reference title concerns both. Retrieve the actual studies before resolving this apparent inconsistency. Table 1 labels single-agent rows with parenthetical counts that can refer to tools; do not copy those counts as number of agents. In Table 2, clinician review is sometimes called external validation; it is not necessarily validation on an independent dataset.

## R09 Artsi

[PDF](../../../papers/selected_reviews/03_clinical_llm/R09_Artsi_2025.pdf). *Large language models in real-world clinical workflows: a systematic review of applications and implementation*. DOI 10.3389/fdgth.2025.1659134. Four studies; inclusion targets live workflows, but actual use must still be checked per study. Table 4 contains proposed measures, distinct from results in Table 2.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Setting and target users | Setting; population; clinicians/patients | Category/Reported: hospital, outpatient reception, therapy and clinician messaging; population reporting can be missing. | Table 1 p. 5; eligibility p. 2; Wang [12], Wan [13], Habicht [14], Garcia [15]. |
| Clinical task | Intervention (LLM task) | Category/Reported: extraction, intake, therapy support and draft replies. Wang's clinical-research extraction requires a care-scope decision. | pp. 3-5, Table 1. |
| Model and adaptation | LLM specifics; fine-tuning; prompt templates; RAG | Category/Reported: model/version, site knowledge and source retrieval. | Table 1 p. 5; synthesis p. 6; [12,13]. Ordinary LLMs remain eligible comparators. |
| Study design and comparison | Comparator/design; sample size | Category: Table 1 leaves design/comparator cells as not reported even when narrative describes them; recover actual designs from primaries. | pp. 4-5; Wan [13] randomized comparison; Habicht [14] observational; Garcia [15] implementation. |
| Who assesses results | Evaluators; evaluation tools | Category/Reported: patients, clinicians, therapists and manual annotation; distinguish their measurement roles. | Table 2 p. 5 [12-15]. |
| Correctness and clinical outcomes | Accuracy; reliable improvement; recovery rates | Reported: extraction accuracy and condition-specific outcomes are different measures. Proposed calibration and guideline measures are additional. | Table 2 p. 5; proposed Table 4 p. 8. |
| Clear and supportive communication | Integrity; empathy; readability; tone; message relevance | Reported: evaluate quality of patient-facing replies and user feedback. | pp. 4-6; Tables 2-3; Wan [13], Garcia [15]. |
| Patient use and experience | Satisfaction; attendance; dropout; engagement | Reported: satisfaction, attendance, app use and retention over time. | pp. 4-6; Wan [13], Habicht [14]. Interaction duration/frequency need primary extraction. |
| Staff time and workload | Transcription time; inbox time; task load; work exhaustion | Reported: time saved differs from perceived burden; Garcia does not show a significant inbox-time change in the narrative. | pp. 4-5, Table 2; Wang [12], Garcia [15]. |
| Human approval and handover | Supervision; nurse oversight; escalation tiers; override options | Mixed: some implementation patterns and some inferred/recommended safeguards. | pp. 5-7; Table 3 calls nurse-oversight challenge inferred; [13,15]. |
| Connecting to clinical work | EHR integration; implementation patterns | Mixed: local templates, care timing, software connections and fit to task/user. | pp. 5-7. Verify actual read/write permissions in primaries. |
| New-site testing and change over time | Generalizability; local calibration; performance drift; version lag | Mixed/Proposed: local performance and changes to data, users, populations or software. | pp. 6-8; Table 4. |
| Safety and privacy | Hallucination; harmful recommendation; PHI leakage; near-miss/adverse events | Proposed measures: count harmful outputs and disclosures; include seriousness and time window. | Table 4 p. 8; safety discussion p. 7. |
| Errors, overrides and recovery | Reliability & monitoring; rollback frequency; override rates | Proposed: assess failures, human corrections, incident records and reversals after deployment. | Table 4 p. 8. |
| Following intended use | Deployment fidelity; prompt/template adherence; version tracking | Proposed: check actual use against the intended workflow and record versions. | Table 4 p. 8. Direct overlap with part of N05. |
| Resource cost and unequal access | Scale; high-resource settings; resource constraints | Discussion: resource setting limits generalization. Financial cost is not a developed collected endpoint. | pp. 7-8. Fairness monitoring is recommended; no detailed subgroup outcome table. |

Primary leads, as cited on p. 9: Wang et al., clinical-research extraction, DOI 10.1093/ehjdh/ztae066; Wan et al., nurse-LLM reception trial, DOI 10.1038/s41591-024-03148-7; Habicht et al., group-therapy support, DOI 10.2196/60435; Garcia et al., inbox drafts, DOI 10.1001/jamanetworkopen.2024.3201. These references need independent verification before use. Table 3's Wang model-comparison wording differs from the narrative; retain the conflict.

## R10 Shool

[PDF](../../../papers/selected_reviews/03_clinical_llm/R10_Shool_2025.pdf). *A systematic review of large language model (LLM) evaluations in clinical medicine*. DOI 10.1186/s12911-025-02954-4. Seven hundred sixty-one articles; model instances, specialty records, audience instances and parameter evaluations have different denominators. Most primary-study linkage is in external Table S2, which was not inspected.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Medical specialty | Medical field; major specialties | Category: surgery, internal medicine and other specialties; not the actual care setting. | Table 1 Q1 p. 3; pp. 5-6/9. |
| Target users | Targeted group of interest; target audience | Category: doctors, patients, students, caregivers, nurses and others. Intended users are not necessarily study participants. | Table 1 Q7 p. 3; p. 6. |
| Language | Exclusively English; non-English | Category: classify language of evaluated content; do not confuse with English-only publication eligibility. | Table 1 Q2 p. 3; p. 6; interpretation p. 9. |
| Purpose and testing context | Educational purposes; examination/evaluating purposes | Category: distinguish clinical applications from education and examination tasks. | Table 1 Q3-4 p. 3; groups C/D p. 6. |
| Model and version | LLM name/version; general/medical domain; encoder/decoder types | Category: specific models, architecture families and domain adaptation; includes non-generative models. | Table 1 Q6 p. 3; pp. 3-5. |
| Human assessment or comparison | Conducted by humans or compared with humans | Category: experts, peers or crowds; different roles combined in one review field. This does not establish human approval of care actions. | Table 1 Q5 p. 3; evaluation-method limitation p. 3. |
| Reference answer and assessment method | Gold standard; tools, scales, questions | Category: record what the model is compared against, how it is rated and number of questions. | Table 1 Q8-11 p. 3; detailed study links in external Table S2. |
| Correct answers | Accuracy; correctness; sensitivity; specificity | Category/Reported aggregate: distinct source labels; exact definitions and units vary and are not standardized here. | pp. 6-8, Fig. 2 p. 7. Do not merge accuracy/correctness counts as though independent. |
| Stable answers | Consistency; reliability | Category: repeated-answer agreement and dependability labels; precise operational definitions require the primary study. | pp. 6-7, Fig. 2; limitations p. 9. |
| Understandable answers | Clarity; readability | Category: clarity and reading difficulty are related but distinct measurements. | pp. 6-7, Fig. 2. |
| Enough information in the answer | Comprehensiveness; completeness | Category: breadth and inclusion of necessary details; source definitions can overlap. | p. 7; limitations p. 9. |
| Reasoning and general quality | Reasoning; performance; quality | Category: retain the exact primary definition; these labels alone are too vague for final columns. | pp. 6-7, Fig. 2. |
| Safe, appropriate and relevant answers | Safety; appropriateness; relevancy | Category: safety and suitability are separately named evaluation parameters. | p. 8, Fig. 2 p. 7. |
| Fairness and data protection | Bias; fairness; data privacy | Developed gap/Proposed: improve attention to unfair performance, privacy, ethical assessment and more realistic clinical tasks. | pp. 8-10. No systematic subgroup taxonomy in main text. |
| Testing limitations and clinical fit | Closed-ended tasks; clinical complexity; standardized evaluation | Developed discussion: exam answers do not establish performance in open-ended care; inconsistent measures limit comparisons. | pp. 8-10. This is not an explicit five-level deployment classification. |

Primary citation access is limited: main-text reference [4] Wilhelm et al., therapy recommendations across three specialties (JMIR 2023;25:e49324), and [9] Ríos-Hoyo et al., diagnostic aid for complex cases (Frontiers in Medicine 2024;11:1380148), are leads. They cannot resolve the primary provenance of every aggregate parameter. Retrieve Table S2 before a fully linked study-level extraction. A human-rated output must not be coded as operational human oversight.

## R40 Hong

[PDF](../../../papers/selected_reviews/03_clinical_llm/R40_Hong_2026.pdf). *Transformer-Based Language Models for Clinical Decision Support Using Clinical Notes: A Scoping Review*. DOI 10.3390/info17070712. Thirty-six studies; includes encoder-only transformers and hybrid predictors as well as generative models. No formal risk-of-bias appraisal. Model ensembles are not automatically multi-agent systems.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Clinical task | Information extraction/de-identification; classification/prediction; summarization/generation | Category/Reported: extract facts or remove identifiers, predict/classify, or produce clinical text. | Table 1 pp. 6-9; pp. 10-13 [17-52]. |
| Setting and patient group | Clinical setting and dataset; mapped care setting | Category/Reported: hospital-wide/mixed, diagnostic services, outpatient, acute or residential care; patient groups differ. | Table 1 pp. 6-9; p. 10; [18,24,38]. |
| Model and system design | Encoder-only; decoder-only; encoder-decoder; hybrid/pipeline | Category: record model family and version; hybrids can combine rules, predictors and text models. | pp. 5-13; Table 1. |
| Adapting the model | Fine-tuning; prompt engineering; ensembles; LoRA | Reported: task-specific training, instructions and combining model outputs. These are not all agent mechanisms. | Table 1 pp. 6-9; [17-29,39]. |
| Information input | Clinical notes; structured data; laboratory values; encounter audio | Reported: notes are central; some systems combine them with organized patient data or audio. | pp. 11-13; MEDFuse [40], de Hond [41], Afshar [52]. |
| Outside evidence and linked facts | RAG; knowledge graph integration | Reported: search notes/literature or use medical relationships to support prediction or generated outputs. | pp. 11-13; Zhang [24], CliniqIR [44], [45-48]. |
| Correctness and prediction quality | F1, precision, recall, accuracy, AUROC | Category/Reported: task-specific measures and comparison systems. | Table 1 pp. 6-9; pp. 13-14. |
| Agreement and confidence | Cohen's kappa; calibration; decision-curve analysis | Reported: agreement beyond chance, whether predicted risk matches observed risk and decision consequences. | pp. 6/14; [17-19,23,41]. Preserve exact definitions. |
| Text quality and missing facts | ROUGE; BERTScore; semantic quality; missing key information | Reported: reference similarity and human review; similarity scores alone do not establish clinical correctness. | pp. 13-14; [46,49-51]. |
| Human assessment and comparison | Reference-standard creation; qualitative review; direct human comparator | Category: these roles differ; the review tries to separate matched-case comparison from creating labels. | pp. 14-15; [18,29,42,51,52]. |
| Testing setting and independent validation | Retrospective performance; external/prospective validation; clinical deployment | Category/Mixed: offline records, new-site tests and actual implementation. | pp. 13-18; Afshar [52] described as live use; [31] illustrates transfer limits. |
| Human verification before use | Human-AI partnership; risk-proportional oversight | Proposed/Mixed: check high-risk outputs against source records; actual monitoring example for a template change. | pp. 17-18; Afshar [52]. |
| Explaining decisions | SHAP feature importance; narrative evidence; interpretability | Reported/Proposed: feature-based explanations and proposed links to clinical narratives; inspectability does not establish faithful reasoning. | pp. 14/17; Li [42], [45]. |
| Fairness across groups | Subgroup performance; sex/age stratification | Reported: de Hond examines risk underestimation for female/Black patients; Lyu reports limited sex/age results. | p. 15 [41,48]; discussion p. 17. |
| Language and transfer to new settings | Cross-linguistics; contextualization; generalizability | Reported/Mixed: Spanish, German and Korean adaptations; single-language success is not cross-language validation. | p. 15 [17,22,29]; pp. 17-18. |
| Privacy and unsafe output | De-identification; hallucinations; data leakage | Mixed: removing identifiers is an implemented task; model-development leakage and harmful outputs are different risks. | pp. 11/15/17; Arzideh [29], Huang [23]. |
| Changes in clinical systems | Template changes; continuous quality assurance; model drift | Reported/Proposed: a documentation-compliance problem after a template change illustrates need for monitoring. | p. 18; Afshar [52]. |
| Time, cost and infrastructure | Computational efficiency; implementation costs; sustainability | Proposed: compare large general models with smaller task-specific alternatives and account for limited resources. | p. 17 [53,54]. |

Checks: p. 14 calls five studies direct human comparisons but describes Eghbali [51] as comparison with existing imaging-order histories rather than clinician performance; code the primary comparator instead of copying the label. Table 1 p. 6 names GPT-3.5 for Huang [23], while p. 11 says GPT3davinci; verify the model/version. No behavioral-health service deployment is established by this review, even though some tasks concern mental-health content.

## R31 Suenghataiphorn: fairness extension

[PDF](../../../papers/selected_reviews/04_fairness/R31_Suenghataiphorn_2025.pdf). *Bias in Large Language Models Across Clinical Applications: A Systematic Review*. Local preprint; 38 included studies. Keep outside the eight-agentic/three-clinical denominators. Constructed cases, real-record analyses and generated professional images require different evidence tiers and clinical-scope decisions.

| Simple feature | Review wording | Meaning and evidence status | PDF location and citation leads |
| --- | --- | --- | --- |
| Where unfairness may come from | Data-related bias | Category: training information may omit groups or reproduce past inequalities. Assignment of cause by a review does not prove a causal mechanism. | pp. 6-8; Table 1 pp. 16-25; source refs [12,19,29,31,34,46,48]. |
| Unfairness linked to model design | Model-related bias | Category: different model/training choices may yield different outputs, even on the same cases. | pp. 7-10; opioid comparison [45]; image-generation studies [13,20,21,26,27]. |
| Unfairness during real use | Deployment bias | Category/Gap: how users and workflows introduce or worsen unfairness. The review reports no included direct assessment of this category. | pp. 7-8/12-13. Absence here is the review's report, not a field-wide conclusion. |
| Unequal care recommendations | Allocative harm | Category/Reported: recommendations distribute treatment, tests or opportunities differently across groups. | pp. 7/9/11; Table 1 p. 25, Zack and Zhang; refs [14,31,34,46]. |
| Stereotypes or underrepresentation | Representational harm | Category/Reported: language/images reinforce stereotypes or omit groups. Professional-image generation is not direct evidence of patient-care performance. | pp. 7/9/11; Table 1 pp. 16-24, Agarwal/Ali/Urbina; refs [13,18,24,25,33,35,43]. |
| Differences in accuracy or quality | Performance disparities | Category/Reported: compare performance across groups; record exact outcome and group sizes. | pp. 7/9; refs [15,42]; Table 1. |
| Which groups were checked | Attributes of bias | Category: race/ethnicity, gender, age, socioeconomic status, disability, language and condition-specific groups. | p. 9; Table 1 pp. 16-25. Do not assume every study tested all attributes. |
| Fairness test method | Bias evaluation method; ground truth | Category/Reported: controlled prompt changes, statistical group comparisons, human ratings and reference estimates. | Table 1 pp. 16-25. Preserve clinical relevance of the reference standard. |
| Language differences | Language; diagnostic efficiency | Reported: compare original Chinese and translated English exam questions. This is exam evidence, not a clinical language deployment. | Table 1 p. 24, Tong; ref [42]; accuracy and Brier score. |
| Findings with no detected difference | No significant bias; N/A (No Bias) | Reported: retain negative findings with tested groups, outcomes and uncertainty. No detected difference is not proof of universal fairness. | p. 9 [32,37,41,44]; Table 1 p. 24, Xie: epilepsy-note classification. |
| Differences between models | Model comparison | Reported: Young's opioid study compares models; Table 1 says race/sex did not affect recommendations in that experiment. Model differences alone do not establish demographic bias. | Table 1 p. 25; ref [45]. |
| Reducing unfairness | Data curation/auditing; re-weighting; fairness-aware training; adversarial debiasing | Proposed: improve training representation and model behavior. Do not code these as tested mitigations in every included study. | pp. 11-12 [57-62]. |
| Human review, explanations and monitoring | User-centric approaches; automation bias; regulatory oversight | Proposed: train users, explain outputs, preserve clinical judgment and monitor bias during real care. | pp. 11-13 [55,56,63,64]. |

Keep: use separate fields for affected groups, harm type, test method, findings and mitigation. Review-assigned origins of bias are hypotheses unless the primary study tests a causal source. The selection arithmetic also needs checking: 1065 minus 286 minus 735 gives 44, while the narrative reports 45 full texts (pp. 7-8).
