"""Exact coefficient-space tests for the two comparison channels. No dependencies."""
from math import gcd
from fractions import Fraction as F
from itertools import product
from collections import Counter

def kernel(m,n,a,b):
    # Odds t=s^n, r=s^m. Each column has a single 1 indexed by its power.
    powers=Counter(n*i+m*j for i in range(a+1) for j in range(b+1))
    return sum(k-1 for k in powers.values())

def gap(r,t,m,n):
    return (t**m-r**n)/((1+t)**m*(1+r)**n)
checks=0
for m,n in product(range(1,10),repeat=2):
    if gcd(m,n)!=1:continue
    for a,b in product(range(11),repeat=2):
        assert kernel(m,n,a,b)==max(a-m+1,0)*max(b-n+1,0)
        checks+=1
    for s in [F(1,4),F(1),F(3),F(7,3)]:
        r=s**m
        assert gap(r,s**n,m,n)==0
        if s!=1:
            assert (r-1)*gap(r,s**(n+1),m,n)>0
            assert (r-1)*gap(r,s**(n-1),m,n)<0
print(checks,'degree/rank comparisons on reduced rational exponents')
print('m=2 n=1 with two variance races and one volume race, null dimension',kernel(2,1,2,1))
# Opposite deviations cancel under a pooled orientation statistic.
r=F(4)
a,b=gap(r,F(1),2,1),gap(r,F(4),2,1)
w=b/(b-a)
assert 0<w<1 and w*a+(1-w)*b==0
assert w*a*a+(1-w)*b*b>0
print('fixed r=4, fluctuation odds 1 or 4, weight on first',w)
print('signed mean',w*a+(1-w)*b,'same-pair square',w*a*a+(1-w)*b*b)
# Enumerate both independent volume bits and both energy bits.
for r,t in product([F(1,4),F(1),F(2),F(8)],repeat=2):
    p,q=r/(1+r),t/(1+t)
    probs=Counter()
    for B,D,X,Y in product(range(2),repeat=4):
        pr=(p if B else 1-p)*(p if D else 1-p)*(q if X else 1-q)*(q if Y else 1-q)
        sign=(2*D-1)*(X*Y*(1-B)-(1-X)*(1-Y)*B)
        probs[sign]+=pr
    assert sum(probs.values())==1 and probs[1]-probs[-1]==(2*p-1)*gap(r,t,2,1)
print('16 four-bit probability tables checked by exhaustive enumeration')
