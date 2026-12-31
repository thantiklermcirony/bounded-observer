"""R516 exploratory test of the information supplied by a mobile reference."""
from extract import ROOT, CAMPAIGNS, ARCHIVE
from stress import load, marks, report
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from hashlib import sha256
import numpy as np
import sys

assert sha256((ROOT/"ReferencePlan.md").read_bytes()).hexdigest()=="3668f523143c6d30e137f29a48a8eada16582afd4aac8019c29fdef7037e5569"


def tables(x):
    u=np.divide(x,np.abs(x),out=np.zeros_like(x),where=np.abs(x)>0)
    v=np.stack([u.real,u.imag],axis=-1)
    p=np.einsum('nbmip,nbmjq->nbijpq',v,v)/512
    return np.stack([p[:,:,[i for i in range(3) if i!=j],j].reshape(len(x),3,8) for j in range(3)],axis=2)


def gaps(x,ref):
    return ((x-ref[:,0])**2).sum(axis=2)-((x-ref[:,1])**2).sum(axis=2)


def train(t,y):
    return np.array([[np.stack([y[t[:,j]==b,j].mean(axis=0) for j in range(3)]) for b in (-1,1)]])


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    raw=Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest()==ARCHIVE
    with ZipFile(BytesIO(raw)) as z:
        data=[load(z,folder) for folder in CAMPAIGNS]
    features=[tables(x) for x,_,t in data]
    rng=np.random.default_rng(399)
    for k,(x,_,t) in enumerate(data):
        print(CAMPAIGNS[k])
        f=features[k]
        g=gaps(f[:,0],f[:,1:])
        print("Mobile B",report(t,g))
        print("Pooled B",report(t,gaps(f[:,0],f[:,1:].mean(axis=0,keepdims=True))))
        print("Other A",report(t,gaps(f[:,0],train(data[1-k][2],features[1-k][:,0]))))
        test=gaps(f[20:,0],train(t[:20],f[:20,0]))
        print("First 20 to last 20",marks(t[20:],test),"/60")
        phase=np.exp(2j*np.pi*rng.random((40,1,1,3)))
        # Independent conjugations on chosen channels and independent positive gains.
        y=np.where(rng.random((40,1,1,3))<.5,x.conj(),x)*phase*(1+rng.random((40,3,1,3)))
        h=tables(y)
        assert np.max(abs(gaps(h[:,0],h[:,1:])-g))<1e-13
        print("Per-job common orthogonal changes and gains preserved all mobile scores.")
