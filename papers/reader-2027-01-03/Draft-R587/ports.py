"""Reproduce Ports.md. Python 3.11 and NumPy, no external data."""
from collections import deque
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial
from random import Random
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
I = np.eye(2)
AXES = "XYZ"


def word(name):
    out = 1
    for c in name:
        out = np.kron(out, dict(I=I, X=X, Y=Y, Z=Z)[c])
    return out


def local(n, site, letter):
    return word("I" * site + letter + "I" * (n - site - 1))


def step(H, Q):
    return -1j * (H @ Q - Q @ H)


def odd(B, Q):
    return (Q - B @ Q @ B) / 2


def route(matrices):
    R = matrices[0].T @ matrices[0]
    for J in matrices[1:]:
        R = J.T @ (R.trace() * np.eye(3, dtype=int) - R) @ J
    return int(R.trace())


def graph(n, edges):
    out = [set() for _ in range(n)]
    for x, y in edges:
        out[x].add(y)
        out[y].add(x)
    return out


def distances(G, x):
    d = {x: 0}
    todo = deque([x])
    while todo:
        u = todo.popleft()
        for v in G[u]:
            if v not in d:
                d[v] = d[u] + 1
                todo.append(v)
    return d


def paths(G, x, y):
    d = distances(G, y)

    def tail(u):
        if u == y:
            yield [u]
        for v in G[u]:
            if d[v] < d[u]:
                for p in tail(v):
                    yield [u] + p

    return list(tail(x))


def compare_coefficients():
    # Independently propagate with dense commutators and sum all nine axis pairs.
    rng = Random(587)
    total = tied = zero = 0
    for n in [3, 4, 5]:
        for trial in range(12):
            edges = [(v, v + 1) for v in range(n - 1)]
            if trial % 3 == 1:
                edges += [(0, 2), (1, 3)] if n >= 4 else [(0, 2)]
            elif trial % 3 == 2:
                edges += [(0, n - 1)]
            G = graph(n, edges)
            J = {}
            H = sum(local(n, v, rng.choice(AXES)) for v in range(n))
            for u, v in edges:
                if trial == 0:
                    W = np.diag([0, 0, 1])
                elif trial == 3:
                    W = np.outer([1, 0, 0], [0, 0, 1])
                elif trial == 6:
                    W = np.diag([1, 1, 0])
                else:
                    W = np.array(rng.choices(range(-2, 3), k=9)).reshape(3, 3)
                assert W.any()
                J[u, v], J[v, u] = W, W.T
                for i, j in product(range(3), repeat=2):
                    H = H + W[i, j] * local(n, u, AXES[i]) @ local(n, v, AXES[j])
            for x, y in combinations(range(n), 2):
                chains = paths(G, x, y)
                d = len(chains[0]) - 1
                weight = sum(route([J[u, v] for u, v in zip(p, p[1:])]) for p in chains)
                expected = 4 ** (d + 1) * weight
                direct = 0
                for a in AXES:
                    Q = local(n, x, a)
                    for _ in range(d):
                        for b in AXES:
                            assert not odd(local(n, y, b), Q).any()
                        Q = step(H, Q)
                    for b in AXES:
                        W = odd(local(n, y, b), Q)
                        direct += np.vdot(W, W).real / (2 ** n)
                assert direct == expected
                total += 1
                tied += len(chains) > 1
                zero += weight == 0
    print("Path formula versus dense matrices:", total, "pairs,", tied,
          "with multiple shortest paths,", zero, "with zero coefficient")


def forward_polynomials():
    # Deliberately use a correlated hidden state but completely mixed endpoints.
    H = sum(map(word, ["ZZIII", "IXZII", "IIXZI", "IIIXZ", "IXIII"]))
    A, B = word("XIIII"), word("IIIIX")
    N = len(A)
    rho_scaled = 2 * np.eye(N) + word("IIYZI")  # rho times 2N
    # Differentiate both arms at zero. Keep unscaled integer derivatives.
    k = 8
    out = [(A @ rho_scaled + rho_scaled @ A) / 2]
    back = [A]
    for _ in range(k):
        out.append(step(H, out[-1]))
        back.append(-step(H, back[-1]))

    def jet(order, slope):
        num = 0
        for p in range(order + 1):
            q = order - p
            v = np.trace(back[q] @ odd(B, out[p]))
            assert v.imag == 0 and v.real == int(v.real)
            num += comb(order, q) * slope ** q * int(v.real)
        return Fraction(num, 2 * N * factorial(order))

    raw = [jet(r, 1) for r in range(k + 1)]
    assert not any(raw[:7]) and raw[7] == Fraction(-64, 15)
    recovered = []
    for r in range(k + 1):
        c = sum((-1) ** j * comb(k + 1, j + 1) * jet(r, j) for j in range(k + 1))
        recovered.append(c)
    assert not any(recovered[:8]) and recovered[8] == Fraction(4, 9)
    print("Faithful hidden state: ordinary equal waits t^7 =", raw[7],
          "| forward interpolation first survives at t^8 =", recovered[8])
    # Independently sum the actual three-reading branches for positive waits.
    eig, V = np.linalg.eigh(H)
    def U(t):
        return (V * np.exp(-1j * eig * t)) @ V.conj().T
    def adj(W, Q):
        return W @ Q @ W.conj().T
    def measured(t, s):
        result = 0.0
        for a in [-1, 1]:
            R = adj(U(t), adj((np.eye(N) + a*A) / 2, rho_scaled / (2*N)))
            after = sum(adj((np.eye(N) + b*B) / 2, R) for b in [-1, 1])
            for c in [-1, 1]:
                result += a*c * np.trace((np.eye(N) + c*A)/2 @ adj(U(s), R-after)).real
        return result
    for t, s in [(0.19, 0.08), (0.32, 0.41), (0.67, 0.95)]:
        analytic = np.trace(adj(U(s).conj().T, A) @ odd(B, adj(U(t), out[0]))).real / (2*N)
        assert abs(measured(t, s) - analytic) < 1e-12
    print("Positive-time instrument branches: 3 comparisons passed")


def indistinguishable():
    # Left and right ports at sites 0 and 4. Hidden CNOT from 1 to 3.
    common = ["ZZIII", "IZXII", "IIZXI", "IIIXZ"]
    H = sum(map(word, common + ["IXIII", "IIIZI"]))
    K = sum(map(word, common + ["IXIXI", "IZIZI"]))
    W = np.eye(32)[[i ^ (2 if i & 8 else 0) for i in range(32)]]
    assert np.array_equal(W @ H @ W.T, K)
    for site in [0, 4]:
        for a in AXES:
            A = local(5, site, a)
            assert np.array_equal(W @ A, A @ W)
    for model, last, sign in [(H, "YXYZZ", 1), (K, "YYYYZ", -1)]:
        Q, B = word("XIIII"), word("IIIIX")
        for _ in range(6):
            assert not odd(B, Q).any()
            Q = step(model, Q)
        assert np.array_equal(odd(B, Q), sign * 64 * word(last))
    print("Hidden CNOT: graph distances 4 and 3, same nonzero X-X return t^12 =",
          Fraction(64 ** 2, factorial(6) ** 2))
    # The same three visible leaf couplings, two ways to connect the hidden bits.
    outer = [(0, 3), (1, 4), (2, 5)]
    tables = []
    for inner in [[(3, 6), (4, 6), (5, 6)], [(3, 4), (3, 6), (6, 5)]]:
        G = graph(7, outer + inner)
        assert [i for i, adj in enumerate(G) if len(adj) == 1] == [0, 1, 2]
        tables.append([distances(G, i)[j] for i, j in combinations(range(3), 2)])
    assert tables == [[4, 4, 4], [3, 4, 5]]
    print("Commuting seven-site leaf trees: same port law, distance lists", tables)


def prepare():
    H = sum(map(word, ["XXI", "YYI", "IXX", "IYY"]))
    ev, V = np.linalg.eigh(H)
    choices = [np.eye(8)] + [word(w) for w in ["XII", "ZII", "IIX", "IIZ"]]
    choices += [(V * np.exp(-1j * ev * t)) @ V.conj().T for t in [1, 2**0.5]]
    rho = np.diag([1.] + 7*[0.])
    ranks = [1]
    for _ in range(7):
        rho = sum(U @ rho @ U.conj().T for U in choices) / len(choices)
        ranks.append(int(np.linalg.matrix_rank(rho, tol=1e-11)))
    assert ranks[-1] == 8 and all(i < j or i == j == 8 for i, j in zip(ranks, ranks[1:]))
    print("Forgotten random port operations and waits: ranks from pure input", ranks)


def port_controls():
    # Try a Hadamard rotation at any subset of the interior of an Ising chain.
    n = 5
    hidden = range(1, n-1)
    A, B = word("XIIII"), word("IIIIX")
    hits = 0
    for mask in product([0, 1], repeat=n-2):
        enabled = [x for x, bit in zip(hidden, mask) if bit]
        frames = {}
        for bits in product([0, 1], repeat=len(enabled)):
            labels = ["Z"] * n
            for x, bit in zip(enabled, bits):
                if bit:
                    labels[x] = "X"
            frames[bits] = sum(local(n, x, labels[x]) @ local(n, x+1, labels[x+1])
                               for x in range(n-1))
        # List of ordered derivatives, one selected frame per commutator.
        # Store only distinct Pauli expansions and discard irrelevant layers.
        level = [A]
        for r in range(1, n):
            Qs = {}
            for H in frames.values():
                for Q in level:
                    P = step(H, Q)
                    R = sum(odd(local(n, r, b), P) for b in AXES) / 2
                    if R.any():
                        Qs[R.tobytes()] = R
            level = list(Qs.values())
        detected = any(odd(B, Q).any() for Q in level)
        assert detected == all(mask)
        hits += detected
    print("Ising path: tested 8 interior control sets, degree four reached for", hits)


def rebuild(ports, D):
    # A vertex at depth j is identified by all leaves sharing its prefix.
    root = ports[0]
    arms = ports[1:]
    vertices, edges = set(), set()
    for i in arms:
        prev = None
        for j in range(D[root][i]+1):
            node = (j, tuple(h for h in arms
                             if D[root][i]+D[root][h]-D[i][h] >= 2*j))
            vertices.add(node)
            if prev is not None:
                edges.add((prev, node))
            prev = node
    return vertices, edges


def trees():
    rng = Random(587)
    tests = 0
    for n in range(2, 32):
        for _ in range(10):
            G = graph(n, [(rng.randrange(i), i) for i in range(1, n)])
            leaves = [i for i, adj in enumerate(G) if len(adj) == 1]
            root = leaves[0]
            D = {i: distances(G, i) for i in leaves}
            nodes, edges = rebuild(leaves, D)
            # Verify the full incidence relation, with the original ports fixed.
            descendants = {i: set() for i in range(n)}
            for h in leaves[1:]:
                for x in paths(G, root, h)[0]:
                    descendants[x].add(h)
            label = {i: (D[root][i], tuple(sorted(descendants[i]))) for i in range(n)}
            assert len(nodes) == n and set(label.values()) == nodes
            assert edges == {(label[x], label[y]) for x in range(n) for y in G[x]
                             if D[root][x] < D[root][y]}
            tests += 1
    print("Rooted reconstruction:", tests, "unit trees, all vertices and edges matched")
    # Two common leaves 0,1 and private arms of lengths 3 and 4 from vertex 2.
    cross = []
    for shared in range(3):
        E = [(0, 2), (1, 2), (2, 3), (3, 4), (4, 5)]
        j = [2, 3, 4][shared]
        for k in range(6, 10-shared):
            E.append((j, k))
            j = k
        G = graph(10-shared, E)
        assert distances(G, 0)[1] == 2
        for leaf in [0, 1]:
            assert (distances(G, leaf)[5], distances(G, leaf)[j]) == (4, 5)
        cross.append(distances(G, 5)[j])
    assert cross == [7, 5, 3]
    print("Identical partial leaf tables, possible private distances:", cross)


if __name__ == "__main__":
    compare_coefficients()
    forward_polynomials()
    prepare()
    port_controls()
    indistinguishable()
    trees()
