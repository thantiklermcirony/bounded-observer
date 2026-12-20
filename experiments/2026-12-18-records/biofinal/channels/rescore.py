"""Independent nested search verification. Run next to nested.csv or pass the directory.
Uses only the supplied number tables. No import of the original fitting code.
"""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[v]='1'
import csv,sys,itertools
from pathlib import Path
import numpy as np
from scipy.linalg import lstsq
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
def load(name):
    with (root/name).open(newline='') as f:return list(csv.DictReader(f))
clerx=load('currents.csv')
# Stored Clerx numbers are in 1e-6 nA. Convert to pA.
values=np.asarray([[int(r['y'+str(t)])/1000 for t in range(10,200,5)] for r in clerx])
cells=np.array([int(r['cell']) for r in clerx])
prots=np.array([int(r['protocol']) for r in clerx])
assert len(values)==327 and values.shape[1]==38 and np.isfinite(values).all()
assert all(float(r['duration_ms'])>=500 for r in clerx)
labels=list(itertools.product(range(1,10),range(1,5)))
cases={(i,j):np.flatnonzero((cells==i)&(prots==j)) for i,j in labels}
assert all(len(z) for z in cases.values())
def training(skipc,skipp):
    # Set difference of row identities instead of filtering a combined table.
    idx=sorted(i for (u,v),rows in cases.items() if u not in skipc and v not in skipp for i in rows)
    assert not set(cells[idx])&set(skipc) and not set(prots[idx])&set(skipp)
    return values[idx]
def refit(a,model):
    offset,lam,bins=model
    x=a[:,bins]
    y=a[:,10:]
    scale=np.sum((x-(x.mean(axis=0) if offset else 0))**2)
    if offset:x=np.column_stack((x,np.ones(len(x))))
    if lam:
        penalty=np.zeros((len(bins),x.shape[1]))
        penalty[:,:len(bins)]=np.eye(len(bins))*np.sqrt(lam*scale)
        x=np.vstack([x,penalty])
        y=np.vstack([y,np.zeros((len(bins),28))])
    # QR least squares on augmented rows. Intercept never penalised.
    beta,_,rank,_=lstsq(x,y,lapack_driver='gelsy',check_finite=False)
    assert rank==x.shape[1]
    return beta
def predict(prefix,model,coef):
    assert prefix.shape[1]==10
    x=prefix[:,model[2]]
    if model[0]:x=np.column_stack((x,np.ones(len(x))))
    return x@coef
def configs(k):
    return list(itertools.product([0,1],[0.,.00001,.001,.01],itertools.combinations(range(10),k)))
def kemp():
    r=load('external/kemp5.csv')
    d={}
    for i in range(1,6):
        rows=[a for a in r if int(a['cell'])==i]
        assert [int(a['start_ms']) for a in rows]==list(range(10,200,5))
        d[i]=np.array([[float(a['negative_pA']) for a in rows]])
    return d
def inner(k):
    alternatives=configs(k)
    # A pair of omitted cells and protocols defines one shared training split for four
    # possible choices of inner and outer tests. No held-out row enters a fit.
    errors={a:[] for a in labels+[(0,0)]}
    for nc in [1,2]:
        for cs,ps in itertools.product(itertools.combinations(range(1,10),nc),itertools.combinations(range(1,5),nc)):
            a=training(cs,ps)
            pairs=list(itertools.product(cs,ps))
            ids=np.concatenate([cases[u] for u in pairs])
            q=values[ids]
            cuts=np.cumsum([len(cases[u]) for u in pairs])
            err=np.empty((len(alternatives),len(pairs)))
            for r,m in enumerate(alternatives):
                fitted=refit(a,m)
                e=abs(predict(q[:,:10],m,fitted)-q[:,10:]).mean(1)
                start=0
                for pos,stop in enumerate(cuts):
                    err[r,pos]=e[start:stop].mean()
                    start=stop
            for b,(i,j) in enumerate(pairs):
                outer=(0,0) if nc==1 else (sum(cs)-i,sum(ps)-j)
                errors[outer].append(err[:,b].copy())
    out={}
    for u,score in errors.items():
        assert len(score)==(36 if u==(0,0) else 24)
        means=np.mean(score,axis=0)
        h=np.argmin(means)
        out[u]=(alternatives[h],means[h])
    return out
def run():
    reported=load('nested.csv')
    assert len(reported)==123
    results={}; diffs=[]
    ext=kemp()
    for k in [1,2,10]:
        selection=inner(k)
        for item in reported:
            if int(item['bins'])!=k:continue
            i=int(item['cell']);j=int(item['protocol'])
            outer=(i,j) if j else (0,0)
            m,train=selection[outer]
            actual=(int(item['intercept']),float(item['penalty']),tuple((int(b)-10)//5 for b in item['starts_ms'].split()))
            assert actual==m,(actual,m,i,j)
            coef=refit(training([outer[0]],[outer[1]]),m)
            test=values[cases[i,j]] if j else ext[i]
            pred=predict(test[:,:10],m,coef)
            score=abs(pred-test[:,10:]).mean()
            diffs.append([abs(train-float(item['train_mae'])),abs(score-float(item['test_mae']))])
            results[i,j,k]=score
        print('Verified all selections for',k,'input bins',flush=True)
    assert len(results)==123 and np.max(diffs)<1e-7
    print('Maximum absolute error discrepancy, in pA, inner and outer:',np.max(diffs,axis=0))
    for name,cellset,plist in [('Clerx',range(1,10),range(1,5)),('Kemp',range(1,6),[0]),('Kemp 1,2,4',[1,2,4],[0])]:
        t=np.array([[np.mean([results[i,j,k] for j in plist]) for k in [1,2,10]] for i in cellset])
        print(name,'mean errors, pA',t.mean(0),'two vs one %',100*(1-t[:,1].mean()/t[:,0].mean()),'wins',sum(t[:,1]<t[:,0]),'two vs ten wins',sum(t[:,1]<t[:,2]))
if __name__=='__main__':run()
