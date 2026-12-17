"""A body with three ways across, in an even web with one law at every place.
In a tick its parts go half a door along each way, turn a little by m, and go the other half in the opposite order.
1. How its wave turns in a tick, and how fast it goes.
2. Its own clock against Einstein's, in every direction.
3. Does light go alike in all directions?
4. A flash: who can have heard of it by the web's own before and after, and how far it really gets.
5. How much happens between two looks: by the web's own before and after, and by light.
6. Twins in an even row with one tick for all: how much the wave of the one who goes has turned."""
import numpy as np
rng = np.random.default_rng(20261217)
s0, sx, sy, sz = np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
WAYS = [np.kron(sz, s) for s in (sx, sy, sz)]; REST = np.kron(sx, s0); FIFTH = np.kron(sy, s0)
DIRS = {"along a way": (1, 0, 0), "between two": (1, 1, 0), "between three": (1, 1, 1), "anyhow": (3, 1, 2)}


def goes(A, a): return np.cos(a) * np.eye(4) + 1j * np.sin(a) * A


def tick(ks, gens):
    S = np.eye(4)
    for a, A in list(zip(ks, gens))[::-1]: S = goes(A, a / 2) @ S @ goes(A, a / 2)
    return S


def turn(m, k): return np.arccos(np.cos(m) * np.prod(np.cos(k), axis=-1))


def speed(m, k): return np.tan(k) / np.tan(turn(m, k))[..., None]


def how_it_turns():
    bad = [0, 0, 0]; worst = 0
    for _ in range(1000):
        n = rng.integers(0, 5); gens = [(WAYS + [FIFTH])[i] for i in rng.permutation(4)[:n]]; ks = rng.uniform(-1.4, 1.4, n); m = rng.uniform(.01, 1.4)
        e = np.linalg.eigvals(tick([*ks, m], [*gens, REST])); w = turn(m, ks) if n else m; bad[0] += np.abs(np.cos(np.angle(e)) - np.cos(w)).max() > 1e-9
        if n:
            v = speed(m, ks); h = 1e-6; d = np.array([(turn(m, ks + h * np.eye(n)[i]) - turn(m, ks - h * np.eye(n)[i])) / 2 / h for i in range(n)]); bad[1] += np.abs(d - v).max() > 1e-5; bad[2] += (v @ v) >= 1
            worst = max(worst, abs(w - ks @ v - m * np.sqrt(max(1 - v @ v, 0))) / np.tan(w) ** 3 if w < np.pi / 2 else 0)
    print("1. One to five things to turn by, 1000 times: cos w is the product of all the cosines, wrong in %d; its speed is tan k / tan w, wrong in %d; as fast as light or faster in %d" % tuple(bad)); print("   its own turning is off by at most %.3f times the third power of tan w" % worst)


def wave_for(m, n, v):
    """the slowest-turning wave that goes with speed v in the direction n"""
    n = np.array(n, float) / np.linalg.norm(n); s = np.linspace(0, 1.5 / max(n), 200001); fast = np.linalg.norm(speed(m, s[:, None] * n), axis=1) >= v
    if not fast.any(): return None
    hi = s[np.argmax(fast)]; lo = max(hi - s[1], 0)
    for _ in range(80):
        mid = (lo + hi) / 2
        if np.linalg.norm(speed(m, mid * n)) < v: lo = mid
        else: hi = mid
    return lo * n


def clock():
    V = (.38, .66, .83, .92); print("2. Its own clock over Einstein's"); print("   %-34s" % "speed" + "".join("%10.2f" % v for v in V))
    for m in (.1, .03, .01):
        for name, n in DIRS.items():
            r = []
            for v in V: k = wave_for(m, n, v); u = None if k is None else speed(m, k); r.append("      none" if k is None else "%10.5f" % ((turn(m, k) - k @ u) / (m * np.sqrt(1 - u @ u))))
            print("   turns by %.2f, %-18s" % (m, name) + "".join(r))


def light():
    print("3. How fast light goes, by how much it turns in a tick"); print("   %-18s" % "turns by" + "".join("%10.2f" % w for w in (1, .3, .1, .03)))
    for name, n in DIRS.items():
        r = []
        for w in (1, .3, .1, .03):
            n1 = np.array(n, float) / np.linalg.norm(n); lo, hi = 0, 1.57 / max(n1)
            for _ in range(80): mid = (lo + hi) / 2; lo, hi = (mid, hi) if turn(0, mid * n1) < w else (lo, mid)
            r.append(np.linalg.norm(speed(0, lo * n1)))
        print("   %-18s" % name + "".join("%10.5f" % x for x in r))
    k = rng.uniform(-1.57, 1.57, (200000, 3)); s = np.linalg.norm(speed(0, k), axis=1); print("   200000 waves of light of every kind: the fastest goes %.6f" % s.max())


def after_ticks(N, T, m, width, k0=(0, 0, 0), spin=(1, 0, 0, 0), one_way=False):
    """where a flash is after T ticks, in a room of N by N by N places that closes on itself"""
    f = 2 * np.pi * np.fft.fftfreq(N); K = np.stack(np.meshgrid(f, f, f, indexing="ij"), -1); x = np.fft.fftfreq(N, 1 / N); X = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1)
    g = np.exp(-(X ** 2).sum(-1) / 4 / width ** 2) * np.exp(1j * X @ np.array(k0)) if width else (X == 0).all(-1).astype(complex); g = g / np.sqrt((abs(g) ** 2).sum()); G = np.fft.fftn(g)
    S = np.broadcast_to(np.eye(4, dtype=complex), (N, N, N, 4, 4)); S = np.cos(m) * S + 1j * np.sin(m) * REST
    for i in (2, 1, 0):
        c, s = np.cos(K[..., i] / 2)[..., None, None], np.sin(K[..., i] / 2)[..., None, None]; M = c * np.eye(4) + 1j * s * WAYS[i]; S = M @ S @ M
    psi = G[..., None] * np.array(spin, complex) / np.linalg.norm(spin)
    if one_way:  # a body is made of waves that turn the same way round; leave the others out
        w = turn(m, K); P = (np.exp(1j * w)[..., None, None] * np.eye(4) - S) / (2j * np.sin(w))[..., None, None]; psi = np.einsum("...ij,...j->...i", P, psi); psi = psi / np.sqrt((abs(psi) ** 2).sum() / N ** 3)
    p = (abs(psi) ** 2).sum(-1); mean = (p[..., None] * speed(m, K)).sum((0, 1, 2)) / p.sum() if one_way else None  # the speeds of all its waves, taken together
    for b in bin(T)[2:][::-1]:
        if b == "1": psi = np.einsum("...ij,...j->...i", S, psi)
        S = S @ S
    return X, np.fft.ifftn(psi, axes=(0, 1, 2)), mean


def flash():
    print("4. A flash of light. By the web's own before and after it may be anywhere in a cube. Weight beyond the ball"); print("   %-30s" % "ticks" + "".join("%10d" % T for T in (6, 12, 24)))
    for name, width in (("from one single place", 0), ("from a few places", 1.5)):
        r = []
        for T in (6, 12, 24): X, psi, _ = after_ticks(2 * T + 16, T, 0, width); R = np.linalg.norm(X, axis=-1); r.append((abs(psi) ** 2).sum(-1)[R > T + 1 + 3 * width].sum())
        print("   %-30s" % name + "".join("%10.5f" % x for x in r))
    for T in (6, 12, 24): print("   the ball has %.2f of the places in the cube" % (4 / 3 * np.pi * (T + 1) ** 3 / (2 * T + 1) ** 3), end=";" if T < 24 else "\n")
    m, T, N = .3, 60, 80  # a body let run
    for name, n in DIRS.items():
        k = wave_for(m, n, .5); w = turn(m, k); V = sum(kk * A for kk, A in zip(k, WAYS)) + m * REST; e, U = np.linalg.eigh(tick([*k, m], [*WAYS, REST]) / 2j - tick([*k, m], [*WAYS, REST]).conj().T / 2j); X, psi, u = after_ticks(N, T, m, 7, k, U[:, 0], True)
        p = (abs(psi) ** 2).sum(-1); ang = 2 * np.pi * X / N; mean = [np.angle((p * np.exp(1j * ang[..., i])).sum()) * N / 2 / np.pi for i in range(3)]; print("   a body let run %d ticks, %-14s went (%.1f %.1f %.1f), wanted (%.1f %.1f %.1f)" % (T, name + ":", *mean, *(T * u)))


def between():
    print("5. How much happens between two looks with the same own time, its fourth root, with the one at rest as 1"); V = (0, .38, .66, .83); print("   %-52s" % "speed" + "".join("%8.2f" % v for v in V))
    for name, n in DIRS.items():
        r = []
        for v in V: n1 = np.array(n) / np.linalg.norm(n); T = 1 / np.sqrt(1 - v * v); X = np.abs(T * v * n1); t = (np.arange(200000) + .5) / 200000 * T; r.append(np.prod([np.clip(np.minimum(np.minimum(2 * t, 2 * (T - t)), T - x), 0, None) for x in X], axis=0).mean() * T)
        print("   by the web's own before and after, %-18s" % name + "".join("%8.3f" % (x / r[0]) ** .25 for x in r))
    print("   by light                                            " + "".join("%8.3f" % 1 for _ in V))


def twins():
    bad = 0
    for _ in range(20000): m, k = rng.uniform(.001, np.pi / 2), rng.uniform(.001, np.pi / 2); bad += turn(m, np.array([k])) - k * speed(m, np.array([k]))[0] >= m
    print("6. One tick for all, 20000 bodies in an even row: the wave of the one who goes has turned as much as that of the one who stays, or more, in %d" % bad)
    for w in (1.5, .3, .03):
        bad = 0
        for _ in range(20000): m = rng.uniform(.1, 1) * w; k = rng.uniform(-1, 1, 3) * w; bad += turn(m, k) - k @ speed(m, k) >= m
        print("   [F] with three ways across, 20000 bodies whose single turns are up to %.2f: in %d" % (w, bad))


if __name__ == "__main__": how_it_turns(); clock(); light(); flash(); between(); twins()
