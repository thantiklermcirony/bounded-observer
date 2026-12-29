"""Commuting imitation of a rotating spin. All measurements are synthetic.

The orbit tests use direct matrix evolution of each construction. Integer and
rational checks are separate from floating point comparisons.
"""
from fractions import Fraction as F
from itertools import product
from math import exp, pi, sqrt

import numpy as np


def cross(a):
    x, y, z = a
    return np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def rotation(a, angle):
    k = cross(a)
    return np.eye(3) + np.sin(angle)*k + (1-np.cos(angle))*(k@k)


def cube(a):
    v = np.array(list(product((-1, 1), repeat=3)))
    W = v/np.sqrt(8.)
    H = 1j*W@cross(a)@W.T

    def reset(i, s):
        return (1+s*v[:, i])/4.
    return v, H, reset


def diagonal(signs):
    # Six joint labels. The two blocks have opposite labels, identical motion.
    u = np.ones((3, 3))-2*np.eye(3)
    v = np.vstack((u, -u))*signs
    modes = np.exp(2j*np.pi*np.arange(3)/3)
    b = modes.conj()/np.sqrt(3.)
    H = -np.prod(signs)*np.kron(np.eye(2), np.outer(b,b.conj()))

    def reset(i, s):
        y = (1-modes[i]*modes.conj())/np.sqrt(6.)
        return np.kron([1,0] if s*signs[i] == 1 else [0,1], y)
    return v, H, reset


def verify_machine(v, H, reset, a, width):
    D = len(v)
    assert np.all(v.sum(axis=0) == 0)
    assert np.max(abs(H-H.conj().T)) < 1e-13
    e, U = np.linalg.eigh(H)
    assert abs(np.ptp(e)-width) < 1e-12
    for i, s in product(range(3), (-1,1)):
        state = reset(i,s)
        assert abs(np.linalg.norm(state)-1) < 1e-13
        assert np.max(abs(state*(v[:,i]-s))) < 1e-13
    # The tracial initial state need not return when the outcome is forgotten.
    assert np.linalg.matrix_rank(sum(np.outer(reset(0,s),reset(0,s).conj())
                                    for s in (-1,1)), tol=1e-9) == 2
    # Probe choice 0 and probe choice 1 leave different preparations.
    sigma = [sum(np.outer(reset(i,s),reset(i,s).conj())/2 for s in (-1,1))
             for i in range(3)]
    assert np.linalg.norm(sigma[0]-sigma[1]) > .2
    # Actual first state is I/D. A single tracial sign is fair at every delay.
    trials=0
    for t in [0., 1e-5, .1, .772, pi/2, pi, 4.123, 7*pi/4, 2*pi, 91.31]:
        W = (U*np.exp(-1j*e*t))@U.conj().T
        for i,s in product(range(3), (-1,1)):
            p=abs(W@reset(i,s))**2
            means = p@v
            ideal = s*rotation(a,t)[:,i]
            assert np.max(abs(means-ideal)) < 2e-12
            if D == 8:
                assert np.max(abs(p-(1+v@ideal)**2/16)) < 2e-12
            trials+=3
    return trials


def exact_checks():
    vertices=list(product((-1,1),repeat=3))
    # Through the third joint moment, the Walsh columns have the required signs.
    for j in range(3):
        assert sum(v[j] for v in vertices)==0
        for k in range(3):
            assert sum(v[j]*v[k] for v in vertices)==8*(j==k)
            for l in range(3):
                assert sum(v[j]*v[k]*v[l] for v in vertices)==0
    tetra=[v for v in vertices if np.prod(v)==1]
    for i,s in product(range(3),(-1,1)):
        pair=[v for v in tetra if v[i]==s]
        assert len(pair)==2
        for j in range(3):
            assert sum(v[j] for v in pair)==2*s*(i==j)
    # At a fixed angle < arccos(1/3), a corner can land on a corner only
    # when it is fixed. Count this without floating point rotations.
    count={6:0,8:0}
    for a in product(range(-3,4),repeat=3):
        if a==(0,0,0):
            continue
        forced=0
        for v in vertices:
            fixed=all(a[i]*v[0]==a[0]*v[i] for i in (1,2))
            forced+=int(not fixed)
        assert forced==(6 if len(set(map(abs,a)))==1 else 8)
        count[forced]+=1
    print("Integer directions on [-3,3]^3 excluding zero. Forced 6:", count[6],
          "forced 8:", count[8])


def finite():
    # Distribution-free interval implication, all arithmetic rational.
    cap=F(55,100)
    rare=F(2,1000)
    assert (1-cap)*rare==F(3,100)**2
    b=cap+F(3,100)
    # The larger square-root bound keeps the final test rational.
    r=F(5,100)
    assert rare<r*r
    c=(2*b+r-1)/(2*(1-b))
    assert c==F(1,4)
    # cos^2(5 pi/12) = (2-sqrt(3))/4 > 1/16
    assert F(7,4)**2>3
    print("Calibrated band test. Upper bound on cos(width*T/2):",c,
          "when width*T < pi.")
    n=5000
    alpha=2*exp(-2*n*.025**2)+2*exp(-n*.002)
    beta=2*exp(-2*n*.025**2)
    assert alpha<.004 and beta<.00387
    print("Four schedules x 5000. False flag bound %.8f. Ideal miss bound %.8f."
          %(alpha,beta))
    # Separate stability check for the 8 corners, one rotation about +Y.
    assert 3*F(1,8)+1 < sqrt(2.)
    print("Corner test at pi/4 about Y: coordinate error 1/8 still forces all 8.")


if __name__=='__main__':
    exact_checks()
    total=0
    for a in ([0,1,0],[1,2,3],[1,-2,0],[1,1,1],[-1,1,1.01]):
        a=np.array(a)/np.linalg.norm(a)
        total+=verify_machine(*cube(a),a,2.)
    print("Eight labels, spectral width 2. Checked",total,"conditional means.")
    total=0
    for d in product((-1,1),repeat=3):
        signs=np.array(d)
        total+=verify_machine(*diagonal(signs),signs/sqrt(3),1.)
    print("Six labels, spectral width 1. Checked",total,"conditional means.")
    finite()
