"""Check RodLimit.md with exact contractions and a high-precision Fourier test."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import factorial, prod

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

getcontext().prec = 86
radii = range(1, 12, 2)
weights = {j: F(1, j * prod(j*j - k*k for k in radii if k != j)) for j in radii}
moments = [sum(w * j**m for j, w in weights.items()) for m in range(1, 12, 2)]
assert moments == [0, 0, 0, 0, 0, 1]
print("Exact odd moments of unnormalized cubes through order 11", *moments)

# Exact integer bounds on the normalization. Decimal estimates produce only
# candidate endpoints, then rational comparisons prove the claimed bounds.
def signed_root(w):
    mag = D(abs(w.numerator)) / w.denominator
    return (1 if w > 0 else -1) * mag ** (D(1)/3)


raw = {j: signed_root(w) for j, w in weights.items()}
scale = 10**8
lo = {j: F(int(v*scale // 1) - int(v < 0), scale) for j, v in raw.items()}
hi = {j: v + F(1, scale) for j, v in lo.items()}
assert all(lo[j]**3 < w < hi[j]**3 for j, w in weights.items())
lower, upper = (2*sum(j*v for j, v in bounds.items()) for bounds in [lo, hi])
assert F(18, 10000) < lower < upper < F(19, 10000)
print("Rational bounds on normalization", lower, upper)
norm = 2*sum(j*v for j, v in raw.items())
stencil = {j: v/norm for j, v in raw.items()}
assert abs(sum(2*j*c for j, c in stencil.items()) - 1) < D("1e-78")
print("Positive offsets", *radii)
print("Weights", *(f"{v:.12f}" for v in stencil.values()))

axes = range(3)
pairs = list(combinations_with_replacement(axes, 2))
labels = list(product(range(2), pairs))  # centre x=0, centre y=1


def neighbours(site):
    return {tuple(v + (i == j)*s*r for i, v in enumerate(site))
            for j, s, r in product(axes, (-1, 1), radii)}


origin = (0, 0, 0)
near = neighbours(origin)
assert all(not (near & neighbours(site)) for site in near)
print("Directed axial neighbours with no shared third site", len(near))


# Derivatives on a flat metric. A label varies one independent metric entry
# or its conjugate momentum. None for the metric means evaluate at identity.
def h(a, i, j):
    return int(i == j) if a is None else int(a[1] == (min(i, j), max(i, j)))


def p(b, i, j):
    return F(h(b, i, j), 1 + (i != j))


def dv(u, a):
    return -F(1, 2) if a[0] == u and a[1][0] == a[1][1] else 0


def ddv(u, a, b):
    extra = F(1 + (a[1][0] != a[1][1]), 2) if a == b and a[0] == u else 0
    return dv(u, a)*dv(u, b) + extra


def edge(weight, pi_y, grad_y):
    """First term in (2) of Reduction.md without its 3 or cell factors.

    The edge is parallel to axis 1. Only pi^{11} is populated. Compute
    G_x differentiated once and G_y p differentiated twice on 12 labels.
    """
    @cache
    def L(u, i, b, a=None):
        # Coefficient of a momentum b in D_i(u), or its derivative in h_a.
        signed = (1 - 2*u)*weight
        if b[0] == u:
            if a is None or a[0] == u:
                return F(0)
            return signed*((i == 0)*(a[1] == b[1])
                           - 2*sum(p(b, 0, k)*h(a, i, k) for k in axes))
        if a is not None and a[0] != u:
            return F(0)
        return -2*signed*sum(p(b, 0, k)*h(a, i, k) for k in axes)

    def rod(i, b=None):
        if b is None or b[0] == 1:
            return -2*h(b, i, 0)*grad_y
        return -weight*pi_y*((i == 0)*h(b, 0, 0) - 2*h(b, i, 0))

    total = F(0)
    for a, b, c in product(labels, repeat=3):
        first = sum((dv(0, a)*L(0, i, b) + L(0, i, b, a))*L(0, i, c)
                    + L(0, i, b)*L(0, i, c, a) for i in axes)
        if not first:
            continue
        second = sum(
            (ddv(1, b, c)*L(1, i, a)
             + dv(1, b)*L(1, i, a, c) + dv(1, c)*L(1, i, a, b))*rod(i)
            + (dv(1, b)*L(1, i, a) + L(1, i, a, b))*rod(i, c)
            + (dv(1, c)*L(1, i, a) + L(1, i, a, c))*rod(i, b)
            for i in axes)
        total += first*second
    return total


factor = edge(F(1), 0, 1)
assert factor == -22
for c, t, u in [(F(-2), 3, 1), (F(2, 3), -7, 2), (F(1, 2), 1, 0)]:
    assert edge(c, t, u) == c**3*u*factor
print("Flat metric ordered contraction per unit edge cube and momentum gradient", factor)
coefficient = D(factor.numerator) / factor.denominator


def sine(x):
    term = result = x
    for i in range(1, 42):
        term *= -x*x / ((2*i)*(2*i+1))
        result += term
    return result


def correction(c, dx):
    grad = 2*sum(v*sine(j*dx) for j, v in c.items())/dx
    cubic = sum(v**3*sine(j*dx) for j, v in c.items())
    return -coefficient/8 * grad * cubic/dx**9


pi = D("3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628")
predicted = coefficient/8 / (factorial(11) * norm**3)
print("Per-volume hbar^2 correction for flat h, pi11 = g = sin(x1), f = 1")
print("    N      nearest       six radii    six radii / dx^2")
for n in (2**i for i in range(6, 17)):
    dx = 2*pi/n
    old = correction({1: D("0.5")}, dx)
    new = correction(stencil, dx)
    print(f"{n:5}  {old:13.6e}  {new:13.6e}  {new/dx**2:15.9f}")
assert abs((new/dx**2)/predicted - 1) < D("1e-6")
assert abs(old*dx**8 - D(11)/32) < D("1e-7")
print(f"Predicted six-radius limit after division by dx^2  {predicted:.9f}")
