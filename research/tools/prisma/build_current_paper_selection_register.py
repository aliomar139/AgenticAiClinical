"""Build the finalized current report register without rewriting original decisions."""
import collections
import csv
import hashlib
import json
import re
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'outputs/Prisma/supporting_records/records'


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def norm(value):
    return re.sub(r'[^a-z0-9]', '', str(value or '').lower())


def doi(value):
    value = str(value or '').strip().lower()
    return re.sub(r'^https?://(?:dx\.)?doi.org/', '', value).rstrip('.')


def rows(sheet):
    vals = list(sheet.values)
    return [dict(zip(vals[0], row)) for row in vals[1:] if any(v is not None for v in row)]


def code(reason):
    match = re.search(r'\b(E\d|D)\b', reason or '')
    return match[1] if match else None


def main():
    inputs = ['outputs/Prisma/supporting_records/original_screening/Original_Title_Abstract_and_Full_Text_Decisions.xlsx', 'outputs/Prisma/supporting_records/searches/Search_Strategies_and_Export_Counts.xlsx',
              'outputs/Prisma/supporting_records/original_screening/Original_Paper_Retrieval_Worklist.xlsx', 'papers/Paper_Library_Catalogue.json',
              'research/evidence/Pilot_46_Paper_Feature_Extraction.json',
              'outputs/Prisma/supporting_records/evidence/Primary_Agentic_Full_Text_Assessments.json',
              'outputs/Prisma/supporting_records/evidence/Downloaded_Papers_Import_and_Deduplication_Log.json',
              'outputs/Prisma/supporting_records/searches/exports/PubMed_Search_Records_2026-10-28.csv',
              'outputs/Prisma/supporting_records/searches/exports/IEEE_Search_Records_2026-10-28.csv',
              'outputs/Prisma/supporting_records/searches/exports/Springer_Open_Access_Search_Records_2026-10-29.csv']
    assessment_path = 'outputs/Prisma/supporting_records/evidence/Pilot_Papers_Agentic_Eligibility_Assessment.json'
    if (ROOT / assessment_path).is_file():
        inputs.append(assessment_path)
    secondary_path = 'papers/non_reviews/secondary_clinical_llm/Secondary_Clinical_LLM_Selection_Register.json'
    secondary = read_json(secondary_path) if (ROOT / secondary_path).is_file() else {'records': []}
    secondary_by_id = {r['report_id']: r for r in secondary['records']}
    if secondary_by_id:
        inputs.append(secondary_path)
    if secondary.get('secondary_assessment'):
        inputs.append(secondary['secondary_assessment'])
    source_hashes = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in inputs}
    export_counts = {}
    for p in inputs:
        if p.endswith('.csv'):
            with (ROOT / p).open(encoding='utf-8-sig', newline='') as stream:
                export_counts[p] = sum(1 for _ in csv.DictReader(stream))
    assert sorted(export_counts.values()) == [212, 868, 1092]
    workbook = openpyxl.load_workbook(ROOT / inputs[0], read_only=True, data_only=True)
    screening = rows(workbook['Screening'])
    removed = rows(workbook['Removed before screening'])
    retrieval = rows(workbook['Full-text retrieval'])
    inventory = read_json('papers/Paper_Library_Catalogue.json')['current_inventory']
    pilot = read_json('research/evidence/Pilot_46_Paper_Feature_Extraction.json')['papers']
    checks = {r['rid']: r for r in read_json('outputs/Prisma/supporting_records/evidence/Primary_Agentic_Full_Text_Assessments.json')['records']}
    batch = read_json('outputs/Prisma/supporting_records/evidence/Downloaded_Papers_Import_and_Deduplication_Log.json')['records']
    by_path = {r['markdown']: r for r in inventory}
    by_rid = {r['review_record_id']: r for r in inventory if r.get('review_record_id')}
    screen_by_id = {r['RID']: r for r in screening}
    reports = {}
    path_to_id = {}
    supplement_events = []
    identity_flags = []

    def find_screen(title, identifier=None):
        found = [r['RID'] for r in screening if norm(title) == norm(r['Title']) or
                 (identifier and doi(identifier) == doi(r['DOI']))]
        assert len(found) <= 1, ('Ambiguous screening match', title, found)
        return found[0] if found else None

    def attach_local(record, local):
        if local:
            for key in ('markdown', 'pdf'):
                if local.get(key):
                    record[key] = local[key]
            path_to_id[local['markdown']] = record['report_id']
            if norm(local['title']) != norm(record['title']):
                record.setdefault('identity_notes', []).append('Library and task titles differ; retain source metadata and verify identity.')

    def new_report(rid, title, identifier=None, local=None):
        record = dict(report_id=rid, title=title, doi=identifier, routes=[],
                      original_full_text_route=False, original_decision=None,
                      working_decision='Needs eligibility check', primary_exclusion_code=None,
                      reason='Not yet screened under the current agentic clinical scope.',
                      independent_human_adjudication='Not established', study_id=None,
                      study_linkage='Unconfirmed; report count must not be called a study count')
        if rid in screen_by_id:
            s = screen_by_id[rid]
            record['original_screening'] = {k: s[k] for k in ('Title screening', 'Abstract screening', 'Reason', 'System type (if kept)')}
        reports[rid] = record
        attach_local(record, local)
        return record

    for r in retrieval:
        rid = r['RID']
        local = by_rid.get(rid)
        if local is None:
            found = [x for x in inventory if norm(x['title']) == norm(r['Title']) or
                     (r['DOI'] and doi(x.get('doi')) == doi(r['DOI']))]
            assert len(found) <= 1, (rid, found)
            local = found[0] if found else None
        record = new_report(rid, r['Title'], r['DOI'], local)
        record.update(original_full_text_route=True, original_decision=r['Decision'],
                      original_full_text_check=r['Full-text check'], original_reason=r['Reason'],
                      retrieval_url=r['Download link'], routes=['Original database search'])
        if r['Decision'] == 'Not retrieved':
            record.update(working_decision='Not retrieved', reason=r['Reason'])
        elif r['Decision'] == 'Excluded':
            record.update(working_decision='Exclude', reason=r['Reason'], primary_exclusion_code=code(r['Reason']))
        else:
            assert rid in checks, ('Missing inclusion source check', rid)
            check = checks[rid]
            record.update(working_decision=check['recommendation'], reason=check['finding'],
                          primary_exclusion_code=check.get('exclusion_code') if check['recommendation'] == 'Exclude' else None,
                          evidence=check.get('evidence', []), eligibility_basis='Later AI-assisted local source assessment')
        if rid in checks and checks[rid]['recommendation'] == 'Keep existing exclusion':
            record['evidence'] = checks[rid].get('evidence', [])

    for r in pilot:
        rid = path_to_id.get(r['markdown']) or find_screen(r['title'], r.get('doi')) or f"P{r['pilot_id']:03d}"
        existed = rid in reports
        record = reports.get(rid) or new_report(rid, r['title'], r.get('doi'), by_path.get(r['markdown']))
        record['routes'].append('Original 46 preselected papers')
        record['pilot_id'] = r['pilot_id']
        record['feature_test_preserved'] = True
        record['prior_scope'] = r.get('scope')
        record['prior_role'] = r.get('role')
        if r.get('identity_notes'):
            record.setdefault('identity_notes', []).append(r['identity_notes'])
        supplement_events.append(dict(route='Preselected 46', source_id=f"P{r['pilot_id']:03d}",
                                      retained_report_id=rid, duplicate_of_already_registered_report=existed))

    # Import complete canonical reports before duplicate events, so a later copy can link to them.
    for index, r in sorted(enumerate(batch, 1), key=lambda x: x[1]['action'] == 'delete_duplicate_pair'):
        path = r.get('canonical_markdown')
        local = by_path.get(path)
        title = local['title'] if local else r['title']
        identifier = local.get('doi') if local else r.get('doi')
        rid = path_to_id.get(path) or (local or {}).get('review_record_id') or find_screen(title, identifier) or f'B{index:03d}'
        existed = rid in reports
        record = reports.get(rid) or new_report(rid, title, identifier, local)
        if 'Additional download batch' not in record['routes']:
            record['routes'].append('Additional download batch')
        record.setdefault('download_entries', []).append(dict(entry_id=f'B{index:03d}', **r))
        if not existed:
            if r['action'] == 'delete_incomplete_pair':
                record.update(working_decision='Not retrieved', reason=r['reason'],
                              retrieval_status='Incomplete preview; full report not retrieved',
                              metadata_authentication='Original supplied identifiers require verification')
            elif r['action'] == 'import':
                decision = 'Retain' if r['group'] == 'non_reviews/primary_agentic' else 'Exclude'
                exclusion = None
                if decision == 'Exclude':
                    if r['group'].startswith('reviews/') or r['study_type'].lower() in ('perspective', 'commentary', 'viewpoint'):
                        exclusion = 'E2'
                    # The narrative reason is authoritative where earlier code taxonomies conflict.
                record.update(working_decision=decision, reason=r['reason'], primary_exclusion_code=exclusion,
                              eligibility_basis='AI-assisted batch source assessment',
                              metadata_authentication='Not independently authenticated')
            elif r['action'] == 'delete_duplicate_pair':
                # These two canonical sources are a Comment and a background review.
                assert local and (local['group'].startswith('reviews/') or 'comment' in local['reason'].lower()), title
                record.update(working_decision='Exclude', primary_exclusion_code='E2',
                              reason=local['reason'], eligibility_basis='Canonical source type; batch duplicate linked here')
        supplement_events.append(dict(route='Download batch 48', source_id=f'B{index:03d}',
                                      retained_report_id=rid, duplicate_of_already_registered_report=existed,
                                      file_disposition=r['action']))
        if r.get('doi') and identifier and doi(r['doi']) != doi(identifier):
            note = dict(report_id=rid, batch_doi=r['doi'], canonical_doi=identifier,
                        action='Retained canonical link from merge ledger; metadata discrepancy unresolved')
            identity_flags.append(note)
            record.setdefault('identity_notes', []).append(note)

    # Apply the later assessments as working recommendations, preserving original decisions.
    preselected_assessments = []
    if (ROOT / assessment_path).is_file():
        preselected_assessments = read_json(assessment_path)['records']
        assert len(preselected_assessments) == 37
        for check in preselected_assessments:
            record = reports[check['report_id']]
            assert record['working_decision'] == 'Needs eligibility check'
            assert record.get('pilot_id') == check['pilot_id']
            for key in ('markdown', 'pdf'):
                assert record[key] == check[key]
                assert hashlib.sha256((ROOT / check[key]).read_bytes()).hexdigest() == check[key + '_sha256'], ('Assessed source changed', check['report_id'], key)
            record.update(working_decision=check['recommendation'], reason=check['finding'],
                          primary_exclusion_code=check['exclusion_code'], evidence=check['evidence'],
                          eligibility_limits=check['limits'],
                          eligibility_basis='Later AI-assisted assessment of preselected report methods and evaluation',
                          eligibility_record=assessment_path)

    # Do not invent a single-investigation mapping for these related reports.
    for group in [('R0100', 'R0101'), ('R0159', 'S159')]:
        for rid in group:
            if rid in reports:
                reports[rid]['study_linkage'] = 'Check relationship with ' + ', '.join(x for x in group if x != rid) + '; shared data alone is insufficient to merge studies'

    original = [r for r in reports.values() if r['original_full_text_route']]
    supplementary = [r for r in reports.values() if not r['original_full_text_route']]
    revisited = [r['report_id'] for r in supplementary if r.get('original_screening')]
    database_final = original + [r for r in supplementary if r.get('original_screening')]
    other_final = [r for r in supplementary if not r.get('original_screening')]
    counts = lambda rs: dict(collections.Counter(r['working_decision'] for r in rs))
    events_duplicate = sum(e['duplicate_of_already_registered_report'] for e in supplement_events)
    original_counts = counts(original)
    supplemental_counts = counts(supplementary)
    totals = counts(reports.values())
    assert len(original) == 255
    assert len(screening) == 2075 and len(removed) == 97
    assert len(pilot) == 46 and len(batch) == 48 and len(supplement_events) == 94
    assert len(supplementary) == 94 - events_duplicate
    assert original_counts == {'Not retrieved': 133, 'Retain': 87, 'Exclude': 35}
    assert sum(totals.values()) == len(reports)
    assert totals == {'Not retrieved': 135, 'Retain': 116, 'Exclude': 83}
    extra_codes = {'B005': 'E5', 'B006': 'E5', 'B007': 'E5', 'B008': 'E7', 'B026': 'E7',
                   'B028': 'E5', 'B038': 'E5', 'B041': 'E7', 'B042': 'E5', 'R0275': 'E5', 'S117': 'E3'}
    for record in reports.values():
        record['final_decision'] = {'Retain': 'Include', 'Exclude': 'Exclude', 'Not retrieved': 'Not retrieved'}[record['working_decision']]
        record['decision_scope'] = 'Primary agentic clinical selection'
        record['primary_agentic_decision'] = record['final_decision']
        if record['report_id'] in secondary_by_id:
            candidate = secondary_by_id[record['report_id']]
            assert record['final_decision'] == 'Exclude' and record['markdown'] == candidate['markdown']
            record['secondary_llm_status'] = candidate['secondary_decision']
            record['secondary_candidate_manifest'] = secondary_path
            record['secondary_reason'] = candidate.get('secondary_reason')
            record['secondary_assessment'] = candidate.get('assessment')
        record['selection_status'] = 'Current report selection finalized at user request'
        if record['working_decision'] == 'Exclude' and not record.get('primary_exclusion_code'):
            record['primary_exclusion_code'] = extra_codes[record['report_id']]
        if record['working_decision'] == 'Retain':
            assert '/non_reviews/primary_agentic/' in record['markdown']
        elif record['working_decision'] == 'Exclude':
            assert '/non_reviews/primary_agentic/' not in record.get('markdown', '')
    assert all(r.get('markdown') and (ROOT / r['markdown']).is_file() for r in reports.values() if r['working_decision'] in ('Retain', 'Needs eligibility check'))
    assert len({r.get('markdown') for r in reports.values() if r.get('markdown')}) == sum(bool(r.get('markdown')) for r in reports.values())
    for r in reports.values():
        if r.get('pdf'):
            assert (ROOT / r['pdf']).is_file(), r['pdf']
    summary = dict(original_identified_records=2172, removed_before_screening=97,
                   title_screened=2075, title_excluded=1011, abstract_screened=1064,
                   abstract_excluded=342, passed_title_abstract=722, scope_excluded=467,
                   original_reports_sought=255, original_recorded_inclusions=116,
                   original_working_decisions=original_counts,
                   supplementary_records=94, supplementary_duplicate_links=events_duplicate,
                   supplementary_unique_reports=len(supplementary), supplementary_working_decisions=supplemental_counts,
                   supplementary_reassessment_of_earlier_screened_reports=revisited,
                   combined_unique_reports=len(reports), combined_working_decisions=totals,
                   preselected_37_assessed=len(preselected_assessments),
                   preselected_37_recommendations=dict(collections.Counter(r['recommendation'] for r in preselected_assessments)),
                   original_46_working_decisions=counts([r for r in reports.values() if 'pilot_id' in r]),
                   selected_reports=totals['Retain'], excluded_reports=totals['Exclude'], unretrieved_reports=totals['Not retrieved'],
                   secondary_llm_assessed=len(secondary_by_id), secondary_llm_selected_count=secondary.get('final_included_count'),
                   secondary_llm_related_comparators=secondary.get('related_comparators',0),
                   secondary_llm_held=secondary.get('held_count',0),
                   project_core_selected_reports=totals['Retain']+(secondary.get('final_included_count') or 0),
                   final_database_route=dict(reopened_reports=len(revisited), sought=len(database_final), decisions=counts(database_final)),
                   final_other_sources_route=dict(source_entries=94, entries_linked_to_database_or_repeated=94-len(other_final),
                                                  new_reports=len(other_final), decisions=counts(other_final)),
                   primary_exclusion_counts=dict(collections.Counter(r['primary_exclusion_code'] for r in reports.values() if r['final_decision'] == 'Exclude')),
                   unique_study_count=None, independent_human_adjudication='Not established')
    assert summary['final_database_route']['decisions'] == {'Not retrieved': 134, 'Retain': 88, 'Exclude': 42}
    assert summary['final_other_sources_route']['decisions'] == {'Exclude': 41, 'Retain': 28, 'Not retrieved': 1}
    result = dict(status='Current report selection finalized; study-level synthesis and appraisal remain separate',
                  scope='Primary agentic clinical set, with separately recorded secondary clinical LLM decisions; primary exclusion does not mean project-wide exclusion.',
                  counting_units='Search entries are records; canonical documents are reports; investigation-level study linkage remains open.',
                  source_sha256=source_hashes, summary=summary,
                  original_search_export_counts=export_counts,
                  original_screening_records=screening, original_removed_records=removed,
                  supplementary_record_links=supplement_events, identity_flags=identity_flags,
                  reports=sorted(reports.values(), key=lambda r: r['report_id']),
                  selected_report_ids=sorted(r['report_id'] for r in reports.values() if r['final_decision'] == 'Include'),
                  excluded_report_ids=sorted(r['report_id'] for r in reports.values() if r['final_decision'] == 'Exclude'))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'All_Reports_Primary_and_Secondary_Decisions.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')

    def escape(value):
        return str(value or '').replace('|', '\\|').replace('\n', ' ')

    lines = ['# Primary agentic register and secondary LLM decisions', '',
             'The 116 inclusions and 83 exclusions below concern the primary agentic set. All 26 reports in the [secondary clinical LLM group](../Secondary_Clinical_LLM_Selection.md) have been assessed: 24 core inclusions, one related LM comparator and one implementation hold. Primary exclusions remain separate from these secondary decisions. The two core groups contain 140 reports, not an established count of unique investigations.', '',
             'The user finalized the current report selection after source assessment. This register combines the original 46 preselected papers, the original retrieval register and the additional download batch. Original decisions and feature-test data are preserved. Current decisions use the recorded AI-assisted source assessments; independent human adjudication is not established.', '',
             '## Current counts', '', '| Group | Include | Exclude | Full report not retrieved | Needs eligibility check |', '| --- | ---: | ---: | ---: | ---: |']
    for name, c in [('Database route including nine reopened reports', counts(database_final)), ('Other-source reports after database linking', counts(other_final)), ('Combined unique reports', totals)]:
        lines.append('| ' + name + ' | ' + ' | '.join(str(c.get(k, 0)) for k in ('Retain', 'Exclude', 'Not retrieved', 'Needs eligibility check')) + ' |')
    lines += ['', 'The 94 supplementary entries (46 preselected + 48 downloads) contain 23 links to original screening records and one repeated entry within the download batch, leaving 70 additional reports. The seven deleted duplicate file pairs in the merge ledger are a different measure: some link to library sources outside the original screening set.', '',
              f"The supplementary route revisits {len(revisited)} records already present in the original title/abstract screening, but outside its 255-report retrieval pool: {', '.join(revisited)}. These reassessments are routed back to the database branch in the final flow: 255 + 9 = 264 reports sought. After linking 24 repeated/database-source entries, the other-source route supplies 70 new reports. Thus 264 + 70 = 334 tracked reports. Original decisions remain visible, including R0736's earlier RAG-only interpretation.", '',
              f"The current selection contains {totals.get('Retain', 0)} included reports, {totals.get('Exclude', 0)} excluded reports and {totals.get('Not retrieved', 0)} reports not retrieved. No eligibility assessments are pending. This is a report count, not an established unique-study count. The original 46 comprise 20 included and 26 excluded reports under the narrower agentic-only rule; their feature-test values remain unchanged.", '',
              'Study IDs remain unassigned until report-to-investigation linkage is checked. R0100/R0101 and R0159/S159 are specifically flagged. The register preserves original supplied metadata and flags conflicting identifiers; source authenticity has not been independently established.', '',
              '## Original 46: links and eligibility', '', '| Pilot ID | Report ID | Primary decision | Secondary decision | Paper |', '| --- | --- | --- | --- | --- |']
    def title_link(r):
        return f"[{escape(r['title'])}](../../../{r['markdown']})" if r.get('markdown') else escape(r['title'])
    for r in sorted([r for r in reports.values() if 'pilot_id' in r], key=lambda r: r['pilot_id']):
        lines.append(f"| {r['pilot_id']} | {r['report_id']} | {r['final_decision']} | {r.get('secondary_llm_status', '')} | {title_link(r)} |")
    lines += ['', '## All combined reports', '',
              'Routes: Original database search, Original 46 preselected papers, Additional download batch. The JSON retains all 2,075 screening decisions, 97 removals, duplicate links, original decisions, source metadata and available evidence passages.', '',
              '| Report ID | Routes | Original decision | Primary decision | Secondary decision | Primary reason | Paper |', '| --- | --- | --- | --- | --- | --- | --- |']
    for r in sorted(reports.values(), key=lambda r: r['report_id']):
        route = ', '.join({'Original database search': 'Search', 'Original 46 preselected papers': 'Original 46', 'Additional download batch': 'Batch'}[x] for x in r['routes'])
        lines.append(f"| {r['report_id']} | {route} | {escape(r['original_decision'])} | {r['final_decision']} | {r.get('secondary_llm_status', '')} | {escape(r['reason'])} | {title_link(r)} |")
    lines += ['', '## How to use this register', '',
              'The current report set is finalized for extraction. Independent checking, metadata authentication, report-to-study linkage, appraisal and synthesis are separate outstanding review work. The original 46-paper feature test remains a broader historical exercise and must not be described as extraction of the entire final set.', '',
              '[Included reports](Primary_Agentic_Selected_Reports.md) - [Excluded reports](Primary_Agentic_Exclusion_Reasons.md) - [37-report assessment](../evidence/Pilot_Papers_Agentic_Eligibility_Assessment.md) - [Structured register](All_Reports_Primary_and_Secondary_Decisions.json) - [Current provisional flow](../../../current_visuals_and_prisma/figures/PRISMA_2020_Provisional_Flowchart.pdf)', '']
    (OUT / 'All_Reports_Primary_and_Secondary_Decisions.md').write_text('\n'.join(lines), encoding='utf-8')
    for decision, name, heading in [('Include', 'Primary_Agentic_Selected_Reports.md', 'Included reports'), ('Exclude', 'Primary_Agentic_Exclusion_Reasons.md', 'Excluded reports')]:
        selected = sorted([r for r in reports.values() if r['final_decision'] == decision], key=lambda r: r['report_id'])
        listing = ['# ' + heading + ' â€” primary agentic set', '', f'{len(selected)} reports in the finalized primary register. These are report-level decisions; unique investigations are not yet counted.', '',
                   'The [secondary clinical LLM comparison](../Secondary_Clinical_LLM_Selection.md) is separate: 24 included, one related LM comparator and one hold among the 26 assessed reports. A primary exclusion does not mean exclusion from the secondary comparison.', '',
                   '| Report | Paper | Primary reason |', '| --- | --- | --- |']
        for r in selected:
            listing.append(f"| {r['report_id']} | {title_link(r)} | {escape(r['reason'])} |")
        listing += ['', '[Combined register](All_Reports_Primary_and_Secondary_Decisions.md) - [PRISMA overview](../README.md)', '']
        (OUT / name).write_text('\n'.join(listing), encoding='utf-8')
    assert all(hashlib.sha256((ROOT / p).read_bytes()).hexdigest() == value for p, value in source_hashes.items())
    (ROOT / 'outputs/Prisma/supporting_records/checks/Current_Report_Register_Checks.json').write_text(json.dumps(dict(source_inputs_unchanged=True, arithmetic_checks_passed=True, unique_report_paths_verified=True, **summary), indent=2), encoding='utf-8')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
