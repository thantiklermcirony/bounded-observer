"""Density-triggered copying. Small finite unitary test with no global readout time."""
import numpy as np
from scipy.linalg import expm,schur
rng=np.random.default_rng(113)
for d in (2,3,5,8):
    j=np.arange(d)
    basis=np.exp(-2j*np.pi*j[:,None]*j/d)/np.sqrt(d)
    for size in (2,d):
        I=np.eye(size)
        U=np.zeros((size*d,size*d),complex)
        for k in range(d):
            U+=np.kron(np.outer(basis[:,k],basis[:,k].conj()),np.roll(I,k%size,axis=0))
        diag,Q=schur(U,output='complex')
        G=Q@np.diag(-np.angle(diag.diagonal()))@Q.conj().T
        assert np.linalg.norm(G-G.conj().T)<2e-12
        assert np.linalg.norm(G,2)<np.pi+1e-12
        assert np.linalg.norm(expm(-1j*G)-U)<2e-12
        for _ in range(8):
            v=rng.normal(size=d)+1j*rng.normal(size=d)
            v=v/np.linalg.norm(v)
            init=np.kron(v,I[:,0])
            expected=np.zeros(size)
            for k,p in enumerate(abs(basis.conj().T@v)**2):
                expected[k%size]+=p
            for path in ([0,.7,.2,1],[0,.1,.9,1],[0,1]):
                state=init
                for a,b in zip(path,path[1:]):
                    state=expm(-1j*G*(b-a))@state
                assert np.linalg.norm(state-U@init)<2e-12
                assert np.max(abs(np.sum(abs(state.reshape(d,size))**2,axis=0)-expected))<2e-12
                assert np.linalg.norm(expm(1j*G)@state-init)<2e-12
print("Eight small readers, 64 input states, 192 paths, probabilities and reverse transports checked.")
print("PASS")
