"""R573. Test hidden components on the strict body-centered cubic grid.

The graph rank upper bound uses a binary row reduction. Explicit integer
cycles and cocycles give the matching rational lower bound. The weighted
projection check uses NumPy floating point. Keep assertions enabled.
"""

from itertools import product

import numpy as np

if not __debug__:
    raise RuntimeError("Enable Python assertions")


def example(r):
    # Hidden r-planes for r < 3. For r = 3 keep just the all-even sites.
    sides = np.array([4]*r + [8]*(3-r) if r < 3 else [8]*3)
    X = np.indices(tuple(sides)).reshape(3, -1).T
    n = len(X)
    keep = np.any(X[:, r:] % 2, axis=1) if r < 3 else np.all(X % 2 == 0, axis=1)
    visible = np.flatnonzero(keep)
    hidden = np.flatnonzero(~keep)
    nbr = [set() for _ in X]
    L = np.zeros((n, n))
    for z in list(product((0, 1), repeat=3))[1:]:
        w = 1/8 if sum(z) == 2 else 3/8
        target = np.ravel_multi_index(((X+z) % sides).T, tuple(sides))
        for i, j in enumerate(target.tolist()):
            nbr[i].add(j)
            nbr[j].add(i)
            L[i, i] += w
            L[j, j] += w
            L[i, j] -= w
            L[j, i] -= w

    # Determine support by filling boundaries of connected hidden components.
    A = set(visible.tolist())
    graph = {v: nbr[v] & A for v in A}
    todo = set(hidden.tolist())
    while todo:
        stack = [todo.pop()]
        boundary = set()
        while stack:
            i = stack.pop()
            boundary.update(nbr[i] & A)
            new = nbr[i] & todo
            todo.difference_update(new)
            stack.extend(new)
        for i in boundary:
            graph[i].update(boundary - {i})
    edges = sorted((i, j) for i in A for j in graph[i] if i < j)
    lookup = {pair: k for k, pair in enumerate(edges)}
    I, J = np.array(edges).T
    count = len(visible)

    # Use integer shortest lifts only in the surviving axes.
    Z = (X[J, r:] - X[I, r:] + 4) % 8 - 4
    assert np.all(abs(Z) <= 2)
    pivots = {}
    triangles = 0
    for (i, j), ij in lookup.items():
        for k in graph[i] & graph[j]:
            if k <= j:
                continue
            triangles += 1
            jk, ik = lookup[j, k], lookup[i, k]
            assert np.array_equal(Z[ij]+Z[jk], Z[ik])
            row = (1 << ij) | (1 << jk) | (1 << ik)
            while row:
                key = row.bit_length()-1
                if key not in pivots:
                    pivots[key] = row
                    break
                row ^= pivots[key]
    # Rank mod 2 cannot exceed rank over Q. The next cycles force equality
    # of the first Betti numbers via 3-r independent integer pairings.
    upper = len(edges)-count+1-len(pivots)
    assert upper == 3-r
    for j in range(r, 3):
        x = np.ones(3, dtype=int)
        step = 2 if r == 2 else 1
        total = np.zeros(3-r, dtype=int)
        for _ in range(8//step):
            i = int(np.ravel_multi_index(tuple(x), tuple(sides)))
            x[j] = (x[j]+step) % 8
            k = int(np.ravel_multi_index(tuple(x), tuple(sides)))
            total += Z[lookup[i, k]] if i < k else -Z[lookup[k, i]]
        assert np.array_equal(total, 8*np.eye(3-r, dtype=int)[j-r])

    # The reducer uses only the original zero-phase finite Laplacian.
    C = L[np.ix_(hidden, visible)]
    S = L[np.ix_(visible, visible)] - C.T @ np.linalg.solve(L[np.ix_(hidden, hidden)], C)
    indices = np.searchsorted(visible, I)
    targets = np.searchsorted(visible, J)
    w = -S[indices, targets]
    assert np.all(w > 0)
    test = np.zeros_like(S)
    test[indices, targets] = -w
    test += test.T
    np.fill_diagonal(test, -test.sum(axis=1))
    np.testing.assert_allclose(test, S, atol=2.e-12)
    if r < 3:
        d = Z/8
        flux = np.zeros((count, 3-r))
        np.add.at(flux, indices, -w[:, None]*d)
        np.add.at(flux, targets, w[:, None]*d)
        np.testing.assert_allclose(flux, 0, atol=2.e-12)
        expected = np.prod(sides) * (np.eye(3-r)+1)/(2*8**2)
        np.testing.assert_allclose(d.T @ (w[:, None]*d), expected, atol=2.e-12)
    print("hidden rank", r, "visible", count, "edges", len(edges),
          "triangles", triangles, "observed rank", upper)


if __name__ == "__main__":
    for rank in range(4):
        example(rank)
    print("Exact ranks and numerical projected energies passed")
