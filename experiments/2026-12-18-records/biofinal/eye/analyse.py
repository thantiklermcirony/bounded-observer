"""Measure shared post-step passage times within a person and final input."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations,combinations
import numpy as np,pandas as pd,sys
from check import check
folder=Path(__file__).resolve().parent
out=folder/'results';out.mkdir(exist_ok=True)
tasks={43:(1,8,15),1:(43,36,29)}
variants='main 10ms 40ms persistent inner binocular mean session1 session2 individual'.split()
def discrepancy(T,verify=True):
    nums=[[Q(str(t)) for t in row] for row in T]
    opt={4:Q(0),6:Q(0)}
    perms=list(permutations(range(3)))
    for a,b in combinations(perms,2):
        n=2*sum(i!=j for i,j in zip(a,b))
        v=abs(sum(nums[i][a[i]]-nums[i][b[i]] for i in range(3)))/n
        opt[n]=max(opt[n],v)
    bound=max(opt.values())
    if verify:
        starts=list('ABC');marks=list('123')
        obs=[(x,y,nums[i][j])for i,x in enumerate(starts) for j,y in enumerate(marks)]
        assert check((starts,marks,obs),bound)['feasible']
        assert bound==0 or not check((starts,marks,obs),bound-Q(1,100))['feasible']
    return float(opt[4]),float(opt[6]),float(bound)
def summarize(z,width,ms,kind='median'):
    # z is trial x sample, oriented so positive changes denote recovery toward a mark.
    y=(np.mean if kind=='mean' else np.median)(z,axis=0)
    baseline=np.median(y[:125])
    bins=y[125:125+ms//2].reshape(-1,width//2).mean(1)
    return baseline,bins
def first(bins,marks,width,hold=1):
    reached=bins[:,None]>=marks[None,:]
    if hold>1:reached=np.lib.stride_tricks.sliding_window_view(reached,hold,axis=0).all(-1)
    k=np.argmax(reached,axis=0)
    # First sample at 0 ms. Last sample in the first 20 ms bin is 18 ms.
    return np.where(reached.any(0),k*width+width/2-1,np.nan)
def evaluate(groups,target,variant,detail,profiles,ident):
    sign=1 if target==1 else -1
    horizon=5000 if target==1 else 2000
    width={'10ms':10,'40ms':40}.get(variant,20)
    frac=np.array([.3,.5,.7]if variant=='inner'else[.2,.5,.8])
    hold=3 if variant=='persistent'else 1
    groups=[z*sign for z in groups]
    r=dict(unit=ident,final=target,variant=variant,n_large=len(groups[0]),n_mid=len(groups[1]),n_small=len(groups[2]),status='complete')
    if min(map(len,groups))<(2 if variant.startswith('session') else 3):return {**r,'status':'too_few'}
    curves=[summarize(z,width,horizon,variant)for z in groups]
    lo=max(q[0] for q in curves);hi=min(q[1].max()for q in curves)
    r['span_mm']=hi-lo
    if hi<=lo:return {**r,'status':'no_overlap'}
    marks=lo+(hi-lo)*frac
    r.update({f'mark{i+1}_mm':h*sign for i,h in enumerate(marks)})
    T=[]
    for k,((b,curve),group) in enumerate(zip(curves,groups)):
        if variant=='individual':
            vals=np.array([first(summarize(z[None],width,horizon)[1],marks,width)for z in group])
            vals=vals[np.isfinite(vals).all(1)]
            if len(vals)<max(2,len(group)/2):return {**r,'status':'too_few_crossings'}
            times=np.median(vals,axis=0)
        else:times=first(curve,marks,width,hold)
        T.append(times)
        if variant=='main':
            profiles.append([ident,target,tasks[target][k],len(group),b*sign,*list(curve*sign)])
            middle=first(curve,marks,width)
            for j,z in enumerate(group):
                individual=first(summarize(z[None],width,horizon)[1],marks,width)
                detail.append([ident,target,tasks[target][k],j+1,*individual])
    T=np.array(T)
    if not np.isfinite(T).all():return {**r,'status':'not_reached'}
    e4,e6,e=discrepancy(T)
    r.update(e4=e4,e6=e6,emin=e)
    for j,label in enumerate(['large','mid','small']):
        r.update({label+str(i+1):x for i,x in enumerate(T[j])})
        r['pass_'+label]=T[j,2]-T[j,0]
    r['large_minus_small']=r['pass_large']-r['pass_small']
    return r
def repetition(z,ms,marks):
    if len(z)<4:return []
    # Split into nearly balanced halves within a single starting condition, fixed chronological alternation.
    a,b=[first(summarize(u,20,ms)[1],marks,20)for u in [z[::2],z[1::2]]]
    if np.isfinite([a,b]).all():return [a[-1]-a[0],b[-1]-b[0],abs((a[-1]-a[0])-(b[-1]-b[0])),np.ptp(a-b)/4]
    return []
def run(file):
    w=np.load(file)
    d=pd.DataFrame({name:w[name]for name in ['unit','session','trial','step','prior','final','validL','validR']})
    d['valid']=d.validL|d.validR;d['both']=d.validL&d.validR
    d.groupby(['unit','session','prior','final']).agg(total=('valid','size'),usable=('valid','sum'),both=('both','sum')).to_csv(out/'coverage.csv')
    y=(np.where(w['validL'][:,None],w['diam_L'].astype(float),0)+np.where(w['validR'][:,None],w['diam_R'].astype(float),0))/np.maximum(1,w['validL'].astype(int)+w['validR'].astype(int))[:,None]
    rows=[];details=[];profiles=[];splits=[]
    for unit in sorted(d.unit.unique()):
        for target,starts in tasks.items():
            for variant in variants:
                ok=(d.unit==unit)&(d.final==target)&(d.both if variant=='binocular' else d.valid)
                if variant.startswith('session'):ok&=d.session==int(variant[-1])
                groups=[]
                for s in starts:
                    indices=d.loc[ok&(d.prior==s)].sort_values(['session','trial','step']).index
                    groups.append(y[indices])
                r=evaluate(groups,target,variant,details,profiles,unit)
                rows.append(r)
                if variant=='main'and r['status']=='complete':
                    sign=1 if target==1 else -1
                    marks=sign*np.array([r[f'mark{j}_mm']for j in [1,2,3]])
                    for s,z in zip(starts,groups):
                        stats=repetition(sign*z,5000 if target==1 else 2000,marks)
                        splits.append([unit,target,s,len(z),*stats])
    r=pd.DataFrame(rows)
    r.to_csv(out/'durations.csv',index=False)
    pd.DataFrame(details,columns='unit final prior within_cell crossing1 crossing2 crossing3'.split()).to_csv(out/'individual.csv',index=False)
    pd.DataFrame(profiles,columns=['unit','final','prior','trials','pre_mm']+[f'ms_{k*20+9}'for k in range(250)]).to_csv(out/'median_profiles.csv',index=False,float_format='%.17g')
    split=pd.DataFrame(splits,columns='unit final prior n halfA halfB absolute_gap e_pair'.split())
    split.to_csv(out/'repeats.csv',index=False)
    rows=[]
    for (v,f),g in r.groupby(['variant','final']):
        c=g[g.status=='complete']
        rows.append([v,f,len(c),c.emin.median(),c.emin.min(),c.emin.max(),int((c.e6>c.e4).sum()),*(int((c.emin>e).sum())for e in [10,25,50,100]),c.large_minus_small.median(),int((c.large_minus_small<0).sum()),int((c.large_minus_small>0).sum())])
    stats=pd.DataFrame(rows,columns='variant final complete median_e min_e max_e six_strict above10 above25 above50 above100 median_difference faster slower'.split())
    stats.to_csv(out/'summary.csv',index=False)
    print(stats.round(2).to_string(index=False))
    print(r[r.variant=='main'][['unit','final','status','span_mm','e4','e6','emin','pass_large','pass_mid','pass_small']].round(3).to_string(index=False))
    print(split.groupby('final').agg(sets=('prior','size'),measured=('absolute_gap','count'),median_gap=('absolute_gap','median'),median_error=('e_pair','median')))
if __name__=='__main__':run(Path(sys.argv[1])if len(sys.argv)>1 else folder/'raw/transitions.npz')
