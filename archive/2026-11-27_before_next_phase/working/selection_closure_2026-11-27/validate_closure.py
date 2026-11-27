"""Verify closure decisions, preservation of source files, and saved workbook counts."""
import csv,json,hashlib,re,ast,sys,importlib.util
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import openpyxl
ROOT=Path(__file__).resolve().parents[2];WORK=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'scripts'))
from historical_sources import historical_source
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
closed=rows(WORK/'Closed_Reports.csv');assert len(closed)==len({r['source_id'] for r in closed})==132
assert Counter(r['closure_code'] for r in closed)=={'C1':104,'C2':28}
assert all(r['current_decision']=='Exclude from review' and r['closure_date']=='2026-11-27' for r in closed)
for p in [WORK/'Pending_Reports.csv',ROOT/'working/phase2_2026-11-26/Pending_Reports.csv']:assert rows(p)==[]
screen=rows(WORK/'Screening_Register.csv');assert len(screen)==542
sb={r['source_id']:r for r in screen};assert all(sb[r['source_id']]['current_decision']=='Exclude from review' for r in closed)
selected=rows(ROOT/'working/phase2_2026-11-26/Paper_Registry.csv');assert len(selected)==85
assert not {r['source_id'] for r in selected}&{r['source_id'] for r in closed}
index=rows(ROOT/'research-papers/Paper_Index.csv');assert Counter(r['decision'] for r in index)=={'Include':85,'Exclude':7}
original=json.loads((WORK/'pdf_baseline.json').read_text(encoding='utf-8'))
current={p.relative_to(ROOT).as_posix() for directory in ['research-papers','review-papers'] for p in (ROOT/directory).glob('*.pdf')}
assert current==set(original)
for rel,digest in original.items():assert hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()==digest,rel
patches=json.loads((WORK/'workbook_patches.json').read_text(encoding='utf-8'))
spec=importlib.util.spec_from_file_location('old_patch',ROOT/'working/phase2_2026-11-26/apply_workbook_patches.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
packaging={}
packaging_manifest=ROOT/'working/phase5_6_2026-11-27/Workbook_Link_Changes.json'
if packaging_manifest.exists():
    spec=importlib.util.spec_from_file_location('submission_check',packaging_manifest.parent/'validate_submission.py')
    package_check=importlib.util.module_from_spec(spec);spec.loader.exec_module(package_check)
    assert package_check.workbook_preservation()==1360
    packaging={r['workbook']:r for r in json.loads(packaging_manifest.read_text(encoding='utf-8'))}
for rel,change in patches.items():
    f=historical_source(ROOT/rel);before=WORK/'backup'/rel
    old=openpyxl.load_workbook(before,data_only=False);new=openpyxl.load_workbook(f,data_only=False);cache=openpyxl.load_workbook(f,data_only=True)
    assert old.sheetnames==new.sheetnames
    with ZipFile(before) as z1,ZipFile(f) as z2:
        assert set(z1.namelist())==set(z2.namelist());paths=m.sheet_paths(z1);allowed={paths[n] for n in change}
        for name in z1.namelist():
            if name in allowed:continue
            if rel in packaging and name in packaging[rel]['modified_parts']:
                # The later standalone package changes only proven PDF targets.
                with ZipFile(ROOT/packaging[rel]['backup']) as packaged_before:
                    assert z1.read(name)==packaged_before.read(name),(rel,name)
            else:assert z1.read(name)==z2.read(name),(rel,name)
    for s in new:
        prev=old[s.title];assert s.freeze_panes==prev.freeze_panes and str(s.merged_cells)==str(prev.merged_cells)
        assert str(s.data_validations)==str(prev.data_validations) and list(s.tables)==list(prev.tables)
        for row in s:
            for c in row:
                expected=change.get(s.title,{}).get(c.coordinate,prev[c.coordinate].value)
                if isinstance(expected,dict):expected=expected['formula']
                assert c.value==expected,(rel,s.title,c.coordinate)
                assert c.data_type!='e' and cache[s.title][c.coordinate].data_type!='e'
                assert c.style_id==prev[c.coordinate].style_id,(rel,s.title,c.coordinate,'style changed')
w=openpyxl.load_workbook(ROOT/'01_Search_and_PRISMA/Screening_Records_542.xlsx',data_only=True);data=list(w['Screening'].values)[1:]
for c in closed:
    r=data[int(c['screening_row'])-2];assert str(r[1])==c['source_id'];assert r[13]==c['closure_reason']
    assert r[12]==('Exclude' if c['closure_code']=='C2' else None)
counts=[339,203,542,3,539,277,262,25,237,104,133,48,85,0]
assert [w['PRISMA counts'].cell(i,2).value for i in range(2,16)]==counts
assert sum(r[12]=='Exclude' for r in data)==48 and sum(r[12]=='Include' for r in data)==85 and sum(r[12]=='Pending' for r in data)==0
assert sum(r[17]=='Not retrieved' for r in data)==104
for file,tab in [('Full_taxonomy.xlsx','Overview'),('Taxonomy_By_Category.xlsx','Summary')]:
    wb=openpyxl.load_workbook(ROOT/'Agentic_AI_Clinical'/file,data_only=True)
    assert wb[tab]['B4'].value==85 and wb[tab]['B5'].value==0
for p in WORK.glob('*.py'):ast.parse(p.read_text(encoding='utf-8'))
for p in [ROOT/'README.md',ROOT/'HANDOFF.md',ROOT/'research-papers/README.md']:
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
        assert (p.parent/link).exists(),(p,link)
result={'included_reports':85,'closed_candidates':132,'not_retrieved':104,'full_text_excluded_total':48,'new_user_directed_full_text_exclusions':28,'open_candidate_decisions':0,'source_pdf_names_and_hashes_unchanged':len(original),'modified_workbooks':len(patches),'unrelated_workbook_parts_cells_and_styles':'Preserved','independent_verification':'Pending','native_excel_execution':'Not performed'}
(WORK/'validation_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
