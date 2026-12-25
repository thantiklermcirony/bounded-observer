"""R152. Exact checks for the finite record and shared-stream counterexamples.
Run with Python 3, standard library only. No sampling or external files.
"""
from fractions import Fraction as F
from itertools import product


def rank(rows):
    """Row elimination over the rationals."""
    rows = [list(map(F, row)) for row in rows]
    k = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        for i in range(k + 1, len(rows)):
            w = rows[i][j] / rows[k][j]
            rows[i] = [a - w*b for a, b in zip(rows[i], rows[k])]
        k += 1
    return k


def parts(a, b, d):
    """d=2 for p and d=3 for q. Split into floor, increments and caps."""
    l, h = F(3, 2), F(5, 4)
    m = (l**d - h**d)/2
    u, v = (a**d - l**d)/2, (h**d - b**d)/2
    U, V = (2**d - l**d)/2, (h**d - 1)/2
    assert 0 <= u <= U and 0 <= v <= V
    return m, u, v, U, V


def draws(parts):
    m, u, v, U, V = parts
    for x, y in product((0, 1), repeat=2):
        yield (u/U if x else 1-u/U)*(v/V if y else 1-v/V), m+x*U+y*V


def public(parts):
    """A public symbol chooses one private test, failed tests only lower flags."""
    m, u, v, U, V = parts
    M = m+U+V
    positive = m/M + U/M*(u/U) + V/M*(v/V)
    continuation = U/M*(1-u/U) + V/M*(1-v/V)
    inverse = (m/M)/(1-continuation)
    assert positive == (m+u+v)/M and inverse == m/(m+u+v)
    return positive, inverse


def check(a, b):
    Xi, Yi = 5-a*a, 1+a**3
    Xf, Yf = 5-b*b, 1+b**3
    # L=-1, R=1, so t=(X-Y)/2 and E=(X+Y)/2.
    i, k = (Xi-Yi)/2, (Xf-Yf)/2
    Ei, Ek = (Xi+Yi)/2, (Xf+Yf)/2
    p, q = (Xf-Xi)/2, (Yi-Yf)/2
    assert i < k and p > 0 and q > 0
    assert i+p == k-q and Ei+p == Ek+q
    assert q/p == (a*a+a*b+b*b)/(a+b)
    pp, qq = parts(a, b, 2), parts(a, b, 3)
    P, Q = F(3, 2), F(7, 2)
    return test_protocol(p, q, pp, qq, P, Q)


def test_protocol(p, q, pp, qq, P, Q):
    lo, hi = qq[0]/P, Q/pp[0]
    floor = pp[0]*qq[0]/(P*Q)
    # Two independent packets, one common acceptance for both scores.
    trials = [(w*r, x, y) for (w, x), (r, y) in product(draws(pp), draws(qq))]
    assert sum(t[0] for t in trials) == 1
    N, M, Z = F(0), F(0), F(0)
    for (w, p1, q1), (r, p2, q2) in product(trials, repeat=2):
        accept = q1*p2/(P*Q)
        g, h = q2/p2, p1/q1
        assert floor <= accept <= 1
        assert lo <= g <= hi and 1/hi <= h <= 1/lo
        mass = w*r*accept
        Z += mass
        N += mass*g
        M += mass*h
    assert (N, M, Z) == (q*q/(P*Q), p*p/(P*Q), p*q/(P*Q))
    assert (N/Z, M/Z) == (q/p, p/q)
    # Truncated restart, score zero on timeout.
    n = 100
    weight = sum((1-Z)**j for j in range(n))
    assert N*weight == (1-(1-Z)**n)*q/p
    assert M*weight == (1-(1-Z)**n)*p/q
    assert 0 <= (1-Z)**n <= (1-floor)**n
    # Shared stream and a single final message containing two flags.
    numP, invP = public(pp)
    numQ, invQ = public(qq)
    assert (Q/pp[0])*invP*numQ == q/p
    assert (P/qq[0])*invQ*numP == p/q
    return N, M, Z, N/Z, M/Z


def parabola(a, b):
    # Divide p and q by the common factor (a-b)/2.
    Xi, Yi = 5-a*a, 1+(a-F(1, 2))**2
    Xf, Yf = 5-b*b, 1+(b-F(1, 2))**2
    p, q = a+b, a+b-1
    assert (Xf-Xi, Yi-Yf) == ((a-b)*p, (a-b)*q)
    pp = F(2), a-1, b-1, F(1), F(1)
    qq = F(1), a-1, b-1, F(1), F(1)
    return test_protocol(p, q, pp, qq, F(4), F(3))


def main():
    size = 8
    rows = [2-F(i, 14) for i in range(size)]
    cols = [1+F(i, 28) for i in range(size)]
    table = [[check(a, b) for b in cols] for a in rows]
    floor = table[-1][-1][2]
    assert table[0][0][2] == 1
    print("Independent ordered state pairs:", size*size)
    print("Two-packet bit patterns checked per pair:", 16**2)
    print("Pass: momentum and energy, scores, restart, public stream")
    print("Success floor =", floor, "max mean attempts =", 1/floor)
    print("Raw numerator ranks, screen rank, conditional score ranks")
    ranks = [rank([[pair[i] for pair in row] for row in table]) for i in range(5)]
    assert ranks == [3, 3, 4, size, size]
    print(*ranks)
    a, b = F(7, 4), F(5, 4)
    n, m, z, g, h = check(a, b)
    print("Example a =", a, "b =", b, "Z =", z, "G mean =", g, "H mean =", h)
    assert g*h == 1 and n*m == z*z
    print("Timeout bound after 100 attempts (rounded):", "%.9f" % float((1-floor)**100))

    print("Parabola with common factors removed")
    full = [[parabola(a, b) for b in cols] for a in rows]
    ranks = [rank([[pair[i] for pair in row] for row in full]) for i in range(5)]
    assert ranks == [3, 3, 3, size, size]
    print("Raw numerator ranks, screen rank, conditional score ranks")
    print(*ranks)
    assert parabola(F(1), F(1))[2] == F(1, 6)
    assert parabola(F(2), F(2))[2] == 1
    print("Whole interval success floor = 1/6, max mean attempts = 6")


if __name__ == "__main__":
    main()
