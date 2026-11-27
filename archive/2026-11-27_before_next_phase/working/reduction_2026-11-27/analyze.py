import json
import math
import csv
from pathlib import Path
from collections import Counter
import numpy as np
import openpyxl
from scipy.optimize import milp, LinearConstraint, Bounds

root=Path(__file__).resolve().parents[2]
work=Path(__file__).parent
book=openpyxl.load_workbook(root/'Agentic_AI_Clinical/Full_taxonomy.xlsx',data_only=True)
s=book['Full taxonomy']; raw=list(s.values)
carbon=json.loads((root/'working/professor_format_2026-11-27/carbon_data.json').read_text(encoding='utf-8'))
binary=[dict(r,original_row=i+1)for i,r in enumerate(carbon['rows'])if r['kind']=='binary']
ids=raw[0][5:];n=len(ids)
reported=lambda x:x is not None and str(x).strip()!=''and not str(x).strip().lower().startswith('not reported')
info=np.array([sum(reported(raw[r-1][i+5])for r in range(39,57))for i in range(n)])
profiles=[[raw[r-1][i+5]for r in range(11,29,2)]for i in range(n)]
sim=np.eye(n)
for i in range(n):
    for j in range(i):
        pairs=[(a,b)for a,b in zip(profiles[i],profiles[j])if reported(a)and reported(b)]
        sim[i,j]=sim[j,i]=sum(a==b for a,b in pairs)/len(pairs)
central=(sim.sum(axis=1)-1)/(n-1)
features=[]
for k,f in enumerate(binary):
    f['feature_id']=f'F{k+1:02}'
    f['count']=sum(x=='Yes'for x in f['values'])
    f['unknown']=sum(x=='Unsure'for x in f['values'])
    f['dimension']=next(d['label'].split('.')[0]for d in carbon['dimensions']if d['start']<=f['original_row']<=d['end'])
    features.append(f)

def stats(chosen,ff):
    counts=[sum(features[k]['values'][i]=='Yes'for i in chosen)for k in ff]
    pairs=[sim[a,b]for ix,a in enumerate(chosen)for b in chosen[:ix]]
    within=[sim[a,b]for ix,a in enumerate(chosen)for b in chosen[:ix]if profiles[a][0]==profiles[b][0]]
    tasks=Counter(profiles[i][0]for i in chosen)
    return {'papers':len(chosen),'mean_info':round(float(np.mean(info[chosen])),3),'min_info':int(min(info[chosen])),
      'mean_similarity':round(float(np.mean(pairs)),4)if pairs else None,'min_similarity':round(float(min(pairs)),4)if pairs else None,
      'features_present':sum(c>0 for c in counts),'features_twice':sum(c>=2 for c in counts),'features_thrice':sum(c>=3 for c in counts),
      'within_task_mean_similarity':round(float(np.mean(within)),4)if within else None,'within_task_min_similarity':round(float(min(within)),4)if within else None,
      'tasks':dict(tasks),'ids':[ids[i]for i in chosen]}

def solve(threshold,reps,min_info=0,task=None,minimum_within_similarity=0):
    ff=[k for k,f in enumerate(features)if f['count']>=threshold]
    candidates=[i for i in range(n)if info[i]>=min_info and(task is None or profiles[i][0]==task)]
    A=np.array([[float(features[k]['values'][i]=='Yes')for i in candidates]for k in ff])
    if any(A.sum(axis=1)<reps):
        return {'threshold':threshold,'reps':reps,'minimum_info':min_info,'status':'infeasible','candidate_count':len(candidates)}
    constraints=[LinearConstraint(A,reps,np.inf)]
    bad=[]
    if minimum_within_similarity:
        for a,i in enumerate(candidates):
            for b,j in enumerate(candidates[:a]):
                if profiles[i][0]==profiles[j][0]and sim[i,j]<minimum_within_similarity:
                    row=np.zeros(len(candidates));row[a]=1;row[b]=1;bad.append(row)
        if bad:constraints.append(LinearConstraint(np.array(bad),-np.inf,1))
    first=milp(np.ones(len(candidates)),integrality=np.ones(len(candidates)),bounds=Bounds(0,1),constraints=constraints,options={'time_limit':25,'mip_rel_gap':0})
    if not first.success:return {'threshold':threshold,'reps':reps,'minimum_info':min_info,'status':str(first.message)}
    size=int(round(sum(first.x)))
    second=milp(-info[candidates]-0.001*central[candidates]+0.0000001*np.arange(len(candidates)),integrality=np.ones(len(candidates)),bounds=Bounds(0,1),constraints=constraints+[LinearConstraint(np.ones((1,len(candidates))),size,size)],options={'time_limit':25,'mip_rel_gap':0})
    pick=second if second.success else first
    chosen=[candidates[i]for i,x in enumerate(pick.x)if x>0.5]
    result={'threshold':threshold,'reps':reps,'minimum_info':min_info,'minimum_within_similarity':minimum_within_similarity,'status':'optimal'if second.success else'count optimal; tie-break incomplete','candidate_count':len(candidates),'features':len(ff),'feature_indices':ff,'selected_indices':chosen,'mip_gap':float(first.mip_gap),'stats':stats(chosen,ff)}
    return result

scenarios=[]
for threshold,reps,minimum in [(5,2,0),(9,1,0),(9,2,0),(9,3,0),(9,2,13),(9,3,13),(9,2,14),(9,3,14),(13,2,13),(17,2,13)]:
    scenario=solve(threshold,reps,minimum);scenarios.append(scenario)
    print(json.dumps({k:v for k,v in scenario.items()if k not in ['selected_indices','feature_indices']},ensure_ascii=False),flush=True)

for reps,minimum,similarity in [(3,13,0.5),(2,14,0.5),(3,14,0.5),(3,13,0.625),(4,13,0.5),(5,13,0.5)]:
    scenario=solve(9,reps,minimum,minimum_within_similarity=similarity);scenarios.append(scenario)
    print(json.dumps({k:v for k,v in scenario.items()if k not in ['selected_indices','feature_indices']},ensure_ascii=False),flush=True)

# Alternative coherent task sets: rank existing reports by extraction availability,
# then by mean profile match to the task group. These are not trial-quality scores.
task_sets=[]
for task,count in Counter(p[0]for p in profiles).most_common():
    indices=[i for i in range(n)if profiles[i][0]==task]
    ranked=sorted(indices,key=lambda i:(-info[i],-float(np.mean(sim[i,indices])),int(ids[i][1:])))
    for size in sorted(set([min(8,count),min(10,count),count])):
        chosen=ranked[:size]
        task_sets.append({'task':task,'available':count,'stats':stats(chosen,[k for k,f in enumerate(features)if f['count']>=9]),'selected_indices':chosen})

ranked=sorted(range(n),key=lambda i:(-info[i],-central[i],int(ids[i][1:])))
paper_rows=[]
for rank,i in enumerate(ranked,1):
    within=[j for j in range(n)if j!=i and profiles[j][0]==profiles[i][0]]
    nearest=max(within,key=lambda j:sim[i,j])if within else None
    paper_rows.append({'rank':rank,'index':i,'paper_id':ids[i],'title':raw[1][i+5],'year':int(raw[2][i+5]),'task':profiles[i][0],
      'populated_fields':int(info[i]),'possible_fields':18,'population_rate':round(float(info[i]/18),5),'centrality':round(float(central[i]),5),
      'nearest_same_task':ids[nearest]if nearest is not None else'', 'nearest_similarity':round(float(sim[i,nearest]),5)if nearest is not None else None,
      'missing_fields':'; '.join(raw[r-1][3]for r in range(39,57)if not reported(raw[r-1][i+5])),
      'D1_to_D9':profiles[i],'source_column':openpyxl.utils.get_column_letter(i+6)})

feature_rows=[{'feature_id':f['feature_id'],'dimension':f['dimension'],'feature':f['label'],'full_yes':f['count'],'full_no':n-f['count']-f['unknown'],'full_unknown':f['unknown'],'prevalence':f['count']/n,
 'decision':'Core comparison'if f['count']>=9 else'Keep in supplementary extraction','original_row':f['original_row']}for f in features]
output={'n':n,'ids':ids,'source_values':raw,'carbon':carbon,'info_counts':info.tolist(),'profiles':profiles,'similarity':sim.tolist(),'features':feature_rows,'scenarios':scenarios,'task_sets':task_sets,'papers':paper_rows,
 'threshold':9,'threshold_percentage':0.10,'detail_rows':list(range(39,57)),
 'method_source':'https://pmc.ncbi.nlm.nih.gov/articles/PMC8005925/','method':'Minimum report count covering every retained category at least the specified number of times, then maximum populated extraction fields, with average profile match as a tie-break. No outcome magnitudes or statistical significance were used.'}
(work/'analysis.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
for filename,rows in [('Paper_Ranking.csv',paper_rows),('Feature_Prevalence.csv',feature_rows)]:
    with(work/filename).open('w',newline='',encoding='utf-8-sig')as f:
        writer=csv.DictWriter(f,fieldnames=[k for k in rows[0]if k!='D1_to_D9'])
        writer.writeheader();writer.writerows({k:v for k,v in row.items()if k!='D1_to_D9'}for row in rows)
print('SAVED',work/'analysis.json')
