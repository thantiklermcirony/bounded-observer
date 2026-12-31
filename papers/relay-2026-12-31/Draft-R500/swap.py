"""Apply the pair swap to mixed old references, then condition on a late report."""
import numpy as np
from math import sqrt
p=(1-1/sqrt(5))/2;q=1-p
E=np.array([0,1,sqrt(5),1+sqrt(5)])
H=np.diag([e+j for e in E for j in [0,1]])
U=np.eye(8)[:,[0,2,1,3,4,6,5,7]]
assert np.linalg.norm(U@H-H@U)<1e-12 and np.allclose(U.T@U,np.eye(8))
rng=np.random.default_rng(500)
count=0
for _ in range(64):
    M=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    R=M@M.conj().T;R/=R.trace()
    outs=[]
    for x in (1,-1):
        v=np.array([sqrt(p),x*sqrt(q),sqrt(q),x*sqrt(p)])/sqrt(2)
        full=U@np.kron(np.outer(v,v),R)@U.T
        outs.append(np.trace(full.reshape(4,2,4,2),axis1=0,axis2=2))
    for t in np.linspace(-1,1,101):
        avg=((1+t)*outs[0]+(1-t)*outs[1])/2
        Z=np.diag([1,-1 if t<0 else 1])
        a=abs(t)/sqrt(5)
        assert np.max(np.abs(Z@avg@Z-[[.5,a],[a,.5]]))<1e-12
        count+=1
print(count,"replacements and posterior sign corrections verified")
