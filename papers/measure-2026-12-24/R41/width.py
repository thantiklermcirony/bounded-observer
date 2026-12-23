"""At the width threshold the helper holds an exact parity bit at half time."""
from itertools import product
from math import pi
import numpy as np
if not __debug__:raise RuntimeError("Enable assertions")
f=[]
d=np.array([1,1])/np.sqrt(2)
for x,y,z in product([1,-1],repeat=3):
    block=np.array([x*m+y+z*m for m in [1,-1]])/4
    f.extend(block)
    assert np.max(abs(np.exp(2j*pi*block)+1j*x*y*z))<1e-12
    state=np.exp(1j*pi*block)*d
    assert abs(abs(d@state)**2-int(x!=z))<1e-12
assert max(f)-min(f)==1.5
print("16 endpoint phases, 8 halfway parity reads. Full width",max(f)-min(f))
for parity in [-1,1]:
    A=np.array([[1,x,y,z] for x,y,z in product([1,-1],repeat=3) if x*y*z==parity])
    assert np.array_equal(A.T@A,np.eye(4)*4)
print("Both parity blocks give orthogonal sign columns.")
