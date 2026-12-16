"""What is empty gives nothing. Four questions to it, in numbers.  python check_empty.py [file for the figure]

The proofs are in formal/InsideKernel/Empty.lean. This program tries them out.

Part 1. A part weighs its things, and a clock on the wall charges for them. Take k alike copies and let rows of things change places. What is the most that can
be won? In heat balance it should be nothing, for crowds of every size. Out of balance a large enough crowd should win, and a small one should not.
Part 2. The same for everything that can be done and undone, not only for exchanges: turns picked by chance.
Part 3. Whoever moves pays for every step on top. What does the cheapest thing cost them? If some message is slower than they are, less than nothing.
Part 4. A chain of places is cut, as in check_two_pi.py. How unsure does a stretch of it make, by its length? Seen on a scale of doublings it may flatten,
but it should never bend up (doubt_sits_on_the_edge).

Needs numpy. Takes half a minute."""
import json, math, sys
import numpy as np


# ---------------------------------------------------------------- 1. crowds
def rows_of(p, c, k):
    "all rows of k copies, put together by what they hold: weight, bill, how many rows"
    out = []
    for a in range(k + 1):
        for b in range(k + 1 - a):
            n = (a, b, k - a - b); out.append((math.exp(sum(m * math.log(q) for m, q in zip(n, p))), sum(m * q for m, q in zip(n, c)), math.factorial(k) // (math.factorial(a) * math.factorial(b) * math.factorial(n[2]))))
    return out


def most_won(p, c, k):
    "the heaviest rows get the smallest bills. No exchange does better (dearer_is_rarer)"
    R = rows_of(p, c, k); heavy = sorted(([w, m] for w, _, m in R), key=lambda q: -q[0]); cheap = sorted([b, m] for _, b, m in R); i = j = 0; after = 0.
    while i < len(heavy) and j < len(cheap):
        m = min(heavy[i][1], cheap[j][1]); after += float(m) * heavy[i][0] * cheap[j][0]; heavy[i][1] -= m; cheap[j][1] -= m
        i += heavy[i][1] == 0; j += cheap[j][1] == 0
    return (sum(float(m) * w * b for w, b, m in R) - after) / k


def weights(off, pace=1.):
    "balance at a pace, with the middle thing off by a factor"
    q = np.exp(-pace * np.array([0., 1., 2.]) - np.array([0., off, 0.])); return q / q.sum()


def first_win(p, c, top=60):
    for k in range(1, top + 1):
        if most_won(p, c, k) > 1e-13: return k
    return None


# ---------------------------------------------------------------- 4. doubt of a stretch
def doubt(C):
    v = np.linalg.eigvalsh(C); v = v[(v > 1e-15) & (v < 1 - 1e-15)]; return float(-(v * np.log(v) + (1 - v) * np.log(1 - v)).sum())


def chain(gap, size=1 << 15):
    """what the places of an endless chain share at rest. Its links are stronger and weaker in turn, by the share gap. With no gap all links are alike. The stretches
    begin and end at a weak link"""
    k = 2 * math.pi * (np.arange(size) + .5) / size; h = (1 + gap) + (1 - gap) * np.exp(-1j * k); g = np.fft.ifft(h / abs(h)) * np.exp(1j * math.pi * np.arange(size) / size)
    G = lambda m: g[m % size].real * (1 if m >= 0 else -1)
    def table(l):
        n = l // 2; i = np.arange(n); T = np.vectorize(G)(i[:, None] - i[None, :]); C = np.eye(2 * n) / 2; C[:n, n:] = T / 2; C[n:, :n] = T.T / 2; return C
    return table


if __name__ == "__main__":
    data = {}; c = [0., 1., 2.]
    print("1. Three things, charged 0, 1 and 2. The middle one is lighter than balance asks for, by the factor exp(-off)")
    for off in (0., .5, .3, .2, .1, .05):
        p = weights(off); k = first_win(p, c); print("   off %.2f: %s" % (off, "nothing is won with up to 60 copies" if k is None else "nothing with up to %d copies, the first win with %d (none was possible up to %d)" % (k - 1, k, int(1 / off + 1e-9))))
        assert (k is None) == (off == 0.) and (k is None or k > 1 / off - 1e-9)
    off = .3; data["crowd"] = [[1000 * most_won(weights(off), c, k) for k in range(1, 17)], [1000 * most_won(weights(0.), c, k) for k in range(1, 17)]]
    print("   won per copy with 1, 2, 4, 8, 16 copies, in thousandths of the middle price, off %.1f: %s" % (off, ", ".join("%.3f" % abs(data["crowd"][0][k - 1]) for k in (1, 2, 4, 8, 16))))

    print("2. Everything that can be done and undone: 3,000 turns picked by chance, for 1, 2 and 3 copies"); rng = np.random.default_rng(7); worst = math.inf
    for trial in range(3000):
        k = 1 + trial % 3; n = 3 ** k; q = np.array([weights(0.)[i] for i in range(3)]); w, b = q, np.array(c)
        for _ in range(k - 1): w, b = np.outer(w, q).ravel(), np.add.outer(b, np.array(c)).ravel()
        small = 10 ** rng.uniform(-3, 0); A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); A = small * (A + A.conj().T); e, V = np.linalg.eigh(A); u = (V * np.exp(1j * e)) @ V.conj().T
        worst = min(worst, float((abs(u) ** 2 * np.outer(b, w)).sum() - (w * b).sum()))
    print("   the bill after a turn, less the bill before: never less than %.1e" % worst); assert worst > -1e-12

    print("3. What the cheapest thing costs whoever moves at a speed v. Light goes at 1")
    k = np.linspace(1e-6, math.pi, 4001); P = np.concatenate([-k, k])
    kinds = {"all messages at 1": abs(P), "one kind at 0.7": np.minimum(abs(P), .7 * abs(P)), "a grid that stands still": 2 * np.sin(abs(P) / 2)}
    for name, E in kinds.items():
        cheapest = [min(0., float((E + v * P).min())) for v in np.linspace(0, .99, 100)]; first = next((v for v, q in zip(np.linspace(0, .99, 100), cheapest) if q < -1e-9), None)
        print("   %-26s %s" % (name + ":", "never less than nothing" if first is None else "less than nothing for everyone faster than %.2f" % (first - .01)))
    print("   For the grid the bound is 2 / pi = %.4f. So what is empty cannot be a grid that stands still" % (2 / math.pi))

    print("4. How unsure a stretch makes, by its length, if it takes up its place in an endless chain"); L = [2, 4, 8, 16, 32, 64, 128, 256]; data["edge"] = {}
    for gap in (0., .02, .1):
        T = chain(gap); S = [doubt(T(l)) for l in L]; step = [b - a for a, b in zip(S, S[1:])]; data["edge"]["%g" % gap] = S
        print("   links differ by %3.0f%%: %s" % (200 * gap, ", ".join("%.3f" % s for s in S)) + "; each doubling adds " + ", ".join("%.3f" % max(s, 0) for s in step)); assert all(b <= a + 1e-3 for a, b in zip(step, step[1:]))
        if gap == 0.: assert abs(step[-1] - math.log(2) / 3) < 1e-4; print("   Foretold for links that are all alike: each doubling adds ln 2 / 3 = %.3f, always the same. That is the most the rule allows" % (math.log(2) / 3))
    S = data["edge"]["0.1"]; assert S[-1] - S[-3] < 1e-6
    print("   With links that differ by 20%% the doubt stands still at %.4f: it sits at the two ends" % S[-1]); data["length"] = L
    if len(sys.argv) > 1: json.dump(data, open(sys.argv[1], "w"))
