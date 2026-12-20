"""Finite checks for Tolerance.md. Python standard library, exact rational bounds."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

axes = range(3)
half = Q(1, 2)
scale = 10**14


def root_bounds(t):
    assert t >= 0
    k = isqrt((t.numerator * scale**2) // t.denominator)
    a, b = Q(k, scale), Q(k+1, scale)
    assert a*a <= t < b*b
    return a, b


def add(x, j, step):
    return x[:j] + (x[j]+step,) + x[j+1:]


def weights(u, b, c):
    # Polynomial 1 + i*b*y + c*y^2. Pair entries are real and imaginary.
    Y = list(map(Q, range(-u, u+1)))
    I = Y + [Q(u+1)]
    H = [x-half for x in I]
    mu = sum(y*y for y in Y)/len(Y)
    d = sum(x*x for x in I)/len(I)
    t = -mu/2
    T = {(x,y,z): (c*((x*x+y*y-z*z)/2+t), Q(0))
         for x, y, z in product(Y, repeat=3)}
    X = [{}, {}, {}]
    for x, y, z in product(H, I, I):
        X[0][x,y,z] = (x*(half+c*((y*y+z*z)/4-x*x/12+Q(1,48)-t/2)), b*x*y/2)
    for x, y, z in product(I, H, I):
        X[1][x,y,z] = (c*y*((-x*x+z*z)/4-y*y/12+Q(1,48)-t/2), -b*(x*x-d)/4)
    for x, y, z in product(I, I, H):
        X[2][x,y,z] = (c*z*((-x*x-y*y)/4+z*z/12-Q(1,48)-t/2), Q(0))

    # Half-cell differences at every staggered probe site.
    def diff(j, i, s, part):
        return X[j][add(s, i, half)][part] - X[j][add(s, i, -half)][part]

    checked = 0
    for p in T:
        for i, j in product(axes, repeat=2):
            if i > j:
                continue
            s = p if i == j else add(add(p, i, half), j, half)
            expected = (1+c*p[1]**2, b*p[1]) if i == j == 0 else (0, 0)
            for part in (0, 1):
                got = diff(j, i, s, part) + diff(i, j, s, part)
                if i == j:
                    got += T[p][part]
                assert got == expected[part]
            checked += 1
    print("Radius", u, "staggered entries checked:", checked)
    return X, T, Y


def upper_norm(table):
    return root_bounds(sum(a*a+b*b for a, b in table.values()))[1]


def project(x, keep):
    return tuple(x[j] for j in keep)


def mean(table, keep):
    sums = {}
    for x, (a, b) in table.items():
        key = project(x, keep)
        v, w, n = sums.get(key, (0, 0, 0))
        sums[key] = (v+a, w+b, n+1)
    return {k: (v/n, w/n) for k, (v, w, n) in sums.items()}


def projected_cost(table, pivot):
    # Sum norms of lower-dimensional arrays. Verify the split on every entry.
    terms = []
    if pivot is None:
        terms = [((j,), mean(table, (j,))) for j in axes]
    else:
        main = mean(table, (pivot,))
        terms.append(((pivot,), main))
        for j in axes:
            if j != pivot:
                pair = mean(table, (pivot, j))
                terms.append(((pivot, j), {k: (a-main[k[:1]][0], b-main[k[:1]][1])
                                             for k, (a, b) in pair.items()}))
    for x, z in table.items():
        for part in (0, 1):
            assert z[part] == sum(w[project(x, k)][part] for k, w in terms)
    return sum(upper_norm(w) for k, w in terms)


def axial_data(Y, b, c):
    # Outward intervals for cos(j*pi/12) on the 24-cell row.
    rt2, rt3, rt6 = [root_bounds(Q(i)) for i in (2, 3, 6)]
    cs = [(Q(1),Q(1)), tuple((v+w)/4 for v,w in zip(rt6,rt2)),
          tuple(v/2 for v in rt3), tuple(v/2 for v in rt2), (half,half),
          tuple((v-w)/4 for v,w in zip(rt6,rt2[::-1])), (Q(0),Q(0))]

    def cosine(j):
        j = min(j % 24, -j % 24)
        if j <= 6:
            return cs[j]
        lo, hi = cs[12-j]
        return -hi, -lo

    s = sum(max((v-1-c*y*y)**2 for v in cosine(int(y))) +
            max((v-b*y)**2 for v in cosine(6-int(y))) for y in Y)
    assert root_bounds(s)[1] < Q('0.01127')
    print("Upper bound on sinusoid remainder:", "%.10f" % root_bounds(s)[1])
    lo, hi = cosine(1)
    assert Q('0.00058052') < (2-2*hi)**2/8 <= (2-2*lo)**2/8 < Q('0.00058053')

    def var(m):
        a, b = root_bounds(m**3)
        v, w = root_bounds(1-m/16)
        return a/(8*w), b/(8*v)

    lower, upper = Q(0), Q(0)
    for j in range(24):
        lo, hi = cosine(j)
        lower += var(2-2*hi)[0]
        upper += var(2-2*lo)[1]
    assert Q('0.68938')**2 < lower/24 <= upper/24 < Q('0.68940')**2
    print("Vacuum plane RMS in (0.68938, 0.68940), pulse in (0.00058052, 0.00058053).")

    mlo, mhi = 2-2*hi, 2-2*lo
    assert Q('0.00222853') < var(mlo)[0] <= var(mhi)[1] < Q('0.00222854')
    # Exact interval recurrence for the late pulse. All lower endpoints positive.
    prev, now = (Q(0), Q(0)), (mlo**2/8, mhi**2/8)
    for _ in range(11):
        assert now[0] > 0
        prev, now = now, (2*(1-mhi/8)*now[0]-prev[1], 2*(1-mlo/8)*now[1]-prev[0])
    assert Q('0.00445704') < now[0] <= now[1] < Q('0.00445706')
    assert 2*Q('0.00047')*Q('0.0025') < Q('0.00154')**2
    print("Vacuum mode variance in (0.00222853, 0.00222854), tick 12 in (0.00445704, 0.00445706).")
    print("Under mode variance cap 0.0025, the mixture response is below 0.00154 at every tick.")

def main():
    X, T, Y = weights(1, Q(0), Q(-2))
    assert all(1-2*y*y == (-1 if y else 1) for y in Y)
    assert sum(map(upper_norm, X)) < Q('35.1')
    assert upper_norm(T) < Q('4.25')
    assert 2*((Q('35.1')+Q('4.25'))*Q('0.02'))**2 == Q('1.238738')
    print("Radius one local response cap 1.238738 versus target 2.")
    b, c = Q('0.252'), Q(-1,30)
    X, T, Y = weights(2, b, c)
    axial_data(Y, b, c)
    local = sum(map(upper_norm, X)), upper_norm(T)
    sliced = sum(projected_cost(X[j], j) for j in axes), projected_cost(T, None)
    for name, actual, gb, tb, g, t in (
            ("local", local, "16.53", "0.541", "0.0004", "0.001"),
            ("slices", sliced, "6.425", "0.188", "0.001", "0.005")):
        assert actual[0] < Q(gb) and actual[1] < Q(tb)
        cap = 2*(Q('0.70')*Q('0.01127') + Q(gb)*Q(g) + Q(tb)*Q(t))**2
        assert cap < Q('0.00047') < Q('0.00050')
        print("Radius two", name, "gradient and trace coefficients %.8f %.8f" % actual,
              "response cap %.12f" % cap)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    main()
