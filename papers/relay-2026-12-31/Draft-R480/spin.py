"""R480. Uniform rank certificates for every complex spin in one active sector.
Python integers and signed 64-bit arrays for bounded finite-field operations.
Requires NumPy and the companion turn.py. Run with python -B spin.py.
"""
from itertools import combinations
from math import isqrt
import sys

import numpy as np

sys.dont_write_bytecode = True
from turn import channel

P = 65537
I = 256


def systems():
    """Two launch coefficients in the integral Gaussian model of turn.py."""
    (a, b), den, _, _, j, _ = channel(3, 4)
    assert (5*den) % P
    w = np.asarray((a + I*b) % P, dtype=np.int64)
    v = np.asarray(j % P, dtype=np.int64)
    states, rules = [], []

    def block(x, y):
        z = np.zeros_like(x)
        return np.stack((np.r_[y, z], np.r_[z, x], np.r_[x, -y]), axis=1)

    for _ in range(14):
        x, y, u, v1 = v.T
        states.append(np.stack((v[:, :2], v[:, 2:])))
        rules.append(np.stack((block(x, y), block(u, v1))))
        v = (w @ v) % P
    return np.concatenate(states, axis=2) % P, np.concatenate(rules, axis=2) % P


def det(matrix):
    """Row elimination modulo P. No floating point operations."""
    a = matrix % P
    n = len(a)
    assert a.shape == (n, n) and a.dtype == np.int64
    d = 1
    for j in range(n):
        if not a[j, j]:
            nz = np.flatnonzero(a[j:, j])
            if not len(nz):
                return 0
            u = j + nz[0]
            a[[j, u]] = a[[u, j]]
            d = -d
        t = int(a[j, j])
        d = d*t % P
        if j+1 < n:
            row = a[j, j+1:]*pow(t, -1, P) % P
            a[j+1:, j+1:] = (a[j+1:, j+1:] - np.outer(a[j+1:, j], row)) % P
    return d


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def evaluate(f, x):
    v = 0
    for a in reversed(f):
        v = (a + x*v) % P
    return v


def pencil(pair):
    """Interpolate det(A+zB) of a square pair, coefficients in increasing order."""
    a, b = pair
    n = len(a)
    vals = [det(a+j*b) for j in range(n+1)]
    f = [0]*(n+1)
    basis = [1]
    d = vals
    for j in range(n+1):
        for i, c in enumerate(basis):
            f[i] = (f[i]+c*d[0]) % P
        d = [(v-u)*pow(j+1, -1, P) % P for u, v in zip(d, d[1:])]
        basis = [(u-j*v) % P for u, v in zip([0]+basis, basis+[0])]
    # Degree <= n. Agreement at n+1 points suffices independently of interpolation.
    assert vals == [evaluate(f, j) for j in range(n+1)]
    assert f[-1] == det(b) != 0
    assert evaluate(f, -I) == det(a-I*b)
    return f


def gcd_degree(a, b):
    while b:
        a = a.copy()
        inv = pow(b[-1], -1, P)
        while len(a) >= len(b):
            j = len(a)-len(b)
            c = inv*a[-1] % P
            for i, u in enumerate(b):
                a[j+i] = (a[j+i]-c*u) % P
            trim(a)
        a, b = b, a
    return len(a)-1


def pair_test(matrix, offset):
    """Two maximal minors with consecutive columns. Transpose first if tall."""
    if matrix.shape[1] > matrix.shape[2]:
        matrix = matrix.transpose(0, 2, 1)
    n = matrix.shape[1]
    f = pencil(matrix[:, :, :n])
    g = pencil(matrix[:, :, offset:offset+n])
    assert gcd_degree(f, g) == 0
    return n


def scalar(states, t):
    # Extra equation testing the top left entry of K V_t.
    a = states[:, :, 2*t:2*t+1]
    return np.concatenate((a, np.zeros_like(a)), axis=1)


def certify():
    assert all(P % j for j in range(2, isqrt(P)+1))
    assert (I*I+1) % P == 0
    # 20-entry matrix products, modular elimination, interpolation arguments.
    assert (I+50)*P*P < (1 << 63)
    states, constraints = systems()
    rows = [("S9", states[:, :, :18], 1, 18),
            ("S11", states[:, :, :22], 1, 20),
            ("H13", constraints[:, :, :39], 1, 39),
            ("H14", constraints, 2, 40)]
    print("prime", P, "image of i", I)
    for name, pair, offset, target in rows:
        assert pair_test(pair, offset) == target
        print(name, "rank", target, "two full-degree minors, gcd degree 0")
    for t in range(12):
        pair = np.concatenate((constraints[:, :, :36], scalar(states, t)), axis=2)
        assert pair_test(pair, 1) == 37
    print("H12 plus each single-age amplitude column, all 12 ranks 37")

    fs = [pencil(states[:, :, :20])]
    for t in range(13):
        pair = np.concatenate((constraints[:, :, :39], scalar(states, t)), axis=2)
        fs.append(pencil(pair))
    for f in fs:
        derivative = [(j*c) % P for j, c in enumerate(f) if j]
        assert gcd_degree(f, derivative) == 0
        assert all((f[0], f[-1], evaluate(f, -I)))
    for f, g in combinations(fs, 2):
        assert gcd_degree(f, g) == 0
    print("S10 and 13 augmented H13 determinants, degrees", [len(f)-1 for f in fs])
    print("14 squarefree, 91 coprime pairs, all three named spins outside the roots")
    print("exceptional rays, S10 20, H13 single-age zeros 520, no overlap")

    both6 = np.hstack(constraints[:, :, :18])
    both7 = np.hstack(constraints[:, :, :21])
    assert det(both7[:, :40]) == 55235
    amplitudes = [np.hstack(scalar(states, t)) for t in range(6)]
    values = [det(np.hstack((both6, a, b))) for a, b in combinations(amplitudes, 2)]
    assert len(values) == 15 and all(values)
    print("both spin inputs, H7 leading 40-column determinant", det(both7[:, :40]))
    print("both spin inputs, H6 plus any two age pairs, 15 determinants", values)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    certify()
