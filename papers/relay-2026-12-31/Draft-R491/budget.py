"""Finite twirl for qubit training and a conservative resource forecast."""
from itertools import product
import numpy as np

def op(x):return np.outer(x,x.conj())

def probe(n,L,p):
    w=np.exp(2j*np.pi/3)
    E=[op(np.array([1,w**k]))/3 for k in range(3)]
    # Construct the measure-and-prepare Choi matrix then remove unequal modes.
    C=np.zeros((2**n*L,)*2,complex)
    for h in product(range(3),repeat=n):
        P=np.ones((1,1))
        for x in h:P=np.kron(P,E[x])
        a=sum(w**j for j in h)
        phase=a/abs(a) if abs(a)>1e-10 else 1.
        token=op(phase**np.arange(L))/L
        C+=np.kron(P.T,token)
    energies=np.array([sum(x) for x in product((0,1),repeat=n)])
    g=(np.arange(L)[None,:]-energies[:,None]).flatten()
    D=np.where(g[:,None]==g[None,:],C,0)
    nt=n+L
    twirl=np.zeros_like(D)
    for j in range(nt):
        h=np.exp(2j*np.pi*g*j/nt)
        twirl+=C*op(h)/nt
    assert np.allclose(D,twirl)
    assert np.linalg.eigvalsh(D)[0]>-1e-11
    K=D.reshape(2**n,L,2**n,L)
    assert np.allclose(np.einsum("ijqj->iq",K),np.eye(2**n))
    rho=np.array([[.5,p-.5],[p-.5,.5]])
    state=np.ones((1,1))
    for _ in range(n):state=np.kron(state,rho)
    Y=np.einsum("ijqk,iq->jk",K,state)
    assert np.isclose(np.trace(Y),1)
    overlap=np.trace(Y,offset=1).real
    assert overlap<=(1-1/L)+1e-12
    if p==.5:assert abs(overlap)<1e-12
    else:assert overlap>=(1-1/L)*(1-2/(n*(p-.5)**2))-1e-12
    return overlap

for n in range(1,5):
    assert abs(probe(n,6,.5))<1e-12
    c=probe(n,6,.75)
    print("Training inputs",n,"six-level token. Contrast %.8f"%c)

def lower(p,N,L,M):
    # Known majority is guessed during the N training turns.
    q=abs(p-.5)
    if q==0:return .5
    d=(1-1/L)*max(0,1-2/(N*q*q))
    return max(.5+q,(N*(.5+q)+M*(1+d)/2)/(N+M))

for p in [.5,.51,.55,.6,.75]:
    n=6400
    print("Prior %.2f conservative success %.8f"%(p,lower(p,n,200,99*n)))
assert abs(lower(.75,6400,200,633600)-.992562375)<1e-10
print("Large-cycle values are analytical bounds, not simulated matrices.")
