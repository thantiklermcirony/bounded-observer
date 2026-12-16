# A memory that listens to its own loops.
#
# The same memory (a toric code: a sheet of parts with its sides joined up) is kept by four observers.
# Every part has a hidden switch. While the switch is on, the part is scrambled: it flips half of the time.
# All an observer can see is the checks: each check says whether an odd number of its four parts flipped.
#
#   deaf    uses this round's checks and nothing else
#   told    is also told which switches are on
#   misled  is told, but one word in twenty is wrong
#   diary   is told nothing, but keeps the last K rounds of checks, taken while the switches stayed as they were
#
# How the diary works. A closed region looks even in EVERY round. A region with a hurt part across its border
# looks odd in half of the rounds. (Both proved in formal/InsideKernel/Diary.lean.) So the closed regions can be
# solved for: they are the sets of checks that add up to nothing in all K rounds at once. This is the same sum as
# the size of a hidden record: how many rows of the diary are independent. Repairs are then made inside the regions.
# Regions too large for the diary are left to the deaf method, which now has much less left to do.
#
# Simplifications, all of them real: checks are read without error, good parts never fail, only one of the two kinds
# of flip is followed (the other behaves the same way on its own), and the switches stay put for the whole diary.
#
# Run:  python memory.py          about twenty minutes on 16 cores; writes memory_results.json next to this file
#       python memory.py quick    a minute or two, rougher
import sys, json, os, time
import numpy as np
from multiprocessing import Pool
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components, breadth_first_order
from scipy.optimize import least_squares

SHEET = {}
MARGIN = 5      # a set of checks is believed closed only if the diary has this many rounds more than it needs


def sheet(L):
    "the parts of an L by L sheet: their two ends, the number of the part between two checks, two cuts, neighbours"
    if L not in SHEET:
        n = L * L
        v = np.arange(n).reshape(L, L)
        u = np.concatenate([v.ravel(), v.ravel()])
        w = np.concatenate([np.roll(v, -1, 1).ravel(), np.roll(v, -1, 0).ravel()])
        num = np.full((n, n), -1, int)
        num[u, w] = num[w, u] = np.arange(2 * n)
        cut = np.zeros((2, 2 * n), int)
        cut[0, v[:, 0]] = 1
        cut[1, n + v[0, :]] = 1
        near = [[int(v[(i + 1) % L, j]), int(v[(i - 1) % L, j]), int(v[i, (j + 1) % L]), int(v[i, (j - 1) % L])] for i in range(L) for j in range(L)]
        SHEET[L] = n, u, w, num, cut, near
    return SHEET[L]


def checks(flips, L):
    "what the checks say: rows are rounds"
    n, u, w = sheet(L)[:3]
    return np.array([(np.bincount(u, f, n) + np.bincount(w, f, n)).astype(int) % 2 for f in flips])


def closed_regions(s, L):
    "the sets of checks that were even in every round: one number per check, -1 where the diary is too short to tell"
    n, _, _, _, _, near = sheet(L)
    K = s.shape[0]
    col = [int("".join(map(str, c)), 2) for c in s.T]
    reg = np.full(n, -1)
    name = 0
    for v in range(n):
        if col[v] == 0:                                  # a check that never spoke: no hurt part touches it
            reg[v] = name
            name += 1
    if 2.0 ** -K > 1e-3:
        reg[:] = -1                                      # too few rounds to believe even that
        return reg
    moved = True
    while moved:
        moved = False
        skip = np.zeros(n, bool)
        for v in range(n):
            if reg[v] >= 0 or skip[v]:
                continue
            basis, seen, queue, walk = {}, {v}, [v], 0
            while walk < len(queue) and len(basis) < K - MARGIN:
                x = queue[walk]
                walk += 1
                for y in near[x]:
                    if y not in seen and reg[y] < 0:
                        seen.add(y)
                        queue.append(y)
                c, m = col[x], {x}
                while c:
                    h = c.bit_length()
                    if h not in basis:
                        basis[h] = (c, m)
                        break
                    c ^= basis[h][0]
                    m = m ^ basis[h][1]
                if c == 0 and joined(m, near):           # these checks add up to nothing in every round
                    for y in m:
                        reg[y] = name
                    name += 1
                    moved = True
                    if v in m:
                        break
            if reg[v] < 0:
                skip[queue[:max(1, walk // 4)]] = True   # nothing for this one yet; its nearest neighbours would see the same
    return reg


def joined(m, near):
    "is this set of checks one piece?"
    a = next(iter(m))
    got, todo = {a}, [a]
    while todo:
        for y in near[todo.pop()]:
            if y in m and y not in got:
                got.add(y)
                todo.append(y)
    return len(got) == len(m)


def grow(s, L, start, barred=None):
    "the deaf method: regions grow from the checks that spoke, smallest first, until each one is even"
    n, u, w = sheet(L)[:3]
    g = np.where(start, 1.0, 0.0)
    if barred is not None:
        g[barred] = -1e9
    while True:
        e = np.flatnonzero(g >= 1)
        c = connected_components(csr_matrix((np.ones(len(e)), (u[e], w[e])), (n, n)), directed=False)[1]
        odd = np.bincount(c, s).astype(int) % 2 == 1
        if not odd.any():
            return g >= 1, c
        size = np.bincount(c)
        act = odd & (size == size[odd].min())
        step = 0.5 * (act[c[u]].astype(float) + act[c[w]].astype(float)) * (g < 1)
        if not step[g > -1e8].any():                     # shut in by a region wrongly believed closed: drop that belief
            g[g < -1e8] = 0.0
            continue
        g = g + step


def repair(on, c, s, L):
    "flip back along paths inside the grown regions, from the outermost checks inwards"
    n, u, w, num = sheet(L)[:4]
    e = np.flatnonzero(on)
    first = np.unique(c, return_index=True)[1]
    i = np.concatenate([u[e], np.full(len(first), n)])
    j = np.concatenate([w[e], first])
    seq, pre = breadth_first_order(csr_matrix((np.ones(len(i)), (i, j)), (n + 1, n + 1)), n, directed=False)
    t = np.append(s, 0)
    fix = np.zeros(2 * n, int)
    for v in seq[:0:-1]:
        if t[v] and pre[v] < n:
            fix[num[v, pre[v]]] = 1
            t[pre[v]] ^= 1
    return fix


def deaf(s, L, start=None, barred=None):
    on, c = grow(s, L, np.zeros(2 * L * L, bool) if start is None else start, barred)
    return repair(on, c, s, L)


def told(s, L, bad):
    return deaf(s, L, bad)


def diary(s, L, rounds):
    "repairs for the first few rounds, using all of them to find the closed regions"
    _, u, w = sheet(L)[:3]
    reg = closed_regions(s, L)
    known = (reg[u] >= 0) | (reg[w] >= 0)
    inside = (reg[u] == reg[w]) & (reg[u] >= 0)
    return np.array([deaf(s[r], L, inside, known & ~inside) for r in range(rounds)]), (reg < 0).mean()


def lost(flips, fix, L):
    "did what is left after the repair go all the way round the sheet?"
    cut = sheet(L)[4]
    return ((((flips + fix) % 2) @ cut.T) % 2).any(1)


def one(job):
    L, p, K, tries, seed, what = job
    rng = np.random.default_rng([seed, L, int(round(1e4 * p)), K, len(what)])
    n = L * L
    fail = 0.0
    for _ in range(tries):
        bad = rng.random(2 * n) < p
        flips = (bad & (rng.random((K, 2 * n)) < 0.5)).astype(int)
        s = checks(flips, L)
        if what == "diary":
            fix, _ = diary(s, L, min(K, 4))
        elif what == "told":
            fix = np.array([told(s[0], L, bad)])
        elif what == "misled":
            fix = np.array([told(s[0], L, np.where(rng.random(2 * n) < 0.05, ~bad, bad))])
        else:
            fix = np.array([deaf(s[0], L)])
        fail += lost(flips[:len(fix)], fix, L).mean()
    return L, p, K, what, fail, tries


def sweep(jobs, pool):
    out = {}
    for L, p, K, what, f, c in pool.imap_unordered(one, jobs, chunksize=1):
        a = out.setdefault((what, K, L, p), [0.0, 0])
        a[0] += f
        a[1] += c
    return {k: (v[0] / v[1], v[1]) for k, v in out.items()}


def edge(res, what, K, sizes, ps):
    """Where a larger memory stops being the better one. Near the edge all sizes should lie on one curve when the distance
    from the edge is stretched by size ** (1 / nu). Fit the edge, nu and that curve to the points within 5% of it."""
    pts = [(L, p) + res[what, K, L, p] for L in sizes for p in ps]
    here = 0.5 * (min(ps) + max(ps))
    out = None
    for _ in range(6):
        use = np.array([q for q in pts if abs(q[1] - here) <= 0.051 and 0.004 < q[2] < 0.72])
        if len(use) < 7:
            return None
        L, p, f, n = use.T
        err = np.sqrt(np.maximum(f * (1 - f), 1e-3) / n)

        def miss(v):
            x = (p - v[0]) * L ** (1 / v[1]) / 8
            return (v[2] + v[3] * x + v[4] * x ** 2 + v[5] * x ** 3 - f) / err

        fit = least_squares(miss, [here, 1.4, 0.3, 5.0, 0.0, 0.0], bounds=([0, 0.8, 0, 0, -np.inf, -np.inf], [1, 4, 1, np.inf, np.inf, np.inf]), x_scale=[0.01, 0.1, 0.1, 1, 10, 100])
        cov = np.linalg.pinv(fit.jac.T @ fit.jac) * max(1.0, 2 * fit.cost / max(1, len(f) - 6))
        out = fit.x[0], np.sqrt(cov[0, 0])
        if abs(out[0] - here) < 1e-3:
            break
        here = out[0]
    return out


if __name__ == "__main__":
    quick = "quick" in sys.argv
    t0 = time.time()
    sizes = (8, 16, 24)
    r = lambda a, b, c: [float(x) for x in np.round(np.arange(a, b + 1e-9, c), 3)]
    #        observer, rounds kept: shares of switched-on parts, sets of switches tried at each
    plan = {("deaf", 1): (r(0.12, 0.26, 0.02), 9600), ("misled", 1): (r(0.28, 0.48, 0.02), 9600), ("told", 1): (r(0.38, 0.56, 0.02), 9600),
            ("diary", 16): (r(0.14, 0.42, 0.02), 1920), ("diary", 32): (r(0.20, 0.46, 0.02), 1920), ("diary", 64): (r(0.26, 0.50, 0.02), 1440),
            ("diary", 128): (r(0.34, 0.54, 0.02), 960), ("diary", 256): (r(0.38, 0.54, 0.02), 480), ("diary", 640): (r(0.38, 0.54, 0.02), 480)}
    if quick:
        plan = {k: (ps, max(48, n // 20)) for k, (ps, n) in plan.items() if k[1] <= 64}
    jobs = []
    for (what, K), (ps, total) in plan.items():
        parts = 8 if what != "diary" else 24 if K < 128 else 48
        jobs += [(L, p, K, total // parts, s, what) for p in ps for L in sizes for s in range(parts)]
    jobs.sort(key=lambda j: -(j[2] * j[0] ** 2 * j[3] if j[5] == "diary" else 0))
    with Pool() as pool:
        res = sweep(jobs, pool)
    print("%.0f s" % (time.time() - t0))
    edges = []
    for (what, K), (ps, total) in plan.items():
        e = edge(res, what, K, sizes, ps)
        edges.append(dict(observer=what, rounds=K, edge=None if e is None else round(float(e[0]), 4), error=None if e is None else round(float(e[1]), 4)))
        print("%-7s %3d rounds kept, %5d sets of switches a point: edge %s" % (what, K, total, "not found" if e is None else "%.1f%% +- %.1f" % (100 * e[0], 100 * e[1])))
        for L in sizes:
            print("      size %2d  " % L, " ".join("%.0f%%:%.3f" % (100 * p, res[what, K, L, p][0]) for p in ps))
    if not quick:
        here = os.path.dirname(os.path.abspath(__file__))
        points = [dict(observer=w, rounds=K, size=L, bad=p, lost=round(float(v[0]), 5), tries=v[1]) for (w, K, L, p), v in sorted(res.items())]
        json.dump(dict(edges=edges, points=points), open(os.path.join(here, "memory_results.json"), "w"), indent=0)
