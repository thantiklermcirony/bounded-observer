"""R185 Tail.md. Outward bounds by integers and rationals, no numerical optimizer."""
from fractions import Fraction as F
from math import factorial, isqrt, prod
from functools import lru_cache

# On [0,7], each degree-48 sine/cosine Taylor error is below err.
err = F(7**49, factorial(49))
assert err < F(1, 10**21)


@lru_cache(maxsize=None)
def sc(x):
    assert 0 <= x <= 7
    term = F(1)
    sine, cosine = F(0), F(0)
    for k in range(49):
        if k % 2:
            sine += term * (-1)**(k//2)
        else:
            cosine += term * (-1)**(k//2)
        term *= x/(k+1)
    return sine, cosine


# A slightly tighter triangle certificate than the one in R184 Price.
a, b = F("2.9813893755"), F("5.719803139")
sa, ca = sc(a)
sb, cb = sc(b)
w0, wa, wb = sc(b-a)[0], -sb, sa
assert 0 < a < 3 and F(22, 7) < b < a+3
assert min(w0, wa, wb) > err
den_lo = w0+wa+wb-3*err
mean_hi = a*(wa+err)+b*(wb+err)
d = (a+b)*(2*err+err*err)
u = abs(a*wa*ca+b*wb*cb)+d
v = abs(a*wa*sa+b*wb*sb)+d
cup = F("3.074227798614")
spare = cup*den_lo-mean_hi
assert spare > 0 and spare**2 > u**2+v**2

t = F("0.1427596775815")
u, v = (1-t*t)/(1+t*t), 2*t/(1+t*t)
m, B = F("3.0742277986128"), F("-2.727805827668")
assert u*u+v*v == 1 and 2+7+abs(m)+abs(B) < 16


def slack(x):
    s, c = sc(x)
    return x-m+(m-x*u)*c-(B+x*v)*s-(abs(m-x*u)+abs(B+x*v))*err


def above(start, stop, limit, depth=0):
    if min(slack(start), slack(stop))-2*(stop-start)**2 > limit:
        return 1
    assert depth < 38
    mid = (start+stop)/2
    return above(start, mid, limit, depth+1) + above(mid, stop, limit, depth+1)


tol = F("1e-12")
clo = m-tol
leaves = above(F(0), F(7), -tol)
aa = (F("2.9813"), F("2.9815"))
bb = (F("5.7197"), F("5.7199"))
limit = F("3e-10")
assert F("3.14")-cup > F("0.01")*F(44, 7)
assert cup-clo < F("0.01")*limit
for x, z in [(F("0.1"), aa[0]), (aa[1], bb[0]), (bb[1], F(7))]:
    leaves += above(x, z, limit)
print("Triangle certificates, chord intervals", leaves)
print("Low phases in (2.9813,2.9815), (5.7197,5.7199)")

# Each sine is 1-Lipschitz. Normalize three positive raw weights.
def raw(x, z, sign=1):
    val = sign * sc((x+z)/2)[0]
    radius = (z-x)/2+err
    return (val-radius, val+radius)


weights = [raw(bb[0]-aa[1], bb[1]-aa[0]), raw(*bb, -1), raw(*aa)]
lo, hi = map(sum, zip(*weights))
bounds = [(F("0.360"), F("0.362")), (F("0.491"), F("0.493")),
          (F("0.146"), F("0.148"))]
for (x, z), (l, h) in zip(weights, bounds):
    assert l < x/hi <= z/lo < h
print("Weights bounded by (0.360,0.362), (0.491,0.493), (0.146,0.148)")

# Positive square roots and logarithms, outward rounded to 14 decimal places.
SCALE = 10**14


def root(x):
    k = isqrt(x.numerator*SCALE**2//x.denominator)
    return F(k, SCALE), F(k+1, SCALE)


def basic_log(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    partial = 2*sum(z**j/j for j in range(1, 42, 2))
    return partial, partial+2*z**43/(43*(1-z*z))


log2 = basic_log(F(2))


def log(x):
    h = 0
    assert x >= 1
    while x > 2:
        x /= 2
        h += 1
    a, b = basic_log(x)
    return F((a+h*log2[0])*SCALE//1, SCALE), F((b+h*log2[1])*SCALE//1+1, SCALE)


def asinh(x):
    l, h = root(1+x*x)
    return log(x+l)[0], log(x+h)[1]


def diff(x, scale):
    low, high = root(x)
    l, h = asinh(100*low)[0], asinh(100*high)[1]
    if scale:
        l -= asinh(100*high/scale)[1]
        h -= asinh(100*low/scale)[0]
    return l, h


def slope(x, scale):
    l, h = diff(x, scale)
    return l/(3*root(x)[1]), h/(3*root(x)[0])


def phase(x, scale):
    l, h = diff(x, scale)
    w, z = root(x)
    l, h = l*w, h*z
    l -= root(x+F(1, 10000))[1]-F(1, 100)
    h -= root(x+F(1, 10000))[0]-F(1, 100)
    if scale:
        l += root(x+F(scale**2, 10000))[0]-F(scale, 100)
        h += root(x+F(scale**2, 10000))[1]-F(scale, 100)
    return 2*l/3, 2*h/3


assert F("0.999") < slope(cup, 275)[0] < slope(clo, 275)[1] < 1
assert slope(cup, 276)[0] > 1
assert 1-(F("0.001")*F(44,7))**2 > F("0.9999")
print("Affine unit slope reached between scales 275 and 276")
low, high = F("1.384"), F("1.479")
top = F("5.585")
assert phase(aa[1], 0)[1] < top
assert low**2 < bb[0]/aa[1]
assert phase(bb[1], 0)[1] / phase(aa[0], 0)[0] < high
print("All scales, first phase < 5.585, phase ratio in (1.384,1.479)")

# For angles with magnitude <=9, a degree-56 cosine polynomial suffices.
assert F(9**57, factorial(57)) < F(1, 10**20)
DIG = 10**6


@lru_cache(maxsize=None)
def cos_value(k):
    assert abs(k) <= 9*DIG
    val, factor = 1, 1
    for j in range(2, 57, 2):
        factor *= -k*k
        val = val*j*(j-1)*DIG**2+factor
    return F(val, factorial(56)*DIG**56)


def cosine(x, z):
    assert x <= z
    k = (x+z)*DIG//2
    v = cos_value(k)
    radius = (z-x)/2+F(2, DIG)
    return max(-1, v-radius), min(1, v+radius)


def difference(box2, box1):
    return box2[0]-box1[1], box2[1]-box1[0]


def loss(u, v, vu):
    # Return 1 minus the squared modulus of the three-term amplitude.
    l, h = F(0), F(0)
    for (i, j), arc in zip([(0, 1), (0, 2), (1, 2)], [u, v, vu]):
        x, z = cosine(*arc)
        l += 2*bounds[i][0]*bounds[j][0]*(1-z)
        h += 2*bounds[i][1]*bounds[j][1]*(1-x)
    return l, h


def cover(a, b, l, h, depth=0):
    q = loss((a,b), (a*l,b*h), (a*(l-1),b*(h-1)))
    if q[1] < F("0.98"):
        return 1
    assert depth < 42
    if b-a > b*(h-l):
        c = (a+b)/2
        return cover(a,c,l,h,depth+1)+cover(c,b,l,h,depth+1)
    m = (l+h)/2
    return cover(a,b,l,m,depth+1)+cover(a,b,m,h,depth+1)


print("Uniform limiting arrival < 0.98, phase rectangles", cover(F(0),top,low,high))
u = (phase(aa[0],275)[0],phase(aa[1],276)[1])
v = (phase(bb[0],275)[0],phase(bb[1],276)[1])
bottom, ceiling = loss(u,v,difference(v,u))
s, t = difference(u,aa), difference(v,bb)
left, right = loss(s,t,difference(t,s))
assert F("0.49") < bottom <= ceiling < F("0.52")
assert F("0.26") < 1-right <= 1-left < F("0.29")
print("Scales 275 to 276, reduced limiting full target in (0.49,0.52)")
print("Scales 275 to 276, reduced limiting one-ray target in (0.26,0.29)")
print("At scale 275, affine limiting arrival > 0.9999 for any allowed target")

# A finite scalar path at every distance. Machin identity with alternating
# arctangent bounds verifies the pi bracket before evaluating the phases.
def atan_bounds(n):
    lower = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(12))
    return lower, lower+F(1, 25*n**25)


pi0, pi1 = F("3.1415926535"), F("3.1415926536")
assert 16*atan_bounds(5)[0]-4*atan_bounds(239)[1] > pi0
assert 16*atan_bounds(5)[1]-4*atan_bounds(239)[0] < pi1
assert F("0.989") < slope(pi1*F("1.000002"),274)[0]
assert slope(pi0,276)[1] < 1
# The central affine probability is cos^4(pi*(1-slope)/2).
assert (1-(F("0.011")*pi1/2)**2/2)**4-F("0.000008") > F("0.999")
a1 = (phase(pi0,274)[0]-pi1, phase(pi1,276)[1]-pi0)
a2 = (phase(2*pi0,274)[0]-2*pi1, phase(2*pi1,276)[1]-2*pi0)
pmin, pmax = F(3,8), F(3,8)
for intervals, coefficient in [(a1,F(1,4)),(a2,F(1,8)),(difference(a2,a1),F(1,4))]:
    l, h = cosine(*intervals)
    pmin += coefficient*l
    pmax += coefficient*h
assert F("0.41") < pmin-F("0.000008") and pmax+F("0.000008") < F("0.42")
assert F("0.42")**6 < F("0.006")
print("All finite scalar examples, scales 274 to 276, affine > 0.999, reduced in (0.41,0.42)")
print("Six independent launches, each classification error below 0.006")

# Direct independent residue checks on selected exact scalar spectra.
for L in [2,3,4,8,16,32,64]:
    n = L-2
    M = 10**6*2**n+1
    x = [0,1,2]+[2+j*M for j in range(1,n+1)]
    p = [F(1, prod(abs(y-z) for y in x if y != z)) for z in x]
    total = sum(p)
    p = [v/total for v in p]
    assert 1 <= sum(y*w for y,w in zip(x,p)) < F("1.000002")
    ideal = [F(1,4), F(1,2), F(1,4)] + [F(0)]*n
    assert sum(abs(z-w) for z,w in zip(p,ideal)) < F("0.000004")
    for k in range(L):
        assert sum(y**k*w*(-1)**(y%2) for y,w in zip(x,p)) == 0
print("Exact launch weights and phase moments checked at L=2,3,4,8,16,32,64")
