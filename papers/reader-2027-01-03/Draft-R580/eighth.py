"""Exact eight-site-period delay bound. Uses integer matrices and no spectra."""
from itertools import product
import numpy as np
from math import gcd
from fractions import Fraction as F
from functools import reduce

# Walk exp(i x Z) exp(i y X), related to the X,Y walk by a common
# constant basis rotation. Coefficients of t steps multiplied by 2**t.
I=np.eye(2,dtype=np.int64)
X=I[::-1];Z=np.diag([1,-1])
def stages(v):
    W={(0,0):I}
    for t in range(1,5):
        R={}
        for (x,y),A in W.items():
            for a,b in product([1,-1],repeat=2):
                p=((x+v*a)%8,(y+v*b)%8)
                J=((I+a*Z)//2)@(I+b*X)
                R[p]=R.get(p,0)+J@A
        W={p:A for p,A in R.items() if np.any(A)}
        assert np.array_equal(sum(x.T@x for x in W.values()),(4**t)*I)
        yield W
D=list(product([-1,0,1],repeat=2))
# Precompute coefficient array for each shift phase of each term
# W(k+u)^dagger K(k) S(k) in the input displacement basis.
def transfer(A,B):
    terms=[]
    for (x,y),W in A.items():
        T=np.zeros((36,36),dtype=np.int64)
        for (i,j),S in B.items():
            K=np.kron(W.T,S.T)
            for a,(p,q) in enumerate(D):
                new=(((p-x+i+1)%8)-1,((q-y+j+1)%8)-1)
                if new in D:
                    b=D.index(new)
                    T[4*b:4*b+4,4*a:4*a+4]+=K
        terms.append((x,y,T))
    return terms
st=[transfer(a,b) for a,b in zip(stages(1),stages(2))]
# Represent the eighth root w by multiplication on Z[w], w^4=-1.
z=np.diag([1,1,1],-1);z[0,3]=-1
rots=[np.linalg.matrix_power(z,i) for i in range(8)]
assert np.array_equal(rots[4],-np.eye(4))
def gram(u,v):
    G=88064*np.eye(144,dtype=np.int64) # (43/32)*256^2
    for t,T in enumerate(st,1):
        A=sum(np.kron(B,rots[(-u*x-v*y)%8]) for x,y,B in T)
        assert np.max(abs(A))<=256
        G-=(A.T@A)*(16**(4-t))
    div=reduce(gcd,G.ravel().tolist())
    assert div>0
    return G//div

def split(G):
    left=set(range(len(G)))
    while left:
        todo={min(left)};done=[]
        while todo:
            i=todo.pop();done.append(i);left.remove(i)
            todo.update(set(map(int,np.flatnonzero(G[i]))) & left)
        yield G[np.ix_(done,done)]

def excess(A):
    # Integer-preserving symmetric elimination, removing a zero row only
    # when it vanishes identically. For positive pivots use a Schur complement.
    assert np.array_equal(A,A.T)
    n=len(A);Y=A.tolist()
    last=1;null=0
    for k in range(n):
        u=Y[k]
        pv=u[k]
        assert pv>=0
        if pv==0:
            assert not any(u[k:])
            null+=1
            continue
        for i in range(k+1,n):
            v=Y[i]
            q=u[i]
            for j in range(i,n):
                v[j],rem=divmod(pv*v[j]-q*u[j],last)
                assert rem==0
        last=pv
    return null

from collections import Counter
counts=Counter()
for u,v in product(range(8),repeat=2):
    G=gram(u,v)
    null=sum(excess(A) for A in split(G))
    counts[null]+=1
assert counts=={0:48,4:16},counts
print("64 rational PSD checks for four delays on 8 by 8 sites")
print("48 positive definite, 16 singular in the real root representation")
print("Sharp upper fraction within one site of the back-projected origin",F(43,128))
print("Five accepted tests all within the box <= %.9f"%float(F(43,128)**5))
