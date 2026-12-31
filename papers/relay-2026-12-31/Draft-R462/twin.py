"""Test the unknown-wait protocol directly in a doubled space."""
import numpy as np
from itertools import permutations

n=4
I=np.eye(n)
P=np.array([I[:,p] for p in permutations(range(n))])
def swap(i,j):
    z=I.copy()
    z[[i,j]]=z[[j,i]]
    return z
A=1.21*swap(0,1)-.5*swap(1,2)+.3*swap(0,3)
B=1j*(swap(0,1)@swap(1,2)-swap(1,2)@swap(0,1))
unit=lambda H,t:(lambda a,V:(V*np.exp(-1j*t*a))@V.conj().T)(*np.linalg.eigh(H))
cases=0
maxbad=0.
for h in (0.,.2,1.):
    for r in (.25,.6):
        Q=np.ones((n,n))/n
        R=np.sqrt(r)*Q+np.sqrt((1-r)/(n-1))*(I-Q)
        rho=R@R
        for t in np.linspace(0,3,19):
            U=unit(A+h*B,t)
            V=unit(A,t)
            psi=np.kron(U,unit(-A.conj(),t))@R.ravel()
            wrong=np.kron(U,unit(A.conj(),t))@R.ravel()
            for S in P:
                Z=np.kron(S,S.conj())
                diff=U.conj().T@S@U-V.conj().T@S@V
                p=np.trace(rho@diff.conj().T@diff).real/4
                q=(1-np.vdot(psi,Z@psi).real)/2
                assert abs(q-p)<1e-11
                if h==0:
                    assert abs(q)<1e-11
                    maxbad=max(maxbad,(1-np.vdot(wrong,Z@wrong).real)/2)
                cases+=1
assert maxbad>.1
print('same-wait trials',cases,'all matched the timed probability within 1e-11')
print('wrong generator sign can give %.7f minus probability on exact match'%maxbad)
