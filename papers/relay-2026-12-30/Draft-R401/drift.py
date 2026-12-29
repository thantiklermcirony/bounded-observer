"""Daniel John Murray · Bounded Observer R401 · 30 December 2026

Finite checks for Drift.md. Python 3.10+, NumPy. No randomness or file I/O.
"""
from fractions import Fraction
from itertools import product
from math import comb, cos, gcd, log2, pi, sin, sqrt

import numpy as np


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=2e-11)


def majoranas(n):
    """Use 2 ceil(n/2) anticommuting generators, including the odd spare."""
    x = np.array([[0, 1], [1, 0]], complex)
    y = np.array([[0, -1j], [1j, 0]], complex)
    z = np.diag([1, -1])
    m = (n + 1) // 2
    out = []
    prefix = np.ones((1, 1))
    for j in range(m):
        for p in (x, y):
            out.append(np.kron(np.kron(prefix, p), np.eye(2 ** (m - j - 1))))
        prefix = np.kron(prefix, z)
    return out


def bath(n, c):
    gam = majoranas(n)
    ident = np.eye(len(gam[0]))
    w = ident.copy()
    for j in range(n - 1):
        t = (np.arccos(c) if j == 0 else pi / 2) / 2
        w = (cos(t) * ident + sin(t) * gam[j] @ gam[j + 1]) @ w
    check(w.conj().T @ w, ident)
    o = np.eye(len(gam))
    if n > 1:
        s = sqrt(1 - c*c)
        eta = (-1)**(n - 1)
        o[:n, :n] = 0
        o[:2, 0] = [c, s]
        o[:2, n - 1] = [eta*s, -eta*c]
        o[2:n, 1:n - 1] = np.eye(n - 2)
    check(np.linalg.det(o), 1)
    for j, g in enumerate(gam):
        check(w.conj().T @ g @ w, sum(v * t for v, t in zip(o[:, j], gam)))
    return gam, w


def steps(k, g, w):
    # Rows of the batch are histories in lexicographic order, earliest bit first.
    return np.stack((w @ k, (w @ g) @ k), axis=1).reshape(-1, len(g), len(g))


def histories(k, state=None):
    d = k.shape[-1]
    rows = k.reshape(len(k), -1)
    left = rows / d if state is None else (k @ state).reshape(len(k), -1)
    return left @ rows.conj().T


def classical(p):
    """Walsh moments of an explicit sign-word law. Includes the empty word."""
    t = p.copy()
    h = 1
    while h < len(t):
        row = t.reshape(-1, 2*h)
        l, r = row[:, :h].copy(), row[:, h:].copy()
        row[:, :h], row[:, h:] = l + r, l - r
        h *= 2
    j = np.arange(len(p))
    return t[j[:, None] ^ j[None, :]]


def markov(n, a):
    if not n:
        return np.ones(1)
    p = []
    for word in product(range(2), repeat=n):
        j = sum(x != y for x, y in zip(word, word[1:]))
        p.append(0.5 * a**j * (1 - a)**(n - 1 - j))
    check(sum(p), 1)
    return np.array(p)


def assess(n, a):
    c = 1 - 2*a
    gam, w = bath(n, c)
    g = gam[0]
    d = len(g)
    ident = np.eye(d)
    k = ident[None, :, :]
    for _ in range(n):
        k = steps(k, g, w)
    h = histories(k)
    p = markov(n, a)
    check(h, classical(p))
    check(np.linalg.eigvalsh(h / len(h)), np.sort(p))
    if n % 2:
        # Project onto one chirality. Pair moments survive, the top word fails.
        center = (1j)**(n // 2) * ident
        for b in gam[:n]:
            center = center @ b
        check(center @ center, ident)
        check(np.trace(center), 0)
        hp = histories(k, (ident + center) / d)
        idx = 2**np.arange(n)
        check(hp[np.ix_(idx, idx)], h[np.ix_(idx, idx)])
        check(abs(hp[-1, 0]), sqrt(1 - c*c)**(n - 1))
    if n == 1:
        return

    # All n+1 histories, including the sign of the interference correction.
    delta = histories(steps(k, g, w)) - classical(markov(n + 1, a))
    j = np.arange(len(delta))
    mid = (j >> 1) & (2**(n - 1) - 1)
    proj = (j[:, None] ^ j[None, :]) & (2**n + 1)
    parity = np.array([(-1)**int(i).bit_count() for i in mid])
    predicted = classical(markov(n - 1, a))[np.ix_(mid, mid)]
    coeff = (-1)**(n - 1) * (1 - c*c)
    check(delta, coeff * (proj == 2**n + 1) * predicted * parity[None, :])

    # Independently propagate the unnormalized conditional states for two X reads.
    prob = np.zeros((2, 2))
    turn = np.linalg.matrix_power(w, n)
    for r, t in product(range(2), repeat=2):
        first = (ident + (-1)**r * g) / 2
        last = (ident + (-1)**t * g) / 2
        amp = last @ turn @ first
        prob[r, t] = np.linalg.norm(amp)**2 / d
    parity = np.array([[1, -1], [-1, 1]])
    check(prob, (1 + (c**n + coeff)*parity)/4)
    check(abs(prob - (1 + c**n * parity)/4).sum()/2, 2*a*(1 - a))
    return (prob * parity).sum()


def commuting(n, p, q):
    # Uniform permutation realization via matching incoming and outgoing edges.
    tickets = []
    for word in product(range(2), repeat=n):
        j = sum(x != y for x, y in zip(word, word[1:]))
        tickets.extend([word] * (p**j * (q - p)**(n - 1 - j)))
    d = 2*q**(n - 1)
    assert len(tickets) == d and gcd(p**(n - 1), (q - p)**(n - 1)) == 1
    outgoing = {}
    for i, word in enumerate(tickets):
        outgoing.setdefault(word[:-1], []).append(i)
    perm = np.array([outgoing[word[1:]].pop() for word in tickets])
    assert sorted(perm) == list(range(d))
    start, codes = np.arange(d), np.zeros(d, int)
    for _ in range(n):
        codes = 2*codes + np.array([tickets[i][0] for i in start])
        start = perm[start]
    check(np.bincount(codes, minlength=2**n)/d, markov(n, p/q))
    return d


def coded_latch():
    # A small rounded list with one twice-used Fourier cell and unknown phase.
    n, b, q, a = 4, 3, 8, 0.25
    words = list(product(range(2), repeat=b))
    law = np.array([a**sum(u)*(1 - a)**(b - sum(u)) for u in words])
    counts = np.floor(q * law).astype(int)
    for i in np.argsort(-(q * law - counts), kind="stable")[:q - sum(counts)]:
        counts[i] += 1
    labels = [u for u, count in zip(words, counts) for _ in range(count)]
    d = 2 * b * q

    def slot(bit, phase, row):
        return (bit*b + phase)*q + row

    w = np.zeros((d, d), complex)
    g = np.diag([1]*(d//2) + [-1]*(d//2))
    for bit, phase, i in product(range(2), range(b), range(q)):
        nxt = bit ^ labels[i][phase]
        if phase == b - 1:
            for j in range(q):
                w[slot(nxt, 0, j), slot(bit, phase, i)] = (
                    np.exp(2j*pi*i*j/q)/sqrt(q))
        else:
            w[slot(nxt, phase + 1, i), slot(bit, phase, i)] = 1
    check(w.conj().T @ w, np.eye(d))
    k = np.eye(d)[None, :, :]
    for _ in range(n):
        k = steps(k, g, w)
    # Compare with independent draws from the list for each possible clock phase.
    mix = np.zeros(2**n)
    for r in range(b):
        law_r = np.zeros(2**n)
        for bit, u, v in product(range(2), labels, labels):
            code = 0
            for flip in (u + v)[r:r + n]:
                code = 2*code + bit
                bit ^= flip
            law_r[code] += 1 / (2*q*q)
        state = np.diag([int((i//q) % b == r)/(2*q) for i in range(d)])
        check(histories(k, state), classical(law_r))
        mix += law_r / b
    check(histories(k), classical(mix))
    error = abs(mix - markov(n, a)).sum()/2
    assert error <= abs(law - counts/q).sum() + 1e-12
    return error


def rank_bound(n, a, d):
    # Fill D^2 slots by most likely words, breaking equal-probability ties freely.
    left, mass = d*d, 0.
    for j in sorted(range(n), reverse=(a > 0.5)):
        take = min(left, 2 * comb(n - 1, j))
        left -= take
        mass += 0.5 * take * a**j * (1 - a)**(n - 1 - j)
    check(mass, sum(sorted(markov(n, a), reverse=True)[:d*d]))
    return 1 - mass


def main():
    for n, a in product(range(1, 9), (0.07, 0.25, 0.5, (sqrt(5) - 1)/2, 0.8)):
        observed = assess(n, a)
        if (n, a) == (6, 0.25):
            target = Fraction(1, 2)**n
            device = Fraction(float(observed)).limit_denominator(4096)
    print("All histories and spectra: n=1..8, five flip rates, 40 cases passed")
    print("Odd single-sector obstruction: all 20 cases passed")
    print("One extra call: complete interference table and endpoint test, 35 cases passed")
    print(f"n=6, a=1/4: target parity {target}, device {device}, distance {abs(target-device)/2}")
    d = commuting(5, 1, 3)
    print(f"n=5, a=1/3: commuting permutation D={d}, Clifford D=8")
    print(f"Tracial coded latch: n=4, all three clock phases passed, TV={coded_latch():.8f}")
    print(f"n=8, a=1/4, D=8: rank error lower bound {rank_bound(8, 0.25, 8):.8f}")
    a = 0.25
    h = -a * log2(a) - (1 - a)*log2(1 - a)
    print(f"a=1/4: limiting log2 dimension/call, tracial {h/2:.8f}, commuting {h:.8f}")


if __name__ == "__main__":
    main()
