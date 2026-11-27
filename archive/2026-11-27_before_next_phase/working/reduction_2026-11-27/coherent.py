import json,math
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds

work=Path(__file__).parent
d=json.loads((work/'analysis.json').read_text(encoding='utf-8'))
P=d['profiles'];n=d['n'];info=np.array(d['info_counts']);ids=d['ids']
binary=[r for r in d['carbon']['rows']if r['kind']=='binary']
ff=[k for k,f in enumerate(d['features'])if f['full_yes']>=9]
similarity=np.eye(n)
for i in range(n):
    for j in range(i):
        pairs=[(a,b)for a,b in zip(P[i][1:],P[j][1:])if a!='Not Reported'and b!='Not Reported']
        similarity[i,j]=similarity[j,i]=sum(a==b for a,b in pairs)/len(pairs)
tasks=list(dict.fromkeys(p[0]for p in P))

def solve(minimum_info,minimum_similarity,target,reps=2,topics=3):
    candidate=[i for i in range(n)if info[i]>=minimum_info]
    nx=len(candidate);nf=len(ff);nt=len(tasks);nv=nx+nf+nt
    feature=np.array([[binary[k]['values'][i]=='Yes'for i in candidate]for k in ff],dtype=float)
    topic=np.array([[P[i][0]==t for i in candidate]for t in tasks],dtype=float)
    rows=[];lo=[];hi=[]
    for k in range(nf):
        row=np.zeros(nv);row[:nx]=feature[k];row[nx+k]=-reps;rows.append(row);lo.append(0);hi.append(np.inf)
    for k in range(nt):
        row=np.zeros(nv);row[:nx]=topic[k];row[nx+nf+k]=-2;rows.append(row);lo.append(0);hi.append(np.inf)
    row=np.zeros(nv);row[nx:nx+nf]=1;rows.append(row);lo.append(target);hi.append(np.inf)
    row=np.zeros(nv);row[nx+nf:]=1;rows.append(row);lo.append(topics);hi.append(np.inf)
    for a,i in enumerate(candidate):
        for b,j in enumerate(candidate[:a]):
            if similarity[i,j]+1e-10<minimum_similarity:
                row=np.zeros(nv);row[a]=row[b]=1;rows.append(row);lo.append(-np.inf);hi.append(1)
    constraints=[LinearConstraint(np.array(rows),np.array(lo),np.array(hi))]
    obj=np.zeros(nv);obj[:nx]=1
    first=milp(obj,integrality=np.ones(nv),bounds=Bounds(0,1),constraints=constraints,options={'time_limit':20,'mip_rel_gap':0})
    result={'minimum_info':minimum_info,'minimum_similarity':minimum_similarity,'target_features':target,'required_representatives':reps,'required_topics_twice':topics,'candidate_count':nx}
    if not first.success:return dict(result,status='infeasible'if first.status==2 else first.message)
    size=int(round(sum(first.x[:nx])))
    row=np.zeros((1,nv));row[0,:nx]=1
    objective=np.zeros(nv);objective[:nx]=-info[candidate]-.001*np.mean(similarity[np.ix_(candidate,candidate)],axis=1)+1e-7*np.arange(nx);objective[nx:nx+nf]=-.01
    second=milp(objective,integrality=np.ones(nv),bounds=Bounds(0,1),constraints=constraints+[LinearConstraint(row,size,size)],options={'time_limit':20,'mip_rel_gap':0})
    pick=second if second.success else first
    chosen=[candidate[k]for k,x in enumerate(pick.x[:nx])if x>.5]
    counts=[sum(binary[k]['values'][i]=='Yes'for i in chosen)for k in ff]
    pairs=[similarity[a,b]for ix,a in enumerate(chosen)for b in chosen[:ix]]
    covered=[ff[k]for k,c in enumerate(counts)if c>=reps]
    return dict(result,status='optimal'if second.success else'count optimal; secondary incomplete',papers=size,selected_indices=chosen,ids=[ids[i]for i in chosen],
      mean_info=round(float(np.mean(info[chosen])),4),min_info=int(min(info[chosen])),mean_similarity=round(float(np.mean(pairs)),4),min_similarity=round(float(min(pairs)),4),
      features_supported=len(covered),retained_feature_indices=covered,all_feature_counts=counts,tasks=dict(Counter(P[i][0]for i in chosen)),mip_gap=float(first.mip_gap))

scenarios=[]
for minimum,pairlimit,target,reps in [(14,.5,26,2),(14,.5,23,2),(14,.5,21,2),(14,.5,20,2),(13,.5,21,2),(13,.5,23,2),(13,.5,26,2),(14,.625,20,2),(13,.625,20,2),(13,.5,21,3),(14,.375,23,2),(14,.5,0,2),(14,.5,12,2),(14,.5,14,2),(14,.5,16,2),(13,.5,16,2),(13,.5,18,2),(14,.375,18,2),(14,.25,21,2),(13,.375,20,2)]:
    r=solve(minimum,pairlimit,target,reps);scenarios.append(r);print(json.dumps(r),flush=True)
(work/'coherent.json').write_text(json.dumps({'similarity':similarity.tolist(),'scenarios':scenarios,'feature_indices':ff,'definition':'Fraction of matching known D2-D9 primary classifications. D1 is excluded so clinical topics may differ; shared Not Reported values are not matches.'},indent=2),encoding='utf-8')
