import copy
import os
import json
import math
import textwrap
import zipfile
from lxml import etree as ET
from pathlib import Path
import openpyxl
from PIL import ImageFont

root=Path(__file__).resolve().parents[2]
work=Path(os.environ.get('CARBON_WORKDIR',Path(__file__).parent))
data=json.loads((work/'carbon_data.json').read_text(encoding='utf-8'))
template=Path(r'C:\Users\user\Desktop\Systematic_ReviewO.xlsx')
out=root/os.environ.get('CARBON_FINAL_PATH','Agentic_AI_Clinical/Systematic_Review_Our_Work.xlsx')
NS='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG='http://schemas.openxmlformats.org/package/2006/relationships'
Q=lambda x:f'{{{NS}}}{x}'
with zipfile.ZipFile(template)as z:parts={i.filename:z.read(i.filename)for i in z.infolist()}
with zipfile.ZipFile(work/'carbon_values.xlsx')as z:authored={i.filename:z.read(i.filename)for i in z.infolist()}
parts['xl/sharedStrings.xml']=authored['xl/sharedStrings.xml']
template_book=openpyxl.load_workbook(template)
second=ET.fromstring(parts['xl/worksheets/sheet2.xml'])
wrapped_note_style=next(c.attrib['s']for c in second.findall('.//'+Q('c'))if c.attrib['r']=='A2')
font_cache={}
def fitted_lines(text,cell,width_px):
    font=cell.font
    family='calibri'if font.name=='Calibri'else'arial'
    suffix='bd'if font.b else''
    font_path=Path('C:/Windows/Fonts')/f'{family}{suffix}.ttf'
    if not font_path.exists():font_path=Path('C:/Windows/Fonts/arial.ttf')
    key=(str(font_path),float(font.sz or 10))
    if key not in font_cache:font_cache[key]=ImageFont.truetype(str(font_path),round(key[1]*96/72),layout_engine=ImageFont.Layout.BASIC)
    face=font_cache[key];count=0
    for paragraph in str(text or '').split('\n'):
        line='';lines=1
        for word in paragraph.split():
            proposal=(line+' '+word).strip()
            if face.getlength(proposal)<=width_px:line=proposal
            else:
                if line:lines+=1
                line=word
                while face.getlength(line)>width_px and len(line)>1:
                    cut=1
                    while cut<len(line)and face.getlength(line[:cut+1])<=width_px:cut+=1
                    line=line[cut:];lines+=1
        count+=lines
    return count*float(font.sz or 10)*1.35+10

def split(ref):
    return ''.join(c for c in ref if c.isalpha()),int(''.join(c for c in ref if c.isdigit()))
def col(n):
    s=''
    while n:n,i=divmod(n-1,26);s=chr(65+i)+s
    return s
def num(c):
    n=0
    for a in c:n=n*26+ord(a)-64
    return n
def linecount(text,width):
    return sum(max(1,len(textwrap.wrap(line,width=width,break_long_words=True,break_on_hyphens=False)))for line in str(text or '').split('\n'))

for si,spec in enumerate(data['sheets'],1):
    name=f'xl/worksheets/sheet{si}.xml'
    dest=ET.fromstring(parts[name]);original_cells={c.attrib['r']:c for c in dest.findall('.//'+Q('c'))}
    original_rows={int(r.attrib['r']):r for r in dest.findall(Q('sheetData')+'/'+Q('row'))}
    sheet=ET.fromstring(authored[name]);sd=sheet.find(Q('sheetData'))
    original_styles=lambda ref:original_cells.get(ref,ET.Element('c')).attrib.get('s','0')
    capacity=70 if si==1 else 80
    data_width=data.get('data_column_width',42)
    template_sheet=template_book[spec['name']]
    instruction_width=(template_sheet.column_dimensions['E'].width if 'E'in template_sheet.column_dimensions else template_sheet.sheet_format.defaultColWidth)*7-2
    endcol=col(5+spec['end']-spec['start'])
    for r in sd.findall(Q('row')):
        rn=int(r.attrib['r'])
        # Blank, styled paper columns retain the template's original capacity.
        cells={split(c.attrib['r'])[0]:c for c in r.findall(Q('c'))}
        for ci in range(1,capacity+1):
            cletter=col(ci)
            if cletter not in cells:
                cells[cletter]=ET.SubElement(r,Q('c'),{'r':f'{cletter}{rn}'})
        for cletter,c in cells.items():
            ci=num(cletter)
            if rn<=6:
                prototype=[1,2,3,4,6,6][rn-1]
                style=original_styles(f'{cletter if ci<=5 else "G"}{prototype}')
                if rn==2 and ci==1:style=wrapped_note_style
                if rn<=3 and ci==4:style=original_styles('D2')
            elif rn<=data['last_field']:
                group=next(g for g in data['groups']if g['start']<=rn<=g['end'])
                pr=group['prototype']
                if ci==1:style=original_styles(f'A{pr}')
                elif ci<=4:
                    sample={7:'B7',22:'D23',64:'C64',78:'C78'}[pr]
                    style=original_styles(sample)
                elif ci==5:style=original_styles('E7')
                else:style=original_styles('G23'if data['rows'][rn-1]['kind']=='binary'else'G27')
            elif rn==data['concluded']:style=original_styles(f'{cletter if ci<=5 else "G"}96')
            elif rn==data['validation']:style=original_styles(f'{cletter if ci<=5 else "G"}99')
            else:style=original_styles('B106'if rn==data['validation']+9 else'B98'if ci==2 else'A97')
            c.set('s',style)
        # Stable cell ordering is required for native Excel.
        ordered=sorted(list(r),key=lambda c:num(split(c.attrib['r'])[0]))
        r[:]=ordered
        if rn<=data['last_field']:
            specrow=data['rows'][rn-1]
            data_style='G23'if specrow['kind']=='binary'else'G27'
            longest=max(fitted_lines(v,template_sheet[data_style],data_width*7-1)for v in specrow['values'][spec['start']:spec['end']])
            label_height=fitted_lines(specrow['label'],template_sheet['D2'],174 if rn>=4 else 82)
            instruction_height=fitted_lines(specrow['instruction'],template_sheet['E7'],instruction_width)
            height=max(32,longest,label_height,instruction_height)
            if rn==2:height=max(height,fitted_lines(data['instruction'],template_book['Sheet2']['A2'],265))
            assert height<=409,('Text would exceed Excel row height',spec['name'],rn,height)
            r.set('ht',str(height));r.set('customHeight','1')
        else:r.set('ht','30'if rn<=data['validation']else'16');r.set('customHeight','1')
        r.attrib.pop('s',None)
        r.attrib.pop('customFormat',None)
    # Replace question-dependent elements; retain native template view, theme,
    # columns, page margins and every style definition without an API roundtrip.
    for tag in ['sheetData','mergeCells','conditionalFormatting','dataValidations','hyperlinks']:
        for child in list(dest):
            if child.tag==Q(tag):dest.remove(child)
    index=next((i for i,c in enumerate(dest)if c.tag==Q('pageMargins')),len(dest))
    dest.insert(index,sd);index+=1
    merges=ET.Element(Q('mergeCells'),{'count':str(len(data['merges']))})
    for ref in data['merges']:ET.SubElement(merges,Q('mergeCell'),{'ref':ref})
    dest.insert(index,merges);index+=1
    validations=ET.Element(Q('dataValidations'),{'count':'1'})
    refs=' '.join(f'F{a}:{endcol}{b}'for a,b in data['binary_ranges'])
    dv=ET.SubElement(validations,Q('dataValidation'),{'type':'list','allowBlank':'0','showErrorMessage':'1','errorTitle':'Use the coding options','error':'Select Yes, No or Unsure.','sqref':refs})
    ET.SubElement(dv,Q('formula1')).text='"Yes,No,Unsure"'
    dest.insert(index,validations);index+=1
    hyperlinks=ET.Element(Q('hyperlinks'))
    rels=ET.Element('Relationships',xmlns=PKG)
    for offset,pid in enumerate(data['rows'][0]['values'][spec['start']:spec['end']],6):
        for row in [1,6]:
            rid=f'rIdPdf{offset}_{row}'
            ET.SubElement(hyperlinks,Q('hyperlink'),{'ref':f'{col(offset)}{row}',f'{{{REL}}}id':rid})
            ET.SubElement(rels,'Relationship',{'Id':rid,'Type':REL+'/hyperlink','Target':data['links'][pid],'TargetMode':'External'})
    dest.insert(index,hyperlinks)
    dest.find(Q('dimension')).set('ref',f'A1:{col(capacity)}{data["validation"]+11}')
    cols=dest.find(Q('cols'))
    if cols is None:
        cols=ET.Element(Q('cols'))
        dest.insert(list(dest).index(sd),cols)
    for child in list(cols):
        if int(child.attrib.get('min','0'))>=6:cols.remove(child)
    ET.SubElement(cols,Q('col'),{'min':'6','max':str(capacity),'width':str(data_width),'customWidth':'1'})
    view=dest.find(Q('sheetViews')+'/'+Q('sheetView'))
    view.set('topLeftCell','A1');view.set('showGridLines','0')
    for child in list(view):view.remove(child)
    ET.SubElement(view,Q('pane'),{'xSplit':'5','ySplit':'1','topLeftCell':'F2','activePane':'bottomRight','state':'frozen'})
    ET.SubElement(view,Q('selection'),{'pane':'bottomRight','activeCell':'F2','sqref':'F2'})
    parts[name]=ET.tostring(dest,encoding='utf-8',xml_declaration=True)
    parts[f'xl/worksheets/_rels/sheet{si}.xml.rels']=ET.tostring(rels,encoding='utf-8',xml_declaration=True)

# The template's calculation chain refers to its previous random assignments.
parts.pop('xl/calcChain.xml',None)
for name in ['[Content_Types].xml','xl/_rels/workbook.xml.rels']:
    tree=ET.fromstring(parts[name])
    for child in list(tree):
        if 'calcChain'in str(child.attrib):tree.remove(child)
    parts[name]=ET.tostring(tree,encoding='utf-8',xml_declaration=True)
book=ET.fromstring(parts['xl/workbook.xml'])
calc=book.find(Q('calcPr'))
if calc is None:calc=ET.SubElement(book,Q('calcPr'))
calc.set('fullCalcOnLoad','1');calc.set('forceFullCalc','1')
parts['xl/workbook.xml']=ET.tostring(book,encoding='utf-8',xml_declaration=True)
temp=out.with_suffix('.xlsx.tmp')
with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED)as z:
    for name,content in parts.items():z.writestr(name,content)
temp.replace(out)

result=openpyxl.load_workbook(out,data_only=True)
formulas=openpyxl.load_workbook(out,data_only=False)
source=openpyxl.load_workbook(root/'Agentic_AI_Clinical/Full_taxonomy.xlsx',data_only=True)['Full taxonomy']
source_columns={source.cell(1,c).value:c for c in range(6,source.max_column+1)}
assert result.sheetnames==['Sheet1','Sheet2']
seen=[];codes={'Yes':0,'No':0,'Unsure':0};matched=0
for spec in data['sheets']:
    sheet=result[spec['name']]
    for i in range(spec['end']-spec['start']):
        c=i+6;orig=source_columns[data['rows'][0]['values'][spec['start']+i]]
        pid=sheet.cell(1,c).value;seen.append(pid)
        for sr,rr in data['source_rows'].items():
            expected=source.cell(int(sr),orig).value
            if int(sr)==3:expected=int(expected)
            assert sheet.cell(rr,c).value==expected,(sheet.title,pid,sr,rr)
            matched+=1
        for a,b in data['binary_ranges']:
            for r in range(a,b+1):
                value=sheet.cell(r,c).value
                assert value in codes,(sheet.title,pid,r,value)
                codes[value]+=1
                expected=data['rows'][r-1]['values'][spec['start']+i]
                assert value==expected
        assert sheet.cell(data['validation'],c).value is True,(sheet.title,pid,'validation',sheet.cell(data['validation'],c).value)
        for r in [1,6]:
            pdf=sheet.cell(r,c).hyperlink.target
            assert(target:=out.parent/pdf).is_file(),target
        assert sheet.cell(2,c).value=='Pending'
    assert sheet.freeze_panes=='F2'
    assert not[c.coordinate for row in sheet for c in row if c.data_type=='e']
    assert len(sheet.data_validations.dataValidation)==1
    assert len(sheet.merged_cells.ranges)==len(data['merges'])
assert len(seen)==len(set(seen))==len(data['rows'][0]['values'])
with zipfile.ZipFile(out)as z:
    assert z.read('xl/styles.xml')==parts['xl/styles.xml']
    assert z.read('xl/theme/theme1.xml')==parts['xl/theme/theme1.xml']
report={'sheets':result.sheetnames,'reports_per_sheet':[s['end']-s['start']for s in data['sheets']],'source_cells_matched':matched,'binary_questions':sum(r['kind']=='binary'for r in data['rows']),'binary_cells':codes,'pdf_links':2*len(seen),'all_column_checks':True,'template_styles_preserved':True}
(work/'carbon_validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report))
