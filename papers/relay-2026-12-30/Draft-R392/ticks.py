"""Pauli rotation grids, shifted energy representatives, phase multiplicities."""
from itertools import product
from math import comb, cosh, log, pi
import numpy as np
from scipy.linalg import expm


def price(q,z):
    return np.log(q @ np.exp(-z)) + q @ z


def phases(n):
    return np.array([sum(comb(n,k) for k in range(r,n+1,4))/2**n for r in range(4)])


def cut(n,b):
    q=phases(n)
    costs=[price(q,b*((np.arange(4)-c)%4)) for c in range(4)]
    return min(costs),int(np.argmin(costs))


def check_cut():
    # Directly enumerate energy lifts for four possible phase values.
    lifts=np.array(list(product(range(-2,3),repeat=4)),dtype=float)
    quartet=None
    for b in [.1,.75,1.5,3.]:
        quartet=log(cosh(b/2))+log(cosh(b))
        z=b*(np.arange(4)+4*lifts)
        for n in range(1,19):
            q=phases(n)
            r,c=cut(n,b)
            assert r < quartet and r<=n*log(cosh(b/2))+1e-12
            trial=np.log(np.exp(-z)@q)+z@q
            assert abs(min(trial)-r)<1e-11
    print("72 exact phase-count examples, 625 integer lifts per example. Prices agree to 1e-11.")


def check_motion(n):
    # Tensor basis arranged so Y is diagonal, Z flips the Y eigenlabel.
    b=.75
    val,c=cut(n,b)
    k=np.array([sum(w) for w in product([0,1],repeat=n)])
    energies=b*((k-c)%4)
    W=np.diag(energies)
    h=np.diag(b*(k-n/2))
    z=np.kron(np.array([[0,1],[1,0]]),np.eye(2**(n-1)))
    x=np.kron(np.array([[0,-1j],[1j,0]]),np.eye(2**(n-1)))
    assert np.max(abs(.5j*(x@z-z@x)-np.kron(np.diag([1,-1]),np.eye(2**(n-1)))))<1e-12
    t=pi/(2*b)
    for j in (1,2,3,4):
        A=expm(-1j*W*j*t)@expm(1j*h*j*t)
        assert np.max(abs(A-A[0,0]*np.eye(len(A))))<1e-11
    p=phases(n-1)[(c-1)%4]
    for s in (.131,t/2,t):
        U=expm(-1j*W*s)
        a=np.trace((x@U.conj().T@z-z@U.conj().T@x)@U).real/(2*len(U))
        assert abs(a-((1-p)*np.sin(b*s)-p*np.sin(3*b*s)))<1e-11
    return val


if __name__=='__main__':
    check_cut()
    for n in range(1,8):
        check_motion(n)
    print("Full matrices for n=1..7. Integer ticks and three separate response checks passed.")
    print("beta omega 0.75. n, grid minimum, continuous minimum, grid example half-tick A")
    for n in (1,2,3,4,6,8,16,32):
        val,c=cut(n,.75)
        p=phases(n-1)[(c-1)%4]
        response=(1-2*p)/np.sqrt(2)
        print("%2d %.9f %.9f %.9f"%(n,val,n*log(cosh(.75/2)),response))
    print("Four-phase limit %.9f"%(log(cosh(.75/2))+log(cosh(.75))))
