# P08: DeepRare, agentic rare-disease diagnosis

26 October 2026. Third primary-study pilot against [the 39 feature questions](../../archive/2026-10-27/research_simplification/research/shared_features.md), and the first pilot of an explicitly agentic system. One reader; provisional source extraction, not independent appraisal or reproduction of the experiments. Present/Absent/NR/NA follow [the primary-study coding rules](C03_Sandmann_2025_extraction.md). A Present mark can describe an implemented function without proving it improves outcomes; the evidence column states its scope.

Zhao W, Wu C, Fan Y, et al. *An agentic system for rare disease diagnosis with traceable reasoning*. Nature 651, 775-784 (2026). [DOI: 10.1038/s41586-025-10097-9](https://doi.org/10.1038/s41586-025-10097-9). Published online 18 February 2026; issue date 19 March 2026. The filename and DOI include 2025, but the publication year is 2026. This is a different paper from R29 Zhao, the selected review.

Local source: [41586_2025_Article_10097.pdf](../../papers/pilot_studies/P08_Zhao_2026_DeepRare.pdf), 23 PDF pages. All references below use PDF viewer pages. The article/methods and reporting summary were read in text; Fig. 4, Extended Data Figs. 1 and 3, and Extended Data Table 1 received visual inspection. The dense Fig. 5 page could not be rendered in this pass; its narrative/legend were read in text. Supplementary Methods, prompts, Algorithm 1, source-data files and [code](https://github.com/MAGIC-AI4Med/DeepRare) remain unchecked. Publisher/PMC access failed to expose the supplementary content during this pass. Neither the hosted app nor code was executed.

## Does this improve our pilot?

**Yes: it is a closer fit for testing the agent-specific fields.** DeepRare has a coordinating host, specialist agent servers, external tool execution, a case memory bank and a loop that revises diagnostic hypotheses. It offers more direct evidence for those features than C03's standalone models or C04's designed medication-review pipeline. The comparison concerns feature coverage, not superiority on a shared clinical task: the papers evaluate different diseases, users, endpoints and settings.

| Core agent question | C03 Sandmann | C04 Ong | P08 DeepRare |
| --- | --- | --- | --- |
| F08: agent structure | NA | NA | Present: host with specialist servers |
| F13: breaking the task into steps | NA | Present: predefined decomposition | Present: task decomposition and iterative evidence collection |
| F14: choosing/using tools | NR | NR | Present: host/server tool orchestration |
| F15: reviewing/correcting results | NR | NR | Present: hypothesis reflection and revision |
| F16: keeping information across steps | NR | NR | Present: initialized and updated case memory |
| F17: different agent responsibilities | NA | NA | Present: extraction, retrieval and analysis roles |
| F18: combining agent answers | NA | NA | Present: host synthesis; no peer voting claimed |

All seven core fields have direct support in P08. This does not establish every finer subtype, such as long-term patient memory, dynamic delegation at every step or fault-tolerant clinical execution.

## Study design, system and evidence tier

**Retain as an agentic clinical decision-support study, primarily evaluated retrospectively on datasets.** Real patient records and external cohorts improve the evidence beyond fictional cases, but do not turn it into a prospective care trial. A described web application is separate from demonstrated effects during routine care. The reporting summary explicitly calls the analysis retrospective (p. 22).

| Field | Extracted information | PDF pages |
| --- | --- | --- |
| Main task | Ranked rare-disease differential diagnosis with supporting rationale and source links. | 1-2, 11-12 |
| Architecture | Three tiers: LLM host with memory, specialist agent servers, and medical/genetic/case resources. Default host is locally implemented DeepSeek-V3. | 2, 11-13, 17 |
| Responsibilities | Phenotype extraction/normalization, disease normalization, knowledge search, case search, phenotype analysis and genotype analysis; the extended diagram also depicts a reference verifier and rare-disease discriminator. | 12-13, 17 |
| Inputs | Clinical narrative, structured Human Phenotype Ontology (HPO) terms and genomic variant files (VCF). HPO-plus-genomic experiments directly test combined input information; image-upload UI support does not establish evaluated image reasoning. | 2, 5-6, 11, 19 |
| Planning and memory | Host uses accumulated case evidence to guide subsequent actions. Search agents check memory to avoid repeat retrieval. Memory starts empty and is updated within the case; cross-visit persistence is not established. | 11-12 |
| Tools and retrieval | Search engines, literature/rare-disease repositories, PhenoBrain, PubCaseFinder and Exomiser among the tool sources. Servers can use lightweight LLM summarization; the paper claims more than 40 tools. Exact tool inventory and execution code were not audited. | 1, 12-14 |
| Self-checking | If reflection rules out every candidate, the system increases search depth and repeats collection/diagnosis. Invalid reference URLs are removed before final output. | 12 |
| Human control | Web interface lets clinicians edit, supplement or remove extracted HPO descriptors. This is a described input-correction capability, not an evaluated medication/order-approval gate. | 15, 19 |
| Overall evaluation | Nine listed datasets, 6,401 cases, 2,919 diseases and 14 body-system specialties. The dataset counts in Extended Data Table 1 sum to 6,563; this needs reconciliation before using an overall denominator. | 1-4, 20 |
| Clinical cohorts | MIMIC-IV-Rare and Xinhua use chronological test/reference partitions; Hunan is described as independent external validation. Other cohorts include public literature/case sources and a German outpatient cohort. | 3-4, 14, 20, 23 |
| Genetic subset | 168 Xinhua cases and 162 Hunan cases have WES-derived variant files. These are separate from the whole-cohort HPO analyses. | 3, 5-7 |
| Expert comparisons | Five experienced physicians compare diagnostic lists on 163 selected Xinhua cases. Separate expert samples evaluate automated ranking and references. These are different evaluations and denominators. | 4-5, 7 |
| Privacy | De-identification/anonymization, controlled access to genetic/clinical data, and local-model restrictions for sensitive in-house cohorts are reported. Full network/data-egress behavior remains unaudited because some general system components describe external APIs. | 4, 13, 16 |
| Interface | Symptom enquiry, editable HPO mapping, diagnostic display, treatment-plan example and report export are described/illustrated. Patient interaction modules are explicitly not experimentally evaluated. | 9, 15, 19 |

## Results relevant to feature assessment

The reported HPO aggregate Recall@1 is 57.18%, compared with 33.39% for the stated next-best method (pp. 2, 4). That difference is **23.79 percentage points**, not a 23.79% relative improvement. Its exact aggregation should be checked against source data before pooling; cohort results differ substantially.

For the combined HPO/genetic subset, the paper reports Recall@1 of 69.1% for DeepRare versus 55.9% for Exomiser on 168 Xinhua cases, and 63.6% versus 58.0% on 162 Hunan cases (pp. 5-7). Exomiser is also a component of DeepRare, so this is not a comparison of entirely disjoint systems.

The main clinician comparison reports Recall@1 of 64.4% for DeepRare and 54.6% for physicians on 163 selected cases (p. 5). The text says both received structured HPO terms; Fig. 3c's caption instead says unprocessed narratives. Input equivalence therefore needs source-data/protocol checking. This comparison does not measure physicians assisted by DeepRare during live care.

Expert reference validation on 180 cases produces a mean reference-accuracy score of 95.4% (p. 7). Reviewers assess reliability and relevance of references, with three reviewers per case. This is **not 95.4% diagnostic accuracy**, universal correctness of every reasoning step, or a causal test that the explanation faithfully reflects the computation. A separate 200-case failure sample includes evidence-linking and reasoning errors.

Module and host ablations support studying the contributions of retrieval, web knowledge and reflection (p. 8), but the numerical gain labels do not consistently match the narrative subtraction. Do not use the printed gains as verified causal component effects without checking source data and matched conditions. This extraction does not claim statistical significance beyond the authors' reported results.

## All 39 feature decisions

| ID | Feature | Code | Evidence and scope | PDF pages |
| --- | --- | --- | --- | --- |
| F01 | Diagnosis and assessment | Present | Ranked rare-disease diagnosis is the principal evaluated task. | 1-7, 11 |
| F02 | Treatment support | Present | Web workflow and screenshot describe/display treatment suggestions. This is a described interface capability, not a validated treatment outcome; the discussion also places broader treatment/prognosis development in future work. | 9, 15, 19 |
| F03 | Documentation and summaries | Present | Clinical text is transformed to HPO entities; the web application describes diagnostic report export. Export quality and live EHR insertion are not evaluated. | 11-12, 15, 19 |
| F04 | Patient education and counseling | NR | Patient-facing enquiry collects information; this does not establish tested education, counseling or self-management. A counseling recommendation is not delivery of counseling. | 9, 15, 19 |
| F05 | Medical specialty | Present | Fourteen body-system categories with stratified diagnostic evaluation. | 4-6 |
| F06 | Target users | Present | Rare-disease physicians and patients are identified as intended users; human physicians also participate in assessment. | 2, 5, 15 |
| F07 | Model and version | Present | Host and comparison model families/identifiers are specified; lightweight models support individual functions. | 2, 13, 15, 21 |
| F08 | One agent or several | Present | Coordinating host plus specialist agent servers, with comparisons against plain LLMs and other agentic designs. | 2, 8, 11-13 |
| F09 | Information from clinical notes or records | Present | Real clinical records and structured case histories supply inputs; retrospective preprocessing is distinct from live chart access. | 3, 11, 14 |
| F10 | More than one input type | Present | HPO plus genomic variants are combined and evaluated. Image uploads in the UI are not proof of evaluated multimodal image interpretation. | 5-6, 11, 19 |
| F11 | Finding outside information | Present | Agent servers retrieve literature, knowledge-base material and similar cases. | 11-14 |
| F12 | Sources behind answers | Present | Diagnostic explanations include reference links; URL verification and reference-relevance evaluation are described. | 7, 12 |
| F13 | Breaking a task into steps | Present | Host decomposes information gathering and diagnosis, revisiting earlier stages when reflection rejects candidates. Some internal tool sequences remain prescribed. | 2, 11-12, 17 |
| F14 | Choosing and using tools | Present | Host/server orchestration invokes external analysis, search and normalization tools. This goes beyond researcher-only API use. | 11-13, 17 |
| F15 | Reviewing and correcting answers | Present | Candidate validation/refutation, repeated evidence gathering and final URL cleanup. Reflection has an ablation comparison; URL validity does not prove citation support. | 2, 8, 12 |
| F16 | Keeping information over time | Present | Working memory retains evidence and hypotheses across diagnostic steps and avoids duplicate retrieval. No cross-visit memory validation is established. | 11-12 |
| F17 | Different agent roles | Present | Specialist extraction, search, phenotype/genotype analysis and coordination responsibilities. | 11-13, 17 |
| F18 | Reaching agreement between agents | Present | Central-host synthesis combines specialist/tool outputs into a ranked answer. No voting, peer debate or explicit disagreement-resolution test is established. | 11-13 |
| F19 | Human approval and intervention | Present | Described clinician ability to correct, add or remove extracted HPO items before diagnosis. No evaluated downstream treatment/order sign-off or emergency stop. | 15, 19 |
| F20 | Withholding uncertain answers or asking for help | NR | Rejecting candidate diagnoses and searching again is not an explicit final abstention or clinician-escalation rule. No safe termination bound verified. | 12 |
| F21 | Unsupported, wrong or missing information | Present | Reference hallucinations/relevance and diagnostic reasoning failures are assessed; invalid URL filtering is described. | 7-8, 12 |
| F22 | Failures during tools or teamwork | Present | Sequential search-provider fallback is described; evidence-linking failures are analyzed. This does not establish tested handling of every invalid call, timeout or team conflict. | 7-8, 12 |
| F23 | Recovering or undoing actions | Present | Basic retrieval recovery: try successive search sources until execution succeeds. This is limited fallback behavior, not transactional rollback, state restoration or reversal of clinical actions. | 12 |
| F24 | Protecting patient information | Present | Local-model restrictions, de-identification and controlled access to clinical/genetic data are reported. Network isolation and end-to-end non-disclosure were not independently checked. | 4, 16 |
| F25 | Security threats and protections | NR | No verified tool permission sandbox, authentication, isolation or adversarial security assessment in checked material. Controlled research-data release is recorded under privacy. | 11-16 |
| F26 | Explaining decisions | Present | Inspectable diagnostic rationales accompany evidence links; human reference evaluation supports source quality, not complete explanation faithfulness. | 7, 11-12, 19 |
| F27 | Records of actions and decisions | NR | Case memory, final rationales and a UI analysis-process button are described, but retained operator-reviewable tool-call/decision histories or timestamps are not established. Do not equate memory or final citations with an audit log. | 11-12, 19 |
| F28 | Correctness or prediction performance | Present | Recall@1/3/5, cohort results, expert diagnostic comparisons, source assessment and ablations are reported. | 4-8 |
| F29 | Completing a whole task | NR | End-to-end diagnostic ranking is assessed, but no separate multi-step execution/completion metric distinguishes tool/workflow success from answer correctness. | 4-8, 11-12 |
| F30 | Text quality and completeness | NR | Source reliability/relevance is scored, but a separate readability, coherence, clinical-completeness or reference-text-similarity outcome is not established. | 7 |
| F31 | Who assesses results and what is compared | Present | Model/bioinformatics comparators, automated diagnostic ranking and different expert validation exercises are specified. Evaluators are not automatically operational approvers. | 2, 4-8, 15 |
| F32 | Whether confidence matches correctness | NR | Tool confidence scores and diagnostic ranks are not calibration tests against correctness. No calibration error/reliability analysis verified. | 4, 13 |
| F33 | Actual testing setting | Present | Dataset sources, retrospective clinical records, expert comparisons and a described web application are distinguishable. No prospective patient-care intervention trial established. | 3-5, 14-15, 22 |
| F34 | Testing in other sites or populations | Present | Several clinical-source datasets, temporal partitions and a distinct Hunan external validation cohort are described. | 3-5, 14, 20, 23 |
| F35 | Differences in performance or access between groups | NR | Reporting summary says sex/gender is not differentiated analytically. Cohort geography, specialty and disease-frequency analyses do not establish demographic/access fairness evaluation. | 4-5, 9, 22 |
| F36 | Time and computational cost | NR | Efficiency is asserted, but numerical latency, tokens, API costs or resource measurements are not established in checked material. Supplementary files remain unread. | 9, 11-16 |
| F37 | Human workload and ease of use | NR | A UI and potential literature-review time savings are described; no measured clinician workload, usability or time-to-decision outcome verified. | 7, 9, 15, 19 |
| F38 | Patient outcomes or experience | Absent | Reported experiments are retrospective diagnostic/source evaluations; no prospective patient outcome or experience endpoint is included. Web availability does not establish patient benefit. | 4-9, 22 |
| F39 | Monitoring changes after use begins | NR | Current web retrieval and a hosted application do not establish tracking of drift, incidents or behavior during ongoing use. | 9, 12, 15-16 |

Totals: **27 Present, 1 Absent and 11 NR; no NA decisions** in this pilot. The agent-focused questions are applicable, even where evidence remains unreported. Counts include described but unvalidated UI capabilities and basic fallback; they do not estimate the number of evaluated safeguards or measure study quality.

## Comparison with the first two pilot papers

| Paper | Present | Absent | NR | NA | Main contribution to testing our fields |
| --- | --- | --- | --- | --- | --- |
| C03 Sandmann | 11 | 4 | 16 | 8 | Standalone clinical LLM comparison on textbook cases; F09 corrected under the case-history definition |
| C04 Ong | 12 | 4 | 17 | 6 | Pharmacist assistance, medication safety, fixed retrieval/decomposition |
| P08 DeepRare | 27 | 1 | 11 | 0 | Agent coordination, tool use, working memory, reflection and source-linked rationales |

The counts reflect different task scopes and reporting. A paper is not better clinically simply because it has more Present marks. The useful improvement is that our agent-specific fields can now be tested on applicable implementations. Preserve ordinary LLM papers as comparison records rather than retroactively labeling them agents.

## Issues to resolve before final synthesis

1. **Denominators disagree.** Extended Data Table 1 lists 40+88+370+624+146+2,283+1,875+975+162=6,563 cases; the article reports 6,401, which equals the sum excluding Hunan's 162. Its narrative also alternates eight/nine datasets. The reporting summary gives different MIMIC split counts (1,837/7,348) from the Methods/table (1,875/7,310), and Xinhua population characteristics mention 978 where the test set is 975. Preserve cohort-specific denominators and obtain source data.
2. **Input and gain descriptions need checking.** The physician-comparison text specifies HPO inputs while Fig. 3c's caption specifies free text. On p. 8, 54.67-25.60=29.07 percentage points rather than printed 28.56, and 56.94-26.18=30.76 rather than printed 29.95. Confirm cohorts, aggregation and source values instead of silently correcting the reported effects.
3. **Traceability is narrower than perfect reasoning.** The 95.4% score concerns reference reliability/relevance in a sampled review. Hallucinated and irrelevant references remain. Evaluate causal faithfulness, complete support and unsafe recommendations separately; source-link presence is not enough.
4. **Boundary cases are underspecified.** More searching after all diagnoses fail reflection is not a final abstention rule. Basic search fallback is not clinical rollback. Working memory does not prove persistent audit logs. Image upload, clinician HPO editing and treatment-plan display are described UI functions, with no demonstrated clinical outcome evaluation here.
5. **Generalization and deployment remain limited.** Cases with missing information or no confirmed rare-disease diagnosis were excluded; physician comparisons further exclude insufficient-information cases. Retrieval/test de-duplication is reported, but broader near-duplicate/training contamination and leakage need independent checking. Clinical data are mainly retrospective; do not infer patient time/cost savings from diagnostic ranking. Detailed prompts, code, raw source results, runtime evidence and subgroup fairness remain to be checked.

## Next use of this record

Use P08 as the first agent-system row when the primary-study spreadsheet is built. Keep all 39 columns and retain evidence qualifiers, especially within-case versus cross-visit memory, synthesis versus voting, and reference links versus execution logs. Add another clinical agent from a different task, then compare field ambiguity across the pilot before changing definitions. Review recurrence counts remain unchanged: primary implementation findings do not enter the 8/3 review denominators.
