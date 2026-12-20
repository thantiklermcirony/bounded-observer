"""Score aggregate tables using integer model selection. Only Python 3.10+ stdlib."""
from collections import defaultdict,Counter
from pathlib import Path
from itertools import product
from statistics import mean,stdev
import csv, sys
names=['n00','n01','n10','n11','y00','y01','y10','y11']
forms=[format(j,'04b') for j in range(8)]
sets={s:tuple(i for i,v in enumerate(s) if v=='1') for s in forms}
def records(path):
    with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(path,rows):
    with open(path,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader();w.writerows(rows)
def num(r):
    a=tuple(int(r[k]) for k in names)
    if not all(0<=v<=n for n,v in zip(a[:4],a[4:])) or sum(a[:4])<=0:raise ValueError(a)
    return a
def add(rows):return tuple(map(sum,zip(*rows)))
def constant(a):return sum(a[4:])/sum(a[:4])
def rates(a,mask):
    counts=defaultdict(int);y=defaultdict(int)
    for c,n,v in zip(mask,a[:4],a[4:]):counts[c]+=n;y[c]+=v
    return [y[c]/counts[c] if counts[c] else constant(a) for c in mask]
def loss(a,p):
    return sum(v*(1-f)**2+(n-v)*f*f for n,v,f in zip(a[:4],a[4:],p))/sum(a[:4])
def coefficients(a):
    # Score each binary partition by N^2 times the training Brier improvement.
    # Let z vary subject to fixed pairwise margins. q = [u+z,v-z,w-z,z].
    n=a[:4];y=a[4:];N=sum(n);Y=sum(y)
    u,v,w=y[0]-y[3],y[1]+y[3],y[2]+y[3]
    base=[u,v,w,0];sign=[1,-1,-1,1]
    lo=max(0,-u,v-n[1],w-n[2])
    hi=min(n[3],n[0]-u,v,w)
    if not lo<=y[3]<=hi:raise ValueError(a)
    cf=[]
    for m,subset in sets.items():
        s=sum(n[i] for i in subset)
        b=N*sum(base[i] for i in subset)-s*Y
        c=N*sum(sign[i] for i in subset)
        den=s*(N-s)
        cf.append((b,c,den) if den else (0,0,1))
    return cf,lo,hi
def winners(cf,z):
    # Compare fractions by integer cross products. Preserve all exact ties.
    top=-1;denom=1;best=[]
    for k,(u,v,d) in enumerate(cf):
        num=(u+v*z)**2
        cmp=num*denom-top*d
        if cmp>0:top=num;denom=d;best=[forms[k]]
        elif cmp==0:best.append(forms[k])
    return best
def select(a):
    cf,lo,hi=coefficients(a)
    chosen=winners(cf,a[7])[0]
    u,v,d=cf[3];h=(u+v*a[7])**2
    u,v,e=cf[5];m=(u+v*a[7])**2
    single='0011' if h*e>m*d else '0101'
    candidates=set()
    for z in range(lo,hi+1):candidates.update(winners(cf,z))
    return chosen,single,lo,hi,sorted(candidates)
def forecasts(a):
    opt,single,lo,hi,cs=select(a)
    m={'base':'0000','H':'0011','M':'0101','single':single,'code':opt,'full':'0123'}
    return {k:rates(a,mask) for k,mask in m.items()},dict(mask=opt,baseline=single,z=a[7],lo=lo,hi=hi,possible='|'.join(cs),n_possible=len(cs))
def scores(p,b):
    losses={k:loss(b,x) for k,x in p.items()}
    return {**{'loss_'+k:v for k,v in losses.items()},
        **{i+'_vs_'+j:1e6*(losses[j]-losses[i]) for i,j in
          [('code','single'),('code','H'),('code','M'),('full','single'),('full','code'),('full','H'),('full','M'),('H','base'),('M','base')]}}
def evaluate(a,b):
    p,c=forecasts(a)
    return {**c,**scores(p,b)}
def grouped_detail(rows):
    data=defaultdict(dict)
    keys='device snapshot channel orientation features'.split()
    for r in rows:
        k=tuple(r[s] for s in keys);h=int(r['half'])
        if h in data[k]:raise ValueError(k)
        data[k][h]=num(r)
    out=[]
    for k,d in sorted(data.items()):
        assert set(d)=={0,1} and sum(d[0][:4])==sum(d[1][:4])
        for half in (0,1):
            out.append({**dict(zip(keys,k)),'train':half,'n_test':sum(d[1-half][:4]),**evaluate(d[half],d[1-half])})
    return out
def by_snapshot(rows):
    data=defaultdict(list)
    keys='device orientation features train snapshot'.split()
    for r in rows:data[tuple(r[k] for k in keys)].append(r)
    out=[]
    for key,rr in sorted(data.items()):
        out.append({**dict(zip(keys,key)), 'channels':len(rr),'record_channels':sum(r['n_test'] for r in rr),
         'same':sum(r['mask']==r['baseline'] for r in rr),'ambiguous':sum(r['n_possible']>1 for r in rr),
         **{s:mean(r[s] for r in rr) for s in rr[0] if '_vs_' in s or s.startswith('loss_')}})
    return out
def overview(snap):
    data=defaultdict(list)
    keys='device orientation features train'.split()
    for r in snap:data[tuple(r[k] for k in keys)].append(r)
    out=[]
    for key,rr in sorted(data.items()):
        d=[r['code_vs_single'] for r in rr]
        out.append({**dict(zip(keys,key)), 'snapshots':len(rr),'channels':sum(r['channels'] for r in rr),
             'test_records_including_channels':sum(r['record_channels'] for r in rr),
             'same':sum(r['same'] for r in rr),'ambiguous':sum(r['ambiguous'] for r in rr),
             'positive':sum(x>1e-8 for x in d),'negative':sum(x< -1e-8 for x in d),
             'min':min(d),'max':max(d),**{s:mean(r[s] for r in rr) for s in rr[0] if '_vs_' in s or s.startswith('loss_')}})
    return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    for dataset in sys.argv[1:]:
        out=grouped_detail(records(dataset+'_counts.csv'));snap=by_snapshot(out);stats=overview(snap)
        for name,rows in [('detail',out),('snapshots',snap),('overview',stats)]:save(dataset+'_'+name+'.csv',rows)
        for v in stats:print(*(f'{v[k]:.2f}' if isinstance(v[k],float) else v[k] for k in 'device orientation features train snapshots channels same ambiguous positive negative code_vs_single full_vs_single'.split()))
