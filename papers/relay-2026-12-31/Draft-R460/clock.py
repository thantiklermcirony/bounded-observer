"""Numerical checks of an autonomous rank detector. Synthetic only."""
from fractions import Fraction as Q
from itertools import permutations
from math import comb, pi, sin, log2
from collections import Counter
import numpy as np
from rank import sequence

N, L, R = 38, 128, 4
bad = list(range(N-1, -R, -1))
assert len(bad) == 41


def mass(p, lo, hi, L=L):
    return sum(comb(L, j)*p**j*(1-p)**(L-j) for j in range(lo, hi+1))


def coefficients(c, L=L):
    u = np.arange(1, L+1)
    factors = [(c-z)/(-R-z) for z in bad] + [1.]*(L-len(bad))
    return np.sqrt(u*(L+1-u))/L*np.array(factors)


def evolve(c, t, L=L):
    a = coefficients(c, L)
    H = np.diag(a, 1)+np.diag(a, -1)
    e, V = np.linalg.eigh(H)
    amp = V@(np.exp(-1j*t*e)*V[0, :])
    assert abs(np.vdot(amp, amp)-1) < 1e-12
    return abs(amp)**2


def partitions(n, h, top):
    if n == 0:
        yield ()
        return
    if h == 0:
        return
    for l in range(1, min(n, top)+1):
        for a in partitions(n-l,h-1,l):
            yield (l,)+a


def sectors():
    # Last-box contents of all null shapes; every removable corner occurs.
    for j in range(5, N+1):
        last = {s[i]-1-i for s in partitions(j, R, j) for i in range(len(s))
                if i+1 == len(s) or s[i] > s[i+1]}
        assert last == set(range(-3,j))
    print("Rank <=4 last contents at j=5..38 cover -3..j-1.")
    # Five distinct letters. Position swaps on regular orbit, no tableau code.
    words = list(permutations(range(5)))
    idx = {w:i for i,w in enumerate(words)}
    J = np.zeros((5,len(words),len(words)), dtype=int)
    for k,w in enumerate(words):
        for j in range(5):
            for i in range(j):
                x = list(w)
                x[i],x[j] = x[j],x[i]
                J[j,idx[tuple(x)],k] += 1
    for A in J:
        for B in J:
            assert np.array_equal(A@B,B@A)
    e,V = np.linalg.eigh(J[4])
    signs = np.array([(-1)**sum(w[i]>w[j] for j in range(5) for i in range(j))
                      for w in words])
    assert np.max(abs(J[4]@signs+4*signs)) == 0
    assert abs(e[0]+4) < 1e-12 and e[1] > -3.1
    print("S5 regular orbit J5 multiplicities", sorted(Counter(np.rint(e).astype(int)).items()))
    assert np.max(abs(np.outer(V[:,0],V[:,0])-np.outer(signs,signs)/120)) < 1e-12


def cost():
    eff = N-R
    first = Q(1, L)*(1+sum(Q(j-1+37,41)**2 for j in range(5, N+1)))
    print("Controlled swap terms",sum(range(4,N)),"grouped by pointer")
    print("Blank levels", L+1, "pointers",eff+1, "bits in joint level count %.6f"%
          ((eff+1)*log2(L+1)))
    print("Interaction norm upper bound",1+sum(j+2 for j in range(5,N+1)))
    print("Initial interaction variance upper bound",first,"= %.9f"%float(first))
    print("First transfer time at unit rate = %.8f"%(pi*L/2))


def check():
    for c in bad:
        a = coefficients(c)
        assert a[bad.index(c)] == 0 and np.count_nonzero(a == 0)==1
    err = 0
    for depth in (41,L):
        for f in (.09,.31,.5,.63,.82,1.,1.49,2.2):
            t = f*depth*pi/2
            p = sin(t/depth)**2
            P = evolve(-R,t,depth)
            expected = np.array([comb(depth,j)*p**j*(1-p)**(depth-j)
                                 for j in range(depth+1)])
            err = max(err,max(abs(P-expected)))
    assert err < 1e-11
    print("All 41 exact barriers. Target law matches direct evolution within 1e-11.")
    print("Fraction of peak time     target passes         pilot ready")
    for f in (.25,.4,.5,.6,.7,.8,1.,1.2,1.5,2.):
        P = evolve(-4,f*pi*L/2)
        print("%9.2f                %.10f           %.10f"%(f,sum(P[41:]),sum(P[96:])))


def budgets():
    low = mass(Q(17,32),96,L)
    high = mass(Q(17,32),0,40)
    tail = mass(Q(7,8),0,95)
    base = sequence((3,3,1,1,1,1,1,1),4,N)[-1]
    print("Uniform pilot split, early and late %.12g %.12g"%(float(low), float(high)))
    print("Pilot failure bound at p>=7/8 %.12g"%float(tail))
    upper = base+max(low,high)
    print("Joint wrong decision at arbitrary inspection < %.10f"%(float(upper)+1e-10))
    print("Failure including abstention at p>=7/8 < %.10f"%(float(upper+tail)+1e-10))
    assert upper < Q(8328,10**6) and upper+tail+Q(16,10000) < Q(1,100)
    assert upper+tail < Q(8362,10**6)


if __name__ == "__main__":
    sectors()
    cost()
    check()
    budgets()
