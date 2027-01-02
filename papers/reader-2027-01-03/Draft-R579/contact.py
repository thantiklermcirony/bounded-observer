"""A unitary contact, Lie constraints, silent spin, and a bounded converter."""
import numpy as np
from scipy.linalg import expm
from numpy.linalg import norm
rng=np.random.default_rng(579)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
P=[X,Y,Z]
I=np.eye(2)
def bracket(a,b):return a@b-b@a
def lie(a,b):return bracket(a,bracket(a,b))-4*b
def join(a,b):return np.kron(a,np.eye(len(b)))+np.kron(np.eye(len(a)),b)
def trace_first(D,a,b):return np.einsum("ijil->jl",D.reshape(a,b,a,b))
def trace_last(D,a,b):return np.einsum("ijkj->ik",D.reshape(a,b,a,b))
def herm(n):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return (A+A.conj().T)/2
for _ in range(180):
    A,B=herm(5),herm(5)
    A=A/norm(A,2)
    L=A@B+B@A
    lhs=norm(L)**2+4*np.trace(B@(np.eye(5)-A@A)@B)
    rhs=-np.trace(B@lie(A,B))
    assert abs(lhs-rhs)<1e-10 and lhs.real>0
print("180 arbitrary Hermitian residual identities passed")
# Product endpoint at phase 0 has a total degeneracy from opposite phases.
# Block compression of the derivative still splits into separate velocities.
def pinch(x,labels):
    t=np.array(labels)
    return x*(abs(t[:,None]-t[None,:])<1e-10)
for _ in range(100):
    s=np.exp(1j*np.array([0.,0.,.47,.47]))
    t=np.exp(1j*np.array([0.,-.47,-.47]))
    A,B=herm(4),herm(3)
    v=pinch(join(A,B),np.kron(s,t))
    assert norm(v-join(pinch(A,s),pinch(B,t)))<1e-11
print("100 product contacts with coincident total phases split correctly")
# Silent sector 0 vs active doublet 1,2. A memory with the same three labels.
gens=[np.pad(A,((1,0),(1,0))) for A in P]
eye=np.eye(9)
def ket(x,y):return eye[:,3*x+y]
sing=(ket(1,2)-ket(2,1))/np.sqrt(2)
U=eye.copy()
for v,w in [(ket(0,0),sing),(ket(0,1),ket(1,0)),(ket(0,2),ket(2,0))]:
    U-=np.outer(v-w,v-w)
assert norm(U@U-eye)<1e-13
for g in gens:assert norm(bracket(U,join(g,g)))<1e-13
source=np.diag([1.,0.,0.])
target=np.diag([0.,.5,.5])
memory=source.copy()
for j in range(1,25):
    joint=U@np.kron(source,memory)@U.T
    memory=trace_first(joint,3,3)
    assert norm(trace_last(joint,3,3)-target)<1e-12
    assert norm(memory-(source if j%2==0 else target))<1e-12
print("Silent input, 24 successful transfers, reference alternates singlet and empty branches")
memory=(source+target)/2
joint=U@np.kron(source,memory)@U.T
assert norm(trace_first(joint,3,3)-memory)<1e-13
assert norm(trace_last(joint,3,3)-target)<1e-13
assert norm(joint-np.kron(target,memory))>.1
# A spin-one representation scaled to [-1,1] looks bounded, but misses the relation.
Jx=np.array([[0.,1.,0.],[1.,0.,1.],[0.,1.,0.]])/np.sqrt(2)
Jz=np.diag([1.,0.,-1.])
assert abs(norm(lie(Jz,Jx))-3*norm(Jx))<1e-12
assert norm(lie(2*Jz,2*Jx))<1e-12 and norm(2*Jz,2)>1
print("Spin one: normalized speed fails cubic relation; doubled speed passes it outside spectral bound")
# Stable observable against a finite momentum detuning with a rotating exchanger.
for j in range(30):
    J=herm(4)
    def rot(s):return expm(1j*s*J)
    def swap(s):return rot(s)@np.eye(4)[[0,2,1,3]]@rot(s).conj().T
    # Conjugation here can entangle the two factors. Use it only to check
    # the derivative argument for a general smooth total operator at identity.
    for h in [.0001,.001,.01]:
        G=join(X,X)
        G=G+0.07*join(Z,np.zeros((2,2)))
        W=rot(h)@expm(1j*h*G)@rot(h).conj().T
        assert norm(bracket(W,swap(h)))>1e-7
        left=norm(bracket(G,swap(0)),2)
        err=norm(W-np.eye(4)-1j*h*G,2)
        assert 0.1<left<=norm(bracket(W,swap(h)),2)/h+2*err/h+2*norm(G,2)*norm(swap(h)-swap(0),2)+1e-12
print("90 finite-detuning bounds with nonzero commutators checked")
