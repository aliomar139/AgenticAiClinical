# Review-based research-question proposal

Prepared 27 November 2026. The recommended wording below is now used in [the current research questions](Research_Questions.md) and [Paper_Draft.md](Paper_Draft.md). The source readings, rationale and alternative wordings are retained here.

## Recommended questions

**RQ1. How are LLM-based agentic systems designed and applied across clinical tasks and workflows?**

**RQ2. What evidence is reported on their performance and safety, and how does this evidence vary by evaluation design and stage of clinical use?**

**RQ3. To what extent do reported comparisons distinguish the contribution of agentic design from the choice of backbone language model?**

**RQ4. What model-selection and deployment practices are reported, and what gaps remain for reproducible evaluation and clinical integration?**

The organising sequence is clinical applications and design, evaluated evidence, interpretation of comparisons, and deployment-related gaps. RQ2 gives clinical evidence its own place. RQ3 makes the baseline/backbone analysis explicit rather than placing it inside a general inventory of evaluation methods. RQ4 asks a deployment-oriented synthesis question, supported by the reporting fields, rather than making completeness of a spreadsheet the endpoint.

## What the source reviews actually ask

The local collection contains 27 review PDFs, including systematic reviews and broader surveys. All were screened for research-question and objective passages. Eight relevant systematic-review texts received a detailed reading of the pages below. An objective is labelled as an objective; it is not presented as a numbered question invented for the source.

| Review | Source passage and focus, paraphrased | Use in the proposed questions |
| --- | --- | --- |
| Artsi et al., *Large language models in real-world clinical workflows* (2025), R01, PDF pp. 1–2 | Objective: examine applications, clinical implementation, observed outcomes and challenges. | RQ1 and RQ4 retain an application-to-integration perspective. Its scope is deployed LLMs; our corpus also includes experimental agent workflows. [Publisher](https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2025.1659134/full). |
| Gorenshtein et al., *AI Agents in Clinical Medicine* (2025), R06, PDF pp. 3, 6 and 9 | Purpose and synthesis axes: compare agents with standard LLMs, catalogue tools, and examine architecture, clinical domains and complexity. | RQ1–RQ3 connect design to comparative evidence. The local version is a medRxiv preprint, not a peer-reviewed review article. [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12407621/). |
| Mugambiwa and Ndlovu, *Multi-Agent Retrieval Augmented Generation for Clinical Decision Support* (2026), R09, PDF p. 2 | Four explicit questions address applications and comparators, explainability and trust, measurable performance differences, and adoption factors. | Supports an applications–evaluation–adoption structure. We do not import its low-resource or clinician-trust questions without corresponding extracted evidence. [Publisher](https://jurnal.polibatam.ac.id/index.php/JAIC/article/view/11900). |
| Muqoddam et al., *Governing Agentic AI in Healthcare* (2026), R10, PDF pp. 5–6 | Four explicit questions distinguish autonomous architecture, reported performance and safety, safeguards, and institutional accountability. | RQ1, RQ2 and RQ4 distinguish capabilities, evaluated outcomes and oversight. Liability and procurement are outside our current extraction. The supplied version states awaiting peer review. [Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Governing_Agentic_AI_in_Healthcare_A_Systematic_Review.pdf). |
| Patel et al., *Fine-Tuning, Retrieval-Augmented Generation, and Hybrid Adaptation* (2026), R11, PDF p. 1 | Objective: compare clinical adaptation strategies and examine strategy–task alignment and methodological features of performance results. | Supports attention to evaluated design choices under RQ1–RQ3. Its adaptation scope is broader than the agentic subset addressed here. [Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Fine_Tuning_Retrieval_Augmented_Generation_and_Hybrid_Adaptation.pdf). |
| Paulino et al., *Large Language Models and Responsible AI in Clinical Decision Support Systems* (2026), R12, PDF p. 5 | Three explicit questions concern current solutions, responsible-AI research topics, and limitations and future directions. | RQ1 and RQ4 follow a solutions-to-gaps structure, restricted to the constructs our extraction supports. [Local PDF](../../Agentic_AI_Clinical/paper/SLRs/Large_Language_Models_and_Responsible_AI_in_Clinical.pdf). |
| Prakash et al., *An Evidence-Informed Seven-Principle Framework* (2026), R13, PDF p. 4 | One overarching question asks what empirical support exists for deployment readiness under capability, transparency and governance principles. | RQ2 and RQ4 connect evaluated evidence with clinical translation. We do not claim to certify readiness or cover its full governance framework. [Publisher](https://publikasi.dinus.ac.id/jcta/article/view/16171). |
| Shool et al., *A systematic review of LLM evaluations in clinical medicine* (2025), R14, PDF p. 1 | Objective: examine evaluation parameters and methodologies, capabilities, limitations and application trends. | Supports a distinct RQ2 about evidence and its evaluation. Its scope includes non-agentic LLMs. [Publisher](https://link.springer.com/article/10.1186/s12911-025-02954-4). |

The source passages support these themes; the proposed grouping and wording are our synthesis. They do not establish that prior reviews never considered backbone effects, hosting or configuration. Complete framework mapping would still be required for a novelty claim.

## Fit to the current thirteen dimensions

| RQ | Main dimensions | Analysis supported by the current project |
| --- | --- | --- |
| RQ1 | D1–D5 | Compare clinical tasks, users, inputs, outputs, model roles, knowledge sources, tools and agent organisation. The D3 artifact/interaction repair remains relevant. |
| RQ2 | D6–D9 | Describe outcome families, safety evidence, study design and clinical integration stage. Comparisons across stages are descriptive; the small groups do not support a general causal ranking. |
| RQ3 | D10–D11; underlying methods and outcome evidence | Distinguish same-model baselines or ablations, different/unspecified-model comparators, missing baselines, and within-workflow backbone comparisons. Examine actual contrasts where available. |
| RQ4 | D9, D12–D13; supporting validation and access fields | Connect reported model rationale, configuration, hosting, human control and validation to what readers can assess about reproducibility and integration. |

RQ3 is the recommended central analytical emphasis. Its answer may identify informative comparisons and unresolved confounding. It does not presuppose that agents improve performance. A same-model label alone does not establish a controlled positive result; holding the backbone constant removes only one source of difference. Actual model sensitivity requires the corresponding within-report results, not simply the presence of several models.

RQ4 does not infer that local hosting proves privacy, that absent reporting proves absent safeguards, or that a configuration description establishes successful reproduction. Clinical integration is discussed as an evidence and implementation question, not a readiness score inferred from hosting metadata.

## Optional wording choices

These are substitutes for a main question, not extra questions to add automatically:

| If the intended emphasis is… | Substitute wording |
| --- | --- |
| A broader clinical evidence review | RQ3: How do agentic systems compare with their reported baselines, and what methodological limitations affect interpretation of those comparisons? |
| Backbone sensitivity as the principal contribution | RQ3: How does the performance of an agentic workflow change across backbone language models when comparable within-report evaluations are available? This needs the corresponding performance extraction. |
| Oversight rather than deployment reporting | RQ4: What human oversight and safety mechanisms are described or evaluated, and what evidence gaps remain for clinical integration? Hosting and configuration would become supporting characteristics rather than the focus. |

## Evidence files and limits

[Review_Questions_Evidence.csv](../research/Review_Questions_Evidence.csv) records the eight detailed readings with PDF filenames, page references, passage type and source status. [Review_Question_Screen.csv](../research/Review_Question_Screen.csv) records the 27-review screen. Text retrieval identified candidate passages; the detailed interpretations above come from reading the specified pages. This is a question/objective comparison, not completion of the full taxonomy-framework worklist or an appraisal of review quality.

The two available preprint or awaiting-peer-review sources are labelled. Publisher pages independently corroborated the objectives or scope for R01, R06, R13 and R14; R09's publisher search result corroborated its identity and scope. R10, R11 and R12 are used from the supplied PDFs; publisher access was not established for their detailed passages in this pass.

Before adding manuscript claims, retain the forty-report selection boundary and complete the relevant source checks. Search and screening denominators and the D3 coding issue remain methods/results tasks, not reasons to keep changing the research questions.
