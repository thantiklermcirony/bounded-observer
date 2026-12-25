"""R159. Finite exclusion of a three-band, range-one lattice.

Uses Python's standard library. Fractions carry all acceptance decisions.
The input ratios are synthetic. No file access, no estimates from hardware.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt


S = 10**18
P = 10**8
D = 13
PAIR = (1, 4, 9, 19, 22, 26, 35, 42, 47, 55, 57, 63)
GRID = sorted({0, 62, *PAIR, *(-k for k in PAIR)})
RATIO_ERROR = F(3, 10**6)
PHASE_ERROR = F(1, 10**9)


@lru_cache(None)
def cos_box(k):
    """Integer lower and upper bounds on S*cos(2*pi*k/128)."""
    k %= 128
    if k > 64:
        return cos_box(128-k)
    if k > 32:
        lo, hi = cos_box(64-k)
        return -hi, -lo
    if k == 32:
        return 0, 0
    if k == 0:
        return S, S
    a, b = cos_box(2*k)
    return isqrt((S+a)*S//2), isqrt((S+b)*S//2)+1


def cosine(k):
    a, b = cos_box(k)
    assert (b-a)*10**14 <= 2*S
    return F(a+b, 2*S)


def row(k):
    return ([F(1)] + [cosine(j*k) for j in range(1, 7)]
            + [cosine(32-j*k) for j in range(1, 7)])


def invariant(x):
    w = x*(x-1)
    return F(27, 4)*w*w/(w+1)**3


def report(k):
    """Root enclosures prove correct rounding at eight decimal places."""
    a, b, c = [isqrt((m*m+k*k)*S*S) for m in (1, 40, 93)]
    lo = F(c-a-1, b-a+1)
    hi = F(c-a+1, b-a-1)
    assert lo > 2 and round(lo*P) == round(hi*P)
    x = F(round(lo*P), P)
    assert x-RATIO_ERROR > 2
    return x


def inverse(a):
    n = len(a)
    b = [r[:] + [F(i == j) for j in range(n)] for i, r in enumerate(a)]
    for j in range(n):
        k = next(i for i in range(j, n) if b[i][j])
        b[j], b[k] = b[k], b[j]
        f = b[j][j]
        b[j] = [x/f for x in b[j]]
        for i in range(n):
            if i == j or not b[i][j]:
                continue
            f = b[i][j]
            b[i] = [v-f*w for v, w in zip(b[i], b[j])]
    return [r[n:] for r in b]


def mm(a, b):
    assert all(len(r) == len(b) for r in a)
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(r, c)) for c in cols] for r in a]


def norm(a):
    return max(sum(abs(t) for t in r) for r in a)


def show(x):
    q = x*P
    assert q.denominator == 1
    return '%d.%08d' % divmod(int(q), P)


def main():
    if not __debug__:
        raise RuntimeError('Keep Python assertions enabled.')
    assert len(GRID) == 2*D
    print('Synthetic three-level ratio. Masses 1, 40, 93.')
    print('Nominal phase 2*pi*k/128. One row for each signed index.')
    print('k      ratio')
    for k in sorted(set(map(abs, GRID))):
        print('%-6s %s' % (('+-' if k in PAIR else '')+str(k), show(report(k))))

    v = [row(k) for k in GRID]
    x = [report(k) for k in GRID]
    y = [invariant(t) for t in x]
    # Invariant decreases on x>2. Bound both endpoints separately.
    dy = max(abs(invariant(t+s*RATIO_ERROR)-b)
             for t, b in zip(x, y) for s in (-1, 1))
    assert dy < F(11, 10**7)
    a0 = [r + [z*b for z in r] for r, b in zip(v, y)]
    inv = inverse(a0)
    assert mm(a0, inv) == [[int(i == j) for j in range(2*D)]
                           for i in range(2*D)]
    k0 = mm(v, inv[D:])
    assert norm(inv) < 301000
    assert norm(k0) < 630000
    print('Exact rational inverse verified.')
    print('Infinity norms of inverse and projected inverse below 301000 and 630000.')
    eta = F(1, 10**14) + 6*PHASE_ERROR
    bound = 2*D*eta*301000 + F(11, 10**7)*630000
    assert bound < F(3, 4)
    print('Ratio half-width 0.000003 per reading. Phase half-width 0.000000001 rad.')
    print('Perturbation bound', str(bound), '< 3/4.')
    print('PASS. Every matrix in the stated measurement boxes is nonsingular.')
    print('Excludes the three-band, range-one model under the stated assumptions.')


if __name__ == '__main__':
    main()
