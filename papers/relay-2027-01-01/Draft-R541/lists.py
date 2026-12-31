"""R541. Sharp first omission for the three R540 score inequalities.

Run python lists.py with assertions enabled. The listed tight rows determine
the candidate certificates. Every pattern type and every column is verified.
Only decimal display uses floating point.
"""
from fractions import Fraction as F
from math import comb, lcm


N, P = 13, F(27, 128)


def solve(rows):
    """Solve rows times x equals the last unit vector."""
    n = len(rows)
    a = [list(map(F, row)) + [F(i == n - 1)] for i, row in enumerate(rows)]
    assert all(len(row) == n + 1 for row in a)
    for j in range(n):
        pivot = next(i for i in range(j, n) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        a[j] = [x / a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def show(vector):
    den = lcm(*(x.denominator for x in vector))
    return str(tuple(int(x * den) for x in vector)) + " / " + str(den)


def dot(x, y):
    assert len(x) == len(y)
    return sum(i * j for i, j in zip(x, y))


def intersection(n, marked, draws):
    """Intersection size with a marked set for a uniform sample."""
    dist = [(i, F(comb(marked, i) * comb(n - marked, draws - i), comb(n, draws)))
            for i in range(max(0, draws + marked - n), min(marked, draws) + 1)]
    assert sum(prob for _, prob in dist) == 1
    return dist


def verify(nums, den, a, b, c, tight, active, expected):
    g = [F(x, den) for x in nums]
    k = len(g) - 1
    r = N - k
    total = comb(N, r)
    assert min(g) == 0 and max(g) == 1 and g[0] == a + c and c > 0
    assert len(active) == r and all(t in tight and t > 0 for t, u in active)
    orders = [1, 2, 3, 4] + ([6] if r == 5 else [])
    coeffs = []
    for t in orders:
        assert t in tight
        values = [nums[t - i] for i in range(min(r, t) + 1)]
        while len(values) > 1:
            values = [y - x for x, y in zip(values, values[1:])]
        coeffs.append(values[0])
    assert all(coeffs)
    # A is the target r-set. B is the omitted r-set. T is the hit pattern.
    # t = |T|, u = |A intersect T|, j = |A intersect B|.
    def residual(t, u, j):
        score = sum(px * py * g[t - x - y]
                    for x, px in intersection(r, u, j)
                    for y, py in intersection(k, t - u, r - j))
        return score - a - b * t - c * (t == 0)

    rows = {(t, u): [residual(t, u, j) for j in range(r + 1)]
            for t in range(N + 1)
            for u in range(max(0, t - k), min(r, t) + 1)}
    assert len(rows) == (r + 1) * (k + 1)
    counts = [comb(r, j) * comb(k, r - j) for j in range(r + 1)]
    assert sum(counts) == total and counts[-1] == 1
    for (t, u), row in rows.items():
        direct = sum(prob * g[t - i] for i, prob in intersection(N, t, r))
        diff = direct - a - b * t - c * (t == 0)
        assert diff == dot(row, counts) / total
        assert diff >= 0 and (diff == 0) == (t in tight)

    # Candidate design with zero mass at j = r. Equality on active rows,
    # plus normalization. The transpose gives a probability law on the rows.
    square = [rows[key][:-1] + [1] for key in active] + [[1] * r + [0]]
    *masses, eps = solve(square)
    *weights, dual_eps = solve(list(zip(*square)))
    assert eps == dual_eps == expected > 0
    assert min(masses + weights) > 0 and sum(masses) == sum(weights) == 1
    design = masses + [F(0)]
    assert min(dot(row, design) for row in rows.values()) == -eps
    assert all(dot(rows[key], design) == -eps for key in active)
    dual = [dot(weights, [rows[key][j] for key in active]) for j in range(r + 1)]
    assert dual == [-eps] * r + [(total - 1) * eps]
    # Uniform on all lists except one.
    uniform_loss = -min(dot(row[:-1], counts[:-1]) for row in rows.values()) / (total - 1)
    assert uniform_loss >= eps

    reference = sum(comb(k, i) * P**i * (1 - P)**(k - i) * x
                    for i, x in enumerate(g))
    gap = a + N * P * b + c / 20 - reference
    left = gap - F(19, 20) * eps
    assert gap > 0 and (left > 0) == (k == 9 or b != 0)
    print("Inspected", k, "with fixed mean" if b else "with unrestricted mean")
    print("  List count", total, "  Pattern types checked", len(rows))
    print("  Uniform tight layers", tight)
    print("  Leading differences on layers", orders, "are", coeffs, "/", den)
    print("  Active (t, u)", active)
    print("  Weights over active rows", show(weights))
    print("  Weighted residuals by overlap", show(dual))
    print("  Attaining masses by overlap", show(design))
    print("  Sharp first omission loss", eps, f"{float(eps):.15f}")
    print("  Uniform except one loss", uniform_loss, f"{float(uniform_loss):.15f}")
    print("  Reference gap", gap, f"{float(gap):.15f}")
    print("  Gap after optimal omission", left, f"{float(left):.15f}")
    if k == 9:
        bound = 2 * (1 - a) / (total - 2)
        assert eps == uniform_loss and bound < gap
        print("  Uniform after any two exclusions, loss at most", bound)
    elif b:
        assert gap < uniform_loss and F(19, 20) * uniform_loss < gap
    else:
        floor = (1 - F(20, 19) * gap / eps) / total
        assert floor > 0
        print("  Each mass must exceed", floor, f"{float(floor):.15f}",
              "for the corrected cutoff at reference")
    print()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    tight8 = (0, 1, 2, 3, 4, 6, 7, 12)
    verify([161, 70, 135, 70, 161, 0, 315, 0, 273], 315,
           F(1, 3), F(0), F(8, 45), tight8,
           [(3, 3), (6, 0), (7, 0), (7, 1), (12, 4)],
           F(90353, 189197868))
    verify([210, 0, 105, 30, 105, 12, 138, 0, 112, 210], 210,
           F(4, 13), F(0), F(9, 13), (0, 1, 2, 3, 4, 6, 7, 10),
           [(1, 1), (2, 2), (3, 3), (4, 4)], F(3, 3094))
    verify([504, 299, 370, 211, 328, 0, 504, 0, 208], 504,
           F(94, 117), F(-44, 819), F(23, 117), tight8,
           [(3, 3), (4, 4), (6, 0), (6, 5), (7, 1)],
           F(1104877480705, 3026443622580378))
    print("All three first omission bounds attained and verified exactly.")
