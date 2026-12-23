"""Verify acoustic and static inverses from the original current matrices."""
from math import sqrt,log
import numpy as np


def modes(c,d):
    w=np.linalg.inv(np.linalg.cholesky(d))
    return np.linalg.eigvalsh(w@c@w.T)


def response(c,d,freq2):
    return np.linalg.inv(c-d*freq2)[0,0]


def test(z,eta,drag,k):
    p=2+2*z
    w=2*z
    c=2
    a=p/z
    A=c/a
    e=2-w/p*2
    original=np.array([[2.,2.],[2.,2.+2*eta]])
    if drag:
        mass=original+np.diag([2/z,0])
    else:
        t=np.array([[.5,-1],[.5,1]])
        mass=t.T@np.diag([p-w/2,p+w/2])@t*2/z
    basis=np.array([[1,-w/p],[0,1]])
    C=basis.T@original@basis
    D=basis.T@mass@basis
    assert np.linalg.norm(D-np.diag([a,D[1,1]]))<1e-11
    lo,hi=modes(C,D)
    assert 0<lo<A<hi<=1+1e-12
    if drag:
        assert abs(hi-1)<1e-12
        assert abs(lo/(z*(1-lo)-lo)-eta)<1e-11
    g=e**2*(lo+hi-A)/(a*(hi-A)*(A-lo))
    y=response(C,D,0)
    assert abs(g-e**2*y/(c*y-1))<1e-10
    assert abs(g-C[1,1])<1e-10
    assert abs(y-.5-1/(2*eta*(1+z)**2))<1e-10
    # Full energy response with a hidden conserved current.
    B=np.eye(3)
    B[2,1]=k
    ext=[]
    for X in (C,D):
        Y=np.diag([0.,0.,2.])
        Y[:2,:2]=X
        ext.append(B.T@Y@B)
    assert abs(ext[0][1,1]-g-2*k*k)<1e-10
    np.testing.assert_allclose(modes(*ext),sorted([lo,hi,1.]),atol=1e-10)
    for u in [0,-1.,-.2,lo*.6,(hi+lo)/2,1.5,2+.3j]:
        np.testing.assert_allclose(response(C,D,u),response(*ext,u),rtol=2e-10,atol=2e-10)
    return lo,hi,g,y


def run():
    count=0
    for drag in [False,True]:
        for z in [.01,.1,.25,.5,.75,1]:
            for eta in [.1,.5,1.,1.25,2.,3.,4.]:
                for k in [0,1,2,5]:
                    lo,hi,g,y=test(z,eta,drag,k)
                    count+=1
        print("Motion coupled" if drag else "Independent rest densities")
        for z in [.5,1.]:
            lo,hi,g,y=test(z,1.,drag,1)
            print(f"z={z:.2f}, speeds squared ({lo:.9f},{hi:.9f}), g={g:.9f}, chi={y:.9f}")
        t,w=np.polynomial.legendre.leggauss(20)
        z=.75+t/4
        integral=sum(v*test(float(x),1.,drag,1)[2]/(1+x) for x,v in zip(z,w/4))
        B=lambda x:2*x*x/(1+x)**2
        s=B(1)-B(.5)+integral
        assert abs(s-17/36-2*log(4/3))<1e-12
        print("s=%.12f, hidden charge s=%.12f"%(s,s+8*log(4/3)))
    print(count,"matrix settings, seven source frequencies each, plus two quadratures passed.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
