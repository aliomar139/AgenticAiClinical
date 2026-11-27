"""Reconstruct Phase 4 reporting from existing decisions, without changing them."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
from zipfile import ZipFile
import xml.etree.ElementTree as ET

import openpyxl

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent
CLOSURE = ROOT / 'working/selection_closure_2026-11-27'
P2 = ROOT / 'working/phase2_2026-11-26'
P3 = ROOT / 'working/phase3_2026-11-26'
LABELS = {
    'E1': 'Outside clinical-care scope',
    'E2': 'Proposed system not LLM-based',
    'E3': 'Evaluated agent behavior not established',
    'E4': 'Not primary research',
    'E5': 'No evaluation of the system',
    'E7': 'Neither real clinical data nor participating clinicians established',
    'C2': 'User-directed closure: eligibility unresolved',
}


def rows(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def write_csv(name, records):
    assert records, name
    with (WORK / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)


def digest(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def reconstruct():
    screen = rows(CLOSURE / 'Screening_Register.csv')
    closed = {r['source_id']: r for r in rows(CLOSURE / 'Closed_Reports.csv')}
    selected = rows(P2 / 'Paper_Registry.csv')
    selected_ids = {r['source_id'] for r in selected}
    assert len(screen) == len({r['source_id'] for r in screen}) == 542
    ledger, exclusions, duplicates = [], [], []
    for r in screen:
        code = ''
        reason = r['reason']
        if r['duplicate'] == 'Yes':
            stage = 'Duplicate removed'
            matches = [q for q in screen if q['duplicate'] != 'Yes' and q['doi']
                       and q['doi'].lower() == r['doi'].lower()]
            assert len(matches) == 1, r['source_id']
            duplicates.append({'removed_source_id': r['source_id'], 'removed_database': r['database'],
                               'retained_source_id': matches[0]['source_id'],
                               'retained_database': matches[0]['database'], 'doi': r['doi'],
                               'basis': 'Existing duplicate flag; exact DOI corroboration in Phase 4'})
        elif r['title_decision'] == 'Exclude':
            stage = 'Title exclusion'
        elif r['abstract_decision'] == 'Exclude':
            stage = 'Abstract exclusion'
        elif r['source_id'] in closed:
            c = closed[r['source_id']]
            stage = 'Report not retrieved' if c['closure_code'] == 'C1' else 'Full-text exclusion'
            code, reason = c['closure_code'], c['closure_reason']
        elif r['full_text_decision'] == 'Exclude':
            stage = 'Full-text exclusion'
        elif r['source_id'] in selected_ids:
            assert r['full_text_decision'] == 'Include'
            stage = 'Included report'
        else:
            raise AssertionError(('Unresolved record', r['source_id']))
        if not code and 'exclusion' in stage:
            match = re.match(r'^(E\d+)\b', reason)
            assert match, (r['source_id'], reason)
            code = match[1]
        out = {'source_id': r['source_id'], 'database': r['database'], 'title': r['title'],
               'screening_row': r['screening_row'], 'final_stage': stage, 'reason_code': code,
               'reason': reason, 'original_full_text_decision': r['full_text_decision'],
               'closure_code': r['closure_code'], 'evidence_locator': r['evidence'],
               'full_text_source': r['full_text_source'], 'study_id': r['study_id'],
               'independent_check': r['independent_check']}
        ledger.append(out)
        if stage == 'Full-text exclusion':
            exclusions.append(out)
    stages = Counter(r['final_stage'] for r in ledger)
    assert stages == {'Duplicate removed': 3, 'Title exclusion': 277, 'Abstract exclusion': 25,
                      'Report not retrieved': 104, 'Full-text exclusion': 48, 'Included report': 85}
    reasons = Counter(r['reason_code'] for r in exclusions)
    assert reasons == {'E1': 9, 'E3': 7, 'E4': 2, 'E5': 1, 'E7': 1, 'C2': 28}
    assert {r['source_id'] for r in ledger if r['final_stage'] == 'Included report'} == selected_ids
    assert not any(r['reviewer2'].strip() for r in screen)
    counts = {
        'identified_pubmed': 339, 'identified_ieee': 203, 'identified': len(screen),
        'duplicates_removed': stages['Duplicate removed'], 'titles_screened': len(screen) - 3,
        'title_excluded': stages['Title exclusion'], 'abstracts_screened': 262,
        'abstract_excluded': stages['Abstract exclusion'], 'reports_sought': 237,
        'not_retrieved': stages['Report not retrieved'], 'full_text_assessed_recorded': 133,
        'full_text_excluded': len(exclusions), 'included_reports': len(selected), 'pending': 0,
    }
    assert Counter(r['database'] for r in screen) == {'PubMed': 339, 'IEEE': 203}
    assert sum(r['title_decision'] == 'Include' for r in screen) == counts['abstracts_screened']
    assert sum(r['abstract_decision'] == 'Include' for r in screen) == counts['reports_sought']
    assert 539 == 277 + 262 and 262 == 25 + 237 and 237 == 104 + 133 and 133 == 48 + 85
    assert counts['identified'] == counts['identified_pubmed'] + counts['identified_ieee']
    workbook = openpyxl.load_workbook(ROOT / '01_Search_and_PRISMA/Screening_Records_542.xlsx',
                                     read_only=True, data_only=True)
    assert [workbook['PRISMA counts'].cell(i, 2).value for i in range(2, 16)] == list(counts.values())
    workbook.close()
    return ledger, exclusions, duplicates, counts, reasons


def main():
    ledger, exclusions, duplicates, counts, reasons = reconstruct()
    original_rows = json.loads((P2 / 'screening_original.json').read_text(encoding='utf-8'))
    original_by_id = {r['source_id']: r for r in original_rows}
    current_rows = rows(CLOSURE / 'Screening_Register.csv')
    changes = []
    for r in current_rows:
        old = original_by_id[r['source_id']]
        assert (old['duplicate'] or '') == r['duplicate']
        assert (old['title_decision'] or '') == r['title_decision']
        if (old['abstract_decision'] or '') != r['abstract_decision']:
            changes.append({'source_id': r['source_id'], 'title': r['title'],
                            'old_abstract_decision': old['abstract_decision'] or '',
                            'current_abstract_decision': r['abstract_decision'],
                            'old_reason': old['reason'] or '', 'current_reason': r['reason']})
    assert Counter((r['old_abstract_decision'], r['current_abstract_decision']) for r in changes) == {
        ('Exclude', 'Include'): 80, ('Include', 'Exclude'): 1}
    write_csv('Abstract_Decision_Changes_81.csv', changes)
    write_csv('PRISMA_Record_Ledger.csv', ledger)
    write_csv('Full_Text_Exclusions_48.csv', exclusions)
    write_csv('Duplicate_Map.csv', duplicates)
    write_csv('PRISMA_Counts.csv', [{'stage': k, 'count': v} for k, v in counts.items()])
    original_rows = json.loads((P2 / 'screening_original.json').read_text(encoding='utf-8'))
    old_by_id = {r['source_id']: r for r in original_rows}
    current_rows = rows(CLOSURE / 'Screening_Register.csv')
    changes = [{'source_id': r['source_id'], 'title': r['title'],
                'original_abstract_decision': old_by_id[r['source_id']]['abstract_decision'],
                'current_abstract_decision': r['abstract_decision'], 'current_reason': r['reason']}
               for r in current_rows if old_by_id[r['source_id']]['abstract_decision']
               and old_by_id[r['source_id']]['abstract_decision'] != r['abstract_decision']]
    assert Counter((r['original_abstract_decision'], r['current_abstract_decision']) for r in changes) == {
        ('Exclude', 'Include'): 80, ('Include', 'Exclude'): 1}
    write_csv('Abstract_Decision_Changes_81.csv', changes)
    write_csv('Exclusion_Reasons.csv', [
        {'stage': stage, 'code': code, 'reason': LABELS[code], 'count': n}
        for stage in ['Title exclusion', 'Abstract exclusion', 'Full-text exclusion']
        for code, n in sorted(Counter(r['reason_code'] for r in ledger if r['final_stage'] == stage).items())
    ])

    guide = ROOT / '06_For_the_Doctor/Explanation_for_Dr_Hazimi.docx'
    with ZipFile(guide) as archive:
        doc = ET.fromstring(archive.read('word/document.xml'))
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    paragraphs = [''.join(t.text or '' for t in p.findall('.//w:t', ns))
                  for p in doc.findall('.//w:p', ns)]
    pubmed = next(p for p in paragraphs if p.startswith('("AI agent*"'))
    ieee = next(p for p in paragraphs if p.startswith('(("Abstract":agentic'))
    original = ROOT / 'AgenticAiClinical_Archive/2026-11-14_before_local_links/01_Search_and_PRISMA/Screening_Records_542.xlsx'
    book = openpyxl.load_workbook(original, read_only=True, data_only=True)
    text = [str(v) for r in book['How to use'].values for v in r if v is not None]
    assert pubmed in text and ieee in text
    book.close()
    query = {
        'documented_search_date': '2026-11-13', 'publication_window': '2023-2026',
        'execution_in_phase4': 'Not performed; recorded strategies transcribed without modification',
        'pubmed': {'records': 339, 'query': pubmed, 'fields': 'Title/abstract [tiab]',
                   'limits': '2023:2026[dp]; English; publication-type and title exclusions in the query'},
        'ieee': {'records': 203, 'query': ieee, 'fields': 'Abstract (Command Search)',
                 'limits': 'Recorded UI limits: 2023-2026; Journals + Conferences; independent run receipt unavailable'},
        'sources': [guide.relative_to(ROOT).as_posix(), original.relative_to(ROOT).as_posix()],
        'notes': 'IEEE uses Abstract fields in the saved query; a general title/abstract description is not its literal syntax. English and peer-review are eligibility rules; the saved IEEE string alone does not demonstrate those filters.'
    }
    (WORK / 'Search_Strategies.json').write_text(json.dumps(query, indent=2), encoding='utf-8', newline='\n')
    summary = {'reporting_date': '2026-11-27', 'search_date_documented': '2026-11-13',
               'abstract_decision_changes': {'reopened_exclusions': 80, 'new_exclusions': 1, 'net_reduction_in_exclusions': 79},
               'counts': counts, 'full_text_exclusion_reasons': dict(sorted(reasons.items())),
               'unique_studies': 'Unresolved: related reports/cohorts not fully linked',
               'independent_screening': 'Not documented: all 542 Reviewer 2 cells blank',
               'formal_risk_of_bias_appraisal': 'Not documented as completed',
               'evidence_locator_limits': {
                   'criterion_exclusions_abstract_only': sum(r['evidence_locator'] == 'PubMed abstract' for r in exclusions if r['reason_code'] != 'C2'),
                   'criterion_exclusions_without_locator': sum(not r['evidence_locator'] for r in exclusions if r['reason_code'] != 'C2'),
                   'closure_exclusions_abstract_only': sum(r['evidence_locator'] == 'PubMed abstract' for r in exclusions if r['reason_code'] == 'C2'),
               },
               'source_inputs': {p.relative_to(ROOT).as_posix(): digest(p) for p in [
                   CLOSURE / 'Screening_Register.csv', CLOSURE / 'Closed_Reports.csv',
                   CLOSURE / 'selection_summary.json', P2 / 'Paper_Registry.csv', P2 / 'screening_original.json',
                   P2 / 'ELIGIBILITY_AMENDMENT.txt', P3 / 'analysis.json',
                   P3 / 'Verified_Extraction.csv', P3 / 'Evidence_Ledger.csv',
                   ROOT / '01_Search_and_PRISMA/Screening_Records_542.xlsx',
                   ROOT / 'Clinical_AI_Abstract_and_Introduction_Updated.docx', guide]},
               'phase5_started': False, 'phase6_started': False}
    (WORK / 'reconciliation_summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8', newline='\n')
    print(json.dumps({'counts': counts, 'reasons': summary['full_text_exclusion_reasons'],
                      'locator_limits': summary['evidence_locator_limits']}, indent=2))


if __name__ == '__main__':
    main()
