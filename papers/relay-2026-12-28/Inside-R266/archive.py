"""Two distinguishable walkers. Reversible local pair capture versus a cut line."""

from math import sqrt
import numpy as np


def coin(c):
    s = sqrt(1-c*c)
    return np.array([[c, s], [s, -c]])


def launch(L, N, B):
    # Four columns represent all input directions RR, RL, LR, LL.
    y = np.zeros((2, 2, N, N, 4))
    y[:, :, -L, L] = np.eye(4).reshape(2, 2, 4)
    return y, np.zeros((B, N, 4))


def mix(y, a, b):
    return np.einsum("ik,jl,klxyr->ijxyr", coin(a), coin(b), y)


def shift(y, direction):
    for i, p in enumerate((1, -1)):
        for j, q in enumerate((1, -1)):
            y[i, j] = np.roll(y[i, j], (direction*p, direction*q), axis=(0, 1))


def swap(y, tags):
    x = np.arange(tags.shape[1])
    y[0, 1, x, x], tags[0] = tags[0].copy(), y[0, 1, x, x]


def tick(y, tags, a, b):
    y = mix(y, a, b)
    shift(y, 1)
    tags = np.roll(tags, 1, axis=0)
    swap(y, tags)
    return y, tags


def reverse(y, tags, a, b):
    swap(y, tags)
    tags = np.roll(tags, -1, axis=0)
    shift(y, -1)
    return mix(y, a, b), tags


def line(L, T, a, b):
    # Independent reference. Capture every coincidence with a new time label.
    U = np.kron(coin(a), coin(b))
    state = {(-L, L): np.eye(4)}
    hits = {}
    for t in range(1, T+1):
        next_state = {}
        for (x, y), rows in state.items():
            mixed = U @ rows
            for j, (p, q) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
                u, v = x+p, y+q
                if u == v:
                    assert j == 1 and t >= L and (t-L-u) % 2 == 0
                    hits[t, u] = mixed[j]
                else:
                    assert u < v
                    next_state.setdefault((u, v), np.zeros((4, 4)))[j] = mixed[j]
        state = next_state
        yield t, state, hits


def close(x, y):
    assert np.max(abs(x-y)) < 2e-12


def trial(L, T, a, b):
    N, B = 2*(L+T)+1, T-L+1
    y, tags = launch(L, N, B)
    for t, state, hits in line(L, T, a, b):
        y, tags = tick(y, tags, a, b)
        expected = np.zeros_like(y)
        for (u, v), rows in state.items():
            expected[:, :, u, v] = rows.reshape(2, 2, 4)
        close(y, expected)
        saved = np.zeros_like(tags)
        for (time, x), row in hits.items():
            saved[t-time, x] = row
        close(tags, saved)
        live, store = y.reshape(-1, 4), tags.reshape(-1, 4)
        close(live.T @ live + store.T @ store, np.eye(4))
    assert len(hits) == B*(B+1)//2
    print(f"L={L} T={T} N={N} B={B} coins={a},{b} bins={len(hits)}")
    for _ in range(T):
        y, tags = reverse(y, tags, a, b)
    y0, empty = launch(L, N, B)
    close(y, y0)
    close(tags, empty)


def failures():
    a, b = 0.6, 0.8
    U = np.kron(coin(a), coin(b))
    # Choose a launch which goes inward with certainty on the first shift.
    inward = U.T[:, 1]
    y, tags = launch(1, 13, 2)
    for t in (1, 2, 3):
        y, tags = tick(y, tags, a, b)
        total = np.linalg.norm(tags @ inward)**2
        assert abs(total - (t <= 2)) < 1e-12
    close(y[0, 1, 0, 0] @ inward, np.array(1.))
    print("Two slots, inward launch at L=1. Stored probabilities 1, 1, 0.")
    # In a short even ring the paths LLR and RRL meet at the opposite site.
    outward = U.T[:, 2]
    y, tags = launch(4, 10, 4)
    for _ in range(3):
        y, tags = tick(y, tags, a, b)
    amp = tags[0, 5] @ outward
    assert abs(amp + 0.2304) < 1e-12
    print(f"Short ring N=10 at L=4. Tick 3 spurious stored probability {amp**2:.8f}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for args in ((1, 1, .5, .5), (1, 9, .4, .6), (2, 10, .5, .5),
                 (3, 16, .6, .8), (5, 16, .8, .6), (6, 20, .5, .5)):
        trial(*args)
    print("All four launch columns, all times, signals and tags matched and inverted.")
    failures()
