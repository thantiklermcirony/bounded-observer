"""Finite examples of the short arc theorem and its limits, using Bloch coordinates."""
from math import pi, sqrt, cos, sin
import numpy as np
if not __debug__:
    raise RuntimeError("Assertions required.")
rng=np.random.default_rng(517)
def dot(a,b):
    return (1+(a*b).sum(axis=-1))/2
def score(q):
    return dot(q[1:],q[:-1]).sum()
def ideal(k):
    ang=np.arange(k+1)*2*pi/(3*k)
    return np.array([np.cos(ang),np.sin(ang),np.zeros(k+1)]).T
def check(q):
    k=len(q)-1
    p=ideal(k)
    assert np.allclose(p[[0,-1]],q[[0,-1]]) and (np.linalg.norm(q,axis=1)<=1+1e-12).all()
    r=cos(2*pi/(3*k))
    gap=r-cos(pi/k)
    error=np.sum((p-q)**2)/2
    loss=k*(1+r)/2-score(q)
    assert loss>=gap*error-1e-12
    return loss,error,gap
for k in [2,3,4,6,12,24]:
    p=ideal(k)
    for _ in range(100):
        q=p.copy()
        q[1:-1]=rng.normal(size=(k-1,3))
        q[1:-1]/=np.maximum(np.linalg.norm(q[1:-1],axis=1,keepdims=True),1.)
        check(q)
    # Pure curved path out of the trine plane. The sharp constant is approached.
    q=p.copy()
    q[:,2]=1e-3*np.sin(np.arange(k+1)*pi/k)
    q/=np.linalg.norm(q,axis=1,keepdims=True)
    loss,error,gap=check(q)
    assert abs(loss/error-gap)<2e-6
    print(f"{k:2} steps. Best mean {score(p)/k:.8f}. Stability {gap:.8f}. Off-plane ratio {loss/error:.8f}.")
print("600 checks on paths, plus six near-sharp off-plane examples.")
# Gaps for k=2 include the long way via the third trine point.
r=ideal(2)
r[1]=[cos(-2*pi/3),sin(-2*pi/3),0]
loss,error,gap=check(r)
assert abs(loss-1)<1e-12 and abs(error-2)<1e-12
print("Two steps via the third trine point. Sum loss 1, squared error 2. Equality in the bound.")
# A cyclic shift through three disjoint real two-level blocks, with a rotation
# at the block boundary. Every third record is on the ideal trine.
k=3
theta=2*pi/3
R=np.array([[cos(theta/2),-sin(theta/2)],[sin(theta/2),cos(theta/2)]])
U=np.zeros((2*k,2*k))
U[2:,:-2]=np.eye(2*k-2)
U[:2,-2:]=R
assert np.allclose(U.T@U,np.eye(2*k))
states=np.array([np.linalg.matrix_power(U,j)[:,0] for j in range(3*k+1)])
H=(states@states.T)**2
assert np.allclose(np.diag(H,1),0)
assert np.allclose(np.diag(H,k),.25)
assert abs(H[0,-1]-1)<1e-12
print("Block shift. Coarse means all 1/4. Adjacent means all zero. Last overlap one.")
# A classical cyclic shift with one comparison frame hidden in each
# time block is unnecessary. The block example already uses one unitary.
for h in [.1,.01,.001]:
    angles=np.array([0,2*pi/3,4*pi/3+h])
    a=np.column_stack([np.cos(angles),np.sin(angles)])
    d=np.linalg.norm(a.sum(axis=0))**2/8
    assert abs(d-(1-cos(h))/4)<1e-14
    print(f"Perturbation {h}. Pair shift / sqrt(deficit) {abs(dot(a[0],a[2])-.25)/sqrt(d):.7f}.")
