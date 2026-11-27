# Current research questions

The four review-based questions guide the analysis of 40 selected reports using 13 dimensions. The [source proposal](Research_Questions_Review_Based_Proposal.md) records the systematic review objectives and PDF pages behind this wording.

## RQ1. Clinical applications and design

How are LLM-based agentic systems designed and applied across clinical tasks and workflows?

## RQ2. Performance and safety evidence

What evidence is reported on their performance and safety, and how does this evidence vary by evaluation design and stage of clinical use?

## RQ3. Agent design and backbone comparisons

To what extent do reported comparisons distinguish the contribution of agentic design from the choice of backbone language model?

## RQ4. Deployment and reproducibility

What model-selection and deployment practices are reported, and what gaps remain for reproducible evaluation and clinical integration?

## Analysis mapping

| Question | Main dimensions | Intended answer |
| --- | --- | --- |
| RQ1 | D1–D5 | Map clinical tasks, users, inputs, outputs, model roles, grounding, tools and coordination. |
| RQ2 | D6–D9 | Describe evaluated outcomes and safety evidence by study design and observed stage of clinical use. |
| RQ3 | D10–D11 and supporting methods and outcomes | Compare baseline and ablation designs. Examine within-report results in light of whether the model is held constant or varied. |
| RQ4 | D9, D12–D13 and supporting reporting fields | Describe model rationale, configuration, hosting, validation and clinician control, including what the reports leave unspecified. |

## Interpretation rules

A same-model baseline or ablation is a comparison design, not automatic evidence of a positive or isolated agentic benefit. Assess the evaluated contrast, data, outcome and protocol before interpreting any difference. Testing several backbones does not establish consistent performance without the corresponding results.

Not Reported is a reporting status; it does not establish that a capability or safeguard was absent. Hosting and configuration descriptions do not by themselves demonstrate security or successful reproduction. Counts describe the selected reports, rather than prevalence across the field.

The D3 revision, source checks and independent coding remain documented research tasks. Their status does not change the agreed questions. [Paper_Draft.md](Paper_Draft.md) contains the initial manuscript text.
