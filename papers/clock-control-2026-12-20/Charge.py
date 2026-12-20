"""Charge.md. Rational checks, Python 3.9+ standard library. No data downloads."""
from fractions import Fraction as Q
from math import comb, factorial

if not __debug__:
    raise SystemExit("Enable Python assertions.")


def laplacian():
    # On j <= z <= j+1, P''(z) is a quadratic in z.
    pieces = [[Q(-sum((-1)**l*comb(6, l)*comb(2, i)*(3-l)**(2-i)
                     for l in range(4+j)), 2) for i in range(3)] for j in range(3)]
    assert pieces == [[0, -6, 5], [-Q(15, 2), 9, -Q(5, 2)],
                      [Q(9, 2), -3, Q(1, 2)]]
    def primitive(j, x):
        return sum(c*x**(l+2)/(l+2) for l, c in enumerate(pieces[j]))
    def integral(j, x):
        return primitive(j, x)-primitive(j, j)
    assert sum(integral(j, j+1) for j in range(3)) == 0
    lo, hi = Q(1310, 1000), Q(1311, 1000)
    # The first root of the middle quadratic is (9 - sqrt(6))/5.
    assert (9-5*lo)**2 > 6 > (9-5*hi)**2
    # |z P''| <= 2 on [1,2] by its vertex and endpoints.
    lower = -36*(integral(0, 1)+integral(1, lo))
    upper = lower + 72*(hi-lo)
    assert 32 < lower < upper < 33
    # Use the Hessian and profile bounds of Mass, equation (1).
    assert Q(4, 3)*Q(22, 7)*Q(43, 10)*33/2 < 18**2
    ref = (42 + Q(2, 3)*33)/3 + Q(2, 3)*18/20 + Q(1, 400)
    assert ref < 22 and 22*Q(884, 10000)*400 < 800
    assert Q(884, 10000)**2 > Q(1, 128)
    # |lambda| <= 1, optional additional transverse pressure.
    assert ref + Q(2, 3)*42 < 50
    assert Q(50, 3)*Q(884, 10000)*400 < 800
    print("d^2 ||Laplacian W||_1 between", float(lower), "and", float(upper))
    print("Common reference mass coefficient <=", ref, "< 22 before extra pressure.")


def calibration():
    # Divide by G integral |Q'''_W|^2 and normalize again by the GR axial result.
    for coupling in [Q(i, 20) for i in range(-40, 61)]:
        beta = 1-2*coupling/3
        # Angular mean of (z^2 - beta)^2 and (1 - 3 beta)^2.
        ra = (Q(1, 5)-2*beta/3+beta**2)*Q(15, 8)
        rb = (1-3*beta)**2*Q(15, 8)
        assert ra == Q(1, 6)+Q(5, 6)*(1-coupling)**2
        assert rb == 9*ra-Q(3, 2)
        assert max(abs(ra-1), rb) >= Q(3, 4)
    print("Axial versus spherical sum rule verified on 101 rational examples.")


def spectrum():
    # Combined coefficients of the even trigonometric polynomial in y/60.
    a = {}
    for j in range(9):
        for k in range(13):
            d = abs(60*(4-j)+6-k)
            a[d] = a.get(d, 0)+(-1)**(j+k)*comb(8, j)*comb(12, k)
    assert all(sum(c*d**m for d, c in a.items()) == 0 for m in range(0, 20, 2))
    # Integral at temporal power six divided by pi.
    j6 = Q(-sum(c*d**13 for d, c in a.items()), 2*60*factorial(13))
    # Cross-check by the mean absolute displacement from Reserve.
    absmean = Q(2*sum((-1)**k*comb(12, k)*(6-k)**13 for k in range(7)),
                60*factorial(13))
    assert j6 == 20*(1-Q(7, 4)*absmean)
    assert j6/128 == Q(15, 2) * j6/960
    print(f"Radiated E T/hbar. One axis {float(j6/960):.12f}, sphere {float(j6/128):.12f}")

    # Temporal power five. Certified natural logarithms by range reduction.
    def log_series(r):
        z = (r-1)/(r+1)
        assert 0 <= z <= Q(1, 3)
        lo = 2*sum(z**m/m for m in range(1, 100, 2))
        return lo, lo+2*z**101/(101*(1-z*z))
    l2, u2 = log_series(Q(2))
    lo = hi = Q(0)
    for d, c in a.items():
        if not d:
            continue
        m = d.bit_length()-1
        x, y = log_series(Q(d, 2**m))
        scale = Q(c*d**14, 60**2*factorial(14))
        pair = scale*(x+m*l2), scale*(y+m*u2)
        lo += min(pair)
        hi += max(pair)
    assert 20 < lo < hi < 21 and hi-lo < Q(1, 10**25)

    def atan(r):
        l = sum((-1)**j*r**(2*j+1)/(2*j+1) for j in range(30))
        return l, l+r**61/61
    p, q = atan(Q(1, 5))
    r, s = atan(Q(1, 239))
    pi_lo, pi_hi = 16*p-4*s, 16*q-4*r
    assert 3 < pi_lo < pi_hi < Q(22, 7)
    nlo, nhi = lo/(128*pi_hi), hi/(128*pi_lo)
    def exp_minus(x):
        assert 0 < x < 1
        upper = sum((-x)**j/factorial(j) for j in range(21))
        return upper-x**21/factorial(21), upper
    vl, vh = exp_minus(2*nhi)[0], exp_minus(2*nlo)[1]
    assert nhi-nlo < Q(1, 10**24) and vh-vl < Q(1, 10**24)
    assert Q("0.9023237803965") < vl < vh < Q("0.9023237803975")
    assert Q("0.0513909325085") < nlo < nhi < Q("0.0513909325095")
    assert Q("0.1525984048865") < j6/128 < Q("0.1525984048875")
    print(f"Scalar radial N {float(nlo):.12f}, +/- branch overlap {float(vl):.12f}")



def extra_charge():
    # Time in T. Mass in Planck masses. Energy in hbar/T.
    qmin, qmax = Q(88388, 10**6), Q(88389, 10**6)
    assert qmin**2 < Q(1, 128) < qmax**2
    assert 32*qmin/6**3 > Q(13, 1000)
    assert 32*qmin/4**3 > Q(44, 1000)
    radius = Q(33, 640)
    L = Q(41, 10)
    assert Q(41, 10) <= L < 6 - 2*radius
    m = Q(1, 10**6)
    residual = 120*qmin/L**3-4*m
    floor = Q(21,10)*residual**2/L
    assert 20**2 < 4**2*27
    assert 120*qmin/(4*L**3) > Q("0.0384")
    assert residual > 0 and floor > Q("0.012")
    print(f"Additional charge no greater than 1e-6 Planck masses: E T/hbar >= {float(floor):.10f}")


if __name__ == "__main__":
    laplacian()
    calibration()
    spectrum()
    extra_charge()
