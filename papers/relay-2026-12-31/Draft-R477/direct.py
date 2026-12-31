"""Numerical checks for R477. NumPy double precision, no external inputs."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
from functools import reduce
import numpy as np

def k(*ops):
    return reduce(np.kron, ops)

I = np.eye(2)
X = I[::-1]
Z = np.diag([1., -1.])
Y = 1j * X @ Z
zero, one = I
v = np.array([2, 1, 1, 1, 1]) / np.sqrt(8)
c, s = 2 / 3, np.sqrt(5) / 3
start = k(v[:, None], I)
axis = (7 * X + np.sqrt(5) * Z) / 3
plus = np.linalg.eigh(axis)[1][:, 1]
minus = np.linalg.eigh(axis)[1][:, 0]
chi = (zero + one)/np.sqrt(2)

def waves(sigma):
    # Each trigonometric term gives a 10 by 2 matrix from the initial spin
    # to the final carrier (route, first spin), on successful signs.
    V = k(v[:, None], I, I)
    angles, cosines, sines = [], [], []
    for B, weight in [(1, 0.5), (-1, sigma / 2)]:
        x, move = k(X, I), k(X, X)
        phase = -c*x + s*k(Z, np.diag([1, sigma]))
        SV = np.vstack([a * U for a, U in zip(v, [x, -move, -B*move, -x, phase])])
        G = 8 * V.T @ SV
        if B == -1:
            values = [-np.sqrt(6), np.sqrt(6)]
        elif sigma == 1:
            values = [d * np.sqrt(j / 3) for j in (2, 58) for d in (-1, 1)]
        else:
            values = [a * np.sqrt(6) + 2 * b for a in (-1, 1) for b in (-1, 1)]
        assert np.allclose(np.sort(np.resize(values, 4)), np.linalg.eigvalsh(G))
        for lam in values:
            P = np.eye(4)
            for mu in values:
                if mu != lam:
                    P = P @ (G - mu*np.eye(4)) / (lam - mu)
            h = lam / 8
            theta = np.arccos((1 + h) / 2)
            J = ((h - 1j) * V + (1j - 1) * SV)/2
            angles.append(theta)
            cosines.append(weight * (V @ P)[::2, ::2])
            sines.append(weight * (J @ P)[::2, ::2] / np.sin(theta))
    return np.array(angles), np.array(cosines + sines).reshape(12, 20)

def apply(w, times):
    angles, weights = w
    p = times[:, None] * angles
    return (np.hstack([np.cos(p), np.sin(p)]) @ weights).reshape(-1, 10, 2)

def probs(L, q):
    y = L @ q
    return (abs(y)**2).sum(axis=1), abs(y @ (start @ q).conj())**2

def bloch(L):
    effect = L.conj().transpose(0, 2, 1) @ L
    a, b = effect[:, 0, 0].real, effect[:, 1, 1].real
    m = effect[:, 0, 1]
    return (a+b)/2, np.stack([m.real, -m.imag, (a-b)/2], axis=1)


def physical(sigma):
    # Full register order [route, spin1, spin2, vertex, a, b].
    gamma = [k(Y, X), k(Y, Y), k(Z, I), k(Y, Z)]
    chirality = reduce(np.matmul, gamma)
    assert np.allclose(chirality, k(X, I))
    i4, i8, i32, i160 = (np.eye(n) for n in (4, 8, 32, 160))
    T = [k(X, X, I), k(X, I, X), i8, k(np.diag([c+1j*s, c+1j*s*sigma]), I, I)]
    C = k(chirality, i8)
    S = np.zeros((160, 160), complex)
    S[:32, :32] = C
    for j, (g, t) in enumerate(zip(gamma, T), 1):
        d = (k(i4+g, t) + k(i4-g, t.conj().T))/2
        S[32*j:32*j+32, 32*j:32*j+32] = -C @ d
    R = k(2*np.outer(v, v)-np.eye(5), i32)
    W = (i160 - 1j*R) @ (i160 + 1j*S)/2
    assert np.max(abs(W.conj().T @ W - i160)) < 1.e-13
    return W

def validate(ticks, waveset):
    launch = k(v[:, None], I, I, k(zero, zero, zero)[:, None]).astype(complex)
    early = []
    for sigma, weights in zip((1, -1), waveset):
        W = physical(sigma)
        Q = launch
        early.append([])
        for t, approx in zip(ticks, apply(weights, ticks)):
            if t > 64:
                Q = np.linalg.matrix_power(W, int(t)) @ launch
            if t <= 3:
                state = (Q @ k(chi, zero)).reshape(-1, 4)
                early[-1].append(state.conj().T @ state)
            # Keep all route and spin components on both target signs.
            i = int(sigma < 0)
            data = Q.reshape(10, 2, 2, 2, 2, 4)[:, :, :, i, i, :]
            pred = np.zeros_like(data)
            pred[:, 0, 0, ::2] = approx
            pred[:, 1, 0, 1::2] = k(np.eye(5), X) @ approx @ X
            assert np.max(abs(data - pred)) < 2.e-8
            assert np.max(abs(Q.conj().T @ Q - np.eye(4))) < 2.e-8
            Q = W @ Q
    pos, neg = map(np.array, early)
    assert np.max(abs(pos[:3] - neg[:3])) < 1.e-13
    assert abs(neg[3, 3, 3] - pos[3, 3, 3] - 5/73728) < 1.e-13
    print("chi+ at tick 3, P(-- | -) - P(-- | +) = %.10f" % (neg-pos)[3, 3, 3].real)
    print("physical 160x160 checks to 2e-8 at %d ticks per sign" % len(ticks))

def norm(a):
    return np.sqrt(dot(a, a))

def dot(a, b):
    return (a*b).sum(axis=1)

def unit(a):
    return a / np.maximum(norm(a), 1.e-30)[:, None]

def optimum(positive, negative):
    # max_{|r|=1} min(a+x dot r, b+y dot r).
    a, x = positive
    b, y = negative
    def score(u):
        return np.minimum(a + dot(x, u), b + dot(y, u))
    val = np.maximum(score(unit(x)), score(unit(y)))
    normal = x-y
    t = (b-a)/np.maximum(norm(normal), 1.e-30)
    n = unit(normal)
    tang = x - dot(x, n)[:, None] * n
    circle = a + t*dot(x,n) + np.sqrt(np.maximum(1-t*t, 0))*norm(tang)
    val = np.where(np.abs(t) <= 1, np.maximum(val, circle), val)
    # Dual check using a weighted score upper bound at its minimum.
    d = b-a
    den = np.sqrt(np.maximum(dot(normal, normal)-d*d, 1.e-30))
    weight = np.clip((d*norm(tang)/den-dot(y, n))/np.maximum(norm(normal), 1.e-30), 0, 1)
    weight = np.where(np.abs(t) < 1, weight, (d > 0).astype(float))
    upper = b-weight*d+norm(y+weight[:, None]*normal)
    assert np.max(abs(val-upper)) < 1.e-9
    return val, (a+b+norm(x+y))/2


def search(waveset):
    limit = 1_300_000
    print("scan from 0 to", limit, "inclusive, double precision")
    rows = []
    for lo in range(0, limit+1, 16_384):
        times = np.arange(lo, min(lo+16_384, limit+1))
        L = [apply(w, times) for w in waveset]
        best, avg = optimum(*(bloch(l) for l in L))
        fixed = [np.minimum(*(probs(l, q) for l in L)) for q in (minus, plus, chi)]
        for p, f in fixed:
            assert np.all((f <= p + 1.e-9) & (p <= best + 1.e-9))
        rows.append(np.vstack((best, avg, *fixed)))
    data = np.hstack(rows)
    print("first tick above each percentage (-1 if none), peak tick and score")
    levels = [75, 90, 95, 97, 98, 99]
    print("%15s" % "metric", *(f"{p:7d}" for p in levels), "    peak")
    names = ("best min", "best average", "K- min", "K- strict", "K+ min", "K+ strict",
             "chi+ min", "chi+ strict")
    checks = set(range(65))
    for name, row in zip(names, data):
        first = []
        for p in levels:
            hits = np.flatnonzero(row > p/100)
            first.append(hits[0] if len(hits) else -1)
        checks.update(x for x in first if x >= 0)
        checks.add(np.argmax(row))
        print(f"{name:>15}", *(f"{x:7d}" for x in first), "%8d %.9f" % (row.argmax(), row.max()))
    print("radius, K- centre and floor, relaxed centre and floor (free spin per tick)")
    for j in (1, 2, 3, 4):
        def floor(row):
            return np.lib.stride_tricks.sliding_window_view(row, 2*j+1).min(axis=1)
        fixed, relaxed = map(floor, (data[2], data[0]))
        print("%d %8d %.9f %8d %.9f" % (j, fixed.argmax()+j, fixed.max(),
                                          relaxed.argmax()+j, relaxed.max()))
        for m in (fixed.argmax(), relaxed.argmax()):
            checks.update(range(m, m+2*j+1))
        if j == 1:
            assert fixed.argmax()+j == 10328 and relaxed.max() < .896
    print("spin tick P+ P- Pmean strict+ strict-")
    for name, q, ticks in [
        ("K-", minus, [844, 2768, 10326, 10327, 10328, 10329, 359247, 784522]),
        ("K+", plus, [541, 844, 93516, 1298462, 1298463, 1298464]),
        ("chi+", chi, [844, 1298463]),
    ]:
        checks.update(ticks)
        (p, f), (r, g) = [probs(apply(w, np.array(ticks)), q) for w in waveset]
        for t, row in zip(ticks, zip(p, r, (p+r)/2, f, g)):
            print("%4s %7d" % (name, t), *("%.9f" % x for x in row))
    return np.array(sorted(checks))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    modes = [waves(j) for j in (1, -1)]
    validate(search(modes), modes)
