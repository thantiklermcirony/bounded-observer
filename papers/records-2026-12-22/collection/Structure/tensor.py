"""Closed-universe vector identities and rigorous tensor transfer bounds.

Python 3.9+ standard library. Input constants and the bound on e are from
Return-Field/Repair.md. See Tensor.md for notation and derivation.
"""
from fractions import Fraction as Q
from math import isqrt


A = Q(80594, 10**8)
C = Q(34124, 10**8)
W = Q(1, 10**7)
EPS = Q(3, 10**5)
Y = 10600
L = 10000                    # scale the integral operator by L for precision
S = 10**26                   # exact fixed-point denominator
DEPTH = 14


def ceil_ratio(a, b):
    return -((-a) // b)


def endpoint_f(i, steps, upper, a, eps):
    """Round S/sqrt(1 +/- eps + (a/C) t^6) outwards at t=i/steps."""
    r = 1 + (-eps if upper else eps) + a / C * Q(i, steps)**6
    p, q = S*S*r.denominator, r.numerator
    k = isqrt(p // q)
    return k + int(upper and k*k*q < p)


def moments(steps, depth, upper, *, y=Y, a=A, eps=EPS):
    """One-sided bounds on (L V)^k 1 today, for k=0,...,depth.

    Round the lower integration limit outwards. In each cell the analytic
    bounds on F decrease, and all exact inner and outer moments increase.
    Use right moments with left F for an upper sum, conversely for a lower.
    """
    start = isqrt(steps**2 // y)
    if not upper and start**2 * y < steps**2:
        start += 1
    assert 0 < start < steps
    c = 4 * W * L / C
    den = c.denominator * 15 * S*S * steps**2
    j = [0] * (depth + 1)    # inner integrals times 5 S^2 steps^5
    u = [S] + [0] * depth    # outer integrals times S
    # Ascending uses updated right values, descending uses old left ones.
    order = range(1, depth + 1) if upper else range(depth, 0, -1)
    for i in range(start, steps):
        h = i + 1
        f = endpoint_f(i if upper else h, steps, upper, a, eps)
        inner = f * (h**5 - i**5)
        factor = c.numerator * f * (h**3 - i**3)
        divisor = den * i**3 * h**3
        for k in order:
            old = j[k]
            j[k] += inner * u[k-1]
            if upper:
                u[k] += ceil_ratio(factor*j[k], divisor)
            else:
                u[k] += (factor*old) // divisor
    return [Q(v, S) for v in u]


def difference(n, lo, hi):
    """T_free(1) - T_map(1). Only the *difference* of each pair is enclosed."""
    p = Q(n*(n+2), L)
    q = p + Q(4, L)
    low = high = Q(0)
    for k in range(1, len(hi)-1):
        weight = (-p)**k - (-q)**k
        low += weight * (lo[k] if weight >= 0 else hi[k])
        high += weight * (hi[k] if weight >= 0 else lo[k])
    rem = (p**(len(hi)-1) + q**(len(hi)-1)) * hi[-1]
    return low - rem, high + rem


def background_error(n):
    """Analytic transfer-difference bound due to |energy error| < EPS."""
    f = Q(343, 10000)
    df = Q(516, 10**9)
    assert 4*W/(C*(1-EPS)) < f*f
    assert W/C * EPS**2 / (1-EPS)**3 < df*df
    # sqrt[n(n+2)] + sqrt[n(n+2)+4] > 2 n
    return df * (2*f + Q(2, n))


def decimal(q, upper=False, places=10):
    d = 10**places
    n = ceil_ratio(q.numerator*d, q.denominator) if upper else int(q*d // 1)
    return ("-" if n < 0 else "") + f"{abs(n)//d}.{abs(n)%d:0{places}d}"


def check():
    # Matched coefficients of the unreduced shift and spatial equations.
    for c in (Q(1, 3), Q(2), Q(10)):
        for n in (1, 2, 12, 106, 10000):
            d = (n-1)*(n+3)
            shift = 2*c / (d+2*c)
            kinetic = (1-shift)**2 + d*shift**2/(2*c)
            assert kinetic == d/(d+2*c)
            assert d*shift == 2*c*(1-shift)
            if n == 1:
                assert kinetic == 0 and shift == 1
            else:
                assert 0 < kinetic < 1
                assert shift * d / kinetic == 2*c
                assert n*(n+2) + 2*c - d/kinetic == 3
                if c == 2:
                    assert d/kinetic == (n+1)**2
    # Independent analytic first integral at F=1, t_start=1/2.
    exact = 4*W*L/C * (Q(1, 10) - Q(1, 24) + Q(1, 480))
    args = dict(y=4, a=Q(0), eps=Q(0))
    assert (moments(512, 1, False, **args)[1] < exact
            < moments(512, 1, True, **args)[1])
    print("Vector constraints and unit-F analytic integral: pass")
    print(f"Expansion envelope +/- {EPS}. Start y={Y}. Initial T=1, T'=0.")
    print(f"Fixed point denominator {S}. Remainder order {DEPTH}.")
    steps = 65536
    lo = moments(steps, DEPTH, False)
    hi = moments(steps, DEPTH, True)
    assert all(0 <= x <= y for x, y in zip(lo, hi))
    bound = 4*hi[1]/L
    assert bound < 8*W/(5*C*(1-EPS))
    print(f"Grid {steps}. All n>=2, absolute transfer offset <= {decimal(bound, True)}")
    triple = 12*hi[2]/L**2
    assert triple <= Q("0.00000003632572")
    print("All n>=2, absolute tensor - 4 vector + 3 scalar transfer <=",
          decimal(triple, True, places=14))
    print("n   free minus coupled tensor, outward-rounded intervals")
    direct = {}
    for n in range(2, 201):
        a, b = direct[n] = difference(n, lo, hi)
        assert a <= b
        if n in (2, 32, 106, 150, 190, 191, 200):
            print(f"{n:3d} [{decimal(a)}, {decimal(b, True)}]")

    # The direct enclosure is too wide to locate the sign change exactly.
    # Instead bound the signed offset at the representative F, then bound
    # the perturbation of that same difference with the contraction lemma.
    steps = 393216
    lo = moments(steps, DEPTH, False, eps=Q(0))
    hi = moments(steps, DEPTH, True, eps=Q(0))
    assert all(0 <= x <= y for x, y in zip(lo, hi))
    print(f"Grid {steps} plus analytic background error, intersected with direct")
    for n, (a, b) in direct.items():
        x, y = difference(n, lo, hi)
        err = background_error(n)
        a, b = max(a, x-err), min(b, y+err)
        assert a <= b
        assert (a > 0 if n <= 190 else b < 0)
        if n in (2, 32, 106, 150, 190, 191, 200):
            print(f"{n:3d} [{decimal(a)}, {decimal(b, True)}]")
    print("Every n=2..190 strictly positive, every n=191..200 strictly negative.")


if __name__ == "__main__":
    check()
