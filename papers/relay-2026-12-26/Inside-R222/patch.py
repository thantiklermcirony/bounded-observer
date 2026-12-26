"""Recover the patch parameters from two calibrations, test a third."""
import numpy as np

def jet(A0,ell,c,q):
    linear=1+ell@q
    y=np.sqrt(linear**2+c*(q@A0@q))
    F=(q@A0@q)/(y+linear)
    u=(A0@q-ell*F)/y
    A=(A0-np.outer(ell,u)-np.outer(u,ell)-c*np.outer(u,u))/y
    return F,u,A

def solve(A0,q,u,A):
    b=u/(u@u)
    e=np.eye(len(q))[np.argmin(abs(u))]
    n=e-b*(u@e)
    t=(n@A@n)/(n@A0@n)
    F=(u@q)/(1+t)
    ell=(A0@q-u/t)/F
    N=A/t-A0
    h=N@b-(b@N@b)*u/2
    c=-2*b@(h+ell)
    return F,ell,c

rng=np.random.default_rng(345)
for d in (2,3,6):
    count=0
    err=0
    for c in (-.7,0.,.8,2.):
        for i in range(50):
            L=rng.normal(size=(d,d))
            A0=np.eye(d)+L@L.T/d
            ell=rng.uniform(-.25,.25,size=d)
            q=rng.normal(size=d)
            q*=.25/np.linalg.norm(q)
            F,u,A=jet(A0,ell,c,q)
            F1,ell1,c1=solve(A0,q,u,A)
            err=max(err,abs(F1-F),np.linalg.norm(ell1-ell),abs(c1-c))
            q2=rng.uniform(-.08,.08,size=d)
            expected=jet(A0,ell,c,q2)
            actual=jet(A0,ell1,c1,q2)
            for a,b in zip(expected,actual):
                assert np.linalg.norm(a-b)<1e-10
            count+=1
    assert err<1e-10
    print('dimension %d: %d signed patch fits and held-out points within 1e-10'%(d,count))
