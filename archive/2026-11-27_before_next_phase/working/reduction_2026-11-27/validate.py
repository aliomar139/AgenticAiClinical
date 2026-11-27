import json,hashlib,zipfile,math,os
from pathlib import Path
from lxml import etree as ET
import openpyxl

root=Path(__file__).resolve().parents[2];work=Path(os.environ.get('REDUCTION_WORKDIR',Path(__file__).parent));out=root/'Agentic_AI_Clinical'
d=json.loads((work/'deliverables.json').read_text(encoding='utf-8'))
N=len(d['selected_ids']);F=sum(f['retained']for f in d['features'])
NS='http://schemas.openxmlformats.org/spreadsheetml/2006/main';REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships';PKG='http://schemas.openxmlformats.org/package/2006/relationships';Q=lambda t:f'{{{NS}}}{t}'
def attach(path,sheet_number,links):
    with zipfile.ZipFile(path)as z:parts={i.filename:z.read(i.filename)for i in z.infolist()}
    name=f'xl/worksheets/sheet{sheet_number}.xml';sheet=ET.fromstring(parts[name])
    if sheet.find(Q('hyperlinks'))is not None:sheet.remove(sheet.find(Q('hyperlinks')))
    elem=ET.Element(Q('hyperlinks'))
    relpath=f'xl/worksheets/_rels/sheet{sheet_number}.xml.rels'
    rels=ET.fromstring(parts[relpath])if relpath in parts else ET.Element(f'{{{PKG}}}Relationships',nsmap={None:PKG})
    for rel in list(rels):
        if rel.attrib.get('Type')==REL+'/hyperlink':rels.remove(rel)
    for i,(cell,target)in enumerate(links.items(),1):
        rid=f'rIdPaper{i}'
        ET.SubElement(elem,Q('hyperlink'),{'ref':cell,f'{{{REL}}}id':rid})
        ET.SubElement(rels,f'{{{PKG}}}Relationship',{'Id':rid,'Type':REL+'/hyperlink','Target':target,'TargetMode':'External'})
    before={'printOptions','pageMargins','pageSetup','headerFooter','drawing','legacyDrawing','extLst'}
    pos=next((i for i,c in enumerate(sheet)if ET.QName(c).localname in before),len(sheet));sheet.insert(pos,elem)
    parts[name]=ET.tostring(sheet,encoding='utf-8',xml_declaration=True)
    parts[relpath]=ET.tostring(rels,encoding='utf-8',xml_declaration=True)
    temp=path.with_suffix('.xlsx.tmp')
    with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED)as z:
        for name,content in parts.items():z.writestr(name,content)
    temp.replace(path)

names=d.get('output_names',{'full':'Full_Taxonomy_Reduced_8.xlsx','analysis':'Reduction_Analysis.xlsx','compact':'Systematic_Review_Reduced_8.xlsx'})
pdfs=d['carbon']['links'];fullpath=out/names['full'];analysispath=out/names['analysis'];compactpath=out/names['compact']
attach(fullpath,1,{f'{openpyxl.utils.get_column_letter(i+6)}{r}':pdfs[pid]for i,pid in enumerate(d['selected_ids'])for r in [1,5]})
order=json.loads((work/'paper_output_order.json').read_text(encoding='utf-8'))
attach(analysispath,3,{f'A{i+6}':pdfs[pid]for i,pid in enumerate(order)})

full=openpyxl.load_workbook(fullpath,data_only=True)['Full taxonomy']
source=openpyxl.load_workbook(out/'Full_taxonomy.xlsx',data_only=True)['Full taxonomy']
source_columns={source.cell(1,c).value:c for c in range(6,91)}
source_rows=sorted(d['source_rows_retained']);matched=0
for newrow,oldrow in enumerate(source_rows,1):
    for c,pid in enumerate(d['selected_ids'],6):
        expected=source.cell(oldrow,source_columns[pid]).value
        if oldrow==3:expected=int(expected)
        assert full.cell(newrow,c).value==expected,(newrow,pid)
        matched+=1
assert full.max_row==48 and full.max_column==N+5
compact=openpyxl.load_workbook(compactpath,data_only=True)
assert compact.sheetnames==['Sheet1','Sheet2']
assert [compact[s['name']].cell(1,c).value for s in d['carbon']['sheets']for c in range(6,6+s['end']-s['start'])]==d['selected_ids']
for spec in d['carbon']['sheets']:
    s=compact[spec['name']]
    for block in d['carbon']['dimensions']:assert s.cell(block['start'],2).value==block['label']
    for block in d['carbon']['groups']:assert s.cell(block['start'],1).value==block['label']
    for offset,i in enumerate(range(spec['start'],spec['end']),6):
        for r,row in enumerate(d['carbon']['rows'],1):
            if row['kind']=='validation':assert s.cell(r,offset).value is True
            else:assert s.cell(r,offset).value==row['values'][i],(s.title,r,offset)

analysis=openpyxl.load_workbook(analysispath,data_only=True)
assert analysis.sheetnames==['Reduction','Alternatives','Papers','Features','Similarity']
assert analysis['Reduction']['B6'].value==85 and analysis['Reduction']['C6'].value==N
assert analysis['Reduction']['B7'].value==70 and analysis['Reduction']['C7'].value==F
features={f['feature_id']:f for f in d['features']}
kept=0
for row in list(analysis['Features'].values)[5:]:
    fid=row[0];f=features[fid]
    assert row[3:6]==(f['full_yes'],f['full_no'],f['full_unknown'])
    assert row[7:10]==(f['selected_yes'],f['selected_no'],f['selected_unknown'])
    assert sum(row[3:6])==85 and sum(row[7:10])==N
    if f['retained']:
        kept+=1;assert f['full_yes']>=9 and f['selected_yes']>=2
assert kept==F
pair_matches=[]
for a,i in enumerate(d['selected_indices']):
    for b,j in enumerate(d['selected_indices']):
        expected=d['method_similarity'][i][j]
        assert abs(analysis['Similarity'].cell(a+5,b+2).value-expected)<1e-12
        if a>b:pair_matches.append(expected)
assert min(pair_matches)>=d['recommended'].get('minimum_similarity',0)
assert abs(sum(pair_matches)/len(pair_matches)-d['recommended']['mean_similarity'])<.0001
paper_rows=list(analysis['Papers'].values)[5:]
assert len(paper_rows)==85 and sum(r[2]=='Focused subset'for r in paper_rows)==N
for p in [fullpath,analysispath,compactpath]:
    wb=openpyxl.load_workbook(p,data_only=True)
    assert not[(s.title,c.coordinate,c.value)for s in wb for row in s for c in row if c.data_type=='e']
    for s in wb:
        for row in s:
            for cell in row:
                if cell.hyperlink:
                    assert(p.parent/cell.hyperlink.target).is_file(),(p.name,cell.coordinate,cell.hyperlink.target)
for rel,digest in d['source_hashes'].items():assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==digest,rel
report={'baseline_reports':85,'proposed_reports':N,'binary_questions_before':70,'binary_questions_after':F,'full_text_fields_after':48,'full_text_values_matched':matched,'compact_values_matched':N*d['carbon']['last_field'],
 'feature_frequency_totals_verified':70,'pairwise_matches_verified':len(pair_matches),'mean_method_profile_agreement':sum(pair_matches)/len(pair_matches),'minimum_method_profile_agreement':min(pair_matches),
 'source_workbooks_unchanged':True,'outputs':[str(p)for p in [analysispath,fullpath,compactpath]],'native_excel_check':'Unavailable: Excel COM startup failed earlier in this session. Values, formulas, dropdown definitions and previews checked with file and artifact tools.'}
(work/'validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report))
