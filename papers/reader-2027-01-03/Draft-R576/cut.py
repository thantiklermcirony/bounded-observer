"""Exact finite checks for Cut.md. Python standard library, with assertions on."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod


EDGES = list(combinations(range(5), 2))
SHEARS = (
    (3, 5, 3, 1, 7, 3, 1, 6, 2, 2),
    (4, 2, 2, 7, 14, 1, 2, 5, 5, 1),
    (1, 6, 2, 2, 10, 4, 7, 3, 2, 3),
)
RECUT = (1, 6, 13, 10, 1, 6, 4, 1, 1, 4)
I = [[int(i == j) for j in range(4)] for i in range(4)]
SHEAR = [row[:] for row in I]
SHEAR[1][0] = Q(1, 3)
SCALE = [row[:] for row in I]
SCALE[1][1], SCALE[2][2] = Q(4, 3), Q(2, 3)


def det(a):
    if not a:
        return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in a[1:]])
               for j, x in enumerate(a[0]))


def gram(p):
    m = [[0]*5 for _ in range(5)]
    for (i, j), v in zip(EDGES, p):
        m[i][i] += v
        m[j][j] += v
        m[i][j] -= v
        m[j][i] -= v
    return [row[1:] for row in m[1:]]


def transform(p, d):
    g = gram(p)
    b = [[sum(g[k][l]*d[k][i]*d[l][j] for k, l in product(range(4), repeat=2))
          for j in range(4)] for i in range(4)]
    q = tuple(sum(b[j-1]) if not i else -b[i-1][j-1] for i, j in EDGES)
    assert min(q) > 0 and gram(q) == b
    assert det(b) == det(g)*det(d)**2
    return q


def tree(p, vertices):
    # Direct enumeration on each induced subgraph, including singleton trees.
    allowed = [i for i, (a, b) in enumerate(EDGES) if a in vertices and b in vertices]
    val = 0
    for subset in combinations(allowed, len(vertices)-1):
        comp = list(range(5))
        for i in subset:
            a, b = EDGES[i]
            u, v = comp[a], comp[b]
            comp = [v if k == u else k for k in comp]
        if len({comp[i] for i in vertices}) == 1:
            val += prod(p[j] for j in subset)
    return val


def law(p):
    g = gram(p)
    full = set(range(5))
    assert tree(p, full) == det(g)
    rates = {}
    for z in product([0, 1], repeat=4):
        if not any(z):
            continue
        s = {i+1 for i, x in enumerate(z) if x}
        rates[z] = Q(tree(p, s)*tree(p, full-s), det(g))
    hold = 1-2*sum(rates.values())
    assert hold > 0 and min(rates.values()) > 0
    second = [[sum(r*z[i]*z[j] for z, r in rates.items()) for j in range(4)]
              for i in range(4)]
    for i, j in product(range(4), repeat=2):
        assert sum(g[i][k]*second[k][j] for k in range(4)) == I[i][j]
    # Records include signed visible displacements and a true hold flag.
    visible = {(0, 0, True): hold}
    for sign in (-1, 1):
        for z, r in rates.items():
            key = (sign*z[0], sign*z[3], False)
            visible[key] = visible.get(key, 0) + r
    assert sum(visible.values()) == 1
    return visible, rates


def faces(p):
    # Product of squared k-parallelepiped volumes per vertex.
    g = gram(p)
    ans = []
    for k, total in enumerate([15, 50, 60, 24], start=1):
        minors = []
        for f in product(range(k+1), repeat=4):
            if not all(j in f for j in range(1, k+1)):
                continue
            h = [[sum(g[i][j] for i in range(4) for j in range(4)
                      if f[i] == x and f[j] == y)
                  for y in range(1, k+1)] for x in range(1, k+1)]
            minors.append(det(h))
        assert len(minors) == total and min(minors) > 0
        ans.append(prod(minors))
    assert ans[-1] == det(g)**24
    return ans


def log_interval(r):
    # Rational enclosures. Output the midpoint rounded down to 12 places
    # with a separately verified strict error smaller than 2e-12.
    def small(x):
        assert 1 <= x <= 2
        y = (x-1)/(x+1)
        a = 2*sum(y**j/j for j in range(1, 32, 2))
        return a, a+2*y**33/(33*(1-y*y))
    x = Q(r)
    n = 0
    while x < 1:
        x *= 2
        n -= 1
    while x > 2:
        x /= 2
        n += 1
    a, b = small(x)
    u, v = small(Q(2))
    lo, hi = (a+n*u)/2, (b+n*v)/2
    if n < 0:
        lo, hi = (a+n*v)/2, (b+n*u)/2
    z = Q(((lo+hi)*10**12)//2, 10**12)
    assert z - Q(2, 10**12) < lo <= hi < z + Q(2, 10**12)
    return (z-Q(2, 10**12), z+Q(2, 10**12))


def midd(a):
    return float(sum(a)/2)


def certify(rows, lo, hi):
    n = len(rows)
    assert all(len(row) == n for row in rows)
    # Determinants are affine in each entry separately.
    values = [det([list(entries[i*n:i*n+n]) for i in range(n)])
              for entries in product(*(it for row in rows for it in row))]
    assert lo < min(values) <= max(values) < hi
    print('determinant in', lo, hi, 'all', len(values), 'box vertices checked')


def sharp(row):
    x, y, z = row
    return [(y[0]-Q(4, 3)*x[1], y[1]-Q(4, 3)*x[0]), z]

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rows = []
    for name, p in zip("ABC", SHEARS):
        q = transform(p, SHEAR)
        visible, left = law(p)
        other, right = law(q)
        assert visible == other
        print(name, 'det', det(gram(p)), 'hold', visible[0, 0, True])
        event = visible[1, 0, False]
        zero = sum(r for z, r in left.items() if z[0] and not z[1] and not z[3])
        assert 0 < zero < event
        # Enumerate all possible three-step lifted records in the event.
        for h, rates in enumerate((left, right)):
            mass = 0
            marked = 0
            options = [z for z in rates if z[0] and not z[3]]
            for triple in product(options, repeat=3):
                w = prod(rates[z] for z in triple)
                mass += w
                if sum(z[1] for z in triple)+h == 0:
                    marked += w
            assert mass == event**3 and marked == (zero**3 if h == 0 else 0)
        print('forward probability', event, 'conditional zero winding', (zero/event)**3, 'vs 0')
        edge = (0, 1, 0, 0)
        assert left[edge] != right[edge]
        print('one-tick loop flag', 2*left[edge], 'vs', 2*right[edge])
        u, v = faces(p), faces(q)
        assert u[3] == v[3]
        row = [log_interval(Q(v[j], u[j])) for j in range(3)]
        rows.append(row)
        print('log contrast per vertex', *(f'{midd(x):.8f}' for x in row))
    certify(rows, Q(-144, 100000), Q(-142, 100000))
    certify([sharp(x) for x in rows[:2]], Q(332, 100000), Q(334, 100000))
    p, q = RECUT, transform(RECUT, SCALE)
    N, M = 3*4*4*3, 3*3*6*3
    assert N != M and M*det(SCALE) == N
    assert N**2*det(gram(p)) == M**2*det(gram(q))
    for dilation in (1, 2):
        a, b = (tuple(x*dilation**2 for x in v) for v in (p, q))
        obs, l = law(a)
        obs2, r = law(b)
        assert obs == obs2
        # Physical two-step return, excluding all port holds on tick one.
        prob = [2*sum(t*t for t in rates.values()) for rates in (l, r)]
        assert prob[0] != prob[1]
        print('recut', N, M, 'dilation', dilation, 'hold', obs[0,0,True])
        print('return on second tick', prob[0], 'vs', prob[1])
    print('extra log-volume coefficient after doubling', 24*4*(M-N), 'times log 2')


if __name__ == '__main__':
    main()
