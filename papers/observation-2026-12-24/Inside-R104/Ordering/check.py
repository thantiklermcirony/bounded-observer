"""R104 ordering test. Run python check.py with NumPy. No external data."""
from math import atan, atanh, pi, sqrt
import numpy as np


def x(z, c):
    if c == 0:
        return z
    h = sqrt(abs(c / (1 - c)))
    t = np.tanh(z)
    return z + (h * np.arctan(h * t) if c > 0 else -h * np.arctanh(h * t))


def slope(c):
    if c == 0:
        return 0.
    h = sqrt(abs(c / (1 - c)))
    j = (atan(h) if c > 0 else atanh(h)) / (h * (1 - c))
    return -2 * c * (1 + j)


def profile(z, c):
    t = np.tanh(z)
    y = 1 / np.cosh(z)**2
    u = 1 - c * y
    uz = 2 * c * y * t
    uzz = 2 * c * y * (3 * y - 2)
    return u, uz, u * uzz - .5 * uz**2


def solve(c, k, mu, direct, L=16., step=.005):
    """RK4. Integrate directly in (psi, dpsi/dx) or in (chi, dchi/ds).
    Use free x phases on both ends, which also fixes the phase of R.
    """
    n = round(2 * L / step)
    dz = 2 * L / n
    u, uz, S = profile(np.linspace(-L, L, 2*n + 1), c)
    if direct:
        a = 1 / u
        b = -u
        d = -.5 * S / u
        m = mu
    else:
        a = np.ones_like(u)
        b = -a
        d = .5 * S / u**2
        m = 1 - mu
    k2 = k*k
    w = np.exp(1j*k*x(L, c))
    p = -1j*k*w
    for i in range(0, 2*n, 2):
        b1 = b[i]*k2 + d[i]*m
        b2 = b[i+1]*k2 + d[i+1]*m
        b4 = b[i+2]*k2 + d[i+2]*m
        w1, p1 = a[i]*p, b1*w
        w2, p2 = a[i+1]*(p+.5*dz*p1), b2*(w+.5*dz*w1)
        w3, p3 = a[i+1]*(p+.5*dz*p2), b2*(w+.5*dz*w2)
        w4, p4 = a[i+2]*(p+dz*p3), b4*(w+dz*w3)
        w = w + (dz/6)*(w1+2*w2+2*w3+w4)
        p = p + (dz/6)*(p1+2*p2+2*p3+p4)
    phase = np.exp(1j*k*x(L, c))
    alpha = .5*(w+1j*p/k)*phase
    beta = .5*(w-1j*p/k)/phase
    return alpha, beta


def cut_tests():
    """Exact integer coefficient checks of the adjacent determinant identity."""
    samples = 0
    for n in range(1, 8):
        for a1 in range(-3, 4):
            for a2 in range(-3, 4):
                for a3 in range(-3, 4):
                    d = ((n*(n+1)+a1)*((n-1)*(n+2)+a3)
                         - (n*(n+2)+a2)*((n-1)*(n+1)+a2))
                    dd = a1+a3-2*a2
                    assert d == n*(n+1)*dd - 2*a1+a2 + a1*a3-a2*a2
                    if dd == 0:
                        # Quadratic part of a zero second-difference triple.
                        assert a1*a3-a2*a2 == -(a1-a2)**2
                        # A common increment must vanish to preserve det=0.
                        assert (-2*(a1+1)+a2+1+(a1+1)*(a3+1)-(a2+1)**2
                                == d-1)
                    samples += 1
    print(f"Adjacent cut identity: {samples} exact integer checks")
    # q=0 loophole in the bare ordering, and its failure after transport.
    n = 4096
    theta = 2*pi*np.arange(n)/n
    y = .5*(1-np.cos(theta))
    U = (1-3*np.cos(theta))/32
    for lam in [-.75, 3.]:
        w = 1 + lam*y
        S = lam*(2*y-3*y*y)/w - 2.5*lam**2*y*y*(1-y)/w**2
        # A^2 - (B_geometry/4)(k^2 g^2 + S/2), with B_geometry=1.
        coeff = np.fft.rfft(U - .25*w)/n
        full = np.fft.rfft(U - .25*w - S/8)/n
        bare_tail = np.max(abs(coeff[2:]))
        corr_tail = np.max(abs(full[2:]))
        assert bare_tail < 1.e-12 and corr_tail > 1.e-3
        print(f"q=0, lambda={lam:g}, max tail r>=2: bare <1e-12, transported {corr_tail:.8f}")


def tests():
    cut_tests()
    print("F=1, normalized asymptotic g=1. Simulated right incidence, free x phases.")
    print("c       mu     k      Re R         Im R           |R|^2")
    ks = np.tile([.001, .01, .25, 1., 2.], 3)
    mus = np.repeat([0., .5, 1.], 5)
    for c in [-3., 0., .75]:
        A, B = solve(c, ks, mus, True)
        At, Bt = solve(c, ks, mus, False)
        Ac, Bc = solve(c, ks, mus, True, L=14., step=.01)
        R = B / A
        for k, mu, r in zip(ks, mus, R):
            print(f"{c:+5.2f}   {mu:3.1f}   {k:5.3f}  {r.real:+.8f}  {r.imag:+.8f}   {abs(r)**2:.9f}")
        defect = np.max(abs(abs(A)**2 - abs(B)**2 - 1))
        frame = np.max(abs(R - Bt / At))
        scale = np.max(abs(R - Bc / Ac))
        print(f"max current defect {defect:.2e}, x vs s R {frame:.2e}, coarse vs fine R {scale:.2e}")
        assert defect < 1.e-6 and frame < 1.e-6 and scale < 2.e-5
        assert np.max(abs(R[mus == 1])) < 1.e-7
        assert np.max(abs(A[mus == 1] - np.exp(2j*ks[mus == 1]*(x(16., c)-16.)))) < 1.e-7
        if c == 0:
            assert np.max(abs(R)) < 1.e-10
            continue
        assert abs(R[5]+1) < .1
        k = ks[1]
        M = slope(c)
        D = abs(M)
        a = .5 * k * D
        l = max(1., 1/(1-c))
        Jbound = 2 * l**2 * abs(c) * (1 + l)
        error = D*a/(1-a) + 2*k*k*Jbound
        observed = 2 * R[1].imag / k
        print(f"M exact {M:+.7f}, 2 Im R(.01)/.01 {observed:+.7f}, analytic error <= {error:.6f}")
        assert a < 1 and abs(observed-M) <= error < D
        Wmax = 4 * l * abs(c) + (4/5) * (l*c)**2
        kmin = 1.e10
        beta_max = .5 * Wmax/kmin * np.exp(Wmax/kmin)
        print(f"For k>=1e10, analytic |beta|^2 <= {beta_max**2:.3e} (rounded)")
        assert beta_max**2 < 1.e-18
        grid = np.linspace(-16, 16, 32001)
        u, uz, S = profile(grid, c)
        target = np.trapezoid((.5*uz/u)**2, grid)
        assert abs(np.trapezoid(u-1/u, grid)-M) < 1.e-10
        assert abs(np.trapezoid(.5*S/u**2, grid)-target) < 1.e-10
        print(f"bare trace, integral of r^2 {target:.9f}")
        for dk, step in [(.02, .01), (.01, .005)]:
            k = dk*np.arange(1, round(8/dk)+1)
            A, B = solve(c, k, 0., False, step=step)
            # At k=0 the exact bare resonance gives R=0.
            trace = (2/pi) * np.trapezoid(np.r_[0., np.log1p(abs(B)**2)], dx=dk)
            print(f"  k in [0,8], dk={dk}, dz={step}: {trace:.9f} (diff {trace-target:+.2e})")
            assert abs(trace-target) < 3.e-5
    print("PASS")


if __name__ == "__main__":
    tests()
