---
title: "Ethical issues in multi-agent AI systems for healthcare: a narrative review"
first_author: "Xie"
year: 2026
doi: "10.3389/fpubh.2026.1792627"
study_type: "Review"
source_pdf: "Xie_2026_Ethical_issues_in_multi-agent_AI_systems.pdf"
total_pages: 15
---

# Ethical issues in multi-agent AI systems for healthcare: a narrative review

**Authors/First Author:** Xie  
**Year:** 2026  
**Study Type:** Review  
**DOI / Identifier:** 10.3389/fpubh.2026.1792627  
**Original PDF:** `Xie_2026_Ethical_issues_in_multi-agent_AI_systems.pdf` (15 pages)

---


<!-- Page 1 -->


### TYPE Review


PUBLISHED 28 April 2026 DOI 10.3389/fpubh.2026.1792627


### OPEN ACCESS



### EDITED BY


Andreea Molnar, Swinburne University of Technology,


### Australia



### REVIEWED BY


Antonio Sarasa-Cabezuelo, Complutense University of Madrid, Spain Yesim Isil Ulman, School of Medicine, Acıbadem University, Türkiye *CORRESPONDENCE


### Zikai Wang


wangzikai@sairi.com.cn


### Jingzhe Qian


qianjingzhe@sairi.com.cn


### Haitao Song


songhaitao@sairi.com.cn †These authors have contributed equally


### to this work


RECEIVED 21 January 2026 REVISED 29 March 2026 ACCEPTED 01 April 2026 PUBLISHED 28 April 2026


### CITATION


X i eZ ,W a n gH ,D a iL ,W a n gZ ,S o n gH and Qian J (2026) Ethical issues in multi-agent AI systems for healthcare: a narrative review. Front. Public Health 14:1792627. doi: 10.3389/fpubh.2026.1792627


### COPYRIGHT


© 2026 Xie, Wang, Dai, Wang, Song and Qian. This is an open-access article


### distributed under the terms of the



### Creative Commons Attribution License


(CC BY). The use, distribution or


### reproduction in other forums is


permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms. Ethical issues in multi-agent AI systems for healthcare: a


### narrative review


Zhibin Xie1†, Hongyu Wang2†,L e x u a nD a i3, Zikai Wang4*, Haitao Song4* and Jingzhe Qian4* 1KoGuan School of Law, Shanghai Jiao Tong University, Shanghai, China,2The Chinese University of Hong Kong, Hong Kong, Hong Kong SAR, China,3University of Southern California, Los Angeles, CA, United States,4Shanghai Artiﬁcial Intelligence Research Institute, Shanghai, China


### Introduction: Multi-agent AI systems are believed to bring signiﬁcant


improvements in digital health, but it also brings new and more serious ethical issues. Such systems distribute the decision-making process among multiple interacting agents, and this decentralized decision-making system has raised ethical concerns in the medical ﬁeld. On the one hand, it continues the ethical issues of traditional AI tools; on the other hand, the interaction processes within complex systems have also brought about new dilemmas. This narrative review aims to synthesize the ethical issues related to multi-agent AI systems in healthcare presented and explore the corresponding mitigation strategies.


### Methods: The study outcomes were synthesized using a narrative approach.


Relevant records were gathered through Boolean searches in databases such as PubMed,Scopus,andWebofScience.Atotalof21articlesrelatedtomulti-agent AI, healthcare, and ethical issues are included in this review.


### Results: Seven key ethical challenges were identiﬁed: (1) compound opacity,


where interacting AI agents create layers of inscrutable decision-making; (2) error propagation and attribution difficulties, complicating accountability for clinical harm; (3) increased clinician dependence and automation bias, leading topotentialdeskillingandoverreliance;(4)erosionofhumanoversight,asmultiagent AI systems operate beyond effective human control; (5) privacy and data security risks, stemming from complex data ﬂows among agents; (6) threats to patient autonomy and informed consent, due to opaque or paternalistic AI recommendations;and(7)contextualblindness,reﬂectingalossofindividualized patient understanding in modular AI workﬂows. Furthermore, this review also summarized solutions proposed in the existing literature for these ethical issues.


### Conclusions: Multi-agent AI systems intensify existing ethical concerns in


healthcare by distributing decision-making and blurring responsibility. To mitigatetheseissues,recentresearchadvocatesforthedevelopmentofadaptive governance models, clear accountability frameworks, human–AI collaboration structures that preserve clinician authority, enhanced systems for explainability, andprivacy-centereddesigns.InordertosuccessfullyincorporateagenticAIinto healthcare, it is essential to maintain transparency, protect patient rights, and ensure that human-centered values continue to guide clinical decision-making in an era dominated by autonomous, interacting AI systems.


### KEYWORDS


agentic AI systems, autonomous decision-making, digital health, healthcare ethics,


### responsibility and accountability


Frontiersin PublicHealth 01 frontiersin.org

---

<!-- Page 2 -->

Xie et al. 10.3389/fpubh.2026.1792627


### 1 Introduction


Artiﬁcialintelligence(AI)isplayinganincreasinglyprominent role in healthcare, from diagnostic image analysis to personalized treatment recommendations (1, 2). Recent advances have given rise to autonomous agents and multi-agent systems (MAS) architectures in clinical AI (3, 4). To facilitate the subsequent analysis, it is essential to distinguish between “Agentic AI” and “Multi-AgentSystems”(MAS).“AgenticAI”referstothefunctional capability of a system to exhibit goal-directed autonomy— perceiving its environment, reasoning about objectives, and executing actions without continuous human prompting (5, 6). In contrast, “MAS” refers to an architectural framework where decision-making is distributed across multiple interacting entities. While distinct, these concepts are increasingly convergent in healthcare applications (7). Consequently, this review focuses on “multi-agent AI systems”—deﬁned here as systems that are both structurally distributed and functionally agentic (6)—laying the groundwork for understanding the complex ethical landscape they create. Unlike a single algorithm performing a narrow task, multiagent AI systems involve multiple AI agents—often powered by large language models (LLMs) and other specialized models— interacting and collaborating with minimal human intervention (8–10). The integration of multi-agent AI systems into clinical practice presents a paradigm shift, moving beyond individual AI tools into a more interconnected, agent-based approach. Such systems can potentially manage complex, dynamic tasks in a way that individual models cannot, by simultaneously processing data from diverse sources, generating recommendations, and executing tasks (11, 12). In practice, this means that multiagent AI could revolutionize care delivery, from triaging patients to managing entire clinical workﬂows autonomously (13). For example, multi-agent AI systems have been employed in intensive care, perioperative management, radiology, and medical coding, oﬀering improved workﬂow eﬃciency, personalized care, and enhanced patient safety (14–17). These innovations promise not onlytoincreaseeﬃciencybutalsotoreducehumanerror,optimize resource allocation, and improve patient outcomes in an era marked by rising demand for healthcare services (13). This shift fromstand-alonedecisionsupporttoolstoagenticAIsystemsoﬀers majorpotentialforpublichealtheﬃciencyandequity,. However, these advances also inherit longstanding ethical concerns of earlier AI and in many cases amplify them (15). Issues such as opacity (the “black-box” nature of complex models), algorithmic bias, and even generative AI hallucinations (AI conﬁdently producing false information) are well-documented challenges in medical AI (18–20). Multi-agent architectures risk compounding these problems. Each agent in a chain may be a black-box itself, and their interactions can create layers of inscrutability beyond what a single model would produce (21, 22). Biases present in one component can cascade through others, making errors harder to detect and correct (23). Recent studies identiﬁed core challenges of current LLM-based AI— security, privacy, bias, misinformation, high energy use, lack of transparency, etc.—and warned that these “can propagate into Agentic AI” (24, 25). In other words, a multi-agent healthcare system not only carries the sum of its parts’ risks, but introduces new ethical and safety challenges by virtue of complex agent interactions. Beyond the ethical challenges inherited from earlier AI iterations, agentic AI in healthcare introduces a distinct set of concerns, notably opaque decision-making, constrained human oversight,complexitiesinmulti-agentcoordination,andthecritical issueofambiguousethicalaccountabilitywhenautonomousagents undertake clinical decisions (26, 27). When multiple autonomous agents collaborate to analyze data, make recommendations, or guide care pathways, transparency becomes harder to achieve and responsibility harder to assign because each agent’s role in arriving at a ﬁnal outcome is intertwined with others (6). In traditional clinical practice and even in earlier AI deployments, accountability frameworks typically presuppose that responsibility can be traced back to a speciﬁc individual, professional, or well-deﬁned tool. However, in MAS, decision-making authority is distributed across a network of interacting AI modules and human participants, creating a situation in which no single actor fully controls or comprehends the system’s outputs (28). This distributed structure weakens established mechanisms of professional and legal accountability and challenges core ethical principles such as non-maleﬁcence and informed consent, because patients and practitioners alike may not be able to interpret or contest how an autonomous recommendation was reached (20, 29). This uncertainty not only erodes trust in healthcare but also compromises patient safety and weakens professional accountability, emphasizing the critical need for clear ethical guidelines that can address who is responsible in these complex systems—a challenge that remains insuﬃciently addressed in currentregulatoryframeworks( 30,31). This narrative review investigates the evolving ethical considerations associated with multi-agent AI systems in healthcare, concentrating on the allocation and potential misallocation of responsibility within these intricate systems. Through a synthesis of recent literature spanning from 2022 to 2025, we delineate the principal challenges, such as compound opacity, cascading errors, over-reliance by clinicians, erosion of human oversight, privacy risks, threats to patient autonomy, and contextual insensitivity. In addition, We discuss proposed mitigation strategies and design principles to preserve ethical norms (transparency, accountability, and patient rights) in the face of these challenges. Ultimately, as multi-agent AI begins to “act” within clinical environments, the medical community must proactively address who is answerable when things go wrong and howtomaintainhuman-centeredcareinaneraofagenticAI.


### 2 Methods



### 2.1 Review design and aims


This narrative review was designed to synthesize and contextualize the ethical challenges posed by multi-agent AI systemsinhealthcare,aswellastoexplorethemitigationstrategies proposed for those challenges. We chose a narrative (qualitative) Frontiersin PublicHealth 02 frontiersin.org

---

<!-- Page 3 -->

Xie et al. 10.3389/fpubh.2026.1792627 review approach because the topic is emerging and involves diverse types of evidence (technical reports, conceptual analyses, and empirical studies), making a traditional systematic review impractical.Thisapproachallowedustocaptureabroadspectrum of issues and insights. The importance of this review is rooted in the novelty of multi-agent AI in healthcare and the lack of consolidated ethical guidance in thisarea – addressing this gap beneﬁts researchers, clinicians, and policymakers by highlighting keyunresolvedethicalquestions.Theaimofthereviewisexplicitly to identify the range of ethical issues associated with multi-agent AIsystemsinclinicalsettingsandtosummarizeanyrecommended solutions, thereby guiding future development and governance of suchtechnologies.


### 2.2 Search strategy


A comprehensive literature search was conducted to identify relevant articles and reviews on the ethical implications of multiagent AI systems in healthcare. This search was conducted in three major databases (PubMed, Scopus, and Web of Science), with the search period limited to English studies published from January 2022 to December 2025. The search strategy, including all search strings, was deﬁned a priori before the literature search was conducted. As shown inTable1, structured combinations of keywords covering three domains (multi-agent AI, healthcare, and ethical issues) were applied consistently across all databases. This time frame coincides with the explosive growth of research on autonomousAIagentsandLLMs,aligningwiththepurposeofthis study.


### 2.3 Eligibility criteria and study selection



### process


The researchers conducted an initial screening based on the titles and abstracts of the studies. For studies that passed the initial screening, full texts were retrieved for further assessment against theeligibilitycriteria. The inclusion criteria for this review focused on studies that addressed multi-agent and/or agentic AI systems speciﬁcally within healthcare contexts, with a particular emphasis on ethical, governance, and accountability-related dimensions of these technologies. Studies were included when they explicitly described or implied multi-agent or agentic characteristics in healthcare AI systems, thereby ensuring conceptual consistency across the analyzed literature. Eligible articles included peerreviewed research, systematic reviews, and expert commentaries publishedinEnglishbetween2022and2025. StudieswereexcludediftheyfocusedonAIapplicationsoutside healthcare (e.g., ﬁnance, robotics, or other non-medical domains), or if they were purely technical and did not engage with ethical, governance, or societal implications of AI systems. Studies that discussed AI ethics in healthcare but did not address multi-agent or interactive system dynamics were also excluded. Non-English publicationswerenotconsidered. TABLE 1 Database search strategy.


### Database Search string


PubMED "("multi-agentsystem*"OR"multiagentsystem*"OR "agent-basedsystem*"OR"autonomousagent*"OR"AI agent*")AND("medical"OR"healthcare"OR"clinical"OR "biomedical")AND("liability"OR"responsibility"OR "accountability"OR"ethic*")" Scopus TITLE-ABS-KEY(("multi-agentsystem*"OR"multiagent system*"OR"agent-basedsystem*"OR"autonomousagent*" OR"AIagent*")AND("medical"OR"healthcare"OR "clinical"OR"biomedical")AND("liability"OR "responsibility"OR"accountability"OR"ethic*"))


### Webof



### Science


TS=("multi-agentsystem*"OR"multiagentsystem*"OR "agent-basedsystem*"OR"autonomousagent*"OR"AI agent*")AND("medical"OR"healthcare"OR"clinical"OR "biomedical")AND("liability"OR"responsibility"OR "accountability"OR"ethic*")


### 2.4 Data analysis and limitations


Data analysis employed a narrative and thematic synthesis


### methodology,adhering to the SANRA guidelines for narrative


reviews (32). After initial database searches, articles were screened by title and abstract, followed by full-text assessment to conﬁrm eligibility.Keyinformationwasextractedfromeachincludedstudy, focusing on ethical challenges in multi-agent AI systems and any proposedmitigationstrategies. Instead of forcing the data into predeﬁned categories, we took an inductive approach, allowing themes to emerge naturally from the texts. To ensure reliability, the authors ﬁrst reviewed the material independently. We then met to compare our ﬁndings, discussing any diﬀerences in interpretation until we reached a consensus. Finally,weclusteredtheoverlappingandfrequentlycitedissues into broader themes. After several rounds of reﬁnement, these themes became the structural foundation for the Results section. Because the extracted data was inherently qualitative, we focused entirely on building a well-cited narrative synthesis rather than attempting a quantitative analysis. This approach allowed us to capture the complexity and nuance of the ethical issues while also providingaclearandorganizedpresentationoftheﬁndings. Despite the comprehensiveness of the search strategy, several limitations should be acknowledged. This review was restricted to English-language publications published between 2022 and 2025, which may have resulted in the exclusion of relevant studies in other languages as well as studies published outside the predeﬁned time frame, thereby limiting the global and temporal scope of the analysis. Besides, given the rapidly evolving nature of AI technologies and their ethical implications in healthcare, some relevantstudiesmaystillhavebeenoverlooked. In addition, as a narrative review, this study relies on interpretive synthesis, which introduces an element of subjectivity. Althoughweaimedtoprovideabalancedaccountofthekeyethical issues, study selection, thematic grouping, and analytical emphasis Frontiersin PublicHealth 03 frontiersin.org

---

<!-- Page 4 -->

Xie et al. 10.3389/fpubh.2026.1792627 may have been inﬂuenced by the authors’ perspectives. Compared to quantitative evidence syntheses such as meta-analyses, this approachmaycarryahigherriskofinterpretivebias.


### 3 Results


Based on the speciﬁed search string, a total of 115 records were retrieved from databases. Following the removal of duplicate records (n = 34), a total of 81 articles were retained for subsequent screening. After the initial selection, 35 articles were assessed for full-text content to determine whether they aligned with the purpose of this review. Finally, 21 out of the 35 records fully met theinclusioncriteriaandwereusedforthesubsequentreview.The overallselectionprocessisshownin Figure1. Among the 21 included studies, eight were review articles. The studiesvariedconsiderablyintheiraimsandscope:someaddressed multiple categories of ethical issues, whereas others focused on speciﬁcethicalproblemsorexaminedethicalconsiderationswithin particular clinical scenarios. Due to this heterogeneity, direct comparison of ﬁndings across studies was not feasible. Instead, seven major ethical issues have been identiﬁed for the application of multi-agent AI systems in the medical ﬁeld and are presented in the following sections. These major ethical issues are summarized inTable2.


### 3.1 Compound opacity in distributed AI


decision-making Compound opacity refers to the increased inscrutability that arises when decision-making is distributed across multiple interacting AI agents rather than contained within a single model (15). In multi-agent and agentic AI systems, each agent may rely on complex internal reasoning processes while simultaneously exchanging information, intermediate outputs, and control signals with other agents. This interaction produces decision pathways that are diﬃcult to reconstruct, even when individual system componentsarepartiallyinterpretable( 33). In multi-agent architectures, tasks are decomposed and delegated to specialized agents—such as perception, reasoning, planning, and execution agents—often coordinated by large language models. While this structure improves system ﬂexibility and performance, it leads to a diﬀusion of causal responsibility, making it diﬃcult to trace how speciﬁc inputs, intermediate agent interactions, or coordination failures contribute to ﬁnal outputs (6). As a result, even system developers and domain experts may be unable to reconstruct decision pathways after errors or adverse outcomes. This phenomenon is particularly evident in healthcare applications. Multi-agent AI systems may autonomously integrate clinical data, imaging results, medical guidelines, and workﬂow constraints to generate recommendations or take action (34). Salehi et al. (15) emphasize that clinicians often FIGURE 1 Flowchart of study selection. Frontiersin PublicHealth 04 frontiersin.org

---

<!-- Page 5 -->

Xie et al. 10.3389/fpubh.2026.1792627 TABLE 2 The summarizationof majorethicalissues.


### Ethical



### challenge


Description in multi-agent


### AI systems



### Clinical and ethical



### implications



### Proposed mitigation strategies


(from literature) Compoundopacity Decision-makingisdistributedacross multipleinteractingagents,eachwith partiallyopaqueinternalreasoning, resultinginsystem-levelinscrutability


### evenwhenindividualagentsare


interpretable(15,31,33). Underminestransparency,clinician understanding,andpatienttrust;limits thevalidityofinformedconsent; hampers post-hocexplanationofadverse outcomes(6,15). Developmentofsystem-levelexplainability


### methods;hierarchicalexplanationarchitectures;


recordinginter-agentcommunicationinnatural languagetocreatereadableaudittrails;regulatory


### requirementsforinterpretabilityatthe


orchestrationlevelratherthanonlyatthemodel level(15,24,31,45).


### Errorpropagation



### andattribution


diﬃculty


### Errorsintroducedbyoneagentcan


cascadethroughdownstreamagents,


### producingemergentfailuresthatcannot



### betracedtoasinglecomponentoractor


(15,33,37).


### Responsibilitygapsincasesofpatient


harm;diﬃcultyassigninglegaland professionalliability;challengesfor


### qualityassuranceandincident


investigation(6,15,31).


### Cryptographicallysecuredloggingand


post-incidentforensicanalysisofagentactions; modularvalidationandsandboxtesting;formal


### accountabilityframeworksallocating


responsibilityacrossdevelopers,deployers,and clinicalusers;continuousmonitoringofagent interactions(33,40).


### Increasedclinician



### dependenceand



### automationbias


Agentconsensusandconﬁdent


### reasoningbehaviorsencourage



### clinicianstodefertoAIoutputsrather



### thanexercisingindependentclinical


judgment(35,41). Riskofdeskilling;reducedcritical oversight;inappropriateacceptanceof incorrectorbiasedrecommendations;


### erosionofprofessionalautonomy


(42,43). Human-centeredinterfacedesignemphasizing uncertainty;mandatoryoverrideanddissent mechanisms;trainingprogramsonAI limitations;preservationofclinicianauthorityin decisionhierarchies( 33,35).


### Erosionofhuman



### oversightand



### control


Multi-agentsystemsoperatewith goal-directedautonomy,negotiating


### andexecutingtaskswithlimited


real-timehumanintervention( 24,26).


### Humanoversightbecomesprocedural


ratherthansubstantive;delayed detectionofharmfulactions;dilutionof


### humanmoralagencyin


human-machineteams( 33,35,43). Tieredautonomy(automatingroutinetaskswhile requiringapprovalforcriticalones);enforceable human-in-the-loopstructures;real-timealerts; reversibilityofAIactions( 15,33).


### Privacyanddata



### securityrisks


Inter-agentcommunicationrequires


### frequentsharingofsensitivepatientdata


acrossdistributedcomponents,


### increasingattacksurfacesandaudit


complexity(24,45,46,48). Elevatedriskofdataleakage, unauthorizedaccess,andregulatory non-compliance;diminishedpatient conﬁdentiality;inconsistent


### enforcementofprivacypoliciesacross


agents(33,46,63). Federatedandprivacy-preservingsystem architectures;decentralizedidentityveriﬁcation; Blockchaintechnologyforimmutablelogs; “accountability-by-design”standards (40,45,48,49).


### Threatstopatient



### autonomyand



### informedconsent



### Patientsandcliniciansmaynot



### understandhowagenticsystems


inﬂuenceclinicaldecisionsortheextent ofAIautonomyinvolved( 26,31). Invalidorweakenedinformedconsent; subtlemanipulationofhealthchoices; algorithmicpaternalism;diminished patientagencyandself-determination (26,31). TransparentdisclosureofAIinvolvement; explainablesummariestailoredtopatients;


### consentprocessesexplicitlyaddressingAI


agency;clinicianmediationtocontextualizeAI recommendations(31).


### Contextual



### blindnessandloss



### ofnuance



### Agentreasoningprioritizesgeneralized


patternsandoptimizationgoals,often failingtoincorporateindividual, cultural,orpsychosocialcontext (37,43).


### Genericorinappropriate


recommendations;ethicalinsensitivity; reducedpersonalizationofcare;


### misalignmentwithpatientvalues


(24,37,43). Context-awaresystemdesign;integrationof clinician-suppliedcontextualinputs;ethical constraintlayersadaptabletolocalnorms; preservationofhumanjudgmentforvalue-laden decisions(24). cannot meaningfully interrogate how such recommendations are produced, undermining transparency, informed consent, and professional accountability. For instance, agentic systems in radiology coordinating image interpretation, clinical correlation, reporting, and communication create layered opacity that exceeds theexplanatorycapacityofconventionalexplainableAItechniques designedforisolateddiagnosticmodels( 15). Empirical evidence from human–AI collaboration studies shows that when AI systems operate as part of distributed teams, accountability becomes asymmetrically assigned: humans tend to assume responsibility for failures, while successes are implicitly attributed to the system as a whole (35). This imbalance is intensiﬁed when system reasoning is opaque, as users lack the informational basis needed to contest or contextualize AI outputs. Increased cognitive load from interacting with multiple agents further discourages critical engagement, fostering automation bias and overreliance (35). Frontiersin PublicHealth 05 frontiersin.org

---

<!-- Page 6 -->

Xie et al. 10.3389/fpubh.2026.1792627 Regulatory and governance analyses included in the review indicatethatcompoundopacityalsoexposeslimitationsinexisting oversight frameworks. Current regulatory paradigms are largely built around static, single-purpose AI systems with well-deﬁned functionality (33). In contrast, agentic and multi-agent systems are adaptive, broad in scope, and capable of autonomous goaldirected behavior, making their approval, monitoring, and postdeployment evaluation substantially more diﬃcult (24, 33). The opacity generated at the system level therefore persists even when individualagentsarewell-deﬁnedortechnicallyconstrained.


### 3.2 Error propagation and attribution



### challenges


Multi-agent AI systems in healthcare introduce distinctive challenges related to how errors emerge, propagate, and are attributed across distributed agent architectures. Unlike clinical decision support tools that utilize a single model, multiagent systems depend on sequential and parallel interactions among specialized agents, each executing speciﬁc cognitive or operational tasks ( 24). An error introduced at any point— encompassing data preprocessing, intermediate reasoning, interagent communication, or the execution of autonomous actions— can propagate through the system, thereby modifying subsequent decisions in ways that are challenging to identify or reconstruct (6, 15).Inclinicalworkﬂows,early-stageinaccuraciesmaybeampliﬁed when subsequent agents treat prior outputs as authoritative inputs ratherthanprobabilisticorrevisablesignals. Attribution of responsibility becomes correspondingly complex. Traditional clinical accountability frameworks presume that negative results can be traced back to a speciﬁc decisionmaker,tool,orprofessionalaction( 24).Incontrast,multi-agentAI systems distribute decision-making authority across autonomous components, none of which may exert full control over the ﬁnal recommendation or action. Legal and regulatory analyses of autonomous and semi-autonomous healthcare technologies note that responsibility is often diﬀused among developers, deployers, clinicians, and institutions, with no clear locus of fault when algorithmic behavior contributes to patient harm (6, 31). This diﬀusion is intensiﬁed in multi-agent settings, where no single agent’s output is independently suﬃcient to explain the outcome (15). The technical characteristics of agentic systems further complicateattribution.Manyagentsarepoweredbylargelanguage models or adaptive learning components whose internal state evolves over time, sometimes in response to other agents’ outputs (36). This temporal and relational dependency makes post-hoc reconstruction of decision paths unreliable, particularly when system logs are incomplete or lack semantic detail. Analyses of agentic AI architectures emphasize that inter-agent negotiation, delegation, and error-handling routines may generate emergent behaviors that were neither explicitly programmed nor anticipated during validation ( 37). When such emergent behaviors lead to clinical error, assigning responsibility to a single algorithmic component or human overseer becomes conceptually andpracticallychallenging( 36). Regulatory discussions around AI agents in healthcare further emphasize that error attribution, rather than mere system oversight, becomes fundamentally problematic in multi-agent settings. While existing medical device approval frameworks assume that adverse outcomes can be linked to a discrete system or function, autonomous multi-agent architectures distribute decision-making authority across dynamically interacting components (24, 33). As a result, even when harmful outcomes are identiﬁed, it remains unclear which agent, developer, deployer, or clinical actor should be audited, sanctioned, or held legally responsible, revealing a structural mismatch between distributed AI agency and liability-based regulatory models ( 38). This ambiguity underscores the growing importance of establishing an eﬀectiveresponsibilityattributionframeworkthatclearlydelineates and coordinates obligations among developers, deployers, and end users of agentic systems, particularly in high-risk clinical environments(39). Proposed technical responses, such as cryptographically secured audit trails or formally veriﬁed ethical constraints, aim to improve traceability by enforcing immutable records of agent actions and decision states (40). These approaches seek to preserve a veriﬁable chain of causation across interacting agents, even when internal reasoning processes remain partially opaque. However, their eﬀectiveness depends on the granularity of logging and the extent to which agent interactions can be meaningfully formalized (15). Without such safeguards, error propagation in multi-agent healthcare systems risks producing clinically signiﬁcant harms for which responsibility cannot be clearly assigned, leaving patients, clinicians, and institutions without eﬀective mechanisms for redressoraccountability( 24).


### 3.3 Increased clinical dependence on AI



### outputs


The deployment of multi-agent AI systems in healthcare environments has altered the cognitive and professional dynamics of clinical decision-making, producing a marked increase in clinician dependence on AI outputs. A high level of functional autonomy can create an illusion of infallibility; when a network of specialized agents collaborates to produce a diagnosis or treatment plan,theoutputcarriesaveneerofconsensusthatispsychologically diﬃcult for a human clinician to challenge (35, 41). Brohi et al. (24) suggest that the comprehensive capabilities of these systems encourageapassiveacceptanceofalgorithmicauthority,potentially leading clinicians to disregard their own professional intuition or conﬂictingpatientdatawhenitdivergesfromtheagents’consensus. Beyondhospitalenvironments,overrelianceextendsintodirect-toconsumerdigitalmentalhealthplatforms. This pattern of dependence also appears in consumer-facing digital mental health services. Panda and Binkley(42)observe that users of AI-based therapy chatbots frequently develop attachmentlike relationships, relying on algorithmic feedback in the absence of professional oversight. Such reliance complicates responsibility attribution and alters ethical assumptions surrounding care delivery, indicating a need for governance approaches that Frontiersin PublicHealth 06 frontiersin.org

---

<!-- Page 7 -->

Xie et al. 10.3389/fpubh.2026.1792627 emphasize transparency and user agency rather than restrictive control. The scale of cognitive delegation in modern healthcare further intensiﬁes these concerns. As multi-agent systems take on increasingly complex analytical responsibilities—such as imaging interpretation, longitudinal data synthesis, and workﬂow optimization—the risk of professional skill erosion becomes more pronounced. Sapkota et al. (36) highlight this concern in the context of radiology, where continuous reliance on autonomous agents for image interpretation may degrade the diagnostic acuity of human practitioners over time. Similarly, Holmes et al.(26) indicate that if clinicians habitually defer to agentic systems for high-level reasoning and data synthesis, the essential human skill of critical clinical judgment may atrophy, leaving providers illequipped to function eﬀectively during system failures or in edge caseswheretheAIlackscontext. Furthermore, the interactive nature of multi-agent systems fundamentally alters the human-AI relationship. Youseﬁ et al.(35) demonstrated that when users interact with AI agents that exhibit conﬁdent reasoning behavior, accountability perception shifts— usersattributesuccesstothesystembutassumepersonalblamefor failures. This asymmetric accountability, paired with automation bias, accelerates dependency and erodes critical engagement with AI-assisted decisions. The interactive process obscures the probabilistic and potentially ﬂawed nature of the underlying models, leading practitioners to attribute a higher degree of competence to the system than is technically warranted ( 37). Consequently, the deep integration of these systems threatens to reduce the clinician’s role to that of a passive observer, eroding the intellectualindependencenecessaryforsafemedicalpractice( 20).


### 3.4 Erosionofhumanoversightandcontrol


When multi-agent AI systems are integrated into healthcare architectures, they move beyond mere decision support to a dynamic where software entities actively negotiate and execute tasks with signiﬁcant functional autonomy. This operational independence creates a critical ethical challenge regarding the erosion of meaningful human oversight. As these systems become capable of perceiving environments and acting upon them without direct real-time input, the role of the clinician risks transforming fromanactivedecision-makertoapassivesupervisorofautomated processes (31). For instance, Youseﬁ et al. (35) demonstrate that users interacting with “team-like” AI conﬁgurations often exhibit skewed conﬁdence calibration, leading to a dynamic where human oversight transforms from an active safeguard into a procedural formality. In such scenarios, the “human-in-the-loop” servesprimarilytorubber-stampautonomousdecisionsratherthan rigorouslyverifythem. Thephenomenonextendsbeyondpsychologicaldependenceto structurallossofcontrol.Multi-agentAIframeworkssuchasthose surveyed by Bani Issa(31) are designed to achieve goal-oriented autonomy through planning, memory, and inter-agent reasoning loops.Whilethesefeaturesimproveoperationaleﬃciency,theyalso allow systems to act adaptively and self-correct without explicit human intervention, thereby displacing the clinician’s central role in directing the system’s trajectory. As Brohi et al.(24) observe, once an instruction is issued, these systems perform much of their workﬂow autonomously—querying databases, synthesizing information, and executing procedures with minimal feedback loops to human operators. In high-stakes clinical settings, such semi-autonomous continuity risks decisions unfolding without timely human awareness or intervention, especially when agents coordinateacrossdiagnosticandtreatmentmodules. In surgical environments, where robotic and algorithmic control must coexist with human intent, this diﬀusion of control becomes even more legally and ethically complex. Bani Issa (31) discuss the challenges of determining culpability when semi-autonomous surgical systems act with partial independence. Failures resulting from algorithmic error or malfunction create “responsibility gaps” in existing legal doctrines that assume human intent or negligence. Traditional malpractice models falter when clinical harm arises from decisions distributed across both human surgeons and autonomous agents. This distributed responsibility structure mirrors the ethical fragmentation noted by Reiter et al. (43), who argue that as AI systems are granted adaptive moral reasoningcapabilities,humanmoralagencybecomesdilutedrather thanstrengthened,blurringtheboundariesofethicalaccountability withinhuman–machineteams. Fromanethicaldesignperspective,existingresearchhighlights that restoring signiﬁcant human oversight necessitates systems that maintain interpretability and uphold supervisory control structures.Hutleretal. (44)arguethatembeddingnon-maleﬁcence (“do no harm”) as an operative design principle demands explicit delineation of an AI’s sphere of responsibility and limits of autonomous action. Similarly, Hu et al.(45) call for transparent accountability architectures within agentic systems, ensuring that AI actions remain traceable and reversible by human operators at every stage. However, implementing such constraints is technically diﬃcult in distributed agent ecosystems where decisions are emergentratherthanlinear.


### 3.5 Privacy and data security risks


Due to their inherently complex architecture—characterized by inter-agent communication, distributed processing, and the dynamic exchange of sensitive patient information—the implementationof multi-agentAI systems inhealthcare intensiﬁes longstanding privacy and data security concerns (40). Multi-agent frameworks amplify data exposure pathways by introducing multipleautonomouscomponents—eachpotentiallyaccessingand transmitting personal health data across decentralized networks (46). This raises substantial risks regarding unauthorized access, dataleakage,andnon-transparentdatause. Brohi et al.(24) emphasize that the interaction between agents often generates intricate data ﬂows, which are diﬃcult to audit or control,particularlywhenagentsaredesignedwithvaryingdegrees of autonomy and access privileges. The lack of a uniﬁed data protection interface across these agents can result in fragmented securitypracticesandinconsistentenforcementofprivacypolicies. For example, while one agent might comply with encryption and access control protocols, another might interact with third-party Frontiersin PublicHealth 07 frontiersin.org

---

<!-- Page 8 -->

Xie et al. 10.3389/fpubh.2026.1792627 APIs or external databases without adequate safeguards, eﬀectively weakeningtheentiresystem’sdefenseperimeter( 46). TheseconcernsarecompoundedbytherelianceonLLMsasthe reasoning core in many agentic systems. LLMs may inadvertently memorize and regurgitate personal health information from training or interaction data, especially when not ﬁne-tuned with rigorous privacy-preserving constraints (45). Furthermore, the use of Retrieval-Augmented Generation (RAG) frameworks in medical agents—designed to enhance context-aware reasoning— can increase the risk of data exposure if retrieval databases include sensitiveorunﬁlteredpatientrecords( 46). From a systems architecture perspective, privacy risks are exacerbated by opaque communication among agents, particularly when explainability mechanisms are absent or underdeveloped. A lack of visibility into inter-agent message content or decision justiﬁcations impairs data traceability, making it diﬃcult to determine how and why a particular data element was accessed, stored, or acted upon (6, 24). In healthcare, where regulatory compliance frameworks such as HIPAA or GDPR mandate clear audit trails for protected health information, this represents a signiﬁcantchallengetolegalandethicalaccountability( 45,47). Proposed mitigation strategies in the literature include the implementation of zero-knowledge proofs and decentralized identity veriﬁcation to ensure that agents can validate queries without exposing underlying data ( 48). Privacy-preserving federatedarchitectures,coupledwithstrongend-to-endencryption and real-time anomaly detection, have also been recommended to reduce the system-wide impact of compromised nodes (48). However, these solutions often come at the cost of increased computational overhead or decreased responsiveness—both of whichmaybeunacceptableintime-sensitiveclinicalsettings( 48).


### 3.6 Patient autonomy and informed



### consent


Patient autonomy—the right of individuals to make voluntary and informed decisions about their medical care—faces renewed tension within multi-agent AI systems. As decision-making is distributed among interacting agents, patients often encounter recommendations that are diﬃcult to trace to a single accountable source, complicating the conditions for informed consent (24). The decentralized design of these systems may obscure how data are processed and how clinical inferences are reached, reducing the transparency essential for informed choice (49). This lack of interpretabilitychallengesthecoreethicalrequirementthatpatients must comprehend the risks and beneﬁts of a procedure; if the chain of reasoning among interacting agents is inscrutable even to domain experts, the resulting consent may be technically invalid (29). Empirical evidence reinforces the ethical priority of respecting patient decisions in AI-mediated care. Soares et al. (50) experimentally examined moral judgments in healthcare interactions involving human and robotic agents. Their ﬁndings showthat“moralacceptancewashigherwhentheagentsrespected the patient’s autonomy than when they prioritized beneﬁcence or non-maleﬁcence.” Philosophical analyses of artiﬁcial moral agents further contextualize patient autonomy in systems containing reasoning AI entities. Reiter et al.(43)deﬁne an AMA as an “agent capableofengaginginmoralbehaviororatleastavoidingimmoral behavior.” They caution that autonomy in moral reasoning does not transfer ethical responsibility from humans to machines; developers and clinicians must remain accountable for ensuring that autonomous decisions respect human dignity and informed choice. Empirical evidence also indicates a substantial gap between thedeploymentofautonomoustechnologiesandpatientawareness of machine involvement. In the context of robotic surgery, for example, Bani Issa (31) indicates that a signiﬁcant majority of patients remained unaware of the system’s autonomous features, highlighting a failure in current protocols to transparently disclose the extent of AI agency in high-stakes procedures. Beyond procedural transparency, the generative capabilities of these agents introduce the risk of algorithmic paternalism, where AI systems may subtly nudge patients toward speciﬁc health choices or frame information based on training data biases rather than the patient’s individualvalues( 26). Thesechallengesareexacerbatedindirect-to-userapplications, particularly in digital mental health, where the interaction is unmediated by clinicians (42). Users of AI-powered therapeutic agents often form attachment-like relationships with the system, cultivatingadependencythatcircumventsprofessionalsupervision and potentially exploits user vulnerability under the pretense of empathetic care (42). Furthermore, in clinical environments, the occurrence of automation bias among healthcare professionals underminespatientrights;ifcliniciansfunctionaspassiveconduits for multi-agent consensus without critical assessment, they neglect their role as the essential protective barrier between algorithmic outputandpatientconsent( 24).


### 3.7 Contextual blindness and loss of



### nuance


Contextual blindness arises when algorithmic healthcare decisions lose sensitivity to individual circumstances and complex, real-world clinical contexts. Luo et al. (37) observe that while these models possess vast globalized knowledge, they lack the “contextual background and cultural adaptability” required for speciﬁc professional environments. In rehabilitation medicine, for instance, this results in the generation of generic treatment recommendations that fail to account for the ambiguous or nuancedconditionsofindividualpatients,highlightingasigniﬁcant gap between processing medical facts and exercising clinical reasoning(37). In clinical radiology, Salehi et al.(15) describe how agentic AI frameworks can improve workﬂow eﬃciency but dilute situational awareness; inter-agent reasoning chains obscure how contextual detail is lost, as clinicians are unable to trace how or why certainpatient-speciﬁcfactorsweredeprioritizedduringinference. Conversational agents in chronic disease management exhibit similar tendencies. Hu et al. (45) note that LLM-driven agents performwellingivinggeneralbehavioraladvicebutoftenoverlook Frontiersin PublicHealth 08 frontiersin.org

---

<!-- Page 9 -->

Xie et al. 10.3389/fpubh.2026.1792627 how other health problems and psychological factors aﬀect a patient’sabilitytofollowtreatment. Brohi et al. (24) attribute the loss of nuance in agentic systems to failures in “context management,” where local agent reasoning, bounded by memory and goal constraints, decouples from the complexity of the patient’s original context. High-level orchestrationagentsaggregateandsummarizedata,oftenomitting the edge cases or contextually signiﬁcant signals that frequently carrydecisiveclinicalweight. Contextual rigidity presents a signiﬁcant obstacle to the integration of ethical limitations within these systems. Thurzo (40) observes that although formal ethical frameworks, including deonticlogic,facilitatemathematicalvalidationofsafetyprotocols, they are often inadequate for addressing the “full complexity of real-life dilemmas,” which necessitate the reconciliation of cultural subtletiesandconﬂictingvalues.Correspondingly,Hutleretal. (44) contend that diﬀerentiating between acceptable and unacceptable harms necessitates an understanding of moral salience that is highly contingent upon context; for instance, a robot might ﬁnd itchallengingtodistinguishbetweenatherapeuticsurgicalincision and an unintentional injury absent a nuanced comprehension of medicalintentandsituationalexigency. Moreover, the absence of authentic social comprehension within artiﬁcial agents engenders a disparity between human and machine decision-making processes in sensitive situations. Kneer and Viehoﬀ (51) posit that formal models frequently overlook “subtle contextual cues” and the intricacies inherent in human ethical judgment, thereby producing decisions that are insensitive to the speciﬁcs of a given situation. This perspective is further supported by Reiter et al.(43), who argue that existing computational models are still inadequate in fully representing the complexity of human ethical reasoning, especially concerning cultural diﬀerences and the psychological distance between the decision-maker and the patient. Given that agents lack the “lived experience” necessary to eﬀectively navigate these social dynamics,theyaresusceptibletoreinforcingnormativehierarchies or prioritizing economic eﬃciency at the expense of the moral subtletiesessentialforpersonalizedhealthcare( 43).


### 4 Discussion


4.1 Ethical risks of multi-agent AI systems


### in healthcare


This narrative review synthesizes recent (2022—2025) scholarship on ethical concerns raised by multi-agent AI systems in healthcare, emphasizing how responsibility and accountability aredistributedorobscuredwhenclinicaltasksaredelegatedacross interacting autonomous agents . Across 21 included records, seven recurring challenges were identiﬁed—compound opacity, error propagation and attribution diﬃculty, clinician dependence and automation bias, erosion of meaningful oversight, privacy/security risks, threats to autonomy and informed consent, and contextual blindness. Taken together, these ﬁndings suggest that multi-agent AI systems do not merely “add” risks on top of existing medical AI concerns; rather, they reconﬁgure the ethical landscape by making clinical agency emergent from interactions among multiple components and actors, thereby weakening traditional assumptions about traceability, contestability, and professional control(6,15,31,43,52). A primary implication of these ﬁndings is that the “compound opacity” inherent in multi-agent architectures fundamentally challenges the current medical liability paradigm. Unlike static decision support tools where errors can often be traced to a speciﬁc algorithm or user input, multi-agent systems generate outcomes through dynamic negotiation and intermediate steps that may be opaque even to developers ( 33). This creates a “manyhands”problemwherethelocusofcontrolbecomesdiﬀuse, validating concerns raised by Reiter et al.(43) and Hughes et al. (6) that current frameworks predicated on individual negligence are insuﬃcient. When an error propagates through a chain of agents—as described in the results regarding error cascading (6, 15)—theresulting“responsibilitygap”leavespatientswithoutclear redress and institutions without clear targets for remediation. Consequently, the reliance onpost-hoc reconstruction of decision pathways, which is standard in medical malpractice analysis, becomes technically unfeasible without the implementation of immutableaudittrailsor“transparentaccountabilityarchitectures” asproposedbyrecentliterature( 45). Beyond the diﬃculty of tracing errors, the adaptive nature of these systems introduces a layer of unpredictability that complicates foreseeability, a key component of legal negligence. As agents negotiate strategies to achieve clinical goals, they may exhibit emergent behaviors that were neither programmed nor anticipated during validation (38). This creates a distinct tension with regulatory paradigms that assume ﬁxed functionality. If a multi-agent system autonomously alters its workﬂow to optimize eﬃciency but inadvertently violates a safety protocol, assigning blame becomes conceptually diﬃcult: the developer did not code thespeciﬁcerror,andtheclinicianmaynothavehadthevisibilityto intervene (53). This suggests that governance models must evolve from pre-market approval of static devices to continuous, realtimemonitoringofagentbehavior,treatingthesesystemsmorelike autonomousstaﬀmembersthanpassivetools. This diﬀusion of responsibility is inextricably linked to the psychological impact on human clinicians, speciﬁcally the risks of dependence and the erosion of oversight. The review highlights a paradox: as agentic systems become more capable and “teamlike” in their interactions, the human capacity for critical oversight diminishes (35). The ﬁndings regarding automation bias suggest that the conversational nature of Large Language Model-driven agentscreatesaveneerofconsensusthatispsychologicallydiﬃcult for clinicians to challenge (41). This supports the concern that the “human-in-the-loop” is transitioning from an active decisionmaker to a passive ratiﬁcation mechanism, potentially leading to the deskilling of medical professionals ( 26). If clinicians habituallydefertothesynthesizedoutputsofmulti-agentnetworks because the cognitive load of verifying their complex reasoning is too high, the legal and ethical safety net provided by human judgment is eﬀectively removed. This is particularly acute in surgical environments, where the distinction between algorithmic assistance and autonomous control is increasingly Frontiersin PublicHealth 09 frontiersin.org

---

<!-- Page 10 -->

Xie et al. 10.3389/fpubh.2026.1792627 blurred, complicating the attribution of culpability when adverse eventsoccur( 31). Furthermore, the shift toward distributed agentic architectures exacerbates technical vulnerabilities, particularly regarding data privacy and security. The “black network” created by interacting agents ampliﬁes the attack surface for patient data, as the necessity foragentstoexchangeinformationcreatescomplexdataﬂowsthat are diﬃcult to secure and audit (24, 46). The review indicates that fragmented security practices—where one agent is highly secure while another interacts with third-party APIs without adequate safeguards—canweakentheentiresystem’sdefenseperimeter.The riskiscompoundedbythetendencyofLLMstomemorizesensitive training data, which conﬂicts with privacy standards such as the righttobeforgotten( 45).Thisimpliesthatfutureimplementations must move toward inter-agent protocols and federated learning architectures to ensure that the increased utility of multi-agent systemsdoesnotcomeatthecostofpatientconﬁdentiality( 48). Ultimately, these technical and professional shifts converge to threaten the core of patient-centered care: autonomy and contextual sensitivity. The review identiﬁes “contextual blindness” as a signiﬁcant barrier to safe deployment, where agents optimize for generalized clinical goals while missing the nuanced, valueladen realities of individual patients ( 37). There is a risk of algorithmic paternalism, where AI systems subtly nudge patients toward speciﬁc health choices based on training data biases rather than the patient’s individual values ( 26). Moreover, as noted by Hutler et al. (44), artiﬁcial agents often struggle to distinguish between permissible and impermissible harms, lacking the moral salience to diﬀerentiate between a necessary therapeutic intervention and an accidental injury. If a multi-agent system negotiates a care pathway based on probabilistic eﬃciency without understanding the “lived experience” of the patient (43), and if the clinician cannot explain the system’s “why” due to compound opacity, the ethical validity of informed consent is compromised (49).


### 4.2 Strategies for ethical mitigation and



### governance


To address the aforementioned diﬃculties, a comprehensive strategy is essential to ensure the responsible deployment of multiagent AI systems in healthcare. Importantly, the seven ethical challenges identiﬁed in this review are not merely conceptual concerns, but closely correspond to principles and regulatory requirements already emerging in international AI governance frameworks. For example, WHO guidance on AI ethics highlights transparency, human autonomy, and equity as core values for health AI (54), which directly relate to the challenges of explainability, preservation of clinician agency, and avoidance of bias in multi-agent AI systems. Similarly, the EU AI Act translates theseethicalprinciplesintomoreconcreteobligationsbyrequiring high-risk AI systems to support traceability through logging, enable meaningful human oversight, and operate under lifecyclebased risk management requirements (55). Taken together, these developments indicate that the ethical risks associated with multiagent AI systems in healthcare—such as opacity, weakened human control, and safety concerns—are increasingly being recognized within formal governance structures. In this section, we discuss these ethical risks in relation to existing governance developments and propose corresponding mitigation strategies to support the safe, transparent, and patient-centered use of multi-agent AI systemsinhealthcare.


### 4.2.1 Adaptive governance and regulatory



### evolution


Regulatory frameworks must adapt, moving beyond the perception of AI systems as static entities. Freyer et al. (33) contend that existing legislation is inadequate given the expansive scope and adaptability of AI agents. To address this deﬁciency, experts advocate for adaptive oversight, including “regulatory sandboxes” where multi-agent systems can be evaluated under supervision to observe emergent behaviors prior to widespread implementation. This perspective is consistent with the notion of conditional approvals, which necessitate continuous oversight and pre-established change control protocols, thereby conceptualizing medicalAISystemsasadaptiveentitiesratherthanstaticproducts. Moreover, Niraula et al. (39) propose the development of legal structures that clearly delineate liability among developers, deployers, and end-users. Such frameworks might encompass shared liability models, wherein vendors are responsible for technical precision within speciﬁed conﬁdence intervals, while cliniciansmaintainultimateauthorityoverclinicaljudgments( 37). In parallel, international governance frameworks are increasingly moving from principle-level endorsement to operational regulation of healthcare AI. Rather than merely reaﬃrming values such as transparency, human autonomy, and accountability, these frameworks begin to specify how such values should be implemented in practice. For example, WHO guidance on AI for health emphasizes the need for ongoing oversight of AI-supported decision-making, auditability of algorithmic processes, and protection of patient rights throughout deployment and use (56). Similarly, the EU AI Act translates these governance expectations into concrete obligations for high-risk systems by requiring lifecycle-based risk management, post-market monitoring, data governance controls, transparency toward users, meaningful human oversight, and safeguards for accuracy, robustness, and cybersecurity (55). In this sense, contemporary governance frameworks do more than acknowledge the ethical risks of agentic AI in healthcare; they progressively establish enforceable mechanisms through which opacity, diminished human control, and safety risks can be monitored, mitigated, and institutionallygoverned. 4.2.2 Human-AI interaction and oversight


### safeguards


To mitigate the potential for automation bias and the erosion of human control, scholars recommend interaction models that rigorouslydeﬁneroleboundaries.Inaccordancewiththispremise, Salehietal. (15)andFahrneretal. (57)suggestthatAIagentsshould be assigned data processing and pattern recognition tasks, while Frontiersin PublicHealth 10 frontiersin.org

---

<!-- Page 11 -->

Xie et al. 10.3389/fpubh.2026.1792627 humansshouldretaintheresponsibilitiesofnuancedjudgmentand contextualintegration. Eﬀectivemitigationrequireshuman-centeredinterfacedesigns that emphasize uncertainty. Rather than presenting AI consensus as a deﬁnitive fact, interfaces should visually represent conﬂicting agent outputs or conﬁdence gaps to trigger critical clinician engagement (33, 35). Furthermore, systems must incorporate mandatoryoverrideanddissentmechanisms,ensuringthathuman operators can intervene and reverse agent actions (reversibility) when necessary (15). Panda and Binkley (42) also suggest that employing tiered autonomy, wherein routine operations are automatedwhilecriticaldecisionsnecessitatehumanapproval,can mitigatethe“rubber-stamping”eﬀect. One practical way to operationalize tiered autonomy in healthcare AI is to assign task authority according to clinical risk and reversibility, rather than treating autonomy as uniform across the system (58). For example, low-risk and reversible functions such as documentation drafting or information retrieval may be executed with greater agent autonomy, whereas interpretive functions may require clinician conﬁrmation, and high-stakes actions aﬀecting diagnosis, treatment, or patient safety should remain subject to explicit human authorization. Escalation should be triggered when inter-agent disagreement emerges, when conﬁdence falls below predeﬁned thresholds, or when an action crosses a predeﬁned clinical risk boundary. Framed in this way, phased autonomy is not a ﬁxed taxonomy, but an illustrative governance pattern for converting human oversight into an enforceableworkﬂowconstraint( 6,58). These technical safeguards must be paralleled by professional development.Brohietal. (24)andYouseﬁetal. (35)emphasizethe need for training programs speciﬁcally focused on AI limitations. Clinicians must be educated not only on how to use these systems but on where they are likely to fail, thereby preserving the “intellectual independence” required to challenge algorithmic authority(35). However, depending solely on clinicians to oversee complex algorithmic systems may not be suﬃcient, given the technical complexity of multi-agent systems. To address this deﬁciency, Thurzo (40) advocates for the creation of a specialized “Ethical AI Oﬃcer.” This position, comparable to an aviation safety inspector, would be tasked with verifying that agentic architectures comply with “mathematically provable ethical constraints.” Their duties would encompass more than general governance; they would also involvecomprehensivepre-deploymentaudits—employingmodelchecking and zero-knowledge proofs—and ongoing runtime monitoringthroughcryptographicallysecuredlogs.Byformalizing such a role, healthcare organizations can institute a crucial human element of oversight that supplements internal AI protections, thereby ensuring the feasibility of forensic analysis in the event of negativeconsequences. 4.2.3 Transparency, explainability, and contextual


### design


ConventionalexplainableAIapproachesfrequentlyfallshortin the context of multi-agent AI systems. A hierarchical explanation architecture is suggested as a potential remedy ( 45), oﬀering explanations across various levels: individual agent reasoning, inter-agent coordination logic, and a system-level summary for the end-user. Salehi et al. (15) highlight the importance of these explanations being readily accessible, enabling clinicians to investigate agent dynamics if a consensus is not readily apparent. Recording inter-agent communication in natural language can, moreover,generateacomprehensibleaudittrail,therebyrendering the “black box” of agent negotiation more transparent for subsequentanalysis( 24). To address “contextual blindness,” contemporary scholarship advocates for the incorporation of ethical constraint layers and context-aware design principles. These architectural elements enable systems to adjust to local standards and to give precedence to values, such as non-maleﬁcence, rather than solely optimizing for eﬃciency (24, 43). Furthermore, workﬂows should incorporate dedicated interfaces for clinician-provided contextual inputs, thereby enabling providers to manually introduce social, cultural, or psychological factors into the agent’s reasoning, factors that the AImightotherwisefailtoconsider( 24). 4.2.4 Privacy-preserving design and


### accountability


Tomitigatedatasecurityconcernswithindistributednetworks, privacy-by-design principles are crucial. By using techniques like federated learning and zero-knowledge proofs, agents can work together without sharing raw patient data ( 48). In addition, decentralized identity veriﬁcation helps ensure that agents are who they say they are, without exposing the entire network to unauthorized access ( 45). Chaﬀer et al. (49) also suggest using blockchain technology to create unchangeable records of agent interactions and data access. This would improve security and patient trust through transparent veriﬁcation. Finally, strong accountability measures, such as requiring audit logs for all agent decisions, ensure that responsibility can be traced in case of negative outcomes, thus moving the industry toward a standard of “accountability-by-design”(6,45). To reinforce accountability-by-design, a structured audit trail should capture key details of each agent’s actions ( 59, 60). At minimum, every agent-initiated decision or recommendation wouldbeloggedwiththeagent’sidentityandrole,theinputdataor triggerthattheagentreceived,theoutputitgenerated(e.g.,decision or alert), and the agent’s conﬁdence level or uncertainty estimate for that output (60). The log should also record any downstream eﬀects – for instance, which other agent or module consumed that output – and whether a human override occurred or an escalation was triggered during that process. By including these elements, the audittrailcreatesaplay-by-playrecordofhowinter-agentdecisions unfold. Notably, such logs must be secure and tamper-evident. To ensure the immutability and veriﬁability of agent interaction records, methods such as cryptographically signed log entries or blockchain-based ledgers have been proposed; however, simpler, robust logging frameworks can also be adequate, provided they are engineered to prevent modiﬁcation. The primary objective is to render the multi-agent system’s behavior subject to inspection: Frontiersin PublicHealth 11 frontiersin.org

---

<!-- Page 12 -->

Xie et al. 10.3389/fpubh.2026.1792627 when every action is documented transparently, investigators can trace outcomes back through the sequence of agent decisions Phiri (59). This enables eﬀective auditing and accountability, as any erroneous or harmful decision can be attributed to the responsible agent and context, facilitating corrective measures andlearning. 4.2.5 Patient-centered agency and informed


### consent


TheintroductionofagenticAInecessitatesareconsiderationof patient interaction and consent, since conventional consent forms are insuﬃcient for autonomous systems. Mitigation strategies must encompass the transparent disclosure of AI involvement, thereby ensuring that patients are explicitly informed when they are engaging with an AI agent or when an agent has exerted a substantialinﬂuenceontheircareplan( 31). To facilitate valid informed consent, systems should generate explainable summaries speciﬁcally designed for patients, translating intricate inter-agent reasoning into readily understandable language that emphasizes potential risks and available alternatives (31). Furthermore, clinician mediation is essential; healthcare providers must function as “contextualizers,” interpreting AI recommendations in the context of the patient’s valuestoavertalgorithmicpaternalism.Thesemeasuresarecrucial to safeguarding patient autonomy, even amidst the increasing prevalenceofautonomousdecision-making( 6,31).


### 4.2.6 Integrated governance framework for


multi-agent AI systems in healthcare The mitigation strategies discussed above suggest that the ethical governance of multi-agent AI systems in healthcare should be understood as a continuous and layered process rather than a single technical or regulatory intervention. We summarize the mitigation strategies identiﬁed in the reviewed literature into a layered governance framework for multi-agent AI systems in healthcare. As shown inFigure2, governance runs through the full pathway of system use, beginning with system inputs, moving through inter-agent reasoning and execution, and extending to human oversight, institutional compliance, and post-deployment feedback. This structure shows that ethical risk emerges not only from ﬁnal outputs, but also from upstream data inputs, internal agentinteractions,anddownstreamorganizationalresponses. More speciﬁcally, the ﬁgure highlights the multi-agent system itselfasthemainsitewhereriskssuchasopacity,errorpropagation, privacyleakage,andcontextualblindnessarise.Theserisksarethen moderated through layered clinician oversight, including review points, override mechanisms, escalation pathways, and patient disclosure and consent. At the institutional level, governance is reinforced through audit logs, clear accountability allocation, and ongoing regulatory or ethics review. The ﬁnal feedback layer furtherindicatesthatgovernanceshouldcontinueafterdeployment throughincidentreviewandmodelorprocessupdating. Taken together, Figure2 is best understood not as a ﬁxed technical blueprint, but as a conceptual summary of how ethical safeguards should be distributed across the lifecycle of FIGURE 2 Governance ﬂowchart and layered oversight architecture for multi-agent AI systems in healthcare. Frontiersin PublicHealth 12 frontiersin.org

---

<!-- Page 13 -->

Xie et al. 10.3389/fpubh.2026.1792627 multi-agent AI use in healthcare. Its central implication is that the safe deployment of these systems depends not only on model performance, but also on sustained human control, institutional accountability,andcontinuousfeedbackafterimplementation.


### 4.3 Implementation barriers and



### governance costs


Implementing ethical governance of AI systems in healthcare faces several practical hurdles, despite supportive policies and governanceframeworks.Workforcetrainingburdensareaprimary concern: clinicians and staﬀ must attain AI literacy to eﬀectively use and oversee complex agent systems. Both international and national bodies recognize this need – the EU AI Act expects organizations to ensure a “suﬃcient level of AI literacy” among personnel interacting with AI (55), and the American Medical Association (AMA) has recently moved to expand AI training across the medical education continuum (61). Without substantial investment in training (e.g., standardized curricula and continuing education on AI (61)), hospitals risk gaps in oversight capabilities, undermining the human-control safeguards envisioned by AI regulation. A further impediment stems from legal and attributional ambiguity, speciﬁcally the uncertainty surrounding accountability when an AI-generated decision results in harm. Conventional liability structures encounter diﬃculties in the context of multi-agent autonomy, as accountability may be dispersed among developers, providers, and frontline clinicians. The World Health Organization’s recommendations have underscored the complexitiesinherentinestablishing“liabilityregimes”forartiﬁcial intelligence within the healthcare sector (56). Simultaneously, the American Medical Association has observed a rise in physician unease concerning the “new liability issues” that AI applications present (62). This ambiguity in accountability may prompt healthcare institutions to exercise restraint in the deployment of AI systems, motivated by apprehensions regarding potential malpractice litigation or regulatory repercussions arising from inaccurate automated suggestions. Clearer attribution models (potentially via policy or insurance innovations) are needed to assure practitioners that they will not unfairly shoulder blame for algorithmic errors – or conversely, to ensure that accountability is appropriately shared so that no decision goes unchecked due to confusionoverliability. In addition, the integration and continuous oversight costs of ethical multi-agent AI systems are non-trivial. Deploying multiagent AI systems in real clinical workﬂows requires signiﬁcant systemintegrationeﬀort—ensuringinteroperabilitywithelectronic healthrecordsystems,datagovernancecompliance,andalignment withexisting clinicalprocesses.Moreover, maintainingcontinuous oversight (as ethics and law demand) entails ongoing monitoring, validation, and updating of AI behaviors. WHO explicitly recommends continuous evaluation of AI tools after deployment to catch issues that arise in practice ( 54) .T h eE UA IA c t makes this a formal obligation: providers of high-risk AI must implement post-market monitoring systems to track performance and compliance throughout the AI’s lifecycle (55). This need for perpetual vigilance—from real-time performance auditing to periodic re-certiﬁcation – translates into substantial operational costs. Regulators have tried to ease the burden (e.g., allowing ﬁrms to integrate new monitoring duties with existing quality management systems to “minimize additional burdens” (55), and AMA’sgovernancetoolkiturgesthatAIoversightprocessesbe“not burdensome”(62)).Nonetheless,dedicatingstaﬀ,ITinfrastructure, and funding to sustain rigorous oversight (such as reviewing AI decisions, managing updates, and ensuring datasets remain biasfree) is an ongoing expense that many resource-strapped health systems ﬁnd challenging. These structural hurdles—workforce preparation,legalclarity,andresourcesforcontinuousgovernance – can slow the translation of high-level ethical AI principles into day-to-day practice, underscoring that adaptive regulation must be matched by practical support for the healthcare organizations taskedwithimplementation( 56,62).


### 5 Conclusions


This review examined the complex ethical landscape surrounding multi-agent AI systems in healthcare published between 2022 and 2025. As these systems become increasingly autonomous, distributed, and interdependent, they introduce ethical challenges that go beyond those posed by single-model AI, particularly regarding accountability, transparency, and the preservation of patient trust. Although recent scholarship has proposed a range of technical safeguards and ethical frameworks to mitigate these risks, responsible implementation cannot be achieved solely through technological solutions. The integration of multi-agent AI into clinical environments must therefore be accompanied by robust ethical governance structures, clear lines of responsibility, and mechanisms that ensure meaningful human oversight throughout the care pathway. Moreover, sustained attention to professional judgment, explainability, and patient engagement remains essential to align these systems with the core values of patient-centered care. Future research should operationalize adaptive governance mechanisms through interdisciplinary pilot programs co-designed by clinicians, ethicists, and policymakers. Establishing real-time oversight mechanisms for multi-agent AI will be essential to maintain trust, safety, and accountability in public health systems adopting agentic technologies.


### Author contributions


ZX: Data curation, Validation, Writing – review & editing, Conceptualization,Resources,Projectadministration,Supervision, Formal analysis, Writing – original draft, Funding acquisition. HW: Data curation, Writing – original draft, Methodology, Writing – review & editing, Software, Project administration, Resources, Formal analysis. LD: Writing – review & editing, Formal analysis, Methodology, Validation, Data curation. ZW: Writing – review & editing, Supervision, Software, Validation, Conceptualization,Projectadministration.HS:Writing–review& Frontiersin PublicHealth 13 frontiersin.org

---

<!-- Page 14 -->

Xie et al. 10.3389/fpubh.2026.1792627 editing, Methodology, Supervision, Conceptualization, Validation, Visualization. JQ: Writing – original draft, Validation, Formal analysis, Writing – review & editing, Data curation, Methodology, Projectadministration.


### Funding


The author(s) declared that ﬁnancial support was received for this work and/or its publication. This work was supported by the Shanghai Municipal Commission of Economy and Information Technology (SHEITC) Project 2024-GZL-RGZN-01020, and the Shanghai Science and Technology Commission Research Projects No.23692107300andNo.202121511101200. Conﬂict of interest The author(s) declared that this work was conducted in the absence of any commercial or ﬁnancial relationships that could be construedasapotentialconﬂictofinterest.


### Generative AI statement


The author(s) declared that generative AI was used in the creation of this manuscript. Generative AI was employed for the grammaticalrevisionandformattingcorrectionofthisarticle. Any alternative text (alt text) provided alongside ﬁgures in this article has been generated by Frontiers with the support of artiﬁcial intelligence and reasonable eﬀorts have been made to ensure accuracy, including review by the authors wherever possible. If you identify any issues, please contactus. Publisher’s note All claims expressed in this article are solely those of the authors and do not necessarily represent those of their aﬃliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article, or claim that may be made by its manufacturer, is not guaranteed or endorsedbythepublisher.


### References


1 .J i a n gF ,J i a n gY ,Z h iH ,D o n gY ,M aS ,W a n gY ,e ta l .A r t i ﬁ c i a li n t e l l i g e n c e in healthcare: past, present and future. Stroke Vasc Neurol . (2017) 2:230–43. doi:10.1136/svn-2017-000101 2. Yu KH, Beam AL, Kohane I. Artiﬁcial intelligence in healthcare.Nat Biomed Eng. (2018)2:719–31.doi:10.1038/s41551-018-0305-z 3. Thamma SR. Agentic AI for clinical decision support: real-time diagnosis, triage, and treatment planning. Int J Sci Res Sci Eng Technol . (2025). 12:428–33. doi:10.32628/IJSRSET251265 4. Zheng H, Shi Z, Yi P. MedCoAct: conﬁdence-aware multi-agent collaboration for completeclinicaldecision. ArXiv.(2025).doi:10.1109/BIBM66473.2025.11356820 5. Acharya D, Kuppan K, Bhaskaracharya D. Agentic AI: autonomous intelligence for complex goals—a comprehensive survey. IEEE Access . (2025) 13:18912–36. doi:10.1109/ACCESS.2025.3532853 6. Hughes L, Dwivedi YK, Malik T, Shawosh M, Albashrawi M, Jeon I, et al. AI agents andagenticsystems:amulti-expertanalysis. J Comput Inform Syst.(2025)65:489–517. doi:10.1080/08874417.2025.2483832 7. Dorri A, Kanhere S, Jurdak R. Multi-agent systems: a survey.IEEE Access. (2018) 6:28573–93.doi:10.1109/ACCESS.2018.2831228 8. Jiang F, Dong L, Peng Y, Wang K, Yang K, Pan C, et al. Large language model enhancedmulti-agentsystemsfor6Gcommunications. IEEE Wireless Commun.(2023) 31:48–55.doi:10.1109/MWC.016.2300600 9. Jimenez-Romero C, Yegenoglu A, Blum C. Multi-agent systems powered by large language models: applications in swarm intelligence.Front Artif Intell . (2025) 8:1593017.doi:10.3389/frai.2025.1593017 10. Guo T, Chen X, Wang Y, Chang R, Pei S, Chawla N, et al.L a r g eL a n g u a g eM o d e l based Multi-Agents: A Survey of Progress and Challenges (2024).p.8048–57. 11. Chen YJ, Albarqawi A, Chen CS. Enhancing clinical decision-making: integrating multi-agent systems with ethical AI governance. In: 2025 IEEE Conference on Computational Intelligence in Bioinformatics and Computational Biology (CIBCB) (2025).p.1–7. 12. Chen YJ, Albarqawi A, Chen CS. Reinforcing Clinical Decision Support through Multi-AgentSystemsandEthicalAIGovernance. ArXiv:2504.03699.(2025). 13. GorenshteinA,OmarM,GlicksbergBS,NadkarniG,KlangE.AIagentsinclinical medicine:asystematicreview. medRxiv.(2025).doi:10.1101/2025.08.22.25334232 14. Liu F, Niu Y, Zhang Q, Wang K, Dong Z, Wong IN, et al. A foundational architecture for AI agents in healthcare. Cell Rep Med . (2025) 6:102374. doi:10.1016/j.xcrm.2025.102374 15. Salehi S, Singh Y, Habibi P, Erickson B. Beyond single systems: how multi-agent ai is reshaping ethics in radiology. Bioengineering. (2025) 12:1100. doi:10.3390/bioengineering12101100 16. KimJ,LuiB,GoldsteinPA,RubinJE,WhiteRS,JotwaniR.Fromdatatodecisions: harnessingmulti-agentsystemsforsafer,smarter,andmorepersonalizedperioperative care. J Pers Med.(2025)15:540.doi:10.3390/jpm15110540 17. Nalla SMR. AI-powered medical coding: a multi-agent GenAI system for clean claims. JI n f o r mS y s tE n gM a n a g.(2025)10:1175–87.doi:10.52783/jisem.v10i57s.12544 18. Hanna MG, Pantanowitz L, Jackson B, Palmer O, Visweswaran S, Pantanowitz J, et al. Ethical and bias considerations in artiﬁcial intelligence (AI)/machine learning. Modern Pathol . (2024) 38:100686. doi: 10.1016/j.modpat.2024.1 00686 19. Zhang J, Zhang ZM. Ethics and governance of trustworthy medical artiﬁcial intelligence. BMC Med Inform Decis Mak . (2023) 23:7. doi:10.1186/s12911-023-02103-9 20. ˇCartolovni A, Tomici´c A, Mosler E. Ethical, legal, and social considerations of AI-based medical decision-support tools: a scoping review.Int J Med Inform . (2022) 161:104738.doi:10.1016/j.ijmedinf.2022.104738 21. Gal K, Grosz B. Multi-agent systems: technical & ethical challenges of functioning inamixedgroup. Daedalus.(2022)151:114–26.doi:10.1162/daed_a_01904 22. Hammond L, Chan A, Clifton J, Hoelscher-Obermaier J, Khan A, McLean E, et al. Multi-agentrisksfromadvancedAI. ArXiv:2502.14143.(2025). 23. DrorI.Biasedandbiasing:thehiddenbiascascadeandbiassnowballeﬀects. Behav Sci.(2025)15:490.doi:10.3390/bs15040490 24. Brohi S, ul-ain Mastoi Q, Jhanjhi NZ, Pillai T. A research landscape of agentic AI and large language models: applications, challenges and future directions.Algorithms. (2025)18:499.doi:10.3390/a18080499 25. Raza S, Sapkota R, Karkee M, Emmanouilidis C. TRiSM for agentic AI: a review of trust, risk, and security management in LLM-based agentic multi-agent systems.AI Open.(2025)7:71–95.doi:10.1016/j.aiopen.2026.02.006 26. Holmes SA, Faria V, Moulton EA. Generative AI in healthcare: challenges to patient agency and ethical implications. Front Dig Health . (2025) 7:1524553. doi:10.3389/fdgth.2025.1524553 27. MenezesVP,ChowdhuryMJM,MahmoodA.Anagenticframeworkforcompliant, ethical and trustworthy GenAI applications in healthcare. In:Proceedings of the 2025 Australasian Computer Science Week . New York, NY: Association for Computing Machinery(ACM)(2025).doi:10.1145/3727166.3727191 Frontiersin PublicHealth 14 frontiersin.org

---

<!-- Page 15 -->

Xie et al. 10.3389/fpubh.2026.1792627 28. Alqithami S. Adaptive accountability in networked multi-agent systems. In: Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society .N e wY o r k ,N Y : AssociationforComputingMachinery(ACM)(2025).doi:10.1609/aies.v8i1.36536 29. Morley J, Machado C, Burr C, Cowls J, Joshi I, Taddeo M, et al. The ethics of AI in health care: a mapping review. Soc. Sci. Med . (2020) 260:113172. doi:10.1016/j.socscimed.2020.113172 30. Korukoglu FB, Rishan RM, Elhamer Z, Lakamana S, Zhang J, Bozkurt S. Mapping ethicalguidelinesforAIinhealthcare:aglobalperspective. Stud Health Technol Inform. (2025)327:1358–62.doi:10.3233/SHTI250624 31. Bani Issa H. Robotic surgery and the law: deﬁning control and criminal responsibility. J Soft Comput Data Min . (2025) 6:423–34. doi:10.30880/jscdm.2025.06.01.028 32. Baethge C, Goldbeck-Wood S, Mertens S. SANRA—a scale for the quality assessment of narrative review articles. Res Integrity Peer Rev . (2019) 4:5. doi:10.1186/s41073-019-0064-8 33. Freyer O, Jayabalan S, Kather JN, Gilbert S. Overcoming regulatory barriers to the implementation of AI agents in healthcare. Nat Med . (2025) 31:3239–43. doi:10.1038/s41591-025-03841-1 34. NwekeIN,OgadahCO,KoshechkinK,OluwasegunPM.Multi-agentAIsystemsin healthcare: a systematic review enhancing clinical decision-making.Asian J Med Princ Clin Pract.(2025).doi:10.9734/ajmpcp/2025/v8i1288 35. Youseﬁ M, Shahi A, Shariﬁ M, Romera AJJ, Hoermann S, Piumsomboon T. Team dynamics in human-AI collaboration: eﬀects on conﬁdence, satisfaction, and accountability. In: Proceedings of the 27th International Conference on Multimodal Interaction(2025).doi:10.1145/3716553.3750776 36. Sapkota R, Roumeliotis KI, Karkee M. AI agents vs. agentic AI: a conceptual taxonomy, applications and challenges. Inf Fusion . (2025) 126:103599. doi:10.1016/j.inﬀus.2025.103599 37. Luo M, Duan Z, Gao J, Sun Y, Chen L, Feng X. Evaluating the role of ChatGPT in rehabilitation medicine: a narrative review.Front Dig Health . (2025) 7:1618510. doi:10.3389/fdgth.2025.1618510 38. Ke Y, Yang R, Lie S, Lim TXY, Ning Y, Li I, et al. Mitigating cognitive biases in clinical decision-making through multi-agent conversations using large language models:simulationstudy. JM e dI n t e r n e tR e s.(2024)26:59439.doi:10.2196/59439 39. Niraula D, Shotande M, Naqa IEE. Human-machine interaction in the age of generativeAI. Cancer J.(2025)31:797.doi:10.1097/PPO.0000000000000797 40. Thurzo A. Provable AI ethics and explainability in medical and educational AI agents: trustworthy ethical ﬁrewall. Electronics. (2025). doi:10.20944/preprints202502.2232.v1 41. Bellahsen-HarrarY,LubranoM,LépineC,BeaufrèreA,BocciarelliC,BrunetA,et al. Exploring the risks of over-reliance on AI in diagnostic pathology. What lessons can be learned to support the training of young pathologists?PLoS ONE . (2025) 20:e0323270.doi:10.1371/journal.pone.0323270 42. Panda OD, Binkley CE. Governance of direct-to-user digital mental health tools: emphasizing transparency over paternalism. Hastings Cent Rep . (2025) 3:29–33. doi:10.1002/hast.5009 43. Reiter P, Norman U, Weinberger N, Bruno B. Artiﬁcial moral agents: should machines take ethical responsibility? In: 2025 IEEE International Conference on Advanced Robotics and its Social Impacts (ARSO) (2025). p. 218–24. doi:10.1109/ARSO64737.2025.11124921 44. Hutler B, Rieder TN, Mathews DJH, Handelman D, Greenberg AM. Designing robots that do no harm: understanding the challenges of Ethics for Robots.AI Ethics. (2023)4:463–71.doi:10.1007/s43681-023-00283-8 45. Hu Y, Liu J, Jiang W. Large language models in nephrology: applications and challenges in chronic kidney disease management. Renal Fail. (2025) 47:2555686. doi:10.1080/0886022X.2025.2555686 46. SteinS,PilgermannM,WeberSB,SedlmayrM.LeveragingMDS2andSBOMdata for LLM-assisted vulnerability analysis of medical devices.Comput Struct Biotechnol J. (2025)28:267–80.doi:10.1016/j.csbj.2025.07.012 47.OdeOP ,KaluNC,A bbasS,ArshadA,InalegwuAI,KoshechkinK.Multi-agentAI systems in healthcare: systematic evidence synthesis via PRISMA of clinical decision supportsystems,roboticinterventions,andcriticalcare. Int J Latest Technol Eng Manag Appl Sci.(2025). 48. Cherif AN, Youssﬁ M, En-Naimani Z, Tadlaoui A, Soulami M, Bouattane O, et al. Cqrs and blockchain with zero-knowledge proofs for secure multi-agent decisionmaking. Int J Adv Comput Sci Applic.(2024).doi:10.14569/IJACSA.2024.0151188 49. Chaﬀer TJ, Littlejohn J, Nadarasa A, Lamschtein C. Self-Sovereign Patient as a Cornerstone of Healthcare 40. Blockchain Healthc Today . (2025) 8:1. doi:10.30953/bhty.v8.414 50. Soares A, Piçarra N, Giger JC, Oliveira R, Arriaga P. Ethics 4.0: ethical dilemmas in healthcare mediated by social robots.Int J Soc Robot. (2023) 15:807–23. doi:10.1007/s12369-023-00983-5 51. Kneer M, Viehoﬀ J. The hard problem of AI alignment: value forks in moral judgment. proceedings of the 2025. In:ACM Conference on Fairness, Accountability, and Transparency(2025).doi:10.2139/ssrn.5272172 52. Souza F, Souza A, Amorim BF, Cordeiro T. Towards Role deﬁnition in agile ai-based system development: perspectives and reﬂections. In: Proceedings of the XXIII Brazilian Symposium on Software Quality .N e wY o r k ,N Y : Association for Computing Machinery (ACM) (2024). doi: 10.1145/3701625.37 01661 53. Cestonaro C, Delicati A, Marcante B, Caenazzo L, Tozzo P. Deﬁning medical liability when artiﬁcial intelligence is applied on diagnostic algorithms: a systematic review. Front Med.(2023)10:1305756.doi:10.3389/fmed.2023.1305756 54. Goodman K, Litewka S, Malpani R, Pujari S, Reis A. Global health and big data: the WHO’s artiﬁcial intelligence guidance.South Afr J Sci . (2023) 119:14725. doi:10.17159/sajs.2023/14725 55. European Union. Regulation Laying Down Harmonised Rules on Artiﬁcial Intelligence (Artiﬁcial Intelligence Act).OﬃcialJournaloftheEuropeanUnion(2024). 56. World Health Organization. Ethics and Governance of Artiﬁcial Intelligence for Health: Guidance on Large Multi-Modal Models . Geneva: World Health Organization (2024). Available online at: https://www.who.int/publications/i/item/9789240084759 (AccessedMarch27,2026). 57. Fahrner LJ, Chen E, Topol E, Rajpurkar P. The generative era of medical AI.Cell. (2025)188:3648–60.doi:10.1016/j.cell.2025.05.018 58. Kim Y, Jeong H, Park C, Park E, Zhang H, Liu X, et al. Tiered agentic oversight: a hierarchicalmulti-agentsystemforAIsafetyinhealthcare. ArXiv:2506.12482.(2025). 59. Phiri CC. Creating characteristically auditable agentic AI systems. In:Proceedings of the Intelligent Robotics FAIR (2025).doi:10.1145/3759355.3759356 60. KulothunganV.UsingblockchainledgerstorecordAIdecisionsinIoT. IoT.(2025) 6:37.doi:10.3390/iot6030037 61. American Medical Association. AMA Adopts Policy to Advance AI Literacy in Medical Education(2025).Availableonlineat:https://www.ama-assn.org/press-center/ ama-press-releases/ama-adopts-policy-advance-ai-literacy-medical-education (AccessedMarch24,2026). 62. American Medical Association. To Implement Health AI, First Decide Who’s Accountable (2025). Available online at: https://www.ama-assn.org/practicemanagement/digital-health/implement-health-ai-ﬁrst-decide-who-s-accountable (AccessedMarch24,2026). 63. Esterhuyse CA, Müller T, van Binsbergen LT. JustAct: actions universally justiﬁed bypartialdynamicpolicies.In: Formal Techniques for Distributed Objects, Components, and Systems.CastiglioniV,FrancalanzaA,editors.Cham:SpringerNatureSwitzerland (2024).p.60–81.doi:10.1007/978-3-031-62645-6_4 Frontiersin PublicHealth 15 frontiersin.org
