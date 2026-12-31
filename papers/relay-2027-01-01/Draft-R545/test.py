"""Prospective design only. No trial outcomes are simulated or read."""
from fractions import Fraction as F
from math import comb

import numpy as np


def dag(u):
    return u.conj().T


def push(u, rho):
    return u @ rho @ dag(u)


def matrix_unit(d, i, j):
    a = np.zeros((d, d), complex)
    a[i, j] = 1
    return a


def near(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2e-12)


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2


def product_check(u, v, sigma, score):
    rho = np.kron(np.eye(2)/2, sigma)
    err = np.trace(push(u-v, rho)).real
    s = max(.5, score)
    bound = 2 - np.sqrt(2*s) - np.sqrt(2*(1-s))
    assert err + 2e-12 >= bound
    rms2 = np.linalg.norm(u-v)**2/len(u)
    assert err <= rms2*len(sigma)*np.linalg.eigvalsh(sigma)[-1] + 2e-12
    return err


def permutation(r, rule):
    u = np.zeros((2*r, 2*r), complex)
    for x in range(2):
        for h in range(r):
            y, k, phase = rule(x, h)
            u[y*r+k, x*r+h] = phase
    near(dag(u) @ u, np.eye(2*r))
    return u


def late(x, h):
    # Hidden state h=2*j+t. The mixed sign t is preserved.
    j, t = divmod(h, 2)
    if j == 0:
        return x, 2+t, (-1)**(x*t)
    if j == 1:
        return 0, 2*(2+x)+t, 1
    if x == 0:
        return j-2, t, (-1)**((j-2)*t)
    return 1, h, 1


def early_padded(x, h):
    # Same 8-state residual as late. Only the low bit of j is active.
    j, t = divmod(h, 2)
    return x ^ (j % 2), 2*(j-j%2+x)+t, 1


def reduced(u, sigma, b):
    r = len(sigma)
    state = push(u, np.kron(b, sigma))
    return np.trace(state.reshape(2, r, 2, r), axis1=1, axis2=3)


def direct(u, sigma):
    # Independent evaluations from bit flips and the commutator.
    r = len(sigma)
    s = np.kron(np.diag([1, -1]), np.eye(r))
    rho = np.kron(np.eye(2)/2, sigma)
    p = 0
    for x in range(2):
        out = reduced(u, sigma, matrix_unit(2, x, x))
        p += out[1-x, 1-x].real / 2
    c = s @ u - u @ s
    near(p, np.trace(push(c, rho))/4)
    return p


def interrupted(u, sigma, pulse, erase=False):
    """Sum the actual branch probabilities. No sampled successes."""
    r = len(sigma)
    rho = np.kron(np.eye(2)/2, sigma)
    omega = push(u, rho)
    conditional = []
    s = 0.0
    raw = np.zeros(2)
    for x in range(2):
        first = push(u, np.kron(matrix_unit(2, x, x), sigma))
        conditional.append(np.trace(first.reshape(2, r, 2, r), axis1=0, axis2=2))
        for a in range(2):
            branch = first.reshape(2, r, 2, r)[a, :, a, :]
            for g in range(2):
                res = push(pulse, branch) if g else branch
                if erase:
                    res = np.trace(res)*matrix_unit(r, 0, 0)
                for y in range(2):
                    probs = reduced(u, res, matrix_unit(2, y, y)).diagonal().real
                    raw[g] += probs[x ^ y]/4
                    if a == x:
                        s += probs[x ^ y ^ g]/8
    # Full first record, movement, bias and causal contrast bounds.
    assert distance(*conditional) + 2e-12 >= 2*s-1
    assert distance(omega, rho) + 2e-12 >= s-.5
    assert distance(sigma, np.eye(r)/r) + 2e-12 >= s-.5
    assert raw[0]-raw[1] + 2e-12 >= 2*s-1
    return s


def circuits():
    early = permutation(2, lambda x, h: (x ^ h, x, 1))
    padded = permutation(8, early_padded)
    delayed = permutation(8, late)
    flip = np.array([[0., 1.], [1., 0.]])
    empty = matrix_unit(2, 0, 0)
    mixed = np.kron(matrix_unit(4, 0, 0), np.eye(2)/2)
    low_flip = np.kron(np.kron(np.eye(2), flip), np.eye(2))
    for u, state in [(early, empty), (padded, mixed), (delayed, mixed)]:
        near(np.linalg.matrix_power(u, 3), np.eye(len(u)))
        near([direct(np.linalg.matrix_power(u, k), state) for k in (1, 2, 3)],
             [0, .5, 0])
        for i in range(2):
            for j in range(2):
                b = matrix_unit(2, i, j)
                for k, target in enumerate([b, b*(i == j), empty*(i == j)], 0):
                    near(reduced(np.linalg.matrix_power(u, k), state, b), target)
    print("Both gates: U^3=I. Visible maps agree on 4 matrix units at every residue.")
    print("Direct p_1,p_2,p_3 from flips and commutators: 0, 1/2, 0")
    print("Early write:   epsilon    p_1     p_2    score   erased")
    for eps in [0, .02, .1, .5, 1]:
        sigma = np.diag([1-eps, eps])
        p1, p2 = direct(early, sigma), direct(early @ early, sigma)
        s = interrupted(early, sigma, flip)
        z = interrupted(early, sigma, flip, True)
        near([p1, p2, s, z], [eps, .5, 1-eps, (1-eps)/2])
        rho = np.kron(np.eye(2)/2, sigma)
        near(distance(push(early, rho), rho), abs(.5-eps))
        print(f"                 {eps:.2f}    {p1:.2f}    {p2:.2f}    {s:.2f}    {z:.2f}")
    for erase in (False, True):
        near(interrupted(padded, mixed, low_flip, erase), .5 if erase else 1)
        near(interrupted(delayed, mixed, low_flip, erase), .5)
    print("Same D=16, input and pulse: early score 1, late 1/2, erased both 1/2")
    v = np.kron(np.eye(2), np.array([[1., 1.], [1., -1.]])/np.sqrt(2))
    near(product_check(early, v, empty, 1), 2-np.sqrt(2))
    bound = np.sqrt(2-np.sqrt(1.6)-np.sqrt(.4))
    assert bound > .32
    print(f"Product distance: equality at score 1, lower bound at 0.80 = {bound:.8f}")


def general_checks():
    rng = np.random.default_rng(545)

    def gaussian(d):
        return rng.standard_normal((d, d)) + 1j*rng.standard_normal((d, d))

    for r in (1, 2, 3, 5):
        for _ in range(12):
            u = np.linalg.qr(gaussian(2*r))[0]
            v = np.linalg.qr(gaussian(r))[0]
            b = gaussian(r)
            for state in (np.eye(r)/r, b @ dag(b) / np.linalg.norm(b)**2):
                p = direct(u, state)
                q = direct(u @ u, state)
                score = interrupted(u, state, v)
                product_check(u, np.kron(np.eye(2), v), state, score)
                if np.allclose(state, np.eye(r)/r):
                    assert q <= 4*p*(1-p) + 2e-12
                    assert score <= .5 + 2e-12
    print("48 additional gates, two source checks each; hidden dimensions 1,2,3,5")


def tail(n, k, p):
    a, d = p.numerator, p.denominator
    return F(sum(comb(n, j)*a**j*(d-a)**(n-j) for j in range(k, n+1)), d**n)


def rates():
    b = F(1, 50)
    direct_null = tail(400, 344, F(4, 5)+b)
    strong_null = tail(64, 59, F(4, 5)+b)
    weak_null = tail(64, 59, F(1, 2)+b)
    veto = tail(20, 16, F(1, 2)+b)
    power_d = tail(400, 344, F(9, 10)-b)
    power_s = tail(64, 59, 1-b)
    total = direct_null + strong_null + veto
    power = power_d + power_s - 1 - veto
    assert total < F(471, 10000) and power > F(891, 1000)
    print("Prospective binomial tails (computed as fractions, printed rounded)")
    for title, p in [
        ("Direct forecast null", direct_null),
        ("Interrupted score <= 0.80", strong_null),
        ("Interrupted score <= 0.50", weak_null),
        ("Erase veto at clean control", veto),
        ("Combined error upper bound", total),
        ("Early write direct power bound", power_d),
        ("Early write interrupted power bound", power_s),
        ("Both pass and no veto lower bound", power),
    ]:
        print(f"{title:38s} {float(p):.10g}")


if __name__ == "__main__":
    circuits()
    general_checks()
    rates()
