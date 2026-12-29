"""R396 two-setting single-site response checks. Python 3 and NumPy.
Synthetic, exact-input calculations. Normalized HS norm. No matrix logarithms.
"""
from functools import lru_cache, reduce
from itertools import product
from math import atan2, cos, pi, sin, sqrt
import os
for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np

I = np.eye(2, dtype=complex)
P = np.array([I[::-1], [[0, -1j], [1j, 0]], np.diag([1, -1])])
X, Y, Z = P
words = lambda letters: reduce(np.kron, letters)
hs = lambda a: np.linalg.norm(a)/sqrt(len(a))


@lru_cache(None)
def basis(n):
    full = np.array([words(seq) for seq in product([I, X, Y, Z], repeat=n)][1:])
    local = np.array([[words([I]*j+[p]+[I]*(n-j-1)) for p in P] for j in range(n)])
    return full, local


def fields(f):
    return np.einsum("ja,jaxy->xy", f, basis(len(f))[1])


def evolve(h, t):
    e, u = np.linalg.eigh(h)
    return (u*np.exp(-1j*t*e)) @ u.conj().T


def response(u, local):
    rotated = u @ local @ u.conj().T
    return np.einsum("jaik,jcki->jac", local, rotated).real/len(u)


def lift(m):
    """Nearest SO(3) matrix and an SU(2) lift using its invariant axis."""
    left, _, right = np.linalg.svd(m)
    r = left @ np.diag([1, 1, np.sign(np.linalg.det(left @ right))]) @ right
    axis = np.linalg.svd(r-np.eye(3))[2][-1]
    axial = np.array([r[2, 1]-r[1, 2], r[0, 2]-r[2, 0], r[1, 0]-r[0, 1]])
    angle = atan2(axis @ axial, r.trace()-1)
    v = cos(angle/2)*I - 1j*sin(angle/2)*np.einsum("j,jik->ik", axis, P)
    assert np.max(abs(response(v, P[None, :])[0] - r)) < 1e-10
    return r, v, axis


def fit(h, b, t=1.0):
    """Infer the traceless part from the two response matrices and known fields."""
    n, d = b.shape[1], len(h)
    full, local = basis(n)
    rows, targets, axes, gaps, deltas, controls = [], [], [], [], [], []
    for known in b:
        c = fields(known)
        controls.append(c)
        u = evolve(h+c, t)
        m = response(u, local)
        rotations, onsite, directions = zip(*(lift(mj) for mj in m))
        axes.append(np.array(directions))
        v = words(onsite)
        w = np.linalg.eigvals(v)
        gaps.append(np.min(abs(w[:, None]-w[None, :]) + 3*np.eye(d)))
        delta2 = (6*n - 2*np.sum(m*np.array(rotations)))/4
        # Independently check all factors and the irrelevant global phase.
        diff = u @ local @ u.conj().T - v @ local @ v.conj().T
        assert abs(delta2 - np.sum(abs(diff)**2)/(4*d)) < 1e-11
        z = np.trace(v.conj().T @ u)/d
        assert hs(u - (z/abs(z) if abs(z) else 1)*v)**2 <= delta2 + 1e-11
        # For W = V*U, delta^2 >= 2(1-|tr W/d|^2) by Pauli expansion.
        # The squared diameter of spec(W) is at most twice the unnormalized
        # sum of squared deviations about its mean.
        eig = np.linalg.eigvals(v.conj().T @ u)
        assert 2*(1-abs(z)**2) <= delta2 + 1e-11
        assert np.max(abs(eig[:, None]-eig[None, :]))**2 <= d*delta2 + 1e-10
        deltas.append(max(0., delta2))
        # Pauli words are orthonormal for tr(A*B)/d.
        defect = lambda a: a - v @ a @ v.conj().T
        rows.append(np.einsum("aij,bji->ab", full, defect(full)).real/d)
        targets.append(-np.einsum("aij,ji->a", full, defect(c)).real/d)
    mat = np.vstack(rows)
    q, _, _, sv = np.linalg.lstsq(mat, np.concatenate(targets), rcond=1e-11)
    gamma = sv[-1]
    overlap = max(abs(np.sum(axes[0]*axes[1], axis=1)))
    lower = min(gaps)*sqrt(max(0., 1-overlap))
    assert gamma + 1e-10 >= lower
    hhat = np.einsum("i,ijk->jk", q, full)
    err = hs(hhat - h + np.trace(h)/d*np.eye(d))
    denominator = gamma - 2*sqrt(d*sum(deltas))
    numerator = sqrt(sum(e*np.ptp(np.linalg.eigvalsh(hhat+c))**2
                         for e, c in zip(deltas, controls)))
    # Exact zero may be a tiny positive value after an SVD. Never divide
    # by a numerically indistinguishable zero in the singular controls.
    bound = numerator/denominator if denominator > 1e-8 else None
    if bound is not None:
        assert err <= bound + 1e-9
    assert err*(gamma-2*sqrt(d*sum(deltas))) <= numerator + 1e-9
    # Additional stress test. Product conjugations preserve each support,
    # hence the minimum-norm fit has only single-site Pauli coefficients.
    hlocal = fields(np.einsum("jaik,ki->ja", local, hhat).real/d)
    assert hs(hhat-hlocal) < 1e-8
    # Cauchy-Schwarz applied to the measured Pauli errors on these terms.
    local_num = 2*sqrt(sum(e*hs(hhat+c)**2 for e, c in zip(deltas, controls)))
    stronger = gamma - sqrt(d*sum(deltas))
    assert err*stronger <= local_num + 1e-9
    return gamma, lower, err, bound, sqrt(sum(deltas)), np.array(axes), gaps


def additive():
    rng = np.random.default_rng(396)
    count = 0
    for n in (1, 2, 3, 4):
        for trial in range(4):
            t = .4 + .37*trial
            f = rng.normal(size=(n, 3)) * (1 if trial == 0 else 24*pi)
            h = fields(f) + (trial-2)*np.eye(2**n)
            b = rng.normal(size=(2, n, 3)) * (2 if trial == 0 else 18*pi)
            gamma, low, err, _, _, axes, _ = fit(h, b, t)
            assert gamma >= low > 1e-7 and err < 1e-7
            for j in range(n):
                perp = [np.eye(3)-np.outer(a, a) for a in axes[:, j]]
                rhs = np.concatenate([-u @ y for u, y in zip(perp, b[:, j])])
                field = np.linalg.lstsq(np.vstack(perp), rhs, rcond=None)[0]
                assert np.linalg.norm(field-f[j]) < 1e-7
            count += 1
    print("Random additive systems, 1 to 4 sites, including many phase wraps")
    print(count, "stacked fits and all single-site line intersections passed at 1e-7")


def revival():
    # First control simple. Second control flips both spins, with a double spectrum.
    # In XX = +/-1 sectors, H+C2 has energy magnitudes 5*pi and 4*pi.
    h = 4*pi*np.kron(Z, Z)
    b = pi*np.array([[[0, 0, .5], [0, 0, .25]], [[1.5, 0, 0], [1.5, 0, 0]]])
    for control in b:
        c = fields(control)
        assert hs(evolve(h+c, 1)-evolve(c, 1)) < 1e-12
    gamma, _, _, _, _, axes, gaps = fit(h, b)
    assert gamma < 1e-10 and gaps[0] > 1 and gaps[1] < 1e-10
    assert np.max(abs(np.sum(axes[0]*axes[1], axis=1))) < 1e-10
    print("Hidden 4*pi ZZ, orthogonal axes, one simple and one double spectrum")
    print("Both full propagators match H = 0 at T = 1 within 1e-12")
    print("Perturb second control by eps X1. Columns eps, delta, gamma, HS error")
    for eps in (.01, .001, .0001):
        near = b.copy()
        near[1, 0, 0] += eps
        g, _, err, bound, delta, _, _ = fit(h, near)
        assert bound is None and err > 10 and delta < 2*eps
        print("%.1e  %.4e  %.4e  %.5f" % (eps, delta, g, err))
    # Simple product spectra alone cannot exclude commuting branch shifts.
    z = b.copy()
    z[1] = 1.12*z[0]
    h = pi*np.kron(Z, Z)
    for c in map(fields, z):
        assert hs(evolve(h+c, 1)+evolve(c, 1)) < 1e-12
    gamma, _, _, _, _, _, gaps = fit(h, z)
    assert gamma < 1e-10 and min(gaps) > .1
    print("Parallel controls, both spectra simple. Hidden pi ZZ differs only by phase")
    # Conversely a direct stacked test can succeed when a spectral gap vanishes.
    b[1] = np.array([[.7, 0, 0], [.35, 0, .35*sqrt(3)]])
    gamma, low, err, _, _, _, gaps = fit(np.zeros_like(h), b)
    assert low < 1e-10 and gamma > .1 and err < 1e-10 and gaps[1] < 1e-10
    print("One double spectrum with changed axes, positive stacked gamma %.6f" % gamma)


def robust():
    rng = np.random.default_rng(3961)
    print("Random interacting perturbations. Columns n, amplitude, gamma, lower, error, bound")
    for n in (2, 3, 4):
        d = 2**n
        f = rng.normal(size=(n, 3))*.2
        b = np.zeros((2, n, 3))
        b[0, :, 2] = b[1, :, 0] = pi/2**np.arange(1, n+1)
        b -= f
        a = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
        a += a.conj().T
        a -= np.trace(a)/d*np.eye(d)
        for eps in (1e-5, 1e-3, 1e-2):
            gamma, low, err, bound, _, _, _ = fit(fields(f)+eps*a/hs(a), b)
            assert bound is not None and 0 < err <= bound
            print("%d  %.1e  %.5f  %.5f  %.4e  %.4e" %
                  (n, eps, gamma, low, err, bound))
    for n in (2, 3):
        d = 2**n
        for index in range(32):
            a = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
            a += a.conj().T
            h = fields(rng.normal(size=(n, 3))) + (10**(index % 8 - 5))*a/hs(a)
            fit(h, rng.normal(size=(2, n, 3)), .8)
    print("64 additional random field / interaction checks passed")
    print("Pauli-weight diameter and local numerator inequalities checked in every fit")


if __name__ == "__main__":
    additive()
    revival()
    robust()
