import json
from pathlib import Path
from collections import Counter
import openpyxl

root=Path(__file__).resolve().parents[2]
work=Path(__file__).parent
w=openpyxl.load_workbook(root/'Agentic_AI_Clinical/Full_taxonomy.xlsx',data_only=True)
s=w['Full taxonomy']; reg=w['Registry']
values=list(s.values)
N=85
registry={reg.cell(r,1).value:[reg.cell(r,c).value for c in range(1,15)] for r in range(6,91)}
rows=[]; merges=[]; groups=[]; dimensions=[]; binary_ranges=[]; source_rows={}; links={}
def add(label,instruction,vals,kind='text',prototype=10,source=None):
    r=len(rows)+1
    rows.append({'label':label,'instruction':instruction,'values':list(vals),'kind':kind,'prototype':prototype})
    if source:source_rows[str(source)]=r
    return r
def src(r):return list(values[r-1][5:])
ids=src(1)
add('Internal Identifier (to pdfs)','Click the identifier to open the original paper PDF.',ids,'id',1,1)
add('Independent double checking','Independent verification status; separate from extraction completion.',['Pending']*N,'status',2)
add('Name of the reviewer','Reviewer identity was not established in the source workbook.',['Not Reported']*N,'text',3)
add('Reason for exclusion','None for the 85 retained reports.',['None']*N,'text',4)
add('Article identifier (DOI)',values[3][4],src(4),'text',6,4)
add('PDF filename / link',values[4][4],src(5),'text',6,5)
metadata=[('Source name (journal or conference)','Publication venue from the study registry.',[registry[i][6] for i in ids],None),
 ('Year of publication',values[2][4],[int(x) for x in src(3)],3),
 ('Article title',values[1][4],src(2),2),
 ('Academic reference',values[5][4],src(6),6),
 ('Eligibility',values[6][4],src(7),7),
 ('Extraction / checking',values[7][4],src(8),8),
 ('Agency stage',values[8][4],src(9),9),
 ('Core source pages',values[9][4],src(10),10),
 ('Authors','Authors as recorded in the study registry.',[registry[i][5] for i in ids],None)]
for label,ins,vals,sr in metadata:add(label,ins,vals,'text',10,sr)
groups.append({'start':7,'end':15,'label':'Study metadata','prototype':7})
dimensions.append({'start':7,'end':15,'label':'Bibliographic and extraction data'})

extras={11:['Qualifying paired error partition'],12:['Qualifying controlled diversity test'],14:['Qualifying context comparison']}
dimension_blocks=[]
for i,sr in enumerate(range(11,39,2),1):
    start=len(rows)+1
    category=src(sr)
    cats=list(dict.fromkeys(x for x in category if x!='Not Reported'))
    for x in extras.get(i,[]):
        if x not in cats:cats.append(x)
    add('Primary classification (text)',values[sr-1][4]+' Binary rows code this assigned category, not the absence of other features.',category,'text',27,sr)
    binary_start=len(rows)+1
    for cat in cats:
        codes=['Unsure' if x=='Not Reported' else 'Yes' if x==cat else 'No' for x in category]
        add(cat,'Is this the assigned category? Yes / No. Use Unsure when the classification is Not Reported.',codes,'binary',23)
    binary_ranges.append([binary_start,len(rows)])
    add('Evidence / qualification',values[sr][4],src(sr+1),'text',27,sr+1)
    end=len(rows)
    dimension_blocks.append((i,start,end))
    dimensions.append({'start':start,'end':end,'label':f'D{i}. '+values[sr-1][2]})
for lo,hi,label,prototype in [(1,3,'Clinical context',22),(4,6,'System and use',64),(7,9,'Evaluation and safety',78),(10,14,'Evaluation robustness',78)]:
    groups.append({'start':dimension_blocks[lo-1][1],'end':dimension_blocks[hi-1][2],'label':label,'prototype':prototype})

for start,end,label,prototype in [(39,45,'Datasets',22),(46,54,'Models and mechanisms',64),(55,58,'Benchmarking',7)]:
    first=len(rows)+1
    for sr in range(start,end+1):add(values[sr-1][3],values[sr-1][4],src(sr),'text',27,sr)
    groups.append({'start':first,'end':len(rows),'label':label,'prototype':prototype})
    dimensions.append({'start':first,'end':len(rows),'label':label})

last_field=len(rows)
add('Concluded?','Yes means source extraction has been transcribed. Independent checking remains Pending in row 2.',['Yes']*N,'concluded',96)
concluded=len(rows)
add('Column validation','Checks required values and Yes / No / Unsure codes.',['']*N,'validation',99)
validation=len(rows)
for r in range(1,7):
    if r not in [1,2,3]:merges.append(f'C{r}:D{r}')
merges.append('A2:C2')
for r in range(7,concluded):merges.append(f'C{r}:D{r}')
for g in groups:merges.append(f'A{g["start"]}:A{g["end"]}')
for d in dimensions:merges.append(f'B{d["start"]}:B{d["end"]}')
for c in range(6,91):
    cell=s.cell(5,c)
    assert cell.hyperlink
    links[ids[c-6]]=cell.hyperlink.target
payload={'rows':rows,'groups':groups,'dimensions':dimensions,'merges':merges,'binary_ranges':binary_ranges,'last_field':last_field,'concluded':concluded,'validation':validation,'source_rows':source_rows,'links':links,'sheets':[{'name':'Sheet1','start':0,'end':65},{'name':'Sheet2','start':65,'end':85}],
 'instruction':'Yes / No rows identify the assigned taxonomy category. Unsure preserves Not Reported. Evidence and model, dataset and result fields retain source text. Independent checking is pending.'}
(work/'carbon_data.json').write_text(json.dumps(payload,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'fields':last_field,'binary_questions':sum(x['kind']=='binary'for x in rows),'sheet_reports':[65,20],'source_fields_retained':len(source_rows)}))
