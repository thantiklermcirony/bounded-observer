"""Exact large-M coefficients. Rational grid used only for finite static replay."""
from fractions import Fraction as Q
from math import factorial as fac, comb
from collections import Counter

def solve(cols,values):
    N=len(cols)
    a=[[c[i] for c in cols]+[values[i]] for i in range(N)]
    for k in range(N):
        j=next(i for i in range(k,N) if a[i][k])
        a[k],a[j]=a[j],a[k]
        a[k]=[q/a[k][k] for q in a[k]]
        for i in range(N):
            if i!=k:a[i]=[x-a[i][k]*y for x,y in zip(a[i],a[k])]
    return [row[-1] for row in a]

def mul(a,b):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(len(a))]

def profile(theta,drift,n):
    log=[(-1)**(j+1)*sum(x**(j+1) for x in theta)/2 for j in range(n)]
    log[0]-=drift
    p=[Q(1)]
    for j in range(n):p.append(sum(log[i]*p[j-i] for i in range(j+1))/(j+1))
    return p

def occ(modes,energy):
    if not modes:
        if energy==0:yield ()
        return
    k=modes[0][0]
    for i in range(energy//k+1):
        for o in occ(modes[1:],energy-i*k):yield (i,)+o

def amp2(p,gammas):
    v=p[:]
    for g in gammas:v=mul(v,[Q(0)]+[(-g)**j for j in range(1,len(p))])
    v=[fac(i)*x for i,x in enumerate(v)]
    return mul(v,v)[2:]

def line(modes,E,p):
    z=[Q(0)]*(len(p)-2)
    for ns in occ(modes,E):
        gs=[]
        w=Q(1)
        for r,(_,g) in zip(ns,modes):
            gs.extend([g]*r)
            w*=Q(comb(2*r,r),4**r)
        z=[x+w*y for x,y in zip(z,amp2(p,gs))]
    return z

def check():
    a,b,c,d,e=Q(1,3),Q(1,2),Q(1),Q(3,2),Q(2)
    truth=[(1,a),(1,a),(1,b),(2,b),(2,c),(3,a),(3,d),(3,e),(5,c)]
    hidden=[c,d]
    drift=Q(2,3)
    theta=sorted([g for _,g in truth]+hidden)
    grid=sorted(set(theta))
    n=len(grid)+1
    p=profile(theta,drift,n)
    log=[]
    for i in range(n):log.append((i+1)*p[i+1]-sum(log[j]*p[i-j] for j in range(i)))
    counts=solve([[x**i for i in range(2,n+1)] for x in grid],
                 [2*(-1)**i*log[i-1] for i in range(2,n+1)])
    assert counts==[theta.count(x) for x in grid]
    assert -log[0]-sum(x*y for x,y in zip(grid,counts))/2==drift
    columns=[amp2(p,[g]) for g in grid]
    for m in range(2,n+1):
        coef=solve([[g**i for g in grid] for i in range(2,n+1)],[z[m-2] for z in columns])
        assert all(t==0 for t in coef[m-1:])
        assert coef[m-2]==(-1)**(m-2)*sum(fac(r)*fac(m-r) for r in range(1,m))
    got=[]
    for k in range(1,6):
        y=line(truth,k,p)
        lower=line(got,k,p)
        solutions=solve(columns,[2*(x-v) for x,v in zip(y,lower)])
        assert all(t>=0 and t.denominator==1 for t in solutions)
        new=[g for g,t in zip(grid,solutions) for _ in range(int(t))]
        if k==4:assert not new and any(y)
        if k in [2,3]:assert any(lower) and new
        got.extend((k,g) for g in new)
        print("Half-energy",k,"| new products",','.join(map(str,new)) or 'none (harmonics only)')
    assert sorted(got)==sorted(truth)
    remaining=Counter(theta)-Counter(g for _,g in got)
    assert remaining==Counter(hidden)
    print("Remaining concentrated products:",','.join(map(str,sorted(remaining.elements()))),"drift",drift)
    print("PASS. Exact coefficient data. Candidate grid for static inversion only.")

if __name__=='__main__':check()
