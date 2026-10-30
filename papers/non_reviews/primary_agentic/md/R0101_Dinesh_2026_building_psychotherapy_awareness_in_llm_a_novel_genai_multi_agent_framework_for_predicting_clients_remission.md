---
title: "Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework for Predicting Client’s Remission"
first_author: "Dinesh"
year: 2026
doi: "10.1109/ACCESS.2026.3727051"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0101_Dinesh_2026_building_psychotherapy_awareness_in_llm_a_novel_genai_multi_agent_framework_for_predicting_clients_remission.pdf"
total_pages: 14
---

# Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework for Predicting Client’s Remission

**Authors/First Author:** Dinesh  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1109/ACCESS.2026.3727051  
**Source PDF:** [R0101_Dinesh_2026_building_psychotherapy_awareness_in_llm_a_novel_genai_multi_agent_framework_for_predicting_clients_remission.pdf](../pdf/R0101_Dinesh_2026_building_psychotherapy_awareness_in_llm_a_novel_genai_multi_agent_framework_for_predicting_clients_remission.pdf)

---

<!-- Page 1 -->

Received 30 July 2026, accepted 15 August 2026, date of publication 25 August 2026, date of current version 1 September 2026.
Digital Object Identifier 10.1109/ACCESS.2026.3727051
Building Psychotherapy Awareness in LLM:
A Novel GenAI Multi-Agent Framework for
Predicting Client’s Remission
DINESH RIVANKAR
1, TANMAY TULSIDAS VERLEKAR
1, AND ABHIJIT NADKARNI2
1Department of Computer Science and Information Systems, BITS Pilani, K. K. Birla Goa Campus, Zuarinagar, Goa 403726, India
2Centre for Global Mental Health, London School of Hygiene and Tropical Medicine, WC1E 7HT London, U.K.
Corresponding author: Tanmay Tulsidas Verlekar (tanmayv@goa.bits-pilani.ac.in)
ABSTRACT Motivational Interviewing (MI) is a widely recognised therapeutic approach for behaviour
modification in clients suffering from addiction. An important step in evaluating the effectiveness of MI
involves annotating the clients’ utterances and therapists’ behaviour associated with the utterances. Manually
annotating an MI transcript is often time-consuming, whereas automating it with Large Language Models
(LLMs) leads to a drop in quality. This paper advances the use of LLMs in clinical applications by presenting
a novel multi-agent framework for automatically annotating MI transcripts and predicting clients’ remission.
The framework consists of multiple LLM-agents operating in two stages by decomposing the complex task
of predicting clients’ remission into simpler subtasks that individual agents can manage. In stage one, a set
of reasoning agents generate reasons for annotating utterances by adhering to the Motivational Interviewing
Treatment Integrity (MITI). These reasons are used by decision agents to annotate an utterance and create a
MI-aware summary of their decision. The MI-aware summary captures the clients’ motivation and resilience
to change as induced by the therapist. Once the transcript is annotated, stage two begins with another
set of reasoning agents generating reasons for remit or non-remit prediction. A final decision agent then
uses the reasoning to predict clients’ remission. The proposed framework outperforms the state of the art,
achieving 89% annotation accuracy on the AnnoMI dataset. To evaluate the framework’s ability to predict
remission, this paper introduces a novel Clinical MI dataset. The proposed framework achieves 85% accuracy
in predicting remission without any training or fine-tuning.
INDEX TERMS
Large language models, motivational interviewing, multi-agent, remission prediction,
utterance annotation.
I. INTRODUCTION
According to the World Health Organisation (WHO), an esti-mated 2.5 billion people above the age of 15 consume
alcoholic beverages, 1.25 billion people in the world smoked
tobacco, and 296 million people aged 15–64 years use psy-choactive substances [1]. The negative health consequences
of these substances have led the WHO to target reducing their
harmful use by at least 20% by 2030. Treatment of people
who misuse and abuse psychoactive substances involves
medication combined with some form of behavioural therapy
or counselling [2]. One of the strategies adopted by therapists
that strengthens a person’s motivation and commitment
The associate editor coordinating the review of this manuscript and
approving it for publication was Anandakumar Haldorai
.
to change their behaviour is a psychotherapy technique
called Motivational Interviewing (MI) [3]. MI focuses on
eliciting and exploring the person’s own reasons for changing
their behaviour. Thus, detecting willingness to change is
an essential step in estimating the success of MI [4]. The
quality of the MI administered by the therapist and the
willingness to change demonstrated by the person receiving
MI, called a ‘client’, are evaluated using the Motivational
Interviewing Treatment Integrity (MITI) [5]. The evaluation
involves manual annotation of the transcripts by experts. This
can often be time-consuming, hindering the progress that is
possible with MI.
Recent advancements in deep learning (DL) and natural
language processing (NLP) have enabled automatic anno-tation of MI transcripts [6]. The work presented in [6]
VOLUME 14, 2026
 2026 The Authors. This work is licensed under a Creative Commons Attribution 4.0 License.
For more information, see https://creativecommons.org/licenses/by/4.0/
132079

---

<!-- Page 2 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
and [7] demonstrates the automatic annotation of instances in
transcripts where the client expresses a willingness to change.
While other works, such as [8] and [9], demonstrate the
estimation of therapist behaviour by automatically annotating
the therapist’s utterances. While these works operate on text,
others, such as [7], [10], and [11], have explored prosody,
facial, and body expressivity to improve annotation quality.
The advancement in the use of DL models for MI is primarily
limited due to the lack of publicly available datasets. To our
best knowledge, the Anno-MI [6] is the only publicly
available dataset containing annotated MI transcripts. With
the advent of large language models (LLMs), MI transcripts
can now be annotated without training them on MI- specific
datasets [12].
This paper aims to advance the use of AI for psychotherapy.
Specifically, it explores the use of LLMs to annotate MI
transcripts and predict remission in clients undergoing the
psychotherapy technique called MI for addiction. While
LLMs have demonstrated proficiency in general natural
language tasks, their use in automatic annotation of MI
transcripts and predicting clients’ remission remains unex-plored. This paper seeks to determine whether LLMs can
reliably replicate the complex tasks that are performed by
human experts. The solution is the proposed multi-agent
LLM framework that is explicitly ‘‘MI aware’’.
The rest of the paper is organised as follows: Section II
provides a brief introduction to MI. Section III reviews
the state-of-the-art, discussing various models for automatic
MI transcript annotation. Section IV presents the proposed
framework for automatic MI transcript annotation and pre-dicting client remission. Section V presents the experimental
evaluation, describing the datasets considered, the proposed
evaluation metric and the results. Section VI contains a
discussion of the results, and Section VII presents the
conclusion and directions for future work.
II. MOTIVATIONAL INTERVIEWING BACKGROUND
Motivational
Interviewing
(MI)
is
an
evidence-based
approach for supporting behaviour change. Originally
developed for substance use problems, it is now applied
across diverse behavioural and health domains [13]. MI is
designed to help individuals resolve ambivalence and
strengthen internal motivation to change. The approach is
non-prescriptive, emphasising a respectful and collaborative
partnership between therapist and client which focuses on
eliciting the client’s own reasons for change rather than
imposing arguments or directives. The effectiveness of MI is
well established, and outcomes are strongly associated with
how well it is delivered in practice [5].
A core construct in MI is clients’ change language, often
described as ‘Change Talk’, ‘Sustain Talk’, and ‘Neutral
Talk’ [5]. Change Talk refers to clients’ utterances that
express movement toward change, including language that
reflects desire, ability, reasons, need, or commitment to
change. On the other hand, Sustain Talk refers to client
utterances that support maintaining the current behaviour
or that argue against change. Finally, Neutral Talk refers
to clients’ utterances that neither express movement toward
change nor argue for maintaining current behaviour, and
thus falls outside the binary classification of change and
Sustain Talk. The relative balance and evolution of these
language patterns across a session are consistently linked
to treatment and outcomes [14]. When therapist interven-tions strengthen Change Talk while softening Sustain Talk,
treatment outcomes are more favourable. In contrast, when
Sustain Talk dominates, outcomes tend to be poorer. This
view has motivated a large body of research to quantify
therapist behaviour, clients’ utterances, and the relationship
between the two over time [14].
Because MI is skill-based, it can drift in everyday practice.
Hence, the field has developed structured assessment
approaches to evaluate its delivery. One such approach,
MITI, standardises the evaluation of therapist adherence
and competence by annotating transcripts or recordings of
sessions with behavioural markers [5]. This typically involves
annotating therapist utterances as Reflections, Questions,
and inputs, and client utterances into Change Talk, Sustain
Talk, and Neutral Talk. Annotating the utterances is essential
for therapist training, supervision, and quality improvement,
as well as for research, because without accurate annotation,
it
becomes
difficult
to
interpret
outcomes,
compare
interventions, or identify aspects that drive change [5].
III. STATE-OF-THE-ART REVIEW
The use of AI in psychotherapy has been extensively explored
since the early 2010’s, leveraging traditional machine learn-ing (ML) models. They sought to automate the annotation of
client utterances and therapist utterances by extracting audio
linguistic features from therapy transcripts and training super-vised classifiers, such as Support Vector Machines (SVMs)
and Maximum Entropy (MaxEnt) models [15]. These models
represented a significant shift towards automatic annotation
of MI sessions. However, the correlation between expert
annotations and model estimations was low. Tasks such
as estimating therapist behaviour were also achieved using
ML classifiers and feature engineering. Features such as
n-gram frequencies, part-of-speech patterns, and lexical
markers associated with specific therapist behaviours allowed
achieving an annotation accuracy of 80%. A disadvantage
of these models was that they struggled to capture the con-textual, sequential, and relevant aspects of MI as they relied
on bag-of-words or shallow linguistic representations [16].
It reported that while the ML models could reliably annotate
some therapists’ behaviours, their performance decreased
substantially across behaviours that required understanding
subtle context.
The advent of deep learning methods, particularly
Recurrent Neural Networks (RNNs) and Long Short-Term
Memory (LSTM) networks, marked a significant advance in
annotating therapist and client speech [17]. These models
could process text sequentially, enabling them to capture
dependencies between utterances that were essential for
132080
VOLUME 14, 2026

---

<!-- Page 3 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
understanding conversational context significantly better than
n-gram models. However, the results were below the human
expert’s annotations. RNN-based models were also used to
learn representations of therapist empathy from text, enabling
the prediction of treatment outcomes in [9]. The RNNs in this
case were trained to process a single therapist-client inter-action. A neural network then aggregated the RNN’s output
for a session. Apart from classification, works such as [18]
focus on generating real-time feedback to therapists on the
quality of sessions, using deep learning models to process
human speech. Experienced and novice therapists found the
model’s feedback satisfactory, with 83% finding it consistent
with their perceptions of their clinical performance. Such
results motivate the use of deep learning models in aiding
therapists. However, a limitation of these models was that
they were trained on limited amounts of labelled data, which
constrains widespread adoption. DL models such as RNNs
also struggled to maintain contextual information across a
session.
The use of pre-trained large language models (LLMs)
based on the transformer architecture, particularly BERT
(Bidirectional Encoder Representations from Transformers),
addresses some of the limitations of the DL models. Rather
than training the model from scratch on limited training
data, works such as [6] and [19] fine-tuned a pre-trained
BERT model on MI counselling sessions. Among them,
the BERT model in [19] achieved 72% and 70% accuracy
in predicting therapists’ and clients’ behaviour, while the
BERT model in [6] achieved.55 and.72 macro F1 score in
annotating therapists’ and clients’ utterances, respectively.
The results in [6] concluded that the model was biased
by the overrepresentation of Neutral Talk in the dataset.
To identify the most important emotions for predicting
symptom severity and therapeutic alliance in psychotherapy
sessions, work in [20] finetuned a BERT model for emotion
classification. While the model showed moderate predictive
performance, it identified approval, anger, and fear as the
most important emotions for predicting symptom severity.
The emergence of Large Language Models such as GPT has
also allowed works such as [21] and [22] to detect depression
symptoms and psychological distress significantly better than
rule-based models. Work in [21] demonstrated that these
LLMs have the ability to detect depression and suicidal
risk, but require further improvements in performance
and safety before clinical application. Work in [22] also
reported only a 50.8% overlap between models such as
GPT-4 and clinicians in clinical decision-making. Work
in [23] systematically evaluated 15 state-of-the-art LLMs on
mental health knowledge and mental illness diagnosis tasks.
It also concluded that the considered LLMs were unable to
handle complex, nuanced, or ambiguous cases. While most
LLMs were inconsistent in their answers to multiple-choice
questions and often misclassified diagnoses.
Recently, the use of LLM agents has also been explored
for diagnostic assessment. In [24], LLM agents are used
for database generation, disorder prediction and evaluation.
The disorder prediction agent predicts the disorder, generates
a rationale for its decision, and recommends a treatment plan
using retrieval-augmented generation (RAG) and structured
reasoning. While the results look promising, the work has
several limitations, including the use of an LLM to generate
the dataset and to perform evaluations, which biases the
results in favour of the LLM. Work presented in [12] also
uses the RAG, structured reasoning and therapist utterance to
annotate a client utterance as either change, sustain or Neutral
Talk. It also focused on identifying the ‘subtype’ in clients’
utterances using LLMs and compared the results with those
of a human expert. It was observed that the human expert
relied on the MI context present throughout the transcript to
identify the subtypes. They found it challenging to identify
the subtype based on individual utterances.
Following the state-of-the-art review, it can be observed
that traditional machine learning models demonstrated only
the feasibility of automating the annotation of MI transcripts.
The use of models such as finetuned BERT significantly
improved the performance over DL models, such as RNNs.
But fine-tuning often biases them toward the overrepresented
classes in the datasets. Using these models for embeddings
also fails, as they cannot effectively capture MI context. The
state-of-the-art review also discusses the use of LLMs, such
as GPT, in clinical applications, highlighting their limitations
in handling complex, nuanced, and ambiguous clinical cases.
While some propose using RAG and reasoning to improve the
MI context for these LLMs, there is a need to better capture
the MI context available in the transcript.
A. CONTRIBUTION
The limitations of the state-of-the-art motivate the proposed
multi-agent framework. It improves over the state-of-the-art, which treats the MI-transcript annotation task as simple
natural-language text-annotation problems [10], by:
• Splitting the task of annotation between client and
therapist agents: The splitting allows the framework to
decouple the therapist’s and client’s distinct interpre-tations of the MI transcript. The client agents track
the client’s motivation, resistance, and willingness to
change, while the therapist agents track the therapist’s
ability to resolve the client’s ambivalence about change.
• Performing annotation by splitting the task between
reasoning and decision agents: The reasoning agents
in the multi-agent framework create MITI-consistent,
human-interpretable reasons for annotating utterances.
Each reasoning agent generates a reason for a specific
annotation. The decision agents annotate the utterances
by analysing the reasons for every annotation provided
by the respective reasoning agents, along with the
conversation history maintained by the framework.
• Advancing beyond processing a single therapist-client
utterance pair to annotate an utterance using the entire
conversation history: Since the direct generation of a
natural-language summary of past conversations lacks
MI context. The proposed framework generates a
VOLUME 14, 2026
132081

---

<!-- Page 4 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
‘‘MI-aware’’ summary that is significantly more useful
in annotating utterances.
• Presenting a novel dataset, called the Clinical MI
dataset, with verified clinical outcomes for the task of
predicting clients’ remission.
• Extending the proposed framework to perform the
task of predicting clients’ remission. It achieves this
by using remit and non-remit reasoning agents and a
remission decision agent. The reasoning agents operate
over the MI-aware summary of the entire transcript and
annotation statistics to generate human-interpretable,
MITI-consistent reasons for their respective annotations.
The decision agent then predicts the client’s remission
based on the reasons of the two agents.
IV. PROPOSAL
The proposed multi-agent framework is illustrated in
Figure 1. It begins by converting MI transcripts into a struc-tured representation that preserves the conversational order
and speaker roles. It then splits the transcript into sections,
such that each section contains a single turn of the therapist
and the client’s utterances. These sections are sequentially
passed to the proposed framework, which processes them
in two stages. Stage 1 annotates therapists’ behaviour and
clients’ utterances within a single section. It annotates the
utterance by generating MITI-consistent reasons. Stage 1
also builds the MI context-aware conversation history of
annotated sections, called the ‘‘MI-aware summary’’. The
summary is updated after each section to capture the
conversational and MI context. Once the entire transcript is
annotated, Stage 2 uses annotations, MITI-consistent reasons,
and MI-aware summaries to predict clients’ remission. The
section-level analysis allows capturing meaningful, fine-grained details that accumulate as the entire session gets
processed, enabling the prediction of clinical outcomes [25].
Models such as [26] implicitly build such multi-granularity
representations that capture category and domain attributes
while suppressing noisy attributes. In contrast, the proposal
framework explicitly builds MI-aware summaries that are
human-interpretable.
The proposal framework performs reasoning, annotation,
summary generation, and remission prediction using multiple
agents. By dividing the tasks among agents, each agent
can analyse the transcript within its assigned context with
much greater accuracy. The agents are split into reasoning
and decision agents. Each reasoning agent is used to
generate an MITI-consistent human-interpretable reason for
a specific annotation in stage 1 and a reason for remission
and non-remission in stage 2. For instance, a change
talk agent will generate a reason for why every utterance
it encounters should be annotated as change talk. The
decision agent determines the annotation in stage 1 and
predicts remission in stage 2 based on the reasoning of
multiple reasoning agents. The decision agents also generate
a human-interpretable, MI-aware summary that reasoning
agents use as conversational context in stage 1. It also
allows experts to assess the reasoning of the proposed
framework. The proposed multi-agent framework thus differs
significantly from typical LLM ensemble strategies, in which
each agent’s decision is aggregated to reach the final
decision [27].
A. STAGE 1: THERAPIST AND CLIENT UTTERANCE
ANNOTATION
Stage 1 begins by defining a specific persona for the reason-ing agents, restricting them to reason for a single annotation.
It results in Change, Sustain, and Neutral agents for client
reasoning and Reflection, Question, Therapist Input, and
Other agents for therapist behaviour reasoning. Each agent is
provided with instructions grounded in MI terminology. For
instance, in the Change Talk agent, the following instruction
is used: ‘‘You are the Change Talk Agent in a multi-agent
framework designed to analyse therapeutic conversations.
Your sole purpose is to detect and classify utterances that
exhibit motivational language signalling movement toward
change, according to motivational interviewing principles.
Change talk refers to any client statement that favours,
leans toward, or directly advocates behaviour change. It is
considered a reliable indicator of the individual’s motivation
and readiness to transition away from current behaviours.
Change talk can be explicit or subtle and reflects progress
toward change.’’ Next, the context and annotation schema
are specified. Rather than annotating utterances directly,
a closed set of subtypes, along with a few-shot examples
representing the subtype, is provided to anchor each subtype
with linguistic representations. The subtypes for Change
Talk, for instance, include:
• Desire: Expressions of wanting or wishing for change.
• Ability: Statements indicating confidence or capability
to make a change.
• Reasons: Client-provided justifications, benefits, or
arguments for change.
• Need: Expressions highlighting the urgency or impor-tance of change.
• Commitment: Strong statements of intention, decision,
or readiness to change.
Ambiguity is handled through an explicit decision rule set that
defines precedence ordering, resolves conditional language,
and enforces single-label assignment. It uses the strength
hierarchy when multiple cues co-occur in the same utterance.
The decision rules for Change Talk group the subtypes into
preparatory (Desire, Ability, Reasons, Need) and mobilising
(Commitment, Activation, Taking steps). Among mobilising
subtype Commitment indicates future actions represented by
statements such as ‘‘I will’’ and ‘‘I’m going to’’. Activation
indicates readiness, as represented by statements such as
‘‘I’m ready to...’’, and actions already taken are identified
as Taking steps. When the subtypes of both groups co-occur, mobilising subtypes take precedence over preparatory
subtypes. The hierarchy among them is as follows: hierarchy:
Taking steps →Commitment →Activation →Need →
Reasons →Ability →Desire.
132082
VOLUME 14, 2026

---

<!-- Page 5 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
FIGURE 1. Overview of the proposed framework.
To further improve annotation quality, the subtype guides
provide lexical and semantic cues that link common phrases
and intent patterns to each subtype. For instance, semantic
cues for Change Talk include:
• Desire: want, wish, would like; aspiration toward change
target.
• Ability: can, could, able, confident; perceived capability.
• Reasons: because/so that/if...then benefits, drawbacks
avoided; arguments for change.
• Need: need to, have to, must; importance/urgency.
• Commitment: will, promise, decide, plan, intend; firm
intention/decision.
• Activation: ready, prepared, willing, considering next
concrete step.
• Taking steps: any completed action toward change
(scheduled appointment, disposed substances, attended
session).
To enable session-level awareness while annotating a
section, an MI-aware summary is included as the conver-sation history. It allows estimating the utterance annotation
relative to the ongoing conversation between the therapist
and the client. Finally, the output format is specified to
include the annotation decision, the subtype label when
applicable, a direct evidence span quoted from the utterance,
and a confidence score reflecting the clarity and strength
of the supporting evidence. The output format for the
Change Talk thus includes: ‘‘Given an utterance, determine
if it contains Change Talk according to the above criteria.
If so, assign the correct subtype (desire, ability, reasons,
need, or commitment) and provide direct evidence from the
utterance supporting your classification. Assign a confidence
score from 1 to 10 based on the clarity and strength
of evidence for your classification, where 1 is very low
confidence, and 10 is extremely high confidence.’’ The
instruction also asks the agent to only highlight strengths and
positive intent.
The decision to annotate clients’ utterances and therapist
behaviour is performed by the client and therapist decision
agent, respectively. The decision agents use both the thera-pist’s and the client’s utterances as context. The MI-aware
summary is included in the conversation history. The decision
agent’s context also contains the reasoning agent’s score and
reasoning, as illustrated in Fig2. The annotation is performed
by instructing the decision agent to: ‘‘Prioritise emotional
content over agent scores’’. For instance, the client’s decision
agent is instructed to identify emotional markers that
include:
• Commitment/affirmation language →CHANGE (e.g.,
‘‘I don’t drink now’’, ‘‘I want to’’).
• Stress/tension/barriers →SUSTAIN (e.g., ‘‘I was in
tension’’, ‘‘It’s difficult’’).
• General/factual/dismissive tone →NEUTRAL (e.g., ‘‘It
was good’’, ‘‘Nothing new’’).
The decision agents are also instructed to generate reasoning
for the decision, which is passed to reasoning agents as an
MI-aware summary.
B. STAGE 2: CLIENT REMISSION PREDICTION
Once the entire transcript is annotated, the remit and
non-remit reasoning agents are instructed to build a case
for a remit and non-remit decision, respectively. The entire
MI-aware summary is passed as conversation history, and
annotation statistics are passed as context. These statistics
provide a quantitative profile of the client’s motivation and
VOLUME 14, 2026
132083

---

<!-- Page 6 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
FIGURE 2. Illustration of a client decision agent aggregating clients reasoning agents’ reasoning.
the therapist’s style and engagement. The instruction to build
a case for remit, for instance, contains:
• Extract specific CHANGE talk examples from the
conversation.
• Highlight
commitment
statements
and
readiness
indicators.
• Assess therapeutic engagement quality.
• Provide
evidence-based
reasoning
for
treatment
continuation.
• Address Sustain Talk but contextualise it.
The instruction also contains the task of generating a reason
that includes a structured argument, supporting evidence, and
a confidence metric for its position.
The final remission decision agent is instructed to generate
structured, evidence-informed arguments about the client’s
remission, based on the MITI consistent reasons obtained
from the remit and non-remit agents. The decision is framed
as deliberation, tasked with constructing a position-specific
case grounded in both utterance-level annotation and aggre-gated interaction statistics. The decision agent also receives
MI session statistics, including the total number of exchanges,
counts of therapists’ and clients’ annotations, and the
percentages of each. The decision agent’s instruction includes
the task of building a simple, reasonable argument based
on the summary. It breaks the decision process into several
steps. The agent looks for specific motivational talk in the
dialogue by identifying concrete client utterance annotations.
For a remit decision, it pays attention to statements showing
commitment, readiness, and ongoing effort, whereas for a
non-remit decision, it attends more to persistent barriers,
negative emotions, or a pattern dominated by Sustain talk.
The decision agent examines commitment and readiness
signals in more detail. It looks for commitment language
such as ‘‘I will...’’ or ‘‘I’m going to...’’, readiness or
activation such as ‘‘I’m ready’’ or ‘‘I’ve started...’’, and
descriptions of concrete steps already taken toward change.
The decision agent also evaluates the quality of therapeutic
engagement by using therapist annotation. It comments on
reflective listening and validation, the appropriateness of
questioning and exploration, and the presence of constructive
guidance or planning. A higher proportion of reflective
and collaborative techniques supports a remit argument,
whereas limited reflection, highly procedural talk, or weak
guidance can support a non-remit argument. The decision
agent’s output format consists of four parts: its position
as either ‘‘remit’’ or ‘‘non-remit’’; an argument supporting
that decision; the evidence represented as client quotes and
annotation patterns; and the confidence in its decision. The
prompts for the proposed framework are available in the
GitHub repository [28].
V. EVALUATION
To determine optimal agents for the proposed framework,
this paper considers two proprietary LLMs, i.e. Gemini 2.5
Flash [29], GPT 5 [30], and three open-source LLMs, includ-ing qwen3-vl-8b-instruct [31], mixtral-8 × 7b-instruct [32],
llama-3.1-8b-instruct [33]. Next, this paper leverages two
complementary datasets that serve different validation
132084
VOLUME 14, 2026

---

<!-- Page 7 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
purposes. The AnnoMI Dataset [6] is used to evaluate the
framework’s ability to annotate transcripts, while the novel
clinical MI dataset is used to evaluate its ability to predict
clients’ remission.
A. CONSIDERED LLMs
Gemini 2.5 Flash from Google is a general-purpose
LLM optimised for low-latency, high-throughput interactive
tasks [29]. It excels at text comprehension, summari-sation, tool use, multimodal generation and document
analysis across diverse corpora. Its 1M-token context
window and flash attention mechanism enable efficient
long-sequence
processing.
The
Generative
Pre-Trained
Transformer (GPT)-5 [30] is OpenAI’s state-of-the-art
LLM for reasoning, coding and multimodal operations.
It automatically routes queries between a fast default model
and a deeper ‘‘thinking’’ model based on problem complexity.
It generates an explicit chain-of-thought reasoning for
the queries. Qwen3-VL-8B-Instruct is an instruction-tuned
vision-language model that generates responses conditioned
on interleaved text and visual inputs [31]. Its architec-ture incorporates Interleaved-MRoPE for spatiotemporal
embeddings and DeepStack for multi-level visual feature
fusion. The native 256K-token context can be expanded
to 1M, which supports long-document and video analysis.
Mixtral-8 × 7B is a sparse Mixture of Experts (MoE)
transformer with 8 feedforward experts per layer, where
a router selects the top-2 experts per token [32]. This
design yields 47B total parameters, but only 13B are
active per token, achieving 6× faster inference than other
comparable models. Llama-3.1-8B-Instruct is trained on
15T+ tokens with 128K-token context and Grouped-Query
Attention (GQA) support [33]. It defines a standardised
prompt protocol with explicit role headers and control tokens,
enabling reproducible ablations. For all considered LLMs,
the parameters are configured as follows: temperature is set
to 0.2 to balance response diversity with consistency. The
max tokens is set to 20,000 for individual agent responses and
20,000 for comprehensive summaries. Top p is set to 1.0 for
nucleus sampling. These values are empirically determined.
B. AnnoMI DATASET
AnnoMI is a publicly available corpus of expert-annotated
counselling dialogues demonstrating MI. It contains ground-truth annotations for evaluating a framework’s ability to
correctly identify and classify MI behaviours at the utterance
level. Unlike many previous datasets that rely on low-quality
crowdsourced annotations, AnnoMI is distinguished by
high-quality annotations from professional domain experts
with extensive training in MI coding protocols. The dataset
comprises 133 distinct counselling session videos, covering
a diverse range of issues including smoking cessation,
alcohol reduction, weight management, medication adher-ence, increasing activity, reducing drug use, reducing recidi-vism, compliance with rules, asthma management, diabetes
management, and others. These videos are fully transcribed
TABLE 1. Summary of the AnnoMI dataset.
and annotated at the turn level, providing granular annotation
for every utterance by both therapists and clients. The
annotation schema in AnnoMI is derived from the MITI
framework. Client utterances are classified into three primary
categories based on their motivational direction, i.e. Change
Talk, Sustain Talk, and Neutral Talk. Therapist utterances are
similarly associated with therapist behaviour, which includes
Reflection, Question, Therapist Input, and Other.
The sessions in AnnoMI vary significantly in length and
complexity. Among the 133 MI demonstration sessions,
110 are annotated as high-quality MI and 23 as low-quality MI. The quality of annotation reflects the therapist’s
ability to elicit Change Talk implicitly. The dataset contains
13,551 utterances, comprising 6,826 therapist utterances and
6,725 client utterances. The client subset includes 4,217
Neutral Talk, 1,668 Change Talk, and 840 Sustain Talk. The
therapist subset includes 1,954 Questions, 1,717 Reflections,
1,012 Therapist Input utterances, and 2,143 utterances
annotated as Other. The session-level characteristics for the
AnnoMI dataset are summarised in Table 1.
C. CLINICAL MI DATASET
While AnnoMI provides the ground-truth for utterance
annotation, it does not include long-term clinical outcome
data, i.e., whether the client actually succeeded in changing
their behaviour. To address it, this paper introduces the
Clinical MI Dataset collected by Sangath, a mental health
and public health research NGO. Sangath conducted a two-year-long longitudinal study administering MI to clients who
screened positive for harmful drinking using the Alcohol
Use Disorders Identification Test (AUDIT) [34]. AUDIT is
a 10-item screening tool developed by the WHO to identify
excessive drinking, alcohol dependence and consequences of
harmful drinking. An AUDIT score of less than 8 indicates
the absence of alcohol use disorder (AUD). The participants
of this study scored between 12 and 19 during their initial
screening. The participants were male primary care attendees
aged 18 to 65 years. A second screening for AUD was
performed 3 months after administering MI. Each MI session
that led to a reduction in the AUDIT score, indicating the
absence of AUD, was labelled as Remit. The remaining
were labelled as Non-Remit. The study was approved by
the institutional review boards of LSHTM and Sangath and
was overseen by a Trial Steering Committee and a Data
VOLUME 14, 2026
132085

---

<!-- Page 8 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
TABLE 2. Summary of the clinical MI dataset.
Safety Monitoring Committee. Written (or witnessed, for
illiterate participants) informed consent was mandatory for
participation. Audio-recordings were captured of the MI
sessions with participants’ approval. The audio data was
stored on encrypted servers and accessed only by authorised
research personnel, in accordance with a data governance
framework. Among the available audio data, 35 sessions
were de-identified and manually transcribed to create the
ClinicalMI dataset.
Among the 35 transcripts, 12 are labelled as Remit, 20 as
Non-Remit, and 3 sessions are identified as inconclusive
due to missing AUD score, as reported in Table 2. The
current evaluations exclude the three inconclusive tran-scripts, resulting in 32 clinical MI transcripts for predicting
remission in clients. In total, the dataset contains 13,345
utterances, comprising 6,611 therapist utterances and 6,734
client utterances. Therapist and client contributions are well
balanced, with roughly 98.3 and 100.7 utterances per session,
respectively. The dataset does not include utterance-level
annotation.
D. EVALUATION PROTOCOL
Evaluations on the ANNOMI dataset are performed by
splitting it into training and test sets, using an 80-20 split
and a hold-out strategy. It ensures that the training and
test splits are mutually exclusive with respect to the MI
sessions and the issues discussed during MI. It also ensures
that the proposed framework’s evaluation is comparable
to the evaluation of the BERT model in [6], M3TCM
in [35], and GPT-OSS 120B with RAG in [12]. Although a
training set is available, the proposed framework does not
perform any training or fine-tuning. A few sections are used
for a one-time prompt refinement, few-shot selection, and
validation of agent decision rules. The test set is kept strictly
for reporting the evaluation results. The Clinical MI dataset is
used to evaluate the proposed framework’s ability to predict
remission. The Clinical MI dataset lacks ground-truth for
utterance-level annotations and instead contains ground-truth
labels indicating clients’ remission. Since the framework
does not require any training or fine-tuning, the entire dataset
is used for evaluation. The refinement and decision rules for
the agents are retained from the AnnoMI dataset to highlight
the framework’s robustness to domain shift from AnnoMI
to the Clinical MI dataset.
E. RESULTS
The performance of the considered LLMs using the proposed
framework on the ANNOMI dataset is reported in Table 3.
These evaluations are associated with Stage 1 of the proposed
framework. To obtain better insights into the performance
of the proposed framework, the confusion matrix for client
utterance annotation is reported in Table 4 and the confusion
matrix for therapist behaviour annotation is reported in
Table 5. The client utterance annotation results are compared
with the state-of-the-art models in Table 6, and the therapist
behaviour annotation results are compared with the state-of-the-art models in Table 7.
The proposed framework’s performance in predicting
remission is reported in Table 8. It should be noted that since
the results in Table 3 indicate that Gemini 2.5 is the best-performing LLM, it is selected as the default LLM for the
results in Table 8. To the best of our knowledge, no other work
in the current literature predicts remission. Hence, a baseline
is established to demonstrate the capabilities of LLMs
without MI awareness. To obtain the baseline results, the
LLM in Stage 1 is instructed to generate a natural-language
summary of the MI transcript. Stage 2 of the baseline uses
the natural-language summary and the instruction set of the
proposed framework to predict remission. Its results are also
reported in Table 8.
VI. DISCUSSION
This section first compares the performance of the considered
LLMs as agents in the proposed framework for annotating
utterances. It then uses the best-performing LLM within the
proposed framework and compares its results with those of
state-of-the-art models. Finally, it discusses the framework’s
ability to predict clients’ remission.
A. CONSIDERED LLMs
The proposed framework demonstrated strong performance
on the AnnoMI dataset across five different Large Language
Models, when compared to the state-of-the-art. Table 3
summarises the overall performance metrics, reporting
consistency among proprietary LLMs and comparatively
lower performance of the open-source LLMs. However, the
worst-performing LLM with the proposed framework still
performs better than the state-of-the-art embedding models
such as BERT - see Table 6, 7.
In Table 3, Gemini 2.5 Flash reports the best performance,
achieving 90.9% accuracy in client utterance annotation and
86.6% in therapist behaviour annotation. The comparative
analysis reveals a 2.7% point advantage over GPT-5 in
client utterance annotation. GPT-5 exhibits higher error rates
for Sustain Talk annotation, suggesting reduced sensitivity
to resistance markers. GPT-5 has a slight advantage of
2.2% points in the therapist utterances annotation. But,
since detecting Change Talk is an important first step in
predicting clients’ remission, Gemini 2.5 is preferred over
GPT-5. Qwen3-VL 8B achieves the next-best client-utterance
annotation F1 score of 0.86. It is the only open-source LLM
among the considered LLMs that matches the performance
of the proprietary LLMs. Mixtral 8 × 7B and Llama 3.1 8B
perform the worst with client utterance annotation F1 scores
132086
VOLUME 14, 2026

---

<!-- Page 9 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
TABLE 3. Evaluation of considered LLMs using the proposed framework on the AnnoMI dataset.
TABLE 4. Confusion matrix for client utterance annotation using the
proposed framework with gemini 2.5 flash on the AnnoMI dataset.
of 0.77 and 0.65, respectively. It can be observed that
the best-performing LLMs for the annotation task rank
similarly across the following instructions and reasoning
benchmarks [36]. Most considered open-source LLMs rank
significantly lower on those benchmarks. Their inability to
follow instructions and reason effectively results in poor
performance, as reported in Table 3.
In terms of compute, all considered LLM models require
an average of 72 API calls to process the AnnoMI transcripts.
But an instance where the Qwen3-VL 8B and Mixtral
8 × 7B differ from Gemini 2.5 Flash and GPT-5 is in
the tokens they generate. While the Qwen3 VL 8B and
Mixtral 8 × 7B generate between 5,000 and 10,000 tokens,
Gemini 2.5 Flash and GPT 5 generate between 137,000 and
141,000 tokens, respectively. The difference makes using
open-source LLMs in the proposed framework faster and
cheaper than proprietary LLMs. However, Gemini 2.5 Flash
offers the best performance. The proposed framework, using
the Gemini 2.5 Flash, requires an average of 40 minutes to
process an AnnoMI transcript.
B. CLIENT AND THERAPIST UTTERANCES ANNOTATION
The results in Table 6 and 7 compare the proposed
framework with state-of-the-art models. The results indicate a
significant improvement over the state-of-the-art when using
Gemini 2.5 Flash with the proposed framework. To establish
the significance of the proposed framework, results of
few-shot prompting Gemini 2.5 Flash to annotate the client’s
utterance are reported in Table 6. It reports a 0.67 Macro
F1-score. This highlights the Gemini 2.5 Flash LLM’s
inability to understand MI contexts using few-shot examples.
Through the proposed framework, the macro F1 score of
the Gemini 2.5 Flash improves to 0.90, as illustrated in
Figure 3.
In Tables 6 and 7, it can be observed that using LLMs
is significantly better than fine-tuning models such as
BERT [6]. For the client utterance annotation task, the BERT
model achieves a macro F1 score of just 0.55. A second
disadvantage of the BERT model [6] is that it achieves
this score by annotating Neutral Talk successfully with an
F1 score of 0.74, which is the overrepresented class in the
AnnoMI dataset, while annotating Change Talk with an F1
score of just 0.51 and Sustain Talk with an F1 score of 0.39.
The results suggest the model’s inability to encode Change
Talk and Sustain Talk features in its embeddings for the
diverse set of issues that are present in the AnnoMI dataset.
The work presented in [35], called the M3TCM model,
performs better than [6] with a macro F1 score of.66 for
client utterance annotation and a Change Talk annotation F1
score of 0.83. The results are attributed to the use of text and
audio modalities encoded with RoBERTa and AST models,
and to their fusion via shared self-attention. The results can
also be attributed to the M3TCM model’s use of previous
therapist and client utterances that capture conversational
history. While the M3TCM model [35] successfully captures
short-term context from a few utterances, the proposed
framework effectively captures the MI context across the
entire MI transcript in its generated summary, yielding
significantly better results. The MI-aware summaries are
also significantly better than natural language summaries,
as discussed in section VI-C. Finally, the work in [12]
suggests that retrieving few-shot examples with matching
subtypes and including reasoning for the decision are
important for annotating clients’ utterances. Hence, the use
of RAG with GPT-OSS 120B in [12] resulted in a macro F1
score of 0.75. However, in [12], the subtype association is
done implicitly through the retrieval process. The proposed
framework assigns a dedicated reasoning agent for each
client’s talk type. The agent adheres to the MITI to explicitly
identify the talk type subtype, while also being aware of
the MI context in the conversation history. The reasons are
passed to a decision agent, which contrasts them to make an
MITI-consistent annotation. It should also be noted that the
decision agent uses input from therapist agents to factor in
the therapist’s behaviour that induces the client’s response.
The reasoning and decision agents allow the proposed
framework to achieve a client-utterance macro F1 score
of 0.90.
In
performing
therapist’s
behaviour
annotation,
the
M3TCM model [35] achieves a significantly higher F1 score
of 0.83. However, its F1 score drops to 0.80 when the audio
modality is omitted. The results suggest that audio cues are
important for annotating the therapist’s utterances in [35].
The proposed framework achieves an F1 score of 0.86.
without the audio modality, indicating that making LLMs
MI-context-aware and MITI-consistent is more significant
than capturing audio cues.
VOLUME 14, 2026
132087

---

<!-- Page 10 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
TABLE 5. Confusion matrix for therapist utterances annotation using the proposed framework gemini 2.5 flash on the AnnoMI dataset.
TABLE 6. Comparison of F1 scores of the proposed framework with the state-of-the-art models in annotating clients’ utterance for the AnnoMI dataset.
TABLE 7. Comparison of F1 scores of the proposed framework with the state-of-the-art models in annotating therapist utterances for the AnnoMI Dataset.
TABLE 8. Confusion matrix for remission prediction using the proposed framework and gemini 2.5 flash.
FIGURE 3. Comparison of Macro F1 Scores of the Proposed Framework with the State-of-the-Art Models for client utterance and therapist behaviour
annotation from the AnnoMI Dataset.
132088
VOLUME 14, 2026

---

<!-- Page 11 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
To further understand the strengths, an error analysis
is performed on the proposed framework. It suggests that
Change Talk utterances are misclassified as Neutral Talk
in 6.45% of cases -see Table 4. An example of such an
instance is: ‘‘I know I should probably cut back on my
drinking, but I haven’t really done anything about it yet.’’,
where the motivational direction remains ambiguous, leading
to the error. Neutral Talk is incorrectly annotated as both
change and Neutral Talk in 6.86% of cases. Examples of such
cases include: ‘‘Most evenings I just sit at home and have
a couple of beers while watching TV.’’, where interpreting
factual statements containing subtle motivational markers can
be challenging. In 9.26% of cases, the proposed framework
annotates sustained talk as Neutral Talk. In examples such
as ‘‘Drinking is the only thing that helps me relax after
work, so I don’t see a real reason to stop right now.’’, it can
be observed that distinguishing passive disagreement from
active resistance can be difficult.
The confusion matrix for the therapist annotation reports
that the proposed framework’s accuracy varies more sig-nificantly across behaviours - see Table 5. Reflection is
annotated correctly with an accuracy of 87.1%. Significant
errors occur when therapists use closed Reflections that
also function as Questions, as in the case of ‘‘So you’ve
been trying to cut down?.’’ The utterance blends question-ing and reflecting, making it difficult to annotate. Some
Reflections are interpreted by the proposed framework as
direct information giving. In the example ‘‘So what I hear
is that drinking has become your main way to cope with
stress at the end of the day.’’, the statement that reframes the
client’s utterance is mistaken for a new clinical interpretation.
Question annotation achieved an accuracy of 81.2%, mostly
due to confusion with Reflections. The confusion occurs
because in a few instances, questions embedded in educa-tional content are incorrectly annotated as Therapist Input.
Therapist input annotation, on the other hand, achieved an
accuracy of 88.7%, demonstrating clear separation of direct
information-giving from other types. And finally, Other,
containing affirmations and autonomy support, is easily
annotated by the proposed framework with an accuracy
of 92.3%. Overall, the framework performed best on less
frequent, single-purpose utterances, while struggling with
common multi-functional utterances that blend questioning
with reflection or mix education with motivation, suggesting
a need to further disambiguate such utterances.
C. CLIENT REMISSION
Across section VI-B, the client annotation performance is
particularly significant because accurate detection of Change
Talk, compared to Sustain Talk, is associated with client
remission [14]. The proposed framework’s evaluation of
predicting remission is reported in Table 8. The evaluation
is performed on the novel Clinical MI dataset presented
in section V-C. Since, to our best knowledge, no other
work attempts this, a baseline is created by instructing the
Gemini 2.5 flash to generate summaries of the transcript and
using them to predict remission. The generated summaries
lack MI context and can be considered natural language
summaries. In contrast, the summaries generated by the
proposed framework are MI-aware. Since the ground-truth
utterance annotations are unavailable in the Clinical MI
dataset, the proposal framework’s annotation success depends
on its adherence to MITI.
The proposed framework with Gemini 2.5 Flash LLM
achieves 85% accuracy. In instances where the proposed
framework fails, it usually overweights isolated expressions
of Change Talk and underestimates the client’s persistent
uncertainty about changing their behaviour. For example,
a client who repeatedly reported ongoing heavy drinking,
acknowledged only vague ‘plans to cut down someday’,
and showed no concrete behaviour change got predicted
as remission by the proposed framework. However, the
MI-aware summary effectively captured these instances,
which are relevant to evaluating a client’s remission. The
result is a significant improvement over the baseline with the
Gemini 2.5 Flash, which achieves an accuracy of just 58%.
The difference in accuracy can be attributed to differences
between the NLP summaries used by the baseline and the
MI-aware summaries generated by the proposed framework.
The NLP summaries lack MI-aware conversational context
and adherence to MITI. Without accurately capturing the
change and Sustain Talk context, NLP summaries do not
aid the LLM in predicting remission. They effectively
classify all cases as remit. Figure 5, illustrates a comparison
between the two summaries. The baseline also captures
the client’s motivation to change in its summary, since the
instructions for the baseline and the proposed framework
for generating a summary are the same. What the baseline
lacks are the reasoning and decision agents in stage 1,
annotating the client’s utterances, tracking conversation and
updating summaries while being MI context-aware. The
baseline, thus, is unable to effectively differentiate between
instances of change and sustain talk, misreporting most
sustain talks as indicators of the client’s motivation to change.
The baseline is also unable to track portions of sustain
and change talks within a session, which are indicators of
remission. Finally, the baseline is also unable to track possible
softening of sustain talk as the MI session progresses.
Combined, the baseline labels most transcripts as Remit.
The proposed framework’s MI context-aware summaries,
in contrast, enable successful prediction of remission with an
accuracy 85%.
To better understand the proposed framework’s perfor-mance, Figure 4(a) presents its ROC operating points. It also
presents a comparison between the proposed framework
and the baseline with respect to its precision and recall.
The baseline achieves a true positive rate of 1.00 and a
false positive rate of 0.83, resulting in a precision of 0.42.
It is marginally better than 0.375, which is obtained by
predicting remit for every client in the dataset. The proposed
framework, in contrast, achieves a false positive rate of
0.11, a precision of 0.82 and a recall of 0.82. These results
VOLUME 14, 2026
132089

---

<!-- Page 12 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
FIGURE 4. ROC and Precision-Recall operating points for predicting remission using the baseline and proposed framework.
FIGURE 5. Summary generated by the baseline (left) and the proposed framework (right) to predict the client’s remission.
motivate the use of the proposed framework to predict
remission and underscore the importance of building MI
context as an essential step for using LLMs in clinical
applications.
This paper further explores the association between
predicting remission and a higher proportion of Change Talk
annotations in the MI transcripts. A measurable difference
can be observed in the annotation of clients’ utterances
between remit and non-remit cases. Remit cases exhibit a
higher mean Change Talk of 34.5% compared to 26.0% in
non-remit cases, which is a difference of 8.5% -see Table 9.
Mean Neutral Talk is lower in remit cases at 51.7% versus
132090
VOLUME 14, 2026

---

<!-- Page 13 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
TABLE 9. Clients’ utterance annotation statistics for remit and non-remit
prediction on Clinical MI dataset.
59.8% in non-remit cases. It suggests that clients who do
not remit allocate more time discussing non-motivational
content. The mean Sustain Talk for remit and non-remit cases
is 13.3% and 14.3%, respectively. Although the Sustain Talk
is similar in both cases, the change-to-sustain ratio is higher
in remitting clients (2.58) than in non-remitting clients (1.82).
These results support the claim that greater motivation toward
change leads to remission.
VII. CONCLUSION
This paper advances the use of LLMs in psychotherapy by
presenting a novel framework for automated annotation of MI
transcripts and predicting client remission. It demonstrates
that LLMs lack the necessary MI context and adherence
to MITI, making them unreliable for these tasks. The pro-posal, through the framework, builds MI-aware conversation
summary and MITI-consistent reasoning for the considered
LLMs. It achieves it through multiple reasoning and decision
agents. The reasoning agents generate reasons to annotate
an utterance by adhering to MITI. The decision agents
annotate clients’ utterances and therapists’ behaviour based
on the reasoning of the reasoning agents. The decision agents
also generate MI-aware summaries that capture clients’
motivation and resistance to change as induced by the
therapist rather than just conversational history. In stage 2
of the proposed framework, the MI-aware summaries and
annotations from stage 1 are used by reasoning agents to
generate reasons for clients’ remission and non-remission.
The reasoning is then used by the decision agents to predict
remission. The proposed framework outperforms the state-of-the-art, achieving an average annotation accuracy of 88% and
remission prediction accuracy of 86%.
Another contribution of this paper is the introduction of the
novel clinical MI dataset specifically curated for remission
outcome prediction. It addresses the lack of high-quality MI
transcripts linked to verified clinical outcomes. However,
compared to the AnnoMI dataset, the Clinical MI dataset
is relatively small, containing 35 transcripts. As a part of
future work, the dataset will be expanded to include multi-site
data representing diverse clinical populations, therapists,
and behavioural targets. It will include longer-term clinical
outcomes beyond three-month remission, enabling prediction
of sustained recovery and relapse trajectories. It will allow
dynamic modelling of change processes across therapy
sessions rather than treating each session independently.
Beyond the dataset, there is significant scope to further
improve the proposed framework. Datasets such as AnnoMI
include not only audio but video recordings of the MI
sessions. With advances in multimodal LLMs, exploring
multiple modalities to further improve annotation accuracy
is a promising future direction. Rather than just annotating,
capturing emotional cues for voice inflexion and face expres-sion can be an excellent indicator of the client’s emotional
state when responding to a therapist. This emotional state is
difficult to infer from text. Thus, text annotated as Change
Talk might not accurately indicate the client’s willingness to
change, but their emotional state might. The use of audio
modality will also allow access to more datasets, as most
MI sessions are recorded and only a small portion of those
recordings gets transcribed. Many of the clients to whom
MI is administered are non-English speakers. Advancing the
use of AI for such communities is also an essential future
direction.
REFERENCES
[1] World Health Organization. (2024). Global Status Report on Alcohol and
Health and Treatment of Substance Use Disorders, Geneva, Switzerland.
[2] N. D. Volkow, L. Chang, G.-J. Wang, J. S. Fowler, D. Franceschi,
M. Sedler, S. J. Gatley, E. Miller, R. Hitzemann, Y.-S. Ding, and J. Logan,
‘‘Loss of dopamine transporters in methamphetamine abusers recovers
with protracted abstinence,’’ J. Neurosci., vol. 21, no. 23, pp. 9414–9418,
Dec. 2001.
[3] W. R. Miller and S. Rollnick, Motivational Interviewing: Helping People
Change. New York, NY, USA: Guilford Press, 2012.
[4] S. Rubak, A. Sandbæk, T. Lauritzen, and B. Christensen, ‘‘Motivational
interviewing: A systematic review and meta-analysis,’’ Brit. J. Gen. Pract.,
vol. 55, no. 513, p. 305, 2005.
[5] T. B. Moyers, L. N. Rowell, J. K. Manuel, D. Ernst, and J. M. Houck, ‘‘The
motivational interviewing treatment integrity code (MITI 4): Rationale,
preliminary reliability and validity,’’ J. Substance Abuse Treatment, vol. 65,
pp. 36–42, Jun. 2016.
[6] Z. Wu, S. Balloccu, V. Kumar, R. Helaoui, D. R. Recupero, and D. Riboni,
‘‘Creation, analysis and evaluation of AnnoMI, a dataset of expert-annotated counselling dialogues,’’ Future Internet, vol. 15, no. 3, p. 110,
Mar. 2023.
[7] Y. I. Nakano, E. Hirose, T. Sakato, S. Okada, and J.-C. Martin,
‘‘Detecting change talk in motivational interviewing using verbal and
facial information,’’ in Proc. Int. Conf. Multimodal Interact., Nov. 2022,
pp. 5–14.
[8] B. Xiao, D. Can, J. Gibson, Z. E. Imel, D. C. Atkins, P. Georgiou, and
S. S. Narayanan, ‘‘Behavioral coding of therapist language in addiction
counseling using recurrent neural networks,’’ in Proc. Interspeech,
Sep. 2016, pp. 908–912.
[9] J. Gibson, D. Can, B. Xiao, Z. E. Imel, D. C. Atkins, P. Georgiou,
and S. Narayanan, ‘‘A deep learning approach to modeling empathy in
addiction counseling,’’ Commitment, vol. 111, p. 21, 2016.
[10] L. Galland, C. Pelachaud, and F. Pecune, ‘‘Seeing and hearing what has
not been said: A multimodal client behavior classifier in motivational
interviewing with interpretable fusion,’’ in Proc. IEEE 18th Int. Conf.
Autom. Face Gesture Recognit. (FG), May 2024, pp. 1–9.
[11] L. Tavabi, K. Stefanov, L. Zhang, B. Borsari, J. D. Woolley, S. Scherer,
and M. Soleymani, ‘‘Multimodal automatic coding of client behavior
in motivational interviewing,’’ in Proc. Int. Conf. Multimodal Interact.,
Oct. 2020, pp. 406–413.
[12] R. Dinesh, V. Tanmay, Tulsidas, and N. Abhijit, ‘‘Annotating motivational
interviewing transcripts using large language models,’’ in Proc. Int. Conf.
Artif. Intell. Med. Cham, Switzerland: Springer, 2026, pp. 22–32.
[13] G. Bischof, A. Bischof, and H.-J. Rumpf, ‘‘Motivational interviewing:
An evidence-based approach for use in medical practice,’’ Deutsches
Ärzteblatt Int., vol. 118, no. 7, p. 109, 2021.
[14] M. Magill, M. H. Bernstein, A. Hoadley, B. Borsari, T. R. Apodaca,
J. Gaume, and J. S. Tonigan, ‘‘Do what you say and say what you are
going to do : A preliminary meta-analysis of client change and sustain talk
subtypes in motivational interviewing,’’ Psychotherapy Res., vol. 29, no. 7,
pp. 860–869, Oct. 2019.
VOLUME 14, 2026
132091

---

<!-- Page 14 -->

D. Rivankar et al.: Building Psychotherapy Awareness in LLM: A Novel GenAI Multi-Agent Framework
[15] B. Xiao, C. Huang, Z. E. Imel, D. C. Atkins, P. Georgiou, and
S. S. Narayanan, ‘‘A technology prototype system for rating therapist
empathy from audio recordings in addiction counseling,’’ PeerJ Comput.
Sci., vol. 2, p. e59, Jun. 2016.
[16] D. Can, R. A. Marín, P. G. Georgiou, Z. E. Imel, D. C. Atkins,
and S. S. Narayanan, ‘‘‘It sounds like’: A natural language processing
approach to detecting counselor reflections in motivational interviewing,’’
J. Counseling Psychol., vol. 63, no. 3, p. 343, 2016.
[17] M. Tanana, K. Hallgren, Z. Imel, D. Atkins, P. Smyth, and V. Srikumar,
‘‘Recursive neural networks for coding therapist and patient behavior in
motivational interviewing,’’ in Proc. 2nd Workshop Comput. Linguistics
Clin. Psychol., Linguistic Signal Clin. Reality, 2015, pp. 71–79.
[18] Z. E. Imel, B. T. Pace, C. S. Soma, M. Tanana, T. Hirsch, J. Gibson,
P. Georgiou, S. Narayanan, and D. C. Atkins, ‘‘Design feasibility of
an automated, machine-learning based feedback system for motivational
interviewing,’’ Psychotherapy, vol. 56, no. 2, pp. 318–328, Jun. 2019.
[19] M. Pellemans, S. Salmi, S. Mérelle, W. Janssen, and R. van der
Mei, ‘‘Automated behavioral coding to enhance the effectiveness of
motivational interviewing in a chat-based suicide prevention helpline:
Secondary analysis of a clinical trial,’’ J. Med. Internet Res., vol. 26,
Aug. 2024, Art. no. e53562.
[20] C. Lalk, K. Targan, T. Steinbrenner, J. Schaffrath, S. Eberhardt,
B. Schwartz, A. Vehlen, W. Lutz, and J. Rubel, ‘‘Employing large language
models for emotion detection in psychotherapy transcripts,’’ Frontiers
Psychiatry, vol. 16, May 2025, Art. no. 1504306.
[21] S. K. Lho, S.-C. Park, H. Lee, D. Y. Oh, H. Kim, S. Jang, H. Y. Jung,
S. Y. Yoo, S. M. Park, and J.-Y. Lee, ‘‘Large language models and text
embeddings for detecting depression and suicide in patient narratives,’’
JAMA Netw. Open, vol. 8, no. 5, May 2025, Art. no. e2511922.
[22] R. H. Perlis, J. F. Goldberg, M. J. Ostacher, and C. D. Schneck, ‘‘Clinical
decision support for bipolar depression using large language models,’’
Neuropsychopharmacology, vol. 49, no. 9, pp. 1412–1416, Aug. 2024.
[23] Y. Xu, Z. Fang, W. Lin, Y. Jiang, W. Jin, P. Balaji, J. Wang, and T. Xia,
‘‘Evaluation of large language models on mental health: From knowledge
test to illness diagnosis,’’ Frontiers Psychiatry, vol. 16, Aug. 2025,
Art. no. 1646974.
[24] M. C. Ozgun, J. Pei, K. Hindriks, L. Donatelli, Q. Liu, and J. Wang, ‘‘Trust-worthy AI psychotherapy: Multi-agent LLM workflow for counseling and
explainable mental disorder diagnosis,’’ in Proc. 34th ACM Int. Conf. Inf.
Knowl. Manage., Nov. 2025, pp. 2263–2272.
[25] Z. Chen, N. Flemotomos, K. Singla, T. A. Creed, D. C. Atkins,
and S. Narayanan, ‘‘An automated quality evaluation framework of
psychotherapy conversations with local quality estimates,’’ Comput.
Speech Lang., vol. 75, Sep. 2022, Art. no. 101380.
[26] Z. Chen, J. Wu, Z. Deng, and H.-Z. Huang, ‘‘Learning category-invariant disentangled features for domain generalization in machine
fault diagnosis,’’ IEEE/ASME Trans. Mechatronics, pp. 1–11, 2026, doi:
10.1109/TMECH.2026.3666385.
[27] Z. Chen, X. Lu, J. Li, P. Chen, Z. Li, K. Sun, Y. Luo, Q. Mao, M. Li,
L. Xiao, D. Yang, X. Huang, Y. Ban, H. Sun, and P. S. Yu, ‘‘Harnessing
multiple large language models: A survey on LLM ensemble,’’ 2025,
arXiv:2502.18036.
[28] R. Dinesh. (2026). Multi-Agent MI Framework. [Online]. Available: https:
//github.com/dineshrivankar/multi-agent-mi-framework
[29] G. Comanici et al., ‘‘Gemini 2.5: Pushing the frontier with advanced
reasoning, multimodality, long context, and next generation agentic
capabilities,’’ 2025, arXiv:2507.06261.
[30] A. Singh et al., ‘‘OpenAI GPT-5 system card,’’ 2025, arXiv:2601.03267.
[31] S. Bai et al., ‘‘Qwen3-VL technical report,’’ 2025, arXiv:2511.21631.
[32] A. Q. Jiang et al., ‘‘Mixtral of experts,’’ 2024, arXiv:2401.04088.
[33] A.
Grattafiori
et
al.,
‘‘The
llama
3
herd
of
models,’’
2024,
arXiv:2407.21783.
[34] T. F. Babor, J. C. Higgins-Biddle, J. B. Saunders, and M. G. Monteiro,
‘‘Audit: The alcohol use disorders identification test: Guidelines for use
in primary health care,’’ World Health Organization, Geneva, Switzerland,
Tech. Rep. WHO/MSD/MSB/01.6a, 2001.
[35] S. M. Hossain, J. Alexandersson, and P. Müller, ‘‘M3TCM: Multi-modal multi-task context model for utterance classification in motivational
interviews,’’ in Proc. Joint Int. Conf. Comput. Linguistics, Lang. Resour.
Eval. (LREC-COLING), 2024, pp. 10872–10879.
[36] (2026). Artificial Analysis: Model Leaderboards. Accessed: Apr. 4, 2026.
[Online]. Available: https://artificialanalysis.ai/leaderboards/models
DINESH RIVANKAR received the M.S. degree in
information technology from Goa University, Goa,
India, in 2008, and the M.B.A. degree in financial
technology from the Birla Institute of Technology
and Science, Pilani, India, in 2025. He is currently
pursuing the Ph.D. degree with BITS Pilani K K
Birla, Goa campus, India.
He has more than 17 years of professional
experience in artificial intelligence and software
engineering, with a focus on enterprise-scale
deployments across the banking and financial services, cybersecurity,
and enterprise automation domains. He holds professional certifications
from IBM in data science, cloud-native technologies, blockchain, and
cryptographic systems. He has also made active contributions to open-source projects in the area of artificial intelligence and blockchain. His
research interests include data science and its applications in medical science,
with particular emphasis on AI-driven diagnostics and intelligent healthcare
systems.
TANMAY TULSIDAS VERLEKAR received the
M.Tech. degree in computer science from the
University of Goa, India, in 2015, and the Ph.D.
degree in electrical and computer engineering
from Instituto Superior Técnico, Lisbon, Portugal,
in 2019. From 2014 to 2019, he was a Researcher
with
Instituto
de
Telecomunicações,
Lisbon.
From 2019 to 2020, he was a Postdoctoral
Researcher with Instituto de Sistemas e Robótica,
Lisbon. Since 2020, he has been an Assistant
Professor with the Department of Computer Science and Information
Systems, BITS Pilani, K. K. Birla Goa Campus, India. He is the author
of more than 20 articles. His research interests include computer vision,
biomechanics, medical imaging, deep learning, and large language models.
ABHIJIT NADKARNI is currently an NIHR
Professor of global health research with the
London School of Hygiene and Tropical Medicine
(LSHTM), U.K. He is also the Co-Director of the
Centre for Global Mental Health, LSHTM, and
King’s College London. He is an Addiction Psy-chiatrist and a Global Mental Health Researcher
conducting research aimed at developing and
evaluating interventions for increasing access to
mental healthcare in low-resource settings. His
host institution in India is Sangath, a mental health research NGO, where
he is the Director of the Addictions Research Group. He has trained at Goa
Medical College, South London and Maudsley NHS Foundation Trust, U.K.,
King’s College London, and LSHTM. He is actively involved in the capacity
building of mental health researchers and lay health workers in India and
overseas (e.g., Nepal, Kenya, and Uganda). He teaches on various M.Sc.
courses (global mental health, public health policy) at the LSHTM, and is the
Course Director for the annual short course on leadership in mental health
in India. He also works actively to influence policy through my roles on
the State Mental Health Authority for Goa, the State Mental Health Policy
drafting committee for Maharashtra, and the task force of the Ministry of
Health and Family Welfare that developed the mental health operational
guidelines for the Ayushman Bharat Program.
132092
VOLUME 14, 2026

---
