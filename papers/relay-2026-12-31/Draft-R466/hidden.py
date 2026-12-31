"""R466. Hidden completion and split in a periodic two-component room."""
import numpy as np
from wave import prob,tensor

I=np.eye(2)
P=np.diag([1.,0.])
J=I-P
g=.1
a=.25
n=4
v=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,-1,0]])
A=np.stack([g*I]*3+[a*P,a*J])
T=tensor(v,A)
L=np.trace(T)
Q=lambda T,p: np.einsum("i,iajb,j->ab",p,T.reshape(3,2,3,2),p)
def price(M,axes):
    return sum(2*np.linalg.eigvalsh(Q(M,p))[-1] for p in axes)
axes=np.array([[1.,1.,0.],[1.,-1.,0.],[0.,0.,1.]])
axes[:2]/=np.sqrt(2)
cap=L+4*a
assert abs(price(T,np.eye(3))-L)<1.e-12
assert abs(price(T,axes)-cap)<1.e-12
print("coordinate price %.3f, rotated price %.3f, cap %.3f"%(L,price(T,axes),cap))
grid=2*np.pi/n*np.array(list(np.ndindex(n,n,n)))
rng=np.random.default_rng(4663)
k=rng.uniform(-np.pi,np.pi,(2048,3))
print("whole-room multiplier  observed max change   upper generator bound")
for m in [4,16,64,256,1024]:
    W=np.concatenate([v,m*v[-2:]])
    C=np.concatenate([A,a*np.stack([J,P])/m**2])
    H=tensor(W,C)
    G=g*np.eye(3)+2*a*np.diag([1.,1.,0.])
    assert np.linalg.norm(H-np.kron(G,I))<1.e-12
    assert abs(np.trace(H)-cap)<1.e-12
    assert np.allclose(prob(grid,W,C),prob(grid,v,A),rtol=0,atol=1.e-12)
    diff=np.linalg.norm(prob(k,W,C)-prob(k,v,A),ord=2,axis=(1,2)).max()
    bound=2*np.sqrt(2*a)/m
    assert diff<=bound+1.e-12
    print("%21d %20.9g %23.9g"%(m,diff,bound))
    # A hidden split with trace s has traceless norm s/2 for d=2.
    S=tensor(np.array([[m,0,0]]),np.array([P/m**2]))
    Y=Q(S,np.array([1,0,0]))
    assert np.linalg.norm(Y-np.trace(Y)*I/2,2)==.5
    # Full-law radius at L+1 cap. At equality shrink existing couplings.
    for eta in [0.,.0001,.01]:
        R=(1-eta)*T
        U=R+(1+eta*L)*S
        assert abs(np.trace(U)-(L+1))<1.e-12
        assert abs(np.linalg.norm(U-R,2)-(1+eta*L))<1.e-12
print("Untwisted, threshold, exact common repair and midpoint checks passed.")

# Irrational-price example in the separate metadata discussion.
D=np.array([[1.,1.,0.],[1.,0.,0.],[0.,0.,0.]])
w,U=np.linalg.eigh(D)
E=(U*np.maximum(w,0))@U.T
phi=(1+np.sqrt(5))/2
assert np.isclose(np.trace(E),phi)
assert np.linalg.matrix_rank(E)==1 and np.linalg.matrix_rank(E-D,tol=1.e-11)==1
assert np.isclose(E[0,0]/E[1,0],phi)
assert 2*(4+phi)<16
print("Metadata example, minimum",round(2*(4+phi),7),"slope ratio",round(phi,7))
