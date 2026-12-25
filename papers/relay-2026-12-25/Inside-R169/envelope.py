"""Finite checks for Envelope.md. Only synthetic data."""
from fractions import Fraction as F
from math import sin, sqrt, pi
from itertools import product

import numpy as np


def loss(x):
    """Averaged 1-cos(U*x) for the minimum of three uniforms."""
    if abs(x) < .05:
        return x*x*(1/20 - x*x*(1/840 - x*x*(1/60480 - x*x/6652800)))
    return 1 - 6*(x-sin(x))/x**3


def read(es, t, weights=None):
    weights = weights if weights is not None else [1/len(es)]*len(es)
    return sum(p*q*loss(t*(a-b)) for a,p in zip(es,weights)
               for b,q in zip(es,weights))


def exact_weight_example():
    f = lambda x: F(x*x,1+x*x)
    # Exponential delay mean 1. Conditional weights within each sign are equal.
    z = F(17,144)
    s = (1-2*z)*f(1)/2 + z*(f(2)+2*f(3)+f(4))/2
    assert s == f(2)/2 and s > 2*z*f(2)
    print('Full support, unbalanced signs. Loss',s,'proper reference',2*z*f(2))


def norm(A):
    return np.linalg.norm(A,ord=2)


I = np.eye(2,dtype=complex)
G = [np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
axes = np.eye(3)
unit = np.eye(4)


def sym(a,b):
    return (a@b+b@a)/2


def center(a):
    return a-unit*np.trace(a)/4


def third(speed):
    return [np.kron(x,I) for x in G[:2]]+[np.kron(G[2],np.diag([1,speed]))]


def gen(A,p):
    return sum(a*x for a,x in zip(A,p))


def lines():
    t = 2
    base = loss(2*t)/2
    es = [-2,-1,1,2]
    high = read(es,t)
    print('Unread duration 2. Two-speed loss %.9f reference %.9f excess %.9f'%
          (high,base,high-base))
    assert high-base > .15
    assert abs(read(es,t,[0,.5,.5,0])-base)<1e-14
    assert abs(read([-1,-1,1,1],t)-base)<1e-14
    for x in range(1,5000):
        assert loss(x/100)>loss((x-1)/100)
    # Finite grid alias
    for j in range(17):
        u = j/16
        assert abs(np.mean(np.exp(1j*u*2*pi*np.array([-17,-1,1,17])))-
                   np.cos(2*pi*u)) < 3e-14
    A = third(2)
    for i,p in enumerate(axes):
        L=read(np.linalg.eigvalsh(gen(A,p)),t)
        assert abs(L-(base if i<2 else high))<1e-14
    count=0
    for s in [1,2]:
        for p in product(range(-2,3),repeat=3):
            if not any(p): continue
            p=np.array(p)
            a=gen(third(s),p)
            assert np.min(abs(np.linalg.eigvalsh(a)))>=np.linalg.norm(p)-1e-12
            for v in axes:
                f=a@a-unit*(p@v)**2
                assert np.linalg.eigvalsh(f)[0]>=-1e-12
                count+=1
    print(count,'axis support inequalities. Two axes miss the third splitting.')


def stability():
    rng=np.random.default_rng(169)
    J = np.array([[1,.2,-.1],[.13,1.3,.3],[.2,.14,.88]])
    drift = np.array([.17,-.1,.07])
    B = np.diag([1.02,1.001,1.03])@J
    A = []
    for j in range(3):
        x=np.zeros((4,4),complex)
        x[:2,:2]=gen(G,J[:,j])
        x[2:,2:]=gen(G,B[:,j])
        A.append(x+unit*drift[j])
    C = [center(a) for a in A]
    L=np.linalg.norm(J,axis=0)
    Z=(J/L).T@J
    D=2*L
    delta=np.linalg.norm(B,axis=0)-L
    R=D+delta
    h=np.sqrt(delta*R)
    b=np.zeros((3,3))
    for i,j in product(range(3),repeat=2):
        Fij=sym(C[i],C[j])-Z[i,i]*Z[i,j]*unit
        assert norm(Fij) <= h[i]*R[j]+1e-12
        b[i,j]=R[j]*(2*h[i]+delta[i]+(h[i]+delta[i])*R[i]/L[i])
        assert norm(center(sym(C[i],C[j])))<=b[i,j]+1e-12
    for p in rng.normal(size=(256,3)):
        c=gen(C,p)
        assert norm(center(c@c))<=abs(p)@b@abs(p)+1e-12
    for i,delta_i in enumerate(delta):
        es=np.linalg.eigvalsh(A[i])
        for T in [.2,1,10]:
            e=read(es,T)-loss(T*D[i])/2
            assert e+1e-14 >= (loss(T*(D[i]+delta_i))-loss(T*D[i]))/4
    for u in [.01,.03,.1,.2]:
        c=sqrt(1+u*u)
        U=np.array([[c,u],[0,1.]])
        V=np.array([[c,-u],[0,1.]])
        for M in [U,V]:
            for v in np.eye(2):
                assert np.linalg.norm(np.linalg.solve(M.T,v))<=1+1e-12
        assert abs(c-1-u*u/(c+1))<1e-12
        assert abs(np.linalg.norm(U@np.ones(2))**2-
                   np.linalg.norm(V@np.ones(2))**2-4*c*u)<1e-12
    print('256 oblique checks, 9 spectral margins, 4 square-root examples.')


if __name__=='__main__':
    exact_weight_example()
    lines()
    stability()
    print('PASS. Analytic identities in Envelope.md. Data synthetic.')
