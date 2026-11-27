"""Check current research records; optionally audit local sources and archives."""
from pathlib import Path
from urllib.parse import unquote
import argparse
import ast
import csv
import hashlib
import json
import re
import subprocess
import sys

import openpyxl
from historical_sources import historical_source

ROOT = Path(__file__).resolve().parents[1]
CURRENT = ROOT


def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def verify_inventory(path, base, path_column):
    with path.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        target = (base / row[path_column]).resolve()
        assert target.is_relative_to(base), row[path_column]
        assert target.is_file(), row[path_column]
        assert target.stat().st_size == int(row['bytes']), row[path_column]
        assert sha256(target) == row['sha256'], row[path_column]
    return len(rows)


def check_local(args):
    pages = [ROOT / 'README.md', ROOT / 'ARCHIVE.md', ROOT / 'COMMITTING.md',
             *ROOT.glob('0*/**/*.md'), ROOT / 'research-papers/README.md']
    links = 0
    for page in pages:
        text = re.sub(r'```.*?```', '', page.read_text(encoding='utf-8-sig'), flags=re.S)
        for href in re.findall(r'\]\((<[^>]+>|[^\n)]*)\)', text):
            href = href.strip().strip('<>')
            if not href or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:|^#', href):
                continue
            assert (page.parent / unquote(href.split('#', 1)[0])).exists(), (page, href)
            links += 1
    sources = verify_inventory(CURRENT / 'Source_Inventory_2026-11-14.csv', CURRENT, 'path')
    workbook = openpyxl.load_workbook(historical_source(CURRENT / '04_Included_Papers/Included_Studies_and_Taxonomy.xlsx'), read_only=True, data_only=True)
    included = list(workbook['Included studies (38)'].values)[1:]
    ids = {str(row[1]) for row in included if row[1]}
    taxonomy = list(workbook['Taxonomy (14 dimensions)'].values)
    paper_ids = {str(row[1]) for row in taxonomy[1:] if re.fullmatch(r'P\d+', str(row[0]))}
    assert len(included) == len(ids) == 38 and ids == paper_ids
    workbook.close()
    workbook = openpyxl.load_workbook(historical_source(CURRENT / '04_Included_Papers/Study_Feature_Extraction_38.xlsx'), read_only=True, data_only=True)
    extraction = list(workbook['Extraction'].values)
    header = extraction[0]
    extraction_ids = {match[1] for value in header if (match := re.fullmatch(r'P\d+ \(PMID (\d+)\)', str(value)))}
    assert extraction_ids == ids
    workbook.close()
    with (CURRENT / '05_Charts/Visual_Atlas/chart_source_data.csv').open(encoding='utf-8-sig', newline='') as stream:
        atlas_rows = list(csv.DictReader(stream))
    atlas = {row['Study ID']: row for row in atlas_rows}
    assert len(atlas_rows) == len(atlas) == 38
    with (CURRENT / '05_Charts/Visual_Atlas/Corresponding_Author_Countries.csv').open(encoding='utf-8', newline='') as stream:
        country_rows = list(csv.DictReader(stream))
    countries = {row['study_id']: row for row in country_rows}
    assert len(country_rows) == len(countries) == 38
    for column, value in enumerate(header):
        if match := re.fullmatch(r'(P\d+) \(PMID (\d+)\)', str(value)):
            row = atlas[match[1]]
            assert row['PMID'] == match[2]
            assert countries[match[1]]['pmid'] == match[2]
            assert row['Corresponding-author country (as extracted)'] == countries[match[1]]['country'], match[1]
            assert row['Independent check status'] == extraction[4][column], match[1]
    pdfs = list((CURRENT / 'research-papers').glob('*.pdf'))
    phase2 = ROOT / 'working/phase2_2026-11-26'
    with (phase2 / 'Paper_Registry.csv').open(encoding='utf-8-sig', newline='') as stream:
        selected = list(csv.DictReader(stream))
    with (ROOT / 'research-papers/Paper_Index.csv').open(encoding='utf-8-sig', newline='') as stream:
        index = list(csv.DictReader(stream))
    assert len(pdfs) == len(index) and {p.name for p in pdfs} == {r['pdf'] for r in index}
    assert len(selected) == len({r['paper_id'] for r in selected}) == len({r['source_id'] for r in selected})
    assert {r['paper_id'] for r in selected} == {r['study_id'] for r in index if r['decision'] == 'Include'}
    assert (ROOT / 'research-papers/Paper_Titles.txt').read_text(encoding='utf-8').splitlines() == [r['published_title'] for r in selected]
    for row in selected:
        assert row['decision'] == 'Include' and (ROOT / row['pdf_path']).is_file(), row['paper_id']
    for path in pdfs:
        with path.open('rb') as stream:
            assert stream.read(5) == b'%PDF-', path
    from zipfile import ZipFile
    import xml.etree.ElementTree as ET
    local_links = 0
    for book in ROOT.glob('0*/*.xlsx'):
        with ZipFile(book) as archive:
            for name in archive.namelist():
                if not re.fullmatch(r'xl/worksheets/_rels/sheet\d+\.xml\.rels', name):
                    continue
                for rel in ET.fromstring(archive.read(name)):
                    if not rel.attrib.get('Type', '').endswith('/hyperlink'):
                        continue
                    target = rel.attrib['Target']
                    if re.match(r'^https?://', target):
                        continue
                    destination = (book.parent / unquote(target)).resolve()
                    assert any(destination.is_relative_to(ROOT / folder) for folder in ['research-papers', 'review-papers', 'Agentic_AI_Clinical/Research_papers']) and destination.is_file(), (book, target)
                    local_links += 1
    with (phase2 / 'validation_results.json').open(encoding='utf-8') as stream:
        validated = json.load(stream)
    expected_links = validated['local_hyperlinks']
    refresh = ROOT / 'working/legacy_refresh_2026-11-27/refresh_manifest.json'
    if refresh.exists():
        old_links = 0
        for item in json.loads(refresh.read_text(encoding='utf-8')):
            with ZipFile(historical_source(ROOT / item['path'])) as archive:
                for name in archive.namelist():
                    if name.startswith('xl/worksheets/_rels/') and name.endswith('.rels'):
                        old_links += sum(r.attrib.get('Type','').endswith('/hyperlink') and not re.match(r'^https?://', r.attrib['Target']) for r in ET.fromstring(archive.read(name)))
        expected_links += 340 - old_links
    assert local_links == expected_links, (local_links, expected_links)
    with (ROOT / 'review-papers/Review_Index.csv').open(encoding='utf-8-sig', newline='') as stream:
        reviews = list(csv.DictReader(stream))
    assert len(reviews) == 27 and {r['review_id'] for r in reviews} == {f'R{i:02}' for i in range(1, 28)}
    for review in reviews:
        path = ROOT / 'review-papers' / review['pdf']
        assert sha256(path) == review['sha256'], review['review_id']
    summary = json.loads((CURRENT / '05_Charts/Visual_Atlas/chart_summary_and_checks.json').read_text(encoding='utf-8'))
    assert summary['summary']['studies'] == 38
    for name, expected in summary['source_sha256'].items():
        normalized = name.replace('\\', '/')
        assert sha256(historical_source(CURRENT / normalized)) == expected, name
    for path in [Path(__file__), CURRENT / '05_Charts/Visual_Atlas/build_visual_atlas.py']:
        ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path))
    print(f'PASS: {links} documentation links; {local_links} local Excel PDF links; {sources} source fingerprints; {len(selected)} selected reports; preserved 38-report extraction/atlas IDs; Python syntax.', flush=True)
    if args.archive:
        external = ROOT / 'AgenticAiClinical_Archive'
        if not external.is_dir():
            external = ROOT.parent / (ROOT.name + '_Archive')
        with (external / 'Reorganization_2026-11-14.csv').open(encoding='utf-8', newline='') as stream:
            records = list(csv.DictReader(stream))
        for row in records:
            name = row['archived_path']
            if name.startswith('archive/'):
                path = external / name.removeprefix('archive/')
            else:
                path = external / '2026-11-14_before_local_links' / name.removeprefix('SLR_Dr_Hazimi_FINAL_38/')
            assert path.is_file() and sha256(path) == row['sha256'], name
        print(f'PASS: {len(records)} original archived file records retain their SHA-256 hashes.')
        print('Two inaccessible legacy LibreOffice temporary directories remain outside checksum verification; see the reorganization JSON.')


def check_portable():
    """Check versioned records without requiring ignored PDFs or caches."""
    candidates = subprocess.check_output(
        ['git', 'ls-files', '-c', '-o', '--exclude-standard', '-z'], cwd=ROOT
    ).decode('utf-8').split('\0')
    files = sorted({name for name in candidates if name and (ROOT / name).is_file()})
    assets = {}
    with (ROOT / 'LOCAL_ASSETS.csv').open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream):
            path = (ROOT / row['path']).resolve()
            assert path.is_relative_to(ROOT) and row['path'] not in assets, row['path']
            assert int(row['bytes']) > 0 and re.fullmatch(r'[0-9a-f]{64}', row['sha256']), row
            assets[row['path']] = row
    links = 0
    for name in files:
        path = ROOT / name
        if Path(name).parts[0] != 'Agentic_AI_Clinical':
            assert path.suffix.lower() not in {'.pdf', '.png', '.zip'}, f'Local artifact still tracked: {name}'
            assert not any(part in {'version_pre_edit', 'backup', 'node_modules', 'previews', 'artifact_edits'}
                           for part in Path(name).parts), name
            assert path.stat().st_size < 10 * 1024 * 1024, f'Unexpected large file: {name}'
        if path.suffix == '.py':
            ast.parse(path.read_text(encoding='utf-8-sig'), filename=name)
        if path.suffix != '.md':
            continue
        text = re.sub(r'```.*?```', '', path.read_text(encoding='utf-8-sig'), flags=re.S)
        for href in re.findall(r'\]\((<[^>]+>|[^\n)]*)\)', text):
            href = href.strip().strip('<>')
            if not href or re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:|^#', href):
                continue
            target = (path.parent / unquote(href.split('#', 1)[0])).resolve()
            assert target.is_relative_to(ROOT), (name, href)
            relative = target.relative_to(ROOT).as_posix()
            assert relative in files or relative in assets or any(f.startswith(relative + '/') for f in files), (name, href)
            links += 1

    def rows(name):
        with (ROOT / name).open(encoding='utf-8-sig', newline='') as stream:
            return list(csv.DictReader(stream))

    selected = rows('working/phase2_2026-11-26/Paper_Registry.csv')
    index = rows('research-papers/Paper_Index.csv')
    summary = json.loads((ROOT / 'working/selection_closure_2026-11-27/selection_summary.json').read_text(encoding='utf-8'))
    assert len(selected) == len({r['paper_id'] for r in selected}) == summary['included_reports'] == 85
    assert {r['paper_id'] for r in selected} == {r['study_id'] for r in index if r['decision'] == 'Include'}
    assert len(index) == 92 and sum(r['decision'] == 'Exclude' for r in index) == 7
    assert (ROOT / 'research-papers/Paper_Titles.txt').read_text(encoding='utf-8').splitlines() == [r['published_title'] for r in selected]
    assert all(r['decision'] == 'Include' and r['pdf_path'] in assets for r in selected)
    assert all('research-papers/' + r['pdf'] in assets for r in index)
    reviews = rows('review-papers/Review_Index.csv')
    assert len(reviews) == 27
    for row in reviews:
        assert assets['review-papers/' + row['pdf']]['sha256'] == row['sha256'], row['review_id']
    for filename, sheet in [('Full_taxonomy.xlsx', 'Overview'), ('Taxonomy_By_Category.xlsx', 'Summary')]:
        book = openpyxl.load_workbook(ROOT / 'Agentic_AI_Clinical' / filename, read_only=True, data_only=True)
        assert book[sheet]['B4'].value == 85 and book[sheet]['B5'].value == 0, filename
        book.close()
    closed = rows('working/selection_closure_2026-11-27/Closed_Reports.csv')
    assert len(closed) == len({r['source_id'] for r in closed}) == 132
    assert sum(r['closure_code'] == 'C1' for r in closed) == 104
    assert sum(r['closure_code'] == 'C2' for r in closed) == 28
    assert summary['open_candidate_decisions'] == 0
    assert rows('working/phase2_2026-11-26/Pending_Reports.csv') == []
    assert rows('working/selection_closure_2026-11-27/Pending_Reports.csv') == []
    refresh_validator = ROOT / 'working/legacy_refresh_2026-11-27/validate_refresh.py'
    if refresh_validator.exists():
        subprocess.run([sys.executable, str(refresh_validator)], cwd=ROOT, check=True)
    print(f'PASS: {len(files)} repository files; {links} documentation links; {len(assets)} local asset records; 85 selected reports; 132 closed candidates; workbook summary counts; Python syntax.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', action='store_true', help='Also verify restored local assets, source fingerprints and workbook PDF links.')
    parser.add_argument('--archive', action='store_true', help='Also verify local historical archives (implies --local).')
    args = parser.parse_args()
    check_portable()
    if args.local or args.archive:
        count = verify_inventory(ROOT / 'LOCAL_ASSETS.csv', ROOT, 'path')
        print(f'PASS: {count} local asset hashes.')
        check_local(args)


if __name__ == '__main__':
    main()
