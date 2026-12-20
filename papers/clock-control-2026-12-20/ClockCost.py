"""ClockCost.md. Integer and rational bounds, Python 3.9+, standard library.

No optimization, network access or dependence on a numerical integrator.
The exact checks concern the constants. The operator proof is in the paper.
"""
from fractions import Fraction as Q
from math import comb, factorial, isqrt

if not __debug__:
    raise SystemExit("Enable Python assertions.")

K = 32                       # controlled momentum moment
W = 16000                    # inverse width of the extra uniform averages
N = 30                       # number of extra averages
DELTA = Q(1, 1000)           # initial packet half-width
STEP = Q(1, 100)             # clock shift for slope measurement
L = 6
M = 2_000_000                # carrier momentum
G, H, J = 10300, 915, 116000


def root_above(q):
    scale = 10**24
    return Q(1 + isqrt(scale**2 * q.numerator // q.denominator), scale)


def spatial(n):
    # Integral k^n sinc(k/120)^12 dk / (960 pi), n positive even.
    a = 11 - n
    deriv = Q(sum((-1)**j * comb(12, j) * (6-j)**a
                  for j in range(7)), factorial(a))
    return Q((-1)**(n//2) * 60**(n+1), 960) * deriv


def momentum():
    l2, h2, j2 = map(spatial, [2, 4, 6])
    assert (l2, h2, j2) == (Q(4045, 48), 837000, 13413600000)
    assert H**2 > h2 and J**2 > j2 and G**4 > h2 * j2
    assert K <= N + 2
    # A product of at most K insertions on vacuum.
    assert 6**2 >= K
    C = Q(12 * G + 2027)
    assert C >= 12 * G + 24 * l2 + Q(7, 2)
    # D bounds the integral norm. For sup norm an unused narrow box costs W.
    D = [2**min(i, 4) * (2*W)**max(i-4, 0) for i in range(K+1)]
    beta = [0] + [
        C * D[i] + h2 * sum(comb(i, j) * D[j] * D[i-j] * (W if min(j, i-j) >= 4 else 1)
                              for j in range(1, i)) for i in range(1, K+1)
    ]
    # Complete exponential Bell polynomials by the block containing index 1.
    U = [Q(1)]
    for i in range(1, K+1):
        U.append(sum(comb(i-1, j-1) * beta[j] * U[i-j] for j in range(1, i+1)))
    d = 50286
    assert K * Q(22, 7) / (2 * DELTA) < d
    A = sum(comb(K, i)*d**(K-i)*U[i] for i in range(K+1))
    tail = A / M**(K-1)
    e = 4*L*tail
    B = G + 4*H*L*J
    p = d + 2*L*(B + 2*h2)
    eps = 2*p*e + 4*tail
    end = 2*(B+h2)*e
    assert tail < Q(11, 10**21) and e < Q(26, 10**20)
    assert eps < Q(16, 10**9) and end < Q(14, 10**10)
    assert M + h2 + 2*tail < 2_840_000
    print("Spatial squared norms (powers -3/2, -1/2, 1/2):", l2, h2, j2)
    print("One-clock derivative bound below 302000^32:", A < 302000**K)
    assert A < 302000**K
    print(f"Negative tail {float(tail):.8g}, state error {float(e):.8g}")
    print(f"Work error vs translating packet {float(eps):.8g}, residual {float(end):.8g}")
    return e, eps, end


def derivatives():
    # The radial response polynomial from Pair, shifted to the midpoint.
    a = [Q(151, 315), 0, -Q(1, 3), 0, Q(1, 9), 0, -Q(1, 36), Q(1, 144)]

    def diff(v):
        return [i*c for i, c in enumerate(v) if i]
    u = [(3*x - Q(3, 2)*y + Q(1, 4)*z)/2
         for x, y, z in zip(a, diff(a)+[0], diff(diff(a))+[0, 0])]
    v = [sum(u[i]*comb(i, j)*Q(1, 2)**(i-j)
             for i in range(j, 8)) for j in range(8)]
    assert v == [Q(3443,4480), -Q(31,2048), -Q(29,48), Q(35,1536),
                 Q(7,32), -Q(7,384), -Q(1,24), Q(1,96)]
    assert Q(1,10) + STEP + 2*DELTA + Q(N,W) < Q(3,25)
    for cap in (Q(17,100), Q(13,10)):
        v = diff(v)
        assert sum(abs(c)*Q(3,25)**i for i,c in enumerate(v)) < cap
    assert Q(13,10) + 2*Q(17,100)**2 < Q(136,100)


def comparison(e, eps, end):
    eta = Q(N, 6*W**2)
    gamma = 4 * DELTA**2 / (K*9)
    jitter = gamma + eta
    angle = Q(136,100)*jitter
    visibility = Q(986,1000)
    score = 2 * Q(1414,1000) * (visibility*(Q(998,1000)-angle) - 2*e)
    assert score > Q(278,100)
    solo = Q(7,192)*root_above(eta)
    cross = Q(105,32*48)*jitter
    work = solo + cross + eps
    field = 2*work + end
    assert work < Q(52,10**7) and field < Q(11,10**6)
    contrast = Q(923,30720) - 2*(cross+eps)
    assert contrast > Q(3,100)
    # arcsin x <= x/sqrt(1-x^2)
    ratio = angle + 2*e/visibility
    factor = Q(1001,1000)
    assert ratio < 1 and factor**2 * (1-ratio**2) > 1
    phase_slope = factor*ratio / STEP
    difference = Q(105,32*24)*STEP**2/3
    mismatch = 2*(cross+eps) + phase_slope + difference
    assert mismatch < Q(93,10**7)
    print(f"Timing variance bound {float(jitter):.8g}, score floor {float(score):.8f}")
    print(f"Work vs original {float(work):.8g}, field vs original {float(field):.8g}")
    print(f"Parity withdrawal floor {float(contrast):.8g}, slope mismatch {float(mismatch):.8g}")
    # Conditional compactness diagnostic, radius T/20 when c=1.
    assert 40 * 2_840_000 < 114_000_000
    print("Clock budget per lab below 2,840,000 hbar/T, with conservative energy offset.")


if __name__ == "__main__":
    derivatives()
    comparison(*momentum())
