# C03: Sandmann 2025, clinical LLM benchmark

26 October 2026. First primary-study pilot against all 39 questions in [the shared-feature list](../../archive/2026-10-27/research_simplification/research/shared_features.md). One reader; provisional coding, not a formal risk-of-bias assessment. Review-coverage S/B codes are not used for primary implementation findings.

Sandmann S, Hegselmann S, Fujarski M, et al. *Benchmark evaluation of DeepSeek large language models in clinical decision-making*. Nature Medicine 31, 2546-2549 (2025). DOI: [10.1038/s41591-025-03727-2](https://doi.org/10.1038/s41591-025-03727-2). Published online 23 April 2025.

Local source: [the supplied PDF](../../papers/pilot_studies/C03_Sandmann_2025.pdf), 11 PDF pages. References below use PDF viewer pages, not journal page numbers. Pages 1-6 contain the article/methods; pp. 7-8 contain extended figures; pp. 9-11 contain a reporting summary, which required visual reading because text extraction returned empty pages. Extended figures were also inspected visually.

The publisher's [Supplementary Information](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41591-025-03727-2/MediaObjects/41591_2025_3727_MOESM1_ESM.pdf) was read online for Tables S1-S11, particularly the results, rubric and model settings. It was not downloaded locally. The case-level XLSX and analysis scripts remain unchecked; individual scores and analyses have not been reproduced.

## Eligibility and study design

**Retain as an ordinary clinical LLM comparison in a textbook-vignette evidence tier.** The described experiment prompts models through vendor web interfaces; it does not describe an agent architecture. It provides no live patient-care evaluation. Eligibility for a final synthesis still depends on the benchmark policy.

| Field | Extracted information | Source |
| --- | --- | --- |
| Clinical tasks | Generate up to five diagnoses; generate up to five therapies after the diagnosis is supplied. Treatment is a separate prompted task, not a demonstrated diagnosis-to-treatment agent workflow. | Main p. 5 |
| Sample | 125 manually written textbook cases selected from 1,020 candidates; 110 reused and 15 added. Cases requiring images or laboratory values were excluded. | Main p. 5 |
| Domains | Internal medicine, neurology, surgery, gynecology and pediatrics; frequent, less frequent and rare diseases. | Main pp. 2, 5 |
| Inputs | German casebook material translated to English, checked and rewritten in first-person lay language. These are not EHR notes or recruited patients. | Main p. 5; reporting summary p. 10 |
| Current models | Diagnosis: GPT-4o, DeepSeek-R1, DeepSeek-V3 and Gemini-2.0 Flash Thinking Experimental. Treatment: GPT-4o, DeepSeek-R1 and Gemini; DeepSeek-V3 has no treatment result in the displayed experiment. | Main pp. 2-3, 7-8 |
| Execution | Manual queries on vendor interfaces, 27 January-5 February 2025. No API use. Do not infer that the researchers ran an on-site DeepSeek instance. | Main p. 5 |
| Settings | Standard vendor settings; R1 activated for that condition. The supplement identifies Gemini 01-21 at temperature 0.7. Exact immutable snapshots for the other models are not supplied in its settings table. | Main p. 5; Table S11 |
| Assessment | Physicians score answers on a 1-5 scale. Two physicians independently assess five random cases before consensus; one rates the remainder and the other independently verifies all ratings. Initial weighted kappa 0.76, 95% CI 0.55-0.96. | Main p. 5 |
| Reference and comparator | Clinical literature supports expert rating; other current models are comparators. GPT-4, GPT-3.5 and Google results come from the earlier study, with overlapping cases. | Main pp. 2-3, 5 |
| Version/family issue | Keep C03 separate from the 2024 predecessor as a new model evaluation, but link their reused benchmark cases. They do not provide independent patient samples. | Main pp. 2, 5; reference 15 |

The patient-like wording does not establish tested patient users. Likewise, the physicians serve as evaluators, not participants in a trial of clinician performance with AI assistance.

## Results and interpretation

Table S1 reports the following mean expert ratings. These are scores out of five, not diagnostic accuracy percentages. The model-label conflict described below prevents uncritical copying of Extended Data Fig. 2.

| Model | Diagnosis mean /5 | Treatment mean /5 |
| --- | --- | --- |
| GPT-4o | 4.76 | 4.55 |
| DeepSeek-R1 | 4.70 | 4.48 |
| DeepSeek-V3 | 4.69 | Not evaluated in the reported treatment comparison |
| Gemini-2.0 Flash Thinking Experimental | 4.43 | 4.31 |

Main pp. 2-3 report no statistically significant difference between GPT-4o and DeepSeek-R1 for diagnosis (adjusted P=0.3085) or treatment (adjusted P=0.1522). Both outperform Gemini on those tasks in the reported comparisons. DeepSeek-R1 does not show a significant diagnosis advantage over DeepSeek-V3 (adjusted P=1). A nonsignificant superiority comparison does not establish equivalence or noninferiority.

On main p. 4, DeepSeek-R1 earns the maximum score on 60% of diagnosis cases and 39% of treatment cases. The paper also describes longer R1 responses and increased response times, but supplies no quantitative latency/cost analysis in the material checked. Patient benefit and local deployment remain future questions.

## Primary-study coding rules

| Code | Meaning |
| --- | --- |
| Present | The experiment reports the field, mechanism or assessment. The entry must say whether it is measured, qualitative or contextual. |
| Absent | The described study design explicitly rules it out, or the stated task/evaluation scope excludes it. This does not describe every capability of the underlying models. |
| NR | The checked sources do not establish it; silence is not an absence finding. |
| NA | The question depends on an agent/workflow/deployment structure that this experiment does not study. This is a coding judgment for this study, not a claim about all conventional LLMs. |

All judgments concern this experiment. Proposed future safeguards do not become implemented Present marks. Source locations for NR/NA identify the relevant design passage, not proof that a model lacks a capability. These four codes must remain separate in any later spreadsheet.

## All 39 feature decisions

| ID | Feature | Code | Evidence or reason | Source |
| --- | --- | --- | --- | --- |
| F01 | Diagnosis and assessment | Present | Up to five diagnoses per case; expert-scored output. | Main pp. 2, 5 |
| F02 | Treatment support | Present | Up to five therapies after the diagnosis is supplied. | Main pp. 3, 5 |
| F03 | Documentation and summaries | Absent | The defined tested tasks are diagnosis and treatment recommendations; documentation generation is outside that task set. | Main p. 5 |
| F04 | Patient education and counseling | Absent | No separate education/counseling task in the defined evaluation; lay first-person prompts alone do not establish it. | Main p. 5 |
| F05 | Medical specialty | Present | Five named clinical specialties; specialty-specific performance analysis. | Main pp. 2-3, 5 |
| F06 | Target users | NR | Clinical support is the intended use, but no clear operational end-user definition or tested user cohort. Patient-style prompts and physician raters serve different purposes. | Main pp. 1-2, 5 |
| F07 | Model and version | Present | Four named current models for diagnosis, three for treatment; exact snapshot reporting is incomplete. | Main pp. 2-3, 5; Table S11 |
| F08 | One agent or several | NA | Separate model-answer conditions, with no study-defined agent architecture. Do not label these a multi-agent system. | Main pp. 5, 7 |
| F09 | Information from clinical notes or records | Present | Textbook case histories are inputs under the retained definition's case-history allowance. They are explicitly not authentic EHR notes or live records. Corrected from Absent on 26 October 2026; see the batch screening note. | Main p. 5 |
| F10 | More than one input type | Absent | Text-only case queries; image/laboratory-dependent cases are excluded. | Main p. 5 |
| F11 | Finding outside information | NR | Physicians search clinical literature to rate outputs. The experiment does not establish retrieval by the tested models; it proposes future literature/database access. | Main pp. 4-5 |
| F12 | Sources behind answers | NR | No output-to-source citation assessment is reported. Evaluator references are not generated-answer evidence links. | Main pp. 4-5 |
| F13 | Breaking a task into steps | NA | No agent task-planning/execution loop is studied. A reasoning-model comparison alone does not establish one. | Main pp. 3-5 |
| F14 | Choosing and using tools | NR | No study-added tool-selection mechanism is described. Manual browser use by researchers does not count as model tool use; vendor-internal behavior is not established. | Main p. 5; Table S11 |
| F15 | Reviewing and correcting answers | NR | No explicit output-check/revision loop is reported; physician rating/verification does not show model self-correction. | Main p. 5 |
| F16 | Keeping information over time | NR | No persistent case state, cross-visit memory or context-reset protocol is established. | Main p. 5 |
| F17 | Different agent roles | NA | No collaborating agent team. | Main pp. 5, 7 |
| F18 | Reaching agreement between agents | NA | Physician scoring consensus concerns human raters, not agent consensus. | Main p. 5 |
| F19 | Human approval and intervention | NR | Expert oversight is recommended; no runtime sign-off, stop or override mechanism is tested. | Main pp. 4-5 |
| F20 | Withholding uncertain answers or asking for help | NR | No abstention threshold or uncertainty-triggered escalation rule is reported. | Main pp. 4-5 |
| F21 | Unsupported, wrong or missing information | Present | Output errors are assessed and hallucinations discussed; the rubric considers omissions and unjustified options. No separate validated hallucination-rate measure is established here. | Main p. 4; Table S9 |
| F22 | Failures during tools or teamwork | NA | No study-defined tool-execution or agent-team workflow to evaluate. | Main p. 5 |
| F23 | Recovering or undoing actions | NA | No operational action/recovery workflow is studied. | Main p. 5 |
| F24 | Protecting patient information | NR | Local hosting/privacy advantages are argued, but the experiment uses vendor platforms and does not test a patient-data protection mechanism. Textbook inputs alone are not such a test. | Main pp. 1, 4-5 |
| F25 | Security threats and protections | NR | Threats are referenced in background; no security attack/protection evaluation is reported. | Main pp. 1, 4-5 |
| F26 | Explaining decisions | NR | No clinician-facing explanation assessment. Reasoning-model status alone does not establish explanation quality or faithfulness. | Main pp. 3-5 |
| F27 | Records of actions and decisions | NR | Authors state that outputs/ratings and analysis code are available; these are research records, not a demonstrated execution audit trail. | Main p. 5; reporting summary p. 10 |
| F28 | Correctness or prediction performance | Present | Expert clinical appropriateness/accuracy rating on a five-point scale, with model comparisons. | Main pp. 2-5 |
| F29 | Completing a whole task | NA | Standalone answer ratings, with no multi-step clinical workflow-completion assessment. | Main p. 5 |
| F30 | Text quality and completeness | Present | Rubric includes missing relevant options and redundant/unjustified options. Not a separate fluency/readability assessment. | Table S9; main p. 5 |
| F31 | Who assesses results and what is compared | Present | Two-physician rating procedure, literature-supported judgments, model comparators and historical results are described. | Main pp. 2-3, 5 |
| F32 | Whether confidence matches correctness | NR | No model probability/confidence calibration assessment. Rating confidence intervals and power calculations are different. | Main p. 5 |
| F33 | Actual testing setting | Present | Offline textbook-vignette benchmark using manual vendor web queries; reporting summary states no human-participant research. | Main p. 5; reporting summary p. 10 |
| F34 | Testing in other sites or populations | NR | Adding cases from the same casebook approach does not establish independent-site/population external validation. | Main p. 5 |
| F35 | Differences in performance or access between groups | NR | Specialty/disease-frequency analyses do not establish demographic, language or access-equity testing. | Main pp. 3, 5; reporting summary p. 10 |
| F36 | Time and computational cost | Present | Qualitative statement about increased response time for R1; no numerical latency, token, compute or cost estimate checked. Preserve this limited measurement status. | Main p. 4 |
| F37 | Human workload and ease of use | NR | No tested workload/usability outcome; lengthy output is not a measured clinician-workload effect. | Main pp. 4-5 |
| F38 | Patient outcomes or experience | Absent | No recruited patients or live care outcomes. Future patient-outcome studies are explicitly requested. | Main p. 4; reporting summary p. 10 |
| F39 | Monitoring changes after use begins | NA | No deployment period or post-use change-monitoring process in this offline benchmark. | Main p. 5; reporting summary p. 10 |

Coding totals: **11 Present, 4 Absent, 16 NR and 8 NA**. Present combines contextual fields, measured outcomes and one qualitative finding; it is not an implementation or study-quality score. F09 was corrected to follow the existing case-history definition consistently; [the screening/correction log](../../archive/2026-10-27/research_simplification/research/background/additional_papers_screening.md) retains the reason and before-change snapshot.

## Checks before using numerical results in a final synthesis

1. **Figure labels conflict.** In the supplied PDF's Extended Data Fig. 2 (p. 8), diagnosis panels label Gemini at mean 4.69 and DeepSeek-V3 at 4.43. Table S1 instead assigns 4.69 to V3 and 4.43 to Gemini, which agrees with the narrative direction. Retain this unresolved source discrepancy; the means above are explicitly Table S1 values. Verify the case-level XLSX before pooling them. Table S1's heading also says V1, whereas its row says V3.
2. **The statistical test name needs reconciliation.** Methods/legends describe a paired Mann-Whitney test, while their V notation and paired design call for checking the actual analysis code. Do not silently replace the authors' wording or assume a reanalysis. Their nonsignificant P values do not prove equal performance.
3. **The comparison does not validate real deployment.** Textbook sampling, excluded image/lab cases, manually entered vendor queries and incompletely pinned versions limit transfer. Rater blinding is not clearly established; the reporting-summary blinding response does not resolve model-output assessor masking. Repeating deterministic analyses is not repeated model generation.
4. **Privacy and fairness need separate evidence.** The authors' on-site hosting/compliance argument is contextual, not a tested control or legal finding. Disease rarity/specialty coverage is not demographic fairness. The case-level workbook and code remain to be checked; no patient-benefit conclusion follows from this benchmark.

## What the pilot changes about our extraction approach

Keep the 39 feature IDs for now. Add study type and evidence tier before coding features, and preserve a short value/source beside each mark. F36 shows why a bare check is insufficient: a qualitative latency statement differs from a measured latency outcome. F19 exposes the rater-versus-approver distinction, while F11 separates evaluator literature searches from model retrieval. F30 overlaps with F28 through this rubric; retain the shared measure rather than treating it as two independent outcomes.

One paper does not validate all fields. The next pilot should be a tool-using clinical agent, such as EHRAgent, so that agent planning, tools, state and failure handling can be tested on applicable evidence.
