"""Conditional Bell recovery with coarse classical tags."""

from math import pi, sin, sqrt
import numpy as np


def unitary(q):
    basis = np.array([np.eye(2), [[0, 1j], [1j, 0]], [[0, 1], [-1, 0]],
                      [[1j, 0], [0, -1j]]], dtype=complex)
    return np.einsum("...i,ijk->...jk", q, basis)


def bell(p, q, kraus):
    tr = np.einsum("kij,tji->kt", kraus, unitary(q))
    return (abs(tr)**2 @ p).sum()/4


def frame(p, q, bins):
    total = 0.
    for key in np.unique(bins):
        v, w = q[bins == key], p[bins == key]
        eig, vec = np.linalg.eigh((v.T*w) @ v)
        correction = unitary(vec[:, -1]).conj().T
        score = bell(w, v, correction[None])
        assert abs(score - eig[-1]) < 2e-12
        h = w.sum()
        spread = w @ (1-(v @ v.T)**2) @ w
        assert spread/(2*h)-1e-12 <= h-score <= spread/h+1e-12
        total += score
    return total / p.sum()


def coin(c):
    s = sqrt(1-c*c)
    return np.array([[c, s], [s, -c]])


def contacts(L, T, a, b, launch):
    """Remove every coincidence after shifting."""
    C = np.kron(coin(a), coin(b))
    state = {(-L, L): launch}
    out = {}
    for t in range(1, T+1):
        shifted = {}
        for (x, y), values in state.items():
            mixed = C @ values
            for j, (u, v) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
                i, k = x+u, y+v
                if i == k:
                    assert j == 1
                    out[i, t] = abs(mixed[j])**2
                else:
                    shifted.setdefault((i, k), np.zeros(4, complex))[j] = mixed[j]
        state = shifted
    assert abs(sum(out.values()) + sum(np.linalg.norm(v)**2 for v in state.values()) - 1) < 1e-12
    return out


def partition(p, phase, K, chronological=False):
    """Exact combinatorial recurrence with floating-point segment values."""
    n = len(p)
    order = np.arange(n) if chronological else np.argsort(phase % (2*pi))
    K, best = min(K, n), -1.
    for start in range(1 if chronological else n):
        ids = np.roll(order, -start)
        prefix = np.r_[0., np.cumsum((p*np.exp(1j*phase))[ids])]
        score = abs(prefix[:, None] - prefix[None, :])
        score[np.triu_indices(n+1)] = -np.inf
        prev = np.full(n+1, -np.inf)
        prev[0] = 0.
        back = []
        for _ in range(K):
            trial = score + prev[None, :]
            back.append(trial.argmax(axis=1))
            prev = trial.max(axis=1)
        if prev[n] > best:
            best = prev[n]
            labels = np.empty(n, int)
            j = n
            for h in reversed(range(K)):
                i = back[h][j]
                labels[ids[i:j]] = h
                j = i
            assert j == 0
    q = np.column_stack((np.cos(phase/2), np.zeros((n, 2)), np.sin(phase/2)))
    F = (1 + best/p.sum())/2
    assert abs(frame(p, q, labels)-F) < 2e-12
    return F


def brute(p, phase, K):
    # All labelled assignments, including empty groups.
    number = np.arange(K**len(p))
    sums = np.zeros((K, len(number)), complex)
    for j, value in enumerate(p*np.exp(1j*phase)):
        sums[(number // (K**j)) % K, number] += value
    return (1 + np.max(abs(sums).sum(axis=0))/p.sum())/2


def lower(K):
    return (1 + sin(pi/K)/(pi/K))/2


def checks():
    rng = np.random.default_rng(265)
    for _ in range(40):
        p = rng.uniform(.01, 1., 9)
        p /= p.sum()
        q = rng.normal(size=(9, 4))
        q /= np.linalg.norm(q, axis=1)[:, None]
        F = frame(p, q, np.zeros(9, int))
        v = rng.normal(size=(6, 2)) + 1j*rng.normal(size=(6, 2))
        kraus = np.linalg.qr(v)[0].reshape(3, 2, 2)
        assert bell(p, q, kraus) <= F+1e-12
    assert abs(frame(np.ones(4), np.eye(4), np.zeros(4, int))-0.25) < 1e-12
    print("40 quaternion frames, direct Bell tests and four equal Pauli marks passed.")
    cases = 0
    for n in range(2, 9):
        for sample in range(2):
            theta = rng.uniform(-12, 12, n)
            if sample:
                theta[0] = theta[-1]
            p = rng.uniform(.01, 1., n)
            for K in (1, 2, 3, 4):
                f = partition(p, theta, K)
                assert abs(f-brute(p, theta, K)) < 2e-12
                assert f >= lower(K)-1e-12
                cases += 1
    print(cases, "circular partitions matched exhaustive assignments.")
    N = 64
    print("K   universal clock floor    64 equal phases")
    for K in (1, 2, 4, 8):
        score = partition(np.ones(N), 2*pi*np.arange(N)/N, K)
        exact = (1 + K*sin(pi/K)/(N*sin(pi/N)))/2
        assert abs(score-exact) < 2e-12
        print(f"{K}        {lower(K):.9f}          {score:.9f}")


def examples():
    c = 1/sqrt(2)
    psi = np.kron(coin(c), coin(c)).T @ (np.array([2, 1, 0, 0])/sqrt(5))
    tags = contacts(1, 2, c, c, psi)
    assert abs(tags[0, 1]-.2) < 1e-12 and abs(tags[1, 2]-.2) < 1e-12
    assert abs(sum(tags.values())-.4) < 1e-12
    p = np.array([tags[0, 1], tags[1, 2]])
    plain = frame(p, np.eye(4)[[0, 0]], np.zeros(2, int))
    hidden = frame(p, np.eye(4)[[3, 0]], np.zeros(2, int))
    exact = frame(p, np.eye(4)[[3, 0]], np.arange(2))
    assert np.allclose([plain, hidden, exact], [1., .5, 1.], atol=1e-12, rtol=0)
    print("Two ticks, both hit masses 0.2. Plain, hidden and exact scores 1, 0.5, 1.")
    psi = np.array([1, 2j, -1, -1])/sqrt(7)
    tags = contacts(3, 24, .6, .8, psi)
    weights = np.zeros(25)
    for (_, t), value in tags.items():
        weights[t] += value
    theta = np.arange(3, 25)*pi*(sqrt(5)-1)
    print(f"24 ticks, L=3, hit probability {weights.sum():.9f}. Conditional Bell scores.")
    print("bits   optimal phase groups    contiguous time groups")
    for bits in range(4):
        f = partition(weights[3:], theta, 2**bits)
        chrono = partition(weights[3:], theta, 2**bits, chronological=True)
        assert f >= lower(2**bits)-1e-12 and f >= chrono-1e-12
        print(f"{bits}          {f:.9f}               {chrono:.9f}")


def clock_limit():
    # Direct finite deadlines. Array indices count each walker's right steps.
    C = np.kron(coin(.6), coin(.8))
    print("Fixed irrational clock, T=3L, RR launch")
    print("L       mass         first three absolute phase moments")
    for L in (4, 12, 24, 48, 96):
        T = 3*L
        y = np.eye(4)[:, 0, None, None]
        p = np.zeros(T+1)
        for t in range(1, T+1):
            mix = (C @ y.reshape(4, -1)).reshape(4, t, t)
            y = np.zeros((4, t+1, t+1))
            for j, (u, v) in enumerate(((1, 1), (1, 0), (0, 1), (0, 0))):
                y[j, u:u+t, v:v+t] = mix[j]
            if t >= L:
                j = np.arange(t-L+1)
                p[t] = np.sum(y[:, j+L, j]**2)
                y[:, j+L, j] = 0.
        assert abs(p.sum()+np.sum(y*y)-1) < 1e-12
        if L == 4:
            ref = np.zeros_like(p)
            for (_, t), value in contacts(L, T, .6, .8, np.eye(4)[0]).items():
                ref[t] += value
            assert np.max(abs(ref-p)) < 1e-12
        theta = pi*(sqrt(5)-1)*np.arange(T+1)
        moments = [abs(p @ np.exp(1j*h*theta))/p.sum() for h in (1, 2, 3)]
        print(f"{L:2d}   {p.sum():.7f}   ", *(f"{v:.7f}" for v in moments))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    checks()
    examples()
    clock_limit()
