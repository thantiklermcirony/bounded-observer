"""R481. Exact rank witnesses for the fixed spin launch and two clock phases.

Run python -B spin.py with NumPy and the R480 companion directory.
"""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import isqrt
import os
from pathlib import Path
import sys

for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"
import numpy as np

sys.dont_write_bytecode = True
parent = Path(__file__).resolve().parent.parent
previous = parent / "Draft-R480"
if not (previous / "spin.py").is_file():
    previous = parent / "R480-probe"
sys.path.insert(0, str(previous))
spec = spec_from_file_location("spin480", previous / "spin.py")
old = module_from_spec(spec)
spec.loader.exec_module(old)
P, I = old.P, old.I
Z = (5+12*I)*pow(13, -1, P) % P


def launches():
    (a, b), den, _, _, v, _ = old.channel(3, 4)
    assert 5*den % P
    w = np.asarray((a+I*b) % P, dtype=np.int64)
    v = np.asarray(v, dtype=np.int64)
    out = []
    for _ in range(27):
        out.append(np.stack((v[:, :2], v[:, 2:])))
        v = w @ v % P
    return out


def matrices(states, times, clock=False):
    """Two spin coefficients. Group constraints by type, then by age."""
    vs = []
    for t in times:
        v = states[t]
        if clock:
            v = np.concatenate((v, v*pow(Z, t, P) % P), axis=1)
        vs.append(v)
    s = np.concatenate(vs, axis=2)
    a, b = s[:, :, ::2], s[:, :, 1::2]
    blank = np.zeros_like(a)
    h = np.block([[b, blank, a], [blank, a, -b]])
    c = np.concatenate((a, blank), axis=1)
    return h, c


def augment(h, c, t):
    return np.concatenate((h, c[:, :, t:t+1]), axis=2)


def without(n, skip):
    return [t for t in range(n) if t != skip]


def check_pure(states):
    h, c = matrices(states, range(26), clock=True)
    for t in range(26):
        assert old.pair_test(augment(h, c, t), 1) == 79
    h, _ = matrices(states, range(27), clock=True)
    assert old.pair_test(h, 1) == 80
    print("joint H26 plus one scalar, all 26 ranks 79. H27 rank 80")

    for skip in range(15):
        h, _ = matrices(states, without(15, skip))
        assert old.pair_test(h, 2) == 40
    print("first measurement, all 15 single deletions give rank 40")

    h, c = matrices(states, range(0, 24, 2))
    for t in range(12):
        assert old.pair_test(augment(h, c, t), 1) == 37
    h, _ = matrices(states, range(0, 26, 2))
    assert old.pair_test(h, 1) == 39
    h, _ = matrices(states, range(0, 28, 2))
    assert old.pair_test(h, 2) == 40
    print("stride 2 H12 plus one scalar, all 12 ranks 37. H13 rank 39. H14 rank 40")
    print("all rank pairs above use full-degree minors with gcd degree 0")

    fs = []
    for step in (1, 2):
        h, c = matrices(states, range(0, 13*step, step))
        for t in range(13):
            f = old.pencil(augment(h, c, t))
            derivative = [(j*x) % P for j, x in enumerate(f) if j]
            assert old.gcd_degree(f, derivative) == 0
            assert all((f[0], f[-1], old.evaluate(f, -I)))
            fs.append(f)
    for f, g in combinations(fs, 2):
        assert old.gcd_degree(f, g) == 0
    print("strides 1 and 2 at 13, 26 squarefree degree-40 minors, 325 coprime pairs")
    print("520 single-age zeros per stride, disjoint, all three named spins clear")

    h, c = matrices(states, without(14, 1))
    for t in (0, 12):
        # Indices 0 and 12 in this retained list represent ages 0 and 13.
        f = old.pencil(augment(h, c, t))
        assert old.gcd_degree(f, fs[t]) == 0
    print("first measurement at 14, deleting age 1 covers both endpoint exceptions")


def check_both(states):
    def leading(h):
        d = old.det(np.hstack(h)[:, :h.shape[1]])
        assert d
        return d

    h, c = matrices(states, range(13), clock=True)
    ds = [old.det(np.hstack(augment(h, c, t))) for t in range(13)]
    assert all(ds)
    print("both spins, joint H13 with both scalars at one age", ds)
    h, _ = matrices(states, range(14), clock=True)
    print("both spins, joint H14 leading determinant", leading(h))

    ds = [leading(matrices(states, without(8, skip))[0]) for skip in range(8)]
    print("both spins, first measurement at 8, each single deletion", ds)

    h, c = matrices(states, range(0, 12, 2))
    ds = [old.det(np.hstack(np.concatenate((h, c[:, :, [a, b]]), axis=2)))
          for a, b in combinations(range(6), 2)]
    assert all(ds)
    print("both spins, stride 2 H6 with both scalars at any two ages", ds)
    h, _ = matrices(states, range(0, 14, 2))
    print("both spins, stride 2 H7 leading determinant", leading(h))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    assert P == 65537 and all(P % j for j in range(2, isqrt(P)+1))
    assert I == 256 and (I**2+1) % P == 0
    assert (I+81)*P**2 < (1 << 63)
    assert len({pow(Z, t, P) for t in range(27)}) == 27
    print("prime", P, "i", I, "clock", Z, "distinct first 27 powers")
    states = launches()
    check_pure(states)
    check_both(states)
    print("last windows, measured / joint / parity")
    print("known pure, average 14 26 27, every age 14 26 26 (24 on 520 rays)")
    print("mixed or common, average 7 13 13, every age 7 13 12")
