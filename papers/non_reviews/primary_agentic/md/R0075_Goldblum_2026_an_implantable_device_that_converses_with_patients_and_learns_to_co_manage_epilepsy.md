---
title: "An Implantable Device that Converses with Patients and Learns to Co-Manage Epilepsy."
first_author: "Goldblum"
year: 2026
doi: "10.64898/2026.01.26.26344234"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0075_Goldblum_2026_an_implantable_device_that_converses_with_patients_and_learns_to_co_manage_epilepsy.pdf"
total_pages: 26
---

# An Implantable Device that Converses with Patients and Learns to Co-Manage Epilepsy.

**Authors/First Author:** Goldblum  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.64898/2026.01.26.26344234  
**Source PDF:** [R0075_Goldblum_2026_an_implantable_device_that_converses_with_patients_and_learns_to_co_manage_epilepsy.pdf](../pdf/R0075_Goldblum_2026_an_implantable_device_that_converses_with_patients_and_learns_to_co_manage_epilepsy.pdf)

---

<!-- Page 1 -->

An Implantable Device that Converses with Patients and Learns
to Co-Manage Epilepsy
Zack Goldblum1,2*B, Haoer Shi1,2*, Zhongchuan Xu1,2, William KS Ojemann1,2, Carlos A
Aguila1,2, Kevin Long3, Kevin Xie1,4,5, Kerry C Nix1,2, Katie Walsh1,2, Ellie Chang1,2,
Sarah Lavelle1, Brandon Bach1, Kathryn A Davis1,5, Nishant Sinha1,5,6, Lauren H
Hammer1,5, Erin C Conrad1,5, and Brian Litt1,2,5
1Center for Neuroengineering and Therapeutics, University of Pennsylvania
2Department of Bioengineering, School of Engineering and Applied Sciences, University of
Pennsylvania
3Penn Medicine, University of Pennsylvania
4Center for Healthcare Transformation and Innovation, University of Pennsylvania
5Department of Neurology, Perelman School of Medicine, University of Pennsylvania
6Department of Biostatistics, Epidemiology and Informatics, University of Pennsylvania
*These authors contributed equally to this work.
BTo whom correspondence should be addressed: zackgold@seas.upenn.edu
Janurary 2026
Abstract
One-third of the world’s 70 million people with epilepsy have seizures that are not controlled by
medication; and implantable devices are an exciting option for treatment. These devices improve seizure
control and can detect impending attacks, missed medication, and impaired cognition. Unfortunately,
they have no way to share this information with their hosts in real-time – a limitation common to
most medical devices. This is a missed opportunity for implants and wearables to learn from patients,
focus on what matters most to them, and teach them how their behavior affects their health. Here, we
present a device platform that converses with patients and learns to co-manage epilepsy. The inpatient
prototype links scalp and intracranial EEG (electroencephalograms) to secure large language models
that communicate freely and bidirectionally with their hosts through a smartphone app. An AI agent
ingests biomarkers of awareness, sleep, medication level, cognition, and seizure risk extracted from brain
activity. It converses with patients to inform them of clinical events and physiological trends, records
their symptoms, responses, and behaviors, and automatically retrains itself to improve performance. Both
patients and the AI agent can initiate conversations to teach each other and personalize interactions. We
demonstrate this platform in 13 patients undergoing inpatient video-EEG monitoring for epilepsy and
validate its performance. Algorithms for detecting seizures optimized their precision over several days
without expert intervention – in contrast to the months of iterative, in-person physician programming
currently required. Patients responded positively to messages regarding sleep, cognition, and seizure risk
while rating the system as highly usable. The platform includes several safeguards, including a system
for further algorithm fine-tuning using efficient expert review, and features that ensure data security and
regulate communication content. Further work will link other biosensors to measure behavior, improve
performance, and optimize therapeutic stimulation. We propose this system as a scalable platform for
medical devices that can rapidly adapt to patient and provider needs; one that is broadly adaptable to
improving care for many medical conditions.
1
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint 
NOTE: This preprint reports new research that has not been certified by peer review and should not be used to guide clinical practice.

---

<!-- Page 2 -->

Introduction
A 30 year-old veteran walks into a bar. None of the patrons are aware of the anti-seizure device
implanted in his brain, nor the traumatic brain injury that requires it. It’s a hot day, and he quickly
downs a cold beer. Within minutes his phone vibrates with a text from his implantable. “What are
you doing Dave? Your probability of seizure within the next 6 hours increased to 64%.” “Just had
a beer” Dave replies. The device pauses briefly, then resumes, “I’ll remember that. I’d suggest not
having another one. I’ll stimulate for now and text if things worsen. Above 80% probability you might
consider taking 0.5 mg of Ativan and calling an Uber.”
More than one-third of the world’s 70 million people with epilepsy continue to have seizures despite aggressive
treatment with medications. The cost of this individual and societal burden is enormous, as measured by
economic impact, longevity, and impaired quality of life [1].
Some medication-resistant patients will be
candidates for functional surgery – removing or laser-ablating seizure-generating brain regions – but only
half will become seizure-free two years after surgery [2]. Implantable devices are an exciting, less invasive
alternative to these procedures. They regularly improve seizure control without surgery’s most severe side
effects, such as cognitive impairment or mood disorders. However, seizure-freedom is rare with devices.
Even for the two-thirds of patients with medication-responsive epilepsy, living “seizure-free” but reliant on
medication presents its own challenges. These individuals are at risk for seizure relapses triggered by common
life events: forgetting or running out of medications, sleep deprivation, pregnancy, or taking commonly
prescribed medications that increase seizure risk. There is a need for technologies that help people live with
epilepsy, such as the fictional partnership between Dave and his device, because clinical treatment often fails
to provide complete seizure freedom.
Epilepsy devices
There are currently only three devices approved by the FDA to treat epilepsy. These devices are either
open-loop, meaning they stimulate their targets in on/off cycles agnostic to neural activity, or closed-loop
– delivering stimulation in response to pre-programmed detection criteria while monitoring brain or other
activity. These devices reduce seizures gradually over years, plateauing at a median seizure reduction of
75% nine years after deployment in the most positive studies [3], though approximately 30% of patients
have minimal or no improvement. While some devices can store and transmit small amounts of data asyn-chronously, none can share it in real-time. This is a missed opportunity to share useful information with
patients which the device “knows” but has no way to convey. This information could include changes in
seizure risk, the presence of known seizure precipitants, or recognizing specific patient behaviors that may
be either beneficial (e.g., getting more sleep) or detrimental (e.g., consuming alcohol or some medications)
to controlling seizures. Similarly, current devices deprive patients of the opportunity to configure them to
their needs and lifestyle, annotate collected data, and efficiently re-train algorithms with minimal physician
interaction.
New minimally-invasive EEG devices are poised to dramatically change seizure management with their
ability to continuously collect data from patients during normal daily life. These devices vary from small,
battery-powered single-channel recording motes affixed to the scalp with an adhesive, to subgaleal wires
and miniaturized electronics placed under the scalp, to wearable devices [4]. Some devices can transmit
continuous EEG to smartphones and subsequently to the cloud, where the data is processed and viewable
by clinicians. Wearable devices monitor movement, heart rate, and other peripheral parameters to alert
families to convulsive seizures. Unfortunately, none of these devices have bi-directional interfaces for patients
to communicate and interact with them in real-time.
Based upon our experience and discussions with clinicians, caregivers, and patients, we propose that an
optimal interactive epilepsy device should have the following features: (1) the ability to detect, process, and
present information transduced from sensors, in this case scalp or intracranial EEG (iEEG), and present it
to patients in an intelligible fashion, (2) the ability to respond to patient queries with actionable answers
and convey information in text, figures, and modalities that adjust to the patient’s level of function, (3) an
intuitive, conversational chat interface with minimal latency that can deliver patient surveys and facilitate
two-way, natural conversation, either through voice or text, (4) the ability to use patient responses to annotate
2
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 3 -->

data and re-train algorithms that dynamically adapt to patient needs (e.g., training a seizure detector), (5)
governance functions that monitor the appropriateness and truthfulness of output to patients and guarantee
safety and information security, and finally, (6) it was strongly felt that experts – physicians and other
providers – must have the ability to efficiently view and annotate data, both for patient care and to improve
device performance. Expert annotations, in addition to patient annotations, are necessary to compensate
for when patients are amnestic to seizures or in cases where their annotations may be less reliable. The
platform also needs to adapt to different patient needs, conditions, and care environments, such as the
hospital, outpatient clinic, and home. Computation, data transmission, and storage must be cost-efficient
and scalable. Optimizing resource utilization and scalability were not the focus of this proof-of-principle
study, but are considered in the Discussion below.
In the following sections, we describe a platform that performs these functions, and report our results
from testing it prospectively on 13 patients admitted to the Hospital of the University of Pennsylvania
epilepsy monitoring unit (EMU) for continuous video and scalp or iEEG monitoring.
Results
Patient recruitment
We conducted a prospective, single-center observational study to develop and evaluate a real-time patient-data interface in a Level 4 EMU at the Hospital of the University of Pennsylvania.
The protocol was
approved by the University of Pennsylvania Institutional Review Board (IRB protocol: 849276) and written
informed consent was obtained from all patients prior to any study procedures. Patients were enrolled during
their clinical admission to the EMU and the study period coincided with the duration of continuous video-EEG monitoring. The implementation and use of AI in this study was approved by a new committee at
Penn Medicine called the “AI Governance Committee,” initially formed for this project, but now in place
permanently at the institution. This project aligned with the health system recognizing the need for a formal,
expert entity to advise the IRB regarding the interaction between patients and AI within research studies and
routine inpatient and outpatient care. This entity has broad representation from the informatics, information
security, computer science, and clinical communities, in addition to being supervised by the University’s IRB
and Penn Medicine’s health system and School of Medicine administrations.
We recruited 13 adult EMU inpatients undergoing continuous EEG monitoring to characterize seizures
for clinical management or presurgical evaluation (scalp EEG n=11; iEEG n=2; see Table 1 for cohort
demographics, and Fig. S1 for patient flow diagram). Inclusion criteria were age ≥18 years, intact capacity
to provide informed consent and interact with an app on a smartphone, and English proficiency adequate
for study procedures. Exclusion criteria were self-reported pregnancy or nursing, cognitive impairment or
language barriers precluding meaningful engagement, and refusal or withdrawal of consent. Patients received
$25 per day of participation. Enrollment and study procedures were integrated into routine clinical care
without altering standard-of-care monitoring or treatment.
On the day following clinical admission, a research coordinator obtained consent and initiated enroll-ment. The coordinator demonstrated the app’s capabilities, including seizure and spike alerts, morning sleep
reports, and scheduled survey questionnaires. Throughout their hospitalization, patients were encouraged to
ask questions through the chat interface and respond to surveys and messages through the app. Per protocol,
an investigator reviewed message histories at least daily to ensure safety and appropriate behavior. Patient
app accounts were deactivated on the day of discharge after completion of the exit survey. Compensation
was processed after study completion, and clinical data was aggregated for research use under the approved
protocol.
3
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 4 -->

Table 1: Patient demographics.
n=13
Age, mean (SD)
43.23 (15.34)
Sex, n (%)
Female
7 (53.85)
Male
6 (46.15)
EEG type, n (%)
iEEG
2 (15.38)
Scalp
11 (84.62)
Epilepsy Laterality, n (%)
Bilateral
1 (7.69)
Left
7 (53.85)
Right
4 (30.77)
Uncertain
1 (7.69)
Epilepsy Localization, n (%)
Frontal
2 (15.38)
Temporal
10 (76.92)
Uncertain
1 (7.69)
Length of stay (days), median [Q1, Q3]
4.85 [3.845, 5.89]
Number of seizures, median [Q1, Q3]
3.00 [1.00, 5.00]
Length of enrollment (days), median [Q1, Q3]
3.76 [2.66, 4.97]
Number of seizures post-enrollment, median [Q1, Q3]
2.00 [1.00, 3.00]
Device platform
The study employed a novel platform that comprises three systems: (1) software that extracted real-time
EEG and metadata from the hospital network, (2) a HIPAA-compliant cloud analytics environment that
analyzed this data stream, and (3) an app installed on the patient’s smartphone that used an integrated
conversational agent to facilitate bidirectional communication. The agent spontaneously messaged patients
to deliver clinical information, alerts, and surveys, while patients used the app to query their physiological
data, understand trends, and provide behavioral annotations regarding their symptoms to inform seizure-detection algorithms. The platform is described in detail in Fig. 1, below.
The patient was sent surveys three times per day – morning, afternoon and evening – consisting of 10–15
questions asking about mood, anxiety, sleep, energy level, and overall well-being (complete survey content
is detailed in the Supplemental Materials). The real-time EEG recorded from patients in the EMU were
streamed from the hospital network into the cloud infrastructure where feature extraction and inference
were performed using pretrained models, including SPaRCNet [5], EEGWaveNet [6], SpikeNet [7], a custom
algorithm for spike detection in scalp and intracranial EEG [8], and YASA (Yet Another Spindle Algorithm)
[9]. Features extracted from the EEG and medical record were seizure detections, times and locations of
interictal epileptiform discharges (spikes), sleep staging, phase synchrony (a biomarker for anti-seizure med-ication load [10]), and anti-seizure medication dosing. The rationale behind these measures is that they
demonstrate the platform’s ability to extract information that can correspond to seizures, clinical events,
sleep architecture, and warn of changes in medication level that can identify increased risk of symptomatic
seizures or convulsions. For instance, post hoc analyses using a linear mixed-effects model revealed a sig-nificant inverse relationship between phase synchrony and medication load (correlation coefficient -0.705,
p<0.001), indicating that synchrony increases as medication load decreases (Fig. S2). To enable patient
interaction with these data, the system utilized two distinct AI agent modes: ‘general chat’ for conversational
flow and subjective logging, and a ‘data agent’ that could synthesize and retrieve the aforementioned neu-rophysiological features from the study database. Patients were able to ask questions about these data, and
request answers as text or figures. HIPAA-secure instances of GPT-4o-mini (OpenAI, San Francisco, CA)
were used in the AI agent system for communication between the patient and their device. Fig. 2, below,
depicts the platform architecture, including the AI agent system implementation. These are explained in
4
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 5 -->

greater detail in the Methods section.
Figure 1: Platform overview: a. Patient-AI interface in the epilepsy monitoring unit. Left: Patients undergoing continuous
scalp or intracranial video-electroencephalography (EEG) monitoring connect to the system via a smartphone application. EEG
data streams from the epilepsy monitoring unit to a secure cloud environment for real-time processing. Right: Representative
screens show bidirectional interaction modes, including system-initiated alerts (seizure alarms, surveys) and patient annotations.
The interface delivers neurophysiological visualizations, such as seizure heatmaps and sleep hypnograms, directly within the
chat stream. b. Cloud processing and AI agent system. Left: Real-time neurophysiological biomarkers extracted from EEG,
including seizure probability, sleep staging, spike rates, and brain synchrony, are compiled in a structured database. Right: The
large language model (LLM)-based agent system manages patient interactions and queries this database to synthesize responses.
5
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 6 -->

Figure 2: Platform technical architecture and AI agent framework. a. Cloud infrastructure and real-time data streaming.
The platform integrates on-premises clinical data acquisition with HIPAA-compliant cloud services. Continuous EEG signals
are acquired via clinical workstations and relayed through a cloud-hosted virtual machine to Azure Event Hubs for ingestion.
Simultaneously, clinical metadata, including medication dosing and logs, are retrieved via the Sickbay platform.
Data is
processed within a Databricks environment using Delta Live Table pipelines for preprocessing, feature extraction, and real-time
clinical event detection. Automated analyses are performed by dedicated serving endpoints that host deep learning models
and other algorithms. A HIPAA-secure version of GPT-4o-mini is utilized in the AI agent system. b. Directed state machine
architecture of the AI agent system. All incoming patient messages and outgoing AI responses pass through moderation nodes
that evaluate safety and clinical compliance. A message router classifies inputs as either ’general chat’ for regular conversation
or ’data query’ for clinical information retrieval.
Data queries are subsequently evaluated for scope and ambiguity.
Valid
queries are handled by a data agent employing a ReAct (reasoning and action) loop. This agent autonomously invokes SQL
tools to inspect database schemas and execute secure queries against the Unity Catalog, where patient data is stored. The
agent maintains a persistent state, including conversation history and multimodal context (text and images) for context-aware
interactions.
6
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 7 -->

Figure 3: Patient engagement and technical performance of the AI agent system. a. Distribution of total messages (n=1,307)
exchanged between patients (n=13) and the system, stratified by initiator (system vs. patient) and interaction category. b.
Grouped bar plots illustrating the percentage of patient responses received across progressive time intervals for four categories:
general chat, surveys, seizure events, and spike events. The total height of each bar represents the cumulative response rate up
to that timeframe; the lighter, dashed regions denote the marginal increase in the response rate added at each time interval. c.
Survey response rates and EEG event validation. Left: Bar plots showing patient response rates for morning, afternoon, and
evening surveys (n=48 each). Right: Stacked bar plots for real-time seizure (n=58) and interictal spike alerts (n=33), showing
both the response rate and patient-provided annotations (‘yes’/true positive, ‘uncertain’, or ‘no’/false positive). d. Response
latency comparison between the general chat and data agent nodes. Box plots show median and interquartile range (IQR);
whiskers extend to 1.5×IQR. The data agent exhibited significantly higher latency due to its reasoning-action framework and
increased computational overhead (p=9.89×10-21, two-sided Mann-Whitney U test). e. AI agent performance. Left: Message
router accuracy in directing queries (n=78) to either the general chat or the data agent node based on patient intent. Right:
Data agent accuracy in executing retrieval and analysis tasks (n=38) on patient data. f. System Usability Scale scores reported
by patients (n=5). The distribution places the system in the "excellent" usability range (mean score 83/100).
*200 automated (non-AI-generated) general chat messages were excluded from the latency analysis.
†7 patient general chat messages erroneously routed to the data agent were excluded from the data agent accuracy analysis.
Patient engagement
We analyzed the 1,307 messages exchanged between the 13 patients and the system over the study period
(Fig. 3a) to evaluate its ability to engage patients and facilitate real-time co-management of epilepsy. Patient
participation, because of limited time in the EMU, was 4.83; IQR 3.84–5.81 days on average (Table 1).
The system initiated 68.9% (n=900) of interactions, primarily consisting of general chat messages (43.1%),
scheduled surveys (13.7%), and clinical event notifications (10.3%). Patients initiated the remaining 31.1%
(n=407) of interactions.
Patient engagement was predominantly conversational, with 88.5% (n=360) of
patient-initiated messages categorized as general chat, indicating that patients were comfortable using the
platform for regular conversation and subjective logging. Patients also utilized it for clinical data retrieval,
directing 11.5% of their queries toward insights about seizure events (5.9%), sleep metrics (3.7%), and
interictal spike rates (1.9%).
To characterize the temporal dynamics of patient engagement, we computed the cumulative response
times across interaction types (Fig. 3b). Patients exhibited distinct response patterns depending on the
urgency of the interaction. Seizure queries elicited the most rapid engagement, with 44.8% of responses
7
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 8 -->

occurring within 10 minutes and response rates reaching 60.3% within the first 30 minutes. Conversely,
notifications for spike events elicited the lowest engagement, plateauing at 27.3% within the first hour. This
likely reflects the lower patient prioritization of biomarkers that are often asymptomatic and imperceptible.
Survey response rates reached 55.0% before their 3-hour expiration time. General chat interactions continued
to accumulate steadily over the full 12–24 hour window, suggesting that patients treated these interactions
as an asynchronous task compatible with the routine activities of the inpatient environment.
Patient-AI interactions enabled patient-in-the-loop validation of automated EEG detections. Patients
demonstrated high engagement with high-priority alerts; the response rate to real-time seizure detections
(n=58) was 70.6% (Fig.
3c).
Patients confirmed 15.5% (n=9) of these alerts as true seizures, rejected
37.9% (n=22) as false positives, and labelled 17.2% (n=10) as uncertain. All of the uncertain events were
marked as non-seizure by experts. This provided a source of discriminatory labels for algorithm fine-tuning
that is absent in passive monitoring. Patients were also asked about symptoms related to spike events,
such as cognitive difficulties, which have been described in prior studies [11].
Patient engagement with
sub-clinical interictal spike notifications (n=33) was markedly lower, with a 27.3% response rate and zero
patient-confirmed events. This is not surprising, as patients are rarely aware of interictal discharges, though
they can have negative effects on cognition. Adherence to surveys varied by time of day, with the highest
response rates observed for morning surveys (62.5%, n=30), likely driven by the subsequent delivery of the
daily sleep report, compared to afternoon (43.8%, n=21) and evening (54.2%, n=26) surveys.
The system’s technical performance was evaluated for its two primary modes of interaction: ‘general chat’
and ‘data agent’ (Fig. 3d). We observed a statistically significant difference in response latency between
these modes (Mann-Whitney U=1086.0, p=9.89×10-21; Fig. 3d). General chat operated with near real-time
fluidity (median latency: 1.95 s; IQR 1.57–4.11 s), whereas the data agent, which required dynamic SQL
generation and database querying, exhibited higher latency (median: 8.69 s; IQR 6.67–11.79 s). Despite the
increased complexity of data retrieval tasks, the AI agent system maintained high reliability. The message
router correctly classified and directed patient intents to the general chat or data agent with 89.7% accuracy
(n=70/78), and the data agent successfully executed retrieval tasks with 92.1% accuracy (n=35/38; Fig.
3e). The AI agent system effectively moderated patient-AI interactions within the clinical environment.
The system flagged and blocked 1.47% (6/407) of patient messages for inappropriate or unsafe content and
prevented them from reaching the LLM. Although, upon post hoc human review, the messages were only
flagged due to lack of context handling in an early iteration of the moderation system, or due to an auto-correct error in one case. None of the patient messages were intentionally harmful. The AI output moderation
layer flagged 0.0% (0/908) of LLM-generated messages, indicating that the system did not generate any unsafe
or inappropriate messages during the study period. These results were also corroborated by human review.
Patient feedback regarding the system’s usability was very positive. The System Usability Scale (SUS)
[12] scores indicated a high degree of satisfaction, with a mean score of 83/100 (n=5; Fig. 3f). Individual
scores ranged from 72.5 to a maximum of 100, placing the system’s usability in the "excellent" range of the
SUS spectrum and demonstrating that the chat-based interface was accessible and intuitive for patients in
an acute hospital setting.
Seizure detection
Accurate seizure detection is an essential feature for seizure monitoring devices. Nevertheless, current algo-rithms, while demonstrating promise in specific applications, do not generalize well [13]. We evaluated our
platform’s capacity to improve seizure detection using patient-specific fine-tuning. First, to set a baseline,
we evaluated previously published models – SPaRCNet for scalp EEG and EEGWaveNet for iEEG – against
technician- and clinician-annotated seizure events. The non-fine-tuned models had a median event-level sen-sitivity of 0.50 (IQR 0.41–0.83; n=11) and a false alarm rate of 1.16 (IQR 0.42–2.22; n=13) per hour (Fig.
S3). We then employed rolling fine-tuning for seizure detection on prospectively collected data using patient
feedback as weak labels (Fig. 4). We performed offline validation using patient-initiated push-button alarms
as annotations, treating the window from one minute before to two minutes after each alarm as seizure, and
all other intervals as non-seizure (Fig. 5a). The push button events showed a median sensitivity of 0.94
(IQR 0.59–1.00; n=12), a median precision of 0.50 (IQR 0.33–0.77; n=12), and a median F1 score of 0.57
(IQR 0.46—0.79; n=11). Models were updated sequentially every three hours if pre-defined criteria were
met (see Methods; Fig. 5a). Each iteration was prospectively evaluated on the remaining unseen data, with
8
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 9 -->

performance shifts measured against the baseline. We then calculated the median intra-patient improvement
across all fine-tuned iterations. Across patients (n=10), the median reduction in false-alarm rate per hour
was 93.3% (IQR 77.6–99.7%; median difference -0.330; Wilcoxon signed-rank test, W=0.0, p<0.001; Fig. 5b).
With immediate deployment of the fine-tuned model, the false-alarm rate across the EMU stay decreased by
82.4% (IQR 51.4–90.0%; Wilcoxon signed-rank test, W=0.0, p=0.002) and the F1 score increased by 250.0%
(IQR 87.9–605.4%; Wilcoxon signed-rank test, W=0.0, p=0.016), while sensitivity remained comparable to
baseline.
We also implemented a clinician-in-the-loop framework in which the system automatically flags uncer-tain predictions and requests clinician annotations, providing an additional layer of verification to prevent
degradation of model performance during real-time fine-tuning. In offline validation, clinician-in-the-loop
fine-tuning with EEG technicians, another avenue for validation of markings, provided annotations increases
F1 score by 271.5% (IQR 111.4–344.7%; Wilcoxon signed-rank test, W=0.0, p=0.031) and a 86.6% reduction
(IQR 90.9–67.9%; Wilcoxon signed-rank test, W=0.0, p=0.031) in false alarms rate on the testing data (Fig.
5d). We have previously published an efficient method for machine-assisted expert review of large amounts
of data that minimizes expert effort, which will naturally decline over time after initial device training [14].
Figure 4: Workflow for patient-specific fine-tuning of seizure detection models. Pretrained seizure detection models produced
seizure probability time series from preprocessed EEG windows; patient-specific thresholds were then applied to generate binary
predictions and identify discrete seizure events. Upon detection of a seizure event, a push notification was sent to the patient
for confirmation, allowing responses of ‘yes’, ‘no’, or ‘uncertain’. These responses were converted into labels for fine-tuning:
Seizure annotations were labeled as 1, Uncertain annotations as NaN, and all other labels as 0. Models were fine-tuned every 3
hours, with only the last few layers trainable while all other layers remained frozen to prevent catastrophic forgetting – abruptly
forgetting previously learned information after being trained on new data. To further enhance performance, a clinician-in-the-loop approach was implemented every 24 hours. Ten 90-second EEG segments with the least confident predictions were
selected and reviewed by clinicians for fine-tuning. The clinician-in-the-loop system serves multiple purposes: (1) to validate
the reliability of patient markings and detections, particularly for events when the patient was not able to answer, (2) to refine
system performance above that possible from patient markings alone, when possible, and (3) to assess the need for expert
algorithm supervision for specific patients. This last function will be important to scaling the platform for use in the outpatient
setting, as once the system is trained and validated it may need only rare expert review, greatly reducing resource requirements.
9
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 10 -->

Figure 5: Patient- and clinician-in-the-loop fine-tuning improves seizure detection in offline validation. a. Seizure detection
performance before and after deployment of patient-in-the-loop (top) and clinician-in-the-loop (bottom) for a representative
patient. Fine-tuning was triggered at predefined intervals (black arrows). Seizure events, baseline alarms, and alarms after
fine-tuning are shown over the hospital stay. False-alarm rates are plotted over time for the baseline and fine-tuned models. b.
Median change from baseline in area under the receiver operating characteristic curve (AUROC), area under the precision-recall
curve (AUPRC), sensitivity, F1 score, and false alarm rate after patient-in-the-loop fine-tuning. Performance was evaluated on
future data from the same patient that were withheld from fine-tuning. Each dot represents one patient. The box represents
the interquartile range (IQR) with a central line indicating the median across patients; whiskers extend to 1.5×IQR. c. Paired
baseline versus fine-tuned performance across the EMU stay. Blue and red dots indicate baseline and fine-tuned performance,
respectively, for each patient. d. Seizure detection performance changes in human-in-the-loop fine-tuning. Gray lines indicate
individual patients. The black line shows median change across patients.
10
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 11 -->

Discussion
In this study, we demonstrate a novel approach to medical devices: a system that interprets physiological
activity and behavior in real-time and allows two-way, spontaneous communication between patients and
their devices to co-manage disease. Utilizing inpatient EEG monitoring equipment, together with compute,
storage, and LLMs in HIPAA-secure cloud environments, patients communicated with their devices through
a smartphone application. They were able to initiate conversations, receive alerts, ask questions to query
their data, and adjust its behavior, including conversation content. Despite the limited setting and short
duration of participation, patients found this platform to be useful in better understanding and managing
their condition, with five of the 13 spontaneously requesting access to it as outpatients. The system learned
and re-trained itself to markedly improve seizure detection performance using imperfect patient annotations
alone, without the need for clinician intervention – though time-efficient expert annotation further improved
performance. System latencies were deemed acceptable by this small patient cohort: response rates were
approximately two seconds for simple conversational interactions and nine seconds for complex queries that
synthesized graphs and data in addition to text.
The clinical and scientific impact of this work is multifold.
1. A new approach to disease management.
Some of the most debilitating aspects of episodic
conditions like epilepsy are the unpredictability of events and managing risk, even when patients are
doing well.
Current EEG devices can detect biomarkers of increased seizure risk, which are often
precipitated by patient behavior, such as missed seizure medication, severe stress, sleep deprivation,
a new prescription (e.g., antibiotics or antidepressants), or drug or alcohol ingestion. If patients are
alerted to these neurophysiologic changes in time, it is often possible to take action to reduce their acute
seizure risk by taking additional or a rescue medication [15]. A pilot study, performed in Australia,
implemented a seizure warning system that reduced seizures, lowered medication burden, and improved
quality of life in a group of 15 patients where iEEG was monitored with a brain implantable coupled to
belt-worn warning device [16, 17]. In this study, patients received feedback that was not immediate, but
“smoothed” into 30–60 minute time windows, in the form of an illuminating light: red (warning), blue
(safe), or white (uncertain). There was no capacity to give patients immediate feedback or tie changes
in physiology to behavior. Our study builds upon this foundation, with the capacity for more explicit
and immediate feedback in both directions. In the Australian study, algorithms had to be manually
retrained at intervals typically months apart. In contrast, our system automates model fine-tuning
every three hours, as new information becomes available. While it is true that many well-controlled
patients may not want to be bothered by the presence of a continuous monitoring device reminding them
of their epilepsy, our discussions with patients indicate that most individuals with epilepsy experience
time periods when this information could be invaluable, such as when trying to become pregnant
(medication levels may drop precipitously), during a systemic illness, or when changing, increasing, or
tapering medications. The ability to rapidly adapt systems like ours could make these systems easy to
use and available on demand. For example, this might be done by setting alert thresholds for events
patients deem vital to know, turning them on or off as needed just by speaking to them, or by removing
a wearable sensor or external transmission device when its function is not desired.
2. An expanding platform. The innovations we present are not limited to epilepsy, and are easily
implemented broadly where patient communication can enhance the efficacy of medical devices. For
example, we are currently readying a trial of our platform for programming deep brain stimulation
(DBS) devices in patients with Parkinson’s disease. Rather than iteratively visiting a doctor’s office
every month after implant for expert programming, we propose that an efficient algorithm for searching
the stimulation parameter space coupled to two-way patient communication could be a more efficient
and less costly method for optimizing tremor and stiffness in an ecologically valid environment. We
imagine a simple interaction, where the device asks the patient if they feel their gait is adequately
treated, and then the patient goes for a walk while parameters are systematically adjusted. Coupling
these algorithms to external sensors that transduce movement will add to device precision, particularly
if motor symptoms limit interaction with a hand-held device.
Such a system could substantially
expand access to DBS therapy, which is currently limited in part by access to movement disorders
11
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 12 -->

specialists that program these devices [18]. Other applications are feasible, such as cardiac devices
that alert patients to behaviors which adversely affect heart rhythm or ischemia, and insulin pumps
that educate patients about how particular foods or medications affect their serum glucose, and allow
them to query their device about metabolic status when they don’t feel well. An exciting frontier
in this space is devices to treat neuropsychiatric disorders, such as depression, obsessive-compulsive
disorder, cognitive dysfunction, Tourette’s syndrome, addiction, and others. With these conditions,
external sensors may not be well-suited to detecting a patient’s inner symptoms or signs, but nuances
in communication with an AI agent, in addition to patients expressing their feelings and symptoms,
could radically improve the effectiveness and personalization of these devices.
3. Variable connectivity. This study could extend to the outpatient setting with a design that dis-tributes processing tasks between a smartphone and the cloud. In this model, basic functions like
seizure detection and warnings would be run locally by low-overhead agents that leverage dedicated
neural processing units in modern smartphones. This allows for the use of quantized language and deep
learning models to ensure continuity of care regardless of internet connectivity [19, 20]. Computation-ally intensive tasks, such as model re-tuning, could then be prioritized for the cloud when connection is
available. This hybrid architecture is particularly practical for low-channel-count hardware, such as re-cently FDA-approved subgaleal EEG systems, where reduced data dimensionality simplifies on-device
inference. Crucially, as we have shown that algorithm improvement is possible using patient-derived
annotations, we anticipate that these systems will be able to individualize and improve performance
even when disconnected from the web or expert intervention.
Limitations of our results
Our results report on a small group of 13 patients admitted to the EMU for evaluation. We chose this group
because of the proximity to secure computing resources, high-quality neurophysiology data, and continuous
supervision of patients with video and multiple sensors to ensure that LLM-based agents could do no harm
to patients.
We used both scalp and intracranial EEG patients to demonstrate generalized use of our
platform, and that it could operate equally well on both signal modalities. While we recorded continuous
video, electrocardiogram, and data from other sensors used in routine epilepsy monitoring, these data were
not utilized in these first proof-of-principle experiments. Patient surveys and communications were carefully
monitored for inappropriate content, and after analysis, none was found (see Results above). Several patients
declined to participate in our study due to a lack of desire to participate in research, or because they had
agreed to other research investigations they wished to prioritize while admitted to the EMU. This may have
introduced some selection bias for individuals more interested in AI and technology, improving our patient
satisfaction scores. Response rates, while considered good for survey studies, were still below 100%, which
could also have affected our results. It is anticipated that when these systems are deployed in the outpatient
setting, the frequency of patient-device communication will fluctuate over time, as patients personalize their
devices according to features they find most valuable. Unlike existing warning systems that rely on expert-adjusted thresholds, we anticipate that patients will be able to individualize their thresholds for warnings
and interactions to maximize benefit and minimize alarm fatigue.
Seizure detection and fine-tuning. Fine-tuning substantially reduced false alarm rates for seizure detection
and resulted in significant improvement in overall algorithm performance. Detection sensitivity remained
comparable to the baseline model and did not improve with patient-specific fine-tuning due to several factors:
Suboptimal seizure detector. The scalp EEG seizure detector, SPaRCNet, was chosen for its existing
literature base and reliable probability calibration; however, it does not reflect state-of-the-art performance
for detecting seizures [21, 22]. Adopting a better-performing baseline model would almost certainly improve
overall performance. For example, a highly sensitive model that minimizes missed seizures could be fine-tuned to reduce false alarms. Although SPaRCNet is among the best-calibrated deep learning models for
EEG seizure detection, we observed substantial inter-patient variability in seizure probability distributions.
For instance, predicted probabilities for some patients were consistently above 0.8, whereas others clustered
around 0.5 or exhibited circadian fluctuations, suggesting limited generalizability and indicating that a
fixed decision threshold may be insufficient to deploy clinically.
We found that automatically adjusting
decision thresholds improved both baseline and fine-tuned performance in these patients. We are currently
12
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 13 -->

investigating deploying more robust seizure detection models for our application, recognizing that there is
rapid innovation in this area, including recently published foundation models [23].
Fine tuning and class imbalance. The limited sensitivity of SPaRCNet may benefit from larger, more
balanced datasets and advanced fine-tuning approaches. The inherent scarcity of seizure events during brief
EMU stays – and the resulting class imbalance (too few seizures and too much non seizure data) – remains
a significant challenge for seizure detection models that is even more prominent in the outpatient setting.
In this study, we mitigated this issue through weighting sampling of seizures and false-positive epochs, early
stopping, and model distillation. However, more sophisticated imbalance-handling strategies, such as self-supervised learning, pseudo-labeling of high-confidence seizure-like segments, synthetic data augmentation, or
contrastive representation learning could further improve fine-tuning performance. Furthermore, parameter-efficient methods like low-rank adaptation may enable more stable patient-specific fine-tuning by constraining
changes to the pretrained weights. This is a rich area for investigation.
Patient annotations and weak labels. The platform is designed to leverage weak labels provided by pa-tients for model fine-tuning, which may be inaccurate due to postictal amnesia, missed or delayed responses,
or subclinical seizures that patients fail to perceive or that prevent them from responding. In offline vali-dation, we used patient-initiated push-button alarms as a proxy for each patient’s ability to report seizures.
Although patient feedback may be erroneous or incomplete, prior studies indicate that weak labels with pre-cision as low as 0.38 can still improve model performance [24, 25]. In our current cohort, patient annotations
had a relatively high sensitivity and a precision of 0.5, supporting their utility for fine-tuning. To mitigate
the impact of unreliable annotations, fine-tuning was skipped when AUROC against patient annotations fell
below 0.5. Notably, some push-button events may have been initiated by caregivers, suggesting that incorpo-rating caregivers into the annotation workflow may be a valuable future direction. As an additional feature
to improve annotations and model performance, our group implemented a clinician-in-the-loop strategy that
allows experts to efficiently review large amounts of preprocessed data to validate and improve upon weak
annotations from patients and family. Our group has previously validated this approach using data from
implanted, closed-loop devices, demonstrating that expert review of only a small fraction of EEG epochs is
sufficient for accurate clinical classification of thousands of events [14].
Next steps and future vision
The true impact of the paradigm we present lies in applying this technology in the outpatient setting to
improve everyday life. Proof of real value will come from specific applications and demonstrating clear benefit
to patients, caregivers, providers, and insurers in the form of total value care. While teaching patients to
identify behaviors or interventions that increase the risk of seizures or adverse clinical events will improve
their health, the burden of proof for these outcomes is significant. Similarly, empowering patients to better
control their devices and training algorithms with a reduced need for expert interaction will require concrete
evidence of benefit to drive widespread adoption. Ideally, future studies will demonstrate reduced seizure
frequency or severity, fewer emergency room visits, decreased resource utilization, and improved patient
satisfaction. The same potential holds for other domains, such as brain network disorders, heart disease,
and diabetes. It may be that informatics approaches – comparing patients equipped with these "intelligent"
devices to historical control data gleaned from electronic health records using natural language processing –
will hasten this path. If not, controlled clinical trials will be required. The regulatory pathway to approving
such enhanced devices will likely be stepwise and gradual, eventually rising to reflect their overall value. Much
as autonomous vehicles have undergone a long history of incremental innovation, so may semi-autonomous
medical devices evolve, beginning with low-level advisory systems before flourishing into sophisticated clinical
partners for diagnosing, managing, and predicting disease.
Conclusion
In this study, we present a vision for medical devices that freely converse and interact with their hosts
to manage disease and improve quality of life. The components to accomplish this are already available,
though the algorithms need to be refined and the technology must be made affordable and scalable. With
the current pace of innovation in computing, deep learning, and neuroscience, it is only a matter of time
before these kinds of interactions become commonplace. The science fiction literature is full of examples of
13
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 14 -->

the tremendous potential of joining humans and intelligent devices, but it is also replete with cautionary
tales. In the course of our experiments, it was not lost upon us that our early implementation of AI agents
in this experiment closely resembled Isaac Asimov’s 3 laws of robotics: (1) that the device can never harm a
human through action or inaction, (2) that it must always obey its host except for when it conflicts with the
first law, and (3) the device must protect its own existence, as long as this does not conflict with laws 1 and
2. We mention this to acknowledge that others have given careful thought to the challenges and potential
consequences of uniting humans with machine intelligence in an intimate way. We believe that because of
the great promise of this path, it is important that we push forward rapidly, but acknowledge that progress
will take time and be iterative until the performance of these systems is worthy of our trust. It is vital to
move forward deliberately and carefully, anticipating conflicts and ethical challenges while embracing the
enormous potential for improving the human condition.
Methods
Procedures
Expert epileptologists screened incoming EMU admissions to identify eligible patients. On the day following
admission, a research coordinator approached patients to obtain informed consent and initiate enrollment.
After consent was obtained, the coordinator activated the Natus (Natus, Middleton, WI) NeuroWorks soft-ware development kit (SDK) on the patient’s Natus acquisition workstation to allow real-time EEG data
streaming. Each patient was provisioned an account in the study application, which included a unique user-name and password, data-stream linkage identifier, medical record number for medication log integration,
and an EEG modality designation (scalp or intracranial) to configuration model parameters. The study
application was then installed as a progressive web app on the patient’s smartphone.
The patient was
authenticated into their account and push notifications were enabled. The coordinator demonstrated key
app features, including seizure and spike alerts, morning sleep reports, and scheduled survey questionnaires
to familiarize patients with the system and encourage engagement. Throughout the stay, the coordinator
periodically checked in with the patient to discuss their experience and gather any feedback. Fig. 1 provides
an overview of the study platform.
Platform implementation
Overview
The platform utilized three interconnected systems (Fig. 2a). First, an on-premises data acquisition and
relay layer exported real-time EEG and metadata from EMU recording stations. Second, a HIPAA-compliant
cloud analytics environment ingested, preprocessed, and analyzed streaming data and persisted features and
events in databases. Finally, the patient-facing app with an integrated conversational agent provided patients
with clinical event notifications, surveys, and the ability to ask questions about their own physiological data.
A PostgreSQL database backed the application state and messaging history, and a LangGraph-based AI agent
system orchestrated data queries against a Databricks Unity Catalog via a cloud-hosted, HIPAA-secure LLM.
Real-time EEG acquisition and streaming
Continuous scalp or intracranial EEG signals were acquired using clinical Natus systems. Real-time access
was provided by the Natus NeuroWorks SDK, which exposed ZeroMQ sockets for data, study information,
and event injection on the hospital network. A cloud-hosted virtual machine subscribed to the hospital-side
data publishers over ZeroMQ, retrieved sampling and channel metadata via the SDK, and batched raw
samples into 1-second windows. Batches were compressed (gzip), base64-encoded, annotated with channel
names, timestamps, and patient identifiers, and then forwarded to Azure Event Hubs using shared-access-signature authentication. Event Hubs fed a Databricks streaming pipeline that performed canonical EEG
preprocessing, feature computation, and model inference, with outputs written to Delta tables within a Unity
Catalog.
14
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 15 -->

Cloud data processing and feature extraction
Preprocessing. EEG signals were bandpass filtered between 0.5-100 Hz for scalp EEG and 0.5-200 Hz for
iEEG, and notch-filtered at 60 and 120 Hz to suppress powerline noise. Bad channels were identified using a
validated, custom artifact rejection algorithm (Supplementary Materials). Data were then rereferenced using
both common average (CAR) and bipolar montages as required by specific algorithms, with bad channels
excluded. Bipolar pairs rendered unavailable due to bad channels were retained but labeled as contaminated.
Finally, rereferenced signals were pre-whitened. Preprocessed data at each stage, including filtering, CAR
and bipolar rereferencing, prewhitening, and corresponding bad channel identifiers, were stored in a dedicated
Delta Live Tables on Databricks.
Seizure detection. For scalp recordings, we employed SPaRCNet [5], a seizure detection model trained
on over 6,000 EEG recordings from 2,711 patients, that is able to discriminate between six types of ictal-interictal injury continuum patterns.
We applied a 10-second window with 2-second overlap on bipolar
data as inputs. A segment was considered a seizure if the probability of the lateralized periodic discharges
(LPD) class exceeded 0.5. The LPD class, instead of the seizure class, was used due to higher sensitivity
empirically observed, potentially due to misclassification of seizure segments as LPD. For intracranial data,
we used EEGWaveNet [6], a fully automated deep learning model adaptable to variable channel counts.
The model processes 1-second data segments downsampled to 128 Hz as inputs, treating each channel as an
independent sample. Input data were normalized using a robust scaler fitted on non-ictal data segments. In
our implementation, the robust scaler was trained using the first 20 minutes of available data, and 1-second
bipolar prewhitened data were then used as inputs to the model. We applied a probability threshold of 0.99
to convert model output probabilities into binary classifications. A sample was classified as seizure if more
than 10% of channels were predicted as seizure.
Spike detection. We detected scalp EEG spikes using SpikeNet [7], a convolutional neural network trained
on over 13,000 annotated interictal epileptiform discharge events. SpikeNet processes 2-second windows (1-second overlap) sampled at 128 Hz, rereferenced using both bipolar (18 channels) and CAR (19 channels)
montages. Predictions were generated for 1-second segments at 1-sample strides and averaged to yield a
final spike probability. A threshold of 0.5 was applied for binary classification of spike presence. For iEEG,
we used a separate validated spike detector [8] that processes non-overlapping 1-minute CAR data segments
to output spike counts and timestamps. For both modalities, spike rate was computed as the number of
detected spikes per minute.
Sleep staging.
We used YASA [9], an automated sleep staging tool trained and validated on more
than 30,000 hours of polysomnography. YASA operates on a single central EEG channel (C3, C4, or Cz)
referenced to M1 or Fpz, downsampled to 100 Hz, and band-pass filtered (0.4–30 Hz). EEG segments of at
least five minutes are classified into wake, REM, N1, N2, or N3 sleep stages in 30-second intervals. In our
implementation, we applied YASA to non-overlapping 10-minute windows to improve prediction stability.
Sleep stages were then smoothed with a mode filter (window size 15). When central channels were unavailable,
we computed alpha/delta ratio as an alternative measure. Using non-overlapping 1-minute windows applied
to the CAR data, we calculated the ratio of mean alpha power (8–13 Hz) to mean delta power (1–4 Hz)
averaged across channels.
Synchrony. To quantify brain-wide phase synchronization, we used non-overlapping 1-minute windows
from the CAR data. The analytic signal was derived via the Hilbert transform to extract instantaneous
phases. The degree of phase synchrony across non-artifact channels was computed at each time point and
averaged over time to create a global synchrony index.
Anti-seizure medication load. We estimated total anti-seizure medication plasma concentrations from
medication dosing records using a previously validated first-order pharmacokinetic model published recently
by our group [26]. Medication records were retrieved from Sickbay (Medical Informatics Corp., Houston, TX,
USA) and updated every five minutes, with anti-seizure medication load recalculated in 1-minute intervals.
Clinical event extraction. Events of interest were automatically extracted from the continuous features for
real-time alarming. For seizure events, raw predictions from SPaRCNet and EEGWaveNet were smoothed
using binary opening and closing operations. Consecutive runs separated by less than four seconds were
merged, while merged events shorter than 20 seconds were discarded. To restrict patient interactions to
high-confidence detections, the system was configured to poll the database only for events meeting certain
thresholds. Specifically, only SPaRCNet events with mean probability ≥0.80 and maximum probability
15
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 16 -->

≥0.95, and EEGWaveNet events exceeding one minute in duration were retrieved.
Sleep events were
defined by grouping consecutive samples of non-wake sleep stages, allowing gaps of up to 1.5 minutes and
discarding events shorter than five minutes. Auto-generated sleep reports summarized the absolute duration
and relative proportion of each sleep stage in 12-hour periods (19:00–07:00 and 07:00–19:00). To identify
periods of elevated spike activity, events separated by one minute or less were merged and segments exceeding
10 spikes per minute were defined as spike rate events.
Visualization. Identified events were visualized to facilitate interpretation and potential interaction with
patients. For scalp seizure events, the absolute slope of the EEG signal was calculated for each channel as
a measure of activity, spanning from one-third of the seizure duration before onset to one-third after offset.
These data were visualized as a heatmap over time and as animated head topographic maps. For iEEG
seizure events, predicted seizure probabilities across channels were additionally plotted as heatmaps. Sleep
stages were visualized as hypnograms over 12-hour periods, spanning 19:00 to 07:00 and 07:00 to 19:00. Spike
rates were visualized as line plots. Fig. 1 shows example figures from each modality as they were presented
to patients, depending upon how they queried the AI agent.
Patient-facing application
The application was a containerized Python Flask service served by Gunicorn and deployed to Azure App
Service. It provided authentication, a chat interface, and push notifications (web push protocol with VA-PID). A dedicated Azure Database for PostgreSQL stored patient authentication information, conversations,
surveys, synchronized seizure and spike events, and cached images linked from Databricks volumes. A back-ground scheduler (APScheduler) polled Databricks tables at 30s intervals to synchronize new events and
dispatch daily sleep reports once morning surveys were completed. Push notifications for clinical events were
disabled overnight (21:00–08:00), but these events remained accessible to patients via data queries. Images
(e.g., sleep staging hypnograms and seizure heatmaps) were retrieved from Databricks volumes via the Files
API, cached under application-controlled storage, and displayed in-line within the chat history.
The patient application and cloud analytics environment were linked via three bidirectional data flows:
(1) patient-initiated queries with secure SQL filtering delivered personalized clinical event summaries (e.g.,
historic seizure characterization) back to the chat, (2) system-initiated alerts synchronized detection events
from the analytics environment to the application, triggering push notifications, and (3) patient-in-the-loop
annotations captured patient responses to these events, which were persisted back in Databricks for iterative
model retraining.
Conversational agent
The conversational agent (Fig. 2b) was implemented as a directed state machine using LangGraph, with
nodes for message moderation, routing based on classified patient intent (general chat vs. data agent query),
conditional message evaluation and clarification, and a ReAct-style data agent with an iterative tool loop11.
The persistent state maintained conversation history, patient context (unique identifier, EEG type, sleep-monitoring status), routing flags, moderation results, and SQL query metadata.
All SQL queries were
executed through a custom tool that injected a patient-specific filter for data isolation and to match database
table semantics. To manage the context length of tokens input to the LLM, images were pruned from chat
history when not required and replaced with descriptive placeholders. The agent had a bounded iteration
loop (up to 25 tool calls) and returned an automated message on recursion or validation failures.
Surveys
The application administered three daily surveys: morning (08:00–09:00), afternoon (14:00–15:00), and
evening (20:00–21:00), as well as a one-time exit survey at study completion. Delivery times were randomized
per patient within each window to reduce anticipatory bias while maintaining general daily timing. Each
survey contained 10 questions (0–100 visual analog scale with labeled endpoints); two for each of the following
five constructs: depressed mood, anxiety, perceived cognitive function, stress level, and fatigue/energy level.
The morning survey included an additional five items from the Richards Campbell Sleep Questionnaire [27]
to assess sleep depth, latency, wakefulness, maintenance, and overall quality. The exit survey comprised
the 10-item System Usability Scale [12] (SUS; 5-point Likert) and four free-text questions on system utility
16
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 17 -->

and patient feedback.
After survey completion, follow-up questions were generated under pre-specified
conditions: a fixed, open-ended follow-up after morning surveys regarding factors affecting sleep, and up to
three personalized follow-ups after afternoon/evening surveys when responses exhibited significant day-to-day changes, monotonic trends, or sustained extremes, with at most one follow-up per construct. Follow-up
question content was generated by an LLM and they expired after one hour. Surveys themselves expired if
not completed within three hours after being administered. Full survey questionnaires are provided in the
Supplementary Materials.
Interaction and engagement analysis
To quantify patient engagement and system performance, we calculated response latencies for both the AI
agent system and patients. System response latency was defined as the time difference between a patient’s
message and the subsequent AI response. For survey follow-up questions generated by the LLM, latency was
calculated from the timestamp of survey completion to the delivery of the first follow-up question. Patient
response latency was categorized by interaction type.
For general chat, latency was measured from the
delivery of an AI message to the first subsequent patient message. For surveys, latency was defined as the
time from notification delivery to the patient initiating the survey. Similarly, for seizure and spike events,
latency was calculated from the time of notification delivery to the patient’s annotation of the event. Prior to
analysis of the chat interface data, we applied exclusion criteria to the message logs that removed automated
(non-AI-generated) system messages.
Model fine-tuning
SPaRCNet fine-tuning
We implemented real-time model fine-tuning every three hours separately for each patient. Patient annota-tions were converted to binary labels time-aligned with SPaRCNet predictions, where a window was labeled
1 if it overlapped with any patient-confirmed seizure event, and 0 otherwise. Model-detected events that
did not receive a corresponding annotation were labeled as NaN and excluded from fine-tuning. Fine-tuning
was skipped for any 3-hour session with no detected events or all detected events lacked valid annotations.
Samples were split into training and validation sets in an 85:15 ratio.
To ensure representation of rare
positive cases, we used a stratified approach in which the first 85% of seizure and non-seizure samples were
assigned to the training set and the remaining 15% to validation. Fine-tuning was also skipped if the AUROC
score on the validation set was above 0.98 or below 0.5. To reduce overfitting, we augmented the training
set through channel flipping, where a duplicate of each EEG segment was created by flipping the left- and
right-sided EEG channels. During fine-tuning, the initial convolutional layer, the last dense block, and the
final fully-connected layers were set as trainable, while the remaining layers were frozen to avoid catastrophic
forgetting. Following the original SPaRCNet protocol, fine-tuning used a Kullback–Leibler (KL) divergence
loss with the six class output labels. Because the dataset was heavily skewed toward non-seizure samples,
we incorporated model distillation to prevent the model from collapsing to the negative class. Specifically,
we added a supervision loss defined as the KL divergence between the original model’s predictions and the
fine-tuned model’s predictions, with a weighting factor of 0.9. We used an optimizer with a learning rate
of 5×10-6, a weight decay rate of 1×10-3, and a weighted random sampler to oversample false-positive,
false-negative, and true-positive samples based on the inverse frequency of each class. Each fine-tuning run
was trained for up to 20 epochs. In addition to the training and validation loss, we monitored AUROC,
AUPRC, and balanced accuracy scores. A model checkpoint was saved whenever the validation loss im-proved, compared to the previous best model. An early-stopping patience of three epochs was applied. We
also implemented a layer-unfreezing schedule: if performance failed to improve for two epochs, an additional
DenseNet block or transition block was unfrozen. Fine-tuning was terminated early if AUROC or AUPRC
exceeded 0.98. The decision threshold was adjusted to the lowest value that enabled detection of all seizure
events, or to the 99.5th percentile of non-seizure sample scores, and was constrained to the range 0.4–0.9.
17
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 18 -->

EEGWaveNet fine-tuning
We applied a fine-tuning strategy for the EEGWaveNet model, similar to that for SPaRCNet. Given that
only sample-level labels were available while the model produced channel-wise logits, we aggregated the
channel logits into a single sample logit using top-k pooling, where k was defined as 10% of the number of
channels. The pooled logit was used to compute binary cross-entropy loss against the sample label, with
gradients propagated back to channel logits. During fine-tuning, only the fully connected layers were initially
unfrozen, after which additional convolutional layers were gradually unfrozen sequentially.
Clinician-in-the-loop fine-tuning
Deep active learning was used to identify the most informative portions of each day’s EEG recording and
present them to clinicians for annotation, enabling continuous refinement of the detection model with efficient
expert input. At the end of each day, the model performed inference on the full day’s recording. Using a
least-confidence sampling strategy, the system selected ten 90-second segments for which the model showed
the greatest uncertainty. These segments were sent to clinicians for review and labeling. The clinician-annotated segments were then used to fine-tune the model. During fine-tuning, the backbone was partially
unfrozen using the same configuration in the patient fine-tune, and model distillation was applied with a
weighting factor of 0.5. After fine-tuning, the updated model was deployed for seizure detection on the
subsequent days’ recordings.
Offline validation
We evaluated the performance of fine-tuned models post hoc to determine whether fine-tuning improved
seizure detection on subsequent data. As an initial validation step, we used patient-initiated push-button
alarms in the EMU, instead of patient responses through the system, as annotations for fine-tuning, treating
the period from one minute before to two minutes after each alarm as a patient-labeled seizure event, and
all remaining periods as non-ictal. This approach enabled evaluation in a larger cohort, including patients
recruited before the interactive seizure-annotation feature became available. Seizures annotated by EMU
clinicians served as the source of clinician-in-the-loop fine-tuning and true labels.
All annotations were
converted to binary labels time-aligned with model predictions. The model was fine-tuned sequentially at
multiple time points. The baseline model and each fine-tuned model were evaluated on data excluded from
fine-tuning. We computed multiple performance metrics, including event-level seizure sensitivity, false alarm
rate per hour, and event-wise F1 score. A seizure event was considered detected if the model produced at
least one prediction within a ±10-second tolerance window around the true event. Conversely, a detected
event was labeled as a false positive if no true seizure occurred within a ±10-second window of the detection.
AUROC and AUPRC were also calculated.
Statistical analysis
We first computed performance differences between the fine-tuned models and the baseline model.
The
patient-level median differences were compared to zero using a one-sided Wilcoxon signed-rank test, with
the alternative hypothesis chosen according to the expected direction of effect. We further estimated pseudo-prospective performance by assuming that fine-tuned models were deployed and used for inference on all
subsequent recordings throughout the EMU admission. In this framework, the performance of the baseline
model was compared to that of the fine-tuned models across the entire EMU stay using a paired Wilcoxon
signed-rank test. To test the association between synchrony and anti-seizure medication load, we applied a
linear mixed-effects model using restricted maximum likelihood estimation. We included total anti-seizure
medication load as the dependent variable, synchrony and alpha–delta ratio as fixed-effect predictors, and
patient as a random effect.
Acknowledgments
This work was funded by an NIH Pioneer Award, DP1-NS-122038, NIH/NINDS R01-NS-125137, NIH
T32NS091006, foundation support from Jonathan and Bonnie Rothberg, Neil and Barbara Smit, and the
18
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 19 -->

Small Lake Foundation. K.A.D. received funding from NIH/NINDS, awards no. R61-NS-125568 and R01-NS-116504. N.S. received funding from NIH/NINDS, award no. K99NS138680, and the Department of Defense,
grant no. W81XWH2210593. E.C. received support from NIH/NINDS, award no. K23 NS121401-01A1 and
the Burroughs Wellcome Fund. We are grateful for all patients and their families for their involvement in the
research program. We thank L. Faillace, L. Simmons, and the staff, fellows, and technicians of the Hospital
of the University of Pennsylvania epilepsy monitoring unit for their invaluable assistance and cooperation
during the study. We also thank S. McCurdy and J. Data for their help in setting up the real-time EEG
data streaming service and D. Lydon-Staley for providing survey expertise.
References
[1] Begley, C. et al. The global cost of epilepsy: A systematic review and extrapolation. Epilepsia 63,
892–903 (2022).
[2] Jette, N. & Wiebe, S. Update on the surgical treatment of epilepsy:. Current Opinion in Neurology 26,
201–207 (2013).
[3] Nair, D. R. et al. Nine-year prospective efficacy and safety of brain-responsive neurostimulation for
focal epilepsy. Neurology 95 (2020).
[4] Rehman, M., Higdon, L. M. & Sperling, M. R.
Long-Term Home EEG Recording: Wearable and
Implantable Devices. Journal of Clinical Neurophysiology 41, 200–206 (2024).
[5] Jing, J. et al.
Development of Expert-Level Classification of Seizures and Rhythmic and Periodic
Patterns During EEG Interpretation. Neurology 100, e1750–e1762 (2023).
[6] Thuwajit, P. et al. EEGWaveNet: Multiscale CNN-Based Spatiotemporal Feature Extraction for EEG
Seizure Detection. IEEE Transactions on Industrial Informatics 18, 5547–5557 (2022).
[7] Jing, J. et al. Development of Expert-Level Automated Detection of Epileptiform Discharges During
Electroencephalogram Interpretation. JAMA neurology 77, 103–108 (2020).
[8] Aguila, C. A. et al. Mesial-to-lateral gradients of epileptiform activity to localize mesial temporal lobe
epilepsy. Epilepsia 66, 3491–3504 (2025).
[9] Vallat, R. & Walker, M. P. An open-source, high-performance tool for automated sleep staging. eLife
10, e70092 (2021).
[10] Ma, D. et al. Synchrony is a robust iEEG biomarker for antiseizure medication load in epileptic patients
(2026).
[11] Ung, H. et al. Interictal epileptiform activity outside the seizure onset zone impacts cognition. Brain
140, 2157–2168 (2017).
[12] Brooke, j. SUS: A ’Quick and Dirty’ Usability Scale. In Usability Evaluation In Industry (CRC Press,
1996).
[13] Bernini, A., Dan, J. & Ryvlin, P. Ambulatory seizure detection. Current Opinion in Neurology 37,
99–104 (2024).
[14] Xu, Z. et al. Annotating neurophysiologic data at scale with optimized human input. Journal of Neural
Engineering 22, 046003 (2025).
[15] Beran, R. G. Use of Interval Therapy with Benzodiazepines to Prevent Seizure Recurrence in Stressful
Situations. Brain Sciences 12, 512 (2022).
[16] Snyder, D. E., Echauz, J., Grimes, D. B. & Litt, B. The statistics of a practical seizure warning system.
Journal of Neural Engineering 5, 392–401 (2008).
19
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 20 -->

[17] Cook, M. J. et al. Prediction of seizure likelihood with a long-term, implanted seizure advisory system in
patients with drug-resistant epilepsy: A first-in-man study. The Lancet Neurology 12, 563–571 (2013).
[18] Pearson, C. et al. Care access and utilization among medicare beneficiaries living with Parkinson’s
disease. npj Parkinson’s Disease 9, 108 (2023).
[19] Team, G. et al. Gemma 3 technical report (2025). URL https://arxiv.org/abs/2503.19786. 2503.
19786.
[20] Abdin, M. et al. Phi-3 Technical Report: A Highly Capable Language Model Locally on Your Phone
(2024). 2404.14219.
[21] Wu, K., Zhao, Z. & Yener, B.
Large EEG-U-Transformer for Time-Step Level Detection Without
Pre-Training (2025). 2504.00336.
[22] Sverrisson, Þ. & Guðmundsson, S. LookAroundNet: Extending Temporal Context with Transformers
for Clinically Viable EEG Seizure Detection (2026). 2601.06016.
[23] Yao, Y., Wang, H., Chen, L., Peng, Y. & Luo, J. Foundation models for EEG decoding: Current
progress and prospective research. Journal of Neural Engineering 22, 061002 (2025).
[24] Saab, K., Dunnmon, J., Ré, C., Rubin, D. & Lee-Messer, C. Weak supervision as an efficient approach
for automated seizure detection in electroencephalography. npj Digital Medicine 3, 59 (2020).
[25] Roth, D. Incidental Supervision: Moving beyond Supervised Learning. Proceedings of the AAAI Con-ference on Artificial Intelligence 31 (2017).
[26] Ghosn, N. J. et al. A pharmacokinetic model of antiseizure medication load to guide care in the epilepsy
monitoring unit. Epilepsia 64, 1236–1247 (2023).
[27] Richards, K. C., O’Sullivan, P. S. & Phillips, R. L. Measurement of Sleep in Critically Ill Patients.
Journal of Nursing Measurement 8, 131–144 (2000).
20
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 21 -->

Supplemental Materials
Supplementary methods
EEG artifact rejection
For each one-second EEG segment, we detected bad channels using a custom algorithm. Channels were
considered bad and excluded from further analyses if: (1) more than 50% of samples were missing or zero-valued, (2) more than 50% of samples were flat-lined, (3) absolute deviations from the channel-wise median
exceeded 5 mV for more than 10 samples, (4) extreme outliers were present, defined as values falling outside
the envelope defined by the median ±10 × (99th percentile - median), consistent with transient disconnection
or motion artifacts, and (5) power in the 58–62 Hz band exceeded 10% of total spectral power.
21
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 22 -->

Supplementary figures
Figure S1: Patient enrollment and analysis flowchart.
22
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 23 -->

Figure S2: Synchrony as a biomarker for anti-seizure medication load. a. Time series of synchrony and
normalized anti-seizure medication (ASM) load across the entire epilepsy monitoring unit (EMU) stay for
a representative patient. b. Predicted response surface from a linear mixed model with normalized ASM
load as the dependent variable, synchrony and alpha–delta ratio as fixed-effect predictors, and patient as a
random effect.
Figure S3: Seizure detection performance at baseline. Each dot represents one patient. The box represents
the interquartile range (IQR) with a central line indicating the median across patients; whiskers extend to
1.5×IQR.
Abbreviations: AUROC: area under the receiver operating characteristic curve; AUPRC: area under the precision-recall
curve.
23
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 24 -->

Supplementary tables
Table S1: Summary of quantitative EEG features and detection algorithms.
Domain
Feature/model
Window
Modalitya
Preprocessing
requirement
Missing data
handling
Sleep
Alpha-delta ratio
1 min
Both
CAR
Discard invalid
Sleep
YASA
10 minb
Bothc
CAR
Discard if <5min valid
ASM
estimation
Synchrony
1 min
Both
CAR
Drop window
ASM load
1 min
Both
N/A
N/A
Spike
detection
Spike detector
1 min
iEEG
CAR
Drop window
SpikeNet
2s (1s shift)
Scalp
CAR and bipolar
Drop window
Seizure
detection
EEGWaveNet
1s
iEEG
Bipolar prewhitened
Drop window
SPaRCNet
10s (2s shift)
Scalp
Bipolar
Drop window
Abbreviations: CAR: common average re-reference; Bipolar: bipolar re-reference; YASA: Yet Another Spindle Algorithm;
ASM: anti-seizure medication; iEEG: intracranial EEG.
a Whether the feature or model is applied on scalp or intracranial EEG.
b Calculated at 30s intervals.
c Requires scalp channels C3, C4, or Cz.
Table S2: Event definitions and post-processing criteria.
Event
Source model
Criteria; Additional metrics
Seizure detection
SPaRCNet (scalp)
Duration ≥20s (gap ≤4s); Mean prob ≥0.8, max ≥0.95
EEGWaveNet (iEEG)
Duration ≥10s (gap ≤2s)
Elevated spike rate
SpikeNet (scalp)
Spike detector (iEEG)
Duration ≥1 min (gap ≤1 min); Mean rate ≥10 spikes/min
Sleep report
YASA
12h blocks (7:00–19:00 / 19:00–7:00); Absolute duration and
proportion of each stage
Abbreviations: iEEG: intracranial EEG; YASA: Yet Another Spindle Algorithm.
24
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 25 -->

Table S3: Morning survey (8:00–9:00).
No.
Question
Construct
Anchors (VAS 1–100)
1
Right now, how sad do you feel?
Depressed mood
Not at all – Extremely
2
Right now, how anxious do you feel?
Anxiety
Not at all – Extremely
3
Right now, how sharp is your thinking?
Cognition
Not at all – Extremely
4
Right now, how stressed do you feel?
Stress
Not at all – Extremely
5
Right now, how fatigued do you feel?
Fatigue
Not at all – Extremely
6
Right now, how hopeful do you feel about things?
Depressed mood
Not at all – Extremely
7
Right now, how tense do you feel?
Anxiety
Not at all – Extremely
8
Right now, how difficult is concentrating?
Cognition
Not at all – Extremely
9
Right now, how calm do you feel?
Stress
Not at all – Extremely
10
Right now, how much energy do you have?
Fatigue
None at all – Full of energy
11
My sleep last night was:
Sleep
Light sleep – Deep sleep
12
Last night, the first time I got to sleep, I:
Sleep
Just never could fall asleep – Fell
asleep almost immediately
13
Last night I was:
Sleep
Awake all night long – Awake very
little
14
Last night, when I woke up or was awakened, I:
Sleep
Couldn’t get back to sleep – Got
back to sleep immediately
15
I would describe my sleep last night as:
Sleep
A bad night’s sleep – A good night’s
sleep
Abbreviations: VAS: visual analog scale.
Table S4: Afternoon survey (14:00–15:00).
No.
Question
Construct
Anchors (VAS 1–100)
1
Right now, how sad do you feel?
Depressed mood
Not at all – Extremely
2
Right now, how anxious do you feel?
Anxiety
Not at all – Extremely
3
Right now, how sharp is your thinking?
Cognition
Not at all – Extremely
4
Right now, how stressed do you feel?
Stress
Not at all – Extremely
5
Right now, how fatigued do you feel?
Fatigue
Not at all – Extremely
6
Right now, how hopeful do you feel about things?
Depressed mood
Not at all – Extremely
7
Right now, how tense do you feel?
Anxiety
Not at all – Extremely
8
Right now, how difficult is concentrating?
Cognition
Not at all – Extremely
9
Right now, how calm do you feel?
Stress
Not at all – Extremely
10
Right now, how much energy do you have?
Fatigue
None at all – Full of energy
Abbreviations: VAS: visual analog scale.
25
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---

<!-- Page 26 -->

Table S5: Evening survey (20:00–21:00).
No.
Question
Construct
Anchors (VAS 1–100)
1
Right now, how sad do you feel?
Depressed mood
Not at all – Extremely
2
Right now, how anxious do you feel?
Anxiety
Not at all – Extremely
3
Right now, how sharp is your thinking?
Cognition
Not at all – Extremely
4
Right now, how stressed do you feel?
Stress
Not at all – Extremely
5
Right now, how fatigued do you feel?
Fatigue
Not at all – Extremely
6
Right now, how hopeful do you feel about things?
Depressed mood
Not at all – Extremely
7
Right now, how tense do you feel?
Anxiety
Not at all – Extremely
8
Right now, how difficult is concentrating?
Cognition
Not at all – Extremely
9
Right now, how calm do you feel?
Stress
Not at all – Extremely
10
Right now, how much energy do you have?
Fatigue
None at all – Full of energy
Abbreviations: VAS: visual analog scale.
Table S6: Exit survey.
No.
Question
Construct
Anchors (Likert scale 1–5) / Type
1
I think that I would like to use this
system frequently.
SUS
Strongly disagree – Strongly agree
2
I found the system unnecessarily complex.
SUS
Strongly disagree – Strongly agree
3
I thought the system was easy to use.
SUS
Strongly disagree – Strongly agree
4
I think that I would need the support of a
technical person to be able to use this
system.
SUS
Strongly disagree – Strongly agree
5
I found the various functions in this
system were well integrated.
SUS
Strongly disagree – Strongly agree
6
I thought there was too much
inconsistency in this system.
SUS
Strongly disagree – Strongly agree
7
I would imagine that most people would
learn to use this system very quickly.
SUS
Strongly disagree – Strongly agree
8
I found the system very awkward to use.
SUS
Strongly disagree – Strongly agree
9
I felt very confident using the system.
SUS
Strongly disagree – Strongly agree
10
I needed to learn a lot of things before I
could get going with this system.
SUS
Strongly disagree – Strongly agree
11
Did using this system help you become
more aware of connections between your
behaviors, feelings, and your health? If so,
how?
Patient feedback
Free response
12
If you had access to a tool like this in your
everyday life (outside the hospital), how
do you think it would help you manage
your epilepsy?
Patient feedback
Free response
13
Are there any other features you would
like to see added?
Patient feedback
Free response
14
Feel free to share any other feedback,
thoughts, or suggestions.
Patient feedback
Free response
Abbreviations: SUS: System Usability Scale.
26
 . 
CC-BY 4.0 International license
It is made available under a 
 is the author/funder, who has granted medRxiv a license to display the preprint in perpetuity. 
(which was not certified by peer review)
The copyright holder for this preprint
this version posted January 27, 2026. 
; 
https://doi.org/10.64898/2026.01.26.26344234
doi: 
medRxiv preprint

---
