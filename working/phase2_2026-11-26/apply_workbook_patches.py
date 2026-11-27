"""Merge artifact-authored cells and repaired links into original OOXML packages.

Preserve native styles, validation, panes and objects instead of round-tripping
unrelated workbook parts through an authoring engine.
"""
from pathlib import Path
from zipfile import ZipFile
import json
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape, quoteattr

import openpyxl

ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent
NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships'


def sheet_paths(archive):
    links={n.attrib['Id']:n.attrib['Target'].lstrip('/') for n in ET.fromstring(archive.read('xl/_rels/workbook.xml.rels'))}
    result={}
    for sheet in ET.fromstring(archive.read('xl/workbook.xml')).find('s:sheets',NS):
        target=links[sheet.attrib['{'+REL+'}id']]
        result[sheet.attrib['name']]=target if target.startswith('xl/') else 'xl/'+target
    return result


def column(address):
    return openpyxl.utils.column_index_from_string(re.match('[A-Z]+',address)[0])


def replace_cell(xml,address,value,formula=None,cache=None,style_fallback=None):
    old=re.search(r'<c\b(?=[^>]*\br="'+address+r'")[^>]*(?:/>|>.*?</c>)',xml,re.S)
    style=re.search(r'\bs="(\d+)"',old[0]).group(1) if old and re.search(r'\bs="(\d+)"',old[0]) else style_fallback
    attrs=' r="'+address+'"'+(' s="'+str(style)+'"' if style is not None else '')
    if formula is not None:
        content='<f>'+escape(formula.lstrip('='))+'</f>'
        if cache is not None:content+='<v>'+escape(str(cache))+'</v>'
        new='<c'+attrs+'>'+content+'</c>'
    elif value is None:new='<c'+attrs+'/>'
    elif isinstance(value,(int,float)) and not isinstance(value,bool):new='<c'+attrs+' t="n"><v>'+str(value)+'</v></c>'
    else:new='<c'+attrs+' t="inlineStr"><is><t xml:space="preserve">'+escape(str(value))+'</t></is></c>'
    if old:return xml[:old.start()]+new+xml[old.end():]
    number=re.search(r'\d+',address)[0]
    row=re.search(r'<row\b(?=[^>]*\br="'+number+r'")[^>]*(?:/>|>.*?</row>)',xml,re.S)
    if row:
        row_xml=row[0]
        if row_xml.endswith('/>'):row_xml=row_xml[:-2]+'>'+new+'</row>'
        else:
            cells=list(re.finditer(r'<c\b[^>]*\br="([A-Z]+\d+)"[^>]*(?:/>|>.*?</c>)',row_xml,re.S))
            following=next((m for m in cells if column(m[1])>column(address)),None)
            at=following.start() if following else row_xml.rfind('</row>')
            row_xml=row_xml[:at]+new+row_xml[at:]
        return xml[:row.start()]+row_xml+xml[row.end():]
    following=next((m for m in re.finditer(r'<row\b[^>]*\br="(\d+)"',xml) if int(m[1])>int(number)),None)
    at=following.start() if following else xml.index('</sheetData>')
    return xml[:at]+'<row r="'+number+'">'+new+'</row>'+xml[at:]


def main():
    payload=json.loads((WORK/'workbook_patches.json').read_text(encoding='utf-8'))
    logs=[]
    for file,sheets in payload['cell_patches'].items():
        source=WORK/'backup'/file
        authored=WORK/'artifact_edits'/Path(file).name
        wb=openpyxl.load_workbook(authored,data_only=False)
        values=openpyxl.load_workbook(authored,data_only=True)
        with ZipFile(source) as archive:
            parts={n:archive.read(n) for n in archive.namelist()}
            info={i.filename:i for i in archive.infolist()}
            paths=sheet_paths(archive)
        changed=set()
        for name,cells in sheets.items():
            key=paths[name];xml=parts[key].decode('utf-8')
            for address,wanted in cells.items():
                actual=wb[name][address].value
                if isinstance(wanted,dict):
                    assert actual==wanted['formula'],(file,name,address,actual)
                    cache=values[name][address].value
                    assert cache is not None,(file,name,address,'missing formula result')
                    xml=replace_cell(xml,address,None,formula=actual,cache=cache)
                else:
                    assert actual==wanted,(file,name,address,actual,wanted)
                    xml=replace_cell(xml,address,actual)
            if name=='PRISMA counts':
                for row in range(2,15):
                    formula=wb[name][f'B{row}'].value;cache=values[name][f'B{row}'].value
                    assert isinstance(formula,str) and formula.startswith('=') and isinstance(cache,(int,float))
                    xml=replace_cell(xml,f'B{row}',None,formula=formula,cache=cache)
                for col in 'ABC':
                    m=re.search(r'<c\b(?=[^>]*\br="'+col+r'14")[^>]*\bs="(\d+)"',xml)
                    style=m[1] if m else None;want=cells[col+'15']
                    if isinstance(want,dict):xml=replace_cell(xml,col+'15',None,formula=want['formula'],cache=values[name][col+'15'].value,style_fallback=style)
                    else:xml=replace_cell(xml,col+'15',want,style_fallback=style)
                xml=re.sub(r'(<dimension ref="[A-Z]+\d+:[A-Z]+)14("/>)',r'\g<1>15\2',xml)
            parts[key]=xml.encode('utf-8');changed.add(key)
        for key,data in list(parts.items()):
            if not (key.startswith('xl/worksheets/') or key=='xl/sharedStrings.xml') or not key.endswith(('.xml','.rels')):continue
            text=data.decode('utf-8');revised=text
            for old,new in payload['filename_replacements'].items():revised=revised.replace(old,new)
            if revised!=text:parts[key]=revised.encode('utf-8');changed.add(key)
        if file.startswith('01_'):
            key=paths['Screening'];relkey=str(Path(key).parent/'_rels'/(Path(key).name+'.rels')).replace('\\','/')
            xml=parts[key].decode('utf-8');relationships=ET.fromstring(parts[relkey])
            existing={h.attrib['ref'] for h in ET.fromstring(xml).findall('./s:hyperlinks/s:hyperlink',NS)}
            additions=[]
            for address,target in payload['screening_pdf_links'].items():
                if address in existing:continue
                rid='rIdPhase2_'+address
                additions.append('<hyperlink xmlns:r="'+REL+'" ref="'+address+'" r:id="'+rid+'"/>')
                ET.SubElement(relationships,'{http://schemas.openxmlformats.org/package/2006/relationships}Relationship',
                              {'Type':REL+'/hyperlink','Target':target,'TargetMode':'External','Id':rid})
            assert '</hyperlinks>' in xml
            parts[key]=xml.replace('</hyperlinks>',''.join(additions)+'</hyperlinks>').encode('utf-8')
            parts[relkey]=ET.tostring(relationships,encoding='utf-8')
            changed|={key,relkey}
        for key in changed:ET.fromstring(parts[key])
        destination=ROOT/file;temp=WORK/(destination.name+'.patched')
        with ZipFile(temp,'w') as archive:
            for key,data in parts.items():archive.writestr(info[key],data)
        with ZipFile(temp) as archive:assert archive.testzip() is None
        temp.replace(destination)
        logs.append({'file':file,'changed_zip_parts':sorted(changed),'unchanged_zip_parts':len(parts)-len(changed)})
        wb.close();values.close()
        print('Applied narrow patch:',file)
    (WORK/'workbook_patch_log.json').write_text(json.dumps(logs,indent=2),encoding='utf-8')


if __name__=='__main__':main()
