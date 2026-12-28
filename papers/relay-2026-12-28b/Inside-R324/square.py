"""Local square test. All examples are finite models."""
from math import prod, sqrt,log
from fractions import Fraction as Q
import numpy as np
assert __debug__

def pair(p):
    return (sum(v**.75 for v in p),sum(v**1.25 for v in p))
def check(p):
    p=np.array(p,dtype=float)
    assert np.min(p)>0 and abs(p.sum()-1)<1.e-12
    A,B=pair(p)
    C=A*B-1
    u=p**.25
    assert C>=-2.e-13
    assert abs((u**3@(u-B)**2)-B*C)<1.e-11
    N=int((u/B>=5/6).sum())
    assert (1-N*B**4)**2<=36*C+1.e-10
    return C
rng=np.random.default_rng(324)
for D in range(1,65):
    for j in range(64):
        p=np.exp((rng.random(D)-.5)*10**rng.uniform(-5,1.8))
        check(p/p.sum())
print("4096 nonuniform or single-state spectra, discrepancy and integer distance passed")
print("rank  C          weight    swap-minus   wrong after 17")
for D in (1,2,3,5,8,17):
    p=np.ones(D)/D
    A,B=pair(p)
    assert abs(check(p))<1.e-12 and abs(A**4-D)<1.e-11
    # Explicit reduced two-copy state, antisymmetric measurement and square root price.
    S=np.eye(D*D).reshape(D,D,D,D).swapaxes(0,1).reshape(D*D,D*D)
    minus=np.trace((np.eye(D*D)-S)@np.diag(np.kron(p,p)))/2
    assert abs(minus-(1-1/D)/2)<1.e-12
    if D>1:assert (1-minus)**17<.01
    print(f"{D:4d}  {abs(A*B-1):.1e}  {A**4:8.3f}    {minus:.6f}     {(1-minus)**17:.8f}")

# Two flux values, each with a D by D space of endpoint labels.
def split(D):
    L=2*D*D
    def i(q,a,b):return (q*D+a)*D+b
    V=np.zeros((L,L,L))
    for q in range(2):
        for a in range(D):
            for b in range(D):
                for c in range(D):
                    V[i(q,a,c),i(q,c,b),i(q,a,b)]=1/sqrt(D)
    W=V.reshape(L*L,L)
    assert np.linalg.norm(W.T@W-np.eye(L))<1.e-12
    x=np.einsum('ijk,klm->ijlm',V,V)
    y=np.einsum('ilm,jkl->ijkm',V,V)
    assert np.linalg.norm(x-y)<1.e-12
    # Same state on the visible flux for every D.
    for prob in (.125,.5,.93):
        vec=np.zeros(L)
        vec[i(0,0,0)]=sqrt(prob)
        vec[i(1,0,0)]=sqrt(1-prob)
        two=(W@vec).reshape(L,L)
        rho=two@two.T
        vals=np.linalg.eigvalsh(rho)
        fixed=vals[vals>1.e-11]
        assert len(fixed)==2*D
        assert abs(np.trace(rho[:D*D,:D*D])-prob)<1.e-12
        for alpha in (.75,1.25,2.,3.):
            ratio=sum(fixed**alpha)/(prob**alpha+(1-prob)**alpha)
            assert abs(ratio-D**(1-alpha))<1.e-12
for D in (1,2,3,4):split(D)
print("Both orders of subdivision, isometry, flux probabilities and moments passed")

# Rigorous sign brackets for continuity using rational fourth-root bisection.
def bound(x):
    a,b=Q(0),Q(1)
    for _ in range(72):
        h=(a+b)/2
        if h**4<x:a=h
        else:b=h
    assert a**4<=x<=b**4
    return a,b
def bracket(t):
    r=[bound(p) for p in (t,1-t)]
    return tuple(prod(sum(u[j]**k for u in r) for k in [3,5]) for j in (0,1))
left,right=Q(1,1000),Q(1,100)
target=Q(1,4)
assert bracket(left)[1]<bracket(target)[0] and bracket(right)[0]>bracket(target)[1]
def ab(t):return pair([t,1-t])
a,b=float(left),float(right)
for _ in range(60):
    m=(a+b)/2
    if prod(ab(m))<prod(ab(.25)):a=m
    else:b=m
A,B=ab(m)
a1,b1=ab(.25)
w=(a1/A)**4
assert abs(w-(B/b1)**4)<1.e-12
pur=lambda t:t*t+(1-t)*(1-t)
assert 1<w<2 and abs(w-pur(m)/pur(.25))>.01
print(f"two unequal spectra p={m:.10f}, 0.25, both bends suggest w={w:.9f}")
print(f"purity ratio suggests {pur(m)/pur(.25):.9f}, so the third test fails")
assert Q(3,4)**17<Q(1,100)
