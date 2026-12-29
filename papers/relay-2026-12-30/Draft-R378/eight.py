"""Eight responses from palindromic blocks. Exact upper bounds, Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import factorial
from functools import lru_cache


N = 11000
RADIUS = F(107, 5000)
PENALTY = F(3, 125)
TILT = F(2, 25)
SCALE = 10**26
SITES = range(4)
DEN = 100**9
WORDS = list(product((1, -1), repeat=2))
MASK = (1, 0, 0, 0, 0, 0, 0, 1)


def mul(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols]
            for row in a]


def eye(d):
    return [[int(i == j) for j in range(d)] for i in range(d)]


def inverse(a):
    n = len(a)
    b = [list(row)+idt for row, idt in zip(a, eye(n))]
    for i in range(n):
        j = next(j for j in range(i, n) if b[j][i])
        b[i], b[j] = b[j], b[i]
        b[i] = [F(x, b[i][i]) for x in b[i]]
        for j in range(n):
            if i != j:
                b[j] = [x-b[j][i]*y for x, y in zip(b[j], b[i])]
    ans = [r[n:] for r in b]
    assert mul(ans, a) == eye(n)
    return ans


def norm(a):
    return max(sum(map(abs, row)) for row in a)


def raw(read=None, s=1):
    # One step of hidden motion and a reported sign with denominator 100.
    def rate(i, j):
        if (i-j) % 2 == 0:
            return 0
        step = 9 if j == (i+1) % 4 else 1
        if read is None:
            return 10*step
        correct = 1 if (j-read) % 4 < 2 else -1
        return step*(9 if correct == s else 1)
    return [[rate(i, j) for j in SITES] for i in SITES]


def plus(a, b):
    return [[x+y for x, y in zip(r, s)] for r, s in zip(a, b)]


def combine(seq):
    a = [[0]*4 for _ in SITES]
    for b in seq:
        a = plus(a, b)
    return a


def index(w):
    i = WORDS.index(w[2:4])
    j = WORDS.index(w[4:6])
    return i, j+4*int(w[6]*w[7] < 0)


def kernels():
    # Events are observed in chronological order. The reverse table is
    # a second statistic of exactly the same block, not new data.
    hist = [[[[[0]*4 for _ in SITES] for _ in range(8)]
             for _ in SITES] for _ in range(2)]
    for w in product((1, -1), repeat=8):
        k = eye(4)
        for m, s in zip(MASK, w):
            k = mul(k, raw(m, s))
        k = mul(k, raw())  # integrate the ignored ninth event
        for arr, rev in zip(hist, (w, w[::-1])):
            i, j = index(rev)
            arr[i][j] = plus(arr[i][j], k)
    p9 = eye(4)
    for _ in range(9):
        p9 = mul(p9, raw())
    for arr in hist:
        assert combine(k for row in arr for k in row) == p9
    assert all(sum(row) == DEN for row in p9)
    return hist, p9


def stationary(k):
    return F(sum(map(sum, k)), 4*DEN)


def reference(hist):
    a = F(4, 5)**3
    p = [[stationary(k) for k in row] for arr in hist for row in arr]
    h = [[row[j]+row[j+4] for j in SITES] for row in p[:4]]
    print("H times 1000000, pairs ++,+-,-+,--")
    for row in h:
        assert sum(row) == F(1, 4)
        assert all((x*10**6).denominator == 1 for x in row)
        print(" ", *(int(x*10**6) for x in row))
    for i, row in enumerate(p):
        sign = 1 if i < 4 else -1
        for j in SITES:
            assert row[j]+row[j+4] == h[i % 4][j]
            assert row[j]-row[j+4] == sign*a*h[i % 4][j]
    kappa = norm(inverse(h))
    assert kappa == F(31529, 2048)
    assert norm(inverse(p)) == kappa/a
    print("Stationary centered blocks verified: +", a, "and -", a)
    print("Ranks 4 and 8. Inverse row norms", kappa, "and", norm(inverse(p)))
    return p, a/kappa


def ceildiv(a, b):
    return -(-a//b)


@lru_cache(None)
def exp_up(x):
    # Taylor remainder <= 3*|x|^13 / 13! throughout [-1,1].
    assert abs(x) <= 1
    s = sum(x**j/factorial(j) for j in range(13))+3*abs(x)**13/factorial(13)
    assert s > 0
    return ceildiv(s.numerator*SCALE, s.denominator)


def mm(a, b):
    # Upper matrix product in units 1/SCALE, all entries nonnegative.
    return [[ceildiv(x, SCALE) for x in row] for row in mul(a, b)]


def pow_up(a, n):
    b = [[x*SCALE for x in r] for r in eye(4)]
    while n:
        if n % 2:
            b = mm(b, a)
        n //= 2
        if n:
            a = mm(a, a)
    return b


def tilted(row, p9, signs, threshold):
    pos = combine(k for k, sign in zip(row, signs) if sign > 0)
    neg = combine(k for k, sign in zip(row, signs) if sign < 0)
    em, e0, ep = [exp_up(TILT*(s+(PENALTY if s else 0)-threshold))
                  for s in (-1, 0, 1)]
    def entry(i, j):
        a, b = pos[i][j], neg[i][j]
        c = p9[i][j]-a-b
        assert min(a, b, c) >= 0
        return ceildiv(ep*a+em*b+e0*c, DEN)
    return [[entry(i, j) for j in SITES] for i in SITES]


def miss(hist, p9, reference):
    # Each of 8 empirical rows has 256 signed projections. No union
    # over fitting a free coefficient or selecting a stopping time.
    bound = worst = count = 0
    for orient, arr in enumerate(hist):
        for i, row in enumerate(arr):
            p = reference[4*orient+i]
            for signs in product((1, -1), repeat=8):
                threshold = sum(x*y for x, y in zip(p, signs))+RADIUS+PENALTY/4
                k = tilted(row, p9, signs, threshold)
                risk = max(map(sum, pow_up(k, N)))
                bound += risk
                worst = max(worst, risk)
                count += 1
    assert count == 2048
    print("Signed-row transfer checks", count)
    print("Largest upper numerator", worst, "denominator", SCALE)
    return F(bound, SCALE)


def check():
    assert MASK == MASK[::-1]
    assert all(plus(raw(r, 1), raw(r, -1)) == raw() for r in (0, 1))
    hist, p9 = kernels()
    ref, mu = reference(hist)
    assert mu > RADIUS
    print("Separation", mu, "radius", RADIUS, "penalty", PENALTY, "tilt", TILT)
    print("Blocks", N, "count through last retained event", 9*N-1)
    x = N*2*PENALTY*(mu-RADIUS-PENALTY/4)
    assert x > 0
    null = 1/sum(x**i/factorial(i) for i in range(50))
    print("Null exponent", x)
    print("False rejection upper rounded out to 1e-9:",
          ceildiv(null.numerator*10**9, null.denominator))
    alt = miss(hist, p9, ref)
    print("Miss upper numerator", int(alt*SCALE), "denominator", SCALE)
    print("False rejection and miss displays %.12g %.12g" % (null, alt))
    assert max(null, alt) < F(1, 20)
    print("All comparisons use rational/integer bounds. Decimal displays only.")


if __name__ == "__main__":
    assert __debug__
    check()
