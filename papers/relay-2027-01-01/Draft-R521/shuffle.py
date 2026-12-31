"""Recover marginal moments from paired runs with all slot matching removed.

Run python -B shuffle.py without optimization. Python standard library only.
Each hidden setting has a binary joint table in the order 00,01,10,11.
The two counts remain paired by run, but the within-run ordering is lost.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from random import Random


def table(x, y, coupling):
    # Rational point between the two extreme couplings of the given marginals.
    lo = max(F(0), x+y-1)
    z = lo+(min(x, y)-lo)*coupling
    return (1-x-y+z, y-z, x-z, z)


def mixture(entries):
    total = sum(weight for weight, q in entries)
    assert all(weight > 0 and len(q) == 4 and min(q) >= 0 and sum(q) == 1
               for weight, q in entries)
    return [(F(weight, total), tuple(map(F, q))) for weight, q in entries]


def histograms(law, n):
    """Convolve each fixed table separately. Mix after forming each run law."""
    out = [defaultdict(F) for _ in range(n+1)]
    for weight, q in law:
        h = {(0, 0): F(1)}
        for j in range(n+1):
            for key, p in h.items():
                out[j][key] += weight*p
            if j == n:
                break
            nxt = defaultdict(F)
            for (a, b), p in h.items():
                for value, mass in enumerate(q):
                    if mass:
                        nxt[a+value//2, b+value%2] += p*mass
            h = nxt
    assert all(sum(h.values()) == 1 for h in out)
    return [dict(h) for h in out]


def indices(n):
    return [(a, k-a) for k in range(n+1) for a in range(k+1)]


def coefficient(h, a, b):
    # [u^a v^b] E[(1+u)^N_X (1+v)^N_Y].
    return sum((p*comb(i, a)*comb(j, b) for (i, j), p in h.items()
                if i >= a and j >= b), F(0))


def recover(hist):
    """Use only the two-count distributions. No settings or paired slots."""
    moments = {}
    for a, b in indices(len(hist)-1):
        k = a+b
        value = sum((-1)**(k-j)*comb(k, j)*coefficient(hist[j], a, b)
                    for j in range(k+1))
        moments[a, b] = value/comb(k, a)
    return moments


def rank(matrix):
    pivots = {}
    for row in matrix:
        u = row[:]
        for i, x in enumerate(u):
            if not x:
                continue
            if i not in pivots:
                pivots[i] = [v/x for v in u]
                break
            # Keep the iterator on the updated list.
            u[:] = [a-x*b for a, b in zip(u, pivots[i])]
    return len(pivots)


def components(edges):
    # Traverse the bipartite graph independently of the moment calculation.
    todo = set(edges)
    c = 0
    while todo:
        x, y = todo.pop()
        xs, ys = {x}, {y}
        c += 1
        while True:
            adjacent = {(u, v) for u, v in todo if u in xs or v in ys}
            if not adjacent:
                break
            todo -= adjacent
            xs.update(u for u, _ in adjacent)
            ys.update(v for _, v in adjacent)
    return c


def count_from_moments(moments, m, short):
    """Truncated moment table with either marginal or joint marginal features."""
    left = [(i, 0) for i in range(m)]+[(0, i) for i in range(m)]
    right = indices(m-2) if short else left
    mat = [[moments[i+a, j+b] for a, b in right] for i, j in left]
    return rank(mat[:m])+rank(mat[m:])-rank(mat)


def audit(law, cap):
    assert cap >= 3
    merged = defaultdict(F)
    for w, q in law:
        merged[q[2]+q[3], q[1]+q[3]] += w
    assert len(merged) <= cap
    hist = histograms(law, 2*cap-2)
    moments = recover(hist)
    for (a, b), value in moments.items():
        assert value == sum(w*x**a*y**b for (x, y), w in merged.items())
    c = components(merged)
    g = count_from_moments(moments, cap, short=False)
    # Delete the last length explicitly for the existence calculation.
    earlier = recover(hist[:-1])
    r = count_from_moments(earlier, cap, short=True)
    exceptional = (len(merged) == cap and rank([[F(1), x, y] for x, y in merged]) == 2
                   and len({x for x, y in merged}) == len({y for x, y in merged}) == cap)
    assert g == c and r == (c-1 if exceptional else c)
    assert min(r, cap-1) == min(c, cap-1) and (r > 1) == (c > 1)
    return hist, moments, (len(law), len(merged), cap, c, g, r)


def distinct_couplings():
    one_third = F(1, 3)
    laws = [mixture([(1, table(x, x, coupling)) for x in (one_third, 1-one_third)])
            for coupling in (1, 0)]
    a, b = [histograms(law, 8) for law in laws]
    left, right = recover(a), recover(b)
    assert left == right and left[1, 1] == F(5, 18)
    assert a[1][1, 1] == F(1, 2) and b[1][1, 1] == F(1, 6)
    print("different raw couplings   paired 11 probability   C11(length 2)   recovered E[xy]")
    for name, h in zip(("upper", "lower"), (a, b)):
        print(f"{name:33s} {str(h[1][1,1]):17s} {str(coefficient(h[2],1,1)):14s} {left[1,1]}")
    print(f"all {len(left)} recovered moments through degree 8 coincide")


def one_length_trap():
    # Centered sign means u,v are +/-1/3. Conditional sign product has mean
    # -uv, so the mixed term cancels in the length-two histogram.
    def law(values):
        rows = []
        for i, j in values:
            u, v = F(i, 3), F(j, 3)
            q = tuple((1+s*u+t*v-s*t*u*v)/4 for s in (-1, 1) for t in (-1, 1))
            rows.append((1, q))
        return mixture(rows)
    same = law([(-1, -1), (1, 1)])
    independent = law([(i, j) for i in (-1, 1) for j in (-1, 1)])
    a, left, c = audit(same, 4)
    b, right, d = audit(independent, 4)
    assert a[2] == b[2] and len(a[2]) == 9 and a[1] != b[1]
    assert (left[1, 1], right[1, 1]) == (F(5, 18), F(1, 4))
    assert (c[3], d[3]) == (2, 1)
    print("single-length caution   all nine length-two cells match exactly")
    print("E[xy] is 5/18 versus 1/4, components 2 versus 1, length-one cells differ")


def graphs():
    a = [F(i, 6) for i in range(1, 6)]
    diag = [table(p, p, F(i, 4)) for i, p in enumerate(a)]
    assert rank([list(q) for q in diag]) > 2  # joint laws themselves need not be collinear
    examples = [
        ("collinear margins", 5, diag),
        ("merged edges", 5, diag+[table(p, p, F(1, 2)) for p in a]),
        ("looser cap", 6, diag),
        ("one fixed margin", 5, [table(p, F(1, 2), p) for p in a]),
        ("path and edge", 4, [table(a[i], a[j], a[k]) for k, (i, j)
                             in enumerate([(0, 0), (1, 0), (1, 2), (3, 4)])]),
        ("noncollinear", 5, [table(p, p*p, 1-p) for p in a]),
    ]
    print("case                    tables  edges  cap  components  Gram  short H")
    for name, cap, tables in examples:
        _, _, values = audit(mixture([(i+1, q) for i, q in enumerate(tables)]), cap)
        n, m, bound, c, g, r = values
        print(f"{name:22s} {n:5d} {m:6d} {bound:4d} {c:9d} {g:7d} {r:7d}")
    rng = Random(521)
    tested = moments = 0
    for cap in range(3, 7):
        for _ in range(6):
            entries = []
            for j in range(rng.randint(1, cap)):
                x, y = F(rng.randrange(7), 6), F(rng.randrange(7), 6)
                entries.append((rng.randint(1, 7), table(x, y, F(rng.randrange(9), 8))))
            _, recovered, _ = audit(mixture(entries), cap)
            tested += 1
            moments += len(recovered)
    print(f"{tested} seeded rational graphs passed, {moments} marginal moments verified")


if __name__ == "__main__":
    distinct_couplings()
    graphs()
    one_length_trap()
