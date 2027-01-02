"""Exact, local Hamiltonian jets for cold streams in a twisted initial shear.

All quantities are rational. The jet variable is t, not a spatial coordinate.
The stress comparison uses positive-spatial-metric mixed components. No field
equations beyond the initial constraints and second metric jet are integrated.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import numpy as np

I = np.array([[F(i == j) for j in range(3)] for i in range(3)])
H, s, kappa = F(13, 11), F(12, 11), F(1, 3)
rho0 = F(9)                             # four particles of energy two, one at rest
assert 3*H*H-s*s == kappa*rho0


def times(x, y):
    return [sum(x[j]*y[k-j] for j in range(k+1)) for k in range(3)]


def recip(x):
    u = [1/x[0]]
    for i in (1, 2):
        u.append(-u[0]*sum(x[j]*u[i-j] for j in range(1, i+1)))
    return u


def root(x):
    r = F(isqrt(x[0].numerator), isqrt(x[0].denominator))
    assert r*r == x[0] and r > 0
    v = x[1]/(2*r)
    return [r, v, (x[2]-v*v)/(2*r)]


def geometry(C, S, rate):
    assert C*C+S*S == 1
    B = H*I+s*np.array([[C, S, 0], [S, -C, 0], [0, 0, 0]], dtype=object)
    Bz = s*rate*np.array([[-S, C, 0], [C, S, 0], [0, 0, 0]], dtype=object)
    assert np.trace(B)**2-np.trace(B@B) == 2*kappa*rho0
    assert np.trace(Bz) == 0 and all(Bz[2] == 0)
    # Initial spatial Ricci is zero, P=2I, and h'=2hB.
    dB = -3*H*B+kappa*(2+(rho0-6)/2)*I
    h1, h2 = 2*B, 2*(B@B)+dB
    L = [I, -h1, h1@h1-h2]
    det = [F(1), np.trace(h1),
           np.trace(h2)+(np.trace(h1)**2-np.trace(h1@h1))/2]
    D = recip(root(det))
    assert D[2] == ((3*H)**2-np.trace(dB))/2
    return L, D, -2*Bz


def first(p, dL):
    # The first coefficients of the Hamiltonian and the z velocity are
    # linear in dL. Substituting its spatial derivative gives spatial jets.
    E = root([1+p@p, p@dL@p, F(0)])
    vz = times([p[2], (dL@p)[2], F(0)], recip(E))
    return E[1], vz[1]


def packet(g, initial, force=True, compression=True):
    L, D, L1z = g
    Ez, vzz = first(initial, L1z)
    # Eulerian current conservation and the canonical momentum equation.
    # Initial p and comoving density are uniform. Their first jets vanish.
    p = [initial, 0*initial, np.array([F(0), F(0), -Ez/2 if force else F(0)])]
    w = times(D, [F(1), F(0), -vzz/2 if compression else F(0)])
    lift = [sum(L[j]@p[i-j] for j in range(i+1)) for i in range(3)]
    E = root([F(i == 0)+sum(p[j]@lift[i-j] for j in range(i+1))
              for i in range(3)])
    dyad = [sum(np.outer(lift[j], p[i-j]) for j in range(i+1)) for i in range(3)]
    P = times(times(w, recip(E)), dyad)
    rho, momentum = times(w, E), times(w, p)
    scalar = [kappa*(np.trace(P[i])-rho[i]) for i in range(3)]
    return np.array([rho, *zip(*momentum), *zip(*(A.flat for A in P)), scalar],
                    dtype=object)


def streams(g, **options):
    def shot(v):
        return packet(g, np.array([F(x) for x in v]), **options)
    rest = shot((0, 0, 0))
    a, b = rest.copy(), rest.copy()
    for p in product((-1, 1), repeat=3):
        if p[0]*p[1]*p[2] == 1:
            a += shot(p)
        else:
            b += shot(p)
    return (a+b)/2, (a-b)/2


def main():
    count = 0
    q, a = F(5, 4), F(3, 5)
    assert q*q*(1-a*a) == 1
    axes = [(F(1), F(0)), (F(-1), F(0))]
    for r in (F(i, 5) for i in range(-9, 10) if i):
        axes.append(((1-r*r)/(1+r*r), 2*r/(1+r*r)))
    for C, S in axes:
        for rate in (F(0), F(1), F(-2), q*(1+a*C)):
            common, odd = streams(geometry(C, S, rate))
            assert common[0, 0] == rho0 and (common[1:4, 0] == 0).all()
            assert (common[4:13, 0].reshape(3, 3) == 2*I).all()
            assert (odd[:, :2] == 0).all() and (odd[:4, 2] == 0).all()
            want = s*rate*C*np.diag([F(-1, 2), F(-1, 2), F(3, 2)])
            assert (odd[4:13, 2].reshape(3, 3) == want).all()
            assert odd[-1, 2] == kappa*s*rate*C/2
            count += 1
    print(f'{count} exact jets, energy and momentum odd terms zero through degree 2')
    print('Mixed pressure odd [t^2] = s phi_prime cos(phi) diag(-1,-1,3)/2')
    fast, slow = [streams(geometry(C, S, q*(1+a*C))) for C, S in axes[:2]]
    assert (fast[0][-1] == slow[0][-1]).all()
    for bias in map(F, [-1, '-1/2', 0, '1/2', 1]):
        diff = fast[0][-1]-slow[0][-1]+bias*(fast[1][-1]-slow[1][-1])
        assert list(diff) == [0, 0, bias*kappa*s*q]
        print(f'bias {str(bias):>4}   [t^2](R_fast - R_slow) = {diff[2]}')
    for name in ('force', 'compression'):
        wrong = streams(geometry(F(1), F(0), q*(1+a)), **{name: False})[1]
        assert wrong[0, 2] != 0
        print(f'Omit {name}: spurious odd [t^2]rho = {wrong[0, 2]}')
    print('All comparisons exact. These are local Taylor coefficients only.')


if __name__ == '__main__':
    main()
