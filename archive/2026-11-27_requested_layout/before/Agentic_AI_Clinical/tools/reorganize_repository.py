"""One-time, reversible filesystem reorganization requested on 27 November 2026."""
import csv,hashlib,json,os,shutil,zipfile,urllib.parse,sys
from pathlib import Path
from lxml import etree as ET
import openpyxl

active=Path(__file__).resolve().parents[1];root=active.parent.resolve()
archive=root/'archive';snapshot=archive/'2026-11-27_before_next_phase';statepath=archive/'reorganization_state.json'
def checked(p):
    p=p.absolute()
    if not p.is_relative_to(root)or p==root or'.git'in p.relative_to(root).parts:raise ValueError(f'Unsafe target: {p}')
    return p
def digest(p):
    h=hashlib.sha256()
    with p.open('rb')as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def inventory(base):
    rows=[];errors=[]
    def error(e):errors.append(str(e))
    for here,dirs,files in os.walk(base,followlinks=False,onerror=error):
        for name in dirs[:]:
            p=Path(here)/name
            if p.is_symlink()or p.is_junction():
                dirs.remove(name);rows.append({'relative':str(p.relative_to(base)),'kind':'junction','target':os.readlink(p)})
        for name in files:
            p=Path(here)/name
            try:rows.append({'relative':str(p.relative_to(base)),'kind':'file','size':p.stat().st_size,'sha256':digest(p)})
            except OSError as e:errors.append(str(e))
    return rows,errors

if '--apply'not in sys.argv:raise SystemExit('Run with --apply only for the authorized reorganization.')
archive.mkdir(exist_ok=True)
if statepath.exists():
    state=json.loads(statepath.read_text(encoding='utf-8'))
else:
    keep={'.git','.gitattributes','.gitignore','README.md','requirements.txt','Agentic_AI_Clinical','archive'}
    moves=[]
    for p in root.iterdir():
        if p.name=='README.md':dest=snapshot/'README.md'
        elif p.name=='submission':dest=active/'submission'
        elif p.name in ['AgenticAiClinical_Archive','version_pre_edit']:dest=archive/'local_snapshots'/p.name
        elif p.name in keep:continue
        else:dest=snapshot/p.name
        checked(p);checked(dest);moves.append({'source':str(p.relative_to(root)),'destination':str(dest.relative_to(root))})
    for p in active.iterdir():
        if p.name in ['tools','research','submission','manuscript','Review_papers']:continue
        checked(p);dest=snapshot/'Agentic_AI_Clinical'/p.name;checked(dest)
        moves.append({'source':str(p.relative_to(root)),'destination':str(dest.relative_to(root))})
    selected=json.loads((active/'research/taxonomy_audit.json').read_text(encoding='utf-8'))
    book=openpyxl.load_workbook(root/'submission/Full_taxonomy_40.xlsx',data_only=True)
    matrix=book['Full taxonomy']
    reports=[{'id':matrix.cell(1,c).value,'title':matrix.cell(2,c).value,'filename':matrix.cell(5,c).value}for c in range(6,46)]
    state={'moves':moves,'reports':reports,'completed':[],'inventory':[],'inventory_errors':[]}
    statepath.write_text(json.dumps(state,indent=2),encoding='utf-8')

for move in state['moves']:
    if move['source']in state['completed']:continue
    source=checked(root/move['source']);dest=checked(root/move['destination'])
    if dest.exists():raise FileExistsError(dest)
    if source.is_dir():records,errors=inventory(source)
    else:records=[{'relative':'','kind':'file','size':source.stat().st_size,'sha256':digest(source)}];errors=[]
    state['inventory_errors'].extend(errors)
    # Both absolute paths are inside the workspace, and os.rename cannot fall
    # back to a recursive copy across volumes or follow dependency junctions.
    dest.parent.mkdir(parents=True,exist_ok=True);os.rename(source,dest)
    for record in records:
        p=dest/record['relative']if record['relative']else dest
        if record['kind']=='file':assert digest(p)==record['sha256'],str(p)
        else:assert os.readlink(p)==record['target'],str(p)
        state['inventory'].append({'original_path':str((source/record['relative']if record['relative']else source).relative_to(root)),'archived_path':str(p.relative_to(root)),**record})
    state['completed'].append(move['source']);statepath.write_text(json.dumps(state,indent=2),encoding='utf-8')
    print(json.dumps({'moved':move['source'],'to':move['destination'],'verified_entries':len(records),'unreadable_legacy_entries':len(errors)}),flush=True)

pdfdir=active/'Research_papers';reviewdir=active/'Review_papers';pdfdir.mkdir(exist_ok=True);reviewdir.mkdir(exist_ok=True)
copy_rows=[]
for report in state['reports']:
    source=snapshot/'Agentic_AI_Clinical/Research_papers'/report['filename'];dest=pdfdir/report['filename']
    if not dest.exists():shutil.copy2(source,dest)
    assert digest(source)==digest(dest)
    copy_rows.append({'file':str(dest.relative_to(root)),'source':str(source.relative_to(root)),'sha256':digest(dest),'role':'Selected primary report'})
reviewsource=snapshot/'Agentic_AI_Clinical/paper/SLRs'
for source in reviewsource.iterdir():
    if source.suffix.lower()!='.pdf':continue
    dest=reviewdir/source.name
    if not dest.exists():shutil.copy2(source,dest)
    assert digest(source)==digest(dest)
    copy_rows.append({'file':str(dest.relative_to(root)),'source':str(source.relative_to(root)),'sha256':digest(dest),'role':'Contextual review'})
assert len([x for x in copy_rows if x['role']=='Selected primary report'])==40
assert len([x for x in copy_rows if x['role']=='Contextual review'])==27
(pdfdir/'Paper_Titles.txt').write_text('\n'.join(f"{r['id']}\t{r['title']}"for r in state['reports'])+'\n',encoding='utf-8')
with(archive/'Move_Manifest.csv').open('w',newline='',encoding='utf-8-sig')as f:
    keys=['original_path','archived_path','kind','size','sha256','target'];writer=csv.DictWriter(f,fieldnames=keys);writer.writeheader();writer.writerows({k:r.get(k,'')for k in keys}for r in state['inventory'])
with(active/'research/Source_Files.csv').open('w',newline='',encoding='utf-8-sig')as f:
    writer=csv.DictWriter(f,fieldnames=list(copy_rows[0]));writer.writeheader();writer.writerows(copy_rows)
state['active_source_copies']=copy_rows;statepath.write_text(json.dumps(state,indent=2),encoding='utf-8')
print(json.dumps({'reorganization_complete':True,'move_count':len(state['moves']),'archived_entries_verified':len(state['inventory']),'primary_pdfs':40,'review_pdfs':27,'unreadable_legacy_entries':state['inventory_errors']}),flush=True)
