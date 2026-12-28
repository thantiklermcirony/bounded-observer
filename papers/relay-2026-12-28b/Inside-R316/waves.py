"""Layered fixed-count Maxwell photons. Python 3 + NumPy, no other files.

The calculation builds the forward-difference curl directly. Its nonzero
singular values after weighting are the frequencies. No static flux mode is
counted as an incident photon.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
from math import pi
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def spectrum(weights, vector):
    """Column order E1 E2 E3 B1 B2 B3. Bloch phase per lattice site."""
    L = len(weights)
    I = np.eye(L)
    S = np.roll(I, -1, axis=0)
    T = [S, I, I]
    x, y, z = [T[i]*np.exp(1j*vector[i])-I for i in range(3)]
    Z = np.zeros_like(I)
    curl = np.block([[Z, -z, y], [z, Z, -x], [-y, x, Z]])
    a, b = np.sqrt(weights[:, :3].T.ravel()), np.sqrt(weights[:, 3:].T.ravel())
    return np.linalg.svd(b[:, None]*curl*a, compute_uv=False)


def bloch(weights, copies):
    L = len(weights)
    k = 2*pi/(L*copies)
    vals = []
    for axis in range(3):
        freq = spectrum(weights, k*np.eye(3)[axis])
        assert freq[2*L] < 1.e-12 < freq[2*L-1]
        vals.append((freq[2*L-2:2*L][::-1]/k)**2)
    return np.array(vals)


def effective(weights):
    assert weights.shape[1] == 6 and np.all(weights > 0.)
    M = 1/(1/weights).mean(axis=0)
    M[::3] = weights[:, ::3].mean(axis=0)
    return M


def pairs(m):
    return np.array([sorted((m[i]*m[3+j], m[j]*m[3+i]))
                     for i, j in ((1, 2), (0, 2), (0, 1))])


def check_periods():
    for L in (1, 2, 3, 5, 8, 13):
        n, j = np.arange(L)[:, None], np.arange(6)[None, :]
        weights = .43+((7*n*n+3*j*n+13*j+4*n) % 31)/23
        zeros = spectrum(weights, np.zeros(3))
        assert np.count_nonzero(zeros > 1.e-12) == 2*(L-1)
        prediction = pairs(effective(weights))
        err = np.max(abs(bloch(weights, 4096)-prediction))
        assert err < 5.e-6
        x, y, z = vector = np.array([1., -2., 3.])
        k = 2*pi/(L*8192)
        cross = np.array([[0., -z, y], [z, 0., -x], [-y, x, 0.]])
        eff = np.sqrt(effective(weights))
        reduced = eff[3:, None]*cross*eff[None, :3]
        pred = np.linalg.svd(reduced, compute_uv=False)[:2]**2
        observed = (spectrum(weights, k*vector)[2*L-2:2*L]/k)**2
        assert np.max(abs(observed-pred))/np.dot(vector, vector) < 1.e-5
    print("Six positive profiles, periods 1, 2, 3, 5, 8, 13. Ranks and both branches passed.")
    print("Oblique Bloch tests in direction (1,-2,3) passed.")
    print("Period 13. Squared speeds in increasing order within each axis.")
    print("  copies     axis 1                 axis 2                 axis 3             max error")
    for copies in (8, 32, 128, 512, 2048):
        val = bloch(weights, copies)
        err = np.max(abs(val-prediction))
        print(f"{copies:8d}", "  ".join(" ".join(f"{u:.8f}" for u in row)
                                          for row in val), f"  {err:.2e}")
    print("   limit", "  ".join(" ".join(f"{u:.8f}" for u in row) for row in prediction))


def check_ledger():
    L = 9
    n, j = np.arange(L)[:, None], np.arange(6)[None, :]
    f = np.cos((j+1)*n*2*pi/L)*(j+1)/6
    h = (3*n+j+4) % 7/8-.2
    assert np.max(abs(f.mean(axis=0))) < 1.e-14
    b = h.mean(axis=0)
    b[[1, 2, 4, 5]] -= (f*f).mean(axis=0)[[1, 2, 4, 5]]
    target = 2*np.sum(b)
    def total(p):
        return np.sum(pairs(effective(1+p*f+p*p*h)))
    def second(p):
        return (total(p)+total(-p)-12)/(2*p*p)
    observed = (4*second(.002)-second(.004))/3
    assert abs(observed-target) < 2.e-9
    print(f"Quadratic sum of six squared speeds {observed:.8f}, twice the ledger {target:.8f}.")


def check_lapse():
    print("Axial cosine lapse at P=1/4. Harmonic multipliers and transverse splitting.")
    print("  period       link         face        difference     second-order split")
    for L in (4, 8, 16, 32, 64):
        f = np.sqrt(2)*np.cos(2*pi*np.arange(L)/L)
        p = .25
        g = (f+np.roll(f, -1))/2
        N, edge = 1+p*f, 1+p*g
        W = np.stack([edge, N, N, N, edge, edge], axis=1)
        u, v = 1/np.mean(1/N), 1/np.mean(1/edge)
        predicted = np.array([[u*v, u*v], [u, v], [u, v]])
        np.testing.assert_allclose(pairs(effective(W)), predicted, rtol=0, atol=1.e-14)
        loss = np.mean((f-np.roll(f, -1))**2)/4
        assert u < v and abs(loss-np.sin(pi/L)**2) < 1.e-14
        print(f"{L:8d}   {u:.9f}  {v:.9f}  {v-u:.9f}       {loss:.9f}")
        if L <= 16:
            np.testing.assert_allclose(bloch(W, 2048), predicted, rtol=0, atol=2.e-6)
    print("All comparisons passed.")


if __name__ == "__main__":
    check_periods()
    check_ledger()
    check_lapse()
