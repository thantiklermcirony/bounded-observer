"""R319 integer identities and projected responses of parity samples."""
from math import comb, pi, sin, sqrt
from fractions import Fraction as F
from itertools import product
import numpy as np
assert __debug__

def kernel(d):
    def choose(a,b): return comb(a,b) if 0<=b<=a else 0
    return [[sum((-1)**j*choose(n,j)*choose(2*d-n,i-j) for j in range(i+1))
             for i in range(d+1)] for n in range(2*d+1)]

def exact(d):
    # Coordinates 2*x, norms with unnormalized polynomial coefficients.
    z=kernel(d)
    w=[comb(2*d,n) for n in range(2*d+1)]
    base=2**(2*d-1)
    results=[]
    for parity in [0,1]:
        ns=range(parity,2*d+1,2)
        tab=lambda i,j,r:sum(w[n]*z[n][i]*z[n][j]*(n-d)**r for n in ns)
        for i,j in product(range(d+1),repeat=2):
            expected=base*w[i] if i==j else 0
            if i==j==d:expected*=2*(1-parity)
            assert tab(i,j,0)==expected
        M=[[tab(i,j,1) for j in range(d)] for i in range(d)]
        results.append(M)
        for i,j in product(range(d),repeat=2):
            defect=F(tab(i,j,2))-sum(F(M[i][l]*M[l][j],base*w[l]) for l in range(d))
            assert defect==(F(base*w[i]*d*(d+1),2) if parity==0 and i==j==d-1 else 0)
        if not parity:
            # Sum defining the missing component, as a polynomial in exp(i k/2).
            for n in range(2*d+1):
                target=w[d]*((-1)**(n//2)*comb(d,n//2) if n%2==0 else 0)
                assert w[n]*z[n][d]==target
    assert results[0]==results[1]
    assert all(sum((-1)**n*w[n]*(n-d)**j for n in range(2*d+1))==0
               for j in range(2*d))
    assert sum((-1)**n*w[n]*(n-d)**(2*d) for n in range(2*d+1))!=0
    return z,w

def loss(d,k):return 2*comb(2*d,d)/4**d*sin(k/2)**(2*d)

count=0
for d in range(1,25):
    z,w=exact(d)
    for parity in [0,1]:
        n=np.arange(parity,2*d+1,2)
        x=(n-d)/2
        q=np.sqrt(np.array(w)[n,None]/2**(2*d-1))*np.array(z)[n,:d]/np.sqrt(np.array(w[:d]))
        assert np.linalg.norm(q.T@q-np.eye(d))<1.e-12
        for k in np.linspace(.08,pi-.002,37):
            response=q.T@(np.exp(1j*k*x)[:,None]*q)
            H=np.eye(d)-(response.conj().T@response).real
            assert abs(H[0,0]-(0 if parity else loss(d,k)))<1.e-12
            ev=np.linalg.eigvalsh(H)
            assert ev[0]>-1.e-12 and ev[-1]<1.+1.e-12
            count+=1
print("Integer moment, orthogonality, rank and missing component identities for d=1 to 24 passed.")
print(count,"real projection and positive matrix tests passed.")
print(" d   radius  leading trace   one affected flux coefficient, L=8,16,32")
for d in (1,2,3,4,6,8,12,16,24):
    print(f"{d:2d}  {d/2:6.1f}   {d*(d+1)/4:10.1f}  "+
          "  ".join(f"{loss(d,2*pi/L):.7e}" for L in (8,16,32)))
for d in range(1,101):
    for s in range(1,d+1):
        groups=[d//s+int(i<d%s) for i in range(s)]
        assert len(groups)==s and sum(groups)==d and min(groups)>0
        assert max(groups)==(d+s-1)//s
        assert (max(groups)-1)*s<d<=max(groups)*s
print("5050 block rank and radius counts passed.")
