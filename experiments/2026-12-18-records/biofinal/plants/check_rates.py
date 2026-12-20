"""Offline external curve tests. All choices and equality comparisons use exact rational data."""
from fractions import Fraction as Q
from pathlib import Path
import csv,math
from collections import defaultdict
from statistics import mean,median
from scipy.optimize import linprog
import numpy as np
ROOT=Path(__file__).resolve().parent
H=(1,3)
def save(name,rows):
    with (ROOT/name).open('w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=list(dict.fromkeys(k for r in rows for k in r)),lineterminator='\n')
        w.writeheader()
        for r in rows:w.writerow({k:float(v) if isinstance(v,Q) else v for k,v in r.items()})
def load():
    d=defaultdict(list)
    for row in csv.DictReader((ROOT/'cell_means.csv').open()):
        d[tuple(row[k] for k in ('study','site','location','variety'))].append(row)
    for k,rows in d.items():
        rates=[int(r['rate']) for r in rows]
        assert len(rows)==(5 if k[0]=='barley' else 6) and len(set(np.diff(rates)))==1 and min(np.diff(rates))>0
        meta=dict(study=k[0],site=k[1],location=k[2],variety=k[3],first_rate=rates[0],step=rates[1]-rates[0],n=sum(int(r['n_observed']) for r in rows))
        yield meta,[Q(r['mean']) for r in rows],rows

def absK(f):return max(abs(a-2*b+c) for a,b,c in zip(f,f[1:],f[2:]))
def sparse(x):
    return {i:v for i,v in enumerate(x) if i not in H}
def kmin(y):
    D=y[0]-2*y[2]+y[4]
    K=abs(D)/4
    if 5 in y:
        M=y[2]-3*y[4]+2*y[5]
        K=max(K,abs(M)/3,abs(M-D)/5)
    return K
def mids(y):return {i:(y[i-1]+y[i+1])/2 for i in H}
def exact(y,K):
    # residuals r1,r3 are twice the distance above the respective chords.
    D=y[0]-2*y[2]+y[4];m=mids(y)
    lo1=max(-K,-2*m[1]);lo3=max(-K,-2*m[3]);hi3=K
    if 5 in y:
        M=y[2]-3*y[4]+2*y[5]
        lo3=max(lo3,-2*K-M);hi3=min(hi3,2*K-M)
    assert lo1<=K and lo3<=hi3 and lo1+lo3<=2*K-D and K+hi3>=-2*K-D
    return {1:m[1]+min(K,2*K-D-lo3)/2,3:m[3]+min(hi3,2*K-D-lo1)/2}
def validate(y,K):
    # Independent numerical verification of kmin and exact upper envelopes.
    n=max(y)+1
    A=np.diff(np.eye(n),2,axis=0);A=np.vstack([A,-A])
    bounds=[(float(y[i]),float(y[i])) if i in y else (0,None) for i in range(n)]
    r=linprog([0]*n+[1],A_ub=np.c_[A,-np.ones(len(A))],b_ub=np.zeros(len(A)),bounds=bounds+[(0,None)],method='highs')
    assert r.success and abs(r.fun-float(kmin(y)))<1e-7
    for i,u in exact(y,K).items():
        r=linprog(-np.eye(n)[i],A_ub=A,b_ub=np.full(len(A),float(K)),bounds=bounds,method='highs')
        assert r.success and abs(-r.fun-float(u))<1e-7
def panels(y,K):
    m=mids(y)
    h=max(H,key=lambda i:m[i])
    ub={i:m[i]+K/2 for i in H}
    sharp=exact(y,K)
    b=max(y.values())
    return {'none':[],'one_low':[1],'one_high':[3],'one_midpoint':[h],'midpoint_cap':[i for i in H if ub[i]>b],
            'all_constraints':[i for i in H if sharp[i]>b],'all':[1,3]}
def score(f,g,panel):
    allowed=sorted([*sparse(f),*panel])
    a=max(allowed,key=f.__getitem__)
    return a,max(g)-g[a],g[a]
def summarise(detail):
    groups=defaultdict(list)
    for x in detail:
        for sub in ['all']+([x['subgroup']] if x['study']=='lupin92' else []):
            groups[(x['study'],x['test'],sub,x['cap_type'],x['rule'])].append(x)
    out=[]
    for (study,test,sub,kind,rule),rows in groups.items():
        out.append(dict(study=study,test=test,subgroup=sub,cap_type=kind,rule=rule,n=len(rows),extra=sum(r['calls'] for r in rows),hits=sum(r['hit'] for r in rows),mean_shortfall=mean(r['loss'] for r in rows),max_shortfall=max(r['loss'] for r in rows),mean_yield=mean(r['attained'] for r in rows)))
    return out

def run():
    allrows=list(load());meta91={t[0]['location'] for t in allrows if t[0]['study']=='lupin91'}
    k91=max(absK(f) for m,f,_ in allrows if m['study']=='lupin91')
    floors={s:max(kmin(sparse(f)) for m,f,_ in allrows if m['study']==s) for s in {x[0]['study'] for x in allrows}}
    details=[];caps=[];groups=defaultdict(list)
    for m,f,rows in allrows:
        s=m['study'];y=sparse(f)
        m['subgroup']='returning' if m['location'] in meta91 else 'new'
        K=floors[s];limits={'floor':K}
        if s=='lupin92':limits['prior_year']=max(k91,K)
        ktrue=absK(f)
        for name,k in limits.items():
            validate(y,k)
            idx=panels(y,k)
            midpoint=mids(y);r={i:2*(f[i]-midpoint[i]) for i in H}
            bd=exact(y,k)
            stats=dict(**m,cap_type=name,K=k,own_sparse_lower=kmin(y),actual_K=ktrue,exceeds_K=int(ktrue>k),chord_fail=sum(v>k for v in r.values()),sharp_fail=sum(f[i]>bd[i] for i in H),
                       skipped_chord_fail=sum(r[i]>k for i in H if i not in idx['midpoint_cap']),max_up_deviation=max(r.values())/2,
                       **{f'f{i}':v for i,v in enumerate(f)})
            caps.append(stats)
            groups[s,name].append(stats)
            for rule,panel in idx.items():
                a,loss,v=score(f,f,panel)
                details.append(dict(**m,test='same_mean',cap_type=name,rule=rule,calls=len(panel),chosen=m['first_rate']+a*m['step'],loss=loss,hit=int(loss==0),attained=v))
        if s=='lupin92' and all(r['complete3']=='1' for r in rows):
            a0=[Q(r['first_two']) for r in rows];b0=[Q(r['last']) for r in rows]
            mm=sparse(a0);ks=max(kmin(mm),k91)
            for rule,panel in panels(mm,ks).items():
                a,loss,v=score(a0,b0,panel)
                details.append(dict(**m,test='replicate3',cap_type='prior_or_local',rule=rule,calls=len(panel),chosen=m['first_rate']+a*m['step'],loss=loss,hit=int(loss==0),attained=v))
    report=[]
    for (s,name),z in groups.items():
        report.append(dict(study=s,cap_type=name,curves=len(z),ceiling=z[0]['K'],full_required=max(r['actual_K'] for r in z),
            curves_exceeding=sum(r['exceeds_K'] for r in z),chord_fail=sum(r['chord_fail'] for r in z),sharp_fail=sum(r['sharp_fail'] for r in z),skipped_chord_fail=sum(r['skipped_chord_fail'] for r in z),minimum_chord_cap=2*max(r['max_up_deviation'] for r in z)))
    brief=summarise(details)
    save('curve_check.csv',caps);save('curvature.csv',report);save('policies.csv',details);save('policy_summary.csv',brief)
    for r in report:print(' '.join(str(round(float(v),5) if isinstance(v,Q) else v) for v in r.values()))
    for r in brief:
        if r['subgroup']=='all':print(r['study'],r['test'],r['cap_type'],r['rule'],r['n'],r['extra'],r['hits'],round(float(r['mean_shortfall']),6))
if __name__=='__main__':run()
