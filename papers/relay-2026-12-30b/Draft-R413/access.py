"""Access.md. Independent synthetic checks. Python 3.11 and NumPy."""
from fractions import Fraction
from itertools import product
from math import sqrt

import numpy as np


def adj(a):
    return a.conj().T


def check(a, b):
    np.testing.assert_allclose(a, b, rtol=0., atol=2e-12)


def norm(a):
    return np.linalg.norm(a, 2)


def echoes():
    # An ordinary positive two-atom return. The small weight can hide gain
    # through any chosen finite depth. All numbers in this test are exact.
    tolerance = Fraction(1, 10**6)
    gain = 10**9
    for depth in range(1, 21):
        weight = tolerance / gain**depth
        assert 0 < weight < 1
        for j in range(1, depth+1):
            assert 0 < weight * gain**j <= tolerance
        assert weight * gain**(depth+1) == 1000
    print("Positive rivals through depths 1 to 20. Error <= 1e-6, next error 1000.")

    # Trace multiplicity gives the top eigenspace mass at least 1/d.
    for d in range(2, 20):
        B = np.diag([1.44]+[.64]*(d-1))
        mean = np.trace(B)/d
        variance = np.trace(B @ B)/d - mean**2
        check(mean + sqrt((d-1)*variance), 1.44)
    print("Two echo moments give the exact norm squared on 18 extremal spectra.")


def prefix():
    # X and Y self-adjoint. The same depth-two returns allow either
    # extremum at XYX. Theta 2 exceeds both the ceiling and the norm bound.
    u = np.array([.5, .5])
    v = np.array([.5, 0.])
    X = np.zeros((3, 3))
    X[0, 1:] = X[1:, 0] = u
    J = np.eye(3)[:, 0]
    D = np.column_stack([J, np.r_[0., u], np.r_[0., v]])
    G = adj(D) @ D
    for theta in (-1., 0., 1., 2.):
        Y = np.zeros((3, 3))
        Y[0, 1:] = Y[1:, 0] = v
        Y[1:, 1:] = theta*(np.eye(2)-np.outer(v, v))
        check(np.column_stack([J, X @ J, Y @ J]), D)
        check(J @ X @ Y @ X @ J, theta*7/16)
        for i, j, k in product([np.eye(3), X, Y], repeat=3):
            assert abs(J @ i @ j @ k @ J) <= 1
        for T in (X, Y):
            B = adj(D) @ T @ D
            block = np.block([[G, B], [adj(B), G]])
            least = np.linalg.eigvalsh(block)[0]
            if theta == 2 and T is Y:
                assert least < -.01
            else:
                assert least > -1e-12
    print("Identical depth-two returns. XYX reaches both -7/16 and +7/16.")
    print("XYX = 7/8 passes scalar bounds through depth three and fails the block test.")


def lift(T, r, length):
    # Complete each singular value below one by a two-coordinate rotation.
    # The last r slots supply the new inputs. Shift the other slots forward.
    n = len(T)
    left, values, right = np.linalg.svd(T)
    block = np.eye(n+r, dtype=complex)
    small = np.flatnonzero(values < 1-1e-12)
    assert len(small) <= r and max(values) <= 1+1e-12
    for k, i in enumerate(small):
        a = values[i]
        b = sqrt(1-a*a)
        pos = [i, n+k]
        block[np.ix_(pos, pos)] = [[a, -b], [b, a]]
    block[:n] = left @ block[:n]
    block[:, :n] = block[:, :n] @ right
    size = n+length*r
    U = np.zeros((size, size), dtype=complex)
    U[:n+r, :n] = block[:, :n]
    U[:n+r, -r:] = block[:, n:]
    U[n+r:, n:-r] = np.eye((length-1)*r)
    check(adj(U) @ U, np.eye(size))
    return U


def words():
    rng = np.random.default_rng(413)
    n, r, length = 3, 2, 4
    size = n+length*r
    def unitary():
        z = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
        return np.linalg.qr(z)[0]
    A = unitary() @ np.diag([1., .8, .3]) @ unitary()
    B = unitary() @ np.diag([1., 1., .6]) @ unitary()
    assert norm(A @ B-B @ A) > .1
    T = [A, adj(A), B, adj(B)]
    U = [lift(t, r, length) for t in T]
    J = np.eye(size, n)
    x = unitary()[:, 0]
    baseline = J @ x
    count = 0
    for k in range(1, length+1):
        for labels in product(range(len(T)), repeat=k):
            compressed, full = np.eye(n), J
            for s in labels:
                compressed = T[s] @ compressed
                full = U[s] @ full
            check(adj(J) @ full, compressed)
            # A coherent control selects idle or active on the same input.
            qubit = np.stack([baseline, full @ x])/sqrt(2)
            rho = qubit @ adj(qubit)
            check(2*rho[1, 0], np.vdot(x, compressed @ x))
            count += 1
    assert count == 340
    print(f"Four commands, {count} words, exact compression and interference in {size} levels.")
    check(norm(adj(J) @ adj(U[0]) @ U[0] @ J-adj(A) @ A), .91)
    check(norm(adj(J) @ U[1] @ U[0] @ J-adj(A) @ A), 0.)
    print("Reusing the full inverse gives error 0.91. Separate echo command passes.")

    # An approximate compression. Check the increment Gram lower bound.
    noisy = np.exp(.001j)*U[0]
    step = np.linalg.matrix_power
    V = np.hstack([step(noisy, j) @ J for j in range(length+1)])
    eps = max(norm(adj(J) @ step(noisy, j) @ J-step(A, j)) for j in range(1, length+1))
    threshold = length*eps*(1+norm(A))**2
    defect = np.eye(n)-adj(A) @ A
    assert 0 < threshold < .36
    rank = np.count_nonzero(np.linalg.eigvalsh(defect) > threshold)
    assert np.linalg.matrix_rank(V, tol=1e-9) == n+length*rank == size
    F = np.eye(n*(length+1))-np.kron(np.eye(length+1, k=1), A)
    target = np.kron(np.eye(length+1), defect)
    target[:n, :n] = np.eye(n)
    assert norm(adj(V @ F) @ (V @ F)-target) <= threshold+1e-12
    print("Perturbed four-step compression still requires at least 11 levels.")


def energy():
    # Visible levels 0,0,1. Initial register state has energy 0.
    # Joint energy one carries a five-cycle. All other levels stay put.
    levels = np.array([0, 0, 1])
    memory = np.array([0, 1, 1])
    H = np.diag((levels[:, None]+memory).ravel())
    J = np.kron(np.eye(3), np.eye(3)[:, :1])
    cycle = np.flatnonzero(np.diag(H) == 1)
    assert len(cycle) == 5
    U = np.eye(9)
    U[:, cycle] = U[:, np.roll(cycle, -1)]
    check(adj(U) @ U, np.eye(9))
    check(U @ H, H @ U)
    for j in range(1, 5):
        check(adj(J) @ np.linalg.matrix_power(U, j) @ J, np.diag([1, 1, 0]))
    check(adj(J) @ np.linalg.matrix_power(U, 5) @ J, np.eye(3))
    options = [(a, b) for a in range(1, 6) for b in range(6) if a+2*b >= 5]
    assert min(a+b for a, b in options) == 3
    assert min(a for a, b in options if b == 0) == 5
    print("Conserved energy. Register size 3 versus 5 if degenerate. First revival at 5.")
    print("Synthetic mathematics only. No apparatus measurements.")


if __name__ == "__main__":
    echoes()
    prefix()
    words()
    energy()
