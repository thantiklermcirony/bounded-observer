"""Two local clock records and a comparison at their meeting. NumPy only."""
from itertools import combinations, product
from math import comb, pi, sin, sqrt

import numpy as np
from numpy.linalg import eigvalsh, matrix_rank, matrix_power, norm, qr


rng = np.random.default_rng(58121)


def unitary(n):
    q, r = qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    return q @ np.diag(np.diag(r) / abs(np.diag(r)))


def exterior(V, r):
    """Matrix on normalized antisymmetric states, in the ordered subset basis."""
    return np.array([[np.linalg.det(V[np.ix_(A, B)])
                      for B in combinations(range(V.shape[1]), r)]
                     for A in combinations(range(V.shape[0]), r)])


def antisymmetric(n, r):
    """Isometric inclusion of wedge^(r+1) in H tensor wedge^r."""
    J = np.zeros((n * comb(n, r), comb(n, r + 1)))
    basis = list(combinations(range(n), r))
    for j, target in enumerate(combinations(range(n), r + 1)):
        for k, i in enumerate(target):
            a = basis.index(target[:k] + target[k + 1:])
            J[i * len(basis) + a, j] = (-1)**k / sqrt(r + 1)
    assert norm(J.T @ J - np.eye(J.shape[1])) < 1e-12
    return J


def wedge_controls():
    checks = 0
    for n in range(2, 7):
        for r in range(1, n):
            J = antisymmetric(n, r)
            for _ in range(12):
                A, B = unitary(n), unitary(n)
                P = B[:, :r]
                w = exterior(P, r)[:, 0]
                assert norm(exterior(B, r)[:, 0] - w) < 1e-12
                assert norm(np.kron(A, exterior(A, r)) @ J
                            - J @ exterior(A, r + 1)) < 1e-11
                # The unknown converter can have several accepted branches.
                inputs = unitary(n)
                ops = [unitary(n) * sqrt(t) for t in (.14, .27, .38)]
                for v in inputs.T:
                    direct = sum(norm((np.eye(n) - P @ P.conj().T) @ K @ v)**2
                                 for K in ops)
                    click = sum(norm(J.T @ np.kron(K @ v, w))**2 for K in ops)
                    assert abs(direct - (r + 1) * click) < 1e-11
                    checks += 1
                # Phase and basis choices inside the block are irrelevant.
                C = unitary(r)
                assert norm(exterior(P @ C, r)[:, 0] - np.linalg.det(C) * w) < 1e-11
    print(checks, 'basis trials in 15 label sizes, three accepted branches each')
    # All exactly legal inputs span precisely the complement of the click space.
    for n, r in [(2, 1), (3, 1), (3, 2), (4, 2), (4, 3), (5, 3)]:
        J = antisymmetric(n, r)
        legal = []
        for _ in range(2 * n * comb(n, r)):
            P = unitary(n)[:, :r]
            legal.append(np.kron(P[:, 0], exterior(P, r)[:, 0]))
        assert norm(J.T @ np.array(legal).T) < 1e-11
        assert matrix_rank(legal, tol=1e-9) == J.shape[0] - J.shape[1]
    print('Six independent rank checks of universal one-sided comparison')


def rotation(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]])


def clock_graph(L, S, W, K, start):
    """Explicit finite static constraint with readout, no evolution parameter."""
    # One state coordinate for every pair of local counts and a readout flag.
    # Each node contains sender, receiver probe and click pointer.
    I = np.eye(2)
    A = np.kron(np.kron(S, I), I)
    B = np.kron(np.kron(I, W), I)
    J = antisymmetric(2, 1)
    F = J @ J.T
    detector = (np.kron(np.eye(4) - F, I) + np.kron(F, I[::-1]))
    C = detector @ np.kron(np.kron(K, I), I)
    assert norm(A @ B - B @ A) < 1e-12
    root = np.kron(np.kron(I[start], I[start]), I[0])
    I8 = np.eye(8)
    edges = []
    node = lambda j, k: j * L + k
    points = list(product(range(L), repeat=2))
    for j, k in points:
        v = node(j, k)
        edges.append((v, v + L**2, C))
        if j < L-1:
            edges.append((v, node(j+1, k), A))
        if k < L-1:
            edges.append((v, node(j, k+1), B))
    # Assemble the edge Hamiltonian independently from the candidate history.
    H = np.zeros((16 * L**2, 16 * L**2), complex)
    for a, b, U in edges:
        x, y = slice(8*a, 8*a+8), slice(8*b, 8*b+8)
        H[x, x] += I8
        H[y, y] += I8
        H[x, y] -= U.conj().T
        H[y, x] -= U
    states = np.stack([matrix_power(A, j) @ matrix_power(B, k) @ root
                       for j, k in points])
    history = np.vstack((states, states @ C.T)) / (sqrt(2)*L)
    assert abs(norm(history) - 1) < 1e-13
    assert norm(H @ history.ravel()) < 1e-12
    # Any strictly positive reweighting of the constraints has the same kernel.
    weighted = 0.
    for x, y, U in edges:
        weighted += rng.uniform(.1, 7.) * norm(history[y] - U @ history[x])**2
    assert weighted < 1e-22
    eig = eigvalsh(H)
    lam = 4 * sin(pi / (2*L))**2
    gap = (lam + 2 - sqrt(lam**2 + 4))/2
    assert np.max(abs(eig[:8])) < 1e-11 and abs(eig[8]-gap) < 1e-11
    end = history[L**2:]
    assert abs(norm(end)**2 - .5) < 1e-12
    # Last pointer coordinate is the low bit of each row index.
    click = (abs(end[:, 1::2])**2).sum(axis=1).reshape(L, L) * 2 * L**2
    for j, k in points:
        active = K @ matrix_power(S, j) @ I[start]
        probe = matrix_power(W, k) @ I[start]
        assert abs(1 - abs(np.vdot(active, probe))**2 - 2*click[j, k]) < 1e-12
    return click, gap


def clock_controls():
    L = 5
    W = rotation(pi / 5)
    S = W @ W
    table = []
    for x in [0, 1]:
        F, gap = clock_graph(L, S, W, np.eye(2), x)
        G, _ = clock_graph(L, np.exp(.51j)*S, np.exp(-.23j)*W, np.eye(2), x)
        assert np.max(abs(F-G)) < 1e-12
        table.append(F)
    C = sum(table)/len(table)
    for j, k in product(range(L), repeat=2):
        assert abs(C[j, k]-.5*sin((2*j-k)*pi/5)**2) < 1e-12
        assert (C[j, k] < 1e-12) == ((2*j-k) % L == 0)
    print('400-dimensional clock constraints, kernel 8, gap %.9f' % gap)
    print('Terminal probability 1/2. Detector probabilities by local count')
    for row in C:
        print(' '.join('%.6f' % p for p in row))
    print('Matching receiver counts', list(map(int, np.argmin(C, axis=1))))
    # Rates can be changed independently at the unobserved sub-event scale.
    for j, k in product(range(5), repeat=2):
        Q = matrix_power(rotation(7*pi/5), j) @ np.array([1., 0.])
        assert abs(abs(np.vdot(matrix_power(W, k)[:, 0], Q))**2 -
                   (1 - 2*C[j, k])) < 1e-12
    # A converter fed both clocks can make every pair agree.
    for j, k in product(range(5), repeat=2):
        cheat = matrix_power(W, k) @ matrix_power(S, -j)
        assert norm(cheat @ matrix_power(S, j) - matrix_power(W, k)) < 1e-12
    print('Two independent phase changes, seven-versus-two alias and clock leak passed')
    H = np.array([[1.,1.],[1.,-1.]])/sqrt(2)
    for x in (0, 1):
        T, gap = clock_graph(3, H @ np.diag([1., -1.]), H, np.eye(2), x)
        assert np.max(abs(T.diagonal() - [0., 0., .5])) < 1e-12
    print('First disagreement at local counts (2,2), detector rate 1/2')
    # Equal two-event updates do not identify the individual roots.
    v = np.ones(3) / sqrt(3)
    w = np.array([1., -1., 0.]) / sqrt(2)
    S = np.eye(3) + (1j - 1) * np.outer(v, v)
    W = S - 2 * np.outer(w, w)
    assert norm(S @ S - W @ W) < 1e-12
    assert np.min(abs(W @ W)) > .3
    assert abs(abs(np.trace(S)) - sqrt(5)) < 1e-12
    assert abs(abs(np.trace(W)) - 1) < 1e-12
    for j, k in product(range(8), repeat=2):
        M = matrix_power(W, -k) @ matrix_power(S, j)
        assert (norm(M - np.diag(np.diag(M))) < 1e-12) == (
            j % 2 == 0 and (j-k) % 4 == 0)
    print('Different single-step spectra, 64 coincidences tested for shared square')


def timing_cost():
    # Exhaust all deterministic coarse encoders for five equiprobable phases.
    # The optimum decoder selects the most probable label per code letter.
    prior = np.array([7, 4, 3, 2, 1])
    for d in range(1, 6):
        uniform = biased = 0
        for mapping in product(range(d), repeat=5):
            uniform = max(uniform, len(set(mapping)))
            val = sum(max((prior[i] for i in range(5) if mapping[i] == a),
                          default=0) for a in range(d))
            biased = max(biased, val)
        assert uniform == d and biased == sum(prior[:d])
    print('4425 deterministic timing encoders, uniform and biased optima matched')


if __name__ == '__main__':
    wedge_controls()
    clock_controls()
    timing_cost()
