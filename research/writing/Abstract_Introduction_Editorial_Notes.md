> Cohort/taxonomy amendment, 31 October 2026: the manuscript now uses 100 primary and 30 secondary active reports, with five eligibility holds outside extraction. Its original 94-item framework maps to 46 active groups; the 46-paper pilot stays historical. The older claim table below describes the previous draft. Current evidence: outputs/feature_extraction/Current_Extraction_Cohort.json and research/evidence/Active_Compact_Taxonomy.json. These numerical amendments do not add a completed clinical synthesis or final PRISMA flow.

# Abstract and introduction: source and editorial notes

These notes accompany [the manuscript draft](../../docs/Clinical_AI_Abstract_and_Introduction.md). They contain the outline, paragraph roles and evidence checks; they are not part of the manuscript.

## Paper story and section outline

- Open with concrete clinical uses and the need to understand how generated outputs enter care.
- Define agentic behavior operationally and explain the system components that need separate recording.
- Establish the comparison problem through differences in evaluation conditions and measured outcomes.
- Position the review against existing systematic reviews without claiming they omit every dimension of interest.
- State the scope and research questions, then describe the taxonomy and evidence recording rules.
- Introduce AD01-AD05 as focused comparative questions whose novelty and conclusions require evidence.

The paper's intended contribution is a clinical comparison framework linking architecture, workflow and evaluation evidence. It is a literature review and taxonomy, not a proposed clinical AI model or a demonstrated improvement in patient outcomes.

## The five supplied files

| File in the project root | Identified work | Material used |
| --- | --- | --- |
| `Bare_Demo_of_IEEEtran_cls_for_IEEE_Computer_Society_Conferences__1___Copy_1 (1).pdf` | Souha Al Katat, Chamseddine Zaki, Hussein Hazimeh, Ibrahim Bitar, Rafael Angarita and Lionel Trojman, *Natural Language Processing for Arabic Sentiment Analysis: A Systematic Literature Review* | Abstract; introduction on PDF pages 1-2; transition to review questions and extraction attributes on pages 2-3. |
| `Bare_Demo_of_IEEEtran_cls_for_IEEE_Computer_Society_Conferences__1___Copy_1.pdf` | Exact duplicate of the preceding file | Same 19 pages and SHA-256: `397a6d4cce777fbc9865b51b00324e1190ef440122da4963a1cdf2a9ea43e452`. Counted as one distinct work. |
| `Graph-based_federated_learning_approach_for_intrus.pdf` | Fouad Al Tfaily et al., *Graph-based federated learning approach for intrusion detection in IoT networks*, Scientific Reports, 2025 | Abstract; problem, limitations, proposed mechanism and contribution sequence on PDF pages 1-2. |
| `ihtc2014-ieee2014-CameraReady.pdf` | Hamid Mcheick, Hassan Sbeity, Hussein Hazimeh, Jihad Naim and Mohamed Alameh, *Context Aware Mobile Application Architecture (CAMAA) for Health Care Systems*, IHTC 2014 | Abstract and introduction on PDF page 1; concrete clinical context, architectural requirement and bounded proof-of-concept claim. |
| `profiles.pdf` | Hussein Hazimeh, Elena Mugellini, Omar Abou Khaled and Philippe Cudre-Mauroux, *SocialMatching++: A Novel Approach for Interlinking User Profiles on Social Networks* | Abstract and introduction on PDF pages 1-2; task definition, limitations of feature categories and explicit statement of the proposed comparison. |

The five files contain four distinct papers. No publication year was inferred for the undated copies.

The closest structural model is the Arabic sentiment-analysis SLR: a domain problem leads to review objectives, a stated paper scope and extraction attributes that answer the questions. The other works inform the progression from a concrete limitation to a specific contribution. The draft follows that progression with original wording. It does not reproduce inflated novelty claims, grammatical errors or promotional wording found in some samples. The professor's papers are structural references, not evidence for claims about present-day clinical LLM performance; they are therefore not inserted into the clinical bibliography merely to acknowledge stylistic inspiration.

## Paragraph roles and reverse outline

| Section / paragraph | Role | Message and connection |
| --- | --- | --- |
| Abstract | Opening, challenge, scope, method, contribution and limitation of interpretation | Clinical uses motivate comparison; documented search and framework development provide the current evidence-backed contribution. No final synthesis result is invented. |
| Introduction P1 | Opening / clinical motivation | Documentation and communication implementations require attention to output review, errors and workflow. |
| Introduction P2 | Definition / system design | Control over steps and tools supplies an operational basis for identifying agentic systems. It turns the clinical motivation into recordable architectural questions. |
| Introduction P3 | Challenge / evidence | Evaluation conditions affect how a reported score can be interpreted. It explains why architectural labels and isolated scores cannot complete the comparison. |
| Introduction P4 | Prior work / positioning | Existing reviews supply distinct but useful scopes. The present review connects architecture, workflow and evaluation through common recording rules. |
| Introduction P5 | Scope / method | State the date and language limits, actual search sources, separate evidence roles and unresolved report-to-study linkage. |
| Research-question list | Review objectives | Four questions connect clinical scope, agent organization, evaluation and gaps to the extraction framework. These are proposed manuscript formulations of the project's documented aims. |
| Introduction P6 after the list | Framework / method | Nine dimensions and explicit evidence states translate the questions into an extraction procedure; the 46-paper exercise concerns applicability. |
| Introduction P7 after the list | Focused contribution | AD01-AD05 specify comparisons; they do not establish whole-field novelty or beneficial effects. |
| Introduction P8 after the list | Contribution / intended use | Explain the framework's purpose in comparing compatible clinical tasks and settings. |

## Claim-evidence map

| Claim | Evidence | Status |
| --- | --- | --- |
| Clinical documentation and patient communication are evaluated applications, with implementation-dependent effects and variable output quality. | Hassan et al. [1], abstract and implementation evaluation; Artsi et al. [2], abstract and results. Saved source PDFs were inspected and bibliography checked against PubMed and the publisher. | Supported as a scoped description of the reviewed applications. No general clinical benefit or pooled effect is claimed. |
| Clinical agents may use tools or coordinate software agents. | Gorenshtein et al. [3], abstract and architecture descriptions. The consulted version is explicitly a preprint. | Supported as an architectural description. The draft does not imply peer review or clinical effectiveness. |
| Clinical LLM evaluation methods vary, and diagnostic comparisons depend on their case and comparator design. | Shool et al. [4], evaluation methods/results; Shan et al. [5], included-study characteristics and comparison groups. | Supported. No new quantitative prevalence or causal conclusion is inferred. |
| The review focuses on 2023 onward, English-language research; three executed database searches returned 2,172 records. | `outputs/Prisma/searches/PRISMA_Search_Strategy_Summary.txt`: PubMed 868 on 2026-10-28; IEEE Xplore 1,092 on 2026-10-28; SpringerLink 212 after Open Access filtering on 2026-10-29. | Supported by the project's recorded searches. Scopus was not run; the SpringerLink Open Access restriction is a coverage limitation. The draft does not claim unrestricted database coverage. |
| The current report sets contain 116 primary agentic and 24 separately assessed secondary clinical LLM reports. | Root `README.md`; current catalogue and extraction README; `outputs/Prisma/Secondary_Clinical_LLM_Selection.md`. | Supported as current report selection counts. They are not confirmed counts of independent investigations and are not presented as 140 reports all selected through one PRISMA flow. |
| The current framework is informed by 23 retained SLRs/meta-analyses. | `papers/Paper_Library_Catalogue.json`, selected review records; `docs/Review_Papers_Feature_Coverage.xlsx`. | Supported as the current retained cohort. Earlier development also used surveys; their observations were subsequently excluded from active review mappings. The manuscript does not claim every field has support from all 23 reviews or that all 94 items were derived solely from them. |
| The framework uses nine dimensions, with 94 recorded items including AD01-AD05. | `research/Clinical_AI_Taxonomy_Guide.md`; `research/evidence/Taxonomy_Feature_Definitions_and_Decisions.json`; the 94 feature rows in the extraction workbook. | Supported. Ninety-four includes 89 original candidate records, of which two are supplementary use details, plus five additions. It is not the number of grouped main questions. |
| An initial 46-paper exercise examined the framework's applicability. | `research/Pilot_46_Paper_Feature_Findings.md`; historical pilot workbook. | Supported as an applicability exercise. It is not independent validation, a risk-of-bias assessment or completed extraction of the current report sets. |
| Missing reporting, uncertainty, absence and inapplicability have different meanings. | Extraction instructions and taxonomy guide. | Supported as project coding rules. The rules do not resolve the current unverified source readings. |
| AD01-AD05 define focused comparisons of preserved meaning, error overlap, provider composition, scoring and evaluator context. | `research/Five_Comparison_Features_Evidence.md`; `research/evidence/Five_Selected_Comparison_Features_and_Evidence.json`. | Supported as definitions and planned synthesis questions. Whole-field novelty, prevalence and comparative benefit still need evidence. |
| PRISMA 2020 structures reporting of systematic reviews. | Page et al. [6], PRISMA 2020 statement. | Supported. PRISMA is not described as proof of methodological quality. The 2021 methods reference is outside the clinical evidence date restriction because it is reporting guidance. |
| The framework makes the comparison structure explicit and is intended to support synthesis within compatible settings. | Existing taxonomy, extraction rules and project objectives. | Supported as a description of the framework's purpose; improved synthesis reliability has not been experimentally established. |

## Self-review and resolutions

| Dimension | Skeptical review question | Resolution / remaining evidence |
| --- | --- | --- |
| Contribution | What does this add to the cited clinical reviews? | An explicit common comparison framework linking agent design, workflow and evaluation, plus five focused questions. The draft claims no first review, new clinical model, proven superiority or absence of these concepts in all earlier reviews. Comparative novelty still needs a systematic Related Work analysis. |
| Writing clarity | Does each paragraph have a defined task and connect to the next? | Reverse outline above follows clinical use, architecture, comparison difficulty, prior work, scope, questions, framework and focused comparisons. Terms are defined before use. |
| Experimental / evidential strength | Do the numbers imply verified clinical findings? | Only documented search, selection and framework-development counts appear. The 46-paper exercise is called an applicability exercise. All current extraction checks remain pending, so no new clinical-effect estimate or whole-set trend is reported. |
| Evaluation completeness | Can this abstract be submitted as the final SLR abstract? | No. Final appraisal, verified synthesis and relevant limitations must replace or extend the current framework-focused account. No fabricated results sentence or placeholder numerical effect was inserted. |
| Method soundness | Are search coverage, report linkage and methodological quality represented accurately? | Three databases are named; Scopus is not claimed. The report/study distinction is explicit. The draft makes no claim of protocol registration, completed independent screening, completed appraisal or full PRISMA compliance. Language and SpringerLink Open Access restrictions require reporting in Methods/Limitations. |

Clarity, paragraph flow, terminology consistency and the absence of unsupported clinical effect claims were checked. The clinical references carry numbered citations and DOI links. Proposed/context-only evidence was not promoted into a demonstrated capability or benefit.

## Humanizer and no-ai-slop editing pass

The initial prose was edited to remove generic growth claims, promotional adjectives, staged contrasts and repetitive transition sentences. Concrete examples concern consultation notes, messages, tool access and evaluation cases. Sentence length varies with the information being explained. No copied result, invented quotation or named-source claim was introduced to imitate the professor's style. No em dashes or en dashes are used in the manuscript prose.

The numbered research questions are retained because they define the review's scope. The nine dimensions and five additions are real project categories, not lists padded for rhythm. Bibliographic titles retain their published wording.

## Before submission

- Complete independent source checks and authenticate any flagged report metadata; link reports describing the same investigation.
- Complete design-appropriate critical appraisal and the synthesis. Report executed search dates, eligibility amendments, inaccessible reports, the English-language restriction and SpringerLink Open Access filtering in Methods/Limitations.
- Reconcile the final included set before replacing current report counts with final study/report totals.
- Add final findings to the abstract only after they can be traced to checked extraction and appraisal. A completed SLR abstract needs results, limitations and an evidence-based conclusion; the current draft does not supply those prematurely.
- The Hassan correction was checked in PubMed (PMID 41688086; DOI 10.1055/a-2790-1283). Its full text could not be retrieved from the publisher, and PMC lists availability from 2027-02-13. Check its content before submission; the draft uses only qualitative background claims shared by the consulted abstract, source PDF and other cited workflow literature, with no effect size from that review.
- Confirm the target venue, word limit and reference style. Add a paper roadmap only after the remaining manuscript sections are settled.
