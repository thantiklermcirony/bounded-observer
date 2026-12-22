"""Explicit 64-state basis check of the preparation and of the readout gates."""
from one_stop import *
from math import asin
def gates():
    I=np.eye(2)
    # Tensor order A0,A1,A2,B0,B1,B2. CNOT changes one specified target.
    def gate(i,M):
        A=np.ones((1,1))
        for j in range(6):A=np.kron(A,M if i==j else I)
        return A
    def CX(i,j):
        x=np.arange(64);y=x^(((x>>(5-i))&1)<<(5-j))
        return np.eye(64)[y]
    def rot(a,b):
        return np.array([[a,-np.conj(b)],[b,np.conj(a)]])
    def states(a,b):
        U=gate(2,rot(a,b))
        for i in (0,1):U=gate(i,rot(1/sqrt(2),1/sqrt(2)))@U
        for i in range(3):U=CX(i,i+3)@U
        for i in (0,3):
            for j in (i,i+1):U=CX(j,i+2)@U
        return U
    psi=states(sqrt(.75),.5)[:,0]
    assert np.linalg.norm(psi-np.diag(np.sqrt(p)).reshape(-1))<1e-14
    for t in (0,t0,.5,1):
        phi=pi*t/2
        detector=states(np.exp(1j*phi)/2,-np.exp(-1j*phi)*sqrt(.75))
        post=psi*np.repeat(phase(t,goal),8)
        assert np.linalg.norm(detector.conj().T@detector-np.eye(64))<1e-13
        assert np.linalg.norm(detector[:,0]-np.repeat((z-.5)/sqrt(.75),8)*post)<1e-14
        assert abs((detector.conj().T@post)[0])**2<1e-24
        alt=psi*np.repeat(phase(t,pair),8)
        assert abs(abs((detector.conj().T@alt)[0])**2-pair_read(t))<1e-13
    print('64 directions, preparation and inverse detector verified at four times.')
    print('Target event below 1e-24. Pair endpoint control at selected stop %.12f.'%pair_read(t0))
    assert abs(pair_read(t0)-5/48)<1e-13
    # Validate the coefficient bound for explicit three-body departures.
    for c in np.linspace(-.5,.5,201):
        val=abs(v@phase(t0,c*z-goal))**2
        assert c+1e-12>=(1-sqrt(18*val))/5
    print('201 coefficient controls. Lower bound for 1%% true event rate %.9f.'%((1-sqrt(.18))/5))
    # Compare the exact binomial tail with the stated one-sided upper limits.
    assert binom(512,12,Q(1,18)-Q(1,200))<Q(157,100000)
    assert 1-binom(512,12,Q(1,100))<Q(234,100000)
    print('Decision thresholds confirmed in exact arithmetic.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    gates()
