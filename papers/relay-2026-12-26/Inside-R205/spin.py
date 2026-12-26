"""Checks for SU(2) rotations after rest transport. Indices are twice the spin."""
from math import comb, sqrt
from fractions import Fraction as F
from collections import defaultdict
import numpy as np


def nodes(N):
    # A common design for all spins s,t <= N/2.
    L = 2*N + 1
    M = N//2 + 1
    x, w = np.polynomial.legendre.leggauss(M)
    phase = np.exp(2j*np.pi*np.arange(L)/L)
    y, a, b = np.meshgrid((x+1)/2, phase, phase, indexing='ij')
    z, v = np.sqrt(y)*a, np.sqrt(1-y)*b
    return z.ravel(), v.ravel(), np.repeat(w/(2*L*L), L*L)


def sym(n, z, v):
    # k = [[z, -conj(v)], [v, conj(z)]]. Expand the two columns of k.
    D = np.zeros((len(z), n+1, n+1), complex)
    for j in range(n+1):
        for p in range(n-j+1):
            for q in range(j+1):
                i = p+j-q
                coef = sqrt(comb(n,j)/comb(n,i))*comb(n-j,p)*comb(j,q)
                D[:,i,j] += (coef*z**(n-j-p)*v**p*
                              (-v.conj())**q*z.conj()**(j-q))
    return D


def near(a, b):
    assert np.max(np.abs(a-b)) < 2e-12


def all_units(N):
    z, v, w = nodes(N)
    assert min(w) > 0
    near(sum(w), 1)
    blocks = []
    for n in range(N+1):
        D = sym(n, z, v)
        near(D.conj().transpose(0,2,1)@D, np.eye(n+1))
        # Independent representation-law check on successive group products.
        u, h = np.roll(z, 1), np.roll(v, 1)
        near(D@np.roll(D, 1, axis=0), sym(n, z*u-v.conj()*h, v*u+z.conj()*h))
        blocks.append(D.reshape(len(w), -1))
    A = np.hstack(blocks)
    d = np.concatenate([np.full((n+1)**2, n+1) for n in range(N+1)])
    # The rows and columns index all (n,a,b) and (m,i,j).
    near(d[:,None]*((A.conj().T*w)@A), np.eye(len(d)))
    assert np.all((abs(A).T@w)*d <= np.sqrt(d)+2e-12)
    return len(w), len(d)**2


def times_trace(poly):
    # Tr(k) chi_{n/2}(k) = chi_{(n+1)/2}(k) + chi_{(n-1)/2}(k).
    out = defaultdict(int)
    for n, c in poly.items():
        out[n+1] += c
        if n:
            out[n-1] += c
    return out


def alias():
    z, v, w = nodes(1)
    near(2*np.dot(w, z.conj()*sym(7,z,v)[:,0,0]), 1/8)
    print('Nine-node filter for spin 1/2 on a spin 7/2 highest weight gives 1/8.')
    # Integer character coefficients of chi_{1/2} times the even polynomial
    # (y-4)^2 (y-2)^2 (2y-1)^2 where y = Tr(k)^2.
    poly = {1: 1}
    for a, b in [(1,4), (1,2), (2,1)]:
        for _ in range(2):
            more = times_trace(times_trace(poly))
            poly = {n: a*c-b*poly.get(n,0) for n,c in more.items()}
    assert set(poly) == set(range(1,14,2)) and poly[1] > 0
    for y in (F(4), F(2), F(1,2), F(0), F(1), F(3), F(5), F(6)):
        # Polynomial chi_{(2j+1)/2}/Tr as a function of y.
        odd = {1: F(1), 3: y-2}
        for n in range(5,14,2):
            odd[n] = (y-2)*odd[n-2]-odd[n-4]
        assert sum(c*odd[n] for n,c in poly.items()) == (y-4)**2*(y-2)**2*(2*y-1)**2
    total = sum(c*(n+1) for n,c in poly.items() if c > 0)
    assert total == sum(-c*(n+1) for n,c in poly.items() if c < 0) > 0
    print('Integer coefficients indexed by twice the spin', sorted(poly.items()))
    print('Common normalization', total)
    print('Spin 1/2 probabilities', F(2*poly[1],total), 'and 0')
    positive = np.zeros(len(z),complex)
    negative = np.zeros(len(z),complex)
    for n,c in poly.items():
        chi = np.trace(sym(n,z,v), axis1=1, axis2=2)
        if c > 0:
            positive += c*chi/total
        else:
            negative -= c*chi/total
    near(positive, negative)
    near(np.min(np.abs((2*z.real[:,None])**2-np.array([2,.5])),axis=1), 0)
    print('The two normalized rotation responses coincide at all nine nodes.')


if __name__ == "__main__":
    for cap in (0,1,2,3,4,5,6):
        count, tested = all_units(cap)
        print('Spin cap %s, %d nodes, %d matrix-entry pairs checked.'%(F(cap,2),count,tested))
    alias()
