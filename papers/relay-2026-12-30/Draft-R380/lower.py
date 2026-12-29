"""Frozen-clock lower bounds. Python 3 and NumPy only. No files or network."""
from itertools import product
import numpy as np


def require(condition, reason):
    if not condition:
        raise AssertionError(reason)


def rank(columns):
    """Binary rank, with a nonnegative integer as a column of bits."""
    pivots = {}
    for x in columns:
        while x:
            high = x.bit_length()
            if high not in pivots:
                pivots[high] = x
                break
            x ^= pivots[high]
    return len(pivots)


def edge(i):
    return (1 << (i % 5)) | (1 << ((i+1) % 5))


def plan(L, repair=True):
    prefix = 4 if repair and L % 5 == 0 else 0
    m = L - prefix
    labels = list(range(prefix)) + [i % 5 for i in range(m)]
    return labels, m % 5


def frames(L, repair=True):
    labels, m = plan(L, repair)
    return [edge(labels[j % L] + m*(j // L)) for j in range(2*L+4)]


def check_binary_frames():
    count = 0
    for L in range(1, 257):
        p = frames(L)
        for start in range(L):
            x = p[start:start+4]
            y = p[start+L:start+L+4]
            require(rank(x) == 4, ("first four", L, start))
            require(rank([a ^ b for a, b in zip(x, y)]) == 4,
                    ("repeated signs", L, start))
            count += 1
    print(f"GF(2) first-four and difference ranks: all {count} phases for L=1..256 passed")


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Z = np.diag([1, -1]).astype(complex)
Y = 1j * X @ Z
pauli = [I, X, Y, Z]
P = [np.kron(X, I), np.kron(Z, I), np.kron(X, X), np.kron(I, Z), np.kron(Z, Y)]
eye = np.eye(4, dtype=complex)
W = eye.copy()
for p in P[:4]:
    W = (eye + 1j*p) @ W / np.sqrt(2)


def close(a, b):
    return np.allclose(a, b, atol=1e-11, rtol=0)


def check_rotation():
    require(close(W.conj().T @ W, eye), "rotation unitarity")
    for i, p in enumerate(P):
        rotated = W.conj().T @ p @ W
        next_p = P[(i+1) % 5]
        require(close(rotated, next_p) or close(rotated, -next_p), ("rotation", i))
    print("Two-qubit rotation: unitary and all five Pauli labels rotated as specified")


def histories(L, start, n, repair=True):
    """All bath products at fixed starting clock phase before sign averaging."""
    labels, m = plan(L, repair)
    wrap = np.linalg.matrix_power(W, m)
    h = eye[None, :, :]
    keys = np.zeros(1, dtype=np.int64)
    for t in range(n):
        j = (start+t) % L
        h = np.concatenate((h, P[labels[j]] @ h))
        keys = np.concatenate((keys, keys ^ (1 << j)))
        if j == L-1:
            h = wrap @ h
    return h.reshape(-1, 16)/2, keys


def check_dephasing():
    count = 0
    for L in range(1, 11):
        for start in range(L):
            h4, _ = histories(L, start, 4)
            require(close(h4 @ h4.conj().T, np.eye(16)), ("four Choi", L, start))
            h, keys = histories(L, start, L+4)
            # Different keys vanish exactly by the independent sign average.
            # Check every same-key Gram entry for every starting phase.
            buckets = h[np.argsort(keys)].reshape(1 << L, 16, 16)
            require(np.all(np.bincount(keys) == 16), ("key count", L, start))
            gram = buckets @ buckets.conj().transpose(0, 2, 1)
            require(close(gram, np.eye(16)), ("full averaged Choi", L, start))
            count += len(buckets)
    print(f"Dephasing L=1..10: four-call Gram and {count} complete same-key Gram blocks passed")
    # Original attempt with an unbroken five-cycle fails at L=5.
    for start in range(5):
        h, keys = histories(5, start, 6, repair=False)
        w = 1 + (1 << 5)
        require(keys[w] == keys[0] and close(np.vdot(h[0], h[w]), 1),
                "failed construction no longer reproduced")
    print("Retained failure at L=5 without repair: normalized overlap of 000000 and 100001 is 1")


def check_list_averages():
    # Exact list averages for the bare dephasing clock and the FIFO replacement.
    # Characters index all transferred logical mismatches or Pauli strings.
    for alphabet, delays in [(2, [0]), (4, [0, 4])]:
        signs = (np.array([[1, 1], [1, -1]], dtype=np.int8) if alphabet == 2 else
                 np.array([[1, 1, 1, 1], [1, 1, -1, -1],
                           [1, -1, 1, -1], [1, -1, -1, 1]], dtype=np.int8))
        if alphabet == 4:
            for i, j in product(range(4), repeat=2):
                require(close(pauli[i] @ pauli[j] @ pauli[i], signs[i, j]*pauli[j]),
                        "Pauli character")
        for L in range(1, 6):
            words = np.array(list(product(range(alphabet), repeat=L)), dtype=np.int8)
            for k in delays:
                for start in range(L):
                    response = np.ones((len(words), len(words)), dtype=np.int8)
                    for t in range(L):
                        j = (start+k+t) % L
                        response *= signs[words[:, j, None], words[None, :, t]]
                    totals = response.sum(axis=0)
                    require(totals[0] == len(words) and not np.any(totals[1:]),
                            ("character average", alphabet, L, k, start))
                    # The first two visits to a repeated address have identical signs.
                    twice = signs[words[:, (start+k) % L], 1]**2
                    require(np.all(twice == 1), "repeat witness")
    print("Frozen lists L=1..5: every logical or Pauli character average passed at every phase")
    print("Bare clock and FIFO retain a nonzero repeated-address character on the next call")


def check_queue():
    # Direct check of the FIFO action, including the complex phases on basis
    # vectors. Equality on that basis proves the coherent action by linearity.
    count = 0
    for L in range(1, 6):
        n = 4 + L
        masks = [(3*t+2) % 4 for t in range(L)]
        data = np.arange(1 << (4+n))
        bit = [(data >> j) & 1 for j in range(4+n)]
        for start in range(L):
            bath = sum(bit[j] << j for j in range(4))
            amplitude = np.ones(len(data), dtype=complex)
            for t in range(n):
                front = bath & 1
                bath = (bath >> 1) | (bit[4+t] << 3)
                mask = masks[(start+t) % L]
                out = front ^ int(mask in (1, 2))
                amplitude *= pauli[mask][out, front]
                require(np.array_equal(out, bit[t] ^ int(mask in (1, 2))),
                        ("output wiring", L, t))
            expected = np.ones(len(data), dtype=complex)
            for t in range(n):
                mask = masks[(start+t) % L]
                if mask in (2, 3):
                    expected *= 1-2*bit[t]
                if mask == 2:
                    expected *= 1j
            require(close(amplitude, expected) and np.array_equal(bath, data >> n),
                    ("FIFO phases or retained inputs", L, start))
            count += len(data)
    print(f"Four-cell FIFO wiring and phases: {count} computational basis cases passed")


if __name__ == "__main__":
    check_binary_frames()
    check_rotation()
    check_dephasing()
    check_list_averages()
    check_queue()
    print("All checks passed. These are finite calculations, not measurements.")
