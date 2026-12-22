"""Homogeneous evolution in Dynamics.md. Run with Python 3, NumPy and SciPy.

Independent variables N=log(1+H*t), R=dt/dN=exp(N)/H.
State = three log scale ratios minus N, d, three R*h_i, R*dot(d),
R*dot(T), T. The two constraints are monitored, never used for projection.
"""
import math

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def integrate(p, q, g=1., J=1., w=1., homothety=False, frozen=False,
              stop=4., tolerance=2e-12):
    P = p + q
    W = p*p + p*q + q*q
    assert min(P, J, w, stop) > 0
    a = J**(1/3)
    s = g*J
    U = a
    if g and not homothety:
        top = 2*max(a, math.sqrt(abs(s/P)))
        U = brentq(lambda z: z**4-J*z-(s/P)**2, a/2, top, xtol=1e-15)
    v0 = math.sqrt(J/U)
    b0 = s/(P*U)
    rho0 = (w*w + U*U + 2*v0*v0 + b0*b0)/2
    H = math.sqrt((rho0 + W*U*U)/3)
    D0 = 6*H*H - w*w - b0*b0/2 - P*P*(U*U - v0*v0 - b0*b0)

    def matter(N, y):
        # R times the three physical stretches and the magnetic field
        l, m, n, d = y[:4]
        u = U/H * np.exp(-l)
        x = v0/H * np.exp(p*d-m)
        z = v0/H * np.exp(q*d-n)
        b = g*H/P * np.exp(-N)*x*z
        return u, x, z, b

    def rhs(N, y):
        A, B, C, v, c, T = y[4:]
        u, x, z, b = matter(N, y)
        f = 1-A-B-C
        force = P*(u*u-b*b) - p*x*x - q*z*z
        return (A-1, B-1, C-1, v,
                f*A + (1+p*p+q*q)*u*u - b*b/2,
                f*B + p*P*u*u + x*x + b*b/2,
                f*C + q*P*u*u + z*z + b*b/2,
                0. if frozen else f*v + force, f*c, c)

    N = np.linspace(0, stop, 1001)
    y0 = (0., 0., 0., 0., 1., 1., 1., 0., w/H, 0.)
    result = solve_ivp(rhs, (0, stop), y0, t_eval=N, method="DOP853",
                       rtol=tolerance, atol=tolerance*.01)
    if not result.success:
        raise ValueError(result.message)
    y = result.y
    l, m, n, d, A, B, C, v, c, T = y
    u, x, z, b = matter(N, y)
    Hres = A*B + B*C + C*A - W*u*u - (c*c+v*v+u*u+x*x+z*z+b*b)/2
    Mres = P*A - p*B - q*C - v
    err = np.max(np.abs([Hres, Mres, d-p*(l-m)-q*(l-n),
                         np.log(c*H/w)+l+m+n+2*N]), axis=1)
    tilt = -v/u
    sigma = np.sqrt(((A-B)**2+(B-C)**2+(C-A)**2)/6)
    # Curvature of the clock record at launch, from the field equations
    d2 = np.array(rhs(0., y0))
    Dcheck = H**2 * (sum(d2[4:7]) - 3 + 9 - P*d2[7])
    if not frozen:
        assert abs(Dcheck-D0) < 1e-11*max(1., abs(D0))
    return U, H, Dcheck, y, tilt, sigma, err


def main():
    # Homothetic optimum of the loose budget at a = w = |s| = 1.
    k = (2/3)**.25/2
    cases = [
        ("stretch", .5, .5, 1., False),
        ("stretch", .75, .25, 1., False),
        ("stretch", 1.5, -.5, 1., False),
        ("stretch", 10., 1., 1., False),
        ("optimum", k, k, 1., True),
        ("control", .5, .5, 0., False),
    ]
    print("J = w = 1, N in [0,4], 1001 equally spaced samples")
    print("case     p       q        g   U         H         D0         T(4)"
          "       d(4)        nu(4)    max|nu|   R*sigma(4)")
    for label, p, q, g, hom in cases:
        opts = dict(g=g, homothety=hom)
        U, H, D, y, nu, sigma, err = integrate(p, q, **opts)
        lo = integrate(p, q, tolerance=2e-9, **opts)
        delta = np.max(np.abs(y-lo[3]))
        print(f"{label:7s} {p:7.4f} {q:7.4f} {g:2.0f} {U:9.6f} {H:9.6f}"
              f" {D:10.6f} {y[-1,-1]:10.7f} {y[3,-1]:11.7f} {nu[-1]:10.6f}"
              f" {max(abs(nu)):9.6f} {sigma[-1]:11.7f}")
        print("  max errors H, M, d, clock, tolerance refinement",
              " ".join(f"{value:.2e}" for value in (*err, delta)))
        assert max(err) < 1e-8 and delta < 2e-6
        if not g:
            assert max(abs(nu)) < 1e-10 and max(sigma) < 1e-10
        if p == 10:
            assert nu[-1] > 1
        if hom:
            assert abs(H*H - 2/3 - 1/math.sqrt(6)) < 1e-13

    # Same launch, broken scalar dynamics. This passes both initial constraints.
    *_, bad = integrate(.75, .25, frozen=True)
    print("frozen d, p=3/4 q=1/4, max scaled Hamiltonian and momentum defects",
          f"{bad[0]:.7f}", f"{bad[1]:.7f}")
    assert min(bad[:2]) > .001

    # Strong-source homothetic optima. Check the first unit of rescaled time.
    print("P, P*d, nu, nu/P at P*abs(b0)*t=1")
    for P in (1., 2., 3., 10., 100., 1000.):
        g = P*P*math.sqrt(1.5)
        H = math.sqrt(2/3 + P*P/2)
        stop = math.log1p(H/g)
        _, _, _, y, nu, _, err = integrate(
            P/2, P/2, g, homothety=True, stop=stop)
        print(f"{P:4.0f} {P*y[3,-1]:11.7f} {nu[-1]:12.7f} {nu[-1]/P:10.7f}")
        assert max(err) < 1e-8
        if P == 3:
            assert nu[-1] > 1
    print("limits P*d and nu/P", -math.log(math.cosh(1)),
          math.sqrt(1.5)*math.tanh(1))


if __name__ == "__main__":
    main()
