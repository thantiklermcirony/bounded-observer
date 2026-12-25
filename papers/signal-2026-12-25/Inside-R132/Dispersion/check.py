"""R132. Anonymous clock bands. Python 3.10+, no measured data."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt, log2, comb, sin, pi, sqrt, exp, log, hypot


W, X = 2**20, 4096
P, L = W**4, 9*W
S = P*L
Dmin = S//8
M = 8*X*S
a, b = (1-Q(1, 320))*(1-Q(1, 10**6)), 1+Q(1, 320)
eta, loss = Q(1, 10**4), Q(1, 2000)
assert 2*Dmin >= 131072 and S*(7*X+1) < M
assert Q(12, X-1)+Q(2, Dmin) < Q(1, 320)
assert Q(16, (3*X-1)**2) < Q(1, 10**6)
assert 2*eta/(4*(1-eta)) < Q(1, 9000)
assert comb(5, 3)*Q(1, 30)**3+Q(1, 9000) < loss
bad_launch = 16/(a*Dmin*eta**2)
assert bad_launch < Q(2, 10**21)
m = (M-1).bit_length()
J = 64*X
print("Conditional cell, one channel, W =", W)
print("S =", S, "  M =", M)
print("mode index bits =", m, "  quadratic sign seed bits =", 1+m+comb(m, 2))
print("DFT bins =", J, "  largest harmonic =", 5*(J-1))
print("single random launch failure upper bound %.7g" % float(bad_launch))


def bracket_atan(n, t=64):
    z = Q(1, n)
    assert t % 2 == 0
    lo = sum((-1)**k*z**(2*k+1)/(2*k+1) for k in range(t))
    return lo, lo+z**(2*t+1)/(2*t+1)


a0, a1 = bracket_atan(5)
b0, b1 = bracket_atan(239)
pi0, pi1 = 16*a0-4*b1, 16*a1-4*b0
assert 3 < pi0 < pi1 < 4


def ein(t):
    def floor(p):
        u = 8*S**2*t/(p*p)
        return isqrt(u.numerator//u.denominator)
    assert floor(pi0) == floor(pi1)
    return floor(pi1)


def log_count(t):
    # floor(S log t) with t in [1,infinity). atanh argument <= 1/3.
    def bracket_log(x, n=72):
        z = (x-1)/(x+1)
        assert 0 <= z <= Q(1, 3)
        u = sum(2*z**(2*k+1)/(2*k+1) for k in range(n))
        return u, u+2*z**(2*n+1)/((2*n+1)*(1-z*z))
    j = t.bit_length()-1
    h0, h1 = bracket_log(Q(2))
    y0, y1 = bracket_log(Q(t, 2**j))
    assert S*(j*h0+y0)//1 == S*(j*h1+y1)//1
    return S*(j*h0+y0)//1


def prob(o):
    return o/(1+o)


rlo, rhi = Q(1414213, 10**6), Q(1414214, 10**6)
assert rlo**2 < 2 < rhi**2
assert prob(a*rlo/b) > Q(58, 100) and prob(b/a) < Q(51, 100)
for name, count, lo, hi in (("Einstein", ein, rlo, rhi),
                            ("log", log_count, Q(1), Q(1))):
    left, right = prob(a*lo/b), prob(b*hi/a)
    print("%s ideal trace bracket [%.9f, %.9f] (rounded)" %
          (name, float(left), float(right)))
    for g, shift in product((0, 1, 2, 4), (-1, 0, 1)):
        n0, n1, n2 = (count(k+g) for k in (X, 2*X+shift, 4*X))
        p = Q(n2-n1, n2-n0)
        assert left <= p <= right
        if g == 1 and shift == 0:
            print("  flat g=1 exact lower, upper counts", n1-n0, n2-n1)
            print("  high fraction %.10f" % float(p))
            if name == "Einstein":
                p0 = p


def tail(n, radius):
    # Rational upper bound on 2 exp(-2 n radius^2).
    x = 2*n*radius**2
    term = accum = Q(1)
    for i in range(1, 80):
        term = term*x/i
        accum += term
    return 2/accum+bad_launch


cut, nshort, rad = Q(545, 1000), 8192, Q(3, 100)
assert Q(51, 100)+loss+rad < cut < Q(58, 100)-loss-rad
assert tail(nshort, rad) < Q(8, 10**7)
print("8192 trials, cut 0.545, total error bound %.7g" % float(tail(nshort, rad)))
n, rad = 2**18, Q(1, 256)
k = round(n*p0)
pmin, pmax = Q(k, n)-rad-loss, Q(k, n)+rad+loss
tmin, tmax = a/b*pmin/(1-pmin), b/a*pmax/(1-pmax)
assert tail(n, rad) < Q(1, 1000)
assert tmin**25 > 2**11 and tmax**25 < 2**14
print("synthetic high count", k, "of", n)
print("r bracket [%.8f, %.8f] (rounded), failure <= %.7g" %
      (1-log2(tmax), 1-log2(tmin), float(tail(n, rad))))


def columns(index, bits):
    x = [index >> j & 1 for j in range(bits)]
    row = [1]+x+[a*b for a, b in combinations(x, 2)]
    return sum(v << k for k, v in enumerate(row))


# Every product of up to four distinct signs has zero expectation iff
# its column xor is nonzero. Exhaust a small instance.
cols = [columns(i, 5) for i in range(32)]
tests = 0
for r in range(1, 5):
    for subset in combinations(cols, r):
        mask = 0
        for col in subset:
            mask ^= col
        assert mask
        tests += 1
print("quadratic sign moment checks on 32 labels", tests)


# Noncommuting toy. G=[[2,1],[1,2]] repeated in disjoint pairs, with
# nearby or widely separated square-law or geometric K entries. Compare
# closed-form eigenvalue counts to a floor-based sandwich at the cuts.
# Floating-point diagnostic only. These small examples do not purport
# to realize S or the relative error budget.
for name, f, inv in (("square", lambda i: (i/128)**2, lambda t: 128*sqrt(t)),
                     ("log", lambda i: exp(i/128), lambda t: 128*log(t))):
    size = 2*int(inv(4*X+20))
    free = [f(i) for i in range(1, size+1)]
    for stride in (1, size//2):
        spec = []
        for i in range(size):
            if i//stride % 2:
                continue
            x, y = free[i], free[i+stride]
            c, d = (x+y)/2-2, hypot(1, (x-y)/2)
            spec.extend((c-d, c+d))
        assert len(spec) == size
        for t in (X, 2*X-1, 2*X, 2*X+1, 4*X):
            assert int(inv(t)) <= sum(v <= t for v in spec) <= int(inv(t+4))
print("noncommuting toy min-max checks (floating point)", 20)


# Fejer-bin sanity checks for actual M-independent DFT size.
for v in (J/2-16.3, J/2+16.3, J/4+0.12, J-0.41):
    wrong = total = 0.0
    for j in range(J):
        p = (sin(pi*(v-j))/(J*sin(pi*(v-j)/J)))**2
        total += p
        if (j >= J//2 or j < J//8) != (v > J/2):
            wrong += p
    assert abs(total-1) < 1e-8 and wrong < 1/30
print("Fejer-bin checks (floating point)", 4)

# Unknown clock multiplier in [1,4] and efficiency in [1/4,1].
R = 2**30
Mwide = 2*(5+4*R**2*X)*S
assert S*(1+2*(4+4*R**2*X)) < Mwide
assert 2*isqrt(R)-6-1 >= isqrt(R) and 2*Q(9, 4)+Q(1, 64) < 5
assert 1+2+Q(2**2, 2) == 5  # exp(2) > 5, log(5) < 2
assert 30*Q(1, 2)-2-1 >= 12 and 30*1+2+1 <= 33
p_sqrt = prob(Q(3, 64)*Q(isqrt(R), 5))
p_log = prob(Q(64, 3)*Q(33, 12))
assert p_log < Q(984, 1000) < Q(996, 1000) < p_sqrt
assert tail(2**18, Q(6, 1000)) < Q(2, 10**8)
print("unknown clock multiplier R =", R, "  mode index bits =", (Mwide-1).bit_length())
print("square lower %.8f, log upper %.8f (rounded)" % (float(p_sqrt), float(p_log)))
print("PASS")
