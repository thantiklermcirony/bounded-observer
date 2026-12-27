"""Reversible ring receiver and an independent line calculation. NumPy only."""

from math import sqrt
import numpy as np


def turn(h, inverse):
    # Rows are A, B, C, inert marker, completion flag.
    a, b, coast, marker, _ = h
    if inverse:
        h[0], h[1], h[2] = b.copy(), np.where(marker, coast, a), np.where(marker, a, coast)
    else:
        h[0], h[1], h[2] = np.where(marker, coast, b), a.copy(), np.where(marker, b, coast)


def contact(y, h):
    # The parked head bit selects an on-site SWAP, even on a full register.
    b = h[1]
    y[0, b], y[2, b] = y[2, b], y[0, b]
    h[4] ^= h[3] & (b ^ h[2])


def stream(y, h, direction):
    for row, speed in ((0, 1), (1, -1)):
        y[row] = np.roll(y[row], speed * direction, axis=0)
    for row, speed in ((0, 1), (2, -1)):
        h[row] = np.roll(h[row], speed * direction)


def coin(y, c):
    s = sqrt(1 - c*c)
    r, left = y[:2]
    y[0], y[1] = c*r + s*left, s*r - c*left


def tick(y, h, c):
    """The entire update. No time, position, depth or deadline input."""
    coin(y, c)
    stream(y, h, 1)
    contact(y, h)
    turn(h, False)


def undo(y, h, c):
    turn(h, True)
    contact(y, h)
    stream(y, h, -1)
    coin(y, c)


def launch(N, L, M, phase=0):
    # Two columns propagate both basis inputs, with the same control state.
    y = np.zeros((3, N, 2), dtype=complex)
    y[:2, 0] = np.eye(2)
    h = np.zeros((5, N), dtype=bool)
    h[phase, L] = h[3, M] = True
    return y, h


def line(L, T, c):
    """Reference with an external cut, no ring, and no head."""
    s = sqrt(1 - c*c)
    U = np.array([[c, s], [s, -c]])
    state = {0: np.eye(2)}
    recorded = np.zeros((T//2, 2))
    for t in range(1, T+1):
        z = {}
        for x, rows in state.items():
            for mode, shift in enumerate((1, -1)):
                z.setdefault(x+shift, np.zeros((2, 2)))[mode] = U[mode] @ rows
        boundary = L + (t+1)//2
        state = {}
        for x, rows in z.items():
            if x < boundary:
                state[x] = rows
            elif np.any(rows):
                assert x == boundary and t % 2 == 0 and not rows[1].any()
                recorded[t//2-1] = rows[0]
        yield state, recorded


def close(actual, expected):
    assert np.max(np.abs(actual - expected)) < 3e-12


def trial(L, T, c):
    M = L + T//2
    N = M + T + 1
    y, h = launch(N, L, M)
    initial = y.copy(), h.copy()
    for t, (state, recorded) in enumerate(line(L, T, c), 1):
        tick(y, h, c)
        assert h[:3].sum() == 1
        assert h[2 if t == T else t % 2, L + (t+1)//2]
        assert h[4, M] == (t == T)
        ref = np.zeros_like(y)
        for x, rows in state.items():
            ref[:2, x % N] = rows
        ref[2, L+1:M+1] = recorded
        close(y, ref)
        rows = y.reshape(-1, 2)
        close(rows.conj().T @ rows, np.eye(2))
    saved = y[2].copy()
    for _ in range(N-1):
        tick(y, h, c)
        assert h[4, M] and np.array_equal(saved, y[2])
    tick(y, h, c)
    assert not h[4].any() and h[0, M] and np.array_equal(saved, y[2])
    for _ in range(T+N):
        undo(y, h, c)
    close(y, initial[0])
    assert np.array_equal(h, initial[1])
    return np.linalg.eigvalsh(saved.conj().T @ saved)


def controls():
    c, s = 0.6, 0.8
    y, h = launch(12, 2, 6)
    for state, out in line(2, 8, c):
        tick(y, h, c)
    diff = y[2, 3:7] - out
    close(diff[:-1], 0.)
    close(diff[-1], s*c**6*np.array([s, -c]))
    print(f"Short ring N=12, extra row norm at tick 8 = {np.linalg.norm(diff[-1]):.7f}")
    y, h = launch(16, 1, 4, phase=1)
    tick(y, h, c)
    close(y[2, 1], np.array([c, s]))
    print("Opposite launch phase at L=1 writes at tick 1 instead of tick 2.")
    rng = np.random.default_rng(26317)
    for _ in range(32):
        y = rng.normal(size=(3, 19, 2)) + 1j*rng.normal(size=(3, 19, 2))
        h = rng.integers(0, 2, size=(5, 19), dtype=np.uint8).astype(bool)
        y0, h0 = y.copy(), h.copy()
        for _ in range(13):
            tick(y, h, c)
        for _ in range(13):
            undo(y, h, c)
        close(y, y0)
        assert np.array_equal(h, h0)
    print("32 inverse checks with arbitrary control bits and occupied slots passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("Depth  T  ring N  c  stored minimum  stored maximum")
    for L, T in ((1, 6), (2, 8), (2, 24), (3, 24), (4, 48), (8, 64)):
        for c in (0.4, 0.5, 0.6, 3/sqrt(10)):
            lo, hi = trial(L, T, c)
            print(f"{L:3} {T:4} {L+T//2+T+1:5} {c:.6f} {lo:.8e} {hi:.8e}")
    print("24 rings matched all stored and surviving amplitudes at every target tick.")
    print("Each held the archive throughout N flagged ticks and reversed to launch.")
    controls()
