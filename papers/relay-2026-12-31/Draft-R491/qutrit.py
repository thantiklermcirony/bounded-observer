"""Exact-marginal example, orthogonality checks and repeat use."""
import numpy as np
from math import sqrt

def outer(x):
    return np.outer(x,x.conj())

# The columns are ordered by signal energy i then reference energy r.
# Output reference 0/1 and six labels C0,C1,D10,D11,D20,D21.
U=np.zeros((2,6,3,2))
for r in (0,1):
    U[0,r,0,r]=1
    U[1,r,1,r]=sqrt(3/5)
    U[1,2+r,1,r]=sqrt(2/5)
    U[1,4+r,2,r]=1
V=U.reshape(12,6)
h=np.array([0,1,0,1,1,2])
ho=np.add.outer(np.arange(2),h).flatten()
hi=np.add.outer(np.arange(3),np.arange(2)).flatten()
assert np.allclose(V.T@V,np.eye(6)) and np.allclose(ho[:,None]*V,V*hi)
yes=np.array([0,0,0,1,1,0])/sqrt(2)
F=outer(yes)
assert np.allclose(h[:,None]*F,F*h)
plus=np.array([1,1])/sqrt(2)
one=np.array([0,1])
sigma=5/8*outer(one)+3/8*outer(plus)
assert np.min(np.linalg.eigvalsh(sigma))>0
x=np.array([sqrt(3)/4,sqrt(5)/4,1/sqrt(2)])
y=x*np.array([1,1,-1])
assert abs(x@y)<1e-12 and np.allclose(x*x,y*y)
def run(z,ref):
    out=V@np.kron(outer(z),ref)@V.T
    t=out.reshape(2,6,2,6)
    marginal=np.einsum('abcb->ac',t)
    branch=np.einsum('abcd,b,d->ac',t,yes,yes)
    return marginal,branch
for z,p in [(x,37/256),(y,13/256)]:
    m,b=run(z,sigma)
    assert np.allclose(m,sigma) and abs(np.trace(b)-p)<1e-12
    assert np.allclose(b,p*outer(one))
    for j in range(4):
        m,_=run(z,np.diag([j/3,1-j/3]))
        assert np.allclose(m,sigma)
print("Qutrit plus qubit, probabilities of yes",37/256,13/256)
print("Best label for this effect and equal priors. Success",35/64)
print("The reference returns unconditionally. Given yes it is in energy one.")
# Two outcomes on consecutive fresh, positive labels are correlated.
m,b=run(x,sigma)
p=np.trace(b)
cond=np.trace(run(x,b/p)[1])
assert abs(cond-1/16)<1e-12 and abs(cond-p)>1e-2
print("Second yes after a first yes on positive inputs",cond.round(8))

# A smaller biased sign example on two energy levels.
# Alternate a training swap and one relational read, then discard the token.
u=np.array([1.,1.])/sqrt(2)
v=np.array([1.,-1.])/sqrt(2)
A=outer(np.array([0,1,1,0])/sqrt(2))
B=outer(np.array([0,1,-1,0])/sqrt(2))
E=A+(np.eye(4)-A-B)/2
assert np.allclose(np.diag([0,1,1,2])@E,E@np.diag([0,1,1,2]))
for prior in [.5,.55,.6,.75,.9]:
    tau=prior*outer(u)+(1-prior)*outer(v)
    px,py=[np.trace(E@np.kron(outer(z),tau)) for z in (u,v)]
    assert abs(px-py-(prior-.5))<1e-12
    assert np.allclose(prior*outer(u)+(1-prior)*outer(v),tau)
    if prior!=.5:
        assert not np.allclose(outer(u),tau)
print("Two-stage reference. Average return checked for five priors.")
