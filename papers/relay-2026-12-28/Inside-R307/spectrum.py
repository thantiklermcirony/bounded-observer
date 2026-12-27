"""Independent direct matrix check of the R306-NINETY local reply.
Run with Python and NumPy. No external data. See Spectrum.md.
"""
import numpy as np
from math import ceil

def check(h,d,p):
    q,s=divmod(h,d)
    r=len(p)
    assert r<=d*h
    D=ceil(h/d)
    # coordinates on new D, then the active columns of D' x junk
    B=np.zeros((d*h,d*h))
    for j in range(D):
        u=np.zeros((d,h))
        for i in range(d):
            if d*j+i<h:
                u[i,d*j+i]=1/d**.5
        B+=np.outer(u,u)
    expected=[1.]*q+([s/d] if s else [])
    lam,U=np.linalg.eigh(B)
    assert np.allclose(lam[::-1],expected+[0.]*(len(lam)-len(expected)),atol=1e-13)
    assert abs(B.trace()-h/d)<1e-12
    phi=U[:,::-1][:,:r]*np.sqrt(p)
    assert np.allclose(phi.T@phi,np.diag(p))
    score=np.trace(phi.T@B@phi)
    cap=sum(p[:q])+s/d*(p[q] if r>q else 0)
    assert abs(score-cap)<1e-12
    assert score**2<=sum(x*x for x in p)*h/d+1.e-12
    return cap

def main():
    rng=np.random.default_rng(306)
    n=0
    for d in range(2,6):
        for h in range(1,13):
            for r in range(1,d*h+1):
                for p in [np.ones(r)/r,np.sort(rng.dirichlet(np.ones(r)))[::-1]]:
                    check(h,d,p)
                    n+=1
    print("Compressed Bell spectra and saturating states checked:",n)
    for p in [[.91,.03,.03,.03],[.25]*4]:
        print("rest",p,"least h for 90% with d=2:",next(h for h in range(2,9) if check(h,2,p)>=.9))
    print("Best state over fixed spectrum. Extra constraints can change the result.")

if __name__=="__main__":
    main()
