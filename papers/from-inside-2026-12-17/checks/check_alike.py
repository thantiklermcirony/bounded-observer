"""Do you see me as I see you, in a web that has a rest of its own?
1. A row where two meet at a time. Three things that a body might count: the records it meets, the fullest way, and how much happens between two of its looks.
2. Records go straight and meet only now and then. How much happens between, by the web's own before and after only. And a first try that can say nothing.
3. A body in a row with one and the same law at every meeting. Does its own clock go slow as Einstein says?
4. Three ways across: how much happens between two looks, and whether two see each other alike."""
import numpy as np
from check_my_line import rng
from check_own_time import pairs_only


def row():
    print("1. An even row, two at a time. The same own time at different speeds, with the one at rest as 1")
    s, E = 400, (0, .4, .8, 1.2, 1.6); print("   speed             " + "".join("%8.2f" % np.tanh(e) for e in E))
    m = [(round(s * np.exp(e)), round(s * np.exp(-e))) for e in E]
    print("   records it meets  " + "".join("%8.3f" % ((a + b) / (2 * s)) for a, b in m)); print("   the fullest way   " + "".join("%8.3f" % ((a + b - 1) / (2 * s - 1)) for a, b in m)); print("   root of what happens" + "".join("%8.3f" % (np.sqrt(a * b) / s) for a, b in m)[2:])
    bad = 0
    for _ in range(2000):  # two steady bodies: the first moment of the one after a moment of the other, each by its own count
        a, b, c, d = np.exp(rng.normal(size=4)); t = np.exp(rng.normal()); first = lambda a, b, c, d: max(a / c, b / d) * np.sqrt(c * d / (a * b)); bad += abs(first(a, b, c, d) - first(c, d, a, b)) > 1e-9
    print("   2000 pairs of bodies that count the root of what happens: not seeing each other alike: %d" % bad)


def after(M):
    """which meetings can have heard of the first record of the one kind, by the web's own before and after"""
    R, L, out = np.zeros(M.shape[0], bool), np.zeros(M.shape[1], bool), np.zeros_like(M); R[0] = True
    for i in range(M.shape[0]):
        for j in np.flatnonzero(M[i]):
            if R[i] or L[j]: out[i, j] = R[i] = L[j] = True
    return out


def fullest(M):
    L = np.zeros(M.shape[1], int)
    for i in range(M.shape[0]):
        r = 0
        for j in np.flatnonzero(M[i]): r = L[j] = max(r, L[j]) + 1
    return L.max()


def now_and_then():
    print("2. Records go straight, and where two cross they meet only now and then, by chance. Root of what lies between the first look and the last, with a full row at rest as 1")
    E = (0, .4, .8, 1.2, 1.6); print("   speed                                     " + "".join("%8.2f" % np.tanh(e) for e in E))
    for p, s, runs in ((.3, 100, 12), (.3, 400, 12), (.1, 100, 12), (.1, 400, 12), (.1, 1200, 4)):
        root, way = [], []
        for e in E:
            x, y = [], []
            for _ in range(runs):
                M = rng.random((round(s * np.exp(e)), round(s * np.exp(-e)))) < p; x.append((after(M) & after(M[::-1, ::-1])[::-1, ::-1]).sum() / p / s ** 2); y.append(fullest(M))
            root.append(np.sqrt(np.mean(x))); way.append(np.mean(y))
        print("   %2.0f in 100 meet, %4d records each way     " % (100 * p, s) + "".join("%8.3f" % x for x in root)); print("      the fullest way                        " + "".join("%8.3f" % (y / way[0]) for y in way))


def no_use(N=8000):
    """[F] The first try: strewn meetings, each with two before it and two after it, and two looks picked from the drawing. It can say nothing."""
    u, v, ins = pairs_only(*rng.random((2, N))); outs = [[] for _ in u]; hit, share = 0, []
    for y, xs in enumerate(ins):
        for x in xs: outs[x].append(y)
    for _ in range(80):
        p = rng.random(2) * .8; s = int(np.argmin((u - p[0]) ** 2 + (v - p[1]) ** 2)); t = int(np.argmin((u - p[0] - .2) ** 2 + (v - p[1] - .2) ** 2)); S, todo = {s}, [s]
        while todo:
            for y in outs[todo.pop()]:
                if y not in S and u[y] <= u[t] and v[y] <= v[t]: S.add(y); todo.append(y)
        hit += t in S; share.append(len(S) / N / max((u[t] - u[s]) * (v[t] - v[s]), 1e-9))
    print("   [F] Strewn anyhow, two at a time: the one look comes after the other in %d of 80, and reaches %.0f in 100 of what the drawing has between. So there it can say nothing." % (hit, 100 * np.mean(share)))

def step(k, m): return np.diag([np.exp(1j * k), np.exp(-1j * k)]) @ np.array([[np.cos(m), -np.sin(m)], [np.sin(m), np.cos(m)]])


def body():
    print("3. A body in an even row, the same law at every meeting: it turns round with the part sin m each time. Its own clock against Einstein's")
    bad = 0
    for _ in range(500):
        k, m = rng.uniform(0, 1.5, 2); w = np.abs(np.angle(np.linalg.eigvals(step(k, m)))); bad += np.abs(np.cos(w) - np.cos(m) * np.cos(k)).max() > 1e-12
    print("   how its wave turns in a tick: cos w = cos m cos k, wrong in %d of 500" % bad); V = (0, .38, .66, .83, .92); print("   speed             " + "".join("%10.2f" % v for v in V) + "    (its own clock over Einstein's)")
    for m in (.3, .1, .03, .01):
        r = []
        for v in V:
            g = 1 / np.sqrt(1 - v * v); w = np.arcsin(g * np.sin(m)); k = np.arcsin(g * v * np.tan(m)); h = 1e-5; W = lambda k: np.arccos(np.cos(m) * np.cos(k)); assert v == 0 or abs((W(k + h) - W(k - h)) / (2 * h) - v) < 1e-5
            own = w - k * v; r.append(own / (m / g)); assert abs(own - m / g) <= 1.25 * w ** 3
        print("   turns by %.2f      " % m + "".join("%10.5f" % x for x in r))
    # and by letting it run: a packet in a row of 4096 places, phase read along its way
    n, m, v, T = 4096, .1, .66, 600; g = 1 / np.sqrt(1 - v * v); k0 = np.arcsin(g * v * np.tan(m)); K = 2 * np.pi * np.fft.fftfreq(n); f = np.exp(-((K - k0) / .01) ** 2 / 2); psi = np.zeros((2, n), complex)
    for i, k in enumerate(K):
        if f[i] > 1e-12: e, V2 = np.linalg.eig(step(-k, m)); j = int(np.argmin(np.angle(e))); x = V2[:, j]; psi[:, i] = f[i] * x * np.exp(-1j * np.angle(x[0]))
    a = np.fft.ifft(psi, axis=1); c, s = np.cos(m), np.sin(m); b = a.copy()
    for _ in range(T): R, L = c * b[0] - s * b[1], s * b[0] + c * b[1]; b = np.array([np.roll(R, 1), np.roll(L, -1)])
    x = int(np.argmax(np.abs(b[0]) ** 2 + np.abs(b[1]) ** 2)); x = x if x < n / 2 else x - n; ph = np.angle(b[0, x % n] / a[0, 0]); w = np.arcsin(g * np.sin(m)); want = w * T - k0 * x; print("   let it run for %d ticks: it went %d places (wanted %.0f), and its own phase is as reckoned to %.4f of a turn" % (T, x, v * T, abs(np.angle(np.exp(1j * (ph + want)))) / 2 / np.pi))


def three():
    print("4. Three ways across, round light, meetings strewn. The same own time at different speeds")
    V = (0, .38, .66, .83); out = []
    for v in V:
        g = 1 / np.sqrt(1 - v * v); n = 4000000; T, X = g, g * v; t = rng.uniform(0, T, n); r = g * rng.uniform(-1, 1, (n, 3)); ok = (t >= np.linalg.norm(r, axis=1)) & (T - t >= np.linalg.norm(r - [X, 0, 0], axis=1)); out.append(ok.mean() * T * (2 * g) ** 3)
    print("   speed             " + "".join("%8.2f" % v for v in V)); print("   how much happens  " + "".join("%8.3f" % (o / out[0]) for o in out) + "   (reckoned %.4f, pi/24 is %.4f)" % (out[0], np.pi / 24)); bad = [0, 0]
    for _ in range(3000):
        def look(size):
            a = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); x = a @ a.conj().T; return x * size / np.sqrt(np.linalg.det(x).real)
        A, B = look(1), look(1); k = lambda A, B: np.linalg.eigvals(np.linalg.solve(B, A)).real.max(); bad[0] += abs(k(A, B) - k(B, A)) > 1e-6 * k(A, B); C = look(1.3); bad[1] += abs(k(A, C) - k(C, A)) > 1e-6 * k(A, C)
    print("   3000 pairs for whom equally much happens: not alike %d. And 3000 for whom not: not alike %d" % tuple(bad))


if __name__ == "__main__": row(); now_and_then(); no_use(); body(); three()
