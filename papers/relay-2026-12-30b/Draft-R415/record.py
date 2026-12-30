"""Stationary forward and backward tests, no intermediate measurements."""
import numpy as np
from math import comb
from itertools import product
from numpy.linalg import qr

rng = np.random.default_rng(415)
tol = 5.e-10


def eq(x,y):
    np.testing.assert_allclose(x,y,atol=tol,rtol=0)


def trial(B, E, sizes, times):
    """H = B diag(E) B*, normalized trace. P and Q are coordinate blocks."""
    n = len(E)
    labels = np.repeat([0,1,2],sizes)
    A = np.eye(3)[labels]
    p,q = np.array(sizes[:2])/n
    O = np.diag(A @ np.array([q,-p,0]))
    D = p*q*(p+q)
    nu = abs(B.conj().T @ O @ B)**2/(n*D)
    eq(nu.sum(),1)
    gaps = E[:,None]-E[None,:]
    G = 0.
    J = np.zeros((3,3))
    for t in times:
        U = (B * np.exp(-1j*t*E)) @ B.conj().T
        J += A.T @ (abs(U.T)**2) @ A / n
        G += np.cos(t*gaps)
    J /= len(times)
    G /= len(times)
    eq(J.sum(0),J.sum(1))
    h = (nu*G).sum()
    c,d = J[0,1],J[1,0]
    f,b = c/p,c/q
    eq(q*q*J[0,0]+p*p*J[1,1]-p*q*(c+d),D*h)
    assert 3*(f+b) <= 4*(1-G.min())+tol
    if abs(c-d)<tol:
        eq(1-h-f-b, (q*q*J[0,2]+p*p*J[1,2])/D)
        assert f+b <= 1-h+tol
    assert 1-J[0,0]/p <= (p+q)*(1-h)/q+tol
    return f,b,h


def random_tests():
    for n in range(3,12):
        for _ in range(30):
            E = rng.normal(size=n)*10
            v = rng.normal(size=(n,n))
            B = qr(v)[0]
            sizes = (1,n-2,1)
            t = rng.uniform(0,1,5)
            x = trial(B,E,sizes,t)
            assert sum(x[:2]) <= 1-x[2]+tol
            tdiff = [abs(i-j) for i in t for j in t]
            x = trial(B,E,sizes,tdiff)
            assert sum(x[:2]) <= 1+tol
            trial(qr(v+1j*rng.normal(size=(n,n)))[0],E,sizes,t)
    B = np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(3))/3)/np.sqrt(3)
    eq(trial(B,np.arange(3)*2*np.pi/3,(1,1,1),[1]),(1.,1.,-.5))
    print("810 random tables and the directed three-cycle passed.")


def clock(m,shift):
    n=m+1
    B = np.kron([[1,1],[1,-1]],np.eye(m))/np.sqrt(2)
    freq = np.arange(1,n)*2*np.pi/n + shift
    E = np.r_[freq/2,-freq/2]
    return np.array([trial(B,E,(m,m,0),[t]) for t in range(1,n+1)])


def schedules():
    for m in range(1,21):
        n=m+1
        a=n/(2*m)
        f=clock(m,0.)
        eq(f[:m,:2],a)
        eq(f[:m,2],-1/m)
        eq(f[m],(0,0,1))
        for s in [1.e-6, .0001, .01]:
            F=clock(m,s)
            eps=a-F[:m,:2].min()
            assert eps >= -tol
            assert F[m,:2].sum() <= 4*eps*n*m+tol
        if m in [1,2,3,4,8,16]:
            classical=(n*n//4)/comb(n,2)
            print(f"Ticks 1..{m:2d}  classical {classical:.6f}  quantum {a:.6f}  return {n}")
    # Exhaust all strings, including outside event.
    for n in range(2,11):
        peak=0.
        for w in product(range(3),repeat=n):
            u,v=w.count(0),w.count(1)
            peak=max(peak,u*v/max(1,u+v))
        eq(peak,(n*n//4)/n)
    print("20 optima, 60 perturbed returns and every ternary string at lengths 2..10 passed.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    random_tests()
    schedules()
