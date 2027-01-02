"""Fixed references, persistent and accidental resonances, exact interpolation."""
from fractions import Fraction as F
from math import prod
import numpy as np

def adjoint(H):
    I=np.eye(len(H))
    return np.kron(H,I)-np.kron(I,H.T)

def pinched(H,B):
    w,V=np.linalg.eigh(H)
    return V@((V.conj().T@B@V)*(abs(w[:,None]-w[None,:])<1e-9))@V.conj().T

def check(H,B):
    A=adjoint(H)
    n=len(H)
    lam,V=np.linalg.eigh(A)
    r=n*(n-1)
    assert np.sum(abs(lam)>1e-8)==r
    p=np.poly(lam[abs(lam)>1e-8])
    # Characteristic factor after deleting the generic zero roots.
    W=0*A
    I=np.eye(n*n)
    for x in p:W=W@A+x*I
    D=pinched(H,B)
    assert np.linalg.norm((W@B.ravel()).reshape(H.shape)/p[-1]-D)<1e-7
    T=np.kron(H,np.eye(2))+np.kron(np.eye(n),np.diag([0.,1.]))
    E,Q=np.linalg.eigh(T)
    R=Q.conj().T@np.kron(D,np.eye(2))@Q
    assert np.max(abs(R[abs(E[:,None]-E[None,:])>1e-8]),initial=0)<1e-8
    # Every degenerate block of the total generator sees one scalar.
    for a in E:
        v=abs(E-a)<1e-8
        x=R[np.ix_(v,v)]
        assert np.linalg.norm(x-np.eye(len(x))*x[0,0])<1e-8

Z=np.diag([1.,-1.])
X=np.array([[0.,1.],[1.,0.]])
I=np.eye(2)
for s in np.linspace(.12,.27,40):
    B=np.kron(I,Z+.5*I)
    H=np.kron(I,s*(Z+.5*I)+.25*X)+np.kron(np.diag([0.,1.]),I)
    check(H,B)
print("40 settings of a noncommuting pencil with two persistent unit gaps passed")

# Record energies s,s+1,0. Generic unit gap between labels 1 and 0.
# Condition on polynomial coefficients j=1,2 is [1,2s+1].
# For record difference e0-e2 the augmented minor is -s(s+1).
for s in range(-5,6):
    h=[s,s+1,0]
    minor=s*s-(2*s+1)*s
    assert minor==-s*(s+1)
    extra=(1-s*s)*(1-(s+1)**2)
    assert (extra==0)==(s in [-2,-1,0,1])
    if s in [-1,0,1]:
        i,j=(max(0,-s),max(0,s))
        assert h[0]+i==h[2]+j
        # Swap between these joint states, changing the reference.
        U=np.eye(6)
        U[[i,4+j]]=U[[4+j,i]]
        T=np.diag([x+k for x in h for k in [0,1]])
        assert np.array_equal(U@T,T@U)
print("Three exact transfers change squared speed 1 to 0. All occur at exceptional settings.")

# H=(sZ+X) plus a zero spectator. A unit-gap reference. Reconstruct
# tr((rho-sigma) B^2) from the leading coefficient, using exact rational data.
nodes=list(range(-9,10))
total=condition=F(0)
for s in nodes:
    q=1+s*s
    delta0=-4*q**3
    delta1=(1-4*q)*(1-q)**2
    H=np.array([[s,1.,0.],[1.,-s,0.],[0.,0.,0.]])
    B=np.diag([1.,-1.,0.])
    D=pinched(H,B)
    assert np.allclose(D@D,B@B*s*s/q)
    w=F(delta0**2*delta1,prod(s-t for t in nodes if t!=s))
    total+=w*F(s*s,q)
    condition+=abs(w)
assert total==-64
print("Exact 19-node leading coefficient",total,"normalized squared-speed difference",total/-64)
print("Interpolation amplification %.6f"%float(condition/64))
