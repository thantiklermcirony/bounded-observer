"""R301. Numerical checks of the trace-splitting proof and examples."""

import numpy as np


def close(x, y, tol=1e-11):
    assert np.max(np.abs(np.asarray(x)-np.asarray(y))) < tol


def fourier(n):
    j = np.arange(n)
    return np.exp(2j*np.pi*((j[:, None]*j[None, :]) % n)/n)/np.sqrt(n)


def check_means(U, ranks):
    d = sum(ranks)
    assert U.shape == (d, d)
    starts = np.cumsum([0]+ranks[:-1])
    # Partition rows and columns alike. Sum squared moduli in each block.
    mass = np.add.reduceat(abs(U)**2, starts, axis=0)
    mass = np.add.reduceat(mass, starts, axis=1)
    close(mass/np.array(ranks)[None, :], np.array(ranks)[:, None]/d)
    assert 2*min(ranks[1:]) >= len(ranks)-1


def examples():
    original = [252, 210, 210, 120, 120, 45, 45, 10]
    U = fourier(1012)
    check_means(U, original)
    off = abs(np.vdot(U[0, :252], U[1, :252]))
    assert off > .22
    print(f"S=1012  all 64 means pass  vacuum off-diagonal magnitude {off:.8f}")
    nearby = [252, 210, 42, 210, 42, 120, 120, 12]
    U = np.kron(fourier(4), fourier(252))
    check_means(U, nearby)
    start = 0
    for size in nearby:
        B = U[start:start+size, :252]
        close(B @ B.conj().T, np.eye(size)/4)
        start += size
    print("S=1008  all 64 means pass  all 8 vacuum row Grams equal I/4")


def curvature(real):
    # A positive-cost stationary projection with just one descending
    # direction per inner level, testing a boundary case of the proof.
    k = 7 if real else 4
    h = k+1
    n = k+h
    m = k if real else 2*k
    lam = np.ones(k)/k
    mu = np.r_[-1-.1*(h-1), np.full(h-1, .1)]
    matrices = [np.diag(np.r_[lam, mu]).astype(complex)]
    gap = lam.mean()-mu.mean()
    pairs = np.argwhere(lam[None, :]-mu[:, None] >= gap)
    assert len(pairs) == k
    basis = []
    for b, a in pairs:
        for value in ([1] if real else [1, 1j]):
            Z = np.zeros((h, k), dtype=complex)
            Z[b, a] = value
            basis.append(Z)
    for Z in basis[:-1]:
        M = np.zeros((n, n), dtype=complex)
        M[k:, :k] = Z
        M[:k, k:] = Z.conj().T
        matrices.append(M)
    A = np.array(matrices)
    close(np.trace(A, axis1=1, axis2=2), 0)
    jac = np.array([[2*np.vdot(M[k:, :k], Z).real for Z in basis] for M in A])
    assert np.linalg.matrix_rank(jac) == m-1
    vec = np.linalg.svd(jac)[2][-1]
    close(jac @ vec, 0)
    Z = sum(v*B for v, B in zip(vec, basis))
    curvature = 4*np.sum((mu[:, None]-lam[None, :])*abs(Z)**2)
    assert curvature <= -4*gap
    K = np.zeros((n, n), dtype=complex)
    K[k:, :k] = Z
    K[:k, k:] = -Z.conj().T
    eigen, V = np.linalg.eigh(1j*K)

    def cost(t):
        W = (V*np.exp(-1j*t*eigen)) @ V.conj().T[:, :k]
        P = W @ W.conj().T
        errors = np.array([np.vdot(M, P).real for M in A])
        return errors @ errors

    t = 1e-4
    close(cost(0), 1)
    close((cost(t)-2*cost(0)+cost(-t))/t**2, curvature, 5e-6)
    name = "real" if real else "complex"
    print(f"{name}  ranks {k}+{h}  constraints {m}  curvature {curvature:.8f}")


if __name__ == "__main__":
    examples()
    curvature(False)
    curvature(True)
