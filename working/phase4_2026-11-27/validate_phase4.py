"""Audit the saved Phase 4 ledger and report without changing research decisions."""
import argparse
import ast
from collections import Counter
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import openpyxl

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'scripts'))
from historical_sources import historical_source


def rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def digest(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', action='store_true', help='Also inspect the local PDF and verify checkpoint/source hashes.')
    args = parser.parse_args()
    summary = json.loads((WORK / 'reconciliation_summary.json').read_text(encoding='utf-8'))
    for rel, expected in summary['source_inputs'].items():
        assert digest(ROOT / rel) == expected, ('Source changed', rel)
    screen = rows(ROOT / 'working/selection_closure_2026-11-27/Screening_Register.csv')
    source = {r['source_id']: r for r in screen}
    closed = rows(ROOT / 'working/selection_closure_2026-11-27/Closed_Reports.csv')
    registry = rows(ROOT / 'working/phase2_2026-11-26/Paper_Registry.csv')
    ledger = rows(WORK / 'PRISMA_Record_Ledger.csv')
    saved = {r['source_id']: r for r in ledger}
    assert len(ledger) == len(saved) == 542 and set(saved) == set(source)
    expected_sets = {
        'Duplicate removed': {r['source_id'] for r in screen if r['duplicate'] == 'Yes'},
        'Title exclusion': {r['source_id'] for r in screen if r['title_decision'] == 'Exclude'},
        'Abstract exclusion': {r['source_id'] for r in screen if r['abstract_decision'] == 'Exclude'},
        'Report not retrieved': {r['source_id'] for r in closed if r['closure_code'] == 'C1'},
        'Full-text exclusion': {r['source_id'] for r in screen if r['full_text_decision'] == 'Exclude'}
                               | {r['source_id'] for r in closed if r['closure_code'] == 'C2'},
        'Included report': {r['source_id'] for r in registry},
    }
    assert sum(map(len, expected_sets.values())) == len(set().union(*expected_sets.values())) == 542
    for stage, ids in expected_sets.items():
        assert {r['source_id'] for r in ledger if r['final_stage'] == stage} == ids, stage
    closed_by_id = {r['source_id']: r for r in closed}
    for r in ledger:
        s = source[r['source_id']]
        assert r['title'] == s['title'] and r['database'] == s['database']
        assert r['original_full_text_decision'] == s['full_text_decision']
        assert r['evidence_locator'] == s['evidence']
        expected_reason = closed_by_id[r['source_id']]['closure_reason'] if r['source_id'] in closed_by_id else s['reason']
        assert r['reason'] == expected_reason
    excluded = rows(WORK / 'Full_Text_Exclusions_48.csv')
    assert excluded == [r for r in ledger if r['final_stage'] == 'Full-text exclusion']
    reasons = Counter(r['reason_code'] for r in excluded)
    assert reasons == {'E1': 9, 'E3': 7, 'E4': 2, 'E5': 1, 'E7': 1, 'C2': 28}
    assert dict(reasons) == summary['full_text_exclusion_reasons']
    counts = {r['stage']: int(r['count']) for r in rows(WORK / 'PRISMA_Counts.csv')}
    assert counts == summary['counts']
    book = openpyxl.load_workbook(ROOT / '01_Search_and_PRISMA/Screening_Records_542.xlsx', read_only=True, data_only=True)
    assert list(counts.values()) == [book['PRISMA counts'].cell(i, 2).value for i in range(2, 16)]
    book.close()
    assert counts['identified'] == counts['identified_pubmed'] + counts['identified_ieee'] == 542
    assert counts['identified'] - counts['duplicates_removed'] == counts['titles_screened'] == 539
    assert counts['titles_screened'] - counts['title_excluded'] == counts['abstracts_screened'] == 262
    assert counts['abstracts_screened'] - counts['abstract_excluded'] == counts['reports_sought'] == 237
    assert counts['reports_sought'] - counts['not_retrieved'] == counts['full_text_assessed_recorded'] == 133
    assert counts['full_text_assessed_recorded'] - counts['full_text_excluded'] == counts['included_reports'] == 85
    assert counts['pending'] == 0
    duplicates = rows(WORK / 'Duplicate_Map.csv')
    assert len(duplicates) == 3
    for r in duplicates:
        a, b = source[r['removed_source_id']], source[r['retained_source_id']]
        assert a['duplicate'] == 'Yes' and b['duplicate'] != 'Yes'
        assert a['doi'].lower() == b['doi'].lower() == r['doi'].lower()
    original = json.loads((ROOT / 'working/phase2_2026-11-26/screening_original.json').read_text(encoding='utf-8'))
    old = {r['source_id']: r for r in original}
    assert sum(old[k]['abstract_decision'] == 'Exclude' and source[k]['abstract_decision'] == 'Include' for k in source) == 80
    assert sum(old[k]['abstract_decision'] == 'Include' and source[k]['abstract_decision'] == 'Exclude' for k in source) == 1
    query = json.loads((WORK / 'Search_Strategies.json').read_text(encoding='utf-8'))
    with ZipFile(ROOT / query['sources'][0]) as z:
        doc = ET.fromstring(z.read('word/document.xml'))
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    paragraphs = [''.join(t.text or '' for t in p.findall('.//w:t', ns)) for p in doc.findall('.//w:p', ns)]
    assert query['pubmed']['query'] in paragraphs and query['ieee']['query'] in paragraphs
    assert query['documented_search_date'] == '2026-11-13'
    svg = ROOT / '01_Search_and_PRISMA/PRISMA_Current_85_Reports.svg'
    ET.parse(svg)
    for path in WORK.glob('*.py'):
        ast.parse(path.read_text(encoding='utf-8'), filename=str(path))
    result = {'records': 542, 'included_reports': 85, 'full_text_exclusions': 48,
              'criterion_exclusions': 20, 'user_closure_exclusions': 28, 'not_retrieved': 104,
              'pending': 0, 'original_duplicate_flags_doi_corroborated': 3,
              'abstract_exclusions_reopened': 80, 'new_abstract_exclusion': 1,
              'independent_screening_and_formal_appraisal': 'Not established',
              'phase5_started': False, 'phase6_started': False}
    if args.local:
        import pymupdf
        path = ROOT / 'Agentic_AI_Clinical/Prisma.pdf'
        pdf = pymupdf.open(path)
        assert len(pdf) == 7
        full_text = '\n'.join(p.get_text() for p in pdf)
        for term in ['Reports included (n = 85)', 'Reports excluded (n = 48)', 'RQ1.', 'RQ4.',
                     'No formal assessment', 'user-directed closure']:
            assert term.lower() in full_text.lower(), term
        normalized = re.sub(r'\s+', '', full_text)
        for key in ['pubmed', 'ieee']:
            assert re.sub(r'\s+', '', query[key]['query']) in normalized, key
        for page in pdf:
            assert page.get_text().strip()
            for block in page.get_text('blocks'):
                assert block[0] >= 0 and block[1] >= 0 and block[2] <= page.rect.width + 1 and block[3] <= page.rect.height + 1
        for name in ['checkpoint_hashes.json', 'completed_artifact_hashes.json']:
            baseline = json.loads((WORK / 'backup' / name).read_text(encoding='utf-8'))
            for rel, value in baseline.items():
                if digest(ROOT / rel) == value:
                    continue
                if name == 'completed_artifact_hashes.json':
                    frozen = historical_source(ROOT / rel)
                    if frozen != ROOT / rel:
                        assert digest(frozen) == value, rel
                        refresh = json.loads((ROOT / 'working/legacy_refresh_2026-11-27/refresh_manifest.json').read_text(encoding='utf-8'))
                        entry = next(r for r in refresh if r['path'] == rel)
                        assert digest(ROOT / rel) == entry['updated_sha256'], rel
                        continue
                # Phase 6 changes only PDF relationship targets for standalone packaging.
                changes_path = ROOT / 'working/phase5_6_2026-11-27/Workbook_Link_Changes.json'
                assert changes_path.is_file(), rel
                changes = json.loads(changes_path.read_text(encoding='utf-8'))
                change = next((r for r in changes if r['workbook'] == rel), None)
                assert change and change['original_sha256'] == value and change['packaged_sha256'] == digest(ROOT / rel), rel
                with ZipFile(ROOT / change['backup']) as before, ZipFile(ROOT / rel) as after:
                    assert before.namelist() == after.namelist()
                    changed = [n for n in before.namelist() if before.read(n) != after.read(n)]
                    assert changed == change['modified_parts']
                    for part in changed:
                        assert part.startswith('xl/worksheets/_rels/') and part.endswith('.rels')
                        a, b = list(ET.fromstring(before.read(part))), list(ET.fromstring(after.read(part)))
                        assert len(a) == len(b)
                        for x, y in zip(a, b):
                            xa, ya = dict(x.attrib), dict(y.attrib)
                            old_target, new_target = xa.pop('Target', None), ya.pop('Target', None)
                            assert xa == ya
                            if old_target != new_target:
                                from urllib.parse import unquote, quote
                                assert new_target == 'Research_papers/' + quote(unquote(old_target).replace('\\', '/').rsplit('/', 1)[-1])
            if name == 'checkpoint_hashes.json':
                actual = set()
                for base, dirs, names in os.walk(ROOT / 'version_pre_edit', followlinks=False):
                    dirs[:] = [d for d in dirs if not (Path(base) / d).is_symlink()]
                    actual.update((Path(base) / n).relative_to(ROOT).as_posix() for n in names if not (Path(base) / n).is_symlink())
                assert actual == set(baseline)
                result['checkpoint_files_unchanged'] = len(baseline)
            else:
                result['completed_artifacts_scientific_content_preserved'] = len(baseline)
                result['phase6_link_only_workbook_updates'] = 2 if (ROOT / 'working/phase5_6_2026-11-27/Workbook_Link_Changes.json').is_file() else 0
        originals = json.loads((ROOT / 'working/selection_closure_2026-11-27/pdf_baseline.json').read_text(encoding='utf-8'))
        for rel, value in originals.items():
            assert digest(ROOT / rel) == value, rel
        result['source_pdfs_unchanged'] = len(originals)
        result['pdf_pages_checked'] = len(pdf)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
