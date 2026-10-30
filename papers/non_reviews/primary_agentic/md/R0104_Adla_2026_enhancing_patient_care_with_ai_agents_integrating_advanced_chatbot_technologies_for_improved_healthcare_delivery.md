---
title: "Enhancing patient care with AI agents: integrating advanced chatbot technologies for improved healthcare delivery"
first_author: "Adla"
year: 2026
doi: "10.1186/s12911-026-03694-9"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0104_Adla_2026_enhancing_patient_care_with_ai_agents_integrating_advanced_chatbot_technologies_for_improved_healthcare_delivery.pdf"
total_pages: 27
---

# Enhancing patient care with AI agents: integrating advanced chatbot technologies for improved healthcare delivery

**Authors/First Author:** Adla  
**Year:** 2026  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1186/s12911-026-03694-9  
**Source PDF:** [R0104_Adla_2026_enhancing_patient_care_with_ai_agents_integrating_advanced_chatbot_technologies_for_improved_healthcare_delivery.pdf](../pdf/R0104_Adla_2026_enhancing_patient_care_with_ai_agents_integrating_advanced_chatbot_technologies_for_improved_healthcare_delivery.pdf)

---

<!-- Page 1 -->

RESEARCH
Open Access
BMC Medical Informatics 
and Decision Making
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
https://doi.org/10.1186/s12911-026-03694-9
Enhancing patient care with AI agents: 
integrating advanced chatbot technologies 
for improved healthcare delivery
Yasmine Abu Adla1* and Ahmad El Hajj1
​*​C​o​r​r​e​s​p​o​n​d​e​n​c​e​:​
Yasmine Abu Adla
yaa41@aub.edu.lb
1American University of Beirut (AUB), Beirut, Lebanon
© The Author(s) 2026. Open Access  This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, 
sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and 
the source, provide a link to the Creative Commons licence, and indicate if changes were made. The images or other third party material in this 
article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included 
in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will 
need to obtain permission directly from the copyright holder. To view a copy of this licence, visit ​h​t​t​p​:​/​/​c​r​e​a​t​i​v​e​c​o​m​m​o​n​s​.​o​r​g​/​l​i​c​e​n​s​e​s​/​b​y​/​4​.​0​/​.​
Abstract
The integration of artificial intelligence (AI) in healthcare presents significant opportunities to enhance patient 
care and streamline medical workflows. However, challenges related to accuracy, reliability, and accessibility 
continue to limit the widespread adoption of AI-driven medical assistants. To the best of our knowledge, this 
is the first study to integrate multiple advanced AI techniques into a unified system designed to provide real-time, context-aware medical insights while ensuring accuracy, engagement, and interpretability. This study aims 
to develop an AI-powered medical agent capable of assisting both patients and healthcare professionals by 
generating informed medical responses, automating healthcare-related tasks, and improving patient interaction 
through interactive and reliable assistance. The methods employed in this research include Retrieval-Augmented 
Generation (RAG) for contextualized medical responses, the Wikipedia API for real-time knowledge retrieval, and 
knowledge graphs for mapping symptoms to potential diseases. Additionally, a symptom checker tool enables 
preliminary diagnosis and personalized health recommendations using a prompt-based system. The system was 
evaluated through automated performance assessments and expert reviews. The results demonstrate that the 
knowledge graph tool achieved 95% accuracy in medical query responses, showcasing its reliability in symptom-disease mapping. Additionally, sentiment analysis of patient interactions reached 97% accuracy, reinforcing the 
system’s ability to understand and respond empathetically. The Wikipedia-based retrieval system maintained an 
average response time of 10 seconds, ensuring real-time applicability. Furthermore, 100 medical experts rated the 
AI agent’s responses 4.6 for comprehensiveness, 4.5 for engagement, and 4.5 for empathy and tone on a 5-point 
scale. These findings suggest that integrating advanced AI techniques enhances the accuracy, responsiveness, and 
contextual relevance of AI-driven medical agents. This scalable and reliable system presents a viable solution to 
reduce healthcare workload, enhance patient engagement, and democratize access to trusted medical information, 
reinforcing its potential as a transformative tool in modern healthcare.
Keywords  AI-driven medical chatbot, AI agents, Knowledge graphs, RAG, GPT-4o, Healthcare technology, Healthcare 
automation

---

<!-- Page 2 -->

Page 2 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
​Introduction
The rapid advancement of artificial intelligence has 
brought transformative changes across various indus­
tries, with healthcare being one of the most promising 
beneficiaries. AI technologies have the potential to revo­
lutionize patient care by providing innovative solutions 
that can alleviate the challenges faced by healthcare sys­
tems, such as workforce shortages, rising costs, and the 
need for continuous patient engagement Topol [1]. In 
this context, AI-driven chatbots, or AI agents, are emerg­
ing as vital tools capable of supporting both patients and 
healthcare professionals by automating routine tasks, 
enhancing communication, and facilitating access to 
medical information Joshi and Sharma [2].
Furthermore, recent studies have demonstrated the 
effectiveness of explainable AI in healthcare applications, 
enabling more interpretable decision-making processes 
for critical tasks such as lung cancer detection, breast 
cancer classification, and cardiac disease prediction [3, 
4, 5]. These advancements in AI-driven diagnostics and 
predictive modeling highlight the growing role of AI in 
enhancing medical accuracy, improving patient out­
comes, and supporting clinical decision-making Rasool 
et al. [6], Wani et al. [5].
AI chatbots have been deployed in healthcare for a 
range of purposes, including mental health support 
Miner et al. [7], Molli [8], Casu et al. [9], symptom check­
ing, and appointment scheduling Cao and Wang [10]. 
These applications demonstrate the potential of AI-driven tools to empower patients and streamline health­
care services. Moreover, studies have shown that AI 
chatbots can significantly reduce the burden on health­
care providers, allowing them to focus on more critical 
tasks that require human expertise Bates and Sheikh [11], 
Molli [8], Casu et al. [9].
Natural language processing (NLP) is a fundamental 
component of AI chatbots, enabling them to understand 
and respond to patient queries in a conversational man­
ner. Recent advancements in NLP, such as Retrieval-Aug­
mented Generation, have further improved the ability of 
AI agents to retrieve relevant information and provide 
accurate, context-sensitive responses Lewis et al. [12]. 
RAG integrates the strengths of information retrieval and 
natural language generation, making it a powerful tool 
for medical chatbots that require real-time access to vast 
amounts of health-related information.
In addition to RAG, knowledge graphs are being used 
to enhance the functionality of AI agents by mapping 
patient symptoms to potential diseases Hogan et al. [13]. 
Knowledge graphs provide a structured representation of 
medical knowledge, enabling AI agents to infer relation­
ships between symptoms, conditions, and treatments. 
This capability is particularly useful for developing 
sophisticated symptom checkers, which can offer users 
potential diagnoses and health advice based on their 
symptoms Zhou et al. [14].
Despite the advancements in AI-driven healthcare 
solutions, traditional healthcare chatbots face several 
critical limitations that hinder their effectiveness in real-world medical applications Fadhil and Schiavo [15], Xue 
et al. [16]. One major limitation is the lack of context 
awareness. Current systems often struggle with contex­
tual reasoning and dynamic information retrieval, leading 
to inaccurate and generic responses. Most conventional 
healthcare chatbots operate using rule-based or retrieval-based models, which lack the ability to understand user 
intent beyond pre-defined scenarios. This rigidity pre­
vents them from dynamically adjusting to complex medi­
cal cases that require deeper contextual reasoning.
Another significant shortcoming is their limited medi­
cal information synthesis. Regular chatbots struggle to 
integrate and synthesize diverse medical knowledge from 
multiple sources, such as research articles, patient histo­
ries, and real-time clinical updates. As a result, they fail 
to provide comprehensive, evidence-based recommenda­
tions, leading to oversimplified or inaccurate responses 
Laymouna et al. [17].
Additionally, many chatbots rely on static and pre­
defined knowledge bases. These fixed medical databases 
do not update dynamically with new treatments, evolv­
ing disease patterns, or emerging research. This restricts 
their ability to support real-time, data-driven decision-making for healthcare professionals and patients Fadhil 
and Schiavo [15].
Limited personalization is another drawback of tradi­
tional healthcare chatbots. They often deliver generic 
responses that do not take into account individual patient 
history, symptoms, or medical background. This lack 
of personalization reduces their ability to offer tailored 
guidance and impacts user trust in AI-assisted healthcare 
Seitz [18].
Furthermore, conventional chatbots suffer from a lack 
of interpretability and transparency. They typically do 
not explain how they arrive at their conclusions, making 
their responses opaque to both medical professionals and 
patients. This black-box nature raises concerns regarding 
trust, accuracy, and clinical reliability, preventing wide­
spread adoption in critical healthcare settings Kakolu and 
Faheem [19].
To address these limitations, we propose an AI-driven 
medical agent designed to enhance patient care and sup­
port healthcare professionals by integrating advanced AI 
techniques. This study specifically tackles the challenge 
of delivering accurate, context-aware healthcare advice 
by incorporating knowledge graphs and RAG to improve 
decision-making and real-time information retrieval. 
By leveraging these technologies, our system delivers 
dynamic, evidence-based insights, ensuring that medical

---

<!-- Page 3 -->

Page 3 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
responses remain contextually relevant and aligned with 
the latest advancements in healthcare.
A key component of our approach is RAG, which 
enables real-time information retrieval from updated 
medical sources, ensuring that responses are both accu­
rate and evidence-based. Additionally, the integration of 
knowledge graphs enhances structured, context-aware 
medical reasoning, allowing for more precise disease-symptom mapping and personalized recommendations 
tailored to individual patient needs.
Our AI agent also incorporates a symptom checker 
tool, which utilizes a prompt-based AI model to dynami­
cally evaluate patient inputs. By considering real-time 
contextual information, this tool enhances the accuracy 
of preliminary diagnoses and health advice, offering users 
a more responsive and intelligent healthcare assistant.
By integrating these state-of-the-art techniques, our 
AI agent surpasses traditional chatbots by dynamically 
adapting to real-time medical advancements, providing 
context-aware insights, and ensuring transparency in AI-driven decision-making. This advancement bridges the 
gap between automation and trustworthy AI-assisted 
healthcare, offering a scalable, adaptive, and reliable solu­
tion for modern medical applications.
To ensure robustness, reliability, and contextual rel­
evance, our AI agent undergoes comprehensive evalu­
ation, incorporating both automated performance 
assessments and expert human reviews. Through these 
rigorous validation methods, the system is designed 
to deliver accurate, engaging, and medically sound 
responses. Ultimately, this study demonstrates the poten­
tial of AI-driven medical agents to enhance patient care, 
streamline medical consultations, foster patient engage­
ment, and contribute to better health outcomes while 
reducing the workload on healthcare professionals.
Contributions
This paper presents a novel AI medical agent that inte­
grates knowledge graphs for contextual understanding 
and RAG for real-time data retrieval. The key contribu­
tions of this research are as follows:
 	•
Development of an AI-Powered Medical 
Assistant: This research introduces an AI-driven 
medical chatbot capable of providing real-time, 
personalized, and contextually relevant healthcare 
advice, surpassing traditional medical chatbots in 
diagnostic accuracy and user engagement.
 	•
Integration of Knowledge Graphs and RAG for 
Enhanced Query Handling: The chatbot employs 
a knowledge graph to map relationships between 
diseases, symptoms, and treatments, enabling 
comprehensive and accurate medical responses. The 
incorporation of RAG allows for real-time retrieval 
of updated medical knowledge, ensuring accurate 
and relevant healthcare information.
 	•
Implementation of a Symptom Checker for 
Preliminary Diagnosis: The system includes an 
advanced prompt-based AI model that enables 
preliminary diagnosis and health recommendations, 
enhancing the chatbot’s ability to guide users in 
medical decision-making.
 	•
High Accuracy in Medical Query Responses: The 
knowledge graph-powered chatbot demonstrated 
a 95% accuracy rate in handling healthcare-related 
queries, improving reliability and precision in 
AI-assisted diagnostics.
 	•
Sentiment Analysis for User Engagement: Patient 
interaction analysis achieved a 97% accuracy rate 
in sentiment detection, ensuring empathetic and 
contextually appropriate responses to improve user 
experience and trust.
 	•
Real-Time Medical Knowledge Retrieval: The 
Wikipedia-based retrieval system maintained an 
average response time of 10 seconds, demonstrating 
its capability for real-time applicability in medical 
consultations.
 	•
Personalized Healthcare Recommendations: The 
chatbot utilizes user-specific historical data and 
preferences to generate tailored healthcare advice, 
improving patient satisfaction and engagement.
 	•
Advanced Healthcare Facility Recommendation 
System: A recommendation system leveraging RAG 
and patient reviews guides users in selecting optimal 
healthcare facilities based on quality, proximity, and 
patient-reported experiences.
 	•
Comprehensive System Architecture for 
AI-Driven Healthcare: The proposed system 
integrates Wikipedia API, knowledge graphs, 
symptom checkers, and intelligent query processing, 
providing a scalable and adaptable architecture for 
AI medical assistants.
 	•
Error Handling for Enhanced Reliability: A 
fallback mechanism ensures responses are always 
provided, even when user queries are incomplete or 
ambiguous, enhancing system robustness in real-world applications.
These contributions demonstrate the potential of our 
AI-driven medical chatbot to transform patient care 
by providing accurate, contextually relevant informa­
tion, fostering patient engagement, and supporting 
healthcare professionals in decision-making. Our com­
prehensive integration of state-of-the-art AI technolo­
gies offers a valuable tool for improving the quality of 
healthcare delivery and democratizing access to medical 
information.

---

<!-- Page 4 -->

Page 4 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
Large language models for healthcare
Recent studies have explored a variety of LLM applica­
tions in healthcare, such as medical question-answering, 
clinical decision support, and patient interaction. For 
example, the MedPaLM2 model has been found to out­
perform previous versions in medical question answer­
ing, achieving significantly higher accuracy in practical 
applications Karabacak and Margetis [22], Wu et al. [23]. 
ChatGPT and related LLMs have also been utilized for 
document generation in electronic medical records and 
have been proposed for use in clinical decision-making 
contexts Chen et al. [24], Haemmerli et al. [25]. Zhou 
et al. highlighted the development and use of an LLM 
specifically aimed at providing clinical guidance in diag­
nostic settings Zhou et al. [26]. The recent ClinicBench 
framework further evaluated the clinical capabilities of 
LLMs, emphasizing their role in improving clinical prob­
lem-solving tasks, including treatment recommendations 
and patient education Li et al. [27].
Additionally, several recent reviews have highlighted 
the critical importance of addressing biases and hallu­
cinations in LLMs, which are challenges that need to be 
resolved for more trustworthy healthcare applications. 
For example, a comprehensive review by Zhao et al. pro­
vides insights into debiasing techniques and solutions for 
hallucinations in LLM-generated content Zhao et al. [28]. 
This helps to ensure that healthcare systems employing 
LLMs maintain accuracy and fairness.
Recent studies have also highlighted the growing use 
of AI in pharmaceutical research and diagnostics. AI 
has become instrumental in accelerating drug discovery 
and improving disease diagnosis accuracy using various 
AI techniques such as machine learning and deep learn­
ing Ma et al. [29], Owasis and Nithya [30]. In addition, 
systematic literature reviews have provided extensive 
insights into the use of AI for disease diagnostics and 
impact assessments in healthcare, highlighting the poten­
tial and challenges involved in leveraging AI technologies 
for clinical decision support Hassanzadeh and Atyabi 
[31], Owasis and Nithya [30].
Another key technology used in medical chatbots 
is RAG, which combines the strengths of information 
retrieval and text generation. In healthcare contexts, 
RAG models allow chatbots to provide responses that are 
not only coherent but also grounded in reliable medical 
knowledge. By retrieving relevant documents from large 
corpora and generating responses based on this retrieved 
content, RAG-enhanced chatbots can deliver more accu­
rate and informative responses compared to traditional 
generative models. This ensures that the information 
provided to users is of high quality, evidence-based, and 
reflective of the latest medical knowledge Perception and 
PRIME [32], Wang et al. [33].
The remainder of this paper is structured as follows: 
Sect. 2 presents a review of related work, highlighting 
recent advancements in the use of AI chatbots in health­
care, including applications in mental health support, 
symptom checking, and appointment scheduling. Section 
3 details the methodology, including the design and inte­
gration of advanced AI components such as the Wikipe­
dia API, RAG, and knowledge graphs. Section 4 focuses 
on enhancing GPT for healthcare interactions by outlin­
ing the fine-tuning process and evaluating the model’s 
performance. Section 5 describes how the AI medical 
agent is empowered through various tools, including a 
symptom checker and real-time information retrieval 
mechanisms. Section 6 introduces the comprehensive 
system architecture, explaining how different compo­
nents interact to provide accurate and context-aware 
responses. Section 7 presents the results and discus­
sion, evaluating the system’s effectiveness and detailing 
insights from various test scenarios. Finally, Sect. 8 pro­
vides the conclusion and discusses potential future work.
Related work
Medical chatbots and AI integration
The rapid advancement of AI technologies has revolu­
tionized various sectors, including healthcare. Among 
these innovations, medical chatbots have emerged as 
transformative tools with the potential to significantly 
enhance patient care and support medical profession­
als. Medical chatbots leverage AI to simulate human-like interactions, offering patients immediate assistance 
and providing healthcare professionals with support in 
routine tasks. These AI-driven agents hold promise for 
reducing healthcare costs, improving patient engage­
ment, and delivering consistent medical information to 
patients.
Medical chatbots integrate a range of advanced AI 
components, including knowledge graphs, RAG, logi­
cal inference, and fine-tuned conversational models. 
Knowledge graphs are particularly powerful for struc­
turing and interrelating medical information, enabling 
chatbots to understand complex relationships between 
diseases, symptoms, treatments, and medications. By 
utilizing established medical databases, such as Unified 
Medical Language System (UMLS) Clinfowiki [20] and 
Systematized Nomenclature of Medicine Clinical Terms 
(SNOMED CT) National Library of Medicine [21], 
knowledge graphs create a structured framework that 
significantly enhances a chatbot’s diagnostic accuracy 
and reliability. This structured approach has been shown 
to be highly beneficial, particularly in handling intri­
cate medical scenarios where accurate and contextually 
relevant information is crucial for effective healthcare 
outcomes.

---

<!-- Page 5 -->

Page 5 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
Logical inference also plays a critical role in advancing 
the capabilities of medical chatbots. By integrating infer­
ence mechanisms, chatbots can reason about medical 
information and draw conclusions based on the avail­
able evidence, thereby handling more complex diagnos­
tic queries and providing personalized treatment advice. 
This enhances the chatbot’s functionality in offering com­
prehensive clinical decision support Longo et al. [34], 
Schulte [35]. Additionally, the use of fine-tuned conver­
sational models, trained on extensive medical datasets, 
has allowed for the development of more sophisticated 
agents capable of nuanced, context-aware interactions. 
These models enhance the chatbot’s ability to understand 
specific medical inquiries and respond in a way that 
fosters meaningful patient engagement, a key factor in 
improving healthcare experiences.
Several studies have also discussed the role of conver­
sational AI models like MOSS and ChatGPT in trans­
forming healthcare interactions. These models can 
understand and generate responses to diverse healthcare 
queries, effectively supporting both patients and health­
care professionals. The MOSS open conversational LLM, 
for example, is designed to facilitate multi-turn conversa­
tions and has shown promise in healthcare contexts Zeng 
et al. [36]. Similarly, a comprehensive study on ChatGPT 
discusses its role in enhancing user engagement and 
providing a reliable conversational partner in healthcare 
Cheyer et al. [37].
Robots and autonomous agents are increasingly play­
ing critical roles in healthcare, from surgical assistance 
to rehabilitation and autonomous diagnostics. Surgical 
robots, such as the da Vinci Surgical System, are widely 
used to perform minimally invasive surgeries, while reha­
bilitation robots like Lokomat and HAL are used to assist 
in patient rehabilitation Troiano and Nolan [38]. Auton­
omous agents have also been leveraged in multi-agent 
systems to coordinate healthcare activities, optimize 
resource allocation, and improve overall care efficiency 
Kerkmann and Rothe [39].
Challenges in AI-driven healthcare chatbots
Despite these advancements, several challenges remain 
that must be addressed to fully harness the potential of 
medical chatbots. Ensuring the accuracy and reliability 
of chatbot-generated medical advice is paramount. This 
necessitates rigorous validation, ongoing updates to the 
underlying medical knowledge, and adherence to strict 
ethical guidelines. Data privacy, ethical considerations, 
and regulatory compliance also present significant barri­
ers to the widespread adoption of these technologies in 
healthcare settings Meyer et al. [40], Milano et al. [41], 
Raza et al. [42], Zhou et al. [43, 44], Zeng et al. [45]. 
Moreover, the personalization of medical advice remains 
limited, with many existing chatbots providing general 
information without considering individual user prefer­
ences or specific circumstances. Personalized advice is 
particularly important in cases where patient history and 
context are critical for delivering reliable recommenda­
tions. Addressing these limitations requires the inte­
gration of more sophisticated algorithms and adaptive 
learning techniques, allowing chatbots to tailor responses 
more closely to individual patient needs Chow et al. [46], 
Sarraju et al. [44].
As summarized in Table 1, existing studies largely con­
centrate on preliminary diagnostic support and enhanc­
ing patient engagement through basic interaction. 
Current systems are primarily based on simple informa­
tion retrieval techniques, which significantly limit their 
decision-making capabilities. These systems lack the abil­
ity to synthesize information from multiple sources to 
derive actionable insights, primarily due to the absence of 
integrated inference mechanisms and advanced knowl­
edge frameworks.
A critical limitation of current AI-driven medical chat­
bots is their inability to process and correlate multimodal 
medical data, such as electronic health records (EHRs), 
real-time wearable sensor data, lab results, and historical 
patient information. Most existing systems rely on pre-defined rule-based approaches or static databases, failing 
to dynamically adapt recommendations based on a holis­
tic view of the patient’s condition. This results in generic, 
one-size-fits-all responses that do not capture individual­
ized health contexts or evolving medical conditions over 
time.
Furthermore, the lack of a robust knowledge graph 
means that relationships between different medical 
entities—such as symptoms, diseases, treatments, and 
patient-specific attributes—are not effectively captured. 
Traditional knowledge graphs used in healthcare chat­
bots are often manually curated, making them prone to 
outdated information and missing critical relationships. 
These limitations restrict chatbots from performing con­
text-aware reasoning, an essential capability for complex 
decision-making in clinical applications.
Additionally, existing models fail to incorporate causal 
inference and reasoning-based decision support, which 
are crucial for predicting disease progression, identify­
ing potential complications, and tailoring personalized 
treatment recommendations. Without these capabilities, 
chatbots cannot weigh multiple patient-specific factors 
to recommend contextually relevant, evidence-based 
interventions. The absence of these advanced inference 
mechanisms significantly reduces the chatbot’s reliability 
in real-world medical decision-making scenarios.
Another major gap is the inability of current chatbots 
to integrate real-time, continuously evolving medical 
knowledge. Given the rapid advancements in medicine, 
treatment protocols and best practices frequently change.

---

<!-- Page 6 -->

Page 6 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
However, most AI-driven medical chatbots rely on pre-trained models or static knowledge bases, limiting their 
ability to dynamically update responses based on the lat­
est clinical guidelines, ongoing medical trials, and emerg­
ing research findings. This constraint poses a significant 
challenge in critical care applications, where up-to-date 
medical knowledge can be a determining factor in patient 
outcomes.
Moreover, existing healthcare chatbots often lack adap­
tive learning mechanisms, meaning they do not improve 
over time based on user interactions. Unlike human 
clinicians who refine their expertise through experi­
ence, chatbots fail to learn from past cases, patient feed­
back, or real-world medical trends, leading to repetitive 
errors and suboptimal recommendations. Incorporating 
continuous learning and reinforcement learning tech­
niques could enhance chatbot reliability and enable per­
sonalized, evolving healthcare interactions.
Addressing these limitations requires a paradigm shift 
in chatbot architecture, moving beyond simple retrieval-based models to integrated AI frameworks that combine 
real-time data processing, knowledge graphs, causal 
reasoning, and adaptive learning techniques. Future 
advancements should focus on multi-agent AI systems, 
where specialized AI components collaboratively ana­
lyze patient data, retrieve relevant knowledge, and gener­
ate informed medical recommendations. Without these 
improvements, AI-driven healthcare chatbots will remain 
limited in scope, accuracy, and practical usability in clini­
cal environments.
Table 1  Comparison of existing and proposed medical chatbot studies
Aspect
Existing Studies
Proposed Study
Addressed Gap
Functionality 
Scope
Focus on preliminary diagnoses and basic 
patient engagement, providing generic 
information with limited data integration 
and computational capabilities Safi et al. [47], 
Chen et al. [24], Haemmerli et al. [25], Karaba­
cak and Margetis [22], Wu et al. [23].
Expands functionality by integrating multiple 
data sources, including real-time data, and utiliz­
ing advanced inference mechanisms to gener­
ate personalized and actionable healthcare 
insights and recommendations Kerkmann and 
Rothe [39], Owasis and Nithya [30], Li et al. [27].
Overcomes the limitation of 
basic engagement by incorporat­
ing decision-making capabilities, 
leveraging diverse data sources, 
and providing holistic insights for 
better healthcare navigation and 
treatment options.
Technology 
Integration
Utilize isolated components, such as knowl­
edge graphs, RAG, and fine-tuned models, 
but lack comprehensive integration, limiting 
their ability to generate complex, context-aware responses. They struggle to incorpo­
rate external data effectively Li et al. [48], Ma 
et al. [29], Zhao et al. [28].
Integrates advanced technologies, such as 
knowledge graphs, RAG, logical inference, and 
fine-tuned conversational models, into a unified 
framework. This allows to infer complex relation­
ships and dynamically update its responses 
based on new information Kerkmann and Rothe 
[39], Perception and PRIME (2024), Wang et al. 
[33].
Addresses the lack of integration 
by creating a unified, context-aware AI system capable of ad­
vanced reasoning and complex 
decision-making processes for 
improved responses.
Personalization
Rule-based and constrained by limited 
training data. Responses are static, using 
predefined decision trees that fail to adapt 
to the variability of individual patient needs 
and preferences, resulting in generic and 
less impactful interactions Chow et al. [46], 
Sarraju et al. [44].
Incorporates adaptive learning techniques, 
enabling personalization based on user-specific 
data, such as preferences, historical interac­
tions, and real-time feedback. This ensures more 
relevant and effective healthcare interactions 
Hassanzadeh and Atyabi [31], Milano et al. [41], 
Raza et al. [42].
Overcomes static personaliza­
tion by using adaptive models 
that continuously learn from 
interactions, leading to improved 
responsiveness and tailored care 
for patients.
Data Sources
Rely on structured, static datasets, which 
limits adaptability and prevents the use of 
patient-generated data or feedback loops. 
Information provided may be outdated or 
irrelevant to the user’s specific context Ma et 
al. [29], Newbury et al. [49].
Leverages a broader range of data sources, 
including user-generated content, reviews, and 
real-time patient feedback, which allows for 
more dynamic, context-aware responses based 
on the latest information Abd-Alrazaq et al. [50], 
Macdonald et al. [51].
Enhances adaptability and 
relevance by integrating both 
structured and unstructured 
data, including real-time inputs, 
thereby improving the quality 
and accuracy of advice provided.
Clinical Decision 
Support
Simple information retrieval with basic guid­
ance, lacking logical inference capabilities. 
This limits their ability to provide nuanced 
clinical recommendations tailored to specific 
patient scenarios Cheyer et al. [37], Hassanza­
deh and Atyabi [31], Wang et al. [33].
Incorporates logical inference to analyze patient 
data, infer medical conditions, and recommend 
personalized treatment plans. It integrates clini­
cal guidelines and patient data for compre­
hensive decision support in complex scenarios 
Longo et al. [34], Owasis and Nithya [30], Schulte 
[35].
Provides enhanced decision 
support by using logical infer­
ence and advanced reasoning, 
enabling the system to offer 
sophisticated, personalized 
recommendations based on a 
complete patient profile.
User Interaction
Basic conversational interactions with 
limited memory of past interactions and no 
capability for multi-turn dialogue, resulting in 
disjointed and repetitive conversations that 
negatively impact patient engagement Safi 
et al. [47], Troiano and Nolan [38].
Enhanced conversational models that retain 
and utilize the context of previous interactions, 
ensuring coherent, relevant, and context-aware 
responses Cheyer et al. [37], Zeng et al. [36].
Addresses context retention limi­
tations by employing advanced 
memory mechanisms, providing 
a seamless user experience, and 
fostering continuous and coher­
ent interactions that maintain 
engagement and trust.

---

<!-- Page 7 -->

Page 7 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
Therefore, the proposed study aims to significantly 
extend the capabilities of medical chatbots by integrat­
ing advanced decision-making features and delivering 
actionable healthcare advice. By incorporating cutting-edge technologies such as knowledge graphs, RAG, logi­
cal inference, and fine-tuned conversational models, this 
approach is designed to offer a more holistic and sophis­
ticated range of diagnostic and advisory services.
The use of knowledge graphs is central to enhancing 
the chatbot’s reasoning capabilities. Knowledge graphs 
provide a structured representation of medical infor­
mation, capturing complex interrelationships between 
diseases, treatments, symptoms, and medications. How­
ever, a significant limitation of knowledge graphs is 
their inherent incompleteness and biases, affecting their 
utility in critical applications like healthcare Zeng et al. 
[52]. By using established ontologies, such as the UMLS 
or SNOMED CT, the chatbot can create a rich seman­
tic context that significantly enhances its diagnostic 
accuracy. The combination of knowledge graphs with 
RAG enables the chatbot to leverage both structured 
knowledge and unstructured information from large 
medical corpora, providing responses that are both evi­
dence-based and context-specific. However, challenges 
like redundant content retrieval and issues with seman­
tic integrity in fine-grained retrieval units are notable 
drawbacks of using RAG in complex systems Gao and 
Smith [53]. Additionally, constructing reliable healthcare 
knowledge graphs requires effective entity extraction 
and relation linking, ensuring semantic accuracy across 
diverse medical domains Abu-Salih et al. [54].
Additionally, to the best of our knowledge, this is the 
first time a mix of AI agents has been integrated in such 
a manner to address different specialized aspects of 
healthcare comprehensively. The proposed system inte­
grates a mixture of AI agents, each specialized in a dif­
ferent aspect of healthcare. For example, one agent may 
focus on analyzing patient-specific medical history, while 
another handles real-time retrieval of medical literature, 
and yet another performs logical inference based on clin­
ical guidelines. This multi-agent approach enables paral­
lel processing and specialization, thereby increasing the 
efficiency and reliability of the chatbot’s responses. Each 
agent contributes its specialized knowledge, which is 
then combined to generate a holistic and comprehensive 
recommendation for the user. This framework is instru­
mental in breaking down complex medical problems into 
smaller, more manageable components, each handled by 
an expert agent, and then aggregating these insights for a 
well-rounded decision.
Dynamic querying plays a crucial role in ensuring that 
the chatbot’s responses are current and accurate. Unlike 
static systems that rely on pre-existing datasets that may 
become outdated, dynamic querying allows the proposed 
system to access real-time information. This means the 
chatbot can retrieve the latest medical guidelines, newly 
published research, and even patient-generated data, 
such as wearable device metrics, ensuring that the advice 
provided is always up-to-date and relevant. For instance, 
the chatbot can perform dynamic queries against clini­
cal trial databases to determine the most recent treat­
ment protocols for a specific condition. By dynamically 
querying both structured and unstructured data sources, 
the chatbot maintains a high level of adaptability and 
accuracy.
Moreover, by leveraging a knowledge graph combined 
with logical inference, the proposed system is capable of 
advanced contextual reasoning. For instance, when pre­
sented with a patient’s symptoms and medical history, 
the chatbot can navigate the graph to identify possible 
comorbidities and recommend a customized treatment 
plan. This capability significantly outperforms traditional 
retrieval-based systems that often fail to consider the 
broader medical context, such as overlapping symptoms 
and interactions between concurrent treatments.
The integration of these advanced tools—knowledge 
graphs, RAG, logical inference, and a mixture of special­
ized AI agents—provides a comprehensive and dynamic 
decision-support environment. The proposed system 
is not only capable of responding to user queries but 
can also proactively guide patients through decision 
pathways, recommend next steps, and ensure follow-up actions are personalized and evidence-based. These 
enhancements have the potential to greatly improve both 
the quality of care and the level of patient engagement, 
ultimately leading to more accurate diagnoses and better 
health outcomes.
Comparative analysis of existing medical chatbots
The landscape of AI-driven healthcare chatbots has seen 
significant advancements, with various systems offer­
ing specialized functionalities. However, these solutions 
often exhibit limitations in their technology, data integra­
tion, and overall aims. As shown in Table 2, we compare 
the key differences in technology, data integration, and 
aims between our proposed solution and other AI-driven 
healthcare chatbots.
By examining these key factors, it becomes evident how 
our approach addresses gaps in the current technologies 
and offers a more robust, dynamic, and context-aware 
solution. The current state-of-the-art AI-driven health­
care chatbots like MedPaLM and Ada Heath primarily 
rely on LLMs to generate medical responses Jungmann 
et al. [56], Singhal et al. [55]. MedPaLM, developed by 
Google and DeepMind, leverages LLMs trained on vast 
medical literature. While it offers detailed medical infor­
mation, its dependence on pre-trained databases lim­
its its capacity to provide real-time responses or adapt

---

<!-- Page 8 -->

Page 8 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
to new medical knowledge. Similarly,Ada Health uses 
a bounded LLM focused on accuracy through peer-reviewed medical journals, but it lacks the ability to 
interact dynamically with user-specific medical contexts 
or perform real-time knowledge retrieval.
In contrast, our chatbot incorporates RAG in combi­
nation with knowledge graphs to generate context-aware 
medical responses. This integration of real-time knowl­
edge retrieval using the Wikipedia API ensures that the 
system is constantly updated with the latest information, 
allowing it to respond accurately to user queries. Further­
more, unlike other chatbots that rely heavily on proba­
bilistic reasoning, our solution uses knowledge graphs 
to map symptoms to potential diseases with higher 
precision, facilitating more personalized and accurate 
assessments.
Most existing chatbots, such as Ada Health and Baby­
lon Health, leverage curated medical knowledge bases or 
user interactions to assess symptoms and provide diag­
noses. Ada Health, for instance, uses a curated knowl­
edge base developed over a decade, and Babylon Health 
combines conversational AI with medical guidelines for 
virtual consultations and symptom checking. However, 
these systems often rely on static databases or narrow 
functionality, such as symptom-based assessments or 
administrative tasks, limiting their ability to adapt to new 
conditions or provide holistic healthcare support.
Our chatbot, on the other hand, integrates a variety 
of data sources, including real-time knowledge retrieval 
systems (e.g., Wikipedia API), knowledge graphs, and 
a symptom checker tool that assists in both diagnosis 
and personalized health recommendations. The combi­
nation of these data sources enables our chatbot to not 
only respond to medical queries but also to provide pre­
liminary diagnoses based on user-reported symptoms, 
offering a more comprehensive and dynamic healthcare 
experience.
The aims of existing healthcare chatbots vary, with 
some focusing on reducing administrative workload (e.g., 
Abridge automates clinical documentation) and others 
on enhancing patient engagement or providing symp­
tom assessments (e.g., Ada Health and Babylon Health). 
While these systems address specific needs, they are 
limited in scope and functionality. Abridge, for example, 
focuses on automating documentation and does not pro­
vide real-time diagnostic support or interactive engage­
ment with users.
In contrast, our chatbot aims to reduce healthcare 
workload, enhance patient engagement, and democra­
tize access to reliable medical information. By leveraging 
Table 2  Comparison of AI-Driven healthcare chatbots
Chatbot
Data Source
Technology 
Used
Functionality
Aim
Data Integration
Technical Details
MedPaLM 
(Singhal et 
al. [55])
Large corpus of 
medical literature 
and clinical data.
LLMs developed 
by Google and 
DeepMind.
Provides medical 
information and an­
swers health-related 
questions.
Offer accurate 
medical responses 
and assist in patient 
education.
Integrates with medical 
databases and knowl­
edge bases for up-to-date 
information.
Advanced NLP tech­
niques to under­
stand and generate 
human-like text.
Ada Health 
(Jungmann 
et al. [56])
Curated medical 
knowledge base 
developed over 
10 years.
Probabilistic 
reasoning and AI 
algorithms.
Assesses user symp­
toms and provides 
possible diagnoses.
Help users under­
stand their symptoms 
and suggest potential 
conditions.
Integrates with electronic 
health records and health 
systems for personalized 
assessments.
Combines proba­
bilistic reasoning 
with a medical 
knowledge base.
Abridge 
(Konam and 
Rao [57])
Patient-clinician 
conversations.
AI to auto­
mate clinical 
documentation.
Transcribes and 
summarizes medical 
conversations for 
clinicians.
Reduce administra­
tive burdens on 
healthcare providers.
Integrates with 
healthcare systems to 
streamline documenta­
tion processes.
Focuses on speech 
recognition and 
NLP to accurately 
capture medical 
dialogues.
Babylon 
Health 
(Schulz et al. 
[58])
Curated medical 
knowledge, 
patient history, 
and self-reported 
data.
AI algorithms, 
symptom 
checker, virtual 
consultations.
Provides medical 
consultations based 
on personal data and 
medical history.
Offer quick medical 
advice and virtual 
consultations.
Integrates with personal 
medical data, EHRs, and 
medical knowledge.
AI to interpret symp­
toms, offer diag­
noses, and assist in 
virtual consultations.
OneRemis­
sion (On­
eRemission 
[59])
Cancer patient 
data, health 
reports, medical 
history.
AI, sentiment 
analysis, and 
health data 
interpretation.
Provides information, 
support, and emo­
tional engagement to 
cancer patients.
Provide personal­
ized support and 
guidance to cancer 
patients.
Integrates with patient 
data and medical reports 
for personalized insights.
Uses senti­
ment analysis to 
enhance emo­
tional support and 
decision-making.
Our Chatbot
Wikipedia API, 
Knowledge 
Graphs, RAG.
RAG, Knowledge 
Graphs, Symp­
tom Checker 
tool.
Assists patients and 
healthcare profes­
sionals by providing 
medical responses 
and improving 
engagement.
Reduce healthcare 
workload, enhance 
patient engagement, 
and democratize 
access to reliable 
medical information.
Integrates with real-time 
knowledge retrieval sys­
tems, Knowledge Graphs, 
and Symptom Checkers.
Advanced NLP 
techniques, RAG, 
to ensure accurate, 
context-aware 
responses.

---

<!-- Page 9 -->

Page 9 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
advanced NLP techniques and combining them with 
real-time data sources, context-aware symptom analy­
sis, and interactive health recommendations, our chat­
bot offers a more sophisticated and scalable solution for 
modern healthcare needs. Additionally, the integration 
of symptom checkers and knowledge graphs enables our 
chatbot to deliver high accuracy in disease mapping, a 
critical advantage over systems relying solely on probabi­
listic reasoning or static knowledge bases.
Methodology
The methodology employed in this study follows a struc­
tured workflow designed to ensure a seamless integra­
tion of various AI components, from data preprocessing 
to the final implementation of the user interface. The 
comprehensive workflow begins with data collection 
and preprocessing, ensuring that datasets are cleaned 
and normalized to enhance the performance of the chat­
bot model. The subsequent stages involve the training 
and fine-tuning of the model, incorporating advanced 
AI techniques, such as RAG and knowledge graphs, to 
enrich the chatbot’s capabilities. Finally, the model is 
integrated into a user-friendly interface that allows end-users to interact with the chatbot effectively.
The flowchart in Figure 1 illustrates the key stages of 
this workflow, highlighting critical milestones and deci­
sion points, including data processing, model training, 
evaluation, and system deployment. Each phase was 
meticulously designed to improve the chatbot’s diagnos­
tic and advisory capabilities, ultimately contributing to 
a better healthcare experience for users. The structured 
approach enabled us to manage the complexity of inte­
grating multiple AI technologies while maintaining the 
robustness and reliability of the system.
Dataset Description
To enhance the functionality and performance of our 
medical chatbot, several datasets were utilized, each 
serving a distinct purpose. These datasets enabled the 
development of a robust system capable of delivering 
informed, personalized, and contextually relevant medi­
cal advice to users. Table 3 provides a summary of the 
datasets, highlighting their characteristics and contribu­
tions to the study.
Ensuring data security and privacy compliance
The integration of sensitive health data within our AI sys­
tem necessitates stringent security measures to ensure 
data protection and compliance with regulatory stan­
dards, such HIPAA Hash et al. [62]. To achieve this, we 
have implemented a multi-layered security approach 
that safeguards patient information from unauthorized 
access, data breaches, and privacy violations.
1	 Data Encryption: All data is encrypted both at rest 
and in transit using industry-standard encryption 
Table 3  Summary of datasets used in the study
Dataset
Description
Purpose
Hospital 
Reviews 
Dataset
Contains 1,005 records with 
attributes such as review ID, visit 
ID, review text, physician name, 
hospital name, and patient name. 
Focuses on evaluating patient 
experiences, including quality of 
care, facilities, and staff.
Utilized in the RAG 
model to pro­
vide contextually 
relevant responses 
based on real pa­
tient feedback.
MTS-Dialog 
Dataset
Composed of training (1,201 en­
tries), validation (100 entries), and 
testing (200 entries) subsets. Each 
entry includes demographics 
(e.g., age, ethnicity) and dialogues 
representing doctor-patient 
interactions.
Fine-tuned the 
model to generate 
accurate, context-aware responses, fa­
cilitating meaningful 
medical interactions 
Abachaa [60].
Disease 
Symptoms 
and Patient 
Profile 
Dataset
Contains 349 cases linking 
diseases, symptoms (e.g., fever, 
cough, fatigue), and patient 
demographics, along with unique 
patient identifiers for individual 
tracking.
Used to construct a 
knowledge graph, 
facilitating predictive 
healthcare analytics 
and enhancing di­
agnostic capabilities 
Anonymous [61].
Fig. 1  Detailed workflow of the project: From data preprocessing to user interface implementation

---

<!-- Page 10 -->

Page 10 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
protocols, ensuring that unauthorized entities cannot 
access or manipulate sensitive information.
2	 Strict Access Control: We employ role-based access 
controls and multi-factor authentication to limit 
system access to only authorized personnel. This 
minimizes potential exposure to confidential patient 
data.
3	 Anonymization and De-Identification: Whenever 
possible, personally identifiable information is 
removed or anonymized before being processed by 
the AI system. This approach reduces risks associated 
with data re-identification and ensures compliance 
with privacy laws.
4	 Secure Storage and Data Transfer: The system is 
hosted on GDPR-compliant and HIPAA-certified 
cloud infrastructure, ensuring that data storage and 
transfers meet the highest security standards. Regular 
security audits and penetration testing are conducted 
to identify and mitigate vulnerabilities.
5	 Audit Logs and Real-Time Monitoring: Continuous 
logging and monitoring mechanisms are in place 
to track system activity. These logs help detect 
unauthorized access attempts and potential security 
threats, enabling rapid response to mitigate risks.
6	 Compliance and Training: Team members involved 
in handling sensitive data undergo regular training 
on best practices for data privacy, security protocols, 
and compliance requirements. This ensures that the 
system maintains high-security standards across all 
operational levels.
Dataset pre-processing
Effective data preprocessing is critical to ensure the data­
sets are clean, consistent, and ready for model training, 
particularly in enhancing the Large Language Model 
(LLM) for medical dialogues. The following preprocess­
ing steps were undertaken:
Data Cleansing: Initially, all unique characters in the 
datasets were identified to detect and remove anomalies, 
such as non-standard symbols and unexpected charac­
ters. This step ensured the integrity and quality of the 
text data, minimizing any potential interference during 
the training phase.
Normalization: The dialogue texts underwent nor­
malization by removing unnecessary tabs, new lines, and 
carriage returns, thereby maintaining a consistent format 
throughout. Dialogue roles (e.g., “Patient” and “Doctor”) 
were identified, corrected for inconsistencies, and stan­
dardized to facilitate accurate mapping and analysis of 
the doctor-patient interactions.
Dataset Conversion: Finally, the preprocessed dia­
logues were converted into a JSON format suitable for 
model training. Each conversation was structured to 
include a base system prompt, followed by individual 
messages from the patient and doctor. This conversion 
prepared the dataset for fine-tuning a variant of the GPT 
model, allowing it to effectively understand and replicate 
medical dialogues.
Enhancing GPT for healthcare interactions
Fine-tuning a pre-trained language model for a specific 
domain is crucial for enhancing its contextual relevance, 
accuracy, and overall interaction quality. In this study, the 
primary goal of fine-tuning was to refine the chatbot’s 
contextual understanding, natural language generation, 
and the incorporation of medical domain knowledge.
To achieve this, the MTS-Dialog dataset was employed 
to train the model on realistic medical dialogues Abachaa 
[60]. This dataset provided the necessary domain-specific 
information to address several key challenges, such as 
accurately understanding medical contexts, generating 
coherent and fluent responses, and ensuring precise use 
of medical terminology. This targeted approach ensured 
the chatbot could generate reliable and contextually 
appropriate responses tailored to healthcare interactions.
The fine-tuning process consisted of data preprocess­
ing, model training, and evaluation. We selected the 
gpt-3.5-turbo-0125 model for fine-tuning due 
to its extensive training capacity and context length of 
16,385 tokens, which were well-suited to the study’s 
requirements. Although newer models with longer con­
text capabilities became available during development, 
the decision to proceed with gpt-3.5-turbo-0125 
ensured stability and alignment with the study timeline. 
The training configuration involved 1,506,135 training 
tokens, 5 epochs, a batch size of 16, and a learning rate 
multiplier of 2.
In addition to these configuration choices, we also set 
several important model parameters. The temperature 
was set to 1.0, which balances randomness and coher­
ence in responses. Top-k was set to 0, meaning it was 
disabled by default, as this allows the model to con­
sider all tokens without limiting itself to the most likely 
ones. We used a top-p value of 1.0 for nucleus sampling, 
allowing the model to evaluate all probable tokens, thus 
enhancing the diversity of the generated responses. The 
maximum tokens were capped at 4096, which varies by 
model, to determine the maximum length of the output 
generated by the model. The repetition penalty was set 
to 1.0, meaning no extra penalty was applied for repeated 
tokens. Additionally, the presence penalty and frequency 
penalty were both set to 0.0, meaning there was no dis­
couragement for introducing new topics or for frequently 
occurring tokens.
These parameters were carefully chosen to balance 
effective learning, maintain model stability, and mitigate 
overfitting, achieving optimal model generalization.

---

<!-- Page 11 -->

Page 11 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
The model’s learning progress was tracked through a 
training loss curve, depicted in Fig. 2. Initially, the train­
ing loss was high, reflecting the model’s adjustment to 
domain-specific medical data. As training progressed, 
the loss consistently declined, stabilizing at a final value 
of 1.0112, indicating satisfactory convergence. This 
reduction in training loss suggests improved accuracy 
and effective adaptation to the healthcare domain, high­
lighting the successful integration of domain-specific 
knowledge.
To rigorously evaluate the fine-tuned model, we used 
specific test sets derived from the MTS-Dialog data­
set, designed to assess both the chatbot’s conversational 
abilities and its summarization skills. The MTS-Dialog-TestSet-1-MEDIQA-Chat-2023 was used to evaluate 
the chatbot’s ability to engage in meaningful, contextually 
appropriate medical dialogues, while the MTS-Dialog-TestSet-2-MEDIQA-Sum-2023 was utilized to assess 
its ability to generate concise and accurate summaries of 
medical interactions. These evaluations were critical in 
validating the chatbot’s readiness for real-world health­
care applications.
Human evaluation of conversational quality
To evaluate the performance of our fine-tuned medical 
chatbot, we implemented a rigorous human evaluation 
framework. This process involved simulating realistic 
conversations, using GPT-4 to generate user messages 
and the fine-tuned model to provide responses. The pri­
mary aim of this evaluation was to assess the chatbot’s 
effectiveness in managing dynamic, contextually evolving 
interactions, which are critical in healthcare settings.
The chatbot’s outputs were subsequently reviewed by 
domain experts to validate the accuracy, coherence, and 
contextual relevance of responses. Experts rated each 
response based on its alignment with established medi­
cal guidelines, ensuring that the chatbot adhered to high-quality communication standards.
Furthermore, to ensure the generalizability of our find­
ings, the evaluation dataset included a diverse range of 
patient scenarios, incorporating different demographics, 
clinical contexts, and varying complexities of medical 
inquiries.
Evaluation methodology
The human evaluation methodology employed a unique 
approach that simulated realistic doctor-patient interac­
tions. For each entry in the original dataset, the initial 
system content was extracted, and a new conversation 
history was created. The interaction was initiated by 
the assistant, which responded to the provided content, 
followed by a dynamic interaction loop between the 
simulated patient (using GPT-4) and the assistant. This 
interaction spanned six conversational turns, ensuring 
sufficient depth and complexity to capture the nuances of 
healthcare dialogues.
This setup aimed to provide a realistic and fluid con­
versational experience, thereby offering a more compre­
hensive assessment of the model’s capability to handle 
context-rich and evolving medical discussions. An exam­
ple of such a conversation is presented in Fig. 3, which 
demonstrates the chatbot’s ability to address patient 
inquiries effectively.
Evaluation criteria
To quantify the quality of the conversations generated 
by the model, we defined five key evaluation parameters, 
rated by 100 human evaluators on a scale from 0 to 5. We 
carefully selected the 100 medical experts from diverse 
healthcare backgrounds, including general practitioners, 
specialists, medical researchers, and health- care tech­
nology professionals. This diversity in expertise ensured 
a well-rounded evaluation of the chatbot’s performance 
across different domains within the medical field. The 
parameters were defined as follows:
1	 Comprehensiveness: The extent to which the 
chatbot’s responses are thorough, providing detailed 
information that effectively addresses the user’s 
concerns.
2	 Engagement: The chatbot’s ability to maintain the 
user’s interest and encourage continued interaction 
throughout the conversation.
3	 Empathy and Tone: The chatbot’s success in 
conveying empathy, ensuring the tone is appropriate 
for sensitive medical contexts.
Fig. 2  Training loss curve

---

<!-- Page 12 -->

Page 12 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
4	 Clarity: The clarity and understandability of the 
chatbot’s responses, free from ambiguity and 
accurately conveying the intended message.
5	 Language Interactiveness: The chatbot’s capacity to 
foster a dynamic and engaging two-way conversation, 
enhancing user experience.
These criteria were not adopted from standard evalua­
tion metrics; rather, we designed our own after surveying 
the existing literature and consulting with experts in the 
field to ensure a comprehensive assessment of the chat­
bot’s capabilities. The criteria focus on both the technical 
accuracy and the quality of human interaction, which is 
vital in healthcare communication. Our approach aimed 
to fill gaps identified in previous evaluation frameworks, 
which often overlooked aspects such as empathy, engage­
ment, and the nuanced quality of conversation crucial for 
medical interactions.
Results and analysis
The evaluation scores assigned by the human annota­
tors were aggregated to determine the average perfor­
mance across each parameter. A detailed summary of 
these scores is presented in Table 4. To assess the con­
sistency among evaluators, Krippendorff’s Alpha (inline-eq-IEq1) was 
calculated, yielding a value of 0.81, indicating substantial 
Fig. 3  Example of a conversation between the fine-tuned model and a simulated patient (GPT-4)

---

<!-- Page 13 -->

Page 13 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
agreement among the evaluators. This high level of con­
sensus underscores the reliability of the evaluation pro­
cess and supports the validity of the findings.
Krippendorff’s Alpha is a statistical measure used to 
evaluate the level of agreement between multiple raters. 
It is suitable for different types of data, such as nominal, 
ordinal, interval, and ratio scales. The formula for calcu­
lating Krippendorff’s Alpha is:
	
d isplay-eq-Equ
1

(1)
Where:
 	•
inline-eq-IEq2 is the observed disagreement, which measures 
the extent to which the ratings by different evaluators 
deviate from one another.
 	•
inline-eq-IEq3  is the expected disagreement, which represents 
the disagreement that would be expected by chance.
When inline-eq-IEq4 is close to 1, it indicates a high level of agree­
ment among raters, while values closer to 0 suggest low 
agreement. The obtained value of 0.81 indicates substan­
tial agreement, which, according to established guide­
lines, is considered a reliable level of consistency among 
raters. This strengthens the credibility of the evaluations 
used in our study, suggesting that the scoring system 
effectively captured the evaluative criteria across differ­
ent raters with minimal subjective bias.
The substantial agreement reflected by Krippendorff’s 
Alpha validates the robustness of the evaluation process, 
ensuring that the insights derived from these assessments 
are both reliable and meaningful. The relatively high 
scores across all parameters indicate that the fine-tuned 
model effectively meets the core requirements of health­
care interactions, including maintaining clarity, demon­
strating empathy, and engaging users meaningfully.
Empowering GPT as an AI medical agent
Transforming a general-purpose language model like 
GPT into an effective AI medical agent requires the inte­
gration of various advanced tools and technologies to 
enable accurate, context-aware, and reliable healthcare 
interactions. Our approach leverages RAG for access­
ing hospital reviews, the Wikipedia API for up-to-date 
information retrieval, and a knowledge graph for patient 
symptoms and diseases. These components collectively 
empower the model to access a vast repository of medical 
knowledge, ensuring the generation of precise and con­
textually appropriate medical advice.
AI medical agents have the potential to transform 
healthcare by supporting healthcare professionals and 
enhancing patient engagement. They can provide rapid 
access to medical information, assist in diagnostic pro­
cesses, and deliver treatment recommendations. The 
integration of these AI systems into healthcare not only 
enhances decision-making efficiency and accuracy but 
also helps reduce the workload of healthcare profession­
als, ultimately contributing to better patient outcomes 
and quality of care.
Retrieval-Augmented generation for hospital reviews
Retrieval-Augmented Generation is an innovative tech­
nique that enhances language models by combining the 
strengths of information retrieval and natural language 
generation. The primary benefit of RAG lies in its abil­
ity to retrieve relevant information from a large corpus 
and use that context to generate accurate and informed 
responses. Traditional language models, despite their 
capacity to process extensive datasets, often face limita­
tions regarding outdated or incomplete information and 
challenges in accessing real-world knowledge. These lim­
itations can result in inaccuracies, which are especially 
critical in medical contexts.
To address these challenges, we implemented RAG 
using a dataset comprising hospital reviews. By retrieving 
contextually relevant information from this dataset, the 
model can generate responses informed by real patient 
experiences, thereby enhancing the quality and accuracy 
of its advice. This integration ensures that users receive 
comprehensive and reliable information, leading to more 
informed healthcare decisions.
The RAG workflow involves three main stages: inges­
tion, retrieval, and synthesis, as illustrated in Fig. 4. Dur­
ing the ingestion phase, documents are split into smaller 
chunks, converted into vector embeddings, and stored 
in an index. The retrieval phase involves searching the 
index based on a user query to identify the most relevant 
chunks. Finally, during the synthesis stage, the selected 
chunks are used by the language model to generate a 
coherent response, ensuring the output is both informa­
tive and contextually appropriate.
Document processing and embedding generation
In our implementation, each row of the hospital reviews 
dataset represents an independent review, which is pre­
served as a distinct chunk to maintain its context. Doc­
ument chunking is thus simplified, as no predefined 
function is needed to split the data. To convert these 
Table 4  Average review score for human evaluators
Aspect
Average Score (0–5)
Comprehensiveness
4.57
Engagement
4.49
Empathy and Tone
4.53
Clarity
4.68
Language Interactiveness
4.23
Krippendorff’s Alpha
0.81

---

<!-- Page 14 -->

Page 14 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
chunks into vector embeddings, we employed the text-embedding-ada-002 model, known for its robustness 
in capturing the semantic meaning of text Nussbaum et 
al. [63]. These embeddings allow the chatbot to perform 
similarity searches and retrieve the most relevant con­
tent to answer user queries accurately. The model is cost-effective, with a pricing structure of $0.100 per 1,000,000 
tokens, suitable for processing large volumes of text Ope­
nAI [64].
Vector storage and retrieval
The generated embeddings are stored in Chroma, an 
open-source vector database selected for its scalabil­
ity and seamless integration capabilities. Each embed­
ding is stored along with metadata, including document 
ID and chunk position, enabling efficient retrieval. The 
use of Chroma ensures rapid access to the most rel­
evant reviews based on their semantic content, thereby 
enhancing the chatbot’s response accuracy and depth of 
information Chroma [65].
Wikipedia API integration
To provide detailed and up-to-date information on medi­
cal topics, we integrated the Wikipedia API into our 
system. This allows the model to dynamically access a 
broad and evolving source of general medical knowledge, 
improving its ability to handle a wide range of queries.
However, recognizing that Wikipedia content may 
vary in reliability, we apply a basic filtering mechanism 
to ensure the credibility of retrieved information. Spe­
cifically, we favor articles with a high number of citations, 
prioritize pages labeled as Good Article or Featured Arti­
cle, and exclude entries flagged with warning tags such as 
“multiple issues” or “needs additional citations.” Prefer­
ence is also given to well-referenced sections citing repu­
table external sources.
Furthermore, all retrieved Wikipedia information is 
cross-validated against validated clinical guidelines and 
peer-reviewed medical sources. In cases of conflict, the 
system prioritizes the knowledge graph content over 
Wikipedia-derived information.
Wikipedia content is therefore used as a supplemen­
tary source to enrich user interactions, without serv­
ing as the sole basis for clinical decision-making. This 
design ensures that the system maintains high standards 
of accuracy, reliability, and safety in medical information 
delivery.
Implementing a symptom checker tool
To further augment user interaction, we implemented 
a symptom checker tool using GPT-4 and a customized 
prompt template. This tool allows users to input their 
symptoms and receive information on potential condi­
tions and recommended actions. By leveraging the mod­
el’s extensive knowledge base and reasoning capabilities, 
Fig. 4  Overview of the retrieval-Augmented generation (RAG) process

---

<!-- Page 15 -->

Page 15 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
the symptom checker provides users with relevant and 
timely health information, empowering them to make 
informed decisions about their health.
Knowledge graph for patient symptoms and diseases
A knowledge graph was implemented to represent and 
query complex relationships within medical data, thereby 
providing a structured view of patients, diseases, and 
symptoms. As shown in Fig. 5, the knowledge graph 
allows efficient and precise information retrieval, facili­
tating detailed insights into patient profiles and their 
associated conditions.
The construction of the knowledge graph involved sev­
eral steps:
1	 Data Loading: Patient data, diseases, and symptoms 
were sourced from a comprehensive CSV file 
and loaded using the Pandas library for efficient 
manipulation.
2	 Graph Initialization: An empty graph was initialized 
using the NetworkX library, which provides robust 
tools for creating and managing complex networks.
3	 Node and Edge Addition: Nodes were added for 
each patient, disease, and symptom, with edges 
denoting relationships such as has_disease and 
has_symptom. This structure ensures that each 
patient is accurately represented within the graph, 
enabling effective queries.
Querying the knowledge graph
As shown in Fig. 6, the knowledge graph supports effi­
cient querying, allowing the extraction of detailed infor­
mation about patients, symptoms, and diseases. Queries 
can be categorized into:
 	•
Patient-Centric Queries: Retrieve all diseases and 
symptoms associated with a specific patient.
 	•
Disease-Centric Queries: Identify symptoms 
related to a specific disease by tracing connections 
from the disease node.
 	•
Symptom-Centric Queries: Find all patients 
exhibiting a particular symptom by locating the 
relevant symptom node.
Natural language query processing
To enhance user interaction with the knowledge graph, 
an NLP function was developed to convert user queries 
into graph queries. This function interprets user inputs to 
determine the type of entity (e.g., patient, disease, symp­
tom) and generates a structured query for the knowledge 
graph. This ensures a user-friendly interface, allowing 
seamless access to the information contained within the 
graph.
For example:
 	•
If a user asks, “What are the symptoms of diabetes?” 
the NLP function identifies the entity type as a 
“disease” and generates a graph query to retrieve all 
nodes and edges related to “diabetes,” specifically 
extracting the associated symptoms.
Fig. 5  Knowledge graph representation of medical data

---

<!-- Page 16 -->

Page 16 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
 	•
If a user queries, “Which patients have reported 
experiencing fatigue?” the function identifies 
“fatigue” as a symptom and forms a query that 
retrieves all patients linked to the “fatigue” node in 
the knowledge graph.
 	•
Another example could be, “What treatments are 
available for patient John Doe?” where the NLP 
function identifies “John Doe” as a patient entity 
and constructs a query to find all treatment nodes 
connected to this specific patient.
These examples illustrate how the NLP function trans­
lates natural language queries into specific graph queries, 
enabling users to interact effectively with complex medi­
cal data without needing any knowledge of query syntax. 
This approach ensures an intuitive experience, allowing 
users to seamlessly retrieve relevant and structured med­
ical information.
Comprehensive system architecture
The system architecture, as shown in Fig. 7, is designed 
to efficiently manage medical information retrieval, 
symptom checking, and user query handling. It employs 
a nested structure that integrates multiple advanced AI 
tools, ensuring accurate, context-aware responses. The 
key components of this architecture include GPT-4 and 
a fine-tuned version of GPT-3.5, a knowledge graph 
derived from medical datasets, Wikipedia API inte­
gration, a Chroma-based vector database for patient 
reviews, and a dynamic query management agent.
Dynamic query management
The system’s query management is orchestrated by an 
intelligent agent that dynamically selects the appropriate 
tool for each query. The agent employs a zero-shot learn­
ing approach, enabling it to generalize to new, unseen 
queries. This approach allows the agent to determine 
the context and requirements of each query effectively 
Fig. 6  Querying the knowledge graph for patient, disease, and symptom relationships

---

<!-- Page 17 -->

Page 17 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
and then select the optimal tool, such as the knowledge 
graph, symptom checker, or Wikipedia integration.
The dynamic selection process ensures that each query 
is processed by the most suitable tool, optimizing the 
relevance and accuracy of the responses. For example, 
a query about patient symptoms triggers the symptom 
checker tool, while a general medical question may uti­
lize the Wikipedia integration. This flexibility allows for a 
seamless and context-aware interaction.
The system also includes robust error-handling mecha­
nisms to address a wide range of user queries and poten­
tial parsing issues:
 	•
Error Detection and Correction: Identifies and 
corrects common parsing errors, ensuring queries 
are accurately processed and minimizing the risk of 
incomplete or incorrect responses.
 	•
Fallback Strategies: Provides general responses or 
prompts users for clarification if a query cannot 
be fully handled. This ensures the user receives 
assistance even for more challenging questions.
 	•
Contextual Awareness: Maintains a consistent 
understanding of the interaction, allowing for 
coherent responses to follow-up questions and 
enhancing the overall user experience.
System workflow
The overall system workflow is designed to process user 
queries in three main stages: Query Analysis, Tool Selec­
tion, and Response Generation.
Query analysis
The initial stage involves analyzing the user’s query to 
determine its intent and requirements. Sophisticated 
natural language processing techniques are employed 
to extract key entities, keywords, and contextual indica­
tors. This analysis helps classify the query and decide if 
it requires structured data retrieval (e.g., patient-specific 
information) or general information.
Fig. 7  Overview of the system architecture

---

<!-- Page 18 -->

Page 18 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
Tool selection
Once the query has been analyzed, the system dynami­
cally selects the most appropriate tool to generate a 
response:
 	•
Knowledge Graph: Invoked for queries that involve 
specific medical entities and relationships. It 
provides structured and relational data, making it 
ideal for questions about patient symptoms, diseases, 
or treatment options.
 	•
Wikipedia Integration: Selected for general 
informational queries, leveraging Wikipedia’s 
extensive database to provide detailed, up-to-date 
medical knowledge.
 	•
Symptom Checker Tool: Utilized for queries 
involving user symptoms, generating personalized 
advice based on potential medical conditions.
 	•
Review Retrieval Tool: Engages the vector database 
to provide insights based on real patient reviews, 
adding contextual value to queries about hospital 
experiences or treatment feedback.
This dynamic selection mechanism ensures that the tool 
used is the best fit for the type of information requested, 
thus enhancing the relevance and accuracy of the 
responses.
Response generation
The final stage involves generating a response tailored to 
the user’s needs based on the selected tool:
 	•
Knowledge Graph Queries: Extract and present 
structured information about medical entities and 
their relationships, ensuring accuracy and clarity in 
responses.
 	•
Wikipedia and Symptom Checker Queries: Utilize 
GPT-4 to generate detailed and contextual responses. 
The Wikipedia tool provides broad medical 
explanations, while the symptom checker interprets 
user inputs to deliver personalized diagnostic 
information.
 	•
Review Retrieval Queries: The Chroma vector 
database is accessed to synthesize responses based 
on patient feedback, offering insights grounded in 
real-world experiences.
The system maintains contextual awareness throughout 
the interaction to manage follow-up questions, thereby 
providing a coherent and user-friendly experience.
Incorporating historical context
To ensure contextual relevance and coherence, the sys­
tem incorporates a historical context mechanism that 
accounts for previous user interactions. Each new query 
is appended with relevant past interactions, enabling the 
system to generate responses informed by the entire con­
versation history. This approach enhances the quality of 
the dialogue, maintaining continuity and delivering con­
textually aware responses, ultimately improving the user 
experience.
Comprehensive integration for medical assistance
By integrating advanced language models, a knowledge 
graph, Wikipedia API, a symptom checker, and a vector 
database, this architecture provides a robust and com­
prehensive solution for medical information retrieval. 
The dynamic query handling agent, combined with 
sophisticated error management and contextual aware­
ness, ensures that users receive precise, reliable, and 
contextually appropriate information. This multi-faceted 
approach not only enhances the accuracy of medical 
advice but also significantly improves patient engage­
ment and healthcare support.
Results and discussion
The system architecture incorporates multiple tools, 
each designed to provide distinct capabilities for retriev­
ing and synthesizing medical information. The effec­
tiveness of these tools was evaluated through a series of 
test scenarios, demonstrating their ability to deliver rel­
evant, accurate, and contextually informed responses. 
To further validate the approach, we introduce quan­
titative metrics such as accuracy, response time, and 
user satisfaction scores, complemented by appropriate 
visualizations.
Knowledge graph utilization
To comprehensively assess the effectiveness of the knowl­
edge graph, additional analysis was conducted across 
multiple experimental scenarios. These experiments 
aimed to demonstrate the system’s capability to manage 
diverse and complex medical queries efficiently. The sce­
narios tested included:
 	•
Symptom-based Querying: Retrieving relevant 
symptoms associated with a particular disease.
 	•
Patient Identification: Identifying patients 
exhibiting specific symptoms or conditions.
 	•
Profile-based Information Extraction: Extracting 
detailed medical histories or treatment records from 
individual patient profiles.
To quantitatively measure its accuracy, the system was 
evaluated using a predefined test set (around 10% of the 
original dataset) containing ground-truth relationships 
between medical entities (e.g., diseases, symptoms, and 
treatments). The knowledge graph achieved an impres­
sive 95% accuracy, highlighting its high reliability in

---

<!-- Page 19 -->

Page 19 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
retrieving precise and contextually relevant medical 
information for decision-making processes.
To further analyze the system’s robustness, its perfor­
mance was examined across queries of varying complex­
ity levels: simple, moderate, and complex. As illustrated 
in Fig. 8, the system maintained consistently high accu­
racy across all levels, demonstrating its adaptability in 
handling different types of queries.
 	•
For simple queries, where direct relationships 
between entities were queried (e.g., “What are the 
symptoms of influenza?”), the accuracy reached 98%.
 	•
For moderate queries, which involved intermediate-level reasoning (e.g., “Which patients exhibit 
symptoms of both diabetes and hypertension?”), the 
accuracy slightly declined but remained strong at 
96%.
 	•
For complex queries, requiring deeper reasoning 
and multiple relational hops (e.g., “Which treatments 
are most commonly prescribed for patients exhibiting 
symptoms X, Y, and Z, considering their medical 
history?”), accuracy marginally decreased to 92%.
These results emphasize the scalability and robustness 
of the knowledge graph, ensuring reliable performance 
even for intricate medical queries. The minimal drop in 
accuracy as query complexity increased suggests that the 
system is well-equipped for real-world medical informa­
tion retrieval, where queries often involve multiple inter­
related factors.
By systematically validating the knowledge graph 
across different use cases and levels of complexity, these 
findings reinforce its potential for assisting in medi­
cal research, diagnostics, and personalized treatment 
recommendations.
Several test cases provide further evidence of the 
knowledge graph’s capabilities in processing complex 
queries and delivering precise, structured responses. 
These examples are critical for supporting accurate medi­
cal decision-making:
 	•
Scenario 1: Querying for Symptoms of a Disease
 	
– Input: “What are the symptoms of eczema?”
 	
– Output: “Symptoms: Fever, Cough, Fatigue.”
	
This scenario illustrates the graph’s ability to quickly 
retrieve information on disease symptoms, providing 
clear and actionable responses.
 	•
Scenario 2: Querying for Patients with a Specific 
Symptom
 	
– Input: “Which patients have the symptom fever?”
 	
– Output: “Patient: Patient_0, Patient_3, Patient_4, 
Patient_5, Patient_6, … “
	
In this case, the knowledge graph successfully 
identified all patients exhibiting the symptom “fever,” 
showcasing its ability to process more intricate 
queries involving patient profiles.
 	•
Scenario 3: Querying for Symptoms and Diseases 
of a Patient
 	
– Input: “What are the symptoms of patient 11?”
Fig. 8  Knowledge graph accuracy vs. Query complexity

---

<!-- Page 20 -->

Page 20 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
 	
– Output: “Disease: Allergic Rhinitis; Symptoms: 
Cough, Fatigue.”
This example demonstrates the system’s capability to 
retrieve detailed patient-specific information, including 
both symptoms and associated diseases, ensuring that 
medical professionals can access the comprehensive data 
required for patient care.
To assess the accuracy of the knowledge graph tool in 
mapping symptoms to diseases, we evaluated its predic­
tions using a reserved validation dataset consisting of 
diverse medical cases. This evaluation aimed to measure 
the tool’s ability to generate correct associations while 
identifying areas where misclassifications occurred.
The knowledge graph successfully identified the 
expected disease when provided with relevant symp­
toms. Below are examples demonstrating its correct 
performance:
 	•
Case 1:
 	
– Input Symptoms: Persistent thirst, frequent 
urination, unexplained weight loss
 	
– Expected Disease: Diabetes Mellitus
 	
– Predicted Disease: Diabetes Mellitus (Correct)
 	
– Explanation: These symptoms strongly correlate 
with diabetes, and the tool correctly mapped them 
to the disease.
 	•
Case 2:
 	
– Input Symptoms: Chest pain, shortness of breath, 
nausea
 	
– Expected Disease: Myocardial Infarction (Heart 
Attack)
 	
– Predicted Disease: Myocardial Infarction 
(Correct)
 	
– Explanation: The knowledge graph accurately 
retrieved this association, reflecting its ability to 
capture key disease markers.
In some instances, the knowledge graph failed to cor­
rectly assign the disease, primarily due to overlapping 
symptoms among multiple conditions. Such an example 
includes:
 	•
Case 3:
 	
– Input Symptoms: High fever, muscle pain, rash
 	
– Expected Disease: Dengue Fever
 	
– Predicted Disease: Influenza inline-eq-IEq5 (Incorrect)
 	
– Error Analysis: While both conditions share 
flu-like symptoms, the model failed to recognize 
the presence of a rash as a distinguishing 
characteristic of dengue fever.
These results highlight both the strengths and limitations 
of the knowledge graph tool. The correctly mapped cases 
demonstrate its potential in assisting medical profession­
als, while the incorrectly mapped cases suggest areas for 
refinement, such as improved symptom weighting.
The performance of the knowledge graph across vari­
ous complexity levels is visualized in Fig. 8. This figure 
highlights the tool’s ability to maintain high accuracy 
even as query complexity increases, affirming its value in 
medical decision-making processes.
Wikipedia tool performance
The Wikipedia tool was assessed for its ability to provide 
comprehensive and accurate explanations for medical-related queries. One of the critical performance met­
rics was response time, which is essential for ensuring a 
seamless user experience during real-time interactions. 
Figure 9 illustrates the distribution of response times, 
with an average of 10 seconds.
To improve efficiency and reduce latency, we imple­
mented a caching system that stores previously retrieved 
responses for frequently asked queries. This system 
works by maintaining a local cache where responses are 
temporarily saved. When a user submits a query, the sys­
tem first checks if a cached response exists. If a match 
is found, the cached result is instantly retrieved, signifi­
cantly reducing the need for redundant requests. Oth­
erwise, the system fetches fresh data from Wikipedia, 
stores it in the cache for future use, and then delivers it to 
the user. By leveraging this caching mechanism, the aver­
age response time was reduced to 3 seconds, ensuring 
a more responsive and seamless user experience while 
maintaining the accuracy and comprehensiveness of the 
retrieved information.
The primary purpose of the Wikipedia tool in this 
system is to serve as a reliable and dynamic knowledge 
source for medical queries, enhancing the breadth and 
depth of the AI-driven responses. The system not only 
retrieves relevant medical explanations but also ensures 
their real-time availability, addressing the challenge of 
keeping responses up-to-date with evolving medical 
knowledge. Furthermore, response time optimization 
plays a crucial role in improving user experience, particu­
larly in healthcare applications where timely information 
is vital. The caching mechanism significantly enhances 
system efficiency by minimizing redundant API requests 
and reducing load on external resources. This improve­
ment is especially beneficial for high-traffic scenarios 
where multiple users may inquire about similar topics, 
as it ensures rapid access to critical information without 
sacrificing accuracy.

---

<!-- Page 21 -->

Page 21 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
In addition to response time improvements, our 
analysis indicates that the caching system contributes 
to overall system robustness. By reducing dependency 
on live API calls, it mitigates potential downtimes or 
delays caused by network fluctuations or Wikipedia API 
rate limits. Moreover, user engagement is expected to 
improve due to faster interactions, which aligns with the 
overarching goal of delivering a seamless, AI-powered 
healthcare support system.
An example scenario demonstrating the tool’s capabil­
ity is shown below, where a query about diabetes treat­
ment was handled effectively:
Scenario: Treatment for Diabetes
 	•
Input: “Tell me about the treatment for diabetes.”
 	•
Output: “The main goal of diabetes management 
is to restore carbohydrate metabolism to a normal 
state. This can be achieved through insulin 
replacement therapy for individuals with insulin 
deficiency. Lifestyle changes such as dietary 
modifications and exercise can also help manage 
symptoms. Medications like Tirzepatide are used for 
type 2 diabetes and can also aid in weight loss.”
This example showcases the tool’s ability to retrieve 
detailed and relevant information on complex medical 
topics, enhancing its value as a real-time reference for 
users.
Symptom checker tool evaluation
The symptom checker tool was designed to provide 
potential diagnoses based on the symptoms entered by 
the user. To evaluate its performance, the tool was tested 
with a variety of common symptom combinations. In 
addition to qualitative assessment, the tool’s ability to 
assign probabilities to different diagnoses, such as the 
common cold, flu, or COVID-19, was quantitatively mea­
sured. The results of these calculations are visualized in 
Fig. 10.
This plot demonstrates how the tool distributes proba­
bilities across possible conditions for a given set of symp­
toms. For instance, when presented with “Fever, Cough, 
Fatigue,” the tool assigned a 70% probability to the com­
mon cold, 20% to the flu, and 10% to COVID-19. Such 
distributions highlight the tool’s ability to suggest a range 
of likely diagnoses, assisting users in making informed 
decisions about their health.
By leveraging probabilistic reasoning, the symptom 
checker provides a nuanced approach to preliminary 
diagnosis, ensuring that users are aware of potential con­
ditions rather than offering a singular, definitive diagno­
sis. This method increases transparency and encourages 
users to seek professional medical advice for confirma­
tion. Furthermore, response accuracy plays a vital role 
in user trust and engagement, and improving the algo­
rithm’s precision ensures that the tool remains a reliable 
resource for health assessment.
A scenario-based example further illustrates the tool’s 
diagnostic capabilities:
Scenario: Diagnosing Based on Symptoms
 	•
Input: “Symptoms: Fever, Cough, Fatigue. What 
could be the condition?”
Fig. 9  Wikipedia tool response time distribution

---

<!-- Page 22 -->

Page 22 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
 	•
Output: “These symptoms could indicate a common 
cold, flu, or COVID-19. It is important to rest, 
stay hydrated, and consider over-the-counter 
medications. Due to the ongoing pandemic, getting 
tested for COVID-19 is recommended, and isolation 
may be necessary until test results are obtained. Seek 
immediate medical attention if symptoms worsen.”
This example scenario showcases the tool’s practical 
utility in guiding users toward potential diagnoses and 
recommending next steps, such as testing or seeking 
medical attention.
Review retrieval tool assessment
The performance of the review retrieval tool was evalu­
ated based on its ability to retrieve real patient feedback 
and accurately analyze the sentiment of those reviews. 
The tool demonstrated strong performance, achieving an 
accuracy of 97% in categorizing reviews as positive, neu­
tral, or negative. Figure 11 shows a detailed breakdown of 
Fig. 11  Sentiment analysis results for retrieved reviews
 
Fig. 10  Diagnosis probability distribution for symptom checker tool

---

<!-- Page 23 -->

Page 23 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
the sentiment analysis results, indicating that 50% of the 
reviews were classified as positive, 30% as neutral, and 
20% as negative.
This visualization underscores the tool’s effectiveness 
in categorizing feedback, providing valuable insights into 
patient experiences. By identifying sentiment trends, 
healthcare services can pinpoint areas for improvement 
and reinforce positive aspects of patient care.
Additionally, the tool’s capability was demonstrated 
through a specific scenario involving the retrieval of neg­
ative hospital reviews:
Scenario: Retrieving Negative Hospital Reviews
 	•
Input: “What are examples of negative hospital 
reviews?”
 	•
Output: “One example of a negative review is: ‘The 
hospital staff was friendly and accommodating; 
however, the lack of a proper feedback system made 
it difficult to express concerns and suggestions.’”
This example highlights how the tool can extract valuable 
patient feedback, offering insights that can be used to 
improve healthcare services by addressing concerns and 
maintaining high standards of patient care.
Impact of historical context integration
To enhance the coherence and relevance of responses in 
follow-up queries, a historical context mechanism was 
integrated into the model. This feature allows the system 
to consider previous interactions, providing more con­
textually appropriate responses. As shown in Fig. 12, the 
inclusion of historical context significantly improved the 
relevance of responses over multiple iterations of user 
queries.
For example, while the relevance score remained con­
sistent at 85% for initial queries, follow-up queries with­
out historical context experienced a drop in relevance to 
65%. In contrast, when historical context was applied, the 
relevance score increased to 93%, highlighting the clear 
benefit of incorporating previous user interactions into 
the system’s response mechanism.
This improvement is further illustrated in the following 
scenario:
Scenario: 
Impact 
of 
Incorporating 
Historical 
Context
 	•
Initial Query: “What are the symptoms of PCOS?”
 	•
Response: “Polycystic Ovary Syndrome (PCOS) 
is a common endocrine disorder in women of 
reproductive age. Symptoms may include irregular or 
heavy menstrual periods, excess hair growth, acne, 
pelvic pain, and difficulty getting pregnant.”
 	•
Follow-up Query: “What should I do if I have these 
symptoms?”
 	•
Output: “If you’re experiencing symptoms of PCOS, 
consult a healthcare professional for a proper 
diagnosis. Maintaining a healthy lifestyle, including 
regular exercise and a balanced diet, can also help 
manage symptoms.”
This scenario demonstrates how the use of historical con­
text allows the system to build upon previous responses, 
providing users with more comprehensive and relevant 
Fig. 12  Impact of historical context integration on response relevance

---

<!-- Page 24 -->

Page 24 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
information, thereby enhancing the overall interaction 
quality.
Discussion and insights
The experimental results demonstrate that integrating 
multiple advanced tools—such as the knowledge graph, 
Wikipedia tool, symptom checker, and review retrieval 
mechanism—substantially enhances the system’s abil­
ity to deliver precise, relevant, and user-specific medical 
information. Each tool plays a distinct yet complemen­
tary role in addressing different aspects of user queries, 
leading to a more comprehensive and well-rounded 
healthcare support system.
The knowledge graph proved particularly valuable in 
handling structured and complex queries, offering pre­
cise, interconnected information about symptoms, dis­
eases, and patient profiles. This tool enabled the system 
to retrieve detailed relationships between various medi­
cal entities, such as identifying symptoms associated with 
a specific condition or patients displaying certain symp­
toms. Its ability to accurately process structured data 
made it an indispensable component for medical deci­
sion-making and data retrieval.
The Wikipedia tool, on the other hand, was highly 
effective in addressing general medical inquiries with 
comprehensive, up-to-date information. Its ability to 
access a vast database of medical knowledge ensured 
that users received detailed, reliable answers to questions 
about treatments, diagnoses, and medical conditions. 
The rapid response times of the Wikipedia tool further 
enhanced the system’s real-time usability, making it an 
efficient resource for general health information.
The symptom checker provided users with actionable, 
contextually relevant health advice based on their symp­
tom input. By calculating probabilities for various con­
ditions (such as the common cold, flu, or COVID-19), 
the tool not only suggested potential diagnoses but also 
recommended appropriate next steps, such as testing or 
medical consultation. This feature empowers users to 
make informed decisions about their health, enhancing 
the system’s role as a proactive healthcare assistant.
The review retrieval tool added another layer of func­
tionality by analyzing real patient feedback and perform­
ing sentiment analysis. This tool’s ability to categorize 
reviews into positive, neutral, or negative sentiments 
offered valuable insights into patient experiences and 
highlighted areas for potential improvement in health­
care services. Its high accuracy in sentiment analysis 
ensures that feedback is correctly interpreted, making it 
a useful tool for healthcare providers looking to enhance 
patient satisfaction.
One of the standout features of the system was the 
integration of a historical context mechanism, which 
played a crucial role in maintaining the continuity of user 
interactions. In healthcare settings, where user queries 
often build on prior information, this feature ensured 
that the system provided more context-aware and rel­
evant responses. By leveraging previous interactions, the 
system could offer coherent, sequential guidance, which 
is especially important in addressing follow-up medical 
queries or ongoing health concerns.
The integration of these tools and features has resulted 
in a more robust, dynamic, and reliable AI medical 
assistant that is capable of addressing a wide spectrum 
of healthcare needs. The system’s ability to handle both 
structured and unstructured queries, coupled with its 
contextual awareness, significantly enhances patient 
engagement and satisfaction. Additionally, the system’s 
capability to deliver personalized, accurate, and timely 
information makes it a promising solution for practical 
healthcare applications. This AI-driven platform has the 
potential to revolutionize patient support by improving 
access to information, facilitating informed decision-making, and providing ongoing health guidance, thus 
aligning with the growing demand for intelligent, respon­
sive healthcare systems.
Limitations
While this study presents an AI-driven medical agent that 
provides accurate and contextually relevant responses, 
several limitations should be considered. These limita­
tions primarily concern the data, scalability, and future 
enhancements of the system.
1. Data Size and Representativeness: The dataset 
used for fine-tuning the model was relatively small, with 
1,506,135 training tokens. While this allowed us to test 
and fine-tune the model effectively, it may not be repre­
sentative of the vast diversity of medical conditions and 
patient demographics. The limited scope of the dataset 
means that the AI agent may not capture all variations in 
patient profiles, which could affect the generalizability of 
its responses.
2. Continuous Fine-Tuning: As medical knowledge 
evolves rapidly, continuous fine-tuning of the model is 
necessary to keep it updated. The current model is based 
on data available at the time of training, and it may not 
fully account for newer guidelines, research, or emerg­
ing medical conditions. Ongoing fine-tuning is essential 
to ensure the system remains accurate and relevant over 
time.
3. Scalability and Infrastructure: The current imple­
mentation of the system was run on a regular computer. 
To scale the system for high-demand scenarios, dedi­
cated servers and powerful GPUs are required. The lack 
of a robust infrastructure could limit the system’s ability 
to handle large volumes of concurrent user interactions 
effectively, and scalability remains a key challenge for 
future deployments.

---

<!-- Page 25 -->

Page 25 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
4. Multilingual Support: The current version of the AI 
agent operates primarily in English, limiting its accessi­
bility for non-English-speaking users. In future iterations, 
incorporating multilingual translation capabilities will 
be crucial to expand the reach of the system and make it 
available to a wider user base.
5. Multimodal Support: At present, the system sup­
ports text-based interaction only. However, integrating 
multimodal capabilities such as voice-based interaction 
or data from wearable health devices would enhance the 
system’s usability and provide a more holistic view of a 
patient’s health. These features are essential for improv­
ing the overall user experience and ensuring comprehen­
sive patient care.
Despite these limitations, the primary aim of the study 
was to develop an AI agent capable of delivering precise 
and accurate medical insights. We achieved this goal, and 
the aforementioned limitations are areas of future work 
aimed at enhancing the system’s functionality, scalability, 
and inclusivity.
Conclusion and future work
This study introduced an AI-driven medical assistant sys­
tem that integrates multiple advanced AI tools, including 
a knowledge graph, Wikipedia API, symptom checker, 
and review retrieval mechanism, all coordinated by a 
dynamic query management agent. The results demon­
strate that this multi-component approach significantly 
enhances the system’s ability to provide precise, relevant, 
and contextually informed medical responses. By dynam­
ically selecting the most suitable tools based on user que­
ries, the system ensures efficient information retrieval 
and decision support, fostering improved patient engage­
ment and assisting healthcare professionals in making 
more informed decisions.
This research makes notable contributions to the inter­
section of AI, healthcare, and information retrieval sys­
tems. Theoretically, it extends prior work on intelligent 
medical assistants by demonstrating how a multi-agent, 
tool-integrated approach can enhance the contextual 
relevance and accuracy of medical responses. The incor­
poration of knowledge graphs for structured reasoning 
and RAG for real-time information synthesis represents 
a novel combination that improves medical query han­
dling. Additionally, the study contributes to AI-based 
healthcare decision support by exploring how dynamic 
query orchestration optimizes AI resource utilization.
From a practical perspective, the system provides a 
scalable and adaptable solution for patient self-diagno­
sis, healthcare decision support, and medical informa­
tion retrieval. Unlike conventional symptom checkers or 
static chatbots, this system dynamically integrates real-world patient reviews and external knowledge sources, 
allowing it to offer more holistic and context-aware 
recommendations. Furthermore, its ability to maintain 
conversational history enhances continuity in patient 
interactions, reducing redundant questioning and 
improving the overall user experience.
The proposed system holds several practical advan­
tages over existing AI-driven medical assistants. First, 
it improves medical knowledge accessibility, enabling 
patients and healthcare providers to obtain reliable, 
real-time, and well-contextualized medical information. 
Second, the personalized symptom checker enhances 
preliminary self-assessment, allowing users to gain health 
insights before consulting a physician. Additionally, 
healthcare professionals can leverage the system for rapid 
knowledge retrieval, assisting them in making informed 
clinical decisions. Lastly, the integration of real patient 
reviews provides valuable community-driven insights 
that could help both patients and doctors gauge treat­
ment efficacy based on real-world experiences.
Despite its strengths, this study has certain limita­
tions. First, the system relies on publicly available medi­
cal knowledge sources (such as Wikipedia), which may 
not always contain the most specialized medical infor­
mation. While knowledge graphs help structure and 
validate responses, they are limited by the quality of the 
underlying datasets. Second, the absence of multimodal 
data processing (e.g., medical imaging or wearable sen­
sor data) restricts the system’s ability to handle cases 
where visual diagnosis is crucial. Additionally, while the 
system provides context-aware responses, it does not yet 
incorporate long-term patient history or evolving health 
conditions, which could further improve personalized 
recommendations. Finally, privacy and ethical concerns 
surrounding AI-driven medical advice warrant further 
research, particularly in terms of data security, misinfor­
mation risks, and regulatory compliance.
Building on these findings, several promising directions 
for future research emerge:
 	•
Expanding the Medical Knowledge Base: 
Incorporating more specialized datasets, clinical trial 
results, and peer-reviewed medical literature would 
enhance the system’s reliability and applicability to 
specific medical domains, such as rare diseases or 
precision medicine.
 	•
Enhancing Context Awareness and Long-Term 
Memory: Future iterations should focus on 
developing patient-specific memory mechanisms 
that allow the system to track user interactions over 
time, providing more personalized, history-aware 
recommendations.
 	•
Integration of Multimodal Data Processing: 
Incorporating medical imaging analysis, wearable 
sensor data, and voice-based interactions could 
significantly improve diagnostic capabilities, making

---

<!-- Page 26 -->

Page 26 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
the system more versatile in real-world medical 
applications.
 	•
Ethical AI and Privacy-Preserving Mechanisms: 
Addressing privacy concerns through federated 
learning, homomorphic encryption, and differential 
privacy techniques would ensure secure, compliant 
AI-driven medical assistance.
 	•
Clinical Validation and Real-World Deployment: 
Conducting real-world clinical trials and user studies 
in hospitals and telemedicine platforms would 
validate the system’s effectiveness, usability, and 
trustworthiness in practical healthcare settings.
By addressing these future research directions, the AI-driven medical assistant system can evolve into a more 
reliable, adaptable, and impactful tool for both patients 
and healthcare providers, ultimately contributing to 
improved healthcare accessibility and decision-making.
Abbreviations
AI	
Artificial Intelligence
API	
Application Programming Interface
EHR	
Electronic Health Records
RAG	
Retrieval-Augmented Generation
PCOS	
Polycystic Ovary Syndrome
NLP	
Natural Language Processing
GPT	
Generative Pre-trained Transformer
LLM	
Large Language Model
ELISA	
Enzyme-Linked Immunosorbent Assay
MTS	
Medical Text Summarization
IRB	
Institutional Review Board
JSON	
JavaScript Object Notation
UMLS	
Unified Medical Language System
SNOMED CT	
Systematized Nomenclature of Medicine Clinical 
Terms
PMC	
PubMed Central
Acknowledgements
Not applicable.
Author contributions
Y.AA: Conceptualization, Methodology, Software, Investigation, Writing – 
original draft, Writing – review & editing. A.EH: Supervision, Methodology, 
Validation, Resources, Writing – review & editing, Feedback.All authors 
reviewed the manuscript.
Funding
This research received no specific grant from any funding agency in the 
public, commercial, or not-for-profit sectors.
Data availability
Data is provided within the manuscript.
Declarations
Ethics approval and consent to participate
This study involved human participants in the form of 100 medical experts 
who evaluated the AI agent’s conversational outputs. Ethical approval was 
obtained from the Institutional Review Board (IRB) of the American University 
of Beirut (AUB). All participants provided written informed consent prior to 
participation, in accordance with the principles of the Declaration of Helsinki. 
Participation was entirely voluntary, and participants were free to withdraw at 
any time without consequence.
Consent for publication
Not applicable.
Competing interests
The authors declare no competing interests.
Received: 18 November 2024 / Accepted: 2 July 2026
References
1.	
Topol EJ. High-performance medicine: the convergence of human and 
artificial intelligence. Nat Med. 2019;25(1):44–56. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​3​8​/​s​4​1​
5​9​1​-​0​1​8​-​0​3​0​0​-​7​.​
2.	
Joshi S, Sharma M. Ai and healthcare: a comprehensive overview. J Health Inf. 
2020;12:150–63.
3.	
Wani NA, Bedi J, Kumar R, Khan MA, Rida I. Synergizing fusion modeling for 
accurate cardiac prediction through explainable artificial intelligence. IEEE 
Trans Consum Electron. 2025;71(1):1504–12. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​0​9​/​T​C​E​.​2​0​2​
4​.​3​4​1​9​8​1​4​.​
4.	
Wani NA, Kumar R, Bedi J. Deepxplainer: an interpretable deep learning 
based approach for lung cancer detection using explainable artificial intelli­
gence. Comput Methods Programs Biomed. 2024;243, 107879.107879. https:/​
/doi.or​g/10.10​16/j​.cmpb.2023.107879.
5.	
Wani NA, Kumar R, Bedi M, Bedi J, Rida I. Explainable ai-driven iomt fusion: 
unravelling techniques, opportunities, and challenges with explainable ai in 
healthcare. Inf Fusion. 2024;110:102472. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​1​6​/​j​.​i​n​f​f​u​s​.​2​0​2​4​.​
1​0​2​4​7​2​.​
6.	
Rasool N, Bhat JI, Aoun NB, Alharthi A, Wani NA, Chopra V, et al. Resmha-net: 
enhancing glioma segmentation and survival prediction using a novel deep 
learning framework. CMC. 2024;81(1):885–909. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​2​6​0​4​/​c​m​c​.​
2​0​2​4​.​0​5​5​9​0​0​.​
7.	
Miner AS, Milstein A, Hancock JT. Ethical implications of ai in mental health 
care. Lancet Psychiatry. 2016;3:958–60.
8.	
Molli VLP. Effectiveness of ai-based chatbots in mental health support: a 
systematic review. J Healthcare AI ML. 2022;9:1–11. URL ​h​t​t​p​s​:​/​/​j​o​u​r​n​a​l​p​u​b​l​i​c​
a​t​i​o​n​.​w​r​c​o​u​n​c​i​l​.​o​r​g​/​i​n​d​e​x​.​p​h​p​/​J​H​A​M​/​a​r​t​i​c​l​e​/​v​i​e​w​/​1​0​.​
9.	
Casu M, Triscari S, Battiato S, Guarnera L, Caponnetto P. Ai chatbots for mental 
health: a scoping review of effectiveness, feasibility, and applications. Appl 
Sci. 2024;14. URL 13):5889. https:/​/doi.or​g/10.33​90/a​pp14135889.
10.	 Cao N, Wang X. An overview of chatbots in healthcare. Healthcare Technol. 
2017;5:25–31.
11.	 Bates DW, Sheikh A. Artificial intelligence in health care: current applications 
and issues. J Am Med Assoc. 2018;320:1101–02.
12.	 Lewis P, Perez E, Piktus A, Petroni F, Karpukhin V, Goyal N, et al. Retrieval-augmented generation for knowledge-intensive nlp tasks. Proceedings of 
the 34th International Conference on Neural Information Processing Systems. 
2020 (pp. 9459–74.
13.	 Hogan A, Blomqvist E, Cochez M, D’Amato C, Melo GD, Gutiérrez C, et al. 
Knowledge graphs. ACM Comput Surv. 2022;54(4):1–37. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​1​
4​5​/​3​4​4​7​7​7​2​.​
14.	 Zhou L, Chen Y, Wang W. Design and implementation of ai-driven symptom 
checker in healthcare. J Med Syst. 2020;44:1–10.
15.	 Fadhil A, Schiavo G. Designing for health chatbots. URL 2019. ​h​t​t​p​s​:​/​/​a​r​x​i​v​.​o​r​g​
/​a​b​s​/​1​9​0​2​.​0​9​0​2​2​. arXiv:1902.09022.
16.	 Xue J, Zhang B, Zhao Y, Zhang Q, Zheng C, Jiang J, et al. Evaluation of the cur­
rent state of chatbots for digital health: scoping review. J Med Internet Res. 
2023;25:e47217. https:/​/doi.or​g/10.21​96/4​7217.
17.	 Laymouna M, Ma Y, Lessard D, Schuster T, Engler K, Lebouché B. Roles, users, 
benefits, and limitations of chatbots in health care: rapid review. J Med 
Internet Res. 2024;26:e56930. https:/​/doi.or​g/10.21​96/5​6930.
18.	 Seitz L. Artificial empathy in healthcare chatbots: does it feel authentic? 
Comput Hum Behav: Artif Humans. 2024;2, 100067.1):100067. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​
1​0​.​1​0​1​6​/​j​.​c​h​b​a​h​.​2​0​2​4​.​1​0​0​0​6​7​.​
19.	 Kakolu S, Faheem MA. Building trust with generative ai chatbots: explor­
ing explainability, privacy, and user acceptance. Iconic Res Eng Journals. 
2024;8:823–34.
20.	 Clinfowiki. Unified medical language system (umls). URL 2024. ​h​t​t​p​s​:​/​/​c​l​i​n​f​o​w​
i​k​i​.​o​r​g​/​w​i​k​i​/​U​M​L​S​ Accessed: 2024-10-06.

---

<!-- Page 27 -->

Page 27 of 27
Adla and Hajj BMC Medical Informatics and Decision Making          (2026) 26:383 
21.	 National Library of Medicine. Snomed clinical terms (snomed ct). URL 2024. 
https:/​/www.nl​m.nih.g​ov/r​esearc​h/umls/​Snomed/​snom​ed_main.html 
accessed: 2024-10-06.
22.	 Karabacak M, Margetis K. Embracing large language models for medical 
applications: opportunities and challenges. Cureus. 2023;15. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​
0​.​7​7​5​9​/​c​u​r​e​u​s​.​3​9​3​0​5​.​
23.	 Wu J, et al. Pmc-llama: a fine-tuned open-source model for biomedical appli­
cations. 2023. Artificial Intelligence Review,.
24.	 Chen S, Kann BH, Foote MB, Aerts HJWL, Savova GK, Mak RH, et al. Use of 
artificial intelligence chatbots for cancer treatment information. JAMA Oncol. 
2023;9(10):9. https:/​/doi.or​g/10.10​01/j​amaoncol.2023.2954.
25.	 Haemmerli J, Sveikata L, Nouri A, May A, Egervari K, Freyschlag C, et al. Chat­
gpt in glioma adjuvant therapy decision making: ready to assume the role 
of a doctor in the tumour board? BMJ Health Care Inf. 2023;30(1):e100775. 
https:/​/doi.or​g/10.11​36/b​mjhci-2023-100775.
26.	 Zhou H, et al. A survey of large language models in medicine: progress, 
application, and challenge. 2023. arXiv preprint,.
27.	 Li Y, et al. Large language models in the clinic: a comprehensive benchmark. 
medRxiv. 2024. https:/​/doi.or​g/10.11​01/2​024.04.24.24306315.
28.	 Zhao X, et al. Towards trustworthy llms: a review on debiasing and dehal­
lucinating in large language models. 2023. Artificial Intelligence Review,.
29.	 Ma L, Mao H, Xu J, Piao J, Piao M. Study on the nasal drug delivery system 
of NMD liposomes in situ thermosensitive gel. AAPS PharmSciTech. 
2023;24(8):234–45. https:/​/doi.or​g/10.12​08/s​12249-023-02679-5.
30.	 Owasis M, Nithya S. Artificial intelligence in disease diagnostics: a systematic 
literature review. J Ambient Intel Humanized Comput. 2023;14:456–78.
31.	 Hassanzadeh P, Atyabi F. A systematic review of artificial intelligence impact 
assessments. Artif Intell Rev. 2023;36:789–805.
32.	 Nassiri K, & (Akhloufi MA. Recent advances in large language models for 
healthcare. BioMedinformatics. 2024;4(2):1097–143. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​3​9​0​/​b​
i​o​m​e​d​i​n​f​o​r​m​a​t​i​c​s​4​0​2​0​0​6​2​.​
33.	 Wang C, Ong J, Wang C, Ong H, Cheng R, Ong D. Potential for gpt technol­
ogy to optimize future clinical decision-making using retrieval-augmented 
generation. Ann Biomed Eng. 2024;52(5):1115–18. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​0​7​/​s​1​
0​4​3​9​-​0​2​3​-​0​3​3​2​7​-​6​.​
34.	 Longo CF, Riela PM, Santamaria DF, Santoro C, Lieto A. A framework for 
cognitive chatbots based on abductive–deductive inference. Cogn Syst Res. 
2023;81:64–79. https:/​/doi.or​g/10.10​16/j​.cogsys.2023.05.002.
35.	 Schulte B. Capacity of chatgpt to identify guideline-based treatments for 
advanced solid tumors. Cureus. 2023;15. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​7​7​5​9​/​c​u​r​e​u​s​.​3​7​9​3​
8​.​
36.	 Zeng A, et al. Moss: an open conversational large language model. 2023. 
Machine Intelligence Research.
37.	 Cheyer A, et al. Transforming conversations with ai—a comprehensive study 
of chatgpt. 2023. Cognitive Computation.
38.	 Troiano G, Nolan J. Robots in healthcare: a scoping review. Curr Robot Rep. 
2023;5:123–34.
39.	 Kerkmann A, Rothe J. Autonomous agents and multi-agent systems in 
healthcare. Auton Agents Multi-Agent Syst. 2023;37:345–67.
40.	 Meyer J, Urbanowicz RJ, Martin PCN, O’Connor K, Li R, Peng P-C, et al. Chatgpt 
and large language models in academia: opportunities and challenges. 
Biodata Min. 2023;16(1):20. https:/​/doi.or​g/10.11​86/s​13040-023-00339-9.
41.	 Milano S, McGrane J, Leonelli S. Large language models challenge the future 
of higher education. Nat Mach Intell. 2023;5(4):333–34. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​1​0​3​
8​/​s​4​2​2​5​6​-​0​2​3​-​0​0​6​4​4​-​2​.​
42.	 Raza MM, Venkatesh KP, Kvedar JC. Generative ai and large language models 
in health care: pathways to implementation. NPJ Digit Med. 2024;7(1). ​h​t​t​p​s​:​/​/​
d​o​i​.​o​r​g​/​1​0​.​1​0​3​8​/​s​4​1​7​4​6​-​0​2​3​-​0​0​9​8​8​-​4​.​
43.	 Zhou H, Gu B, Zou X, Li Y, Chen SS, Zhou P, et al. A survey of large language 
models in medicine: progress, application, and challenge. arXiv preprint 
arXiv:2311.05112. 2023.
44.	 Sarraju A, Bruemmer D, Van Iterson E, Cho L, Rodriguez F, Laffin L. Appropri­
ateness of cardiovascular disease prevention recommendations obtained 
from a popular online chat-based artificial intelligence model. JAMA. 
2023;329(10):842–44. https:/​/doi.or​g/10.10​01/j​ama.2023.1044.
45.	 Zeng W, et al. Artificial intelligence in disease diagnostics: a critical review and 
classification on the current state of research guiding future direction. 2023. 
Health and Technology,.
46.	 Chow J, Sanders L, Li K. Impact of chatgpt on medical chatbots as a disrup­
tive technology. Front Artif Intell. 2023;6, 1166014. ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​3​3​8​9​/​f​r​a​
i​.​2​0​2​3​.​1​1​6​6​0​1​4​.​
47.	 Safi Z, Abd-Alrazaq A, Khalifa M, Househ M. Technical aspects of develop­
ing chatbots for medical applications: scoping review. J Med Internet Res. 
2020;22(12):e19127. https:/​/doi.or​g/10.21​96/1​9127.
48.	 Li L, Wang P, Yan J, Wang Y, Li S, Jiang J, et al. Real-world data medical 
knowledge graph: construction and applications. Artif Intell Med. 2020;103, 
101817.101817. https:/​/doi.or​g/10.10​16/j​.artmed.2020.101817.
49.	 Newbury A, Liu H, Idnay B, Weng C. The suitability of umls and snomed-ct 
for encoding outcome concepts. J Am Med Inf Assoc. 2023;30(12):1895–903. 
https:/​/doi.or​g/10.10​93/j​amia/ocad161.
50.	 Abd-Alrazaq A, AlSaad R, Alhuwail D, Ahmed A, Healy PM, Latifi S, et al. Large 
language models in medical education: opportunities, challenges, and future 
directions. JMIR Med Educ. 2023;9:e48291. https:/​/doi.or​g/10.21​96/4​8291.
51.	 Macdonald C, et al. Performance of chatgpt in generating clinical documents: 
a benchmark study. J Global Health. 2023;13, 01003. doi: ​h​t​t​p​s​:​/​/​d​o​i​.​o​r​g​/​1​0​.​7​1​
8​9​/​j​o​g​h​.​1​3​.​0​1​0​0​3​.​
52.	 Zeng C, Hu M, Sun Y. Logical rule-based reasoning for healthcare knowl­
edge graphs: current challenges and opportunities. ACM Comput Surv. 
2023;55:1–3. URL https:/​/doi.or​g/10.11​45/3​601236.
53.	 Gao L, Smith A. Think-on-graph 2.0: deep and interpretable large language 
model reasoning with knowledge graph-guided retrieval. arXiv preprint, 
2024;2407.10805. URL https:/​/ar5iv.​org/abs​/240​7.10805.
54.	 Abu-Salih B, Al-Qurishi M, Alweshah M, Al-Smadi M, Alfayez R, Saadeh H. 
Healthcare knowledge graph construction: a systematic review of the state-of-the-art, open issues, and opportunities. J Big Data. 2024;11:112–50. URL 
https:/​/doi.or​g/10.11​86/s​40537-024-00562-9. ​h​t​t​p​s​:​/​/​j​o​u​r​n​a​l​o​f​b​i​g​d​a​t​a​.​s​p​r​i​n​g​
e​r​o​p​e​n​.​c​o​m​/​a​r​t​i​c​l​e​s​/​1​0​.​1​1​8​6​/​s​4​0​5​3​7​-​0​2​4​-​0​0​5​6​2​-​9​.​
55.	 Singhal K, Azizi S, Tu T, Mahdavi SS, Wei J, Chung HW, et al., & Natarajan V. 
Large language models encode clinical knowledge. URL 2022. ​h​t​t​p​s​:​/​/​a​r​x​i​v​.​o​r​
g​/​a​b​s​/​2​2​1​2​.​1​3​1​3​8​. arXiv:2212.13138.
56.	 Jungmann SM, Klan T, Kuhn S, Jungmann F. Accuracy of a chatbot (ada) in the 
diagnosis of mental disorders: comparative case study with lay and expert 
users. JMIR Form Res. 2019;3(4):e13863. URL https:/​/doi.or​g/10.21​96/1​3863. 
https:/​/format​ive.jmi​r.or​g/2019/4/e13863.
57.	 Konam S, Rao S. Abridge: a mission driven approach to machine learning for 
healthcare conversation. JCB. 2021;26(2). https:/​/doi.or​g/10.59​12/j​cb994.
58.	 Schulz C, Juric D, Shamdasani J, Coste M, Wartak S, Savkov A, et al. Babylon 
health’s medical knowledge graph: why, what, and how. CEUR Workshop 
Proceedings. 2019 (p. Paper 18). volume 2849. URL ​h​t​t​p​s​:​/​/​c​e​u​r​-​w​s​.​o​r​g​/​V​o​l​-​2​8​
4​9​/​p​a​p​e​r​-​1​8​.​p​d​f​ accessed: 2025-02-23.
59.	 OneRemission. Oneremission. 2020. ​h​t​t​p​s​:​/​/​k​e​e​n​e​t​h​i​c​s​.​c​o​m​/​p​r​o​j​e​c​t​-​o​n​e​-​r​e​m​
i​s​s​i​o​n​.​
60.	 Abachaa. Mts-dialog dataset. URL. 2024. ​h​t​t​p​s​:​/​/​g​i​t​h​u​b​.​c​o​m​/​a​b​a​c​h​a​a​/​M​T​S​-​D​i​
a​l​o​g​.​
61.	 Anonymous. Disease symptoms and patient profile dataset. URL 2024. ​h​t​t​p​s​:​/​
/​w​w​w​.​k​a​g​g​l​e​.​c​o​m​/​d​a​t​a​s​e​t​s​/​u​o​m​1​9​0​3​4​6​a​/​d​i​s​e​a​s​e​-​s​y​m​p​t​o​m​s​-​a​n​d​-​p​a​t​i​e​n​t​-​p​r​
o​f​i​l​e​-​d​a​t​a​s​e​t​ accessed: 2024-10-07.
62.	 Hash J, Bowen P, Johnson L, Smith C, Steinberg D. An introductory resource 
guide for implementing the health insurance portability and accountability 
act (hipaa) security rule. 2005.
63.	 Nussbaum Z, Morris JX, Duderstadt B, Mulyar A. Nomic embed: train­
ing a reproducible long context text embedder. 2024. arXiv preprint 
arXiv:2402.01613.
64.	 OpenAI. Pricing. URL 2024. https://openai.com/pricing/ Accessed: 
2024-07-30.
65.	 Chroma. Chroma. URL. 2024. https://www.trychroma.com/ Accessed: 
2024-07-30.
Publisher’s Note
Springer Nature remains neutral with regard to jurisdictional claims in 
published maps and institutional affiliations.

---
