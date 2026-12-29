"""R369. Verify the synchronized-bit counterexample in Stream.md."""
import numpy as np
from math import pi
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
I=np.eye(2)
def rot(P,t):return I*np.cos(t/2)-1j*P*np.sin(t/2)
R=[rot(Y,pi/4),rot(Y,pi/4)@rot(Z,pi/2)]
def dag(A):return A.conj().T
U=np.kron(R[0],np.array([[0,0],[1,0]]))+np.kron(R[1],np.array([[0,1],[0,0]]))
assert np.allclose(U@dag(U),np.eye(4))
def comm(A,B):return A@B-B@A
# Root switches restrict commuting matrices to I times a hidden matrix.
assert np.linalg.matrix_rank(np.array([comm(U,np.kron(I,P)).ravel() for P in (I,X,Y,Z)]))==3
assert np.allclose(U@np.kron(I,Z)@dag(U),-np.kron(I,Z))
responses=[]
for P in (I,Z):
    W=U@np.kron(P,I)@U
    row=[]
    for h in (0,1):
        hidden=np.diag([1-h,h])
        row.append(np.trace(np.kron(Z,I)@W@np.kron(Z,hidden)@dag(W)).real/2)
    responses.append(row)
assert np.allclose(responses,[[.5,0],[.5,1]])
a=np.mean(responses,axis=1)
b=np.array(responses)@np.array([.5,0])
assert np.allclose(a,[.25,.75]) and np.allclose(b,[.25,.25])
print("Unrestricted commutant dimension 1. Every balanced word preserves hidden Z.")
print("Source ratios %.6f, synchronized ratios %.6f"%(a[0]/a[1],b[0]/b[1]))
