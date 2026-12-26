"""Deterministic replay for Gas.md. Python + NumPy, no downloads or file writes."""
from fractions import Fraction as Fr

import numpy as np


def check(left, right, atol=3e-11):
    np.testing.assert_allclose(left, right, atol=atol, rtol=atol)


def divergence(f, x):
    """First output index contracts with coordinate derivative."""
    eps = 1e-24
    return sum(f(x + 1j * eps * axis)[i].imag / eps
               for i, axis in enumerate(np.eye(len(x))))


def boost(r, n, axis):
    out = np.eye(n, dtype=np.result_type(r, 1.0))
    out[0, 0] = out[axis, axis] = np.cosh(r)
    out[0, axis] = out[axis, 0] = np.sinh(r)
    return out


def D_of(v):
    # One row per measured velocity
    count, d = v.shape
    P = np.concatenate([v[:, :, None], np.tile(np.eye(d), (count, 1, 1))], axis=2)
    return (1 - (v*v).sum(1))[:, None, None] * (P.transpose(0, 2, 1) @ P)


def inverse_check(rng, n, count):
    # Build independent geodesic ensembles in a conformal FLRW metric.
    # In the comoving axes each stream has conserved a*gamma*v and count.
    p = rng.normal(size=(count, n-1))
    weights = rng.uniform(.1, 1, count)
    x = rng.uniform(-.25, .25, n)
    lab = boost(.53, n, 1) @ boost(-.24, n, 2)
    beta_lab = .37 * np.linalg.inv(lab)[0]
    dr = rng.normal(size=n)
    eta = np.diag([1.] + [-1.]*(n-1))

    def sample(y):
        a = np.exp(beta_lab @ y)
        vel = p / np.sqrt(a*a + (p*p).sum(1, keepdims=True))
        axis = boost(.24 + dr @ y, n, 2)
        lines = np.column_stack([np.ones(count), vel]) @ lab.T
        moving = lines @ boost(-.24 - dr @ y, n, 2).T
        nu = weights * moving[:, 0]
        V = moving / moving[:, :1]
        v = V[:, 1:]
        F = np.column_stack([(v*v).sum(1)/2, v])
        flow = (lines.T * weights) @ F
        gamma = 1 / np.sqrt(1 - (v*v).sum(1))
        M = ((lines.T * weights) * (gamma / moving[:, 0])) @ lines
        return flow, M, nu, V, axis

    flow, M, nu, V, axis = sample(x)
    v = V[:, 1:]
    beta = axis.T @ beta_lab
    # omega = E^{-1}dE for the moving axes.
    gen = np.zeros((n, n))
    gen[0, 2] = gen[2, 0] = 1
    omegaVV = ((V @ axis.T @ dr)[:, None] * (V @ gen.T))
    c = -omegaVV[:, 1:] + v * omegaVV[:, :1]
    C = np.column_stack([(v*c).sum(1), c])
    b = nu @ C - divergence(lambda y: sample(y)[0], x)
    wnu = nu * (1 - (v*v).sum(1))
    W = sum(wnu)
    mu = (wnu @ v)/W
    Q = wnu @ ((v-mu)**2).sum(1)
    D = np.einsum('i,ijk->jk', nu, D_of(v))
    beta0 = (b[0] - mu @ b[1:])/Q
    check(np.r_[beta0, b[1:]/W - beta0*mu], beta, 2e-9)
    check(np.linalg.solve(D, b), beta, 2e-9)
    assert np.linalg.eigvalsh(D)[0] >= Q/3 - 1e-12
    pair = ((v[:, None] - v[None, :])**2).sum(2)
    check(W*Q, .5*wnu @ pair @ wnu)
    check(D_of(v)[0] @ np.r_[1., -v[0]], np.zeros(n))

    # Equation (6) uses the lab basis and does not need the frame derivatives.
    L = M - eta * np.trace(eta @ M)
    assert np.linalg.eigvalsh(L)[0] > 0
    check(divergence(lambda y: sample(y)[1], x), -L @ beta_lab)


def window_check():
    # Complete slices on a flat spatial torus. chi(t)=(1-t^2)^3 has zero
    # boundary derivative. The weak identity only needs a C^1 cutoff.
    t, quad = np.polynomial.legendre.leggauss(80)
    chi = (1-t*t)**3
    dchi = -6*t*(1-t*t)**2
    beta = np.array([.41, 0., 0., 0.])
    p = np.array([[.5, 0., .5], [-.2, -.4, .1], [0., .3, -.4]])
    a = np.exp(beta[0]*t + .015*t*t)
    v = p[None] / np.sqrt((p*p).sum(1)[None, :, None] + a[:, None, None]**2)

    def system(arr):
        F = np.concatenate([.5*(arr*arr).sum(2, keepdims=True), arr], axis=2)
        b = (quad*dchi) @ F.sum(1)
        D = D_of(arr.reshape(-1, 3)).reshape(len(t), len(p), 4, 4)
        return np.einsum('k,kij->ij', quad*chi, D.sum(1)), b

    D, b = system(v)
    eps = np.sqrt(3)*.0005
    Dh, bh = system(np.round(v, 3))
    N = len(p)*(quad @ chi)
    eD, eb = 7*eps*N, 4*eps*len(p)*2  # integral of |chi'| is 2
    assert np.linalg.norm(Dh-D, 2) < eD and np.linalg.norm(bh-b) < eb
    # t-dependent beta0 = .41 + .03*t
    assert np.linalg.norm(b-D @ beta) <= .03*N
    estimate = np.linalg.solve(Dh, bh)
    low = np.linalg.eigvalsh(Dh)[0] - eD
    assert low > 0
    assert np.linalg.norm(estimate-beta) <= (eb + eD*np.linalg.norm(estimate) + .03*N)/low


def histogram_check():
    first = [(4, 5)]*2 + [(8, 10)]*2
    second = [(1, 2)] + [(Fr(9, 4), 4)]*2 + [(Fr(9, 2), 5)]

    def interval(after):
        return (max(Fr(l)/H for (l, _), (_, H) in zip(first, after)),
                min(Fr(h)/L for (_, h), (L, _) in zip(first, after)))

    lo, hi = interval(second)
    assert (lo, hi) == (Fr(2), Fr(20, 9))
    for r in (lo, (lo+hi)/2, hi):
        points = [max(l, r*L) for (l, _), (L, _) in zip(first, second)]
        assert points == sorted(points)
        for p, (l, h), (L, H) in zip(points, first, second):
            assert l <= p <= h and L <= p/r <= H
    badlo, badhi = interval(second[:-1] + [(Fr(21, 4), 6)])
    assert badlo > badhi

def opposite_check():
    # Homogeneous charged gas in a uniform conformal electric field.
    # The exact mechanical comoving momenta advance by alpha*E*t.
    E = np.array([.4, -.21, .37])
    eta = np.diag([1., -1., -1., -1.])
    beta = np.array([-.43, 0., 0., 0.])
    total_L = np.zeros((4, 4))
    total_dM = np.zeros(4)
    for alpha, v0, N in [(1, [.6, 0., 0.], 2), (-2, [0., .2, -.2], 1)]:
        p0 = np.outer([1., -1.], v0)/np.sqrt(1-np.dot(v0, v0))

        def stress(x):
            a = np.exp(beta @ x)
            p = p0 + alpha*E*x[0]
            energy = np.sqrt(a*a + (p*p).sum(1))
            V = np.column_stack([np.ones(2), p / energy[:, None]])
            return .5*N*(V.T * (energy/a)) @ V

        M = stress(np.zeros(4))
        L = M - eta*np.trace(eta @ M)
        dM = divergence(stress, np.zeros(4))
        check(dM + L @ beta, alpha*N*np.r_[0., E])
        total_L += L
        total_dM += dM
    check(np.linalg.solve(total_L, -total_dM), beta)


def electric_check():
    # A stationary time axis for P(T) suffices. Unequal beams are chosen
    # to have zero w^(3/2)-weighted velocity, but nonzero number flux.
    v = np.array([[.3, 0., 0.], [-.72, 0., 0.], [0., .4, .25], [0., -.4, -.25]])
    w = 1 - (v*v).sum(1)
    nu = 1 / (w**1.5 * np.linalg.norm(v, axis=1))
    check((nu * w**1.5) @ v, np.zeros(3))
    assert np.linalg.norm(nu @ v) > .1
    Y = np.r_[nu @ (w*(1-w)), (nu*w) @ v]
    assert Y[0] > np.linalg.norm(Y[1:])
    p0 = v / np.sqrt(w[:, None])

    def scale(t):
        return np.exp(.41*t + .03*t*t)

    for E in (np.array([.12, -.2, .37]), np.array([1.2, 3., -.5])):
        eps = 1e-24
        t = 1j*eps
        p = p0 + t*E
        speed2 = (p*p).sum(1)
        b0 = -.5*(nu @ (speed2 / (scale(t)**2 + speed2))).imag / eps
        check(b0, .41*Y[0])
        # Wave basis (s, 2s + sR), with sR = -6 a''/a.
        s = scale(t)**2
        f = np.array([s, 2*s - 6*((.41 + .06*t)**2 + .06)])
        row = Y[0]*f.imag/eps - 2*b0*f.real
        check(row[0], 0.)
        assert abs(row[1]) > .1


def hidden_force_check(rng):
    k = 2.375
    amp = np.hypot(1., k)
    # Evaluate inside an invariant cap, using a cutoff flat on this subpatch.
    hits = 0
    for v in rng.uniform(-.6, .6, size=(500, 3)):
        x = rng.uniform(.32, 1.24)
        a = np.tan(x)
        ap, app = 1+a*a, 2*a*(1+a*a)
        d, dp, dpp = np.cos(x)**2, -np.sin(2*x), -2*np.cos(2*x)
        Rh = 2*dpp/d
        check(d*ap, 1.)
        scaled_R = Rh + 6*(app + dp/d*ap)/a
        for c in (.25, .5):
            check(1+c*Rh, a*a+(c-.25)*scaled_R)

        def field(y):
            r = np.sqrt(1-y @ y)
            I = (k*r + y[1])/amp
            drift = dp/d*np.array([y[2]**2, 0., -y[0]*y[2]])
            force = ap*r/a*np.array([-r + k*y[1], -k*y[0], 0])
            return drift, force, I, np.exp(I)/(r*r)

        drift, force, I, density = field(v)
        if not .6 < I < .93:
            continue
        hits += 1
        assert np.linalg.norm(force) > .01 and density > 0.
        # In the reference volume, spatial divergence adds (d'/d)*v_x.
        check(divergence(lambda y: field(y)[0]*field(y)[3], v), -dp/d*v[0]*density)
        check(divergence(lambda y: field(y)[1]*field(y)[3], v), 0.)
        check(field(v + 1e-24j*(drift+force))[2].imag/1e-24, 0.)
    assert hits >= 100


def main():
    if not __debug__:
        raise RuntimeError("Assertions required.")
    rng = np.random.default_rng(227)
    for n in (3, 4, 5, 7):
        for count in (2, 9):
            for _ in range(12):
                inverse_check(rng, n, count)
    print("96 boosted ensembles in 3, 4, 5 and 7 dimensions passed.")
    print("Moving-frame inversion, stress divergence, variance bound and cold kernel passed.")
    window_check()
    print("Finite window with binned velocities and varying gradient passed.")
    histogram_check()
    print("Exact histogram interval [2, 20/9]. Altered final bin rejected.")
    opposite_check()
    electric_check()
    hidden_force_check(rng)
    print("Charged currents cancel. A timelike derivative survives electric forcing.")
    print("Both curved fits preserve the gas and the two wave rows.")


if __name__ == "__main__":
    main()
