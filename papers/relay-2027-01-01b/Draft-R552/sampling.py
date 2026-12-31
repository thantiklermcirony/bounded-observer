"""R552. Python 3.11, standard library, deterministic rational checks."""

from fractions import Fraction as F
from itertools import combinations
from math import comb, lcm
from random import Random


def rows(m):
    return ((2, F(m-2, m-1)), (2, F(1)), (m-1, F(1)))


def quadratic(table, weights):
    return sum(x*y*table[i][j] for i, x in enumerate(weights)
               for j, y in enumerate(weights))


def summarize(dmat, kmat):
    m = len(dmat)
    d = sum(map(sum, dmat))/m**2
    s = (m*d-1)/(m-1)
    y = sum(map(sum, kmat))/m**2
    return d, s, y


def responses(dmat, kmat, length, mu):
    """Compute the actual probabilities from the two Gram matrices."""
    m = len(dmat)
    jmat = [[x-y for x, y in zip(r, t)] for r, t in zip(dmat, kmat)]
    for b, mat in ((1, kmat), (-1, jmat)):
        for idx in combinations(range(m), length):
            marginal = sum(mat[i][i] for i in idx)/length
            plus = sum(mat[i][j] for i in idx for j in idx)/length**2
            assert 0 <= plus <= marginal
            weight = mu / comb(m, length)
            yield 1, F(1), b, weight*plus
            yield 1, F(-1, length-1), b, weight*(marginal-plus)
        if mu != 1:
            for i in range(m):
                yield 0, F(0), b, (1-mu)*mat[i][i]/m


def moments(dmat, kmat, length, mu):
    d, s, y = summarize(dmat, kmat)
    m = len(dmat)
    c = F(m-1, m) / mu
    v = (1-s)*(1+(length-1)*s)/(length-1)
    cap = d*d + mu*c*c*v
    results = [F(0)]*6
    for h, x, b, prob in responses(dmat, kmat, length, mu):
        u = F(1, m) + c*h*x
        w = d + c*h*(x-s)
        z = (d+b*w)/2
        for j, value in enumerate((1, u, u*int(b == 1), w*w, z, z*z)):
            results[j] += prob*value
    assert results[:5] == [1, d, y, cap, y]
    assert results[5]-y*y == cap/4-(y-d/2)**2
    return cap


def symmetry(m, s, diag, off):
    def matrix(a, b):
        return [[a if i == j else b for i in range(m)] for j in range(m)]
    return matrix(F(1), s), matrix(diag, off)


def checks():
    rng = Random(552)
    tested = fisher = 0
    for m in range(3, 11):
        for _ in range(10):
            # Real unit data vectors of 8 signs divided by sqrt(8).
            # The report projects onto the first three coordinates.
            words = [rng.choices((-1, 1), k=8) for _ in range(m)]
            def gram(k):
                return [[F(sum(a*b for a, b in zip(u[:k], v[:k])), 8)
                         for v in words] for u in words]
            for length, mu in rows(m):
                moments(gram(8), gram(3), length, mu)
                tested += 1
        normalized = []
        for s in (F(0), F(4, 5), F(-1, 2*m)):
            for length, mu in rows(m):
                d = (1+(m-1)*s)/m
                v = (1-s)*(1+(length-1)*s)/(length-1)
                c = F(m-1, m)/mu
                cap = d*d+mu*c*c*v
                eps = F(1, 1000)
                off = d*s+c*v
                base = symmetry(m, s, F(1, 2), s/2)
                alt = symmetry(m, s, F(1, 2)+eps*d, s/2+eps*off)
                p = list(responses(*base, length, mu))
                t = list(responses(*alt, length, mu))
                info = F(0)
                for (h, x, b, p0), (_, _, _, p1) in zip(p, t):
                    deriv = (p1-p0)/eps
                    assert deriv == 2*b*(d+c*h*(x-s))*p0
                    info += deriv**2 / p0
                assert info == 4*cap
                assert summarize(*alt)[2] == d/2+eps*cap
                assert moments(*alt, length, mu) == cap
                fisher += 1
                if not s:
                    normalized.append(cap/(4*d*d))
        if m in (3, 8):
            print("m", m, "normalized variance times N", *normalized)
    print("General moment checks", tested, "symmetric information checks", fisher)


def pair_audit():
    k = [[F(a, 5) for a in row] for row in ((4, 2, 2), (2, 1, 1), (2, 1, 1))]
    d = [[F(1) if i == j else F(4, 5) for i in range(3)] for j in range(3)]
    j = [[x-y for x, y in zip(a, b)] for a, b in zip(d, k)]
    assert quadratic(j, (-4, 1, 1)) == F(-2, 5)
    for table in (k, j, d):
        for a, b in combinations(range(3), 2):
            assert min(table[a][a], table[b][b]) >= 0
            assert table[a][a]*table[b][b] >= table[a][b]**2
    h12 = quadratic(j, (0, 1, -1))/4
    h01 = quadratic(j, (-2, 1, 0))/10
    h02 = quadratic(j, (-2, 0, 1))/10
    assert h12 == F(1, 10) and h01 == h02 == 0
    assert 5*(h01+h02)-h12 == quadratic(j, (-4, 1, 1))/4
    print("Alternative hits 12, 01, 02", h12, h01, h02)


def threshold(n, target, positive, negative=F(0)):
    # Probability of no adverse hits and at least target favourable hits.
    den = lcm(positive.denominator, negative.denominator)
    a, b = int(positive*den), int(negative*den)
    below = sum(comb(n, j)*a**j*(den-a-b)**(n-j) for j in range(target))
    return F((den-b)**n - below, den**n)


def decisions():
    for n, target, pi, hit, factor in ((800, 17, F(1, 3), F(1, 10), F(6, 5)),
                                       (1600, 12, F(1, 4), F(1, 20), F(13, 10))):
        assert pi*(factor-1)*10 == 1-pi
        upper = factor**(-target)
        power = threshold(n, target, pi*hit)
        print(f"N={n}    target={target}    size <= {float(upper):.10f}    power {float(power):.10f}")
        if n == 800:
            assert upper < F("0.04508") and power > F("0.98287")
            err = F(1, 10000)
            worst = upper*(1+11*err/15)**n
            conservative = threshold(n, target, pi*(hit-err), (1-pi)*err)
            print(f"Allowance 0.0001    size <= {float(worst):.10f}    power >= {float(conservative):.10f}")
            assert worst < F("0.04780") and conservative > F("0.93163")
        else:
            assert upper < F("0.04293") and power > F("0.97920")


if __name__ == "__main__":
    checks()
    pair_audit()
    decisions()
