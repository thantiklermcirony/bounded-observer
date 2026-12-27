"""Centered coordinates vs centered total phases. All support/table decisions are exact."""
from itertools import product
from collections import Counter
import sympy as sy
import numpy as np

def dot(a,b):return sum(i*j for i,j in zip(a,b))
def neg(v):return tuple(-i for i in v)
def wrap(k,m):return (k+m//2)%m-m//2
def assess(X,Y,m):
    for mode in ['coordinate','phase']:
        row=[[dot(x,p) if mode=='coordinate' else wrap(dot(x,p),m) for p in Y] for x in X]
        signs=Counter(a[i]*b[i]*a[j]*b[j] for a in row for b in row for i in range(len(Y)) for j in range(len(Y)))
        bad=sum(v for k,v in signs.items() if k<0)
        total=sum(signs.values())
        assert total==len(X)**2*len(Y)**2
        print(mode, len(X),len(Y), 'negative',bad,'of',total, 'fraction %.8f'%(bad/total))
        if m==3:assert (bad==0)==(mode=='coordinate')
        if mode=='coordinate':assert sy.Matrix(row).rank()==len(X[0])
# At prime 7 a rational combination of powers of a primitive root
# vanishes iff all seven coefficients agree.
p7=[(a,b) for a,b in product(range(-1,2),repeat=2) if a>0 or a==0 and b>0]
Y7=p7+[neg(p) for p in p7]
def present(x):
    u=Counter(dot(x,p)%7 for p in p7)
    return any(u[i]!=u[7-i] for i in range(1,4))
X7=[x for x in product(range(-3,4),repeat=2) if present(x)]
print("7 by 7. Original denominator including zero frequency, then occupied only.")
assess(X7,Y7+[(0,0)],7)
assess(X7,Y7,7)

for n in (3,4):
    sites=list(product(range(-1,2),repeat=n))
    P=[p for p in product(range(2),repeat=n) if sum(p) in (n-2,n-1)]
    Y=P+[neg(p) for p in P]
    F=[sum(wrap(dot(x,p),3) for p in P) for x in sites]
    X=[x for x,t in zip(sites,F) if t]
    G=[x for x in sites if min(x)>=0 and any(x) and (n==4 or sum(x)<3)]
    assert set(X)==set(G+[neg(x) for x in G])
    vals=[sum(wrap(dot(x,p),3) for p in P) for x in sorted(G,key=sum)]
    print(n,'coordinates, positive representative responses',sorted(set((sum(x),z) for x,z in zip(sorted(G,key=sum),vals))))
    assert sy.Matrix(X).rank()==sy.Matrix(Y).rank()==n
    assess(X,Y,3)
    u=np.ones(len(P)+1);u[0]=0
    A=np.zeros((len(u),len(u)))
    A[:,0]=u
    A[0,:]=u
    assert abs(np.linalg.norm(A,2)**2-len(P))<1e-12
    for x,a in zip(sites,F):
        D=np.diag(np.exp(2j*np.pi*np.array([0]+[dot(x,p) for p in P])/3))
        assert abs((A@(D-D.conj().T)@A)[0,0]-1j*3**.5*a)<1e-12
    print("All",len(sites),"translations matched the sine law for",len(u),"states.")
