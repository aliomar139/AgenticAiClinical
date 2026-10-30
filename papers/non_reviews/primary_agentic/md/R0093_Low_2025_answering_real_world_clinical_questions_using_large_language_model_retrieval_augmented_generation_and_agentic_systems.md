---
title: "Answering real-world clinical questions using large language model, retrieval-augmented generation, and agentic systems."
first_author: "Low"
year: 2025
doi: "10.1177/20552076251348850"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0093_Low_2025_answering_real_world_clinical_questions_using_large_language_model_retrieval_augmented_generation_and_agentic_systems.pdf"
total_pages: 11
---

# Answering real-world clinical questions using large language model, retrieval-augmented generation, and agentic systems.

**Authors/First Author:** Low  
**Year:** 2025  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1177/20552076251348850  
**Source PDF:** [R0093_Low_2025_answering_real_world_clinical_questions_using_large_language_model_retrieval_augmented_generation_and_agentic_systems.pdf](../pdf/R0093_Low_2025_answering_real_world_clinical_questions_using_large_language_model_retrieval_augmented_generation_and_agentic_systems.pdf)

---

<!-- Page 1 -->

Answering real-world clinical questions
using large language model,
retrieval-augmented generation,
and agentic systems
Yen Sia Low1,*, Michael L Jackson1,*
, Rebecca J Hyde1, Robert E Brown1,
Neil M Sanghavi1
, Julian D Baldwin1
, C William Pike1, Jananee Muralidharan1
,
Gavin Hui1,2, Natasha Alexander3, Hadeel Hassan4,5
, Rahul V Nene6
,
Morgan Pike7, Courtney J Pokrzywa8, Shivam Vedak9, Adam Paul Yan3
,
Dong-han Yao10
, Amy R Zipursky3, Christina Dinh1, Philip Ballentine1
,
Dan C Derieg1, Vladimir Polony1, Rehan N Chawdry1, Jordan Davies1, Brigham B Hyde1,
Nigam H Shah1,9
and Saurabh Gombar1,11
Abstract
Objective: The practice of evidence-based medicine can be challenging when relevant data are lacking or difﬁcult to con-textualize for a speciﬁc patient. Large language models (LLMs) could potentially address both challenges by summarizing
published literature or generating new studies using real-world data.
Materials and Methods: We submitted 50 clinical questions to ﬁve LLM-based systems: OpenEvidence, which uses an
LLM for retrieval-augmented generation (RAG); ChatRWD, which uses an LLM as an interface to a data extraction and
analysis pipeline; and three general-purpose LLMs (ChatGPT-4, Claude 3 Opus, Gemini 1.5 Pro). Nine independent phy-sicians evaluated the answers for relevance, quality of supporting evidence, and actionability (i.e., sufﬁcient to justify or
change clinical practice).
Results: General-purpose LLMs rarely produced relevant, evidence-based answers (2–10% of questions). In contrast, RAG-based and agentic LLM systems, respectively, produced relevant, evidence-based answers for 24% (OpenEvidence) to 58%
(ChatRWD) of questions. OpenEvidence produced actionable results for 48% of questions with existing evidence, com-pared to 37% for ChatRWD and <5% for the general-purpose LLMs. ChatRWD provided actionable results for 52% of
questions that lacked existing literature compared to <10% for other LLMs.
Discussion: Special-purpose LLM systems greatly outperformed general-purpose LLMs in producing answers to clinical
questions. Retrieval-augmented generation-based LLM (OpenEvidence) performed well when existing data were
available, while only the agentic ChatRWD was able to provide actionable answers when preexisting studies were
lacking.
1Atropos Health, New York, NY, USA
2Department of Medicine, University of California, Los Angeles, CA, USA
3Department of Pediatrics, The Hospital for Sick Children, Toronto,
Ontario, Canada
4Division of Hematology/Oncology, The Hospital for Sick Children,
Toronto Ontario, Canada
5Program in Child Health Evaluative Sciences, Peter Gilgan Centre for
Research and Learning, The Hospital for Sick Children, Toronto, Ontario,
Canada
6Department of Emergency Medicine, University of California, San Diego,
CA, USA
7Department of Emergency Medicine, University of Michigan, Ann Arbor,
MI, USA
8Department of Surgery, Columbia University, New York, NY, USA
9Division of Clinical Informatics, Stanford University, Stanford,
CA, USA
10Department of Emergency Medicine, Stanford University, Stanford, CA,
USA
11Department of Pathology, Stanford University, Stanford, CA, USA
*Coﬁrst authors.
Corresponding author:
Michael L Jackson, Atropos Health, 169 Madison Ave, Suite 2242,
New York, NY 10016, USA.
Email: mike@atroposhealth.com
Creative Commons NonCommercial-NoDerivs CC BY-NC-ND: This article is distributed under the terms of the Creative Commons
Attribution-NonCommercial-NoDerivs 4.0 License (https://creativecommons.org/licenses/by-nc-nd/4.0/) which permits non-commercial use, reproduction and distribution of the work as published without adaptation or alteration, without further permission provided the
original work is attributed as speciﬁed on the SAGE and Open Access page (https://us.sagepub.com/en-us/nam/open-access-at-sage).
Original research article
DIGITAL HEALTH
Volume 11: 1–11
© The Author(s) 2025
Article reuse guidelines:
sagepub.com/journals-permissions
DOI: 10.1177/20552076251348850
journals.sagepub.com/home/dhj

---

<!-- Page 2 -->

Conclusion: Synergistic systems combining RAG-based evidence summarization and agentic generation of novel evi-dence could improve the availability of pertinent evidence for patient care.
Keywords
Artiﬁcial intelligence, cohort study, evidence-based medicine, large language models, retrieval-augmented generation
Received: 14 December 2024; accepted: 17 May 2025
Background and signiﬁcance
Evidence-based medicine, in which decisions about patient
care are purposefully made using the best available evi-dence, has been the standard for the last three decades.1
However, in some specialties less than 20% of daily med-ical decisions are supported by quality evidence.2,3 The
gap between the needed and available evidence in care deci-sions is driven by two issues. First, clinical trials often lack
generalizability4 to complex patients who often fail to qual-ify for trials.5,6 This creates a need for timely and relevant
real-world evidence (RWE) to guide care and treatment
decisions.7,8 Second, even when studies exist, they can
have conﬂicting ﬁndings arising from heterogeneous
patient populations, study designs of variable quality, or
nonstandard endpoints. These factors make it difﬁcult to
compile research ﬁndings into speciﬁc recommendations
for a given patient.9,10 As a result, physicians often require
either summarized evidence from reliable sources or custom
evidence generated speciﬁcally for the patient in front of
them.8,11
Large language models (LLMs) are increasingly studied
for their ability to answer questions in various medical
domains.12,13 Large language models have displayed impres-sive performance summarizing relevant literature14–16 and
responding to natural language queries. However, they are
prone to hallucinating reference materials or treatment guide-lines17,18 and may produce “recommendations” that are satir-ical, inappropriate,19 or misaligned with evidence-based
guidelines.20
One approach to adapt LLMs for summarizing evidence is
the use of retrieval-augmented generation (RAG), where an
LLM is used to compile information retrieved from curated
knowledge sources.21 A clinician could submit a clinical
question to an LLM and receive summaries of relevant
research articles and practice guidelines retrieved from the
knowledge base. This approach is used by OpenEvidence
(https://www.openevidence.com) to answer clinical queries
via RAG using an LLM. In such a RAG system, the answers
are limited to preexisting evidence sources.
Alternatively, an agentic system for on-demand evidence
could use an LLM as a natural language interface to an evi-dence generation platform with access to medical record
data.22 In such an agentic system, the LLM would serve
as a copilot to pass clinical intent to an underlying purpose-built engine for generating evidence.8,11 ChatRWD™
(https://www.atroposhealth.com/chatrwd) is one such sys-tem. Its LLM-driven user interface translates clinical
queries into a structured population–intervention–control–
outcome (PICO)23 study design for processing through a
causal inference engine that can generate on-demand
RWE8 in response to the question.
In this study, we assessed the ability of OpenEvidence
and ChatRWD to provide treatment recommendations in
response to clinical questions that might arise in the context
of care delivery. As a baseline, and to simulate how health-care professionals may conveniently turn to the more
widely available LLMs, we also assessed the ability of three
off-the-shelf LLMs (ChatGPT-4, Claude 3 Opus, and
Gemini Pro version 1.5) to answer the same questions.
We submitted 50 clinical questions to each of the ﬁve sys-tems. The generated answers were evaluated by a panel of
nine clinicians. We hypothesized that OpenEvidence and
ChatRWD would outperform the LLMs. We further
hypothesized that OpenEvidence would perform well on
questions where existing evidence was likely present, while
ChatRWD would be the only system capable of providing
RWE when relevant published literature was lacking.
Materials and methods
Figure 1 outlines the evaluation process. First, we selected
50 questions as the basis for evaluation (Question Selection)
then submitted them to ChatGPT-4, Claude 3 Opus, Gemini
1.5 Pro, OpenEvidence, and ChatRWD. All of the
LLM-based systems except ChatRWD provided supporting
citations that were checked for hallucinations (Citation
Review). Because ChatRWD performs a new study on
demand, the intermediate code generated by ChatRWD
for patient cohorts was reviewed by trained clinical infor-maticians (Study Integrity Review). The output of each sys-tem was graded according to a standard medical rubric by a
panel of clinicians (Clinical Review).
Question selection
We selected 50 questions (Supplemental Table 1) that were
either submitted to Atropos Health by physicians requesting
2
DIGITAL HEALTH

---

<!-- Page 3 -->

evidence for clinical decisions or inspired by such ques-tions. All questions met the following criteria:
•
Answerable using a cohort study design;
•
All four PICO components can be fully deﬁned;
•
Control group is an active comparator rather than
absence of treatment;
•
Question is not evaluating treatment route, dosage,
duration, or line of therapy;
•
Intervention does not require washout from prior
intervention.
Because we hypothesized that performance of the mod-els may differ based on whether the questions had existing
answers in the literature, we oversampled novel questions in
selecting our question set. Novelty was determined by a
consensus vote among three independent reviewers who
searched the medical literature for keywords from each
question (Supplemental Table 1).
Response generation
Large language models. We used three general-purpose
LLMs (ChatGPT-4 [2 May 2024], Claude 3 Opus
[20240229], and Gemini 1.5 Pro [001]) to produce answers
to the selected clinical questions. OpenAI’s ChatGPT-424 is
an instruction-tuned pretrained transformer model designed
to produce human-like text in response to natural language
instructions. Anthropic’s Claude25 is a suite of AI language
and image models trained within a governance framework
of prespeciﬁed rules and principles for generative output.
Gemini26 from Google is a suite of natively multimodal
AI models designed to interact with and generate multiple
data types including text, audio, and images.
We submitted questions to ChatGPT, Claude, and
Gemini via their REST APIs. We provided a standardized
prompt followed by the clinical question (Supplemental
Table 2). Inspired by previous research,27 the prompt direc-ted the model to serve as a helpful assistant with medical
expertise. Additionally, to facilitate evaluation and under-stand LLM reasoning, we speciﬁcally asked the models to
cite any referenced studies and respond with “I do not
know the answer” when that were the case. Large language
model responses are found in Supplemental Table 3.
OpenEvidence. OpenEvidence uses an LLM for RAG with
different types of medical literature, including PubMed arti-cles and FDA drug labels to answer clinical questions sub-mitted via the web or its API.28 Using RAG on existing
medical literature in this manner reduces the likelihood of
hallucinating information because OpenEvidence can sum-marize the relevant literature retrieved and present the con-clusions to the requester. The ﬁnal output includes
references to the papers identiﬁed in the literature search.
To evaluate OpenEvidence, we submitted each of the 50
plain English clinical questions through their API and
checked the citations provided (Citation Review).
ChatRWD. The core of ChatRWD is an advanced cohorting
engine for selecting patients and data29 coupled with a cau-sal inference engine for automated statistical analysis.8
ChatRWD
adds
four
steps
to
this
system:
(1)
Chain-of-Thought prompting to convert plain English ques-tions into PICO format, classify the study design, and per-form named entity recognition, (2) semantic search of a
curated phenotype library, (3) generation of Temporal
Query Language (TQL)29 code to do the cohort selection
and invoke an underlying purpose-built platform for statis-tical analyses, and (4) summarization of ﬁndings from stat-istical analyses (https://www.atroposhealth.com/chatrwd).
Users can conﬁrm and modify the inferred PICO as well
Figure 1. Evaluation process.
Low et al.
3

---

<!-- Page 4 -->

as
the
retrieved
phenotypes
via
a
web
interface
(Supplemental Figure 1) before the study is executed.
The phenotype library deﬁnes nearly 2000 diseases and
conditions based on procedure codes, diagnosis codes, medi-cation prescriptions, and/or laboratory tests and results. The
deﬁnitions are curated by physicians and subject matter
experts; where possible, deﬁnitions are sourced from pub-lished frameworks such as the Observational Health Data
Sciences and Informatics initiative. For example, the pheno-type “metastatic solid tumor” is deﬁned based on ICD9 codes
196-199 or ICD10 codes C77-C80. The phenotype “amputa-tion lower extremity leg” is deﬁned based on CPT codes
27290,
27295,
27590,
27592,
27594,
27596,
28598,
27880-27882, 27884, 27886, 27888, 27889, 28800, 28805,
28810, 28820, 28825, 28111-28113, and 27591. The pheno-type “stage 3a chronic kidney disease” is deﬁned based on
values between 45 and 59 mL/min/172 m2 for LOINC codes
33914-3, 48642-3, 48643-, 50210-4, 62238-1, 69405-9,
98979-8, 76633-7, 77147-7, 98980-6, 88293-6, 88294-4.
The data source used with ChatRWD (Eversana’s
Electronic Health Record Integrated Database) consisted
of electronic health records of 159 million patients from
outpatient and inpatient providers in the United States,
including structured medication, laboratory, procedure,
and diagnosis data.
Evaluation of AI-generated responses
Citation review. Four of the LLM systems tested (ChatGPT,
Claude, Gemini, and OpenEvidence) can cite from the
medical literature. We checked the validity of these cita-tions before passing the responses on to our clinical
reviewers (Clinical Review). Since OpenEvidence pro-vides links for each citation, we were able to verify the
citations by conﬁrming that each link directed to the
appropriate study. For the general LLMs, we veriﬁed cita-tions by determining if the relevant article could be located
on PubMed. For any citations that were still unmatched,
we checked the provided URL from the LLM, if any.
Citations still unmatched at that point were considered to
be hallucinations.
Study integrity review. ChatRWD does not return citations
because the study is run on-demand using RWD. Therefore,
we conducted a Study Integrity Review instead. ChatRWD
involves rule-based generation of TQL code29 deﬁning a
study cohort. For each of the 50 questions, two medical infor-maticists reviewed the phenotypes and the TQL code for each
PICO element to ensure their appropriateness, selecting from
one of three grades: incorrect, not ideal but acceptable, good.
The phenotypes were scrutinized to ensure there were no
inappropriate inclusions or omissions in order to accurately
answer the research question. The study’s overall appropriate-ness and the primary cause of failure to answer the research
question if any was noted.
Clinical review. Nine physicians across several specialties
graded the responses from all ﬁve LLM systems using a
standardized rubric (Supplemental Table 4). None of the
reviewers were employees of either Atropos Health or
OpenEvidence. Before grading, all reviewers underwent
training on the use of the rubric using several case studies.
Reviewers graded answers along with three primary dimen-sions (response generation, relevance, and evidence quality)
to which reviewers had to rate: “yes,” “no,” or optionally
“mixed” for the relevance and evidence quality dimensions.
Because we speciﬁcally prompted “If you do not know the
answer, respond with ‘I do not know the answer’,” such a
response was deemed as “no response.” To judge relevance,
reviewers had to determine if the response explicitly
answered the question at hand. For evidence quality, the
reviewers had to determine if the cited studies exist (see
Citation Review) and if so, were they appropriate and of
high quality (e.g., sufﬁcient cohort size, appropriate
PICO, and analysis).
We also asked reviewers to evaluate the actionability of
each response. As described in the rubric, a response was
considered actionable if it was of sufﬁcient relevance and
quality to justify or change clinical practice. Additionally,
after reviewing all ﬁve responses to each question,
reviewers were asked which was the best response.
Because the various LLM systems all have easily identi-ﬁable response structures, the physicians were not blinded
to the system that generated the answer. The physicians
reviewed the content independently and were not able to
see the responses of their peers.
Data analysis
We ﬁrst aggregated the ratings along with the three primary
dimensions from the nine clinical reviewers based on a
majority vote. From the combination of these aggregated
ratings, we then binned each response into one of the ﬁve
exhaustive and mutually exclusive response categories
according to the logic shown in Table 1.
We considered a given response to be actionable if at
least ﬁve reviewers classiﬁed it as high enough quality to
justify or change practice. The response receiving the high-est number of votes from the nine reviewers was deemed the
‘best’, with ties being allocated to both equivalent LLM
systems.
To test the hypothesis that ChatRWD and OpenEvidence
would outperform the other models, we deﬁned the highest
response category (“Relevant & Evidence-Based,” Table 1)
as a success and compared success proportions between the
ﬁve models using a chi-square test. If this test indicated a
signiﬁcant difference between models, we performed
Fisher’s exact test between each pair of models, using the
Holm–Bonferroni correction for multiple comparisons.
We performed the same process for actionable results.
4
DIGITAL HEALTH

---

<!-- Page 5 -->

We calculated the inter-rater agreement on response cat-egory, best model, and actionable metrics using Fleiss’
Kappa.30 For each of the ﬁve LLM systems, we assessed
LLM-speciﬁc inter-rater reliability of the nine clinical
reviewers across 50 questions. We also computed overall
inter-rater agreement across all 250 combinations of the
50 clinical questions and ﬁve LLM systems.
As a post hoc analysis, we examined the concordance
between ChatRWD and OpenEvidence as these two LLM
systems were most commonly rated as actionable.
Results
Relevance, evidence, and actionability
The RAG and agentic systems produced answers for 86%
(OpenEvidence) and 94% (ChatRWD) of the questions
(Table 1, Supplemental Figure 2), compared to 58–78%
of
questions
in
the
three
general-purpose
LLMs
(Supplemental Table 3) used for benchmarking. The phys-ician reviewers found that OpenEvidence and ChatRWD
produced relevant, evidence-based answers for 24% and
58% of the questions, respectively. For comparison, the
physician reviewers rarely judged answers from the
general-purpose LLMs to be relevant and evidence-based,
meeting this standard for 2–10% of the responses. This pat-tern of differences was statistically signiﬁcant (p < 0.0001
by chi-square test). In pairwise comparisons, ChatRWD’s
rate of relevant, evidence-based answers was signiﬁcantly
higher than the general-purpose LLMs (p < 0.0001 by
Fisher exact test for all comparisons) and OpenEvidence
(p = 0.007);
OpenEvidence
signiﬁcantly
outperformed
Gemini
(p = 0.011)
but
not
the
other
models
(Supplemental Table 5).
For the stricter criterion of actionability, where the
reviewers judged the answers to be of sufﬁcient quality to jus-tify or change clinical practice, the reviewers rarely found the
LLM answers (2–4%) to be actionable, while answers from
OpenEvidence (30%) and ChatRWD (44%) were more often
judged to be actionable (Table 2). This pattern of differences
was also statistically signiﬁcant (p<0.0001 by chi-square
test); ChatRWD and OpenEvidence each signiﬁcantly outper-formed the general-purpose LLMs in pairwise comparisons (p
< 0.009 for all) but were not signiﬁcantly different from each
other (p= 0.21) (Supplemental Table 5). When reviewers
decided which answer was the best, ChatRWD was the
most common choice on 60% of the questions, followed by
OpenEvidence (46%) (Table 2). ChatGPT, Gemini, or
Claude were never the most common choice for best answer.
Failure analysis
We tallied the reasons the clinical reviewers rated answers
as lacking either relevance or evidence (Table 3). For
ChatRWD, the most common problem was misspeciﬁcation
of the study design (44.7%, Table 3). Misspeciﬁcation by
Table 1. Clinical review results: response category.
Response category
Dimensions*
ChatGPT
Claude
Gemini
Open-evidence
ChatRWD
Answer
generated
Relevant
Evidence-based
Not generated
No
N.A.
N.A.
42%
22%
36%
14%
6%
Generated but not
relevant
Yes
No
N.A.
4%
2%
4%
0%
6%
At least partially
relevant, not
evidence-based
Yes
Mixed or
Yes
No
14%
54%
34%
0%
2%
At least partially
relevant, partially
evidence-based
Yes
Mixed or
Yes
Mixed or Yes
30%
12%
24%
62%
28%
Relevant &
evidence-based
Yes
Yes
Yes
10%
10%
2%
24%
58%
Total
100%
100%
100%
100%
100%
*Yes: when 5+ Reviewers responded with “Yes.”
Mixed or Yes: when 5+ Reviewers responded with “Yes” or “Mixed.”
No: when <5 Reviewers responded with “Yes” or “Mixed.”
N.A.: not applicable.
Low et al.
5

---

<!-- Page 6 -->

Table 2. Clinical review results: actionable and best answers.
Qualitative assessment
ChatGPT
Claude
Gemini
Open-evidence
ChatRWD
Actionable
4%
4%
2%
30%
44%
Best
0%
0%
0%
46%
60%
Table 3. Clinical review results: failure analysis by issue.
ChatGPT
Claude
Gemini
Open-evidence
ChatRWD
1. Response generation
Number of possible questions as basis
50
50
50
50
50
Response generated
58.0%
78.0%
64.0%
86.0%
94.0%
No response generated
42.0%
22.0%
36.0%
14.0%
6.0%
2. Relevance
Number of answered questions as basis
29
39
32
43
47
Relevant
27.6%
76.9%
46.9%
27.9%
74.5%
Partially relevant
65.5%
20.5%
15.6%
72.1%
19.1%
Not relevant
6.9%
2.6%
6.3%
0.0%
6.4%
Relevance issues, if anya
Study misspeciﬁcation
37.9%
10.3%
9.4%
7.0%
44.7%
Major
3.4%
0.0%
0.0%
0.0%
19.1%
Minorb
34.5%
10.3%
9.4%
7.0%
25.5%
Incomplete answer
3.4%
2.6%
6.3%
4.7%
4.3%
3. Evidence quality
Number of (partially) relevant responses as basis
27
38
30
43
44
Evidence-based
51.9%
18.4%
6.7%
86.0%
84.1%
Partially evidence-basedb
22.2%
10.5%
36.7%
14.0%
13.6%
Not evidence-based
25.9%
71.1%
56.7%
0.0%
2.3%
Evidence issues, if anya
Small cohort size
-
-
-
-
4.5%
Citation hallucinated and/or irrelevant
40.7%
78.9%
80.0%
2.3%
-
aIssue details were optional, allowed for multiple selection, and tallied only if 5+ reviewers noted that issue.
bRelevant issues were classiﬁed minor if reviewers rated relevance as “mixed—still useful, but not exact.”
6
DIGITAL HEALTH

---

<!-- Page 7 -->

ChatRWD usually stemmed from ill-deﬁned phenotypes
and sometimes from logical errors (e.g., misinterpreting
“and” for “or” logic in drug combinations). Examples of
ChatRWD phenotyping errors were including antibiotics
in a question about migraine medications or including upper
extremities in questions about surgery for lower extremities.
The general-purpose LLMs’ most common failure was the
inclusion of hallucinated or irrelevant citations. Systematic
searching of PubMed and LLM-generated URLs identiﬁed cit-ation errors in 40–80% of relevant answers (Table 3). Over 40%
of all citations from Claude and Gemini could not be located on
PubMed,
as
well
as
25.5%
of
ChatGPT’s
citations
(Supplemental Table 6). As an example, in response to a ques-tion on body mass index after hormonal contraceptive use,
Gemini responded with a plausible combination of article
author, title, and journal (Bonny A.E.; American Journal of
Obstetrics and Gynecology; Weight gain in adolescents receiv-ing depot medroxyprogesterone acetate) which does not exist.
When the answers by LLMs were deemed less relevant,
it was often due to minor study misspeciﬁcation such as the
study population (e.g., ulcerative colitis) not being fully
relevant to the question (e.g., Crohn’s disease). Of note,
OpenEvidence rarely misinterpreted the questions and did
not hallucinate citations.
Qualitatively, the reviewers found little value in the
responses from the general-purpose LLMs (Supplemental
Table 7). As one reviewer noted, “Claude, Gemini, and
ChatGPT often produce hallucinations and factually incor-rect information, necessitating independent veriﬁcation of
all data provided.” Two reviewers noted that the advice
from these LLMs could be potentially fatal. The reviewers
were more favorable toward ChatRWD and OpenEvidence:
“ChatRWD and OpenEvidence generated the most consist-ently relevant/robust responses.”
Inter-rater reliability
Inter-rater reliability across the key metrics was found to be
fair to moderate (Supplemental Table 8): Fleiss’ Kappa sta-tistics of 0.38 and 0.31 (fair) for actionability and best
answer, respectively, and 0.56 (moderate) for response cat-egories. Within each LLM system, the inter-rater reliability
for response category ranged from fair (ChatRWD: 0.30;
OpenEvidence: 0.38) to good (Gemini: 0.63).
The role of question novelty
We
hypothesized
that
ChatRWD
would
outperform
OpenEvidence on novel questions for which ChatRWD
can perform on-demand studies. We stratiﬁed questions
by their novelty and compared the relative performance of
ChatRWD
and
OpenEvidence
(Figure
2,
Table
4).
Among the novel questions, ChatRWD could produce
answers that were actionable (52.2%) as well as answers
that were relevant and evidence-based (65.2%). When faced
with novel questions, OpenEvidence was rarely able to pro-duce actionable answers (8.7%) or answers that were rele-vant and evidence-based (8.7%).
Conversely, on questions that have existing literature,
the comparative gap narrowed (37% relevant and evidence-based, 48.2% actionable by OpenEvidence vs. 51.9% rele-vant and evidence-based, 37.0% actionable by ChatRWD).
ChatRWD was more likely to generate answers of varying
quality while OpenEvidence would, at worst, provide par-tially
relevant
and
partially
evidence-based
answers
(Figure 2, Table 4, Supplemental Figure 3). ChatRWD
and OpenEvidence were complementary: the frequency of
actionable answers increased from 30% for OpenEvidence
alone and 44% for ChatRWD alone to 60% for the two
combined (Table 4).
Reviewers also noticed a difference between the
ChatRWD and OpenEvidence based on the novelty of the
questions. One reviewer remarked, “I tended to favor
OpenEvidence as its cited studies were both peer-reviewed
and generally had more robust study designs (e.g., system-atic reviews, RCTs). ChatRWD was most helpful when no
studies existed in the published literature for the exact
query” (Supplemental Table 7).
Discussion
To practice evidence-based medicine, physicians are best
supported with rapid access to reliable summaries of trusted
literature and tools for generating on-demand evidence to
support the decision at hand. We demonstrated that special-purpose LLM systems, when augmented with specialized
knowledge (24%, OpenEvidence) or a causal inference
engine (58%, ChatRWD), far outperformed off-the-shelf
LLMs (2–10%) in producing relevant and evidence-based
answers for the clinical questions examined.
Several factors contributed to the poor performance of
general-purpose LLMs in this setting of generating RWE.
First, LLMs hallucinate31 and use noncredible sources.
Large language models struggle with appraising sources
for relevance, quality, and trustworthiness, a critical task
for RWE. Particularly harmful is when LLMs are so adept
at mimicking the corpora they have been trained on that it
becomes difﬁcult to distinguish fact from ﬁction. We
observed that probable authors, journals, and article titles
were often composed together into nonexistent citations,
making up nearly 40% of citations reported. Further,
general-purpose LLMs are not designed for the complex
tasks required for RWE generation: study design classiﬁca-tion, PICO extraction, and clinical named-entity recogni-tion.
Even
LLMs
that
perform
well
on
medical
benchmarks such as the United States Medical Licensing
Examination32 may not generalize across all medical
tasks.33 Finally, an LLM cannot provide responses to novel
medical questions whose answer is in content created after
the LLM’s most recent training completion date. One
Low et al.
7

---

<!-- Page 8 -->

solution is using RAG to augment an LLM with external
data sources like the PubMed knowledge base to provide
recent evidence sources to draw from, as OpenEvidence
has demonstrated.
However, because there is a considerable time lag
between asking a clinical question and publishing a com-parative study to answer the question, relying only on
past studies is inadequate. Given that almost half of our
selected questions were novel at the time of this study, there
is a need to rapidly conduct new studies on demand. These
new studies are motivated by patients with speciﬁc preexist-ing conditions and medications who do not qualify for clin-ical trials. It is precisely because clinicians struggle to ﬁnd
relevant and high-quality evidence for such real-world
patients that studies have to be performed on demand.34
Thus, it is unsurprising that ChatRWD, speciﬁcally designed
to conduct comparative studies on demand, outperformed the
general LLMs and the RAG-based OpenEvidence for novel
questions. This makes OpenEvidence and ChatRWD comple-mentary. OpenEvidence can provide relevant, evidence-based
responses to questions where literature already exists, often
making use of high-quality sources such as randomized con-trolled
trials
and
meta-analyses.
On
the
other
hand,
ChatRWD can generate new evidence for questions that have
not previously been studied in the published literature. In com-bination, these two tools provided relevant, evidence-based
answers to 66% of the questions and were deemed actionable
60% of the time.
Several limitations of this study are worth noting.
Foremost is that we restricted our clinical questions to those
potentially answerable using RWD: speciﬁcally, treatment
comparisons that could be assessed with a cohort study
design and that used phenotypes already in our phenotype
library. As a result, this study focused mainly on questions
that lend themselves to comparative effectiveness studies.
An analysis focused on different types of questions, such
Figure 2. Performance of large language model (LLM) systems stratiﬁed by question novelty.
8
DIGITAL HEALTH

---

<!-- Page 9 -->

as listing drug–drug interactions, could give different
results. Second, it was not possible to blind the reviewers
to the models because each model has a distinctive output
format. This means we could not control for possible
reviewer preference for a given model. Additionally, the
novelty rate of the questions may differ in other contexts.
We also note that we observed only fair inter-rater reliabil-ity across the core measures; this indicates that a different
group of reviewers might change the speciﬁc percentages.
However, the overall trends will likely hold. Also, we did
not consider domain-speciﬁc LLMs ﬁnetuned on medical
knowledge which may fare better than the general LLMs
we used.35 ChatRWD was allowed access to a single data
source from the United States due to data rights considera-tions, and results may be different if evaluated using other
RWD sources, including data from another country.
We also note two limitations related to the prompting
strategy for the general-purpose LLMs. First, these models
were prompted using a standard but generic prompt.
Optimizing the prompt for each model could potentially
improve the performance of these systems. Second, ques-tions were submitted to the general-purpose LLMs pro-grammatically
without
any
iterative
revision.
This
contrasts with ChatRWD, which uses an interactive inter-face to help correct the inferred PICO and phenotypes
(Supplemental Figure 1). We chose this approach to mimic
what we expected to be the typical use case for each model.
ChatRWD is interactive by nature, so a user would experi-ence the interactive prompting. In contrast, the typical
“null” result from the general-purpose LLMs was along
with the lines of, “I’m sorry, but I couldn’t ﬁnd any study
comparing [outcome] between patients with [condition]
who were treated with [treatment] or [comparator]”
(Supplemental Table 3). We expected that many users
would not attempt to reprompt the LLM after such an
answer, so did not include that in our study. However, it
is possible that reprompting the general-purpose LLMs
could improve their performance.
Conclusion
Pertinent evidence remains difﬁcult to obtain for many
patient care decisions. Challenges in obtaining evidence
stem from two sources: (1) nearly 80% of care decisions
lack high-quality evidence due to no speciﬁc study being
available2 and (2) difﬁculty in contextualizing available
studies for the speciﬁc intricacies of the patient at hand.
While LLMs excel at summarizing and contextualizing
existing literature, either internalized during training or
retrieved from external RAG sources, they cannot perform
new real-world studies for the exact question at hand unless
integrated with a causal inference engine to do so. By evalu-ating the response of ﬁve LLMs and having independent
reviewers evaluate them for relevance, evidence, and
actionability, we demonstrated general-purpose LLMs are
not ﬁt for the task of providing evidence for clinical deci-sions. However, a combination of purpose-built literature
retrieval and an agentic system to perform on-demand stud-ies can do a fair job of surfacing relevant, evidence-based,
and actionable responses. As these systems continue to
improve, it is likely they can be integrated into the physician
workﬂow to enable true evidence-based practice at the point
of care.
Acknowledgments
The authors thank OpenEvidence for technical support and per-mission to use their platform.
ORCID iDs
Michael L Jackson
https://orcid.org/0000-0002-2340-0256
Neil M Sanghavi
https://orcid.org/0009-0001-8043-7207
Julian D Baldwin
https://orcid.org/0009-0008-0446-4271
Jananee Muralidharan
https://orcid.org/0000-0003-1437-7717
Hadeel Hassan
https://orcid.org/0000-0002-8266-1659
Rahul V Nene
https://orcid.org/0000-0002-0093-4714
Adam Paul Yan
https://orcid.org/0000-0001-8300-3095
Dong-han Yao
https://orcid.org/0000-0002-5468-807X
Philip Ballentine
https://orcid.org/0009-0007-3596-6453
Nigam H Shah
https://orcid.org/0000-0001-9385-7158
Saurabh Gombar
https://orcid.org/0000-0002-5581-8569
Ethical considerations
This study uses only de-identiﬁed healthcare data, wherein the data
provider has no involvement in the research and the research team
Table 4. OpenEvidence and ChatRWD performance overall and
stratiﬁed by question novelty, separately, and combined.
OpenEvidence
ChatRWD
Combined
All questions
Relevant &
evidence-based
24.0%
58.0%
66.0%
Actionable
30.0%
44.0%
60.0%
Questions addressed in existing research
Relevant &
evidence-based
37.0%
51.9%
63.0%
Actionable
48.2%
37.0%
66.7%
Novel questions
Relevant &
evidence-based
8.7%
65.2%
69.6%
Actionable
8.7%
52.2%
52.2%
Low et al.
9

---

<!-- Page 10 -->

has no access to linking data that could identify patients. As such,
this study is exempt from institutional review board review.
Author contributions
SG, NHS, BH, YL, and NS conceived of the study, deﬁned the
main outcomes and measures. YL, MLJ, RH, and RB drafted
the manuscript. NS, JB, and SG selected the questions and ran
them
through
ChatRWD.
CD
ran
the
questions
through
OpenEvidence. RH designed the LLM prompts and ran the ques-tions through the general LLMs. RH and SG medical reviewers
searched the literature to corroborate the responses from the
LLM systems. SG, JM, and NS reviewed the inferred PICO and
TQL code. The PICO and TQL evaluation criteria were designed
by SG and NS. The medical review rubric was designed by SG,
RH, NS, JB, and YL. SG trained the clinical reviewers, NA,
HH, RN, MP, CJP, SV, AY, DY, and AZ who performed the clin-ician review. RH analyzed and summarized the results from the
PICO, TQL, clinical reviews with guidance from YL, MLJ, RB,
NS, and SG. CWP, MLJ, and YL classiﬁed the questions by nov-elty based on literature searches. The phenotype library was
adapted for the study by JB, RB, JM, SG, NS, VP, YL, and PB.
ChatRWD was adapted for the study by NS, YL, RB, JB, RC,
and JD. A copy of the data for ChatRWD was prepared for this
study by DD. All authors reviewed, edited, and approved the ﬁnal
manuscript.
Funding
The authors disclosed receipt of the following ﬁnancial support for
the research, authorship, and/or publication of this article: This
study was funded by Atropos Health.
Declaration of conﬂicting interests
The authors declared the following potential conﬂicts of interest
with respect to the research, authorship, and/or publication of
this article: ChatRWD, the LLM system evaluated in this study,
is developed by Atropos Health where many of the authors are
employed. NHS is not an Atropos Health employee but sits on
its board. OpenEvidence, another LLM system evaluated here, is
provided by OpenEvidence whom we consulted during the writing
of this manuscript. Non-Atropos employees NA, HH, RVN, MP,
CJP, SV, APY, D-HY, and ARZ, have nothing to disclose.
Data availability statement
The data that support the ﬁndings of this study are available from
Eversana but restrictions apply to the availability of these data,
which were used under license for the current study and so are
not publicly available. However, data are available from the
authors upon reasonable request and with permission of Eversana.
Supplemental material
Supplemental material for this article is available online.
References
1. Sackett DL, Rosenberg WM, Gray JAM, et al. Evidence
based medicine: what it is and what it isn’t. Br Med J
1996; 312: 71–72.
2. Darst JR, Newburger JW, Resch S, et al. Deciding without
data. Congenit Heart Dis 2010; 5: 339–342.
3. Ishman SL, Tang A, Cohen AP, et al. Decision making for
children with obstructive sleep apnea without tonsillar hyper-trophy. Otolaryngol Head Neck Surg 2016; 154: 527–531.
4. He J, Morales DR and Guthrie B. Exclusion rates in rando-mized controlled trials of treatments for physical conditions:
a systematic review. Trials 2020; 21: 228.
5. Fanaroff AC, Califf RM, Windecker S, et al. Levels of evi-dence supporting American College of Cardiology/American
Heart Association and European Society of Cardiology
Guidelines, 2008–2018. JAMA 2019; 321: 1069–1080.
6. Stewart WF, Shah NR, Selna MJ, et al. Bridging the inferen-tial gap: the electronic health record and clinical evidence.
Health Aff (Millwood) 2007; 26: w181–w191.
7. Gombar S, Callahan A, Califf R, et al. It is time to learn from
patients like mine. NPJ Digit Med 2019; 2: 16.
8. Callahan A, Gombar S, Cahan EM, et al. Using aggregate
patient data at the bedside via an on-demand consultation ser-vice. NEJM Catal 2021; 2. DOI: 10.1056/CAT.21.0224.
9. Zipkin DA, Greenblatt L and Kushinka JT. Evidence-based
medicine and primary care: keeping up is hard to do. Mt
Sinai J Med 2012; 79: 545–554.
10. Davies K and Harrison J. The information-seeking behaviour
of doctors: a review of the evidence. Health Inf Libr J 2007;
24: 78–94.
11. Longhurst CA, Harrington RA and Shah NH. A “green but-ton” for using aggregate patient data at the point of care.
Health Aff (Millwood) 2014; 33: 1229–1235.
12. Kung TH, Cheatham M, Medenilla A, et al. Performance of
ChatGPT on USMLE: potential for AI-assisted medical edu-cation using large language models. PLOS Digit Health
2023; 2: e0000198.
13. Jang D, Yun T-R, Lee C-Y, et al. GPT-4 can pass the Korean
national licensing examination for Korean medicine doctors.
PLOS Digit Health 2023; 2: e0000416.
14. Sun Y-X, Li Z-M, Huang J-Z, et al. GPT-4: the future of cosmetic
procedure consultation? Aesthet Surg J 2023; 43: NP670–2.
15. Chen S, Kann BH, Foote MB, et al. Use of artiﬁcial intelli-gence chatbots for cancer treatment information. JAMA
Oncol 2023; 9: 1459–1462.
16. Goodman RS, Patrinely JR, Stone CA, et al. Accuracy and
reliability of chatbot responses to physician questions.
JAMA Netw Open 2023; 6: e2336483.
17. Chelli M, Descamps J, Lavoué V, et al. Hallucination rates
and reference accuracy of ChatGPT and bard for systematic
reviews: comparative analysis. J Med Internet Res 2024;
26: e53164.
18. Kumar M, Mani UA, Tripathi P, et al. Artiﬁcial hallucina-tions by google bard: think before you leap. Cureus 2023;
15: e43313.
10
DIGITAL HEALTH

---

<!-- Page 11 -->

19. Minsberg T. Google Is Using A.I. to Answer Your Health
Questions. Should You Trust It? The New York Times
[Internet]. 2024 [cited 2024 Jun 20], https://www.nytimes.
com/2024/05/31/well/live/google-ai-health-information.html?
unlocked_article_code=1.wE0.RlP-.GwjhpTQbUHjH&smid=
nytcore-ios-share&referringSource=articleShare&u2g=c
20. Nwachukwu BU, Varady NH, Allen AA, et al. Currently
available large language models do not provide musculoskel-etal treatment recommendations that are concordant with
evidence-based clinical practice guidelines. Arthroscopy
2024: 263–275.
21. Zakka
C,
Shad
R,
Chaurasia
A,
et
al.
Almanac
-
retrieval-augmented language models for clinical medicine.
NEJM AI 2024; 1: 10.1056/aioa2300068. DOI: 10.1056/
aioa2300068.
22. Singh A, Ehtesham A, Kumar S, et al. Enhancing AI systems
with agentic workﬂows patterns in large language model.
IEEE, 2024.
23. Miller SA and Forrest JL. Enhancing your practice through
evidence-based decision making: PICO, learning how to ask
good questions. J Evid Based Dental Pract 2001; 1: 136–141.
24. Introducing ChatGPT | OpenAI [Internet]. [cited 2024 Jun
20], https://openai.com/index/chatgpt/
25. Claude \ Anthropic [Internet]. [cited 2024 Jun 20], https://
www.anthropic.com/claude
26. Gemini Models [Internet]. [cited 2024 Jun 20], https://
deepmind.google/technologies/gemini/
27. Dash D, Thapa R, Banda JM, et al. [2304.13714] Evaluation
of GPT-3.5 and GPT-4 for supporting real-world information
needs in healthcare delivery. arXiv. 2023 Apr 26.
28. OpenEvidence. OpenEvidence AI becomes the ﬁrst AI in his-tory to score above 90% on the United States Medical
Licensing Examination (USMLE) [Internet]. 2023 [cited
2024 Jun 28], https://www.openevidence.com/announcements/
openevidence-ai-ﬁrst-ai-score-above-90-percent-on-the-usmle
29. Callahan A, Polony V, Posada JD, et al. ACE: the advanced
cohort engine for searching longitudinal patient records. J Am
Med Inform Assoc 2021; 28: 1468–1479.
30. Fleiss JL. Measuring nominal scale agreement among many
raters. Psychol Bull 1971; 76: 378–382.
31. Chen S, Guevara M, Moningi S, et al. The effect of using a
large language model to respond to patient messages.
Lancet Digit Health 2024; 6: e379–e381.
32. Singhal K, Azizi S, Tu T, et al. Large language models
encode clinical knowledge. Nature 2023; 620: 172–180.
33. Feng H, Ronzano F, LaFleur J, et al. Evaluation of large lan-guage model performance on the biomedical language under-standing and reasoning benchmark. medRxiv 2024 May 17.
34. Schuler A, Callahan A, Jung K, et al. Performing an inform-atics consult: methods and challenges. J Am Coll Radiol
2018; 15: 563–568.
35. Li J, Deng Y, Sun Q, et al. Benchmarking large language
models in evidence-based medicine. IEEE J Biomed Health
Inform 2024: PP. DOI: 10.1109/JBHI.2024.3483816.
Low et al.
11

---
