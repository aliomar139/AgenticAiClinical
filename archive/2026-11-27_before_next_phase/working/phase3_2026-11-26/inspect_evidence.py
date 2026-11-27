"""Read the existing extraction and page-level source caches; never author XLSX."""
import csv, json, sys, re, hashlib, shutil
from pathlib import Path
import openpyxl
sys.stdout.reconfigure(encoding='utf-8')
ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent
P2=ROOT/'working/phase2_2026-11-26'
REG=list(csv.DictReader((P2/'Paper_Registry.csv').open(encoding='utf-8-sig')))
IDX=json.loads((P2/'pdf_index.json').read_text(encoding='utf-8'))
def pages(row):
    digest=hashlib.sha256((ROOT/row['pdf_path']).read_bytes()).hexdigest()
    return json.loads((P2/'pdf_text'/f'{digest}.json').read_text(encoding='utf-8'))
def init():
    sources=['03_Taxonomy/Taxonomy_14_Dimensions.docx','03_Taxonomy/All_Taxonomy_Trees.pdf','04_Included_Papers/Study_Feature_Extraction_38.xlsx','04_Included_Papers/Study_Taxonomy_Matrix_38.xlsx','README.md']
    baseline={}
    for rel in sources:
        src=ROOT/rel; dst=WORK/'backup'/rel; dst.parent.mkdir(parents=True,exist_ok=True)
        if not dst.exists(): shutil.copy2(src,dst)
    for row in REG:
        baseline[row['pdf_path']]=hashlib.sha256((ROOT/row['pdf_path']).read_bytes()).hexdigest()
    (WORK/'baseline.json').write_text(json.dumps(baseline,indent=2),encoding='utf-8')
    old=openpyxl.load_workbook(ROOT/'04_Included_Papers/Study_Feature_Extraction_38.xlsx',data_only=True).worksheets[0]
    data={}
    for c in range(6,44):
        key=str(old.cell(1,c).value).split()[0]
        data[key]={str(old.cell(r,2).value or old.cell(r,1).value):old.cell(r,c).value for r in range(6,40)}
    (WORK/'historical_extraction.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8')
    professor=ROOT/'AgenticAiClinical_Archive/2026-11-14_pre_38/papers/reference/professor/Health Systematic Review_O/Systematic_ReviewO.xlsx'
    w=openpyxl.load_workbook(professor,data_only=True)
    print('PROFESSOR',[(s.title,s.max_row,s.max_column) for s in w])
    for r in w.worksheets[0].iter_rows(min_row=1,max_row=168,max_col=5,values_only=True):
        if any(v is not None for v in r): print(r)
    print('OLD FIELDS',list(next(iter(data.values())).keys()))
    print('REGISTRY')
    for row in REG: print(row['paper_id'],row['published_title'])
def show(ids,mode):
    for row in REG:
        if row['paper_id'] not in ids: continue
        texts=pages(row)
        print('\n===',row['paper_id'],row['published_title'],'===',len(texts),'pages')
        if mode=='details':
            for label,pattern in [('Data',r'dataset|patients|train.{0,10}test|data availability|data sharing'),('Models',r'(?:we (?:use|used|chose|selected|adopted)|backbone|implemented using|model selection|based on).{0,100}(?:GPT|Qwen|Gemini|Claude|Llama|Mistral|DeepSeek)|(?:GPT|Qwen|Gemini|Claude|Llama|Mistral|DeepSeek).{0,80}(?:selected|chosen|backbone)'),('Architecture',r'(?:memory|planning|tool|agent).{0,80}(?:consists|comprises|iterative|dynamic|shared|short.term|long.term|execute|select)')]:
                found=[]
                for i,t in enumerate(texts[1:]):
                    if re.match(r'^\s*References\s*\n',t): continue
                    norm=re.sub(r'\s+',' ',t)
                    for m in list(re.finditer(pattern,norm,re.I))[:2]:
                        chunk=norm[max(0,m.start()-100):m.end()+350]
                        found.append(f'p{i+2}: {chunk}')
                print(label,':',' ... '.join(found)[:1500])
        elif mode=='abstract':
            meta=json.loads((P2/'pubmed_verified.json').read_text(encoding='utf-8')).get(row['source_id'],{})
            print(meta.get('abstract','')[:5300] or re.sub(r'\s+',' ',texts[0])[:4500])
            for i,t in enumerate(texts):
                if i<1: continue
                matches=list(re.finditer(r'(?:GPT[-– ]?[345]|DeepSeek|Llama|Qwen|Claude|Gemini|Mistral)[\w.\-– /]{0,40}',t,re.I))
                if matches:
                    print('Models, PDF p'+str(i+1)+':','; '.join(m.group() for m in matches[:10]))
                    if i>2: break
        elif mode=='packet':
            first=re.sub(r'\s+',' ',texts[0])
            print('PDF p1:',first[:3600])
            old=json.loads((WORK/'historical_extraction.json').read_text(encoding='utf-8')).get(row['paper_id'])
            if old:
                for key in ['Data access','Model or clinical product','System structure','Evaluation sample','Reason for model choice','Results per model']:
                    print(key,':',str(old.get(key,''))[:1100])
        elif mode=='front':
            for i,t in enumerate(texts[:2]): print(f'PDF p{i+1}:',t[:10000])
        elif mode.startswith('p:'):
            for n in map(int,mode[2:].split(',')):
                if n<=len(texts): print(f'PDF p{n}:',texts[n-1])
        else:
            pat=re.compile(mode,re.I)
            for i,t in enumerate(texts):
                hits=[m.start() for m in pat.finditer(t)]
                if hits:
                    spans=[]
                    for k in hits:
                        a=max(0,k-250); b=min(len(t),k+650)
                        if spans and a<=spans[-1][1]: spans[-1]=(spans[-1][0],b)
                        else: spans.append((a,b))
                    print(f'PDF p{i+1}:',' ... '.join(t[a:b] for a,b in spans)[:4500])
if __name__=='__main__':
    if sys.argv[1]=='init': init()
    else: show(sys.argv[1].split(','),sys.argv[2] if len(sys.argv)>2 else 'front')
