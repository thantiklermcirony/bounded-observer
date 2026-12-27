"""Haar means, an improving measurement and a four-outcome control."""
from math import log, sqrt, fsum, sin, cos
import numpy as np

GAMMA=0.5772156649015328606
L2=log(2)


def H(j):
    if j<=1000:
        return fsum(1/i for i in range(1,j+1))
    u=1/j**2
    return log(j)+GAMMA+.5/j-u/12+u**2/120-u**3/252


def stats(n,m):
    assert 0<=m<=n
    if m==0:
        return [1.,float(n),0.,float(n)]
    K,d=2**n,2**(n-m)
    a=d/K
    p=(d+1)/(K+1)
    mi=log(K)-H(K+1)+p*H(d+1)+(1-p)*(H(K-d)-H(K-1)+1)
    pref=m*L2+H(d)-H(K)
    pred=a*log(K)+a*log(a)+(1-a)*(log(1-a)+1-GAMMA)
    assert -1e-12<=pref<=mi+1e-12<=log(K)+2e-12
    if m==n:
        assert abs(pref-mi)<1e-12
    return [p,mi/L2,max(0.,pref/L2),pred/L2]


def score(P,t):
    T=np.eye(4)
    T[:2,:2]=[[cos(t),sin(t)],[-sin(t),cos(t)]]
    A=T@P
    assert np.linalg.norm(A.T@A-P)<1e-14
    joint=A**2/2
    prod=np.outer(joint.sum(axis=1),joint.sum(axis=0))
    nz=joint>0
    return np.array([(joint[nz]*np.log(joint[nz]/prod[nz])).sum(),joint.trace()])


def checks():
    for n in [10,100]:
        print("n",n," | counted qubits, indexed success, total bits, prefix bits, asymptotic bits")
        for m in (0,1,2,3,4,6,n):
            print(m,*(f"{x:.8f}" for x in stats(n,m)))
    a,b,c=.5,1/3,1/6
    v=np.sqrt([a,b,c,0])
    P=np.diag([1.,1.,1.,0.])-np.outer(v,v)
    r,s=1-a,1-b
    exact=sqrt(a*b)*np.array([(a-b)*log(r*s/(a*b))+c*log(a*s/(b*r)),a-b])
    h=.00001
    assert np.max(np.abs((score(P,h)-score(P,-h))/(2*h)-exact))<1e-9
    assert np.all(score(P,.05)>score(P,0))
    print("conditional nats and success at 0, .05 then derivatives")
    for val in (score(P,0),score(P,.05),exact):
        print(*(f"{x:.9f}" for x in val))
    tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/sqrt(3)
    assert np.linalg.norm(tetra.T@tetra-4*np.eye(3)/3)<1e-14
    u=tetra[0]-tetra[1]
    x=tetra@u/np.linalg.norm(u)
    assert abs(x.sum())<1e-14 and abs(abs(x).sum()-sqrt(8/3))<1e-14
    print("tetrahedron, worst alphabet success %.9f, Choi fidelity .5"%(0.5+abs(x).sum()/8))
    rng=np.random.default_rng(305)
    for n,m in [(3,1),(3,2),(3,3)]:
        K,d=2**n,2**(n-m)
        A=rng.normal(size=(4096,K,K))+1j*rng.normal(size=(4096,K,K))
        U=np.linalg.qr(A)[0].reshape(len(A),2**m,d,K)
        P=U.conj().swapaxes(-2,-1)@U
        J=abs(P)**2/K
        assert np.max(abs(J.sum((1,2))-1/K))<1e-14
        y=J.sum(axis=3,keepdims=True)
        val=[J.trace(axis1=2,axis2=3).sum(axis=1),
             (J*np.log2(K*J/y)).sum((1,2,3)),
             (J.sum(axis=2)*np.log2(K*2**m*J.sum(axis=2))).sum((1,2))]
        for v,ex in zip(val,stats(n,m)):
            assert abs(v.mean()-ex)<6*v.std()/sqrt(len(A))+1e-11
    print("Haar sampling sanity checks passed, 3 x 4096 bases (numerical).")


if __name__=="__main__":
    checks()
