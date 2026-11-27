"""Prepare manuscript tables from completed extraction and inspected review PDFs."""
import csv
import hashlib
import json
from pathlib import Path
import re
import unicodedata

import openpyxl
import pymupdf

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent


def read_csv(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def save_csv(name, rows):
    with (WORK / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def normal(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', text).casefold() if c.isalnum())


def main():
    analysis = json.loads((ROOT / 'working/phase3_2026-11-26/analysis.json').read_text(encoding='utf-8'))
    reviews = read_csv(ROOT / 'working/phase2_2026-11-26/Review_Registry.csv')
    index = {r['review_id']: r for r in read_csv(ROOT / 'review-papers/Review_Index.csv')}
    book = openpyxl.load_workbook(ROOT / '02_Existing_Reviews/Existing_Review_Comparison.xlsx', read_only=True, data_only=True)
    coverage = {r[0]: r for r in list(book['Systematic reviews'].values)[1:] if r[0] in index}
    book.close()
    # Counts are transcribed from the inspected PDFs, not inferred from reference-list length.
    sizes = {'R01': ('4', '3'), 'R02': ('100', '6-7'), 'R03': ('11', '1'), 'R04': ('4609', '1'),
             'R05': ('90', '1,13'), 'R06': ('20', '3'), 'R07': ('11', '1'), 'R08': ('60', '1'),
             'R09': ('12', '1'), 'R10': ('52', '2'), 'R11': ('35', '1'), 'R12': ('36', '1'),
             'R13': ('25', '3'), 'R14': ('761', '1'), 'R15': ('37', '1'),
             'R16': ('No unambiguous aggregate extracted', '1-3'),
             'R17': ('223', '6'), 'R18': ('No unambiguous aggregate extracted', '1-3'),
             'R19': ('17', '1,3'), 'R20': ('56', '1-2'), 'R21': ('34 (14 original research)', '1'),
             'R22': ('30', '1'), 'R23': ('38', '3,8'), 'R24': ('168', '1'), 'R25': ('256', '2'),
             'R26': ('No unambiguous aggregate extracted', '1-3'), 'R27': ('270', '1')}
    notes = {
        'R01': ('Implementation and clinical workflows', 'Four implementation studies; agent mechanisms are not the sole eligibility target.'),
        'R02': ('Agent architectures and safety', 'Broad healthcare and administrative coverage; the present corpus uses care-facing E1-E7 rules.'),
        'R03': ('Clinical documentation and stakeholder outcomes', 'Documentation focus; outcome definitions vary across technologies.'),
        'R04': ('Clinical LLM research and evaluation', 'LLM-assisted broad mapping; its 4609 studies are not an agent-only denominator.'),
        'R05': ('Clinical LLM and multimodal adaptation', 'Selection reports 90 studies; broader narrative count language is not treated as a second corpus.'),
        'R06': ('Agent systems versus baseline LLMs', 'Collected version is a preprint; positive aggregate claims cannot settle later matched or neutral comparisons.'),
        'R07': ('AI scribes and implementation outcomes', 'Clinician and organizational evaluation; an AI scribe label does not by itself prove agent control.'),
        'R08': ('Clinical decision support, RAG and agents', 'Bibliometric and systematic analysis combines several architecture families.'),
        'R09': ('Multi-agent retrieval and clinical decision support', 'Conceptual framework accompanies synthesis; reported source subtotals do not sum to its stated identification total.'),
        'R10': ('Agent governance, safety and accountability', 'Governance reporting is distinct from demonstrated clinical benefit.'),
        'R11': ('Fine tuning, retrieval and hybrid adaptation', 'Adaptation focus rather than an agent-only comparison.'),
        'R12': ('Responsible and explainable clinical decision support', 'Responsible-AI framework coverage does not establish isolated architecture effects.'),
        'R13': ('Agent capabilities and clinical validation', 'Custom appraisal and functional taxonomy differ from the present evidence-level dimensions.'),
        'R14': ('Clinical LLM evaluation methodologies', 'Broad evaluation and preprint corpus rather than only clinical agent systems.'),
        'R15': ('Cancer care and clinical LLM adaptation', 'Specialty-specific case mix limits transfer to other clinical domains.'),
        'R16': ('Healthcare agent architectures and benchmarks', 'Survey scope; no unambiguous included-study total was extracted.'),
        'R17': ('Healthcare agents, capabilities and modalities', 'Broad mapping includes heterogeneous applications and designs.'),
        'R18': ('Multi-agent clinical workflows and AI hospitals', 'Workflow and readiness framework; these are not outcome-validated deployment grades for this corpus.'),
        'R19': ('Otolaryngology diagnosis', 'Specialty diagnostic comparisons cannot establish general agent effectiveness.'),
        'R20': ('Cancer decision support', 'Meta-analysis of LLM applications; pooled results are not imported into the agent corpus.'),
        'R21': ('Clinical and surgical LLM applications', '34 mixed publication types include only 14 original research articles.'),
        'R22': ('LLM versus clinician diagnosis', 'Different cases, comparators and models constrain transfer of pooled accuracy to interactive agents.'),
        'R23': ('Bias across clinical LLM tasks', 'Collected version is a preprint; bias synthesis differs from paired human-AI error complementarity.'),
        'R24': ('Clinical question answering', 'Network comparisons across heterogeneous questions do not provide a matched agent ranking.'),
        'R25': ('Evaluation tasks, metrics and clinical challenges', 'Evaluation-focused synthesis mixes LLMs and agents; no claim of uncovered evaluation literature is justified.'),
        'R26': ('EHR integration and human factors', 'No unambiguous aggregate was extracted; workflow improvement claims remain specific to their source settings.'),
        'R27': ('Clinician model selection and implementation', 'Model-selection guidance is broader than an agent-only clinical contribution taxonomy.'),
    }
    review_rows, pdf_checks = [], []
    for r in reviews:
        rid = r['review_id']
        path = ROOT / 'review-papers' / index[rid]['pdf']
        doc = pymupdf.open(path)
        texts = [p.get_text() for p in doc]
        assert texts and any(t.strip() for t in texts)
        c = coverage[rid]
        dimensions = ', '.join(f'D{i+1}' for i, v in enumerate(c[7:16]) if v == 'X')
        review_rows.append({**r, 'corpus_size_reported': sizes[rid][0], 'count_source_pages': sizes[rid][1],
                            'scope_and_domains': notes[rid][0], 'objective_and_contribution': c[5],
                            'methodology': r['type'], 'dimensions': dimensions,
                            'coverage_9': index[rid]['dimensions_covered_existing_9'],
                            'comparison_set': index[rid]['inclusion_status'],
                            'limitations_and_difference': notes[rid][1], 'pdf_filename': index[rid]['pdf'],
                            'pdf_pages': len(doc)})
        pdf_checks.append({'id': rid, 'title': r['published_title'], 'title_text_match': normal(r['published_title']) in normal('\n'.join(texts[:2])),
                           'pages': len(doc), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
    save_csv('Related_Review_Analysis_27.csv', review_rows)
    save_csv('Taxonomy_Counts.csv', [{'dimension': d[0], 'definition': d[2], 'category': label, 'reports': n,
                                    'denominator': 85, 'percent': round(n/85*100, 6),
                                    'paper_ids': '; '.join(r['paper_id'] for r in analysis['records'] if r['categories'][i] == label)}
                                   for i, d in enumerate(analysis['definitions']) for label, n in analysis['counts'][d[0]].items()])
    (WORK / 'review_pdf_checks.json').write_text(json.dumps(pdf_checks, indent=2, ensure_ascii=False), encoding='utf-8', newline='\n')
    print(f'Prepared 27 review analyses and 14 dimensions; {sum(r["title_text_match"] for r in pdf_checks)}/27 review titles match PDF text.')
    for r in pdf_checks:
        if not r['title_text_match']:
            print('Check title extraction:', r['id'], r['title'])


if __name__ == '__main__':
    main()
