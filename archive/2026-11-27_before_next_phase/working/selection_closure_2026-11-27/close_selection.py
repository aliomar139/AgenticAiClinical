"""Close the user-selected 132 candidates while preserving stage and source history."""
import csv,json,hashlib,shutil,re,sys,importlib.util
from pathlib import Path
from collections import Counter
from zipfile import ZipFile
import xml.etree.ElementTree as ET
import openpyxl
ROOT=Path(__file__).resolve().parents[2];WORK=Path(__file__).resolve().parent
P2=ROOT/'working/phase2_2026-11-26';P3=ROOT/'working/phase3_2026-11-26'
DATE='2026-11-27'
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def write(p,data,headers=None):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=headers or list(data[0]));w.writeheader();w.writerows(data)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def backup(rel):
    src=ROOT/rel;dst=WORK/'backup'/rel;dst.parent.mkdir(parents=True,exist_ok=True)
    if not dst.exists():shutil.copy2(src,dst)
def prepare():
    pending=rows(P2/'Pending_Reports.csv');screen=rows(P2/'Screening_Register.csv')
    assert len(pending)==len({r['source_id'] for r in pending})==132
    bysid={r['source_id']:r for r in screen};selected=rows(P2/'Paper_Registry.csv')
    assert not {r['source_id'] for r in pending}&{r['source_id'] for r in selected}
    closed=[];patches={};flow=json.loads((P2/'phase2_summary.json').read_text(encoding='utf-8'))['flow'].copy()
    for r in pending:
        s=bysid[r['source_id']];unretrieved=s['full_text_source']=='Not retrieved'
        code='C1' if unretrieved else 'C2'
        reason=('C1 Report not retrieved at review closure; user directed no further retrieval.' if unretrieved else 'C2 Excluded by user at review closure because eligibility remained unresolved; no new criterion failure asserted.')
        closed.append(dict(r,closure_date=DATE,closure_code=code,current_decision='Exclude from review',prisma_stage='Not retrieved' if unretrieved else 'Full-text exclusion',closure_reason=reason,authority='User instruction: drop all non text and the 28'))
    assert Counter(r['closure_code'] for r in closed)=={'C1':104,'C2':28}
    closedby={r['source_id']:r for r in closed}
    for r in screen:
        c=closedby.get(r['source_id'])
        r.update(current_decision='Exclude from review' if c else ('Include' if r['phase2_status']=='Include' else r['phase2_status']),current_reason=c['closure_reason'] if c else r['phase2_reason'],closure_code=c['closure_code'] if c else '',closure_date=DATE if c else '')
    write(WORK/'Closed_Reports.csv',closed);write(WORK/'Screening_Register.csv',screen)
    write(WORK/'Pending_Reports.csv',[],list(pending[0]))
    flow.update(full_text_excluded=48,pending_full_text_decisions=0)
    assert flow['reports_sought']==flow['not_retrieved']+flow['full_text_assessed']
    assert flow['full_text_assessed']==flow['included']+flow['full_text_excluded']
    summary={'date':DATE,'authority':'User-directed closure of all 132 pending candidates','included_reports':85,'closed_candidates':132,'not_retrieved_closed':104,'unresolved_eligibility_excluded':28,'open_candidate_decisions':0,'flow':flow,'independent_review':'Pending','included_registry':'working/phase2_2026-11-26/Paper_Registry.csv','closure_log':'working/selection_closure_2026-11-27/Closed_Reports.csv','pdf_files_deleted':0}
    (WORK/'selection_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    files=['README.md','HANDOFF.md','research-papers/README.md','research-papers/Paper_Index.csv','Source_Inventory_2026-11-14.csv','working/phase2_2026-11-26/Pending_Reports.csv','working/phase2_2026-11-26/phase2_summary.json','working/phase2_2026-11-26/ELIGIBILITY_AMENDMENT.txt','working/phase3_2026-11-26/analysis.json','working/phase3_2026-11-26/build_workbooks.mjs','working/phase3_2026-11-26/PHASE3_ANALYSIS.txt','working/phase3_2026-11-26/finalize_phase3.py','05_Charts/Visual_Atlas/chart_summary_and_checks.json']
    for rel in files:backup(rel)
    main='01_Search_and_PRISMA/Screening_Records_542.xlsx'
    backup(main);w=openpyxl.load_workbook(ROOT/main)
    sc={};sheet=w['Screening']
    for c in closed:
        nr=int(c['screening_row']);assert str(sheet.cell(nr,2).value)==c['source_id']
        sc['N'+str(nr)]=c['closure_reason']
        prev=str(sheet.cell(nr,17).value or '')
        sc['Q'+str(nr)]=(prev+'\n' if prev else '')+f"Review closed {DATE}: {c['closure_reason']} Historical Phase 2 reason: {c['reason']}"
        if c['closure_code']=='C2':assert sheet.cell(nr,13).value=='Pending';sc['M'+str(nr)]='Exclude'
        else:assert sheet.cell(nr,13).value is None
    patches[main]={'Screening':sc,'How to use':{'A1':'Selection closed 27 November 2026; E8 remains withdrawn','A4':'The user closed all 132 pending candidates: 104 not retrieved and 28 unresolved-eligibility exclusions. No active retrieval queue remains. See working/selection_closure_2026-11-27/Closed_Reports.csv.','A21':'Current selected set: 85 reports in working/phase2_2026-11-26/Paper_Registry.csv. Closure decisions and current screening snapshot: working/selection_closure_2026-11-27/. Independent verification remains pending.'},'PRISMA counts':{'A14':'INCLUDED REPORTS','C13':'20 prior full-text exclusions + 28 user-directed unresolved-eligibility exclusions at closure','C14':'Selection closed 27 November 2026; independent verification pending','C15':'All 28 prior full-text holds excluded by user at closure'}}
    for nr in range(2,16):patches[main]['PRISMA counts']['B'+str(nr)]={'formula':w['PRISMA counts'].cell(nr,2).value}
    for rel in ['Agentic_AI_Clinical/Full_taxonomy.xlsx','Agentic_AI_Clinical/Taxonomy_By_Category.xlsx']:
        backup(rel);wb=openpyxl.load_workbook(ROOT/rel);changes={}
        for s in wb:
            cc={}
            for row in s:
                for c in row:
                    if not isinstance(c.value,str):continue
                    v=c.value
                    if v=='Provisional Include':cc[c.coordinate]='Include'
                    elif v=='85 provisional reports. File-page references; source excerpts and SLR interpretations are distinguished.':cc[c.coordinate]='85 selected reports. Extraction requires independent verification; file-page sources and SLR interpretations are distinguished.'
            if s.title in ['Overview','Summary']:
                cc.update(A5='Open candidate decisions',B5=0,D4='Selection closed; verification pending',D6=DATE,A19='85 reports retained. User closed 132 candidates: 104 not retrieved and 28 unresolved-eligibility exclusions.')
            if s.title=='Extraction method':cc['B6']='85 selected reports. On 27 November 2026, the user closed all 132 pending candidates: 104 not retrieved and 28 unresolved-eligibility exclusions. All remain outside taxonomy denominators. Independent verification and cohort linkage checks remain pending.'
            if s.title=='Full taxonomy':cc['E7']='Selection closed by user; independent verification remains pending.'
            if cc:changes[s.title]=cc
        patches[rel]=changes
    for file in (ROOT/'04_Included_Papers').glob('*.xlsx'):
        changes={}
        for s in openpyxl.load_workbook(file):
            cc={c.coordinate:f'Current decision 27 November 2026: Exclude by user at review closure (eligibility unresolved). Historical record: {c.value}' for row in s for c in row if isinstance(c.value,str) and c.value.startswith('Phase 2: Pending;')}
            if cc:changes[s.title]=cc
        if changes:rel=file.relative_to(ROOT).as_posix();backup(rel);patches[rel]=changes
    (WORK/'workbook_patches.json').write_text(json.dumps(patches,indent=2,ensure_ascii=False),encoding='utf-8')
    baseline={p.relative_to(ROOT).as_posix():sha(p) for directory in ['research-papers','review-papers'] for p in (ROOT/directory).glob('*.pdf')}
    (WORK/'pdf_baseline.json').write_text(json.dumps(baseline,indent=2),encoding='utf-8')
    print('Prepared 132 closure decisions; 104 not retrieved + 28 full-text exclusions; backups and patches for',len(patches),'workbooks.')
def apply(only_workbooks=False):
    spec=importlib.util.spec_from_file_location('existing_patcher',P2/'apply_workbook_patches.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    patches=json.loads((WORK/'workbook_patches.json').read_text(encoding='utf-8'));logs=[]
    def replace(xml,address,value=None,formula=None,cache=None):
        # Source packages use both default and explicit worksheet namespace prefixes.
        found=re.search(r'<(?:\w+:)?c\b(?=[^>]*\br="'+address+r'")[^>]*(?:/>|>.*?</(?:\w+:)?c>)',xml,re.S)
        if not found:return mod.replace_cell(xml,address,value,formula=formula,cache=cache)
        old=found[0];prefix=re.match(r'<(\w+:)?c\b',old)[1] or ''
        plain=re.sub(r'<(/?)'+re.escape(prefix)+r'(c|is|t|f|v)\b',r'<\1\2',old) if prefix else old
        fresh=mod.replace_cell(plain,address,value,formula=formula,cache=cache)
        if prefix:fresh=re.sub(r'<(/?)(c|is|t|f|v)\b',lambda m:'<'+m[1]+prefix+m[2],fresh)
        return xml[:found.start()]+fresh+xml[found.end():]
    for rel,changes in patches.items():
        file=ROOT/rel;src=WORK/'backup'/rel;author=WORK/'artifact_edits'/Path(rel).name
        cache=openpyxl.load_workbook(author,data_only=True);form=openpyxl.load_workbook(author,data_only=False)
        with ZipFile(src) as z:parts={n:z.read(n) for n in z.namelist()};info={i.filename:i for i in z.infolist()};paths=mod.sheet_paths(z)
        for name,cells in changes.items():
            key=paths[name];xml=parts[key].decode('utf-8')
            for addr,wanted in cells.items():
                if isinstance(wanted,dict):
                    assert form[name][addr].value==wanted['formula'];v=cache[name][addr].value;assert isinstance(v,(int,float))
                    xml=replace(xml,addr,None,formula=wanted['formula'],cache=v)
                else:assert form[name][addr].value==wanted;xml=replace(xml,addr,wanted)
            parts[key]=xml.encode('utf-8');ET.fromstring(parts[key])
        tmp=WORK/(file.name+'.patched')
        with ZipFile(tmp,'w') as z:
            for n,b in parts.items():z.writestr(info[n],b)
        tmp.replace(file);logs.append({'file':rel,'changed_parts':[paths[n] for n in changes]})
    (WORK/'patch_log.json').write_text(json.dumps(logs,indent=2),encoding='utf-8')
    if only_workbooks:return
    pending_headers=list(rows(WORK/'Closed_Reports.csv')[0])[:16]
    write(P2/'Pending_Reports.csv',[],pending_headers)
    old=json.loads((P2/'phase2_summary.json').read_text(encoding='utf-8'));old.update(snapshot_as_of='2026-11-26',superseded_by='working/selection_closure_2026-11-27/selection_summary.json');(P2/'phase2_summary.json').write_text(json.dumps(old,indent=2),encoding='utf-8')
    closed={r['source_id']:r for r in rows(WORK/'Closed_Reports.csv')};index=rows(ROOT/'research-papers/Paper_Index.csv')
    for r in index:
        if r['source_id'] in closed:r['decision']='Exclude'
    write(ROOT/'research-papers/Paper_Index.csv',index)
    d=json.loads((P3/'analysis.json').read_text(encoding='utf-8'));d['selection_closure']=json.loads((WORK/'selection_summary.json').read_text(encoding='utf-8'));(P3/'analysis.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
    amendment='\n\nUSER-DIRECTED REVIEW CLOSURE 27 NOVEMBER 2026\nThe user directed removal of all 132 pending candidates. Retrieval is closed for 104\nnot-retrieved reports; these remain not retrieved, not scientific full-text exclusions.\nThe 28 assessed but unresolved candidates are excluded at review closure under C2.\nThis is a post hoc user selection decision, not new evidence of failure of E1-E7.\nThe retained set is 85 reports; independent verification and cohort linkage remain open.\nCurrent decisions: working/selection_closure_2026-11-27/Closed_Reports.csv.\n'
    with (P2/'ELIGIBILITY_AMENDMENT.txt').open('a',encoding='utf-8') as f:f.write(amendment)
    report=P3/'PHASE3_ANALYSIS.txt';report.write_text('CURRENT SELECTION UPDATE 27 NOVEMBER 2026\nThe user closed all 132 prior pending candidates: 104 not retrieved and 28 unresolved-eligibility exclusions. The active candidate queue is empty and 85 reports remain selected. Independent verification and cohort linkage remain pending. The report below records the original Phase 3 snapshot dated 26 November.\n\n'+report.read_text(encoding='utf-8'),encoding='utf-8')
    print('Applied targeted workbook cells; closed pending CSV; updated index, amendment and current selection metadata.')
if __name__=='__main__':
    if sys.argv[1]=='patch':apply(only_workbooks=True)
    else:globals()[sys.argv[1]]()
