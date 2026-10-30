"""Record evidence-based secondary eligibility; no quota or ranking filter."""
from pathlib import Path
from collections import Counter
import hashlib
import json
import re
import shutil
import unicodedata

ROOT=Path(__file__).resolve().parents[3]
POOL=ROOT/'papers/non_reviews/secondary_clinical_llm/Secondary_Clinical_LLM_Selection_Register.json'
OUT=ROOT/'outputs/Prisma/supporting_records/evidence'

# Model identity and evaluation anchors were checked in the supplied reports.
CHECKS={
 'P003':('GPT-4 ambient documentation','Simulated clinical consultations',['GPT-4 32K','Outpatient consultations were simulated']),
 'P004':('GPT-4 clinical summaries','Physician mixed-methods clinical-case experiment',['ChatGPT Plus','10 pediatric emergency']),
 'P005':('Multiple prompted LLMs','Personalized oncology case evaluation',['4 different LLMs','10 fictional cases']),
 'P008':('GPT-4 / DAX Copilot','Qualitative evaluation of live clinical documentation',['GPT-4','12 primary care physicians']),
 'P018':('GPT-4 psychiatric documentation','Simulated psychiatric interviews',['Employing GPT-4','Six simulated psychiatric interviews']),
 'P025':('QLoRA-tuned clinical LLM','Routine-care documentation evaluation',['QLoRA','15,615']),
 'P027':('OPT-125M language decoder with ViT image encoder','Prospective clinical radiograph reporting',['OPT-125M','prospective cohort']),
 'P029':('ChatGPT-4.0 API','Virtual-patient nursing documentation experiment',['ChatGPT-4.0 API','40 nurse participants']),
 'P030':('Claimed GPT-4o implementation not operationally established','Reported CKD classification experiment',['Proposed GPT-4o Model','metamodel was trained']),
 'P035':('GPT-4o AI Consult','Live primary-care clinical decision support',['GPT-4o as the default model','39,849 patient visits']),
 'P045':('LLM-based ambient scribe','Routine-care documentation evaluation',['large language model','2,338,466']),
 'P048':('LLM-based Suki scribe','Clinical-note quality evaluation',['Suki is an ambient clinical documentation','97 de-identified']),
 'P051':('GPT-4-based documentation','Randomized preanesthetic consultation simulation',['GPT-4 architecture','Thirty anesthesiologists']),
 'P052':('ChatGPT / GPT-3.5','Clinical-vignette workflow evaluation',['all 36 published clinical vignettes','successive prompt']),
 'P055':('GPT-3.5, GPT-4 and Llama 2','Clinical diagnosis, investigation and treatment cases',['Llama 2','110 medical cases']),
 'P056':('DeepSeek and proprietary LLM comparators','Clinical diagnostic/treatment case evaluation',['DeepSeek-V3','125 patient cases']),
 'P063':('ChatGPT radiology reporting','Student-performed clinical reporting experiment',['standardized prompt derived from a diagnostic checklist','100 dental students']),
 'P064':('Flamingo-CXR vision-language model','Expert clinical radiology report evaluation',['Flamingo-CXR report generation model','fine-tuning the Flamingo']),
 'P065':('Clinical generative-language scribe; model not disclosed','Prospective ambulatory-note quality evaluation',['large language models in clinical practice','31 physicians']),
 'P066':('Clinical LLM discharge-report workflow','Prototype and hospital deployment evaluation',['Gemini Pro 1.5','47 HDRs']),
 'P067':('Whisper ASR plus Claude 3.5 Haiku','Completed primary-care note-generation study',['Claude 3.5 Haiku','alternating assignment of consultations']),
 'R0189':('GPT-4o with RAG','Breast surgical oncology summarization evaluation',['GPT-4o','50 charts']),
 'R0342':('Gemini 2.5 Pro summarization workflow','Prospective hospital-course summary evaluation',['Gemini 2.5 Pro','prospective pilot']),
 'R0602':('LLM ensemble with optional CNN branch','Ophthalmic diagnostic evaluation',['ensembles multiple LLMs','remain solely ophthalmic']),
 'R0616':('Native and RAG LLMs; Claude clinical intervention','Medication-review clinical vignette/crossover evaluation',['Claude 3.5 Sonnet','40 clinical vignettes']),
 'R0854':('GPT-4 Turbo with prompt/RAG configurations','Clinical guideline interpretation evaluation',['GPT-4 Turbo','ablation study']),
}


def normalize(text):
    return re.sub(r'\s+',' ',re.sub(r'#{1,6}\s*',' ',unicodedata.normalize('NFKC',text))).strip()


def main():
    pool=json.loads(POOL.read_text(encoding='utf-8'))
    backup=ROOT/'archive/secondary_llm_assessment/before'
    if not backup.exists():
        paths=[POOL,ROOT/'papers/Paper_Library_Catalogue.json',ROOT/'HANDOFF.md',ROOT/'README.md']
        for folder in ('outputs/Prisma','papers/non_reviews/secondary_clinical_llm'):
            paths += [p for p in (ROOT/folder).rglob('*') if p.is_file() and p.suffix in ('.json','.md')]
        for p in paths:
            target=backup/p.relative_to(ROOT)
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(p,target)
        immutable={}
        for folder in ('research','docs','outputs'):
            for p in (ROOT/folder).rglob('*'):
                if p.is_file() and p.suffix in ('.xlsx','.docx','.pdf','.png') and not any(x in p.parts for x in ('history','reference')):
                    immutable[p.relative_to(ROOT).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
        for file in ('Taxonomy_Feature_Definitions_and_Decisions.json','Pilot_46_Paper_Feature_Extraction.json','Five_Selected_Comparison_Features_and_Evidence.json'):
            p=ROOT/'research/evidence'/file
            immutable[p.relative_to(ROOT).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
        (backup.parent/'unchanged_inputs.json').write_text(json.dumps(immutable,indent=2),encoding='utf-8')
    assert len(pool['records'])==len(CHECKS)==26
    assessed=[];missing=[]
    for r in pool['records']:
        rid=r['report_id'];model,setting,anchors=CHECKS[rid]
        text=(ROOT/r['markdown']).read_text(encoding='utf-8')
        parts=re.split(r'<!--\s*Page\s+(\d+)\s*-->',text)
        pages=[(int(parts[i]),normalize(parts[i+1])) for i in range(1,len(parts),2)]
        evidence=[]
        for anchor in anchors:
            pattern=re.compile(r'\s*'.join(re.escape(c) for c in unicodedata.normalize('NFKC',anchor) if not c.isspace()),re.I)
            match=next(((n,b,pattern.search(b)) for n,b in pages if pattern.search(b)),None)
            if not match:missing.append((rid,anchor));continue
            n,body,m=match
            evidence.append(dict(pdf_page=n,anchor=anchor,excerpt=body[max(0,m.start()-65):min(len(body),m.end()+250)],
                                 normalization='Unicode NFKC; Markdown headings removed; whitespace collapsed'))
        decision='Include'
        reason='The supplied report evaluates a clinical LLM-based application; an agentic mechanism is not required for this secondary group.'
        note='Record model/version, clinical task, study setting and limitations as reported; inclusion is not a risk-of-bias judgment.'
        if rid=='P027':
            decision='Related LM comparator'
            reason='The model has an explicitly identified OPT-125M pretrained language decoder. Retain this related clinical language-model comparison separately from the core LLM set.'
            note='Record the 125-million-parameter decoder and multimodal architecture explicitly. Do not describe it as a frontier-scale LLM or quietly pool it with the core LLM results; no universal parameter cutoff is being asserted.'
        elif rid=='P030':
            decision='Hold'
            reason='The report names GPT-4o but does not operationally establish how patient features were supplied to it and how its outputs produced the evaluated classifier predictions.'
            note='Generic model architecture and scikit-learn/metamodel training descriptions do not resolve the applied LLM procedure. Obtain an implementation description, prompts/API or inference protocol, code or a supplement before using it as empirical LLM evidence. This is not exclusion for low performance.'
        elif rid=='P063':
            reason='The evaluated output is clinical radiology reporting using ChatGPT, rather than licensing/exam question accuracy. Include under the secondary scope\'s simulated clinical-task evaluations.'
            note='Label the student setting explicitly; do not infer clinician deployment, learning benefit or patient outcomes.'
        elif rid=='P065':
            note='The report evaluates a clinical generative-language scribe in an LLM-validation context, but does not identify the underlying model. Record model/provider/version as Not established rather than guessing.'
        elif rid=='R0602':
            note='Extract the evaluated ophthalmic diagnostic ensemble only. The treatment interface and downstream neuro-ophthalmic pathways are not validated clinical endpoints.'
        elif rid=='P067':
            note='Use the completed Fuster-Casanovas 2026 study in the PDF body (10.2196/80549), despite older protocol metadata in the filename/frontmatter.'
        elif rid=='P025':
            note='Preserve the inconsistent clinician/date counts already flagged in the original feature test; reconcile before quantitative synthesis.'
        elif rid in ('P066','R0342'):
            note='The agentic-only criterion was not established, but the empirical clinical LLM documentation application fits this secondary scope. Preserve existing feature findings.'
        row=dict(report_id=rid,title=r['title'],secondary_decision=decision,model=model,evaluation_setting=setting,
                 reason=reason,limits=note,evidence=evidence,markdown=r['markdown'],pdf=r['pdf'],
                 markdown_sha256=hashlib.sha256((ROOT/r['markdown']).read_bytes()).hexdigest(),
                 pdf_sha256=hashlib.sha256((ROOT/r['pdf']).read_bytes()).hexdigest())
        assessed.append(row)
    assert not missing,('Missing evidence anchors',missing)
    counts=dict(Counter(r['secondary_decision'] for r in assessed))
    assert counts=={'Include':24,'Related LM comparator':1,'Hold':1}
    result=dict(scope='Secondary clinical LLM applications: empirical clinical documentation, decision support and guideline use; agentic control not required.',
                eligible_settings='Live care, retrospective cases, simulated clinical tasks, clinical output/quality evaluation and empirical clinician-use studies. Clinical-task reporting with students is labeled separately from exam-only or pedagogy-only studies.',
                selection_rule='Assess all 26 available reports against scope and implemented/evaluated language-model use. No numerical cap, model-performance threshold or eight-paper shortlist.',
                provenance='Targeted pre-existing feature-test collection; not an exhaustive systematic search for clinical LLM applications.',
                counts=counts,assessed_reports=26,independent_human_adjudication='Not established',records=assessed)
    path=OUT/'Secondary_Clinical_LLM_Eligibility_Assessment.json'
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    by_id={r['report_id']:r for r in assessed}
    for r in pool['records']:
        check=by_id[r['report_id']]
        r.pop('suggested_starter',None);r.pop('starter_reason',None)
        r.update(secondary_decision=check['secondary_decision'],secondary_reason=check['reason'],
                 review_note=check['limits'],model=check['model'],evaluation_setting=check['evaluation_setting'],
                 assessment='outputs/Prisma/supporting_records/evidence/Secondary_Clinical_LLM_Eligibility_Assessment.json')
    pool.pop('suggested_starter_count',None)
    pool.update(status='All 26 assessed; 24 core secondary inclusions, one related LM comparator, one hold',
                assessed_count=26,final_included_count=24,related_comparators=1,held_count=1,excluded_count=0,
                selection_rule=result['selection_rule'],secondary_assessment='outputs/Prisma/supporting_records/evidence/Secondary_Clinical_LLM_Eligibility_Assessment.json')
    POOL.write_text(json.dumps(pool,ensure_ascii=False,indent=2),encoding='utf-8')
    lines=['# Assessment of all 26 secondary clinical LLM reports','',
           '**24 core reports included, one related language-model comparator retained separately, and one report held for implementation clarification.** No eight-paper limit was applied.', '',
           result['scope'], '',result['eligible_settings'], '',result['provenance'], '',
           '## Decisions and evidence pages','', '| Report | Decision | Model/application | Evaluation setting | Evidence pages |', '| --- | --- | --- | --- | --- |']
    for r in assessed:
        pages=', '.join(str(n) for n in sorted({e['pdf_page'] for e in r['evidence']}))
        lines.append(f"| [{r['report_id']}](../../../{r['markdown']}) | {r['secondary_decision']} | {r['model']} | {r['evaluation_setting']} | {pages} |")
    lines += ['', '## Reasons and source passages', '']
    for r in assessed:
        lines += [f"### {r['report_id']}: {r['title']}", '',f"**{r['secondary_decision']}.** {r['reason']}", '',r['limits'],'']
        for e in r['evidence']:lines += [f"PDF page {e['pdf_page']} (normalized passage):",'','> '+e['excerpt'],'']
    lines += ['[Group and extraction guide](../../../papers/non_reviews/secondary_clinical_llm/README.md) - [Structured assessment](Secondary_Clinical_LLM_Eligibility_Assessment.json)','']
    (OUT/'Secondary_Clinical_LLM_Eligibility_Assessment.md').write_text('\n'.join(lines),encoding='utf-8')
    print(json.dumps(dict(assessed=26,decisions=counts,evidence_passages=sum(len(r['evidence']) for r in assessed)),indent=2))


if __name__=='__main__':main()
