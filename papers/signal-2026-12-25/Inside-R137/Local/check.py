"""Finite quantum walk. The values printed here are synthetic and deterministic."""
from cmath import exp
from itertools import product
from math import acos, cos, pi, sin, sqrt, tan

if not __debug__:
    raise RuntimeError("Run without -O so that the independent checks execute.")

N = 24
angle = (pi/12, pi/3)
A, B = 0, 1
directions = (1, -1)
tol = 2e-11


def band(s, k):
    """Return the positive eigenphase, axial current and normalized spinor."""
    c, b = cos(angle[s]), sin(angle[s])
    w = acos(c*cos(k))
    z = c*sin(k)/sin(w)
    h = sqrt((1+z)/2)
    u = (h, b*exp(1j*k)/(2*h*sin(w)))
    assert abs(sum(abs(a)**2 for a in u)-1) < tol
    return w, z, u


def coin(s, d, e, reverse=False):
    if d == e:
        return cos(angle[s])
    return (1j if reverse else -1j)*sin(angle[s])


def wave(s, j, size):
    k = 2*pi*j/size
    u = band(s, k)[2]
    return {(x, d): exp(1j*k*x)*u[d]/sqrt(size)
            for x in range(size) for d in range(2)}


def move(psi, s, size):
    # In position space the only motion is one site left or right.
    return {((x+directions[e]) % size, e):
            sum(coin(s, d, e)*psi[x, d] for d in range(2))
            for x in range(size) for e in range(2)}


def inner(a, b):
    return sum(z.conjugate()*b.get(k, 0) for k, z in a.items())


def check_packet(s, center):
    size = N*12
    weights = {center*12+j: 4-abs(j) for j in range(-3, 4)}
    norm = sqrt(sum(v*v for v in weights.values()))
    psi = {}
    predicted = energy = momentum = 0
    for j, m in weights.items():
        amp = m/norm
        k = 2*pi*j/size
        w, v, _ = band(s, k)
        predicted += amp**2*v
        energy += amp**2*sin(w)
        momentum += amp**2*cos(angle[s])*sin(k)
        for lab, z in wave(s, j, size).items():
            psi[lab] = psi.get(lab, 0)+amp*z
    total = 0
    for _ in range(24):
        psi = move(psi, s, size)
        assert abs(inner(psi, psi)-1) < tol
        # Signed flux, counting even the two directions across the seam.
        current = sum(directions[d]*abs(z)**2 for (_, d), z in psi.items())
        assert abs(current-predicted) < tol
        total += current
    assert abs(total/24-momentum/energy) > 1e-6
    print(f"  {'AB'[s]} {center:2}/24   {total/24:+.8f}  {predicted:+.8f}  {momentum/energy:+.8f}")


print("One-walker free step. All 48 positive modes on the 24-site ring.")
for s, j in product(range(2), range(N)):
    k = 2*pi*j/N
    w, v, _ = band(s, k)
    psi = wave(s, j, N)
    out = move(psi, s, N)
    assert max(abs(out[l]-exp(-1j*w)*psi[l]) for l in psi) < tol
    assert abs(sum(directions[d]*abs(z)**2 for (_, d), z in out.items())-v) < tol
    assert abs(sin(w)**2-(cos(angle[s])*sin(k))**2-sin(angle[s])**2) < tol
print("Packet on 288 sites, 24 steps. Flux / weighted speed / ratio of means")
for s, j in [(A, 2), (B, -2)]:
    check_packet(s, j)


def pair(s, t, j):
    return {(x, y, s, t, d, e): a*b
            for (x, d), a in wave(s, j, N).items()
            for (y, e), b in wave(t, -j, N).items()}


def fly(psi, reverse=False):
    out = {}
    for (x, y, s, t, d, e), z in psi.items():
        for h, l in product(range(2), repeat=2):
            a = (x-directions[d] if reverse else x+directions[h]) % N
            b = (y-directions[e] if reverse else y+directions[l]) % N
            key = (a, b, s, t, h, l)
            out[key] = out.get(key, 0)+z*coin(s, d, h, reverse)*coin(t, e, l, reverse)
    return out


def contact(psi, g):
    # No momentum or spectral data enter this same-site gate.
    out = {}
    for (x, y, s, t, d, e), z in psi.items():
        key = (x, y, s, t, d, e)
        if x == y:
            flip = (x, y, 1-s, 1-t, d, e)
            out[flip] = out.get(flip, 0)-1j*sin(g)*z
            z *= cos(g)
        out[key] = out.get(key, 0)+z
    return out


def details(s, t, j):
    k = 2*pi*j/N
    w, v, u = band(s, k)
    z, a, h = band(t, -k)
    assert v > 0 > a
    return w+z, u, h


def dot(u, v):
    return sum(x.conjugate()*y for x, y in zip(u, v))


# Find both conversion resonances by searching, before evaluating the gate.
resonances = [(j, l) for j, l in product(range(1, N//4), repeat=2)
              if abs(details(A, A, j)[0]-details(B, B, l)[0]) < tol]
assert resonances == [(4, 1), (5, 4)]
tests = [((A, A, j), (B, B, l)) for j, l in resonances]
tests.extend(((A, B, j), (B, A, j)) for j in (2, 3))
g = 0.2
factors = []
print("Local double flip. Positive and negative momenta in units of 2 pi / 24.")
print("  incoming -> outgoing    phase sum    |V_fi|    one-step probability")
for i, f in tests:
    a, b = pair(*i), pair(*f)
    wi, ui, vi = details(*i)
    wf, uf, vf = details(*f)
    assert 0 < wi < pi and abs(wi-wf) < tol
    lam = exp(-1j*wi)
    coupling = dot(uf, ui)*dot(vf, vi)/N
    factors.append(abs(coupling))
    first = contact(fly(a), g)
    jump = inner(b, first)
    assert abs(jump+1j*sin(g)*lam*coupling) < tol
    assert abs(jump) > 0.001 and abs(inner(first, first)-1) < tol
    back = fly(contact(first, -g), True)
    assert max(abs(back[k]-a.get(k, 0)) for k in back) < tol
    print(f"  {i} -> {f}  {wi:.7f}   {abs(coupling):.7f}   {abs(jump)**2:.9f}")
    # The resonant first-order amplitude grows linearly in step count.
    eps = 0.0001
    trial = a
    for n in range(1, 9):
        trial = contact(fly(trial), eps)
        amp = inner(b, trial)
        linear = -1j*eps*n*lam**n*coupling
        rem = (n*eps)**2/2
        assert abs(amp-linear) <= rem+tol
        assert abs(linear) > rem
print("All four inverse checks and 32 finite-time amplitude bounds passed.")


def required_ratio(kappa, k):
    # Value of (M_A/M_B)^2 imposed by one exchange and the measured speeds.
    v, z = (band(s, k)[1] for s in (A, B))
    return (z/v)**2 * (1-kappa*v*v)/(1-kappa*z*z)


def difference(kappa):
    return required_ratio(kappa, pi/6)-required_ratio(kappa, pi/4)


zero = difference(0)
assert zero* difference(-1) > 0 and zero*difference(1.01) < 0
assert abs(difference(1)) < tol
assert abs(required_ratio(1, pi/6)-(tan(angle[A])/tan(angle[B]))**2) < tol
print("Two exchanges. Common kappa = 1. Required M_A / M_B = "
      f"{sqrt(required_ratio(1, pi/6)):.9f}.")


ca, cb = map(cos, angle)
S1, S2 = (sin(details(A, A, j)[0]/2) for j, _ in resonances)
D = S2-S1
C = (ca+cb)/2
floor = (ca-cb)*D/(C+D)


def residual(delta, offset):
    a, b = 1+delta/2, 1-delta/2
    return max(abs(2*(delta*S1+offset)), abs(2*(delta*S2+offset)), abs(a*ca-b*cb))


delta = -(ca-cb)/(C+D)
offset = -delta*(S1+S2)/2
assert abs(delta) < 2 and abs(residual(delta, offset)-floor) < tol
for j, l in product(range(-99, 100), range(-100, 101)):
    assert residual(j/50, l/50) >= floor-tol
print(f"Sharp maximum-residual floor = {floor:.9f} for a_A + a_B = 2.")
print(f"Attained at scale difference {delta:.9f} and offset difference {offset:.9f}.")
print("39999 additional scale/offset pairs checked.")
print(f"Conserved-operator distance floor at g=0.2, kappa=1 = {cos(g/2)*min(factors[:3])*floor/2:.9f}.")
