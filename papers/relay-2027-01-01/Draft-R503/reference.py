"""Exact finite reference budget and a test of the commuting local readout."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from math import comb, prod
import numpy as np
from hidden import check

def strings(n):
    return list(product((-1,1),repeat=n))

@lru_cache(None)
def bias(n,s):
    p = (1+s)/2
    q = 1-p
    return sum(comb(n,j)*abs(p**j*q**(n-j)-q**j*p**(n-j))
               for j in range(n+1))/2

def law(xs,s):
    return prod(((1+x*s)/2 for x in xs),start=Q(1))

def direct(k,m,s,t):
    # Evaluate both decision losses after summing over each two-point orbit.
    risk = Q(0)
    for suffix in strings(k+m-1):
        x = (1,)+suffix
        a = law(x[:k],s)
        b = law(x[:k],-s)
        c = law(x[k:],t)
        d = law(x[k:],-t)
        risk += min(a*c+b*d,b*c+a*d)/2
    return risk

def kronall(mats):
    out = np.array([[1.]])
    for a in mats:
        out = np.kron(out,a)
    return out

def readout(n):
    r = np.array([[0.,-1.],[1.,0.]])
    ops = [kronall([r if i==j else np.eye(2) for i in range(n)])
           for j in range(n)]
    eye = np.eye(2**n)
    W = [np.kron(a,a) for a in ops]
    local = [ops[0]@op for op in ops[1:]]
    effects = {}
    for z in strings(n-1):
        M = eye.copy()
        for s,g in zip(z,local):
            M = M@((eye+s*g)/2)
        check(M.T,M)
        check(M@M,M)
        effects[z] = M
    check(sum(effects.values()),eye)
    for x in strings(n):
        D = np.eye(4**n)
        for s,g in zip(x,W):
            D = D@((np.eye(len(D))+s*g)/4)
        check(np.trace(D),1)
        for a,U in effects.items():
            for b,V in effects.items():
                got = np.sum(np.kron(U,V)*D)
                expected = all(u*v==x[0]*w for u,v,w in zip(a,b,x[1:]))
                check(got,float(expected)/len(effects))

checks = 0
for n in range(1,5):
    readout(n)
for k in range(1,6):
    for m in range(5):
        for s,t in product(map(Q,['0','1/3','3/5','1']),repeat=2):
            assert direct(k,m,s,t)==(1-bias(k,s)*bias(m,t))/2
            checks += 1
print('Local projectors recovered the orbit for every sector at 1 to 4 pairs.')
print(checks,'exact rational Bayes risks matched direct enumeration.')
for s in [Q(1,20),Q(1,3),Q(3,5),Q(9,10),Q(1)]:
    for r in range(1,21):
        assert bias(2*r,s)==bias(2*r-1,s)
        assert bias(2*r+1,s)-bias(2*r-1,s)==s*comb(2*r,r)*((1-s*s)/4)**r
    for budget in range(2,42):
        a=1+2*((budget-2)//4)
        b=2*(budget//2)-a
        assert bias(a,s)*bias(b,s)==max(bias(i,s)*bias(budget-i,s)
                                         for i in range(budget+1))
print('200 equal-strength allocation optima matched full budget sweeps.')
print('Target strength 0.6. Independent reference strength 0.6.')
print('Targets   References    Best success')
for k,m in [(1,0),(1,1),(5,1),(9,1),(101,1),(1,5),(5,5),(9,9),(15,15),(101,101)]:
    val = (1+bias(k,Q(3,5))*bias(m,Q(3,5)))/2
    print(f'{k:7d} {m:12d}    {float(val):.9f}   error {float(1-val):.3e}')
