# When clinical agent accuracy improves, which errors change?

**4 December 2026 · Pilot and review protocol draft**

**Research question.** On the same clinical cases, how does an agent change the number of missed true cases and false positives compared with its baseline? When one improves at the expense of the other, how large is the trade-off under different frequencies of the target condition and different follow-up burdens?

The [workflow risk guide](Clinical_Agent_Workflow_Risk_Guide.md) extends this pilot by identifying what changed in each comparison and quantifying newly introduced errors alongside net changes.

The pilot verifies **24 comparisons from seven reports**, including five of the selected 40. **15 of 22 comparisons with overall accuracy available improved on that measure.** Six of the 15 produced more false positives while detecting more true cases. Three missed more true cases while reducing false positives. Six improved both error rates, including one specificity difference of only 0.05 percentage points. These are descriptive differences at reported operating points. Shared cohorts and repeated model configurations limit independence. [Earlier contribution audit](Clinical_Agent_Contribution_Audit.md).

## Three cases to show the professor

| Same cases in both arms | Change in correct classifications | Change in missed true cases | Change in false positives |
| --- | ---: | ---: | ---: |
| **P21 preoperative frailty, Mistral**, 204 patients. Single model → agent | 119 → 169 | 79 → 15 | 6 → 20 |
| **P11 postoperative neurological complications, GPT-5 without added examples**, 230 patients. Single model → multidisciplinary workflow | 142 → 184 | 7 → 9 | 81 → 37 |
| **P21 frailty, Qwen 2.5 72B**, the same 204 patients. Single model → agent | 172 → 167 | 21 → 10 | 11 → 27 |

P21 uses observed counts from Supplementary Tables 5 and 7. Neither of these two model pairs had missing outputs. The Mistral workflow detected **64 additional frailty cases** and added **14 false positives**. The Qwen workflow detected **11 additional cases** while adding **16 false positives**, so its overall accuracy fell despite detecting more frailty. P11 counts are reconstructed from the common sample size and Table 2 rates. The reported accuracy rose from **61.74% to 80.00%** even though two additional cases were missed. This comparison gives descriptive point estimates. The paper did not find a statistically significant AUC difference for this matched comparison. [Frailty study](https://www.nature.com/articles/s44484-026-00012-8) · [Frailty supplement, Tables 5 and 7](https://static-content.springer.com/esm/art:10.1038%2Fs44484-026-00012-8/MediaObjects/44484_2026_12_MOESM1_ESM.pdf) · [Postoperative study, Table 2](https://www.jmir.org/2026/1/e91257).

## When the trade-off matters

**How common is the target condition in the group being assessed?** In P9’s external validation, 155 of 200 suspected patients had confirmed aortic dissection. For the Chinese-language DeepSeek-R1 agent and the ML ensemble comparator, the published sensitivity, specificity and accuracy uniquely reconstruct **61 additional cases detected and 26 additional false positives** in that benchmark. If the two workflows’ published rates stayed fixed, the scenarios below would follow. The three frequencies are illustrative. They represent neither estimated local prevalence nor measured outcomes. [P9, Table 2 and external validation](https://pmc.ncbi.nlm.nih.gov/articles/PMC13583947/).

| Assumed proportion with the condition | Additional cases detected per 1,000 | Additional false positives per 1,000 | False positives added per extra case detected |
| --- | ---: | ---: | ---: |
| 1% | 3.9 | 572.2 | 145.2 |
| 10% | 39.4 | 520.2 | 13.2 |
| 25% | 98.5 | 433.5 | 4.4 |

**What happens after a positive result?** An additional false positive may mean a short chart check, a referral, a diagnostic test or a treatment change. These have different burdens. The paper should identify the intended next action and separately record whether its actual frequency, cost or consequences were measured. A positive prediction is a potential alert. A completed test or harm event requires downstream evidence.

**What happens after a missed case?** A higher miss rate matters more when there is a time-sensitive action or when the agent is used as the first screen. How much it matters depends in part on whether a later clinical check can catch the miss. Decision analysis can use a range of relative harm weights. For P9 at 10%, equal modeled error burden occurs when the harm assigned to one missed case is **13.2 times** the harm assigned to one false positive. That number describes the comparison under a simple two-error model. Local clinical teams would have to justify the weights and validate the model’s rates before using them for a care decision. [Decision-analytic method](https://doi.org/10.1177/0272989X06295361) · [Spectrum and transportability](https://doi.org/10.1056/NEJM197810262991705).

## How to build the review around it

1. **Screen the 85 for a clinical binary decision.** Define the positive state in each task, such as confirmed condition or eligible patient–trial pair. Require a common evaluation cohort, reference, outcome and evaluation unit for both arms. Record if one arm uses extra information, human assistance or a different threshold. Keep component comparisons, whole-system comparisons and human-assistance comparisons distinguishable in interpretation.
2. **Record both error types and any unanswered cases.** Prefer the four direct counts of true positives, false negatives, false positives and true negatives. Alternatively use sensitivity and specificity with the case denominators or the published operating point. Confirm that rates, counts and denominator describe the same group. Record exclusions, failed outputs, abstentions and clinician routing. A complete-output sensitivity analysis can incorporate those cases where their reference labels and disposition are available.
3. **Show the two consequences together.** Report how many misses and false positives each workflow produced in the study and project both per 1,000 at justified scenario frequencies when rates permit. If one error falls and the other rises, report the exchange, such as false positives added per missed case avoided. Preserve both directions of the trade-off. Where possible, carry paired uncertainty and clinical settings through the analysis. Aggregate claims at the report or cohort-family level so one study’s repeated configurations cannot dominate.
4. **Report what the evidence supports clinically.** Check whether the alert led to action, whether false or missed positives produced observed effects, and whether the rates were externally validated. Rank the reliability of the evidence before drawing conclusions about tools or architecture. Use sensitivity or scenario analysis when frequency and consequences differ. Keep score-only tasks outside the binary analysis unless the authors define and validate a comparable positive/negative decision threshold.

**What is distinct.** The closest agent reviews already discuss trade-offs, including individual blood-culture and triage examples. Decision-curve analysis and prevalence reweighting are established methods, and P9 itself reports prevalence-adjusted predictive values. The review contribution is to apply a consistent, same-cohort comparison to clinical-agent reports, document where headline improvement coincides with more misses or false positives, and quantify the trade-offs at the reported operating points. [Closest review](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1997557/full) · [Clinical value scoping review](https://www.mdpi.com/2227-9032/14/22/3979).

## Verified pilot inputs

Rates below are percentages. The change in misses is per 100 reference positives. The change in false positives is per 100 reference negatives. Positive change means more errors. The two frailty rows use the observed confusion matrices. The general trial-matching scores give F1 and class-specific rates, with no directly comparable printed accuracy for those two contrasts. They remain outside the 22-comparison accuracy denominator.

| Report | Comparison context | Sensitivity, baseline → agent | Specificity, baseline → agent | Accuracy change in points | Change in misses per 100 positives | Change in false positives per 100 negatives |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| P9 | Internal, DeepSeek R1 English | 98.30 → 76.90 | 86.80 → 94.30 | −12.60 | +21.40 | −7.50 |
| P9 | Internal, DeepSeek R1 Chinese | 98.30 → 91.00 | 86.80 → 92.50 | −3.40 | +7.30 | −5.70 |
| P9 | Internal, GPT-3.5 | 98.30 → 91.70 | 86.80 → 79.30 | −6.90 | +6.60 | +7.50 |
| P9 | Internal, GPT-4o | 98.30 → 83.50 | 86.80 → 92.50 | −8.60 | +14.80 | −5.70 |
| P9 | Internal, Claude 3.5 | 98.30 → 81.80 | 86.80 → 94.30 | −9.20 | +16.50 | −7.50 |
| P9 | External, DeepSeek R1 English | 44.50 → 74.80 | 86.70 → 33.30 | +11.50 | −30.30 | +53.40 |
| P9 | External, DeepSeek R1 Chinese | 44.50 → 83.90 | 86.70 → 28.90 | +17.50 | −39.40 | +57.80 |
| P9 | External, GPT-3.5 | 44.50 → 86.50 | 86.70 → 20.00 | +17.50 | −42.00 | +66.70 |
| P9 | External, GPT-4o | 44.50 → 76.10 | 86.70 → 53.30 | +17.00 | −31.60 | +33.40 |
| P9 | External, Claude 3.5 | 44.50 → 58.70 | 86.70 → 75.60 | +8.50 | −14.20 | +11.10 |
| P11 | DeepSeek V3, no context | 70.00 → 66.67 | 56.50 → 80.00 | +20.00 | +3.33 | −23.50 |
| P11 | DeepSeek V3, with context | 66.67 → 70.00 | 81.50 → 86.50 | +4.78 | −3.33 | −5.00 |
| P11 | GPT-5, no context | 76.67 → 70.00 | 59.50 → 81.50 | +18.26 | +6.67 | −22.00 |
| P11 | GPT-5, with context | 70.00 → 80.00 | 83.50 → 87.00 | +4.35 | −10.00 | −3.50 |
| P12 | AI-assisted physicians vs unaided | 64.70 → 70.60 | 61.40 → 63.90 | +3.00 | −5.90 | −2.50 |
| P21 | Qwen 2.5 72B | 85.91 → 93.29 | 80.00 → 50.91 | −2.45 | −7.38 | +29.09 |
| P21 | Mistral-small 3.1 24B | 46.98 → 89.93 | 89.09 → 63.64 | +24.51 | −42.95 | +25.45 |
| P26 | Trial matching vs GPT-4 zero-shot | 48.00 → 83.75 | 50.00 → 83.59 | — | −35.75 | −33.59 |
| P26 | Trial matching vs GPT-4 chain of thought | 67.00 → 83.75 | 69.00 → 83.59 | — | −16.75 | −14.59 |
| P82 | Agent vs expert-designed prompt, re-adjudicated validation | 82.00 → 62.00 | 93.00 → 98.00 | −2.00 | +20.00 | −5.00 |
| P105 | MIMIC-III, GPT-4 | 79.35 → 73.11 | 59.89 → 81.43 | +13.40 | +6.24 | −21.54 |
| P105 | CRADLE, GPT-4 | 59.05 → 62.88 | 36.33 → 71.72 | +28.80 | −3.83 | −35.39 |
| P105 | MIMIC-III, GPT-3.5 | 63.73 → 74.49 | 80.93 → 80.98 | +3.00 | −10.76 | −0.05 |
| P105 | CRADLE, GPT-3.5 | 54.56 → 58.31 | 36.96 → 68.83 | +25.80 | −3.75 | −31.87 |

Table source locations. [P9 Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13583947/) · [P11 Table 2](https://www.jmir.org/2026/1/e91257) · [P12 Figure 5A](https://doi.org/10.1016/j.xcrm.2026.102986) · [P21 Supplementary Tables 5 and 7](https://static-content.springer.com/esm/art:10.1038%2Fs44484-026-00012-8/MediaObjects/44484_2026_12_MOESM1_ESM.pdf) · [P26 Table 1](https://doi.org/10.1016/j.esmorw.2026.100706) · [P82 Table 4](https://www.nature.com/articles/s41746-025-02324-4/tables/4) · [P105 Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12099430/).

For scenario frequency `p` expressed as a proportion, additional detections per 1,000 are `1,000 × p × (agent sensitivity − baseline sensitivity)`. Additional false positives are `1,000 × (1 − p) × (baseline specificity − agent specificity)`. Rates are held fixed in these calculations. With added detections and added false positives, dividing the second quantity by the first gives the modeled false positives added per miss avoided. The recovered counts that match all reported rates are P9 baseline `TP=69, FN=86, FP=6, TN=39` and agent `TP=130, FN=25, FP=32, TN=13`, and P11 GPT-5 baseline `TP=23, FN=7, FP=81, TN=119` and team workflow `TP=21, FN=9, FP=37, TN=163`.

### Limits that affect the next extraction

- **Concentration.** P9 contributes ten of 24 comparisons and five of the six higher-accuracy comparisons with increased false positives. Removing P9 leaves ten accuracy gains. One adds false positives, three add misses and six improve both rates by their point estimates. A full synthesis needs cohort-aware counting and clinical context. It should avoid pooled frequencies across these selected examples.
- **Denominator checks.** P21 has four further model pairs with incomplete outputs in at least one arm. Their reported imputed accuracy and observed complete-output confusion tables answer different questions. P11 reports two nonconsensus cases in the GPT-5 team-plus-context arm. The displayed summary rates are retained and the nonconsensus disposition should be tracked in the review. P77’s Table 2 accuracy, precision and recall reconstruct 72 reference-positive cases if N is 300, while its methods say 111. P43 reports 80% to 85% overdose accuracy and 90% to 79% recall in Table 2, but its Table 3 paired counts could not be reconciled with those reported differences on a common denominator. P77 and P43 stay outside this numerical pilot. [P77](https://pmc.ncbi.nlm.nih.gov/articles/PMC12919426/) · [P43](https://doi.org/10.1371/journal.pdig.0001174).
- **Thresholds.** P11 selected the cutoff separately for each configuration on the evaluation cohort by maximizing the Youden index. Its errors reflect team deliberation together with each configuration’s fitted cutoff. [P11 Statistical Analysis and limitations](https://www.jmir.org/2026/1/e91257).
- **Transportability.** Changing how many true cases occur can change the expected alert burden even with fixed rates. Real settings can also have different severity, referral patterns and thresholding, which can change the rates themselves. Prefer published external results and plausible audited prevalence for the intended setting. Use illustrative values without treating them as a real hospital’s forecast. [Spectrum effect](https://doi.org/10.1056/NEJM197810262991705).

This pilot establishes feasibility from published comparison tables. It is a targeted extension of the earlier audit, with five selected and two other reports. A complete eligibility count across the 85, study-level certainty assessments, and validation of clinical consequences remain open.
