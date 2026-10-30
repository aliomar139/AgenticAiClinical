---
title: "Personalised health plan development using agentic AI in Singapore's national preventive care programme: a pilot study"
first_author: "Goh"
year: 2026
doi: "10.1038/s41746-026-02514-8"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0107_Goh_2026_personalised_health_plan_development_using_agentic_ai_in_singapore_s_national_preventive_care_programme_a_pilot_study.pdf"
total_pages: 12
---

# Personalised health plan development using agentic AI in Singapore's national preventive care programme: a pilot study

**Authors/First Author:** Goh  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1038/s41746-026-02514-8  
**Source PDF:** [R0107_Goh_2026_personalised_health_plan_development_using_agentic_ai_in_singapore_s_national_preventive_care_programme_a_pilot_study.pdf](../pdf/R0107_Goh_2026_personalised_health_plan_development_using_agentic_ai_in_singapore_s_national_preventive_care_programme_a_pilot_study.pdf)

---

<!-- Page 1 -->

npj | digital medicine
Article
Published in partnership with Seoul National University Bundang Hospital
https://doi.org/10.1038/s41746-026-02514-8
Personalised health plan development
using agentic AI in Singapore’s national
preventive care programme: a pilot study
Check for updates
Han Leong Goh1,5
, Vicente Sancenon1,5, Benjamin M. X. Chu1, Gerald C. H. Koh2, Leroy Koh3, Delia Teo4,
Maybelline S. L. Ooi4, Corryne N. Thng1, Chia-Zhi Tan1, David W. L. Chua1 & Andy W. A. Ta1
The workforce shortages caused by aging populations demand a transition from reactive to
preventive healthcare strategies. Generative Artiﬁcial Intelligence offers a promising solution
through the use of agents that can generate personalised guidance. We implement a digital
assistant powered by a multi-agent framework that generates and reﬁnes personalised health plans
based on user interactions. A pilot study with a cohort of 20 residents and 7 clinicians revealed
positive user acceptance. Both groups rated four success metrics signiﬁcantly above neutral
satisfaction levels (p values: <0.05). The majority of residents valued the personalisation (p value:
0.003), appreciated the level of granularity (p value: 0.0003), and did not express major concerns
about the recommended plans (p value: 0.941). More than 50% of the collected feedback reﬂected
a positive sentiment on the personalised diet (p value: 0.110), personalised exercise (p value:
0.003), and general features (p value: 6e–06). This pilot study highlights the potential of AI-driven
digital assistants in supporting preventive healthcare programmes.
Singapore (SG), like many parts of the world, is experiencing a signiﬁcant
demographic transition marked by an aging population (a population is
considered“aging”whenmorethan10%ofitsmembersareaged65yearsor
older), with projections from the United Nations indicating that the per-centageofindividualsaged65andoverwillrisefrom9.7%of8billionpeople
todayto16.4%of 9.7billionby20501.Thisdemographicshiftposesacritical
challenge, as chronic diseases such as cancer, diabetes, and cardiovascular
illnesses increasingly become the leading causes of death and disability,
impacting both quality of life and economic stability. Countries with a
higher proportion of older adults face considerable healthcare burdens,
necessitating a transformative shift in healthcare delivery.
SG is not immune to these challenges. With life expectancy reaching
80.7 years for men and 85.2 years for women, the demand for healthcare
services is escalating, particularly in primary care, hospital services, and long-term care2. However, workforce shortages, particularly among nurses and
other essential healthcare professionals, have created signiﬁcant pressure on
the healthcare system3. These manpower constraints are exacerbated by the
increasing complexity of medical needs, overcrowded public healthcare
facilities, and limitations in primary and intermediate care services4. As the
population continues to age and the burden of chronic diseases rises,
addressing these workforce shortages and optimizing healthcare delivery
models are critical to ensure sustainable and effective care.
To address this looming crisis, healthcare systems must evolve from a
reactive model, which primarily intervenes after the onset of disease, to a
proactive, preventive approach. This transformation emphasises early
detection, disease prevention, and active patient engagement, strategies
essential for improving overall population health. In SG, the Healthier SG2,5
initiative represents a paradigm shift in healthcare delivery, moving away
from traditional reactive care toward proactive health management. This
initiative aims to cultivate a culture of health-seeking behaviours and life-style changes among residents.
Central to Healthier SG is the concept of establishing enduring rela-tionships between residents and family doctors, thereby fostering com-munity support for healthier lifestyles. The initiative seeks to prevent or
delay health deterioration and enhance residents’ quality of life while alle-viating the growing ﬁnancial strain on healthcare systems. Key components
of Healthier SG include mobilising family doctors to provide preventive
care, developing personalised health plans that incorporate lifestyle mod-iﬁcations, activating community partners to support healthier living, and
facilitating national enrolment for residents to commit to their health plans.
1Synapxe, 1 N Buona Vista Link, #05-01 Elementum, 139691 Singapore, Singapore. 2MOH Ofﬁce for Healthcare Transformation, 1 N Buona Vista Link, #09-02
Elementum, 139691 Singapore, Singapore. 3Health Promotion Board (HPB), 3 Second Hospital Ave, 168937 Singapore, Singapore. 4Ministry of Health (MOH),
College of Medicine Building, 16 College Road, 169854 Singapore, Singapore. 5These authors contributed equally: Han Leong Goh, Vicente Sancenon.
e-mail: hanleong.goh@synapxe.sg
npj Digital Medicine | (2026) 9:332 
1
1234567890():,;
1234567890():,;

---

<!-- Page 2 -->

The development of personalised health plans aligns with major stu-dies worldwide that demonstrate how lifestyle interventions, including
dietary changes and physical exercise, can mitigate the progression of
chronic diseases6–8. Additionally, there is evidence to suggest that perso-nalised case managers or “lifestyle coaches” can potentially improve the
success of preventive care programmes9. While the potential beneﬁts of
personalisedhealthplansarehighlyanticipated,practicalchallengesremain.
As the population continues to grow and age, and the burden of chronic
diseases increases, the demand and intensity of care is expected to raise
accordingly3,4. Practical constraints may limit the ability to provide perso-nalised case managers for all residents, or for family doctors to offer
extensively customised health plans for each resident. However, the advent
of Generative AI in healthcare10–12, particularly through the use of Large
Language Models (LLMs), presents a promising opportunity.
Large language models (LLMs) are rapidly being integrated into
healthcare systems to support a range of functions, from clinical decision
support and documentation to patient communication, biomedical
research, and lifestyle/wellness guidance13. LLMs have also shown promise
in reducing documentation burden by summarizing longitudinal electronic
health records and generating structured clinical notes13,14. Patient-facing
applications, including conversational agents for symptom triage, patient
education,
and
mental
health
support,
achieve
competitive
performance15–17. In research contexts, LLMs can expedite literature
synthesis and early stage drug discovery by analysing large corpora of bio-medical data13. Notably, emerging evidence indicates that LLM-based sys-tems
can
deliver
personalised
lifestyle
and
preventive
health
recommendations, including sleep, nutrition, and exercise guidance, at
levels comparable to human experts, highlighting their potential role in
scalable, patient-centred digital health systems18–21. While adoption remains
cautiousduetosafetyand accuracyconcerns,initialtrials,includingthosein
Singapore, suggest LLM-based systems can augment medication safety,
enhance documentation efﬁciency, and save costs when implemented with
clinical oversight22,23.
Notably, while conventional LLM applications follow linear work-ﬂows, which limit adaptability in complex tasks like personalised health
planning, agentic LLMs overcome these limitations through decision-driven processes, enhancing ﬂexibility, performance and efﬁciency by
incorporating tool usage24, task decomposition and planning25,26, multi-reasoning path exploration27,28, adaptive learning29,30, and memory man-agement. By leveraging agentic LLMs, we can signiﬁcantly enhance the
practicality of implementing personalised lifestyle interventions on a
national scale for preventive care.
This pilot study explores the feasibility, usability, acceptability, and
functionalityofutilisingagenticLLMstoprovideindividualisedhealthplans
and tailored recommendations based on user preferences, user proﬁle
(gender and health segment) and trusted localised data sources, integrating
seamlessly into the clinical workﬂow of the national healthcare programme,
Healthier SG, as envisioned in Fig. S1. We formulate the aim of this study
into three hypotheses:
• Residentsseekhighlypersonalised dietandexerciserecommendations.
• Residents require detailed guidance and would like to have a say in the
recommendations.
• Residents require assurance that AI solutions are safe and trustworthy.
To investigate these objectives, we undertook a series of development
andexperimentalphases.First,weconceptualisedaworkﬂowthatintegrates
LLMs into Healthier SG, acknowledging the potential for LLMs to generate
inaccurate information and the necessity of human oversight to ensure
reliability without compromising productivity. We designed the use of
LLMs to occur post-consultation, allowing family doctors to input health
goals and additional clinical notes as inputs for the LLMs. Second, we
developed a self-guided tool called HealthGuide@Home, an agentic LLM
that creates personalised, actionable health plans tailored to individual
preferences
and
health
goals.
By
translating
family
doctors’
recommendations into practical steps, HealthGuide@Home enables resi-dents to generate a Base Plan informed by their health objectives and
clinicians’ insights, while also allowing customisation based on personal
preferences. Through its interactive features, HealthGuide@Home not only
facilitates inquiries related to diet and exercise but also personalises health
plans to align with residents’ speciﬁc needs. Finally, we designed a com-prehensive evaluation methodology for HealthGuide@Home, combining
perspectives from both users (residents and clinicians) and technical
assessments. Through this exploratory pilot study, we aim to share pre-liminary insights with the broader healthcare and research community
regarding the potential feasibility of using LLMs and agentic frameworks in
content generation, expanding beyond their current pervasive uses in
summarisation and information retrieval.
Results
Technical evaluation
HealthGuide@Home is a digital assistant that delivers personalised health
recommendations by integrating state-of-the-art LLMs with an agentic
framework ("Methods"). The selection of the LLM engine for HealthGui-de@Home was driven by an assessment of model capabilities (in a scale of
1.0–5.0) and answer quality (in a scale of 0.00–1.00) among the 2 top-performing open-source and commercial LLMs. The selected model
demonstrated superior cognitive performance (4.9 vs 4.7), function calling
(5.0 vs 4.6), instruction adherence (4.9 vs 4.1), and ﬂexibility (4.0 vs 3.5)
(Table S1), while its answers exhibited comparable faithfulness (0.903 vs
0.887) and relevancy (0.848 vs 0.858) (Table S2) to the second candidate.
Likewise, the agentic framework for HealthGuide@Home was selected
based on a qualitative assessment of capabilities in search, answer genera-tion, feedback reﬁnement, and synthesis (Table S3).
User evaluation
HealthGuide@Home utilizes a semantic router to tailor meal and exercise
plans based on users’ preferences, health goals, and contextual factors, such
as location and availability of resources. The system generates an initial base
plan using user-speciﬁc data, such as demographics, health conditions, and
preferences. The plan can be iteratively reﬁned by interacting with the
assistant to better align the plan with individual health and lifestyle needs
(“Methods”, Fig. 1).
HealthGuide@Home was assessed by users (residents and clinicians)
in four success metrics (Appropriateness, Usefulness, Actionability, and
Personalisation) overall and across three ethnic groups (Indian, Chinese,
Malay) and two health segments (Green and Orange) (“Methods”). Users
rated each category (1–5) and provided optional feedback. A median
baseline threshold of 3.00 was used to determine the users’ acceptance of the
system, as it is in the centre of the rating scale and represents a neutral
satisfaction level.
Fig. 2 and Tables S4–S6 display a summary of the users’ rating and
feedback across categories. The median residents’ rating of Appro-priateness (4.00), Usefulness (3.75), Actionability (4.00), and Personali-sation (4.00) were signiﬁcantly higher than the passing criteria (p vales:
0.0001, 0.0336, 0.0007, 0.0032, respectively), suggesting that the recom-mended health plans met the intended user targets. Likewise, clinicians’
median scores on Appropriateness (4.00) and Usefulness (4.00) were
signiﬁcantly greater than the threshold (p values: 0.0445, 0.0488,
respectively). They valued the “safety ﬁrst” approach in the recommen-dations and the actionable resources offered as practical additions to
clinical advice, endorsing the system’s suitability for both green (healthy)
and orange (well-managed) segment individuals. Overall, these ﬁndings
provide preliminary evidence for wide acceptance and high satisfaction
levels among both groups of users.
Fig. 2 and Table S4 present the distribution of scores by ethnicity, and
Table S6 shows examples of users’ feedback:
• Appropriateness: Rated positively across all groups, with Malay (4.00;
p value: 0.0445), Chinese (4.00; p value: 0.0026), and Indian (3.75; p
value: 0.0907) scores exceeding the success threshold, suggesting
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
2

---

<!-- Page 3 -->

alignment with users’ health proﬁles. Users of the three ethnicities
appreciated tailored plans, particularly for chronic conditions.
• Usefulness: Scored highest among Chinese (4.00; p value: 0.0042),
moderateforMalays(3.75;pvalue:0.427),andlowestforIndians(2.50;
0.6054). The three groups valued HealthGuide@Home’s recommen-dations for the adoption of healthier habits, particularly meal planning
and structured guidance.
• Actionability: Chinese (4.00; p value: 0.0027), Indian (3.5; p value:
0.2113), and Malay (3.00; p value: 0.500) users found the plans prac-tical, pointing to a generally positive perception of the feasibility of the
recommended plans. Users liked clear, achievable steps and instruc-tional videos but suggested more visual aids.
• Personalisation: Chinese (4.00; p value: 0.0059), Malay (4.00; p value:
0.0488), and Indian (3.5; p value: 0.6073) users found recommenda-tions aligned with their individual needs. Features like GPS-based
recommendations and recipe customisation were well received, with
suggestions for reﬁning onboarding and preference settings to enhance
personalisation.
Fig. 2 and Table S4 illustrate the distribution of scores by health seg-ment, and Table S6 shows examples of users’ feedback:
• Appropriateness:BothOrange(4.00;pvalue:0.0026)and Green (4.00;
p value: 0.0089) segments rated this dimension signiﬁcantly above the
reference, suggesting a broad alignment with user needs across both
segments.
• Usefulness: Orange segment users rated this category 4.00 (p value:
0.0529), and Green segment 3.50 (p value: 0.165), suggesting higher
value for individuals with pre-existing well managed conditions.
• Actionability: Orange segment rated this dimension 4.00 (p value:
0.0165), and Green segment 3.625 (p value: 0.0104), indicating overall
Fig. 2 | Boxplot distribution of user ratings of
HealthGuide@Home. User rating was collected
from 20 residents and 7 clinicians across 4 categories
(Appropriateness, Usefulness, Actionability, Perso-nalisation), 3 ethnicities (Chinese, Indian, Malay)
and 2 health segments (Green, Orange). The upper
and lower edges of the boxes represent the 1st and
3rd quantile, respectively, and the central line
represents the median. The whiskers represent the
minimum and maximum values, excluding outliers,
which are represented by individual circles. The
dotted horizontal line represents the expected
average rating from a neutral population. Colours
represent four dimensions. Blue: Appropriateness;
Orange: Usefulness; Grey: Actionability; Yellow:
Personalisation. Statistically signiﬁcant differences
in the median rating between the sample groups and
the population are indicated. ns not signiﬁcant, *p
value < 0.05; **p value < 0.01; ***p value < 0.001.
Fig. 1 | Semantic router workﬂow. Personalisation in HealthGuide@Home sys-tem is performed by a routing strategy via a semantic router to guide users
through four key journeys: (1) preference gathering, (2) personalisation, (3)
option discovery, and (4) feedback collection. These journeys ensure that user
preferences are incorporated iteratively, facilitating the generation and custo-mization of exercise plans. The modular architecture allows for dynamic
integration of new workﬂows, ensuring that each user’s health plan is perso-nalised and responsive to their evolving needs.
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
3

---

<!-- Page 4 -->

satisfaction with practical guidance for feasible health actions, Users
expressed preference for additional actionable features, such as “next
steps” in diet and exercise.
• Personalisation: Orange users rated personalisation 4.00 (p value:
0.0592), and Green users 4.00 (p value: 0.0131), expressing satisfaction
with the range of personalisation options with suggestions for
improvement on customisation options.
Overall, HealthGuide@Home was well received, with some variations
across demographics and segments, highlighting areas for reﬁnement in
usability and personalisation.
Hypothesis testing
Residents’ feedback was collected to test the study initial hypotheses
("Introduction"). Tables 1 and 2 summarise the key insights collected from
the assessment and the results of the hypotheses tests. The hypothesis that
residents seek highly personalised diet and exercise recommendations was
supportedbyatotalof29outof40residents’comments(pvalue:0.003).The
hypothesis that residents require detailed guidance and would like to have a
say in the recommendations was supported by 31 out of 40 responses (p
value:0.0003).Lastly,thehypothesisthatresidentsrequireassurancethatAI
solutions are safe and trustworthy was only supported by 5 out of 20 resi-dents (p value: 0.994), thus providing evidence for its rejection. Overall,
residentsvalued thepersonalisationof the health plans,appreciated thelevel
of granularity provided, and did not express major concerns about the
recommended plans.
Resident feedback sentiment analysis
Residents’ feedback was subsequently analysed by classifying their senti-ment as positive, neutral, or negative across 4 categories (Diet, Exercise,
General, and Semantic Router), where General includes all the comments
that do not ﬁt into any of the other 3 categories (“Methods”). An equal
proportion of positive and negative comments (0.5) was established as null
hypothesis to assess the user’s sentiments, as it represents the opinion of a
neutral population.
Fig. 3 and Table S7 show the aggregated sentiment analysis for resi-dents across the 4 categories:
• Diet: 32 positive, 37 neutral, and 22 negative responses were collected,
indicating neutral sentiment in this area (p value: 0.110).
• Exercise: Signiﬁcant positive sentiment captured by 11 positive, 12
neutral, and 1 negative responses (p value: 0.003), with acknowl-edgement on alignment with medical conditions.
• General: Predominantly positive sentiment with 31 positive, 12 neu-tral, and 5 negative responses (p value: 6e–06), indicating overall
satisfaction on the health plans beyond diet and exercise.
• Semantic Router: Trend towards positive sentiment collected in 3
positive, 4 neutral, and 0 negative comments (p value: 0.125), sug-gesting a favourable reception of this feature.
Fig. 3 and Table S7 display the user sentiment on the base and reﬁned
health plans by category:
• Diet: Primarily positive sentiment on the base plan (0.58 positive ratio;
p value: 0.237) with a slight improvement on the reﬁned plan (0.61
positive ratio; p value: 0.202) plans, suggesting a modest change
towards a more optimistic perception after reﬁnement.
• Exercise: Positive sentiment dominated the feedback on the base plan
(1.0 positiveratio;p value:0.016)and remainedhigh inthereﬁned plan
(0.83 positive ratio; p value: 0.109), signalling good alignment of the
initial recommendations with users’ preferences even before further
customisation.
• General:Signiﬁcantlypositivesentimentonthebaseplan(0.81positive
ratio;pvalue:0.004),whichwasmarkedlyenhancedonthereﬁnedplan
(0.93 positive ratio; p value: 0.001), suggesting that users responded
more positively to the overall structure and recommendations of the
reﬁned plan.
• Semantic Router: Only positive sentiment registered on the base (1
response; p value:0.500) and reﬁned (2 responses; p value: 0.250) plans,
requiring collection of further feedback to assess the effect of the plan
reﬁnement on users’ views.
Fig. 3 and Table S7 display the sentiment analysis on the base and
reﬁned health plans stratiﬁed by ethnic group, gender, and health segment:
• Ethnic group: The feedback on the base plan was signiﬁcantly positive
within the Chinese group (0.90 positive ratio; p value: 1e–05) and
predominantly neutral within the Indian (0.54 positive ratio; p value:
0.425) and Malay (0.50 positive ratio; p value: 0.500) groups. Notably,
sentiment on the reﬁned plan remained high in the Chinese group
(0.74 positive ratio; p value: 0.005) and increased substantially, albeit
not signiﬁcantly, in the Indian (0.78 positive ratio; p value: 0.090) and
Malay (0.83 positive ratio; p value: 0.109) groups, hinting that Chinese
individuals valued the recommendations of the base and reﬁned plans,
while other ethnicities showed a trend of appreciating the improve-ments of the reﬁned plan.
• Gender: Females displayed more positive sentiment towards the base
plan (0.75 positive ratio; p value: 0.004) than males (0.67 positive ratio;
p value: 0.061). However, females’ positive sentiment on the reﬁned
plan dropped moderately (0.57 positive ratio; p value: 0.339), while
males’increasedsigniﬁcantly(0.96positiveratio;pvalue:3e–06).These
ﬁndings suggest a gender disparity on the perception of the initial base
Table 1 | Summary of HealthGuide@Home study hypothesis data collection
H1 hypothesis
Insights from user testing
(from n = 20 resident; n = 7 clinician interviews)
1) Residents seek highly personalised diet and exercise
recommendations
• 16/20 residents expressed a wish for more personalised base plans
• 13/20 residents expressed they liked the level of personalization after updating their preferences
2) Residents require detailed guidance and would like to have a say
in the recommendations
• 17/20 residents were impressed at the level of detail and granularity provided in recommendations
(e.g. recipe steps, exercise instructions & video links)
• 14/20 residents expressed wishes for additional details such asvisual guides andspeciﬁc meals for
dine out
3) Residents require assurance that AI solutions are safe and
trustworthy
• 5/20 residents had major issues following an AI recommended plan
• Questions raised by residents were primarily about how recommendations were being generated
Table 2 | HealthGuide@Home study hypothesis testing
H1 hypothesis
1
2
3
Comments aligned with hypothesis
29
31
5
n (total comments)
40
40
20
Observed proportion
0.725
0.775
0.25
Expected proportion
0.5
0.5
0.5
X-statistic
29
31
5
p value
0.003
0.0003
0.994
signiﬁcance
**
***
ns
NS not signiﬁcant, *p value < 0.05; **p value < 0.01; ***p value < 0.001.
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
4

---

<!-- Page 5 -->

plan and the subsequent reﬁnement by interaction with the digital
assistant, and indicate that for males the interaction achieved the
intended purpose of adapting the health plan to the speciﬁc require-ments and conditions of the user.
• Health Segment: While the green segment expressed moderately
positive sentiment on the base plan (0.62 positive ratio; p value: 0.115),
the orange segment feedback was signiﬁcantly positive (0.84 positive
ratio; p value: 5e–04). Notably, the sentiment of the green segment
towards the reﬁned plan increased signiﬁcantly (0.73 positive ratio; p
value: 0.007), while the opinion of the orange segment remained highly
positive (0.85 positive ratio; p value: 0.011), suggesting an optimistic
reception of the initial recommendations by individuals with pre-existing and well managed conditions and the likely positive impact of
further personalisation for healthy individuals.
Overall, reﬁnements in HealthGuide@Home’s recommendations
appear
to
improve
user sentiment,
particularly
among
high-risk
populations.
Discussion
Over the past decade, Natural Language Processing (NLP) has played an
increasingly crucial role in healthcare. From the early days of information
retrieval from clinical free-text notes stored in EMR or EHR systems31–34 to
converting unstructured data into coded information35, NLP applications
have signiﬁcantly reduced the administrative burden for clinicians. Recent
advancements in LLMs have further expanded the potential for creating
fully automated clinical digital assistants36, broadening the scope of what
NLP can achieve in revolutionizing healthcare delivery and enhancing
patient care. For example, LLM-powered conversational agents have been
successfully deployed to provide automated health education and beha-vioural counselling37, build virtual coaches for adolescent preventive care38,
or guide patients through complex medical choices39.
Building on the conventional use of NLP in clinical settings, our
ﬁndings in this study demonstrate the viability of using LLMs to create a
personalization workﬂow adept at providing users with customised health
plans tailored to their unique needs and preferences, ultimately improving
population health. The core strength of this system lies in its ability to
seamlessly integrate user inputs, such as demographics, health conditions,
and lifestyle preferences, with the clinician’s lifestyle prescriptions (which
constitute the baseline recommendation for the user) into a coherent plan
that prioritizes health actions, including essential strategies such as balanced
diets and regular exercise.
Our work leverages a state-of-the-art agentic approach that revolu-tionizes conventional language model applicationsbyintroducing dynamic,
decision-oriented workﬂows. Unlike traditional methods, which often
operate sequentially and struggle with complex tasks, this innovative fra-mework enhances adaptability, modularity, and efﬁciency. Key design
principles include the integration of tools that augment LLM capabilities,
improving accuracy in tasks such as factual veriﬁcation and calculations.
Additionally, adaptive learning mechanisms enhance these systems further,
utilizing feedback to reﬁne strategies based on past performance while
maintaining contextual awareness through short-term and long-term
memory management. This dual-memory framework ensures coherence
and continuity in multi-step problem-solving.
Recent work has likewise applied LLM-based agents to deliver perso-nalised health guidance. For example, a prior study developed an agentic
LLM workﬂow for nutrition coaching that ﬁrst probes patient-speciﬁc
dietarybarriersandthendeliverstailoredguidance.Thissystemconsistently
identiﬁed key obstacles and generated advice that participants rated as
highly personalised in user tests40. Similarly, PlanFitting is an LLM-driven
conversational agent designed for crafting personalised exercise routines.
PlanFitting engages users in iterative dialogue to elicit goals, schedules and
constraints, and then suggests evidence-based weekly plans, which partici-pants in a study found useful and well-aligned with exercise guidelines41.
Other recent work has shown LLMs can match expert performance in
focused health domains: for example, a Personal Health LLM (PH-LLM)
ﬁne-tuned on wearable sleep and ﬁtness data achieved expert-level insight
generation and recommendation quality18. In addition, agentic frameworks
like openCHA demonstrate that orchestrating multiple LLM agents can
greatly outperform vanilla models15. While our study aligns with previous
work in leveraging LLM agents for personalisation, it extends it in several
important ways. First, rather than focusing on a single health domain
(nutrition or exercise), HealthGuide@Home assistant uniquely integrates
clinician-prescribedlifestyleplanswithuserpreferencesacrossbothdietand
Fig. 3 | Resident feedback sentiment analysis. Residents’ feedback was collected
and classiﬁed as positive, neutral, or negative overall and by health plan (base,
reﬁned). Bars represent the ratio of positive comments across 4 topics (Diet, Exer-cise, General, Semantic router), 3 ethnicities (Chinese, Indian, Malay), 2 genders
(female, male), and 2 health segments (green, orange). The dotted line represents the
expected positive ratio of a neutral population. Colours represent health plans. Blue:
All plans; Orange: Base plan; Grey: Reﬁned plan. Statistically signiﬁcant differences
in the positive ratio between the sample groups and the population are indicated. *p
value < 0.05; **p value < 0.01; ***p value < 0.001.
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
5

---

<!-- Page 6 -->

exercise. Second, the multi-agent design explicitly supports iterative plan
reﬁnement through user feedback loops, enabling dynamic adaptation of
recommendations over multiple interactions rather than one-off plan
generation. Finally, the use of short-term and long-term memory
mechanisms allows the assistant to preserve contextual continuity across
sessions while progressively personalising outputs based on historical
interactions. Collectively, these technical differentiators position our pro-totype as a more adaptive and scalable agentic system relative to prior LLM-based digital health assistants and extends these applications to a more
comprehensive, population-health setting.
Our pilot study represents a preliminary effort to deploy and end
evaluate a functional prototype, as shown in Fig. S2, that seamlessly inte-grates with real-world preventive care workﬂows. By leveraging a combi-nation of qualitative and quantitative observations, we successfully engaged
both residents and clinicians to test our approach. This work presents a
prototype and provides valuable preliminary insights and foundational
evidence that extend previous studies42–44, examining the potential feasi-bility, usability, acceptability, and functionality of using digital health
technologies to improve residents’ healthcare outcomes in a population
setting.
Our pilot study reveals two preliminary insights regarding residents’
preferences and needs for personalised diet and exercise recommendations.
First, the desire for highly personalised plans was strongly supported, as 16
out of 20 residents expressed interest in tailored base plans, and 13 residents
appreciated the enhanced personalization after updating their preferences.
These initial observations support the relevance of individualization in
fostering user engagement with health-related recommendations. Second,
preliminary evidence pointed to the necessity for detailed guidance. A sig-niﬁcant majority (17/20) of residents found the level of granularity in the
recommendations, such as step-by-step instructions, recipes, and video
links, impressive. Furthermore, 14 residents explicitly requested additional
resources like visual guides and meal options for dining out, pointing to a
demand for user-friendly, comprehensive resources. Most residents (15/20)
reported no major concerns with AI-generated plans, and their questions
focused more on understanding the recommendation process rather than
mistrusting it. These ﬁndings suggest that while demand for personalization
and detailed guidance may be evident, concerns about AI trustworthiness
may be less obvious, provided the system operates transparently and
effectively.
Based on data collected, our ﬁndings reveal preliminary insights into
the perceived appropriateness, usefulness, actionability, and personalization
of GenAI to support healthy lifestyle choices through tailored recommen-dations. Both resident and clinician scores exceeded the desired threshold of
3.0 across most categories, with some notable differences in perspectives.
Appropriateness was rated highly by residents (4.0), who expressed no
major concerns and appreciated the relevance of recommendations for
users in both green and orange segments. However, clinicians provided a
slightly lower score (3.6), expressing greater caution when considering
patients with chronic conditions. While they acknowledged the safety
guardrails incorporated into GenAI, clinicians emphasised the importance
of ensuring recommendations are well-suited for medically complex sce-narios. In terms of actionability, residents appreciated the clear and detailed
nature of recommendations, speciﬁcally citing the role of video guides in
enhancing usability. Although clinicians did not provide a formal score for
this metric, the emphasis on actionable content was indirectly supported by
their recognition of the platform’s potential to supplement clinical con-sultations with granular, practical suggestions. The usefulness of Health-Guide@Home was well-rated by both groups (3.6 by residents and 3.7 by
clinicians). Residents particularly valued the inclusion of guides for initi-atinghealthierdietandexercisehabits,aswellasfeaturessuchasnudgesand
calendar integration to improve adherence. Clinicians, meanwhile, appre-ciated the tool’s ability to deliver granular and actionable suggestions, such
asrecipesandexerciseplans,whichare oftenbeyondthescopeoftraditional
clinical consultations. Finally, personalization was a key functionality of
HealthGuide@Home, with residents scoring it 3.8. They reported
satisfaction with the ability to customize recommendations based on indi-vidual preferences, particularly in the Orange segment, though ongoing
enhancements to ensure deeper personalization could further strengthen
user engagement. Our assessment suggests that the Orange tier population
requires clinical support beyond primary care, i.e., personalised guidance,
self-directedphysical activities, and/or diet recommendations, suchas those
provided by HealthGuide@Home. This population group would also be
deemedmoremotivatedorreadytotakeaction,astheyhaveinherenthealth
conditions to manage.
AI health assistants like HealthGuide@Home have the potential to
augment preventive care programmes such as Healthier SG by supporting
both clinical integration and long-term behaviour change. Integrating these
tools into national initiatives requires empathetic, patient-focused design to
engage diverse stakeholders, including patients, general practitioners (GPs),
policymakers, and healthcare providers. Additionally, AI offers scalable,
cost-effective support for sustained behaviour change through personalised
nudges and continuous engagement, complementing traditional care and
allowing professionals to focus on more complex cases45. Furthermore,
digital tools like HealthGuide@Home can mitigate the manpower shortages
caused by population ageing by delivering real-time, personalised guidance
without availability or fatigue constraints46, thus empowering patients,
optimising healthcare resource utilisation, and ensuring accessibility across
linguistic, cultural, and underserved populations.
While HealthGuide@Home conveyed positive sentiment and accep-table satisfaction among residents and clinicians, several enhancements
hold potential to improve its effectiveness and clinical value. AI recom-mendations must be regularly updated to reﬂect current clinical guidelines,
especially for high-risk areas. Rigorous validation frameworks are needed to
ensure health plans meet clinical standards and are user-appropriate47. To
ensure trustworthiness, evaluation frameworks should encompass trust-building, thoughtfulness, and emotional understanding, with metrics cov-ering safety, privacy, bias, and interpretability. Deﬁning accountability is
vital,withcliniciansbeingresponsiblewhenusingAIasasupporttool,while
providersbeingaccountablewhenpatientsinteractdirectlywithAI.Driving
long-term effectiveness requires AI systems to exhibit good intrinsic and
extrinsic metrics, and satisfy the four healthcare-speciﬁc criteria for broad
and
sustained
adoption:
accuracy,
trustworthiness,
empathy
and
performance47. Finally, successful integration into the healthcare ecosystem
requires structured frameworks like TEHAI48, long-term effectiveness
studies47, and a tight collaboration with policymakers, the public, and
community partners. By addressing these considerations, HealthGuide@-
Homeand similarAI-powered assistantsmayeffectivelysupport preventive
healthcare, fostering better health outcomes and sustainable adoption
within national initiatives like Healthier SG.
Several limitations of this pilot study should be noted. First, the sample
sizes for both residents (n = 20) and clinicians (n = 7) were relatively small,
which may limit the generalizability of the ﬁndings. A larger, more diverse
pool of participants would provide a broader understanding of user per-spectives and reduce potential biases introduced by a small cohort. In
addition, the study did not include direct feedback from patients, particu-larlythosewithcomplexhealthconditions.Withouttheirinput,itisdifﬁcult
to determine how effectivelytheGenAI application meets the needs of high-risk populations or how it aligns with their lived experiences and expecta-tions. Second, although the study recruited participants of mid and high
tech-savviness based on their usage of applications/services, it did not take
into account users’ independence and conﬁdence with new digital tools,
whichmayvarybasedonfactorssuchasage,socioeconomicstatus,ordigital
literacy. These factors could inﬂuence the usability and effectiveness of
HealthGuide@Homeinreal-worldsettings,particularlyamongpopulations
with limited access to technology. Lastly, the study focused on the technical
feasibility of using GenAI to support personalisedhealth plans and collected
preliminary perceptions on users acceptability, rather than validating or
establishing conﬁrmatory evidence of its long-term effectiveness. It is
unclear whether the platform’s recommendations lead to sustained beha-viour change, improved health outcomes, or meaningful integration into
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
6

---

<!-- Page 7 -->

clinical workﬂows over time. Longitudinal studies would be necessary to
address this gap.
In addition to current limitations, four core trustworthiness metrics
must be addressed to ensure reliable and conscientious responses from
healthcare chatbots. Patient safety involves minimizing risks of harmful
content by tailoring responses to user type. While clinicians can receive
detailed guidance, patient-facing outputs should remain cautious47. Data
privacy must be guaranteed by ensuring that sensitive data remains within a
session and avoiding privacy-sensitive questions. Bias should be identiﬁed
and mitigated across demographics, medical conditions, and representation
in training data. Lastly, interpretability is crucial for clinical trust and
adoption, requiring transparent reasoning and alignment with medical
guidelines to support informed decision-making. Addressing these clinical
risks through robust safety measures is critical for the responsible and
effective deployment of LLM-powered tools in healthcare settings.
Based on the ﬁndings and feedback, several directions for future
research and development of HealthGuide@Home have been identiﬁed.
One direction should focus on enhancing user engagement through
gamiﬁcation and visual communication tools such as images, videos, and
visual aids. These elements, along with motivational features, nudges, and
tracking tools can make health recommendations more accessible and
encourage sustained platform use, potentially through integration with
wearables and personal devices like smartphones and calendars. Incor-porating periodic check-ins and user diaries may further strengthen user
adherence and connection to the platform.
Clinicians highlighted the need for safer, more personalised recom-mendations for patients with complex conditions, such as comorbidities or
cardiovascular risks. To meet this requirement, it is essential that AI-generated recommendations are safeguarded with appropriate medical
guardrails and tailored guidance that considers individual factors like health
status, medication, and exercise tolerance. To manage these challenges,
HealthGuide@Home should adopt a robust risk stratiﬁcation framework to
deliver highly individualised and medically sound recommendations
aligned with clinical best practices. Importantly, AI recommendations
should be regarded as adjuncts to existing clinical workﬂows, particularly in
contexts with limited clinician availability. Clinicians remain integral to this
workﬂow by managing more complex cases, while AI can offer immediate,
personalised guidance for the majority of users.
Future studies are being designed to validate the platform’s long-term
effectiveness in improving health outcomes and supporting behaviour
change across diverse user groups. A broader evaluation encompassing
larger and more diverse samples, including individuals with complex health
conditions,willprovidemoreconclusiveinsightsintoitspotentialscalability
and usefulness. By addressing these areas, GenAI has the potential to evolve
into a comprehensive, adaptable, and clinically relevant tool for promoting
healthier lifestyles.
Methods
Data sources
HealthGuide@Home was developed using ofﬁcial guides, including the Tier
1 health actions approved by the SG Ministry of Health (MOH) and the
HealthPromotionBoard(HPB) andtheHealthHubMoveItseriesendorsed
by the HPB49,50, as well as open-source knowledge containing muscle-speciﬁc metadata. HealthHub is a national digital app for the self-management of personal medical records and health services51,52.
Ofﬁcial guides provide structured, step-by-step exercise instructions,
and serve as the foundation for constructing an exercise plan. For example,
T1 health actions offer condition-speciﬁc recommendations for chronic
conditions like diabetes, hypertension, and hyperlipidaemia. Open-source
knowledge expands exercise variety and enhances personalisation with
muscle-targeted routines.
Study participants
This study recruited 20 residents from the general community, representing
SG’s ethnic composition and a balanced distribution across gender and
green/orange tier segments (Table 3). Participants had high (60%) or
medium (40%) digital literacy. The study targeted residents aged 40–59,
eligible for SG’s Healthier SG Programme, presumably tech-savvy, and
likely to engage with AI-based solutions.
Thehealth tierstratiﬁcationinthisstudywasbased ontheHealthierSG
BMI Control Management Framework, in which classiﬁcation is primarily
determined bychronicdiseasestatusratherthanBMIalone53:(1)Greentier:
Comprises healthy individuals without chronic conditions and a BMI in the
range 18.5–<37.5 kg/m², including the obese range (>30 kg/m²), requiring
minimal clinical support; (2) Orange tier: Comprises individuals with well-controlled chronic diseases (diabetes, hypertension, lipid disorder) and a
BMI in the range of 18.5 to <32.5 kg/m²; (3) Red tier: Includes individuals
with poorly controlled chronic diseases and comorbidities and a BMI in the
range of 32.5–37.5 kg/m², needing intensive medical intervention (excluded
from this study).
Within the Singapore HealthierSG framework, individuals without
chronic conditions (green tier) receive preventive care even if they have
obesity. They can safely participate in more progressive exercise pro-grammes because there are no chronic disease complications to manage.
Individuals with chronic conditions (orange tier) require conservative
exercise modiﬁcations and structured programmes with medical oversight,
regardless of whether their BMI is in the “normal” or “overweight” range.
Therefore, a person with obesity but no chronic conditions has different
exercisesafetyconsiderationsthansomeonewith well-controlleddiabetesat
the same BMI.
For this study, subjects were selected from the Green or Orange seg-ments. By excluding the Red tier segment, the study focused on participants
whose healthcare requirements aligned more closely with the scope of the
investigation, speciﬁcally targeting those amenable to self-directed care
approaches.
Additionally, 7 clinicians were enroled for the user validation,
including one behavioural scientist, one clinician AI scientist, two clinical
advisors, and three primary care network clinicians.
TheSingaporeMinistryofHealth(MOH)approvedthestudyplanand
data use agreement. This study adhered to Synapxe AI and data governance
policies and processes. Principals from all participating institutions,
including MOH, Singapore Health Promotion Board (HPB), and Synapxe,
provided the guidelines for all study procedures. The study complied with
applicable data protection regulations, including the Singapore Personal
Data Protection Act 2012. All participants provided electronic informed
consent. No ethical review was required for the user evaluation, as neither
personal data was processed, nor any intervention was conducted.
Clinical trial number: not applicable.
Comprehensive framework for assessing generative AI output:
user and technical evaluation
HealthGuide@Home’s generative AI model was evaluated by a multi-dimensional approach, integrating user-centric and technical assessments
for a holistic understanding of performance and suitability.
ToevaluateHealthGuide@Home’srecommendations,usersinteracted
withtheprototypeandprovided feedbackinfoursatisfactionmetrics(Table
S8): (1) Appropriateness measures the relevance of the recommendations to
users’ health proﬁles54–56; (2) Usefulness: Assesses whether the recommen-dations can contribute to users’ health improvement57,58. (3) Actionability
evaluates the feasibility and actionability of the recommendations59; (4)
Table 3 | Demographics, health segmentation, and digital
literacy levels of participants in this study
Gender
Ethnicity
DHL/ BMI
Digital
literacy
• 10 Female
• 10 Male
• 12 Chinese
• 4 Malay
• 4 Indian
• 12 Green
• 8 Orange (1 Diabetes, 4
Hypertension, 3 Lipidaemia)
• 12 High
• 8 Medium
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
7

---

<!-- Page 8 -->

Personalisation: Reﬂects the alignment of the recommendations with
individual user preferences and habits57,60. After giving informed consent,
user feedback was gathered via a structured questionnaire and interviews,
with answers rated on a 1–5 scale for each metric.
Sentiment analysis was performed by classifying user feedback as
positive, neutral, or negative using Claude 3.5 Sonnet61,62. Suggestions put
forthbyresidentswereclassiﬁed asneutral.Sentimentanalysiswasstratiﬁed
across 4 categories (Diet, Exercise, General, and Semantic Router), 3 ethnic
groups (Chinese, Malay, Indian), 2 genders (Female, Male), and 2 health
segments (Green, Orange). The “General” category encompasses user
comments that could not be distinctly classiﬁed under Diet, Exercise, or
Semantic Router, representing a holistic reﬂection on the overall persona-lisation experience offered by the application. This structured approach
quantiﬁed user perceptions of HealthGuide@Home’s personalisation
features.
The technical evaluation of HealthGuide@Home’s comprissed an
assessment of both model’s performance answer quality.
The model’s performance was assessed across seven capabilities63–70
(TableS1):(C1)Elocution(Intelligence):Themodel’sabilitytodemonstrate
coherent, natural, and contextually appropriate language use65; (C2)
Function Calling: The model’s capacity to execute speciﬁc functions or tasks
as requested; (C3) Instruction Following: The model’s adherence to pro-vided instructions and guidelines63,64; (C4) Ability to Fine-tune: The model’s
adaptability and responsiveness to ﬁne-tuning or customisation; (C5) Ease
ofUse:Theintuitivenessanduser-friendlinessofinteractingwiththemodel;
(C6) Processing Speed: The model’s efﬁciency in generating outputs in a
timelymanner;(C7)Flexibility:Themodel’sabilitytohandleadiverserange
of inputs and adapt to different contexts.
For C1, C2, C4, and C6, the scores were derived from the LMSYS and
Berkeley Gorilla leaderboards71,72 and were linearly adjusted to a scale of
1.0–5.0 for each capability. For C1, C2, and C4, 1.0 and 5.0 represent the
theoretical minimum (0) and maximum (1300) possible scores in the scale,
respectively. For C6, 1.0 and 5.0 represent the “time to ﬁrst token” of the
slowest and fastest models in the ranking, respectively. For C5 and C7,
ratings were assigned by the study researchers in a scale of 1.0 to 5.0 and the
scoresrepresent the team’s averaged consensus. C3 represents the capability
of the model as a binary quality (possible or not possible).
For the evaluation of the effectiveness of personalised health plans
generated by HealthGuide@Home’s responses, we used DeepEval, a
specialised framework for assessing the quality of outputs from LLMs73.
Two key metrics were assessed: (1) Faithfulness ensures factual accuracy
by verifying recommendations against trusted sources74,75; (2) Answer
relevancy measures alignment with user needs, avoiding generic
responses76. Models were assessed for the responses generated for diet,
exercise, and semantic routing. Each aspect underwent three iterations,
and the averages of these iterations was computed for faithfulness and
answer relevancy.
Statistical tests
To ascertain whether the users’ ratings on the Appropriateness, Usefulness,
Actionability, and Personalisation of the recommended health plans are
normally distributed, a Shapiro-Wilk test was performed (Table S9). The
null hypothesis (H0) stated that the data was normally distributed. The W
statistic and the p value were reported. The level of signiﬁcance (α) was set to
0.05. The test was run using the open access statistics kingdom calculator77.
To assess the signiﬁcance of the users’ ratings on the Appropriateness,
Usefulness, Actionability, and Personalisation of the recommended health
plans, a non-parametric single sample one-tailed Wilcoxon signed rank test
was performed (Table S4). The Wilcoxon signed rank test is a non-parametric test suitable for not-normally distributed data and small sample
sizes. A median score of 3.00 was used as reference, representing the score of
aneutralpopulation(M0).Thenullhypothesisstatedthatthemedian(M)of
the users’ ratings is equal to or lower than the population median (H0:
M ≤M0), while the alternative hypothesis stated that the user’s median is
higher (H1: M > M0). The W+ statistic and the p value were reported. The
level of signiﬁcance (α) was set to 0.05. The test was run using the open
access statistical software stats.blue78.
To test the study hypotheses (H1) that (1) Residents seek highly per-sonalised diet and exercise recommendations, (2) Residents require detailed
guidance and would like to have a say in the recommendations, and (3)
Residentsrequire assurance that AIsolutions aresafeand trustworthy,a one
sample one-tailed (H1: p > p0) proportion test was performed (Table 2). The
observed proportions of residents that align with the hypotheses (p) were
comparedagainstanexpectedproportionof0.5,representingtheopinionof
a neutral population (p0). The corresponding null hypotheses (H0: p ≤p0)
stated that (1) 50% or less of residents seek highly personalised diet and
exercise recommendations, (2) 50% or less of residents require detailed
guidance and would like to have a say in the recommendations, and (3)50%
or less of residents require assurance that AI solutions are safe and
trustworthy.
Likewise, to assess the signiﬁcance of the users’ positive sentiment on
the diet, exercise, general, and semantic router comments across ethnic
groups, genders, and health segments on the base and the reﬁned plans, a
one sample one-tailed proportion test was performed (Table S7). An
expected positive proportion of 0.5 was used as reference, representing the
sentiment of a neutral population (p0). The null hypothesis stated that the
proportion of positive sentiment among users (p) is equal to or lesser than
the reference proportion (H0:p ≤p0), while the alternative hypothesis stated
that the proportion of positive sentiment is higher than the reference
(H1: p > p0).
For the one sample proportion test, the X-statistic and the p value were
reported. The level of signiﬁcance (α) was set to 0.05. The test was run using
the open access statistics kingdom calculator79.
LLM technical evaluation and selection
The LLM engine for HealthGuide@Home was selected by assessing the
model capabilities and answer quality of the 2 top-performing open-source
and commercial LLMs at the time of this study, Llama 370B Instruct and
Claude3.5Sonnet80,81.Claude3.5SonnetoutperformedLlama3acrossmost
capabilities, excelling in cognitive performance,function calling, instruction
adherence, and ﬂexibility, making it ideal for complex tasks. However,
Llama 3 offered superior ﬁne-tuning for domain-speciﬁc applications and
faster processing speed, making it more suitable for real-time use (Table S1).
In terms of answer quality, Claude 3.5 achieved a higher faithfulness score
(0.903 vs. 0.887), suggesting more reliable and contextually accurate
responses, while Llama 3 performed slightly better in answer relevancy
(0.858 vs. 0.848), indicating stronger alignment with speciﬁc user pre-ferences (Table S2). Based on these assessments, Claude 3.5 Sonnet was
selectedasthecoreLLM engine,asitsenhanced capabilitiesestablisha more
robust basis for fulﬁlling HealthGuide@Home’s long-term development
requirements.
Agentic framework technical evaluation and selection
The agentic framework for HealthGuide@Home was selected by imple-menting four agentic workﬂows82–85 and qualitatively assessing their cap-abilities
in
search,
answer
generation,
feedback
reﬁnement,
and
synthesis86–89 (Table S3, Figs. S3–6). While LlamaIndex excels at modular
control, AutoGen at collaborative interactions, and CrewAI at structured
delegation, each framework displays limitations with real-time multi-stage
reﬁnement and adaptation, crucial for personalised health recommenda-tions. LangGraph overcomes these limitations by using a stateful graph for
dynamic task decomposition and continuous adaptation. Due to its scal-ability, modularity, and memory management, LangGraph was chosen as
the optimal platform for developing HealthGuide@Home.
LLM system architectural design and implementation
The core engine of HealthGuide@Home is an LLM-powered semantic
router that systematically reﬁnes diet and exercise recommendations
based on user’s preferences, dietary restrictions, and ﬁtness goals. The
semantic router interprets user inputs and reﬁnes them into sub-https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
8

---

<!-- Page 9 -->

queries to direct them to relevant resources, following a four-journey
process (Fig. 1): (1) Preference gathering, where the router collects
initial user inputs; (2) Personalization, where it reﬁnes inputs to align
recommendations with health and lifestyle needs. (3) Option dis-covery, where it suggests tailored alternatives based on the reﬁned
input; and (4) Feedback Collection, where the router solicits user
opinions and iteratively reﬁnes the recommendations.
Initially, the system generates an initial base plan which users can
reﬁne through three main options: (1) View Base Plan: Access the
initial set of recommendations; (2) Personalize Base Plan: Modify
elements based on health objectives, diet, or exercise needs; (3) Enquire
About Diet/Exercise: Ask speciﬁc questions for tailored advice. Upon
selection, the system enters a request processing phase, which dyna-mically adjusts the plan. The user can select one of the following
options: (1) Reﬁne a Single Recommendation: Adjusts one element of
the plan; (2) Reﬁne General Diet/Exercise Plans: Updates all meal or
workout recommendations based on user preferences, dietary
restrictions, or ﬁtness goals; (3) Enquire About Diet/Exercise: Allows
targeted questions and provides the answer accordingly. The semantic
router orchestrates this process, ensuring progressive personalization
through the four predeﬁned user journeys.
Fig. 4 illustrates exercise plan generation and reﬁnement in
HealthGuide@Home. The process begins by updating parameters
based on user inputs (preferences, activity history, or exercise attri-butes). Depending on the exercise type and Tier 1 (T1) health actions,
the system conducts either a base search or a hybrid meta-search and
retrieves information from the primary knowledge base (ofﬁcial
guides) and from the open-source knowledge base (muscle groups).
Finally, the LLM synthesizes both sources to generate a personalised
exercise plan.
Data availability
The datasets generated and/or analysed during the current study are not
publicly available due to privacy and conﬁdentiality concerns, but are
available from the corresponding author on reasonable request.
Code availability
The underlying code for this study is not publicly available for proprietary
reasons. However, the code is available to Editors and referees upon request.
Received: 17 October 2025; Accepted: 23 February 2026;
References
1.
United Nations. World Population Prospects. https://population.un.
org/wpp/ (2024).
2.
The Lancet Regional Health Western Paciﬁc. Healthier SG: For a
healthier Singapore and beyond. Lancet Reg. Health West. Pac. 37,
100893 (2023).
3.
Chua, G. Challenges confronting the practice of nursing in Singapore.
Asia Pac. J. Oncol. Nurs. 7, 259–265 (2020).
4.
Tan, C. C., Lam, C. S. P., Matchar, D. B., Zee, Y. K. & Wong, J. E. L.
Singapore’s health-care system: Key features, challenges, and shifts.
Lancet 398, 1091–1104 (2021).
5.
Ministry of Health Singapore. Healthier SG. https://www.healthiersg.
gov.sg/ (2023).
6.
Knowler, W. C. et al. Reduction in the incidence of type 2 diabetes with
lifestyle intervention or metformin. N. Engl. J. Med. 346, 393–403
(2002).
7.
Li, G. et al. The long-term effect of lifestyle interventions to prevent
diabetes in the China Da Qing Diabetes Prevention Study: A 20-year
follow-up study. Lancet 371, 1783–1789 (2008).
8.
Lindström, J. et al. Improved lifestyle and decreased diabetes risk
over 13 years: Long-term follow-up of the randomised Finnish
Diabetes Prevention Study (DPS). Diabetologia 56, 284–293
(2013).
9.
Zahedani, A. D. et al. Digital health application integrating wearable
data and behavioral patterns improves metabolic health. npj Digit.
Med. 6, 216 (2023).
10. Thirunavukarasu, A. J. et al. Large language models in medicine. Nat.
Med. 29, 1930–1940 (2023).
Fig. 4 | HealthGuide@Home agentic LLM system architecture and workﬂow. The
HealthGuide@Home LLM-Agent system comprises two agent workﬂows: (1) Agent
Workﬂow A (Exercise Generator), responsible for generating exercise plans; (2)
Agent Workﬂow B (Exercise Reﬁner), which reﬁnes existing plans based on further
customization. The architecture leverages shared functions across both workﬂows,
with modules for parameter updating, search decision-making, and plan generation.
Core components include an extractor for condition-speciﬁc parameters, a retriever
for searching data, and a generator for creating and reﬁning exercise routines. The
system is highly modular, allowing the reuse of shared functions and the integration
of new nodes, ensuring ﬂexibility for personalised health plan recommendations.
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
9

---

<!-- Page 10 -->

11. Yip, W. Improving primary healthcare with generative AI. Nat. Med. 30,
2727–2728 (2024).
12. Papastratis, I., Konstantinidis, D., Daras, P. & Dimitropoulos, K. AI
nutrition recommendation using a deep generative model and
ChatGPT. Sci. Rep. 14, 14620 (2024).
13. Maity, S. & Saikia, M. J. Large language models in healthcare and
medical applications: A review. Bioengineering 12, 631 (2025).
14. Croxford, E. et al. Evaluating clinical AI summaries with large language
models as judges. NPJ Digit Med 8, 640 (2025).
15. Abbasian, M., Azimi, I., Rahmani, A. M. & Jain, R. Conversational
health agents: a personalized large language model-powered agent
framework. JAMIA Open 8, ooaf067 (2025).
16. Barreda, M. et al. Transforming healthcare with chatbots: Uses and
applications—A scoping review. Digit Health 11,
20552076251319176 (2025).
17. Huo, B. et al. Large Language Models for Chatbot Health Advice
Studies: A SystematicReview.JAMA Netw. Open8,e2457879(2025).
18. Khasentino, J. et al. A personal health large language model for sleep
and ﬁtness coaching. Nat. Med. 31, 3394–3403 (2025).
19. Lai, X. et al. Using large language models to enhance exercise
recommendations and physical activity in clinical and healthy
populations: Scoping review. JMIR Med Inf. 13, e59309 (2025).
20. Gavai, A. K. & van Hillegersberg, J. AI-driven personalized nutrition:
RAG-based digital health solution for obesity and type 2 diabetes.
PLOS Digital Health 4, e0000758 (2025).
21. Ong, Q. C. et al. Advancing health coaching: A comparative study of
large language model and health coaches. Artif. Intell. Med 157,
103004 (2024).
22. Ke, Y. H. et al. Clinical and economic impact of a large language model
in perioperative medicine: a randomized crossover trial. NPJ Digit
Med. 8, 462 (2025).
23. Ong, J. C. L. et al. Large language model as clinical decision support
system augments medication safety in 16 clinical specialties. Cell
Rep. Med. 6, 102323 (2025).
24. Yao, S. et al. ReAct: Synergizing Reasoning and Acting in Language
Models. 11th International Conference on Learning Representations,
ICLR 2023 (2022).
25. Huang, W., Abbeel, P., Pathak, D. & Mordatch, I. Language models as
zero-shot planners: Extracting actionable knowledge for embodied
agents. Proc. Mach. Learn. Res. 162, 9118–9147 (2022).
26. Wang, Z. et al. Describe, explain, plan and select: Interactive planning
with large language models enables open-world multi-task agents.
Adv. Neural Inf. Process. Syst. 36, 34153–34189 (2023).
27. Yao, S. et al. Tree of thoughts: deliberate problem solving with large
language models. Adv. Neural Inf. Process. Syst. 36, 11809–11822
(2023).
28. Hao, S. et al. Reasoning with Language Model is Planning with World
Model. 2023 Conference on Empirical Methods in Natural Language
Processing 10, 8154–8173 (2023).
29. Shinn, N., Cassano, F., Gopinath, A., Narasimhan, K. & Yao, S.
Reﬂexion: Language Agents with Verbal Reinforcement Learning.
Adv. Neural Inf. Process. Syst. 36, (2023).
30. Madaan, A. et al. Self-Reﬁne: Iterative Reﬁnement with Self-feedback.
Proceedings of the 37th International Conference on Neural
Information Processing Systems (2023).
31. Hsu, W., Han, S. X., Arnold, C. W., Bui, A. A. T. & Enzmann, D. R. A
data-driven approach for quality assessment of radiologic
interpretations. J. Am. Med. Inform. Assoc. 23, e152–e156 (2016).
32. Popejoy, L. L. et al. Quantifying care coordination using natural
language processing and domain-speciﬁc ontology. J. Am. Med.
Inform. Assoc. 22, e93–e103 (2015).
33. Xu, H. et al. Facilitating pharmacogenetic studies using electronic
health records and natural-language processing: A case study of
warfarin. J. Am. Med. Inform. Assoc. 18, 387–391 (2011).
34. Yang, H., Spasic, I., Keane, J. A. & Nenadic, G. A Text Mining
Approach to the Prediction of Disease Status from Clinical Discharge
Summaries. J. Am. Med. Inform. Assoc. 16, 596–600 (2009).
35. Abdulnazar, A., Roller, R., Schulz, S. & Kreuzthaler, M. Large
Language Models for Clinical Text Cleansing Enhance Medical
Concept Normalization. IEEE Access 12, https://doi.org/10.1109/
ACCESS.2024.3472500 (2024).
36. van Buchem, M. M. et al. The digital scribe in clinical practice: A
scoping review and research agenda. npj Digit. Med. 4, 57 (2021).
37. Bickmore, T. W. et al. Usability of conversational agents by patients
with inadequate health literacy: Evidence from two clinical trials. J.
Health Commun. 15, 197–210 (2010).
38. Rowe, J. P. & Lester, J. C. Artiﬁcial intelligence for personalized
preventive adolescent healthcare. J. Adolesc. Health 67, S52–S58
(2020).
39. Zhang, Z. & Bickmore, T. Medical shared decision making with a
virtual agent. Proceedings of the 18th International Conference on
Intelligent Virtual Agents, IVA 2018 113–118; https://doi.org/10.1145/
3267851.3267883 (2018).
40. Yang, E. et al. A behavioral science-informed agentic workﬂow for
personalized nutrition coaching: Development and validation study.
JMIR Form. Res 9, e75421 (2025).
41. Shin, D., Hsieh, G. & Kim yghokim, Y.-H. NAVER Lab Seongnam,
younghokimnet A. PlanFitting: Personalized exercise planning with
large language model-driven conversational agent. Proc. 7th ACM
Conf. Conversational Use Interfaces 66, 1–19 (2023).
42. Czech, M. D. et al. Improved measurement of disease progression in
people living with early Parkinson’s disease using digital health
technologies. Commun. Med. 4, 49 (2024).
43. Tan, J. Y. et al. A cross sectional study of role of technology in health
for middle-aged and older adults in Singapore. Sci. Rep. 14, 18645
(2024).
44. Smak Gregoor, A. M. et al. An artiﬁcial intelligence based app for skin
cancer detection evaluated in a population based setting. npj Digit.
Med. 6, 90, https://doi.org/10.1038/s41746-023-00831-w (2023).
45. Prochaska, J. O. & DiClemente, C. C. Stages and processes of self-change of smoking: Toward an integrative model of change. J.
Consult. Clin. Psychol. 51, 390–395 (1983).
46. Luxton, D. D. Ethical implications of conversational agents in global
public health. Bull. World Health Organ. 98, 285–287 (2020).
47. Abbasian, M. et al. Foundation metrics for evaluating effectiveness of
healthcare conversations powered by generative AI. npj Digit. Med. 7,
82, https://doi.org/10.1038/s41746-024-01074-z (2024).
48. Reddy, S. et al. Evaluation framework to guide implementation of AI
systems into healthcare settings. BMJ Health Care Inf. 28, 100444,
https://doi.org/10.1136/bmjhci-2021-100444 (2021).
49. Health Promotion Board. Great things start when you MOVE IT!
https://www.healthhub.sg/programmes/moveit.
50. Health Promotion Board. MOVE IT. https://www.hpb.gov.sg/healthy-living/physical-activity/move-it (2025).
51. Smart Nation and Digital Government Ofﬁce, Ministry of Digital
Development and Information Singapore. HealthHub. https://www.
smartnation.gov.sg/initiatives/healthhub/ (2025).
52. Ministry of Health Singapore. HealthHub. https://www.healthhub.sg/.
53. Ministry of Health Singapore. Body Mass Index (BMI) Control. https://
www.primarycarepages.sg/healthier-sg/care-protocols/preventive-health-care-protocols/body-mass-index-control (2025).
54. Büker, M. & Mercan, G. Readability, accuracy and appropriateness
and quality of AI chatbot responses as a patient information source on
root canal retreatment: A comparative assessment. Int. J. Med.
Inform. 201, 105948 (2025).
55. Singh, S. U. & Namin, A. S. A survey on chatbots and large language
models: Testing and evaluation techniques. Nat. Lang. Process. J. 10,
100128 (2025).
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
10

---

<!-- Page 11 -->

56. Chen, L., Preece, D. A., Sikka, P., Gross, J. J. & Krause, B. A
framework for evaluating appropriateness, trustworthiness, and
safety in mental wellness AI Chatbots. https://arxiv.org/pdf/2407.
11387 (2024).
57. An, G. K. & Ngo, T. T. A. AI-powered personalized advertising and
purchase intention in Vietnam’s digital landscape: The role of trust,
relevance, and usefulness. J. Open Innov.: Technol. Mark. Complex.
11, 100580 (2025).
58. Bacchin, D., Pernice, G. F. A., Sardena,M., Malvestio, M. & Gamberini,
L. Caregivers’ perceived usefulness of an IoT-based smart bed. Lect.
Notes Computer Sci. 13325, 247–265 (2022).
59. Khabaz, K. et al. Assessment of artiﬁcial intelligence chatbot
responses to common patient questions on bone sarcoma. J. Surg.
Oncol. 131, 719 (2024).
60. Bucher, A. The patient experience of the future is personalized: Using
technology to scale an N of 1 approach. J. Patient Exp. 10,
23743735231167976 (2023).
61. Rawat, M., Hosseini, S. E. & Pervez, S. Sentiment Analysis for
Assessing Customer Satisfaction in Chatbot Service Encounters.
2023 16th International Conference on Developments in eSystems
Engineering (DeSE) 10469554 (2023).
62. El-Ansari, A. & Beni-Hssane, A. Sentiment analysis for personalized
chatbots in E-commerce applications. Wirel. Personal. Commun.
2023 129, 1623–1644 (2023).
63. Zhou, J. et al. Instruction-following evaluation for large language
models. https://arxiv.org/pdf/2311.07911 (2023).
64. Jing, Y. et al. FollowEval: A multi-dimensional benchmark for
assessing the instruction-following capability of large language
models. https://arxiv.org/pdf/2311.09829 (2023).
65. Boubdir, M. et al. Elo Uncovered: Robustness and Best Practices in
Language Model Evaluation. Proceedings of the Third Workshop on
Natural LanguageGeneration, Evaluation, and Metrics (GEM) 339–352
(2023).
66. Ding, N. et al. Parameter-efﬁcient ﬁne-tuning of large-scale pre-trained language models. Nat. Mach. Intell. 5, 220–235 (2023).
67. Yuan, Z. et al. EfﬁcientLLM: Efﬁciency in large language models.
https://arxiv.org/pdf/2505.13840 (2025).
68. Miller, J. K. & Tang, W. Evaluating LLM metrics through real-world
capabilities. https://arxiv.org/pdf/2505.08253v1 (2025).
69. Kate, K. et al. LongFuncEval: Measuring the effectiveness of long
context models for function calling. https://arxiv.org/pdf/2505.10570
(2025).
70. Wang, J. et al. HammerBench: Fine-Grained Function-Calling
Evaluation in Real Mobile Device Scenarios. Findings of the
Association for Computational Linguistics: ACL 2025 3350–3376
(2025).
71. Yan, F. et al. Berkeley function calling leaderboard. https://gorilla.cs.
berkeley.edu/leaderboard.html (2024).
72. Chatbot Arena. Chatbot Arena (formerly LMSYS): Free AI chat to
compare & test best AI chatbots. https://lmarena.ai/.
73. Conﬁdent, A. I. DeepEval - The open-source. LLM evaluation
framework https://docs.conﬁdent-ai.com/
74. Adlakha, V., Behnamghader, P., Lu, X. H., Meade, N. & Reddy, S.
Evaluating Correctness and Faithfulness of Instruction-Following
Models for Question Answering. Trans. Assoc. Comput Linguist 12,
775–793 (2024).
75. Zhang, W. et al. Towards Fine-Grained Citation Evaluation in
Generated Text: A Comparative Analysis of Faithfulness Metrics.
Proceedings of the 17th International Natural Language Generation
Conference, 427–439 (2024).
76. Knollmeyer, S. et al. Benchmarking of Retrieval Augmented
Generation: A Comprehensive Systematic Literature Review on
Evaluation Dimensions, Evaluation Metrics and Datasets. Proc. 16th
Int. Jt. Conf. Knowl. Discov., Knowl. Eng. Knowl. Manag. (IC3K 2024)
3, 137–148 (2024).
77. Shapiro-Wilk test calculator: normality calculator, Q-Q plot. https://
www.statskingdom.com/shapiro-wilk-test-calculator.html.
78. Wilcoxon Signed Rank Test. https://stats.blue/Stats_Suite/wilcoxon_
signed_rank_test.html.
79. Statistics Kingdom. One sample proportion test. https://www.
statskingdom.com/111proportion_normal1.html.
80. Anthropic. Introducing Claude 3.5 Sonnet. https://www.anthropic.
com/news/claude-3-5-sonnet (2024).
81. Llama Team, AI @ Meta. The Llama 3 Herd of Models. arXiv
2407.21783; https://doi.org/10.48550/arXiv.2407.21783 (2024).
82. LlamaIndex. Build AI Knowledge Assistants over your enterprise data.
https://www.llamaindex.ai/ (2025).
83. Zhu, C. et al. AutoGen: An Automated Dynamic Model Generation
Framework for Recommender System. WSDM 2023 - Proceedings of
the 16th ACM International Conference on Web Search and Data
Mining, 598–606 (2023).
84. CrewAI. The Leading Multi-Agent Platform. https://www.crewai.com/
(2025).
85. LangGraph. Balance agent control with agency. https://www.
langchain.com/langgraph.
86. Yehudai, A. et al. Survey on Evaluation of LLM-based Agents. https://
arxiv.org/pdf/2503.16416 (2025).
87. Zhu, H. et al. AutoLibra: Agent metric induction from open-ended
human feedback. https://arxiv.org/pdf/2505.02820 (2025).
88. Yuksel, K. A., Castro Ferreira, T., Al-Badrashiny, M. & Sawaf, H. A
Multi-AI Agent System for Autonomous Optimization of Agentic AI
Solutions via Iterative Reﬁnement and LLM-Driven Feedback Loops.
Proceedings of the 1st Workshop for Research on Agent Language
Models (REALM 2025) 52–62 (2025).
89. Gabriel, A. G., Alameer, A., Shankar, A. & Jeyakumar, K. Advancing
agentic systems: dynamic task decomposition, tool integration and
evaluation using novel metrics and dataset. https://arxiv.org/pdf/
2410.22457 (2024).
Acknowledgements
No funding was received for this research.
Author contributions
H.L.G. and V.S. contributed equally to this work and drafted the manuscript.
G.C.K., D.T., L.K., M.S.L.O., H.L.G., and B.M.X.C. conceived the study idea
and conceptualised the model and evaluation strategy. B.M.X.C. and C.N.T.
co-developed the model and performed the evaluation. V.S. conducted the
statistical analyses and supplementary analyses. G.C.K. and L.K. provided
clinical context to the analyses and discussion and contributed to manu-script revision. G.C.K., D.T., M.S.L.O., L.K., and C.Z.T. contributed policy
insights and reviewed the analyses. A.W.A.T. and D.W.L.C. provided
resourcesandoverallsupervisionthroughoutthestudy.Allauthorsreviewed
and approved the ﬁnal manuscript.
Competing interests
The authors declare no competing interests.
Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41746-026-02514-8.
Correspondence and requests for materials should be addressed to
Han Leong Goh.
Reprints and permissions information is available at
http://www.nature.com/reprints
Publisher’s note Springer Nature remains neutral with regard to
jurisdictional claims in published maps and institutional afﬁliations.
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
11

---

<!-- Page 12 -->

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
https://doi.org/10.1038/s41746-026-02514-8
Article
npj Digital Medicine | (2026) 9:332 
12

---
