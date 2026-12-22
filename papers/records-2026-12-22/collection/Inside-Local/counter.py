"""Odd returns can correlate before a signal arrives. See Shield.md.

Sparse simulation of the actual two-qubit layers. No resets or intermediate
projections. Bit positions encode a graph built from the scheduled gates.
"""
from collections import defaultdict, deque
from math import sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")

TOL = 2e-12
I = np.eye(4)
SWAP = I[[0, 2, 1, 3]]
H = np.array([[1., 1.], [1., -1.]]) / sqrt(2)
BELL = I[[0, 1, 3, 2]] @ np.kron(H, np.eye(2))
CZ = np.diag([1., 1., 1., -1.])
for gate in (SWAP, BELL, BELL.T, CZ):
    assert np.max(abs(gate.T @ gate - I)) < TOL


def build(n, t, interact):
    """One pulse of n layers. The stationary extra flag is local to each root."""
    assert n >= 3 and t >= 3 and n % 2 == t % 2 == 1
    s, r = n // 2, t // 2
    layers = [[] for _ in range(n)]
    vertices = []

    def new():
        vertices.append(len(vertices))
        return vertices[-1]

    def add(layer, i, j, gate):
        layers[layer].append((i, j, gate))

    def lane(start, end):
        v = [start] + [new() for _ in range(r*n - 1)] + [end]
        for k in range(r*n):
            add(k % n, v[k], v[k+1], SWAP)

    def side():
        A, B, C, flag = new(), new(), new(), new()
        lane(A, B)
        lane(C, A)
        inner = [B] + [new() for _ in range(2*s - 1)] + [C]
        for k in range(2*s):
            add(k + int(k >= s), inner[k], inner[k+1], SWAP)
        return (A, flag), inner[s]

    left, x = side()
    right, y = side()
    path = [x] + [new() for _ in range(n-1)] + [y]
    add(0, path[s], path[s+1], BELL)
    add(n-1, path[s], path[s+1], BELL.T)
    for k in range(1, s):
        for p in (path, path[::-1]):
            add(k, p[s-k+1], p[s-k], SWAP)
            add(n-1-k, p[s-k+1], p[s-k], SWAP)
    # The control keeps the same geometry but substitutes identity gates.
    for p in (path, path[::-1]):
        add(s, p[0], p[1], CZ if interact else I)

    adj = defaultdict(set)
    for layer in layers:
        used = set()
        for u, v, _ in layer:
            assert u != v and u not in used and v not in used
            used.update((u, v))
            adj[u].add(v)
            adj[v].add(u)
    for u, v in (left, right):
        adj[u].add(v)
        adj[v].add(u)
    dist = {u: 0 for u in left}
    queue = deque(left)
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    d = min(dist[u] for u in right)
    assert len(dist) == len(vertices)
    assert d == (t+1)*n-1 and d > t*n

    # Exact causal support check, allowing each gate its entire edge.
    reach = set(left)
    for _ in range(t):
        for layer in layers:
            reach |= {w for u, v, _ in layer if u in reach or v in reach
                      for w in (u, v)}
    assert reach.isdisjoint(right)
    return layers, left, right, d, len(vertices)


def evolve(state, layers):
    for layer in layers:
        for i, j, gate in layer:
            out = defaultdict(float)
            for word, coeff in state.items():
                col = 2*((word >> i) & 1) + ((word >> j) & 1)
                rest = word & ~((1 << i) | (1 << j))
                for k, val in enumerate(gate[:, col]):
                    if val:
                        out[rest | ((k//2) << i) | ((k % 2) << j)] += coeff*val
            state = {key: value for key, value in out.items() if value}
    return state


def code(pair, param):
    root, flag = pair
    return ({0: 1.}, {1 << root: sqrt(1-param), 1 << flag: sqrt(param)})


def gram(clean, current):
    return np.array([[sum(z*v.get(w, 0.) for w, z in u.items())
                      for v in current] for u in clean])


def check(n, t, a, b, interact):
    layers, left, right, d, size = build(n, t, interact)
    clean = [{l | r: u*v for l, u in L.items() for r, v in R.items()}
             for L in code(left, a) for R in code(right, b)]
    live = clean
    assert np.max(abs(gram(clean, clean) - I)) < TOL
    for k in range(1, t+1):
        live = [evolve(v, layers) for v in live]
        assert np.max(abs(gram(live, live) - I)) < TOL
        assert abs(live[0].get(0, 0.) - 1) < TOL
        F = gram(clean, live)
        expected = np.diag([1., b, a, a*b])
        if k == t:
            if interact:
                expected[3, 3] += (1-a)*(1-b)
            else:
                expected = I
        assert np.max(abs(F-expected)) < TOL
        Fleft, Fright = F[::2, ::2], F[:2, :2]
        gap = np.max(abs(F - np.kron(Fleft, Fright)))
        assert abs(gap - ((1-a)*(1-b) if interact and k == t else 0.)) < TOL
    return d, size, F[2, 2], F[1, 1], F[3, 3], gap


def main():
    a = b = 299047 / 3125000
    print('a=b=%.8f. Values at pulse t. Gap is max absolute entry.' % a)
    print(' n  t layers distance qubits       F10       F01       F11       gap')
    for n, t in [(3, 3), (3, 5), (5, 3), (5, 7), (7, 5), (9, 9)]:
        print('%2d %2d %6d %8d %6d  %.6f  %.6f  %.6f  %.6f' %
              (n, t, n*t, *check(n, t, a, b, True)))
    count = 0
    for n in (3, 5, 7):
        for t in (3, 5, 7):
            for a, b in [(0., 0.), (.2, .7), (.875, .4), (1., .625)]:
                for interact in (False, True):
                    check(n, t, a, b, interact)
                    count += 1
    print('%d extra runs including controls and endpoints. Tolerance %.0e.' %
          (count, TOL))


if __name__ == '__main__':
    main()
