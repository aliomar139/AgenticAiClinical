"""Verify refreshed legacy views against the current extraction and preserved inputs."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import openpyxl

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
MAIN = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
NR = 'Not Reported'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_views(folder):
    data = json.loads((ROOT / 'working/phase3_2026-11-26/analysis.json').read_text(encoding='utf-8'))
    records = data['records']; ids = [r['paper_id'] for r in records]
    assert len(ids) == len(set(ids)) == 85
    books = {name: openpyxl.load_workbook(folder / name, data_only=True) for name in [
        'Included_Studies_and_Taxonomy.xlsx', 'Study_Feature_Extraction_38.xlsx',
        'Study_Taxonomy_Matrix_38.xlsx', 'Included_Paper_PDF_Links_38.xlsx']}
    included = books['Included_Studies_and_Taxonomy.xlsx']
    assert [r[0] for r in list(included['Included studies (85)'].values)[1:]] == ids
    for index, record in enumerate(records, 2):
        s = included['Included studies (85)']; t = included['Taxonomy (14 dimensions)']
        assert s.cell(index, 4).value == record['published_title']
        assert [t.cell(index, column).value for column in range(4, 18)] == record['categories']
        assert t.cell(index, 23).value.endswith('independent verification pending.')
    newer = included['New dimensions D10-D14']
    for i in range(5):
        counts = data['counts'][f'D{i+10}']; missing = counts.get(NR, 0)
        assert newer.cell(i+2, 6).value == 85-missing
        assert newer.cell(i+2, 7).value == missing
    extract = books['Study_Feature_Extraction_38.xlsx']['Extraction']
    assert [re.match(r'P\d+', str(extract.cell(1, c).value))[0] for c in range(6, 91)] == ids
    for c, r in enumerate(records, 6):
        assert extract.cell(7, c).value == r['published_title']
        assert extract.cell(5, c).value == 'Not checked'
        for rr, field in [(11, 'access'), (20, 'cohort_summary'), (21, 'input_modality'), (22, 'model_configuration'), (24, 'study_design'), (26, 'comparator'), (37, 'model_configuration')]:
            assert r[field] in str(extract.cell(rr, c).value), (r['paper_id'], rr)
        for rr, dimension in zip(range(28, 33), range(9, 14)):
            value = extract.cell(rr, c).value
            assert value.startswith(r['categories'][dimension]+'\n')
            assert r['category_notes'][dimension] in value
    matrix = books['Study_Taxonomy_Matrix_38.xlsx']['Category matrix (85)']
    assert [matrix.cell(1, c).value for c in range(4, 89)] == ids
    assert [r[0] for r in list(books['Study_Taxonomy_Matrix_38.xlsx']['Papers'].values)[1:86]] == ids
    assigned = Counter()
    for row in matrix.iter_rows(min_row=2, values_only=True):
        dim = row[0].split()[0]; category = row[2]; i = int(dim[1:])-1
        expected = [r['categories'][i] == category for r in records]
        assert [value == 'Yes' for value in row[3:88]] == expected
        assert row[88] == sum(expected) == data['counts'][dim][category]
        assert abs(row[89]-sum(expected)/85) < 1e-10
        assigned[dim] += row[88]
        for r, cell in zip(records, row[3:88]):
            if r['categories'][i] == NR and category != NR: assert cell == NR
    assert dict(assigned) == {f'D{i}': 85 for i in range(1, 15)}
    checklist = books['Included_Paper_PDF_Links_38.xlsx']['85 included reports']
    assert [checklist.cell(rr, 1).value for rr in range(5, 90)] == ids
    assert all(checklist.cell(rr, 10).value == 'Yes' for rr in range(5, 90))
    for name, wb in books.items():
        for sheet in wb:
            for row in sheet:
                for cell in row:
                    assert cell.data_type != 'e', (name, sheet.title, cell.coordinate, cell.value)
                    assert 'HYPERLINK is not implemented' not in str(cell.value)
        wb.close()
        with ZipFile(folder / name) as z:
            assert z.testzip() is None
            for part in z.namelist():
                if part.endswith(('.xml', '.rels')): ET.fromstring(z.read(part))
    return {'workbooks': 4, 'reports_per_workbook': 85, 'dimensions': 14,
            'synchronized_classifications': 1190, 'matrix_dimension_denominators': 'All 85',
            'independent_verification': 'Pending; never marked checked'}


def check_links(folder):
    total = 0
    for p in folder.glob('*.xlsx'):
        with ZipFile(p) as z:
            for name in z.namelist():
                if not name.startswith('xl/worksheets/_rels/') or not name.endswith('.rels'): continue
                for relationship in ET.fromstring(z.read(name)):
                    if not relationship.attrib.get('Type', '').endswith('/hyperlink'): continue
                    target = relationship.attrib['Target']
                    if re.match('https?://', target): continue
                    path = (ROOT/'04_Included_Papers'/unquote(target)).resolve()
                    assert path.is_relative_to(ROOT/'Agentic_AI_Clinical/Research_papers') and path.is_file(), target
                    total += 1
    assert total == 340, total
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', action='store_true')
    args = parser.parse_args()
    result = check_views(ROOT / '04_Included_Papers')
    manifest = json.loads((WORK/'refresh_manifest.json').read_text(encoding='utf-8'))
    assert len(manifest) == 4
    for row in manifest: assert digest(ROOT/row['path']) == row['updated_sha256']
    if args.local:
        result['local_pdf_hyperlinks'] = check_links(ROOT/'04_Included_Papers')
        for row in manifest: assert digest(ROOT/row['backup']) == row['original_sha256']
        for rel, value in json.loads((WORK/'protected_files.json').read_text(encoding='utf-8')).items():
            assert digest(ROOT/rel) == value, rel
        baseline = json.loads((ROOT/'working/phase4_2026-11-27/backup/checkpoint_hashes.json').read_text(encoding='utf-8'))
        actual = {p.relative_to(ROOT).as_posix() for p in (ROOT/'version_pre_edit').rglob('*') if p.is_file()}
        assert actual == set(baseline)
        for rel, value in baseline.items(): assert digest(ROOT/rel) == value, rel
        result.update({'checkpoint_files_unchanged': len(baseline), 'protected_submission_and_source_files_unchanged': True,
                       'original_workbooks_backed_up': 4})
    print(json.dumps(result, indent=2))


if __name__ == '__main__': main()
