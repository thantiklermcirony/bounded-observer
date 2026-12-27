"""R303. Floating search on all branches with third click through beat 36.
The gain and continuous phase comparison are both numerical estimates.
"""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
import numpy as np
from itertools import combinations
from math import comb

def steps():
    """Kraus maps by weight and extracted site for the law in Reader.md."""
    b = np.array([i.bit_count() for i in range(256)])
    places = np.arange(8)
    occ = np.arange(256)[:, None] >> places & 1
    result = []
    fields = 0.8 * np.modf(np.sqrt([2, 3, 5, 7, 11, 13, 17, 19]))[0]
    for w in range(5):
        idx = np.flatnonzero(b == w)
        x = occ[idx]
        H = np.diag(x @ fields)
        for i in places:
            for d, t in [(1, 1.0), (2, 0.6)]:
                j = (i + d) % 8
                move = np.where(x[:, i] > x[:, j])[0]
                after = np.searchsorted(idx, idx[move] - (1 << i) + (1 << j))
                H[move, after] = H[after, move] = t
        eig, U = np.linalg.eigh(H)
        kick = 1.3 * (x * np.roll(x, 1, axis=1)).sum(1)
        T = np.linalg.matrix_power(U * np.exp(-1j * eig) @ U.T * np.exp(-1j * kick), 32)
        if w == 0:
            continue
        assert np.max(abs(T.conj().T @ T - np.eye(len(idx)))) < 1e-10
        pair = []
        for i in places:
            J = np.flatnonzero(x[:, i])
            emit = np.zeros((comb(8, w - 1), len(idx)), complex)
            emit[np.searchsorted(np.flatnonzero(b == w - 1), idx[J] - (1 << i))] = T[J]
            pair.append((T * (1 - x[:, i, None]), emit))
        result.append(pair)
    return result

def suffix(T, t):
    A = np.eye(8, dtype=complex)
    rows = []
    for j in range(t, 48):
        R, G = T[0][j % 8]
        rows.append((G @ A)[0])
        A = R @ A
    return (np.array(rows), A)

def triples(T, stop):
    """Branch after third click, sorted by second click and then first."""
    state = {4: np.eye(70, dtype=complex)[None]}
    for t in range(1, stop + 1):
        nxt = {}
        for w in sorted(state):
            A = state[w]
            R, G = T[w - 1][(t - 1) % 8]
            nxt.setdefault(w, []).append(R @ A)
            if w == 2:
                yield (t, G @ A)
            else:
                nxt.setdefault(w - 1, []).append(G @ A)
        state = {w: np.concatenate(v, axis=0) for w, v in nxt.items()}

def info(x):
    r = x.mean(-1)
    return (x * np.log2(np.maximum(x, 1e-300))).mean(-1) - r * np.log2(np.maximum(r, 1e-300))

def g(x):
    return ((1 + x) * np.log2(1 + x) + (1 - x) * np.log2(1 - x)) / 2

def scan(T, last=36, n=12):
    """Phase search with two circumscribed polygons. See Policy.md."""
    print('prefix, two later beats, phase index out of 120, gain in bits')
    total = np.zeros(2)
    cnt = 0
    mass = 0
    tested = 0
    active = 0
    r = (480 / 489) ** 2
    r2 = r / np.cos(np.pi / (2 * n))
    for t, Z in triples(T, last):
        F, W = suffix(T, t)
        assert len(Z) == comb(t - 1, 2)
        assert np.max(abs(F.conj().T @ F + W.conj().T @ W - np.eye(8))) < 1e-10
        V = (abs(W @ Z) ** 2).sum(1)
        A = F @ Z
        P = abs(A) ** 2
        Fp = info(P)
        Fv = info(V)
        ni, nj = np.triu_indices(len(F), 1)
        count = len(Z) * len(ni)
        tested += count
        best = np.zeros((2, len(Z)))
        finalists = []
        policy = np.zeros((len(Z), 3), int)
        for i in range(0, count, 1200):
            a, q = np.divmod(np.arange(i, min(i + 1200, count)), len(ni))
            b, d = (ni[q], nj[q])
            v = V[a] + P[a, b] + P[a, d]
            loss = Fp[a, b] + Fp[a, d] + Fv[a] - info(v)
            z = A[a, b].conj() * A[a, d]
            assert v.min() > 0
            s = 1.0 / v
            u = 2 * g(r2) * ((s * (z.real ** 2 + z.imag ** 2)).mean(1) + abs((z * z * s).mean(1)))
            pick = u > loss - 1e-18
            active += np.count_nonzero(pick)
            if not np.any(pick):
                continue
            M = v[pick]
            x = z[pick]
            y = loss[pick]
            h = a[pick]
            m = M.mean(1)
            D = np.zeros(len(h)) - np.inf
            for phase in np.exp(1j * np.arange(n) * np.pi / n):
                bias = 2 * r2 * (x * phase).real
                D = np.maximum(D, (M * g(bias / M)).mean(1) - m * g(bias.mean(1) / m) - y)
            for vj in np.flatnonzero(D > -1e-18):
                finalists.append((h[vj], b[pick][vj], d[pick][vj], x[vj], M[vj], y[vj]))
        n2 = 120
        for h, b, d, c, M, y in finalists:
            m = M.mean()
            phases = np.exp(1j * np.arange(n2) * np.pi / n2)[:, None]
            for j, vis in enumerate((r, r / np.cos(np.pi / (2 * n2)))):
                bias = 2 * vis * (phases * c).real
                score = (M * g(bias / M)).mean(1) - m * g(bias.mean(1) / m) - y
                jj = np.argmax(score)
                if score[jj] > best[j, h]:
                    best[j, h] = score[jj]
                    if not j:
                        policy[h] = (b + 1 + t, d + 1 + t, jj)
        mass += np.sum(abs(Z[best[0] > 0]) ** 2) / 70
        cnt += np.count_nonzero(best[0])
        total += best.sum(1)
        if best[0].any():
            histories = sorted(combinations(range(1, t), 2), key=lambda h: h[::-1])
            for j in np.flatnonzero(best[0]):
                print(*histories[j], t, *policy[j], '%.10e' % best[0, j])
    print('prefixes, pairs, passing quadratic screen', comb(last, 3), tested, active)
    print('switches, probability', cnt, '%.12f' % mass)
    print('implemented gain, phase upper comparison %.12f %.12f' % tuple(total))
    assert 1.03e-05 < total[0] <= total[1] < 1.033e-05
    assert cnt == 14 and tested == 1555092

SWITCHES = (
    (3, 6, 16, 17, 21, 111),
    (2, 7, 16, 17, 21, 87),
    (2, 8, 16, 17, 21, 48),
    (2, 13, 20, 21, 27, 111),
    (18, 20, 22, 23, 24, 92),
    (3, 12, 24, 25, 29, 30),
    (7, 15, 24, 25, 29, 71),
    (4, 17, 24, 25, 29, 51),
    (13, 17, 24, 25, 29, 24),
    (20, 22, 24, 25, 29, 100),
    (19, 20, 25, 28, 29, 85),
    (16, 21, 28, 32, 35, 0),
    (21, 24, 28, 32, 33, 84),
    (4, 20, 32, 33, 37, 7),
)


def replay(T):
    """Use only the frozen policy. Evaluate its gain directly from likelihoods."""
    total = mass = 0.
    assert len(set(row[:3] for row in SWITCHES)) == len(SWITCHES)
    print("prefix, two later beats, phase index out of 120, gain in bits")
    for first, second, t, i, j, k in SWITCHES:
        assert 0 < first < second < t < i < j <= 48
        Z = np.eye(70, dtype=complex)
        w = 4
        for beat in range(1, t + 1):
            hit = int(beat in (first, second, t))
            Z = T[w-1][(beat-1)%8][hit] @ Z
            w -= hit
        F, W = suffix(T, t)
        a, b = F[[i-t-1, j-t-1]] @ Z
        v = (abs(W @ Z)**2).sum(0)
        common = (v + abs(a)**2 + abs(b)**2) / 2
        cross = (480/489)**2 * (a.conj()*b*np.exp(1j*k*np.pi/120)).real
        gain = (info(common+cross) + info(common-cross) - info(v)
                - info(abs(a)**2) - info(abs(b)**2))
        assert gain > 0
        total += gain
        mass += np.sum(abs(Z)**2) / 70
        print(first, second, t, i, j, k, "%.10e" % gain)
    print("switches, probability", len(SWITCHES), "%.12f" % mass)
    print("implemented gain in bits per launch %.12f" % total)
    assert abs(total-1.0302731352672558e-5) < 1.e-14


if __name__ == '__main__':
    import sys
    if "--scan" in sys.argv:
        scan(steps())
    else:
        replay(steps())
