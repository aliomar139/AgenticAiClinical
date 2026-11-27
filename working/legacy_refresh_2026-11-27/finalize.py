"""Add native PDF hyperlinks, validate the four exports, then publish in place."""
import hashlib
import json
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
OUT = ROOT / 'outputs/legacy_refresh_2026-11-27'
MAIN = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
DOCREL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKGREL = 'http://schemas.openxmlformats.org/package/2006/relationships'
ET.register_namespace('', MAIN)
ET.register_namespace('r', DOCREL)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def native_links(filename, specs):
    temporary = OUT / (filename + '.tmp')
    with ZipFile(OUT / filename) as source, ZipFile(temporary, 'w') as dest:
        book = ET.fromstring(source.read('xl/workbook.xml'))
        targets = {r.attrib['Id']: r.attrib['Target'] for r in ET.fromstring(source.read('xl/_rels/workbook.xml.rels'))}
        parts = {}
        for sheet in book.find(f'{{{MAIN}}}sheets'):
            target = targets[sheet.attrib[f'{{{DOCREL}}}id']]
            parts[sheet.attrib['name']] = target.lstrip('/') if target.startswith('/') else 'xl/' + target
        changes = {}
        for tab in {s['sheet'] for s in specs}:
            part = parts[tab]
            relpart = str(Path(part).parent / '_rels' / (Path(part).name + '.rels')).replace('\\', '/')
            sheet = ET.fromstring(source.read(part))
            rels = ET.fromstring(source.read(relpart)) if relpart in source.namelist() else ET.Element(f'{{{PKGREL}}}Relationships')
            for previous in list(sheet.findall(f'{{{MAIN}}}hyperlinks')): sheet.remove(previous)
            for previous in list(rels):
                if previous.attrib.get('Type', '').endswith('/hyperlink'): rels.remove(previous)
            links = ET.Element(f'{{{MAIN}}}hyperlinks')
            used = {r.attrib['Id'] for r in rels}
            for spec in [r for r in specs if r['sheet'] == tab]:
                index = 1
                while f'rId{index}' in used: index += 1
                rid = f'rId{index}'; used.add(rid)
                ET.SubElement(rels, f'{{{PKGREL}}}Relationship', Id=rid,
                              Type=DOCREL+'/hyperlink', Target=spec['target'], TargetMode='External')
                ET.SubElement(links, f'{{{MAIN}}}hyperlink', ref=spec['cell'], attrib={f'{{{DOCREL}}}id': rid})
            insert = len(sheet)
            for i, child in enumerate(sheet):
                if child.tag.split('}')[-1] in {'printOptions', 'pageMargins', 'pageSetup', 'headerFooter', 'drawing', 'tableParts', 'extLst'}:
                    insert = i; break
            sheet.insert(insert, links)
            changes[part] = ET.tostring(sheet, encoding='utf-8', xml_declaration=True)
            changes[relpart] = ET.tostring(rels, encoding='utf-8', xml_declaration=True)
        for info in source.infolist(): dest.writestr(info, changes.pop(info.filename, source.read(info.filename)))
        for name, value in changes.items(): dest.writestr(name, value)
    temporary.replace(OUT / filename)


if __name__ == '__main__':
    links = json.loads((WORK / 'Hyperlinks.json').read_text(encoding='utf-8'))
    manifest = json.loads((WORK / 'refresh_manifest.json').read_text(encoding='utf-8'))
    for row in manifest:
        name = Path(row['path']).name
        native_links(name, [r for r in links if r['workbook'] == name])
    from validate_refresh import check_views, check_links
    check_views(OUT)
    check_links(OUT)
    for row in manifest:
        source = OUT / Path(row['path']).name
        row['updated_sha256'] = digest(source)
        shutil.copy2(source, ROOT / row['path'])
    (WORK / 'refresh_manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8', newline='\n')
    print('Published four validated 85-report workbooks with native PDF hyperlinks.')
