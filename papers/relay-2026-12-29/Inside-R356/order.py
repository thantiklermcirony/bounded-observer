"""Pauli coordinates for exact tests and a two-spin extension of the star."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict


def add(*terms):
    a=defaultdict(F)
    for k,T in terms:
        for b,h in T.items():
            a[b]+=k*h
    return {b:h for b,h in a.items() if h}


def W(i,T):
    return {b:h/F(sum(x!=0 for x in b)) for b,h in T.items() if b[i]}


def A(i,T):
    # Local rate is Pauli Z. Keep no identity component.
    # Its Jordan product kills X and Y, removes Z.
    return {(b[:i]+(0,)+b[i+1:]):h for b,h in W(i,T).items()
            if b[i]==3 and sum(x!=0 for x in b)>1}


def test():
    cases=0
    for n in range(2,6):
        for b in product(range(4),repeat=n):
            T={b:F(1)}
            r=sum(x!=0 for x in b)
            for i,j in product(range(n),repeat=2):
                if i==j:continue
                C=add((1,W(j,A(i,T))),(-1,A(i,W(j,T))))
                ideal={}
                if b[i]==3 and b[j]!=0:
                    ideal[b[:i]+(0,)+b[i+1:]]=F(1,r*r*(r-1))
                assert C==ideal
                cases+=1
    print(cases,'ordered pairs in exact Pauli coordinates passed')


def extension():
    import numpy as np
    from math import sqrt
    for n in (3,4,5,8,12,25):
        p=1/sqrt(n)
        q=(1-p)/(n-1)
        d=q/p
        r=sqrt(d)
        v=np.array([0.,1.,-r,0.])
        P=np.outer(v,v)
        b=np.array([[0.,1.],[0.,0.]])
        C=np.kron(np.eye(2),b)-r*np.kron(b,np.eye(2))
        D=C.T@C
        assert np.linalg.norm(D-P-np.diag([0.,0.,0.,1+d]))<1.e-13
        assert np.linalg.norm(D[:,:3]-P[:,:3])<1.e-13
        X=b+b.T
        Y=1j*(b.T-b)
        Z=np.diag([1.,-1.])
        def compare(H):
            return [np.trace(np.kron(U,U)@H).real/4 for U in (X,Y,Z)]
        x,y,z=compare(P)
        s,t,u=compare(D)
        assert abs(x-s)+abs(y-t)+abs(u)<1e-14
        assert abs(z+(1+d)/4)<1e-14
        # Compare the full centered two-site support in both models.
        cp=x*x+y*y+z*z
        cd=s*s+t*t+u*u
        assert abs(cd-d/2)<1e-13
        assert abs(cp-cd-(1+d)**2/16)<1e-13
        print(f'n={n:2d} same sector, full two-copy graph coefficients {cp:.8f}, {cd:.8f}')
    for n in (3,4,5):
        N=2**n
        def down(i):
            return np.kron(np.kron(np.eye(2**i),b),np.eye(2**(n-i-1)))
        r=1/sqrt(sqrt(n)+1)
        D,P=np.zeros((N,N)),np.zeros((N,N))
        for j in range(1,n):
            C=down(j)-r*down(0)
            D+=C.T@C
            P+=C.T@C-(1+r*r)*down(j).T@down(j)@down(0).T@down(0)
        single=np.eye(N)[:,[2**i for i in range(n)]]
        assert np.linalg.norm((D-P)@single)<1.e-12
        assert np.linalg.norm((D-P)@(np.eye(N)-single@single.T))>1
        for H in (P,D):
            assert np.linalg.norm(H@single-single@(single.T@H@single))<1.e-12
            assert np.min(np.linalg.eigvalsh(H))>-1e-12
    print('Full positive generators match on the one-particle sector and differ outside for n=3,4,5.')


if __name__=='__main__':
    test()
    extension()
