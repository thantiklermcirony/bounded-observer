"""Controls for crossing count sectors and for hidden-memory reuse."""
import numpy as np
from check import base,models,dynamics,actual,close

def inspect_limits():
    words,J,_,_,_,L=base(2)
    A=models(2,L)['directed']
    u=np.eye(9)[words.index((0,2))]
    a=np.eye(9)[words.index((1,1))]
    plus=(a+1j*u)/np.sqrt(2)
    minus=(a-1j*u)/np.sqrt(2)
    close(abs(plus)**2,abs(minus)**2)
    prob=actual(dynamics(A,np.pi/4),J/2)
    pts=[np.vdot(v,prob@v).real for v in (plus,minus)]
    close(pts,[5/8,1/8])
    print('Identical starting word probabilities. Middle readings for opposite phases %.6f %.6f.'%tuple(pts))
    # Retain the physical control label after an intermediate count.
    obs=[np.diag((J==v).astype(float)) for v in (0,2)]
    U=dynamics(A,np.pi/2)
    def hit(V,W):return sum(np.linalg.norm(obs[1]@W@P@V@u)**2 for P in obs)
    same=np.mean([hit(V,V) for V in U])
    independent=np.mean([hit(V,W) for V in U for W in U])
    close([same,independent],[0.,.25])
    print('From 02 after two peak contacts with middle-count read between, chance of 11: reused %.6f, refreshed %.6f.'%(same,independent))

if __name__=='__main__':
    inspect_limits()
