"""Exact deadlines, fairness, loss polynomials and rational certificates."""
from fractions import Fraction as F
from math import comb as C
from itertools import product
from collections import Counter

def fail(t,b,p):
    m=2**b
    return sum((C(t,j)%m)*p**j*(1-p)**(t-j) for j in range(t+1))

def coeffs(t,b):
    # Polynomial in e=(1-2p)**2.
    a=[0]*(t+1)
    for j in range(t+1):
        z=C(t,j)%(1<<b)
        for k in range(j+1):
            for r in range(t-j+1):
                a[k+r]+=z*(-1)**k*C(j,k)*C(t-j,r)
    assert all(x==0 for x in a[1::2])
    return [F(x,1<<t) for x in a[::2]]

def bern(c):
    d=len(c)-1
    return [sum(c[i]*F(C(k,i),C(d,i)) for i in range(k+1)) for k in range(d+1)]

def split(B):
    left,right=[],[]
    while B:
        left.append(B[0]);right.append(B[-1])
        B=[(x+y)/2 for x,y in zip(B,B[1:])]
    return left,right[::-1]

def verify(B,depth=0):
    if min(B)>=0:
        return [depth]
    assert depth<18
    a,b=split(B)
    return verify(a,depth+1)+verify(b,depth+1)

def poly(c,x):
    return sum(a*x**k for k,a in enumerate(c))

def certificate(t,b,slope,near):
    c=coeffs(t,b)
    for p in [F(0),F(1,10),F(1,4),F(1,2),F(3,4),F(1)]:
        assert fail(t,b,p)==poly(c,(1-2*p)**2)
    levels=verify(bern([slope-c[1]]+[-x for x in c[2:]]))
    lower=(poly(c,near)-c[0])/near
    assert lower<=slope and slope-lower<F(1,1000)
    print(f'{t} transitions / {b} bits: base={c[0]}, best slope between {float(lower):.8f} and {slope}')
    print(f'  intervals={len(levels)}, maximum bisections={max(levels)}, witness e={near}')
    assert c[0]+slope/256<=F(1,100)
    print(f'  at mean squared imbalance <= 1/256: success lower estimate {100*float(1-c[0]-slope/256):.6f}%')

def stream(t,b):
    m=1<<b
    n=[1]
    for i in range(1,t+1):
        n=[(x+y)%m for x,y in zip([0]+n,n+[0])]
        assert n==[C(i,j)%m for j in range(i+1)]

def rank(w):
    r=sum(w);v=0
    for i,k in enumerate(w):
        if k:
            v+=C(len(w)-i-1,r)
            r-=1
    return v

def assign(w,M):
    k=rank(w)
    return k%M if k<C(len(w),sum(w))//M*M else None

if __name__=='__main__':
    for t in range(1,13):
        for b in range(1,6):
            count=Counter()
            for w in product([0,1],repeat=t):
                count[sum(w),assign(w,1<<b)]+=1
            for j in range(t+1):
                assert count[j,None]==C(t,j)%(1<<b)
                assert all(count[j,k]==C(t,j)//(1<<b) for k in range(1<<b))
    print('All change strings through length 12 verified.')
    for b in (1,16,38,54):
        stream(128,b)
        first=next(t for t in range(1,128) if C(t,t//2)>=1<<b)
        assert (b,first) in [(1,2),(16,19),(38,42),(54,58)]
        print(f'{b} bits: positive yield starts at {first} transitions')
        for p in [F(1,2),F(1,4),F(1,10)]:
            t=next(i for i in range(first,230) if fail(i,b,p)<=F(1,100))
            print(f'  sector {p}: first 99% by {t} transitions, {t+1} readings')
    certificate(56,38,F(1801,1000),F(4723,10000))
    certificate(72,54,F(2317,1000),F(3563,10000))
    for b,t in [(38,56),(54,72)]:
        a=1-fail(t,b,F(1,2))
        print(f'{b} bits, balanced: {a} success. All 534 pass the source stage at this model point: {float(a**534):.8f}')
    for t in [1,2,4,8,16,32,64]:
        assert fail(t,1,F(1,2))==F(2,2**t)
    assert F(255,256)**1177<F(1,100)<=F(255,256)**1176
    print('Independent pulse calibration: zero repeats in 1177 trials.')
