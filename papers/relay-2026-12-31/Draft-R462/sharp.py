"""R462. Synthetic tests of the sharp uniform-wait constants.

Python 3.11 and NumPy. Each permutation is enumerated. The candidate
is fixed, and the time averages use deterministic quadrature or sums.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import permutations
from math import ceil, log, log1p, pi

import numpy as np

tol = 2e-10
nodes, weights = np.polynomial.legendre.leggauss(48)
nodes, weights = (1+nodes)/2, weights/2


def adj(A):
    return A.conj().swapaxes(-2,-1)


def close(x,y):
    assert np.max(abs(x-y)) < tol


def group(n,copies=1):
    # The same permutation acts on all copies of the natural representation.
    perm = np.array(list(permutations(range(n))))
    transpositions = (perm != np.arange(n)).sum(axis=1) == 2
    return np.kron(np.eye(copies),np.eye(n)[perm]),transpositions


def evolve(H):
    E,V = np.linalg.eigh(H)
    return lambda t: (V*np.exp(-1j*t*E)) @ adj(V)


def experiment(P,edges,rho,U,V):
    # rho is the diagonal of the stationary density. Use both branches
    # literally, then check the twirling formula by a different calculation.
    def squared(X):
        return (abs(X)**2*rho).sum(axis=(-2,-1))

    probabilities = squared(P @ U - U @ (adj(V) @ P @ V))/4
    q = probabilities.mean()
    r = probabilities[edges].mean()
    W = U @ adj(V)
    mean = (P @ W @ adj(P)).mean(axis=0)
    close(q,squared(W-mean)/2)
    n = int(round((1+np.sqrt(1+8*edges.sum()))/2))
    assert 2*q <= (n-1)*r+tol
    assert probabilities.max() <= 2*q+tol
    return q,r


def modes(H):
    # Transform X to X sqrt(rho) to use ordinary Hilbert-Schmidt geometry.
    # When H commutes with rho the modes are the matrix units in its basis.
    E,U = np.linalg.eigh(H)
    n = len(E)
    vectors = np.einsum("ia,jb->ijab",U,U.conj()).reshape(n*n,n*n)
    return (E[:,None]-E).ravel(),vectors


def spectrum(P,rho,H,K):
    a,A = modes(H)
    b,B = modes(K)
    # R has columns vec(P sqrt(rho)) / sqrt(n!), so M = R R*.
    R = (P*np.sqrt(rho)).reshape(len(P),-1).T/np.sqrt(len(P))
    M = R @ adj(R)
    generator = (B*b) @ adj(B)
    close(M @ generator,generator @ M)
    masses,frequencies = [],[]
    # Round only to group numerically degenerate frequency eigenspaces.
    for w in np.unique(b.round(11)):
        Q = B[:,abs(b-w)<1e-10]
        projected = Q @ (adj(Q) @ A)
        masses.extend((abs(adj(R) @ projected)**2).sum(axis=0))
        frequencies.extend(a-w)
    c,f = np.array(masses),np.array(frequencies)
    close(c.sum(),1.)
    assert min(c)>=0.
    return c,f


def spectral_test():
    # Unequal weights on two copies. The true generator can act differently
    # in the two copies. The proposal preserves the common exchange algebra.
    n = 4
    P,edges = group(n,2)
    rho = np.repeat([.79,.21],n)/n
    E = P[edges]
    K = sum(np.cos(j+.4)*S for j,S in enumerate(E))
    K += np.diag(np.repeat([.6,-.3],n))  # commutant contribution
    rng = np.random.default_rng(462)
    H = np.zeros((2*n,2*n),complex)
    for i in (0,n):
        C = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        H[i:i+n,i:i+n] = (C+adj(C))/3
    for X in (H,K,*P):
        close(X @ np.diag(rho),np.diag(rho) @ X)
    assert np.linalg.norm(H @ K-K @ H)>1.
    U,V = evolve(H),evolve(K)
    c,f = spectrum(P,rho,H,K)
    T = 2.1

    def direct(t):
        q,r = experiment(P,edges,rho,U(t),V(t))
        close(q,c @ np.sin(f*t/2)**2)
        return np.array([q,r])

    continuous = weights @ np.array([direct(t*T) for t in nodes])
    close(continuous[0],c @ (1-np.sinc(f*T/pi))/2)
    grid = np.array([direct(t) for t in np.linspace(0,T,37)])
    assert grid[:,0].max() <= 3*grid[:,0].mean()+tol
    print("Nonuniform state, n=4. Direct probabilities agree with the mode sum.")
    print("Mean minus probability            full group    single swap")
    print("Uniform interval                  %10.7f     %10.7f"%tuple(continuous))
    print("Uniform grid, 37 times             %10.7f     %10.7f"%tuple(grid.mean(axis=0)))


def time_tests():
    angles = np.linspace(0,pi,2049)
    for L in range(1,65):
        loss = np.sin(np.outer(np.arange(L+1),angles/2))**2
        assert (loss.max(axis=0) <= 3*loss.mean(axis=0)+tol).all()
    x = 12*angles
    peak = 2*np.sin(np.minimum(x,pi)/2)**2
    assert (peak <= 3*(1-np.sinc(x/pi))+tol).all()
    print("Scalar checks passed on 2,049 frequencies and 64 grid lengths.")


def witnesses(n):
    P,edges = group(n)
    rho = np.ones(n)/n
    I = np.eye(n)
    u = np.ones(n)/np.sqrt(n)
    v = (I[0]-I[1])/np.sqrt(2.)
    A = 2*np.outer(u,u)-I
    H = np.outer(u,v)+np.outer(v,u)
    close(A,2*P.mean(axis=0)-I)
    close(A @ H,-H @ A)
    close((P @ H @ adj(P)).mean(axis=0),np.zeros_like(H))
    close(sum(H-S @ H @ S for S in P[edges]),n*H)
    U = evolve(H)

    def ratios(W,mean):
        # One explicit contraction at one tested time lower-bounds the
        # supremum, avoiding any numerical optimization over contractions.
        error = np.linalg.norm(W @ A-A @ W)**2/n
        r = error/mean
        assert r[0] <= 24+tol and r[1] <= 12*(n-1)+tol
        return r

    for x in (.1,.01,.001):
        avg = weights @ np.array([experiment(P,edges,rho,U(t*x),I) for t in nodes])
        cont = ratios(U(x),avg)
        # A rotated reflection at time one, exactly periodic after time two.
        w = np.cos(x/2)*u-np.sin(x/2)*v
        Z = evolve(pi*np.outer(w,w))
        close(Z(2),I)
        g = np.mean([experiment(P,edges,rho,Z(t),I) for t in (0,1,2)],axis=0)
        grid = ratios(Z(1),g)
        print(f"{n:2} {x:7.3f}    {cont[0]:10.6f} {cont[1]:11.6f}"
              f"    {grid[0]:10.6f} {grid[1]:11.6f}")
    for r in (cont,grid):
        assert min(r/np.array([24,12*(n-1)])) > .99999


if __name__ == "__main__":
    time_tests()
    spectral_test()
    print("Normalized trace. Witness error squared divided by mean minus probability.")
    print(" n       x   interval full        swap     grid full        swap")
    for size in (4,5):
        witnesses(size)
    trials = ceil(log(.01)/log1p(-.01/24))
    def enough(m):
        return 100*2399**m <= 2400**m
    assert enough(trials) and not enough(trials-1)
    print(f"At tolerance 0.1 and risk 1%, the full-group bound needs {trials:,} trials.")
