"""Fetch bibliographic metadata only from the DOI registration agency."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import urllib.parse
import urllib.request

WORK = Path(__file__).resolve().parent


def fetch(record):
    doi = record['doi_candidates'][0] if record['doi_candidates'] else None
    result = {'review_id': record['review_id'], 'doi': doi, 'status': 'DOI not printed in inspected header'}
    if doi:
        url = 'https://api.crossref.org/works/' + urllib.parse.quote(doi, safe='')
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'ClinicalSLR/1.0 bibliographic-verification'})
            with urllib.request.urlopen(req, timeout=20) as response:
                result['metadata'] = json.load(response)['message']
            result['status'] = 'Crossref DOI metadata retrieved; compare title with PDF'
        except Exception as exc:
            result['status'] = 'Crossref unavailable: ' + str(exc)
    return result


if __name__ == '__main__':
    records = json.loads((WORK / 'review_metadata_requests.json').read_text(encoding='utf-8'))
    with ThreadPoolExecutor(max_workers=3) as executor:
        result = list(executor.map(fetch, records))
    (WORK / 'review_bibliography.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print('Review DOI metadata responses', len(result), 'retrieved', sum('metadata' in r for r in result))
