"""No tick and no shape: only a list of meetings of two records at a time, each with a law of its own. I am record 0 and I look at myself twice, before the first meeting and after the last.
In between lies every meeting that is after my first look and before my last one. Claim: for almost every law the two looks give away all the records that meet there, and never anything else."""
import numpy as np
from check_my_line import rng, op, P, haar, apart
from check_larger import hidden


def between(web, me=0):
    """the meetings after my first look and before my last"""
    after, a = {me}, []
    for i, j in web:
        a.append(i in after or j in after)
        if a[-1]: after |= {i, j}
    before, b = {me}, []
    for i, j in reversed(web):
        b.append(i in before or j in before)
        if b[-1]: before |= {i, j}
    return [x and y for x, y in zip(a, reversed(b))]


def looks(web, n, laws):
    U = np.eye(2 ** n, dtype=complex)
    for (i, j), g in zip(web, laws): U = apart(g, i, j, n) @ U
    here = [op(P[a], 0, n) for a in (1, 3)]
    return here + [U.conj().T @ m @ U for m in here]


if __name__ == "__main__":
    named = {"one other, met once": [(0, 1)], "a chain that comes back": [(0, 1), (1, 2), (2, 3), (0, 3)], "round the world one way": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (0, 5)], "a fork that closes": [(0, 1), (0, 2), (1, 3), (0, 1)], "two ways out, two ways back": [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (0, 1), (0, 2)], "some of it never comes back": [(0, 1), (1, 2), (2, 3), (0, 1)], "somebody else first": [(2, 3), (0, 1), (1, 2), (0, 2)]}
    wrong = 0
    for name, web in named.items():
        n = 1 + max(max(m) for m in web); d = between(web); rec = {0} | {i for m, x in zip(web, d) if x for i in m}; h = hidden(looks(web, n, [haar(4) for _ in web])); ok = h == 4 ** (n - len(rec)) - 1; wrong += not ok
        print("%-30s %d records, %d of %d meetings in between, hidden %4d, as claimed: %s" % (name, n, sum(d), len(web), h, ok), flush=True)
    count = 0
    for _ in range(120):
        n = int(rng.integers(3, 7)); web = [tuple(int(x) for x in rng.choice(n, 2, replace=False)) for _ in range(int(rng.integers(3, 10)))]; d = between(web); rec = {0} | {i for m, x in zip(web, d) if x for i in m}
        h = hidden(looks(web, n, [haar(4) for _ in web])); count += 1; ok = h == 4 ** (n - len(rec)) - 1; wrong += not ok
        if not ok: print("WRONG", web, sorted(rec), h)
    print("%d webs at random, three to six records, three to nine meetings. Wrong in all: %d" % (count, wrong))