"""Optimal binary comparison for the specified independent copies."""
from fractions import Fraction as F
from math import comb
from itertools import product
if not __debug__:raise RuntimeError('Enable assertions')

def states():
    # The sign tag distinguishes two disjoint measured distributions.
    for t in [1,-1]:
        mass=F(0)
        for a,b,c,bit in product(range(2),repeat=4):
            s=2*bit-1
            p=F(((-1)**(a+b)+s*t*(-1)**c)**2,32)
            if p:assert s*(-1)**(a+b+c)==t
            mass+=p
        assert mass==1
    print('All 32 outcomes across both tagged states have the required parity support.')

def risk(n,c):
    p=(1+c)/2
    q=F(1,2**n)
    per=[p**k*(1-p)**(n-k) for k in range(n+1)]
    cut=next(i for i,s in enumerate(per) if s>=q)
    assert all((s>=q)==(k>=cut) for k,s in enumerate(per))
    false=sum(comb(n,k)*q for k in range(cut,n+1))
    hit=sum(comb(n,k)*per[k] for k in range(cut,n+1))
    best=sum(comb(n,k)*min(q,per[k]) for k in range(n+1))/2
    assert best==(false+1-hit)/2
    if n<=4:
        brute=1
        for accept in product(range(2),repeat=n+1):
            r=sum(comb(n,k)*(q if accept[k] else per[k]) for k in range(n+1))/2
            brute=min(brute,r)
        assert best==brute
    if n==20:
        print('visibility',c,'require',cut,'of 20','false alarm',false,'hit %.9f'%float(hit),'equal-prior error',best)
    if c==1:assert best==q/2
    if c==0:assert best==F(1,2)
states()
for n in range(1,21):
    for c in (F(0),F(1,2),F(4,5),F(1)):risk(n,c)
print('80 exact decision problems checked. All 20 trials are retained in the displayed cases.')
