---
title: "Autonomous radiotherapy planning via agentic orchestration using a multimodal TPS-integrated compound AI platform."
first_author: "Matthew"
year: 2026
doi: "10.1088/3049-477X/ae7978"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0041_Matthew_2026_autonomous_radiotherapy_planning_via_agentic_orchestration_using_a_multimodal_tps_integrated_compound_ai_platform.pdf"
total_pages: 22
---

# Autonomous radiotherapy planning via agentic orchestration using a multimodal TPS-integrated compound AI platform.

**Authors/First Author:** Matthew  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1088/3049-477X/ae7978  
**Source PDF:** [R0041_Matthew_2026_autonomous_radiotherapy_planning_via_agentic_orchestration_using_a_multimodal_tps_integrated_compound_ai_platform.pdf](../pdf/R0041_Matthew_2026_autonomous_radiotherapy_planning_via_agentic_orchestration_using_a_multimodal_tps_integrated_compound_ai_platform.pdf)

---

<!-- Page 1 -->

Mach. Learn.: Health 2 (2026) 025005
https://doi.org/10.1088/3049-477X/ae7978
OPEN ACCESS
RECEIVED
15 April 2026
REVISED
18 May 2026
ACCEPTED FOR PUBLICATION
8 June 2026
PUBLISHED
15 July 2026
Original content from
this work may be used
under the terms of the
Creative Commons
Attribution 4.0 licence.
Any further distribution
of this work must
maintain attribution to
the author(s) and the title
of the work, journal
citation and DOI.
PAPER
Autonomous radiotherapy planning via agentic orchestration
using a multimodal TPS-integrated compound AI platform
Austen Matthew Maniscalco1, Yang Kyun Park2, Sean J Domal2, Mu-Han Lin1,2,
Sanda Harabagiu3, Steve B Jiang1,2and Dan Nguyen1,2,∗
1 Medical Artificial Intelligence and Automation (MAIA) Lab, UT Southwestern Medical Center, Dallas, TX, United States of America
2 Department of Radiation Oncology, UT Southwestern Medical Center, Dallas, TX, United States of America
3 University of Texas at Dallas, Richardson, TX, United States of America
∗Author to whom any correspondence should be addressed.
E-mail: dan.nguyen@utsouthwestern.edu
Keywords: autonomous treatment planning, radiation therapy, dose prediction, compound AI systems, LLM agents,
multi-agent orchestration, agentic RAG
Supplementary material for this article is available online
Abstract
Purpose. Radiation therapy (RT) treatment planning requires iterative, multi-day optimization
workflows in which subjective planning strategies produce inter-planner variability in plan quality.
Existing computational approaches automate isolated aspects of this workflow, yet none orches-trates an end-to-end pipeline from physician directive to deliverable plan. We developed a com-pound artificial intelligence (AI) platform for fully autonomous RT treatment planning that com-bines multi-agent large language model (LLM) orchestration with directive-conditioned three-dimensional (3D) dose prediction, natively integrated with a commercial treatment planning sys-tem (TPS). Methods. Seven specialized agents navigated the multi-objective optimization landscape
through structured clinical reasoning, iteratively analyzing dose-volume histogram (DVH) met-rics and spatial dose patterns, formulating trade-off strategies, and executing validated modifica-tions through the TPS across five fully autonomous iterations per case. A directive-conditioned
3D dose prediction model supplied patient-specific DVH values from which initial optimization
objectives were autonomously derived, eliminating the need for curated templates or manual ini-tialization. A retrieval-augmented generation (RAG) system encoded institutional knowledge into
the planning workflow. We evaluated 60 retrospective cases across brain, lung, and prostate sites,
with 10 intensity-modulated RT (IMRT) and 10 volumetric modulated arc therapy (VMAT) plans
per site spanning 20.0–79.2 Gy in 3–44 fractions, scored by the proportion of dosimetric crite-ria satisfied. Results. Across all 60 cases, AI plans achieved 89.8±9.4% of dosimetric criteria ver-sus 85.2±10.8% for clinical reference plans (p < 0.001). IMRT plans improved in 25 of 30 cases
with none worsened (94.1±6.7% vs 84.3±11.8%, p < 0.001); VMAT plans showed no significant
difference (85.6±9.9% vs 86.1±9.7%, p = 0.770). Each plan iteration completed in 20.2 ± 12.7
min, of which agent reasoning consumed 5.2 ± 1.7 min (114,429 ± 11,798 tokens, 0.43 ± 0.04).
Conclusions. These results established the feasibility of end-to-end, fully autonomous, universal RT
treatment planning through compound AI. Integrating dose prediction as an agent-invoked tool
for objective initialization resolved the dependency on curated templates and manual specification
that constrained prior LLM-based planning systems.
© 2026 The Author(s). Published by IOP Publishing Ltd

---

<!-- Page 2 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
1. Introduction
1.1. Clinical context and the manual planning bottleneck
Radiation therapy (RT) is a cornerstone of modern cancer care, prescribed to over 50% of all can-cer patients worldwide [1, 2]. The quality of each treatment plan directly influences clinical out-comes including tumor control probability, normal tissue complication rates, and quality of life [3–5].
Treatment planning designs a patient-specific radiation delivery strategy by tailoring hundreds of thou-sands of parameters that control beam geometry, aperture shape, energy, and intensity to each patient’s
anatomy and clinical dose constraints [6]. Each organ at risk (OAR) has specific radiation tolerances that
may conflict with target coverage objectives, creating an inherently multi-objective optimization prob-lem in which dose reduction to one structure may compromise another [7–9]. Poorly resolved trade-offs drive treatment-related toxicity and diminished quality of life [10, 11]. Ideally, each plan would be
Pareto-optimal (no objective improvable without degrading another), yet consistently achieving this in
clinical practice remains a persistent challenge.
RT planning is a sequential, multidisciplinary workflow whose inputs are established during com-puted tomography (CT) simulation, in which a CT scan is acquired under a reproducible treatment
position to capture patient anatomy and supply the tissue properties required for dose calculation [12].
A radiation oncologist delineates planning target volumes (PTVs) and surrounding OARs on this image
and issues a dosimetric directive specifying the prescription dose and normal tissue dose limits. A treat-ment planner then drives the inverse optimization engine of a treatment planning system (TPS), itera-tively adjusting beam parameters and objective weights until a clinically acceptable plan emerges [13].
Each optimization cycle typically requires 5–30 min of computation, and repeated iterations are needed
as the planner navigates trade-offs [14]. Iterative physician-planner refinement typically extends the total
timeline to 3–7 d, longer for complex cases [15–18]. The dependence on subjective judgment and multi-disciplinary coordination makes RT planning a critical bottleneck in cancer care.
1.2. Variability, efficiency, and scalability pressures on planning
Plan quality varies substantially across planners, commonly attributed to differences in experience, avail-able time, and physician-planner communication [19]. However, empirical evidence complicates this
assumption. Inter-planner variability persists across both inter- and intra-institutional settings [20]. An
inter-institutional study of 125 plans generated worldwide for a single prostate patient found wide qual-ity variability with no meaningful correlation to TPS, technique, planner education, certification, years
of experience, or self-reported confidence [21]. An intra-institutional study reinforced this: 40 planners
across five campuses produced plans scoring from 80.24 to 135.89 [22]. These findings suggest variabil-ity stems from subjective optimization strategy rather than measurable qualifications. Beyond this vari-ability in plan quality, the time required to produce plans carries its own clinical cost. Delays between
diagnosis and the initiation of RT are associated with reduced tumor control probability and decreased
survival across multiple disease sites [23, 24]. Treatment delays reduce local control by approximately
8% per month in head and neck cancer, rising to approximately 20% per month for the most rapidly
proliferating tumors [25]. A separate head and neck cohort observed median tumor volume growth of
3.2% per day and a doubling time of 19 d [26]. Patient anatomy can therefore change substantially dur-ing extended planning timelines, rendering carefully optimized plans suboptimal by the time treatment
begins.
These pressures will only intensify as RT demand scales. The manual planning workflow faces fun-damental scalability limits as RT adoption grows globally and treatment complexity rises with advanced
techniques such as stereotactic treatments and adaptive radiotherapy (ART) [27–30]. Global RT demand
is projected to outpace workforce capacity, requiring over 60% expansion by 2050 [31]. Resource-limited
institutions are already affected, often lacking enough experienced planners to handle complex cases effi-ciently [32]. ART compounds these pressures further, as the re-planning demands driven by anatomical
changes during treatment could overwhelm existing capacity [33]. Automation of routine planning tasks
is a route to efficient and consistent plan quality at scale, sustaining global access to high-quality RT.
1.3. Existing computational approaches and their limitations
Multiple computational approaches have attempted to automate aspects of treatment planning, yet each
suffers from fundamental constraints that prevent comprehensive end-to-end deployment. Knowledge-based planning (KBP) leverages historical plan data to estimate achievable dose-volume histogram
(DVH) curves for new patients by matching their anatomy to previously treated cases [34, 35]. From a
curated cohort of prior plans, the approach extracts handcrafted geometric and dosimetric features and
fits regression models that predict cumulative DVH curves for organs at risk [36, 37]. However, KBP is
2

---

<!-- Page 3 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
constrained at the input, output, and optimization stages. Its handcrafted input features collapse com-plex three-dimensional anatomy into pairwise summaries between individual organs and the target. Its
DVH outputs lack the spatial context that volumetric methods preserve natively. Even when these out-puts are accurate, the inverse optimizer may converge to inferior local minima, forcing the planner back
into manual parameter adjustment [38]. KBP therefore narrows the optimization search space but does
not automate the iterative manual workflow that drives planning delays.
Multi-criteria optimization (MCO) enables navigation of the trade-off space by generating alterna-tive plans along an approximate Pareto surface for specified regions of interest [39]. Once a fully opti-mized base plan anchors the surface, planners can rapidly visualize alternative trade-off strategies with-out repeated full optimizations. However, MCO is constrained at every stage of this workflow. Producing
the base plan still demands considerable upfront manual effort, and exploration of the resulting Pareto
surface can be slow and computationally expensive [40]. In addition, selection of a final plan cannot be
trivially automated because Pareto-optimal plans are not guaranteed to be clinically ideal [41]. MCO
therefore restructures how planners navigate trade-offs but does not reduce the manual effort required to
produce and select a clinically acceptable plan.
Deep learning (DL) models have been developed to estimate clinically realistic 3D dose distributions
directly from patient anatomy and treatment parameters without requiring full inverse optimization [42–
44]. Convolutional neural networks trained on prior plans learn the mapping from volumetric anatomi-cal input to feasible dose output, and the resulting predictions can guide and accelerate the downstream
planning process. One information-aided scheme seeded optimization objectives with predicted dose val-ues and reduced manual planning time by nearly 50% [45]. Predicted distributions have also served as
automated quality assurance references for head and neck plans [46]. However, dose prediction is con-strained at both ends of the planning pipeline. A predicted distribution is not itself a deliverable plan
and must still be translated into machine parameters through inverse optimization. Typical predictors are
also trained and validated on a single disease site and prescription, requiring a new model for each site-prescription combination and creating a scaling and maintenance burden that limits clinical practicality.
DL-based dose prediction therefore provides a powerful auxiliary signal but does not close the loop from
patient anatomy to clinically deliverable plan.
Reinforcement learning (RL) approaches have been investigated for automating the adjustment of
optimization parameters through trial-and-error learning, mimicking the decision-making process of
expert planners [47–49]. A neural network is trained to observe current plan metrics and select param-eter modifications that maximize a reward signal based on changes in dosimetric quality. However, RL
is constrained at every component of this learning loop [50]. The state representation typically relies
on DVH metrics and scalar dose statistics, which cannot capture spatially dependent features that influ-ence clinical decision-making. The reward function is inherently difficult to specify, as it must serve as
a quantitative surrogate for a physician’s multi-factorial judgment of plan quality. The action space is
also challenging to scale as the number of possible modifications grows. A comprehensive review fur-ther identified training inefficiency, limited methods for quality assessment, and poor interpretability of
learned policies as persistent barriers [51]. RL therefore offers a plausible automation mechanism but
is difficult to generalize across diverse clinical cases and to reconcile with the interpretability standards
required in a safety-critical domain.
1.4. LLM agents for radiotherapy treatment planning
Recent advances in LLMs have enabled a new class of autonomous software agents that orchestrate
complex technical workflows by interpreting goals, planning multi-step actions, and refining outputs
through self-directed reasoning [52–55]. Applied to RT treatment planning, LLM agents equipped with
TPS scripting access can transform the manual trial-and-error workflow into an autonomous optimiza-tion process with interpretable reasoning traces that enable clinical oversight without continuous human
supervision. Such an agent can parse physician directives to extract both explicit constraints (e.g. ‘parotid
mean dose <26 Gy’) and implicit preferences (e.g. ‘prioritize xerostomia reduction’). It can then system-atically explore the trade-off landscape through TPS tool calls and iteratively adjust optimization param-eters based on DVH results. The resulting natural-language reasoning trace contrasts directly with the
opaque policies learned by RL and enables clinicians to audit each decision as it is made.
Several recent investigations have demonstrated the feasibility of LLM-based treatment planning
automation. Wang et al proposed GPT-Plan, a multi-agent pipeline mimicking the collaborative work-flow of a dosimetrist and physicist, and evaluated it on 12 lung and 5 cervical cases with conven-tionally fractionated prescriptions [56]. Liu et al introduced GPT-RadPlan, a multimodal approach
using a vision-capable LLM to evaluate DVH data and dose distribution images, and evaluated it on
17 head and neck and 13 prostate cases with conventionally fractionated prescriptions [57]. Nusrat
3

---

<!-- Page 4 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
et al developed DOLA, demonstrating that a locally hosted LLM (LLaMa 3.1) could perform prostate
plan optimization on 18 patients all prescribed 60 Gy in 20 fractions [58]. Yang et al employed a zero-shot approach in which an LLM agent with no prior exposure to manually generated plans iteratively
adjusted inverse optimization constraints via direct TPS API on 20 head and neck cases all prescribed
70 Gy in 35 fractions [59]. Wei et al performed a comparative evaluation of multiple LLMs for cervical
cancer planning on 35 patients all receiving 36 Gy in 20 fractions [60]. Nusrat et al subsequently intro-duced SAGE, a human-in-the-loop reasoning agent for stereotactic radiosurgery planning, evaluated on
41 brain metastasis patients receiving 18 Gy in 1 fraction [61].
Collectively, these studies establish that LLM-based reasoning can navigate the multi-objective opti-mization landscape with interpretable decision-making. However, several limitations persist across this
body of work. All existing approaches were restricted to 1 or 2 disease sites and evaluated on homoge-neous cohorts with a single prescription and fractionation scheme per study. Performance across het-erogeneous prescriptions remains untested, precluding disease-site-agnostic generalization. Multi-agent
coordination and structured mechanisms for real-time end-user oversight during autonomous planning
also remain underdeveloped.
Most critically, none of these methods offers an autonomous mechanism for producing an informed
starting point for optimization. Without an informed starting point, the inverse solver is prone to wan-dering through inferior regions of the search space and failing to converge toward the Pareto-optimal
frontier. Downstream agent reasoning cannot reliably correct this trajectory. The agent has no patient-specific signal of what is achievable and must instead rely on prior context that may not align with the
case at hand.
Current workarounds do not resolve this gap. Handcrafted static templates for objective initialization
struggle to generalize, as each patient’s target volume differs in physical location, size, and overlap with
surrounding organs. A separate template would also be required for every site-prescription combination.
Human-supplied starting points reintroduce manual expert effort at the very step where an autonomous
agent’s value should be most apparent. Existing methods therefore face a forced choice between unin-formed initialization that compromises plan quality and pseudo-informed initialization that sacrifices
autonomy or scalability.
1.5. Agentic AI and compound AI systems
More broadly, the concept of LLM-based autonomous agents extends beyond single-model inference to
encompass systems that plan, decide, recall, reflect, and leverage specialized tools in pursuit of complex
goals [53, 62]. This represents an architectural shift from passive prediction models to active problem-solving agents that exhibit goal-directed behavior. Such agentic artificial intelligence (AI) systems hold
particular potential in medicine and healthcare, where they can automate clinical workflows, support
multi-step clinical reasoning, and collaborate across specialized agent roles [63].
The compound AI paradigm represents a further evolution. In this paradigm, LLM orchestration lay-ers coordinate multiple specialized models and tools to achieve capabilities that exceed what either com-ponent achieves independently [64]. The LLM agent provides high-level reasoning, planning, and natu-ral language interaction. It invokes specialized DL models for computationally intensive predictions and
scripting tools for system-level operations. This architectural approach is particularly well-suited to RT
treatment planning, where reasoning, prediction, and optimization must be coordinated across diverse
anatomical contexts.
Despite this potential, existing computational approaches address only isolated tasks. No current
system autonomously orchestrates a complete planning workflow from directive interpretation through
deliverable plan generation.
Closing this gap requires progress along three axes. First, an autonomous agent requires a robust and
generalizable dose predictor that can provide spatially informed initial objectives across disease sites and
prescriptions. Second, the system must be capable of reading and processing patient-specific clinical data
and interfacing directly with commercial TPS infrastructure. Third, multi-agent coordination must inte-grate these components within a unified platform that supports clinical reasoning, iterative optimization,
and expert oversight. The unification of these capabilities would enable the transition from AI-assisted to
AI-autonomous planning.
1.6. Universal dose prediction
As previously established, typical DL dose predictors face two limitations: a predicted distribution is
not itself a deliverable plan, and each model is tied to a single site-prescription combination. A com-pound AI architecture can resolve the first limitation by treating the predictor as an agent-invoked tool
whose output seeds or warm-starts downstream inverse optimization. The second limitation is critical
4

---

<!-- Page 5 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
to address in an agent-driven platform. If the dose predictor only works on the sites and prescriptions
it was trained on, the platform inherits the same per-combination retraining burden that prevents stan-dalone dose predictors from scaling clinically. An agent-invoked tool must instead generalize to whatever
case the agent is handed.
To address this constraint, we previously developed the framework for a universal dose prediction
model that generalizes across disease sites and prescriptions [65, 66]. Prior anatomy-only approaches
required the model to implicitly learn dosimetric patterns from the training data, which limited gen-eralization across disease sites and fractionation schemes [42–44]. Our directive-conditioned archi-tecture instead encodes dosimetric goals as explicit input channels, enabling disease-site-agnostic and
prescription-agnostic inference from a single trained model.
Because the predictor serves as a warm-start tool rather than the final answer, it need only pro-vide a reasonable initial objective configuration from which the agentic optimization loop iteratively
refines toward clinical acceptability. This capability enables a single dose predictor to be invoked as
a tool by the orchestration layer regardless of disease site or fractionation. It eliminates the per-site
model-management burden that would otherwise preclude clinical deployment of a general-purpose
autonomous planning platform.
1.7. Purpose
Building on this foundation, we developed a compound AI platform that coordinates multi-agent LLM
reasoning with a site- and prescription-agnostic 3D dose predictor for autonomous RT treatment plan-ning. The platform is natively integrated with a commercial TPS through its scripting API. It aims to
address the planning bottleneck through autonomous assistance and reduce inter-planner variability
through plan quality standardization. It also aims to mitigate the scalability limitations of the man-ual workflow. To our knowledge, this is the first system to integrate multi-agent clinical reasoning with
DL-based dose prediction as an agent-invoked tool. It also supports autonomous objective initialization
from institutional knowledge and real-time expert steering within a single clinical platform. We evalu-ated the platform on 60 retrospective cases spanning brain, lung, and prostate sites. Each site included
10 intensity-modulated RT (IMRT) and 10 volumetric modulated arc therapy (VMAT) cases with no
restriction on prescription dose or fractionation. Autonomous plan quality was assessed relative to clini-cal reference plans.
2. Methods
2.1. System overview
The compound AI platform architecture is site-agnostic and operates end-to-end from directive interpre-tation through generation of a deliverable plan. This layered design preserves end-user oversight at each
stage while enabling fully autonomous operation, as illustrated in figure 1.
The platform comprises four core components: a multi-agent orchestration pipeline for clinical rea-soning, a directive-conditioned 3D dose prediction model for objective initialization, an isolated host
process exposing TPS operations through its scripting API, and a retrieval-augmented generation (RAG)
system for institutional knowledge retrieval. A graphical user interface enables end-user interaction and
real-time monitoring throughout the planning session (figure 2).
2.2. Multi-agent LLM architecture
The platform employs an agentic orchestration layer comprising 7 specialized agents organized in a
multi-agent pipeline, as illustrated in figure 3. Each agent receives a modular system prompt composed
of domain knowledge sections, agent-specific instructions, and tool access specifications appropriate to
its role. Agents use a HIPAA-compliant cloud-based deployment of GPT-5.2 to perform self-directed rea-soning over the multi-objective optimization landscape [52, 53]. This architecture separates institutional
knowledge retrieval, DVH analysis, spatial dose assessment, plan compilation, quality assurance, and tool
execution into discrete reasoning stages, enabling transparent oversight of each decision point without
requiring continuous human supervision.
Agent sequencing is managed by a deterministic orchestration layer that invokes each agent individ-ually, passing agent-specific instructions and relevant upstream outputs per turn. Deterministic orches-tration was chosen over an LLM-driven agentic dispatcher to maintain operational consistency across
evaluation cases.
Each agent’s output is encoded as a structured typed response rather than free-form text. This format
requires each agent to articulate its assessment before specifying actionable parameters, so that analytical
5

---

<!-- Page 6 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Figure 1. Compound artificial intelligence (AI) platform architecture. A central agentic orchestration layer coordinates special-ized modules via direct tool invocation. Blue arrows indicate orchestration-initiated operations (directive queries, dose predic-tion, plan modification, optimization/calculation, and plan data analysis extraction). The red arrow represents optional expert
steering through the human-in-the-loop interface. Green arrows indicate iterative loop actions. The agentic orchestration layer
selects tools based on planning context to iteratively refine plans toward clinical acceptability, interfacing with the treatment
planning system (TPS) for optimization and dose-volume histogram (DVH) extraction.
Figure 2. The platform interface during an autonomous planning session. The left panel displays goal achievement status and
per-structure constraint trajectories, while the right panel shows live agent actions and iteration history. Real-time monitoring
enables end-user oversight of the autonomous optimization process.
reasoning precedes execution at every pipeline stage. Figure 4 illustrates the Planning Agent’s response
schema, in which strategy articulation and risk assessment fields precede the executable command list.
The Memory Bootstrap Agent executes once at the start of each planning session to establish institu-tional context and generate initial optimization recommendations. It first retrieves the closest matching
institutional experience from memory, when available, to conceptualize general planning strategies for
the case. When a patient’s prescription does not exactly match stored experience, the system retrieves the
closest available prior experience for that disease site based on prescription proximity. When no match
is found, it falls back to embedded domain knowledge. It then retrieves clinical goals through a prior-itized fallback. The system first checks for a patient-specific physician directive, then a disease-site and
fractionation-specific organ-sparing directive sheet, and finally the broadest institutional safety criteria
matched to the prescribed fractionation schedule. The agent is also capable of drawing on embedded
6

---

<!-- Page 7 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Figure 3. The 7-agent orchestration pipeline. Memory Bootstrap executes once per session at start. The per-iteration sequence
proceeds as dose-volume histogram (DVH) Analysis →Image Analysis →Planning →Critic (quality-assurance gate) →Tool
Execution, followed by treatment planning system (TPS) plan optimization and dose calculation. The Critic may reject proposed
modifications, returning them to the Planning Agent for revision before proceeding to Tool Execution. Memory Consolidation
executes once at session end for calibration cases only, performing knowledge extraction and write-back to the institutional
knowledge base.
Figure 4. Example of a structured typed response from an agent. This particular schema required strategy articulation (EXPECTED
EFFECT) and risk assessment (WARNINGS) before executable commands, enforcing analytical reasoning prior to plan execution.
The commands reference planning target volume (PTV) coverage objectives, normal tissue objective (NTO) parameters, and
dose metrics such as the volume receiving at least a specified dose (Vx cGy) and the dose to a given percentage of the structure
volume (Dx%). Rx denotes the prescription dose.
read-only clinical reference material, such as Quantitative Analyses of Normal Tissue-Effects in the Clinic
(QUANTEC), when formulating its recommendations [9].
The DVH Analysis Agent receives predicted DVH tables based on the output from the directive-conditioned dose prediction model. From the 2nd iteration onward, current and prior iteration distri-butions are additionally provided. The agent produces per-structure dose summaries and evaluates each
clinical goal against current DVH metrics, reporting regressions, critical findings, improvement opportu-nities, and the clinical goal achievement percentage.
The Image Analysis Agent receives axial CT images centered on the PTV. At the 1st iteration, the
agent performs anatomical analysis of structure geometry and spatial relationships. From the 2nd iter-ation onward, dose distribution overlays are included, and the agent identifies spatial patterns includ-ing hotspots, cold spots, dose gradients, and conformality deficiencies not apparent from DVH metrics
alone.
7

---

<!-- Page 8 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Table 1. Tool access assignment for the 7-agent orchestration pipeline. Each agent is restricted
to the listed access types at session initialization. Abbreviations: DVH, dose-volume
histogram; TPS, treatment planning system.
Agent
Tool access
Access type
Memory Bootstrap
Plan query, memory read
Read only
DVH Analysis
None
—
Image Analysis
None
—
Planning
None
—
Critic
None
—
Tool Execution
TPS command dispatch
Dispatch only
Memory Consolidation
Memory read + write
Read + write
The Planning Agent compiles upstream analysis from the DVH Analysis and Image Analysis agents
into a structured response comprising three fields (figure 4). These fields are an expected effect state-ment articulating the anticipated dosimetric outcome of each proposed change, a warnings section iden-tifying potential trade-offs, and a list of executable commands with per-command rationale. The agent
is instructed to identify previously unsuccessful strategies and repetitive modification patterns to guide
its next approach. The platform supports optional end-user feedback, which is integrated directly into
command generation when provided, although this capability was not exercised during evaluation. This
agent maintains a persistent conversation history across iterations, whereas all other agent histories are
re-initialized per iteration.
The Critic Agent functions as a quality-assurance gate that reviews the Planning Agent’s output. It
evaluates proposed modification commands against a structured safety taxonomy spanning immediate
rejection criteria (e.g. lower-bound objectives applied to organs at risk, removal of PTV coverage objec-tives), advisory warnings (e.g. priority imbalance, parameter range violations), and command consistency
checks. The agent returns a 3-value verdict (approved, approved with warnings, or rejected) with per-command issue records and suggested corrections. Rejected proposals are returned to the Planning Agent
with rationale for revision in a within-iteration feedback loop. Advisory warnings are carried forward
into subsequent iterations to maintain quality-assurance continuity.
The Tool Execution Agent evaluates each modification command individually within a focused con-text window, verifying that the requested action is consistent with the rationale provided by the Planning
Agent. It then executes validated commands as TPS scripting calls through the integration layer.
The Memory Consolidation Agent executes once at session end and was enabled only for the calibra-tion cohort (disabled during evaluation to prevent test-case bias). It analyzes the full optimization trajec-tory, extracts generalizable insights including effective strategies, organ-sparing patterns, dose-priority
relationships, and geometry-specific trade-offs, and persists these to the institutional knowledge base
organized by disease site. Each insight is annotated with its subjective confidence score based on the ses-sion’s outcome. Knowledge is organized by disease site and prescription, with write access restricted to
the disease-site-specific learning directory.
Agentic tool access is governed as summarized in table 1. The Tool Execution Agent holds exclusive
command dispatch access, constituting the sole pathway through which plan modifications are issued to
the commercial TPS.
2.3. Workflow
Each planning session begins with initialization: the end-user selects a patient and identifies a clinical
reference plan with appropriate beam geometry. The platform creates a new AI plan that inherits the
beam arrangement and prescription parameters from the clinical reference plan. This plan starts with
no prior dose distribution and no optimization objectives, ensuring that all objectives are initialized
autonomously by the agentic orchestration layer. Structures are identified and classified into anatomi-cal roles (Body, PTV, clinical target volume (CTV), gross tumor volume (GTV), OAR) using DICOM
metadata and an institutional alias library. Per-OAR geometry metrics are then computed relative to the
PTV, including overlap volume, nearest surface-to-surface distance, and centroid-to-centroid distance.
The Memory Bootstrap Agent uses the classified structures and prescription parameters to identify
the disease site and retrieve clinical goals through the prioritized fallback described above. Then, the
directive-conditioned 3D dose prediction model is invoked: the platform assembles the input tensor from
TPS-extracted data, and the model predicts a dose distribution from which DVH metrics are computed
per structure. Predicted DVH values serve as an achievability reference for objective initialization and
modification in subsequent iterations.
8

---

<!-- Page 9 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Table 2. Input tensor channel specification for the directive-conditioned dose prediction model. Channels 5–7 encode
dosimetric goals by spatially mapping constraint values to each structure’s physical location. Unspecified OAR regions were
assigned 95% of the plan prescription dose. Abbreviations: CT, computed tomography; RED, relative electron density; OAR,
organ at risk; PTV, planning target volume.
Channel
Content
Encoding
1
CT image (relative electron density)
RED, normalized to [0, 1.0]
2
OARs (unique random decimal per structure)
Values in (0, 1.0]
3
Euclidean distance to nearest isocenter
Millimeters
4
PTVs
Gy/100
5
Dosimetric goal: maximum (spatially mapped)
Spatially mapped max dose goals
6
Dosimetric goal: mean (spatially mapped)
Spatially mapped mean dose goals
7
Dosimetric goal: volumetric (spatially mapped)
Spatially mapped dose limits at spared organ
subvolumes, prioritizing voxels distant from
PTV
Next, the iterative optimization loop refines plans toward clinical acceptance criteria and dosimet-ric criteria. Each iteration proceeds through DVH Analysis, Image Analysis, Planning, Critic, and Tool
Execution agents in sequence. Each agent receives role-appropriate context per iteration, drawn from
available sources including predicted, current, and prior DVH metrics, clinical goals, per-structure objec-tive change summaries, and axial dose images. DVH tables presented to agents were computed at a bin
interval of 100 cGy to balance dosimetric granularity with effective context window utilization.
During evaluation, clinical reference plan data was completely withheld from agent context. The plat-form supports optional end-user feedback through the human-in-the-loop interface, which is integrated
directly into the Planning Agent’s command generation when provided. This capability was not exercised
during evaluation, and all 60 cases ran fully autonomously.
Following the Tool Execution Agent’s execution, modifications are committed to the TPS through the
integration layer. The platform then sequentially executes plan optimization and dose calculation, and
updates with the latest 3D dose distribution, DVH metrics, achievement scores, and axial dose images.
The iterative loop proceeds to the next iteration until the maximum iteration budget is reached. Upon
session completion, the Memory Consolidation Agent analyzes the optimization trajectory and persists
extracted insights to the institutional knowledge base (calibration cases only).
2.4. Directive-conditioned 3D dose prediction
The compound AI platform incorporates a directive-conditioned 3D dose prediction model as intro-duced in section I.6, callable by the agentic orchestration layer to supply spatially informed objective ini-tialization during autonomous planning. The model is a hybrid 3D U-Net with a transformer bottleneck,
comprising 5 encoder and 5 decoder levels with skip connections. The model was trained from scratch
with randomly initialized weights on a site-agnostic cohort of 700 patients with physician directives
extracted from our institutional database. The architecture and training procedure are described in our
previous work [66]. As described in section I.6, the model serves as a warm-start for downstream agent
tuning rather than as a final predictor, so state-of-the-art prediction accuracy is not required. Any alter-native architecture or training procedure producing a dose prediction from directive-conditioned inputs
would integrate identically into the compound-AI platform, so neither is a focus of the present work.
The cited prior work included an optional plan-sum prediction component for multi-plan treatment
courses, which we excluded here because retrospective curation of plan-sum dosimetric goals proved
challenging due to inconsistent separation of plan-specific and cumulative constraints in clinical direc-tive records.
The 7-channel input shown in table 2 conveys patient anatomy, target prescriptions, and dosimetric
goals to the prediction model, corresponding to the single-plan variant of our prior work. CT images
were converted from Hounsfield units (HU) to RED using our institution’s calibration curve. The 3
dosimetric goal channels were generated by spatially mapping dosimetrist goals (maximum, mean, and
volumetric) to each corresponding structure’s voxels, with unspecified OAR regions assigned 95% of the
plan prescription dose. The model input was built by extracting data through the TPS scripting host and
resampling to 2 mm isotropic resolution. Clinical inference used a TorchScript-compiled model with
sliding window inference over 160 × 192 × 192 voxel patches for memory-efficient processing.
2.5. Patient cohort
To evaluate this platform, we conducted a retrospective study under an institutional review board (IRB)-
approved protocol at University of Texas Southwestern Medical Center . We assembled a cohort of 60
9

---

<!-- Page 10 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Table 3. Patient cohort summary by disease site. Abbreviations: Rx, prescription; Fx, fractions; Gy/fx, dose per
fraction.
Site
n
Rx Dose range (Gy)
Rx Fx Range
Rx Gy/fx range
Brain
20
20–60
5–33
1.80–5.00
Lung
20
45–60
3–30
1.80–18.00
Prostate
20
40–79.2
5–44
1.80–9.00
Table 4. Calibration cohort used to populate the institutional knowledge base. Abbreviations: Rx, prescription; Fx,
fractions; Gy/fx, dose per fraction.
Site
n
Rx Dose range (Gy)
Rx Fx Range
Rx Gy/fx range
Brain
7
40.05–60
15–30
1.90–2.67
Lung
6
50–60
3–30
1.80–18.00
Prostate
7
25–70.2
5–39
1.80–5.00
previously treated clinical plans spanning 3 anatomically distinct disease sites. Within each site, cases
were evenly split between IMRT and VMAT (10 each). Prescription regimens were not restricted, encom-passing both hypofractionated and conventionally fractionated schemes as summarized in table 3. PTV
sizes averaged 248.5 ± 240.9 cc (range 14.6–1311.8 cc) across the cohort, with site-specific means of
346.9 ± 271.2 cc (range 42.4–1311.8 cc) for brain, 136.1 ± 117.9 cc (range 14.6–415.8 cc) for lung, and
262.6 ± 262.8 cc (range 63.6–881.8 cc) for prostate. Lung laterality was distributed as 11 left-sided, 7
right-sided, and 2 midline/central. Brain laterality was distributed as 8 left-sided, 8 right-sided, and 4
midline/central. Beam arrangement was held constant between the clinical reference plan and AI plan for
each case, with VMAT cases ranging from 1 to 5 arcs and IMRT cases ranging from 5 to 9 static fields
depending on the original clinical plan design. All clinical reference plans served as blinded benchmarks
for autonomous plan quality evaluation.
Prior to evaluation, the institutional knowledge base was populated through a two-stage calibration
process using an independent cohort of 20 patients (table 4). The goal of calibration was to extend the
institutional knowledge base through worked examples. The platform planned each calibration case with
full knowledge of the clinical reference plan, compared its own optimization decisions against that clin-ical plan, and recorded its resulting observations to the knowledge base for retrieval by subsequent ses-sions. No parameters of the dose prediction model or the language model were updated at any point
in this calibration. In the first stage, each calibration case was processed with the agentic orchestration
layer permitted to reference the corresponding clinical reference plan. The Memory Consolidation Agent
updated the knowledge base after each case to record site-specific optimization learnings. In the second
stage, a batched retrospective pass over the calibration data was performed to distill more generalized
lessons across cases. Each case was passed to the Memory Consolidation Agent with a prompt oriented
toward extracting transferable institutional patterns rather than session-specific observations. This cali-bration phase was distinct from the evaluation cohort and served to populate the institutional knowledge
base before autonomous planning was assessed. During evaluation, reference plan access and Memory
Consolidation writing were both disabled to prevent knowledge accumulation from test cases biasing
subsequent plans within the cohort.
Each case was processed through the platform for 5 autonomous optimization iterations without
manual intervention. For fair dosimetric comparison, the optimization model, dose calculation algo-rithm (Anisotropic Analytical Algorithm, AAA), and calculation grid resolution (0.15 cm for stereotactic
cases, 0.25 cm otherwise) were matched between AI and clinical reference plans. After the final iteration,
each AI plan was normalized so that primary PTV coverage matched the corresponding clinical refer-ence plan’s coverage, ensuring that dosimetric comparisons reflected OAR sparing differences rather than
coverage discrepancies. We benchmarked AI-generated plans against the corresponding clinical reference
plans using the proportion of dosimetric criteria satisfied.
2.6. Evaluation metrics and baselines
We assessed plan quality using an achievement score defined as the proportion of dosimetric criteria sat-isfied, expressed as a percentage. Each structure-directive pair was evaluated against DVH metrics from
the plan dose distribution to produce a binary achieved or not-met outcome. The achievement score was
computed as shown in equation (1),
Achievement Score(%) = Goals Achieved
Total Goals
× 100.
(1)
10

---

<!-- Page 11 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Table 5. Scope of the dose-constraint evaluation framework by disease site, structure, and DVH endpoint. A
checkmark indicates that the endpoint is used at least once for that structure within the site. Thresholds depend on
prescription and fractionation, so one checkmark may represent several per-structure constraints at different dose
levels or volumes (e.g. multiple VD constraints on the bladder). Sub-regions (e.g. rectal wall, bladder wall, lungs-PTV)
are aggregated into their parent structure’s row. Abbreviations: PTV, planning target volume; Dmax, maximum point
dose; Dmin, minimum point dose; Dmean, mean dose; DV, partial-volume dose (absolute or fractional, e.g. D5cc, D50%);
VD, volume receiving at least dose D; L/R, left/right.
Site
Structure
Dmax
Dmin
Dmean
DV /VD
All
PTV
✓
✓
—
✓
Brain
Brainstem
✓
—
—
✓
Cochlea (L/R)
✓
—
—
✓
Eye (L/R)
✓
—
✓
—
Lens (L/R)
✓
—
—
—
Optic Nerves / Chiasm
✓
—
—
✓
Spinal Cord
✓
—
—
✓
Lung
Bronchus
✓
—
—
✓
Esophagus
✓
—
—
✓
Great Vessels
✓
—
—
✓
Heart
✓
—
—
✓
Lungs
—
—
—
✓
Ribs
✓
—
—
✓
Spinal Cord
✓
—
—
✓
Prostate
Bladder
✓
—
—
✓
Bowel
✓
—
—
✓
Cauda Equina
✓
—
—
✓
Femoral Head (L/R)
—
—
✓
✓
Penile Bulb
✓
—
✓
✓
Rectum
✓
—
—
✓
Sigmoid
✓
—
—
✓
Urethra
✓
—
—
—
Per-structure dosimetric criteria for achievement score calculation spanned five endpoint types across
PTVs and OARs: maximum and minimum point dose (Dmax, Dmin), mean dose (Dmean), partial-volume
dose (DV, e.g. D5cc or D50%), and volume receiving at least a given dose (VD, e.g. V30%Rx). Table 5 sum-marizes which endpoints apply per structure. Constraint thresholds depend on prescription and fraction-ation: a prostate plan’s rectum sparing may target V4500cGy, V6000cGy, and V7000cGy under conventional
fractionation, but V1800cGy, V2900cGy, and V3850cGy for a 5-fraction prescription. Threshold values vary
across sites, structures, and prescriptions, and the full combination is too large to tabulate. The table
therefore reports which endpoints apply rather than their various numerical thresholds. Appendix A lists
explicit thresholds used for each structure, stratified by disease site and fractionation.
To contextualize the autonomous planning timeline, we analyzed 14 756 treatment plans generated at
our institution between 2021 and 2025 . Planning time was defined as the elapsed time from physician
contour approval to planner task completion in the institutional record-and-verify system.
2.7. Statistical analysis
Achievement score differences between clinical reference and AI plans were assessed using the Wilcoxon
signed-rank test. Subgroup comparisons by disease site and delivery technique were corrected for mul-tiple comparisons using the Benjamini–Hochberg procedure. Statistical significance was defined as
adjusted p < 0.05, and all reported p-values were two-tailed. Per-structure DVH metric differences were
computed as paired deltas (AI minus reference) and reported as the mean ± standard deviation.
3. Results
3.1. Execution summary
All 60 cases completed the full 5-iteration optimization pipeline without manual intervention or pipeline
failure. The cohort comprised 20 brain, 20 lung, and 20 prostate cases, evenly divided between IMRT
(n = 30) and VMAT (n = 30) delivery techniques (table 3). The AI agents executed 63.5 ± 8.7 actions
per case across 5 iterations (12.7 per iteration).
11

---

<!-- Page 12 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Table 6. Achievement scores (proportion of dosimetric criteria satisfied) for clinical reference plans versus AI plans (best of 5
iterations). ∆Median is the median paired difference (%). Wilcoxon signed-rank p-values for subgroups are reported with
Benjamini–Hochberg correction; the overall comparison is reported without correction. +/ = /−denotes the number of cases in which
the AI plan scored higher, equal, or lower than the reference, respectively. Bold indicates adjusted p < 0.05. Abbreviations: AI, artificial
intelligence; IMRT, intensity-modulated radiation therapy; VMAT, volumetric modulated arc therapy; ∆, difference.
Subgroup
n
Reference (%)
AI Plan (%)
∆Med (%)
p
+ / = / −
All Plans
60
85.2 ± 10.8
89.8 ± 9.4
5.1
< 0.001
35 / 13 / 12
Brain
20
84.0 ± 10.2
88.9 ± 11.7
5.3
0.026
11 / 5 / 4
Lung
20
88.6 ± 8.3
92.0 ± 7.3
4.9
0.165
11 / 5 / 4
Prostate
20
82.9 ± 13.0
88.6 ± 8.7
5.5
0.026
13 / 3 / 4
IMRT
30
84.3 ± 11.8
94.1 ± 6.7
8.5
< 0.001
25 / 5 / 0
VMAT
30
86.1 ± 9.7
85.6 ± 9.9
0.0
0.770
10 / 8 / 12
Brain IMRT
10
85.9 ± 8.8
95.2 ± 5.1
—
—
—
Brain VMAT
10
82.1 ± 11.5
82.6 ± 13.2
—
—
—
Lung IMRT
10
87.3 ± 8.7
96.3 ± 4.5
—
—
—
Lung VMAT
10
89.9 ± 8.1
87.8 ± 7.3
—
—
—
Prostate IMRT
10
79.6 ± 16.1
90.8 ± 8.9
—
—
—
Prostate VMAT
10
86.2 ± 8.5
86.4 ± 8.4
—
—
—
3.2. Achievement scores
As shown in table 6, AI plans demonstrated statistically significant differences in achievement scores
compared to clinical reference plans (p < 0.001) with 35 of 60 cases improved, 13 unchanged, and 12
lower. When stratified by disease site, prostate and brain cases both showed statistically significant differ-ences (adjusted p = 0.026). Lung cases, which had the highest baseline reference scores among the three
sites, did not reach significance (adjusted p = 0.165).
The results reveal asymmetry between delivery techniques. As shown in figure 5, IMRT plans
improved substantially, with 25 of 30 cases showing higher achievement scores and none worsening
(p < 0.001). This improvement was uniform across all three disease sites. VMAT plans showed compa-rable performance to clinical reference plans (p = 0.770), with 10 of 30 improved and 12 worsened.
3.3. Achievement score trajectories
A fixed 5-iteration optimization budget was applied across all disease sites for controlled evaluation.
IMRT plans improved progressively across all five optimization iterations at every disease site (figure 6).
All three IMRT trajectories exceeded their respective clinical reference baselines from iteration 1 onward
and continued to gain through iteration 5, with lung IMRT showing the largest single-iteration jump
between iterations 2 and 3. Prostate IMRT improved monotonically across all five iterations.
VMAT plans showed different iteration dynamics than IMRT. VMAT achievement scores were com-parable to clinical reference baselines throughout (p = 0.770), though the progressive improvement pat-tern observed for IMRT was not replicated. Lung VMAT scores were highest at iteration 1, brain VMAT
peaked at iteration 4, and prostate VMAT remained stable across iterations. These technique-dependent
iteration patterns suggest that VMAT optimization may benefit from different convergence strategies
than the fixed five-iteration budget used in this study.
Across all 60 cases, the best achievement score was reached at iteration 2.47 ± 1.44 (median 2),
and 53.3% had peaked by the second iteration. IMRT plans benefited more from continued iteration
than VMAT plans (2.67 ± 1.40 versus 2.27 ± 1.48). Lung cases peaked earliest at 2.10 ± 1.25, with 50%
reaching their best score at iteration 1, whereas brain and prostate cases required additional iterations
(2.70 ± 1.38 and 2.60 ± 1.67). Lung VMAT peaked earliest of all subgroups at 1.50 ± 0.85, with 70% of
cases peaking at iteration 1.
3.4. Per-structure dosimetric comparison
Target coverage was preserved in AI plans, with PTV D95% differing by −0.86 %Rx as in table 7. OARs
present in fewer than 10 cases (n < 10) were omitted from the table due to their limited sample size,
as well as for brevity. AI plans achieved OAR dose reductions across all three disease sites. The largest
improvements were observed for prostate OARs (femorals, penile bulb, bladder) and brain OARs
(cochleas, eyes), while lung OAR reductions were smaller but consistent. Serial organ constraints were
maintained, with spinal cord and brainstem Dmax showing no clinically meaningful differences. Thirteen
12

---

<!-- Page 13 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Figure 5. Paired achievement scores for clinical reference plans (squares) versus artificial intelligence (AI) plans (circles), strati-fied by delivery technique. Each line connects one patient’s reference and AI scores, colored by outcome: improvement (blue), no
change (gray), or worsening (red). (A) Intensity-modulated radiation therapy (IMRT) cases showed near-universal improvement
(25/30 improved, 0/30 worsened, p < 0.001). (B) Volumetric modulated arc therapy (VMAT) cases showed mixed results (10/30
improved, 12/30 worsened, p = 0.770).
Figure 6. Achievement score trajectories across five optimization iterations, stratified by delivery technique. The 5-iteration
budget was held fixed across disease sites for controlled evaluation. Diamond markers indicate clinical reference baselines.
(A) Intensity-modulated radiation therapy (IMRT) plans improved progressively across all three disease sites, exceeding their
clinical reference baselines from iteration 1 onward. (B) Volumetric modulated arc therapy (VMAT) plans showed variable itera-tion behavior, with achievement scores comparable to clinical reference baselines (p = 0.770). Shaded regions indicate deviation
from the clinical reference. Error bars denote ± 1 standard error (n = 10 per subgroup). Across all 60 cases, the best achievement
score was reached at iteration 2.47 ± 1.44, and 53.3% of cases peaked by iteration 2. These observations are consistent with the
budget exceeding typical convergence requirements.
13

---

<!-- Page 14 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Table 7. Per-structure DVH metric differences between AI plans (best of 5 iterations) and clinical reference plans, stratified by disease
site. ∆= AI −Reference reported as the mean paired difference; positive values indicate higher dose or volume in AI plans, negative
values indicate lower. PTV metrics reflect the primary (highest-dose) target only. Both AI and clinical reference plans were normalized
to the clinical reference plan prescription coverage, so D95% values are not necessarily uniformly equal to 100% of the prescription dose.
Per-site sections aggregate the 20 cases per disease site; n denotes the number of cases for which the structure was contoured and
evaluable. OARs present in fewer than 10 cases were omitted from the table due to their limited sample size. Abbreviations: AI, artificial
intelligence; OAR, organ at risk; PTV, planning target volume; SD, standard deviation; Rx, prescription; Dmax, maximum point dose;
Dmin, minimum point dose; Dmean, mean dose; D95%, dose to 95% of the structure volume; D5cc, dose to the highest-dose 5 cm3; VD,
volume receiving at least dose D; % vol, percent volume.
Site
Structure
Metric
n
∆
SD
Unit
All
PTV
Dmax
60
−2.50
10.92
%Rx
PTV
Dmin
60
+1.43
10.15
%Rx
PTV
D95%
60
−0.86
1.82
%Rx
Spinal Cord
Dmax
41
−0.37
5.83
%Rx
Brain
Brainstem
Dmax
20
−1.16
5.41
%Rx
Cochleas (L+R)
Dmax
17
−4.27
10.72
%Rx
Cochleas (L+R)
Dmean
17
−4.43
9.26
%Rx
Eyes (L+R)
Dmax
19
−3.01
9.90
%Rx
Eyes (L+R)
Dmean
19
−2.08
4.37
%Rx
Optics (Nerves + Chiasm)
Dmax
20
−2.55
11.00
%Rx
Lung
Esophagus
Dmax
20
+0.67
7.14
%Rx
Esophagus
Dmean
20
−0.45
2.39
%Rx
Heart
Dmax
20
−4.52
13.26
%Rx
Heart
Dmean
20
−0.83
1.36
%Rx
Lungs (L+R)
Dmean
20
−0.77
1.33
%Rx
Lungs (L+R)
V20 Gy
20
−0.42
1.48
% vol
Prostate
Bladder
Dmax
20
+1.06
2.74
%Rx
Bladder
V50%Rx
20
−3.39
9.16
% vol
Bowel
Dmax
16
−2.35
3.31
%Rx
Bowel
D5cc
16
−2.11
4.70
%Rx
Cauda Equina
Dmax
12
−1.59
4.32
%Rx
Femoral Heads (L+R)
Dmax
20
−5.34
7.94
%Rx
Femoral Heads (L+R)
V30%Rx
20
−1.19
10.68
% vol
Penile Bulb
Dmax
19
−4.21
7.82
%Rx
Penile Bulb
Dmean
19
−3.97
5.65
%Rx
Rectum
Dmax
20
−0.95
3.65
%Rx
Rectum
V50%Rx
20
−0.74
8.94
% vol
OARs achieved 100% directive satisfaction across all evaluated plans (n ⩾3), including spinal cord,
penile bulb, bowel, femoral heads, and lungs.
Relative to clinical reference plans, AI plans showed a per-plan monitor unit (MU) change of +8.1 ±
32.3% overall (p = 0.210), indicating that the observed dosimetric improvements did not come at the
cost of substantially increased delivery complexity.
3.5. AI agent behavior analysis
Across 60 plans, the platform executed 2,859 objective modifications during the refinement phase (itera-tions 2–5), averaging 47.6 ± 7.7 per plan and 11.9 ± 2.9 per refinement iteration (table 8). Absolute dose
perturbation magnitudes decreased from 217 cGy at iteration 2 to 130 cGy at iteration 5, a 40% reduc-tion, while the number of modifications per iteration remained stable at approximately 12. New objec-tive additions declined from 2.1 per plan at iteration 2 to 0.7 at iteration 5, indicating that the objective
landscape was established early and subsequent iterations focused on parameter tuning. Modifications
were balanced between OAR (58%) and PTV (42%) objectives overall, with early iterations favoring OAR
modifications (63% at iteration 2) and later iterations approaching parity (54% OAR at iteration 4).
Site-specific dynamics were consistent across disease sites (table 9). By objective type, maximum-dose
(32.3%) and volumetric (31.6%) objectives were modified most often and together accounted for nearly
two-thirds of all actions (table 10). Lower-bound (26.6%) and mean-dose (9.5%) objectives were mod-ified less frequently. Maximum-dose objectives carried the largest dose perturbations (226 ± 389 cGy).
Lower-bound objectives carried the largest priority changes (26.5 ± 16.9).
14

---

<!-- Page 15 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Table 8. Per-iteration optimization dynamics during the refinement phase (iterations 2–5) across all 60 plans. Total modifications
include objective additions, parameter modifications, and removals. Dose and priority changes reflect absolute magnitudes of
parameter perturbations. OAR/PTV percentages are based on all modification actions targeting identified structures. Abbreviations:
Iter., iteration; Mods, modifications; Obj., objectives; ∆, change; Pri., priority; OAR, organ at risk; PTV, planning target volume.
Iter.
Mods/Plan
Added
Removed
|∆Dose| (cGy)
|∆Pri.|
%OAR/%PTV
2
12.7 ± 2.8
2.1
0.1
217 ± 291
22.8 ± 17.9
63/37
3
11.5 ± 3.0
1.6
0.1
177 ± 365
21.7 ± 16.1
58/42
4
11.8 ± 2.7
1.1
0.1
152 ± 318
19.9 ± 12.5
54/46
5
11.7 ± 3.1
0.7
0.1
130 ± 250
19.9 ± 13.7
58/42
2–5
11.9 ± 2.9
1.4
0.1
168 ± 309
21.0 ± 15.1
58/42
Table 9. Site-specific optimization dynamics during the refinement phase (iterations 2–5). Each site comprises 20 plans (10 IMRT, 10
VMAT). Values represent per-plan per-iteration means across all refinement iterations. Abbreviations: Mods, modifications; ∆, change;
Pri., priority; OAR, organ at risk; PTV, planning target volume; IMRT, intensity-modulated radiation therapy; VMAT, volumetric
modulated arc therapy.
Site
Mods/Plan
Added
Removed
|∆Dose| (cGy)
|∆Pri.|
%OAR/%PTV
Brain
11.2 ± 3.4
1.5
0.1
156 ± 305
25.6 ± 16.6
48/52
Lung
12.0 ± 2.4
1.0
0.1
181 ± 331
20.3 ± 14.8
62/38
Prostate
12.6 ± 2.8
1.8
0.1
167 ± 290
17.8 ± 13.1
64/36
Table 10. Optimization dynamics by objective type during the refinement phase (iterations 2–5) across all 60 plans. Lower =
lower-bound objectives; Max = upper-bound at 0% volume (maximum dose constraints); Volumetric = upper-bound at >0%
volume; Mean = mean dose objectives. Percentages represent each type’s share of all classified actions at each iteration. Dose and
priority change magnitudes reflect absolute perturbation values. Abbreviations: Iter., iteration; ∆, change; Pri., priority.
Type
% of Actions
|∆Dose| (cGy)
|∆Pri.|
Iter. 2
Iter. 3
Iter. 4
Iter. 5
Average
Lower
27.4%
26.2%
27.0%
25.6%
26.6%
82 ± 95
26.5 ± 16.9
Max
33.1%
32.5%
30.6%
33.0%
32.3%
226 ± 389
22.4 ± 15.9
Volumetric
26.8%
33.1%
34.3%
32.4%
31.6%
177 ± 350
17.0 ± 11.5
Mean
12.7%
8.2%
8.1%
9.0%
9.5%
151 ± 140
12.2 ± 7.4
All
100.0%
100.0%
100.0%
100.0%
100.0%
168 ± 309
21.0 ± 15.1
3.6. Qualitative comparison
Figure 7 shows a prostate with nodes case receiving 40 Gy in 16 fractions. Figure 8 shows a lung
case receiving 60 Gy in 30 fractions. Figure 9 shows a brain case receiving 59.4 Gy in 33 fractions.
Supplementary figures for six additional cases (two per disease site with unique prescription doses) are
provided in appendix B.
3.7. Computational performance and cost
The platform’s orchestration layer, dose prediction model, and commercial TPS integration all ran on a
single TPS-compatible workstation. LLM agent reasoning was performed via API access to our institu-tion’s cloud-based deployment, so local LLM compute was not required on the workstation. The dose
prediction model ran on CPU and generally completed each prediction in under 1 min, but can be
accelerated to 1–2 s with a GPU such as an NVIDIA RTX 4090. Total pipeline duration was 101.1 ± 63.5
min per case, of which AI agent reasoning consumed 5.2 ± 1.7 min per iteration and the remainder was
commercial TPS optimization and dose calculation. Shared API key usage may have inflated variability
in agent reasoning time. For comparison, we collected planning turnaround times for 14 756 treatment
plans generated at our institution between 2021 and 2025. Across these plans, the time from physician
contour approval to planner task completion was 66.5 ± 47.7 h with a median of 53.4 h (interquartile
range: 26.3–96.8 h).
We calculated cost for the LLM’s API-based pricing at the time of evaluation. LLM inference cost was
estimated as $2.16 ± $0.22 per case (572143 ± 58992 tokens).
15

---

<!-- Page 16 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Figure 7. A prostate with nodes case that receives 40 Gy in 16 fractions. Top row: clinical reference plan. Bottom row: artificial
intelligence (AI) plan. Dose is overlaid on axial computed tomography (CT) images with the planning target volume (PTV)
(purple), bladder (yellow), and rectum (brown) contours displayed. Below the images is a dose-volume histogram (DVH) metric
comparison between the two plans. Overall, the AI plan achieved reduced bladder and rectum doses without significant cost to
PTV coverage.
4. Discussion
4.1. Summary of key findings
AI-generated plans achieved 89.8 ± 9.4% of dosimetric criteria compared with 85.2 ± 10.8% for clinical
reference plans, suggesting that the compound AI platform satisfied a greater proportion of dosimetric
criteria than clinical reference plans. These results spanned brain, lung, and prostate cases with prescrip-tion doses ranging from 20 to 79.2 Gy in 3 to 44 fractions, using both VMAT and IMRT techniques.
The iterative feedback loop appeared beneficial, as achievement scores improved from 84.0 ± 12.4% at
iteration 1 to 86.0 ± 13.1% at iteration 5. This trajectory suggests that iterative self-correction through
the agentic orchestration layer may represent a key mechanism within the compound AI platform. In
addition, the platform achieved these results without site-specific handling in the software, demonstrat-ing the feasibility of a site-agnostic approach that may match or exceed expert plan quality.
The objective dynamics data suggested that the platform engaged in substantive plan refinement
rather than superficial parameter perturbation. Dose perturbation magnitudes decreased across succes-sive iterations while the number of modifications per iteration remained stable, a pattern consistent with
coarse-to-fine optimization. The shift from OAR-dominated modifications in early iterations toward a
more balanced OAR/PTV distribution in later iterations suggested a two-phase strategy. The platform
prioritized organ sparing first and then redirected attention toward target coverage as OAR constraints
were progressively satisfied.
4.2. Comparison with existing approaches
The present platform differed from the 6 published LLM-based planning systems across 5 dimen-sions [56–61]. First, existing systems were restricted to 1 or 2 disease sites with relatively small and
homogeneous cohorts. The present platform was validated across 3 anatomically distinct sites (60 cases),
enabled by the directive-conditioned 3D dose prediction model and RAG-based knowledge retrieval.
Second, our system coordinated 7 specialized agents with quality assurance steps in each iteration. Third,
16

---

<!-- Page 17 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Figure 8. A lung case that receives 60 Gy in 30 fractions. Top row: clinical reference plan. Bottom row: artificial intelligence (AI)
plan. Dose is overlaid on axial computed tomography (CT) images with the planning target volume (PTV) (purple), esophagus
(light purple), heart (pink), and spinal canal (green) contours displayed. Below the images is a dose-volume histogram (DVH)
metric comparison between the two plans. The AI plan outperformed the clinical reference plan in most metrics, most particu-larly in the minimum dose delivered to the PTV.
to the best of our knowledge based on the information provided in each paper, all 6 systems required
optimization objectives to be initialized from non-agentic inputs (e.g. historical plans, curated templates,
or manual specification) [56, 57, 59, 60]. In comparison, our platform derived patient-specific initial
objectives autonomously from dose prediction. Fourth, no competing system integrated 3D dose pre-diction as an agentic tool. Fifth, we are the first to develop clinically deployable software that enables
autonomous agentic planning with structured end-user oversight.
A key architectural distinction was the role of the directive-conditioned 3D dose prediction model. It
served as a warm-start tool that generated predicted DVH values from which initial optimization objec-tives were autonomously derived, requiring no pre-existing objectives or manual initialization. Since the
model served as a warm start rather than a final predictor, absolute dose prediction accuracy was less
critical than providing a reasonable initial configuration from which agents iteratively refined.
4.3. Clinical implications
From a clinical perspective, the institutional planning time analysis yielded 66.5 ± 47.7 h (median 53.4
h) from physician contour approval to planner task completion. By comparison, the autonomous plat-form completed plans in 101.1 ± 63.5 min (∼1.7 h) across 5 iterations, representing approximately
2.5% of the institutional mean. If used to augment rather than replace the manual workflow, the agen-tic pipeline would add only this marginal time relative to the existing human effort. Additionally, the
pipeline requires no human supervision and could be executed during off-hours to avoid any impact on
the clinical schedule.
The platform may also address the inter-planner variability issue previously detailed. The institu-tional knowledge base accumulated optimization knowledge across sessions organized by disease site and
prescription. Insights independently observed across multiple sessions received incremented confirma-tion through progressive confidence refinement. By encoding and consistently applying this knowledge,
the platform could reduce the subjective inconsistency that underlies quality variation. Transparent agent
reasoning traces may also provide junior planners with demonstrations of expert-level decision-making,
which could accelerate competency development.
17

---

<!-- Page 18 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Figure 9. A brain case that receives 59.4 Gy in 33 fractions. Top row: clinical reference plan. Bottom row: artificial intelligence
(AI) plan. Dose is overlaid on axial computed tomography (CT) images with the planning target volume (PTV) (purple), left eye
(green), and right hippocampus (light green) contours displayed. Below the images is a dose-volume histogram (DVH) metric
comparison between the two plans. The AI plan substantially improved the minimum dose to the PTV while also substantially
reducing dose to the optics.
More broadly, the workforce shortages previously described underscore the need for planning
automation. By encoding institutional knowledge through the RAG system and applying it consistently
across cases, the platform could extend expert-level plan quality to settings with limited planning capac-ity. A site-agnostic autonomous planning platform that followed dosimetric criteria could provide these
settings with consistent planning quality, and plan automation for routine cases may enable the limited
expert workforce to focus on cases requiring human judgment.
4.4. Experimental design considerations
Several parameters were held fixed for controlled evaluation, including a uniform 5-iteration budget,
beam geometry copied from the clinical reference plan, a fixed agent-calling order for reproducibility,
and no use of the human-in-the-loop steering interface. In clinical deployment, these constraints could
be relaxed: the iteration budget could adapt to convergence behavior, beam geometry could be selected
from templated arrangements, and the platform could terminate early upon achieving clinical acceptance
criteria. The efficacy of real-time expert steering on plan quality would be interesting to investigate in
future works.
4.5. Limitations
We acknowledge several study limitations. This study’s cohort comprised a modest number of relatively
standard cases, sufficient for a preliminary evaluation of the agent. Future work should extend evaluation
to additional disease sites and to complex scenarios that reflect real clinical practice, such as multi-site
treatments or re-irradiation. In evaluation, the achievement score captured only formally documented
dosimetric criteria and may not have reflected the full scope of clinical intent. In practice, physicians
may convey implicit objectives through verbal communication or informal channels, and some prefer-ences may represent tacit clinical knowledge understood among experienced planners but not explicitly
documented. Plans that satisfied all documented criteria may therefore have underperformed relative to
the treating physician’s complete set of preferences. Future implementations could incorporate physician-specific preference profiles to improve adherence to individual clinical styles.
18

---

<!-- Page 19 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
The platform’s multi-component architecture introduces potential for cascading errors across the
agent pipeline. LLM agents may propose contradictory or clinically inappropriate objectives if reason-ing context is insufficient, a risk inherent to any LLM-based system. The multi-agent design partially
addresses this through cross-verification between specialized agents, though these safeguards do not
eliminate the risk entirely.
Several additional platform-level limitations were identified. The calibration cases used to populate
the institutional knowledge base were not thoroughly curated for optimal representativeness. The knowl-edge consolidation mechanism was disabled during evaluation to prevent test-set contamination, though
in clinical practice the platform could continuously refine its institutional knowledge as each new case is
planned. The platform did not include functionality for agents to create optimization-helper structures,
thereby restricting agents to structures already present in the patient’s structure set. The Image Analysis
Agent viewed a fixed set of axial slices rather than selecting slices based on clinical context.
The observed IMRT/VMAT performance asymmetry may also reflect a TPS API constraint specific
to direct aperture optimization. VMAT optimization in the commercial TPS used in this study directly
optimized multi-leaf collimator (MLC) leaf positions and dose rates at each control point through pro-gressive stages that began with large aperture adjustments and gradually reduced the permitted mag-nitude of change. Once early stages committed to aperture shapes, subsequent stages could only apply
small refinements. The scripting API permitted objective modifications only before the onset of each
new optimization, not between internal stages, preventing agents from adjusting objectives as the opti-mizer progressively constrained the delivery solution. In contrast, IMRT optimized over fluence maps
with uniform freedom across iterations, and MLC leaf sequencing occurred only after convergence. This
asymmetry in optimizer accessibility may partly explain why VMAT plans did not benefit from agentic
refinement to the same degree as IMRT plans.
4.6. Future directions
Several extensions are architecturally feasible. Careful curation of calibration patients across disease sites
could yield a stronger and more generalizable knowledge base. Agentic creation of and optimization with
optimization-helper structures represents a natural extension that could be implemented as an agentic
tool. Additionally, allowing the Image Analysis Agent to select which axial slices to evaluate could pro-vide more targeted spatial feedback during plan refinement. Lastly, the modular multi-agent architecture
imposes no inherent constraints on the number, specialization, or interaction patterns of agents, allow-ing the platform to be extended or reconfigured as clinical requirements and AI capabilities evolve.
5. Conclusion
We developed a compound AI platform for end-to-end autonomous radiotherapy treatment planning
that integrated multi-agent LLM orchestration, directive-conditioned 3D dose prediction, RAG-based
institutional knowledge retrieval, and real-time TPS integration. Integrating dose prediction as an agent-invoked tool enabled autonomous objective initialization, eliminating the dependence on curated tem-plates and manual specification that constrained prior LLM-based planning systems. Seven specialized
agents navigated the multi-objective optimization landscape through structured clinical reasoning across
five fully autonomous iterations per case. Evaluated on 60 retrospective cases across 3 disease sites with
heterogeneous prescriptions (20–79.2 Gy in 3 to 44 fractions), the platform achieved 89.8±9.4% of dosi-metric criteria versus 85.2±10.8% for clinical reference plans (p < 0.001), with pronounced improve-ment for IMRT plans (94.1±6.7% vs 84.3±11.8%, p < 0.001) and comparable VMAT performance
(85.6±9.9% vs 86.1±9.7%, p = 0.770). The site-agnostic design required no site-specific reconfiguration,
and each plan iteration in the autonomous pipeline completed in 20.2 ± 12.7 min, of which agentic rea-soning contributed 5.2 ± 1.7 min. These results established the feasibility of fully autonomous, universal
RT treatment planning through compound AI. The modular multi-agent architecture imposes no inher-ent constraints on agent specialization or platform scope, allowing the system to be extended as clinical
requirements and AI capabilities evolve.
Acknowledgment
This study is supported by NIH Grants R01CA237269, R01CA254377, and R01CA258987.
19

---

<!-- Page 20 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
Data availability statement
The data cannot be made publicly available upon publication because they contain sensitive personal
information. The data that support the findings of this study are available upon reasonable request from
the authors.
General dose constraints used for plan evaluation available at https://doi.org/10.1088/3049-477X/
ae7978/data1.
Conflicts of interest
There are no conflicts of interest to disclose.
ORCID iDs
Austen Matthew Maniscalco 0000-0001-7156-3239
Yang Kyun Park 0000-0002-3784-2653
Sean J Domal 0000-0002-5988-5240
Mu-Han Lin 0000-0002-7992-5465
Sanda Harabagiu 0000-0002-8186-1501
Steve B Jiang 0000-0002-3083-6752
Dan Nguyen 0000-0002-9590-0655
References
[1] Delaney G, Jacob S, Featherstone C and Barton M 2005 The role of radiotherapy in cancer treatment: estimating optimal utiliza-tion from a review of evidence-based clinical guidelines Cancer 104 1129–37
[2] Barton M B, Jacob S, Shafiq J, Wong K, Thompson S R, Hanna T P and Delaney G P 2014 Estimating the demand for radiotherapy
from the evidence: a review of changes from 2003 to 2012 Radiother. Oncol. 112 140–4
[3] Smith W P, Kim M, Holdsworth C, Liao J and Phillips M H 2016 Personalized treatment planning with a model of radiation ther-apy outcomes for use in multiobjective optimization of IMRT plans for prostate cancer Radiat. Oncol. 11 38
[4] Soltys S G et al 2021 Stereotactic Body Radiation Therapy for Spinal Metastases: tumor Control Probability Analyses and
Recommended Reporting Standards Int. J. Radiat. Oncol.∗Biol.∗Phys. 110 112–23
[5] Jensen I, Carl J, Lund B, Larsen E H and Nielsen J 2011 Radiobiological impact of reduced margins and treatment technique for
prostate cancer in terms of tumor control probability (tcp) and normal tissue complication probability (NTCP) Med. Dosim.
36 130–7
[6] Khan F M, Sperduto P W and Gibbons J P 2021 Khan’s Treatment Planning in Radiation Oncology 5th edn (Lippincott Williams &
Wilkins)
[7] Emami B, Lyman J, Brown A, Cola L, Goitein M, Munzenrider J E, Shank B, Solin L J and Wesson M 1991 Tolerance of normal
tissue to therapeutic irradiation Int. J. Radiat. Oncol.∗Biol.∗Phys. 21 109–22
[8] Halabi T, Craft D and Bortfeld T 2006 Dose–volume objectives in multi-criteria optimization Phys. Med. Biol. 51 3809–18
[9] Bentzen S M, Constine L S, Deasy J O, Eisbruch A, Jackson A, Marks L B, Haken R K T and Yorke E D 2010 Quantitative Analyses
of Normal Tissue Effects in the Clinic (QUANTEC): an Introduction to the Scientific Issues Int. J. Radiat. Oncol.∗Biol.∗Phys.
76 S3–S9
[10] Langendijk J A, Doornaert P, Leeuw I M V-de, Leemans C R, Aaronson N K and Slotman B J 2008 Impact of late treatment-related
toxicity on quality of life among patients with head and neck cancer treated with radiotherapy J. Clin. Oncol. 26 3770–6
[11] Qi X S, Wang J P, Gomez C L, Shao W, Xu X, King C, Low D A, Steinberg M and Kupelian P 2016 Plan quality and dosimet-ric association of patient-reported rectal and urinary toxicities for prostate stereotactic body radiotherapy Radiother. Oncol.
121 113–7
[12] Aird E and Conway J 2002 CT simulation for radiotherapy treatment planning Br. J. Radiol. 75 937–49
[13] Breedveld S, Storchi P R M, Voet P W J and Heijmen B J M 2012 iCycle: integrated, multicriterial beam angle and profile opti-mization for generation of coplanar and noncoplanar IMRT plans Med. Phys. 39 951–63
[14] Oliver M, Ansbacher W and Beckham W A 2009 Comparing planning time, delivery time and plan quality for IMRT, RapidArc
and Tomotherapy J. Appl. Clin. Med. Phys. 10 117–31
[15] Guo C, Huang P, Li Y and Dai J 2020 Accurate method for evaluating the duration of the entire radiotherapy process J. Appl. Clin.
Med. Phys. 21 252–8
[16] Agazaryan N, Chow P, Lamb J, Cao M, Raldow A, Beron P, Hegde J and Steinberg M 2020 The Timeliness initiative: continuous
process improvement for prompt initiation of radiation therapy treatment Adv. Radiat. Oncol. 5 1014–21
[17] Xu M J, Sinha S, Wang S, Friedlander T and Braunstein S E 2019 Comparison of radiation initiation timelines among varied refer-ral streams to identify sources of delay Int. J. Radiat. Oncol.∗Biol.∗Phys. 105 E462–3
[18] Karaca S and M K Bölükbas 2025 Time matters: a review of current radiotherapy practices and efficiency strategies Technol.
Cancer Res. Treat. 24 15330338251345376
[19] Hansen C R, Hussein M, Bernchou U, Zukauskaite R and Thwaites D 2022 Plan quality in radiotherapy treatment planning –
review of the factors and challenges J. Med. Imaging Radiat. Oncol. 66 267–78
[20] Cagni E et al 2021 Variations in head and neck treatment plan quality assessment among radiation oncologists and medical physi-cists in a single radiotherapy department Front. Oncol. 11 706034
20

---

<!-- Page 21 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
[21] Nelms B E, Robinson G, Markham J, Velasco K, Boyd S, Narayan S, Wheeler J and Sobczak M L 2012 Variation in external beam
treatment plan quality: an inter-institutional study of planners and planning systems Pract. Radiat. Oncol. 2 296–305
[22] Berry S L, Boczkowski A, Ma R, Mechalakos J and Hunt M 2016 Interobserver variability in radiation therapy plan output: results
of a single-institution study Pract. Radiat. Oncol. 6 442–9
[23] González Ferreira J A, Jaén Olasolo J, Azinovic I and Jeremic B 2015 Effect of radiotherapy delay in overall treatment time on local
control and survival in head and neck cancer: review of the literature Rep. Pract. Oncol. Radiother. 20 328–39
[24] Graboyes E M, Kompelli A R, Neskey D M, Brennan E, Nguyen S, Sterba K R, Warren G W, Hughes-Halbert C, Nussenbaum B
and Day T A 2019 Association of treatment delays with survival for patients with head and neck cancer: a systematic review JAMA
Otolaryngol. – Head Neck Surg. 145 166–77
[25] Mackillop W J 2007 Killing time: the consequences of delays in radiotherapy Radiother. Oncol. 84 1–4
[26] ˇZumer B, Perme M P, Jereb S and Strojan P 2020 Impact of delays in radiotherapy of head and neck cancer on outcome Radiat.
Oncol. 15 202
[27] Timmerman R D, Park C and Kavanagh B D 2007 The North American experience with stereotactic body radiation therapy in
non-small cell lung cancer J. Thorac. Oncol. 2 S101–12
[28] Schwartz D L and Dong L 2011 Adaptive radiation therapy for head and neck cancer—can an old goal evolve into a new standard?
J. Thorac. Oncol. 2011 1–13
[29] Lamb J et al 2017 Online adaptive radiation therapy: implementation of a new process of care Cureus 9 e1618
[30] Lemus O M D, Cao M, Cai B, Cummings M and Zheng D 2024 adaptive radiotherapy: next-generation radiotherapy Cancers
16 1206
[31] Zhu H et al 2024 Global radiotherapy demands and corresponding radiotherapy-professional workforce requirements in 2022 and
predicted to 2050: a population-based study Lancet Glob. Health 12 e1945–53
[32] Tumba N, Adewuyi S A, Eguzo K, Adenipekun A and Oyesegun R 2020 Radiotherapy waiting time in Northern Nigeria: experi-ence from a resource-limited setting Ecancermedicalscience 14 1097
[33] Das I J et al 2025 Adaptive radiation therapy: workforce implications Int. J. Radiat. Oncol.∗Biol.∗Phys. 122 881–3
[34] Zhang J, Ge Y, Sheng Y, Wang C, Zhang J, Wu Y, Wu Q, Yin F-F and Wu Q J 2020 Knowledge-based tradeoff hyperplanes for head
and neck treatment planning Int. J. Radiat. Oncol.∗Biol.∗Phys. 106 1095–103
[35] Momin S, Fu Y, Lei Y, Roper J, Bradley J D, Curran W J, Liu T and Yang X 2021 Knowledge-based radiation treatment planning: a
data-driven method survey J. Appl. Clin. Med. Phys. 22 16–44
[36] Tol J P, Dahele M, Delaney A R, Slotman B J and Verbakel W F A R 2015 Can knowledge-based DVH predictions be used for auto-mated, individualized quality assurance of radiotherapy treatment plans? Radiat. Oncol. 10 234
[37] Fogliata A, Cozzi L, Reggiori G, Stravato A, Lobefalo F, Franzese C, Franceschini D, Tomatis S and Scorsetti M 2019 RapidPlan
knowledge based planning: iterative learning process and model ability to steer planning strategies Radiat. Oncol. 14 187
[38] Jeong C, Park J W, Kwak J, Song S Y and Cho B 2019 Volumetric-modulated arc radiotherapy using knowledge-based planning:
application to spine stereotactic body radiotherapy Prog. Med. Phys. 30 94–103
[39] Miguel-Chumacero E, Currie G, Johnston A and Currie S 2018 Effectiveness of multi-criteria optimization-based trade-off explo-ration in combination with RapidPlan for head & neck radiotherapy planning Prog. Med. Phys. 13 229
[40] Cui S, Desprès P and Beaulieu L 2018 A multi-criteria optimization approach for HDR prostate brachytherapy: I. Pareto surface
approximation Phys. Med. Biol. 63 205004
[41] Breedveld S, Craft D, van Haveren R and Heijmen B 2019 Multi-criteria optimization and decision-making in radiotherapy Eur. J.
Oper. Res. 277 1–19
[42] Nguyen D, Long T, Jia X, Lu W, Gu X, Iqbal Z and Jiang S 2019 A feasibility study for predicting optimal radiation therapy dose
distributions of prostate cancer patients from patient anatomy using deep learning Sci. Rep. 9 1076
[43] Babier A, Zhang B, Mahmood R, Moore K L, Purdie T G, McNiven A L and Chan T C Y 2021 OpenKBP: the open-access
knowledge-based planning grand challenge and dataset Med. Phys. 48 5549–61
[44] Yu L et al 2025 Multicenter study on the versatility and adoption of AI-driven automated radiotherapy planning across cancer
types Nat. Commun. 17 867
[45] Song Y, Hu J, Liu Y, Hu H, Huang Y, Bai S and Yi Z 2020 Dose prediction using a deep neural network for accelerated planning of
rectal cancer radiotherapy Radiother. Oncol. 149 111–6
[46] Gronberg M P et al 2023 Deep learning–based dose prediction for automated, individualized quality assurance of head and neck
radiation therapy plans Pract. Radiat. Oncol. 13 e282–91
[47] Shen C, Gonzalez Y, Klages P, Qin N, Jung H, Chen L, Nguyen D, Jiang S B and Jia X 2019 Intelligent inverse treatment planning
via deep reinforcement learning, a proof-of-principle study in high dose-rate brachytherapy for cervical cancer Phys. Med. Biol.
64 115013
[48] Shen C, Nguyen D, Chen L, Gonzalez Y, McBeth R, Qin N, Jiang S B and Jia X 2020 Operating a treatment planning system using
a deep-reinforcement learning-based virtual treatment planner for prostate cancer intensity-modulated radiation therapy treat-ment planning Med. Phys. 47 2329–36
[49] Shen C, Chen L, Gonzalez Y and Jia X 2021 Improving efficiency of training a virtual treatment planner network via knowledge-guided deep reinforcement learning for intelligent automatic treatment planning of radiotherapy Med. Phys. 48 1909–20
[50] Sprouts D, Gao Y, Wang C, Jia X, Shen C and Chi Y 2022 The development of a deep reinforcement learning network for dose-volume-constrained treatment planning in prostate cancer intensity modulated radiotherapy Biomed. Phys. Eng. Express 8 045008
[51] Li C, Guo Y, Lin X, Feng X, Xu D and Yang R 2024 Deep reinforcement learning in radiation therapy planning optimization: a
comprehensive review Phys. Medica 125 104498
[52] Achiam J et al (OpenAI) 2023 GPT-4 Technical Report (arXiv: 2303.08774)
[53] Xi Z et al 2025 The rise and potential of large language model based agents: a survey Sci. China Inf. Sci. 68 121101
[54] Huang X, Liu W, Chen X, Wang X, Wang H, Lian D, Wang Y, Tang R and Chen E 2024 Understanding the planning of LLM
agents: a survey (arXiv: 2402.02716)
[55] Ferrag M A, Tihanyi N, and Debbah M 2025 from LLM reasoning to autonomous AI agents: a comprehensive review
(arXiv: 2504.19678)
[56] Wang Q et al 2025 A feasibility study of automating radiotherapy planning with large language model agents Phys. Med. Biol.
70 075007
[57] Liu S et al 2025 Automated radiotherapy treatment planning guided by GPT-4Vision Phys. Med. Biol. 70 155002
[58] Nusrat H, Luo B, Hall R, Kim J, Bagher-Ebadian H, Doemer A, Movsas B and Thind K 2025 Autonomous radiotherapy treatment
planning using DOLA: a privacy-preserving, LLM-based optimization agent (arXiv: 2503.17553)
21

---

<!-- Page 22 -->

Mach. Learn.: Health 2 (2026) 025005
A M Maniscalco et al
[59] Yang D, Wu X, Xie Y, Li X, Wu Q, Wu J and Sheng Y 2025 Zero-Shot large language model agents for fully automated radiotherapy
treatment planning (arXiv: 2510.11754)
[60] Wei S, Hu A, Liang Y, Yang J, Yu L, Li W, Yang B and Qiu J 2025 Feasibility study of automatic radiotherapy treatment planning for
cervical cancer using a large language model Radiat. Oncol. 20 77
[61] Nusrat H et al 2025 Automated stereotactic radiosurgery planning using a human-in-the-loop reasoning large language model
agent (arXiv: 2512.20586)
[62] Chaudhry G I, Choukse E, Goiri I, Fonseca R, Belay A and Bianchini R 2025 Towards resource-efficient compound AI systems
Proc. Workshop on Hot Topics in Operating Systems (ACM) pp 218–24
[63] Qiu J, Lam K, Li G, Acharya A, Wong T Y, Darzi A, Yuan W and Topol E J 2024 LLM-based agentic systems in medicine and
healthcare Nat. Mach. Intell. 6 1418–20
[64] Chen L, Davis J, Hanin B, Bailis P, Stoica I, Zaharia M and Zou J 2024 Are more LLM calls all you need? towards the scaling prop-erties of compound AI systems Advances in Neural Information Processing Systems vol 37 pp 45767–90
[65] Maniscalco A et al 2024 Multimodal radiotherapy dose prediction using a multi-task deep learning model Med. Phys. 51 3932–49
[66] Maniscalco A M, Zhong X, Domal S, Lin Y-C, Sher D, Lin M-H, Jiang S and Nguyen D 2026 Toward universal dose prediction: a
multi-scale, multi-objective framework for sequential boost radiotherapy Med. Phys. 53 e70523
22

---
