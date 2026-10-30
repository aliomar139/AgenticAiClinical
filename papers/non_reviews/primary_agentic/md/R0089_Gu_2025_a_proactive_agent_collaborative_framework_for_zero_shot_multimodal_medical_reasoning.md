---
title: "A Proactive Agent Collaborative Framework for Zero-Shot Multimodal Medical Reasoning."
first_author: "Gu"
year: 2025
doi: "10.1002/aisy.202400840"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0089_Gu_2025_a_proactive_agent_collaborative_framework_for_zero_shot_multimodal_medical_reasoning.pdf"
total_pages: 12
---

# A Proactive Agent Collaborative Framework for Zero-Shot Multimodal Medical Reasoning.

**Authors/First Author:** Gu  
**Year:** 2025  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1002/aisy.202400840  
**Source PDF:** [R0089_Gu_2025_a_proactive_agent_collaborative_framework_for_zero_shot_multimodal_medical_reasoning.pdf](../pdf/R0089_Gu_2025_a_proactive_agent_collaborative_framework_for_zero_shot_multimodal_medical_reasoning.pdf)

---

<!-- Page 1 -->

A Proactive Agent Collaborative Framework for Zero-Shot
Multimodal Medical Reasoning
Zishan Gu, Fenglin Liu, Jiayuan Chen, Changchang Yin, and Ping Zhang*
1. Introduction
In the domain of medical informatics, the integration of deep
learning techniques with extensive hospital database resources
has been rapidly evolving these years, particularly in the multi-modal analysis of chest X-ray images.[1–3] This effort has attracted
the attention of researchers working on various medical multi-modal reasoning tasks, including the automatic generation of
radiological reports,[4–7] and answering pre-deﬁned medical
inquiries.[8,9] In particular, the task of difference visual question
answering (DVQA) in radiology[10] addresses
the
challenge
of
analyzing
sequential
images of the same patient taken at differ-ent times. This requires the model to
answer comparative medical questions that
involve assessing changes between images,
for example, “What has changed compared
to the previous image?” Hence, to accu-rately address these questions, models must
not only understand each image effectively
and identify abnormalities to assist in diag-nosis but also precisely describe the differ-ences between the input images, speciﬁcally,
the progression of disease. Thus, DVQA in
radiology is emphasized as a critical task that
mirrors the real-life diagnostic processes
closely: clinicians routinely compare sequen-tial X-ray images of the same patient to moni-tor disease progression and treatment efﬁcacy.
Answering
differences
in
medical
images inherently poses more complexity,
especially compared to general images. As
illustrated in Figure 1, typical DVQA tasks
for general images exhibit two characteris-tics:
different
images
i)
may
display
pronounced
differences
in
their
main
objects, such as in the case of two distinct
birds,[11] or ii) may share the same, usually ﬁxed, viewpoints as
those from a video camera, featuring signiﬁcant changes in
salient content.[12] Consequently, clear differences in visual fea-tures between images are present, enabling the model to effec-tively capture their differences. However, in the context of
medical imaging, on the one hand, the main objects (e.g., the
abnormalities) remain identical, with sought-after differences
residing in subtle details (e.g., the severity and the size of the
abnormalities). Moreover, it is the identical regions that predom-inantly feature across images, rather than the differing ones. As
Z. Gu, J. Chen, C. Yin, P. Zhang
Department of Computer Science and Engineering
The Ohio State University
Columbus, OH, USA
E-mail: zhang.10631@osu.edu
The ORCID identiﬁcation number(s) for the author(s) of this article
can be found under https://doi.org/10.1002/aisy.202400840.
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH. This is an open access article under the terms of the Creative
Commons Attribution License, which permits use, distribution and
reproduction in any medium, provided the original work is properly cited.
DOI: 10.1002/aisy.202400840
Z. Gu, J. Chen, C. Yin, P. Zhang
Department of Biomedical Informatics
The Ohio State University
Columbus, OH, USA
F. Liu
Department of Engineering Science, Institute of Biomedical Engineering
University of Oxford
Oxford, UK
P. Zhang
Translational Data Analytics Institute
The Ohio State University
Columbus, OH, USA
The adoption of large language models (LLMs) in healthcare has garnered sig-niﬁcant research interest, yet their performance remains limited due to a lack of
domain-speciﬁc knowledge, medical reasoning skills, and their unimodal nature,
which restricts them to text-only inputs. To address these limitations, we propose
MultiMedRes, a multimodal medical collaborative reasoning framework that
simulates human physicians’ communication by incorporating a learner agent to
proactively acquire information from domain-speciﬁc expert models. MultiMedRes
addresses medical multimodal reasoning problems through three steps i) Inquire:
The learner agent decomposes complex medical reasoning problems into multiple
domain-speciﬁc sub-problems; ii) Interact: The agent engages in iterative “ask-answer” interactions with expert models to obtain domain-speciﬁc knowledge; and
iii) Integrate: The agent integrates all the acquired domain-speciﬁc knowledge to
address the medical reasoning problems (e.g., identifying the difference of disease
levels and abnormality sizes between medical images). We validate the effec-tiveness of our method on the task of difference visual question answering for X-ray
images. The experiments show that our zero-shot prediction achieves state-of-the-art performance, surpassing fully supervised methods, which demonstrates that
MultiMedRes could offer trustworthy and interpretable assistance to physicians in
monitoring the treatment progression of patients, paving the way for effective
human–AI interaction and collaboration.
RESEARCH ARTICLE
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (1 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 2 -->

shown in Figure 1c highlighted by red bounding boxes, constitute
only a minor portion of the overall images. This leads to the visual
differences between medical images being relatively understated,
thereby hindering the model’s ability to discern differences
through direct feature comparison. Instead, a model must employ
a higher, more abstract level of understanding and comparison to
accurately identify changes.[10] On the other hand, X-ray images of
the same patient, even when taken in the same body position, can
vary in viewpoints and scale, further making discrimination more
difﬁcult. Therefore, to answer differences between X-ray images, a
model necessitates a comprehensive understanding of varied
domain-speciﬁc knowledge to accurately identify a wide range
of clinical ﬁndings, which may present more signiﬁcant differen-ces
than
those
discernible
through visual features
alone.
Furthermore, the model must also be capable of recognizing
the subtle yet critical differences within the main objects (e.g., dis-ease progress), which are pivotal for effective disease monitoring.
To effectively capture domain-speciﬁc knowledge and the subtle
yet critical differences between chest X-ray images, we propose a
multimodal
medical
collaborative
reasoning
framework
MultiMedRes, which imitates the clinicians’ working patterns.
As shown in Figure 2, the common practice of a patient treatment
process[13] typically commences with the acquisition of a baseline
image to serve as diagnostic evidence and the foundation for initi-ating a treatment plan. Then a follow-up image is obtained to mon-itor and assess the intervention’s efﬁcacy throughout the treatment
period. This process often involves consultations with multiple
experts across various domains, which may lead to modiﬁcations
of the initial treatment plan. To model the above working patterns,
MultiMedRes introduces three steps led by a learner agent:
i) Inquire: The learner agent aims to understand the broad chal-lenging difference questions and ask multiple types of domain-speciﬁc sub-questions that target speciﬁc aspects of the images,
for example, detecting abnormalities, identifying the level of sever-ity and the location of the disease; ii) Interact: The learner agent
feeds the sub-questions into expert models (i.e., specialists) to
obtain their answers. These expert models are pre-trained on
the domain-speciﬁc task and data to store rich speciﬁc knowledge
for each type of domain-speciﬁc question. Our method will then
raise new questions based on the given answers. Through repeat-ing the “ask-answer” interaction process, our agent can progres-sively obtain sufﬁcient knowledge for different domain-speciﬁc
questions from the expert models; and iii) Integrate: The learner
agent ﬁnally integrates all knowledge from the domain-speciﬁc spe-cialists to address the input difference question accurately. These
three steps can also provide readily interpretable information for
human radiologists.
We conduct the experiments on the benchmark MIMIC-Diff-VQA[10] dataset. Experiments demonstrate that our approach can
achieve state-of-the-art performances. Moreover, MultiMedRes
can be incorporated into diverse LLMs and multimodal LLMs
to signiﬁcantly boost their performance. The contributions of
our study are outlined as follows: 1) We introduce a collaborative
reasoning framework, MultiMedRes, which enables an LLM
learner agent to acquire essential domain-speciﬁc knowledge
from specialized expert models to perform zero-shot medical
multimodal reasoning. 2) The zero-shot prediction provided
by our framework achieves state-of-the-art performance, and
even outperforms the fully supervised methods, which demon-strates that MultiMedRes has the potential to provide trustworthy
and interpretable assistance to physicians in monitoring the
treatment progression of patients, paving the way for effective
human–AI interaction and collaboration. 3) Experiments demon-strate that our framework is compatible with and can be easily
generalized to various LLMs, including both text-based LLMs
(e.g., GPT-3.5 and GPT-4) and multimodal LLMs (e.g., LLaVa).
2. Overall Framework
Figure 3 displays the overview of the proposed MultiMedRes, a
novel collaborative framework for medical reasoning tasks
Figure 1. Medical image comparison versus general image comparison. In general image comparison tasks, signiﬁcant differences often exist between
the main subjects, or the viewpoint remains static, allowing pixel-level comparisons before focusing on captioning. However, in medical image compari-son, the main subjects are typically the same, with nuanced differences found in subtle details that require a deep understanding of medical knowledge for
accurate interpretation.
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (2 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 3 -->

related to medical imaging. In this study, we mainly focus on the
challenging yet essential medical reasoning task: difference ques-tion answering (i.e., DVQA). This type of questions inquire about
the comparison between current and previous images of the
same patients and studies the treatment or disease progress,
which is more consistent with real-life radiologists’ practice.
As illustrated in Figure 3, our framework would take two images
and a question regarding both images as input and output a gen-erated text captioning the difference. More speciﬁcally, we ﬁrst
train a cohort of domain-expert models, each tailored to address a
Figure 2. Illustration of the expert consultation in diagnosing a patient based on medical image comparison. The workﬂow begins with an initial assessment
to capture a baseline image, followed by an intervention phase where domain experts analyze abnormalities and their progression between a reference and a
follow-up image. The experts provide detailed insights on the condition, such as pleural effusion and pneumothorax, contributing to a comprehensive
diagnosis. The feedback loop continues with follow-up assessments and strategy adjustments to optimize the patient’s treatment plan.
Figure 3. The proposed MultiMedRes framework. Upon receiving questions comparing two images, the learner agent employs an iterative approach, gener-ating questions related to either the main image or the reference image, before consulting the appropriate domain expert (i.e., specialists). Upon collecting
sufﬁcient information, the learner agent is prompted to cease question generation and integrate the information to provide a zero-shot prediction.
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (3 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 4 -->

distinct category of questions (e.g., abnormality detection, locali-zation), to serve as domain-speciﬁc experts. Subsequently, an
LLM learner agent is designed to generate inquiries and interact
with these experts to gather the essential information for the
medical reasoning questions, for example, difference questions.
Finally, once the agent obtains enough information, it will stop
asking questions and integrate the conversation for answering
the initial difference inquiry.
3. Results
3.1. Dataset
In this study, we conduct comprehensive experiments on the newly
released DVQA dataset of chest X-ray images, MIMIC-Diff-VQA,[10]
which was derived from the open benchmark dataset MIMIC-CXR.[2] It includes a total of seven types of questions, with six types
being questions regarding single images and the last type with
164 324 questions that require the comparison of two images,
referred to as difference questions. We adhered to the original data
splits with a train/validation/test ratio of 8/2/2. To maintain the
integrity of the evaluation process, there is no overlap of images
across the different sets (train, validation, and test). For example,
if an image is used for one type of question in the training set, it
will appear exclusively in the training set for other question types as
well, ensuring no test images are leaked into the training set for
domain experts. The dataset’s statistics and two examples for each
question type are provided in Table S1, Supporting Information,
which also serve as context-learning material for LLM learner agents.
3.2. Experimental Results
3.2.1. Main Results
We report the models’ performance with difference questions in
Table 1, and the performance of expert models on questions
regarding single images in Table S3, Supporting Information.
It can be observed that, training the EKAID model solely with
difference questions results in a moderate improvement in per-formance compared to the baseline established by the original
work. As for the general-purpose large-scale multimodal models,
speciﬁcally Uniﬁed-IO,[14] MiniGPT-v2,[15] and LLaVa,[16] they all
struggle to attain competitive performance on both DQA task and
VQA task, likely attributable to a deﬁciency in domain knowl-edge. Moreover, while medical domain-speciﬁc models like
LLaVa-Med[17] and LLM-CXR[18] demonstrate better performance
in VQA for single-image tasks, their performance in the few-shot
setting for DVQA is even lower than that of LLaVa. This is likely
due to their limited domain-speciﬁc ﬁne-tuning, which con-strains their generalizability to novel tasks where the input con-sists of two images. Conversely, leveraging the signiﬁcantly
enhanced capabilities of domain-expert models, facilitated by
our divide-and-conquer strategy, the zero-shot predictions gener-ated by GPT-3.5, LLaMa2-70B, and GPT-4V and GPT-4 through
our proposed MultiMedRes all demonstrate competitive perfor-mance. Notably, GPT-4 signiﬁcantly surpasses the previous state-of-the-art models, including the ﬁne-tuned domain-speciﬁc LLM
and the fully supervised generative model, without requiring spe-ciﬁc training on DVQA data. GPT-4 V also achieves comparable
results as the learner agent, with only one out of the six evalua-tion metrics showing a slight improvement over the pure text-based version. We interpret this outcome as a result of
GPT-4V’s limited visual knowledge speciﬁc to chest X-ray images,
which restricts its ability to provide more accurate interpretations
from visual inputs. This result indicates that, it is the strong rea-soning ability of the text-based agent that plays a pivotal role in the
success of MultiMedRes. Furthermore, we incorporate the dia-logue between the learner agent and the specialists into the
prompts for vision LLMs, such as MiniGPT-v2 and LLaVa.
The differences between prompts with and without our generated
dialog are illustrated in Figure S4, Supporting Information. As
shown in Figure 4, this integration signiﬁcantly enhances their
Table 1. Comparative performance of various models on the difference question answering task. EKAID and EKAID_diff represent the state-of-the-art
task-speciﬁc models, which adopt the labeled data to perform fully supervised training. The last three rows represent the zero-shot performance of
MultiMedRes with the learner agent being GPT-3.5, LLaMa2, GPT-4V, and GPT-4 respectively. Bold numbers indicate the best performance for
each metric.
Models
Bleu-1
Bleu-2
Bleu-3
Bleu-4
METEOR
ROUGE_L
CIDEr
EKAID[10]
0.569
0.498
0.438
0.382
0.304
0.547
0.823
EKAID_diff[10]
0.606
0.529
0.468
0.410
0.350
0.572
0.827
UIO[14]
0.360
0.309
0.267
0.223
0.220
0.426
0.388
MiniGPT-v2[15]
0.291
0.237
0.190
0.146
0.333
0.391
0.110
LLaVa[16]
0.411
0.333
0.257
0.185
0.320
0.452
0.162
Med-Flamingo[22]
0.573
0.505
0.433
0.359
0.304
0.544
0.438
LLaVa-Med[17]
0.366
0.295
0.225
0.125
0.224
0.420
0.190
XrayGPT[28]
0.102
0.037
0.015
0.006
0.089
0.124
0.056
LLM-CXR[18]
0.161
0.093
0.062
0.038
0.072
0.153
0.128
MultiMedRes (GPT-3.5)
0.497
0.423
0.361
0.303
0.317
0.526
0.451
MultiMedRes (LLaMa2)
0.537
0.465
0.391
0.345
0.373
0.554
0.483
MultiMedRes (GPT-4 V)
0.599
0.526
0.466
0.412
0.375
0.573
0.833
MultiMedRes (GPT-4)
0.610
0.535
0.473
0.418
0.357
0.586
0.843
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (4 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 5 -->

performance. This improvement, combined with the outstanding
results from the zero-shot prediction capability of MultiMedRes,
suggests that the dialog between the learner agent and the special-ists indeed encapsulates essential domain knowledge absent in the
LLMs, shedding light on the adaptive usage of LLMs in speciﬁc
domains.
3.2.2. Augmented Training Data
To demonstrate the generalizability of our proposed framework,
we further incorporate our generated conversation between the
learner agent and the specialists as part of the training data for
the supervised model EKAID. Speciﬁcally, instead of only consid-ering the difference question as the text input, we also input the
conversation chatlog for the training and test samples. We present
the performance of EKAID with varying proportions of the train-ing set in Figure 5. It is observed that our generated chatlog ena-bles the model to consistently outperform one trained without it,
and it further improves its performance with an increase in train-ing data. Notably, with only 1% of training data, the EKAID model
with augmented training data achieves comparable perfor-mance with the one trained with all of the training data without
chatlog. With 5% of the training data, it also outperforms the zero-shot prediction generated by the MultiMedRes. This is because the
enhancement of zero-shot learning beneﬁts from, and at the same
time, is limited by the answers provided by the domain-expert
models. In other words, its performance is largely determined
by the answer accuracy of questions regarding single images.
On the contrary, while LLMs tend to accept whatever the special-ists return and include everything in their answers, the supervised
few-shot prediction model with augmented training data has the
opportunity to identify and correct the incorrect, retaining only the
essential information in the ﬁnal answer. We will further discuss
this difference in the following paragraphs.
3.3. Conversation Study
We present two case studies in Figure 6 and 7 to more effectively
illustrate our proposed framework. In addressing the common
general question, “What has changed compared to the reference
image?”, as depicted in Figure 6, the learner agent initially asks
about image abnormalities from a global perspective, responses
to which are provided by the abnormality detection specialist.
Upon identifying the abnormalities in both images, the learner
agent then consults the abnormality level specialist to examine
the severity of recurring abnormalities, such as hernia and car-diomegaly in this instance, discovering a change in the level of
cardiomegaly. Finally, having gathered sufﬁcient information,
the agent concludes its inquiries and formulates a comprehen-sive response incorporating all discussed information. However,
this approach may not always yield the most accurate results. For
instance, the specialists’ responses might occasionally be inaccu-rate or highlight irrelevant details, as shown in Figure 6. The
change in cardiomegaly severity from small to moderate may
be less critical than the new ﬁnding of pleural effusion, and the
noted blunting of the costophrenic angle might be a false positive.
Thus, including all these details, as the learner agent does, could
lead to worse performance. Conversely, a supervised few-shot
prediction model can potentially rectify these inaccuracies with
direct access to the images. This improvement is contingent on
the inclusion of chatlog as input, which enables the model to efﬁ-ciently identify the correct information through the conversation,
as opposed to extracting it by itself. With the chatlog, the search
scope for the supervised model is signiﬁcantly narrowed,
yielding enhanced performance with a reduced reliance on train-ing data.
It is worth noticing that the LLM learner agent can also rectify
errors made by the specialists. In our observations, the learner
agent occasionally poses what appears to be a redundant
question, such as verifying the presence of a disease previously
indicated by the abnormality specialist, or mentioning an abnor-mality not identiﬁed earlier in the discussion. Interestingly, these
additional queries may lead the specialists to reconsider their
previous statement, potentially leading to a more accurate ﬁnal
answer. We hypothesize that such questions derive from the
extensive knowledge base of the LLMs. For instance, if the LLM
rarely encounters instances of vascular congestion co-occurring
Figure 4. Performance comparison for vision LLMs with or without our MultiMedRes. a) Results for MiniGPT. b) Results for LLaVA. As we can see, our
method signiﬁcantly boosts the performance of vision LLMs across all metrics.
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (5 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 6 -->

with cardiomegaly in prior radiology reports, it might seek veriﬁ-cation from the specialists, thereby potentially rectifying any
inaccuracies. Indeed, addressing a simple yes-or-no question
about a speciﬁc abnormality is signiﬁcantly more straightforward
than identifying all abnormalities, and it is evident that our spe-cialists respond more accurately to these direct inquiries, as evi-denced in Table S3, Supporting Information. Similarly, we
illustrate such a rectifying process instance in Figure S1,
Supporting Information. Additionally, for less common inqui-ries such as “What has changed in the right lung?” shown in
Figure 7, the LLM learner agent skillfully tailors its questions
to acquire more targeted information. In these scenarios, the
zero-shot answer from the learner agent is often more relevant,
since the supervised few-shot answer may default to more gen-eral response patterns due to limited exposure to such uncom-mon cases. Given this analysis, the LLM learner agent is
undoubtedly an integral component of our proposed framework.
And, more importantly, our MultiMedRes is equipped to effec-tively harness its reasoning abilities and extensive knowledge
base to tackle speciﬁc domain tasks.
4. Discussion
4.1. Bias Evaluation
In this section, we assess the DVQA performance of our
approach compared to the previous state-of-the-art, utilizing
more ﬁne-grained datasets. Speciﬁcally, we further segregate
our test set into two subsets based on gender and age. To ensure
a relatively even distribution of data and adhere to medical intui-tion, we categorize ages into three groups: Age < 55ð29.1%Þ,
55 ≤Age < 70ð33.9%Þ, and Age ≥70ð37.0%Þ. The results are
presented in Table 2. As observed, the prior method, EKAID,
exhibits substantial bias when encountering different age and
gender groups, achieving signiﬁcantly better performance toward
elder patients and male patients. Conversely, both the zero-shot
predictions made by LLMs and the few-shot predictions made
by EKAID with augmented training data effectively reduce such
bias. This demonstrates the generalization capability and effective-ness of our method across diverse datasets and patient groups.
4.2. Human Evaluation
We have conducted a human evaluation experiment to demon-strate the efﬁcacy of our proposed framework. Speciﬁcally, we
invite two professional physicians to evaluate the perceptual qual-ity of 100 randomly selected difference questions and the
answers generated by EKAID (fully supervised model), Med-Flamingo (ﬁne-tuned visual LLM) and our MultiMedAgent
(Zero-shot). To ensure objectivity, the evaluators were blinded
to the origin of the answers and were asked to identify the
response most closely aligning with the Ground Truth (GT)
answer, or to declare a tie if appropriate. The results, as detailed
in Table 3, reveal that MultiMedRes signiﬁcantly outperforms the
Figure 5. Bleu-4, METEOR, ROUGE_L and CIDEr score of the few-shot prediction generated by EKAID with respect to various ratios of labeled data (i.e.,
question–answer pairs) for training. The comparison is between the model trained with or without the augmented training data. a) Bleu-4 scores,
b) ROUGE_L scores, c) METEOR scores, and d) CIDEr scores. The differences at different ratios are depicted using a polyline and the scales are indicated
on the right y-axis.
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (6 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 7 -->

baseline models in a clinical setting, as evidenced by its highest
pick-up percentages. This ﬁnding afﬁrms that the integration of
LLM learner agents with domain-speciﬁc expert models not only
leverages the strengths of both approaches but also substantially
enhances the system’s reliability and clinical applicability.
4.3. Ablation Study
We have conducted an ablation study to evaluate the impact of
the divide-and-conquer strategy and the integration of an abnor-mality detection specialist within our framework. As shown in
Table 4, the performance for incorporating both LLaMa2 and
ChagtGPT-4 as the learner agent drops without any of these extra
modules. The results underscore that both the divide-and-conquer approach and the inclusion of the abnormality detection
specialist signiﬁcantly contribute to the enhanced performance
of our framework. redAdditionally, we incorporate LLM-CXR,
the best-performing domain-speciﬁc model, as a domain expert
in Table 4. The results reveal that, with less accurate answers to
questions involving single-image inputs, it fails to achieve perfor-mance comparable to our proposed MultiMedRes, further dem-onstrating the superiority of our approach.
Figure 6. Case study for the commonly seen question: “What has changed compared to the reference image?” We highlight the same information
mentioned in the ground truth answer with the color green, and the redundant or incorrect information with the color red.
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (7 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 8 -->

5. Experimental Section
In this section, we illustrate our proposed MultiMedRes, a
novel collaborative framework for medical reasoning tasks.
Initially, we train a cohort of domain-expert models, each
tailored to address a distinct category of questions (e.g., abnor-mality detection and localization), to serve as domain-speciﬁc
experts. Subsequently, an LLM learner agent is designed
to generate inquiries and interact with these experts to gather
the essential information for the medical reasoning questions.
Finally, once the agent obtains enough information, it will
stop asking questions and integrate the conversation for
answering. Figure 3 displays the overview of the proposed
MultiMedRes.
Figure 7. Case study for the relatively rare question: “What has changed in the right lung?” We highlight the same information mentioned in the ground
truth answer with the color green, and the redundant or incorrect information with the color red.
Table 2. Comparison of baseline against MultiMedRes for two different kinds of split. Bold numbers indicate the best performance for each metric.
Gender
Ratio of Data
Female
Male
Bleu-4
METEOR
ROUGE_L
CIDEr
Bleu-4
METEOR
ROUGE_L
CIDEr
EKAID
100%
0.398
0.342
0.556
0.805
0.417
0.357
0.583
0.860
MultiMedRes
0%
0.414
0.358
0.579
0.830
0.416
0.355
0.595
0.858
5%
0.454
0.356
0.596
1.261
0.457
0.364
0.608
1.141
Age
Ratio of Data
Age<55
55 ≤Age<70
70 ≤Age
Bleu-4
METEOR
ROUGE_L
CIDEr
Bleu-4
METEOR
ROUGE_L
CIDEr
Bleu-4
METEOR
ROUGE_L
CIDEr
EKAID
100%
0.364
0.350
0.537
0.887
0.426
0.352
0.585
0.849
0.445
0.348
0.597
0.743
MultiMedRes
0%
0.406
0.356
0.597
0.968
0.418
0.360
0.581
0.847
0.424
0.356
0.575
0.676
5%
0.432
0.358
0.586
1.472
0.467
0.362
0.609
1.096
0.471
0.362
0.619
0.915
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (8 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 9 -->

5.1. Problem Statement
For common medical questions involving a single image (VQA), we
adhere to the standard practice of VQA tasks by implementing clas-siﬁcation models. Our trained domain-expert models, denoted as
ℱsp, are designed to receive an image i ∈I and a question q ∈Q
as inputs, and to subsequently predict the label a ∈A, which cor-responds to answers observed in the dataset. Further, in this study,
we mainly focus on the challenging yet essential medical reasoning
task: difference question answering (i.e., DVQA). This type of ques-tions inquires about the comparison between current and previous
images of the same patients and studies the treatment or disease
progress, which is more consistent with real-life radiologists’ prac-tice. As illustrated in Figure 3, our framework would take two
images i1, i2 ∈I and a difference question qd ∈Q as input and out-put the difference captioning regarding the question. More speciﬁ-cally, the agent ℱlearner will generate questions concerning single
images iteratively and interact with the corresponding specialist
models to derive an answer in each round of the conversation, ter-minating the process upon acquiring sufﬁcient information to for-mulate a response to the initial difference question.
In the subsequent section, we aim to design our prompting
system to assist the LLM agent ℱlearner in comprehending the
task, formulating the appropriate questions, and concluding
the conversation appropriately.
5.2. Learner Agent
In MultiMedRes, we introduce an automatic question generation
mechanism that leverages LLM’s in-context learning and
reasoning abilities. We utilize the LLM as a learner agent to gen-erate questions as well as the corresponding question types about
chest X-ray images, and direct these questions to well-trained
domain-expert models for answer retrieval.
Mimicking the reasoning process of a human being when
answering a difference question, a learner agent must ﬁrst gather
information of the main image and the reference image individ-ually, and then proceed to summarize the difference. Speciﬁcally,
we incorporate ChatGPT[19] or LLaMa[20] as the learner agent
responsible for generating questions. To optimize the in-context
learning and reasoning abilities of the LLMs, we design the
prompting system with three parts: a systematic instruction
ρtask to describe the difference question–answering task, a
context-learning instruction ρQ to guide question generation,
and an appended instruction ρi to signal the end of the question-ing process and initiate summarization. Note that during the con-versations, the generated question–answer pairs in earlier rounds
(denoted as ρlog) are also visible to the agent. Consequently,
every question is generated using the combined prompt of
ρtask þ ρQ þ ρi þ ρlog.
5.2.1. Task Instruction ρtask
The task instruction ρtask outlines the task that the learner is
required to perform and provides the material for in-context
learning of the difference question answering. It guides the
LLM to utilize the related knowledge base and generate questions
to gather information on images to compare the differences. ρtask
is designed as follows:
You are a radiologist trying to answer questions that pertain
to the clinical progress and changes in the main image as compared
to the reference image. I will give you example answers in the format of
question–answer pairs. [context] Please answer this question for a
main image A with reference image B: [difference questions]
The initial sentence directs the learner agent to access and
apply radiology-related knowledge bases, while the context
will demonstrate the desired answer formats (as shown in
Figure S2 and S3, Supporting Information).
5.2.2. Question Generation Instruction ρQ
To assist the learner agent in question generation, we supply
both the categories and contents of the questions, which facilitate
the identiﬁcation of the most appropriate domain-expert model.
ρQ is structured as follows:
You can ask questions about both images to gather information,
but do not ask redundant questions. You can ask about the abnormal-ities in different images, like […]. You can ask about the presence
of a certain abnormality in an image, like […]. You can ask about
the level of a certain abnormality in an image with […]. Give me
your questions one at a time about any of the images. Only return
the generated question, the question type, and the corresponding
image ID.
[…] above represents the corresponding question format of the
given types, which will guide the LLM to generate the desired
questions.
Table 3. Human evaluation with 100 randomly selected questions and the
answers generated by EKAID (fully supervised model), Med-Flamingo
(ﬁne-tuned visual LLM), and our MultiMedAgent (zero-shot). We ask the
evaluators to identify the response most closely aligning with the ground
truth (GT) answers, and highlighted the highest pick-up percentages.
EKAID wins
Med-Flamingo wins
MultiMedRes (Zero-shot) Wins
Tie
21
12
48
19
Table 4. Abaltion study of the divide-and-conquer strategy and the
integration of an abnormality detection specialist with LLaMa2 and
ChagGPT-4 being the learner agent.
Learner Agent
Model variation
Bleu-4
METEOR
ROUGE_L
CIDEr
LLaMa2-70b-chat
w/o divide-and-conquer
0.299
0.321
0.495
0.412
w/o abnormality
detection
0.320
0.356
0.532
0.456
w/LLM-CXR
0.326
0.302
0.486
0.435
–
0.345
0.373
0.554
0.483
ChatGPT-4-Turbo
w/o divide-and-conquer
0.331
0.313
0.487
0.637
w/o abnormality
detection
0.408
0.351
0.564
0.806
w/LLM-CXR
0.373
0.297
0.516
0.703
–
0.418
0.357
0.586
0.843
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (9 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 10 -->

5.2.3. Appended Instruction ρi
From an efﬁciency perspective, the agent should stop asking
questions once it gathers enough information, and answer with
simplicity. Thus, ρi as the last part of the prompt is structured as
follows:
You should answer the question like the previous examples once you
have enough information. Do not make any assumptions by yourself.
Only reply with the difference when you answer the question. No
explanation is needed.
Please refer to Figure S3, Supporting Information for a full
version of the ﬁnalized prompt.
5.3. Domain Expert Models
Despite the signiﬁcant efforts toward developing medical vision
LLMs recently, the performance of these models on specialized
medical VQA datasets has failed to surpass that of the traditional
state-of-the-art classiﬁcation models. Consequently, in this work,
we continue to rely on classiﬁcation models as the domain
experts. However, take MIMIC-DIFF-VQA[10] dataset shown in
Table S1, Supporting Information as an example, there are totally
over 9000 answer candidates for all types of questions, not
including those for difference questions. This vast number of
labels could potentially overwhelm a classiﬁcation model, partic-ularly when the candidates are only marginally distinct from
one another. Moreover, the amount of potential answers for
abnormality-related questions is enormous as over 8000. This is
particularly evident in responses to the question, “What abnor-malities are seen in this image?”, where answers comprise vari-ous combinations and permutations of 33 abnormalities, further
complicating the differentiation process among these answers.
For example, the answer “atelectasis, penumothorax” and the
answer “penumothorax, atelectasis” are the same thing, and they
are only slightly different than “penumothorax, atelectasis, and
pleural effusion”.
To mitigate this challenge, our framework employs a divide-and-conquer strategy. Speciﬁcally, we develop a distinct expert
model for each question type. As in MIMIC-DIFF-VQA, we will
train an expert model for the “Abnormality”, “Presence”, “View”,
“Location”, “Type” and “Level” type of questions separately as
shown in the 2nd and 7th rows in Table S1, Supporting
Information. This approach signiﬁcantly narrows the scope of
potential answers, enabling these specialists to concentrate exclu-sively on their respective domains. Moreover, regarding the
“abnormality” question, which essentially involves detecting
abnormalities throughout the entire image, we shift our strategy.
Rather than trying to match answers from an extensive training
set containing a huge amount of responses, we focus on creating
an abnormality detection model tailored speciﬁcally to this
task, akin to multi-label classiﬁcation. This model processes
the image input and generates a list of identiﬁed abnormali-ties, as exempliﬁed in the chest X-ray images. The response
to this question is then formed by simply concatenating the
predicted labels. Consequently, in MIMIC-DIFF-VQA, the
number of possible answers for subsequent “abnormality”
questions is reduced to 25, a volume well-suited for a classiﬁ-cation model.
5.4. Baseline Models
In this work, we consider a state-of-the-are medical VQA model,
MMQ,[21] a state-of-the-art medical DVQA model, EKAID,[10] a
medical domain large vision-language model, med-ﬂamingo,[22]
and three multi-modal LLMs UNIFIED-IO,[14] MiniGPT-v2[15]
and LLaVA[16] as baselines.
5.4.1. MMQ
MMQ[21] is a recently proposed VQA model designed for medical
images, which adopts Model Agnostic Meta-Learning (MAML)
through pretraining multiple meta-models on natural images
and ﬁne-tuning on the medical images.
EKAID
EKAID[10] aligns the high dimensional feature of different X-ray
images through an expert knowledge graph. The model is
designed to adaptively choose either to focus on the subtractive
difference feature between two images or the main image feature
only by utilizing the attention mechanism.
UIO
UNIFIED-IO[14] (UIO) is a uniﬁed vision model designed to han-dle a broad range of vision-language tasks, including VQA, by
standardizing diverse inputs and outputs into a sequence of
tokens, which enables the model to be trained on over 90 differ-ent datasets using a uniﬁed transformer-based architecture.
5.4.2. MiniGPT-v2
MiniGPT-v2[15] is a uniﬁed LLM designed to efﬁciently handle a
variety of vision-language tasks based on Llama2. By using
unique identiﬁers for different vision-language tasks during
training, the model achieves strong performance on multiple
benchmarks.
5.4.3. LLaVa
LLaVA,[16] representing a popular practice for training multi-modal LLMs, combines a vision encoder with a language model,
which utilizes GPT-4 to generate language-image instruction
data for improving the zero-shot capabilities. We incorporate
LLava-v1.5 as a baseline in this work.
5.4.4. Med-Flamingo
Med-Flamingo[22] is a multimodal few-shot text generator adapted
from OpenFlamingo-9B. It is pre-trained on paired and inter-leaved image-text data from medical publications and textbooks.
5.5. Agent Behavior
As illustrated in Figure 3, for questions involving the comparison
of two images, or difference questions, our proposed MultiMedRes
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (10 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 11 -->

follows an iterative pattern. During the initial iteration, the
learner agent formulates a query for the expert models based
on the question only. For the following iterations, the agent
not only considers the difference questions but also integrates
information already acquired from earlier conversations. This
strategy enables the LLM agent to generate the next question
accordingly and determine the appropriate time to cease inqui-ries, thereby avoiding the generation of redundant or irrelevant
questions.
5.6. Experiment Setting
We employ both GPT[19] accessed through the OPENAI API
(https://openai.com/) and LLaMa 2[20] via the Replicate API
(https://replicate.com/) as the learner agents. For the domain-expert models, we integrate MMQ[21] for the VQA tasks and
DenseNet[23] for abnormality detection. More speciﬁcally, we
incorporate gpt-3.5-turbo-0125, gpt-4-1106-preview, and LLaMa2-70B-chat as the learner agents. To enhance the reproducibility
and stability of their performance, we set the temperature param-eter at 0.2 for both LLMs. In terms of specialist agents, we inte-grated the MMQ[21] as the domain-expert VQA model and a
121-layer DenseNet[23] as the multi-label prediction model for
abnormality detection. Regarding the training hyperparameters,
we conducted a grid search to optimize the conﬁgurations, ﬁnding
that a feature dimension of 64 and a learning rate of 0.01 for the
MMQ model slightly outperformed the other setups. Details
of these preliminary experiments are presented in Table S2,
Supporting Information. For other settings, such as the number
of pre-trained modules and the training loss, we adhered to the
conﬁgurations outlined in the original studies and retained their
default values. We train expert models and perform evaluation on
an NVIDIA Tesla P100 GPU with 16 GB memory.
As for the evaluation, following previous work, we use the pop-ular natural language processing metrics BLEU,[24] METEOR,[25]
ROUGE_L,[26] CIDEr[27] for the performance on difference ques-tion answering. For the zero-shot prediction provided by the
LLMs, we report the performance of a single run due to budget
constraints. For other question types, we adhered to the common
practice of using accuracy as the evaluation metric.
Supporting Information
Supporting Information is available from the Wiley Online Library or from
the author.
Acknowledgements
This work was funded in part by the National Science Foundation under
award number IIS-2145625, by the National Institutes of Health under
award number R01AI188576, and by The Ohio State University President’s
Research Excellence Accelerator Grant.
Conﬂict of Interest
The authors declare no conﬂict of interest.
Author Contributions
Zishan Gu: conceptualization (lead); formal analysis (lead); methodology
(lead); writing—original draft (lead); writing—review and editing (lead).
Fenglin Liu: conceptualization (supporting); formal analysis (supporting);
methodology (supporting); writing—review and editing (supporting). Jiayuan
Chen: formal analysis (supporting); validation (supporting); writing—review
and editing (supporting). Changchang Yin: conceptualization (support-ing); methodology (supporting); writing—review and editing (supporting).
Ping Zhang: conceptualization (supporting); funding acquisition (lead);
writing—review and editing (supporting).
Data Availability Statement
The data that support the ﬁndings of this study are openly available in
PhysioNet at https://physionet.org/content/medical-diff-vqa/1.0.0/, refer-ence number 100.
Keywords
AI agent, large language model, multimodal medical reasoning
Received: September 30, 2024
Revised: December 10, 2024
Published online: February 5, 2025
[1] X. Wang, Y. Peng, L. Lu, Z. Lu, M. Bagheri, R. Summers, in 2017 IEEE
Conf. Comput. Vis. Pattern Recogn. (CVPR), IEEE, Honolulu 2017.
[2] A. Johnson, T. Pollard, S. Berkowitz, N. Greenbaum, M. Lungren,
C. Deng, R. Mark, S. Horng, Sci. Data 2019.
[3] J. Irvin, P. Rajpurkar, M. Ko, Y. Yu, S. Ciurea-Ilcus, C. Chute,
H. Marklund, B. Haghgoo, R. Ball, K. Shpanskaya, J. Seekins,
D. A. Mong, S. S. Halabi, J. K. Sandberg, R. Jones, D. B. Larson,
C. P. Langlotz, B. N. Patel, M. P. Lungren, A. Y. Ng, in Proc. AAAI
Conf. Artif. Intell., AAAI, Honolulu 2019.
[4] S. Biswal, C. Xiao, L. Glass, M. B. Westover, J. Sun, in Proc. Web Conf.
2020, ACM, Taipei 2020.
[5] C. Yin, B. Qian, J. Wei, X. Li, in 2019 IEEE Int. Conf. Data Mining
(ICDM), IEEE, Beijing 2019.
[6] F. Liu, X. Wu, S. Ge, W. Fan, Y. Zou, in 2021 IEEE/CVF Conf. Comput.
Vision Pattern Recogn. (CVPR), IEEE 2021.
[7] F. Liu, C. You, X. Wu, S. Ge, S. Wang, X. Sun, in NeurIPS 2021.
[8] X. Zhang, C. Wu, Z. Zhao, W. Lin, Y. Zhang, Y. Zhang, W. Xie, arXiv
preprint arXiv:2305.10415 2023.
[9] Z. Chen, Y. Du, J. Hu, Y. Liu, G. Li, X. Wan, T. Chang, in Int. Conf. Med.
Image Comput. Comput.-Assist. Interv., Springer, Singapore 2022.
[10] X. Hu, L. Gu, Q. An, M. Zhang, L. Liu, K. Kobayashi, T. Harada,
R. M. Summers, Y. ZHu, in KDD ’23: Procv 29th ACM SIGKDD
Conf. Knowledge Discovery Data Mining, ACM, Long Beach 2023.
[11] M. Forbes, C. Kaeser-Chen, P. Sharma, S. Belongie, in Proc. 2019
Conf. Empirical Methods in Natural Language Processing and the 9th
Int. Joint Conf. Natural Language Processing (EMNLP-IJCNLP), ACL,
Hongkong 2019.
[12] H. Jhamtani, T. Berg-Kirkpatrick, in Findings of the Association for
Computational Linguistics: EMNLP 2020, ACL, Brussels 2020.
[13] L. Delrue, R. Gosselin, B. Ilsen, A. V. Landeghem, J. Demey, P. Duyck,
in Comparative Interpretation of CT and Standard Radiography of the
Chest, Springer, Berlin 2011.
[14] J. Lu, C. Clark, R. Zellers, R. Mottaghi, A. Kembhavi, arXiv preprint
arXiv:2206.08916 2022.
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (11 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---

<!-- Page 12 -->

[15] J. Chen, D. Zhu, X. Shen, X. Li, Z. Liu, P. Zhang, R. Krishnamoorthi,
V. Chandra, Y. Xiong, M. Elhoseiny, arXiv preprint arXiv: 2310.09478 2023.
[16] H. Liu, C. Li, Q. Wu, Y. J. Lee, in NeurIPS, New Orleans 2023.
[17] C. Li, C. Li, C. Wong, S. Zhang, N. Usuyama, H. Liu, J. Yang,
T. Naumann, H. Poon, J. Gao, arXiv preprint arXiv:2306.00890 2023.
[18] S. Lee, W. J. Kim, J. Chang, J. C. Ye, arXiv preprint arXiv:2305.11490 2024.
[19] T. Brown, et al., in NeurIPSI 2020.
[20] H. Touvron, et al., arXiv preprint arXiv: 2307.09288 2023.
[21] T. Do, B. X. Nguyen, E. Tjiputra, M. Tran, Q. D. Tran, A. Nguyen, in
MICCAI, Springer, Strasbourg 2021.
[22] M. Moor, Q. Huang, S. Wu, M. Yasunaga, C. Zakka, Y. Dalmia, E. P. Reis,
P. Rajpurkar, J. Leskovec, arXiv preprint arXiv:2307.15189, 2023.
[23] G. Huang, Z. Liu, K. Q. Weinberger, in 2017 IEEE Conf. Comput. Vision
Pattern Recogn. (CVPR), IEEE, Las Vegas 2016.
[24] K. Papineni, S. Roukos, T. Ward, W.-J. Zhu, in ACL ’02: Proc. 40th
Annu. Meet. Assoc. Comput. Linguist., ACL, Philadelphia 2002.
[25] A. Lavie, A. Agarwal, in Proc. Second Workshop Stat. Mach. Transl.,
StatMT, Prague 2007.
[26] C.-Y. Lin, in Text Summarization Branches Out, Association for
Computational Linguistics, Barcelona 2004.
[27] R. Vedantam, C. L. Zitnick, D. Parikh, arXiv preprint arXiv:1411.5726
2015.
[28] O. Thawkar, A. Shaker, S. S. Mullappilly, H. Cholakkal, R. M. Anwer,
S. Khan, J. Laaksonen, F. S. Khan, ACL, Bangkok 2024.
www.advancedsciencenews.com
www.advintellsyst.com
Adv. Intell. Syst. 2025, 7, 2400840
2400840 (12 of 12)
© 2025 The Author(s). Advanced Intelligent Systems published by Wiley-VCH GmbH

---
