"""R98. Exact rational, synthetic checks. Python standard library only."""
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt

if not __debug__:
    raise RuntimeError('Enable assertions')

N = 4
I = range(N)
U = F(1, N)
PERMS = list(permutations(I))
X = [1672, 1648, 1656, 1632]
E = [0, 1]  # Left and right changed. Remaining tags are left and right unchanged.
TAGS = [[F(264, x)]*2+[F(x-528, 2*x)]*2 for x in X]


def apply(p, perm):
    return [p[perm.index(i)] for i in I]


def mix(p, t):
    return [U+t*(x-U) for x in p]


def infer(records):
    # records[s][perm][a] = one raw categorical probability.
    avg = [sum(records[0][perm][a] for perm in PERMS)/len(PERMS) for a in I]
    K = {}
    for s, a, i, j in product(I, repeat=4):
        vals = [records[s][perm][a] for perm in PERMS if perm[j] == i]
        K[a, i, s, j] = F(N-1, N)*(sum(vals)/len(vals)-avg[a])
    # Choose an informative detector contrast using the nonzero changed variation.
    def mask(a, i, s):
        return sum(K[a, i, s, j] for j in E)
    a, i = next((a, i) for a, i in product(I, repeat=2)
                if mask(a, i, 0) != mask(a, i, 1))
    v = [mask(a, i, s) for s in I]
    g, x, y, xy = v
    r2 = (g-x)*(y-xy)/((g-y)*(x-xy))
    r = F(isqrt(r2.numerator), isqrt(r2.denominator))
    assert r*r == r2  # Rational examples.
    ratio = r/(r+1)*(xy-g)/(x-g)
    assert ratio > 1
    c = (xy-ratio*x)/(F(len(E), N)*(ratio-1))
    p = [[U+K[a, i, s, j]/c for j in I] for s in I]
    s, j = next((s, j) for s, j in product(I, repeat=2) if p[s][j] != U)
    M = [[avg[a]+K[a, i, s, j]/(p[s][j]-U) for i in I] for a in I]
    return p, M, r


def permuted():
    t = F(1, 3)
    detector = [mix([F(i == j) for i in I], t) for j in I]
    for xs in [X, [1672, 1648, 1648, 1624], [1672, 1656, 1648, 1632]]:
        P = [[F(264, x)]*2+[F(x-528, 2*x)]*2 for x in xs]
        rec = [{perm: mix(apply(p, perm), t) for perm in PERMS} for p in P]
        p, recovered, r = infer(rec)
        assert p == P and recovered == detector
        assert r == F(xs[0]-xs[1], xs[0]-xs[2])
        print('reciprocal rectangle, recovered all sources and detector, a/b =', r)
    # A modified interaction, identical total strengths, nonconstant changed weight.
    shifted = [mix(p, F(1, 2)) for p in TAGS]
    weights = [x*sum(q[:2]) for x, q in zip(X, shifted)]
    assert len(set(weights)) == N
    num = 0
    for p, q in zip(TAGS, shifted):
        for perm in PERMS:
            a = mix(apply(p, perm), F(1, 3))
            b = mix(apply(q, perm), F(2, 3))
            assert a == b
            # Include a detector losing events, each subset, and measured blanks.
            for mask in product([0, 1], repeat=N):
                def raw(y):
                    hit = sum(u*z for u, z in zip(mask, y))
                    positive = F(3, 4)*hit+F(1, 8)*(1-hit)
                    negative = F(1, 8)*hit+F(1, 2)*(1-hit)
                    ready = F(4, 7)
                    return ready*positive, ready*negative, ready*(1-positive-negative), 1-ready
                assert raw(a) == raw(b)
                num += 1
    print('full-rank positive selector alias, equal raw subset tests', num)
    print('changed weights 528 each versus', *weights)


def preswitch():
    # R97 Gains example. Build strengths independently from the phase/spin formula.
    h = [F(1, 2), F(1, 4), F(1, 8), F(1, 8)]
    ell = h[::-1]

    def channel(q):
        return [q*x+(1-q)*y for x, y in zip(h, ell)]

    for xr, (k, spin) in zip(X, [(2, 0), (4, 0), (2, 2), (4, 2)]):
        T, S = F(44, 195), F(44, 65)
        xc = 1056+288*(T+3*S)-2*(T*k*k/F(2, 9)+S*spin*(spin+2)/F(2, 3))
        assert F(65, 66)*xc == xr
        assert channel(F(528, xr)) == channel(F(33, 65)*1056/xc)
        assert F(264, xr) != F(33, 65)*11*(48-3*k)/xc
    print('two R97 families agree after pre-switch confusion, all four bright blocks')


def double():
    # Correlated binary joint response with an arbitrary nonadditive interaction.
    J = [[F(10+(a+2*c+a*c) % 17, 40) for c in I] for a in I]
    rectangle = J[0][0]-J[1][0]-J[0][1]+J[1][1]
    assert rectangle != 0

    def route(i, j):
        return (i, j)+tuple(v for v in I if v not in (i, j))

    def read(p, P, Q):
        return sum(p[i]*J[P.index(i)][Q.index(i)] for i in I)

    for p in TAGS+[mix(row, F(1, 2)) for row in TAGS]+[[U]*N, [F(1), 0, 0, 0]]:
        result = []
        for i in I:
            j, k = (i+1) % N, (i+2) % N
            P, Pr = route(i, j), route(j, i)
            Q, Qr = route(i, k), route(k, i)
            value = read(p, P, Q)-read(p, Pr, Q)-read(p, P, Qr)+read(p, Pr, Qr)
            assert value == rectangle*p[i]
            result.append(value)
        assert sum(result) == rectangle
        assert [v/sum(result) for v in result] == p
    print('duplicate classical tag, correlated joint detector, recovered 10 sources')
    print('joint rectangle =', rectangle)
    # Independent fresh draws change the mixed difference.
    p = TAGS[0]
    q = [p[i]-p[(i+1) % N] for i in I]
    r = [p[i]-p[(i+2) % N] for i in I]
    def fresh(P, Q):
        return sum(p[i]*p[j]*J[P.index(i)][Q.index(j)] for i in I for j in I)
    for i in I:
        j, k = (i+1) % N, (i+2) % N
        P, Pr = route(i, j), route(j, i)
        Q, Qr = route(i, k), route(k, i)
        value = fresh(P, Q)-fresh(Pr, Q)-fresh(P, Qr)+fresh(Pr, Qr)
        assert value == rectangle*q[i]*r[i]
    assert q[0]*r[0] == 0 and p[0] > 0
    print('independent fresh draws fail the duplicate test at tag 0')


if __name__ == '__main__':
    permuted()
    preswitch()
    double()
