"""The odds. Four different questions hide in "what are the odds of this?", and each has its own answer.

1. Could the rule have been a different one?       Count the rival rules.            (Lean: `odds_of_the_rule`)
2. How many made-up worlds do the rules let in?     List them all and test each one.  (Lean: `rules_iff_quantum`)
3. Could the passes be luck?                        Shuffle the data and count.
4. Do the passes favour this account over others?   Compare what each account expected.

Run:  python odds.py        (needs numpy and scipy; under a minute)
"""
import itertools, json, math, os
import numpy as np
from scipy.stats import chi2
from leaps import strengths
import qubit_tail, torino_switch as ts

rng = np.random.default_rng(0)
HERE = os.path.dirname(os.path.abspath(__file__))


def loops(p):
    """The loops into which a way of joining sorts the trips."""
    seen, out = set(), []
    for i in range(len(p)):
        c = []
        while i not in seen: seen.add(i); c.append(i); i = p[i]
        if c: out.append(c)
    return out


def rivals():
    print("1. COULD THE RULE HAVE BEEN DIFFERENT?  Give every way of joining n+1 trips a plus or a minus.")
    for n in (1, 2, 3, 4):
        ways = [loops(p) for p in itertools.permutations(range(n + 1))]; rows = []
        for _ in range(len(ways) + 20):                                       # random trips through a record of size n
            a = rng.standard_normal((n + 1, n, n)); rows.append([math.prod(np.trace(np.linalg.multi_dot([np.eye(n), *a[c]])) for c in w) for w in ways])
        rows = np.array(rows); rows /= np.linalg.norm(rows, axis=1)[:, None]; free = len(ways) - np.linalg.matrix_rank(rows, tol=1e-9)
        if len(ways) <= 6: tried = "all %d tried, %d work" % (2 ** len(ways), sum(np.abs(rows @ np.array(s)).max() < 1e-9 for s in itertools.product((1, -1), repeat=len(ways))))
        else: tried = "free weights left: %d of %d" % (free, len(ways))
        print("   record of size %d: %3d ways of joining, 2 of 2^%d sign rules work, 1 in %.3g   (%s)" % (n, len(ways), len(ways), 2. ** (len(ways) - 1), tried))
    print("   The two are one rule with every sign turned over. So the rule was never one lucky pick among many.")


def worlds():
    """A world here is a whole number, from -n to n, for each of the six ways to shuffle three things; staying put gets n."""
    G = list(itertools.permutations(range(3))); at = {g: i for i, g in enumerate(G)}
    M = np.array([[at[tuple(a[b[i]] for i in range(3))] for b in G] for a in G]); back = np.array([int(np.where(M[a] == 0)[0][0]) for a in range(6)])
    print("\n2. HOW MANY MADE-UP WORLDS DO THE RULES LET IN?  Six trips, every whole-number value tried")
    print("   size   worlds tried   pass rule 1   pass rule 2   pass rule 3   pass all   quantum worlds   odds")
    for n in (1, 2, 3):
        W = np.array([(n,) + t for t in itertools.product(range(-n, n + 1), repeat=5)], float)
        one = (W[:, M] == W[:, M.T]).all((1, 2)); g = W[:, M[back]]; two = (g == g.transpose(0, 2, 1)).all((1, 2)); two &= np.linalg.eigvalsh((g + g.transpose(0, 2, 1)) / 2).min(1) > -1e-9
        three = np.ones(len(W), bool)
        for t in itertools.product(range(6), repeat=n + 1):
            total = np.zeros(len(W))
            for p in itertools.permutations(range(n + 1)):
                term = np.ones(len(W)); L = loops(p)
                for c in L:
                    x = 0
                    for i in c: x = M[x, t[i]]
                    term = term * W[:, x]
                total += (-1) ** (n + 1 - len(L)) * term
            three &= np.abs(total) < 1e-9
        q = sum(1 for a in range(n + 1) for b in range(n + 1 - a) if (n - a - b) % 2 == 0)      # a, b, c copies of the three smallest quantum worlds
        print("     %d       %6d        %4d          %4d          %4d         %3d           %3d         1 in %.0f" % (n, len(W), one.sum(), two.sum(), three.sum(), (one & two & three).sum(), q, len(W) / q))
    print("   With the 24 ways to shuffle four things and size 3 there are 7^23 = %.1e candidates and 8 quantum worlds: 1 in %.1e" % (7. ** 23, 7. ** 23 / 8))


def luck():
    print("\n3. COULD THE PASSES BE LUCK?  Only tests on real data where a miss was possible. Each pays for the ideas tried before it")
    out = []
    def note(name, p, tries, how): out.append(min(1, p * tries)); print("   %-34s luck alone %-9s ideas tried %2d   after paying %.4f   (%s)" % (name, "1 in %.0f" % (1 / p), tries, out[-1], how))
    eyes = {"Maxwell 1855, ordinary eye": ([[.37, .27, .36, -.28, 0], [0, .55, .12, -.37, .33], [.59, -.21, .41, 0, -.39]], 2),
            "Maxwell 1855, second eye": ([[.449, .299, .252, 0, -.224], [.696, .304, -.181, -.327, 0], [-.313, 0, .573, .427, -.297], [0, .146, .537, .317, -.337], [.672, .328, 0, -.224, -.094]], 2)}
    for name, (rows, keep) in eyes.items():
        f = lambda r: (strengths(r)[keep:] ** 2).sum(); real = f(rows); k = 20000
        hit = sum(f([np.array(x)[rng.permutation(5)] for x in rows]) <= real * (1 + 1e-9) for _ in range(k)); note(name, (hit + 1) / (k + 1), 1, "labels shuffled")
    r = np.array([.83, .78, .70, .66, .63, .67, .67, .65, .57, .64, .54, .51, .45, .51, .40]); iu = np.triu_indices(6, 1)
    def size(v):
        m = np.eye(6); m[iu] = v; m = np.maximum(m, m.T); t = []
        for a, b, c, d in itertools.combinations(range(6), 4): x, y, z = m[a, b] * m[c, d], m[a, c] * m[b, d], m[a, d] * m[b, c]; t += [x - y, x - z, y - z]
        return np.square(t).sum()
    real = size(r); k = 20000; note("Spearman 1904, pupils' marks", (sum(size(rng.permutation(r)) <= real for _ in range(k)) + 1) / (k + 1), 1, "marks shuffled")
    d = json.load(open(os.path.join(HERE, "garnet_tables.json"), encoding="utf-8")); P = np.array([qubit_tail.predict(np.array(q["table"]), d["runs_per_entry"])[0] for q in d["qubits"]]); M = np.array([q["W"] for q in d["qubits"]])
    real = np.corrcoef(P, M)[0, 1]; k = 200000; note("Garnet, failure predicted blind", (sum(np.corrcoef(rng.permutation(P), M)[0, 1] >= real for _ in range(k // 4)) + 1) / (k // 4 + 1), 11, "qubits shuffled")
    D = [q for q in json.load(open(os.path.join(HERE, "torino_jobs.json"), encoding="utf-8"))["qubits"] if 1e5 * np.mean(q["W_by_job"]) < -90]
    flat = np.eye(20) - ts.READOUT @ np.linalg.pinv(ts.READOUT); shapes = rng.standard_normal((20000, 20)) @ flat; miss = np.zeros(len(shapes)); real = 0.
    guesses = [ts.run((g,) * 4) for g in ts.GRID]
    for q in D:
        a, b = np.array(q["quiet_table"]), np.array(q["loud_table"]); y = (b - a).ravel(); s = ts.slope((a + b) / 2).ravel(); u = s / np.linalg.norm(s); hide = np.eye(20) - np.outer(u, u)
        change = lambda f: 1e5 * (ts.det(a + f.reshape(4, 5)) - ts.det(a)); m = change(y); real += (change(ts.fit(b - a, guesses, hide)[3]) - m) ** 2
        R = hide @ ts.READOUT; proj = np.eye(20) - R @ np.linalg.pinv(R); hy = proj @ hide @ y; hs = shapes @ hide @ proj; c = (hs @ hy) / (hs ** 2).sum(1)
        ro = (hide @ y)[None] - c[:, None] * (shapes @ hide); k0 = ro @ np.linalg.pinv(R).T; full = k0 @ ts.READOUT.T + c[:, None] * shapes; miss += (1e5 * (full @ (u * np.linalg.norm(s))) - m) ** 2
    note("Torino, change predicted blind", (np.sum(miss <= real) + 1) / (len(shapes) + 1), 7, "20,000 made-up causes")
    stat = -2 * np.sum(np.log(out)); print("   All five together by luck, after paying: 1 in %.0e. So the patterns are in the data." % (1 / chi2.sf(stat, 2 * len(out))))


def evidence():
    print("\n4. DO THE PASSES FAVOUR THIS ACCOUNT?  Odds after = odds before x (chance of the result on this account) / (chance on the other)")
    print("   Against ordinary quantum theory and ordinary algebra: the two expect the same result in every test above. The ratio is 1 and the odds do not move.")
    print("   No further pass of this kind can move them: the rules and the finite quantum records are the same worlds (Lean: `rules_iff_quantum`).")
    print("   What can: a result on which they differ. The account has no record of infinite size, and no uncertainty without a partner somewhere inside that holds the missing part. Ordinary theory allows both.")


if __name__ == "__main__":
    rivals(); worlds(); luck(); evidence()
