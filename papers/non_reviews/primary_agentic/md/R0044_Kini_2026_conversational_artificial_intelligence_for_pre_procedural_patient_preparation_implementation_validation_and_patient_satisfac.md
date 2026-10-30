---
title: "Conversational artificial intelligence for pre-procedural patient preparation: implementation, validation and patient satisfaction."
first_author: "Kini"
year: 2026
doi: "10.1038/s41746-026-02959-x"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0044_Kini_2026_conversational_artificial_intelligence_for_pre_procedural_patient_preparation_implementation_validation_and_patient_satisfac.pdf"
total_pages: 10
---

# Conversational artificial intelligence for pre-procedural patient preparation: implementation, validation and patient satisfaction.

**Authors/First Author:** Kini  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41746-026-02959-x  
**Source PDF:** [R0044_Kini_2026_conversational_artificial_intelligence_for_pre_procedural_patient_preparation_implementation_validation_and_patient_satisfac.pdf](../pdf/R0044_Kini_2026_conversational_artificial_intelligence_for_pre_procedural_patient_preparation_implementation_validation_and_patient_satisfac.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
https://doi.org/10.1038/s41746-026-02959-x
Conversational artiﬁcial intelligence for
pre-procedural patient preparation:
implementation, validation and patient
satisfaction
Check for updates
Annapoorna Kini1 , Andriy Vengrenyuk1, Derek Pineda NP1, Yuliya Vengrenyuk1, Beth Oliver DNP1,
Grace Poon1, Yolanda Balce1, Jeffrey Bander1, Amanda Rhee1, Bruce Darrow1, Samin Sharma1&
Nicholas Gavin1
Preparing patients for cardiac catheterization requires critical but repetitive tasks. We conducted a
prospective evaluation of the AI voice assistant, Soﬁya, for pre-procedural calls in our center. A
customized Large Language Model was trained on medical knowledge and deployed on an agentic AI
framework with conversational AI. Soﬁya called patients to provide instructions, collect clinical data,
and answer questions or redirect the patient to a nurse. The study consisted of a 90-day stabilization
period with collaboration between clinicians and developers (Phase I), followed by a 90-day real-world
application led by nurses (Phase II). The primary outcome was the overall rate of successfully
completed calls reaching the end of the script with all patients answering all clinical questions. From
January 16, 2025, to July 17, 2025, 1431 patients received 1606 calls from Soﬁya. Phase I had 806 calls
whose completion rate gradually improved, reaching an average of 86.4%. High completed call rate
(87.9%) was maintained in Phase II with an additional 800 calls. AI system errors were observed in 48
(6.0%) calls during Phase I and 24 (2.6%) in Phase II. A voice-based AI assistant can successfully
augment routine tasks of pre-procedural patient preparation, allowing nurses to focus on clinical
aspects of patient care.
Cardiac catheterization is an invasive procedure that is used to diagnose and
treat patients with suspected or conﬁrmed coronary artery disease through
angiograms1. With more than one million cardiac catheterizations per-formed annually, it is one of the most widely performed cardiac procedures
in the U.S2. Pre-procedural patient education and data collection are critical
yet resource-intensive components of clinical care, particularly for proce-dures such as cardiac catheterization. Effective pre-procedural commu-nication improves patient preparedness, reduces anxiety, enhances
compliance with instructions, and contributes to better procedural out-comes, including higher success rates and fewer complications3–5. However,
traditional methods, notably phone calls conducted by clinical staff, are
labor-intensive, subject to variability in information delivery, and limited by
timeconstraintsandstafﬁngshortages6.Infact,health-careprofessionalsare
generally considered to be in one of the highest-risk groups for experiencing
burnout due to the nature of their work7–10. Chronic exposure to job stress
has been identiﬁed as the main reason for physicians and nurses to leave
their jobs11.Workplace stress and burnout are drivenbyexcessive workload,
administrative hurdles, workplace violence and harassment, inadequate
stafﬁng, and emotional weight of caring for critically ill patients12.
Artiﬁcial Intelligence (AI) - driven conversational agents are trans-forming healthcare by enhancing the efﬁciency and effectiveness of patient
care and monitoring. AI systems have demonstrated beneﬁts across several
areas: treating mental health conditions13–16 and chronic diseases17,18,
managing chronic pain19, promoting healthy lifestyles20 and delivering tai-lored patient education21,22. AI-powerednursing assistants can help alleviate
the administrative burden in hospitals and clinics by automating routine
tasks such as scheduling appointments, providing reminders and handling
repetitive queries frompatients23,24.The automationof non-urgent tasks can
help nurses focus on more complex clinical decision-making and improve
patient care. AI conversational agents have beensuccessfully used to follow-uppatients afterorthopedic surgery25,inhypertensiontreatment26,and after
healthcareinterventionforcancer,asthmaandureteroscopy27.Tothebestof
Mount Sinai Health System, New York, NY, USA.
e-mail: annapoorna.kini@mountsinai.org
npj Digital Medicine | (2026) 9:817 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

our knowledge, there hasn’t been a previous attempt to use a voice-based
conversational AI agent for pre-procedural patient preparation.
In this study, we evaluate the capacity of AI to effectively deliver tai-lored pre-procedural instructions, assess patient readiness, and capture
critical pre-procedural data. As a high-volume catheterization laboratory,
our physicians perform more than 16,000 procedures every year. The day
beforetheprocedure,eachpatientreceivesa15-20-minutephonecallfroma
nurse with pre-procedural instructions and a clinical questionnaire. Patient
preparedness is extremely important for a successful and safe procedure,
and notfollowingpre-proceduralinstructions might lead to cancellations or
complicationsduetoallergyreaction,bleeding,oraspiration3,28.Toaugment
and optimize the pre-procedural patient workup, we implemented a voice-based conversational AI system named Soﬁya in our cardiac catheterization
laboratory (CCL). Our goal was to help optimize nurses’ workload by
automating repetitive administrative tasks and patient data collection and
allowing them to focus on critical issues of direct patient-facing care, while
maintaining a high level of patient satisfaction. The total number of suc-cessfully completed calls made by Soﬁya was evaluated during a two-phase
implementation period. In addition, we evaluated patient satisfaction using
post-procedural surveys.
Results
Patient characteristics
Over the six-month study period, from January 16 to July 17 2025, 1431
patients scheduled for cardiac catheterization received 1606 calls from
Soﬁya with pre-procedural instruction and a clinical questionnaire (Sup-plementary Table 1). The patients' mean age was 67.1 ± 10.4 years, and 28%
were female. The study population was ethnically diverse and consisted of
52% white, 17% black, 16% Asian, and 13% other ethnicities. Most patients
had previously diagnosed single- or multi-vessel coronary artery disease
(73%), and more than a third of patients had a previous percutaneous
catheterizationprocedure.Baselinedemographicandclinicalcharacteristics
were similar in the two phases of the study (Supplementary Table 1).
AI system call completion rate
During the 6-month study period, the total number of Soﬁya calls was
1606; 806 calls were performed in the ﬁrst 90-day optimization period
(Phase I) and 800 calls in the subsequent 90-day routine-use Phase II
(Table 1). The total completion rate was 696 (86.4%) and 703 (87.9%)
in Phases I and II, respectively. In the completed call groups, the
number of fully automated and not requiring human intervention calls
in each study period was 295 (36.6%) and 341 (42.6%). Soﬁya calls
requiring a quick protocol-driven callback from a nurse to clarify
medication use or answer a patient’s question were 303 (37.6%) and
268 (33.5%) in Phases I and II. In Phase I, 98 (12.2%) calls had an
appropriate conversion to a human call, with the most frequent reason
being patient refusal to talk to AI (n = 35). A similar number of calls, 94
(11.8%), were converted to a nurse call in Phase II.
InPhaseI,110(13.6%)callsdid notreachtheend and wereclassiﬁed as
incomplete, either due to patients not answering the phone or hanging up,
62(7.7%),orduetoAIsystemerrors,48(6%)(Table1).Atotalof97(12.1%)
calls were incomplete in Phase II, 73 (9.1%) due to patient-related issues and
24 (3.0%) due to AIsystem issues. Most of the AIissueswereassociated with
technicalerrorsduetoatemporarydowntimeoftheportal,23(2.9%)and21
(2.6%) in Phases I and II. AI hallucination rate leading to an incomplete call
was low, 6 (0.7%) in Phase I, indicating that accurate responses to patients’
questions were provided in 99.3% of the calls. In one instance, Soﬁya pro-vided a positive answer to a patient asking whether they need to stay
overnight after the procedure despite the lack of information in the
knowledge base. In another call, Soﬁya provided the wrong callback num-ber. After reviewing the calls, nurses had to call these patients and clarify the
information. There was no incidence of AI hallucination leading to an
incomplete call in Phase II.
Temporal trends of weekly successfully completed calls according
to AI technology upgrades and new feature implementations in Phase
I of the study are shown in Fig. 1a. The rate of successfully completed
calls increased from 58.3% to 92% during the study period. Based on
the clinical team and patient feedback, we implemented a series of
major upgrades with the main focus to improve patient engagement
and response rate, including: (1) splitting patient name and date of
birth (DOB) ﬁelds to simplify veriﬁcation; (2) sending a text message
notifying the patient about a scheduled appointment and incoming AI
voice call from Soﬁya; (3) improving DOB validation; (4) switching to
a new phone number with the hospital’s area code and preﬁx to help
patients differentiate Soﬁya’s calls from unsolicited calls; and (5)
upgrading and updating the customized LLM. As a result of the
updates and new feature implementation, the weekly rate of com-pleted calls had consistently exceeded 90% during the last month of
the study. After the initial optimization period, we were able to
maintain high weekly rates of completion calls during the subsequent
90-day period of routine operation (Fig. 1b) except for the week of
June 16th, when most Phase II technical errors were identiﬁed
(Table 1).
Clinical efﬁciency and nursing workload reduction
Soﬁya-assisted patient preparation averaged 8.9 min compared to
20 min in the manual approach without AI. This reduction in nursing
workload corresponds to an annual time saving of 26,869 min
((636 + 571) × (20 min–8.9 min)) × 365/182). This time saving is
equivalent to 37.3 twelve-hour nursing shifts per year.
Table 1 | Completion call rates in the prospective two-phase
evaluation of an AI voice assistant, Soﬁya, implementation for
pre-procedural patient preparation
Phase 1
Phase 2
Patient calls
N = 806
N = 800
Call completion
696 (86.4%)
703 (87.9%)
Patient self-service resolution,
no callback
295 (36.6%)
341 (42.6%)
Protocol-driven callback
needed
303 (37.6%)
268 (33.5%)
Clinical questionnaire
170 (21.1%)
172 (21.5%)
Clinical clariﬁcations
65 (8.1%)
44 (5.5%)
Human callback requested
12 (1.5%)
12 (1.5%)
Logistical, cancel, reschedule
56 (6.9%)
40 (5.0%)
Appropriate human call
conversion
98 (12.2%)
94 (11.8%)
AI refusal
35 (4.3%)
22 (2.8%)
Scheduling issues
22 (2.7%)
35 (4.4%)
Not patient speaking
20 (2.5%)
12 (1.5%)
Human data entry error
17 (2.1%)
8 (1.0%)
Asked to speak to human
4 (0.5%)
17 (2.1%)
Call non-completion
110 (13.6%)
97 (12.1%)
Patient-related issue
62 (7.7%)
73 (9.1%)
No answer
42 (5.2%)
47 (5.9%)
Hung up (usually at start)
20 (2.5%)
26 (3.3%)
AI system reliability issue
48 (6.0%)
24 (3.0%)
Technical error
23 (2.9%)
21 (2.6%)
Patient validation failed
14 (1.7%)
1 (0.1%)
Hallucination
6 (0.7%)
0 (0.0%)
Disruptive conditions (TV, noise)
5 (0.6%)
2 (0.3%)
Soﬁya’s performance after a 90-day optimization period (Phase I) and during a subsequent 90-day
routine operation under nurse supervision and no active optimization (Phase II).
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
2

---

<!-- Page 3 -->

Patient satisfaction
The overall patient satisfaction score was 94.6% and 98.1% in Phase I and II
respectively (Table 2). Soﬁya achieved the highest score on the questions
regarding phone call “matching procedure experience”, “aligning with
expectations”, and “instruction clarity”.
Discussion
Healthcare systems are increasing efforts to utilize AI to automate and assist
clinical staff in time-consuming and repetitive tasks related to patient
engagement, caregiving, and data management. Despite efforts, most prior
studies have been limited to text-based chatbots or controlled research
environmentsratherthanroutineclinicaluse29,30.Themajorityofhealthbots
use a ﬁnite-state input when a dialog is led by the system and follows a
predetermined algorithm, and only a few apps use machine learning and
natural language processing31. In this prospective study, we deployed a
voice-based AI platform, Soﬁya, which conducts pre-procedural telephone
calls for patients scheduled for cardiac catheterization in a high-volume
CCL. Soﬁya called patients scheduled for cardiac catheterization procedures
to provide instructions (arrival time, directions, parking, diet, etc.), collect
medical information (allergies, medications), and answer questions.
Based on the analysis of 1606 calls to 1431 patients, we demonstrated
that such an AI system was able to successfully complete most patient calls.
In the ﬁrst 90-day optimization period, the overall rate of successfully
completed calls was 696 (86.4%). In the completed calls group, 295 (36.6%)
calls were fully automated and did not need a callback from the nurses after
review, 303 (37.7%) calls required a quick protocol-deﬁned clarifying call
from a nurse, and 98 (12.2%) calls were appropriately converted to a human
call. One hundred and ten (13.7%) calls did not reach the end and were
classiﬁed asincomplete due topatient-related issues(patientsnotanswering
the phone or hanging up) 62 (7.7%) or AI system reliability issues 48 (6.0%).
Fig. 1 | Temporal trends of call completion rates. The weekly rate of successfully
completed calls (blue line) during prospective two-phase evaluation of an AI voice
assistant, Soﬁya, for pre-procedural patient preparation. a Temporal trends (orange
line) of the completed call rates according to Soﬁya’s major updates (red dotted line)
and new features implementation (orange dashed lines) during the ﬁrst three month
of the evaluation study (Phase I). b Completed call rates during the subsequent three
months of a routine operation without signiﬁcant changes to the system (Phase II).
For both phases, the green dotted line represents their respective average completion
rates. AI, Artiﬁcial Intelligence; DOB, Date of Birth; Txt, text; LLM, Large
Language Model.
Table 2 | Patient satisfaction score
Phase I
Phase II
(n = 542)
(n = 571)
1
Instruction clarity
97.2
99.1
2
Adequate preparation
94.5
97.4
3
Easy to understand
94.1
97.4
4
Align with expectations
97.4
99.1
5
Phone call matching procedure experience
97.4
99.1
6
Level of comfort during call
93.9
98.3
7
Level of detail provided
95.2
98.3
8
Effectiveness of questions answered
95.7
99.1
9
Areas that were unclear or lacking
89.1
96.5
10
Overall call effectiveness in preparing for procedure
92.1
97.4
10-Question Average Satisfaction %
94.6
98.1
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
3

---

<!-- Page 4 -->

During the ﬁrst implementation phase, the effectiveness of AI automation
showed consistent improvement with each system upgrade reaching a
weekly completion rate exceeding 90% at the end of the phase. We were able
to maintain a high completed call rate, 703 (87.9%), and low rates of AI
errors,24(3%),inthesubsequent90-daynurse-ledroutineoperationperiod
without system updates.
The ﬁndings suggest Soﬁya’s strong ability to reach patients, provide
instructions, collect clinical variables, and either answer patient’s questions
or report a call as requiring human assistance. The ﬂexibility of our LLM-based system is important in real-world pre-procedural calling, where
patient questions often do not follow a ﬁxed script but still require safe
escalation when outside the system’s supported scope. In our study, more
than one-third of all calls were fully automated and did not require human
intervention. Another third of the calls required a quick callback from a
nurse clarifying speciﬁc clinical ﬁndings identiﬁed and documented by
Soﬁya, allowing nurses to focus their attention on the clinical aspects of the
call. Those patients who completed a call with Soﬁya patients expressed an
overall positive view of their experience, conﬁrming that AI-assisted phone
callshavethepotentialtooptimizeclinicalprocesseswhilemaintaininghigh
levels of patient satisfaction. The study’s comprehensive user-centered
evaluation metrics allowed us to assess the impact of the AI system on our
clinical tasks and its effectiveness in user-interactive conversations32.
In addition to performance and reliability assessment of the new AI
system, the study provides valuable insights into the implementation pro-cess and major barriers to achieving a high level of call completion. Insuf-ﬁcient patient engagement and response rate at the beginning of the
optimizationperiod(PhaseI)wassigniﬁcantlyimprovedafterintroducinga
text message notiﬁcation prior to Soﬁya’s call and changing the phone
number to a hospital number (Fig. 1a). Optimizing patient name and DOB
validation further contributed to improved completion rate at the end of the
study period. AI automation showed signiﬁcant improvement during the
3-month optimization phase and reached a high level of completed calls in
the last improvement cycle of over 90%.
Preparing patients for cardiac catheterization requires critical but
repetitive tasks to ensure that the patient is ready for the procedure and the
clinical team is prepared for special circumstances such as allergies and
medications. Occupational burnout syndrome is characterized by emo-tional exhaustion and depersonalization, and leads to decreased effective-ness at work as well as diminished quality of patient care33. Without
adequate intervention, the global deﬁcit of health-care workers is estimated
to reach 18 million by 203034. As a result, as procedure volumes rise and
workforce shortages intensify, this manual approach is becoming increas-ingly unsustainable. Conversational AI systems can help reduce the work-load and resulting burnout by automating routine tasks such as providing
medical reminders, scheduling appointments, and managing repetitive
queries from patients. By automating the non-urgent and non-critical tasks,
conversational AI systems can help health-care professionals focus on more
important critical aspects of direct patient-facing care and care that better
utilizes their expertise. Our estimate of nurse workload reduction yielded an
average of 8.9 minutes per patient prepared with Soﬁya, a signiﬁcant
reduction from the 20-minute baseline average. Annually, for patients
completing the full protocol, this efﬁciency gain reclaims 26,869 min,
equivalent to 37.3 twelve-hour nursing shifts. By reducing routine non-clinical tasks by approximately two months per year, Soﬁya enables skilled
nurses to refocus their time on clinical work.
Although the overall patient feedback was overwhelmingly positive,
Soﬁya was unable to reach 57 patients due to the patient’s refusal to engage
with AI. It is possible that the number of AI refusals will decrease in the
future as patients become more comfortable and familiar with similar
technologyusedinotherindustries,asmanyservicesshiftfromin-personto
digital access. However, the process might be more complicated and involve
broader concerns within the health-care system. In a recent survey of U.S.
adults, most respondents reported low trust in their health-care system to
useAI responsibly(65.8%) and low levels of trust in theirhealth-caresystem
to ensure that AI tools would not harm them (57.7%)35. The main predictor
of low trust was previous experiences of discrimination while seeking care,
while neither lack of AI knowledge nor health literacy was associated with
these attitudes toward AI. As AI-based tools are implemented into clinical
practice, it is important to address patient concerns, provide education on
how the tools are being used, and what safeguards are placed to protect
them. In our use case, we ensureda low threshold for calls to be converted to
a human in favor of patient satisfaction.
Despite the rapid development of AItechnology, signiﬁcant challenges
must be addressed before AI can be widely implemented in clinical
practice23. Key barriers include lack of knowledge about AI, concerns
regarding its reliability and accuracy, issues related to data privacy and
security, worries about the impact on patient relationships, and fears of job
loss due to automation36. AI education and training, technical assistance,
active involvement of clinicians in AI systems development, institutional
support and regulatory oversight can help overcome some of the barriers
and facilitate the implementation of AI in healthcare37,38. To be able to call
patients, Soﬁya had to undergo extensive and rigorous review by a series of
institutional committees assessing data security, AI risks, compliance, and
ethicalissues.Weaddressedthepossibilityoferrorsbycarefulmonitoringof
all calls and performing a clinician attestation for each AI-generated report.
All calls were reviewed for accuracy by RN, particularly focusing on the
clinical variables collected before each encounter. One of the most impor-tantandcoreethicalconsiderationsisbalancingtechnologyandthe“human
touch.” AI integration should be approached carefully due to the sig-niﬁcance of the nurse–patient relationship and ethical concerns regarding
the “human” aspect of nursing. In addition, patients’ attitude toward AI can
signiﬁcantly inﬂuence its acceptance, underscoring the importance of a
patient-centered approach to the implementation of clinical AI.
Patients bring diverse levels of understanding across numerous
dimensions, including language, clinical expertise, generalized interest, and
overall reading comprehension. The ability to adapt content and commu-nications can be truly transformative to fostering greater patient under-standing, engagement and, ultimately, adherence to their care plans over
time. In contrast to text-based mobile or web-based AI technology, voice-enabled systemsprovide human-like verbalcommunication,a more natural
and intuitive experience, and help remove technological barriers in cases of
lower literacy. These capabilities make it more likely for patients to
understand the procedure, the actions they need to undertake, and the
rationale for these actions. Digital health elevates health equity, but only for
thosewithaccesstonewtechnology39.Patientswholackreliableaccesstothe
internetor asmartphonemayexperiencea gap inAI-based care. Soﬁya does
not require any additional technology or devices and is able to effectively
reach patients using either cell phones or landlines.
Soﬁya experienced common limitations of speech recognition tools
such as background noise, accents, speaking styles, and vocabulary size.
Some of the classiﬁcations, such as “no answer” and “hung up” in the
patient-related reasons for a call not being completed, could potentially fall
into another category, but we did not interrogate the patients for the
underlying reason. Patients who required a family member, caregiver, or
interpretertocomplete thecallwerenotincludedinthestudyincompliance
with hospital policy. As a result, the ﬁndings may not fully generalize to
patients who rely on caregiver-mediated communication, including some
older adults and patients with limited English proﬁciency. Since the feed-back questionnaire is speciﬁcally investigating whether a patient felt that
Soﬁya prepared them for a procedure, we only queried patients who were
able to getto the end of the call script and ﬁnish the clinical questionnaire. A
signiﬁcant limitation of the assessment is compliance bias, as these patients
are more likely to provide favorable feedback. Patients who refused AI
engagement or had a technical error are not represented in the feedback. In
addition, patient satisfaction survey was not previously validated.
Enhancements are planned to include a callback feature, multilingual
support, adding text messages with directions and parking instructions,
assisting patients with directions within the hospital, expanding to include
patients scheduled for biopsy and peripheral disease procedures, and
including limited medication instructions. EHR integration will further
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
4

---

<!-- Page 5 -->

automate the workﬂow and simplify the administrator’s role. Additionally,
we are working on automating post-discharge follow-up calls.
In conclusion, the study describes a two-phase implementation project
of a voice-based conversational AI system, Soﬁya, in the pre-procedural
clinical workﬂow for cardiac catheterization. Soﬁya called patients sched-uled for the procedure to provide pre-procedural instructions, collect
medical information, and answer patient’s questions. Soﬁya was able to
successfully complete most of the calls in both implementation phases, 696
(86.4%) during the optimization period and 703 (87.9%) in the subsequent
real-word performance phase. More than one-third of all calls were fully
automated and did not need a callback from the nurses after review, and
another third of the calls required a quick callback from a nurse clarifying
speciﬁc clinical ﬁndings identiﬁed by Soﬁya. Conversational AI systems
have the potential to automate routine components of pre-procedural
patient preparation, allowing healthcare professionals to redirect their focus
toward more complex clinical tasks.
Methods
In this section, we describe details of the pre-procedural phone calls, the
conversational AI platform, and the two-phase implementation study.
Pre-procedural phone call
A registered nurse (RN) calls a patient the day before the procedure (1) to
provide scheduling and logistics details (arrival time, where to check in,
parking and transportation advice), overview of the procedure, fasting
instructions, and post-procedure planning; (2) to collect relevant clinical
data, such as current medications and provide instructions (which
prescription medications to take and which ones to hold, such as oral
anticoagulants), allergies and comorbidities (any allergies to contrast
dye, iodine, or shellﬁsh, as well as dialysis, and active fever symptoms);
(3) to answer patient’s questions and generate a report for the electronic
health records (EHR). Pre-procedural preparation workﬂow before AI
implementation is described in Table 3. We aimed to automate the
repetitive administrative tasks of the call, collect data, as well as answer
simple patient inquiries to allow the nurses to focus on more complex
clinical encounters.
Conversational AI system, Soﬁya
Soﬁya is a customized conversational LLM and agentic AI system that
incorporates our preferred instructions, patient call script for obtaining
clinical information, and general information about our center. Unlike rule-based automated call systems that depend on predeﬁned decision trees and
ﬁxed response mappings, the LLM-enabled agentic architecture allows
Soﬁya to interpret varied patient phrasing, respond to compound or
unexpected questions, and maintain conversational ﬂow across multi-step
interactions. To reduce inaccurate responses, the systemwas constrained by
domain-speciﬁc instructions, curated knowledge sources, escalation rules
for unsupported topics, and mandatory RN review of all encounters.
The system includes: (1) an AI-powered response generator module,
which is a LLM trained on medical and procedural knowledge to provide
contextual responses to inquiries in text format; (2) an AI-powered speech
recognition and voice synthesis module that serves as an intermediary
between the response generator and the patient, utilizing text-to-speech
(TTS) and speech-to-text (STT) services; (3) a call manager module that
handles call routing between the patient and the AI modules through a
VOIP gateway; and (4) an agentic AI orchestration module that coordinates
the components to create a coherent voice call (Supplementary Figure 1).
The new AI-powered workﬂow is shown in Table 3 and Fig. 2. Soﬁya
initiates a call using a schedule and automatically re-dials the patient if
needed. Following patient validation, Soﬁya (1) provides basic and
logistical information; (2) collects patient’s data on allergies, blood
thinner use, diabetes status, dialysis, medication pump, and fever; (3)
answers patient’s questions or redirects the patient to a nurse. Soﬁya
provides brief pauses allowing patients time to write down important
information, the option to repeat any details, and the ability to hold and
wait upon the patient’s request. After the call, Soﬁya updates the call’s
status and monitoring dashboard, facilitating review by a nurse. After the
call has been veriﬁed by the RN, Soﬁya generates a call encounter report,
which is then added to the patient’s EHR.
Customization and implementation
We customized the system through close collaboration among cardiol-ogists, nurses, and AI software developers. Soﬁya ingested documenta-tion detailing procedure and location information, as well as an
extensive list of frequently asked questions and answers to help it
respond to patient inquiries, including clinical and procedural queries.
The virtual assistant was instructed not to provide any medication-related advice and to report such patients' requests for human review. In
the monitoring dashboard, Soﬁya classiﬁes all calls according to pre-deﬁned criteria based on the outcome of each encounter (Fig. 3).
“Completed” calls were those that successfully reached the end of the
script and where no key clinical questions were answered with a “yes”.
“Needs veriﬁcation” calls were those that reached the end of the script,
but where at least one of the clinical questions was answered “yes” (for
example, the question about anticoagulant use). “Needs attention” calls
were those that did not reach the end of the script due to a patient hang-up, inability to reach the patient, or a system issue. The nursing team
reviews all calls in order of priority, starting with calls classiﬁed as
“Needs Attention”, then those classiﬁed as “Needs Veriﬁcation”, and
ﬁnally those classiﬁed as “Completed” calls. A classiﬁcation of “Waiting
on Patient” indicates that a voicemail was identiﬁed and a message left
requesting the patient to call back to Soﬁya within a two-hour window,
where they can independently initiate their intake process. All calls are
reviewed for accuracy, particularly focusing on the clinical variables
collected before each encounter is veriﬁed by an RN, and a report can be
generated. Calls that started in the states “Completed” or “Needs
Table 3 | Clinical workﬂow before and after implementation of AI voice assistant, Soﬁya, for pre-procedural calls
Before AI implementation
After AI implementation
RN’s old workﬂow
RN’s new workﬂow
Soﬁya’s workﬂow
Call initiation
RN calls patient; no patient answer is a
challenge
Soﬁya calls per Admin-entered schedule;
re-dials if no answer
Providing basic and logistical
information (time, place, directions, etc.)
RN spends time providing basic
information
Soﬁya provides information during the call
after patient validation
Collecting clinical data on medications
and allergies
RN collects clinical data and enters it into
the EHR as a note
RN validates and calls the patient
back if needed
Soﬁya collects the data and generates a
report
Answering patient’s questions
RNs answer simple, repetitive, as well as
complex questions
RN veriﬁes Soﬁya’s answers;
provides answers only if needed
Soﬁya answers questions based on training
or redirects the patient to a nurse
Report
RNs manually enter the report into
the EHR
Admin scans Soﬁya’s reports to EHR
RN registered nurse, Admin administrator, EHR electronic health record system.
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
5

---

<!-- Page 6 -->

Fig. 2 | Soﬁya workﬂow diagram. (1) Soﬁya contacts the patient scheduled for
catheterization and provides instructions, collects clinical variables, and answers
questions; (2) The conversation, summary, and clinical variables are made available
for review on the online portal; (3) Registered nurses (RNs) review calls on the portal
and call the patient back based on protocol-driven reasons if needed; (4) RN makes
necessary comments or changes and veriﬁes the AI-generated report validity of the
information; (5) The report is scanned into the electronic health record (EHR) of the
patient. AI, Artiﬁcial Intelligence; IV, Intravenous.
Fig. 3 | Soﬁya portal monitoring dashboard showing the status of each call. For each AI-assisted call on the portal, a new record is created reﬂecting the status of the call,
allowing the nurses to prioritize their review in order of urgency. AI, Artiﬁcial Intelligence.
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
6

---

<!-- Page 7 -->

Veriﬁcation” become “Veriﬁed” upon clinician review, and calls starting
as “Needs Attention” become “Resolved” upon clinician review. The
nurse reviewing calls was able to return to direct patient care after all calls
were either “Veriﬁed” or “Resolved”.
Education and training
Interacting with AI tools is still a relatively rare experience, especially in a
healthcare setting. Nurses underwent one-on-one training with Soﬁya
superusers who understood the full spectrum of features. Soﬁya superusers
were RNs from the catheterization laboratory who had previously per-formed standard pre-procedural calls. They received hands-on, in-person
training in portal navigation, call-status review, transcript and report ver-iﬁcation, redial functions, and escalation workﬂows during the initial
implementation period. After gaining proﬁciency, they served as local
champions and ﬁrst-line support for other nurses adopting the AI-assisted
workﬂow. While reviewing calls and verifying reports came naturally as it
mirrored closely their prior workﬂow, some of the new aspects to their
workﬂow were more of a challenge. Once nurses passed the learning curve,
they were in favor of the new AI-augmented workﬂow. The learning curve
primarily involved navigating Soﬁya’s portal, reviewing transcripts and
autogenerated reports, managing redial workﬂows, and triaging calls by
status. Early support needs varied according to baseline digital literacy, but
most nurses were able to use the system independently within 1–2 days.
Implementation study design
We conducted a two-phase prospective implementation study involving
consecutive patients who underwent a catheterization procedure and
received a phone call from Soﬁya for pre-procedural preparation between
January16,2025and July17,2025.Soﬁya’sperformancewasassessedaftera
90-dayoptimizationperiodwithrapid-cycleimprovements,systemupdates
with close input from clinicians and the AI developers (Phase I) followed by
a subsequent 90-day real-world performance period without further system
optimization and nurse-led oversight (Phase II).
During the study period, patients who met the following criteria were
selected for Soﬁya’s calls: (1) patients scheduled for cardiac catheterization;
(2) English-speaking patients who did not require an interpreter; and (3)
patients who were the primary contact and did not need a family memberto
take the call. Administrative staff created patient proﬁles in the portal and
recorded their arrival times at the hospital. To prevent overwhelming the
phone lines, patient calls were made in batches to accommodate those who
called back immediately. If there was no response, the numbers were
automatically redialed. Calls were expected to be completed shortly after
they began, unless they went to voicemail. In such cases, patients had a two-hour window to return the call. The encounter report generated by Soﬁya
was reviewed by the RN for accuracy, with a particular focus on the clinical
data. Calls were triaged by the dashboard status, with priority given to
“Needs Attention” and “Needs Veriﬁcation” encounters. Nurses cross-checked key clinical variables against the transcript and performed a call-back when clariﬁcation was required, usually within 30 min after Soﬁya's
call. “Completed” call scripts were reviewedlast to rule out any out-of-script
questions or clinical variables being missed. With this workﬂow, no Soﬁya
encounter was left without RN review. After validation, the reports were
uploaded to the patient’s EHR (Fig. 2).
Study outcomes and metrics
All transcripts of calls made by Soﬁya were evaluated by study personnel,
who categorized calls as either successfully completed or incomplete based
on the following deﬁnitions:
• Successfully completed calls reached the end of the script with patient
answering all the questions and having no remaining unanswered
questions after the instructions were delivered and either (1) not
requiring a clarifying callback due to patient self-service resolution
(fullyautomatedcallsshowninFig.2,pathway1-2-4-5);or(2)protocol
driven clarifying callback due to a clinical question, patient’s request to
speak with a person or service recovery call related to logistics or
scheduling; or (3) appropriate conversion to a human call such as
refusal to interact with AI, request to cancel or reschedule the
procedure, or only a family member being available to speak. AI-generated reports for two completed calls with and without patient
callback are shown in Fig. 4. RN’s assistance with the patient’s question
regarding blood thinner medication was required in the second
example shown in Fig. 4b. The automatically generated report reﬂects
the RN’s instructions on medication use.
Fig. 4 | Reports of successfully completed AI calls. a AI-generated report of a fully automated call with no nurse call back required; b AI-generated report of a call with a
comment (red box) requiring a nurse to call back due to a medication reason. AI, Artiﬁcial Intelligence.
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
7

---

<!-- Page 8 -->

• Incomplete calls were calls that did not reach the end of the script. To
better understand Soﬁya’s ability to communicate with the patients, we
categorized the reasonsfor incomplete calls as either (1) patient-related
(patients not answering the phone or hanging up) or (2) AI system
reliability issues (technical error, patient validation failure, disruptive
conditions interfering with speech recognition, or hallucinations,
instances in which AI generated an unsupported or incorrect response
not grounded in the approved workﬂow content) (Fig. 5).
The primary study outcome was the overall completion rate for each
phase, calculated as [(the number of successfully completed calls) ÷ (total
number of calls) × (100)] during the study period.
To evaluate how upgrades in the conversational AI system impacted
system performance, in the optimization period (Phase I), we analyzed
trends in completed calls for each upgrade using a Plan-Do-Study-Act
(PDSA) approach, a widely accepted method in healthcare improvement40.
The interactive four-step PDSA model was used to implement and assess
small and incremental quality improvement changes in Phase I. For this
analysis, we calculated the weekly completion rates as follows: [(number of
successfully completed calls) ÷ (total number of calls) × (100)] during
the week.
We used the Soﬁya portal call logs in order to create a data-driven
estimate of the length of time for nurses to prepare a patient for their
procedure. For each day, we extracted the time of the last signed report and
then subtracted the time of the second signed report (as the starting time of
the ﬁrst report was not available). The daily duration of Soﬁya-assisted work
was divided by the number of patients to obtain a per-patient average time.
Because the nurses were not always focusing solely on their Soﬁya task
(taking lunch breaks or focusing on other work), we used a formula to
exclude instances where reports were signed 40 or more minutes after the
previous one. For the calls performed without the AI system (Legacy cases),
we obtained an estimate of 20 min per patient from the nurses who handle
these calls. The 40-minute exclusion logic covered 92% of patients and
corresponded to double the average legacy call duration. The resulting time
for a Soﬁya-assisted case was 8.9 min including the time to review tran-scripts, where the patient never needed to be contacted by the RN and those
that spend a long time on the phone. Using the following formula and the
data from Table 1, we estimated an average time saved per patient, and
ultimately, an annualized time savings: Annualized time saved = ((Patient
self-service calls + Protocol-driven callbacks) × (Legacy case (min) – Soﬁya
case (min))) × 365/182.
After their procedure, patients who completed an AI-assisted call were
asked to complete a post-procedural survey. The survey was developed
locally for the study to assess the instruction clarity, perceivedpreparedness,
comfort during the call, and whether patient questions were adequately
addressed. (see Supplemental Table 2 for the survey questions). The Cus-tomer Satisfaction Score (CSAT) was calculated using the formula:
[(number of satisﬁed patients) ÷ (total number of patients) × (100)]41.
Institutional review and hospital policy changes
Multiple Mount Sinai Health System (MSHS) committees, Digital and
Technology Partners groups as well as the medical board reviewed and
approved Soﬁya, including legal implications, risk and compliance assess-ment, as well as ethical and security concerns. Based on the discussions, the
Front Door Acknowledgement policy was updated by the MSHS medical
boardtonotifypatientsaboutthepossibilityofMSHSusingAItoolstoassist
in making decisions about patient care.
Ethics approval and consent to participate
Retrospective analyses of Soﬁya operational data were performed as part of
routine healthcare operations and health-system quality assessment, using
data generated during standard clinical care and program implementation,
with no additional patient contact or data collection for research purposes.
Accordingly, this component was treated as a non-research quality
Fig. 5 | Report of an incomplete AI call. The call
was classiﬁed as incomplete due to the patient
hanging up after receiving instructions without
completing the medical history questionnaire (red
box). AI, Artiﬁcial Intelligence; DOB, Date of Birth;
NPO, Nil Per Os.
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
8

---

<!-- Page 9 -->

improvement activity and did not require informed consent. The patient
satisfaction survey, not a part of routine operations, was reviewed by the
Program for the Protection of Human Subjects (PPHS) / Institutional
Review Board (IRB) at the Icahn School of Medicine at Mount Sinai
(IORG0000124) in accordance with the Declaration of Helsinki and the
PPHS ofﬁce determined that this STUDY-25-00134 was EXEMPT human
research as deﬁned by DHHS regulations (45 CFR 46.104 (d)).
Data availability
No data is shared as part of this article. Deidentiﬁed data on AI phone calls
can be made available after review and approval of a proposal by the cor-responding author.
Code availability
Statistical code underlying the results of this publication can be provided by
the corresponding author upon request.
Received: 25 September 2025; Accepted: 25 June 2026;
References
1.
Bangalore, S. et al. Evidence-based practices in the cardiac
catheterization laboratory: a scientiﬁc statement from the American
Heart Association. Circulation 144, e107–e119 (2021).
2.
Manda, Y. R. & Baradhi, K. M. Cardiac catheterization risks and
complications. in StatPearls (StatPearls Publishing, 2025).
3.
Naidu, S. S. et al. SCAI expert consensus update on best practices in
the cardiac catheterization laboratory: this statement was endorsed
by the American College of Cardiology (ACC), the American Heart
Association (AHA), and the Heart Rhythm Society (HRS) in April 2021.
Catheter Cardiovasc. Inter. 98, 255–276 (2021).
4.
Rolley, J. X., Salamonson, Y., Wensley, C., Dennison, C. R. &
Davidson, P. M. Nursing clinical practice guidelines to improve care
for people undergoing percutaneous coronary interventions. Aust.
Crit. Care 24, 18–38 (2011).
5.
Harkness, K., Morrow, L., Smith, K., Kiczula, M. & Arthur, H. M. The
effect of early education on patient anxiety while waiting for elective
cardiac catheterization. Eur. J. Cardiovasc. Nurs. 2, 113–121 (2003).
6.
McGregor, C. & Palokas, M. J. Preprocedure care for outpatients in
the cardiac catheterization lab in an acute care hospital in central
Mississippi: a best practice implementation project. JBI Evid.
Implement. 21, 167–177 (2023).
7.
Moss, M., Good, V. S., Gozal, D., Kleinpell, R. & Sessler, C. N. An
ofﬁcial critical care societies collaborative statement-burnout
syndrome in critical care health-care professionals: a call for action.
Chest 150, 17–26 (2016).
8.
Ortega, M. V. et al. Patterns in physician burnout in a stable-linked
cohort. JAMA Netw. Open 6, e2336745 (2023).
9.
Khullar,D. Burnout,professionalism, andthequalityof US healthcare.
JAMA Health Forum 4, e230024 (2023).
10. Guille, C. & Sen, S. Burnout, depression, and diminished well-being
among physicians. N. Engl. J. Med 391, 1519–1527 (2024).
11. Khamisa, N., Peltzer, K. & Oldenburg, B. Burnout in relation to
speciﬁc contributing factors and health outcomes among nurses: a
systematic review. Int. J. Environ. Res. Public Health 10, 2214–2240
(2013).
12. Committee on Systems Approaches to Improve Patient Care by
Supporting Clinician Well-Being, National Academy of Medicine, &
National Academies of Sciences, Engineering, and Medicine. Taking
ActionAgainstClinician Burnout:ASystemsApproachto Professional
Well-Being, 25521 (National Academies Press, 2019).
13. Abd-Alrazaq, A. A., Rababeh, A., Alajlani, M., Bewick, B. M. & Househ,
M. Effectiveness and safety of using chatbots to improve mental
health: systematic review and meta-analysis. J. Med. Internet Res. 22,
e16021 (2020).
14. Jabir, A. I. et al. Evaluating conversational agents for mental health:
scoping review of outcomes and outcome measurement instruments.
J. Med. Internet Res. 25, e44548 (2023).
15. Lim, S. M., Shiau, C. W. C., Cheng, L. J. & Lau, Y. Chatbot-delivered
psychotherapy for adults with depressive and anxiety symptoms: a
systematic review and meta-regression. Behav. Ther. 53, 334–347
(2022).
16. Zhong, W., Luo, J. & Zhang, H. The therapeutic effectiveness of
artiﬁcial intelligence-based chatbots in alleviation of depressive and
anxiety symptoms in short-course treatments: a systematic review
and meta-analysis. J. Affect Disord. 356, 459–469 (2024).
17. Singareddy, S. et al. Artiﬁcial intelligence and its role in the
management of chronic medical conditions: a systematic review.
Cureus 15, e46066 (2023).
18. Pan, M. et al. Application of artiﬁcial intelligence in the health
management of chronic disease: bibliometric analysis. Front Med
Lausanne 11, 1506641 (2024).
19. Meier, T. A. et al. The role and applications of artiﬁcial intelligence in
the treatment of chronic pain. Curr. Pain. Headache Rep. 28, 769–784
(2024).
20. Oh, Y. J., Zhang, J., Fang, M. L. & Fukuoka, Y. A systematic review
of artiﬁcial intelligence chatbots for promoting physical activity,
healthy diet, and weight loss. Int J. Behav. Nutr. Phys. Act. 18, 160
(2021).
21. Visvanathan, K. et al. The ENGAGE study: evaluation of a
conversational virtual agent that provides tailored pre-test genetic
education to cancer patients. J. Cancer Surviv. 19, 623–632 (2025).
22. Thorat, V., Rao, P., Joshi, N., Talreja, P. & Shetty, A. R. Role of artiﬁcial
intelligence (AI) in patient education and communication in dentistry.
Cureus 16, e59799 (2024).
23. Dailah, H. G., Koriri, M., Sabei, A., Kriry, T. & Zakri, M. Artiﬁcial
intelligence in nursing: technological beneﬁts to nurse’s mental health
and patient care quality. Healthc. Basel 12, 2555 (2024).
24. Maleki Varnosfaderani, S. & Forouzanfar, M. The role of AI in hospitals
and clinics: transforming healthcare in the 21st century. Bioeng. Basel
11, 337 (2024).
25. Bian, Y., Xiang, Y., Tong, B., Feng, B. & Weng, X. Artiﬁcial intelligence-assisted system in postoperative follow-up of orthopedic patients:
exploratory quantitative and qualitative study. J. Med. Internet Res.
22, e16896 (2020).
26. Wang, S. et al. Telephone follow-up based on artiﬁcial intelligence
technology among hypertension patients: reliability study. J. Clin.
Hypertens. Greenwich 26, 656–664 (2024).
27. Geoghegan, L. et al. Automated conversational agents for post-intervention follow-up: a systematic review. BJS Open 5, zrab070
(2021).
28. Bilal, H. Cardiac Catheterization: Avoid Bad Errors. https://int.
livhospital.com/cardiac-catheterization-avoid-bad-errors/ (2026).
29. Barreda, M. et al. Transforming healthcare with chatbots: uses and
applications—a scoping review. Digit. Health 11,
20552076251319174 (2025).
30. Feng, Y. et al. Effectiveness of AI-driven conversational agents in
improving mental health among young people: systematic review and
meta-analysis. J. Med. Internet Res. 27, e69639 (2025).
31. Parmar, P., Ryu, J., Pandya, S., Sedoc, J. & Agarwal, S. Health-focused conversational agents in person-centered care: a review of
apps. npj Digit. Med. 5, 21 (2022).
32. Abbasian, M. et al. Foundation metrics for evaluating effectiveness of
healthcare conversations powered by generative AI. npj Digit. Med. 7,
82 (2024).
33. Li, L. Z. et al. Nurse burnout and patient safety, satisfaction, and
quality of care: a systematic review and meta-analysis. JAMA Netw.
Open 7, e2443059 (2024).
34. Limb, M. World will lack 18 million health workers by 2030 without
adequate investment, warns UN. BMJ 354, i5169 (2016).
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
9

---

<!-- Page 10 -->

35. Nong, P. & Platt, J. Patients’ trust in health systems to use artiﬁcial
intelligence. JAMA Netw. Open 8, e2460628 (2025).
36. Sommer, D., Schmidbauer, L. & Wahl, F. Nurses’ perceptions,
experience and knowledge regarding artiﬁcial intelligence: results
from a cross-sectional online survey in Germany. BMC Nurs. 23, 205
(2024).
37. Scipion, C. E. A., Manchester, M. A., Federman, A., Wang, Y. & Arias,
J. J. Barriers to and facilitators of clinician acceptance and use of
artiﬁcial intelligence in healthcare settings: a scoping review. BMJ
Open 15, e092624 (2025).
38. Banerji, C. R. S. et al. Clinicians must participate in the development of
multimodal AI. eClinicalMedicine 84, 103252 (2025).
39. Crowe-Cumella, H., Nicholson, J., Aguilera, A., McCall, T. & Fortuna,
K. L. Editorial: digital health equity. Front. Digit. Health 5, 1184847
(2023).
40. Taylor, M. J. et al. Systematic review of the application of the plan-do-study-act method to improve quality in healthcare. BMJ Qual. Saf. 23,
290–298 (2014).
41. CSAT: Deﬁnition, C. & 2025 Benchmarks. https://www.retently.com/
blog/customer-satisfaction-score-csat/ (2026).
Author contributions
A.K. designed and supervised the study. A.V., D.P., and Y.V. drafted and
revised the manuscript. A.V. and D.P. performed the data analysis and
system implementation. B.O., G.P., and Y.B. developed the clinical
protocols and managed staff implementation. J.B., S.S., and N.G. designed
the study framework and interpreted the results. A.R. and B.D. oversaw
regulatory compliance and digital governance. All authors reviewed and
approved the ﬁnal manuscript.
Competing interests
The authors declare no competing interests.
Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41746-026-02959-x.
Correspondence and requests for materials should be addressed to
Annapoorna Kini.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral with regard to
jurisdictional claims in published maps and institutional afﬁliations.
Open Access This article is licensed under a Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License,
which permits any non-commercial use, sharing, distribution and
reproduction in any medium or format, as long as you give appropriate
credit to the original author(s) and the source, provide a link to the Creative
Commons licence, and indicate if you modiﬁed the licensed material. You
do not have permission under this licence to share adapted material
derived from this article or parts of it. The images or other third party
material in this article are included in the article’s Creative Commons
licence, unless indicated otherwise in a credit line to the material. If material
isnot includedin thearticle’s CreativeCommons licenceandyour intended
use is not permitted by statutory regulation or exceeds the permitted use,
you will need to obtain permission directly from the copyright holder. To
view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/.
© The Author(s) 2026
https://doi.org/10.1038/s41746-026-02959-x
Article
npj Digital Medicine | (2026) 9:817 
10

---
