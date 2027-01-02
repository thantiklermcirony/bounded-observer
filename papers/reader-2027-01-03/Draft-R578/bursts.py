"""Sharp two-ray minimax and perturbation checks. Energies in 10^10 GeV."""
from pathlib import Path
import math as m
import csv,itertools
import numpy as np
rows=list(csv.reader((Path(__file__).with_name("sky.csv")).open(encoding="utf8")))[1:]
names=[r[0] for r in rows]
a,d,ang,l95,l995,lmod=np.array([r[1:] for r in rows],float).T
a,d=np.radians(a),np.radians(d)
u=np.stack((np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)),axis=1)
pairs=list(itertools.combinations(range(4),2))
def shape(n):
    return (2/np.sqrt(3))*np.linalg.norm(n*np.roll(n,1,axis=-1),axis=-1)
def bound(i,j,L,radii=(0.,)*4,show=False):
    t=m.acos(abs(u[i]@u[j]))
    D=min(t,m.pi/2-t)
    w=max(0,D-m.radians(radii[i]+radii[j]))
    A,B=L[i],L[j]
    x=.5*m.atan2(B*m.sin(2*w),A+B*m.cos(2*w))
    b=A*B*m.sin(2*w)/m.sqrt(3*(A*A+B*B+2*A*B*m.cos(2*w)))
    assert abs(A*m.sin(2*x)/m.sqrt(3)-b)<2e-14
    assert abs(B*m.sin(2*(w-x))/m.sqrt(3)-b)<2e-14
    if show:
        k=x-t if t<=m.pi/4 else x+t
        v=np.array([[m.cos(f),m.sin(f),0] for f in [x,k]])
        assert abs(v[0]@v[1]-m.cos(t))<1e-14
        assert np.max(abs(shape(v)*[A,B]-b))<1e-14
        print(names[i],names[j],"acute, mismatch, split (deg), floor (GeV):",
              *(f"{m.degrees(f):.5f}" for f in [t,D,x,w-x]),f"{b*1e10:.4e}")
    return b
if __name__=="__main__":
    floors=[bound(*p,l995,show=True) for p in pairs]
    for name,L,r in [("99.5 likelihood",l995,[0]*4),
                     ("99.5 likelihood, catalog radii",l995,ang),
                     ("99.5 rounded down, one degree each",l995-[.01,.1,.01,.01],[1.]*4),
                     ("95 likelihood",l95,[0]*4),("95 source model, different estimator",lmod,[0]*4)]:
        b,i,j=max((bound(*p,L,r),*p) for p in pairs)
        print(name, names[i],names[j],f"{b*1e10:.5e} GeV")
    print("drop any one source, 99.5 timing, central positions")
    for k in range(4):
        print(names[k],f"{1e10*max(b for b,p in zip(floors,pairs) if k not in p):.5e} GeV")
    rng=np.random.default_rng(578)
    R,_=np.linalg.qr(rng.normal(size=(25000,3,3)))
    v=u@R
    scores=shape(v)*l995
    for (i,j),b in zip(pairs,floors):
        assert np.all(np.maximum(scores[:,i],scores[:,j])>=b-1e-14)
    print("All 150000 rotated pair tests passed")
    h=.001
    n=v[:,0]
    cos=np.cos(2*h*n)
    sin=np.sin(2*h*n)
    grad=np.prod(cos,axis=1)[:,None]*(sin/cos)/np.sqrt(1-np.prod(cos,axis=1)**2)[:,None]
    f=1-(n**4).sum(axis=1)
    for speed in [np.sum(grad*n,axis=1),np.linalg.norm(grad,axis=1)]:
        assert abs((1-speed)/h**2-f).max()<.0002
    print("Radial and full group-speed coefficient error < 0.0002 at |k|=.001")
