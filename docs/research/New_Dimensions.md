# Dimensions D10–D13

Decided 27 November 2026. D10–D13 replace the five earlier candidate dimensions (D10 clinical meaning preservation, D11 human–AI error complementarity, D12 model-provider diversity, D13 scoring-method dependence, D14 evaluator-context dependence). Those applied to between 0 and 4 of the 40 reports.

## Selection rule

D1–D9 come from the background reviews. The added dimensions had to meet two conditions:

1. **New relative to the reviews.** At most one of the 27 reviews in [paper/SLRs](../../Agentic_AI_Clinical/paper/SLRs/) codes the aspect per study.
2. **Present in at least half of the selection.** The aspect is reported in at least 20 of the 40 reports.

Review coverage was screened by keyword search of the 27 review PDFs (reference lists removed), followed by reading the matched passages. [Review_Coverage_Scan.csv](Review_Coverage_Scan.csv) lists every aspect tested, its review coverage, its report count and the decision. The screen is not a full framework mapping. [Review_Comparison_Worklist.csv](Review_Comparison_Worklist.csv) still needs page-level reading before the paper states novelty without qualification.

## The four dimensions

| Code | Dimension | Question asked of each report | Categories | Present in |
| --- | --- | --- | --- | ---: |
| D10 | Attribution of agentic gain | Is the agent compared with the same LLM without the agent components? | Same-model baseline or ablation; baseline uses a different or unreported model; no baseline without the agent design | 31/40 |
| D11 | Backbone model comparison | Is the same system run on two or more LLMs? | Same system run on several LLMs; several LLMs, not swapped within one system; single LLM; Not Reported | 27/40 |
| D12 | Model hosting | Where does the LLM of the evaluated system run? | Local / on-premise; cloud API; web chat interface; mixed hosting; Not Reported | 26/40 |
| D13 | Model choice and configuration reporting | Do the authors say why they chose the model, and report its settings? | Rationale and configuration reported; rationale only; configuration only; Not Reported | 27/40 |

"Present" means a qualifying statement or design exists. For D10 that is any baseline without the agent design; for D11, two or more LLMs; for D12, a stated hosting mode; for D13, a rationale or a configuration.

## Category counts

| D10 | Reports | D11 | Reports | D12 | Reports | D13 | Reports |
| --- | ---: | --- | ---: | --- | ---: | --- | ---: |
| Same-model baseline or ablation | 23 | Same system on several LLMs | 16 | Local / on-premise | 12 | Rationale and configuration | 12 |
| Different or unreported model | 8 | Several LLMs, not swapped | 11 | Cloud API | 11 | Rationale only | 7 |
| No baseline | 9 | Single LLM | 11 | Web chat interface | 1 | Configuration only | 8 |
| | | Not Reported | 2 | Mixed hosting | 2 | Not Reported | 13 |
| | | | | Not Reported | 14 | | |

In the 34 reports of the 12-month window, after the 16 December coding check: D10 21 / 6 / 7; D11 14 / 9 / 9 / 2; D12 local 11, cloud API 9, mixed 2, Not Reported 12; D13 rationale and configuration 11, rationale only 6, configuration only 8, Not Reported 9. The table above gives the counts at adoption, over 40 reports. The current registry is [Selected_Reports_34.csv](Selected_Reports_34.csv).

Report-level codes, evidence and PDF pages are in the [full taxonomy](../../Agentic_AI_Clinical/Full_taxonomy.xlsx) (rows 29–36) and the [Yes/No form](../../Agentic_AI_Clinical/Full_taxonomy_Form.xlsx) (rows 83–99). The registry is [Selected_Reports_40.csv](Selected_Reports_40.csv).

## Coding rules

- **D10.** A baseline counts as same-model only when the paper states or shows that the same LLM is used without the agent components. If the agent's own LLM is not named, a comparison with other LLMs is coded "different or unreported model" (P22, P23, P30, P38).
- **D11.** Different sizes of one family count as different LLMs (P36). Models used only for data construction or as external comparators are coded "several LLMs, not swapped".
- **D12.** The hosting of the evaluated system is coded; comparator hosting is recorded in the evidence. A statement that a model *can* be deployed locally is not coded as local hosting (P12, P21, P33).
- **D13.** Configuration means decoding settings (such as temperature) or a dated model version or access period. Settings used only to generate training data are not coded (P67). Configuration stated to be in a supplement is coded with that qualification (P26).

## Notes from coding

- **P57.** The earlier D4 entry says the base LLM is not reported, but PDF p. 2 names a Tongyi Qianwen framework. D11 records this; the D4 cell was not changed.
- **P98.** The earlier author-rationale field said Not Reported, but PDF p. 8 states that GPT-4 is regarded as best-in-class for proof-of-concept purposes. The author-rationale cells (Full taxonomy AS45, Models sheet, Form row 111) were updated to match D13.
- **Methods after the reference list.** P9, P12 and P14 print part of their methods after the reference list (journal STAR Methods sections). D12 and D13 evidence for these reports cites those pages (P9 pp. 14 and 16; P12 pp. 21–25; P14 pp. 15 and 17).

## Status

Single-coder extraction from the PDF text. On 16 December 2026 a second-reviewer check covered ten reports in full and the other 24 on error-prone codes; the resulting corrections are listed in [coding_corrections_2026-12-16.csv](../verification/coding_corrections_2026-12-16.csv). Full independent second coding remains pending. The workbooks before this change are kept in [archive/2026-11-27_before_new_dimensions](../../archive/2026-11-27_before_new_dimensions/).
