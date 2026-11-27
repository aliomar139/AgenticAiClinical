"""Prepare synchronized, source-addressed Phase 3 tables from the existing corpus."""
import csv,json,re,math
from collections import Counter
from inspect_evidence import ROOT,WORK,P2,REG,pages
ANN={r['paper_id']:r for r in csv.DictReader((WORK/'annotations.tsv').open(encoding='utf-8'),delimiter='\t')}
for pid,fix in json.loads((WORK/'corrections.json').read_text(encoding='utf-8')).items(): ANN[pid].update(fix)
EX=json.loads((WORK/'source_passages.json').read_text(encoding='utf-8'))
OLD=json.loads((WORK/'historical_extraction.json').read_text(encoding='utf-8'))
NEW={r['paper_id']:r for r in csv.DictReader((WORK/'new_results.tsv').open(encoding='utf-8'),delimiter='\t')}
REV={r['paper_id']:r for r in csv.DictReader((P2/'Paper_Reviews.csv').open(encoding='utf-8-sig'))}
assert set(ANN)=={r['paper_id'] for r in REG}
assert len(REG)==85 and len(NEW)==54
NR='Not Reported'
NA='Not Applicable'
def clean(s):
    s=str(s or NR)
    s=re.sub(r'^(?:Described|Evaluated);\s*','',s)
    s=re.sub(r'\nRead from the PDF.*?(?=\nSource:|$)','',s,flags=re.S)
    return s
def passage(pid,key,limit=1500):
    found=EX[pid][key]
    usable=[]
    for q in found:
        t=q['text']
        if any(x in t for x in ['All manuscripts must include','Policy information',' References 01.']): continue
        if len(t)<45: continue
        budget=max(180,limit//max(1,len(found))-45)
        if len(t)>budget: t=t[:budget].rsplit(' ',1)[0]+' […]'
        usable.append(f"{t} [PDF p. {q['page']}]")
    return '\n\n'.join(usable) if usable else NR
def old(pid,key): return clean(OLD.get(pid,{}).get(key))

# Evaluation-data access, not access to code or to an entire institutional EHR.
ACCESS_GROUPS={
 'Open research data':'P13 P18 P29 P45 P64 P80 P85 P88 P90 P97 P98 P99 P100 P104',
 'Credentialed clinical data':'P50 P58 P59 P66 P73 P77 P79 P93 P101',
 'Restricted institutional data':'P6 P7 P8 P9 P10 P11 P14 P16 P21 P22 P23 P25 P26 P30 P31 P33 P37 P38 P41 P43 P49 P54 P56 P57 P69 P70 P71 P72 P74 P82 P84 P89 P91 P92 P95 P106',
 'Mixed access':'P12 P15 P17 P20 P35 P55 P61 P76 P78 P86 P105 P107 P109 P110',
 'Not Reported':'P24 P36 P52 P53 P60 P65 P67 P68 P83 P87 P102 P108'
}
# P24 has an openly supplied case bank plus request-only responses; P36 reports a repository.
ACCESS_GROUPS['Not Reported']=ACCESS_GROUPS['Not Reported'].replace('P24 ','').replace('P36 ','')
ACCESS_GROUPS['Mixed access']+=' P24'
ACCESS_GROUPS['Open research data']+=' P36'
ACCESS={pid:k for k,v in ACCESS_GROUPS.items() for pid in v.split()}
assert set(ACCESS)==set(ANN) and sum(len(v.split()) for v in ACCESS_GROUPS.values())==85, (set(ANN)-set(ACCESS),set(ACCESS)-set(ANN),sum(len(v.split()) for v in ACCESS_GROUPS.values()))
DATA_MIX=set('P20 P24 P29 P41 P50 P54 P55 P59 P66 P67 P69 P71 P74 P78 P79 P86 P91 P95 P98 P101 P105 P109 P110'.split())
CONSTRUCTED=set('P18 P22 P30 P49 P65 P70 P72 P83 P85 P88 P97 P99'.split())
TEXT_CORPORA=set('P87'.split())
SAFETY_MEASURED=set('P6 P7 P8 P13 P14 P15 P16 P17 P24 P25 P26 P33 P35 P36 P43 P45 P49 P50 P60 P69 P70 P74 P79 P80 P82 P85 P87 P89 P92 P97 P98 P99 P100 P102 P104 P107 P109 P110'.split())
SAFETY_DESCRIBED=set('P9 P12 P20 P22 P31 P37 P52 P53 P56 P57 P61 P64 P65 P66 P67 P71 P72 P76 P77 P78 P83 P84 P86 P91 P95 P101 P105 P106 P108'.split())
GROUPS={
 'Diagnostic reasoning':'P9 P10 P14 P18 P31 P41 P50 P59 P66 P67 P69 P78 P79 P88 P100 P102',
 'Risk and clinical prediction':'P11 P12 P21 P58 P68 P76 P77 P82 P84 P90 P95 P105 P106 P110',
 'Treatment recommendation':'P8 P15 P17 P20 P22 P24 P30 P33 P55 P72 P85 P98',
 'Radiotherapy planning':'P52 P53 P56 P108',
 'Documentation and report quality':'P6 P7 P13 P25 P29 P37 P87 P89',
 'Patient education and support':'P16 P35 P36 P45 P49 P57 P70 P80 P86 P91 P97 P104',
 'Clinical queries and calculations':'P23 P38 P54 P61 P83 P99 P101',
 'Clinical information extraction':'P64 P74',
 'Clinical trial matching':'P26 P107',
 'Medication safety':'P43 P73 P109',
 'Workflow and imaging assistance':'P60 P65 P71 P92 P93'
}
GROUP={pid:k for k,v in GROUPS.items() for pid in v.split()}
assert set(GROUP)==set(ANN) and sum(len(v.split()) for v in GROUPS.values())==85,(set(ANN)-set(GROUP),sum(len(v.split()) for v in GROUPS.values()))
OUTPUT={
 'Diagnostic reasoning':'Diagnostic or management decision', 'Risk and clinical prediction':'Risk score or classification',
 'Treatment recommendation':'Diagnostic or management decision', 'Radiotherapy planning':'Executable treatment plan',
 'Documentation and report quality':'Clinical report or summary', 'Patient education and support':'Clinical dialogue',
 'Clinical queries and calculations':'Evidence answer, query or calculation', 'Clinical information extraction':'Structured clinical information',
 'Clinical trial matching':'Structured eligibility result', 'Medication safety':'Diagnostic or management decision',
 'Workflow and imaging assistance':'Workflow assessment or recommendation'
}
OUTPUT_OVERRIDE={'P6':'Evidence answer, query or calculation','P49':'Patient education material','P97':'Patient education material','P89':'Quality rating','P101':'Executable query or code','P107':'Executable query or code','P65':'Clinical report or summary','P60':'Imaging assessment or QA','P93':'Imaging assessment or QA','P71':'Clinical dialogue'}

RATIONALE={
 'P50':('Operational suitability: GLM-4.5-Air retained after candidates failed tool calling, serving or context requirements. Local control and privacy motivate on-premise design.','13,14'),
 'P53':('GPT-4 selected for complex reasoning, structured outputs and instruction following.','3'),
 'P58':('LLMs selected over PLMs for generative extraction/normalization/summarization with minimal supervision. This is a model-class rationale, not an isolated Qwen checkpoint comparison.','8'),
 'P64':('Discriminator fixed to gpt-3.5-turbo-0125 to balance performance and cost; other agent backbones varied experimentally.','8'),
 'P69':('Four model families chosen to span training paradigms, licenses and performance; GPT-4o and Claude for reasoning/dialogue stability, Mistral and Qwen for open deployment.','7'),
 'P71':('GPT-4o selected for language performance, native tool/function calling and affordable execution of more than 100 simulations.','7'),
 'P72':('GPT-5.2 and Gemini 3.0 Flash selected as recent high-performing models with different developers to seek reasoning diversity. Diversity itself is not experimentally isolated.','5'),
 'P73':('GPT-4o and drug-specific sequential analysis selected after better extraction/analysis results than GPT-4-Turbo/full-case alternatives.','4,5'),
 'P74':('Models chosen to span major families, sizes and deployment options; performance evaluated across controlled and real reports.','2'),
 'P77':('ML submodels selected within static/time-series families using validation AUC. A specific comparative rationale for choosing the LLM backbone is Not Reported.','3,4,5'),
 'P79':('Five reasoning steps selected after a 20-case pilot to balance performance and compute. This is an inference-depth rationale, not a backbone-selection reason.','2'),
 'P82':('Llama3.1 selected for superior expert-driven evaluation performance and balance of performance and deployability.','6,7'),
 'P83':('GPT-4 selected for language understanding, complex reasoning and instruction following. All comparisons retain the same foundation model.','9,11'),
 'P87':('Mistral selected for fast inference and reported performance; distinct summarizers used to reduce dependence on one model.','4'),
 'P88':('Top-performing o1, GPT-4o and Llama-70B from the earlier RAG evaluation selected for agentic testing.','6'),
 'P90':('GPT-4o and mini selected for previously reported biomedical/clinical performance; embedding model selected for cost effectiveness. These claims refer to cited prior benchmarks.','5,9'),
 'P95':('8B extraction balances resources and performance; 70B reasoning supports zero-shot/in-context performance and local VA deployment. Proprietary models excluded by data governance.','7'),
 'P106':('Llama-3 tabular specialist selected based on prior EHR benchmark performance; model components can be replaced.','9'),
 'P108':('GPT-4.1-WP retained after comparative evaluation for dosimetric performance and reasoning stability.','7'),
 'P110':('Gemini 2.5 Flash preferred for remission prediction because Change Talk identification was stronger, although GPT-5 had advantages on therapist annotation.','8,11')
}
SPECIAL={
 'P13':('Quantitative meaning-error analysis','584 negation errors and 203 temporal errors among residual hallucinations. Counts are error occurrences, not affected-patient percentages. PDF p. 7.'),
 'P43':('Quantitative meaning-error analysis','Wrong temporal anchor 5/300; narrative/structured timestamp mismatch 5/300. PDF p. 10.'),
 'P107':('Qualitative meaning-error analysis','Negation inversion and temporal-operator errors explicitly illustrated. PDF pp. 17-18.'),
 'P106':('Qualitative preservation examples','Three specialist-to-aggregator examples compare clinical assertions/omissions. Qwen-generated comparison is illustrative, not an independent preservation benchmark. PDF pp. 6-7.'),
 'P26':('Preservation mechanism described','Eligibility normalization explicitly resolves negation and active-versus-remote temporality; no separate meaning-preservation error rate located. PDF p. 3.'),
 'P45':('Preservation mechanism described','Positive/negative/uncertain state labeling and negation/ambiguity handling described. PDF p. 9.'),
 'P74':('Preservation limitation discussed','Negation and uncertainty identified as real-report challenges; separate assertion-preservation rate Not Reported. PDF p. 5.'),
 'P64':('Preservation limitation discussed','Entity-span NER omits negation/assertion status; these are explicitly future work. PDF pp. 1,5,11.')
}
SCORING={
 'P50':('Paired scoring comparison','CDM: LLM adjudicator versus fuzzy matching on 2,400 cases. Agreement 98.6%, kappa 0.952; accuracies 82.04% versus 81.79%; difference 0.25 points, McNemar p=0.3915. PDF p. 27.'),
 'P64':('Alternative matching rules compared','Exact versus relaxed entity matching changes scores and comparison with supervised NER. These rules measure different tolerances. PDF pp. 7-8.'),
 'P82':('Reference-label re-adjudication','Re-review of apparent false negatives identified clinically reasonable predictions in 44%; retain original validation results alongside adjudication. PDF pp. 2-4.'),
 'P87':('Judge methods compared','Baseline/enhanced judge prompts and expert comparison alter agreement; agreement with one expert is distinct from consensus. PDF pp. 7-11.'),
 'P89':('Judge methods compared','Same clinical summaries assessed by humans, standalone LLMs and agent teams under PDSQI; o3-mini ICC 0.818 exceeds tested multi-agent approaches. PDF pp. 3-6.'),
 'P92':('Judge methods compared','Unaligned versus expert-aligned judge kappa 0.06 to 0.41; filtering retains 92% of useful suggestions. PDF pp. 4-7.'),
 'P97':('Automated and expert ranking compared','Expert ranking reproduced the highest automated generation ranking; validation-agent blocking evaluated separately. PDF pp. 4-6.')
}
CONFLICTS={
 'P13':'Table 2 reports reduced CheXpert-F1, while adjacent McNemar prose says superiority. Preserve this internal inconsistency; do not claim uniform clinical improvement.',
 'P43':'409 screened to 300 retained is resolved in Methods p. 3. Results p. 8 additionally mentions reviewed 144 charts without clear explanation; do not invent a second analysis cohort.',
 'P52':'Likely overlaps P53: same 62 patients, institution and Nov 2022-Jan 2024 window. PTV distributions differ. Independent patient count is unresolved.',
 'P53':'Likely overlaps P52: same 62 patients, institution and Nov 2022-Jan 2024 window. Distinct report retained; do not pool as independent patients.',
 'P54':'Source corpus described as EHR-derived, but limitations call evaluation curated and not a replacement for real-EHR testing. External clinical validity remains limited.',
 'P60':'End-to-end draft completion includes qualitative fallback when quantitative tools fail; distinguish completion from tool success.',
 'P72':'Only one wrong system answer supports the confidence comparison; high average confidence does not demonstrate calibrated risk.',
 'P93':'Original split is described as 8/2/2; preserve the reported ratio and do not silently turn it into an 80/10/10 split.',
 'P98':'30.3% versus 87.2% concerns expected statement completeness. It is not the separate 91.0% clinical-conclusion correctness endpoint.',
 'P99':'The paper names ABACUS-212/409 and elsewhere says 612 annotated responses; do not sum dataset-name suffixes as a reconciled sample.',
 'P110':'Abstract 89% annotation / 85% remission; conclusion 88% / 86%. Keep reported metric, location and 32 evaluable outcome transcripts visible.'
}

DEFS=[
 ('D1','Clinical purpose and users','Clinical problem addressed, intended users and care context.','Primary clinical-task group','Tasks differ in actionability and error consequences.','RQ1'),
 ('D2','Clinical input data','Modalities supplied to the complete evaluated system, including processed inputs to agents.','Text; tables; images; voice; phenotypes/genetics; microbiome','Multimodal input can depend on specialist tools rather than native multimodal LLM reasoning.','RQ1'),
 ('D3','Outputs and interaction','Principal clinical output and its interaction form.','Decision; score; report; dialogue; query; executable plan','Generated text, executable actions and validated clinical outcomes are different units.','RQ1'),
 ('D4','LLM model and knowledge','Named model roles, grounding and adaptation used in the evaluated configuration.','LLM workflow; LLM plus specialized models; neuro-symbolic workflow','Backbone, retrieval, tuning and tool availability can confound architecture comparisons.','RQ2'),
 ('D5','System and agent design','Controller, specialist interaction, action selection, planning, memory and tool mechanisms.','Single tool/conversational agent; fixed role-staged team; dynamic team; hybrid symbolic; incompletely reported','Fixed sequencing is distinguished from model-directed control. Stage identifies development versus clinical inference.','RQ2'),
 ('D6','Clinical integration and use','Most direct observed form of clinical use in this report, separately from intended deployment.','Clinical practice; prospective silent evaluation; clinician case evaluation; retrospective evaluation','Offline and silent validation do not establish changes in patient management.','RQ1, RQ2, RQ3'),
 ('D7','Study and evaluation design','Design, data origin, sampling, comparator and validation strategy.','Real clinical sources; real plus constructed; clinician-evaluated constructed cases; knowledge/text corpora','Report counts are not unique-study or patient counts. Source populations, test sets and repeated outputs remain separate.','RQ3'),
 ('D8','Evaluation outcomes','Families of endpoints reported under the study protocol.','Technical correctness; human-rated quality; workflow/usability; mixed endpoints','Accuracy, recall, F1, AUC and ratings measure different constructs. Metric units and direction are retained.','RQ3'),
 ('D9','Safety and oversight','Evaluated errors/harms, described safeguards, human control, privacy and security.','Safety/error outcomes measured; safeguards described; Not Reported','A safeguard description is not a safety-effect estimate; local deployment is not proof of complete security.','RQ2, RQ3, RQ4'),
 ('D10','Clinical meaning preservation','Whether transformation preserves negation, certainty, timing, attribution and other clinical assertions.','Quantitative analysis; qualitative analysis/examples; mechanism; limitation; Not Reported','Generic accuracy is insufficient; maintain the original construct while distinguishing the level of evidence.','RQ3, RQ4'),
 ('D11','Human-AI error complementarity','Paired case-level partition into human-only, AI-only and shared errors, and combined performance.','Qualifying paired error partition; Not Reported','Human versus AI means or clinician-assisted improvement alone do not establish error complementarity.','RQ3, RQ4'),
 ('D12','Model-provider diversity','Provider composition and tests that isolate the effect of a mixed-provider team.','Mixed-provider design, not isolated; qualifying controlled diversity test; Not Reported','Changing model capacity, agent count, tools or prompts prevents an isolated diversity-effect claim.','RQ2, RQ3, RQ4'),
 ('D13','Scoring-method dependence','Comparison of scoring, matching, reference adjudication or judge methods on the same task/outputs.','Paired comparison; alternative matching; reference re-adjudication; judge comparison; Not Reported','Agreement and rank stability are reported explicitly; differing metrics do not automatically imply grading robustness.','RQ3, RQ4'),
 ('D14','Evaluator-context dependence','Whether evaluator specialty, setting or background is tested as an explanation of different judgments of the same outputs.','Qualifying context comparison; Not Reported','Interrater disagreement alone and physician performance as a comparator do not establish evaluator-context effects.','RQ3, RQ4')
]

records=[]; evidence_rows=[]
for row in REG:
    pid=row['paper_id']; a=ANN[pid]; o=OLD.get(pid,{})
    a['core_pages']=','.join(str(p) for p in sorted(set(map(int,a['core_pages'].split(',')))))
    fullpages=pages(row)
    assert all(1<=p<=len(fullpages) for p in map(int,a['core_pages'].split(',')))
    findings=NEW.get(pid,{}).get('reported_findings') or old(pid,'Results per model')
    result_pages=NEW.get(pid,{}).get('result_pages') or a['core_pages']
    rationale=old(pid,'Reason for model choice')
    if pid in RATIONALE:
        rationale=RATIONALE[pid][0]+f' [PDF pp. {RATIONALE[pid][1]}]'
    elif rationale.startswith('Not found') or pid not in OLD: rationale=NR+'; no explicit selection rationale established in the published PDF.'
    origin='Real clinical sources'
    if pid in DATA_MIX: origin='Real and constructed sources'
    if pid in CONSTRUCTED: origin='Clinician-evaluated constructed cases'
    if pid in TEXT_CORPORA: origin='Clinical question and knowledge corpora'
    d4='LLM workflow'
    if a['agent_design']=='Hybrid symbolic team': d4='Neuro-symbolic workflow'
    elif pid in set('P9 P10 P12 P13 P14 P21 P29 P31 P35 P52 P53 P55 P56 P58 P60 P61 P68 P77 P84 P90 P93 P95 P98 P106 P107'.split()): d4='LLM plus specialized models'
    d8='Technical correctness'
    if pid in set('P16 P23 P57 P80 P91'.split()): d8='Workflow, usability or engagement'
    elif pid in set('P8 P18 P22 P24 P30 P49 P65 P70 P72 P83 P85 P87 P89 P97 P104'.split()): d8='Human-rated quality and technical metrics'
    elif pid in SAFETY_MEASURED or a['clinical_use']=='Clinical practice': d8='Mixed technical and clinical-process endpoints'
    d9='Safety or error outcomes measured' if pid in SAFETY_MEASURED else ('Safeguards described' if pid in SAFETY_DESCRIBED else NR)
    d10,d10e=SPECIAL.get(pid,(NR,'No separate meaning-preservation evaluation established in the published PDF. This is an extraction status, not proof of absence.'))
    d12='Mixed-provider design, effect not isolated' if pid in ['P24','P45','P64','P72','P87'] else NR
    d12e={
      'P24':'GPT-5.0 plus Gemini compared with GPT-4o/Gemini standalone; capacity and architecture change together. PDF pp. 1,8-9.',
      'P45':'DeepSeek/GPT-4 optimization and Gemini cross-checks; no matched provider-diversity-only ablation established. PDF pp. 6,12.',
      'P64':'Gemini self-annotator/predictor can be combined with fixed GPT-3.5 discriminator; model roles and model identity co-vary. PDF pp. 7-8.',
      'P72':'Gemini/GPT-5.2 complementary team plus symbolic rules; provider composition not varied as an isolated factor. PDF pp. 5-6.',
      'P87':'Mistral/Llama summarizers and GPT judge are distinct roles; provider diversity itself is not isolated. PDF p. 4.'
    }.get(pid,'No provider-diversity-only controlled experiment established. Alternate single-model backbones are not a mixed-provider team.')
    d13,d13e=SCORING.get(pid,(NR,'No paired grading-method comparison established. Multiple endpoint metrics alone are insufficient.'))
    output_category=OUTPUT_OVERRIDE.get(pid,OUTPUT[GROUP[pid]])
    categories=[GROUP[pid],a['input_modality'],output_category,d4,a['agent_design'],a['clinical_use'],origin,d8,d9,d10,NR,d12,d13,NR]
    safety_note=(findings+' [Results: PDF pp. '+result_pages+']\n\n'+passage(pid,'safety_privacy',450)) if pid in SAFETY_MEASURED else passage(pid,'safety_privacy',1100)
    notes=[row['clinical_problem'],a['cohort_summary'],output_category+'. Clinical task: '+row['clinical_problem'],a['model_configuration'],row['reason'],a['agency_stage'],a['cohort_summary'],findings,safety_note,d10e,
      'No qualifying paired human-only/AI-only/shared-error partition established. Human-AI aggregate comparisons retained in Benchmarking.',d12e,d13e,
      'No qualifying evaluator-context comparison established. Interrater variation does not establish a causal specialty/setting effect.']
    sources=[f'PDF pp. {a["core_pages"]}']*14
    for j in [9,11,12]:
        found_pages=re.findall(r'PDF pp?\.\s*[\d,\- ]+',notes[j])
        sources[j]='; '.join(found_pages).strip() if found_pages else sources[j]
    for key,qs in EX[pid].items():
        for q in qs: evidence_rows.append([pid,key,q['text'],q['page'],row['pdf_filename'],row['doi'] or NR])
    records.append(dict(row,**{k:v for k,v in a.items() if k!='paper_id'},group=GROUP[pid],categories=categories,category_notes=notes,category_sources=sources,
      access=ACCESS[pid],origin=origin,findings=findings,result_pages=result_pages,author_rationale=rationale,
      collection=passage(pid,'collection'),split=passage(pid,'split'),preprocessing=passage(pid,'preprocessing'),external_validation=passage(pid,'external_validation'),
      access_evidence=old(pid,'Data access') if pid in OLD else passage(pid,'data_access'),
      adaptation=passage(pid,'adaptation'),planning=passage(pid,'planning'),memory=passage(pid,'memory'),tools=passage(pid,'tools'),collaboration=passage(pid,'collaboration'),
      human_oversight=passage(pid,'human_oversight'),safety_privacy=passage(pid,'safety_privacy'),efficiency=passage(pid,'efficiency'),
      author_limitations=passage(pid,'limitations'),review_limitations=row['limitations_and_comparability'],reporting_issue=CONFLICTS.get(pid,'No additional discrepancy flagged during extraction.'),
      study_design=old(pid,'Study design') if pid in OLD else a['clinical_use']+'. '+a['cohort_summary'],
      comparator=old(pid,'Comparison condition') if pid in OLD else REV[pid].get('comparison_condition',NR),
      reviewer_inference='SLR interpretation: '+({'Dynamic team':'Adaptive coordination can target changing task demands, with extra verification and resource costs.',
      'Role-staged team':'Role separation makes intermediate outputs inspectable; fixed stages do not demonstrate autonomous planning.',
      'Single tool-using agent':'Tool execution can add evidence or deterministic operations beyond the LLM; reliability depends on tool selection and error handling.',
      'Single conversational agent':'Adaptive dialogue can collect context; patient-facing use requires explicit escalation and assessment of unsuitable advice.',
      'Hybrid symbolic team':'Executable constraints can make decisions auditable; scope depends on encoded rules and extraction fidelity.',
      'Architecture incompletely reported':'Incomplete implementation reporting limits reproducibility and autonomy classification.'}[a['agent_design']])
    ))

COMPARISONS=[
 ('Diagnostic reasoning','Diagnosis under incomplete information, specialist discussion and tool use.','P50 supplies matched architecture/backbone and scoring checks; P59 compares team/single variants on the same 500 records. P78 and P100 address rare diseases with different inputs.','P66/P79 reuse AgentClinic families but change agents, step budgets and configurations. P50 MIMIC-derived acute-care tasks differ from P78 phenotype/genetics.','No pooled accuracy ranking. Adaptive tools help in selected conditions; P79 shows substantial resource cost and modest gains.'),
 ('Risk and clinical prediction','EHR, imaging and biological features for clinical classification/risk.','P11 finds no significant MDT-only AUC gain in matched settings. P68 addresses cohort-dependent model choice. P82 validates under a different prevalence.','P77 AKI sensitivity, P95 pre-code AD prediction and P110 remission use different outcomes and horizons. Repeated runs do not increase patient sample size.','Choose matched outcome, horizon and class balance. Strong aggregate accuracy can coexist with low sensitivity or poor transfer.'),
 ('Treatment recommendation','Guideline-informed diagnosis-to-management recommendations.','P15 includes prospective physician decisions; P17 has external and silent prospective validation. P20 randomizes simulated OSCE encounters.','P8 uses one case with repeated expert ratings; P22/P72 board-style cases differ from real-patient management. P24 changes both model and architecture.','Evidence is strongest for the specific tested workflow; a vignette score is not treatment benefit. Retain neutral and nonsignificant comparisons.'),
 ('Radiotherapy planning','Iterative TPS optimization and clinical-constraint satisfaction.','P52/P53 use lung planning; P56 covers three sites and distinguishes IMRT/VMAT; P108 covers head/neck IMRT.','P52/P53 likely share the 62-patient cohort. TPS versions, dose prescriptions, initializers and goal definitions differ.','Within-report paired dosimetry supports feasibility. P56 IMRT gains do not extend to VMAT; no patient-outcome superiority or cross-report winner.'),
 ('Documentation and report quality','Synthesis, structured reporting and summary grading.','P6 compares five workflows with the same backbone. P13 tests generation stages. P37 randomizes clinical reporting. P89 compares judge architectures on fixed summaries.','P7 separates transcription from downstream generation; P29 agents create training data; P25 is a single-arm deployment. Scoring units differ.','Architecture effects are task-specific: P13 clinical F1 decreases, P37 shows no significant benefit, and P89 favors a standalone reasoning judge.'),
 ('Patient education and support','Patient-facing explanations, questions and longitudinal assistance.','P49 pairs five platforms across the same 20 conditions. P97 separates generation quality from harmful-content blocking. P35 includes a patient trial.','P16 call completion, P57 satisfaction and P80 engagement are process endpoints. P91 user samples are small.','Match the endpoint to the intended use. Clearer text does not guarantee reliability; P49 demonstrates a quality/readability trade-off.'),
 ('Clinical queries and calculations','Evidence retrieval, clinical calculations and EHR querying.','P99 tests base/RAG/code/task-tool arms on calculations. P101 uses executable query tasks; P38 compares licensed data-analysis with literature retrieval.','Information access, query complexity and deterministic ground truth differ. P23 perceived time saving is not measured query accuracy.','Task-specific deterministic tools are helpful for arithmetic; data-access advantages must be distinguished from model reasoning effects.'),
 ('Clinical information extraction','NER and structured pathology extraction.','P64 compares exact and relaxed matching on three corpora. P74 explicitly compares synthetic and authentic report validation.','Span F1, field recall and synthetic classification accuracy are incompatible endpoints. Clinical assertion status is not equivalent to entity-span matching.','Real-report validation is necessary. Do not convert P74 synthetic accuracy into real sensitivity or rank it against P64 NER F1.'),
 ('Clinical trial matching','Narrative clinical criteria and patient eligibility.','P26 evaluates patient-trial pairs prospectively with clinical review; P107 tests semantic parsing, SQL execution and matching on 41 patients.','P26 matching F1 versus P107 SQL exact match and clinical-match accuracy measure different stages. Sources and trial rules differ.','Code/execution success alone cannot establish eligibility safety. Preserve clinician verification and exclusion/temporal logic errors.'),
 ('Medication safety','Medication-event detection, DILI reasoning and regimen safety.','P43 uses consensus chart labels; P73 uses clinician-ranked drug-specific analysis; P109 combines synthetic stress tests and MIMIC medication prediction.','Overdose/delay accuracy, rank ratings, DDI rates and synthetic hazard rates use different denominators.','Explicit rules make constraints auditable. P73 knowledge recall coexists with omissions/inaccuracy, and synthetic boundary safety needs external testing.'),
 ('Workflow and imaging assistance','Imaging workflows, surgical debriefing, dispatch and order-set improvement.','P60 separates end-to-end completion from staging correctness. P92 reports useful-suggestion retention after filtering.','P65/P71 are clinician-evaluated simulations; P93 is image-derived VQA. These are distinct tasks with no shared metric.','Compare qualitatively. High task completion or polished suggestions do not establish safe clinical deployment.')
]

def write_csv(name,headers,rows):
    with (WORK/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(headers); w.writerows(rows)
write_csv('Evidence_Ledger.csv',['Paper ID','Field','Source passage','PDF page','PDF filename','DOI'],evidence_rows)
write_csv('Verified_Extraction.csv',['Paper ID','Title','Group','Input modality','Agent design','Agency stage','Observed clinical use','Datasets','Cohorts and units','Models','Author model-selection rationale','Reported findings','Core PDF pages','Independent review'],
 [[r['paper_id'],r['published_title'],r['group'],r['input_modality'],r['agent_design'],r['agency_stage'],r['clinical_use'],r['dataset_names'],r['cohort_summary'],r['model_configuration'],r['author_rationale'],r['findings'],r['core_pages'],'Pending'] for r in records])

payload={'records':records,'definitions':DEFS,'comparisons':COMPARISONS,'groups':GROUPS,'counts':{f'D{i+1}':dict(Counter(r['categories'][i] for r in records)) for i in range(14)},'access_counts':dict(Counter(r['access'] for r in records)),'agency_stage_counts':dict(Counter(r['agency_stage'] for r in records))}
(WORK/'analysis.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared',len(records),'reports;',len(evidence_rows),'page-addressed source passages')
print('Access',payload['access_counts']); print('Design',payload['counts']['D5'])
