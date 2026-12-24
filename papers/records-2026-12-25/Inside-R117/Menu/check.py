"""Tests the finite alphabet bound, explicit swaps and the blind phase control."""
from math import log2,pi,cos,sin,sqrt,ceil,log1p,log,fsum
import numpy as np
rng=np.random.default_rng(117)
def entropy(vals):return fsum(-x*log2(x) for x in vals if x>0)
def deficit(a,b):return .5*(1-sqrt(max(0,1-(a*b)**2)))
def branches(v,w):
    angles=pi/8+pi/4*np.array([v,w])
    return np.array([np.cos(angles),np.sin(angles)])
def ledger(x,r,m,v,w):
    q=branches(v,w)**2
    star=sin(pi*(v-w)/8)**2
    bins=np.floor(x).astype(np.int64)
    loss=0
    chain=0
    for h in range(m):
        n=2**h
        y=np.bincount(bins%(2*n),weights=r,minlength=2*n)
        H=entropy(y)-entropy(y[n:]+y[:n])
        chain+=H
        err=0
        for f,g in q:
            z=0
            for u,t in zip(y[:n],y[n:]):
                if u+t==0:continue
                a=(f-g)/(f+g);b=(u-t)/(u+t)
                z+=(u+t)*deficit(a,b)
                assert deficit(a,b)+1e-13>=deficit(a,1)*(1-entropy([(1+b)/2,(1-b)/2]))
            err+=z*(f+g)/2
        assert err+1e-13>=star*(1-H)
        loss+=err
    assert abs(chain-entropy(y))<1e-11
    assert loss+1e-11>=star*(m-log2(len(r)))
    return loss
for _ in range(800):
    d=int(rng.integers(1,21))
    r=rng.random(d);r/=r.sum()
    x=rng.uniform(-72,93,d)
    ledger(x,r,int(rng.integers(1,8)),*sorted(rng.uniform(0,1,2)))
print("800 irregular clock spectra, entropy sums and bin costs passed.")
# Explicit path, witness and clock state. A spectator logical factor can be appended.
for L in range(6):
    d=2**L
    for m in (1,3,5,7):
        for v in (.18,sqrt(.75),.9999):
            signs=branches(v,1)
            drift=0
            for h in range(m):
                Y=2**h
                e=0
                for amp in signs:
                    # unnormalized flag. Output axes are path, witness, clock.
                    z=np.broadcast_to(amp[:,None,None]/(2*sqrt(d)),(2,2,d)).copy()
                    if h<L:
                        for j in range(d):
                            if j&Y:continue
                            assert (0+1)*Y+j==0*Y+j+Y
                            tmp=z[0,:,j+Y].copy()
                            z[0,:,j+Y]=z[1,:,j]
                            z[1,:,j]=tmp
                    e+=np.linalg.norm(z-z.swapaxes(0,1))**2/2
                drift+=e
            assert abs(drift-ledger(np.arange(d),np.ones(d)/d,m,v,1))<1e-12
            assert abs(drift-max(m-L,0)*sin(pi*(1-v)/8)**2)<1e-12
print("72 balanced coherent clock constructions attained the bound by direct swaps.")
# A random unknown phase sign. Full two-port Helstrom success.
for v in np.linspace(.01,1,101):
    D=0
    for amp in branches(v,1):
        x=amp/sqrt(2);y=x*[1,-1]
        D+=sum(abs(np.linalg.eigvalsh(np.outer(x,x)-np.outer(y,y))))/2
    assert abs((1-D)/2-sin(pi*(1-v)/8)**2)<1e-12
print("101 hidden-sign checks passed.")
e=sin(pi*(1-sqrt(.75))/8)**2
for d in (1,2,4,8):
    rate=e*(1-log2(d)/3)/2
    n=ceil(log(.05)/log1p(-rate)) if rate>0 else "none"
    print("m=3 d=%d mean sign change %.9f trials %s"%(d,rate,n))
