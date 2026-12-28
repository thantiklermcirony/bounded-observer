"""R327. Exact window tests and numerical minimax checks. Python 3.11+."""
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise
from math import atan, cos, hypot, tan, fsum
from bisect import bisect_right


def words(s, r):
    m, n = s.numerator, s.denominator
    h = [i*m//n for i in range(n+r)]
    row = tuple(b-a for a,b in pairwise(h))
    return Counter(row[i:i+r] for i in range(n))


def slopes(limit):
    return sorted({F(m,n) for n in range(1,limit+1) for m in range(n+1)})


def check(r, tests):
    knots = slopes(r)
    freq = {s:words(s,r) for s in knots}
    angle = atan(1/r)
    err = tan(angle/4)**2
    triple = (1+hypot(1,1/r))/2
    mid = hypot(1,1/(2*r))
    bounded = (triple-mid)/(triple+mid)
    assert 0 < bounded < err
    assert abs((1-err)/cos(angle/2)-(1+err)) < 1e-14
    # Both endpoints and the angular midpoint of every uniform segment.
    for i in range(r):
        a,b = i/r,(i+1)/r
        for s in (a,tan((atan(a)+atan(b))/2),b):
            t = (s-a)*r
            interp = (1-t)*hypot(1,a)+t*hypot(1,b)
            assert abs((1-err)*interp/hypot(1,s)-1) <= err+1e-14
    best = 0
    hinges = 0
    for s in tests:
        n = s.denominator
        w = words(s,r)
        k = min(bisect_right(knots,s)-1,len(knots)-2)
        a,b = knots[k:k+2]
        t = (s-a)/(b-a)
        # Comparing every word at once covers arbitrary signed charges.
        for x in w.keys() | freq[a].keys() | freq[b].keys():
            assert F(w[x],n) == (1-t)*F(freq[a][x],a.denominator)+t*F(freq[b][x],b.denominator)
        for y in knots:
            p,q = y.numerator,y.denominator
            num = sum(mult*max(0,sum(x[:q])-p) for x,mult in w.items())
            assert F(num,n*q) == max(0,s-y)
            hinges += 1
        value = fsum(mult*hypot(1,sum(x)/r) for x,mult in w.items())/n
        best = max(best,(1-err)*value/hypot(1,float(s))-1)
        assert abs((1-err)*value/hypot(1,float(s))-1) <= err+1e-14
        if s in (0,F(1,2*r),F(1,r)):
            assert abs((1-bounded)*value/hypot(1,float(s))-1) <= bounded+1e-14
    assert best > 0
    print(f"{r:2} {len(knots):5} {bounded:.10f} {err:.10f} {best:.10f} {r*r*err:.10f}")
    return hinges


if __name__ == "__main__":
    tests = slopes(40)
    print(" R knots  triple_min   global_min   sampled_over R^2*global")
    count = sum(check(r,tests) for r in range(1,13))
    print(len(tests)*12, "exact frequency vectors and", count, "hinges passed.")
    print("Numerical segment extrema and sampled error checks passed.")
    print("Largest sampled overestimate excludes the endpoint underestimates.")
