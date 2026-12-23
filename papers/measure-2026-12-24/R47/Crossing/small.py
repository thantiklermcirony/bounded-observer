"""Time ordering and narrow-pulse limits in a finite two-by-three model."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from numpy.linalg import eigh, norm

C = .00034124
A0 = .00080594
S = 8
K = 2.5 * np.sqrt(C)
I2, I3 = np.eye(2), np.eye(3)
Z, X = np.diag([1., -1.]), np.array([[0., 1.], [1., 0.]])
HAD = np.array([[1., 1.], [1., -1.]]) / np.sqrt(2)
Y = (2., np.sqrt(3), 1.)


def hubble(y):
    return np.sqrt(C * y**3 + A0)


def projector(i, j, gate):
    u = I3.copy()
    u[np.ix_([i, j], [i, j])] = gate
    p = (I3 - u) / 2
    assert norm(p @ p - p) < 1e-14
    return p


PULSES = [np.pi * hubble(y) * proj for y, proj in zip(Y, (
    projector(0, 1, HAD), projector(1, 2, X), projector(0, 2, HAD)))]


def instant(n):
    t, w = np.polynomial.legendre.leggauss(n)
    phase = 0.
    for lo, hi, gap in ((1, Y[1], lambda y: y*y - 1),
                        (Y[1], 2, lambda y: 8 - 2*y*y)):
        y = (hi + lo + (hi - lo)*t) / 2
        phase += K * (hi - lo) / 2 * (w @ (gap(y) / hubble(y)))
    return np.sin(phase / 2)**2


def step(v, g, h, base=None):
    lam, u = eigh(g)
    if base is not None:
        # Remove one common phase by a divided difference, even at large P.
        assert np.min(base + lam) > 0
        lam = lam / (np.sqrt(base + lam) + np.sqrt(base))
    return u @ (np.exp(-1j * h * lam) * (u.T @ v))


def run(p, width, n):
    a, b, _ = -np.log(Y)
    cuts = (a, a + width, b - width/2, b + width/2, -width, 0.)
    l0 = p / np.sqrt(C)
    scalar = linear = I3[:, 0]
    full = calibrated = np.kron(I2[:, 0], scalar)
    for part, (lo, hi) in enumerate(zip(cuts, cuts[1:])):
        assert hi > lo
        h = (hi - lo) / n
        drive = PULSES[part // 2] / width if part % 2 == 0 else 0.
        # Independent control. Invert the scalar root at the crossing.
        yj = Y[part // 2]
        sj = l0 * hubble(yj) / yj**3
        extra = drive * np.pi / (2 * width * sj)
        for j in range(n):
            y = np.exp(-(lo + (j + .5) * h))
            m = K * y * np.diag([1 + 2*y*y, 9, 3*y*y]) + drive
            base = p*p / y**3 + (A0 / C) * p*p / y**6
            perturb = I2 / S + p * (Z / y**3 + 4*X / y**6)
            g = (2 * l0 / y**3) * m
            both = np.kron(perturb, I3) + np.kron(I2, g)
            full = step(full, both, h, base)
            adjusted = both if part % 2 else both + np.kron(I2, (2 * l0 / y**3) * extra)
            calibrated = step(calibrated, adjusted, h, base)
            scalar = step(scalar, g, h, base)
            linear = step(linear, m / hubble(y), h)
    for state in (full, scalar, linear, calibrated):
        assert abs(norm(state) - 1) < 1e-10
    return np.array([norm(full.reshape(2, 3)[:, 2])**2, abs(scalar[2])**2, abs(linear[2])**2,
                     norm(calibrated.reshape(2, 3)[:, 2])**2])

def limit(pw, n=32):
    """Exact limiting probability for width -> 0 with P*width -> pw."""
    t, w = np.polynomial.legendre.leggauss(n)
    state = I3[:, 0]
    for j, y in enumerate(Y):
        if j:
            hi, lo = Y[j-1], y
            x = (lo + hi + (hi - lo)*t) / 2
            levels = np.array([1 + 2*x*x, np.full_like(x, 9), 3*x*x])
            phase = K * (hi - lo) / 2 * (levels @ (w / hubble(x)))
            state = np.exp(-1j * phase) * state
        b = pw * hubble(y) / (np.sqrt(C) * y**3)
        theta = np.pi if np.isinf(b) else np.sqrt(b*b + 2*np.pi*b) - b
        proj = PULSES[j] / (np.pi * hubble(y))
        state = state + np.expm1(-1j * theta) * (proj @ state)
    return abs(state[2])**2


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    ideal = instant(32)
    critical = limit(5.12)
    assert abs(limit(np.inf) - ideal) < 1e-12 and limit(0.) == 0.
    assert abs(limit(5.12, 16) - critical) < 1e-12
    print("Six-dimensional example only. Rows show the final probability in A.")
    print("Instantaneous ideal %.10f. Critical P*width=5.12 limit %.10f." % (ideal, critical))
    print("P          width          full       scalar     linear     adjusted   max step change")
    def row(p, width):
        x, z = [run(p, width, n) for n in (64, 128)]
        err = max(abs(z - x))
        assert err < 7e-6
        if p == 128 and width == .04:
            assert 3.9 < max(abs(x - run(p, width, 32))) / err < 4.1
        print("%-10i %-14.7g %s  %.3g" % (p, width, " ".join("%.8f" % v for v in z), err))
        return z

    print("Fixed P*width")
    seq = [row(128 * 16**j, .04 / 16**j) for j in range(5)]
    for a, b in zip(seq, seq[1:]):
        assert abs(b[0] - critical) < abs(a[0] - critical)
        assert abs(b[3] - ideal) < abs(a[3] - ideal)
    assert abs(seq[-1][0] - critical) < 1e-5 and abs(seq[-1][3] - ideal) < 1e-5
    assert abs(seq[-1][0] - seq[-1][1]) < 1e-6 and abs(seq[-1][0] - seq[-1][2]) > .12
    print("Fixed P, narrow pulse")
    a = row(128, .04 / 16**4)
    assert a[0] < .0002 and a[2] > .20
    print("Increasing P*width, decreasing width")
    seq = [row(32768 * 8**j, .04 / 2**j) for j in (0, 2, 4)]
    assert abs(seq[-1][0] - ideal) < .001
    assert abs(seq[-1][0] - seq[-1][2]) < .00003


if __name__ == "__main__":
    main()
