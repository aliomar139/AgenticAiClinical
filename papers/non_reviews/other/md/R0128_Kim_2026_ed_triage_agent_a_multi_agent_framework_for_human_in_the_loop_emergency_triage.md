---
title: "ED-triage-agent: A Multi-Agent Framework for Human-in-the-Loop Emergency Triage"
first_author: "Kim"
year: 2026
doi: "10.1016/j.artmed.2026.103046"
study_type: "Empirical Study / Framework"
source_file: "../source/R0128_Kim_2026_ed_triage_agent_a_multi_agent_framework_for_human_in_the_loop_emergency_triage.html"
total_pages: 1
---

# ED-triage-agent: A Multi-Agent Framework for Human-in-the-Loop Emergency Triage

**Authors/First Author:** Kim  
**Year:** 2026  
**Study Type:** Empirical Study / Framework  
**DOI / Identifier:** 10.1016/j.artmed.2026.103046  
**Source HTML:** [R0128_Kim_2026_ed_triage_agent_a_multi_agent_framework_for_human_in_the_loop_emergency_triage.html](../source/R0128_Kim_2026_ed_triage_agent_a_multi_agent_framework_for_human_in_the_loop_emergency_triage.html)

---

ED-triage-agent: a multi-agent framework for human-in-the-loop emergency triage - ScienceDirect

JavaScript is disabled on your browser. Please enable JavaScript to use all the features on this page.


### Skip to main content



### Skip to article



### ScienceDirect



### My account



### Sign in



### View


PDF


### Download full issue



### Search ScienceDirect


International Journal of Medical Informatics

Volume 221

,

15 November 2026

, 106652

ED-triage-agent: a multi-agent framework for human-in-the-loop emergency triage


### Author links open overlay panel



### Karthick



### Sharma


a

,


### Harikrishnan



### Sivadas


b

,


### Christopher



### Edwards


c

,


### Naren



### Gunja


d

,


### Sandeep



### Reddy


a


### Show more



### Add to Mendeley



### Share



### Cite


https://doi.org/10.1016/j.ijmedinf.2026.106652


### Get rights and content



### View accessibility information



### Under a Creative Commons



### license



### Open access



### Highlights


•

First system for pre‑vital queue acuity from symptoms; two‑phase, five‑agent triage design.

•

Strong benchmark results with high sensitivity, low mis‑triage, and ablation showing multi‑agent benefit.

•

Revised scope, added safety agent, expanded evaluation, updated results, and strengthened limitations.


### Abstract



### Background


Emergency Department (ED) triage requires rapid assessment of acuity under time pressure with incomplete information. Existing AI triage systems require complete clinical data, including vital signs, before generating a prediction, and so cannot support the sequential, information-gathering reality of triage in which patients accumulate in queues before vital signs are collected. Pre-vital queue prioritisation, deciding which patients are seen next before vital signs exist, remains unaddressed.


### Objective


To design and evaluate ED-Triage-Agent (ETA), a multi-agent large language model architecture that produces a provisional, ESI-scaled acuity signal from symptom-only data for queue prioritisation, and a criterion-linked ESI recommendation once vital signs are available.


### Methods


ETA employs five specialised agents orchestrated via LangGraph, grounded in the ESI Implementation Handbook v4 via retrieval-augmented generation. Confidence weights and decision thresholds were calibrated on 30 standardised ESI Handbook Practice Cases; performance was evaluated on the external TRIAGEAGENT benchmark using exact-match accuracy, quadratic-weighted Cohen’s κw, F1, under-triage and over-triage rates, and high-priority sensitivity, with 95% bootstrap confidence intervals. Single-model and multi-agent variants, with and without RAG, were compared against the full architecture on 30 standardised ESI Handbook Competency Cases.


### Results


On the TRIAGEAGENT benchmark, Phase 1 pre-vital prioritisation achieved 76.39% exact-match accuracy (

κ

w

= 0.8787) and 95.52% high-priority sensitivity. Phase 2 post-vital classification achieved 87.04% exact-match accuracy (

κ

w

= 0.9090), with 0.00% significant over-triage and 0.46% significant under-triage. Misclassifications were predominantly between adjacent ESI levels (97.22% within ± 1). The chain-of-thought baseline showed 10.00% significant under-triage on the Competency Cases, versus 0.00% for ETA.


### Conclusion


This study demonstrates the technical feasibility of a two-phase multi-agent architecture for generating provisional, ESI-scaled risk signals under partial information, with performance on standardized cases comparable to previously reported benchmark results. Clinical utility, safety, and workflow integration remain to be established through prospective validation with real ED data and clinician users.


### Previous



### article



### in issue



### Next



### article



### in issue



### Keywords


Multi-agent systems


### Triage



### Generative AI


Human-in-the-loop


### Large language models



### Recommended articles


Cited by (0)

© 2026 The Author(s). Published by Elsevier B.V.


### Recommended articles


No articles found.
