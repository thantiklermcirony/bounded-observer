"""Reproduce the finite examples in Character.md using only Python 3.10+ and NumPy.

Rows list first the + outcomes and then the - outcomes. The coin is removed.
These finite checks illustrate, and do not replace, the paper proofs.
Run with python character.py. No files are read or written.
"""
from itertools import product
from math import pi, sin, sqrt

import numpy as np

TOL = 2e-10


def same(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=0)


def words(n):
    return product((0, 1), repeat=n)


def check_rows(rows):
    n = rows.shape[0] // 2
    same(rows.conj().T @ rows, np.eye(n + 1))


def gap(rows, x):
    """Use the actual compressed wrong-sign effects, including a kernel check."""
    n = len(x)
    wrong = rows[np.arange(n) + n * (1 - np.asarray(x))]
    vals = np.linalg.eigvalsh(wrong.conj().T @ wrong)
    same(vals[0], 0)
    assert vals[1] > TOL
    return vals[1]


def calibrated(rows, x, psi):
    n = len(x)
    expected = np.zeros(2 * n)
    expected[np.arange(n) + n * np.asarray(x)] = 1 / n
    same(np.abs(rows @ psi)**2, expected)
    same(np.vdot(psi, psi), 1)


def image_basis(p):
    n = len(p)
    basis = np.column_stack((np.r_[np.ones(n), np.zeros(n)], np.vstack((p, np.eye(n)))))
    q, _ = np.linalg.qr(basis)
    check_rows(q)
    return q


def subset_test(p):
    """Character.md section 2. The sole null direction must have equal moduli."""
    n = len(p)
    data = []
    for x in words(n):
        use = np.asarray(x, dtype=bool)
        columns = np.column_stack((np.ones(n), p[:, use]))
        if use.any():
            _, sv, vh = np.linalg.svd(columns[use], full_matrices=True)
            if sv[-1] < TOL:
                return None
            z = vh[-1].conj()
        else:
            z = np.ones(1)
        d = np.zeros(n, dtype=complex)
        d[use] = z[1:]
        y = np.r_[columns @ z, d]
        occupied = np.abs(y[np.arange(n) + n * np.asarray(x)])
        if occupied.min() < TOL or np.ptp(occupied) > TOL:
            return None
        data.append((x, y / np.linalg.norm(y)))
    return data


def checked_gaps(p, data):
    q = image_basis(p)
    n = len(p)
    gaps = []
    for x, y in data:
        psi = q.conj().T @ y
        same(q @ psi, y)
        calibrated(q, x, psi)
        gaps.append(gap(q, x))
    jp = p - p.mean(axis=0)
    same(gaps[0], 1 / (1 + np.linalg.norm(jp, ord=2)**2))
    assert min(gaps) >= 1 / (1 + (n-1)**2) - TOL
    return np.array(gaps)


def cube_edges(p):
    """The i-th edge has the two endpoint strings from row i of p."""
    edges = []
    for i, row in enumerate(p):
        u = sum(1 << j for j in np.flatnonzero(row < 0))
        edges.append((u, u ^ (1 << i)))
    return edges


def connected(edges):
    # One edge in each direction excludes cycles. Test connectivity separately.
    vertices = set(sum(edges, ()))
    reached = {edges[0][0]}
    while True:
        before = len(reached)
        for a, b in edges:
            if a in reached or b in reached:
                reached.update((a, b))
        if len(reached) == before:
            return reached == vertices


def tree_rows(edges):
    """Construct the incidence measurement in the vertex basis."""
    n = len(edges)
    vertices = sorted(set(sum(edges, ())))
    assert len(vertices) == n+1 and connected(edges)
    indices = {v: i for i, v in enumerate(vertices)}
    degree = np.zeros(n+1)
    for a, b in edges:
        degree[indices[a]] += 1
        degree[indices[b]] += 1
    rows = np.zeros((2*n, n+1))
    for i, (a, b) in enumerate(edges):
        j, k = indices[a], indices[b]
        rows[i, j] = rows[n+i, j] = 1 / sqrt(2 * degree[j])
        rows[i, k] = 1 / sqrt(2 * degree[k])
        rows[n+i, k] = -rows[i, k]
    check_rows(rows)
    return rows, degree, vertices


def check_real(n):
    mask = ~np.eye(n, dtype=bool)
    accepted = 0
    distinct = {}
    low = 1
    for values in product((-1, 1), repeat=n*(n-1)):
        p = np.zeros((n, n), dtype=int)
        p[mask] = values
        # Independent column signs just translate the cube, so only run SVD
        # once per class. Test connectivity on every labelled sign matrix.
        canonical = p.copy()
        if n > 1:
            canonical *= np.array([p[(j+1) % n, j] for j in range(n)])
        key = canonical.tobytes()
        if key not in distinct:
            data = subset_test(canonical)
            distinct[key] = data is not None
            if data is not None:
                gaps = checked_gaps(canonical, data)
                rows, degree, vertices = tree_rows(cube_edges(canonical))
                q = image_basis(canonical)
                # These projections agree in the same outcome gauge.
                same(rows @ rows.T, q @ q.T)
                for x, _ in data:
                    u = sum(bit << i for i, bit in enumerate(x))
                    chi = np.array([(-1)**((v & u).bit_count()) for v in vertices])
                    calibrated(rows, x, np.sqrt(degree / (2*n)) * chi)
                same(gaps, gap(rows, (0,)*n))
                bound = sin(pi/(2*n))**2
                if degree.max() <= 2:
                    same(gaps, bound)
                else:
                    assert min(gaps) > bound + TOL
                low = min(low, min(gaps))
        assert connected(cube_edges(p)) == distinct[key]
        accepted += int(distinct[key])
    same(low, sin(pi/(2*n))**2)
    assert accepted == [0, 1, 4, 32, 400][n]
    print(f"n={n} real matrices {accepted}/{2**(n*(n-1))} pass; "
          f"{sum(distinct.values())} up to column signs; minimum gap {low:.10f}")


def check_star_and_path(n):
    # Use integers as vertex IDs. No binary embedding is needed for the gap.
    path = [(j, j+1) for j in range(n)]
    star = [(0, j+1) for j in range(n)]
    rows, degree, _ = tree_rows(path)
    g = gap(rows, (0,)*n)
    same(g, sin(pi/(2*n))**2)
    h = np.sqrt(degree)*np.cos(np.arange(n+1)*pi/n)
    same(rows[n:].T @ rows[n:] @ h, g*h)
    same(np.sqrt(degree) @ h, 0)
    star_rows, _, _ = tree_rows(star)
    gs = gap(star_rows, (0,)*n)
    same(gs, 1 if n == 1 else 0.5)
    print(f"n={n} path gap {g:.10f}; star gap {gs:.10f}")


def check_phase_family(phases):
    n = len(phases)+1
    ys = []
    for x in words(n):
        y = np.zeros(2*n, dtype=complex)
        y[np.arange(n)+n*np.asarray(x)] = np.r_[1, phases**x[0]]
        ys.append(y / sqrt(n))
    u, s, _ = np.linalg.svd(np.array(ys).T, full_matrices=False)
    assert np.count_nonzero(s > TOL) == n+1
    q = u[:, :n+1]
    check_rows(q)
    for x, y in zip(words(n), ys):
        calibrated(q, x, q.conj().T @ y)
    trace = 2*(n+1)/((n+1)**2-abs(phases.sum())**2)
    same(np.sum(np.abs(q[[0, n]])**2, axis=1), trace)
    if np.max(np.abs(phases - phases[0])) > TOL:
        assert trace < (n+1)/(2*n) - TOL
    print(f"n={n} phase family first effect trace {trace:.10f}")


def check_complex():
    p = np.array([[0, 1, 1], [1, 0, 1j], [1j, -1j, 0]])
    data = subset_test(p)
    assert data is not None
    gaps = checked_gaps(p, data)
    jp = p - p.mean(axis=0)
    same(np.linalg.eigvalsh(jp @ jp.conj().T), [0, 2-sqrt(3), 2+sqrt(3)])
    same(gaps[0], 1/(3+sqrt(3)))
    assert gaps[0] < sin(pi/6)**2
    print(f"n=3 complex zero-word gap {gaps[0]:.10f} < real minimum 0.2500000000")


if __name__ == "__main__":
    for length in (1, 2, 3, 4):
        check_real(length)
    for length in (1, 2, 3, 4, 16, 32):
        check_star_and_path(length)
    for t in (0, pi/3, pi/2, pi):
        check_phase_family(np.array([1, np.exp(1j*t)]))
    check_complex()
    print("Finite checks passed.")
