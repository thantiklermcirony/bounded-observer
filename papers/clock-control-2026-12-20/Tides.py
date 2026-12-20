"""Tidal coupling, compact contacts and finite pulse windows. Run beside Plane.py."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import ceil
from Order import D as metric, A, response, factor, c
from Plane import bare, apply, clean

space = (1, 2, 3)
ports = [(i, j) for i, j in c.sym if i and j]
electric = {(i, j): c.loop(0, i, 0, j) for i, j in ports}
law = {ij: response(metric, A, *ij) for ij in c.sym}


def combine(*parts):
    row = defaultdict(Q)
    for a, f in parts:
        for key, value in f.items():
            row[key] += a*value
    return clean(row)


def dd(x, i, j):
    for u, v in product((-1, 1), repeat=2):
        yield c.add(c.add(x, i, -u), j, -v), A[i]*A[j]*u*v


def wave(f):
    out = defaultdict(Q)
    for (x, a, b), value in f.items():
        for i in range(4):
            for y, w in dd(x, i, i):
                out[y, a, b] -= metric[i]*value*w
    return clean(out)


def adj(f):
    # The algebraic correction A_f, not the step scales A.
    out = defaultdict(Q, f)
    for (x, a, b), value in f.items():
        if a == b:
            for i in range(4):
                out[x, i, i] -= Q(value, 2)
    return clean(out)


def N(T):
    # Relay numerator with (-1,1,1,1).
    out = defaultdict(Q)
    for (x, a, b), value in T.items():
        out[x, a, b] += value*metric[a]*metric[b]
        if a == b:
            for i in range(4):
                out[x, i, i] -= Q(value, 2)*metric[i]*metric[a]
    return clean(out)


def tidal(f):
    T = defaultdict(Q)
    for (x, a, b), value in f.items():
        for y, w in dd(x, 0, 0):
            T[y, a, b] += value*w
        for i, j in {(a, b), (b, a)}:
            for y, w in dd(x, 0, j):
                T[y, 0, i] -= value*w
            for y, w in dd(x, i, j):
                T[y, 0, 0] += value*w
    return clean(T)


def div(T):
    result = defaultdict(Q)
    for (x, i, j), value in T.items():
        for a, b in {(i, j), (j, i)}:
            for s in (-1, 1):
                result[c.add(x, a, -s), b] += A[a]*s*value
    return clean(result)


def tensor():
    for a, b in c.sym:
        h = {(c.parity(a, b), a, b): 1}
        D, E, W = apply(bare, h), apply(electric, h), apply(law, h)
        want = defaultdict(Q)
        for (x, i, j), v in W.items():
            if i*j:
                want[x, i, j] -= v
            if i == j:
                for k in space:
                    want[x, k, k] += Q(v, 2)
        assert combine((1, D), (1, E)) == clean(want)
    print("All ten metric columns give the tidal identity.")
    for a, b in ports:
        f = {(c.parity(a, b), a, b): 1}
        T, J, B = tidal(f), apply(bare, f), adj(f)
        assert not div(T) and not div(J)
        assert combine((1, T), (-1, J)) == apply(law, B)
        for i in space:
            for j in space:
                moment = sum(Q(x[i]*x[j], 4)*v for (x, r, s), v in T.items() if r == s == 0)
                assert moment == 2*int((i, j) in {(a, b), (b, a)})
        # L(h_T)=N(T), L(h_J)=N(J). Check the retarded contact identity
        # without choosing a gauge for the difference h_T-h_J.
        R = {key: val for key, val in N(J).items() if key[1]}
        C = combine((1, R), (-1, apply(electric, B)))
        assert combine((-1, apply(electric, N(T))), (-1, apply(bare, N(J)))) == wave(C)
        assert all(abs(x[0]) <= 2 for x, i, j in C)
        assert all(x[1:] == c.parity(a, b)[1:] for x, i, j in C if abs(x[0]) == 2)
        # Positive first lag. N(J)/4 supplies the spatial wave response.
        first = combine((Q(1, 4), apply(bare, N(J))))
        extra = {(c.add(x, 0, -2), i, j): v for (x, i, j), v in C.items() if x[0] == 2}
        assert extra == {key: 4*v for key, v in B.items() if key[1]}
        if (a, b) == (1, 1):
            assert list(v for (x, i, j), v in extra.items() if i == j == 1) == [2]
            row = defaultdict(Q)
            for (x, i, j), v in first.items():
                if i == j == 1:
                    row[x[2]//2] += v
            assert clean(row) == {k-2: Q(v, 8) for k, v in enumerate((1,-4,6,-4,1))}
        if (a, b) == (2, 3):
            assert sum(factor(i, j)*v for (x, i, j), v in extra.items() if i == 2 and j == 3) == 8
    print("Six source columns conserved. All nine second moments per column checked.")
    print("Source replacement, retarded contacts and first-lag coefficients passed.")
    print("11 first-lag axial kernel [1,-4,6,-4,1]/8. Tidal contact +2 at the centre.")


def pulse():
    # Axial Fourier polynomial in exp(i k), with contact removed.
    row = {k-2: Q(v, 8) for k, v in enumerate((1,-4,6,-4,1))}
    seq = [{}, row]
    for tick in range(2, 28):
        prev = seq[-1]
        # 2 C = 3/2 + (X+1/X)/4.
        seq.append(combine((Q(3, 2), prev), (-1, seq[-2]),
                           (Q(1, 4), {k+1: v for k, v in prev.items()}),
                           (Q(1, 4), {k-1: v for k, v in prev.items()})))
    count = 0
    for b in range(5):
        for shape in range(3):
            raw = {t: (1, 1+b-abs(t), 2*t+1)[shape] for t in range(-b, b+1)}
            weights = {t: Q(v, sum(raw.values())) for t, v in raw.items()}
            for n in range(2*b+2, 2*b+9):
                kernel = combine(*((a*d, seq[n+v-u]) for u, a in weights.items()
                                   for v, d in weights.items()))
                assert max(map(abs, kernel)) <= n+2*b+1
                moment = [sum(j**p*x for j, x in kernel.items()) for p in range(5)]
                assert moment == [0, 0, 0, 0, 3*n]
                count += 1
    # Equal sums are essential. A zero-sum pulse loses the fourth coefficient.
    zero = combine((2, seq[3]), (-1, seq[2]), (-1, seq[4]))
    assert zero and not sum(x*j**4 for j, x in zero.items())
    print(count, "matched pulse cases with fourth coefficient n/8. Zero-sum example loses it.")
    for b, n, expected in [(0, 2, 29), (1, 4, 27)]:
        R = 2*(2+b)+n
        lower = ceil(Q(128-2*R-2, 4))
        assert lower == expected and 128 > max(4*R, 4, 2*(n+2*b+1))
        print("Pulse half-width", b, "lag", n, "minimum radius", lower, "for side 128.")
    # Angular mean of (1-u^2)^2/2, u uniform on [-1,1].
    mean = (1-Q(2, 3)+Q(1, 5))/2
    assert mean/4 == Q(1, 15)
    print("Angular mean", mean, "Gaussian variance coefficient excluding pi^-2", mean/4)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    tensor()
    pulse()
