"""Update current handoffs after the user closed the candidate queue."""
from pathlib import Path
import json,csv,hashlib
ROOT=Path(__file__).resolve().parents[2];WORK=Path(__file__).resolve().parent
P3=ROOT/'working/phase3_2026-11-26'
p=ROOT/'README.md';s=(WORK/'backup/README.md').read_text(encoding='utf-8')
start=s.index('The Phase 2 review');end=s.index('## Start here')
s=s[:start]+'''**Selection closed on 27 November 2026: 85 reports retained and no candidate decisions left open.** At the user's direction, the 132 previously pending candidates were removed from consideration: 104 reports remain classified as not retrieved, and 28 assessed reports were excluded because eligibility remained unresolved at closure. This is a post hoc selection decision; it does not establish that those 28 fail a particular scientific criterion.

Current membership remains in [Paper_Registry.csv](working/phase2_2026-11-26/Paper_Registry.csv), with exact titles in [Paper_Titles.txt](research-papers/Paper_Titles.txt). Use [the closure log](working/selection_closure_2026-11-27/Closed_Reports.csv), [current screening snapshot](working/selection_closure_2026-11-27/Screening_Register.csv) and [selection summary](working/selection_closure_2026-11-27/selection_summary.json) for current decisions. [Pending_Reports.csv](working/phase2_2026-11-26/Pending_Reports.csv) is now empty apart from its header. Original decisions and reasons remain in the dated Phase 2 records and closure backups.

The selected 85 reports comprise 31 retained original reports and 54 additions. Seven PDFs from the original 38 remain preserved as excluded source material. E8, the prospective/RCT-only restriction, remains withdrawn. Independent eligibility/extraction verification and the independence of related cohorts remain unresolved; closing the queue is not a second clinical review.

**Phase 3 deliverables:** [full taxonomy](Agentic_AI_Clinical/Full_taxonomy.xlsx), [taxonomy by category](Agentic_AI_Clinical/Taxonomy_By_Category.xlsx), [taxonomy trees](03_Taxonomy/Phase3_Taxonomy_Trees.pdf) and [within-paper comparison figures](05_Charts/Phase3_85_Reports/Within_Paper_Comparisons.pdf). The 85-report classifications and scientific results are unchanged. Workbook summaries now show zero open candidate decisions. The original Phase 3 analysis and figures describe extraction awaiting independent verification; [the closure report](working/selection_closure_2026-11-27/CLOSURE_REPORT.txt) records the subsequent selection decision.

Older 38-report workbooks, atlas, PRISMA figure, presentation and manuscript remain historical snapshots. Phase 4 has not started, and the final submission folder is not fully assembled. Published PDF names and content remain unchanged.

'''+s[end:]
s=s.replace('92 preserved source PDFs: 85 included provisionally and 7 original reports now excluded/pending.','92 preserved source PDFs: 85 selected reports and 7 excluded original reports.')
s=s.replace('Current Phase 3 workbooks for the 85 provisional reports.','Current Phase 3 workbooks for the 85 selected reports; independent verification pending.')
s=s.replace('nine were included and one remains pending.','nine were included and one remained pending at Phase 2; the user excluded that last report at the 27 November closure.')
p.write_text(s,encoding='utf-8')
p=ROOT/'research-papers/README.md'
p.write_text('''# Primary research source PDFs

This folder retains 92 source PDFs. The current review selects 85 reports; seven original reports remain here as excluded source material. Published filenames and PDF content are unchanged.

Use [Paper_Registry.csv](../working/phase2_2026-11-26/Paper_Registry.csv) for the selected reports and [Paper_Titles.txt](Paper_Titles.txt) for exact printed titles. [Paper_Index.csv](Paper_Index.csv) identifies every PDF and its current decision. The 27 November [closure log](../working/selection_closure_2026-11-27/Closed_Reports.csv) records the user's removal of all 132 formerly pending candidates: 104 not retrieved and 28 unresolved-eligibility exclusions. No retrieval or candidate-decision queue remains open.

The Phase 3 workbooks in `Agentic_AI_Clinical/` cover the 85 selected reports. Older workbooks named for 38 reports retain their historical scientific extraction, with current closure notes where applicable. Independent verification and linked-cohort checks remain pending. Phase 6 will assemble the submission folder from selected PDFs only; excluded source files must not enter that folder.
''',encoding='utf-8')
p=ROOT/'HANDOFF.md';s=(WORK/'backup/HANDOFF.md').read_text(encoding='utf-8')
s=s.replace('Start with the **Overview** tab in [Full_taxonomy.xlsx](Agentic_AI_Clinical/Full_taxonomy.xlsx). Phases 1 and 2 are complete, and Phase 3 deliverables are ready for the provisional corpus. **Phase 4 has not started.** The current set contains 85 included reports with local PDFs; independent verification and unresolved eligibility decisions still prevent treating it as a settled final selection.',
'''Start with the **Overview** tab in [Full_taxonomy.xlsx](Agentic_AI_Clinical/Full_taxonomy.xlsx). The user closed selection on 27 November 2026: **85 reports retained, zero candidate decisions open**. The 132 former holds are closed as 104 not-retrieved reports and 28 unresolved-eligibility exclusions. Independent verification and linked-cohort checks remain pending. **Phase 4 has not started.**

Current decision source: [selection_summary.json](working/selection_closure_2026-11-27/selection_summary.json) and [Closed_Reports.csv](working/selection_closure_2026-11-27/Closed_Reports.csv). The phase descriptions below retain their historical sequence.''')
s=s.replace('Five of the original 38 reports now fail E3, the agency criterion; two remain pending.','Five of the original 38 reports failed E3, the agency criterion; the user has now excluded the other two formerly pending reports at closure.')
s=s.replace('The folder retains excluded or pending source PDFs rather than deleting them.','The folder retains excluded source PDFs rather than deleting them.')
s=s.replace('| Unresolved records | 132: 104 awaiting verified full text and 28 awaiting eligibility decisions |','| Candidate closure | Zero open; 104 not retrieved and 28 unresolved-eligibility exclusions |')
s=s.replace('| Primary PDF folder | 92 preserved PDFs, including seven original reports now excluded or pending |','| Primary PDF folder | 92 preserved PDFs: 85 selected and seven excluded original reports |')
s=s.replace('[Pending_Reports.csv](working/phase2_2026-11-26/Pending_Reports.csv) | Current membership and unresolved eligibility records |','[Closed_Reports.csv](working/selection_closure_2026-11-27/Closed_Reports.csv) | Current membership and the 132 closed candidates |')
s=s.replace('- Keep 85 as a provisional **report** count. Resolve pending eligibility and independent review before claiming a final number of studies; do not count the 132 pending records as exclusions.','- Keep 85 as a **report** count. The user closed all candidate decisions, but independent review and cohort linkage remain pending. Count 104 as not retrieved and the 28 user-closed assessed candidates as full-text exclusions; do not report 132 scientific full-text exclusions.')
s=s.replace('Keep unresolved decisions visible wherever they prevent a final flow; do not invent search dates, screening activity or quality assessments.','Use the documented closure reasons and keep independent-review limitations visible; do not invent search dates, screening activity or quality assessments.')
s=s.replace('20 full-text exclusions, 85 provisional inclusions and 28 pending full-text decisions.','48 full-text exclusions (20 prior scientific decisions and 28 user-directed closure decisions), 85 inclusions and zero pending full-text decisions.')
s=s.replace('keep the 85-report selection provisional and the 132 unresolved records explicit, and report any decisions needed before finalization.','use the 27 November closure: 85 selected reports, 104 not retrieved, 48 full-text exclusions including 28 user-directed unresolved-eligibility decisions, and zero pending candidates. Keep independent-review and linked-cohort limitations explicit.')
s=s.replace('For verification, run `python working/phase3_2026-11-26/validate_phase3.py` and `python scripts/check_repository.py`.','For verification, run `python working/selection_closure_2026-11-27/validate_closure.py`, `python working/phase3_2026-11-26/validate_phase3.py` and `python scripts/check_repository.py`.')
p.write_text(s,encoding='utf-8')

# Keep regeneration from silently restoring the old 132-record candidate queue.
p=P3/'build_workbooks.mjs';s=p.read_text(encoding='utf-8')
s=s.replace('85 provisional reports. File-page references; source excerpts and SLR interpretations are distinguished.','85 selected reports. Extraction requires independent verification; file-page sources and SLR interpretations are distinguished.')
s=s.replace("'Provisional included reports'","'Selection closed; verification pending'").replace("'Pending records',132","'Open candidate decisions',0").replace("'Date','2026-11-26'","'Date','2026-11-27'")
s=s.replace('85 reports are included provisionally. The 132 unresolved records are outside every denominator.','85 reports retained. User closed 132 candidates: 104 not retrieved and 28 unresolved-eligibility exclusions.')
s=s.replace("'Provisional Include'","'Include'")
s=s.replace('85 provisionally included reports from Phase 2. The 132 pending records are excluded from this extraction and from percentages. Linked reports are retained without claiming independent cohorts.','85 selected reports. On 27 November 2026, the user closed all 132 pending candidates: 104 not retrieved and 28 unresolved-eligibility exclusions. All remain outside taxonomy denominators. Independent verification and cohort linkage checks remain pending.')
s=s.replace('Phase 2 provisional set; no pending report is included.','Selection closed by user; independent verification remains pending.')
p.write_text(s,encoding='utf-8')
p=P3/'finalize_phase3.py';s=p.read_text(encoding='utf-8')
s=s.replace('85 provisionally included reports, all mapped to their unchanged local PDFs and exact\npublished titles. The 132 unresolved records are outside all denominators. Membership\nhas not been finalized. All independent second-review fields remain Pending. Counts',
'85 selected reports, all mapped to their unchanged local PDFs and exact published titles.\nOn 27 November the user closed the 132 prior candidates: 104 not retrieved and 28\nunresolved-eligibility exclusions. No candidate decisions remain open. Independent\nsecond-review fields remain Pending. Counts')
p.write_text(s,encoding='utf-8')
summary=json.loads((WORK/'selection_summary.json').read_text(encoding='utf-8'))
(WORK/'CLOSURE_REPORT.txt').write_text('''REVIEW SELECTION CLOSURE — 27 NOVEMBER 2026

User instruction: drop all non text and the 28.
Interpretation in context: close the 104 records without verified retrieved full text
and the 28 pending decisions after full-text assessment. This does not mean removing
multimodal/image studies; the selected 85 reports and their taxonomy are unchanged.

Current selection: 85 reports; zero open candidates.
104 reports: retrieval closed, retained as Not retrieved in the screening flow.
28 reports: excluded at closure because eligibility remained unresolved (C2).
These are user-directed post hoc decisions. No new scientific failure is asserted.

Reconciled counts: 542 identified; 3 duplicates; 539 titles screened; 277 title exclusions;
262 abstracts screened; 25 abstract exclusions; 237 reports sought; 104 not retrieved;
133 full texts assessed; 48 full-text exclusions (20 prior + 28 user closure); 85 included;
zero pending full-text decisions. 237 = 104 + 133; 133 = 48 + 85.

Closed_Reports.csv retains all 132 prior decision records and their original reasons,
then adds the closure stage, reason, date and user authority. Screening_Register.csv
contains the full 542-record current snapshot alongside historical Phase 2 fields.
Both current Pending_Reports.csv files are header-only. The old Phase 2 summary remains
a dated historical snapshot and points to the current selection summary.

The screening workbook has 28 new full-text exclusion decisions, closure notes for all
132 and recalculated counts. The two taxonomy workbooks show zero open candidates and
85 selected reports. Scientific classifications, frequencies and results are unchanged.
Historical 38-report workbook notes and two retained-source index decisions are updated.
Original filenames, PDF bytes, native workbook formatting and links are preserved.

Independent extraction/eligibility verification and linked-cohort checks remain pending.
The user has closed the selection queue, not performed an independent clinical review.
Phase 4 has not started; the historical PRISMA diagram still needs its Phase 4 update.
The former Phase 2 validator describes the pre-closure snapshot; use validate_closure.py
for the current selection and validate_phase3.py for taxonomy consistency.
''',encoding='utf-8')

# Metadata-only workbook changes must not invalidate the unchanged historical atlas hashes.
p=ROOT/'05_Charts/Visual_Atlas/chart_summary_and_checks.json';d=json.loads(p.read_text(encoding='utf-8'))
for name in d['source_sha256']:d['source_sha256'][name]=hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
d['selection_closure_note']='27 November 2026: current selection is 85 reports, zero open candidates. Historical 38-report atlas data and figures remain unchanged.'
p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

p=ROOT/'Source_Inventory_2026-11-14.csv';old=list(csv.DictReader(p.open(encoding='utf-8-sig')));paths={r['path'] for r in old}
paths.update(p.relative_to(ROOT).as_posix() for p in WORK.glob('*.csv'));paths.update(['working/selection_closure_2026-11-27/selection_summary.json','working/selection_closure_2026-11-27/CLOSURE_REPORT.txt'])
with p.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['path','bytes','sha256']);w.writeheader()
    for path in sorted(paths):q=ROOT/path;w.writerow({'path':path,'bytes':q.stat().st_size,'sha256':hashlib.sha256(q.read_bytes()).hexdigest()})
print('Updated current guides and regeneration metadata; refreshed',len(paths),'source fingerprints.')
