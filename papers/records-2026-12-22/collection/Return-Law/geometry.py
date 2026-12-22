"""Numerical cross-checks for Geometry.md. No experimental data."""
from math import acosh, acos, asin, asinh, cos, cosh, exp, hypot, log, pi, sin, sinh, sqrt, tanh

import numpy as np
from scipy.integrate import quad, solve_ivp


I = np.eye(2)
H = np.diag([1., -1.])


def rot(angle):
    c, s = cos(angle), sin(angle)
    return np.array([[c, -s], [s, c]])


def cost(theta, cap=None):
    if theta == 0:
        return 0.
    R = acosh(1 + theta/pi)
    if cap is not None:
        R = min(R, log(cap)/2)
    return theta/tanh(R) + pi*tanh(R/2)


def upper(ell, rf):
    return min(pi, ell, hypot(pi, ell+rf)-pi+asin(tanh(rf)))


def check_trajectory(theta, cap):
    R = min(acosh(1 + theta/pi), log(cap)/2)
    mu, nu = 1/tanh(R), 1/sinh(R)
    leg = pi/(2*nu)
    hold = max(0., mu*(theta-pi*(cosh(R)-1)))
    ell = cost(theta, cap)
    assert abs(ell - 2*leg - hold) < 3e-13
    # Integrate the generator itself. No reset correction is applied.
    C = I.copy()
    start, phase = 0., 0.
    peak = 0.
    for width, speed in [(leg, 2*mu), (hold, mu+1/mu), (leg, 2*mu)]:
        if width < 1.e-13:
            continue
        def rhs(t, state):
            A = rot(phase + speed*t)@H
            return (A@state.reshape(2, 2)).ravel()
        out = solve_ivp(rhs, (0., width), C.ravel(), method="DOP853",
                        t_eval=np.linspace(0., width, 81), max_step=width/48,
                        rtol=5.e-13, atol=1.e-14)
        assert out.success
        for t, block in zip(out.t, out.y.T):
            C = block.reshape(2, 2)
            tau = start+t
            r = asinh(sin(nu*min(tau, leg, ell-tau))/nu)
            values = np.linalg.svd(C, compute_uv=False)
            assert np.allclose(values, [exp(r), exp(-r)], rtol=1.e-10, atol=2.e-11)
            peak = max(peak, values[0]**2)
            q = .5*(C-np.linalg.inv(C).T)
            assert np.max(abs(q-sinh(r)*H@rot(-mu*tau))) < 5.e-11
        start += width
        phase += speed*width
    assert abs(peak-exp(2*R)) < 1.e-9
    assert np.max(abs(C-rot(theta))) < 5.e-11
    return ell, peak


def block_check():
    theta = pi/2
    ell = cost(theta)
    mu = (pi+theta)/ell
    J = rot(pi/2)
    nu = sqrt(mu*mu-1)
    b = np.array([1., 0., 0., 1.])/sqrt(2)
    e = np.kron(I, J)@b
    B = np.stack([b, e], axis=1)
    D = np.kron(I, H)@B
    assert np.linalg.matrix_rank(np.hstack([B, D])) == 4
    for t in np.linspace(0., ell, 121):
        A = np.kron(I, rot(2*mu*t)@H)
        assert np.max(abs(A@B-D@rot(-2*mu*t))) < 1.e-13
        assert np.max(abs(A@D-B@rot(2*mu*t))) < 1.e-13
        C = np.kron(I, rot(mu*t)@(cos(nu*t)*I+sin(nu*t)*(H-mu*J)/nu))
        q = (C-np.linalg.inv(C).T)@B/2
        assert np.max(abs(q-sin(nu*t)/nu*D@rot(-mu*t))) < 1.e-13
    assert np.linalg.norm(C@b-e) < 1.e-13


def products():
    rng = np.random.default_rng(962)
    for n in (2, 3, 5, 11, 23):
        for trial in range(16):
            b = rng.normal(size=n)
            b /= np.linalg.norm(b)
            C, ell = np.eye(n), 0.
            for _ in range(9):
                V, _ = np.linalg.qr(rng.normal(size=(n, n)))
                d = rng.uniform(-.24, .24, size=n)
                ell += np.max(abs(d))
                C = ((V*np.exp(d))@V.T)@C
            # Independently return the calibration by polar decomposition,
            # testing both a near-return segment and its full completion.
            U, values, Vt = np.linalg.svd(C)
            final = np.log(values)
            for f in (0., .85, 1.):
                path = ((U*np.exp(-f*final))@U.T)@C
                l = ell+f*np.max(abs(final))
                x = path@b
                y = np.linalg.solve(path.T, b)
                rf = asinh(np.linalg.norm(x-y)/2)
                assert rf <= (1-f)*np.max(abs(final)) + 1.e-12
                angle = acos(np.clip(b@x/np.linalg.norm(x), -1., 1.))
                assert angle <= upper(l, rf) + 1.e-11
                if f == 1:
                    assert np.max(abs(path-U@Vt)) < 1.e-11
                    assert sqrt(angle*(2*pi+angle)) <= l + 1.e-11


if __name__ == "__main__":
    for R in (.01, .2, .5, acosh(1.5), 1., 2.):
        mu = 1/tanh(R)
        value = quad(lambda r: sqrt(max(0., 1-(mu*tanh(r))**2)), 0., R,
                     epsabs=1.e-12, epsrel=1.e-12)[0]
        assert abs(2*value-pi*tanh(R/2)) < 1.e-11
    print("Six radial integrals agree with the closed expression.")
    for theta in (pi/12, pi/3, pi/2, 3*pi/4, pi):
        for cap in (2, 4, 64):
            ell, peak = check_trajectory(theta, cap)
            if theta == pi/2:
                print("90 degrees, cap %2d: cost %.8f, ratio %.6f, peak %.8f" %
                      (cap, ell, exp(2*ell), peak))
    assert abs(cost(pi/2, 4) - 7*pi/6) < 1.e-14
    print("15 rising, capped or unrestricted, and descending trajectories passed.")
    block_check()
    print("Two simultaneous blocks spanning four active dimensions passed at 121 times.")
    products()
    print("240 partial or full return checks in dimensions 2, 3, 5, 11 and 23 passed.")
    c = sin(upper(pi, .05))
    assert c < .984
    print("At log ratio 2*pi and log-eigenvalue tolerance 0.10, c <= %.9f (rounded)." % c)
