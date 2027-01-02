"""R591. Exact jet counts and sparse integer tests. Python 3.11, no dependencies."""
from functools import cache, reduce
from itertools import combinations_with_replacement
from math import comb, gcd


@cache
def monomials(q):
    """Exponents of degree q in four variables."""
    return tuple((a, b, c, q - a - b - c) for a in range(q + 1)
                 for b in range(q - a + 1) for c in range(q - a - b + 1))


def inc(alpha, i):
    return alpha[:i] + (alpha[i] + 1,) + alpha[i + 1:]


def dec(alpha, i):
    assert alpha[i] > 0
    return alpha[:i] + (alpha[i] - 1,) + alpha[i + 1:]


def dim(q):
    return comb(q + 3, 3) if q >= 0 else 0


def radial_count(k):
    assert k >= 2
    return 10 * dim(k) - 4 * dim(k + 1)


def metric(n):
    return 10 * comb(n + 6, 4) - 4 * comb(n + 7, 4) + 10


def forced_upper(n, r=1):
    return metric(n) - r * comb(n + 2, 4)


def source(n):
    return 10 * comb(n + 4, 4) - 4 * comb(n + 3, 4) - 1


def six(n):
    return 6 * comb(n + 4, 4)


def add(a, key, v):
    r = a.get(key, 0) + v
    if r:
        a[key] = r
    elif key in a:
        del a[key]


def rank(rows):
    """Fraction-free pivoting on sparse integer rows, exact rank over Q."""
    pivots = {}
    for row in rows:
        a = dict(row)
        while a:
            j = min(a)
            if j not in pivots:
                pivots[j] = a
                break
            b = pivots[j]
            u, v = b[j], a[j]
            a = {k: u * x for k, x in a.items()}
            for k, x in b.items():
                add(a, k, -v * x)
            d = reduce(gcd, a.values(), 0)
            if d > 1:
                a = {k: x // d for k, x in a.items()}
    return len(pivots)


def slot(i, j, alpha):
    return min(i, j), max(i, j), alpha


def radial(k):
    # x^j h_ij = 0, with h symmetric and homogeneous of degree k.
    for beta in monomials(k + 1):
        for i in range(4):
            yield {slot(i, j, dec(beta, j)): 1 for j in range(4) if beta[j]}


def after_gradient(row):
    # Substitute h_ij = partial_i X_j + partial_j X_i.
    out = {}
    for (i, j, alpha), c in row.items():
        add(out, (j, inc(alpha, i)), (alpha[i] + 1) * c)
        add(out, (i, inc(alpha, j)), (alpha[j] + 1) * c)
    return out


def prolong(k):
    # One principal obstruction, up to a constant, for Phi = Scal Ric^o.
    # Coefficients of partial_0 partial_1 applied to linearized scalar curvature.
    sign = (1, -1, -1, -1)
    for beta in monomials(k - 4):
        r = {}
        def term(i, j, u, v, coefficient):
            alpha = beta
            for s in (0, 1, u, v):
                alpha = inc(alpha, s)
                coefficient *= alpha[s]
            add(r, slot(i, j, alpha), coefficient)
        for i in range(4):
            for j in range(4):
                term(i, j, i, j, sign[i] * sign[j])
                term(i, i, j, j, -sign[i] * sign[j])
        yield r


def divergence(q):
    # Symmetric contravariant tensor coefficients.
    for beta in monomials(q - 1):
        for i in range(4):
            yield {slot(i, j, inc(beta, j)): beta[j] + 1 for j in range(4)}


def trace_projection(q):
    # Keep off-diagonal entries and T^ii + T^00 for spatial i.
    for alpha in monomials(q):
        for i, j in combinations_with_replacement(range(4), 2):
            if i != j:
                yield {(i, j, alpha): 1}
            elif i:
                yield {(i, i, alpha): 1, (0, 0, alpha): 1}


def trace_loophole():
    # xi=(1,2,0,0), eta=(1,-1,-1,-1), xi^2=-3. A basis of ker xi has metric 3,-1,-1.
    xi = (1, 2, 0, 0)
    sign = (1, -1, -1, -1)
    d2 = sum(e * x * x for e, x in zip(sign, xi))
    assert d2 == -3
    a, b, c = (2, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
    targets = [
        {(i, j): u[i]*v[j]+v[i]*u[j] for i in range(4) for j in range(4)}
        for u, v in [(a, b), (a, c), (b, c)]
    ] + [
        {(i, j): a[i]*a[j]+3*u[i]*u[j] for i in range(4) for j in range(4)}
        for u in (b, c)
    ]
    for y in targets:
        assert sum(sign[i]*y[i, i] for i in range(4)) == 0
        assert all(sum(y[i, j]*sign[j]*xi[j] for j in range(4)) == 0
                   for i in range(4))
    assert rank([{ij: v for ij, v in y.items() if v} for y in targets]) == 5
    def ric(H):
        return {(i, j): sum(sign[k] * (
            xi[k]**2 * H[i, j] - xi[k] * xi[i] * H[k, j]
            - xi[k] * xi[j] * H[i, k] + xi[i] * xi[j] * H[k, k])
            for k in range(4)) for i in range(4) for j in range(4)}
    for y in targets:
        assert ric(y) == {ij: d2 * t for ij, t in y.items()}
    R = ric({(i, j): int(i == j)*sign[i] for i in range(4) for j in range(4)})
    scal = sum(sign[i] * R[i, i] for i in range(4))
    assert scal == 6 * d2
    u = [sum(R[i, j]*sign[j]*xi[j] for j in range(4)) for i in range(4)]
    assert xi[0]*u[1] - xi[1]*u[0] == 0
    # Add A deltaScal, A=diag(3,1,1,1), so A is trace-free.
    defect = scal * (xi[0] * (-xi[1]) - xi[1] * 3 * xi[0])
    assert defect == 144
    print("Five trace-zero transverse stresses lift, scalar test defect", defect)


def main():
    print("degree, radial rank, obstruction rank on radial kernel, trace-free conserved rank")
    for k in range(11):
        assert len(monomials(k)) == dim(k)
        div = list(divergence(k))
        assert rank(div) == 4 * dim(k - 1)
        src = rank(div + list(trace_projection(k))) - rank(div)
        assert src == 10 * dim(k) - 4 * dim(k - 1) - (k == 0)
        if k < 2:
            print(k, "-", "-", src)
            continue
        rad = list(radial(k))
        obstruction = list(prolong(k))
        assert len(rad) == 4 * dim(k + 1)
        assert rank(map(after_gradient, rad)) == len(rad)
        assert all(not after_gradient(row) for row in obstruction)
        total = rank(rad + obstruction)
        assert total - len(rad) == dim(k - 4)
        print(k, len(rad), total - len(rad), src)
    for n in range(201):
        assert metric(n) == sum(radial_count(k) for k in range(2, n + 3))
        assert forced_upper(n) == metric(n) - sum(dim(k - 4) for k in range(4, n + 3))
        assert source(n) == sum(10 * dim(k) - 4 * dim(k - 1)
                                for k in range(n + 1)) - 1
    print("first contradiction n, metric, lost rank, upper, lower, excess")
    for low, expected in ((source, 23), (six, 38)):
        n = next(n for n in range(201) if low(n) > forced_upper(n))
        assert n == expected
        for k in (n - 1, n):
            print(low.__name__, k, metric(k), metric(k) - forced_upper(k),
                  forced_upper(k), low(k), low(k) - forced_upper(k))
    for low, expected in ((source, [23, 14, 11]), (six, [38, 22, 16])):
        first = [next(n for n in range(201) if low(n) > forced_upper(n, r))
                 for r in (1, 2, 3)]
        assert first == expected
        print(low.__name__, "thresholds for ranks 1,2,3", first)
    trace_loophole()
    print("Exact integer ranks and counts pass")


if __name__ == "__main__":
    main()
