"""R468. Test weights at the threshold and the stable grid kernel."""
import numpy as np
from tick import quat

def kernel(m,y):
    def fejer(t):
        a=np.arange(1,t)
        return 1+2*np.sum((1-a/t)*np.cos(y[...,None]*a),axis=-1)
    return 2*fejer(2*m)-fejer(m)
rng=np.random.default_rng(4685)
p=rng.uniform(-np.pi,np.pi,(50,3))
for m in [1,2,4,8]:
    n=4*m
    x=np.arange(n)*2*np.pi/n
    F=kernel(m,p[...,None]-x)/n
    assert abs(F).sum(-1).max()<=3
    for a in range(-m,m+1):
        assert np.max(abs(F@np.exp(1j*a*x)-np.exp(1j*a*p)))<1.e-12
    y=quat(np.moveaxis(np.indices((n,n,n)),0,-1)*2*np.pi/n)
    est=np.einsum('ti,tj,tk,ijkq->tq',F[:,0],F[:,1],F[:,2],y,optimize=True)
    err=np.linalg.norm(est-quat(p),axis=-1).max()
    print("side",n,"max sample error at 50 off-grid positions %.7f"%err)
assert err<.005
print("Cross-term bound, without the common smooth cutoff constant")
for power,logpower in [(2,0),(3,0),(3,1),(3,2),(4,0)]:
    costs=[]
    for n in [4,16,64,256]:
        j=np.arange(n,dtype=float)
        b=2**((3-power)*j)/(1+j)**logpower
        a=b/b.sum()
        # Sum of upper-triangular cross terms, including the diagonal.
        total=sum((a[t]/b.sum())*(8/7)*(1-8.**(-t-1)) for t in range(n))
        assert total<=8/(7*b.sum())*(1+1.e-13)
        costs.append("%.6g"%total)
    print("power",power,"log power",logpower," ".join(costs))
print("The bounds for the last two cases need not tend to zero.")
