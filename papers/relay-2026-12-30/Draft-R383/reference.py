"""Finite autonomous pointers. NumPy only, Python assertions required."""
from math import pi, sqrt, sin, asin

import numpy as np


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
z = np.array([1., 0.])
p = np.array([1., 1.]) / sqrt(2.)
minus = Z @ p
Y = np.array([[0., -1j], [1j, 0.]])


def comm(a, b):
    return a @ b - b @ a


def projector(v):
    return np.outer(v, v.conj())


def width(a):
    w = np.linalg.eigvalsh(a)
    return w[-1] - w[0]


def norm(a):
    return np.linalg.norm(a, ord=2)


def prop(h, t):
    w, u = np.linalg.eigh(h)
    return (u * np.exp(-1j * t * w)) @ u.conj().T


def meter(rho):
    """Trace all but the last qubit out of a density matrix."""
    n = len(rho) // 2
    return np.trace(rho.reshape(n, 2, n, 2), axis1=0, axis2=2)


def read(rho, h, t):
    u = prop(h, t)
    return meter(u @ rho @ u.conj().T)


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2.


def adversarial():
    rng = np.random.default_rng(314159)

    def rand(n):
        return rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))

    def unitary(n):
        return np.linalg.qr(rand(n))[0]

    def state(n):
        w = rand(n)
        rho = w @ w.conj().T
        return rho / np.trace(rho)

    for j in range(48):
        n = 3 + j % 3
        ids = np.eye(n)
        # Both free channels agree at period one, in unrelated eigenbases.
        spectra = [np.arange(n), np.arange(n)[::-1] + 2]
        pair = []
        for levels in spectra:
            u = unitary(n)
            pair.append((u * (2*pi*levels)) @ u.conj().T)
        h0, h1 = pair
        assert norm(prop(h0, 1.) - prop(h1, 1.)) < 2e-12
        k = rand(2)
        k = (k + k.conj().T) / 2
        g0, g1 = (np.kron(h, I) + np.kron(ids, k) for h in pair)
        w = rand(2*n)
        v = (w + w.conj().T) / 300.
        g = width(v)/2
        c = norm(comm(v, g0)) + norm(comm(v, g1))
        omega = max(width(g0), width(g1))
        delta = width(h0 - h1)
        a, b = g0 + v, g1 + v
        rho = state(2*n)
        # Arbitrary initial correlations. Check the sharp alias ceiling.
        ang = asin(distance(read(rho, a, 1.), read(rho, b, 1.)))
        assert ang <= c/4 - c/(8*omega**2) + 2e-12
        # The cost can also be computed with zero apparatus Hamiltonian.
        c2 = sum(norm(comm(v, np.kron(h, I))) for h in pair)
        om2 = max(width(h) for h in pair)
        assert ang <= c2/4 - c2/(8*om2**2) + 2e-12
        # Nonzero and identical interactions can preserve bare energy.
        # The choice acts inside a common energy degeneracy of the apparatus.
        v0 = np.kron(ids, k)
        assert distance(read(rho, g0+v0, .31), read(rho, g1+v0, .31)) < 2.e-12
        tau = state(2)
        sigma = ids / n
        rho = np.kron(sigma, tau)
        dh = np.kron(h1-h0, I)
        # Exact cubic term, including an apparatus state that need not commute with k.
        left = meter(comm(a, comm(a, comm(a, rho))))
        right = meter(comm(b, comm(b, comm(b, rho))))
        direct = meter(comm(v, comm(dh, comm(v, rho))))
        bmat = meter(np.kron(sigma, I) @ v @ comm(dh, v))
        assert norm(right-left-direct) < 3e-11
        assert norm(direct - comm(bmat, tau)) < 1e-11
        assert norm(bmat-bmat.conj().T) < 1e-11
        assert width(bmat) <= delta*g*g + 1e-11
        for t in (.001, .035, .42, 1.):
            d = distance(read(rho, a, t), read(rho, b, t))
            assert d <= delta*g*g*t**3/3 + 5e-12
    # An energy-preserving interaction exchanging excitations of a common mode.
    flip = np.array([[0., 1.], [0., 0.]])
    ex = np.diag([0., 1.])
    v = np.kron(I, np.kron(flip, flip.T) + np.kron(flip.T, flip))
    gs = [np.kron(h, np.eye(4)) + np.kron(I, np.kron(ex, I)+np.kron(I, ex))
          for h in (X, Z)]
    assert all(norm(comm(h, v)) < 1e-15 for h in gs)
    rho = state(8)
    for t in (.2, .94, 2.3, pi):
        assert distance(*(read(rho, h+v, t) for h in gs)) < 1.e-12
    print("48 unrelated pairs, two cost gauges, stationary expansion and 192 cubic tests.")
    print("Common resonant exchange with correlated input: four identical pointer outputs.")


def exact():
    period = 4*pi
    gaps = (.25, 1.75)
    g = sqrt(15)/8
    v = np.kron(g*X-I/8, projector(minus))
    rho = np.kron(projector(z), projector(z))
    h0, h1 = (np.kron(np.diag([0., x]), I) for x in gaps)
    assert norm(prop(h0, period)-prop(h1, period)) < 2.e-14
    for i, h in enumerate((h0, h1)):
        expected = np.kron(Z, projector(p)) + (-1)**i*np.kron(I, projector(minus))
        assert norm(prop(h+v, period)-expected) < 3e-14
        assert abs(read(rho, h+v, period)[i, i]-1.) < 2e-14
        assert norm(read(rho, h+v, 2*period)-projector(z)) < 2.e-14
        assert norm(comm(h, rho)) == 0.
        assert norm(comm(h+v, rho)) > .1
    coef = (gaps[1]-gaps[0])*g*g/12
    d = meter(comm(v, comm(h1-h0, comm(v, rho))))
    assert abs(sum(abs(np.linalg.eigvalsh(d)))/12-coef) < 1.e-13
    for t in (.006, .02, .03):
        ratio = distance(read(rho, h0+v, t), read(rho, h1+v, t))/(t**3*coef)
        assert abs(ratio-1.) < .001
    print("Two-qubit autonomous writing, opposite at 4pi, blank at 8pi.")
    print("Sharp stationary cubic coefficient %.9f." % coef)


def packets(m, angle):
    # P = 1. The two hidden generators have equal free channels at t=1.
    d = 3*m
    c = 2*angle
    k = np.arange(1, d+1)
    u = np.zeros(d)
    u[m:2*m] = np.sqrt(8/(3*(m+1))) * np.sin(np.arange(1, m+1)*pi/(m+1))**2
    assert abs(np.linalg.norm(u)-1.) < 1.e-13
    u2 = np.convolve(u, [-1., 2., -1.])
    s = sin(pi/(m+1))
    assert abs(np.linalg.norm(u2)-4/sqrt(3)*sqrt(m/(m+1))*s*s) < 1.e-12
    mu = s*s/sqrt(3)
    e = c*mu*(1+c*pi/2) + 2*c*c/(pi*pi*m*m)
    f = k[:, None]-k[None, :]
    field = -2j*np.sin(pi*f/2)/(pi*pi*np.maximum(f*f, 1))
    assert norm(field - field.conj().T) < 5.e-13
    tgrid = np.array([.9, .95, 1., 1.05, 1.1])
    om = pi*(d-1)
    reads = []
    totalcost = 0.
    hs = [pi*(k-1), pi*(d-k)]
    assert max(abs(np.exp(-1j*(hs[0]-hs[1]))-(-1)**(d-1))) < 3.e-12
    for sign, free in zip([1., -1.], hs):
        cost = norm(1j*c*(free[:, None]-free[None, :])*field)
        assert cost < c+1.e-12
        totalcost += cost
        branches = []
        for zval in [1., -1.]:
            # Conditional hidden evolution, no projection or applied gate.
            w, U = np.linalg.eigh(np.diag(free)+zval*c*field)
            amps = U.conj().T @ u
            full = U @ (amps[:, None]*np.exp(-1j*np.outer(w, tgrid)))
            moving = np.exp(1j*np.outer(free, tgrid))*full
            ideal = np.exp(-1j*zval*sign*c/4)*u
            for j, t in enumerate(tgrid):
                assert np.linalg.norm(moving[:, j]-ideal) <= e+c*(abs(t-1)*sqrt(mu)+(t-1)**2/2)+1e-12
            branches.append(full)
        states = np.stack(branches, axis=2)/sqrt(2)
        reading = [M.T @ M.conj() for M in states.transpose(1, 0, 2)]
        reads.append(reading)
        if abs(angle-pi/2) < 1.e-10:
            for t, out in zip(tgrid, reading):
                actual = np.trace(out @ (I-sign*Y)/2).real
                upper = (e + c*(abs(t-1)*sqrt(mu)+(t-1)**2/2))**2
                assert actual <= upper+5.e-12
    dist = distance(reads[0][2], reads[1][2])
    observed = asin(min(1., dist))
    assert observed <= totalcost*(1/4-1/(8*om*om))+1.e-8
    if e < 1.:
        assert observed >= angle-4*asin(e/2)-1.e-9
    wrong = max(np.trace(a[2] @ (I-sign*Y)/2).real for sign, a in zip([1., -1.], reads))
    return angle-observed, wrong, e


if __name__ == "__main__":
    assert __debug__
    adversarial()
    exact()
    print("Clock dimension, subcritical angular deficit, threshold error, certified upper error")
    for m in (4, 8, 16, 32, 64, 96):
        gap, _, _ = packets(m, 1.)
        _, wrong, e = packets(m, pi/2)
        print("%3d  %.8f  %.3e  %.3e" % (3*m, gap, wrong, min(e*e, 1.)))
    print("Twelve finite packets, each evolved at five times under both hypotheses.")
    print("Theoretical examples. No measurement data.")
