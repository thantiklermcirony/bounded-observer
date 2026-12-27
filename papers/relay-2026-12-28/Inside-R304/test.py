"""R304. Experimental predictions for the two-path interference check."""
import numpy as np
from fractions import Fraction as F

def check(q,phase,lambda_):
    d=np.array([np.sqrt(q),np.sqrt(1-q)])
    W=(2*np.outer(d,d)-np.eye(2))@np.diag([-1,1])
    rho=np.outer(d,d).astype(complex)
    rho[0,1]*=lambda_*np.exp(1j*phase)
    rho[1,0]=rho[0,1].conjugate()
    P=(W@rho@W.T)[0,0]
    expected=q*((1-2*q)**2+4*(1-q)**2+4*(1-2*q)*(1-q)*lambda_*np.cos(phase))
    assert abs(P-expected)<2.e-14
    if lambda_==1 and phase==0:
        assert abs(P-(1-(1-q)*(1-4*q)**2))<2.e-14

if __name__=='__main__':
    for q in np.linspace(0,1,201):
        for phase in np.linspace(0,2*np.pi,13):
            for v in (0,.5,1):
                check(q,phase,v)
    print("7839 two-path calculations matched the analytic probability.")
    for r in (F(-1),F(0),F(1)):
        print("Real coherence",r,"flag",F(5,8)+F(3,8)*r)
    assert (F(5,8)+F(1,100))**16<F(1,1000)
    print("16 flags at null upper probability 0.635: at most %.9f"%float(F(635,1000)**16))
    assert 1-F(99,100)**16 < F(15,100)
    print("At 0.99 per trial the all-flag test misses with probability %.9f"%float(1-F(99,100)**16))
    s=np.eye(70);s[[0,1]]=s[[1,0]]
    assert np.linalg.norm(s.T@s-np.eye(70))==0
    assert s[0,0]==0 and s[1,1]==0
    print("Swap control: no change in the occupied subspace, zero label fidelity on two inputs.")
