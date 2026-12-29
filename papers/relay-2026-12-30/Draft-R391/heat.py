"""R391. Local sign tests on two copies. NumPy only. Synthetic data."""

import os

for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[variable] = "1"

from fractions import Fraction
from itertools import combinations, product

import numpy as np


I = np.eye(2)
P = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
Q = sum(np.kron(p, p) for p in P)


def swap(n, i, j):
    d = 2**n
    return np.eye(d).reshape([2] * (2 * n)).swapaxes(i, j).reshape(d, d)


def projectors(n):
    F = swap(2*n, 0, n)
    return tuple((np.eye(len(F)) + s*F) / 2 for s in (1, -1))


def spectral(H, f):
    e, v = np.linalg.eigh(H)
    return (v * f(e)) @ v.T.conj()


def gibbs(H, beta):
    r = spectral(H, lambda e: np.exp(-beta*e))
    return r / r.trace()


def joint(rho, projectors, W):
    """Four unconditioned joint weights, using the actual projective update."""
    out = np.empty((2, 2))
    R = np.kron(rho, rho)
    for i, j in product(range(2), repeat=2):
        K = projectors[j] @ W @ projectors[i]
        out[i, j] = np.trace(K @ R @ K.T.conj()).real
    return out


def probabilities(rho, H, t):
    n = int(np.log2(len(H)))
    U = spectral(H, lambda e: np.exp(-1j*e*t))
    a = joint(rho, projectors(n), np.kron(U, U))
    assert abs(a.sum()-1) < 1e-11 and a.min() >= -1e-13
    return a


def operators():
    """Integer-scaled identities. All entries are exact small integers."""
    M = (np.kron(Q, np.eye(4)) + np.kron(np.eye(4), Q)).real.astype(np.int64)
    s = np.array([0, 1, -1, 0], dtype=np.int64)
    v = np.kron(s, s).reshape(2, 2, 2, 2).swapaxes(1, 2).reshape(-1)
    w = np.kron(Q.real.astype(np.int64), np.eye(4, dtype=np.int64)) @ v
    A, B = (swap(4, i, i+2).astype(np.int64) for i in range(2))
    J = np.eye(16, dtype=np.int64)
    K = (J-A) @ M @ (J+A)
    assert np.array_equal(K.T @ K, 16*((J+A) @ (J-B) + np.outer(w, w)))
    assert np.array_equal(K @ K.T, 16*(2*(J-A) + 2*np.outer(v, v)))
    print("Both local transition operators agree exactly (integer matrices).")


def dimer():
    F = swap(4, 0, 2)
    E = swap(4, 1, 3)
    print("Dimer. c, simultaneous swap product, p(+-), p(-+) at |g|t = pi/8")
    for c, expected in ((-0.5, 137), (0.5, 89)):
        rho = (np.eye(4)+c*Q/3) / 4
        g = -np.sign(c)
        beta = np.log(3*(1-c)/(3+c)) / (4*g)
        assert beta > 0 and np.allclose(rho, gibbs(g*Q, beta))
        a = probabilities(rho, g*Q, np.pi/8)
        static = np.trace(np.kron(rho, rho) @ F @ E).real
        assert np.allclose([static, a[0, 1], a[1, 0]], [13/48, expected/768, 109/768])
        print(f"{c:+.1f}", *(str(Fraction(float(x)).limit_denominator(10000))
                             for x in (static, a[0, 1], a[1, 0])))
        assert np.allclose(a, probabilities(rho, -g*Q, np.pi/8))
    print("Holding the state fixed and reversing the Hamiltonian preserves all four weights.")


def leaves():
    singlet = np.array([0, 1, -1, 0])/np.sqrt(2)
    bell = np.stack([singlet]+[np.kron(p, I) @ singlet for p in P], axis=1)
    G = np.kron(Q, np.eye(4)) + np.kron(np.eye(4), Q)
    # Local tests with an unpolarized leaf and a polarized neighbour.
    for r in ([.34, .23, .22, .21], [.18, .26, .27, .29]):
        y = .27
        rho = (bell * r) @ bell.T.conj() + y*np.kron(I, P[1])/4
        assert np.linalg.eigvalsh(rho).min() > 0
        a = joint(rho, projectors(2), G)
        expect = [1+8*r[0]**2-y*y/2, 1+2*np.dot(r, r)-y*y/2]
        assert np.allclose([a[0, 1], a[1, 0]], expect, atol=1e-12, rtol=0)
    print("Both local formulas checked with a polarized neighbour.")
    print("Three sites. g, beta, exact coefficient, finite contrast/t^2 at t=0.001")
    for g, beta in product((1, -1), (.1, .7, 2.0)):
        B = sum(w*np.kron(p, p) for w, p in zip((.45, -.8, 1.2), P))
        H = g*np.kron(Q, I) + np.kron(I, B)
        rho = gibbs(H, beta)
        pair = np.trace(rho.reshape(4, 2, 4, 2), axis1=1, axis2=3)
        r = np.diag(bell.T.conj() @ pair @ bell).real
        exact = 2*g*g*(4*r[0]**2 - np.dot(r, r))
        t = 1.e-3
        a = probabilities(rho, H, t)
        num = (a[0, 1]-a[1, 0]) / t**2
        assert abs(num-exact) < 5e-5 and num*g > 0
        print(f"{g:+d} {beta:.1f} {exact:+.7f} {num:+.7f}")


def lines():
    H = np.kron(Q, I) + 2*np.kron(I, Q)
    levels = np.array([-3-2*np.sqrt(3), -3+2*np.sqrt(3), 3.])
    assert np.allclose(np.linalg.eigvalsh(H), np.repeat(levels, [2, 2, 4]))
    edges = list(combinations(range(3), 2))
    gaps = [(levels[j]-levels[i]) for i, j in edges]
    omega = np.array(sorted(set(round(abs(g+h), 12) for g, h in
                        product([0]+gaps+[-x for x in gaps], repeat=2))))
    for g in gaps:
        pairs = [(i, j, k, l) for i, j, k, l in product(range(3), repeat=4)
                 if abs(levels[j]-levels[i]+levels[l]-levels[k]-2*g) < 1.e-7]
        assert len(pairs) == 1
    times = np.arange(64)*.15
    M = np.cos(np.outer(times, omega))
    assert np.linalg.cond(M) < 10

    def measured(rho):
        weights = np.array([probabilities(rho, H, t) for t in times])
        corr = weights[:, 0, 0]+weights[:, 1, 1]-weights[:, 0, 1]-weights[:, 1, 0]
        fit = np.linalg.lstsq(M, corr, rcond=None)[0]
        assert np.max(abs(M@fit-corr)) < 1.e-7
        return np.array([fit[np.argmin(abs(omega-2*g))] for g in gaps])

    trace = measured(np.eye(8)/8)
    assert trace.min() > 1.e-4
    print("Three-site line test. Edges in increasing order 12, 13, 23.")
    print("Tracial cosine coefficients:", *(f"{x:.8f}" for x in trace))
    A = np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]])
    for theta in (.2, -.2, None):
        if theta is not None:
            rho = gibbs(H, theta)
        else:
            # Passive, normalized per eigenvector with degeneracies 2, 2, 4.
            rho = spectral(H, lambda e: np.interp(e, levels, [.23, .17, .05]))
        raw = measured(rho)
        r = 2*raw/(8**2*trace)
        p = np.sqrt(np.linalg.solve(A, r))
        assert np.max(abs(p-spectral_populations(rho, H, levels))) < 1.e-7
        slopes = -np.diff(np.log(p))/np.diff(levels)
        if theta is not None:
            assert np.max(abs(slopes-theta)) < 1.e-7
        else:
            assert abs(slopes[0]-slopes[1]) > .1
        print(f"theta={str(theta):5s}  p =", *(f"{x:.7f}" for x in p),
              " slopes =", *(f"{x:+.6f}" for x in slopes))


def spectral_populations(rho, H, levels):
    e, U = np.linalg.eigh(H)
    diagonal = np.diag(U.T.conj() @ rho @ U).real
    return np.array([np.mean(diagonal[np.isclose(e, E)]) for E in levels])


if __name__ == "__main__":
    operators()
    dimer()
    leaves()
    lines()
