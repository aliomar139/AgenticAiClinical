import json,hashlib,csv,copy
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parents[2];work=Path(__file__).parent
a=json.loads((work/'analysis.json').read_text(encoding='utf-8'))
c=json.loads((work/'coherent.json').read_text(encoding='utf-8'))
recommended=next(s for s in c['scenarios']if s.get('status')=='optimal'and s['minimum_info']==13 and s['minimum_similarity']==.375 and s['target_features']==20)
aggressive=next(s for s in c['scenarios']if s.get('status')=='optimal'and s['minimum_info']==13 and s['minimum_similarity']==.5 and s['target_features']==16)
old=a['carbon'];binary=[r for r in old['rows']if r['kind']=='binary']
keep_feature=set(recommended['retained_feature_indices'])
chosen=set(recommended['selected_indices'])
task_order=['Treatment recommendation','Diagnostic reasoning','Risk and clinical prediction','Patient education and support']
selected=sorted(chosen,key=lambda i:(task_order.index(a['profiles'][i][0]),int(a['ids'][i][1:])))
retained=[];source_map={};row_map={};binary_index=-1
for rownum,row in enumerate(old['rows'][:old['last_field']],1):
    if row['kind']=='binary':binary_index+=1
    dimension=next((d['label'].split('.')[0]for d in old['dimensions']if d['start']<=rownum<=d['end']and d['label'].startswith('D')and'. 'in d['label']),None)
    if dimension in ['D10','D11','D12','D13','D14']:continue
    if row['kind']=='binary'and binary_index not in keep_feature:continue
    new=copy.deepcopy(row);new['values']=[row['values'][i]for i in selected]
    retained.append(new);row_map[rownum]=len(retained)
for sr,rr in old['source_rows'].items():
    if rr in row_map:source_map[sr]=row_map[rr]
data={k:copy.deepcopy(v)for k,v in old.items()if k not in ['rows','groups','dimensions','merges','binary_ranges','sheets','source_rows']}
data['rows']=retained;data['last_field']=len(retained);data['concluded']=len(retained)+1;data['validation']=len(retained)+2
data['data_column_width']=50
data['rows']+=copy.deepcopy(old['rows'][-2:])
for r in data['rows'][-2:]:r['values']=[r['values'][i]for i in selected]
data['instruction']='Focused comparison: 8 of 85 eligible reports, across four clinical topics. Yes / No codes assigned categories. Unsure preserves Not Reported. Selection rationale: Reduction_Analysis.xlsx.'
data['rows'][0]['instruction']='Open original PDF. Source: Full_taxonomy.xlsx, Full taxonomy. This is a focused comparison subset.'
data['groups']=[];data['dimensions']=[]
for key in ['groups','dimensions']:
    for block in old[key]:
        mapped=[row_map[r]for r in range(block['start'],block['end']+1)if r in row_map]
        if mapped:data[key].append(dict(block,start=min(mapped),end=max(mapped)))
data['binary_ranges']=[]
for block in data['dimensions']:
    idx=[r for r in range(block['start'],block['end']+1)if data['rows'][r-1]['kind']=='binary']
    if idx:data['binary_ranges'].append([min(idx),max(idx)])
data['source_rows']=source_map
data['sheets']=[{'name':'Sheet1','start':0,'end':4},{'name':'Sheet2','start':4,'end':8}]
data['merges']=['C4:D4','C5:D5','C6:D6','A2:C2']+[f'C{r}:D{r}'for r in range(7,data['concluded'])]
data['merges'] += [f'A{g["start"]}:A{g["end"]}'for g in data['groups']]
data['merges'] += [f'B{g["start"]}:B{g["end"]}'for g in data['dimensions']]
(work/'carbon_data.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')

for f in a['features']:
    k=int(f['feature_id'][1:])-1
    f['selected_yes']=sum(binary[k]['values'][i]=='Yes'for i in selected)
    f['selected_no']=sum(binary[k]['values'][i]=='No'for i in selected)
    f['selected_unknown']=sum(binary[k]['values'][i]=='Unsure'for i in selected)
    f['retained']=k in keep_feature
    if f['retained']:f['decision']='Retain in focused comparison'
    elif f['full_yes']<9:f['decision']='Supplement: fewer than 9 of 85 reports'
    else:f['decision']='Supplement: outside shared profile or fewer than 2 selected examples'
    f['shared_by_all_selected']=f['selected_yes']==len(selected)
for p in a['papers']:
    i=p['index'];near=max(selected,key=lambda j:c['similarity'][i][j])
    p['selected']=i in chosen;p['aggressive']=i in aggressive['selected_indices'];p['nearest_selected']=a['ids'][near];p['nearest_selected_similarity']=c['similarity'][i][near]
    p['decision']='Focused comparison'if i in chosen else'Retained in full review; omitted from focused comparison'
    p['rationale']='Selected by reporting, cross-topic similarity and category coverage rules.'if i in chosen else'Below 13/18 populated detail fields.'if p['populated_fields']<13 else'Not selected by joint profile-similarity and coverage optimization; this is not an eligibility exclusion.'
record={**a,'carbon':data,'recommended':recommended,'aggressive':aggressive,'selected_indices':selected,'selected_ids':[a['ids'][i]for i in selected],
 'method_similarity':c['similarity'],'coherent_scenarios':c['scenarios'],'source_rows_retained':[int(r)for r in source_map],
 'baseline_information_mean':float(np.mean(a['info_counts'])),'rare_removed':sum(f['full_yes']<9 for f in a['features']),
 'additional_profile_removed':sum(f['full_yes']>=9 and not f['retained']for f in a['features']),
 'source_hashes':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()for p in [root/'Agentic_AI_Clinical/Full_taxonomy.xlsx',root/'Agentic_AI_Clinical/Systematic_Review_Our_Work.xlsx']}}
(work/'deliverables.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
for filename,rows,keys in [('Selected_Papers.csv',[p for p in a['papers']if p['selected']],['paper_id','title','task','populated_fields','missing_fields']),('Feature_Decisions.csv',a['features'],['feature_id','dimension','feature','full_yes','full_unknown','selected_yes','selected_unknown','decision'])]:
    with(work/filename).open('w',newline='',encoding='utf-8-sig')as out:
        writer=csv.DictWriter(out,fieldnames=keys);writer.writeheader();writer.writerows({k:r[k]for k in keys}for r in rows)
print(json.dumps({'papers':record['selected_ids'],'binary_questions':sum(f['retained']for f in a['features']),'question_rows':data['last_field'],'source_fields':len(source_map),'additional_common_features_omitted':[f['feature']for f in a['features']if f['full_yes']>=9 and not f['retained']],'mean_info':recommended['mean_info'],'similarity':recommended['mean_similarity']},ensure_ascii=False))
