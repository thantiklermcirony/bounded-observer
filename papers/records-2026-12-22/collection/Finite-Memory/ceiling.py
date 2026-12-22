"""Ceiling.md. Rational threshold certificate and independent numerical checks.
No dependencies beyond the standard Python library.
"""
from fractions import Fraction as F
from math import asin, comb, cos, isqrt, log, pi, sqrt


def bounds(M):
    """Enclose Q_* for r0=1, r1=3/5, B=9/4. Exact rational operations."""
    B, r1 = F(9, 4), F(3, 5)
    q = B**2 / M
    assert 0 < q < F(1, 6)
    scale = 10**22
    n = isqrt(int((1-q) * scale**2))
    c0, c1 = F(n, scale), F(n+1, scale)
    assert c0*c0 <= 1-q <= c1*c1
    # Coefficients of arcsin(sqrt(q))/sqrt(q) are positive and at most 1.
    N = 24
    l0 = B/M * sum(comb(2*j, j)*(q/4)**j/(2*j+1) for j in range(N))
    l1 = l0 + B/M * q**N/(1-q)
    a0, a1 = 1-(c1-r1)/B-l1, 1-(c0-r1)/B-l0
    assert F(1, 2) < a0 < a1 < 1
    assert B*(2*(a1+l1)-1) < 2*c0

    def moments(l, c, subtracted_c):
        return ((M*l+B*c)/2,
                M*l**2/4 + l*B*c/2 - q/4,
                M*l**3/6 + l*l*B*c/2 + l*(1-2*q)/4 - B*subtracted_c/(4*M))

    m0, m1, m2 = moments(l0, c0, c1)
    n0, n1, n2 = moments(l1, c1, c0)
    assert min(m0, m1, m2) > 0
    # W decreases here and 1-2a is negative.
    lo = 2*(a1*(1-a1)*m0 + (1-2*a1)*n1 - n2)
    hi = 2*(a0*(1-a0)*n0 + (1-2*a0)*m1 - m2)
    assert lo < hi
    return lo, hi


def midpoint(M, B, D, n=4000, spread=0.0):
    """Check a broader inverse s=s_*+spread*(b/B-1/2) at the same endpoints."""
    k = sqrt(M)
    end = 1-(sqrt(1-B*B/M)-(1-D))/B
    start = end - asin(B/k)/k
    assert 0 < start-spread/2 < end+spread/2 < 1
    assert B*(2*end-1) <= 2*sqrt(1-B*B/M)
    E = U = V = Q = broader = loss = 0.0
    db = B/n
    for i in range(n):
        b = db*(i+0.5)
        R = sqrt(1-b*b/M)
        s = start + asin(b/k)/k
        z = spread*(b/B-0.5)
        rho = R-spread*b*b/(2*B)  # d rho = -b d(s+z)
        assert rho*(1/(M*R)+spread/B)*M >= 1-1e-12
        E += db*R
        U += db*R*s
        V += db*R*s*s
        Q += 2*db*R*s*(1-s)
        broader += 2*db*rho*(s+z)*(1-s-z)
        loss += 2*db*R*z*z
    assert broader <= Q-loss+1e-12
    return Q, E, V-U*U/E, broader, loss


def main():
    target = F(16, 25)
    for endpoint in ("32.787411", "32.787412"):
        lo, hi = bounds(F(endpoint))
        if endpoint.endswith("1"):
            assert hi < target
        else:
            assert lo > target
        print("M =", endpoint, "certified sign of Q*-0.64 =", "-" if hi < target else "+",
              "approx gap", float((lo+hi)/2-target))
    B, D = 2.25, 0.4
    for M in (32, 33, 40, 100):
        lo, hi = bounds(F(M))
        Q, E, V, broad, loss = midpoint(M, B, D, spread=0.06)
        assert abs(Q-float(lo)) < 1e-8
        print(f"M={M:3d} Q*={Q:.9f} E*={E:.9f} V*={V:.9f}"
              f" spread loss={Q-broad:.9f} >= {loss:.9f}")
    Q, E, V, _, _ = midpoint(40, B, D, n=40000)
    load = 4*pi*0.04*(-log(1-0.8**2)/4)
    combined = Q-2*max(load/sqrt(E)-sqrt(V), 0)**2
    uncapped = 2*D*(1-D/B)-2*load**2/B
    assert combined < 0.64 < min(Q, uncapped)
    print(f"90% success: M=40 gives {combined:.9f}, uncapped gives {uncapped:.9f}")


if __name__ == "__main__":
    main()
