"""R138. Synthetic frequency kernels, finite probes and Gaussian integrals."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O so the checks are active.")


# Positive masses squared 16 and 391 at momentum 3 give frequencies 5, 20.
# This checks one value of the integrand, not a normalized plane-wave state.
p, w1, w2 = 3, 5, 20
assert w1*w1-p*p == 16 and w2*w2-p*p == 391
root = 10
assert root**2 == w1*w2
kernel = F(w2-w1, 2*root)
assert kernel == F(3, 4)
print("Coherent current correction kernel at p=3, b=1:", -kernel)


def pair(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b))


def d2(b):
    # Samples on an open line, extrapolated by zero. Require zero endpoints
    # so the second difference has no support outside the sampled interval.
    assert b[0] == b[-1] == 0
    extended = [0, *b, 0]
    return [a-2*m+c for a, m, c in zip(extended, extended[1:], extended[2:])]


def recover(delta):
    n = len(delta)
    assert sum(delta) == pair(delta, range(n)) == 0
    b = [sum(max(i-j, 0)*delta[j] for j in range(n)) for i in range(n)]
    assert d2(b) == delta
    return b


count = 0
n = 7
for inner in product(range(-2, 3), repeat=n-2):
    b = [0, *inner, 0]
    delta = d2(b)
    assert recover(delta) == b
    for j in range(1, n-1):
        f = [max(i-j, 0) for i in range(n)]
        assert pair(f, delta) == b[j]
    count += 1
print("Open chain, 7 sites, 5 independent curvature probes, profiles:", count)

x = list(range(-3, 4))
point = [0, 0, 0, 4, 0, 0, 0]
split = [0, 2, 0, 0, 0, 2, 0]
delta = [a-b for a, b in zip(split, point)]
assert sum(split) == sum(point) == 4 and pair(delta, x) == 0
assert pair(delta, [5-3*i for i in x]) == 0
response = pair(delta, [F(i*i, 2) for i in x])
assert response == sum(recover(delta)) == 8
print("Two nonnegative profiles, equal H and K, affine response 0, x^2/2:", response)


def interval(ms):
    return ((max(0, F(1, 2)-ms)**2-F(1, 4))/2,
            ((F(1, 2)+ms)**2-F(1, 4))/2)


def normalized(m, sigma, r, a):
    """2 times smeared energy divided by integral(w*phi^2), phi=exp(-a*x^2/2)."""
    xi = (r*r-F(1, 4))/2
    beta = a+F(1, 2)/sigma**2
    x2 = 1/(2*beta)
    # Use (phi^2)'' = (4 a^2 x^2 - 2 a) phi^2 directly.
    raw = m*m + a*a*x2 + 2*xi*(4*a*a*x2-2*a)
    lower = m*m-(r-F(1, 2))**2/sigma**2
    factored = lower+(r/sigma**2-beta)**2*x2
    assert raw == factored
    lo, hi = interval(m*sigma)
    assert (lo <= xi <= hi) == (lower >= 0)
    return raw


count = 0
for m, sigma, r, a in product((F(0), F(1, 4), F(2)), (F(1, 2), F(1), F(3)),
                              (F(i, 8) for i in range(17)), (F(1, 4), F(1), F(3))):
    normalized(m, sigma, r, a)
    count += 1
print("Gaussian integrals from direct derivatives and completed squares:", count)
# In principal axes the same identity adds one zero-mass term per axis.
widths = (F(1), F(2), F(3))
tr = sum(1/s**2 for s in widths)
r = F(3, 4)
m = F(1, 4)
trial = [(r-F(1, 2))/s**2 for s in widths]
result = m*m + sum(normalized(F(0), s, r, a) for s, a in zip(widths, trial))
assert result == m*m-(r-F(1, 2))**2*tr == F(-13, 576)
print("Three-axis Gaussian, widths 1, 2, 3, normalized test at xi=5/32:", result)
m = F(1, 4)
r = F(3, 4)
assert (r*r-F(1, 4))/2 == F(5, 32)
for sigma in (F(1), F(1, 2)):
    lo, hi = interval(m*sigma)
    a = (r-F(1, 2))/sigma**2
    cost = normalized(m, sigma, r, a)
    assert cost == (0 if sigma == 1 else F(-3, 16))
    print("m=1/4, sigma =", sigma, "xi interval", lo, "to", hi,
          "normalized test at xi=5/32:", cost)
assert interval(F(0)) == (0, 0)
print("All rational assertions passed. No measured data used.")
