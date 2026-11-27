"""Collect page-addressed primary-source passages for the Phase 3 extraction."""
import csv,json,re,sys
from inspect_evidence import ROOT,WORK,P2,REG,pages
sys.stdout.reconfigure(encoding='utf-8')
ANN={r['paper_id']:r for r in csv.DictReader((WORK/'annotations.tsv').open(encoding='utf-8'),delimiter='\t')}
FIELDS={
 'collection':r'(?<![a-z])(?:retrospectively (?:collected|reviewed|enrolled)|prospectively (?:collected|enrolled)|data (?:collection|source)|study (?:population|cohort)|dataset construction|cohort selection|inclusion criteria)',
 'data_access':r'data (?:availability|sharing)|availability of data|data.{0,35}(?:publicly available|available (?:upon|on|from)|not publicly|cannot be shared)|dataset.{0,25}(?:available at|publicly available)',
 'split':r'train(?:ing)? (?:set|cohort|data)|test(?:ing)? (?:set|cohort|data)|validation (?:set|cohort|data)|cross.validation|held.out|data(?:set)? split',
 'preprocessing':r'pre.?process|de.?identif|anonymi[sz]|normaliz(?:ation|ed)|missing (?:data|values)|imput(?:ation|ed)|chunk(?:ing|ed)|standardiz(?:ed|ation)',
 'external_validation':r'external validation|independent (?:test|cohort|dataset)|multi.?cent(?:er|re)|second (?:center|institution)|cross.dataset',
 'model_details':r'backbone|all (?:LLM )?agents.{0,25}(?:use|implemented|model)|(?:we (?:use|used|chose|selected|adopted)|implemented using|based on).{0,90}(?:GPT|Qwen|Gemini|Claude|Llama|Mistral|DeepSeek)',
 'model_rationale':r'(?:selected|chosen|chose|choose).{0,160}(?:because|due to|for (?:its|their)|capabilit|balance|cost|privacy|perform)|(?:because|due to).{0,130}(?:selected|chosen|chose)',
 'adaptation':r'fine.tun(?:ing|ed)|LoRA|supervised training|in.context learning|reinforcement learning|preference optimiz|prompt optimiz|zero.shot|few.shot',
 'planning':r'(?:agent|planner|planning).{0,65}(?:select|action|iterat|decompos|adaptive|dynamic)|(?:self.correct|self.reflect|reasoning loop|thought.action.observation)',
 'memory':r'long.term memory|short.term memory|shared memory|case memory|decision memory|notebook|persistent memory|conversation history|optimization history|working memory',
 'tools':r'(?:tool|API|function calling|code execution|TPS|calculator|SQL|ESAPI).{0,80}(?:agent|call|execut|use|interact|invok)|(?:agent).{0,70}(?:tool|API|calculat|search|retriev)',
 'collaboration':r'(?:agent|specialist).{0,70}(?:collaborat|coordinat|supervis|debate|discuss|consensus|communicat|role)|(?:orchestrat|multi.agent architecture)',
 'human_oversight':r'human.in.the.loop|clinician (?:review|oversight|supervision)|physician (?:review|oversight|intervention)|escalat|defer(?:ral|red)|human oversight|manual verification',
 'safety_privacy':r'HIPAA|privacy|data protection|safety (?:guard|check|score|evaluat|constraint)|harm potential|hallucination rate|adverse (?:event|safety)|inappropriate responses|safety stress',
 'efficiency':r'latency|wall.clock|inference time|tokens|computational (?:cost|efficiency)|execution time|response time',
 'limitations':r'(?:study|work|framework|evaluation).{0,35}limitations|several limitations|limited (?:to|by)|generalizability|future (?:work|studies|research)',
 'dataset_numbers':r'(?:\b[0-9][0-9,]+\b.{0,30}(?:patients|cases|records|notes|samples|reports|transcripts|questions)|(?:patients|cases|samples|reports|cohort|dataset).{0,35}(?:n\s*=|[0-9][0-9,]+))',
}
def norm(t):
    t=re.sub(r'(?<=\w)[\-\u00ad]\s*\n(?=\w)','',t)
    return re.sub(r'\s+',' ',t).strip()
def snippets(texts,pattern,core,limit=2):
    candidates=[]
    for pi,t in enumerate(texts,1):
        t=norm(t)
        for m in re.finditer(pattern,t,re.I):
            a=max(t.rfind('. ',0,m.start()),t.rfind(': ',0,m.start()),0)
            a=a+2 if a else max(0,m.start()-90)
            b=t.find('. ',m.end()+130)
            if b<0: b=m.end()+450
            b=min(b+1,a+1300,len(t))
            chunk=t[a:b]
            if len(chunk)<40: continue
            # Prefer methods/results and declared core pages; penalize bibliography entries.
            score=(2 if pi in core else 0)+(1 if pi>1 else 0)
            score+=len(re.findall(r'\b(?:we|our|used|collected|selected|cohort|test|train|patients|cases)\b',chunk,re.I))/8
            score-=len(re.findall(r'\b(?:doi|arxiv|et al|https|[12][09]\d\d;)\b',chunk,re.I))*1.0
            if re.search(r'(?:Data availability|Data sharing)',m.group(),re.I): score+=5
            candidates.append((score,pi,chunk))
    candidates.sort(key=lambda v:-v[0])
    chosen=[]
    for score,pi,t in candidates:
        if any(pi==p and (t[:70] in old or old[:70] in t) for p,old in chosen): continue
        chosen.append((pi,t))
        if len(chosen)==limit: break
    return [{'page':p,'text':t} for p,t in sorted(chosen)]
out={}
for row in REG:
    a=ANN[row['paper_id']]; texts=pages(row); core=set(map(int,a['core_pages'].split(',')))
    out[row['paper_id']]={key:snippets(texts,pat,core,3 if key in ['split','dataset_numbers','model_details'] else 2) for key,pat in FIELDS.items()}
(WORK/'source_passages.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
if len(sys.argv)>1:
    field=sys.argv[1]
    for row in REG:
        if int(row['paper_id'][1:])<49: continue
        print(row['paper_id'],':',' | '.join(f"p{s['page']}: {s['text']}" for s in out[row['paper_id']][field])[:800])
print('Saved source passages for',len(out),'reports')
