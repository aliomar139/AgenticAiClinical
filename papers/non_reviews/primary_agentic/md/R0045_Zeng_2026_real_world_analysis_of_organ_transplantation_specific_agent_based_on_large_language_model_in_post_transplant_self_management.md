---
title: "Real-World Analysis of Organ Transplantation-Specific Agent Based on Large Language Model in Post-Transplant Self-Management During Off-Hours: A Mixed-Methods Study."
first_author: "Zeng"
year: 2026
doi: "10.1007/s11596-026-00219-3"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0045_Zeng_2026_real_world_analysis_of_organ_transplantation_specific_agent_based_on_large_language_model_in_post_transplant_self_management.pdf"
total_pages: 10
---

# Real-World Analysis of Organ Transplantation-Specific Agent Based on Large Language Model in Post-Transplant Self-Management During Off-Hours: A Mixed-Methods Study.

**Authors/First Author:** Zeng  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1007/s11596-026-00219-3  
**Source PDF:** [R0045_Zeng_2026_real_world_analysis_of_organ_transplantation_specific_agent_based_on_large_language_model_in_post_transplant_self_management.pdf](../pdf/R0045_Zeng_2026_real_world_analysis_of_organ_transplantation_specific_agent_based_on_large_language_model_in_post_transplant_self_management.pdf)

---

<!-- Page 1 -->

Vol:.(1234567890)
Current Medical Science (2026) 46:1004–1013
https://doi.org/10.1007/s11596-026-00219-3
ORIGINAL ARTICLE
Real‑World Analysis of Organ Transplantation‑Specific Agent Based 
on Large Language Model in Post‑Transplant Self‑Management During 
Off‑Hours: A Mixed‑Methods Study
Cheng Zeng1 · Xin Zhou1 · Hong‑yun Xu2 · Xiao‑ping Zhu3 · Yue Shi4 · Guang‑le Dai4 · Zhi‑gao Deng1 · Yan Xu1 · 
Li Xu3 · Hui Xiao4 · Shao‑jun Ye1
Received: 5 March 2026 / Revised: 23 May 2026 / Accepted: 24 May 2026 / Published online: 1 July 2026 
© The Author(s) 2026
Abstract
Objective  A significant gap exists in medical support for organ transplant patients during out-of-hours (OOH). General large 
language models (LLMs), affected by AI hallucinations, are unsuitable for complex post-transplant care. We built the first 
post-transplant AI agent based on LLMs to address these issues.
Methods  We constructed a specialized “post-transplant AI agent” (named Doctor Xiao Yi) and conducted a mixed-methods 
study comparing it to a hospital-wide general AI agent (named Nan Xiao Yi). Data included 20,176 real-world logs (June–
December 2025) and a cross-sectional survey of 152 transplant patients. We examined patterns of use over time, the types 
of questions raised, and the factors influencing patient behavior.
Results  Unlike Nan Xiao Yi, Doctor Xiao Yi remained active during OOH, with a peak at 4:00 AM (P < 0.001). The general 
agent handled admin tasks like appointments, while the specialist agent provided clinical support such as diet, symptoms, 
and medication. Survey found 60.5% of OOH use by transplant patients due to reluctance to disturb human doctors. Further-more, 63.8% of transplant patients were satisfied with the specialist agent's responses, and 48% reported they would decide 
on further hospital treatment based on AI suggestions.
Conclusions  The specialist AI agent effectively fills the gap in medical and psychological services during OOH for transplant 
recipients. Based on the “dual-source knowledge base + GraphRAG + multi-agent framework” architecture, our specialist 
AI agent offers safe, reliable post-transplant care.
Keywords  Organ transplantation · Large language models (LLM) · Out-of-hours care · Artificial intelligence (AI) · Patient 
self-management · Graph-based retrieval-augmented generation (GraphRAG) · Mixed-methods study
Cheng Zeng, Xin Zhou and Hong-yun Xu contributed equally to this 
work.
 *	 Li Xu 
	
923929358@qq.com
 *	 Hui Xiao 
	
xiaohui@znhospital.com
 *	 Shao‑jun Ye 
	
ZN001582@whu.edu.cn
1	
Institute of Hepatobiliary Diseases of Wuhan University, 
Transplant Center of Wuhan University, National Quality 
Control Center for Donated Organ Procurement, Hubei Key 
Laboratory of Medical Technology on Transplantation, 
Hubei Provincial Clinical Research Center for Natural 
Polymer Biological Liver, Zhongnan Hospital of Wuhan 
University, Wuhan 430071, China
2	
Party Committee Office, Zhongnan Hospital of Wuhan 
University, Wuhan 430071, China
3	
Outpatient Department, Zhongnan Hospital of Wuhan 
University, Wuhan 430071, China
4	
Information Center, Zhongnan Hospital of Wuhan University, 
Wuhan 430071, China

---

<!-- Page 2 -->

1005
Current Medical Science (2026) 46:1004–1013	
1  Introduction
Organ transplantation is a well-established and life-pro-longing treatment for patients with end-stage organ fail-ure. However, successful surgery marks only the beginning 
of long-term recovery. During the postoperative period, 
transplant recipients often experience a range of persis-tent physiological and psychological challenges. Clinical 
experience has shown that after hospital discharge, many 
patients report symptoms such as sleep disturbances, 
unstable blood pressure, and nocturia. Although these con-ditions rarely require urgent medical intervention, they can 
substantially impair patients’ quality of life. Concurrently, 
the psychological burden is profound; approximately one-third of recipients grapple with depression or anxiety, or 
even with posttraumatic stress disorder (PTSD). This con-vergence of somatic and psychic distress renders patients 
in a state of extreme vulnerability [1].
For patients recovering in a home-based setting, this 
vulnerability is exacerbated during out-of-hours (OOH) 
periods (late nights, early mornings, and holidays). When 
patients confront physical discomfort during these times, 
they often experience an “authority-dependent decision-making dilemma” [2, 3]. Owing to a deficit in specialized 
medical knowledge, immediate guidance from medical 
authorities is urgently needed to mitigate anxiety. How-ever, traditional healthcare channels exhibit inherent 
limitations: emergency department visits entail arduous 
logistical processes, while immediate access to attending 
physicians via internet platforms is often unfeasible. This 
structural absence of medical support amplifies patient 
helplessness and increases the risk of adverse outcomes 
due to delayed management or improper handling [1].
In recent years, advances in large language models 
(LLMs) have attracted increasing attention in the medi-cal field. These models have been explored for a range 
of applications, including medical examinations, clinical 
text summarization, and clinical decision support [4]. Nev-ertheless, the extant research has focused predominantly 
on evaluating general-purpose models (e.g., ChatGPT) 
within the context of generic medical knowledge or broad 
domains such as radiology. Evidence suggests that when 
complex clinical scenarios are navigated, generalist mod-els are prone to “hallucinations”, lack domain-specific 
depth, and exhibit insufficient empathy, rendering them 
inadequate as direct substitutes for specialized practition-ers [4–6]. To date, there is a paucity of literature reporting 
on the construction of an “AI specialist agent” specifically 
engineered for the nuanced postoperative management of 
solid organ transplantation.
To bridge this critical gap, this study constructed the 
inaugural “post-transplant AI agent” (named Doctor Xiao 
Yi) designed to provide 24/7 continuous medical support. 
Adopting a mixed-methods analysis approach, we con-ducted a comparative evaluation between this specialist 
agent and a hospital-wide general AI assistant (named Nan 
Xiao Yi). By rigorously analyzing 20,176 real-world inter-action logs and 152 transplant patients’ feedback ques-tionnaires, this study aims to evaluate the efficacy of the 
specialist agent in delivering dual medical-psychological 
support to transplant recipients during OOH periods and 
to explore its potential in providing data-driven support for 
the optimization of hospital resource allocation.
2  Materials and Methods
2.1  Study Design and Ethical Considerations
This study employed a mixed-methods research design, 
integrating a retrospective analysis of real-world interaction 
logs with a cross-sectional patient survey. The study proto-col was reviewed and approved by the Ethics Committee of 
Zhongnan Hospital of Wuhan University (China). Informed 
consent was obtained electronically from all survey partici-pants. For the retrospective analysis of conversation logs, 
strict data anonymization protocols were implemented to 
strip all personally identifiable information (PII), ensuring 
patient privacy and data security.
2.2  Intelligent Agent Architecture: The “Doctor Xiao 
Yi” Framework
The specialist agent (Doctor Xiao Yi) was developed using 
a LLM (Tongyi Qianwen, China) framework fine-tuned for 
the organ transplantation domain, with an architectural focus 
on medical accuracy and emotional support.
Doctor Xiao Yi adopts a quad-dimensional technical 
architecture, as described below.
2.2.1  Dual‑encapsulated authoritative knowledge base
Unlike general-purpose AI models trained primarily on 
open-web corpora, the specialist agent is grounded in a 
proprietary dual-source knowledge base. This includes (1) 
national-level clinical guidelines and expert consensus docu-ments related to organ transplantation and (2) more than 
ten years of longitudinal follow-up data and accumulated 
clinical practice experience from our transplant center. This 
design ensures that all generated medical recommendations 
are evidence-based, context-aware, and clinically actionable. 
To maintain accuracy and currency, a “human-in-the-loop” 
update mechanism was established. A multidisciplinary 
committee of senior clinicians and clinical pharmacists 
periodically reviews and verifies new clinical guidelines and

---

<!-- Page 3 -->

1006
	
Current Medical Science (2026) 46:1004–1013
high-frequency unanswered patient queries before integrat-ing them into the proprietary knowledge base.
2.2.2  GraphRAG with multipath recall
To mitigate the hallucinations inherent in generative models, 
a graph-based retrieval-augmented generation (GraphRAG) 
framework was implemented. The system integrates seman-tic vector retrieval with keyword-based search to enable mul-tipath knowledge recall. This hybrid strategy provides milli-second-level precision in evidence matching and constrains 
model outputs to verified and traceable medical sources.
2.2.3  Multi‑agent synergy with chain‑of‑thought 
reasoning
The specialist agent employs a multi-agent collaboration 
mechanism that simulates multidisciplinary expert consul-tation. Chain-of-thought (CoT) reasoning is used to replicate 
structured diagnostic and decision-making pathways like 
those followed by human specialists. In parallel, a dedicated 
intent recognition agent continuously analyzes user inputs to 
detect emotional cues and latent psychological needs, ena-bling the delivery of empathetic support alongside profes-sional medical guidance.
2.2.4  Dynamic safety and continuous evolution 
mechanism
A multilevel risk defense network (MLRDN) is used to 
monitor interactions in real time. In high-risk scenarios, 
such as potential medical emergencies (e.g., self-reported 
temperature > 38.5 °C, black stool, and sudden chest pain), a 
circuit-breaker mechanism is automatically activated to redi-rect users toward immediate offline medical care (Supple-mentary File 1). To ensure medication safety, a mandatory 
risk-interception mechanism is implemented for immuno-suppressants (e.g., tacrolimus); when queries involve dosage 
adjustments or drug combinations, AI is strictly prohibited 
from providing direct recommendations and instead out-puts a standardized warning to consult a human physician 
or pharmacist. In addition, an automated evaluation pipeline 
based on the RAG assessment (RAGAS) framework con-tinuously analyzes interaction data to identify unmet patient 
needs, supporting iterative optimization and ongoing evolu-tion of the knowledge base.
In contrast, the general AI agent (Nan Xiao Yi) served 
as the control condition. It functioned as a standard hos-pital service assistant without domain-specific fine-tuning 
and was primarily responsible for administrative and navi-gational tasks, including appointment scheduling, billing 
inquiries, and hospital information access.
2.3  Data Collection
Retrospective interaction logs: We extracted 20,179 authen-tic interaction logs generated between June and December 
2025. The extracted variables included the interaction times-tamp, agent type, user sex, age, and query content.
Cross-sectional survey: In December 2025, an electronic 
survey was randomly distributed to users via the “Doctor 
Xiao Yi” platform. A total of 152 valid responses were col-lected. The instrument assessed demographic characteris-tics, usage motivations, satisfaction scores, and behavioral 
changes in healthcare seeking (Table 1).
2.4  Data Categorization and Semantic Processing
Conversation logs were categorized using a hybrid approach 
of keyword matching and expert manual validation. Interac-tions were classified into six distinct domains: medication 
and rejection, diet and lifestyle, symptoms and infection, test 
results, appointment, and payment. The temporal distribu-tion was mapped on a 24-h cycle to identify usage peaks.
2.5  Statistical Analysis
Data cleaning, preprocessing, and statistical analyses were 
performed using Python (v3.10), leveraging the Pandas 
(v1.5.3) and SciPy (v1.10.1) libraries.
Descriptive statistics: Continuous variables with a normal 
distribution are expressed as the mean ± standard deviation 
(SD), whereas nonnormal variables (e.g., age) are presented 
as the median (interquartile range [IQR]). Categorical vari-ables are reported as frequencies (n) and percentages (%).
Hypothesis testing: Differences in age distribution 
between user groups were assessed using the Mann‒Whit-ney U test because of skewed data distribution. The Pearson 
Chi-square test was used to compare sex composition and 
the distribution of inquiry topics. To evaluate the “senti-nel effect” at specific time points (e.g., 4:00), a two-sample 
Z test for proportions was applied to compare normalized 
interaction frequencies.
Significance: All tests were two-tailed, with statistical 
significance defined as P < 0.05.
3  Results
3.1  Demographic Characteristics and Temporal 
Patterns: The “Nocturnal Sentinel” Effect
To evaluate the effectiveness of domain-specialized artificial 
intelligence in transplant care, we compared a general AI 
agent (Nan Xiao Yi) used in our hospital with our custom-built specialist AI agent (Doctor Xiao Yi) for transplant

---

<!-- Page 4 -->

1007
Current Medical Science (2026) 46:1004–1013	
recipients. A total of 20,176 valid interaction logs were 
analyzed. The Nan Xiao Yi handled most of the volume 
(18,888 interactions, 93.6%), while the Doctor Xiao Yi 
managed 1,288 interactions (6.4%). Despite the disparity in 
volume, the two agents served distinct user populations with 
significantly divergent usage patterns (Fig. 1).
Demographic divergence: The user base for Doctor 
Xiao Yi was significantly younger than that of Nan Xiao Yi 
(P < 0.001, Mann‒Whitney U test), with a median age of 
approximately 40 years compared to 50 years for the general 
agent. This demographic (30–50 years) aligns with the active 
rehabilitation phase of transplant recipients. Furthermore, 
the sex distribution for Doctor Xiao Yi was predominantly 
male (>60%, P < 0.001; Pearson’s Chi-square test), a pattern 
highly consistent with the epidemiological sex distribution 
of organ transplant recipients, indicating precise engagement 
with the target clinical population.
Temporal divergence: The activity curves revealed a 
striking contrast in accessibility. Nan Xiao Yi exhibited a 
typical “outpatient pattern”, with activity peaking during 
standard business hours (08:00–17:00). In contrast, Doctor 
Xiao Yi demonstrated a distinct “Nocturnal Sentinel” effect. 
Statistical analysis revealed a significant usage peak at 04:00 
AM (P < 0.001, two-sample Z test), where the interaction 
frequency accounted for approximately 3.0% of its total 
daily volume—nearly 15 times higher than that of the gen-eral agent (0.2%). This specific nocturnal activity unmasks a 
critical, previously underserved demand for medical support 
during deep night hours.
3.2  Functional Positioning: Administrative Gateway 
vs. Digital Health Companion
Analysis of inquiry topics over the 24-h cycle revealed two 
fundamentally different service roles (Fig. 2):
(1) Nan Xiao Yi as an “Administrative Gateway”: Interac-tions were dominated by “appointments” (43.1%) and “gen-eral inquiries” (33.5%). Qualitative analysis confirmed that 
users primarily utilized Nan Xiao Yi to enhance logistical 
efficiency, such as by securing appointment slots and navi-gating hospital geography.
Table 1   Responses to questions Q1–Q5 on the use of the AI health assistant “Doctor Xiao Yi” (n = 152)
a Q1 and Q2 were multiple-choice questions; percentages were calculated based on the total number of respondents (n = 152). Therefore, the per-centages may exceed 100%.
Question
Response option
n (%)
Q1. Main reasons for consulting the AI assistant during out-of-hours (OOH)a
A. Sudden physical discomfort or anxiety with no immediate 
access to a physician
84 (55.3)
B. Sleep disturbance or waking up at night with unresolved 
medication or dietary concerns
48 (31.6)
C. Avoid disturbing physicians; AI consultation perceived as 
more convenient
92 (60.5)
D. Busy daytime schedule, only able to focus on health issues at 
night
34 (22.4)
Q2. Reasons for frequently consulting the AI assistant about 
post-transplant diet or physical ­activitya
A. Online information is inconsistent; preference for hospital-authorized AI advice
111 (73.0)
B. Discharge education was provided but forgotten or not clearly 
remembered
76 (50.0)
C. Physicians mainly emphasized medication management, with 
limited lifestyle guidance
63 (41.4)
D. Disagreement among family members, requiring authoritative 
confirmation
41 (27.0)
Q3. After receiving advice from the AI assistant, would you still 
visit a hospital for the same issue
A. Depends on the situation; would visit if AI recommends 
hospital care
93 (61.2)
B. No, the issue was resolved without further medical consulta-tion
38 (25.0)
C. Yes, AI advice is considered reference only; physician confir-mation is required
21 (13.8)
Q4. Overall satisfaction score for the AI assistant (maximum 10 
points)
9–10 points
114 (75.0)
8 points
21 (13.8)
≤7 points or unclear response
17 (11.2)
Q5. Willingness to recommend the AI assistant to other trans-plant recipients
Yes
145 (95.4)
No
7 (4.6)

---

<!-- Page 5 -->

1008
	
Current Medical Science (2026) 46:1004–1013
Fig. 1   Comparison of user demographics and temporal usage patterns 
(n = 20,176). a Hourly interaction frequency (normalized). The spe-cialist AI shows a statistically significant peak at 4:00 AM (P < 0.001, 
Z test), indicating specific nocturnal demand. b Age distribution. The 
users of specialist AI were significantly younger than those of general 
AI (P < 0.001, Mann‒Whitney U test). c Gender composition. Com-pared with general AI, specialist AI was associated with a signifi-cantly greater proportion of male users (P < 0.001, Chi-square test).
Fig. 2   Comparative analysis of inquiry topics and functional posi-tioning between general and specialist AI agents (n = 20,176). The 
pie charts illustrate the overall distribution of user intent over a 24-h 
period, highlighting the divergent roles of the two agents. a Inquiry 
distribution for the general AI (n = 18,888). Interactions are predomi-nantly driven by appointments (43.1%) and general inquiries (33.5%), 
typically concerning hospital logistics. This pattern characterizes gen-eral AI as an administrative gateway for facilitating hospital access 
and workflow efficiency. b Inquiry distribution for specialist AI 
(n = 1,288). The profile reveals a strong clinical and lifestyle focus, 
with general inquiries (43.4%) and diet and lifestyle (41.5%) consti-tuting most interactions. Combined with specific queries on medica-tion (5.0%) and test results (4.7%), this distribution underscores the 
specialist AI’s role as a “digital health companion” supporting daily 
self-management and quality of life for transplant recipients. The 
“general inquiry” category for the general AI agent predominantly 
comprises queries regarding hospital operational hours and depart-mental triage (e.g., “Which department for headache”), and admin-istrative logistics (e.g., invoices, location), reflecting its role as a 
digital front desk. The “general support” category for the specialist 
AI agent primarily includes preoperative consultation requests (e.g., 
surgery preparation), administrative inquiries (e.g., doctor referrals), 
and long-tail symptom descriptions not captured by standard keyword 
filtering.

---

<!-- Page 6 -->

1009
Current Medical Science (2026) 46:1004–1013	
(2) Doctor Xiao Yi as a “Digital Health Companion”: The 
inquiry profile shifted sharply toward clinical and lifestyle 
management. “diet & lifestyle” queries constituted 41.5% 
of interactions, equaling the volume of “general inquiries” 
(43.4%). Furthermore, specific clinical categories such as 
“medication” (5.0%) and “test results” (4.7%) were signifi-cantly more prevalent. These findings suggest that patients 
perceive Doctor Xiao Yi not only as a tool but also as a 
professional partner essential for self-management.
3.3  Bridging the Care Gap: Analysis of OOH Service
Focusing specifically on OOH (18:00–8:00), the divergence 
in service logic became even more pronounced (Fig. 3):
Nan Xiao Yi: Even during OOH periods, the primary 
intent remained logistical (“appointments”: 42.3%), reflect-ing patients’ need to plan their healthcare itinerary for the 
following day.
Doctor Xiao Yi: OOH usage was characterized by a surge 
in “general inquiries” (42.9%) and “diet & lifestyle” advice 
(40.5%). A qualitative breakdown of these “general inquir-ies” revealed a high prevalence of long-tail clinical questions 
(e.g., “postoperative fever management” and “exercise tim-ing”) rather than administrative logistics. Notably, during the 
deep night window (22:00–6:00), the prevalence of “dietary 
contraindications” and “acute symptoms” (e.g., fever and 
wound discomfort) increased to 52.4%. These findings con-firm that Doctor Xiao Yi effectively fills the medical service 
vacuum when human staff are unavailable.
3.4  User Experience and Motivational Drivers
A cross-sectional survey of 152 transplant recipients 
(Table 1 and Figs. 4, 5) provided insight into the psycho-logical drivers behind these behavioral patterns:
Respondent profile: The cohort comprised predominantly 
long-term survivors (>2 years post-transplant: 53.3%) with a 
relatively high level of health literacy (high school education 
or above: 72.4%). The mean satisfaction score was 8.7/10, 
indicating high acceptance.
Psychological motivations: When asked why they utilized 
the AI during OOH, 60.5% cited “avoiding disturbing the 
doctor” as the primary reason, followed by “anxiety from 
sudden discomfort” (55.3%). Doctor Xiao Yi is identified 
as a “psychological safety valve”, mitigating the social pres-sure patients feel about contacting clinicians outside of office 
hours.
Trust and information seeking: For lifestyle inquiries, 
“distrust of online information” was the overwhelming 
driver (73.0%), highlighting the value of an authoritative, 
hospital-endorsed knowledge base.
Fig. 3   Comparative analysis of inquiry patterns between general 
and specialist AI agents during OOH (18:00–8:00). The charts illus-trate the divergence in user intent during hours when human medi-cal staff are largely unavailable. a Inquiry distribution for general 
AI (n = 10,665). Interactions are predominantly driven by appoint-ments (42.3%), indicating that patients utilize general AI primarily 
as a logistical tool to secure medical resources for the following day. 
b Inquiry distribution for specialist AI (n = 694). The usage is domi-nated by general inquiries (42.9%) and diet & lifestyle (40.5%). This 
pattern suggests that the specialist AI functions as a “digital night-time guardian,” providing immediate guidance on postoperative care 
and symptom triage. The category “general inquiry” differs contextu-ally between agents: for general AI, it refers to logistical queries (e.g., 
hospital contacts, locations); for specialist AI, it refers to context-specific medical or recovery questions (e.g., symptom management, 
rehabilitation readiness).

---

<!-- Page 7 -->

1010
	
Current Medical Science (2026) 46:1004–1013
Clinical substitution effect: In terms of healthcare 
utilization, 63.8% of the respondents indicated that the 
AI influenced their decision to visit the hospital (48.0% 
“depends on advice”, 15.8% “no visit needed”). These 
findings suggest that AI significantly influences patients’ 
self-reported behavioral intentions regarding health-care seeking. While this indicates a substantial potential 
for prehospital triage, it is important to note that these 
Fig. 4   Demographic characteristics of the survey respondents 
(n = 152). a Distribution of education levels. The cohort demon-strated relatively high health literacy, with 45.4% of the respondents 
holding an undergraduate degree (undergrad/college). b Distribution 
of postoperative duration. Most users (53.3%) were long-term survi-vors (>2 years), indicating that a stable patient population focused on 
long-term home management.
Fig. 5   Analysis of motivational drivers and clinical substitution effect 
(n = 152). a Reasons for using an AI doctor during OOH. “Avoid 
disturbing doctors” and “emergency/anxiety” appear to be the most 
prominent drivers, highlighting the dual role of the agent in reduc-ing social pressure and addressing urgent needs. b Motivations 
for consulting on lifestyle issues. The visualization highlights that 
“doctor lacked detail” (insufficient information from doctors)  and 
“distrust online info” (skepticism of online information) are the pri-mary factors leading patients to seek AI assistance. c Clinical sub-stitution effect. Most patients showed rational triage behavior, with 
48.0% deciding their hospital visit based on AI advice (“depends on 
advice”) and 15.8% resolving their issues without a visit (“no visit 
needed”).

---

<!-- Page 8 -->

1011
Current Medical Science (2026) 46:1004–1013	
represent intended actions rather than measured reductions 
in actual emergency visits.
4  Discussion
Patients with multimorbidity and polypharmacy are more 
likely to make frequent use of OOH medical services [3]. 
Organ transplant recipients, inherently defined by these com-plexities, exhibit rigid medical demands during nights and 
holidays. Our study, through a mixed-methods approach, not 
only validated the “hidden demands” of this population but 
also elucidated the unique role of vertical LLMs in filling 
the “spatiotemporal” and “emotional” vacuums of postop-erative care.
4.1  The “Sentinel” at 4:00 AM: Dual Support 
for Symptoms and Affect
“Authority dependence” refers to the overreliance on 
authoritative sources or judgments, leading to insufficient 
independent reasoning and decision-making. Research has 
indicated that patients face significant hesitation stemming 
from both physical barriers and the psychological internali-zation of medical power structures. Patients, particularly 
elderly patients, often engage in excessive self-censorship, 
fearing that their help-seeking behavior might be deemed 
“inappropriate” or “noncompliant” by clinicians. This fear 
of being judged for trivial concerns leads to silence and 
decision paralysis [3, 7]. In our study, while both Nan Xiao 
Yi (general AI) and Doctor Xiao Yi (specialist AI) were 
used during OOH periods, the latter demonstrated a distinct 
“Nocturnal Sentinel” effect, highlighted by an anomalous 
activity peak at 4:00 AM. Our survey revealed that 60.5% 
of users accessed the AI during these hours, driven by a 
“reluctance to disturb the doctor”. These findings align with 
the literature suggesting that chronic patients often suppress 
OOH inquiries because of “authority dependence”.
Recent published studies suggest that compared with 
human physicians, AI-based chatbots may demonstrate 
higher levels of perceived empathy and improved readabil-ity in certain clinical communication scenarios. The “non-human” nature of AI reduces social pressure, encouraging 
patients to disclose sensitive issues (e.g., sexual dysfunc-tion or drug side effects) that they might withhold from 
human providers [8]. Transplant recipients are further bur-dened by neuropsychiatric sequelae, including anxiety and 
sleep disorders. Nocturnal symptoms such as blood pres-sure fluctuations, while not emergencies, amplify this dis-tress. The clinical significance of this 4:00 AM peak aligns 
with that of physiological circadian nadirs and potential 
fluctuations in immunosuppressant blood concentrations, 
compounded by the psychological vulnerability and 
isolation typical of deep night hours. In this context, Doc-tor Xiao Yi serves not only as an information source but 
also as an emotional buffer. However, whether this digital 
buffering translates to a reduction in actual adverse clinical 
events requires future objective evaluation.
4.2  Technological Validity: Rebuilding Trust Via 
the “Dual‑Source Knowledge Base + GraphRAG” 
Architecture
Despite their prowess in general exams, general LLMs 
(e.g., ChatGPT and Gemini) are prone to “hallucinations” 
and the fabrication of references in complex clinical sce-narios such as stem cell transplantation [5, 6]. Koller 
et al. demonstrated that compared with simple prompt 
engineering, employing advanced RAG significantly 
enhances response consistency [9]. Furthermore, adopt-ing a construction philosophy like Med-Pal—anchoring 
the model in high-quality medical textbooks and guide-lines rather than uncurated pretraining data—provides the 
“evidence-based constraint” essential for patient trust [9, 
10]. A network meta-analysis by Wang et al. further cor-roborated that models fine-tuned for specific tasks con-sistently outperform generalist models in domain-specific 
accuracy [11]. Therefore, combining the RAG score with 
an independent knowledge base is an effective method for 
eliminating LLM hallucinations. Our data revealed that 
73% of patients relied on specialist AI because of distrust 
of fragmented online information, validating our “Dual-Source Knowledge Base + GraphRAG” architecture.
4.3  Safety Boundary
AI as “copilot," not “captain”: Despite high patient trust, 
the decision-making capacity of AI must be viewed dia-lectically. While LLMs excel in health education and basic 
triage, studies indicate that they still lag behind human 
experts in managing complex postoperative complica-tions (e.g., distinguishing anastomotic leaks from rejec-tion) and may provide incomplete treatment plans [6, 12]. 
For instance, ChatGPT-4 has been shown to occasionally 
underestimate the severity of emergent conditions [12]. 
Therefore, the MLRDN implemented by Doctor Xiao Yi 
is critical. As emphasized in the Med-Pal study, strict 
“guard-railing” must be enforced to handle adversarial 
prompts and high-risk keywords [10]. We posit that the 
role of the AI is strictly defined as a “clinical copilot”—
responsible for information gathering and preliminary 
guidance—while the final clinical authority, especially 
regarding medication adjustment and emergency transfer, 
remains with the human physician.

---

<!-- Page 9 -->

1012
	
Current Medical Science (2026) 46:1004–1013
4.4  Potential in Optimizing Medical Resource 
Allocation
High volumes of repetitive, nonurgent inquiries significantly 
strain outpatient resources, a prevalent issue in multimorbid-ity management [13]. Effectively filtering these demands 
to prioritize critical cases is a core challenge for hospital 
administration. Our interaction logs confirm that most Doc-tor Xiao Yi’s inquiries are related to diet and rehabilitation. 
With 63.8% of the respondents expressing a behavioral 
intention to rely on AI for initial guidance, the system shows 
potential as a preliminary prehospital triage tool. However, 
the actual interception of noncore inquiries and the subse-quent redistribution of scarce medical resources to critically 
ill patients remain hypothetical in this descriptive study and 
must be validated through future analyses of hospital admis-sion records.
4.5  Limitations and Ethical Challenges
This study has several limitations. First, the survey sam-ple (n = 152) was collected via random pop-ups among 
active users, which inherently introduces selection bias, as 
respondents are likely to possess greater digital literacy and 
engagement. Consequently, the “63.8% interception rate” 
reflects subjective behavioral intention rather than actual tri-age, requiring future validation through objective outcome 
tracking, such as evaluating unplanned readmission rates 
and OOH emergency department visits. Second, the “digi-tal divide” remains a concern; as noted by Laymouna et al., 
chatbots may present usage barriers for populations with 
lower technical literacy, such as elderly individuals, poten-tially excluding a segment of “silent” transplant recipients 
[14]. Third, despite anonymization, the depth of interaction 
involves sensitive data. Balancing cloud-based inference 
with local data privacy remains a significant legal bottleneck 
[10, 15]. Finally, a legal void exists regarding liability attri-bution in cases where AI-provided lifestyle advice indirectly 
leads to adverse outcomes [14].
5  Conclusions
This study provides the first real-world evidence confirm-ing the feasibility and high patient acceptance of specialist 
AI agents in the domain of organ transplantation. Techno-logically, the “dual-source knowledge base + graphRAG+ 
multiagent framework” architecture effectively mitigates the 
“hallucination” risks inherent in generalist models, estab-lishing a trust mechanism essential for post-transplant care. 
We identified a distinct “Nocturnal Sentinel” effect, where 
the specialist agent (Doctor Xiao Yi) successfully connects 
the “temporal blind spots” of traditional healthcare. Unlike 
the general AI agent (Nan Xiao Yi), which functions pri-marily as an administrative assistant, the specialist agent 
acts as a “digital health copilot”, offering critical physiologi-cal and psychological buffering when human resources are 
inaccessible. Nevertheless, future prospective studies with 
objective clinical endpoints are needed to evaluate its true 
impact on actual healthcare utilization and long-term medi-cal effectiveness.
Supplementary Information  The online version contains supplemen-tary material available at https://​doi.​org/​10.​1007/​s11596-​026-​00219-3.
Acknowledgements  Technical support from Wuhan Yuanqi Technol-ogy Co., Ltd. for AI agent construction is gratefully acknowledged.
Authors’ Contributions  Cheng Zeng, Xin Zhou, Hong-yun Xu: Con-ceptualization. Xiao-ping Zhu, Yue Shi, Guang-le Dai: Investigation, 
Data curation. Zhi-gao Deng, Yan Xu: Formal Analysis. Li Xu, Hui 
Xiao: Methodology. Shao-jun Ye: Supervision, Project Administration. 
All authors: Writing—Original Draft, Review and Editing. All authors 
approved the final version of the manuscript.
Funding  This study was supported by the National Outstanding Young 
Physician (National High-level Medical Talent, No. GJGCC202504), 
the National Natural Science Foundation of China (No. 82570781), the 
Key Project of Scientific and Technological Achievements Transforma-tion of Zhongnan Hospital, Wuhan University (No. LCYFZD2024008), 
and the General Program of Hubei Provincial Health Science and Tech-nology (No. WJ2025M062).
Availability of Data and Materials  The data that support the findings 
of this study are available from the corresponding author upon reason-able request.
Declarations 
Competing Interests  No potential conflicts of interest were disclosed.
Ethics Approval and Consent to Participate  The study protocol was 
reviewed and approved by the Institutional Review Board (IRB) of 
Zhongnan Hospital of Wuhan University, China (NO.2026089 K).
Consent for Publication  Not applicable.
Open Access  This article is licensed under a Creative Commons Attri-bution 4.0 International License, which permits use, sharing, adapta-tion, distribution and reproduction in any medium or format, as long 
as you give appropriate credit to the original author(s) and the source, 
provide a link to the Creative Commons licence, and indicate if changes 
were made. The images or other third party material in this article are 
included in the article’s Creative Commons licence, unless indicated 
otherwise in a credit line to the material. If material is not included in 
the article’s Creative Commons licence and your intended use is not 
permitted by statutory regulation or exceeds the permitted use, you will 
need to obtain permission directly from the copyright holder. To view a 
copy of this licence, visit http://creativecommons.org/licenses/by/4.0/.

---

<!-- Page 10 -->

1013
Current Medical Science (2026) 46:1004–1013	
References
	 1.	 Jing W, Bi C, Fang Z, et al. Neuropsychiatric sequelae after liver 
transplantation and their possible mechanism via the microbiota–
gut–liver–brain axis. Biomed Pharmacother. 2023;163:114855.
	 2.	 Cutting RB, Muscat DM, Patel P, et al. Values, preferences, and 
risk tolerance of people waitlisted for a kidney transplant regard-ing potential deceased donor organ profiles: a systematic review. 
Transplantation. 2025;109(6):e326–e339.
	 3.	 Olsen J, Wehberg S, Waldorff FB, et al. General practice consulta-tion patterns and patient factors predicting older patients’ use of 
out-of-hours services: a nationwide register-based cohort study. 
Br J Gen Pract. 2026;76(763):e91–e99.
	 4.	 Bradshaw TJ, Tie X, Warner J, et al. Large language models and 
large multimodal models in medical imaging: a primer for physi-cians. J Nucl Med. 2025;66(2):173–182.
	 5.	 Rao A, Pang M, Kim J, et al. Assessing the utility of ChatGPT 
throughout the entire clinical workflow: development and usability 
study. J Med Internet Res. 2023;25:e48659.
	 6.	 Xue E, Bracken-Clarke D, Iannantuono GM, et al. Utility of large 
language models for health care professionals and patients in navi-gating hematopoietic stem cell transplantation: comparison of the 
performance of ChatGPT-3.5, ChatGPT-4, and bard. J Med Inter-net Res. 2024;26:e54758.
	 7.	 Stampe K, Kishik S, Müller SD. Mobile health in chronic disease 
management and patient empowerment: exploratory qualitative 
investigation into patient-physician consultations. J Med Internet 
Res. 2021;23(6):e26991.
	 8.	 Velleca A, Welton M, Forsberg A. Moving Beyond Survival in 
Heart Transplantation. Can J Cardiol. 2026;42(2):417–420.
	 9.	 Koller P, Clement C, van Eijk A, et al. Optimizing theranostics 
chatbots with context-augmented large language models. Thera-nostics. 2025;15(12):5693–5704.
	10.	 Elangovan K, Ong JCL, Jin L, et al. Development and evalua-tion of a lightweight large language model chatbot for medication 
enquiry. PLoS Digit Health. 2025;4(9):e0000961.
	11.	 Wang L, Li J, Zhuang B, et al. Accuracy of large language models 
when answering clinical research questions: systematic review and 
network meta-analysis. J Med Internet Res. 2025;27:e64486.
	12.	 Schwarzkopf SC, Bereuter JP, Geissler ME, et  al. Postop-erative complication management: How do large language 
models measure up to human expertise PLoS Digit Health. 
2025;4(8):e0000933.
	13.	 de Dumast L, Moore P, Snell KI, et al. Trends in clinical workload 
in UK primary care 2005–2019: a retrospective cohort study. Br J 
Gen Pract. 2024;74(747):e659–e665.
	14.	 Laymouna M, Ma Y, Lessard D, et al. Roles, users, benefits, and 
limitations of chatbots in health care: rapid review. J Med Internet 
Res. 2024;26:e56930.
	15.	 Esbensen KL, DeCamp M, Crigger EJ, et al. Ethical issues in 
organ transplantation: a position paper from the American college 
of physicians. Ann Intern Med. 2025;178(12):1772–1778.
Publisher's Note  Springer Nature remains neutral with regard to 
jurisdictional claims in published maps and institutional affiliations.

---
