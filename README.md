# Clinical LLMs and agents

**Open [Working_V1.xlsx](outputs/Working_V1.xlsx). Start with Feature results.** This is the main framework and extraction workbook.

## How to use the framework

For each paper, fill in the common features and the features relevant to its topic. A paper may need more than one topic section.

| Section | When to use it |
| --- | --- |
| Shared core | Every paper. Record its clinical purpose, users, data, system and study methods. |
| LLM design and interaction | Record model training, outside knowledge, languages, conversation and explanations when relevant. |
| Agents, tools and actions | Record agents, tools, steps, memory and actions. A fixed sequence of steps can also use tools. |
| Clinical workflow and deployment | Record how the system fits into care, including consent, adoption, security, responsibility and resources. |
| Output and task evaluation | Record how the paper measures answer quality or task performance. |
| User and patient effects | Record effects on clinicians, users or patients, such as workload, wellbeing and health outcomes. |

Version 1 has 61 comparison rows across nine dimensions: 23 common and 38 specialized. Some rows group related features or possible values, so 61 is not a count of individual features. Record each part of a grouped row separately. Two extra details, frequency of use and length of each interaction, remain supplementary because we have not established their links to the eligible reviews.

Keep a useful specialized feature even if few papers report it. Reporting counts help describe the pilot; they do not decide which features stay. If a paper does not measure something, that alone does not make it Not applicable.

## Current standing

1. We drew candidate features from the selected review library: 27 clinical-review candidates and one historical survey used only for context.
2. We tested how well the features describe 46 clinical research papers. Some source readings and missing values still need checking.
3. The Version 1 feature design is finalized. All 89 original candidates have a decision and reason; 87 appear in the main framework and two remain supplementary.
4. Formal searching, eligibility rules and PRISMA screening come next. The 46 pilot papers are a practice set, not the final included studies. A separate reader still needs to check the evidence.

To use the workbook:

1. Read Feature results for the final features, groups and recording rules.
2. Use Extraction form for each paper and system setup. Enter each component's value, evidence status and source page separately.
3. Open Candidate audit, columns S and T, to see why each original candidate was kept, grouped or made supplementary.

The form is manual. Filling it does not update the existing pilot matrix.

## Supporting files

The updated [taxonomy and dimension matrix](docs/dimension_matrix.docx), [review values](docs/step3_review_values_table.xlsx) and [review comparability](docs/review_comparability.xlsx) keep the supplied originals' layouts. They describe the review library. The original templates are in `docs/reference/`; [docs/README.md](docs/README.md) explains which copies to use.

| Location | Purpose |
| --- | --- |
| [research/dimensions.md](research/dimensions.md) | Feature definitions and instructions for filling the form. |
| [research/pilot_results.md](research/pilot_results.md) | Candidate decisions, reporting counts and limits of the pilot. |
| [research/evidence/](research/evidence/README.md) | Underlying data, source evidence and CSV files. |
| [papers/](papers/README.md) | Source papers and protected reference files. |
| `archive/` | Local backups, checks and older versions. |

We kept all original IDs and evidence. Version 1 is ready to use as a working design, but full extraction and independent checking remain unfinished. Future papers may need new values or justified changes; record those changes as you work.

Next: draft the search strategy and eligibility rules for PRISMA. The local HANDOFF.md contains the restart notes. Changes remain uncommitted; cleanup did not commit or push anything.
