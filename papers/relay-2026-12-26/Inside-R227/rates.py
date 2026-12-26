"""Passive.md. Exact mixed-basis tangent tests, Python 3 standard library."""
from fractions import Fraction as Q
from itertools import combinations
from math import lcm


def solve(rows):
    """Augmented rows -> one solution and a basis of homogeneous solutions."""
    a = [list(map(Q, row)) for row in rows]
    n = len(a[0])-1
    pivots = []
    for j in range(n):
        i = len(pivots)
        k = next((k for k in range(i, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        a[i] = [v/a[i][j] for v in a[i]]
        for h, row in enumerate(a):
            if h != i and row[j]:
                a[h] = [x-row[j]*y for x, y in zip(row, a[i])]
        pivots.append(j)
    assert not any(row[-1] for row in a[len(pivots):])
    x, basis = [Q(0)]*n, []
    for i, j in enumerate(pivots):
        x[j] = a[i][-1]
    for k in range(n):
        if k not in pivots:
            v = [Q(j == k) for j in range(n)]
            for i, j in enumerate(pivots):
                v[j] = -a[i][k]
            basis.append(v)
    return x, basis


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def mix(w):
    return [dot(row, w) for row in ((1, 2, 3), (2, -1, 1), (1, 1, -2))]


def check_coordinates(B, samples, coordinate):
    # Row-major B. Recover a left eigenvector for eigenvalue one from B alone.
    rows = [[B[3*i+j]-(i == j) for i in range(3)]+[0] for j in range(3)]
    _, left = solve(rows)
    assert len(left) == 1
    readings = [dot(left[0], y) for u, y in samples]
    assert readings[0] != 0
    for (u, _), value in zip(samples, readings):
        assert value/readings[0] == coordinate(u)/coordinate(samples[0][0])


def design(label, powers):
    p = list(map(Q, powers))
    k = lcm(*(v.denominator for v in p))
    exceptional = p == [1, Q(1, 2), 0]
    rows, samples = [], []
    for u in map(Q, range(1, 8)):
        # x=u^k. Six events determine the linear identities. Hold out the seventh.
        w = [u**int(k*v) for v in p]
        y = mix(w)
        samples.append((u, y))
        if u == 7:
            break
        tangent = mix([(2*u+1)*v*z for v, z in zip(p, w)])
        for i, j in combinations(range(3), 2):
            rows.append([(tangent[i]*(h == j)-tangent[j]*(h == i))*z
                         for h in range(3) for z in y]+[0])
        if u == 1:
            # d=3. Use only the first observed entry of L, with r^(1/d)=5.
            L0 = 5*mix([(1-v)*z/3 for v, z in zip(p, w)])[0]
            measured = y[0]-3*L0/5
            assert tangent[0] != 0 and measured != 0
            compression = y+[0]*6+[measured]
    _, space = solve(rows)
    assert len(space) == (2 if exceptional else 1)
    if exceptional:
        # Section 3: the triangular family has spectrum {c,c/2,0}.
        # Largest eigenvalue 1 fixes c=1, equivalently trace=3/2.
        rows.append([int(i % 4 == 0) for i in range(9)]+[Q(3, 2)])
    B, free = solve(rows+[compression])
    assert not free
    for j in range(3):
        column = mix([Q(i == j) for i in range(3)])
        assert [dot(B[i:i+3], column) for i in (0, 3, 6)] == [p[j]*z for z in column]
    check_coordinates(B, samples, lambda u: u**k)

    if exceptional:
        # A shifted candidate still fits every tangent but disagrees at compression.
        shift = Q(1, 2)
        alt, free = solve(rows+[compression[:-1]+[(1+shift)*measured]])
        assert not free
        for exponent, weights in zip(p, [(1, 0, 0), (-2*shift, 1, 0), (shift**2, -shift, 1)]):
            column = mix(weights)
            assert [dot(alt[i:i+3], column) for i in (0, 3, 6)] == [exponent*z for z in column]
        for u, y in samples:
            v = u+shift
            assert y == mix([v*v-2*shift*v+shift**2, v-shift, Q(1)])
            assert dot(alt[:3], y) == (1+shift/u)*dot(B[:3], y)
        check_coordinates(alt, samples, lambda u: (u+shift)**2)
    elif min(p) < 0:
        alt = [v/min(p) for v in B]
        assert sorted(v/min(p) for v in p) == [Q(-1, 2), 0, 1]
        for row in rows:
            assert dot(row[:-1], alt) == 0
        check_coordinates(alt, samples, lambda u: u**int(k*min(p)))
    if exceptional or min(p) < 0:
        assert dot(compression[:-1], alt) != measured
    print(f"{label}: tangent nullity {len(space)}. Normalization and one scalar"
          " compression recover the matrix and all coordinate ratios.")


def four_values():
    # Divide both sides by x^(-2) to avoid irrational cube roots of t=x^3.
    assert Q(-7, 225)-Q(64, 225) != 0
    for t in (Q(1, 4), Q(1, 2), Q(7, 8), Q(1)):
        ratio = 1+1/t
        prediction = (64*t-7)/225
        assert prediction > 0
        assert (64*t-7)*(t+1)**2-225*t**2 == (4*t-1)*(2*t-1)*(8*t-7)
        assert (prediction == ratio**-2) == (t != 1)
    assert prediction == Q(57, 225) and ratio**-2 == Q(1, 4)
    print("Three values admit the spurious fit. The fourth rejects 57/225 versus 1/4.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    design("Ordinary {1,2/3,0}", (1, Q(2, 3), 0))
    design("Exchange x -> x^-2", (1, 0, -2))
    design("Shift sqrt(x) -> sqrt(x)+1/2", (1, Q(1, 2), 0))
    four_values()
