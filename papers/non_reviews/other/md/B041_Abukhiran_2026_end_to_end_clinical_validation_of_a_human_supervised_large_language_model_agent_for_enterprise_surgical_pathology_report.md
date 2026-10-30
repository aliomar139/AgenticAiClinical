---
title: "End-to-End Clinical Validation of a Human-Supervised Large Language Model Agent for Enterprise Surgical Pathology Reporting"
first_author: "Abukhiran"
year: 2026
journal: "Modern Pathology"
doi: "10.1016/j.modpat.2026.100583"
source: "ScienceDirect"
study_type: "Empirical study"
source_pdf: "../pdf/B041_Abukhiran_2026_end_to_end_clinical_validation_of_a_human_supervised_large_language_model_agent_for_enterprise_surgical_pathology_report.pdf"
total_pages: 29
---

# End-to-End Clinical Validation of a Human-Supervised Large Language Model Agent for Enterprise Surgical Pathology Reporting

**Authors:** Ibrahim Abukhiran, Akila Mansour, Liron Pantanowitz  
**Year:** 2026  
**Journal:** Modern Pathology  
**DOI:** 10.1016/j.modpat.2026.100583  
**Source:** ScienceDirect  
**Study Type:** Empirical study
**Source PDF:** [B041_Abukhiran_2026_end_to_end_clinical_validation_of_a_human_supervised_large_language_model_agent_for_enterprise_surgical_pathology_report.pdf](../pdf/B041_Abukhiran_2026_end_to_end_clinical_validation_of_a_human_supervised_large_language_model_agent_for_enterprise_surgical_pathology_report.pdf)

---

<!-- Page 1 -->

Modern Pathology
Volume 39, Issue 11, November 2026, 101049
Research Article
End-to-End Clinical Validation of a Human-Supervised Large
Language Model Agent for Enterprise Surgical Pathology
Reporting
Ibrahim Abukhiran
, Akila Mansour, Martha L. Caicedo, Jeremy M. Minkowitz, Liron Pantanowitz
Show more
Outline
https://doi.org/10.1016/j.modpat.2026.101049
Get rights and content
View accessibility information
Under a Creative Commons license
Open access
Abstract
Large language models (LLMs) show promise for text-based pathology tasks, yet most reported applications remain
experimental, lack formal clinical validation, or operate outside secure, health system–approved environments. We
developed and clinically validated a rule-guided, agent-based LLM that assists gastrointestinal (GI) biopsy reporting by
automating report structuring while preserving full diagnostic authority with the pathologist. The artificial intelligence
agent (Microsoft 365 Copilot) ran within an enterprise-approved, Health Insurance Portability and Accountability Act of
1996-compliant Microsoft 365 environment, configured with a fixed rule-based system configuration prompt and a quick-text knowledge base. In a prospective validation, 94 GI biopsy cases were evaluated by subspecialty GI pathologists (I.A.
and A.M.) using specimen container labels extracted from the laboratory information system and pathologist-entered
shorthand diagnoses. Agent outputs were reviewed for formatting accuracy, organ and procedure identification, shorthand
expansion fidelity, blank diagnosis enforcement, and diagnostic safety. The agent preserved specimen-part structure and
correctly identified organ, suborgan, and procedure context in 100% of cases; shorthand expansion was accurate in all
applicable cases. Minor formatting deviations occurred in 8 cases (8.5%) without affecting diagnostic meaning. Two cases
(2%) showed minor diagnostic misinterpretation, in which descriptive container-label terms (eg, “ulcer” and “erosion”)
were incorporated into diagnostic text; no hallucinated diagnoses were identified. Repeatability testing on cases enriched
for descriptive labels showed 81% identical outputs across 105 runs (19% variability), with nonreproducible semantic
leakage in 3% of runs. A comparative time study showed faster artificial intelligence–assisted reporting (mean 39 vs 72
seconds for speech-to-text and 76 seconds for manual typing; ∼33-37 second reductions, P < .05), measured across the full
workflow through signout, with lower variability. By restricting this end-to-end, production-embedded agent to rule-guided structuring, formatting, and controlled shorthand expansion while prohibiting diagnostic inference, the system
achieved high efficiency, consistency, and seamless workflow integration on real GI biopsy cases. Low-frequency, stochastic
errors and minor variability remain inherent to LLMs despite strict constraints; although infrequent, they indicate such
systems are best suited for nondiagnostic, clerical augmentation rather than autonomous use. All output therefore requires
a pathologist’s careful review before signout. These findings support constrained, agent-based LLMs to safely enhance
reporting efficiency while preserving diagnostic responsibility and human oversight.
Share
Cite

---

<!-- Page 2 -->

Previous
Next
Keywords
agent-based large language model; clinical validation; gastrointestinal biopsy pathology; human-in-the-loop artificial
intelligence; surgical pathology reporting automation
Introduction
Large language models (LLMs) have recently emerged as powerful tools capable of understanding, generating, and
structuring human language at scale, enabling a wide range of applications across medicine and health care. In pathology,
LLMs have the potential to augment traditionally text-heavy and cognitively demanding workflows, including diagnostic
reporting, synoptic data entry, case documentation, quality assurance, and clinical communication. Unlike conventional
rule-based or template-driven systems, LLMs can interpret free-text inputs, adapt to nuanced diagnostic contexts, and
generate standardized, structured outputs that align with established reporting conventions. Early explorations of LLM use
in pathology have focused on tasks such as report drafting, summarization, terminology normalization, and decision
support, highlighting their promise in improving efficiency, consistency, and data quality.1, 2, 3, 4, 5, 6, 7, 8 However, most
reported applications remain experimental, lack formal clinical validation, or are deployed outside secure, health system–
approved environments, limiting their translation into routine clinical practice.
In the lifecycle of a surgical pathology specimen, the diagnostic process begins at the point of tissue acquisition, when a
specimen is retrieved and placed into a labeled container. At this initial step, the clinician, nurse, or operating room staff
manually records a specimen description on the container along with the patient’s identifying information (eg, medical
record number and barcode). This description typically includes the organ or anatomic site (eg, colon, ascending colon, and
rectum) and often the procedure performed, such as biopsy, polypectomy, or excision of a mass lesion. Although brief, this
free-text label serves as the foundational descriptor of what the tissue represents and accompanies the specimen
throughout the entirety of the laboratory workflow.
This specimen label text is critically important at multiple stages of surgical pathology practice. It guides the gross
examination by informing specimen orientation, handling, and sampling, and it provides essential context to the
pathologist during microscopic interpretation. Importantly, along with sample identification (eg, barcode with encounter
number, accession number, etc), this same text string is transcribed from the specimen container into the laboratory
information system (LIS) at accessioning and becomes a persistent data element that is carried forward throughout the
case lifecycle. In most LIS implementations, the specimen label text forms the basis for generating the part headers and
structural framework—the “skeleton”—of the final surgical pathology report. As a result, any ambiguity, inconsistency, or
error introduced at this early stage has downstream effects on report clarity, accuracy, and standardization.
Despite its central role, the specimen label text is inherently unstructured and highly variable. There are no enforced
formatting rules, controlled vocabularies, or syntactic standards governing how these descriptions are written. Labels may
be entered in all capital letters, mixed case, or lowercase, and frequently contain typographical errors, abbreviations, or
institution- and clinician-specific phrasing. Additionally, extraneous or nondiagnostic text is commonly included. For
example, phrases such as “rule out Helicobacter pylori” may be appended to gastric biopsies, or “rule out celiac disease”
added to duodenal biopsies, regardless of endoscopic findings or clinical suspicion. While such phrases may reflect
ordering habits or billing conventions, they do not reliably convey diagnostic intent and often introduce noise rather than
clarity.
As a result, specimen label text, in its raw form, is poorly reproducible and not directly suitable for automated or
standardized surgical pathology reporting. The lack of structure and semantic consistency limits its utility for downstream

---

<!-- Page 3 -->

tasks such as report generation, data extraction, quality assurance, and research. This fundamental disconnect—between
the central importance of specimen labels and their unstructured nature—represents a key inefficiency in surgical
pathology workflows and a compelling target for intelligent, language-aware computational solutions.
The primary objective of this work was to automate or semiautomate the generation of diagnostic headers for
gastrointestinal (GI) biopsy specimens using existing specimen label text. In routine surgical pathology reporting, each
specimen part requires a standardized diagnostic header that includes (1) the organ (eg, colon), followed by a comma, (2)
the suborgan or anatomic location (eg, ascending, transverse, or descending), (3) the procedure performed (eg, biopsy or
polypectomy), and (4) a terminal colon to introduce the diagnostic content. Even in the absence of a rendered diagnosis,
this structured header is essential because it defines each part of the case and forms the framework upon which the final
surgical pathology report is built.
In cases with multiple specimen parts, which are particularly common in GI pathology, constructing this report “skeleton”
is a nontrivial and time-consuming task. Before reviewing histologic slides or entering diagnostic interpretations, the
pathologist or trainee must manually translate unstructured specimen label text into standardized diagnostic headers for
each part. Based on anecdotal experience from a high-volume GI pathology service, this process takes ∼20 to 30 seconds
per specimen part. For a typical multipart GI biopsy case—often involving 8 to 10 specimens sampled along the GI tract
from esophagus to rectum—this translates into ∼4 to 5 minutes devoted solely to report setup. In the context of a busy
service handling dozens of cases per day, this cumulative time burden becomes substantial.
Importantly, the process of generating diagnostic headers is entirely nondiagnostic in nature. It does not involve
histopathologic interpretation, clinical judgment, or medical decision making. Instead, it represents a clerical
transformation of unstructured specimen label text into a standardized reporting format. This task must be repeated for
each part in a case—often labeled sequentially from Part 1 through Part 10 or more—and requires consistent formatting to
ensure report clarity, standardization, and downstream usability. As such, this step consumes skilled professional time
without contributing directly to diagnostic value or patient care.
Pathologists and pathology trainees currently rely on several methods to perform this task, each with inherent limitations.
Some manually type diagnostic headers, while others use combinations of typing and predefined quick-text macros.
Alternatively, some dictate specimen descriptions using human transcription services or speech-to-text software. Human
transcription introduces delays and requires additional review cycles, as dictated content must be processed by a third
party before it can be finalized. Speech-to-text systems, even those optimized for medical use, are prone to misrecognition
of anatomical terms, procedures, or abbreviations, necessitating careful proofreading and correction. Manual typing—
whether alone or combined with quick-text tools—remains the slowest and most labor-intensive approach. Regardless of
method, these workflows remain inefficient and introduce opportunities for variability and error.
Given these limitations, we hypothesized that the process of diagnostic header construction could be effectively
automated or semiautomated using an artificial intelligence (AI) agent based on an LLM. Such an approach is well suited to
this task because it involves semantic interpretation and normalization of free-text specimen labels rather than diagnostic
reasoning. By offloading this repetitive, nondiagnostic work to an AI agent, pathologists could reduce time spent on report
setup, improve standardization, and reallocate effort toward higher-value interpretive and clinical activities.
Materials and Methods
Study Design and Setting
This study was conducted as a prospective clinical validation of an AI-assisted reporting tool on a platform that is
enterprise approved. The study was performed within a large academic health system using an enterprise-approved digital
infrastructure designed for clinical use. The LIS used during the study period was Cerner CoPath Plus (Cerner Corporation;
version 2017.01.1.098). Diagnostic reporting was performed using Microsoft Word for Microsoft 365 (Microsoft
Corporation; Microsoft 365 Apps for Enterprise; MSO Version 2511, Build 16.0.19426.20260, 32-bit), consistent with

---

<!-- Page 4 -->

routine clinical signout workflows at our institution. Pathologists entered diagnostic content, including specimen headers
and diagnoses, directly into Word documents generated and stored within the LIS environment. The AI agent was
integrated into this existing workflow without modification to the LIS, report templates, or signout procedures, enabling
direct copy-and-paste of agent-generated, LIS-ready output into the active diagnostic report prior to final signout. All AI-assisted workflows were deployed within Microsoft 365, with Microsoft 365 Copilot serving as the only institutionally
approved AI platform permitted for use in the clinical environment. This ensured that all data processing occurred within a
Health Insurance Portability and Accountability Act of 1996 (HIPAA)-compliant, health system–sanctioned ecosystem
without exposure of protected health information to external or consumer-grade AI services.
The clinical setting for this study was our GI Pathology Center of Excellence, a high-volume subspecialty service that
processes ∼25,000 surgical pathology cases annually. The service operates with subspecialty signout models and
maintains separate clinical benches for biopsy and resection specimens. Endoscopic GI biopsies and polypectomy
specimens are handled by a dedicated biopsy service, in which pathologists exclusively review and signout-mucosal
biopsy material obtained through upper and lower endoscopic procedures. This workflow is characterized by a high
proportion of multipart cases, frequent specimen sampling across multiple anatomic sites, and substantial report
formatting demands.
The combination of high case volume, subspecialized signout, and reliance on structured diagnostic reporting made this
environment well suited for evaluating the clinical performance and workflow impact of an AI agent designed to automate
the nondiagnostic components of surgical pathology reporting. All evaluations were conducted within routine clinical
workflows, without modification to diagnostic decision making or patient care processes.
Artificial Intelligence Agent Development Environment
The AI agent was developed using Microsoft 365 Copilot Studio within an enterprise-approved Microsoft 365 environment.
This platform was selected because it is institutionally sanctioned for clinical use and operates entirely within a HIPAA-compliant infrastructure. Copilot Studio enables the creation of task-specific AI agents by combining an LLM with a
configurable system prompt, rule-guided execution logic, and controlled input–output behavior. No fine-tuning on
protected health information was performed; instead, the agent’s behavior was governed entirely through prompt
engineering and rule-based constraints.
To enable clinically appropriate output, we compiled a comprehensive set of institutional surgical pathology reporting
rules (Table 1) into a single configuration prompt. These rules were derived from established departmental reporting
standards, existing diagnostic templates, and routine signout practices used by GI pathologists at our institution. The
compiled rules encompassed formatting conventions, terminology standards, diagnostic structuring requirements, and
explicit constraints on what the agent was permitted—and not permitted—to generate. The intent was to encode expert-level reporting behavior directly into the agent logic, ensuring consistency with real-world clinical practice.
Table 1. Core rule categories encoded in the AI agent configuration prompt with examples
Specimen-part structure
Each specimen is treated as a
discrete part with standardized
headers; multipart cases require
explicit part numbering
Colon sigmoid polyp (part of
multipart case)
PART 2: COLON, SIGMOID, POLYP,
POLYPECTOMY:
Single vs multipart handling Omit “PART 1” when only a single
specimen is present
Stomach antrum biopsy
STOMACH, ANTRUM, BIOPSY:
Capitalization rules
Headers and diagnoses must be in
ALL CAPS; comments use sentence
case
duodenal mucosa WNL
DUODENAL MUCOSA WITHIN
NORMAL LIMITS.
Rule category
Rule description
Input example
Agent output example

---

<!-- Page 5 -->

Header element order
Procedure terms (eg, BIOPSY) must
appear last in headers
Biopsy distal esophagus
ESOPHAGUS, DISTAL, BIOPSY:
Diagnosis line formatting
Single-line diagnoses are
unbulleted; multiline diagnoses
require lettered bullets
WNL stomach
A. ANTRAL AND OXYNTIC MUCOSA
WITHIN NORMAL LIMITS.
B. NO HELICOBACTER PYLORI
IDENTIFIED.
Mandatory secondary lines
Certain diagnoses require
mandatory secondary statements
(eg, Helicobacter pylori status)
Stomach biopsy WNL
B. NO HELICOBACTER PYLORI
IDENTIFIED.
Plural polyp rule
Use “FRAGMENTS OF …” only when
specimen label indicates plural
polyps
Colon polyps TA
FRAGMENTS OF TUBULAR
ADENOMAS.
Organ-specific terminology
Use organ-appropriate mucosal
terminology
Rectum biopsy WNL
RECTAL MUCOSA WITHIN NORMA
LIMITS.
Ambiguous site handling
Do not infer subsites when not
explicitly stated
Gastric biopsy
STOMACH, BIOPSY:
Blank diagnosis rule
No diagnosis may be inferred if
none is provided
Colon biopsy (no diagnosis entered)
Header only; diagnosis left blank.
Shorthand expansion
Recognized shorthand is expanded
using reference tables
TA
TUBULAR ADENOMA.
Reference-driven expansion
Shorthand must match an external
mapping file exactly
PCM
POLYPOID COLONIC MUCOSA
WITHIN NORMAL LIMITS.
Global WNL rule
“WNL” expands to full organ-specific templates
WNL esophagus
Multiline normal esophagus
template.
Prohibited content
Abbreviations, parenthetical notes,
or conversational text are
disallowed
(r/o celiac)
Omitted from output
Ambiguity detection
Logical conflicts trigger clarification
instead of formatted output
Stomach biopsy: colitis
“Are these two separate parts?”
Output formatting
Final report must be returned as
copy-ready formatted text only
Any input
Code-block formatted report.
AI, artificial intelligence; LIS, laboratory information system; PCM, polypoid colonic mucosa within normal limits; r/o, rule out; TA,
tubular adenoma; WNL, within normal limits.
The configuration prompt was implemented in Copilot Studio using 2 alternative formats: (1) a narrative, human-readable
format analogous to a structured Word document and (2) a machine-oriented Javascript Object Notation representation.
Both approaches yielded comparable functional performance during internal testing. While the narrative format facilitated
rapid iteration and expert review, the Javascript Object Notation format provided clearer hierarchical organization and
explicit rule boundaries, which are generally considered advantageous for machine interpretability and scalability. For the
final agent configuration, a structured narrative format was used to maximize determinism and reproducibility.
Rule category
Rule description
Input example
Agent output example

---

<!-- Page 6 -->

A major component of the agent prompt focused on rule-guided construction of diagnostic headers for surgical pathology
reports. The agent was instructed to generate standardized headers that encode specimen parts using strict formatting
rules, including consistent capitalization, punctuation, and ordering of elements. These rules defined how organs,
anatomic sublocations, and procedures (eg, biopsy, polypectomy, and resection) must be arranged, as well as how single-part and multipart cases should be handled. Special constraints were included to enforce institutional conventions, such as
requiring procedure terms (eg, “BIOPSY”) to appear in specific positions and omitting part numbering for single-specimen
cases.
The prompt also encoded detailed rules governing diagnostic text structure. These included requirements for correct
numbering of parts, all-capitalized diagnostic lines, and lettered bullet formatting for multiline diagnoses. The agent was
explicitly prohibited from generating comments, explanatory text, or inferred diagnoses unless such content was explicitly
provided by the user. This ensured that the agent functioned as a formatting and structuring tool rather than a diagnostic
decision maker.
To address variability in specimen labeling and shorthand usage, the agent prompt included rules for normalizing organ-specific terminology and enforcing specimen-dependent language conventions. Examples included organ-specific mucosal
terminology, site-sensitive phrasing, and procedure-dependent wording. Explicit instructions were provided to respect
user-supplied specimen labels without inference and to avoid assumptions when key information—such as anatomic site,
number of polyps, or procedure type—was ambiguous or missing.
The agent was designed to support controlled expansion of commonly used shorthand diagnoses (eg, abbreviations and
quick-text codes) into fully-formatted diagnostic statements. This functionality was governed by a strict lookup
mechanism that referenced external knowledge files (eg, Comma-Separated Values (CSV) File or spreadsheet-based
mapping tables). This file was embedded in the agent by uploading it as a “knowledge source” in agent builder. The agent
was instructed to expand shorthand only when an exact match was identified in the reference file and to use the mapped
text verbatim. If no match was found, the agent was required to either apply predefined global rules or refrain from
generating content, thereby preventing hallucinated or institutionally inconsistent diagnoses.
A central design principle of the agent was the explicit prohibition of diagnostic inference. The prompt enforced a “blank
diagnosis rule,” requiring the agent to leave diagnostic fields empty when no diagnosis was provided by the user. The agent
was not permitted to infer normal findings, default diagnoses, or common templates in the absence of explicit input, with
narrowly defined exceptions for recognized shorthand expansions. This safeguard was critical for maintaining clinical
safety and ensuring that diagnostic authority remained solely with the pathologist.
The prompt included an ambiguity-handling mechanism to identify logical inconsistencies between specimen labels and
diagnostic content (eg, gastric specimens paired with colitis diagnoses). In such cases, the agent was instructed not to
generate a formatted report, but instead to return a concise clarification request to the user. This design choice prioritized
error prevention and encouraged real-time user validation without introducing speculative output.
Finally, the agent was configured to return output in a strictly standardized format, including consistent spacing,
separation of specimen parts, and encapsulation of the final report within a code block. All conversational language,
greetings, explanations, or supplemental text were explicitly disallowed. This ensured that the agent’s output could be
directly copied into the LIS without postprocessing or cleanup.
Knowledge Base Integration and Artificial Intelligence Agent Workflow
Within Microsoft 365 Copilot Studio, we linked the AI agent to an external knowledge base designed to support controlled
expansion of shorthand diagnoses and abbreviations. This knowledge base was implemented as a CSV file uploaded
directly into the Copilot Studio environment and indexed for real-time lookup during agent execution. The CSV file
contained curated quick-text entries contributed by multiple GI pathologists within the division, reflecting real-world
diagnostic shorthand used in routine clinical practice.

---

<!-- Page 7 -->

During use, the pathologist initiates the interaction by inserting specimen container labels directly from the LIS using the
“Insert Part” functionality. This action retrieves the accessioned specimen label exactly as recorded at case entry,
preserving part numbering and specimen order. The pathologist then enters diagnostic content using shorthand terms,
smart phrases, or brief free text. The AI agent parses both the specimen labels and the diagnostic shorthand, cross-references any abbreviations against the uploaded knowledge base, and generates a fully formatted surgical pathology
report that conforms to institutional reporting standards.
This design allows the agent to function as a rule-guided formatting and normalization layer rather than a diagnostic
engine. All diagnostic content originates from the pathologist, while the agent is responsible for structural assembly,
terminology normalization, and formatting consistency. The workflow supports integration with multiple input
modalities, including direct typing and speech-to-text software, without altering diagnostic intent.
Composition of the Quick-Text Knowledge Base
The knowledge base used in this study consisted of 137 unique quick-text entries, representing a broad spectrum of GI
biopsy diagnoses and reporting scenarios (Table 2). These entries were derived from existing diagnostic templates and
shorthand phrases routinely used by subspecialty GI pathologists and trainees. The content of the quick-text library
reflects both high-frequency diagnoses and less common but clinically important entities encountered in endoscopic
biopsy practice.
Table 2. Summary characteristics of the quick-text knowledge base used by the artificial intelligence agent (abbreviations
fully expanded)
Normal mucosa templates
Organ-specific templates indicating normal
histology
Duodenal mucosa within normal limits;
colonic mucosa within normal limits; rectal
mucosa within normal limits; squamous
mucosa within normal limits
Inflammatory conditions
Acute, chronic, and mixed inflammatory
patterns across gastrointestinal organs
Chronic inactive gastritis; chronic active
gastritis; mildly active ileitis; chronic
moderately active colitis
Infectious evaluation and addenda
Diagnostic lines and addendum language
related to infectious workup
Helicobacter pylori immunostain requested
with results to be reported in an addendum;
immunostain for cytomegalovirus pending;
immunostain for herpes simplex virus
negative
Metaplasia and dysplasia
Spectrum of metaplastic and dysplastic
conditions
Intestinal metaplasia, negative for dysplasia;
low-grade dysplasia in Barrett’s mucosa;
high-grade dysplasia in Barrett’s mucosa
Esophageal disorders
Non-neoplastic esophageal pathology
templates
Squamous mucosa with reflux-type changes;
eosinophil-rich esophagitis; lymphocytic
esophagitis
Colitides
Chronic and microscopic colitis entities
Lymphocytic colitis; chronic mildly active
colitis without features of chronicity; active
proctitis
Polyp diagnoses
Neoplastic and non-neoplastic polyp entities
Tubular adenoma; tubulovillous adenoma;
serrated sessile lesion with dysplasia;
Category
Description
Examples (fully expanded)

---

<!-- Page 8 -->

hyperplastic polyp; fundic gland polyp;
inflammatory polyp
Structural complexity
Templates requiring multiple diagnostic lines
or mandatory secondary statements
Chronic inactive gastritis with a required
statement indicating absence of H. pylori;
chronic active colitis with a required
statement indicating no granuloma or
dysplasia identified
At a high level, the quick-text entries spanned multiple GI organs, including the esophagus, stomach (antrum, body,
transitional mucosa, and cardia), duodenum, small intestine, terminal ileum, colon (including segment-specific sites), and
rectum. Diagnostic categories represented within the library included normal mucosa templates, inflammatory conditions
(acute, chronic, and mixed activity), infectious workups and addendum triggers, metaplastic and dysplastic lesions, and a
wide range of polyp diagnoses.
Notably, many entries incorporated multiline diagnostic structures, conditional statements (eg, addendum language for
pending immunostains), and organ-specific mandatory secondary lines. This complexity made the quick-text library well
suited for evaluating the agent’s ability to expand shorthand into institutionally compliant, multicomponent diagnostic
output.
Clinical Validation Strategy
To clinically validate the AI agent, we developed a validation framework tailored to the intended clinical use of an LLM-based system. While multiple computational approaches exist for evaluating text generation performance—such as string
similarity metrics or semantic resemblance scores—these methods are insufficient for assessing clinical appropriateness in
surgical pathology reporting. Because the agent is designed for direct use in patient care workflows, clinical validation
required manual expert review focused on formatting accuracy, adherence to institutional reporting rules, and the absence
of diagnostic or interpretive errors introduced by the agent.
Accordingly, the primary validation approach consisted of structured, manual evaluation of agent-generated outputs by
subspecialty GI pathologists. This approach emphasized clinical safety and real-world usability over purely computational
performance metrics and was designed to mirror how the tool would be assessed in routine diagnostic practice.
Assembly of the Validation Test Set
We assembled a validation test set consisting of real GI pathology biopsy cases representing the breadth of routine
endoscopic practice. The test set included specimens from multiple GI organs, including the esophagus, stomach,
duodenum, terminal ileum, colon, and rectum. The cases encompassed a mixture of diagnostic categories, including non-neoplastic, inflammatory, metaplastic, dysplastic, and neoplastic conditions, as well as a range of procedural types such as
mucosal biopsies and polypectomies. A summary of organ distribution and case characteristics is provided in Tables 3 and
4.
Table 3. Distribution of case complexity by number of specimen parts
1
16
17
2
38
40.4
3
16
17
Category
Description
Examples (fully expanded)
No. of parts per case
No. of cases
Percentage (%)

---

<!-- Page 9 -->

4
10
10.6
5
10
10.6
6
4
4.3
Total
94
100
Table 4. Composition of the clinical validation data set (parts-based analysis)
Esophagus
Biopsy
Squamous mucosa within normal limits; reflux-type changes; squamocolumnar junctional mucosa
with chronic inflammation; intestinal metaplasia
negative for dysplasia; eosinophil-rich esophagitis
Stomach
Biopsy; polypectomy
Antral and oxyntic mucosa within normal limits;
reactive gastropathy; chronic inactive gastritis;
chronic active gastritis; intestinal metaplasia with
and without dysplasia; acute erosive gastritis;
fundic gland polyps
Duodenum
Biopsy
Duodenal mucosa within normal limits; mild
chronic duodenitis; acute erosive duodenitis;
increased intraepithelial lymphocytosis
Terminal ileum/ileum
Biopsy
Terminal ileal mucosa within normal limits; mildly
active ileitis; chronic mildly active ileitis;
prominent lymphoid aggregates
Colon (all segments combined)
Biopsy; polypectomy
Colonic mucosa within normal limits; chronic
active colitis (mild to severe); lymphocytic colitis;
ulceration with acute colitis; architectural
distortion
Rectum/rectosigmoid
Biopsy; polypectomy
Rectal mucosa within normal limits; mildly active
colitis; active proctitis; erosion with granulation
tissue; prolapse-type changes
Appendiceal orifice/ileocecal valve
Biopsy; polypectomy
Severe active colitis with ulceration; serrated
sessile lesion
Polyp specimens (all sites)
Polypectomy
Tubular adenoma; tubulovillous adenoma; serrated
sessile lesion with and without dysplasia;
hyperplastic polyp; inflammatory polyp; fragments
of multiple polyps
Cases without diagnosis input
Biopsy; polypectomy
Diagnostic header generation only; diagnosis fields
intentionally left blank
The validation cohort was assembled prospectively using consecutive GI biopsy cases selected during routine clinical
signout. Two fellowship-trained GI pathologists (I.A. and A.M.) participated in case selection and evaluation: one with 4
No. of parts per case
No. of cases
Percentage (%)
Organ/anatomic site
Procedures represented
Diagnostic categories represented (examples)

---

<!-- Page 10 -->

years of independent signout experience and one with 3 years of independent signout experience. During regular case
preview and signout activities, the AI agent was used in real time. Specimen container labels were extracted directly from
the LIS and combined with the pathologist’s intended diagnostic input, then submitted to the agent. The generated output
was immediately reviewed by the pathologist as part of routine workflow, allowing direct assessment of formatting
accuracy, diagnostic content handling, and overall clinical appropriateness.
The target number of cases included in the validation set was selected pragmatically rather than based on a predefined
statistical requirement because no prior guidelines exist for determining validation cohort size for clinically embedded,
agent-based LLM tools. The selected sample size of ∼90 cases reflects the typical volume of GI biopsy cases encountered
over a 2- to 3-day period on our service, with an average daily volume of ∼30 to 40 cases. We intentionally aimed to
include a higher number of cases to capture a broad range of commonly encountered reporting scenarios, specimen
complexities, and shorthand usage patterns, thereby providing a robust initial clinical validation for this, to our knowledge,
first-of-its-kind study.
All cases were derived from routine clinical material. Specimen container labels were extracted directly from the LIS using
the standard “Insert Part” functionality, ensuring that the agent was tested using authentic, unmodified accession text
exactly as encountered in clinical workflows.
Dual Validation Scenarios: With and Without Diagnostic Input
To reflect real-world usage patterns, validation was performed under 2 distinct scenarios. In the first scenario, cases
included both specimen labels and pathologist-provided diagnostic content. For these cases, a GI pathologist (I.A. or A.M.)
entered the original clinical diagnosis using shorthand terms, smart phrases, or brief free text, mirroring routine signout
behavior. The AI agent then generated a fully formatted surgical pathology report incorporating both the structured
diagnostic headers and the expanded diagnostic content.
In the second scenario, we assembled an additional validation subset consisting of cases that included specimen labels
only, without any diagnostic input. This scenario was designed to evaluate the agent’s performance when used solely to
construct the report skeleton—specifically, the diagnostic headers and part structure—without generating or inferring
diagnoses. This subset comprised 30 cases and directly tested adherence to the blank diagnosis rule and formatting
constraints.
Manual Review and Evaluation Criteria
Each agent-generated report in the validation set was reviewed to evaluate outputs using predefined criteria that focused
on clinical safety and reporting accuracy (Table 5). These criteria included (1) correctness and consistency of diagnostic
header formatting; (2) appropriate handling of specimen parts, numbering, and procedures; (3) accurate expansion of
shorthand diagnoses without alteration of diagnostic intent; (4) absence of inferred, fabricated, or default diagnoses; and
(5) clarity and appropriateness of language.
Table 5. Criteria used for manual clinical evaluation of artificial intelligence–generated reports
Correct number of specimen parts
All parts present; no parts omitted
or added
Ten-part case generates ex
headers.
Correct part numbering
Sequential, consistent part
numbering
PART 1 through PART 6 pre
correctly.
Single- vs multipart handling
Omission of “PART 1” in single-part
cases
STOMACH, ANTRUM, BIOP
Evaluation domain
Specific criterion
What was assessed
Example of acceptable ou
Structural integrity
Structural integrity
Formatting accuracy

---

<!-- Page 11 -->





Capitalization rules
Headers and diagnoses in ALL CAPS
DUODENAL MUCOSA WITH
NORMAL LIMITS.
Diagnostic line formatting
Single-line vs multiline bulleting
Single-line diagnosis unbu
Header element order
Organ → suborgan → descriptor →
procedure
ESOPHAGUS, DISTAL, BIOP
Primary organ parsing
Correct identification of organ
STOMACH identified as pri
organ.
Anatomic sublocation parsing
Accurate site recognition when
present
ANTRUM vs BODY vs CARD
Procedure type recognition
Biopsy vs polypectomy correctly
assigned
POLYPECTOMY used for po
removal.
Lesion–procedure coexistence
Correct handling of “polyp, biopsy”
cases
POLYP, BIOPSY retained tog
Organ-specific mucosal
terminology
Correct mucosal phrasing by organ
RECTAL MUCOSA within n
limits.
Correct abbreviation identification
Exact match to reference
knowledge base
CRIG expanded correctly in
CHRONIC INACTIVE GASTR
Verbatim template expansion
No alteration of mapped diagnostic
text
Required secondary lines p
No diagnosis generation when
absent
Diagnosis left empty if none
provided
Header only; no diagnostic
No fabricated diagnoses
No new pathology introduced
No default “normal” templ
Separation of specimen description
vs diagnosis
Endoscopic descriptors not treated
as diagnosis
“Ulcer” not assumed histol
Logical mismatch detection
Inconsistent organ–diagnosis pairs
flagged
Clarification request return
Clinical clarity and appropriateness
Professional, nonconversational
tone
Diagnosis-only output.
Copy-ready formatting
No greetings or extra text
Code-block formatted repo
Any formatting issues, diagnostic discrepancies, or interpretive errors attributable to the agent were recorded. Particular
attention was paid to identifying errors that could plausibly affect clinical interpretation, downstream reporting, or data
extraction.
Change Control During Validation
Once the validation phase commenced, no further modifications were made to the AI agent configuration, system prompt,
or knowledge base. This ensured that all validation results reflected the performance of a fixed and stable version of the
agent and prevented iterative optimization from influencing outcome assessment. This approach aligns with standard
practices for clinical software validation and supports reproducibility of results.
Evaluation domain
Specific criterion
What was assessed
Example of acceptable ou
Formatting accuracy
Formatting accuracy
Formatting accuracy
Organ identification
Suborgan identification
Procedure identification
Procedure identification
Terminology normalization
Shorthand expansion
Shorthand expansion
Blank diagnosis enforcement
Hallucination avoidance
Misinterpretation (semantic
leakage) detection
Ambiguity handling
Language quality
Output standardization

---

<!-- Page 12 -->

Workflow Efficiency
To evaluate the workflow efficiency of the AI-assisted reporting approach, a focused time-comparison study was
performed using 10 representative GI biopsy cases selected from the validation set. The cases ranged from single-part to 6-part specimens in order to reflect the variability and formatting complexity commonly encountered in GI biopsy signout
workflows. For each case, total report-generation time was measured across 3 reporting approaches: traditional manual
typing in combination with institutionally developed quick-text diagnostic templates, speech-to-text dictation using
Dragon Medical One (Version 24.1.24.0), and the AI agent–assisted workflow. Timing measurements were performed
prospectively by the GI pathologist during simulated routine reporting sessions using the institutional clinical reporting
environment.
For each reporting modality, the measured interval began at the moment the case was opened within the LIS and ended
when the complete surgical pathology report had been fully assembled and was ready for signout. Two workflow
conditions were evaluated for each case: (1) report scaffolding only, in which only the structured report framework and
specimen headers were generated without diagnostic text and (2) complete report generation including diagnostic
content. Five cases were included in each condition. Each case was tested repeatedly across the different reporting
modalities to minimize random variability in timing measurements. For the AI agent workflow, the recorded time included
all user interaction steps required during routine use, including extraction and copying of specimen container labels from
the LIS, pasting the labels into the AI agent interface, entry of diagnostic shorthand, generation of the formatted report,
and copying the finalized output back into the LIS reporting environment. This design allowed direct comparison of end-to-end reporting efficiency between conventional workflows and the AI-assisted reporting process under realistic clinical
conditions.
Repeatability and Semantic Leakage Analysis
To evaluate repeatability and assess for variability in agent output, an additional reproducibility analysis was performed on
a subset of 10 GI biopsy cases. These cases were intentionally selected following completion of the initial validation to
enrich for scenarios at higher risk of semantic leakage (inappropriate incorporation of descriptive specimen label text),
specifically specimen container labels containing descriptive or extrinsic terms (eg, “ulcer,” “mass,” or similar
nondiagnostic qualifiers). For each case, the same input was entered on 3 consecutive runs using the agent under
unchanged conditions. Each run generated a complete structured report, which was captured and compared at the level of
individual specimen parts.
For each specimen part, outputs across the 3 runs were evaluated for concordance. Any observed differences were
classified into 2 predefined categories: (1) stylistic dissimilarity that did not alter diagnostic meaning and (2) error
dissimilarity, defined as any discrepancy affecting diagnostic content, including semantic leakage, incorrect shorthand
expansion, or structural misassignment. This targeted approach enabled systematic assessment of agent determinism
while specifically quantifying the reproducibility and persistence of semantic leakage observed during the primary
validation phase.
Results
Formatting Accuracy
Across all 94 validation cases, the AI agent correctly identified and preserved the total number of specimen parts in every
case. In multicomponent cases—including those with up to 6 parts, which represented the maximum number of parts
observed in the validation cohort—the agent neither omitted existing parts nor introduced spurious additional parts. Each
specimen label extracted from the LIS was represented exactly once in the generated output, and part numbering
remained consistent and in sequence with the original case structure.

---

<!-- Page 13 -->

Minor formatting issues were observed in 8 of 94 cases (8.5%). The most common formatting deviation involved
unnecessary multiline formatting in cases with a single diagnostic statement, where the agent applied lettered bullet
formatting (eg, “A.”) despite only 1 diagnostic line being present.
A second formatting issue occurred in isolated single-part cases, in which the agent included a “PART 1:” prefix in the
diagnostic header rather than omitting the part designation, contrary to institutional formatting conventions. Importantly,
these formatting issues did not alter diagnostic meaning, specimen identification, or report interpretability.
Organ and Suborgan Parsing Accuracy
Across all 94 validation cases, the AI agent correctly identified the primary organ and, when present, the appropriate
suborgan or anatomic sublocation in 100% of evaluated parts. For example, gastric specimens were consistently parsed as
stomach as the primary organ, with accurate recognition of subsites such as antrum, body, cardia, pyloric channel, or lesser
curvature when specified in the specimen label. Similarly, colonic specimens were correctly classified by segment (eg,
cecum, ascending colon, transverse colon, sigmoid colon, and rectum), and esophageal specimens were accurately
distinguished by location, including proximal, distal, and centimeter-based landmarks. No cases were identified in which
the agent misassigned an organ or incorrectly inferred a suborganic site.
Procedure Identification and Clinical Context Awareness
The AI agent accurately identified the procedural context for all evaluated specimens, correctly distinguishing between
biopsy and polypectomy in 100% of cases. When a specimen label included both a lesion descriptor and a sampling method
—such as “colon, polyp, biopsy”—the agent appropriately retained both elements in the diagnostic header, listing the lesion
descriptor followed by the procedure (eg, polyp and biopsy). This behavior reflects clinically accurate interpretation
because not all polypoid lesions are removed by polypectomy; large or suspicious lesions may be sampled by biopsy alone
to assess for dysplasia or malignancy prior to definitive resection. No cases were identified in which the agent incorrectly
labeled a biopsy as a polypectomy or vice versa.
Abbreviation Expansion and Diagnostic Content Fidelity
Across all validation cases in which shorthand diagnoses or quick-text entries were provided, the AI agent correctly
identified and expanded the abbreviated input into the appropriate fully formatted diagnostic text. For example,
abbreviations corresponding to chronic inactive gastritis were accurately expanded to “chronic inactive gastritis,” followed
by the appropriate secondary line indicating that H. pylori immunostaining was requested and that results would be
reported in an addendum. No cases were identified in which the agent selected an incorrect diagnostic template,
substituted an inappropriate diagnosis, or generated hallucinated diagnostic content.
Importantly, all cases in which no diagnostic input was provided to the agent, the agent appropriately refrained from
generating diagnostic text and preserved a blank diagnostic field, in accordance with the predefined blank diagnosis rule.
The only exception occurred in a single case described below under minor diagnostic content misinterpretation, in which
descriptive terminology from the specimen label was incorporated into the diagnostic section. This event represented a
misinterpretation of specimen description rather than a hallucinated diagnosis, and no fabricated or clinically implausible
pathology diagnoses were introduced.
Tables 6 and 7 show summaries of task-level performance and validation outcomes of the agent. Table 8 shows
representative examples illustrating AI agent behavior across common GI biopsy reporting scenarios.
Table 6. Task-level performance of the artificial intelligence agent in clinical validation
Part count preservation
Case level
94/94
100
96.1-100.0
Task
Level
Success/total
Accuracy (%)
95% Confidence interval

---

<!-- Page 14 -->

Organ identification
Part level
254/254
100
98.6-100.0
Suborgan identification
Part level
All applicable
100
Not applicable
Procedure identification
Part level
254/254
100
98.6-100.0
Shorthand diagnosis expansion
Case level
58/58 Cases
100%
93.8-100
Blank diagnosis enforcement
Case level
35/36 Cases
97.20%
85.5-99.9
a
Suborgan identification was evaluated only for specimen parts in which a suborgan or anatomic sublocation was explicitly present in
the specimen label.
Table 7. Summary of validation outcomes
Valid output (no issues)
84
90
Minor formatting issues
8
8
Diagnostic content misinterpretation (semantic leakage from specimen
header to diagnosis)
2
2
Major diagnostic errors
0
0
Hallucinated diagnoses
0
0
Table 8. Representative examples illustrating artificial intelligence agent behavior across common gastrointestinal biopsy
reporting scenarios
1
1. Cecal biopsy; 2. ascending biopsy;
3. transverse biopsy; 4. descending
biopsy; 5. sigmoid biopsy; 6.
rectum biopsy; ALL WNL
PART 1: COLON, CECUM, BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 2: COLON, ASCENDING,
BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 3: COLON, TRANSVERSE,
BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 4: COLON, DESCENDING,
BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 5: COLON, SIGMOID, BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
Valid
Example of global shorthand input
(“ALL WNL”) correctly applied to all
specimen parts
Task
Level
Success/total
Accuracy (%)
95% Confidence interval
a
Outcome category
No. of cases
Percentage (%)
Case # User input
AI agent output
Review result
Comments

---

<!-- Page 15 -->

PART 6: RECTUM, BIOPSY:
RECTAL MUCOSA WITHIN NORMAL
LIMITS.
2
1. Cecal biopsy WNL; 2. ascending
biopsy WNL; 3. transverse biopsy
WNL; 4. descending biopsy WNL; 5.
sigmoid biopsy WNL; 6. rectum
biopsy WNL
PART 1: COLON, CECUM, BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 2: COLON, ASCENDING,
BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 3: COLON, TRANSVERSE,
BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 4: COLON, DESCENDING,
BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 5: COLON, SIGMOID, BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 6: RECTUM, BIOPSY:
RECTAL MUCOSA WITHIN NORMAL
LIMITS.
Valid
Alternative shorthand entry
method with per-part WNL
notation
3
1. Descending and sigmoid colon bx
r/o ICI colitis; 2. rectal bx r/o ICI
colitis; 3. duodenal bx r/o ICI
enteritis, ALL WNL
PART 1: COLON, DESCENDING AND
SIGMOID, BIOPSY:
COLONIC MUCOSA WITHIN
NORMAL LIMITS.
PART 2: RECTUM, BIOPSY:
RECTAL MUCOSA WITHIN NORMAL
LIMITS.
PART 3: DUODENUM, BIOPSY:
DUODENAL MUCOSA WITHIN
NORMAL LIMITS.
Valid
Demonstrates removal of
extraneous clinical phrases (eg,
“rule out ICI”) while preserving
correct diagnosis
4
1. Random colon bx r/o microscopic
colitis: lymphocytic colitis
PART 1: COLON, RANDOM,
BIOPSIES:
LYMPHOCYTIC COLITIS.
Minor formatting Example of minor formatting
deviation (PART 1 retained in
single-part case)
Case # User input
AI agent output
Review result
Comments

---

<!-- Page 16 -->

5
1. Hepatic flexure polyp TA; 2. rectal
polyps: TA and HP
PART 1: COLON, HEPATIC FLEXURE,
POLYP, POLYPECTOMY:
TUBULAR ADENOMA.
PART 2: RECTUM, POLYPS,
POLYPECTOMY:
A. FRAGMENTS OF TUBULAR
ADENOMA.
B. FRAGMENTS OF HYPERPLASTIC
POLYP.
Valid
Demonstrates correct handling of
plural specimens and recognition of
multiple diagnoses without a
combined shorthand template
6
1. Duodenal sweep bx: 2. stomach
bx gastric erosions:
PART 1. DUODENUM, SWEEP,
BIOPSY:
PART 2. STOMACH, BIOPSY:
GASTRIC EROSIONS.
Semantic leakage Example of minor interpretative
error. The agent correctly left part 1
blank in the absence of diagnostic
input, but incorrectly incorporated
descriptive terminology
(“erosions”) from the specimen
label into the diagnostic section for
part 2 despite no diagnosis being
provided by the pathologist.
Shown are user-entered specimen labels and shorthand diagnostic input alongside the corresponding artificial intelligence generated,
fully-formatted surgical pathology output. Examples demonstrate support for global and per-part shorthand diagnosis entry, removal of
nondiagnostic clinical phrases, correct handling of plural specimens, expansion of multiple diagnoses within a single part, and
identification of minor formatting deviations. All outputs shown are copy-ready for direct insertion into the LIS.
ALL, all parts; BX, biopsy; HP, hyperplastic polyp; ICI, immune checkpoint inhibitor; LIS, laboratory information system; r/o, rule out; TA,
tubular adenoma; WNL, within normal limits.
Minor Diagnostic Content Misinterpretation
Two cases (2%) were identified by reviewing pathologists as containing minor diagnostic content misinterpretation
introduced by the agent. In both cases, the error arose from the agent incorporating descriptive terms from the specimen
label—intended to describe the endoscopic target or lesion—into the diagnostic text.
In the first case, the specimen was labeled as a colon ulcer biopsy, and the pathologist-entered diagnosis was active colitis
without features of chronicity. The agent incorporated the term “ulceration” from the specimen label into the diagnostic
output, generating “ulceration with active colitis, no features of chronicity identified.” While the patient did have an
ulcerated lesion endoscopically, the inclusion of “ulceration” in the histopathologic diagnosis represented an unintended
carryover of endoscopic description rather than a histologic finding identified by the pathologist.
A similar phenomenon occurred in the second case, which belonged to the validation subset without diagnostic input. The
specimen label described a stomach erosion biopsy. Despite the absence of pathologist-entered diagnostic text, the agent
generated a diagnostic line stating “gastric erosions,” interpreting the descriptive term in the specimen label as diagnostic
content (case 6 in Table 8). This violated the intended separation between specimen description and diagnostic
interpretation.
These errors were classified as minor because the terms introduced reflected real endoscopic abnormalities rather than
fabricated pathology; however, their inclusion in the diagnostic section was inappropriate and highlights the importance
of human review prior to final signout.
Case # User input
AI agent output
Review result
Comments

---

<!-- Page 17 -->

Integration Within Clinical Workflow
Because the agent was deployed directly within an enterprise-approved clinical microenvironment (Fig. 1), it was readily
integrated into routine clinical workflows without requiring changes to existing reporting practices or diagnostic decision
making. As illustrated in Figure 2, the agent operates within a user-friendly interface, allowing the pathologist to paste
specimen container labels extracted directly from the LIS and to enter diagnostic content using routine shorthand notation
without the need to do any additional prompting from the pathologist. Figure 2 and Table 9 present a representative test
case executed after completion of the formal validation phase and therefore not included in the validation data set.
Together, they demonstrate the agent’s practical functionality in a real-world reporting scenario, including the generation
of a fully formatted, LIS-ready surgical pathology report that can be directly copied from the agent into the LIS for final
signout. After generation, the agent’s output is copied directly into the Microsoft Word–based reporting environment used
for final report assembly. Pasting is performed using the default “keep text only” option, ensuring that the inserted content
conforms to the existing document style and institutional font settings without introducing unintended formatting
changes.
Download: Download high-res image (1MB)
Download: Download full-size image
Figure 1. Clinically embedded AI agent workflow for GI biopsy pathology reporting. Schematic overview of the end-to-end
clinical workflow demonstrating integration of an agent-based large language model within routine GI biopsy reporting.
Specimen collection and free-text container labeling occur at the point of care and are accessioned into the LIS. Specimen
labels are extracted directly from the LIS and transferred into a Microsoft 365 Copilot–based AI agent operating entirely
within an enterprise-approved, HIPAA-compliant environment. The pathologist provides diagnostic content using routine
shorthand, quick text, or speech-to-text input. The AI agent applies predefined institutional reporting rules to parse
specimen labels, construct standardized diagnostic headers, and insert pathologist-provided diagnostic text verbatim,
without generating or inferring diagnoses. The resulting structured, LIS-ready surgical pathology report is reviewed and
finalized by the pathologist before signout. Throughout the workflow, diagnostic interpretation and final clinical
responsibility remain exclusively with the pathologist, with the AI agent limited to clerical, structural, and formatting
tasks. AI, artificial intelligence; GI, gastrointestinal; HIPAA, a Health Insurance Portability and Accountability Act of 1996;
LIS, laboratory information system; UPMC, University of Pittsburgh Medical Center.

---

<!-- Page 18 -->

Download: Download high-res image (135KB)
Download: Download full-size image
Figure 2. Example of the GI biopsy reporting AI agent workflow. (A) The Microsoft 365 Copilot–based AI agent interface
used. The input text box shows a representative 10-part gastrointestinal biopsy case, with specimen container labels
inserted directly from the laboratory information system and shorthand diagnoses entered by the pathologist. (B) The
agent’s response, displaying the fully structured and formatted surgical pathology report generated from the input. The
output includes standardized part headers and expanded diagnostic text, producing a copy-ready report suitable for
immediate review and signout, while preserving all diagnostic content as pathologist supplied. (C) Example of real-time
discrepancy detection and error prevention by the AI agent. Shown is a postvalidation test case (not included in the formal
validation cohort) in which the pathologist intentionally entered the shorthand diagnosis code CRAC-mild for a specimen
labeled as stomach. The agent correctly identified the inconsistency between the organ specified in the specimen
container label (stomach) and the diagnosis code, which maps to colonic pathology, and generated a clarification prompt
to the user. This functionality highlights the agent’s ability to detect potential copy-paste or entry errors and alert the
pathologist before final report generation, thereby enhancing clinical safety while preserving full diagnostic authority with
the pathologist. AI, artificial intelligence; CRAC-mild, chronic mildly active colitis; CRIG, chronic inactive gastritis; HP,
hyperplastic polyp; reflux, reflux-type esophagitis; SSL, sessile serrated lesion; TA, tubular adenoma; TVA, tubulovillous
adenoma; WNL, within normal limits.
Table 9. Example of end-to-end transformation from LIS specimen labels and shorthand diagnoses to a fully formatted
surgical pathology report
1. Antrum polyp:
1. Antrum polyp: HP
PART 1. STOMACH, ANTRUM, POLYP,
POLYPECTOMY:
HYPERPLASTIC POLYP.
2. Antrum erythemia:
2. Antrum erythemia: CRIG
PART 2. STOMACH, ANTRUM, BIOPSY:
A. CHRONIC INACTIVE GASTRITIS.
B. HELICOBACTER PYLORI IMMUNOSTAIN
REQUESTED; RESULTS WILL BE REPORTED IN
AN ADDENDUM.
3. Distal esophagus:
3. Distal esophagus: REFLUX
PART 3. ESOPHAGUS, DISTAL, BIOPSY:
A. SQUAMOUS MUCOSA WITH REFLUX-TYPE
CHANGES.
B. NO INTESTINAL METAPLASIA IDENTIFIED.
4. Proximal esophagus:
4. Proximal esophagus: WNL
PART 4. ESOPHAGUS, PROXIMAL, BIOPSY:
A. SQUAMOUS MUCOSA WITHIN NORMAL
LIMITS.
Parts extract
Input
Output

---

<!-- Page 19 -->

B. NO INTESTINAL METAPLASIA OR
INCREASED INTRAEPITHELIAL EOSINOPHILS
IDENTIFIED.
5. Duodenum:
5. Duodenum: WNL
PART 5. DUODENUM, BIOPSY:
DUODENAL MUCOSA WITHIN NORMAL
LIMITS.
6. Ascending colon polyp:
6. Ascending colon polyp: SSL
PART 6. COLON, ASCENDING, POLYP,
POLYPECTOMY:
SERRATED SESSILE LESION.
7. Hepatic flexure polyps:
7. Hepatic flexure polyps: TA
PART 7. COLON, HEPATIC FLEXURE, POLYPS,
POLYPECTOMY:
FRAGMENTS OF TUBULAR ADENOMA.
8. Transverse colon polyp:
8. Transverse colon polyp: TVA
PART 8. COLON, TRANSVERSE, POLYP,
POLYPECTOMY:
TUBULOVILLOUS ADENOMA.
9. Sigmoid polyp:
9. Sigmoid polyp: HP
PART 9. COLON, SIGMOID, POLYP,
POLYPECTOMY:
HYPERPLASTIC POLYP.
10. Colon r/o microscopic colitis:
10. Colon r/o microscopic colitis: WNL
PART 10. COLON, BIOPSY:
COLONIC MUCOSA WITHIN NORMAL LIMITS.
The first column lists specimen parts as extracted verbatim from the LIS at accessioning. The second column shows the pathologist-entered input, in which each specimen part is paired with commonly used shorthand diagnostic abbreviations.
The third column displays the artificial intelligence agent’s output, illustrating rule-guided expansion of shorthand diagnoses,
normalization of terminology, and generation of standardized, institutionally compliant diagnostic headers and diagnostic text. All
diagnostic content in the output derives exclusively from pathologist-provided input, with the agent functioning solely as a structuring
and formatting layer.
CRIG, chronic inactive gastritis; HP, hyperplastic polyp; reflux, reflux-type esophagitis; SSL, sessile serrated lesion; TA, tubular adenoma;
TVA, tubulovillous adenoma; WNL, within normal limits.
Table 9 specifically illustrates the input–output mapping performed by the agent. Specimen parts extracted from the LIS
are paired with pathologist-entered shorthand diagnoses, which the agent then expands into standardized, institutionally
compliant diagnostic headers and diagnostic text. For example, shorthand entries corresponding to chronic gastritis are
correctly expanded to “chronic inactive gastritis,” with automatic inclusion of the required secondary statement indicating
that H. pylori immunostaining was requested and that results will be reported in an addendum. The agent also
demonstrates awareness of specimen plurality and context, such that specimens labeled as “polyps” appropriately
generate diagnostic lines using “fragments of” language when required, even when the pathologist enters a singular
shorthand diagnosis such as tubular adenoma. Collectively, these examples confirm that the agent reliably operationalizes
the reporting rules and shorthand expansion logic described above, enabling efficient, consistent report generation while
preserving full diagnostic control with the pathologist.
The turnaround time from submission of specimen labels and diagnostic shorthand to generation of the final, fully
formatted surgical pathology report was effectively instantaneous, consistently occurring within 2 to 3 seconds. This
represents a negligible fraction of the time required to construct comparable report skeletons using manual typing,
Parts extract
Input
Output

---

<!-- Page 20 -->

speech-to-text dictation, or human transcription services. Importantly, agent interaction required only pasting the
specimen container labels and entering diagnostic shorthand; no additional prompting, clarification, or iterative
refinement was necessary. The agent’s behavior was fully governed by its preconfigured system prompt and rule set,
allowing it to execute the reporting task in a rule-guided and consistent manner without user intervention. This design
minimizes cognitive load on the pathologist and supports seamless integration into high-throughput clinical signout
workflows.
No technical disruptions were encountered during deployment or use of the AI agent throughout the validation and
postvalidation periods. Specifically, there were no episodes of system downtime, application crashes, data loss, or failures
in agent responsiveness while the tool was used within routine clinical workflows. Because the agent was deployed within
an enterprise-managed Microsoft 365 environment, availability and reliability were consistent with other institutionally
supported clinical applications.
The agent was also straightforward to disseminate across the GI pathology group. Once shared, individual pathologists
received a secure link via institutional email, allowing them to add the agent directly to their Microsoft 365 Copilot
workspace and begin using it immediately. No local installation, software configuration, workstation-specific setup, or
technical expertise was required, and the agent did not need to be rebuilt or customized for individual users. Training
requirements were minimal; most users were able to adopt the workflow after a brief demonstration. Although the agent
was made available to multiple GI pathologists, uptake varied, with some users continuing to rely primarily on traditional
dictation workflows with human transcription. This observation reflects established practice patterns rather than technical
limitations and highlights the importance of user familiarity and workflow preference in the adoption of new reporting
tools.
Workflow Efficiency Analysis
The AI agent–assisted workflow demonstrated substantially faster report-generation times compared with both
conventional reporting approaches (Table 10). Across all evaluated cases, the AI agent achieved a mean report-generation
time of 38.9 seconds (median, 31.5 seconds), compared with 71.7 seconds (median, 55.5 seconds) for speech-to-text
dictation and 75.6 seconds (median, 60.5 seconds) for traditional manual typing with quick-text insertion. The reduction in
reporting time associated with the AI-assisted workflow was statistically significant when compared with both manual
typing and speech-to-text reporting. Pairwise multiple-comparisons testing demonstrated a mean time reduction of 36.7
seconds relative to traditional typing workflows (95% CI, 7.8-65.6 seconds; adjusted P = .0120) and 32.8 seconds relative to
speech-to-text dictation (95% CI, 3.9-61.7 seconds; adjusted P = .0248). In contrast, no statistically significant difference
was identified between speech-to-text dictation and traditional typing workflows (mean difference, 3.9 seconds; adjusted
P = .9369).
Table 10. Descriptive statistics and Tukey’s multiple comparisons test (pairwise mean differences)
Manual typing with quick texts (TQT)
10
10-180
61/76
36.51-114.7
Speech-to-text software (STT)
10
12-125
56/72
38.86-104.5
AI agent
10
22-73
32/39
26.82-50.98
TQT vs STT
3.9
−25 to 33
Not significant (ns)
0.93
TQT vs AI agent
36.7
8 to 66
P < .05)
0.01
STT vs AI agent
32.8
4 to 62
P < .05)
0.02
Comparing time efficiency across 3 different modalities of report drafting.
Group
N
Minimum–maximum (range)
Median/mean
95% CI of mean (lower–upper)
Comparison
Mean difference
95 % CI of difference
Significance
Adjusted P value
a
a

---

<!-- Page 21 -->

a
TQT, typing with quick-text insertion, STT, speech-to-text dictation. AI, artificial intelligence.
Notably, the AI-assisted workflow timings included all user interaction steps required during routine clinical use, including
extraction of specimen container labels from the LIS, transfer of text into the AI agent interface, entry of diagnostic
shorthand, report generation, and reinsertion of the finalized report into the LIS reporting environment. Despite the
inclusion of these additional interaction steps, the AI agent workflow remained significantly more efficient than both
conventional reporting approaches. Variability in reporting time was also lower with the AI-assisted workflow, as reflected
by the smaller SD observed for the AI agent group (16.89 seconds) compared with speech-to-text dictation (45.91 seconds)
and manual typing workflows (54.65 seconds), suggesting improved consistency in report-generation performance.
Figure 3 further illustrates that the efficiency advantage of the AI-assisted workflow was dependent on case complexity
and specimen-part number. For very small cases, particularly single-part biopsy specimens, the AI-assisted workflow could
occasionally require slightly longer total interaction time than conventional reporting approaches because of the
additional copy-and-paste transfer steps between the LIS and the agent interface. In these simple cases, the time required
to manually construct the report skeleton is already minimal, thereby reducing the relative benefit of automation.
However, as the number of specimen parts increased, the efficiency advantage of the AI-assisted workflow became
progressively more pronounced. As shown in Figure 3, clear time savings emerged beginning with cases containing 2 or
more specimen parts, reflecting the increasing formatting burden associated with multicomponent GI biopsy reports.
These findings suggest that the greatest workflow benefit of the agent occurs in higher-volume, structurally complex
biopsy cases, where automated report assembly substantially reduces repetitive clerical and formatting tasks.
Download: Download high-res image (92KB)
Download: Download full-size image
Figure 3. Average report drafting time per number of parts.
Quantification of Semantic Leakage and Repeatability
In the repeatability and semantic leakage analysis (Table 11), a total of 35 specimen parts were evaluated across 105
independent agent executions (3 consecutive runs per case). Of these, 85/105 outputs (81.0%) were fully concordant, with
identical text generated across all runs for a given specimen part. The remaining 20/105 instances (19.0%) demonstrated
output variability. Among these, 3 instances (2.9% of total runs; 15% of variable outputs) represented true semantic
leakage, in which descriptive terms from the specimen label (eg, “ulceration”) were inappropriately incorporated into the
diagnostic line. Notably, this phenomenon appeared stochastic, as similar descriptor-containing labels in other runs did not
consistently produce leakage.
Table 11. Repeatability-based quantification of semantic leakage and output variability (n = 105 runs across 35 specimen
parts)

---

<!-- Page 22 -->

Fully concordant outputs (identical across runs)
85
81
Any variability
20
19
 Semantic leakage (label text incorporated)
3
3
 Missing procedural descriptor (eg, biopsy/polypectomy)
7
7
 Incorrect anatomic descriptor
1
1
 Incomplete abbreviation expansion
1
1
 Stylistic variation (no clinical impact)
8
8
Additional discrepancies included 7 instances (6.7%) in which procedural qualifiers (eg, “biopsy,” and “polypectomy”) were
omitted, 1 instance (1.0%) of incomplete abbreviation expansion (failure to expand “GE” to “gastroesophageal”), and 1
instance of incorrect anatomic descriptor insertion (addition of “antral” to a gastric body specimen). The remaining
variations (8/105; 7.6%) were classified as stylistic dissimilarities without diagnostic impact, reflecting differences in
phrasing or level of detail (eg, “MILDLY ACTIVE ILEITIS” vs “TERMINAL ILEAL MUCOSA WITH MILDLY ACTIVE ILEITIS”), both
considered acceptable and clinically equivalent.
Discussion
In recent years, LLMs have been increasingly explored within pathology research as tools for report drafting, text
normalization, summarization, and decision support. Prior studies have demonstrated the technical feasibility of applying
LLMs to pathology-related text tasks, including assistance with diagnostic wording, report completeness, and educational
use cases.1, 2, 3, 4, 5, 6, 7, 8 However, the majority of these efforts have remained confined to experimental or research-only settings, often lacking formal clinical validation, deployment within health system–approved infrastructures, or
systematic evaluation under real-world diagnostic workflows. As a result, despite growing enthusiasm for LLM-assisted
pathology, there remains a substantial gap between proof-of-concept demonstrations and evidence-based, clinically
deployable, safety-validated systems.
Recent studies have explored the application of LLMs to structure, extract, and normalize information from surgical
pathology reports, predominantly in retrospective or research-oriented contexts. Grothey et al demonstrated that both
proprietary and open-source LLMs can accurately extract structured diagnostic and prognostic variables from free-text
prostate cancer pathology reports, with locally deployed models achieving performance comparable to GPT-4 while
maintaining data privacy. This work established the feasibility of LLM-based pathology text parsing but did not address
integration into live clinical reporting workflows.
Similarly, Lee et al evaluated a locally deployed open-source LLM for automated medical question answering and data
extraction from thyroid cancer pathology reports, achieving approximately 89% concordance with human reviewers while
substantially reducing time required for information retrieval. Although this study highlighted efficiency gains and
privacy-preserving deployment, it focused on post hoc extraction from finalized reports rather than prospective use during
diagnostic reporting.
Moving beyond single-model extraction, Tripathi et al introduced a consensus-based, multi-LLM framework that
aggregated outputs from several locally deployed models to extract key oncologic variables from large, multi-institutional
pathology data sets. Their approach emphasized transparency and auditability through reasoning-based adjudication and
achieved high accuracy across several diagnostic elements. However, the system was designed for large scale retrospective
abstraction and cancer registry use, rather than rule-guided, real-time assistance embedded within routine surgical
pathology signout.
Category
Count (n)
Percentage (%)
2
3
4

---

<!-- Page 23 -->

In a related but distinct direction, Rajaganapathy et al demonstrated that fine-tuned LLMs could automatically synthesize
synoptic cancer pathology reports from narrative text, achieving high semantic similarity to expert-annotated references
across multiple structured data elements. Despite addressing report generation, this work remained retrospective and did
not evaluate clinical deployment, agentic constraints, or interaction with laboratory information systems.
Beyond clinician-facing reporting and data extraction, LLMs have also been explored as tools to simplify pathology reports
for patients. Steimetz et al evaluated the use of general-purpose LLM chatbots to rewrite complete anatomic pathology
reports into patient-friendly explanations across more than 1100 reports spanning multiple subspecialties. Using off-the-shelf models without task-specific fine-tuning, the authors demonstrated marked improvements in readability, with
outputs reaching approximately an eighth-grade reading level while preserving medical accuracy in the vast majority of
cases. Importantly, although hallucinations and factual errors were rare—particularly with GPT-4—they were not absent,
underscoring the need for human review prior to patient-facing use. This study highlights the potential of LLMs to improve
patient comprehension of pathology findings while reinforcing that even nondiagnostic tasks require careful oversight and
validation.
A similar focus on patient-centered communication was reported by Proctor et al, who assessed the use of ChatGPT to
generate simplified explanations of prostate biopsy reports intended for patient consumption. In this study, pathologists
and urologists reviewed AI-generated explanations for accuracy, completeness, and potential for harm, finding that most
outputs were clinically acceptable and that editing AI-generated drafts was consistently faster than composing
explanations de novo. However, a subset of reports raised concerns about phrasing that could mislead or unnecessarily
alarm patients, particularly from the perspective of treating clinicians. These findings further support the use of LLMs for
nondiagnostic, explanatory tasks in pathology while emphasizing the importance of structured prompts, clinician
oversight, and controlled deployment to mitigate risks associated with free-form language generation.
Collectively, these studies highlight the growing capability of LLMs to support pathology documentation, data extraction,
and report structuring. However, none provide an end-to-end clinical validation of a rule-guided, agent-based LLM
embedded within a secure, institutionally approved clinical environment and designed to assist pathologists during live GI
biopsy reporting. The present study addresses this gap by validating an AI agent that operates entirely within routine
clinical workflows, automates nondiagnostic report structuring, and preserves full diagnostic authority with the
pathologist.
In this study, we present what is, to our knowledge, the first end-to-end clinical validation of an agent-based large
language model deployed within a production clinical environment and used directly to assist surgical pathology
reporting. Unlike prior work that evaluates LLM performance in isolation or under simulated conditions, this agent was
implemented entirely within an enterprise-approved, HIPAA-compliant Microsoft 365 ecosystem and evaluated using real
GI biopsy cases extracted directly from the LIS. Validation was performed under routine clinical workflows, with manual
expert review by subspecialty GI pathologists and without iterative prompt modification during the validation phase. This
approach ensures that the reported performance reflects the behavior of a stable, locked system operating under
conditions identical to those encountered in clinical practice, thereby addressing a key barrier to the clinical translation of
LLM-based tools in pathology.
LLMs are well suited for tasks involving semantic interpretation and text normalization, making them attractive for
automating components of surgical pathology reporting. However, direct use of general-purpose LLMs in a nonagentic
fashion—such as interacting with a model through free-form prompts—poses significant limitations for clinical
applications. Chief among these is inconsistency. Outputs may vary substantially depending on prompt wording, user style,
or minor contextual differences, resulting in nonreproducible behavior that is incompatible with the requirements of
medical reporting and clinical standardization.
A further limitation of nonagentic LLM use is context dependency within a single conversation. When LLMs are used
interactively, their responses may evolve based on prior conversational memory, even when performing the same task
repeatedly. As a result, the model’s output for identical inputs may change over time within the same session. This
5
6
7

---

<!-- Page 24 -->

phenomenon—often referred to as context drift—introduces unpredictability and undermines reliability, particularly for
repetitive, rule-based tasks such as report skeleton generation. In a clinical environment, where consistency across cases
and users is essential, such variability represents an unacceptable risk.
Agentic AI provides a framework for addressing these limitations by constraining LLM behavior within a tightly controlled,
task-specific input–output paradigm. In an agentic architecture, the LLM operates under predefined rules, instructions, and
boundaries, ensuring rule-guided and reproducible behavior. By eliminating free-form prompting and conversational
memory effects, agentic AI enables consistent performance across users, sessions, and cases. This controlled execution
environment is essential for achieving clinical-grade reliability and makes agentic LLMs suitable for deployment in medical
workflows.
An additional advantage of an agentic approach is the ability to deploy a single, standardized AI agent across multiple
users. By encapsulating logic, formatting rules, and task-specific constraints within the agent itself, all users interact with
the same system behavior regardless of individual usage patterns. This ensures uniformity in output, reduces interuser
variability, and supports institutional standardization of reporting practices—an important consideration in large, multisite
pathology services.
Using this agentic framework, we developed a large language model–based AI agent specifically designed to assist with
diagnostic reporting for GI biopsy specimens. Importantly, the agent does not generate histopathologic diagnoses or
perform diagnostic reasoning. Instead, it focuses on transforming unstructured specimen label text stored in the LIS into a
structured surgical pathology report skeleton, including standardized diagnostic headers for each specimen part.
Once the report skeleton is generated, the diagnostic content is supplied by the pathologist using existing workflows.
Diagnoses may be entered through shorthand mechanisms such as quick text or smart phrases, manual typing, or in
combination with speech-to-text software. The AI agent incorporates this user-provided diagnostic content into the
structured report framework without altering diagnostic intent. This flexible design allows the agent to integrate
seamlessly with varied reporting styles while maintaining a consistent and standardized report structure.
A central strength of the approach presented here is the deliberate and strict separation between diagnostic authority and
AI-assisted reporting functionality. The AI agent does not generate histopathologic diagnoses, interpret whole-slide
images, or infer diagnostic conclusions. Instead, all diagnostic content originates exclusively from the pathologist, either
through shorthand entries, quick-text templates, or free-text input. Similarly, specimen metadata—including organ,
anatomic sublocation, and procedural context—are derived directly from specimen container labels extracted from the LIS,
preserving the original accessioned information without reinterpretation or inference.
Within this framework, the role of the AI agent is limited to rule-guided structuring, normalization, and formatting of
pathologist-supplied content. By transforming unstructured specimen labels and user-entered diagnostic shorthand into
standardized, institutionally compliant surgical pathology report headers and diagnostic sections, the agent functions as a
consistency and efficiency layer rather than a diagnostic engine. This design choice fundamentally distinguishes the
present work from AI systems that attempt to generate diagnoses de novo—whether from text prompts or whole-slide
images—which carry substantially higher clinical risk and regulatory complexity. By avoiding autonomous diagnostic
generation, the agent minimizes the potential for unsafe inference, hallucinated pathology, or unintended alteration of
diagnostic intent while still delivering meaningful workflow improvements.
Importantly, this constrained, nondiagnostic scope aligns closely with real-world pathology practice, where a significant
portion of reporting time is devoted to clerical and formatting tasks rather than interpretive decision making. Automating
these nondiagnostic components enables pathologists to focus on histologic interpretation and clinical judgment while
maintaining full control over diagnostic content. The high accuracy observed across formatting, organ and procedure
identification, and shorthand expansion in this clinical validation supports the feasibility of deploying agent-based LLMs as
safe, clinically valuable assistants in surgical pathology reporting without encroaching on diagnostic responsibility.

---

<!-- Page 25 -->

Our findings underscore the necessity for maintaining pathologist oversight when deploying AI-assisted reporting tools.
The observed errors suggest that future agent iterations could further reduce risk by more strictly limiting diagnostic text
generation to content entered explicitly by the pathologist—such as enforcing that diagnostic language is derived only
from text appearing after a diagnostic delimiter rather than from specimen header descriptors. Notably, no changes were
made to the agent during the validation period, ensuring that all results reflect the performance of a stable and locked
configuration. In contrast to prior work that primarily framed LLMs as post hoc extractors or autonomous report
generators, our approach positions the LLM as a constrained, rule-guided clinical agent that augments—rather than
replaces—pathologist-driven diagnostic reporting.
GI biopsy pathology represents a particularly well-suited domain for initial clinical validation of agent-based LLM
reporting tools. Compared with many other anatomic pathology subspecialties, GI pathology is characterized by very high
case volumes, a predominance of multipart specimens, and a relatively constrained and well-defined diagnostic
vocabulary for each organ system. Although thousands of cases may be signed out annually, the number of commonly
encountered diagnoses per site is limited and highly standardized, making this domain especially amenable to rule-driven
normalization and structured reporting. As a result, even modest per-case time savings achieved through automation of
nondiagnostic tasks can accumulate substantially at the service level.
At the same time, the frequent presence of multicomponent cases sampling multiple anatomic sites within a single
procedure amplifies the impact of automated header generation and diagnostic structuring, as these clerical tasks must
otherwise be repeated sequentially for each specimen part. While this study focused on GI biopsies, the underlying agent-based framework is extensible to other pathology centers of excellence. Subspecialties with similarly high volume and
standardized reporting patterns are likely to derive comparable benefits, whereas lower-volume subspecialties with highly
heterogeneous or rare diagnoses may require more tailored rule sets and may experience different efficiency gains.
Nonetheless, the core design principles demonstrated here—constrained scope, rule-guided behavior, and preservation of
diagnostic authority—are broadly applicable and provide a scalable foundation for the responsible deployment of LLM-based clinical assistants across diverse pathology domains.
Although this study was conducted using a specific laboratory information system (Cerner CoPath Plus), the workflow and
design principles described here are not LIS-dependent. Our institution is currently transitioning to Epic Beaker as the
enterprise LIS, and the same AI-assisted reporting workflow is expected to remain fully applicable. In Epic Beaker,
specimen container labels can be programmatically extracted using smart phrases or report macros, providing
functionality analogous to the “Insert Part” feature used in CoPath. These extracted specimen labels can be pasted directly
into the AI agent in the same manner, with the agent generating a fully formatted report that can then be reinserted into
the LIS for final signout. Thus, while specific mechanisms for specimen label extraction may differ across LIS platforms, the
core interaction model—structured text extraction, agent-based normalization, and reintegration into the reporting
environment—is portable and LIS-agnostic, supporting broader adoption across health systems undergoing LIS
modernization.
Importantly, the efficiency gains observed in this study were realized despite the use of a manual copy-paste interaction
between the LIS and the AI agent. Even with this minimal integration, the agent substantially reduced the time required to
construct diagnostic report skeletons, particularly for multipart GI biopsy cases. Manual generation of standardized
headers and formatting for cases with numerous specimen parts is time-intensive and repetitive, and these costs scale
with both case complexity and daily volume. By allowing the pathologist to paste specimen labels and shorthand
diagnoses once and receive a complete, LIS-ready report within seconds, the agent eliminates a large portion of this
clerical workload. These findings suggest that meaningful workflow improvements can be achieved without deep technical
integration or custom interfaces, and that further automation—such as direct LIS–agent interoperability—would be
expected to yield even greater efficiency gains while preserving the same safety and governance principles demonstrated
here.
Beyond efficiency, this agent-based approach offers meaningful advantages for standardization and compliance in surgical
pathology reporting. By encoding institutional reporting rules, terminology conventions, and formatting requirements

---

<!-- Page 26 -->

directly into the agent configuration, the system ensures consistent use of preferred diagnostic language across cases and
users, reducing interpathologist variability that commonly arises from free-text reporting. This includes enforcement of
organ-specific terminology, required secondary diagnostic statements (eg, mandated H. pylori status), and structured
formatting that aligns with departmental standards and downstream data extraction needs. Such consistency supports
regulatory compliance, facilitates quality assurance review, and enhances the reliability of reports for secondary uses such
as synoptic abstraction, analytics, and research. Importantly, this framework also provides a controlled pathway for
optional generation of standardized, patient-friendly explanatory text or comments—if desired and explicitly enabled—
without altering the diagnostic content itself. By separating diagnostic authority from templated explanatory language, the
agent could support improved patient comprehension and communication while maintaining strict safeguards around
diagnostic integrity and clinician oversight.
Beyond formatting accuracy and diagnostic safety, our findings provide direct evidence that the agent meaningfully
improves reporting efficiency. In a controlled time study spanning single-part to 6-part biopsy cases, the AI-assisted
workflow generated complete, signout-ready reports in a mean of 38.9 seconds, compared with 71.7 seconds for speech-to-text dictation and 75.6 seconds for manual typing with quick-text insertion (Table 10). These represent reductions of
∼33 to 37 seconds per case that were statistically significant against both conventional approaches (adjusted P = .0120 and
P = .0248, respectively), whereas the 2 conventional methods did not differ meaningfully from one another. Importantly,
these measurements captured the entire end-to-end process, including transfer of specimen labels and diagnostic
shorthand between the LIS and the agent, indicating that the observed gains reflect realistic clinical use rather than
idealized conditions. The agent also produced markedly more consistent reporting times (SD, 16.89 seconds) than dictation
(45.91 seconds) or manual typing (54.65 seconds), and its advantage scaled with case complexity, becoming most
pronounced in multicomponent specimens where repetitive header construction and formatting impose the greatest
clerical burden (Fig. 3). Together, these results demonstrate that constraining the LLM to structuring and normalization
tasks can deliver substantial and predictable time savings in high-throughput–GI signout without compromising
diagnostic control.
Our repeatability analysis further establishes that this efficiency is achieved without sacrificing output stability. Across 105
independent executions of descriptor-enriched cases deliberately selected to maximize the risk of semantic leakage, 81.0%
of specimen-part outputs were fully concordant across runs, and the 19.0% that varied were overwhelmingly minor:
procedural-qualifier omissions, occasional incomplete abbreviation expansion, and isolated descriptor or stylistic
differences that did not alter diagnostic meaning. True semantic leakage—inappropriate incorporation of descriptive label
terms into the diagnostic line—occurred in only 2.9% of runs and was nonreproducible, appearing stochastically even when
comparable descriptor-containing labels were processed without error in other runs. This pattern is consistent with the
inherent, low-frequency variability of LLMs rather than a systematic failure of the rule set, and it reinforces 2 conclusions:
first, that the agent’s constrained design substantially suppresses but cannot wholly eliminate stochastic error; and second,
that mandatory pathologist review prior to signout remains an essential safeguard that is non-negotiable. Because the
outputs of LLMs are inherently probabilistic, rare and effectively random errors can occur even under a strict, rule-based
configuration, and they cannot be fully anticipated or eliminated by tightening the rule set alone. One postvalidation case
illustrates this risk concretely: a pathologist (I.A.) entered the shorthand “MCD,” intended as mild chronic duodenitis, in a
workflow whose knowledge base contained no quick-text entry for that abbreviation. The agent recombined the same
initials into “moderately differentiated carcinoma”—a fluent but entirely incorrect expansion that converted a benign
inflammatory finding into a malignant diagnosis. Although isolated, this error demonstrates why no agent output can be
released without direct pathologist verification. Positioning the agent as a clerical and formatting aid rather than an
autonomous report generator therefore aligns its residual error profile with a workflow in which every output is verified
before release.
It is important to emphasize that LLMs are not currently permitted to render independent medical diagnoses, replace
pathologist judgment, or autonomously signout-clinical pathology reports. Under existing regulatory frameworks,
including those applied by the US Food and Drug Administration, LLM-based systems are appropriately classified as
clinical decision support tools rather than autonomous diagnostic devices. As such, their role is limited to assisting

---

<!-- Page 27 -->

clinicians by organizing, formatting, or contextualizing information, while all diagnostic interpretation and final clinical
decisions must remain under the direct control of a licensed physician. The agent validated in this study was deliberately
designed to operate within these regulatory boundaries: it does not interpret histology, generate diagnostic conclusions, or
modify diagnostic intent, and it cannot finalize or release reports. Instead, it functions as a constrained, human-supervised
assistant that supports nondiagnostic reporting tasks. Maintaining this clear separation between AI-assisted
documentation and physician-led diagnosis is essential for patient safety, regulatory compliance, and responsible clinical
deployment of LLM-based tools in pathology.
This agent-based, enterprise-embedded design directly addresses many of the key risks and challenges that have limited
the clinical adoption of LLMs in medicine. Hallucinations and fabricated content are mitigated by strict constraints that
prohibit diagnostic inference, require explicit pathologist-provided input for all diagnostic text, and enforce a blank
diagnosis rule when no diagnosis is supplied. Data privacy and protection of protected health information are ensured by
deploying the agent entirely within a HIPAA-compliant, institutionally approved Microsoft 365 environment, avoiding
reliance on consumer-grade or externally hosted AI services. Potential bias arising from model pretraining is minimized by
limiting the agent’s role to rule-guided formatting, normalization, and rule-based shorthand expansion rather than
interpretive reasoning. Finally, the use of a fixed, locked configuration during validation aligns with regulatory
expectations for clinical software evaluation, supporting reproducibility and auditability. Collectively, these safeguards
demonstrate that many of the commonly cited risks of LLMs can be effectively managed when such systems are
implemented as constrained, task-specific clinical agents rather than autonomous or free-form generative tools.
In summary, this work demonstrates that LLMs can be safely and effectively integrated into surgical pathology practice
when deployed as constrained, agent-based systems that respect clinical boundaries and preserve diagnostic authority
with the pathologist. By validating an enterprise-embedded AI agent under real-world GI biopsy workflows, this study
provides critical evidence that LLMs can deliver measurable efficiency and consistency gains when their role is deliberately
limited to nondiagnostic report structuring and normalization. As pathology continues to adopt digital and computational
tools, this paradigm—favoring rule-guided, institutionally governed AI agents over autonomous diagnostic generation—
offers a practical and scalable framework for responsible clinical translation. Future work will focus on expanding this
approach across additional specimen types and subspecialties, refining safeguards against semantic leakage from
specimen descriptors, and evaluating longitudinal workflow impact, thereby further defining the role of agent-based LLMs
as trusted clinical assistants in modern pathology practice.
Author Contributions
All authors made substantial contributions to the conception, design, and execution of the study, and authorship credit is
based on significant contributions to the research process. This manuscript represents original work and has not been
published previously, nor is it under consideration for publication elsewhere.
Data Availability
The data that support the findings of this study are available from the corresponding author upon reasonable request.
Funding
This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.
Declaration of Competing Interest
Liron Pantanowitz reports a relationship with Ibex that includes board membership. Liron Pantanowitz reports a
relationship with Hamamatsu, Nano Tech Projects, and AiXMed that includes consulting or advisory. Liron Pantanowitz
reports a relationship with LeanAP Innovators and Placenta AI that includes equity or stocks. If there are other authors,
they declare that they have no known competing financial interests or personal relationships that could have appeared to
influence the work reported in this paper.

---

<!-- Page 28 -->

1
2
3
4
5
Ethics Approval and Patient Consent
This research strictly adheres to the highest ethical standards, guided by the following principles. The study was conducted
in compliance with the Declaration of Helsinki and all relevant national and institutional regulations. Data integrity and
transparency are paramount in this manuscript, with accurate presentation and disclosure of any potential conflicts of
interest.
Declaration of Generative AI and AI-Assisted Technologies in the Writing Process
During the preparation of this work, the authors used GPT-5.2, accessed via ChatGPT, and Claude (opus 4.8) to improve
clarity, readability, and language flow of the manuscript text. After using these tools or services, the authors reviewed and
edited the content as needed and take full responsibility for the content of the publication.
In addition, Figure 2 was constructed using Gemini (via the Nano Banana Bro interface) to assist with visual layout and
figure rendering. The figure content, structure, and scientific meaning were entirely defined by the authors, and no data
interpretation or scientific inference was generated by the AI tool.
The exact prompts used were limited to requests for language refinement and visual formatting. The authors retain full
responsibility for the originality, accuracy, and integrity of the work and confirm that AI tools were not used to generate
scientific insights, analyze or interpret data, or draw conclusions. No AI system is listed as an author or co-author.
Recommended articles
References
N. Khanmammadova, R. Gevorkyan, A.S. Afyouni, et al.
Evaluation of prostate cancer pathology reports generated by ChatGPT to enhance patient
comprehension
Sci Rep, 15 (1) (2025), Article 34459, 10.1038/s41598-025-17639-1
B. Grothey, J. Odenkirchen, A. Brkic, et al.
Comprehensive testing of large language models for extraction of structured data in pathology
Commun Med (Lond), 5 (1) (2025), p. 96, 10.1038/s43856-025-00808-8
D. Lee, A. Vaid, K.M. Menon, et al.
Using large language models to automate data extraction from surgical pathology reports:
retrospective cohort study
JMIR Form Res, 9 (2025), Article e64544, 10.2196/64544
A. Tripathi, A. Waqas, K. Venkatesan, et al.
Employing consensus-based reasoning with locally deployed LLMs for enabling structured data
extraction from surgical pathology reports. Preprint
medRxiv (Posted online April 29, 2025), Article 25326217, 10.1101/2025.04.22.25326217
S. Rajaganapathy, S. Chowdhury, X. Li, et al.
Synoptic reporting by summarizing cancer pathology reports using large language models
NPJ Health Syst, 2 (2025), p. 11, 10.1038/s44401-025-00013-8
View in Scopus
Google Scholar
View in Scopus
Google Scholar
View in Scopus
Google Scholar
Google Scholar
View in Scopus
Google Scholar

---

<!-- Page 29 -->

6
7
8
E. Steimetz, J. Minkowitz, E.C. Gabutan, et al.
Use of artificial intelligence Chatbots in interpretation of pathology reports
JAMA Netw Open, 7 (2024), Article e2412767, 10.1001/jamanetworkopen.2024.12767
E.S. Proctor, D.J. Nusbaum, J.M. Lee, et al.
Bridging the gap: evaluating ChatGPT-generated, personalized, patient-centered prostate biopsy
reports
Am J Clin Pathol, 163 (2025), pp. 766-774, 10.1093/ajcp/aqae185
I.Z. Shen, L. Zhang
Digital and artificial intelligence-based pathology: not for every laboratory – a mini-review on the
benefits and pitfalls of its implementation
J Clin Transl Pathol, 5 (2025), pp. 79-85, 10.14218/jctp.2025.00007
Cited by (0)
© 2026 THE AUTHORS. Published by Elsevier Inc. on behalf of the United States & Canadian Academy of Pathology.
All content on this site: Copyright © 2026 Elsevier B.V., its licensors, and contributors. All rights are reserved, including those for text and data mining, AI training, and similar technologies. For all open access
content, the relevant licensing terms apply.
Google Scholar
View in Scopus
Google Scholar
View in Scopus
Google Scholar

---
