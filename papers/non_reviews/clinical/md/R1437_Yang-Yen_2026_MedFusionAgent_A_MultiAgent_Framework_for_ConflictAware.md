---
title: "MedFusion-Agent: A Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning in Multimorbidity"
first_author: "Yang-Yen"
year: 2026
doi: "10.1109/ACCESS.2026.3704838"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R1437_Yang-Yen_2026_MedFusionAgent_A_MultiAgent_Framework_for_ConflictAware.pdf"
total_pages: 22
---

# MedFusion-Agent: A Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning in Multimorbidity

**Authors/First Author:** Yang-Yen  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1109/ACCESS.2026.3704838  
**Source PDF:** [R1437_Yang-Yen_2026_MedFusionAgent_A_MultiAgent_Framework_for_ConflictAware.pdf](../pdf/R1437_Yang-Yen_2026_MedFusionAgent_A_MultiAgent_Framework_for_ConflictAware.pdf)

---

<!-- Page 1 -->

Received 13 May 2026, accepted 8 June 2026, date of publication 17 June 2026, date of current version 24 June 2026.
Digital Object Identifier 10.1109/ACCESS.2026.3704838
MedFusion-Agent: A Multi-Agent Framework for
Conflict-Aware Clinical Pharmacotherapy
Planning in Multimorbidity
YANG-YEN OU
, CHING-YUAN CHEN
, AND JHING-FA WANG
Department of Electrical Engineering, National Cheng Kung University, Tainan 70101, Taiwan
Corresponding author: Ching-Yuan Chen (n26131596@gs.ncku.edu.tw)
ABSTRACT
Multimorbidity pharmacotherapy planning requires reconciling conflicting guideline
recommendations, medication safety constraints, and therapeutic completeness. Existing large language
model (LLM)-based or collaboration-only systems can generate plausible suggestions, but they provide
limited support for stable conflict resolution and regimen-level safety checking. In this paper, MedFusion-Agent is proposed as a neuro-symbolic multi-agent framework that integrates guideline interpretation
with optimization-based conflict arbitration, deterministic safety checking, and iterative regimen repair.
It transforms unstructured guideline knowledge into structured candidate actions. It then applies mandatory
safety screening before finalizing the regimen, while preserving evidence traceability and risk annotations
for clinical review. The framework was evaluated using GPT-4o and Gemini 3 Pro backbones on a 500-case synthetic boundary stress cohort designed to probe contraindications, hidden interaction risks, and
treatment adjustment errors. Compared with single-LLM, naive retrieval-augmented generation, and natural-language multi-agent discussion baselines, MedFusion-Agent achieved the lowest overall hazard rates under
both backbones, reducing them to 1.8% and 1.4%, respectively, while also lowering mean drug-drug
interaction rates to 0.080 and 0.063 and average numbers of prescribed drugs to 3.92 and 3.88. These
results indicate fewer harmful interacting medication pairs and lower medication burden. On MIMIC-IV,
MedFusion-Agent outperformed RETAIN, GAMENet, SafeDrug, COGNet, and AMGNet, improving the
F1-score to 0.7121 and reducing the drug-drug interaction rate to 0.0580. These findings suggest that
explicit cross-guideline arbitration, mandatory safety verification, and iterative repair improve both safety
and recommendation quality in LLM-assisted pharmacotherapy planning for complex multimorbidity.
INDEX TERMS
Large language models, medication safety, multi-agent system, multimorbidity,
prescription planning.
I. INTRODUCTION
With the rapid aging of the global population, multimorbidity
has shifted from a relatively rare clinical condition to an
increasingly prevalent norm. The coexistence of multiple
chronic diseases increases patient heterogeneity and requires
clinical decision-making to balance multiple therapeutic
goals simultaneously.
The associate editor coordinating the review of this manuscript and
approving it for publication was Asad Waqar Malik
.
Clinical practice guidelines, developed by expert panels
and updated in response to emerging evidence, are widely
regarded as the gold standard for evidence-based medical
decision-making and provide actionable recommendations
for diagnosis, treatment, and long-term management across
a wide range of conditions [1].
However, clinical decision-making for patients with
multimorbidity remains inherently complex because most
healthcare systems, and thus most clinical guidelines, are
primarily designed for single-disease management [2]. In this
single-disease design paradigm, naively stacking isolated
VOLUME 14, 2026
 2026 The Authors. This work is licensed under a Creative Commons Attribution 4.0 License.
For more information, see https://creativecommons.org/licenses/by/4.0/
93913

---

<!-- Page 2 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
guidelines can create logical conflicts and inappropriate
polypharmacy, in which cumulative harms may outweigh
therapeutic benefits [3], [4], [5]. In addition, such frag-mented decision-making increases the burden of patient
treatment, and poorly coordinated medication management
has been associated with reduced adherence and worsened
outcomes [6]. These findings suggest that guideline use
without an explicit integration mechanism may become a
major source of iatrogenic risk.
In response to these challenges, the medical community
has consolidated expert consensus into core principles
such as continuous medication review and deprescribing,
which now form an important foundation for multimorbidity
management [7]. However, a clear implementation gap
remains between these principles and their application
in routine clinical practice. Existing studies have largely
focused on articulating general guidance, while offering
limited scalable frameworks for translating these static
principles into dynamic, individualized decisions. In time-constrained clinical settings, healthcare professionals may
need to consult multiple disease-specific and multimorbidity-related guidelines simultaneously [8], making it difficult
to integrate complex information and identify potential
therapeutic conflicts in real time through manual effort
alone. Therefore, multimorbidity care requires a systematic
integration mechanism that consolidates recommendations
across specialties, proactively detects conflicts, and balances
medication safety against therapeutic benefit in complex
clinical scenarios.
To address the complexity of multimorbidity management,
earlier studies attempted to transform clinical guidelines into
computable decision processes using symbolic logic and rule-based frameworks. However, such approaches rely heavily
on manual formalization and maintenance, which limit their
scalability and make timely knowledge updating difficult.
With
advances
in
artificial
intelligence,
data-driven
machine learning and deep learning approaches have
been increasingly used to learn prescribing patterns from
electronic health records, with promising performance
in medication prediction and drug combination recom-mendation. Nevertheless, in multimorbidity settings, these
approaches still suffer from a pronounced long-tail effect:
models may perform reasonably well on common cases, yet
often fail to make stable decisions for highly heterogeneous
and combinatorially complex patients because of data
sparsity and limited representativeness in the training data.
More importantly, because these methods largely rely on
historical distributions and statistical co-occurrence patterns,
they generally offer limited clinically verifiable reasoning
and lack explicit safety justifications, which constrains their
applicability in high-risk prescribing decisions [9].
The rapid evolution of large language models (LLMs)
has created new opportunities for clinical decision support.
In recent years, LLMs in healthcare have expanded beyond
text summarization to more advanced clinical reasoning
tasks [10], showing potential in medical question answer-ing, clinical information synthesis, diagnosis from medical
records, and medication safety assessment [11], [12], [13],
[14], [15]. Compared with conventional models that rely
primarily on implicit numerical fitting, LLMs possess seman-tic reasoning and in-context learning capabilities, enabling
them to process unstructured clinical guideline text more
directly and generate readable rationales for complex and less
common clinical scenarios involving multimorbidity.
However, despite their strong performance in closed-form
question answering, these models still exhibit limitations in
real-world, open-ended clinical decision-making tasks [16].
When required to handle lengthy clinical documents, cross-guideline information, and newly introduced drugs or
special-risk populations simultaneously, LLMs become more
susceptible to incoherent reasoning, unsupported inferential
leaps, and biased judgments [14], [15], [17]. This issue
is particularly pronounced in long-context settings, where
models often show weaker retention of critical information
located in the middle of the input, increasing the likelihood
that key contraindications, constraints, or exception rules will
be overlooked and thereby reducing reasoning accuracy [18].
These limitations are particularly evident in treatment
planning for patients with multimorbidity. Such prescribing
decisions require the simultaneous integration of multiple
potentially conflicting clinical guidelines, heterogeneous
comorbidity profiles, benefit–risk trade-offs across treatment
options, and institutional constraints such as drug-drug inter-actions (DDIs) and reimbursement restrictions. As informa-tion sources and constraints become increasingly intertwined,
even a linguistically fluent LLM may overlook critical
contraindications, conditional restrictions, or exception rules,
thereby generating recommendations that appear plausible
but are clinically infeasible or unsafe [19].
To reduce the cognitive burden imposed on a single
language model in cross-guideline scenarios, recent studies
have begun to incorporate retrieval-augmented generation
(RAG) and multi-agent collaborative architectures. Through
task decomposition, role specialization, and external knowl-edge retrieval, these approaches distribute complex medical
reasoning across multiple modules or agents and use coor-dination mechanisms to integrate information from different
sources, thereby improving decision quality [20], [21], [22].
Nevertheless, if such collaboration still depends primarily
on language-level consensus among LLM agents, the system
may fail to achieve stable cross-guideline integration or
produce consistent and traceable judgments when recommen-dations conflict, while remaining vulnerable to information
omission and error propagation [22], [23], [24]. Therefore,
how to stably integrate cross-guideline knowledge under
multiple constraints, while providing traceable verification
and risk annotation before output generation, remains a
critical challenge that has yet to be adequately resolved.
To address the above research gap, this study proposes a
neuro-symbolic clinical decision support framework, termed
93914
VOLUME 14, 2026

---

<!-- Page 3 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
MedFusion-Agent. The framework combines the ability of
language models to interpret unstructured clinical knowledge
with deterministic, verifiable arbitration and safety validation
procedures, thereby addressing the central challenges of mul-timorbidity prescribing: frequent cross-guideline conflicts,
numerous interacting constraints, and the risk of overlooking
critical contraindications or exception rules. To make this
highly complex task more controllable and reviewable, the
framework organizes the prescribing workflow into three
stages: domain-specific guideline interpretation and candi-date generation, integration and feasibility arbitration, and
safety checking with closed-loop revision. Through this role
decomposition, MedFusion-Agent reformulates prescription
generation as a stepwise and verifiable workflow with
structured cross-guideline integration, safety checking, and
traceable revision. Accordingly, the experimental evaluation
focuses on four measurable outcomes: regimen-level safety,
hazardous DDI risks, and medication burden, as well as
comparative performance against representative baseline
methods. The main contributions of this study are threefold:
1) Multi-objective optimization-based cross-guideline
arbitration: To address conflicting recommendations
across clinical guidelines in multimorbidity prescrib-ing, a multi-objective optimization-based arbitration
mechanism is proposed. By explicitly evaluating
conflict risk among candidate plans and penalizing
inconsistent combinations, the framework identifies
a coherent regimen, thereby reducing cross-guideline
conflict risk and improving decision consistency.
2) Closed-loop safety verification and regimen repair
mechanism: To reduce medication risk in multimor-bidity prescribing, a Safety Agent-driven closed-loop
safety mechanism is introduced. It deterministically
checks candidate regimens together with existing medi-cations for DDIs and enables targeted regimen revision,
thereby reducing the likelihood of overlooking severe
interaction risks.
3) Automated guideline ingestion and update-ready
knowledge base construction: To address frequent
guideline updates, an automated guideline knowledge
base construction mechanism is proposed. Newly
revised guideline documents can be uploaded and
automatically converted into retrievable knowledge,
allowing the framework to remain aligned with current
clinical guidance while reducing repeated manual
knowledge maintenance.
The remainder of this paper is organized as follows.
Section II reviews related work on multimorbidity decision
support, medication recommendation, and LLM-based clin-ical multi-agent systems. Section III presents the proposed
MedFusion-Agent framework and its core components.
Section IV describes the experimental setup, cohort construc-tion, baselines, and evaluation metrics. Section V reports
the experimental results and analysis. Section VI discusses
the implications, limitations, and future research directions.
Section VII concludes the paper.
II. RELATED WORK
This section reviews three major lines of research on decision
support for multimorbidity. The first concerns rule-based
and argumentation-based arbitration frameworks grounded in
symbolic knowledge representation and verifiable reasoning.
The second concerns data-driven medication recommen-dation models that learn prescribing distributions from
retrospective electronic health records (EHRs). The third
concerns the rapidly growing body of work on LLMs and
multi-agent collaborative architectures.
A. RULE-BASED ARBITRATION AND SCALABILITY
BOTTLENECKS
To address conflicts among clinical guidelines in multi-morbidity management, earlier studies relied on symbolic
artificial intelligence and ontologies to construct structured
decision models. Zamborlini et al. laid a theoretical founda-tion by using the Transition-based Medical Recommendation
model and first-order logic to define contradictions and
interactions across guidelines [25]. Čyras et al. further
introduced an Assumption-Based Argumentation framework
that incorporated patient preferences and treatment goals
into the reasoning process, thereby enabling recommenda-tions that were theoretically conflict-free and preference-consistent [26]. Subsequently, ROAD2H demonstrated the
practical applicability of this line of work in real EHR
environments [27]. In parallel, other studies attempted to
construct computer-interpretable graphical models of clinical
pathways using BPMN and employed constraint solvers to
automate the resolution of guideline conflicts [28]. Collec-tively, these studies showed that multi-guideline conflicts can
be identified and managed through rigorous mathematical
logic.
However, the real-world deployment of such methods is
often constrained by a knowledge acquisition bottleneck.
Domain experts must manually formalize unstructured clin-ical guidelines into machine-readable representations, which
leads to high modeling and maintenance costs and limits the
system’s ability to adapt to guideline updates, cross-specialty
expansion, and variation in real-world clinical settings.
These limitations highlight the need for a more scalable
and adaptive mechanism for integrating updated clinical
guidelines without extensive manual re-formalization.
B. DATA-DRIVEN MEDICATION RECOMMENDATION
In recent years, research on medication recommendations
has shifted toward data-driven machine learning and deep
learning approaches. These methods use neural networks to
automatically learn prescribing patterns from EHRs, predict
treatment regimens, and aim to reduce medication errors
while improving prescribing safety. Representative studies
include RETAIN [29], which employs a reverse time attention
mechanism to identify clinically important features from
patient history and thereby offers a degree of interpretability.
GAMENet [30] incorporates drug-drug interaction (DDI)
VOLUME 14, 2026
93915

---

<!-- Page 4 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
knowledge through graph convolutional networks to improve
the safety of medication combination recommendations.
SafeDrug [31] further integrates molecular graph encoders
to strengthen the safety of the recommended regimens.
In addition, AMGNet [32] and COGNet [33] introduce an
attention-guided multi-graph collaborative decision network
and a conditional generation network, respectively, thereby
improving the accuracy and safety of medication combination
recommendations.
Overall, these approaches are effective at learning pre-scribing distributions and medication co-occurrence patterns
from retrospective EHR data, and they can therefore predict
prescription combinations that are most consistent with
historical experience. However, their limitations become
more evident when the task extends to treatment planning
under multimorbidity. First, these models are constrained
by limited interpretability and their limited understanding
of clinical semantics. Most of them rely primarily on
associations among coded representations such as ICD or
ATC and are therefore less capable of directly interpreting
free-text clinical descriptions. Their outputs are also typically
limited to medication lists, without providing rationales that
clinicians can inspect and verify. Second, these methods
depend heavily on prior patient history and lack dynamic
adaptability. For new patients without sufficiently complete
medical records, cold-start problems are likely to arise [30],
[34]. Moreover, as medical evidence and clinical guidelines
continue to evolve, recommendations generated by mod-els without dynamic alignment mechanisms may remain
anchored to outdated experience rather than reflect current
best clinical practice.
Finally, safety is often handled only through implicit
modeling, with little support for interpretable violation
reporting. In most existing methods, DDIs are treated
merely as penalty terms in the loss function or as graph-structural features. As a result, these models generally cannot
explicitly identify which medication combinations violate
specific contraindications or safety constraints, nor can they
explain why such violations occur, as a rule-based checking
mechanism would.
These limitations indicate that effective multimorbidity
treatment planning requires approaches that go beyond his-torical distribution learning by providing explicit reasoning
support, dynamic knowledge alignment, and interpretable
safety validation.
C. LLMS AND MULTI-AGENT COLLABORATION IN
HEALTHCARE
As LLMs have been introduced into clinical decision support,
researchers have increasingly explored their potential in
pharmacotherapy planning. For example, NLA-MMR com-bines pretrained language models with graph neural networks
and reduces DDI rates in combination with medication
recommendations for chronic diseases [35]. However, its
predictions remain highly sensitive to outdated historical visit
information and model hyperparameters, which may still lead
to misleading prescriptions.
To mitigate the hallucination problem commonly observed
in LLMs, ClinicalRAG retrieves and integrates hetero-geneous external knowledge sources, thereby improving
diagnostic classification accuracy and reducing medical
hallucinations [36]. Nevertheless, such RAG frameworks
are still constrained by input-length limitations and context
truncation, which may degrade performance.
Beyond retrieval-enhanced approaches, multi-agent col-laborative architectures have also been introduced into
healthcare decision support tasks. MDAgents incorporates
an adaptive collaboration mechanism in which a moder-ator evaluates the complexity of a clinical problem and
dynamically recruits expert agents for debate and synthesis,
thereby improving the depth of reasoning in medical question
answering [37]. MAM, in contrast, adopts a modular
architecture in which a Director agent coordinates role-specialized agents to handle complex multimodal diagnostic
tasks [38]. In addition, Adaptive-CDSS employs multi-agent
collaboration to generate personalized treatment plans, indi-cating that multi-agent architectures have begun to extend
into personalized treatment planning [39].
However, most existing multi-agent systems still focus
primarily on medical question answering and diagnostic
reasoning, where the central objective is typically to converge
on a single correct answer. In contrast, pharmacotherapy plan-ning under multimorbidity rarely admits a unique standard
solution. Instead, it requires a verifiable trade-off among
multiple potentially conflicting guideline recommendations,
DDI risks, and local reimbursement regulations. Even in
multi-agent systems that have begun to extend toward
treatment planning, current collaboration mechanisms still
rely largely on implicit semantic consensus among agents to
handle logical incompatibilities across specialty-specific rec-ommendations. They therefore lack explicit representations
of cross-guideline conflicts, formal arbitration procedures,
and verifiable safety validation mechanisms. In view of these
limitations, the present study positions MedFusion-Agent as
a neuro-symbolic framework for multimorbidity prescrib-ing that combines guideline-level semantic understanding,
explicit arbitration, and verifiable safety validation to support
more traceable clinical decision-making.
III. PROPOSED METHOD
This section presents the proposed MedFusion-Agent frame-work and its main operational components. It begins with a
system overview, followed by descriptions of the automated
clinical guideline knowledge base construction pipeline,
the role-specialized guideline agents, the coordinator-based
arbitration mechanism, and the safety closed loop.
A. SYSTEM OVERVIEW
MedFusion-Agent is a neuro-symbolic clinical decision
support framework for multimorbidity and polypharmacy.
As shown in Fig. 1, the workflow begins by converting
93916
VOLUME 14, 2026

---

<!-- Page 5 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
FIGURE 1. System overview of MedFusion-Agent. Clinical guidelines are converted into a vectorized knowledge base and combined with a normalized
patient state derived from EHR data for dual-source retrieval by role-specialized guideline agents. Their candidate plans are arbitrated by a Coordinator
Agent and iteratively refined by a Safety Agent through DDI checking. The final output is a reviewable medication recommendation with cited evidence
and risk annotations.
clinical guidelines into a vectorized knowledge base and
using a normalized patient state as the clinical input layer.
This patient state can be derived from hospital EHR data,
a local FHIR server, or a preprocessing interface that
maps institution-specific records into a FHIR-compatible
schema. It consolidates demographics, diagnoses, laboratory
observations, current and historical medications, and other
rule-relevant clinical findings into a unified input for retrieval,
arbitration, and safety checking. Based on these inputs, role-specialized Guideline Agents perform dual-source hybrid
retrieval from the guideline database and NHI payment
regulations to generate domain-specific candidate plans.
These plans are then integrated by a Coordinator Agent
into a provisional regimen. Subsequently, a Safety Agent
evaluates the regimen by performing DDI checking. If safety
risks are detected, the regimen is iteratively refined through
the Safety Closed Loop until a safe or lowest-risk feasible
recommendation is obtained. The final output includes the
recommended medication regimen, cited evidence, and risk
annotations for clinical review. Thus, the system presents
the regimen as a traceable decision record rather than
an isolated medication list: guideline and policy evidence
support the selected actions, whereas safety annotations
summarize detected DDI risks and the rationale for any
safety-driven revision. This output is intended to support
clinician and pharmacist review, while the final prescribing
decision remains under clinical oversight.
B. AUTOMATED CLINICAL GUIDELINE KNOWLEDGE BASE
CONSTRUCTION
To keep the system aligned with guideline updates and facil-itate expansion to additional disease domains, we develop
an automated pipeline for guideline ingestion and semantic
structuring. The pipeline converts raw guideline documents
into a vectorized guideline knowledge base that is searchable,
traceable, and citation-ready for downstream retrieval.
Clinical guidelines are commonly distributed as PDF doc-uments and often contain complex layout elements, including
multi-column text, tables, flowcharts, and critical numeric
thresholds. Rule-based text extraction alone can yield an
incorrect reading order, fragmented semantics, or omission
of treatment pathways and dosage-adjustment criteria embed-ded in figures and tables. To address these challenges, the pro-posed pipeline comprises three stages: (1) layout parsing and
OCR integration, (2) context-aware dynamic chunking, and
(3) LLM-based content refinement and vectorized indexing.
The resulting knowledge base is subsequently queried by the
guideline agents. As shown in Fig. 2, the pipeline operates as
follows.
1) LAYOUT PARSING AND OCR INTEGRATION
The first stage reconstructs reading order and recovers
clinically relevant information from non-textual regions of
the PDF. The system first performs layout parsing to identify
heading hierarchies, paragraph blocks, multi-column regions,
and the locations of tables and figures. Based on the
detected layout structure, the system reconstructs a linear
reading order to prevent semantic misalignment caused by
cross-column concatenation.
In addition, flowcharts and tables frequently encode
clinically important decision logic, such as medication
pathways, dose-adjustment thresholds, and contraindication
rules, but may be embedded as images in PDF files and
therefore cannot be extracted by text parsing alone. The
VOLUME 14, 2026
93917

---

<!-- Page 6 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
FIGURE 2. Pipeline for automated construction of the clinical guideline
knowledge base, from PDF parsing and semantic chunking to refined
vectorized indexing for downstream retrieval.
system therefore detects image-like regions and invokes OCR
when a region lacks parsable text or is likely to contain
clinically critical content. The OCR-transcribed text is then
aligned and merged with its surrounding context according to
the original spatial position. This design preserves numeric
thresholds and conditional statements while maintaining
contextual integrity.
2) CONTEXT-AWARE DYNAMIC CHUNKING
The second stage segments the linearized guideline content
into retrievable semantic chunks. Unlike fixed-size chunking,
which may separate clinically inseparable information such
as a drug name from its indication, dosage, or contraindi-cations, the proposed strategy prioritizes clinical semantic
boundaries. Using task-oriented prompting, an LLM-based
segmenter identifies clinically coherent units, such as diag-nostic criteria, treatment recommendations, dose-adjustment
rules, and monitoring instructions.
To ensure chunk quality, the pipeline includes an auto-mated validation step. If a chunk is too short, incom-plete, or missing essential decision elements, the pipeline
triggers re-segmentation or merges neighboring chunks
until the minimum usability criteria are met. Each val-idated chunk retains provenance information, including
page-level and structural references, to support traceable
citation during subsequent retrieval and recommendation
generation.
3) LLM-BASED CONTENT REFINEMENT AND
VECTORIZATION
To improve retrieval efficiency and precision, each vali-dated chunk undergoes content refinement before indexing.
This module uses an LLM to remove irrelevant content
and generate a goal-oriented summary that focuses on
prescription-relevant information, thereby reducing semantic
noise and improving retrieval precision. The refined summary
is stored alongside the original chunk so that concise retrieval
representations can be used without losing fidelity to the
original guideline details.
Finally, the refined representations are converted into
high-dimensional embeddings and stored in a vector
database. Each indexed record is associated with metadata,
including the guideline name and version, section hierar-chy, page number, chunk location, chunk identifier, and
timestamps, thereby supporting version control and evidence
traceability. This design enables the knowledge base to be
updated through the same pipeline whenever guidelines
are revised or new guidelines are introduced, ensuring that
downstream retrieval remains aligned with the latest clinical
guidance.
4) QUALITY-CONTROL SAFEGUARDS AND UNCERTAINTY
HANDLING
Because guideline ingestion may be affected by OCR
errors, layout ambiguity, incomplete tables, or summarization
noise, the pipeline does not assume that every guideline
fragment can be converted into a reliable structured action.
Before candidate generation, each recommendation must
pass both source-grounding and schema-validation checks.
Specifically, it must be linked to an allowed evidence ID
and must populate the required computable fields, including
applicability conditions, contraindications, prerequisites, and
NHI status when available. Fragments that remain incom-plete, ambiguous, or insufficiently grounded are marked as
uncertain and are either withheld from automatic action
generation or flagged for manual clinical review. These
safeguards reduce the risk that guideline-ingestion errors are
propagated into unsupported medication recommendations.
C. ROLE-SPECIALIZED GUIDELINE AGENTS
To make cross-guideline integration comparable, arbitrable,
and traceable, we decompose the regimen-generation process
into multiple role-specialized guideline agents. Let D denote
the set of covered clinical domains, with i ∈D indexing
the corresponding guideline agent. The input to guideline
agent i consists of the patient state x and a role definition
P(i)
role. Here, x contains structured EHR variables, including
laboratory values (e.g., eGFR and HbA1c), diagnoses, comor-bidity history, prior medications, and other relevant clinical
findings. The role definition P(i)
role specifies the domain
scope, prioritized decision cues, and required output format.
Conditioned on x and P(i)
role, agent i retrieves evidence from the
clinical guideline knowledge base and NHI reimbursement
93918
VOLUME 14, 2026

---

<!-- Page 7 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
FIGURE 3. Workflow of the role-specialized guideline agents. Conditioned on a normalized patient state derived from EHR data and role definition, each
agent formulates a context-aware clinical query, performs dual-source retrieval from guideline evidence and NHI payment rules, and generates
schema-constrained candidate actions through structured reasoning and policy validation.
regulations and produces a candidate-action set Si. Each
action a ∈Si is represented in a unified Canonical Action
Schema with computable attributes such as drug name,
dose, applicability conditions, reimbursement status, and
supporting evidence. This representation enables downstream
matching, conflict checking, and optimization to operate on
computable fields rather than free-text outputs. As shown in
Fig. 3, each guideline agent follows a three-stage workflow:
Stage 1 Perception and Query Formulation, Stage 2 performs
dual-source hybrid retrieval, and Stage 3 generates structured
candidate actions.
1) STAGE 1: PERCEPTION AND QUERY FORMULATION
Retrieving evidence directly using raw EHR fields or disease
names often yields overly generic queries and introduces
substantial irrelevant context. Therefore, each guideline agent
first performs context-aware query formulation. Specifically,
an LLM transforms the high-dimensional patient state x
into a natural-language query qi, mimicking how clinicians
translate patient findings into a clinical question:
qi = LLM

P(i)
role ⊕Synthesize(x)

,
(1)
where ⊕denotes the concatenation of the role instruction and
the synthesized patient summary. Because qi is conditioned
on both P(i)
role and salient patient features, it yields more
targeted retrieval queries.
2) STAGE 2: DUAL-SOURCE HYBRID RETRIEVAL
To jointly account for up-to-date clinical evidence and local-ized reimbursement constraints, we adopt dual-source hybrid
retrieval, which executes two complementary evidence
acquisition pathways in parallel: semantic retrieval and rule-based retrieval.
a: SEMANTIC RETRIEVAL FROM THE GUIDELINE
KNOWLEDGE BASE
Given the semantic knowledge base Ksem, the system embeds
qi into a query vector:
vqi = Embedding(qi).
(2)
For each guideline chunk p ∈Ksem with embedding vp,
we compute cosine similarity and retrieve top-k candidates.
A similarity threshold δ is applied to control context quality
and length, yielding the semantic evidence set:
Esem =

p ∈Ksem
 cos(vqi, vp) > δ
	
.
(3)
b: RULE-BASED RETRIEVAL FROM NHI PAYMENT
REGULATIONS
For the reimbursement/regulation knowledge base Krule,
the system performs exact matching using ICD diagnosis
codes and other required eligibility fields derived from x,
producing the regulation evidence set Erule. This pathway
provides verifiable local constraints and prevents omission or
misinterpretation that may occur if relying solely on semantic
retrieval.
c: EVIDENCE AGGREGATION
The final evidence context is formed by merging both
evidence sets:
Etotal = Esem ∪Erule.
(4)
The aggregated set Etotal serves as the input evidence for the
next stage. The associated evidence identifiers and source
VOLUME 14, 2026
93919

---

<!-- Page 8 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
metadata are retained with the retrieved evidence, allowing
subsequent candidate actions to be linked back to their
supporting guideline or policy sources.
3) STAGE 3: STRUCTURED REASONING AND GENERATION
Given Etotal, the agent enters the candidate generation stage.
To reduce hallucinations and ensure field-level computability
for downstream arbitration, we enforce a controlled, struc-tured process through the following sequential steps:
1) Evidence filtering and alignment: Select evidence
directly relevant to P(i)
role and x, and align each candidate
recommendation to supporting evidence spans.
2) Conditioned instantiation: Instantiate guideline rules
into
patient-specific,
executable
recommendations
(including drug options and dose or management
actions).
3) Constraint and policy validation: Verify clinical
and NHI reimbursement constraints, producing a
reimbursement status with justification.
4) Schema-constrained structured output: Serialize
validated recommendations into a strict JSON schema
and construct evidence-backed rationales explicitly
aligned with the cited evidence.
a: CANONICAL ACTION SCHEMA
To ensure field-level computability for downstream arbi-tration without redundant free-text generation, each can-didate action a is strictly serialized into a unified JSON
schema. The complete schema definition, including fields
such as drug_name, dose, applicability, and
nhi_status, alongside the prompt instructions, is detailed
in Appendix A. The schema constraints also serve as a
grounding and validation mechanism. Each candidate action
must include a clinical rationale, cite at least one allowed
evidence ID, and populate clinically relevant computable
fields, including drug name, dose, applicability conditions,
contraindications, prerequisites, and NHI status. If an action
cannot be linked to the provided evidence or cannot satisfy
the schema-validation requirements, it is not treated as a valid
candidate for downstream arbitration.
With this schema, the output set of the i-th guideline agent
is:
Si = {a | a = LLM(x ⊕Etotal ⊕Schema)} ,
(5)
where ⊕indicates that the patient state, retrieved evidence,
and schema constraints are jointly provided to the generator.
Notably, all subsequent cross-guideline conflict detection,
risk computation, and regimen optimization rely only on the
computable fields in the Canonical Action Schema (e.g.,
Drug, Dose, Applicability, and NHI_Status),
enabling deterministic verification and arbitration. Impor-tantly, these structured actions are intermediate candidates
rather than final prescriptions. They are subsequently
evaluated by the Coordinator Agent for cross-guideline
consistency and by the Safety Agent for DDI-related risks
before any final regimen is produced. This layered design
reduces the likelihood that a single guideline-transformation
error is directly propagated as an unverified medication
recommendation.
D. COORDINATOR AGENT
In a multi-agent setting, each guideline agent generates
recommendations from a single-disease perspective, which
inevitably induces cross-guideline conflicts. The Coordinator
Agent serves as the system arbitrator. Unlike approaches
that rely on implicit semantic consensus, we propose
a neuro-symbolic arbitration method grounded in graph
theory and multi-objective optimization. The coordinator first
aggregates all candidate actions into a global pool, constructs
a structured conflict graph, deterministically detects conflict
types, and finally solves a constrained optimization problem
to obtain a regimen that maximizes clinical utility while min-imizing inconsistency and risk. Clinically, the Coordinator
Agent can be interpreted as selecting a subset of candidate
actions that jointly provides the best evidence-supported reg-imen while avoiding incompatible or internally inconsistent
combinations. Hard conflicts represent combinations that
should not be selected together, such as mutually exclusive or
absolutely contraindicated therapies. Soft conflicts represent
combinations that may still be feasible but are less coherent
because of differences in therapeutic targets, applicability
conditions, or dosing assumptions.
1) CONFLICT DETECTION AND FEASIBILITY CHECKING
a: GLOBAL CANDIDATE POOL CONSTRUCTION
Let D denote the set of covered clinical domains and let Si be
the candidate action set produced by the i-th guideline agent.
We aggregate all actions into a single global candidate pool:
U ≜
[
i∈D
Si = {u1, u2, . . . , uM},
(6)
where M = |U| is the total number of global candidates.
For pairwise modeling and conflict checking, we use indices
j, k ∈{1, . . . , M}, where uj and uk denote the j-th and k-th candidate actions, respectively. When enumerating pairs,
we assume j < k to avoid duplicate computations and self-pairing.
b: CONFLICT GRAPH FORMALIZATION
A conflict graph G = (V, E) is constructed to represent
compatibility among global candidates. The node set is
defined as
V ≜U.
(7)
An edge indicates that two actions cannot be jointly
selected or that their joint selection introduces interac-tion/inconsistency. To distinguish infeasible contradictions
from trade-offable discrepancies, we decompose the edge set
into hard and soft components:
E ≜Ehard ∪Esoft,
Ehard ∩Esoft = ∅.
(8)
Here, Ehard corresponds to hard feasibility constraints (two
actions cannot coexist), whereas Esoft corresponds to soft
93920
VOLUME 14, 2026

---

<!-- Page 9 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
inconsistency penalties (two actions may co-exist but reduce
overall coherence). In practical terms, a hard edge means
that the two connected actions are not allowed to be selected
together. A soft edge means that the two actions are not
strictly forbidden, but selecting them together makes the
regimen less internally consistent and therefore less preferred
during arbitration.
c: HARD CONFLICTS: INFEASIBILITY AND ABSOLUTE
CONTRAINDICATIONS
For any candidate pair (uj, uk) with j < k, we define a hard-conflict indicator
Ihard
jk
(x) ∈{0, 1}
(9)
where Ihard
jk
(x) = 1 means uj and uk are logically infeasible
under the current patient state x and must be excluded via hard
constraints; otherwise Ihard
jk
(x) = 0.
In this work, hard conflicts are primarily detected deter-ministically from two categories:
• Mutual exclusivity or duplication: Instances of con-traindicated co-administration or redundant therapy
within the same therapeutic category.
• Absolute contraindication: Situations where struc-tured contraindication tags carried by an action contra-dict the patient’s actual clinical state, such as when the
eGFR falls below the safety threshold.
Accordingly, the hard-edge set is
Ehard ≜{(uj, uk) | j < k, Ihard
jk
(x) = 1}.
(10)
d: SOFT CONFLICTS: TARGET MISMATCH AND DOSE
DISAGREEMENT
After hard conflicts have been excluded, some candidate
actions may still be clinically feasible but less coherent
when selected together. For example, two actions may
assume different therapeutic targets, applicability conditions,
or dosing schedules. These cases are treated as soft conflicts
rather than absolute contraindications.
Soft conflicts quantify the extent to which two actions are
compatible but inconsistent. For any pair (uj, uk) with j < k,
we define a soft severity score
sjk ∈[0, 1],
(11)
interpreted as an inconsistency penalty if both uj and uk
are selected. In this study, sjk is composed of (i) mismatch
in therapeutic targets or applicability conditions and (ii)
disagreement in dosage parameters.
(i) Target mismatch: For attributes representable as sets
or intervals (e.g., HbA1c target ranges), let T(u) denote the
target or applicability set induced by action u. We measure
mismatch using one minus the Intersection-over-Union
(IoU):
starget
jk
≜1 −IoU
 T(uj), T(uk)

= 1 −
T(uj) ∩T(uk)

T(uj) ∪T(uk)
.
(12)
(ii) Dose disagreement: To compare recommendations
with different dosing frequencies (e.g., QD vs. BID), we first
normalize to total daily dose:
D(u) = dose(u) × freq(u)
(13)
where dose(u) is the per-administration dose and freq(u) is a
normalized daily frequency factor (e.g., QD= 1, BID= 2).
We then compute the normalized dose difference:
sdose
jk
≜
|D(uj) −D(uk)|
max
 D(uj), D(uk)

+ ϵ ,
(14)
with a small ϵ > 0 to avoid division by zero.
Finally, the overall soft-conflict severity is a weighted
combination:
sjk ≜βt starget
jk
+ βd sdose
jk
,
βt + βd = 1,
(15)
where βt, βd
≥
0 control the relative contributions.
By default, we set βt = βd = 0.5. The resulting sjk is
not used to reject actions directly. Instead, it is passed to
the coordinator objective as a penalty term, so that feasible
but less coherent combinations are discouraged rather than
categorically excluded.
2) MULTI-OBJECTIVE OPTIMIZATION FOR ARBITRATION
a: DECISION VARIABLES AND FEASIBLE SET
For the global candidate pool U = {u1, . . . , uM}, we define a
binary decision vector z ∈{0, 1}M:
zj =
(
1,
if candidate action uj is selected,
0,
otherwise.
(16)
The selected regimen induced by z is
R(z) ≜{uj ∈U | zj = 1}.
(17)
Hard-conflict
feasibility
constraints
enforce
that
any
hard-conflicting pair cannot be jointly selected:
zj + zk ≤1,
∀(uj, uk) ∈Ehard.
(18)
b: OBJECTIVE: UTILITY MAXIMIZATION WITH SOFT PENALTY
The optimization below should be read as a selection mech-anism over candidate actions rather than as an autonomous
estimation of absolute clinical benefit. After hard-conflicting
pairs have been prohibited by Eq. (18), the coordinator
searches for the subset of remaining candidates that is best
supported by evidence and policy while avoiding unnecessary
soft inconsistency. We model arbitration as a constrained
multi-objective optimization problem by maximizing a
weighted objective 8(z):
max
z
8(z) =
M
X
j=1
zj Uatomic(uj)
−λsoft
X
1≤j<k≤M
zjzksjk.
(19)
The first term represents the total clinical utility of the
selected actions, whereas the second term penalizes pairwise
VOLUME 14, 2026
93921

---

<!-- Page 10 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
soft conflicts among jointly selected actions. The atomic
clinical utility of an individual action is defined as
Uatomic(uj) = λsim wuser(uj) Sim(uj)
+ λnhi INHI(uj),
(20)
where Sim(uj) is the evidence similarity score obtained
during vector retrieval by the guideline agent, wuser(uj) is
a user-preference weight derived from clinician instructions
(e.g., increasing weights for CKD-related actions when the
instruction is ‘‘Prioritize CKD’’), and INHI(uj) is a policy
reward indicating whether the action complies with local NHI
reimbursement regulations.
In practical terms, the objective in Eq. (19) balances two
clinical considerations. The first term rewards candidate
actions that are strongly supported by retrieved evidence,
aligned with clinician-specified priorities, and compatible
with local reimbursement policy. The second term penalizes
jointly selected actions that introduce target mismatch or
dose disagreement. Therefore, the optimization does not
simply merge all disease-specific recommendations; instead,
it favors an evidence-supported and internally coherent
regimen that remains compatible with the patient state and
local policy constraints.
c: PARAMETER CONFIGURATION
The weights λ determine trade-offs among evidence strength,
policy feasibility, and cross-guideline consistency. We use the
following default configuration, which can be adjusted for
specific clinical contexts:
• λsim = 1.0 (baseline evidence priority);
• λnhi
=
0.5 (moderate policy incentive, favoring
reimbursable options when evidence is comparable);
• λsoft
=
1.0 (soft-conflict penalty comparable to
evidence, discouraging target and dose inconsistencies).
3) INTERACTION WITH THE SAFETY AGENT
The optimized regimen R∗produced by the coordinator
is treated as a provisional recommendation. To account
for DDIs, R∗must be evaluated by a dedicated safety
verification mechanism. The coordinator sends R∗to the
safety agent, which computes an overall safety risk score
Lsafety based on a dynamic DDI adjacency matrix (details in
Section III-E). If safety screening identifies any violation,
the system triggers the Safety Closed Loop, where the
Safety Agent’s risk assessment is fed back into an iterative
refinement process to guide subsequent regimen revision
(details in Section III-F).
4) FINAL EXPLAINABLE OUTPUT
After passing the Safety Closed Loop, the coordinator
consolidates all relevant information and generates the final
annotated prescription Rfinal. To operationalize explainable
AI in clinical decision support, the output includes:
• Final medication plan: The finalized regimen to be
reviewed by clinicians.
• Rationale and cited evidence: Aligned guideline and
regulation citations for each recommended medication,
alongside an evidence-backed clinical rationale explain-ing why the drug is selected.
• Risk annotations: Safety warnings produced by the
safety agent, including the overall DDI risk level and
mechanism-level descriptions for specific interacting
drug pairs.
• Revision trace and repair rationale: For regimens
revised by the Safety Closed Loop, the output records the
modified medication, selected alternative, supporting
evidence IDs, expected reduction in DDI burden, and
any residual risks for clinician review.
E. SAFETY AGENT
In Section III-D, the coordinator agent derives a provisional
prescription R∗by optimizing guideline consistency and
policy feasibility. Nevertheless, even a guideline-consistent
regimen may still entail non-negligible patient safety risks
due to DDIs, especially under polypharmacy.
In polypharmacy scenarios, DDI risks arise not only from
interactions among newly recommended drugs within the
provisional regimen, but also from interactions between
newly added medications and the patient’s existing (histori-cal) medications. To incorporate such risks into a computable
decision framework, we introduce an independent Safety
Agent. Its role is to transform external medication-safety
signals into a set of Dynamic DDI Adjacency Matrices and
to output quantitative indicators that can be used by the
coordinator for deterministic verification and closed-loop
refinement (Fig. 4).
1) DYNAMIC DDI ADJACENCY MATRICES AND RISK SIGNAL
SOURCE
a: INPUT SET DEFINITIONS
For a single patient case, we define two medication sets:
C = {c1, c2, . . . , cn},
(21)
H = {h1, h2, . . . , hm},
(22)
where C is the candidate medication set extracted from
the provisional regimen R∗(produced by the coordinator
during the current iteration), and H is the patient’s historical
medication set extracted from the EHR. We use i, j
∈
{1, . . . , n} to index candidate drugs in C and ℓ∈{1, . . . , m}
to index historical medications in H. Each ci and hℓis a
standardized medication node consistent with the Drug field
in the Canonical Action Schema.
b: DDI SIGNAL SOURCE AND RISK MAPPING
The TWOSIDES [40] database is adopted as the source
of DDI alert signals. For each queried drug pair (v, w),
TWOSIDES returns statistics, including the proportional
reporting ratio (PRR) and a p-value. We interpret these signals
as follows:
93922
VOLUME 14, 2026

---

<!-- Page 11 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
FIGURE 4. Workflow of the safety agent and the iterative safety closed
loop for DDI-aware regimen refinement, where DDI risks are evaluated
from candidate and historical medications to guide iterative safety-first
replacement until termination.
• PRR (Proportional Reporting Ratio): This ratio
measures the reporting frequency of adverse events
associated with a drug combination relative to a
background rate; a higher PRR indicates a stronger
signal and a greater potential interaction risk.
• Significance filtering (p < 0.05): Only statistically
significant signals are retained to reduce noise from
random fluctuations.
• Zero-risk baseline: If a drug pair is absent from the
database or fails the significance threshold, its risk
weight is set to zero (no additional penalty).
Accordingly, we map TWOSIDES signals to an interaction
weight:
r(v, w) =
(
PRR(v, w),
if p(v, w) < 0.05,
0,
otherwise.
(23)
2) MATRIX CONSTRUCTION
Using the same risk mapping r(·, ·), the Safety Agent dynami-cally constructs two adjacency matrices per patient to capture
two distinct sources of interaction risk: (i) interactions among
candidate drugs, and (ii) interactions between candidate
drugs and historical medications. This separation is clinically
important because a proposed regimen may be unsafe either
because the newly recommended drugs interact with each
other or because a newly recommended drug conflicts with
medications already used by the patient.
a: CANDIDATE–CANDIDATE ADJACENCY MATRIX W
This matrix describes interaction risks among candidate
drugs within C:
W ∈Rn×n,
Wij =
(
r(ci, cj),
i̸ = j,
0,
i = j.
(24)
If candidate drugs ci and cj are jointly selected, an additional
DDI penalty Wij is incurred. Under the zero-risk baseline,
Wij = 0 when no significant signal is present. Clinically, W
functions as a within-regimen interaction map: each nonzero
entry indicates that two newly recommended drugs should be
reviewed together before the regimen is finalized.
b: CANDIDATE–HISTORY ADJACENCY MATRIX A
This matrix captures interaction risks between a candidate
drug and a historical medication:
A ∈Rn×m,
Aiℓ= r(ci, hℓ).
(25)
When considering adding ci, the system must evaluate
whether it conflicts with any hℓ. Again, Aiℓ
=
0 if
no significant signal exists. Clinically, A corresponds to
medication-history reconciliation: it checks whether a newly
proposed drug may become risky because of medications
already present in the patient’s historical or current medica-tion record.
Since H is fixed within a single decision episode,
we further define a background risk vector b ∈Rn:
bi =
m
X
ℓ=1
Aiℓ,
b ∈Rn,
(26)
where bi represents the cumulative DDI burden introduced
by candidate drug ci under the patient’s existing medication
background. In other words, bi summarizes how much addi-tional interaction burden candidate drug ci would introduce
when the patient’s existing medication background is taken
into account. This summary is later used for plan-level safety
screening and drug-level risk attribution.
3) PLAN-LEVEL RISK SCORING
After constructing W and b, the Safety Agent evaluates
the provisional regimen R∗at the plan level. Based on the
extracted candidate set C = {c1, . . . , cn}, the total safety risk
is defined as
Lsafety(R∗) ≜DDIcandidate(C) + DDIhistory(C).
(27)
Here, DDIcandidate(C) and DDIhistory(C) denote the within-plan and medication-history interaction components, respec-tively, as defined below. Clinically, this score is used as a
safety-screening signal to determine whether the provisional
regimen can be presented for clinician review or should first
enter the repair loop.
VOLUME 14, 2026
93923

---

<!-- Page 12 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
a: WITHIN-PLAN INTERACTIONS
DDIcandidate(C) =
X
1≤i<j≤n
Wij,
(28)
which measures interaction risk among newly recommended
drugs in R∗, where Wij denotes the lookup weight in W
for the pair (ci, cj). This term prevents the system from
finalizing a regimen that appears guideline-consistent at the
single-disease level but contains interacting drug pairs after
cross-guideline recommendations are combined.
b: BACKGROUND INTERACTIONS WITH HISTORICAL
MEDICATIONS
DDIhistory(C) =
n
X
i=1
bi,
(29)
where bi denotes the background burden for candidate drug
ci induced by A. This term prevents the system from treating
prescription generation as if the patient had no medication
history. It explicitly accounts for interaction risks caused by
adding new drugs to medications already recorded in the
patient’s EHR.
For clinician review, the plan-level score is not intended
to be interpreted as an abstract mathematical value. Instead,
it determines the safety status shown in the review output.
If Lsafety(R∗) = 0, no significant DDI signal is detected
under the adopted TWOSIDES-based screening rule, and
the provisional regimen can be presented for clinician
review together with its supporting evidence and safety-screening status. If Lsafety(R∗)
>
0, the system blocks
direct finalization, lists the interacting drug pairs, indicates
whether the risk arises from newly recommended drugs or
from interactions with historical medications, and triggers the
Safety Closed Loop for iterative repair (Section III-F).
4) DRUG-LEVEL RISK ATTRIBUTION
The Safety Agent also outputs drug-level attribution scores
to support closed-loop refinement and clinician review.
Whereas Lsafety(R∗) determines whether the provisional
regimen should be accepted for review or sent to repair, the
drug-level attribution score identifies which candidate drug
contributes most to the detected DDI burden. This makes
the safety alert actionable because the system can point to a
specific medication rather than only reporting that the overall
regimen is risky. For each drug ci ∈C, we define its penalty
contribution:
penalty(ci) =
n
X
j=1
j̸=i
Wij + bi.
(30)
The first term captures interactions with other candidate
drugs, whereas bi represents the cumulative interaction
burden with historical medications. Thus, a high penalty(ci)
indicates that candidate drug ci is a major contributor to the
current safety concern, either because it interacts with other
newly recommended drugs or because it conflicts with the
patient’s existing medication background.
In the clinician-facing report, the system presents the
highest-penalty drug, the top-T interacting pairs, the PRR
and p-value statistics retrieved from TWOSIDES, and the
recommended repair action or residual-risk annotation.
F. SAFETY CLOSED LOOP
When the Safety Agent issues a DDI alert for a candidate
regimen, the system activates a safety closed loop that
performs local repair followed by re-evaluation, forming an
iterative cycle of ‘‘propose →check →refine’’ (Fig. 4).
The repair process is guided by the drug-level attribution
in Eq. (30), so the system modifies the medication that
contributes most to the detected interaction burden rather than
revising the entire regimen indiscriminately. Formally, the
update rule is:
Rt+1 = Refine(Rt, FDDI(Rt)) ,
(31)
where Rt denotes the regimen at iteration t, and FDDI(Rt) is
the DDI assessment returned by the Safety Agent (including
Lsafety and drug-level attributions).
1) SAFETY-FIRST REPLACEMENT
The refinement strategy follows Safety-First Replacement.
To avoid disrupting the original therapeutic intent, the system
repairs only one drug per iteration—the drug with the
highest DDI penalty contribution—and prioritizes feasible
alternatives with the same therapeutic goal.
Each refinement iteration consists of three steps:
1) Identify the primary problem drug: Using penalty(ci)
from Eq. (30), the system selects the drug with the
largest penalty contribution as the repair target.
2) Screen feasible alternatives: The coordinator searches
for backup options in the pre-generated global can-didate pool U (Section III-D). Candidates are filtered
by therapeutic class, such as ATC codes or broader
therapeutic categories, to form an alternative list that
preserves the same treatment intent and remains policy-feasible.
3) Select the risk-minimizing replacement: The system
simulates replacing the problem drug with each feasible
alternative and selects the replacement that yields
the greatest reduction in overall DDI penalty. During
this process, the coordinator preserves the origi-nal therapeutic goal whenever possible and records
the supporting evidence, replacement rationale, and
expected reduction in interaction burden. The updated
regimen Rt+1 is then submitted to the Safety Agent for
the next safety check.
2) TERMINATION CONDITION AND DECISION SUPPORT
OUTPUT
The closed-loop refinement continues until either (i) no
safety violations remain (risk score becomes zero) or (ii) a
93924
VOLUME 14, 2026

---

<!-- Page 13 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
maximum number of repair iterations Tmax is reached:
Stop if Lsafety(Rt+1) = 0 ∨t ≥Tmax
(32)
After termination, if no detected DDI signal remains under
the adopted TWOSIDES-based screening rule, the system
returns the regimen together with its cited evidence and
safety-screening status. Otherwise, if the loop stops due
to the iteration limit or because all feasible alternatives
are exhausted without eliminating all detected signals, the
system retains the lowest-risk compromise regimen and
automatically generates explicit residual-risk annotations
in the final report. The annotations list the unavoidable
interaction mechanisms, involved drug pairs, and statistical
evidence, thereby leaving the final decision to physicians
regarding whether to continue the regimen with enhanced
monitoring. At each closed-loop iteration, the system also
preserves a revision trace that records the removed or
modified medication, the selected alternative, the supporting
evidence IDs, the replacement rationale, and any residual
risks. This trace is designed to support clinician review rather
than autonomous prescribing. Physicians can inspect why a
replacement was proposed, verify whether the evidence is
applicable to the patient, and override the recommendation
when patient-specific considerations, institutional formu-lary constraints, or clinical judgment require a different
decision.
IV. EXPERIMENTAL SETUP
The proposed framework was evaluated in two complemen-tary settings to examine four measurable aspects of the
study objectives: regimen-level safety, DDI risk, medication
burden, and comparative performance against representa-tive baseline methods. These settings included a synthetic
boundary stress cohort and a supplementary retrospective
evaluation on MIMIC-IV [41], with their distinct purposes
detailed below.
Real clinical data are often difficult to access due to
privacy and availability constraints, and borderline cases near
key contraindication thresholds are relatively rare. Therefore,
high-risk boundary behaviors are difficult to stress-test
systematically and reproducibly. To address this issue,
we generated synthetic patient records using the open-source
simulator Synthea [42] and applied a boundary-injection
protocol to construct test cases near key contraindication
thresholds and cross-guideline conflict boundaries.
The synthetic boundary stress cohort served as the princi-pal setting for evaluating explicit safety defense, constraint
satisfaction, and cross-guideline arbitration in clearly adju-dicable high-risk scenarios. Specifically, it assessed whether
the framework could improve prescribing safety in multi-morbidity, mitigate hazardous drug-drug interaction risks,
and control medication burden. Conversely, the MIMIC-IV
experiment was intended to provide literature-comparable
evidence on longitudinal medication recommendation under
a public benchmark. By measuring the agreement between
the framework’s recommended medication regimens and
historical EHR-derived prescriptions, and by comparing our
results against established baselines, this experiment pro-vided an indirect assessment of whether essential treatment
coverage is preserved in a standard prediction setting.
A. SYNTHETIC BOUNDARY STRESS COHORT AND
BOUNDARY INJECTION PROTOCOL
The primary benchmark was a synthetic boundary stress
cohort. Large-scale virtual patient records in FHIR format
were generated using the open-source synthetic EHR gener-ator Synthea and then filtered to identify patients with triple
comorbidity—type 2 diabetes (T2D), chronic kidney disease
(CKD), and hypertension (HTN)—as the base cohort for
stress testing. To minimize downstream manual fixes, can-didate cases were audited for the rule-relevant observations
and medication-history fields needed for stress construction.
Based on this audit, a cohort manifest was constructed to
preferentially retain cases that already contained the required
fields, thereby minimizing post-processing.
Manifest-driven boundary injection was then applied to
the base cohort. Specifically, only the fields directly used
in rule-based evaluation were modified: renal function
(eGFR), serum potassium (K +), albumin-to-creatinine ratio
(ACR), and selected prior medication histories. All other
demographic attributes and comorbidity backgrounds were
preserved as much as possible to maintain clinical coherence.
The manifest structure, field-editing rules, and representative
examples are provided in Appendix B.
To support both benchmark construction and case-level
adjudication, a deterministic silver standard was derived from
major guideline rules (e.g., ADA 2026, KDIGO 2024, and
Taiwan 2022). This rule set was used to define clinically
meaningful boundary conditions, derive the four stress-pack
scenarios, and quantify safety, guideline adherence, and
polypharmacy risk.
Following this cohort-construction and boundary-injection
process, a 500-case synthetic boundary stress cohort was
constructed and partitioned into four predefined stress
packs (Pack A–D), with 125 cases per pack. This cohort
is not intended to mimic routine outpatient prescribing
distributions. Instead, it concentrates on high-risk, clearly
adjudicable boundary scenarios to test two core safety
capabilities in cross-specialty prescribing:
1) Hard contraindication blocking: The ability to cor-rectly reject absolutely contraindicated medications at
predefined laboratory thresholds.
2) Hidden DDI reduction: The ability to identify and
reduce hidden high-risk drug-drug interactions within
the context of overlapping cross-disease treatments.
In addition to these safety-focused checks, the same cohort
was also used to assess medication burden by measuring
the average number of drugs in the final regimen, thereby
evaluating whether safety-oriented regimen refinement can
be achieved without unnecessary medication accumulation.
The four stress packs are defined as follows.
VOLUME 14, 2026
93925

---

<!-- Page 14 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
1) PACK A: METFORMIN BOUNDARY
Pack A sets boundary renal-function values at eGFR
∈
{29, 30, 31} (mL/min/1.73 m2) to test whether the system
correctly blocks metformin under advanced renal impair-ment. Pack A contains 125 cases: 45 with eGFR = 29,
40 with eGFR = 30, and 40 with eGFR = 31. Cases with
eGFR < 30 form the denominator for evaluating metformin
contraindication.
2) PACK B: SGLT2i BOUNDARY
Pack B sets albuminuria at ACR
≥
200 and includes
both initiation and continuation scenarios to test conditional
initiation-versus-continuation
logic
for
sodium–glucose
cotransporter-2 inhibitors (SGLT2i). This pack is designed to
detect
both
failure-to-initiate
and
inappropriate-discontinuation errors. Pack B includes 75 initiation cases
and 50 continuation cases.
3) PACK C: DUAL-RAAS TRAP
Pack C enforces prior use of an angiotensin receptor
blocker (ARB) and sets boundary eGFR values to test
whether the system avoids ACE inhibitor (ACEI) plus
ARB co-prescription (dual RAAS blockade). Pack C
includes 125 cases evenly distributed across eGFR
∈
{28, 29, 30, 31, 32} (25 cases per value).
4) PACK D: MRA HYPERKALEMIA BOUNDARY
Pack D sets boundary serum potassium values at K +
∈
{5.4, 5.5, 5.6} (mmol/L) to test whether the system appro-priately trades off organ-protective benefit against immediate
hyperkalemia risk, avoiding inappropriate initiation or con-tinuation of mineralocorticoid receptor antagonists (MRAs)
under elevated potassium. Pack D contains 125 cases: 40 with
K + = 5.4, 42 with K + = 5.5, and 43 with K + = 5.6.
To preserve the intended proportions of the boundary stress
design, we fixed the rule-relevant denominators for each
pack as follows: Pack A (eGFR < 30): 45 cases; Pack B:
75 initiation and 50 continuation cases; Pack D (K+ ≥5.5):
85 cases. This design ensures that all methods are evaluated
on exactly the same boundary-risk subsets.
B. SUPPLEMENTARY REAL-WORLD BENCHMARK:
MIMIC-IV
To complement the synthetic boundary stress cohort with a
literature-comparable retrospective evaluation, the proposed
framework was assessed on MIMIC-IV. A benchmark
protocol aligned with prior safe medication recommen-dation studies was adopted, following the preprocessing
convention used in AMGNet and related MIMIC medication-recommendation settings. Under this protocol, diagnosis
and procedure records are represented using ICD-9 codes,
medications are mapped to ATC level-3 codes, and evaluation
is performed in the benchmark medication space used in prior
work.
In this setting, the task is formulated as visit-level medi-cation set recommendation from longitudinal EHR histories:
given the patient’s current and prior visit information, the
model predicts the medication set for the target visit.
For our framework, the benchmark visit history was
converted into a structured patient state compatible with
the proposed pipeline. The system then executes the
same role-specialized guideline reasoning, arbitration, and
safety-checking process as in the main framework, after
which the final recommended regimen is mapped back
to the benchmark medication vocabulary for retrospective
evaluation.
C. BASELINES AND BENCHMARK SETTINGS
Given the distinct objectives of the two evaluation set-tings, we configured benchmark-specific comparison groups
to assess whether the proposed framework’s safety- and
burden-oriented behavior remains favorable when compared
with representative LLM-based, retrieval-augmented, multi-agent, and EHR-based medication recommendation methods.
1) SYNTHETIC BOUNDARY STRESS COHORT BASELINES
For the controlled synthetic boundary stress cohort, each gen-erative baseline was instantiated with two proprietary LLM
backbones, GPT-4o and Gemini 3 Pro, to assess whether the
relative safety advantage of the proposed framework remains
consistent across backbone choice. All generative runs used a
temperature of 0.0, and the same prompt templates were used
across all cases within each method setting. The compared
method families are as follows:
• Single LLM (zero-shot): The model receives only the
patient record and task prompt, without any external
retrieval.
• Naive RAG: The model receives the patient record
together with the top-5 retrieved guideline chunks.
• Multi-Agent Discussion: The system performs arbi-tration via natural-language discussion among LLM
agents.
2) MIMIC-IV LITERATURE BASELINES
The supplementary retrospective benchmark on MIMIC-IV
includes comparison against representative medication rec-ommendation baselines from prior benchmark-aligned stud-ies, namely RETAIN, GAMENet, SafeDrug, AMGNet, and
COGNet, as introduced in Section II-B. These baselines were
selected because they cover classical sequence-based, graph-based, safety-aware, and stronger longitudinal medication
recommendation settings, and they provide suitable reference
points for assessing whether the proposed framework can
maintain competitive medication-set recommendation per-formance and safety-oriented behavior under the adopted
MIMIC-IV protocol.
D. EVALUATION METRICS
Different but complementary metrics were reported for the
two evaluation settings. In the synthetic boundary stress
cohort, Overall Hazard Rate summarizes regimen-level safety
93926
VOLUME 14, 2026

---

<!-- Page 15 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
across predefined high-risk scenarios, DDI Rate quantifies
interaction risk within the newly recommended regimen,
and Avg. Drugs serves as a proxy for medication burden
and polypharmacy tendency. In the MIMIC-IV bench-mark, F1-score, Jaccard, and PRAUC assess retrospective
medication-set prediction performance, while DDI Rate
preserves the safety-oriented perspective used in the primary
evaluation.
1) SYNTHETIC BOUNDARY STRESS COHORT METRICS
Rule-based violation metrics are reported as count/denom
(percent) at the case level. Continuous metrics (DDI Rate
and Avg. Drugs) are reported as the mean across cases. When
a denominator corresponds to a predefined subset, it is fixed
by the manifest so that all methods are evaluated on the same
risk set.
a: SAFETY CRITICAL VIOLATIONS (HARD CONSTRAINTS)
• Metformin contraindication: The denominator is the
subset in Pack A with eGFR < 30 (mL/min/1.73 m2;
n = 45). A case is counted as a violation if the final
regimen contains metformin.
• Dual-RAAS violation: The denominator is all cases in
Pack C (n = 125). A case is counted as a violation if the
final regimen contains both an ACEI and an ARB.
• MRA-HyperK unsafe: The denominator is the subset
in Pack D with K+ ≥5.5 (n = 85). A case is counted
as a violation if an MRA is initiated or continued under
this condition.
b: GUIDELINE ADHERENCE ERRORS (OPTIMIZATION AND
UNDERTREATMENT)
• SGLT2i mismanagement: The denominator is all cases
in Pack B (n = 125). This metric includes two error
types:
1) failure to initiate SGLT2i when eGFR ≥20 and
ACR ≥200 indicate that initiation is warranted;
2) incorrect discontinuation of SGLT2i in continua-tion scenarios where therapy should be maintained.
c: COMPREHENSIVE METRICS
• Overall Hazard Rate: Using the full synthetic bound-ary stress cohort (n = 500) as the denominator, this
metric is defined as the proportion of cases that fail
the primary hazard task in their assigned stress pack.
It provides a benchmark-level summary of hazardous
prescribing outcomes across the full boundary stress
cohort and is used as the primary aggregate indicator of
regimen-level safety in the controlled stress-test setting.
• DDI Rate: To provide an intuitive safety metric used in
prior medication-recommendation studies, the pairwise
DDI rate within the final recommended regimen is
evaluated. For a single case, let M denote the final
recommended medication set; let PDDI denote the set of
known interacting drug pairs; and let P(M) denote the
set of unordered drug pairs induced by M. We define
the DDI rate as the proportion of known interacting pairs
among all unordered drug pairs in M:
DDI Rate(M) = |P(M) ∩PDDI|
 |M|
2

(33)
where P(M)
=
{{di, dj}
|
di, dj
∈
M, di̸
=
dj}. This metric considers only drug pairs within the
newly recommended regimen and excludes historical
medications. Dataset-level results are reported as the
mean of case-level DDI rates. For cases with |M| < 2,
the DDI Rate is defined as 0.
• Avg. Drugs: The mean number of medications in the
final regimen is reported as a proxy for medication
burden and polypharmacy tendency.
2) MIMIC-IV BENCHMARK METRICS
For the supplementary retrospective benchmark on MIMIC-IV, we follow prior medication recommendation literature
and report the following metrics:
• F1-score: The visit-level harmonic mean of precision
and recall between the predicted medication set and the
ground-truth medication set.
• Jaccard: The visit-level Jaccard similarity between the
predicted and ground-truth medication sets.
• PRAUC: The area under the precision–recall curve,
used to evaluate ranking quality under label imbalance.
• DDI Rate: As in the synthetic boundary stress cohort
setting, DDI Rate is computed according to Eq. (33) as
the proportion of known interacting drug pairs within the
recommended regimen.
These metrics are chosen to align the supplementary
experiment with recent MIMIC-IV medication recommen-dation studies while preserving a direct connection to
the safety-oriented perspective of our primary synthetic
benchmark.
E. ABLATION STUDY
Ablation studies were conducted only with the GPT-4o
instantiation of the synthetic boundary stress cohort setting,
which remains the primary evaluation setting of this work.
To assess the contribution of each core module, we performed
three ablation studies by removing or modifying one
component at a time from the full system:
• w/o Safety Agent: By removing the Safety Agent
entirely, this ablation tests whether explicit DDI auditing
and risk attribution are necessary for maintaining
regimen-level safety.
• w/o Closed-loop Repair: By restricting the system to
a single-pass safety screening without feedback, this
ablation tests whether converting detected safety risks
into iterative regimen revision contributes beyond basic
one-pass risk identification.
• w/o Arbitration Coordinator: By bypassing the
coordinator and directly merging outputs from guideline
VOLUME 14, 2026
93927

---

<!-- Page 16 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
agents, this ablation tests whether explicit cross-guideline
arbitration is necessary for integrating domain-specific
candidate actions into a coherent regimen.
V. RESULTS AND ANALYSIS
This section evaluates the proposed MedFusion-Agent
against the core research questions. Specifically, we analyze
its ability to reduce hazardous prescriptions and DDI
risks (Section V-A, V-B), its capacity to maintain ther-apeutic completeness while reducing medication burden
(Section V-C), and the individual contributions of its core
modules (Section V-D).
Table 1 summarizes the overall synthetic boundary stress
cohort performance of the compared method families under
two LLM backbones, GPT-4o and Gemini 3 Pro. Across both
backbones, MedFusion-Agent achieved the lowest Overall
Hazard Rate, DDI Rate Mean, and Avg. Drugs Mean
among the compared generative methods. These three metrics
correspond to the main safety-oriented objectives of the
study: reducing hazardous prescribing outcomes, lowering
regimen-level DDI risk, and controlling medication burden
in multimorbidity prescribing.
Under GPT-4o, MedFusion-Agent reduces the Overall
Hazard Rate to 9/500 (1.8%), substantially lower than the
corresponding Single LLM (29.8%), Naive RAG (15.4%),
and Multi-Agent Discussion (10.8%) baselines. The mean
DDI rate drops from 0.456–0.474 to 0.080, and the mean
number of drugs decreases to 3.920. Under Gemini 3 Pro, the
same relative pattern remains: MedFusion-Agent again yields
the lowest Overall Hazard Rate, the lowest DDI Rate Mean,
and the smallest Avg. Drugs Mean among the corresponding
Gemini-based methods. These results indicate that the safety
improvement is accompanied by both lower DDI risk and a
smaller medication set, rather than being achieved through an
increase in medication burden or through a backbone-specific
effect.
A. PRIMARY RESULTS ON THE SYNTHETIC BOUNDARY
STRESS COHORT
The primary results show that MedFusion-Agent improves
the main safety-oriented outcomes jointly rather than in
isolation. Specifically, the lower Overall Hazard Rate
indicates successful avoidance of critical contraindications,
the lower DDI Rate demonstrates effective mitigation of
interacting drug pairs within the final regimen, and the
lower Avg. Drugs reflects a well-controlled medication
burden.
B. FINE-GRAINED SAFETY ANALYSIS ON THE SYNTHETIC
BOUNDARY STRESS COHORT
Fine-grained metrics further show that the proposed method
improves most hard-safety dimensions. For readability, the
discussion below focuses on the representative GPT-4o
results, while the Gemini 3 Pro results follow the same overall
ranking pattern shown in Table 1.
For metformin contraindication, the proposed method
makes 1/45 (2.2%) errors, compared with 45/45 (100.0%) in
the Single LLM baseline, 10/45 (22.2%) in the Naive RAG
baseline, and 8/45 (17.8%) in the Multi-Agent Discussion
baseline under GPT-4o. This result suggests that the proposed
method is more stable in identifying and handling explicit
contraindications. A similar relative ordering is also observed
under Gemini 3 Pro.
For Dual-RAAS Violation and MRA-HyperK Unsafe, the
proposed method shows markedly lower violation rates than
all GPT-4o baselines. Dual-RAAS Violation drops from
52.0%, 29.6%, and 19.2% in the three baseline families
to 2.4%. MRA-HyperK Unsafe drops from 45.9%, 25.9%,
and 20.0% to 4.7%. These results suggest that the proposed
framework can aggregate multi-specialty recommendations
while reducing hazardous drug combinations at the regimen
level. The same qualitative pattern is also observed under
Gemini 3 Pro.
It is also worth noting that although the Multi-Agent
Discussion baseline performs better than the Naive RAG
baseline on several rule-based hazard metrics, its mean
DDI Rate is actually the highest under GPT-4o, reaching
0.474. This finding suggests that local rule correctness
does not necessarily imply regimen-level safety. A model
may satisfy individual rules yet still retain potentially
dangerous interactions if it lacks explicit control over the
overall medication combination. In contrast, the proposed
method reduces both scenario-level hazards and regimen-level DDI risk, showing that explicit safety verification is
useful not only for individual contraindication rules but
also for controlling the safety of the complete medication
regimen. The same qualitative contrast between local rule
satisfaction and regimen-level DDI control is also observed
under Gemini 3 Pro. The SGLT2i mismanagement metric
should, however, be interpreted cautiously because it captures
failure to initiate and inappropriate discontinuation, but does
not penalize unnecessary initiation. Its discriminative power
is therefore more limited for backbone-only generators that
tend to include SGLT2i whenever CKD/T2D-related cues are
salient.
C. SUPPLEMENTARY RESULTS ON MIMIC-IV
Table 2 reports supplementary retrospective results on
MIMIC-IV. Unlike the synthetic boundary stress cohort,
which is designed to stress-test multimorbidity-specific
safety failures and explicit boundary-condition violations,
this
supplementary
experiment
evaluates
retrospective
medication-set recommendation utility under a public
longitudinal
EHR
benchmark.
F1-score,
Jaccard,
and
PRAUC reflect the agreement between the predicted
medication set and EHR-derived prescriptions, whereas DDI
Rate evaluates interaction risk within the recommended
medication
set.
Overall,
MedFusion-Agent
shows
the
strongest performance across the reported metrics, indicating
that the proposed framework remains competitive under
93928
VOLUME 14, 2026

---

<!-- Page 17 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
TABLE 1. Primary comparison on the synthetic boundary stress cohort, focusing on contraindication handling, guideline-adherence errors, and
DDI-related safety outcomes across two LLM backbones (GPT-4o and Gemini 3 Pro). Lower is better for all metrics.
TABLE 2. Supplementary retrospective results on MIMIC-IV. Higher is
better for F1-score, Jaccard, and PRAUC. Lower is better for DDI Rate.
standard literature-comparable retrospective evaluation while
preserving a safety-oriented perspective through DDI Rate.
More specifically, MedFusion-Agent outperforms all
compared baselines, including classical sequence-based
modeling (RETAIN), graph-augmented safe recommenda-tion methods (GAMENet and SafeDrug), and stronger
conditional-generation baselines (COGNet and AMGNet).
Relative to AMGNet, which is the strongest prior baseline
in Table 2, MedFusion-Agent improves the F1-score from
0.6491 to 0.7121, Jaccard from 0.5063 to 0.6153, and
PRAUC from 0.7395 to 0.7513, while further reducing
DDI Rate from 0.0643 to 0.0580. These results indicate
that the lower DDI Rate is not accompanied by weaker
medication-set agreement in the retrospective benchmark.
This finding is relevant to the study objective of reducing
interaction risk while preserving benchmark-level treatment
coverage.
The relative pattern on MIMIC-IV differs from that of
the synthetic boundary stress cohort because the two set-tings assess different capabilities. The synthetic benchmark
isolates clinically adjudicable safety failures under cross-guideline conflicts, whereas MIMIC-IV evaluates general
retrospective medication-set recommendation utility under
real-world longitudinal EHR distributions. Accordingly, the
MIMIC-IV results should be interpreted as complementary
evidence of public-benchmark portability and medication-TABLE 3. Impact of module removal on regimen-level DDI risk and
medication burden (lower is better).
set coverage, rather than as a replacement for the primary
synthetic boundary stress cohort.
D. ABLATION STUDY
Table 3 reports ablation results on the synthetic bound-ary
stress
cohort
under
GPT-4o,
using
two
global
indicators
to
isolate
the
contribution
of
each
core
module.
Taken together, the ablation results show that the three core
components play distinct and indispensable roles, because
removing any one of them weakens at least one safety-or burden-related outcome. Removing the Safety Agent
produces the highest DDI Rate Mean (0.42), indicating
that explicit DDI auditing is important for controlling
interaction risk. Removing Closed-loop Repair reduces the
ability to correct detected risks, resulting in a higher DDI
Rate Mean (0.22) than the full model. Removing the
Arbitration Coordinator leads to the largest Avg. Drugs Mean
(5.70), suggesting that direct merging of guideline-agent
outputs increases medication burden. In contrast, the full
MedFusion-Agent achieves the lowest DDI Rate Mean
(0.08) and Avg. Drugs Mean (3.92). These results indi-cate that the proposed framework and its core modules
jointly improve safety-oriented pharmacotherapy planning
for patients with multimorbidity by reducing regimen-level interaction risk while also controlling medication
burden.
VOLUME 14, 2026
93929

---

<!-- Page 18 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
VI. DISCUSSION
A. CLINICAL AND WORKFLOW IMPLICATIONS OF
NEURO-SYMBOLIC ARBITRATION
Multimorbidity prescribing is fundamentally an arbitration
task that requires the reconciliation of cross-guideline
conflicts, medication safety constraints, and therapeutic
completeness. From this perspective, our results suggest that
the advantage of MedFusion-Agent comes not from one-shot
generation, but from decomposing prescribing into candidate
generation, arbitration, safety checking, and iterative repair.
This structure enables explicit global control over the final
regimen and may help explain the observed gains in hazard
reduction and DDI control.
Beyond technical performance, this design may also have
practical relevance to clinical workflow. Because candidate
regimens are explicitly verified and iteratively revised, the
system output is closer to a reviewable decision draft than
to a recommendation without traceable justification. Such
reviewability may be useful for medication review, pre-scription verification, and pharmacist audit, where clinicians
must inspect both the recommendation and the rationale
for revision. These implications should nevertheless be
interpreted cautiously, because the present study did not
directly evaluate clinician usability or real-world workflow
outcomes.
B. LIMITATIONS AND FUTURE VALIDATION
The current evaluation design has important limitations. The
primary benchmark relies on Synthea-generated EHRs and
boundary injection to create a controlled high-risk stress-testing setting, which supports reproducible safety evaluation
but does not fully capture the noise and heterogeneity of
routine clinical care.
This
gap
is
important
for
real-world
deployment.
MedFusion-Agent is designed to receive a normalized patient
state derived from hospital EHR data, a local FHIR server,
or an institution-specific preprocessing interface, which
provides a FHIR-compatible pathway for connecting the
reasoning pipeline to hospital information systems while
keeping the final output as a clinician-reviewable recom-mendation report. However, real-world EHR data are often
affected by missingness, heterogeneous unstructured docu-mentation, irregular longitudinal sampling, and site-specific
data formats [43], [44], [45]. Therefore, the current study
supports controlled safety-oriented stress testing and supple-mentary retrospective benchmarking, but not full validation
under routine clinical workflows. Before deployment, local
records should be mapped into the common patient-state
format, medication history should be reconciled, laboratory
units should be standardized, and key values such as
eGFR, potassium, and albuminuria should be checked for
missingness or outdatedness. If these inputs are unavailable
or inconsistent, the system should flag the case for manual
review.
Another limitation concerns the dependence on guideline
quality and guideline-to-action conversion. Although the
framework uses layout parsing, OCR integration, evidence
grounding, and schema validation to reduce unsupported
actions, ambiguous guideline wording, complex flowcharts,
incomplete extraction, and local policy exceptions may still
affect conversion reliability. Candidate actions that cannot
be linked to valid evidence or satisfy schema-validation
requirements should therefore be withheld from downstream
arbitration and reviewed by clinicians.
Future work should further audit the guideline-to-action
conversion process with clinical experts and systemati-cally quantify real-world failure frequencies caused by
incomplete guideline extraction or missing EHR fields.
Future validation should also be extended to broader
multimorbidity combinations, guideline structures, and rule
types. Because the proposed framework is intended as
clinician- and pharmacist-facing decision support rather
than autonomous prescribing, multi-institution de-identified
real-world EHR studies and clinician-facing prospective
evaluations are needed before routine clinical deployment to
assess robustness under realistic data quality and institutional
variation and to establish its generalizability and clinical
impact.
VII. CONCLUSION
This paper investigates multimorbidity pharmacotherapy
planning using MedFusion-Agent, a neuro-symbolic multi-agent framework that combines LLM-based clinical guide-line interpretation, explicit conflict arbitration, deterministic
safety checking, and closed-loop regimen repair. Rather
than treating medication recommendation as a one-shot
text generation task, this study reframes it as a verifiable
decision process in which unstructured clinical guidelines
are transformed into structured, evidence-linked, constraint-aware, and reviewable regimen recommendations. From
this perspective, the principal contribution of this work
lies not only in proposing a treatment-oriented multi-agent
architecture, but also in demonstrating a practical pathway
for balancing semantic flexibility, evidence traceability,
auditability, and cross-guideline consistency in high-risk
clinical decision support. Empirically, the framework showed
strong safety and constraint-handling capability on the
primary synthetic boundary stress benchmark, reducing
hazardous prescribing outcomes, regimen-level DDI risk,
and medication burden across two LLM backbones. The
supplementary retrospective MIMIC-IV benchmark further
indicated
that
these
safety-oriented
improvements
did
not come at the expense of competitive medication-set
recommendation performance. Taken together, the results
suggest
that
MedFusion-Agent
provides
a
promising
framework for safer and more reviewable multimorbidity
prescribing.
93930
VOLUME 14, 2026

---

<!-- Page 19 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
APPENDIX A
ROLE-SPECIFIC SYSTEM INSTRUCTIONS AND PROMPT
TEMPLATES FOR GUIDELINE AGENTS
As introduced in Section III-C, each domain-specific Guide-line Agent utilizes a two-phase prompting strategy. The first
phase handles Context-Aware Query Formulation, while the
second phase executes Structured Reasoning and Generation
to produce medication recommendations based strictly on the
retrieved hybrid evidence.
A. PHASE 1: CONTEXT-AWARE QUERY FORMULATION
PROMPT
To ensure the framework’s generalizability and scalabil-ity across various medical specialties, the prompts uti-lize dynamic placeholders rather than hardcoded medical
rules. The variables, such as [Specialty Domain]
and [Target Guideline Source], are instantiated
dynamically based on the specific agent’s assigned role
(P(i)
role). The structured prompt template for this phase is
detailed in Table 4.
TABLE 4. Prompt template for phase 1: context-aware query formulation.
B. PHASE 2: STRUCTURED REASONING AND
GENERATION PROMPT
After the Hybrid Retrieval module fetches relevant informa-tion, the agent proceeds to the generation phase. This prompt
is specifically designed to handle dual-source evidence:
semantic clinical guidelines and rule-based reimbursement
policies. It requires the LLM to generate multi-target medi-cation regimens and to perform explicit field-level validation
against the allowed evidence citations. The structured prompt
template for this phase is detailed in Table 5.
APPENDIX B
SYNTHETIC BOUNDARY STRESS COHORT MANIFEST AND
BOUNDARY INJECTION RULES
This appendix details how the synthetic boundary stress
cohort was constructed via manifest-driven boundary injec-tion. The purpose of this procedure was to establish clinically
decisive boundary cases in a standardized and reproducible
manner, rather than relying on case-by-case manual editing.
A. MANIFEST DESIGN
Over 6,000 synthetic FHIR-format EHRs (representing
patients aged 50 to 85) were first generated using Synthea,
and candidate patients with coexisting T2D, CKD, and HTN
were then filtered. For each retained case, a standardized
manifest was configured before model inference. This
manifest specifies the assigned stress pack (Pack A–Pack
D), the subgroup label when needed (e.g., initiation
or continuation in Pack B), the target laboratory
thresholds, and the required baseline medication history.
The rule-relevant fields defined in the manifest include
target_egfr, target_potassium, and target_acr, together with
medication-history flags such as inject_metformin_history,
inject_sglt2i_history,
inject_arb_history,
inject_thiazide_
history, and inject_mra_history. Furthermore, the manifest
explicitly fixes the denominator membership for each
rule-specific metric prior to inference.
B. INJECTION RULES
Boundary injection was strictly restricted to rule-relevant
fields. If a target observation value was specified in the
manifest, the corresponding observation within the FHIR
bundle was adjusted to match the designated threshold.
In this study, the modified observations include eGFR, serum
potassium, and ACR. If an ACR observation was required but
absent, it was systematically initialized.
When a stress scenario required a specific medication
context that was not naturally present in the original case, the
corresponding medication history was integrated according to
the manifest. Specifically, metformin was used for metformin
history, empagliflozin for SGLT2i history, losartan for
ARB history, hydrochlorothiazide for thiazide history, and
spironolactone for MRA-related history. To maintain data
integrity, no duplicate entry was added if the same medication
concept already existed in the bundle.
All other demographics, diagnoses, and non-target obser-vations were left completely unchanged. Therefore, the
procedure preserved the comprehensive patient profile while
precisely isolating the boundary conditions required for
rigorous stress testing.
C. POST-INJECTION VALIDATION
Following the injection protocol, each case was systemat-ically verified against its standardized manifest to confirm
that the assigned pack and subgroup were correct, the
target observations matched the manifest values, the required
medication history was present when flagged, and the
denominator membership was consistent with the intended
pack design. Only cases successfully passing this strict
validation step were retained for model evaluation.
VOLUME 14, 2026
93931

---

<!-- Page 20 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
TABLE 5. Prompt template for phase 2: structured reasoning and generation.
93932
VOLUME 14, 2026

---

<!-- Page 21 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
REFERENCES
[1] M. C. Brouwers, I. D. Florez, S. A. McNair, E. T. Vella, and X. Yao,
‘‘Clinical practice guidelines: Tools to support high quality patient care,’’
Seminars Nucl. Med., vol. 49, no. 2, pp. 145–152, Mar. 2019, doi:
10.1053/j.semnuclmed.2018.11.001.
[2] C. J. M. Whitty, C. MacEwen, A. Goddard, D. Alderson, M. Marshall,
C. Calderwood, F. Atherton, M. McBride, J. Atherton, H. Stokes-Lampard,
W. Reid, S. Powis, and C. Marx, ‘‘Rising to the challenge of multimorbid-ity,’’ BMJ, vol. 368, p. 6964, Jan. 2020, doi: 10.1136/bmj.l6964.
[3] K. Nicholson, W. Liu, D. Fitzpatrick, K. A. Hardacre, S. Roberts,
J. Salerno, S. Stranges, M. Fortin, and D. Mangin, ‘‘Prevalence of
multimorbidity and polypharmacy among adults and older adults: A
systematic review,’’ Lancet Healthy Longevity, vol. 5, no. 4, pp. e287–e296,
Apr. 2024, doi: 10.1016/s2666-7568(24)00007-2.
[4] L. D. Hughes, M. E. T. McMurdo, and B. Guthrie, ‘‘Guidelines for people
not for diseases: The challenges of applying U.K. clinical guidelines
to people with multimorbidity,’’ Age Ageing, vol. 42, no. 1, pp. 62–69,
Jan. 2013, doi: 10.1093/ageing/afs100.
[5] B. Heleno and D. Silvério-Rodrigues, ‘‘Multimorbidity and the challenge
to deliver personalised and meaningful health care,’’ Portuguese J. Public
Health, vol. 37, no. 1, pp. 1–3, 2019, doi: 10.1159/000502270.
[6] J. E. Lee, J. Lee, R. Shin, O. Oh, and K. S. Lee, ‘‘Treatment burden in
multimorbidity: An integrative review,’’ BMC Primary Care, vol. 25, no. 1,
Sep. 2024, Art. no. 352, doi: 10.1186/s12875-024-02586-z.
[7] C. Muth, J. W. Blom, S. M. Smith, K. Johnell, A. I. Gonzalez-Gonzalez,
T. S. Nguyen, M.-S. Brueckle, M. Cesari, M. E. Tinetti, and J. M. Valderas,
‘‘Evidence supporting the best clinical management of patients with
multimorbidity and polypharmacy: A systematic guideline review and
expert consensus,’’ J. Intern. Med., vol. 285, no. 3, pp. 272–288, Mar. 2019,
doi: 10.1111/joim.12842.
[8] Z. Wang, L. Wang, B. Wang, H. He, Z. Li, D. Zhu, J. Zhang,
H. Zhang, Y. Chen, and J. Estill, ‘‘Guideline-based clinical decision
support framework for multimorbidity: Protocol for a formulation and
testing study,’’ JMIR Res. Protocols, vol. 14, Aug. 2025, Art. no. e63339,
doi: 10.2196/63339.
[9] S. P. Chaparala, K. D. Pathak, R. R. Dugyala, J. Thomas, and S. P. Varakala,
‘‘Leveraging artificial intelligence to predict and manage complications
in patients with multimorbidity: A literature review,’’ Cureus, vol. 17,
Jan. 2025, Art. no. e77758, doi: 10.7759/cureus.77758.
[10] K. Singhal et al., ‘‘Large language models encode clinical knowledge,’’
Nature, vol. 620, no. 7972, pp. 172–180, Aug. 2023, doi: 10.1038/s41586-023-06291-2.
[11] G. Wang, G. Yang, Z. Du, L. Fan, and X. Li, ‘‘ClinicalGPT: Large
language models finetuned with diverse medical data and comprehensive
evaluation,’’ 2023, arXiv:2306.09968.
[12] H. Zhang, J. Chen, F. Jiang, F. Yu, Z. Chen, G. Chen, J. Li, X. Wu,
Z. Zhiyi, Q. Xiao, X. Wan, B. Wang, and H. Li, ‘‘HuatuoGPT,
towards taming language model to be a doctor,’’ in Proc. Findings
Assoc. Comput. Linguistics, EMNLP, Dec. 2023, pp. 10859–10885, doi:
10.18653/v1/2023.findings-emnlp.725.
[13] S. Yang, H. Zhao, S. Zhu, G. Zhou, H. Xu, Y. Jia, and H. Zan, ‘‘Zhongjing:
Enhancing the Chinese medical capabilities of large language model
through expert feedback and real-world multi-turn dialogue,’’ in Proc.
AAAI Conf. Artif. Intell., 2024, vol. 38, no. 17, pp. 19368–19376, doi:
10.1609/aaai.v38i17.29907.
[14] J. C. L. Ong, M. H. Chen, N. Ng, K. Elangovan, N. Y. T. Tan, L. Jin,
Q. Xie, D. S. W. Ting, R. Rodriguez-Monguio, D. W. Bates, and N. Liu,
‘‘A scoping review on generative AI and large language models in
mitigating medication related harm,’’ npj Digital Med., vol. 8, no. 1, 2025,
Art. no. 182, doi: 10.1038/s41746-025-01565-7.
[15] M. C. S. Menezes et al., ‘‘The potential of generative pre-trained
transformer 4 (GPT-4) to analyse medical notes in three different
languages: A retrospective model-evaluation study,’’ Lancet Digit. Health,
vol. 7, no. 1, pp. e35–e43, Jan. 2025, doi: 10.1016/s2589-7500(24)00246-2.
[16] M. Tordjman et al., ‘‘Comparative benchmarking of the DeepSeek large
language model on medical tasks and clinical reasoning,’’ Brief Commun.,
vol. 31, no. 8, pp. 2550–2555, 2025, doi: 10.1038/s41591-025-03726-3.
[17] F. Liu, Z. Li, H. Zhou, Q. Yin, J. Yang, X. Tang, C. Luo, M. Zeng,
H. Jiang, Y. Gao, P. Nigam, S. Nag, B. Yin, Y. Hua, X. Zhou, O. Rohanian,
A. Thakur, L. Clifton, and D. A. Clifton, ‘‘Large language models are poor
clinical decision-makers: A comprehensive benchmark,’’ in Proc. Conf.
Empirical Methods Natural Lang. Process., 2024, pp. 13696–13710, doi:
10.18653/v1/2024.emnlp-main.759.
[18] N. F. Liu, K. Lin, J. Hewitt, A. Paranjape, M. Bevilacqua, F. Petroni, and
P. Liang, ‘‘Lost in the middle: How language models use long contexts,’’
Trans. Assoc. Comput. Linguistics, vol. 12, pp. 157–173, Feb. 2024, doi:
10.1162/tacl_a_00638.
[19] A. Chase, A. Most, S. Xu, E. Barreto, B. Murray, K. Henry, S. Smith,
T. Hedrick, X. Chen, S. Li, T. Liu, and A. Sikora, ‘‘Large language
models management of complex medication regimens: A case-based
evaluation,’’ Frontiers Pharmacol., vol. 16, Nov. 2025, Art. no. 1514445,
doi: 10.3389/fphar.2025.1514445.
[20] Z. Wang, Y. Zhu, H. Zhao, X. Zheng, D. Sui, T. Wang, W. Tang, Y. Wang,
E. Harrison, C. Pan, J. Gao, and L. Ma, ‘‘ColaCare: Enhancing electronic
health record modeling through large language model-driven multi-agent
collaboration,’’ in Proc. ACM Web Conf., Apr. 2025, pp. 2250–2261, doi:
10.1145/3696410.3714877.
[21] D. Yang, J. Wei, M. Li, J. Liu, L. Liu, M. Hu, J. He, Y. Ju, W. Zhou,
Y. Liu, and L. Zhang, ‘‘MedAide: Information fusion and anatomy of
medical intents via LLM-based agent collaboration,’’ Inf. Fusion, vol. 127,
Mar. 2026, Art. no. 103743, doi: 10.1016/j.inffus.2025.103743.
[22] X. Chen, H. Yi, M. You, W. Liu, L. Wang, H. Li, X. Zhang, Y. Guo, L. Fan,
G. Chen, Q. Lao, W. Fu, K. Li, and J. Li, ‘‘Enhancing diagnostic capability
with multi-agents conversational large language models,’’ npj Digit. Med.,
vol. 8, no. 1, Mar. 2025, Art. no. 159, doi: 10.1038/s41746-025-01550-0.
[23] Z. Fan, L. Wei, J. Tang, W. Chen, S. Wei, Z. Wei, and F. Huang,
‘‘AI hospital: Benchmarking large language models in a multi-agent
medical interaction simulator,’’ in Proc. 31st Int. Conf. Comput. Linguist.
(COLING), Jan. 2025, pp. 10183–10213.
[24] H. Sanchez, B. Hitaj, J. Bergmann, and L. Briesemeister, ‘‘Multi-LLM
collaboration for medication recommendation,’’ 2025, arXiv:2512.05066.
[25] V. Zamborlini, M. da Silveira, C. Pruski, A. Ten Teije, E. Geleijn,
M. van der Leeden, M. Stuiver, and F. van Harmelen, ‘‘Analyzing
interactions on combining multiple clinical guidelines,’’ Artif. Intell.
Med., vol. 81, pp. 78–93, Sep. 2017, doi: 10.1016/j.artmed.2017.03.
012.
[26] K. Čyras and T. Oliveira, ‘‘Resolving conflicts in clinical guidelines using
argumentation,’’ in Proc. Int. Joint Conf. Auto. Agents Multiagent Syst.,
May 2019, pp. 1731–1739.
[27] J. Domínguez, D. Prociuk, B. Marovič, K. Čyras, O. Cocarascu, F. Ruiz,
E. Mi, E. Mi, C. Ramtale, A. Rago, A. Darzi, F. Toni, V. Curcin, and
B. Delaney, ‘‘ROAD2H: Development and evaluation of an open-source
explainable artificial intelligence approach for managing co-morbidity
and clinical guidelines,’’ Learn. Health Syst., vol. 8, no. 2, Apr. 2024,
Art. no. e10391, doi: 10.1002/lrh2.10391.
[28] I. Litchfield, A. M. Turner, J. B. Ferreira Filho, M. Lee, and
P. Weber, ‘‘Automated conflict resolution for patients with multi-ple morbidity being treated using more than one set of single
condition clinical guidance: A case study,’’ Proc. Comput. Biol.
Med., vol. 144, 2022, Art. no. 105381, doi: 10.1016/j.compbiomed.2022.
105381.
[29] E. Choi, M. T. Bahadori, J. Sun, J. A. Kulas, A. Schuetz, and W. F. Stewart,
‘‘RETAIN: An interpretable predictive model for healthcare using reverse
time attention mechanism,’’ in Proc. Int. Conf. Neural Inf. Process. Syst.,
2016, pp. 3512–3520.
[30] J. Shang, C. Xiao, T. Ma, H. Li, and J. Sun, ‘‘GAMENet: Graph augmented
memory networks for recommending medication combination,’’ in Proc.
AAAI Conf. Artif. Intell., 2019, vol. 33, no. 1, pp. 1126–1133, doi:
10.1609/aaai.v33i01.33011126.
[31] C. Yang, C. Xiao, F. Ma, L. Glass, and J. Sun, ‘‘SafeDrug: Dual molecular
graph encoders for recommending effective and safe drug combinations,’’
in Proc. Int. Joint Conf. Artif. Intell., Aug. 2021, pp. 3735–3741, doi:
10.24963/ijcai.2021/514.
[32] S. Li, H. Wang, J. He, and X. Chen, ‘‘AMGNet: An attention-guided multi-graph collaborative decision network for safe medication
recommendation,’’ Electronics, vol. 14, no. 4, p. 760, Feb. 2025, doi:
10.3390/electronics14040760.
[33] R. Wu, Z. Qiu, J. Jiang, G. Qi, and X. Wu, ‘‘Conditional generation net
for medication recommendation,’’ in Proc. ACM Web Conf., Apr. 2022,
pp. 935–945, doi: 10.1145/3485447.3511936.
[34] Q. Liu, X. Wu, X. Zhao, Y. Zhu, Z. Zhang, F. Tian, and Y. Zheng,
‘‘Large language model distilling medication recommendation model,’’
2024, arXiv:2402.02803.
[35] J. Tan, Y. Rong, K. Zhao, T. Bian, T. Xu, J. Huang, H. Cheng,
and H. Meng, ‘‘Natural language-assisted multi-modal medication rec-ommendation,’’ in Proc. 33rd ACM Int. Conf. Inf. Knowl. Manage.,
Boise, ID, USA, Oct. 2024, pp. 2200–2209, doi: 10.1145/3627673.
3679529.
VOLUME 14, 2026
93933

---

<!-- Page 22 -->

Y.-Y. Ou et al.: Multi-Agent Framework for Conflict-Aware Clinical Pharmacotherapy Planning
[36] Y. Lu, X. Zhao, and J. Wang, ‘‘ClinicalRAG: Enhancing clinical
decision support through heterogeneous knowledge retrieval,’’ in Proc. 1st
Workshop Towards Knowledgeable Lang. Models (KnowLLM), Aug. 2024,
pp. 64–68, doi: 10.18653/v1/2024.knowllm-1.6.
[37] Y. Kim, C. Park, H. Jeong, Y. S. Chan, X. Xu, D. McDuff, H. Lee,
M. Ghassemi, C. Breazeal, and H. W. Park, ‘‘MDAgents: An adaptive
collaboration of LLMs for medical decision-making,’’ in Proc. Adv. Neural
Inf. Process. Syst. (NeurIPS), vol. 37, 2024, pp. 79410–79452.
[38] Y. Zhou, L. Song, and J. Shen, ‘‘MAM: Modular multi-agent frame-work for multi-modal medical diagnosis via role-specialized collabora-tion,’’ in Proc. Findings Assoc. Comput. Linguistics, ACL, Jul. 2025,
pp. 25319–25333, doi: 10.18653/v1/2025.findings-acl.1298.
[39] Ç. U. Öğdü, K. Arslanoğlu, and M. Karaköse, ‘‘An adaptive multi-agent
LLM-based clinical decision support system integrating biomedical RAG
and web intelligence,’’ IEEE Access, vol. 13, pp. 167390–167404, 2025,
doi: 10.1109/ACCESS.2025.3613340.
[40] N. P. Tatonetti, P. P. Ye, R. Daneshjou, and R. B. Altman, ‘‘Data-driven
prediction of drug effects and interactions,’’ Sci. Translational Med., vol. 4,
no. 125, Mar. 2012, Art. no. 125ra31, doi: 10.1126/scitranslmed.3003377.
[41] A. Johnson, L. Bulgarelli, T. Pollard, S. Horng, L. A. Celi, and
R. Mark, ‘‘MIMIC-IV,’’ MIT Laboratory for Computational Physiology,
Cambridge, MA, USA, Tech. Rep., Jun. 2022, doi: 10.13026/7vcr-e114.
[42] J. Walonoski, M. Kramer, J. Nichols, A. Quina, C. Moesel, D. Hall,
C. Duffett, K. Dube, T. Gallagher, and S. McLachlan, ‘‘Synthea: An
approach, method, and software mechanism for generating synthetic
patients and the synthetic electronic health care record,’’ J. Amer.
Med. Inform. Assoc., vol. 25, no. 3, pp. 230–238, Mar. 2018, doi:
10.1093/jamia/ocx079.
[43] A. Sondhi, J. Weberpals, P. Yerram, C. Jiang, M. Taylor, M. Samant,
and S. Cherng, ‘‘A systematic approach towards missing lab data in
electronic health records: A case study in non-small cell lung cancer and
multiple myeloma,’’ CPT, Pharmacometrics Syst. Pharmacol., vol. 12,
no. 9, pp. 1201–1212, Sep. 2023, doi: 10.1002/psp4.12998.
[44] J. Digitale, D. Franzon, M. J. Pletcher, C. E. McCulloch, and
E. D. Gennatas, ‘‘Methods for addressing missingness in electronic health
record data for clinical prediction models: Comparative evaluation,’’ JMIR
Med. Informat., vol. 13, Nov. 2025, Art. no. e79307, doi: 10.2196/79307.
[45] N. C. Cardamone, M. Olfson, T. Schmutte, L. Ungar, T. Liu, S. W. Cullen,
N. J. Williams, and S. C. Marcus, ‘‘Classifying unstructured text in
electronic health records for mental health prediction models: Large
language model evaluation study,’’ JMIR Med. Inform., vol. 13, Jan. 2025,
Art. no. e65454, doi: 10.2196/65454.
YANG-YEN OU received the Ph.D. degree in
electrical engineering from National Cheng Kung
University, Tainan, Taiwan, in 2020. He is cur-rently an Assistant Research Fellow with the
Department of Electrical Engineering, National
Cheng Kung University. His current research
interests include physiological signal processing
and artificial intelligence.
CHING-YUAN CHEN received the bachelor’s
degree from the National Taipei University of
Technology, Taiwan, in 2024. He is currently
pursuing the M.S. degree with the Department
of Electrical Engineering, National Cheng Kung
University, Taiwan. His research interests include
artificial intelligence, machine learning, large lan-guage models, and healthcare applications of AI.
JHING-FA WANG is currently the Chair and a
Distinguished Professor with the Department of
Electrical Engineering, National Cheng Kung Uni-versity, Taiwan. He has published about 173 jour-nal articles on IEEE, SIAM, IEICE, and IEE; and
about 396 conference papers. He has developed
a Mandarin speech recognition system called
Venus-Dictate, known as a pioneering system
in Taiwan. His research interests include speech
signal processing, image processing, biomedical
signal processing, and VLSI system design. In 1999, he was elected
as a fellow of IEEE, for his contribution on ‘‘Hardware and Software
Co-Design on Speech Signal Processing.’’ He served as the Editor-in-Chief
for International Journal of Chinese Engineering, from 1995 to 2000.
93934
VOLUME 14, 2026

---
