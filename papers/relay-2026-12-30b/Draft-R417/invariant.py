"""R417 Invariant.md. Synthetic finite Hamiltonians. Python 3.11 and NumPy."""
from math import pi, sqrt

import numpy as np


def close(a, b, tol=2.e-11):
    np.testing.assert_allclose(a, b, rtol=0., atol=tol)


def clock(n, spin=True):
    if spin:
        h = np.sqrt(np.arange(1, n)*np.arange(n-1, 0, -1))/2
        return np.diag(h, 1)+np.diag(h, -1)
    return np.diag(np.ones(n-1), 1)+np.diag(np.ones(n-1), -1)


def gates(s):
    # Smaller binary version of the preparation, label, write and copy.
    # Work ordering is a hidden qubit followed by two visible bits.
    I = np.eye(2)
    X = I[::-1]
    H = np.array([[1., 1.], [1., -1.]])/sqrt(2)
    c0, c1 = np.diag([1., 0.]), np.diag([0., 1.])
    copy = np.kron(c0, I)+np.kron(c1, X)
    write = np.kron((I+X)/2, np.eye(4))+np.kron((I-X)/2, np.kron(X, I))
    return (np.kron(H, np.eye(4)), np.kron(np.diag([1., s]), np.eye(4)),
            write, np.kron(I, copy))


def history(T, s):
    n = len(T)
    seq = gates(s)
    W = np.eye(n*8)
    V = np.eye(8)
    for j in range(1, n):
        if j <= 4:
            V = seq[j-1] @ V
        W[8*j:8*j+8, 8*j:8*j+8] = V
    H = W @ np.kron(T, np.eye(8)) @ W.T
    return H, W, V


def spectral(H):
    # Independent full-generator decomposition. Preserve all degeneracies.
    energies, U = np.linalg.eigh(H)
    assert np.min(energies[8::8]-energies[7:-1:8]) > 1.e-5
    blocks = np.split(U, len(H)//8, axis=1)
    return [b @ b.T for b in blocks]


def pinch(P, observable):
    return sum(p @ observable @ p for p in P)


def full(n, s, spin):
    T = clock(n, spin)
    H, W, V = history(T, s)
    P = spectral(H)
    energies, vecs = np.linalg.eigh(T)
    r = (vecs[4:]**2).sum(axis=0)
    rbar = r @ (vecs[0]**2)
    I = np.eye(len(H))
    R = np.kron(np.diag(np.arange(n) >= 4), np.eye(8))
    A = pinch(P, R)
    close(A, sum(v*p for v, p in zip(r, P)))
    close(A[0, 0], rbar)
    assert 0 < rbar <= (n-4)/(n-3)+1.e-12
    if spin and n == 8:
        close(A, I/2)
        close(np.linalg.matrix_power(A, 2), I/4)
    if spin:
        u = vecs @ (np.exp(-1j*pi*energies)*vecs[0])
        close(np.sum(abs(u[4:])**2), 1.)
    # At the initial instant the raw readiness vanishes.
    close(R[0, 0], 0.)
    for digit in range(4):
        E = np.kron(np.eye(2), np.diag(np.arange(4) == digit))
        Q = R @ np.kron(np.eye(n), E)
        F = V.T @ E @ V
        installed = W @ np.kron(np.eye(n), F) @ W.T
        close(H @ installed, installed @ H)
        close(installed[:8, :8], F)
        twirled = pinch(P, Q)
        close(twirled, A @ installed)
        close(twirled[0, 0], rbar*(digit == (0 if s == 1 else 3)))
    # A local invariant can check agreement at the end. It reads the
    # second blank's Z on entry and the two-bit Z parity after copying.
    Z = np.diag([1., -1.])
    M = np.kron(np.eye(2), Z)
    check = W @ np.kron(np.eye(n*2), M) @ W.T
    close(check[-8:, -8:], np.kron(np.eye(2), np.kron(Z, Z)))
    close(check @ H, H @ check)
    # Exact energy-shell loss and equality curve for every clock eigenstate.
    for i, (v, p) in enumerate(zip(r, P)):
        J = W @ np.kron(vecs[:, i, None], np.eye(8))
        close(J @ J.T, p)
        close(p @ R @ p, v*p)
        x = J[:, 0]
        y, z = R @ x, (I-R) @ x
        close(y @ p @ y+z @ p @ z, v*v+(1-v)**2)
        for q in np.linspace(v, 1., 11):
            state = sqrt(q/v)*y+sqrt((1-q)/(1-v))*z
            close(state @ state, 1.)
            close(state @ R @ state, q)
            close(state @ p @ state, (sqrt(q*v)+sqrt((1-q)*(1-v)))**2)
    return rbar


def local_dimension(spin):
    # Solve [X tensor I_hidden, H_s]=0 for both signs, allowing an arbitrary
    # matrix on all five clock positions and both records. The nullspace
    # dimension counts the full linear commutant before positivity or symmetry.
    n = 5
    d = 4*n
    I = np.eye(d)
    gram = np.zeros((d*d, d*d))
    for s in (-1, 1):
        H, _, _ = history(clock(n, spin), s)
        hidden = H.reshape(n, 2, 4, n, 2, 4).transpose(1, 4, 0, 2, 3, 5)
        for b in hidden.reshape(4, d, d):
            L = np.kron(I, b.T)-np.kron(b, I)
            gram += L.T @ L
    spectrum = np.linalg.eigvalsh(gram)
    assert np.max(abs(spectrum[:8])) < 1.e-10 and spectrum[8] > 1.e-5
    return int((spectrum < 1.e-10).sum())


def original_odds(n):
    # R415 shelf starts at position four. Only the scalar clock is needed
    # for these odds. The four-digit probabilities are the R415 inputs.
    _, vecs = np.linalg.eigh(clock(n))
    r = (vecs[4:]**2).sum(axis=0)
    p = (vecs[0]**2) @ r
    dist = []
    for s in (-1, 1):
        dist.append(np.array([1-p, p*(1/6+s*sqrt(2)/9),
                              p*(1/6-s*sqrt(2)/9), 2*p/3]))
    centre = (dist[0]+dist[1])/2
    error = max(abs(x-centre).sum()/2 for x in dist)
    close(error, p*sqrt(2)/9)
    print(f"n={n:2d}  shell range [{min(r):.8f}, {max(r):.8f}]  "
          f"mean {p:.8f}  best local worst-label TV {error:.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for spin in (False, True):
        for n in (5, 6, 8, 12):
            close(full(n, 1, spin), full(n, -1, spin))
        kind = "engineered" if spin else "equal"
        print(f"Five positions, {kind} hops. Visible linear commutant dimension "
              f"{local_dimension(spin)} of 400.")
    print("16 binary machines. Full spectral averages, implementation at launch,")
    print("copy parity, energy leakage and tight states checked on 124 shells.")
    print("R415 probabilities with the engineered clock, reduced calculation.")
    for n in (5, 8, 12):
        original_odds(n)
    print(f"Half-ready shell. Actual readiness 0.99 costs at least "
          f"{.5-sqrt(.99*.01):.9f} shell leakage.")
    print("Synthetic calculations only.")
