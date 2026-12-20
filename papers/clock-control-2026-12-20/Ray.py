"""Exact sparse examples for Ray.md. Run python -B Ray.py. Standard library."""
from collections import defaultdict
from fractions import Fraction as Q

O = (0, 0, 0, 0)
e = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
S = (1,) * 4


def mono(v=O, a=1):
    return {v: Q(a)} if a else {}


def add(*terms):
    r = defaultdict(Q)
    for f in terms:
        for v, a in f.items():
            r[v] += a
    return {v: a for v, a in r.items() if a}


def prod(f, g):
    r = defaultdict(Q)
    for v, a in f.items():
        for w, b in g.items():
            r[tuple(i+j for i, j in zip(v, w))] += a*b
    return {v: a for v, a in r.items() if a}


def scale(f, a):
    return {v: b*a for v, b in f.items() if a}


def diff(v):
    return add(mono(v), mono(tuple(-k for k in v)), mono(O, -2))


def coords(v):
    t, i, j, k = v
    return (6*t-5*i, t-i, k-j, j)


def sample(n, u, l, m):
    return (n-5*u, n-6*u, m, m+l)


def grade(f, high, x_shift=0):
    g = {}
    for v, a in f.items():
        n, u, l, m = coords(v)
        assert sample(n, u, l, m) == v and n <= high
        g[high-n, u+x_shift, l, m] = a
    return g


def layer(f, j):
    return {(u, l, m): a for (i, u, l, m), a in f.items() if i == j}


def laws(gamma):
    # alpha=(2,1,1,1), t=-1, all p_i=1. These are sample offsets.
    A0 = scale(diff(e[0]), 4)
    A1, A2, A3 = (diff(i) for i in e[1:])
    P0 = add(mono(O, -1), scale(diff(S), -gamma))
    F = scale(add(A0, prod(P0, add(A1, A2, A3))), Q(1, 4))
    R = add(scale(prod(A0, A1), -1), prod(P0, prod(A2, A3)))
    p = grade(F, 6, -1)
    r = grade(scale(R, Q(1, 4)), 11)
    q = gamma/4
    assert layer(p, 0) == add(mono((0, 0, 0)), mono((0, 0, 1), -q))
    assert layer(r, 0) == mono((2, 0, 0), -1)
    assert max(v[0] for v in p) == 12
    if q:
        assert min(v[3] for v in p) == -2 and max(v[3] for v in p) == 2
    assert all(abs(u) <= 4 and abs(l) <= 1 and abs(m) <= 2 for j, u, l, m in p)
    assert all(max(abs(k) for k in v[1:]) <= 2 for v in r)
    return p, r, F, q


def solve(C, q, last):
    # Solve (1-qw)y=C line by line from the zero past. Keep entries
    # through the final sampled address even when the tail is infinite.
    lines = defaultdict(dict)
    for (u, l, m), c in C.items():
        lines[u, l][m] = c
    y = {}
    for (u, l), f in lines.items():
        a = Q()
        for m in range(min(f), last+1):
            a = f.get(m, 0) + q*a
            if a:
                y[u, l, m] = a
    check = prod(add(mono((0, 0, 0)), mono((0, 0, 1), -q)), y)
    assert {v: a for v, a in check.items() if v[2] <= last} == C
    return y


def scan(p, r, q, H, expected, envelope=None):
    box = H if envelope is None else envelope
    assert set(H) <= set(box)
    n0, u0, l0, m0 = map(min, zip(*(coords(v) for v in box)))
    N, u1, l1, m1 = map(max, zip(*(coords(v) for v in box)))
    B = 4*(N-n0) + 12*(m1-m0)
    h = grade(H, N)
    hr = prod(h, r)
    parts = [layer(p, i) for i in range(13)]
    compact = []
    for j in range(B+1):
        C = add(layer(hr, j), *(scale(prod(parts[i], compact[j-i]), -1)
                                for i in range(1, min(j, 12)+1)))
        m = m1+3+2*j
        assert all(k < m and u0-2-4*j <= u <= u1+2+4*j
                   and l0-2-j <= l <= l1+2+j for u, l, k in C)
        y = solve(C, q, m+1)
        hits = []
        for u in range(u0-3-4*j, u1+2+4*j):
            for l in range(l0-2-j, l1+3+j):
                # Sample offsets v, v' correspond to physical addresses -v, -v'.
                v = sample(5+N-j, u, l, m)
                t = sample(5+N-j, u, l, m+1)
                assert tuple(a-b for a, b in zip(t, v)) == (0, 0, 1, 1)
                a, b = (y.get((u+1, l, k), 0) for k in (m, m+1))
                if a or b:
                    assert a and b and b/a == q
                    hits.append((a, b))
        if hits:
            assert j == expected
            return B, j, len(hits)
        # Without a surviving tail this is an identity on the full layer.
        assert prod(parts[0], y) == C
        compact.append(y)
    assert expected is None
    return B, None, 0


def residuals(p, r, q):
    # Infer the two fixed coefficient stencils from independent calibrations.
    U = laws(Q(0))[0]
    V = scale(add(laws(Q(1, 16))[0], scale(U, -1)), 64)
    assert add(U, scale(V, q)) == p
    # The bare pulse. Retain all terms needed by the two target stencils.
    y0 = solve(layer(r, 0), q, 8)
    y1 = solve(add(layer(r, 1), scale(prod(layer(p, 1), y0), -1)), q, 8)
    y = {(j, *k): a for j, f in enumerate((y0, y1)) for k, a in f.items()}
    eps = Q(1, 10**12)
    norm = sum(map(abs, p.values()))
    for j, ratio in [(0, q), (1, 7*q/6)]:
        m = 3+2*j
        a, b = (y[j, 2, 0, k] for k in (m, m+1))
        assert a and b/a == ratio
        target = (j, 2, 0, m+1)
        assert target not in r

        def dot(f, noise):
            total = Q()
            for v, weight in f.items():
                site = tuple(t-k for t, k in zip(target, v))
                assert site[0] < 0 or site[3] <= 8
                c = p.get(v, 0)
                total += weight*(y.get(site, 0) + noise*((c > 0)-(c < 0)))
            return total

        assert dot(U, 0) + q*dot(V, 0) == 0
        assert dot(U, eps) + q*dot(V, eps) == eps*norm
        if j == 0:
            assert dot(U, 0) == b and dot(V, 0) == -a
            assert abs(dot(U, eps)) > eps*sum(map(abs, U.values()))
    print('Bare pair ratios', q, 7*q/6, 'full residual zero at both, noise bound attained.')


def run(gamma):
    p, r, F, q = laws(gamma)
    tie = mono((0, 0, 1, 1))
    lead = add(mono(), scale(tie, -q))
    tests = [('bare', mono(), 0, None),
             ('spatial mix', add(mono(), mono(e[2], -2)), 0, None),
             ('loose box', mono(), 1, [O, sample(1, 2, -1, -1)])]
    if q:
        residuals(p, r, q)
        assert layer(p, 1) and len(layer(p, 1)) == 1
        H = mono()
        for j in range(1, 5):
            H = prod(H, lead)
            tests.append(('edge filter '+str(j), H, j, None))
        # A mixed filter erases every layer before a delayed point drive.
        tests.append(('delayed survivor', add(F, mono(sample(-9, 1, 2, 0))), 15, None))
        # F as the whole filter gives a compact response. Check the exact
        # polynomial identity, without using the search bound to assume it.
        h = grade(F, 6)
        assert prod(p, prod(mono((0, 1, 0, 0)), r)) == prod(h, r)
        print('Full equation filter gives a compact response at q', q)
    for label, H, expected, box in tests:
        B, j, n = scan(p, r, q, H, expected if q else None, box)
        print('q', q, label, 'bound', B, 'first hit', j, 'nonzero pairs', n)


def signs():
    mult = [1]*95 + [-1]*97
    q = Q(sum(mult), len(mult))
    assert q == -Q(1, 96)
    for b in (-1, 1):
        assert all((b*a)*a == b for a in mult)
        positive, negative = (1, 0) if b == 1 else (0, 1)
        for m in range(33):
            assert Q(positive-negative, positive+negative) == b*q**m
            positive, negative = (95*positive+97*negative, 97*positive+95*negative)
    print('Two initial signs, 192 labels, exact means through 32 links.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    for g in (Q(0), -Q(1, 24), Q(1, 16)):
        run(g)
    signs()
