"""Build traceable Phase 2 registers and narrow workbook patch instructions."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json
import re
import shutil
import xml.etree.ElementTree as ET

import openpyxl

from review_decisions import CURRENT, ADDITIONAL

ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent

E8_TEXT = {
 '42814987': ('Exclude', 'E1: qualitative thematic-analysis tool for health research, rather than a clinical-care agent.', 'Research analysis', 'JATS Abstract; Methods; Thematic Analysis Setting', 'Real interview transcripts do not make a research-analysis tool care-facing.'),
 '42761240': ('Exclude', 'E1: evaluated tasks are clinical research queries and real-world study generation.', 'Research infrastructure', 'JATS Abstract; Methods; benchmarking clinical research tasks', 'Retain as background on MCP and knowledge-graph integration.'),
 '42623484': ('Exclude', 'E1: laboratory terminology/LOINC harmonization for interoperability, rather than a care-facing clinical agent.', 'Data harmonization', 'JATS Abstract; Methods', 'Same infrastructure boundary as UCD-to-RxNorm ETL; real data meet E7 but do not resolve scope.'),
 '42294049': ('Pending', 'E8 withdrawn; clinician-authored and rated surgery cases support E7, but the original PDF and detailed multiagent implementation still need verification.', 'Treatment decision support', 'JATS Abstract; Methods; two-phase evaluation', 'Do not infer an implemented multiagent system from prompting terminology alone.'),
 '41342165': ('Exclude', 'E1: natural-language hypothesis testing and cancer population analysis are research-tool tasks.', 'Research analysis', 'JATS Abstract; Methods', 'Clinical/genomic data alone do not make the evaluated task clinical care.'),
 '40724673': ('Pending', 'E8 withdrawn; JATS reports a MIMIC-IV-based scheduling/triage evaluation. Verify the care-facing triage component and obtain the original PDF.', 'Clinical triage and scheduling', 'JATS Sections 4, 6-8', 'Mixed administrative/clinical scope; do not exclude the clinical component solely because scheduling is also present.'),
 '41216923': ('Pending', 'E8 withdrawn; real EMR-based blood-culture evaluation meets E7, but agent control and the original PDF require verification.', 'Clinical safety surveillance', 'JATS Abstract; Methods', 'A fixed prompt-based appropriateness classifier may fail E3.'),
 '41554716': ('Pending', 'E8 withdrawn; five stroke patients meet E7. Verify the LLM control/agent loop and original PDF before inclusion.', 'Communication assistance', 'JATS Abstract; Methods', 'Separate sensor/decoder performance from the LLM contribution.'),
 '42717765': ('Pending', 'E8 withdrawn; SAGE iteratively invokes a TPS on 17 real prostate-cancer cases; original PDF/title inspection remains outstanding.', 'Radiotherapy planning', 'JATS Abstract; Methods', 'Scientific eligibility supported by JATS; PDF requirement is unresolved.'),
 '42999882': ('Exclude', 'E1: lobby wayfinding, digital onboarding and amenities assistance are administrative rather than clinical-care tasks.', 'Administrative navigation', 'PubMed abstract; previous full-text screening record', 'E8 is withdrawn; this replacement scope reason is abstract-supported.'),
}

# Explicit scope/design statements support these changes. Other E7 records stay
# pending when the abstract or missing source cannot establish the remaining rules.
ABSTRACT_EXCLUSIONS = {
 '42729682': 'E1: the evaluated agent automates literature review and evidence-library curation for researchers.',
 '42707339': 'E4: the article explicitly describes itself as a narrative technical report and conceptual synthesis, without an evaluated primary clinical agent.',
 '42518951': 'E1: agents analyze correlates and drivers of sleep disorders as a research-analysis workflow.',
 '42317836': 'E1: secure sandbox and transport/security engineering evaluation, rather than an evaluated clinical-care agent.',
 '42175058': 'E1: terminology ETL maps national drug codes to RxNorm; no care-facing agent evaluation.',
 '42076151': 'E1: NONMEM population-pharmacokinetic model development is a research-tool task.',
 '42020095': 'E1: clinical-quality-measure endorsement evidence review is a policy/research appraisal workflow.',
 '41777857': 'E3: standalone generative models are benchmarked; a custom AI agent is proposed as future work.',
 '41488128': 'E3: TableGPT2 prompting/fine-tuning performs classification; multiagent work is proposed for the future.',
 '38483430': 'E3: two standalone LLMs answer infection-surveillance scenarios; no agent-controlled actions or collaborating-agent loop is described.',
 '40078164': 'E1: general biomedical information-extraction software and prompt-design tooling, rather than an evaluated care-facing agent.',
 '41129427': 'E3: supervised chain-of-thought multimodal classification, without a demonstrated agent control loop.',
 '10527275': 'E1: administrative task automation is outside the established clinical-care scope.',
 '11662272': 'E1: delegation/data-access security engineering, without a care-facing clinical agent evaluation established.',
 '42611045': 'E1: psychotherapy learner training and simulated fidelity scoring are medical-education tasks.',
 '41517532': 'E1: in-silico questionnaire/instrument development is a research-tool task.',
}

MANUAL_REVIEW_METADATA = {
 'R09': {'authors': ['Tarisai Mugambiwa', 'Belinda Ndlovu'], 'year': '2026', 'doi': '', 'journal': 'Journal of Applied Informatics and Computing', 'source_url': 'https://jurnal.polibatam.ac.id/index.php/JAIC/article/view/11900'},
 'R18': {'authors': ['Zonghai Yao', 'Hong Yu'], 'year': '2026', 'doi': '10.18653/v1/2026.acl-long.2123', 'journal': 'Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics', 'source_url': 'https://aclanthology.org/2026.acl-long.2123/'},
 'R23': {'authors': ['Thanathip Suenghataiphorn', 'Narisara Tribuddharat', 'Pojsakorn Danpanichkul', 'Narathorn Kulthamrongsri'], 'year': '2025', 'doi': '10.48550/arXiv.2504.02917', 'journal': 'arXiv preprint, version consulted', 'source_url': 'https://arxiv.org/abs/2504.02917'},
 'R25': {'authors': ['Xiaolan Chen', 'Jiayang Xiang', 'Shanfu Lu', 'Yexin Liu', 'Mingguang He', 'Danli Shi'], 'year': '2025', 'doi': '10.1016/j.imed.2025.03.002', 'journal': 'Intelligent Medicine', 'source_url': 'https://doi.org/10.1016/j.imed.2025.03.002'},
}


def norm(value):
    return re.sub(r'[^a-z0-9]', '', str(value).lower())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_csv(path, records, columns=None):
    if not records:
        return
    with path.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=columns or list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def source_excerpt(text, labels, maximum=1600):
    for label in labels:
        match = re.search(r'(?im)(?:^|\n)' + label + r'\s*[:.]?\s*', text)
        if match:
            end = re.search(r'\n[A-Z][A-Z /-]{2,}:', text[match.end():])
            section = text[match.end():match.end()+end.start()] if end else text[match.end():]
            return section[:maximum].strip()
    return text[:maximum].strip()


def main():
    original = json.loads((WORK / 'screening_local_matches.json').read_text(encoding='utf-8'))
    titles = json.loads((WORK / 'verified_titles.json').read_text(encoding='utf-8'))
    pubmed = json.loads((WORK / 'pubmed_verified.json').read_text(encoding='utf-8'))
    pdf_index = json.loads((WORK / 'pdf_index.json').read_text(encoding='utf-8'))
    by_hash = {r['sha256']: r for r in pdf_index}
    by_path = {p: r for r in pdf_index for p in [r['path'], *r['copies']]}
    title_by_sid = {r['source_id']: r for r in titles if r['source_id']}
    title_by_id = {r['id']: r for r in titles}
    retrieval = json.loads((WORK / 'retrieval/retrieval_log.json').read_text(encoding='utf-8'))
    xml_by_sid = {str(r['source_id']): r for r in retrieval if r.get('xml') and not r['status'].startswith('Discarded')}
    originals = list(csv.DictReader((WORK / 'backup/research-papers/Paper_Index.csv').open(encoding='utf-8-sig')))
    original_ids = {r['pmid']: r['study_id'] for r in originals}
    x = openpyxl.load_workbook(ROOT / '04_Included_Papers/Study_Feature_Extraction_38.xlsx', read_only=True, data_only=True)
    xs = x['Extraction']
    extracted = {}
    for col in range(6,44):
        m = re.fullmatch(r'(P\d+) \(PMID (\d+)\)', str(xs.cell(1,col).value))
        assert m
        extracted[m[1]] = {r: str(xs.cell(r,col).value or '') for r in [18,23,25,26,27,37,38,39]}
    x.close()
    working_rows, decisions, reviews, selected = [], [], [], []
    next_id = 46
    for initial in original:
        row = dict(initial)
        sid = str(row['source_id'])
        row['source_id'] = sid
        existing_id = original_ids.get(sid)
        relevant = bool(existing_id or str(row['reason']).startswith(('E8','E7')) or str(row['full_text_source']).startswith('Not retrieved'))
        if not relevant:
            row.update(phase2_status='Not reassessed; prior screening retained', phase2_reason='', study_id='', evidence='', pdf='', independent_check='Not checked')
            working_rows.append(row)
            continue
        meta = pubmed.get(sid, {})
        abstract = meta.get('abstract') or str(row['abstract'] or '')
        if existing_id:
            judgment = CURRENT[existing_id]
            title_record = title_by_id[existing_id]
            pdf = title_record['pdf']
        else:
            title_record = title_by_sid.get(sid)
            pdf = title_record['pdf'] if title_record else ''
            if sid in ADDITIONAL:
                judgment = ADDITIONAL[sid]
            elif sid in E8_TEXT:
                judgment = E8_TEXT[sid]
            elif sid in ABSTRACT_EXCLUSIONS:
                judgment = ('Exclude', ABSTRACT_EXCLUSIONS[sid], 'Scope/design verification', 'PubMed abstract' if meta else 'Supplied IEEE abstract', 'No new full-text eligibility claim is made.')
            else:
                judgment = ('Pending', 'E7 not established from the available abstract. Obtain/verify full text, real clinical data or participating clinicians, and the agent implementation.', 'Clinical task verification', 'PubMed abstract' if meta else 'Supplied IEEE abstract (often truncated)', 'Missing information is not evidence that no real data or clinicians were involved.')
        decision, reason, task, locator, limit = judgment
        # An exact PDF title is required before a report enters this release list.
        if decision == 'Include' and (not pdf or not title_record or not title_record['published_title']):
            decision = 'Pending'
            reason += ' Original PDF/title verification remains outstanding.'
        has_xml = sid in xml_by_sid
        local_source = pdf or (xml_by_sid[sid]['xml'] if has_xml else '')
        if existing_id:
            study_id = existing_id
        elif pdf or decision == 'Include':
            study_id = f'P{next_id}'
            next_id += 1
        else:
            study_id = ''
        published = title_record['published_title'] if title_record and title_record['published_title'] else meta.get('title', row['title']).rstrip('.')
        if has_xml and not pdf:
            doc = ET.fromstring((ROOT / local_source).read_bytes())
            t = doc.find('./front/article-meta/title-group/article-title')
            if t is not None:
                published = re.sub(r'\s+', ' ', ''.join(t.itertext())).strip()
        authors = '; '.join(a for a in meta.get('authors', []) if a) or str(row['authors'] or 'Not reported')
        year = meta.get('journal_year') or str(row['year'] or 'Not reported')
        doi = meta.get('ids', {}).get('doi') or str(row['doi'] or '')
        journal = meta.get('journal') or str(row['journal'] or '')
        if sid == '11569475':
            authors = 'Yang-Yen Ou; Ching-Yuan Chen; Jhing-Fa Wang'
            year, journal = '2026', 'IEEE Access'
        if sid == '11666478':
            authors = 'Dinesh Rivankar; Tanmay Tulsidas Verlekar; Abhijit Nadkarni'
            year, journal = '2026', 'IEEE Access'
        source_link = 'https://doi.org/'+doi if doi else ('https://pubmed.ncbi.nlm.nih.gov/'+sid+'/' if row['database']=='PubMed' else 'https://ieeexplore.ieee.org/document/'+sid)
        reference = f'{authors.replace("; ", ", ")} ({year}). {published}. {journal}. {source_link}'
        final_pdf = ''
        if pdf:
            if decision == 'Include':
                destination = ROOT / 'research-papers' / Path(pdf).name
                if destination.exists():
                    assert sha(destination) == sha(ROOT / pdf), destination
                else:
                    shutil.copy2(ROOT / pdf, destination)
                final_pdf = destination.relative_to(ROOT).as_posix()
            else:
                final_pdf = pdf
        if decision == 'Include':
            assert final_pdf and (ROOT / final_pdf).is_file()
        row['title_decision'] = 'Include'
        # Full texts can be assessed in JATS; missing PDF is tracked separately.
        full_source_available = bool(pdf or has_xml)
        abstract_exclusion = decision == 'Exclude' and not full_source_available
        row['abstract_decision'] = 'Exclude' if abstract_exclusion else 'Include'
        row['full_text_decision'] = '' if abstract_exclusion or not full_source_available else decision
        if full_source_available:
            row['full_text_source'] = ('Local PDF: '+final_pdf) if pdf else ('Full-text JATS: '+local_source+'; PDF pending')
        elif not abstract_exclusion:
            row['full_text_source'] = 'Not retrieved'
        else:
            row['full_text_source'] = ''
        row['reason'] = reason if decision != 'Include' else ''
        row.update(phase2_status=decision, phase2_reason=reason, study_id=study_id,
                   evidence=locator, pdf=final_pdf, independent_check='Not checked')
        working_rows.append(row)
        entry = {
            'paper_id': study_id, 'database': row['database'], 'source_id': sid,
            'published_title': published, 'pdf_filename': Path(final_pdf).name if final_pdf else '',
            'pdf_path': final_pdf, 'source_pdf_path': pdf, 'authors': authors, 'year': year, 'doi': doi,
            'journal': journal, 'academic_reference': reference, 'decision': decision,
            'reason': reason, 'clinical_problem': task, 'evidence_locator': locator,
            'source_url': source_link, 'full_text_xml': local_source if has_xml and not pdf else '',
            'pdf_title_verification': title_record['title_status'] if pdf else 'Pending original PDF inspection',
            'independent_review': 'Not checked', 'limitations_and_comparability': limit,
        }
        decisions.append({
            'screening_row': row['screening_row'], 'source_id': sid, 'paper_id': study_id,
            'published_title': published, 'previous_abstract_decision': initial['abstract_decision'],
            'previous_full_text_decision': initial['full_text_decision'], 'previous_reason': initial['reason'],
            'phase2_decision': decision, 'revised_abstract_decision': row['abstract_decision'],
            'revised_full_text_decision': row['full_text_decision'], 'reason': reason,
            'source': final_pdf or local_source or source_link, 'source_locator': locator,
            'decision_date': '2026-11-26', 'reviewer': 'Codex AI-assisted review', 'second_reviewer': '',
        })
        if pdf:
            pages = json.loads((WORK / 'pdf_text' / (by_path[pdf]['sha256']+'.json')).read_text(encoding='utf-8'))
            if row['database']=='IEEE':
                front='\n'.join(pages[:2])
                start=re.search(r'\bABSTRACT\b',front)
                if start:
                    end=re.search(r'\bINDEX TERMS\b',front[start.end():])
                    abstract=front[start.end():start.end()+end.start()] if end else front[start.end():start.end()+4500]
                    abstract=re.sub(r'\s+',' ',abstract).strip()
            ext = extracted.get(existing_id, {})
            # These are labeled extracts, not invented synthesis or new experiments.
            methods = ext.get(25) or source_excerpt(abstract, ['METHODS','MATERIALS AND METHODS','DESIGN'], 1600)
            results = ext.get(39) or source_excerpt(abstract, ['RESULTS','FINDINGS'], 6000)
            objective = ext.get(18) or source_excerpt(abstract, ['OBJECTIVE','OBJECTIVES','PURPOSE','BACKGROUND'], 1000)
            architecture = ext.get(23) or reason
            metrics = [s for s in ['accuracy','sensitivity','specificity','precision','recall','F1','AUC','concordance','latency','time','satisfaction','usability','hallucination','BLEU','ROUGE','C-index','dosimetric'] if re.search(re.escape(s), abstract+' '+results, re.I)]
            reviews.append({**entry,
                'research_objective_author_extract': objective,
                'proposed_contribution': reason,
                'ai_approach_and_agent_architecture': architecture,
                'dataset_and_evaluation_author_extract': methods,
                'comparison_condition': ext.get(26) or source_excerpt(abstract, ['METHODS','RESULTS'], 1000),
                'reported_metric_names': '; '.join(metrics) or 'See original paper; no metric inferred',
                'main_findings_author_extract': results,
                'research_question_relevance': f'RQ1: {task}; RQ2: stated architecture; RQ3: reported evaluation; RQ4: {limit}',
                'shared_characteristics_group': task,
                'review_scope': 'Phase 2 source review and eligibility; independent checking and detailed Phase 3 extraction remain pending',
            })
        if decision == 'Include':
            selected.append(entry)
    selected.sort(key=lambda r:int(r['paper_id'][1:]))
    assert len(selected) == len({r['source_id'] for r in selected}) == len({r['paper_id'] for r in selected})
    nonempty_dois = [r['doi'].lower() for r in selected if r['doi']]
    duplicate_dois = [d for d,n in Counter(nonempty_dois).items() if n>1]
    assert not duplicate_dois, duplicate_dois
    selected_hashes = [sha(ROOT / r['pdf_path']) for r in selected]
    assert len(selected_hashes) == len(set(selected_hashes)), 'Duplicate selected PDF content'
    write_csv(WORK / 'Paper_Registry.csv', selected)
    write_csv(WORK / 'Eligibility_Decision_Log.csv', decisions)
    write_csv(WORK / 'Paper_Reviews.csv', reviews)
    write_csv(WORK / 'Screening_Register.csv', working_rows)
    write_csv(WORK / 'Pending_Reports.csv', [r for r in decisions if r['phase2_decision']=='Pending'])
    write_csv(WORK / 'E8_Reassessment.csv', [r for r in decisions if str(r['previous_reason']).startswith('E8')])
    write_csv(WORK / 'Retrieval_Register.csv', retrieval)
    (ROOT / 'research-papers/Paper_Titles.txt').write_text('\n'.join(r['published_title'] for r in selected)+'\n', encoding='utf-8')
    # Keep all 38 original source rows; distinguish source retention from inclusion.
    for r in originals:
        t = title_by_id[r['study_id']]
        r['title'], r['pdf'] = t['published_title'], Path(t['pdf']).name
    index_rows = []
    original_map = {r['study_id']:r for r in originals}
    selected_map = {r['paper_id']:r for r in selected}
    for pid in sorted(set(original_map)|set(selected_map),key=lambda v:int(v[1:])):
        if pid in selected_map:
            item=selected_map[pid]
            index_rows.append({'study_id':pid,'pmid':item['source_id'] if item['database']=='PubMed' else '',
                'title':item['published_title'],'pdf':item['pdf_filename'],'database':item['database'],
                'source_id':item['source_id'],'decision':'Include'})
        else:
            item=original_map[pid]
            index_rows.append({**item,'database':'PubMed','source_id':item['pmid'],'decision':CURRENT[pid][0]})
    write_csv(ROOT / 'research-papers/Paper_Index.csv', index_rows)
    review_index = list(csv.DictReader((WORK / 'backup/review-papers/Review_Index.csv').open(encoding='utf-8-sig')))
    crossref = {r['review_id']:r for r in json.loads((WORK / 'review_bibliography.json').read_text(encoding='utf-8'))}
    review_registry = []
    for r in review_index:
        t = title_by_id[r['review_id']]
        r['title'] = t['published_title']
        data = crossref.get(r['review_id'], {})
        md = data.get('metadata', {})
        md_title = (md.get('title') or [''])[0]
        agrees = norm(md_title) == norm(r['title']) or norm(md_title).startswith(norm(r['title']))
        authors = '; '.join(' '.join(filter(None,[a.get('given'),a.get('family')])) for a in md.get('author',[])) if agrees else ''
        journal = '; '.join(md.get('container-title',[])) if agrees else ''
        doi = data.get('doi') or ''
        year = str(r['year'])
        source_url = 'https://doi.org/'+doi if doi else ''
        if r['review_id'] in MANUAL_REVIEW_METADATA:
            manual = MANUAL_REVIEW_METADATA[r['review_id']]
            authors, year, doi, journal, source_url = '; '.join(manual['authors']), manual['year'], manual['doi'], manual['journal'], manual['source_url']
        if not authors:
            authors = r['author'] + ' (full author list requires manual verification)'
        typ = 'Survey/background review' if r['review_id'] in ['R02','R16','R17','R18'] else 'Systematic review/search-based synthesis'
        version = 'Preprint in version consulted' if r['review_id'] in ['R06','R23'] else 'Published article/proceedings PDF; see bibliographic source'
        review_registry.append({'review_id':r['review_id'], 'published_title':r['title'], 'pdf_filename':r['pdf'],
            'authors':authors,'year':year,'doi':doi,'journal':journal,'type':typ,'version':version,
            'role':'Related review/background; never a primary contribution',
            'academic_reference':f'{authors.replace("; ",", ")} ({year}). {r["title"]}. {journal}. {source_url}',
            'source_url':source_url,'pdf_title_verification':t['title_status'],'sha256':sha(ROOT/'review-papers'/r['pdf']),
            'bibliographic_status': 'PDF title checked; DOI metadata matched' if agrees else 'PDF title checked; source/version metadata noted; full bibliography may require checking'})
    write_csv(ROOT / 'review-papers/Review_Index.csv', review_index)
    write_csv(WORK / 'Review_Registry.csv', review_registry)
    # Relations can be repaired exactly without changing native Excel styles.
    replacements = {}
    baseline_inventory = list(csv.DictReader((WORK / 'backup/Source_Inventory_2026-11-14.csv').open(encoding='utf-8-sig')))
    actual_by_hash = {sha(p):p for folder in ['research-papers','review-papers'] for p in (ROOT/folder).glob('*.pdf')}
    for old in baseline_inventory:
        if old['path'].endswith('.pdf') and old['sha256'] in actual_by_hash:
            old_name, new_name = Path(old['path']).name, actual_by_hash[old['sha256']].name
            if old_name != new_name:
                replacements[old_name] = new_name
    assert len(replacements)==65
    patches = {}
    screening_cells = {'How to use': {
        'A1': 'Phase 2 eligibility review, 26 November 2026; E8 withdrawn',
        'A4': 'The original searches and 542 records are preserved. E8 is no longer an exclusion rule. Read the Phase 2 decision log for changes and pending cases.',
        'A8': 'Codex reassessed available sources in Phase 2. This is AI-assisted screening, not an independent second review. Reviewer 2 must check the decisions.',
        'A13': 'E1 Outside clinical care; E2 Not LLM-based; E3 Not an agent system (including RAG-only/plain chatbots); E4 Not primary; E5 No evaluation; E6 Not retrieved. E7 requires real clinical data OR participating real clinicians. E8 is withdrawn.',
        'A21': 'Authoritative current membership: working/phase2_2026-11-26/Paper_Registry.csv. Historical 38-study extraction and figures require later-phase synchronization.'},
        'Screening': {}, 'PRISMA counts': {'B11':{'formula':'=COUNTIF(Screening!$R$2:$R$543,"Not retrieved")'},'C11':'See Phase 2 retrieval register; no absence inferred from unavailable text','A14':'INCLUDED REPORTS (provisional)','C14':'AI-assisted Phase 2 decisions; independent check pending','A15':'Pending full-text decisions','B15':{'formula':'=COUNTIF(Screening!$M$2:$M$543,"Pending")'},'C15':'Decision unresolved; report counts, not independent cohorts'}}
    for r in working_rows:
        if r['phase2_status']=='Not reassessed; prior screening retained':continue
        n=r['screening_row']
        for col,key in [('K','title_decision'),('L','abstract_decision'),('M','full_text_decision'),('N','reason'),('R','full_text_source')]:
            screening_cells['Screening'][col+str(n)] = r[key] or None
        previous = str(r['notes'] or '')
        note = f'Phase 2 2026-11-26: {r["phase2_status"]}. {r["phase2_reason"]} Evidence: {r["evidence"]}. AI-assisted; second reviewer pending.'
        screening_cells['Screening']['Q'+str(n)] = previous+'\n'+note if previous else note
    patches['01_Search_and_PRISMA/Screening_Records_542.xlsx'] = screening_cells
    # Exact printed titles are synchronized in existing metadata cells only.
    source_titles = {r['source_id']:r['published_title'] for r in titles if r['source_id']}
    title_cols = {
      '01_Search_and_PRISMA/Screening_Records_542.xlsx': [('Taxonomy table',1,3,2)],
      '04_Included_Papers/Included_Studies_and_Taxonomy.xlsx':[('Included studies (38)',2,4,2),('Taxonomy (14 dimensions)',2,4,2)],
      '04_Included_Papers/Study_Taxonomy_Matrix_38.xlsx':[('Papers',2,3,2)]}
    for file,specs in title_cols.items():
        wb=openpyxl.load_workbook(ROOT/file,read_only=True,data_only=True)
        for sheet,key_col,title_col,start in specs:
            for cells in wb[sheet].iter_rows(min_row=start):
                key=str(cells[key_col-1].value)
                if key in source_titles:
                    patches.setdefault(file,{}).setdefault(sheet,{})[cells[title_col-1].coordinate]=source_titles[key]
        wb.close()
    patches.setdefault('04_Included_Papers/Study_Feature_Extraction_38.xlsx',{})['Extraction'] = {
        openpyxl.utils.get_column_letter(c)+'7': title_by_id[re.match(r'(P\d+)',str(xs_value)).group(1)]['published_title']
        for c,xs_value in enumerate([f'{r["study_id"]}' for r in originals],6)}
    patches['04_Included_Papers/Study_Feature_Extraction_38.xlsx']['How to fill'] = {
        'B1':'Historical 38-report extraction snapshot. Current Phase 2 membership is in working/phase2_2026-11-26/Paper_Registry.csv. Preserve these extractions for Phase 3 reconciliation; no independent source check is claimed.'}
    patches['04_Included_Papers/Included_Paper_PDF_Links_38.xlsx'] = {
        '45 included papers':{'A1':'Original 38-report PDF checklist (historical extraction snapshot)'}}
    for i,item in enumerate(originals,2):
        d=CURRENT[item['study_id']]
        flag=f'Phase 2: {d[0]}; independent check pending. '+(d[1] if d[0]!='Include' else 'Historical extraction; see current registry.')
        patches['04_Included_Papers/Included_Studies_and_Taxonomy.xlsx'].setdefault('Taxonomy (14 dimensions)',{})[f'AD{i}']=flag
        patches['04_Included_Papers/Study_Taxonomy_Matrix_38.xlsx'].setdefault('Papers',{})[f'K{i}']=flag
    patches['02_Existing_Reviews/Existing_Review_Comparison.xlsx']={'Systematic reviews':{f'D{i}':r['title'] for i,r in enumerate(review_index,2)}}
    payload={'cell_patches':patches,'filename_replacements':replacements,'date':'2026-11-26',
             'screening_pdf_links':{f'C{r["screening_row"]}':'../'+r['pdf'] for r in working_rows if r['phase2_status']=='Include'}}
    (WORK/'workbook_patches.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf-8')
    counts=Counter(r['decision'] for r in selected)
    status=Counter(r['phase2_status'] for r in working_rows)
    e8=Counter(r['phase2_decision'] for r in decisions if str(r['previous_reason']).startswith('E8'))
    flow={
      'identified':len(working_rows),'duplicates':sum(r['duplicate']=='Yes' for r in working_rows),
      'title_excluded':sum(r['title_decision']=='Exclude' for r in working_rows),
      'abstract_screened':sum(r['title_decision']=='Include' for r in working_rows),
      'abstract_excluded':sum(r['abstract_decision']=='Exclude' for r in working_rows),
      'reports_sought':sum(r['abstract_decision']=='Include' for r in working_rows),
      'not_retrieved':sum(str(r['full_text_source']).startswith('Not retrieved') for r in working_rows),
      'full_text_excluded':sum(r['full_text_decision']=='Exclude' for r in working_rows),
      'included':sum(r['full_text_decision']=='Include' for r in working_rows),
      'pending_full_text_decisions':sum(r['full_text_decision']=='Pending' for r in working_rows)}
    flow['full_text_assessed']=flow['reports_sought']-flow['not_retrieved']
    assert flow['included']==len(selected)
    assert flow['full_text_assessed']==flow['included']+flow['full_text_excluded']+flow['pending_full_text_decisions'],flow
    summary={'selected_reports':len(selected),'reviewed_pdf_reports':len(reviews),'comparison_reviews':27,
             'reassessed_records':len(decisions),'status_counts':dict(status),'E8_reassessment':dict(e8),'flow':flow,
             'new_selected_pdfs':sum(r['source_id'] not in original_ids for r in selected),
             'original_38_decisions':dict(Counter(CURRENT[r['study_id']][0] for r in originals)),
             'linked_report_warning':['PlanningCopilot 42682183 and portability report 42682172: likely shared 62-patient cohort; independent-study count unresolved',
                                      'INSPIRE development report and RCT are related; do not deduplicate by system name alone']}
    (WORK/'phase2_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
