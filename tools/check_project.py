"""Check the active project files and baseline consistency, not scientific truth."""
import collections
import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import openpyxl

root = Path(__file__).resolve().parents[1]
active = root / 'Agentic_AI_Clinical'
research = root / 'docs/research'


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        result = list(reader)
        assert all(None not in row and None not in row.values() for row in result), path
        return result


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def repo_path(relative):
    return root / relative.replace('\\', '/')


scope = json.loads((research / 'Project_Scope.json').read_text(encoding='utf-8'))
assert scope['report_count'] == 40
assert scope['core_dimensions'] == [f'D{i}' for i in range(1, 10)]
assert scope['legacy_candidates'] == []
assert scope['new_dimensions_adopted'] == [f'D{i}' for i in range(10, 14)]

full_path = active / 'Full_taxonomy.xlsx'
form_path = active / 'Full_taxonomy_Form.xlsx'
full = openpyxl.load_workbook(full_path, data_only=False)
form_book = openpyxl.load_workbook(form_path, data_only=False)
assert len(full.sheetnames) == 10 and len(form_book.sheetnames) == 1
text, form = full['Full taxonomy'], form_book.active
ids = [text.cell(1, c).value for c in range(6, 46)]
assert len(set(ids)) == 40 and all(re.fullmatch(r'P\d+', str(v)) for v in ids)
assert [form.cell(1, c).value for c in range(6, 46)] == ids
registry = rows(research / 'Selected_Reports_40.csv')
assert len(registry) == 40 and [row['Paper ID'] for row in registry] == ids
pdfs = {p.name for p in (active / 'Research_papers').glob('*.pdf')}
assert len(pdfs) == 40 and {row['PDF filename'] for row in registry} == pdfs
unselected_dir = active / 'Research_papers/retained'
unselected = {p.name for p in unselected_dir.glob('*.pdf')}
historical_dir = root / 'archive/2026-11-27_before_next_phase/Agentic_AI_Clinical'
assert len(unselected) == 45 and not pdfs & unselected
historical_pdfs = {p.name for p in (historical_dir / 'Research_papers').glob('*.pdf')}
assert historical_pdfs <= pdfs | unselected
reviews = {p.name for p in (active / 'paper/SLRs').glob('*.pdf')}
assert len(reviews) == 27
assert {row['PDF filename'] for row in rows(research / 'Review_Comparison_Worklist.csv')} == reviews

sources = rows(research / 'Source_Files.csv')
assert len(sources) == 112
assert {repo_path(r['file']).resolve() for r in sources} == {
    p.resolve() for folder in [active / 'Research_papers', active / 'paper/SLRs', unselected_dir]
    for p in folder.glob('*.pdf')}
for record in sources:
    assert sha(repo_path(record['file'])) == record['sha256'], record['file']

for filename, field in [('Workflow_Comparison_Audit_85.csv', 'Source PDF'),
                        ('Clinical_Agent_Shared_Error_Evidence.csv', 'source_pdf')]:
    evidence_paths = {repo_path(row[field]).resolve() for row in rows(research / filename)}
    assert evidence_paths == {
        p.resolve() for folder in (active / 'Research_papers', unselected_dir)
        for p in folder.glob('*.pdf')
    }, filename

category_path = active / 'Taxonomy_By_Category.xlsx'
archived_category_path = root / 'archive/Taxonomy_By_Category_85.xlsx'
link_counts = {}
for path in [full_path, form_path, category_path, archived_category_path]:
    count = 0
    with ZipFile(path) as package:
        assert package.testzip() is None
        for name in package.namelist():
            if not name.endswith('.rels'):
                continue
            for rel in ET.fromstring(package.read(name)):
                if rel.attrib.get('Type', '').endswith('/hyperlink'):
                    target = unquote(rel.attrib['Target'])
                    if path == archived_category_path:
                        assert target in {f'../Agentic_AI_Clinical/Research_papers/retained/{Path(target).name}',
                                          f'../Agentic_AI_Clinical/Research_papers/{Path(target).name}'}
                        assert Path(target).name in pdfs | unselected
                    else:
                        assert target == f'Research_papers/{Path(target).name}' and Path(target).name in pdfs, (path.name, target)
                    assert (path.parent / target).is_file(), target
                    count += 1
    link_counts[path.name] = count
assert list(link_counts.values()) == [80, 40, 520, 1190], link_counts
links = sum(link_counts.values())

old = b'Target="../Agentic_AI_Clinical/Research_papers/'
new = b'Target="Research_papers/'
update = {r['file']: r for r in json.loads((research / 'Dimension_Update.json').read_text(encoding='utf-8'))['files']}
for record in json.loads((research / 'Workbook_Link_Repair.json').read_text(encoding='utf-8')):
    # The link repair is checked on the archived copy taken before D10-D14 were replaced by D10-D13.
    current = repo_path(update[record['file']]['before_file'])
    original = root / 'archive/2026-11-27_before_next_phase/submission' / record['original_file']
    assert sha(current) == record['relocated_sha256'] == update[record['file']]['before_sha256']
    assert sha(active / record['file']) == update[record['file']]['after_sha256'], record['file']
    assert sha(original) == record['original_sha256']
    with ZipFile(original) as before, ZipFile(current) as after:
        assert before.namelist() == after.namelist()
        for name in before.namelist():
            expected = before.read(name)
            if name in record['changed_package_entries']:
                expected = expected.replace(old, new)
            assert after.read(name) == expected, name

category_checks = 0
binary_rows = []
for r in range(13, 121):
    values = [form.cell(r, c).value for c in range(6, 46)]
    if all(value in ('Yes', 'No') for value in values):
        binary_rows.append(r)
    instruction = str(form.cell(r, 5).value or '')
    match = re.search(r'primary D(\d+) category', instruction)
    if match:
        dimension = int(match.group(1))
        label = form.cell(r, 3).value
        for c in range(6, 46):
            expected = 'Yes' if text.cell(9 + 2 * dimension, c).value == label else 'No'
            assert form.cell(r, c).value == expected, (r, c)
            category_checks += 1
assert len(binary_rows) == 91 and category_checks == 2760
for c in range(6, 46):
    letter = openpyxl.utils.get_column_letter(c)
    assert form.cell(128, c).value == f'=COUNTIF({letter}13:{letter}120,"Yes")+COUNTIF({letter}13:{letter}120,"No")=91'

report = json.loads((research / 'taxonomy_audit.json').read_text(encoding='utf-8'))
cross = collections.defaultdict(collections.Counter)
for c in range(6, 46):
    cross[text.cell(11, c).value][text.cell(15, c).value] += 1
assert sum(max(counts.values()) for counts in cross.values()) == report['D3']['D1_to_D3_dominant_mapping_correct'] == 39
coverage = rows(research / 'Dimension_Coverage.csv')
assert len(coverage) == 13
category_book = openpyxl.load_workbook(category_path, data_only=True)
assert category_book.sheetnames[0] == 'Summary' and len(category_book.sheetnames) == 14
for number, entry in enumerate(coverage, 1):
    category_row = 9 + 2 * number
    values = [text.cell(category_row, c).value for c in range(6, 46)]
    present = sum(bool(v) and not str(v).lower().startswith('not reported') for v in values)
    assert present == int(entry['classified_reports']), entry
    code = f'D{number}'
    sheet = category_book.worksheets[number]
    assert sheet.title.startswith(code + ' ')
    assert [category_book['Summary'].cell(number+5, c).value for c in [1, 2, 4, 5, 6]] == [
        code, entry['name'], present, 40-present, 40]
    counts = collections.Counter(values)
    for row in range(6, 6 + len(counts)):
        label, count, share = (sheet.cell(row, c).value for c in [2, 3, 4])
        assert counts[label] == count and abs(share-count/40) < 1e-10, (code, label)
    source_columns = dict(zip(ids, range(6, 46)))
    category_ids = []
    for row in range(8 + len(counts), sheet.max_row + 1):
        paper = sheet.cell(row, 1).value
        if paper is None:
            continue
        category_ids.append(paper)
        c = source_columns[paper]
        assert [sheet.cell(row, k).value for k in [2, 3, 4]] == [
            text.cell(2, c).value, text.cell(category_row, c).value, text.cell(category_row+1, c).value], (code, paper)
        assert sheet.cell(row, 5).hyperlink.target == 'Research_papers/' + text.cell(5, c).value, (code, paper)
    assert sorted(category_ids) == sorted(ids), code
assert len(rows(research / 'D3_Evidence_Check.csv')) == 40
assert len(rows(research / 'D3_Source_Pilot.csv')) == 6
assert len(rows(research / 'Candidate_Dimensions.csv')) == 25
assert len(rows(research / 'Review_Coverage_Scan.csv')) == 15
rows(root / 'docs/manuscript/Claim_Evidence.csv')

for record in json.loads((root / 'archive/2026-11-27_requested_layout/Restored_Files.json').read_text(encoding='utf-8'))['restored_existing_artifacts']:
    path = repo_path(record['file'])
    original = repo_path(record['source'])
    if original.suffix.lower() != '.pdf' or original.is_file():
        assert record['sha256'] == sha(original)
    if path.name in {'Prisma.pdf', 'paper.docx'}:
        path = root / 'archive/2026-11-27_before_manuscript_update' / path.name
    if path.name == 'Taxonomy_By_Category.xlsx':
        with ZipFile(original) as before, ZipFile(archived_category_path) as after:
            assert before.namelist() == after.namelist()
            for name in before.namelist():
                data = after.read(name)
                if name.endswith('.rels'):
                    data = data.replace(b'Target="../Agentic_AI_Clinical/Research_papers/retained/', b'Target="Research_papers/')
                    data = data.replace(b'Target="../Agentic_AI_Clinical/Research_papers/', b'Target="Research_papers/')
                assert before.read(name) == data, name
    elif path.suffix.lower() != '.pdf' or path.is_file():
        assert sha(path) == record['sha256']
title_file = active / 'Research_papers/paper_title.txt'
titles = [line.strip().removeprefix('•').strip()
          for line in title_file.read_text(encoding='utf-8-sig').splitlines() if line.strip()]
assert titles == [row['Published title'] for row in registry]
assert {p.name for p in active.iterdir() if p.is_dir()} == {'Research_papers', 'paper'}

docs = [root / 'README.md', root / 'archive/README.md', root / 'archive/unselected_reports/README.md',
        *root.glob('docs/**/*.md'), *active.rglob('*.md')]
markdown_links = 0
for path in docs:
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8-sig')):
        if target.startswith(('https://', 'http://', '#', 'mailto:')):
            continue
        local = unquote(target.split('#', 1)[0].strip('<>'))
        assert (path.parent / local).exists(), (path, target)
        markdown_links += 1

print(json.dumps({'result': 'PASS', 'selected_reports': 40, 'source_library_reports': 85, 'background_reviews': 27,
                  'retained_outside_comparison': len(unselected),
                  'active_workbook_pdf_hyperlinks': links - link_counts[archived_category_path.name],
                  'historical_workbook_pdf_hyperlinks': link_counts[archived_category_path.name],
                  'source_pdf_hashes_checked': len(sources), 'resolved_pdf_hyperlinks': links,
                  'taxonomy_binary_cells_checked': category_checks,
                  'binary_questions_per_report': len(binary_rows),
                  'local_document_links_checked': markdown_links,
                  'workbook_changes': 'Link repair verified on the archived pre-dimension copies; current workbooks match Dimension_Update.json',
                  'limits': 'Scientific source verification, independent coding agreement, and native Excel recalculation remain pending.'}, indent=2))
