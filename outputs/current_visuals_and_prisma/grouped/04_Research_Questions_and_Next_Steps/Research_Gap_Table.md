# Candidate research gaps and extracted examples

All five additions have 0/23 mapped Yes values in the retained review register. This is a limitation of the current mappings, not proof that reviews omit the concepts or that these questions are entirely novel.

| Addition | Extracted example | Limitation | Candidate synthesis question |
| --- | --- | --- | --- |
| AD01 Clinical meaning preservation | R0140: 12/27 paired discharge reports had chronology discrepancies (44%); qualitative examples in R0121 and R0122. | Small samples and differing qualifier definitions. | Which clinical qualifiers survive transformation into generated documentation? |
| AD02 Human-AI error complementarity | R0138: among cases with a clinically significant error, 72.7% in MIMIC-CXR and 59.7% in IND1 had errors in only one report source. | Conditional denominator; non-overlap does not prove that combined review improves care. | Which errors are human-only, AI-only or shared on matched cases? |
| AD03 Model-provider diversity | R0115: mixed-provider Recall@1 40%, best single-provider teams 35%, on 40 MME cases. | Small case set; model capability and configuration can confound vendor comparisons. | Does provider diversity change performance under matched configurations? |
| AD04 Scoring-method dependence | R0115: the same mixed-provider outputs scored 40% under the original grading protocol and 30% under BioLORD; rank advantage remained. | Different grading, not a deterioration of the model. | Does a comparative advantage persist under different grading protocols? |
| AD05 Evaluator-context dependence | R0138: India-based and US-based raters reached opposite comparative error patterns on IND1. | Two evaluator cohorts; context alone is not established as the cause. | How do evaluator groups judge the same output pool? |

Source passages and denominators: [Five comparison features evidence](../../../../research/Five_Comparison_Features_Evidence.md). Examples have not undergone a fresh independent extraction check during this output review.
