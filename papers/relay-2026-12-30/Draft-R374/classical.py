"""Exact finite projection checks for Classical.md. Standard library only."""
from fractions import Fraction
from heapq import heapify, heappop, heappush
from itertools import combinations
from math import gcd, lcm


def add(poly, key, amount):
    total = poly.get(key, 0) + amount
    if total:
        poly[key] = total
    else:
        poly.pop(key, None)


def push(poly, transform):
    out = {}
    for key, value in poly.items():
        add(out, transform(key), value)
    return out


def minus(left, right):
    out = left.copy()
    for key, value in right.items():
        add(out, key, -value)
    return out


def project(law, t):
    return push(law, lambda p: (p[0] + t*p[2], p[1] + t*p[3]))


def embed(x):
    return x[0], x[1], x[2], -x[0]


def lift(xy, t):
    return xy[0], xy[1]+t*xy[0], 0


def multiply(poly, s):
    return minus(push(poly, lambda v: (v[0]-s, v[1]-s*s, v[2]+1)), poly)


def divide(poly, s, t):
    """Divide by X^(t-s) Y^(s(t-s)) - 1 along increasing X powers."""
    if not poly:
        return {}
    dx, dy = t-s, s*(t-s)
    assert dx > 0
    limit = max(x for x, _ in poly)
    p = poly.copy()
    queue = list(p)
    heapify(queue)
    q = {}
    while queue:
        x, y = heappop(queue)
        if (x, y) not in p:
            continue
        coefficient = p.pop((x, y))
        q[x, y] = -coefficient
        following = (x+dx, y+dy)
        assert x+dx <= limit, "nonzero remainder"
        if following not in p:
            heappush(queue, following)
        add(p, following, coefficient)
    return q


def interpolate(m):
    # Require t-s to divide 2a, so choose a as small as possible.
    denominator = lcm(*range(1, m))
    a = denominator // gcd(denominator, 2)
    outside = {(a, 0, 0, a): 1, (-a, 0, 0, -a): 1}
    assert all((2*a) % (t-s) == 0 for t in range(m) for s in range(t))
    signed = {}
    for t in range(m):
        q = minus(project(outside, t), project(push(signed, embed), t))
        for s in range(t):
            q = divide(q, s, t)
        patch = push(q, lambda z: lift(z, t))
        for s in range(t):
            patch = multiply(patch, s)
        signed = minus(signed, {key: -value for key, value in patch.items()})
        assert project(push(signed, embed), t) == project(outside, t)
    signed = push(signed, embed)
    # Reflect the signed extension to force centrally symmetric laws.
    reflected = push(signed, lambda v: tuple(-x for x in v))
    for key, amount in reflected.items():
        add(signed, key, amount)
    left = {v: c for v, c in signed.items() if c > 0}
    right = {v: -c for v, c in signed.items() if c < 0}
    for v in outside:
        add(right, v, 2)
    return left, right, a


def moment(law):
    return [[sum(c*v[i]*v[j] for v, c in law.items()) for j in range(4)]
            for i in range(4)]


def rank(matrix):
    rows = [[Fraction(x) for x in row] for row in matrix]
    pivots = 0
    for col in range(len(rows[0])):
        pivot = next((j for j in range(pivots, len(rows)) if rows[j][col]), None)
        if pivot is None:
            continue
        rows[pivots], rows[pivot] = rows[pivot], rows[pivots]
        base = rows[pivots]
        for j in range(pivots+1, len(rows)):
            multiplier = rows[j][col] / base[col]
            rows[j] = [x - multiplier*y for x, y in zip(rows[j], base)]
        pivots += 1
    return pivots


def check(left, right, m, target_ranks):
    weight = sum(left.values())
    assert weight == sum(right.values()) > 0
    for law in (left, right):
        assert min(law.values()) > 0
        assert all(sum(c*v[i] for v, c in law.items()) == 0 for i in range(4))
    for t in range(m):
        assert project(left, t) == project(right, t)
    assert project(left, m) != project(right, m)
    a, b = moment(left), moment(right)
    assert (rank(a), rank(b)) == target_ranks
    diff = [[x-y for x, y in zip(row_b, row_a)] for row_a, row_b in zip(a, b)]
    x = diff[0][3]
    assert x != 0 and diff == [[0, 0, 0, x], [0, 0, -x, 0],
                               [0, -x, 0, 0], [x, 0, 0, 0]]
    return weight, Fraction(x, weight)


def site_check(law, n):
    """Verify the diagonal pair embedding in every configuration for small examples."""
    for u, z, w, v in law:
        a = [u, z] + [0]*(n-3) + [-u-z]
        b = [w, v] + [0]*(n-3) + [-w-v]
        assert len(a) == len(b) == n and sum(a) == sum(b) == 0
        for k in range(1, n):
            for sites in combinations(range(n), k):
                value = sum(a[i] for i in sites)
                value += sum(b[i]+b[j] for i, j in combinations(sites, 2))
                assert value == sum(a[i]+(k-1)*b[i] for i in sites)


def hexagon():
    # Coordinates (x,y) represent (x + i sqrt(3)y)/2.
    vertices = ((2, 0), (1, 1), (-1, 1), (-2, 0), (-1, -1), (1, -1))
    def line(s, x, y):
        return 3*x + 9*s*y, 3*y - 3*s*x, -6*s*y, 2*s*x
    first = {line(1, x, y): 1 for x, y in vertices}
    second = {line(-1, x, y): 1 for x, y in vertices}
    return {v: 2 for v in first}, {**first, **second}


def main():
    left, right = hexagon()
    site_check(right, 5)
    total, skew = check(left, right, 4, (2, 4))
    print(f"Hexagon   n=5   support={len(left)}/{len(right)}"
          f"   mass={total}   rank=2/4   skew={skew}")
    print("Interpolation. The column skew is E_right[U1 V2] - E_left[U1 V2].")
    print("n  a  left_atoms  right_atoms  mass  ranks  skew")
    for m in (4, 5, 6, 7):
        left, right, a = interpolate(m)
        if m <= 5:
            site_check(left, m+1)
            site_check(right, m+1)
        total, skew = check(left, right, m, (3, 4))
        print(m+1, a, len(left), len(right), total, "3/4", skew)
    print("All integer and rational assertions passed.")


if __name__ == "__main__":
    main()
