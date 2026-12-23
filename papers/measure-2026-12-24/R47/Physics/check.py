"""R47. Direct finite-shell checks. Python 3.10+ standard library only."""
from cmath import exp
from math import pi, sqrt, sin, cos
from fractions import Fraction as F

TAU = 2*pi


def close(a, b=0., tol=2e-11):
    if abs(a-b) > tol:
        raise AssertionError((a, b))


def inner(a, b):
    return sum(x.conjugate()*y for x, y in zip(a, b))


def body(row, weights, t, power, seed):
    return [sqrt(w)*exp(1j*(p**power*t + seed(p))) for p, w in zip(row, weights)]


def overlap(rows, weights, t, power=2, seed=lambda p: 0.):
    states = [body(row, weights, t, power, seed) for row in rows]
    for psi in states:
        close(inner(psi, psi), 1)
    return abs(inner(*states))


def seed_for(rows, target):
    # Impose delta(second[j]) - delta(first[j]) = target[j].
    edges = {}
    for p, q, angle in zip(*rows, target):
        edges.setdefault(p, []).append((q, angle))
        edges.setdefault(q, []).append((p, -angle))
    values = {}
    for vertex in edges:
        if vertex in values:
            continue
        values[vertex] = 0.
        stack = [vertex]
        while stack:
            u = stack.pop()
            for v, phase in edges[u]:
                if v in values:
                    close(values[v]-values[u], phase)
                else:
                    values[v] = values[u]+phase
                    stack.append(v)
    return values.__getitem__


def tight_frame(rows, power, seed, n):
    # Discrete average over a full period of the clock effects is identity.
    ps = sorted(set().union(*rows))
    for p in ps:
        for q in ps:
            value = sum(exp(1j*((p**power-q**power)*TAU*h/n+seed(p)-seed(q)))
                        for h in range(n))/n
            close(value, int(p == q))


def validate(E, levels, labels, rows):
    for k, row in zip(labels, rows):
        assert all(p > 0 and p*p+a+k == E for p, a in zip(row, levels))


def example():
    rows = ((7, 5), (5, 1))
    weights = (.5, .5)
    validate(49, (0, 24), (0, 24), rows)
    # Averaged ideal equal-prior success conditional on a uniformly random angle.
    close(overlap(rows, weights, pi/2, 1), 0)
    gamma = pi/(2*24*24)
    for eps in (0., .1, .35, pi/4):
        seed = lambda p: eps if p != 5 else -eps
        tight_frame(rows, 2, seed, 53)
        tight_frame(rows, 1, seed, 8)
        for j in range(64):
            t = TAU*j/64
            close(overlap(rows, weights, t, 1), abs(cos(t)))
            close(overlap(rows, weights, t), 1.)
            close(overlap(rows, weights, t, 2, seed), cos(2*eps))
            close(overlap(rows, weights, t, 2, lambda p: gamma*p**4), 0.)
    # Three projective clock outcomes in order (7,5,1).
    bras = [[exp(1j*t)/sqrt(3), 1/sqrt(3), -exp(-1j*t)/sqrt(3)]
            for t in (0., TAU/3, 2*TAU/3)]
    for i, b in enumerate(bras):
        for j, c in enumerate(bras):
            close(inner(b, c), int(i == j))
        left, right = b[:2], b[1:]
        close(inner(left, right))
        close(inner(left, left)/2, 1/3)
        close(inner(right, right)/2, 1/3)
    print("E=49. Canonical angle at pi/2: 1. Canonical square clock: 1/2.")
    print("Calibrated square clock: 1 for each of 3 outcomes. Clock momentum alone: 3/4.")
    print("Angle with unknown uniform read, outcome-dependent body test:", .5+1/pi)
    rates = [sum(row)/2 for row in rows]
    assert rates == [6, 3]
    print("Speed-weighted relative rates:", rates, "prior after pooling events:", F(6, 9))
    print("Symmetrized current determinant on modes 7,5:", 7*5-6**2)


def multisector():
    rows = ((61, 32, 23, 19, 17, 16), (59, 28, 17, 11, 7, 4))
    validate(61**2, [61**2-p*p for p in rows[0]], (0, 240), rows)
    n = len(rows[0])
    tests = [
        ([1/n]*n, [TAU*j/n for j in range(n)], 0.),
        ([.8]+[.2/(n-1)]*(n-1), [0.]+[pi]*(n-1), .6)
    ]
    for weights, target, expected in tests:
        seed = seed_for(rows, target)
        for j in range(48):
            t = TAU*j/48
            close(overlap(rows, weights, t, 2, seed), expected)
            close(overlap(rows, weights, t), 1.)
    print("Six levels, one shared clock momentum. Minimum overlaps: 0 and 0.6.")
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    example()
    multisector()
