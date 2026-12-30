"""Finite precision brackets for the self-timed clock. Exact arithmetic."""
from fractions import Fraction as Q
from itertools import accumulate, product
from math import comb
from operator import mul
from controller import groups


def floor_rank(p, budget):
    b = sorted(p)
    v,u = sum(t*t for t in b),sum(b)
    for r in range(1,len(b)+1):
        x = b[-r]
        v,u = v-x*x,u-x
        if v + u*u/r <= budget:
            return r
    raise AssertionError


def sign_trains(p, t):
    """Assign consecutive Walsh columns only to the occupied prefixes."""
    occupied = sorted(groups(p, t))
    r = len(occupied)
    assert r >= 1
    L = 1 << (r-1).bit_length()
    rows = []
    for a in range(L):
        prefix = [1]*(t+1)
        for k,j in enumerate(occupied):
            prefix[j] = (-1)**((a & k).bit_count())
        assert prefix[0] == 1
        pulses = [x*y for x,y in zip(prefix,prefix[1:])] + [1]*(len(p)-1-t)
        actual = list(accumulate(pulses, mul, initial=1))
        assert actual == prefix + [prefix[-1]]*(len(p)-1-t)
        rows.append([actual[j] for j in occupied])
    assert all(sum(row[i]*row[j] for row in rows) == (L if i==j else 0)
               for i in range(r) for j in range(i,r))
    return L


def lower(p,eps,flag):
    d = len(p)-1
    all_rows, bound, within = [], 0, Q(0)
    for t in range(d+1):
        row = list(groups(p,t).values())
        L = sign_trains(p,t)
        budget = Q(L-1,L)*eps**2  # Both Gram matrices have diagonal 1/L.
        within += budget
        all_rows.extend(row)
        bound += floor_rank(row,budget)
    full = floor_rank(all_rows,within+4*d*(d+1)*flag)
    if not flag:
        assert full <= bound
        return bound
    return full


def upper(p,eps):
    # Adding a larger element makes the previous maximum cost d-j.
    d = len(p)-1
    states = {}
    for j,m in enumerate(p):
        if not m:
            continue
        new = {(j,d+1):m}
        for (k,c),v in states.items():
            key = j,c+d-k
            new[key] = max(new.get(key,0),v+m)
        states.update(new)
    return min(c for (_,c),mass in states.items() if 2*(1-mass)<=eps)


if __name__ == "__main__":
    n = 0
    for horizon in range(1,7):
        for support in product((0,1),repeat=horizon+1):
            if not any(support):
                continue
            p = [Q(w,sum(support)) for w in support]
            assert lower(p,Q(0),0)==upper(p,Q(0))
            n += 1
    print(n,"small supports | compressed Walsh trains and zero-error dimensions checked")
    d = 32
    old = sum(comb(1 << t.bit_length(),2) for t in range(d+1))
    laws = [[Q(comb(d,j),2**(d-1)) if j%2==r else Q(0) for j in range(d+1)]
            for r in (0,1)]
    pairs = [sum(comb(sign_trains(p,t),2) for t in range(d+1)) for p in laws]
    print("unordered off-diagonal pairs summed over times | full",old,
          "compressed even",pairs[0],"odd",pairs[1])
    print("parity eps        exact-ready lower   noisy-ready lower   construction")
    for r,law in enumerate(laws):
        for eps in [Q(0),Q(1,10000),Q(1,1000),Q(1,100),Q(1,20)]:
            a,b,c = lower(law,eps,0),lower(law,eps,Q(1,10**6)),upper(law,eps)
            assert b<=a<=c
            if not eps:
                assert a==c==[305,288][r]
            if eps==Q(1,10000):
                left = 6-r
                keep = list(range(left,d-left+1,2))
                cut = 2*(1-sum(law[j] for j in keep))
                assert cut == Q([145828,19968][r],2**31) <= eps
                assert a==c==d+1+sum(d-j for j in keep[:-1])
            print(f"{r}      {float(eps):.4f} {a:15} {b:19} {c:15}")
