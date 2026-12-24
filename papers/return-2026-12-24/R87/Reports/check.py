"""Forecast six future self-reports. Print aggregates only. See Plan.md."""
import numpy as np
from scipy.io import loadmat
import hashlib,io,zipfile,sys
from pathlib import Path
SHA='bf32cccdc77a4fe8e0a4e14dbf015d1c2407c94e0d0fc3c826daa47f5acd175c'
def load(p):
    with p.open('rb') as stream:
        assert hashlib.file_digest(stream,'sha256').hexdigest()==SHA
    out=[]; old=[]
    with zipfile.ZipFile(p) as z:
        for name in sorted(n for n in z.namelist() if n.endswith('.mat')):
            mat=loadmat(io.BytesIO(z.read(name)),simplify_cells=True,variable_names=['data'])
            x=mat['data']['behavedata'][1:,:12].astype(float)
            assert np.array_equal(x[:,0],np.arange(1,151))
            ok=np.isfinite(x[:,9])
            assert np.all(np.isfinite(x[ok,7]))
            vals=x[ok,9]
            assert len(vals)>=22 and np.all((vals>=0)&(vals<=1))
            # Recheck the earlier contrast from the raw reported gamble values.
            zeros=ok&(x[:,6]==1)&np.isclose(x[:,7],0)
            a=x[zeros & (x[:,3]+x[:,4]<-1e-6),9]
            b=x[zeros & (x[:,3]+x[:,4]>1e-6),9]
            if len(a) and len(b): old.append(a.mean()-b.mean())
            out.append(vals)
    assert len(out)==50 and sum(map(len,out))==2976
    assert len(old)==40 and (np.array(old)>0).sum()==31
    print('archive: 50 people, 2976 reports. Earlier paired zero contrast: 31/40 positive, %.4f points'%(100*np.mean(old)))
    return out

def design(y,step=1,shape=False):
    X=[];Y=[]
    for t in range(16,len(y)-5,step):
        b=y[:t-6].mean()
        X.append(y[t-6:t]-b)
        Y.append(y[t:t+6]-b)
    X=np.array(X);Y=np.array(Y)
    if shape: X=X-X.mean(1,keepdims=True);Y=Y-Y.mean(1,keepdims=True)
    return X,Y
def test(pairs):
    out=[]
    for j,(A,B) in enumerate(pairs):
        train=[z for i,z in enumerate(pairs) if i!=j]
        X,Y=(np.vstack(r) for r in zip(*train))
        w=np.concatenate([np.ones(len(x))/len(x) for x,_ in train])
        x0=np.average(X,axis=0,weights=w);y0=np.average(Y,axis=0,weights=w)
        X=(X-x0)*np.sqrt(w[:,None]);Y=(Y-y0)*np.sqrt(w[:,None])
        G=np.linalg.lstsq(X,Y,rcond=1e-11)[0]
        V=np.linalg.svd(X@G,full_matrices=False)[2]
        # Independent eigenproblem on the weighted predicted second moments.
        C=(X@G).T@(X@G)
        assert np.allclose(np.flip(np.linalg.eigvalsh(C)),np.diag(V@C@V.T),rtol=1e-8,atol=1e-10)
        loss=[]
        for r in range(7):
            P=V[:r].T@V[:r]
            pred=(A-x0)@G@P+y0
            if r==0:assert np.allclose(pred,y0)
            if r==6:assert np.allclose(pred,(A-x0)@G+y0)
            loss.append(np.mean((pred-B)**2))
        last=np.linalg.lstsq(X[:,[-1]],Y,rcond=1e-11)[0]
        pred=(A-x0)[:,[-1]]@last+y0
        loss.append(np.mean((pred-B)**2))
        out.append(loss)
    return np.array(out)
def describe(pairs):
    scores=test(pairs)
    r=scores.mean(0)
    print('origins',sum(len(x) for x,y in pairs),'mean loss for 0,1,2,3,4,5,6,latest')
    print(' '.join('%.10f'%v for v in r))
    rng=np.random.default_rng(20261224)
    for old,new in ((0,1),(4,5),(7,6),(1,6)):
        d=scores[:,old]-scores[:,new]
        lo,hi=np.quantile(rng.choice(d,(20000,len(d))).mean(1),[.025,.975])
        print('%s to %d gain %+.10f interval %+.10f %+.10f better/worse/tied %d/%d/%d'%(
          'latest' if old==7 else str(old),new,d.mean(),lo,hi,sum(d>1e-12),sum(d< -1e-12),sum(np.abs(d)<=1e-12)))
    return r
if __name__=='__main__':
    if not __debug__:raise SystemExit('Run with assertions enabled.')
    arr=load(Path(sys.argv[1]) if len(sys.argv)>1 else Path('replication.zip'))
    for title,step,shape in [('primary',1,False),('spaced',6,False),('shape',1,True)]:
        print(title)
        pairs=[design(y,step,shape) for y in arr]
        r=describe(pairs)
        if shape:assert abs(r[5]-r[6])<1e-14
    print('PASS shared design checks, endpoints of rank curve and shape ceiling')
