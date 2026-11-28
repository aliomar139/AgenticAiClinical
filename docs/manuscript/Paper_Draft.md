# Clinical Large Language Model Agents: A Systematic Review of Tasks, Evaluation, and Deployment

## A 13-dimension taxonomy of 40 selected reports

Ali Omar, Abdallah Mestrah, Hazar Kais, and Nada Aljajieh

Lebanese University, Lebanon

Supervisor: Dr. Hussein Hazimeh

## Abstract

Clinical agents built around large language models (LLMs) can retrieve patient records, consult guidelines or call tools before returning an answer. Evaluating these systems requires knowing what the workflow contributes beyond the capabilities of the underlying model. When both change between comparison groups, a performance difference reflects the combined system. We applied a 13-dimension taxonomy to 40 selected reports from a pool of 85, linking clinical tasks and data to agent design, evaluation and deployment. Four dimensions distinguish the baseline or ablation, tests across backbone models, model hosting, and the reporting of model choice and settings. Twenty-three reports used a same-model baseline or an ablation, and 16 tested a workflow across backbones. Matched comparisons showed different results. A skill-guided myeloma agent achieved 80.1% concordance with experts versus 75.8% for full-context input with the same model. In a diagnostic benchmark, adding a critic agent reduced accuracy from 88.4% to 87.1%. Five of the ten reports describing use in clinical practice measured a safety or error outcome. These findings locate the benefit of an agent workflow in the particular components, task and outcome tested. They also show how much of the evidence about operation in clinical practice remains to be established.

Index Terms—Clinical agents, large language models, systematic literature review, taxonomy, model comparison, clinical evaluation.

## 1. Introduction

Clinical LLM agents use a language model within a workflow that can act on information before producing an output. A system may choose a tool, use an intermediate result to decide what to do next, or pass part of a task to another agent. In this review, the term covers workflows with different degrees of control. A fixed sequence of specialist roles, for example, gives the model different responsibilities from a system that decides which tool to call and when to stop. The taxonomy records how those decisions are made and where a clinician can intervene.

The distinction becomes concrete when the output enters clinical work. Moll et al. used a skill library to guide the retrieval and synthesis of longitudinal myeloma records, then assessed the agent's answers against expert consensus [1]. Loaiza-Bonilla et al. combined a knowledge graph with a multi-agent workflow that ranked oncology trials and returned reasons for potential matches [2]. The first evaluation asks how well the system reconstructs information about a patient. The second also asks whether the output can support a time-consuming screening workflow. The choice of outcome determines what readers can infer about either use.

Even within one task, a higher score can be difficult to interpret if the comparator changes both the agent design and the model. In a critical-care simulation, Ekingen and Ucdal tested GPT-5.0 with Gemini 2.0 Flash verification and compared that workflow with standalone GPT-4o and Gemini 2.0 Flash [3]. Their comparisons estimate differences between the tested configurations. A separate GPT-5.0 condition without the workflow would help distinguish the effect of the workflow from the effect of choosing GPT-5.0. The interpretation would still depend on whether the conditions used the same cases, information and scoring criteria.

### 1.1. Scope and contribution

We use a 13-dimension taxonomy to compare 40 selected reports from an 85-report pool. The reports cover diagnosis, treatment recommendation, documentation and patient support, among other clinical tasks. The first nine dimensions describe what the system is for, what information it receives, how it operates and what its evaluation measures. Four further dimensions record whether the baseline holds the backbone fixed or includes an ablation, whether the same workflow was tested across backbones, where the model ran, and whether authors documented model selection and configuration.

We use the taxonomy to examine which clinical tasks use similar agent designs, whether the outcomes change as evaluation moves closer to clinical practice, and which comparisons can distinguish workflow design from model choice. The report counts describe the selected corpus. The within-report contrasts show what particular design changes achieved on a specified task. Linking these two levels lets us describe patterns in the evidence while retaining the conditions attached to each result.

## 2. Related work

### 2.1. Clinical workflows and evaluation

Artsi et al. focused on LLM applications in real-world clinical workflows and examined their use cases, settings and outcomes [4]. Their eligibility criteria prioritised tools that had entered actual work. Shool et al. examined evaluation methods across clinical LLM research, a broader body of work that includes systems evaluated outside routine care [5]. These perspectives motivate our distinction between using real patient data and evaluating a system in clinical practice. A retrospective evaluation can use authentic records while testing an output nobody used to make a care decision.

### 2.2. Agent architectures and comparators

In a review released as a preprint, Gorenshtein et al. examined how clinical agents use tools and how they compare with standalone LLMs [6]. Their synthesis grouped systems by architecture and clinical domain and considered the number of agents and tools. Mugambiwa and Ndlovu studied multi-agent retrieval-augmented generation (RAG) for clinical decision support, including how agents divide their roles, retrieve evidence and verify outputs [7]. Their scope centres on workflows with both multiple agents and retrieval. The selected reports in our review also include single agents that use tools and workflows that rely on symbolic rules or specialised predictive models.

The comparator determines which part of a system difference can be examined. Removing a tool or replacing a workflow while keeping the model fixed addresses a different question from testing the same workflow with a different backbone. We record both forms of comparison because a paper can test one without testing the other. We also retain the individual outcome and task so the presence of a comparison is distinguishable from its result.

### 2.3. Safety, deployment and reproducibility

Prakash et al. reviewed empirical evidence for deploying healthcare agents using principles for capability, transparency and governance [8]. Their review distinguishes technical demonstrations from the evidence needed to support clinical use. We make a related distinction at the report level between safeguards authors describe and safety or error outcomes they measure. Model hosting and configuration have separate fields because knowing where the model ran gives readers different information from knowing its version or decoding settings.

The organisation of the extraction follows the approach described by Al Katat et al. [9], who linked datasets and feature extraction to methods, settings and performance measures in their review of Arabic sentiment analysis. In the clinical setting, the corresponding record starts with the task and its inputs, describes the agent workflow and model configuration, and ends with the conditions and outcomes of the evaluation. This sequence allows reports with similar methods to be compared without losing their clinical context.

Table 1 maps five clinical reviews to the evidence questions they help frame. The mapping makes the comparison explicit while leaving a full, page-level comparison of all 27 review frameworks as a separate task.

Table 1. How prior reviews inform the comparative analysis

| Review | Focus of the published review | Question carried into this analysis |
| --- | --- | --- |
| Artsi et al. [4] | LLMs used in real clinical workflows | Was the agent evaluated within care or on clinical data outside care? |
| Shool et al. [5] | What clinical LLM studies measure and how they evaluate it | How do outcomes vary by evaluation setting? |
| Gorenshtein et al. [6] | Agent architectures, tools and comparisons with standalone LLMs | Did the comparator hold the backbone fixed? |
| Mugambiwa and Ndlovu [7] | Multi-agent retrieval, agent roles, verification and adoption | Which parts of a workflow were changed in the evaluation? |
| Prakash et al. [8] | Evidence for deployment across capability, transparency and governance | Which safeguards were described, and which safety or error outcomes were measured? |

## 3. Review methodology

### 3.1. Research questions

1. **RQ1.** How are LLM-based agentic systems designed and applied across clinical tasks and workflows?
2. **RQ2.** What evidence is reported on their performance and safety, and how does this evidence vary by evaluation design and stage of clinical use?
3. **RQ3.** To what extent do reported comparisons distinguish the contribution of agentic design from the choice of backbone language model?
4. **RQ4.** What model-selection and deployment practices are reported, and what gaps remain for reproducible evaluation and clinical integration?

### 3.2. Search and eligibility

The documented search ran on 13 November 2026 in PubMed and IEEE Xplore for publications from 2023 through 2026. It combined terms for agents, LLMs and clinical applications. The recorded criteria required English-language, peer-reviewed primary research evaluating an LLM-based agent for clinical care. Evaluation had to use real clinical data or involve practising doctors or nurses. The team removed the restriction to prospective or randomised evaluations on 26 November 2026, after screening had begun.

The screening ledger lists 542 records, of which 339 came from PubMed and 203 from IEEE Xplore. After removing three duplicates, the review screened 539 records by title and 262 by abstract. It sought 237 reports and did not retrieve 104. At the recorded assessment stage, 48 of 133 reports were excluded. Twenty exclusions had a recorded eligibility reason. The other 28 were unresolved at screening closure and were closed administratively. The review retained 85 reports. Figure 1 follows the PRISMA 2020 structure and adds the subsequent selection for the comparative analysis [10].

### 3.3. Selection for comparative analysis

The analysis uses the published report as its unit. It includes 31 retained reports from an earlier 38-report selection and nine additions from the 85-report pool. To choose the nine additions, the team ranked reports on whether they contained information about data collection, adaptation, planning, tool use, human oversight and safety or privacy. Twelve more detailed extraction fields broke ties. The procedure favoured reports with more information available for coding. The other 45 reports remained in the pool outside this comparison. Table 9 in Appendix A lists the 40 selected reports.

### 3.4. Data extraction and taxonomy

We recorded one primary category per report in each dimension and kept the supporting text and source pages. Detail fields describe dataset characteristics, how clinicians supervise the system, the validation procedure and the reported results. For example, D5 identifies the main organisation of the agent workflow, while its supporting fields record what the controller does and what tools it can call. D8 classifies the types of outcomes, while the evaluation record specifies the metric, comparator and unit. A code of “Not Reported” means the extraction did not establish a qualifying description or evaluation in the source. We count reports because linkage to independent studies and cohorts remains unresolved.

Table 2 groups the 13 dimensions by the research question they inform. This map also shows the added comparison and deployment dimensions alongside the clinical-task and evaluation fields.

Table 2. Extraction dimensions and the research questions they address

| Dimensions | What the extraction records | RQ |
| --- | --- | --- |
| D1 to D3 | Clinical task and users, input data, outputs and interaction | RQ1 |
| D4 to D5 | Models and knowledge sources, agent organisation, planning and tools | RQ1 |
| D6 to D9 | Clinical use, evaluation design and data, outcomes, safety and oversight | RQ2 |
| D10 to D11 | Same-model baselines or ablations, and comparisons across backbone models | RQ3 |
| D12 to D13 | Model hosting, selection rationale and configuration | RQ4 |

D1–D9 were adapted from dimensions used in the 27 background reviews. D10–D13 were added after screening the reviews for coded aspects and checking their frequency in the selected reports. An aspect qualified for addition when no more than one background review coded it per study and it appeared in at least 20 of the 40 reports. Five earlier candidate dimensions appeared in zero to four reports and were retired. The review screen used keyword searches followed by reading matched passages; it is preliminary and does not establish novelty through a full framework mapping.

### 3.5. Synthesis

We tabulated the clinical tasks, inputs and architectures and described access to the primary evaluation data. For evidence on clinical use, we crossed the integration categories in D6 with the primary outcome and safety categories in D8 and D9. Retrospective evaluation uses previously collected data or cases. Clinician case evaluation includes case and output assessment by clinicians. Prospective silent evaluation runs a system on current cases while withholding its outputs from care. The clinical practice category records use within care, including pilot use. In reports that evaluated a system in several ways, the table uses its recorded primary category.

We crossed the baseline and ablation categories in D10 with the backbone comparisons in D11. A component ablation removes or replaces part of the tested workflow. A backbone comparison places a different LLM inside that workflow. Both tests can appear in one report, so we counted their overlap. We then checked selected results against the source PDFs to examine the task, baseline, model and scoring unit for each comparison. We chose examples to illustrate different designs and patterns of results. Their endpoints and evaluation conditions differ, so we report the values separately.

Finally, we crossed the hosting categories with the reporting of model choice and settings. This brings the review back to the clinical questions raised in the related work. The task and architecture identify the system, the setting and outcome qualify its evidence, and the comparison and configuration fields show what a reader can interpret or attempt to reproduce.

[Figure 1. Screening and selection flow](../../Agentic_AI_Clinical/Prisma.pdf)

## 4. Clinical Tasks and Agent Designs

### 4.1. Clinical applications, inputs and agent design (RQ1)

The 40 selected reports cover ten primary clinical tasks. Diagnostic reasoning and treatment recommendation accounted for nine reports each. Documentation or report quality accounted for six, patient education or support for five, and risk prediction for four. Three addressed clinical queries and calculations. The remaining four concerned trial matching, medication safety, radiotherapy planning, and workflow or imaging assistance. Figure 2 plots these counts so the size of the two largest groups can be read against the smaller task groups. The counts describe the selected comparison set, whose selection partly depended on whether design and evaluation details were available.

[Figure 2. Distribution of the 40 selected reports by primary clinical task.]

Clinical text was the sole primary input in 17 reports and appeared alongside tables in 11. Eight reports combined images with text or structured clinical data, two used structured data alone, and two paired voice with text. Access to the primary evaluation dataset was classified as restricted institutional in 24 reports, open in six, mixed in six, and credentialed in one. Three had no access classification. This matters for reproduction because rerunning an agent on a published set of vignettes requires different arrangements from rerunning it on records held by a hospital.

The architecture classification identified 13 teams with a fixed sequence of roles and 12 single agents that used tools. Seven used dynamic coordination. Four used hybrid symbolic teams, two used a single conversational agent, and two gave too little architectural detail to classify. The model and knowledge classification recorded 24 LLM workflows, 12 workflows that combined an LLM with a specialised model, and four neuro-symbolic workflows. These are separate classifications. For example, a specialist predictive model can supply an input to a fixed workflow or be available as a tool that the agent selects.

Nineteen reports were coded as producing a diagnostic or management decision. That category includes more than one kind of output and says little about how the user receives it. The trial-matching system in [2] extracts structured patient information and presents ranked candidates with supporting reasons. Its principal category records the eligibility result, while the workflow description explains what is handed to the clinician and what stays inside the system.

## 5. Evaluation and Safety Evidence

### 5.1. Performance and safety evidence by evaluation setting (RQ2)

Fifteen reports evaluated systems retrospectively, 13 used clinician case evaluation, and two ran prospective silent evaluations. Ten described use in clinical practice. The origin of the test material and the setting of the evaluation differed. Thirteen of the 15 retrospective reports used real clinical sources exclusively, as did both silent evaluations and seven of the ten clinical practice reports. Among the clinician case evaluations, four relied only on constructed cases and three mixed real and constructed sources. Across the corpus, 28 reports used real clinical sources exclusively, eight combined real and constructed sources, and four relied on clinician-evaluated constructed cases.

Table 3 cross-tabulates evaluation setting with the primary outcome family. Its purpose is to show which kinds of evidence were measured at each stage, rather than to rank the settings.

Table 3. Outcome families by evaluation setting, in reports

| Evaluation setting | Technical correctness | Human-rated and technical | Mixed technical and process | Workflow, usability or engagement |
| --- | --- | --- | --- | --- |
| Retrospective (15) | 8 | 0 | 7 | 0 |
| Clinician case evaluation (13) | 2 | 6 | 5 | 0 |
| Prospective silent (2) | 1 | 0 | 1 | 0 |
| Clinical practice (10) | 0 | 0 | 7 | 3 |

Technical correctness was the primary outcome family in eight of the 15 retrospective evaluations. All ten clinical practice reports included a process or workflow outcome in their primary classification. The oncology trial-matching report prospectively evaluated 3,804 patients and reported an F1 score of 0.82. It also reported median screening time falling from 120 minutes for manual review to about 30 minutes per patient, including clinician review of the automated results [2]. The F1 score concerns matching quality and the timed comparison concerns the work involved in screening. Trial enrolment and patient outcomes would require separate follow-up.

Table 4 separates measured safety or error outcomes from safeguards described without a qualifying measured outcome. This distinction matters when reading the clinical-practice counts below.

Table 4. Safety and oversight evidence by evaluation setting, in reports

| Evaluation setting | Safety or error measured | Safeguard described | Not Reported |
| --- | --- | --- | --- |
| Retrospective | 7 | 5 | 3 |
| Clinician case evaluation | 7 | 3 | 3 |
| Prospective silent | 1 | 0 | 1 |
| Clinical practice | 5 | 2 | 3 |
| Total | 20 | 10 | 10 |

Half the reports measured a safety or error outcome, including five of the ten clinical practice reports. Another ten described a safeguard without a qualifying measured safety or error outcome in the extraction. The measured category includes different evidence, such as structured error review and counts of adverse events. In the myeloma evaluation, the authors examined the severity of incorrect responses alongside expert concordance [1]. That helps characterise the errors observed in the evaluation. Estimating consequences during use would require observing what clinicians did with those responses.

Clinical workflow evaluations can also produce separate findings for quality and usability. In a randomised electromyography reporting trial involving 200 patients, AI-assisted and physician-only reports received similar quality scores. Clinicians gave relatively low ratings for ease of use and workload reduction [11]. In an order-set study, physicians rated 122 of 639 suggestions useful [12]. These observations explain what clinicians encountered during each evaluation and help identify what a deployment study would need to measure.

Table 5 brings the source material, primary outcome family and safety coding together by evaluation setting. In the selected reports, all ten clinical-practice evaluations had a primary outcome that included a process or workflow measure, while five measured a safety or error outcome. The rows remain report counts, not counts of independent cohorts.

Table 5. Evaluation setting, source material and outcome evidence, in reports

| Evaluation setting | Reports | Real clinical sources only | Primary outcome includes process or workflow | Safety or error measured |
| --- | ---: | ---: | ---: | ---: |
| Retrospective | 15 | 13 | 7 | 7 |
| Clinician case evaluation | 13 | 6 | 5 | 7 |
| Prospective silent | 2 | 2 | 1 | 1 |
| Clinical practice | 10 | 7 | 10 | 5 |
| Total | 40 | 28 | 23 | 20 |

## 6. Agentic Comparisons and Backbone Models

### 6.1. Agent design and the backbone model (RQ3)

Twenty-three reports included a same-model baseline or an ablation. Eight used a different or unstated model for the baseline, and nine lacked a baseline without the evaluated agent design. Sixteen ran the same workflow on several LLMs. Fifteen of these also included a same-model baseline or an ablation somewhere in the report. Table 6 shows how the two forms of comparison overlap. The cells record whether each design appeared in a report. Establishing how a workflow effect changes across backbones requires checking that the contrasts use comparable conditions and outcomes.

Table 6. Baseline design by backbone comparison, in reports

| Baseline design | Same workflow, several LLMs | Several LLMs, no workflow swap | Single LLM | Not Reported |
| --- | --- | --- | --- | --- |
| Same model or ablation | 15 | 4 | 4 | 0 |
| Different or unstated model | 0 | 6 | 0 | 2 |
| No baseline without agent design | 1 | 1 | 7 | 0 |
| Total | 16 | 11 | 11 | 2 |

The six examples in Table 7 retain their original tasks and outcomes. The oncology study measured how many expected statements the agent produced, while the radiology study evaluated how many relevant clinical findings its reports retained.

Table 7. Within-report comparisons of agent workflows

| Report and task | What the comparison changed | Reported result |
| --- | --- | --- |
| Moll et al. [1], myeloma record synthesis | Same gpt-oss-120b and record database. Skill-guided workflow versus other ways of providing evidence. | Concordance with experts was 80.1% with the agent, 75.8% with full-context input and 75.7% with iterative RAG. |
| Ferber et al. [13], oncology decisions | Standalone GPT-4 versus a tool-enabled GPT-4 configuration. | The agent produced 87.2% of expected clinical statements versus 30.3% for standalone GPT-4. |
| Li et al. [14], postoperative neurological risk | Matched single-agent and multidisciplinary agent configurations, with in-context learning examined separately. | Adding the multidisciplinary workflow alone did not significantly improve area under the ROC curve (AUC) in either cohort. |
| Zhang et al. [15], medical diagnosis | Added a critic agent to the baseline workflow. | Diagnostic accuracy was 87.1% with the critic and 88.4% without it in the reported ablation. |
| Abdaoui et al. [16], radiology reports | Compared draft, verify and refine stages with shorter versions of the workflow. | BLEU-4, a text overlap measure, rose 10.9% relative to the one-stage system. Clinical recall fell from 0.836 to 0.804. |
| Ekingen and Ucdal [3], acid-base vignettes | Compared a GPT-5.0 workflow with Gemini verification against standalone GPT-4o. | Accuracy was 91.0% for the workflow and 78.0% for GPT-4o. The study lacked a standalone GPT-5.0 arm. |

Figure 3 plots the five concordance values reported in the myeloma study on the same 469 adjudicated question pairs. The authors reported that the overall difference between the skill-guided agent and skill RAG was not statistically significant. The chart therefore describes the within-report values; it does not establish a general performance advantage.

[Figure 3. Concordance with expert answers across five workflows in the myeloma report.]

The positive contrasts differ in what they support. The oncology comparison evaluates the addition of a set of tools and workflow steps as a package [13]. The critic ablation changes one part of a workflow and estimates its effect in that benchmark [15]. In the radiology comparison, the direction of the difference depends on the metric chosen [16]. The critical-care vignette study compares entire systems with different backbones and leaves the contribution of its workflow unresolved [3]. Taken together, these examples explain why a report of improved performance needs the comparator and the exact outcome attached to it.

## 7. Deployment and Model Reporting

### 7.1. Hosting and model reporting (RQ4)

Twelve reports described local or on-premises hosting, 11 used a cloud API, two used mixed hosting and one used a web chat interface. Fourteen left hosting unspecified. Table 8 separates this information from reporting the rationale for selecting the model and the configuration used. Of the 12 reports that gave both a rationale and configuration, 11 specified hosting as well. Six reports left all three fields unspecified under the coding rules.

Table 8. Model hosting and reporting of model choice and configuration, in reports

| Hosting of evaluated model | Rationale and config | Rationale only | Config only | Neither reported |
| --- | --- | --- | --- | --- |
| Local or on-premises | 6 | 2 | 1 | 3 |
| Cloud API | 4 | 0 | 4 | 3 |
| Mixed | 1 | 0 | 1 | 0 |
| Web chat interface | 0 | 0 | 0 | 1 |
| Not Reported | 1 | 5 | 2 | 6 |
| Total | 12 | 7 | 8 | 13 |

Moll et al. described local inference, stated that institutional privacy requirements informed their choice of locally deployable models, and reported the decoding conditions for the comparison [1]. The order-set report identified GPT-4o and its Azure environment [12], while the extraction found no qualifying choice rationale or configuration details. In the on-premises diagnostic study, the authors also specified that the cloud model was a comparator [15]. Recording the host of each arm prevents the cloud baseline from being mistaken for part of the deployed workflow.

## 8. Discussion

### 8.1. Interpreting design and performance

The distinction between a fixed sequence of roles and dynamic tool selection helps explain how to evaluate a system. A fixed sequence can be tested by replacing one stage and scoring the same outputs. A workflow that chooses among tools calls for records of which tools were available, when they were used and what information was returned. Gorenshtein et al. and Mugambiwa and Ndlovu organise comparisons around architectures and tools [6, 7]. Our findings show how the comparison fields extend that description. The reader can check whether a study changed one component, changed several together or compared different backbones.

The fixed-backbone myeloma comparison measures the difference in concordance between ways of using the same clinical records [1]. The critic ablation found lower accuracy with the additional verification role [15]. In postoperative prediction, the matched comparison left uncertainty about the size and direction of the multidisciplinary workflow's contribution [14]. To estimate whether a workflow effect is consistent across models, a study can evaluate the same task with and without the component for each backbone under a common scoring protocol.

### 8.2. From evaluation to clinical use

The outcome patterns give empirical context to the distinction between evaluation and implementation emphasised by Artsi et al. and Prakash et al. [4, 8]. Retrospective evaluations in this corpus mostly address technical performance or combine technical and process measures. Evaluations in clinical practice report workflow measures, and half of that group measured a safety or error outcome. The latter count includes several kinds of measures. Evidence that a clinician rated a suggestion useful or that a reference-based match was correct answers a different question from evidence that the suggestion was acted on and improved care.

The reporting differences in Table 8 have practical consequences. A reader can identify a hosting environment without knowing the exact model version or settings. With restricted data, even a detailed implementation may require access to the original cohort or a separate dataset for replication. Reports can make these constraints explicit by identifying the data accessible to each arm, the model version and settings, the host, and the role of clinicians in approving or editing outputs. For live use, they can also define how errors were monitored and which actions followed an alert or recommendation.

### 8.3. Limitations

The 40-report selection favoured reports with information available for extraction, which can raise apparent reporting coverage relative to the full pool. At screening, 104 reports remained unretrieved and 28 unresolved records were closed administratively. Several assessment decisions relied on abstracts or had limited source locators. Independent screening and coding checks, formal risk-of-bias appraisal and cohort linkage remain pending. The current counts apply to reports in the selected corpus. Interpreting them as counts of independent evaluations would require resolving report and cohort linkage.

Some dimensions compress features that can coexist in one report. Choosing the most common D3 output code within each D1 task group reproduces the recorded D3 code for 39 of 40 reports. This is an in-sample description of the coding. It suggests that output and interaction need separate fields, with one recording what the system produces and the other recording how a person or another system uses it. Some external validation fields also require a source check to distinguish completed validation from plans for further study.

The selected comparisons illustrate how particular baselines and outcomes change interpretation. We did not extract a common effect measure across all reports or verify that the two kinds of comparison in Table 6 form a matched experiment within every report. The evidence therefore supports the report-level classification and the specific contrasts documented in Table 7.

## 9. Conclusion

The 40-report comparison found 23 same-model baselines or ablations and 16 reports that ran the same workflow on several backbones. The matched examples show that adding an agent component can improve one outcome and worsen another. Five of the ten reports describing clinical use measured a safety or error outcome. For readers deciding whether a result applies to their setting, the taxonomy connects the tested task and comparator to the measured outcome, the clinician's role and the reported model configuration.

## References

1. J. Moll et al., "Skill-guided agentic reasoning enables longitudinal synthesis of myeloma records at expert-level concordance," *npj Precis. Oncol.*, vol. 10, Art. no. 389, 2026. https://doi.org/10.1038/s41698-026-01733-2.
2. A. Loaiza-Bonilla et al., "Transforming oncology clinical trial matching through neuro-symbolic, multi-agent AI and an oncology-specific knowledge graph: A prospective evaluation in 3804 patients," *ESMO Real World Data Digit. Oncol.*, vol. 12, Art. no. 100706, 2026. https://doi.org/10.1016/j.esmorw.2026.100706.
3. E. Ekingen and M. Ucdal, "Agentic GPT-5.0 system outperforms standard large language models and human experts in critical care clinical decision-making: A simulation study," *BMC Med. Inform. Decis. Mak.*, vol. 26, Art. no. 231, 2026. https://doi.org/10.1186/s12911-026-03555-5.
4. Y. Artsi, V. Sorin, B. S. Glicksberg, P. Korfiatis, G. N. Nadkarni, and E. Klang, "Large language models in real-world clinical workflows: A systematic review of applications and implementation," *Front. Digit. Health*, vol. 7, Art. no. 1659134, 2025. https://doi.org/10.3389/fdgth.2025.1659134.
5. S. Shool, S. Adimi, R. Saboori Amleshi, E. Bitaraf, R. Golpira, and M. Tara, "A systematic review of large language model (LLM) evaluations in clinical medicine," *BMC Med. Inform. Decis. Mak.*, vol. 25, Art. no. 117, 2025. https://doi.org/10.1186/s12911-025-02954-4.
6. A. Gorenshtein, M. Omar, B. S. Glicksberg, G. N. Nadkarni, and E. Klang, "AI agents in clinical medicine: A systematic review," medRxiv preprint, Aug. 2025. https://doi.org/10.1101/2025.08.22.25334232.
7. T. Mugambiwa and B. Ndlovu, "Multi-agent retrieval augmented generation for clinical decision support: A systematic review and integrative conceptual framework," *J. Appl. Inform. Comput.*, vol. 10, no. 1, pp. 171–183, Feb. 2026. https://jurnal.polibatam.ac.id/index.php/JAIC/article/view/11900.
8. C. Prakash, A. Sisodia, and M. Lind, "A systematic review of agentic AI in healthcare: An evidence-informed seven-principle framework," *J. Comput. Theor. Appl.*, vol. 4, no. 1, Aug. 2026. https://doi.org/10.62411/jcta.16171.
9. S. Al Katat, C. Zaki, H. Hazimeh, I. El Bitar, R. Angarita, and L. Trojman, "Natural language processing for Arabic sentiment analysis: A systematic literature review," *IEEE Trans. Big Data*, vol. 10, no. 5, pp. 576–594, 2024. https://doi.org/10.1109/TBDATA.2024.3366083.
10. M. J. Page et al., "The PRISMA 2020 statement: An updated guideline for reporting systematic reviews," *BMJ*, vol. 372, Art. no. n71, 2021. https://doi.org/10.1136/bmj.n71.
11. A. Gorenshtein et al., "AI-based EMG reporting: A randomized controlled trial," *J. Neurol.*, vol. 272, Art. no. 586, 2025. https://doi.org/10.1007/s00415-025-13261-3.
12. S. Liu, S. S. Huang, A. B. McCoy, A. P. Wright, S. Horst, and A. Wright, "Optimizing order sets with a large language model–powered multiagent system," *JAMA Netw. Open*, vol. 8, no. 9, Art. no. e2533277, 2025. https://doi.org/10.1001/jamanetworkopen.2025.33277.
13. D. Ferber et al., "Development and validation of an autonomous artificial intelligence agent for clinical decision-making in oncology," *Nat. Cancer*, vol. 6, pp. 1337–1349, 2025. https://doi.org/10.1038/s43018-025-00991-6.
14. J. Li et al., "A multidisciplinary team–based large language model framework for predicting postoperative neurological complications in acute type A aortic dissection: Model development and validation study," *J. Med. Internet Res.*, vol. 28, Art. no. e91257, 2026. https://doi.org/10.2196/91257.
15. L. Zhang et al., "On-premise medical AI agents for reliable clinical decision-making," *Nat. Med.*, vol. 32, pp. 3705–3716, 2026. https://doi.org/10.1038/s41591-026-04609-x.
16. H. Abdaoui, S. Barbaria, A. Al Kuwaiti, N. Raouafi, R. Ben Salah, and H. Boussi Rahmouni, "Swin-Qwen3: A three-stage vision–language framework for automated radiology report generation with multi-agent verification," *Front. Radiol.*, vol. 6, Art. no. 1875905, 2026. https://doi.org/10.3389/fradi.2026.1875905.

## Appendix A. Selected reports

The 40 reports analysed in this review, identified by the report numbers used in the extraction workbook. DOIs, full author lists and source pages are recorded in the project registry.

Table 9. The 40 selected reports

| ID | First author, year | Title | Journal |
| --- | --- | --- | --- |
| P6 | Moll et al., 2026 | Skill-guided agentic reasoning enables longitudinal synthesis of myeloma records at expert-level concordance | npj Precis. Oncol. |
| P7 | Wu et al., 2026 | Audiologist-Guided Multimodal AI for Pure-Tone Audiometry and Tympanometry Interpretation and Reporting | J. Med. Syst. |
| P8 | Zhang et al., 2026 | CDTD-Agent: a retrieval-augmented multi-agent digital health framework for integrated diabetes care: a single-case expert-rated pilot study | Front. Digit. Health |
| P9 | Li et al., 2026 | An LLM-enhanced AI agent for rapid diagnosis of acute aortic dissection in multi-center settings | iScience |
| P10 | Shalmani et al., 2026 | CPS-Net (Collaborating Physicians in Silico Network): A Decentralized Multi-Agent Transformer Framework for Specialty-Aware Disease Prediction | J. Med. Syst. |
| P11 | Li et al., 2026 | A Multidisciplinary Team–Based Large Language Model Framework for Predicting Postoperative Neurological Complications in Acute Type A Aortic Dissection: Model Development and Validation Study | J. Med. Internet Res. |
| P12 | Shang et al., 2026 | A large language model-driven multidisciplinary AI agent system predicts delirium in emergency critically ill patients | Cell Rep. Med. |
| P13 | Abdaoui et al., 2026 | Swin-Qwen3: a three-stage vision–language framework for automated radiology report generation with multi-agent verification | Front. Radiol. |
| P14 | Zhao et al., 2026 | An autonomous multimodal AI agent for evidence-grounded ophthalmic diagnosis | Cell Rep. Med. |
| P15 | Yan et al., 2026 | A Multiagent Large Language Model Framework for Emergency Treatment Recommendation in Acute Ischemic Stroke: Development and Validation Study | J. Med. Internet Res. |
| P16 | Kini et al., 2026 | Conversational artificial intelligence for pre-procedural patient preparation: implementation, validation and patient satisfaction | npj Digit. Med. |
| P17 | Zoller et al., 2026 | Clinical decision support in hematological malignancies using a case-grounded AI agent | Nat. Med. |
| P18 | Wu et al., 2026 | Orchestrator multi-agent clinical decision support system for secondary headache diagnosis in primary care | J. Am. Med. Inform. Assoc. |
| P20 | Liévin et al., 2026 | Towards conversational artificial intelligence for disease management | Nature |
| P21 | Lee et al., 2026 | Use of AI agents to assess preoperative frailty in cancer patients | npj Digit. Surg. |
| P22 | Ucdal and Ekingen, 2026 | Performance comparison of a neuro-symbolic large language model system versus conventional AI models and human experts in cholangitis management | BMC Med. Inform. Decis. Mak. |
| P23 | Silva et al., 2026 | DR. INFO at the Point of Care: A Prospective Pilot Study of Physician-Perceived Value of an Agentic Artificial Intelligence Clinical Assistant | Cureus |
| P24 | Ekingen and Ucdal, 2026 | Agentic GPT-5.0 system outperforms standard large language models and human experts in critical care clinical decision-making: a simulation study | BMC Med. Inform. Decis. Mak. |
| P25 | Grolleau et al., 2026 | Physician-Reported Safety Outcomes of AI-Generated Hospital Course Summaries | JAMA Netw. Open |
| P26 | Loaiza-Bonilla et al., 2026 | Transforming oncology clinical trial matching through neuro-symbolic, multi-agent AI and an oncology-specific knowledge graph: a prospective evaluation in 3804 patients | ESMO Real World Data Digit. Oncol. |
| P29 | Hao et al., 2026 | UltraReporter for transforming spoken diagnostic cues into structured ultrasound reports with large language models | Sci. Rep. |
| P30 | Orkaby et al., 2026 | How do dialysis nurses and AI reason clinically? A scenario-based comparative study | BMC Nurs. |
| P31 | Ji et al., 2026 | Early diagnosis of axial spondyloarthritis in primary care using multi-agent systems | npj Digit. Med. |
| P33 | Liu et al., 2026 | EvoMDT: a self-evolving multi-agent system for structured clinical decision-making in multi-cancer | npj Digit. Med. |
| P35 | Wu et al., 2025 | ChatMyopia: An AI agent for myopia-related consultation in primary eye care settings | iScience |
| P36 | Wang and Ye, 2025 | Enhancing Large Language Models With AI Agents for Chronic Gastritis Management: Comprehensive Comparative Study | JMIR Med. Inform. |
| P37 | Gorenshtein et al., 2025 | AI-Based EMG Reporting: A Randomized Controlled Trial | J. Neurol. |
| P38 | Low et al., 2025 | Answering real-world clinical questions using large language model, retrieval-augmented generation, and agentic systems | Digit. Health |
| P41 | Lu et al., 2026 | Conversational Large Language Models for Vestibular Diagnosis in Outpatient Clinics: Prospective Multicenter Diagnostic Accuracy Study | J. Med. Internet Res. |
| P43 | Trujillo et al., 2026 | A medically grounded LLM agent–based tool to detect patient safety events in medical records | PLOS Digit. Health |
| P45 | Lv et al., 2026 | MAGR-TCM: a knowledge graph-powered multi-agent model for intelligent home health consultation and triage in TCM gynecology | Chin. Med. |
| P50 | Zhang et al., 2026 | On-premise medical AI agents for reliable clinical decision-making | Nat. Med. |
| P56 | Maniscalco et al., 2026 | Autonomous radiotherapy planning via agentic orchestration using a multimodal TPS-integrated compound AI platform | Mach. Learn. Health |
| P57 | Zeng et al., 2026 | Real-World Analysis of Organ Transplantation-Specific Agent Based on Large Language Model in Post-Transplant Self-Management During Off-Hours: A Mixed-Methods Study | Curr. Med. Sci. |
| P67 | Xu et al., 2026 | DxDirector: an agentic large language model driving the full-process clinical diagnosis | Nat. Commun. |
| P68 | Qu et al., 2026 | Cohort-Aware Agents for Individualized Lung Cancer Risk Prediction Using a Retrieval-Augmented Model Selection Framework | Proc. SPIE |
| P69 | Wu et al., 2026 | WiseMind: a knowledge-guided multi-agent framework for accurate and empathetic psychiatric diagnosis | npj Digit. Med. |
| P83 | Hu et al., 2025 | A self-correcting Agentic Graph RAG for clinical decision support in hepatology | Front. Med. |
| P92 | Liu et al., 2025 | Optimizing Order Sets With a Large Language Model–Powered Multiagent System | JAMA Netw. Open |
| P98 | Ferber et al., 2025 | Development and validation of an autonomous artificial intelligence agent for clinical decision-making in oncology | Nat. Cancer |

---

## Editorial notes outside the manuscript

The professor's folder contains bibliographic records and abstracts. The extraction sequence follows the Arabic sentiment review's available description of datasets, features, methods, settings and metrics. The publisher and repository full text were inaccessible during this pass, so the section names are an adaptation, not a transcription of its contents.

The four questions match [Research_Questions.md](Research_Questions.md). Report-level counts and scope come from [the selected registry](../research/Selected_Reports_40.csv), [the category workbook](../../Agentic_AI_Clinical/Taxonomy_By_Category.xlsx) and [the screening and selection notes](../research/Selection_40.md). PDF checks for the examples used P6 pages 1, 2 and 8, P24 pages 1 and 8, P26 pages 1 and 3, P37 pages 1 and 6, P92 pages 1 and 2, and P98 page 3. The added comparisons were checked in P11 page 1, P50 page 2, and P13 pages 7, 8 and 10. The clinical review sources and their roles in the current questions are documented in [Review_Questions_Evidence.csv](../research/Review_Questions_Evidence.csv).
