"""Describe the accepted 40-report extraction without changing its workbooks."""
import csv,json,math,re,collections
from pathlib import Path
import openpyxl

active=Path(__file__).resolve().parents[1]
bookpath=active/'submission/Full_taxonomy_40.xlsx'
if not bookpath.exists():bookpath=active.parent/'submission/Full_taxonomy_40.xlsx'
book=openpyxl.load_workbook(bookpath,data_only=True)
sheet=book['Full taxonomy'];definitions=book['Definitions'];registry=book['Registry']
out=active/'research';out.mkdir(exist_ok=True)
ids={sheet.cell(1,c).value:c for c in range(6,sheet.max_column+1)if re.fullmatch(r'P\d+',str(sheet.cell(1,c).value or ''))}
reported=lambda x:x is not None and str(x).strip()and not str(x).lower().startswith('not reported')
dimensions=[]
for number,r in enumerate(range(11,39,2),1):
    values=[sheet.cell(r,c).value for c in ids.values()]
    counts=collections.Counter(values)
    dimensions.append({'dimension':f'D{number}','name':definitions.cell(number+5,2).value,'scope':'Core'if number<=9 else'Candidate for reassessment','classified_reports':sum(bool(reported(v))for v in values),'total_reports':len(ids),'observed_categories':len([v for v in counts if reported(v)]),'counts':dict(counts)})

pairs=[(sheet.cell(11,c).value,sheet.cell(15,c).value)for c in ids.values()]
cross=collections.defaultdict(collections.Counter)
for purpose,output in pairs:cross[purpose][output]+=1
dominant=sum(max(count.values())for count in cross.values())
def entropy(counts):
    total=sum(counts)
    return -sum((n/total)*math.log2(n/total)for n in counts if n)
output_counts=collections.Counter(y for _,y in pairs)
h_output=entropy(output_counts.values())
h_cond=sum(sum(count.values())/len(ids)*entropy(count.values())for count in cross.values())
notes=[str(sheet.cell(16,c).value or '')for c in ids.values()]
echo=sum(str(sheet.cell(15,c).value)in str(sheet.cell(16,c).value)for c in ids.values())
task_echo=sum('Clinical task:'in n for n in notes)
d3={'classified_reports':sum(bool(reported(sheet.cell(15,c).value))for c in ids.values()),'total_reports':len(ids),'observed_categories':len(output_counts),'category_counts':dict(output_counts),'D1_to_D3_dominant_mapping_correct':dominant,'D1_to_D3_dominant_mapping_fraction':dominant/len(ids),'D3_entropy_bits':h_output,'D3_conditional_entropy_given_D1_bits':h_cond,'D3_information_explained_by_D1_fraction':1-h_cond/h_output if h_output else None,'notes_echo_output_label':echo,'notes_include_clinical_task_template':task_echo,'cross_tab':{k:dict(v)for k,v in cross.items()}}
source_cols={r:sheet.cell(r,4).value for r in range(39,57)}
registry_rows={registry.cell(r,1).value:r for r in range(6,registry.max_row+1)}
records=[]
for pid,c in ids.items():
    rr=registry_rows[pid]
    row={str(registry.cell(5,j).value):registry.cell(rr,j).value for j in range(1,15)}
    row['PDF path']='../Research_papers/'+str(row['PDF filename'])
    row['Populated detail fields (of 18)']=sum(bool(reported(sheet.cell(r,c).value))for r in range(39,57))
    for i,r in enumerate(range(11,39,2),1):row[f'D{i}']=sheet.cell(r,c).value
    records.append(row)
def save_csv(name,rows,columns=None):
    with(out/name).open('w',newline='',encoding='utf-8-sig')as f:
        writer=csv.DictWriter(f,fieldnames=columns or list(rows[0]));writer.writeheader();writer.writerows(rows)
save_csv('Selected_Reports_40.csv',records)
save_csv('Dimension_Coverage.csv',[{k:v for k,v in row.items()if k!='counts'}for row in dimensions])
save_csv('Core_Definitions.csv',[{'Code':definitions.cell(r,1).value,'Dimension':definitions.cell(r,2).value,'Definition':definitions.cell(r,3).value,'Existing categories':definitions.cell(r,4).value,'Coding qualification':definitions.cell(r,5).value,'Status':'Core baseline; D3 requires revision'}if r==8 else{'Code':definitions.cell(r,1).value,'Dimension':definitions.cell(r,2).value,'Definition':definitions.cell(r,3).value,'Existing categories':definitions.cell(r,4).value,'Coding qualification':definitions.cell(r,5).value,'Status':'Core baseline; source verification pending'}for r in range(6,15)])
save_csv('D3_Evidence_Check.csv',[{'Paper ID':pid,'Clinical purpose (D1)':sheet.cell(11,c).value,'Current output category (D3)':sheet.cell(15,c).value,'Current D3 qualification':sheet.cell(16,c).value,'PDF filename':sheet.cell(5,c).value,'Core PDF pages':sheet.cell(10,c).value,'Output artifact evidence':'Pending source review','Interaction mode evidence':'Pending source review','Review decision':'Keep current code until direct source check'}for pid,c in ids.items()])
save_csv('D1_D3_Cross_Tab.csv',[{'D1 purpose':purpose,**{output:count.get(output,0)for output in output_counts}}for purpose,count in cross.items()])
report={'corpus_size':len(ids),'core_dimensions':dimensions[:9],'candidate_dimensions':dimensions[9:],'D3':d3}
(out/'taxonomy_audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
worklist=out/'Review_Comparison_Worklist.csv'
if not worklist.exists():
    index=active.parent/'archive/2026-11-27_before_next_phase/review-papers/Review_Index.csv'
    with index.open(encoding='utf-8-sig',newline='')as f:
        metadata={r['pdf']:r for r in csv.DictReader(f)}
    reviews=[]
    for pdf in sorted((active/'Review_papers').glob('*.pdf')):
        record=metadata.get(pdf.name,{})
        reviews.append({'Review ID':record.get('review_id',''),'Title (historical metadata)':record.get('title',pdf.stem),'PDF filename':pdf.name,'Year (historical metadata)':record.get('year',''),'Framework/taxonomy pages':'Pending source review','Constructs and definitions':'Pending source review','Mapping to D1-D9':'Pending source review','Candidate overlap/novelty evidence':'Pending source review','Decision':'Pending source review'})
    save_csv('Review_Comparison_Worklist.csv',reviews)
print(json.dumps(report,ensure_ascii=False))
