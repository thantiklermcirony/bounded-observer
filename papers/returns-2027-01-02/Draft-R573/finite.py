"""Exact finite fair-current model. Enumerate energies using binomial counts."""
from collections import Counter
from fractions import Fraction as F
from math import comb
from bisect import bisect_left
def energy_counts(n):
    counts=Counter()
    for i in range(n+1):
        counts[(2*i-n)**2]+=comb(n,i)
    hist=Counter()
    for u,a in counts.items():
        for v,b in counts.items():
            hist[u+v]+=a*b
    assert sum(hist.values())==4**n
    assert sum(v*w for v,w in hist.items())==2*n*4**n
    return hist

def race(h,odds):
    keys=sorted(h)
    cumulative=[0]
    for key in keys:cumulative.append(cumulative[-1]+h[key])
    win=tie=0
    for e,n in h.items():
        j=bisect_left(keys,e*odds)
        win+=n*cumulative[j]
        tie+=n*h.get(e*odds,0)
    total=cumulative[-1]**2
    return F(2*win+tie,2*total),F(tie,total)
if __name__ == '__main__':
    p=F(4,5)
    print('Equal-noise rescaling t=2, volume odds r=4, ties decided by fresh fair bits')
    for j in range(5):
        n=4**j
        h=energy_counts(n)
        q,tie=race(h,2)
        assert race(h,1)[0]==F(1,2)
        assert race(h,F(1,2))[0]==1-q
        expectation=(2*p-1)*(q*q*(1-p)-(1-q)**2*p)
        assert q!=F(2,3) and expectation!=0
        print('depth',j,'sources per draw',n,'ties %.9f q %.9f mean % .9f'%
              (tie,q,expectation))
    assert abs(expectation)<F(1,1000)
    print('All populations computed as exact fractions with displays rounded')
