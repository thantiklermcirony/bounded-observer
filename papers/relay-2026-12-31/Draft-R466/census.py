"""R466. Simulate the last first hit and discrete aliasing."""
import numpy as np
from wave import A,V,prob,tensor

rng=np.random.default_rng(4664)
tr=np.trace(A,axis1=1,axis2=2)
B=np.trace(tensor())
weak=np.argmin(tr)
d=2
beta=.05
K=len(A)
rep=512
print("active ports",K,"weakest trace",round(tr.min(),6),"B",round(B,4))
seen=np.zeros((rep,K),dtype=bool)
T=np.zeros(rep,dtype=int)
limit=int(np.ceil(beta*d/(2*tr.min())))-1
early=0.
for j in range(1,50001):
    # All turns use a dyadic denominator exceeding the trial number.
    m=2**j.bit_length()
    ids=np.flatnonzero(T==0)
    if not len(ids): break
    z=rng.integers(0,m,len(ids))
    axes=rng.integers(0,3,len(ids))
    k=np.eye(3)[axes]*(2*np.pi*z/m)[:,None]
    p=np.trace(prob(k,ports=True),axis1=-2,axis2=-1)/d
    assert p.min()>-1.e-12 and p.sum(1).max()<1+1.e-12
    hit=(rng.random((len(ids),1))>=p.cumsum(1)).sum(1)
    ok=hit<K
    seen[ids[ok],hit[ok]]=True
    T[ids[seen[ids].all(1)]]=j
    if j<=limit:
        grid=2*np.pi/m*np.arange(m)
        points=(np.eye(3)[:,None,:]*grid[None,:,None]).reshape(-1,3)
        avg=np.trace(prob(points,ports=True),axis1=-2,axis2=-1).mean(0)/d
        assert np.all(avg<=2*tr/d+1.e-12)
        early+=avg[weak]
assert T.min()>0 and early<=beta+1.e-10
R=np.sqrt(2*B*T/(beta*d))
print("512 last first hits, min, median, max",int(T.min()),float(np.median(T)),int(T.max()))
print("early-event union bound %.7f, budget %.3f"%(early,beta))
print("radius misses",np.sum(R<np.linalg.norm(V,axis=1).max()),"median radius %.2f"%np.median(R))
# Any finite digital menu can be aliased once no displacement promise remains.
n=4
for power in [2,4,6,8,10]:
    x=V.copy()
    x[weak,0]+=n*2**power
    y=rng.integers(0,2**power,(40,3))
    assert np.array_equal(y@V.T%(2**power),y@x.T%(2**power))
    assert np.array_equal(V%n,x%n)
    assert np.trace(tensor(x,A))>B
print("Five digital alias menus matched exactly, with last trace %.3f"%np.trace(tensor(x,A)))
