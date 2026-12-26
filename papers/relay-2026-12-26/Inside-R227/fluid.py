"""R227, Fluid.md. Rational event tests and exact truncated series.
Python 3 standard library. No files written.
"""
from fractions import Fraction as Q


def repeated_traces():
    def trace(n):
        return n - 2*n*n

    pairs = [(Q(1, 8), Q(3, 8)), (Q(1, 6), Q(1, 3))]
    f = [trace(n) for n, _ in pairs]
    assert f == [Q(3, 32), Q(1, 9)]
    coefficient = 2*sum(1/abs(x-y) for x, y in pairs)/abs(f[1]-f[0])
    assert coefficient == 1152
    for x, y in pairs:
        assert trace(x) == trace(y)
        for root in (Q(1, 2), Q(1), Q(3, 2), Q(2)):
            s = root**2
            diff = s*(trace(x/root**3)-trace(y/root**3))
            assert diff == (x-y)*(1/root-1/s**2)
            assert (diff == 0) == (s == 1)
            assert abs(s-1) <= s**2*abs(diff/(x-y))
    print("Two equal-trace pairs force s=1. Residual coefficient 1152.")


def reciprocal():
    q, qt = Q(6, 5), Q(3, 2)
    assert 1/q+1/qt == Q(3, 2)
    rows = [(Q(1), Q(0), Q(25, 2), Q(25, 24)),
            (Q(2), Q(1, 12), Q(395, 32), Q(25, 24))]
    for z in (Q(2, 3), Q(7, 8), Q(1), Q(5, 4), Q(3, 2)):
        # a=z^5 keeps both density powers and sqrt(s) rational.
        a, at, root = z**5, z**-4, z**-9
        s = root**2
        n, y = a**-3, at**-3
        assert at == a*root and y == n/root**3
        rho, rhot = Q(75, 16)*z**-18, Q(48, 25)*z**18
        assert (rho*Q(16, 75))**5 == n**6
        assert (rhot*Q(25, 48))**2 == y**3
        H2 = 1+Q(25, 16)*s
        dH = -Q(9, 5)*(H2-1)
        ratio = -Q(4, 5)/root  # H_tilde / H
        Ht2 = ratio**2*H2
        dHt = ratio*(dH+Q(9, 5)*H2)/root
        assert ratio < 0 and Ht2 == 1+Q(16, 25)*z**18
        for h2, dh, r, power in [(H2, dH, rho, q), (Ht2, dHt, rhot, qt)]:
            p = (power-1)*r
            assert 3*h2-3 == r and 2*dh+3*h2-3 == -p
            assert -6*(dh+2*h2) == -12-r+3*p
        R, Rt = -6*(dH+2*H2), -6*(dHt+2*Ht2)
        assert R == -12-Q(15, 8)*s and s*Rt == -12*s+Q(24, 25)
        for m2, b, mt2, bt in rows:
            assert m2 > 0 and mt2 > 0 and m2+b*R == s*(mt2+bt*Rt)
    print("Reciprocal powers 6/5 and 3/2. Five event checks pass with opposite expansion.")


# Ordinary Taylor coefficients, truncated to degree D unless otherwise stated.
D = 16
ONE = [Q(1)] + [Q(0)]*D


def add(*ps):
    return [sum(row) for row in zip(*ps)]


def times(c, p):
    return [c*v for v in p]


def mul(*ps):
    p = ps[0]
    for q in ps[1:]:
        p = [sum(p[j]*q[k-j] for j in range(k+1)) for k in range(D+1)]
    return p


def inv(p):
    q = [1/p[0]]
    for k in range(1, D+1):
        q.append(-sum(p[j]*q[k-j] for j in range(1, k+1))/p[0])
    assert mul(p, q) == ONE
    return q


def deriv(p):
    # Zero padding is ignored whenever the final derivative coefficient is unknown.
    return [k*p[k] for k in range(1, len(p))]+[Q(0)]


def reflect(p):
    return [(-1)**k*v for k, v in enumerate(p)]


def coupled_series():
    a, b = [Q(1), Q(2)], [Q(1), Q(-2)]

    def cubic(x, y, k):
        return sum(x[i]*y[j]*y[k-i-j] for i in range(k+1) for j in range(k-i+1))

    # Keep two extra orders for the second derivatives used in curvature.
    for k in range(D+1):
        den = (k+1)*(k+2)
        a.append(cubic(a, b, k)/den)
        b.append(cubic(b, a, k)/den)
    assert b == reflect(a)
    return a, b


def fields(full):
    a, da, dda = [p[:D+1] for p in (full, deriv(full), deriv(deriv(full)))]
    u = inv(a)
    n = mul(u, u, u)
    H = mul(da, u, u)
    dH = add(mul(dda, n), times(-2, mul(H, H)))
    rho = times(3, mul(da, da, n, u))
    p = mul(add(mul(da, da), times(-2, mul(a, dda))), n, u)
    R = times(-6, add(dH, times(2, mul(H, H))))
    assert mul(n, a, a, a) == ONE
    assert rho == times(3, mul(H, H))
    assert p == add(times(-2, dH), times(-3, mul(H, H)))
    assert R == add(times(-1, rho), times(3, p))
    assert mul(deriv(rho), n)[:D] == mul(deriv(n), add(rho, p))[:D]
    return n, rho, p, R, H


def wave(a, R, m2, c, phi):
    # Spatial Fourier mode with |k|^2=7, computed in conformal time.
    u = inv(a)
    box = mul(u, u, add(deriv(deriv(phi)), times(2, mul(deriv(a), u, deriv(phi))),
                        times(7, phi)))
    return add(box, times(m2, phi), times(c-Q(1, 6), mul(R, phi)))


def common_law():
    af, bf = coupled_series()
    a, b = af[:D+1], bf[:D+1]
    assert deriv(deriv(af))[:D+1] == mul(a, b, b)
    assert deriv(deriv(bf))[:D+1] == mul(b, a, a)
    n, rho, p, R, H = fields(af)
    y, rhot, pt, Rt, Ht = fields(bf)
    root = mul(b, inv(a))
    s = mul(root, root)
    assert mul(y, root, root, root) == n
    assert (y, rhot, pt) == (reflect(n), reflect(rho), reflect(p))
    assert Ht == times(-1, reflect(H))
    assert (n[0], n[1], rho[0], p[0], rho[1], p[1]) == (1, -6, 12, 2, -84, -12)
    assert p[1]/rho[1] == Q(1, 7) and (H[0], Ht[0]) == (2, -2)
    assert (2*rho[2], 2*p[2]) == (702, 106)
    sound = mul(deriv(p), inv(deriv(rho)))
    sound_t = mul(deriv(pt), inv(deriv(rhot)))
    assert sound[:2] == [Q(1, 7), Q(-10, 147)] and sound_t[:D] == reflect(sound)[:D]
    assert sound[1]/n[1] == sound_t[1]/y[1] == Q(5, 441)
    assert s[0] == 1 and s[1] == -8
    assert R == times(-6, s) and mul(s, Rt) == times(-6, ONE)
    phi = [Q((-1)**k, k+1) for k in range(D+1)]
    for m2, c in ((Q(1), Q(-1, 6)), (Q(2), Q(-1, 6))):
        mt2, ct = -6*c, -m2/6
        assert mt2 > 0
        assert add(times(m2, ONE), times(c, R)) == mul(s, add(times(mt2, ONE), times(ct, Rt)))
        L = wave(a, R, m2, c, phi)
        Lt = wave(b, Rt, mt2, ct, mul(inv(root), phi))
        # Two derivatives of an order-D field give coefficients through D-2.
        assert L[:D-1] == mul(root, root, root, Lt)[:D-1]
    print(f"Common analytic law. Einstein and trace series through order {D},"
          f" wave mode through order {D-2}.")
    print("At equal density n=1 both give rho=12, p=2, sound speed squared=1/7.")
    print("The two Hubble rates at this event are +2 and -2.")
    print("The slopes of sound speed squared are -10/147 and +10/147.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    repeated_traces()
    reciprocal()
    common_law()
