"""R311. Two polarization signs and a positive finite pair model.
Python 3 and NumPy. No files or external data needed.
"""
from fractions import Fraction as F
from itertools import product
from math import pi, log1p
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def invariant():
    # In the rest frame of a massless pair use x as the polar axis.
    u, w = np.polynomial.legendre.leggauss(96)
    az = 2*pi*np.arange(32)/32
    shear = (1-u[:, None]**2)*np.cos(2*az)/2
    ratio = w @ np.mean(shear**2, axis=1)/2
    assert abs(ratio-1/15) < 1e-14
    # Direct phase space integral with Lambda squared = 1.
    s = (1+u)/2
    for t in (0., .01, .125, 1.):
        integral = (w/2) @ (s/(s+t))
        exact = 1-t*log1p(1/t) if t else 1.
        assert abs(integral-exact) < 1e-13
        assert integral > 0
    j = 1/(32*pi**2)
    print("Invariant pair, unit cutoff, shear / trace = 1/15")
    print(f"B from trace {-j/3:+.10f}, B from shear {j*ratio:+.10f}")


def exact(b):
    # The entries in each row are smoothing differences for 1+P,
    # 1+P+Q and 1+P+H respectively.
    rows = ((-3*b/4, b/4, F(0)), (b/4, F(0), -b/4))
    for row in rows:
        assert max(map(abs, row)) <= F(1, 2)
    assert sum(rows[0]) == -b/2 and sum(rows[1]) == 0
    for p, q, h in product((-1, 0, 1), repeat=3):
        slopes = [sum(a*(p+z) for a, z in zip(r, (0, q, h))) for r in rows]
        assert -2*(q*slopes[0]+h*slopes[1]) == b*(p*q-F(q*q, 2)+F(h*h, 2))
        assert sum(x*x for x in slopes) == b*b*((2*p-q)**2+h*h)/16
    return np.array(rows, dtype=float)


def lap(x):
    return sum(2*x-np.roll(x, 1, j)-np.roll(x, -1, j) for j in range(3))


def local(p, q, h, rows):
    # Assemble the actual positive operators. The complete perturbed
    # Hamiltonian is a sum over independent sites and channels.
    r = 1+3*3
    base = np.eye(4) + np.diag([0, 1, 1, 1])/(2*r)
    flip = np.zeros((4, 4))
    flip[0, 3] = flip[3, 0] = 1.
    hp, hm = base+flip, base-flip
    assert np.linalg.eigvalsh(hp)[0] > 0 and np.linalg.eigvalsh(hm)[0] > 0
    energies = []
    for a, first in enumerate((q, h)):
        wp, wm = 1+p+first, 1+p
        for z, delta in zip((0, q, h), rows[a]):
            for axis in range(3):
                raw = 1+p+z
                step = 2*raw-np.roll(raw, 1, axis)-np.roll(raw, -1, axis)
                plus = raw-max(-delta, 0)*step
                minus = raw-max(delta, 0)*step
                assert min(plus.min(), minus.min(), raw.min()) > 0
                wp = wp+plus
                wm = wm+minus
        matrix = wp[..., None, None]*hp + wm[..., None, None]*hm
        energies.append(np.linalg.eigvalsh(matrix)[..., 0])
    return np.mean(sum(energies))


def formula(b, p, q, h):
    return (np.mean(-q*q-h*h)
            + b*np.mean(p*lap(q)-q*lap(q)/2+h*lap(h)/2)
            - b*b*np.mean(lap(2*p-q)**2+lap(h)**2)/16)


def finite():
    p, q, h = np.random.default_rng(311).uniform(-1, 1, (3, 5, 6, 7))
    energ = []
    for b in (F(1, 2), F(-1, 2)):
        rows = exact(b)
        b = float(b)
        def ground(t):
            return local(t*p, t*q, t*h, rows)

        e0 = ground(0.)
        assert abs(e0-40) < 1e-12
        def coefficient(t):
            return ((ground(t)-e0)+(ground(-t)-e0))/(2*t*t)

        u = .001
        richardson = (4*coefficient(u/2)-coefficient(u))/3
        analytic = formula(b, p, q, h)
        assert abs(analytic-richardson) < 3e-7
        energ.append(analytic)
        print(f"Finite B = {b:+.1f}, analytic {analytic:+.7f}, "
              "direct diagonalization error < 3e-7")
    assert abs(energ[0]-energ[1]-np.mean(p*lap(q)-q*lap(q)/2+h*lap(h)/2)) < 1e-12
    print("Exact rational coefficient checks and finite all-mode difference passed.")


if __name__ == "__main__":
    invariant()
    finite()
