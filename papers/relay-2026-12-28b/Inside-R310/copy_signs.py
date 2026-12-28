"""R310. Compare every sign string, including prefixes, with the spin calculation.

Python 3 and NumPy. Each classical step returns (sign, new memory, probability).
Only the slot number, present axis and current memory enter the sampler.
"""
from itertools import permutations, product
from math import cos, sin, pi
import numpy as np

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

S = (-1, 1)
axes = range(3)
cube = list(product(S, repeat=3))
tetra = [u for u in cube if np.prod(u) == 1]
D = np.eye(4)
I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
Y = 1j * X @ Z
A = [np.kron(Z, Y), np.kron(Z, X), np.kron(Y, I)]
G = np.kron(X, I)
O = 1j * A[0] @ A[1] @ A[2]


def rotation(M, t):
    return cos(t) * D - 1j * sin(t) * M


def spin(V, word):
    law = {}
    for signs in product(S, repeat=len(word)):
        amp = D
        for j, s in zip(word, signs):
            amp = V @ ((D + s*A[j])/2) @ amp
        law[signs] = np.vdot(amp, amp).real/4
    return law


def copy4(a, b):
    def kernel(n, j, u):
        if n == 1:
            for v in tetra:
                yield v[j], v, .25
        else:
            for y in S:
                yield y, u, (1 + y*u[j]*(a if n == 2 else -b))/2
    return kernel


def copy6(n, j, u):
    if n == 1:
        for x in S:
            yield x, (j, x), .5
    elif n == 2:
        i, x = u
        for y in S:
            if (i, j) == (1, 2):
                yield y, ('A', x, y), .5
            elif (i, j) == (0, 1) and y == 1:
                for r in S:
                    yield y, ('A', r, x), .25
            elif i == 1:
                yield y, ('A', x, 1), .5
            else:
                yield y, ('B', x), .5
    elif n == 3:
        if u[0] == 'A':
            _, h, l = u
            if j == 0:
                yield -l, 1, 1.
            elif j == 1:
                yield -h, l*h, 1.
            else:
                for z in S:
                    yield z, -h*l*z, .5
        elif j == 1:
            for z in S:
                yield z, u[1]*z, .5
        else:
            yield -u[1], 1, 1.
    else:
        yield u, None, 1.


def copy8(a):
    def kernel(n, j, u):
        if n == 1:
            for x in S:
                yield x, (j, x), .5
        elif n == 2:
            i, x = u
            for y in S:
                if a == 0 and i != j:
                    for r in S:
                        v = [0]*3
                        v[i], v[j], v[3-i-j] = x, r, y*r
                        yield y, tuple(v), .25
                else:
                    p = (1 + (i == j)*x*y*a)/2
                    mean = np.zeros(3)
                    mean[j] = y*a
                    if i != j:
                        mean[i] = -(1-a*a)*x
                    for v in cube:
                        yield y, v, p*np.prod((1+mean*v)/2)
        elif n == 3:
            if a == 0:
                z = -u[j]
                yield z, -z*int(np.prod(u)), 1.
            else:
                yield u[j], None, 1.
        else:
            yield u, None, 1.
    return kernel


def verify(label, kernel, V, words, expected):
    width = [set() for _ in range(max(map(len, words))-1)]
    error = 0.
    for word in words:
        law = {((), None): 1.}
        for n, j in enumerate(word, 1):
            next_law = {}
            for (history, memory), p in law.items():
                choices = list(kernel(n, j, memory))
                assert abs(sum(q for _, _, q in choices)-1) < 1e-12
                for s, state, q in choices:
                    assert 0 <= q <= 1 and s in S
                    key = (history+(s,), state)
                    next_law[key] = next_law.get(key, 0.) + p*q
                    if n < len(word) and p*q > 0:
                        width[n-1].add(state)
            law = next_law
            target = spin(V, word[:n])
            for (signs, _), p in law.items():
                target[signs] -= p
            error = max(error, max(map(abs, target.values())))
    assert error < 1e-12
    assert list(map(len, width)) == expected
    print(f"{label:25s} words {len(words):2d}, retained {expected}, "
          "max probability error < 1e-12")


def main():
    ordinary = [(i, i) for i in axes] + [(i, j, i) for i, j in permutations(axes, 2)]
    extra = [(0, 1, 1, 0), (1, 2, 2, 1)]
    triples = list(product(axes, repeat=3))
    four = [(i, j, j, i) for i, j in permutations(axes, 2)]
    for a in (-.5, .25, .8):
        V = rotation(G, np.arccos(a)/2)
        b = 1-a*a
        rows = np.array([[1, *(x*a*np.eye(3)[i])] for i in axes for x in S])
        assert np.linalg.matrix_rank(rows) == 4
        verify(f"common a={a:g}", copy4(a, b), V, ordinary, [4, 4])
        verify(f"late axes a={a:g}", copy8(a), V, triples, [6, 8])
        if a == -.5:
            beta = pi/5
            verify("echo twist pi/5", copy4(a, b*cos(2*beta)),
                   V @ rotation(O, beta), ordinary, [4, 4])
            print("Four-state worst-triple TV floor for common a=-1/2",
                  f"{(abs(a)+b-1)/24:.9f}")
    half = rotation(G, pi/4)
    verify("two extra turns a=0", copy6, half, ordinary+extra, [6, 6, 2])
    verify("all turns a=0", copy8(0), half, triples+four, [6, 8, 2])
    for d in range(1, 9):
        feasible = [(a, b) for a, b in product(range(4, d+1), repeat=2)
                    if d-b >= 8-a]
        assert bool(feasible) == (d >= 6)
        assert any(d-a >= 8-b for a, b in feasible) == (d >= 8)
    print("Counting constraints first feasible at 6 (chain), 8 (reciprocal).")


if __name__ == "__main__":
    main()
