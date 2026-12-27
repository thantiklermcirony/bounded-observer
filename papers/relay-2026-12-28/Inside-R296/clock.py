"""R296. Reproduce the finite clock and logger examples in Clock.md.

Only NumPy is needed. All states include the private clock and records.
The largest tensor has shape (8, 10, 10, 10, 10). Products of local
unitaries are applied without constructing a dense matrix of that size.
All tolerances concern numerical replay, not the exact paper arguments.
"""

from itertools import product
from math import cos, pi, sqrt

import numpy as np


LOOK = (2, 3, 4, 6)
IDENTITY = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
PLUS = np.ones(2) / sqrt(2)
DRIFT = np.diag([0., 1.])


def check(actual, expected, tol=2.e-10):
    np.testing.assert_allclose(actual, expected, atol=tol, rtol=0.)


def evolution(h, time):
    e, v = np.linalg.eigh(h)
    return (v * np.exp(-1j * time * e)) @ v.conj().T


def clock(n):
    """S takes label k to k+1. K has exp(-i K/2) = S."""
    j = np.arange(-((n - 1) // 2), n // 2 + 1)
    v = np.exp(2j * pi * np.outer(np.arange(n), j) / n) / sqrt(n)
    e = 4 * pi * j / n
    h = (v * e) @ v.conj().T
    s = np.roll(np.eye(n), 1, axis=0)
    check(evolution(h, .5), s)
    check(abs(v[0]) ** 2, np.ones(n) / n)
    check(np.ptp(e), 4 * pi * (n - 1) / n)
    mass = max(np.count_nonzero((e >= a) & (e <= a + 2*pi + 1.e-12))
               for a in e) / n
    check(mass, {5: 3/5, 7: 4/7, 8: 5/8}[n])
    for k in range(1, 7):
        check(np.mean(np.exp(-.5j * k * e)), float(k % n == 0))
    return h, s, mass


def certificate_checks():
    """Sample the two polynomial certificates and their exact contacts."""
    for n in (5, 7):
        a = cos((n - 1) * pi / n)
        def poly(x):
            y = (1 - x) * (x - a)
            for j in range(1, (n - 1) // 2):
                y = y * (x - cos(2*pi*j/n)) ** 2
            return y
        assert np.min(poly(np.linspace(a, 1, 1001))) >= -1.e-12
        check(poly(np.cos(2*pi*np.arange(n)/n)), np.zeros(n))
    b = sqrt(.5)
    points = np.array([-1., -b, 0., b, 1.])
    powers = np.arange(7)
    values = points[:, None] ** powers
    deriv = np.column_stack([np.zeros(2),
                             powers[1:] * points[[1, 3], None] ** powers[:-1]])
    c = np.linalg.solve(np.vstack([values, deriv]), [0, 0, 1, 1, 1, 0, 0])
    x = np.linspace(-1., 1., 10001)
    test = np.polynomial.polynomial.polyval(x, c)
    assert np.min(test - (x >= 0)) > -1.e-12
    check(np.mean(np.polynomial.polynomial.polyval(
        np.cos(2*pi*np.arange(8)/8), c)), 5/8)
    print("Width contacts for 5 and 7 phases and the 5/8 majorant passed.")


def prefix_unitaries(n, energies, psi):
    """One local input and bit per look. Zero bit means blank or no.
    The stage label tells which bits are valid.
    """
    d = len(psi)
    p = np.outer(psi, psi.conj())
    copy = np.kron(p, X) + np.kron(np.eye(d) - p, IDENTITY)
    stage = [0, 6, 2, 3, 4] if n == 5 else list(range(n))
    table = []
    for k in stage:
        row = []
        for j in LOOK:
            phase = np.diag(np.exp(-.5j * min(k, j) * energies))
            op = np.kron(phase, IDENTITY)
            if k >= j:
                op = copy @ op
            check(op.conj().T @ op, np.eye(2*d))
            row.append(op)
        table.append(row)
    return table, stage


def dress(array, table, inverse=False):
    """Apply W or W* on clock x (signal x bit)^4."""
    result = np.empty_like(array, dtype=complex)
    for k, row in enumerate(table):
        x = array[k]
        for axis, op in enumerate(row):
            if inverse:
                op = op.conj().T
            x = np.einsum('ij,j...->i...', op, np.moveaxis(x, axis, 0))
            x = np.moveaxis(x, 0, axis)
        result[k] = x
    return result


def step(array, table, clock_operator):
    bare = dress(array, table, inverse=True)
    moved = np.einsum('ij,j...->i...', clock_operator, bare)
    return dress(moved, table)


def bit_law(data, d):
    return (abs(data.reshape((d, 2) * 4)) ** 2).sum(axis=(0, 2, 4, 6))


def expected_law(probs, k):
    out = np.zeros((2,) * 4)
    for bits in product((0, 1), repeat=4):
        val = 1.
        for bit, j, p in zip(bits, LOOK, probs):
            w = p if j <= k else 0.
            val *= w if bit else 1. - w
        out[bits] = val
    return out


def replay(n, energies, psi):
    h, shift, mass = clock(n)
    table, stage = prefix_unitaries(n, energies, psi)
    d = len(psi)
    blank = np.kron(psi, [1., 0.])
    inputs = np.einsum('a,b,c,d->abcd', blank, blank, blank, blank)
    initial = np.zeros((n,) + inputs.shape, dtype=complex)
    initial[0] = inputs
    probs = np.array([abs(np.vdot(psi, np.exp(-.5j*j*energies)*psi)) ** 2
                      for j in LOOK])
    current = initial
    tick = evolution(h, .5)
    for k in range(n):
        check((abs(current)**2).sum(axis=(1, 2, 3, 4)), np.eye(n)[k])
        check(bit_law(current[k], d), expected_law(probs, stage[k]))
        current = step(current, table, tick)
    check(current, initial)
    # The output at n=6 is valid on all three clocks, including the
    # five-stage foil which completed once already after a single step.
    final = step(initial, table, evolution(h, 3.))
    check(bit_law(final[6 % n], d), expected_law(probs, 6))
    # Re-reading a written bit one or more stages later gives the
    # same result under an actual intervening projection.
    if n >= 7:
        for axis, j in enumerate(LOOK[:-1]):
            recorded = step(initial, table, evolution(h, j/2))
            selector = [slice(None)] * 5
            selector[axis + 1] = slice(0, None, 2)
            recorded[tuple(selector)] = 0
            kept = step(recorded, table, evolution(h, (6-j)/2))
            check(kept[tuple(selector)], 0.)
            check(np.sum(abs(kept)**2), probs[axis])
    # The stationary history has identical conditional distributions.
    history = dress(np.broadcast_to(inputs, initial.shape) / sqrt(n), table)
    laplace = .01 * (2*np.eye(n) - shift - shift.conj().T)
    check(step(history, table, laplace), 0.)
    for k in range(n):
        check(bit_law(history[k], d)*n, expected_law(probs, stage[k]))
    check(initial.size, n * 16 * d**4)
    print(f"N={n}  d={d}  dimension={initial.size}  "
          f"width/pi={np.ptp(np.linalg.eigvalsh(h))/pi:.9f}  "
          f"max band mass={mass:.9f}  stationary occupied width=0")
    return probs


def drift_checks():
    # A neutral pointer and an always-on unknown signal gap. Compare
    # the exact dynamics with block averaging at increasing gaps.
    a = np.kron(DRIFT, IDENTITY)
    c0 = np.kron(Z, .31*X + .17*Z)
    c = c0 + .79*np.kron(X, X) + .16*np.kron(X, Z)
    neutral = np.kron(IDENTITY, Z)
    initial = np.kron(PLUS, [1., 0.])
    check(a @ neutral, neutral @ a)
    final0 = evolution(c0, 3.) @ initial
    asym = np.vdot(final0, neutral @ final0).real
    gaps = [20., 200., 2000.]
    errors = []
    for z in gaps:
        u = evolution(z*a + c, 3.)
        avg = evolution(z*a + c0, 3.)
        errors.append(np.linalg.norm(u - avg, 2))
        out = u @ initial
        assert abs(np.vdot(out, neutral @ out).real - asym) <= 2*errors[-1] + 1.e-11
        assert errors[-1] < 12/z
    print("Operator errors at gaps 20, 200, 2000  " +
          " ".join(f"{v:.7f}" for v in errors))

    # A controlled copy conjugates the unknown drift. The final pointer
    # is now non-neutral and a single deadline can be exact.
    p = np.outer(PLUS, PLUS)
    copy = np.kron(p, IDENTITY) + np.kron(IDENTITY - p, X)
    for j in LOOK:
        slope = (j / 6) * copy @ a @ copy
        assert np.linalg.norm(slope @ neutral - neutral @ slope) > .1
        for z in [-2.7, 0., .8, pi/2, 4.8]:
            out = evolution(z*slope, 3.) @ initial
            check(np.vdot(out, neutral @ out), cos(j*z/2))
    print("All four controlled single-deadline mean signs passed.")

    # A fixed observable tests two different copies according to the
    # clock. Both marginal laws are right. They do not form one record.
    h, _, _ = clock(7)
    psi = np.kron(np.eye(7)[0], np.kron(PLUS, PLUS))
    a = np.kron(np.eye(7), np.kron(DRIFT, IDENTITY) +
                np.kron(IDENTITY, DRIFT)/3)
    c = np.kron(h, np.eye(4))
    r = np.eye(len(psi))
    r[8:12, 8:12] = np.kron(X, IDENTITY)
    r[24:28, 24:28] = np.kron(IDENTITY, X)
    for z in [-2.7, 0., .8, pi/2, 4.8]:
        vectors = []
        for t in [1., 3.]:
            u = evolution(c + z*a, t)
            vectors.append(u.conj().T @ r @ u @ psi)
            check(np.vdot(psi, vectors[-1]), cos(z))
        mismatch = np.linalg.norm(vectors[0] - vectors[1])**2 / 4
        check(mismatch, .5*np.sin(z)**2)
    print("Two correct marginal signs can disagree with probability 0.500000.")


if __name__ == "__main__":
    certificate_checks()
    for n in (5, 7, 8):
        p = replay(n, np.array([0., pi/4]), PLUS)
        check(p, [(1 + cos(j*pi/8))/2 for j in LOOK])
    print("Qubit return probabilities  " + " ".join(f"{v:.7f}" for v in p))
    for n in (7, 8):
        p = replay(n, 4*pi*np.arange(-2, 3)/5, np.ones(5)/sqrt(5))
        check(p, np.zeros(4))
    print("All four zero returns and conditional stationary logs passed.")
    drift_checks()
