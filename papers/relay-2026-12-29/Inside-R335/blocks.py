"""Independent small cases, no experimental inputs. Exact comparisons use Fraction."""
from fractions import Fraction as F
from itertools import product
from math import acos, pi
from random import Random
from angles import angle

def small_cos(x,y,I):
    return x*y+I*(x+y-1),(1+x*x+2*I*x)*(1+y*y+2*I*y)
def large_cos(x,y,I):
    return 1+I*(x+y-x*y),(1+x*x+2*I*x)*(1+y*y+2*I*y)
def le(u,v,b):
    # u/sqrt(v) <= b
    if u<0:
        return b>=0 or u*u>=v*b*b
    return b>=0 and u*u<=v*b*b

def triples():
    n=0
    for T,I in product((2,3,12,300,10000),map(lambda k:F(k,10),range(11))):
        d=F(1,T)
        for i,j in product(range(1,9),repeat=2):
            x,y=d**i,d**j
            u,v=small_cos(x,y,I)
            assert le(u,v,min(1,-I+4*d+2*d*d))
            u,v=large_cos(x,y,I)
            assert le(-u,v,-(1-d)/(1+d))
            n+=1
    print(n,'unequal-scale pairs of cosine bounds checked exactly.')
    z=angle(F(1),F(512),F(512),F(3,5))
    v=angle(F(512),F(1),F(1),F(3,5))
    assert z[0]-v[1]>F(2,3) and z[1]<F(3,4) and v[1]<F(1,3)
    # Independent exact identity: pi*alpha=acos(-3/5). Bound the limit via
    # approaching it with finite triples at t=10^7 from below.
    u=angle(F(1),F(10**7),F(10**7),F(3,5))[0]
    assert u>F(2,3)+2*F(19,1000)
    print('I=3/5, t=512 is outside the classical region and inside the Bell rectangle.')
    print('I=3/5, one fixed apparatus needs uniform middle error > 0.019.')
    print('Displayed limit lower bound %.8f (floating point)'%((acos(-0.6)/pi-2/3)/2))

def quantiles(masses,K):
    total=sum(masses)
    c=0
    pivots=set()
    for i,m in enumerate(masses):
        for j in range(1,K):
            if c*K<j*total<=(c+m)*K:pivots.add(i)
        c+=m
    old=-1
    for pivot in sorted(pivots)+[len(masses)]:
        assert K*sum(masses[old+1:pivot])<=total
        old=pivot
    assert 2*len(pivots)+1<=2*K-1

def quantizer():
    count=0
    for m in product(range(4),repeat=6):
        if not sum(m):continue
        for k in range(2,9):
            quantiles(m,k)
            count+=1
    print(count,'atomic quantile partitions passed with repeats, plateaus and tails.')

def coupling(p,q):
    # p,q histograms on m cells. Couple identical mass first, then product.
    same=[min(u,v) for u,v in zip(p,q)]
    tv=1-sum(same)
    assert tv==sum(abs(u-v) for u,v in zip(p,q))/2
    m=len(p)
    c=[[int(i==j)*same[i]+((p[i]-same[i])*(q[j]-same[j])/tv if tv else 0)
        for j in range(m)] for i in range(m)]
    assert list(map(sum,c))==p and list(map(sum,zip(*c)))==q
    assert 1-sum(c[i][i] for i in range(m))==tv
    return tv

def square(a):
    return sum(x*x for x in a)
def dyadic():
    rng=Random(335)
    cases=checks=0
    for h,m,seeds in product((3,6,8),(2,5),(1,3)):
        for trial in range(4):
            # one-hot classes vary by seed, site and scale
            def leaf(i):
                a=[]
                for s,j in product(range(seeds),range(3)):
                    k=(i+s+j)%m if not trial else rng.randrange(m)
                    a.extend(F(t==k) for t in range(m))
                return a
            level=[leaf(i) for i in range(2**h)]
            best=None
            while len(level)>1:
                parents=[]
                for a,b in zip(level[::2],level[1::2]):
                    r=[(x+y)/2 for x,y in zip(a,b)]
                    parents.append(r)
                    dd=square([x-y for x,y in zip(a,b)])
                    assert dd==2*(square(a)+square(b))-4*square(r)
                    if best is None or dd<best[0]:best=(dd,a,b)
                    checks+=1
                level=parents
            dd,a,b=best
            assert h*dd<=4*(3*seeds-square(level[0]))
            cost=sum(coupling(a[i:i+m],b[i:i+m]) for i in range(0,len(a),m))/seeds
            assert 4*cost*cost*seeds<=3*m*dd
            assert h*cost**2<=9*m
            cases+=1
    print(cases,'trees and',checks,'splits passed the energy, shared-seed and coupling checks.')

if __name__=='__main__':
    triples()
    quantizer()
    dyadic()
