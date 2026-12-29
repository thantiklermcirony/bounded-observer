"""Exact rank endpoints for real polynomial matrix factors. Standard library only.

M is a symmetric polynomial matrix with entries in Q[x], presented in
ascending powers. For the examples, positivity is certified by the supplied
factor rows. endpoints() assumes positivity on the whole real line.
Small dimensions only. Use independent code for production work.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb
from random import Random


def trim(p):
    p = list(map(F, p))
    while p and not p[-1]:
        p.pop()
    return tuple(p)


def add(p, q):
    h = [F(0)] * max(len(p), len(q))
    for z in (p, q):
        for i, a in enumerate(z):
            h[i] += a
    return trim(h)


def mul(p, q):
    h = [F(0)] * max(0, len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            h[i+j] += a*b
    return trim(h)


def scale(p, a):
    return trim(c*a for c in p)


def divide(p, q):
    assert q
    u = ()
    while p and len(p) >= len(q):
        v = (F(0),)*(len(p)-len(q))+(F(p[-1])/q[-1],)
        p = add(p, scale(mul(q, v), -1))
        u = add(u, v)
    return u, p


def gcd(p, q):
    while q:
        p, q = q, divide(p, q)[1]
    return scale(p, F(1)/p[-1]) if p else ()


def diff(p):
    return trim(i*p[i] for i in range(1, len(p)))


def real_degree(p):
    # gcd peeling counts real roots with multiplicity, including repeated pairs.
    n = 0
    while len(p) > 1:
        g = gcd(p, diff(p))
        h = divide(p, g)[0]
        seq = [h, diff(h)]
        while len(seq[-1]) > 1:
            seq.append(scale(divide(*seq[-2:])[1], -1))
        def changes(sign):
            bits = [v[-1]*sign**(len(v)-1) < 0 for v in seq]
            return sum(a != b for a, b in zip(bits, bits[1:]))
        n += changes(-1) - changes(1)
        p = g
    return n


def is_square(p):
    assert p and p[-1] == 1
    if len(p) % 2 == 0:
        return False
    d = len(p)//2
    a = [F(0)]*d+[F(1)]
    for i in reversed(range(d)):
        a[i] = (p[d+i]-mul(a, a)[d+i])/2
    return mul(a, a) == p


def det(M, I):
    h = ()
    for J in permutations(I):
        inv = sum(j > k for a, j in enumerate(J) for k in J[a+1:])
        p = (F((-1)**inv),)
        for i, j in zip(I, J):
            p = mul(p, M[i][j])
            if not p:
                break
        h = add(h, p)
    return h


def endpoints(M):
    m = len(M)
    for r in range(m, 0, -1):
        g = ()
        for I in combinations(range(m), r):
            g = gcd(g, det(M, I))
        if g:
            deg = len(g)-1
            rd = real_degree(g)
            assert rd % 2 == deg % 2 == 0 and rd <= deg <= r*max(len(M[i][i])-1 for i in range(m))
            q = (deg-rd)//2
            return r, q, r+int(not is_square(g)), r+q, q*(q-1)//2
    return 0, 0, 0, 0, 0


def gram(rows):
    return [[sum_poly(mul(trim(a), trim(b)) for a, b in zip(x, y))
             for y in zip(*rows)] for x in zip(*rows)]


def sum_poly(terms):
    h = ()
    for t in terms:
        h = add(h, t)
    return h


def rank(rows):
    a = [[F(c) for p in row for c in p] for row in rows]
    i = 0
    for j in range(len(a[0])):
        y = next((l for l in range(i, len(a)) if a[l][j]), None)
        if y is None:
            continue
        a[i], a[y] = a[y], a[i]
        for l in range(i+1, len(a)):
            t = a[l][j]/a[i][j]
            a[l] = [x-t*z for x, z in zip(a[l], a[i])]
        i += 1
    return i


O, X, A, B = (0, 0), (0, 1), (1, 0), (1, -1)
two = [[B, (0, -1)], [X, B]]
four = [[B, O], [O, B], [X, O], [O, X]]
assert gram(two) == gram(four) and (rank(two), rank(four)) == (2, 4)
cases = [
    ("zero", [[O]], (0, 0, 0, 0, 0)),
    ("constant", [[A]], (1, 0, 1, 1, 0)),
    ("moving kernel", [[A, X]], (1, 0, 1, 1, 0)),
    ("real double chain", [[X, A], [O, X]], (2, 0, 2, 2, 0)),
    ("chain at infinity", [[A, X], [O, A]], (2, 0, 2, 2, 0)),
    ("scalar ellipse", [[X], [B]], (1, 1, 2, 2, 0)),
    ("two or four", two, (2, 2, 2, 4, 1)),
    ("unequal ellipses", [[A, O], [O, (2, 0)], [X, O], [O, X]], (2, 2, 3, 4, 1)),
    ("three ellipses", [[A,O,O],[O,A,O],[O,O,A],[X,O,O],[O,X,O],[O,O,X]], (3, 3, 4, 6, 3)),
    ("mixed singular", [[A,X,O,O],[O,O,X,O],[O,O,O,A],[O,O,O,X]], (3, 1, 4, 4, 0))
]
print("case                 r q min max freedom")
for label, rows, expected in cases:
    ans = endpoints(gram(rows))
    assert ans == expected and ans[2] <= rank(rows) <= ans[3]
    print(f"{label:20}", *ans)
rng = Random(374)
for i in range(120):
    d, m = rng.randint(1, 6), rng.randint(1, 4)
    rows = [[(rng.randint(-2,2), rng.randint(-2,2)) for _ in range(m)] for _ in range(d)]
    z = endpoints(gram(rows))
    assert z[2] <= rank(rows) <= z[3]
    # Swap zero with infinity. Then mix columns by a unimodular shear.
    trans = [[(b, a) for a, b in row] for row in rows]
    if m > 1:
        for row in trans:
            row[0] = tuple(a+3*b for a, b in zip(row[0], row[-1]))
    assert endpoints(gram(trans)) == z
print("120 exact random examples passed rank enclosure and both basis changes.")

# Two columns with common squared length (1+x^2)^(p-1).
# Use diagonal positive weights in the monomial basis for the large factor.
# For the small factor use real and imaginary parts of (1+i x)^(p-1).
for p in range(1, 11):
    c = [comb(p-1,j) for j in range(p)]
    a = tuple(c[j]*[1,0,-1,0][j%4] for j in range(p))
    b = tuple(c[j]*[0,1,0,-1][j%4] for j in range(p))
    h = [[a,tuple(-i for i in b)],[b,a]]
    M = gram(h)
    assert rank(h) == 2 and M[0][1] == () and M[0][0] == M[1][1]
    assert M[0][0] == trim(c[j//2] if j%2==0 else 0 for j in range(2*p-1))
    q = 2*p-2
    assert endpoints(M)==(2,q,2,2*p,q*(q-1)//2)
print("Orders 1 to 10 passed the factor-p separation check.")
