"""Two limits of the angular power inverse. Run with Python 3 and NumPy."""

from collections import Counter
from fractions import Fraction as R
from math import cos, pi, sin, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander


A = ((6, 8), (7, 8), (7, 9))
B = ((7, 7), (6, 9), (8, 8))
assert Counter(i for edge in A for i in edge) == Counter(i for edge in B for i in edge)
assert sorted(i+j for i, j in A) == sorted(i+j for i, j in B)


def event(edge, trig, v):
    i, j = edge
    sa, ca = trig[i]
    sg, cg = trig[j]
    ss, cs = trig[i+j]
    q = 1 / (1/v + (sa + sg)/ss)
    z = q/v
    x, y = q*sg/ss, q*sa/ss
    m2 = z*z - q*q
    w = 1 / (x*y*ss)
    assert min(x, y, q, z, m2, w) > 0 and -1 < cs < 1
    errors = (x+y+z-1, x*sa-y*sg, x*ca+y*cg-q,
              2*x*y*(1-cs) - 2*(x+y) + 1-m2,
              w*x*y-1/ss, w*z*x-1/(v*sa), w*z*y-1/(v*sg),
              w*z*z-(ca/sa+cg/sg)/v**2,
              w*(x*x+y*y)-ca/sa-cg/sg+2*cs/ss)
    if isinstance(v, R):
        assert all(e == 0 for e in errors)
    else:
        assert max(abs(e) for e in errors) < 1e-13
    return w, x, y, z, m2, cs, -ca, -cg


def atoms(edges, trig, v):
    # The first dictionary records the photon part, the next the cross term.
    phot, cross = Counter(), Counter()
    total = recoil = 0
    for edge in edges:
        w, x, y, z, _, c, a1, a2 = event(edge, trig, v)
        total += w
        phot[1] += w*(x*x+y*y)
        phot[c] += 2*w*x*y
        cross[a1] += 2*w*z*x
        cross[a2] += 2*w*z*y
        recoil += w*z*z
    return total, phot, cross, recoil


# A rational version of the same construction checks exact equality of
# the coefficients multiplying every angular kernel, with no truncation.
s0, c0 = R(13, 85), R(84, 85)
assert s0*s0 + c0*c0 == 1
tr = [(R(0), R(1))]
for k in range(16):
    s, c = tr[-1]
    tr.append((c0*s+s0*c, c0*c-s0*s))
    assert tr[-1][0] > 0
assert atoms(A, tr, R(1, 2)) == atoms(B, tr, R(1, 2))
assert len({event(e, tr, R(1, 2))[4] for e in A+B}) == 6
print("Exact rational replay, cos(theta) = 84/85")
print("All coefficient measures and normalizations equal, six distinct masses.")


# Independently compute the actual powers for the pi/20 example.
v = 0.5
tr = [(sin(k*pi/20), cos(k*pi/20)) for k in range(17)]
ells = np.arange(129)
nodes, weights = leggauss(160)
f = (weights * (1-v*v)**2 / (1-v*nodes)**3 / 2) @ legvander(nodes, 128)
assert abs(f[0]-1) < 1e-13 and abs(f[1]-v) < 1e-13
print("\nNumerical replay, theta = pi/20, speed = 1/2")
print("edge         x           y           z           m       probability")


def terms(edges):
    events = [event(e, tr, v) for e in edges]
    total = sum(row[0] for row in events)
    acc = np.zeros((3, len(ells)))
    for edge, (w, x, y, z, m2, c, a1, a2) in zip(edges, events):
        print(f"{edge}  {x:.9f} {y:.9f} {z:.9f} {sqrt(m2):.9f} {w/total:.9f}")
        Pc, Pa, Pb = legvander([c, a1, a2], 128)
        acc[0] += w*(x*x+y*y+2*x*y*Pc)
        acc[1] += w*2*z*(x*Pa+y*Pb)
        acc[2] += w*z*z
    return total, acc/total


wa, ta = terms(A)
wb, tb = terms(B)
assert len({round(event(e, tr, v)[4], 12) for e in A+B}) == 6
assert abs(wa/wb-1) < 1e-13
sa, sb = (t[0]+f*t[1]+f*f*t[2] for t in (ta, tb))
assert abs(sa[0]-1) < 1e-12 and abs(sa[1]) < 1e-12
assert np.min(sa) > -1e-12
assert np.max(abs(ta-tb)) < 1e-12 and np.max(abs(sa-sb)) < 1e-12
print(f"Weight sums = {wa:.9f}, {wb:.9f}")
print("All degrees 0..128 agree within 1e-12, including the three separate coefficients.")
for l in (2, 3, 4, 16, 128):
    scale = 2*(2*l+1)/((l-1)*l*(l+1)*(l+2))
    print(f"degree {l:3d} mean power A = {scale*sa[l]:.11e}  B = {scale*sb[l]:.11e}")


# Continuous case. Check the PDE and the change of variables with
# independent exact rational arithmetic. The existence argument is in README.
def test_pde(v, t):
    A, C = 1-v*v, 1-v*t
    kv = -4*v*A/C**3 + 3*t*A**2/C**4
    kvv = (-4+12*v*v)/C**3 - 24*v*t*A/C**4 + 12*t*t*A**2/C**5
    kt = 3*v*A**2/C**4
    ktt = 12*v*v*A**2/C**5
    assert v*v*A*kvv + 2*v*kv + (1-t*t)*ktt - 2*t*kt == 0
    V, b = v*v, v*t
    for dV, db, dVV, dVb, dbb in np.eye(5, dtype=int).tolist():
        dv = 2*v*dV + t*db
        dvv = 2*dV + 4*V*dVV + 4*v*t*dVb + t*t*dbb
        dt, dtt = v*db, V*dbb
        old = v*v*A*dvv + 2*v*dv + (1-t*t)*dtt - 2*t*dt
        new = 4*V*(1-V)*dVV + 4*b*(1-V)*dVb + (1-b*b)*dbb + (6-2*V)*dV
        assert old == V*new


for i in range(1, 12):
    for j in range(-10, 11):
        test_pde(R(i, 12), R(j, 10))
N = 16
rows, cols = (N+1)*(N+2)//2, 2*(2*N+1)+5*(N+1)
assert rows == 153 and cols == 151
print("\nContinuous case, auxiliary checks only")
print("Kernel PDE and coordinate change verified at 231 rational points.")
print(f"Order {N} has {rows} jet coordinates and at most {cols} spanning columns.")
print("PASS")
