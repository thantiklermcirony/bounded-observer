"""Exact checks for the field-free sign predictors. Python 3.12 standard library."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb


def add(p, q):
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0)
            for i in range(max(len(p), len(q)))]


def mul(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out


def evaluate(p, x):
    return sum(k*x**i for i, k in enumerate(p))


def polynomial():
    # D_m(u) = sin^2(m theta) for u = sin^2(theta).
    D = [[0], [0, 1]]
    for _ in range(2, 13):
        D.append(add([0, 2], add(mul([2, -4], D[-1]), mul([-1], D[-2]))))
    assert D[2] == [0, 4, -4]
    assert D[3] == [0, 9, -24, 16]
    assert add(add(mul([15], D[1]), mul([-6], D[2])), D[3]) == [0, 0, 0, 16]
    for m, p in enumerate(D[1:], 1):
        assert len(p) == m+1 and p[0] == 0 and p[m] != 0
        assert evaluate(p, F(1)) == m % 2
        cube = mul(p, mul(p, p))
        assert len(cube)-1 == 3*m and cube[-1] != 0
        factor = mul(p[1:], mul(p[1:], p[1:]))
        assert [0, 0, 0]+factor == cube
    print("Degrees 3m through m=12, harmonic identity and polynomial division passed.")


def u_stat(n, a, b):
    return F(4*a*b*(a+b-2), n*(n-1)*(n-2))


def expectation(n, A, B):
    inactive = 1-A-B
    return sum(
        comb(n, a)*comb(n-a, b)*A**a*B**b*inactive**(n-a-b)*u_stat(n, a, b)
        for a in range(n+1) for b in range(n+1-a)
    )


def simplex():
    grid = [(F(i, 10), F(j, 10)) for i in range(11) for j in range(11-i)]
    value = lambda a, b: 4*a*b*(a+b)
    for a, b in grid:
        for n in range(3, 11):
            assert expectation(n, a, b) == value(a, b)
        r = a+b
        c = 4*a*(1-r)
        if a:
            assert 4*a-4*a*a-2*c+a*c+c*c/(4*a) == value(a, b)
        assert 4*a*b - b*c == value(a, b)
    for (a, b), (x, y) in combinations_with_replacement(grid, 2):
        delta = max(abs(a-x), abs(b-y), abs((a+b)-(x+y)))
        h = min(delta, F(1, 2))
        diff = abs(value(a, b)-value(x, y))
        assert diff <= 4*h*(1-h)
        eta = min(max(abs(a-x), abs(b-y)), F(1, 2))
        assert diff <= 1-(1-2*eta)**3
        c, d = 4*a*(1-a-b), 4*x*(1-x-y)
        assert diff <= 6*max(abs(a-x), abs(c-d))
    for h in [F(i, 40) for i in range(21)]:
        assert value(h, 1-h)-value(0, 1-h) == 4*h*(1-h)
        assert value(F(1, 2), F(1, 2))-value(F(1, 2)-h, F(1, 2)-h) == 1-(1-2*h)**3
    print("528 multinomial expectations, two-read scores, one-bit values and 2211 error pairs passed.")


def jitter():
    def moments(law):
        return tuple(sum(p*r**k for p, r in law) for k in (1, 2, 3))
    low = [(F(1, 3), F(0)), (F(2, 3), F(3, 4))]
    high = [(F(2, 3), F(1, 4)), (F(1, 3), F(1))]
    assert moments(low) == (F(1, 2), F(3, 8), F(9, 32))
    assert moments(high) == (F(1, 2), F(3, 8), F(11, 32))
    assert moments(high)[2]-moments(low)[2] == F(1, 16)
    # Algebraic upper bound for two harmonic waits.
    arg = [-1, 2]
    cheb = add(mul([4], mul(arg, mul(arg, arg))), mul([-3], arg))
    assert cheb == [-1, 18, -48, 32]
    rows = []
    for i in range(6):
        z = F(i, 5)
        for j in range(6):
            mix = F(j, 5)
            for k in range(6):
                r = F(k, 5)
                u, v, g = moments([(mix, r), (1-mix, 1-r)])
                u2, u3 = 4*u-4*v, 9*u-24*v+16*g
                assert u**3 <= g <= u
                assert g == (15*u-6*u2+u3)/16
                rows.append(((1-z)*u, z*u, 1-u, u2, u3, 4*z*(1-z)*g))
    for a, b in combinations_with_replacement(rows, 2):
        eta = max(abs(x-y) for x, y in zip(a[:5], b[:5]))
        assert abs(a[-1]-b[-1]) <= 4*eta
    print("Two-wait gap = 1/16. Three-wait mean predictor and 23436 jitter error pairs passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    polynomial()
    simplex()
    jitter()
