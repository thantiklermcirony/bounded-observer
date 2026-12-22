"""Pure shared origins. Test the full pointer and compare to resonant evolution."""
from fractions import Fraction as Q
from full import matrix
from compare import labels
import numpy as np
from math import sqrt,pi
from scipy.linalg import eigh
def packets(pos,L=3,g=1/256):
    a=labels(pos); n=len(a)
    H,V=matrix(a,L,g)
    D=len(H)
    E=H.diagonal()
    R=np.diag(E)+g*V*(E[:,None]==E[None,:])
    spectra=[eigh(M) for M in (H,R)]
    F=np.exp(-2j*pi*np.outer(np.arange(n),np.arange(n))/n)/sqrt(n)
    states=[];indices=[]
    for t in (0.,.093,sqrt(2),pi,n-.3):
        def free(t):
            return np.exp(-2j*pi*t*np.array(a)/n)/sqrt(n)
        for offset in range(n):
            v=np.zeros(D,complex)
            v[::1+L*n]=np.kron(free(t),free(t+offset))
            states.append(v);indices.append(offset)
    batch=np.array(states).T
    maxres=0
    for x in (0.35,1.,2.,4.7):
        readings=[]
        for E0,U in spectra:
            final=U@(np.exp(-1j*E0*x/g)[:,None]*(U.conj().T@batch))
            vals=[]
            for j,z in enumerate(indices):
                feet=final[:,j].reshape(n*n,1+L*n)[:,1:].reshape(n*n,L,n)
                vals.append(np.linalg.norm(feet@F[:,z].conj())**2)
            readings.append(np.array(vals))
        assert np.ptp(readings[1])<2e-10
        res=np.max(abs(readings[1]-readings[0]))
        maxres=max(res,maxres)
        assert res<=8*g*(x+1)
    print('lines',pos,'all offsets, five origins, four dwells    largest difference %.7f'%maxres)
if __name__=='__main__':
    packets([1,3]);packets([1,5])
    B=Q(1,10**6)
    A=Q(1,3)
    delta=8*Q(33,262144)
    low=Q(43,64)-(15*A*A+128*A*B+344*B**2)/512-delta
    upper=Q(21,64)+delta
    assert low>Q(2,3)>Q(85,128)+delta and upper<Q(1,3)
    print('n=8, L=128, coupling 1/262144, arbitrary common phase.')
    print('Score bounds on [4194304,8388608], regular >= %.9f, sparse <= %.9f'%(
        int(low*10**9)/10**9,(int(upper*10**9)+1)/10**9))
