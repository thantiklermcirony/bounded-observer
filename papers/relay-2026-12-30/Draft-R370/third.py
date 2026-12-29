"""Three-reading discrimination. Five forward waits per block. No fitting."""
import math
import itertools
import numpy as np
from scipy.linalg import expm, eigvalsh

I = np.eye(4)
X = np.kron([[0., 1.], [1., 0.]], np.eye(2))
Z = np.diag([1., 1., -1., -1.])
U = I[:, [0, 2, 3, 1]]
P = (I+Z)/2
Q = I-P
H = 2j*math.pi*(U-U.T)/(3*math.sqrt(3))
rng = np.random.default_rng(370)

def dagger(A):
    return A.conj().T

def opnorm(M):
    return np.linalg.norm(M, 2)

def kicks(V):
    return [(X if a else I) @ (Z if b else I) @ V @
            (X if c else I) @ (Z if d else I) @ V @ V
            for a,b,c,d in itertools.product((0,1), repeat=4)]

def effect(V,R):
    M = R @ V @ R @ V @ R
    return sum(dagger(M@W)@(M@W) for W in kicks(V))/16

def threshold(a,b):
    # Declare P for at least t hits. Conditional hit chance >= a or <= b.
    def mass(n,j,p):
        return math.comb(n,j)*p**j*(1-p)**(n-j)
    for n in range(1, 200):
        for t in range(1,n+1):
            miss=sum(mass(n,j,a) for j in range(t))
            false=sum(mass(n,j,b) for j in range(t,n+1))
            if max(miss,false)<=.01:
                return n,t,miss,false
    raise ValueError

assert opnorm(expm(-1j*H)-U)<1e-12
for e in I:
    for g in I:
        M=np.outer(e,g)
        assert opnorm(sum(W@M@dagger(W) for W in kicks(U))/16-
                      I*np.trace(M)/4)<1e-12
for R,val in [(P,.25),(Q,0)]:
    assert opnorm(effect(U,R)-val*I)<1e-12
    print("Ideal +++ probability, any input after averaging the prefix:",val)
eps=.005
lo,hi=.25-5*eps,5*eps
n,t,m,f=threshold(lo,hi)
print(f"Per-block worst-case lower vs upper probabilities {lo:.3f}, {hi:.3f}")
print(f"First threshold with both analytic error bounds <= 1%: {t} hits in {n} blocks")
print(f"Miss bound {m:.8f}, false-alarm bound {f:.8f}, {3*n} readings, {5*n} waits")
for k in range(256):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    A=A+dagger(A)
    V=expm(-1j*(H+eps*A/opnorm(A)))
    assert np.min(eigvalsh(effect(V,P)))>=lo-1e-12
    assert np.max(eigvalsh(effect(V,Q)))<=hi+1e-12
    for R,S in itertools.product([P,Q],repeat=2):
        M=R@V@S
        B=(I-R)@V@(I-S)
        assert abs(np.trace(M@dagger(M))-np.trace(B@dagger(B)))<1e-11
print("256 synthetic Hamiltonian perturbations passed for all input states via effect spectra.")
print("The bounds assume exact switches and projections. No physical observations.")
