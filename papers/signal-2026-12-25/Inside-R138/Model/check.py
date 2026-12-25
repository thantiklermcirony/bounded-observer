"""Two reacting channels on one chain. Exact rest brackets, numerical dynamics."""
from cmath import exp, phase
from fractions import Fraction as F
from math import cos, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def band(k, j, g):
    left, right = ((8., 12.), (5., 8.))[j]
    for _ in range(60):
        u = (left+right)/2
        r = sqrt(u*u-16*cos(k/2)**2)
        if r < g*g/(u-8)+1/(u-5):
            left = u
        else:
            right = u
    q = g*g/(u-8)**2+1/(u-5)**2
    s = g*g/(u-8)**3+1/(u-5)**3
    m = (u+r*q)/4
    b = (q*q+2*r*s-1)/(8*m)
    assert abs(r-g*g/(u-8)-1/(u-5)) < 1e-11
    return u, m, sin(k)/m, -(m**3+6*m*m*b)/24


# Rational bounds. No square roots are rounded in these comparisons.
def rest_box(g0, g1, j):
    def root(g):
        l, h = ((F(8), F(12)), (F(5), F(8)))[j]
        for _ in range(60):
            u = (l+h)/2
            rhs = g*g/(u-8)+1/(u-5)
            if rhs > 0 and u*u-16 < rhs*rhs:
                l = u
            else:
                h = u
        return l, h

    ends = [root(g) for g in (g0, g1)]
    lo, hi = min(z[0] for z in ends), max(z[1] for z in ends)
    assert (8 < lo < hi < 12) if j == 0 else (5 < lo < hi < 8)

    def bounds(n):
        x = [g*g/(u-8)**n for g in (g0, g1) for u in (lo, hi)]
        return min(x)+1/(hi-5)**n, max(x)+1/(lo-5)**n

    (r, R), (q, Q), (s, S) = map(bounds, (1, 2, 3))
    assert r > 0 and s > 0 and q > 1
    m, M = (lo+r*q)/4, (hi+R*Q)/4
    b, B = (q*q+2*r*s-1)/(8*M), (Q*Q+2*R*S-1)/(8*m)
    return lo, hi, m, M, -(M**3+6*M*M*B)/24, -(m**3+6*m*m*b)/24


def mismatch(g):
    a, b = (rest_box(g, g, j) for j in (0, 1))
    return b[2]-a[3]-(a[1]-b[0])/4, b[3]-a[2]-(a[0]-b[1])/4


g0, g1 = F("2.27536"), F("2.27538")
assert mismatch(g0)[1] < 0 < mismatch(g1)[0]
a, b = (rest_box(g0, g1, j) for j in (0, 1))
assert -1040 < b[4]-a[5] <= b[5]-a[4] < -1034
assert F("-.028") < -(a[1]-b[0])/128 < -(a[0]-b[1])/128 < F("-.027")
print("Rational brackets. A tuning exists in (2.27536, 2.27538).")
print("Fourth-order gap coefficient in (-1040,-1034), comparator in (-0.028,-0.027).")


def fit():
    l, r = float(g0), float(g1)
    for _ in range(44):
        g = (l+r)/2
        a, b = (band(0, j, g) for j in (0, 1))
        if b[1]-a[1] < (a[0]-b[0])/4:
            l = g
        else:
            r = g
    return g


def at_speed(v, j, g):
    l, r = 0., 0.8
    assert 0 < v < band(r, j, g)[2]
    for _ in range(57):
        k = (l+r)/2
        u, _, w, _ = band(k, j, g)
        if w < v:
            l = k
        else:
            r = k
    assert abs(w-v) < 1e-12
    return k, u


def internal(k, u, g):
    # Construct the bound state in relative position space. Check the
    # eigenproblem, current, and molecular amplitudes independently.
    t = 2*cos(k/2)
    rho = 2*t/(u+sqrt(u*u-4*t*t))
    bare = (-g/(u-8), -1/(u-5))
    f = [rho**abs(i) for i in range(-64, 65)]
    norm = sqrt(sum(z*z for z in f+list(bare)))
    d1, d2 = [z/norm for z in bare]
    f = [z/norm for z in f]
    assert abs((u-8)*d1+g*f[64]) < 1e-12 and abs((u-5)*d2+f[64]) < 1e-12
    for n in range(1, len(f)-1):
        contact = g*d1+d2 if n == 64 else 0
        assert abs(u*f[n]-t*(f[n-1]+f[n+1])+contact) < 1e-11
    current = 2*sin(k/2)*sum(x*y for x, y in zip(f, f[1:]))
    return f+[d1, d2], current


def dot(f, h):
    return sum(x.conjugate()*y for x, y in zip(f, h))


g = fit()
a, b = (band(0, j, g) for j in (0, 1))
gap = a[0]-b[0]
offset = (a[0]+4*a[1])/2
assert abs(2*offset-b[0]-4*b[1]) < 1e-10
print(f"g={g:.10f}, atomic offset={offset:.9f}, rest gap={gap:.9f}")
print(f"Inertias {a[1]:.8f}, {b[1]:.8f}. Gap quartic {b[3]-a[3]:.6f} vs {-gap/128:.6f}.")
print("Fixed Hamiltonian. Speed | K_low | K_high | moving beat / rest | comparator")
for v in (.005, .01, .02):
    (k, u), (l, w) = [at_speed(v, j, g) for j in (0, 1)]
    f, current1 = internal(k, u, g)
    h, current2 = internal(l, w, g)
    assert max(abs(current1-v), abs(current2-v)) < 1e-11
    rate = u-w-v*(l-k)
    assert rate/gap < sqrt(1-v*v/4)
    print(f"{v:.3f}  {k:.8f}  {l:.8f}  {rate/gap:.10f}  {sqrt(1-v*v/4):.10f}")
    # Local coincidence detection. At integer sites x = v*time.
    for x in range(5):
        time = x/v
        z = f[64]*exp(1j*(k*x+u*time))+h[64]*exp(1j*(l*x+w*time))
        expected = f[64]**2+h[64]**2+2*f[64]*h[64]*cos(rate*time)
        assert abs(abs(z)**2-expected) < 1e-11
visibility = 2*f[64]*h[64]/(f[64]**2+h[64]**2)
print(f"Ideal local coincidence visibility at speed 0.02 = {visibility:.8f}.")


def packets(nodes):
    width = .02
    assert l-k > 2*width
    dk = 2*width/nodes
    waves = []
    errors = []
    for j, center in enumerate([k, l]):
        terms = []
        vel = norm = 0
        for i in range(nodes):
            a = (i+.5)*dk-width
            amp = cos(pi*a/(2*width))**2/sqrt(.75*width)
            p = center+a
            y, _, speed, _ = band(p, j, g)
            values, flux = internal(p, y, g)
            assert abs(speed-flux) < 1e-11
            norm += amp*amp*dk
            vel += amp*amp*dk*flux
            terms.append((a, y-(w if j else u), amp*values[64]*dk/sqrt(2*pi)))
        assert abs(norm-1) < 1e-11
        errors.append(abs(vel-v))
        waves.append(terms)
    max_phase = 0
    min_visibility = 1
    for time in [i/10 for i in range(51)]+list(range(100, 10001, 100)):
        x = round(v*time)
        # Strip off the two central carrier phases before comparing.
        z, y = [sum(c*exp(1j*(p*x+e*time)) for p, e, c in m) for m in waves]
        max_phase = max(max_phase, abs(phase(z*y.conjugate())))
        min_visibility = min(min_visibility, 2*abs(z*y)/(abs(z)**2+abs(y)**2))
    return max(errors), max_phase, min_visibility


packet = packets(128)
assert max(abs(x-y) for x, y in zip(packet, packets(256))) < 1e-8
assert packet[0] < 1e-6 and packet[1] < .003 and packet[2] > .9
print("Finite packets. Speed error %.8f, phase error %.7f rad, minimum visibility %.6f."
      % packet)
print("Carrier phase difference from comparator at t=10000: %.7f rad."
      % (10000*(rate-gap*sqrt(1-v*v/4))))

# Propagate an actual incoming A+B packet under the same H at K = k.
# The common charge offset is removed from the whole sector as a global phase.
t = 2*cos(k/2)
width, radius = 9, 170
xs = range(-radius, radius+1)
L = len(xs)
init = [1j**x*exp(-(x+76)**2/(4*width**2)) for x in xs]
norm = sqrt(dot(init, init).real)
init = [z/norm for z in init]


def apply(z):
    # Components are symmetric pair, antisymmetric pair, two molecules.
    out = []
    for i in (0, L):
        a = [0]+z[i:i+L]+[0]
        out.extend(-t*(x+y) for x, y in zip(a, a[2:]))
    out[radius] += g*z[-2]+z[-1]
    return out+[g*z[radius]-8*z[-2], z[radius]-5*z[-1]]


def evolve(z, dt):
    # Taylor step. ||H|| <= 11 by the row sums in this basis.
    result = z
    term = z
    for j in range(1, 23):
        fac = -1j*dt/j
        term = [fac*x for x in apply(term)]
        result = [x+y for x, y in zip(result, term)]
    return result


z = [x/sqrt(2) for x in init]*2+[0j, 0j]
initial_energy = dot(z, apply(z))
peak = edge = 0
for _ in range(200):
    z = evolve(z, .2)
    peak = max(peak, abs(z[-1])**2+abs(z[-2])**2)
    edge = max(edge, *(abs(z[j]) for j in (0, L-1, L, 2*L-1)))
assert abs(dot(z, z)-1) < 1e-10 and abs(dot(z, apply(z))-initial_energy) < 1e-10
assert edge < 1e-9 and peak > .001
use = sum(abs(x-y)**2/2 for x, y in zip(z[:L], z[L:2*L]))


def probability(q):
    e = -2*t*cos(q)
    pot = g*g/(e+8)+1/(e+5)
    refl = pot/(2j*t*sin(q)-pot)
    trans = 1+refl
    assert abs(abs(refl)**2+abs(trans)**2-1) < 1e-12
    return abs(refl)**2/2


pred = mass = 0
for n in range(512):
    q = 2*pi*n/512
    weight = abs(sum(a*exp(-1j*x*q) for a, x in zip(init, xs)))**2/512
    mass += weight
    pred += probability(q)*weight
assert abs(mass-1) < 1e-11
assert abs(pred-use) < 1e-8 and use > .01
print(f"Incoming A+B at K={k:.8f}. Peak molecular probability {peak:.8f}.")
print(f"Outgoing C+D probability at t=40 {use:.8f}, spectral average {pred:.8f}.")
print("200 finite Hamiltonian steps. Norm and energy conserved within 1e-10.")

# Separate parameter choice, preserving the interaction graph.
z = 1.
v = .005
measured = [u+v*p for p, u in (at_speed(v, j, z) for j in (0, 1))]
ratio = (measured[0]-measured[1])/(band(0, 0, z)[0]-band(0, 1, z)[0])
assert ratio > 1
print(f"Separate coupling g=1, speed 0.005. Beat / rest = {ratio:.10f}.")
