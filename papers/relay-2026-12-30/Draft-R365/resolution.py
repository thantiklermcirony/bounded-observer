"""R365. Exact small orbit counts, classical certificate and matrix tests."""
from fractions import Fraction as F
from itertools import product, permutations
from math import gcd, pi
import numpy as np


def length(m, q):
    h = 1
    while (g := gcd(m, q)) != 1:
        h *= g
        q //= g
    return m*h


def rotate(x, m):
    return x[1:]+((x[0]+1) % m,)


def orbits(m, q):
    seen = set()
    least = m*q
    for x in product(range(m), repeat=q):
        if x in seen:
            continue
        y, k = x, 0
        while y not in seen:
            seen.add(y)
            y, k = rotate(y, m), k+1
        assert y == x and k % length(m,q) == 0 and k//gcd(k,q) == m
        least = min(least, k)
    assert least == length(m,q)
    return len(seen)


def certificate():
    # B[p,r] twice the symmetric two-step score, summed over all four starts.
    P = list(permutations(range(4)))
    def score(p, r):
        return sum(r[p[i]] == (i+1) % 4 for i in range(4))
    B = {(p,r):score(p,r)+score(r,p) for p in P for r in P}
    A = [p for p in P if B[p,p] == 0]
    D = [p for p in P if B[p,p] == 4]
    assert len(A) == 16 and len(D) == 8
    assert max(B[p,r] for p in A for r in D) <= 4
    assert all(sum(max(0,B[p,r]-4) for r in A) <= 4 for p in A)
    assert max(B[p,r] for p in D for r in D) == 5
    assert all(min(B[p,r], B[r,t], B[t,p]) <= 4 for p,r,t in product(D,repeat=3))
    h = F(1,2)
    T = [[0,0,h,h],[1,0,0,0],[0,0,h,h],[0,1,0,0]]
    hits = [sum(T[i][j]*T[j][(i+1)%4] for j in range(4)) for i in range(4)]
    assert sum(hits)/4 == F(9,16)
    print("All 576 permutation pairs. Sharp monitored mean 9/16. Hit rates", *map(str,hits))


def random_reflection(r, rng):
    cols = rng.normal(size=(r,r))+1j*rng.normal(size=(r,r))
    W, _ = np.linalg.qr(cols)
    return (W*rng.choice([-1.,1.],r))@W.conj().T


def block_test(H):
    # Fourier square root of the four-shift with multiplicity r.
    r = H.shape[1]
    V = H*np.exp(1j*np.pi*np.arange(4)/4)[:,None,None]
    D = np.fft.fft(V,axis=0)/4
    U = np.block([[D[(b-a)%4] for a in range(4)] for b in range(4)])
    eye = np.eye(4*r)
    assert np.max(abs(U@U-np.roll(eye, r, axis=0))) < 1.e-11
    assert np.max(abs(U.conj().T@U-eye)) < 1.e-11
    paths = [U[r:2*r,b*r:(b+1)*r]@U[b*r:(b+1)*r,:r] for b in range(4)]
    success = sum(np.linalg.norm(a)**2 for a in paths)/r
    E = D.conj().transpose(0,2,1)@D
    B = np.fft.fft(E,axis=0)
    assert abs(success-sum(np.linalg.norm(x)**2 for x in B)/(4*r)) < 1.e-11
    if r%2:
        assert np.linalg.norm(B[1])**2 <= r-.75+1.e-11
        assert np.linalg.norm(B[2])**2 <= r-1+1.e-11
        assert success <= 1-5/(8*r)+1.e-11
    return success


def extremizer(r):
    H = np.zeros((4,r,r), complex)
    for j in range(4):
        # A swap on a pair, with the wrap phase removed.
        for k in range(0,r-1,2):
            H[j,k,k+1] = np.exp(1j*pi*j/4)
            H[j,k+1,k] = np.exp(-1j*pi*j/4)
        if r%2:
            H[j,-1,-1]=1
    return H


def main():
    total = sum(orbits(m,q) for m in range(2,7) for q in range(1,7))
    print("All length-1 to 6 tuples on 2 to 6 labels:",total)
    print("Four labels, subdivisions 1 to 16. Minimum dimensions:")
    print(*(length(4,q) for q in range(1,17)))
    assert length(4,256) == 1024
    certificate()
    for x in product([-1.,1.],repeat=4):
        assert abs(block_test(np.array(x)[:,None,None])-3/8)<1.e-12
    print("16 scalar square roots in one phase gauge. Every halfway success = 3/8.")
    rng=np.random.default_rng(365)
    for r in range(1,10):
        p = block_test(extremizer(r))
        cap = 1 - F(5*(r%2),8*r)
        assert abs(p-float(cap)) < 1.e-11
        for _ in range(80):
            block_test(np.array([random_reflection(r,rng) for j in range(4)]))
        print("Label width",r,"achieved",str(cap))
    print("720 additional Fourier block tests. Tolerance 1e-11.")


if __name__ == "__main__":
    main()
