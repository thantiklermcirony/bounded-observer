"""R140 Signs. Exact existence certificate and floating diagnostics. No dependencies."""
from fractions import Fraction as F
from math import sqrt, sin, cos, factorial
from cmath import exp, pi

if not __debug__:
    raise RuntimeError("Rerun without -O so the certificate is checked.")

# On the n<=3 sector the real skew generator has norm at most 6.
# Remove square roots via u_k = sqrt(weights[k]) v_k. Horner uses integers.
degree = 350
assert F(90**(degree+1), factorial(degree+1)) < F(1, 10**50)


def taylor(n, t):
    assert 0 <= n <= 3 and 0 < t < 15
    steps = [(j+1)**2*(n-j) for j in range(n+1)]
    weights = [1]
    for s in steps[:-1]:
        weights.append(weights[-1]*s)
    num, den = t.numerator, t.denominator
    vec, base = [1]+[0]*n, 1
    for j in range(degree, 0, -1):
        pad = [0, *vec, 0]
        base *= j*den
        vec = [num*(pad[i]-steps[i]*pad[i+2]) for i in range(n+1)]
        vec[0] += base
    return [F(v, base) for v in vec], weights


def point(x):
    return (F(x), F(x))


def plus(a, b):
    return (a[0]+b[0], a[1]+b[1])


def minus(a, b):
    return (a[0]-b[1], a[1]-b[0])


def times(a, b):
    t = [x*y for x in a for y in b]
    return min(t), max(t)


def divide(a, b):
    assert b[0] > 0
    return times(a, (1/b[1], 1/b[0]))


left, right = F("14.29540710"), F("14.29540712")
root_endpoints = [taylor(3, t)[0][0] for t in (left, right)]
assert root_endpoints[0]*root_endpoints[1] < 0
assert min(map(abs, root_endpoints)) > F(1, 10**9)
print("Certified root bracket:", float(left), float(right))
print("Endpoint approximations:", *(f"{float(x):.11g}" for x in root_endpoints))
bounds = []
for n in range(4):
    vec, weights = taylor(n, left)
    row = []
    for v, w in zip(vec, weights):
        floor = F(w*v*v*10**12 // 1, 10**12)
        error = 12*(right-left) + F(2, 10**12)
        row.append((max(0, floor-error), min(1, floor+error)))
    bounds.append(row)
bounds[3][0] = point(0)
bounds[0][0] = point(1)
# Solve the triangular signed weight equations, with p3 temporarily equal to 1.
raw = [None, None, None, point(1)]
for m in (2, 1, 0):
    tmp = point(0)
    for n in range(m+1, 4):
        op = plus if (n-m) % 2 else minus
        tmp = op(tmp, times(raw[n], bounds[n][n-m]))
    raw[m] = divide(tmp, bounds[m][0])
    assert raw[m][0] > 0
total = point(0)
for r in raw:
    total = plus(total, r)
boxes = [divide(r, total) for r in raw]
assert all(lo > F(3, 100) and hi < 1 for lo, hi in boxes)
assert all(bounds[n][k][0] > 0 for n in range(4) for k in range(n+1)
           if (n, k) != (3, 0))
print("Normalized pump probabilities, certified outward bounds:")
for j, (lo, hi) in enumerate(boxes):
    print(j, f"[{float(lo*10**6//1)/10**6:.6f}, {float(-((-hi)*10**6//1))/10**6:.6f}]")

# Independent closed-form evaluation using the two n=3 frequencies.
low, high = sqrt(10-sqrt(73)), sqrt(10+sqrt(73))
wh = (3-low*low)/(high*high-low*low)


def amplitudes(t):
    x = sqrt(6)*t
    u = [[1], [cos(t), sin(t)],
         [(2+cos(x))/3, sin(x)/sqrt(3), sqrt(2)*(1-cos(x))/3]]
    terms = [(1-wh, low), (wh, high)]
    a = sum(w*cos(f*t) for w, f in terms)
    b = sum(w*f*sin(f*t) for w, f in terms)
    c = sum(w*(3-f*f)*cos(f*t) for w, f in terms)
    d = sum(w*f*(11-f*f)*sin(f*t) for w, f in terms)
    u.append([a, b/sqrt(3), c/sqrt(24), d/sqrt(216)])
    for row in u:
        assert abs(sum(v*v for v in row)-1) < 1e-12
    return u


x, y = float(left), float(right)
for _ in range(55):
    mid = (x+y)/2
    if amplitudes(x)[3][0]*amplitudes(mid)[3][0] > 0:
        x = mid
    else:
        y = mid
t0 = (x+y)/2
u = amplitudes(t0)
p = [0, 0, 0, 1]
for m in (2, 1, 0):
    p[m] = -sum((-1)**(n-m)*p[n]*u[n][n-m]**2 for n in range(m+1, 4))/u[m][0]**2
p = [x/sum(p) for x in p]
for n, x in enumerate(p):
    assert float(boxes[n][0]) <= x <= float(boxes[n][1])
    v, w = taylor(n, left)
    assert max(abs(float(r)*sqrt(s)-q) for r, s, q in zip(v, w, amplitudes(float(left))[n])) < 1e-12


def block(m, u):
    return [sqrt(p[m+k])*u[m+k][k] for k in range(4-m)]


def parities(vec):
    return [sum(x*x for x in vec[j::2]) for j in range(2)]


print("Floating checks at t =", f"{t0:.12f}")
print("m    even          odd           probability")
pump = 0
for m in range(4):
    v = block(m, u)
    e, o = parities(v)
    assert abs(e-o) < 1e-12
    pump += m*(e+o)
    print(m, f"{e:.10f}  {o:.10f}  {e+o:.10f}")
initial = sum(n*x for n, x in enumerate(p))
print(f"Mean initial pump {initial:.9f}, residual pump {pump:.9f}, pairs {initial-pump:.9f}")

# Alice's projectors. Each group of orthonormal rows labels one message.
def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def groups(v):
    d = len(v)
    if d == 2:
        return [[(1/sqrt(2), s/sqrt(2))] for s in (-1, 1)]
    assert d == 4
    f, g = [], []
    for i in (0, 2):
        a, b = abs(v[i]), abs(v[i+1])
        h = sqrt(a*a+b*b)
        l, r = [0.0]*4, [0.0]*4
        l[i:i+2], r[i:i+2] = [b/h, a/h], [a/h, -b/h]
        f.append(l)
        g.append(r)
    return [f]+[[[(x+s*y)/sqrt(2) for x, y in zip(*g)]] for s in (-1, 1)]


for m in range(3):
    v = block(m, u)
    d = len(v)
    signed = [(-1)**k*x*x for k, x in enumerate(v)]
    if d == 3:
        # Fourier rows are complex and each has uniform moduli.
        basis = [[exp(2j*pi*r*k/d)/sqrt(d) for k in range(d)] for r in range(d)]
        messages = [[a] for a in basis]
    else:
        messages = groups(v)
        basis = sum(messages, [])
    for i, a in enumerate(basis):
        for j, b in enumerate(basis):
            assert abs(dot([x.conjugate() for x in a], b)-int(i == j)) < 1e-12
    for rows in messages:
        for a in rows:
            for b in rows:
                assert abs(sum(x.conjugate()*z*y for x, z, y in zip(a, signed, b))) < 1e-12
    assert len(messages) <= 3
print("Three-message decoder: all occupied charge blocks orthogonal after conditioning.")

# Discard pump without initial correlations. Give the reader a separate ladder.
rho = [[sum(sqrt(p[m+i]*p[m+j])*u[m+i][i]*u[m+j][j]
            for m in range(4-max(i, j))) for j in range(4)] for i in range(4)]
def independent(ref):
    def norm(x):
        a, b, c, d = [rho[i][j]*x[i]*x[j] for i in (0, 2) for j in (1, 3)]
        return sqrt(a*a+b*b+c*c+d*d+2*abs(a*d-b*c))
    if ref is None:
        return 0.5+norm([1]*4)
    return 0.5+sum(norm([ref[t-j] if 0 <= t-j < len(ref) else 0 for j in range(4)])
                   for t in range(len(ref)+3))


def gradient(r):
    """Derivative of (P-1/2), homogeneous of degree one in reference populations."""
    distance = 0.0
    g = [0.0]*len(r)
    determinant = abs(rho[0][1]*rho[2][3]-rho[0][3]*rho[2][1])
    for t in range(len(r)+3):
        b = [r[t-k] if 0 <= t-k < len(r) else 0 for k in range(4)]
        geom = determinant*sqrt(b[0]*b[1]*b[2]*b[3])
        y = 2*geom
        weighted = [geom]*4
        for i in (0, 2):
            for j in (1, 3):
                term = rho[i][j]**2*b[i]*b[j]
                y += term
                weighted[i] += term
                weighted[j] += term
        if y:
            distance += sqrt(y)
            for k in range(4):
                if b[k]:
                    g[t-k] += weighted[k]/(2*sqrt(y)*b[k])
    assert abs(dot(g, r)-distance) < 1e-12
    return g, distance


for d in (1, 2, 4, 16, None):
    result = independent(None if d is None else [1/sqrt(d)]*d)
    print("Independent pure pump, uniform reference levels", d or "unrestricted", f"{result:.9f}")
    assert 0.5 <= result < 1
    if d and d > 1:
        r = [1/d]*d
        for _ in range(2000):
            grad, val = gradient(r)
            if max(grad)-val < 1e-10:
                break
            updated = [v*x for v, x in zip(grad, r)]
            r = [x/sum(updated) for x in updated]
        assert abs(independent([sqrt(x) for x in r])-0.5-val) < 1e-10
        assert max(grad)-val < 1e-8 and val+0.5 >= result-1e-12
        print("  Optimized, tangent ceiling (floating):", f"{.5+val:.10f}", f"{.5+max(grad):.10f}")
print("Fixed-total encoding. Detuning of duration, optimized read, frozen-reader lower bound")
for dt in (0, 0.01, 0.05, 0.1, 0.2):
    v = amplitudes(t0+dt)
    success = 0.5+sum(sqrt(e*o) for e, o in (parities(block(m, v)) for m in range(4)))
    lower = 1-initial*dt*dt
    assert lower-1e-12 <= success <= 1+1e-12
    print(f"{dt:.2f} {success:.9f} {lower:.9f}")
print("All checks passed. This is a model calculation.")
