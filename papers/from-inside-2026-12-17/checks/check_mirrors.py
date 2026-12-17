"""Small checks with numbers for Mirrors.lean: the definitions mean what they should."""
import numpy as np
rng = np.random.default_rng(5); mir = lambda P: np.allclose(P @ P, np.eye(2)) and np.isclose(np.linalg.det(P), -1)
bad = 0
for _ in range(2000):  # every step of two by two with number 1 for its size is two mirrors
    M = rng.normal(size=(2, 2)); D = np.linalg.det(M)
    if D < 0: M = M[::-1]; D = -D
    M /= np.sqrt(D); P = np.array([[1, -(M[0, 0] - M[1, 1]) / M[1, 0]], [0, -1]]); Q = P @ M; bad += not (mir(P) and mir(Q) and np.allclose(P @ Q, M))
print("two mirrors, 2000 steps of two by two: wrong", bad)
bad = 0
for n in (2, 3, 5, 8):  # a lossless step of any size is two looks backwards
    U = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))[0]; l, V = np.linalg.eig(U); V = np.linalg.qr(V)[0]; A = V @ np.diag(l) @ V.T; B = V @ V.T; x = rng.normal(size=n) + 1j * rng.normal(size=n)
    bad += not (np.allclose(A @ A.conj(), np.eye(n)) and np.allclose(B @ B.conj(), np.eye(n)) and np.allclose(A @ np.conj(B @ np.conj(x)), U @ x))
print("lossless steps of 2, 3, 5, 8 things: wrong", bad)
S = lambda t, a: np.array([[np.exp(-np.pi * t), a * np.exp(np.pi * t)], [0, np.exp(np.pi * t)]])
low = min(np.trace(np.linalg.multi_dot([S(*rng.normal(0, .3, 2)) for _ in range(4)])) ** 2 for _ in range(5000)); print("one edge, 5000 motions of four parts: smallest number %.4f (never under 4)" % low)
ab = rng.uniform(-6, 2, (5000, 2)); turn = [np.trace(S(0, a) @ S(0, b).T) ** 2 < 4 for a, b in ab]; print("two edges: turns exactly if -4 < ab < 0: wrong", sum(t != (-4 < a * b < 0) for t, (a, b) in zip(turn, ab)), "of 5000,", sum(turn), "turn")