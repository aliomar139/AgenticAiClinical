# Final five proposed additions

**Final decision: use the five additions below for our review.** They are integrated as AD01–AD05 in the framework and extraction workbooks. The selection is settled; earlier lists are archived.

These are our proposed comparison additions. Their contribution is the focused comparison of clinical findings; this decision does not claim that the broad concepts were never discussed before. We will not replace this list during routine work. A change requires your request or verified source evidence that invalidates a selection.

**These five selections have actual findings from the supplied research papers. The entries below are filled; you do not need to run tests to produce them.** They describe specific comparisons for our review, rather than administrative information about studies.

| Final proposed addition | Result already available | Source |
| --- | --- | --- |
| **Preservation of clinical meaning** | Admission-chronology discrepancies in **12/27 paired discharge reports (44%)**, involving wrong or missing dates or care pathways in AI reports. | [Trejo, PDF p. 11](../papers/non_reviews/secondary_clinical_llm/pdf/R0140_Trejo_Omenaca_2025_leave_as_fast_as_you_can_using_generative_ai_to_automate_and_accelerate_hospital_discharge_reports.pdf#page=11) |
| **Human–AI error complementarity** | Among cases with at least one clinically significant error, **72.7% in MIMIC-CXR and 59.7% in IND1** had errors in only one report source. | [Tanno, PDF p. 7](../papers/non_reviews/secondary_clinical_llm/pdf/R0138_Tanno_2024_collaboration_between_clinicians_and_visionlanguage_models_in_radiology_report_generation.pdf#page=7) |
| **Model-provider diversity in agent teams** | On 40 MME cases, the mixed-provider team had **40% Recall@1**, versus **35%** for the best single-provider teams. | [Yuan, PDF p. 4](../papers/non_reviews/primary_agentic/pdf/R0115_Yuan_2026_do_mixed_vendor_multi_agent_llms_improve_clinical_diagnosis.pdf#page=4) |
| **Dependence on the clinical scoring method** | On the same MME subset, the mixed-provider score was **40% under the original grading protocol and 30% under BioLORD**. It remained ahead of the single-provider teams under both protocols. | [Yuan, PDF p. 4](../papers/non_reviews/primary_agentic/pdf/R0115_Yuan_2026_do_mixed_vendor_multi_agent_llms_improve_clinical_diagnosis.pdf#page=4); [Yuan, PDF p. 8](../papers/non_reviews/primary_agentic/pdf/R0115_Yuan_2026_do_mixed_vendor_multi_agent_llms_improve_clinical_diagnosis.pdf#page=8) |
| **Dependence on evaluator context** | For IND1, India-based raters found fewer clinically significant errors in AI than original reports; US-based raters showed the **reverse pattern**. | [Tanno, PDF p. 6](../papers/non_reviews/secondary_clinical_llm/pdf/R0138_Tanno_2024_collaboration_between_clinicians_and_visionlanguage_models_in_radiology_report_generation.pdf#page=6) |

Recall@1 is the paper's reported measure of whether the correct diagnosis ranks first. The scoring-method result shows that grading changes the measured score; it does not show the model became worse. Error-overlap percentages concern cases already containing a reported error, not all patients. Non-overlap does not prove that combining human and AI outputs improves care.

The clinical-meaning dimension also has qualitative findings: [Gülegen, PDF p. 7](../papers/non_reviews/secondary_clinical_llm/pdf/R0121_Gulegen_2026_ai_generated_documentation_of_psychiatric_interviews_a_proof_of_concept_study.pdf#page=7) describes omitted negative history/context, and [Grolleau, PDF p. 6](../papers/non_reviews/secondary_clinical_llm/pdf/R0122_Grolleau_2026_physician_reported_safety_outcomes_of_ai_generated_hospital_course_summaries.pdf#page=6) reports incomplete conveyance of diagnostic uncertainty. These are filled findings without a separate numerical rate for those subtypes.

## What is new compared with our selected reviews?

The proposed additions concern specific comparisons. Their broader subjects already appear in reviews:

| Selected comparison | Related review coverage | Proposed narrower focus |
| --- | --- | --- |
| Clinical meaning preservation | Chen discusses negation failures; Yao discusses temporal links. | Which clinical qualifiers survive transformation into generated documentation. |
| Human–AI error complementarity | Artsi discusses oversight and over-reliance. | Human-only, AI-only and shared error cases under a matched comparison. |
| Provider diversity | Muqoddam discusses correlated model errors. | Single-provider versus mixed-provider teams, with configuration and capability differences recorded. |
| Clinical scoring dependence | Xu explicitly discusses evaluator reliability and inconsistent scoring. | Whether the same clinical system comparison retains its score advantage under different grading protocols. |
| Evaluator context | Chen discusses evaluator populations; Xu discusses evaluator reliability. | Whether different clinician groups reach different conclusions about the same output pool. |

**Research results are available for all five; complete novelty is not established.** I did not locate these exact focused comparisons as standalone synthesis dimensions in the targeted review checks. That supports treating them as candidate synthesis gaps, not claiming that the broad topics were never mentioned.

The filled assessment contains seven paper–dimension entries from five distinct research papers. These are confirmed examples, not evidence of frequent reporting across the 46 papers or the future PRISMA set. The five additions are integrated in the main framework, both extraction forms and supporting documents. [Assessment data](evidence/Five_Selected_Comparison_Features_and_Evidence.json) preserves each finding, denominator, source passage, overlap with existing fields and review limitation.
