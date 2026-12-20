"""Exact arithmetic for the half-left stream with two integrated face readings.

Python 3.10+. No imports from the project. Run python -B FaceStream.py.
"""
from fractions import Fraction as Q
from math import comb, gcd


def coefficients(q):
    """p=t^q+c[1]*t^(q-1)+... by Newton identities, powers of E ascending."""
    c = [[Q(1)]]
    for k in range(1, q + 1):
        r = [Q(0)] * (k + 1)
        for a in range(1, k + 1):
            for b in range(a + 1):
                weight = Q(q * comb(q * a, q * b), k * 2 ** (q * a))
                for i, u in enumerate(c[k - a]):
                    r[i + b] -= weight * u
        c.append(r)
    # Prefix sums in t give pi=(p(t,E)-p(1,E))/(t-1).
    p = [Q(0)] * (q + 1)
    pi = []
    for j, cj in enumerate(c):
        for i, u in enumerate(cj):
            p[i] += u
        if j < q:
            pi.append(p[:j + 1])
    assert sum(p) == 0
    # Prefix sums in E give d=p(1,E)/(1-E).
    return pi, [sum(p[:i + 1]) for i in range(q)]


def face_rows(q, groups):
    """Y,J impulse coefficients at group 0, multiplied by q*2^(qn+q)."""
    length = q * groups
    delta = [1] + [0] * (length - 1)
    def hop(v):
        return [i+j for i, j in zip(v, v[-1:] + v[:-1])]
    y = [int(i < q) for i in range(length)]
    for n in range(q + 1):
        j = [0] * length
        for s in range(q):
            # Raw left-boundary stream contributions, before each fine step.
            j = [a + b * 2**(q-s-1) for a, b in zip(j, delta)]
            delta = hop(delta)
        yield [a * 2**q for a in y], j
        for _ in range(q):
            y = hop(y)


def rank(rows):
    """Rational row rank via fraction-free elimination."""
    basis = {}
    for v in rows:
        v = list(v)
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in basis:
                basis[i] = v
                break
            u = basis[i]
            v = [a*u[i] - b*v[i] for a, b in zip(v, u)]
            scale = gcd(*v) or 1
            v = [a // scale for a in v]
    return len(basis)


def check(q, groups):
    pi, d = coefficients(q)
    rows = list(face_rows(q, groups))
    L = groups * q
    assert rows[0][1][:q] == [sum(comb(q, k) for k in range(i+1, q+1))
                             for i in range(q)]
    def all_rows(lo, hi):
        return [v[-j:] + v[:-j] for pair in rows[lo:hi] for v in pair
                for j in range(0, L, q)]
    dim = q * (groups - 1) + 1 + q // 2
    assert rank(all_rows(0, q-1)) == dim
    assert rank(all_rows(1, q)) == dim - int(L % 2 == 0)
    assert rank(all_rows(0, 1)) == 2 * groups
    if groups > 1:
        assert rank(all_rows(0, q-2)) < dim
    # The identities are tested on all impulses by translation.
    for n in range(2):
        for i in range(L):
            y, j = rows[n]
            assert Q(rows[n+1][0][i], 2**q) - y[i] == j[(i-q) % L] - j[i]
            left = sum(c * rows[n+q-1-k][1][(i-q*b) % L] / 2**(q*(q-1-k))
                       for k, row in enumerate(pi) for b, c in enumerate(row))
            assert left == sum(c * y[(i-q*b) % L] for b, c in enumerate(d))
    return dim


def third():
    def trajectory(v):
        for n in range(6):
            assert all(-1 <= w <= 1 for w in v)
            y = sum(v[:3]) / 3
            j = Q(0)
            for _ in range(3):
                j += v[0] / 6
                v = [(x+y) / 2 for x, y in zip(v, v[1:] + v[:1])]
            yield y, j
    v = [Q(1, 2), Q(-1), Q(1, 2)]
    out = list(trajectory(v + [-x for x in v]))
    assert out[0] == (0, 0) and out[1] == (0, Q(-3, 64)) and out[2][0] == Q(3, 32)
    assert all(pair == (0, 0) for pair in trajectory(v + v))
    u = [Q(1), Q(-1, 2), Q(-1, 2)]
    assert all(pair == (0, Q(3, 16) * Q(-1, 8)**n)
               for n, pair in enumerate(trajectory(u + u)))
    print("q=3 clashes, invisible state, persistent flux all exact")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please run without -O.")
    for q in range(2, 10):
        dims = [check(q, L) for L in (1, 2, 3, 4, 7)]
        print("q =", q, "reports =", q-1, "ranks on L=1,2,3,4,7:", *dims)
    third()
