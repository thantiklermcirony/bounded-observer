"""Dimensionless moving-target checks. Run with Python 3 and NumPy."""
from fractions import Fraction as F
from math import pi, sqrt
import numpy as np


def simultaneous(K, N):
    # Permutation symmetry reduces the bit space to N+1 pair counts.
    # The normalized weight-n vector has upward matrix element sqrt((N-n)(n+1)).
    q = K**-3
    g = q/K
    T = pi/(2*g)
    B = N*q**2*((K-1)/4+N/2)
    j = np.arange(K)
    p = (j-(K-1)/2)*q/2
    c = np.sqrt(2/(K+1))*np.sin(pi*(j+1)/(K+1))
    f = c*np.exp(-0.5j*T*p*p)
    free = np.pad(f, (0,2*N))
    shifted = np.roll(free,2*N)*(-1j)**N
    psi = np.zeros((K+2*N,N+1), complex)
    n = np.arange(N+1)
    off = np.sqrt((N-n[:-1])*(n[:-1]+1))
    flip = np.diag(off,1)+np.diag(off,-1)
    for i in range(K):
        detuning = p[i]*n*q + (n*q)**2/2
        assert max(abs(detuning)) <= B*(1+1e-12)
        e, U = np.linalg.eigh(flip+np.diag(detuning/g))
        psi[i+2*n,n] = f[i]*(U @ (np.exp(-.5j*pi*e)*U[0,:]))
    assert abs(np.linalg.norm(psi)-1) < 1e-12
    failure = np.linalg.norm(psi[:,:-1])**2
    assert failure <= (T*B)**2 + 1e-12
    refs = np.zeros_like(psi)
    refs[:,N] = shifted
    assert np.linalg.norm(psi-refs) <= T*B+1e-12
    rho = psi @ psi.conj().T
    difference = rho-np.outer(free,free.conj())
    dist = abs(np.linalg.eigvalsh(difference)).sum()/2
    lower = 2*(1-failure)*N/(K-1+2*N)
    upper = 2*T*B+2*pi*N/(K+1)
    assert lower-1e-12 <= dist <= upper+1e-12
    return failure,lower,dist,upper


def resonant(K):
    q = F(1,K**3)
    grid = q*q/8
    E = 8*q/3
    worst = F(0)
    before, after = set(), set()
    for j in range(K):
        p = (j-(K-1)//2)*q/2
        before.add(p)
        after.add(p+q)
        delta = ((p+q)**2-p*p)/2
        left, right = 7*E/8-delta/2, E/8-delta/2
        a, b = -3*left/2, 3*right/2
        assert all((t/grid).denominator==1 for t in (p,p+q,-2*q,a,b))
        assert left>right>0
        assert p-2*q == p+q+a+b
        assert p*p/2+E == (p+q)**2/2+left+right
        assert (-3*E/4-a-b)==q
        worst = max(worst,abs(left/right-7))
    assert len(before-after)==len(after-before)==2
    assert worst <= F(4,K**2)
    return float(worst)


if __name__ == '__main__':
    print("Simultaneous channels | failure, lower, target distance, upper")
    for K in (15,31,63,127,255):
        for N in (1,int(sqrt(K))):
            print("%3d %2d   %.3e  %.6f  %.6f  %.6f"%(K,N,*simultaneous(K,N)))
    print("Resonant construction | maximum error in ratio, target distance")
    for K in (3,15,63,255,1023):
        print("%4d  %.6e  %.6f"%(K,resonant(K),2/K))
