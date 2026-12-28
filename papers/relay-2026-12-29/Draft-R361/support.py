"""R361 controller construction and conservative energy thresholds. NumPy."""
import numpy as np
from math import sin, asin, sqrt

rng = np.random.default_rng(3611)
p = np.array([3/8,5/16,5/16])
z = np.sqrt(p)
e = np.array([1.,0.,0.])
h = (z-e)/np.linalg.norm(z-e)
unitary = np.eye(3)-2*np.outer(h,h)

def near(a,b,tol=2e-12):
    assert np.max(abs(np.asarray(a)-b)) < tol

near(unitary.T@unitary,np.eye(3))
near(unitary@e,z)
for d in [1,2,3,5,8,11]:
    V = np.kron(unitary,np.eye(d))
    for i in range(3):
        M=V[i*d:(i+1)*d,:d]
        near(M,np.sqrt(p[i])*np.eye(d))
        near(M.T@M,p[i]*np.eye(d))
        # Reverse one branch to preload its outcome on the full space.
        preset=V.T[:,i*d]
        near((V@preset).reshape(3,d)[:,0],np.eye(3)[i])
        # Add one extra input direction. Every branch must now have a kernel.
        for j in range(10):
            U=np.linalg.qr(rng.normal(size=(3*d,3*d)))[0]
            action=V[i*d:(i+1)*d]@U[:,:d+1]
            w=np.linalg.svd(action,full_matrices=True)[2][-1]
            near(action@w,0)
assert (3**48000-1).bit_length()==76079
print("18 branch identities, 180 input kernel checks, 76079 binary places for 48000 modes")
good=9/320
floor=171/6400
angle=asin(sqrt(good))-asin(sqrt(floor))
near(sin(asin(sqrt(good))-angle)**2, floor)
near(good*19/20,floor)
print("Angle margin %.12f. Energy fraction %.12f"%(angle,sin(angle)**2))
# With a coherent unwanted component, a measured probability can fall
# linearly in the amplitude, not just in the population.
for t in np.linspace(0,asin(sqrt(good)),201):
    state=np.array([np.cos(t),-np.sin(t)])
    test=np.sqrt([good,1-good])
    near((state@test)**2,sin(asin(sqrt(good))-t)**2)
    mixed=state**2@test**2
    assert mixed+1e-14>=state[0]**2*good
print("201 scalar angle equality cases and their incoherent counterparts")
