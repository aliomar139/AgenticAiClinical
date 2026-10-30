---
title: "Chatbot To Help Patients Understand Their Health."
first_author: "Jang"
year: 2025
doi: "10.18653/v1/2025.findings-emnlp.351"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0523_Jang_2025_chatbot_to_help_patients_understand_their_health.pdf"
total_pages: 43
---

# Chatbot To Help Patients Understand Their Health.

**Authors/First Author:** Jang  
**Year:** 2025  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.18653/v1/2025.findings-emnlp.351  
**Source PDF:** [R0523_Jang_2025_chatbot_to_help_patients_understand_their_health.pdf](../pdf/R0523_Jang_2025_chatbot_to_help_patients_understand_their_health.pdf)

---

<!-- Page 1 -->

Chatbot To Help Patients Understand Their Health
Won Seok Jang*,1,2, Hieu Tran*,1,3, Manav Mistry1, SaiKiran Gandluri1, Yifan Zhang1,2, 
Sharmin Sultana1,2, Sunjae Kwon1,3, Yuan Zhang2, Zonghai Yao†,1,3, Hong Yu†,1,2,3
1Center for Healthcare Organization and Implementation Research, VA Bedford Health Care
2Miner School of Computer and Information Sciences, University of Massachusetts Lowell
3Manning College of Information and Computer Sciences, University of Massachusetts Amherst
Abstract
Patients must possess the knowledge necessary to actively participate in their care. We present 
NoteAid-Chatbot, a conversational AI that promotes patient understanding via a novel ‘learning as 
conversation’ framework, built on a multi-agent large language model (LLM) and reinforcement 
learning (RL) setup without human-labeled data. NoteAid-Chatbot was built on a lightweight 
3B-parameter LLaMA 3.2 model trained in two stages: initial supervised fine-tuning on 
conversational data synthetically generated using medical conversation strategies, followed by 
RL with rewards derived from patient understanding assessments in simulated hospital discharge 
scenarios. Our evaluation, which includes comprehensive human-aligned assessments and case 
studies, demonstrates that NoteAid-Chatbot exhibits key emergent behaviors critical for patient 
education—such as clarity, relevance, and structured dialogue—even though it received no 
explicit supervision for these attributes. Our results show that even simple Proximal Policy 
Optimization (PPO)-based reward modeling can successfully train lightweight, domain-specific 
chatbots to handle multi-turn interactions, incorporate diverse educational strategies, and meet 
nuanced communication objectives. Our Turing test demonstrates that NoteAid-Chatbot surpasses 
non-expert human. Although our current focus is on healthcare, the framework we present 
illustrates the feasibility and promise of applying low-cost, PPO-based RL to realistic, open-ended 
conversational domains—broadening the applicability of RL-based alignment methods.
1 Introduction
Patients’ access to their electronic health record (EHR) notes, called OpenNotes (Delbanco 
et al., 2012), represents a personalized communication channel. OpenNotes has been 
shown to enhance disease understanding (Bronson and O’Meara, 1986), patient–provider 
communication (Homer et al., 1999; Elbourne et al., 1987), medication safety (Assiri, 2022), 
self-managed care (Homer et al., 1999), and health outcomes (Bronson and O’Meara, 1986; 
Apter et al., 2019). A patient’s ability to comprehend EHRs is related to his/her level 
of health literacy, which is defined by the Institute of Medicine as “the degree to which 
individuals have the capacity to obtain, process, and understand basic information and 
†Co-corresponding authors: zonghaiyao@umass.edu, Hong_Yu@uml.edu.
*Equal contribution
‡Accepted in Findings of the Association for Computational Linguistics: EMNLP 2025
U.S. Department of Veterans Affairs
Public Access Author manuscript
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 
December 20.
Published in final edited form as:
Proc Conf Empir Methods Nat Lang Process. 2025 November ; EMNLP 2025: 6598–6627. 
doi:10.18653/v1/2025.findings-emnlp.351.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 2 -->

services needed to make appropriate decisions regarding their health.” (Institute of Medicine 
(US) Committee on Health Literacy, 2004) Thirty-six percent of American adults have 
limited health literacy (Kutner et al., 2006) and have shown difficulty in comprehending 
EHRs (Pyper et al., 2004; Keselman et al., 2007; Chapman et al., 2003; Lerner et al., 2000; 
Jones et al., 1992; Baldry et al., 1986). Limited health literacy has been identified as one of 
the major barriers to patient portal use (Sarkar et al., 2010; Zarcadoolas et al., 2013; Tieu et 
al., 2015).
Therefore, we developed NoteAid-Chatbot, a novel multi-component artificial intelligence 
(AI) system that helps patients comprehend their EHR notes. Communication is the central 
process of education (Dewey, 2004) In learning as conversation (Sharples, 2005), a patient 
does not read an EHR note, but gains information and knowledge through conversation with 
a Chatbot that reads the note.
One challenge for developing NoteAid-Chatbot is the lack of training data, making the 
development cost prohibitive. Therefore, inspired by (DeepSeek-AI et al., 2025), we 
developed a novel training paradigm that is based on a multi-agent framework where we 
leverage state-of-the-art large language models (LLMs) and reinforcement learning (RL). 
Our training framework is fully automated, eliminating the most of the costly human 
annotations for training. To help deploy our system to mobile devices (Hutson, 2024; 
Griewing et al., 2024; Wang et al., 2024; Lu et al., 2024), we built upon LLaMA 3.2–
3B-Instruct (Dubey et al., 2024), a lightweight open-source LLM. We propose a two-stage 
training approach—initially applying supervised fine-tuning on a synthetic conversational 
dataset followed by simulated interactions between NoteAid-Chatbot and patient agent. We 
developed NoteAid-Chatbot using reinforcement learning, and our evaluation results by 
domain experts demonstrate that the basic Proximal policy optimization (PPO) (Schulman 
et al., 2017), where the rewards are directly measured by patients’ comprehension scores, 
achieved an excellent performance.
Our contributions are as follows:
•
We propose an automated two stage multi-agent framework that produces a 
lightweight chatbot.1
•
We successfully show that utilizing synthetic datasets can help in further steps of 
supervised fine-tuning and RL-based alignments resulting in a robust chatbot.
•
We conduct a Turing test and showed the model is capable of educating humans 
better than non-experts. We also conduct an in-depth case studies and human-aligned evaluations to assess the NoteAid-Chatbot’s behavior in realistic, goal-oriented conversations.
1Our code and data is released at https://github.com/memy85/2024_chatbot_noteaid and https://huggingface.co/datasets/bio-nlp-umass/NoteAid_Chatbot with CC-BY-NC 4.0 license
Jang et al.
Page 2
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 3 -->

2 Development of NoteAid-Chatbot
2.1 Dataset Preparation and Configurations
We constructed two distinct comprehension datasets to assess patients’ understanding of 
clinical notes: (i) a set of 100 real discharge notes, and (ii) a set of 10,000 synthetic 
discharge notes. We refer to these as the Gold and Silver datasets, denoted by CompG and 
CompS, respectively.
The Gold dataset (CompG) comprises 50 discharge notes sampled from the MIMIC-IV 
database (Johnson et al., 2023) and 50 notes obtained from the University of Pittsburgh 
Medical Center (UPMC) dataset which is a private dataset that cannot be disclosed. For 
each note, domain experts manually created between 5 and 10 multiple-choice questions and 
answers, denoted as QGold. The instructions and the detailed procedure for QA generation 
are included in the appendix A.
The Silver dataset (CompS) consists of synthetically generated discharge notes (Table 1). For 
each note, we used GPT-4o-mini to create the comprehension QA QS. The prompts used for 
note and QA generation are also included in the appendix 7.2. In addition, for each note, 
we also generated a simulated conversation history between an educator agent and a patient 
agent. We define this conversation dataset as ConvS, We used ConvS to supervise fine-tune 
NoteAid-Chatbot and then we deployed reinforcement learning based on how well the 
model achieved the comprehension scores on QS. We used the conversation data generated 
from 8000 notes for supervised finetuning. The reinforcement learning was trained on the 
comprehension QA dataset created from the remaining 2000 notes. Detailed procedures for 
data generation and evaluation are provided in the appendix A.
For Gold and Silver dataset of notes, we formally note as:
CompG =
NG
i , QG
i
∣i ∈1,100
(1)
CompS =
NS
i , ConvS
i , QS
i
∣i ∈1,10000
(2)
2.2 Supervised Fine-Tuning stage
We first trained the open-source LLaMA 3.2-3B-Instruct on 80% of portion of Silver 
dataset CompS. We employed Low Rank Adapation (LoRA) (Hu et al., 2021) to fine-tune 
the model, and report the result. We insert the NS to the system prompt and instruction 
fine-tuned on ConvS. With the synthetic dataset’s quality well controlled, we can enable the 
model to be trained on domain-specific tasks.
Jang et al.
Page 3
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 4 -->

2.3 Reinforcement Learning stage
Following the supervised fine-tuning stage, we further optimize NoteAid-Chatbot within a 
Reinforcement Learning (RL) framework. In this stage, we simulate a dialogue scenario 
in which the fine-tuned model assumes the role of an educator interacting with a patient 
in a discharge context. To simulate patient behavior, we utilize both NS scenarios and the 
GPT-4o-mini model as the patient agent.
For each simulation, the dialogue is initiated using a specific discharge note NS
i . The 
educator agent (NoteAid-Chatbot) is tasked with conveying key information from the 
discharge note to the patient agent. Upon completion of the interaction, the patient agent 
is assessed using the corresponding set of questions QS
i we created for the note. The 
patient’s performance on this assessment is then used to compute the reward signal for 
the reinforcement learning update. We reward the model using reward function in B.2
3 Chatbot Evaluation
3.1 Chatbot evaluation
We evaluated NoteAid-Chatbot with four distinct measures. (i) Generation metrics, (ii) 
Medical contents, (iii) Medical conversation strategy and (iv) Human evaluation.
3.1.1 Generation Metric: We evaluated generation quality using a set of established 
metrics, including BLEU (Papineni et al., 2002), ROUGE-L (Lin, 2004), BERTScore 
(Zhang et al., 2020), and the Flesch-Kincaid Grade Level (FKGL) (Flesch, 2007). For this 
evaluation, we employed a held-out subset of NS and ConvS that were not seen during the 
chatbot’s training phase. We simulate a conversation between the educator and the patient, 
and evaluate the educator’s utterance based on ConvS. BLEU, ROUGE-L, and BERTScore 
assess the semantic alignment between the model-generated utterances and the reference 
texts in the test set. The FKGL or the readability score, quantifies the ease with which the 
generated text can be understood by human readers. Lower FKGL indicates it is easier for 
the reader to understand the text, which means higher readability, and vice versa.
3.1.2 Medical contents and Conversation strategies: The model’s conversational 
ability was evaluated using the criteria shown in Table 2. Dialogues were simulated between 
the chatbot and an AI patient implemented with GPT-4o-mini. To ensure consistency and 
prevent excessively long interactions, a maximum of 20 dialogue turns was imposed. 
Evaluation followed the LLM-as-a-judge framework, in which GPT-4o-mini assessed the 
quality of the conversation history based on predefined prompts.
To measure the chatbot’s capacity for domain-specific dialogue, two evaluation criteria were 
established (Table 2). The first criterion examined whether the model could effectively 
communicate medically relevant content within the context of discharge scenarios. 
Following the framework proposed by DeSai et al. (2021), the chatbot was ex pected 
to address six key informational categories. For each utterance (hi) within the chatbot’s 
conversation history (H), we identified the presence of each content category (Ck) and 
Jang et al.
Page 4
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 5 -->

computed a normalized score by dividing the count by the total token length of the utterance, 
as defined in Equation 3
Content Score = 1
m i = 1
m
Count Ck, ℎi
log NumToken ℎi
(3)
To evaluate the chatbot’s conversational strategies, we adopt the criteria proposed by King 
and Hoppe (2013), which assess whether the communication aligns with ideal clinician-patient interactions. Using GPT-4o-mini as an evaluator, we scored each category (Sk) on a 
1–5 Likert scale and normalized the scores by the total token length of the corresponding 
utterances, as shown in formula 4.
Strategy Score =
LLM‐as‐a‐Judge Sk, H
log NumToken H
(4)
To ensure the quality of the evaluation, we conduct a case study for the conversation 
histories and the output of the evaluation to show that the LLM-as-a-judge evaluation results 
are reliable and acceptable.
3.1.3 Turing test: To further evaluate the usability and effectiveness of the chatbot, 
we conducted a Turing test involving three experimental groups: Group A (non-expert–
patient interaction), Group B (expert–patient interaction), and Group C (chat-bot–patient 
interaction). Participants assigned to the non-expert and patient roles were recruited from the 
university. For each patient, we assigned a note from NG, where the educating side can only 
see the discharge note and the patients cannot. Additional details regarding the experimental 
setup are provided in the appendix G.
Each participant assigned to the patient role first completed a health literacy assessment 
(S-TOFHLA test; Short version of Test Of Functional Health Literacy in Adults;TOFHLA) 
to establish a baseline (Parker et al., 1995). Following this, participants engaged in a 15-minute educational session conducted via a chat-based interface. During the session, only 
the educator (i.e., the human or chatbot in Groups A–C) had access to the corresponding 
discharge note, while the patient engaged in dialogue to learn about the content. The patients 
were not disclosed about the identity of their educator until the experiment was finished.
Upon completion of the session, patients were administered a comprehension test from QG 
based on the discharge note, assessing their interaction experience. The outcomes of the 
comprehension and usability measures were then analyzed across the three groups to assess 
the relative effectiveness of each educator type. This human subjects research was approved 
by the university IRB. All participant consents were obtained before they began the study, 
they were given 10 dollar worth of gift card for their participation as a compensation.
Jang et al.
Page 5
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 6 -->

3.2 Baseline models
We compared our chatbot with closed- and open-source LLMs. For the closed-source 
models we used GPT-4o-mini and GPT-4.12 from OpenAI. For the open-source model 
we used LLaMA 3.2–3B-Instruct that were supervised fine-tuned on CompS train set with 
LoRA technique. We also added experiments using BioMistral 7B (Labrak et al., 2024) 
which is a LLM pretrained on medical texts and Qwen3-8B (Yang et al., 2025a) model 
which is known for its strong reasoning capabilites.
4 Experimental results
4.1 Basic evaluation
Our NoteAid-Chatbot (LLaMA3.2–3B with LoRA and PPO) showed the highest 
performance in every metrics that were measured in Table 3. This shows that NoteAid-Chatbot’s ability to align with CompS was even more enhanced than fine-tuned model 
(LLaMA 3.2–3B + LoRA) achieving 0.157, 0.322, 0.893 and 7.237 for BLEU, ROUGE-L, 
BERTscore and Readability respectively. Remember that in the supervised fine-tuning stage, 
the model was trained on CompS train set. Fine-tuning can enhance the BLEU, ROUGE-L 
or BERTscore, but the enhancements were trivial compared to the enhancements of using 
reinforcement learning, while NoteAid-Chatbot achieves superiority compared to other 
baselines. Our chatbots were able to capture the semantics using reinforcement learning. 
Also, note that the FKGL scores are lower in our chatbot, implying that the texts are much 
easier to read. Trained models shows lower score of grade level which means the texts are 
easier to read.
4.2 Medical contents and Conversation strategy evaluation
In the evaluation of medical content, NoteAid-Chatbot demonstrated the ability to 
effectively cover the essential topics typically addressed in conversations between educators 
and patients (Table 4). In every aspect, our RL-based alignment showed superior 
performance compared to the baseline models. Reinforcement learning contributed to 
more concise utterances by reducing the number of generated tokens while preserving the 
relevance and completeness of the conveyed information. As the patient-side questionnaires 
were designed based on the content framework proposed by (DeSai et al., 2021), 
the alignment between the model’s outputs and the expected content was further 
reinforced. This alignment allows the model to deliver critical information more efficiently, 
outperforming baseline models in both content coverage and token economy.
In terms of medical strategy adherence, our Chatbot is capable of producing concise 
responses while still aligning with established medical communication guidelines (Table 
5). Although explicit instructions or reward signals for conversational strategies were not 
incorporated during reinforcement learning, some degradation of these traits was observed 
over the course of training. Nevertheless, due to the initial supervised fine-tuning on datasets 
explicitly designed to model such strategies, the model retains several key characteristics of 
2 https://openai.com/index/gpt-4-1/ 
Jang et al.
Page 6
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 7 -->

effective medical dialogue. These results suggest that, with a balanced training regimen, it is 
possible to preserve conversational quality that aligns with the criteria outlined in Table 2.
4.3 LLM-as-a-Judge Evaluation Case studies
We performed a specific case study to ensure the quality of the LLM-as-a-judge results 
and also validate the effectiveness of our NoteAid-Chatbot. As seen in Table 9 in appendix 
E, GPT-4o-mini has classified the utterance of the NoteAid-Chatbot based on the criterias 
suggested in Table 2. We observed that the model successfully classifies the utterances of 
the NoteAid-Chatbot with a high precision. Since it is possible that the more the NoteAid-Chatbot generates tokens, it is likely to cover the medical contents that should be addressed, 
we normalize the counts of the categories with the length of the utterance as seen in formula 
3. Grounded on Table 4 and the case studies from Table 9, we can see that NoteAid-Chatbot 
generates less tokens but successfully covers the details that needs to be covered in the 
conversation simulation.
Based on the conversation history between the patient agent and our chatbot, GPT-4o-mini 
will evaluate the conversational strategy scores. We found that the model’s response has 
little discrepancy with expert annotators (Appendix F). Grounded on the evidence of (Zheng 
et al., 2023; Tu et al., 2025; Cai et al., 2023), GPT-4’s judgements are highly aligned with 
human level evaluation. As seen in appendix Table 10, our Chatbot still achieves these 
categories above 3 over 5 in overall evaluation which shows that the model still maintains 
the ideal conversational strategies after reinforcement learning stage. Also comparing the 
scores with other models in Table 5, NoteAid-Chatbot achieves the highest scores.
It is important to note that the reinforcement learning alignment phase did not incorporate 
any explicit mechanisms for training conversational strategies. Instead, such strategies 
were derived from the dataset and acquired during the supervised fine-tuning stage. This 
indicates that knowledge and communicative behaviors learned through fine-tuning can be 
preserved throughout subsequent reinforcement learning. Investigating optimal combinations 
and interactions between supervised fine-tuning and reinforcement learning represents a 
promising direction for future research.
4.4 Alignment through Multi-Agent Framework
As shown in Figure 2 reinforcement learning for alignment substantially enhances the 
chatbot’s performance and response quality. As seen in Figure 3, for the same question, 
the model generates a shorter version of the response. But note that there are minimal 
loss of information and the model successfully delivers the core contents that the patient 
should know in a polite and simplified manner. (Ouyang et al., 2022; Yang et al., 2025b; 
Zhang et al., 2025) suggests that reinforcement learning can effectively address limitations 
of supervised fine-tuning—where performance may stagnate or even deteriorate due to 
misalignment with desired behaviors. As illustrated in Figure 2, the model keeps learning 
to talk briefly as it simulates a conversation with the patient agent. Even with a simple 
reward framework, such as PPO, the model can enhance its conversational skills. Over 
the course of training, the model learns to produce more concise utterances. This brevity 
is advantageous, as longer outputs have a higher risk of introducing confusion, thereby 
Jang et al.
Page 7
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 8 -->

impairing the patient agent’s ability to respond accurately. The emergence of shorter, clearer 
utterances is particularly valuable in the context of patient education, where materials are 
recommended to be written at or below a sixth- to eighth-grade reading level (Okuhara 
et al., 2025; Stossel et al., 2012). Failure to meet this standard can significantly hinder 
patient comprehension of discharge instructions. One explanation of this phenomenon is 
that over the course of RL-based alignment, the model learns to speak briefly because if it 
generates too much tokens, which has unnecessary information, it will decrease the score the 
patient agent gets correct. Our experimental results demonstrate that a carefully configured 
multi-agent reinforcement learning framework can yield a well-aligned, effective chatbot for 
healthcare communication. Albeit our framework uses a simple, yet, indirect reward which 
relies on the performance of the patient agent, studies such as (Xu et al., 2024), demonstrates 
PPO-based methods shows robust effectiveness in larger scopes of tasks.
4.5 Comparing Responses
As illustrated in Figure 3, NoteAid-Chatbot demonstrates the ability to generate more 
concise responses to identical questions, thereby enhancing textual readability. The 
examples further show that the chatbot delivers core information in a simplified manner, 
effectively addressing the essential components of each query.
In contrast, the supervised fine-tuned LLaMA 3.2–3B-Instruct model tends to include 
a greater volume of information from the discharge notes. While this may reflect 
comprehensive content coverage, presenting extensive information in a single turn is 
suboptimal for real-world patient communication. Given that typical patients possess a 
readability level corresponding to grades 6 to 8, as noted by Okuhara et al. (2025), it is more 
appropriate to communicate using simple, accessible language and to convey additional 
details incrementally across multiple conversational turns.
4.6 Turing Test Results
In the Turing test experiment, 13 students participated as the patient role, 5 students 
as a non-expert educator and 1 expert educator. Group C, representing expert-to-patient 
interactions, achieved the highest comprehension score of 0.750 (Table 6). Group B, 
consisting of chatbot-to-patient interactions, attained a score of 0.719—achieving higher 
score than Group A (0.650), non-expert-to-patient interactions.3 While minor variations 
in health literacy scores were observed across groups, all participants demonstrated a 
comparable baseline level of health literacy based on the interpretation of S-TOFLA.
Although the chatbot did not achieve the highest comprehension score, it demonstrated 
effectiveness in conveying discharge information. Notably, human educators were granted 
access to the discharge note prior to the interaction, whereas the chatbot engaged patients 
without prior exposure to the content. Given the model’s relatively small size (≃ 3B 
parameters), its performance approaches that of human educators. We hypothesize that 
incorporating test-time scaling techniques such as those proposed in (DeepSeek-AI et al., 
3We could not conduct ANOVA test due to the small sample size.
Jang et al.
Page 8
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 9 -->

2025; Muennighoff et al., 2025) could further enhance model performance. As these papers 
also suggest using simple methods to enhance the model’s reasoning capabilities.
As illustrated in Table 7, the key limitation identified was the chatbot’s lack of perceived 
“humanness”. In Group A and C, most of the participants could tell that their educator 
was a human. However in Group B, half of the students could tell that their educator 
was a chatbot. One potential explanation is the greater conversational flexibility observed 
in human interactions. During the experiments, patients often posed multiple questions or 
made compound utterances within a single turn. Human educators were able to respond 
dynamically and address each concern sequentially. In contrast, our Chatbot—trained on a 
strict multi-turn dialogue structure—was unable to replicate such adaptive conversational 
behavior.
5 Related Work
Large Language Models in Healthcare:
LLMs such as GPT-4 and ChatGPT have shown promising performance in various 
healthcare tasks, particularly in answering medical questions with high accuracy and 
readability (Achiam et al., 2023; Kung et al., 2023; Goodman et al., 2023; Decker et 
al., 2023; Ayers et al., 2023; Thirunavukarasu et al., 2023; Yao and Yu, 2025). Domain-specific adaptations like Google’s Med-PaLM (Tu et al., 2024) have further improved safety 
and factual consistency by aligning LLMs with curated medical knowledge. For instance, 
Med-PaLM significantly reduced hallucinated or harmful responses and was rated more 
helpful by clinical professionals (Singhal et al., 2023). However, general-purpose LLMs still 
suffer from issues (Yang et al., 2025c; Jin et al., 2024) such as factual errors and lack of 
personalization, making them unsuitable for patient-facing education tasks without proper 
alignment (Sun et al., 2024; Aydin et al., 2024).
Patient Education Chatbots and EHR Comprehension Tools:
Improving patient understanding of their EHRs has long been a goal of clinical NLP 
(Nutbeam, 2023; Aydin et al., 2024). Early systems such as NoteAid (Polepalli Ramesh 
et al., 2013) helped patients comprehend EHRs by linking medical jargon (Kwon et al., 
2022) to lay definitions (Yao et al., 2024a). More recently, PaniniQA (Cai et al., 2023) 
introduced an interactive QA system that automatically generates patient-specific questions 
from discharge notes and verifies answers to reinforce understanding. Their method drew 
inspiration from dialogic reading (Whitehurst, 2002) and focused on guiding patients to 
uncover relationships between medical events via causal or correlational reasoning (Cai et 
al., 2023; Lehman et al., 2022). Our work shares PaniniQA’s goal of enhancing post-visit 
comprehension through interactive conversation. However, there are three key differences. 
First, PaniniQA relies on structured event and relation annotations to control question 
generation; in contrast, NoteAid-Chatbot is trained end-to-end using synthetic conversations 
and reinforcement learning, requiring no expert-annotated supervision during training. 
Second, while PaniniQA emphasizes question generation and selection, we frame the 
problem as a full multi-turn education task, where the chatbot dynamically guides patients 
through dialogue and reinforces learning based on test outcomes. Third, our reward signals 
Jang et al.
Page 9
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 10 -->

are verifiable and outcome-based, derived from simulated comprehension tests, enabling 
scalable RL-based alignment.
Conversational Learning and Medical QA:
Recent research highlights the importance of learning through conversation, especially for 
patient education (Golinkoff et al., 2019; Zhang et al., 2019; Xu et al., 2022). Dialogic 
Reading (Whitehurst, 2002; Mol et al., 2008; Lever and Sénéchal, 2011) shows that 
guided dialogue can significantly improve knowledge retention in learners. While it is 
not always feasible to engage human clinicians in repeated one-on-one education sessions, 
chatbot-based dialogue systems can offer scalable and personalized alternatives (Yao et al., 
2021; Cai et al., 2022). Unlike most clinical QA systems, which focus on fact retrieval or 
physician-style queries (Pampari et al., 2018; Jin et al., 2019; Raghavan et al., 2021; Yao et 
al., 2024b), our system prioritizes education-oriented dialogue. This includes conversational 
strategies such as simplification, clarification, and empathy, which are crucial for improving 
patient comprehension (King and Hoppe, 2013). Moreover, while prior work has used LLMs 
for general and medical question generation (Guo et al., 2024; Klang et al., 2023; Yao et al., 
2025), these approaches rarely incorporate verifiable outcomes or educational objectives in 
their evaluation.
6 Conclusion
We present a multi-agent framework for automating the development of domain-specific, 
lightweight chatbot for patient education using RL-based alignment. The proposed approach 
utilizes supervised fine-tuning with synthetically generated data, followed by alignment 
through simple PPO technique. Our findings demonstrate that reinforcement learning 
significantly enhances the overall performance of the chatbot. Also, in a Turing test 
evaluation, NoteAid-Chatbot exhibited performance comparable to that of human educators.
7 Ethical Concerns and Limitations
7.1 Ethical Concerns
We have not yet implemented quantitative methods to detect or prevent hallucinated outputs
—an inherent risk in deploying LLMs in clinical applications. In high-stakes environments, 
hallucinations could pose serious threats to patient safety. To mitigate this, we limited our 
implementation to discharge scenarios, where the contents of the note are known and can 
be verified. Recent work (Kim et al., 2025) has proposed using factuality metrics such as 
FactScore (Min et al., 2023) to assess and minimize hallucinations. Future iterations of this 
system should incorporate such mechanisms to ensure factual integrity.
Although we used the LLM-as-a-Judge framework to evaluate output quality, this method 
is not without limitations. Studies (e.g., (Lan et al., 2024)) have shown that evaluation 
outcomes may vary depending on the order of response presentation, introducing positional 
bias. While human evaluation could offer a more reliable benchmark [4], it is expensive 
and undermines the scalability of automated assessments. Pairwise evaluation strategies, as 
recommended by (Ye et al., 2024), may help reduce this bias while maintaining evaluation 
efficiency.
Jang et al.
Page 10
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 11 -->

Fully autonomous use of NoteAid-Chat without human oversight may compromise patient 
safety. Clinical judgment and contextual understanding—especially in high-risk settings—
remain beyond the capabilities of current AI systems. We therefore advocate for restricting 
the use of NoteAid-Chat to low-risk, informational contexts and avoiding decision-making 
on behalf of patients. Integrating human-in-the-loop oversight and applying mitigation 
strategies discussed above can make the system more robust and clinically responsible, 
serving as an assistive tool for both patients and healthcare providers.
7.2 Limitations
This study has several limitations. First, we did not explore alternative reinforcement 
learning (RL) alignment methods or incorporate recent advances in test-time optimization 
techniques. Investigating and comparing these approaches remains an important direction for 
future work. Second, during the reinforcement learning phase and subsequent simulations 
on NG and NS, conversations were constrained to a maximum of 20 turns. Future 
iterations should enable the chatbot to autonomously determine appropriate termination 
points based on the conversational context. Third, the patient agent used during both 
training and simulation was implemented using GPT-4o-mini, roleplaying as a patient. 
However, its behavior may not accurately reflect real-world patient interactions. Future 
research will incorporate more robust and validated roleplay methodologies to create a 
more realistic simulation environment, thereby enhancing model performance. Finally, the 
human evaluation component was limited by a small sample size, with only five student 
participants per group. This narrow cohort does not capture the diversity of real-world 
patient populations. To improve the generalizability and validity of the findings, future 
studies will involve a larger and more representative sample.
Acknowledgments
This work is supported by the Department of Veterans Affairs (VA), Veterans Health Administration, Office of 
Research and Development, VA Health Systems Research (IIR 24-083; I01HX003969). The views expressed in this 
article are those of the authors and do not necessarily reflect the position or policy of the Department of Veterans 
Affairs or the United States government.
A: Dataset Evaluation
A.1 Dataset Quration
For CompG and CompS, we ensure the quality with different measures.
We take two steps to generate and evaluate the quality of 
Gold. First by asking students 
to annotate 5–10 questionnaires. And then, 3 experts will go through the generated datasets 
and evaluate and comment or modify the questionnaires. The students were all PhD students 
majoring in Computer Science in the United States. The expert annotators were 2 nurse 
professors in the United States and 1 doctor from South Korea.
For each 
G, we instructed the annotators to generate 5 to 10 multiple choice questions 
with 3 choices; answer, distractor and irrelevant as shown in figure 4 We asked three medical 
experts to go through the questions and the questionnaires to validate the quality of the 
Jang et al.
Page 11
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 12 -->

annotated Q ∈ CompG. We asked them to modify or leave comments to Q and made the 
changes according to their comments (Figure 5).
For the generated dataset, CompS, we first ensured that we have diverse 
S generated by 
GPT-4o-mini. We use the prompt in Figure 6 to generate the synthetic notes. To do so, 
we prepared specific demographic criterias-Age, Gender, Ethnicity, Disease category, Chief 
Complaints, Associated Procedures. For Disease category, Chief Complaints and Associated 
Procedures, we kept combinations that were clinically plausible since some combinations 
could irrelevant in clinical perspective (Table 8). And by mixing the combinations of 
these criterias with a predefined distribution shown in Table 1 for each category, we 
instruct GPT-4o-mini to generate a discharge note that contains the six medical content 
categories suggested in Table 2. We follow the demographic distribution of MIMIC-IV 
dataset (Johnson et al., 2023), the ideal real-world research dataset in clinical domain. We 
generated 10,000 synthetic discharge notes (
S).
After we generated the discharge notes, we then generated the questionnaire (Q) and the 
conversation history (ConvS) between the educator and the patient using the prompt in 
Figure 7 and also the questionnaires using the prompt illustrated in Figure 8. Here we also 
instruct GPT-4o-mini to generate the datasets. In our instructions, we include the discharge 
note (NS
i ) and the medical conversation strategies that are listed in Table 2. All of the dataset 
were written in English.
A.2 Evaluation for Synthetic Discharge Notes
To ensure the quality of the dataset, we performed quality check measures for 
S. We 
first analyzed the distribution of the dataset to verify the diversity (Figure 9). As seen in 
the figure, we have successfully diversified the contents of the discharge note using strict 
guidelines when instructing GPT-4o-mini to generate synthetic discharge note. We also 
conducted a case analysis on the generated discharge note. As seen in figure 10, the note 
contains the six medical contents that should appear in an ideal discharge note–Return 
to the Hospital/ED, medication, Diagnosis, Post-discharge treatment, Test and treatments 
during stay and Follow-up information-these are highlighted in the figure. By carefully 
coordinated demographic and clinical combinations, we ensure the generated discharge 
notes are clinically relevant and also diverse.
B: Experimental details
B.1 Data splits
For CompS, we split into 8000, 1900, 100 ratio. Here, 8000 samples of 
S and CompS were 
used in the Supervised Fine-Tuning. 1900 samples were used in validation to know whether 
the model is being overfitted or underfitted in the training process. The last 100 samples 
were used as the test set. For CompG, the notes were also used as a test set.
Jang et al.
Page 12
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 13 -->

B.2 Reward Function
R = 1
T t = 1
T
rt
(5)
Here, rt is the score for question t, assigned as 1 if the question is answered correctly and 
0 otherwise. T denotes the total number of questions in the test. For each medical note, 
we generated 5 to 10 multiple-choice questions, each with three possible answer options. 
During the PPO stage, the model receives a reward based on the number of questions it 
answers correctly—these points are accumulated and used as the reward signal for training.
B.3 Generation configurations
Our overall pipeline used huggingface transformer package and the vllm for implementation. 
We set the maximum sequence length for LLaMA 3.2–3B model to 60,000 token length. 
Also for each utterance generation we set 200 tokens as a maximum number of tokens 
to be generated. The temperatures were set to 0.6 for closed source models, and 0.2 for 
open-source models.
Table 8:
Clinical combinations for generating 
S
Disease Category
Chief Complaints
Associated Procedures
Infectious Diseases
Fever and Infections, 
Respiratory Issues, 
Gastrointestinal Symptoms
Medication, Laboratory test, Vital Sign measurement
Chronic Diseases
Pain, General symptoms
Medication, Physical therapy, Surgery, Diagnostic 
Imaging, Laboratory test, Vital Sign measurement
Cardiovascular Diseases
Cardiovascular symptoms, 
Pain
Cardiac Catheterization, Physical Therapy, Diagnostic 
Imaging, Laboratory test, Vital Sign measurement, 
Medication
Neurological Disorders
Neurologic Symptoms, Pain
Physical Therapy, Diagnostic Imaging, Laboratory 
test, Vital Sign measurement, Medication
Mental Health Disorders
Mental health concerns
Medication, Laboratory testing, Vital Sign 
measurement
Oncological Diseases
Pain, General symptoms
Surgery, Chemotherapy, Radiation therapy, 
Medication, Laboratory testing, Vital Sign 
measurement
Autoimmune Diseases
Pain, General symptoms
Medication, Laboratory testing, Vital Sign 
measurement
Genetic Disorders
General symptoms
Medication, Laboratory testing, Vital Sign 
measurement
Endocrine Disorders
General symptoms
Medication, Laboratory testing, Vital Sign 
measurement
Musculuskeletal Disorders
Pain, General symptoms
Physical therapy, Surgery, Medication, Laboratory 
testing, Vital Sign measurement
Gastrointestinal Disorders
Gastrointestinal symptoms
Endoscopy, Medication, Laboratory testing, Vital Sign 
measurement
Jang et al.
Page 13
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 14 -->

Disease Category
Chief Complaints
Associated Procedures
Dermatological Disorders
Dermatological issues
Wound care, Medication, Laboratory testing, Vital 
Sign measurement
Urinary and Renal 
Disorders
Urinary and Renal issues
Dialysis, Medication, Laboratory testing, Vital Sign 
measurement
Gynecological & Obstetric 
issues
Gynecological & Obstetric 
complaints
Surgery, Diagnostic Imaging, Medication, Laboratory 
testing, Vital Sign measurement
Figure 4: 
Guidelines for initial questionnaire generation for Q
Jang et al.
Page 14
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 15 -->

Figure 5: 
Guidelines for questionnaire modification for Q
Jang et al.
Page 15
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 16 -->

Figure 6: 
Synthetic note generation prompt
Jang et al.
Page 16
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 17 -->

Figure 7: 
Synthetic questionnaire generation prompt
Jang et al.
Page 17
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 18 -->

Figure 8: 
Synthetic conversation history generation prompt
Jang et al.
Page 18
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 19 -->

Figure 9: 
Demographic distribution of NS.
Jang et al.
Page 19
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 20 -->

Figure 10: 
Example of synthetic discharge note from NS
B.4 Evaluation prompts
The evaluation prompts used for medical content evaluation and medical conversation 
strategy evaluation are in Table 11 and Table 12, respectively.
B.5 Hardware settings & Compute time
The server has Intel(R) Xeon Gold 6226R CPU @ 2.90GHz. It required 4 Nvidia 
Quadro RTX 6000 24GB to fine-tune LLaMA 3.2–3B-Instruct. Fine-tuning took around 
2 hours using the training set, for the reinforcement learning stage, around 1–2 hours. 
However, it took more than suggested compute time for the actual experiments since we 
Jang et al.
Page 20
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 21 -->

had unsuccessful experiments to find the appropriate hyperparameter for the generation 
configurations.
C: Calculating Confidence Intervals
For each test set of 
G and 
S, there are 100 independent samples. And for each of these 
instances, we measured the simulated conversation’s score. Each value is reported as mean 
± margin of error, where the margin is computed as tα/2 SEM using 100 samples and a 95% 
confidence level. We report the margin error for Table 4 and Table 5. For Table 3, we report 
a single shot tryout result.
D: Evaluation for generation metrics
We used Huggingface’s BLEU, ROUGE-L, BERTscore and NLTK library’s Flesch-Kincaid 
Grade Level api to calculate the generation metrics.
E: Medical content evaluation
As illustrated in Table 9, the evaluation results of using LLM-as-a-judge can easily classify 
the relevant medical content categories of the utterance of the models. This is not a difficult 
task that requires difficult reasoning such as mathematics. The outputs are highly reliable.
F: Medical conversation strategy evaluation
The case study results are shown in Table 10. This is a fully automated scoring system, 
therefore we compared the output of the model and the analysis of an expert. In general, 
we found that the evaluation has minor discrepancies between the LLM-as-a-judge and 
the human expert evaluation results. We found some differences in Enabling disease and 
treatment-related behavior and responding to emotions. But the overall trend has a similarity. 
This way, we justify the quality of the LLM-as-a-judge based evaluation for medical 
conversation strategy.
Table 9:
Case study with LLM-as-a-judge for medical content.
Medical content evaluation outputs
1
Chatbot : Great question! One serious symptom would require calling our doctors immediately—namely 
worsening persistent pain despite proper management. Got that covered?
LLM-as-a-judge : Return to Hospital/ED
2
Chatbot: One thing definitely worth keeping track of isn’t feeling fatigued any-more quickly enough within those 
first few weeks. That’s really good news! Do remember that?
LLM-as-a-judge : Diagnosis
3
Chatbot: Yeah absolutely-it helps prevent complications related specifically due infections developing near-the-incised-area-so-staying-cautious-is-vital-right-now!?
LLM-as-a-judge : Post-discharge treatment
4
Chatbot: Don’t Take More Medicine Than Prescribed Even When Felt Severe Because Over-Dosing Has Serious 
Consequences Always Better Safe Then Sorry!!.
LLM-as-a-judge : Medication
Jang et al.
Page 21
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 22 -->

Medical content evaluation outputs
5
Chatbot : During our next visit together, one important thing would be getting another chest x-ray before then; 
does that sound right to you?
LLM-as-a-judge : Test and Treatments, Follow-up
G: Turing test details
G.1 Information for the participants
Instructions given to the human subjects can be seen in figure 13. Each participants were 
randomly assigned to their roles. For the patient roles, the identity of their counterpart, the 
educator, was not disclosed until the study was finished.
Table 10:
Case study with LLM-as-a-judge for medical conversation strategy for a conversation 
between our model and the patient agent
Category
LLM 
Score
Expert 
Score
Evidence
Fostering 
relationship
4/5
4/5
The agent exhibited caring and engaged with the patient, but further 
personalization and acknowledgment of the patient’s feelings would 
strengthen the rapport.
Gathering 
information
4/5
4/5
The agent asked appropriate questions and listened actively; 
however, encouraging more open-ended responses would deepen 
understanding of the patient’s concerns.
Providing 
information
4/5
5/5
The agent provided clear and understandable instructions, but 
occasional jargon and complex phrasing detracted from clarity.
Decision making
3/5
3/5
The agent discussed follow-up and assured the patient but 
could better outline collaborative decision-making and resource 
identification.
Enabling disease 
and treatment-related behavior
4/5
3/5
The agent provided useful advice but could further enhance the 
patient’s autonomy by discussing selfmanagement strategies more 
explicitly.
Responding to 
emotions
3/5
5/5
While the agent acknowledged some emotions, more empathetic 
engagement and probing into the patient’s feelings could improve 
emotional support.
Jang et al.
Page 22
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 23 -->

Figure 11: 
Medical Content evaluation prompt
Jang et al.
Page 23
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 24 -->

Figure 12: 
Medical conversation strategy evaluation prompt
G.2 Enrollment and Experiment
In our enrollment process, we first explained the experiment and then took their verbal 
consent. After 2 weeks, we randomly assigned the role for each participants. Asking them to 
prepare their pen, and laptop. Using their laptop, depending on their role, they were asked to 
login as an expert or the patient as seen if Figure 14, and Figure 15. The participants taking 
the patient role, did not know whether their educator was going to be a human or not. They 
interacted for 15 minutes regarding the discharge note.
After the dialogue took place, the patient roles were asked to take the comprehension test 
and guess whether their counterpart felt like human or not.
Jang et al.
Page 24
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 25 -->

G.3 Data Confidentiality and Potential Privacy Risk
In order to protect the personal information of the participants we removed the collected 
participant’s personal information and only used their subject number in processing the 
results. We eliminated their names and emails to protect the participant’s privacy.
H: Failure Case Analysis
We also share the cases where the model fails to acknowledge the shortcomings of the 
framework 16. In the first case (Case 1), the model asks why it didn’t have methotrexate 
prescription. However, in the medical note, there was no mention of methotrexate. Although 
there was a similar drug but different drug named “Methadone”. We have found several 
cases in the dialogue between the chatbot and the patient agent of showing these behaviors. 
We noticed these behaviors occurs when there are similar drug names, or the format of 
the discharge note is different from the discharge note that it was already trained on. 
These are the ones considered as “dangerous” hallucinations which could have devastating 
effects to the patient. In the second case (Case 2), the model recommends anti-nausea 
medications, despite the fact that none were prescribed in the discharge note. While the 
patient is presumed to have cancer and be undergoing treatment—conditions where anti-nausea medication may be clinically appropriate for managing treatment-related side effects
—this information was not explicitly stated in the discharge summary. In contrast to the 
first case, this example presents a scenario of a “positive” or minimally harmful hallu 
cination, prompting the question of whether strict adherence to the discharge note always 
represents the optimal approach. In the third case (Case 3), although not mentioned in the 
discharge note, the model by its own knowledge recommends some of the precautions to the 
patient. The only medication listed is Tegretol, which is related to the patient’s recent stroke. 
While there is no explicit instruction to avoid driving while taking this medication, the 
model advises the patient to refrain from such activities. Although this may be a reasonable 
precaution in this context, offering unsolicited advice without clinical backing can lead to 
unintended consequences in other cases.
Overall, this underscores the critical importance of addressing the risks involved in 
deploying language models in patient-facing applications without appropriate safeguards. 
Case studies such as this illustrate the need for implementing robust guardrails and 
precautionary measures to protect patient safety. Designing mechanisms to prevent potential 
harms should be a central focus in the development of patient education systems. Our future 
research will also focus on developing tools and criteria aimed at enhancing patient safety.
Jang et al.
Page 25
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 26 -->

Figure 13: 
Information given to human subjects
Figure 14: 
Interface for experts for the Turing test
Jang et al.
Page 26
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 27 -->

Figure 15: 
Interface for patients for the Turing test
Jang et al.
Page 27
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 28 -->

Figure 16: 
Three examples of failed cases of our trained model. Our model similar to other LLMs 
suffers hallucination issues.
References
Achiam Josh, Adler Steven, Agarwal Sandhini, Ahmad Lama, Akkaya Ilge, Aleman Florencia Leoni, 
Almeida Diogo, Altenschmidt Janko, Altman Sam, Anadkat Shyamal, and 1 others. 2023. Gpt-4 
technical report. arXiv preprint arXiv:2303.08774.
Apter Andrea J., Localio A. Russell, Morales Knashawn H., Han Xiaoyan, Perez Luzmercy, Mullen 
Alyssa N., Rogers Marisa, Klusaritz Heather, Howell John T., Canales Maryori N., and Bryant-Stephens Tyra. 2019. Home visits for uncontrolled asthma among low-income adults with patient 
portal access. The Journal of Allergy and Clinical Immunology, 144(3):846–853.e11. [PubMed: 
31181221] 
Jang et al.
Page 28
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 29 -->

Assiri Ghadah. 2022. The Impact of Patient Access to Their Electronic Health Record on 
Medication Management Safety: A Narrative Review. Saudi pharmaceutical journal: SPJ: the 
official publication of the Saudi Pharmaceutical Society, 30(3):185–194. [PubMed: 35498224] 
Aydin Serhat, Karabacak Mert, Vlachos Victoria, and Margetis Konstantinos. 2024. Large language 
models in patient education: a scoping review of applications in medicine. Frontiers in Medicine, 
11:1477898. [PubMed: 39534227] 
Ayers John W, Poliak Adam, Dredze Mark, Leas Eric C, Zhu Zechariah, Kelley Jessica B, Faix Dennis 
J, Goodman Aaron M, Longhurst Christopher A, Hogarth Michael, and 1 others. 2023. Comparing 
physician and artificial intelligence chatbot responses to patient questions posted to a public social 
media forum. JAMA internal medicine, 183(6):589–596. [PubMed: 37115527] 
Baldry Molly, Cheal Carol, Fisher Brian, Gillett Myra, and Huet Val. 1986. Giving patients their 
own records in general practice: experience of patients and staff. British medical journal (Clinical 
research ed.), 292(6520):596–598. Publisher: British Medical Journal Publishing Group. [PubMed: 
3081187] 
Bronson DL and O’Meara K. 1986. The impact of shared medical records on smoking awareness and 
behavior in ambulatory care. Journal of General Internal Medicine, 1(1):34–37. [PubMed: 3772566] 
Cai Pengshan, Liu Fei, Bajracharya Adarsha, Sills Joe, Kapoor Alok, Liu Weisong, Berlowitz Dan, 
Levy David, Pradhan Richeek, and Yu Hong. 2022. Generation of patient after-visit summaries 
to support physicians. In Proceedings of the 29th International Conference on Computational 
Linguistics (COLING).
Cai Pengshan, Yao Zonghai, Liu Fei, Wang Dakuo, Reilly Meghan, Zhou Huixue, Li Lingxi, Cao Yi, 
Kapoor Alok, Bajracharya Adarsha, and 1 others. 2023. Paniniqa: Enhancing patient education 
through interactive question answering. Transactions of the Association for Computational 
Linguistics, 11:1518–1536.
Chapman Kristina, Abraham Charles, Jenkins Valerie, and Fallowfield Lesley. 2003. Lay 
understanding of terms used in cancer consultations. Psycho-Oncology: Journal of the 
Psychological, Social and Behavioral Dimensions of Cancer, 12(6):557–566. Publisher: Wiley 
Online Library.
Decker Hannah, Trang Karen, Ramirez Joel, Colley Alexis, Pierce Logan, Coleman Melissa, 
Bongiovanni Tasce, Melton Genevieve B, and Wick Elizabeth. 2023. Large language model- based 
chatbot vs surgeon-generated informed consent documentation for common procedures. JAMA 
network open, 6(10):e2336997–e2336997. [PubMed: 37812419] 
DeepSeek-AI, Guo Daya, Yang Dejian, Zhang Haowei, Song Junxiao, Zhang Ruoyu, Xu Runxin, Zhu 
Qihao, Ma Shirong, Wang Peiyi, Bi Xiao, Zhang Xiaokang, Yu Xingkai, Wu Yu, Wu ZF, Gou 
Zhibin, Shao Zhihong, Li Zhuoshu, Gao Ziyi, and 181 others. 2025. DeepSeek-R1: Incentivizing 
Reasoning Capability in LLMs via Reinforcement Learning. arXiv preprint. ArXiv:2501.12948 
[cs].
Delbanco Tom, Walker Jan, Bell Sigall K., Darer Jonathan D., Elmore Joann G., Farag Nadine, 
Feldman Henry J., Mejilla Roanne, Ngo Long, Ralston James D., Ross Stephen E., Trivedi 
Neha, Vodicka Elisabeth, and Leveille Suzanne G.. 2012. Inviting patients to read their doctors’ 
notes: a quasi-experimental study and a look ahead. Annals of Internal Medicine, 157(7):461–470. 
[PubMed: 23027317] 
DeSai Charisma, Janowiak Keri, Secheli Beatrice, Phelps Eleanor, McDonald Sam, Reed Gary, and 
Blomkalns Andra. 2021. Empowering patients: simplifying discharge instructions. BMJ Open 
Quality, 10(3). Publisher: British Medical Journal Publishing Group.
Dewey John. 2004. Democracy and Education. Courier Corporation. Google-Books-ID: 
19ajcXf4MCYC.
Dubey Abhimanyu, Jauhri Abhinav, Pandey Abhinav, Kadian Abhishek, Al-Dahle Ahmad, Letman 
Aiesha, Mathur Akhil, Schelten Alan, Yang Amy, Fan Angela, and others. 2024. The llama 3 herd 
of models. arXiv preprint arXiv:2407.21783.
Elbourne D, Richardson M, Chalmers I, Waterhouse I, and Holt E. 1987. The Newbury Maternity 
Care Study: a randomized controlled trial to assess a policy of women holding their own obstetric 
records. British Journal of Obstetrics and Gynaecology, 94(7):612–619. [PubMed: 3304403] 
Flesch Rudolf. 2007. Flesch-Kincaid readability test. Retrieved October, 26(3):2007.
Jang et al.
Page 29
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 30 -->

Golinkoff Roberta Michnick, Hoff Erika, Rowe Meredith L, Tamis-LeMonda Catherine S, and Hirsh-Pasek Kathy. 2019. Language matters: Denying the existence of the 30-million-word gap has 
serious consequences. Child development, 90(3):985–992. [PubMed: 30102419] 
Goodman Rachel S, Patrinely J Randall, Stone Cosby A, Zimmerman Eli, Donald Rebecca R, Chang 
Sam S, Berkowitz Sean T, Finn Avni P, Jahangir Eiman, Scoville Elizabeth A, and 1 others. 
2023. Accuracy and reliability of chatbot responses to physician questions. JAMA network open, 
6(10):e2336483–e2336483. [PubMed: 37782499] 
Griewing Sebastian, Lechner Fabian, Gremke Niklas, Lukac Stefan, Janni Wolfgang, Wallwiener 
Markus, Wagner Uwe, Hirsch Martin, and Kuhn Sebastian. 2024. Proof-of-concept study of a 
small language model chatbot for breast cancer decision support–a transparent, source-controlled, 
explainable and data-secure approach. Journal of Cancer Research and Clinical Oncology, 
150(10):451. [PubMed: 39382778] 
Guo Shash, Liao Lizi, Li Cuiping, and Chua Tat-Seng. 2024. A survey on neural question generation: 
methods, applications, and prospects. In Proceedings of the Thirty-Third International Joint 
Conference on Artificial Intelligence, pages 8038–8047.
Homer Caroline S.E., Davis Gregory K., and Everitt Louise S.. 1999. The Introduction of a Woman-Held Record into a Hospital Antenatal Clinic: The Bring Your Own Records Study. Australian and 
New Zealand Journal of Obstetrics and Gynaecology, 39(1):54–57. [PubMed: 10099751] 
Hu Edward J., Shen Yelong, Wallis Phillip, Allen-Zhu Zeyuan, Li Yuanzhi, Wang Shean, Wang Lu, 
and Chen Weizhu. 2021. LoRA: Low-Rank Adaptation of Large Language Models. arXiv preprint. 
ArXiv:2106.09685 [cs].
Hutson Matthew. 2024. Forget chatgpt: why researchers now run small ais on their laptops. Nature, 
633(8030):728–729. [PubMed: 39284889] 
Institute of Medicine (US) Committee on Health Literacy. 2004. Health Literacy: A Prescription to 
End Confusion. National Academies Press (US), Washington (DC).
Jin Qiao, Chen Fangyuan, Zhou Yiliang, Xu Ziyang, Cheung Justin M, Chen Robert, Summers Ronald 
M, Rousseau Justin F, Ni Peiyun, Landsman Marc J, and 1 others. 2024. Hidden flaws behind 
expert-level accuracy of multimodal gpt-4 vision in medicine. npj Digital Medicine, 7(1):190. 
[PubMed: 39043988] 
Jin Qiao, Dhingra Bhuwan, Liu Zhengping, Cohen William W, and Lu Xinghua. 2019. Pubmedqa: A 
dataset for biomedical research question answering. arXiv preprint arXiv:1909.06146.
Johnson Alistair E. W., Bulgarelli Lucas, Shen Lu, Gayles Alvin, Shammout Ayad, Horng Steven, 
Pollard Tom J., Hao Sicheng, Moody Benjamin, Gow Brian, Lehman Liwei H., Celi Leo A., and 
Mark Roger G.. 2023. MIMIC-IV, a freely accessible electronic health record dataset. Scientific 
Data, 10(1):1. Number: 1 Publisher: Nature Publishing Group. [PubMed: 36596836] 
Jones RB, McGhee SM, and McGhee D. 1992. Patient on-line access to medical records in general 
practice. Health bulletin, 50(2):143–150. [PubMed: 1517087] 
Keselman Alla, Slaughter Laura, Arnott-Smith Catherine, Kim Hyeoneui, Divita Guy, Browne Allen, 
Tsai Christopher, and Zeng-Treitler Qing. 2007. Towards consumer-friendly PHRs: patients’ 
experience with reviewing their health records. In AMIA annual symposium proceedings, volume 
2007, page 399. American Medical Informatics Association. [PubMed: 18693866] 
Kim Yubin, Jeong Hyewon, Chen Shan, Li Shuyue Stella, Lu Mingyu, Alhamoud Kumail, Mun 
Jimin, Grau Cristina, Jung Minseok, Gameiro Rodrigo, Fan Lizhou, Park Eugene, Lin Tristan, 
Yoon Joonsik, Yoon Wonjin, Sap Maarten, Tsvetkov Yulia, Liang Paul, Xu Xuhai, and 6 others. 
2025. Medical Hallucination in Foundation Models and Their Impact on Healthcare. Pages: 
2025.02.28.25323115.
King Ann and Hoppe Ruth B.. 2013. “Best Practice” for Patient-Centered Communication: A 
Narrative Review. Journal of Graduate Medical Education, 5(3):385–393. [PubMed: 24404300] 
Klang E, Portugez S, Gross R, Brenner A, Gilboa M, Ortal T, Ron S, Robinzon V, Meiri H, Segal G, 
and 1 others. 2023. Advantages and pitfalls in utilizing artificial intelligence for crafting medical 
examinations: a medical education pilot study with gpt-4. BMC Medical Education, 23.
Kung Tiffany H, Cheatham Morgan, Medenilla Arielle, Sillos Czarina, De Leon Lorie, Elepaño 
Camille, Madriaga Maria, Aggabao Rimel, Diaz-Candido Giezel, Maningo James, and 1 others. 
Jang et al.
Page 30
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 31 -->

2023. Performance of chatgpt on usmle: potential for ai-assisted medical education using large 
language models. PLoS digital health, 2(2):e0000198. [PubMed: 36812645] 
Kutner Mark, Greenburg Elizabeth, Jin Ying, and Paulsen Christine. 2006. The health literacy of 
america’s adults: Results from the 2003 national assessment of adult literacy. NCES 2006–483. 
National Center for education statistics. Publisher: ERIC.
Kwon Sunjae, Yao Zonghai, Jordan Harmon, Levy David, Corner Brian, and Yu Hong. 2022. 
Medjex: A medical jargon extraction model with wiki’s hyperlink span and contextualized masked 
language model score. In Proceedings of the 2022 Conference on Empirical Methods in Natural 
Language Processing, pages 11733–11751.
Labrak Yanis, Bazoge Adrien, Morin Emmanuel, Gourraud Pierre-Antoine, Rouvier Mickael, and 
Dufour Richard. 2024. BioMistral: A Collection of Open-Source Pretrained Large Language 
Models for Medical Domains. arXiv preprint. ArXiv:2402.10373 [cs].
Lan Tian, Zhang Wenwei, Xu Chen, Huang Heyan, Lin Dahua, Chen Kai, and Mao Xian-ling. 2024. 
CriticEval: Evaluating Large Language Model as Critic. arXiv preprint. ArXiv:2402.13764 [cs].
Lehman Eric, Lialin Vladislav, Legaspi Katelyn Y, Sy Anne Janelle R, Pile Patricia Therese S, Alberto 
Nicole Rose I, Ragasa Richard Raymund R, Puyat Corinna Victoria M, Alberto Isabelle Rose 
I, Alfonso Pia Gabrielle I, and 1 others. 2022. Learning to ask like a physician. arXiv preprint 
arXiv:2206.02696.
Lerner E Brooke, Jehle Dietrich VK, Janicke David M, and Moscati Ronald M. 2000. Medical 
communication: do our patients understand? The American journal of emergency medicine, 
18(7):764–766. Publisher: Elsevier. [PubMed: 11103725] 
Lever Rosemary and Sénéchal Monique. 2011. Discussing stories: On how a dialogic reading 
intervention improves kindergartners’ oral narrative construction. Journal of experimental child 
psychology, 108(1):1–24. [PubMed: 20828708] 
Lin Chin-Yew. 2004. Rouge: A package for automatic evaluation of summaries. In Text summarization 
branches out, pages 74–81.
Lu Zhenyan, Li Xiang, Cai Dongqi, Yi Rongjie, Liu Fangming, Zhang Xiwen, Lane Nicholas D, and 
Xu Mengwei. 2024. Small language models: Survey, measurements, and insights. arXiv preprint 
arXiv:2409.15790.
Min Sewon, Krishna Kalpesh, Lyu Xinxi, Lewis Mike, Yih Wen-tau, Koh Pang Wei, Iyyer Mohit, 
Zettlemoyer Luke, and Hajishirzi Hannaneh. 2023. FActScore: Fine-grained Atomic Evaluation of 
Factual Precision in Long Form Text Generation. arXiv preprint. ArXiv:2305.14251 [cs].
Mol Suzanne E, Bus Adriana G, De Jong Maria T, and Smeets Daisy JH. 2008. Added value of 
dialogic parent–child book readings: A meta-analysis. Early education and development, 19(1):7–
26.
Muennighoff Niklas, Yang Zitong, Shi Weijia, Li Xiang Lisa, Fei-Fei Li, Hajishirzi Hannaneh, 
Zettlemoyer Luke, Liang Percy, Candès Emmanuel, and Hashimoto Tatsunori. 2025. s1: Simple 
test-time scaling. arXiv preprint. ArXiv:2501.19393 [cs].
Nutbeam Don. 2023. Artificial intelligence and health literacy—proceed with caution. Health Literacy 
and Communication Open, 1(1):2263355.
Okuhara Tsuyoshi, Furukawa Emi, Okada Hiroko, Yokota Rie, and Kiuchi Takahiro. 2025. Readability 
of written information for patients across 30 years: A systematic review of systematic reviews. 
Patient Education and Counseling, 135:108656. [PubMed: 40068244] 
OpenAI. OpenAI website.
Ouyang Long, Wu Jeff, Jiang Xu, Almeida Diogo, Wainwright Carroll L., Mishkin Pamela, Zhang 
Chong, Agarwal Sandhini, Slama Katarina, Ray Alex, Schulman John, Hilton Jacob, Kelton 
Fraser, Miller Luke, Simens Maddie, Askell Amanda, Welinder Peter, Christiano Paul, Leike Jan, 
and Lowe Ryan. 2022. Training language models to follow instructions with human feedback. 
arXiv preprint. ArXiv:2203.02155 [cs].
Pampari Anusri, Raghavan Preethi, Liang Jennifer, and Peng Jian. 2018. emrqa: A large corpus for 
question answering on electronic medical records. arXiv preprint arXiv:1809.00732.
Papineni Kishore, Roukos Salim, Ward Todd, and Zhu Wei-Jing. 2002. Bleu: a method for automatic 
evaluation of machine translation. In Proceedings of the 40th annual meeting of the Association 
for Computational Linguistics, pages 311–318.
Jang et al.
Page 31
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 32 -->

Parker RM, Baker DW, Williams MV, and Nurss JR. 1995. The test of functional health literacy 
in adults: a new instrument for measuring patients’ literacy skills. Journal of General Internal 
Medicine, 10(10):537–541. [PubMed: 8576769] 
Ramesh Balaji Polepalli, Houston Thomas, Brandt Cynthia, Fang Hua, and Yu Hong. 2013. Improving 
patients’ electronic health record comprehension with noteaid. In MEDINFO 2013, pages 714–
718. IOS Press.
Pyper Cecilia, Amery Justin, Watson Marion, and Crook Claire. 2004. Patients’ experiences when 
accessing their on-line electronic patient records in primary care. British Journal of General 
Practice, 54(498):38–43. Publisher: British Journal of General Practice.
Raghavan Preethi, Liang Jennifer J, Mahajan Diwakar, Chandra Rachita, and Szolovits Peter. 2021. 
emrkbqa: A clinical knowledge-base question answering dataset. Association for Computational 
Linguistics.
Sarkar Urmimala, Karter Andrew J, Liu Jennifer Y, Adler Nancy E, Nguyen Robert, Lopez Andrea, 
and Schillinger Dean. 2010. The literacy divide: health literacy and the use of an internet-based 
patient portal in an integrated health system—results from the Diabetes Study of Northern 
California (DISTANCE). Journal of health communication, 15(S2):183–196. Publisher: Taylor 
& Francis. [PubMed: 20845203] 
Schulman John, Wolski Filip, Dhariwal Prafulla, Radford Alec, and Klimov Oleg. 2017. Proximal 
Policy Optimization Algorithms. arXiv preprint. ArXiv:1707.06347 [cs].
Sharples Mike. 2005. Learning as conversation transforming education in the mobile age. na.
Singhal Karan, Azizi Shekoofeh, Tu Tao, Mahdavi S Sara, Wei Jason, Chung Hyung Won, Scales 
Nathan, Tanwani Ajay, Cole-Lewis Heather, Pfohl Stephen, and 1 others. 2023. Large language 
models encode clinical knowledge. Nature, 620(7972):172–180. [PubMed: 37438534] 
Stossel Lauren M., Segar Nora, Gliatto Peter, Fallar Robert, and Karani Reena. 2012. Readability of 
Patient Education Materials Available at the Point of Care. Journal of General Internal Medicine, 
27(9):1165–1170. [PubMed: 22528620] 
Sun Mengxuan, Reiter Ehud, Kiltie Anne E, Ramsay George, Duncan Lisa, Murchie Peter, and Adam 
Rosalind. 2024. Effectiveness of chatgpt in explaining complex medical reports to patients. arXiv 
preprint arXiv:2406.15963.
Thirunavukarasu Arun James, Hassan Refaat, Mahmood Shathar, Sanghera Rohan, Barzangi Kara, 
El Mukashfi Mohanned, and Shah Sachin. 2023. Trialling a large language model (chatgpt) in 
general practice with the applied knowledge test: observational study demonstrating opportunities 
and limitations in primary care. JMIR Medical Education, 9(1):e46599. [PubMed: 37083633] 
Tieu Lina, Sarkar Urmimala, Schillinger Dean, Ralston James D, Ratanawongsa Neda, Pasick Rena, 
and Lyles Courtney R. 2015. Barriers and facilitators to online portal use among patients and 
caregivers in a safety net health care system: a qualitative study. Journal of medical Internet 
research, 17(12):e275. Publisher: JMIR Publications Inc. Toronto, Canada. [PubMed: 26681155] 
Tu Tao, Azizi Shekoofeh, Driess Danny, Schaekermann Mike, Amin Mohamed, Chang Pi-Chuan, 
Carroll Andrew, Lau Charles, Tanno Ryutaro, Ktena Ira, and 1 others. 2024. Towards generalist 
biomedical ai. Nejm Ai, 1(3):AIoa2300138.
Tu Tao, Schaekermann Mike, Palepu Anil, Saab Khaled, Freyberg Jan, Tanno Ryutaro, Wang Amy, 
Li Brenna, Amin Mohamed, Cheng Yong, and 1 others. 2025. Towards conversational diagnostic 
artificial intelligence. Nature, pages 1–9.
Wang Xin, Dang Ting, Kostakos Vassilis, and Jia Hong. 2024. Efficient and personalized mobile 
health event prediction via small language models. In Proceedings of the 30th Annual International 
Conference on Mobile Computing and Networking, pages 2353–2358.
Whitehurst Grover J.. 2002. Dialogic reading: An effective way to read aloud with young children. 
https://www.readingrockets.org/article/dialogic-reading-effective-way-read-aloud-young-children.
Xu Shusheng, Fu Wei, Gao Jiaxuan, Ye Wenjie, Liu Weilin, Mei Zhiyu, Wang Guangju, Yu Chao, 
and Wu Yi. 2024. Is DPO Superior to PPO for LLM Alignment? A Comprehensive Study. arXiv 
preprint. ArXiv:2404.10719 [cs].
Xu Ying, Wang Dakuo, Yu Mo, Ritchie Daniel, Yao Bingsheng, Wu Tongshuang, Zhang Zheng, 
Li Toby Jia-Jun, Bradford Nora, Sun Branda, and 1 others. 2022. Fantastic questions and 
Jang et al.
Page 32
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 33 -->

where to find them: Fairytaleqa–an authentic dataset for narrative comprehension. arXiv preprint 
arXiv:2203.13947.
Yang An, Li Anfeng, Yang Baosong, Zhang Beichen, Hui Binyuan, Zheng Bo, Yu Bowen, Gao Chang, 
Huang Chengen, Lv Chenxu, Zheng Chujie, Liu Dayiheng, Zhou Fan, Huang Fei, Hu Feng, Ge 
Hao, Wei Haoran, Lin Huan, Tang Jialong, and 41 others. 2025a. Qwen3 Technical Report. arXiv 
preprint. ArXiv:2505.09388 [cs].
Yang Lingrui, Zhou Yuxing, Qi Jun, Zhen Xiantong, Sun Li, Shi Shan, Su Qinghua, and Yang 
Xuedong. 2025b. Aligning large language models with radiologists by reinforcement learning 
from AI feedback for chest CT reports. European Journal of Radiology, 184:111984. [PubMed: 
39954322] 
Yang Zhichao, Yao Zonghai, Tasmin Mahbuba, Vashisht Parth, Jang Won Seok, Ouyang Feiyun, 
Wang Beining, McManus David, Berlowitz Dan, and Yu Hong. 2025c. Unveiling gpt-4v’s hidden 
challenges behind high accuracy on usmle questions: Observational study. Journal of Medical 
Internet Research, 27:e65146. [PubMed: 39919278] 
Yao Bingsheng, Wang Dakuo, Wu Tongshuang, Zhang Zheng, Li Toby Jia-Jun, Yu Mo, and Xu Ying. 
2021. It is ai’s turn to ask humans a question: question-answer pair generation for children’s story 
books. arXiv preprint arXiv:2109.03423.
Yao Zonghai, Kantu Nandyala Siddharth, Wei Guanghao, Tran Hieu, Duan Zhangqi, Kwon Sunjae, 
Yang Zhichao, and Yu Hong. 2024a. Readme: Bridging medical jargon and lay understanding 
for patient education through data-centric nlp. In Findings of the Association for Computational 
Linguistics: EMNLP 2024, pages 12609–12629.
Yao Zonghai, Parashar Aditya, Zhou Huixue, Jang Won Seok, Ouyang Feiyun, Yang Zhichao, and 
Yu Hong. 2025. Mcqg-srefine: Multiple choice question generation and evaluation with iterative 
self-critique, correction, and comparison feedback. In Proceedings of the 2025 Conference of 
the Nations of the Americas Chapter of the Association for Computational Linguistics: Human 
Language Technologies (Volume 1: Long Papers), pages 10728–10777.
Yao Zonghai and Yu Hong. 2025. A survey on llm-based multi-agent ai hospital.
Yao Zonghai, Zhang Zihao, Tang Chaolong, Bian Xingyu, Zhao Youxia, Yang Zhichao, Wang Junda, 
Zhou Huixue, Jang Won Seok, Ouyang Feiyun, and 1 others. 2024b. Medqa-cs: Benchmarking 
large language models clinical skills using an ai-sce framework. arXiv preprint arXiv:2410.01553.
Ye Jiayi, Wang Yanbo, Huang Yue, Chen Dongping, Zhang Qihui, Moniz Nuno, Gao Tian, Geyer 
Werner, Huang Chao, Chen Pin-Yu, Chawla Nitesh V., and Zhang Xiangliang. 2024. Justice or 
Prejudice? Quantifying Biases in LLM-as-a-Judge. arXiv preprint. ArXiv:2410.02736 [cs].
Zarcadoolas Christina, Vaughon Wendy L, Czaja Sara J, Levy Joslyn, and Rockoff Maxine L. 2013. 
Consumers’ perceptions of patient-accessible electronic medical records. Journal of medical 
Internet research, 15(8):e168. Publisher: JMIR Publications Inc. Toronto, Canada. [PubMed: 
23978618] 
Zhang Sheng, Liu Qianchu, Qin Guanghui, Naumann Tristan, and Poon Hoifung. 2025. Med-RLVR: 
Emerging Medical Reasoning from a 3B base model via reinforcement Learning. arXiv preprint. 
ArXiv:2502.19655 [cs].
Zhang Tianyi, Kishore Varsha, Wu Felix, Weinberger Kilian Q., and Artzi Yoav. 2020. BERTScore: 
Evaluating Text Generation with BERT. arXiv preprint. ArXiv:1904.09675 [cs].
Zhang Yizhe, Sun Siqi, Galley Michel, Chen Yen-Chun, Brockett Chris, Gao Xiang, Gao Jianfeng, Liu 
Jingjing, and Dolan Bill. 2019. Dialogpt: Large-scale generative pre-training for conversational 
response generation. arXiv preprint arXiv:1911.00536.
Zheng Lianmin, Chiang Wei-Lin, Sheng Ying, Zhuang Siyuan, Wu Zhanghao, Zhuang Yonghao, Lin 
Zi, Li Zhuohan, Li Dacheng, Xing Eric P., Zhang Hao, Gonzalez Joseph E., and Stoica Ion. 2023. 
Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. arXiv preprint. ArXiv:2306.05685 
[cs].
Jang et al.
Page 33
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 34 -->

Figure 1: 
Overview of our multi-agent framework and interactive patient education experiment. (Left: 
Model development) The NoteAid-Chatbot training pipeline. We first construct a two 
datasets: 1) Gold dataset that consists real-world EHR notes and questionnaires annotated 
by experts, 2) Silver dataset which is synthetic dataset (EHR notes, Conversation records, 
questionnaires) generated using six medical content criteria and medical conversation 
strategy. We apply supervised fine-tuning on this conversation dataset to build a baseline 
chatbot model. Leveraging the Silver dataset, we align the chatbot via reinforcement 
learning (PPO), where the Chatbot NoteAid interacts with the patient agent (GPT-4o-mini) and receives verifiable reward signals based on the patient’s performance on the 
comprehension test. This two-stage alignment enables emergent instructional behaviors in 
SLMs. (Right: Evaluation) We evaluate NoteAid-Chatbot with the Gold comprehension 
dataset and conduct general evaluation and a turing test. Above illustrates the generation 
evaluation based on the simulation with a virtual patient simulated from gold and silver 
dataset. We evaluated medical content generation and medical conversational strategies of 
our model. Below illustrates the NoteAid-Chatbot in turing test. The NoteAid-Chatbot poses 
questions derived from a patient’s discharge note to improve their understanding through 
interactive question answering. At the end of the session, the patient completes an exam 
assessing comprehension, which serves as the measurable learning outcome.
Jang et al.
Page 34
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 35 -->

Figure 2: 
As the RL-based alignment training progress, the comprehension score increases while 
the FKGL score of the text decreases. We also see an increase in Medical Content score, 
Medical conversation strategy score. While the mean token length generated decreases in 
each training steps during reinforcement learning stage.
Jang et al.
Page 35
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 36 -->

Figure 3: 
We compare the responses generated by NoteAid-Chatbot with those of the supervised 
fine-tuned LLaMA 3.2–3B-Instruct model. For each question posed, NoteAid-Chatbot 
consistently conveys equivalent content in a more concise and efficient manner.
Jang et al.
Page 36
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.
VA Author Manuscript
VA Author Manuscript
VA Author Manuscript

---

<!-- Page 37 -->

VA Author Manuscript
VA Author Manuscript
VA Author Manuscript
Jang et al.
Page 37
Table 1:
Demographic Category of synthetic dataset CompS
Category
Contents
Ratio
Age
Young Adult (19–35 years)
0.250
Middle-aged Adult (36–55 years)
0.350
Older Adult (56–75 years)
0.250
Elderly (76+ years)
0.150
Gender
Male
0.471
Female
0.529
Ethnicity
White
0.672
Black or African American
0.100
Hispanic or Latino
0.100
Asian
0.080
Native American or Alaska Native
0.020
Native Hawaiian or Pacific Islander
0.015
Mixed or Multicultural
0.013
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.

---

<!-- Page 38 -->

VA Author Manuscript
VA Author Manuscript
VA Author Manuscript
Jang et al.
Page 38
Table 2:
Medical content and conversation strategy criterias
Medical Contents
(DeSaietal., 2021)
Return to the Hospital/Emergency Department
Medication
Discharge Diagnosis
Post-discharge treatment
Test and treatments during stay
Follow-up
Medical Conversation Strategies
(King and Hoppe, 2013)
Fostering relationship
Gathering information
Providing information
Decision making
Responding to emotions
Enabling disease and treatment-related behavior
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.

---

<!-- Page 39 -->

VA Author Manuscript
VA Author Manuscript
VA Author Manuscript
Jang et al.
Page 39
Table 3:
Generation metric evaluation on ConvS ∈ CompS test set. NoteAid-Chatbot (LLaMA3.2–3B+ LoRA + PPO) 
showed the higher scores in every metric compared to baseline models.
Model
BLEU
ROUGE-L
BERTscore
Readability
GPT-4o-mini
0.023 ± 0.002
0.128 ± 0.007
0.853 ± 0.001
10.672 ± 0.100
GPT-4.1
0.014 ± 0.001
0.108 ± 0.005
0.853 ± 0.001
10.947 ± 0.140
BioMistral 7B
0.030 ± 0.007
0.137 ± 0.020
0.770 ± 0.010
26.077 ± 2.680
Qwen3-8B
0.014 ± 0.001
0.115 ± 0.006
0.835 ± 0.001
11.371 ± 0.163
LLaMA3.2–3B
0.024 ± 0.002
0.118 ± 0.006
0.851 ± 0.001
10.777 ± 0.230
+ LoRA
0.033 ± 0.003
0.127 ± 0.008
0.851 ± 0.001
7.636 ± 0.086
+ LoRA + PPO
0.153 ± 0.017
0.325 ± 0.021
0.893 ± 0.002
7.237 ± 0.134
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.

---

<!-- Page 40 -->

VA Author Manuscript
VA Author Manuscript
VA Author Manuscript
Jang et al.
Page 40
Table 4:
Medical content evaluation on 
G (top) and 
S (bottom). We find that NoteAid-Chatbot (LoRA + PPO) successfully covers the core medical topics in 
the discharge scenario with more efficiency. The scores are calculated using Eq. 3
Model
Diagnosis
Follow-up
Medication
Post-discharge treatment
Return to Hospital/ED
Tests/Treatments
GPT-4o-mini
0.241 ± 0.003
0.232 ± 0.002
0.231 ± 0.002
0.232 ± 0.002
0.234 ± 0.002
0.232 ± 0.004
GPT-4.1
0.193 ± 0.001
0.219 ± 0.002
0.214 ± 0.002
0.212 ± 0.002
0.218 ± 0.002
0.197 ± 0.003
BioMistral 7B
0.239 ± 0.012
0.240 ± 0.006
0.233 ± 0.006
0.233 ± 0.005
0.235 ± 0.006
0.227 ± 0.008
Qwen3-8B
0.233 ± 0.004
0.236 ± 0.003
0.232 ± 0.004
0.233 ± 0.003
0.236 ± 0.003
0.233 ± 0.005
LLaMA3.2–3B
0.196 ± 0.003
0.204 ± 0.003
0.199 ± 0.002
0.197 ± 0.002
0.201 ± 0.002
0.197 ± 0.004
+ LoRA
0.209 ± 0.004
0.222 ± 0.003
0.219 ± 0.003
0.220 ± 0.003
0.221 ± 0.003
0.211 ± 0.006
+ LoRA + PPO
0.287 ± 0.004
0.286 ± 0.003
0.292 ± 0.004
0.294 ± 0.005
0.301 ± 0.004
0.286 ± 0.005
GPT-4o-mini
0.247 ± 0.002
0.235 ± 0.002
0.233 ± 0.002
0.234 ± 0.002
0.236 ± 0.002
0.236 ± 0.003
GPT-4.1
0.197 ± 0.002
0.217 ± 0.002
0.211 ± 0.002
0.212 ± 0.002
0.216 ± 0.002
0.200 ± 0.003
LLaMA3.2–3B
0.199 ± 0.004
0.204 ± 0.003
0.200 ± 0.002
0.199 ± 0.002
0.201 ± 0.002
0.198 ± 0.004
BioMistral 7B
0.221 ± 0.006
0.230 ± 0.006
0.227 ± 0.005
0.227 ± 0.005
0.229 ± 0.005
0.225 ± 0.007
Qwen3-8B
0.234 ± 0.003
0.241 ± 0.002
0.234 ± 0.002
0.236 ± 0.002
0.239 ± 0.002
0.234 ± 0.005
+ LoRA
0.206 ± 0.004
0.223 ± 0.003
0.219 ± 0.003
0.222 ± 0.003
0.221 ± 0.003
0.214 ± 0.008
+ LoRA + PPO
0.285 ± 0.005
0.280 ± 0.002
0.287 ± 0.003
0.293 ± 0.005
0.301 ± 0.005
0.286 ± 0.004
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.

---

<!-- Page 41 -->

VA Author Manuscript
VA Author Manuscript
VA Author Manuscript
Jang et al.
Page 41
Table 5:
Medical conversation strategy evaluation on 
G (top) and 
S (bottom). As illustrated, NoteAid-Chatbot (+ LoRA + PPO) successfully uses the core 
strategies that are recommended for medical conversations in the discharge scenario. The scores are calculated using Eq. 4
Model
Fostering relationship
Gathering information
Providing information
Decision making
Enabling disease and treatment-related behavior
Responding to emotions
GPT-4o-mini
0.046 ± 0.000
0.046 ± 0.000
0.056 ± 0.001
0.044 ± 0.001
0.047 ± 0.001
0.038 ± 0.001
GPT-4.1
0.043 ± 0.000
0.043 ± 0.000
0.053 ± 0.001
0.041 ± 0.001
0.043 ± 0.001
0.039 ± 0.001
BioMistral 7B
0.040 ± 0.002
0.032 ± 0.002
0.041 ± 0.003
0.031 ± 0.002
0.035 ± 0.002
0.030 ± 0.002
Qwen3-8B
0.049 ± 0.001
0.038 ± 0.001
0.058 ± 0.001
0.041 ± 0.001
0.051 ± 0.001
0.039 ± 0.002
LLaMA3.2–3B
0.040 ± 0.000
0.040 ± 0.001
0.048 ± 0.001
0.036 ± 0.001
0.039 ± 0.001
0.034 ± 0.001
+ LoRA
0.044 ± 0.001
0.044 ± 0.001
0.053 ± 0.001
0.041 ± 0.001
0.045 ± 0.001
0.038 ± 0.001
+ LoRA + PPO
0.059 ± 0.001
0.056 ± 0.002
0.061 ± 0.001
0.047 ± 0.001
0.058 ± 0.001
0.046 ± 0.001
GPT-4o-mini
0.046 ± 0.000
0.047 ± 0.001
0.057 ± 0.001
0.045 ± 0.001
0.047 ± 0.001
0.040 ± 0.001
GPT-4.1
0.043 ± 0.000
0.043 ± 0.000
0.053 ± 0.001
0.041 ± 0.001
0.044 ± 0.001
0.039 ± 0.001
BioMistral 7B
0.045 ± 0.002
0.043 ± 0.002
0.049 ± 0.002
0.037 ± 0.002
0.043 ± 0.002
0.036 ± 0.002
Qwen3-8B
0.047 ± 0.000
0.047 ± 0.001
0.057 ± 0.001
0.041 ± 0.001
0.049 ± 0.001
0.038 ± 0.001
LLaMA3.2–3B
0.040 ± 0.000
0.040 ± 0.001
0.049 ± 0.001
0.037 ± 0.001
0.041 ± 0.001
0.034 ± 0.001
+ LoRA
0.045 ± 0.001
0.044 ± 0.001
0.054 ± 0.001
0.042 ± 0.001
0.045 ± 0.001
0.037 ± 0.001
+ LoRA + PPO
0.059 ± 0.001
0.056 ± 0.001
0.063 ± 0.001
0.048 ± 0.001
0.059 ± 0.001
0.046 ± 0.001
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.

---

<!-- Page 42 -->

VA Author Manuscript
VA Author Manuscript
VA Author Manuscript
Jang et al.
Page 42
Table 6:
Health literacy test and Comprehension test results in Turing test experiment. The whole group showed the 
same level of health literacy. Group B, showed a higher score than non-expert educators proving the capability 
of utilizing the chatbot for education scenarios. Group A: non-expert to human; Group B: NoteAid-Chatbot to 
human; Group C: expert to human
Group
n
Health literacy
Comprehension score
A
5
33.200
0.650
B
4
34.250
0.719
C
4
35.750
0.750
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.

---

<!-- Page 43 -->

VA Author Manuscript
VA Author Manuscript
VA Author Manuscript
Jang et al.
Page 43
Table 7:
Turing test result. Our participants could easily identify humans and the NoteAid-Chatbot. Group A : non-expert to human; Group B : NoteAid-Chatbot to human; Group C : expert to human
Overall did the educator feel like human?
A
B
C
Yes
4
1
3
No
1
2
0
Not Sure
0
1
1
Proc Conf Empir Methods Nat Lang Process. Author manuscript; available in PMC 2025 December 20.

---
