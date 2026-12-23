"""R61. Exact arithmetic for the R60 two-speed reserve and pulse bounds.
Python 3 standard library. No finite-difference evolution is used.
"""
from fractions import Fraction as F
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def transpose(a):
    return list(map(list, zip(*a)))


def product(a, b):
    cols = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    rows = [list(row) + e for row, e in zip(a, identity(n))]
    for j in range(n):
        k = next(k for k in range(j, n) if rows[k][j])
        rows[j], rows[k] = rows[k], rows[j]
        pivot = rows[j][j]
        rows[j] = [x / pivot for x in rows[j]]
        for i, row in enumerate(rows):
            if i != j:
                rows[i] = [x - row[j]*y for x, y in zip(row, rows[j])]
    assert [row[:n] for row in rows] == identity(n)
    return [row[n:] for row in rows]


axes = identity(3)
pairs = list(combinations(range(3), 2))
slow, fast = F(3, 5), F(24, 25)
directions = [(slow, e) for e in axes] + [(fast, e) for e in axes]
for i, j in pairs:
    directions.append((fast, [(3*x+4*y)/5 for x, y in zip(axes[i], axes[j])]))
streams = [([F(0)]*3, F(1))]
for speed, e in directions:
    for sign in (1, -1):
        w = [sign*speed*x for x in e]
        r = F(4, 5) if speed == slow else F(7, 25)
        assert sum(x*x for x in w) == 1 - r*r
        streams.append((w, r))
columns, third = [], []
for w, r in streams:
    columns.append([F(1), *w, *(x*x for x in w), *(w[i]*w[j] for i, j in pairs),
                    r, *(r*x for x in w)])
    third.append([(1-r*r)*x for x in w])
A = transpose(columns)
B = product(columns, inverse(product(A, columns)))
assert len(streams) == 19 and product(A, B) == identity(14)
bound = [sum(abs(x) for x in row[:10]) for row in B]
for i in range(1, 19, 2):
    bound[i] = bound[i+1] = max(bound[i:i+2])
C = sum(bound)
assert C < 109
print("19-stream exact right inverse. Sum of paired bounds:", C, "< 109")

# This identity holds even before choosing the right inverse.
k = F(153, 125)
traced = transpose(third)
for i in range(3):
    assert traced[i] == [k*f-F(27, 25)*n for f, n in zip(A[1+i], A[11+i])]
    assert product([traced[i]], B)[0] == [
        k*f-F(27, 25)*n for f, n in zip(identity(14)[1+i], identity(14)[11+i])]
print("All 3 traced third moments:", k, "x energy flux - 27/25 x mass current")

eta = k - 1
q = (12+4*k)/eta
assert q == F(528, 7)
psi = F(51, 50)
assert 3+6+109 == 118 and 118*psi**10 < 145
print("Outer collar coefficient:", eta, "weight exponent:", q)
print("Expansion estimate: 118 x (51/50)^10 < 145")

# Bounds for all nonnegative p supported at delays 0.09 to 0.11.
# The face profile is cubic throughout the interval after mollification.
half, width, spread = F(19, 100), F(38, 100), F(12, 100)
min_u = 6*(half**2-spread**2)/width**3
max_u = 6*half**2/width**3
min_vprime = 12*F(9, 100)/width**3
assert min_u > F(237, 100) and max_u < 4 and min_vprime > F(1967, 100)
print("Lower |u'|, upper |u'|, lower v' at 0.80:", min_u, max_u, min_vprime)
gap = (1+k)*F(237, 100)*F(1967, 100)/psi**10 - F(118*16, 1000)
assert gap > 83
print("Certified lower contrast / lambda at midpoint:", gap, ">", 83)
print("At lambda=1/160000, full versus zero wave: |delta n(R)| >", F(83, 160000))
print("Checks are on one slice. The evolution argument is analytic.")
