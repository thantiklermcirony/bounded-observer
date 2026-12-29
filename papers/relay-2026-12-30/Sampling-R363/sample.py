"""Exact certificates and an illustrative sampler for the two-by-two test."""
from fractions import Fraction as F
from math import comb, ceil, log, sqrt
from random import Random


def rank_one(c):
    if not c or not c[0] or any(len(r)!=len(c[0]) for r in c):
        return False
    return all(x>0 and x*c[0][0]==row[0]*c[0][j]
               for row in c for j,x in enumerate(row))


def batch(c,d):
    n=sum(map(sum,c))
    if d<1 or n<1 or any(type(x)!=int or x<0 for row in c for x in row):
        raise ValueError("invalid counts")
    table=[[(2*x*d+n)//(2*n) for x in row] for row in c]
    return sum(map(sum,table))==d and rank_one(table)


def error(h):
    assert h%2==1
    return sum(F(comb(h,k)*3**(h-k),4**h) for k in range(h//2+1,h+1))


def illustrate(rng,weights):
    wins=0
    for _ in range(9):
        data=rng.choices(range(4),weights,k=1024)
        counts=[data.count(i) for i in range(4)]
        wins+=int(batch([counts[:2],counts[2:]],8))
    return wins>=5


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("require assertions")
    h=9
    assert error(h)<F(1,20)
    print("d=8, n=9216, exact binomial bound",error(h),float(error(h)))
    for t in (2,3,4,8,16,64):
        d=4*t
        a=[[t,t],[t,t]]
        b=[[t+1,t-1],[t-1,t+1]]
        assert rank_one(a) and not rank_one(b)
        assert batch(a,d) and not batch(b,d)
        assert all(x+y==2*t for x,y in b)
        assert all(x+y==2*t for x,y in zip(*b))
        assert all(F(x,d)*F(d,4*x)==F(1,4) for row in b for x in row)
        rho2=(1+sqrt(1-16/d**2))/2
        test=sum(sqrt(x/d/4) for row in b for x in row)
        assert abs(rho2-test**2)<1e-14
        delta=.05
        need=ceil(log(1/(4*delta*(1-delta)))/(-log(rho2)))
        print("dimension",d,"pair lower bound at 5% (rounded up)",need)
    rng=Random(363)
    assert illustrate(rng,[2,2,2,2])
    assert not illustrate(rng,[1,3,3,1])
    print("Two seeded examples gave the intended decisions. Synthetic data only.")
