"""Attach native source links/axis limits and write the Phase 3 analytical handoff."""
import json,csv,re,hashlib,shutil
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from urllib.parse import quote
import xml.etree.ElementTree as ET
from inspect_evidence import ROOT,WORK
DATA=json.loads((WORK/'analysis.json').read_text(encoding='utf-8'));R=DATA['records']
NS='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
REL='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG='http://schemas.openxmlformats.org/package/2006/relationships'
CHART='http://schemas.openxmlformats.org/drawingml/2006/chart'
ET.register_namespace('',NS);ET.register_namespace('r',REL);ET.register_namespace('c',CHART)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def xlcol(n):
    s=''
    while n:n,r=divmod(n-1,26);s=chr(65+r)+s
    return s
def patch_book(file):
    with ZipFile(file) as z: parts={n:z.read(n) for n in z.namelist()}
    wb=ET.fromstring(parts['xl/workbook.xml'])
    rels=ET.fromstring(parts['xl/_rels/workbook.xml.rels'])
    mapping={v.attrib['Id']:v.attrib['Target'].lstrip('/') for v in rels}
    for sheet in wb.find(f'{{{NS}}}sheets'):
        name=sheet.attrib['name'];target=mapping[sheet.attrib[f'{{{REL}}}id']]
        if not target.startswith('xl/'):target='xl/'+target
        wanted={}
        if name=='Registry': wanted={f'K{i+6}':'../'+r['pdf_path'] for i,r in enumerate(R)}
        elif name=='Full taxonomy':wanted={f'{xlcol(i+6)}5':'../'+r['pdf_path'] for i,r in enumerate(R)}
        elif re.match(r'^D\d+ ',name):wanted={f'A{i+23}':'../'+r['pdf_path'] for i,r in enumerate(R)}
        if not wanted:continue
        doc=ET.fromstring(parts[target]);links=doc.find(f'{{{NS}}}hyperlinks')
        if links is None:
            links=ET.Element(f'{{{NS}}}hyperlinks')
            # OOXML hyperlinks follow conditionalFormatting/dataValidations and precede print/drawing elements.
            later={'printOptions','pageMargins','pageSetup','headerFooter','rowBreaks','colBreaks','customProperties','cellWatches','ignoredErrors','smartTags','drawing','legacyDrawing','legacyDrawingHF','picture','oleObjects','controls','webPublishItems','tableParts','extLst'}
            index=next((i for i,e in enumerate(doc) if e.tag.rsplit('}',1)[-1] in later),len(doc));doc.insert(index,links)
        relpath=str(Path(target).parent/'_rels'/(Path(target).name+'.rels')).replace('\\','/')
        sr=ET.fromstring(parts[relpath]) if relpath in parts else ET.Element(f'{{{PKG}}}Relationships')
        for cell,path in wanted.items():
            existing=links.find(f"{{{NS}}}hyperlink[@ref='{cell}']")
            if existing is not None: links.remove(existing)
            rid='phase3_'+cell
            old=sr.find(f"{{{PKG}}}Relationship[@Id='{rid}']")
            if old is not None:sr.remove(old)
            ET.SubElement(sr,f'{{{PKG}}}Relationship',{'Id':rid,'Type':REL+'/hyperlink','Target':quote(path,safe='/:'),'TargetMode':'External'})
            ET.SubElement(links,f'{{{NS}}}hyperlink',{'ref':cell,f'{{{REL}}}id':rid})
        parts[target]=ET.tostring(doc,encoding='utf-8',xml_declaration=True)
        parts[relpath]=ET.tostring(sr,encoding='utf-8',xml_declaration=True)
    for key,blob in list(parts.items()):
        if not re.match(r'xl/(?:drawings/)?charts/chart\d+\.xml$',key):continue
        doc=ET.fromstring(blob)
        for ax in doc.findall(f'.//{{{CHART}}}valAx'):
            scaling=ax.find(f'{{{CHART}}}scaling')
            if scaling is None:scaling=ET.SubElement(ax,f'{{{CHART}}}scaling')
            mn=scaling.find(f'{{{CHART}}}min')
            if mn is None:mn=ET.SubElement(scaling,f'{{{CHART}}}min')
            mn.set('val','0')
        parts[key]=ET.tostring(doc,encoding='utf-8',xml_declaration=True)
    tmp=file.with_suffix('.tmp.xlsx')
    with ZipFile(tmp,'w',ZIP_DEFLATED) as z:
        for name,value in parts.items():z.writestr(name,value)
    tmp.replace(file)
for file in (ROOT/'Agentic_AI_Clinical').glob('*.xlsx'):patch_book(file)
for p in (ROOT/'Agentic_AI_Clinical').glob('*.inspect.ndjson'):shutil.move(str(p),str(WORK/p.name))

stage='\n'.join(f'  {k}: {v}/85 ({100*v/85:.1f}%)' for k,v in DATA['agency_stage_counts'].items())
access='\n'.join(f'  {k}: {v}/85 ({100*v/85:.1f}%)' for k,v in DATA['access_counts'].items())
design='\n'.join(f'  {k}: {v}/85 ({100*v/85:.1f}%)' for k,v in DATA['counts']['D5'].items())
common={name:[r['paper_id'] for r in R if re.search(pattern,r['dataset_names'],re.I)] for name,pattern in [('MIMIC-IV',r'MIMIC-IV'),('MIMIC-III',r'MIMIC-III'),('eICU',r'eICU'),('MIMIC-CXR / Diff-VQA',r'MIMIC-CXR|MIMIC-Diff'),('MedQA',r'MedQA'),('ClinicalTrials.gov',r'ClinicalTrials.gov')]}
report=f'''PHASE 3 — EXTRACTION, TAXONOMY AND COMPARATIVE ANALYSIS
26 November 2026

Scope and status
85 selected reports, all mapped to their unchanged local PDFs and exact published titles.
On 27 November the user closed the 132 prior candidates: 104 not retrieved and 28
unresolved-eligibility exclusions. No candidate decisions remain open. Independent
second-review fields remain Pending. Counts
refer to reports, not independent studies, patients, episodes or outputs.

Delivered
Agentic_AI_Clinical/Full_taxonomy.xlsx: professor-style paper-column extraction matrix,
registry, detailed dataset/model tables, report-level benchmarks, eleven task-group
comparisons, four within-paper charts, definitions and extraction rules.
Agentic_AI_Clinical/Taxonomy_By_Category.xlsx: fourteen dimension sheets, source details,
formula frequencies and percentages, access summary, filters, frozen identifiers and
native editable charts. Both workbooks are generated from the same extraction.
03_Taxonomy/Phase3_Taxonomy_Trees.pdf: one general and fourteen individual dimension trees.
05_Charts/Phase3_85_Reports/Within_Paper_Comparisons.pdf: four standalone figures, with
editable SVG and PNG exports. Scripts, evidence ledger and backups remain in working/.

Reference and reuse
The professor's original XLSX and five-page PDF export were opened. The adapted full
matrix preserves paper columns, grouped dimension rows, extraction instructions,
review status, color sections and frozen identifiers. Unrelated content and arbitrary
reviewer assignments were not copied. Historical extraction for the 31 retained original
reports was reused and checked against relevant source pages. Fifty-four added reports
have new source-linked extraction. An evidence ledger contains 1,991 page-addressed
passages to aid verification; these are source passages, not 1,991 independent findings.

Taxonomy decisions
The fourteen existing dimensions are retained. D5 now explicitly distinguishes fixed
role sequences, dynamic coordination, single agents, hybrid symbolic control and
incompletely reported architecture. Agency stage is recorded separately:
{stage}

Architecture primary categories:
{design}

The five separate proposals were incorporated as subfeatures where relevant:
personalization (D1/D3/D5), calibration (D8/D9), drift (D7/D9), counterfactual reasoning
(D5/D8), and longitudinal-memory reliability (D5/D10). Their existence was not assumed
from an agent label, and no unsupported five-dimension replacement was adopted.

The original D10 zero count is not carried forward. P13 quantifies negation and temporal
errors; P43 quantifies temporal-anchor/timestamp errors. P107 supplies qualitative
negation/temporal error examples and P106 illustrative assertion-preservation examples.
P26/P45 describe mechanisms and P64/P74 discuss limitations; these are separate evidence
levels. D10 therefore has two quantitative analyses, two qualitative/example reports,
two mechanism descriptions and two limitation discussions. Seventy-seven reports have
no qualifying separate D10 information established in this extraction.

D11 and D14 have no qualifying paired error partition or evaluator-context explanation
established here. This is a reporting/extraction finding, not proof that no such work
exists. D12 records mixed-provider designs but does not identify a controlled diversity-only
effect: P24 changes capability and architecture together. Seven reports have D13 grading,
matching, judge or reference-adjudication comparisons. No novelty claim follows from these
provisional counts; comparison with related reviews and independent checking remain needed.

Dataset access (evaluation-data access, not code access)
{access}

Open data and credentialed data are not merged. Mixed access includes studies combining
released benchmarks with restricted patient data. Sharing terms not established in the
supplied paper remain Not Reported. A public code repository does not make an institutional
cohort public. Source populations, test subsets, patient-trial pairs, cases, notes, questions,
fields, repeated runs and expert ratings remain separate units; there is no pooled patient N.

Repeated named resources in the recorded dataset field:
'''+ '\n'.join(f'  {name}: {len(ids)} reports — {", ".join(ids)}' for name,ids in common.items())+'''
These are explicit-name counts in the structured extraction, not a claim that other
papers never used those resources. Benchmark derivatives, versions, cohort definitions,
sample splits and labels differ. Sharing MIMIC does not establish a compatible benchmark
or a duplicate publication. PlanningCopilot P52/P53 likely shares the 62-patient cohort
and date window; differing volume summaries and report aims prevent assuming complete
identity. Do not treat these reports as independent patient replications.

Dataset size, diversity and evaluation setting
P8's one-case evaluation has thirty raters, not thirty patients. P6 has 469 retained
question pairs in 100 patients, not 469 independent patients. P74 shows why controlled
synthetic validation can overstate readiness: synthetic accuracy and real-report recall
are both reported, but they are different metrics and their difference is not a pure
estimate of distribution shift. P82's balanced refinement and natural-prevalence validation
sets differ in sampling and case mix; the sensitivity change cannot be attributed solely
to prevalence. External cohorts in P12/P17/P31 and independent benchmarks in P50 broaden
testing but do not establish prospective benefit. Credentialing, private access and
incomplete split reporting constrain replication. Small, curated and case-enriched
benchmarks can obscure failures in uncommon presentations or ordinary clinical prevalence.

Model and architecture analysis
Each report has a named configuration, input/output description, adaptation and source
passages for control, memory, tools, collaboration, oversight, privacy and compute where
reported. Explicit author selection reasons are separate from SLR interpretation. Examples:
P6/P17/P95 prioritize local governance; P20 selects long-context reasoning; P31 separates
fast control models from a reasoning model; P64 balances discriminator cost; P72 seeks
cross-provider diversity but does not isolate its effect; P110 chooses a model for the
specific Change Talk subtask rather than for every psychotherapy endpoint.

AI is the broad task-performing category; ML learns from data; deep learning uses
multilayer representations. Generative AI produces content, and LLMs generate/evaluate
language-conditioned outputs. A prompted standalone LLM does not itself establish agent
control. In this corpus, agent workflows add tool invocation, task/role interaction,
state or adaptive control. Conventional predictors can be tools within an agentic system.
Fixed role decomposition is retained under the approved scope while coded separately from
dynamic control. Development agents in P29/P82 do not make the deployed predictor an
autonomous clinical team. Retrieval of past cases is not proof of dependable longitudinal
memory, and deployment behind a firewall is not proof of complete privacy/security.

Comparative conclusions and research questions
RQ1: The corpus spans eleven primary task groups. Clinical text predominates, with
imaging, structured data, voice, phenotypes/genetics and biological tables in specific
systems. Patient-facing dialogue, executable plans, risk predictions and draft reports
have different users and failure consequences. Multiple tasks can exist within a report;
the primary-category count is a readable summary, not an exhaustive list of its uses.

RQ2: Fixed role-staged teams are common, alongside dynamic orchestration, single
tool-using agents and explicit symbolic constraints. Tool-based arithmetic, executable
queries and TPS optimization are appropriate mechanisms for tasks with deterministic
operations. Clinical interpretation still depends on context and tool correctness.
Human review is evaluated or discussed in many systems but is not automatically a tested
safety intervention. Selective autonomy in P50 exposes an accuracy-coverage trade-off;
it does not establish safe autonomous clinical deployment.

RQ3: Architecture benefit is conditional. P6's primary agent improves expert concordance
over full context, but not significantly over skill-RAG overall. P11 finds no significant
MDT-only gain under matched configurations. P13's three-stage clinical F1 decreases;
P37's real-patient randomized integrated reporting does not significantly outperform
physician-only reporting. P89 favors a standalone reasoning judge over tested agent teams.
P99's task-specific calculation tools substantially reduce errors. P56's planning gains
are concentrated in IMRT, with no significant VMAT difference. These findings support
task-specific designs and matched ablations, not a universal multi-agent advantage.

RQ4: Main gaps concern independent verification, source and split transparency,
compatible benchmarks, clinical assertion preservation, paired human-AI error analysis,
isolated provider-diversity effects, evaluator-context effects, prospective safety,
coverage/deferral calibration and replicable resource reporting. No incompatible metrics
are combined into a score. Across-report comparisons remain qualitative. No new model
experiments were performed within this project.

Reporting issues retained
P43: 409 charts screened and 300 retained resolves the original sample query; p. 8 still
mentions reviewed 144 charts without clear reconciliation. Actual tested model: GPT-5.4-mini.
P13: lower Table 2 CheXpert-F1 conflicts with adjacent McNemar superiority prose.
P60: 170/170 draft completion includes fallback; it is not 170 flawless quantitative workflows.
P72: one incorrect answer is inadequate to establish meaningful confidence calibration.
P93: split described as 8/2/2 is preserved rather than silently rewritten.
P98: expected-statement completeness differs from clinical-conclusion accuracy.
P99: named dataset suffixes and stated total annotated responses do not reconcile by simple addition.
P110: abstract 89%/85% versus conclusion 88%/86% retained with source locations.

Verification and limits
Formula caches and synchronized categories are checked independently against the source
extraction; the category workbook also undergoes an input-change/recalculation/restore
test. PDFs and workbook views are rendered for visual review. Original PDF names and
SHA-256 hashes are checked. Native source hyperlinks and zero-baseline chart axes are
attached through targeted OOXML metadata because the authoring API did not expose these
operations in the supplied documentation. Native Microsoft Excel execution is not claimed.
The current output is a provisional, AI-assisted extraction. Source excerpts are not a
substitute for independent clinical appraisal; details absent from supplied PDFs are not
invented. Selection or extraction corrections must propagate through both workbooks.

Boundary and next phase
Phase 4 (PRISMA/methodology) has not started. Old 38-report workbooks, atlas, PRISMA figure,
presentation and manuscript remain historical. Only the new Phase 3 outputs use 85.
The final root currently contains the two requested workbooks; final paper/PDF packaging
belongs to the later organization phase. Local links currently target ../research-papers/
and must be updated when the final Research_papers folder is assembled.
'''
(WORK/'PHASE3_ANALYSIS.txt').write_text(report,encoding='utf-8')
print('Attached source hyperlinks and zero-baseline chart metadata; wrote analytical handoff.')
