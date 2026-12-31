"""Coherent comparison vs two local comparisons reporting only their product.
Directly form the 16-dimensional measurement and trace out the second pair."""
from itertools import product
from math import sqrt
import numpy as np

I=np.eye(2)
X=np.array([[0.,1],[1,0]])
Z=np.diag([1.,-1.])
k=np.kron
A=k(X,X)+k(Z,Z)
axes=[(I+B*s)/2 for B,s in product([Z,X],[1,-1])]
K=sum(k(P,P) for P in axes)/4
bell=np.array([1.,0,0,1.])/sqrt(2)
assert np.allclose(K,(np.eye(4)+A/2)/4)
def swap(i,j):
    a=np.eye(16).reshape([2]*8)
    return a.swapaxes(i,j).reshape(16,16)
SA=swap(0,2)
SB=swap(1,3)
BOTH=SA@SB
U=np.eye(16)
def project(s,local):
    if local:
        return [(U+t*SA)@(U+s*t*SB)/4 for t in (1,-1)]
    return [(U+s*BOTH)/2]


def branch(W,V,s,local):
    total=k(W,V)
    joint=sum(P@total@P for P in project(s,local))
    Y=np.trace(joint.reshape(4,4,4,4),axis1=1,axis2=3)
    prob=Y.trace().real
    assert prob>1.e-13
    return Y/prob,prob


def tdist(T):
    return abs(np.linalg.eigvalsh(T)).sum()/2


for sign in (1,-1):
    # Equality of effects for the whole input cone, even with correlations.
    a,b=project(sign,True)
    p=project(sign,False)[0]
    assert np.allclose(a+b,p) and np.allclose(a@b,0)
    assert np.allclose(a@a,a) and np.allclose(b@b,b)

W,V=K,K
cg=cl=1.
print(" r   global F    local F       + vs K, global / local    cost, global / local")
for n in range(6):
    F,G=bell@W@bell,bell@V@bell
    x=(1+np.trace(W@K))/2
    y=(1+np.trace(V@K))/2
    print(f"{n:2}   {F:.8f}  {G:.8f}   {x:.8f} / {y:.8f}     {cg:.4f} / {cl:.4f}")
    if n==1:
        assert abs(F-6/11)<1e-13
        assert abs(np.trace(A@W)-12/11)<1e-13
        assert abs(np.trace(A@V)-8/11)<1e-13
        assert abs(x-61/88)<1e-13 and abs(y-59/88)<1e-13
        assert abs((tdist(W.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4))-.5)-1/22)<1e-13
    if n==4:
        assert 2*sqrt(2)*F>2 and cg<63
    R,pr=branch(W,W,1,False)
    Q,pq=branch(V,V,1,True)
    if n==0:
        assert abs(pr-11/16)<1e-13 and abs(pq-11/16)<1e-13
    assert np.allclose(R,(W+W@W)/(1+np.trace(W@W)))
    assert np.allclose(Q,(np.eye(4)+np.trace(V@k(X,X))*A/(1+np.trace(V@V)))/4)
    cg*=2/pr
    cl*=2/pq
    V,W=Q,R

# Finite white admixture bound for this sign-only witness.
t=3-sqrt(26)/2
for z in (t-.01,t,t+.01):
    M=(np.eye(4)+z*A)/4
    D,_=branch(M,M,1,False)
    if z==t:
        assert abs(np.trace(A@D)-1)<1.e-13
    assert abs(np.trace(A@D)-12*z/(5+2*z*z))<1.e-13
print("one-round witness threshold c =",f"{t:.9f}")

# Product setting with a larger direct sign gap.
D0=k(axes[3],axes[3])
D1=k(axes[2],axes[2])
for s in (-1,1):
    U0,p=branch(D0,D1,s,False)
    U1,q=branch(D0,D1,s,True)
    assert abs(p-.5)+abs(q-.5)<1.e-13
    assert np.allclose(U0,(D0+D1)/2) and np.allclose(U1,np.eye(4)/4)
    assert abs(branch(U0,D0,1,False)[1]-.75)<1.e-13
    assert abs(branch(U1,D0,1,True)[1]-.625)<1.e-13
print("Unconditioned second plus with 00 reference: 0.750 vs 0.625")
