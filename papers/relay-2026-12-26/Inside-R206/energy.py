"""R206: deterministic synthetic tests of one-use Fock phase discrimination.

All particle counts exclude the apparatus. Sharp rapidity centers model the
narrow-packet limit. These checks do not simulate local field operations.
"""
from cmath import exp
from itertools import combinations
from math import (acosh, asinh, atan, ceil, cos, cosh, fsum, hypot, pi, sin, sinh,
                  sqrt, tan)
from random import Random

rng = Random(206)
critical = sqrt(pi / 8)
half = pi / 2


def close(x, y, tol=1e-11):
    assert abs(x - y) <= tol * max(1.0, abs(x), abs(y)), (x, y)


def le(x, y, tol=1e-11):
    assert x <= y + tol * max(1.0, abs(x), abs(y)), (x, y)


def parameters(lam):
    """Squared distance, support point s and occupied probability q."""
    assert lam >= 0
    if lam >= critical:
        return 1.0, half, 0.5
    lo, hi = 4 * lam**2, half
    for _ in range(65):
        s = (lo + hi) / 2
        q = lam / sqrt(s)
        if 4 * s * cos(s) * (1 - q) > (1 - 2 * q) * sin(s):
            lo = s
        else:
            hi = s
    s = (lo + hi) / 2
    q = lam / sqrt(s)
    close(4 * s * cos(s) * (1 - q), (1 - 2 * q) * sin(s))
    return 4 * q * (1 - q) * sin(s)**2, s, q


_, s0, _ = parameters(0)
C = 4 * sin(s0)**2 / sqrt(s0)
close(tan(s0), 4 * s0)
print('Stationary point %.10f, small-budget constant %.10f' % (s0, C))
print('Perfect discrimination threshold sqrt(pi/8) = %.10f' % critical)

# Stable form of the supporting functional. At the top endpoint the limiting
# slope ratio is 1/pi, even though the optimal complex overlap vanishes.
tests = 0
for i in range(65):
    lam = critical * i / 64
    d2, s, q = parameters(lam)
    x = q * sin(s)**2 / (2 * s * (1 - q) + q * sin(s) * cos(s))
    a = (1 - 2 * q) + 2 * q * cos(s)**2
    b = q * sin(2 * s)
    close(a * x, b)
    close(d2 + a*a + b*b, 1)
    close(q * sqrt(s), lam)
    le(d2, C * lam)
    if i == 64:
        close(x, 1 / pi)
    slope = (sin(s)**2 - x * sin(s) * cos(s)) / sqrt(s)
    close(2 * s * (sin(2 * s) - x * cos(2 * s)), slope * sqrt(s))
    points = [j * pi / 1024 for j in range(4097)]
    points += [s, s0, 1e-18, 1e-10, s - 1e-8, s + 1e-8, 1000.0]
    for u in points:
        le(sin(u)**2 - x * sin(u) * cos(u), slope * sqrt(u))
        le(4 * sin(u)**2, C * sqrt(u))
        # Here t = 2u. Use sin(u)^2 rather than (1-cos(t))/2.
        le(sin(u)**2 - sin(2 * u) / (2 * pi), sqrt(2 * u / pi))
        tests += 1
print('Supporting-line and scalar inequalities:', tests, 'settings.')


def config(v, A):
    """Unwrapped relative phase, complex phase product and scaled energy."""
    h = fsum(cosh(t) for t in v)
    gaps = [abs(t-u) for t, u in combinations(v, 2)]
    # Avoid cancellation in H^2-P^2 by checking the rearranged identity.
    inv = len(v) + 2 * fsum(cosh(r) for r in gaps)
    close(h*h, inv + fsum(sinh(t) for t in v)**2)
    terms = [sinh(r) / A for r in gaps]
    t = 4 * fsum(atan(z) for z in terms)
    phase = 1 + 0j
    for z in terms:
        phase *= ((z - 1j) / (z + 1j))**2
    close(phase, exp(1j*t))
    le(t, 4 * fsum(terms))
    le(4 * fsum(terms), 2 * inv / A)
    le(t, 2 * (h/sqrt(A))**2)
    return t, phase, h / sqrt(A)


def distinguish(weights, branches):
    # This variance formula remains accurate for almost identical phases.
    close(fsum(weights), 1)
    d2 = fsum(4 * weights[i] * weights[j] *
              sin((branches[i][0] - branches[j][0]) / 2)**2
              for i, j in combinations(range(len(weights)), 2))
    norm2 = fsum(4 * w * sin(t/2)**2 for w, (t, _, _) in zip(weights, branches))
    real = fsum(w*z.real for w, (_, z, _) in zip(weights, branches))
    imag = fsum(w*z.imag for w, (_, z, _) in zip(weights, branches))
    close(d2 + real**2 + imag**2, 1)
    mean = fsum(w*h for w, (_, _, h) in zip(weights, branches))
    hard = max(h for _, _, h in branches)
    le(d2, norm2)
    le(norm2, C * mean)
    le(d2, parameters(mean)[0])
    le(d2, sin(min(hard**2, half))**2)
    return d2, mean, hard


nontrivial_mean = nontrivial_hard = 0
for j in range(1000):
    packets = [[rng.uniform(-3, 3) for _ in range(rng.randint(1, 12))]
               for _ in range(rng.randint(2, 8))]
    high = max(fsum(cosh(u) for u in row) for row in packets)
    A = max(2.0, (high / 10**rng.uniform(-1.8, 1.3))**2)
    branches = [config(v, A) for v in [[]] + packets]
    raw = [10**rng.uniform(-2, 2) for _ in branches]
    d2, mean, hard = distinguish([w/fsum(raw) for w in raw], branches)
    nontrivial_mean += mean < critical
    nontrivial_hard += hard < sqrt(half)
print('1000 random Fock distributions, including %d below the mean threshold' %
      nontrivial_mean, 'and %d below the hard threshold.' % nontrivial_hard)


vac = (0., 1 + 0j, 0.)


def cluster(A, s):
    """Two clusters of n particles each, at rapidities +/-u."""
    n = ceil(A**0.25)
    c = sqrt(s*A) / (2*n)
    assert c >= 1
    # Only the n^2 opposite-cluster pairs contribute at these centers.
    t = 4*n*n * atan(s / (2*n*n) * sqrt(1 - 1/c**2))
    u = acosh(c)
    close(t, 4*n*n * atan(sinh(2*u)/A))
    close(2*n*cosh(u)/sqrt(A), sqrt(s))
    le(t, 2*s)
    if n <= 10:
        close(config([u]*n + [-u]*n, A)[0], t)
    return t, exp(1j*t), sqrt(s)


def bracket(A):
    """Interpolate two centers around pi to give zero total overlap."""
    n = ceil(A**0.25)
    delta = A**(-0.125)
    pair = []
    for target in (pi - delta, pi + delta):
        u = asinh(A * tan(target/(4*n*n))) / 2
        t = 4*n*n * atan(sinh(2*u) / A)
        close(t, target)
        pair.append((t, exp(1j*t), 2*n*cosh(u)/sqrt(A)))
    z, y = pair[0][1], pair[1][1]
    assert z.imag > 0 > y.imag and max(z.real, y.real) < 0
    w = -y.imag / (z.imag - y.imag)
    r = w*z.real + (1-w)*y.real
    q = 1 / (1-r)
    weights = [1-q, q*w, q*(1-w)]
    assert min(weights) > 0
    close((1-q) + q*r, 0)
    close(q*(w*z.imag + (1-w)*y.imag), 0)
    d2, mean, hard = distinguish(weights, [vac] + pair)
    close(d2, 1)
    le(critical, mean)
    le(sqrt(half), hard)
    return mean, hard


print('Fixed mean E/m=1 and three-center zero-overlap costs in units m*sqrt(A)')
print(' A       D^2*sqrt(A)/C      mean cost       hard cost')
last_ratio, last_mean, last_hard = 0, 2, 2
for A in (1e4, 1e8, 1e12, 1e16, 1e20, 1e24):
    q = 1/sqrt(A*s0)
    d2, mean, _ = distinguish([1-q, q], [vac, cluster(A, s0)])
    close(mean * sqrt(A), 1)
    ratio = d2 * sqrt(A) / C
    le(ratio, 1)
    mean_cost, hard_cost = bracket(A)
    assert ratio > last_ratio and mean_cost < last_mean and hard_cost < last_hard
    last_ratio, last_mean, last_hard = ratio, mean_cost, hard_cost
    print('%5.0e    %.13f    %.10f    %.10f' % (A, ratio, mean_cost, hard_cost))
close(last_ratio, 1)
close(last_mean, critical, 1e-6)
close(last_hard, sqrt(half), 3e-4)

A = 1e24
print('Budget lambda and limiting D, checked against cluster centers at A=1e24')
print(' lambda       mean D        hard D')
for lam in (0.01, 0.1, 0.25, 0.4, 0.55, 0.625, critical, 0.75, 1, sqrt(half), 1.4):
    optimum, s, q = parameters(lam)
    d2, mean, _ = distinguish([1-q, q], [vac, cluster(A, s)])
    le(mean, lam)
    close(d2, optimum, 1e-10)
    s_hard = min(lam**2, half)
    d2, _, hard = distinguish([0.5, 0.5], [vac, cluster(A, s_hard)])
    le(hard, lam)
    close(sqrt(d2) / sin(s_hard), 1, 1e-7)
    print('%10.8f   %.8f    %.8f' % (lam, sqrt(optimum), sin(s_hard)))
print('All checks passed. Cluster centers represent limits of narrow packets.')
