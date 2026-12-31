"""R460 rank 4 vs the three-active-spin launch of R459.
Exact path counts for weak Schur sampling via decreasing subsequences.
The integer dynamic programme models a measurement distribution. It
does not give the observer access to the spectral letters.
"""
from fractions import Fraction as Q
from collections import defaultdict
from math import comb, factorial
from bisect import bisect_left
from itertools import combinations_with_replacement, product


def sequence(weights, r, N):
    den = sum(weights)
    alive = {(): 1}
    result = [Q(1)]
    for n in range(1, N+1):
        nxt = defaultdict(int)
        for key, v in alive.items():
            for a, w in enumerate(weights):
                x = -a
                j = bisect_left(key, x)
                if j < r:
                    nxt[key[:j]+(x,)+key[j+1:]] += v*w
        alive = nxt
        result.append(Q(sum(alive.values()), den**n))
        assert len(alive) <= sum(comb(len(weights), i) for i in range(r+1))
    return result


def strips(shape, total):
    # All larger shapes of given size formed by adding a horizontal strip.
    for size in range(shape[0] if shape else 0, total+1):
        for rest in product(*(range(shape[i+1] if i+1<len(shape) else 0,
                                    shape[i]+1) for i in range(len(shape)))):
            if size+sum(rest) == total:
                yield tuple(t for t in (size,)+rest if t)


def tableaux(weights, r, N):
    # Independent Schur polynomial expansion by horizontal strips.
    old = {():1}
    for w in weights:
        new = defaultdict(int)
        for mu, v in old.items():
            for n in range(sum(mu), N+1):
                for lam in strips(mu, n):
                    if len(lam) <= r:
                        new[lam] += v*w**(n-sum(mu))
        old = new
    res = [Q(0) for i in range(N+1)]
    for lam, s in old.items():
        n = sum(lam)
        hooks = 1
        for i, row in enumerate(lam):
            for j in range(row):
                hooks *= row-j+sum(y > j for y in lam[i+1:])
        assert factorial(n)%hooks == 0
        res[n] += Q(factorial(n)//hooks*s, sum(weights)**n)
    return res


def first(a, q):
    return next(i for i, x in enumerate(a) if x <= q)


def main():
    alt = (3, 3, 1, 1, 1, 1, 1, 1)
    q = sequence(alt, 4, 150)
    assert q[:16] == tableaux(alt, 4, 15)
    assert q == sequence(alt[::-1], 4, 150)
    assert all(x==1 for x in sequence((1,)*4, 4, 150))
    assert 1-q[5] == Q(23, 20736)
    assert all(a >= b for a,b in zip(q, q[1:]))
    print("First 16 miss probabilities checked by independent Schur polynomials.")
    print("Null survival exactly 1. First nonzero detection at n=5:",1-q[5])
    print("Miss target   last failing n and miss   first passing n and miss")
    for u in (2,10,20,100,1000,10000,1000000):
        n = first(q, Q(1,u))
        print("%10g   %3d %.10f   %3d %.10f"%(1/u,n-1,float(q[n-1]),n,float(q[n])))
    groups = 0
    p = Q(1)
    while p > Q(1,100):
        p *= q[5]
        groups += 1
    print("Disjoint five-copy tests for 1 percent miss:",groups,"groups,",groups*5,"carriers")
    print("n      weak Schur miss     missed by disjoint fives")
    for n in (5,10,15,20,25,30,40,50,60,70,80,100,120):
        print("%3d    %.12f       %.12f" % (n,float(q[n]),float(q[5]**(n//5))))


if __name__ == "__main__":
    main()
