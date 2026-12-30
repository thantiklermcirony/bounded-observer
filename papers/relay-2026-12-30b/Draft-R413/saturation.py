"""Rank boundaries. NumPy and an independent enumeration of integer partitions."""
from functools import lru_cache
import numpy as np


@lru_cache(None)
def squared(n, top):
    if n == 0:
        return frozenset([0])
    return frozenset(a*a + r for a in range(1, min(n, top)+1)
                     for r in squared(n-a, a))


def ceilings():
    cases = 0
    for N in range(1, 45):
        for k in range(2, N+4):
            b = k-1
            H = (N-1)//b
            expected = max((h*h + (N-1-b*h)**2 for h in (2, H) if H >= 2),
                           default=-1)
            best = -1
            for bad in range(2, N+1):
                for good in range(N-b*bad):
                    best = max(best, max(squared(bad, bad)) + max(squared(good, good)))
            assert expected == best
            cases += 1
    print("Checked order and mass combinations against size partitions:", cases)


def gram(mats):
    M = np.stack(mats)
    V = M.reshape(len(M), -1)
    return V.conj() @ V.T / M.shape[-1]


def examples():
    for m in range(2, 12):
        N, r = m+1, m*m
        a, b = np.indices((m,m))
        F = np.exp(2j*np.pi*a*b/m)/np.sqrt(m)
        U = [F*np.exp(2j*np.pi*j*(m*a+b+1)/(r+1)) for j in range(r+1)]
        for u in U:
            assert np.max(abs(u.conj().T@u - np.eye(m))) < 1e-11
        V = [np.roll(np.diag(np.exp(2j*np.pi*np.arange(N)*(j%N)/N)),
                     j//N, axis=0) for j in range(r+1)]
        G, T, I = gram(U), gram(V), np.eye(r+1)
        assert np.max(abs(G-I+(1-I)/r)) < 1e-11 and np.max(abs(T-I)) < 1e-11
        assert np.linalg.matrix_rank(G, tol=1e-10) == r
        assert np.linalg.matrix_rank(T, tol=1e-10) == r+1
        mid = (G+T)/2
        assert all(abs(np.max(abs(mid-x))-1/(2*r)) < 1e-11 for x in (G,T))
        # On a projection at weight N/m the signed sum at order three is negative.
        w = N/m
        assert w >= 1 and w*(w-1)*(w-2) < 0
    print("Unitary simplices and orthogonal targets, matched midpoint, N = 3..12")


def slack():
    for N in range(2, 21):
        K = 1+0.5/N
        lam = np.array([1/K]*(N-1) + [N-(N-1)/K])
        assert np.min(K*lam) > 1-1e-12 and abs(lam.sum()-N) < 1e-12
        signs = np.sign(lam-1)
        assert abs(signs@(lam-1) - 2*(N-1)*(1-1/K)) < 1e-12
        for power in (1, 3, 6, 9):
            t = 10.**(-power)/N
            # The projection p=(1-extra)/2 is zero in the original block.
            w = (N - ((1-t)*N-t*N))/2
            assert 0 < w < 1
            assert w*w-w < 0
    print("Relative bound attained and additive counterexample at 4 scales, N = 2..20")


if __name__ == "__main__":
    ceilings()
    examples()
    slack()
