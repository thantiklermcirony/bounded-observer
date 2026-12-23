"""Make and evolve the single eight-qubit PSD body. This is a numerical cross-check."""
import numpy as np
from certify import D, K, TURNS, words, fixed_matrix, support

T = TURNS*np.pi
DIM = 256
PAIR = [0, 0, 1, 1]


def index(stage, j, m, r, syndrome):
    # Two stage bits, pair label, two sign carriers, syndrome and two spare bits.
    return (stage << 6) | (j << 5) | (m << 4) | (r << 3) | (syndrome << 2)


def labels():
    slots = [index(0, 0, 0, 0, 0)]
    for i in range(4):
        x, j = i % 2, PAIR[i]
        slots.extend([index(1, j, 0, x, 0), index(2, j, x, x, 0), index(3, j, 0, x, 0)])
    for i in range(4):
        x, j = i % 2, PAIR[i]
        if x == 0:
            slots.append(index(2, j, 0, 0, 1))
        slots.append(index(3, j, 0, x, 1))
    assert len(set(slots)) == len(slots) == len(words())
    return slots


def build():
    nodes = support()
    C = np.asarray(fixed_matrix(nodes), dtype=float)/D
    w = np.linalg.solve(C, np.eye(len(C))[:, 0])
    eigvals = np.full(DIM, 136.0)
    eigvals[:len(nodes)] = (np.asarray(nodes)/50)**2
    amplitude = np.zeros(DIM)
    amplitude[:len(nodes)] = np.sqrt(w)
    energies = np.sqrt(np.array(K)[None, :]+eigvals[:, None])
    orbit = amplitude[:, None]*np.exp(-1j*T*energies@np.array(words()).T)
    gram_error = np.linalg.norm(orbit.conj().T@orbit-np.eye(orbit.shape[1]), 2)
    assert gram_error < 1e-10
    u, r = np.linalg.qr(orbit, mode="complete")
    diagonal = np.diag(r)
    u[:, :len(diagonal)] *= diagonal/abs(diagonal)
    slots = labels()
    basis = np.empty_like(u)
    basis[:, slots + sorted(set(range(DIM))-set(slots))] = u
    assert np.max(abs(basis[:, slots]-orbit)) < 1e-10
    # This is the same matrix for all source values.
    A = (basis.conj().T * eigvals) @ basis
    return A, gram_error


def check():
    A, gram_error = build()
    levels, u = np.linalg.eigh(A)
    assert levels.min() > .08999 and levels.max() < 484.00001
    assert np.max(abs(A-A.conj().T)) < 1e-10
    eye = np.eye(DIM)
    X_M = eye[np.arange(DIM)^16]
    X_R = eye[np.arange(DIM)^8]
    M_squared = 136*eye-120*X_M
    perturbation = np.linalg.eigvalsh(A-M_squared)
    assert perturbation[0] < 0 < perturbation[-1]
    ready = eye[:, 0]
    U, H = {}, {}
    for k in K:
        # Recover each square root directly by diagonalizing the shared A.
        energies = np.sqrt(levels+k)
        H[k] = (u*energies) @ u.conj().T
        U[k] = (u*np.exp(-1j*T*energies)) @ u.conj().T
        assert np.max(abs(H[k]@H[k]-A-k*eye)) < 1e-9
    errs = []
    def compare(y, stage, j, m, r, syndrome):
        target = eye[:, index(stage, j, m, r, syndrome)]
        errs.append(np.linalg.norm(y-target))
        assert errs[-1] < 1e-9

    for i, k in enumerate(K):
        j, x = PAIR[i], i % 2
        step = U[k]
        first = step@ready
        compare(first, 1, j, 0, x, 0)
        shifted = X_R@first
        assert np.linalg.norm(shifted-U[K[i^1]]@ready) < 1e-9
        # Check spectral probabilities before and after the early fault.
        prob = lambda v: abs(u.conj().T@v)**2
        assert np.sum(abs(prob(first)-prob(shifted))) < 1e-9
        second, alert = step@first, step@shifted
        compare(second, 2, j, x, x, 0)
        compare(alert, 2, j, 0, 0, 1)
        compare(step@second, 3, j, 0, x, 0)
        compare(step@alert, 3, j, 0, x, 1)
        overwritten = X_M@X_R@second
        assert np.sum(abs(prob(second)-prob(overwritten))) < 1e-9
        compare(step@overwritten, 3, j, 0, 1-x, 1)
    for law in [{0:.4, 105:.6}, {33:.875, 273:.125}]:
        mean = sum(p*H[k][0, 0].real for k, p in law.items())
        second = sum(p*(A[0, 0].real+k) for k, p in law.items())
        assert abs(mean-13) < 1e-9 and abs(second-199) < 1e-9
    print("Single PSD body, dimension 256, spectral range [0.09, 484].")
    print("Initial moments 13 and 199 passed for both weighted priors.")
    print("24 state comparisons passed, including the late overwrites.")
    print("Gram and trajectory errors both below 1e-9.")
    print("Early and late changes preserve the measured energy distributions.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    check()
