"""Exact tests for paired count closure, plus a small finite-time example."""
import itertools as it
from fractions import Fraction as Q
from math import prod
import numpy as np


def ideals(pred):
    return [i for i in range(1<<len(pred))
            if all(not (i>>j)&1 or i & p == p for j,p in enumerate(pred))]


def rows(pred):
    sites=ideals(pred)
    have=set(sites)
    # A coefficient +1 is an available addition, -1 an available deletion.
    return {x:tuple((1-2*((x>>i)&1)) if x^(1<<i) in have else 0
                    for i in range(len(pred))) for x in sites}


def solve(A,y):
    # Exact elimination. Injectivity means every pivot exists.
    a=[list(map(Q,row))+[Q(value)] for row,value in zip(A,y)]
    n=len(a[0])-1
    for i in range(n):
        k=next(k for k in range(i,len(a)) if a[k][i])
        a[i],a[k]=a[k],a[i]
        a[i]=[v/a[i][i] for v in a[i]]
        for j in range(len(a)):
            if i!=j and a[j][i]:
                a[j]=[x-a[j][i]*z for x,z in zip(a[j],a[i])]
    if any(r[n] for r in a[n:]):return None
    return [r[n] for r in a[:n]]


def count_small():
    print("cells | natural labelled orders | mean law | separate rates")
    for m in range(1,6):
        tests=mean=full=0
        for p in it.product(*(range(2**i) for i in range(m))):
            if any(p[k] & ~p[j] for j in range(m) for k in range(j) if p[j]>>k&1):
                continue
            R=rows(p)
            tests+=1
            rank=[i.bit_count() for i in R]
            mu=Q(sum(rank),len(R))
            w=solve(R.values(),[2*(mu-r) for r in rank])
            if w is None or min(w)<=0:continue
            assert 2*mu==m
            mean+=1
            if all(sum(u for u,a in zip(w,row) if a<0)==i.bit_count()
                   for i,row in R.items()):
                full+=1
                assert not any(p)
        print(m,tests,mean,full)
        assert full==1


def box(*sizes):
    pts=list(it.product(*(range(t) for t in sizes)))
    pred=tuple(sum(1<<i for i,x in enumerate(pts) if x!=y and
                   all(a<=b for a,b in zip(x,y))) for y in pts)
    return pts,rows(pred)


def rectangles():
    for a,b in [(1,4),(2,2),(2,4),(3,3),(3,4),(4,4)]:
        pts,R=box(a,b)
        weights=[(a+j-i)*(b+i-j) for i,j in pts]
        goal=[a*b-2*i.bit_count() for i in R]
        assert solve(R.values(),goal)==weights
        if a==b==2:
            def rates(x):
                return [sum(w for w,k in zip(weights,R[x]) if k==q) for q in (1,-1)]
            assert np.array_equal(np.add(rates(0),rates(3)),[7,3])
            assert np.array_equal(np.add(rates(1),rates(1)),[12,8])
    print("Six exact rectangular recoveries, including the two-copy noise counterexample")


def three():
    pts,R=box(2,2,2)
    assert solve(R.values(),[8-2*i.bit_count() for i in R]) is None
    x,y,z=(1<<pts.index(t) for t in [(1,0,0),(0,1,0),(0,0,1)])
    mismatches=[(1,1+x+y,1+x,1+y),(1+x+z,1+y+z,1+z,1+x+y+z)]
    for p in range(256):
        w=[(1+(p>>j&1)) for j in range(8)]
        d={i:sum(a*b for a,b in zip(r,w)) for i,r in R.items()}
        A,B=(d[i]+d[j]-d[k]-d[l] for i,j,k,l in mismatches)
        assert A+B==-w[0] and max(abs(2*A),abs(2*B))>=w[0]
    print("Three-axis witness: 256 positive assignments, mismatch identity exact.")
    X=list(R)
    H=np.array([[(a^b).bit_count()==1 for b in X] for a in X],float)
    e,U=np.linalg.eigh(H)
    def histogram(i,t):
        v=U@(np.exp(-1j*e*t)*U[X.index(i)])
        return np.bincount([a.bit_count() for a in X],weights=abs(v)**2,minlength=9)
    def diff(pair,t):
        i,j,k,l=pair
        return np.convolve(histogram(i,t),histogram(j,t))-np.convolve(histogram(k,t),histogram(l,t))
    for t in (.00025,.1,.25,.5):
        tv=[sum(abs(diff(pair,t)))/2 for pair in mismatches]
        if 16*38**4*t*t<=3:assert max(tv)>=t*t/8
        print(f"unit couplings, time {t:.5f} | pair A TV {tv[0]:.9f}, pair B TV {tv[1]:.9f}")
        if t==.5:
            for pair in mismatches:
                d=diff(pair,t)
                print("positive event",np.where(d>1e-10)[0].tolist(),"mean gap",round(float(d@np.arange(17)),8))
    assert max(tv)>.01


if __name__=="__main__":
    count_small()
    rectangles()
    three()
