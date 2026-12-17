"""The claim the proof grows on. Take a web in which every meeting lies in between. Let x be hidden from my first look, y hidden from my last look, and z something at one record a, at a moment in between.
If x + y + z = 0, all three seen from the same moment, then all three are plain numbers. Counted here: the solutions, which should be just the 2 made of plain numbers.
Second question: is one law, the same at every meeting, enough for my two looks to give away everything in between?"""
import itertools
import numpy as np
from check_my_line import rng, haar, apart
from check_larger import hidden
from check_no_tick import between, looks

UNIT = [np.array([[float(i == p and j == q) for j in range(2)] for i in range(2)], complex) for p in range(2) for q in range(2)]


def all_on(which, n):
    out = [np.eye(1, dtype=complex)]
    for k in range(n): out = [np.kron(o, u) for o in out for u in (UNIT if k in which else [np.eye(2)])]
    return out


def ends(web, n, me=0):
    after = [{me}]
    for m in web: after.append(after[-1] | set(m) if after[-1] & set(m) else after[-1])
    before = [{me}]
    for m in reversed(web): before.append(before[-1] | set(m) if before[-1] & set(m) else before[-1])
    return after, before[::-1]


def all_between(n, length):
    while True:
        web = [tuple(int(x) for x in rng.choice(n, 2, replace=False)) for _ in range(length)]
        if all(between(web)) and {0} | {i for m in web for i in m} == set(range(n)): return web


if __name__ == "__main__":
    worst, count = 0, 0
    for n, length in [(2, 1), (2, 2), (3, 2), (3, 3), (3, 4), (4, 3), (4, 4), (4, 5), (4, 6)]:
        for _ in range(4):
            web = all_between(n, length); g = [haar(4) for _ in web]; steps = [apart(a, i, j, n) for a, (i, j) in zip(g, web)]
            after, before = ends(web, n); U = np.eye(2 ** n, dtype=complex)
            for s in steps: U = s @ U
            x = [U @ m @ U.conj().T for m in all_on(set(range(1, n)), n)]; y = all_on(set(range(1, n)), n); V = np.eye(2 ** n, dtype=complex); rest = [V]
            for s in reversed(steps): V = V @ s; rest.append(V)
            rest = rest[::-1]
            for c in range(len(web) + 1):
                for a in after[c] & before[c]:
                    z = [rest[c] @ m @ rest[c].conj().T for m in all_on({a}, n)]; M = np.array([m.ravel() for m in x + y + z]); s = np.linalg.svd(M @ M.conj().T, compute_uv=False); free = int((s < 1e-9 * s[0]).sum()); count += 1
                    if free != 2: worst += 1; print("WRONG", web, c, a, free)
    print("three looks: %d places looked at, wrong: %d" % (count, worst), flush=True)
    bad, count = 0, 0
    for _ in range(60):
        n = int(rng.integers(2, 6)); web = all_between(n, int(rng.integers(n - 1, n + 4))); g = haar(4); count += 1; h = hidden(looks(web, n, [g] * len(web)))
        if h: bad += 1; print("one law is not enough:", web, h)
    print("one and the same law at every meeting: %d webs, not enough in %d" % (count, bad))