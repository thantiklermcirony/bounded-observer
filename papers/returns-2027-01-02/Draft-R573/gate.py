"""Exact bounded second-moment readout. No continuous random variable is sampled."""
from collections import Counter
from fractions import Fraction as F
from math import comb
from itertools import product
from finite import energy_counts, race

def check(depth):
    n=4**depth
    # x uses 2*S^2/n, y uses S^2/n. Both bounded by H=2*n.
    N=2*n*n
    def hits(k):
        counts=Counter()
        for i in range(n+1):
            high=k*(2*i-n)**2
            assert 0<=high<=N
            counts[1]+=comb(n,i)*high
            counts[0]+=comb(n,i)*(N-high)
        return F(counts[1],counts[0]+counts[1])
    u,v=hits(2),hits(1)
    assert u==F(1,n) and v==F(1,2*n)
    # Volume event is a separate uniform five-outcome draw.
    p=F(4,5)
    signed=Counter()
    for b,c,f,g in product(range(2),repeat=4):
        target=v if b else u
        prob=(p if b else 1-p)*(p if c else 1-p)
        prob*=(target if f else 1-target)*(target if g else 1-target)
        signed[(2*c-1)*(1-2*b)*f*g]+=prob
    assert sum(signed.values())==1 and signed[1]==signed[-1]>0
    assert signed[1]+signed[-1]==F(2,5*n*n)
    q=race(energy_counts(n),2)[0]
    assert q!=F(2,3)
    print('depth',depth,'levels',N,'gate + and - each',signed[1],
          'energy race mean %.9f'%((2*p-1)*(q*q*(1-p)-(1-q)**2*p)))
    # Pure fair bits with four volume hit indicators, probabilities one eighth and one half.
    ax,ay=F(1,8),F(1,2)
    total=Counter()
    for row in product(range(2),repeat=8):
        probability=F(1)
        for bit,param in zip(row,(ax,ay,ax,ay,u,u,v,v)):
            probability*=param if bit else 1-param
        x,y,r,s,h,i,j,k=row
        total[(s-r)*(x*h*i-y*j*k)]+=probability
    assert sum(total.values())==1 and total[1]==total[-1]>0
    assert all(p.denominator & (p.denominator-1)==0 for p in total.values())
    print('  eight independent binary hits, fair-bit version + and - each',total[1])

for depth in range(5):
    check(depth)
print('Five depths, four-bit and eight-bit gates balanced exactly')
