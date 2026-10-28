# Clinical LLMs and agents

This project builds a framework for comparing LLM and agent applications in clinical healthcare, especially consultations and clinical workflows. It follows the professor's systematic-review method: group specific features into dimensions, define how to extract each one, then fill those fields from original research papers.

## Current progress

Updated 28 October 2026.

1. **Review mapping completed at a first-pass level.** The working pool has 49 clinical/focused review candidates within a 73-family register. Full quality appraisal remains pending.
2. **Feature definitions refined.** The form follows the professor's structure and contains 89 comparison rows plus twelve paper-information fields. Some rows describe alternatives or apply only to particular systems.
3. **Earlier pilot retained locally.** Seven original papers were tested using a previous form; those marks have not been copied into the revised categories.
4. **New paper testing is next.** There are 76 candidate-paper Markdown texts to screen for publication type, clinical relevance and duplicate versions before applying the current framework.

## Working files

| Location | Purpose |
| --- | --- |
| [Feature dictionary](research/dimensions.md) | Dimensions, specific features, definitions and filling rules. |
| [Review collection](research/review_collection.md) | Review candidates, scope and unresolved source questions. |
| [Paper library](papers/README.md) | Current working review set and original-study candidate location. |
| [Review texts](reviews_md/INDEX.md) / [original-study candidates](non_reviews_md/INDEX.md) | Source Markdown for extraction. |
| research/evidence | [Current framework evidence](research/evidence/framework.json) and [source registry](research/evidence/review_registry.json). |

## How the comparison works

Category rows record what applies, while descriptive rows hold values such as model names, users and settings. Evaluation rows record the measure and result. A paper can use text without images, or one agent without a team; it does not need every option to fit the framework.

Keep Not reported separate from Explicitly no and Not applicable. Distinguish simulations and retrospective evaluations from observed clinical use, and do not treat a proposed safeguard as an implemented one. Features need support within the relevant type of system rather than appearing in every paper.

## Local reference material

Git excludes the raw PDF collections, professor reference workbooks, local handoff notes and archive. The archive preserves superseded frameworks, earlier pilots, old search exports and source PDFs. The sources directory was retired because the current work uses the supplied source texts and source registry.

The professor's reference collection remains under systematic-review-health/Health Systematic Review_O locally. Both its workbook and the older root workbook stay unchanged. Git tracks the 49 canonical working review PDFs under papers/selected_reviews so team members can inspect the same sources. Once original-study screening identifies the papers to use, add their PDFs to the curated paper library too. Raw downloads and superseded versions stay in ignored folders.
