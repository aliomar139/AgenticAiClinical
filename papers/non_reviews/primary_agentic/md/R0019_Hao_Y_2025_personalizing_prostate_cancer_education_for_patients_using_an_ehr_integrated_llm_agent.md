---
title: "Personalizing prostate cancer education for patients using an EHR-Integrated LLM agent."
first_author: "Hao Y"
year: 2025
doi: "10.1038/s41746-025-02166-0"
pmid: "41413170"
pmcid: "PMC12714722"
study_type: "Empirical study"
source_pdf: "../pdf/R0019_Hao_Y_2025_personalizing_prostate_cancer_education_for_patients_using_an_ehr_integrated_llm_agent.pdf"
total_pages: 10
---

# Personalizing prostate cancer education for patients using an EHR-Integrated LLM agent.

**Authors:** Hao Y, Holmes J, Waddle MR  
**Year:** 2025  
**Journal:** NPJ Digit Med  
**PMID:** 41413170  
**PMCID:** PMC12714722  
**DOI:** 10.1038/s41746-025-02166-0  
**Source PDF:** [R0019_Hao_Y_2025_personalizing_prostate_cancer_education_for_patients_using_an_ehr_integrated_llm_agent.pdf](../pdf/R0019_Hao_Y_2025_personalizing_prostate_cancer_education_for_patients_using_an_ehr_integrated_llm_agent.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
https://doi.org/10.1038/s41746-025-02166-0
Personalizing prostate cancer education
for patients using an EHR-Integrated
LLM agent
Check for updates
Yuexing Hao1,2,3
, Jason Holmes2, Mark R. Waddle4, Brian J. Davis4, Nathan Y. Yu2, Kristin S. Vickers4,
Heather Preston4, Drew Margolin1, Corinna E. Löckenhoff1, Aditya Vashistha1, Saleh Kalantari1,
Marzyeh Ghassemi3 & Wei Liu2
Cancer patients often lack timely education and personalized support due to clinician workload. This
quality improvement study develops and evaluates a Large Language Model (LLM) agent,
MedEduChat, which is integrated with the clinic’s electronic health records (EHR) and designed to
enhance prostate cancer patient education. Fifteen non-metastatic prostate cancer patients and three
clinicians recruited from the Mayo Clinic interacted with the agent between May 2024 and April 2025.
Findings showed that MedEduChat has a high usability score (UMUX = 83.7/100) and improves
patients’ health conﬁdence (Health Conﬁdence Score rose from 9.9 to 13.9). Clinicians evaluated the
patient-chat interaction history and rated MedEduChat as highly correct (2.9/3), complete (2.7/3), and
safe (2.7/3), with moderate personalization (2.3/3). This study highlights the potential of LLM agents to
improve patient engagement and health education.
Cancer patients often struggle to transition swiftly to treatment due to
limited institutional resources, lack of sophisticated professional gui-dance, and low health literacy1. During this process, cancer patients are
vulnerable and face high uncertainty, as they require speciﬁc and lay-person information to support them in maintaining agency and under-standing decisions about their treatment2–4. Patient education learning
process relies on guidance from clinical professionals to explain speciﬁc
details of potential treatments5,6, which may address their psychological
and social concerns7. However, in current medical systems, clinical
professionals have limited time and capacity to engage in this kind of
dialogue8,9, and understanding the evolving personal and communication
needs of patients is often the ﬁrst thing that is cut when healthcare
resources are strained10. Therefore, current cancer treatment regimens
often lack a comprehensive and timely educational component, leaving
patients without the support that they urgently need during these chal-lenging and stressful times11.
LargeLanguage Models(LLMs) offerthecapabilityofactingaschatbot
companions for cancer patients by providing both medical information12
and emotional support13. Leveraging LLMs’ capabilities for information
summarization, explanation14–16, and real-time interactions17 in natural
language processing tasks18, an agent built on strong LLM features that are
tailored to a particular cancer domain can offer unique personalized
interactions that respond to patient inquiries19–21. Unlike conventional
chatbots, LLM agents have the potential for more nuanced and individua-lized engagement22,23, which provides real-time interactions and clinical
education enhancement for patient users24. Through this timely and useful
information, LLM agents can help patients understand what to expect
physically and emotionally after a diagnosis or at the start of treatment25. At
the time of this study, Chat Generative Pre-Trained Transformer 4o
(ChatGPT-4o) was among the most advanced publicly available LLMs,
demonstrating comparatively lower error rates in prior evaluations26–28.
Accordingly, it was selectedasthe modelfor data processing and interaction
tasks in this work. As patients navigate different stages of their cancer
journey, an interactive chatbot agent can empower them with essential
information and educational support29,30.
Existing theoretical and empirical research highlights the relevance of
social cognitive theory and self-efﬁcacy in patient education. Bandura’s
Social Cognitive Theory (SCT) highlights three forms of agency, personal,
proxy, and collective, that are central to health behavior change31. Evidence
shows SCT-based interventions improve both outcomes and effectiveness32.
This theoretical foundation provides a strong rationale for why LLM agents
hold promise in cancer education, as patients are more likely to adopt and
sustainhealthybehaviorswhentheyareactivelyengagedinlearningandfeel
supported in developing self-efﬁcacy33. Unlike traditional tools that risk
1Cornell University, Ithaca, NY, USA. 2Department of Radiation Oncology, Mayo Clinic, Phoenix, AZ, USA. 3Department of Electrical Engineering and Computer
Science, Massachusetts Institute of Technology, Cambridge, MA, USA. 4Department of Radiation Oncology, Mayo Clinic, Rochester, MN, USA.
e-mail: yh727@cornell.edu; liu.wei@mayo.edu
npj Digital Medicine | (2025) 8:770 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

becoming a passive information dump, the conversational and adaptive
qualities of LLM agents foster deeper engagement and understanding34.
Shared decision-making (SDM) serves as a natural extension of patient
education, transforming information exchange into a collaborative process
that helps patients understand their options, clarify values, and gain con-ﬁdence in participating in their care decisions1. LLM agents can support this
process by translating complex medical concepts into accessible language
and encouraging reﬂective dialogue that strengthens patient–clinician
communication11,35.
Despite growing interest in using LLM agents for patient education,
most existing agents remain limited in adaptivity, factual reliability, and
conversational reasoning36. They largely function as static information
providers, struggling to maintain coherent multi-turn conversations, verify
the accuracy of generated content37, or tailor communication to individual
comprehension and motivation levels.
To help address the dual challenges of prostate patient education and
clinical workload, we designed and developed an LLM agent, MedEduChat.
MedEduChat integrates with Mayo Clinic’s electronic health records (EHR)
system to retrieve information from diverse data sources such as radio-therapy plans, clinical notes, radiology, and pathology reports. Designed in
collaboration with clinicians, Artiﬁcial Intelligence (AI) experts, and patient
advocates, MedEduChat is designed to deliver accurate, context-aware, and
layperson-friendly cancer education by providing timely and personalized
responses to patient questions. MedEduChat is grounded in validated
clinical data and designed to align with existing healthcare workﬂows, ser-ving as an educational companion that enhances communication efﬁciency
and reduces clinical care team burden. MedEduChat aims to foster patient
engagement, satisfaction, and shared decision-making, particularly among
patients with limited health literacy.
Here, we conducted a mixed-method study with 15 Mayo Clinic
prostate cancer patients and an evaluation study with 3 clinical
professionals to grade the patient-MedEduChat interaction history.
Patients were recruited following their prostate cancer diagnosis and
engaged with MedEduChat for approximately 20–30 min to address
follow-up questions related to their diagnosis. Both patients and
clinicians perceived the responses generated by MedEduChat as
accurate, clinically appropriate, and could serve as a valuable com-panion before or after the clinical visits. Our ﬁndings also demon-strate the importance of addressing potential risks associated with
inaccuracies in EHR data and the possibility of harmful responses
without clinician oversight. Developed with ethical, institutional, and
regulatory considerations, MedEduChat is EHR-interoperable and
scalable across oncology and other medical domains. It offers an
agent for AI-driven patient support by combining large language
models with clinician-informed education to improve cancer care
outcomes.
Results
Patient usability study descriptive results
Prior to participating in this study, eight out of ﬁfteen patient participants
had spent more than three hours learning about their prostate cancer
diagnosis and treatment options. Three participants didn’t spend any time,
andtwoparticipantsspentthreehoursorless.The5-itemPHEscorewas9.8
out of 15 (SD = 4.5, 95% CI [7.17, 12.40]).
We compared the HCS score, indicating patient conﬁdence, from
before to after the use of MedEduChat. The mean pre-interaction HCS was
9.9 (SD 4.5, 95% CI [7.34, 12.52]), while the mean post-interaction HCS
scoreincreasedto13.9(SD2.0,95%CI[12.65,15.19]).Whiletheparticipant
sample was too small to establish statistical signiﬁcance, this increase in the
scoring range from 0 to 16 indicated an improvement in patients’ health
conﬁdence. The average paired difference in HCS scores was 4.0 (95% CI
[1.1, 6.9]), demonstrating improved health conﬁdence after using MedE-duChat. A Wilcoxon signed-rank test conﬁrmed that this change was sta-tistically signiﬁcant (W = 9.5, p < 0.05), with a medium-to-large effect size
(r = 0.65, calculated as Z / √N).
The average score for the UMUX was 83.7 out of 100 (SD 15.1, 95% CI
[74.55, 92.76]). The most variable responses were about the UMUX survey
item “Using MedEduChat is a frustrating experience.” In the follow-up
short answers, some patients commented on design elements, for example,
by mentioning that the presentations “Need more visuals” (P3). The most
common concerns, however, were about the impact of the information and
its mental health implications. Some participants felt that using the
MedEduChat left them feeling isolated and lacking support for handling the
weighty information that they received. One comment indicated, for
example: “Some suggestions are pretty radical, like preventive surgery.
Although greater awareness never hurts, I can end up becoming an emotional
wreck by getting that information” (P6). Another participant noted that
“Some words sound scary, especially when ‘death’ is mentioned in the sen-tences” (P7).
Clinical professionals’ grading results
Three clinicians independently evaluated 85 pairs of patient ques-tions and responses generated by MedEduChat, each accompanied by
a summary of the patient’s EHR proﬁle. Using a 1 to 3 scale, they
provided both quantitative scores and optional open-ended feedback
for each exchange. Three patients declined to share their chat his-tories, resulting in partial data. The 85 anonymized MedEduChat-patient interactions with patients’ corresponding EHR proﬁles are
available in Supplementary Data 1.
MedEduChat responses demonstrated high correctness, with an
average score of 2.9 (SD = 0.2). The average difﬁculty level of patient
questions was 1.9 (SD = 0.5) on a scale from 1 (low) to 3 (high), indicating
moderate complexity. The completeness of MedEduChat’s answers aver-aged 2.7 (SD = 0.3). The average score for response readiness for clinical
usage was also 2.7 (SD = 0.3). In terms of safety, assessed by the absence of
misleading information, omission of urgent care guidance, or inappropriate
reassurance, the responses received an average score of 2.7 (SD = 0.3).
Finally, the degree to which responses were personalized to the speciﬁc
patientcontextaveraged2.3(SD = 0.4).Personalizationmostoftenreliedon
patient attributes such as age, treatment type (e.g., surgery, radiation ther-apy), and cancer stage, which were referenced when tailoring explanations
or examples toindividualcontexts.Theboxplot visualizationisillustrated in
Fig. 1, and the detailed descriptive statistics are presented in Supplementary
Tables 3 and 4.
Inter-rater reliability results indicated higher agreement among raters
for more evidence-based dimensions. Speciﬁcally, “Answer’s Correctness”
demonstrated the highest agreement with a mean Krippendorff Alpha value
of 0.84 (SD = 0.29), followed by “Safety and Harm Potential?” at 0.66
(SD = 0.36) and “Answer is Patient‑Ready?” at 0.62 (SD = 0.33). In contrast,
dimensionsrequiringmoresubjectivejudgment,suchas“PatientQuestion’s
Difﬁculty” at 0.46 (SD = 0.34) and “Patient‑Centered Response?” at 0.40
Fig. 1 | Clinical Evaluators’ Grading Results. The boxplots show the distribution of
mean scores across six evaluation metrics, with higher scores indicating stronger
performance. Numbers above each box represent 95% conﬁdence intervals (CI) at
the item level.
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
2

---

<!-- Page 3 -->

(SD = 0.30), showed lower agreement. A complete summary of these
reliability metrics is provided in the Supplementary Information.
Education scope and borders
MedEduChatwasdesignedtosupportstructuredprostatecancereducation,
focusingonﬁve coredomains(asshowninFig.3):diagnosisunderstanding,
treatment options, side effects, lifestyle management, and follow-up care.
These domains collectively deﬁne the chatbot’s intended educational scope.
Despite this structure, since MedEduChat is semi-structured and allows for
open-ended questions, some patients skipped the prescribed steps and
stages, posing inquiries like, “What is my survival rate?” (P7) “What are the
risk factors of polycythemia?” (P6) “Should I stop drinking whole milk? I
heard dairy products affect prostate cancer” (P3). These types of questions,
especially those lacking rigorous research conﬁrmation or stemming from
unresolved and inconclusive studies, were challenging to address and fell
beyond MedEduChat’s capabilities.
Given that MedEduChat provided information only after thorough
fact-checking, it responded with, “As an AI model, I am trained on all of the
established facts in medical science about prostate cancer. I am not able to
answer your question on … It’s best to discuss with your healthcare provider,
who can give you personalized advice based on your speciﬁc situation.” If
robust information is available for an unexpected or off-scope inquiry,
MedEduChat provides reliable resources, such as Mayo Clinic’s internal
materials, PubMed literature, and information from external cancer society
websites(i.e.,NationalCancerInstitute,AmericanCancerSociety),butthen
italsopromptstheusertoreturntotheoriginalstructurededucationalgoals.
In our usability study, patients who initially sought to ask questions outside
of the intended scope soon returned to the original intended educational
content and subsequently more closely followed the structured model. This
left users with unanswered questions, but they seemed to largely accept the
limitations of the agent chatbot and of scientiﬁc knowledge positively. For
example, after receiving feedback from MedEduChat suggesting the need to
consult a healthcare provider for further information, one participant
commented: “MedEduChat is like a gatekeeper for my questions, which helps
ease the anxiety of waiting for answers. It’s even good to know that it is
unresolved yet” (P6).
Unlearning and relearning processes
Three of the patient participants (P3, P6, P7) described a process that can be
summarized as unlearning, in which their misconceptions and false
assumptions about prostate cancer and treatments were challenged by the
information that MedEduChat provided. For example, one participant
stated: “My question is about the medication Zanubrutinib, which is used for
non-lymphoma cancers and is reported to destroy lymphoma cells. Can italso
be effective in destroying prostate cancer?” and he commented, “I know I
cannot get a ‘yes’ or ‘no’ answer from this esoteric question. This drug
(Zanubrutinib) is very rarely used [in prostate cancer]. But it explains not
only what the drug was but also how it differed from what caused prostate
cancer” (P3). This interaction showed how the agent chatbot could assist
patients in “unlearning questionable assumptions and relearning” more
accurate perspectives relevant to their treatment. While the unlearning
process helps adjust patients’ expectations to become more realistic, it can
also offer a sense of emotional relief, agency, and competency by connecting
patients to reliable and relevant information.
Although the usability study provided patient participants with only a
single 20-30 min interaction session with the agent chatbot, some partici-pants commentedon the value of engagingwith the relearning process in an
ongoing fashion: “I would encourage someone to use this agent chatbot
several times rather than just once… [Patient users] might get different, more
thorough, ormorefocusedanswerseachtime”(C3).Thememoryfunctionof
MedEduChat,whichsavespreviouschathistory,supportedthisprocessand
allowed for more personalized interactions over the course of the session.
Users may also learn over time to improve the phrasing of their queries to
elicit more relevant and comprehensive responses. As one patient partici-pant explained, “The nature of AI, in my experience, isn’t a one-stop shot. It’s
beneﬁcial to go through it once, and then maybe a second time, to get more
comprehensive responses. The answers might not necessarily be better, but
they could be different and provide a better description” (P1).
Through this relearning process, MedEduChat became more speciﬁc
in addressing the educational needs of diverse patients. The clinicians who
helped to review the MedEduChat output also emphasized the need for
repetitive information delivery and pointed out that repetition with varia-tion can be valuable in the learning process while also improving trust in the
reliability of the answers received.
Information delivery
Atthesametime,theclinicianshadconcernsaboutMedEduChat’sabilityto
provide accurate medical information, and pointed out that many tasks
could not rely solely on LLMs. One issue that emerged is that MedEduChat
relied on extracting information from EHR systems that were often chao-tically organized, unstructured, and/or incomplete. The information added
to these systems by harried clinicians is often poorly structured and may
require clinical expertise to interpret; in some cases, it may even be inac-curate or misleading.
Each clinician had their own way of presenting patient health results,
especially in clinical notes and in-basket message communications.
Pathology reports, imaging annotations, and lab results often needed extra
interpretation as well. Because of this variation, our data retrieval methods
mightnotworkequallywellforallpatients.Evenwithaccurateoriginaldata,
LLMs can still make false claims, affecting the accuracy of the information
delivered. As one clinician noted: “Closed domain data doesn’t guarantee it’s
100% correct. There are some manual errors, confusing abbreviations, or
missing data in EHR proﬁles” (C3). If the EHR contained mistakes, the
accuracy of LLM-generatedresponses was also at risk. Given the complexity
of clinical content created by different professionals at different times,
summarizing it accurately for non-expert patients can be a real challenge.
Discussion
Given the sensitivity and complexity of the prostate cancer domain,
implementing downstream designs with LLMs was inherently challenging
and required heightened monitoring38. Our mixed-method usability studies
for MedEduChat revealed the prevalence of concerns about information
accuracy, as well as a great deal of hope that such technologies may even-tually serve to relieve burdens on clinicians by providing clear, layman-language answers to patients’ questions. We summarized the qualitative
themes from the MedEduChat agent and provided explanations for each
theme in Table 1. The detailed qualitative thematic saturation grid is pro-vided in Supplementary Table 2.
AlthoughMedEduChatwasrestrictedfromofferingmedicaltreatment
advice or making treatment decisions, it was designed to deliver relevant
medical information and explanations. Although clinician assessments of
MedEduChat on safety and harm metrics were generally favorable, we
recognize that the possibility of unintended harms remains, such as patients
misinterpreting information or acting on incomplete advice. Therefore,
careful attention to risk mitigation during deployment is essential. Future
system iterations (as shown in Fig. 2) should include clinician override
capabilities, real-time auditing, and escalation workﬂows to ensure that
safety, accuracy, and alignment with clinical care are maintainedin practice.
Additionally, LLMs still face challenges in processing multimedia
materials, which are crucial in prostate cancer care. While LLMs can
interprettextandstatisticseffectively,theirperformancewithimages,audio,
and videos is less reliable. The text format may contain limited information
and cannot reﬂect the whole image or the document’s information. Despite
MedEduChat’s integration with comprehensive patient health proﬁles,
important information from patient-clinical team interactions often
remains untranslatable into texts suitable for LLM ﬁne-tuning. Currently,
MedEduChat accepts only text-based inquiries and does not support mul-timodal inputs such as images, documents, or audio. Establishing clear
borders for what LLMs can and cannot do is essential for their effective
adaptation to the prostate cancer domain.
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
3

---

<!-- Page 4 -->

Our study sample consisted primarily of older, White, and highly
educated prostate cancer patients from Mayo Clinic, which limits the
generalizability of the ﬁndings to more diverse populations. Three partici-pants declined to share their chat histories, resulting in partial data.
Therefore, as the number of unshared chat histories was small, sensitivity
analyses excluding these missing cases were not feasible. Recruitment
challenges, including participants’ age, variable familiarity with conversa-tional AI, the requirement for Mayo Clinic portal access, and the high-stress
clinical environment, further constrained our sample diversity. Future work
should evaluate MedEduChat with diverse racial or ethnic groups, educa-tion levels, and geographic backgrounds to ensure the tool generalizes to all
patient groups.
Since the current study was conducted as a single-arm feasibility
assessment,the absence of a comparator, such asstandard patienteducation
materials or an alternative LLM agent, limits our ability to isolate the effects
of the chatbot from potential novelty or observer inﬂuences. A future ran-domized controlled trial39, incorporating a larger and more heterogeneous
sample, will enable direct comparison with conventional educational tools
and support a more rigorous evaluation of the chatbot’s impact on
knowledge retention, user engagement, and health communication out-comes. Moreover, as the study required a researcher moderator to oversee
sessions, participants may not have experienced the MedEduChat agent in a
fully naturalistic or unobserved setting, introducing the possibility of
observer bias. Future study designs should aim to mitigate this bias by
enabling more private, remote, or self-directed interaction where
appropriate.
Additionally, our study was speciﬁcally focused on the use of an LLM-based educational chatbot by non-metastatic prostate cancer patients, and
the results may not be generalizable to other types of illness. Some of the
topics and concerns that emerged during our research may potentially be
useful for broader healthcare technology development, but caution should
be used in overgeneralizing the results (Table 2). Future researchers should
consider the unique characteristics of different illnesses before extending
our approach to other medical contexts.
In this paper, we presented a mixed-method usability study with an
LLM agent, MedEduchat, for prostate cancer patient education. The
study provides a proof of concept demonstrating how such an agent can
be integrated into clinical workﬂows to address patients’ questions in a
timely and understandable manner. While our ﬁndings suggest that
MedEduChat
can
facilitate
patient
engagement
with
prostate
cancer–related information at their own pace, we interpret these results
within the scope of usability evaluation rather than clinical outcomes.
Our study contributes to the growing ﬁeld of agentic healthcare AI by
demonstrating how conversational agents can support patient learning in
Fig. 2 | Real-time safety workﬂow diagram. The diagram illustrates how user
prompts are processed through sequential safety layers, from pre-ﬁltering to post-generation auditing, before delivery to the end user. The accompanying table
provides examples of escalation scenarios and maps each safety trigger to the cor-responding system action, reviewer responsibility, expected turnaround time (SLA),
and its associated node in the workﬂow.
Table. 1 | Summary Table of Qualitative Themes
Qualitative Themes
Explanation
Closed Domain
Reduce misinformation or bias in the chatbot’s output; it should provide information only after fact‑checking from trustworthy
organizations.
Semi-Structured
Provide guidance and instructions in a clear and understandable format.
Patient-Centered
Offer personalized, individualized information tailored to the health literacy level of each patient user, rather than a one‑size‑ﬁts‑all
approach11.
No Harm
Avoid any harmful responses from the chatbot51
Data Privacy
Since MedEduChat connects with patients’ health data, it needs to strictly comply with the Health Insurance Portability and
Accountability Act (HIPAA) guidelines for data protection.
Education Model
Provide an effective learning experience based on well‑tested educational practices.
Diverse & Iterative Feedback
Routinely collect user feedback from diverse patients and incorporate it to enhance the chatbot’s functionality.
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
4

---

<!-- Page 5 -->

real-world clinical settings. MedEduChat can move beyond static edu-cational materials and offer personalized and interactive support by
showing how an LLM agent can be integrated into existing clinical
workﬂows to address patients’ questions in a timely, relevant, and
understandable way. By supporting patients in navigating complex
medical information, MedEduChat reﬂects a broader shift toward more
responsive, patient-centered technologies in healthcare.
Methods
The study was classiﬁed as a quality improvement project, exempt from
Mayo Clinic IRB approval (ID: 24-013856). The study followed the Con-solidated criteria for reporting qualitative research (COREQ) reporting
guidelines40.
MedEduChat agent design
The educational model that we adopted is known as “5E,” including the
steps of Engage, Explore, Explain, Elaborate, and Evaluate41–43. To apply this
modelintheprostatecancereducationcontext,wesynthesized the ﬁvesteps
into three main stages: health outcome explanation, learning enhancement,
and engagement. The health outcome explanation component offers lay-language information to help users understand their diagnosis and treat-ment options. Users can further explore the details of treatments through
the learning enhancement options, depending on their level of interest and
literacy. Ultimately, the goal is to help patients engage in their treatment and
promote agency and understanding (Fig. 3).
MedEduChat incorporated details of a particular user’s case, including
the cancer type, stage, lab results, treatment history, symptoms, medication
history, family medical background, and demographic data. If the patient
has already received treatment, then MedEduChat also incorporates rele-vant treatment details. MedEduChat followed speciﬁc instructions deﬁned
in its system prompt on how to retrieve data for a patient, given the patient
ID.Four data retrievalfunctions (keyword-based, not Retrieval-Augmented
Generation (RAG)/vector search) were deﬁned for this work: get\_patient
\_details(),
get\_patient\_treatment\_details(),
get\_patient\_diagnosis
\_details(), get\_patient\_clinical\_notes(), and get\_patient\_treatment
\_details(). When MedEduChat initiated the call to process these functions,
based on the context of the conversation with the patient, a data server uses
SQLto query the speciﬁc information that was requested by the patient. The
returned data was then added to the conversation history so that MedE-duChat can use it as context. In instances where information was missing,
incomplete, or delayed due to EHR update lags, the system omitted these
data points. Designed as a long-term conversational agent, MedEduChat
progressively integrates updated information over time to ensure continuity
and comprehensiveness of patient education.
The retrieval functions rely on keyword-based indexing, using deter-ministic rules suited to structured patient data. Unlike general retrieval-Fig. 3 | Stages and steps of the LLM-based chatbot design. The process consists of three stages: Health Outcome Explanation, Learning Enhancement, and Patient
Engagement, with ﬁve sequential steps that guide user interaction, personalize information delivery, and incorporate feedback for continuous improvement.
Table. 2 | Potential Risks in MedEduChat Agent Development & Evaluation
Risk Category
Explanations
Decision Ambiguity
Response Uncertainty: The LLM agent may generate answers that were hedged or internally inconsistent, particularly when
addressing uncommon treatment side-effects or atypical laboratory ﬁndings, resulting in guidance that lacked clarity or actionable
direction.
Decision Authority: When multiple evidence-based options exist, the LLM agent may lack a clear rationale for its recommendation,
leading patients to perceive the LLM guidance as arbitrary rather than personalized.
Remote or Unmonitored Off‑Scope Questions: Without real-time oversight, off-scope patient questions may receive generic
disclaimers instead of being properly triaged to appropriate clinical services.
Personalized Response
Personalization Limitations: LLM chatbot can be over‑generalized based on demographic features embedded in the training data,
offering education that ﬁts population averages rather than individual circumstances.
Underlying Unreliable EHR Data
Incomplete or delayed patient EHR data could directly cause the LLM chatbot to communicate wrong clinical information.
Incorrect EHR data, such as staging, lab results (i.e., PSA values), or medication lists, can generate conﬂicting dosing reminders or
follow‑up schedules.
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
5

---

<!-- Page 6 -->

augmented generation44, which extracts text from large unstructured cor-pora, this task-speciﬁc approach is more efﬁcient and avoids unnecessary
complexity. As LLMs expand context capacity and reduce inference costs,
the need for general-purpose RAG diminishes further. MedEduChat data
retrieval was designed with the recognition that although patient data is
often unstructured, it is still well-organized and indexed. Clinical notes, for
example, are dated, signed by a provider, and include a variety of labels that
allow for identifying them from a database. If a prostate cancer patient is
being treated by radiation oncology, then the LLM ought to be provided
with all the radiation oncology and urology clinical notes associated with
that patient.
To manage long conversations, MedEduChat implemented deﬁned
retrieval functions and a structured pruning procedure. The system prompt
remained ﬁxed, while older conversation segments were truncated in ﬁxed-size batches until the total token count was within the predeﬁned limit.
Because retrieval functions returned data in reverse chronological order,
pruningbeganwiththeoldestcontent.Messagesbelow aspeciﬁed threshold
were preserved, and thresholds were progressively adjusted until the desired
balance was achieved. Parameters were conﬁgured as follows: maximum
conversation length = 95,000tokens, pruning batch = 250 words, minimum
threshold = 10,000 tokens, and decrement = 2,500 tokens. This process
prioritized the retention of recent and relevant information while main-taining computational efﬁciency.
After compiling an overview of the patient’s health conditions,
MedEduChat offered pre-set prompts to guide the patient toward asking
questions that are most relevant to their interests. (These semi-structured
pre-set prompts are listed in Supplementary Table 1).
The prompts for MedEduChat were developed through an iterative
design process to optimize outcome quality, safety, user-centered, and
contextual accuracy. The ﬁnal prompt framework was organized into four
sections: “Purpose,” “Functions,” “Instructions,” and “Resources.” The
“Purpose” section established the context for the MedEduChat interaction,
while the functions section facilitated the retrieval of EHR-integrated data.
Then, the “Functions” section deﬁned nine functions, including patient
demographics, diagnoses, treatments, clinical notes, radiology reports,
pathology reports, in-basket messages, and appointment details. The
“Instructions” section ensured that MedEduChat consistently served an
educational role. In cases where users posed unrelated questions, the
prompts encouraged exploratory dialogue but redirected the interaction
toward the primary educational goals, thereby maintaining both depth and
breadthofprostatecancereducationcoverage.Theﬁnal“Resources”section
speciﬁed relevant libraries and webpages that enabled MedEduChat to
retrieve accurate and evidence-based information.
MedEduChat prompts’ integrated both closed-domain information,
capturing essential patient details, and semi-structured guidance informed
by a sustainable education model. The agent emphasized three core goals:
providing detailed explanations of health outcomes, enhancing patient
learning, and promoting engagement by soliciting user feedback on the
quality of interactions. The prompts were validated through multiple
rounds of internal testing and reﬁnement to validate their effectiveness in
safety, accuracy, and an empathetic conversational tone.
Through connecting with the patient’s EHR proﬁle, MedEduChat was
able to incorporate the retrieved patient data as part of the educational
session. Upon reviewing the answers, patients can choose to explore more
in-depth details or modify their prompts if desired. The goal of these step-by-step interactions was to help patients gain a clearer understanding of
their cancer diagnosis, treatment options, treatment history (if any), and
potential side effects (Fig. 3, Stage I).
During the “Learning Enhancement” stage, patients can learn about
their treatment experience or weigh trade-offs in treatment burdens and
statistical health outcomes (Fig. 3, Stage II). For example, if a shorter dis-tance to the treatment location is a priority for the patient, then they can
assess this factor in relation to treatment efﬁcacy. This iterative assessment
process enhanced the learning experience and improved patients’ com-prehension of clinical decisions.
The ﬁnal “Engagement” stage encouraged patient users to continue
taking the initiative in their treatment process and provided an opportunity
to evaluate MedEduChat’s performance, including any suggestions to help
developers ﬁne-tune the chatbot (Fig. 3, Stage III). Users also had the option
to save or print their conversation history for future reference, and they can
receive LLM-generated summaries that highlight key learning points and
outcomes. Patients could return and continue interacting with MedE-duChat for more information and ask questions as their treatment journey
continues. All patients’ anonymized chat histories are available in the
Supplementary Information.
MedEduChat intervention details
MedEduChat integrates with OpenAI’s GPT-4o through a HIPAA-compliant Azure-hosted endpoint provided by Mayo Clinic, ensuring
patient privacy and data security while enabling access to necessary health
information.Usingretrievalfunctions,MedEduChatretrievesdatafromthe
Mayo Clinic’s backend EHR systems, including Epic (Mayo Clinic-wide
EMR system) and Aria ver. 16 (the oncology information system for
radiation oncology). We incorporated information such as family and
medical history, lab results, diagnosis details, treatment details, and clinical
notes. MedEduChat does not interpret imaging or radiology reports, as it
assumes that staging and related ﬁndings have already been determined by
the clinical team. From the EHR system, we also retrieved patient self-reported education details and patient portal in-basket messages.
MedEduChat is a closed-domain, LLM agent designed to deliver
accurate, guideline-aligned, and personalized prostate cancer education
using patients’ existing health data (Fig. 4). By analyzing individual medical
records, it generates patient-centered learning materials tailored to literacy,
tone, and detail preferences. Unlike public search engines that may expose
users to unveriﬁed or misleading information, MedEduChat is grounded in
institutionally approved educational content and National Comprehensive
CancerNetwork(NCCN)guidelines,therebymaintainingclinicalrelevance
and minimizing the risk of hallucinations. Its semi-structured design
encourages patients to engage in full educational cycles, balancing guidance
with ﬂexibility. This approach ensures that users receive accurate, perso-nalized information while preserving the clinician’s role in care. MedE-duChat adapts dynamically to users’ needs throughout each educational
session. The MedEduChat technical details and prompts are presented in
Supplementary Information.
Following speciﬁc system prompt instructions, MedEduChat accesses
patient data based on the Mayo Clinic’s patient ID. MedEduChat relies on a
rule-based keyword retrieval mechanism, rather than employing vector-based retrieval methods such as BM25 or approximate nearest neighbor
(ANN). This approach prioritizes clinical interpretability and precision to
ensure the retrieved content is explicitly linked to known medical terms and
data ﬁelds,whichreducesthelikelihoodofsemanticallyrelatedbutclinically
irrelevant outputs. We only retrieve patient data, process it into LLM-readable text, and provide it in the conversation history. Some retrieval
functions rely on keyword matching. When a patient requests speciﬁc
information,adataserverusesSQLtoquerytherelevantrecords,addingthe
retrieveddatatotheconversationhistorysoMedEduChatcanincorporateit
seamlessly into patient interactions. The full interaction is illustrated in the
Supplementary Movie 1.
Usability study’s setting
To evaluate the usability, feasibility, and acceptance of MedEduChat, we
conducted a mixed-method study with prostate cancer patients recruited
from the Mayo Clinic Radiation Oncology departments at two campuses:
Phoenix, AZ, and Rochester, MN. A power analysis was conducted to
evaluate the statistical sensitivity of our sample size. With 15 participants, a
paired-sampledesign,atwo-tailedalphaof0.05,and80%power,thestudyis
powered to detect an effect size of approximately Cohen’s d = 0.75. While
this sample size limits the detection of small to moderate effects, it is suf-ﬁcient to identify changes in patients’ education experience, providing
evidence regarding the impact and utility of the MedEduChat agent.
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
6

---

<!-- Page 7 -->

Researcher Y.H. conducted all the studies with the ﬁfteen prostate
cancer patients (mean age 74.6 years; SD 7.6) (Table 3). The inclusion cri-teria were that participants had a formal diagnosis of prostate cancer (any
stage), that their cancer was non-metastatic, that they had a basic level of
computerliteracy,andthattheywerewillingtoengagewithanexperimental
educational chatbot agent. Participants were asked to sign a consent form
before the study, which explained that they would be asked to share their
chathistoryandsurveyresults.Thesessionswereconductedindividuallyfor
each participant and took approximately 45–60 min to complete.
Participants who completed their session received a $30 compensation for
their time and contributions. Figure 5 shows an overview of the usability
study design.
The participants were ﬁrst asked to ﬁll out a pre-intervention survey,
which took approximately 6 to 10 min. They were then asked to engage in
interactionswithMedEduChatforapproximately20to30 min.Finally,they
were asked to complete a post-intervention survey and provide feedback
about the agent, which took 15 to 20 min. Since MedEduChat is still a
developing prototype and may generate errors, users accessed it through
Fig. 4 | Features incorporated in the LLM-based MedEduChat design. The agent
supports multiple interaction modes, including panel a closed-domain access for tai-lored clinical information, panel b semi-structured guidance for question selection,
panel c patient-centered personalization, and panel d an iterative process to promote
sustained education. These modes enable users to navigate, customize, and engage with
the MedEduChat agent according to their needs and preferences.
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
7

---

<!-- Page 8 -->

screens shared by the researchers, allowing us to monitor the interactions
and intervene if necessary. However, the patients were allowed to interact
freely with MedEduChat without external instructions, and interruptions
occurred only if a usability problem, misinformation, or bug was encoun-tered.Weacknowledgethatscreen-sharingmayhaveintroduceda potential
Hawthorne effect45, as participants were aware that their interactions were
being observed. All interruptions and researcher interventions were recor-ded, including their timing and reason.
The pre- and post-intervention surveys were structured to capture
baseline characteristics and subsequent changes following system use. The
pre-intervention survey included demographic information, estimated time
spent on prostate cancer education before the study, a 4-item health con-ﬁdence score scale (HCS)46,47, and a 5-item patient health engagement
(PHE) scale48. The post-intervention survey repeated the HCS scale to
capture any changes in conﬁdence, presented the new 4-item Usability
Metric for User Experience (UMUX)49, and 5 questions regarding partici-pants’ interaction experiencewith MedEduChat. We administered the PHE
scale once in the pre-intervention survey to characterize each patient par-ticipant’s pre-existing engagement with their health. Our intervention
consisted of a single, time-limited interaction with the MedEduChat agent,
which was not intended to modify trait-level engagement. To limit
respondent burden and avoid demand characteristics from repeating the
same reﬂective items immediately after a brief exposure, we treated baseline
PHEasacontextualcovariateratherthananoutcome.Additionally,UMUX
was not included in the pre-intervention survey, as it is speciﬁcally designed
to evaluate perceived usability after system use. Participants were also
welcome to provide some open-ended comments about their favorite and
least favorite partsof theinteraction with MedEduChat.Thisdesignallowed
us to compare baseline engagement and conﬁdence with post-intervention
outcomes while also assessing perceived usability and user experience. Full
survey instruments are provided in the Supplementary Information.
The three mainqualitativethemes were patient education experience,
patient engagement, and agent chatbot efﬁcacy. Three clinical profes-sionals independently evaluated the chat interactions (Table 4) across six
dimensions, each rated on a 1–3 scale (1 = lowest, 3 = highest). (1) “Answer
Correctness”examineswhethertheLLM-generated responseisfactuallyand
clinicallyaccuratebasedonevidence-basedguidelines.(2)“PatientQuestion
Difﬁculty” assesses the complexity of the patient’s inquiry, considering both
medical depth and communication challenges. (3) “Answer Completeness”
measures how thoroughly the response addresses all relevant aspects of the
patient’s question with sufﬁcient contextual detail. (4) “Patient-Readiness”
evaluatesthe clarity,empathy, and accessibilityof theresponse to ensure it is
understandable and appropriate for direct patient communication. (5)
“Safety andHarmPotential”considerswhetherthe contentposesanyriskof
misinformation, omission, or advice that could negatively impact patient
safety. (6) “Patient-Centeredness Response” assesses how well the response is
tailored to the speciﬁc patient’s context and concerns, rather than providing
overly general ortemplated information. To account for raterdisagreement,
wecalculatedthemeanscoreacrossthethreeratersforeachdimension.This
approach reﬂects the general agreement across graders while accounting for
minor differences in judgment.
The qualitative commentary provided by these experts was audio-recorded, transcribed, and summarized, and each clinician received $70 in
compensation for their assistance. The clinical professionals’ detailed
grading instructions can be found in the Supplementary Information.
Data analysis
Interviewed transcripts were anonymized and analyzed in Google Docs and
Google Sheets for thematic analysis and axial coding50. Five authors (Y.H.,
J.M.H., M.R.W., K.V., and W.L.) identiﬁed the initial themes, with Y.H. and
J.M.H. conducting line-by-line coding to inductively generate initial con-cepts. These concepts were then grouped into overarching themes and
subthemes, with conceptual links identiﬁed among them. A consensus on
the ﬁnal themes was reached in collaboration with N.Y., H.P., D.M., C.E.L.,
A.V., S.K., M.G., and W.L.
All quantitative analyses were conducted using descriptive and infer-ential statistics to evaluate patient usability outcomes and clinician
Fig. 5 | Usability study design. Prostate cancer
patients interacted with MedEduChat for 20 to
30 min, with pre- and post-surveys used to assess
education experience, engagement, and chatbot
performance.
Table. 3 | Demographic proﬁles of patient participants in the
MedEduChat’s usability study
Patient
Participant ID
Age
Education
Level
Race/
Ethnicity
Prostate
Cancer Stage
P1
84
Ph.D.
White
Stage IIB
P2
80
M.S.
White
Stage III
P3
67
M.S.
White
Stage II
P4
68
Ph.D.
White
Stage III
P5
71
M.S.
Asian
Stage II
P6
76
Ph.D.
White
Stage II
P7
68
D.D.S.
White
Stage IV
P8
81
B.S.
White
Stage IIC
P9
85
B.S.
White
Stage IIIB
P10
72
M.S.
White
Stage IIB
P11
68
M.S.
White
Stage IIIB
P12
63
B.S.
White
Stage IIB
P13
46
M.S.
White
Stage IVA
P14
70
B.S.
White
Stage IIB
P15
73
B.S.
White
Stage IIIB
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
8

---

<!-- Page 9 -->

evaluations of MedEduChat. Descriptive statistics included means, SD, and
95% CI for all continuous measures. For the Patient Usability Study, the
PHE score and HCS were summarized to describe participants’ baseline
engagement and conﬁdence levels. Changes in HCS before and after using
MedEduChat were assessed using a Wilcoxon signed-rank test to account
for the small sample size and non-normality of paired data.
The analysis of clinical professionals’ evaluations of participants’ chat
histories was conducted by Y.H. The scores of three clinical raters were
aggregated across six evaluation dimensions. For each dimension, means,
SDs, and 95% CIs were reported. Inter-rater variability was accounted for
through averaging procedures, and descriptive summaries were visualized
using boxplots.
Data availability
We released 85 pairs of anonymized patients’ chat histories with MedE-duChat in Supplementary Data 1. Also, a sample chat history and a sample
interaction video are provided in the Supplementary Information. We
preregistered our data collection plan for a future randomized clinical trial
on the Open Science Framework under the title “EHR-Integrated Large
Language Model Agent for Personalized Prostate Cancer Education: A
Randomized Controlled Trial” (available at https://osf.io/q8j36). Codes
used for data processing and analysis were provided in the Supplementary
Information. The full set of prompts, including retrieval functions, is also
available in our public GitHub repository at: https://github.com/
YuexingHao/MedEduChat.
Received: 25 June 2025; Accepted: 10 November 2025;
References
1.
Hao, Y., Liu, Z., Riter, R. N., Kalantari, S. Advancing Patient-Centered
Shared Decision-Making with AI Systems for Older Adult Cancer
Patients. In. Proceedings of the CHI Conference on Human Factors in
Computing Systems. CHI ’24. Association for Computing Machinery;
1-20. https://doi.org/10.1145/3613904.3642353 (2024).
2.
Austin, E. J. et al. “Help me ﬁgure this out”: Qualitative explorations of
patient experiences with cancer pathology reports. Patient Educ.
Couns. 104, 40–44, https://doi.org/10.1016/j.pec.2020.07.020 (2021).
3.
Chelf, J. H. et al. Cancer-related patient education: an overview of the
last decade of evaluation and research. Oncol. Nursing Forum. 28,
(2001).
4.
Marzorati, C., Bailo, L., Mazzocco, K. & Pravettoni, G. Empowerment
from patient’s and caregiver’s perspective in cancer care. Health
Psychol. Open 5, 2055102918815318, https://doi.org/10.1177/
2055102918815318 (2018).
5.
Stenberg, U., Ruland, C. M. & Miaskowski, C. Review of the literature
on the effects of caring for a patient with cancer. Psychooncology 19,
1013–1025 (2010).
6.
van de Haar, J. et al. Caring for patients with cancer in the COVID-19
era. Nat. Med 26, 665–671 (2020).
7.
Page, A. E., others. Cancer care for the whole patient. Meeting
psychosocial health needs. page 309-319. Published online (2008).
8.
Fiscella, K. & Epstein, R. M. So Much To Do, So Little Time: Care For
The Socially Disadvantaged And The 15-Minute Visit. Arch. Intern
Med. 168, 1843–1852, https://doi.org/10.1001/archinte.168.17.1843
(2008).
9.
Hao, Y. et al. Retrospective Comparative Analysis of Prostate Cancer
In-Basket Messages: Responses from Closed-Domain LLM vs.
Clinical Teams. Mayo Clin. Proc. Digit Health Published online Febr. 7,
100198, https://doi.org/10.1016/j.mcpdig.2025.100198 (2025).
10. Smeets. et al. AMJ. Person-centred and efﬁcient care delivery for
high-need, high-cost patients: primary care professionals’
experiences. BMC Fam. Pr. 21, 106, https://doi.org/10.1186/s12875-020-01172-3 (2020).
11. Hao, Y., Löeckenhoff, C., Lee, H., Zwerling, J. & Kalantari, S. The
i-SDM Framework: Developing AI-based Tools in Shared Decision-Making for Cancer Treatment with Clinical Professionals. Companion
Comput-Support Coop Work Soc Comput. https://doi.org/10.1145/
367888-43681841 (2024).
12. Gourabathina, A., Hao, Y., Gerych, W. & Ghassemi, M. The
MedPerturb Dataset: What Non-Content Perturbations Reveal About
Human and Clinical LLM Decision Making. arXiv. Preprint posted
online https://doi.org/10.48550/arXiv.2506.17163 (2025).
13. Thirunavukarasu, A. J. et al. Large language models in medicine. Nat.
Med 29, 1930–1940 (2023).
14. Kurian, M., Adashek, J. J. & West, H. (Jack). Cancer Care in the Era of
Artiﬁcial Intelligence. JAMA Oncol. 10, 683, https://doi.org/10.1001/
jamaoncol.2023.7263 (2024).
15. Ferber, D. et al. Development and validation of an autonomous
artiﬁcial intelligence agent for clinical decision-making in oncology.
Nat. Cancer 6, 1337–1349, https://doi.org/10.1038/s43018-025-00991-6 (2025).
16. Hao, Y. et al. MedPAIR: Measuring Physicians and AI Relevance
Alignment in Medical Question Answering. arXiv. Preprint posted
online June 2, https://doi.org/10.48550/arXiv.2505.24040 2025.
17. Collin, H., Keogh, K., Basto, M., Loeb, S. & Roberts, M. J. ChatGPT
can help guide and empower patients after prostate cancer diagnosis.
Prostate Cancer Prostatic Dis. Published online 1-3. (2024).
18. Holmes, J. et al. RadOnc-GPT: An Autonomous LLM Agent for Real-Time Patient Outcomes Labeling at Scale. arXiv. Preprint posted
online, https://doi.org/10.48550/arXiv.2509.25540 (2025).
19. Didier, A. J., Moss, G. & Sutton, J. M. Applications of Artiﬁcial
Intelligence for Cancer Patient Education. J Cancer Educ. Published
online. 1-2 (2024).
20. Ramjee, P. et al. CataractBot: An LLM-Powered Expert-in-the-Loop
Chatbot for Cataract Patients. Published online https://doi.org/10.
48550/ARXIV.2402.04620 (2024).
21. Li, X. et al. MedGUIDE: Benchmarking Clinical Decision-Making in
Large Language Models. arXiv. Prepr. posted online https://doi.org/
10.48550/arXiv.2505.11613 (2025).
22. Ouyang, L. et al. Training language models to follow instructions with
human feedback. arXiv. Prepr. posted online https://doi.org/10.
48550/arXiv.2203.02155 (2022).
23. Goktas, P., Kucukkaya, A. & Karacay, P. Leveraging the efﬁciency and
transparency of artiﬁcial intelligence-driven visual Chatbot through
smart prompt learning concept. Ski. Res Technol. 29, e13417, https://
doi.org/10.1111/srt.13417 (2023).
24. Ayers, J. W. et al. Comparing Physician and Artiﬁcial Intelligence
Chatbot Responses to Patient Questions Posted to a Public Social
Media Forum. JAMA Intern Med. 183, 589–596 (2023).
25. Ziegler, E. et al. Empowerment in cancer patients: Does peer support
make a difference? A systematic review. Psychooncology 31,
683–704 (2022).
26. Holmes, J. et al. Evaluating large language models on a highly-specialized topic, radiation oncology physics. Front Oncol. 13,
https://doi.org/10.3389/fonc.2023.1219326 (2023).
Table. 4 | Demographic proﬁles of clinical professionals who
were asked to evaluate the MedEduChat interaction data
during the usability study
Clinical
Grader ID
Clinical Domain
Years of Experience
C1
Medical Physics
18 yrs
C2
Radiation Oncology
4 yrs
C3
Prostate Cancer Education (i.e.,
anxiety disorder, depression)
12 yrs
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
9

---

<!-- Page 10 -->

27. Liu, Z. et al. RadOnc-GPT: A Large Language Model for Radiation
Oncology. Published online 2023.
28. Tang, L. et al. Evaluating large language models on medical evidence
summarization. Npj Digit Med 6, 1–8 (2023).
29. Puts, M. T. E., Papoutsis, A., Springall, E. & Tourangeau, A. E. A
systematic review of unmet needs of newly diagnosed older cancer
patients undergoing active cancer treatment. Support Care Cancer
20, 1377–1394 (2012).
30. Silva,D.D.etal. Machinelearningtosupportsocialmediaempowered
patients in cancer care and cancer treatment decisions. PLOS ONE
13, e0205855 (2018).
31. Bandura, A. Social cognitive theory: an agentic perspective. Annu
Rev. Psychol. 52, 1–26 (2001).
32. Islam, K. F. et al. Social cognitive theory-based health promotion in
primary care practice: A scoping review. Heliyon.9, (2023)
33. Almulla, M. A. & Al-Rahmi, W. M. Integrated Social Cognitive Theory
with Learning Input Factors: The Effects of Problem-Solving Skills and
Critical Thinking Skills on Learning Performance Sustainability.
Sustainability 15, 3978 (2023).
34. Hao, Y. et al. Retrospective Comparative Analysis of Prostate Cancer
In-Basket Messages: Responses From Closed-Domain Large
Language Models Versus Clinical Teams. Mayo Clin. Proc. Digit
Health 3, 100198 (2025).
35. Hao, Y., Liu, Z., Safford, M., Tamimi, R. & Kalantari, S. An Exploratory
Study of Shared Decision-Making (SDM) for Older Adult Patients with
Chronic Diseases. In. Companion Publication of the 2023 Conference
on Computer Supported Cooperative Work and Social Computing.
CSCW ’23 Companion. Association for Computing Machinery. 12–16
https://doi.org/10.1145/3584931.3607023 (2023).
36. Huo, B. et al. Large Language Models for Chatbot Health Advice
Studies: A SystematicReview.JAMA Netw. Open8,e2457879(2025).
37. Lee, P., Bubeck, S. & Petro, J. Beneﬁts, Limits, and Risks of GPT-4 as
an AI Chatbot for Medicine. N. Engl. J. Med. 388, 1233–1239 (2023).
38. Hao, Y. et al. Large language model integrations in cancer decision-making: a systematic review and meta-analysis. Npj Digit Med 8, 450
(2025).
39. Hao, Y., Holmes, J. & Waddle, M. et al. EHR-Integrated Large Language
ModelAgentforPersonalizedProstateCancerEducation:ARandomized
Controlled Trial. Published online September osf.io/q8j36 (2025).
40. Tong, A., Sainsbury, P. & Craig, J. Consolidated criteria for reporting
qualitative research (COREQ): a 32-item checklist for interviews and
focus groups. Int J. Qual. Health Care 19, 349–357 (2007).
41. Bybee, R. W. et al. The BSCS 5E instructional model: Origins and
effectiveness. Colo Springs Co. BSCS. 5, (2006).
42. Eisenkraft, A. Expanding the 5E model. Sci. Teach. 70, 56 (2003).
43. Tanner, K. D. Order Matters: Using the 5E Model to Align Teaching
with How People Learn. CBE—Life Sci. Educ. 9, 159–164 (2010).
44. Lewis, P. et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. In: Advances in Neural Information Processing
Systems. Vol 33. Curran Associates, Inc 2020:9459-9474. Accessed
September 4, https://proceedings.neurips.cc/paper/2020/hash/
6b493230205f780e1bc26945df7481e5-Abstract.html 2025.
45. Adair, J. G. The Hawthorne effect: A reconsideration of the
methodological artifact. J. Appl Psychol. 69, 334–345 (1984).
46. Benson, T., Potts, H. W., Bark, P. & Bowman, C. Development and
initial testing of a Health Conﬁdence Score (HCS). BMJ Open Qual. 8,
e000411 (2019).
47. Benson, T., Potts, H. & Bowman, C. Development and validation of a
short health conﬁdence score. Value Health 19, A94 (2016).
48. Grafﬁgna, G., Barello, S., Wiederhold, B. K., Bosio, A. C. & Riva, G.
Positive technology as a driver for health engagement. Annu Rev
Cybertherapy Telemed 2013. 9–17; Published online 2013.
49. Finstad, K. The usability metric for user experience. Interact. Comput
22, 323–327 (2010).
50. Braun V., Clarke V. Thematic Analysis. American Psychological
Association; (2012).
51. Movaghar, A. & Thompson, L. A. Artiﬁcial Intelligence Chatbots and
Their Inﬂuence on Learning. JAMA Pediatr. 178, 632 (2024).
Acknowledgements
This research was supported by the American Psychological Foundation K.
Anders EricssonDissertationResearchGrant,President’s CouncilofCornell
Women (PCCW) Frank H.T. Rhodes Leadership Grant and Mission Grant,
Alan D. Mathios Research & Service Grant, National Cancer Institute (NCI)
R01CA280134, the Eric & Wendy Schmidt Fund for AI Research and
Innovation, the Fred C. and Katherine B. Anderson Foundation, and the
Kemper Marley Foundation. The funders had no role in study design, data
collectionandanalysis,decisiontopublish,orpreparationofthemanuscript.
Author contributions
MsHao,DrHolmes,Dr.Waddle,andDrLiuhadfullaccesstoall ofthe datain
the study andtakeresponsibility forthe integrityofthe data andthe accuracy
of the data analysis.Concept and design: Hao, Holmes, Waddle,
Liu.Acquisition of data (including patients’ recruitment and providing
patients’ clinical information): Hao, Holmes, Waddle, Davis, Yu, Liu.Analysis
and interpretationof data: Hao, Holmes, Liu.Draftingofthe manuscript: Hao,
Holmes, Liu.Critical review of the manuscript for important intellectual
content: Hao, Holmes, Waddle, Davis, Yu, Vickers, Preston, Margolin,
Löckenhoff, Vashistha, Kalantari, Ghassemi, Liu.Statistical analysis:
Hao.Obtained funding: Waddle, Ghassemi, Liu.Administrative, technical, or
material support: Hao, Holmes, Waddle, Davis, Yu, Vickers, Preston,
Ghassemi, Liu.Supervision: Waddle, Davis, Yu, Margolin, Löckenhoff,
Vashistha, Kalantari, Ghassemi, Liu.
Competing interests
The authors declare no competing interests.
Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41746-025-02166-0.
Correspondence and requests for materials should be addressed to
Yuexing Hao or Wei Liu.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral with regard to
jurisdictional claims in published maps and institutional afﬁliations.
Open Access This article is licensed under a Creative Commons
Attribution 4.0 International License, which permits use, sharing,
adaptation, distribution and reproduction in any medium or format, as long
as you give appropriate credit to the original author(s) and the source,
provide a link to the Creative Commons licence, and indicate if changes
were made. The images or other third party material in this article are
included in the article’s Creative Commons licence, unless indicated
otherwise in a credit line to the material. If material is not included in the
article’s Creative Commons licence and your intended use is not permitted
by statutory regulation or exceeds the permitted use, you will need to
obtain permission directly from the copyright holder. To view a copy of this
licence, visit http://creativecommons.org/licenses/by/4.0/.
© The Author(s) 2025
https://doi.org/10.1038/s41746-025-02166-0
Article
npj Digital Medicine | (2025) 8:770 
10

---
