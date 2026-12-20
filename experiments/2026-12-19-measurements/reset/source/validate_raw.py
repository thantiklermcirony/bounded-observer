"""Independent raw-shot validation using campaign and pair metadata only."""
import numpy as np
from pathlib import Path
import hashlib, json
from fractions import Fraction
import sys
root = Path(sys.argv[1])
ids, hashes = set(), set()
def read(sub):
    path = root/sub
    meta=json.loads((path/'campaign.json').read_text())
    assert meta['dry_run'] is False and meta['backend']=='ibm_kingston' and meta['physical_qubits']==[48,49,50]
    assert meta['shots']==1024 and meta['pairs']==meta['completed_pairs']==len(list(path.glob('pair*.npz')))==40
    vals=[]
    for i in range(40):
        f=path/f'pair{i:03}.npz'
        entry=json.loads(f.with_suffix('.json').read_text())
        job=entry['B']['job_id']
        digest=hashlib.sha256(f.read_bytes()).hexdigest()
        assert job and job not in ids and digest not in hashes and entry['pair']==i
        ids.add(job)
        hashes.add(digest)
        with np.load(f) as data:
            d={k:a.astype(np.complex128) for k,a in data.items()}
        assert all(a.shape==(1024,3) and np.isfinite(a).all() for a in d.values())
        z0,z1=[np.median(x.real,0)+1j*np.median(x.imag,0) for x in [d['B__cal0__c'],d['B__cal1__c']]]
        assert (z0!=z1).all()
        vals.append([[((d[f'B__ctrl_u{h}__c{c}']-z0)/(z1-z0)).real for h in range(2)] for c in [1,2]])
    return np.array(vals).transpose(1,4,0,2,3)

A=read('zero_iq/20261107T073452Z')
B=read('zero_iq_energy_matched/20261107T075634Z')
maps=np.array([list(map(int,f'{i:04b}')) for i in range(8)]+[[0,1,2,3],[0,1,0,2]])
print('Codes',maps.tolist())
np.set_printoptions(precision=12)
def margins(x,y):
    n=np.bincount(x,minlength=4).tolist()
    c=np.bincount(x[y],minlength=4).tolist()
    sign=[1,-1,-1,1]
    lo=max(-v if s==1 else v-m for v,m,s in zip(c,n,sign))
    hi=min(m-v if s==1 else v for v,m,s in zip(c,n,sign))
    best=set()
    for delta in range(lo,hi+1):
        k=[v+delta*s for v,s in zip(c,sign)]
        scores=[]
        for mask in maps[:8].tolist():
            scores.append(sum(Fraction(sum(v for v,b in zip(k,mask) if b==i)**2,sum(m for m,b in zip(n,mask) if b==i)) for i in set(mask)))
        best.update(i for i,s in enumerate(scores) if s==max(scores))
    print('exact margins',hi-lo+1,best)

def check(train,test,t):
    s=[];null=[];contributions=[]
    def inputs(d):
        m,y=d>t
        x=m+np.array([0,2])[None,:,None]
        return x.ravel(),y.ravel()
    for q in range(3):
        x,y=inputs(train[:,q]);u,v=inputs(test[:,q])
        def fit(a):
            labels=a[x]
            return np.array([y[labels==g].mean() if (labels==g).any() else y.mean() for g in a])
        p=np.array([fit(a) for a in maps])
        trainloss=((p[:,x]-y)**2).mean(1)
        select=trainloss[:8].argmin()
        base=3 if trainloss[3]<trainloss[5] else 5
        order=[base,select,8,9,3,5,0]
        pred=p[order][:,u]
        jobloss=((pred-v)**2).reshape(len(order),40,-1).mean(2)
        s.append(jobloss)
        mu=v.reshape(40,2,1024).mean(2,keepdims=True)
        z=pred.reshape(len(order),40,2,1024)
        null.append((z*z+mu*(1-2*z)).mean((1,2,3)))
        if t==.5:
            print(q+48,'train',base,select,'test gains',jobloss[0].mean()-jobloss.mean(1))
            print('test Y1,total by HM',np.bincount(u[v]),np.bincount(u))
            margins(x,y)
            delta=(pred[0]-v)**2-(pred[2]-v)**2
            contributions.append(np.bincount(u,weights=delta,minlength=4)/len(u))
    if contributions:
        print('both vs base Brier gain, contributions by HM',np.mean(contributions,axis=0))
    loss=np.mean(s,0)
    gain=loss[0]-loss
    print(t,'losses',loss.mean(1),'gain',gain.mean(1),'positive jobs',(gain>0).sum(1),'sd',gain.std(1,ddof=1))
    print('permuted',np.mean(null,0)[0]-np.mean(null,0))
for train,test in [(A,B),(B,A)]:
    for t in (.5,.45,.55):
        check(train,test,t)
