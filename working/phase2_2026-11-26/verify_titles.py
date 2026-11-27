"""Recover printed title typography without changing any PDF filename."""
from pathlib import Path
import csv
import json
import re
import unicodedata

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent


def normalized(text):
    return ''.join(c for c in unicodedata.normalize('NFKC', text).lower() if c.isalnum())


def printed_title(path, expected):
    with pymupdf.open(path) as doc:
        letters, positions, sizes, raw_sizes, raw = [], [], [], [], ''
        for page in list(doc)[:2]:
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines', []):
                    for span in line['spans']:
                        value = span['text']
                        for char in value:
                            for normal in normalized(char):
                                letters.append(normal)
                                positions.append(len(raw))
                                sizes.append(span['size'])
                            raw += char
                            raw_sizes.append(span['size'])
                    raw += '\n'
                    raw_sizes.append(0)
        haystack = ''.join(letters)
        needle = normalized(expected)
        matches = []
        offset = 0
        while (start := haystack.find(needle, offset)) >= 0:
            end = start + len(needle)
            # Larger headline text takes precedence over a citation in the margin.
            score = sum(sizes[start:end]) / len(needle)
            raw_end = positions[end-1]+1
            # An old index may have omitted a subtitle. Extend through the printed
            # headline at the same font size, stopping before the author/body text.
            while raw_end < len(raw) and (raw[raw_end].isspace() or raw_sizes[raw_end] >= score - 0.1):
                raw_end += 1
            value = raw[positions[start]:raw_end]
            value = unicodedata.normalize('NFKC', value).replace('\xad', '')
            value = re.sub(r'([\w])[-‐‑]\s*\n\s*([\w])', r'\1-\2', value)
            value = re.sub(r'\s+', ' ', value).strip()
            matches.append((score, value))
            offset = start + 1
        if not matches:
            return None
        return max(matches)[1]


def main():
    matches = json.loads((WORK / 'screening_local_matches.json').read_text(encoding='utf-8'))
    metadata = json.loads((WORK / 'pubmed_verified.json').read_text(encoding='utf-8'))
    records = []
    for folder, index in [('research-papers', 'Paper_Index.csv'), ('review-papers', 'Review_Index.csv')]:
        with (ROOT / folder / index).open(encoding='utf-8-sig', newline='') as stream:
            for row in csv.DictReader(stream):
                file = row['pdf']
                if row.get('study_id') == 'P31':
                    file = 'Early_diagnosis_of_axial_spondyloarthritis_in_primary_care.pdf'
                p = ROOT / folder / file
                actual = printed_title(p, row['title'])
                records.append({'id': row.get('study_id', row.get('review_id')), 'source_id': row.get('pmid', ''),
                                'pdf': p.relative_to(ROOT).as_posix(), 'previous_title': row['title'],
                                'published_title': actual or '', 'title_status': 'Printed title matched' if actual else 'Manual title check needed'})
    seen = {r['pdf'] for r in records}
    for row in matches:
        if not (str(row['reason']).startswith(('E8', 'E7')) or str(row['full_text_source']).startswith('Not retrieved')):
            continue
        if not row['local_candidates']:
            continue
        path = row['local_candidates'][0]['path']
        if path in seen:
            continue
        expected = metadata.get(str(row['source_id']), {}).get('title', row['title'])
        actual = printed_title(ROOT / path, expected)
        records.append({'id': 'screening:' + str(row['source_id']), 'source_id': str(row['source_id']),
                        'pdf': path, 'previous_title': expected, 'published_title': actual or '',
                        'title_status': 'Printed title matched' if actual else 'Manual title check needed'})
        seen.add(path)
    for record in records:
        if record['id'] == 'R06':
            record['published_title'] = 'AI Agents in Clinical Medicine: A Systematic Review'
            record['title_status'] = 'Printed title manually delimited before Short Title and Author Block'
        elif record['id'] == 'R23':
            record['published_title'] = 'Bias in Large Language Models Across Clinical Applications: A Systematic Review'
            record['title_status'] = 'Printed title manually delimited before author names'
        elif record['source_id'] == '40849361':
            record['published_title'] = 'CARE-AD: a multi-agent large language model framework for Alzheimer’s disease prediction using longitudinal clinical notes'
            record['title_status'] = 'Printed title checked; extraction omitted spaces between adjacent headline spans'
    (WORK / 'verified_titles.json').write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
    for row in records:
        print(row['id'], row['published_title'] or 'MANUAL: '+row['previous_title'], sep=' | ')
    assert len({r['pdf'] for r in records}) == len(records)


if __name__ == '__main__':
    main()
