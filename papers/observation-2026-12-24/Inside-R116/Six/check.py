"""Six directions, with and without exact agreement. Run with assertions."""
from fractions import Fraction as F

import numpy as np


AXES = np.eye(3)
RAYS = np.vstack((AXES, (AXES + np.roll(AXES, -1, axis=0)) / np.sqrt(2.)))
BOUND = 5.


def coeff(e):
    pairs = 2 * e * np.roll(e, -1)
    return np.r_[e * (2 * e - e.sum()), pairs]


def exact():
    # A nonzero drift and a nonsymmetric B. H changes field scales.
    H = np.diag([F(2), F(1)])
    W = np.diag([F(1, 2), F(1)])
    A = H @ H
    I = np.diag([F(1), F(1)])
    count = 0
    for e in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0),
              (0, 1, 1), (1, 0, 1), (-2, 1, 5), (3, -4, 1)]:
        x, y, z = map(F, e)
        u = (2*x + y - z) / 7
        g = u*u + x*x + 2*y*y + 3*z*z + x*z
        v = (x - 3*y + z) / 5
        Om = np.array([[0, v], [-v, 0]], dtype=object)
        B = u*I + H @ Om @ W
        C = W @ (g*I - Om @ Om) @ W
        M = np.block([[B, A], [C, B.T]])
        N = M - u*np.eye(4, dtype=object)
        assert np.trace(M) == 4*u
        assert np.array_equal(N @ N, g*np.eye(4, dtype=object))
        assert np.array_equal(C - B.T @ W @ W @ B, (g-u*u)*(W @ W))
        for lam in [F(-1), F(0), F(2, 3)]:
            P = (lam*I-B.T) @ W @ W @ (lam*I-B) - C
            assert np.array_equal(P, ((lam-u)**2-g)*(W @ W))
        count += 1
    print("Exact tilted square, Schur and pencil tests on", count, "covectors.")

    # Ignore the last ray (x+z). All five remaining rays miss h=2xz.
    def hidden(e):
        x, y, z = map(F, e)
        q, u, h = x*x+y*y+z*z, (x-z)/5, 2*x*z
        C = (u*u+q)*I + (h/4)*np.diag([F(1), F(-1)])
        return (max(C.diagonal())-min(C.diagonal()))/q

    first = [(1,0,0), (0,1,0), (0,0,1), (1,1,0), (0,1,1)]
    splits = [hidden(e) for e in first + [(1,0,1)]]
    assert splits == [0, 0, 0, 0, 0, F(1,2)]
    print("Exact squared splits for unit length =", *splits)


def symmetric(M):
    return (M + M.T)/2


def family(n, rng, amp):
    # Start on a tilted shared cone and perturb both blocks independently.
    H = np.diag(rng.uniform(.86, 1.16, n))
    W = np.linalg.inv(H)
    A = H @ H
    drift = rng.uniform(-.14, .14, 3)
    shape = rng.normal(size=(3, 3))
    shape = np.eye(3) + .06 * shape.T @ shape
    raw = rng.normal(size=(3, n, n))
    skew = .04*(raw-raw.transpose(0, 2, 1))
    dB = rng.normal(size=(3, n, n))
    dC = rng.normal(size=(3, 3, n, n))
    I = np.eye(n)
    Z = np.zeros_like(I)
    J = np.block([[Z, I], [I, Z]])

    def data(e):
        Om = np.einsum("i,ijk->jk", e, skew)
        u = e @ drift
        g = e @ shape @ e + u*u
        B = u*I + H @ Om @ W + amp*np.einsum("i,ijk->jk", e, dB)
        C = W @ (g*I - Om @ Om) @ W
        C += amp*symmetric(np.einsum("i,j,ijkl->kl", e, e, dC))
        K = np.block([[C, B.T], [B, A]])
        M = J @ K
        L = np.linalg.cholesky(K)
        lam = np.linalg.eigvalsh(L.T @ J @ L)
        assert np.sum(lam > 0) == n
        center = lam.mean()
        gtrue = np.mean((lam-center)**2)
        R = (M-center*np.eye(2*n)) @ (M-center*np.eye(2*n))-gtrue*np.eye(2*n)
        AS = A @ (C-B.T @ np.linalg.solve(A,B))
        assert np.allclose(AS, (gtrue-center**2)*I + R[:n,:n]
                           - R[:n,n:] @ np.linalg.solve(A,B), atol=1e-12)
        return np.linalg.eigvalsh(K), lam, center, gtrue, R[:n]

    return data


def trial(n, rng, amp, count=48):
    data = family(n, rng, amp)
    Kvals, lam, centers, g, rows = map(np.asarray, zip(*(data(e) for e in RAYS)))
    alpha, beta = Kvals.min(), Kvals.max()
    kappa = beta / alpha
    square = (lam-centers[:, None])**2
    eps = np.ptp(square, axis=1).max()
    rho = BOUND*np.sqrt(kappa)*eps
    E = rho*np.sqrt(1+BOUND*kappa)
    safety = rho*np.sqrt(1+(BOUND*kappa)**2)
    # Reconstruct g - u^2 entirely from the six measurements.
    vals = g - centers**2
    G = np.diag(vals[:3])
    for i in range(3):
        j = (i + 1) % 3
        G[i,j] = G[j,i] = vals[i+3] - (vals[i]+vals[j])/2
    gap = np.linalg.eigvalsh(G).min()
    assert gap > max(safety, E)
    if amp == 0:
        assert eps < 1e-12
    worst = 0.
    eta = 1e-5
    noisy = lam + rng.uniform(-eta, eta, lam.shape)
    chat = noisy.mean(axis=1)
    ghat = ((noisy-chat[:,None])**2).mean(axis=1)
    for e in rng.normal(size=(count,3)):
        e = e / np.linalg.norm(e)
        L = coeff(e)
        assert abs(L).sum() <= BOUND+1e-12
        assert np.allclose(np.outer(e,e), RAYS.T @ np.diag(L) @ RAYS, atol=1e-13)
        t = L * (RAYS @ e)
        _, eig, u, z, row = data(e)
        assert abs(u-t @ centers) < 1e-12 and abs(z-L @ g) < 1e-12
        assert abs(u-t @ chat) <= BOUND * eta
        assert abs(z-L @ ghat) <= BOUND*2*eta*(4*beta+2*eta)
        assert abs(z-u**2 - e @ G @ e) < 1e-12
        assert np.linalg.norm(row, 2) <= rho+1e-12
        assert np.allclose(row[:,:n], np.einsum("s,sij->ij", L, rows[:,:,:n]), atol=1e-12)
        assert np.allclose(row[:,n:], np.einsum("s,sij->ij", t, rows[:,:,n:]), atol=1e-12)
        residual = abs((eig-u)**2-z).max()
        worst = max(worst, residual)
        assert residual <= E+1e-12
        assert abs(eig-u-np.sign(eig)*np.sqrt(z)).max() <= E/np.sqrt(z)+1e-12
    return worst, E


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    exact()
    rng = np.random.default_rng(11606)
    for n in range(2, 6):
        trial(n, rng, 0.)
        for _ in range(8):
            trial(n, rng, rng.uniform(1e-7, 2e-6))
    print("36 symbols, 6 samples each and 1728 additional directions passed.")
    print("Positive energy certificates and noisy mean and quadratic bounds passed.")
    worst, bound = trial(3, rng, 1e-6)
    print(f"Additional example, largest tested squared residual {worst:.6g}")
    print(f"All-direction analytic upper bound for that example {bound:.6g}")
