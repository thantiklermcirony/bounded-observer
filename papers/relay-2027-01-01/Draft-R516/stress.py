"""R516 secondary controls. Supply the original zip as the only argument."""
from extract import BASE, ARCHIVE, ROOT, CAMPAIGNS
from hashlib import sha256
from zipfile import ZipFile
from itertools import permutations
from io import BytesIO
from pathlib import Path
import json, sys
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions.")
assert sha256((ROOT/"StressPlan.md").read_bytes()).hexdigest()=="a08d2fa90dbbfd8815d71384464349d5b70b11c9241298ae32290c07bb52fd99"
N=19999


def load(z,folder):
    arrays=[]
    cfg=json.loads(z.read(BASE+folder+"/campaign.json"))
    for j in range(40):
        with np.load(BytesIO(z.read(BASE+folder+f"/pair{j:03d}.npz")),allow_pickle=False) as d:
            arrays.append([d[k].astype(np.complex128) for k in
                          ("A__c","B__ctrl_u0__c1","B__ctrl_u1__c1","B__cal0__c","B__cal1__c")])
    x=np.array(arrays)
    def center(i):
        return np.median(x[:,i].real,axis=(0,1))+1j*np.median(x[:,i].imag,axis=(0,1))
    return x[:,:3,::2]-x[:,:3,1::2],center(4)-center(3),np.array(cfg["secret_bits"])*2-1


def marks(t,s):
    return (1+np.sign(s)*t).sum()/2


def report(t,s):
    return "%.1f/120 [%.1f, %.1f, %.1f]"%(marks(t,s),*[marks(t[:,i],s[:,i]) for i in range(3)])


def rollcheck(t,r,q,rng):
    counts=np.zeros(N,dtype=int)
    score=[]
    for j in range(40):
        shifts=np.column_stack([np.zeros(N,dtype=int),rng.integers(0,512,(N,2))])
        # Relative offsets. Cross-product sum C_ik = sum R_i(m) I_k(m+d_i-d_k)
        c=np.zeros((N,3),dtype=np.int64)
        orig=np.zeros(3,dtype=np.int64)
        for i,k in permutations(range(3),2):
            a,b=r[j,:,i],q[j,:,k]
            seq=np.correlate(np.r_[b,b[:-1]],a,"valid")
            c[:,k]+=seq[(shifts[:,i]-shifts[:,k])%512]
            orig[k]+=seq[0]
        for n in range(2):
            rr=np.stack([np.roll(r[j,:,k],shifts[n,k]) for k in range(3)],axis=1)
            qq=np.stack([np.roll(q[j,:,k],shifts[n,k]) for k in range(3)],axis=1)
            m=rr.T@qq
            assert (m.sum(axis=0)-np.diag(m)==c[n]).all()
        counts+=(1+np.sign(c)*t[j]).sum(axis=1)
        score.append(orig)
    obs=marks(t,np.stack(score))
    extreme=int((counts>=2*obs).sum())
    print("I observed",obs,"surrogate average %.4f"%(counts.mean()/2),"max",counts.max()/2,
          "extreme",extreme,"of",N,"plus-one p %.7g"%((extreme+1)/(N+1)))


def features(x):
    u=np.divide(x,np.abs(x),where=np.abs(x)>0,out=np.zeros_like(x))
    m=(u*u).mean(axis=2)
    w=np.zeros_like(m)
    for i,j in permutations(range(3),2):
        U=(u[...,i]*u[...,j].conj()).mean(axis=2)
        V=(u[...,i]*u[...,j]).mean(axis=2)
        w[...,j]+=U*V.conj()
    return w*m,abs(m)


if __name__=="__main__":
    raw=Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest()==ARCHIVE
    with ZipFile(BytesIO(raw)) as z:
        info=[load(z,name) for name in CAMPAIGNS]
    rng=np.random.default_rng(516)
    feats=[features(x) for x,axis,t in info]
    for k,(x,axis,t) in enumerate(info):
        print(CAMPAIGNS[k])
        d=x[:,0]/axis
        r=np.sign(d.real).astype(np.int64)
        q=np.sign(d.imag).astype(np.int64)
        for name,v in (("local mixed",r*q),("R only",r),("I only",q)):
            print(name,report(t,v.sum(axis=1)))
        rollcheck(t,r,q,rng)
        d2=features(x*np.array([1.23+2.1j,-4j,-.42+.26j]))
        for a,(f,g) in enumerate(zip(feats[k],d2)):
            assert np.max(abs(f-g))<1e-12
            for h in [k,1-k]:
                p=feats[h][a][:,1:].mean(axis=0)
                y=abs(f[:,0]-p[0])-abs(f[:,0]-p[1])
                print(("W","abs M")[a],("own" if h==k else "other"),report(t,y))
