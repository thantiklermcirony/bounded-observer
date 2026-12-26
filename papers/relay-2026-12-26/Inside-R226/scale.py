"""R226, Scale.md sections 4-6. Exact checks starting from the specified
curvature data (R, L, Z). Python 3 standard library, no output files.
"""
from fractions import Fraction as Q
from itertools import zip_longest


# Polynomials over Q in ascending powers, with () for zero.
def poly(coeffs):
    p = list(map(Q, coeffs))
    while p and not p[-1]:
        p.pop()
    return tuple(p)


def add(*ps):
    return poly(map(sum, zip_longest(*ps, fillvalue=0)))


def scale(c, p):
    return poly(c*x for x in p)


def mul(p, q):
    return add(*((Q(0),)*i + scale(c, q) for i, c in enumerate(p)))


def value(p, x):
    v = Q(0)
    for c in reversed(p):
        v = v*x + c
    return v


def monic_gcd(p, q):
    while q:
        while len(p) >= len(q):
            shift = (Q(0),)*(len(p)-len(q))
            p = add(p, shift + scale(-p[-1]/q[-1], q))
        p, q = q, p
    return scale(1/p[-1], p) if p else ()


X = poly((0, 1))
ONE = poly((1,))
HALF3 = Q(3, 2)
NEG = tuple(Q(n, 4) for n in (-11, -9, -7, -5))
POS = tuple(map(Q, (3, 4, 6, 7)))
ROWS = ((Q(1), Q(0)), (Q(2), Q(1)))


def quartics(nodes, L, Z, hold):
    """Interpolate N(1+tR) in R. Each cubic coefficient is a polynomial in t."""
    assert len(set(nodes)) == len(nodes) == 4 and hold not in nodes

    def data(r):
        return poly((r, 2*r*r-3*value(L, r),
                     r**3-3*r*value(L, r)+HALF3*value(Z, r)))

    coeff = [() for _ in range(4)]
    for r in nodes:
        basis = ONE
        for x in nodes:
            if x != r:
                basis = mul(basis, poly((-x, 1)))
        basis = scale(1/value(basis, r), basis)
        for i, c in enumerate(basis):
            coeff[i] = add(coeff[i], scale(c, data(r)))
    # Each example has N of degree at most three in R, including off the nodes.
    for r in (*nodes, hold):
        assert add(*(scale(r**i, c) for i, c in enumerate(coeff))) == data(r)
    a, b, c, d = coeff
    # P = a X^3 + b X^2 Y + c X Y^2 + d Y^3, evaluated after differentiation
    # at (X,Y)=(-t,1). Here the polynomial variable in a,b,c,d is t=B/A.
    t, tt = X, mul(X, X)
    dx = add(scale(3, mul(tt, a)), scale(-2, mul(t, b)), c)
    dy = add(mul(tt, b), scale(-2, mul(t, c)), scale(3, d))
    assert max(len(dx), len(dy)) <= 5
    return dx, dy


def check_ruler(L, Z, interval, hold, A, B, C, D):
    """Verify T_g(A+B R)=C+D R and both wave rows on the entire patch."""
    s, T = poly((A, B)), poly((C, D))
    assert min(value(s, x) for x in interval) > 0
    assert interval[0] < hold < interval[1]
    det = A*D-B*C
    assert det
    ss = mul(s, s)
    N = add(mul(X, ss), scale(-3*B, mul(s, L)), scale(HALF3*B*B, Z))
    assert N == mul(ss, T)
    # Independent evaluation with the original rational expression at a fifth event.
    sh = A+B*hold
    th = hold-3*B*value(L, hold)/sh+HALF3*B**2*value(Z, hold)/sh**2
    assert th == C+D*hold
    for m2, b in ROWS:
        new_m2, new_b = (D*m2-C*b)/det, (A*b-B*m2)/det
        assert new_m2 > 0
        assert add(scale(new_m2, s), scale(new_b, T)) == poly((m2, b))
        assert new_m2*sh+new_b*th == m2+b*hold


def finite_cases():
    hold = Q(-2)
    roots = tuple(map(Q, (-4, -5, -6)))
    P = poly((Q(1, 6),))
    for r in roots:
        P = mul(P, poly((-r, 1)))
    L = poly(i*c/2 for i, c in enumerate(P) if i)
    assert all(value(P, x) > 0 for x in (*NEG, hold))
    for box, norm, four in ((L, P, True), ((), ONE, False)):
        dx, dy = quartics(NEG, box, norm, hold)
        # Degree-four coefficients are the two homogeneous tests at [A:B]=[0:1].
        assert max(len(dx), len(dy)) == 5
        common = monic_gcd(dx, dy)
        expected = X
        if four:
            for r in roots:
                expected = mul(expected, poly((1/r, 1)))
        else:
            expected = poly((0, 0, 0, 0, 1))
        assert common == expected
        check_ruler(box, norm, (-3, -1), hold, Q(1), Q(0), Q(0), Q(1))
        if four:
            for r in roots:
                assert value(dx, -1/r) == value(dy, -1/r) == 0
                check_ruler(box, norm, (-3, -1), hold,
                            -r, Q(1), (sum(roots)-r)/4, Q(1, 2))
    print("Four rulers. Common roots B/A = 0, 1/4, 1/5, 1/6. Infinity excluded.")
    print("One ruler. Quartic gcd = t^4. Infinity excluded.")


def continuous_case():
    hold = Q(5)
    assert quartics(POS, (), (), hold) == ((), ())
    # With L=Z=0, T=R identically. Infinity would have s=R=T and lose rank.
    for t in (Q(-1, 9), Q(0), Q(1, 6), Q(1), Q(10)):
        check_ruler((), (), (2, 8), hold, Q(1), t, Q(0), Q(1))
    print("Continuous family. Both quartics vanish identically. Five rulers checked.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    finite_cases()
    continuous_case()
    print("All sampled rulers have positive mass squares and match both wave rows")
    print("as polynomial identities and at a held-out event.")
