---
title: "OEMA: ontology-enhanced multi-agent collaboration framework for zero-shot clinical named entity recognition."
first_author: "Tao"
year: 2026
doi: "10.1093/jamiaopen/ooag049"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0324_Tao_2026_oema_ontology_enhanced_multi_agent_collaboration_framework_for_zero_shot_clinical_named_entity_recognition.pdf"
total_pages: 13
---

# OEMA: ontology-enhanced multi-agent collaboration framework for zero-shot clinical named entity recognition.

**Authors/First Author:** Tao  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1093/jamiaopen/ooag049  
**Source PDF:** [R0324_Tao_2026_oema_ontology_enhanced_multi_agent_collaboration_framework_for_zero_shot_clinical_named_entity_recognition.pdf](../pdf/R0324_Tao_2026_oema_ontology_enhanced_multi_agent_collaboration_framework_for_zero_shot_clinical_named_entity_recognition.pdf)

---

<!-- Page 1 -->

OEMA: ontology-enhanced multi-agent collaboration 
framework for zero-shot clinical named entity 
recognition
Xinli Tao, BS, Xin Dong, MS*, , Qiang Zhu, PhD, Xuezhong Zhou, PhD*,
Department of Artificial Intelligence, School of Computer Science & Technology, Beijing Jiaotong University, Beijing, 100044, China
*Corresponding authors: Xin Dong, MS, Department of Artificial Intelligence, School of Computer Science & Technology, Beijing Jiaotong University, No. 3 
Shangyuan Village, Haidian District, Beijing, 100044, Beijing, China (x_dong@bjtu.edu.cn) and Xuezhong Zhou, PhD, Department of Artificial Intelligence, 
School of Computer Science & Technology, Beijing Jiaotong University, No. 3 Shangyuan Village, Haidian District, Beijing, 100044, Beijing, China 
(xzzhou@bjtu.edu.cn)
Abstract 
Objective: With the rapid growth of unstructured clinical narratives in electronic health records (EHRs), clinical named en­
tity recognition (NER) has become a crucial technique for extracting structured medical information. However, traditional 
supervised models such as CRF and BioClinicalBERT rely on costly manual annotations. Although large language model 
(LLM)-based zero-shot NER reduces the dependency on labeled data, challenges remain in aligning example selection with 
task granularity and in effectively integrating prompt design with self-improvement frameworks.
Materials and Methods: To address these limitations, we propose OEMA, a novel zero-shot clinical NER framework based 
on ontology-enhanced multi-agent collaboration. OEMA consists of three core components: (1) a self-annotator that au­
tonomously generates candidate examples; (2) a discriminator that leverages SNOMED CT to filter token-level examples 
based on clinical relevance; and (3) a predictor that incorporates entity-type descriptions to enhance inference consis­
tency and accuracy.
Results: Experimental results on three benchmark datasets, including the real-world I2B2 2010 dataset alongside 
MTSamples and VAERS, demonstrate that OEMA consistently outperforms existing zero-shot baselines under exact-match 
evaluation across multiple backbone LLMs (including gpt-3.5, gpt-4.1, and gemini-2.5-flash). Moreover, under relaxed-match criteria, OEMA performs comparably to the supervised BioClinicalBERT model while significantly outperforming the 
traditional CRF method.
Discussion: OEMA integrates ontology-guided reasoning with multi-agent collaboration to address two key challenges in 
zero-shot clinical NER: granularity mismatch and prompt-self-improvement integration. Ablation studies indicate that 
ontology-based filtering reduces noise and improves semantic alignment, helping to bridge the style gap between syn­
thetic data and real-world clinical narratives.
Conclusion: OEMA advances zero-shot clinical NER and achieves performance approaching supervised models under 
relaxed-match criteria. Future work will focus on continual learning, open-domain adaptation, negation and assertion sta­
tus detection, and multilingual generalization to further expand its applicability in clinical NLP.
Key words: medical ontology, clinical natural language processing, zero-shot learning, named entity recognition, multi-agent systems 
Lay Summary 
Electronic Health Records (EHRs) contain valuable patient information, but extracting it automatically is challenging. A 
technology called clinical Named Entity Recognition (NER) finds medical terms like diseases and treatments in text. 
Usually, training Artificial Intelligence (AI) to do this requires humans to manually label thousands of examples, which is 
slow and expensive. Newer Large Language Models (LLMs) can work without this manual labeling (a method called “zero-shot” learning), but they often make mistakes or get confused by complex medical language. To fix this, we created 
OEMA, a new computer framework. Instead of one AI doing all the work, OEMA uses three specialized AI “agents” that 
Received: November 20, 2025. Revised: March 2, 2026. Accepted: March 23, 2026 
© The Author(s) 2026. Published by Oxford University Press on behalf of the American Medical Informatics Association.   
This is an Open Access article distributed under the terms of the Creative Commons Attribution-NonCommercial License (https://creativecommons.org/licenses/by-nc/4.0/), which permits non-commercial re-use, distribution, and reproduction in any medium, provided the original work is properly cited. For commercial re-use, please contact reprints@oup.com for reprints and translation rights 
for reprints. All other permissions can be obtained through our RightsLink service via the Permissions link on the article page on our site—for further information please contact journals. 
permissions@oup.com. 
JAMIA Open, 2026, 9(3), ooag049 
https://doi.org/10.1093/jamiaopen/ooag049 
Research and Applications

---

<!-- Page 2 -->

work together like a team. They automatically generate their own examples, use a standard medical dictionary to pick 
the most relevant ones, and guide the main AI to accurately spot medical terms. We tested OEMA on three medical data­
sets. It performed better than other zero-shot methods and almost as well as older models that require extensive human 
labeling. The proposed system makes it easier and cheaper to build smart medical tools, helping healthcare professionals 
analyze patient records faster without the heavy cost of manual data preparation.
Introduction
Electronic health records (EHRs) contain vast amounts of un­
structured clinical information, including clinical notes, and this 
type of information is of great value to clinical experts,1 for 
which many studies have been devoted to the problem of clini­
cal information extraction.2 A key aspect in the extraction of 
clinical information is named entity recognition (NER), which is 
focused on identifying specific concepts such as medical prob­
lems, treatments, and examinations.3 Early clinical natural lan­
guage processing systems typically relied on predefined lexical 
resources and syntactic/semantic rules derived from manual 
analysis of large amounts of text.4 In the last decade, machine 
learning-based approaches (eg, CRF5) have become increasingly 
popular.6 In recent years, transfer learning-based models (eg, 
BioClinicalBERT7) have been applied to the task of clinical 
named entity recognition, showing improved performance with 
fewer annotated samples,8 but also requiring time-consuming 
development of annotated corpora by clinical experts.9
Recently, with the advancement of large language models 
(LLMs), the task of NER has also ushered in new research direc­
tions and application possibilities.10–12 Owing to their vast 
search space and large-scale pre-training data, LLMs show great 
potential for zero-shot NER, as evidenced by recent empirical 
studies.13 In the context of this study, “zero-shot” strictly refers 
to the requirement of zero manually annotated data. During the 
actual inference phase, our Predictor dynamically utilizes “self-annotated few-shot” examples automatically explored and gen­
erated by the multi-agent mechanism from an unlabeled corpus. 
Existing work has proceeded along two main avenues: first, 
prompt-engineering methods that construct more effective 
zero-shot prediction prompts to enhance LLMs’ generalization 
to out-of-distribution (OOD) knowledge14–16; and second, self-improvement frameworks that use the LLM’s own generated 
self-consistency scores17 to automatically label unlabeled data, 
thereby building a self-annotated corpus and improving perfor­
mance at inference time through self-annotated few-shot in-context learning (ICL).18,19 As shown in Figure 1, despite these 
advances, current zero-shot NER methods still face two chal­
lenging problems:
· Challenge 1: The mismatch between example selection and 
task granularity. In self-improvement frameworks, self-annotated examples must be added to prompts to guide the 
LLM. However, example selection is based on shallow, 
sentence-level strategies (eg, random sampling or k-nearest 
neighbors18) whereas NER is a token-level task—relying on 
sentence-level semantic similarity is therefore inappropri­
ate.20 For example, as shown in Challenge 1 (C1) of Figure 1, 
Sentence A (“ … aspirin for hypertension.”) and Sentence B 
(“ … physiotherapy for back pain.”) are highly similar at the 
sentence-level similarity but contain completely different en­
tity types (Drug/Disease vs. Treatment/Symptom), illustrating 
the mismatch between coarse-grained retrieval and NER’s 
fine-grained nature. 
· Challenge 2: The lack of practical integration between prompt 
design and self-improvement frameworks. Although existing 
studies have suggested that self-improvement frameworks 
are “prompt-agnostic” and, in theory, can incorporate any ad­
vanced prompt design methods to boost performance,18 this 
has not been empirically validated, causing advanced 
prompts to fall short of realizing their potential within self-annotation frameworks.21 As illustrated in Challenge 2 (C2) of 
Figure 1, Prompt A provides structured examples but lacks 
entity-type prior descriptions; conversely, Prompt B includes 
entity-type prior descriptions but lacks structured examples. 
This demonstrates that existing frameworks fail to effectively 
achieve the synergistic integration of “prompt design (type 
priors)” and “self-improvement (structured examples)”. 
To address the above challenges, we propose OEMA, a zero-shot clinical NER framework illustrated in Figure 2, which com­
prises three collaborative agents: a self-annotator for unlabeled 
data, a discriminator for selecting examples, and a predictor for 
final NER. In the context of this framework, the term “agent” 
specifically refers to an LLM module playing a specific cognitive 
role (such as a data generator, a quality inspector, or a final 
decision-maker) 
within 
a 
sequential 
pipeline. 
Their 
“collaboration” is manifested as the unidirectional transmission 
of high-level semantic information, rather than complex autono­
mous negotiation. First, the self-annotator uses LLMs to label an 
unlabeled corpus, thereby constructing a self-annotated cor­
pus.18 Next, the discriminator retrieves K candidate examples 
via cosine-similarity-based search, then applies a dedicated ICL 
method to extract top-level SNOMED CT concepts and their 
source text spans from both the test sentence and each exam­
ple. It assigns each example a usefulness score with respect to 
the target input and selects the top k examples (K >k) as the fi­
nal example set. Finally, the predictor performs inference on the 
target test sentence using a prompt that combines entity-type 
description with the self-annotated few-shot examples (built 
from that example set). Experimental results on three bench­
mark datasets demonstrate that OEMA achieves state-of-the-art 
performance, while ablation experiments, hyperparameter tun­
ing, and case studies jointly validate its effectiveness and inter­
pretability. In summary, the main contributions of this study can 
be distilled into three aspects:
1) To address Challenge 1, we propose a medical-ontology-driven, token-level example selection strategy. This approach 
refines self-annotated example filtering from the traditional 
sentence level to a finer-grained token level, and employs a 
2                                                                                                                                                                                                                                                              
JAMIA Open, 2026, Vol, 9, Issue 3

---

<!-- Page 3 -->

Figure 1 Challenge analysis diagram. In zero-shot learning, OEMA tackles two key challenges: (1) the mismatch between example selection and task 
granularity, and (2) the lack of effective integration between prompt design and the self-improvement framework. For Challenge 1 (C1), Sentence A 
and Sentence B exhibit high sentence-level similarity but differ significantly at the token level, illustrating the limitations of coarse-grained retrieval. 
For Challenge 2 (C2), Prompt A incorporates structured examples without type priors, whereas Prompt B uses type priors without structured 
examples, demonstrating the lack of synergistic integration. 
Figure 2 Framework of OEMA: (1) Self-Annotator creates a corpus from unlabeled data; (2) Discriminator scores token-level examples via top-level 
SNOMED CT ontologies; (3) Predictor fuses entity-type descriptors with selected examples to yield the NER output. Agents are grouped by function 
(dashed boxes) and connected by arrows to show the execution order.
JAMIA Open, 2026, Vol, 9, Issue 3                                                                                                                                                                                                                                                              
3

---

<!-- Page 4 -->

dynamic scoring mechanism to select examples that are 
highly relevant to the target test sentence, thereby enhancing 
the guidance provided to the LLM. This strategy effectively 
narrows 
the 
gap 
between 
example 
selection 
and 
task granularity, enabling more fine-grained and task-aligned 
example selection, particularly suitable for clinical NER 
tasks. 
2) To address Challenge 2, we design the OEMA framework un­
der a multi-agent collaborative mechanism, integrating ad­
vanced 
prompt 
design 
with 
the 
self-improvement 
framework. The former introduces type-level semantic priors 
through entity-type descriptions, effectively compensating 
for the generalization limitations of the latter’s self-annotated few-shot learning. This results in a dual prompting 
strategy—“type priors + structured examples”—which effec­
tively alleviates the performance bottleneck between prompt 
design and the self-improvement framework. To the best of 
our knowledge, this is the first work to explicitly emphasize 
the synergy between type priors and structured examples 
within a multi-agent collaborative framework. 
3) Benchmark experiments demonstrate that OEMA outper­
forms mainstream approaches in zero-shot settings. Ablation 
studies validate the synergistic effect of combining entity-type prompts with self-annotated few-shot prompts, while 
case analyses further highlight the critical role of high-quality 
self-annotated examples in driving performance gains. 
Additionally, the results provide concrete evidence of the 
fine-grained collaboration achieved by the multi-agent de­
sign in orchestrating prompt design and self-improvement 
within the OEMA framework. 
Related work
Clinical named entity recognition. Early approaches to clinical 
NER mainly relied on manually crafted linguistic rules and cu­
rated dictionaries, built through labor-intensive text analysis by 
domain experts.4 Over time, research in clinical NER has shifted 
toward data-driven, machine-learning-based techniques, which 
have demonstrated greater adaptability and scalability.6 Well-known clinical information extraction frameworks such as 
cTAKES and CLAMP now employ hybrid architectures that com­
bine rule-based modules with machine learning components.22
More recently, transformer-based LLMs have revolutionized clin­
ical natural language processing (NLP). Models such as 
Bidirectional Encoder Representations from Transformers 
(BERT) have become the foundation for capturing contextual 
meaning in unstructured clinical text.23 Building upon BERT, 
several domain-specific adaptations—such as BioBERT and 
PubMedBERT, trained on biomedical research literature, and 
ClinicalBERT, trained on the MIMIC-III clinical dataset—have 
been introduced.9,24,25 Through transfer learning, these special­
ized models can be fine-tuned for clinical NER tasks, achieving 
state-of-the-art performance even with relatively limited anno­
tated data. Despite these advances, a persistent challenge 
remains—the creation of large, high-quality annotated corpora, 
which demands significant time and expert involvement.9,24,25
Zero-shot named entity recognition. With the emergence of 
LLMs such as gpt, zero-shot NER has become a promising alter­
native to supervised approaches. Owing to their large-scale pre­
training and broad world knowledge, LLMs can perform entity 
recognition tasks through prompt-based instruction without ex­
plicit fine-tuning.13 Research in this area mainly follows two 
directions: the first focuses on prompt engineering, which aims 
to design effective task descriptions and input templates to 
guide LLMs toward accurate entity extraction. For example, 
IILLM15 reformulates the NER task as an HTML-style code gener­
ation problem, incorporating annotation guidelines and error 
analysis instructions to improve structure awareness. Similarly, 
Chatie16 treats information extraction as an interactive dialogue 
process, leveraging conversational cues to enhance reasoning 
and flexibility. Other studies such as Zhao et al14 explore opti­
mizing in-context examples to align model behavior with human 
annotation conventions. The second research direction empha­
sizes self-improvement or self-annotation mechanisms, where 
LLMs iteratively generate pseudo-labeled examples to bootstrap 
their own in-context learning. Xie et al18 introduced the Self-Improving LLM (SILLM) framework, which uses self-consistency 
voting17 and example selection to improve NER without external 
labels, while Wang et al19
extended this idea through 
Reversener, employing self-generated examples for robust zero-shot entity detection.
Compared with traditional clinical NER, zero-shot named en­
tity recognition offers a significant advantage by eliminating the 
need for costly manual annotation, enabling rapid adaptation to 
new entity types and datasets. Despite these advances, existing 
zero-shot NER approaches still face two critical challenges. First, 
there remains a persistent mismatch between example selection 
granularity and task level.20 Most self-improvement frameworks 
rely on sentence-level similarity retrieval, lacking fine-grained 
modeling of token-level semantic relevance. In clinical NER, 
such coarse selection often introduces noisy examples, impair­
ing entity boundary precision and semantic consistency. 
Second, there is limited integration between prompt engineer­
ing and self-improvement frameworks.21 Existing studies typi­
cally 
treat 
these 
components 
independently—prompt 
engineering focuses on designing task-specific prompts, while 
self-improvement 
emphasizes 
optimization 
through 
self-generated data. Without explicit synergy, these methods strug­
gle to achieve both generalization and semantic constraint in 
unsupervised settings. To address these issues, a collaborative 
system integrating token-level example selection with type-aware prompting under a tri-agent architecture consisting of a 
self-annotator, discriminator, and predictor is proposed.
Methods
Problem definition
We now formally define the zero-shot NER task. Given an input 
sentence x ¼ ðw1;w2;...;wnÞ, where wi represents the i-th token 
in the sentence, the goal of zero-shot NER is to identify all se­
mantically meaningful named entities in the sentence x without 
using any manually annotated training examples, and to com­
prehensively extract all entity mentions regardless of their 
4                                                                                                                                                                                                                                                              
JAMIA Open, 2026, Vol, 9, Issue 3

---

<!-- Page 5 -->

negation or assertion status (eg, positive, negative, possible), 
and to structure the identified entities in the following out­
put form: 
y ¼ fðe; tÞje  x; t 2 T g;
(1) 
Here, e denotes an entity span, that is, a contiguous segment 
of text in sentence x; t is the type of the entity, which belongs to 
a predefined set of entity types T . The output structure y con­
sists of multiple pairs ðe;tÞ, representing all identified entities 
and their corresponding types.
OEMA framework
As shown in Fig. 2, OEMA comprises three core agents: the self-annotator, which constructs a self-annotated corpus from unla­
beled data; the discriminator, which scores and ranks examples 
using the top-level SNOMED CT ontology; and the predictor, 
which combines self-annotated few-shot prompts with entity-type descriptions to produce the final NER output.
Self-annotator for unlabeled data
In the zero-shot NER setting, we only have access to an unla­
beled corpus. Therefore, we introduce a self-annotator inspired 
by the self-improvement strategy,18 which guides the reasoning 
process of LLMs. Specifically, the self-annotator uses zero-shot 
prompt to annotate the unlabeled corpus, thereby constructing 
a self-annotated corpus. For each unlabeled sample xi, we use 
zero-shot prompt to generate predictions based on the LLMs. 
This process is defined by (2) as follows, 
yi ¼ arg max
y
PsðyjT s; xiÞ
(2) 
where T s is the prompt template used for self-annotation. For 
an example of T s, refer to Table A1 in the Supplementary 
Material. Here, PsðÞ represents the conditional probability distri­
bution parameterized by the LLM. Specifically, PsðyjT s;xiÞ is de­
fined as the joint probability of generating the target sequence 
y ¼ ðt1;t2;...;tmÞ, calculated as Qm
j¼1 Psðtjjt<j;T s;xiÞ, where tj is 
the token generated by the model. The prediction result yi is 
structured as shown in (3), which consists of a set of entity-type 
pairs. Here, l denotes the number of predicted entities. 
yi ¼ fðei
j; ti
jÞgl
j¼1
(3) 
To improve the reliability of annotations, we employ self-con­
sistency17 and adopt a two-stage majority voting strategy.13 We 
sample multiple responses from LLMs. In the first stage, if a can­
didate mention appears in more than half of all responses, it is 
considered an entity; otherwise, it is discarded. In the second 
stage, for each mention retained from the first stage, we deter­
mine its entity type based on the majority opinion among the 
retained mentions, and this is taken as the final predicted entity 
type. Empirical evaluations indicate that employing the two-stage majority voting mechanism over multiple inferences effec­
tively reduces the randomness and noise of LLMs, consistently 
yielding a higher quality self-annotated example set than a sin­
gle inference pass (details in Appendix Table A5 in the 
Supplementary Material). The self-annotator provides the self-improvement framework with essential, high-quality founda­
tional data, significantly reducing dependence on manual anno­
tation and its associated costs.
Discriminator for selecting examples
Through the aforementioned self-annotator agent, we obtain a 
self-annotated corpus, and to further identify high-quality self-annotated examples, we design a discriminator for selecting 
examples. When the target sentence xq arrives, we adopt a di­
versified nearest-neighbor approach. First, we retrieve K rele­
vant examples Sd ¼ fðxi;yiÞgK
i¼1 from the self-annotated corpus 
based on cosine similarity, and then select the top k examples 
with the highest usefulness scores. To enable the model to se­
lect examples based on token-level similarity grounded in medi­
cal ontologies, we design a specialized ICL for clinical ontology 
extraction. To avoid hallucination issues associated with gener­
ating fine-grained concept IDs, the discriminator strictly limits 
extraction to the 18 top-level categories of SNOMED CT (see 
Table A6 in the Supplementary Material). Let the self-annotated 
example set Sd and the target sentence xq form the input set 
Iu 2 Sd [ fxqg. For each sample xi 2 Iu, we use few-shot example 
prompt to generate results. The formula for this procedure is 
as follows, 
oi ¼ arg max
o
PeðyjTe; xiÞ
(4) 
where Te denotes the ICL prompt template for clinical ontology 
extraction. For an example of Te, refer to Table A2 in the 
Supplementary Material. Similar to Ps, PeðÞ represents the joint 
probability of generating the ontology sequence o. When exam­
ples retrieved by a shallow similarity-based strategy may be 
highly irrelevant to the target sentence and severely mislead the 
LLMs’ predictions,18 we address this issue by assigning a helpful­
ness score to each example to automatically assess its contribu­
tion to the prediction of the target test sentence. Specifically, 
given the example set Sd for the target sentence xq and the gen­
erated clinical ontology set Od ¼ fðxi;oiÞgK þ1
i¼1 , the correspond­
ing 
helpfulness 
scores 
fhigK
i¼1 
are 
predicted 
by 
the 
following equation, 
hi ¼ arg max
h
PdðyjTd; Sd; Od; xi; xqÞ
(5) 
where Td denotes the ICL prompt template for clinical ontology 
extraction. For an example of Td, refer to Table A3 in the 
Supplementary Material. Here, Pdðhj...Þ represents the proba­
bility obtained after applying Softmax normalization to the log­
its of generating a specific helpfulness score token (eg, “1” to 
“5”) given the context.
To effectively handle the high variability of real clinical narra­
tives, we introduce a top-level ontology domain-invariant fea­
ture space. Although there may be a distribution shift in surface 
styles between the synthetic data generated by the LLM (xsyn) 
and real clinical narratives (xreal), we hypothesize that they share 
the same semantic structure at the SNOMED CT top-level 
JAMIA Open, 2026, Vol, 9, Issue 3                                                                                                                                                                                                                                                              
5

---

<!-- Page 6 -->

ontology level. The discriminator projects the text into this con­
cept space via a mapping function ΦðxÞ. As long as xsyn and xreal 
contain 
the 
same 
ontological 
concepts, 
we 
have 
ΦðxsynÞ  ΦðxrealÞ. The helpfulness scoring mechanism precisely 
leverages this deep semantic consistency to bridge the style 
gap, effectively acting as a filter to assign higher weights to 
high-quality examples, thereby ensuring that the final inference 
is guided by accurate demonstrations. Finally, we sort the help­
fulness scores fhigK
i¼1, and select the top k examples with the 
highest scores as the final example set So ¼ fðxi;yiÞgk
i¼1, thus 
completing the entire diversified nearest neighbor selection pro­
cess. This token-level, ontology-enhanced selection mechanism 
tackles challenge 1 by retrieving fine-grained, semantically rele­
vant examples, offering the LLM precise guidance and avoiding 
misalignment from coarse, sentence-level matching.
Predictor for final NER
Building on the previous two agents (self-annotator and discrim­
inator), the key is now to fully exploit the dual prompting strat­
egy of “type prior and structured examples”. Therefore, we 
introduce a predictor for final NER. The predictor performs few-shot ICL by combining the k examples So with the target sen­
tence xq. The final prediction is given as follows, 
yq ¼ arg max
y
PoðyjTo; So; xqÞ
(6) 
where To denotes the ICL prompt template that incorporates 
entity-type descriptions. We explicitly outline the construction 
sequence of this dual prompting strategy, including role assign­
ment, injection of type priors, JSON format definition, insertion 
of structured examples, and target text input. For an example of 
To, refer to Tables A4 and A7 in the Supplementary Material. 
PoðÞ represents the predictor’s output probability. This fusion 
of entity-type descriptions and self-annotated examples 
addresses Challenge 2 via a multi-agent workflow: the self-annotator generates candidate knowledge from unlabeled data, 
the discriminator filters high-quality examples, and the predic­
tor performs final NER. This design allows the LLM to integrate 
type priors with structured examples, achieving state-of-the-art 
performance in clinical NER.
Experiments and results
To evaluate the effectiveness of the proposed OEMA, the goal of 
this study is to verify it by answering the following re­
search questions. 
RQ1: Does OEMA’s exact-match performance on zero-shot 
clinical named entity recognition tasks outperform the 
state-of-the-art methods?
RQ2: How does OEMA’s performance on zero-shot clinical 
named entity recognition tasks compare to that of tradi­
tional supervised learning?
RQ3: What are the specific contributions of OEMA’s self-annotated few-shot prompting strategy versus its entity-type description prompting strategy and the SNOMED CT 
ontology component?
RQ4: How are the two key hyperparameters, K and k, tuned 
in OEMA’s diversified nearest-neighbor method?
RQ5: What is the detailed process by which OEMA improves 
the evaluation metrics?
Dataset
This study utilizes three clinical NER datasets with distinct data 
characteristics to comprehensively evaluate the model’s general­
izability: (1) MTSamples,26 which contains 163 synthetic transcrip­
tion discharge summaries annotated according to the 2010 i2b2 
guidelines, used for extracting medical problems, treatments, and 
tests; (2) VAERS,27 which includes 91 publicly available surveil­
lance safety reports, used for identifying neurological disorder 
events. (3) I2B2 2010,26 a “gold standard” benchmark containing 
real-world hospital discharge summaries from multiple centers, 
used for extracting medical problems, treatments, and tests. 
Unlike the synthetic MTSamples, I2B2 features more complex syn­
tax, abbreviations, and medical terminology, making it highly rep­
resentative of high-variability clinical narratives. The datasets 
were split into training, validation, and test sets. The self-annotated samples for the OEMA framework were drawn from the 
first 500 instances of the training set; the validation set was 
aligned with those used for the CRF and BioClinicalBERT models; 
and the test set was used for performance evaluation and com­
parison. Table 1 presents the entity statistics for each dataset.
Table 1. Datasets and entities distribution.
Datasets
Entities
Train
Valid
Test
Total
MTSamples26
Medical problem
538
203
199
940
Treatment
149
43
35
227
Test
120
39
50
209
VAERS27
Investigation
148
29
59
236
Nervous ad­
verse event
406
83
162
651
Other adverse event
301
62
167
530
Procedure
338
57
126
521
I2B2 201028
Medical problem
4 951
2 122
12 592
19 665
Treatment
3 391
1 453
9 344
14 188
Test
3 226
1 382
9 225
13 833
Abbreviation: VAERS—vaccine adverse event reporting system.
6                                                                                                                                                                                                                                                              
JAMIA Open, 2026, Vol, 9, Issue 3

---

<!-- Page 7 -->

Baseline
To compare model performance, we adopted the following 
baseline methods: (i) Vanilla13 employs a straightforward and 
commonly used prompting strategy that directly asks the large 
language model to extract entity labels from the input text. (ii) 
IILLM15 transforms the zero-shot NER task into an HTML code 
generation task using a carefully designed prompting strategy 
that includes task descriptions, annotation guidelines, and error 
analysis instructions. (iii) SILLM18 applies a self-improvement 
framework that leverages a self-annotated corpus to stimulate 
the LLM’s self-learning capabilities in zero-shot NER. (iv) 
Supervised learning baselines. To establish a performance up­
per bound, we compared against traditional supervised meth­
ods including CRF and BioClinicalBERT. For the CRF model, we 
utilized word features, including Bag-of-word, capitalization of 
letters in words, and prefixes and suffixes of words.5 It is impor­
tant to clarify that BioClinicalBERT was fully fine-tuned under a 
standard supervised learning paradigm using the exact same 
number of training instances (500 instances) as OEMA’s self-annotator, representing its maximum potential when annotated 
data is available. The hyperparameters employed during model 
training included a learning rate of 5e−5, a training batch size 
of 4, 20 epochs, and a weight decay of 0.01 using the AdamW 
optimizer.29
Evaluation criteria and 
experimental setup
Model performance was evaluated using the 2010 i2b2 challenge 
evaluation script,26 computing precision (P), recall (R), and F1 
score (F1) under both exact-match (exact boundary and entity 
type agreement) and relaxed-match (same entity type with text 
overlap). To handle the mapping of generative outputs to spe­
cific spans, we standardized the LLMs to output a JSON list con­
taining fentity name: entity labelg and mapped the predicted 
entities back to the original sentence via string matching to re­
cover character-level offsets. For cases where the same entity 
appears multiple times in a single sentence, we adopted a 
“Sentence-level All-match Strategy,” assigning the predicted la­
bel to all occurrences of the target word within the current sen­
tence to balance recall and computational complexity.
Table 2 MT samples, VAERS, and I2B2 exact-match results.
MT Samples
VAERS
I2B2
Backbones
Models
P
R
F1
P
R
F1
P
R
F1
gpt-3.5-turbo
Vanilla
41.5
33.6
37.1
36.4
29.6
32.7
58.9
47.7
52.7
SILLM
48.0
43.1
45.4
39.1
36.7
37.9
54.1
52.0
53.0
IILLM
46.7
40.1
43.2
44.7
23.0
30.3
35.4
35.8
35.6
OEMA (ours)
49.4 *
54.1 *
51.6 *
46.4 *
49.6 *
48.0 *
56.7
56.5 *
56.6 *
gpt-4.1
Vanilla
52.6
49.5
51.0
57.6
43.1
49.3
46.1
54.9
59.2
SILLM
56.1
52.3
54.1
56.2
48.8
52.3
60.1
54.6
57.2
IILLM
50.2
56.0
52.9
48.5
45.5
46.9
47.3
42.0
44.5
OEMA (ours)
54.9
53.7
54.3 *
58.6 *
55.5 *
57.0 *
65.4 *
56.9 *
60.8 *
gemini-2.5-flash
Vanilla
54.3
62.2
58.0
48.0
49.2
48.6
62.1
64.7
63.4
SILLM
57.7
63.3
60.4
48.1
51.6
49.8
60.3
65.0
62.6
IILLM
60.1
66.9
63.3
49.5
58.4
53.6
44.4
42.4
43.3
OEMA (ours)
61.5 *
68.2 *
64.7 *
53.3 *
61.0 *
56.9 *
66.4 *
69.6 *
67.9 *
supervised 
learning
CRF
51.1
68.1
58.4
47.3
59.1
52.5
46.5
42.7
44.5
BioClinicalBE­
RT
78.5
78.5
78.5
69.8
64.0
66.8
72.4
75.9
74.1
Numbers in bold are the highest results for the corresponding dataset, while numbers underlined represent the second-best results. Significant improvements 
against the best-performing baseline for each dataset are marked with * (t-test, p<0:05)
Table 3 MT samples, VAERS, and I2B2 relaxed-match results.
MT samples
VAERS
I2B2
Backbones
Models
P
R
F1
P
R
F1
P
R
F1
gpt-3.5-turbo
OEMA (ours)
78.4
85.9
82.0
65.3
69.8
67.5
83.3
83.0
83.1
gpt-4.1
89.0
83.0
85.9
74.7
70.8
72.7
93.2
84.6
88.7
gemini-2.5-flash
83.1
92.2
87.4
72.3
82.8
77.2
88.2
92.5
90.3
supervised learning
CRF
66.2
88.7
75.8
60.9
76.4
67.8
69.2
63.5
66.2
BioClinicalBERT
91.5
88.7
90.1
84.6
76.1
80.2
87.6
91.9
89.7
JAMIA Open, 2026, Vol, 9, Issue 3                                                                                                                                                                                                                                                              
7

---

<!-- Page 8 -->

Following Xie et al,18 the self-consistency score was computed 
with temperature = 0.7 over 5 sampled outputs, and diversified 
K-nearest neighbors (K = 12) were used to generate k = 3 self-annotated examples.
For a fair comparison, all baselines were re-implemented us­
ing gpt-3.5-turbo-0125 (to address version discrepancies in the 
original papers), and both OEMA and all baselines were also 
implemented on gemini-2.5-flash-preview-04-17 and gpt-4.1 to 
evaluate inference capabilities and scalability to more advanced 
LLMs. Text embeddings were generated using text-embedding-ada-002. In the experiments, the self-annotator and predictor 
varied based on the experimental setup (gpt-3.5, gpt-4.1, or 
gemini), while the discriminator was consistently fixed to gpt-3.5-turbo-0125 to balance performance and cost.
Results
Main results
We first focus on RQ1, which compares the performance of the 
OEMA model against existing baselines on clinical text informa­
tion extraction. Table 2 shows that under the exact-match F1 
metric, OEMA significantly outperforms all baseline models on 
all three datasets (including the complex, real-world I2B2 data­
set), demonstrating its superior clinical entity recognition capa­
bility and broad generalizability. When using gpt-3.5 as the 
backbone LLM, OEMA achieves an exact-match F1 score that is 
6.2% higher than the best baseline on the MTSamples dataset, 
10.1% higher on the VAERS dataset, and 3.6% higher on the I2B2 
dataset. With gemini-2.5-flash as the backbone LLM, OEMA like­
wise maintains its lead, improving F1 scores by 1.4% on 
MTSamples, 3.3% on VAERS, and 4.5% on I2B2 compared to the 
top baseline. These figures clearly demonstrate the effective­
ness of the OEMA framework.
Further investigation revealed that the choice of LLM back­
bone has a significant impact on model performance. 
Experimental results show that baseline models using gemini-2.5-flash generally outperform those using gpt-3.5, reflecting dif­
ferences 
in 
LLM 
capabilities 
on 
medical-domain 
tasks. 
Additionally, supplementing experiments with gpt-4.1 validates 
OEMA’s scalability, showing performance gains as the founda­
tional model’s capabilities improve (eg, OEMA with gpt-4.1 
achieves 60.8% Exact F1 on I2B2, substantially outperforming the 
56.6% of gpt-3.5). Notably, when gemini-2.5-flash is combined 
with the OEMA framework, its performance potential is further 
unlocked: the exact-match F1 score surpasses that of the tradi­
tional CRF method by 4%-23% across datasets. Perhaps most in­
terestingly, although the gemini backbone yields stronger 
baseline performance, the performance gains introduced by 
OEMA are larger when gpt-3.5 is used, suggesting that OEMA may 
offer greater optimization for relatively weaker LLM backbones.
We now turn to RQ2, examining the performance of OEMA on 
zero-shot clinical NER tasks compared to traditional supervised 
learning. BioClinicalBERT, a model specifically fine-tuned on 
biomedical-domain text with clearly annotated entity bound­
aries, contrasts with LLMs, which are pretrained on much 
broader, more diverse general corpora. This fundamental differ­
ence in training strategy can lead to varying abilities in bound­
ary detection when handling clinical NER tasks—particularly in 
highly specialized clinical texts with complex medical terminol­
ogy.15 As shown in Table 2, under the exact-match evaluation, 
OEMA with gemini-2.5-flash as its LLM backbone trails 
BioClinicalBERT by 6%-13% in F1 score. This exact match gap 
indicates that supervised models still possess an irreplaceable 
advantage in scenarios requiring strict boundary precision.
The relaxed-match experimental results in Table 3, however, 
reveal even more valuable insights for practical clinical applica­
tions where entity coverage often outweighs strict boundary 
alignment. Under the relaxed-match evaluation criterion, the 
OEMA framework built on gpt-3.5 already demonstrates perfor­
mance on par with the traditional CRF method. It is noteworthy 
that, although BioClinicalBERT still achieves the best results 
across most datasets, this advantage rests on supervised train­
ing with a large volume of manually annotated data. 
Specifically, on the MTSamples dataset, BioClinicalBERT’s F1 
score is only about 2.7% higher than that of the gemini-2.5-flash-based OEMA framework. Excitingly, on the highly complex 
I2B2 dataset, OEMA (gemini-2.5-flash) achieves a high relaxed-match F1 score of 90.3%, not only vastly outperforming the tra­
ditional CRF model (66.2%) but also slightly exceeding the fully 
supervised fine-tuned BioClinicalBERT (89.7%). These figures in­
dicate that, in a fully zero-shot setting and without any domain-specific annotations, the OEMA framework can match or even 
exceed the performance of the supervised BioClinicalBERT 
model and significantly outperform the traditional machine 
learning methods like CRF.
Table 4. MTSamples, VAERS, and I2B2 ablation results.
Models
MT samples
VAERS
I2B2
Exact match
Relaxed match
Exact match
Relaxed match
Exact match
Relaxed match
P
R
F1
P
R
F1
P
R
F1
P
R
F1
P
R
F1
P
R
F1
OEMA (ours)
49.4 54.1 51.6 78.4
85.9
82.0
46.4 49.6 48.0 65.3
69.8
67.5
56.7 56.5 56.6 83.3
83.0
83.1
w/o Entity Desc.
50.2 52.3 51.2 78.6
82.0
80.3
41.7 41.4 41.5 59.5
59.0
59.3
55.7 51.0 53.2 80.0
73.2
76.5
w/o Demonstrations 46.9 45.9 46.4 78.0
76.3
77.1
44.7 43.1 43.9 60.0
57.8
58.9
49.8 48.0 48.9 82.0
79.1
80.5
w/o SNOMED CT
43.7 49.8 46.5 74.0
84.5
78.9
44.1 46.7 45.3 63.2
66.9
65.0
55.0 53.9 54.5 81.7
80.1
80.9
SILLM (baseline)
48.0 43.1 45.4 82.7
74.2
78.2
39.1 36.7 37.9 61.7
57.8
59.7
54.1 52.0 53.0 77.2
74.2
75.7
All variants are compared against OEMA. SILLM (baseline) employs sentence-similarity-based demonstrations instead of the discriminator. Numbers in bold 
denote the best results, and underlined numbers indicate the second-best.
8                                                                                                                                                                                                                                                              
JAMIA Open, 2026, Vol, 9, Issue 3

---

<!-- Page 9 -->

Ablation experiment
To better understand the individual contributions of the entity-type description prompt, the self-annotated few-shot prompt, 
and the ontology component in the OEMA framework, we ad­
dress RQ3. Using gpt-3.5 as the LLM backbone, we conduct con­
trolled experiments on three medical datasets (MTSamples, 
VAERS, and I2B2) and report detailed results in Table 4. From 
the results, we can observe that the entity-type descriptions, the 
self-annotated few-shot prompts, and the SNOMED CT compo­
nent all play critical roles in OEMA.
· No Entity type description. Under this setting, OEMA’s perfor­
mance on both datasets dropped noticeably, yet it still dem­
onstrated strong entity recognition capabilities. Specifically, 
on the MTSamples dataset, the strict-match F1 score 
remained 5.8% higher than the SILLM baseline; on the VAERS 
dataset, the exact-match F1 score held a 3.6% advantage. 
However, under the relaxed-match evaluation, performance 
on VAERS declined by 0.4% compared to SILLM. This phenom­
enon reveals an interesting finding: although the self-annotated few-shot prompting strategy effectively preserves 
precise entity boundary detection (exact-match), in the ab­
sence of semantic guidance from entity-type descriptions it 
impairs the model’s ability to generalize and recognize entity 
variants (relaxed-match). 
· No Examples. This configuration led to a more pronounced 
performance decline: on the MTSamples dataset, the exact-match F1 score fell by 5.2% and the relaxed-match score by 
4.9%; on the VAERS dataset, exact-match dropped by 4.1%, 
and relaxed-match plummeted by 8.6%. These results com­
pellingly demonstrate the foundational role of the self-annotated few-shot prompting strategy in supporting overall 
model performance. In particular, without concrete example 
guidance, the model struggles to accurately capture the spe­
cific expression patterns and contextual features of medical 
entities, leading to a broad limitation in recognition ability. 
This finding also confirms the constraints of non-reasoning 
language models when deprived of exemplar references. 
· No SNOMED CT. To directly quantify the contribution of the 
ontology component, we removed the ontology concept ex­
traction and scoring mechanisms from the Discriminator, forc­
ing the model to rely solely on semantic similarity for 
example retrieval. This led to a significant performance drop 
across all three datasets. For instance, the exact-match F1 
score decreased from 51.6% to 46.5% on MTSamples, and 
from 56.6% to 54.5% on I2B2. This strongly proves that the 
SNOMED CT component is not merely a nominal enhance­
ment, but a core driver of OEMA’s semantic alignment and ro­
bustness against style variations. This verifies our hypothesis 
that fine-grained token-level alignment based on top-level on­
tology is superior to coarse-grained sentence-level similarity. 
Hyperparameter tuning
We now turn to RQ4, focusing on the tuning process and under­
lying mechanisms of two key hyperparameters in the OEMA 
framework’s diversified nearest-neighbor method: K (the 
candidate-set size) and k (the number of final examples). As 
shown in Fig. 3, under the configuration using gpt-3.5 as the LLM 
backbone, we explored the performance of different parameter 
combinations under both strict and lenient matching evaluation 
criteria. The experiments revealed that the OEMA framework’s 
performance exhibits a clear “bell-shaped” characteristic with 
respect to these two hyperparameters, indicating a distinct opti­
mal parameter range. When fixing the candidate-set size at K ¼
12 and comparing k 2 f1;2;3;4;5g, k ¼ 3 achieves the best bal­
ance under both matching modes; conversely, when fixing the fi­
nal example count at k ¼ 3 and varying K 2 f6;8;10;12;15g, 
K ¼ 12 demonstrates the most stable performance advantage. 
This tuning process established the optimal configuration for 
the aforementioned experiments: a diversified nearest-neighbor 
candidate-set size of K ¼ 12 and a final self-labeled example 
count of k ¼ 3.
A deeper analysis of these two hyperparameters’ mechanisms 
shows that k directly determines the number of examples avail­
able for the model at inference, requiring a delicate balance. A 
too-small k (eg, k ¼ 1) severely limits generalization, as the few 
examples cannot cover the diversity of clinical entity expres­
sions; conversely, a too-large k (eg, k ¼ 5) introduces excessive 
noise from inevitably imperfect self-annotations, degrading pre­
diction quality. Equally crucial is the choice of K, which governs 
the search space for candidate examples and also demands 
careful trade-offs. If K is too small (eg, K ¼ 6), the retrieval space 
becomes constrained, possibly missing truly high-quality refer­
ences; in the extreme case when K ¼ k, the diversification mech­
anism collapses into a standard k-nearest-neighbor algorithm, 
losing its diversity guarantees. If K is too large (eg, K ¼ 15), al­
though the candidate pool expands, the discriminator faces in­
creased selection pressure, raising computational overhead and 
potentially lowering the final set’s quality.
Case study
We now turn to RQ5 to delve into the specific mechanisms and 
implementation processes by which the OEMA framework 
enhances performance. We selected two representative test tar­
get sentences and, based on the gpt-3.5 model architecture, 
conducted a fine-grained comparison of OEMA against the base­
line method SILLM. Fig. 4 clearly illustrates how OEMA improves 
prediction quality through example-guided prompting: by 
leveraging its innovative self-annotation mechanism to generate 
high-quality examples, OEMA successfully corrects recognition 
errors that occurred in SILLM.
A closer inspection shows that OEMA’s performance improve­
ments stem primarily from its novel, ontology-enhanced strat­
egy for selecting token-level examples. Unlike traditional 
sentence-level filtering, this fine-grained approach elevates 
matching precision from the sentence level down to individual 
tokens, ensuring that the selected examples are highly rele­
vant—both in entity type and contextual features—to the cur­
rent recognition task. Such precise matching markedly 
enhances the guiding effect of examples on the LLM’s predic­
tions, allowing the model to learn correct recognition patterns 
from the most pertinent reference cases. By contrast, traditional 
sentence-level example-selection methods suffer clear limita­
tions: whole-sentence similarity often fails to capture the 
JAMIA Open, 2026, Vol, 9, Issue 3                                                                                                                                                                                                                                                              
9

---

<!-- Page 10 -->

specific matching needs of entity recognition tasks, and impre­
cise filtering may introduce irrelevant or even incorrect self-annotated samples, whose noise can disrupt the model’s predic­
tive judgments.
Discussion
This study presents OEMA, an ontology-enhanced multi-agent 
framework designed to advance zero-shot clinical NER. By inte­
grating ontology-guided reasoning with collaborative agent 
interactions—where each “agent” represents an LLM module 
playing a specific cognitive role rather than a fully autonomous 
entity—OEMA addresses two persistent challenges in zero-shot 
clinical NER: the mismatch between example granularity and 
task objectives, and the limited integration between prompt 
design and self-improvement mechanisms. The modular archi­
tecture consists of a self-annotator, a discriminator, and 
a predictor.
Experimental results demonstrate that OEMA outperforms 
existing zero-shot baselines and achieves performance compa­
rable to supervised models under relaxed evaluation criteria. 
The ontology-enhanced discriminator effectively filters pseudo-examples at the token level, reducing noise in self-annotated 
data and improving semantic alignment with clinical concepts. 
Particularly for highly variable clinical narratives, the proposed 
Figure 4. Two specific case analyses. Text marked in bold green indicates entities corrected by OEMA, text marked in italic red indicates incorrect 
entities, and text marked in underlined blue indicates entities from high-quality self-annotation examples that may help with error correction.
Figure 3. F1 scores (%) of Diversified KNN under different k (left, with K ¼ 12) and K (right, with k ¼ 3) settings on MTSamples and VAERS.
10                                                                                                                                                                                                                                                            
JAMIA Open, 2026, Vol, 9, Issue 3

---

<!-- Page 11 -->

framework hypothesizes that synthetic examples and real-world 
clinical texts share semantic structure within a “top-level ontol­
ogy domain-invariant feature space”. The ablation study con­
firms that removing the SNOMED CT component significantly 
degrades performance, validating that this ontology-enhanced 
semantic alignment effectively bridges the style gap and main­
tains robustness. This generalizability is further demonstrated 
by our newly introduced results on the complex, real-world I2B2 
dataset, where OEMA exhibits exceptional adaptability com­
pared to its performance on synthetic (MTSamples) and surveil­
lance (VAERS) data. Compared with prior prompt-based 
approaches that rely on handcrafted examples or fixed tem­
plates, OEMA provides an automated and flexible mechanism 
for adaptive corpus generation and prompt optimization. These 
features highlight its potential to reduce reliance on manual 
annotations while maintaining clinical relevance and interpret­
ability. Importantly, the framework exhibits robustness across 
multiple backbone LLMs, including gpt-3.5, gpt-4.1, and gemini-2.5-flash, demonstrating that its design can generalize well 
across different model architectures and domains.
Nevertheless, several limitations should be acknowledged. 
First, we lack independent human evaluation for the intermedi­
ate reasoning steps, such as the helpfulness scores; although 
end-to-end performance gains objectively verify their reliability, 
isolated manual validation remains costly and prone to subjec­
tive bias. Second, the SNOMED CT ontology extraction is per­
formed by an LLM and treated as a black box; while restricting 
extraction to top-level concepts avoids most hallucinations, po­
tential errors in concept assignment may still propagate noise 
into the example selection stage. Third, the current evaluation is 
based on three relatively small datasets, which may not capture 
the full diversity of clinical language. The choice of smaller data­
sets was primarily due to cost and resource constraints associ­
ated with large-scale data annotation. Further validation on 
larger, more heterogeneous corpora is necessary to confirm ro­
bustness and generalizability. Moreover, the dependence on 
SNOMED CT constrains the framework’s applicability to domains 
lacking comprehensive ontologies.
Beyond these aspects, several promising research directions 
emerge for OEMA. One significant avenue involves integrating 
continual learning mechanisms that enable agents to iteratively 
refine their reasoning and decision-making through user feed­
back, adaptive supervision, or evolving clinical data streams. 
Such mechanisms would transform OEMA from a static, zero-shot framework into a dynamic, self-improving ecosystem 
capable of maintaining performance and relevance in complex, 
real-world clinical environments. Future research should also fo­
cus on broadening OEMA’s applicability to open-domain clinical 
NER tasks, where diverse terminologies and context-dependent 
meanings 
challenge 
current 
ontology-based 
methods. 
Additionally, two critical areas for future exploration include the 
handling of negation and assertion status, and multilingual 
adaptability. Comprehensive and precise assertion detection 
(eg, distinguishing between positive, negative, or possible men­
tions) 
is 
essential 
for 
practical 
clinical 
applications. 
Furthermore, adapting the framework to non-English clinical 
texts (eg, German) by leveraging the cross-lingual capabilities of 
advanced LLMs and the multilingual mapping versions of 
SNOMED CT will be vital for broader international deployment.30
Incorporating hybrid symbolic–neural reasoning could help bal­
ance interpretability with flexibility, mitigating overreliance on 
predefined ontologies while allowing the system to generalize 
more effectively. Moreover, extending OEMA beyond NER to 
downstream tasks—such as relation extraction, entity linking, 
and clinical event detection—could further establish it as a uni­
fied foundation for ontology-enhanced clinical NLP, capable of 
supporting richer, context-aware understanding across the en­
tire clinical text analysis pipeline.
In summary, OEMA demonstrates that ontology-guided multi-agent collaboration can enhance zero-shot clinical NER. While 
preliminary results are promising, further studies on scalability, 
real-world deployment, and human-in-the-loop evaluation are 
warranted to realize its full potential in clinical natural lan­
guage processing.
Conclusion
To address the mismatch between example selection and task 
granularity, as well as the lack of practical integration between 
prompt design and self-improvement frameworks—both in the 
context of zero-shot clinical named entity recognition—this 
study proposes an ontology-enhanced multi-agent framework 
(OEMA). Experimental results on three benchmark datasets, in­
cluding the complex, real-world I2B2 2010 dataset, show that 
under strict matching criteria, the OEMA approach significantly 
outperforms previous zero-shot learning methods in terms of 
precision, recall, and F1 score across multiple backbone LLMs 
(including gpt-3.5, gpt-4.1, and gemini-2.5-flash). Moreover, un­
der relaxed matching criteria, OEMA achieves performance close 
to or even slightly exceeding that of the supervised learning 
model BioClinicalBERT, while substantially surpassing tradi­
tional machine learning methods such as CRF. In future work, 
we plan to further extend OEMA to support open-domain clinical 
NER tasks, negation and assertion status classification, and mul­
tilingual adaptability.
Author contributions
Xinli Tao (Data curation, Formal analysis, Investigation, 
Methodology, Software, Visualization, Writing—original draft), 
Xin Dong (Conceptualization, Data curation, Formal analysis, 
Methodology, Writing—original draft, Writing—review & editing), 
Qiang Zhu (Funding acquisition, Methodology, Writing—review & 
editing), and Xuezhong Zhou (Conceptualization, Funding acqui­
sition, Methodology, Resources, Supervision, Writing—review 
& editing)
Supplementary material
Supplementary material is available at JAMIA Open online.
Conflicts of interest
None declared.
JAMIA Open, 2026, Vol, 9, Issue 3                                                                                                                                                                                                                                                            
11

---

<!-- Page 12 -->

Funding
This work is partially supported by the National Natural Science 
Foundation of China (Nos. U23B2062, 82274352, 82374302), the 
Prevention and Control of Emerging and Major Infectious 
Diseases-National Science and Technology Major Project (No. 
2025ZD01903102).
Data availability
Our code and datasets are available at: https://github.com/ 
XinliTao/OEMA.
References
01. Kollapally NM, Dehkordi MKH, Perl Y, et al. Using clinical en­
tity recognition for curating an interface terminology to aid 
fast skimming of EHRS. In 2024 IEEE International Conference 
on 
Bioinformatics 
and 
Biomedicine 
(BIBM). 
IEEE; 
2024:6427-6434.
02. Landolsi MY, Hlaoua L, Ben Romdhane L. Information extrac­
tion from electronic medical documents: state of the art and 
future research directions. Knowl Inf Syst. 2023;65:463-516.
03. Nadkarni PM, Ohno-Machado L, Chapman WW. Natural lan­
guage processing: an introduction. J Am Med Inform Assoc. 
2011;18:544-551.
04. Wang Y, Wang L, Rastegar-Mojarad M, et al. Clinical informa­
tion extraction applications: a literature review. J Biomed 
Inform. 2018;77:34-49.
05. Jiang M, Chen Y, Liu M, et al. A study of machine-learning-based approaches to extract clinical entities and their asser­
tions from discharge summaries. J Am Med Inform Assoc. 
2011;18:601-606.
06. Huang Z, Xu W, Yu K. Bidirectional lstm-crf models for se­
quence tagging. arXiv preprint, arXiv:1508.01991, 2015, pre­
print: not peer reviewed. https://arxiv.org/abs/1508.01991
07. Alsentzer E, Murphy J, Boag W, et al. Publicly available clini­
cal BERT embeddings. In Proceedings of the 2nd Clinical 
Natural Language Processing Workshop; 2019:72-78.
08. Bayat N, Garcıa-Santa N, Cetina K, Martınez A. Survey and 
experiments on biomedical pre-trained language models for 
named entity recognition. In 2023 IEEE International 
Conference on Bioinformatics and Biomedicine (BIBM). IEEE; 
2023:4282-4288.
09. Gu Y, Tinn R, Cheng H, et al. Domain-specific language model 
pretraining for biomedical natural language processing. ACM 
Trans Comput Healthc. 2021;3(1):1-23.
10. Roumeliotis KI, Tselikas ND. Chatgpt and open-ai models: a 
preliminary review. Future Internet. 2023;15:192.
11. Touvron H, Martin L, Stone K, et al. Llama 2: open founda­
tion 
and 
fine-tuned 
chat 
models. 
arXiv 
preprint, 
arXiv:2307.09288, 2023, preprint: not peer reviewed. https:// 
arxiv.org/abs/2307.09288
12. Chowdhery A, Narang S, Devlin J, et al. Palm: scaling lan­
guage modeling with pathways. J Mach Learn Res. 2023; 
24:1-113.
13. Xie T, Li Q, Zhang J, Zhang Y, Liu Z, Wang H. Empirical study 
of zero-shot NER with chatgpt. In Proceedings of the 2023 
Conference on Empirical Methods in Natural Language 
Processing; 2023:7935-7956.
14. Zhao J, Guo Q, Liang J, Li Z, Xiao Y. Effective in-context learn­
ing for named entity recognition. In 2024 IEEE International 
Conference on Bioinformatics and Biomedicine (BIBM). IEEE; 
2024:1376-1382.
15. Hu Y, Chen Q, Du J, et al. Improving large language models 
for clinical named entity recognition via prompt engineering. 
J Am Med Inform Assoc. 2024, 31(9):1812-1820.
16. Wei X, Cui X, Cheng N, et al. Chatie: Zero-shot information ex­
traction 
via 
chatting 
with 
chatgpt. 
arXiv 
preprint, 
arXiv:2302.10205, 2023, preprint: not peer reviewed. https:// 
arxiv.org/abs/2302.10205
17.
Wang X, Wei J, Schuurmans D, et al. Self-consistency 
improves chain of thought reasoning in language models. In: 
The 
Eleventh 
International 
Conference 
on 
Learning 
Representations; 2023.
18. Xie T, Li Q, Zhang Y, Liu Z, Wang H. Self-improving for zero-shot named entity recognition with large language models. 
In Proceedings of the 2024 Conference of the North American 
Chapter of the Association for Computational Linguistics: 
Human Language Technologies (Volume 2: Short Papers); 
2024:583-593.
19. Wang A, Mei D, Zhang Z, et al. Reversener: a self-generated 
example-driven framework for zero-shot named entity rec­
ognition with large language models. arXiv preprint, 
arXiv:2411.00533, 2024, preprint: not peer reviewed. https:// 
arxiv.org/abs/2411.00533
20. Wang S, Sun X, Li X, et al. Gpt-ner: named entity recognition 
via large language models. In Findings of the Association for 
Computational Linguistics: NAACL 2025; 2025:4257-4275.
21. Zhang Z, You W, Wu T, Wang X, Li J, Zhang M. A survey of 
generative information extraction. In Proceedings of the 31st 
International Conference on Computational Linguistics; 
2025:4840-4870.
22. Savova GK, Masanz JJ, Ogren PV, et al. Mayo clinical text 
analysis and knowledge extraction system (ctakes): architec­
ture, component evaluation and applications. J Am Med 
Inform Assoc. 2010;17:507-513.
23. Devlin J, Chang M-W, Lee K, Toutanova K. Bert: pre-training 
of deep bidirectional transformers for language understand­
ing. In Proceedings of the 2019 Conference of the North 
American Chapter of the Association for Computational 
Linguistics: Human Language Technologies, Volume 1 (long 
and short papers); 2019:4171-4186.
24. Lee J, Yoon W, Kim S, et al. Biobert: a pre-trained biomedical 
language representation model for biomedical text mining. 
Bioinformatics. 2020;36:1234-1240.
25.
Huang K, Altosaar J, Ranganath R. Clinicalbert: modeling 
clinical notes and predicting hospital readmission. In: ACM 
Conference on Health, Inference, and Learning (CHIL) 
Workshop; 2020.
26. Uzuner €O, South BR, Shen S, DuVall SL. 2010 i2b2/va chal­
lenge on concepts, assertions, and relations in clinical text. J 
Am Med Inform Assoc. 2011;18:552-556.
12                                                                                                                                                                                                                                                            
JAMIA Open, 2026, Vol, 9, Issue 3

---

<!-- Page 13 -->

27. Du J, Xiang Y, Sankaranarayanapillai M, et al. Extracting 
postmarketing adverse events from safety reports in the 
vaccine adverse event reporting system (VAERS) using 
deep 
learning. 
J 
Am 
Med 
Inform 
Assoc. 
2021; 
28:1393-1400.
28. Chalapathy R, Borzeshi EZ, Piccardi M. Bidirectional LSTM-CRF for clinical concept extraction In: Rumshisky A, Roberts 
K, Bethard S, Naumann T, eds. Proceedings of the Clinical 
Natural 
Language 
Processing 
Workshop 
(ClinicalNLP); 
2016:7-12.
29. Loshchilov I, Hutter F. Decoupled weight decay regularization. 
In: International Conference on Learning Representations 
(ICLR); 2019.
30. Diaz Ochoa JG, Layer N, Mahr J, et al. Optimized BERT-based 
NLP outperforms zero-shot methods for automated symptom 
detection in clinical practice. Front Digit Health. 2025;7:1623922.
© The Author(s) 2026. Published by Oxford University Press on behalf of the American Medical Informatics Association.
This is an Open Access article distributed under the terms of the Creative Commons Attribution-NonCommercial License (https://creativecommons.org/licenses/by-nc/4.0/), 
which permits non-commercial re-use, distribution, and reproduction in any medium, provided the original work is properly cited. For commercial re-use, please contact 
reprints@oup.com for reprints and translation rights for reprints. All other permissions can be obtained through our RightsLink service via the Permissions link on the 
article page on our site—for further information please contact journals.permissions@oup.com.
JAMIA Open, 2026, 9, 1–13
https://doi.org/10.1093/jamiaopen/ooag049
Research and Applications
JAMIA Open, 2026, Vol, 9, Issue 3                                                                                                                                                                                                                                                            
13

---
