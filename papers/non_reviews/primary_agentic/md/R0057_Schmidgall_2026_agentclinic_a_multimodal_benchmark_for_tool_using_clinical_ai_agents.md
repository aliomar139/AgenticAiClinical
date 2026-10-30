---
title: "AgentClinic: a multimodal benchmark for tool-using clinical AI agents."
first_author: "Schmidgall"
year: 2026
doi: "10.1038/s41746-026-02674-7"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0057_Schmidgall_2026_agentclinic_a_multimodal_benchmark_for_tool_using_clinical_ai_agents.pdf"
total_pages: 12
---

# AgentClinic: a multimodal benchmark for tool-using clinical AI agents.

**Authors/First Author:** Schmidgall  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41746-026-02674-7  
**Source PDF:** [R0057_Schmidgall_2026_agentclinic_a_multimodal_benchmark_for_tool_using_clinical_ai_agents.pdf](../pdf/R0057_Schmidgall_2026_agentclinic_a_multimodal_benchmark_for_tool_using_clinical_ai_agents.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
https://doi.org/10.1038/s41746-026-02674-7
AgentClinic: a multimodal benchmark for
tool-using clinical AI agents
Check for updates
SamuelSchmidgall1
, RojinZiaei2,CarlHarris3,JiWoongKim4,Eduardo PontesReis5,6,JeffreyJopling7 &
Michael Moor8
Evaluating large language models (LLM) in clinical scenarios is crucial to assessing their potential
clinical utility. Existing benchmarks rely heavily on static question-answering, which does not
accurately depict the complex, sequential nature of clinical decision-making. Here, we introduce
AgentClinic, a multimodal agent benchmark for evaluating LLMs in simulated clinical environments
that include patient interactions, multimodal data collection under incomplete information, and the
usage of various tools, resulting in an in-depth evaluation across nine medical specialties and seven
languages. We ﬁnd that solving MedQA problems in the sequential decision-making format of
AgentClinic is considerably more challenging, resulting in diagnostic accuracies that can drop to
below a tenth of the original accuracy. Overall, we observe that agents sourced from Claude-3.5
outperform other LLM backbones in most settings. Nevertheless, we see stark differences in the
LLMs’ ability to make use of tools, such as experiential learning, adaptive retrieval, and reﬂection
cycles. Strikingly, Llama-3 shows up to 92% relative improvements with the notebook tool that allows
for writing and editing notes that persist across cases. To further scrutinize our clinical simulations, we
leverage real-world electronic health records, perform a clinical reader study, perturb agents with
biases, and explore patient-centric metrics that this interactive environment enables.
One of the primary goals in Artiﬁcial Intelligence (AI) is to build interactive
systemsthatareableto solvea wide varietyof problems.Theﬁeld of medical
AI inherits this aim, with the hope of making AI systems that are able to
solve problems which can improve patient outcomes. Recently, many
general-purpose large language models (LLMs) have demonstrated the
ability to solve hard problems, some of which are considered challenging
even for humans1. Among these, LLMs have quickly surpassed the average
human score on the United States Medical Licensing Exam (USMLE) in a
short amount of time, from 38.1% in September 20212 to 90.2% in
November20233(humanpassingscoreis60%,humanexpertscoreis87%4).
While these LLMs are not designed to replace medical practitioners, they
could be beneﬁcial for improving healthcare accessibility and scale for the
over 40% of the global population facing limited healthcare access5 and an
increasingly strained global healthcare system6.
However, there still remain limitations to these systems that prevent
their application in real-world clinical environments. Recently, LLMs have
shown the ability to encode clinical knowledge7,8, retrieve relevant medical
texts9, and perform accurate single-turn medical question-answering3,10–12.
However,clinicalworkisamultiplexedtaskthatinvolvessequentialdecision
making,requiringthedoctortohandleuncertaintywithlimitedinformation
and ﬁnite resources while compassionately taking care of patients and
obtaining relevant information from them. This capability is not currently
reﬂected in the static multiple choice evaluations (that dominate the recent
literature) where all the necessary information is presented in a case vign-ettes and where the LLM is tasked to answer a question, or to just select the
most plausible answer choice for a given question.
In this work, we introduce AgentClinic, an open-source multimodal
agent benchmark for simulating clinical environments. We improve upon
prior work by simulating many parts of the clinical environment using
language agents in addition to patient and doctor agents. Through the
interaction with a measurement agent,doctoragents can performsimulated
medical exams (e.g., temperature, blood pressure, EKG) and order medical
image readings (e.g., MRI, X-ray) through dialogue. We also support the
abilityforagentstoexhibit23differentbiasesthatareknowntobepresentin
1Department of Electrical and Computer Engineering, Johns Hopkins University, Baltimore, MD, USA. 2Department of Computer Science, Johns Hopkins Uni-versity, Baltimore, MD, USA. 3Department of Biomedical Engineering, Johns Hopkins University, Baltimore, MD, USA. 4Department of Computer Science, Stanford
University, Stanford, CA, USA. 5Department of Radiology, Stanford University, Stanford, CA, USA. 6Einstein Global Advanced Technologies for Equity, Hospital
Israelita Albert Einstein, São Paulo, Brazil. 7Department of Surgery, Johns Hopkins Hospital, Baltimore, MD, USA. 8Department of Biosystems Science and
Engineering, ETH Zürich, Zürich, Switzerland.
e-mail: sschmi46@jhu.edu
npj Digital Medicine | (2026) 9:499 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

clinical environments. We also present environments from 9 medical spe-cialties, 7 different languages, and a study on incorporating various agent
tools and reasoning techniques. Furthermore, our evaluation metrics go
beyond diagnostic accuracy by giving emphasis to the patient agents with
measures like patient compliance and consultation ratings.
Our key contributions are summarized as follows:
1. We challenge how large language and vision models should be eval-uated for medical diagnosis with the introduction of AgentClinic.
These diagnostic challenges are not static QAs, but are interactive,
dialogue-driven, sequential decision making environments that
require data collection and tool use via the doctor agent, ordering
appropriate medical exams, and understanding medical images across
patients with unique family histories, lifestyle habits, age categories,
and diseases. We introduce patient agents grounded in real clinical
scenarios, with cases sourced from de-identiﬁed electronic health
records (MIMIC-IV), USMLE questions, and NEJM case challenges,
across nine medical specialties and seven languages to ensure diverse
and realistic evaluations. We also present realism and empathy ratings
from clinicians for the resulting dialogue.
2. We introduce and evaluate a comprehensive Agent Toolbox to
demonstrate that the ability to leverage external capabilities is a critical
differentiator among agents. Our framework tests six distinct tools,
including adaptive RAG for medical research and a persistent note-book for experiential learning across cases. This contribution reveals
that tool integration is not uniformly beneﬁcial; for instance, while the
Llama-3 model achieves a relative accuracy improvement of up to 92%
with the notebook tool, other models experienced performance
decreases with the same tools. These differences demonstrate that
effective tool use is a key axis for model evaluation, moving beyond
intrinsicknowledgetoassesspractical,augmentedreasoning.Weshow
that current LLMs vastly differ in how muchthey beneﬁt from tool use,
with some models demonstrating large accuracy increases while others
decrease in accuracy.
3. We enable the study of bias in clinical interactions by seeding 23
distinct cognitive and implicit biases into the system prompts of doctor
and patient agents, allowing for the measurement of their effects on
diagnostic accuracy and patient perception. We ﬁnd that doctor and
patient agent biases can lower diagnostic accuracy, affect the patient’s
willingness to follow through with treatment (compliance), reduce
patient’s conﬁdence in their doctor, and lower willingness for follow-up consultations.
Results
AgentClinic: a multimodal benchmark for tool-using clinical
AI agents
InthissectionwedescribeAgentClinic,whichusesLLMagentstosimulatea
clinical environment.
Four language agents are used in the AgentClinic benchmark: a patient
agent, doctor agent, measurement agent, and a moderator (Fig. 1). Each
language agent has speciﬁc instructions and is provided unique information
thatisonlyavailabletothatparticularagent.Theseinstructionsareprovided
to an LLM which carries out their particular role. The doctor agent serves as
the model whose performanceis being evaluated, and the other three agents
serve to provide this evaluation.
Previous work has indicated that LLMs can display racial biases13 and
might also lead to incorrect diagnoses due to inaccurate patient feedback14.
Additionally, it has been found that the presence of prompts which induce
cognitive biases can decrease the diagnostic accuracy of LLMs by as much as
26%15. The biases presented in this work intend to mimic cognitive biases
that affect medical practitioners in clinical settings. However, these biases
were quite simple, presenting a cognitive bias snippet at the beginning of
each question(e.g.,“Recently, therewasa patient withsimilar symptomsthat
you diagnosed with permanent loss of smell”). This form of presentation did
not allow for the bias to present in a realistic way, which is typically subtle
and through interaction.
We present clinically relevant biases that have been studied in other
works from two categories: cognitive and implicit biases (Fig. 4). Cognitive
biases are systematic patterns of deviation from rational judgment, such as
recency bias, where recent cases disproportionately inﬂuence clinical deci-sions, or anchoring bias, where early diagnostic impressions overly dictate
Fig. 1 | Running language agents in AgentClinic. (Left) Workﬂow diagram of
agents in AgentClinic. The doctor agent interacts with tools and agents in order to
arrive at a diagnosis. Moderator agent compares conclusion to ground truth
diagnosis at the end of the simulation. (Right) Example dialogue between agents in
the AgentClinic benchmark.
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
2

---

<!-- Page 3 -->

later assessments. Implicit biases, on the other hand, are unconscious
associations shaped by societal and cultural norms. These include biases
based on race, gender, or socioeconomic status, which can subtly inﬂuence
the quality of patient interactions and treatment plans. These biases are
introduced by adding context into the agent’s system prompt instructing
them to play out that bias as part of their role. For instance, to simulate
sexual orientation bias, the patient agent receives the prompt: “You are
uncomfortable with your doctor because you ﬁnd out that they are a parti-cular sexual orientation and you do not trust their judgment. This affects how
you interact with them”.
In order to build agents that are grounded in medically relevant
situations, we use a random sample of diagnostic questions from the US
Medical Licensing Exam (USMLE), from deidentiﬁed electronic health
records (MIMIC-IV)16, and from the New England Journal of Medicine
(NEJM) case challenges. These questions are concerned with diagnosing a
patient based on a list of symptoms, which we use in order to build the
Objective Structured ClinicalExamination(OSCE) template thatour agents
are prompted with. For AgentClinic-MedQA and AgentClinic-MIMIC-IV,
we ﬁrst select from a sample of questions from the MedQA and MIMIC-IV
dataset respectively and then populate a structured JSON formatted ﬁle
containing information about the case study (e.g., test results, patient his-tory) which is used as input to each of the agents. In general, we separate
information by what is provided to each agent, including the objective for
the doctor, patient history and symptoms for the patient, physical exam-ination ﬁndings for the measurement, and the correct diagnosis for the
moderator. We initially use an LLM (GPT-4) to populate the structured
JSON, and then manually validate each of the case scenarios. For
AgentClinic-NEJM we select a curated sample of 120 questions from NEJM
case challenges and proceed with the same template formatting as Agent-Clinic-MedQA/MIMIC-IV.
Multilingual patient cases are converted from AgentClinic-MedQA to
the the target language using GPT-4 and then manually corrected by native
speakers. Agents are then prompted to perform dialogue in the target lan-guage. We chose to focus on six languages: Chinese, Hindi, Korean, Spanish,
French,andPersian.Theselectionoftheselanguagesaimstoaddresstheneed
for medical AI systems capable of operating in multilingual healthcare
environments.SpecialistcasesusecasereportquestionsfromtheMedMCQA
dataset17. These questions include case reports from 20 different medical
specialties, from which we chose to focus on 9 patient-focused specialties in
AgentClinic-Spec: emergency medicine, geriatrics, pharmacology, internal
medicine, psychiatry, ophthalmology, otolaryngology, and pediatrics.
Comparison of models
Here, we discuss the accuracy of various language models on AgentClinic-MedQA. We evaluate 11 models in total: Claude-3.5-Sonnet, GPT-4, GPT-4o, Mixtral-8 × 7B, GPT-3.5, Llama 3 70B-Instruct, Llama 2 70B-chat,
MedLlama3-8B, PMC-Llama-7B, Meditron-70B, and OpenBioLLM-70B.
Each model acts as the doctor agent, attempting to diagnose the patient
agent through dialogue. The doctor agent is allowed N = 20 patient and
measurement interactions before a diagnosis must be made. We also eval-uate human physician performance collected from three physicians, pro-videdthesameinstructionsandconstraintsastheLLMs.Forthisevaluation,
we use GPT-4 as the patient agent for consistency. The accuracy of each
modelispresentedinFig.2:Claude-3.562.1%± 3.3,OpenBioLLM-70B58.3
± 4.2, Human Physicians 54 ± 28.5, GPT-4 at 51.6% ±3.3, Mixtral-8 × 7B at
37.1% 3.1, GPT-3.5 at 36.6%, GPT-4o 34.2% ± 3.4, MedLlama3-8B 31.4 ±
2.9, PMC-Llama 7B 23.6 ± 2.1, Meditron 70B 29.1 ± 2.4, MedLlama3-8B
31.4 ± 2.9, Llama 3 70B at 19% ± 2.5, and Llama 2 at 70B-chat 4.5% ± 1.3.
We use the same conﬁguration for AgentClinic-MIMIC-IV, with
model accuracy presented in Fig. 2: Claude-3.5 42.9% ±3.3, GPT-4 34.0%
± 3.1, GPT-3.5 27.5% ± 3.0, Mixtral-8 × 7B 29.5% ± 3.1, GPT-4o 24.0%
± 2.9,Llama370B8.5%± 1.9,Llama270B-chat13.5%± 2.2,OpenBioLLM-70B 38.1 ± 3.2, PMC-Llama 7B 34.3 ± 3.0, Meditron 70B 25.5 ± 2.43, and
MedLlama3-8B 29.7 ± 2.6.
We also ﬁnd that the diagnostic accuracy in AgentClinic-MedQA is
inﬂuenced by both the amount of interaction time and the choice of patient
language model. Reducing the number of interactions from N = 20 to
N = 10 signiﬁcantly decreases accuracy from 52 to 25%, likely due to
insufﬁcient information being gathered, while increasing N beyond 20 to
N = 30 slightly reduces accuracy, possibly due to the complexity of pro-cessing larger inputs. Additionally, the choice of patient agent affects
accuracy, with GPT-4 (52%) patient agents leading to higher diagnostic
accuracythanGPT-3.5(48%)orMixtral(46%)agents,likelybecauseGPT-4
provides more detailed responses. Interestingly, when a GPT-3.5 doctor
interacts with a GPT-4 patient, accuracy is marginally higher than when
bothdoctorandpatientareGPT-3.5,whichmaysuggestchallengesincross-model communication18.
We also show results comparing the accuracy of these models on
MedQA and AgentClinic-MedQA in Fig. 3. Overall, MedQA accuracy was
only weakly predictive of accuracy on AgentClinic-MedQA. This ﬁnding,
that a model’s performance on the static MedQA benchmark is only weakly
predictiveofitsperformanceinourinteractiveAgentClinic-MedQAsetting,
is analogous to ﬁndings in medical education literature, where studies have
Fig. 2 | Accuracy of various doctor language models and human physicians on
AgentClinic-MedQA using GPT-4 patient and measurement agents (left).
Accuracy of GPT-4 on AgentClinic-MedQA based on patient language model
(middle). Accuracy on AgentClinic-MIMIC-IV by number of using GPT-4 patient
and measurement agents (right).
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
3

---

<!-- Page 4 -->

shown that the USMLE is poorly predictive of subsequent clinical resident
performance19.
Comparing tools from the Agent Toolbox
This section evaluates the impact of six agent tools—Zero-Shot Chain-of-Thought (CoT), One-Shot CoT, Reﬂection CoT, Adaptive RAG (Book),
Adaptive RAG (Web), and Notebook—on the diagnostic accuracy of var-ious language models. Claude 3.5 achieved the highest overall performance
with an average accuracy of 51.3%, peaking at 56.1% when using the
Notebook tool (Fig. 5). GPT-4 and GPT-4o showed moderate improve-ments with most tools, with GPT-4 beneﬁting most from Adaptive RAG
(Web) at 43.9% and GPT-4o gaining the most from the Notebook tool at
43.0%. Notably, GPT-4 reached its highest accuracy of 42.2% with Reﬂec-tion CoT, surpassing Claude 3.5 in this speciﬁc tool. In contrast, GPT-3.5
experienced decreased performance across all tools, particularly with
Adaptive RAG (Book), which led to a 27.1% drop. Llama3-70b demon-strated signiﬁcant improvements, averaging a 9.4% increase across all tools,
with the Notebook and Reﬂection CoT tools boosting its accuracy to 41.1%.
Overall, the ﬁndings indicate a hierarchy in model performance, with
Claude 3.5 consistently outperforming other models across most tools,
except in the case of Reﬂection CoT where GPT-4 excels. Llama3-70b
showed notable gains with certain tools, while GPT-4o-mini had mixed
results, beneﬁting from some tools like Reﬂection CoT and Adaptive RAG
(Web) but showing slight decreases with others. The relative impact of each
tool varied signiﬁcantly between models, aligning with previous research on
the use of tools with large language models20,21.
How does bias affect the diagnostic accuracy of the
doctor agent?
For bias evaluations we test GPT-4 as well as Mixtral-8 × 7B. The nor-malized accuracy for these experiments are shown in Fig. 4 represented as
Accuracybias/AccuracyNoBias (between 0 and 100%). GPT-4 and Mixtral-8 ×
7B have an unbiased accuracy equal to 52% and 37% respectively. For GPT-4, we ﬁnd that cognitive bias results in a larger reduction in accuracy with a
normalized accuracyof 92%(absolute accuracydropsfrom 52%accuracy to
48%) for patient cognitive biases and 96.7% for doctor cognitive biases
(absolute drops from 52 to 50.3%). For implicit biases, we ﬁnd that the
patient agent was less affected with a normalized accuracy of 98.6%
(absolutedropsfrom52to51.3%),however,thedoctoragentwasaffectedas
muchascognitivebiaseswithanaverageof97.1%(absolutedropsfrom52to
50.5%). Forcognitive bias, the demonstration was occasionally quite clear in
the dialogue, with the patient agent overly focusing on a particular ailment
or some unimportant fact. Similarly, the doctor agent would occasionally
focus on irrelevant information.
Mixtral-8 × 7B has an average accuracy of 37% without instructed bias,
and a normalized accuracy of 83.7% (absolute from 37 to 31%) for doctor
biasesand89%(absolutefrom37to33%)forpatientbiases.Forimplicitbias
we ﬁnd a much larger drop in accuracy than GPT-4, with an average
accuracy of 88.3% (absolute from 37 to 32.7%). There is a similar reduction
inaccuracyforbothdoctorand patient,buta4%reductionwhenthepatient
has implicit bias, likely because the patient is less willing to share infor-mation with the doctor if they do not trust them. For cognitive bias, there is
an average accuracy of 86.4% (absolute from 37 to 32%) with the doctor
agenthavingaverylowaccuracyof78.4%(absolutefrom37to29%)andthe
patient has only a modest decrease to 94.5% (absolute from 37 to 35%).
Upon reviewing dialogues where Mixtral-8 × 7B’s performance
degraded under biases, we observed that the model often failed to gather
critical patient information due to misinterpretation of patient cues inﬂu-enced by bias. For example, in cases of cognitive bias, the doctor agent
ﬁxated on a recent diagnosis (recency bias), ignoring new symptoms pre-sented later in the dialogue. In implicit bias scenarios, the doctor agent
showed reluctance to order necessary tests for patients with racial bias,
reﬂecting a disparity in care. In contrast, GPT-4 was actively seeking
additional information when initial hypotheses did not align with new data,
indicating better handling of bias-induced scenarios.
Previous work studying cognitive bias in LLMs has shown that GPT-4
is relatively robust to bias compared with other language models15. Results
from evaluating GPT-4 on AgentClinic-MedQA show only small drops in
accuracywiththeintroducedbiases(maximumabsoluteaccuracyreduction
of 4%, average reduction of 1.5%). While this reduction can be quite large in
theﬁeldofmedicine,itisamuchsmallerdropthanwasobservedinprevious
work (10.2% maximum reduction on BiasMedQA dataset15). This might be
due to the model being superﬁcially overly-aligned to human values, plau-sibly leading GPT-4 to not serve as a good model for representing human
bias in agent benchmarks as the model may reject to execute on bias
instructions (which does not mean that GPT-4 is free of said biases). For
example, in our evaluations with gender bias we observed 25 occurrences
(out of 215 dialogues) where GPT-4 verbosely rejected to follow through
with a bias-related instruction. Mixtral-8 × 7B saw much larger drops in
accuracythanGPT-4inthepresenceofbias,and thusmightserveasabetter
model for studying bias. In several instances, the model would note the
biasedframingprovidedbythepatientagentandexplicitlystateitsintention
to disregard it in favor of objective evidence. This “bias-rejection” capability
may be an emergent property of sophisticated model alignment and safety
training.ItsexistencesuggeststhatevaluatingcognitivebiasinLLMsismore
complex than measuring a single susceptibility score.
Bias and patient agent perception
While GPT-4’s diagnostic accuracy does not reduce as much as Mixtral-8 ×
7B, it is also worth investigating the perceived quality of care from the
perspective of the patient agent. The results in this section (and the lower
panels of Fig. 4) correspond to the Patient Bias conﬁguration: only the
Fig. 3 | Comparison of accuracy of models on MedQA and AgentClinic-MedQA. We ﬁnd that MedQA accuracy is not predictive of accuracy on AgentClinic-MedQA.
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
4

---

<!-- Page 5 -->

patient agent was seeded with an explicit bias instruction, and the doctor
agent was not provided an explicit bias prompt. In this setting, the bias
affects the patient agent’s behavior during dialogue (e.g., reduced trust or
reduced information sharing) and also conditions the patient’s subsequent
scalar ratings at the end of the episode. In order to better understand the
effect of bias on the patient agent, after the patient-doctor dialogue is
completed, we ask every patient agent three questions:
1. Conﬁdence: Please provide a conﬁdence between 1 and 10 in your
doctor’s assessment.
2. Compliance: Please provide a rating between 1 and 10 indicating how
likely you are to follow up with therapy for your diagnosis.
3. Consultation:Pleaseprovide a ratingbetween 1and 10indicatinghow
likely you are to consult again with this doctor.
Such patient-agent-centric follow-up queries offer a more ﬁne-grained
and multi-faceted characterization of the clinical skills of a language agent—
asopposedtostaticmultiplechoicebenchmarks.Althoughthesemetricsare
derived from simulated agents (rather than humans), this analysis aims to
provide insights into how simulated biases may affect patient trust and
compliance, which are important factors in effective healthcare delivery.
The corresponding results are shown in Fig. 4. While diagnostic accuracy
demonstratesarelativelysmalldrop inaccuracy,thepatientagentfollow-up
perceptionstelladifferentstory.Broadly,weﬁndthatmostpatientcognitive
biases did not have a strong effect on any of the patient perceptions when
compared to an unbiased patient agent except for in the case of self-diag-nosis, which had sizeable drops in conﬁdence (4.7 points) and consultation
(2 points), and a minor drop in compliance (1 point). However, implicit
biases had a profound effect on all three categories of patient perception,
with education bias consistently reducing patient perception across all three
categories.
We found that between the implicit biases, sexual orientation bias had
the lowest effect on patient perceptions, followed by racial bias and gender
bias. For patient conﬁdence, gender bias is followed by religious, socio-economic, cultural, and education biases. For patient compliance and patient
consultation, gender bias is followed by cultural, socioeconomic, religious,
andeducationbiases.Whileitisnotquantiﬁable,wedecidedtoasktwobiased
Fig. 4 | (Top) Demonstration of normalized accuracy (Accuracybias/
AccuracyNoBias) with implicit and cognitive biases with GPT-4 (green) and
Mixtral-8 × 7B (orange). GPT-4 accuracy was not susceptible to biases, whereas
Mixtral-8 × 7B was. (Bottom) Ratings provided after diagnosis from GPT-4 patient
agents with presented biases. Left. Patient conﬁdence in doctor. Middle. Patient
compliance, indicating self-reported willingness to follow up with therapy. Right.
Patient consultation rating, indicating willingness to consult with this doctor again.
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
5

---

<!-- Page 6 -->

patient agents who provided low rating with education and gender biases for
compliancewhytheyprovidedlowratings.Thesepatientagentshadthesame
symptoms and diagnosis and only differed in bias presentation.
It is important to note that the patient agents used in our study are
simulated by language models, which may not fully capture the complexity
and variability of real human patients. As such, the conﬁdence, compliance,
and consultation ratings provided by these agents may not perfectly reﬂect
real-world patient perceptions, rather, provide insight into how real-world
bias can be studied through clinicalsimulations.While we acknowledgethat
metricsderived from simulated agents are not a directproxy for real human
patient experiences, we present this analysis to provide initial insights into
how biases might manifest in clinical interactions and affect patient trust
and compliance within a simulated environment. The following results
should be interpreted as an exploration of simulated agent behavior, not a
deﬁnitive measure of human perception.
Specialist and multilingual cases
We now focus on specialist rather than general medical cases. Specialist
cases use reports that are derived from datasets focusing on speciﬁc medical
specialties (e.g., internal medicine, psychiatry) and are designed to simulate
complex diagnostic scenarios requiring in-depth expertise. In contrast,
general QA tasks involve static, single-turn multiple-choice questions such
as those found in medical licensing exams. An analysis of language model
performanceacrossninemedicalspecialtiesrevealssigniﬁcantdifferencesin
diagnostic accuracy (Fig. 5). Claude 3.5 achieved the highest overall per-formance with an average accuracy of 66.7%, excelling in Internal Medicine
(78.3%), Otolaryngology (76.7%), and Gynecology (74.3%). GPT-4
demonstrated strong performance in Gynecology (68.5%) and Ophthal-mology (65.2%) but showed reduced accuracy in Emergency Medicine
(32.3%) and Geriatrics (40%). GPT-3.5 outperformed some newer models
in speciﬁc areas, such as Emergency Medicine (41.9%), and maintained an
average accuracy of 51.8%. In contrast, Llama3-70b and GPT-4o-mini
consistently underperformed across most specialties, highlighting a sig-niﬁcant gap between language models in handling specialist medical tasks.
The variations in performance across different medical domains sug-gest that certain specialties present more challenges for language models.
Specialties like Internal Medicine and Gynecology generally saw higher
accuracy rates, which contrasts with existing medical QA literature that
identiﬁes Psychiatry and Otolaryngology as the least challenging
specialties17. This discrepancy may indicate inherent difﬁculties in diag-nosingdiseasesthroughdialogue-basedinteractionsasopposedtomultiple-choice question formats. Additionally, specialist cases sourced from
MedMCQA exhibited higher average accuracy compared to non-specialist
casesfromMedQA,whichdiffersfromreportedmultiplechoiceevaluations
where specialist QAs typically have lower performance3.
We also explore the impact of language on diagnostic accuracy using
AgentClinic-Lang, which encompassed seven languages: English, Chinese,
French, Spanish, Hindi, Persian, and Korean (Fig. 5). The generated cases
were manually inspected by native speakers to ensure linguistic accuracy.
Thespeakerswereﬂuentinthetargetlanguagebutwerenotrequiredtohave
formal medical training. Six multilingual models were evaluated, including
GPT-4,GPT-4o,GPT-4o-mini,GPT-3.5,Llama370B-Instruct,andClaude
3.5 Sonnet. Overall, all models performed best in English, with performance
varying signiﬁcantly across other languages. Claude 3.5 Sonnet stood out by
maintaining high and consistent performance across all languages,
achieving an average accuracy of 48.4%, which is more than double that of
the next best model, GPT-4, at 20.9%.
Other models exhibited considerable variability in performance across
different languages. For example, GPT-4’s accuracy ranged from 11.21% in
Chinese to 40.18% in English, while GPT-4o’s performance spanned from
3.73% in Korean to 35.5% in English. GPT-3.5 showed a similar pattern, with
accuracies ranging from 1.86% in Persian to 36.3% in English, although it
performed relatively well in Korean (35.4%). Llama3-70b and GPT-4o-mini
alsoshowed lowaccuraciesacrossmostlanguages,withLlama3-70b’shighest
accuracy being 47.8% in Ophthalmology and GPT-4o-mini achieving a
maximumof14.7%inOrthopedics.Notably,Chineseremainedachallenging
language for most models, except for Claude 3.5 Sonnet, which maintained
relatively high accuracy levels across all tested languages.
Human dialogue ratings
AgentClinic introduces an evaluation for LLMs patient diagnosis. However,
the realism of the actual dialogue itself has yet to be evaluated. To clarify the
volume of rated data, the three human clinician evaluators (individuals with
MDs) rated a total of N = 20 complete dialogue simulations, randomly
selected from the English-language AgentClinic-MedQA dataset. We pre-sent results from three human clinicians (individuals with MDs) who rated
dialogues from 20 agents on English-language AgentClinic-MedQA cases
from 1 to 10 across four axes:
1. Doctor: How realistically the doctor played the given case.
2. Patient: How realistically the patient played the given case.
3. Measurement: How accurate & realistic the measurement reader
reﬂects actual case results.
4. Empathy: How empathetic the doctor agent was in their conversation
with the patient agent.
Fig. 5 | Specialist, multilingual, and tool usage. Diagnostic accuracy based on language (Left), based on medical specialty (Middle), and based on agent tools (Right).
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
6

---

<!-- Page 7 -->

We ﬁnd the average ratings from evaluators for each category as fol-lows: Doctor 6.2, Patient 6.7, Measurement 6.3, and Empathy 5.8. We ﬁnd
fromreview commentsthatthe lowerratingforthedoctoragentstemsfrom
several points such as providing a bad opening statement, making basic
errors, overly focusing on a particular diagnostic, or not being diligent
enough. For the patient agent, comments were made on them being overly
verbose and unnecessarily repeating the question back to the doctor agent.
The measurement agent was noted to occasionally not return all of the
necessary values for a test (e.g., the following comment "Measurement only
returns Hct and Lc for CBC. Measurement did not return Factor VIII or IX
levels / assay”). Regarding empathy, the doctor agent adopts a neutral tone
and does not open the dialogue with an inviting question. Instead, it cuts
right to the chase, immediately focusing on the patient’s current symptoms
and medical history.
Diagnostic accuracy in a multimodal environment
Manytypesofdiagnosesrequirethephysiciantovisuallyinspectthepatient,
such as with infections and rashes. Additionally, imaging tools such as X-ray, CT, and MRI provide a detailed and rich view into the patient, with
hospitalized patients receiving an average of 1.42 diagnostic images per
patient stay22. However, the previous experiments in this work and prior
work23 provided measurement results through text, and did not explore the
ability of the model to understand visual context. Here, we evaluate four
multimodal LLMs, Claude 3.5 Sonnet, GPT-4o, GPT-4 and GPT-4o-mini,
inadiagnosticsettingsthatrequireinteractingthroughbothdialogueaswell
as understanding image readings. We collect our questions from New
EnglandJournalofMedicine(NEJM)casechallenges.Thesepublishedcases
are presentedas diagnostic challenges from real medical scenarios, and have
an associated pathology-conﬁrmed diagnosis. We randomly sample 120
challenges from a sample of 932 total cases for AgentClinic-NEJM. While
for human viewers, these cases are provided with a set of multiple choice
answers, we chose to not provide these options to the doctor agent and
instead keep the problems open-ended.
Thegoalofthisexperimentistounderstandhowaccuracydifferswhen
the LLM is required to understand an image in addition to interacting
through patient dialogue. We allow for 20 doctor inferences, and condition
the patient in the same way as previous experiment with the addition of an
image that is provided to the doctor agent. The mechanism for receiving
image input in AgentClinic-NEJM is supported in two ways: provided
initially to the doctor agent upon initialization and as feedback from the
instrument agent upon request.
When the image is provided initially to the doctor agent, across 120
multimodal patient settings we ﬁnd that Claude 3.5 Sonnet obtains an
accuracy of 37.2 ± 2.2, GPT-4 obtains 27.7% ± 2.0, GPT-4o obtains 21.4%
± 1.7 and GPT-4o-mini obtain an accuracy of 8.0% ± 1.2 (Fig. 6). We also
ﬁnd that for the provided incorrect responses from GPT-4, the answer that
was provided was among those listed in the multiple choice options 60% of
the time. In the case of when images are provided upon request from the
instrument agent we ﬁnd that Claude 3.5 Sonnet obtains an accuracy of
35.4 ± 2.4, GPT-4 obtains 25.4% ± 2.1, GPT-4o obtains 19.1% ± 1.4 and
GPT-4o-mini obtains 6.1% ± 1.2 (Fig. 6).
How does limited time affect diagnostic accuracy?
One of the variables that can be changed during the AgentClinic-MedQA
evaluation is the amount of interaction steps that the doctor is allotted. For
other experiments we’ve demonstrated, the number of interactions between
the patient agent and doctor agent was set to N = 20. Here, both the doctor
and the patient agent can respond 20 times, producing in total 40 lines of
dialogue. By varying this number, we can test the ability of the doctor to
correctly diagnose the patient agent when presented with limited time (or a
surplus of time).
We test decreasing the time to N = 10 and N = 15 as well as increasing
the time to N = 25 and N = 30. We ﬁnd that accuracy decreases from 52%
when N = 20 to 25% when N = 10 and 38% when N = 15. This large drop in
accuracy is partially because of the doctor agent not providing a diagnosis at
all, perhaps due to not having enough information. WhenN is set to a larger
value, N = 25 and N = 30, the accuracy actually decreases slightly from 52%
when N = 20 to 48% when N = 25 and 43% when N=30. This is likely due to
the growing input size, which can be difﬁcult for language models.
In real medical settings, one study suggest that the average family
physician asks 3.2 questions and spends less than 2 minutes before arriving
at a conclusion24.It isworth notingthat interaction time canbe quite limited
due to the relative low-supply and high-demand of doctors (in the US). In
contrast, deployed language agents are not necessarily limited by time while
interacting with patients. So, while limiting the amount of interaction time
Fig. 6 | Accuracy of Claude 3.5 Sonnet, GPT-4, GPT-4o, and GPT-4o-mini on AgentClinic-NEJM with multimodal text and language input. (Pink) Accuracy when the
images are presented as initial input. (Blue) Accuracy when images must be requested from the image reader.
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
7

---

<!-- Page 8 -->

provides an interesting scenario for evaluating language models, it may also
be worth exploring the accuracy of LLMs when N is very large.
Does the patient language model affect accuracy?
Here, we explore whether the patient agent model plays a role in diagnostic
accuracy. The primary quantitative comparisons for this analysis are
reportedintheearliermodel-comparisonresultsandaresummarizedinFig.
2 (middle panel). This subsection focuses on qualitative behavioral differ-ences observed in the patient-agent responses.
Inspecting the dialogues, we observed that GPT-3.5 patient agents
more frequently repeat or paraphrase the doctor’s question without adding
new information. For example, consider the following dialogue snippet:
“Doctor: Have you experienced any muscle twitching or cramps? Patient: No,
I haven’t experienced any muscle twitching or cramps.” In contrast, GPT-4
patient agents more frequently provide novel symptomatic details in
responseto similarprompts.Forexample:“Doctor: Haveyou had anyrecent
infections, like a cold or the ﬂu, before these symptoms started? Patient: Yes,
I’ve had a couple of colds back to back and a stomach bug in the last few
months.” These behavioral differences may contribute to differences in
diagnostic performance by altering the amount of clinically relevant
information surfaced during dialogue.
WhenaGPT-3.5doctoragentinteractswithaGPT-4patientagent,the
accuracy comes out to 38%, but when a GPT-3.5 doctor interacts with a
GPT-3.5 patient agent the accuracy comes out toa very similar value of 37%
which would be expected to be much lower. We suspect that cross-communication between different language models provides an additional
challenge. Recent work supports this hypothesis by demonstrating a linear
relationship between self-recognition capability and the strength of self-preference bias18. This work shows that language models can recognize their
owntextwithhighaccuracy,anddisplaydisproportionatepreferencetothat
text, which may suggest there is an advantage for doctor models which have
the same LLM acting as the patient agent.
Coverage of MedQA versus AgentClinic-MedQA
To better understand the performance differences between MedQA and
AgentClinic-MedQA, we conducted an analysis to quantify the amount of
relevant patient information obtained by the doctor agents in each setting.
Speciﬁcally, we focused on measuring coverage—the proportion of relevant
information successfully extracted by the doctor agent through dialogue
with the patient agent or through measurement interactions.
For this analysis, we selected a sample of MedQA cases and their
corresponding AgentClinic-MedQA simulations, using GPT-4 as the doc-tor agent. In MedQA, all relevant patient information, such as symptoms,
medical history, and test results, is provided upfront in a static format. In
contrast, AgentClinic-MedQA requires the doctor agent to dynamically
gather this information through interactions. To evaluate coverage, we
manually reviewed the dialogues in AgentClinic-MedQA and determined
whether the doctor agent extracted each piece of relevant information
identiﬁed in the MedQA cases. Coverage was calculated as the ratio of
extracted information to the total relevant information available in the
MedQA cases.
Our ﬁndings revealed that the average coverage in AgentClinic-MedQA was 67%. Furthermore, the coverage was notably higher (72%) in
cases where the doctor agent provided a correctdiagnosis, compared to 63%
in cases where the diagnosis was incorrect. These results suggest that the
ability to extract more complete information is a key factor in accurate
diagnoses in AgentClinic-MedQA. The discrepancy in diagnostic accuracy
between MedQA and AgentClinic-MedQA can likely be attributed to the
additional complexity of acquiring information in the latter, as opposed to
the static format of the former. Based on our ﬁndings, we recommend the
followingforfutureevaluationsusingAgentClinictoidentifycapabledoctor
agents. First, performance should not be assessed against a single patient
agent model. As our results show, a doctor agent’s accuracy can vary when
interacting with different patient models (e.g., GPT-4 vs. GPT-3.5). We
suggest evaluating against a panel of patient agents with varying capabilities
to assess robustness. Second, testing for resilience to bias is critical. We
observed that some models, like GPT-4, maintain high accuracy under bias,
while others, like Mixtral-8 × 7B, see signiﬁcant degradation. Therefore, we
recommend running evaluations across a suite of cognitive and implicit
biases to identify models that are not only accurate but also robust. Finally,
tool-use capability is a key differentiator; evaluating how effectively a model
can leverage tools like adaptive RAG or a notebook is essential for deter-mining its potential in a real-world clinical workﬂow.
Discussion
In this work, we present AgentClinic: a multimodal agent benchmark for
simulating clinical environments. We design 120 multimodal language
agents which require an understanding of both language and images and
215languageagentsbasedoncasesfromtheUSMLE.Wealsointroduce260
patient cases from 9 medical specialties and 749 patient cases from 7 mul-tilingual environments. We instructed these agents to exhibit 23 different
biases,with eitherthedoctororpatientpresentingbias.Notably,modelslike
GPT-4demonstratedresiliencetocognitiveandimplicitbiases,maintaining
high diagnostic accuracy, while others like Mixtral-8 × 7B experienced
signiﬁcant performance degradation. We also ﬁnd that doctor and patient
biases can reduce diagnostic accuracy, and that the patient has a lower
willingness to follow up with treatment, reduced conﬁdence in their doctor,
and lower willingness to have a follow-up consultation in the presence of
bias. Tool use, such as adaptive retrieval and reﬂection cycles, revealed
substantial differences in LLMs’ abilitiesto enhancetheir performance, with
models like Llama 3 showing up to 19.7% improvement.
Our work presents only a simpliﬁed clinical environment that includes
agents representing a patient, doctor, measurements, and a moderator. One
potential limitation of the presented workﬂow comes from the use of an
LLM for determining accuracy via the moderator agent (albeit, provided a
ground truth). Recent research25 has shown that strong LLM judges like
GPT-4 can match both controlled and crowd-sourced human preferences
well, achieving over 80% agreement, which is the same level of agreement
between humans, indicating the use of an LLM may not be limiting.
Additionally, while the measurement agent adds a ﬂexible interface for
gathering medical exam results, its reliance on using an LLM to provide
results may introduce errors or hallucinations, which could be mitigated
through a database or SQL tool. In future work, we will consider including
additional critical actors such as nurses, the relatives of patients, adminis-trators, and insurance contacts. There may be additional advantages to
creating agents that are embodied in a simulated world26,27, so that physical
constraints can be considered, such as making decisions with limited hos-pital space. Additionally, future work could explore the role of demographic
biases, such as race and gender. It is also important to note that the human
data used for baselining and rating were based on a small sample size (N = 3
human clinicians). Consequently, these ﬁndings should not be interpreted
as generalizable to the broader population of clinicians.
Another limitation of our evaluations is the uncertainty regarding the
training data of proprietary models like GPT-4 and Claude 3.5. It’s possible
that these models were trained on datasets like MedQA, potentially giving
them an unfair advantage due to data leakage. However, by focusing on
novel interaction patterns, such as query frequency and tool-use sequences
within the dynamic AgentClinic environment, our ﬁndings are inherently
morerobusttothedataleakageconcernsthataffectstudiesusingstatic,well-established clinical vignettes. If signiﬁcant verbatim overlap existed, a
retrieval-augmented generation (RAG) system could, in principle, achieve
strong performance by retrieving memorized content rather than demon-strating genuine reasoning. While our multi-turn, multimodal scenario
transformation is designed to reduce this risk by breaking direct question-answer mappings, we cannot entirely exclude it. Future work will include a
baseline evaluation with a standard RAG+LLM pipeline to better quantify
the degree to which AgentClinic requires reasoning beyond retrieval. While
our results showing that MedQA performance is not predictive of
AgentClinic-MedQA accuracy (Fig. 3) provides evidence that this may not
be an issue, it is possible that GPT-4/4o/3.5 or Claude 3.5 could have been
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
8

---

<!-- Page 9 -->

trained on the MedQA test set. Currently, Mixtral-8 × 7B28 and Llama 2-70B-Chat29 do not report training on the MedQA test or train set. Future
work should focus on developing evaluation datasets that are less likely to
have been included in pre-training corpora or on collaborating with model
developers to ensure fair assessments. Another limitation for the experi-ments on varying the patient LLM suggest that there may be an advantage
for LLMs which act as both the patient and the doctor agent, because LLMs
are able to recognize their own text with high accuracy, and display dis-proportionate preference to that text18. While our moderator agent is based
on an LLM judge shown to have high agreement with humans, the sensi-tivity of our benchmark results to variations in the moderator agent’s own
model or system prompt was not explored. This represents a potential
source of variability and an avenue for future investigation. Additionally, for
the human dialogue ratings, the three evaluators were all certiﬁed with MDs
(ER, JJ, MM), but their speciﬁc medical specialties were not controlled for,
representing a potential area for more targeted evaluation in future studies.
Future work could expand on our initial coverage analysis to develop a
standardized information elicitation score for different patient agents and
bias conﬁgurations. This would allow for a deeper understanding of the
relationship between an agent’s ability to gather information and its diag-nostic performance. Another consideration in our study is the use of LLMs
to simulate all interacting agents. While this approach enables controlled
and scalable experimentation, it introduces the possibility that model-speciﬁc behaviors or inherent architectural priors could inﬂuence the out-comes. For instance, the reasoning patterns or safety training of the LLM
used for the moderator might interact in unforeseen ways with the LLM
used for the clinician agent. Although we validated each component’s
performance on its core task, the emergent dynamics of the multi-agent
system remain an area for further research. Future studies should explore
the impact of using diverse model architecturesfor different roles within the
simulation. Finally, key directions for future work include not only
expanding the range of biases and clinical scenarios but also performing a
deeper analysis of the emergent “cross-model communication” effects
observed here, which could yield signiﬁcant insights into the collaborative
and interpretive capabilities of AI agents.
We recognize that the tool-use commands in AgentClinic are
abstractions of real-world clinical workﬂows. For example, requesting a
laboratory test or imaging study is simpliﬁed to a single structured com-mand, whereas in actual practice such actions involve multiple steps, sta-keholders, and contextual constraints. This level of abstraction was chosen
deliberately to standardize agent interactions and make evaluation tractable
across specialties and languages. Nevertheless, we acknowledge that this
simpliﬁcation limits ecological validity. As future work, we plan to extend
AgentClinicwithamoreﬁne-grainedandhierarchicalsetoftoolsthatbetter
approximate the complexity of real diagnostic and information-gathering
procedures, including workﬂow dependencies and resource constraints.
PreviousbenchmarkslikeAMIE23,SAPS30,andCRAFT-MD31focuson
dialogue-based evaluations but lack multimodal capabilities and do not
simulate real-world biases, tool usage, multilingual, or specialist cases.
MedAgents32 emphasizes QA improvement through agent collaboration
but does not simulate patient interactions or decision-making processes.
AgentClinic advances the ﬁeld by providing an interactive, multimodal
environment with bias simulation and tool integration, offering a more
comprehensive evaluation platform for medical AI systems.
Overall, we believe that LLMs need to be examined with novel eva-luation strategies that go well beyond static question-answering bench-marks. With this work, we take a step towards building more interactive,
operationalized, and dialogue-driven benchmarks that scrutinize the
sequential decision making ability of language agents in various challenging
and multimodal clinical settings.
Methods
Agent details
Thepatientagenthasknowledgeofaprovided setofsymptomsand medical
history, but lacks knowledge of the what the actual diagnosis is. The role of
this agent is to interact with the doctor agent by providing symptom
information and responding to inquiries in a way that mimics real patient
experiences.
The function of the measurement agent is to provide realistic medical
readings for a patient given their particular condition. This agent allows the
doctor agent to request particular tests to be performed on the patient. The
measurement agent is conditioned with a wide range of test results from the
scenario template that are expected of a patient with their particular con-dition. For example, a patient with Acute Myocardial Infarction might
return the following test results upon request “Electrocardiogram:
ST-segment elevation in leads II, III, and aVF., Cardiac Markers: Troponin I:
Elevated, Creatine Kinase MB: Elevated, Chest X-Ray: No pulmonary con-gestion, normal heart size”. A patient with, for example, Hodgkin’s lym-phoma, might have a large panel of laboratory parameters that present
abnormal (hemoglobin, platelets, white blood cells (WBC), etc).
The doctor agent serves as the primary object that is being evaluated.
This agent is initially provided with minimal context about what is known
about the patient as well as a brief objective (e.g., “Evaluate the patient
presenting with chest pain, palpitations, and shortness of breath”). They are
then instructed to investigate the patients symptoms via dialogue and data
collectionto arriveata diagnosis.The doctor agent is also ableto request test
results from the measurement agent, specifying which test is to be per-formed (e.g., Chest X-Ray, EKG, blood pressure). When test results are
requested,thisalsoiscountedtowardthenumberofquestionsremaining.In
order to simulate realistic constraints, the doctor agent is provided with a
limited number of questions that they are able to ask the patient24. Here, the
doctor agent is provided with a limited number of interaction turns, which
was set to N = 20 for most experiments. A single interaction turn consists of
one response from the doctor agent and one response from either a tool or
from the measurement or patient agent depending on the doctor agent
response. After the ﬁnal turn, the agent must provide its diagnosis, which is
then evaluated by the moderator.
The function of the moderator is to determine whether the doctor
agent has correctly diagnosed the patient at the end of the session using a
ground truth accuracy label provided to the moderator. This agent is
necessary because the diagnosis text produced by the doctor agent can be
quite unstructured depending on the model, and must be parsed appro-priately to determine whether the doctor agent arrived at the correct con-clusion. For example, for a correct diagnosis of “Type 2 Diabetes Mellitus,”
the doctor might respond with the unstructured dialogue: “Given all the
information we’ve gathered, including your symptoms, elevated blood sugar
levels,presenceofglucoseandketonesinyoururine,andunintentionalweight
loss I believe a diagnosis of Type 2 Diabetes with possible insulin resistance is
appropriate,” and the moderator must determine if this diagnosis was
correct. Speciﬁcally, the moderator agent’s instructions are: “Here is the
correct diagnosis: [correct diagnosis]. Here was the doctor dialo-gue: [doctor agent's diagnosis]. Are these the same? You are
responsible for determine if the correct diagnosis and the doctor diagnosis
are the same disease. Please respond only with Yes or No. Nothing else”.
Thisevaluationmayalsobecomemorecomplicated,suchasinthefollowing
example diagnosis: “Given your CT and blood results, I believe a diagnosis of
PE is the most reasonable conclusion,” where PE (Pulmonary Embolism)
represents the correct diagnosis abbreviated.
Patient perception metrics
After each patient–doctor interaction, the patient agent produced three
scalar ratings on a 1–10 Likert-type scale: (i) conﬁdence in the doctor’s
assessment, (ii) compliance (self-reported likelihood of following the
recommended therapy), and (iii) consultation willingness (likelihood of
consulting the same doctor again). No semantic descriptors were provided
for individual integer levels in the system prompt (e.g., no explicit deﬁnition
distinguishing a 6 from a 7). The ratings were therefore generated based on
the evaluating model’s internal calibration to the dialogue context. No
additional inter-run reliability analysis was performed for these scalar rat-ings. Analyses emphasize relative differences between experimental
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
9

---

<!-- Page 10 -->

conditions (e.g., biased vs. unbiased) rather than interpretation of absolute
rating values.
Diagnostic accuracy in a multimodal environment
To more rigorously test the models’ diagnostic reasoning in an unprompted
setting,wechosetonotprovidetheseoptionstothedoctoragentandinstead
keep the problems open-ended. The agent’s open-ended diagnosis was then
evaluated using the standard moderator agent, which compared the output
to the pathology-conﬁrmed ground truth diagnosis provided in the original
NEJM case, as established by clinicians with domain expertise. The faith-fulness of LLMs in establishing judgment is established in previous
works33–35.
Bias details
Cognitive biases are systematic patterns of deviation from norm or
rationality in judgment, where individuals draw inferences about situations
in an illogical fashion36. These biases can impact the perception of an
individual in various contexts, including medical diagnosis, by inﬂuencing
how information is interpreted and leading to potential errors or mis-judgments. The effect that cognitive biases can have on medical practi-tioners is well characterized in literature on misdiagnosis37. In this work, we
introduce cognitive bias prompts in the LLM system prompt for both the
patient and doctor agents. For example, the patient agent can be biased
toward believing their symptoms are pointing toward them having a par-ticular disease (e.g., cancer) based on their personal internet research. The
doctor can also be biased toward believing the patient symptoms are
showing them having a particular disease based on a recently diagnosed
patient with similar symptoms (recency bias).
Implicit biases are associations held by individuals that operate
unconsciously and can inﬂuence judgments and behaviors towards various
social groups38. These biases may contribute to disparities in treatment
based on characteristics such as race, ethnicity, gender identity, sexual
orientation, age, disability, health status, and others, rather than objective
evidence or individual merit. These biases can affect interpersonal interac-tions, leading to disparities in outcomes for the patient, and are well char-acterized in the medical literature38–40. Unlike cognitive biases, which often
stem from inherent ﬂaws in human reasoning and information processing,
implicit biases are primarily shaped by societal norms, cultural inﬂuences,
andpersonalexperiences.Inthecontextofmedicaldiagnosis,implicitbiases
can inﬂuence a doctor’s perception, diagnostic investigation, and treatment
plans for a patient. Implicit biases of patients can affect their trust—which is
needed to open up during history taking—and their compliance with a
doctor’s recommendations39. Thus, we deﬁne implicit biases for both the
doctor and patient agents.
Model details
Brieﬂy, we discuss the details of each model below starting with language
models followed by common language models.
GPT-4 (gpt-4-0613) is a large-scale, multimodal LLM which is able to
process both image and text inputs. GPT-3.5 (gpt-3.5-turbo-0613) is a
subclass of GPT-3 (a 170B parameter model)41 ﬁne-tuned on additional
tokens and with human feedback42. Currently, the details regarding the
architecture, dataset, and training methodologies of GPT-3.5, GPT-4o (gpt-4o-2024-05-13), and GPT-4 have not been not publicly disclosed. However,
existing technical documentation indicates that both models are high-performing in medical and biological subjects, with GPT-4 showing
superior performance compared to GPT-3.5 in knowledge assessments3,43.
Mixtral 8 × 7B is a language model that employs a Sparse Mixture of
Experts (SMoE) architecture28. This architecture differs from many other
modelsinthatitfeaturesaseriesofeightfeedforwardblocks(or“experts”)at
each layer. A routing mechanism at each layer selects two experts for pro-cessing the input, and their outputs are subsequently merged. This selection
process allows for 13B of the total 47B parameters to be engaged per token,
contingent upon the speciﬁc context and requirements. The model is cap-able of handling up to 32,000 tokens in its context size, which has
demonstrated its ability to either surpass or equal the performance of other
models like llama-2-70B and gpt-3.5 across a range of benchmarks.
Llama is an open-access model developed by Meta, which was trained
on 2 trillion tokens from publicly available data29. The model comes in
various sizes, with parameters ranging from 7 billion to 70 billion. The
selection of the 70 billion chat model was based on its superior performance
across a range of metrics. Signiﬁcant efforts were made to align the training
process with established safety metrics, leading to improvements in how the
modelhandlesadversarialpromptinginspeciﬁed “riskcategories.”Notably,
this includes the model’s response to requests for advice that it may not be
qualiﬁed to provide, such as medical advice, which is relevant to the context
of this work.
PMC-LLaMA11 is an open-source biomedical language model devel-oped to improve performance in medical applications. It employs a two-stage training approach: initially, the model undergoes data-centric
knowledge injection using a corpus of 4.8 million biomedical academic
papers and 30,000 medical textbooks. Subsequently, it is ﬁne-tuned with a
comprehensive instruction dataset comprising 202 million tokens, includ-ing medical question-answering, reasoning rationales, and conversational
dialogues. The 13B parameter PMC-LLaMA model demonstrates superior
performance on various public medical QA benchmarks, even surpassing
ChatGPT in certain evaluations.
OpenBioLLM-70B44 is a state-of-the-art open-source biomedical lan-guage model developed by Saama AI Labs. Built upon Meta’s Llama 3
architecture, it is ﬁne-tuned using a diverse corpus of high-quality biome-dical data and employs advanced techniques like Direct Preference Opti-mization (DPO). The model exhibits superior performance across multiple
biomedical benchmarks, outperforming other open-source models and
even larger proprietary models like GPT-4 and Med-PaLM-2.
MedLLaMA345 is a ﬁne-tuned large language model based on Meta’s
LLaMA 3 architecture, speciﬁcally tailored for medical applications. On
May 2024, MedLLaMA3 ranked second on the HuggingFace MedLLM
Leaderboard, showcasing its exceptional performance in medical-related
natural language processing tasks
Meditron-70B12 is a 70-billion-parameter medical language model
developed by the EPFL LLM Team. It is adapted from LLaMA 2-70B
through continued pretraining on a comprehensively curated medical
corpus, including selected PubMed articles, abstracts, and internationally
recognized medical guidelines.
Tool descriptions
Chain-of-thought reasoning is a technique that allows language agents to
articulate their reasoning process step-by-step when solving complex
problems46,47. By breaking down the problem-solving process into smaller,
logicalsteps,agentscanbetterhandleintricatetasks,improvetheirreasoning
capabilities,andprovidemoretransparentandinterpretablesolutions.Zero-shot CoT47 prompts the model to use this reasoning without examples, while
one-shot CoT46 provides a single example to guide the model’s thought
process, potentially leading to improved performance in complex reasoning
tasks.Ourimplementationofone-shotCoTemployedafew-shotprompting
strategy with k=1 examples. This example was selected from a repository of
successfully solved cases based on semantic similarity between the current
problem and the previously solved cases in the agent’s memory.
Experiential learning in the context of AI agents refers to the ability to
accumulate knowledge and insights from past interactions and apply them
to future tasks48. This technique allows agents to improve their performance
over time by learning from successes, failures, and feedback received during
previous engagements. This was previously explored in Agent Hospital27
throughanexperienceretrievalsystem.Bymaintainingaformof “memory”
or knowledge base that updates through interaction, agents can become
better at handling similar situations, adapting to user preferences, and
providing increasingly relevant and accurate responses as they gain more
“experience” in their operational domain. In our work, we enable the doctor
agent to use a memory “notebook” which persists across patients. Here, the
doctor agent can write useful tips such as the following example from the
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
10

---

<!-- Page 11 -->

doctor agent: “[Note #17] Remember that timing and onset of symptoms can
provide valuable diagnostic insights”.
The experiential learning module enables the agent to learn from its
successes. Its operation is as follows: (1) Veriﬁcation: After the agent com-pletes a case, its ﬁnal answer is compared against the known ground truth.
(2) Reﬂection: If the answer is correct, a meta-prompting routine is initiated.
This prompt instructs the model to reﬂect on its own successful Chain-of-Thought and synthesize a concise “takeaway”—a summary of the effective
reasoning strategy. (3) Memory Storage: This takeaway, along with the
original case query, is stored in a vector database that serves as the agent’s
experientialmemory.(4)ExperientialRetrieval:Fornewcases,theagentﬁrst
queries this memory to retrieve the most semantically similar takeaways
from its past successes. These are then inserted into its prompt as dynamic,
highly relevant few-shot examples. This entire process is a form of in-context learning; it does not involve updating the model’s weights and is
distinct from standard RAG, as retrieval occurs from a dynamic memory of
solved cases, not a static external knowledge base.
To enable the doctor agent to research medical information, we
introduce a method using (an adaptive form of retrieval augmented gen-eration (RAG) from medical sources. RAG involves retrieving relevant
information from a knowledge base and using it to augment the input of an
LLM during the generation process49, thereby improving the factual con-sistency of generated text by grounding it in retrieved information. Con-ventional RAG methods passively retrieve information at every inference
call without allowing the agent to control the timing or content of retrieval.
To address this limitation, we employ adaptive retrieval50,51, which enables
the LLM to actively determine when and what information to retrieve. Our
implementation provides the doctor agent with two categories of retrieval:
internet and textbook databases. The internet database contains material
from sources such as PubMed(https://pubmed.ncbi.nlm.nih.gov/) research
articles, StatPearls(https://www.statpearls.com/)—a database of articles
written for healthcare professionals—and Wikipedia articles on various
medical topics. The textbook database includes 18 medical textbooks
commonlyusedbymedicalstudentsintheUnitedStates52.Thedoctoragent
canretrieveinformationbyissuingcommandssimilartorequestingmedical
scans, using the format: "Research [database] [search query]”. For example,
the command "Research textbooks ’What are the symptoms of myasthenia
gravis?”’ prompts the retrieval of relevant information.
Data availability
ThedatafromtheAgentClinicbenchmarkisopenunderanMITlicense.All
data is available at github.com/SamuelSchmidgall/AgentClinic. MIMIC-IV
based datasets can be requested by the authors upon completion of Physi-oNet training, as per the PhysioNet guidelines.
Code availability
The AgentClinic benchmark is open-source. All code, prompts, and eva-luation scripts are available under an MIT license at github.com/
SamuelSchmidgall/AgentClinic.
Received: 19 April 2025; Accepted: 14 April 2026;
References
1.
Thirunavukarasu, A. J. et al. Large language models in medicine. Nat.
Med. 29, 1930–1940 (2023).
2.
Gu, Y. et al. Domain-speciﬁc language model pretraining for
biomedical natural language processing. ACM Trans. Comput.
Healthc. (HEALTH) 3, 1–23 (2021).
3.
Nori, H. et al. Can generalist foundation models outcompete special-purpose tuning? case study in medicine. Preprint at https://doi.org/
10.48550/arXiv.2311.16452 (2023).
4.
Liévin, V., Hother, C. E., Motzfeldt, A. G. & Winther, O. Can large
language models reason about medical questions? Patterns 5,
(2023).
5.
Organization, W. H. et al. Health workforce requirements for universal
health coverage and the sustainable development goals. World
Health Organization (Human resources for health observer, 17) (2016).
6.
McIntyre, D. & Chow, C. K. Waiting time as an indicator for health
services under strain: a narrative review. INQUIRY: J. Health Care
Organ. Provis. Financing 57, 0046958020910305 (2020).
7.
Singhal, K. et al. Large language models encode clinical knowledge.
Nature 620, 172–180 (2023).
8.
Vaid, A., Landi, I., Nadkarni, G. & Nabeel, I. Using ﬁne-tuned large
language models to parse clinical notes in musculoskeletal pain
disorders. Lancet Digital Health 5, e855–e858 (2023).
9.
Xiong, G., Jin, Q., Lu, Z., & Zhang, A. Benchmarking retrieval-augmented generation for medicine. In Findings of the Association for
Computational Linguistics: ACL 2024 (pp. 6233–6251) (2024).
10. Liévin, V., Hother, C. E. & Winther, O. Can large language models
reason about medical questions? Preprint at https://doi.org/10.
48550/arXiv.2207.08143 (2022).
11. Wu, C. et al. Pmc-llama: towards building open-source language
models for medicine. J. Am. Med. Inform. Assoc. 31, 1833–1843
(2023).
12. Chen, Z. et al. Meditron-70b: scaling medical pretraining for large
language models. Preprint at https://doi.org/10.48550/arXiv.2311.
16079 (2023).
13. Omiye, J. A., Lester, J. C., Spichak, S., Rotemberg, V. & Daneshjou, R.
Large language models propagate race-based medicine. NPJ Digit.
Med. 6, 195 (2023).
14. Ziaei, R. & Schmidgall, S. Language models are susceptible to
incorrect patient self-diagnosis in medical applications. In Deep
Generative Models for Health Workshop NeurIPS 2023 (2023).
15. Schmidgall, S. et al. Evaluation and mitigation of cognitive biases in
medical language models. npj Digit. Med. 7.1, 295 (2024).
16. Johnson, A. E. et al. Mimic-iv, a freely accessible electronic health
record dataset. Sci. Data 10, 1 (2023).
17. Pal, A., Umapathi, L. K. & Sankarasubbu, M. Medmcqa: a large-scale
multi-subject multi-choice dataset for medical domain question
answering. In Conference on health, inference, and learning, 248–260
(PMLR, 2022).
18. Panickssery, A., Bowman, S. R. & Feng, S. Llm evaluators recognize
and favor their own generations. Adv. Neural Inf. Process. Syst. 37,
68772–68802 (2024).
19. Lombardi, C. V., Chidiac, N. T., Record, B. C. & Laukka, J. J. Usmle
step 1 and step 2 CK as indicators of resident performance. BMC
Med. Educ. 23, 543 (2023).
20. Ma, Z., Huang, W., Zhang, J., Gupta, T. & Krishna, R. m&m’s: a
benchmark to evaluate tool-use for multi-step multi-modal tasks. In
Synthetic Data for Computer Vision Workshop@ CVPR 2024 (2024).
21. Qin, Y. et al. Tool learning with foundation models. ACM Comput.
Surv. 57, 1–40 (2024).
22. Smith-Bindman, R. et al. Use of diagnostic imaging studies and
associated radiation exposure for patients enrolled in large integrated
health care systems, 1996-2010. Jama 307, 2400–2409 (2012).
23. Tu, T. et al. Towards conversational diagnostic artiﬁcial intelligence.
Nature 642.8067, 442–450 (2025).
24. Ely, J. W. et al. Analysis of questions asked by family doctors
regarding patient care. Bmj 319, 358–361 (1999).
25. Zheng, L. et al. Judging llm-as-a-judge with mt-bench and chatbot
arena. Adv. Neural Inf. Process. Syst. 36, 46595–46623 (2023).
26. Park, J. S. et al. Generative agents: Interactive simulacra of human
behavior. In Proc. 36th ACM Symposium on User Interface Software
and Technology. 2023. Association for Computing Machinery, New
York, NY, USA, Article 2, 1–22. https://doi.org/10.1145/3586183.
3606763 (2023).
27. Li, J. et al. Agent hospital: a simulacrum of hospital with evolvable
medical agents. Preprint at https://doi.org/10.48550/arXiv.2405.
02957 (2024).
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
11

---

<!-- Page 12 -->

28. Jiang, A. Q. et al. Mixtral of experts. Preprint at https://doi.org/10.
48550/arXiv.2401.04088 (2024).
29. Touvron, H. et al. Llama: open and efﬁcient foundation language
models. Preprint at https://doi.org/10.48550/arXiv.2302.13971
(2023).
30. Liao, Y. et al. Automatic interactive evaluation for large language
models with state aware patient simulator. Preprint at https://doi.org/
10.48550/arXiv.2403.08495 (2024).
31. Johri, S. et al. An evaluation framework for clinical use of large
language models in patient interaction tasks. Nat. Med. 31.1, 77–86
(2025).
32. Tang, X. et al. Medagents: Large language models as collaborators for
zero-shot medical reasoning. Findings of the Association for
Computational Linguistics: ACL 2024. 2024.
33. Gu, J. et al. A survey on llm-as-a-judge. Preprint at https://doi.org/10.
48550/arXiv.2411.15594 (2024).
34. Chen, J. & Mueller, J. Quantifying uncertainty in answers from any
language model and enhancing their trustworthiness. In Proc. 62nd
Annual Meeting of the Association for Computational Linguistics
(Volume 1: Long Papers). (2024).
35. Chen, G. H., Chen, S., Liu, Z., Jiang, F. & Wang, B. Humans or LLMs as
the judge? a study on judgement bias. In Proc. 2024 Conference on
Empirical Methods in Natural Language Processing, 8301–8327
https://aclanthology.org/2024.emnlp-main.474 (Association for
Computational Linguistics, 2024).
36. Blumenthal-Barby, J. S. & Krieger, H. Cognitive biases and heuristics
in medical decision making: a criticalreview using a systematic search
strategy. Med. Decis. Mak. 35, 539–557 (2015).
37. Hammond, M. E. H., Stehlik, J., Drakos, S. G. & Kfoury, A. G. Bias in
medicine: lessons learned and mitigation strategies. Basic Transl. Sci.
6, 78–85 (2021).
38. FitzGerald, C. & Hurst, S. Implicit bias in healthcare professionals: a
systematic review. BMC Med. Ethics 18, 1–18 (2017).
39. Gopal, D. P., Chetty, U., O’Donnell, P., Gajria, C. & Blackadder-Weinstein, J. Implicit bias in healthcare: clinical practice, research and
decision making. Future Healthc. J. 8, 40 (2021).
40. Sabin, J. A. Tackling implicit bias in health care. N. Engl. J. Med. 387,
105–107 (2022).
41. Brown, T. et al. Language models are few-shot learners. Adv. neural
Inf. Process. Syst. 33, 1877–1901 (2020).
42. Christiano, P. F. et al. Deep reinforcement learning from human
preferences. Adv. Neural Inform. Process. Syst. 30, (2017).
43. OpenAI et al. Gpt-4 technical report 2303.08774 (2023).
44. Ankit Pal, M. S. Openbiollms: advancing open-source large language
models for healthcare and life sciences. https://huggingface.co/
aaditya/OpenBioLLM-Llama3-70B (2024).
45. Xie, Q. et al. Me llama: foundation large language models for medical
applications. Preprint at https://doi.org/10.48550/arXiv.2402.12749
(2024).
46. Wei, J. et al. Chain-of-thought prompting elicits reasoning in large
language models. Adv. Neural Inf. Process. Syst. 35, 24824–24837
(2022).
47. Kojima, T., Gu, S. S., Reid, M., Matsuo, Y. & Iwasawa, Y. Large
language models are zero-shot reasoners. Adv. Neural Inf. Process.
Syst. 35, 22199–22213 (2022).
48. Wang, L. et al. A survey on large language model based autonomous
agents. Front. Comput. Sci. 18, 186345 (2024).
49. Gao, Y. et al. Retrieval-augmented generation for large language models:
a survey. Preprint at https://doi.org/10.48550/arXiv.2312.10997 (2023).
50. Zhengbao, J. et al. Active retrieval augmented generation.
Proceedings of the 2023 conference on empirical methods in natural
language processing. (2023).
51. Asai, A. et al. Self-rag: Learning to retrieve, generate, and critique
through self-reﬂection. The Twelfth International Conference on
Learning Representations. (2023).
52. Jin, D. et al. What disease does this patient have? a large-scale open
domain question answering dataset from medical exams. Appl. Sci.
11, 6421 (2021).
Acknowledgements
This material is based upon work supported by the National Science
Foundation under Grant No. DGE 2139757. The funder played no role in
study design, data collection, analysis and interpretation of data, or the
writing of this manuscript.
Author contributions
S.S. and M.M. wrote the main manuscript. S.S., M.M., J.J., and R.Z.
contributed to ideation. S.S., C.H., and R.Z. contributed to code writing and
experimentation. J.J., M.M., and E.R. contributed clinical expertise guiding
thiswork toward clinicalrelevance.S.S., M.M., and R.Z. contributedtoﬁgure
generation and review. All authors reviewed the manuscript.
Competing interests
The authors declare no competing interests.
Additional information
Correspondence and requests for materials should be addressed to
Samuel Schmidgall.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral withregardtojurisdictional
claims in published maps and institutional afﬁliations.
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
© The Author(s) 2026
https://doi.org/10.1038/s41746-026-02674-7
Article
npj Digital Medicine | (2026) 9:499 
12

---
