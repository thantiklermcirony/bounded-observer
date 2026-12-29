"""R398. Four-state record, autonomous return and finite syndrome conveyor."""
from itertools import product
from math import pi, sqrt

import numpy as np


T = pi / 2
I = np.eye(2)
X = I[::-1]
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
kron = np.kron
H = -kron(X, X) / 2 - (kron(I, X) + kron(Y, Y)) / sqrt(2)
R, P = kron(Z, I), -kron(I, Y)
# Source sign +1 then -1 in the ordinary computational coordinates.
SOURCE = np.array([[1, 1], [-1j, 1j]]) / sqrt(2)


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=0)


def evolve(h):
    check(h, h.conj().T)
    e, u = np.linalg.eigh(h)
    return (u * np.exp(-1j * T * e)) @ u.conj().T, e


def core():
    old = -kron(X, I)/2 + (-kron(I, X) + kron(X, Z))/sqrt(2)
    cnot = np.eye(4)[[0, 1, 3, 2]]
    check(cnot @ old @ cnot, H)
    u, e = evolve(H)
    check(e, [-1.5, -.5, .5, 1.5])
    check(u.conj().T @ R @ u, P)
    check(u.conj().T @ P @ u, -R)
    for q in (R, P):
        q1 = u.conj().T @ q @ u
        q2 = u.conj().T @ q1 @ u
        middle = (q2 + q1 @ q2 @ q1) / 2
        check((q @ middle + middle @ q) / 2, -np.eye(4))
    print("Four levels, width*T/pi = 1.5, both interrupted means = -1.")
    for p in range(2):
        initial = kron(I[:, 0], SOURCE[:, p])
        mid = u @ initial
        check(abs(mid @ kron(I[:, p], SOURCE[:, 1]).conj())**2, 1)
        check(abs((u @ mid) @ kron(I[:, 1], SOURCE[:, 1-p]).conj())**2, 1)
        rho = np.outer(mid, mid.conj()).reshape(2, 2, 2, 2)
        rest = np.trace(rho, axis1=0, axis2=2)
        check(rest, (I + Y) / 2)
        out = u @ kron(np.diag([1., 0.]), rest) @ u.conj().T
        check(np.trace(out @ (np.eye(4) - (-1)**p * P) / 2), 1-p)
    print("Fair source, return success intact = 1, receiver reset = 1/2.")


# Word order 000 to 111. A syndrome of 1, 2 or 3 marks the odd bit.
FLIPS = (0, 4, 2, 1)


def decode(word):
    f = int(word.bit_count() >= 2)
    return f, FLIPS.index(word ^ (7*f))


def step(state):
    word, p, tape = state
    f, d = decode(word)
    return (7*p) ^ FLIPS[tape[-1]], 1-f, (d,) + tape[:-1]


def dense_tape(length):
    # Physical coordinates are three receiver bits, source, then L-1 slots.
    # Decoded coordinates are majority, source, syndrome and L-1 slots.
    n = 4**length
    tail = n//4
    states = list(product(range(8), range(2), product(range(4), repeat=length-1)))
    indices = {s: j for j, s in enumerate(states)}
    perm = []
    for j, (word, p, _) in enumerate(states):
        f, d = decode(word)
        perm.append((2*f+p)*n + d*tail + j % tail)
    assert sorted(perm) == list(range(4*n))
    shift = np.zeros((n, n))
    for s in range(n):
        shift[(s % 4)*tail + s//4, s] = 1
    powers = [np.linalg.matrix_power(shift, j) for j in range(length)]
    k_gen = np.zeros_like(shift, dtype=complex)
    for k in range(-(length//2), length-length//2):
        angle = 2*pi*k/length
        proj = sum(np.exp(1j*angle*j)*v for j, v in enumerate(powers))/length
        k_gen += angle*proj/T
    check(evolve(k_gen)[0], shift)
    joint = kron(H, np.eye(n)) + kron(np.eye(4), k_gen)
    physical = joint[np.ix_(perm, perm)]
    u, e = evolve(physical)
    check((e[-1]-e[0])*T/pi, 1.5 + 2*(length-1)/length)
    basis = kron(np.eye(8), kron(SOURCE, np.eye(tail)))
    actual = basis.conj().T @ u @ basis
    targets = [indices[step(s)] for s in states]
    check(abs(actual)**2, np.eye(4*n)[:, targets])
    majority = np.diag([(-1.)**decode(s[0])[0] for s in states])
    source = np.diag([(-1.)**s[1] for s in states])
    check(actual.conj().T @ majority @ actual, source)
    check(actual.conj().T @ source @ actual, -majority)
    print("L=%d dense constant generator, %d basis transitions matched." %
          (length, len(states)))


def histories(length):
    ticks = length-1
    count = 0
    for f, p, errors in product(range(2), range(2), product(FLIPS, repeat=ticks)):
        state = (7*f, p, (0,)*ticks)
        for mask in errors:
            w, s, tape = state
            state = step((w ^ mask, s, tape))
            f, p = p, 1-f
            assert state[:2] == (7*f, p)
        count += 1
    print("L=%d permutation, %d initial-state and fault histories, %d clean ticks." %
          (length, count, ticks))


def exhausted():
    state = (0, 0, (0, 0))
    for j, mask in enumerate([4, 0, 0, 2]):
        w, s, tape = state
        state = step((w ^ mask, s, tape))
        if j == 2:
            assert decode(state[0])[1] == 1
    assert state[1] == 1  # an undamaged four-tick cycle returns source bit 0
    print("L=3 faults on ticks 1 and 4, stale syndrome causes a wrong return.")


if __name__ == "__main__":
    core()
    dense_tape(3)
    histories(3)
    histories(5)
    exhausted()
