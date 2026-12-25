"""Exact rational checks and outward-rounded brackets for Sharp.md, Python 3."""
from fractions import Fraction as F
from math import isqrt


def dot(x, y):
    return sum(u*v for u, v in zip(x, y))


def solve(A, b):
    """Exact elimination. Positive leading pivots certify positive definiteness."""
    n = len(A)
    assert all(A[i][j] == A[j][i] for i in range(n) for j in range(n))
    M = [list(row) + [v] for row, v in zip(A, b)]
    for j, row in enumerate(M):
        assert row[j] > 0
        for i in range(j+1, n):
            u = M[i][j] / row[j]
            for k in range(j, n+1):
                M[i][k] -= u*row[k]
    x = [F(0)]*n
    for i in reversed(range(n)):
        x[i] = (M[i][-1]-dot(M[i][i+1:n], x[i+1:]))/M[i][i]
    assert [dot(row, x) for row in A] == b
    return x


def trial(d, t, eta):
    n = d+1
    R = [[F(i == j)+t*abs(i-j)+eta*(abs(i-j) == d)
          for j in range(n)] for i in range(n)]
    q = solve(R, [F(1)]*n)
    a = 1/sum(q)
    assert 0 < a < 1 and q[0] > 0 and q == q[::-1]
    G = [[(x-a)/(1-a) for x in row] for row in R]
    assert all(dot(row, q) == 0 for row in G)
    assert all(G[i][j] == G[0][abs(i-j)] for i in range(n) for j in range(n))
    assert G[0][0] == 1
    solve([row[:-1] for row in G[:-1]], [F(1)]*d)
    ell = 1/(sum(q)/q[0]-2)
    h = [F(1)]+[-ell]*(d-1)+[F(0)]
    r = [x-y for x, y in zip(h, G[0])]
    assert dot(q, h) == dot(q, r) == 0
    y = [(1-a)*v for v in solve(R, r)]
    assert [dot(row, y) for row in G] == r
    tau = dot(r, y)
    y[0] += 1
    assert tau >= 0 and [dot(row, y) for row in G] == h and dot(y, h) == 1+tau
    probs = [x*x/(1+tau) for x in reversed(h)]
    assert probs[0] == 0 and probs[-1] == 1/(1+tau)
    assert probs[1:-1] == [ell*ell/(1+tau)]*(d-1)
    return probs[1], 1-probs[-1]


def upper_root(x):
    scale = 10**18
    u = F(isqrt(x*scale*scale//1)+1, scale)
    assert (u-F(1,scale))**2 <= x < u*u
    return u


def lower(d):
    A = F(d+1, d)
    C = d*(d+1)-2
    return 1/((upper_root(C)+upper_root(2*d*A))**2/A+F(d-1)/(2*A))


def decimal(x, up=False):
    scale = 10**9
    z = -((-x*scale)//1) if up else (x*scale)//1
    return f"{z//scale}.{z%scale:09}"


def check():
    # Free rational choices, not asserted to be optimal.
    tests = [(3, F(1,6), F(1,15)), (4, F(27,320), F(3,40)),
             (5, F(483,10000), F(2,25)), (6, F(127,4000), F(1,15)),
             (8, F(149,10000), F(3,40)), (12, F(521,100000), F(1,15)),
             (16, F(13,5120), F(9,160)), (32, F(518,10**6), F(1,40))]
    print("d=2 equal errors exactly 1/4, attained by a two-phase clock")
    assert 4*F(1,4)*(1-F(1,4)) == F(3,4)
    print(" d | lower bound | early error | final miss  | upper bound | t, eta")
    for d, t, eta in tests:
        e, f = trial(d, t, eta)
        lo, hi = lower(d), max(e,f)
        assert 0 < lo <= hi < F(1,d*d)
        print(f"{d:2} | {decimal(lo)} | {decimal(e,True)} | {decimal(f,True)} | "
              f"{decimal(hi,True)} | {t}, {eta}")
        if d == 8:
            assert lo > F(692,100000) and hi < F(117,10000)
            print("     d=8 exact early error", e, "and final miss", f)
    print("Lower bounds rounded down, all other columns rounded up.")
    print("Exact positive pivots, orbit relations and pulse probabilities verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check()
