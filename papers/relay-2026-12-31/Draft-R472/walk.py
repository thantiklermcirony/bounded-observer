"""R472. Check a complete 20-state walk using NumPy alone.

Use eigenphases of U itself, and exp(-i H) for Hamiltonian evolution.
The same onsite encoder is used at every momentum and at every time.
No projections, observations or reinitializations occur between periods.
"""
from itertools import product

import numpy as np


PI = np.pi
I2 = np.eye(2, dtype=complex)
I4 = np.eye(4, dtype=complex)
I20 = np.eye(20, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1, -1])
GAMMA = np.array([np.kron(X, I2), np.kron(Y, I2),
                  np.kron(Z, X), np.kron(Z, Y)])
CHI = GAMMA[0] @ GAMMA[1] @ GAMMA[2] @ GAMMA[3]
DIRAC = -1j * CHI @ GAMMA
SPEED = 1 / (8 * np.sqrt(3))
V = np.kron(np.array([2, 1, 1, 1, 1])[:, None] / np.sqrt(8), I4)
P = V @ V.conj().T
R = np.exp(-1j*PI/4)*P + np.exp(1j*PI/4)*(I20-P)
PHASE = np.exp(-1j*PI/3)


def check(a, b, tol=2e-11):
    err = np.max(np.abs(a - b))
    assert err < tol, err
    return err


def matrix(q):
    """Build the full walk and independently check its compression."""
    s = np.zeros_like(I20)
    s[:4, :4] = CHI
    total = np.zeros_like(I4)
    for j, (angle, g) in enumerate(zip(q, GAMMA), 1):
        rotation = np.cos(angle)*I4 + 1j*np.sin(angle)*g
        idx = slice(4*j, 4*j+4)
        s[idx, idx] = -CHI @ rotation
        total += rotation
    check(s, s.conj().T)
    check(s @ s, I20)
    h = V.conj().T @ s @ V
    check(h, CHI @ (4*I4-total)/8)
    a = radius(q)
    check(h @ h, a*a*I4)
    check(np.linalg.eigvalsh(h), a*np.array([-1, -1, 1, 1]))
    u = PHASE * (R @ (I20 + 1j*s)) / np.sqrt(2)
    check(u.conj().T @ u, I20)
    return u, s


def radius(q):
    """r/8 from the scalar formula. The half-angle form avoids cancellation."""
    x = 2*np.sin(np.asarray(q)/2)**2
    cross = sum(x[i]*x[j] for i in range(4) for j in range(i))
    return np.sqrt(2*(x.sum()+cross))/8


def spectrum(q):
    a = radius(q)
    predicted = [PI/6]*6 + [-PI/3]*6
    for h in (-a, a):
        theta = np.arccos(np.clip((1+h)/2, -1, 1))
        for sign in (-1, 1):
            predicted.extend([sign*theta-PI/3]*2)
    actual = np.sort(np.angle(np.linalg.eigvals(matrix(q)[0])))
    check(actual, np.sort(predicted))
    return actual


def spectral_tests():
    rng = np.random.default_rng(472)
    for q in rng.uniform(-PI, PI, (100, 4)):
        spectrum(q)
    print("100 generic momenta passed the full 20-eigenphase check")
    print("corners   count   r/8   multiplicities at 0, pi/6, -pi/3, -2pi/3, -5pi/6")
    for count in range(5):
        rows = []
        for bits in product((0, 1), repeat=4):
            if sum(bits) != count:
                continue
            q = PI*np.array(bits)
            check(radius(q), count/4)
            angles = spectrum(q)
            refs = PI*np.array([0, 1/6, -1/3, -2/3, -5/6])
            rows.append(tuple(int(np.count_nonzero(abs(angles-x) < 1e-9)) for x in refs))
        expected = {0: (4, 6, 6, 4, 0), 4: (0, 8, 10, 0, 2)}
        assert all(r == expected.get(count, (0, 6, 6, 0, 0)) for r in rows)
        print(f"{count} pi     {len(rows):4d}   {count/4:.2f}   {rows[0]}")

    # The closest phase to zero is the positive-angle branch with negative h.
    # Check the predicted minimum and its unique spatial location on a grid.
    grid = (0, PI/4, -PI/4, PI/2, -PI/2, PI)
    print("mu         rest r/8   predicted gap   grid gap (216 spatial modes)")
    for mu in (0, .05, -.05, .7, PI/2, PI):
        a = abs(np.sin(mu/2))/4
        gap = np.arccos((1-a)/2) - PI/3
        distances = np.array([min(abs(spectrum((*k, mu))))
                              for k in product(grid, repeat=3)])
        check(distances[0], gap)
        assert distances[1:].min() > gap + 1e-8
        print(f"{mu:9.6f}  {a:.7f}   {gap:.10f}    {distances.min():.10f}")


def encoder():
    """At zero, (V, S(0)V) are orthonormal blocks. Select the +pi/3 root."""
    u0, s0 = matrix(np.zeros(4))
    check(V.conj().T @ s0 @ V, 0)
    ratio = (np.sqrt(2)*np.exp(1j*(PI/3+PI/4))-1)/1j
    e = (V + ratio*s0 @ V)/np.sqrt(1+abs(ratio)**2)
    check(e.conj().T @ e, I4)
    check(u0 @ e, e)
    for j in range(4):
        ds = np.zeros_like(I20)
        block = slice(4*(j+1), 4*(j+2))
        ds[block, block] = -1j*CHI @ GAMMA[j]
        du = PHASE * (R @ (1j*ds)) / np.sqrt(2)
        check(1j*e.conj().T @ du @ e, SPEED*DIRAC[j])
    return e


def limit(p):
    length = np.linalg.norm(p)
    axis = np.tensordot(p/length, DIRAC, axes=1)
    return np.cos(length*SPEED)*I4 - 1j*np.sin(length*SPEED)*axis


def propagation():
    e = encoder()
    # The spatial momenta fit a periodic cube of integer side 6N. Every mode
    # has the same fourth phase 2/N. Parseval bounds any packet on these modes.
    modes = np.array([[0, 0, 0, 2], [1, -2, 3, 2],
                      [-3, 1, 0, 2], [4, -3, -2, 2]], float)
    modes[:, :3] *= PI/3
    print(f"four compressed derivatives passed, speed {SPEED:.10f}")
    print("q=p/N in a cube of side 6N, fourth phase 2/N")
    print("maximum operator error over four modes and all input spinors")
    print("periods     full error    N * error   outside encoder norm")
    for n in (25, 50, 100, 200, 400, 800, 1600):
        error = outside = 0.
        for p in modes:
            u, _ = matrix(p/n)
            result = np.linalg.matrix_power(u, n) @ e
            check(result.conj().T @ result, I4)
            error = max(error, np.linalg.norm(result-e @ limit(p), 2))
            outside = max(outside, np.linalg.norm(result-e @ (e.conj().T @ result), 2))
        # Numerical regression threshold for these modes and period counts.
        assert n*error < 5 and outside <= error + 1e-11
        print(f"{n:7d}   {error:.9f}   {n*error:.7f}   {outside:.9f}")


if __name__ == "__main__":
    for family in (GAMMA, DIRAC):
        for j, a in enumerate(family):
            check(a, a.conj().T)
            for k, b in enumerate(family):
                check(a @ b + b @ a, 2*I4 if j == k else 0)
    check(CHI, CHI.conj().T)
    check(CHI @ CHI, I4)
    check(V.conj().T @ V, I4)
    spectral_tests()
    propagation()
