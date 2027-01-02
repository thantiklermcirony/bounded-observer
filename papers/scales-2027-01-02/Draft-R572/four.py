"""Four-dimensional Regge checks. NumPy, tables572.py, assertions on."""
from itertools import combinations, permutations, product
import numpy as np
from tables572 import tables

if not __debug__:
    raise RuntimeError("Run with assertions on.")


def test_circuits():
    edges = list(combinations(range(6), 2))
    for r in (-.3, 1.3):
        for dy in (0., -.05):
            x = np.vstack([np.zeros(4), np.eye(4), [r, .7, .9, .9 + dy]])
            u = x[-1]
            # Affine cofactors in determinant normalization.
            lam = np.r_[1.-u.sum(), u, -1.]
            power = lam @ (x*x).sum(1)
            assert abs(power) < 1e-13 if dy == 0. else power > 0.
            plus = int(np.sum(lam > 0.))
            assert plus == (3 if r < 0 else 4)
            I = [[j for j in range(6) if i != j] for i in range(6)]
            local, vol = tables(x[I])
            assert np.allclose(24*vol, np.abs(lam))
            diff = np.zeros((15, 15))
            for i, vertices in enumerate(I):
                idx = [edges.index(e) for e in combinations(vertices, 2)]
                diff[np.ix_(idx, idx)] += np.sign(lam[i])*local[i]
            v = np.array([lam[a]*lam[b] for a, b in edges])
            wanted = -power*np.outer(v, v)/(8*np.prod(lam))
            assert np.linalg.norm(diff-wanted) < 1.e-10
            if dy:
                assert np.sign(np.trace(diff)) == (1 if plus == 3 else -1)
            print(f"{plus} vs {6-plus} simplices, D={abs(power):.5f}, "
                  f"trace change={np.trace(wanted)+0.:.9f}, error < 1e-10")


def geometry():
    # Undeformed A4* lattice. Its Gram matrix is I - 11^T/5.
    P = np.linalg.cholesky(np.eye(4)-np.ones((4, 4))/5)
    cell = np.array(list(product(range(2), repeat=4)))
    directions = np.vstack([cell[1:], -cell[1:]])
    dir_index = {tuple(a): j for j, a in enumerate(directions)}
    def edge(v, w):
        if min(w-v) < 0:
            v, w = w, v
        return 15*int((v % 2) @ [8, 4, 2, 1])+dir_index[tuple(w-v)]
    simplices = []
    cones = []
    for pi in permutations(range(4)):
        v = np.vstack([np.zeros((1, 4), dtype=int),
                       np.cumsum(np.eye(4, dtype=int)[list(pi)], axis=0)])
        simplices.append(v)
        for x in v:
            cones.append(sorted(dir_index[tuple(t)] for t in v-x if t.any()))
    T = np.array(cones)
    assert len(set(map(tuple, T))) == len(T) == 120
    # Assemble K by its local tables. No dual-volume formula used here.
    H, vol = tables(np.array(simplices) @ P)
    K = np.zeros((240, 240))
    for i, simplex in enumerate(simplices):
        for v in cell:
            ix = [edge(a, b) for a, b in combinations(simplex+v, 2)]
            K[np.ix_(ix, ix)] += H[i]
    p = directions @ P
    h = (p*p).sum(1)/2
    centers = np.linalg.solve(p[T], h[T, None])[..., 0]
    gaps = h[None, :] - centers @ p.T
    assert np.all(np.sum(np.abs(gaps) < 1.e-10, axis=1) == 4)
    assert np.min(gaps) > -1.e-10
    return cell, directions, edge, T, K, p, h


def tensor(T, p, h):
    # For each simple vertex v with its four incident normals P_v as rows,
    # one summand in the volume polynomial is
    # (w.h)^4 / (4! |det P_v| prod(w_incident)), P_v^T w_incident = direction.
    # Use two independent directions to cross-check the fourth derivatives.
    G = None
    for z in ([1., 2., 3., 4.], [1., -3., 5., -7.]):
        normal = z @ p[[7, 3, 1, 0]]
        # Avoid zero projections onto any one-dimensional edge.
        normal += np.array([.293, .785, -.264, .534])
        wloc = np.linalg.solve(p[T].transpose(0, 2, 1), normal)
        assert abs(wloc).min() > 1.e-5
        w = np.zeros((len(T), len(p)))
        w[np.arange(len(T))[:, None], T] = wloc
        den = np.abs(np.linalg.det(p[T]))*np.prod(wloc, axis=1)
        q = np.einsum("ki,kj->kij", w, w).reshape(len(T), -1)
        new = q.T @ (q/den[:, None])
        if G is not None:
            assert np.max(abs(new-G)) < 1.e-8
        G = new
    cell = np.linalg.det(p[[7, 3, 1, 0]])
    s = np.outer(h, h).ravel()
    assert abs(s @ G @ s / 24 - cell) < 1.e-9
    return G


def test_dual():
    cell, t, edge, T, K, p, h = geometry()
    G = tensor(T, p, h)
    # Check the primitive part of the volume form, including the factor
    # 2 in A.T G A = 2 V''(h).
    A = np.array([np.outer(h, e).ravel() for e in np.eye(len(h))]).T
    L = G @ A
    D = A.T @ L
    assert (np.linalg.eigvalsh(D) > 1.e-7).sum() == 1
    assert np.linalg.matrix_rank(D, 1.e-7) == len(p)-4
    W = G - L @ np.linalg.pinv(D, rcond=1.e-9) @ L.T
    assert np.linalg.eigvalsh(W)[0] > -1.e-7
    # Exercise every global edge variation at once. Each vertex receives
    # a different T because its translated edges bear different labels.
    pairs = sorted({a for cone in T for a in combinations(cone, 2)})
    Qsum = np.zeros_like(K)
    nontrivial = 0.
    errors = []
    allM = {}
    for i, v in enumerate(cell):
        edges = [edge(v, v+a) for a in t]
        n = len(edges)
        U = np.zeros((n, n, len(K)))
        U[np.arange(n), np.arange(n), edges] = 1.
        for j, k in pairs:
            U[j,k,edges[j]] += .5
            U[j,k,edges[k]] += .5
            U[j,k,edge(v+t[j], v+t[k])] -= .5
            U[k,j] = U[j,k]
        U = U.reshape(n*n, -1)
        M = G @ U
        errors.append(abs(A.T @ M - 4*K[edges]).max())
        Q = U.T @ M
        Qsum += Q
        nontrivial = max(nontrivial, np.linalg.norm(Q))
        Mt = M.reshape(n, n, -1)
        for j,k in pairs:
            key = tuple(sorted((edges[j],edges[k],edge(v+t[j],v+t[k]))))
            if key in allM:
                errors.append(abs(Mt[j,k] - allM[key]).max())
            else:
                allM[key] = Mt[j,k]
    assert nontrivial > 1
    assert max(errors) < 1.e-8 and np.max(abs(Qsum)) < 1.e-8
    assert np.sum(np.linalg.eigvalsh(K) > 1.e-8) == 15
    print("Periodic 16-site sample, 240 edges, 120 cones per site")
    print("Volume tensor agrees for two directions, primitive form semidefinite to 1e-7")
    print("Every Gram-to-edge coefficient, shared triangle and sum cancellation within 1e-8")
    print("Positive index 15 in this finite example")


if __name__ == "__main__":
    test_circuits()
    test_dual()
