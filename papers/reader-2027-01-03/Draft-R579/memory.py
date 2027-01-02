"""Exact independent-gap toy transfers. A finite integer construction with bounds."""
from fractions import Fraction as F
from itertools import product
import numpy as np

# Each ternary input is either endpoint. Each selected reference bit is initially fair.
swap={(-1,1):(0,0),(0,0):(-1,1),(0,1):(1,0),(1,0):(0,1)}
for k in range(1,9):
    n=2**k
    base=2*n+2
    h=[base**j for j in range(k)]
    energies=[sum((x>>i&1)*s for i,s in enumerate(h)) for x in range(n)]
    assert len(set(energies))==n
    for i,s in enumerate(h):
        outputs=set()
        middle=0
        mem=[0]*n
        for x in range(n):
            bit=(x>>i)&1
            for a in [-1,0,1]:
                b,w=swap.get((a,bit),(a,bit))
                y=x^((bit^w)<<i)
                assert a*s+energies[x]==b*s+energies[y]
                outputs.add((y,b))
                if a:
                    middle+=int(b==0)
                    mem[y]+=1
        assert len(outputs)==3*n and middle==n and set(mem)=={2}
    print("settings %d, memory levels %d, centre 1/2 and identical returned state for every setting"%(k,n))

# Uniform balances on small independent finite fibres. Probability bounds are
# checked by linear programs over *all* possible final joint energy populations,
# a relaxation of unitary dynamics. Index i is the measured apparatus level.
from scipy.optimize import linprog
def best(p):
    L=len(p)
    rows=[];rhs=[]
    for i,x in enumerate(p):
        rows.append([int(j==i) for j in range(L) for b in (-1,0,1)])
        rhs.append(x)
    for t in range(-1,L+1):
        rows.append([int(j+b==t) for j in range(L) for b in (-1,0,1)])
        rhs.append(sum(p[i]/2 for i in [t-1,t+1] if 0<=i<L))
    sol=linprog([0,-1,0]*L,A_eq=rows,b_eq=rhs,method="highs")
    assert sol.success
    return -sol.fun
rng=np.random.default_rng(5799)
for L in range(1,10):
    for j in range(12):
        p=rng.random(L) if j else np.ones(L)
        p/=p.sum()
        assert best(p)<=1-max(p)+1e-9
print("108 relaxed coupling LPs obeyed the maximum-atom bound")
# Conditional guessing bound and entropy chain on general finite arrays.
for k in range(1,7):
    coords=np.array(list(product([0,1],repeat=k)))
    for j in range(25):
        w=rng.random(len(coords))
        w[rng.random(len(coords))>.7]=0
        if not w.sum(): w[0]=1
        w/=w.sum()
        pos=w>0
        H=-w[pos]@np.log(w[pos])
        r=1.
        for i in range(k):
            z=coords[:,i]
            codes=np.delete(coords,i,axis=1)@(2**np.arange(k-1))
            P=np.bincount(2*codes+z,weights=w,minlength=2**k)
            r*=P.reshape(-1,2).max(axis=1).sum()
        assert r>=np.exp(-H)-1e-12 and r*pos.sum()>=1-1e-12
print("150 nonuniform reference distributions passed the guessing bound")
# Control, six distinct commensurate gaps on a six-bit register.
for s in [1,2,4,8,16,32]:
    assert set(x^s for x in range(64))==set(range(64))
    assert all(abs((x^s)-x)==s for x in range(64))
print("Commensurate grid control passed")
