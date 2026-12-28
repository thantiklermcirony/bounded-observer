"""Reconstruct both-site interactions in the full local matter/field algebra."""
from math import sqrt
import numpy as np


def pair(A,d):
    B=A.reshape(d,d,d,d)
    tr1=np.einsum('ijil->jl',B)/d
    tr2=np.einsum('ijkj->ik',B)/d
    I=np.eye(d)
    return A-np.kron(I,tr1)-np.kron(tr2,I)+np.eye(d*d)*np.trace(A)/(d*d)


def link(A,d):
    T=pair(A,d)
    return np.vdot(T,T).real/(2*d*d)


def lift(M,i,j,bits):
    p=[i,j]+[b for b in range(bits) if b not in (i,j)]
    order=list(np.argsort(p))
    full=np.kron(M,np.eye(2**(bits-2))).reshape((2,)*(2*bits))
    return full.transpose(order+[i+bits for i in order]).reshape(2**bits,2**bits)


def selfstar(n,h,g):
    m=n-1
    p=1/sqrt(n)
    q=(1-p)/m
    d=q/p
    c=(1+d)**2/16+d/2
    alpha=1/sqrt(2*n*q)
    beta=sqrt(m)*alpha
    v=np.array([0.,1.,-sqrt(d),0.])
    F=sum(lift(np.outer(v,v),a,a+3,6) for a in (1,2))
    Z=np.diag([1.,-1.])
    M=h*lift(np.kron(Z,Z),0,3,6)
    X=[]
    for site,t in enumerate((p,q)):
        D=np.diag([-t,1-t])
        X.append(lift(np.kron(D,np.eye(2)),1+3*site,2+3*site,6)*alpha+
                 lift(np.kron(np.eye(2),D),1+3*site,2+3*site,6)*beta*(-1/m if not site else 1))
    R=X[0]+X[1]
    b=np.trace(R)/64
    a=np.trace(R@R)/64
    assert c<1 and b>0
    assert abs(link(F,8)-c)<1e-12
    def diff(s):
        return (1-c)*s*s-.5*h*h*(1+g*b/sqrt(s)+g*g*a/(4*s))
    lo,hi=0.,1.
    while diff(hi)<0:hi*=2
    for _ in range(80):
        s=(lo+hi)/2
        if diff(s)<0:lo=s
        else:hi=s
    K=s*F+M+g*(M@R)/(2*sqrt(s))
    assert np.max(abs(K-K.T))<1e-12
    assert abs(link(K,8)-s*s)<1e-10
    return s*s,c


def other(h,g):
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    down=np.array([[0.,1.],[0.,0.]])
    D=np.kron(down,np.eye(2))-np.kron(np.eye(2),down)
    F=lift(D.T@D,1,3,4)
    M=h*lift(np.kron(Z,Z),0,2,4)
    R=lift(np.kron(X,np.eye(2))+np.kron(np.eye(2),X),1,3,4)/sqrt(2)
    b=.5*h*h*(1+g*g/4)
    assert abs(link(F,4)-.25)<1e-12
    if b<=1:
        for w in (2-2*sqrt(1-b),2+2*sqrt(1-b)):
            assert abs(link(w*F+M+g*(M@R)/2,4)-w)<1e-11
    return b


if __name__=='__main__':
    for n in (3,4,5,8,16,100,400):
        for h in (.1,1.,2.):
            for g in (0.,.02,.5):
                w,c=selfstar(n,h,g)
                if h==1 and g==.02:
                    print(f'n={n:3d}, wave field c={c:.8f}, calibrated w={w:.8f}')
    for h in (.1,1.,2.):
        for g in (0.,.02,.5):
            b=other(h,g)
            if g==.02:
                print(f'h={h}, spin field b={b:.8f},',
                      f'w={2-2*sqrt(1-b):.8f} or {2+2*sqrt(1-b):.8f}' if b<1 else 'no root')
    print('63 full 64 by 64 bond matrices and 9 alternate parameter pairs passed.')
