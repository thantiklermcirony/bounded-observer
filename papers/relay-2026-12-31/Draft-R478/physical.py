"""Direct cross-check on R477's 160 by 160 matrices."""
import importlib.util
from pathlib import Path
import numpy as np
from band import U, spectrum, phase
from moments import exact
from reader import columns,decide,design

base=Path(__file__).resolve().parent.parent
folder=base/('Draft-R477' if (base/'Draft-R477').exists() else 'R477-static')
spec=importlib.util.spec_from_file_location("physical477",folder/'direct.py')
walk=importlib.util.module_from_spec(spec)
spec.loader.exec_module(walk)
v,z,o,X=walk.v,walk.zero,walk.one,walk.X
k=walk.k
q,p=walk.minus,walk.plus
if q@X@p<0:
    p=-p
assert abs(q@X@p-np.sqrt(5/54))<1e-13
left=(z+o)/np.sqrt(2)
right=(z-o)/np.sqrt(2)
psi=(k(v,q,z,z,right,left)+k(v,p,z,z,left,left))/np.sqrt(2)
trial=[k(v,(z+sign*1j*o)/np.sqrt(2),z,z,z,z) for sign in (1,-1)]
launch=np.array([psi]+trial).T
angles=np.array([np.arctan2(a.i.a/U,a.r.a/U) for a in phase])


def expected(prod,t):
    a=spectrum(prod)
    freq=np.array(list(a))@angles
    y=np.exp(1j*np.outer(t,freq))@np.array([v.a/U for v in a.values()])
    return y.imag if prod else y.real


def fullcheck():
    times=np.arange(1025)
    target=np.array([expected(False,times),expected(True,times)])
    for s in (1,-1):
        W=walk.physical(s)
        state=launch
        for t in times:
            mag=np.sum(abs(state.reshape(-1,2,2,3))**2,axis=0)
            assert np.max(abs(mag.sum(axis=(0,1))-1))<2e-11
            m=[mag[0,:,0].sum()-mag[1,:,0].sum(),mag[0,0,1]-mag[0,0,2]]
            if s==1 and t<41:
                assert abs(m[1]-np.sqrt(5)*float(exact(t)))<1e-11
            assert np.max(abs(m-target[:,t]*(s==1)))<2e-11,(s,t,m,target[:,t])
            state=W@state
        print("Physical matrix matched 1025 ticks for sign",s,"on three launches.")



def verify_filter(prod,m):
    # Deterministic cross-check against an independent floating-point
    # least-squares comparison, including arbitrarily chosen phase offsets.
    n,d,h,S=design(prod)
    t=np.arange(n)
    basis=np.array(columns(prod),float).T
    ortho,r=np.linalg.qr(basis)
    assert abs(np.diag(r)).min()>1
    rng=np.random.default_rng(47801)
    data=spectrum(prod)
    A=np.array(list(data))
    weights=np.array([z.a/U for z in data.values()])
    emodes=np.exp(1j*np.outer(t,A@angles))
    lo=1.
    for _ in range(8):
        theta=rng.uniform(-np.pi,np.pi,(128,6))
        f=emodes@(weights[:,None]*np.exp(1j*A@theta.T))
        y=f.imag if prod else f.real
        means=ortho.T@y
        lo=min(lo,np.min((means**2).sum(0))/n)
    assert lo>(.00534 if prod else .02744)
    for sign in [-1,1]:
        for t0 in [0,19,107]:
            r=expected(prod,t+t0) if sign>0 else np.zeros(n)
            sums=2*rng.binomial(m,(1+r)/2)-m
            value=np.linalg.norm(ortho.T@sums)**2/m
            label=decide(sums.tolist(),m,prod)
            assert label==(1 if value>=h else -1) and abs(value-h)>1e-5
    print("Numerical subspace check at 1024 phase settings;",n,"ages.")
    print("Exact integer decision agreed with six QR comparisons.")


if __name__=='__main__':
    fullcheck()
    verify_filter(True,28)
    verify_filter(False,8)
