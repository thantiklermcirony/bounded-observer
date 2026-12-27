"""R291. Independent arithmetic, dimensions and explicit four-answer example."""
from fractions import Fraction
from math import gcd,pi,sqrt,ceil
from functools import lru_cache
import numpy as np
from scipy.linalg import expm

def primebase(q):
    for p in range(2,q+1):
        if q%p==0:
            while q%p==0:q//=p
            return p if q==1 else 1

@lru_cache(None)
def bill(n,r):
    orders={}
    for j in range(1,n):
        q=n//gcd(j,n)
        orders.setdefault(q,[]).append(min(j,n-j))
    d=1
    degree=0
    for q,dist in orders.items():
        L=(max(dist)+r-1)//r
        degree+=L*len(dist)
        d*=primebase(q)**(L-1)
    return d,Fraction(degree,n)

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

@lru_cache(None)
def factor(n):
    f=[-1]+[0]*(n-1)+[1]
    for q in range(1,n):
        if n%q:continue
        u=factor(q)
        a=[]
        while len(f)>=len(u):
            h=f[-1]
            a.append(h)
            for j in range(1,len(u)+1):f[-j]-=u[-j]*h
            assert f.pop()==0
        assert not any(f)
        f=a[::-1]
    return f

def full(n,r):
    # Build the entire divisibility witness as coefficients.
    F=[1]
    for q in range(2,n+1):
        if n%q:continue
        travels=[(n//q)*min(k,q-k) for k in range(1,q) if gcd(q,k)==1]
        count=ceil(Fraction(max(travels),r))
        for _ in range(count):F=mul(F,factor(q))
    assert sum(F)%n==0
    return sum(F)//n,Fraction(len(F)-1,n)

def opposite(n):
    # Three unit trine rays add in projectors to 3I/2.
    P=[]
    for v in [[1.,0],[-.5,sqrt(3)/2],[-.5,-sqrt(3)/2]]:
        P.append(np.outer(v,v))
    I=np.eye(2)
    D=[P[0],I-P[2],P[1]]+[np.zeros((2,2))]*(n-3)
    energies=[j*I/n+D[j] for j in range(n)]
    H=np.zeros((2*n,2*n),dtype=complex)
    for k,A in enumerate(energies):
        v=np.exp(2j*pi*k*np.arange(n)/n)/sqrt(n)
        H+=2*pi*np.kron(np.outer(v,v.conj()),A)
    target=np.kron(np.roll(np.eye(n),1,axis=0),I)
    assert np.linalg.norm(expm(-1j*H)-target)<1.e-12
    assert np.linalg.norm(H-H.conj().T)<1.e-12
    for j in range(n):
        i=(j+n//2)%n
        assert np.linalg.norm(H[2*j:2*j+2,2*i:2*i+2])<1.e-12
    assert bill(n,n//2-1)[0]==2
    assert abs(np.ptp(np.linalg.eigvalsh(H))/(2*pi)-(1+2/n))<1.e-12

if __name__=='__main__':
    total=0
    for n in range(2,45):
        for r in range(1,n//2+1):
            d,b=bill(n,r)
            assert (d,b)==full(n,r)
            if 4*r<n:assert d%n==0
            if r>1:assert bill(n,r-1)[0]%d==0
            total+=1
    print(total,"N,R pairs through 44 matched evaluation of the full polynomial.")
    print("N    range     hidden per reading    total        degree bound in turns")
    for n,r in [(4,1),(5,1),(6,1),(7,1),(8,1),(9,1),(12,1),(12,2),(12,3),(12,4),(12,5),(12,6),(15,1)]:
        d,b=bill(n,r)
        print(f"{n:2}     {r:1}        {d:13d}  {n*d:13d}     {str(b):>8}")
    assert bill(4,1)[0]==2  # Counterexample to replacing 4R<N by 3R<N.
    for n in range(4,25,2):opposite(n)
    print("Even N from 4 to 24 with only the opposite block forbidden.")
    print("Full shift, d=2 and stronger sharp width 1+2/N turns verified.")
