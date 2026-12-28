"""Autonomous repeated reads at a fixed tick. Requires Python 3.12 and NumPy."""
from fractions import Fraction as F
from math import pi, sqrt
import numpy as np


def variance(y):
    mean = sum(y) / len(y)
    return sum((v - mean) ** 2 for v in y) / len(y)


def lift(m, D, exact_example):
    """Energies in units of 2*pi/T. A and B have the same tick phases up to a rotation."""
    a = [F(2*j-D+1, 2*D) for j in range(D)]
    w = [1/D] * D
    c = F(D*D-1, 12*D*D)
    assert variance(a) == c
    target = 2*m*m-c
    if exact_example:
        assert m == 2 and D == 5
        b = [F(j, D) for j in (0, 21, 17, 18, -16)]
        assert variance(b) == target
        return (a, w), (b, w)
    b = a.copy()
    for j, x in enumerate(a):
        if x == 0:
            continue
        h = 2*m if x > 0 else -2*m
        new = b.copy()
        new[j] += h
        if variance(new) < target:
            b = new
            continue
        if variance(new) == target:
            return (a, w), (new, w)
        # Split mass 1/D between x and x+h. Find the first crossing.
        d = target - variance(b)
        L = (2*h*(x-sum(b)/D) + h*h)/D
        Q = F(h*h, D*D)
        assert 0 < d < L-Q
        p = 2*float(d)/(float(L)+sqrt(float(L*L-4*Q*d)))
        assert 0 < p < 1
        bw = w.copy()
        bw[j] = (1-p)/D
        return (a, w), (b + [x+h], bw + [p/D])
    raise AssertionError("lift failed")


def close(a, b):
    assert np.max(np.abs(np.asarray(a)-np.asarray(b))) < 3e-9


def block(pair):
    y, w = map(lambda x: np.array(x, dtype=float), pair)
    close(w.sum(), 1)
    y -= y@w
    sigma = sqrt(y**2 @ w)
    vecs = np.column_stack((np.sqrt(w), y*np.sqrt(w)/sigma))
    Q, _ = np.linalg.qr(vecs, mode="complete")
    for j in range(2):
        Q[:, j] *= np.sign(Q[:, j]@vecs[:, j])
    G = (Q.T*y)@Q
    e = np.zeros(len(y))
    e[1] = sigma
    close(G[:, 0], e)
    return G, sigma


def check(m, D, exact_example=False):
    a, b = lift(m, D, exact_example)
    GA, sa = block(a)
    GB, sb = block(b)
    N = len(GA)+len(GB)-1
    assert 2*D-1 <= N <= 2*D
    if D%2 == 0 or D%3 == 0:
        assert N == 2*D
    n = 2*m*m-1
    T = 2*pi*n/3
    v = 3*sqrt(n+1)/n
    unit = 2*pi/T
    close((sa*sa+sb*sb)*unit**2, v*v)
    KA = -np.eye(N)
    KA[1:D, 1:D] += unit*GA[1:, 1:]
    KA[D:, D:] += unit*GB[1:, 1:]
    KB = KA.copy()
    KA[0, 1] = KA[1, 0] = unit*sa
    KB[0, D] = KB[D, 0] = unit*sb
    # Physical basis. a is the initial vector, r the original unknown edge.
    W = np.eye(N)
    W[1, 1], W[D, 1] = -sa*unit/v, sb*unit/v
    W[1, D], W[D, D] = sb*unit/v, sa*unit/v
    close(W.T@W, np.eye(N))
    HA = np.zeros((N, N))
    HA[0, 0], HA[1, 1] = -1, 2
    HB = HA.copy()
    HB[0, 1] = HB[1, 0] = v
    C = W.T@KA@W-HA
    close(W.T@KB@W, HB+C)
    close(C[1, 0], -(unit*sa)**2/v)
    seed = np.eye(N)[:, 0]
    for i, (H, sigma) in enumerate(((HA+C, sa*unit), (HB+C, sb*unit))):
        P = W.T @ np.diag([0] + [int(i == 0)]*(D-1) + [i]*(N-D)) @ W
        Pwrong = np.eye(N)-np.outer(seed, seed)-P
        close(np.linalg.norm(H@P-P@H, ord=2), sigma)
        energies, V = np.linalg.eigh(H)
        active = np.abs(V.T@seed) > 1.e-6
        assert np.ptp(energies[active])*T/2 <= (4*m+1)*pi + 3e-9

        def step(dt):
            return (V * np.exp(-1j*energies*dt)) @ V.T

        U = step(T)
        z = seed.copy()
        for k in range(1, D):
            z = U@z
            close(P@z, z)
        close(abs(seed@(U@z)), 1)
        for dt in (0.081, 0.13, 0.57, 1.074, D-0.036):
            close(Pwrong@step(dt*T)@seed, 0)
        # Probability that all projected answers remain correct and reset succeeds.
        delta = 0.03/(sigma*sqrt(D-1))
        first = step(T+delta)
        odd = step(T+2*delta)
        even = step(T-2*delta)
        z = P@first@seed
        for k in range(2, D):
            z = P@((odd if k%2 else even)@z)
        end = step(T-delta if D%2 == 0 else T+delta)@z
        assert 1-abs(seed@end)**2 <= 4*(D-1)*(delta*sigma)**2+1e-10
    return N


if __name__ == "__main__":
    cases = [(m, D) for m in (2, 3, 5, 11, 17) for D in range(2, 27)]
    cases += [(2, 64), (11, 64), (2, 100)]
    for m, D in cases:
        check(m, D)
    assert check(2, 5, True) == 9
    print(f"PASS  {len(cases)} lifted constructions and one nine-state exact example")
    print("PASS  common static network, original unknown edge, energy variance, commutator")
    print("PASS  both labels, all whole-tick reads, no wrong channel at test times, reset")
    print("PASS  alternating timing errors and projected reads including final reset")
    print("PASS  m=2 and 99 readable ticks fit in 200 states in the stated class")
