"""Finite-channel checks for Readout.md. Standard Python, no external data.

Diagonalize each real symmetric internal block. Solve for the outgoing
amplitudes directly, then independently eliminate all but the wall's
projected boundary value. Keep evanescent modes in both solves.
"""

from cmath import exp, sqrt as root
from math import copysign, fsum, hypot, pi, sqrt

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

EPS = 1 / 4096
L0, L1 = 16 / 5, 320
HEADS = (32, 32.5, 33, 33.5, 34)


def dot(x, y):
    """Real bilinear form on the channel eigenvectors."""
    return fsum(a * b for a, b in zip(x, y))


def norm(x):
    return sqrt(fsum(abs(a) ** 2 for a in x))


def jacobi(matrix):
    """Small real symmetric eigensolver. Return (energy, unit vector) rows."""
    a = [list(row) for row in matrix]
    n = len(a)
    r = range(n)
    basis = [[float(i == j) for j in r] for i in r]
    for _ in range(80 * n * n):
        mag, i, j = max((abs(a[i][j]), i, j) for i in r for j in range(i))
        if mag < 1e-14:
            break
        t = (a[j][j] - a[i][i]) / (2 * a[i][j])
        t = copysign(1, t) / (abs(t) + hypot(1, t))
        c, s = 1 / hypot(1, t), t / hypot(1, t)
        a[i][i] -= t * a[i][j]
        a[j][j] += t * a[i][j]
        a[i][j] = a[j][i] = 0
        for k in r:
            if k not in (i, j):
                x, y = a[i][k], a[j][k]
                a[i][k] = a[k][i] = c * x - s * y
                a[j][k] = a[k][j] = s * x + c * y
            x, y = basis[i][k], basis[j][k]
            basis[i][k], basis[j][k] = c * x - s * y, s * x + c * y
    out = sorted((a[i][i], basis[i]) for i in r)
    for i, (z, v) in enumerate(out):
        assert norm(dot(row, v) - z * x for row, x in zip(matrix, v)) < 1e-9
        assert max(abs(dot(v, w) - (i == j)) for j, (_, w) in enumerate(out)) < 1e-11
    return out


def solve(matrix, rhs):
    """Complex Gaussian elimination with row pivoting."""
    a = [row + [b] for row, b in zip(matrix, rhs)]
    n = len(a)
    for j in range(n):
        p = max(range(j, n), key=lambda i: abs(a[i][j]))
        a[p], a[j] = a[j], a[p]
        assert abs(a[j][j]) > 1e-12
        for i in range(j + 1, n):
            f = a[i][j] / a[j][j]
            for k in range(j + 1, n + 1):
                a[i][k] -= f * a[j][k]
    x = [0j] * n
    for j in reversed(range(n)):
        x[j] = (a[j][n] - sum(a[j][i] * x[i] for i in range(j + 1, n))) / a[j][j]
    return x


def ring_pair(t, kinetic, budget):
    # Exact invariant pair with upper momentum -1 and lower momentum -2.
    b = 1 - 2 * t / 5
    return [[kinetic[0] + 0.75 + t / 5 - budget, b],
            [b, kinetic[1] + 3 + 4 * t / 5 - budget]]


def hidden(t, high):
    # One h on both labels and both selector settings. The middle two
    # entries were tuned to place one line per setting near the budget.
    # Changing only 'high' moves outgoing lines across channel thresholds.
    h = (0, 0.5879796162616386, 0.1732014605348665, high)
    v = (1, 4, 2, 4)
    u = [[(i == j) - 2 * x * y / dot(v, v)
          for j, y in enumerate(v)] for i, x in enumerate(v)]
    assert abs((h[0] - h[3]) * u[0][3]) > 100
    a = [[0.0] * 8 for _ in range(8)]
    for i in range(4):
        a[i][i] = h[i] + 0.75 + t / 5 - 3.75
        a[i + 4][i + 4] = h[i] + 3 + 4 * t / 5 - 3.75
        for j in range(4):
            a[i][j + 4] = a[j + 4][i] = (1 - 2 * t / 5) * u[i][j]
    return a


def launch(blocks, phase, first_only=False):
    modes = [jacobi(a) for a in blocks]
    n = len(modes[0])
    lines = [min(range(n), key=lambda i: abs(row[i][0])) for row in modes]
    i, j = lines
    u = [0j] * (2 * n)
    if first_only:
        u[i] = 1
    else:
        orientation = copysign(1, dot(modes[0][i][1], modes[1][j][1]))
        u[i], u[n + j] = 1 / sqrt(2), orientation * exp(1j * phase) / sqrt(2)
    z, basis = zip(*(modes[0] + modes[1]))
    assert max(abs(e) for e, x in zip(z, u) if x) <= EPS
    plus = 0.5 + (u[i].conjugate() * u[n + j]).real * dot(basis[i], basis[n + j])
    # A embeds the wall-coupled bit-plus, memory-minus channel
    # in a common internal basis. D = A A^T. Memory is the outer index.
    rows = [[sign * x / 2 for x in vec] for sign in (1, -1) for vec in basis]
    return z * 2, rows, u + [0j] * len(u), plus


def reflect(data, head):
    z, rows, u, plus = data
    k = [root(head ** 2 - e) for e in z]
    n = len(z)
    r = range(n)
    d = range(len(rows[0]))
    wall = [[L0 * (i == j) + (L1 - L0) * dot(rows[i], rows[j]) for j in r] for i in r]
    lhs = [[wall[i][j] - (i == j) * 1j * k[i] for j in r] for i in r]
    rhs = [-sum(wall[i][j] * u[j] for j in r) - 1j * k[i] * u[i] for i in r]
    v = solve(lhs, rhs)

    # Independent elimination using b = u + v and y = A^T b.
    denom = [L0 - 1j * q for q in k]
    reduced = [[(i == j) + (L1 - L0) * sum(rows[a][i] * rows[a][j] / denom[a] for a in r)
                for j in d] for i in d]
    src = [sum(-2j * k[a] * u[a] * rows[a][i] / denom[a] for a in r) for i in d]
    y = solve(reduced, src)
    b = [(-2j * k[a] * u[a] - (L1 - L0) * sum(rows[a][i] * y[i] for i in d))
         / denom[a] for a in r]
    assert norm(b[i] - u[i] - v[i] for i in r) < 1e-10
    assert norm(1j * k[i] * (v[i] - u[i]) - sum(wall[i][j] * b[j] for j in r)
                for i in r) < 1e-9

    def flux(x):
        return [sqrt(k[i].real / head) * x[i] for i in r]

    incident, out = flux(u), flux(v)
    assert abs(norm(incident) - 1) < 1e-6
    assert abs(norm(out) - norm(incident)) < 1e-11
    flipped = (norm(out[n // 2:]) / norm(incident)) ** 2
    r0, r1 = (-(ell + 1j * head) / (ell - 1j * head) for ell in (L0, L1))
    proj = [sum(rows[a][j] * u[a] for a in r) for j in d]
    ideal = [r0 * u[a] + (r1 - r0) * sum(rows[a][i] * proj[i] for i in d) for a in r]
    gain = 1 / (1 + ((head + 1024 / head) / (1584 / 5)) ** 2)
    assert abs(norm(ideal[n // 2:]) ** 2 - gain * plus) < 1e-12
    error = norm(out[i] - ideal[i] for i in r)
    bound = (0.5 + 2 * EPS) / (head * sqrt(head * L0)) + (0.5 + EPS) / head ** 2
    assert error <= bound < 0.0021
    closed = [v[i] for i in r if k[i].imag > 0]
    return flipped, gain, error, len(closed), norm(closed)


def run():
    ideal, ordinary, mixed, errors = [], [], [], []
    counts = set()
    cases = 0
    for settings in ((0, 0.5), (0, 0.25), (0.125, 0.5)):
        for kinetic, budget in (((-1.25, -5), 0), ((3.75, 0), 5)):
            blocks = [ring_pair(t, kinetic, budget) for t in settings]
            for phase in (0, pi / 3, pi):
                data = launch(blocks, phase)
                for head in HEADS:
                    prob, gain, err, closed, _ = reflect(data, head)
                    cases += 1
                    assert abs(prob - gain * (1 + exp(1j * phase).real) / 2) < 1e-12
                    assert err < 1e-12 and not closed
                    if phase == 0:
                        assert prob > 0.960
                        ideal.append(prob)
    settings = (0, 0.5)
    blocks = [ring_pair(t, (5 / 3, 0), 3.75) for t in settings]
    for head in HEADS:
        prob, _, err, _, _ = reflect(launch(blocks, 0, first_only=True), head)
        cases += 1
        assert prob < 0.875
        ordinary.append(prob)
        errors.append(err)
    for high in (1091, 1234):
        blocks = [hidden(t, high) for t in settings]
        for phase in (0, pi / 3, pi / 2, pi):
            data = launch(blocks, phase)
            assert data[-1] < 0.901
            for head in HEADS:
                prob, _, err, count, evanescent = reflect(data, head)
                cases += 1
                assert prob < 0.875
                if count:
                    assert evanescent > 1e-10
                counts.add(count)
                errors.append(err)
                mixed.append(prob)
    assert counts == {0, 4, 8}
    print("Ring and budget-5 copy, plus input: %.5f to %.5f" % (min(ideal), max(ideal)))
    print("Budget 3.75, first setting input: %.5f to %.5f" % (min(ordinary), max(ordinary)))
    print("Noncommuting hidden examples: %.5f to %.5f" % (min(mixed), max(mixed)))
    print("Closed modes 0, 4, 8. Largest flux amplitude error: %.5f" % max(errors))
    print("Both boundary solves and total flux agree in %d finite cases." % cases)


if __name__ == "__main__":
    run()
