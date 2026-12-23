"""Hidden selector check, two data sites at a time with an extra control."""
import numpy as np
from math import pi,prod
from itertools import product
def main():
    W=list(product((1,-1),repeat=3))
    x,y,z=np.array(W).T
    F=np.array([(x*y+z)/4,(x+y*z)/4])
    U=np.exp(1j*pi*F)
    assert np.max(abs(U**2+x*y*z))<1e-12
    rho=np.array([3,1,1,3])/8
    target=np.exp(1j*pi*np.array([1,-1,-1,1])/4)
    def projector(v):return np.outer(v,v.conj())
    for r in [0,.125,.5,.875,1]:
        vals=[]
        for k in [2,0]:
            order=sorted(range(8),key=lambda j:tuple([-a for i,a in enumerate(W[j]) if i!=k]+[-W[j][k]]))
            phase=U[:,order].reshape(2,4,2)
            Q=sum(w*abs((rho*target.conj())@phase[m,:,b])**2/2 for m,w in enumerate([r,1-r]) for b in [0,1])
            for j in range(4):
                v=np.sqrt(rho)*np.exp(1j*pi*j*np.arange(4)/2)
                out=[sum(w*projector(v*phase[m,:,b]) for m,w in enumerate([r,1-r])) for b in [0,1]]
                S=.5+abs(np.linalg.eigvalsh(out[0]-out[1])).sum()/4
                assert abs(S-(.5+.5*((1-r) if k==2 else r)))<1e-12
            vals.append((Q,S))
        assert abs(sum(c for c,_ in vals)/2-21/32)<1e-12
        print("r %.3f  L clock %.6f bit %.6f  R clock %.6f bit %.6f"%(r,*vals[0],*vals[1]))
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    main()
