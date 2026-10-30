---
title: "Efficiency and Quality of Generative AI–Assisted Radiograph Reporting"
first_author: "Huang"
year: 2025
doi: "10.1001/jamanetworkopen.2025.13921"
study_type: "Non-Review / Empirical Study"
source_pdf: "../pdf/R0124_Huang_2025_efficiency_and_quality_of_generative_aiassisted_radiograph_reporting.pdf"
total_pages: 12
---

# Efficiency and Quality of Generative AI–Assisted Radiograph Reporting

**Authors/First Author:** Huang  
**Year:** 2025  
**Study Type:** Non-Review / Empirical Study  
**DOI / Identifier:** 10.1001/jamanetworkopen.2025.13921  
**Source PDF:** [R0124_Huang_2025_efficiency_and_quality_of_generative_aiassisted_radiograph_reporting.pdf](../pdf/R0124_Huang_2025_efficiency_and_quality_of_generative_aiassisted_radiograph_reporting.pdf)

---


<!-- Page 1 -->

Original Investigation | Imaging Efficiency and Quality of Generative AI–Assisted Radiograph Reporting JonathanHuang,PhD;MatthewT.Wittbrodt,PhD;CaitlinN.Teague,PhD;EricKarl,BS;GalalGalal,MD,MPH;MichaelThompson,MS;AjayChapa,MD,MBA; Ming-LunChiu,MD;BradleyHerynk,MD;RichardLinchangco,MD;AliSerhal,MD;J.AlexHeller,MS;SamirF.Abboud,MD,MS;MozziyarEtemadi,MD,PhD


### Abstract


IMPORTANCE Diagnosticimaginginterpretationinvolvesdistillingmultimodalclinicalinformation intotextform,ataskwell-suitedtoaugmentationbygenerativeartificialintelligence(AI).H owever, toourknowledge,impactsofAI-baseddraftradiologicalreportingremainunstudiedinclinical settings. OBJECTIVE Toprospectivelyevaluatetheassociationofradiologistuseofaworkflow-integrated generativemodelcapableofprovidingdraftradiologicalreportsforplainradiographsacrossa tertiaryhealthcaresystemwithdocumentationefficiency,theclinicalaccuracyandtextualqualityof finalradiologistreports,andthemodel’spotentialfordetectingunexpected,clinicallysignificant pneumothorax. DESIGN, SETTING, AND PARTICIPANTS Thisprospectivecohortstudywasconductedfrom November15,2023,toApril24,2024,atatertiarycareacademichealthsystem.Theassociation betweenuseofthegenerativemodelandradiologistdocumentationefficiencywasevaluatedfor radiographsdocumentedwithmodelassistancecomparedwithabaselinesetofradiographswithout modeluse,matchedbystudytype(chestornonchest).Peerreviewwasperformedonmodelassistedinterpretations.Flaggingofpneumothoraxrequiringinterventionwasperformedon radiographsprospectively. MAIN OUTCOMES AND MEASURES Theprimaryoutcomeswereassociationofuseofthe generativemodelwithradiologistdocumentationefficiency,assessedbydifferencein documentationtimewithandwithoutmodeluseusingalinearmixed-effectsmodel;forpeerreview ofmodel-assistedreports,thedifferenceinLikert-scaleratingsusingacumulative-linkmixedmodel; andforflaggingpneumothoraxrequiringintervention,sensitivityandspecificity.


### RESULTS Atotalof23960radiographs(11980eachwithandwithoutmodeluse)wereusedto


analyzedocumentationefficiency.Interpretationswithmodelassistance(mean[SE],159.8[27.0] seconds)werefasterthanthebaselinesetofthosewithout(mean[SE],189.2[36.2]seconds) (P = .02),representinga15.5%documentationefficiencyincrease.Peerreviewof800studies showednodifferenceinclinicalaccuracy(χ 2 = 0.68;P = .41)ortextualquality(χ 2 =3 . 6 2 ;P = .06) betweenmodel-assistedinterpretationsandnonmodelinterpretations.Moreover,themodelflagged studiescontainingaclinicallysignificant,unexpectedpneumothoraxwithasensitivityof72.7%and specificityof99.9%among97651studiesscreened. CONCLUSIONS AND RELEVANCE Inthisprospectivecohortstudyofclinicaluseofagenerative modelfordraftradiologicalreporting,modelusewasassociatedwithimprovedradiologist documentationefficiencywhilemaintainingclinicalqualityanddemonstratedpotentialtodetect studiescontainingapneumothoraxrequiringimmediateintervention.Thisstudysuggeststhe potentialforradiologistandgenerativeAIcollaborationtoimproveclinicalcaredelivery. JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921


### Key Points



### Question Isclinicaluseofartificial


intelligence(AI)–generateddraft


### radiographreportsassociatedwith


documentationefficiency,clinical accuracy,textualquality,andabilityto


### promptlydetectpneumothorax


requiringintervention? Findings Inthiscohortstudy,in11980 model-assistedradiograph interpretationsinliveclinicalcare, modelusewasassociatedwitha15.5% documentationefficiencyimprovement, withnochangeinradiologist-evaluated


### clinicalaccuracyortextualqualityof


reports.Of97651radiographsanalyzed forpneumothoraxflagging,those


### containingclinicallyactionable



### pneumothoraxwereidentifiedrapidly


withhighaccuracy.


### Meaning Thefindingssuggestthe



### potentialforradiologistandgenerative



### AIcollaborationtoimproveclinicalcare


delivery. + Supplemental content Authoraffiliationsandarticleinformationare listedattheendofthisarticle. Open Access.ThisisanopenaccessarticledistributedunderthetermsoftheCC-BYLicense. JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 1/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 2 -->


### Introduction


Diagnosticimaginginterpretationinvolves,inpart,amultimodaldistillationofclinicalinformationfrom unstructuredimagingintotextualform.Advancesingenerativeartificialintelligence(AI)methods bridgingthesemodalitieshavethepotentialtoacceleratetheprocessofdocumentingclinicalfindings withinmedicalimagesbyradiologists. 1-3Consideringincreasingdemandforradiologicalservices 4and associatedradiologistshortagesworldwide,5efficiencyimprovementthroughgenerativeAIadoptionis ofgreatinterestinbroadeningaccesstodiagnosticimaging.Applicabilityofgenerativemethodsto modelingimage-textrelationshipsforplainradiographstudieshasrecentlybeenestablishedusinga varietyofadaptedandbespokevision-languagemodels, 6-14withever-improvingoutcomesonstandardbenchmarks.15,16However,studiestodatehavefocusedonchestradiographsexclusively,and prospectiveclinicalevaluationsremainunpublished,toourknowledge. 3 Inthisstudy,weconsidered2avenuesforradiologistworkflowaugmentationbygenerativeAI. First,AI-generateddraftreportsmayfacilitatemoretimelyinformationconsolidation. 10,11Asufficiently accurateAIdraftcanserveasastartingpointfordocumentationsothattheradiologistneednottypeor dictatefromscratchorfromapredefinedtemplate,muchasanattendingradiologistverifiesandeditsa traineereport.Second,anAIdraftcontainslanguageremarkingontheseverityandchronicityoffindings,enablingidentificationofstudieswarrantingimmediateradiologistattentionmorereliablythan classification-basedstrategies.17Oftheimmediatelylife-threateningpathologiesreliablyidentifiableon radiography,pneumothoraxisrelativelycommonacrossclinicalsettings, 18makingitapromisingproof- of-concepttargetforgenerativeAI-basedprioritization. 19 Weperformedaprospectiveclinicalevaluation( Figure 1)oftheseimpactsofagenerativeAI model( Figure 2)capableofproducingdraftradiologyreportsforallplainradiographs,whichwas implementedwithintheliveclinicalworkflowatourinstitution.Westudiedwhetheruseofmodelgenerateddraftswasassociatedwithradiologistdocumentationtimeandquantifiedtheclinical accuracyandtextualqualityoffinalradiologistreportsbypeerreview,comparingoutcomeswith baselineperformancepriortomodelimplementation.Wealsoprospectivelyevaluatedtheaccuracy ofmodel-generatedreportsforflaggingclinicallysignificant,unexpectedpneumothoraxesrequiring physicianintervention.


### Methods



### Model Inference and Deployment


Thegenerativemodelusedinthisprospectivecohortstudywasamultimodalencoder-decoder transformer-basedmodel20jointlyconditionedontextandimages,trainedusinganinstitutional Figure 1. Overview of Model Development and Deployment


### Radiograph images Clinical data



### AI model



### Radiograph images



### Clinical data


Model-generated


### report



### Model



### development



### Report text



### Hospital EHR database



### Model developmentA Model deploymentB



### Inference server


Monitoring database Model-generated report


### Patient Radiology reporting software



### Imaging study Hospital EHR



### Final report Radiologist


AgenerativeAImodelcapableofproducingradiographreporttextfrominputimages andclinicaldata(reasonforexamination,proceduretype,comparisoninformation,and radiologistname)wasdevelopedusingdatafromtheelectronichealthrecord(EHR)of anacademichospitalsystem.Thismodelwasthenintegratedintotheliveclinical workflowacrossthehospitalsystem. JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 2/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 3 -->

datasettoproducefree-textradiologyreports(Figure2).Architectureandtrainingdetailsare providedineMethods1to5in Supplement1.Modelinferencewasseamlesslyintegratedwiththe institutionalelectronichealthrecord(EHR)software(Epic;EpicSystems)andreportingsoftware (PowerScribe;NuanceCommunications),minimizingdisruptionstoestablishedclinicalroutines (Figure1andeMethods6in Supplement1).Inthetypicalradiologyworkflow,imagingdatafrom patientsenterstheEHRandissenttoradiologyreportingsoftware,usedbyradiologiststoview imaging,reviewclinicalhistory,anddocumentinterpretations(typicallyviavoicedictation).These finalizedreportsarethenusedbyotherclinicianstoguideclinicaldecision-making.Inthemodel’s clinicalintegration,aserverreceivesimagingandclinicaldatafromtheEHRasimageacquisitions complete,performsinferencetogeneratedraftAIreports,andlogsallactivitytoamonitoring database.ThedraftAIreportismadeavailableascustomfieldsincludedwithinatemplateselectable withintheradiologyreportingsoftwareassoonasinferencecompletes,withinsecondsofimage acquisition.Thus,radiologistsmaydocumentreportsbyverifyingandeditingtheseAI-generated reportswithintheirnormalworkflow.Allmodeloutputs,AIdraftuse,finalizedreports,and documentationtimingdataareloggedtothemonitoringdatabase.Duringthestudyperiod,the modelwasavailableviaaPowerScribetemplatetoalimitedsetofradiologistsaspartofaphased rolloutbypracticelocationandimagingsectionacrossthehealthsystem.Otherwise,radiologist workflowswereunchanged.ThestudyprotocolwasapprovedbytheWestern-CopernicusGroup InstitutionalReviewBoard,withawaiverofinformedconsentgiventheminimalriskofdata collection.ThestudyfollowedtheStrengtheningtheReportingofObservationalStudiesin Epidemiology(STROBE)reportingguideline.ReportingwasinaccordancewiththeChecklistfor ArtificialIntelligenceinMedicalImaging(CLAIM). 21


### Study Population and Design


Thestudycohortsforthisprospectivecohortstudywerederivedfromradiographsobtainedatour institution,a12-hospitaltertiarycareacademichealthsystem,betweenNovember15,2023,and April24,2024,forwhichthemodelgeneratedanAIdraftreport.Toassesstheassociationofmodel usewithdocumentationefficiency,radiologistswhointerpretedatleast10studieswithouttrainee involvementusingthemodel-generateddraftwereidentified.Abaselinedatasetmatchedbychest Figure 2. Model Design Illustration PROVIDER: Example, radiologist name PROCEDURE: XR KNEE RT AP LAT HISTORY: Pain COMPARISON: XR KNEE BILAT STANDING AP RT LAT MERCHANT within 5 wk Text decoder (OPT-125M)


### Image features


Image encoder (ViT-B/16) Clinical data AI model Generated AI report


### Imaging data



### Image



### tiling



### Current study



### Comparison study



### Input image


Findings: There is a total knee arthroplasty.


### The femoral and tibial components are


in expected position. No fracture or dislocation is identified. Postsurgical


### changes of soft tissue and joint space


gas are noted. Large ossification is


### redemonstrated in the posterior joint


recess, could represent an intraarticular body. Additional suspected bodies are seen in the posterior joint, could be in a Baker cyst.


### Conclusion(s):


Status post right total knee arthroplasty


### without evidence of acute hardware


complication. Themodelgeneratesradiologyreportsgivenaplainradiographstudy,asingle comparisonstudy,andbasicclinicaldata.Studyimagesarecroppedtoremoveblack, resizedinthehorizontaldirection,andthentiledtoa1024 × 1024resolutionsquarewith thecurrentstudyimagesoccupyingtherighthalfandcomparisonimagesontheleft. Thetextdecoder,a125millionparameterOpenPretrainedTransformer(OPT-125M) model,receivesimagefeaturesgeneratedbytheimageencoder,abase-sized86million parametervisiontransformermodelwithpatchsize16(ViT-B/16),andgeneratesareport givenaclinicaldatapromptthatincludesaninterpretingradiologistname,theprocedure name,theprovidedreasonforexamination,andthecomparisonprocedurenameand timeinterval.XRKNEERTAPLATindicatesa2-viewradiographoftherightknee;XR KNEEBILATSTANDINGAPRTLATMERCHANTindicate sa3viewradiographofthe rightknee. JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 3/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 4 -->

ornonchestradiographtypewasidentifiedfromthemostrecentconsecutivestudiesinterpretedby eachradiologistwithouttraineeinvolvementbeforetheirfirstmodeluse.Radiologistswithoutmodel useservedasacontrolgroup,selectedbyrandomlymatchingeachmodelusertoaradiologistwithin thesameimagingsection(eg,thoracic,emergency)matchedbystudycount. Studiesforthepeerreviewanalysis( Box)wererandomlysampledfromthedocumentation efficiencydatasetthroughMarch14,2024,withequalrepresentationamongradiologistsfollowing thepoweranalysisdescribedineMethods7in Supplement1.Raterswereblindedtothemodeluse statusandreadingradiologistforeachstudyanddidnotreviewtheirownstudies.Thepeerreview platformisdescribedineMethods8in Supplement1;eFigure1in Supplement1 depictstherating application. Flaggingofclinicallysignificant,unexpectedpneumothoraxusedallstudiesanalyzedbythe prioritizationsystem(detailedineMethods9andeTable1in Supplement1),whichwaslivefrom February5toApril24,2024,inashadowdeploymentthatraninrealtimewithoutsurfacingalertsto clinicians.Thissystemaimedtoidentifystudiescontainingemergentpneumothoraxesinpatients withlowpretestprobability(eg,excludingpatientswithrecentthoracicsurgeryandsmall,clinically inconsequentialpneumothoraxes).


### Statistical Analysis


Toexamineradiologistdocumentationtime,alinearmixed-effectsmodel(lme4packageinR,version 1.1-33[RProjectforStatisticalComputing])wasfittothedatawithrepeatedmeasures(fixedeffects) ofproceduretype(nonchest,chest)andmodeluse(beforeandaftermodelimplementation)with therandomeffectofradiologist.Significancetestingformaineffectestimatesandinteractionswas completedusingthecarpackageinR,version3.1-2.Onlystudiesdocumentedwithouttrainee involvement(eg,draftingofapreliminaryreportbyaresidentphysician)wereconsideredfor analysis.Asasensitivityanalysistoinvestigatetheinfluenceofindividualradiologistsontheoverall effectestimates,successivelinearmixed-effectsmodelswerefittothedataset,eachexcluding1 radiologist.Secondarystatisticalanalyseswereperformedtoinvestigatefactorsassociatedwith documentationtimechangeswithmodeluse(eMethods10in Supplement1). Likertscoresbetweenmodelandnonmodelreportswerecomparedusingacumulative-link mixedmodelfromtheordinal(version2022.11-16)packageinRfitwithmaineffectsofprocedure typeandmodelusewithrandomeffectsofstudyandrater.Significancetestingformaineffect estimatesandinteractionswascompletedusingtheRVAideMemoirepackageinR,version0.9-83. Thesigningradiologistwasinitiallyusedasacovariatebutwasremovedafternotbeingsignificant. Whereapplicable,theAkaikeinformationcriterionandbayesianinformationcriterionwereusedto determinemodelselection.Forallanalyses,ifasignificantmaineffectestimatewasfound,posthoc analyseswerecompletedusingtheemmeans(version1.8.6)packageinRwithBonferroni-Holm corrections.Theαlevelwassetto P /H11349.05todeterminesignificance.All Pvalueswere2-sidedand arereportedwithBonferroni-Holmcorrectionwhereapplicable.Dataarepresentedasestimated marginalmeanswithSEoreffectestimateswithmarginoferror.RadGraph, 22 whichextractsclinical entitiesandrelationsfromchestradiographreports,wasusedtoquantifyclinicalinformationwithin reportsasaproxyforreportcomplexityandtocalculateRadGraphF1 15 scoresbetweendraftand editedreports.Worderrorratewascalculatedusingthetorchmetricsmodule,version1.4.2 (LightningAI).Poweranalysisandsubgroupanalysisbypathologycategorywereperformedas describedineMethods7and10,respectively,in Supplement1.Theproportionsofreportswithand withoutanaddendum 23 (identifiedusingthePowerScribedatabase)werecomparedbeforeand aftermodeldeploymentusingaχ 2 test.


### Results


Thedatasetsforstudyofdocumentationefficiencyimpact(23960radiographstudiesfrom14460 uniquepatients),peerreview(800studiesfrom800uniquepatients),andpneumothoraxflagging Box. Peer Review Rating Scales


### Likert Scale for Clinical Quality


1. Disagreewiththemajorityof thereport. 2. Disagreewithcriticalfindings;agree withnoncriticalfindings. a 3. Agreewithcriticalfindings;disagree withnoncriticalfindings. a 4.Allfindingsareappropriately reported.


### Likert Scale for Text Quality


1. Rewriteneeded. 2. Minorwordingorformattingchanges needed(eg,grammar,organization). 3. Reportusesappropriatewordchoice andformatting.


### a Acriticalfindingwasdefinedtobeany



### findingthatwouldchangetheimmediate



### clinicalmanagementofthepatientif


reportedincorrectly,intheradiologist’s judgment. JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 4/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 5 -->

(97651studiesfrom73881uniquepatients)werederivedfrom299164radiographsatour institution.Mean(SD)patientageforthedocumentationefficiencyimpactstudieswas59.6(17.5) years;11689(4 8.8%)patientswerefemale,12268(51.2%)weremale,and3(<0.1%)wereother gender.Forpeerreviewstudies,mean(SD)patientagewas57.5(19.6)years;457patients(57.1%) werefemale,and343(42.9%)weremale.Forstudiesofpneumothoraxflagging,mean(SD)patient agewas60.5(18.1)years;54088(55.4%)werefemale,43535(44.6%)weremale,19(<0.1%)were othergender,and9(<0.1%)hadunknowngender.DemographicinformationispresentedineTable2 inSupplement1. Association With Radiologist Documentation Efficiency Useofthemodeldraftwasassociatedwithmoreefficientdocumentation.Ofthe11980studies interpretedwiththemodel,9791(81.7%)werechestand2189(18.3%)werenonchestradiographs. ThedistributionofincludedradiographsisdetailedineFigure2andeTable3in Supplement1. Inferencecompletedinamedianof3seconds(IQR,2-4seconds).Thechestradiographswere interpretedby12radiologistsreadingamedianof202studies(IQR,49-938studies)andthe nonchestradiographsby15radiologistsreadingamedianof60studies(IQR,28-122studies) (eTable4in Supplement1).Thepremodelmatchedsetcomprised11980studiesmirroringthemodel usesetinchestandnonchestcompositionandradiologistrepresentation.Nosignificantdifferences inanatomyrepresentationwereobservedbetweenthemodeluseandpremodelsets.Themedian worderrorrateofmodel-generatedcomparedwithfinalreports,measuredastheratioof substitutions,additions,anddeletionstogeneratedwordcount,was0.31(IQR,0.16-0.60)forchest and0.63(IQR,0.40-0.85)fornoncheststudies.Examplesofeditedmodelreportsaregivenin eTable5in Supplement1. Therewasasignificantassociationbetweenmodeluseanddocumentationtime(χ 2 = 5.36; P = .02),withmodel-assisteddocumentationtimes(mean[SE]of159.8[27.0]seconds)being significantlyfasterthanfornonmodelstudies(mean[SE]of189.2[36.2]seconds)byameanof 29.4(marginoferror[ME],21.5)seconds( z = 2.29;P = .02),correspondingtoa15.5%increase inper-studydocumentationefficiency( Figure 3).Therewasalsoasignificantassociation betweenproceduretype(χ 2 = 20.98;P < .001)anddocumentationtime,withdocumentation timefornoncheststudiesbeingsignificantlygreater(byamean[ME]of33.3[14.1]seconds; z = 4.63;P < .001)thanforcheststudies.Theproceduretypebymodelinteractionwasnot significant(χ2 = 0.64;P = .43),indicatingthatnoevidenceoftheproceduretypemodifyingthe associationofmodelusewithdocumentationtimewasfound.Inthecontrolgroupcomprising 10897studieseachbeforeandaftermodelimplementation,thisanalysisfoundnoevidencefor changeindocumentationefficiencyforradiologistswithvswithoutmodeluse(eAppendix1in Supplement1). DocumentationtimesacrosspathologyandanatomysubgroupsaredetailedineFigure3in Supplement1,highlightingefficiencybenefitsofmodeluseacrossawiderangeofclinical abnormalities.Moreover,inthesensitivityanalysis,allsplitsshowedasignificantassociation betweenmodeluseandimproveddocumentationtime,withmediandocumentationtime improvementof30.4seconds(IQR,28.3-31.5seconds)withmodeluse.Thus,removing1radiologist didnotaltertheoverallassociationofAImodelusewithradiologistdocumentationtime.Results fromanalysisoffactorsassociatedwithdocumentationefficiencygainwithmodelusearepresented ineAppendix2in Supplement1. Inaddition,asameasureofdocumentationquality,weinvestigatedtherateatwhichaddenda usedtorectifyreportingerrorsweremadetoreportsbeforeandaftermodelimplementation.Inthe 11980premodelreports,addendaweremadein16(0.13%),whileinthe11980model-assisted reports,addendaweremadein17(0.14%)(χ 2 = 0.03;P = .86),suggestingunchangedradiograph interpretationquality. JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 5/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 6 -->

Peer Review of Model-Assisted Reports Thepeerreviewanalysisincluded2sets(chestandnonchest)of400studies,eachcomprising200 premodelstudiesand200modelusestudies.RegressionoutputtablesareprovidedineTable6in Supplement1 andinformationregardingratersineAppendix3in Supplement1. Regardingclinicalaccuracy( Figure 4andBox),therewasnoassociationbetweenmodeluse andclinicalaccuracy(χ 2 = 0.68;P = .41),indicatingthattherewasnodifferenceinclinicalqualityof reportsdocumentedwithorwithoutthemodel.Therewasasignificantassociationwithstudytype (χ2 = 11.54;P < .001),withposthoctestsrevealingthatcheststudieswereratedhigherthan noncheststudiesbyamean(ME)of0.65(0.37)pointsonascaleof1to4,with4indicatingall findingswereappropriatelyreported( z = 3.38;P < .001).Therewasnointeractionbetweenmodel useandstudytype(χ 2 = 1.75;P = .19).Theproportionofstudieswithunanimousagreementwas comparabletoapreviouslyreportedvalue 24at61.4%(chest,64.5%;nonchest,58.2%),witha Kendall Wof0.37(n = 4raters;χ 2 = 321.82;df =2 2 0 ;P < .001)and0.41(n = 4raters;χ2 =1 5 9 . 4 2 ; df = 98;P < .01)forchestandnoncheststudies,respectively,indicatingfairagreementamongraters. Onsecondaryanalysis,model-assistedandnonmodelreportsdidnotdifferbyerrortype (context,extraneouscontent,oromission)identifiedbyreviewingradiologists.Nomodeluse–byproceduretypeinteractionswereobservedforanyerrortype.Moreover,clinicalaccuracyscoresdid notdiffersignificantlybetweenratingsofmodelandnonmodelstudiesforanypathologycategory. ThepathologydistributionisgivenineFigure2in Supplement1. Regardingtextualquality(Figure4andBox),therewasnoassociationwithmodeluse (χ2 =3 . 6 2 ;P = .06),indicatingnodifferenceintextualqualityinreportsdocumentedwithand withoutmodeluse.Fullcumulative-linkmixedmodeloutputsaredescribedineAppendix4in Supplement1.Theproportionofstudieswithunanimousagreementoftextscoreswas76.8%(chest, 83.5%;nonchest,70.0%),withaKendall Wof0.29(n = 4raters;χ2 = 250.10;df = 219;P = .07)and Figure 3. Radiologist Documentation Times for Interpretations With and Without the Model 0.008 0.006


### Density


0.004 0.002 0 200 250 300 350 400 450 ≥500 Documentation time, s 100 15050 Density plot of systemwide documentation times before and after model implementationA


### With model



### Without model


Documentation time, s


### Report type



### With modelWithout model


Overall mean difference in documentation timeB


### Chest



### Nonchest


Documentation time, s


### Report type



### With model


a a


### Without model


Documentation time for chest vs nonchest studiesC


### Chest



### Nonchest


B,Blacklineindicatesmeandifferencein documentationtimewithvswithoutthemodeldraft. Otherlinesindicateindividualradiologistdifferences. C,WhiskersindicateSEs. a Associationbetweenmodeluseanddocumentation timewassignificant( P = .02). JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 6/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 7 -->

0.34(n = 4raters;χ2 = 130.10;df = 98;P = .01)forchestandnoncheststudies,respectively, indicatingfairagreementamongraters. Flagging Clinically Significant, Unexpected Pneumothorax Duringtheprioritizationsystemshadowdeploymentperiod,97651studiesforwhichthemodel generatedareportwerescreened(eFigures4and6in Supplement1).Ofthese,78wereflaggedin realtimebytheprioritizationsystemascontainingapneumothoraxwarrantingimmediateattention; 56(71.8%)weretruepneumothoraxeswhencross-referencedwiththefinalinterpretingradiologist’s report.Furthermore,30(38.5%)resultedincallstotheclinicalteamorderingtheimagingstudy. Priorityflagswereavailableinamedianof24.0seconds(IQR,21.3-44.8seconds)afterstudy completion,whileradiologistnotificationstookplaceatamedianof24.5minutes(IQR, 14.6-56.0minutes). Onretrospectiveexaminationofthe97651finalradiologist-documentedreports,33studies containedapneumothorax,resultedinclinicalteamnotification,andmetprioritizationcriteria,of which24(72.7%)hadbeenflaggedbytheaforementionedliveprioritizationsystem.Thus,the prioritizationsystemhadasensitivityof72.7%andspecificityof99.9%fordetectionofunexpected pneumothoraxeswarrantingclinicalteamnotification.Oftheremaining9studiesnotflaggedbythe system(27.3%),allbut1werequalifiedas“small,”“suspected,”or“uncertain”bytheradiologist, whereasthemodel-generatedreportstatedthattherewasnosignificantpneumothorax.Ofnote,6 studies(20.0%)hadbeenflaggedbythesystemandresultedincallstotheclinicalteambutdidnot meetprioritizationcriteriaonretrospectiveexamination;thiswasduetodelayedavailabilityof patientlocationinformationandpriorimaginginterpretationsintheEHR. Figure 4. Distribution of Peer-Review Evaluation Scores for Radiograph Interpretations


### With and Without the Model


1.0 0.8


### Response probability


0.6 0.4 0.2


### Clinical accuracy rating


Clinical accuracy, chest radiographsA


### With model



### Without model


1.0 0.8


### Response probability


0.6 0.4 0.2


### Clinical accuracy rating


Clinical accuracy, nonchest radiographsB


### With model



### Without model


1.0 0.8


### Response probability


0.6 0.4 0.2


### Text quality rating


Text quality, chest radiographsC 1.0 0.8


### Response probability


0.6 0.4 0.2


### Text quality rating


Text quality, nonchest radiographsD JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 7/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 8 -->


### Evaluation by Automated Metrics of Radiograph Quality


Modelperformancewasbenchmarkedoninternalandexternaltestsetsusingautomatedmetrics, demonstratingperformancecomparabletotherecentstateoftheart(eTable7in Supplement1). Ablationandscalingstudies(eAppendix5andeFigure5in Supplement1)demonstratedtheutilityof thetilingandclinicalpromptingaswellasthepotentialvalueofincreasingmodelsize.


### Discussion


Thisstudydescribed,forthefirsttimetoourknowledge,prospectiveevaluationofagenerativeAI modelforimaginginterpretationinaliveradiologyclinicalpracticesetting.Wefounda15.5% documentationefficiencybenefitwithnodecreaseinclinicalaccuracyonpeerreview,representing anettimesavingsofover63documentationhoursoverthestudyperiod,orareductionfrom roughly79to67radiologistshiftsrequiredtoprovidecoverage.Moreefficientradiologist documentationmayalleviateshortfallsinimagingaccess 5 whilereducingburnout. 25 Notably, integrationofnewtoolswarrantscarefulattentiontominimizeworkflowfragmentationoralert fatigue.26Inthisstudy,anAImodelwasseamlesslyintegratedintoanexistingradiologyworkflow andmirroredtheestablishedclinicalpracticeofeditingtrainee-produceddraftreports,maximizing potentialclinicianbenefit. MoststudiesexaminingAI-assistedradiographinterpretationinpreclinical 27-29andclinical30 settingshaveusedclassification-basedmodels,whichprovidedisjointoutputslessapplicabletothe holisticreviewthatunderliesreportdocumentation.Whilestudieshavedemonstratedaccuracy benefitsofradiologist-AIcollaboration,particularlyforlessexperiencedclinicians, 27-30substantial heterogeneityinresponsehasbeenrecentlydescribed. 31 Nonetheless,assistancebygenerative modelsinparticularremainsunderstudied.Arecentstudyfoundradiologistpreferencefor radiologistreportsovereditedAIreportsontheMIMIC-CXRdataset 32butnotaninternaldataset, highlightingthatbothmodelerrorandclinicalpracticedifferencescontributetoclinician disagreement.9 FurtherstudyofAIcollaborationinclinicalsettingsisneededtoinformcontinued optimizationofclinicaldeployments. Wealsoprovidedaproof-of-conceptframeworkforextensionofdraftAIreportingto prioritizationofcriticalstudies,demonstratinghighsensitivityandspecificityfordetectionof clinicallyactionablepneumothorax.Althoughmostflaggedpneumothoraxeswerenotedby radiologistswithin30minutes,thesystemidentifiedseveralpreventablecasesofdelayedcare. Notableexamplesincludedapatientwithalargepneumothoraxwhowasdischargedfromthe emergencydepartmentbasedonapreliminaryinterpretationthatmissedthisfindingandthenwas calledback6hourslaterafteranattendingradiologist’soverreadandanotherpatientwhowas undergoinginpatientworkupforpneumoniawhohadaradiographicallyevidentpneumothoraxthat wasonlynotedbythecareteamfollowinganacuteoxygendesaturationevent11hoursafterimaging acquisition. Existingcommerciallyavailablesystemstoidentifypneumothoraxesonradiographyuse classificationmethodsdirectlyonimagingdata,achievingsensitivitiesrangingfrom63%to90%and specificitiesrangingfrom98%to100%. 19,33,34However,theyfailto considerrelevantclinical contextinreporttextreflectingthenecessityofintervention,suchasseverityandchesttube presence,whichmayleadtoextraneousalertsforcasesofknownorclinicallyinsignificant pneumothorax.Inthisstudy,analysisofmodel-generatedreporttextenabledtheprioritization systemtoproducejustover1alertperday,showingthepotentialofgenerativeAI–based prioritizationtosafeguardagainstdelayedcarewhileminimizingalertfatigue.Furtherevaluationof performanceandextensiontootherclinicalfindingsmaylaythegroundworkforregulatoryapproval andbroaderadoption. Todate,generativeradiographmodelshaveexclusivelystudiedthoracicpathology, 6-13while ourmodelproducesreportsforradiographscoveringallanatomy.Documentationefficiencyinthis studyimprovedforchestandmusculoskeletalradiographsdespitetherelativelyhigherworderror JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 8/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 9 -->

ratefornonchestreports,evidencingtheclinicalutilityoftheAImodelthroughoutradiograph modalities.Consideringestablishedchallengesofquantifyingreporttextquality 15 andalackof datasetspairingmusculoskeletalradiographswithreports, 35-37continueddevelopmentand evaluationofgenerativemodelstailoredtomusculoskeletalradiographywillrelyoneffortsto translatedatasetsandmetricsavailableforchestradiographswhiledeterminingmodelingpractices thatbestaccountfordifferencesbetweenthemodalities.


### Limitations


Thisstudyhaslimitations.Althoughourinstitutionservesadiversepatientpopulation,the radiographsandradiologistsstudiedmaynotberepresentativeofotherpopulations.Additionally, therepeated-measuresstudydesignusedradiologistsastheirowncontrolsbecausedirect comparisonbetweenaneditedAIdraftandanindependentlydocumenteddraftwasnotpossible;a studydesigninvolvingdoublereadingofradiographsmaymitigatethis.Continuedlongitudinalstudy ofmodeluseisneededtocharacterizepotentialperformancedriftandinvestigatethetranslationof per-studyefficiencygainstolonger-termproductivitychangesandfactorssuchasburnout.Further incorporationofclinicalcontextandextendedcomparisonstudiesmayimprovemodelperformance. Finally,duetothisstudy’snonrandomizednature,furtherexperimentalevidenceisneededtobuild onitspreliminaryfindingstoestablishgeneralizableresultsregardingdraftreportingbyAI.


### Conclusions


Inthisprospectivecohortstudyofclinicaluseofagenerativemodelfordraftradiologicalreporting, modelusewasassociatedwithimprovedradiologistdocumentationefficiencywhilemaintaining clinicalqualityand,moreover,demonstratedpotentialtodetectstudiescontainingapneumothorax requiringimmediateintervention.Ourresultsprovideinitialevidenceforbenefitsofdraftreporting usinggenerativeAItoolsandaframeworkbywhichclinician-AIcollaborationmayeffectively integrateintoandimproveexistingclinicalworkflows.


### ARTICLE INFORMATION


Accepted for Publication:April2,2025. Published:June5,2025.doi: 10.1001/jamanetworkopen.2025.13921 Open Access:Thisisanopenaccessarticledistributedunderthetermsofthe CC-BYLicense.©2025HuangJ etal. JAMA Network Open. Corresponding Author:MozziyarEtemadi,MD,PhD,Research&Development,NorthwesternMedicine InformationServices,AnesthesiologySteF5-704,251EHuronSt,Chicago,IL60611( mozziyar.etemadi@nm.org). Author Affiliations:DepartmentofRadiology,NorthwesternUniversityFeinbergSchoolofMedicine,Chicago, Illinois(Huang,Chapa,Chiu,Herynk,Linchangco,Serhal,Abboud);Research&Development,Northwestern MedicineInformationServices,Chicago,Illinois(Wittbrodt,Teague,Karl,Galal,Thompson,Heller,Etemadi); DepartmentofBiomedicalEngineering,NorthwesternUniversity,Evanston,Illinois(Huang,Etemadi);Department ofAnesthesiology,NorthwesternUniversityFeinbergSchoolofMedicine,Chicago,Illinois(Etemadi). Author Contributions:MrHellerandDrEtemadihadfullaccesstoallofthedatainthestudyandtake responsibilityfortheintegrityofthedataandtheaccuracyofthedataanalysis.DrsHuang,Wittbrodt,Abboud, andEtemadicontributedequally. Concept and design:Huang,Teague,Karl,Galal,Thompson,Heller,Etemadi. Acquisition, analysis, or interpretation of data:Huang,Wittbrodt,Teague,Galal,Thompson,Chapa,Chiu,Herynk, Linchangco,Serhal,Abboud,Etemadi. Drafting of the manuscript:Huang,Wittbrodt,Etemadi. Critical review of the manuscript for important intellectual content:Huang,Teague,Karl,Galal,Thompson,Chapa, Chiu,Herynk,Linchangco,Serhal,Heller,Abboud,Etemadi. Statistical analysis:Huang,Wittbrodt,Thompson,Etemadi. JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 9/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 10 -->

Administrative, technical, or material support:Wittbrodt,Teague,Karl,Galal,Thompson,Chiu,Serhal,Heller, Abboud,Etemadi. Supervision:Huang,Heller,Etemadi. Conflict of Interest Disclosures:DrHuangreportedhavingpatentsinvaryingstatesoftheapplicationprocess.Dr Wittbrodtreportedhavingpatentsinvaryingstatesoftheapplicationprocess.DrTeaguereportedhavingpatents invaryingstatesoftheapplicationprocess.MrKarlreportedhavingpatentsinvaryingstatesoftheapplication process.DrGalalreportedhavingpatentsinvaryingstatesoftheapplicationprocess.MrThompsonreported havingpatentsinvaryingstatesoftheapplicationprocess.MrHellerreportedhavingpatentsinvaryingstatesof theapplicationprocessandhavingequitystakeinandreceivingconsultingfeesfromCardiosenseIncoutsidethe submittedwork.DrEtemadireportedhavingpatentsinvaryingstatesoftheapplicationprocess,havingequity stakeinandreceivingconsultingfeesfromCardiosenseIncoutsidethesubmittedwork,andhavingpatents licensedtoNorthwesternMedicine.Nootherdisclosureswerereported. Data Sharing Statement:SeeSupplement2.


### REFERENCES


1. HosnyA,ParmarC,QuackenbushJ,SchwartzLH,AertsHJWL.Artificialintelligenceinradiology. Nat Rev Cancer.2018;18(8):500-510.doi: 10.1038/s41568-018-0016-5 2. VanVeenD,VanUdenC,BlankemeierL,etal.Adaptedlargelanguagemodelscanoutperformmedicalexperts inclinicaltextsummarization. Nat Med.2024;30(4):1134-1142.doi: 10.1038/s41591-024-02855-5 3. RajpurkarP,LungrenMP.ThecurrentandfuturestateofAIinterpretationofmedicalimages. N Engl J Med. 2023;388(21):1981-1990.doi:10.1056/NEJMra2301725 4. Smith-BindmanR,KwanML,MarlowEC,etal.TrendsinuseofmedicalimaginginUShealthcaresystemsand inOntario,Canada,2000-2016. JAMA.2019;322(9):843-856.doi: 10.1001/jama.2019.11456 5. FlemingKA,HortonS,WilsonML,etal.TheLancetCommissiononDiagnostics:transformingaccessto diagnostics. Lancet.2021;398(10315):1997-2050.doi:10.1016/S0140-6736(21)00673-5 6. XiongY,LiuJ,ZaripovaK,SharifzadehS,KeicherM,NavabN.Prior-RadGraphFormer:aprior-knowledgeenhancedtransformerforgeneratingradiologygraphsfromx-rays. arXiv.PreprintpostedonlineMarch24,2023. doi:10.48550/arXiv.2303.13818 7. HylandSL,BannurS,BouzidK,etal.MAIRA-1:Aspecialisedlargemultimodalmodelforradiologyreport generation. arXiv.PreprintpostedonlineNovember22,2023.doi: 10.48550/arXiv.2311.13668 8. MoutakanniT,BojanowskiP,ChassagnonG,etal.Advancinghuman-centricAIforrobustX-rayanalysisthrough holisticself-supervisedlearning. arXiv.PreprintpostedonlineMay2,2024.doi: 10.48550/arXiv.2405.01469 9. TannoR,BarrettDGT,SellergrenA,etal.Collaborationbetweencliniciansandvision-languagemodelsin radiologyreportgeneration. Nat Med.2025;31(2):599-608.doi: 10.1038/s41591-024-03302-1 10. BannurS,HylandSL,LiuQ,etal.Learningtoexploittemporalstructureforbiomedicalvision-language processing. arXiv.PreprintpostedonlineJanuary11,2023.doi: 10.48550/arXiv.2301.04558 11. HuangJ,NeillL,WittbrodtM,etal.Generativeartificialintelligenceforchestradiographinterpretationinthe emergencydepartment. JAMA Netw Open.2023;6(10):e2336100.doi: 10.1001/jamanetworkopen.2023.36100 12. JeongJ,TianK,LiA,etal.Multimodalimage-textmatchingimprovesretrieval-basedchestx-rayreport generation. arXiv.PreprintpostedonlineMarch29,2023.doi: 10.48550/arXiv.2303.17579 13. NicolsonA,DowlingJ,KoopmanB.ImprovingchestX-rayreportgenerationbyleveragingwarmstarting. Artif Intell Med.2023;144:102633.doi: 10.1016/j.artmed.2023.102633 14. BannurS,BouzidK,CastroDC,etal.MAIRA-2:groundedradiologyreportgeneration. arXiv.Preprintposted onlineJune6,2024.doi: 10.48550/arXiv.2406.04449 15. YuF,EndoM,KrishnanR,etal.EvaluatingprogressinautomaticchestX-rayradiologyreportgeneration. Patterns (N Y).2023;4(9):100802.doi: 10.1016/j.patter.2023.100802 16. RaoVM,HlaM,MoorM,etal.MultimodalgenerativeAIformedicalimageinterpretation. Nature.2025;639 (8056):888-896.doi:10.1038/s41586-025-08675-y 17. AnthonySG,PrevedelloLM,DamianoMM,etal.Impactofa4-yearqualityimprovementinitiativetoimprove communicationofcriticalimagingtestresults. Radiology.2011;259(3):802-807.doi:10.1148/radiol.11101396 18. SahnSA,HeffnerJE.Spontaneouspneumothorax. N Engl J Med.2000;342(12):868-874.doi: 10.1056/ NEJM200003233421207 19. HillisJM,BizzoBC,MercaldoS,etal.Evaluationofanartificialintelligencemodelfordetectionof pneumothoraxandtensionpneumothoraxinchestradiographs. JAMA Netw Open.2022;5(12):e2247172.doi: 10. 1001/jamanetworkopen.2022.47172 JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 10/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 11 -->

20. DosovitskiyA,BeyerL,KolesnikovA,etal.Animageisworth16×16words:transformersforimagerecognition atscale. arXiv.PreprintpostedonlineOctober22,2020.doi: 10.48550/arXiv.2010.11929 21. TejaniAS,KlontzasME,GattiAA,etal;CLAIM2024UpdatePanel.ChecklistforArtificialIntelligenceinMedical Imaging(CLAIM):2024update. Radiol Artif Intell.2024;6(4):e240300.doi: 10.1148/ryai.240300 22. JainS,AgrawalA,SaportaA,etal.RadGraph:extractingclinicalentitiesandrelationsfromradiologyreports. arXiv.PreprintpostedonlineJune28,2021.doi: 10.48550/arXiv.2106.14463 23. HussainS,AllendeMB,KaramAR,HussainJS,VijayaraghavanG.Addendatotheradiologyreport:whatarewe tryingtoconvey? J Am Coll Radiol.2011;8(10):703-705.doi: 10.1016/j.jacr.2011.04.015 24. Hirvonen-KariM,SormaalaMJ,LuomaK,KivisaariL,LohmanM.Qualityofchestradiographreports. Acta Radiol.2014;55(8):926-931.doi: 10.1177/0284185113508178 25. ChetlenAL,ChanTL,BallardDH,etal.Addressingburnoutinradiologists. Acad Radiol.2019;26(4):526-533. doi:10.1016/j.acra.2018.07.001 26. SuttonRT,PincockD,BaumgartDC,SadowskiDC,FedorakRN,KroekerKI.Anoverviewofclinicaldecision supportsystems:benefits,risks,andstrategiesforsuccess. NPJ Digit Med.2020;3(1):17.doi: 10.1038/s41746-020- 0221-y 27. AhnJS,EbrahimianS,McDermottS,etal.Associationofartificialintelligence-aidedchestradiograph interpretationwithreaderperformanceandefficiency. JAMA Netw Open.2022;5(8):e2229289.doi: 10.1001/ jamanetworkopen.2022.29289 28. GaubeS,SureshH,RaueM,etal.Non-taskexpertphysiciansbenefitfromcorrectexplainableAIadvicewhen reviewingX-rays. Sci Rep.2023;13(1):1383.doi: 10.1038/s41598-023-28633-w 29. SeahJCY,TangCHM,BuchlakQD,etal.Effectofacomprehensivedeep-learningmodelontheaccuracyof chestx-rayinterpretationbyradiologists:aretrospective,multireadermulticasestudy. Lancet Digit Health.2021;3 (8):e496-e506.doi:10.1016/S2589-7500(21)00106-0 30. JonesCM,DanaherL,MilneMR,etal.Assessmentoftheeffectofacomprehensivechestradiographdeep learningmodelonradiologistreportsandpatientoutcomes:areal-worldobservationalstudy. BMJ Open.2021;11 (12):e052902.doi:10.1136/bmjopen-2021-052902 31. YuF,MoehringA,BanerjeeO,SalzT,AgarwalN,RajpurkarP.HeterogeneityandpredictorsoftheeffectsofAI assistanceonradiologists. Nat Med.2024;30(3):837-849.doi:10.1038/s41591-024-02850-w 32. JohnsonAEW,PollardTJ,BerkowitzSJ,etal.MIMIC-CXR,ade-identifiedpubliclyavailabledatabaseofchest radiographswithfree-textreports. Sci Data.2019;6(1):317.doi: 10.1038/s41597-019-0322-0 33. LindPlesnerL,MüllerFC,BrejnebølMW,etal.CommerciallyavailablechestradiographAItoolsfordetecting airspacedisease,pneumothorax,andpleuraleffusion. Radiology.2023;308(3):e231236.doi: 10.1148/radiol. 231236 34. KatzmanBD,AlabousiM,IslamN,ZhaN,PatlasMN.Deeplearningforpneumothoraxdetectiononchest radiograph:adiagnostictestaccuracysystematicreviewandmetaanalysis. Can Assoc Radiol J.2024;75(3): 525-533.doi:10.1177/08465371231220885 35. RajpurkarP,IrvinJ,BagulA,etal.MURA:Largedatasetforabnormalitydetectioninmusculoskeletal radiographs.Paperpresentedat:FirstConferenceonMedicalImagingwithDeepLearning(MIDL2018);July6, 2018;Amsterdam,theNetherlands. 36. AbedeenI,RahmanMA,ProttyashaFZ,AhmedT,ChowdhuryTM,ShatabdaS.FracAtlas:adatasetforfracture classification,localizationandsegmentationofmusculoskeletalradiographs. Sci Data.2023;10(1):521.doi: 10. 1038/s41597-023-02432-4 37. NguyenHT,PhamHH,NguyenNT,etal.VinDr-SpineXR:adeeplearningframeworkforspinallesionsdetection andclassificationfromradiographs. arXiv.PreprintpostedonlineJune24,2021.doi: 10.48550/arXiv.2106.12930 SUPPLEMENT 1. eMethods 1.ModelDevelopmentDataset eMethods 2.ModelArchitecture eMethods 3.ModelTraining eMethods 4.ModelEvaluationUsingAutomatedMetrics eMethods 5.AblationandModelScalingEvaluation eMethods 6.ModelImplementationandUse eMethods 7 .PowerAnalysisforPeerReviewStudy eMethods 8.PeerReviewEvaluationScaleandPlatform eMethods 9.PneumothoraxPrioritizationStrategy JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 11/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026

---

<!-- Page 12 -->

eMethods 10.SecondaryStatisticalAnalyses eAppendix 1.ControlGroupRadiologistDocumentationEfficiency eAppendix 2.FactorsAssociatedWithDocumentationEfficiencyImprovement eAppendix 3.PeerReviewRadiologistInformation eAppendix 4.CumulativeLinkMixedModelOutputsforTextualQualityPeerReview eAppendix 5.EvaluationbyAutomatedMetricsofRadiographQuality eFigure 1.PeerReviewWebApplication eFigure 2.ModelPerformanceAcrossPathologySubgroups eFigure 3.DocumentationTimeChangebyRadiographSubgroup eFigure 4.PneumothoraxFlagCriteria eFigure 5.AblationStudiesandModelScalingInvestigation eFigure 6.FlowchartforPneumothorax-FlaggingStudyInclusion eTable 1.PrioritizationTextSearchExclusions eTable 2.StudyDemographicInformation eTable 3.TrainingandEvaluationSetRadiographBreakdownbyAnatomy eTable 4.TimingDataperRadiologist eTable 5.ExampleModel-GeneratedReportsandRadiologistEdits eTable 6.RegressionOutputsforMixed-EffectsModels eTable 7 .EvaluationUsingAutomatedMetrics


### eReferences


SUPPLEMENT 2.


### Data Sharing Statement


JAMA Network Open | Imaging EfficiencyandQualityofGenerativeAI–AssistedRadiographReporting JAMA Network Open.2025;8(6):e2513921.doi:10.1001/jamanetworkopen.2025.13921 (Reprinted) June 5,2025 12/12 Downloaded from jamanetwork.​com by Ali Omar on 10/​27/​2026
