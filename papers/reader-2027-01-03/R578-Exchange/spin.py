"""A direct control for the spin error proposed alongside the five-call measurement."""
import numpy as np
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
Y=1j*X@Z
I=np.eye(2)
plus=np.ones(2)/np.sqrt(2)
phi=I.ravel()/np.sqrt(2)
assert np.allclose(Y@plus,-1j*Z@plus)
p=abs(np.vdot(Y@plus,Z@plus))**2
assert abs(p-1)<1e-13
print("Single +X input, squared overlap of Y and Z outputs: %.8f"%p)
expected=np.kron(Y,I)@phi
for label,G,target in zip(["I","X","Y","Z","-Y"],[I,X,Y,Z,-Y],[0,0,1,0,1]):
    q=abs(np.vdot(expected,np.kron(G,I)@phi))**2
    assert abs(q-target)<1e-13
    print("Bell test for Y, actual",label,"acceptance %.8f"%q)
