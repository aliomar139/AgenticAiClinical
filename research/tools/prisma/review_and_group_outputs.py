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
    grouped=OUT/'grouped';manifest=[]
    index=['# Browse outputs by purpose','','Each group links to the current figures, source tables and notes. Files are stored once.','','[Open the 19-page report](../Current_Clinical_AI_Visuals_and_PRISMA_Consolidated.pdf) | [Review and validation](../notes/Output_Review.md)','','| Group | Contents |','| --- | --- |']
    for folder,label,nums,docs in categories:
        dest=grouped/folder;dest.mkdir(parents=True,exist_ok=True);files=[]
        for n in nums:
            stem='PRISMA_2020_Provisional_Flowchart' if n==0 else next((OUT/'figures').glob(f'Fig{n}_*.png')).stem
            files += sorted(p for p in (OUT/'figures').glob(stem+'.*') if p.suffix in ('.png','.svg','.pdf'))
            files += sorted(tables.glob(f'Table{n}_*'))
        files += [OUT/'notes'/name for name in docs]
        if 1 in nums:files.append(tables/'Topic_Representatives_Verified.json')
        lines=[f'# {label}','','Links below open the current files in their original locations.','']
        for p in files:
            assert p.exists(),p
            link=Path(os.path.relpath(p,dest)).as_posix()
            lines.append(f'- [{p.name}]({link})')
            manifest.append(dict(group=folder,source=p.relative_to(OUT).as_posix(),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
        lines += ['','[Figure captions](../../notes/Figure_Captions.md) | [All groups](../README.md)']
        (dest/'README.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
        index.append(f'| [{label}]({folder}/README.md) | Figures {", ".join(map(str,nums))} and supporting material |')
    (grouped/'README.md').write_text('\n'.join(index)+'\n',encoding='utf8')
    (grouped/'manifest.json').write_text(json.dumps(dict(mode='navigation-only',source_table_rows_verified=checks,entries=manifest),indent=2),encoding='utf8')
    print(f'PASS: {checks} source-table rows; {len(manifest)} current files indexed without copying.')

if __name__=='__main__':
    if '--prepare' in sys.argv:raise SystemExit('The one-time metadata migration is retired. Use current workbooks and the maintained rebuild commands.')
    group()
