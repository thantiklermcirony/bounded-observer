"""R417. Synthetic checks of a programmed parity response. Python 3.11."""

from cmath import exp
from itertools import product
from math import comb, cos, pi, sin, sqrt


TOL = 1e-12
X, Z = (1.0, 0.0), (0.0, 1.0)
a = (sqrt(3) - 1) / 2
b = sqrt(1 - a**2)
u = (a, b)
t = (sqrt(3) / 2, 0.5)
AXES = {0: (t, t, Z), 1: (u, u, X)}


def visit(phases, parity):
    """Draw a binomial prefix length conditional on parity. Average exactly."""
    d = len(phases)
    prefix = 1
    answer = 0
    for j in range(d + 1):
        if j % 2 == parity:
            answer += comb(d, j) * (1 - prefix.real) / 2**d
        if j < d:
            prefix *= phases[j]
    return answer


def gate(v, axis, z):
    """Apply (I + n.sigma)/2 + z (I - n.sigma)/2 with n in the XZ plane."""
    x, h = axis
    c, e = (1 + z) / 2, (1 - z) / 2
    return ((c + e * h) * v[0] + e * x * v[1],
            e * x * v[0] + (c - e * h) * v[1])


def program(phases, parity, start=0):
    v = (1 - start, start)
    for n, z in zip(AXES[parity], phases, strict=True):
        v = gate(v, n, z)
    assert abs(sum(abs(c)**2 for c in v) - 1) < TOL
    return abs(v[1 - start])**2


def odd_column():
    """(A(z), A(-z)), in ascending powers."""
    s = (sqrt(3) + 1) / 2
    q = ((s + b) / 2, 1 - s, (s - b) / 2)
    coeff = (q[0], q[0] + q[1], q[1] + q[2], q[2])
    return [(c / 2, (-1)**j * c / 2) for j, c in enumerate(coeff)]


def peel(coeff):
    """Real rank-one column reductions for the odd example."""
    axes = []
    while len(coeff) > 1:
        norm = sqrt(sum(c**2 for c in coeff[-1]))
        x, y = (c / norm for c in coeff[-1])
        assert abs(x * coeff[0][0] + y * coeff[0][1]) < TOL
        # |r><r| = (I - n.sigma)/2 for real r=(x,y).
        axes.append((-2 * x * y, y * y - x * x))
        reduced = []
        for left, right in zip(coeff, coeff[1:]):
            amount = x * (right[0] - left[0]) + y * (right[1] - left[1])
            reduced.append((left[0] + amount * x, left[1] + amount * y))
        coeff = reduced
    return coeff[0], axes[::-1]


def main():
    print("R417 | synthetic three-tick parity test")
    column = odd_column()
    start, axes = peel(column)
    assert abs(start[0] - 1) + abs(start[1]) < TOL
    for n, expected in zip(axes, AXES[1], strict=True):
        assert max(abs(x - y) for x, y in zip(n, expected)) < TOL
    print("peeled axes (x,z) in time order",
          [(round(x, 8), round(z, 8)) for x, z in axes])
    common_err = pulse_err = amplitude_err = 0
    for k in range(4097):
        theta = 2 * pi * k / 4096
        z = exp(1j * theta)
        common = (z, z, z)
        for parity in (0, 1):
            reference = visit(common, parity)
            for initial in (0, 1):
                common_err = max(common_err, abs(program(common, parity, initial) - reference))
        v = start
        for axis in axes:
            v = gate(v, axis, z)
        for i in (0, 1):
            target = sum(c[i] * z**j for j, c in enumerate(column))
            amplitude_err = max(amplitude_err, abs(v[i] - target))
        pulse = (z, z, -z)
        delta = program(pulse, 1) - visit(pulse, 1)
        pulse_err = max(pulse_err, abs(delta - 0.75 * cos(theta)))
    print("4097 common angles | max flip error (both settings and inputs) %.3g" % common_err)
    print("peeled vs polynomial | max amplitude error %.3g" % amplitude_err)
    print("third pulse reversed | max error vs 0.75 cos(theta) %.3g" % pulse_err)
    assert max(common_err, pulse_err, amplitude_err) < TOL

    independent_err = 0
    angles = (0.0, 0.27, 0.72, pi / 2, 2.45, pi, 5.12)
    for p, q, r in product(angles, repeat=3):
        pulses = tuple(exp(1j * theta) for theta in (p, q, r))
        odd = cos(r) * (b**2 + a**2 * cos(p + q)) - a * sin(r) * sin(p + q)
        independent_err = max(independent_err, abs(program(pulses, 1) - (1 - odd) / 2),
                              abs(program(pulses, 0) - visit(pulses, 0)))
    assert independent_err < TOL
    print("343 angle triples | max error vs odd formula and even visit %.3g" % independent_err)
    for z in (1, -1):
        pulses = (z, z, -z)
        v, p = visit(pulses, 1), program(pulses, 1)
        print("odd phases", pulses, "| visit %.6f program %.6f" % (v, p))
        assert abs((p - v) - 0.75 * z) < TOL

    # Independent signs with P(-1)=1/4, versus a common sign of the same law.
    prob = {1: 0.75, -1: 0.25}
    m = prob[1] - prob[-1]
    for experiment, expected_mean in ((visit, 0.75 * m + 0.25 * m**3),
                                      (program, b**2 * m + a**2 * m**3)):
        iid = sum(prob[x] * prob[y] * prob[z] * experiment((x, y, z), 1)
                  for x, y, z in product(prob, repeat=3))
        common = sum(prob[x] * experiment((x, x, x), 1) for x in prob)
        print("odd %-7s | common %.9f independent %.9f" % (experiment.__name__, common, iid))
        assert abs(iid - (1 - expected_mean) / 2) < TOL
        assert abs(common - 0.25) < TOL
    print("all checks passed")


if __name__ == "__main__":
    main()
