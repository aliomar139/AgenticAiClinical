import json,copy,csv,hashlib,itertools
from pathlib import Path
from collections import Counter
import numpy as np
import openpyxl

root=Path(__file__).resolve().parents[2];work=Path(__file__).parent
oldwork=root/'working/reduction_2026-11-27'
a=json.loads((oldwork/'analysis.json').read_text(encoding='utf-8'))
sim=np.array(json.loads((oldwork/'coherent.json').read_text(encoding='utf-8'))['similarity'])
info=np.array(a['info_counts']);old=a['carbon'];binary=[r for r in old['rows']if r['kind']=='binary']
fixed=np.flatnonzero(info>14).tolist();edge=np.flatnonzero(info==14).tolist()
features=[k for k,f in enumerate(a['features'])if f['full_yes']>=9]
presence=np.array([[binary[k]['values'][i]=='Yes'for i in range(85)]for k in features],dtype=int)
base_coverage=presence[:,fixed].sum(axis=1)
base_similarity=sum(sim[i,j]for pos,i in enumerate(fixed)for j in fixed[:pos])
edge_to_fixed=sim[np.ix_(edge,fixed)].sum(axis=1)
edge_sim=sim[np.ix_(edge,edge)]
solutions=[]
for size in [35,38,40]:
    need=size-len(fixed);remove=len(edge)-need
    best=None;feasible=0
    for excluded in itertools.combinations(range(len(edge)),remove):
        keep=[k for k in range(len(edge))if k not in excluded]
        indices=[edge[k]for k in keep]
        if np.any(base_coverage+presence[:,indices].sum(axis=1)<2):continue
        feasible+=1
        agreement=base_similarity+float(edge_to_fixed[keep].sum())+float(edge_sim[np.ix_(keep,keep)].sum()-len(keep))/2
        key=(round(agreement,12),tuple(-i for i in indices))
        if best is None or key>best[0]:best=(key,fixed+indices)
    assert best
    pick=best[1];pairs=[sim[i,j]for pos,i in enumerate(pick)for j in pick[:pos]]
    solutions.append({'papers':size,'selected_indices':pick,'mean_info':float(np.mean(info[pick])),'min_info':int(min(info[pick])),'max_info':int(max(info[pick])),
      'mean_similarity':float(np.mean(pairs)),'min_similarity':float(min(pairs)),'feasible_tie_sets':feasible,'topics':dict(Counter(a['profiles'][i][0]for i in pick)),
      'feature_counts':presence[:,pick].sum(axis=1).tolist(),'features':len(features)})
rec=next(s for s in solutions if s['papers']==40)
chosen=set(rec['selected_indices'])
task_order=list(dict.fromkeys(a['profiles'][i][0]for i in range(85)))
selected=sorted(chosen,key=lambda i:(task_order.index(a['profiles'][i][0]),-int(info[i]),int(a['ids'][i][1:])))
keep_feature=set(features)
rows=[];row_map={};source_map={};binary_index=-1
for rownum,row in enumerate(old['rows'][:old['last_field']],1):
    if row['kind']=='binary':binary_index+=1
    dimension=next((d['label'].split('.')[0]for d in old['dimensions']if d['start']<=rownum<=d['end']and'. 'in d['label']),None)
    if dimension in ['D10','D11','D12','D13','D14']:continue
    if row['kind']=='binary'and binary_index not in keep_feature:continue
    new=copy.deepcopy(row);new['values']=[row['values'][i]for i in selected];rows.append(new);row_map[rownum]=len(rows)
for sr,rr in old['source_rows'].items():
    if rr in row_map:source_map[sr]=row_map[rr]
carbon={k:copy.deepcopy(v)for k,v in old.items()if k not in ['rows','groups','dimensions','merges','binary_ranges','sheets','source_rows']}
carbon.update(rows=rows,last_field=len(rows),concluded=len(rows)+1,validation=len(rows)+2,data_column_width=56)
carbon['rows']+=copy.deepcopy(old['rows'][-2:])
for row in carbon['rows'][-2:]:row['values']=[row['values'][i]for i in selected]
carbon['instruction']='Selected comparison: 40 of 85 eligible reports. Yes / No codes assigned categories. Unsure preserves Not Reported. Selection rationale: Reduction_Analysis_40.xlsx.'
carbon['rows'][0]['instruction']='Open original PDF. Source: Full_taxonomy.xlsx, Full taxonomy. Forty-report comparison set.'
carbon['groups']=[];carbon['dimensions']=[]
for key in ['groups','dimensions']:
    for block in old[key]:
        mapped=[row_map[r]for r in range(block['start'],block['end']+1)if r in row_map]
        if mapped:carbon[key].append(dict(block,start=min(mapped),end=max(mapped)))
carbon['binary_ranges']=[]
for block in carbon['dimensions']:
    rr=[r for r in range(block['start'],block['end']+1)if carbon['rows'][r-1]['kind']=='binary']
    if rr:carbon['binary_ranges'].append([min(rr),max(rr)])
carbon['source_rows']=source_map;carbon['sheets']=[{'name':'Sheet1','start':0,'end':20},{'name':'Sheet2','start':20,'end':40}]
carbon['merges']=['C4:D4','C5:D5','C6:D6','A2:C2']+[f'C{r}:D{r}'for r in range(7,carbon['concluded'])]+[f'A{g["start"]}:A{g["end"]}'for g in carbon['groups']]+[f'B{g["start"]}:B{g["end"]}'for g in carbon['dimensions']]
(work/'carbon_data.json').write_text(json.dumps(carbon,ensure_ascii=False,indent=2),encoding='utf-8')
for f in a['features']:
    k=int(f['feature_id'][1:])-1
    f.update(selected_yes=sum(binary[k]['values'][i]=='Yes'for i in selected),selected_no=sum(binary[k]['values'][i]=='No'for i in selected),selected_unknown=sum(binary[k]['values'][i]=='Unsure'for i in selected),retained=k in keep_feature)
    f['decision']='Retain: occurs in at least 9 of 85 reports'if f['retained']else'Supplement: fewer than 9 of 85 reports'
for p in a['papers']:
    i=p['index'];near=max((j for j in selected if j!=i),key=lambda j:sim[i,j])
    p.update(selected=i in chosen,nearest_selected=a['ids'][near],nearest_selected_similarity=float(sim[i,near]))
    p['rationale']=('Retained: more than 14/18 populated detail fields.'if info[i]>14 else'Retained at the 14/18 boundary: improves cross-topic profile agreement while preserving all common categories.'if i in chosen else'Omitted at the 14/18 boundary by the profile-similarity and coverage tie-break.'if info[i]==14 else'Fewer than 14/18 populated detail fields; below the selected set.')
ids=[a['ids'][i]for i in selected]
notes=[['Selected reports',', '.join(ids)],
 ['Selection rule','Select 40 reports with the largest number of populated detail fields. Retain every report above the 14/18 boundary. Among the 21 tied at 14/18, select 15 to maximize mean D2-D9 profile agreement, while retaining every common category at least twice.'],
 ['What strongest means here','The priority is completeness of the existing extraction. It is not a validated risk-of-bias or clinical-evidence-quality assessment. Independent source verification remains pending.'],
 ['35-40 comparison','Alternatives contains independently selected 35-, 38- and 40-report sets. Forty retains more coverage and all have at least 14/18 populated detail fields.'],
 ['Similarity','Clinical topic D1 is allowed to differ. D2-D9 agreement is the tie-break among equally complete reports; no minimum agreement is required for every pair in this broader set.'],
 ['Rare dimensions','D10: 8/85; D11: 0/85; D12: 5/85; D13: 7/85; D14: 0/85 with qualifying classifications. They remain in the full extraction and can be discussed as research gaps.'],
 ['Use in the review','This file and the reduced matrices supersede the eight-report comparison proposal. The complete 85-report extraction and original eligibility records are preserved.'],
 ['Sources','Full_taxonomy.xlsx, Full taxonomy; Systematic_Review_Our_Work.xlsx, Sheet1 and Sheet2. 27 November 2026.'],
 ['Reporting guidance','Page et al. (2021), PRISMA 2020 explanation and elaboration, item 13a: describe the selection and grouping for each synthesis. https://pmc.ncbi.nlm.nih.gov/articles/PMC8005925/']]
presentation={'notes':notes,'min_pair_note':'No per-pair minimum is imposed. Profile agreement breaks ties between equally complete reports. Shared Not Reported entries are excluded.',
 'topics_note':'; '.join(f'{k}: {v}'for k,v in rec['topics'].items()),
 'options':[{'label':f'{s["papers"]} reports'+(' (selected)'if s['papers']==40 else''),'indices':s['selected_indices'],'questions':26,'note':'Maximum extraction completeness first; highest mean D2-D9 match among boundary ties, with every common category represented at least twice.'}for s in solutions],
 'similarity_notes':[['Definition','Matching known primary classifications divided by jointly reported D2-D9 classifications. Clinical topic D1 is excluded.'],['Interpretation','Taxonomy-profile agreement is not clinical equivalence, risk-of-bias assessment or evidence that effect estimates can be pooled.'],['Selection','All 25 reports with more than 14/18 populated fields are retained. Fifteen of the 21 reports at 14/18 are selected by the profile-agreement and category-coverage tie-break.'],['Source','Full_taxonomy.xlsx, Full taxonomy; 27 November 2026.']]}
record={**a,'carbon':carbon,'recommended':rec,'selected_indices':selected,'selected_ids':ids,'method_similarity':sim.tolist(),'features':a['features'],'papers':a['papers'],'source_rows_retained':[int(r)for r in source_map],
 'baseline_information_mean':float(np.mean(info)),'rare_removed':44,'additional_profile_removed':0,'presentation':presentation,'boundary_candidates':[a['ids'][i]for i in edge],
 'output_names':{'analysis':'Reduction_Analysis_40.xlsx','full':'Full_Taxonomy_Reduced_40.xlsx','compact':'Systematic_Review_Reduced_40.xlsx'},
 'source_hashes':{str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest()for p in [root/'Agentic_AI_Clinical/Full_taxonomy.xlsx',root/'Agentic_AI_Clinical/Systematic_Review_Our_Work.xlsx']}}
(work/'deliverables.json').write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
with(work/'Selected_Papers_40.csv').open('w',newline='',encoding='utf-8-sig')as f:
    writer=csv.DictWriter(f,fieldnames=['paper_id','title','task','populated_fields','missing_fields','rationale']);writer.writeheader()
    for i in selected:
        p=next(p for p in a['papers']if p['index']==i);writer.writerow({k:p[k]for k in writer.fieldnames})
print(json.dumps({'selected':len(selected),'field_range':[rec['min_info'],rec['max_info']],'mean_fields':rec['mean_info'],'mean_similarity':rec['mean_similarity'],'task_counts':rec['topics'],'common_features':26,'minimum_feature_count':min(rec['feature_counts']),'ids':ids},ensure_ascii=False))
