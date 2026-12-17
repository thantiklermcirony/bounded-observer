"""How far and how long, from before and after alone.
1. Who disturbs whom tells, for every two moments in the web, whether the one leads to the other.
2. Two who part and meet again: do they count the same number of meetings? With a shared tick always, without one hardly ever.
3. A test from outside: we draw events in a known space, keep only their before and after, and ask how many meetings lie on the longest way. Is that Einstein's own time?
4. How many ways across there are, told by counting only."""
import sys
import numpy as np
from check_my_line import rng, op, P, haar, apart


def after(web, s):
    S = {s}
    for i, j in web:
        if i in S or j in S: S |= {i, j}
    return S


def felt(U, a, b, n):
    """does anything asked at a before disturb anything asked at b after?"""
    for x in (1, 3):
        A = U @ op(P[x], a, n) @ U.conj().T
        for y in (1, 3):
            B = op(P[y], b, n)
            if np.abs(A @ B - B @ A).max() > 1e-9: return True
    return False


def moments():
    seen = wrong = 0
    for _ in range(40):
        n = int(rng.integers(3, 6)); web = [tuple(int(x) for x in rng.choice(n, 2, replace=False)) for _ in range(int(rng.integers(3, 8)))]; laws = [haar(4) for _ in web]
        for p in range(len(web) + 1):
            U = np.eye(2 ** n, dtype=complex)
            for q in range(p, len(web) + 1):
                if q > p: U = apart(laws[q - 1], *web[q - 1], n) @ U
                for a in range(n):
                    S = after(web[p:q], a)
                    for b in range(n): seen += 1; wrong += felt(U, a, b, n) != (b in S)
    print("1. 40 webs, %d pairs of moments. Disturbance says the same as before and after, except in: %d" % (seen, wrong))


def twins():
    def count(web):
        last, same, other = {}, 0, 0
        n = {}
        for i, j in web:
            k = tuple(sorted((i, j))); n[i] = n.get(i, 0) + 1; n[j] = n.get(j, 0) + 1
            if k in last:
                a, b = n[k[0]] - last[k][0], n[k[1]] - last[k][1]; same += a == b; other += a != b
            last[k] = (n[k[0]], n[k[1]])
        return same, other
    ring = [(i, (i + 1) % 20) for t in range(30) for i in range(t % 2, 20, 2)]
    print("2. Two who meet again, and have counted the same / not the same. A ring with a tick: %d / %d" % count(ring), end="")
    web = [tuple(int(x) for x in rng.choice(12, 2, replace=False)) for _ in range(4000)]; print(". A web without one: %d / %d" % count(web))


def longest(u, v):
    """the longest way through points that lie after each other in both light ways, with one start and one end outside them"""
    import bisect
    o = np.argsort(u); top = []
    for y in v[o]:
        k = bisect.bisect_left(top, y)
        if k == len(top): top.append(y)
        else: top[k] = y
    return len(top)


def pairs_only(u, v):
    """the same points, but each may hand on to two later ones only and take from two earlier ones only: meetings of two"""
    n = len(u); o = np.argsort(u + v); u, v = u[o], v[o]; free = np.full(n, 2); ins = [[] for _ in range(n)]
    for x in range(n):
        later = np.where((u > u[x]) & (v > v[x]))[0]
        if not len(later): continue
        s = later[np.argsort(u[later])]; low = np.minimum.accumulate(v[s]); next_ones = s[np.r_[True, low[1:] < low[:-1]]]  # nobody lies in between
        next_ones = next_ones[free[next_ones] > 0]; rng.shuffle(next_ones)
        for y in next_ones[:2]: free[y] -= 1; ins[y].append(x)
    return u, v, ins


def way(u, v, ins, U, V):
    best, length = 0, np.zeros(len(u), int)
    for y in range(len(u)):
        if u[y] < U and v[y] < V: length[y] = 1 + max([length[x] for x in ins[y]], default=0); best = max(best, length[y])
    return best


def own_time():
    print("3. Same own time, faster and faster. How many meetings lie on the longest way, with the one at rest as 1:")
    print("   speed        " + "".join("%8.2f" % np.tanh(e) for e in (0, .4, .8, 1.2)))
    tau = .28; E = (0, .4, .8, 1.2)
    g = 400; print("   even web     " + "".join("%8.2f" % ((int(g * tau * np.exp(e)) + int(g * tau * np.exp(-e))) / (2 * int(g * tau))) for e in E) + "   (as the wall clock: 1, %.2f, %.2f, %.2f)" % tuple(np.cosh(e) for e in E[1:]))
    R = []
    for _ in range(12):
        u, v = rng.random((2, 400000)); R.append([longest(u[m], v[m]) for e in E for m in [(u < tau * np.exp(e)) & (v < tau * np.exp(-e))]])
    R = np.array(R, float); print("   strewn web   " + "".join("%8.2f" % x for x in R.mean(0) / R.mean(0)[0]) + "   (Einstein: 1 each time); %.0f meetings" % R.mean(0)[0])
    R = []
    for _ in range(10):
        u, v, ins = pairs_only(*rng.random((2, 12000))); R.append([way(u, v, ins, tau * np.exp(e), tau * np.exp(-e)) for e in E])
    R = np.array(R, float); s = R.std(0) / np.sqrt(len(R)) / R.mean(0)[0]; print("   two at a time" + "".join("%8.2f" % x for x in R.mean(0) / R.mean(0)[0]) + "   (each +- %.2f); %.0f meetings" % (s.max(), R.mean(0)[0]))


def ways():
    print("4. How many lie between two looks of mine, as I wait longer. Growth told by counting only:")
    for w in (1, 2, 3):
        T = {1: (20, 40), 2: (12, 24), 3: (7, 14)}[w]; N = []
        for h in T:
            size = 2 * h + 3; idx = np.arange(size ** w).reshape((size,) * w); web = []
            for t in range(h):
                for a in range(w):
                    for s in (0, 1):
                        A = np.moveaxis(idx, a, 0); lo = A[s:-1:2].ravel(); hi = A[s + 1::2].ravel(); web.append((lo, hi))
            me = idx[(size // 2,) * w]
            def spread(order):
                S = np.zeros(size ** w, bool); S[me] = True; hit = []
                for lo, hi in order: m = S[lo] | S[hi]; S[lo] |= m; S[hi] |= m; hit.append(m)
                return hit
            f = spread(web); b = spread(web[::-1])[::-1]; N.append(sum(int((x & y).sum()) for x, y in zip(f, b)))
        print("   %d way%s across: %d ticks %d meetings, %d ticks %d. Grows with the power %.2f, so ways across and time make %d" % (w, "s" * (w > 1), T[0], N[0], T[1], N[1], np.log(N[1] / N[0]) / np.log(T[1] / T[0]), w + 1))


def two_at_a_time():
    """the long test of the last line of 3, some minutes: python check_own_time.py long"""
    tau = .2; E = (0, .4, .8, 1.2, 1.5); print("speeds", np.tanh(E).round(3))
    for N, runs in ((8000, 60), (32000, 24)):
        R = []
        for _ in range(runs): u, v, ins = pairs_only(*rng.random((2, N))); R.append([way(u, v, ins, tau * np.exp(e), tau * np.exp(-e)) for e in E])
        R = np.array(R, float); m = R.mean(0); print(N, "events, share", (m / m[0]).round(3), "+-", (R.std(0) / np.sqrt(runs) / m[0]).round(3), flush=True)


if __name__ == "__main__":
    if "long" in sys.argv: two_at_a_time()
    else: moments(); twins(); own_time(); ways()
