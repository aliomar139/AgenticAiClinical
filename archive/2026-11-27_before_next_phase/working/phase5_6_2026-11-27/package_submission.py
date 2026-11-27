"""Assemble the requested submission without renaming or altering published PDFs."""
from pathlib import Path
import csv
import hashlib
import json
import shutil
from urllib.parse import quote, unquote
from zipfile import ZipFile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
FINAL = ROOT / 'Agentic_AI_Clinical'


def digest(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def copy_unchanged(source, destination):
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        assert digest(source) == digest(destination), f'Existing differing file: {destination}'
    else:
        shutil.copy2(source, destination)
    assert source.name == destination.name and digest(source) == digest(destination)


def patch_links(name, filenames):
    original = WORK / 'backup/Agentic_AI_Clinical' / name
    output = FINAL / name
    assert original.is_file() and output.is_file()
    modified, count = [], 0
    temporary = WORK / (name + '.tmp')
    with ZipFile(original) as src, ZipFile(temporary, 'w') as dst:
        for info in src.infolist():
            payload = src.read(info.filename)
            if info.filename.startswith('xl/worksheets/_rels/') and info.filename.endswith('.rels'):
                tree = ET.fromstring(payload)
                mapping = {}
                for rel in tree:
                    if not rel.attrib.get('Type', '').endswith('/hyperlink'):
                        continue
                    target = rel.attrib['Target']
                    assert not target.startswith(('http:', 'https:')), (name, target)
                    filename = unquote(target).replace('\\', '/').rsplit('/', 1)[-1]
                    assert filename in filenames, target
                    new_target = 'Research_papers/' + quote(filename)
                    mapping[target] = new_target
                    count += 1
                before = payload
                for old, new in mapping.items():
                    old_attribute = ('Target="' + old + '"').encode('utf-8')
                    assert old_attribute in payload, (info.filename, old)
                    payload = payload.replace(old_attribute, ('Target="' + new + '"').encode('utf-8'))
                if payload != before:
                    modified.append(info.filename)
            dst.writestr(info, payload)
    assert count > 0 and modified
    with ZipFile(original) as before, ZipFile(temporary) as after:
        assert before.namelist() == after.namelist()
        for member in before.namelist():
            if member not in modified:
                assert before.read(member) == after.read(member), member
            else:
                a, b = list(ET.fromstring(before.read(member))), list(ET.fromstring(after.read(member)))
                assert len(a) == len(b)
                for x, y in zip(a, b):
                    xa, ya = dict(x.attrib), dict(y.attrib)
                    old, new = xa.pop('Target', None), ya.pop('Target', None)
                    assert xa == ya
                    if old != new:
                        assert new == 'Research_papers/' + quote(unquote(old).replace('\\','/').rsplit('/',1)[-1])
    shutil.copy2(temporary, output)
    return {'workbook': output.relative_to(ROOT).as_posix(), 'backup': original.relative_to(ROOT).as_posix(),
            'original_sha256': digest(original), 'packaged_sha256': digest(output),
            'hyperlinks': count, 'modified_parts': modified,
            'all_other_ooxml_parts_byte_identical': True}


def main():
    selected = rows(ROOT / 'working/phase2_2026-11-26/Paper_Registry.csv')
    reviews = rows(ROOT / 'review-papers/Review_Index.csv')
    assert len(selected) == 85 and len(reviews) == 27
    for r in selected:
        copy_unchanged(ROOT / r['pdf_path'], FINAL / 'Research_papers' / r['pdf_filename'])
    title_source = ROOT / 'research-papers/Paper_Titles.txt'
    copy_unchanged(title_source, FINAL / 'Research_papers/Paper_Titles.txt')
    for r in reviews:
        copy_unchanged(ROOT / 'review-papers' / r['pdf'], FINAL / 'paper/SLRs' / r['pdf'])
    filenames = {r['pdf_filename'] for r in selected}
    links = [patch_links(name, filenames) for name in ['Full_taxonomy.xlsx', 'Taxonomy_By_Category.xlsx']]
    assert sum(r['hyperlinks'] for r in links) == 1360
    (WORK / 'Workbook_Link_Changes.json').write_text(json.dumps(links, indent=2), encoding='utf-8', newline='\n')
    guide = FINAL / 'README.md'
    destination = ROOT / 'docs/Submission_Guide.md'
    if guide.exists():
        assert not destination.exists()
        destination.parent.mkdir(exist_ok=True)
        shutil.move(guide, destination)
    expected = {'Full_taxonomy.xlsx', 'Taxonomy_By_Category.xlsx', 'Prisma.pdf', 'paper/paper.docx',
                'Research_papers/Paper_Titles.txt'}
    expected |= {'Research_papers/' + r['pdf_filename'] for r in selected}
    expected |= {'paper/SLRs/' + r['pdf'] for r in reviews}
    current = {p.relative_to(FINAL).as_posix() for p in FINAL.rglob('*') if p.is_file()}
    assert current == expected, (current - expected, expected - current)
    manifest = [{'path': p, 'bytes': (FINAL/p).stat().st_size, 'sha256': digest(FINAL/p)} for p in sorted(current)]
    with (WORK / 'Submission_Manifest.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=['path','bytes','sha256'], lineterminator='\n')
        writer.writeheader(); writer.writerows(manifest)
    print(f'Packaged {len(current)} required files: 85 primary PDFs, 27 review PDFs, two workbooks, PRISMA, manuscript and exact titles.')
    print('Repaired 1360 PDF link targets; all non-hyperlink workbook parts are byte-identical to backups.')


if __name__ == '__main__': main()
