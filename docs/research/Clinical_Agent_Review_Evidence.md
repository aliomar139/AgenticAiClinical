# Background review evidence log

Initial audit completed 2026-12-04. This file records the 27 review PDFs already in the project. The collection includes systematic reviews, systematic scoping reviews, bibliometric reviews and narrative surveys. The study counts reflect each publication’s own units and eligibility rules. They cannot be summed across reviews.

The audit used each available PDF’s methods, extraction or framework, results and limitations. Page numbers are positions in the local PDF. The overlap and remaining question are our interpretation of the cited evidence. The three review sets were divided among auditors, with a synthesis pass across sets. Independent duplicate extraction and a formal review-quality appraisal were outside this pass.

Use the stable `R` IDs from the worklist. To update a review, retain its ID, add exact source locations and date the revision in the log at the end. The external checks and implications for the project are in the main audit. [Review worklist](Review_Comparison_Worklist.csv) · [Main audit](Clinical_Agent_Contribution_Audit.md).

## Review index

| ID | Review |
| --- | --- |
| [R01](#r01) | Large language models in real-world clinical workflows: a systematic review of applications and implementation |
| [R02](#r02) | Agentic AI and Multi-Agent Collaboration in Healthcare: A Comprehensive Survey of Architectures, Clinical Safety, and Future Directions |
| [R03](#r03) | Artificial Intelligence (AI) – Powered Documentation Systems in Healthcare: A Systematic Review |
| [R04](#r04) | LLM-assisted systematic review of large language models in clinical medicine |
| [R05](#r05) | Large language models for clinical artificial intelligence in healthcare a systematic review |
| [R06](#r06) | AI Agents in Clinical Medicine: A Systematic Review |
| [R07](#r07) | Clinical Implementation of Artificial Intelligence Scribes in Health Care: A Systematic Review |
| [R08](#r08) | LLMs, RAG, and agentic workflow in clinical decision support systems: bibliometric and systematic analysis |
| [R09](#r09) | Multi-Agent Retrieval Augmented Generation for Clinical Decision Support: A Systematic Review and Integrative Conceptual Framework |
| [R10](#r10) | Governing Agentic AI in Healthcare: A Systematic Review |
| [R11](#r11) | Fine-Tuning, Retrieval-Augmented Generation, and Hybrid Adaptation of Language Models for Clinical Decision-Making in Health Care: Systematic Review |
| [R12](#r12) | Large Language Models and Responsible AI in Clinical Decision Support Systems: A Systematic Literature Review |
| [R13](#r13) | A Systematic Review of Agentic AI in Healthcare: An Evidence-Informed Seven-Principle Framework |
| [R14](#r14) | A systematic review of large language model (LLM) evaluations in clinical medicine |
| [R15](#r15) | Large Language Models in Colorectal Cancer Care and Clinical Decision Support: Systematic Review |
| [R16](#r16) | Agentic AI in Healthcare: Opportunities, Challenges, and Future Directions |
| [R17](#r17) | A comprehensive survey of AI agents in healthcare |
| [R18](#r18) | LLM-Based Multi-Agent Systems for Clinical Workflows: A Survey of AI Hospitals |
| [R19](#r19) | Clinical decision support using large language models in otolaryngology: a systematic review |
| [R20](#r20) | Large language model integrations in cancer decision-making: a systematic review and meta-analysis |
| [R21](#r21) | Clinical and Surgical Applications of Large Language Models: A Systematic Review |
| [R22](#r22) | Comparing Diagnostic Accuracy of Clinical Professionals and Large Language Models: Systematic Review and Meta-Analysis |
| [R23](#r23) | Bias in Large Language Models Across Clinical Applications: A Systematic Review |
| [R24](#r24) | Accuracy of Large Language Models When Answering Clinical Research Questions: Systematic Review and Network Meta-Analysis |
| [R25](#r25) | Evaluating large language models and agents in healthcare: key challenges in clinical applications |
| [R26](#r26) | Optimizing the Use of AI Agents in Electronic Health Record Workflows in Healthcare: Clinical Integration and Human Factors Review |
| [R27](#r27) | Implementing Large Language Models in Health Care: Clinician-Focused Review With Interactive Guideline |

## R01

**Large language models in real-world clinical workflows: a systematic review of applications and implementation**

- **Review method.** PRISMA systematic review, PROSPERO CRD420251030069, two independent reviewers with adjudication, and PROBAST. Descriptive synthesis because outcomes and designs differed.
- **Search and eligibility.** MEDLINE, Google Scholar, Scopus and Web of Science from January 2015 to April 2025, plus related-article and reference searches. Empirical English-language work using LLMs in deployed clinical workflows. Benchmarks and simulations without actual clinical use were outside scope.
- **Included material.** Four deployed primary studies published March 2024 to March 2025. Medication information extraction, patient education, mental-health intake, and clinician messaging. Units vary across clinicians, patients, documents, and messages.
- **What they extracted.** Tables 1 and 2 give setting, study design, model and training, sample and evaluation units, comparator or instrument, and observed accuracy, efficiency, use, experience or patient outcomes. Table 3 separates observed from inferred implementation challenges. Table 4 proposes metrics spanning performance, clinical impact, workflow, adoption, safety, and oversight.
- **What they found.** One medication workflow had an 80.7% transcription-time reduction but accuracy differed for free text and structured forms (77.13% vs 98.72%). Repeated questions fell from 14.4% to 3.2% in one education workflow. The inbox study included 197 clinicians, 162 analyzed, with 20% mean draft utilization and no significant inbox-time change despite lower perceived task load. The review determined that results varied by role, task, setting and design.
- **Overlap with this project.** Explicitly states that outcomes depend on implementation choices as much as on model family. Empirically juxtaposes use, task-load, time, accuracy, and clinical outcomes. Already identifies mixed denominators and recommends standardized denominators, selective deferral, override appropriateness, adverse events or near misses per 1,000, and postdeployment incident monitoring. A proposal to measure any of these alone duplicates prior work.
- **Question left for this project.** The four-study publication-level synthesis neither reconstructs eligible-to-attempted-to-reviewed-to-final case flows nor tests which workflow contrasts remain interpretable when model, inputs, population, evaluation and comparator are held constant. A corpus-wide extraction estimating the prevalence and consequences of those evidentiary constraints would extend the review only if it demonstrates them with primary-source cases and counts.
- **Source locations.** PDF p. 2, Methods and eligibility. PDF pp. 3–4, PRISMA and appraisal figures. PDF p. 5, Tables 1–2. PDF p. 6, Table 3. PDF pp. 7–8, future strategies and Table 4.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Large_language_models_in_real_world_clinical_workflows.pdf) · [Publication](https://doi.org/10.3389/fdgth.2025.1659134).

## R02

**Agentic AI and Multi-Agent Collaboration in Healthcare: A Comprehensive Survey of Architectures, Clinical Safety, and Future Directions**

- **Review method.** Biswas et al., Future Internet, 2026. PRISMA-guided qualitative architecture and clinical-safety survey. Primary screening by the first author, with review of ambiguous cases and a subset. The iterative taxonomy had no formal multireviewer annotation or agreement measurement.
- **Search and eligibility.** 24 December 2025–3 February 2026 across IEEE Xplore, PubMed, Google Scholar, ACM Digital Library, Springer, Elsevier, preprint servers and ResearchGate. English-language journal articles, conference papers and detailed preprints, 2018–2026. Excluded editorials, opinions and non-technical or outside-healthcare work.
- **Included material.** Approximately 743 records found, 52 removed as duplicates, 691 screened, 307 assessed in full and 100 included in qualitative synthesis. The 100 papers include narrative reviews and surveys, background technical papers and examples of implemented agentic systems. The text describing its Tables 3–4 refers to excluded literature, so the adjacent 65% and 80% descriptions should not be treated as estimates for the included empirical corpus.
- **What they extracted.** Tables 3–4 classify examples by clinical risk, evaluation method, deployment status and study type. Table 5 adds autonomy, architecture, tools, memory, RAG, human oversight and safeguards. The authors propose six autonomy levels, tabulate differences between illustrative single and multi-agent families, survey applications and discuss clinical error propagation, escalation, human authorization, auditing, latency and costs.
- **What they found.** The authors link potential value to information integration, decomposition, and cooperation, with reported error cascades and coordination burden as trade-offs. The quantitative examples, including observations about team size, are illustrative results cited from primary papers. Long-horizon reliability and transition from assistance to action remain open.
- **Overlap with this project.** Substantial for a broad autonomy hierarchy, single versus multi-agent classification, clinical risk × deployment status, safeguard catalog, clinical-error propagation discussion and research agenda. The article also explains why architecture, clinical grounding and operational context matter.
- **Question left for this project.** The survey does not present a dataset of arm-linked comparisons with case/metric/benchmark held fixed or code whether identified interruptions, corrections, consequences, or costs were actually observed on the same arm. A project could produce those records. Ranking architecture families from these survey tables would overstate the evidence.
- **Source locations.** PDF pp. 6–8, Fig. 3 and Table 2 (eligibility, flow, source/study mix). pp. 8–11, Tables 3–5 (risk, evaluation, deployment and components). pp. 13–17, autonomy levels and Table 6 (single vs multi-agent). pp. 22–30 (safety, audit, costs and limitations)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Agentic_AI_and_Multi_Agent_Collaboration_in_Healthcare.pdf) · [Publication](https://doi.org/10.3390/fi18080391).

## R03

**Artificial Intelligence (AI) – Powered Documentation Systems in Healthcare: A Systematic Review**

- **Review method.** PRISMA systematic review of clinical documentation generation, with two independent screening reviewers, PICOSS eligibility and MMAT critical appraisal.
- **Search and eligibility.** PubMed, Embase and Cochrane Library searched on 8 August 2024. English primary peer-reviewed clinical documentation generation by healthcare professionals using any AI technology, requiring quality, efficiency, usability or stakeholder opinion. Data-extraction-only systems were excluded and a comparator was optional.
- **Included material.** Eleven included studies, 52 full texts. The PRISMA figure and database subtotal give 3,696 initial records, while the narrative gives 3,969. The final inclusion count agrees. Mixed documentation systems and study designs, with no agentic criterion.
- **What they extracted.** Technology and specialty, document type, quality rubric, comparator, hallucinations and omissions, elapsed time in different arms, usability and stakeholder opinion. The study-level quality and errors table is separate from timing and usability tables, and each names source studies.
- **What they found.** Six of nine quality studies met or exceeded traditional standards, with three of those six failing to screen for hallucinations. Baker had better overall note-quality scores yet four of 11 notes contained fictitious material and ChatGPT was slower than dictation (69.8 vs 43.7 seconds) while faster than typing (96.8 seconds). Kernberg averaged 23.6 errors per clinical case, 86% omissions. Five studies supplied efficiency evidence.
- **Overlap with this project.** Empirically examines concurrent quality, fabricated content and workload. Its own tables already expose comparator-dependent efficiency and tension between global quality and specific errors. Broad claims that ratings can hide hallucinations or that efficiency is comparator dependent have direct precedent.
- **Question left for this project.** Potential incremental work is an auditable cross-task count of direction reversals for the same verified study arms, or paired pre/post-human-review case outcomes with safe units and denominators. A list of disconnected examples spanning notes, tools and baselines would reproduce its limitations.
- **Source locations.** PDF pp. 2–3, search Table 1, PICOSS Table 2 and PRISMA Fig. 1. PDF p. 4, included-study Table 3 and narrative count. PDF p. 5, quality and hallucination Table 4. PDF p. 6, timing Table 5, usability Table 6 and stakeholder Table 7. PDF p. 7, MMAT and Discussion.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Artificial_Intelligence_AI_Powered_Documentation_Systems_in_Healthcare.pdf) · [Publication](https://doi.org/10.1007/s10916-025-02157-4).

## R04

**LLM-assisted systematic review of large language models in clinical medicine**

- **Review method.** Large-scale GPT-5-assisted systematic review with human validation of automated inclusion and tiering, manually checked proposed Tier S trials, and Bayesian adjustment for classification. Predominantly abstract-level meta-research.
- **Search and eligibility.** PubMed, Embase and Scopus, 1 January 2022 to 6 September 2025, for peer-reviewed empirical evaluation of LLMs in clinical medicine. Tiers distinguish prospective randomized workflow studies, real clinical data, simulated settings, and structured/exam-style recall.
- **Included material.** 12,894 deduplicated records screened, 4,609 GPT-5-included records, 500 screened by humans and 250 human-validated for tier accuracy. Of 21 automated Tier S candidates, 19 were confirmed. Estimated 1,048 Tier S/I, 1,857 Tier II and 1,704 Tier III within the included pool. The 1,046 outcome-known human-comparator articles are a separate subset.
- **What they extracted.** Study tier, task, specialty, model and provider, sample size where stated, comparator/evaluator category and training level, and whether the outcome detected from abstracts favored the model, the human or was mixed. Tests associations with realism, task type, and comparator expertise.
- **What they found.** There were 345 LLM wins, 675 losses and 26 mixed outcomes among 1,046 studies with detected comparison outcomes. Better relative performances were concentrated in tasks closer to structured knowledge retrieval, with declines in more subjective and realistic clinical tasks and against more highly trained comparators. Almost a third of abstracts omit sample size, and at least about one quarter used samples under 30.
- **Overlap with this project.** Direct empirical precedent for the scarcity of workflow-level evidence, maturity tiers, contextual moderators of headline performance, and attention to comparator type and expertise. It explicitly notes that specific prompting and RAG were not separately analyzed.
- **Question left for this project.** The review does not recover specific full-text, same-case experimental arms and their available information, workflow change, reference standard, or source-paired clinical and operational outcomes. A matched-contrast audit offers a different unit and can test attribution, whereas new tiers or counts of deployment alone offer limited novelty.
- **Source locations.** PDF pp. 1–3, abstract, tiering and Figs. 1–3. PDF pp. 3–5, Fig. 4, human comparisons and sample sizes. PDF p. 6, limitations of separating augmentation strategies. PDF pp. 9–10, search, automated inclusion and tiering, human validation and Bayesian methods.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/LLM_assisted_systematic_review_of_large_language_models.pdf) · [Publication](https://doi.org/10.1038/s41591-026-04229-5).

## R05

**Large language models for clinical artificial intelligence in healthcare a systematic review**

- **Review method.** PRISMA systematic review of medical LLM and multimodal LLM clinical evidence, with dual screening and custom five-domain risk of bias and domain-level evidence grading.
- **Search and eligibility.** PubMed, IEEE Xplore, ACM Digital Library, Scopus, SpringerLink, ScienceDirect, arXiv and medRxiv from 1 January 2020 through 30 September 2025. English articles reporting quantitative medical/healthcare evaluations of LLMs or multimodal LLMs. There is no requirement for an agentic component.
- **Included material.** 246 initial records, 70 duplicates, 176 screened, 110 full texts and 90 included. Table 5 gives 18 low, 65 moderate and 7 high risk of bias. Figure 5 has an unrevised draft-caption phrase, so use the final counts in Table 5 and the matching text on p. 18.
- **What they extracted.** Structured synthesis across clinical AI domains with data modalities, model families, validation context, tasks, datasets, metrics, evaluation type, and evidence grades. Compares prompt learning, RAG and multi-agent workflows by benefits, limitations and applications. Reviews automatic, human and AI evaluation and proposes standardized benchmark/reporting fields.
- **What they found.** Supports variation in validation maturity by domain, grades multi-agent evidence C+ (largely internal or simulated), and discusses planner–retriever–verifier systems plus coordination, error propagation, overhead, traceability and governance. Its main comparison table summarizes trade-offs between technique families rather than making pooled causal estimates.
- **Overlap with this project.** Architectural taxonomy, distinctions between prompting/RAG/multi-agent designs, grounding and orchestration failure modes, evidence maturity and the need for safety stress tests already appear. Simply organizing agents by role or contrasting claimed method advantages does not clear this review.
- **Question left for this project.** A defendable extension would trace claimed workflow advantages to explicit, matched control arms and code which designed safeguards are empirically tested and with what outcomes. Coverage of clinically meaningful failure, safety or burden must be assessed at an identifiable study/arm or observed event level to go beyond its technique synthesis.
- **Source locations.** PDF pp. 12–14, §§4.2–4.5 and PRISMA Fig. 4. PDF pp. 18–19, Tables 5–9 and domain grading. PDF pp. 20–21, §5.7 and Table 10. PDF pp. 21–22, §5.8 evaluation paradigms. PDF pp. 24–25 and 27, future directions and reporting.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Large_language_models_for_clinical_artificial_intelligence_in.pdf) · [Publication](https://doi.org/10.1007/s44163-025-00784-x).

## R06

**AI Agents in Clinical Medicine: A Systematic Review**

- **Review method.** Gorenshtein, Omar et al., August 2025 medRxiv version. Registered systematic review (PROSPERO CRD420251120318) using independent review and a modified QUADAS-2 appraisal. Descriptive medians and narrative stratification rather than meta-analysis.
- **Search and eligibility.** PubMed, Web of Science and Scopus, 1 October 2022–5 August 2025, with backward and forward citation checking. English-language peer-reviewed implementations with clinically relevant tasks, agentic execution beyond a single pass and comparative quantitative evidence, with notable preprints discussed outside formal synthesis.
- **Included material.** 6,023 deduplicated records, 254 full texts and 20 included 2024–25 studies. Patient data and clinically relevant QA, evidence synthesis, genomics and other biomedical evaluation tasks are included. The mix is broader than clinical workflow deployment.
- **What they extracted.** Clinical domain and sample, backbone, tool count/types, number of agents, architecture, frameworks, coordination strategy, comparator, metric, improvement, tool attribution and real-world/physician review markers. Stratifies by single-agent tool use, multi-agent without tools and combined systems. Figure 1a shows base-to-agent changes for five backbones from source configurations and Figure 1b shows differences between agentic backbones within five primary-study examples. Appraisal covers patient/data selection, index test, reference standard and flow/timing.
- **What they found.** The authors report median +36% over base LLMs with a +3.5%–+76% range and +53.0% median for single-agent tool calling, with pronounced domain and outcome differences. Tool access could explain some gains independently of agent orchestration. Results did not consistently favor any backbone, weaker originals could have more headroom, and tool invocation varied with model and task. Figure 1 illustrates that backbone differences range from small to large across settings, with different outcomes across examples.
- **Overlap with this project.** Direct empirical precedent for workflow gains, comparing backbone performance inside agent systems, studying base-to-agent performance by backbone, tool versus scaffold attribution, effects of architecture complexity, and crude study-level performance synthesis. Updating its counts or moving these comparisons into a new table would overlap directly.
- **Question left for this project.** A stronger remaining contribution is a prespecified arm-level extraction that checks identical evaluation cases, endpoint, model version, and tools/resource access, explicitly grades comparator strength, and distinguishes same-model workflow contrasts from same-workflow model contrasts and complete model-by-workflow comparisons. It should report eligible denominators, discordant results and near-misses rather than pooling heterogeneous scores. The review's Fig. 1 makes this a tighter extension, not a first comparison. Clinical applicability and selection bias remain constraints on its median results.
- **Source locations.** PDF pp. 6–10 (strategy, criteria, extraction, modified QUADAS-2 and flow). pp. 12–15 (architecture, tool attribution, and backbone analysis). pp. 20–22 (discussion and limitations). pp. 32–34, Table 2 (comparison/outcome fields). pp. 37–38, Fig. 1a–b (backbone comparisons)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/AI_Agents_in_Clinical_Medicine_A_Systematic_Review.pdf) · [Publication](https://doi.org/10.1101/2025.08.22.25334232) · [Supporting source 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12407621/).

## R07

**Clinical Implementation of Artificial Intelligence Scribes in Health Care: A Systematic Review**

- **Review method.** PRISMA systematic review of deployed ambient clinical AI scribes, descriptive synthesis against eight nominal-group-selected domains, and Newcastle–Ottawa quality appraisal.
- **Search and eligibility.** Embase, Embase Classic, Ovid MEDLINE, manual NEJM AI and bibliography searches, 1 January 2021 to 16 December 2024. Ambient speech recognition plus natural-language processing in delivery of care, with human-hybrid tools eligible. Standalone chatbots, pure technical development and simulated or anticipated use were excluded.
- **Included material.** 346 references, 27 full texts, 12 eligible reports of 11 implementations in the body and Figure 1. The abstract counts 11 and most implementation percentages use that denominator. All US. Appraisal counts at study/report level were four high, five moderate and three low.
- **What they extracted.** Deployment details, engagement, note quality and errors, objective efficiency (EHR time, outside-hours time, time writing notes and note length), self-reported workflow, clinician experience and wellbeing, patient experience, business metrics and equity. Explicitly labels human-hybrid scribes, EHR integration, reporting of versions, and use relative to encounters.
- **What they found.** Nine of 10 reported improvements in at least one efficiency measure and seven of 10 favorable wellbeing or burnout effects. Two of 11 implementations used human review before note release. Objective and self-reported efficiency were kept separate. Haberle’s note-efficiency measures improved even though the fraction of outside-hours EHR use rose relative to controls. Three studies assessed patient experience and none evaluated equity empirically.
- **Overlap with this project.** Clinical documentation reviews already distinguish perceived savings from EHR-recorded clocks, describe clinician/hybrid editing, give several use denominators, and show that different operational clocks can point in opposite directions. A workflow-labor audit needs to add an attributable measurement rather than relabeling these results.
- **Question left for this project.** The contribution could measure whether active clinician review, vendor correction, failed generation and fallback are all included in the same arm’s end-to-end cost, then count how many estimates support only a partial clock. The review has separate endpoint columns, without a reconciled actor-by-stage labor denominator.
- **Source locations.** PDF pp. 2–3, methods and PRISMA Fig. 1. PDF p. 4, eight domains in Table 1. PDF pp. 5–7, technology, engagement and performance. PDF p. 8, objective efficiency Table 5. PDF pp. 9–10, subjective efficiency and wellbeing in Tables 6–7. PDF pp. 11–12, experience, equity and interpretation.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Clinical_Implementation_of_Artificial_Intelligence_Scribes_in_Health.pdf) · [Publication](https://doi.org/10.1055/a-2597-2017).

## R08

**LLMs, RAG, and agentic workflow in clinical decision support systems: bibliometric and systematic analysis**

- **Review method.** Kara and Karcioglu, Neural Computing and Applications, 2026. PRISMA systematic screening plus bibliometric mapping and descriptive architectural comparisons.
- **Search and eligibility.** Web of Science Core Collection, English articles and reviews from 2024 through 2025. Broad coverage of CDSS-relevant standalone LLM, RAG, agentic workflows and hybrids, excluding traditional methods without material relevance to those approaches.
- **Included material.** 799 initial bibliographic records, 229 after language, document type and date filters, and 60 studies included in detailed review. Figure 1 reports zero duplicates and 169 exclusions at the relevance stage. The 60 are CDSS publications across all architecture families, not 60 agentic empirical studies.
- **What they extracted.** Bibliometric geography, affiliations, sources and keyword networks. Content analysis codes primary inference architecture and hybrids, LLM families, data sources, evaluation metrics and results. Table 5 logs selected study objectives, preprocessing, algorithms, architecture, evaluation, outcomes and conclusions.
- **What they found.** In this sample, the authors explain distinct roles for standalone models, retrieval grounding and agent coordination, report accuracy-heavy evaluation and heterogeneous datasets, and interpret hybrid benefits descriptively for multistep decision support. They explicitly argue orchestration, domain customization and knowledge integration can matter more than scale. The demonstrated percentages and case examples are distributed across different papers, datasets and metrics.
- **Overlap with this project.** Direct precedent for a standalone LLM → RAG → agentic workflow series, comparing model size and workflow, and discussing complex task advantage. A typology or thematic comparison cannot substantiate a novel empirical claim here.
- **Question left for this project.** The paper does not build arm-level eligible pairs by holding cohort, endpoint and relevant controls fixed. A focused synthesis can test which claimed incremental gains persist with prompted, retrieved or tool-matched baselines, and which papers supply comparable clinical omissions, attempted cases or operating costs. The single-index search and broad mixed publication pool constrain scope.
- **Source locations.** PDF pp. 4–6 and Fig. 1 (search, selection and architecture categories). pp. 11–15, Figs. 9–13 (architecture, model, metric and data summaries). pp. 16–23, Table 5 (comparative literature overview). pp. 24–27 (comparative claims, translation and conclusion)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/LLMs_RAG_and_agentic_workflow_in_clinical_decision.pdf) · [Publication](https://doi.org/10.1007/s00521-026-12279-6).

## R09

**Multi-Agent Retrieval Augmented Generation for Clinical Decision Support: A Systematic Review and Integrative Conceptual Framework**

- **Review method.** Mugambiwa and Ndlovu, Journal of Applied Informatics and Computing, 2026. PRISMA systematic review with two independent CASP appraisals (reported Cohen’s κ 0.83), descriptive comparison, thematic analysis and an integrative design/adoption framework.
- **Search and eligibility.** PubMed, IEEE Xplore and ScienceDirect, January 2020–September 2025, English peer-reviewed work. RQs cover clinical contexts/comparators, explainability and clinician trust, measurable gains in outcomes such as accuracy, recall and latency, and low-resource adoption. Methods exclude single-agent systems, but the included table contains examples described only as RAG retriever and LLM with no separable coordinating agents.
- **Included material.** 191 title/abstract records, no duplicates, 156 excluded, 35 full texts assessed and 12 included. The per-database counts printed on PDF p. 2 sum to 201, so rely on the repeated PRISMA total 191 with this caveat. Twelve is the review's reported study count, not an independently verified count of active multi-agent implementations.
- **What they extracted.** Domain, audience, source/dataset, retrieval, agent roles, algorithms, evaluation and reported deployment factors. Themes include explainability, opportunities, healthcare integration, trust, and computational overhead. Synthesized retriever, reasoner, verifier and safety roles, then linked them to the Technology Acceptance Model and Diffusion of Innovations.
- **What they found.** Small, mostly simulation-based, diverse studies provide examples of accuracy and clinical-relevance gains. Dependence on source and retrieval quality, need for validation, and operating and governance burdens recur. Claimed improvements in RQ3 use illustrative examples. As reported, the available evidence limited inference on deployment performance and low-resource settings.
- **Overlap with this project.** Direct precedent for asking how multi-agent RAG differs from single-agent or traditional CDS, evaluating accuracy/recall/latency, and discussing verification/safety roles and operational adoption. The four roles are proposed design requirements, not measurements that real workflows carry them out correctly.
- **Question left for this project.** A narrow contribution could empirically separate fixed retrieval from adaptive retrieval/verification or document failures and burdens on paired RAG-capable arms. The review did not present common pair criteria, per-arm effect extraction, or a cross-study count of observed gate triggers, false blocks or clinical consequences.
- **Source locations.** PDF pp. 2–3 (definitions, RQs, CASP, selection, Fig. 1 and first Table II row). pp. 3–7, Tables II–VI (evidence matrix, opportunities and datasets). pp. 9–11 (RQ3, Fig. 5, role-to-evidence mapping, adoption and limitations)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Multi_Agent_Retrieval_Augmented_Generation_for_Clinical_Decision.pdf) · [Publication](https://jurnal.polibatam.ac.id/index.php/JAIC/article/view/11900).

## R10

**Governing Agentic AI in Healthcare: A Systematic Review**

- **Review method.** Muqoddam et al., F1000Research v1, 5 October 2026, marked awaiting peer review in the local audited version. PRISMA and SPIDER, locked but unregistered protocol, independent screening with source-based adjudication and second-reviewer verification of extracted values (not parallel extraction). Custom eight-domain appraisal and open extraction data.
- **Search and eligibility.** OpenAlex, PubMed/MEDLINE, Scopus and IEEE Xplore, searched 8 September 2026. Focus on systems with clinical data, records or indicators and at least three of adaptive multistep reasoning, runtime planning, tool calling and autonomous clinical action. Some frameworks at the boundary required adjudication due to ambiguity about fixed versus adaptive behavior.
- **Included material.** 3,664 records identified, 1,793 independently screened after duplicates and document filters, 89 full texts sought, 81 assessed and 52 included (34 peer-reviewed and 18 preprints). Sensitivity analysis compared 37 unanimous inclusions and 15 adjudicated inclusions. The full-text binary inclusion boundary had pre-adjudication κ about 0.277.
- **What they extracted.** Twenty-four architecture, clinical performance/safety, safeguard and accountability fields. Eight appraisal domains include implementation reporting, representativeness, failure reporting, human oversight documentation, decision-process inspectability, baseline comparison, evaluation validity and leakage prevention. Reviewed primary-study examples include process failures despite gains, record-identity failures, error propagation, human oversight, substantive traceability and thresholds.
- **What they found.** Field reporting averages fell from architecture 95.8% to clinical performance and safety 77.7%, safeguards 61.5% and accountability 27.6%. Baseline comparison met the appraisal rubric in 36/52, clear independence of evaluation data in 13/52, and leakage controls in 9/39 applicable. Adverse events or failure analyses were reported in 47/52 (a reporting field), while 44/52 passed the separate failure-reporting appraisal. Human override was reported in 40/52, fail-safe protocols 25/52 and escalation threshold 24/52. Workflow impact was reported in 26/52. A frailty example illustrates that gain and residual clinical risk coexist. The review explicitly distinguishes documentation from implementation or safe deployment.
- **Overlap with this project.** Direct quantitative precedent for weak comparator, independent-evaluation and leakage reporting, as well as oversight, workflow impact, error cascades, escalation, and safety reporting. Also directly discusses process failures (false consensus, identity misbinding and uncorrected upstream errors) and accuracy that improved yet remained unsafe. A generic claim to discover any of these gaps would overlap.
- **Question left for this project.** Study-level reporting, appraisal and illustrative case narratives are different from a linked per-arm or per-event map. A viable extension could measure what paired effects survive controlled comparison, or trace which documented failures changed decisions, where a gate acted and what remained unmeasured, as long as it names the added unit of evidence and denominator. Mere counts of safeguards, leakage or failures duplicate this evidence and an updated period alone weakens the claim.
- **Source locations.** PDF pp. 7–11, Tables 2–6 (protocol, screening and classification). p. 12, Tables 8–10 (field rates, appraisal, sensitivity). pp. 15–19 (adjudication, extraction/verification and PRISMA). pp. 22–26 (independence, failure cases, override, escalation and appraisal interpretation). pp. 31–35 (limitations, evidence strength and source data)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Governing_Agentic_AI_in_Healthcare_A_Systematic_Review.pdf) · [Publication](https://doi.org/10.12688/f1000research.190729.1) · [Supporting source 1](https://doi.org/10.5281/zenodo.22698983).

## R11

**Fine-Tuning, Retrieval-Augmented Generation, and Hybrid Adaptation of Language Models for Clinical Decision-Making in Health Care: Systematic Review**

- **Review method.** PRISMA systematic review, PROSPERO CRD420261308522, Covidence screening and extraction, PROBAST+AI, and descriptive synthesis grouped by adaptation family.
- **Search and eligibility.** PubMed/MEDLINE, Scopus and Web of Science, January 2018–May 2026. Evaluated transformer LMs with fine-tuning/parameter-efficient adaptation, RAG or hybrids applied to clinical decisions, risk, diagnosis or triage. No requirement for multiagent orchestration. Excludes technical intraoperative execution and unadapted-only studies.
- **Included material.** 1,890 records, 73 full texts and 35 included studies. Seven fine-tuning, 17 RAG and 11 hybrid. Twenty-two in silico, eight retrospective EHR model development, four prospective proof of concept and one multisite retrospective.
- **What they extracted.** Clinical task, model architecture/openness/scale, benchmark and input modality, supervised or parameter-efficient adaptation details, retrieval corpus, embeddings and vector database, prompting, decisional performance and comparators, validation and explainability/safety reporting. Research objectives explicitly ask how design choices, data layout and model scale moderate performance gains relative to nonadapted or alternative comparators.
- **What they found.** For the same acute coronary syndrome guideline, DeepSeek R1 improved from 78.9% to 94.7% and GPT-4o from 71.1% to 92.1%. In a MIMIC-IV study, standalone Claude 3.5 Sonnet beat its RAG counterpart. A search change reversed a 7.1% reported Llama-3-8B accuracy drop. A seven-model endocarditis analysis and other positive/negative cases are narrated. PROBAST+AI found 25/35 high risk, 9/35 unclear and 1/35 low.
- **Overlap with this project.** This is the closest direct precedent for the proposed generic model-versus-workflow contribution. It asks that question, extracts design details, and actually reports same-source model-specific gains, reversals, retrieval noise and task/metric differences. A generic conclusion that workflow matters, a table of RAG models, or handpicked matched examples is already covered.
- **Question left for this project.** Any retained attribution angle should track decisions beyond adaptation, code which contrasts isolate orchestration versus changing access to additional information, and enumerate which arms are interpretable as architecture effects. The incremental output would be a source-addressable audit with explicit cointerventions, matched cohorts and endpoints, including where no isolated attribution can be made.
- **Source locations.** PDF pp. 3–4, objectives, eligibility, extraction and PROBAST+AI, with supplements S1 and S3 referenced. PDF p. 5, Fig. 1 and strategy counts. PDF pp. 6–8, strategy-by-task synthesis and controlled examples. PDF pp. 8–9, validation, safety, risk of bias and reporting gaps.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Fine_Tuning_Retrieval_Augmented_Generation_and_Hybrid_Adaptation.pdf) · [Publication](https://doi.org/10.2196/104092).

## R12

**Large Language Models and Responsible AI in Clinical Decision Support Systems: A Systematic Literature Review**

- **Review method.** Kitchenham-style systematic review with two independent screening reviewers, PRISMA-style flow, and pragmatic exploratory/moderate/higher-maturity classification by study design, data realism and validation context.
- **Search and eligibility.** Scopus, ACM Digital Library, IEEE Xplore and PubMed/PubMed Central, eligible publication dates 1 January 2017 through 31 December 2024. English peer-reviewed empirical clinical decision support involving generative AI/language techniques and at least one Responsible AI principle, with explicit ETL and unstructured-data searches.
- **Included material.** 1,207 search records, 1,106 screened, 78 full texts and 36 included. The 36 studies comprise six exploratory, 23 moderate and seven higher-maturity records. Four were captured through the unstructured data/ETL terms.
- **What they extracted.** Purpose, tools and models, data handling, evaluation method, target population and main findings. Table 2 catalogs technologies, Table 3 details metrics, comparator, explainability and audience for each study, and Table 4 maps each study to two Responsible/Trustworthy AI frameworks, including human agency, safety, robustness, fairness and accountability.
- **What they found.** Responsible AI framework counts were transparency 31, fairness 3 and accountability 3. In the Trustworthy AI framework transparency was coded for 30 and human agency for 29, with fairness and privacy/data governance each coded for two. Discusses clinicians as final decision makers, use of explainability and human oversight, and relative scarcity of direct fairness and governance evidence.
- **Overlap with this project.** This review already performs study-level coding of human oversight and governance, links study design and clinical maturity, and includes clinical benchmarks and comparators. A count of papers mentioning oversight, fairness, accountability or transparency adds little in that form.
- **Question left for this project.** A narrower empirical extension is to separate specifically described oversight, authority to intervene, observed interventions, and adjudicated downstream outcomes as a sequence of evidence. Distinguish a named human evaluator from a clinician who can actually redirect a workflow and verify each transition with the primary report.
- **Source locations.** PDF pp. 5–8, §§2.1–3, search and maturity classification, PRISMA-style Fig. 1. PDF pp. 10–11, Table 2 technology inventory. PDF pp. 14–16, Table 3 study-level comparison and evaluation. PDF pp. 17–20, §3.4, Table 4 and §3.5. PDF pp. 22–24, Discussion and conclusion. PDF page count includes publisher cover. Printed page number is generally one less.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Large_Language_Models_and_Responsible_AI_in_Clinical.pdf) · [Publication](https://doi.org/10.1080/10447318.2026.2690095).

## R13

**A Systematic Review of Agentic AI in Healthcare: An Evidence-Informed Seven-Principle Framework**

- **Review method.** Prakash, Sisodia and Lind, Journal of Computing Theories and Applications, June 2026 online / August issue. PRISMA-informed, fixed protocol without prospective registration, PICOS and five-criterion quality rubric informed by MMAT/CASP. No independent duplicate extraction/appraisal/principle coding with formal reliability analysis.
- **Search and eligibility.** PubMed/MEDLINE, IEEE Xplore, Scopus, Web of Science, ACM Digital Library, and supplementary Google Scholar, 15–16 April 2026 with citation tracking. Peer-reviewed empirical evidence January 2025–April 2026 spanning clinical decision support, ICU/patient monitoring and administration.
- **Included material.** 496 records found (40 from citation searches), 53 duplicates, 443 unique records screened and 25 included. One eligible paper was a taxonomy-oriented coding study, excluded in a reported sensitivity analysis. The paper uses both clinical primary studies and framework/method validation.
- **What they extracted.** Autonomy, planning/reasoning, tools/orchestration, transparency, collaboration, human oversight and safety/compliance, based on explicitly evaluated principles. Coded study design, context and outcome types, analyzed co-occurrences, and appraised quality and maturity. Capability and governance were deliberately separated as different kinds of deployability evidence.
- **What they found.** 78 principle codes across 25 papers. Autonomy 17/25, planning/tools/transparency each 11/25, collaboration 10/25, human oversight 8/25 and safety/compliance 6/25. Of 25 studies, 18 were laboratory/benchmark or synthetic, five used retrospective real data, one was deployment-adjacent and one actively deployed per the narrative (Table 11 duplicates the deployment-adjacent label). No primary healthcare implementation evaluated all seven principles. No reported demographic-stratified performance.
- **Overlap with this project.** Direct empirical precedent for maturity, lab-versus-live evidence, safeguards and oversight evaluation coverage, principle co-occurrence and technical capability versus clinical readiness. Reporting five of seven principles or another cross-tab of settings is incremental unless tied to a measurable inference.
- **Question left for this project.** The study codes what was evaluated and where, but does not reproduce within-study changes by component/comparator or quantify divergence between process, output and observed effect in the same arm. An analysis linking claims and paired evidence or distinguishing simulated, retrospective, and live action with explicit event evidence could go deeper than the existing readiness scheme.
- **Source locations.** PDF pp. 4–9, Tables 2–6 and Fig. 1 (sources, PICOS, quality appraisal, extraction). p. 15, Tables 9–10 (principle frequency/co-occurrence). p. 17, Table 11 and narrative (evaluation contexts and deployment). pp. 18–21, Tables 12–14 (study/architecture/evidence outcome matrices). p. 26 (limitations and implications)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/A_Systematic_Review_of_Agentic_AI_in_Healthcare.pdf) · [Publication](https://doi.org/10.62411/jcta.16171).

## R14

**A systematic review of large language model (LLM) evaluations in clinical medicine**

- **Review method.** Broad systematic review of clinical LLM evaluation practices using predefined characterization questions, two reviewers and adjudication, with quantitative tabulation by language, evaluator type and educational or clinical objective.
- **Search and eligibility.** PubMed, Scopus, Web of Science, arXiv and IEEE Xplore searched on 15 January 2025. Original clinical-medicine evaluations with a stated parameter. The search did not impose year or language limits. Reviews, editorials, conference papers, papers without evaluation parameters and studies of excluded architectures such as multimodal models were outside eligibility.
- **Included material.** 25,156 records retrieved, 761 articles with full extraction. Separate counting units include 1,534 model evaluation instances, 781 specialty instances, 976 target-audience instances, and 2,239 mentions of evaluation parameters.
- **What they extracted.** Model version, specialization, architectural type, clinical context/task, language, educational or examination setting, target audience, human versus nonhuman evaluator, gold standard, rubric, and metric. Groups studies by language, evaluator type, and target objective to identify differences in evaluation patterns.
- **What they found.** General-domain LLMs constituted 1,435/1,534 evaluation instances (93.55%). Accuracy appeared in 419 of 2,239 metric-usage instances and safety was uncommon. The 21.78% figure shown for accuracy applies to the English-language grouping. Their categories and denominators differ from counts of articles, and accuracy was not used as a uniform clinical outcome across articles.
- **Overlap with this project.** Explicit precedent for inventorying evaluation metrics, gold-standard heterogeneity, evaluator distinction, model documentation, and neglect of safety and equity. An SLR that ranks the frequency of metrics or notes that an accuracy figure lacks clinical context would cover much of the same material.
- **Question left for this project.** The inventory does not ask whether changing evaluator or metric alters the ordering of exact paired arms, or whether the headline claim remains supported at a stricter clinical endpoint. Thus a dual-metric claim audit must show each arm pair, direction and source, with a denominator of cases where the comparison is possible.
- **Source locations.** PDF pp. 2–3, eligibility and Table 1 extraction questions. PDF pp. 3–4, Fig. 1 and model instances. PDF pp. 6–7, metric counts and Fig. 2. PDF pp. 8–9, discussion and limitations. Supplementary Table S2 referenced for extracted study-level records.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/A_systematic_review_of_large_language_model_LLM.pdf) · [Publication](https://doi.org/10.1186/s12911-025-02954-4).

## R15

**Large Language Models in Colorectal Cancer Care and Clinical Decision Support: Systematic Review**

Tian et al. (2026).

- **Review method.** PRISMA 2020 systematic review and structured synthesis without meta-analysis (SWiM). Two independent reviewers and design-appropriate QUADAS-2, PROBAST and ROBINS-I appraisal.
- **Search and eligibility.** PubMed, Embase, Web of Science, Scopus, CINAHL and Cochrane Library from inception through April 1, 2026. English peer-reviewed original clinical colorectal cancer research with an extractable quantitative or qualitative endpoint. Comparators were optional. Education, standardized tests and patient-facing chatbots without clinical implications were excluded.
- **Included material.** 37 studies included from 8,880 search records. Design appraisal covered 2 prediction studies, 18 diagnostic-accuracy studies and 17 nonrandomized intervention studies. Overall risk of bias: 10 low, 14 moderate, 7 unclear and 6 high/serious.
- **What they extracted.** Study design, country, data setting and sample, LLM type and version, clinical scenario, data modality, prompting, outputs and performance metrics. Final clinical purpose determines the classification when work spans several steps. Appraisal is organized by evaluation design and reports item-level concerns.
- **What they found.** Reported utility in structured extraction and support tasks alongside variable diagnosis and treatment results. Confounding, selection and assessor blinding affected interpretability. The authors report no prospective multicentre validation in their included evidence and heterogeneous endpoints and designs. Quantitative pooling was not undertaken.
- **Overlap with this project.** Clinical task, model, input/output, prompting and metric maps already exist here, including targeted discussion of prompt design and context-specific performance. A novel clinical-opportunity inventory or an unqualified workflow-versus-model claim would overlap.
- **Question left for this project.** Tables catalogue configurations and end results at study level. They do not tabulate matched workflow contrasts, document which informational or operational affordance changed between arms, or trace changes in specific failure endpoints across studies. A project result needs those linked observations from its own agent corpus.
- **Source locations.** PDF pp. 3–4 Table 1, eligibility, extraction and risk-of-bias methods. P. 5 Fig. 1 and main characteristics. Pp. 5–8 Tables 2–3 study characteristics, prompts, metrics. Pp. 8–9 Fig. 2 risk-of-bias distribution. Pp. 10–12 results, relevance and limitations.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Large_Language_Models_in_Colorectal_Cancer_Care_and.pdf) · [Publication](https://www.jmir.org/2026/1/e89862).

## R16

**Agentic AI in Healthcare: Opportunities, Challenges, and Future Directions**

- **Review method.** Gridach et al., ACM Computing Surveys, June 2026. Narrative technical survey centered on system execution, clinical roles and evaluation.
- **Search and eligibility.** Illustrative single and multi-agent healthcare studies, EHR interfaces, triage, question answering and diagnosis, with relevant general architecture/safety works. No reproducible search dates, database query, eligibility flow or formal risk-of-bias process provided.
- **Included material.** Selected works across several tables and worked examples. The paper does not provide a formal included-study denominator. Counts in individual comparisons use specific systems or setups.
- **What they extracted.** Orchestration, memory, coordination, communication, tools, system roles and modes of human control. Contrasts safety strategies by early/mid/late stage, thresholds and approximate experimental scale. Provides benchmark catalog and families of task, operational, oversight and security/privacy measures. Discusses selected API, agent-count and cost results.
- **What they found.** Model and coordination choices, error propagation, interoperability and auditability all affect practical use. It recommends task adherence, human oversight, operational metrics and transition from synthetic or exam-like evaluation to workflow-aware evaluation, with illustrative cases rather than a reported corpus-wide effect.
- **Overlap with this project.** Established coverage of coordination patterns, system roles, cost and timings, completion or adherence metrics, guardrails and intervention stage. Covers the difference between output accuracy and fulfillment of a controlled clinical task.
- **Question left for this project.** The useful empirical extension is to code actual matched completion, error recovery, review time or escalation events from source comparisons. An inventory of metrics or safety mechanisms is already covered. Cost is a defensible joint outcome only where numerator, denominator, tooling, workflow and endpoint permit a source-level comparison.
- **Source locations.** PDF p. 6, Table 1 (technical frameworks). pp. 9–10, Tables 2–3 (clinical roles, safety and scale). pp. 13–16 (architecture/cost examples and oversight). pp. 18–19, Tables 5–6 (benchmarks and metrics). pp. 20–22 (challenges and research directions)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Agentic_AI_in_Healthcare_Opportunities_Challenges_and_Future.pdf) · [Publication](https://doi.org/10.1145/3809164).

## R17

**A comprehensive survey of AI agents in healthcare**

- **Review method.** Xu et al., Journal of Biomedical Informatics, July 2026. PRISMA-guided systematic mapping and multilabel taxonomy across agents' technical and application lifecycle. Seven annotators piloted ten studies and every subsequent label had primary/secondary review.
- **Search and eligibility.** 21 October 2025 across Google Scholar, PubMed, ACM Digital Library, IEEE Xplore and ACL Anthology, including preprints. At least one agentic characteristic such as iterative control, dynamic tool use, memory or multi-agent coordination, beyond a single-pass system. Covers healthcare stakeholders including researchers, educators and administrators as well as patient care.
- **Included material.** 1,106 records, 682 articles after preliminary filtering and deduplication, and 223 final studies. Two reviewers screened, assessed full texts and adjudicated, with 85% agreement reported on the overlapping subset before adjudication.
- **What they extracted.** Perception modalities, capabilities, stakeholder and tasks, system components, agent interaction, benchmarks and LLM-as-judge. Evaluation table organizes application domains by risk, evaluation types, clinician involvement, governance/safety metrics and documented failures. Translational evaluation settings coded at study level. Discusses accuracy, resource trade-offs, latency, and reproducibility.
- **What they found.** Evaluation was primarily pre-deployment. Reports 103 benchmark, 38 simulation, 30 retrospective clinical data, six pilot and six prospective evaluations in the translational analysis. Empirical cost-aware comparisons with non-agent baselines remain sparse. Evidence suggests potential context-dependent trade-offs where marginal gains may demand substantial added cost or delay. The survey classifies and cites examples without pooling quantitative effects.
- **Overlap with this project.** Direct precedent for a large-systematic evaluation/deployment map, classification of safety and failure types, cost-adjusted comparisons, and need for stronger baselines, authentic task settings and reproducibility.
- **Question left for this project.** A closer synthesis could report paired arm effects and counterexamples for studies with identical tasks, inputs and endpoints. For eligible pairs, link the same reported score to execution, attempt count, harm or cost and grade missing pairing conditions. Neither a clinical-evidence ladder nor a list of desired evaluation metrics alone fills a new gap here.
- **Source locations.** PDF pp. 4–6 (inclusion, search, selection, annotation). pp. 26–31 (evaluation, cost-aware baselines and evaluation maturity). p. 34 (limitations and reproducibility). pp. 55–56, Figs. 2–3 (scope/flow). pp. 64–65, Tables 6–7 (evaluations, failures, clinician role and setting)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/A_Comprehensive_Survey_of_AI_Agents_in_Healthcare.pdf) · [Publication](https://doi.org/10.1016/j.jbi.2026.105045) · [Supporting source 1](https://github.com/AgenticHealthAI/Awesome-AI-Agents-for-Healthcare).

## R18

**LLM-Based Multi-Agent Systems for Clinical Workflows: A Survey of AI Hospitals**

- **Review method.** Yao and Yu, ACL 2026. Workflow-level narrative survey and proposed governance/evaluation framework. The unit of analysis is the case state transition, with roles, evidence, control and handoffs.
- **Search and eligibility.** Diagnosis, triage, consultation, discharge, mental health and EHR-linked decision support. Prioritizes major NLP/ML venues and selected medical journals/preprints. AI-hospital example eligibility centers on multi-agent roles, shared case state, evidence-grounded tools, safety gates and longitudinal traces. No reproducible dated systematic search or flow.
- **Included material.** Illustrative multi-agent workflow and related baseline systems, with a triage-to-discharge sequence and applications tabulated. No common inclusion denominator or study-level risk-of-bias appraisal.
- **What they extracted.** Workflow roles, handoffs, case memory, evidence reuse, tools, reasoning, control and escalation. Four layers of metrics (safety, processes, outcomes, operations), instrumented logs, audited evidence, handoff completeness, appropriateness of escalation, latency/token costs and human effort. IRL1–6 defines progression through simulation, replay and prospective gates. Covers common missing-state and accountability failures and a single/multi-agent comparison checklist.
- **What they found.** Handoffs, action ownership, escalation and evidence can fail even where terminal accuracy is high. The paper provides concrete measures and promotion gates, describing thresholds as templates to calibrate locally rather than validated constants. Its qualitative system examples demonstrate need for workflow-level comparability and documentation, with selective scope.
- **Overlap with this project.** Direct precedent for the literal workflow-level framing and proposed minimum logging. It names missing or incorrect handoff information, inappropriate escalation, operational overhead, and process/terminal metrics. A new checklist, readiness hierarchy or hypothetical handoff analysis would substantially duplicate its contribution.
- **Question left for this project.** A review could retrospectively implement the framework with a transparent study-by-stage or event-level dataset: which studies report concrete observed action, whose authorization occurred and when, what evidence survived a handoff, whether the outcome changed, and whether this is measured versus described. Such verification is stricter than simply noting the presence of oversight and should keep simulation, replay and live care explicit. It requires enough instances to support more than a repeat of the framework.
- **Source locations.** PDF pp. 1–5 (unit, eligibility, taxonomy and task settings). pp. 6–7, Tables 2–3 (four-layer metrics and trace instrumentation). p. 8, Table 4 (readiness and promotion gates). p. 9, Table 5 (failure modes and mitigations). p. 10 (selection and limitations). pp. 16–17, Appendix Tables 6–9 (fair comparison and design trade-offs)

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/LLM_Based_Multi_Agent_Systems_for_Clinical_Workflows.pdf) · [Publication](https://aclanthology.org/2026.acl-long.2123/).

## R19

**Clinical decision support using large language models in otolaryngology: a systematic review**

Filali Ansary and Lechien (2025).

- **Review method.** PRISMA/PICOTS systematic review of real otolaryngology cases with an adapted MINORS methodological instrument.
- **Search and eligibility.** PubMed/MEDLINE, Cochrane Library, Embase and reference checking. Real otolaryngology cases with at least five reported cases, English, French or Spanish. The methods say January 2020–February 2024 but state preprints were considered despite the peer-review criterion, and the discussion describes the evidence as of March 2025. Included references cite 2025 publications. Treat the printed February 2024 cutoff as inconsistent.
- **Included material.** 17 cross-sectional publications and 734 patients after the review's allowance for potential overlapping cohorts. The abstract starts from 285 eligible publications and the results describe 1,132 identified records. The imaging study with unspecified patient count was not treated as a separate known patient denominator.
- **What they extracted.** Real-case subspecialty, numbers, basic demographics, model and input type, primary and differential diagnosis, additional examinations and treatments. The modified MINORS tracks original versus re-generated prompts and independent expert judgement. Fifteen reports used an expert panel.
- **What they found.** The abstract reports primary diagnosis accuracy of 45.7%–80.2%. this is not a minimum–maximum across all studies and model versions, as Table 2 contains wider ranges. Table 4 gives appropriate additional tests at 10%–29% and variable treatment recommendations. One reviewed comparison describes 26% image-only accuracy versus 93.3% with contextual information for oncological lesions. The authors discuss same-cohort overlap and substantial clinical and evaluation differences.
- **Overlap with this project.** Prior extraction of model/version, inputs, evaluator setup and multiple clinical decision endpoints, plus direct discussion that workflow-like input context can affect results. The paper provides substance beyond model rankings.
- **Question left for this project.** The review is constrained to otolaryngology and mostly stand-alone candidate outputs. It does not synthesize fixed-model, fixed-case comparisons of agentic workflow components across studies, or distinguish unavailable/declined output from an attempted output that was wrong at the relevant stage.
- **Source locations.** PDF p. 1 abstract and numbered outcomes. Pp. 2–3 PICOTS, date wording, search and modified MINORS. P. 4 Fig. 1 search flow. Pp. 5–6 Table 1 study/model descriptions, p. 7 Tables 2–4 outcomes and quality, pp. 8–9 discussion and cutoff inconsistency.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Clinical_decision_support_using_large_language_models_in.pdf) · [Publication](https://doi.org/10.1007/s00405-025-09504-8).

## R20

**Large language model integrations in cancer decision-making: a systematic review and meta-analysis**

- **Review method.** Systematic review with OSF and PROSPERO registration, independent Covidence screening, structured coding, MMAT and quantitative meta-analysis of a subset.
- **Search and eligibility.** PubMed, Scopus, Web of Science and ACM Digital Library. Methods report the search initiated in March 2024 and Discussion gives 15 May 2024 as the search close. Eligible English peer-reviewed (journal or proceedings) empirical LLM chatbots for cancer decision support. The included reports vary in direct involvement of clinicians and patients.
- **Included material.** 7,018 initial records, 2,324 deduplicated, 190 full texts, 56 included and 19 meta-analyzed. Of 56 studies, 24 were patient-centered, 32 clinician-centered and 55 used ChatGPT. Decision-task categories can overlap.
- **What they extracted.** Design, decision target, cancer, model, data and evaluation type, evaluator/grader specialty, number and demographics of clinicians and patient/end users, prompts, IRB and limitations. Categorizes 15 reported evaluation constructs, and separates pooled general accuracy, diagnosis and treatment planning.
- **What they found.** 39/56 did not report professional participant numbers and 11/56 did not report cancer-patient participant numbers. General pooled accuracy across 19 eligible studies was 76.2% (95% CI 71.6–80.8, I² 67.2%). Reported treatment-planning mean was 75.5%, with I² 92.7%, and diagnosis 67.4%, with I² 96.1%. The audit calls for harm monitoring and better real-world datasets and viewpoints. Figure 5 labels appear reversed in its caption relative to treatment/diagnosis order in the narrative, so preserve outcome labels from the numeric narrative on p. 5.
- **Overlap with this project.** Previously tabulates which humans evaluated oncology LLM outputs, actual participation counts, evaluation families, prompt use and task heterogeneity, supported by a study-level appendix/table. It also quantifies differences by clinical decision type, so generic human-role, missing-denominator or performance-by-task ideas overlap.
- **Question left for this project.** The analysis does not reconcile eligibility, model output, clinician intervention and final workflow disposition within a shared population, or code the comparison using matched inputs and evidence references. A dedicated audit can distinguish grading an archived answer, actual authority to act, and outcomes contingent on that action across specialties.
- **Source locations.** PDF pp. 2–3, Fig. 1 study flow, Fig. 2 clinical targets and Fig. 3 participant categories. PDF pp. 4–5, Fig. 4 metric construct map and Fig. 5 meta-analysis. PDF pp. 6–7, risk/limitations and Table 1. PDF pp. 8–11, Table 2 study-level extraction. PDF pp. 11–12, search, eligibility, screening, extraction and MMAT.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Large_language_model_integrations_in_cancer_decision_making.pdf) · [Publication](https://doi.org/10.1038/s41746-025-01824-7).

## R21

**Clinical and Surgical Applications of Large Language Models: A Systematic Review**

Pressman et al. (2024).

- **Review method.** Qualitative PRISMA systematic review focused on physician-facing applications. Unregistered protocol. This review intentionally reports breadth and allows overlaps between included review and original papers.
- **Search and eligibility.** CINAHL, Embase, Google Scholar (first 100 results), PubMed, Scopus and Web of Science on September 14, 2023, for post-2018 English peer-reviewed articles. Excluded education, patient-only use, nonphysician-related fields and research use outside clinical/surgical practice. Letters required an original contribution or data.
- **Included material.** 34 articles from 333 results, all 34 from 2023. Breakdown: 14 original research, 7 systematic reviews, 8 nonsystematic reviews, 4 letters and 1 interview.
- **What they extracted.** Author, specialty, study design, objective, applications, limitations or concerns and conclusions. Figures map routine clinical and surgical LLM uses.
- **What they found.** Summarizes diagnosis, differential reasoning, triage, treatment guidance, clinicians' information needs and administrative roles. Surgical applications include planning, records/report generation and intraoperative assistance. Describes accuracy variability, hallucinations, coverage, privacy and bias, with heavy early dependence on ChatGPT.
- **Overlap with this project.** There is already broad coverage of clinical and surgical purpose, examples of output measurement and the use of LLMs as physician aids. A table of agent tasks would be an update or specialization of existing work.
- **Question left for this project.** Mixed source types and paired literature overlap limit independence. There is no cross-study comparison of equivalent models receiving the same inputs, tools or budget, and no common success or operational burden measure calculated across configurations. These are empirical directions but require observations in primary studies.
- **Source locations.** PDF p. 1 abstract and count, p. 3 search and eligibility, p. 4 Fig. 2 and design breakdown. Pp. 5–13 Table 1 evidence extraction. P. 15 Fig. 3 clinical applications and p. 17 Fig. 4 surgical applications.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Clinical_and_Surgical_Applications_of_Large_Language_Models.pdf) · [Publication](https://doi.org/10.3390/jcm13113041).

## R22

**Comparing Diagnostic Accuracy of Clinical Professionals and Large Language Models: Systematic Review and Meta-Analysis**

Shan et al. (2025).

- **Review method.** PRISMA-DTA systematic review with quantitative synthesis for primary diagnostic accuracy, PROBAST risk-of-bias and applicability checks and specialty/sensitivity analyses.
- **Search and eligibility.** CNKI, VIP, SinoMed, PubMed, Web of Science, Embase and CINAHL from January 1, 2017 onward. Original peer-reviewed English or Chinese cross-sectional or cohort studies with direct comparisons of independent diagnosis by LLMs of known size/configuration and clinical professionals, and enough data.
- **Included material.** 30 studies with 19 LLMs and 4,762 cases. Eighteen studies provided usable estimates for the primary diagnosis meta-analysis.
- **What they extracted.** Study characteristics, clinical specialty, kinds of clinical evidence, clinicians and models, diagnostic endpoint. Table 2 explicitly includes access mode, date accessed/version, parameter settings and retrieval-augmented generation. Table 3 distinguishes primary-diagnosis accuracy, top-k diagnosis, scored assessments, triage, F1 and AUC.
- **What they found.** Clinical professionals generally outperformed LLMs in the pooled 18 studies. The authors report P<.05 and I²=77%, which sensitivity checks did not materially reduce. Reduced heterogeneity in an ophthalmology subgroup still favored clinicians. Varied specialties, case format, endpoint and comparator experience limit interpretation.
- **Overlap with this project.** Direct quantitative human comparison, distinctions among diagnostic endpoints and version/date/configuration/RAG fields already exist. A proposed novelty based on being the first to record these fields does not hold against Table 2.
- **Question left for this project.** Participant and system information do not establish an otherwise identical workflow contrast. Meta-analysis compares independent human and LLM diagnoses. It does not isolate the effect of workflow tools from access to evidence, what happened to unsuccessful attempts, or the added value of clinician review after the system's output.
- **Source locations.** PDF pp. 2–3 design, eligibility, extraction and study selection. P. 6 Table 2 access/version/parameters/RAG. Pp. 7–8 Table 3 endpoints. P. 8 Fig. 2 meta-analysis and heterogeneity. Pp. 9–10 discussion and limitations.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Comparing_Diagnostic_Accuracy_of_Clinical_Professionals_and_Large.pdf) · [Publication](https://medinform.jmir.org/2025/1/e64963).

## R23

**Bias in Large Language Models Across Clinical Applications: A Systematic Review**

Suenghataiphorn et al. (2025 arXiv v1).

- **Review method.** Protocol-registered systematic review of bias in clinical LLM applications with narrative classification and ROBINS-I. Audited text is the arXiv version in the project.
- **Search and eligibility.** PubMed/MEDLINE, OVID, Embase and reference checks through January 27, 2025. English full texts evaluating bias in clinical LLM use, including comparisons among models or versus a reference. Excludes accuracy-only, technical-only, nonclinical or insufficiently reported assessments and non-eligible article types.
- **Included material.** 38 included studies, 1,065 initially identified database results and 45 full texts assessed.
- **What they extracted.** LLM, clinical task, evaluated groups or attributes, task examples and number, bias source, bias manifestation, evaluation/statistical methods, findings and risk of bias. Manifestation distinguishes allocative harm, representational harm and performance disparities. Table 1 contains source-level cases and results. Fig. 2 visualizes sources crossed with manifestations.
- **What they found.** Bias varied with task and attribute. Race/ethnicity and sex/gender recur, with examples by age, language and disability. Differential diagnostics/treatment, generated stereotypes, under-representation and disparate output quality are documented. Simulated tasks and frequent GPT evaluation limit the clinical generalization.
- **Overlap with this project.** A broad fairness or safety taxonomy with harm exemplars is already covered, including granular source-by-manifestation extraction and subgroup comparison methods.
- **Question left for this project.** An empirical extension would require primary-study protected-group denominators or matched re-runs within a fixed agent component comparison, or bias reporting stratified by stages compared with scores. Coverage is unestablished in the local corpus and should be measured before promising a fairness effect synthesis.
- **Source locations.** PDF pp. 5–7 search, eligibility and extraction. Pp. 8–13 findings and limitations. P. 14 Fig. 1 selection, p. 15 Fig. 2 heatmap, pp. 16–25 Table 1 study extraction, p. 26 Table 2 ROBINS-I. P. 27 supplemental search strings.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Bias_in_large_language_models_across_clinical_applications.pdf) · [Publication](https://arxiv.org/abs/2504.02917).

## R24

**Accuracy of Large Language Models When Answering Clinical Research Questions: Systematic Review and Network Meta-Analysis**

Wang et al. (2025).

- **Review method.** PROSPERO CRD42024558245. Systematic review and Bayesian network meta-analysis with SUCRA rankings, subgroup analyses and Newcastle–Ottawa Scale appraisal.
- **Search and eligibility.** PubMed, Embase, Web of Science and Scopus through October 14, 2024, with no language restrictions. Clinical question comparisons needed multiple named LLM versions and separable accuracy data. Studies on image-containing questions and studies accessing LLMs through APIs were excluded.
- **Included material.** 168 articles. Newcastle–Ottawa Scale: 40 low and 128 moderate risk of bias. The top-1 diagnosis network used 19 studies, 1,266 cases and 12 LLMs. The open-ended question network used 34 studies, 2,026 questions and 14 LLMs.
- **What they extracted.** Model/version, question class and source, sample sizes, correct answers and outcomes. Separate networks for objective and open-ended questions, top-1, top-3 and top-5 diagnosis, and triage/classification.
- **What they found.** Model and comparator ranks varied by endpoint. ChatGPT-4o ranked highest on objective questions, ChatGPT-4 on open-ended questions, humans for top-1/top-3 diagnosis, Claude 3 Opus for top-5, and Gemini for triage. Ranking probabilities do not establish statistically clear differences between all direct pairs. Some open-ended pairwise comparisons were inconclusive.
- **Overlap with this project.** Model-level comparative accuracy, changing rankings across endpoints, contextual task differences and concern over data diversity are already synthesized quantitatively. A broad claim that model choice alone does not generalize is not new.
- **Question left for this project.** Networks evaluate model-system outcomes. They do not use the set of directly observed same-backbone agent workflow contrasts as the unit, nor test if extra evidence, tools, calls, or human checks explain those differences. Those conditions must be coded alongside observed effects for this project.
- **Source locations.** PDF pp. 1–3 search, eligibility and statistical methods. P. 4 Fig. 1 and inclusion, pp. 5–8 Figs. 2–5 and Table 1 networks/ranks, pp. 8–10 detailed endpoints, outcome sensitivity and limitations.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Accuracy_of_Large_Language_Models_When_Answering_Clinical.pdf) · [Publication](https://www.jmir.org/2025/1/e64486).

## R25

**Evaluating large language models and agents in healthcare: key challenges in clinical applications**

Chen et al. (2025).

- **Review method.** Structured literature review with an agent-aware evaluation framework. Review blends medical LLM and agent evaluations and uses examples to develop framework recommendations.
- **Search and eligibility.** PubMed, Google Scholar and Web of Science for peer-reviewed journals/conferences January 1, 2023 to November 13, 2024, then February 25, 2025 update, including 5 additional eligible peer-reviewed studies and 4 relevant preprints. The paper reports excluding work with no statistical validation or under 20 samples.
- **Included material.** 256 studies across the broader LLM and agent review, not 256 primary agent evaluations.
- **What they extracted.** Datasets, inputs, task formats, metric/reporting examples and open-text, image and agent-specific evaluation dimensions. Four increasing autonomy levels distinguish RAG-only, tool use, planning, and high autonomy. Fig. 6 breaks down agent-specific tool use, reasoning and workflow execution.
- **What they found.** The proposed agent assessment explicitly covers tool suitability, sequence, efficiency/redundancy and reasoning. Workflow simulation evaluates task decomposition, successful completion and ability to handle unsolvable cases. Authors also address evidence in simulated versus real scenarios and alignment with clinical requirements.
- **Overlap with this project.** Agent-specific evaluation frameworks, tool-use metrics, autonomy strata, safety, output completeness and evolution from answer scoring to workflow-level assessment are direct prior art.
- **Question left for this project.** The framework does not publish an end-to-end ledger of observed present/absent outcomes at each workflow stage and comparable denominators across real primary-agent arms, or a quantitative contrast synthesis that holds the backbone fixed and tests information and resource parity. Existing framework criteria can support these empirical tests.
- **Source locations.** PDF p. 2 Methods, count and Fig. 1. pp. 3–6 Figs. 2–4 data/tasks. pp. 7–9 Fig. 5 and agent autonomy. p. 9 Fig. 6 and agent-specific evaluation examples. p. 10 Fig. 7 deployment and validation issues.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Evaluating_large_language_models_and_agents_in_healthcare.pdf) · [Publication](https://doi.org/10.1016/j.imed.2025.03.002).

## R26

**Optimizing the Use of AI Agents in Electronic Health Record Workflows in Healthcare: Clinical Integration and Human Factors Review**

Kaur and Blanford (2026).

- **Review method.** PRISMA 2020-guided review of human factors and clinical integration for EHR agents, with mixed real and simulated evaluation designs and a proposed human factors framework.
- **Search and eligibility.** PubMed/MEDLINE, Embase, IEEE Xplore and Scopus, plus hand-searched citations. English peer-reviewed clinician-facing inpatient/outpatient EHR implementations with human-centered outcomes. Excluded standalone systems, algorithmic outcomes with no usability assessment, editorials and trade studies. The methods section does not state a search cutoff.
- **Included material.** Fig. 2 explicitly reports 120 records, 100 screened, 30 full texts and 10 included studies.
- **What they extracted.** Clinical setting, EHR and integration modality, AI agent type, study design, primary/secondary endpoints, usability (e.g. SUS), cognitive load (e.g. NASA-TLX), error reports and workflow/time measures when available. Tables distinguish ambient documentation, copilots and chatbots. compare legacy and new workflow. and report headline timing.
- **What they found.** Table 3 and the abstract report approximate reductions of 75% in documentation time, 60% in administrative time and up to 70% in after-hours time. The timing rows do not link estimates to individual included-study denominators or give pooling uncertainty. Work shifted from entry to downstream verification and auditing. Proposed responses are visual provenance, progressive disclosure and attestation interlocks. Discussion states verification can negate gains and notes guidance for incomplete or conflicting inputs is lacking.
- **Overlap with this project.** Directly addresses operational productivity versus downstream verification burden, provenance/interface design, errors, clinician handoff, autonomy within the EHR and realistic care integration. A claim that earlier reviews missed these issues is false.
- **Question left for this project.** A narrower, measurable addition would track whether primary evaluations timed complete cycles with mandatory review and subsequent correction/approval rather than pre-review generation, with auditable case/event denominators and setting. Possible when matching comparative timings exist. If coverage is low, report what was measured and which steps were excluded without estimating net clinical time.
- **Source locations.** PDF pp. 1–2 abstract/eligibility/extraction. P. 3 Fig. 2 and Table 1. P. 4 Tables 2–3 workflow and approximate times. Pp. 5–6 patterns, implementation constraints and Fig. 3 human verification/governance. P. 6 verification fatigue/full review and incomplete data. Figure 2 publisher PDF https://aicm.elmerpub.com/aicm/article/download/35/46#page=3.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Optimizing_the_Use_of_AI_Agents_in_Electronic.pdf) · [Publication](https://doi.org/10.14740/aicm35).

## R27

**Implementing Large Language Models in Health Care: Clinician-Focused Review With Interactive Guideline**

Li et al. (2025).

- **Review method.** Clinician-oriented literature review plus interactive selector. Study-level statements about the best-performing model were used to tally relative frequency across tasks.
- **Search and eligibility.** English studies from January 1, 2022 to March 31, 2025 in PubMed, ScienceDirect, Scopus and IEEE, with purposive arXiv searches to capture innovative multimodal LLMs. Excluded nonresearch/nonclinical articles and journals below selected citation thresholds.
- **Included material.** 270 included studies from 15,699 records. Authors record 330 LLMs (including variants) across 56 subtasks and 24 studies with reported negative outcomes.
- **What they extracted.** Five clinical workflow stages, tasks and subtasks, LLM names, model sizes/version variants, use frequency, frequency of being judged best within a study, model modalities, input-output combinations, access method, memory/GPU/compute resources, costs, and selected negative results.
- **What they found.** Identifies proof-of-concept use cases by task, an interactive selector and quantitative maps of use and reported winners. Only several noncommercial multimodal LLMs demonstrated relatively broad task applicability in this corpus. Counts of study-reported winners are context-specific and do not support a common comparison across evaluation designs.
- **Overlap with this project.** A clinical workflow classification that connects use case with model versions, inputs/outputs, modality, access, deployment resources and reported outcomes is prior art. There is also explicit prior evidence on frequency of negative reports.
- **Question left for this project.** The selector and winner frequency do not report an equal-information best-baseline contrast, recover model-specific end-workflow successes, track the cost/time of retries or downstream edits, or measure transfer between experimental and real clinical settings. New work should restrict claims to rigorously coded counts and primary study contrasts.
- **Source locations.** PDF pp. 3–4 Table 1 and Fig. 1 search/extraction/selector. p. 5 Fig. 2 workflow/HIS. p. 6 Fig. 3 included-study flow and negative count. pp. 7–11 Figs. 4–8 task/model, winners, I/O/access and compute/cost/modality. pp. 12–13 limits of the data and winner frequency.

[Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Implementing_Large_Language_Models_in_Health_Care_Clinician.pdf) · [Publication](https://www.jmir.org/2025/1/e71916).

## Revision log

| Date | Change |
| --- | --- |
| 2026-12-04 | Checked the 27 local full texts, recorded methods, outcomes, and locators, and compared each review against the project’s candidate contributions. |
