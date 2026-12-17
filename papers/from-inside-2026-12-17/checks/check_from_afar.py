"""How bodies act on each other from afar: by something that goes to and fro between them along the links of a web.
D = d - A: A holds the links, d is what keeps the messenger down at a place. G is the undoing of D.
1. Two bodies and a messenger, reckoned in full: is what they save together J.G.K?
2. Does the pull count the ways from the one to the other? Is it mutual, never a push for alike ones, and does it fall with the number of steps?
3. Many bodies: what does each further one save?
4. A messenger that does not fade: is what goes out the same through every edge? How does the pull fall with one, two and three ways across?
5. One passing of a messenger: who disturbs whom?
6. Does what a messenger keeps of pushes obey the law?
7. The small things that were left open: the other seven kinds of slow waves, and when news comes."""
import numpy as np
rng = np.random.default_rng(20261219)


def web(n, p=.35, fade=.4):
    A = np.triu((rng.random((n, n)) < p) * rng.uniform(.2, 1, (n, n)), 1); A = A + A.T; d = A.sum(1).max() + fade; return A, d, np.linalg.inv(d * np.eye(n) - A)


def in_full(levels=26):
    """two places, one messenger wave at each, linked; the bodies push at the places"""
    worst = 0; a = np.diag(np.sqrt(np.arange(1, levels)), 1); x, p = (a + a.T) / 2 ** .5, (a - a.T) / 2 ** .5; one = np.eye(levels); X = [np.kron(x, one), np.kron(one, x)]; P2 = -np.kron(p @ p, one) - np.kron(one, p @ p)
    for _ in range(6):
        D = np.array([[1., 0], [0, 1]]) * rng.uniform(1, 1.4); D[0, 1] = D[1, 0] = -rng.uniform(.1, .6); G = np.linalg.inv(D); J = rng.uniform(.2, .6, 2)
        low = lambda j: np.linalg.eigvalsh(P2 / 2 + sum(D[i, k] * X[i] @ X[k] for i in (0, 1) for k in (0, 1)) / 2 - j[0] * X[0] - j[1] * X[1])[0]
        saved = low(np.array([J[0], 0])) + low(np.array([0, J[1]])) - low(J) - low(np.zeros(2)); worst = max(worst, abs(saved - J[0] * G[0, 1] * J[1]))
    print("1. Two bodies and a messenger in full, 6 cases: what they save together differs from J.G.K by at most %.0e" % worst)


def ways():
    bad = np.zeros(4, int); pairs = 0
    for _ in range(300):
        n = rng.integers(3, 12); A, d, G = web(n, rng.uniform(.15, .6)); r = A.sum(1).max(); S = np.zeros((n, n)); P = np.eye(n) / d; step = np.full((n, n), -1)
        for k in range(4000): step[(step < 0) & (P > 0)] = k; S += P; P = P @ A / d
        bad[0] += abs(S - G).max() > 1e-8; bad[1] += abs(G - G.T).max() > 1e-12; bad[2] += (G < -1e-12).any() or ((G > 1e-12) != (step >= 0)).any(); far = step >= 0; pairs += far.sum(); bad[3] += (G[far] > (r / d) ** step[far] / (d - r) + 1e-12).sum()
    print("2. 300 webs, %d pairs of places. Pull is not the count of ways: %d, not mutual: %d, a push, or none though there is a way: %d, larger than steps allow: %d" % (pairs, *bad))


def many():
    A, d, G = web(40, .12); who = rng.permutation(40); cost = lambda s: -G[np.ix_(s, s)].sum() / 2; print("3. Saved by holding together, for each body, with 2, 5, 10, 20, 40 bodies in one web:" + "".join("%8.3f" % ((sum(cost([i]) for i in who[:k]) - cost(who[:k])) / k) for k in (2, 5, 10, 20, 40)))


def edges():
    worst = 0
    for _ in range(300):
        n = rng.integers(4, 14); A, _, _ = web(n, .5); J = rng.normal(size=n); J -= J.mean(); L = np.diag(A.sum(1)) - A
        if np.linalg.matrix_rank(L) < n - 1: continue
        f = np.linalg.pinv(L) @ J; S = rng.random(n) < .5; out = (A[np.ix_(S, ~S)] * (f[S][:, None] - f[~S][None, :])).sum(); worst = max(worst, abs(out - J[S].sum()))
    print("4. 300 webs, any part of each: what goes out through its edge differs from what is inside by at most %.0e" % worst)
    for ways_across, N in ((1, 4096), (2, 1024), (3, 160)):
        k = 2 * np.pi * np.fft.fftfreq(N); s = 2 - 2 * np.cos(k); s = sum(np.meshgrid(*[s] * ways_across, indexing="ij")); s.flat[0] = 1; g = 1 / s; g.flat[0] = 0; f = np.fft.ifftn(g).real; line = f[(slice(None),) + (0,) * (ways_across - 1)]; pull = line[:-1] - line[1:]; R = (4, 8, 16)
        pull = [pull[r] + r / N ** ways_across * 0 for r in R]; print("   %d ways across: pull at 4, 8, 16 steps" % ways_across + "".join("%9.5f" % x for x in pull) + "   falls with the power %.2f, %.2f of the distance" % (np.log2(pull[0] / pull[1]), np.log2(pull[1] / pull[2])))


def passing():
    from check_two_bodies import anything
    q = lambda n: rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); gap = lambda X, Y: abs(X @ Y - Y @ X).max(); there, back, later = 0, 0, 9
    for _ in range(50):
        V1, V2 = np.kron(anything(4), np.eye(2)), np.kron(np.eye(2), anything(4)); a, b = np.kron(q(2), np.eye(4)), np.kron(np.eye(4), q(2)); U = V2 @ V1; W = np.kron(anything(4), np.eye(2)) @ U; h = lambda U, X: U.conj().T @ X @ U
        there += gap(h(U, b), a) > 1e-6; back = max(back, gap(h(U, a), b)); later = min(later, gap(h(W, a), b))
    print("5. 50 messengers that pass from me to you: I disturb you in %d; you disturb me by at most %.0e. When it is back with me, you have disturbed me by at least %.2f" % (there, back, later))


def kept():
    low = 9
    for _ in range(300):
        n, k = rng.integers(3, 10), rng.integers(2, 12); _, _, G = web(n, .5); J = rng.normal(size=(k, n)) * rng.uniform(.1, 2); d = J[:, None] - J[None]; K = np.exp(-np.einsum("ijx,xy,ijy->ij", d, G, d) / 2); low = min(low, np.linalg.eigvalsh(K)[0])
    print("6. 300 lists of pushes: the least weight of a mixture, if the law holds never below nothing: %.0e" % low)


def leftovers():
    turn = lambda m, k: np.arccos(np.cos(m) * np.prod(np.cos(k))); speed = lambda m, k: np.tan(k) / np.tan(turn(m, k)); bad = 0
    for _ in range(2000):
        m, k, S = rng.uniform(.01, 1.5), rng.uniform(-1.5, 1.5, 3), rng.random(3) < .5; l = k + np.pi * S; even = S.sum() % 2 == 0; bad += abs(turn(m, l) - (turn(m, k) if even else np.pi - turn(m, k))) > 1e-9 or abs(speed(m, l) - (1 if even else -1) * speed(m, k)).max() > 1e-6 * (1 + abs(speed(m, k)).max())
    wrong = 0; tight = 0
    for _ in range(3000):
        a, b = (v / np.linalg.norm(v) * rng.uniform(0, .8) for v in rng.normal(size=(2, 3))); e = rng.uniform(0, .1); s = 1 - e * rng.random(); T = 1.
        def comes(s): A, B, C = b @ b - s * s, -2 * T * (a @ b) + 2 * s * s * T, T * T * (a @ a - s * s); r = np.roots([A, B, C]).real; return min(x for x in r if x >= T - 1e-9)
        t, t2 = comes(1), comes(s); bound = e * (t - T) / (1 - e - np.linalg.norm(b)); wrong += t2 < t - 1e-9 or t2 - t > bound + 1e-9; tight = max(tight, (t2 - t) / bound if bound > 1e-12 else 0)
    print("7. 2000 bodies of the other seven kinds, not as said: %d. 3000 pieces of news, not in the time said: %d (nearest to the bound: %.2f of it)" % (bad, wrong, tight))


if __name__ == "__main__": in_full(); ways(); many(); edges(); passing(); kept(); leftovers()
