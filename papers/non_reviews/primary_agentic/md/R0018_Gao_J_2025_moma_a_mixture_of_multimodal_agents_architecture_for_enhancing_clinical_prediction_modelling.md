---
title: "MoMA: a mixture-of-multimodal-agents architecture for enhancing clinical prediction modelling."
first_author: "Gao J"
year: 2025
doi: "10.1038/s41746-025-02219-4"
pmid: "41366502"
pmcid: "PMC12804996"
study_type: "Empirical study"
source_pdf: "../pdf/R0018_Gao_J_2025_moma_a_mixture_of_multimodal_agents_architecture_for_enhancing_clinical_prediction_modelling.pdf"
total_pages: 13
---

# MoMA: a mixture-of-multimodal-agents architecture for enhancing clinical prediction modelling.

**Authors:** Gao J, Rahman M, Caskey J  
**Year:** 2025  
**Journal:** NPJ Digit Med  
**PMID:** 41366502  
**PMCID:** PMC12804996  
**DOI:** 10.1038/s41746-025-02219-4  
**Source PDF:** [R0018_Gao_J_2025_moma_a_mixture_of_multimodal_agents_architecture_for_enhancing_clinical_prediction_modelling.pdf](../pdf/R0018_Gao_J_2025_moma_a_mixture_of_multimodal_agents_architecture_for_enhancing_clinical_prediction_modelling.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
https://doi.org/10.1038/s41746-025-02219-4
MoMA: a mixture-of-multimodal-agents
architecture for enhancing clinical
prediction modelling
Check for updates
Jifan Gao1, Mahmudur Rahman1, John Caskey1, Madeline Oguss1, Ann O’Rourke1, Randall Brown1,
Anne Stey2, Anoop Mayampurath1, Matthew M. Churpek1, Guanhua Chen1
& Majid Afshar1
Multimodal electronic health record (EHR) data provide richer, complementary insights into patient
health compared to single-modality data. However, effectively integrating diverse data modalities for
clinical prediction modeling remains challenging due to the substantial data requirements. We
introduce a novel architecture, Mixture-of-Multimodal-Agents (MoMA), designed to leverage multiple
large language model (LLM) agents for clinical prediction tasks using multimodal EHR data. MoMA
employs specialized LLM agents (“specialist agents”) to convert non-textual modalities, such as
medical images and laboratory results, into structured textual summaries. These summaries, together
with clinical notes, are combined by another LLM (“aggregator agent”) to generate a uniﬁed
multimodal summary, which is then used by a third LLM (“predictor agent”) to produce clinical
predictions. Evaluating MoMA with different modality combinations and prediction settings, MoMA
outperforms existing methods on three prediction tasks using private datasets, highlighting its
enhanced accuracy and ﬂexibility across various tasks.
Modern healthcare increasingly leverages electronic health records (EHRs),
which integrate diverse patient data modalities, such as clinical notes,
medical images, vital signs, and laboratory results1. Each modality con-tributes unique, complementary information: clinical notes summarize
patient symptoms, diagnoses, and treatments as documented by healthcare
professionals; medical images objectively depict anatomical structures and
pathology, facilitating disease detection and monitoring; laboratory and
vital sign data quantify physiological states and abnormalities. The inte-gration of multimodal EHR data enables a more holistic understanding of a
patient’s health conditions. Machine learning models that integrate task-relevant multimodal EHR have been shown to yield superior performance
compared to those relying on a single modality2–6.
Multimodal integration methodologies typically fall into three cate-gories: early fusion (concatenating inputs before training), joint fusion (co-learning representations during training), and late fusion (combining out-puts from separately trained models)7,8. Joint fusion learns a shared
embedding space across modalities, which can represent cross-modal
relationships beyond those considered in early or late fusion. Various
methods have been developed for learning this shared vector space,
including cross-attention mechanisms9, mixture-of-expert framework10,
contrastive learning11, masked vision/language modeling12, and variational
approaches13. This method has consistently demonstrated superior
performance compared to early and late fusion strategies across diverse
clinical applications14–16.
In particular, the recent surge of multimodal large language models
(LLMs) is advancing the development of joint fusion methods. Vision
language models, such as BLIP-217, Flamingo18, Kosmos-219, and PaLM-E20,
have achieved state-of-the-art results while learning uniﬁed representations
for images(or videos) and text from pairedcorpora. Beyond vision and text,
ImageBind21 and OneLLM22 expand the shared space to six or more mod-alities, delivering competitive performance by contrastively aligning each
additional signal to an image- or language-anchored representation. In the
medical domain, LLaVA-Med23, VILA-M324, and GSCo25 align radiology
images with paired reports and achieved strong performance in
various tasks.
All of these approaches, however, still depend on large paired multi-modal datasets to learn a joint vector space, requiring non-trivial supervised
alignment when a new modality is introduced incrementally. In healthcare,
obtaining sufﬁcient paired data is challenging due to the complexities
associated with linking distinct modality-speciﬁc resources to the same
patient or clinical encounter26, coupled with inherent data fragmentation in
healthcare systems27. These limitations present substantial obstacles to
developing accurate multimodal models when lacking sufﬁcient paired data
for learning the shared vector space across various modalities.
1University of Wisconsin-Madison, Madison, WI, USA. 2Northwestern University, Chicago, IL, USA.
e-mail: gchen25@wisc.edu; mafshar@medicine.wisc.edu
npj Digital Medicine | (2026) 9:46 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

Given these limitations, the fundamental motivation behind our
method is to leverage the inherent capability of pretrained LLMs totranslate
multimodal clinical data into natural language. LLMs are widely recognized
for their capability to capture semantic meaning from text28,29, including
clinicalnotes30.Whenprovidedwithclinicaltextinputs,LLMscanalsoserve
as classiﬁers in clinical prediction tasks and have achieved outstanding
performance31–33. Modern multimodal LLMs can also understand mod-alities beyond plain text, including medical images23,34 and structured EHR
data35,36,andcanconvertnon-plaintextdataintotextsummaries.Becauseof
these rapid advances in multimodal LLMs, which demonstrate that rich
semantics from non-text sources can be effectively translated into natural
language, and the view from cognitive theory that language is central to
human cognition37, the converted text can serve as an aligned space, ana-logoustothesharedvectorspaceusedintraditionaljoint-fusionmultimodal
approaches. Importantly, this conversion can be performed in a zero-shot
manner using pretrained LLMs, avoiding the extensive data requirements
typically associated with constructing such vector spaces.
In addition, studies have introduced the collaborative potential of
LLMs whereby an LLM agent produces an improved response when
incorporatingoutputsfromotherLLMagents38.Thisdiscoverysuggeststhat
introducing additional LLM agents, following the multimodal LLMs, to
integrate original clinical text with LLM-generated summaries from non-text modalities could beneﬁt predictive performance. Motivated by this
observation, we propose the Mixture-of-Multimodal-Agents (MoMA)
architecture for clinical prediction with multimodal EHR data (Fig. 1). In
MoMA, each non-text modality is processed by a pretrained, modality-specialized LLM agent that converts the non-text data into a corresponding
text summary. These generated text summaries, along with existing clinical
notes, are then integrated by an aggregator agent to form a uniﬁed narrative,
which is used by a ﬁnal predictor agent to generate clinical predictions.
Details of the MoMA architecture are described in the Methods section.
The sequential transfer of these summaries harnesses the collaborative
potential of LLMs, facilitating an effective integration of multimodal EHR
data. MoMA can immediately leverage advances in any multimodal LLMs
without retraining, because the non-text to text conversion can be swapped
without retraining the rest of the system. Unlike existing multimodal LLMs
thatrequirepairedmultimodaldatatolearnasharedvectorspace,MoMAis
an architecture that incorporates existing state-of-the-art multimodal LLMs
in a plug-and-play fashion. Moreover, this architecture reduces training
requirements by allowing the specialist and aggregator agents to operate in a
zero-shot manner, with only the predictor agent requiring ﬁne-tuning.
We validated the MoMA architecture on real-world, private datasets
across three clinical tasks (chest trauma severity stratiﬁcation, multitask
chest and spine trauma severity stratiﬁcation, and unhealthy alcohol use
screening) with different combinations of modalities. Our results show that
MoMA not only achieves superior performance in the overall testing setbut
also outperforms baseline models in every sex and race subgroup. Our
ablation study reveals that the performance improvements beneﬁt not only
from the LLMs’ text understanding capabilities but also from the effective
integration of non-text modalities.
Traditional approaches to developing multimodal prediction models
in healthcare require large volumes of high-quality paired EHR data to learn
effective joint fusion representations, a requirement that is often unmet due
to data quality challenges and strict privacy regulations that complicate the
sharing of pretraining models39,40. By leveraging open-source LLMs, our
MoMA architecture circumvents these obstacles by translating non-text
modalities into the natural language space without the need for extensive
paired datasets. This not only reduces the resource burden associated with
traditional joint fusion methods but also enables institutions with limited
access to comprehensive multimodal data to develop accurate clinical pre-diction models.
Results
Datasets and cohort characteristics
We validated the MoMA architecture on three clinical prediction tasks
using private datasets collected from the University of Wisconsin Hospitals
and Clinics (UW Health): chest trauma severity stratiﬁcation, multitask
chest and spine trauma severity stratiﬁcation, and unhealthy alcohol use
screening. These tasks differ in complexity and classiﬁcation structure: the
ﬁrst involves multiclass classiﬁcation for chest trauma, the second jointly
predicts multiclass severity for both chest and spine, and the third addresses
binary classiﬁcation for unhealthy alcohol use. They also involve distinct
modality combinations: the ﬁrst two tasks integrate free text clinical notes
and chest radiographs, while the unhealthy alcohol use screening task
combines free text and lab measurements.
Traumatic injuries are the leading cause of death among people
younger than 4541. Chest trauma is one of the most commonly encountered
trauma injuries. Nearly half of trauma-related deaths occur after hospital
The chest radiograph 
reveals low lung 
columns. There is a 
retrocardiac opacity 
…
Paent, 57 years old, 
involved in a motor 
vehicle collision. 
Complained of right 
chest pain…….
Specialist 
agent 1
This paent is…
…
…
Output
Predictor 
agent
Clinical notes
Agent-generated 
image summary
Medical images
BUN: 44mg/dL
Creanine: 7.50 
mg/dL
…
…
Specialist 
agent 2
- Elevated Blood 
Urea Nitrogen (BUN) 
levels…
- …
Agent-generated 
tabular EHR summary
ry
Tabular EHR
Aggregator 
agent
Agent-generated 
image summary
Agent-generated 
aggregated summary
:  parameters trainable
:  parameters frozen
Fig. 1 | Architecture of MoMA. Non-plain-text modalities, including medical
images and tabular EHR data, are transformed into text summaries by specialist
agents. These agent-generated summaries are then appended to the original clinical
notes and passed to the aggregator agent, which produces a comprehensive and
concise summary from the combined text. This aggregated summary is subsequently
fed into a predictor agent to generate output predictions. Given the well-known
capabilities of LLMs in clinical summarization, both the specialist and aggregator
agents operate in a zero-shot setting, with only the predictor agent requiring training
or ﬁne-tuning, which reduces computational costs during the training phase.
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
2

---

<!-- Page 3 -->

admission42and timelystratiﬁcationof chesttrauma injuryseveritycanhelp
triage patients and predict complications43. The cohort used for the chest
trauma severity stratiﬁcation task was collected between January 2015 and
December 2019, with a total sample size of 2722 unique patients. This task
involved a three-class classiﬁcation of injury severity, annotated as negative,
minor/moderate,and serious or greater. A team of certiﬁed trauma registrar
codersatUWHealthconductedextensivemanualchartabstractionforeach
patient encounter, adhering to American College of Surgeons (ACS) and
TraumaQualityImprovementProgram(TQIP)standards44tocalculateand
validate Abbreviated Injury Scale (AIS) scores and associated trauma
metrics45. Each patient encounter includes clinical notes as the text modality
and chest radiographs as the non-text modality from the EHR.
Using the same cohort from the chest trauma severity stratiﬁcation
task, we deﬁned a more complex multitask setting where models simulta-neously predict injury severity for both the chest and spine. Each encounter
is labeled using the same annotation protocol as the chest trauma severity
stratiﬁcation task, with injury severity assessed for the chest and spine. Each
sample contains clinical notes as the text modality and chest radiographs as
the non-text modality.
We also validated MoMA in an unhealthy alcohol use screening task.
Alcohol misuse is recognized by the World Health Organization as one of
thetopﬁveriskfactorscontributingtodiseaseburden46andtimelyscreening
for unhealthy alcohol use can help mitigate the risk of alcohol-related
harm47. In a prospective study, two research teams were deployed to screen,
consent, and enroll 2096 consented patients between September 2021 and
February 2024, into the Tobacco, Alcohol, Prescription Medications, and
other Substance (TAPS) screening tool, recommended by the National
Institute on Drug Abuse48, to assess unhealthy alcohol use in the past three
months. This task uses whether a patient had unhealthy alcohol use in the
previous three months as labels for binary classiﬁcation. The emergency
department (ED) recruitment team, comprising trained coordinators,
screened willing patients for eligibility. Upon admission, an addiction
medicine research team approached eligible patients to obtain informed
consentandadministertheTAPSscreeningtool,withparticipantsreceiving
a gift card upon completion. The manual screen results were collected in a
survey database and linked to the patient’s related EHR encounter con-taining clinical notes as the text modality and lab measurements in tabular
format as the non-text modality from the EHR.
We conducted temporal validation on the three tasks to ensure the test
sets are independent of the development set. For chest trauma severity
stratiﬁcation and multitask chest and spine trauma severity stratiﬁcation,
the development set used data collected from January 2015 to December
2018 and the test set used data collected from January 2019 to December
2019. For unhealthy alcohol use screening, the development set used data
collected from September 2021 to August 2023 and the test set used data
collected from September 2023 to January 2024. The characteristics of the
two cohorts are shown in Table 1.
Overall performance
For the chest trauma severity stratiﬁcation task and the multitask chest and
spine trauma stratiﬁcation, we ﬁne-tuned ClinicalBERT49 with free text,
following the methodology described in Gao et al.5 as a published baseline.
For unhealthy alcohol use screens, we compared our methods to a trained
1-dimensional convolutional neural network (1D-CNN) model from
Afshar et al.50, which processes clinical text mapped to medical concepts
from the National Library of Medicine (CUI; concept unique identiﬁer).
These published baselines represent the current state-of-the-art (SOTA)
approach for the three tasks (see the Methods section for more detailed
descriptions). We also compared MoMA to LLaVA-Med23, a widely used
and representative multimodal LLM baseline in the medical domain51–53, on
both the chest trauma severity stratiﬁcation task and the multitask chest and
spine trauma stratiﬁcation task. LLaVA-Med models were ﬁne-tuned using
the development set, with details described in the Methods section. Though
LLaVA-Med does not support tabular data inputs, we converted tabular
EHR data to plain text and ﬁnetune LLaVA-Med for the unhealthy alcohol
use screening task without any image input. In addition, we evaluated the
MoMA approach against two vector-based multimodal fusion methods:
one using a cross-attention module to integrate representation vectors from
two different modalities54, and the other using a Mixture-of-Experts (MoE)
mechanism for multimodal fusion55. Details of these two approaches are
describedintheMethodssection.Forthecross-attentionandMoEbaselines
of both tasks and the published baseline of the chest trauma severity stra-tiﬁcation and the multitask chest and spine trauma severity stratiﬁcation
task, we used the development and test sets as described in Table 1 to
reimplement these methods. While we had access to the trained 1D-CNN
model for unhealthy alcohol use screen positives, we did not have access to
the original training dataset due to data restrictions. Therefore, the pub-lished baseline model had the advantage of being trained on a much larger
dataset with a total of 54,915 encounters.
Since macro- and micro-F1 scores are standard metrics for multiclass
classiﬁcation56,57, we used them to evaluate chest trauma severity stratiﬁca-tion and multitask chest and spine trauma stratiﬁcation. For the binary task
of unhealthy alcohol use screening, we used AUROC (Area Under the
Receiver Operating Characteristic Curve) and AUPR (Area Under the
Precision-Recall Curve), which are widely used in binary classiﬁcation
tasks58,59.
The performancemetrics are summarized in Fig. 2, wherebest baseline
results, LLaVA-Med for chest trauma and multitask trauma stratiﬁcation,
and the published baseline for the unhealthy alcohol use screening, are
highlighted using dotted lines for direct comparison; corresponding
numerical results are provided in Supplementary Table 1. On both the chest
trauma and multitask trauma stratiﬁcation tasks, the MoMA outperformed
all baselines, including the ﬁne-tuned LLaVA-Med. Notably, it greatly
outperformed the published baselines as well as the cross-attention and
MoE baselines. In particular, for chest trauma severity stratiﬁcation, both as
a single task and within the multitask setting, MoMA achieved macro-F1
Table 1 | Cohort characteristics and label distributions
Trauma severity
stratiﬁcation
Unhealthy alcohol use
screening
Development
Test
Development
Test
Encounters, n
3451
870
1576
482
Age,
median (IQR)
58 (37,74)
62 (42,77)
63 (50,73)
64 (51,73)
Total hours of
stay,
median (IQR)
104 (59,189)
104
(52,190)
100 (65,175)
144
(84,253)
Female, n (%)
1303 (37.8)
346 (39.8)
744 (47.2)
207 (42.9)
White, n (%)
3180 (92.1)
786 (90.3)
1418 (90.0)
432 (89.6)
Labels for chest trauma severity stratiﬁcation
Negative
2184 (63.3)
538 (61.8)
-
-
Minor/
moderate
398 (11.5)
97 (11.1)
-
-
Serious or
greater
869 (25.1)
235 (27.0)
-
-
Labels for spine trauma severity stratiﬁcation
Negative
2394 (69.4)
626 (72.0)
-
-
Minor/
moderate
773 (22.4)
187 (21.5)
-
-
Serious or
greater
284 (8.2)
57 (6.6)
-
-
Labels for unhealthy alcohol use screening
Negative
-
-
235 (14.9)
78 (16.2)
Positive
-
-
1341 (85.1)
404 (83.8)
The columns under "Trauma severity stratiﬁcation" present statistics of both the chest
traumaseverity stratiﬁcation and the multitask chest and spine trauma severity stratiﬁcation task, as
these two tasks were conducted on the same cohort.
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
3

---

<!-- Page 4 -->

scores near 0.85 and micro-F1 scores above 0.90. For spine trauma strati-ﬁcation in the multitask setting, it achieved macro-F1 scores above 0.75 and
micro-F1 scores close to 0.90. While a third modality (lab measurement) to
MoMA was feasible for the trauma severity stratiﬁcation tasks, we found
that performance had already saturated with two modalities, and adding
tabular data with laboratory results offered no additional gains (see Sup-plementary Table 10). For the unhealthy alcohol use screen task, the pub-lished baseline performed better than LLaVA-Med, the cross-attention and
MoE methods, as expected given its training on a larger dataset. We also
retrained a 1D-CNN model, following the approaches in the published
baseline, on the same small cohort used by MoMA and observed that it
underperformed (AUROC 0.641, AUPR 0.325, see Supplementary Table 9)
relative to the published baseline model trained on the larger dataset.
Despite these, MoMA achieved stronger results, with an AUROC of around
0.75 and an AUPR near 0.50.
To provide a comprehensive evaluation, we also reported macro-AUROC for the chest trauma severity and multitask chest and spine trauma
stratiﬁcation tasks, as well as F1 scores for the unhealthy alcohol use
screening task in the Supplementary Table 2. These additional results are
consistent with the trends shown in Fig. 2.
Subgroup analysis
Subgroup analysis is essential in clinical prediction models to ensure con-sistent performance across patient populations. By evaluating model per-formance across subpopulations, such as different racial and sex groups,
researchers can identify variations in performance that may affect certain
populations. The subgroup analysis results are presented in Fig. 3 (see also
Supplementary Table 3 and Supplementary Table 6). Because the limited
number of non-white cases in the unhealthy alcohol use screening cohort
ledtohighvariance,weexcludedthecomparisonforthewhitevs.non-white
subgroups. Across all other subgroups, the MoMA architecture consistently
achieved the best performance. Furthermore, we conducted paired t-tests to
compare performance between females and males and between non-white
and white individuals. MoMA demonstrated consistent performance across
subgroups, while the baseline methods showed notable differences in sub-group performance in the chest trauma severity stratiﬁcation and the
multitask chest and spine trauma severity stratiﬁcation tasks.
Ablation study
To validate the contribution of non-text modalities to the improved per-formance, we conducted ablation studies in which non-text inputs were
removed while keeping the remaining components of MoMA unchanged.
Speciﬁcally, we excluded chest radiographs in the chest trauma severity
stratiﬁcation and themultitaskchest and spine trauma severitystratiﬁcation
tasks and lab measurements in the unhealthy alcohol use screening cohort.
The results are presented in Fig. 4, with corresponding numerical values
provided in Supplementary Table 7 for reference. MoMA with multimodal
input outperformed its text-only counterparts. These results highlight that
MoMA’s improved performance is not only attributed to the enhanced text
understanding capabilities of LLMs but also to the architecture’s ability to
effectively integrate and leverage non-text modalities.
Case study
Figure 5 provides examples illustrating how the MoMA architecture
effectively incorporated non-text information and synthesized all available
data into an aggregated summary. In the upper example, the chest radio-graph specialist agent analyzed radiographic images to identify or exclude
severe conditions. In this case, the agent’s output conﬁrmed the absence of
severe ﬁndings, enabling the architecture to accurately stratify the injury as
moderate. However, the text-only approach incorrectly classiﬁed the case as
severe, highlighting its limitation in utilizing critical radiographic infor-mation. In the lower example, the specialist agents and the aggregator agent
Fig. 2 | Comparison of discriminative performance and 95% conﬁdence intervals
between MoMA, the published SOTA baseline, and the cross-attention, MoE-based fusion, and ﬁne-tuned LLaVA-Med. Dotted lines mark the strongest base-lines, LLaVA-Med for chest trauma and multitask chest and spine trauma stratiﬁ-cation, and the published baseline for the unhealthy alcohol use screening.
Conﬁdence intervals were calculated using bootstrap methods. On the unhealthy
alcohol use screening task, we converted tabular data to text and passed it together
with free text to LLaVA-Med without any image modalities. MoMA consistently
outperforms all applicable baselines across these clinical tasks.
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
4

---

<!-- Page 5 -->

Fig. 3 | Comparison of model performance across racial and sex subgroups. We
excluded the comparison for the white vs. non-white subgroups in the unhealthy
alcohol use screening task due to the limited number of cases in the non-white
subgroup. Statistically signiﬁcant differences in performance within each group are
marked with asterisks. MoMA achieves the highest and consistent performance
across all subgroups in these clinical tasks.
Fig. 4 | Ablation study evaluating the impact of removing non-text modalities from MoMA’s input. MoMA consistently achieves superior performance compared to its
text-only counterparts, demonstrating that performance improvements arise from the effective utilization of non-text modalities.
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
5

---

<!-- Page 6 -->

collaboratively processed extensive clinical text (containing thousands of
words) and lab measurements (comprising tens of measurements). These
inputs were distilled into a concise, focused summary that preserved critical
information while ﬁltering out irrelevant details, which allowed the pre-dictor agent to make an accurate classiﬁcation while enhancing the trans-parency and interpretability of MoMA’s decision-making process.
To illustrate how responses from specialists are integrated by the
aggregator agent, we used Qwen2.5-7B-Instruct60,61 to compare the
chest radiograph specialist’s textual impressions with the aggregator’s
ﬁnal summaries in Table 2. Note that this Qwen2.5-7B-Instruct is only
for analyzing results and not a part of MoMA. Original free text is not
shown here due to its length and privacy considerations. In our case
analyses, the chest radiograph specialist functioned as a consultant as
prompted in Supplementary Note 3. The aggregator uses the clinical
note as the primary information resource and selectively incorporates
chest radiograph ﬁndings only when they clarify or corroborate the
text (e.g., “Both the Aggregator and the chest radiograph specialist
note no pneumothorax”). When the note already provides clear,
decisive evidence, imaging evidence is down-weighted, and no
instances where the specialist summary overwrote textual information
(e.g., “The specialist reports right basal atelectasis, small right pleural
effusion, and cardiomegaly, whereas the Aggregator—guided by the
original clinical and radiology notes—states no effusion or atelectasis
and does not mention cardiomegaly”).
Discussion
In this work, we introduced Mixture-of-Multimodal-Agents (MoMA), a
ﬂexible architecture designed to harness the power of pretrained LLMs for
clinical prediction tasks involving multimodal medical data. MoMA adopts
a modular, plug-and-play design that enables state-of-the-art LLMs to serve
as specialist agents for processing speciﬁc data types, allowing them to be
easily swapped or extended based on task requirements. The proposed
architecture was validated on three clinical tasks involving different com-binations of EHR modalities (radiographs + clinical text and lab mea-surements + clinical text) and different prediction types (multiclass,
multitask, and binary classiﬁcation). Additionally, all the tasks utilized
private datasets, ensuring that there was no risk of data leakage from the
LLMs’ pretraining phase, as publicly available datasets may have been
incorporated into their pretraining phase. Across these tasks, MoMA
achieved superior performance compared to baseline methods, showcasing
its potential as a highly effective and ﬂexible solution to handling a wide
range of clinical prediction tasks.
The fundamental rationale of MoMA is that clinical risk prediction
beneﬁtsfromaholisticsynthesisofmultimodalEHR.Thoughnotoperating
The paent has exhibited signs of acve or recent alcohol misuse in the past three months, characterized by excessive drinking, a history of 
problemac drinking, and symptoms of withdrawal. The paent's consumpon of 12 oz of liquor daily and elevated blood alcohol level of 253 
mg/dL on admission indicate recent and potenally excessive alcohol consumpon. The paent's past medical history of alcohol abuse with 
alcohol-induced disorder also suggests a paern of problemac drinking.
Lab measurements provide addional evidence of unhealthy alcohol use. The elevated serum blood alcohol level is a direct indicator of recent 
alcohol consumpon. Indirect evidence includes elevated AST and ALT levels, which suggest liver dysfuncon, a common consequence of 
chronic alcohol misuse. The increased MCV (implied by AST and ALT elevaons) may also indicate liver dysfuncon and chronic alcohol 
consumpon.
Biomarkers such as elevated ALK PHOSPHATASE levels can serve as indicators of heavy alcohol use. Other notable ﬁndings include elevated 
WBC count, bilirubin, and total protein levels, which may indicate an inﬂammatory response, liver dysfuncon, and anemia, all of which can be 
associated with chronic alcohol consumpon.
In conclusion, the paent's behavioral paerns, lab results, and biomarkers suggest unhealthy alcohol use, warranng further evaluaon and 
treatment.
The chest X-ray reports in the original text: 
“...Mildly displaced fracture of the le anterolateral sixth 
rib and nondisplaced, fracture of the le lateral seventh 
rib…”
CXR-LLAVA (image agent) generated summary: 
“The radiologic report reveals mild elevaon of the le 
hemidiaphragm. No signs of pulmonary edema, pleural 
eﬀusions, or pneumonia are observed.”
True label: moderate
Text-only model predicon: severe 
MoMA predicon: moderate 
-----------------------------------------------------------------------------------------------------------------------------
Fig. 5 | The upper section showcases the output of the chest X-ray specialist agent,
which excludes the presence of severe conditions, enabling MoMA to accurately
classify the case as a moderate injury. The lower section provides an example where
clinical text and lab results are condensed into a concise summary by the specialist
and aggregator agents. This summarized information allows the predictor agent to
make predictions with improved interpretability compared to directly using all input
text for classiﬁcation.
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
6

---

<!-- Page 7 -->

on raw data like pixels that maximize a model’s representational capacity,
MoMA’s specialist produces a complementary and denoised textual
impression which the aggregator then collaboratively fuses with the original
note. While this conversion can lose information, empirically, we ﬁnd that
the beneﬁt of denoising and complementarity outweighs the cost of infor-mation loss. Table 2 illustrates how the aggregator integrates specialist
agents’ outputs in a consultant role, selectively collecting the summaries
from specialist agents when they clarify the clinical note, and not having
them dominate the aggregated summary.
Current studies on multi-agent architectures have largely emphasized
their enhanced text understanding capabilities, particularly in generative
tasks62–65.However,theyhaveyettodemonstratewhethersucharchitectures
can effectively leverage their text understanding abilities to improve pre-diction performance in classiﬁcation tasks involving multimodal EHR data,
which is a critical need in clinical applications. Our work directly addresses
this gap by introducing MoMA, which harnesses the text understanding
power of LLMs to achieve superior performance in clinical classiﬁcation
tasks across various modalities. To further illustrate its utility, we provided
Table 2 | Three case studies illustrating how the chest radiograph agent inﬂuences the aggregator agent
Chest radiograph specialist agent output
Aggregator agent output
Comparison
The radiologic report reveals an enlarged cardiac
silhouette without deﬁnite vascular congestion. There is
no evidence of pneumonia. The radiologic report
reveals the presence of right basal atelectasis and a
small right pleural effusion. There is no evidence of
pneumothorax or pulmonary edema. The heart shows
moderate cardiomegaly.
The patient is an **-year-old male who presented to the
emergency department after a fall from a deck onto
concrete. He reported left elbow and left leg pain.
Clinical notes and radiology reports indicate the
following chest trauma injuries: * Acute left lateral sixth
rib fracture with a small extrapleural hematoma (X-RAY
CHEST SINGLE VIEW) * No pneumothorax or pleural
effusion The patient is awake and alert, in no acute
distress, and is not on backboard or in a collar. He has a
pacemaker in his left chest, which does not appear to be
ﬁring on continuous monitor. The LLM-generated
radiology reports do not contradict the clinical notes
and radiology reports, but rather provide additional
information about the patient’s chest. Determination of
Chest AIS: Based on the summary, the chest AIS is 2,
indicating a moderate severity of chest trauma. The
patient has a rib fracture with a small extrapleural
hematoma, but no pneumothorax or pleural effusion,
which suggests a moderate level of severity.
Agreements: Both the Aggregator and the chest
radiograph specialist note no pneumothorax.
Differences : The specialist reports right basal
atelectasis, small right pleural effusion, and
cardiomegaly, whereas the Aggregator—guided by
the original clinical and radiology notes—states no
effusion or atelectasis and does not mention
cardiomegaly. These discrepancies reﬂect that the
specialist’s ﬁndings were not reinforced by the
source notes and thus were excluded.
The radiologic report reveals a left mediastinal shift.
There is evidence of a small amount of right pleural
effusion and right basal consolidation. No
pneumothorax is observed.
Summary of Chest Trauma Injuries: * R rib cage injury
(fracture of the 8th right rib) * Right pleural effusion
(small amount) Summary of Chest Trauma Severity: *
The patient presented with chronic pain on methadone,
which may have contributed to the severity of the chest
trauma. * The patient’s vital signs were stable, with a
blood pressure of 177/110 and a heart rate of 88. * The
patient was intubated and received mannitol and
nicardipine for increased intracranial pressure. * The
patient’s respiratory status was stable, with an oxygen
saturation of 93% on vent. Determination of Chest AIS:
* Based on the summary of chest trauma injuries and
severity, I determine the chest AIS to be 2.
Agreements: Both summaries identify a small right
pleural effusion. Differences : The specialist’s
ﬁndings of left mediastinal shift and right basal
consolidation are not included, as they were not
conﬁrmed by the original reports.
The radiologic report indicates that the lungs are well
expanded and clear. The cardiomediastinal
silhouette, hilar contours, and pleural surfaces
appear normal. There is no presence of pleural
effusion or pneumothorax.
The patient is a **-year-old female who was involved in
a bicycle accident and presented to the emergency
department with a loss of consciousness (LOC) and a
lac on the right side of her face. She was helmeted and
traveling at a speed of 5-8 MPH when she lost control
and went over her handlebars. The patient was found to
have a minimally displaced fracture of the right third rib
and a mildly displaced fracture of the right distal clavicle
on a chest CT scan. Radiology Reports: * X-RAY
CHEST SINGLE VIEW: No acute cardiopulmonary
ﬁnding. * CT TRAUMA CHEST W IV CONTRAST:
Minimally displaced fracture of the right third rib, mildly
displaced fracture of the right distal clavicle. * CT
CERVICAL SPINE W/ O IV CONTRAST: No acute
fracture or malalignment of the cervical spine,
nondisplaced fracture of the right T1 transverse
process, mild fullness of the right palatine tonsil. LLM-generated Radiology Reports: * The lungs are well
expanded and clear. The cardiomediastinal
silhouette, hilar contours, and pleural surfaces
appear normal. There is no presence of pleural
effusion or pneumothorax. Based on the radiology
reports, the patient’s chest injuries are classiﬁed as
follows: * Right third rib fracture * Right distal clavicle
fracture Chest AIS: 2 The patient’s overall chest trauma
severity is considered to be mild, with no life-threatening injuries.
Agreements: The chest radiograph specialist’s
observations that the lungs are well expanded and
clear and that there is no pleural effusion or
pneumothorax are fully integrated into the
Aggregator’s summary, conﬁrming alignment with
the original radiology ﬁndings. Differences : None;
the Aggregator’s description does not contradict or
omit any key statements from the specialist.
Ineach case, the aggregator agentselectivelycollects informationfrom the chestradiographagent’s ﬁndingsinto itsoverall summary.The Comparisoncolumnshows the agreement anddifferencebetween
the chest-radiograph specialist’s textual impressions and the Aggregator’s ﬁnal summaries, generated by an LLM (Qwen2.5-7B-Instruct). Agreements are highlighted in bold, and differences are
highlighted with underlines.
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
7

---

<!-- Page 8 -->

detailedcasestudyresultsshowcasinghowMoMA’sspecialistagentsextract
and summarize key information from diverse input modalities. These
agents contribute unique perspectives, which are then integrated by the
aggregator agent to distill complex data into concise summaries. This
sequential approach improves the transparency of the decision-making
process. In clinical settings, where understanding the rationale behind
predictions is as important as achieving high accuracy, MoMA offers an
effective solution that combines performance with interpretability.
Unlike common multimodal integration methodologies that require
extensivepairedpretrainingdata,MoMAoffersasigniﬁcantadvantageinits
ﬂexibility to utilize existing pretrained models for “projecting" non-text
modalities into the text space. This independence allows MoMA to gen-eralize better across diverse clinical tasks without being constrained by the
availability of speciﬁc paired datasets during pretraining. By leveraging
pretrained multimodal LLMs, MoMA encodes heterogeneous data types
efﬁciently, combining their strengths in a uniﬁed architecture that is
adaptable to varying input formats, such as sequential tabular data or
variablenumbersofmedicalimages.Transformingallmodalitiestotextalso
leverages the strengths of LLMs as language models that excel with
textual input.
In this work, MoMA demonstrated superior performance in clinical
tasks involving different combinations of EHR modalities: chest radio-graphs with clinical text, and lab measurements with clinical text. Lever-aging recent advances in multimodal LLMs, MoMA can be readily adapted
to various clinical scenarios by incorporating diverse non-text modalities
beyond the chest radiographs and lab measurements presented here, simply
byselectingappropriatespecialistagents.Forexample,specialistagentssuch
as BrainGPT66 for 3D CT scans, HistoGPT67 for histopathology images, and
scChat68 for single-cell sequencing data can be easily integrated into the
MoMA workﬂow when these modalities are involved. Moreover, MoMA’s
modular design facilitates the seamless integration of newer and more
advanced LLMs as specialist, aggregator, or predictor agents, underscoring
its ﬂexibility and broad applicability.
In our experiments, we observed that adding tabular data (laboratory
measurements) as a third modality did not further improve MoMA’s per-formance on trauma severity stratiﬁcation (Supplementary Table 10). This
ﬁnding is consistent with the nature of the outcome: the outcome (Abbre-viated Injury Scale) is driven primarily by documented anatomic injuries
recorded in clinical notes and imaging, whereas routine laboratory values
(e.g.,electrolytes,chemistries)areonlyweaklyalignedwiththisconstruct.In
contrast, when the prediction target is unhealthy alcohol use, laboratory
values such as blood alcohol concentration are directly relevant, which
explains why adding these values results in an improvement. MoMA’s
performancereﬂectstask-speciﬁcalignment:theframeworkbeneﬁtswhena
modality is informative for the clinical outcome, and it down-weights sig-nals that are less directly relevant.
The chosen tasks (trauma-severity stratiﬁcation and unhealthy
alcohol-use screening) are in current use or active evaluation for triage and
quality improvement, so demonstrating gains here is clinically meaningful.
These tasks are text-heavy and beneﬁt from complementary modalities
(tabular EHR and chest radiographs), which matches MoMA’s design:
modality specialists produce concise, task-aligned summaries that the
aggregator fuses with the clinical note. Unlike current machine learning
solutions, MoMA is architectural, not model-speciﬁc: specialists and the
aggregator are drop-in components, so the system can adopt newer models
as they emerge while keeping the same interfaces and workﬂow. This makes
MoMA particularly favorable for these clinically relevant tasks and adap-table as new models emerge.
Because our evaluation used private datasets, external researchers
cannot directly access the original data. To address this and enhance
reproducibility, we also demonstrated MoMA using publicly available
datasets (MIMIC-IV69and MIMIC-CXR-JPG70), including admission notes
and chest radiograph images, to predict in-hospital mortality in patients
admitted to the Trauma Surgical Intensive Care Unit (TSICU). Instructions
for reproducing MoMA’s performance are available via the link provided in
the “Code Availability” section.
Another key advantage of MoMA is that it doesn’t require any training
process for the non-text modality translation. By requiring ﬁne-tuning only
on the predictor agent, MoMA reduces the computational burden and data
requirements typically associated with training large-scale multimodal
models. This not only accelerates the training process but also makes
MoMA more accessible for applications with limited resources, further
demonstrating its versatility.
Hallucination71 is a known limitation of LLMs. While directly
addressing this issue is beyond the primary scope of our study and remains
an open challenge in the ﬁeld, we have taken steps to mitigate its potential
impact within our classiﬁcation pipeline. MoMA does not rely on the
generated summaries for human interpretation. Instead, these summaries
serve as intermediate representations used for downstream prediction. The
ﬁnal classiﬁcations are produced by feedforward layers applied to the state
embeddings of the predictor agent, and the predictor agent is ﬁne-tuned
using groundtruth clinical labels. This training process encourages align-ment between model predictions and true clinical outcomes, thereby
reducing the negative impact from hallucinations that may arise in the
generated summaries.
In MoMA, modality-speciﬁc text-conversion specialists and the
aggregator LLM are swappable and upgradeable without end-to-end
retraining across all modalities. This plug-and-play design enables the
system to inherit community progress in multimodal LLMs while preser-vingstable interfacesand evaluation workﬂows.Given the rapid advancesof
multimodalLLMs,ouremphasisisonevaluatingtheframeworkratherthan
chasing month-to-month state-of-the-art metrics. We used LLaVA-Med as
the vision-language LLM comparator because it is contemporaneous with
specialists usedinthereported MoMAworkﬂow,thusprovidinga fair point
of comparison. As stronger specialists emerge, they can be dropped into
MoMA with no architectural changes.
While MoMA shows promise for low resource with high accuracy
predictions, several limitations need further exploration. First, the interac-tions between LLM agents in MoMA remain relatively simple, and
enhancing communication and coordination of agents72 could further
improve the model’s capabilities. Second, although MoMA offers ﬂexibility
in selecting pretrained LLMs in a plug-and-play manner, users should be
aware that limitations such as introducing hallucination71 and omitting
necessary signals73 are inherent to LLMs and may still impact classiﬁcation
performance,thoughMoMAisﬁne-tuned usinggroundtruthclinicallabels.
Also, though MoMA reduces training cost by avoiding end-to-end multi-modal retraining and pairedcross-modal alignment, it may require running
multiple agents at inference and thus increases computational cost. Finally,
while this study focuses on clinical classiﬁcation tasks, MoMA can be
potentiallyextendedtobroaderapplications,suchasmedicalvisualquestion
answering (Medical VQA)74; however, further validation is needed to sup-port such extensions.
In summary, MoMA represents an advancement in leveraging the
strengthofLLMs withmultimodalmedicaldata forclinicalpredictiontasks.
It demonstrates superior performance compared to existing methods in two
real-world applications, meanwhile offering interpretability and ﬂexibility
to diverse input formats, making it a highly promising tool for improving
clinical decision making.
Methods
Inthissection,wepresentourproposedMoMAarchitecture.Webeginwith
outliningthefoundationaldesigninsightsbehindMoMA.Thenwedescribe
the roles of each agent and their collaborative processes in generating the
ﬁnal output in detail. In addition, we introduce the Cross-attention and
Mixture-of-Experts based fusion methods which serve as comparison
baselines. We adhere to the Transparent Reporting of a Multivariable
Prediction Model for Individual Prognosis or Diagnosis - Large Language
Models (TRIPOD-LLM) guidelines75 and completed the accompanying
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
8

---

<!-- Page 9 -->

checklist, meeting all reporting requirements, as detailed in Supplementary
Note 4.
Mixture-of-multimodal-agents architecture
The design of the MoMA architecture draws upon two frameworks:
Mixture-of-Experts(MoE)andMixture-of-Agents(MoA).TheMixture-of-Experts (MoE) framework76 is a well-established approach for enhancing
model performance by selectively activating specialized “experts". The basic
mechanism behind MoE involves a gating network that learns to route each
input to the most relevant experts, thus enabling the model to adaptively
leverage specialist knowledge without overloading each expert with irrele-vant information. The MoE approach has demonstrated excellent perfor-mance across a range of tasks within natural language processing77 and
computer vision domains.
Building
on
this
foundation,
the
Mixture-of-Agents
(MoA)
architecture38 extends the MoE concept by replacing traditional experts and
the gating network with LLM agents, thereby leveraging the distinct
expertise of different pretrained LLMs. It also harnesses the collaborative-ness of LLMs, wherein an LLM agent typically achieves better performance
when it incorporates the output of another LLM agent as additional input,
compared to relying solely on the original input text. The MoA framework
achieves
state-of-the-art
performance
in
text
understanding
and
summarization tasks.
Inthisstudy,weextend theMoAframeworktoaccommodatemultiple
modalities in EHR data, proposing the MoMA architecture. Unlike the
original MoA which employs multiple LLM agents to analyze a single text
input, MoMA assigns a dedicated specialist agent to convert each non-text
modalityintoatextsummary.Thesesummariesfromvariousmodalitiesare
then processed through a stack of LLMs to leverage their collaborative
capabilities. This architecture can support a growing number of modalities
through the integration of multimodal LLMs in a plug-and-play manner.
Building upon this foundational insight, we now describe the speciﬁc details
of the MoMA architecture.
Figure1illustratesthearchitectureofMoMA.Asoneofthecoredesign
principles of MoMA is to align various modalities to the text space, the
original clinical text remains unprocessed until it reaches the aggregator
agent. Specialist agents convert each non-text modality (e.g., images,
structured lab results) into concise textual summaries. For example, mul-timodal LLMs such as LLaVA-Med23 and CXR-LLAVA34 can generate text
summaries from medical images, while structured EHR data can be sum-marized using general-purpose LLMs78 like Llama-379. The resulting text
summaries from non-text modalities are concatenated with the original
clinical notes, and this concatenated text is then provided as input to the
aggregator agent. Formally, for sample i, the input to the aggregator agent is
mi ¼ ti 
j ¼ 1M
M
Sjðki;jÞ


wheretiistheoriginalclinicaltextofsamplei,⊕denotestextconcatenation,
Mdenotesnumberofnon-textmodalities,LM
j¼1 representstheoperationof
text concatenation across the summaries generated from the M non-text
modalities, Sj is the specialist agent handlingthejth non-text modality, ki,j is
the input data for the jth non-text modality of sample i.
Theaggregatoragentreceivesmiasinputandispromptedtogeneratea
comprehensive and concise summary that integrates information from all
available modalities. This summary is then passed to the predictor agent,
which uses it to make predictions. Formally, these steps are represented as
follows:
byi ¼ PðAðmiÞÞ
whereA istheaggregatoragent,P isthepredictoragent,andbyi istheoutput
predictionofsamplei.Inourstudy,weutilizeLlama-3asthespecialistagent
for tabular data as it is among strongest open LLMs in a tabular EHR
benchmark study80, while CXR-LLAVA serves as the specialist agent for
chest radiographs. Additionally, Llama-3 is used as both the aggregator and
predictor agent. Users have freedom to replace these agents with more
advanced models. To generate the ﬁnal prediction, we extract the hidden
state corresponding to the last token output by the aggregator agent (ﬁne-tuned Llama-3) and pass it through a feedforward layer to produce the
ﬁnal logit.
Prompt engineering for MoMA
We provide general guidelines for creating prompts tailored to the MoMA
framework. Users can input the elements listed below into an LLM to
automatically generate these prompts. Speciﬁcally, prompts should guide
the text specialist agent to extract task-speciﬁc clinical information, instruct
the non-text specialist agent to identify data that is both relevant to and
complementary to clinical text, and direct the aggregator agent to synthesize
and summarize outputs from all specialist agents. Example prompts for
chest trauma severity stratiﬁcation and unhealthy alcohol use screening are
provided in Supplementary Note 3.
Outlined below are the prompting guidelines for the text specia-list agent.
1. Identify Relevant Points
•
Readtheentirenotecarefully.Highlightanydirectmentionsrelated
to your primary focus.
•
Example: “As an experienced trauma physician...summarizing chest
trauma injuries.”
2. Apply Speciﬁed Criteria
•
Compare the details you’ve noted to any stated thresholds (e.g., a
certain number of drinks per day, speciﬁc radiology report
ﬁndings).
•
Example: “Excessive Consumption: four or more drinks in a single
day if female, ﬁve or more if male...”
3. Incorporate Additional Patient Attributes
•
Look for coexisting conditions or factors that might explain or
overlap with your primary ﬁndings (e.g., other diagnoses, lifestyle
issues).
•
Example: “Scan the note for conditions...like hepatitis, renal
dysfunction...”
4. Maintain Clarity and Flow
•
Present the ﬁndings in one coherent summary. Start with deﬁnitive
evidence,then mention borderline oruncertainitems,and end with
confounders.
•
Example:“Summarizeyourﬁndingsbyclearlyseparatingevidenceof
[X] from evidence of other conditions...”
5. Professional Language and Conﬁdentiality
•
Use objective, clinical terminology
•
Omit Protected Health Information (PHI) and avoid speculation.
•
Example:“Do not include any Protected Health Information (PHI)...
Do not guess or infer based on information that does not directly
prove it.”
6. Final Structured Review
•
Conclude with a succinct overview of conﬁrmed evidence, partial/
absent ﬁndings, and relevant confounders.
•
Example:"If no direct evidence meeting these criteria is found,
explicitly state that no direct evidence is found.”
The following outlines the prompting guidelines for the non-text
specialist agent.
1. Identify Relevant Indicators
•
Scanfordirectmeasuresrelevanttotheoutcome(e.g.,bloodalcohol
levels).
•
Look for key values linked to the condition or focus of your review.
•
Example: “Identify any initial measurements commonly linked to
alcohol consumption...”
2. Evaluate Indirect Evidence
•
Checksecondaryor indirectmeasuresrelevant to the outcome (e.g.,
abnormal enzyme levels).
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
9

---

<!-- Page 10 -->

•
Note whether these indirectly suggest the issue at hand.
•
Example: “Consider labs with indirect evidence... elevated liver
enzymes...”
3. Summarize Concisely
•
Create a short, clear overview highlighting the most pertinent
ﬁndings.
•
Maintain
professionalism
and
exclude
any
unnecessary
speculation.
The guidelines for prompting the aggregator specialist agent are pro-vided below.
1. Gather Key Points from Agent-Generated Summaries
•
Collect all relevant ﬁndings from each summary, such as clinical
observations, lab ﬁndings, or imaging results.
•
Example: “Review the agent-generated summaries to identify any
details related to alcohol use, including behavior patterns...”
2. Handle Contradicted Information
•
If the reports are contradictory, do not let automatically generated
information overwrite established conﬁrmed evidence.
•
Example: “Ensure that the LLM-generated radiology reports do not
override clinical notes in cases where they contradict each other...”
3. Exclude Confounding Information
•
Exclude any details if they have an alternative cause not relevant to
the goal.
•
Example: “For any mentioned lab abnormalities, review the clinical
summaries to determine if they may have causes unrelated to alco-hol use.”
4. Create a Uniﬁed Summary
•
Generate a comprehensive summary by integrating agent-generated
reports
from
multimodal
data
for
speciﬁc
prediction tasks.
•
Example: “Write a comprehensive summary of the patient’s alcohol
use,integratingrelevantdetailsfromboththeclinicalsummariesand
lab results.”
LLaVA-Med
We adopt the LLaVA-Med v1.5 (Mistral-7B) checkpoint trained in April
2024 as a medical vision-language large model benchmark23. This model
extends the general-purpose LLaVA framework to the medical domain by
adapting it for radiograph interpretation and multimodal instruction
following.
LLaVA-Med integrates a CLIP image encoder11 with a Mistral-7B
language model81 via a learned projection layer that aligns visual
embeddings to the language model’s input space. This model extends
the general-purpose LLaVA framework82 to the medical domain by
adapting it for radiograph interpretation and multimodal instruction
following.
Following the classiﬁcation setup used in the original LLaVA-Med paper, we treat the prediction task as a generative process. Spe-ciﬁcally, we prompt the model with a clinical query and ask it to
choose from a predeﬁned list of candidate class labels (e.g., negative,
moderate, severe). The ﬁnal prediction is determined by string
matching of the model’s response.
To address the known performance degradation with long or noisy
textual input for medical vision-language large models83,84, we followed the
strategy of Thawkar et al.85, using a separate large language model to ﬁrst
summarize the full clinical notesinto concise descriptions of trauma-related
information. The resulting summary is then paired with the chest X-ray
image and provided to LLaVA-Med for ﬁne-tuning.
We ﬁne-tuned LLaVA-Med on the development set to enhance
predictive performance. During training, we supervised the model
using paired inputs (chest radiographs + summarized clinical notes)
and corresponding class labels as instruction-response pairs. The
prompts used for this benchmark have been presented in Supple-mentary Note 3.
Cross-attention based fusion
Cross-attention provides a robust framework for fusing encoded repre-sentations from two modalities by allowing one modality to selectively
attend to relevant features in the other. Let Ua and Ub denote the encoded
representationsof two modalities,whereUa providesthe primarysignals for
classiﬁcation, and Ub serves as the complementary modality. The cross-attention mechanism computes a reﬁned representation of Ua by attending
to Ub as follows.
It ﬁrst conducts linear transformations that project Ua and Ub into
query (Q), key (K), and value (V) spaces:
Q
¼
UaWQ;
K
¼
UbWK;
V
¼
UbWV
where WQ, WK, WV are learnable weight matrices.
Then scaled dot-product attention computes the alignment scores
between Q and K:
A ¼ softmax
QK>
ﬃﬃﬃ
d
p


;
where A is the attention weight matrix, normalized row-wise to ensure row-wise weights sum to 1.
The values V are aggregated based on the attention weights to produce
the fused representation Fa:
Fa ¼ AV;
where Fa is the updated representation of Ua, enriched with relevant
information from Ub. The reﬁned representation Fa is combined with the
original Ua via residual connection toform the ﬁnal fused representation for
downstream tasks.
F ¼ Fa þ Ua:
Sparse Mixture-of-Experts (MoE) based fusion
The Sparse Mixture-of-Experts (MoE) model is an efﬁcient approach for
fusing encoded representations from M different EHR modalities, denoted
by {U1, U2, …, UM}, including both text and non-text modalities. The
process is outlined as follows:
The MoE framework includes a set of K expert networks {E1, E2, …,
EK}. Each expert specializes in processing subsets of the input space,
enablingthemodeltohandlediversepatternsacrossmodalities.Eachexpert
processes one or more encoded representations Um based on the routing
mechanism. A gating network determines how to route the input repre-sentations Um to the experts. The gating network generates scores Gm,k for
each combination of modality m and expert k:
Gm;k ¼ softmax ðϕðUmÞÞ;
where ϕ is a neural network applied to Um.
Then the outputs from the active experts are aggregated to form the
ﬁnal fused representation F.
F ¼
X
k2 active
Gm;k  EkðUmÞ:
The fused representation F is passed to a ﬁnal prediction layer to
perform the downstream classiﬁcation task.
Published SOTA
Following the design proposed by Gao et al.5, we ﬁne-tuned ClinicalBERT
using clinical text inputs,speciﬁcallyEDnotes and radiologyreports.Due to
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
10

---

<!-- Page 11 -->

ClinicalBERT’s input length limit, notes that are more likely to provide
comprehensive information were prioritized: ED notes were sorted from
longest to shortest, and radiology reports from earliest to latest. The ﬁrst 300
tokens were allocated to ED notes, with the remaining tokens assigned to
radiology reports. If one note type used fewer tokens than its allocation, the
unused tokens were reallocated to the other. Notes exceeding the overall
tokenlimitweretruncated.ThisClinicalBERTbaselinewasﬁnetunedonthe
developmentsetofthisworkandvalidatedonthetestsetindependently.We
used this baseline for the chest trauma severity and the multitask chest and
spine trauma severity stratiﬁcation tasks.
In the work by Afshar et al.50, clinical concepts, such as diseases,
symptoms, anatomical sites, medications, and procedures, were extracted
fromallavailable noteswithineachpatientencounterusingtheNLPengine,
clinical Text And Knowledge Extraction System (cTAKES)86. These
extracted concepts were then embedded and processed by a one-dimensional convolutional neural network (1D-CNN) for multi-task pre-dictions of alcohol, opioid, and non-opioid misuse. We utilized the trained
modelfrom ref. 50and reported the performance of itsunhealthyalcoholuse
prediction head on our test set without any additional ﬁne-tuning. In
addition, we retrained the modelon the same cohort used by MoMA for the
unhealthy alcohol use screening task.
Computational resources and runtime
All experiments were conducted using two A100 GPUs with 80 GB of
memory. For the chest trauma severity stratiﬁcation task and the
multitask chest and spine trauma severity stratiﬁcation task, gen-erating summaries with specialist agents takes approximately 72 h,
while the remaining processes are completed in under 4 h. For the
unhealthy alcohol use screening task, specialist summary generation
took around 48 hours, with the remaining processes completed in
under 3 hours.
Ethics statement
This study was approved by the University of Wisconsin-Madison Minimal
Risk Research Institutional Review Board (IRB) under the following pro-tocols. For the chest trauma severity stratiﬁcation and multitask chest and
spinetraumaseveritystratiﬁcationtasks,ethicalapprovalwasgrantedunder
IRB protocol #2019-1258 with a waiver of informed consent. For the
unhealthy alcohol use screening task, ethical approval was granted under
IRB protocol #2021-0509. Informed consent was obtained from all
participants.
Data availability
Due tolegal and regulatory constraints, the data utilized in this study are not
publiclyaccessible. Ourdata was obtained fromthe UW Health systemafter
receiving approval from the IRB. Our data use agreements do not permit
sharing clinical data. Researchers with an interest in accessing the data can
reach out to the corresponding authors or Madeline Oguss at mko-guss@medicine.wisc.edu. A demonstration of MoMA, using the publicly
available MIMIC-IV and MIMIC-CXR datasets, is provided to ensure the
reproducibility of our methods.
Code availability
The code for this project, including the chest trauma severity stratiﬁcation
andunhealthyalcoholusescreeningtasksaswellasthedemonstrationusing
the MIMIC-IV and MIMIC-CXR datasets, is available at https://git.doit.
wisc.edu/smph-public/dom/uw-icu-data-science-lab-public/moma.
Received: 5 May 2025; Accepted: 25 November 2025;
References
1.
Cai, Q., Wang, H., Li, Z. & Liu, X. A survey on multimodal data-driven
smarthealthcaresystems: approaches andapplications.IEEE Access
7, 133583–133599 (2019).
2.
Rohaut, B. et al. Multimodal assessment improves neuroprognosis
performance in clinically unresponsive critical-care patients with brain
injury. Nat. Med 30.8, 2349–2355 (2024).
3.
Soenksen, L. R. et al. Integrated multimodal artiﬁcial intelligence
framework for healthcare applications. NPJ Digit. Med 5, 149 (2022).
4.
Winston, C. et al. Multimodal clinical prediction with uniﬁed prompts
andpretrainedlarge-language models.In2024IEEE12th International
Conference on Healthcare Informatics (ICHI), 679–683 (IEEE, 2024).
5.
Gao, J. et al. Automated stratiﬁcation of trauma injury severity across
multiple body regions using multi-modal, multi-class machine
learning models. J. Am. Med. Inform. Assoc. 31, 1291–1302 (2024).
6.
Kline, A. et al. Multimodal machine learning in precision health: a
scoping review. NPJ Digit. Med 5, 171 (2022).
7.
Acosta, J. N., Falcone, G. J., Rajpurkar, P. & Topol, E. J. Multimodal
biomedical AI. Nat. Med. 28, 1773–1784 (2022).
8.
Huang, S.-C., Pareek, A., Seyyedi, S., Banerjee, I. & Lungren, M. P.
Fusion of medical imaging and electronic health records using deep
learning: a systematic review and implementation guidelines. NPJ
Digit. Med. 3, 136 (2020).
9.
Li, J., Li, D., Xiong, C. & Hoi, S. Blip: Bootstrapping language-image
pre-training for uniﬁed vision-language understanding and
generation. In International conference on machine learning,
12888–12900 (PMLR, 2022).
10. Han X. et al. Fusemoe: Mixture-of-experts transformers for
ﬂeximodal fusion. In Advances in Neural Information Processing
Systems 37 67850–67900 (2024).
11. Radford, A. et al. Learning transferable visual models from natural
language supervision. In International Conference on Machine
Learning, 8748–8763 (2021).
12. Bannur, S. et al. Learning to exploit temporal structure for biomedical
vision-language processing. In Proceedings of the IEEE/CVF Conference
on Computer Vision and Pattern Recognition, 15016–15027 (2023).
13. Cohen Kalafut, N., Huang, X. & Wang, D. Joint variational
autoencoders for multimodal imputation and embedding. Nat. Mach.
Intell. 5, 631–642 (2023).
14. Guarrasi, V. et al. A systematic review of intermediate fusion in
multimodal deep learning for biomedical applications. Image and
Vision Computing 105509 (2025).
15. Stahlschmidt, S. R., Ulfenborg, B. & Synnergren, J. Multimodal deep
learning for biomedical data fusion: a review. Brief. Bioinforma. 23,
bbab569 (2022).
16. Hayat, N., Geras, K. J. & Shamout, F. E. Medfuse: multi-modal fusion
with clinical time-series data and chest x-ray images. In Machine
Learning for Healthcare Conference, 479–503 (PMLR, 2022).
17. Li, J., Li, D., Savarese, S. & Hoi, S. Blip-2: Bootstrapping language-image pre-training with frozen image encoders and large language
models. In International conference on machine learning,
19730–19742 (PMLR, 2023).
18. Alayrac, J.-B. et al. Flamingo: a visual language model for few-shot
learning. In Advances in Neural Information Processing Systems. 35,
23716–23736 (2022).
19. Peng, Z. et al. Kosmos-2: Grounding multimodal large language models
to the world. In International Conference on Learning Representations
(2024).
20. Driess, D. et al. Palm-e: an embodied multimodal language model. In
International Conference on Machine Learning (2023).
21. Girdhar, R. et al. Imagebind: One embedding space to bind them all. In
Proceedings of the IEEE/CVF Conference on Computer Vision and
Pattern Recognition 15180–15190 (2023).
22. Han, J. et al. Onellm: One framework to align all modalities with
language. In Proceedings of the IEEE/CVF Conference on Computer
Vision and Pattern Recognition 26584–26595 (2024).
23. Li, C. et al. Llava-med: Training a large language-and-vision assistant
for biomedicine in one day. In Advances in Neural Information
Processing Systems. 36 (2023), pp. 28541–28564.
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
11

---

<!-- Page 12 -->

24. Nath, V. et al. Vila-m3: enhancing vision-language models with
medical expert knowledge. In Proceedings of the Computer Vision
and Pattern Recognition Conference, 14788–14798 (2025).
25. He, S. et al. Gsco: Towards generalizable ai in medicine via generalist-specialist collaboration. arXiv preprint arXiv:2404.15127 (2024).
26. Boehm, K. M., Khosravi, P., Vanguri, R., Gao, J. & Shah, S. P.
Harnessing multimodal data integration to advance precision
oncology. Nat. Rev. Cancer 22, 114–126 (2022).
27. Chang, J. S. et al. Continuous multimodal data supply chain and
expandable clinical decision support for oncology. NPJ Digit Med 8,
128 (2025).
28. Zhao, W. X. et al. A survey of large language models. arXiv preprint
arXiv:2303.18223 (2023).
29. Wei,J. et al. Emergentabilities of large languagemodels. Trans.Mach.
Learn. Res 2022, 1–30 (2022).
30. Thirunavukarasu, A. J. et al. Large language models in medicine. Nat.
Med. 29, 1930–1940 (2023).
31. Wang, H., Gao, C., Dantona, C., Hull, B. & Sun, J. Drg-llama: tuning
llama model to predict diagnosis-related group for hospitalized
patients. NPJ Digit. Med 7, 16 (2024).
32. Liu, F. et al. A medical multimodal large language model for future
pandemics. NPJ Digit. Med. 6, 226 (2023).
33. Gu, B., Desai, R. J., Lin, K. J. & Yang, J. Probabilistic medical
predictions of large language models. NPJ Digit. Med 7.1, 367 (2024).
34. Lee, S., Youn, J., Kim, M. & Yoon, S. H. Cxr-llava: Multimodal large
language model for interpreting chest x-ray images. European
Radiology, pp. 1–13 (2025).
35. Zhu, Y. et al. Prompting large language models for zero-shot clinical
prediction with structured longitudinal electronic health record data.
arXiv preprint arXiv:2402.01713 (2024).
36. Gao, Y. et al. When raw data prevails: are large language model
embeddings effective in numerical data representation for medical
machine learning applications? In Findings of the Association for
Computational Linguistics: EMNLP, 5414–5428 (2024).
37. Lupyan, G. The centrality of language in human cognition. Lang.
Learn. 66, 516–553 (2016).
38. Wang, J., Wang, J., Athiwaratkun, B., Zhang, C. & Zou, J. Mixture-of-agents enhances large language model capabilities. In International
Conference on Learning Representations (2025).
39. Li, H. et al. Ethics of large language models in medicine and medical
research. Lancet Digit. Health 5, e333–e335 (2023).
40. Haltaufderheide, J. & Ranisch, R. The ethics of chatGPT in medicine
and healthcare: a systematic review on large language models
(LLMS). NPJ Digit Med 7, 183 (2024).
41. Herrera-Escobar, J. P. & Schneider, J. C. From survival to
survivorship-framing traumatic injury as a chronic condition. N. Engl.
J. Med. 387, 581 (2022).
42. Lefering, R. et al. Epidemiology of in-hospital trauma deaths. Eur. J.
trauma Emerg. Surg. 38, 3–9 (2012).
43. Granström, A., Strömmer, L., Schandl, A. & Östlund, A. A criteria-directed protocol for in-hospital triage of trauma patients. Eur. J.
Emerg. Med. 25, 25–31 (2018).
44. Shaﬁ, S. et al. The trauma quality improvement program of the
American College of Surgeons Committee on Trauma. J. Am. Coll.
Surg. 209, 521–530e1 (2009).
45. Palmer, C. S., Gabbe, B. J. & Cameron, P. A. Deﬁning major trauma
using the 2008 abbreviated injury scale. Injury 47, 109–115 (2016).
46. Jinyi, W., Zhang, Y., Wang, K. & Peng, P. Global, regional, and national
mortality of tuberculosis attributable to alcohol and tobacco from
1990 to 2019: A modelling study based on the global burden of
disease study 2019. J. Global Health14 (2024). p. 04023.
47. Coulton, S. Alcohol misuse. BMJ Clin. Evid., p. 1017 (2011).
48. McNeely, J. et al. Performance of the tobacco, alcohol, prescription
medication, and other substance use (taps) tool for substance use
screening in primary care patients. Ann. Intern. Med. 165, 690–699
(2016).
49. Alsentzer, E. et al. Publicly available clinical bert embeddings. In
Proceedings of the 2nd clinical natural language processing
workshop, pp. 72–78 (2019).
50. Afshar, M. et al. Development and multimodal validation of a
substance misuse algorithm for referral to treatment using artiﬁcial
intelligence (smart-ai): a retrospective deep learning study. Lancet
Digit. Health 4, e426–e435 (2022).
51. Guo, D. & Terzopoulos, D. Prompting medical large vision-language
models to diagnose pathologies by visual question answering. In
Machine Learning for Biomedical Imaging (MELBA) 3, 59–71 (2025).
52. Zhu, K. et al. Guiding medical vision-language models with explicit
visual prompts: Framework design and comprehensive exploration of
prompt variations. In Proc. 2025 Conf. of the North American Chapter
of the Association for Computational Linguistics: Human Language
Technologies (NAACL-HLT 2025), 11726–11739 (2025).
53. Yang, X. et al. Medical large vision language models with multi-image
visual ability. In International Conference on Medical Image
Computing and Computer-Assisted Intervention. 402–412 (2025).
54. Jian, L. et al. Rethinking cross-attention for infrared and visible image
fusion. arXiv preprint arXiv:2401.11675 (2024).
55. Zheng, W. et al. Multimodal clinical trial outcome prediction with large
language models. In Findings of the Association for Computational
Linguistics: EMNLP 2025, 7503–7517 (2025).
56. Gao, Y., Mahajan, D., Uzuner, Ö. & Yetisgen, M. Clinical natural
language processing for secondary uses. 150:104596 (2024).
57. Ouyang, W. et al. Analysis of the Human Protein Atlas image
classiﬁcation competition. Nat. Methods 16, 1254–1261 (2019).
58. Bergquist, T. et al. Evaluation of crowdsourced mortality prediction
models as a framework for assessing artiﬁcial intelligence in medicine.
J. Am. Med. Inform. Assoc. 31, 35–44 (2023).
59. Bergquist, T. et al. A framework for future national pediatric pandemic
respiratory disease severity triage: the HHS pediatric COVID-19 data
challenge. J. Clin. Transl. Sci. 7, e175 (2023).
60. Team, Q. Qwen2 technical report. arXiv preprint arXiv:2407.10671 (2024).
61. Team, Q. Qwen2.5: A party of foundation models. https://qwenlm.
github.io/blog/qwen2.5/ (2024).
62. Jiang, B. et al. Multi-modal and multi-agent systems meet rationality:
A survey. In ICML 2024 Workshop on LLMs and Cognition (2024).
63. Du, Y., Li, S., Torralba, A., Tenenbaum, J. B. & Mordatch, I. Improving
factuality and reasoning in language models through multiagent
debate. In International Conference on Machine Learning (2023).
64. Tang, X. et al. Medagents: Large language models as collaborators for
zero-shot medical reasoning. In Findings of the Association for
Computational Linguistics: ACL 2024, pp. 599–621 (2024).
65. Li, J., Zhang, Q., Yu, Y., Fu, Q. & Ye, D. More agents is all you need.
Trans. Mach. Learn. Res. (2024).
66. Li, C.-Y. et al. Towards a holistic framework for multimodal LLM in 3D
brain ct radiology report generation. Nat. Commun. 16, 2258 (2025).
67. Tran, M. et al. Generating dermatopathology reports from gigapixel
whole slide images with histogpt. Nat. Commun. 16, 4886 (2025).
68. Lu, Y.-C. et al. scchat: A large language model-powered co-pilot for
contextualized single-cell RNA sequencing analysis. bioRxiv
2024.10.01.616063 (2024).
69. Johnson, A. E. et al. Mimic-iv, a freely accessible electronic health
record dataset. Sci. Data 10, 1 (2023).
70. Johnson, A. E. et al. Mimic-cxr-jpg, a large publicly available database
of labeled chest radiographs. arXiv preprint arXiv:1901.07042 (2019).
71. Huang, L. et al. A survey on hallucination in large language models:
Principles, taxonomy, challenges, and open questions. ACM Trans.
Inf. Syst. 43, 1–55 (2025).
72. Fourney, A. et al. Magentic-one: A generalist multi-agent system for
solving complex tasks. arXiv preprint arXiv:2411.04468 (2024).
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
12

---

<!-- Page 13 -->

73. Caffagni, D. et al. The revolution of multimodal large language models:
a survey. In Findings of the Association for Computational Linguistics:
ACL 2024, pp. 13590–13618 (2024).
74. Ben Abacha, A., Hasan, S. A., Datla, V. V., Demner-Fushman, D. &
Müller, H. Vqa-med: Overview of the medical visual question
answering task at imageclef 2019. In Proceedings of CLEF
(Conference and Labs of the Evaluation Forum) 2019 Working Notes
(9-12 September 2019, 2019).
75. Gallifant, J. et al. The tripod-llm reporting guideline for studies using
large language models. Nat. Med. 31.1, pp. 60–69 (2025).
76. Shazeer, N. et al. Outrageously large neural networks: The sparsely-gated mixture-of-experts layer. In International Conference on
Learning Representations (2017)
77. Muennighoff, N., Tazi, N., Magne, L. & Reimers, N. Mteb: Massive text
embedding benchmark. In Proceedings of the 17th Conference of the
European Chapter of the Association for Computational Linguistics.
2023.
78. Shi, W. et al. Ehragent: Code empowers large language models for
few-shot complex tabular reasoning on electronic health records. In
ICLR 2024 Workshop on Large Language Model (LLM) Agents (2024).
79. Dubey, A. et al. The llama 3 herd of models. arXiv preprint
arXiv:2407.21783 (2024).
80. Chen, C. et al. Clinicalbench: Can llms beat traditional ml models in
clinical prediction? arXiv preprint arXiv:2411.06469 (2024).
81. Jiang, A. Q. et al. Mistral 7b. https://arxiv.org/abs/2310.06825.
2310.06825 (2023).
82. Liu, H., Li, C., Wu, Q. & Lee, Y. J. Visual instruction tuning. In Advances
in Neural Information Processing Systems 36, 34892–34916 (2023).
83. Xia, P. et al. Mmed-rag: Versatile multimodal rag system for medical
vision language models. In International Conference on Learning
Representations (2025).
84. Xia, P. et al. Rule: Reliable multimodal rag for factuality in medical vision
language models. In Proceedings of the 2024 Conference on Empirical
Methods in Natural Language Processing, 1081–1093 (2024).
85. Thawkar, O. et al. Xraygpt: Chest radiographs summarization using
medical vision-language models. In Proc. 23rd Workshop on
Biomedical Natural Language Processing (BioNLP 2024) 440–448
(2024).
86. Savova, G. K. et al. Mayo clinical text analysis and knowledge
extraction system (CTakes): architecture, component evaluation and
applications. J. Am. Med. Inform. Assoc. 17, 507–513 (2010).
Acknowledgements
This work was supported in part by the National Institute of Health/National
Institute on Drug Abuse R01DA051464 (M.A., M.O.), National Library of
Medicine R01LM012973 (M.A.) and the National Science Foundation DMS-2054346 (J.G., G.C.).
Author contributions
G.C. and M.A. conceived the study; J.G. developed the methods with input
from G.C. and M.A.; J.G. conducted the simulations and application with
helpfromJ.C.;A.R.,R.B., A.S.,A.M.assistedresultinterpretation;G.C., M.A.
and M.C. supervised the study; G.C. and M.A. provided funding, J.G., G.C.
and M.A. wrote the draft. All authors reviewed and provided revision input on
the manuscript.
Competing interests
The authors declare no competing interests.
Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41746-025-02219-4.
Correspondence and requests for materials should be addressed to
Guanhua Chen or Majid Afshar.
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
© The Author(s) 2025
https://doi.org/10.1038/s41746-025-02219-4
Article
npj Digital Medicine | (2026) 9:46 
13

---
