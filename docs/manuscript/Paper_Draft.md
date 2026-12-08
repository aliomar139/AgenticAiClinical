# Clinical Large Language Model Agents

## Evaluation at the point of decision

A patient reaches primary care with back pain. An agent can see the history and decide whether to request further information or suggest an action. Tests come back later. If an evaluation supplies those results at the start, it answers a question about a later point in care. Ji et al. evaluated the same diagnostic workflow at four workup stages and reported how often the agents offered a definite answer. [Primary study, Table 5](https://doi.org/10.1038/s41746-026-02372-4).

We audit clinical-agent reports on two questions. The main question concerns the decisions the evaluations support given when patient information became available and what outcome the study scored. The second concerns what a reader can recover about shared errors when an agent and an alternative answer the same cases. Ren et al. distinguish static and interactive reasoning designs, while Ruhrberg Estévez et al. propose assessing actions and trajectories. Chow and Li and Amoei et al. discuss paired error evaluation. The contribution of this review is to count what the published results establish across the retained clinical-agent reports. [Ren et al.](https://doi.org/10.1002/inm3.70056) · [Ruhrberg Estévez et al.](https://doi.org/10.1371/journal.pmed.1005170) · [Chow and Li](https://doi.org/10.3390/info17111082) · [Amoei et al.](https://arxiv.org/abs/2610.25279).

## Review methods

We searched PubMed and IEEE Xplore through 13 November 2026 and retained 85 reports. A detailed comparison used 40 reports selected for fuller descriptions, coded across 13 dimensions. The two descriptive, post hoc audits used all 85. The decision-time ledger records the intended decision, patient evidence available at the time and what the study scored. The shared-error ledger fixes one contrast per report and records exact paired counts, compatible bounds or the reason neither is available. The benchmark tables keep the reported scoring rules and denominators. [Selection](../../Agentic_AI_Clinical/Prisma.pdf) · [Decision-time ledger](../research/Clinical_Agent_Decision_Time_Evidence.csv) · [Shared-error ledger](../research/Clinical_Agent_Shared_Error_Evidence.csv).

## Decision-time results

Of 61 reports with an eligible clinical decision evaluation, 19 documented an input timing rule. Fourteen used staged or interactive inputs and five of those scored a clinical action within that evaluation. Two evaluated information gathering in real encounters. The other 24 retained reports comprised 21 outside the decision-time audit scope and three unresolved.

In the history-only stage of the SpAgents evaluation, 83.33% of definite answers were correct and 8.26% of all assignments received a correct definite answer. After MRI the latter reached 85.32%. The difference between the two history-stage numbers records how often the agent gave an answer; the study did not score whether a decision to defer was appropriate. HemaGuide illustrates a different design. It supplied the case document before the tumor board and scored agreement with the blinded board's later decision. [Decision-time audit and worked examples](../research/Clinical_Agent_Decision_Time_Audit.md).

## Shared-error results

Seventy-nine reports had a common-input scored comparison. The selected contrast yielded linked joint counts in nine reports. Another was exact because one arm made zero errors. Twenty-four supported a range and 45 lacked an exact count or a range. A narrower scope produced six linked joint results from 74 comparisons.

On the 90 headache vignettes, the alternative answered 11 of 57 agent errors correctly and both arms missed 46. In the first released ADAM run, XGBoost got all eight agent misses right and ADAM got the one XGBoost miss right. The delirium article permits a range of zero to 20 correct CatBoost answers among 334 agent errors. These examples use different scoring units and are interpreted within each evaluation. [Shared-error audit and paired results](../research/Clinical_Agent_Contribution_Audit.md#full-85-report-shared-error-audit).

## Benchmark interpretation

In myeloma, the observed advantage narrowed from 4.3 percentage points against full context to 1.1 points against skill-matched retrieval. In the headache study, the direction of the Qwen-8B multi-agent comparison changed with the prompt. The frailty comparison separates imputed accuracy from observed missing outputs. On 214 matched AgentClinic–MedQA scenarios, tool-enabled OpenManus gained 43 correct cases and lost 24 relative to Llama-4. Published mean response times were 68.9 and 32.2 seconds. Each example retains its own cases and scoring conditions. [Full benchmark analysis](../../Agentic_AI_Clinical/paper/latex/paper.pdf).

## Implications and limits

For a system used before a workup is complete, record which evidence each arm can obtain and score the timing and appropriateness of the intended action. Report the final outcome separately if it answers a distinct question. Include deferrals, abstentions and failed outputs in the disposition of all assigned cases. When comparing two arms, report the four paired outcomes so readers can see how often an alternative handled a case correctly where the agent failed.

The counts describe reports and selected contrasts in this corpus. Some reports reuse patients, benchmarks or system families. The search covered two databases, the 40-report subset favoured fuller descriptions, and independent verification and formal appraisal are pending. [Full manuscript](../../Agentic_AI_Clinical/paper/latex/paper.pdf) · [Benchmark supplement](../../Agentic_AI_Clinical/paper/latex/benchmark_supplement.pdf) · [Presentation](../../Agentic_AI_Clinical/Presentation_Agentic_AI_Clinical_Final.html).
