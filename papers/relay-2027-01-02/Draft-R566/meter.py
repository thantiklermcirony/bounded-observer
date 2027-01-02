"""Check the untagged one-bit interference test. NumPy only."""
from itertools import product
from math import pi,sqrt
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions")
rng=np.random.default_rng(56611)
s=np.ones(5)/sqrt(5)
G=2*np.outer(s,s)-np.eye(5)
roots=np.exp(2j*pi*np.arange(5)/5)
def unitary(q):
    return np.linalg.qr(rng.normal(size=(q,q))+1j*rng.normal(size=(q,q)))[0]
def physical(U,z,t):
    q=len(U[0])
    Q=np.array([np.kron(u,u.conj()) for u in U])
    out=s[:,None,None]*np.eye(q*q)
    def scatter(x):return np.einsum('ij,jab->iab',G,x)
    for _ in range(t):
        out=Q.conj().transpose(0,2,1)@scatter(out)*np.conj(z)[:,None,None]
        out=Q@scatter(out)*z[:,None,None]
    return out
def trace_test(U,z,t):
    left=physical(U,np.ones(5),t)
    right=physical(U,z,t)
    return np.vdot(left,right)/(len(U[0])**2)
def one(U,z):
    q=len(U[0])
    return .6-.08*sum((1+(z[i]*np.conj(z[j])).real)*(abs(np.vdot(U[i],U[j]))/q)**2
                       for i in range(5) for j in range(i))
for q in (2,3,4):
    for k in range(10):
        U=[unitary(q) for _ in range(5)]
        z=rng.permutation(roots)
        assert abs((1+trace_test(U,z,1))/2-one(U,z))<1e-13
for U,ref in [([np.eye(5)]*5,0.),([np.diag(roots**k) for k in range(5)],.6)]:
    assert abs((1+trace_test(U,roots,1))/2-ref)<1e-13
print("Thirty noncommuting tests and the two extreme single-trip probabilities passed.")

def walk(theta,t):
    z=np.exp(1j*theta)
    a=np.broadcast_to(s,z.shape)
    for _ in range(t):
        a=z*((np.conj(z)*(a@G))@G)
    return a
def grid(t):
    L=2*t+1
    return np.array([(*r,0) for r in product(range(L),repeat=4)])*(2*pi/L)
def meter(a,b):
    return np.vdot(a,b)/a.shape[0]
def paths(t,lam):
    # Independent complex path amplitudes in tally coordinates.
    ids=np.eye(5,dtype=int)
    current={(0,)*5:s}
    for _ in range(t):
        updated={}
        for n,x in current.items():
            z=G@x
            for i,j in product(range(5),repeat=2):
                y=tuple(n+ids[i]-ids[j])
                updated.setdefault(y,np.zeros(5))[i]+=G[i,j]*z[j]
        current=updated
    return sum(np.vdot(x,x)*np.exp(1j*np.dot(n,lam)) for n,x in current.items())
y=np.array([1.,-1.,0.,0.,0.])/sqrt(2)
print("t, plus probability with narrow phases, with fully mixed offsets, ideal")
for t in (1,2,3,4):
    lam=pi*sqrt(5)*y/(2*t)
    ideal=paths(t,lam)
    g=grid(t)
    mixed=meter(walk(g,t),walk(g+lam,t))
    narrow=meter(walk(np.zeros((1,5)),t),walk(lam[None,:],t))
    assert abs(ideal-mixed)<1e-12
    # Common offsets also remove any fixed commuting bias.
    v=rng.uniform(-pi,pi,5)
    assert abs(ideal-meter(walk(g+v,t),walk(g+v+lam,t)))<1e-12
    print(f"{t:2} {(1+narrow.real)/2:.7f} {(1+mixed.real)/2:.7f} {(1+ideal.real)/2:.7f}")
    # A direct commuting list and the predicted finite bound.
    phases=np.vstack([np.zeros(5),v,rng.uniform(-pi,pi,5)])
    U=[np.diag(np.exp(1j*p)) for p in phases.T]
    result=trace_test(U,np.exp(1j*lam),t)
    vgrid=(phases[:,None,:]-phases[None,:,:]).reshape(-1,5)
    assert abs(result-meter(walk(vgrid,t),walk(vgrid+lam,t)))<1e-12
    if t==1:
        # Nonvacuous eta test on an exact grid with a small perturbation.
        a=grid(1)+rng.normal(size=(81,5))*.002
        d=(a[:,None,:]-a[None,:,:]).reshape(-1,5)
        actual=meter(walk(d,t),walk(d+lam,t))
        freq=np.array(list(product(range(-2,3),repeat=4)))
        eta=np.sum(abs(np.exp(1j*(freq@(a[:,:4]-a[:,4:]).T)).mean(axis=1))**2)-1
        assert 1e-10<abs(actual-ideal)<eta<.01
for t in (8,32,128):
    lam=pi*sqrt(5)*y/(2*t)
    narrow=meter(walk(np.zeros((1,5)),t),walk(lam[None,:],t))
    assert abs(narrow-np.cos(2*t*np.arccos(abs(np.exp(1j*lam).mean()))))<1e-9
    assert (1+narrow.real)/2<1/t**3
print("Mixed-offset false positive, trace representation, perturbed grid bound and scalar control passed.")
