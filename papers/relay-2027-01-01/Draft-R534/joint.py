"""Joint.md. Exact feasibility and optimality certificates, rounded bit counts.
Python 3.11+. Standard library only. No archive, network access or file writes.
"""
from fractions import Fraction as F
from itertools import product
from math import log2

N = range(4)
CELLS = list(product(N, repeat=2))


def transpose(a):
    return tuple(zip(*a))


def matrix(rows):
    return tuple(tuple(map(int, s)) for s in rows.split())


def scale(a, den):
    return tuple(tuple(F(x, den) for x in row) for row in a)


def rel(p, q):
    return sum(float(x)*log2(x/y) for x, y in zip(p, q) if x)


def binary(p, q):
    return rel((p, 1-p), (q, 1-q))


P = scale(matrix("9660 6913 6193 0339"), 9)
Q = scale(matrix("5330 3512 3152 0225"), 5)
G = ((18, 5, 5, -18), (5, 18, -10, -5), (5, -10, 18, -5), (-18, -5, -5, 18))
S = (matrix("1110 1110 1110 0001"), matrix("1100 1100 0011 0011"),
     matrix("1010 0101 1010 0101"))
pi = (F(1, 5), F(2, 5), F(2, 5))


def one_bit_tables(width):
    # Fix the first message to zero by relabelling the writer's two messages.
    words = list(product((0, 1), repeat=width))
    return {tuple(pair[j] for j in (0,) + suffix)
            for pair in product(words, repeat=2)
            for suffix in product((0, 1), repeat=3)}


def factors(Y):
    a, b, c, d = Y
    return (a[0]*(1-a[3])*F(24, 49)*F(7, 4)**(a[1]+a[2]),
            b[1]*F(6, 7)*F(5, 3)**b[0]*F(7, 20)**b[2],
            c[2]*F(6, 7)*F(5, 3)**c[0]*F(7, 20)**c[1],
            d[3]*(1-d[0])*F(3, 2)*F(4, 7)**(d[1]+d[2]))


def support(T):
    return sum(G[i][j]*T[i][j] for i, j in CELLS)


def certificates():
    tables = one_bit_tables(4)
    assert len(tables) == 1696
    assert max(map(support, tables)) == support(Q) == 72
    assert {T for T in tables if support(T) == 72} == set(S)
    for T in tables:
        assert sum(factors(T)) <= 4 and sum(factors(transpose(T))) <= 4
    maxima = []
    for tail in product((0, 1), repeat=3):
        code = (0,) + tail
        maxima.append(sum(max(0, sum(G[i][j] for i in N if code[i] == b))
                           for b, j in product(range(2), N)))
    assert maxima == [26, 72, 46, 72, 46, 72, 26, 42]
    for i, j in CELLS:
        p, q = P[i][j], Q[i][j]
        slope = 2*p-1 if q in (0, 1) else (p-q)/(q*(1-q))
        assert 18*slope == G[i][j]
        assert sum(w*T[i][j] for w, T in zip(pi, S)) == q
    print("All 1696 deterministic tables checked. Partition maxima", maxima)


def verify(name, cells, prior, balanced=False):
    for (i, j), weights in cells.items():
        assert sum(weights) == 1 and min(weights) >= 0
        assert sum(w*T[i][j] for w, T in zip(weights, S)) == P[i][j]
    assert set(cells) == set(CELLS)
    def average(keys):
        return tuple(sum(w)/len(keys) for w in zip(*(cells[k] for k in keys)))
    assert average(CELLS) == prior
    if balanced:
        for i in N:
            assert average([(i, j) for j in N]) == average([(j, i) for j in N]) == prior
    cost = sum(rel(w, prior) for w in cells.values())/16
    print(f"{name}: 16 exact cells, I={cost:.12f} bits")
    return cost


def constructions():
    tilted = {(i, j): tuple(w*(1+G[i][j]*(T[i][j]-Q[i][j])/18)
                             for w, T in zip(pi, S)) for i, j in CELLS}
    cost = verify("Joint optimum", tilted, pi)
    assert abs(cost-sum(binary(P[i][j], Q[i][j]) for i, j in CELLS)/16) < 1e-12
    prior = (F(2, 9), F(7, 18), F(7, 18))
    law = scale(matrix("333 153 135 333"), 9)
    # The row and probe laws are identical by symmetry of these three tables.
    for T in S:
        assert T == transpose(T)
    for i in N:
        assert tuple(w*factors(T)[i] for w, T in zip(prior, S)) == law[i]
    verify("Row only", {(i, j): law[i] for i, j in CELLS}, prior)
    verify("Probe only", {(i, j): law[j] for i, j in CELLS}, prior)
    a, b, c, d, e, f = scale(((16, 37, 37), (20, 40, 30), (20, 30, 40),
                              (22, 24, 44), (10, 40, 40), (22, 44, 24)), 90)
    L = ((a, b, c, a), (b, d, e, b), (c, e, f, c), (a, b, c, a))
    verify("Both individual marginals independent", {(i, j): L[i][j] for i, j in CELLS},
           pi, balanced=True)


def roots(p, t):
    # Each solution of q+t*q*(1-q)=p lies in [lo,lo+2^-60].
    values = []
    for y in p:
        lo, hi = F(0), F(1)
        for _ in range(60):
            q = (lo+hi)/2
            if q+t*q*(1-q) < y:
                lo = q
            else:
                hi = q
        assert lo+t*lo*(1-lo) <= y <= hi+t*hi*(1-hi)
        values.append(lo)
    return values


def empirical():
    p = list(map(F, (1370, 1314, 1981, 1737, 1823, 2021, 1395, 1258),
                   (2027, 1996, 1997, 1993, 2078, 2035, 2104, 1911)))
    targets = matrix("11 10 01 00")
    misses = {tuple(2*i+j for i, j in product(N, range(2)) if T[i][j] != targets[i][j])
              for T in one_bit_tables(2)}
    assert min(map(len, misses)) == 2
    low, high = F(306876502672, 10**12), F(306876502673, 10**12)
    qlo = roots(p, high)
    qhi = [x+F(1, 2**60) for x in roots(p, low)]
    assert sum(qlo)+8*F(1, 2**60) < 6 < sum(qhi)-8*F(1, 2**60)
    assert all(0 < l < h < y for l, h, y in zip(qlo, qhi, p))
    # Every edge mass is affine in q. Test all corners of the enclosing box.
    for q in product(*zip(qlo, qhi)):
        d = [1-x for x in q]
        w = sum(d[i] for i in (0, 1, 3, 4))-1
        edges = {(0, 2): d[2], (0, 7): d[0]-d[2], (1, 6): d[6]-d[4]+w,
                 (1, 7): d[1]-d[6]+d[4]-w, (3, 4): w, (3, 5): d[5],
                 (3, 7): d[3]-d[5]-w, (4, 6): d[4]-w}
        assert set(edges) <= misses and min(edges.values()) > 0
        assert sum(edges.values()) == 1
        for i in range(8):
            diff = sum(v for pair, v in edges.items() if i in pair)-d[i]
            assert diff == (sum(q)-6 if i == 7 else 0)
    costs = [sum(map(binary, p, r))/8 for r in (qhi, qlo)]
    print(f"Eight reweighted retained targets: t in ({float(low)}, {float(high)})")
    print(f"Rounded optimum {costs[0]:.11f} to {costs[1]:.11f} bits. All 256 box corners checked.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    certificates()
    constructions()
    empirical()
