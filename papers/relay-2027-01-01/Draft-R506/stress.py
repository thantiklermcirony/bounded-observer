"""All-size reorientation examples. Synthetic tests, no experimental inputs."""
from fractions import Fraction as F
from itertools import product
from math import exp, prod, sinh

import numpy as np
from scipy.linalg import expm


if not __debug__:
    raise RuntimeError("Run with Python assertions enabled.")

I = np.eye(2, dtype=complex)
X = I[::-1].copy()
Z = np.diag([1., -1.]).astype(complex)
Y = 1j*X@Z
basis = dict(I=I, X=X, Y=Y, Z=Z)


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=2e-11)


# The examples are monomial on the Pauli basis. Key = input letter.
def diag(x, y, z):
    return dict(I=("I", F(1)), X=("X", x), Y=("Y", y), Z=("Z", z))


def cross(b, c):
    return dict(I=("I", F(1)), X=("Y", c), Y=("X", b), Z=("Z", F(0)))


def choi(M):
    # Input first, normalized to trace one. Construct via matrix units.
    C = np.zeros((4, 4), complex)
    for i, j in product(range(2), repeat=2):
        U = np.zeros_like(I)
        U[i, j] = 1
        out = sum(np.trace(basis[a]@U)*float(w)*basis[b]/2
                  for a, (b, w) in M.items())
        C += np.kron(U, out)/2
    check(C, C.conj().T)
    check(np.trace(C.reshape(2, 2, 2, 2), axis1=1, axis2=3), I/2)
    return C


def pt(C):
    return C.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4)


def pair_test(plus, minus, spectrum):
    A, B = choi(plus), choi(minus)
    check(pt(A), B)
    for C in (A, B):
        check(np.linalg.eigvalsh(C), spectrum)
        assert np.linalg.eigvalsh(C)[0] >= -1e-12
        # Shared conjugation draw at each event. Do not conjugate each slot
        # independently. Input-output indices stay interleaved by slot.
        pair = (np.kron(C, C)+np.kron(C.conj(), C.conj()))/2
        check(pair.imag, 0)
        assert np.linalg.eigvalsh(pair)[0] >= -1e-12


def action(M, word):
    # J_n = (M^tensor n + conjugate(M)^tensor n)/2.
    out = ''.join(M[i][0] for i in word)
    if (word.count('Y') + out.count('Y')) % 2:
        return ('', F(0))
    z = prod(M[i][1] for i in word)
    return (out if z else '', z)


def all_words(plus, minus):
    visible = 0
    differ = 0
    for n in range(1, 7):
        count = 0
        for letters in product("IXYZ", repeat=n):
            word = ''.join(letters)
            p, m = action(plus, word), action(minus, word)
            if word.count("Y") % 2 == 0:
                assert p == m
                count += 1
            elif p != m:
                differ += 1
        assert count == (4**n + 2**n)//2
        visible += count
    assert differ
    print("  Exact word checks at sizes 1 to 6:", visible, "visible matches,",
          differ, "odd-input differences.")


plus = diag(0, 1, 0)
minus = diag(0, -1, 0)
pair_test(plus, minus, [0, 0, .5, .5])
print("Shared jump, one-slot ambiguity")
all_words(plus, minus)
for P in basis.values():
    for M, ops in [(plus, [I, Y]), (minus, [X, Z])]:
        out = sum(K@P@K.conj().T for K in ops)/2
        expected = sum(np.trace(basis[a]@P)*float(w)*basis[b]/2
                       for a, (b, w) in M.items())
        check(out, expected)

b, c = F(3, 5), F(2, 5)
forward, reverse = cross(b, c), cross(-b, c)
pair_test(forward, reverse, [0, .2, .3, .5])
print("Crossed jump, two-slot ambiguity")
all_words(forward, reverse)
for letter in basis:
    assert action(forward, letter) == action(reverse, letter)
assert action(forward, "XY") == ("YX", b*c)
assert action(reverse, "XY") == ("YX", -b*c)


def transfer(M):
    C = choi(M)
    return np.array([[np.trace(C@np.kron(v.T, u)).real
                      for v in basis.values()] for u in basis.values()])


def two_slot(M):
    A = transfer(M)
    S = np.diag([1., 1., -1., 1.])
    B = S@A@S
    return (np.kron(A, A)+np.kron(B, B))/2


def probe(vec):
    # Input (I + XY tensor Y)/8, observe YX tensor Y.
    W = np.kron(np.kron(X, Y), Y)
    O = np.kron(np.kron(Y, X), Y)
    rho = (np.eye(8)+W)/8
    check(rho.imag, 0)
    check(O.imag, 0)
    check(O@O, np.eye(8))
    assert np.linalg.eigvalsh(rho)[0] >= -1e-12
    words = [np.kron(np.kron(u, v), w) for u, v, w in product(basis.values(), repeat=3)]
    coeff = np.array([np.trace(h@rho) for h in words])
    evolved = np.kron(vec, np.eye(4))@coeff
    after = sum(h*a for h, a in zip(words, evolved))/8
    assert np.linalg.eigvalsh(after)[0] >= -1e-12
    return np.trace(after@O).real


print("Unit event rate and unit wait. Weight is on the positive orientation.")
print("  weight   local rate   protected flip   crossed mean")
for theta in [F(i, 4) for i in range(5)]:
    s = 2*theta-1
    t = float(theta)
    A = t*transfer(plus)+(1-t)*transfer(minus)
    gain = expm(A-np.eye(4))[2, 2]
    check(gain, exp(-float(1-s)))
    # Both slots exposed always preserve YY for the first pair of jumps.
    E = t*two_slot(plus)+(1-t)*two_slot(minus)
    check(expm(E-np.eye(16))[10, 10], 1)
    K = t*two_slot(forward)+(1-t)*two_slot(reverse)
    score = probe(expm(K-np.eye(16)))
    check(score, exp(-1)*sinh(float(s*b*c)))
    print(f"  {t:.2f}     {float(1-s):.2f}         {(1-gain)/2:.7f}        {score:+.7f}")

# Independent isotropic depolarization. Positive signs compose across time.
for gain in (F(1, 4), F(1, 3), F(1, 2)):
    ordinary = diag(gain, gain, gain)
    changed = diag(gain, -gain, gain)
    A, B = choi(ordinary), choi(changed)
    check(pt(A), B)
    assert np.linalg.eigvalsh(A)[0] >= -1e-12
    check(np.linalg.eigvalsh(B)[0], float((1-3*gain)/4))
    if gain == F(1, 4):
        print("Late depolarizing snapshot")
        all_words(ordinary, changed)
        half = transfer(diag(F(1, 2), F(1, 2), F(1, 2)))
        check(half@half, transfer(ordinary))
        assert (half@half)[2, 2] != transfer(changed)[2, 2]
print("  Transposed gains 1/4, 1/3, 1/2 have Choi minima 1/16, 0, -1/8.")

# Rational Pauli simplex, independently using Bell weights.
count = 0
for i in range(21):
    for j in range(21-i):
        for k in range(21-i-j):
            a, x, y, z = (F(t, 20) for t in (i, j, k, 20-i-j-k))
            Xg, Yg, Zg = a+x-y-z, a-x+y-z, a-x-y+z
            f = (2-Xg-Zg)/4
            assert 0 <= 1-Yg <= 4*f
            assert 0 <= (1-Yg)-(1-Yg**2)/2 <= 8*f**2
            if max(a, x, y, z) <= F(1, 2):
                assert abs(Yg) <= 4*f-1 <= 4*f**2
            count += 1
print("Rational Bell-weight checks:", count, "passed.")
