"""R574. Rate-free monitoring of one walk. Python 3.11 standard library."""
from fractions import Fraction as F
from itertools import product
from math import factorial, isqrt, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


CAP = 2**20
H = 14
# Simultaneous error below 1% across five designs and all dyadic looks.
assert 100 * 5 * 2 * (5**2+1) * CAP.bit_length() < sum(
    F(H**j, factorial(j)) for j in range(18)
)


def interval(k, m):
    """Outward-rounded Hoeffding band, used only at m = 1, 2, 4, ..."""
    assert m > 0 and m & (m-1) == 0
    r = isqrt(H*m//2)
    if 2*r*r < H*m:
        r += 1
    return F(max(0, k-r), m), F(min(m, k+r), m)


def volume(rows, side):
    """Path bounds on ratios of stationary masses. None means no upper bound."""
    n = len(rows)
    if any(s is None for s in side):
        return F(0), F(1)
    U = [[None]*n for _ in range(n)]
    for i in range(n):
        U[i][i] = F(1)
        for j in range(n):
            if i != j and rows[j][i][0]:
                U[i][j] = rows[i][j][1]/rows[j][i][0]
    for k, i, j in product(range(n), repeat=3):
        if U[i][k] is None or U[k][j] is None:
            continue
        up = U[i][k]*U[k][j]
        if U[i][j] is None or up < U[i][j]:
            U[i][j] = up
    if any(U[i][i] < 1 for i in range(n)):
        raise ValueError("No reversible fit within the intervals")
    if any(U[0][i] is None or U[i][0] is None for i in range(n)):
        return F(0), F(1)
    def total(label):
        indices = [i for i in range(n) if side[i] == label]
        return sum(1/U[i][0] for i in indices), sum(U[0][i] for i in indices)
    x0, x1 = total("x")
    y0, y1 = total("y")
    return y0/(y0+x1), y1/(y1+x0)


def null(q):
    return q*q/(q*q + (1-q)**2)


def decision(p, q):
    # Directed mean has the sign of (2p-1)*(null(q)-p).
    orient = 1 if p[0] > F(1, 2) else -1 if p[1] < F(1, 2) else 0
    gap = 1 if null(q[0]) > p[1] else -1 if null(q[1]) < p[0] else 0
    return {1: "positive", -1: "negative", 0: "unresolved"}[orient*gap]


def observe(n, transitions):
    """Only state identifiers, sides and target flags enter this monitor."""
    sides = ["port"]+[None]*(n-1)
    counts = [[0]*n for _ in range(n)]
    visits = [0]*n
    bands = [[(F(0), F(1))]*n for _ in range(n)]
    q = (F(0), F(1))
    hits = wins = i = 0
    target = None
    for clock, (j, side, marked) in enumerate(transitions, 1):
        assert clock <= CAP
        sides[j] = side
        visits[i] += 1
        counts[i][j] += 1
        m = visits[i]
        if m & (m-1) == 0:
            bands[i] = [interval(k, m) for k in counts[i]]
        if marked and target is None:
            target = side
        if j == 0 and target is not None:
            hits += 1
            wins += int(target == "y")
            target = None
            if hits & (hits-1) == 0:
                q = interval(wins, hits)
        i = j
        if clock & (clock-1) == 0:
            p = volume(bands, sides)
            answer = decision(p, q)
            if answer != "unresolved" or clock == CAP:
                return clock, hits, p, q, answer
    raise ValueError("Incomplete observation budget")


def walk(rows, sides, targets, seed):
    """Synthetic source only. Each row uses integer relative probabilities."""
    rng = Random(seed)
    i = 0
    totals = [sum(row.values()) for row in rows]
    for _ in range(CAP):
        u = rng.randrange(totals[i])
        for j, weight in rows[i].items():
            if u < weight:
                break
            u -= weight
        yield j, sides[j], j in targets
        i = j


def tree_law(rows):
    """Enumerate the success probability of the tree test for each root."""
    weights = []
    for root in range(1, len(rows)):
        others = [i for i in range(len(rows)) if i != root]
        success = F(0)
        for heads in product(*(rows[i] for i in others)):
            arrow = dict(zip(others, heads))
            def reaches(j):
                for _ in rows:
                    if j == root:
                        return True
                    j = arrow[j]
                return False
            if all(reaches(j) for j in others):
                success += prod(F(rows[i][j], sum(rows[i].values()))
                                for i, j in arrow.items())
        weights.append(success)
    return weights


def report(label, result, p, q, expected):
    clock, hits, bp, bq, answer = result
    assert bp[0] <= p <= bp[1] and bq[0] <= q <= bq[1]
    assert answer == expected
    print(label, "steps", clock, "hits", hits, answer)
    def show(band):
        return "[%.4f, %.4f]" % ((band[0]*10000//1)/10000,
                                -((-band[1])*10000//1)/10000)
    print("  p", show(bp), "q", show(bq), "null(q)", show(tuple(map(null, bq))))


def regular(a, b, expected, reverse=False):
    # Conductance per edge is 1 on x and a/b on y. Nonport masses
    # are 2 and 1 on x, 8 and 4 on y. Reversal exchanges the labels.
    t = F(a, b)
    rows = [{1: b, 3: a}, {0: 1, 2: 1}, {1: 1},
            {0: a, 4: a, 3: 8*b-2*a}, {3: a, 4: 4*b-a}]
    weights = tree_law(rows)
    assert [s/sum(weights) for s in weights] == [F(i, 15) for i in (2, 1, 8, 4)]
    x, y = ("y", "x") if reverse else ("x", "y")
    source = walk(rows, ["port", x, x, y, y], {2, 4}, 57400+10*a+b+int(reverse))
    p, q = F(4, 5), t/(1+t)
    if reverse:
        p, q = 1-p, 1-q
    report("t="+str(t)+(" reversed" if reverse else ""),
           observe(5, source), p, q, expected)


def trap():
    m = 10**10
    rows = [{1: 1, 2: 1}, {0: 1}, {0: m-1, 3: 1}, {2: 1, 3: m*m-1}]
    source = walk(rows, ["port", "x", "y", "y"], {1, 2}, 57488)
    y = F(m*(m+1), m-1)
    assert y/(1+y) > 1-F(1, m) and F(CAP, m) < F(11, 100000)
    result = observe(4, source)
    assert result[2] == (0, 1)
    report("rare trap", result, y/(1+y), F(1, 2), "unresolved")


if __name__ == "__main__":
    regular(3, 2, "negative")
    regular(2, 1, "unresolved")
    regular(3, 1, "positive")
    regular(3, 2, "negative", True)
    trap()
    print("Exact tree probabilities and all five stopping checks passed")
