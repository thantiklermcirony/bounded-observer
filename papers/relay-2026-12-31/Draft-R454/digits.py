"""R454. Exact integer carry identities and floating-point chain checks.

A single slot and one label suffice for the free Hamiltonian. Also test
two labels and the depth-0, 1, 2 creation and contraction blocks below.
Requires Python 3.11, NumPy, SciPy. No sampling.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from functools import lru_cache, reduce
from itertools import product
from math import prod
import numpy as np
from scipy.linalg import hessenberg
from scipy.sparse import bmat, block_diag, csr_matrix, eye, kron
from scipy.sparse.linalg import norm as sparse_norm


def counts(m):
    # Object arrays keep all convolutions and squared counts in Python integers.
    return reduce(np.convolve, [np.ones(m, dtype=object)]*4)


def components(bases):
    t = len(bases)
    ranges = [counts(m) for m in bases]
    def c(i):
        return C[i] if 0 <= i < len(C) else 0

    # The final high digit can exceed m-1. Internal carries run from 0 to 3.
    for pair in product(range(4), repeat=2*(t-1)):
        r = (0,) + pair[:t-1] + (0,)
        s = (0,) + pair[t-1:] + (0,)
        parts = []
        for i in reversed(range(t)):
            m, C = bases[i], ranges[i]
            weights = tuple(c(a+m*r[i+1]-r[i])*c(a+m*s[i+1]-s[i])
                            for a in range(4*m if i == t-1 else m))
            if not any(weights):
                break
            parts.append((i, weights))
        else:
            yield parts


@lru_cache(None)
def chain(m, unit, weights):
    # Site one has the specified spectral measure. Drop zero-weight modes.
    digit = np.flatnonzero(weights)
    energy = np.pi/2*unit*(digit-2*(m-1))
    p = np.array(weights, float)[digit]/sum(weights)
    U = np.eye(len(p))
    if len(p) > 1:
        v = np.sqrt(p) - U[:, 0]
        U -= 2*np.outer(v, v)/(v @ v)
    T, Q = hessenberg((U*energy) @ U.T, calc_q=True)
    U = U @ Q
    A = np.diag(np.diag(T, 1), 1)
    T = A + A.T + np.diag(np.diag(T))
    assert np.allclose(U[:,0], np.sqrt(p), atol=1e-12, rtol=0)
    assert np.allclose(np.linalg.eigvalsh(T), energy, atol=1e-10, rtol=0)
    width = abs(energy).sum()
    if len(p) <= 7:
        # Independently diagonalize the complete hard-core spin Hamiltonian.
        n = len(p)
        spin = np.zeros((2**n,)*2)
        for word in range(2**n):
            for a in range(n):
                if word & (1 << a):
                    spin[word, word] += T[a,a]
                    if a+1 < n and not word & (2 << a):
                        other = word ^ (3 << a)
                        spin[word, other] = spin[other, word] = T[a,a+1]
        assert abs(np.ptp(np.linalg.eigvalsh(spin))-width) < 1e-10
    return unit*digit, energy, U, T, width


def stack(H, launch):
    # Two scalar jumps with nontrivial relative phase. Newest slot first.
    H = kron(eye(2), csr_matrix(H))
    b = csr_matrix(np.kron([.6, .8j], launch)[:,None])
    I = eye(H.shape[0])
    V = bmat([[csr_matrix((1,1)), None, None],
              [b, csr_matrix(H.shape), None],
              [None, kron(b,I), csr_matrix((I.shape[0]**2,)*2)]], format="csr")
    free = block_diag([csr_matrix((1,1)), H, kron(H,I)+kron(I,H)])
    return free, V, V.getH()


def check(bases, depth_two=False):
    t = len(bases)
    M = prod(bases)
    costs = [prod(bases[:i+1])*m for i,m in enumerate(bases)]
    assert prod(x**(2**i) for i,x in enumerate(costs))==M**(2**t)
    C = counts(M)
    total = np.zeros_like(C)
    D = np.pi/2*(np.arange(len(C))-2*(M-1))
    g = np.array(C,float)/(2*C[2*(M-1)])
    gram = np.zeros((len(D),)*2)
    e_free = e_launch = width = slots = sites = active = 0
    blocks, maps, starts = [], [], []
    for parts in components(bases):
        active += 1
        labels, energy, U, T = np.array([0]), np.zeros(1), np.eye(1), np.zeros((1,1))
        mult = np.array([1],dtype=object)
        for i, weights in parts:
            digits, e, u, h, w = chain(bases[i],prod(bases[:i]),weights)
            labels = np.add.outer(labels,digits).ravel()
            energy = np.add.outer(energy,e).ravel()
            mult = np.kron(mult,np.array([v for v in weights if v],dtype=object))
            U = np.kron(U,u)
            T = np.kron(T,np.eye(len(h))) + np.kron(np.eye(len(T)),h)
            width += w
            sites += len(e)
        assert np.all((0 <= labels) & (labels < len(C)))
        assert np.max(abs(energy-D[labels])) < 1e-10
        np.add.at(total, labels, mult)
        slots += len(T)
        # Embed the original energy vector along its launch component
        # within each degenerate eigenspace, then rotate to position basis.
        P = np.zeros((len(T),len(D)))
        P[np.arange(len(T)),labels] = np.sqrt(mult.astype(float))/C[labels].astype(float)
        W = U.T @ P
        launch = np.zeros(len(T))
        launch[0] = np.sqrt(float(prod(sum(a) for _,a in parts)))/(2*C[2*(M-1)])
        gram += W.T @ W
        e_free += np.linalg.norm(T @ W - W*D)**2
        e_launch += np.linalg.norm(W @ g - launch)**2
        if depth_two:
            blocks.append(T)
            maps.append(W)
            starts.append(launch)
    assert np.array_equal(total,C*C)
    assert np.linalg.norm(gram-np.eye(len(C))) < 1e-10
    assert e_free**.5 < 1e-10 and e_launch**.5 < 1e-10
    assert abs(np.ptp(D)-2*np.pi*(M-1)) < 1e-10
    assert abs(abs(D).sum()-np.pi*(M-1)*(2*M-1)) < 1e-10
    if depth_two:
        W = kron(eye(2),csr_matrix(np.vstack(maps)))
        lift = block_diag([eye(1),W,kron(W,W)]).tocsr()
        new = stack(block_diag(blocks),np.concatenate(starts))
        old = stack(np.diag(D),g)
        for A,B in zip(new,old):
            assert sparse_norm(A @ lift - lift @ B) < 1e-10
        print("Depth 2, two labels. Free motion, creation and adjoint passed.")
    radix = "x".join(map(str,bases))
    print(f"{radix:8} {M:4} {active:4}/{16**(t-1):<4} {len(D):5} {slots:6}"
          f" {sites:6} {np.ptp(D)/np.pi:7.0f} {abs(D).sum()/np.pi:9.0f} {width/np.pi:10.1f}")


if __name__ == "__main__":
    print("Per slot, one label. Widths in pi units. Embedded, original full, digit full.")
    print("radices     M  active    modes  slots  sites   embed  original     digits")
    for radix, digits in [(2,2),(4,2),(8,2),(16,2),(2,3),(3,3),(4,3)]:
        check([radix]*digits,depth_two=(radix,digits)==(2,2))
    for bases in [[4,2],[9,3],[16,4],[25,5],[16,4,2]]:
        check(bases)
    print("All integer weights exact. Isometry, dynamics and launch residuals below 1e-10.")
