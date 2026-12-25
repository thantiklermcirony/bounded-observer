"""R170. Finite-load bounds using exact rational arithmetic only."""

from fractions import Fraction as F
from math import isqrt


def root(a):
    x = F(isqrt(a.numerator), isqrt(a.denominator))
    assert x * x == a
    return x


def matrix(a, b, c, d):
    return ((F(a), F(b)), (F(c), F(d)))


I = matrix(1, 0, 0, 1)
K = matrix(0, 1, 1, 0)


def mul(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col))
                       for col in zip(*b)) for row in a)


def scale(s, a):
    return tuple(tuple(s * x for x in row) for row in a)


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(row, col))
                 for row, col in zip(a, b))


def tr(a):
    return tuple(zip(*a))


def det(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def psd(a):
    return a == tr(a) and min(a[0][0], a[1][1], det(a)) >= 0


def rad(sigma, q, k):
    x, y = 1 + sigma*q*q, 1 + sigma*k*k
    assert x > 0 and y > 0
    z = root(x*y)
    gradient = (q*y/z, k*x/z)
    assert gradient[0]*gradient[1] == q*k
    return gradient, scale(1/z, matrix(y/x, sigma*q*k, sigma*q*k, x/y))


def check_end(A, H, beta, s):
    """Compare the pullback to its polynomial and test both signs."""
    D = add(I, scale(beta, A))
    assert det(D) != 0
    assert mul(mul(K, H), D) == add(A, scale(beta, I))
    shifted = add(H, scale(s, K))
    assert psd(shifted)
    prefactor = 1 + beta*s
    u = (beta+s)/prefactor
    B = scale(1/prefactor, mul(tr(D), mul(shifted, D)))
    assert B == mul(K, mul(D, add(A, scale(u, I))))
    assert psd(B)
    return B


def example(sigma, u, b):
    d = 2*u/(1-sigma*u*u)
    r = (1-sigma*u*u)/(1+sigma*u*u)
    assert 1/(1+sigma*d*d) == r*r
    if b*r >= 1:
        assert sigma == -1 and d*d >= 1-b*b
        return "outside"
    (_, _), H0 = rad(sigma, d, F(0))
    A = mul(K, H0)
    assert mul(A, A) == scale(r*r, I)
    price = max(F(0), (b-r)/(1-b*r))
    assert 0 <= price < b
    lower = (b-price)/(1-b*price)
    assert lower <= r < 1/b
    outer = root(1-b*b)
    pair = []
    for beta in (b, -b):
        q, k = d/outer, d*beta*r/outer
        g, H = rad(sigma, q, k)
        assert g == (d*r/outer, beta*d/outer)
        off = H[0][1]
        radius = root(H[0][0]*H[1][1])
        assert price == max(F(0), abs(off)-radius)
        s = -price if off > 0 else price
        pair.append(check_end(A, H, beta, s))
        if price:
            assert det(add(H, scale(s, K))) == 0
            assert not psd(add(H, scale(s/2, K)))
            assert 1-price == (1-b)*(1+r)/(1-b*r)
    assert det(add(*pair)) > 0
    return "lower equality" if lower == r else "interior"


def jordan(b):
    # F(q,k)=q sqrt(1+k*k), base (q,k)=(1,0).
    A = matrix(0, 1, 0, 0)
    assert A != scale(0, I) and mul(A, A) == scale(0, I)
    pair = []
    for beta in (b, -b):
        q, k = 1/root(1-b*b), beta/root(1-b*b)
        z = root(1+k*k)
        H = matrix(0, k/z, k/z, q/z**3)
        assert H[0][1] == beta
        assert not psd(add(H, scale(-beta/2, K)))
        pair.append(check_end(A, H, beta, -beta))
    assert det(add(*pair)) == 0


def finite_error():
    # Exact cost deficit when the certified price is smaller than required.
    b, c, r = F(4, 5), F(1, 5), F(3, 5)
    unscaled = -(1-b*r)*(r-b)-c*(1-b*r)**2
    eps = unscaled/r
    a = (b-c)/(1-b*c)
    L = 1+b*a+eps/(1-b*c)
    corrected = 2*a/(L + root(L*L-4*b*a))
    assert eps > 0 and r < a and corrected == r
    return eps, a, corrected


if __name__ == "__main__":
    grid = sorted({F(i, 20) for i in range(1, 20)})
    counts = {key: 0 for key in ("lower equality", "interior", "outside")}
    for z in grid:
        beta = 2*z/(1+z*z)
        for x in grid:
            for sign in (1, -1):
                counts[example(sign, x, beta)] += 1
        jordan(beta)
    assert sum(counts.values()) == 2*len(grid)**2 and min(counts.values()) > 0
    print("Radical model / reach pairs:", sum(counts.values()))
    for key, count in counts.items():
        print(" ", key, count)
    print("Both endpoint matrices checked on every interior and equality pair.")
    print("Jordan obstruction at price = reach:", len(grid), "pairs")
    print("Error, nominal lower bound, corrected lower bound:", *finite_error())
    print("All rational finite-load checks passed.")
