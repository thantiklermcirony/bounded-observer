"""R378. Exact response calibration for a ring. No data or external packages."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial


SITES = range(4)
WORDS = list(product((1, -1), repeat=2))
M = 4
N = 140000
GAP = 40
EPS = F(1, 200)
DRIFT = F(4, 5)**GAP / 2


def mul(a, b):
    assert len(a[0]) == len(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    b = [list(row)+idt for row, idt in zip(a, eye(n))]
    for i in range(n):
        j = next(j for j in range(i, n) if b[j][i])
        b[i], b[j] = b[j], b[i]
        b[i] = [x/b[i][i] for x in b[i]]
        for j in range(n):
            if i != j:
                b[j] = [x-b[j][i]*y for x, y in zip(b[j], b[i])]
    ans = [r[n:] for r in b]
    assert mul(ans, a) == eye(n)
    return ans


def norm(a):
    return max(sum(abs(x) for x in row) for row in a)


def ideal(x, reader):
    return 1 if (x-reader) % 4 < 2 else -1


def channel(r, s):
    # Row = old site, column = new site, s is the reported sign.
    return [[F((9 if j == (i+1) % 4 else 1) *
               (9 if s == ideal(j, r) else 1), 100)
             if (i-j) % 2 else F(0) for j in SITES] for i in SITES]


def two_readings():
    # Sign pairs in order ++, +-, -+, --.
    return [mul(channel(0, a), channel(0, b)) for a, b in WORDS]


def reference():
    pair = two_readings()
    left = [mul([[F(1, 4)]*4], kernel)[0] for kernel in pair]
    right = [[sum(kernel[x]) for kernel in pair] for x in SITES]
    h = mul(left, right)
    assert sum(map(sum, h)) == 1
    return h


def vote_probability(start, mask, reverse=False):
    # Start right before the first mark in a 26-mark word.
    # A reversed channel reports the sign of its departure site.
    # This is exactly the transpose of the original sign kernel at trace.
    states = {(start, 0, 0): 1}
    for j in range(26):
        nxt = defaultdict(int)
        r = (mask+j) % 2
        for (x, prev, score), w in states.items():
            for d in (1, -1):
                y = (x+d) % 4
                for s in (1, -1):
                    site = x if reverse else y
                    step = 9 if d == (-1 if reverse else 1) else 1
                    err = 9 if s == ideal(site, r) else 1
                    # Current reader B ends an AB pair. A ends a BA pair.
                    add = (1 if r else -1)*prev*s
                    nxt[y, s, score+add] += w*step*err
        states = nxt
    assert sum(states.values()) == 100**26
    assert all(score != 0 for x, s, score in states)
    return F(sum(w for (x, s, score), w in states.items() if score > 0),
             100**26)


def lag_check(h):
    # Unknown starting site, exact active step matrix and alternating parity.
    p = [[F(9 if j == (i+1) % 4 else 1, 10) if (i-j) % 2 else F(0)
          for j in SITES] for i in SITES]
    p2 = mul(p, p)
    assert p2[0] == [F(18, 100), 0, F(82, 100), 0]
    lag = eye(M)
    for _ in range(GAP):
        lag = mul(lag, p)
    controls = two_readings()
    tables = []
    for x, row in enumerate(lag):
        par = [F(1, 2) if (i-x) % 2 == 0 else F(0) for i in SITES]
        assert sum(abs(a-b) for a, b in zip(row, par))/2 == DRIFT
        tables.append([[sum(mul([row], mul(c, d))[0]) for d in controls]
                       for c in controls])
    # Test all choices of one even and one odd round start.
    worst = max(abs((tables[e][i][j]+tables[o][i][j])/2 - h[i][j])
                for e, o, i, j in product((0, 2), (1, 3), SITES, SITES))
    assert worst <= DRIFT
    # The shorter design uses an independent random skip count.
    z = [16, 16, 25, 25]
    power = eye(M)
    mix = [[F(0)]*M for _ in SITES]
    for c in z:
        mix = [[a+F(c, 82)*b for a, b in zip(x, y)]
               for x, y in zip(mix, power)]
        power = mul(power, p)
    assert mix == [[F(1, 4)]*M for _ in SITES]
    print("Largest paired table drift %.12f, bound %.12f" % (worst, DRIFT))
    print("Independent skip law (16,16,25,25)/82: exact uniform sites.")


def certify(kappa, c, n, drift, exponent):
    # The corresponding record must pass the prescribed acceptance rule.
    denom = 1/kappa-M*(2*EPS+drift)
    assert denom > 0
    radius = 2*EPS/denom
    assert c-radius > F(1, 2)
    # Upper-bound the probability with exact rationals via a lower bound
    # on exp(exponent). Inputs below are positive.
    assert exponent > 0
    tail = F(2*(M*M+M))/sum(exponent**j/factorial(j) for j in range(41))
    assert tail < F(1, 20)
    print("N=%d, exponent %s, radius %.10f, probability floor %.10f"
          % (n, exponent, radius, c-radius))
    print("  Union failure < %.9f" % (float(tail)+1e-9))
    return tail


def check():
    h = reference()
    inv = inverse(h)
    kappa = norm(inv)
    assert kappa == F(31529, 2048)
    print("Reference H times 1000000, rows and columns ++,+-,-+,--")
    for row in h:
        assert all((x*10**6).denominator == 1 for x in row)
        print(" ", *(int(x*10**6) for x in row))
    print("Inverse maximum absolute row sum", kappa)
    c = vote_probability(0, 0)
    for x, mask in product(SITES, (0, 1)):
        assert vote_probability(x, mask) == c
        assert vote_probability(x, mask, True) == 1-c
    assert c > F(9913, 10000)
    print("26-mark positive vote %.12f for every site and mask" % c)
    print("Reversed word probability of a positive vote %.12f" % (1-c))
    # Four centered calibration rows from the positive copy plus the
    # genuine stationary mixed reference row require at least rank five.
    extended = [r+[F(0)] for r in h]+[[F(1, 4)]*4+[F(1, 2)-c]]
    inverse(extended)
    print("Doubled device: rank of extended response table = 5.")
    lag_check(h)
    assert (GAP+4+27) % 2 == 1 and N % 2 == 0
    print("Fixed word, %d marks, no random settings." % (N*(GAP+4+27)))
    tail = certify(kappa, c, N, DRIFT, 2*N*EPS**2)
    assert tail < F(36476, 10**6)
    n = 540000
    print("Separate randomized diagnostic and vote.")
    tail = certify(kappa, c, n, F(0), n*EPS**2/2)
    assert tail < F(4685, 10**5)
    print("Checks use exact fractions. Decimal displays only.")


if __name__ == "__main__":
    assert __debug__
    check()
