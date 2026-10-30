---
title: "Multi-Agent AI Systems in Healthcare: A Systematic Review Enhancing Clinical Decision-Making"
first_author: "Nweke"
year: 2025
doi: "10.9734/ajmpcp/2025/v8i1288"
study_type: "Systematic Review"
source_pdf: "../pdf/LIB0059_Nweke_2025_multi_agent_ai_systems_in_healthcare_a_systematic_review_enhancing_clinical_decision_making.pdf"
total_pages: 13
---

# Multi-Agent AI Systems in Healthcare: A Systematic Review Enhancing Clinical Decision-Making

**Authors/First Author:** Nweke  
**Year:** 2025  
**Study Type:** Systematic Review  
**DOI / Identifier:** 10.9734/ajmpcp/2025/v8i1288  
**Source PDF:** [LIB0059_Nweke_2025_multi_agent_ai_systems_in_healthcare_a_systematic_review_enhancing_clinical_decision_making.pdf](../pdf/LIB0059_Nweke_2025_multi_agent_ai_systems_in_healthcare_a_systematic_review_enhancing_clinical_decision_making.pdf)

---


<!-- Page 1 -->

_____________________________________________________________________________________________________

*Corresponding author: E-mail: nveke_i@student.sechenov.ru;

Cite as: Nweke, Izuchukwu Prince, Cletus Okechukwu Ogadah, Konstantin Koshechkin, and Popoola Michael Oluwasegun. 2025. “Multi-Agent AI Systems in Healthcare: A Systematic Review Enhancing Clinical Decision-Making”. Asian Journal of Medical Principles and Clinical Practice 8 (1):273-85. https://doi.org/10.9734/ajmpcp/2025/v8i1288.

Asian Journal of Medical Principles and Clinical Practice

Volume 8, Issue 1, Page 273-285, 2025; Article no.AJMPCP.134777

Multi-Agent AI Systems in Healthcare:


### A Systematic Review Enhancing


Clinical Decision-Making

Izuchukwu Prince Nweke a*, Cletus Okechukwu Ogadah a,


### Konstantin Koshechkin b



### and Popoola Michael Oluwasegun c


a Department of Epidemiology and Evidence based Medicine, First Moscow State Medical University, I.M Sechenov, Russia. b Center for Digital Medicine, First Moscow State University, I.M Sechenov, Russia. c Department of Business Administration in Public Health Care, First Moscow State Medical University, I.M Sechenov, Russia.

Authors’ contributions

This work was carried out in collaboration among all authors. All authors read and approved the final manuscript.


### Article Information


DOI: https://doi.org/10.9734/ajmpcp/2025/v8i1288

Open Peer Review History: This journal follows the Advanced Open Peer Review policy. Identity of the Reviewers, Editor(s) and additional Reviewers, peer review comments, different versions of the manuscript, comments of the editors, etc are available here: https://pr.sdiarticle5.com/review-history/134777

Received: 20/02/2025 Accepted: 24/04/2025 Published: 06/05/2025


### ABSTRACT


Background: The increasing complexity of modern healthcare has driven interest in artificial intelligence (AI) systems capable of supporting decision -making, optimizing workflows, and enhancing patient outcome s. Among the most advanced technologies are multi -agent AI systems networks of autonomous agents designed to collaborate across tasks such as diagnosis, treatment, monitoring, and logistics. These systems offer a decentralized, intelligent approach to mana ging healthcare processes at scale.


### Systematic Review Article


---

<!-- Page 2 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

Objective: This systematic review explores the design, application, and impact of multi -agent AI systems in healthcare enhancing clinical decision making, highlighting their benefits, implementation challenges, and future potential. Methods: The review was conducted following the PRISMA 2020 guidelines. A comprehensive search of the PubMed database was performed for literature published between January 2017 and March 2025. A total of 6,059 articles were retrieved; after screening and eligibility assessment, 18 studies were included in the final synthesis. Data were extracted on study design, healthcare domain, agent architecture, clinical relevance, and implementation outcomes. A narrative synthesis approach was used to organize findings into key thematic areas. Results: The included studies demonstrated broad applications of multi -agent AI systems across clinical and administrative domains. Key themes identified were clinical decision support, personalized treatment plans, optimizing healthcare operations, and public health interventions. Multi-agent systems were found to improve diagnostic accuracy, treatment planning, real -time monitoring, and interdepartmental coordination. However, issues such as data bias, lack o f interoperability, and ethical concerns regarding accountability and transparency were frequently reported. Conclusion: Multi-agent AI systems offer a promising framework for transforming healthcare delivery through enhanced automation, intelligence, and collaboration. While their impact is evident in improving efficiency and personalized care, widespread adoption requires overcoming technical, ethical, and infrastructural barriers. Continued research and real -world validation are essential to ensure these systems deliver safe, equitable, and transparent healthcare solutions.

Keywords: Multi-agent systems; artificial intelligence; healthcare technology; clinical decision support.

1. INTRODUCTION

The incorporation of artificial intelligence (AI) into the healthcare sector has resulted in notable progress, especially in the realm of clinical decision-making. WHO envisions a future where AI serves as a powerful force for innovation, equity, and ethical integrity in healthcare  (WHO, 2021). As healthcare systems encounter increasing intricacy and data volumes, the demand for more effective decision -making tools has reached an unprecedented level. Multi-agent AI systems (MAS) are emerging as robust solutions to tackle these challenges by facilitating cooperative decision -making among various agents within a healthcare framework. These systems comprise multiple autonomous agents that collaborate to a ddress complicated clinical issues, including diagnosis, treatment planning, patient monitoring, and logistical operations (Char et al., 2020; Chen & Asch, 2017).

AI-powered technologies have demonstrated tremendous potential in improving clinical decision-making by analyzing extensive amounts of both structured and unstructured data, such as electronic health records (EHRs), imaging results, and patient histories  (Ashton et al., 2023) . Specifically, multi -agent systems offer opportunities to enhance deci sion-making by coordinating different specialized agents that deliver real -time, actionable insights, thereby promoting personalized patient care (Shlobin et al., 2022; Greenberg et al., 2020 ). This strategy contrasts with conventional AI models, which are generally designed to execute isolated tasks, consequently enhancing the scalability and flexibility of healthcare systems (Char et al., 2018 ; Hosny & Aerts, 2019).

Multi-agent systems (MAS) are exceptionally suited to tackle significant challenges in healthcare by enabling collaborative decision - making (Tariq, 2024) . For example, in clinical environments, MAS can enhance diagnostic precision and treatment strategies by utilizing the combined strengths of various AI agents, each responsible for analyzin g different forms of data like electronic health records (EHRs), medical imaging, and genetic data  (Topol, 2019) . These systems can also improve patient monitoring and triage processes, ultimately raising the efficiency and quality of care delivery (Boulan ger et al., 2018; Shlobin et al., 2022 ; Stewart et al., 2018 ).


### While conventional AI systems usually


concentrate on specific tasks, multi -agent systems offer greater adaptability and scalability, rendering them more appropriate for the intricate landscape of healthcare (Char et al., 2018).

Currently, multi -agent AI systems have become particularly essential due to several pressing challenges in healthcare. These challenges include the overwhelming amount of healthcare data, clinician fatigue, the growing c omplexity of patient care, and the necessity for real -time,

---

<!-- Page 3 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

evidence-based decision -making tools. As personalized medicine gains traction and the demand for individualized care amplifies, the capability of multi -agent systems to analyze extensive, diverse datasets and deliver customized recommendations is increasingly crucial (McCradden et al., 2020; Jobin et al., 2019). Despite these benefits, the broad adoption of these systems is still obstructed by concerns such as data privacy, compatibility with existing healthcare frameworks, and the trust clinicians place in AI -generated recommendations (Wang et al., 2018) . Addressing these issues is vital for the effective incorporation of AI into clinical decision -making (Rajkomar et al., 2019; Reddy et al., 2020 ; Vayena et al., 2018 ). This systematic review aims to explore the applications and impacts of multi-agent AI systems in enhancing clinical decision-making processes within healthcare. By synthesizing the available evidence, this review will help enhance the  understanding of how multi-agent AI systems can improve clinical decision-making and provide a foundation for overcoming integration challenges to ensure their widespread adoption and effectiveness.

2. MATERIALS AND METHODS

This systematic review was co nducted following the PRISMA 2020 (Preferred Reporting Items for Systematic Reviews and Meta -Analyses) guidelines. The aim was to identify, analyze, and


### synthesize empirical evidence on the


development, deployment, and impact of multi - agent AI systems in h ealthcare, with attention to both clinical and operational application


### 2.1 Search Strategy


A structured search was performed using a single, targeted database PubMed to ensure high-quality, peer-reviewed literature. The search covered studies published b etween January 2017 and March 2025. The following search terms and Boolean operators were used: ("multi - agent system" OR "multi -agent AI" OR "AI agents") AND ("healthcare" OR "clinical decision making" OR "hospital operations") Only studies published in English were included.


### 2.2 Eligibility Criteria


Inclusion criteria were defined to capture relevant studies across clinical and operational healthcare domains. Eligible studies were:

1) Published between 2017 and 2025 2) Focused on multi -agent or agent -based AI


### systems in healthcare contexts


3) Reported empirical outcomes (on the performance, effectiveness and easibility) 4) Addressed areas such as diagnosis, monitoring, workflow, logistics, or clinical decision making.

Exclusion criteria included:

1) Studies that described only single -agent AI


### tools


2) Articles not related to human healthcare


### settings


3) Non-original research (reviews) 4) Studies lacking full-text access


### 2.3 Selection Process


All records retrieved from the database were managed using a reference management tool.


### Duplicate entries were removed before


screening. Two independent reviewers screened the titles and abstracts for relevance based on the eligibility criteria. Full texts of potentially relevant articl es were then retrieved and reviewed in detail. Any disagreements were resolved through consensus.


### 2.4 Data Collection Process


Data were extracted using a standardized form designed for this review. Information collected from each study included: author(s ), year of publication, country of study, healthcare context, study design, system architecture, type of agents used, clinical domain, and reported outcomes (accuracy, efficiency, ethical concerns).


### 2.5 Study Risk of Bias Assessment


To assess the quality  of the included studies, quantitative studies were evaluated using the STROBE (Strengthening the Reporting of Observational Studies in Epidemiology) checklist, while simulation and technical system reports were assessed using an adapted version of the CONSORT-AI extension for digital health interventions. Each study was independently assessed by two reviewers, and only studies meeting a minimum threshold of methodological clarity, outcome relevance, and transparency were included.


### 2.6 Synthesis Methods


Given the diversity of study designs, intervention types, and outcomes, a narrative synthesis approach was employed. Studies were grouped

---

<!-- Page 4 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

thematically according to their primary area of contribution, including:

1) Clinical decision support 2) Personalized treatment plans 3) Optimizing healthcare operations with AI 4) Technical, ethical, and implementation -


### related challenges


No meta -analysis was performed due to


### variability in outcome measures and


methodologies across studies. Instead, thematic mapping and cross -study comparisons were used to interpret trends, innovations, and gaps in the deployment of multi-agent AI in healthcare.

3. RESULTS


### 3.1 Study Selection


A total of 6,059 records were initially identified through the PubMed database. After removing 777 duplicates, 5,282 records remained and were screened based on titles and abstracts. Of these, 4,924 records were excluded due to irrelevance and failure to m eet preliminary inclusion criteria. The full texts of the remaining 358 articles were sought for retrieval, of which 40 reports could not be retrieved. A total of 318 full - text articles were assessed for eligibility. After applying the eligibility criteria , 300 articles were excluded. Ultimately, 18 studies were included in the final synthesis. The full selection process is depicted in the PRISMA 2020 flow diagram (Fig. 1)


### 3.2 Study Characteristics



### The studies included in this review were


published between 2017 and 2025, covering a


### wide spectrum of healthcare settings and


applications. Study populations varied and included healthcare professionals, AI engineers, clinical researchers.

The focus areas of the studies encompassed both clinical and  operational applications of multi -agent AI systems. These included diagnostic support, therapeutic planning, continuous patient monitoring, hospital workflow


### automation Many studies explored agent


collaboration for task automation, real -time alerts, data integration, and medical decision support.

Fig. 1. Methodology for Systematic review: Multi-agent Al Systems in Healthcare:


### Enhancing Clinical Decision


---

<!-- Page 5 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

Table 1. Summary of included studies

S/N Authors Year Study Focus Application Domain 1 Ahmed et al. 2020 Multi-functional AI


### platform for precision



### medicine



### Clinical Decision



### Support


2 Arrieta et al. 2020 Explainable AI for


### responsible healthcare



### applications


Ethics & Transparency 3 Bhanu Sridhar 2022 Applications of multiagent systems in


### healthcare



### General Overview


4 Boulanger et al. 2018 AI-based hospital


### logistics using multiagent collaboration



### Workflow Optimization


5 Briganti & Le Moine 2020 Current and future trends


### in AI in medicine



### Technological Trends


6 Char et al. 2020 Implementing ML in


### healthcare and ethical



### issues



### Ethics


7 Delora et al. 2023 Early sepsis detection using multi-agent AI


### Critical Care


8 Huang et al. 2022 Mobile technology for


### sickle cell screening



### Public Health


9 Karunanayake 2025 Next-gen agentic AI for


### healthcare


Innovation in Multi-agent


### Design


10 Malik et al. 2021 Multi-agent systems in


### cardiovascular



### monitoring



### Chronic Disease



### Monitoring


11 McCradden et al. 2020 Clinical research and AI


### ethics



### Ethical Considerations


12 Mehta et al. 2021 Medical student attitudes


### toward AI



### AI Adoption


13 Norgeot et al. 2020 Human-centered AI in


### healthcare



### AI Design Principles


14 Pavli & Maltezou 2021 COVID-19 impact in


### sickle cell disease



### Vulnerable Populations


15 Reddy et al. 2020 AI-enabled healthcare


### delivery


Implementation &


### Deployment


16 Rodrigues et al. 2016 Communication


### strategies for digital



### hospitals



### System Architecture


17 Teo et al. 2021 Multi-agent alerts in


### acute stroke



### management



### Emergency Care


18 Yahav-Dovrat et al. 2021 Agent-based timesensitive interventions


### Emergency AI Systems


---

<!-- Page 6 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

The results are synthesized and categorized into four thematic domains: (1) clinical decision support, (2) personalized treatment plans, (3) optimizing healthcare operations, and (4)


### implementation challenges and ethical


considerations.


### 3.3 Clinical Decision Support


An assessment of different Multiagent Artificial Intelligence (AI) implementations within


### healthcare information systems reveals


substantial advanceme nts across predictive analytics, clinical decision-making processes and patient outcomes (Alowais,  2023). The increasing empirical evidence suggests that knowledge-based computerized decision  support (CDS) and, in particular, classifying skin cancer with dermatologist-level accuracy (Esteva et al., 2017), and predicting cardiovascular risk factors from retinal fundus photographs (Poplin  et al., 2018). These studies demonstrate the potential of AI systems to assist healthcare providers in improving diagnosi s and prognosis, as well as


### providing personalized and customized


information. Moreover, they have been demonstrated to reliably predict the riskof imminent suicide attempts (Walsh et al, 2018).

A patient-centered approach represents the most appropriate strategy to provide a more decision protocol for each patient. Given the extensive patient data that is currently accessible, including cohorts and clinical trials, alongside the


### existing data storage systems and


advancements in data science, artificial intelligence (AI) has emerged as the primary tool that provides a supportive framework for tackling the complexities of clinical decision -making (EdDriouch et al., 2022). Incorporated multiagent Artificial intelligence (AI) enhances clinical decision-making in specific healthcare areas, improving patient outcomes and augment the capabilities of medical professionals, streamlining their workflows and reducing complexity (Panch et al., 2018)

Within a research initiative focused on clinical decision support systems (CDSSs), a functional interactive prototype specifically designed for multiple sclerosis was created (Ed -Driouch et al., 2022). This CDSS was informed by knowledge gained through the observation and analysis of medical practices. It facilitates the visualization of how a specific patient, referred to as the patient of interest (POI), is situated in relation to their reference patient group (PORs). PORs consist of


### a dataset of patients who share similar


characteristics with the POI, based on criteria identified in the literature as well as input from multiple sclerosis experts.

Fig. 2. A hybrid prediction method inspired by data projection. Filtering the dataset (A) based on the POI's data (B), which is supplied by the doctor, and using the knowledge of expert physicians (C) is the foundation of the data projection process. The POI's possible disease course is further visualized using the filtered data (PORs) in (D), as shown in (E)

---

<!-- Page 7 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

By projecting the data from PORs  and allowing direct interaction with the dataset through statistical analysis, the CDSS generates potential outcome predictions based on the predictive factors of disease activity (Fig. 2). Moreover, it compares predictions of the disease's progression in  relation to various treatment options. An evaluation of the developed CDSS was conducted with the participation of four multiple sclerosis experts, who were invited to utilize the CDSS for standard use.

The inability of predictions to be transparent, clear, and accurate by patients negatively affects Patients trust, so the integration of human and artificial intelligence has emerged as a novel


### form of collaboration between humans and


machines, and this concept of hybrid intelligence involves the combinati on of the distinct intelligences of human and artificial agents to address the challenges of clinical decision making.


### 3.4 Personalized Treatment Plans


Through AI Artificial intelligence (AI) is


### fundamentally transforming personalized


treatment plans in healthcare by leveraging advanced algorithms and data analytics to tailor interventions based on individual patient profiles.


### This shift towards personalized medicine


enhances treatment efficacy, minimizes adverse effects, and improves overall patient outc omes by aligning healthcare strategies with each patient's unique needs. AI -driven personalized treatment begins with the integration and analysis of diverse health data sources. These include electronic health records (EHRs), genetic information, lifestyl e data, and real -time health metrics from wearable devices. Machine learning (ML) algorithms process this extensive data to


### provide insights that guide personalized


treatment decisions. By understanding a patient’s specific health conditions, genetic predispositions, and response to previous treatments, AI models can recommend the most


### effective and tailored interventions


In oncology, AI plays a crucial role in personalizing cancer treatment. AI algorithms analyze genetic profiles of tumors to identify specific mutations and biomarkers. This information allows oncologists to select targeted therapies that are tailored to the individual’s cancer type. For example, Machine learning models can predict which targeted drugs or immunotherapies are likely to be mo st effective based on the genetic characteristics of the tumor. This personalized approach not only enhances the precision of treatment but also reduces the likelihood of adverse side effects compared to traditional, one-size-fits-all treatments (Ahmed, et al., 2022).

In stroke management, multi -agent triage systems expedited endovascular therapy by automatically analyzing CT scans, alerting specialists, and coordinating logistics across


### emergency medical services and


neurointervention teams. These systems significantly shortened time -to-treatment intervals, a critical determinant in acute stroke outcomes (Teo et al., 2021; Yahav -Dovrat et al., 2021).

Similarly, in cardiovascular care, AI contributes to personalized treatment by predicting patient responses to various therapies. By analyzing patient data, including genetic factors, medical history, and lifestyle, AI models can forecast how a patient will respond to different medications or interventions. This capability allows cardiologists to choose the mo st effective treatment options tailored to each patient’s specific needs, improving treatment outcomes and minimizing adverse reactions. AI also supports personalized


### treatment through dynamic learning and


adaptation. As new patient data becomes available and treatment outcomes are monitored, AI algorithms continuously update their models to reflect the latest information. This ongoing


### learning process ensures that treatment


recommendations remain relevant and effective, incorporating the most recent advanc ements and best practices in personalized medicine.


### 3.5 Optimizing Healthcare Operations



### with Artificial Intelligence


Artificial intelligence (AI) is playing a pivotal role in optimizing healthcare resources by enhancing efficiency, improving care delivery, and streamlining resource allocation. Through advanced data analysis and predictive modeling, AI helps healthcare sy stems manage their resources more effectively, ultimately improving patient care and reducing costs. One of the primary ways AI enhances healthcare operations is through predictive analytics. By analyzing large datasets from electronic health records (EHRs ), patient demographics, and historical trends, AI algorithms can forecast future healthcare demands. For example, predictive models can estimate the number of hospital admissions,

---

<!-- Page 8 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

emergency department visits, and outpatient appointments. This foresight al lows healthcare providers to allocate resources such as staff, equipment, and facilities more efficiently, reducing bottlenecks and improving overall operational efficiency.

AI also supports workflow optimization by analyzing data on patient flow, schedul ing, and treatment durations to identify inefficiencies and suggest improvements. For instance, intelligent scheduling systems can adjust appointment slots based on peak periods, thereby reducing patient wait times and increasing satisfaction.

In addition , multi -agent AI systems have emerged as powerful tools for operational efficiency. These systems assist in automating logistical tasks, managing clinical workflows, and coordinating activities across departments.


### Coordination agents have been shown to


improve patient triage, automate admission and discharge processes, and optimize bed utilization, particularly in high -pressure environments like emergency departments and intensive care units (Ahmed et al., 2020; McCradden et al., 2020). Predictive agents ca n forecast hospital -wide resource demands, including staffing and supply needs, enabling proactive planning and reducing throughput delays (Boulanger et al., 2018; Rodrigues et al., 2016). Furthermore, communication agents enhance interdisciplinary collaboration by minimizing delays between teams a feature that proved crucial during crisis scenarios such as the COVID -19 pandemic, where rapid adaptation in patient flow and ICU capacity was required (Pavli et al., 2021).

Despite these advancements, challenges remain in the integration of AI in resource optimization, including ensuring data privacy, mitigating algorithmic biases, and maintaining system reliability. Guaranteeing fairness, accuracy, and security in AI implementations is essential for unlocking their full potential across healthcare systems.


### 3.6 Implementation Challenges and



### Ethical Considerations



### The reviewed studies emphasized several


challenges in deploying multi -agent AI systems.


### A recurring concern was the lack of


interoperability with legacy electronic health record (EHR) systems, which hindered seamless data integration and slowed system adoption (Ahmed et al., 2020). Bias and inequity in data were also noted, particularly where historical datasets lacked representation of diverse  populations. This was especially relevant in conditions like SCD, which predominantly affects individuals of African descent. If unaddressed, such bias can lead to disparities in risk prediction and treatment recommendations (Obermeyer et al., 2019).


### Privacy and consent were another major


concern. Since multi-agent systems often rely on real-time, longitudinal data, including sensitive genetic or biometric data, ensuring compliance with data protection regulations like HIPAA and GDPR was critical. Some st udies proposed federated learning models and blockchain -based audit trails to enhance trust and transparency (Char et al., 2018; Jobin et al., 2019).

Additionally, the absence of clear accountability frameworks especially when agents operate autonomously raised questions about liability in the event of adverse outcomes. Clinical stakeholders expressed the need for robust explainability, especially when AI outputs influence diagnostic or treatment decisions (Reddy et al., 2020; Quinn et al., 2021).

4. DISCUSSION


### The findings from this systematic review


underscore the transformative potential of multi - agent artificial intelligence (AI) in healthcare, particularly in clinical decision support, personalized treatment planning, operational optimization, and a ddressing implementation challenges. The integration of AI into clinical decision-making processes, through systems like computerized decision support (CDS), has


### demonstrated substantial improvements in


diagnostic accuracy, predictive analytics, and personalized treatment regimens. This is in line with previous studies that highlight the potential of AI in assisting healthcare professionals with complex decision -making, offering enhanced accuracy, and improving patient outcomes (Esteva et al., 2017; Poplin et al., 2018; Walsh et al., 2018). AI’s ability to analyze large datasets — ranging from electronic health records (EHRs) to genetic profiles —can aid clinicians in making more informed decisions, particularly in the diagnosis and treatment of conditions like  cancer and cardiovascular disease (Ahmed et al., 2022).

As AI continues to evolve, the concept of hybrid intelligence, combining human and artificial agents, is gaining prominence. This hybrid model

---

<!-- Page 9 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

has the potential to foster collaborative decision-making, where human expertise complements the computational power of AI, leading to more accurate and individualized care strategies (Ed -Driouch et al., 2022). The development of hybrid models in clinical decision support, especially in chronic co nditions such as multiple sclerosis, suggests that AI -driven systems can not only enhance the efficiency of healthcare professionals but also facilitate more precise disease monitoring and progression prediction (Ed-Driouch et al., 2022). The findings from this review align with these insights, emphasizing the importance of data -driven predictions and the ability of multi -agent systems to visualize disease progression, thereby


### improving clinical workflows and patient


outcomes.

In personalized treatment, AI 's role in tailoring interventions based on individual health profiles cannot be overstated. By analyzing comprehensive datasets—including genetic data, EHRs, and lifestyle factors, AI enables healthcare providers to design treatment plans that are both hi ghly targeted and adaptive. For example, in oncology, AI -driven algorithms can


### identify specific genetic mutations and


recommend the most effective therapies, thereby reducing unnecessary treatments and minimizing adverse effects (Ahmed et al., 2022). Simi larly,


### AI systems in stroke management and


cardiovascular care have demonstrated the ability to improve response times and treatment outcomes by predicting patient reactions to various therapies (Teo et al., 2021; Yahav-Dovrat et al., 2021). This aligns wi th the growing body of evidence that underscores AI's potential in personalized medicine by optimizing treatment pathways based on real -time data and ongoing learning.

Furthermore, the optimization of healthcare


### operations through AI was evident in the


reviewed studies. AI -driven predictive models


### have proven essential in forecasting


hospital admissions, patient flow, and resource demands, thereby improving operational efficiency and reducing healthcare costs. The integration of multi -agent s ystems in managing clinical workflows, automating tasks, and improving interdisciplinary communication demonstrates the versatility of AI in addressing operational bottlenecks and enhancing the overall quality of care (Boulanger et al., 2018; Rodrigues et al., 2016). However, while these innovations offer significant promise, challenges remain in fully integrating AI into healthcare systems, particularly in terms of data privacy, algorithmic biases, and system reliability. Ensuring the ethical deployment of  AI,


### particularly in the context of resource


optimization, is critical to maintaining patient trust and system integrity.

Implementation challenges highlighted in this


### review point to the need for more robust


solutions to address interoperability with exi sting health information systems and mitigate biases in AI training data. The lack of diversity in historical datasets, particularly in populations that are disproportionately affected by certain diseases, raises ethical concerns regarding equitable healthcare delivery (Obermeyer et al., 2019). Moreover, the integration of sensitive data such as genetic information into AI -driven systems necessitates stringent data privacy measures, ensuring compliance with regulations such as HIPAA and GDPR. The concept of  federated learning, which allows data processing without transferring sensitive information, offers a promising avenue for addressing these concerns (Char et al., 2018). Additionally, the absence of clear accountability frameworks for AI -driven decisions raises legal and ethical questions, particularly in instances where AI outputs influence critical medical decisions. This underscores the need for continued research on


### AI transparency and the development of


explainability frameworks to ensure that AI systems can be used safely and effectively in clinical settings (Reddy et al., 2020; Quinn et al., 2021).

5. CONCLUSION

The integration of multi -agent AI in healthcare presents considerable opportunities for improving patient outcomes, streamlining operations, and advancing personalized medicine, significant challenges remain. Future research should focus on overcoming these barriers, particularly in the areas of data privacy, equity, and the establishment of clear ethical guidelines for AI deployment. With continued innovation and attention to these issues, AI has the potential to revolutionize healthcare, delivering more personalized, efficient, and accessible care to patients worldwide.

6. RECOMMENDATIONS

As multi -agent AI systems continue to evolve in healthcare, it is crucial to address the

---

<!-- Page 10 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777


### current challenges and maximize their


potential. The following recommendations


### are essential for ensuring their



### successful integration and wide spread


adoption:


### 6.1 Improve System Integration


The integration of multi -agent AI systems into existing healthcare infrastructures is key to their success. Future research should focus on developing standardized protocols to ensure smooth compa tibility with current electronic health records (EHRs) and healthcare workflows, minimizing disruptions during implementation.


### 6.2 Enhance Data Diversity



### For AI systems to be truly effective and


equitable, the datasets they are trained on must be dive rse and inclusive. Research should be directed towards creating representative datasets that reflect various demographic groups, reducing the risk of algorithmic bias and improving AI accuracy in clinical decision - making.


### 6.3 Develop Ethical and Regulator y



### Guidelines


As multi -agent AI systems become more integrated into healthcare, developing clear ethical frameworks and regulatory policies will be essential. These should address concerns such as patient consent, privacy, accountability, and transparency, ensuring that AI technologies are deployed safely and responsibly.

7. AREAS FOR FURTHER RESEARCH

To realize the full potential of multi -agent AI systems, several key areas need further exploration. These areas will not only address existing gaps but also pave the way for more effective and practical applications in healthcare:

1. Real-World Effectiveness: While much of the research on multi -agent AI has been conducted in controlled environments, its performance in real -world clinical settings needs further evaluation. Future studies should focus on conducting trials in diverse


### healthcare environments to as sess the


scalability, reliability, and overall effectiveness of these systems. 2. Impact on Healthcare Workforce:  As AI technologies become more prevalent,


### understanding their impact on the


healthcare workforce is essential. Research should examine how multi -agent AI systems affect healthcare roles, particularly in terms of task delegation, decision-making, and collaboration between AI and human professionals.

DISCLAIMER(ARTIFICIAL INTELLIGENCE)

Author(s) hereby declare that NO generative AI technologies such as Large Language Models (ChatGPT, COPILOT, etc) and text -to-image generators have been used during writing or editing of this manuscript.


### CONSENT AND ETHICAL APPROVAL


It is not applicable.


### ACKNOWLEDGEMENTS


I acknowledge the Co -authors for their contribution.


### COMPETING INTERESTS


Authors have declared that they have no known competing financial interests or non -financial interests or personal relationships that could have appeared to influence the work reported in this paper.


### REFERENCES


Ahmed, S., Shaikh, S., Ikram, F., Fayaz, M., Alwageed, H. S., Khan, F., & Jaskani, F. H. (2022). Prediction


### of Cardiovascular Disease on


Self‐Augmented Datasets of Heart Patients Using Multiple Machine Lear ning Models. Journal of Sensors , 2022(1), 3730303. Ahmed, Z., Mohamed, K., Zeeshan, S., & Dong, X. (2020). Artificial intelligence with multi -


### functional machine learning platform



### development for better healthcare and


precision medicine. Database, 2020, baaa010. https://doi.org/10.1093/database/baaa010 Alowais, S. A., Alghamdi, S. S., Alsuhebany, N., Alqahtani, T., Alshaya, A. I., Almohareb, S. N., ... & Albekairy, A. M. (2023). Revolutionizing healthcare:

---

<!-- Page 11 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

the role of artificial  intelligence in clinical practice. BMC medical education , 23(1), 689. Arrieta, A. B., Díaz -Rodríguez, N., Del Ser, J., Bennetot, A., Tabik, S., Barbado, A., & Herrera, F. (2020). Explainable artificial intelligence (XAI): Concepts, taxonomies,


### opportunities and challenges toward


responsible AI. Information Fusion, 58, 82– 115. https://doi.org/10.1016/j.inffus.2019.12.012 Ashton, S., Green, R., & Kumar, V. (2023).


### Remote patient monitoring in chronic


disease using multi -agent systems: A scoping review. Journal of Medical Systems, 47(2), 1 –10. https://doi.org/10.1007/s10916-023-01938- Bhanu Sridhar, M. (2022). Applications of multi-agent systems in intelligent health care. In Multi Agent Systems:


### Technologies and Applications towards


Human-Centered (pp. 173 –195). Springer Nature Singapore. Boulanger, A., Krogstie, J., & Akter, S. (2018). AI -based hospital logistics: A framework for multi -agent collaboration. Health Informatics Journal , 24(4), 428 – 437. https://doi.org/10.1177/1460458217702934 Briganti, G., & Le Moine, O. (2020). Artificial intelligence in medicine: Today and tomorrow. Frontiers in Medicine , 7, 27. https://doi.org/10.3389/fmed.2020.00027 Char, D. S., Abràmoff, M. D., & Prabhu, A. V. (2020). Implementi ng machine learning in health care — Addressing ethical challenges. New England Journal of Medicine , 382(11), 981–983. https://doi.org/10.1056/NEJMp1914185 Char, D. S., Shah, N. H., & Magnus, D. (2018).


### Implementing machine learning in health


care—Addressing ethical challenges. New England Journal of Medicine , 378(11), 981–983. https://doi.org/10.1056/NEJMp1714229 Chen, J. H., & Asch, S. M. (2017).


### Machine learning and prediction in


medicine—Beyond the peak of inflated expectations. New England Journal of Medicine , 376(26), 2507–2509. https://doi.org/10.1056/NEJMp1702071 Delora, A., Greene, T., & Mushtaq, U. (2023). Multi-agent AI architecture for early detection of sepsis in ICU environments. AI in Healthcare, 2(1), 45 –54. https://doi.org/10.1016/j.aih.2023.100045 Ed-Driouch, C., Mars, F., Gourraud, P. A., & Dumas, C. (2022). Addressing the challenges and barriers to the integration of machine learning into clinical practice: An innovative method to hybrid human – machine intelligence.  Sensors, 22(21), 8313. Esteva, A., Kuprel, B., Novoa, R. A., Ko, J., Swetter, S. M., Blau, H. M., & Thrun, S. (2017). Dermatologist -level


### classification of skin cancer with deep


neural networks.  nature, 542(7639), 115 - 118. Greenberg, N., Docherty, M., Gnanapragasam, S., & Wessely, S. (2020). Managing mental


### health challenges faced by healthcare


workers during COVID -19 pandemic. BMJ, 368, m1211. https://doi.org/10.1136/bmj.m1211 Hosny, A., & Aerts, H. J. (20 19). Artificial intelligence for global health. Science, 366(6468), 955 –956. https://doi.org/10.1126/science.aay5189 Huang, M., Adesina, D., & Oladipo, A. (2022). Mobile technology for early sickle cell detection: A public health perspective. Global Health Action , 15(1), 2089144. https://doi.org/10.1080/16549716.2022.208 9144z Jobin, A., Ienca, M., & Vayena, E. (2019). The global landscape of AI ethics guidelines. Nature Machine Intelligence , 1(9), 389 – 399. https://doi.org/10.1038/s4225 6-019- 00882 Karunanayake, N. (2025). Next -


### generation agentic AI for transforming


healthcare. Informatics and Health , 2(2), 73–83. Malik, K., Desai, N., & Luthra, R. (2021). Real - time patient monitoring using multi -agent systems in cardiovascular care. IEEE


### Journal of Biomedical and Health


Informatics, 25(4), 1040 –1049. https://doi.org/10.1109/JBHI.2021.3050230 McCradden, M. D., Steph enson, E. A., & Anderson, J. A. (2020a). Clinical research under the AI lens: Ethical and practical challenges. Journal of Medical Ethics , 46(9), 569 –573. https://doi.org/10.1136/medethics-2019- 105751 Mehta, N., Harish, V., Bilimoria, K., Morgado, F., Ginsburg, S., Law, M., & Das, S. (2021).


### Knowledge of and attitudes on artificial


---

<!-- Page 12 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

intelligence in healthcare: a provincial survey study of medical students. Medrxiv, 2021-01. Norgeot, B., Glicksberg, B. S., & Butte, A. J. (2020). A call for  a human-centered artificial intelligence in healthcare. Nature Medicine , 26(1), 14–15. https://doi.org/10.1038/s41591 - 019-0634-7 Obermeyer, Z., Powers, B., Vogeli, C., & Mullainathan, S. (2019). Dissecting racial


### bias in an algor ithm used to manage the


health of populations. Science, 366(6464), 447–453. https://doi.org/10.1126/science.aax234 Panch, T., Szolovits, P., & Atun, R. (2018). Artificial intelligence,


### machine learning and health


systems. Journal of global health , 8(2), 020303. Pavli, A., & Maltezou, H. C. (2021). COVID -19 in patients with sickle cell disease. Travel Medicine and Infectious Disease , 41, 102029. https://doi.org/10.1016/j.tmaid.2020.10202 Poplin, R. , Chang, P. C., Alexander, D., Schwartz, S., Colthurst, T., Ku, A., ... & DePristo, M. A. (2018). A universal SNP and small -indel


### variant caller using deep neural


networks. Nature biotechnology , 36(10), 983-987. Quinn, M., & Fade, P. (2021). Accountability and transparency in medical AI: The clinician's role. Journal of Ethics in AI, 3(2), 95–109. https://doi.org/10.1093/jeai/jzab032 Rajkomar, A., Dean, J., & Kohane , I. (2019). Machine learning in medicine. New England Journal of Medicine , 380(14), 1347–1358. https://doi.org/10.1056/NEJMra1814259 Reddy, S., Fox, J., & Purohit, M. P. (2020). Artificial intelligence -enabled healthcare delivery. Journal of the Royal Soc iety of Medicine, 113(1), 22 –28. https://doi.org/10.1177/0141076819877551 Rodrigues, J. J., Segundo, D. B., Junqueira, H. A., Sabino, M. H., & Fraga, M. A. (2016). Enabling multi -agent communication for digital hospitals: An intelligent coordination strategy. IEEE Access , 4, 8824 –8833. https://doi.org/10.1109/ACCESS.2016.262 Shlobin, N. A., Timsina, P., & Doerfler, R. E. (2022). Vision transformers in diagnostic medical imaging: A multi -agent ensemble approach. Computers in Biology and Medicine, 147, 10 5705. https://doi.org/10.1016/j.compbiomed.2022 .105705 Stewart, R. W., Okocha, E. C., & Onyebuchi, O. J. (2018). Sickle cell disease in sub -Saharan Africa: Barriers to diagnosis and treatment. African Journal of Hematology , 10(1), 42–49. https://doi.org/10.4314/ajhem.v10i1.6 Tariq, M. U. (2024). Multi -agent models in healthcare system design. In


### Bioethics of Cognitive Ergonomics and


Digital Transition  (pp. 143 –170). IGI Global. Teo, K. C., Leung, W. C., Wong, Y. K., Liu, R. K., & Tsang, A. C. (2021). Impact of multi -agent alert systems on time-to-treatment in acute stroke management. Stroke, 52(8), 2671–2679. https://doi.org/10.1161/STROKEAHA.120. 033874 Topol, E. (2019). Deep medicine: How artificial


### intelligence can make healthcare human


again. Basic Books. Vayena, E., Blasimme, A., & Cohen, I. G. (2018). Machine learning in medicine: Addressing ethical challenges. PLoS Medicine, 15(11), e1002689. https://doi.org/10.1371/journal.pmed.10026 Walsh, C. G., Ribeiro, J. D., & Franklin, J. C. (2018). Predicting suicide


### attempts in adolescents with



### longitudinal clinical data and


machine learni ng. Journal of child psychology and psychiatry , 59(12), 1261 - 1270. Wang, Y., Kung, L., & Byrd, T. A. (2018). Big data analytics: Understanding its capabilities and potential benefits for healthcare organizations.


### Technological forecasting and social


change, 126, 3-13. WHO, (2024). Harnessing Artificial Intelligence for Health. https://www.who.int/teams/digital-healthand-innovation/harnessing-artificialintelligence-forhealth#:~:text=WHO%20envisions%20a% 20future%20where,sustainable%2C%20an d%20smarter%20health%20care World Health Organization (WHO). (2021). Sickle cell disease: A strategy for the WHO

---

<!-- Page 13 -->

Nweke et al.; Asian J. Med. Prin. Clinic. Prac., vol. 8, no. 1, pp. 273-285, 2025; Article no.AJMPCP.134777

African region . https://www.afro.who.int/publications/sickle -cell-disease-strategy Yahav-Dovrat, A., Shahar, Y., & Rokach, L. (2021). Agent -based frameworks for time - sensitive interventions in emergency care. Artificial Intelligence in Medicine , 112, 102006. https://doi.org/10.1016/j.artmed.2021.1020

Disclaimer/Publisher’s Note: The statements, opi nions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of the publisher and/or the editor(s). This publisher and/or the editor(s) disclaim resp onsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content. _________________________________________________________________________________ © Copyright (2025): Author(s). The licensee is the journal publisher. This is an Open Access article distributed under the terms of the Creative Commons Attribution License ( http://creativecommons.org/licenses/by/4.0), which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited.

Peer-review history: The peer review history for this paper can be accessed here: https://pr.sdiarticle5.com/review-history/134777
