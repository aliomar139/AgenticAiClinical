---
title: "A Precise Survey on Multi-agent in Medical Domains"
first_author: "Alshehri"
year: 2023
doi: "nan"
study_type: "Survey"
source_pdf: "../pdf/LIB0032_Alshehri_2023_a_precise_survey_on_multi_agent_in_medical_domains.pdf"
total_pages: 11
---

# A Precise Survey on Multi-agent in Medical Domains

**Authors/First Author:** Alshehri  
**Year:** 2023  
**Study Type:** Survey  
**DOI / Identifier:** nan  
**Source PDF:** [LIB0032_Alshehri_2023_a_precise_survey_on_multi_agent_in_medical_domains.pdf](../pdf/LIB0032_Alshehri_2023_a_precise_survey_on_multi_agent_in_medical_domains.pdf)

---


<!-- Page 1 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 999 | P a g e www.ijacsa.thesai.org A Precise Survey on Multi-agent in Medical Domains Arwa Alshehri1, Fatimah Alshahrani2, Dr. Habib Shah3 Department of Computer Sciences-College of Sciences and Arts, King Khalid University, Al-Majarda, Saudi Arabia1 Department of Computer Sciences-College of Computer Sciences, King Khalid University, Abha, Saudi Arabia2, 3


### Abstract—Agent technology has provided many opportunities


to improve the human standard of life in recent decades, starting from social life and moving on to business intelligence and tackling complicated communication, integration, and analysis challenges. These agents play an important role in human health from diagnosis to treatment. Every day, sophisticated agents and expert systems are being developed for human beings. These agents have made it easier to deal with common diseases and provide high accuracy with less processing time. However, they also have some challenges in their domain, especially when dealing with complex issues. To handle these challenges, the domain has beco me characterized by distinctive and creative methodologies and architectures. This survey provides a review of medical multi -agent systems, including the typical intelligent agents, their main characteristics and applications, multi -agent systems, and chal lenges. A classification of multi -agent system applications and challenges is presented, along with references for additional studies. For researchers and practitioners in the field, we intend this paper to be an informative and complete resource on the medical multi-agent system. Keywords—Artificial intelligence; agent systems; multi -agent


### systems


I. INTRODUCTION Agent-based systems are one of the most exciting and essential fields of research that appeared in information technology in the 1990s  [1]. Multi-agent systems (MAS) are significant and active research areas in artificial intelligence (AI). They combine several agents that collaborate, cooperate, negotiate, and communicate in a shared environment to pursue specific high-level objectives. MAS research contains a broad scope of technical issues, including how to develop MAS to help encourage actions in agents, design algorithms that enable agents to accomplish a set of objectives, knowledge exchange and co mmunications between agents . Their various approaches can be used to handle a multitude of applications, including industrial applications, commercial applications, entertainment, and medical applications [2][3]. In recent years, the world population has grown significantly, increasing the requirements of people and organizations in many sectors. One of the most critical sectors is healthcare, which plays a vital role in our society. However, medical centers, such as hospitals and medical laboratories, need help with dealing with this expansion and organizing the tasks between their departments. Collaborative and integrated systems such as MAS can  be considered flexible solutions to these kinds of issues. Different health areas have used these systems for many purposes, such as home health care, eHealth services, patient monitoring, disease diagnosis, and other issues that can be managed using multiple agents. Our motivation in this paper is to provide an overview of multi, single, and sophisticated intelligent agent technologies in the medical domain, allowing the reader to fully grasp this large field. To do so, we first provide a comprehensive vi ew of the agent’s systems by defining the agents and outlining some of their main features and applications. Second, we discuss AI and MAS for the medical sector and review various recent studies in this area. The main contributions of this paper are:  A de tailed survey was conducted on agent -based technology.  The MAS applications in the healthcare field were covered in five different domains. These are management and organization, decision -making support, data management, remote care,  and disease diagnoses.  The most recent studies (published from 2015 to 202 2) were reviewed and presented. Overall, the MAS background, achievements, and research challenges have been discussed in detail in each corresponding section. The rest of this paper is organized as follo ws. The second section introduces artificial agents and their various applications. Sections III and IV provide a general discussion of MAS and their key characteristics and of AI in healthcare. Section V is a comprehensive discussion of recent studies in medical MAS in different subfields. Moreover, the reviewed papers have been summarized and are presented in tabular form. Section VI discusses the challenges of using MAS in this field, and finally, Section VII concludes the review. II. ARTIFICIAL AGENTS The a gents, their main characteristics, the diversity of environments, and the variety of agent types will be discussed in this section. A. Intelligent Agents Multiple definitions of agents have been proposed in the literature, arising from various application -specific aspects of their use. The agent can be defined as ―anything that can be viewed as perceiving its environment through sensors and acting upon that environment through actuators,‖ as illustrated in Fig. 1 [4].

---

<!-- Page 2 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1000 | P a g e www.ijacsa.thesai.org

Fig. 1. Agents interact with environments through sensors and actuators. Furthermore, a generalized definition of the agent was presented in [5]: The authors defined an agent as ―an entity which is placed in an environment and senses different parameters that are used to make a decision based on the entity’s goal. Based on this decision, the entity performs the necessary action on the en vironment.‖ The preceding definition has four keywords that can be further expanded upon.  Entity: This represents the type of agent. The agent can be software, hardware, or a combination of software and hardware.  Environment: The agent's surroundings are r eferred to as the environment.  Parameters: Parameters relate to the various types of data that an agent can get from its environment.  Action: Each agent has the ability to take action that causes changes in its environment. Table I presents some examples of agent types discussed in [4], as well as descriptions of their environment s, actuators and sensors. TABLE I. EXAMPLES OF AGENT TYPES


### Agent Type Environment Actuators Sensors



### Taxi driver


Roads, other traffic, pedestrians,


### customers


Steering, accelerator, brake, signal, horn, display Cameras, sonar, speedometer, GPS, odometer, accelerometer,


### engine sensors



### Medical



### diagnosis



### system


Patient, hospital,


### staff



### Display of


questions, tests, diagnoses, treatments,


### referrals



### Keyboard entry of


symptoms, findings, patient’s


### answers



### Satellite



### image



### analysis



### system



### Downlink from



### orbiting satellite



### Display of scene



### categorization Color pixel arrays



### Interactive



### English



### tutor


Set of students,


### testing agency



### Display of


exercises, suggestions,


### corrections



### Keyboard entry


The agent’s environment can be physical, such as the control system, or computing systems, such as data sources and computing sources [6].  Moreover, Russell and Norvig (1995) recommended a categorization of environmental properties, as presented in Fig. 2.  Accessible versus inaccessible: Accessibility refers to the ability of an agent to obtain comprehensive, precise, and up -to-date information from its environment. In this sense, the majority of real -world environments (such as the common physical world and the Internet) are inaccessible.  Deterministic versus non-deterministic: A deterministic environment is one in which each action has a specific predetermined impact, and there is no ambiguity about the state that will emerge from that action.  Static versus dynamic: Static environments are those in which changes can only happen d ue to the agent’s actions. On the other hand, a dynamic environment is affected by other processes and changes in directions that are outside the agent’s control.  Discrete versus continuous: If an environment has a definite, limited number of activities an d percepts, it is discrete. In contrast, a continuous environment, such as a moving agent in a physical environment, impacts the agent’s state by a continuous function. The agent can be considered an intelligent agent when it meets its design objectives wi th flexible and  autonomous action [7]. Flexibility has been summarized by [8] into three concepts. First, reactivity occurs when the agent can perceive and respond to its environment. Second, the agent shows a goal-oriented attitude, which is known as pro -activeness. Finally, there is social ability, allowing the agent to interact with other agents.

Fig. 2. Agent’s environment types.

---

<!-- Page 3 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1001 | P a g e www.ijacsa.thesai.org B. Applications of Agents Agent applications can be variously categorized by the type of agent, the technology used to implement the agent, or the application domain. The applications, based on the domain type, have been classified by [2] as Industrial Applications, Commercial Applications, Medical Applications, and Entertainment. Fig . 3 shows some examples of these applications for each domain.

Fig. 3. Examples of some agent applications. III. MULTI-AGENT SYSTEMS Generally, an agent can operate alone due to autonomy; however, the actual worth of agents can be increased when they collaborate with other agents. This has led to the creation of the MAS concept, in whi ch two or more agents collaborate to solve a complex problem. Multi -agent systems can be defined as abstractions that can encapsulate the core of several software systems in varying degrees of detail [9]. The agents in these systems are autonomous entities that respond to input from humans and robots in a variety of possible contexts. Additionally, these systems accept information from various sources, including human and autonomous ones, and then respond with a computational stra tegy based on cross - referencing all the available data [10]. The MAS mainly consists of a collection of agents (Ag1, Ag2, etc.) and a set of potential environmental states in the form of a pair (A and Env) [11]. Fig. 4 presents the main characteristics of the MAS environment. The MAS is an effective way to fix complicated activities because of its key characteristics, such as efficiency, relatively low cost, adaptability, and dependability [5]. Moreover, its effectiveness originates from the underlying distribution of resources, which divides a complicated task into several subtasks, each allocated to a different agent [12]. Additionally, the MAS can be classified based on features such as [5]:  Leadership: The MAS can be categorized as leader - follow or leaderless based on the presence or absence of the leader agent (an agent that establishes objectives and tasks for other agents based on one primary goal).  Mobility: An agent can be either mobile or static, based on its dynamicity. A mobile agent can move throughout the environment. Moreover, it can be hosted by other agents. On the other hand, a static agent remains in one place.  Delay Consideration: Agents may face man y delay sources while performing tasks. Based on this feature, the agents that take the delay sources into account have been classified as delay agents, while those that suggest that there are no sources of delay are known as without delay agents.  Heterogeneity: MAS can be either homogeneous or heterogeneous. The heterogeneous MAS includes agents with a variety of properties, whereas a homogeneous MAS contains agents with the same features and functionalities.  Topology: Based on the agents’ locations and re lations, the MAS can have either a static or a dynamic topology. In the former the agents’ positions and locations remain fixed, while in the latter they continuously change; agents may move or leave, and they may be combined with other MAS.

Fig. 4. Characteristics of the MAS environment [13]. IV. AI IN HEALTHCARE Recently, the use of AI has increased across all industries. As a result, AI has the potential to significantly change the field of medicine, thereby benefiting both patients and practitioners [14]. A. Benefits of AI in Healthcare Field Artificial intelligence helps doctors streamline tasks, improve operational efficiencies, and simplify complex procedures. For instance, AI systems have significantly increased efficiency for radiography tasks, such as cardiac function assessment [15][16] and mammography interpretation [17][18]. In the field of pathology, there are still issues with how to quickly and automatically assess and determine an appropriate diagnosis from practical patholog y images when the situation necessitates an immediate fix.  Accordingly, AI has made significant progress in this field [19], and many scholars have improved blueprints in this regard, such as : [20], [21], [22], and [23]. Moreover, AI has made significant progress in diagnosing diseases, including several cancer types, such as gastrointestinal cancer [24], breast cancer [25], and colorectal cancer [26]. Another AI field, medical expert systems (ES), completes rather commonp lace tasks in medical diagnostics [27]. The ES can be defined a s ―a computer program capable of automating decisions by asking questions and providing

---

<!-- Page 4 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1002 | P a g e www.ijacsa.thesai.org answers or conclusions‖ [28].  Medical expert systems were created out of the need to assist with diagnosis and treatment of ailments. They can also inform and notify doctors and patients [29]. Examples of well -known ES include the following:  MYCIN [30]: a computer -based system used to diagnose patients with bacterial infections.  DERMIS [31]: a prompting system to diagnose skin disease.  GIDEON [32]: a computerized system designed to diagnose patients with infectious etiology diseases.  PNEUMONIA [33]: an improved system to diagnose community-acquired pneumonia. In addition to diagnostic tasks, the recent development of AI has led to a significant improvement in the drug industry, in which it has played a role in the assembly and discov ery of novel drugs [34][35]. B. Drawbacks of AI in the Healthcare Field Despite AI’s great benefits in hea lth care, such as helping doctors diagnose diseases, saving time, and reducing costs, many studies have shown that defects can result from the employment of AI in the medical field, and some studies consider AI a disruptive tool  [36]. For example, the authors of [37] showed multiple aspects of AI’s limitations:  Data Collection Issue: It is known that some AI techniques, such as machine learning (ML) and deep learning (DL), require massive amounts of data to learn and produce accurate predictions. However, information acce ssibility in the healthcare sector may be challenging [38] since most are confidential.  Social Concerns: The widespread use of AI always generates many concerns among health practitioners, as many believe they may lose their jobs and be replaced by AI tools and technologies.  Clinical Implementation Conc erns: Trust in AI -based medications is not completely possible due to the lack of empirical data that could validate these medications, which was an obstacle to successful deployment.  Ethical Concerns: Due to the lack of universal guidelines for the moral use of AI and ML in healthcare, there is still debate about how far AI may be ethically used in the medical domain. V. MAS IN HEALTHCARE Currently, MAS are used for many purposes in the medical field. These systems  decrease the workload of healthcare professionals and gather data about a single patient from many specialties to enable them to make more accurate  decisions [39]. Many other factors, as provided by  [40], help to ex plain the benefits of using MAS in healthcare.  MAS’s components could operate on various machines spread throughout many locations. Each agent may have access to some of the information needed to solve the issue, such as patient data stored in several hosp ital departments or across many hospitals, clinics, and surgeries. As a result, MAS could handle distributed problems.  As the MAS can actively discuss how to divide an issue and how to distribute the necessary subtasks among them, MAS have the ability to d ecompose complex problems.  Agents could provide information for patients and medical professionals because some agents are designed to gather and analyze data from various sources.  Another crucial agent characteristic is proactivity — agents can perform act ions that can be advantageous for the user, even when that user has not explicitly asked that they be done. For instance, if the agent is aware that the user is traveling abroad and that the user has experienced heart issues, the agent can determine which nearby medical facilities have a cardiology department in case the user urgently requires this information. This study presents many previous works that have employed MAS in five fields of the healthcare domain, as shown in Fig 5. Moreover, Tables II and III provide a combined view of these studies by displaying the publication year, main field or domain, and research focus.

Fig. 5. The covered domains.

---

<!-- Page 5 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1003 | P a g e www.ijacsa.thesai.org TABLE II. MAS FOR DIFFERENT PURPOSES Main Field Ref Year Research Focus Main Field Ref Year Research Focus


### Orgnisation


and


### Management


[41] 2015 Organization be tween hospital


### wards



### DecisionMaking Support


[49] 2022


### Show the superiority over applied of a


single-stage approach in the decision - making process. [42] 2015 Control patient flow and resource allocation [50] 2017


### Show the superiority over applied of a


single-stage decision-making process in the healthcare delivery system. [43] 2019 Control patient flow for


### emergency status


[51] 2015 Use visualization techniques and MAS to


### improve IDSS


[44] 2017 [52] 2020 Improve IDSS by use MAS to classify


### different types of cancer diseases


[45] 2020 Scheduling of patients and resources [53] 2021 Use MAS to simulate the surgery operating


### rooms to ensure timely decisions can be


made‖ [46] 2020 Manage the maintenance workflow [54] 2021 Use self-organizing multi-agent approach to


### extract probabilistic fuzzy rules from



### numerical data


[47] 2020 Mange the unreasonable growth


### of medical expenses



### Remote Care



### and Monitoring


[57] 2016 Home Health Care (HHC) Routing and


### Scheduling Problem



### Medical Data



### Management


[55] 2017 Use semantic search approaches with MAS [58] 2016 [56] 2016


### MAS and Cloud Computing


[59] 2017 [60] 2021 [61] 2018 [62] 2018 [63] 2019 [64] 2021


### MAS and Healthcare Data



### Security


[65] 2020


### Remote Patient Monitoring


[66] 2016 [67] 2017 [68] 2019 [69] 2021 [70] 2021 [71] 2015 [72] 2020 [73] 2015 TABLE III. MAS FOR DISEASE DIAGNOSIS Ref Year Disease Type Reseach Focus Diabetes Cancer Heart Diseases COVID-19 Other Diseases [74] 2020 *     Produce mobile application integrated within the CareWare architecture and the existing diabetes ontologies [75] 2015  *    Enhance gene expression analysis through the automation of tasks related to cancer gene identification [76] 2015  *    Identify genes that provoke triple negative breast cancer (TNBC) [77] 2020 *     Investage the performance of  machine learning algorithms based


### on the diabetes database


[78] 2020    *  Use MAS to simulate the spread of  contagious disease during the COVID-19 outbreak [79] 2021    * [80] 2020    *  Develop MAS to fight and handle COVID-19 [81] 2021    *  Adopt MAS to identfiy the plasma donors for COVID -19


### patients


[82] 2020 *     Diagnosing diabetes using multi-agent data mining system [83] 2016     * Employ MAS for  diagnosis of mental disorders [84] 2015 *     Help type 2 diabetic patients [85] 2017   *   Detect cardiovascular  disease using  Adaptive Neuro -Fuzzy


### Inference System and MAS


[86] 2021  *    Provide a customized support system for cancer survivors [87] 2019  *    Adopt MAS for distributed classification tasks in cancer


### detection


[88] 2016   *   Design MAS for analysis and diagnosis of cardiac patients [89] 2017     * Adopt MAS for analyze and monitor diuresis [90] 2019     * Review the use of agents for  sickle cell disease (SCD) [91] 2022     * Use MAS for disease detection using human eye images [92] 2016     * Use MAS for  detection of autoimmune diseases

---

<!-- Page 6 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1004 | P a g e www.ijacsa.thesai.org A. MAS for Organization and Management Problems The special chara cteristics of MAS make them sufficient solutions for controlling and managing different kinds of organization and management problems, such as patient flow and services in the healthcare sector. Therefore, many researchers have mainly focused on this aspect. A MAS -based system called MMAS (Medical Multi - Agent System) has been proposed in [41] to solve hospital challenges, such as collaboration between different units, elaborations of diagnostics, and the collection of patient information. Two layers of agents have been used: the super agent’s layer and the Swarm layer. As a result, many services can now be completed remotely, such as patient appointments, patient registration, remote consult ations, and others, which prove the effectiveness of the proposed system. To control patient flow and emergency services, various agent technologies systems, such as multi -agent facility management systems, patient -centered MAS, and other systems have been proposed. For instance, a patient -centered MAS has been proposed by [42] to improve the ability to deal with unexpected issues, as well as reduce the costs and waiting time for patients, by supporting both the medical staff and the hospital managers and optimizing the distribution of resources. Therefore, the system architecture is constructed with two levels: patients from the higher level and shared resources from the lower. In [43], emergencies such as natural disasters or accidents are handled by presenting a MAS that uses agents to direct the patient to the nearest hospital based on their current location. In addition, each patient is assigned a room more quickly than when using traditional methods. Similarly, the authors of  [44] aimed to automate the prehospital emergency process using the multi-agent concept by categorizing the specialized care in keeping with the state of affairs at the right time for reducing patient mortality and morbidity. As a result, the proposed system provides intelligent decision -making capabilities due to the use of interactive agents. The authors of [45] represent the outpatient clinic as a MAS and produce an intelligent real -time scheduler that schedules the patients and resources based on the current status of departments. Furthermore, all system entities are mapped to agent  roles, either passive or active. As a result, performance measures such as waiting time, cycle time, and utilization notably improved. To improve the maintenance management process, the authors of [46] suggested using MAS to shift from centralized systems into distributed systems that efficiently manage maintenance requests. Thus, a multi -agent facility management system (MAFM S) was conceptually proposed in which the agents belong to two categories: human resource agents and building components agents. The simulation results confirmed that the advantages of the proposed system outweighed the current systems. Besides the well -known management problems in the healthcare sector, the increase in medical costs charged by public hospitals is another issue. Therefore, a MAS model was proposed in  [47] to provide useful suggestions for managing the immoderate increase in medical costs in China. The results suggested that these expenses can be reduced by usin g the community first-visit system and improving the government’s financial investment. B. MAS for Decision Making Support The healthcare decision -making process is complex, risky, and essential, and it requires careful consideration of various factors. Therefore, it is crucial to have a tool that helps make accurate and correct decisions based on real -time data [48]. Recently, MAS have been pivotal in supporting and making decisions in the healthcare sector. Due to the interrelated nature of decisions in the health field, [49] proposed an interrelated decision -making model (IDM) for an intelligent decision support system (IDSS) in healthcare that aims to produce an effective decision using MAS (known as IDM -IDSS-healthcare). Eight diabetes treatment datasets were used to conduct the experiments, and the results showed an improvement in decision -making efficiency with the proposed model, where the accuracy increased up to 56%. For the same purpose, a CARE concept that us es MAS technology was introduced by [50] to support decision making in the healthcare delivery system. That system mainly consists of five stages; therefore, five corresponding a gents have been developed: primary care agent, secondary care agent, tertiary care agent, quaternary care agent, and palliative care agent. Visual data mining technology can play a vital role in a dynamic environment. For this reason, a new architecture wa s proposed in [51] to produce a visually intelligent clinical decision support system that uses MAS to resist nosoco mial infections. The proposed agents are User interface, Coordinator, Data preparation, Data mining, Visualization, Evaluation, Knowledge integration, and Database. The evaluation of the proposed prototype noted some advantages, such as the presentation of  the graphical data, which in turn reduced the complexity, and using agents guaranteed communication and cooperation between different modules. The IDSS is a fundamental aspect of Computer Aided Diagnosis (CAD), and because of the need to construct decision-making systems that work in parallel, the authors of [52] suggested developing a CAD system that combines MAS with IDSS. The new system was proposed for cancer disease classification by gene expression profiles of DNA microarray datasets. Therefore, the contributing agents are Gene filtering, Diagnosis, Master, Inquiry , and Result. As a result, the proposed system has proved its practical ability to quickly classify different types of cancer diseases. Because of the sensitivity of some hospital departments, such as operating theaters, making timely and well -reasoned decisions can be a critical issue that may require a tool. Thus, the emergency processes in the operating room have been modeled using an interactive support system decision embedded with MAS, in which the agents assist in allocating appropriate human and med ical resources and planning elective surgery. Three types of agents are included: Supervisor, Service, and Coordinating. The simulation

---

<!-- Page 7 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1005 | P a g e www.ijacsa.thesai.org confirmed that the proposed application could take full advantage of all the communication possibilities between the service agents [53]. Recently, efficiency and scalability have been considered essential attributes in decision support systems, for which the complexity of the dataset continues to grow. To handle dataset issues such as inconsistency, a Distributed Probabilistic Fuzzy Rule Mining (DPFRM) algorithm for clinical decision-making was proposed in [54]. The proposed algorithm used a self - organizing multi-agent approach to extract probabilistic fuzzy rules from numerical data. It used six agents (a1 to a6) that can communicate and exchange information with their neighbors. The results confirm that handling inconsistencies within the datasets by DPFRM can increase the accuracy and improve the training time due to the use of a parallel computer. C. MAS for Medical Data Management Nowadays, a massive amount of data and information is generated in the healthcare field. Therefore, MAS have emerged as a powerful platform for managing and controlling how these data re exchanged. The process of information ex change between a range of hospitals is a considerable challenge due to the lack of traditional information retrieval systems. Accordingly, the multi-agent concept has been adopted by the Statistics and Collaborative Knowledge Exchange (SCKE) system, within which the proposed MAS uses semantic search approaches to handle such problems. The pivot component is mainly hospital agents, where each agent represents an individual hospital. Thus, these agents can use the hospital database to accept and search querie s to retrieve and exchange information. The system performance is examined, and its efficiency is proven by an in improvement in the accuracy, regardless of the number of queries [55]. 1) MAS and cloud computing: With the advent of mobile devices and cloud computing in different domains, the healthcare industry is shifting from direct care services to cloud computing. In addition to the rel iability of cloud computing, MAS have proven to be effective in treating medical problems. For that reason, applications designed using cloud computing and MAS are expected to become more plentiful in the healthcare sector. In [56], the authors suggested combining mobile cloud computing (MCC) with MAS to produce a Medical Mobile Cloud Multi -Agent System (2MCMAS), which takes advantage of both concepts to provide efficient care. The proposed architecture consists of agents grouped into two layers, Super -agent and Swarm agent, that interact in the environment, such as Expert, Search, Discharge, Access, Calendar, Doctor, Nurse, a nd Patient agents. The proposed system ensures flexibility by distributing knowledge between intelligent agents. The wide spread of cloud computing has caused the emergence of different models, such as fog computing and edge computing, which will minimize end-to-end delays in the network. However, the fog -cloud-enabled network still suffers from some issues for healthcare applications. Therefore, a Critical Healthcare Task Management (CHTM) model for ECG monitoring that uses MAS is proposed in [60]. The MAS is involved in managing the network from edge to the cloud and providing an efficient resource scheduling scheme. The MAS system consists of four kinds of agents: personal agent (PA), master personal agent (MPA), fog node agent (FNA), and master fog node agent (MFNA). As a result, network usage, response time, network delay, energy consumption, and instance cost are significantly reduced, as shown in the simulation. Despite the effectiveness of cloud computing techniques, some researchers have reported the advantages of integrating MAS and Internet of Things (IoT) techniques to produce cloud-based applications to control medical data. Accordingly, the authors of [62] have designed a cloud -based system that collects and processes data to make accurate and timely decisions. The patient data are collected using three agents that form the mobile clients —Periodic analyzer, Manual handling, and Emergency agents —to be sent to the cloud module. The agent implementation used a pulse -oximetry sensor with Raspberry -pi hardware for the experiments. Thus, two simple periodic agents (a heart rate simple periodic agent and a SpO2 simple periodic agent) were combined to represent a complex agent (Complex periodic agent - BPM and SpO 2). The strengths of the model include scalability and the use of complex agents; however, the model suffers from hardware limitations. 2) MAS and healthcare data security: As mentioned in the previous sections, the MAS has been widely adopted to control the process of collecting, managing, and exchanging healthcare data remotely. However, medical data are private and sensitive and should not be accessed by anyone not specifically authorized to do so. To this end, many researchers have reported on how to protect data against external attacks. In [64], a secure framework for remote healthcare systems was proposed to secure remote healthcare against some healthcare network attacks. The proposed architecture was constructed using two steps. The first step is to create and plan the environment’s agents, which will collect the pat ient data from a sensor network and interact with each other; the contributing agents are Patient, Database, Ambient, Physician, and Nurse agents. The second step is to integrate the agents into groups according to the energy level of the corresponding sensors and the sensitivity of their data. To secure the sensor network, an Intrusion Detection System (IDS) is then instituted and monitored for each group. The experiment


### results prove the efficiency and effectiveness against the


attacks frequently experienced by healthcare networks, such as Smurf, Buffer overflow, Neptune, and Pod attacks. In healthcare organizations, the data are gathered from multiple sources and shared with other organizations or researchers using a common clinical data warehouse (CDW). However, preserving data privacy from source to destination remains a challenge. In response, the authors of [66] have proposed a multi -agent architecture for knowledge discovery for Evidence -Based Medicine (EBM), which is the modern standard for clinical decision -making known as Multi -Agent

---

<!-- Page 8 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1006 | P a g e www.ijacsa.thesai.org Privacy Preserving for Medical Data (MAPP4MD). The agents are employed within three layers: local health organization agent (LHOA) in the local organization lay er, broker agent (BA) in the coordination layer, and repository agent (RA) in the storage layer. The MAPP4MD evaluations prove that the privacy of medical records can be preserved at the source before they are integrated into a larger dataset, which resolv es privacy issues that come with integrating medical data into a centralized data repository. In [68], a novel MAS called the Access Control Securi ty Model (IBAC) is proposed to maintain the security and privacy of eHealthcare data during the transmission phase. The system is mainly composed of three phases: User phase, Agent phase, and Information phase. The agent’s role is concentrated in the second phase, in which it verifies user data and establishes an authenticated connection. The system workflow depends on several agents, such as a user interface agent, which is connected to the website or mobile application. The customer username and password are verified using an authentication agent. Finally, the user and server connection is established using the establishment agent and connection management agent. As a result, the proposed framework can provide secure, efficient, and easy eHealth services. Similarly, the authors of [70] proposed MAS that combines both multi -agent concepts and fuzzy logic to monitor and protect data from unauthorized access and enable conversation between patients and professionals. The system consists of the following phases: Domain/  Information phase, Action/Computational agent, Customer phase, Operative phase, and Communication phase. The agents are employed as expert systems with their own functions. In addition, a healthcare database is used to keep all login credentials for authorized users and to retrieve and analyze data. The user interface agent determines the policies and procedures. Next, the users are validated using a user identification agent, and accordingly, the data transmission agent and a connection management agent e stablish an authorized connection. User authentication is performed by employing token -based authentication using fuzzy logic. The proposed architecture can prevent many types of outer attacks. In [72], the authors took advantage of both MAS and Distributed Ledger Technology (DLT) blockchain to increase the protection and security of the eHealthcare databases. The multi-agent role is presented using two types of agents:  the user interface agent and the DLT -based authentication agent. Moreover, the proposed system includes a server that is treated as a database to store the patient’s health information. The user interface agent is responsible for defining the access rules, receiving the username and password, and establishing the connection between the users and the authentication agent. Then, the user information will be received by the DLT authentication agent to check whether it belongs to the users in the database. According to the verification process, it produces a digital certificate for the user. The research’s conclusions will assist in directing the creation of new methods for processing data securely and effectively that combine AI and multi-agent-based systems supported by DLT technology. D. MAS for Remote Care and Monitoring Home health care (HHC) encompasses a wide range of health care services given to patients at home due to illness or injury. This reduces the cost of health structures. However, HHC’s caregivers  usually face routing and scheduling problems due to the increasing population. In order to deal with this kind of problem, many researchers have proven that using MAS can efficiently manage routing issues [57], [58]. In addition to routing problems, some patients reside in underserved or difficult-to-reach areas, and quick and accurate diagnoses are essential to starting therapy and addressing problem.  Employing MAS to solve these kinds of problems has achieved notable success [65]. E. MAS for Diseases Diagnosis and Detection A reliable, cost -effective, and quick computer -based medical diagnosis is still a challenge because medical diagnosis has always been a critical and complex topic [93]. The MAS approach helps to promote the creation of a readily scalable system. It implements scenarios for evaluating the functional condition of the human bo dy, depending on the goal of the medical research and t he available indications of the human body state [94]. Accordingly, many researchers have extensively employed and improved the MAS concept to detect, diagnose, and analyze various types of d iseases. The MAS have proved their superiority over other traditional


### methods. This review investigates different studies related to


those systems, including diabetes, cancer, heart diseases, COVID-19, and other disea ses. Table III summarizes these studies with a focus on the publication year, type of disease, and the study’s main objective. VI. CHALLENGES IN THE FUTURE Despite the wide spread of MAS and their application, there are still some challenges involved in applying MAS, such as coordination between ag ents, security, and task allocation [5]. Moreover, the employment of MAS in the healthcare field may face the following challenges:  Security iss ues: Due to the nature of MAS, sensitive data can be feasibly used by more than one resource, which may reduce the security and privacy of patients’ data. There are some concerns about identity theft. Moreover, in the case of a geographically distributed environment, healthcare systems must interact with other systems. However, trusting the data provided from diverse resources can be a challenge.  Implementation cost: Although it is assumed that MAS could reduce medical costs, some areas require more costs t o employ AI techniques. For example, the instruments needed to collect data for AI systems can be quite expensive [14].  Technical problems: Many issues may result from the development of MAS, such as those related to user expectations and acceptance, safety, and trust issues, as well as how to accurately manage the intera ctions between software agents, humans, and the preexisting healthcare systems [40].

---

<!-- Page 9 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1007 | P a g e www.ijacsa.thesai.org  System reliability: The MAS  needs to have a range of characteristics that gain users’ trust. For example, the set of regulations is changed continuously, which requires more flexible and improved systems to adapt to these changes. Moreover, the MAS in this field are mainly used by m any users with different technical abilities; therefore, the MAS needs to be easy to use and integrate with existing services. VII. CONCLUSION This review sought to provide fundamental knowledge about multi -agent systems and MAS -related studies in the medical f ield. We have demonstrated how MAS has been applied to address various medical-related issues; starting with a brief description of the intelligent agents, their main characteristics, the diversity of environments, and the variety of agent types, followed by an introduction to AI and  MAS in the medical field and an in -depth investigation of studies on the use of MAS in the medical sector from 2015 to 2022. Finally, the paper concluded with discussion of future challenges related to this topic. It is our hop e that this review of medical MAS applications will be helpful to future researchers in this field.


### REFERENCES


[1] M. Luck, P. McBurney, O. Shehory, and S. Willmott, ―Agent technology: computing as interaction (a roadmap for agent based computing),‖ AgentLink III, pp. 33–35, 2005. [2] N. R. Jennings and M. J. Wooldridge, ―Agent Technology: Foundations, Applications and Markets,‖ Agent Technol., pp. 3–49, 1998. [3] O. Shehory and A. Sturm, ―Agent -oriented software engineering: Reflections on architectures, methodologies , languages, and frameworks,‖ Agent-Oriented Softw. Eng. Reflections Archit. Methodol. Lang. Fram., vol. 9783642544, pp. 1 –331, 2014, doi: 10.1007/978 -3- 642-54432-3. [4] M. Pîrnǎu, ―Multi-agent systems,‖ Metal. Int., vol. 13, no. SPEC. ISS. 2, pp. 39–44, 2008, doi: 10.1142/9789811200885_0014. [5] Dorri, S. S. Kanhere, and R. Jurdak, ―Multi -Agent Systems: A Survey,‖ IEEE Access, vol. 6, pp. 28573 –28593, 2018, doi: 10.1109/ACCESS.2018.2831228. [6] F. Daneshfar and H. Bevrani, ―Multi -agent systems in control engineering: A survey,‖ J. Control Sci. Eng., vol. 2009, 2009, doi: 10.1155/2009/531080. [7] M. Wooldridge, ―Intelligent Agents: The Key Concepts,‖ pp. 3 –43, 2002, doi: 10.1007/3-540-45982-0_1. [8] M. Wooldridge and N. R. Jennings, ―S0269888900008122,‖ vol. 10, pp. 115–152, 1995. [9] M. Bergenti, Federico and Poggi, Agostino and Tomaiuolo, ―Multi - agent systems for e -health and telemedicine,‖ in Encyclopedia of e - Health and Telemedicine, IGI Global, 2016, pp. 688--699. [10] M. A. Kamal et al., ―Telemedicine , E-Health , and Multi-Agent Systems for Chronic Pain Management,‖ pp. 470–482, 2023. [11] J. Hudson, ―Risk Assessment and Management for Efficient Self - Adapting Self-Organizing Emergent Multi -Agent Systems,‖ University of Calgary, 2011. [12] H. Rezaee and F. Abdollahi , ―Average consensus over high -order multiagent systems,‖ IEEE Trans. Automat. Contr., vol. 60, no. 11, pp. 3047–3052, 2015, doi: 10.1109/TAC.2015.2408576. [13] S. R. Kabir, ―Computation of Multi -Agent Based Relative Direction Learning Specification,‖ no. Decem ber 2017, 2017, doi: 10.13140/RG.2.2.29914.64966. [14] P. Rajpurkar, E. Chen, O. Banerjee, and E. J. Topol, ―AI in health and medicine,‖ Nat. Med., vol. 28, no. 1, pp. 31 –38, 2022, doi: 10.1038/s41591-021-01614-0. [15] D. Ouyang et al., ―Video-based AI for beat-to-beat assessment of cardiac function,‖ Nature, vol. 580, no. 7802, pp. 252 –256, 2020, doi: 10.1038/s41586-020-2145-8. [16] Ghorbani et al., ―Deep learning interpretation of echocardiograms,‖ npj Digit. Med., vol. 3, no. 1, pp. 1 –10, 2020, doi: 10.1038/s41746 -019- 0216-8. [17] S. M. McKinney et al., ―International evaluation of an AI system for breast cancer screening,‖ Nature, vol. 577, no. 7788, pp. 89 –94, 2020, doi: 10.1038/s41586-019-1799-6. [18] N. Wu et al., ―Deep Neural Networks Improve Radiologists’ Performance in Bre ast Cancer Screening,‖ IEEE Trans. Med. Imaging, vol. 39, no. 4, pp. 1184–1194, 2020, doi: 10.1109/TMI.2019.2945514. [19] V. P. Semenov, L. Y. Baranova, and T. S. Yagya, ―Application of Artificial Intelligence in Medicine,‖ Proc. 2022 25th Int. Conf. Soft Comput. Meas. SCM 2022, pp. 262 –265, 2022, doi: 10.1109/SCM55405.2022.9794891. [20] Serag et al., ―Translational AI and Deep Learning in Diagnostic Pathology,‖ Front. Med., vol. 6, no. October, pp. 1 –15, 2019, doi: 10.3389/fmed.2019.00185. [21] T. C. Allen, ―Regulating artificial intelligence for a successful pathology future,‖ Arch. Pathol. Lab. Med., vol. 143, no. 10, pp. 1175–1179, 2019, doi: 10.5858/arpa.2019-0229-ED. [22] K. Bera, K. A. Schalper, D. L. Rimm, V. Velcheti, and A. Madabhushi, ―Artificial intelligence in digi tal pathology — new tools for diagnosis and precision oncology,‖ Nat. Rev. Clin. Oncol., vol. 16, no. 11, pp. 703–715, 2019, doi: 10.1038/s41571-019-0252-y. [23] Acs, M. Rantalainen, and J. Hartman, ―Artificial intelligence as the next step towards precision pa thology,‖ J. Intern. Med., vol. 288, no. 1, pp. 62–81, 2020, doi: 10.1111/joim.13030. [24] J. N. Kather et al., ―Deep learning can predict microsatellite instability directly from histology in gastrointestinal cancer,‖ Nat. Med., vol. 25, no. 7, pp. 1054–1056, 2019, doi: 10.1038/s41591-019-0462-y. [25] H. W. Jackson et al., ―The single -cell pathology landscape of breast cancer,‖ Nature, vol. 578, no. 7796, pp. 615 –620, 2020, doi: 10.1038/s41586-019-1876-x. [26] Zhou et al., ―Diagnostic evaluation of a deep learning model for optical diagnosis of colorectal cancer,‖ Nat. Commun., vol. 11, no. 1, pp. 1 –9, 2020, doi: 10.1038/s41467-020-16777-6. [27] Journal, ―Medical Application Using Multi Agent System - A Literature Survey | Sougata Chakraborty - Academia.edu,‖ [Online]. Availab le: https://www.academia.edu/11488531/Medical_Application_Using_Mult i_Agent_System_A_Literature_Survey. [28] N. McCauley and M. Ala, ―The use of expert systems in the healthcare industry,‖ Inf. Manag., vol. 22, no. 4, pp. 227 –235, 1992, doi: 10.1016/0378-7206(92)90025-B. [29] Almarashdeh et al., ―Real -Time Elderly Healthcare Monitoring Expert System Using Wireless Sensor Network,‖ SSRN Electron. J., 2019, doi: 10.2139/ssrn.3415732. [30] H. Shortliffe, ―Computer -based medical consultants: MYCIN,‖ New York, Else-vier, 1976. [31] G. J. Brooks, R. E. Ashton, and R. J. Pethybridge, ―DERMIS: A computer system for assisting primary -care physicians with dermatological diagnosis,‖ Br. J. Dermatol., vol. 127, no. 6, pp. 614 – 619, 1992, doi: 10.1111/j.1365-2133.1992.tb14875.x. [32] Ross, JJ and  Shapiro, ―Evaluation of the computer program GIDEON (Global Infectious Disease and Epidemiology Network) for the diagnosis of fever in patients admitted to a medical service,‖ Clin. Infect. Dis. an Off. Publ. Infect. Dis. Soc. Am., 1998. [33] V. and A. P. and J. J. S. and C. S. and F. Sanz, ―Validation of the medical expert system PNEUMON-IA,‖ Comput. Biomed. Res., 1992. [34] Bajorath, S. Kearnes, W. P. Walters, N. A. Meanwell, G. I. Georg, and S. Wang, ―Artificial intelligence in drug discovery: Into the great wide open,‖ J. Med. Chem., vol. 63, no. 16, pp. 8651 –8652, 2020, doi: 10.1021/acs.jmedchem.0c01077. [35] N. Brown, P. Ertl, R. Lewis, T. Luksch, D. Reker, and N. Schneider, ―Artificial intelligence in chemistry and drug design,‖ J. Comput. Aided. Mol. Des., vol. 34 , no. 7, pp. 709 –715, 2020, doi: 10.1007/s10822 -020- 00317-x.

---

<!-- Page 10 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1008 | P a g e www.ijacsa.thesai.org [36] V. D. Păvăloaia and S. C. Necula, ―Artificial Intelligence as a Disruptive Technology—A Systematic Literature Review,‖ Electron., vol. 12, no. 5, 2023, doi: 10.3390/electronics12051102. [37] B. khan et al., ―Drawbacks of Artificial Intelligence and Their Potential Solutions in the Healthcare Sector,‖ Biomed. Mater. Devices, 2023, doi: 10.1007/s44174-023-00063-2. [38] S. Ji et al., ―De-Health: All your online health information are belong to us,‖ Proc. - Int. Conf. Data Eng., vol. 2020 -April, pp. 1609–1620, 2020, doi: 10.1109/ICDE48307.2020.00143. [39] M. Humayun, N. Z. Jhanjhi, A. Almotilag, and M. F. Almufareh, ―Agent-Based Medical Health Monitoring System,‖ Sensors, vol. 22, no. 8, pp. 1–13, 2022, doi: 10.3390/s22082820. [40] Nealon and A. Moreno, ―Agent -Based Applications in Health Care,‖ Appl. Softw. Agent Technol. Heal. Care Domain, pp. 3 –18, 2003, doi: 10.1007/978-3-0348-7976-7_2. [41] H. Jemal, Z. Kechaou, M. Ben Ayed, and A. M. Alimi , ―A Multi Agent System for Hospital Organization,‖ Int. J. Mach. Learn. Comput., vol. 5, no. 1, pp. 51–56, 2015, doi: 10.7763/ijmlc.2015.v5.482. [42] N. Benhajji, D. Roy, and D. Anciaux, ―Patient -centered multi agent system for health care,‖ IFAC -PapersOnLine, vol. 28, no. 3, pp. 710 – 714, 2015, doi: 10.1016/j.ifacol.2015.06.166. [43] C. G. Toader, N. Popescu, I. A. Teodorescu, A. D. Toader, and S. Busnatu, ―Patient flow control using multi-Agent systems,‖ Proc. - 2019 22nd Int. Conf. Control Syst. Comput. Sci. CSCS 2019, pp. 244 –250, 2019, doi: 10.1109/CSCS.2019.00047. [44] R. Safdari, J. Shoshtarian Malak, N. Mohammadzadeh, and A. Danesh Shahraki, ―A Multi Agent Based Approach for Prehospital Emergency Management.,‖ Bull. Emerg. trauma, vol. 5, no. 3, pp. 171 –178, 2017, [Online]. Available: http://www.ncbi.nlm.nih.gov/pubmed/28795061%0Ahttp://www.pubme dcentral.nih.gov/articlerender.fcgi?artid=PMC5547204. [45] R. Munavalli, S. V. Rao, A. Srinivasan, and G. G. van Merode, ―An intelligent real -time scheduler for out -patient clini cs: A multi -agent system model,‖ Health Informatics J., vol. 26, no. 4, pp. 2383 –2406, 2020, doi: 10.1177/1460458220905380. [46] Z. Yousefli, F. Nasiri, and O. Moselhi, ―Maintenance workflow management in hospitals: An automated multi -agent facility management system,‖ J. Build. Eng., vol. 32, no. December 2019, p. 101431, 2020, doi: 10.1016/j.jobe.2020.101431. [47] W. Yu, X. Liu, F. Zhao, M. Li, and L. Zhang, ―Control of unreasonable growth of medical expenses in public hospitals in Shanghai, China: A multi-agent system model,‖ BMC Health Serv. Res., vol. 20, no. 1, pp. 1–16, 2020, doi: 10.1186/s12913-020-05309-z. [48] H. Salem, ―A Survey of Multi -Agent based Intelligent Decision Support System for A Survey of Multi -Agent based Intelligent Decision Support System for Medi cal Classification Problems,‖ no. August, 2015, doi: 10.5120/ijca2015905529. [49] A. B. U. Bakar, N. U. R. Arzuar, and A. Rahim, ―An Interrelated Decision-Making Model for an Intelligent Decision Support System in Healthcare,‖ vol. 10, 2022, doi: 10.1109/ACCESS.2022.3160725. [50] N. Mahiddin, Z. A. Othman, and A. A. Bakar, ―Special Issue,‖ 2017. [51] N. M. Architecture, ―of Visual,‖ 2015. [52] H. Salem, ―Nawal El -Fishawy Multi -Agent based Intelligent Decision Support Systems for Cancer,‖ pp. 122–146, 2020. [53] Taif, A. Namir, and M. Azouazi, Modeling , Design and Development of a Multi-agent Decision Support System for the Real-Time Control of the Operating Theaters. Springer International Publishing, 2019. [54] S. Sharif, ―Distributed Probabilistic Fuzzy Rule Mining for Clinical ARTICLE HISTORY,‖ vol. 13, no. 4, pp. 436–459, 2021. [55] N. H. Alkahtani, S. Almohsen, N. M. Alkahtani, G. A. Almalki, S. S. Meshref, and H. Kurdi, ―A Semantic Multi -Agent system to Exchange Information between Hospitals,‖ Procedia Comput. Sci., vol. 109, no. 2016, pp. 704–709, 2017, doi: 10.1016/j.procs.2017.05.381. [56] Jemal, Z. Kechaou, M. Ben Ayed, and A. M. Alimi, ―Cloud computing and mobile devices based system for healthcare application,‖ Int. Symp. Technol. Soc. Proc., vol. 2016 -March, pp. 1 –5, 2016, doi: 10.1109/ISTAS.2015.7439407. [57] Z. Xie, N. Sharath, and C. Wang, ―A game theory based resource scheduling model for cost reduction in home health care,‖ IEEE Int. Conf. Ind. Eng. Eng. Manag., vol. 2016 -Janua, pp. 1800 –1804, 2016, doi: 10.1109/IEEM.2015.7385958. [58] E. R.  L, ―Applied Computer Sciences in Engineering,‖ vol. 657, pp. 188–200, 2016, doi: 10.1007/978-3-319-50880-1. [59] E. Marcon, S. Chaabane, Y. Sallez, T. Bonte, and D. Trentesaux, ―A multi-agent system based on reactive decision rules for solving the caregiver routing problem in home health care,‖ Simul. Model. Pract. Theory, vol. 74, pp. 134–151, 2017, doi: 10.1016/j.simpat.2017.03.006. [60] A. Mutlag et al., ―Multi -agent systems in fog –cloud computing for critical healthcare task management model (CHTM) used for ECG monitoring,‖ Sensors, vol. 21, no. 20, 2021, doi: 10.3390/s21206923. [61] Van Der Vecht, J. Van Diggelen, and M. Peeters, ―Highlights of Practical Applications of Agents, Multi -Agent Systems, and Complexity: The PAAMS Collection,‖ vol. 887, pp. 262–274, 2018, doi: 10.1007/978-3-319-94779-2. [62] Toader, N. Popescu, and V. Ciobanu, ―Multi -Agent Solution for a Cloud-based e-Health Application,‖ 2018 22nd Int. Conf. Syst. Theory, Control Comput., pp. 683–690, 2018. [63] Ben Hassen, J. Tounsi, and R. Ben Bachouch, ―An Artific ial Immune Algorithm for HHC Planning Based on multi -Agent System,‖ Procedia Comput. Sci., vol. 164, pp. 251 –256, 2019, doi: 10.1016/j.procs.2019.12.180. [64] Begli and F. Derakhshan, ―A multiagent based framework secured with layered SVM-based IDS for remote healthcare systems,‖ 2021, [Online]. Available: http://arxiv.org/abs/2104.06498. [65] F. Lanza, V. Seidita, and A. Chella, ―Agents and robots for collaborating and supporting physicians in healthcare scenarios,‖ J. Biomed. Inform., vol. 108, no. January, p. 103483, 2020, doi: 10.1016/j.jbi.2020.103483. [66] Wimmer, V. Y. Yoon, and V. Sugumaran, ―A multi -agent system to support evidence based medicine and clinical decision making via data sharing and data privacy,‖ Decis. Support Syst., vol. 88, pp. 51 –66, 2016, doi: 10.1016/j.dss.2016.05.008. [67] C. O. Fernandes and C. Jos, ―A Software Framework for Remote Patient Monitoring by Using Multi -Agent Systems Support Corresponding Author :,‖ vol. 5, 2017, doi: 10.2196/medinform.6693. [68] F. Khan and O. Reyad, ―Application of intelli gent multi agent based systems for E-healthcare security,‖ Inf. Sci. Lett., vol. 8, no. 2, pp. 67 – 72, 2019, doi: 10.18576/isl/080204. [69] H. Sánchez, S. Blas, A. S. Mendes, F. G. Encinas, L. A. Silva, and G. V. González, ―applied sciences A Multi -Agent System for Data Fusion Techniques Applied to the Internet of Things Enabling Physical Rehabilitation Monitoring,‖ 2021. [70] A. Alanezi, ―A Novel Methodology for Providing Security in Electronic Health Record Using Fuzzy Based Multi Agent System,‖ Int. J. online Biomed. Eng., vol. 17, no. 11, pp. 93 –102, 2021, doi: 10.3991/ijoe.v17i11.25347. [71] S. K. Amin, ―Software Design Framework for Heal thcare Systems Software Design Framework for Healthcare Systems,‖ no. April, 2015, doi: 10.5120/20328-2507. [72] F. F. Alruwaili, ―Artificial intelligence and multi agent based distributed ledger system for better privacy and security of electronic healthcare records,‖ PeerJ Comput. Sci., vol. 6, pp. 1 –14, 2020, doi: 10.7717/PEERJ-CS.323. [73] E. M. Shakshuki, M. Reid, and T. R. Sheltami, ―Dynamic Healthcare Interface for Patients,‖ Procedia - Procedia Comput. Sci., vol. 63, no. Icth, pp. 356–365, 2015, doi: 10.1016/j.procs.2015.08.354. [74] Nachabe, M. Girod-genet, T. Sud-paris, and O. Falou, ―Diabetes Mobile Application as a Part of Semantic Multi -Agent System for E -Health,‖ pp. 1–5, 2020. [75] E. Márquez et al., ―A Decision Support System Based on Multi -Agent Technology for Gene Expression Analysis,‖ Int. J. Intell. Sci., vol. 05, no. 03, pp. 158–172, 2015, doi: 10.4236/ijis.2015.53014. [76] R. Overbeek, M. P. Rocha, F. Fdez -Riverola, and J. F. De Paz, ―9th International Conference on Practical Applications of Computational Biology and Bioinformatics,‖ Adv. Intell. Syst. Comput., vol. 375, pp. 137–146, 2015, doi: 10.1007/978-3-319-19776-0.

---

<!-- Page 11 -->

(IJACSA) International Journal of Advanced Computer Science and Applications, Vol. 14, No. 6, 2023 1009 | P a g e www.ijacsa.thesai.org [77] Chakour, ―Multi -Agent System Based on Machine Learning for Early Diagnosis of Diabetes.‖ [78] G. A. Nanna, N. F. Quatraro, and B. de Carolis, ―A mult i-agent system for simulating the spread of a contagious disease,‖ CEUR Workshop Proc., vol. 2706, pp. 119–134, 2020. [79] Y. Vyklyuk, M. Manylich, M. Škoda, M. M. Radovanović, and M. D. Petrović, ―Modeling and analysis of different scenarios for the spread of COVID-19 by using the modified multi -agent systems – Evidence from the selected countries,‖ Results Phys., vol. 20, 2021, doi: 10.1016/j.rinp.2020.103662. [80] Sharma, S. Bahl, A. K. Bagha, M. Javaid, D. K. Shukla, and A. Haleem, ―Clinical Microbiology : Open A ccess Isolation and Characterization of microbial population associated with industrial waste effluent and their antibiotic sensitive patterns,‖ vol. 9, no. 4, p. 5073, 2020, doi: 10.4103/am.am. [81] D. Rose, S. C. Nelson, and R. Kaushik, ―Expert Decision Suppo rt System for Donor Identification Using Multi -Agent System,‖ 2021 5th Int. Conf. Inf. Syst. Comput. Networks, ISCON 2021, pp. 1 –5, 2021, doi: 10.1109/ISCON52037.2021.9702412. [82] Tangod and G. Kulkarni, ―Secure Communication through MultiAgent System-Based Diabetes Diagnosing and Classification,‖ J. Intell. Syst., vol. 29, no. 1, pp. 703–718, 2020, doi: 10.1515/jisys-2017-0353. [83] T. Ivascu, B. Manate, and V. Negru, ―A Multi -agent Architecture for Ontology-Based Diagnosis of Mental Disorders,‖ Proc. - 17th Int. Symp. Symb. Numer. Algorithms Sci. Comput. SYNASC 2015, pp. 423 –430, 2016, doi: 10.1109/SYNASC.2015.69. [84] Z. Darabi, ―An Intelligent Multi -Agent System Architecture for Enhancing Self-Management of Type 2 Diabetic Patients,‖ 2015. [85] Sarangi, M. N. Mohanty, and S. Patnaik, ―Design of ANFIS based e - health care system for cardio vascular disease detection,‖ Adv. Intell. Syst. Comput., vol. 541, pp. 445 –453, 2017, doi: 10.1007/978 -3-319- 49568-2_63. [86] G. Manzo, D. Calvaresi, O. Jimenez -del-Toro, J. P. Calbimonte, and M . Schumacher, ―Cohort and Trajectory Analysis in Multi -Agent Support Systems for Cancer Survivors,‖ J. Med. Syst., vol. 45, no. 12, pp. 1 –10, 2021, doi: 10.1007/s10916-021-01770-3. [87] H. Qasem, A. Hudaib, and N. Obeid, ―Multiagent system for mutual collaboration classification for cancer detection,‖ Math. Probl. Eng., vol. 2019, 2019, doi: 10.1155/2019/2127316. [88] S. Lokanath, M. M. Narayan, and P. Srikanta, ―Critical heart condition analysis through diagnostic agent of e -healthcare system using spectral domain t ransfom,‖ Indian J. Sci. Technol., vol. 9, no. 38, 2016, doi: 10.17485/ijst/2016/v9i38/101937. [89] G. Villarrubia, D. Hernández, J. F. De Paz, and J. Bajo, ―Combination of multi-agent systems and embedded hardware for the monitoring and analysis of diuresis,‖ Int. J. Distrib. Sens. Networks, vol. 13, no. 7, 2017, doi: 10.1177/1550147717722154. [90] J. Telen, P. Malik, and G. M. Vercellotti, ―Therapeutic strategies for sickle cell disease: towards a multi -agent approach,‖ Nat. Rev. Drug Discov., vol. 18, no. 2, pp. 1 39–158, 2019, doi: 10.1038/s41573 -018- 0003-2. [91] R. Jaichandran et al., ―Disease Detection Based on Human Eye Images and Analysis Using Multi -agent Systems with SPADE,‖ in Proceedings of Second International Conference on Sustainable Expert Systems, 2022, pp. 261--272. [92] R. Cimler et al., ―Exploration of Autoimmune Diseases Using Multi - agent Systems,‖ 2016. [93] Z. Akbari and R. Unland, ―A holonic multi -agent system approach to sifferential diagnosis,‖ Lect. Notes Comput. Sci. (including Subser. Lect. Notes Artif. Intell. Lect. Notes Bioinformatics), vol. 10413 LNAI, pp. 272–290, 2017, doi: 10.1007/978-3-319-64798-2_17. [94] T. I. Buldakova, A. V. Lantsberg, and S. I. Suyatinov, ―Multi -Agent Architecture for Medical Diagnostic Systems,‖ Proc. - 2019 1st Int. Conf. Control Syst. Math. Model. Autom. Energy Effic. SUMMA 2019, pp. 344–348, 2019, doi: 10.1109/SUMMA48161.2019.8947489.
