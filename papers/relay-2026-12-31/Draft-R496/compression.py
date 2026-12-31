"""Synthetic, complex-valued channels and a covariant two-level readout."""
from collections import Counter
import numpy as np

rng = np.random.default_rng(496)


def draw(a, b):
    return rng.standard_normal((a, b))+1j*rng.standard_normal((a, b))


def state(k):
    x = draw(k, k)
    y = x @ x.conj().T
    return y/np.trace(y)


def trial(na, nb, m, sign):
    # Incoherent with respect to parity. Levels at 0,1,2, with degeneracies.
    e = np.repeat([0, 1, 2], [na, nb, 1])
    d = len(e)
    energies = np.add.outer(e, np.arange(m)).ravel()
    D = len(energies)
    U = np.zeros((D, D), complex)
    for h in set(energies):
        block = np.flatnonzero(energies == h)
        k = len(block)
        U[np.ix_(block, block)] = np.linalg.qr(draw(k, k))[0]
    rho = state(d) * (np.subtract.outer(e, e) % 2 == 0)
    c = state(m)
    w = U @ np.kron(rho, c) @ U.conj().T
    s = np.trace(w.reshape(d, m, d, m), axis1=1, axis2=3)
    X = s[:na, na:na+nb]
    u, sigma, vh = np.linalg.svd(X, full_matrices=True)
    v = vh.conj().T
    ks = []
    for j in range(max(na, nb)):
        K = np.zeros((2, d), complex)
        if j < na:
            K[0, :na] = u[:, j].conj()
        if j < nb:
            K[1, na:na+nb] = sign*v[:, j].conj()
        ks.append(K)
    K = np.zeros((2, d), complex)
    K[0, -1] = 1
    ks.append(K)
    W = [np.kron(K, np.eye(m)) @ U for K in ks]
    assert np.max(abs(sum(A.conj().T @ A for A in W)-np.eye(D))) < 1e-12
    out = sum(np.kron(K, np.eye(m)) @ w @ np.kron(K, np.eye(m)).conj().T
              for K in ks).reshape(2, m, 2, m)
    assert np.max(abs(out.trace(axis1=0, axis2=2) -
                      w.reshape(d, m, d, m).trace(axis1=0, axis2=2))) < 1e-12
    assert abs(out.trace(axis1=1, axis2=3)[0, 1]-sign*sigma.sum()) < 1e-12
    assert 1e-12 < sigma.sum() <= .5+1e-12
    # A Choi row is indexed by the output and input energy labels.
    pos = np.add.outer([0, 1], np.arange(m)).ravel()
    transfers = np.subtract.outer(pos, energies).ravel()
    counts = list(Counter(transfers).values())
    assert max(counts) <= D*m and sum(k*k for k in counts) <= 2*(D*m)**2
    for A in W:
        assert len(set(transfers[abs(A.ravel()) > 1e-12])) == 1


for a in (1, 2, 3, 4):
    for b in (1, 2, 3, 4):
        for m in (2, 3, 5):
            for sgn in (-1, 1):
                trial(a, b, m, sgn)
print("96 channels and signs passed at absolute tolerance 1e-12.")
print("Full trace norm read out on a single entry. Catalyst marginal unchanged by the readout.")
print("Transfer multiplicity and sum of squares bounds passed.")
