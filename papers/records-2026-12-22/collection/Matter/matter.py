"""Offline checks for Matter.md, using only the Python standard library.

All charge arithmetic is rational or integral. Trigonometric values and
Fourier matrices are illustrations checked numerically. No fit is made.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import cos, sin, pi, sqrt, prod
from cmath import exp

def shadow(labels, n):
    p = Counter(labels)
    mask = (1<<n)-1
    for j in range(n):
        # Use projected keys, avoiding a 2**31 loop on sparse counterexamples.
        key = lambda x: x & ~(1<<j)
        if Counter(key(x) for x in labels)!=Counter(key(x^mask) for x in labels):
            return False
    return True

def wordset(n):
    return [x for x in range(1<<n) if x.bit_count()%2==0]

def closed_contrast(t, n, k):
    return sin(t*sqrt((n-k)/(k*n)))**k * sin(t*sqrt(k/((n-k)*n)))**(n-k)

def charges():
    words=wordset(5)
    assert len(words)==16 and shadow(words,5)
    q6=lambda x: -2*(x&7).bit_count()+3*(x>>3).bit_count()
    wt=[q6(x) for x in words]
    assert Counter(wt)==Counter({0:1,-4:3,1:6,6:1,2:3,-3:2})
    a=[F(sum(q**k for q in wt),16) for k in range(6)]
    assert a[1]==a[3]==0 and a[2]==F(15,2) and a[5]==270
    assert a[5]**2/a[2]**5==F(384,125)
    # Other anomaly traces using left-handed multiplets.
    assert 2*1+(-4)+2==0 and 3*1-3==0
    assert 2-1-1==0 and (3+1)%2==0
    y2=F(sum(q*q for q in wt),36)
    t2=4*F(1,2)
    assert (y2+t2)/t2==F(8,3)
    response=lambda b:(28-3*b)/(6+9*b)
    assert response(F(4,9))==F(8,3) and response(F(16,21))==2
    edge=lambda n8:F(4*n8,10+4*n8)
    assert edge(2)==F(4,9) and edge(8)==F(16,21)
    print('6Y counts', dict(sorted(Counter(wt).items())))
    print('normalized fifth moment squared',a[5]**2/a[2]**5)
    assert F(7,8)**10*F(2,9375)>F(1,140)**2
    assert F(1,200000)<F(1,320)**2 and F(5,2)**2/F(7**7)<F(1,320)**2
    def bias(t):return abs(sum(sin(t*q/sqrt(float(a[2]))) for q in wt)/len(wt))
    for t in [.1,.25,.5,1,pi/2]:
        val=bias(t)
        assert abs(val-closed_contrast(t,5,2))<1e-14
        assert val>t**5/140
        for n in range(5,52,2):
            for k in range(1,n//2+1):
                if (n,k)!=(5,2):assert closed_contrast(t,n,k)<t**5/320
        print('t %.9f, bias %.10f, optimal one-probe success %.10f'%(t,val,(1+val)/2))
    t=pi/sqrt(.3)
    assert bias(t)<1e-12 and abs(closed_contrast(t,7,3))>1e-4
    # With no neutral reference the centred generator can have equal increments.
    assert sin(1/sqrt(5))**5>bias(1)
    # Without decorrelation mix one half of the trace with a silent pair.
    noisy=words+[0,31]*8
    assert shadow(noisy,5)
    assert sum((1-2*(x&1))*(1-2*((x>>1)&1)) for x in noisy)!=0
    # Same distribution without deletion symmetry but with uncorrelated labels.
    ext=wt+[0]*16
    assert len(ext)==32 and ext[0]==sum(ext)==sum(u**3 for u in ext)==0
    def character(x,r):return (-1)**((x&r).bit_count())
    coeff=[F(sum(u*character(j,r) for j,u in enumerate(ext)),32) for r in range(1,32)]
    assert sum(coeff)==0 and sum(x*x for x in coeff)==a[2]/2
    for j,q in enumerate(ext):
        assert sum(c*character(j,r) for r,c in enumerate(coeff,1))==q
    labels=[sum((1<<i)*((1-character(j,i+1))//2) for i in range(31)) for j in range(32)]
    assert not shadow(labels,31)
    for i in range(31):
        for j in range(i+1,31):
            assert sum((-1)**(((w>>i)^(w>>j))&1) for w in labels)==0
    dil=abs(sum(sin(q/sqrt(float(a[2])/2)) for q in ext)/32)
    assert abs(dil-bias(sqrt(2))/2)<1e-14 and dil>bias(1)
    print('bias at t=1 without either one of two hypotheses',round(dil,10))
    print('bias with equal increments and no neutral label',round(sin(1/sqrt(5))**5,10))

def family():
    def matrix(n):
        return [[exp(2j*pi*k*l/n)/sqrt(n) for k in range(n)] for l in range(n)]
    def score(U):
        pairs=list(combinations(range(len(U)),2))
        return sum(abs((U[i][a]*U[j][b]*(U[j][a]*U[i][b]).conjugate()).imag)
            for i,j in pairs for a,b in pairs)/len(pairs)**2
    for g in range(2,21):
        val=score(matrix(g))
        if g==2:assert val<1e-14
        if g==3:assert abs(val-1/(6*sqrt(3)))<1e-14
        if g>=4:assert val<=1/g**2 +1e-13
    print('Three-copy capacity %.9f, CKM J (PDG 2025) %.8f'%(1/(6*sqrt(3)),3.12e-5))
    assert F(1,16)**2<F(1,108)
    # Sum rather than mean for prime Fourier orders is a different reward.
    assert score(matrix(5))*10**2>score(matrix(3))*3**2
    # Independent one-loop route, first 39 candidate total dimensions.
    for n in range(5,44,2):
        good=[k for k in range(2,n//2+1) if 11*k>2*3*2**(n-4)]
        assert good==([2] if n==5 else [])
    assert 11*3>2*2*2**3 # L=7 countermodel with two generations
    assert [g for g in range(3,10) if 11*2>4*g]==[3,4,5]

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    charges()
    family()
    print('Matter checks passed.')
