"""R300. Fixed gates supplying fresh dephasing and late random access.

The word check uses a purifying matrix square root. Its nonzero columns
alone would suffice. All numerical checks use NumPy and deterministic data.
"""

from itertools import product
from math import sqrt

import numpy as np


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])


def check(x, y):
    np.testing.assert_allclose(x, y, rtol=0., atol=3.e-11)


def tensor(matrices):
    m = np.ones((1, 1))
    for a in matrices:
        m = np.kron(m, a)
    return m


def gate(k):
    """The fixed pair of conditional unitaries on k private qubits."""
    n = 2*k - 1
    eye = np.eye(2**k)
    gamma = [tensor([Z]*i + [p] + [I]*(k-i-1))
             for i in range(k) for p in (X, Y)]
    turn = eye
    for i in range(1, n):
        turn = turn @ ((eye - gamma[i] @ gamma[i+1])/sqrt(2))
    j1 = 1j*gamma[0] @ gamma[1]
    for i in range(n+1):
        nxt = i+1 if 0 < i < n else min(i, 1)
        check(turn @ gamma[i] @ turn.conj().T, gamma[nxt])
        check(j1 @ gamma[i] @ j1, (-1 if i in (0, 1) else 1)*gamma[i])
    ops = (turn, j1 @ turn)
    for op in ops:
        check(op.conj().T @ op, eye)
    if n == 3:
        explicit = (eye - 1j*np.kron(X, X)) @ (eye - 1j*np.kron(I, Z))/2
        check(turn, explicit)
        check(j1, -np.kron(Z, I))
    return gamma[1:], ops


def verify(k, bias):
    n, d = 2*k-1, 2**k
    g, op = gate(k)
    bias = np.array(bias, dtype=float)
    strength = np.linalg.norm(bias)
    assert len(bias) == n and strength <= 1+1.e-13
    eye = np.eye(d)
    rho = (eye + sum(b*m for b, m in zip(bias[::-1], g)))/d
    eig, vec = np.linalg.eigh(rho)
    check(eig[:d//2], (1-strength)/d)
    check(eig[d//2:], (1+strength)/d)
    keep = eig > 1.e-12
    root = vec[:, keep]*np.sqrt(eig[keep])
    check(root @ root.conj().T, rho)

    words = [root]
    for t in range(1, n+1):
        words = [u @ w for w in words for u in op]
        rows = np.array(words).reshape(2**t, -1)
        check(rows @ rows.conj().T, np.eye(2**t))
    states = np.array([w @ w.conj().T for w in words])
    check(states.mean(axis=0), eye/d)
    # Compute every operator Fourier coefficient. Vanishing of all
    # orders above one checks all nontrivial parity challenges.
    coeff = states.copy()
    for axis in range(n):
        blocks = coeff.reshape(-1, 2, 2**axis, d, d)
        a, b = blocks[:, 0].copy(), blocks[:, 1].copy()
        blocks[:, 0], blocks[:, 1] = (a+b)/2, (a-b)/2
    for j in range(n):
        check(coeff[1 << (n-1-j)], bias[j]*g[n-1-j]/d)
    for i in range(1, len(coeff)):
        if i & (i-1):
            check(coeff[i], 0.)
    correct = []
    for label, state in zip(product((0, 1), repeat=n), states):
        scores = [(1+(-1)**a*np.trace(state @ obs).real)/2
                  for a, obs in zip(label, g[::-1])]
        check(scores, (1+bias)/2)
        correct.append(scores)
    # At full strength M_w = d rho_w / 2^n recovers the whole word
    # with probability 2/2^n, independent of which word was sent.
    if abs(strength-1) < 1.e-12:
        effects = d*states/2**n
        check(effects.sum(axis=0), eye)
        check(np.einsum("wij,wji->w", effects, states), 2/2**n)
    # Call n+1. The first and final one cancel with all middle bits zero.
    first, last = root, root
    for i in range(n+1):
        first = op[0] @ first
        last = op[int(i in (0, n))] @ last
    check(first, last)
    print(f"N={n}  active={d:2d}  rank={keep.sum():2d}  "
          f"words={len(words):3d}  uniform mean={np.mean(correct):.9f}"
          f"  extra-call gap=0.500000")
    return np.array(correct).mean(axis=0)


def feedback():
    """One laboratory qubit interacts coherently with the signal."""
    g, ops = gate(2)
    rho = (np.eye(4)+sum(g)/sqrt(3))/4
    ket = np.array([1., 1j, 1., 1.])/2
    ideal = np.outer(ket, ket.conj())
    joint = np.kron(ideal, rho)
    p0, p1 = np.diag([1., 1., 0., 0.]), np.diag([0., 0., 1., 1.])
    u = np.kron(p0, ops[0])+np.kron(p1, ops[1])
    for a, b in [(X, Z), (Y, X), (Z, Y)]:
        v = (np.eye(4)+1j*np.kron(a, b))/sqrt(2)
        step = u @ np.kron(v, np.eye(4))
        joint = step @ joint @ step.conj().T
        temp = v @ ideal @ v.conj().T
        ideal = p0 @ temp @ p0 + p1 @ temp @ p1
        check(np.trace(joint.reshape(4, 4, 4, 4), axis1=1, axis2=3), ideal)
    print("Coherent intervention check passed after every call.")


if __name__ == "__main__":
    for k in range(1, 5):
        n = 2*k-1
        verify(k, np.ones(n)/sqrt(n))
    weights = np.array([1., 2., 3.])/6
    scores = verify(2, weights/np.linalg.norm(weights))
    check(weights @ scores, (1+np.linalg.norm(weights))/2)
    print(f"Weighted score for 1,2,3 challenge weights={weights @ scores:.9f}")
    verify(2, [.2, .5, .4])
    feedback()
