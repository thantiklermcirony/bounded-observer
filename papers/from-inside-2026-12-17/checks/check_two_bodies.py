"""How two bodies act on each other.
1. Whatever happens when two records meet, whatever their sizes: does the one disturb the other as strongly as the other disturbs the one?
2. Two alike bodies in an even row. When both are at one place, the wave turns by g more. Is there a pair that holds together, and how does its wave turn?
3. Does the pair keep its own time, and is it lighter than its two parts?
4. Let a pair run, and let two run that are not held."""
import numpy as np
rng = np.random.default_rng(20261218)


def anything(n): q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); return q * (np.diag(r) / abs(np.diag(r)))


def stir(U, a, b, me_first):
    """how strongly the one disturbs the other: all questions of the one, all of the other, squares added"""
    total = 0; units = lambda n: [np.outer(np.eye(n)[i], np.eye(n)[j]) for i in range(n) for j in range(n)]
    for x in units(a):
        for y in units(b):
            X, Y = np.kron(x, np.eye(b)), np.kron(np.eye(a), y); late, early = (Y, X) if me_first else (X, Y); Z = U.conj().T @ late @ U; total += (abs(Z @ early - early @ Z) ** 2).sum()
    return total


def mutual():
    bad = 0; worst = 0
    for _ in range(300):
        a, b = rng.integers(2, 5, 2); U = anything(a * b)
        if rng.random() < .3: H = U @ np.diag(rng.normal(size=a * b)) @ U.conj().T * .1; e, V = np.linalg.eigh(H); U = V @ np.diag(np.exp(1j * e)) @ V.conj().T  # only a little happens
        p, q = stir(U, a, b, True), stir(U, a, b, False); bad += abs(p - q) > 1e-9 * max(p, q); worst = max(worst, abs(p - q) / p)
    print("1. 300 meetings of two records of 2 to 4 sides each: not equally strong both ways: %d (the largest difference is %.0e)" % (bad, worst))


def relative(m, K, g, J):
    """a tick for two bodies, told by their middle (it turns by K from place to place) and by half their distance j from -J to J"""
    c, s = np.cos(m), np.sin(m); C = np.kron([[c, -s], [s, c]], [[c, -s], [s, c]]); n = 2 * J + 1; U = np.zeros((4 * n, 4 * n), complex)
    for j in range(n):
        meet = lambda i: np.exp(1j * g) if i == J else 1
        for part, (to, f) in enumerate(((j, np.exp(1j * K)), ((j - 1) % n, 1), ((j + 1) % n, 1), (j, np.exp(-1j * K)))): U[4 * to + part, 4 * j:4 * j + 4] += f * C[part] * (meet(to) if part in (1, 2) else 1)
    # alike bodies: to change places turns the sign
    P = np.zeros((4 * n, 4 * n)); swap = [0, 2, 1, 3]
    for j in range(n):
        for p in range(4): P[4 * (n - 1 - j) + swap[p], 4 * j + p] = -1
    e, V = np.linalg.eigh(P); B = V[:, e > 0]; return B.T @ U @ B, B


def law(m, K, g):
    """every W for which cos W = cos(m)^2 cos K + sin(m)^2 cos(W - g) and the pair holds; reckoned as one body with a rest turn mu"""
    c2, s2 = np.cos(m) ** 2, np.sin(m) ** 2; R = np.sqrt(1 - 2 * s2 * np.cos(g) + s2 ** 2); phi = np.arctan2(s2 * np.sin(g), 1 - s2 * np.cos(g)); w = np.arccos(c2 / R * np.cos(K)); out = []
    for W in (w - phi, -w - phi): z = np.sin(g / 2 - W) / np.sin(g / 2); out += [(W, z)] if abs(z) < 1 else []
    return out, np.arccos(c2 / R), phi


def pairs():
    bad = [0, 0]; found = 0
    for _ in range(60):
        m, K, g = rng.uniform(.2, 1.3), rng.uniform(-3, 3), rng.uniform(.3, np.pi); U, B = relative(m, K, g, 40); lam, V = np.linalg.eig(U); V = B @ V; w = (abs(V) ** 2).reshape(81, 4, -1).sum(1); w = w / w.sum(0); near = [np.angle(l) for l, p in zip(lam, w.T) if p[34:47].sum() > .9]
        want = [(W, z) for W, z in law(m, K, g)[0]]
        for W, z in want:
            if abs(z) < .8: found += 1; bad[0] += not any(abs(np.exp(1j * W) - np.exp(1j * x)) < 1e-6 for x in near)
        for x in near: bad[1] += not any(abs(np.exp(1j * W) - np.exp(1j * x)) < 1e-4 for W, z in want)
    print("2. 60 rows of 81 places, %d pairs foretold by the rule that hold within a few places: not found %d. Found and not foretold: %d" % (found, *bad))


def clock():
    print("3. A pair at rest, its turn against that of its two parts"); G = (.2, .5, 1, 2, np.pi); print("   the meeting turns by" + "".join("%9.2f" % g for g in G))
    for m in (.3, .1, .03): print("   parts turn by %.2f   " % m + "".join("%9.4f" % (max(W for W, z in law(m, 0, g)[0]) / 2 / m) for g in G))
    bad = 0
    for _ in range(20000): m, g = rng.uniform(.001, np.pi / 2), rng.uniform(.001, np.pi); Ws = [W for W, z in law(m, 0, g)[0] if 0 < W < g and W <= 2 * m + 1e-12]; bad += not Ws
    print("   20000 rests and meetings: no held pair lighter than its two parts in %d" % bad); print("   A pair's own clock over Einstein's (meeting turns by 2; first with what is the same at every tick, then without)"); V = (.38, .66, .83); print("   speed          " + "".join("%18.2f" % v for v in V))
    for m in (.1, .03, .01):
        mu, phi = law(m, 0, 2)[1:]; r = []
        for v in V: y = 1 / np.sqrt(1 - v * v); w = np.arcsin(y * np.sin(mu)); K = np.arcsin(y * v * np.tan(mu)); own = w - K * v; r.append("%9.4f%9.4f" % ((own - phi) / ((mu - phi) / y), own / (mu / y)))
        print("   parts turn %.2f" % m + "".join(r))


def shape(m, K, g, W, J):
    """the pair that holds, for half distances 0 to J; its parts go right or left (0 or 1)"""
    c, s = np.cos(m), np.sin(m); L, E, G = np.exp(1j * W), np.exp(1j * K), np.exp(1j * g); z = np.sin(g / 2 - W) / np.sin(g / 2); f = np.zeros((J + 1, 2, 2), complex)
    f[1:] = z ** np.arange(J)[:, None, None] * np.outer([c * (L * E - 1), s * (1 - G)], [s * (1 - G), c * (1 - L / E)]); f[0] = -L * s ** 2 * (1 - G) ** 2 * np.array([[0, 1], [-1, 0]]); return f


def let_run(N=400, T=150, m=.3, g=2., J=60):
    """two alike bodies in a ring of N places, told by their middle X and half their distance j"""
    c, s = np.cos(m), np.sin(m); C = np.array([[c, -s], [s, c]]); X = np.arange(N); freq = 2 * np.pi * np.fft.fftfreq(N); mu, phi = law(m, 0, g)[1:]
    print("4. A pair let run for %d ticks, and the same two where a meeting does nothing" % T)
    for v in (0, .5, .8):
        y = 1 / np.sqrt(1 - v * v); K0 = np.arcsin(y * v * np.tan(mu)); psi = np.zeros((N, 2 * J + 1, 2, 2), complex)
        for K in freq:
            a = np.exp(-((K - K0) / .04) ** 2 / 2)
            if a > 1e-9:
                W = np.arccos(np.cos(mu) * np.cos(K)) - phi; f = shape(m, K, g, W, J); f = f / np.linalg.norm(f) * np.exp(-1j * np.angle(f[0, 0, 1])); both = np.concatenate([-np.transpose(f[:0:-1], (0, 2, 1)), f]); psi += a * np.exp(-1j * K * (X - N // 2))[:, None, None, None] * both
        psi /= np.linalg.norm(psi)
        for turn_by in (g, 0.):
            q = psi; near = []; j = np.abs(np.arange(-J, J + 1))
            for t in range(T + 1):
                p = (abs(q) ** 2).sum((2, 3)); near.append(p[:, j <= 8].sum())
                if t == T: break
                a = np.einsum("ab,cd,xjbd->xjac", C, C, q); q = np.zeros_like(a); q[:, :, 0, 0] = np.roll(a[:, :, 0, 0], 1, 0); q[:, :, 1, 1] = np.roll(a[:, :, 1, 1], -1, 0); q[:, :-1, 0, 1] = a[:, 1:, 0, 1]; q[:, 1:, 1, 0] = a[:, :-1, 1, 0]; q[:, J] *= np.exp(1j * turn_by)
            far = np.angle((p.sum(1) * np.exp(2j * np.pi * (X - N // 2) / N)).sum()) * N / 2 / np.pi; print("   speed %.1f, a meeting turns by %.0f: within 16 places of each other after 0, 50, 100, 150 ticks" % (v, turn_by) + "".join("%7.3f" % near[i] for i in (0, 50, 100, 150)) + ("; went %.1f places, wanted %.1f" % (far, v * T) if turn_by else ""))

def made_of(J=400):
    """what a pair at rest is made of: two that turn on as they go, one of each kind, or two that turn back"""
    print("5. What a pair at rest is made of: two that turn the same way, one of each, two that turn the other way"); j = np.arange(-J, J + 1)
    for m in (.3, .03):
        for g in (.2, 1, 2, 3, np.pi):
            W = max(W for W, z in law(m, 0, g)[0]); f = shape(m, 0, g, W, J); both = np.concatenate([-np.transpose(f[:0:-1], (0, 2, 1)), f]); out = np.zeros(3)
            for k in np.linspace(-np.pi / 2, np.pi / 2, 1200, endpoint=False):
                F = np.einsum("j,jab->ab", np.exp(2j * k * j), both); P = []
                for q in (-k, k): U = np.diag([np.exp(1j * q), np.exp(-1j * q)]) @ np.array([[np.cos(m), -np.sin(m)], [np.sin(m), np.cos(m)]]); w = np.arccos(np.cos(m) * np.cos(q)); P.append((U - np.exp(-1j * w) * np.eye(2)) / (2j * np.sin(w)))
                Q = [np.eye(2) - p for p in P]; s = lambda A, B: (abs(A @ F @ B.T) ** 2).sum(); out += [s(P[0], P[1]), s(P[0], Q[1]) + s(Q[0], P[1]), s(Q[0], Q[1])]
            print("   parts turn by %.2f, meeting by %.2f: %.3f %.3f %.3f" % (m, g, *(out / out.sum())))

if __name__ == "__main__": mutual(); pairs(); clock(); let_run(); made_of()
