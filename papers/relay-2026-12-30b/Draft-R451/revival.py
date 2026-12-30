"""Finite read schedules for the two-frequency example in Revival.md."""
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.linalg import expm


def check(ok):
    if not ok:
        raise ArithmeticError("failed revival comparison")


pi = np.pi
eye = np.eye(4)
blank = eye[:, [0, 2]]
lit = eye[:, [1, 3]]
j = np.array([[0., -1.], [1., 0.]])


def experiment(n, T, K):
    # Basis = (+ ready, + orthogonal, - ready, - orthogonal).
    # Dimensionless time is M times physical time.
    M = pi*(3*n+1)/(2*(1-T))
    k = K/M
    X = np.kron(np.array([[0., 1.], [1., 0.]]), np.eye(2))
    C = np.array([[0., 0., 0., 0.], [0., 1., 0., 0.],
                  [0., 0., 2., -1.], [0., 0., -1., 2.]])
    G = C+k*X

    def U(t):
        return expm(-1j*t*G)

    def A(t):
        return blank.T @ U(t) @ blank

    warm = U(T*M) @ eye[:, 0]
    y0 = blank.T @ warm
    first = np.linalg.norm(lit.T @ warm)**2
    check(first <= (2*k)**2 + 1e-12)
    free = A(pi)
    r = n*n
    step = A(pi/(2*r))
    rapid = np.linalg.matrix_power(step, r)
    compressed = expm(-1j*pi/2*(blank.T @ G @ blank))
    check(np.linalg.norm(rapid-compressed, 2) <= 3/r + 1e-8)
    cycle = rapid @ free
    check(np.linalg.norm(cycle-np.eye(2)-k*j/3, 2)
          <= 12*k*k + 3/r + 1e-8)
    y = np.linalg.matrix_power(cycle, n) @ y0
    before = 1-np.vdot(y, y).real
    z = U(pi/2) @ blank @ y
    last = np.linalg.norm(lit.T @ z)**2
    any_lit = 1-np.linalg.norm(blank.T @ z)**2
    check(abs(any_lit-before-last) < 1e-11)
    check(-1e-7 <= first <= before+1e-7 <= any_lit+2e-7 <= 1+3e-7)
    if n <= 16:
        yy = y0
        for _ in range(n):
            yy = free @ yy
            for _ in range(r):
                yy = step @ yy
        check(np.linalg.norm(yy-y) <= 1e-11)
    return first, before, last, any_lit


if __name__ == "__main__":
    T = .7
    print("Two-frequency detector. No source events. First read T=0.7, last read 1.")
    print("Each cycle uses one free step and n^2 short steps, reading after each.")
    print("Last means the final read is the first light. Earlier includes the T read.")
    for theta in (pi/4, pi/2):
        K = 9*pi*theta/(2*(1-T))
        target = np.sin(theta)**2
        print(f"K = {K:.6f}   limiting last and any probabilities = {target:.6f}")
        print("    n       reads     first      earlier       last        any")
        for n in (8, 16, 32, 64, 128, 256, 512, 1024, 2048):
            v = experiment(n, T, K)
            print(f"{n:5d} {2+n*(1+n*n):11d}  " + "  ".join(f"{x:9.7f}" for x in v))
        check(v[0] < 1e-4 and v[1] < .03)
        check(abs(v[2]-target) < .03 and abs(v[3]-target) < .03)
    print("Finite matrix tests passed. Numerical examples only.")
