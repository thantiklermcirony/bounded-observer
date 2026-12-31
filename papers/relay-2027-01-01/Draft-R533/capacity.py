"""Finite controls for Capacity.md. Python 3.10+ and NumPy, no file writes.
The integer checks enumerate cut sets independently of the planning algorithm.
The state checks use fixed seeds. No experimental data.
"""
from itertools import product
import numpy as np


def same(x, y):
    np.testing.assert_allclose(x, y, atol=2e-10, rtol=0)


def deficit(nodes):
    # Each node is (q, e, c) including node zero (a, 0, a).
    b = D = 0
    for q, e, c in nodes:
        w = b + q - e
        D += max(0, w-c)
        b = max(-c, min(c, w))
    return D


def cuts(nodes):
    # Full independent enumeration of all subsets of time nodes.
    best = 0
    for x in product((0, 1), repeat=len(nodes)):
        y = x + (0,)
        val = sum((q-e)*y[i] - c*abs(y[i]-y[i+1])
                  for i, (q, e, c) in enumerate(nodes))
        best = max(best, val)
    return best


def intervals(nodes):
    for s in range(len(nodes)):
        demand = 0
        for t in range(s, len(nodes)):
            q, e, c = nodes[t]
            demand += q-e
            if demand > c + (nodes[s-1][2] if s else 0):
                return False
    return True


def plan(nodes):
    a = nodes[0][0]
    assert nodes[0] == (a, 0, a)
    visible = [('B', 0, j) for j in range(a)]
    pending = visible.copy()
    hidden, available, fixed, routes = [], [], [], []
    for t, (q, e, c) in enumerate(nodes[1:], 1):
        assert q+e+c >= nodes[t-1][2]
        new = [('Q', t, j) for j in range(q)]
        out = [('E', t, j) for j in range(e)]
        visible.extend(new)
        hidden.extend(out)
        pending.extend(new)
        available.extend(out)
        # Initial B demands are first. A match routes the input intact.
        while pending and available:
            routes.append((pending.pop(0), available.pop(0)))
        available = available[:c]
        old = sum(slot[0] == 'B' for slot in pending)
        if old > c:
            # Inputs spilling past the cut must go into current questions.
            for _ in range(old-c):
                left, right = pending.pop(0), pending.pop()
                assert left[0] == 'B' and right[:2] == ('Q', t)
                routes.append((left, right))
        if len(pending) > c:
            dropped = pending[c:]
            assert all(v[0] == 'Q' for v in dropped)
            fixed.extend(dropped)
            pending = pending[:c]
        assert not (pending and available)
    last = [('C', len(nodes), j) for j in range(nodes[-1][2])]
    hidden.extend(last)
    routes.extend(zip(pending, last))
    used = [v for pair in routes for v in pair] + fixed
    assert len(used) == len(set(used))
    assert set(visible) <= set(used) <= set(visible + hidden)
    for t, (_, _, c) in enumerate(nodes):
        crossings = sum(min(x[1], y[1]) <= t < max(x[1], y[1])
                        for x, y in routes)
        assert crossings <= c
    direct = sum(y[0] == 'Q' for x, y in routes)
    assert 2*direct+len(fixed) == deficit(nodes)
    return visible, hidden, routes, fixed


def distance(rho, sigma):
    return np.abs(np.linalg.eigvalsh(rho-sigma)).sum()/2


def check_states(nodes, rng):
    visible, hidden, routes, fixed = plan(nodes)
    a = nodes[0][0]
    qslots = visible[a:]
    slots = qslots + hidden
    ids = {slot: i for i, slot in enumerate(slots)}
    # Isometry in output basis order Q then exports and terminal memory.
    # A B edge routes an input qubit. A Q-E edge prepares a Bell pair.
    V = np.zeros([2]*len(slots)+[2**a])
    for old in product((0, 1), repeat=a):
        col = sum(bit << (a-i-1) for i, bit in enumerate(old))
        for bits in product((0, 1), repeat=len(routes)-a):
            it = iter(bits)
            state = [0]*len(slots)
            for x, y in routes:
                if x[0] == 'B':
                    value = old[x[2]]
                else:
                    value = next(it)
                    state[ids[x]] = value
                state[ids[y]] = value
            V[tuple(state)+(col,)] = 2**(-(len(routes)-a)/2)
    V = V.reshape(2**len(slots), 2**a)
    same(V.T @ V, np.eye(2**a))
    n = 2**len(qslots)
    d = 2**a
    h = 2**len(hidden)
    predicted = 1-2**(-deficit(nodes))
    for trial in range(3):
        psi = np.eye(d) if trial == 0 else (
            rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)))
        psi /= np.linalg.norm(psi)
        # psi has rows B and columns H. Channel acts on H only.
        output = (psi @ V.T).reshape(d*n, h)
        actual = output @ output.conj().T
        target = np.kron(psi @ psi.conj().T, np.eye(n)/n)
        err = distance(actual, target)
        assert err <= predicted + 2e-10
        if trial == 0:
            same(err, predicted)
            assert np.linalg.matrix_rank(actual, tol=1e-10) == d*n >> deficit(nodes)


def check_interfaces():
    # Basis-only independence permits correlations under a different readout.
    gates = np.array([[1, 1], [1, -1]], float)
    hadamard = gates / np.sqrt(2)
    psi = gates/2
    same(psi**2, np.full((2, 2), .25))
    same((hadamard @ psi)**2, np.eye(2)/2)
    # Alternate sharp X and Z with one hidden carrier and fresh visible slots.
    psi = np.array([[1., 0.]])
    for L in range(1, 9):
        basis = hadamard if L % 2 else np.eye(2)
        psi = np.vstack([psi @ np.outer(v, v) for v in basis])
        same(np.sum(psi**2, axis=1), 2.**(-L))
        same(psi.T @ psi, np.eye(2)/2)
        same(distance(psi @ psi.T, np.eye(2**L)/2**L), 1-2.**(1-L))
        assert deficit([(0,0,0)] + [(1,0,1)]*L) == L-1
    # Biased independent bits. Keep K histories plus a hidden input copy.
    p = np.array([4, 2, 2, 1])/9
    for K in range(1, 5):
        chosen = np.where(np.arange(4) < K, p, 0.)
        chosen /= chosen.sum()
        psi = np.zeros((4, K))
        psi[np.arange(K), np.arange(K)] = np.sqrt(chosen[:K])
        for d in (1, 2, 3):
            rho = np.kron(psi @ psi.T, np.eye(d)/d)
            target = np.kron(np.diag(p), np.eye(d)/d)
            same(distance(rho, target), p[K:].sum())
            assert np.linalg.matrix_rank(rho) == K*d


def main():
    rng = np.random.default_rng(533)
    count = states = 0
    for a in range(3):
        for rounds in product(list(product(range(3), repeat=3)), repeat=3):
            nodes = ((a, 0, a),) + rounds
            if any(sum(nodes[t]) < nodes[t-1][2] for t in range(1, len(nodes))):
                continue
            count += 1
            D = deficit(nodes)
            assert D == cuts(nodes)
            assert (D == 0) == intervals(nodes)
            plan(nodes)
            if (count % 97 == 0 and a+sum(q for q, _, _ in rounds) <= 6 and
                    sum(q+e for q, e, _ in rounds)+nodes[-1][2] <= 12):
                check_states(nodes, rng)
                states += 1
    examples = [
        [(0,0,0), (1,2,0), (1,0,0)],   # adequate prefixes, failed late interval
        [(0,0,0), (1,2,1), (1,0,0)],   # carry a half-pair across the cut
        [(1,0,1), (1,0,0)],            # forced direct transfer
        [(2,0,2), (2,0,1), (1,1,0)],   # direct transfer plus fixed bit
        [(0,0,0), (1,0,0), (0,2,0), (1,0,0)],  # disjoint deficits
    ]
    for nodes, expected in zip(examples, [1, 0, 2, 4, 2]):
        assert deficit(nodes) == expected
        check_states(nodes, rng)
        states += 1
    check_interfaces()
    print(f"{count} admissible three-round schedules: cuts, intervals, wiring agree.")
    print(f"{states} state controls: attained rank and trace-distance error.")
    print("Late reset failure 1/2; carrying one qubit repairs it.")
    print("Basis-only and nonuniform capacity checks passed.")
    print(f"534 x 38 = {534*38} setting bits; protected branch bits {3213}.")


if __name__ == "__main__":
    main()
