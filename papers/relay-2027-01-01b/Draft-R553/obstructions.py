"""Exact examples for Obstructions.md. Standard Python 3.10+ only."""
from fractions import Fraction as F
from functools import cache
from itertools import product


def first_example(h, alpha, m):
    def score(j):
        return alpha if j >= 2*h and j % 2 == 0 else F(1)

    assert all(score(2*j) == score(j)**2 for j in range(h))
    assert score(2*h) != score(h)**2
    supports = []
    location = 0
    for size in [h]*m + [h+1]*m:
        supports.append(((1 << size)-1) << location)
        location += size
    u, w = supports[:m], supports[m:]

    def cross(xs, ys):
        return sum(score((x ^ y).bit_count()) for x in xs for y in ys) / m**2

    same = alpha+(1-alpha)/m
    assert cross(u, u) == cross(w, w) == same
    assert cross(u, w) == 1
    print("positive example", "h", h, "m", m, "ratio", 1+1/same, "limit", 1+1/alpha)


for count in (2, 8, 32):
    first_example(3, F(99, 100), count)


# C_4, Gaussian integer arithmetic. Bags count g, g^2 and g^3, in order.
d, L, eps = 1024, 4, F(1, 10**6)
delta = F(2*L, d)
ceiling = 2/(1-delta)
assert ceiling == F(256, 127)


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def echo(x):
    return x[::-1]


@cache
def genuine(x):
    p, q, r = x
    # t_1=(d-1+i)/d, t_2=(d-2)/d, t_3=conjugate(t_1)
    u, v = 1, 0
    for _ in range(abs(p-r)):
        u, v = (d-1)*u-v, u+(d-1)*v
    numerator = u * ((d-1)**2+1)**min(p, r) * (d-2)**q
    return F(numerator, d**sum(x))


def score(x):
    u = genuine(x)
    return u if sum(x) <= L else (1-eps)*u+eps


def disjoint(x, y):
    return (score(add(x, y))+score(add(x, echo(y))))/2


def variance(x):
    return disjoint(x, x)-score(x)**2


def correction(x):
    return (1-score(add(x, echo(x))))/2


def check_packet(x):
    u, j = genuine(x), sum(x)
    assert score(echo(x)) == score(x)
    assert abs(score(x)-((1-eps)*u+eps)) <= eps*delta
    if 2*j <= L:
        expected = 0
    elif j <= L:
        expected = eps*(1-u**2)
    else:
        expected = eps*(1-eps)*(1-u)**2
    assert variance(x) == expected
    assert 0 <= variance(x) <= 4*eps
    assert score(x) >= 0 or variance(x) > 0


packets = [x for x in product(range(9), repeat=3) if sum(x) <= 8]
for bag in packets:
    check_packet(bag)
P, Y = (2*d, 0, 0), (0, 1, 0)
check_packet(P)
assert score(P) < F(-1, 20)
print("C_4", "d", d, "L", L, "epsilon", eps, "ceiling at most", ceiling)
print("checked", len(packets), "bags through size 8 and one bag of size", sum(P))
print("r(P)", format(float(score(P)), ".10f"), "V(P)", format(float(variance(P)), ".10g"))

# Evaluate the actual mean within/between scores by counting the coincident
# diagonal placements. Each orientation has m of the 2m disjoint supports.
def same(x, m):
    return (m*score(add(x, x))+(m-1)*score(add(x, echo(x)))+1)/(2*m)


D = disjoint(P, Y)-score(P)*score(Y)
assert D == eps*(1-score(Y)) > 0 and variance(Y) == 0
c = variance(P)/D
idle = c*score(Y)-score(P)
assert c > 0 and idle > 0
threshold = (correction(P)+c*c*correction(Y))/variance(P)
m = threshold.numerator//threshold.denominator + 1


def check_gain(m, should_exceed_two):
    uu = same(P, m)+2*idle*score(P)+idle**2
    ww = c*c*same(Y, m)
    uw = c*(disjoint(P, Y)+idle*score(Y))
    gain = 1+2*uw/(uu+ww)
    assert uu > 0 and ww > 0
    assert uu+ww-2*uw == -variance(P)+(correction(P)+c*c*correction(Y))/m
    assert (gain > 2) == should_exceed_two and gain <= ceiling
    return gain


check_gain(m-1, False)
check_gain(m, True)
print("first m with gain above 2 for these weights", m)
print("gain minus 2 at twice that m", format(float(check_gain(2*m, True)-2), ".10g"))

# General cyclic example, using pi^2 < 10 in the written estimate.
M = 2048
upper = -1+F(10*(d+1), M*d)+2*eps
assert upper < F(-995, 1000)
print("C_2048", "packet size", M*d//2, "r(P) bounded above by", upper)
