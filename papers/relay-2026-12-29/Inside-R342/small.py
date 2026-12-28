"""One fixed phase step and an exact finish time in dimension 2N+1.

Run python -B small.py PATH_TO_R341.  This is a floating-point check of
the frozen schedules, not a new fit. Each trace gets a separate machine.
We check the polynomial coefficients as well as all printed phase rows.
The readout is fixed at construction. Nothing is assumed about reuse.
"""
import csv
import os
from pathlib import Path
import sys

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np


TOL = 2e-12
NAMES = ("MQC_L1_q1", "MQC_L1_q2", "MQC_L1_q3",
         "MQC_L2_para", "MQC_L2_seq", "MQC_L3_para", "MQC_L3_seq", "Bao60")


def near(a, b):
    assert np.max(np.abs(a-b)) < TOL


def schedules(root):
    rows = {name: [] for name in NAMES}
    with (root/"gates.csv").open(newline="", encoding="utf8") as stream:
        data = csv.reader(stream)
        assert next(data) == ["trace", "step", "a_real", "a_imag", "b_real", "b_imag"]
        for name, j, ar, ai, br, bi in data:
            assert int(j) == len(rows[name])
            rows[name].append([complex(float(ar), float(ai)), complex(float(br), float(bi))])
    for name, seq in rows.items():
        assert len(seq) >= 2
        z = np.asarray(seq)
        norm = np.linalg.norm(z, axis=1)
        near(norm, 1)
        yield name, z/norm[:, None]


def machine(seq):
    """Return launch x, fixed U and Q, finish embedding F, and readout R.

    The first N consecutive pairs carry the qubit before steps 1,...,N.
    Q has the specified rank-one projector on each pair. U sends each
    pair to the next, the last pair into F, and the extra vector c to x.
    F reuses the unused direction y in the launch pair. The two columns
    of F encode outcomes 0 and 1. R maps these to the last two coordinates.
    """
    n = len(seq)-1
    d = 2*n+1
    basis = np.eye(d, dtype=complex)
    first, c = basis[:, :2], basis[:, -1]
    a, b = seq[0]
    x = first @ seq[0]
    y = first @ np.array([-b.conjugate(), a.conjugate()])
    F = np.column_stack((y, c))
    U = np.column_stack((basis[:, 2:-1], F, x))
    Q = np.zeros((d, d), dtype=complex)
    for j, axis in enumerate(seq[1:]):
        block = slice(2*j, 2*j+2)
        Q[block, block] = np.outer(axis, axis.conj())
    R = np.column_stack((x, basis[:, 2:-1], F)).conj().T
    near(U.conj().T @ U, basis)
    near(Q.conj().T, Q)
    near(Q @ Q, Q)
    near(R.conj().T @ R, basis)
    near(R @ F, basis[:, -2:])
    near(R @ x, basis[:, 0])
    return x, U, Q, F, R


def check(name, seq, root):
    phi, means, errors = np.loadtxt(root/(name+".csv"), delimiter=",", skiprows=1).T
    assert np.all(errors > 0)
    x, U, Q, F, R = machine(seq)
    n, d = len(seq)-1, len(x)
    eye = np.eye(d)
    p0, p1 = (np.outer(v, v.conj()) for v in F.T)
    finish = p0+p1
    wait = eye-finish
    for P in (p0, p1, finish, wait):
        near(P.conj().T, P)
        near(P @ P, P)
    near(p0 @ p1, 0)
    near(F @ F.conj().T, finish)
    near(R[-2:].conj().T @ R[-2:], finish)

    # Coefficient columns for V(z)^t x with V(z)=U(I-Q+zQ)=A+zB.
    # Neither the update matrix nor the finish test changes with the step.
    A, B = U @ (eye-Q), U @ Q
    near(A.conj().T @ A+B.conj().T @ B, eye)
    near(A.conj().T @ B, 0)
    coeff = x[:, None]
    z = np.exp(1j*phi)
    actual = np.tile(coeff, (1, len(phi)))
    direct = actual[:2].copy()
    for t, axis in enumerate(seq[1:]):
        near(finish @ coeff, 0)
        near(finish @ actual, 0)
        nxt = np.zeros((d, t+2), dtype=complex)
        nxt[:, :-1] = A @ coeff
        nxt[:, 1:] += B @ coeff
        coeff = nxt
        actual = A @ actual + (B @ actual)*z
        direct += axis[:, None]*((z-1)*(axis.conj() @ direct))
        near(np.sum(np.abs(actual)**2, axis=0), 1)
        near(actual, coeff @ (z**np.arange(t+2)[:, None]))
        if t+1 < n:
            near(actual[2*t+2:2*t+4], direct)

    # Hard completion for both extremes and every other coefficient.
    near(wait @ coeff, 0)
    near(wait @ actual, 0)
    ends = np.linalg.norm(coeff[:, [0, -1]], axis=0)
    assert min(ends) > 1e-8
    near(np.vdot(coeff[:, 0], coeff[:, -1]), 0)
    read = R @ actual
    near(read[:-2], 0)
    near(read[-2:], direct)
    prob = np.abs(read[-2])**2
    near(np.sum(abs(p0 @ actual)**2, axis=0), prob)
    near(np.sum(abs(p1 @ actual)**2, axis=0), 1-prob)
    ratio = max(np.abs(prob-means)/errors)
    assert ratio < 3
    print(f"{name:14} {len(phi):4d} {n:3d} {d:4d}  {min(ends):.7f}     {ratio:8.5f}")
    return len(phi)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run with assertions enabled: python -B small.py PATH_TO_R341")
    source = Path(sys.argv[1])
    print("Trace          rows   N    D  min end norm  max bars")
    count = sum(check(name, seq, source) for name, seq in schedules(source))
    assert count == 273
    print("Eight machines, 273 printed rows. Each has D=2N+1.")
    print("Verified fixed U, Q, readout and projectors. Coefficient and phase checks within 2e-12.")
    print("Zero finish before N, certain finish at N. No reset tested.")
