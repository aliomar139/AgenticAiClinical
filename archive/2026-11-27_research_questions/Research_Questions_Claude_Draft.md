# Research questions (draft)

Draft of 27 November 2026 for the forty-report paper. The four questions keep the structure of the project's earlier RQ1–RQ4 and are tied to the thirteen-dimension taxonomy (D1–D9 from the background reviews, D10–D13 added). The unit of analysis is the report (n = 40). The numbers below are current single-coder extraction counts, to be rechecked after second coding.

## Overview

| RQ | Question | Dimensions | Supporting fields |
| --- | --- | --- | --- |
| RQ1 | Which clinical tasks, users and care settings do LLM-based agents address, and what information do they receive and produce? | D1, D2, D3, D6 | Datasets: names, sample, data access |
| RQ2 | How are the agents built (models, knowledge, tools, organisation, model choice and hosting), and what control do clinicians keep? | D4, D5, D9, D11, D12, D13 | Models: adaptation, planning, memory, tools, collaboration, human control, privacy and safety |
| RQ3 | How are the agents evaluated, which outcomes are measured, and how often can a reported improvement be attributed to the agent design rather than the underlying model? | D6, D7, D8, D9, D10, D11 | Benchmarking: reported findings, limitations |
| RQ4 | Which reporting gaps limit the interpretation and reproducibility of reported performance, safety and oversight? | D9, D10, D12, D13 | Datasets: split, external validation; Benchmarking: compute, reporting issues |

## RQ1. Clinical scope

**Which clinical tasks, users and care settings do LLM-based agents address, and what information do they receive and produce?**

- **RQ1a. Tasks and users (D1).** Ten task groups. Diagnostic reasoning (9) and treatment recommendation (9) are the largest, followed by documentation and report quality (6), patient education and support (5) and risk prediction (4).
- **RQ1b. Inputs (D2).** Clinical text alone (17) or with tables (11). Images appear in 8 reports and voice in 2.
- **RQ1c. Outputs and interaction (D3).** Diagnostic or management decisions dominate (19). D3 overlaps strongly with D1 (Dimension_Review.md), so this sub-question should report output form and interaction separately once the D3 revision is done.
- **RQ1d. Setting of use (D6).** 15 retrospective, 13 clinician case evaluations, 2 prospective silent, 10 in clinical practice.

Answer with a task-by-input table and a short profile per task group. Do not read the counts as prevalence in the field; the forty were selected for completeness of reporting.

## RQ2. System design, model choice and clinician control

**How are the agents built (which LLMs, knowledge sources and tools they use, how the agents are organised, why the models were chosen and where they run), and what control do clinicians keep over system actions?**

- **RQ2a. Models and knowledge (D4).** 24 LLM workflows, 12 LLM plus specialised models, 4 neuro-symbolic.
- **RQ2b. Organisation and control (D5 and mechanism fields).** 12 single tool-using agents, 13 role-staged teams, 7 dynamic teams, 4 hybrid symbolic teams. Separate fixed sequencing from model-directed control.
- **RQ2c. Backbone use (D11).** 16 reports run the same system on several LLMs; 11 use several LLMs in different roles or as comparators; 11 use one LLM; 2 do not name it.
- **RQ2d. Where the model runs and why it was chosen (D12, D13).** 12 local or on-premise, 11 cloud API, 2 mixed, 1 web interface; 14 not stated. A rationale for the model is given in 19 reports. Privacy or local deployment is the most common reason (8 of 19: P6, P12, P17, P18, P21, P36, P41, P50).
- **RQ2e. Clinician control (D9 and the human-control field).** Describe where clinicians review, approve or edit outputs, separately from safeguards that are only described.

Answer with an architecture-by-hosting profile table and worked examples. Link hosting to the privacy reasons the authors give, without treating local deployment as proof of security.

## RQ3. Evaluation and attribution of benefit

**How are the agents evaluated, which outcomes are measured, and how often can a reported improvement be attributed to the agent design rather than the underlying model?**

- **RQ3a. Design and data (D6, D7).** 28 use real clinical sources, 8 real plus constructed cases, 4 clinician-evaluated constructed cases.
- **RQ3b. Outcomes (D8, D9).** 20 mixed technical and clinical-process endpoints, 11 technical correctness only, 6 human-rated quality, 3 workflow or usability. 20 measure safety or error outcomes.
- **RQ3c. Attribution of the agentic gain (D10).** 23 reports compare the agent with the same LLM without the agent components (same-model baseline or ablation). 8 compare only with a different or unreported model, and 9 have no baseline without the agent design. P24 shows the problem directly: its agent uses GPT-5.0 while its baselines use GPT-4o and Gemini 2.0 Flash, and the authors state that model and architecture effects cannot be separated.
- **RQ3d. Dependence on the backbone (D11).** In the 16 reports that swap the backbone, extract whether the agent's advantage holds across models. P6 reports that the agent was not best with every backbone, and P36 that agents on small models did worse than plain LLMs of the same size.

This is the question where the paper adds most to existing reviews. Reviews report agent-versus-LLM gains; for example, *AI Agents in Clinical Medicine* reports a median 53% gain of single agents over base LLMs. None of them codes whether those comparisons hold the model constant. Answer with a D10-by-D11 table and within-report contrasts only, with no pooling across tasks or metrics.

## RQ4. Reporting gaps

**Which reporting gaps limit the interpretation and reproducibility of reported performance, safety and oversight?**

- **Attribution (D10).** 17 of 40 reports do not isolate the agent design from the model.
- **Hosting (D12).** 14 do not state where the model ran, which matters for privacy and for repeating the study.
- **Model choice and configuration (D13).** 13 give neither a reason for the model nor its configuration; 20 report decoding settings or a dated version.
- **Safety (D9).** 10 report neither safety outcomes nor safeguards.
- **Supporting fields.** Data access, train/validation/test splits, external validation and compute. The external-validation flag includes excerpts about planned work (Dimension_Review.md), so it must be checked against methods and results before it is reported.
- **Rarely reported aspects.** Run-to-run stability (about 12 of 40), external validation (about 10) and code or prompt release (about 10–12) were below the threshold for a dimension. They can be reported as gaps, with the counts marked as estimates until coded ([Review_Coverage_Scan.csv](../research/Review_Coverage_Scan.csv)).

Answer with a report-by-dimension evidence map that shows Not Reported cells explicitly. State that Not Reported means not reported, not absent.

## Changes from the earlier RQs

- RQ1 and RQ2 keep their scope; RQ2 now also asks why models were chosen and where they run (D12, D13).
- RQ3 adds the attribution question (D10, D11), which replaces the earlier retired candidates on scoring methods and evaluator context.
- RQ4 now rests on coded dimensions (D9, D10, D12, D13) rather than on the retired candidates, which applied to 0–4 reports.

## Open points for the team

1. Agree the final wording of the four questions.
2. Decide whether RQ3c/RQ3d is presented as the main contribution in the title and abstract.
3. Complete the D3 revision before writing RQ1c.
4. Extract the direction of backbone effects for the 16 D11 reports (needed for RQ3d).
5. Second-reader check of D10–D13 on a sample before results are written.
