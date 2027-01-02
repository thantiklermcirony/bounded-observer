"""Five-door shear under left tangents. Independent checks of Gauge.md."""
import numpy as np
from scipy.linalg import expm
from itertools import combinations
from wall import corners as r
if not __debug__:raise RuntimeError("Enable assertions")
O=np.sqrt(4/5)*r.T
rng=np.random.default_rng(111566)
dag=lambda a:a.conj().T
I=np.eye(4)
def action(U):
    return .5*sum(np.linalg.norm(U[i]@dag(U[j])@U[k]-U[k]@dag(U[j])@U[i])**2
                  for i,j,k in combinations(range(5),3))
def fiber(z):
    A=[]
    for i,j,k in combinations(range(5),3):
        a=np.zeros(5,complex)
        a[[i,j,k]]=1j*z[j].conj()*np.array([z[j]-z[k],z[k]-z[i],z[i]-z[j]])
        A.append(a)
    B=np.array(A)@O.T
    H=dag(B)@B
    K=sum(abs(z[i]-z[j])**2 for i,j in combinations(range(5),2))
    v=np.sqrt(5)*O@z
    assert np.linalg.norm(H-K*I+np.outer(v,v.conj()))<1e-12
    return K,H
def tangent(q):
    Z=np.exp(1j*rng.normal(size=(5,q)))
    Z[-1]=1
    U=np.array([np.diag(z) for z in Z])
    y=rng.normal(size=(5,q,q))+1j*rng.normal(size=(5,q,q))
    y=(y+y.conj().transpose(0,2,1))/(2*q)
    pred=0.
    for i in range(q):
        for j in range(q):
            K,H=fiber(Z[:,i]*Z[:,j].conj())
            x=O@y[:,i,j]
            pred+=np.vdot(x,H@x).real
            if i!=j:assert np.allclose(np.linalg.eigvalsh(H),[0,K,K,K])
    h=1e-5
    guess=sum(action(expm(1j*step*y)@U) for step in (h,-h))/h**2
    assert abs(guess/pred-1)<1e-7
def limits(p,a):
    z=np.exp(1j*a*np.r_[np.linalg.solve(r[:4].T,p),0.])
    K,H=fiber(z)
    P=I-np.outer(p,p)
    t=round(a**(-10/3))
    C=4*(-np.expm1(t*np.log1p(-K/25)))/K
    R=np.linalg.inv(H+I/t)
    tests=[a*a*C**2*H/4,4*a*a*(R-R@R/t),4*a*a*P@R@P]
    return [np.linalg.norm(q-P,2) for q in tests]
if __name__=="__main__":
    for q in range(2,7):
        for i in range(5):tangent(q)
    print("25 full five-door directional second derivatives agree, including reference tangent")
    P=rng.normal(size=(40,4));P/=np.linalg.norm(P,axis=1,keepdims=True)
    print("Worst operator errors at unit momentum")
    print("angle     return     inverse    conserved literal")
    last=np.inf
    for a in (.25,.125,.0625,.03125,.015625,.0078125):
        err=np.max([limits(p,a) for p in P],axis=0)
        print(f"{a:.7f}",*(f"{x:.7f}" for x in err))
        assert np.all(err<last)
        last=err
    assert max(last)<.03
    print("Three responses converge on 40 sampled directions.")
