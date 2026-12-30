"""Finite-dimensional rank counting and uniform decision margins."""
from itertools import combinations
from math import sqrt, pi, exp, factorial
from fractions import Fraction as F
import numpy as np

def finite(m,p,q,rng):
    n=2*m+1
    # One common rank-preserving unitary for all starts, with a two-state register.
    K=2
    R=range(-m,m+1)
    mass=np.zeros((m+1,n))
    tail=np.zeros((m+1,n))
    table=np.zeros((n,n))
    for k in range(1,n+1):
        S=np.array(list(combinations(R,k)))
        base=q**(k-1)*(1-q)**(n-k)
        l=(S<=0).sum(axis=1)
        likelihood=(p/q)**(l-1)*((1-p)/(1-q))**(m+1-l)
        for j in range(k):
            P=S[:,k-j-1]
            z=rng.normal(size=(K*len(P),K*len(P)))+1j*rng.normal(size=(K*len(P),K*len(P)))
            U=np.linalg.qr(z)[0]
            prob=abs(U.reshape(len(P),K,len(P),K))**2
            cols=prob.sum(axis=1)
            # Actual initial register depends on occupations and rank.
            rows=cols[:,np.arange(len(P)),(l+j)%2].T
            T=np.zeros((len(P),n))
            T[np.arange(len(P)),P+m]=1
            table+=base*T.T@cols.mean(2).T@T
            mass+=base*T[:,:m+1].T@(likelihood[:,None]*(rows@T))
            if j>q*(m-1):
                tail+=base*T[:,:m+1].T@(likelihood[:,None]*(rows@T))
    assert abs(table.sum(0)-1).max()<1e-11
    assert abs(mass.sum(1)-1).max()<1e-11
    # Test both parts of the sharper counting bound on D=2.
    v=tail[:,m+2:].sum(1)
    l=mass[:,m+2:].sum(1)-v
    assert l.max()<=exp(-q*q*2/m)+1e-11
    count=0
    for b in range(1,2**(m+1)):
        x=np.array([(b>>i)&1 for i in range(m+1)])
        x=x/x.sum()
        w=1/(x@x)
        cap=K*sqrt(pi*m)/(q*w)*exp(m*(p-q)**2/(q*(1-q))-q*q/m)
        assert (x@v)**2<=cap+1e-10
        count+=1
    return count

def margins():
    t=F(56,100)
    u=F(154,100)
    assert (F(14,100)*F(9,8))**2 < t*t*F(8,100)
    assert F(14,100)**2>u*u*F(82,10000)
    assert F(1,2)-F(2,5)*(t-t**3/6+t**5/40)>F(28,100)
    assert F(2,5)/u/sum((u*u/2)**i/factorial(i) for i in range(8))<F(8,100)
    assert F(61,100)*F(72,100)<F(44,100)
    assert F(39,100)+F(61,100)*F(8,100)<F(44,100)
    print('Rank split and normal decision margins checked using rational arithmetic')

rng=np.random.default_rng(426)
total=sum(finite(m,p,q,rng) for m in (2,3,4)
          for p,q in [(.25,.25),(.5,.5),(.75,.75),(.5,.25),(.75,.25),(.75,.5)])
print(total,'start mixtures in 18 number- and rank-preserving coherent devices')
margins()
print('Counting tests only. The random block unitaries have no locality guarantee.')
