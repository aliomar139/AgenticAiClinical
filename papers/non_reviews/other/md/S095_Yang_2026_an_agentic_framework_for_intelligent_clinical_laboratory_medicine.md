---
title: "An agentic framework for intelligent clinical laboratory medicine"
first_author: "Yang"
year: 2026
doi: "10.1038/s44401-026-00163-3"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/S095_Yang_2026_an_agentic_framework_for_intelligent_clinical_laboratory_medicine.pdf"
total_pages: 7
---

# An agentic framework for intelligent clinical laboratory medicine

**Authors/First Author:** Yang  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s44401-026-00163-3  
**Source PDF:** [S095_Yang_2026_an_agentic_framework_for_intelligent_clinical_laboratory_medicine.pdf](../pdf/S095_Yang_2026_an_agentic_framework_for_intelligent_clinical_laboratory_medicine.pdf)

---

<!-- Page 1 -->

npj | health systems
Perspective
https://doi.org/10.1038/s44401-026-00163-3
An agentic framework for intelligent
clinical laboratory medicine
Check for updates
He S. Yang
1
, Weishen Pan2, Melissa M. Cushing1, Peter M. Fleischut3 & Fei Wang2
Clinical laboratory medicine is fundamental to healthcare yet remains an underrecognized frontier for
artiﬁcial intelligence. We propose LabARIA, a human-supervised multi-agent framework that
coordinates laboratory data, quality management, workﬂow optimization, and operational
intelligence. By integrating specialized agents under transparent governance, LabARIA enables
proactive laboratory management while preserving human oversight. Laboratory medicine offers a
promising environment for developing, evaluating, and translating trustworthy agentic AI into
healthcare delivery.
The promise of AI in laboratory medicine
Laboratory medicine is a foundational pillar of healthcare delivery,
informing diagnosis, treatment selection, disease monitoring, and care
coordinationacrossnearlyeveryclinicalsetting.Althoughlaboratorytesting
plays a substantial role in medical decision-making, clinical laboratories
remain largely invisible within broader discussions of healthcare transfor-mation and innovation1,2. The consequences of laboratory performance are
perceived throughout the care continuum: delayed or inaccurate results can
postpone diagnosis, prolong hospital stays, contribute to inappropriate
treatment, increase healthcare costs, and expose patients to preventable
harm3. Workforce shortages, growing testing demand, and increasing
diagnostic complexity have further strained laboratory operations, leaving
many health systems struggling to deliver timely, high-quality diagnostic
services.
AI has emerged as one of the most transformative forces in modern
healthcare. Recent advances in foundation models, multimodal learning,
and generative AI have accelerated progress across a wide range of clinical
applications, including radiology and pathology image analysis, ambient
scribes for clinical documentation, and electronic health record (EHR)
copilots4,5. These technologies have demonstrated the potential to stream-line clinical workﬂows, reduce administrative burden, accelerate diagnostic
and therapeutic decision-making, and improve the quality and efﬁciency of
healthcare delivery, fueling unprecedented investment and innovation
throughout the healthcare ecosystem.
Yet AI adoption in laboratory medicine remain limited compared to
other diagnostic specialties6. Existing AI algorithms developed for labora-tory medicine are highly fragmented and largely conﬁned to narrow, task-speciﬁc silos, such as detecting preanalytical errors7, estimating analytical
accuracy8, interpreting results9, screening for test underutilization10, and
others. While these tools can provide meaningful local improvements, they
operate independently, are rarely integrated into broader laboratory
workﬂows, and lack the ability to coordinate decisions across organizational
boundaries. Consequently, the current laboratory AI landscape resembles a
collectionofdisconnectedpointsolutionsratherthanacohesiveintelligence
layer capable of managing the complexity of modern diagnostic operations.
Recent work showed that combining individually optimized AI compo-nents can paradoxically reduce overall diagnostic performance when fail-uresemergeatsystemhandoffs11,This ﬁndinghighlights acriticallimitation
of simply assembling best-in-class point solutions: local optimization does
not necessarily translate into to safe and effective system-level performance.
The challenge laboratory medicine facing is therefore no longer whether AI
canimprove individualtasks, buthow AIcancoordinate the interconnected
decisions, workﬂows, and stakeholders that collectively determine the
quality, efﬁciency, and timeliness of diagnostic care delivery.
Agentic AIoffersapotentialparadigmforaddressingthiscoordination
challenge. Recent advances have enabled specialized AI agents to reason
across heterogeneous information sources, invoking external tools, and
collaborating to accomplish complex objectives. Multi-agent systems have
been proposed for clinical care delivery, clinical decision support, psychia-tric care, healthcare operations, and biomedical research, reﬂecting a
broadertransitionfromisolatedpredictiontowardadaptiveorchestrationof
healthcare workﬂows12–15. Building on these developments and the sub-stantial foundation of AI applications already established in laboratory
medicine6–10. The conceptual framework presented here explores how
multiple specialized intelligence modules could be coordinated within a
uniﬁed operational architecture for clinical laboratories.
Shifting from prediction to coordination
The distinction between agentic AI and existing laboratory automation lies
in adaptive coordination. Current middleware, autoveriﬁcation systems,
dashboards, and ML models have improved laboratory operations but
generally follow predeﬁned rules or perform narrowly speciﬁed tasks. In
1Department of Pathology and Laboratory and Laboratory Medicine. Weill Cornell Medicine, New York, NY, USA. 2Department of Population Health Sciences, Weill
Cornell Medicine, New York, NY, USA. 3NewYork-Presbyterian Hospital, New York, NY, USA.
e-mail: hey9012@med.cornell.edu; few2001@med.cornell.edu
npj Health Systems | (2026) 3:103 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

contrast, agentic system can dynamically retrieve information, invoke
specialized tools, coordinate across operational domains, evaluate uncer-tainty, and adapt their actions toward a deﬁned objective under human
oversight. Agentic AI is therefore characterized not by the use of a large
language model (LLM) itself, but by its capacity to orchestrate multiple
capabilities and actions in response to evolving operational context.
To operationalize these concepts, we propose LabARIA (Laboratory
Agentic Reasoning and Integrative Analytics), a conceptual framework for
human-supervised multi-agent operational intelligence. Rather than
replacing existing laboratory information systems (LIS) or middleware,
LabARIA functions as an orchestration layer that coordinates specialized
agents operating across laboratory workﬂows. Deterministic software ser-vices manage data access and workﬂow execution; statistical and machine-learning models perform domain-speciﬁc monitoring; and supervisory
reasoning agents integrate evidence across operational domains to generate
context-aware recommendations. This modular architecture preserves
existing laboratory infrastructure while enabling adaptive coordination,
transparent provenance, and incremental deployment (Fig. 1).
The central data coordinator
A foundational data router interfacing directly with LIS databases, instru-ment middleware, and automated tracks to capture diverse laboratory data.
For example, in Epic-based systems (e.g., Epic Beaker), near-real-time data
are primarily received through HL7 v2 interface messages, while FHIR APIs
provide application-level access to selected clinical resources16. Operational
agents requiring timely monitoring retrieve current workﬂow information
from production systems (e.g., Chronicles or streaming interface feeds),
whereas longitudinal trend analysis, workload forecasting, and population-level analytics primarily utilize Clarity, the reporting database refreshed
through scheduled Extract, Transform, and Load processes. In response to
data requests from other agents, the Data Coordinator automatically selects
the appropriate data sources and generates API requests or SQL queries for
data retrieval. Automatically generated queries are executed through a
constrained, read-only access layer rather than directly against unrestricted
production interfaces. Before execution, queries are validated against
approved schemas, data elements, and API endpoints; restricted to pre-deﬁned query operations and authorized data domains; and screened to
prevent data-modiﬁcation commands or access beyond the requesting
agent’s permissions. Resource limits, query timeouts, and result-size con-straints further reduce the risk of unintended system impact. Queries that
fall outside predeﬁned policies or cannot be validated are blocked or esca-lated for human review before execution.
To enable reliable collaboration among downstream agents, the Data
Coordinatormaintainsstandardized semantic representationsoflaboratory
Fig. 1 | Key modules and interactions in the LabARIA agentic system. A central
data coordinator agent that continuously retrieves and routes data from the
laboratory information system database and related operational sources into mul-tiple specialized modules. Agents operate both within and across the modules,
exchanging contextual and operating information to enable coordinated monitoring
of specimen quality, analytical performance, stafﬁng optimization, inventory
management, and regulatory compliance. Their outputs are integrated into an
interactive dashboard that enable bidirectional interactions with laboratory man-agers and medical directors, supporting situational awareness, proactive queries, and
decision-making.
https://doi.org/10.1038/s44401-026-00163-3
Perspective
npj Health Systems | (2026) 3:103 
2

---

<!-- Page 3 -->

entities, terminology mappings, data provenance, and access policies. Every
data request is authenticated using role-based access control (RBAC) and
least-privilege permissions, ensuring that agents access only the minimum
information necessary for their assigned functions. The coordinator also
validates data completeness, consistency, and timeliness before routing
information to downstream agents and records all data retrieval, transfor-mations, and inter-agent exchanges within an auditable provenance
framework.
Specialized workﬂow modules
We also propose to create three specialized agent workﬂow modules
described below that independently track granular tasks.
• The Patient and Specimen Data Module. Patient- and specimen-level
data retrieved by the Data Coordinator are routed to two specialized
agents. The Specimen Quality Monitoring Agent continuously
evaluates specimen quality indicators, rejection patterns, and result-review rules to identify systematic quality issues and support
preliminaryresultassessment.Inparallel,theVolumeandTurnaround
Time (TAT) Monitoring Agent tracks testing volumes and workﬂow
timestamps to detect bottlenecks, workload surges, and delays across
the testing process. Outputs from both agents are integrated by the
Clinical Pattern Monitoring Team Leader Agent, which compares
quality and operational metrics against local baselines across clinical
units, identiﬁes emerging patterns and workﬂow disruptions, and
generates tiered alerts through a real-time dashboard to support
laboratory oversight and intervention.
• The Quality Control and Instrument Performance Module. Analytical
quality data, including internal QC (IQC) measurements, patient-based real-time QC (PBRTQC), calibration and maintenance records,
delta checks,and instrument performancemetrics,are analyzedbytwo
specialized agents. The Internal QC Monitoring Agent continuously
evaluates IQC performance, identiﬁes emerging trends, and correlates
analytical changes with operational events such as calibration,
maintenance, or reagent lot changes. In parallel, the PBRTQC
Monitoring Agent analyzes longitudinal patient-result distributions
to detect potential analytical drift, systematic bias, and performance
instability using PBRTQC methods where appropriate. Because
PBRTQC performance varies by analyte and patient population, its
ﬁndings are interpreted together with other quality indicators. Their
outputs are integrated by a Quality Assurance (QA) Coordinator
Agent, which maintains a laboratory-wide view of analytical quality,
estimates laboratory quality risk by integrating complementary
evidence from IQC, PBRTQC, maintenance records, and PT/EQA
(see below), and generates tiered alerts and assay-speciﬁc quality
summaries to support laboratory oversight and decision-making.
• The Regulatory Data Module. Regulatory quality data, including pro-ﬁciency testing (PT) or external quality assessment (EQA) results, are
analyzed by a dedicatedPT Agent, which incorporates PT/EQAresults
into longitudinal quality surveillance. Because PT/EQA are inherently
episodic assessments, the agent integrates historical PT/EQA perfor-mance with IQC and PBRTQC ﬁndings to support risk assessment,
root-cause investigation, and inspection readiness. By integrating PT
ﬁndingswithIQCandPBRTQCsignalsthroughcollaborationwiththe
QA Coordinator Agent, the system provides continuous regulatory
surveillance,
supports
root-cause
investigation,
and
generates
inspection-ready evidence to enhance compliance, transparency, and
operational readiness.
• Workload, Inventory Management, and Workforce Forecasting Mod-ule. Operational data, including test volumes, specimen timestamps,
reagent utilization, stafﬁng schedules, and TAT metrics, are analyzed
by two specialized agents. The Inventory Management Agent forecasts
assay-speciﬁc reagent demand and supports proactive inventory
planningbyintegratinghistoricalconsumptionpatternswithworkload
and
instrument-performance
data.
In
parallel,
the
Stafﬁng
Optimization Agent continuously performs laboratory operational
analytics (“laborlytics”) by integrating workload, stafﬁng, and
productivity data across laboratory sections. Beyond forecasting
stafﬁng requirements, the agent evaluates staff workload distribution,
overtime utilization, case complexity, testing productivity, instrument
utilization, queue lengths, TAT performance, and workload imbal-ances between laboratory sections. By identifying emerging stafﬁng
bottlenecks, inefﬁcient resource allocation, and potential workforce
strain, the agent provides data-driven recommendations for stafﬁng
optimization, shift planning, cross-coverage opportunities, and
operational improvement while allowing laboratory leadership to
balanceefﬁciencywithworkforcewell-beingandpatientcarepriorities.
Together, these agents enable anticipatory resource management and
operationalplanning. Allrecommendations remainrecommendation-only unless explicitly authorized within institutional workﬂows.
Actions with potential clinical, regulatory, or operational impact—
including stafﬁng modiﬁcations, inventory procurement, workﬂow
changes, or quality interventions—require explicit human approval
before execution. This staged autonomy allows the architecture to
support progressively higher levels of operational intelligence while
maintaining clear human accountability.
Although each module performs specialized monitoring, LabARIA
derives its intelligence from coordinated agent collaboration rather than
isolated decision-making. Monitoring agents exchange structured infor-mation through the Data Coordinator, while supervisory agents integrate
evidence, reconcile conﬂicting signals, estimate conﬁdence, and determine
when ﬁndings should be escalated to laboratory personnel. All recom-mendations include structured provenance records documenting the
underlying data sources, supporting evidence, agent outputs, decision cri-teria, and escalation triggers. Table 1 summarizes more details of the dif-ferent agents involved in LabARIA as we described above.
The intelligence beyond clinical laboratories
Our proposed LabARIA architecture illustrates how multidimensional
laboratory data streams can be integrated into a continuously reasoning,
agent-based system capable of monitoring quality, regulatory compliance,
and operational efﬁciency across the clinical laboratory operation process.
By continuously integrating patient, specimen, analytical, regulatory, and
operational data streams, LabARIA enables a transition from retrospective
quality assurance to proactive care support. Rather than identifying pro-blems only after they affect laboratory performance or patient care, the
system continuously synthesizes multidimensional signals to detect emer-ging workﬂow disruptions, analytical quality concerns, and capacity con-straints at an earlier stage. This enables laboratory personnel to intervene
proactively before small operational deviations propagate into downstream
clinical consequences.
Beyond improving laboratory operations, the same data streams also
provide real-time insight into patient demand, operational capacity, and
health-system performance. An intelligent laboratory therefore has the
potential to function as a real-time sensing layer for the broader healthcare
enterprise, informing operational planning and resource allocation far
beyond the laboratory itself.
A promising environment for agentic AI
A major barrier to deploying agentic AI in healthcare is the concern that
autonomous or semi-autonomous systems may introduce safety risks,
unpredictable behavior, and unclear accountability. Clinical laboratories
offer a relatively structured and controlled environment for medical agentic
AI because they already operate within mature frameworks of standardized
processes, integrated informatics platforms, strict escalation protocols, and
auditable data trails. At the same time, laboratory interpretation continues
to require professional judgment informed by individual’s biological var-iation,specimenquality,andclinicalcontext.Thesecharacteristicssupporta
human-supervised
model
in
which
agentic
AI
assists
laboratory
https://doi.org/10.1038/s44401-026-00163-3
Perspective
npj Health Systems | (2026) 3:103 
3

---

<!-- Page 4 -->

Table 1 | Technical speciﬁcations of the proposed LabARIA architecture
Module
Agent
Primary function
AI/Computational
paradigm
Operational
memory
Autonomy level
Human
approval
Validation
strategy
Key safety
mechanisms
Data inputs
Outputs/Actions
System-wide
Data
Coordinator
Agent
Secure data
retrieval, semantic
integration, inter-agent
communication
Deterministic
orchestration,
semantic routing,
API/SQL generation
(LLM-assisted
query planning
optional)
Persistent
metadata,
provenance
records,
access policies
Read-only
No
Integration
testing;
interface
validation
RBAC, least-privilege
access, provenance
logging, data-quality
validation
LIS, EHR,
middleware,
Clarity/Chronicles,
analyzers, stafﬁng
systems, inventory
databases
Structured data
delivery, semantic
mapping, provenance
tracking
Patient &
Specimen
Clinical Pattern
Monitoring
Agent
Integrates
specimen quality
and workﬂow
signals
LLM-assisted
reasoning and
multi-agent
orchestration
Short-term
operational
context
Recommendation only
Yes
Shadow
deployment;
prospective
monitoring
Conﬁdence
estimation, conﬂict
resolution, escalation
for low-conﬁdence
recommendations
Outputs from
downstream
monitoring agents
Prioritized alerts,
dashboard
summaries, anomaly
prioritization
Specimen
Quality
Monitoring
Agent
Monitor specimen
integrity
Rule engine +
statistical
monitoring + ML
classiﬁers
Historical
specimen
statistics
Read-only
No
Retrospective
validation
Rule-based
veriﬁcation;
uncertainty reporting
HIL indices,
specimen
rejection, clotting,
contamination
Flags abnormal
specimens; quality
alerts
Volume & TAT
Monitoring
Agent
Workﬂow
surveillance
Time-series
analytics + anomaly
detection
Historical
workﬂow
metrics
Read-only
No
Historical replay
Threshold validation;
missing-data
detection
Workﬂow
timestamps
Detect bottlenecks,
workload surges
QC &
Instrument
Performance
QA
Coordinator
Agent
Integrate QC
evidence across
laboratory
LLM-assisted
reasoning +
evidence
aggregation
Short-term
reasoning
context + QC
history
Recommendation only
Yes
Shadow
deployment
Cross-agent
evidence
reconciliation;
uncertainty
assessment
Internal
QC + PBRTQC
outputs
Laboratory-wide risk
assessment;
structured quality
recommendations
Internal QC
Monitoring
Agent
Conventional QC
surveillance
Statistical Process
Control (Westgard,
EWMA, CUSUM)
Longitudinal
QC history
Read-only
No
Established QC
validation
SPC rule veriﬁcation
QC measurements,
maintenance,
calibration
QC alerts; drift
detection
PBRTQC
Monitoring
Agent
Patient-based QC
surveillance
Statistical process
control + ML drift
detection
Longitudinal
patient
distributions
Read-only
No
Historical
validation by
analyte
Population stability
monitoring;
conﬁdence reporting
Patient results,
moving averages,
delta checks
Detect analytical drift
and instability
Regulatory
PT Agent
Longitudinal PT/
EQA monitoring
Statistical trend
analysis + rule-based reasoning
Historical PT/
EQA
performance
Recommendation only
Yes
Retrospective
benchmarking
Regulatory audit trail;
provenance
documentation
PT/EQA reports,
peer-group
statistics
Regulatory risk
assessment;
inspection readiness
Operations
Inventory
Management
Agent
Inventory
forecasting
Time-series
forecasting +
optimization
Historical
inventory
utilization
Recommendation only
Yes
Prospective
monitoring
Forecast uncertainty
estimation
Reagent
consumption,
workload, analyzer
status
Inventory
recommendations;
shortage alerts
Stafﬁng
Optimization
Agent
Workforce
planning and
labor analytics
Forecasting,
optimization, labor
analytics
Historical
stafﬁng,
workload,
productivity
Recommendation only
Yes
Historical
replay;
prospective
evaluation
Human review before
stafﬁng actions
Stafﬁng schedules,
workload, TAT,
productivity
metrics
Stafﬁng
recommendations;
workload balancing
Each agent is characterized not only by its operational function, but also by its computational paradigm, operational memory, level of autonomy, validation strategy, safety mechanisms, and human oversight requirements. Deterministic software services primarily support
secure data access, semantic integration, provenance tracking, and workﬂow orchestration; statistical process control and conventional machine-learning methods provide domain-speciﬁc monitoring and forecasting; and supervisory coordination agents may leverage
largelanguage modelsfor evidence synthesis, uncertainty assessment, andmulti-agent reasoning. Unless explicitly authorized withininstitutional workﬂows, all agents operate in read-onlyor recommendation-onlymodes, with operational decisions remaining under human
supervision.
https://doi.org/10.1038/s44401-026-00163-3
Perspective
npj Health Systems | (2026) 3:103 
4

---

<!-- Page 5 -->

professionals while consequential decisions remain subject to appropriate
human oversight.
Implementing LabARIA neverthesless presents substantial technical
and operational challenges. Modern clinical laboratories typically operate
heterogeneous information ecosystems composed of LIS, instrument mid-dleware, analyzer-speciﬁc software, enterprise EHR, stafﬁng systems,
inventory platforms, and quality-management applications that were not
originally designed for coordinated real-time reasoning. Integrating these
systems requires interoperable interfaces, semantic harmonization across
heterogeneous data models, reliable identity resolution, and consistent
provenance tracking to ensure that downstream agents operate on trust-worthy and contextually consistent information. Operational deployment
further requires low-latency data exchange, continuous monitoring of data
quality, resilient handling of missing or conﬂicting information, and
mechanisms for graceful degradation when upstream systems become
unavailable. In addition, maintaining an evolving multi-agent ecosystem
introducesnew operationalresponsibilities,includingagent version control,
performance monitoring, workﬂow validation following software updates,
cybersecurity monitoring, and ongoing governance of agent behavior.
Successful implementation therefore depends not only on advances in AI
algorithms but also on robust systems engineering, clinical informatics
infrastructure, and organizational readiness.
The combination of rich data, structured workﬂows, and measurable
outcomes makes clinical laboratories a particularly useful environment for
implementing and evaluating agentic AI systems. Initial deployment can
occur through tiered, human-supervised workﬂows focused on operational
and quality-management tasks. Examples include rerouting specimens to
underutilized analyzers, escalating subtle quality-control drift to laboratory
supervisors, identifying emerging transportation bottlenecks, or prioritizing
delayed specimens for review. Such recommendations can be evaluated
retrospectively, tested in shadow mode, and progressively integrated into
operations while maintaining human oversight. This staged deployment
strategy provides a practical pathway for developing trustworthy agentic AI
systems while minimizing immediate patient-facing risk. Table 2 sum-marized our proposed staged validation framework for LabARIA including
example acceptance criteria.
Beyond operational beneﬁts, the laboratory environment also provides
an opportunity to establish evaluation frameworks for healthcare agents
more broadly. Unlike many clinical outcomes that require weeks or months
to assess, laboratory operations generate continuous, high-frequency feed-back signals, which create a natural environment for iterative validation,
monitoring, and reﬁnement of agent behavior before extending similar
approaches into higher-risk clinical domains.
Governance, transparency and the provenance of logic
The successful deployment of agentic laboratory systems will ultimately
depend not only on technical performance but also on robust governance.
Transitioning from static predictive algorithms to dynamic multi-agent
systems requires rethinking traditional AI oversight frameworks. Conven-tional validation frameworks based primarily on prediction performance,
Table 2 | Proposed staged validation framework for LabARIA
Stage
Agent capability
Human role
Example acceptance criteria
1. Retrospective validation
Ofﬂine analysis
None
Prespeciﬁed task-performance targets met on
historical data (e.g., sensitivity, speciﬁcity, PPV/NPV,
AUROC, forecasting error, or calibration as
appropriate); performance maintained across
predeﬁned subgroups and time periods; 100% of
outputs traceable to source data and agent version.
2. Shadow deployment
Prospective recommendations not shown to users
None
≥99% successful execution of scheduled workﬂows;
≥95% of outputs returned within the predeﬁned latency
requirement; data completeness and consistency
above prespeciﬁed thresholds; zero unauthorized write
operations or production workﬂow disruptions;
prospective performance remains within the predeﬁned
tolerance of retrospective validation.
3. Recommendation-only
deployment
Recommendations visible to users
Humans approve all
actions
100% of consequential recommendations subject to
human review; false-alert and missed-event rates
remain below prespeciﬁed thresholds;
recommendation acceptance/override rates and review
time prospectively monitored; alert volume remains
below a predeﬁned burden threshold; zero serious
safety events attributable to the system; user
competency demonstrated through predeﬁned
training/assessment requirements.
4. Limited operational
automation
Reasoning agents remain recommendation-only;
selected predeﬁned, low-risk, reversible
recommendations may be executed through a
constrained deterministic workﬂow service
Human oversight
with override
capability
Only predeﬁned low-risk and reversible actions are
automated, such as rerouting specimens to
underutilized analyzers, prioritizing delayed specimens
for review, or updating operational work queues.
Automated actions achieve a predeﬁned execution-success rate (e.g., ≥99%); zero unauthorized actions
and zero serious safety events occur; a prospectively
deﬁned operational beneﬁt is demonstrated (e.g.,
improved TAT, workload balance, or resource
utilization) without deterioration in safety or quality
metrics; 100% of automated actions are logged,
auditable, and reversible where applicable.
5. Continuous monitoring
Ongoing production use
Human governance
Key performance, safety, human-factors, and
operational metrics remain within prospectively
speciﬁed control limits; predeﬁned drift thresholds
trigger investigation; predeﬁned safety or performance
thresholds trigger fallback/rollback; 100% of safety
events, overrides, and automated actions are logged;
governance review occurs at predeﬁned intervals.
https://doi.org/10.1038/s44401-026-00163-3
Perspective
npj Health Systems | (2026) 3:103 
5

---

<!-- Page 6 -->

such as sensitivity and speciﬁcity, are insufﬁcient for systems that con-tinuously interact and adapt across multiple operational domains17. Eva-luation should also consider operational performance (e.g., TAT, workﬂow
efﬁciency, and resource utilization), safety and quality (e.g., false alerts,
missed events, and quality-management indicators), human factors (e.g.,
automation bias, alert fatigue, trust calibration, recommendation accep-tance and override rates, time requiredfor oversight, and usercompetency),
and governance (e.g., audit completeness, provenance, and compliance).
Beyond technical validation, deployment of agentic laboratory systems
should align with existing laboratory quality-management frameworks,
including validation and veriﬁcation procedures, risk management, non-conformity management, and continuous quality improvement. The appro-priate regulatory pathway will depend on the system’s intended use, degree of
autonomy, and potential impact on patient care. Many monitoring and
decision-support functions may remain outside medical device regulation,
whereas agents that directly inﬂuence clinical decisions or automate opera-tional actions may require additional regulatory oversight. Consequently,
governance should evolve alongside increasing levels of system autonomy.
Agentic systems require provenance-aware architectures capable of
maintaining complete records of how recommendations are generated.
Every operational alert should include structured documentation of the
accessed data sources, supporting evidence, relevant intermediate outputs,
conﬁdence estimates, applicable decision rules or thresholds, and factors
triggering escalation. When multiple agents contribute to a recommenda-tion, the system should also document their respective inputs and outputs
and how conﬂicting evidence was resolved at the system level, enabling
transparent review, auditing, and regulatory oversight.
Such transparency serves multiple purposes. It supports regulatory
compliance, strengthens operational resilience and cybersecurity monitor-ing, facilitates retrospective investigation of system behavior, and builds
trust by enabling laboratory professionals to understand, evaluate, and
appropriately override AI-generated recommendations. Transparent pro-venance therefore becomes a prerequisite for meaningful human-AI col-laboration rather than a secondary technical feature.
Trustworthy deployment also requires lifecycle governance.Individual
agents should be independently versioned, validated, monitored, and
replaceable throughout their lifecycle. Performance degradation or unex-pected behavior should trigger predeﬁned rollback or fallback mechanisms
that preserve safe laboratory operation while allowing individual agents to
evolve without disrupting the broader system.
Toward human–AI partnership in the intelligent
laboratory
The ultimate objective of LabARIA is not to replace human expertise with
automation, but to augment it through intelligent coordination. Clinical
laboratories operate in environments where patient safety, regulatory
compliance, and professional accountability remain paramount. Decisions
regarding result interpretation, quality investigations, workﬂow modiﬁca-tions, and resource allocation require contextual understanding, institu-tional knowledge, and professional judgment that extend beyond the
capabilities of current AI systems. The challenge is therefore not whether
humans or AI should manage the laboratory, but how they can work
together most effectively.
In this vision, agentic AI functions as a digital teammate for laboratory
professionals. AI excels at continuously monitoring large numbers of
operational signals, identifying subtle patterns across fragmented systems,
and maintaining situational awareness at a scale beyond human capability.
Laboratory professionals contribute contextual reasoning, communication,
prioritization, ethical judgment, and accountability. Effective collaboration
therefore depends on transparent recommendations, calibrated conﬁdence
estimates, meaningful human oversight, and sufﬁcient authority for labor-atorians to accept, modify, or reject AI-generated recommendations.
Human–AI collaboration also introduces human-factors risks that
require explicit management. Automation bias may lead users to over-rely
on agent recommendations, whereas excessive or poorly prioritized
notiﬁcations may contribute to alert fatigue. Effective deployment therefore
requires deliberate trust calibration, supported by transparent evidence and
provenance,appropriately calibrated conﬁdence estimates,tiered alerts, and
monitoring of recommendation acceptance and override patterns. Mean-ingful human oversight also requires adequate time and competency:
laboratory personnel responsible for reviewing agent-generated ﬁndings
should receive role-speciﬁc training, understand system limitations and
escalation procedures, and have sufﬁcient time to evaluate consequential
recommendations rather than functioning as nominal approvers.
As routine monitoring becomes increasingly automated, the role of
laboratorians is expected to evolve from information gathering toward
exception management, operational oversight, and continuous quality
improvement. Rather than manually integrating information from multiple
sources and quality reports, laboratory leaders can interact with a con-tinuously updated operational intelligence layerthat synthesizes laboratory-wide information and highlights actionable ﬁndings requiring human
judgment.
More broadly, the intelligent laboratory may represent one of the ﬁrst
practical healthcare environments in whichhumans and agentic AI systems
operate as integrated partners. By embedding AI with a critical diagnostic
infrastructure, laboratory medicine can establish a practical model for
trustworthy human–AI collaboration that may ultimately inform broader
healthcare delivery. The future intelligent laboratory will therefore be
deﬁned not by autonomous AI or human expertise alone, but by their
complementary partnership in delivering safer, more efﬁcient, and more
reliable patient care.
Conclusions
Laboratory medicine is well positioned for the implementation and eva-luationofforagenticAIbecauseitsworkﬂowsalreadyoperateonrule-based
decision trees, standardized data formats, and well-deﬁned action triggers,
precisely the conditions under which AI agents perform best. It combines
highly standardized operational workﬂows with clinically contextual
interpretation, making it well suited for human-supervised agentic AI.
AgenticAIhasthepotentialtoreduceTATandoperationalerrors,although
prospective implementation studies will be required to quantify these
beneﬁts. Every AI-initiated action produces a traceable artifact, providing
robust audit trails. Laboratory medicine already has decades of experience
with rules engines and middleware, thus agentic AI represents an evolution
of existing infrastructure rather than a disruption, lowering the adoption
barrier considerably. Realizing this vision will require not only technical
advances but also sustained investment in workforce training, governance,
and human-AI collaboration.
Data availability
No datasets were generated or analysed during the current study.
Received: 12 July 2026; Accepted: 3 October 2026;
References
1.
Forsman, R. W. Why is the laboratory an afterthought for managed
care organizations? Clin. Chem. 42, 813–816 (1996).
2.
Hallworth, M. J. The ‘70% claim’: what is the evidence base? Ann.
Clin. Biochem. 48, 487–488 (2011).
3.
Plebani, M. & Lippi, G. Improving diagnosis and reducing diagnostic
errors: the next frontier of laboratory medicine. Clin. Chem. Lab. Med.
54, 1117–1118 (2016).
4.
Singhal, K. et al. Toward expert-level medical questionanswering with
large language models. Nat. Med. 31, 943–950 (2025).
5.
Wang,X. et al. A pathologyfoundation modelfor cancer diagnosis and
prognosis prediction. Nature 634, 970–978 (2024).
6.
Yang, H. S. et al. Implementation of AI systems in the clinical
laboratory: insights from an expert survey and recommendations for
best practice. Clin. Chem. Lab. Med. 64, 1513–1526 (2026).
https://doi.org/10.1038/s44401-026-00163-3
Perspective
npj Health Systems | (2026) 3:103 
6

---

<!-- Page 7 -->

7.
Farrell, C. J. et al. A Machine Learning Model for the Routine Detection
of “Wrong Blood in Complete Blood Count Tube” Errors. Clin. Chem.
69, 1031–1037 (2023).
8.
Luo, Y. et al. Using Machine Learning to Predict Laboratory Test
Results. Am. J. Clin. Pathol. 145, 778–788 (2016).
9.
Chabrun, F. et al. Achieving Expert-Level Interpretation of Serum
Protein Electrophoresis through Deep Learning Driven by Human
Reasoning. Clin. Chem. 67, 1406–1414 (2021).
10. Yang, H. S. et al. Generalizability of a Machine Learning Model for
Improving Utilization of Parathyroid Hormone-Related Peptide Testing
across Multiple Clinical Centers. Clin. Chem. 69, 1260–1269 (2023).
11. Bedi, S. et al. The optimization paradox in clinical AI multi-agent
systems. Preprint at arXiv. https://arxiv.org/abs/2506.06574 (2025).
12. Moritz, M., Topol, E. & Rajpurkar, P. Coordinated AI agents for
advancing healthcare. Nat. Biomed. Eng. 9, 432–438 (2025).
13. Sharma, D. et al. Reimagining psychiatric care with agentic AI: promise,
challenges, and a roadmap forward. NPJ Digit. Med. 9, 252 (2026).
14. Wang, L. et al. A survey on large language model based autonomous
agents. Front. Comput. Sci. 18, 186345 (2024).
15. Wu,Q.etal.Autogen:Enablingnext-genLLMapplicationsviamulti-agent
conversations. In Proceedings of the First Conference on Language
Modeling. https://openreview.net/pdf?id=BAakY1hNKS (2024).
16. Epic Systems Corporation. (n.d.) Epic on FHIR developer
documentation. https://fhir.epic.com/ [Accessed on June 6 2026].
17. Taylor, R. A. AI agents, automaticity, and value alignment in health
care. NEJM AI 2, Alp2401165 (2025).
Author contributions
H.S.Y.: conceptualization, investigation, writing-original draft, visualization.
W.P.: methodology, investigation, writing—reviewand editing, visualization.
M.M.C.: writing—review and editing. P.F.: writing—review and editing. F.W.:
conceptualization, supervision, writing—review and editing.
Competing interests
The authors declare no competing interests.
Additional information
Correspondence and requests for materials should be addressed to
He S. Yang or Fei Wang.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral withregardtojurisdictional
claims in published maps and institutional afﬁliations.
Open Access This article is licensed under a Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License,
which permits any non-commercial use, sharing, distribution and
reproduction in any medium or format, as long as you give appropriate
credit to the original author(s) and the source, provide a link to the Creative
Commons licence, and indicate if you modiﬁed the licensed material. You
do not have permission under this licence to share adapted material
derived from this article or parts of it. The images or other third party
material in this article are included in the article's Creative Commons
licence, unless indicated otherwise in a credit line to the material. If material
isnot includedin thearticle's CreativeCommons licenceandyour intended
use is not permitted by statutory regulation or exceeds the permitted use,
you will need to obtain permission directly from the copyright holder. To
view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/.
© The Author(s) 2026
https://doi.org/10.1038/s44401-026-00163-3
Perspective
npj Health Systems | (2026) 3:103 
7

---
