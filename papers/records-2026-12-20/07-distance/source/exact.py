"""Proof by exact integer arithmetic for one local binary instrument.

Qubit order 0,1,2. An integer Gaussian matrix is stored as (real,imag)
with Python integers in NumPy object arrays. Each scalar denominator is
held separately. All commutant ranks use integer row operations over Q.
No tolerance and no floating-point linear algebra.
"""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd
import numpy as np


def mat(real,imag=None):
    a=np.array(real,dtype=object)
    return (a,np.zeros_like(a) if imag is None else np.array(imag,dtype=object))


def equal(a,b):
    return all(np.array_equal(u,v) for u,v in zip(a,b))


def adj(a):return a[0].T,-a[1].T
def mul(a,b):return a[0]@b[0]-a[1]@b[1],a[0]@b[1]+a[1]@b[0]
def kron(a,b):
    return (np.kron(a[0],b[0])-np.kron(a[1],b[1]),
            np.kron(a[0],b[1])+np.kron(a[1],b[0]))
def scale(s,a):return s*a[0],s*a[1]
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def imul(a):return -a[1],a[0]
def turn(a,b):return plus(a,imul(scale(-1,b)))
def heis(a,b):return mul(adj(a),mul(b,a))


I=mat([[1,0],[0,1]])
X=mat([[0,1],[1,0]])
Y=mat([[0,0],[0,0]],[[0,-1],[1,0]])
Z=mat([[1,0],[0,-1]])
P=[I,X,Y,Z]
labels=list(product(range(4),repeat=3))
basis=[reduce(kron,[P[i] for i in t]) for t in labels]


def word(t):
    return basis[labels.index(tuple('IXYZ'.index(x) for x in t))]


def update():
    eye=word("III")
    z01,z12,z02=[word(t) for t in ("ZZI","IZZ","ZIZ")]
    local=[turn(scale(2,I),plus(X,scale(2,Y))),
           turn(I,plus(scale(2,X),scale(2,Z))),
           turn(scale(2,I),plus(Y,scale(2,Z)))]
    R,rd=reduce(kron,local),27
    U=mul(turn(scale(3,eye),scale(4,z01)),mul(turn(scale(5,eye),scale(12,z12)),R))
    d=5*13*rd
    T=turn(scale(3*rd**2,eye),scale(4,heis(R,z02)))
    td=5*rd**2
    V=mul(T,U)
    for gate,den in [(R,rd),(U,d),(T,td),(V,td*d)]:
        assert equal(mul(adj(gate),gate),scale(den**2,eye))
    return U,d,T,td,V,td*d


def pauli(A):
    # Return real coefficients multiplied by 8.
    coeff=[]
    for op in basis:
        q=mul(op,A)
        assert q[1].trace()==0
        c=q[0].trace()
        assert isinstance(c,int)
        coeff.append(c)
    return coeff


def commutator(A):
    # Column j represents [P_j,A]/(2i), scaled by the common factor 8.
    # Products of Paulis use the indicated power of i and bitwise xor.
    phase=[[0,0,0,0],[0,0,1,3],[0,3,0,1],[0,1,3,0]]
    coeff=pauli(A)
    rows=[[0]*64 for i in labels]
    for j,w in enumerate(labels):
        for k,x in enumerate(labels):
            e=sum(phase[u][v] for u,v in zip(w,x))%4
            if e%2:
                rows[j^k][j]+=coeff[k] if e==1 else -coeff[k]
    # Cross-check every column by independent direct matrix multiplication.
    for j,B in enumerate(basis):
        comm=plus(mul(B,A),scale(-1,mul(A,B)))
        total=scale(0,basis[0])
        for r,P0 in zip(rows,basis):
            if r[j]:
                total=plus(total,scale(r[j],P0))
        assert equal(total,scale(-4,imul(comm)))
    return rows


def primitive(row):
    d=reduce(gcd,row,0)
    return [x//d for x in row] if d>1 else row


def rank(rows):
    # Each elimination scales by a nonzero pivot, then subtracts a
    # multiple of a preceding row. Divide out common factors exactly.
    A=[primitive(r[:]) for r in rows if any(r)]
    k=0
    for j in range(64):
        h=next((i for i in range(k,len(A)) if A[i][j]),None)
        if h is None:continue
        A[k],A[h]=A[h],A[k]
        for i in range(k+1,len(A)):
            if A[i][j]:
                p=A[k][j]
                q=A[i][j]
                A[i]=primitive([p*a-q*b for a,b in zip(A[i],A[k])])
        k+=1
    return k


def tetra_zero(A,d):
    # First tetrahedral product state has each local Bloch coordinate
    # 1/sqrt(3). Return r,s for P(yes)=r+s sqrt(3), effect (I+A/d)/2.
    r,s=F(1,2),F(0)
    for lab,c in zip(labels,pauli(A)):
        degree=sum(v!=0 for v in lab)
        if degree%2:
            s+=F(c,16*d*3**((degree+1)//2))
        else:
            r+=F(c,16*d*3**(degree//2))
    return r,s


def last_cost(x,y):
    a=x[0]-y[0]
    b=x[1]-y[1]
    return a*a+3*b*b,2*a*b


def reach(W):
    # Include a directed link if any local output Pauli acquires
    # any input Pauli string acting nontrivially at that other site.
    links=set()
    for target in range(3):
        for P in "XYZ":
            name="I"*target+P+"I"*(2-target)
            for lab,c in zip(labels,pauli(heis(W,word(name)))):
                for site,v in enumerate(lab):
                    if site!=target and c and v:
                        links.add((site,target))
    return sorted(links)


def run():
    U,ud,T,td,V,vd=update()
    # F=(I+IXI)/2. Commutants are unchanged by the identity and factor 2.
    a=b=word("IXI")
    stack=[]
    for t in range(3):
        assert equal(scale(vd**(2*t),a),scale(ud**(2*t),b))
        stack+=commutator(a)
        r=rank(stack)
        assert r==[32,60,63][t]
        print("m",t+1,"rank",r,"complex nullity",64-r)
        if t<2:
            assert equal(mul(T,a),mul(a,T))
        else:
            pre=tetra_zero(a,ud**4)
        a=heis(U,a)
        b=heis(V,b)
    gap=F(a[0][0,0],2*ud**6)-F(b[0][0,0],2*vd**6)
    assert gap==F(18567041920626688,360726215873765625)
    print("P(yes) standard minus rival at tick 3 for |000>",gap)
    # D agrees for m=3 and the first two terms of E_00 also agree.
    # Only (p_0(3)-p_0(2))^2 changes. The rational and sqrt(3)
    # coefficients form an exact representation in Q(sqrt(3)).
    tail_a=last_cost(tetra_zero(a,ud**6),pre)
    tail_b=last_cost(tetra_zero(b,vd**6),pre)
    assert tail_a!=tail_b
    print("E_00 cost gap at m=3, r+s sqrt(3), r =",tail_a[0]-tail_b[0],
          "s =",tail_a[1]-tail_b[1])
    edges=reach(U)
    rivals=reach(V)
    assert edges==[(0,1),(1,0),(1,2),(2,1)]
    assert len(rivals)==6
    print("one-tick links",edges)
    print("rival one-tick links",rivals)
    k=labels.index((1,0,1))
    assert pauli(heis(U,word("IIX")))[k]==0
    coeff=F(pauli(heis(V,word("IIX")))[k],8*vd**2)
    assert coeff==F(1024,22815)
    print("rival XIX coefficient for IIX output",coeff)
    print("PASS  Exact local middle readout, third-tick identification and distinct costs.")


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    run()
