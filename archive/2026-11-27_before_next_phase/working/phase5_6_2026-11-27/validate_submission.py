"""Validate the complete submission, scientific preservation and manuscript links."""
import argparse
from collections import Counter
import csv
import hashlib
import json
import os
from pathlib import Path
import re
from urllib.parse import unquote, quote
from zipfile import ZipFile
import xml.etree.ElementTree as ET

import openpyxl

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
FINAL = ROOT / 'Agentic_AI_Clinical'
NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}


def rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def digest(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def workbook_preservation():
    changes = json.loads((WORK / 'Workbook_Link_Changes.json').read_text(encoding='utf-8'))
    total = 0
    for r in changes:
        assert digest(ROOT / r['workbook']) == r['packaged_sha256']
        original = ROOT / r['backup']
        assert digest(original) == r['original_sha256']
        with ZipFile(original) as before, ZipFile(ROOT / r['workbook']) as after:
            assert before.namelist() == after.namelist()
            changed = [name for name in before.namelist() if before.read(name) != after.read(name)]
            assert changed == r['modified_parts']
            for name in changed:
                assert name.startswith('xl/worksheets/_rels/') and name.endswith('.rels')
                left, right = list(ET.fromstring(before.read(name))), list(ET.fromstring(after.read(name)))
                assert len(left) == len(right)
                for a, b in zip(left, right):
                    aa, bb = dict(a.attrib), dict(b.attrib)
                    old, new = aa.pop('Target', None), bb.pop('Target', None)
                    assert aa == bb
                    if old != new:
                        assert new == 'Research_papers/' + quote(unquote(old).replace('\\', '/').rsplit('/', 1)[-1])
            links = 0
            for name in after.namelist():
                if name.startswith('xl/worksheets/_rels/') and name.endswith('.rels'):
                    for rel in ET.fromstring(after.read(name)):
                        if rel.attrib.get('Type', '').endswith('/hyperlink'):
                            target = (FINAL / unquote(rel.attrib['Target'])).resolve()
                            assert target.is_relative_to(FINAL / 'Research_papers') and target.is_file()
                            links += 1
            assert links == r['hyperlinks']
            total += links
    assert total == 1360
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', action='store_true', help='Also verify ignored PDFs, backups, rendered pages and checkpoint.')
    args = parser.parse_args()
    selected = rows(ROOT / 'working/phase2_2026-11-26/Paper_Registry.csv')
    reviews = rows(ROOT / 'review-papers/Review_Index.csv')
    a = json.loads((ROOT / 'working/phase3_2026-11-26/analysis.json').read_text(encoding='utf-8'))
    assert len(selected) == 85 and len(reviews) == 27
    assert [r['paper_id'] for r in selected] == [r['paper_id'] for r in a['records']]
    assert (FINAL / 'Research_papers/Paper_Titles.txt').read_text(encoding='utf-8').splitlines() == [r['published_title'] for r in selected]
    for i, definition in enumerate(a['definitions']):
        assert Counter(r['categories'][i] for r in a['records']) == a['counts'][definition[0]]
        assert sum(a['counts'][definition[0]].values()) == 85
    for name, tab, sheets in [('Full_taxonomy.xlsx', 'Overview', 10), ('Taxonomy_By_Category.xlsx', 'Summary', 15)]:
        wb = openpyxl.load_workbook(FINAL / name, read_only=True, data_only=True)
        assert len(wb.sheetnames) == sheets and wb[tab]['B4'].value == 85 and wb[tab]['B5'].value == 0
        wb.close()
    formulas = openpyxl.load_workbook(FINAL / 'Taxonomy_By_Category.xlsx', read_only=True, data_only=False)
    assert formulas.worksheets[1]['C7'].data_type == 'f' and 'COUNTIF' in formulas.worksheets[1]['C7'].value
    formulas.close()
    manuscript = FINAL / 'paper/paper.docx'
    with ZipFile(manuscript) as z:
        assert z.testzip() is None
        tree = ET.fromstring(z.read('word/document.xml'))
        for name in z.namelist():
            if name.endswith(('.xml','.rels')):
                ET.fromstring(z.read(name))
        paragraphs = [''.join(t.text or '' for t in p.findall('.//w:t', NS)) for p in tree.findall('.//w:p', NS)]
        assert not tree.findall('.//w:documentProtection', NS)
        assert len(tree.findall('.//w:drawing', NS)) == 6
        assert len([n for n in z.namelist() if n.startswith('word/media/')]) == 6
        figures = sorted((WORK/'figures').glob('*.png'))
        if figures:
            assert len(figures) == 6
            assert {hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith('word/media/')} == {digest(p) for p in figures}
    ref_start = paragraphs.index('References')
    text = '\n'.join(paragraphs[:ref_start])
    ref_map = json.loads((WORK / 'Reference_Map.json').read_text(encoding='utf-8'))
    assert len(ref_map) == 114
    cited = [int(n.strip()) for group in re.findall(r'\[(\d+(?:,\s*\d+)*)\]', text) for n in group.split(',')]
    assert set(cited) == set(range(1,115))
    first = list(dict.fromkeys(cited))
    assert first == list(range(1,115)), 'References are not in first-citation order'
    refs = paragraphs[ref_start+1:]
    for row in ref_map:
        assert row['reference'] in refs and row['title'] in row['reference']
    ids = {r['source_key'] for r in ref_map}
    assert {r['paper_id'] for r in selected} | {r['review_id'] for r in reviews} | {'PRISMA','PRISMAS'} == ids
    figure_captions = [p for p in paragraphs if re.match(r'^Figure \d+\.',p)]
    assert [int(re.match(r'^Figure (\d+)',p)[1]) for p in figure_captions] == list(range(1,7))
    for n in range(1,7): assert len(re.findall(fr'Figure {n}\b',text)) >= 2, n
    for n in ['1','A1','B1']: assert len(re.findall(fr'Table {n}\b',text)) >= 2, n
    assert all(f'{i} ' in text for i in range(1,10))
    assert '85 selected reports' in text and '104' in text and '28 unresolved' in text
    assert 'formal risk-of-bias' in text and 'independent' in text and 'cohort' in text
    for filename in ['primary_pdf_checks.json','review_pdf_checks.json']:
        checks = json.loads((WORK / filename).read_text(encoding='utf-8'))
        assert all(r['title_text_match'] for r in checks)
    result = {'selected_reports':85,'collected_review_pdfs':27,'dimensions':14,'task_groups':11,
              'cited_references':114,'in_text_reference_numbers':'All present and in first-citation order',
              'figures':6,'tables':3,'editable_docx':'Valid OOXML; native text/tables; no protection',
              'risk_of_bias_and_independent_review':'Outstanding and explicitly disclosed'}
    if args.local:
        import pymupdf
        expected = {'Full_taxonomy.xlsx','Taxonomy_By_Category.xlsx','Prisma.pdf','paper/paper.docx','Research_papers/Paper_Titles.txt'}
        expected |= {'Research_papers/'+r['pdf_filename'] for r in selected}
        expected |= {'paper/SLRs/'+r['pdf'] for r in reviews}
        actual = {p.relative_to(FINAL).as_posix() for p in FINAL.rglob('*') if p.is_file() and not p.name.startswith('~$')}
        assert actual == expected and len(actual) == 117, (actual-expected,expected-actual)
        for row in rows(WORK / 'Submission_Manifest.csv'):
            path = FINAL / row['path']; assert digest(path) == row['sha256'] and path.stat().st_size == int(row['bytes'])
        for row in selected:
            copy = FINAL / 'Research_papers' / row['pdf_filename']
            assert copy.name == Path(row['pdf_path']).name and digest(copy) == digest(ROOT/row['pdf_path'])
            pdf = pymupdf.open(copy); assert len(pdf) > 0 and any(p.get_text().strip() for p in pdf)
        for row in reviews:
            copy = FINAL / 'paper/SLRs' / row['pdf']
            assert digest(copy) == row['sha256'] == digest(ROOT/'review-papers'/row['pdf'])
            assert len(pymupdf.open(copy)) > 0
        assert digest(FINAL/'Prisma.pdf') == digest(WORK/'backup/Agentic_AI_Clinical/Prisma.pdf')
        result['working_packaged_pdf_hyperlinks'] = workbook_preservation()
        baseline = json.loads((ROOT/'working/phase4_2026-11-27/backup/checkpoint_hashes.json').read_text(encoding='utf-8'))
        actual_checkpoint = set()
        for base,dirs,names in os.walk(ROOT/'version_pre_edit',followlinks=False):
            dirs[:] = [d for d in dirs if not (Path(base)/d).is_symlink()]
            actual_checkpoint.update((Path(base)/n).relative_to(ROOT).as_posix() for n in names if not (Path(base)/n).is_symlink())
        assert actual_checkpoint == set(baseline)
        for rel, value in baseline.items(): assert digest(ROOT/rel) == value, rel
        native = json.loads((WORK/'native_excel_validation.json').read_text(encoding='utf-8-sig'))
        assert len(native['workbooks']) == 2 and all(r['opened_in_native_excel'] for r in native['workbooks'])
        test = native['formula_test']; assert test['changed'] == test['before']-1 and test['restored'] == test['before']
        assert digest(manuscript) == digest(WORK/'previews/manuscript_submission.docx'), 'Native Word preview must use the final DOCX bytes'
        render = pymupdf.open(WORK/'previews/manuscript_submission.pdf')
        assert len(render) == 32
        for page in render:
            assert len(page.get_text().strip()) > 10, ('Empty page',page.number+1)
            for block in page.get_text('blocks'):
                assert block[0] >= 0 and block[1] >= 0 and block[2] <= page.rect.width+1 and block[3] <= page.rect.height+1, (page.number+1,block[:4])
        result.update({'required_files':117,'published_pdfs_copied_without_changes':112,
                       'checkpoint_files_unchanged':len(baseline),'native_excel':'Both workbooks opened and summary counts checked',
                       'native_recalculation':test,'native_word_pdf_pages':len(render)})
    print(json.dumps(result,indent=2))


if __name__ == '__main__': main()
