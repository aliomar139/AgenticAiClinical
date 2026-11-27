# Agentic AI in clinical care: a taxonomy-based comparison of forty selected reports

Working draft updated 28 November 2026. The introduction and methods are mirrored in the [Word manuscript](../../Agentic_AI_Clinical/paper/paper.docx). Editorial notes at the end are outside the manuscript text.

## 1. Introduction

Clinical applications of language-model agents involve different tasks and workflow designs. Moll and colleagues describe a skill-guided system for synthesising longitudinal myeloma records [1]. Loaiza-Bonilla and colleagues combine a knowledge graph with a neuro-symbolic, multi-agent workflow for oncology trial matching [2]. Comparing these applications requires an account of the information each system receives, the outputs it produces and the decisions it supports. The system label alone leaves those distinctions unresolved.

The underlying language model also affects how a comparison can be interpreted. In a critical-care simulation, Ekingen and Ucdal evaluated an agentic configuration that combined GPT-5.0 with Gemini 2.0 Flash verification [3]. The authors acknowledge that their comparisons could not separate the contribution of the newer model from that of the verification architecture without a corresponding single-turn GPT-5.0 ablation. This example illustrates why a reported advantage for a complete system requires attention to both its workflow and its baseline. A comparison using the same model can address part of that problem; interpreting it still requires examining the task, information access, evaluated components and scoring protocol.

Clinical integration and outcome type provide further distinctions. Performance on a retrospective task addresses a different question from an evaluation of how clinicians use a system prospectively. Likewise, an output-quality rating does not establish an effect on patient outcomes. The critical-care study describes its findings as simulation evidence and identifies evaluation in real clinical settings as future work [3]. A comparative framework should retain these boundaries while recording the human control and safety measures that authors describe or evaluate.

We present a taxonomy-based analysis of forty selected reports drawn from an existing eighty-five-report extraction. The thirteen dimensions cover clinical purpose, information inputs and outputs, system organisation, clinical use, evaluation and safety, together with baseline design, backbone comparisons, model hosting, and model-choice and configuration reporting. The analysis examines how these distinctions support interpretation of reported systems and their evidence. Its descriptive findings concern the selected corpus; the selection does not support estimates of how frequently these characteristics occur across the entire literature.

Our questions build on reviews of real-world clinical workflows [4], evaluation methods [5], agent comparisons with standalone language models [6], and empirical evidence for clinical deployment [7]. We use the 13 dimensions to connect these themes and examine when comparisons can distinguish workflow design from backbone choice.

1. **RQ1.** How are LLM-based agentic systems designed and applied across clinical tasks and workflows?
2. **RQ2.** What evidence is reported on their performance and safety, and how does this evidence vary by evaluation design and stage of clinical use?
3. **RQ3.** To what extent do reported comparisons distinguish the contribution of agentic design from the choice of backbone language model?
4. **RQ4.** What model-selection and deployment practices are reported, and what gaps remain for reproducible evaluation and clinical integration?

## 2. Methods

### 2.1. Search and eligibility

The documented search was run on 13 November 2026 in PubMed and IEEE Xplore for publications from 2023 through 2026. The strategy combined terms for agents, large language models and clinical applications. The recorded eligibility rules required English-language peer-reviewed primary research that evaluated an LLM-based agent for clinical care. Reports qualified through use of real clinical data or participation of practising doctors or nurses. The prospective or randomised evaluation restriction was withdrawn after screening began, on 26 November 2026.

The reconciled screening ledger records 542 records, including 339 from PubMed and 203 from IEEE Xplore. After three duplicates were removed, 539 records were screened by title and 262 by abstract. Of 237 reports sought, 104 were not retrieved. The ledger records 133 reports at the assessment stage. Forty-eight were excluded, comprising 20 criterion-based decisions and 28 unresolved eligibility decisions closed administratively. The remaining 85 reports formed the extraction pool. Figure 1 shows the recorded screening flow and subsequent comparative selection using the PRISMA 2020 structure [8].

### 2.2. Selection for the comparative analysis

The unit of analysis is the published report. The comparative dataset contains forty reports selected from an existing eighty-five-report extraction: thirty-one retained reports from an earlier thirty-eight-report set and nine additional reports. The recorded selection procedure ranked additions using availability of six core fields: data collection, adaptation, planning, tools, human oversight, and safety or privacy. Twelve detail fields provided the tie-breaker. This procedure favours reports with more available information and does not constitute a ranking of study quality. Reports outside the comparative subset remain part of the source library; selection of forty reports does not establish scientific exclusion of the other forty-five.

The screening ledger records the assessment stage and the reasons entered at closure. Some criterion-based exclusions rely on abstracts or lack detailed evidence locators. Independent screening verification, formal risk-of-bias appraisal and report-to-study linkage remain pending.

### 2.3. Taxonomy and extraction

The extraction uses thirteen dimensions. D1–D3 describe clinical purpose and information inputs and outputs; D4–D5 describe model and agent design. D6 records observed clinical integration, D7 evaluation design and data origin, D8 outcome families, and D9 safety and oversight. D10 records baseline or ablation design with respect to the underlying model. D11 distinguishes running the same workflow with several backbones from using several models in separate roles or as comparators. D12 records hosting, and D13 records whether authors state their model-choice rationale or configuration.

D1–D9 were derived from the dimensions used in the background reviews and adapted to agent-based systems. D10–D13 were added after the initial extraction. An aspect became a dimension when it was not coded per study in the 27 background reviews and was reported in at least 20 of the 40 reports. Review coverage was screened by keyword search of the review texts, followed by reading of the matched passages. Five earlier candidate dimensions, each applying to between zero and four of the forty reports, were retired.

Supporting fields retain dataset characteristics, model mechanisms, human control, validation details, reported findings, limitations and source-page references. The published PDFs take precedence over historical extraction text. At this draft stage, the dataset reflects a single-coder extraction; independent coding and source verification remain pending. D3 also requires the documented distinction between output artifact and interaction mode. The paper will report the final codebook and any revisions to the current coding.

Not Reported denotes a field for which the extraction has not established qualifying source evidence. It does not indicate absence of the feature. A proposed capability, a future validation plan or a cited study cannot establish an implemented capability or a completed evaluation in the report under analysis. The next verification pass will apply this distinction to supporting excerpts as well as primary categories.

### 2.4. Synthesis and interpretation

The planned synthesis follows RQ1–RQ4. Report-level category frequencies use a denominator of forty; supporting subfeatures may overlap and will retain their own denominators. Clinical profiles and system designs will be compared descriptively. Outcomes will retain their reported task, comparator, units and evaluation protocol, with numerical contrasts interpreted within the originating report. The analysis will not pool incompatible metrics or derive a universal system ranking.

For RQ3, the presence of a same-model comparison or ablation will identify a potentially informative contrast. It will not count as proof of a positive benefit. Interpretation will depend on the reported result and the components and conditions that differ between configurations. Backbone comparisons will distinguish evidence that a model was varied from evidence that an observed advantage persisted. RQ4 will separate reporting completeness from demonstrated safety, security or successful reproduction.

[Figure 1. Report selection flow](../../Agentic_AI_Clinical/Prisma.pdf)

## References used in this opening draft

1. Moll J, et al. Skill-guided agentic reasoning enables longitudinal synthesis of myeloma records at expert-level concordance. *npj Precision Oncology*. 2026. https://doi.org/10.1038/s41698-026-01733-2. Corpus ID P6.
2. Loaiza-Bonilla A, et al. Transforming oncology clinical trial matching through neuro-symbolic, multi-agent AI and an oncology-specific knowledge graph: a prospective evaluation in 3804 patients. *ESMO Real World Data and Digital Oncology*. 2026. https://doi.org/10.1016/j.esmorw.2026.100706. Corpus ID P26.
3. Ekingen E, Ucdal M. Agentic GPT-5.0 system outperforms standard large language models and human experts in critical care clinical decision-making: a simulation study. *BMC Medical Informatics and Decision Making*. 2026. https://doi.org/10.1186/s12911-026-03555-5. Corpus ID P24.
4. Artsi Y, et al. Large language models in real-world clinical workflows: a systematic review of applications and implementation. *Front Digit Health*. 2025. https://doi.org/10.3389/fdgth.2025.1659134.
5. Shool S, et al. A systematic review of large language model (LLM) evaluations in clinical medicine. *BMC Med Inform Decis Mak*. 2025. https://doi.org/10.1186/s12911-025-02954-4.
6. Gorenshtein A, et al. AI Agents in Clinical Medicine: A Systematic Review. *medRxiv* [preprint]. 2025. https://doi.org/10.1101/2025.08.22.25334232.
7. Prakash C, Sisodia A, Lind M. A Systematic Review of Agentic AI in Healthcare: An Evidence-Informed Seven-Principle Framework. *J Comput Theor Appl*. 2026. https://doi.org/10.62411/jcta.16171.
8. Page MJ, et al. The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ*. 2021. https://doi.org/10.1136/bmj.n71.

---

## Editorial notes, outside the manuscript

### Opening outline and paragraph roles

- Introduction paragraph 1, opening: establish the differences between clinical applications using two source examples.
- Introduction paragraph 2, challenge: explain how backbone differences affect interpretation of workflow comparisons.
- Introduction paragraph 3, evidence boundary: distinguish evaluated tasks, clinical integration and patient outcomes.
- Introduction paragraph 4 and RQs, objective: define the forty-report scope and the comparisons the taxonomy supports.

### Claim and evidence check

| Claim | Evidence | Status |
| --- | --- | --- |
| The corpus includes skill-guided longitudinal synthesis and knowledge-graph-supported trial matching. | P6 methods, PDF pp. 5 and 9; P26 methods, PDF pp. 3–5; bibliography from the workbook Registry. | Supported examples; no clinical superiority claim. |
| P24 cannot separate its model and architecture contributions using the reported comparator set. | P24 discussion and future-work passages, PDF pp. 8 and 10. | Supported author-stated limitation. |
| The analysis contains forty selected reports from an eighty-five-report extraction. | [Selection notes](../research/Selection_40.md); Full_taxonomy.xlsx, Extraction method B6 and Registry. | Supported report-level scope; independent-study linkage pending. |
| The current taxonomy has thirteen dimensions. | Full_taxonomy.xlsx, Definitions; [new-dimension record](../research/New_Dimensions.md). | Supported current codebook; source and second-coder checks pending. |
| D1–D9 come from the background reviews; D10–D13 meet the stated addition rule. | [New_Dimensions.md](../research/New_Dimensions.md); [Review_Coverage_Scan.csv](../research/Review_Coverage_Scan.csv); [Candidate_Dimensions.csv](../research/Candidate_Dimensions.csv). | Supported as a screening result; page-level framework mapping pending. |
| These dimensions are novel relative to prior reviews. | Existing review coverage is a keyword and passage screen; framework mapping remains incomplete. | Not claimed in this draft. |
| Same-model baselines prove agent superiority or isolate every agent component. | D10 records design categories, not a universal causal conclusion. | Not claimed; evaluate each reported contrast. |

### Review before expanding the manuscript

| Review area | Current assessment | Remaining work |
| --- | --- | --- |
| Contribution | Defined as a structured comparison of selected reports. | Complete existing-framework mapping before a novelty claim. |
| Clarity and terminology | The four RQs match [Research_Questions.md](Research_Questions.md); reports remain distinct from independent studies. | Keep agent-control and clinical-use terminology consistent across results. |
| Comparative evidence | Attribution and backbone variation are explicit analysis questions. | Extract and check actual within-report contrasts before benefit claims. |
| Evaluation completeness | Search and selection totals match the reconciled ledger and the current figure. | Complete source verification and independent coding. |
| Method design | Availability-based selection is stated and identified as a limitation. | Resolve cohort linkage and complete design-appropriate appraisal. |

The full related-work synthesis, results, discussion and abstract remain to be drafted.
