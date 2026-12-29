"""Finite-sector exchange response. Exact operator identities tested in floating point.
No measured data. Uses Python with NumPy only.
"""
from itertools import combinations
from math import pi, sin, sqrt, cos
import numpy as np


def error(g, G, tau, lamN, ratio=1.):
    """Upper bound for the dimensionless signal, ratio = alpha / lambda."""
    a = 128 / 3 * abs(g) * G * sqrt(ratio) * tau**1.5
    b = 32 / 3 * abs(g) * sqrt(G / lamN) * tau**1.5
    c = 128 * g**2 * G * tau * (sqrt(tau / lamN) + sqrt(G))**2
    return a+b+c


def test(name, Q, w):
    n = len(Q)
    B = np.diag(Q.sum(axis=1))-Q
    G = np.diag(np.linalg.pinv(B)).max()
    c = n/(n-1)
    w = np.array(w)/max(abs(np.array(w)))
    lam = w@B@w/(w@w)
    assert lam > 0 and np.linalg.norm(B@w-lam*w) < 1.e-11
    alpha = max((Q*(w[:, None]-w)**2).sum(axis=1))/2
    # Use the full fixed-charge Hilbert space with n/2 spins of each sign.
    labels = list(combinations(range(n), n//2))
    dim = len(labels)
    z = np.asarray([[1 if i in block else -1 for i in range(n)]
                    for block in labels], float)
    label = {tuple(x): j for j, x in enumerate(z)}
    ident = np.eye(dim)
    K = {}
    H = np.zeros_like(ident)
    D = np.zeros_like(ident)
    local = np.zeros((n, dim, dim))
    for i, j in combinations(range(n), 2):
        swap = z.copy()
        swap[:, [i, j]] = z[:, [j, i]]
        P = ident[[label[tuple(x)] for x in swap]]
        k = K[i, j] = ident-P
        H += Q[i, j]*k
        D += k/n
        local[i] += k/n
        local[j] += k/n
    source = np.argmax(abs(w))
    F = np.diag(z[:, source])
    Z = [np.diag(a) for a in z.T]
    Zw = np.diag(z@w)
    beta = [(a+a@D-D@a)/2 for a in Z]
    bw = sum(w[i]*beta[i] for i in range(n))
    init = np.ones(dim)/sqrt(dim)
    assert np.linalg.norm(H@init) < 1.e-12
    assert np.linalg.norm(H@D-D@H) < 1.e-11
    assert np.linalg.norm(z.T@z/dim-c*(np.eye(n)-1/n)) < 1.e-11
    assert np.linalg.norm(H@z-z@B) < 1.e-11
    assert np.linalg.norm(bw@init) < 1.e-12
    # Full-operator checks for the residual and drive.
    residual = bw@H-H@bw-lam*bw
    comm = bw@F-F@bw
    expected = w[source]*ident+F@Zw/n
    rex = np.zeros_like(ident)
    for (i, j), k in K.items():
        term = -(beta[i]-beta[j])@(2*ident-k)
        assert np.linalg.norm(k@term-2*term) < 1.e-11
        rex += Q[i, j]*(w[i]-w[j])*term
        if source in (i, j):
            other = i+j-source
            expected -= (2/n)*(w[source]-w[other])*k
    assert np.linalg.norm(comm-expected) < 1.e-11
    assert np.linalg.norm(residual-rex) < 1.e-11
    assert abs(init@comm@init-c*w[source]) < 1.e-12
    # Spectral formula for the exact first derivative at every site.
    energies, evec = np.linalg.eigh(H)
    for tt in (0., .2, 1.7, 5.):
        s = evec @ np.diag(np.sin(energies*tt)) @ evec.T
        rate, W = np.linalg.eigh(B)
        target = W @ np.diag(np.sin(rate*tt)) @ W.T
        assert np.linalg.norm(z.T@s@z/dim-c*target) < 1.e-11
    peak = []
    steps = 0
    for g in (1/1024, .03, -.03, .25):
        val, U = np.linalg.eigh(H-g*F)
        state = U.T@init
        for tau in (.125, .8, pi/2, pi, 4., 2*pi):
            t = tau/lam
            psi = U @ (np.exp(-1j*t*val)*state)

            def mean(A):
                return psi.conj()@A@psi

            E = mean(H).real
            d = mean(D).real
            peak_local = max(mean(a).real for a in local)
            assert abs(E-g*mean(F)) < 1.e-11
            assert E <= 8*g*g*G+1.e-11
            assert d <= 16*g*g*G*t+1.e-11
            assert peak_local <= 32*g*g*G*(sqrt(t/n)+sqrt(G))**2+1.e-11
            assert abs(mean(residual)) <= 64*g*g*G*sqrt(alpha*t)+1.e-11
            assert abs(mean(comm)-c*w[source]) <= (
                4*sqrt(max(0., d)/n)+4*peak_local+1.e-11)
            signal = lam*mean(Zw).real/(2*g)
            mag = c*(1-cos(tau))*w[source]
            assert abs(signal-mag) <= error(g, G, tau, lam*n, alpha/lam)+1.e-9
            assert mean(Zw@Zw).real <= 8*(d+1)*(w@w)+1.e-9
            if tau == pi:
                peak.append(signal/w[source])
            steps += 1
    print("%s: %d sites, sector %d, %d steps, normalized peaks %.6f %.6f %.6f %.6f" %
          (name, n, dim, steps, *peak))
    # The maximally mixed state of this same sector has identical one-site
    # marginals, and commutes with every Hamiltonian restricted to the sector.
    assert np.max(abs(z.mean(axis=0))) == 0.
    mixed = ident/dim
    assert abs(np.trace(mixed@Zw)) < 1.e-12
    assert np.linalg.norm(mixed@(H-.25*F)-(H-.25*F)@mixed) < 1.e-12


def examples():
    # Double edges account for the two neighbours at period 2.
    q = np.array([[2. if (i ^ j).bit_count() == 1 else 0. for j in range(8)]
                  for i in range(8)])
    test("Cube", q, [(-1)**i for i in range(8)])
    q = np.roll(np.eye(8), 1, axis=0)
    test("Ring", q+q.T, np.cos(2*pi*np.arange(8)/8))
    x = np.arange(36).reshape(6, 6)%7/8
    q = x+x.T
    np.fill_diagonal(q, 0.)
    _, W = np.linalg.eigh(np.diag(q.sum(axis=1))-q)
    test("Irregular", q, W[:, 1])
    print("Operator, response kernel, energy, defect, nonlinear and readout checks passed.")


def bounds():
    g = 1/1024
    print("Upper errors using G<=1, lambda*N>=64, |g|=1/1024.")
    print("pi/2: %.6f    pi: %.6f    2pi: %.6f" %
          tuple(error(g, 1, tau, 64) for tau in (pi/2, pi, 2*pi)))
    assert error(g, 1, pi, 64) < .25
    assert error(g, 1, 2*pi, 64) < .7
    print("3D spectral calculations only, no full-state simulation in these rows.")
    print("L, diagonal Green, half-period, peak bound, return bound, peak variance bound")
    for L in (4, 8, 16, 32, 64, 128):
        e = 4*np.sin(np.pi*np.arange(L)/L)**2
        lam = e[1]
        gap = e[:, None, None]+e[None, :, None]+e[None, None, :]
        gap[0, 0, 0] = np.inf
        n = L**3
        G = (1/gap).mean()
        assert G <= .75+pi*pi/(48*L) < 1
        assert lam*n >= 64
        var = lam*lam*n/g**2+16*lam*n*G*pi
        print("%3d  %.6f  %10.5f  %.6f  %.6f  %.2f" %
              (L, G, pi/lam, error(g, G, pi, lam*n),
               error(g, G, 2*pi, lam*n), var))
    print("All values are theoretical.")


if __name__ == "__main__":
    assert __debug__
    examples()
    bounds()
