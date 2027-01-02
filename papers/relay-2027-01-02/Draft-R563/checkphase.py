"""Independent phase audit. Python 3 and NumPy. No input files or simulation seeds."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import itertools
from fractions import Fraction as F
import numpy as np


def parts(n, bound):
    if not n:
        yield ()
    for j in range(1, min(n, bound)+1):
        for tail in parts(n-j, j):
            yield (j,)+tail


def score(p, a, N):
    # 4-dimensional color mode counts, as unordered block pairs and internal generators
    ordinary = sum(2*u*v for u, v in itertools.combinations(p, 2))
    b = sum(x*x-1 for x in p)
    z = len(p)-1
    return F(3, 2)*ordinary+b + 2*N*(b*min(a, F(1, 4)) + z*min(a, F(1)))


def check_partitions():
    tally = 0
    for q in range(2, 13):
        P = list(parts(q, q))
        for N in range(1, 5):
            low = F(q-2, 4*N*q)
            high = F(3, 4)
            for a in sorted({low, low/2, (high+low)/2, F(0), F(1,4), high,
                             F(7,8), F(1), F(3,2)}):
                scores = {p:score(p, a, N) for p in P}
                best = min(scores.values())
                found = {p for p in P if scores[p] == best}
                expect = set()
                if a <= low or (a > high and N == 1):
                    expect.add((q,))
                if low <= a < high:
                    expect.add((1,)*q)
                if a == high:
                    expect.update(p for p in P if N == 1 or max(p) <= 2)
                if a > high and N >= 2:
                    expect.add((2,)*(q//2)+(1,)*(q%2))
                    if N == 2 and a >= 1 and q%2:
                        expect.add((3,)+(2,)*((q-3)//2))
                assert found == expect, (q,N,a,found,expect)
                tally += 1
    print("Exact rational partition comparisons:",tally)


I = np.eye(2)
X, Y, Z = I[::-1], np.array([[0,-1j],[1j,0]]), np.diag([1., -1.])
spin = (I, 1j*X, 1j*Y, 1j*Z)


def su2(n):
    m = np.arange(n)-(n-1)/2
    c = (n**2-1)/4
    raising = np.diag(np.sqrt(c-m[:-1]*(m[:-1]+1)), -1)
    return ((raising + raising.T)/2, (raising-raising.T)/(2j), np.diag(m))


def traceless(n):
    columns = []
    for i in range(n):
        for j in range(n):
            if i != j:
                columns.append(np.outer(np.eye(n)[i], np.eye(n)[j]))
    for i in range(1, n):
        columns.append(np.diag([1]*i+[-i]+[0]*(n-i-1))/np.sqrt(i*(i+1)))
    return np.array(columns).reshape(n*n-1, n*n).T


def compact_D(H):
    n = H.shape[1]
    B = traceless(n)
    D = 0
    for g, M in zip(spin, H):
        # Work in eigenvectors of the commutator, with row-major vectorization.
        val, A = np.linalg.eigh(M)
        P = np.kron(A, A.conj())
        T = P.conj().T @ B
        sine = np.sin(val[:,None]-val).ravel()
        D = D+np.kron(g, T.conj().T @ (sine[:,None]*T))
    return D


def make_H(p, beta, middle=False):
    n = sum(p)
    t, s = beta**(-.5), beta**(-.25)
    H = np.zeros((4,n,n),complex)
    start = 0
    def edge(i,j,amp):
        H[1,i,j] = H[1,j,i] = amp
        H[2,i,j], H[2,j,i] = -1j*amp, 1j*amp
    for a, size in enumerate(p):
        b = slice(start,start+size)
        H[0,b,b] = .32*a*np.eye(size)
        if a:
            edge(0 if a == 1 else start-p[a-1],start,t)
        if middle and a == 0:
            assert size == 3
            r = beta**(-.125)
            H[0,:3,:3] += r*np.diag([-1/3,-1/3,2/3])
            H[1:,:2,:2] = s*np.array(su2(2))
            edge(0,2,t/r)
        else:
            H[1:,b,b] = s*np.array(su2(size))
        start += size
    return H


def powers(p, a, middle=False):
    # Exponents of singular values with spin repetitions at a two-scale witness.
    outer = sum(p)**2 - sum(x*x for x in p)
    B = sum(x*x-1 for x in p)
    exps = [0.]*outer+[1.]*(len(p)-1)
    if middle:
        exps += [.125]*4 + [.625]
        B -= 5
    exps += [.25]*B
    return np.repeat(sorted(min(a,x) for x in exps),2)


def check_matrices():
    b1,b2 = 2.**28,2.**40
    errors = []
    for n in range(2,7):
        for p in parts(n,n):
            sv1,sv2 = (np.linalg.svd(compact_D(make_H(p, b)),compute_uv=False) for b in (b1,b2))
            for a in (.125,.5,1.,2.):
                slopes = np.log(np.hypot(sv1,b1**(-a))/np.hypot(sv2,b2**(-a)))/np.log(b2/b1)
                errors.append(max(abs(slopes-powers(p,a))))
    print("Massive and nearly massless compact witnesses:",len(errors))
    print("Max two-scale singular-value slope error:",f"{max(errors):.6f}")
    assert max(errors) < 0.03
    print("Nested triple split r = beta^(-1/8)")
    for p in ((3,),(3,2),(3,2,2)):
        sv1,sv2 = (np.linalg.svd(compact_D(make_H(p, b, True)),compute_uv=False) for b in (b1,b2))
        slopes = np.log(sv1/sv2)/np.log(b2/b1)
        ideal = powers(p,2.,True)
        err = max(abs(slopes-ideal))
        print(p,"max slope error",f"{err:.6f}", "det exponent",f"{sum(slopes):.6f}",
              "predicted",f"{sum(ideal):.6f}")
        assert err < .03
    H = np.zeros((4,2,2))
    H[0,0,0] = np.pi
    assert np.linalg.norm(compact_D(H)) < 1e-14
    print("Separated pi phases: compact derivative vanishes to numerical precision.")


if __name__ == "__main__":
    check_partitions()
    check_matrices()
