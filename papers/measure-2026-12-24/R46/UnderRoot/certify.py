"""Rigorous fixed-point certificate for the 19-word square-root design.

NumPy proposes an inverse. All checks that establish existence use Python
integer or Fraction arithmetic, including the matrix residual calculation.
"""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, isqrt
from pathlib import Path

import numpy as np

K = (0, 33, 105, 273)
TURNS = 12  # T = 12*pi
D = 1 << 84
INV = 1 << 42
ERROR = 4096


def words():
    # Coordinates count the four commuting steps. Pair i with i xor 1.
    basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    labels = [(0, 0, 0, 0)]
    labels.extend(tuple(t*x for x in row) for row in basis for t in (1, 2, 3))
    for i in range(4):
        a, b = basis[i], basis[i ^ 1]
        if i % 2 == 0:
            labels.append(tuple(x+y for x, y in zip(a, b)))
        labels.append(tuple(2*x+y for x, y in zip(a, b)))
    assert len(labels) == len(set(labels)) == 19
    return labels


def differences():
    result = set()
    for a, b in combinations(words(), 2):
        d = tuple(x-y for x, y in zip(a, b))
        result.add(max(d, tuple(-x for x in d)))
    assert len(result) == 117
    assert all(0 < sum(map(abs, d)) <= 6 for d in result)
    return sorted(result)


def pi_fixed():
    # Alternating series, with 32 (even) terms for a lower bound.
    def arctan(q):
        lo = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(32))
        return lo, lo+F(1, 65*q**65)
    a, b = arctan(5)
    c, d = arctan(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    p = (D*lo).__floor__()
    assert p == (D*hi).__floor__() and p < 4*D
    return p


def trig(d, roots, pi_int):
    phase = TURNS*sum(x*y for x, y in zip(d, roots))
    phase = (phase+D) % (2*D) - D
    z = (phase*pi_int)//D
    assert abs(z) <= 4*D
    term = cosine = D
    sine = 0
    for j in range(1, 44):
        term = (term*z)//(D*j)
        signed = -term if j % 4 >= 2 else term
        if j % 2:
            sine += signed
        else:
            cosine += signed
    return cosine, sine


def support():
    nodes = list(map(int, Path(__file__).with_name("levels.txt").read_text().split()))
    assert len(set(nodes)) == len(nodes) == 238
    assert nodes == sorted(nodes) and nodes[0] == 15 and nodes[-1] == 1100
    return nodes


def fixed_matrix(nodes):
    # Every column corresponds to lambda=(i/50)^2. Rows after the first
    # contain 117 cosines, 117 sines and the three initial moment constraints.
    pi_int = pi_fixed()
    diffs = differences()
    assert 4**44*D < factorial(44)
    assert 4*6*TURNS + 2 + 44*81 + 1 < ERROR
    columns = []
    for i in nodes:
        roots = [isqrt((i*i+2500*k)*D*D)//50 for k in K]
        for k, r in zip(K, roots):
            assert 2500*r*r <= (i*i+2500*k)*D*D < 2500*(r+1)**2
        cosines, sines = zip(*(trig(d, roots, pi_int) for d in diffs))
        mean_difference = sum(x*y for x, y in zip([16, -35, 24, -5], roots))//40
        second = (D*(i*i-136*2500))//(2500*136)
        first = (2*roots[0]+3*roots[2]-65*D)//65
        columns.append([D, *cosines, *sines, mean_difference, second, first])
    return list(map(list, zip(*columns, strict=True)))


def certify():
    nodes = support()
    matrix = fixed_matrix(nodes)
    n = len(nodes)
    assert len(matrix) == n
    # Floating point is used only to propose an integer matrix L.
    guess = np.linalg.inv(np.array(matrix, dtype=float)/D)
    L = [[round(INV*float(x)) for x in row] for row in guess]
    assert all(type(x) is int for row in L+matrix for x in row)
    # Python's integers are unbounded. This dot product uses only ints.
    cols = list(zip(*matrix, strict=True))
    residual = 0
    for i, row in enumerate(L):
        total = n*ERROR*sum(map(abs, row))
        for j, col in enumerate(cols):
            dot = sum(x*y for x, y in zip(row, col, strict=True))
            total += abs(dot - (INV*D if i == j else 0))
        residual = max(residual, total)
    radius = F(residual, INV*D)
    assert radius < F(1, 10**7)
    approx = [F(row[0], INV) for row in L]
    delta = max(map(abs, approx))*radius/(1-radius)
    assert delta < F(1, 10**8)
    assert min(approx)-delta > F(1, 10000)
    assert max(approx)+delta < F(14, 1000)
    return nodes, matrix, radius, delta, approx


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    nodes, _, radius, delta, approx = certify()
    print("19 words, 117 difference classes, 238 distinct support levels.")
    print("Fixed-point inverse residual upper bound < 1e-7.")
    print("Component error bound < 1e-8. All exact weights strictly between 0.0001 and 0.014.")
