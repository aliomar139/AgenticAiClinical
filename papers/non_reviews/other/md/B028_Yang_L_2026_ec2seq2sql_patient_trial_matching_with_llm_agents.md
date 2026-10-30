---
title: "EC2Seq2Sql: Patient-trial matching with LLM agents."
first_author: "Yang L"
year: 2026
doi: "10.1371/journal.pone.0341827"
pmid: "41678526"
pmcid: "PMC12900307"
study_type: "Empirical methods study"
source_pdf: "../pdf/B028_Yang_L_2026_ec2seq2sql_patient_trial_matching_with_llm_agents.pdf"
total_pages: 22
---

# EC2Seq2Sql: Patient-trial matching with LLM agents.

**Authors:** Yang L, Han Y, Liu L  
**Year:** 2026  
**Journal:** PLoS One  
**PMID:** 41678526  
**PMCID:** PMC12900307  
**DOI:** 10.1371/journal.pone.0341827  
**Source PDF:** [B028_Yang_L_2026_ec2seq2sql_patient_trial_matching_with_llm_agents.pdf](../pdf/B028_Yang_L_2026_ec2seq2sql_patient_trial_matching_with_llm_agents.pdf)

---

<!-- Page 1 -->

OPEN ACCESS
Citation: Yang L, Han Y, Liu L, Jiang X, Li
Y, Huang J, et al. (2026) EC2Seq2Sql:
Patient-trial matching with LLM agents.
PLoS One 21(2): e0341827. https://doi.
org/10.1371/journal.pone.0341827
Editor: Issa Atoum, Philadelphia
University, JORDAN
Received: June 17, 2025
Accepted: January 13, 2026
Published: February 12, 2026
Copyright: © 2026 Yang et al. This is an
open access article distributed under the
terms of the Creative Commons
Attribution License, which permits
unrestricted use, distribution, and
reproduction in any medium, provided the
original author and source are credited.
Data availability statement: The
benchmark eligibility-criteria dataset
derived from ClinicalTrials.gov is publicly
available and fully described in the paper.
It was released by the University of
Washington BioNLP group and can be
accessed from the clinical-trials-gov-data
RESEARCH ARTICLE
EC2Seq2Sql: Patient-trial matching with LLM
agents
Liu Yang1, Yongzhong Han1, Liang Liu2, Xiaoyan Jiang1,3, Ying Li4,
Jihan Huang5, Qianmin Su
 
 
1*
1 School of Electronic and Electrical Engineering, Shanghai University of Engineering Science, Shanghai,
China, 2 Clinical Research Unit, Institute of Clinical Science, Zhongshan Hospital, Fudan University,
Shanghai, China, 3 Leiden Institute of Advanced Computer Science, Leiden University, Leiden,
Netherlands, 4 Department of Hepatology Longhua Hospital, Shanghai University of Traditional Chinese
Medicine, Shanghai, China, 5 Center for Drug Clinical Research, Shanghai University of Traditional
Chinese Medicine, Shanghai, China
* suqm@sues.edu.cn
Abstract
Timely identification of patients who meet clinical trial eligibility criteria is a persistent
bottleneck in trial recruitment because the criteria are written in flexible natural lan-guage, while hospital EHRs are stored in structured schemas. To bridge this gap, we
propose EC2Seq2Sql, an end-to-end, two-stage framework that automatically con-verts narrative eligibility criteria into executable SQL queries for EHR-based patient
screening. In the first stage, a BART-based semantic parser transforms free-text trial
criteria into lightweight structured pattern sequences defined over seven common
clinical domains. In the second stage, an LLM-based agent, guided by system- and
human-designed prompts, grounds these structured patterns to the target database
schema and generates syntactically valid and logically coherent SQL statements. We
evaluated the framework on the ClinicalTrials.gov eligibility-criteria dataset and fur-ther validated it on a de-identified real-world hepatocellular carcinoma EHR cohort
from Zhongshan Hospital, Fudan University. The BART parser outperformed rep-resentative Seq2Seq baselines, achieving ROUGE_L 0.8067 and BLEU 0.8427,
while the SQL generation stage reached an exact-match accuracy of 0.84 and an
execution accuracy of 0.91 after SQL normalization. On the real-world cohort, the
generated queries achieved a clinical match accuracy of 0.88 after expert review,
indicating that the proposed pipeline can retrieve trial-eligible patients from opera-tional EHR data. These results suggest that EC2Seq2Sql can substantially reduce
manual screening effort and provide a reproducible path from narrative criteria to
database-level cohort identification, although broader multi-center validation and
ontology-based normalization will be needed for large-scale deployment.
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
1/ 22

---

<!-- Page 2 -->

repository: BioNLP U.
Clinical-trials-gov-data [Internet]. 2024
[cited 2025 Nov 8]. Available from: https://
github.com/uw-bionlp/clinical-trials-gov-data. The de-identified hospital EHR
cohort (41 hepatocellular carcinoma
cases) used for real-world validation is
owned by Zhongshan Hospital, Fudan
University, and cannot be shared publicly
due to institutional data-use, privacy, and
ethics restrictions. The data underlying
the results that use this hospital EHR
cohort are available from the Clinical
Research Project Registration Office,
Zhongshan Hospital, Fudan University
(Tel: +86-21-64041990-613796 ; Email:
13111230017@fudan.edu.cn) for qualified
researchers who meet the criteria for
access to confidential data and obtain the
required institutional approvals. The
authors do not have permission to
distribute these hospital EHR data
directly. All other relevant data are
contained within the paper and its
Supporting information files.
Funding: This research was supported by
the Shanghai Municipal Administration of
Traditional Chinese Medicine Clinical
Project (2020LP018).
Competing interests: The authors report
the following potential competing
interests: Ying Li acknowledges financial
assistance from the Shanghai Municipal
Administration of Traditional Chinese
Medicine Clinical Project (Grant No.
2020LP018). The other authors confirm
no known financial or personal
relationships that might have influenced
this study.
Introduction
Clinical trials are a cornerstone of modern medical research, providing the primary
evidence for evaluating the safety and efficacy of new drugs, treatments, and medical
devices [1]. Despite their scientific value, many trials are delayed or under-enrolled
due to patient recruitment bottlenecks: more than half of trials report recruitment-related delays, one-third of publicly funded trials require extended timelines, and
up to one quarter of cancer trials fail to reach their target sample size [2,3]. Man-ual screening of Electronic Health Records (EHRs) against trial criteria is time-consuming, labor-intensive, and susceptible to subjective bias, and recruitment costs
can account for over 30% of the total trial budget [4,5]. Therefore, there is a clear
need for automated, accurate, and scalable patient-screening strategies to improve
clinical trial efficiency.
Clinical trial eligibility criteria (EC) define the inclusion and exclusion conditions
under which a patient can participate in a study. EC are usually written in free-form
natural language by domain experts to ensure scientific rigor, ethical compliance,
and data validity [6,7]. In parallel, the widespread adoption of EHR systems has
created large, longitudinal, and multimodal clinical data repositories that theoreti-cally make automated trial matching feasible. However, a substantial gap remains
between narrative EC and structured EHR data [8]. EC often contain domain-specific
expressions, temporal constraints, and composite logical conditions, whereas EHR
databases organize diagnoses, procedures, laboratory tests, and medications into
heterogeneous, sometimes institution-specific schemas. As a result, accurately iden-tifying patients who satisfy the EC in real time remains a non-trivial task. In paral-lel with these developments, complementary lines of research have highlighted the
value of richer patient representations and attention-based deep models in clini-cal applications. Alanazi et al. integrated wearable sensor streams with EHR data
to construct more comprehensive longitudinal patient profiles for downstream deci-sion support, demonstrating how multimodal digital traces can enhance the qual-ity of electronic health records [9]. In the imaging domain, graph attention networks
and enhanced U-Net variants with multi-scale attention have achieved substantial
gains in lesion segmentation and classification, further illustrating the effectiveness of
attention mechanisms for modeling complex clinical signals [10,11].
To close this gap, an automated pipeline must (1) interpret natural-language
EC with sufficient semantic fidelity, (2) normalize them into a structured repre-sentation that is compatible with common clinical domains, and (3) generate exe-cutable database queries over EHR tables. Existing rule-based or template-based
approaches can support fixed sentence patterns, but they are difficult to generalize
to complex or evolving EC and require substantial manual engineering [5,12]. Recent
deep learning advances suggest that transformer-based models are well suited for
capturing long-range dependencies and clinical semantics, but they still need to be
grounded to the actual database schema to be clinically useful.
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
2/ 22

---

<!-- Page 3 -->

In this context, we propose EC2Seq2Sql, an end-to-end framework that integrates the semantic parsing capability of
the Bidirectional and Auto-Regressive Transformer (BART) model with an LLM-based agent to automatically transform
narrative EC into SQL queries executable on EHR databases. First, EC2Seq2Sql uses BART to perform semantic parsing
and converts unstructured EC text into lightweight, structured pattern sequences. These patterns are defined over seven
frequently used clinical domains—condition, procedure, observation, laboratory test, drug, gender, and age—so that most
common trial constraints can be captured in a uniform manner. Second, the structured patterns are passed to an agent
that is guided by system- and human-designed prompts to generate syntactically correct and logically coherent SQL state-ments. Finally, the generated SQL queries can be run directly on the target EHR database to retrieve candidate patients
who meet the trial conditions. By automating the full EC-to-SQL pipeline, the proposed method reduces manual workload,
improves screening consistency, and provides a technical foundation for intelligent clinical trial recruitment.
Related work
In early studies, rule-based and template-matching techniques were commonly employed to directly translate keywords
and logical statements from natural language into SQL queries. The EliXR model [13] primarily focuses on the seman-tic parsing and logical representation of clinical trial eligibility criteria. The EliXR-TIME model [14] employs a rule-based
approach to convert time-related eligibility criteria into SQL queries, enabling efficient querying within a database. This
approach is effective when the sentence structure is fixed; however, its applicability and performance diminish when the
eligibility criteria involve complex semantic expressions or variable structures.
The i2b2 platform [15,16] enables researchers to specify conditions (e.g., diagnoses, medications, laboratory results,
demographic information, etc.), with the platform dynamically generating SQL queries to identify patients who meet the
eligibility criteria within the EHR database. Although i2b2 offers a modular graphical interface, it still necessitates signifi-cant user involvement and logical understanding during query construction, which can pose a barrier, particularly for users
without a technical background. To facilitate query definition and execution for non-technical researchers, Leaf [17] pro-vides a user-friendly interface that dynamically transforms query parameters into SQL statements through interactive
actions. However, both platforms offer inadequate fine-grained support for handling complex temporal logic and advanced
constraints. In contrast, advanced NLP-based approaches demonstrate greater power and flexibility.
Criteria2Query [18] is a hybrid information-extraction framework integrating machine learning with rule-based methods.
It maps free-text eligibility criteria to a standardized semantic model and generates SQL queries compatible with clinical
databases such as the OMOP Common Data Model (CDM) [19]. Subsequent versions, including Criteria2Query 2.0 [20],
incorporated statistical learning and human–machine collaboration, allowing users to refine generated SQL queries.
Recent advancements in large language models (LLMs) have led to Criteria2Query 3.0 [21], which leverages GPT-4 for
concept extraction, SQL generation, and reasoning. This approach semi-automatically converts free-text eligibility cri-teria into executable clinical database queries. Recent work has also started to systematically validate LLM-generated,
executable queries against standardized clinical data models. For example, Lee et al. [22] evaluated LLM-based con-version of free-text eligibility criteria into OMOP CDM–compatible SQL and reported common failure modes such as hal-lucinated concepts and domain misassignment, highlighting the need for careful grounding and validation in real-world
deployments.
Beyond Criteria2Query, encoder–decoder neural architectures have been applied to Text-to-SQL tasks [23–27]. For
example, the sequence-to-sequence (Seq2Seq) model [25] employs a BiLSTM encoder to capture semantic features and
an attention-based decoder to generate SQL statements, while Pan et al. [26] adopted BERT–Transformer hybrids for
contextual understanding. More recently, agentic LLM-based Text-to-SQL frameworks have incorporated question routing,
schema selection, and explicit syntax/execution verification to improve execution accuracy [28].
In parallel with these neural Text-to-SQL studies, the rapid evolution of LLMs has further advanced the automation of
patient–trial matching and eligibility criteria interpretation. A recent scoping review further summarized emerging LLM
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
3/ 22

---

<!-- Page 4 -->

applications for patient–trial matching, and emphasized persistent challenges in generalizability, interpretability, and
grounding to real-world clinical data [29]. Jin et al. [30] introduced an LLM-driven framework in which patient profiles and
trial eligibility texts are jointly represented and ranked to retrieve candidate trials and perform (near) zero-shot patient–
trial matching. While effective in semantic retrieval, it lacks structured query generation and explicit linkage to database
schemas, limiting interpretability and reproducibility on real EHRs. Lee et al. [31] proposed CriteriaMapper, which normal-izes eligibility criteria and patient features via rule-based and embedding-assisted alignment. Although it improves termi-nology consistency, it depends on deterministic rules and does not support compositional SQL generation or execution-level evaluation. Ferber et al. [32] developed an end-to-end GPT-style pipeline for cohort identification across synthetic
EHR datasets; while demonstrating scalability, it omits grounding to real hospital databases and metrics such as execu-tion accuracy.
As summarized in Table 1, existing systems differ significantly in their methodological foundations and levels of
automation. Rule-based and interface-driven tools provide limited support for complex logic and require substantial user
involvement, while recent LLM-based approaches emphasize semantic matching but generally lack executable query
generation and validation on real-world EHR databases. These recent studies collectively underscore a growing trend
toward leveraging LLMs for clinical trial recruitment automation. Building upon this direction, the proposed EC2Seq2Sql
framework advances the field by introducing a two-stage architecture that combines transformer-based semantic parsing
(BART) with an LLM-driven agent for executable SQL generation. Unlike prior end-to-end models, EC2Seq2Sql explic-itly bridges natural-language criteria and structured database queries, enabling interpretability, full executability, and real-world validation on hospital EHR data.
Table 1. Comparison of representative systems for eligibility criteria interpretation and patient–trial matching.
Study
Approach Type
Core Functionality
Automation Level
Limitations
EliXR/EliXR-TIME [13,14]
Rule-based semantic parsing
Template-based EC
interpretation
Low
Limited generalization; struggles
with complex or variable
expressions
i2b2 [15]
Graphical interface + rule logic
User-driven construction of
logical patient cohort queries
Medium
Requires clinical reasoning by
user; weak temporal logic
support
Leaf [17]
Interactive query interface
Dynamic parameter-driven EHR
search through UI actions
Medium
Lacks automated semantic
parsing; insufficient for complex
eligibility constraints
Criteria2Query [18,20,21]
Hybrid IE + GPT-4 assisted
reasoning
EC normalization and
OMOP-compatible SQL
generation
Medium
Manual refinement often
required; execution correctness
not guaranteed
Text-to-SQL [25,28]
Encoder–decoder neural
architectures
Direct natural language to SQL
generation
Medium
Schema-sensitive; logical
consistency and SQL
correctness remain challenging
TrialGPT [30]
End-to-end LLM semantic
matching
Zero-shot patient–trial retrieval
and ranking
High
No SQL grounding; results
cannot be verified directly
against EHR databases
CriteriaMapper [31]
Rule + embedding-based
concept normalization
EC–patient semantic alignment
for cohort identification
Medium
No compositional reasoning or
SQL synthesis
LLM-based Matching [32]
End-to-end GPT-style inference
pipeline
Matching performed on
synthetic EHR datasets
High
Not evaluated on real hospital
data
EC2Seq2Sql(This Work)
BART parser + LLM SQL
agent
Two-stage EC →structured
representation →executable
SQL →real EHR retrieval
High
Ontology alignment needed
for multi-institution
generalization
https://doi.org/10.1371/journal.pone.0341827.t001
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
4/ 22

---

<!-- Page 5 -->

Materials and methods
Overview of the method
To automate the conversion of clinical trial eligibility criteria from natural language into SQL queries, the EC2Seq2Sql
method proposed in this study integrates BART with LLM agents. Fig 1 illustrates the overall framework, which is com-posed of three main components: eligibility criteria acquisition, eligibility criteria parsing, and patient matching. The spe-cific process is summarized as follows.
(1) Eligibility Criteria Acquisition: The researcher identifies relevant clinical trials by searching for keywords in the clin-ical trial protocol using the ClinicalTrials.gov platform. Subsequently, the researcher screens and selects trials that meet
the specified criteria based on the retrieved information.
(2) Eligibility Criteria Parsing: Eligibility criteria are semantically parsed using the BART model to generate lightweight
and structured information.
(3) Patient Matching: Lightweight and structured information is converted into SQL query statements through the use
of agents, integrating both human- and system-prompted engineering. The SQL query is then executed on the EHR
database to identify patients who meet the eligibility criteria.
Fig 1. The overall framework of EC2Seq2Sql. The workflow starts from clinical trial eligibility criteria collected from ClinicalTrials.gov (input), then
parses the free-text criteria into lightweight structured patterns using a BART-based semantic parser, and finally converts the structured patterns into
executable SQL through an LLM-based agent to retrieve eligible patients from the EHR database (output). The three main stages are (1) eligibility crite-ria acquisition, (2) eligibility criteria parsing, and (3) patient matching, which are connected by directional arrows to indicate the processing order. Each
stage produces intermediate outputs (retrieved trials, structured patterns, SQL queries) that serve as inputs to the subsequent stage.
https://doi.org/10.1371/journal.pone.0341827.g001
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
5/ 22

---

<!-- Page 6 -->

Eligibility criteria acquisition
ClinicalTrials.gov is a comprehensive global database for clinical trials, maintained and operated by the U.S. National
Library of Medicine and the National Institutes of Health. Launched in 2000, the platform houses clinical trial data from a
global network of studies. The platform offers comprehensive information, including fundamental details of clinical trials,
as well as insights into trial design and methodology. Researchers can utilize the platform to identify and select relevant
clinical trials and extract both inclusion and exclusion criteria from the selected trials.
Eligibility criteria parsing
As the eligibility criteria retrieved from the ClinicalTrials.gov platform are presented in natural language text, the critical
step in accurately parsing and generating SQL queries involves converting these textual descriptions of clinical trial eligi-bility into lightweight and structured patterns. This process requires not only the accurate extraction of key entities from
the text, but also a thorough understanding of the logical relationships between the eligibility criteria to generate valid SQL
query statements. To accomplish this objective, this study employs the BART model [33], which leverages its encoder to
capture the semantic features of the input text. By utilizing its robust bidirectional contextual understanding and gener-ative capabilities, BART is employed to parse complex natural language texts. Subsequently, the encoder of the BART
model extracts semantic information from the input text using the self-attention mechanism. For instance, in the phrase
“patients aged 18 to 65 and diagnosed with type 2 diabetes,” BART effectively extracts the key information, such as ‘18 to
65 years old’ and ‘type 2 diabetes,’ while also comprehending the logical relationship between these elements. Through
its multi-head self-attention mechanism, BART is capable of focusing on critical information within the text, particularly
when handling complex semantics and logical relationships, such as combinations of multiple conditions, thereby effec-tively capturing the dependencies between these conditions. This enables BART to accurately interpret and parse clinical
trial eligibility criteria that involve multiple conditions.
Since the parsed results often involve complex logical structures and nested expressions, such as logical operators,
entity-attribute mappings, and temporal conditions, the system must transform the extracted entities into lightweight and
structured patterns. The objective of the parsing process is to generate a set of lightweight and structured patterns that
can be processed by the agent. These patterns are highly scalable and capable of adapting to a wide range of eligibil-ity criteria, including complex combinations of conditions. Ultimately, by leveraging the BART model for natural language
text parsing, complex clinical trial eligibility criteria are transformed into lightweight and structured patterns. This process
enhances both the efficiency and accuracy of parsing while also establishing a robust foundation for the subsequent gen-eration of SQL queries. The design of the lightweight and structured model equips the system with extensive adaptabil-ity and scalability, enabling it to accommodate the diverse requirements of clinical trials and efficiently manage complex
combinations of various trial conditions.
Considering the broad scope and complexity inherent in formulating eligibility criteria, this study synthesizes relevant
literature and expert insights to define seven domains that encompass the conditions of most clinical trial eligibility crite-ria [7]. The identified fields are as follows: condition, procedure, observation, laboratory, drug, age, and gender. Detailed
descriptions of these fields are provided in Table 2.
Patient matching
Generative artificial intelligence powered by foundation models supports the development and deployment of agents that
utilize advanced reasoning and language processing capabilities, allowing them to play a proactive and autonomous
role in achieving users’ goals. To identify patients who fulfill the clinical trial eligibility criteria, LLM agents must convert
the lightweight and structured information generated by the BART model into efficient SQL queries. The process of SQL
generation is illustrated in Fig 2. First, the user enters the lightweight and structured information generated by the BART
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
6/ 22

---

<!-- Page 7 -->

Table 2. Definitions of the seven clinical domains used in this study.
Name
Meaning
condition
This refers to specific health conditions, diseases, symptoms, or medical states, such as diabetes, HIV infection, and retinopathy. The
label is applied to text that describes specific illnesses or health statuses.
procedure
This refers to a sequence of actions performed in a specific order or manner, such as surgical procedures or diagnostic tests.
observation
Refers to the process of monitoring or recording a fact, event, or condition for medical purposes.
laboratory
Refers to laboratory test results, such as blood tests, kidney function assessments, metabolic indicators, liver function tests, and other
related evaluations.
drug
Denotes medications or pharmaceutical interventions employed to treat or manage diseases and symptoms.
age
Represents the age range of patients included in the inclusion/exclusion criteria for clinical trials.
gender
Refers to the gender of patients (male, female, or other) as defined in the eligibility criteria for clinical trials.
https://doi.org/10.1371/journal.pone.0341827.t002
Fig 2. SQL generation process. This figure details the workflow that transforms the structured eligibility patterns into an executable SQL query. The
input is the lightweight, seven-domain structured representation produced in the previous stage. First, the front-end sends the structured input to the
FastAPI service, which forwards it to the LangChain-based workflow. LangChain constructs a prompt that combines a system prompt (task description
and database context) and a human prompt (explicit inclusion/exclusion conditions). Guided by this hierarchical prompt, the GPT-4 model generates a
syntactically correct and schema-aligned SQL statement. The final output is an SQL query that can be executed on the hospital EHR database to return
the list of patients matching the criteria.
https://doi.org/10.1371/journal.pone.0341827.g002
model via the front-end interface. This data is then received and preprocessed by FastAPI. Next, the LangChain frame-work processes the user’s input and constructs a request tailored for the language model, utilizing predefined prompt
strategies. Subsequently, following the prompt’s guidance, the GPT-4 model transforms the natural language input into an
SQL query that conforms to both grammatical and logical standards.
The process primarily involves the following aspects:
(1) System and human prompt design
To ensure the efficiency and accuracy of the generated SQL queries, an interactive mechanism between the system
and human prompts was developed. The system prompts are designed to supply the model with task objectives and
essential information, thereby guiding it in generating SQL queries that fulfill the specified requirements. The content of
the system prompt is as follows: “You are an expert in generating SQL queries for clinical trials. Your task is to create SQL
queries based on lightweight, structured semantic representations to filter patients who meet specific inclusion and exclu-sion criteria from EHR databases. Each query should comprehensively address the following seven core fields: condition,
procedure, observation, laboratory, drug, age, and gender. It is essential to ensure that the generated SQL query is syn-tactically correct, logically sound, and accurately reflects the conditions and constraints outlined in the eligibility criteria.”
The purpose of the human prompt is to define the conditions that the generated SQL query must satisfy. The content is as
follows: “Using the provided lightweight and structured semantic representation, generate an SQL query that parses and
incorporates information from the following fields: condition, procedure, observation, laboratory, drug, age, and gender.
Additionally, ensure that time expressions and logical operators are correctly converted into syntactically valid database
expressions so that the query accurately reflects the time constraints and logical relationships specified in the eligibility
criteria.”
(2) LangChain-based workflow
This study introduces a method based on the LangChain framework to automate the patient data screening process
and efficiently identify individuals who meet the inclusion and exclusion criteria for clinical trials [34]. This method employs
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
7/ 22

---

<!-- Page 8 -->

the SQL database class from LangChain to establish a connection to the patient information database, which stores
detailed patient records, including age, gender, and medical history. Through interaction with the database, patients who
satisfy the clinical trial eligibility criteria can be automatically screened.
The initial step in generating and executing SQL queries involves interacting with the LLM through the PromptTemplate
in LangChain. The PromptTemplate is employed to extract key information from unstructured or semi-structured text and
integrate it into a predefined SQL query template, thereby generating a complete query statement. Subsequently, using
the LLMChain class provided by LangChain, the system can automatically tailor and generate the corresponding SQL
query according to the user’s requirements.
To further improve query automation, the workflow can be optimized by leveraging the functionality of the LangChain
framework. This functionality integrates various components, including database query tools and the LLM, facilitating the
dynamic execution of SQL queries and the processing of results. By effectively utilizing these integrated components,
the workflow becomes more efficient across multiple stages, such as query generation, execution, and subsequent result
processing.
Specifically, LangChain offers the following key components to support this process:
• LLM Wrappers: This component provides interfaces for connecting to various LLMs, including GPT-4 and those avail-able through Hugging Face.
• Prompt Templates: This feature facilitates the creation of reusable text templates, eliminating the need for hard coding
and enabling the dynamic insertion of user inputs or variable values, thereby allowing for more flexible requests to the
language model.
• Indexes: This feature enhances retrieval efficiency, ensuring the rapid identification of relevant information from large
datasets.
• Chains: This feature allows multiple steps or components to be executed in a predefined logical sequence, thereby
creating a coherent workflow for developing complex applications.
• Agents: Serving as a coordinator, it allows the language model to interact with external Application Programming Inter-faces (APIs) and services, adapt to environmental changes, and facilitate more intelligent task automation.
Experiment
Dataset
This study utilizes two complementary datasets: a public benchmark dataset for training and evaluating the semantic pars-ing model and a real-world EHR cohort for validating the clinical applicability of the proposed EC2Seq2Sql framework.
Public benchmark dataset. We used the ClinicalTrials.gov eligibility criteria dataset released by the BioNLP group at
the University of Washington [35]. The dataset was accessed on June 1, 2024. All records are fully de-identified and pub-licly available. Each sample consists of a natural language eligibility criterion paired with a corresponding structured rep-resentation. The natural language criteria describe conditions for subject enrollment, including demographic requirements,
diagnosed diseases, clinical history, laboratory thresholds, treatment records, and additional restrictions.
To enable machine-readable semantic modeling, the structured representations summarize each criterion into a
lightweight symbolic form organized around seven conceptual domains: condition, procedure, observation, laboratory,
drug, age, and gender. These domains correspond directly to commonly queried clinical attributes in EHR systems, allow-ing downstream conversion to executable SQL. This structured abstraction reduces linguistic variability while preserving
logical meaning, making it well-suited for Seq2Seq semantic parsing.
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
8/ 22

---

<!-- Page 9 -->

To prevent data leakage, we adopt a trial-aware split, ensuring that criteria from the same clinical trial do not appear
across different subsets. The dataset is divided into 80% training, 10% validation, and 10% testing. Fig 3 shows the dis-tribution of the seven conceptual domains. Fig 4 illustrates the sentence length distribution, indicating that the dataset
contains both simple rules and complex clauses with nested logical dependencies.
Real-world clinical validation dataset. To evaluate the effectiveness of the generated SQL in actual patient-matching
scenarios, we further conducted real-world validation on a de-identified hepatocellular carcinoma (HCC) EHR cohort
obtained from Zhongshan Hospital. The cohort contains 41 patients diagnosed with HCC, including structured clinical
Fig 3. Distribution of the seven conceptual domains. This figure shows how EC elements are mapped to the seven domains (condition, procedure,
observation, laboratory, drug, age, gender). It motivates using this schema in the EC2Seq2Sql pipeline.
https://doi.org/10.1371/journal.pone.0341827.g003
Fig 4. Sentence-length distribution of EC texts. This figure summarizes token lengths of EC sentences in the dataset, indicating the presence of both
short rules and long, nested clauses that require transformer-based parsing.
https://doi.org/10.1371/journal.pone.0341827.g004
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
9/ 22

---

<!-- Page 10 -->

fields such as demographic profiles, serological markers, surgical and systemic treatment histories, immunotherapy
usage, and tumor biomarker measurements. All data were de-identified and analyzed under institutional data governance.
This dataset enables evaluation of whether the generated SQL queries can accurately retrieve clinically eligible patient
subsets, thus demonstrating real-world clinical utility beyond benchmark performance.
Together, these two datasets support both algorithmic evaluation (semantic parsing and SQL correctness) and clini-cal applicability assessment (patient eligibility retrieval accuracy), fulfilling the complete experimental verification pipeline
required for intelligent clinical trial matching.
Experimental setup
Our experiments are designed to evaluate both the semantic parsing capability and the end-to-end patient matching per-formance of the proposed EC2Seq2Sql framework. The overall experimental workflow consists of two stages: training a
sequence-to-sequence model to convert natural language eligibility criteria into structured semantic representations, and
generating executable SQL queries from the structured representations and validating them on real-world patient data.
Hardware environment. All experiments were conducted on a high-performance computing platform equipped with
an NVIDIA A800 80GB GPU (CUDA 12.2), a 16-core Intel Xeon Platinum 8369C processor, and 255GB of RAM. The
computation environment includes a 50GB NVMe data drive to ensure high-throughput data loading during training.
Semantic parsing model. We adopt the pre-trained BART-large-CNN model as the backbone encoder-decoder archi-tecture for semantic parsing, which maps natural language eligibility criteria to lightweight structured snippets. The input
text is tokenized using the pre-trained BART tokenizer, and the structured representation is linearized as the target output.
The model is fine-tuned using the AdamW optimizer with a learning rate of 5e-5, a weight decay of 0.01, a batch size of 4
per device, and 5 training epochs. The best model checkpoint is selected based on validation loss. The hyperparameters
are summarized in Table 3.
SQL generation. Once the semantic parsing model produces the structured representation, we employ a GPT-4-based
reasoning agent to convert the structured form into executable SQL. To ensure deterministic and reproducible SQL out-puts, the GPT-4 API is invoked with a temperature of 0, which prevents randomness in generation and guarantees stable
comparison across experiments [36]. The agent operates under a hierarchical prompting strategy that enforces correct-ness in table selection, field grounding, logical operator handling, and numeric range interpretation.
Evaluation metrics. We evaluate the semantic parsing stage using Recall-Oriented Understudy for Gisting Evalua-tion (ROUGE) and Bilingual Evaluation Understudy (BLEU) to measure content-level correctness between the gener-ated and reference structured representations. For the SQL generation stage, we report Exact-set-match Accuracy (EM),
which evaluates syntactic alignment with the gold-standard query, and Execution Accuracy (EX), which checks whether
the generated SQL returns the correct result set.
For the real-world EHR validation, we further measure Clinical Match Accuracy (CMA), defined as the agreement
between model-retrieved patient subsets and expert-reviewed ground truth. This metric reflects the system’s practical
utility for clinical trial recruitment.
Table 3. BART-large-CNN hyperparameters
Parameter
Value
Learning Rate
5e-5
Batch Size
4
Number of Epochs
5
Weight Decay Rate
0.01
https://doi.org/10.1371/journal.pone.0341827.t003
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
10/ 22

---

<!-- Page 11 -->

Evaluation metrics
Evaluation metrics for semantic parsing In the semantic parsing process, ROUGE and BLEU were employed as
the primary evaluation metrics to provide a comprehensive assessment of the model’s performance in the Seq2Seq task.
The ROUGE metric comprises ROUGE_1, ROUGE_2, and ROUGE_L, which are employed to evaluate the similarity
between the generated text and the reference text. Specifically, ROUGE_1 evaluates word-level matching, ROUGE_2
measures bigram matching, and ROUGE_L assesses structural similarity based on the longest common subsequence. All
ROUGE scores are reported as F1 values, which integrate precision and recall to provide a balanced measure of evalu-ation accuracy and comprehensiveness. Additionally, the BLEU score assesses the quality of the generated text by com-paring n-gram overlaps between the generated text and the reference text. The BLEU score not only considers matches
from 1-gram to 4-gram but also incorporates a length penalty mechanism to prevent the generated text from being exces-sively short. Finally, the BLEU score offers a comprehensive assessment of the similarity between the generated text and
the reference text. These metrics collectively measure the semantic fidelity and textual similarity between the model’s
generated structured representations and the corresponding gold-standard outputs, thereby evaluating the semantic pars-ing capability of the BART model in transforming natural language eligibility criteria into lightweight structured patterns.
The formulas for these metrics are presented as follows:
ROUGE_1 =
∑s∈S count1(s ∩R)
∑s∈S count1(s)
,
(1)
ROUGE_2 =
∑s∈S count2(s ∩R)
∑s∈S count2(s)
,
(2)
ROUGE_L =
∑s∈S LCS(s, R)
len(s)
,
(3)
BLEU = min (1, generated_n_grams
reference_n_grams ) × exp (
N
∑
n=1
pn)
(4)
In Eq (1), s denotes the words in the generated text, R represents the words in the reference text, count1(s ∩R) indi-cates the number of matching 1-grams between the generated and reference texts, and count1(s) refers to the number
of 1-grams in the generated text. In Eq (2), s represents the bigrams in the generated text, R refers to the bigrams in the
reference text, count2(s ∩R) denotes the number of matching 2-grams between the generated and reference texts, and
count2(s) refers to the number of 2-grams in the generated text. In Eq (3), ROUGE_L calculates the Longest Common
Subsequence (LCS), where LCS(s, R) represents the length of the longest common subsequence between the generated
text s and the reference text R, and len(s) denotes the length of the generated text. ROUGE_L emphasizes the sequential
consistency between the generated and reference texts, specifically focusing on the alignment between their respective
word sequences. In Eq (4), pn represents the n-gram precision, defined as the ratio of the number of matching n-grams in
the generated text to the total number of n-grams in the generated text.
Evaluation metrics for SQL generation. To rigorously evaluate the performance of the proposed EC2Seq2Sql frame-work in the SQL generation stage, a comprehensive assessment is conducted from two dimensions: syntactic precision
and execution correctness. We employ two complementary indicators: EM and EX.
(1) EM
This metric evaluates the syntactic alignment between the predicted SQL query and the gold-standard SQL query.
Specifically, it measures whether all SQL clauses and their corresponding tokens exactly match between the predicted
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
11/ 22

---

<!-- Page 12 -->

query Qpred and the reference query Qgold. The indicator is defined in Eq (5):
EM = 1
N
N
∑
i=1
𝕀(Set(Q(i)
pred) = Set(Q(i)
gold))
(5)
where N denotes the total number of test samples, and 𝕀(⋅) is the indicator function returning 1 if the two token sets are
identical and 0 otherwise. As shown in Eq (5), this metric captures the exact structural correspondence between the pre-dicted and reference SQL queries, providing a strict measure of syntactic accuracy [37,38].
(2) EX
EX quantifies whether the generated SQL query can be successfully executed and whether its output matches that
of the reference query on the same database instance. For each query pair, let R(i)
pred and R(i)
gold denote the result sets
returned by executing the predicted and reference SQL queries, respectively. Then, the execution accuracy is computed
as Eq (6):
EX = 1
N
N
∑
i=1
𝕀(R(i)
pred = R(i)
gold)
(6)
A higher EX score indicates that the model not only generates syntactically valid SQL, but also produces semantically
correct query results. As defined in Eq (6), this metric directly reflects the end-to-end usability of the generated SQL [37,
38].
Experimental results
Parsed results In this section, a series of rigorous experiments were conducted within a consistent experimental
environment. To ensure a fair comparison, all algorithms were trained and evaluated according to the previously outlined
experimental settings. In the semantic parsing process, this study compares a diverse set of models, including traditional
Seq2Seq generation models, domain-specific models, and general-purpose LLMs. Specifically, four widely used Seq2Seq
models—T5-base, T5-small, GPT-2, and BART-large-CNN—were first evaluated. Among them, T5-base and T5-small
are variants of the Transformer architecture [39], with the former having a larger parameter scale and stronger expressive
power, while the latter provides higher computational efficiency for lightweight tasks. GPT-2 [40], a general-purpose pre-trained language model, has demonstrated remarkable text generation ability across various natural language process-ing tasks, and BART-large-CNN, as an encoder–decoder model, is specifically designed for generative applications. To
further enrich the comparative analysis, several additional models were incorporated. BioBERT and ClinicalBERT, both
pretrained on large-scale biomedical corpora, were introduced to examine the impact of domain-specific pretraining on
clinical text understanding [41,42]. GPT-3.5-turbo, a representative LLM, was included to assess the performance differ-ence between fine-tuned encoder–decoder models and general-purpose generative LLMs with strong zero-shot capa-bilities [43]. In addition, TAPAS, a structured reasoning model designed for table-based natural language understanding,
was employed to evaluate the ability of structure-aware models to generate logical and interpretable representations from
eligibility criteria [44].
The final evaluation results of all models are presented in Table 4. The experimental results indicate that the BART-large-CNN model outperforms all other models across all evaluation metrics, achieving particularly high scores of 0.8105
in ROUGE_1 and 0.8427 in BLEU, thus demonstrating its exceptional performance in text generation tasks. The T5-base
model also demonstrates strong performance, achieving ROUGE_1 and ROUGE_L scores of 0.7277 and 0.7245, respec-tively, highlighting its competitiveness in text generation. Although the T5-small model offers computational efficiency,
its performance slightly lags behind that of the T5-base and BART-large-CNN models, likely due to its smaller number of
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
12/ 22

---

<!-- Page 13 -->

Table 4. Performance comparison of different sequence models on the dataset.
Model
ROUGE_1
ROUGE_2
ROUGE_L
BLEU
GPT-2
0.3223
0.0884
0.2855
0.0008
T5-small
0.6069
0.4000
0.5982
0.5925
T5-base
0.7277
0.5482
0.7245
0.7341
BioBERT
0.6724
0.5032
0.6588
0.6781
ClinicalBERT
0.6895
0.5120
0.6703
0.6952
TAPAS
0.7481
0.6103
0.7428
0.7510
GPT-3.5-turbo
0.7836
0.6407
0.7749
0.8013
BART-large-CNN
0.8105
0.6930
0.8067
0.8427
https://doi.org/10.1371/journal.pone.0341827.t004
parameters, which limits its ability to handle more complex text generation tasks. In contrast, the GPT-2 model performed
significantly worse than the other models, with ROUGE_1 and ROUGE_L scores of only 0.3223 and 0.2855, respectively,
and a BLEU score close to zero (0.0008). This suggests that GPT-2 underperforms on this specific text generation task,
likely due to its limitations in processing long texts or generating domain-specific content.
Among the newly introduced models, BioBERT and ClinicalBERT achieved competitive ROUGE and BLEU scores,
confirming that biomedical pretraining improves the model’s understanding of clinical trial language and domain-specific
concepts. GPT-3.5-turbo demonstrated near–state-of-the-art performance, approaching that of BART-large-CNN without
any task-specific fine-tuning, reflecting the strong generalization ability of LLMs on semantic parsing tasks. Meanwhile,
TAPAS achieved balanced ROUGE and BLEU scores, indicating its potential for tasks that require logical or structured
output generation. Overall, BART-large-CNN remains the top-performing model, reaffirming its effectiveness in producing
accurate and coherent structured representations from clinical eligibility texts.
The system is capable of parsing input text and converting the natural language description of the standard into
lightweight and structured data. As illustrated in Fig 5, the input raw text is: “Aged 18-75 years, males and females; Sub-jects with locally advanced solid tumors confirmed by histopathology.” Upon clicking the “Generate Sequence” button, the
system parses the text and generates the structured, lightweight output: “cond().age(‘18-75’).gender([‘male’,‘female’]);
cond().name(‘locally advanced solid tumor’).”
SQL generation. To ensure the accurate parsing and conversion of structured patterns into executable database
queries, this study employs a dual prompting strategy that integrates both system-level and user-level guidance. The
Fig 5. Interface for BART-based EC parsing. Users input free-text eligibility criteria, and the system returns the corresponding lightweight structured
pattern, which is then fed to the SQL generation stage.
https://doi.org/10.1371/journal.pone.0341827.g005
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
13/ 22

---

<!-- Page 14 -->

system-level prompt establishes the global context by defining the LLM’s role as an expert in parsing clinical trial eligibility
criteria and generating precise SQL statements based on structured pattern inputs. The user-level prompt further specifies
the detailed requirements for query construction by emphasizing seven core fields—condition, procedure, observation,
laboratory, drug, age, and gender—thereby ensuring that the generated SQL queries accurately capture the inclusion and
exclusion logic of clinical trials.
Guided by these two complementary prompting layers, the agent module receives structured outputs from the BART
model and constructs SQL-compliant statements by dynamically integrating system-level and user-level instructions. This
hierarchical prompting approach allows the GPT-4-based EC2Seq2Sql framework to maintain both semantic fidelity and
structural correctness during query generation.
To quantitatively evaluate the reliability and precision of the generated SQL statements, two complementary indicators
defined in Section Evaluation metrics for SQL generation were employed: EM and EX. Before evaluation, all SQL outputs
were normalized for capitalization, clause order, and alias consistency to eliminate non-semantic variations. Experimental
evaluation on the benchmark dataset revealed that the proposed GPT-4–based EC2Seq2Sql system achieved an EM of
0.84 and an EX of 0.91, demonstrating high syntactic precision and strong execution-level reliability. These results confirm
that the generation pipeline can consistently produce SQL statements that are both executable and semantically faithful to
the intended query logic. The SQL generation interface and representative matching results are shown in Fig 6.
Ablation study
To quantify the contribution of the key components in the proposed EC2Seq2Sql framework, we conducted an ablation
study on both the benchmark eligibility criteria dataset and, where applicable, the de-identified hospital EHR cohort. The
complete system consists of three major parts: (1) a BART-based semantic parser that converts free-text eligibility criteria
Fig 6. Example of executing an auto-generated SQL for patient retrieval. The SQL produced from the structured eligibility patterns is run on the
de-identified hospital EHR to return patients who satisfy the trial criteria; the figure shows this end-to-end result display.
https://doi.org/10.1371/journal.pone.0341827.g006
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
14/ 22

---

<!-- Page 15 -->

into lightweight structured patterns; (2) a seven-domain constraint covering condition, procedure, observation, laboratory,
drug, age, and gender, which enforces clinical completeness; and (3) a GPT-4–driven agent with hierarchical (system +
human) prompting that guides schema-grounded SQL generation. We remove each of these parts in turn and re-evaluate
the model using the same text-level and SQL-level metrics as in the main experiments. Specifically, ROUGE_L and BLEU
are used to assess the quality of the parsed/normalized criteria, whereas EM, EX, and CMA evaluate the executability
and clinical matching performance of the generated SQL. The data split and evaluation protocol follow the description in
Section Experimental setup, including the trial-aware 80/10/10 partition and SQL normalization prior to EM/EX computa-tion.
We examine four variants:
• (A) Full EC2Seq2Sql: the complete two-stage pipeline.
• (B) Without structured patterns: the agent receives the linearized criteria directly so that we can test whether explicit
abstraction into structured patterns is necessary for producing schema-aligned SQL.
• (C) Without agent prompting: the structured patterns are preserved, but the hierarchical prompt is replaced by a mini-mal “generate SQL” instruction in order to measure how sensitive SQL correctness is to prompt design.
• (D) Without seven-domain constraint: the parser and the agent prompting are retained, but the explicit requirement of
covering all seven clinical domains is removed, simulating scenarios in which only partial attributes are specified.
Fig 7 and Table 5 jointly report the results. A first observation is that all three ablated variants keep ROUGE_L and
BLEU very close to the full system, confirming that the front-end semantic parsing stage is already robust and that most
modifications target the downstream SQL stage rather than the surface text. However, the SQL-related metrics react quite
differently to different removals. Removing the structured patterns (Variant B) causes a clear drop in EM (0.84 →0.63)
and EX (0.91 →0.67) even though ROUGE_L/BLEU remain high, which shows that text-level adequacy alone does not
guarantee executable and schema-consistent SQL. Eliminating the hierarchical agent prompting (Variant C) leads to the
largest degradation on SQL metrics (EM = 0.50, EX = 0.47) and also lowers CMA to 0.72, indicating that prompt engineer-ing is the most sensitive component in the SQL synthesis stage. By contrast, removing the seven-domain constraint (Vari-ant D) only mildly affects EM and EX (0.78 and 0.84, respectively) but yields the lowest CMA (0.77), suggesting that relax-ing clinically required attributes mainly harms end-to-end patient matching on the 41-case HCC cohort rather than surface
SQL accuracy. Overall, the ablation confirms that all three components contribute: structured patterns stabilize schema
alignment, hierarchical prompting drives SQL correctness, and the seven-domain constraint ensures clinical complete-ness in real-world cohorts.
Real-world validation on hospital EHR data
To further assess the real-world applicability and clinical utility of the proposed EC2Seq2Sql framework beyond bench-mark datasets, an independent validation experiment was conducted using de-identified EHR data obtained from the Clin-ical Research Unit of Zhongshan Hospital, Fudan University. This dataset consists of 41 patients diagnosed with HCC
between 2021 and 2024. Each patient record contains structured and semi-structured fields relevant to clinical trial eligibil-ity assessment, including age, gender, TNM stage, hepatitis B virus serological markers (HBsAg, HBcAb), history of biliary
stones, surgical and chemotherapeutic history, targeted or immunotherapy administration (e.g., PD-1 inhibitors), CA19-9 biomarker levels, and histopathological findings. All data were fully anonymized in accordance with institutional ethics
and data governance requirements to ensure compliance with privacy protection regulations. No personally identifiable
information was accessed during data handling or model validation. During this validation, the structured EHR fields were
aligned with the seven conceptual domains (condition, procedure, observation, laboratory, drug, age, and gender) used in
EC2Seq2Sql, as detailed in the Supporting Information.
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
15/ 22

---

<!-- Page 16 -->

Fig 7. Radar visualization of multi-metric ablation results. The full system encloses the largest area across all five metrics. Removing structured
patterns mainly harms EM/EX despite similar text-level scores; removing agent prompting causes the most severe SQL degradation; dropping the
seven-domain constraint preserves SQL accuracy but reduces clinical matching on the real-world cohort.
https://doi.org/10.1371/journal.pone.0341827.g007
Table 5. Ablation study on the benchmark dataset and the real-world EHR cohort.
Variant
ROUGE_L
BLEU
EM
EX
CMA
(A) Full EC2Seq2Sql
0.8067
0.8427
0.84
0.91
0.88
(B) Without structured patterns
0.7810
0.8045
0.63
0.67
0.79
(C) Without agent prompting
0.8065
0.8420
0.50
0.47
0.72
(D) Without seven-domain constraint
0.8067
0.8427
0.78
0.84
0.77
https://doi.org/10.1371/journal.pone.0341827.t005
In this validation, eligibility criteria for advanced HCC clinical trials were selected from representative ClinicalTrials.gov
protocols to emulate realistic recruitment scenarios. The BART-large-CNN model was employed to transform these free-text inclusion and exclusion criteria into structured semantic representations across seven conceptual fields—condition,
procedure, observation, laboratory, drug, age, and gender. Subsequently, the LLM-based Agent component translated
these structured representations into executable SQL queries using controlled prompt engineering, combining both
system-level and expert-curated prompts. The generated SQL statements were executed directly on the hospital’s local
EHR database, and the resulting patient subsets were independently reviewed by hepatology specialists to confirm their
clinical validity.
Performance evaluation in this real-world setting was carried out using two complementary indicators:
(1) EX: the proportion of SQL statements successfully executed on the hospital EHR database without syntax or logical
errors;
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
16/ 22

---

<!-- Page 17 -->

(2) CMA: the proportion of retrieved patient records independently verified by clinical experts as satisfying the corre-sponding inclusion and exclusion criteria. Formally, CMA is defined in Eq (7):
CMA = 1
N
N
∑
i=1
𝕀(P(i)
model = P(i)
expert)
(7)
where P(i)
model and P(i)
expert denote the inclusion status determined by the model and by the expert review for the ith patient,
respectively, and 𝕀(⋅) is the indicator function that equals 1 when both assessments agree.
All generated SQL statements were syntactically valid and executed successfully (EX = 1.00), demonstrating that the
proposed framework can generate fully executable and logically consistent database queries within a real clinical data
environment. The CMA reached 0.88, indicating that the vast majority of patients identified by EC2Seq2Sql were con-firmed by hepatology experts to meet the eligibility requirements of the target clinical trial. These results confirm that the
framework achieves not only technical correctness but also clinical relevance when applied to real-world hospital data.
Overall, the findings demonstrate that EC2Seq2Sql is capable of accurately translating natural-language eligibility cri-teria into executable and clinically valid SQL queries for EHR-based patient identification. This validation underscores the
robustness, generalizability, and clinical utility of the framework, supporting its potential deployment in hospital informatics
systems to facilitate efficient, reproducible, and scalable patient-trial matching workflows.
Error analysis
To further elucidate the limitations of the EC2Seq2Sql framework and provide insights for future optimization, we con-ducted a qualitative error analysis on both the semantic parsing and SQL generation stages. A subset of samples from
the test set was randomly selected for manual inspection. The model outputs were compared with the gold-standard ref-erences, and representative failure cases were categorized and analyzed to identify potential issues in structured conver-sion and logical reasoning. The common error types identified in this process are summarized in Table 6.
(1) Errors in the Semantic Parsing Stage. In the semantic parsing process, a small number of generated structured
representations showed inconsistencies or omissions compared with the reference annotations. The main error types are
summarized as follows:
• Ambiguous clinical terminology: Expressions such as “recent surgery” or “active infection” were not sufficiently disam-biguated, leading to structured outputs lacking temporal or status constraints.
• Loss of nested logical relations: Multi-layered logical structures (e.g., “A and (B or C)”) were sometimes flattened into a
single layer, resulting in a loss of logical information.
• Over-generalization: The model occasionally replaced fine-grained medical terms with broader categories (e.g., “hepato-cellular carcinoma” →“liver disease”), indicating limited ability to capture domain-specific granularity.
(2) Errors in the SQL Generation Stage. During SQL generation, some queries were syntactically valid but semanti-cally inaccurate. The typical error types include:
• Field mapping mismatch: Certain medical entities were incorrectly mapped to EHR database fields, such as linking
“ALT” to a bilirubin-related column.
• Negation inversion: Exclusion criteria containing negation (e.g., “no prior chemotherapy”) were occasionally misinter-preted as inclusion conditions, revealing ambiguity in the model’s handling of negation logic.
• Temporal condition misplacement: Temporal constraints (e.g., “within 6 months”) were sometimes converted using incor-rect operators, leading to logic inversion.
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
17/ 22

---

<!-- Page 18 -->

Table 6. Common error types and representative examples in the EC2Seq2Sql framework.
Stage
Error Type
Example
Effect
Semantic Parsing
Ambiguous terminology
recent surgery →procedure() (no time filter)
Missing temporal condition
Semantic Parsing
Nested logic loss
A and (B or C) →A and B
Simplified logical structure
Semantic Parsing
Over-generalization
hepatocellular carcinoma →liver disease
Reduced clinical specificity
SQL Generation
Field mapping mismatch
ALT →bilirubin column
Incorrect field linkage
SQL Generation
Negation inversion
no chemotherapy →chemotherapy=1
Reversed logical meaning
SQL Generation
Temporal operator error
within 6 months →> 6 months
Incorrect time constraint
https://doi.org/10.1371/journal.pone.0341827.t006
These errors primarily arise from two sources: (i) the semantic gap between natural language and database logic rep-resentations, and (ii) the model’s limited contextual understanding of clinical text. To mitigate these issues, future work will
focus on three directions: (a) integrating standardized medical ontologies (e.g., SNOMED-CT) to improve entity alignment
and terminology normalization; (b) incorporating multi-hop reasoning mechanisms to better capture nested logical depen-dencies; and (c) refining prompt engineering strategies to explicitly encode negation and temporal logic. These enhance-ments are expected to improve both the semantic fidelity and execution robustness of the EC2Seq2Sql framework, thus
providing a more reliable basis for clinical trial patient matching.
Discussion
This study presents EC2Seq2Sql, an automated framework that converts narrative clinical trial eligibility criteria into exe-cutable SQL queries for patient screening. By combining a BART-based semantic parser with a GPT-4–driven agent, the
system transforms complex free-text criteria into lightweight structured patterns and then into schema-grounded SQL over
seven core domains (condition, procedure, observation, laboratory, drug, age, and gender) [7]. In doing so, it streamlines
the traditional manual screening process and improves the transparency and reproducibility of cohort identification.
The experimental results show that introducing structured patterns improves text-level metrics, while the agent-based
SQL generation achieves high EM, EX, and CMA, indicating both syntactic correctness and clinical usefulness of the gen-erated queries. The seven-domain representation covers the majority of commonly used eligibility constraints, supporting
application across diverse trial designs.
Meanwhile, recent cohort selection benchmarks suggest that LLMs can be promising for trial screening, while fine-grained clinical reasoning remains challenging [45]. Consistent with these observations, although EC2Seq2Sql demon-strates strong performance in clinical trial patient matching, several limitations remain. First, the BART model may struggle
with ambiguous or highly context-dependent language, potentially leading to misinterpretation of logical operators or tem-poral qualifiers. Second, the agent may encounter difficulties in processing rare or highly specialized medical concepts,
which can reduce the precision of the generated SQL for complex criteria. Third, restricting prompts to seven concept
fields simplifies the design but may under-represent important factors such as prior treatment history, genetic markers, or
detailed comorbidity profiles; as a result, some generated queries may omit clinically relevant constraints.
To address these limitations, future work will focus on the following directions:
(1) Integration with EHR systems: We plan to further integrate EC2Seq2Sql with hospital EHR platforms to build an
end-to-end patient-matching service that can be invoked directly within clinical workflows. This includes developing robust
interfaces to institutional databases, handling access control and logging, and evaluating the system prospectively in real
recruitment scenarios.
(2) Terminology standardization: To further enhance cross-institutional interoperability and ensure robust medical
concept interpretation, future work will integrate standardized medical ontologies such as SNOMED-CT and UMLS into
the EC2Seq2Sql pipeline. Specifically, the structured outputs generated by the BART model will be mapped to standard-ized concept identifiers (e.g., SNOMED-CT concept IDs or UMLS CUIs) through a terminology normalization layer. This
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
18/ 22

---

<!-- Page 19 -->

integration enables consistent representation of diseases, symptoms, procedures, and laboratory findings across hetero-geneous EHR systems, thus reducing ambiguity and improving entity alignment. Additionally, ontology-based hierarchi-cal relationships can support fine-grained reasoning (e.g., mapping “hepatocellular carcinoma” to its parent concept “liver
cancer”), enhancing the precision and generalizability of patient matching in real-world settings. Such ontology-driven nor-malization has been proven effective in related systems such as Criteria2Query [18,20,21], and will be incorporated as a
key component in future iterations of EC2Seq2Sql.
(3) Scalability and adaptability: To ensure the long-term applicability of EC2Seq2Sql across evolving clinical contexts,
future work will focus on scalability and adaptability from three perspectives. (a) Handling evolving eligibility criteria: Clin-ical trial eligibility criteria evolve over time with advances in biomedical research and the introduction of new biomarkers
and treatment modalities. To accommodate this dynamic nature, the EC2Seq2Sql framework can incorporate continual
learning strategies that periodically retrain the BART semantic parser and the agent using updated datasets from Clini-calTrials.gov and institutional protocols. By leveraging incremental fine-tuning or adapter-based training, the model can
adapt to newly emerging clinical terms and logic structures without catastrophic forgetting. Furthermore, ontology integra-tion (e.g., SNOMED-CT, UMLS) provides a stable semantic backbone that supports longitudinal consistency when new
entities or relations are introduced. (b) Multilingual and cross-lingual adaptation: Given the global nature of clinical trials,
multilingual capability is essential. Recent advances in multilingual foundation models (e.g., mBART, XLM-R, GPT-4-turbo
multilingual) can be incorporated to extend EC2Seq2Sql’s parsing capability to non-English eligibility criteria, such as Chi-nese or bilingual English–Chinese protocols [43,46]. Through translation alignment and shared multilingual embeddings,
the framework can achieve cross-lingual semantic consistency, enabling eligibility parsing and SQL generation across
diverse linguistic environments. (c) Multi-institutional and heterogeneous EHR integration: To enable deployment across
hospitals with heterogeneous data schemas, the EC2Seq2Sql framework can be coupled with a schema mapping layer
based on the OMOP CDM [18]. By normalizing local EHR structures to a unified schema, the system ensures consistent
SQL generation and execution across institutions. Moreover, the modular agent design allows flexible integration with
institution-specific APIs or databases, supporting federated or privacy-preserving query execution.
(4) Practical implementation: Finally, we aim to translate EC2Seq2Sql into deployable software modules that can
be embedded into domestic clinical trial management systems, with user interfaces for clinicians and coordinators, log-ging and audit trails, and configuration options for different disease areas and institutions. This line of work will establish
a robust technological foundation for broader clinical adoption.
In summary, these extensions will further enhance the scalability, interoperability, and real-world usability of the pro-posed framework, allowing it to evolve alongside changing clinical knowledge, diverse linguistic contexts, and heteroge-neous institutional data infrastructures, thereby promoting broader applicability in real-world healthcare settings.
Conclusions
This work addresses the gap between narrative clinical trial eligibility criteria and executable queries over real-world
EHRs. We proposed EC2Seq2Sql, an end-to-end, two-stage framework that first parses free-text EC into lightweight
structured patterns and then generates SQL through an agent-guided stage. The design is aligned with a seven-field EHR
representation, making the approach implementable on typical hospital data.
In the benchmark experiments, the BART-based parsing module outperformed the compared baseline models on text-to-structure metrics, indicating that introducing structured patterns helps better preserve key clinical constraints. With the
agent-based SQL generation, the system further achieved high exact-match and execution accuracy, indicating that the
produced SQL is not only well-formed but also runnable. A supplementary test on 41 de-identified HCC cases from a real
hospital cohort confirmed that the pipeline can be executed on real EHR data rather than only on public benchmark text.
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
19/ 22

---

<!-- Page 20 -->

Nonetheless, the current framework still assumes a controlled schema and single-center data, and performance may
degrade for more diverse diseases or more complex criteria. Future work will focus on extending to multi-center and multi-disease settings, strengthening terminology normalization with SNOMED-CT/UMLS, and improving the robustness of
prompt-based SQL generation so that the system can be deployed in heterogeneous clinical environments.
Supporting information
S1 File. Data mapping and real-world validation workflow. Supplementary Material A, including the data mapping
schema (7-domain to EHR fields) and the real-world validation workflow used in Zhongshan Hospital EHR-based
evaluation.
(PDF)
Author contributions
Conceptualization: Liu Yang, Liang Liu.
Funding acquisition: Ying Li.
Methodology: Liu Yang, Yongzhong Han, Liang Liu, Xiaoyan Jiang, Ying Li, Jihan Huang.
Software: Liu Yang, Yongzhong Han.
Supervision: Qianmin Su.
Writing – original draft: Liu Yang.
Writing – review & editing: Yongzhong Han, Liang Liu, Xiaoyan Jiang, Jihan Huang, Qianmin Su.
References
1.
Akhondzadeh S. The importance of clinical trials in drug development. Avicenna J Med Biotechnol. 2016;8(4):151. PMID: 27920881
2.
Hargreaves B. Clinical trials and their patients: the rising costs and how to stem the loss. 2016. [cited 2025 Nov8].
https://pharmafile.com/features/clinical-trials-and-their-patients-rising-costs-and-how-stem-loss/
3.
Campbell MK, Snowdon C, Francis D, Elbourne D, McDonald AM, Knight R, et al. Recruitment to randomised trials: strategies for trial enrollment
and participation study. The STEPS study. Health Technol Assess. 2007;11(48):iii, ix–105. https://doi.org/10.3310/hta11480 PMID: 17999843
4.
PharmaVoice T. type [PharmaVOICE]; 2008 [cited 2025 Nov 8]. https://www.pharmavoice.com/news/434/616293/
5.
Kalimutho M, Parsons K, Mittal D, López JA, Srihari S, Khanna KK. Targeted therapies for triple-negative breast cancer: combating a stubborn
disease. Trends Pharmacol Sci. 2015;36(12):822–46. https://doi.org/10.1016/j.tips.2015.08.009 PMID: 26538316
6.
Capili B. Selection of the Study Participants. Am J Nurs. 2021;121(1):64–7. https://doi.org/10.1097/01.NAJ.0000731688.58731.05 PMID:
33350703
7.
Han Y, Su Q, Liu L, Li Y, Huang J. Structural analysis and intelligent classification of clinical trial eligibility criteria based on deep learning and
medical text mining. J Biomed Inform. 2024;160:104753. https://doi.org/10.1016/j.jbi.2024.104753 PMID: 39603550
8.
Wang AY, Lancaster WJ, Wyatt MC, Rasmussen LV, Fort DG, Cimino JJ. Classifying clinical trial eligibility criteria to facilitate phased cohort
identification using clinical data repositories. AMIA Annu Symp Proc. 2018;2017:1754–63. PMID: 29854246
9.
Alanazi TM, Alduaiji N, Lhioui C, Hamdaoui R, Asklany S, Hamdi M, et al. A fair dividend approach for aggregating wearable sensor data to
improve electronic health records. PLoS One. 2025;20(7):e0327942. https://doi.org/10.1371/journal.pone.0327942 PMID: 40644470
10.
Alanazi MD, Kaaniche K, Albekairi M, Alanazi TM, Alanazi M, Abbas G. Graph attention neural network for advancing medical imaging by
enhancing segmentation and classification. Engineering Applications of Artificial Intelligence. 2025;161:112372.
https://doi.org/10.1016/j.engappai.2025.112372
11.
Wu F, Sun Y, Wang P, Hu F, Abbas G, Yousef A, et al. Enhanced u-net for lesion segmentation in whole-slide images: Integrating attention
mechanisms and multi-scale feature extraction. Ain Shams Engineering Journal. 2025;16(12):103748. https://doi.org/10.1016/j.asej.2025.103748
12.
Chaudhari N, Ravi R, Gogtay NJ, Thatte UM. Recruitment and retention of the participants in clinical trials: challenges and solutions. Perspect Clin
Res. 2020;11(2):64–9. https://doi.org/10.4103/picr.PICR_206_19 PMID: 32670830
13.
Weng C, Wu X, Luo Z, Boland MR, Theodoratos D, Johnson SB. EliXR: an approach to eligibility criteria extraction and representation. J Am Med
Inform Assoc. 2011;18 Suppl 1(Suppl 1):i116-24. https://doi.org/10.1136/amiajnl-2011-000321 PMID: 21807647
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
20/ 22

---

<!-- Page 21 -->

14.
Boland MR, Tu SW, Carini S, Sim I, Weng C. EliXR-TIME: a temporal knowledge representation for clinical research eligibility criteria. AMIA Jt
Summits Transl Sci Proc. 2012;2012:71–80. PMID: 22779055
15.
Murphy SN, Weber G, Mendis M, Gainer V, Chueh HC, Churchill S, et al. Serving the enterprise and beyond with informatics for integrating biology
and the bedside (i2b2). J Am Med Inform Assoc. 2010;17(2):124–30. https://doi.org/10.1136/jamia.2009.000893 PMID: 20190053
16.
Johnson EK, Broder-Fingert S, Tanpowpong P, Bickel J, Lightdale JR, Nelson CP. Use of the i2b2 research query tool to conduct a matched
case-control clinical research study: advantages, disadvantages and methodological considerations. BMC Med Res Methodol. 2014;14:16.
https://doi.org/10.1186/1471-2288-14-16 PMID: 24479726
17.
Dobbins NJ, Spital CH, Black RA, Morrison JM, de Veer B, Zampino E, et al. Leaf: an open-source, model-agnostic, data-driven web application
for cohort discovery and translational biomedical research. J Am Med Inform Assoc. 2020;27(1):109–18. https://doi.org/10.1093/jamia/ocz165
PMID: 31592524
18.
Yuan C, Ryan PB, Ta C, Guo Y, Li Z, Hardin J, et al. Criteria2Query: a natural language interface to clinical databases for cohort definition. J Am
Med Inform Assoc. 2019;26(4):294–305. https://doi.org/10.1093/jamia/ocy178 PMID: 30753493
19.
Hripcsak George, Duke Jon D., Shah Nigam H., Reich Christian G., Huser Vojtech, Schuemie Martijn J., et al. Observational Health Data Sciences
and Informatics (OHDSI): opportunities for observational researchers. Studies in Health Technology and Informatics. IOS Press; 2015.
https://doi.org/10.3233/978-1-61499-564-7-574
20.
Fang Y, Idnay B, Sun Y, Liu H, Chen Z, Marder K, et al. Combining human and machine intelligence for clinical trial eligibility querying. J Am Med
Inform Assoc. 2022;29(7):1161–71. https://doi.org/10.1093/jamia/ocac051 PMID: 35426943
21.
Park J, Fang Y, Ta C, Zhang G, Idnay B, Chen F, et al. Criteria2Query 3.0: leveraging generative large language models for clinical trial eligibility
query generation. J Biomed Inform. 2024;154:104649. https://doi.org/10.1016/j.jbi.2024.104649 PMID: 38697494
22.
Lee KH, Jang S, Kim GJ, Park S, Kim D, Kwon OJ, et al. Large language models for automating clinical trial criteria conversion to observational
medical outcomes partnership common data model queries: validation and evaluation study. JMIR Med Inform. 2025;13:e71252.
https://doi.org/10.2196/71252 PMID: 41100527
23.
Bae S, Kim D, Kim J, Choi E. Question answering for complex electronic health records database using unified encoder-decoder architecture. In:
Proceedings of Machine Learning for Health, 2021. p. 13–25.
24.
Park J, Cho Y, Lee H, Choo J, Choi E. Knowledge graph-based question answering with electronic health records. In: Proceedings of Machine
Learning Research. 2021. p. 36–53.
25.
Wang P, Shi T, Reddy CK. Text-to-SQL generation for question answering on electronic medical records. In: Proceedings of The Web Conference
2020. 2020. p. 350–61. https://doi.org/10.1145/3366423.3380120
26.
Pan Y, Wang C, Hu B, Xiang Y, Wang X, Chen Q, et al. A BERT-based generation model to transform medical texts to SQL queries for electronic
medical records: model development and validation. JMIR Med Inform. 2021;9(12):e32698. https://doi.org/10.2196/32698 PMID: 34889749
27.
Yu X, Chen T, Yu Z, Li H, Yang Y, Jiang X. Dataset and enhanced model for eligibility criteria-to-SQL semantic parsing. In: Proceedings of the 12th
Language Resources and Evaluation Conference (LREC 2020). 2020. p. 5829–37.
28.
Shao Z, Cai S, Lin R, Ming Z. Enhancing text-to-SQL with question classification and multi-agent collaboration. In: Findings of the Association for
Computational Linguistics: NAACL 2025. 2025. p. 4340–9. https://doi.org/10.18653/v1/2025.findings-naacl.245
29.
Chen H, Li X, He X, Chen A, McGill J, Webber EC, et al. Enhancing patient-trial matching with large language models: a scoping review of
emerging applications and approaches. JCO Clin Cancer Inform. 2025;9:e2500071. https://doi.org/10.1200/CCI-25-00071 PMID: 40489722
30.
Jin Q, Wang Z, Floudas CS, Chen F, Gong C, Bracken-Clarke D, et al. Matching patients to clinical trials with large language models. Nat
Commun. 2024;15(1):9074. https://doi.org/10.1038/s41467-024-53081-z PMID: 39557832
31.
Lee K, Mai Y, Liu Z, Raja K, Jun T, Ma M, et al. CriteriaMapper: establishing the automatic identification of clinical trial cohorts from electronic
health records by matching normalized eligibility criteria and patient clinical characteristics. Sci Rep. 2024;14(1):25387.
https://doi.org/10.1038/s41598-024-77447-x PMID: 39455879
32.
Ferber D, Hilgers L, Wiest I, Leßmann ME, Clusmann J, Neidlinger P, et al. type [arXiv]; 2024 [cited 2025 Nov 8].
https://doi.org/10.48550/arXiv.2407.13463
33.
Lewis M, Liu Y, Goyal N, Ghazvininejad M, Mohamed A, Levy O, et al. BART: denoising sequence-to-sequence pre-training for natural language
generation, translation, and comprehension. In: Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics. 2020. p.
7871–80. https://doi.org/10.18653/v1/2020.acl-main.703
34.
Singh A, Ehtesham A, Mahmud S, Kim JH. Revolutionizing mental health care through LangChain: a journey with a large language model. In:
Proceedings of the IEEE Computing and Communications Workshop and Conference (CCWC 2024). 2024. p. 73–8.
https://doi.org/10.1109/CCWC60511.2024.10427732
35.
University of Washington BioNLP Group. type [2024]. 2024; [cited 2025 Nov 8]. https://github.com/uw-bionlp/clinical-trials-gov-data
36.
OpenAI, JA, Steven A, Sandhini A, Lama A, Ilge A, et al. type [arXiv]; 2023 [cited 2025 Nov 8]. https://doi.org/10.48550/arXiv.2303.08774
37.
Zhong R, Yu T, Klein D. Semantic evaluation for text-to-SQL with distilled test suites. In: Proceedings of the 2020 Conference on Empirical
Methods in Natural Language Processing (EMNLP). 2020. p. 396–411. https://doi.org/10.18653/v1/2020.emnlp-main.29
38.
Gao D, Wang H, Li Y, Sun X, Qian Y, Ding B, et al. Text-to-SQL empowered by large language models: a benchmark evaluation. Proc VLDB
Endow. 2024;17(5):1132–45. https://doi.org/10.14778/3641204.3641221
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
21/ 22

---

<!-- Page 22 -->

39.
Raffel C, Shazeer N, Roberts A, Lee K, Narang S, Matena M, et al. Exploring the limits of transfer learning with a unified text-to-text transformer.
Journal of Machine Learning Research. 2020;21(1):1–67.
40.
Radford A, Wu J, Child R, Luan D, Amodei D, Sutskever I. type [OpenAI]; 2019. https://api.semanticscholar.org/CorpusID:160025533
41.
Lee J, Yoon W, Kim S, Kim D, Kim S, So CH, et al. BioBERT: a pre-trained biomedical language representation model for biomedical text mining.
Bioinformatics. 2020;36(4):1234–40. https://doi.org/10.1093/bioinformatics/btz682 PMID: 31501885
42.
Huang K, Altosaar J, Ranganath R. type [arXiv]; 2019 [cited 2025 Nov 8]. https://doi.org/10.48550/arXiv.1904.05342
43.
Chen S, Li Y, Lu S, Van H, Aerts HJWL, Savova GK, et al. Evaluating the ChatGPT family of models for biomedical reasoning and classification. J
Am Med Inform Assoc. 2024;31(4):940–8. https://doi.org/10.1093/jamia/ocad256 PMID: 38261400
44.
Herzig J, Nowak PK, Müller T, Piccinno F, Eisenschlos JM. type [arXiv]; 2020 [cited 2025 Nov 8]. https://doi.org/10.48550/arXiv.2004.02349
45.
Tai CeA, Tannier X. type [arXiv]; 2025. https://arxiv.org/abs/2501.11114
46.
Liu Y, Gu J, Goyal N, Li X, Edunov S, Ghazvininejad M, et al. Multilingual denoising pre-training for neural machine translation. Transactions of the
Association for Computational Linguistics. 2020;8:726–42. https://doi.org/10.1162/tacl_a_00343
PLOS One https://doi.org/10.1371/journal.pone.0341827
February 12, 2026
22/ 22

---
