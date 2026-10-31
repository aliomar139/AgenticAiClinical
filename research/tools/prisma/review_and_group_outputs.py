"""Review the current output package and publish a thematic browsing index.

Run --prepare before regenerating affected figures/PDF; run without arguments
afterward to validate source tables and refresh grouped browsing copies.
"""
from pathlib import Path
import collections, csv, hashlib, json, re, shutil, sys, os
import openpyxl

ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'outputs/current_visuals_and_prisma'
TOOLS=Path(__file__).parent
WB=ROOT/'outputs/doctor_format_v2/Clinical_AI_Doctor_Format_Yes_No_v2.xlsx'

def load():
    w=openpyxl.load_workbook(WB,data_only=True)
    return w['Primary study values'],w['Review values']

def prepare():
    s,_=load()
    fixes={'R0092':('Gorenshtein',2025,'AI-Based EMG Reporting: A Randomized Controlled Trial'), 'R0138':('Tanno',2024,'Collaboration between clinicians and vision-language models in radiology report generation')}
    p=ROOT/'papers/Paper_Library_Catalogue.json';cat=json.loads(p.read_text(encoding='utf8'))
    def visit(x):
        if isinstance(x,dict):
            rid=Path(str(x.get('pdf',''))).name.split('_')[0]
            if rid in fixes:x['author'],x['year'],x['title']=fixes[rid]
            for v in x.values():visit(v)
        elif isinstance(x,list):
            for v in x:visit(v)
    visit(cat);p.write_text(json.dumps(cat,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    replacements={
        'Primary agentic systems display exponential growth: 0 reports in 2023, 9 in 2024, 21 in 2025, and 70 in 2026 (accounting for 70% of primary evidence). Secondary clinical LLM applications show steady earlier presence: 2 in 2023, 7 in 2024, 8 in 2025, and 13 in 2026. The 2026 surge reflects rapid emergence of multi-agent orchestration frameworks, early-access preprints, and 2026 peer-reviewed proceedings.':'The collected primary reports number 0, 9, 22 and 69 in 2023, 2024, 2025 and 2026; secondary reports number 2, 8, 8 and 12. These counts describe the selected sample, not the growth rate of the entire research field. Tanno uses its first online publication year, 2024 (issue year 2025).',
        'Crucially, all 23 systematic reviews show 0% mapped coverage for these targeted comparisons, validating them as legitimate synthesis gaps in the clinical AI literature.':'The retained mappings contain 0/23 Yes values for each addition. This identifies candidate synthesis questions; it does not establish absence from all reviews or complete novelty.',
        'confirming their status as unfilled research opportunities in the literature':'supporting candidate synthesis questions that need a dedicated prior-review check',
        'confirming them as legitimate synthesis gaps in the clinical AI literature':'indicating unmapped comparisons in this retained evidence register; complete novelty remains unestablished',
        'clinical outcomes are virtually absent':'clinical outcomes have limited reporting in this grouped extraction',
        'Most systems remain unobserved in routine clinical practice.':'This group has limited documented coverage; NR does not establish lack of routine use.',
        'Clinician cognitive load, moral injury, and interface usability are seldom measured.':'The grouped result does not identify which individual user or wellbeing outcomes were measured.',
        'Algorithmic bias across race, gender, age, or socioeconomic strata is rarely evaluated.':'The grouped extraction does not establish which demographic comparisons were evaluated.',
        'diagnostic accuracy dropped from':'reported score differed between grading protocols:',
        'under exact protocol':'under the original grading protocol',
        'under the original grading rubric to 30%':'40% under the original grading rubric versus 30%',
        '40% under the original grading rubric to 30%':'40% under the original grading rubric versus 30%',
        'absent as standalone synthesis dimensions in existing systematic reviews':'not mapped as standalone comparisons in the retained review evidence',
        'All 23 systematic reviews and meta-analyses (2023–2026) report **0% mapped coverage (0/23)**':'The retained evidence register has **0/23 mapped Yes values** for each addition',
        'Zero of the 23 systematic reviews (2023–2026) synthesize these targeted comparisons':'The retained mappings contain zero Yes values across the 23 reviews for these targeted comparisons',
    }
    # Keep source generators consistent with the corrected deliverable wording.
    targets=[TOOLS/'generate_current_visuals_and_prisma.py',TOOLS/'build_complete_pdf.py',TOOLS/'create_markdown_deliverables.py',OUT/'Results_Summary.md',OUT/'Figure_Captions.md']
    for p in targets:
        text=p.read_text(encoding='utf8')
        for old,new in replacements.items():text=text.replace(old,new)
        text=text.replace('"Item": "Scopus database search", "Count": 0','"Item": "Scopus database search", "Count": "Not run"')
        text=text.replace('| Scopus search results | 0 |','| Scopus search results | Not run |')
        text=text.replace('70% of primary reports in 2026','69% of primary reports in 2026')
        text=text.replace('the 31 October 2026 relevance audit reconciliation.', 'the 31 October 2026 relevance audit reconciliation.')
        if p.name=='build_complete_pdf.py':
            text=re.sub(r'Paragraph\("[^"\n]*<b>0/23 reviews</b>[^"\n]*", tbl_cell_style\)', 'Paragraph("0/23 Yes values in retained review mappings. Broader concepts may be covered; complete novelty is not established.", tbl_cell_style)', text)
            # Replace manually typed representative lists with source-linked examples.
            text=text.replace('    t_topics = Table(topic_summary_data,', '''    verified = json.loads((OUT_DIR / "source_tables/Topic_Representatives_Verified.json").read_text(encoding="utf8"))
    topic_summary_data = [topic_summary_data[0]] + [[Paragraph(x["topic"], tbl_cell_bold), Paragraph(f'{x["primary"]} / {x["secondary"]} / <b>{x["total"]}</b>', tbl_cell_style), Paragraph(x["tasks"], tbl_cell_style), Paragraph("<br/>".join(x["pdf_examples"]), tbl_cell_style)] for x in verified]
    t_topics = Table(topic_summary_data,''')
        p.write_text(text,encoding='utf8')
    # Exact year statements replace speculative narrative in the results summary.
    p=OUT/'Results_Summary.md';text=p.read_text(encoding='utf8')
    a=text.index('## 2.');b=text.index('\n---',a)
    years=[]
    for year in [2023,2024,2025,2026]:
        ct=collections.Counter(s.cell(5,c).value for c in range(6,136) if s.cell(6,c).value==year)
        years.append(f'- **{year}:** {sum(ct.values())} reports; {ct["Primary"]} primary and {ct["Secondary"]} secondary.')
    text=text[:a]+'## 2. Publication years in the selected cohort\n\n'+'\n'.join(years)+'\n\nThese are descriptive counts of selected reports, not an estimate of field-wide growth. R0092 is Gorenshtein 2025. R0138 is Tanno, first published online in 2024 and assigned to a 2025 journal issue; the chart follows the first-publication year.\n'+text[b:]
    text=text.replace('Severe Implementation Sparsity','Limited Reporting').replace('A stark contrast exists between laboratory output accuracy and real-world clinical translation:','Coverage differs across the grouped reporting fields:')
    p.write_text(text,encoding='utf8')
    # Preserve the empirically supported comparisons without prescriptive claims.
    gaps=[
        ('AD01','Clinical meaning preservation','R0140: 12/27 paired discharge reports had chronology discrepancies (44%); qualitative examples in R0121 and R0122.','Small samples and differing qualifier definitions.','Which clinical qualifiers survive transformation into generated documentation?'),
        ('AD02','Human-AI error complementarity','R0138: among cases with a clinically significant error, 72.7% in MIMIC-CXR and 59.7% in IND1 had errors in only one report source.','Conditional denominator; non-overlap does not prove that combined review improves care.','Which errors are human-only, AI-only or shared on matched cases?'),
        ('AD03','Model-provider diversity','R0115: mixed-provider Recall@1 40%, best single-provider teams 35%, on 40 MME cases.','Small case set; model capability and configuration can confound vendor comparisons.','Does provider diversity change performance under matched configurations?'),
        ('AD04','Scoring-method dependence','R0115: the same mixed-provider outputs scored 40% under the original grading protocol and 30% under BioLORD; rank advantage remained.','Different grading, not a deterioration of the model.','Does a comparative advantage persist under different grading protocols?'),
        ('AD05','Evaluator-context dependence','R0138: India-based and US-based raters reached opposite comparative error patterns on IND1.','Two evaluator cohorts; context alone is not established as the cause.','How do evaluator groups judge the same output pool?')]
    rows=['# Candidate research gaps and extracted examples','','All five additions have 0/23 mapped Yes values in the retained review register. This is a limitation of the current mappings, not proof that reviews omit the concepts or that these questions are entirely novel.','','| Addition | Extracted example | Limitation | Candidate synthesis question |','| --- | --- | --- | --- |']
    rows += ['| '+' | '.join([code+' '+name,finding,limit,q])+' |' for code,name,finding,limit,q in gaps]
    rows += ['','Source passages and denominators: [Five comparison features evidence](../../research/Five_Comparison_Features_Evidence.md). Examples have not undergone a fresh independent extraction check during this output review.']
    (OUT/'Research_Gap_Table.md').write_text('\n'.join(rows)+'\n',encoding='utf8')
    # Representatives must belong to the named topic, with actual source titles.
    detail=openpyxl.load_workbook(ROOT/'outputs/feature_extraction/Clinical_AI_Feature_Extraction_Form.xlsx',data_only=True)['Extraction']
    rows=[];md=['# Verified topic summary','','Representative titles and author names follow each linked source; every example belongs to its displayed topic.','','| Topic | Primary | Secondary | Total | Representative reports |','| --- | ---: | ---: | ---: | --- |']
    for topic in dict.fromkeys(s.cell(4,c).value for c in range(6,136)):
        cols=[c for c in range(6,136) if s.cell(4,c).value==topic];primary=[c for c in cols if s.cell(5,c).value=='Primary'];secondary=[c for c in cols if s.cell(5,c).value=='Secondary'];chosen=primary[:1]+secondary[:1]
        if len(chosen)<2:chosen=cols[:2]
        citations=[];pdf=[]
        for c in chosen:
            rid=s.cell(1,c).value;source=s.cell(2,c).value;author=Path(source).name.split('_')[1];year=s.cell(6,c).value;title=str(detail.cell(7,c).value).split(';')[0].replace('\ufffd','-')
            citations.append(f'[{rid}: {author} ({year}), {title}](../../{source})')
            short=title if len(title)<75 else title[:72].rsplit(' ',1)[0]+'...'
            pdf.append(f'<b>{rid}</b> {author} ({year}): {short}')
        tasks=collections.Counter(task.strip() for c in cols for task in str(s.cell(12,c).value).split(';') if 'NR' not in task)
        rows.append(dict(topic=topic,primary=len(primary),secondary=len(secondary),total=len(cols),tasks='; '.join(t for t,_ in tasks.most_common(2)),pdf_examples=pdf))
        md.append(f'| {topic} | {len(primary)} | {len(secondary)} | {len(cols)} | '+ '<br/>'.join(citations)+' |')
    (OUT/'source_tables/Topic_Representatives_Verified.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
    (OUT/'Topic_Summary_Table.md').write_text('\n'.join(md)+'\n',encoding='utf8')
    print('Prepared source corrections, cautious interpretations and verified topic representatives.')

def group():
    s,v=load();tables=OUT/'source_tables';checks=0
    def read(n):return json.loads((tables/(n+'.json')).read_text(encoding='utf8'))
    rows={s.cell(r,2).value:r for r in range(19,65)}
    for x in read('Table1_Reports_by_Topic'):
        cols=[c for c in range(6,136) if s.cell(4,c).value==x['topic']]
        assert len(cols)==x['total_reports']
        for g,k in [('Primary','primary_reports'),('Secondary','secondary_reports')]:assert sum(s.cell(5,c).value==g for c in cols)==x[k]
        checks+=1
    for x in read('Table2_Publication_Years'):
        for g,k in [('Primary','primary_reports'),('Secondary','secondary_reports')]:assert sum(s.cell(5,c).value==g and s.cell(6,c).value==x['year'] for c in range(6,136))==x[k]
        checks+=1
    for x in read('Table3_Coverage_46_Comparison_Groups'):
        row=rows[x['feature']];ct=collections.Counter(s.cell(row,c).value for c in range(6,136))
        for code,k in [('Yes','yes_all'),('No','no_all'),('NR','nr_all'),('Unclear','unclear_all'),('N/A','na_all')]:assert ct[code]==x[k]
        assert x['applicable_denominator']==130-ct['N/A'];assert x['pct_yes_all']==round(ct['Yes']/130*100,2)
        assert x['yes_reviews_benchmark']==sum(v.cell(row,c).value=='Yes' for c in range(6,29));checks+=1
    for x in read('Table4_Topic_Feature_Heatmap_Matrix'):
        for topic in {s.cell(4,c).value for c in range(6,136)}:
            cols=[c for c in range(6,136) if s.cell(4,c).value==topic];n=sum(s.cell(rows[x['feature']],c).value=='Yes' for c in cols)
            assert x[topic+'_count']==f'{n}/{len(cols)}';assert x[topic]==round(n/len(cols)*100,2)
        checks+=1
    for n in ['Table5_Safety_and_Outcomes_Coverage','Table6_AD01_AD05_Coverage']:
        for x in read(n):
            for g,prefix in [('Primary','primary'),('Secondary','secondary')]:
                cols=[c for c in range(6,136) if s.cell(5,c).value==g]
                for code,k in [('Yes','yes'),('NR','nr'),('Unclear','unclear'),('N/A','na')]:assert x[prefix+'_'+k]==sum(s.cell(rows[x['feature']],c).value==code for c in cols)
            checks+=1
    reg=json.loads((ROOT/'outputs/Prisma/supporting_records/records/All_Reports_Primary_and_Secondary_Decisions.json').read_text(encoding='utf8'))['summary']
    assert reg['original_identified_records']==2172 and reg['combined_unique_reports']==334
    assert reg['final_database_route']['sought']==264 and reg['final_other_sources_route']['new_reports']==70
    assert reg['combined_working_decisions']=={'Not retrieved':135,'Retain':116,'Exclude':83}
    categories=[
        ('01_Selection_and_PRISMA','Selection and PRISMA',[0],['PRISMA_Reconciliation_and_Flow.md','Audit_Report_Existing_Outputs.md']),
        ('02_Cohort_and_Topics','Cohort and topics',[1,2],['Topic_Summary_Table.md']),
        ('03_Feature_Coverage','Feature coverage and outcomes',[3,4,5],[]),
        ('04_Research_Questions_and_Next_Steps','Research questions and next steps',[6],['Research_Gap_Table.md','Methodological_Tasks_Remaining.md'])]
    grouped=OUT/'grouped';manifest=[];index=['# Reviewed outputs by purpose','','Open the [combined dossier](../Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf) for the complete sequence, or choose a group below. The PRISMA and 46-feature pages retain their source aspect ratios and larger page sizes for legibility.','','| Group | Contents |','| --- | --- |']
    for folder,label,nums,docs in categories:
        dest=grouped/folder;dest.mkdir(parents=True,exist_ok=True);files=[]
        for n in nums:
            stem='PRISMA_2020_Provisional_Flowchart' if n==0 else next((OUT/'figures').glob(f'Fig{n}_*.png')).stem
            files += [p for p in (OUT/'figures').glob(stem+'.*') if p.suffix in ('.png','.svg','.pdf')]
            files += list(tables.glob(f'Table{n}_*'))
        files += [OUT/x for x in docs]
        if 1 in nums:files.append(tables/'Topic_Representatives_Verified.json')
        lines=[f'# {label}','','Reviewed browsing copies. Flat generator outputs remain in `figures/` and `source_tables/`; refresh these groups after regeneration.','']
        for p in files:
            target=dest/p.name
            if p.suffix=='.md':
                def rebase(match):
                    href=match.group(1)
                    if re.match(r'^[a-zA-Z]+:|^[/#]',href):return match.group(0)
                    local,sep,anchor=href.partition('#')
                    absolute=(p.parent/local).resolve()
                    return ']('+Path(os.path.relpath(absolute,dest)).as_posix()+(sep+anchor if sep else '')+')'
                target.write_text(re.sub(r'\]\(([^)]+)\)',rebase,p.read_text(encoding='utf8')),encoding='utf8')
            else:shutil.copyfile(p,target)
            manifest.append(dict(source=p.relative_to(OUT).as_posix(),grouped=target.relative_to(OUT).as_posix(),source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
            lines.append(f'- [{p.name}]({p.name})')
        lines+=['','Captions and coding: [Figure captions](../../Figure_Captions.md).']
        (dest/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
        index.append(f'| [{label}]({folder}/README.md) | '+{0:'PRISMA flow, route counts and selection audit',1:'Topic and year figures, representative papers',3:'46-group coverage, topic heatmap, safety and outcomes',6:'AD01–AD05, candidate gaps and remaining tasks'}[nums[0]]+' |')
    index+=['','See [review findings](../Output_Review.md) before using these as final manuscript results. All extraction remains provisional.']
    (grouped/'README.md').write_text('\n'.join(index)+'\n',encoding='utf8')
    (grouped/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
    review=f'''# Review of generated visuals and supporting material

## Checked

All {checks} quantitative source-table rows match the current v2 workbook: topic counts, years, 46-group status counts, within-topic heatmap denominators, safety/outcome splits and AD01–AD05 coverage. Historical PRISMA routes match the saved decision register: 264 database-route plus 70 other-route reports sought; 135 not retrieved, 199 assessed and 116 retained before the relevance audit. The audit retains 100 primary, transfers six, sets aside five methods reports and holds five. Secondary extraction totals 30. Another secondary hold predates this audit, so six holds exist across both routes, while five were removed from the prior active extraction.

## Corrected

- R0092 is Gorenshtein's 2025 EMG trial, not a 2026 GraphRAG paper. R0138 is Tanno's radiology collaboration paper, not the 2026 Swin-Qwen3 paper. Exactly four v2 cells (two citations and two years) changed; feature values, counts, layout and source links stayed intact.
- Corrected year totals: 2023 = 2 (0 primary, 2 secondary); 2024 = 17 (9, 8); 2025 = 30 (22, 8); 2026 = 81 (69, 12).
- Tanno uses first online publication in 2024; its journal issue is 2025. Publisher record: https://www.nature.com/articles/s41591-024-03302-1 and PubMed: https://pubmed.ncbi.nlm.nih.gov/39511432/ . A consistent publication-year convention still needs to be checked across the complete corpus.
- Topic examples now come from actual source titles and must belong to their displayed topic. Manually invented or misassigned representative labels were removed.
- Zero mapped review coverage now means zero retained mappings; it does not prove complete novelty or literature-wide absence. Scoring-method differences no longer imply that a model deteriorated. Cohort-year counts no longer establish field-wide exponential growth.
- PRISMA and 46-feature figures use larger PDF pages at their original aspect ratios, replacing compressed landscape images. Standalone figures remain available in PNG, SVG and PDF.

## Limits

This checks the output package against saved extraction and selection records, with targeted source checks for the two metadata corrections. It does not independently authenticate all 130 reports or re-extract every empirical example. The PRISMA diagram remains provisional, independent checking and study linkage remain open, and small topic groups (n = 2 or 4) support descriptive comparisons only. The historical screening exclusions and later audit decisions are different stages; do not add them as a single final exclusion count.

## Organization

Start at [grouped outputs](grouped/README.md). Four folders pair figures with their source CSV/JSON and relevant notes. These are browsing copies; the original generator paths remain stable. `grouped/manifest.json` records their source paths and checksums.
'''
    (OUT/'Output_Review.md').write_text(review,encoding='utf8')
    p=OUT/'README.md';text=p.read_text(encoding='utf8')
    text=text.replace('publication-ready','reviewed').replace('print-ready','high-resolution')
    text='> Reviewed and grouped: [Browse by purpose](grouped/README.md) | [Review findings and corrections](Output_Review.md). The PDF uses expanded pages for dense figures.\n\n'+text if 'Reviewed and grouped:' not in text else text
    p.write_text(text,encoding='utf8')
    print(f'PASS: {checks} quantitative table rows; grouped {len(manifest)} files into four categories.')

if __name__=='__main__':
    prepare() if '--prepare' in sys.argv else group()
