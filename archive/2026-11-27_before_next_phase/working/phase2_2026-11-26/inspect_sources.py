"""Preserve the starting state and index local evidence for Phase 2."""
from pathlib import Path
from collections import defaultdict
import csv
import hashlib
import json
import re
import shutil

import openpyxl
import pymupdf

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    baseline = WORK / 'baseline.json'
    if not baseline.exists():
        sources = [*ROOT.glob('*.md'), *ROOT.glob('*.csv'),
                   *ROOT.glob('0*/*.xlsx'), *ROOT.glob('0*/*.docx'),
                   *ROOT.glob('*.docx'), ROOT / 'scripts/check_repository.py',
                   ROOT / '05_Charts/Visual_Atlas/chart_summary_and_checks.json',
                   ROOT / 'research-papers/Paper_Index.csv', ROOT / 'review-papers/Review_Index.csv']
        manifest = []
        for source in sources:
            relative = source.relative_to(ROOT)
            destination = WORK / 'backup' / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, destination)
            manifest.append({'path': relative.as_posix(), 'sha256': digest(source)})
        pdfs = [{'path': p.relative_to(ROOT).as_posix(), 'sha256': digest(p)}
                for folder in ['research-papers', 'review-papers']
                for p in sorted((ROOT / folder).glob('*.pdf'))]
        baseline.write_text(json.dumps({'files': manifest, 'pdfs': pdfs}, indent=2), encoding='utf-8')
    w = openpyxl.load_workbook(ROOT / '01_Search_and_PRISMA/Screening_Records_542.xlsx', read_only=True, data_only=True)
    rows = list(w['Screening'].values)
    records = [dict(zip(['database', 'source_id', 'title', 'authors', 'year', 'journal', 'doi',
                         'publication_type', 'abstract', 'duplicate', 'title_decision',
                         'abstract_decision', 'full_text_decision', 'reason', 'reviewer1',
                         'reviewer2', 'notes', 'full_text_source'], row), screening_row=i)
               for i, row in enumerate(rows[1:], 2)]
    w.close()
    (WORK / 'screening_original.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
    cache = WORK / 'pdf_index.json'
    if cache.exists():
        entries = json.loads(cache.read_text(encoding='utf-8'))
    else:
        paths = [*ROOT.glob('research-papers/*.pdf'), *ROOT.glob('review-papers/*.pdf'),
                 *(ROOT / 'AgenticAiClinical_Archive/2026-11-14_pre_38/papers').rglob('*.pdf')]
        entries = []
        seen = {}
        text_folder = WORK / 'pdf_text'
        text_folder.mkdir(exist_ok=True)
        for p in paths:
            sha = digest(p)
            if sha in seen:
                seen[sha]['copies'].append(p.relative_to(ROOT).as_posix())
                continue
            try:
                with pymupdf.open(p) as doc:
                    pages = [page.get_text() for page in doc]
                    entry = {'path': p.relative_to(ROOT).as_posix(), 'sha256': sha,
                             'copies': [], 'pages': len(doc), 'first_pages': '\n'.join(pages[:2]),
                             'metadata': doc.metadata}
                    (text_folder / (sha + '.json')).write_text(json.dumps(pages, ensure_ascii=False), encoding='utf-8')
            except Exception as exc:
                entry = {'path': p.relative_to(ROOT).as_posix(), 'sha256': sha, 'copies': [], 'error': str(exc)}
            entries.append(entry)
            seen[sha] = entry
        cache.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding='utf-8')
    matches = []
    normalize = lambda s: re.sub(r'[^a-z0-9]', '', str(s).lower())
    searchable = [(entry, entry.get('first_pages', ''), normalize(entry.get('first_pages', '')))
                  for entry in entries]
    for record in records:
        title = normalize(record['title'])
        doi = str(record['doi'] or '').lower()
        pmc = re.search(r'PMC\d+', str(record['full_text_source']))
        candidates = []
        for entry, first, first_normal in searchable:
            if (len(title) > 25 and title in first_normal) or (doi and doi in first[:6500].lower()) or (pmc and pmc[0] in first[:6500]):
                candidates.append({'path': entry['path'], 'sha256': entry['sha256']})
        matches.append({**record, 'local_candidates': candidates})
    (WORK / 'screening_local_matches.json').write_text(json.dumps(matches, ensure_ascii=False, indent=2), encoding='utf-8')
    groups = {'E8': [r for r in matches if str(r['reason']).startswith('E8')],
              'not_retrieved': [r for r in matches if str(r['full_text_source']).startswith('Not retrieved')],
              'E7_abstract': [r for r in matches if r['abstract_decision'] == 'Exclude' and str(r['reason']).startswith('E7')]}
    for name, group in groups.items():
        print(name, len(group), 'with_local_candidates', sum(bool(r['local_candidates']) for r in group))
        if name == 'E8':
            for r in group:
                print(r['screening_row'], r['source_id'], len(r['local_candidates']), r['title'])
    assert len(records) == 542
    assert len(json.loads(baseline.read_text(encoding='utf-8'))['pdfs']) == 65
    print('Local PDF works indexed:', len(entries))


if __name__ == '__main__':
    main()
