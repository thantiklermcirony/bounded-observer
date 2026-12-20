"""Finite sample and four-profile leakage bounds. Synthetic design only.

Only the Python standard library is used. Fractions and integer square-root
ceilings make the displayed strict design inequalities checkable exactly.
"""

from fractions import Fraction as Q
from math import factorial, isqrt


def upper_sqrt(x, scale=10**12):
    assert x >= 0
    k = isqrt(x.numerator * scale**2 // x.denominator)
    ceiling = Q(k, scale) if k*k*x.denominator == x.numerator*scale**2 else Q(k+1, scale)
    assert ceiling**2 >= x
    return ceiling


def max_weight(D, a, r0, r1, tau, E=None):
    assert 0 < D <= 1 and 0 < a <= 1 and 0 < r0 <= r1 and tau > 0
    beta = a - (r1*tau)**2/2
    if beta <= 0:
        return None
    c = (1-D*D)/(4*D*D*beta*beta)
    nu = 1-a*a
    den = 1-2*upper_sqrt(c*nu)
    caps = []
    if den > 0:
        caps.append(c/den)
    if E is not None:
        assert E >= 0
        N = E/r0
        caps.append(N/beta**2)
        if N > c*beta**2:
            # Largest root of (X-c)^2 <= 4 c X (N-beta^2 X), applicable for X > c.
            disc = N*(1+N) - c*beta**2
            caps.append(c*(1+2*N+2*upper_sqrt(disc))/(1+4*c*beta**2))
    return min(caps, default=None)


def independent_switches(D, a, r1, tau, p=4):
    assert 0 < D <= 1 and 0 < a <= 1 and p > 0
    gamma = 1-(r1*tau)**2/2
    lam2 = (1-D**2)/(4*D**2)
    kappa = upper_sqrt(2*p*(1-a))
    first = gamma-kappa
    second = first-2*kappa*upper_sqrt(lam2)
    if second <= 0:
        return None
    return lam2/(first*second)


def incoming_cap(lam, b0, s0, u):
    assert u >= 0 and lam >= 0 and s0 >= 0 and b0 > 2*lam*s0
    return lam*(upper_sqrt(u)+upper_sqrt(u+1-2*lam*s0/b0))/(b0-2*lam*s0)


def tetrahedron():
    axes = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
    for i in range(3):
        assert sum(v[i] for v in axes) == 0
        for k in range(3):
            assert Q(sum(v[i]*v[k] for v in axes), 4*3) == Q(i == k, 3)
    # Longitudinal shears, and determinant of the scalar block after subtracting I.
    alpha = Q(6,3)
    assert alpha/2 == 1 and (2-1)*(1+alpha-1)-2 == 0


def main():
    tetrahedron()
    # Check the quadratic root in (6) with and without incoming noise.
    lam, b0, s0 = Q(1,9), Q(9,10), Q(1,5)
    for u in [Q(0), Q(1,10), Q(100)]:
        t = incoming_cap(lam, b0, s0, u)
        residual = b0**2*t**2 - 2*lam*b0*t*(upper_sqrt(u)+s0*t) - lam**2
        assert abs(residual) < Q(1,10**10)
        if u == 0:
            assert t**2 >= lam**2/(b0*(b0-2*lam*s0))
    eps = Q(1,20)
    trials = 10**6
    log_upper = Q(11,2)
    assert sum(log_upper**k/factorial(k) for k in range(19)) > 8/eps
    margin = Q(1,100)
    assert 18*log_upper/trials < margin**2
    D = a = Q(99,100)-margin
    r0, r1 = Q(1), Q(2)
    tau = d = Q(1,8)
    zeta = Q(1)
    w = 1-(r1*d)**2/6
    beta = a-(r1*tau)**2/2
    X = max_weight(D, a, r0, r1, tau)
    leak = X/(zeta*w)**2
    print("Synthetic design, no observed data")
    print("settings 4, attempts each", trials, "joint failure probability <=", float(eps))
    print("D and tracking >=", float(D), "beta", float(beta), "w", str(w))
    print("outward cap X = %s (approx %.10f)" % (X, float(X)))
    print("outward leakage cap = %s (approx %.10f)" % (leak, float(leak)))
    assert leak < Q(123,10000)
    split = independent_switches(D, a, r1, tau)/(zeta*w)**2
    assert split < Q(38,1000)
    assert independent_switches(D, Q(1), r1, tau) == max_weight(D, Q(1), r0, r1, tau)
    print("four separate switches, leakage cap = %s (approx %.10f)" %
          (split, float(split)))
    assert max_weight(Q(1), a, r0, r1, tau) == 0
    assert max_weight(Q(1,10), a, r0, r1, tau) is None
    # Energy can still give a bound if tracking alone cannot close the inequality.
    E = Q(1,100)
    low = Q(1,10)
    assert max_weight(low, a, r0, r1, tau, E) == E/(r0*beta**2)
    # Case where the joint energy and contrast bound improves both separate caps.
    E = Q(21,2000)
    cap = max_weight(D, a, r0, r1, tau, E)
    assert 0 < cap < min(X, E/(r0*beta**2))
    assert cap/(zeta*w)**2 < Q(119,10000)
    print("with mean outgoing energy <= %.6f, leakage cap approx %.10f" %
          (float(E), float(cap/(zeta*w)**2)))


if __name__ == "__main__":
    main()
