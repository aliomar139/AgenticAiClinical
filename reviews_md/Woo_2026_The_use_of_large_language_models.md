---
title: "The use of large language models in clinical documentation: A scoping review"
first_author: "Woo"
year: 2026
doi: "10.1016/j.ijnurstu.2025.105322"
study_type: "Scoping Review"
source_pdf: "Woo_2026_The_use_of_large_language_models.pdf"
total_pages: 14
---

# The use of large language models in clinical documentation: A scoping review

**Authors/First Author:** Woo  
**Year:** 2026  
**Study Type:** Scoping Review  
**DOI / Identifier:** 10.1016/j.ijnurstu.2025.105322  
**Original PDF:** `Woo_2026_The_use_of_large_language_models.pdf` (14 pages)

---


<!-- Page 1 -->

International Journal of Nursing Studies 176 (2026) 105322 Available online 19 December 2025 0020-7489/© 2025 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY-NC-ND license ( http://creativecommons.org/licenses/bync-nd/4.0/). The use of large language models in clinical documentation: A


### scoping review


Brigitte Fong Yeong Wooa,b,c,*, Kenrick Catoa,d, Hannah Choa, Sang Bin Youa, Jiyoun Songa a UniversityofPennsylvaniaSchoolofNursing,Philadelphia,UnitedStatesofAmerica b TheCommonwealthFund,NewYork,UnitedStatesofAmerica c NursingAdministration,NgTengFongGeneralHospital,Singapore,Singapore d Children'sHospitalofPhiladelphia,Philadelphia,UnitedStatesofAmerica


### ARTICLE INFO


Keywords:


### Large language models



### Electronic health records



### Artificial intelligence



### Documentation



### ABSTRACT


Background:Clinicaldocumentationisessentialforsafe,high-qualitycarebuthasbecomeincreasinglycomplex, contributing to clinician burnout. Large language models offer potential to ease documentation by generating summaries, structuring data, and ensuring compliance. However, concerns remain regarding accuracy, bias, privacy, and regulatory risks. Objective:Tomapcurrentliteratureonlargelanguagemodelsapplicationsinclinicaldocumentation,evaluating their benefits, limitations, and ethical considerations. Information sources: Five electronic databases (i.e., PubMed, Scopus, CINAHL, Cochrane Library, and IEEE Xplore) covering peer-reviewed literature published in English between January 2009 and August 2025. Methods: This scoping review followed Arksey and OMalleys framework and was reported in accordance with PRISMA-ScR guidelines. Screening, data extraction, and quality appraisal were conducted independently by multiplereviewersusingJoannaBriggsInstitutetools.Findingsweresynthesizedusingdescriptiveandnarrative approaches. Results:Forty-onestudiesmetinclusioncriteria,mostoriginatingfromtheUnitedStates.Largelanguagemodels were primarily applied to clinical note generation, discharge summaries, and provider-patient encounter documentation. Key evaluation metrics included content accuracy, linguistic quality, and summarization performance.Largelanguagemodelsdemonstratedpotentialtoimprovedocumentationefficiencyandreadability, with some studies reporting up to 40 % time savings. However, concerns about factual inaccuracies, hallucinations, and reduced performance in complex cases were common. Clinician perceptions were mixed. Some foundnotesgeneratedbylargelanguagemodelshelpfulandwell-structured,whileothersraisedconcernsabout reliability, liability, and loss of clinical nuance. Ethical challenges included data privacy, security, and algorithmic bias, with varying levels of compliance across settings. Conclusions:Largelanguagemodelsholdsignificantpromiseforenhancingclinicaldocumentationbyimproving efficiency, standardization, and clarity. However, their safe and effective use requires rigorous attention to accuracy,ethicalsafeguards,andcliniciantrust.Integrationmustsupport,ratherthansupplant,clinicalreasoning andpatient-centeredcare.Co-designwithclinicians,real-worldevaluation,andartificialintelligenceliteracyare essential to ensure that these technologies augment, not erode, professional judgment and care quality. Registration: Open Science Framework Registries (https://osf.io/m4h3q).


### What is already known


• Clinical documentation is time-consuming and contributes to clinicianburnout. • Large language models may improve documentation but concerns overaccuracyandethicsremain. • Evidenceonlargelanguagemodeluseinclinicalnotesacrosssettings iscurrentlyfragmented. * Corresponding author at: Ng Teng Fong General Hospital, Nursing Administration, 1 Jurong East Street 21, Singapore 609606, Singapore. E-mailaddress: brigitte_woo@nuhs.edu.sg (B.F.Y. Woo).


### ContentslistsavailableatScienceDirect



### International Journal of Nursing Studies


journal homepage: www.elsevier.com/locate/ns https://doi.org/10.1016/j.ijnurstu.2025.105322 Received 6 May 2025; Received in revised form 9 December 2025; Accepted 16 December 2025

---

<!-- Page 2 -->

International Journal of Nursing Studies 176 (2026) 105322


### What this paper adds


• Large language models can reduce clinician workload and improve documentationreadability,butaccuracyconcernspersist. • Open-sourcelargelanguagemodelsoffergreatertransparency,while proprietarymodelsshowhigherperformance. • Over-reliance on large language models for clinical documentation risks undermining clinical reasoning, highlighting the need for AI literacy. 1. Background Clinicaldocumentationisacorecomponentofnursingandmedical practice, ensuring continuity of care, supporting clinical decisionmaking, and serving as a legal and regulatory record of patient interactions. Accurate and comprehensive documentation is essential for effective communication among multidisciplinary healthcare teams, facilitating safe patient care transitions, and improving overall care quality. However, the increasing complexity of healthcare documentation has placed a substantial burden on clinicians, contributing to administrative overload and clinician burnout. For instance, clinicians managingpatientswithmultiplecomorbiditiesmustdocumentdetailed assessments, medication reconciliations, and interdisciplinary care plans within electronic health records, requiring the synthesis of large volumesofinformationacrossdiverseclinicaldomainswithinstricttime constraints.Additionally,cliniciansaretaskedwithdocumentationthat supports regulatory and quality reporting, such as recording infection controlmeasures,fallsriskassessments,andpatienteducationactivities, whichmustmeetdetailedcompliancestandardsandareoftensubjectto external audit. Together, these complex documentation tasks highlight the growing administrative demands placed on healthcare providers (Gesneretal.,2022;Moyetal.,2021). Toaddressthischallenge,artificialintelligencehasbeenincreasingly exploredasameanstooptimizeclinicaldocumentationprocesses.One ofthemostpromisingadvancementsinthisfieldisthedevelopmentof large language models which are a subset of artificial intelligence designed to process, understand, and generate human-like text. These models, including OpenAIs GPT-4, Googles BERT, Metas LLaMA, and healthcare-specific models like Med-PaLM, leverage transformer architectures,whicharedeeplearningmachinelearningmodelsdesignedto process sequences of text, to generate contextually relevant and coherenttext(Nerellaetal.,2024). The application of large-scale large language models in clinical records can be traced back to the early 2010s, when recurrent neural networks and early deep learning models were first used to extract structured data from unstructured electronic health records (Shickel etal.,2018).Akeymilestonewastheintroductionoftransformer-based models, beginning with Googles BERT in 2018, which enabled more accurate clinical concept extraction and contextual understanding of medicaltext(Devlinetal.,2019).Thiswasfollowedbythedevelopment of domain-specific adaptations such as BioBERT (Lee et al., 2020) and ClinicalBERT (Alsentzer et al., 2019), which significantly advanced automated clinical note classification, cohort identification, and phenotyping.Morerecently,generativemodelssuchasGPT-3(Brownetal., 2020)anditssuccessorsmarkedaparadigmshiftbyenablingnotonly information retrieval but also fluent text generation for tasks such as summarizing clinical encounters, drafting discharge summaries, supporting patient-facing documentation, and ensuring compliance with standardizeddocumentationframeworks(Bedietal.,2025;Omaretal., 2024). Collectively, these landmark achievements illustrate the rapid evolution from natural language processing systems focused on information extraction to large language models capable of producing coherent,human-likeclinicaldocumentation. Despite these potential benefits, large language model-generated clinical documentation is still controversial regarding accuracy, reliability, and ethical implications, including factual inconsistencies, hallucinationorincorrectinformationthatcanresultinclinicalerrors, and training data biases that could worsen healthcare documentation quality disparities (Sallam, 2023). Ethical concerns related to patient privacy, data security, and regulatory compliance are significant, particularly given the sensitive nature of health information processed by large language models. Additionally, the lack of standardized evaluation frameworks for assessing large language model-generated clinical notes further complicates their integration into clinical practice (Mesk´oandTopol,2023). Giventheincreasingattentionandrapidadvancementsinthisarea, thereisaclearneedforacomprehensivesynthesisofexistingevidence specifically targetinglarge languagemodel use in nursing and medical documentation across diverse clinical contexts. While prior reviews haveexaminedartificialintelligencesbroaderroleinhealthcareandin nursing (Bedi et al., 2025; Hobensack et al., 2024; Yim et al., 2024), thesereviewshavelargelytreatedlargelanguagemodelsasasubsetof broader artificial intelligence and have not provided an in-depth analysis of their specific role in clinical documentation. To address this knowledge gap, our scoping review aims to systematically map the empiricalevidenceonlargelanguagemodelapplicationsinnursingand medicaldocumentation,characterizingstudydesigns,clinicalcontexts, and reported outcomes, while also identifying methodological challenges, ethical considerations, and directions for future research. Ultimately, this review seeks to inform clinical practice, policy development, and future research directions in clinical documentation leveraginglargelanguagemodels. 2. Methods This scoping review was conducted following the methodological framework proposed by Arksey and O'Malley (2005) which has five stages: (1) Identify the research question; (2) Identify relevant studies; (3)Studyselection;(4)Chartthedata;and(5)Collate,summarizeand report the results. The review's protocol was registered a priori at the OpenScienceFrameworkRegistries(https://osf.io/m4h3q).Thereview wasreportedaccordingtothePreferredReportingItemsforSystematic reviews and Meta-Analyses extension for Scoping Reviews checklist (Triccoetal.,2018)(SupplementaryFile1). 2.1. Stage1:identifytheresearchquestion This scoping review was conducted to explore the application and potentialoflargelanguagemodelsinoptimizingclinicaldocumentation across various clinical settings. Clinical documentation refers to the systematic process by which healthcare professionals record, update, andcommunicatepatient-relatedinformationwithintheclinicalrecord. Forthepurposeofthisreview,clinicaldocumentationencompassesall formsofwrittenorelectronicentriesmadebynursesanddoctorsduring orfollowingpatientcareencounters,withtheaimofsupportingclinical decision-making, ensuring continuity of care, meeting legal and regulatory requirements, and facilitating interdisciplinary communication. Theguidingresearchquestionswere: (1) What types of large language model applications have been explored for use in doctors' and nurses' notes within in-patient settings? (2) Whatarethemainmethodologicalapproaches(e.g.,qualitative, quantitative, mixed methods) used to study large language modelsinthiscontext? (3) What are the primary outcomes measured (e.g., accuracy, timesaving,cliniciansatisfaction)? (4) Whatpotentialbenefitsofusinglargelanguagemodelsinnursing and medical documentation have been identified in the literature? B.F.Y.Wooetal.

---

<!-- Page 3 -->

International Journal of Nursing Studies 176 (2026) 105322 (5) What challenges or limitations are associated with the use of large language models for medical recordkeeping, according to theliterature? 2.2. Stage2:identifyrelevantstudies A comprehensive search of peer-reviewed literature was conducted across five electronic databases: PubMed, Scopus, CINAHL, Cochrane Library,andIEEEXplore.TheinitialsearchwascarriedoutinOctober 2024.To ensure therobustness ofthe search,relevantMedicalSubject Headings,thesaurustermsandfree-textkeywordscorrespondingtotwo majorconcepts:(1)largelanguagemodelsand(2)clinicaldocumentation(Table1),wereappliedineachdatabase.Thesearchwasrestricted toarticlespublishedinEnglishbetweenJanuary2009andAugust2025 toensurerelevancetocontemporarytechnologicaladvancements. An updated search was conducted on August 4, 2025 across all databases. Citation chaining was performed using BibliZap to identify additionalstudiescitingorcitedbytheincludedarticles.Thesearchwas further supplemented bymanualscreening ofreference listsofeligible studies. A Bioinformatics Librarian from the University reviewed and validated the search strategy to ensure comprehensiveness and accuracy.ThefullsearchstrategyisdetailedinSupplementaryFile2. 2.3. Stage3:studyselection Thisreviewincludedpapersthatwere: (1) Originalresearchpublishedinpeer-reviewedjournals;and (2) Studiesthatexploretheapplicationorpotentialoflargelanguage models in optimizing medical or nursing documentation, includingclinicalnotes,consultationnotes,shiftsummaries,and discharge/admission summaries in all clinical settings (outpatient, inpatient, emergency department, intensive care unit, adult,andpediatriccare). Thisreviewexcluded: (1) Non-Englisharticles; (2) Studies focusing on artificial intelligence broadly, without specificreferencetolargelanguagemodels; (3) Studiesutilizinglargelanguagemodelsexclusivelyforradiology reports, laboratory investigations, pathology, medication administrationrecords,orassessmentchecklists: (4) Articlesthathavepoormethodologicalorreportingquality;and (5) Gray literature sources (preprints, dissertations, technical reports,orconferenceabstracts). The search results from all databases were exported to Endnote 21 (The Endnote Team, 2013) for duplicate removal, then imported into Rayyan (Ouzzani et al., 2016) for the screening. The title and abstract screeningwas conductedindependently bythree authors(BW,HC and SBY).Articlesmeetingtheeligibilitycriteriawereretrievedforfull-text review, which was conducted by three reviewers (BW, HC, and SBY). Discrepancies at any stage were resolved through team discussions amongBW,HC,SBYandJStoensureconsensus. 2.3.1. Criticalappraisal To ensure the quality and rigor of the included studies, a critical appraisal was conducted using standardized Joanna Briggs Institute tools appropriate for each study design (i.e., observational studies and randomizedcontrolledtrials). The selected articles were independently assessed by two pairs of reviewers(BWandHC;JSandSBY),witheachpairappraising50%of the studies. Methodological quality, risk of bias, and overall reliability were evaluated using a structured appraisal tool based on established criteria(BownandSutton,2010).Foreachcriterion,reviewersassigned oneofthreepossibleratings:Yes(Y)ifthecriterionwasclearlymet,No (N) if it was clearly not met, or Unclear (U) if there was insufficient information to make a judgment. The overall quality score for each studywascalculatedastheproportionofcriteriarated “Yes”outofthe total number of criteria assessed. Based on these scores, studies were categorizedasfollows: (1) Lowmethodologicalquality(lessthan40%) –Excludedfromthis review; (2) Mediummethodologicalquality(40to70%); (3) High methodological quality (more than 70 %) (Bown and Sutton,2010). 2.4. Stage4:chartthedata Astructureddataextractiontoolwascollaborativelydesignedbythe research team to define key variables essential for addressing the research questions (Levac et al., 2010). Before applying the tool to all selectedstudies,itwaspilot-testedbyBWandHCtoassessitsrelevance and effectiveness. A finalized data extraction tool was then used to systematicallycollectthefollowingstudycharacteristics: (1) Author,year,countryofstudy; (2) Studydesignandmethodology; (3) Clinicalsetting(outpatient,inpatient,emergency,intensivecare, adult,pediatric); (4) Type of medical documentation examined (e.g., clinical notes, dischargesummaries,shiftsummaries); (5) Largelanguagemodelsusedandtheirspecificapplications; (6) Outcomesrelatedtoaccuracy,efficiency,ethicalconsiderations, andimpactonclinicalworkflows;and (7) Identifiedchallengesandlimitations. Data extraction was conducted independently by BW and JS, and cross-checkedbyHCandSBYtoensureaccuracyandconsistency. Table 1 Conceptandkeywords. Concept1(LLMa)/Keywords,MeSH Termsb,MMc Concept2(ClinicalDocumentation)/ Keywords,MeSHb,MMc LargeLanguageModels(LLM)


### NaturalLanguageProcessing


(NLP) NaturalLanguageGenerator(NLG)


### Machinelearning


GenerativePre-trained Transformer(GPT)


### GoogleBard



### TransformerModel



### GenerativeLanguageModel



### DeepLearningLanguageModel


Pre-trainedLanguageModel


### NeuralLanguageModel



### NeuralNetworks



### Datatotext



### ChatGPT



### OpenAI



### Computationallinguistics



### MMNaturalLanguageProcessing



### MedicalRecordkeeping



### HealthcareDocumentation



### MedicalNotes


ElectronicHealthRecords(EHR)


### DoctorsNotes



### NursesNotes



### ClinicalDocumentation



### HealthcareInformatics


ElectronicMedicalRecords(EMR)


### HealthInformationManagement



### MedicalInformationManagement



### PatientInformationManagement



### HealthRecordsManagement



### MedicalRecordsManagement



### PatientRecordsManagement



### PatientDataManagement



### MedicalDocumentation



### InterdisciplinaryNotes



### MultidisciplinaryNotes



### Shiftsummaries



### Nursingentries



### Medicalentries



### Medicalsummaries


electronichealthrecords[MeSHTerms]


### MMElectronicHealthRecords



### MMNursingRecords


a LLM:LargeLanguageModel. b MeSHTerms:MedicalSubjectHeadings. c MM:MajorSubjectHeadings. B.F.Y.Wooetal.

---

<!-- Page 4 -->

International Journal of Nursing Studies 176 (2026) 105322 2.5. Stage5:collate,summarizeandreporttheresults Descriptivenumericalsummaryanalysiswasundertaken tocharacterize the included studies. The data was categorized to align with the research questions and extraction form (Arksey and O'Malley, 2005). Theselectedarticleswerereviewedmultipletimestoidentifyrecurring patterns and key insights. To generate the narrative synthesis, the research team conducted iterative reading of the included studies and compared extracted data across studies to identify commonalities, divergences,andemergentthemes.ThisprocesswasguidedbyBraunand Clarkes (2006) thematic analysis approach, enabling us to organize findings into coherent categories that reflected patterns across study contexts,methodologies,andreportedoutcomes. Consensus was achieved through structured team discussions. The preliminary summaries drafted by the first reviewer (BW) were reviewed by the other team members (HC, SBY and JS), who critically examined interpretations and raised alternative perspectives where appropriate. Disagreements were resolved through deliberation until agreement was reached, ensuring balanced interpretation and minimizingindividualbias(Levacetal.,2010).Thefullresearchteamthen collectively refined and validated the final synthesized findings. All analyses were presented in a narrative format, supplemented with descriptivetablestoenhanceclarityandtransparency. 3. Results ThePRISMAflowdiagramsummarizestheselectionprocess(Fig.1). Following the full-text review, 41 papers were assessed for methodologicalquality.Themajority(n=34)wereratedashighquality(83%), withtheexceptionofsevenstudies,whichwereratedasmediumquality (SupplementaryFile3).Giventheirsufficientmethodologicalrigor,all 41paperswereincludedinthesynthesis,andasummaryofthepapers arepresentedinSupplementaryFile4. 3.1. Studycharacteristics Thecharacteristicsoftheincludedpapersaredescribedandcitedin Table2.MajorityofthepapersoriginatedfromtheUnitedStates(US)(n =17),followedbyEurope(n=7)andAsiaPacific(n=7),withadditional contributions from the United Kingdom (UK) (n= 5), and the Middle East (n= 3). Among the 41 studies, two were multi-country studies. There was a predominance of observational studies (n= 37), three studies used a combination of qualitative and quantitative methodologies(Aalietal.,2025;Barak-Correnetal.,2024;Ganzingeretal.,2025), and only one study employed a randomized controlled trial design (Baker et al., 2024). Thirty studies utilized real-world data, defined as clinical documentation generated in actual care delivery settings (e.g., electronic health record notes, discharge summaries, consultation records), reflecting authentic clinical practice. In contrast, nine studies relied on simulated data, such as clinical vignettes, fabricated patient cases, or synthetic notes, which are commonly employed to test emerging technologies under controlled conditions before real-world implementation. This distinction is consistent with definitions in the broader informatics literature, where real-world data refers to health informationroutinelycollectedinclinicalsettings,whilesimulateddata encompasses constructed or artificial datasets designed for evaluation and training purposes (Makady et al., 2017; Corrigan-Curay et al., 2018). In studies (n= 39) which involved participants drafting or evaluating clinical notes, the participants comprised medical students (n= 25),residents(n=39),physicians[n=1020(heavilyinflatedbyTailor etal.s851responses)],andnurses(n=50).Theirsamplesizesranged fromtwoto489participants. Records identified from: Databases (n = 12,089): PubMed (n = 7178) Scopus (n = 2085) CINAHL (n = 1553) The Cochrane Library (n = 283) IEEE Xplore (n = 990)


### Records removed before


screening: Duplicate records removed* (n = 2646) Records (abstracts & titles)


### screened


(n = 9443) Records excluded** (n = 9323) Records (full texts) sought for


### retrieval


(n = 120)


### Records not retrieved


(n = 0) Records (full texts assessed for


### eligibility


(n = 120) Records excluded (n = 79): Study outcome (n = 44) Publication type (n = 19) Population (n = 11) Study setting (n = 5)


### Studies included in review


(n = 41)


### Identification of studies via databases



### noitacifitnedI



### Screening



### Included


Fig. 1. PRISMA diagram. *Rayyan was used to identify duplicates, crosschecked by a human. **No automation tools used, excluded by humans. Table 2 Characteristicsofincludedpapers(n=41). Characteristics n(%)


### Studydesign


Observational 37 (90) Mixed-methods 3(7) Randomizedcontrolledtrial 1(2)


### Geographiclocation


UnitedStatesofAmerica(USA) 17 (41) Europe 7(17) AsiaPacific 7(17) UnitedKingdom(UK) 5(12) MiddleEast 3(7) Multi-country 2(5)


### Settingofprimarystudies


Real-worlddata 30 (73) Simulatedcases 11 (27) Largelanguagemodelused/discusseda


### OpenAIModels


[ChatGPT(unspecified)/ChatGPT-4/GPT-4/GPT-3.5/GPT-3.5-turbo- 16k]


### GoogleModels


[BERT(andvariantslikeUTH-BERT,RoBERYa);T5,FLAN-T5,T5- Booksum(long-textsummarization);FLAN-UL2;PaLM2;PEGASUSPubMed;Gemini1.0]


### MetaModels


[LLaMA;LLaMA-2;LLaMA-2-Chat;Llama-27B;LLaMA38b;LLaMA Derivatives(Alpaca,Vicuna,Med-Alpaca)]


### OtherModels


[BART(Meta/FacebookAI);BART-Large-CNN;BLOOM-CLP-German; BART-LSG-conv;BART-DnC(divide-and-conquerfine-tuned);Claude; Mixtral8x7B] a Assomestudiesusemorethanonelargelanguagemodel,thetotalcountis over41. B.F.Y.Wooetal.

---

<!-- Page 5 -->

International Journal of Nursing Studies 176 (2026) 105322 3.2. Largelanguagemodelsandtheirapplications Table3providesanoverviewofthelargelanguagemodelsexamined in the included studies, describing their types, general characteristics, and uses in medical recordkeeping. Both proprietary and open-source models were represented. Proprietary models included ChatGPT (OpenAI, 2022, 2023), Claude (Anthropic, 2023), and Gemini 1.0 Pro (Google, 2023). These models were primarily applied to tasks such as drafting patient histories (Aali et al., 2025; Barak-Corren et al., 2024; GünandAktas¸,2025;Indrakantiet al.,2025;Luetal.,2025;Shemtob et al., 2025), supervisory notes (Barak-Corren et al., 2024), handoff briefs (Barak-Corren et al., 2024), discharge summaries (Falis et al., 2024;Ganzingeretal.,2025;GünandAktas¸,2025;JanotaandJanota, 2025; Kharko et al., 2024; Kim et al., 2024; Li et al., 2025; Lim et al., 2025; Schwieger et al., 2024; Tung et al., 2024; Urquhart et al., 2024; Williamsetal.,2025;Zaretskyetal.,2024),andsummarizingproviderpatientencounters. Open-source models encompassed encoder- and decoder-based architecturesaswellasinstruction-tunedvariants.Encoder-basedmodels suchasBERT(Devlinetal.,2019),RoBERTa(Liuetal.,2019),andUTHBERT (Ando et al., 2022) were commonly used for hospital course summarization(Hartmanetal.,2023;Searleetal.,2023),classification, andstructuringofnursingdocumentation(Moenetal.,2020).Decoderbased models such as LLaMA and LLaMA-2 (Meta AI, 2023a, 2023b), LLaMA-2-Chat (Meta AI, 2023b), and LLaMA-3 (Meta AI, 2024) were explored for discharge summaries (Heilmeyer et al., 2024; Urquhart et al.,2024)and specialistconsultationnotes (Heilmeyeret al.,2024). Instruction-tuned derivatives such as Vicuna (Vicuna Team, 2023), Alpaca(Taorietal.,2023),andMed-Alpaca(Hanetal.,2023)wereused in dialogue summarization (van Buchem et al., 2024; van Veen et al., 2024), progress notes, radiology reporting, and patient question answering(vanVeenetal.,2024). Hybridencoder–decoderarchitectures,includingBART(Lewisetal., 2019), T5 and its instruction-tuned variants FLAN-T5 and FLAN-UL2 (Chung et al., 2022; Raffel et al., 2020), and BLOOM-CLP-German (BigScience Workshop, n.d.), were applied to hospital course summaries(Hartmanetal.,2023;Searleetal.,2023),clinicalconversations (Navarro et al., 2025; Sezgin et al., 2024), and multilingual clinical documentation(Heilmeyeretal.,2024).Morerecentmixture-of-experts designs such as Mixtral 8x7B (Mistral AI, 2023) were also evaluated, particularlyindischargelettergeneration(Tailoretal.,2025). 3.3. Keyevaluationmetricsoflargelanguagemodels Table 4 summarizes the key metrics used to assess large language models performance in medical recordkeeping. The most commonly reported evaluation metrics were content accuracy and completeness, linguisticqualityandreadability,andsummarizationperformance,with additional domains capturing clinician assessments, comparisons of human versus large language model performance, and formatting or structuralanalysis. Contentaccuracyandcompletenesswereassessedthroughmeasures such as the proportion of sourced information (Ando et al., 2022), classificationaccuracy(Hartmanetal.,2023;Moenetal.,2020),factual correctness (Dubinski et al., 2024; Ganzinger et al., 2025; Schwieger et al.,2024;Williamset al.,2025),and agreementratesbetweenlarge language model-generated and physician-written reports (Heilmeyer etal.,2024;Indrakantietal.,2025).Studiesalsoexaminederrortypes such as omissions, additions, and incorrect facts, with some including harmfulness scoring adapting frameworks such as the Agency for HealthcareResearchandQuality(AHRQ)CommonFormatHarmScale (Kernbergetal.,2024;Williamsetal.,2025).Accuracyofstandardized nursing terminology (Johnson et al., 2025), recall, precision, and F1 scores(Bhayanaetal.,2025;DashtiandDashti,2024;Indrakantietal., 2025), and Source Chunking Approach for Large-scale inconsistency Evaluation fidelity score fidelity scores for handoff notes (Hartman Table 3 SummaryofLargeLanguageModelsinincludedpapers.


### LargeLanguage



### Modelname


Type &


### architecture



### Specialization Useinmedical



### recordkeeping



### Proprietymodels



### ChatGPTa


(unspecified), ChatGPT-4, GPTb-4,GPTb- 3.5,GPTb-3.5- turbo-16k, GPTb-4Turbo


### Transformerbasedmodels


(OpenAI,GPTb architecture)


### Conversational


AIc,text generation, summarization,


### generalNLPd


• Draftinghistory


### ofpresentillness


(Bakeretal., 2024;Bhayana etal.,2025) • Physician


### supervisorynotes


(Barak-Corren etal.,2024) • Hand-offbriefs (Barak-Corren etal.,2024) • Patient summaries(Aali etal.,2025; Barak-Corren etal.,2024;Gün andAktas¸,2025; Indrakantietal., 2025;Luetal., 2025;Shemtob etal.,2025) • Dischargeletters


### andsummaries


(Falisetal.,2024; Ganzingeretal., 2025;Günand Aktas¸,2025;


### Janotaand


Janota,2025; Kharkoetal., 2024;Kimetal., 2024;Lietal., 2025;Limetal., 2025;Schwieger etal.,2024;Tung etal.,2024; Urquhartetal., 2024;Williams etal.,2025; Zaretskyetal., 2024) • Summaryof provider-patient encounter(Ding etal.,2025;Misuracetal.,2025; Pateletal.,2025;


### vanBuchem


etal.,2024;van Veenetal.,2024) • Summaryof


### progressnotes


(GünandAktas¸, 2025;vanVeen etal.,2024) • Summaryof


### radiologyreports


(vanVeenetal., 2024) • Summaryof


### patientquestions


(vanVeenetal., 2024) • Nursingcareplan (Johnsonetal., 2025;Juetal., 2025) • Narrativenursing


### documentation


(Juetal.,2025) (continuedonnextpage) B.F.Y.Wooetal.

---

<!-- Page 6 -->

International Journal of Nursing Studies 176 (2026) 105322 Table 3(continued)


### LargeLanguage



### Modelname


Type &


### architecture



### Specialization Useinmedical



### recordkeeping


• Post-operation reports(Lim etal.,2025) • Patient-education materials(Gün andAktas¸,2025; Mohanetal., 2024) Claude Decoder-only Transformer( Anthropic,2023)


### Conversational


AIc,text


### processingand


summarization,


### content


generation,


### generalNLPd


• Post-operation reports(Lim etal.,2025) • Discharge summaries(Lim etal.,2025) Gemini1.0Pro Transformerbaseddecoder- only(Google, 2023)


### Conversational


AIc,generalNLPd tasks,coding


### support


• Summaryof provider-patient encounter(Patel etal.,2025) Open-sourcemodels BERT Encoder-based


### Transformer


(Google,2018) Textclassification,


### NLPd processing


• Hospitalcourse


### summaries


(Hartmanetal., 2023;Searle etal.,2023) • Nursingpoint-ofcaredocumenta- tion(Moenetal., 2020) • Spelling


### correctionfor


Non-English notes(Dashtiand Dashti,2024)


### Robustly



### Optimized



### BERTe



### Approach


(RoBERTa) Encoder-based


### Transformer


(Google,2018)


### Excelsintext



### classificationand



### othersupervised



### NLPd tasksafter


fine-tuning • Inpatienthandoff notes(Hartman etal.,2024) UTH-BERT Fine-tuned


### BERTe for



### medicaltext


(Japan,UTHClinicalBERTe)


### Medicaltext


processing,


### clinicalNLPd


• Discharge summaries(Ando etal.,2022) LLaMAf, LLaMAf-2 Decoder-based Transformer( MetaAI,2023a, 2023b)


### Generaltext


processing,opensourceLLMg,


### generalNLPd


• Discharge


### summaries


(Heilmeyeretal., 2024;Urquhart etal.,2024) • Non-English


### Specialist



### consultation


notes(Heilmeyer etal.,2024) • Inpatienthandoff notes(Hartman etal.,2024) LLaMAf-2-Chat Fine-tuned LLaMAf-2for


### conversational


AIa (MetaAI, 2023a,2023b)


### Conversational


AIc,optimizedfor


### chatinteractions


• Non-English


### Specialist



### consultation


notes(Heilmeyer etal.,2024) LLaMAf-3 Decoder-based Transformer( MetaAI,2024)


### Generaltext


processing,opensourceLLMg,


### generalNLPd


• Discharge summaries(Li etal.,2025) Vicuna Fine-tuned


### LLaMAf model


for


### conversational


AIa Dialogue-focused LLMg,user-centric


### conversationalAIc


• Summaryof provider-patient encounter(van Buchemetal., 2024;vanVeen etal.,2024) Table 3(continued)


### LargeLanguage



### Modelname


Type &


### architecture



### Specialization Useinmedical



### recordkeeping


• Summaryof


### progressnotes


(vanVeenetal., 2024) • Summaryof


### radiologyreports


(vanVeenetal., 2024) • Summaryof


### patientquestions


(vanVeenetal., 2024) Alpaca Fine-tuned


### LLaMAf


(Stanford) Instruction-tuned, open-sourceNLPd • Summaryof provider-patient encounter(van Buchemetal., 2024;vanVeen etal.,2024) • Summaryof


### progressnotes


(vanVeenetal., 2024) • Summaryof


### radiologyreports


(vanVeenetal., 2024) • Summaryof


### patientquestions


(vanVeenetal., 2024) Med-Alpaca Fine-tuned


### Alpacamodelfor


medicalQ&Ah MedicalQ&Ah, healthcare-specific


### NLPd


• Summaryof provider-patient encounter(van Buchemetal., 2024;vanVeen etal.,2024) • Summaryof


### progressnotes


(vanVeenetal., 2024) • Summaryof


### radiologyreports


(vanVeenetal., 2024) • Summaryof


### patientquestions


(vanVeenetal., 2024)


### BARTi HybridEncoderDecoderModel


(FacebookAI, 2019) Summarization, textrefinement,


### document



### structuring


• Hospitalcourse


### summaries


(Hartmanetal., 2023;Searle etal.,2023) • Summariesof


### clinical



### conversations


(Navarroetal., 2025;Sezgin etal.,2024) BLOOMj-CLPkGerman


### TransformerbasedBLOOMj


model,finetunedfor


### Germanmedical



### text



### Medicaltext



### summarizationfor



### Germanclinical



### documentation


• Non-English


### Specialist



### consultation


notes(Heilmeyer etal.,2024) T5l Text-to-Text


### Transfer



### Transformer


(Google)


### Text


transformation, summarization,


### machine



### translation


• Summariesof


### clinical



### conversations


(Navarroetal., 2025;Sezgin etal.,2024) FLANm-T5l Fine-tunedT5l


### forinstructionbasedtasks


(Google) Instruction-based NLPd,fine-tuned


### fordiversetext



### tasks


• Summaryof provider-patient encounter(van Buchemetal., (continuedonnextpage) B.F.Y.Wooetal.

---

<!-- Page 7 -->

International Journal of Nursing Studies 176 (2026) 105322 etal.,2024)werealsoreported. Linguistic quality and readability were commonly evaluated using clarity,coherence,andgrammaticalcorrectness(Holstead,2024;Janota and Janota, 2025). Readability scores included the Flesch–Kincaid Grade Level, Flesch–KincaidGradeLevel, ReadingEase, Coleman–Liau Index,andSimpleMeasureofGobbledygook(Barak-Correnetal.,2024; Hartman et al., 2023; Urquhart et al., 2024; Zaretsky et al., 2024; Lim et al., 2025; Tailor et al., 2025). Patient comprehension was assessed using tools such as Patient Education Materials Assessment Tool (PEMAT) Understandability Scale and satisfaction with plain-language summaries (Holstead, 2024; Zaretsky et al., 2024; Tailor et al., 2025). Conciseness was measured via word counts and physician feedback (Hartmanetal.,2023;Tungetal.,2024;Urquhartetal.,2024;vanVeen et al., 2024;Williams et al., 2025), and sentiment or empathy analysis was applied to examine tone and patient-centeredness (Kharko et al., 2024). Summarization performance was frequently assessed using RecallTable 3(continued)


### LargeLanguage



### Modelname


Type &


### architecture



### Specialization Useinmedical



### recordkeeping


2024;vanVeen etal.,2024) • Summaryof


### progressnotes


(vanVeenetal., 2024) • Summaryof


### radiologyreports


(vanVeenetal., 2024) • Summaryof


### patientquestions


(vanVeenetal., 2024) FLANm-UL2n Advanced


### versionof


FLANm-T5l with


### moreparameters


(Google) Advancedmultiturnreasoning, instruction-based AIc • Summaryof provider-patient encounter(van Buchemetal., 2024;vanVeen etal.,2024) • Summaryof


### progressnotes


(vanVeenetal., 2024) • Summaryof


### radiologyreports


(vanVeenetal., 2024) • Summaryof


### patientquestions


(vanVeenetal., 2024) Mixtral8x7B TransformerbasedMixtureof Experts(Mistral AI,2023) General-purpose LLMg,reasoning tasks,coding,


### multilingual



### coverage


• Dischargeletter


### andsummaries


(Tailoretal., 2025) a ChatGPT:ChatGenerativePre-trainedTransformer. b GPT:GenerativePre-trainedTransformer. c AI:ArtificialIntelligence. d NLP:NaturalLanguageProcessing. e BERT:BidirectionalEncoderRepresentationsfromTransformers. f LLaMA:LargeLanguageModelMetaAI. g LLM:LargeLangugageModel. h Q&A:QuestionandAnswer. i BART:BidirectionalandAuto-RegressiveTransformers. j BLOOM:BigScienceLargeOpen-scienceMultilingual. k CLP:Cross-LingualandProgressivetransferlearning. l T5:Text-to-TextTransferTransformer. m FLAN:Fine-tunedLanguageNet. n UL2:UnifyingLanguageLearningparadigms. Table 4 Keyevaluationmetricsassessinglargelanguagemodel'sperformanceinmedical recordkeeping.


### Category Evaluationmetrics Details



### Contentaccuracyand



### completeness



### Proportionofsourced


information(Andoetal., 2022)


### Amountofdataderived


frominpatientrecords. Classificationaccuracy( Hartmanetal.,2023;Moen etal.,2020)


### Correctclassificationof


diagnoses,treatments,and follow-ups. Factualcorrectness( Dubinskietal.,2024; Ganzingeretal.,2025; Schwiegeretal.,2024; Williamsetal.,2025) Ratedbyphysicians(e.g., %correctlyreported elements;errorcountsper summary). Typesoferrors(Kernberg etal.,2024;Williamsetal., 2025) Omissions,additions, incorrectfacts;


### harmfulnessscoring


[adaptedAgencyfor


### HealthcareResearchand


Quality(AHRQ)Common FormatHarmScale]. Agreementrates( Heilmeyeretal.,2024; Indrakantietal.,2025)


### AlignmentbetweenAIand


physician-writtenreports [e.g.,Intraclass


### CorrelationCoefficient


(ICC)reliability].


### Accuracyofstandardized


nursingterminology( Johnsonetal.,2025)


### AlignmentwithNorth



### AmericanNursing


DiagnosisAssociation/


### NursingInterventions


Classifications/Nursing


### OutcomesClassification


(NANDA/NIC/NOC) labels. Recall,precision,F1score( Bhayanaetal.,2025; DashtiandDashti,2024; Indrakantietal.,2025)


### Extractionperformancefor



### clinicalhistory


parameters,spelling correction,neurovascular data.


### SourceChunkingApproach


forLarge-scale


### inconsistencyEvaluation


(SCALE)fidelityscore( Hartmanetal.,2024)


### Assessesfaithfulnessof



### EmergencyMedicine


(EM)-to-inpatienthandoff notes.


### Linguisticqualityand



### readability


Clarity,coherence,and grammar(Holstead,2024; JanotaandJanota,2025)


### Assessedthroughmanual


reviewandratingscales. Readabilityscores(BarakCorrenetal.,2024; Hartmanetal.,2023; Urquhartetal.,2024; Zaretskyetal.,2024;Lim etal.,2025;Tailoretal., 2025) Flesch-Kincaid,Reading Ease,Coleman-LiauIndex,


### SimplifiedMeasureof


Gobbledygook(SMOG). Patientcomprehension( Holstead,2024;Zaretsky etal.,2024;Tailoretal., 2025)


### PatientEducation



### MaterialsAssessmentTool


(PEMAT),satisfactionwith plain-languagesummaries. Conciseness(Hartman etal.,2023;Tungetal., 2024;Urquhartetal., 2024;vanVeenetal., 2024;Williamsetal., 2025)


### Evaluatedbywordcount


andphysicianfeedback.


### Sentimentandempathy


analysis(Kharkoetal., 2024) Assessestone,empathy, andpatient-centeredness ofgeneratednotes.


### Summarization



### metrics



### Organizationand


sequencing(Urquhart etal.,2024;Shemtobetal., 2025)


### Qualityofstructuringand


logicalorderofevents. Recall-Orientated


### UnderstudyforGisting


Evaluation(ROUGE)and


### BilingualEvaluation


Understudy(BLEU)Scores Measuresprecision,recall, andF1-score;token-level metrics. (continuedonnextpage) B.F.Y.Wooetal.

---

<!-- Page 8 -->

International Journal of Nursing Studies 176 (2026) 105322 Oriented Understudy for Gisting Evaluation (ROUGE) and BiLingual Evaluation Understudy (BLEU) scores (Hartman et al., 2023; Searle etal.,2023;Sezginetal.,2024;vanBuchemetal.,2024;Lietal.,2025; Aali et al., 2025). Bidirectional Encoder Representations from TransformersScore(BERTScore)wasemployedtoassesssemanticsimilarity (van Buchem et al., 2024; Ding et al., 2025; Li et al., 2025; Aali et al., 2025). Some studies applied Unified Evaluation Framework (UniEval) metricsforcoherence, fluency, andrelevance(Navarroet al.,2025)or compared prompting methods statistically using Analysis of Variance andTukeystests(Kimetal.,2024;Aalietal.,2025).Eventorganization and sequencing were also assessed (Urquhart et al., 2024; Shemtob etal.,2025). Physician and clinician assessments included evaluations of efficiencyandeffort(Barak-Correnetal.,2024;Luetal.,2025),satisfaction with large language model-generated summaries (Barak-Corren et al., 2024;Tailoretal.,2025),andlevelsofacceptance(Cloughetal.,2024). Comparisons with expert-written summaries assessed quality and preferences(vanVeenetal.,2024;Shemtobetal.,2025).Risksofmedical harm were explicitly evaluated (van Veen et al., 2024; Williams et al., 2025),andonestudyexaminedclinicianoutcomessuchasburnoutand fulfillment using the Stanford Professional Fulfillment Index (Misurac etal.,2025). Human versus large language model performance comparisons lookedattimemetricsfordocumentation(vanBuchemetal.,2024;Lu et al., 2025; Lim et al., 2025), documentation quality scores using the Physician Documentation Quality Instrument (PDQI-9) (van Buchem etal.,2024;Pateletal.,2025;Kernbergetal.,2024),andhallucination occurrences (Urquhart et al., 2024; Schwieger et al., 2024; Williams etal.,2025).Blindedcomparativeratingsbetweenlargelanguagemodel andclinicianoutputswerealsoconducted(Bakeretal.,2024;Schwieger etal.,2024). Formatting and structural analysis evaluated inter-rater reliability (Urquhart et al., 2024; Li et al., 2025), subject heading accuracy, groupingcoherence,andparagraphmergingeffectiveness(Moenetal., 2020). Other measures included adherence to structural templates and formatconsistency(Schwiegeretal.,2024;Indrakantietal.,2025). 3.4. Impactoflargelanguagemodeluseinclinicaldocumentation 3.4.1. Efficiencyandtimesavings Several studies reported that large language models improved documentation efficiency by reducing the time required for summarization and note generation (Barak-Corren et al., 2024; Dubinski et al., 2024;Luetal.,2025;vanBuchemetal.,2024).Forinstance,ChatGPT decreaseddocumentationtimeby40%forsupervisorynotesincomplex cases(Barak-Correnetal.,2024),whilelargelanguagemodel-generated summaries required significantly less editing time than manually writtennotes(vanBuchemetal.,2024).Inneurosurgery,ChatGPTmarkedly reduced the time to complete discharge summaries and operative reports comparedtospeech-recognitionsoftware(Dubinski etal.,2024). Similarly,GPT-4ogeneratedhematologyrecordsin40sversus15min forresidents,withoutsignificantlossofquality(Luetal.,2025). In nursing contexts, large language model-assisted documentation tools reduced documentation time by approximately 40 % compared withtraditionalmethods(Juetal.,2025),whilelargelanguagemodelgenerated care plans reduced the burden of structuring nursing documentation (Johnson et al., 2025; Moen et al., 2020). In psychiatry, ChatGPT generated discharge summaries in 15 min compared with 90 min for psychotherapists, with comparable coherence and grammar scores (Janota and Janota, 2025). GPT-4-based systems also reduced documentationtimebyapproximately14minperdischargesummaryin palliativecaresettings(GünandAktas¸,2025). Beyond time metrics, studies also reported reduced cognitive load and enhanced workflow efficiency. Ambient artificial intelligence systems such as Nabla generated two-thirds of notes in real-world ambulatoryclinics,leadingtoreductionsinburnoutandimprovedwork-life Table 4(continued)


### Category Evaluationmetrics Details


(Hartmanetal.,2023; Searleetal.,2023;Sezgin etal.,2024;vanBuchem etal.,2024;Lietal.,2025; Aalietal.,2025)


### BidirectionalEncoder



### Representationsfrom


Transformers(BERT)Score (vanBuchemetal.,2024; Dingetal.,2025;Lietal., 2025;Aalietal.,2025)


### Semanticsimilaritywith


referencesummaries.


### UnifiedHolisticEvaluation



### forUnifiedMultimodel



### Understandingand


Generation(UniEval) metrics(Navarroetal., 2025) Coherence,fluency, consistency,relevance, overallquality.


### Comparisonofprompting



### methods(Kimetal.,2024;


Aalietal.,2025) Statisticaltests[Analysis ofVariance(ANOVA), Tukey'stest]toassess effectiveness.


### Physicianand



### clinician



### assessments



### Correlationwithinput


length(Kimetal.,2024)


### Relationshipbetween


inputsizeandquality.


### Efficiencyofnote


generation(Barak-Corren etal.,2024;Luetal.,2025)


### Timerequiredand



### perceivedeffort



### Satisfactionwithartificial


intelligencesummaries( Barak-Correnetal.,2024; Tailoretal.,2025) Ratedonscalesof0–10or Likert-typesurvey. Levelofacceptance( Cloughetal.,2024) Physicians'acceptance (‘Yes’/‘No’).


### Comparisonwithexpert


summaries(vanVeenetal., 2024;Shemtobetal., 2025)


### Physicianpreference


ratingsandqualityscores.


### Potentialformedicalharm


(vanVeenetal.,2024; Williamsetal.,2025)


### Reviewofrisksposedby



### incorrectartificial


intelligence-generated content;harmfulness scoring.


### Burnoutandfulfillment


outcomes(Misuracetal., 2025)


### StanfordProfessional


FulfillmentIndexscores.


### Humanversuslarge



### languagemodel



### performance



### comparison


Timemetrics(vanBuchem etal.,2024;Luetal.,2025; Limetal.,2025)


### Manualvsautomated


summarization/ documentationtime.


### Physiciandocumentation


quality(PDQI-9)(van Buchemetal.,2024;Patel etal.,2025;Kernberg etal.,2024) Scoresonaccuracy, completeness, organization. Hallucinationoccurrences( Urquhartetal.,2024; Schwiegeretal.,2024; Williamsetal.,2025)


### Frequencyoffabricated


information;clinical significance.


### Comparativereviewer


ratings(Bakeretal.,2024; Schwiegeretal.,2024)


### Blindedexpertscoringof


AIvscliniciannotes.


### Formattingand



### structuralanalysis


Inter-raterreliability( Urquhartetal.,2024;Li etal.,2025)


### Agreementamong



### physiciansreviewingAI


output[e.g.,Intraclass


### CorrelationCoefficient


(ICC)]. Subjectheadingaccuracy( Moenetal.,2020)


### Correctassignmentof


headings. Groupingcoherence(Moen etal.,2020)


### Logicalstructuringof


relatedsentences.


### Effectivenessofparagraph


merging(Moenetal., 2020)


### Impactonclarityand


readability.


### Structureandformat


adherence(Schwieger etal.,2024;Indrakanti etal.,2025) Scoredagainsttemplates; structuredversusfree-text alignment. B.F.Y.Wooetal.

---

<!-- Page 9 -->

International Journal of Nursing Studies 176 (2026) 105322 balance (Misurac et al., 2025). Similarly, large language models produced structured summaries that accelerated clinician preparation for consultations(Indrakantietal.,2025;Shemtobetal.,2025). Many studies, however, were limited by small sample sizes (BarakCorren et al., 2024; Clough et al., 2024; Urquhart et al., 2024) and relianceonsimulatedscenarios(Holstead,2024;Limetal.,2025;Tung et al., 2024), limiting generalizability. Other limitations included variability in large language model performance across specialties (Ding etal.,2025),inefficiencyincapturingtemporallycomplexinformation (Indrakanti et al., 2025), and rigidity or verbosity in large language model-generatednotesrequiringfurtherrefinementforclinicalusability (vanBuchemetal.,2024;Schwiegeretal.,2024;Williamsetal.,2025). 3.4.2. Accuracyandreliability While large language models demonstrated efficiency gains, concernsaboutaccuracyandreliabilitywereprominent.Studiesidentified frequent errors, including factual inaccuracies, omissions, and hallucinations.Forexample,ChatGPTintroducederroneousinformationin36 % of documents (Baker et al., 2024), and large language modelgenerated discharge summaries sourced only 61 % of their content frominpatientrecords,relyingonphysicianmemoryfortheremainder (Ando et al., 2022). Other studies quantified error types using harmfulness scoring (Williams et al., 2025) and identified clinically significant omissions and distortions (Kernberg et al., 2024). Hallucinations, where generated text appeared plausible but was incorrect, were reported across multiple domains, including fabricated diagnoses, treatment details, and laboratory results (Kim et al., 2024; Urquhart et al., 2024;Schwiegeretal.,2024). Performance varied by clinical complexity. High accuracy was reportedinconstrainedtasks,suchasspellingcorrection fornon-English clinical text (Dashti and Dashti, 2024), classification of nursing notes (Moen et al., 2020), and standardized discharge summaries using structured templates (Heilmeyer et al., 2024; Indrakanti et al., 2025). However, accuracy declined in complex medical cases. For example, neurosurgical reports showed reduced factual accuracy compared to human-written text (Dubinski et al., 2024), hematology records generatedbyGPT-4oomittedkeydetails(Luetal.,2025),andpatient-friendly discharge summaries in Korean included fabricated content requiring correction(Kimetal.,2024). Several studies also highlighted variability in performance across clinical contexts. GPT-4o performed reliably for neurovascular consultations but struggled with temporally complex patient trajectories (Indrakantietal.,2025).Psychiatricdischargesummariesgeneratedby ChatGPT achieved coherence and readability but lacked diagnostic nuance (Janota and Janota, 2025). Similarly, large language modelgenerated palliative care summaries captured basic events but missed subtleclinicalreasoning(GünandAktas¸,2025). 3.4.3. Clinicianworkloadandexperiencewithlargelanguagemodelgenerateddocumentation Large language model-generated documentation was perceived as improvingclarity,organization,andcompleteness,whichmayalleviate cognitive burden and burnout. For example, ambient artificial intelligence note systems decreased documentation burden and were associated with lower burnout and higher fulfillment scores on the Stanford ProfessionalFulfillmentIndex(Misuracetal.,2025).Inaddition,large language model-generated summaries were rated as acceptable by all general practitioners in one study (Clough et al., 2024), and were frequentlydescribedaseasiertoreadandeditcomparedwithmanually writtennotes(vanBuchemetal.,2024;Limetal.,2025). Clinicians also recognized potential benefits in supporting interdisciplinaryworkflows.Nursesreportedthatlargelanguagemodel-assisted nursing careplansand progressnotesreduced timespentonrepetitive tasks and improved alignment with standardized terminologies (Johnsonetal.,2025;Juetal.,2025;Moenetal.,2020).Inpsychiatry, psychotherapists noted that large language model-generated discharge summaries reduced workload but lacked the nuance and empathy expectedinmentalhealthrecords(JanotaandJanota,2025). Despite these positive perceptions, barriers to adoption were consistently identified. Concerns regarding variability in accuracy across specialties and prompting strategies (Ding et al., 2025; Sezgin etal.,2024),limitedabilitytoconveyclinicalreasoning(Barak-Corren et al., 2024; Gün and Aktas¸, 2025), medico-legal liability (Schwieger et al., 2024), and resistance to reliance on automated tools (Urquhart etal.,2024).Variabilityintoneandempathywasespeciallyconcerning in patient-facing documentation (Kharko et al., 2024; Tailor et al., 2025), with some clinicians cautioning that such limitations may underminepatienttrust. 3.4.4. Patient-centeredbenefits Several studies highlighted the potential of large language modelgenerated documentation to enhance patient comprehension and engagement. Large language model-generated discharge letters and summaries consistently demonstrated higher readability scores than clinician-authorednotes,withreductionsinFlesch–KincaidGradeLevel and improved plain-language clarity (Kim et al., 2024; Zaretsky et al., 2024; Tailor et al., 2025). Patients rated these documents as easier to understand, and Patient Education Materials Assessment Tool Understandability Scores indicated higher levels of understandability (Holstead,2024;Zaretskyetal.,2024;Tailoretal.,2025).Inaddition, largelanguagemodel-supportedsystemsfacilitatedpatienteducationby generatingtailoredexplanationsofdiagnoses,treatments,andfollow-up instructions(Mohanetal.,2024;GünandAktas¸,2025). Beyond readability, studies also demonstrated that large language modelscouldsupportpatientengagementthroughempathetictoneand accessibility. Kharko et al. (2024) showed that patient-facing notes generatedbythelargelanguagemodelconveyedgreaterempathy,while Misurac et al. (2025) reported that ambient artificial intelligence tools freedupclinicianstimefordirectpatientinteraction. Despite these benefits, concerns about completeness and safety persisted. Some studies found that large language model-generated summaries omitted key medical details, posing potential risks for patient safety (Urquhart et al., 2024; van Veen et al., 2024). Studies also cautionedthatthetrade-offbetweenreadabilityandcomprehensiveness couldcompromisesafetyifoversimplificationledtoomissionofcritical information (Schwieger et al., 2024; Williams et al., 2025). Clinician oversight was consistently emphasized as essential to safeguard accuracy while retaining the accessibility advantages of large language model-generateddocumentation. 3.5. Ethicalandpracticalchallenges Ethical concerns related to privacy, data security, and bias were widely reported. Several studies highlighted risks associated with nonHealth Insurance Portability and Accountability Act compliant or cloud-based large language model tools, which could compromise patientconfidentialityanddataprotection(Cloughetal.,2024;Holstead, 2024;Sezginetal.,2024).Otherstudiesemphasizedtheneedforrobust data anonymization and encryption to protect patient confidentiality (Ando et al., 2022; Hartman et al., 2023). Urquhart et al. (2024) specifically noted the risk that ChatGPT-4 could retain patient data for futuremodeltraining,potentiallyviolatingprivacyregulations. Bias in large language model-generated documentation was also a recurringissue.Outputsoftenreflecteddisparitiesembeddedintraining datasets,riskinginequitiesinclinicalcommunicationandcaredelivery (Kharko et al., 2024; Tailor et al., 2025). For example, Williams et al. (2025) observed harmfulness scoring in erroneous summaries, which raised concerns that bias and misinformation could amplify clinical risks. Liability issues were also highlighted, as clinicians remain responsible for errors in large language model-generated documentation, raising questions about medical-legal accountability (Barak-Corren B.F.Y.Wooetal.

---

<!-- Page 10 -->

International Journal of Nursing Studies 176 (2026) 105322 et al., 2024). Studies in psychiatry and emergency care noted that the lack of explainability in large language model-generated notes complicated responsibility for errors (Barak-Corren et al., 2024; Schwieger etal.,2024). Tomitigateethicalrisks,somestudiesimplementedsafeguardssuch as the use of the Health Insurance Portability and Accountability Actcompliant platforms for large language model-generated patient summaries (Zaretsky et al., 2024) and secure institutional networks rather than cloud-based large language model services (Sezgin et al., 2024; Indrakanti et al., 2025). Compliance with General Data Protection RegulationwasemphasizedinEuropeanstudies,wherenon-proprietary modelswerepreferredtoenhancedatasecurity(Heilmeyeretal.,2024). Otherstrategiesincludedmanualverificationbymultipleclinicians,use ofharmfulnessscoringtools,andstructuredtemplatestoconstrainfree textgeneration(Kernbergetal.,2024;Williamsetal.,2025). 4. Discussion This scoping review highlights the growing interest in the applicationoflargelanguagemodelsinclinicaldocumentation,particularlyfor generating and summarizing doctors and nurses notes. The findings indicatethatlargelanguagemodelsofferpotentialbenefitsinimproving documentation efficiency, reducing clinician workload, and enhancing patientcomprehension.Studiesinthisreviewreportedsignificanttime savings and improved standardization in medical records, with large language model-generated summaries often achieving high readability scores (Barak-Corren et al., 2024; Zaretsky et al., 2024). However, accuracyremainsamajorconcern,withfrequentreportsoffactualerrors, omissions,andhallucinations,particularlyincomplexclinicalscenarios. While large language models demonstrated strong performance in structured tasks such as hospital course summaries and spelling correction, their reliability in real-world applications has room for improvementduetoinconsistenciesingeneratedoutputsandtheneed for human oversight. Ethical concerns, including privacy risks, data security,andembeddedbiases,werewidelydiscussed,emphasizingthe importanceofregulatorycomplianceandclinicianvalidation. 4.1. Usingopen-sourceandproprietarylargelanguagemodelsinclinical


### documentation


Theadoptionofopen-sourcelargelanguagemodelspresentsdistinct advantages, including increased transparency, adaptability, and community-driven improvements. Open-source models allow healthcareinstitutionstotailorthetechnologytospecificclinicalcontextsand documentationstandardswithoutrelianceonproprietarysolutions.This adaptability enhances potential integration with existing electronic health record systems, enabling institutions to comply with privacy regulations more effectively, particularly in regions governed by stringent policies such as the European Unions General Data Protection Regulation which prohibits the transferof protectedhealth dataoutof theEuropeanUnionterritory(Heilmeyeretal.,2024). However,severaldrawbacksmustbeconsidered.Open-sourcelarge languagemodelsoftenrequiresignificanttechnicalexpertisetodevelop, implement, maintain, and optimize, which may be resource-intensive, especially in smaller healthcare settings without robust IT support (Sezginetal.,2024).Additionally,open-sourcemodelsmightlagbehind proprietarymodelsintermsoftrainingdatasize,computationalpower, and sophistication, potentially compromising performance, accuracy, and reliability—critical factors in clinical documentation (Bedi et al., 2025). Regulatory compliance and accountability may also pose challenges, as responsibility for data breaches or errors in documentation couldbecomecomplexwithoutcentralizedvendorsupport. Conversely, proprietary large language models provide robust, commercially-supported solutions with comprehensive technical support,whichcansignificantlyreducetheburdenofimplementationand maintenance(Naiketal.,2024).Proprietarymodelsareoftentrainedon extensive, well-curated datasets with higher computational resources, potentially ensuring higher accuracy, reliability, and overall performance, particularly beneficial in complex clinical documentation scenarios.Additionally,proprietaryvendorsoftenofferintegratedsolutions specifically designed for healthcare settings, facilitating smoother interoperability with existing electronic health record systems (Kirk etal.,2024). Nevertheless, proprietary models pose significant limitations, includinglesstransparencyabouttheirtrainingprocessesanddatasets, raisingconcernsaboutpotentialbiases,fairness,andaccountability.The lackoftransparencycanmakeitchallengingforhealthcareprovidersto understand,audit,andmitigatebiasesorinaccuracies(Dennst¨adtetal., 2025). Furthermore, reliance on proprietary solutions may increase dependency on specific vendors, leading to higher costs and reduced flexibility in system customization and scalability. Regulatory compliancemightalsobecomecomplexifvendorsfailtomaintainadherenceto evolving data security and privacy standards, potentially exposing institutions to risks associated with breaches or misuse of patient information(Kirketal.,2024). 4.2. Implementationoflargelanguagemodeltechnologyinclinical


### settings


Effectiveintegrationoflargelanguagemodeltechnologyintoclinical documentation practices demands a modular and flexible approach. Modularity refers to breaking down complex technology implementations into smaller, manageable units or modules, allowing healthcare organizationstointroduceandtesteachunitincrementally(Kushniruk et al., 2013). This approach enables targeted application of large language model solutions to specific documentation tasks, such as dischargesummaries,patienthandoffs,orshiftdocumentation,without overwhelming staffordisruptingexistingclinicalroutines. Implementing large language models in a modular fashion facilitates gradual clinician acceptance, as healthcare teams can gradually adapt to technology-enhancedprocesses,refiningandtroubleshootingthemona smaller scale before broader adoption (Kushniruk et al., 2013; Tung etal.,2024). By employing a modular approach, healthcare providers can individually evaluate and continuously improve each documentation task (Reddy et al., 2021), such as initially applying large language model technology solely for discharge summaries. Staff can assess and refine performance in this focused area, identifying and resolving challenges early, which enhances robustness and reliability (van Buchem et al., 2024). Furthermore, modularity significantly simplifies integrating largelanguagemodeltechnologywithincurrentelectronichealthrecord systems,asitdoesnotnecessitatemajorsystemoverhaulsorextensive retraining. This incremental method minimizes the disruption to clinicians'established workflowsand supportssmoother,moremanageable transitions(Sezginetal.,2024). Importantly, the integration of large language models may also influenceclinicians'documentationbehavior,includingtheirrelianceon, interaction with, and trust in generated content. Early studies suggest that while large language models can reduce documentation time and cognitive load, they may also shift clinicians roles from active documentation creators to reviewers and editors, potentially altering their sense of ownership and vigilance over the clinical narrative (Urquhart et al., 2024; van Veen et al., 2024). Clinician acceptance of large language models hinges not only on perceived usefulness and ease of use but also on confidence in the systems accuracy and alignment with clinical reasoning. Therefore, implementation strategies must address not only technological integration but also the behavioral, cognitive, and cultural dimensions of clinical practice (Busch et al., 2025; ChoudhuryandChaudhry,2024). As large language models become more integrated into clinical workflows, there is growing concern about their impact on clinical cognitionandreasoning.Clinicaldocumentationisnotapassivetask;it B.F.Y.Wooetal.

---

<!-- Page 11 -->

International Journal of Nursing Studies 176 (2026) 105322 isagenerativeactthatreinforcescriticalthinking,reflection,andclinical decision-making. For novice practitioners especially, the act of writing notes helps consolidate assessment data, apply clinical frameworks,anddevelopdiagnosticacumen(Richardsonetal.,2022).Delegatingthiscognitivelabortolargelanguagemodelsriskserodingthese educational opportunities and may inadvertently deskill future clinicians.Over-relianceonlargelanguagemodelscouldleadto “automation complacency,” where clinicians accept the large language models outputs without sufficient verification, potentially compromising patient safety (Parasuraman and Manzey, 2010). Moreover, the use of generic large language model-generated templates may promote a homogenized, one-size-fits-all approach to documentation, undermining the individualization of patient care (Ando et al., 2022). To counter this, health professional education must actively integrate artificial intelligence literacy while reinforcing documentation as a pedagogical and cognitiveprocess.Cliniciansshouldbeequippednotonlytouseartificial intelligence tools, but also to critique and refine them, preserving the intellectual rigor that defineshigh-quality, person-centered care(Rony etal.,2024;Sunetal.,2023). 4.3. Futuredirectionsforresearchandpractice Future research should prioritize addressing gaps identified by nursesandotherfrontlinecliniciansbyconductingrigorousreal-world studies that evaluate the long-term effectiveness, usability, and ethical implications of open-source versus proprietary large language models, specifically within nursing and diverse healthcare contexts. Studies should investigate how modular versus comprehensive system-wide integration impacts nursing workflows, documentation efficiency, cliniciansatisfaction,andultimatelypatientsafetyandoutcomes. In parallel, urgent attention must be paid to how large language modelsmayinfluenceclinicalcognitionandprofessionaldevelopment. Clinicaldocumentationismorethananadministrativetask.Itisanintellectual process that underpins clinical reasoning, reflection, and decision-making.Theactofwriting,particularlyfornoviceclinicians,is integral to developing the cognitive skills necessary for high-quality care. As large language models take on increasing responsibility for draftingandsummarizingclinicalnotes,thereisariskthatover-reliance may deskill clinicians, diminish engagement with patient narratives, and erode critical thinking over time. Future research should explore how large language model-generated documentation affects clinicians' cognitivework,includingtheirabilitytosynthesizeinformation,justify decisions,andconstructpersonalizedcareplans. To mitigate these risks, educational institutions and healthcare organizationsmustevolvecurriculaandtrainingprogramstoincorporate artificialintelligenceliteracywhileactivelypreservingopportunitiesfor learnerstoengageinthoughtful,manualdocumentation.Thisincludes emphasizing simulation-based training, critical appraisal of artificial intelligenceoutputs,andpedagogicalstrategiesthathighlightwritingas amodeofclinicalreasoning.Moreover,longitudinalstudiesareneeded to examine how large language model adoption affects not only workflow outcomes, but also clinician cognition, confidence, and learning trajectoriesacrosscareerstages. Equally critical is the co-design of large language model solutions with active involvement from nurses, educators, and other healthcare stakeholdersthroughoutthemodeldevelopmentprocess.Engagingendusersinthedesign,testing,andrefinementoflargelanguagemodeltools ensuresthatthetechnologyreflectsreal-worlddocumentationpractices, alignswithinterdisciplinaryworkflows,andpreservesthecomplexityof clinical narratives. Such participatory approaches enhance contextual relevance,safety,andtrust—keydriversofsuccessfuladoption. Finally,developingnursing-sensitivebenchmarksforevaluatingthe accuracy, readability, completeness, and ethical implications of large language model-generated nursing documentation remains essential. Collaborative efforts among nurses, nurse educators, informaticians, technology developers, and regulatory bodies will be critical in establishing practical frameworks and guidelines. These should ensure that large language model technologies meaningfully improve documentation, support decision-making at the bedside, and maintain the higheststandardsofpatient-centered,ethicallysoundcare. 4.4. Limitationsofreview While thisreview providesa comprehensivesynthesisof studieson the use of large language models in clinical documentation, several limitationsmustbeacknowledged.Thepredominanceofcross-sectional and observational designs further limits insights into the long-term impactoflargelanguagemodelsonclinicalworkflows,clinicianworkload,andpatientsafety. The variability in evaluation metrics across studies, including different scoring systems for accuracy, readability, and efficiency, complicates direct comparisons and limits the ability to establish standardizedbenchmarksforlargelanguagemodelperformanceinclinical documentation.Additionally,moststudieswereconductedincontrolled or simulated environments, raising concerns about real-world applicability, particularly regarding integration into electronic health record systemsandclinicianworkflows. Potential publication and selection biases must also be acknowledged, as studies with positive findings may be more likely to be published, while non-English studies were excluded, limiting insights into largelanguagemodelperformanceacrossdiversehealthcarecontexts. Finally,therapidadvancementoflargelanguagemodeltechnology meansthatfindingsmayquicklybecomeoutdatedasnewermodelswith improved accuracy, bias reduction, and contextual understanding emerge. Future research should prioritize longitudinal studies, standardizedevaluationmethods,andreal-worldimplementationtoensure ongoingrelevanceandapplicability. 5. Conclusion Large language models represent a promising advancement in clinical documentation, with the potential to improve efficiency, standardization, and comprehension across healthcare settings. However, this review highlights that realizing these benefits requires careful attention to accuracy, ethical safeguards, and clinician trust. Importantly, the integration of large language models must not compromise thecognitiveprocessesandcriticalthinkingthatunderliehigh-quality, patient-centered care. Future efforts should prioritize co-design with clinicians, rigorous real-world evaluation, and educational strategies that preserve clinical reasoning while promoting artificial intelligence literacy.Bybalancinginnovationwithethicalandprofessionalintegrity, largelanguagemodelscanbeharnessedtosupportratherthanreplace thehumanexpertiseattheheartofhealthcare.


### CRediT authorship contribution statement


Brigitte Fong Yeong Woo:Writing –originaldraft, Projectadministration, Methodology, Funding acquisition, Formal analysis, Conceptualization. Kenrick Cato: Writing – review & editing, Supervision. Hannah Cho: Writing – review & editing, Formal analysis. Sang Bin You:Writing –review &editing,Formalanalysis.JiyounSong:Writing –review &editing,Supervision,Formalanalysis.


### Funding


This work was supported by the Commonwealth Fund through the 2024–2025 Harkness Fellowship in Health Care Policy and Practice, awardedtothefirstauthor.Nospecificgrantnumberisassociatedwith thissupport. B.F.Y.Wooetal.

---

<!-- Page 12 -->

International Journal of Nursing Studies 176 (2026) 105322


### Declaration of competing interest


The authors declare that they have no known competing financial interestsorpersonalrelationshipsthatcouldhaveappearedtoinfluence theworkreportedinthispaper.


### Acknowledgments


We gratefully acknowledge Dr. Neetu Rajpal, Bioinformatics Librarian at the University of Pennsylvania, for her expert guidance in refiningthesearchstrategyforthisreview. Appendix A. Supplementary data Supplementarydatatothisarticlecanbefoundonlineathttps://doi. org/10.1016/j.ijnurstu.2025.105322.


### References


Aali, A., Van Veen, D., Arefeen, Y.I., Hom, J., Bluethgen, C., Reis, E.P., Gatidis, S., Clifford, N., Daws, J., Tehrani, A.S., Kim, J., Chaudhari, A.S., 2025. A dataset and benchmark for hospital course summarization with adapted largelanguage models. J. Am. Med. Inform. Assoc. 32 (3), 470–479. https://doi.org/10.1093/jamia/ ocae312. Alsentzer,E.,Murphy,J.R.,Boag,W.,Weng,W.H.,Jin,D.,Naumann,T.,McDermott,M., 2019. Publicly available clinical BERT embeddings. In: Proceedings of the 2nd Clinical Natural Language Processing Workshop. Association for Computational Linguistics, pp. 72–78. https://doi.org/10.18653/v1/W19-1909. Ando, K., Okumura, T., Komachi, M., Horiguchi, H., Matsumoto, Y., 2022. Is artificial intelligence capable of generating hospital discharge summaries from inpatient records? PLOS Digit Health 1 (12), e0000158. https://doi.org/10.1371/journal. pdig.0000158. Anthropic, 2023. Introducing Claude. https://www.anthropic.com/news/introduci ng-claude. Arksey, H., O’Malley, L., 2005. Scoping studies: towards a methodological framework. Int. J. Soc. Res. Methodol. 8 (1), 19–32. Baker, H.P., Dwyer, E., Kalidoss, S., Hynes, K., Wolf, J., Strelzow, J.A., 2024. Chatgpt’s ability to assist with clinical documentation: a randomized controlled trial. J. Am. Acad. Orthop. Surg. 32 (3), 123–129. https://doi.org/10.5435/jaaos-d-23-00474. Barak-Corren, Y., Wolf, R., Rozenblum, R., Creedon, J.K., Lipsett, S.C., Lyons, T.W., Michelson,K.A.,Miller,K.A.,Shapiro,D.J.,Reis,B.Y.,Fine,A.M.,2024.Harnessing the power of generative AI for clinical summaries: perspectives from emergency physicians. Ann. Emerg. Med. 84 (2), 128–138. https://doi.org/10.1016/j. annemergmed.2024.01.039. Bedi,S.,Liu,Y.,Orr-Ewing,L.,Dash,D.,Koyejo,S.,Callahan,A.,Fries,J.A.,Wornow,M., Swaminathan,A.,Lehmann,L.S.,Hong,H.J.,Kashyap,M.,Chaurasia,A.R.,Shah,N. R., Singh, K., Tazbaz, T., Milstein, A., Pfeffer, M.A., Shah, N.H., 2025. Testing and evaluationofhealthcareapplicationsoflargelanguagemodels:asystematicreview. Jama 333 (4), 319–328. https://doi.org/10.1001/jama.2024.21700. Bhayana, R., Alwahbi, O., Ladak, A.M., Deng, Y., Basso Dias, A., Elbanna, K., Abreu Gomez, J., Jajodia, A., Jhaveri, K., Johnson, S., Kajal, D., Wang, D., Soong, C., Kielar, A., Krishna, S., 2025. Leveraging large language models to generate clinical histories for oncologic imaging requisitions. Radiology 314 (2), e242134. https:// doi.org/10.1148/radiol.242134. BigScience Workshop (n.d.). BigScience: Open Scientific Collaboration on Large Language Models. https://bigscience.huggingface.co/. Bown,M.J.,Sutton,A.J.,2010.Qualitycontrolinsystematicreviewsandmeta-analyses. Eur. J. Vasc. Endovasc. Surg. 40 (5), 669–677. https://doi.org/10.1016/j. ejvs.2010.07.011. Braun,V.,Clarke,V.,2006.Usingthematicanalysisinpsychology.Qual.Res.Psychol.3 (2), 77–101. https://doi.org/10.1191/1478088706qp063oa. Brown,T.,Mann,B.,Ryder,N.,Subbiah,M.,Kaplan,J.,Dhariwal,P.,Amodei,D.,2020. Language models are few-shot learners. Adv. Neural Inf. Proces. Syst. 33, 1877–1901. https://arxiv.org/abs/2005.14165. Busch, F., Hoffmann, L., Rueger, C., van Dijk, E.H.C., Kader, R., Ortiz-Prado, E., Makowski, M.R., Saba, L., Hadamitzky, M., Kather, J.N., Truhn, D., Cuocolo, R., Adams, L.C., Bressem, K.K., 2025. Current applications and challenges in large language models for patient care: a systematic review. Commun. Med. 5 (1), 26. https://doi.org/10.1038/s43856-024-00717-2. Choudhury,A.,Chaudhry,Z.,2024.Largelanguagemodelsandusertrust:consequence of self-referential learning loop and the deskilling of health care professionals. J. Med. Internet Res. 26, e56764. https://doi.org/10.2196/56764. Chung, H.W., Hou, L., Longpre, S., Zoph, B., Tay, Y., Fedus, W., Le, Q.V., 2022. Scaling instruction-finetuned language models. arXiv Preprint. https://doi.org/10.48550/ arXiv.2210.11416. Clough,R.A.J.,Sparkes,W.A.,Clough,O.T.,Sykes,J.T.,Steventon,A.T.,King,K.,2024. Transforming healthcare documentation: harnessing the potential of AI to generate discharge summaries. BJGP Open 8 (1). https://doi.org/10.3399/bjgpo.2023.0116. Corrigan-Curay, J., Sacks, L., Woodcock, J., 2018. Real-world evidence and real-world data for evaluating drug safety and effectiveness. JAMA 320 (9), 867–868. https:// doi.org/10.1001/jama.2018.10136. Dashti, S.M.S., Dashti, S.F., 2024. Improving the quality of Persian clinical text with a novel spelling correction system [article]. BMC Med. Inform. Decis. Mak. 24 (1), 220. https://doi.org/10.1186/s12911-024-02613-0. Dennst¨adt,F.,Hastings,J.,Putora,P.M.,Schmerder,M.,Cihoric,N.,2025.Implementing large language models in healthcare while balancing control, collaboration, costs and security. npj Digit. Med. 8 (1), 143. Devlin, J., Chang, M.W., Lee, K., Toutanova, K., 2019. BERT: pre-training of deep bidirectional transformers for language understanding. Proc. NAACL-HLT 2019, 4171–4186. https://doi.org/10.18653/v1/N19-1423. Ding,H.,Xia,W.,Zhou,Y.,Wei,L.,Feng,Y.,Wang,Z.,Song,X.,Li,R.,Mao,Q.,Chen,B., Wang,H.,Huang,X.,Zhu,B.,Jiang,D.,Sun,J.,Dong,G.,Jiang,F.,2025.Evaluation andpracticalapplicationofprompt-drivenChatGPTsforEMRgeneration.npjDigit. Med. 8 (1), 77. https://doi.org/10.1038/s41746-025-01472-x. Dubinski, D., Won, S.Y., Trnovec, S., Behmanesh, B., Baumgarten, P., Dinc, N., Konczalla,J.,Chan,A.,Bernstock,J.D.,Freiman,T.M.,Gessler,F.,2024.Leveraging artificialintelligenceinneurosurgery-unveilingChatGPTforneurosurgicaldischarge summaries and operative reports. Acta Neurochir. 166 (1), 38. https://doi.org/ 10.1007/s00701-024-05908-3. Falis,M.,Gema,A.P.,Dong,H.,Daines,L.,Basetti,S.,Holder,M.,Penfold,R.S.,Birch,A., Alex, B., 2024. Can GPT-3.5 generate and code discharge summaries? J. Am. Med. Inform. Assoc. 31 (10), 2284–2293. https://doi.org/10.1093/jamia/ocae132. Ganzinger, M., Kunz, N., Fuchs, P., Lyu, C.K., Loos, M., Dugas, M., Pausch, T.M., 2025. Automated generation of discharge summaries: leveraging large language models with clinical data. Sci. Rep. 15 (1), 16466. https://doi.org/10.1038/s41598-025- 01618-7. Gesner,E.,Dykes,P.C.,Zhang,L.,Gazarian,P.,2022.Documentationburdeninnursing and its role in clinician burnout syndrome. Appl. Clin. Inform. 13 (5), 983–990. https://doi.org/10.1055/s-0042-1757157. Google DeepMind, 2023.Gemini 1.0: introducingGemini, our largestAI model, Google DeepMind. https://deepmind.google/technologies/gemini. Gün, M., Aktas¸, Y., 2025. Ai-supported documentation and clinical monitoring in palliative care: a real-world observational study. Am. J. Hosp. Palliat. Care, 10499091251352100. https://doi.org/10.1177/10499091251352100. Han,X., Chen,H., Xu,S., Gao,J.,Wang, Z., Zhao,W., Zhang,X.,2023.Med-Alpaca:an open-source instruction-tuned model for medical dialogue. arXiv Preprint. https:// doi.org/10.48550/arXiv.2304.08247. Hartman, V.C., Bapat, S.S., Weiner, M.G., Navi, B.B., Sholle, E.T., Campion Jr., T.R., 2023. A method to automate the discharge summary hospital course for neurology patients.J.Am.Med.Inform.Assoc.30(12),1995–2003.https://doi.org/10.1093/ jamia/ocad177. Hartman, V., Zhang, X., Poddar, R., McCarty, M., Fortenko, A., Sholle, E., Sharma, R., Campion Jr., T., Steel, P.A.D., 2024. Developing and evaluating large language model-generated emergency medicine handoff notes. JAMA Netw. Open 7 (12), e2448723. https://doi.org/10.1001/jamanetworkopen.2024.48723. Heilmeyer,F.,B¨ohringer,D.,Reinhard,T.,Arens,S.,Lyssenko,L.,Haverkamp,C.,2024. ViabilityofopenlargelanguagemodelsforclinicaldocumentationinGermanhealth care:real-worldmodelevaluationstudy.JMIRMed.Inform.12,e59617.https://doi. org/10.2196/59617. Hobensack, M., von Gerich, H., Vyas, P., Withall, J., Peltonen, L.M., Block, L.J., Davies, S., Chan, R., Van Bulck, L., Cho, H., Paquin, R., Mitchell, J., Topaz, M., Song, J., 2024. A rapid review on current and potential uses of large language models in nursing. Int. J. Nurs. Stud. 154, 104753. https://doi.org/10.1016/j. ijnurstu.2024.104753. Holstead, R.G., 2024. Utility of large language models to produce a patient-friendly summary from oncology consultations [article]. JCO Oncol. Pract. 20 (9), 1157–1159. https://doi.org/10.1200/OP.24.00057. Indrakanti, A.K., Heierle, J.E., Münger, H., Koch, A.T., Kaiser, P., Bach, M., Fiehler, J., Tsogkas,I.,Guzman,R.,Mutke,M.A.,Psychogios,M.,2025.Informationextraction and summarization for neurovascular consultations with GPT-4o: a clinical case study. Clin. Neuroradiol. https://doi.org/10.1007/s00062-025-01538-z. Janota, B., Janota, K., 2025. Application of artificial intelligence (AI) in the creation of discharge summariesinpsychiatricclinics. Int.J.Psychiatry Med. 60(3), 330–337. https://doi.org/10.1177/00912174241284730. Johnson, L.G., Madandola,O.O., Dos Santos, F.C.,Priola, K.J.B., Yao, Y., Macieira, T.G. R., Keenan, G.M., 2025. Creating perinatal nursing care plans using ChatGPT: a pathway to improve nursing care plans and reduce documentation burden. J. Perinat. Neonatal Nurs. 39 (1), 10–19. https://doi.org/10.1097/ jpn.0000000000000831. Ju, H., Park, M., Jeong, H., Lee, Y., Kim, H., Seong, M., Lee, D., 2025. Generative AIbased nursing diagnosis and documentation recommendation using virtual patient electronicnursingrecorddata.HealthcareInf.Res.31(2),156–165.https://doi.org/ 10.4258/hir.2025.31.2.156. Kernberg,A.,Gold,J.A.,Mohan,V.,2024.UsingChatGPT-4tocreatestructuredmedical notes from audio recordings of physician-patient encounters: comparative study. J. Med. Internet Res. 26, e54419. https://doi.org/10.2196/54419. Kharko, A., McMillan, B., Hagstr¨om, J., Muli, I., Davidge, G., H¨agglund, M., Blease, C., 2024. Generative artificial intelligence writing open notes: a mixed methods assessment of the functionality of GPT 3.5 and GPT 4.0. Digit Health 10, 20552076241291384. https://doi.org/10.1177/20552076241291384. Kim, H., Jin,H.M., Jung, Y.B.,You, S.C., 2024.Patient-friendly discharge summaries in KoreabasedonChatGPT:softwaredevelopmentandvalidation.J.KoreanMed.Sci. 39 (16), e148. https://doi.org/10.3346/jkms.2024.39.e148. B.F.Y.Wooetal.

---

<!-- Page 13 -->

International Journal of Nursing Studies 176 (2026) 105322 Kirk, H.R., Vidgen, B., R¨ottger, P., Hale, S.A., 2024. The benefits, risks and bounds of personalizing the alignment of large language models to individuals. Nature Mach. Intel. 6 (4), 383–392. Kushniruk,A.,Nohr,C.,Jensen,S.,Borycki,E.M.,2013.Fromusabilitytestingtoclinical simulations: bringing context into the design and evaluation of usable and safe health information technologies. Contribution of the IMIA human factors engineering for healthcare informatics working group. Yearb. Med. Inform. 8, 78–85. Lee, J., Yoon, W., Kim, S., Kim, D., Kim, S., So, C.H., Kang, J., 2020. BioBERT: a pretrained biomedical language representation model for biomedical text mining. Bioinformatics 36 (4), 1234–1240.https://doi.org/10.1093/bioinformatics/btz682. Levac, D., Colquhoun, H., O'Brien, K.K., 2010. Scoping studies: advancing the


### methodology. Implement. Sci. 5. https://doi.org/10.1186/1748-5908-5-69 (Article


69). Lewis,M.,Liu,Y.,Goyal,N.,Ghazvininejad,M.,Mohamed,A.,Levy,O.,Zettlemoyer,L., 2019. BART: denoising sequence-to-sequence pre-training for natural language generation. Proc. ACL 2019, 7871–7880. https://doi.org/10.18653/v1/D19-1420. Li, Y., Li, F., Hong, N., Li, M., Roberts, K., Cui, L., Tao, C., Xu, H., 2025. Acomparative study of recent large language models on generating hospital discharge summaries forlungcancerpatients.J.Biomed.Inform.168,104867.https://doi.org/10.1016/j. jbi.2025.104867. Lim,B.,Seth,I.,Maxwell,M.,Cuomo,R.,Ross,R.J.,Rozen,W.M.,2025.Evaluatingthe efficacy of large language models in generating medical documentation: a comparative study of ChatGPT-4, ChatGPT-4o, and Claude. Aesthet. Plast. Surg. https://doi.org/10.1007/s00266-025-04842-8. Liu, Y., Ott, M., Goyal, N., Du, J., Joshi, M., Chen, D., Stoyanov, V., 2019. RoBERTa: a robustly optimized BERT pretraining approach. arXiv Preprint. https://doi.org/ 10.48550/arXiv.1907.11692. Lu, X., Gao, X., Wang, X., Gong, Z., Cheng, J., Hu, W., Wu, S., Wang, R., Li, X., 2025. ComparisonofmedicalhistorydocumentationefficiencyandqualitybasedonGPT- 4o: a study on the comparison between residents and artificial intelligence. Front. Med. (Lausanne) 12, 1545730. https://doi.org/10.3389/fmed.2025.1545730. Makady,A.,deBoer,A.,Hillege,H.,Klungel,O.,Goettsch,W.,2017.Whatisreal-world data? A review of definitions based on literature and stakeholder interviews. Value Health 20 (7), 858–865. https://doi.org/10.1016/j.jval.2017.03.008. Mesk´o, B., Topol, E.J., 2023. The imperative for regulatory oversight of large language models(orgenerativeAI)inhealthcare.npjDigit.Med.6(1),120.https://doi.org/ 10.1038/s41746-023-00873-0. MetaAI,2023a.LLaMA:openandefficientfoundationlanguagemodels.arXivPreprint. https://doi.org/10.48550/arXiv.2302.13971. Meta AI,2023b. LLaMA-2:openfoundation andfine-tuned chat models.arXivPreprint. https://doi.org/10.48550/arXiv.2307.09288. Meta AI, 2024. LLaMA-3: advancing open foundation models. In: Meta AI Technical Report. Mistral AI, 2023. Mixtral 8x7B: a mixture of experts language model, Mistral AI. https://mistral.ai. Misurac, J., Knake, L.A., Blum, J.M., 2025. The effect of ambient artificial intelligence notes on provider burnout. Appl. Clin. Inform. 16 (2), 252–258. https://doi.org/ 10.1055/a-2461-4576. Moen, H., Hakala, K., Peltonen, L.M., Matinolli, H.M., Suhonen, H., Terho, K., Danielsson-Ojala, R., Valta, M., Ginter, F., Salakoski, T., Salanter¨a, S., 2020. Assisting nurses in care documentation: from automated sentence classification to coherent document structures with subject headings. J. Biomed. Semantics 11 (1), 10. https://doi.org/10.1186/s13326-020-00229-7. Mohan,S.,Souza,S.,Fakurnejad,S.,Knott,P.D.,2024.Utilityofanartificialintelligence language model for post-operative patient instructions following facial trauma. Craniomaxillofac. Trauma Reconstr. 17 (4), 291–294. https://doi.org/10.1177/ 19433875231222803. Moy,A.J.,Schwartz,J.M.,Chen,R.,Sadri,S.,Lucas,E.,Cato,K.D.,Rossetti,S.C.,2021. Measurement of clinical documentation burden among physicians and nurses using electronic health records: a scoping review. J. Am. Med. Inform. Assoc. 28 (5), 998–1008. https://doi.org/10.1093/jamia/ocaa325. Naik,D.,Naik,I.,Naik,N.,2024.LargeDataBegetsLargeData:StudyingLargeLanguage Models (LLMs) and Its History, Types, Working, Benefits and Limitations. The International Conference on Computing, Communication, Cybersecurity & AI. Navarro,F.D.,Coiera,E.,Hambly,T.W.,Triplett,Z.,Asif,N.,Susanto,A.,Chowdhury,A., Azcoaga Lorenzo, A., Dras, M., Berkovsky, S., 2025. Expert evaluation of large languagemodelsforclinicaldialoguesummarization.Sci.Rep.15(1),1195.https:// doi.org/10.1038/s41598-024-84850-x. Nerella,S.,Bandyopadhyay,S.,Zhang,J.,Contreras,M.,Siegel,S.,Bumin,A.,Silva,B., Sena, J., Shickel, B., Bihorac, A., Khezeli, K., Rashidi, P., 2024. Transformers and large language models in healthcare: a review. Artif. Intell. Med. 154, 102900. https://doi.org/10.1016/j.artmed.2024.102900. Omar, M., Nadkarni, G.N., Klang, E., Glicksberg, B.S., 2024. Large language models in medicine: a review of current clinical trials across healthcare applications. PLOS Digit Health 3 (11), e0000662. https://doi.org/10.1371/journal.pdig.0000662. OpenAI, 2022. ChatGPT: Optimizing Language Models for Dialogue. OpenAI. https://o penai.com/blog/chatgpt. OpenAI, 2023. GPT-4 technical report. arXiv Preprint. https://doi.org/10.48550/ arXiv.2303.08774. Ouzzani, M.,Hammady,H.,Fedorowicz, Z.,Elmagarmid, A.,2016.Rayyan—aweband mobile app for systematic reviews. Syst. Rev. 5 (1), 210. https://doi.org/10.1186/ s13643-016-0384-4. Parasuraman, R., Manzey, D.H., 2010. Complacency and bias in human use of automation: an attentional integration. Hum. Factors 52 (3), 381–410. https://doi. org/10.1177/0018720810376055. Patel, N.R., Lacher, C.R., Huang, A.Y., Kolomeyer, A., Bavinger, J.C., Carroll, R.M., Kim, B.J., Tsui, J.C., 2025. Evaluating the application of artificial intelligence and ambient listening to generate medical notes in vitreoretinal clinic encounters. Clin. Ophthalmol. 19, 1763–1769. https://doi.org/10.2147/opth.S513633. Raffel, C., Shazeer, N., Roberts, A., Lee, K., Narang, S., Matena, M., Zhou, Y., Li, W., Liu, P.J., 2020. Exploring the limits of transfer learning with a unified text-to-text transformer. J. Mach. Learn. Res. 21 (140), 1–67. http://jmlr.org/papers/v21/20 -074.html. Reddy, S., Rogers, W., Makinen, V.P., Coiera, E., Brown, P., Wenzel, M., Weicken, E., Ansari, S., Mathur, P., Casey, A., Kelly, B., 2021. Evaluation framework to guide implementation of AI systems into healthcare settings. BMJ Health Care Inform 28 (1). https://doi.org/10.1136/bmjhci-2021-100444. Richardson, K.M., Cristiano, J.A., Schafer, K.R., Shen, E., Burns, C.A., 2022. Writing is thinking: implementation and evaluation of an internal medicine residency clinical reasoninganddocumentationcurriculum.Med.Sci.Educ.32(4),773–777.https:// doi.org/10.1007/s40670-022-01570-5. Rony,M.K.K.,Parvin,M.R.,Ferdousi,S.,2024.Advancingnursingpracticewithartificial intelligence: enhancingpreparedness for thefuture. Nurs. Open11 (1). https://doi. org/10.1002/nop2.2070. Sallam, M., 2023. ChatGPT utility in healthcare education, research, and practice: systematic review on the promising perspectives and valid concerns. Healthcare (Basel) 11 (6). https://doi.org/10.3390/healthcare11060887. Schwieger, A., Angst, K., de Bardeci, M., Burrer, A., Cathomas, F., Ferrea, S., Gr¨atz, F., Knorr, M., Kronenberg, G., Spiller, T., Troi, D., Seifritz, E., Weber, S., Olbrich, S., 2024. Large language models can support generation of standardized discharge summaries –aretrospectivestudyutilizingChatGPT-4andelectronichealthrecords. Int. J. Med. Inform. 192. https://doi.org/10.1016/j.ijmedinf.2024.105654. N.PAGN.PAG. Searle,T.,Ibrahim,Z.,Teo,J.,Dobson,R.J.B.,2023.Dischargesummaryhospitalcourse summarisation of in patient electronic health record text with clinical concept guided deep pre-trained transformer models. J. Biomed. Inform. 141, 104358. https://doi.org/10.1016/j.jbi.2023.104358. Sezgin, E., Sirrianni, J.W., Kranz, K., 2024. Evaluation of a digital scribe: conversation summarization for emergency department consultation calls. Appl. Clin. Inform. 15 (3), 600–611. https://doi.org/10.1055/a-2327-4121. Shemtob,L., Nouri,A.,Harvey-Sullivan,A.,Qiu,C.S.,Martin,J., Martin,M.,Noden,S., Rob, T., Neves, A.L., Majeed, A., Clarke, J., Beaney, T., 2025. Comparing artificial intelligence- vs clinician-authored summaries of simulated primary care electronic health records. JAMIA open 8 (4), ooaf082. https://doi.org/10.1093/jamiaopen/ ooaf082. Shickel, B., Tighe, P.J., Bihorac, A., Rashidi, P., 2018. Deep EHR: a survey of recent advances in deep learning techniques for electronic health record (EHR) analysis. IEEE J. Biomed. Health Inform. 22 (5), 1589–1604. https://doi.org/10.1109/ JBHI.2017.2767063. Sun,L.,Yin,C.,Xu,Q.,Zhao,W.,2023.Artificialintelligenceforhealthcareandmedical education: a systematic review. Am. J. Transl. Res. 15 (7), 4820–4828. Tailor, P.D., D’Souza, H.S., Castillejo Becerra, C.M., Dahl, H.M., Patel, N.R., Kaplan, T. M., Kohli, D., Bothun, E.D., Mohney, B.G., Tooley, A.A., Baratz, K.H., Iezzi, R., Barkmeier,A.J.,Bakri,S.J.,Roddy,G.W.,Hodge,D.,Sit,A.J.,Starr,M.R.,Chen,J.J., 2025. Evaluation of AI summaries on interdisciplinary understanding of ophthalmology notes. JAMA Ophthalmol. 143 (5), 410–419. https://doi.org/ 10.1001/jamaophthalmol.2025.0351. Taori,R.,Gulrajani,I.,Zhang,T.,Dubois,Y.,Li,X.,Guestrin,C.,Liang,P.,Hashimoto,T., 2023.Alpaca:astronginstruction-followingmodel,StanfordUniversity.https://gith ub.com/tatsu-lab/stanford_alpaca. The Endnote Team, 2013. (Version Endote 21) [64 bit]. Clarivate. Tricco, A.C., Lillie, E., Zarin, W., O’Brien, K.K., Colquhoun, H., Levac, D., Moher, D., Peters,M.D.J.,Horsley,T.,Weeks,L.,Hempel,S.,Akl,E.A.,Chang,C.,McGowan,J., Stewart, L., Hartling, L., Aldcroft, A., Wilson, M.G., Garritty, C., Straus, S.E., 2018. PRISMA extension for scoping reviews (PRISMA-ScR): checklist and explanation. Ann. Intern. Med. 169 (7), 467–473. https://doi.org/10.7326/m18-0850. Tung,J.Y.M.,Gill,S.R.,Sng,G.G.R.,Lim,D.Y.Z.,Ke,Y.,Tan,T.F.,Jin,L.,Elangovan,K., Ong, J.C.L., Abdullah, H.R., Ting, D.S.W., Chong, T.W., 2024. Comparison of the quality of discharge letters written by large language models and junior clinicians: single-blinded study. J. Med. Internet Res. 26, e57721. https://doi.org/10.2196/ 57721. Urquhart,E.,Ryan,J.,Hartigan,S.,Nita,C.,Hanley,C.,Moran,P.,Bates,J.,Jooste,R., Judge, C., Laffey, J.G., Madden, M.G., McNicholas, B.A., 2024. A pilot feasibility study comparing large language models in extracting key information from ICU patient text records from an Irish population. Intensive Care Med. Exp. 12 (1), 71. https://doi.org/10.1186/s40635-024-00656-1. van Buchem, M.M., Kant, I.M.J., King, L., Kazmaier, J., Steyerberg, E.W., Bauer, M.P., 2024.Impact of a digital scribesystem on clinicaldocumentation time and quality: usability study. Jmir ai 3, e60020. https://doi.org/10.2196/60020. van Veen, D., van Uden, C., Blankemeier, L., Delbrouck, J.B., Aali, A., Bluethgen, C., Pareek, A., Polacin, M., Reis, E.P., Seehofnerov´a, A., Rohatgi, N., Hosamani, P., Collins,W.,Ahuja,N.,Langlotz,C.P.,Hom,J.,Gatidis,S.,Pauly,J.,Chaudhari,A.S., 2024.Adaptedlargelanguagemodelscanoutperformmedicalexpertsinclinicaltext summarization.Nat.Med.30(4),1134–1142.https://doi.org/10.1038/s41591-024- 02855-5. Vicuna Team, 2023. Vicuna: an open-source chatbot trained by fine-tuning LLaMA, Vicuna Project. https://vicuna.lmsys.org. Williams, C.Y.K., Subramanian, C.R., Ali, S.S., Apolinario, M., Askin, E., Barish, P., Cheng, M., Deardorff, W.J., Donthi, N., Ganeshan, S., Huang, O., Kantor, M.A., Lai, A.R., Manchanda, A., Moore, K.A., Muniyappa, A.N., Nair, G., Patel, P.P., Santhosh, L., Rosner, B.I., 2025. Physician- and large language model-generated B.F.Y.Wooetal.

---

<!-- Page 14 -->

International Journal of Nursing Studies 176 (2026) 105322 hospital discharge summaries. JAMA Intern. Med. 185 (7), 818–825. https://doi. org/10.1001/jamainternmed.2025.0821. Yim, D., Khuntia, J., Parameswaran, V., Meyers, A., 2024. Preliminary evidence of the use of generative AI in health care clinical services: systematic narrative review. JMIR Med. Inform. 12, e52073. https://doi.org/10.2196/52073. Zaretsky, J., Kim, J.M., Baskharoun, S., Zhao, Y., Austrian, J., Aphinyanaphongs, Y., Gupta, R., Blecker, S.B., Feldman, J., 2024. Generative artificial intelligence to transform inpatient discharge summaries to patient-friendly language and format. JAMA Netw. Open 7 (3), e240357. https://doi.org/10.1001/ jamanetworkopen.2024.0357. B.F.Y.Wooetal.
