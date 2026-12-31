"""R535. Exact counting, rational certificates and numerical saturation checks.

Run with Python 3.10+ using the standard library. No external data.
"""
from fractions import Fraction as Q
from itertools import product
from math import sqrt

b = Q(3, 4)
ideal = Q(137, 144)
honest_bright = ((1+ideal)/2)**2
inputs = list(product(range(2), repeat=2))
miss_sets = []
for writer in product(range(2), repeat=4):
    for receiver in product(inputs, repeat=2):
        misses = tuple(2*i+j for i in range(4) for j in range(2)
                       if receiver[writer[i]][j] != inputs[i][j])
        miss_sets.append(misses)
assert len(miss_sets) == 256 and min(map(len, miss_sets)) == 2
matching = ((0, 2), (1, 5), (3, 7), (4, 6))
assert all(pair in miss_sets for pair in matching)
assert sorted(sum(matching, ())) == list(range(8))
for i in range(8):
    for j in range(8):
        assert sum((i ^ k) == j for k in range(8)) == 1
print("256 one-bit rules, 6/8 maximum, 4 disjoint pairs, 8 XOR shifts verified")

# Rational enclosures of the constructive ceiling and optimized signed bound.
def root_bounds(x):
    lo, hi = Q(0), Q(8)
    assert lo**2 <= x <= hi**2
    for _ in range(130):
        mid = (lo+hi)/2
        if mid**2 < x:
            lo = mid
        else:
            hi = mid
    assert lo**2 <= x <= hi**2
    return lo, hi


def cubic(u):
    return ((48*u+35)*u+38)*u-13


lo, hi = Q(1, 7), Q(1)
for _ in range(130):
    mid = (lo+hi)/2
    if cubic(mid) < 0:
        lo = mid
    else:
        hi = mid
assert cubic(lo) <= 0 <= cubic(hi)
assert 1 < 4*lo < 4*hi
slo = (1+7*lo+root_bounds(1+lo+lo*lo)[0])**2/(64*hi)
shi = (1+7*hi+root_bounds(1+hi+hi*hi)[1])**2/(64*lo)
blo, bhi = [(11+r)**2/256 for r in root_bounds(21)]
assert Q("0.94822005231740") < slo <= shi < Q("0.94822005231741")
assert Q("0.94850259878526") < blo <= bhi < Q("0.94850259878527")
assert shi < bhi < ideal < honest_bright
error = Q(281, 288)-(11+root_bounds(21)[1])/16
assert error > Q("0.00178346")
print("bright upper bound in (0.94850259878526, 0.94850259878527)")
print("signed upper bound in (0.94822005231740, 0.94822005231741)")
print("ideal bright %.12f, signed %.12f" % (honest_bright, ideal))
print("total bright amplitude error allowance > 0.00178346")


# Check the simultaneous controlled rotation constructions in four dimensions.
def add(x, y):
    return [u+v for u, v in zip(x, y)]


def scale(a, x):
    return [a*u for u in x]


def dot(x, y):
    return sum(u*v for u, v in zip(x, y))


def mean(vectors):
    return [sum(row)/len(vectors) for row in zip(*vectors)]


def norm2(x):
    return dot(x, x)


def close(x, y):
    assert abs(x-y) < 3.e-13, (x, y)


e = [0.5]*4
standard = [[float(k == j) for k in range(4)] for j in range(4)]


def rotate_case(rho):
    x = [[(rho if i in edge else 1)/sqrt(3+rho*rho) for edge in matching]
         for i in range(8)]
    d = [[a*(float(b) if i in edge else 1) for a, edge in zip(row, matching)]
         for i, row in enumerate(x)]
    u = [[(-3 if i in edge else 1)/sqrt(12) for edge in matching]
         for i in range(8)]
    c = (3+rho)/(2*sqrt(3+rho*rho))
    s = sqrt(3)*(1-rho)/(2*sqrt(3+rho*rho))

    def v(i, vec):
        a, h = dot(e, vec), dot(u[i], vec)
        return add(vec, add(scale((c-1)*a+s*h, e), scale(-s*a+(c-1)*h, u[i])))

    def f(values):
        return mean([v(i, row) for i, row in enumerate(values)])

    for i in range(8):
        close(norm2(x[i]), 1)
        close(dot(e, v(i, x[i])), 1)
        for j, a in enumerate(standard):
            for k, h in enumerate(standard):
                close(dot(v(i, a), v(i, h)), float(j == k))
    main = f(d)
    ref = f([mean(x)]*8)
    shifts = [f([x[i ^ k] for i in range(8)]) for k in range(8)]
    close(norm2(add(mean(shifts), scale(-1, ref))), 0)
    signed = sum((norm2(add(main, y))-norm2(add(main, scale(-1, y))))/4
                 for y in shifts)/8
    close(signed, dot(main, ref))
    bright = norm2(add(main, ref))/4
    g = (3+float(b)*rho*rho)/(3+rho*rho)
    close(dot(e, main), g)
    close(dot(e, ref), c*c)
    close(signed, g*c*c)
    return bright, signed, dot(main, f(x))


for lam in (1.0, float(4*lo)):
    u = lam/4
    L = (1+7*u+sqrt(1+u+u*u))/2
    rho = (L-lam)/(L-lam*float(b))
    bright, signed, blind = rotate_case(rho)
    if lam == 1:
        close(bright, float(blo))
    else:
        close(signed, float(slo))
    print("rotation lambda %.12f, bright %.12f, signed %.12f" %
          (lam, bright, signed))
bright, signed, blind = rotate_case(0.)
close(blind, 1)
close(signed, .75)
close(bright, 49/64)
print("counterexample with no shift %.12f, corrected signed %.12f, bright %.12f" %
      (blind, signed, bright))
