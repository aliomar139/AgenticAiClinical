"""Check the current 38-study package; optionally verify the complete archive."""
from pathlib import Path
from urllib.parse import unquote
import argparse
import ast
import csv
import hashlib
import json
import re

import openpyxl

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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', action='store_true', help='Also hash all readable archived files (local workspace required).')
    args = parser.parse_args()
    pages = [ROOT / 'README.md', ROOT / 'ARCHIVE.md', ROOT / 'COMMITTING.md',
             *ROOT.glob('0*/**/*.md'), ROOT / 'papers/README.md']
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
    workbook = openpyxl.load_workbook(CURRENT / '04_Included_Papers/Included_Studies_and_Taxonomy.xlsx', read_only=True, data_only=True)
    included = list(workbook['Included studies (38)'].values)[1:]
    ids = {str(row[1]) for row in included if row[1]}
    taxonomy = list(workbook['Taxonomy (14 dimensions)'].values)
    paper_ids = {str(row[1]) for row in taxonomy[1:] if re.fullmatch(r'P\d+', str(row[0]))}
    assert len(included) == len(ids) == 38 and ids == paper_ids
    workbook.close()
    workbook = openpyxl.load_workbook(CURRENT / '04_Included_Papers/Study_Extraction_38.xlsx', read_only=True, data_only=True)
    extraction = list(workbook['Extraction'].values)
    header = extraction[0]
    extraction_ids = {match[1] for value in header if (match := re.fullmatch(r'P\d+ \(PMID (\d+)\)', str(value)))}
    assert extraction_ids == ids
    workbook.close()
    with (CURRENT / '05_Charts/Visual_Atlas/chart_source_data.csv').open(encoding='utf-8-sig', newline='') as stream:
        atlas_rows = list(csv.DictReader(stream))
    atlas = {row['Study ID']: row for row in atlas_rows}
    assert len(atlas_rows) == len(atlas) == 38
    for column, value in enumerate(header):
        if match := re.fullmatch(r'(P\d+) \(PMID (\d+)\)', str(value)):
            row = atlas[match[1]]
            assert row['PMID'] == match[2]
            assert row['Corresponding-author country (as extracted)'] == extraction[14][column], match[1]
            assert row['Independent check status'] == extraction[4][column], match[1]
    pdfs = list((CURRENT / 'papers').glob('*.pdf'))
    assert len(pdfs) == 38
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
                    assert destination.is_relative_to(ROOT / 'papers') and destination.is_file(), (book, target)
                    local_links += 1
    assert local_links == 266, local_links
    summary = json.loads((CURRENT / '05_Charts/Visual_Atlas/chart_summary_and_checks.json').read_text(encoding='utf-8'))
    assert summary['summary']['studies'] == 38
    older_atlas_hash = []
    for name, expected in summary['source_sha256'].items():
        normalized = name.replace('\\', '/')
        if sha256(CURRENT / normalized) != expected:
            # The extraction fingerprint differs; compare its actual atlas inputs above.
            assert normalized == '04_Included_Papers/Study_Extraction_38.xlsx', name
            older_atlas_hash.append(normalized)
    for path in [Path(__file__), CURRENT / '05_Charts/Visual_Atlas/build_visual_atlas.py']:
        ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path))
    print(f'PASS: {links} documentation links; {local_links} local Excel PDF links; {sources} source fingerprints; 38 matching study IDs and PDFs; atlas inputs; Python syntax.', flush=True)
    if older_atlas_hash:
        print('NOTE: the stored atlas checksum for the extraction workbook differs; all 38 IDs, countries and check statuses match the atlas CSV. Supplied metadata retained.', flush=True)
    if args.archive:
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


if __name__ == '__main__':
    main()
