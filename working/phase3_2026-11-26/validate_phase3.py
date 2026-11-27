"""Audit saved Phase 3 artifacts independently of the workbook authoring code."""
import csv,json,re,hashlib,math,ast
from pathlib import Path
from collections import Counter
from urllib.parse import unquote
from zipfile import ZipFile
import xml.etree.ElementTree as ET
import openpyxl
import pymupdf
from inspect_evidence import ROOT,WORK,REG,pages
D=json.loads((WORK/'analysis.json').read_text(encoding='utf-8'));R=D['records'];ids=[r['paper_id'] for r in R]
assert ids==[r['paper_id'] for r in REG] and len(set(ids))==85
full=ROOT/'Agentic_AI_Clinical/Full_taxonomy.xlsx';cat=ROOT/'Agentic_AI_Clinical/Taxonomy_By_Category.xlsx'
F=openpyxl.load_workbook(full,data_only=False);FC=openpyxl.load_workbook(full,data_only=True)
C=openpyxl.load_workbook(cat,data_only=False);CC=openpyxl.load_workbook(cat,data_only=True)
assert len(F.sheetnames)==10 and len(C.sheetnames)==15
assert [F['Full taxonomy'].cell(1,c).value for c in range(6,91)]==ids
assert [F['Full taxonomy'].cell(2,c).value for c in range(6,91)]==[r['published_title'] for r in R]
for i,r in enumerate(R,6):
    reg=F['Registry'];assert reg.cell(i,1).value==r['paper_id']
    assert reg.cell(i,2).value==r['published_title'] and reg.cell(i,5).value==r['pdf_filename']
    assert reg.cell(i,13).value=='Pending'
    assert F['Datasets'].cell(i,6).value==r['access']
    assert F['Models'].cell(i,3).value==r['model_configuration']
for i,name in enumerate(C.sheetnames[1:]):
    s=C[name];cached=CC[name];assert cached['C4'].value==85
    assert s.freeze_panes=='C3' and len(s.tables)==1
    counts=Counter()
    for j,r in enumerate(R,23):
        assert s.cell(j,1).value==r['paper_id'] and s.cell(j,2).value==r['published_title']
        value=s.cell(j,3).value;counts[value]+=1
        assert value==r['categories'][i]==F['Full taxonomy'].cell(11+2*i,6+j-23).value
    assert dict(counts)==D['counts'][f'D{i+1}']
    total=0;share=0
    for rr in range(7,7+len(counts)):
        label=s.cell(rr,2).value
        assert s.cell(rr,3).data_type=='f' and 'COUNTIF' in s.cell(rr,3).value
        assert cached.cell(rr,3).value==counts[label]
        pct=cached.cell(rr,4).value;assert math.isclose(pct,counts[label]/85)
        total+=cached.cell(rr,3).value;share+=pct
    assert total==85 and math.isclose(share,1)
for wb in [F,FC,C,CC]:
    for s in wb:
        for row in s:
            for cell in row:
                assert cell.data_type!='e',(s.title,cell.coordinate,cell.value)
                if isinstance(cell.value,str):assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',cell.value)
for summary in [FC['Overview'],CC['Summary']]:
    for rr,(k,v) in enumerate(D['access_counts'].items(),11):
        assert summary.cell(rr,1).value==k and summary.cell(rr,2).value==v
        assert math.isclose(summary.cell(rr,3).value,v/85)

links=0;axes=0;chart_counts=[]
REL='http://schemas.openxmlformats.org/package/2006/relationships';CH='http://schemas.openxmlformats.org/drawingml/2006/chart'
for file in [full,cat]:
    with ZipFile(file) as z:
        charts=[n for n in z.namelist() if re.match(r'xl/(?:drawings/)?charts/chart\d+\.xml$',n)]
        chart_counts.append(len(charts))
        for n in charts:
            doc=ET.fromstring(z.read(n))
            for axis in doc.findall(f'.//{{{CH}}}valAx'):
                assert axis.find(f'{{{CH}}}scaling/{{{CH}}}min').attrib['val']=='0';axes+=1
            for formula in doc.findall(f'.//{{{CH}}}f'):assert '#REF!' not in (formula.text or '')
        for n in z.namelist():
            if n.endswith('.xml') or n.endswith('.rels'):ET.fromstring(z.read(n))
            if not re.match(r'xl/worksheets/_rels/sheet\d+\.xml.rels$',n):continue
            for rel in ET.fromstring(z.read(n)):
                if rel.attrib.get('Type','').endswith('/hyperlink'):
                    target=unquote(rel.attrib['Target']);assert (file.parent/target).resolve().is_file(),target;links+=1
assert chart_counts==[5,6] and links==1360 and axes==11
manifest=json.loads((WORK/'workbook_manifest.json').read_text(encoding='utf-8'))[0]
test=manifest['recalculationTest'];assert test['changed']==test['before']+1 and test['restored']==test['before']
for path,h in json.loads((WORK/'baseline.json').read_text(encoding='utf-8')).items():
    assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==h,path
for r in R:
    page_count=len(pages(r))
    for key in ['core_pages','result_pages']:
        assert all(1<=int(n)<=page_count for n in r[key].split(',')),(r['paper_id'],key)
for pid,fields in json.loads((WORK/'source_passages.json').read_text(encoding='utf-8')).items():
    r=next(r for r in R if r['paper_id']==pid);src=pages(r)
    for qs in fields.values():
        for q in qs:assert 1<=q['page']<=len(src) and q['text']
pdfs=[ROOT/'03_Taxonomy/Phase3_Taxonomy_Trees.pdf',ROOT/'05_Charts/Phase3_85_Reports/Within_Paper_Comparisons.pdf']
for file,count in zip(pdfs,[15,4]):
    doc=pymupdf.open(file);assert len(doc)==count
    for page in doc:
        assert page.get_text().strip();assert page.get_pixmap(matrix=pymupdf.Matrix(.25,.25)).width>100
        # Ensure every text block stays within the page, excluding no intentional bleed.
        for block in page.get_text('blocks'):
            assert block[0]>=0 and block[1]>=0 and block[2]<=page.rect.width+1 and block[3]<=page.rect.height+1,(file,block[:4])
assert {p.name for p in (ROOT/'Agentic_AI_Clinical').glob('*.xlsx')}=={'Full_taxonomy.xlsx','Taxonomy_By_Category.xlsx'}
for file in WORK.glob('*.py'):ast.parse(file.read_text(encoding='utf-8'))
result={'reports':85,'dimensions':14,'task_groups':11,'synchronized_categories':85*14,'native_pdf_links':links,'native_charts':sum(chart_counts),'zero_baseline_axes':axes,'source_passages':1991,'original_selected_pdf_hashes_unchanged':85,'formula_recalculation':test,'pdf_pages':19,'native_excel_execution':'Not performed','independent_clinical_verification':'Pending'}
(WORK/'validation_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
