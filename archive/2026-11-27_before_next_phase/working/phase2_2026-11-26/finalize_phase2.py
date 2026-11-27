"""Write the phase handoff and refresh fingerprints after integrity validation."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import json

ROOT=Path(__file__).resolve().parents[2]
WORK=Path(__file__).resolve().parent


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    summary=json.loads((WORK/'phase2_summary.json').read_text(encoding='utf-8'))
    checks=json.loads((WORK/'validation_results.json').read_text(encoding='utf-8'))
    assert checks['included_reports']==summary['selected_reports']
    amendment='''ELIGIBILITY AMENDMENT 26 NOVEMBER 2026

The user approved withdrawing E8 after Phase 1 identified inconsistent application.
This is a post hoc amendment, not a prospectively registered rule.

E8, "not evaluated prospectively or in a randomized trial," is withdrawn. Retrospective,
prospective, randomized, implementation and benchmark evaluations may be eligible.
Study design remains an extraction and evidence-strength characteristic. Removing E8
does not imply that every previously excluded report is eligible or that designs are equivalent.

Remaining rules: English, peer-reviewed primary research within 2023-2026; a clinical-care
or care-facing documentation/decision-support task; an LLM-based agent contribution;
and evaluation. E1 excludes unrelated, administrative-only, research-tool-only and
medical-education tasks. E2 requires an LLM-based proposed system, not just an LLM
comparator. E3 excludes standalone prompting/RAG-only or independent fixed ensembles
without evaluated agent behavior. E4 excludes non-primary reports. E5 excludes a system
without evaluation. Retrieval failure is tracked separately, not as a scientific exclusion.

E7 remains: real clinical data OR participating real doctors/nurses. A simulated setting
may qualify through real source clinical data or actual clinician evaluation. A statement
that clinicians could supervise a future product is not participation. Real hardware alone
does not meet E7. When credentials, data origin or implementation are unclear, keep Pending.

Role-staged, tool-using, planning and agent-collaboration approaches are recorded separately.
Fixed orchestration is not called autonomous planning. Development-stage agency (e.g.
multiagent clinical data synthesis/prompt optimization) is explicitly distinguished from
agency during clinical inference. No new runtime-only eligibility restriction was introduced.

Keep patient education distinct from medical-professional training. Keep care-facing
information retrieval distinct from population research/hypothesis-generation software.
Do not exclude a study merely because a feature or clinical application is rare.

All decisions in this phase are AI-assisted and require an independent reviewer. Report
counts are not independent-study counts until linked publications/cohorts are resolved.
'''
    (WORK/'ELIGIBILITY_AMENDMENT.txt').write_text(amendment,encoding='utf-8')
    report=f'''PHASE 2 REPORT 26 NOVEMBER 2026

Status: available-evidence review and file repairs completed; corpus finalization remains
open because 132 reports have unresolved full-text retrieval or eligibility issues and
independent second review has not occurred. Phase 3 has not started.

Work performed
The original 542 search records and original search date were retained. This was a
reassessment of the existing collection, not a new literature search. PubMed article-level
metadata were retrieved for all 339 existing PubMed records. DOI registration metadata
were obtained for 23 review entries; remaining bibliographic fields use inspected PDFs
and explicitly identified primary sources. No DOI was invented where unavailable.

103 primary-report PDFs and all 27 collected review PDFs were opened/text-inspected.
Exact headline typography was extracted from the PDF itself and manually delimited where
it ran into authors or where text extraction omitted spaces. R09's old title omitted
"and Integrative Conceptual Framework"; that subtitle is now restored. Review types,
preprint versions (R06/R23) and primary contributions remain distinct. R09's DOI remains
unverified/not supplied; its journal article URL and printed bibliographic details are recorded.

The E8 reassessment is complete for all 33 records: 20 Include, 6 Exclude for other reasons,
7 Pending. The replacement exclusions are individually justified in E8_Reassessment.csv.
E7 decisions were also revisited: 25 Include, 17 Exclude under applicable scope/design rules,
61 Pending. Missing source information was not treated as proof that real data or clinicians
were absent. Unchanged prior title/other exclusions are not represented as independently
rechecked; 297 records retain earlier decisions, including duplicates.

The resulting release list has 85 provisionally included research reports, all with PDFs:
83 PubMed and 2 IEEE records; 58 from 2026, 21 from 2025 and 6 from 2024. These are reports,
not a verified count of independent studies. Of the original 38: 31 remain included;
P27, P32, P34, P40 and P42 are excluded under E3; P39 and P44 are pending implementation
verification. Excluded/pending originals remain preserved as source files.

54 selected archive PDFs were copied into research-papers using identical existing
filenames and identical bytes. There are now 92 source PDFs in that folder, including
the seven original reports no longer included. Paper_Titles.txt contains exactly the
85 included titles, one per line. Paper_Registry.csv is authoritative for membership;
Paper_Index.csv covers all retained source PDFs and states each decision. IEEE document
identifiers are not mislabeled as PMIDs. Original P IDs and gaps are retained; new IDs start
at P46, including reserved IDs for reviewed local candidates.

Source review cards record objective, clinical task, contribution, agent approach, dataset/
evaluation evidence, metric names, author-reported findings, limitations, research-question
relevance and shared-task groups. Source extracts are labeled and are not newly performed
experiments or an independent verified extraction. Comparable task groups include clinical
documentation/extraction, diagnosis, treatment support, radiotherapy planning, clinical
communication, risk prediction, medication safety, clinical information retrieval and quality
assurance. No cross-study performance ranking or pooled score was created in Phase 2.

Revised screening ledger (provisional, report-level)
Identified 542; duplicates 3; title screened 539; title excluded 277; abstracts screened 262;
abstract excluded 25; reports sought 237; not retrieved 104; full texts assessed 133;
full-text excluded 20; included 85; pending full-text decisions 28. Therefore 133 = 20 + 85 + 28.
The old PRISMA PDF is a historical 38-report snapshot; Phase 4 must reconcile/report the
amended flow. The 104 unavailable reports include reopened E7 candidates, so this number
must not be interpreted as a failed retrieval of 33 additional previously available papers.

Retrieval and limits
The archive supplied PDF candidates for 23/33 E8 reports and 10/71 previously unretrieved
reports. Nine of those ten are included; one is pending architecture verification. Public
NCBI/Europe PMC retrieval produced 27 article-identity-checked JATS full texts across the
reassessment candidates, but no new publisher PDF. JATS is explicitly recorded as full text,
not as a PDF. PubMed/PMC browser challenges, absent OA packages, publisher 202/403 responses
and unavailable PMCID locations remain logged. No paywall, login or CAPTCHA was bypassed.
For 132 pending records, 104 need available full text and 28 have full-text decisions held
for source, agency, clinical-participant, scope or PDF verification. Nothing pending is included.

Duplicate and linked-publication handling
No selected duplicate DOI, exact normalized title or identical PDF bytes was found.
Related systems with different reports were not deduplicated by product name alone.
PlanningCopilot and its portability report may share the same 62-patient cohort; their
independence must be adjudicated before calling 85 reports 85 studies. The INSPIRE development
report and RCT are linked research on a system, not automatically duplicate publications.

Taxonomy decisions for later phases
The original 14 dimensions and separate five-dimension proposal were preserved. No sparse
dimension was removed solely for low frequency. D10-D14 may still be scientifically useful,
but their old 0/0/1/0/0 counts apply only to the historical 38-report extraction and cannot
support novelty/absence claims for the revised corpus. P24 changes model capability along
with architecture, so its provider-diversity interpretation needs checking. The expanded
literature supports examining agency location (development versus clinical inference),
selective autonomy/calibration, clinical memory and workflow integration. These are proposals
for Phase 3, not adopted taxonomy changes or verified frequency findings.

Files and source preservation
The six existing workbooks received targeted link, title, eligibility-note and screening
updates. All 331 broken local links were repaired; 54 new selected-report links were added
in Screening, making {checks['local_hyperlinks']} verified local hyperlinks. P31's erroneous underscore path
was corrected in the index without renaming its PDF. Sheet names, native styles, panes,
merges, filters, validation and unrelated ZIP parts/cells were preserved. Screening formulas
were recalculated with the artifact tool and their saved values agree with independent
Python counts. An exact retrieval-status COUNTIF avoids the renderer's wildcard-count issue.

All 65 starting paper PDF filenames and SHA-256 hashes are unchanged. All copied PDFs match
their archived sources. Original modified documents/workbooks/indexes are in backup/ with
baseline.json. The source inventory was updated only after integrity checks; the atlas
metadata clearly labels its preserved 38-report snapshot. No manuscript, scientific taxonomy
classification, chart, presentation or PRISMA figure was rewritten, and no final submission
folder was assembled. Native Excel execution was not performed. The changed summary was
rendered and visually inspected; unrelated sheets retained their original layout.

Submission requirements confirmed
Later final organization must use Agentic_AI_Clinical/Research_papers/Paper_Titles.txt,
Full_taxonomy.xlsx, Taxonomy_By_Category.xlsx, Prisma.pdf (or Prisma.docx), paper/SLRs/ and
paper/paper.docx. Existing PDF basenames must be preserved, even when titles differ.
Backups, registries, scripts and working evidence must stay outside that submission folder.
The taxonomy workbooks belong to Phase 3, PRISMA reconciliation to Phase 4, manuscript drafting
to Phase 5 and final organization/completion reporting to Phase 6. No empty templates were made.

Outstanding work
Resolve Pending_Reports.csv, obtain necessary PDFs/supplements, independently check eligibility,
resolve linked cohorts, and only then establish the final corpus. Reuse the existing extraction
and the new review cards in Phase 3; do not treat the 38-report charts/manuscript as updated
results. Update later-phase outputs only when the user requests that phase.
'''
    (WORK/'PHASE2_REPORT.txt').write_text(report,encoding='utf-8')
    atlas=ROOT/'05_Charts/Visual_Atlas/chart_summary_and_checks.json'
    data=json.loads(atlas.read_text(encoding='utf-8'))
    for name in data['source_sha256']:
        data['source_sha256'][name]=digest(ROOT/name)
    data['cohort_status']='Historical 38-report snapshot; not current Phase 2 membership'
    data['phase2_note']='26 Nov 2026: link/title metadata repaired; source hashes refreshed; chart numbers and images not regenerated. Current provisional membership is in working/phase2_2026-11-26/Paper_Registry.csv.'
    atlas.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    initial=list(csv.DictReader((WORK/'backup/Source_Inventory_2026-11-14.csv').open(encoding='utf-8-sig')))
    replacements=json.loads((WORK/'workbook_patches.json').read_text(encoding='utf-8'))['filename_replacements']
    paths=set()
    for record in initial:
        path=record['path']
        for old,new in replacements.items():
            if Path(path).name==old:path=str(Path(path).parent/new).replace('\\','/')
        assert (ROOT/path).is_file(),path
        paths.add(path)
    paths.update(p.relative_to(ROOT).as_posix() for p in (ROOT/'research-papers').glob('*.pdf'))
    paths.add('research-papers/Paper_Titles.txt')
    paths.update(p.relative_to(ROOT).as_posix() for p in WORK.glob('*.csv'))
    paths.update(p.relative_to(ROOT).as_posix() for p in WORK.glob('*.txt'))
    with (ROOT/'Source_Inventory_2026-11-14.csv').open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=['path','bytes','sha256']);writer.writeheader()
        for path in sorted(paths):writer.writerow({'path':path,'bytes':(ROOT/path).stat().st_size,'sha256':digest(ROOT/path)})
    print('Phase report written; source fingerprints refreshed for',len(paths),'files')


if __name__=='__main__':main()
