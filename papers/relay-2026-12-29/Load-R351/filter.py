"""Finite coefficient extraction. Rational error bounds then direct simulation."""
from fractions import Fraction as F
from math import comb,factorial
from itertools import combinations
import sys
if not __debug__: raise RuntimeError('Enable assertions.')
L=48
q=F(71,100)
noise=F(1,2000000)
# For |frequency|<=6, sample interval 1/3, x=sin^2(frequency/6).
assert (1-F(1,6)+F(1,120))**2<q
def mul(x,y):
    return [sum(x[k]*y[m-k] for k in range(m+1)) for m in range(L+1)]
def filter_row(r):
    # Truncate arcsin(sqrt(x))^(2r) at x^L, then expand sin^(2j)(z/2).
    series=[F(comb(2*j,j),4**j*(2*j+1)) for j in range(L+1)]
    prod=[1]+[0]*L
    for _ in range(2*r):prod=mul(prod,series)
    v=[F(0)]*(L+1)
    for j in range(r,L+1):
        val=prod[j-r]*F((-1)**r*6**(2*r),factorial(2*r)*4**j)
        for i in range(j+1):v[i]+=val*(-1)**i*(1+(i>0))*comb(2*j,j-i)
    ceiling=(3*F(22,7))**(2*r)/factorial(2*r)
    assert sum(abs(x) for x in v)<ceiling
    assert sum(v)==0
    return v,ceiling*(noise+q**(L+1))
rows={}
for r,fac,thresh in [(2,2,F(1,24)),(3,4,F(1,360))]:
    rows[r],err=filter_row(r)
    assert fac*err<thresh
    print("Order",2*r,"| combined bound %.9f | threshold %.9f"%(float(fac*err),float(thresh)))
if '--exact' in sys.argv:sys.exit(0)
import numpy as np
E=list(combinations(range(4),2))
B=np.array([[int(i==a)-int(i==b) for i in range(4)] for a,b in E])
P={}
for e in range(6):
    for j in range(3):
        for s in combinations([i for i in range(6) if i!=e],j):
            w=np.ones(6)
            w[list(s)]+=1
            A=B*np.sqrt(w)[:,None]
            H=np.block([[np.zeros((6,6)),A],[A.T,np.zeros((4,4))]])
            lam,O=np.linalg.eigh(H)
            assert max(abs(lam))<3
            z=(O[e]**2)@np.exp(-1j*np.outer(lam,np.arange(L+1)/3))
            p=abs(z)**2
            # Quantize before decoding. Unknown rounding error per entry <= 0.5e-6.
            y=np.round(p,6)
            assert np.max(abs(p-y))<=5.001e-7
            P[e,s]={r:float(np.array(row,dtype=float)@y) for r,row in rows.items()}
n=m=0
for e in range(6):
    others=[f for f in range(6) if f!=e]
    hits=[]
    for f in others:
        y=P[e,(f,)][2]-P[e,()][2]
        if y>1/24:hits.append(f)
        assert (f in hits)==bool(B[e]@B[f])
        n+=1
    for f,g in combinations(hits,2):
        val=P[e,(f,g)][3]-P[e,(f,)][3]-P[e,(g,)][3]+P[e,()][3]
        sign=1 if val< -1/360 else -1 if val>1/360 else 0
        assert sign==(B[e]@B[f])*(B[f]@B[g])*(B[g]@B[e])
        m+=1
print("49 times |",len(P),"response curves |",n,"pair tests and",m,"triple tests passed after rounding")
