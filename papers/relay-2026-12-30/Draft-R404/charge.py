"""Charge.md. Closed fixed-charge probes and exact binomial thresholds.

Python 3.11 and NumPy. Run with assertions enabled. No physical data.
"""

from fractions import Fraction
from math import asin, cos, pi, sin, sqrt

import numpy as np


def adj(a):
    return a.conj().T


def check(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=3e-12)


def kron(*args):
    a = np.array(1.)
    for b in args:
        a = np.kron(a, b)
    return a


def proj(x):
    return np.outer(x, x.conj())


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Y = np.array([[0., -1j], [1j, 0.]])
Z = np.diag([1., -1.])
Q = (I+Y)/2
U = I/sqrt(3)-1j*sqrt(2/3)*Y
s = np.array([0., 1., -1., 0.])/sqrt(2)
check((kron(Q, I)+kron(I, Q)) @ s, s)
check(Q @ U, U @ Q)


def act(gate, state, *sites):
    """System order A R P S H. Qubits precede the four-level hidden memory."""
    order = list(sites) + [j for j in range(5) if j not in sites]
    shape = (2, 2, 2, 2, 4)
    perm = state.reshape(shape).transpose(order)
    y = gate @ perm.reshape(len(gate), -1)
    return y.reshape(perm.shape).transpose(np.argsort(order)).ravel()


def pulse(epsilon):
    # The two intertwiners have orthogonal ranges, each of dimension two.
    e = np.eye(4)
    L = kron(I, e[:, 0, None])
    O = sum(kron(a, e[:, j, None]) for j, a in enumerate((X, Y, Z), 1))/sqrt(3)
    check(adj(O) @ O, I)
    check(adj(L) @ O, np.zeros((2, 2)))
    V = (np.eye(8) + (cos(epsilon)-1)*(L @ adj(L)+O @ adj(O))
         + sin(epsilon)*(O @ adj(L)-L @ adj(O)))
    D = np.eye(4, dtype=complex)
    tau = (X, Y, Z)
    for j, a in enumerate(tau, 1):
        for k, b in enumerate(tau, 1):
            D[j, k] = np.trace(a @ U @ b @ adj(U))/2
    check(kron(U, D) @ O, O @ U)
    H = np.zeros((4, 4), dtype=complex)
    H[1, 3] = 1j
    H[3, 1] = -1j
    charge = kron(Q, e) + kron(I, H)
    W = kron(U, D) @ V
    check(W @ adj(W), np.eye(8))
    check(charge @ W, W @ charge)
    own = kron(Q, e)
    assert np.linalg.norm(own @ W - W @ own) > .1
    return W, H


def protocol(gates):
    # Final projector on a pair. Its complement is the recorded error.
    def wrong(state, power, reference):
        target = kron(np.linalg.matrix_power(U, power), I) @ s
        M = np.eye(4) - proj(target)
        charge = kron(Q, I) + kron(I, Q)
        check(M @ charge, charge @ M)
        y = act(M, state, 0, reference)
        return np.vdot(y, y).real

    def check_sector(state):
        net = sum(act(Q, state, j) for j in range(4)) + act(H, state, 4)
        check(net, 2*state)
        check(np.vdot(state, state), 1)

    x = kron(s, s, np.eye(4)[:, 0])
    swap = np.eye(4)[[0, 2, 1, 3]]
    p = []
    for angle in gates:
        W, H = pulse(angle)
        check_sector(x)
        y = act(swap, x, 0, 2)
        check_sector(y)
        y = act(W, y, 0, 4)
        check_sector(y)
        p.append(wrong(y, 1, 3))
        x = act(W, x, 0, 4)
    check_sector(x)
    return np.array(p), wrong(x, len(gates), 1)


def separate_test(rng, d, n):
    # Work in the visible charge eigenbasis. The target phases are removed.
    def random_unitary():
        z = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
        return np.linalg.qr(z)[0]

    a = b = np.eye(d)[:, 0]
    p = 0.
    for step in range(n):
        w, v = random_unitary(), random_unitary()
        p += sum(np.linalg.norm((w-v) @ x)**2 for x in (a, b))/8
        a, b = w @ a, v @ b
        q = np.linalg.norm(a-b)**2/4
        upper = sin(min(pi/2, (step+1)*asin(sqrt(min(1., p/(step+1))))))**2
        assert q <= upper+1e-12
        z = asin(sqrt(min(1., q)))
        zstar = z if (step+1) % 2 == 0 else pi/2-z
        assert sin(z/(step+1))**2 - 1e-12 <= p/(step+1)
        assert p/(step+1) <= cos(zstar/(step+1))**2 + 1e-12


def sharp_range():
    # Negating one sector adds pi to the relative phase.
    for n in range(1, 13):
        for j in range(21):
            z = j*pi/40
            zstar = z if n % 2 == 0 else pi/2-z
            lower, upper = sin(z/n)**2, cos(zstar/n)**2
            for phase, target in ((2*z/n, lower), (pi+2*zstar/n, upper)):
                check(abs(1-np.exp(1j*phase))**2/4, target)
                check(abs(1-np.exp(1j*n*phase))**2/4, sin(z)**2)


def cdf(n, k, a, b):
    """Exact binomial CDF at k, with probability a/b."""
    term = (b-a)**n
    total = term
    for j in range(k):
        term, rest = divmod(term*(n-j)*a, (j+1)*(b-a))
        assert rest == 0
        total += term
    return Fraction(total, b**n)


if __name__ == '__main__':
    rng = np.random.default_rng(40404)
    for d in (1, 2, 3, 7):
        for _ in range(40):
            separate_test(rng, d, 10)
    sharp_range()
    print("Separate charge: 1600 prefix comparisons and 504 range endpoints passed.")
    for n in (2, 3, 4, 8):
        a = pi/(2*n)
        p, q = protocol([a]*n)
        check(q, 1)
        for j, value in enumerate(p):
            check(value, cos(j*a)**2*sin(a)**2 +
                  sin(j*a)**2*(1-((2+cos(a))/3)**2))
        print(f"Total charge, {n} equal pulses: p={p.mean():.9f}, q={q:.9f}, "
              f"separate minimum p for q=1 is {sin(a)**2:.9f}.")
    p, q = protocol([pi/4, pi/4])
    check(p.mean(), .5-sqrt(2)/18)
    check(4*p.mean()*(1-p.mean()), 79/81)
    print(f"Two equal pulses: p0={p[0]:.9f}, p1={p[1]:.9f}, "
          f"separate q ceiling at this p={4*p.mean()*(1-p.mean()):.9f}.")
    assert p.mean() < .4215
    z = (3+sqrt(73))/16
    opt, q = protocol([asin(z), pi/2-asin(z)])
    check(opt.mean(), .5*(1-4*z*z/9-4*z**3/9+8*z**4/9))
    check(q, 1)
    print(f"Two programmed pulses: p={opt.mean():.9f}, q={q:.9f}.")
    n, kp, km = 3500, 1540, 10
    high_p = cdf(n, kp, 459, 1000)
    low_q = cdf(n, km, 54, 10000)
    miss_p = 1-cdf(n, kp, 4225, 10000)
    miss_q = 1-cdf(n, km, 1, 1000)
    assert max(high_p, low_q) < Fraction(2, 100)
    assert miss_p+miss_q < Fraction(2, 100)
    print(f"Rejection tail bounds, high p={float(high_p):.9f}, "
          f"low q={float(low_q):.9f}.")
    print(f"Miss bounds, equal pulse example: p={float(miss_p):.9f}, "
          f"q={float(miss_q):.9f}, sum={float(miss_p+miss_q):.9f}.")
    print("Synthetic checks only. No sample data were taken.")
