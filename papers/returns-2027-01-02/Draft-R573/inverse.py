"""R573. Exact-population synthetic inversion on two irregular meshes.

Run with NumPy, SciPy, conformal.py and tables572.py. The forward experiment
uses the angle Hessian. The inverse sees pair variances, edge labels and the
Gaussian calibration. The final length and Voronoi comparisons use held-out data.
"""
from itertools import product

import numpy as np
from conformal import triangulate

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def labels(edges):
    first, second = np.asarray(edges).transpose(1, 0, 2)
    assert np.all(first[:, 1:] == 0)
    return first[:, 0], second[:, 0], second[:, 1:]


def cover(edges):
    # No aliasing among signed shifts. A marked lifted loop is not a diagonal.
    i, j, h = labels(edges)
    q = 2*int(abs(h).max())+1
    seen = set()
    for a, b, v in zip(i, j, h):
        for r, s, t in ((a, b, v), (b, a, -v)):
            key = (r, s, *tuple(t % q))
            assert key not in seen and (r != s or (t % q).any())
            seen.add(key)
    shifts = np.array(list(product(range(q), repeat=h.shape[1])))
    return q, shifts


def regge_block(X, M, data, k):
    # Assemble C(k)* K(k) C(k) directly from the local angular Hessians.
    edges, _, local, index, offset = data
    i, j, h = labels(edges)
    squared = np.sum((X[j]-X[i]+h@M)**2, axis=1)
    C = np.zeros((len(edges), len(X)), complex)
    row = np.arange(len(edges))
    C[row, i] += squared
    C[row, j] += squared*np.exp(1j*(h@k))
    phase = np.exp(1j*(offset@k))
    A = (C[index]*phase[:, :, None])
    return (A.conj().transpose(0, 2, 1) @ (local @ A)).sum(0)


def network_block(edges, n, w, k):
    # Used for a deliberately misspecified network and an unseen twist.
    i, j, h = labels(edges)
    D = np.zeros((len(edges), n), complex)
    D[np.arange(len(i)), i] -= 1
    D[np.arange(len(i)), j] += np.exp(1j*(h@k))
    return D.conj().T @ (w[:, None]*D)


def inverse_block(B, zero):
    assert abs(B-B.conj().T).max() < 1e-8
    B = (B+B.conj().T)/2
    n = len(B)
    if zero:
        # Fix the constant mode, which a difference cannot see.
        P = np.ones_like(B)/n
        J = np.eye(n)-P
        B = J@B@J + P
    assert np.linalg.eigvalsh(B).min() > 0
    A = np.linalg.inv(B)
    return J@A@J if zero else A


def pair_variances(edges, precision):
    q, shifts = cover(edges)
    k = 2*np.pi*shifts/q
    S = np.array([inverse_block(precision(t), r == 0) for r, t in enumerate(k)])
    # Inverse of the transform with positive phase. Entry (s,i,j)
    # gives the covariance of (i,0) with (j,s) on the finite cover.
    F = np.exp(-1j*shifts@k.T)/len(k)
    B = (F@S.reshape(len(k), -1)).reshape(S.shape)
    assert abs(B.imag).max() < 1e-8
    a = np.diag(B[0].real)
    R = a[:, None]+a[None, :]-2*B.real
    assert R.min() >= -1e-9
    return R


def recover(edges, kappa, R):
    """No physical coordinates or dual-cell measures are inputs."""
    i, j, h = labels(edges)
    q, shifts = cover(edges)
    n = R.shape[1]
    k = 2*np.pi*shifts/q
    # The two unknown endpoint variances drop out at every nonzero twist.
    # inverse_block double-centres the remaining zero-twist block.
    F = np.exp(1j*k@shifts.T)
    S = (-0.5*F @ R.reshape(len(k), -1)).reshape(R.shape)
    L = np.array([inverse_block(A, r == 0) for r, A in enumerate(S)])/kappa
    coef = -(np.exp(-1j*k@h.T)*L[:, i, j]).mean(0)
    assert abs(coef.imag).max() < 1e-8 and coef.real.min() > 0
    w = coef.real

    D = np.zeros((len(edges), n))
    D[np.arange(len(i)), i] -= 1
    D[np.arange(len(i)), j] += 1
    D0 = D[:, 1:]
    Y = np.linalg.solve(D0.T @ (w[:, None]*D0), -D0.T @ (w[:, None]*h))
    Y = np.vstack((np.zeros(h.shape[1]), Y))
    U = D@Y+h
    H = U.T @ (w[:, None]*U)
    volume = np.linalg.det(H)**(1/(h.shape[1]-2))
    G = volume*np.linalg.inv(H)
    lengths = np.sqrt(np.sum((U@G)*U, axis=1))
    return w, Y, G, lengths


def voronoi_residual(edges, w, Y, G, lengths):
    # Translate without wrapping individual sites to retain the original labels.
    M = np.linalg.cholesky(G)
    Y = Y+(1-Y.max(0)-Y.min(0))/2
    assert 0 < Y.min() <= Y.max() < 1
    predicted, dual, *_ = triangulate(Y@M, M)
    assert predicted == edges
    geometric = np.array([dual[e] for e in edges])/lengths
    return abs(geometric/w-1).max(), abs(geometric-w).max()


def run(d, n, seed):
    rng = np.random.default_rng(seed)
    M = np.linalg.cholesky(np.eye(d)-np.ones((d, d))/(d+1))
    M = M@(np.eye(d)+rng.normal(size=(d, d))*.025)
    fractional = rng.random((n, d))
    X = fractional@M
    data = triangulate(X, M)
    edges, dual = data[:2]
    i, j, h = labels(edges)
    kappa = {3: 2, 4: 6}[d]
    R = pair_variances(edges, lambda k: regge_block(X, M, data, k))
    w, Y, G, lengths = recover(edges, kappa, R)
    q, shifts = cover(edges)
    print(f"d={d}, vertices={n}, edges={len(edges)}, loops={(i==j).sum()}, "
          f"cover={q}^{d}, twists={len(shifts)}")

    # Held-out coordinates, lengths, Voronoi volumes and one off-grid phase.
    ell = np.linalg.norm(X[j]-X[i]+h@M, axis=1)
    original = np.array([dual[e] for e in edges])/ell
    k_test = np.linspace(.29, 1.03, d)
    expected = regge_block(X, M, data, k_test)
    predicted = kappa*network_block(edges, n, w, k_test)
    rel, absolute = voronoi_residual(edges, w, Y, G, lengths)
    errors = [abs(w-original).max(),
              abs(Y-(fractional-fractional[0])).max(),
              np.linalg.norm(G-M@M.T)/np.linalg.norm(G),
              abs(lengths/ell-1).max(),
              np.linalg.norm(predicted-expected)/np.linalg.norm(expected),
              absolute]
    assert max(errors) < 1e-8, errors
    print("Below 1e-8 absolute in conductances, fractional offsets and Voronoi weights")
    print("Below 1e-8 relative in period Gram, each edge length and an unseen phase")
    # Double precision resolves lengths far better than the smallest 4D weight.
    if d == 4:
        assert 1e-12 < original.min() < 1e-11
        print("Smallest geometric conductance between 1e-12 and 1e-11")
    limit = 1e-7 if d == 3 else 5e-3
    assert max(abs(w/original-1).max(), rel) < limit
    print(f"Relative conductance and Voronoi weight errors below {limit:g}")

    # Corrupt one small conductance, generate a fresh consistent Gaussian,
    # and reconstruct anew. The graph is still valid as a weighted network.
    changed = original.copy()
    index = np.flatnonzero(original > 1e-4)
    bad = index[np.argmin(original[index])]
    changed[bad] *= 1.25
    R2 = pair_variances(edges, lambda k: kappa*network_block(edges, n, changed, k))
    w2, Y2, G2, ell2 = recover(edges, kappa, R2)
    assert abs(w2-changed).max() < 1e-8
    assert abs(w2/changed-1).max() < limit
    residual, absolute = voronoi_residual(edges, w2, Y2, G2, ell2)
    assert .19 < residual < .20 and absolute > 1e-5, (residual, absolute)
    print(f"Edge {bad} weight raised 25%, positive inversion, same adjacency")
    print("Maximum Voronoi mismatch between 19% and 20%, absolute error above 1e-5")


if __name__ == "__main__":
    run(3, 6, 572840)
    run(4, 7, 573840)
