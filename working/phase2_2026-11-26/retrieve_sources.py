"""Retrieve official metadata and open-access articles; never overwrite sources."""
from pathlib import Path
import io
import json
import re
import tarfile
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

WORK = Path(__file__).resolve().parent
ROOT = WORK.parents[1]


def get(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'ClinicalSLR/1.0 (academic literature verification)'})
    with urllib.request.urlopen(request, timeout=20) as response:
        data = response.read(60_000_000)
        return data, response.geturl(), response.headers.get_content_type()


def main():
    records = json.loads((WORK / 'screening_local_matches.json').read_text(encoding='utf-8'))
    out = WORK / 'retrieval'
    out.mkdir(exist_ok=True)
    metadata_file = out / 'pubmed.xml'
    if not metadata_file.exists():
        ids = ','.join(str(r['source_id']) for r in records if r['database'] == 'PubMed')
        url = 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=' + ids
        try:
            data, final, mime = get(url)
            ET.fromstring(data)
            metadata_file.write_bytes(data)
            print('PubMed metadata saved', len(data), flush=True)
        except Exception as exc:
            print('PubMed metadata unavailable:', str(exc), flush=True)
    pubmed = {}
    if metadata_file.exists():
        for article in ET.fromstring(metadata_file.read_bytes()).findall('.//PubmedArticle'):
            pmid = article.findtext('./MedlineCitation/PMID')
            pmc = next((v.text for v in article.findall('./PubmedData/ArticleIdList/ArticleId') if v.attrib.get('IdType') == 'pmc'), None)
            pubmed[pmid] = {'pmcid': pmc, 'title': ''.join(article.find('.//ArticleTitle').itertext()),
                            'publication_types': [x.text for x in article.findall('.//PublicationType')]}
        (out / 'pubmed_metadata.json').write_text(json.dumps(pubmed, ensure_ascii=False, indent=2), encoding='utf-8')
    targets = [r for r in records if not r['local_candidates'] and r['duplicate'] != 'Yes' and
               (str(r['reason']).startswith('E8') or str(r['full_text_source']).startswith('Not retrieved') or
                str(r['reason']).startswith('E7'))]
    targets.sort(key=lambda r: (0 if str(r['reason']).startswith('E8') else 1 if str(r['full_text_source']).startswith('Not retrieved') else 2, r['screening_row']))
    log_file = out / 'retrieval_log.json'
    log = json.loads(log_file.read_text(encoding='utf-8')) if log_file.exists() else []
    for old in log:
        actual = pubmed.get(str(old['source_id']), {}).get('pmcid')
        if old.get('pmcid') and actual != old['pmcid']:
            old['status'] = 'Discarded: article identifier did not match PubMed article-level metadata'
            old['pdf'] = old['xml'] = None
    done = {str(r['source_id']) for r in log if not r['status'].startswith('Discarded')}
    for record in targets:
        sid = str(record['source_id'])
        if sid in done:
            continue
        pmc_match = re.search(r'PMC\d+', str(record['full_text_source']))
        pmcid = pmc_match[0] if pmc_match else pubmed.get(sid, {}).get('pmcid')
        result = {'source_id': sid, 'title': record['title'], 'pmcid': pmcid, 'date': '2026-11-26',
                  'pdf': None, 'xml': None, 'status': 'No local PDF; open-access location not established', 'attempts': []}
        if pmcid:
            url = 'https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=' + pmcid
            try:
                data, _, _ = get(url)
                tree = ET.fromstring(data)
                link = next((n.attrib['href'] for n in tree.findall('.//link') if n.attrib.get('format') == 'tgz'), None)
                if link:
                    link = link.replace('ftp://', 'https://')
                    package, _, _ = get(link)
                    with tarfile.open(fileobj=io.BytesIO(package), mode='r:gz') as archive:
                        members = [n for n in archive.getmembers() if n.isfile() and n.name.lower().endswith('.pdf')
                                   and 'supp' not in Path(n.name).name.lower()]
                        if len(members) == 1:
                            member = members[0]
                            payload = archive.extractfile(member).read()
                            assert payload.startswith(b'%PDF-')
                            destination = out / 'pdfs' / pmcid / Path(member.name).name
                            destination.parent.mkdir(parents=True, exist_ok=True)
                            if destination.exists():
                                assert destination.read_bytes() == payload
                            else:
                                destination.write_bytes(payload)
                            result.update(pdf=destination.relative_to(ROOT).as_posix(), status='Open-access PDF retrieved')
                        else:
                            result['attempts'].append('OA package main-PDF selection ambiguous: ' + str(len(members)))
                else:
                    result['attempts'].append('No OA package link: ' + data.decode(errors='replace')[:250])
            except Exception as exc:
                result['attempts'].append('NCBI OA service: ' + str(exc))
            # JATS is a distinct full-text source and is never called a PDF.
            xml_url = 'https://www.ebi.ac.uk/europepmc/webservices/rest/' + pmcid + '/fullTextXML'
            try:
                data, _, _ = get(xml_url)
                tree = ET.fromstring(data)
                assert tree.tag == 'article'
                article_ids = tree.findall('./front/article-meta/article-id')
                pmids = [n.text for n in article_ids if n.attrib.get('pub-id-type') == 'pmid']
                if pmids:
                    assert sid in pmids, ('Article identity mismatch', sid, pmids)
                destination = out / (pmcid + '.xml')
                destination.write_bytes(data)
                result['xml'] = destination.relative_to(ROOT).as_posix()
                if not result['pdf']:
                    result['status'] = 'Full-text JATS retrieved; PDF still unavailable'
            except Exception as exc:
                result['attempts'].append('Europe PMC JATS: ' + str(exc))
            time.sleep(0.4)
        else:
            result['attempts'].append('No PMCID in supplied record or retrieved PubMed metadata')
        log.append(result)
        log_file.write_text(json.dumps(log, ensure_ascii=False, indent=2), encoding='utf-8')
        print(sid, result['status'], flush=True)


if __name__ == '__main__':
    main()
