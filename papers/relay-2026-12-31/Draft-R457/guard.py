"""Disjoint input regions and exact finite error certificates. Standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt


def sqrt_upper(x):
    scale = 10**12
    n = isqrt(x.numerator*scale**2//x.denominator)
    res = F(n+1, scale)
    assert res**2 >= x
    return res


def verify(N,n,t,b,a,c,thresholds):
    K = N//(b+2*t)
    assert len(thresholds)*c >= a and 0 < a < 1 and c > 0
    print(f"N={N} n={n} t={t} b={b} blocks={K} a={a} c={c}")
    for m,k in enumerate(thresholds):
        r = F(sum(comb(b,j) for j in range(k,b+1))*2**m,2**b)
        s = F(sum(comb(b,j)*3**j for j in range(k,b+1)),4**b)
        assert 0 <= r < s <= 1
        loss = 1-sqrt_upper(s*r)-sqrt_upper((1-s)*(1-r))
        assert loss >= a-c*m > 0, (m,k,float(loss),float(a-c*m))
        print(f"  {m:2} private  k={k:2}   loss >= {int(10**8*loss)/10**8:.8f}")
    exponent = K*a-n*c
    assert exponent > 0
    print(f"  1 - TV <= exp(-{exponent})   exponent {float(exponent):.5f}")
    return exponent


def clip(target, cap):
    # Largest entries above a common relative scale saturate the cap.
    q = [F(0)]*len(target)
    active=set(range(len(q)))
    while active:
        scale=(1-sum(q))/sum(target[i] for i in active)
        full={i for i in active if scale*target[i] > cap}
        if not full:
            for i in active:
                q[i]=scale*target[i]
            break
        for i in full:
            q[i]=cap
        active-=full
    assert max(q) <= cap and sum(q)==1
    return tuple(q)


def overlap(p,q):
    return sum(min(x,y) for x,y in zip(p,q))


def check_relaxation():
    # Optimize exactly on a finite grid over two blocks with arbitrary feedback.
    p=(F(1,16),F(3,16),F(3,16),F(9,16))
    cap=F(1,2)
    u=clip(p,cap)
    pp=[x*y for x in p for y in p]
    uu=[x*y for x in u for y in u]
    grid=[tuple(F(x,14) for x in row) for row in product(range(8),repeat=4)
          if sum(row)==14]
    assert u in grid
    # For every first symbol and every feasible first probability,
    # select the best second distribution conditioned on that symbol.
    best={}
    for i,x in enumerate(p):
        for a in range(8):
            best[i,F(a,14)] = max(overlap([x*y for y in p],
                                  [F(a,14)*z for z in g]) for g in grid)
    optimum=max(sum(best[i,x] for i,x in enumerate(row)) for row in grid)
    assert optimum==overlap(pp,uu)
    print("Capped four-letter law:", *u)
    print("Two-block optimal overlap:", optimum, "grid size",len(grid))


if __name__ == "__main__":
    check_relaxation()
    assert verify(10000,2000,1,6,F('0.09296'),F('0.03815'),[4,5,6]) > 39
    assert verify(100000,20000,2,13,F('0.1325'),F('0.02825'),[9,10,10,11,12]) > 214
    assert verify(1000000,200000,4,26,F('0.186'),F('0.02185'),
                  [17,18,18,19,20,21,21,22,23]) > 1100
    assert verify(10000,2000,5,42,F('0.24436'),F('0.01915'),
                  [27,28,29,29,30,31,31,32,33,33,34,35,35]) > 8
    assert verify(100000,20000,8,66,F('0.27088'),F('0.014'),
                  [42,43,44,44,45,46,46,47,48,49,49,50,51,51,52,53,53,54,54,55]) > 50
    print("All interval certificates passed.")
