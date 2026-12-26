"""R213 radiation replay. Python 3 standard library. No random sampling."""
from functools import lru_cache
from math import cos, fsum, hypot, pi, sqrt


@lru_cache(None)
def nodes(n):
    """Gauss-Legendre rule on (-1, 1), even orders."""
    assert n % 2 == 0
    rule = []
    for i in range(1, n // 2 + 1):
        x = cos(pi * (i - 0.25)/(n + 0.5))
        for _ in range(25):
            a, b = 1., x
            for j in range(2, n+1):
                a, b = b, ((2*j - 1)*x*b - (j-1)*a)/j
            d = n*(a - x*b)/(1 - x*x)
            step = b/d
            x -= step
            if abs(step) < 5.e-16:
                break
        weight = 2/((1-x*x)*d*d)
        rule.extend([(-x, weight), (x, weight)])
    assert abs(fsum(w for x, w in rule) - 2) < 1.e-13
    return tuple(rule)


def pair_lab(q0, q, n=96):
    """Two massless particles, lab angles and one delta-function Jacobian."""
    def integrand(mu):
        a = q0 - q*mu
        k = (q0*q0 - q*q)/(2*a)
        return k/a
    return fsum(w * integrand(x) for x, w in nodes(n)) / (8*pi)


def analytic(c, z):
    """Dimensionless rate 64*pi^3*E*Gamma/(lambda^2*P^2), mean E'/E."""
    a = (c-1)/(c+1)
    if z is None:
        return a*(2+a)/(3*c), (1+a)**2/(2*(2+a))
    return c*z*z*a*(2-a)/3, (1+a)*(5-3*a)/(10*(2-a))


def lab(c, z, n, azimuths):
    """Independent integration at P=1 in lab coordinates, no axial boost."""
    axial = z is not None
    delta = (c-1)*(c+1)
    D = delta*z*z if axial else delta
    E = sqrt(1+D)
    if D == 0:
        return 0., None
    if not axial or abs(z) == 1:
        azimuths = 1
    angles = [cos(2*pi*i/azimuths) for i in range(azimuths)]
    # t = sin(theta/2). Resolve narrow forward lobes with dyadic panels.
    ends = [0., min(.02, sqrt(D))]
    while ends[-1] < 1:
        ends.append(min(1., ends[-1]+min(ends[-1],.05)))
    norms, moments = [], []
    for lo, hi in zip(ends, ends[1:]):
        for x, weight in nodes(n):
            t = (lo + hi + (hi-lo)*x)/2
            mu = 1 - 2*t*t
            if axial:
                offset = 2*t*sqrt((1 - t*t)*(1 - z*z))
            density, moment = 0., 0.
            for u in angles:
                C = delta*(z*mu + offset*u)**2 if axial else delta
                w = sqrt(1+C)
                # Smaller root of (E-w*k)^2=1+k^2-2*mu*k.
                # Avoid cancellation even for very small speed differences.
                A = (D + C + D*C)/(E*w + 1)
                discr = ((D-C)/(E+w))**2 + 4*t*t*(A+t*t)
                k = D/(A + 2*t*t + sqrt(discr))
                assert 0 < k*w <= E + 2.e-14
                assert abs((E-w*k)**2 - ((1-k)**2+4*k*t*t)) < 5.e-13
                density += k*k/w
                moment += k**3
            factor = weight*t*(hi-lo)/azimuths
            norms.append(factor*density)
            moments.append(factor*moment)
    norm = fsum(norms)
    return norm, 2*fsum(moments)/(3*E*norm)


def threshold(c, M, m):
    """Both gapped. Find common final speed, then check the energy balance."""
    lo, hi = 1/c, 1.
    for _ in range(90):
        u = (lo + hi)/2
        left = m*((c*u)**2 - 1)
        right = M*c*(1-u*u)**1.5/sqrt(c*c-u*u)
        if left < right:
            lo = u
        else:
            hi = u
    k = M*u/(c*sqrt(c*c-u*u))
    q = 2*m*u/sqrt(1-u*u)
    p = k+q
    assert abs(hypot(M, c*p)-hypot(M, c*k)-hypot(2*m, q)) < 1.e-12
    assert abs(c*c*k/hypot(M, c*k)-q/hypot(2*m, q)) < 1.e-12
    return p, k, u


def main():
    for q in (0., 0.3, 0.8, 0.98):
        assert abs(8*pi*pair_lab(1., q)-1) < 2.e-12
    print("Lab pair phase space at q0=1: 8*pi*Phi2 = 1 within 2e-12")
    print("z = p3/P for axial speeds. P = |p|. R = 64*pi^3*E*Gamma/(lambda^2*P^2)")
    print(" c           z       R formula         R lab             mean E'/E")
    for c, z in ((1.000001, None), (1.25, None), (2., None), (5., None),
                 (1.000001, 0.4), (1.25, 1.), (2., 1.), (2., -0.6),
                 (2., 0.05), (3., 0.23), (5., 0.8)):
        exact = analytic(c, z)
        low = lab(c, z, 16, 96)
        high = lab(c, z, 28, 192)
        for a, b, d in zip(exact, low, high):
            assert abs(a/b-1) < 5.e-9, (c, z, a, b)
            assert abs(a/d-1) < 5.e-11, (c, z, a, d)
        label = "iso" if z is None else f"{z:.2f}"
        print(f"{c:9.6f}  {label:>5}   {exact[0]:.10e}  {high[0]:.10e}  {high[1]:.9f}")
    assert lab(2., 0., 16, 96)[0] == lab(1., None, 16, 96)[0] == 0.
    print("Both angular rules pass for rates and means (relative 5e-9 and 5e-11)")
    print("Closed massless channels: c=1, or axial z=0")
    p, k, u = threshold(2., 1., 0.5)
    print(f"c=2, M=1, m=0.5 threshold: P={p:.10f}  K={k:.10f}  speed={u:.10f}")
    print("Threshold energy and common final speed agree within 1e-12")


if __name__ == "__main__":
    main()
