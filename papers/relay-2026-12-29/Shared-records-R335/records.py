"""R335 supplement. Affine polynomials c+d*z, tested exactly. No arbitrary float choices."""
from itertools import combinations, permutations
from collections import Counter
from fractions import Fraction as F
from math import comb,factorial
from angles import angle
from ticks import pair

def beta(m):
    return F(m*m//4,comb(m,2))

def model(labels):
    # Each coefficient pair multiplies 1 and the formal variable z, respectively.
    if 0 not in labels:
        for p in permutations(labels):
            yield p,(F(1,factorial(len(labels))),F(0))
        return
    m=len(labels)-1
    assert m%2==0
    for p in permutations(labels-{0}):
        d=1/beta(m)
        for j,c,b in [(0,1,-d),(m,1,-d),(m//2,0,2*d)]:
            yield p[:j]+(0,)+p[j:],(F(c,2*factorial(m)),F(b,2*factorial(m)))

def project(dist,keep):
    result={}
    for order,(a,b) in dist:
        key=tuple(i for i in order if i in keep)
        u,v=result.get(key,(0,0))
        result[key]=u+a,v+b
    return {k:v for k,v in result.items() if v!=(0,0)}

def target(triple):
    return {p:( (F(1,6),F(0)) if 0 not in triple else
                (F(0),F(1,2)) if p[1]==0 else
                (F(1,4),-F(1,4)) ) for p in permutations(triple)}

def main():
    z=angle(F(1),F(5),F(5),F(1))
    assert beta(5)<z[0]<=z[1]<beta(4)
    assert F(1)-F(10**2,2*6**2)==-F(7,18)
    assert 1+3*F(-7,18)==-F(1,6)
    print('t=5, I=1. z bracket',z[0],z[1],'between',beta(5),'and',beta(4))
    seen={}
    labels=set(range(6))
    for i in labels:
        use=labels-{i}
        d=list(model(use))
        for w in z:assert all(a+b*w>=0 for _,(a,b) in d)
        assert project(d,set())=={():(1,0)}
        for k in range(1,6):
            for l in combinations(use,k):
                subset=frozenset(l)
                rank=project(d,subset)
                assert seen.setdefault(subset,rank)==rank
                if k==3:assert rank==target(subset)
    assert len(seen)==62
    print('Six laws agree as affine polynomials on all overlaps. All 62 nonempty proper subsets checked.')
    print('Every triple matches every target rank. No rounded z used in these identities.')
    counts=Counter()
    for p in permutations(range(6)):
        h=sum((p.index(i)-p.index(0))*(p.index(j)-p.index(0))<0
              for i,j in combinations(range(1,6),2))
        counts[h]+=1
        assert h==p.index(0)*(5-p.index(0))
    assert counts=={0:240,4:240,6:240} and 10*z[0]>6
    print('Across all 720 global orders, straddling counts',sorted(counts.items()),'target > 6.27')
    assert 10*z[0]>F(627,100)
    for r in range(1,1001):
        assert beta(2*r)-beta(2*r+1)==F(1,4*r*r-1)
    print('Checked 1000 successive capacity drops.')
    for t,n in [(1600,4),(1500,5)]:
        a,b=pair(t,n)[0]
        assert b<beta(3) if n==4 else a>beta(3)
    print('R335 interval endpoints straddle the four-record limit 2/3.')

if __name__=='__main__':
    main()
