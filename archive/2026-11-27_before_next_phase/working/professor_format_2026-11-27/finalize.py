import json
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import openpyxl

root=Path(__file__).resolve().parents[2]
work=Path(__file__).parent
target=root/'Agentic_AI_Clinical/Systematic_Review_Our_Work.xlsx'
data=json.loads((work/'data.json').read_text(encoding='utf-8'))
ns='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
rels_ns='http://schemas.openxmlformats.org/package/2006/relationships'
docrel='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
ET.register_namespace('',ns)
ET.register_namespace('r',docrel)
with zipfile.ZipFile(target) as z:
    parts={i.filename:z.read(i.filename) for i in z.infolist()}
sheet=ET.fromstring(parts['xl/worksheets/sheet1.xml'])
links=ET.Element(f'{{{ns}}}hyperlinks')
rels=ET.Element('Relationships',xmlns=rels_ns)
all_links={**data['links'], **{cell.replace('5','1'):pdf for cell,pdf in data['links'].items()}}
for i,(cell,pdf) in enumerate(all_links.items(),1):
    rid=f'rIdPdf{i}'
    ET.SubElement(links,f'{{{ns}}}hyperlink',{'ref':cell,f'{{{docrel}}}id':rid})
    ET.SubElement(rels,'Relationship',{'Id':rid,'Type':docrel+'/hyperlink','Target':pdf,'TargetMode':'External'})
# XLSX sequence: hyperlinks follow data/formatting/validations, before print options.
before={'printOptions','pageMargins','pageSetup','headerFooter','rowBreaks','colBreaks','drawing','legacyDrawing','extLst'}
position=next((i for i,c in enumerate(sheet) if c.tag.split('}')[-1] in before),len(sheet))
sheet.insert(position,links)
parts['xl/worksheets/sheet1.xml']=ET.tostring(sheet,encoding='utf-8',xml_declaration=True)
parts['xl/worksheets/_rels/sheet1.xml.rels']=ET.tostring(rels,encoding='utf-8',xml_declaration=True)
temporary=target.with_suffix('.xlsx.tmp')
with zipfile.ZipFile(temporary,'w',zipfile.ZIP_DEFLATED) as z:
    for name,content in parts.items():z.writestr(name,content)
temporary.replace(target)

# Independent full-matrix comparison after reopening the actual deliverable.
actual=openpyxl.load_workbook(target,data_only=True)['Full taxonomy']
original=openpyxl.load_workbook(root/'Agentic_AI_Clinical/Full_taxonomy.xlsx',data_only=True)['Full taxonomy']
diff=[]
for r in range(1,59):
    for c in range(6,91):
        expected=original.cell(r,c).value
        if r==3:expected=int(expected)
        if actual.cell(r,c).value!=expected:diff.append(actual.cell(r,c).coordinate)
assert not diff, f'Matrix discrepancies: {diff}'
assert len(set(actual.cell(1,c).value for c in range(6,91)))==85
assert actual.max_row==58 and actual.max_column==90
assert actual.freeze_panes=='F2',actual.freeze_panes
for cell,pdf in all_links.items():
    assert actual[cell].hyperlink.target==pdf
    assert (target.parent/pdf).is_file(),(cell,pdf)
assert not [c.coordinate for row in actual for c in row if c.data_type=='e']
report={'reports':85,'fields':58,'matched_data_cells':58*85,'pdf_links':len(all_links),'freeze_panes':actual.freeze_panes,'discrepancies':0}
(work/'validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report))
