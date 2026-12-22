"""Finite path angle averaging and setting-independent decision margins."""
import numpy as np
from math import pi
from fractions import Fraction as F
from budget import hoeffding

L=63
finish=12
def path(l=L,d=finish):
    a=np.arange(1,l+1)
    modes=np.sin(pi*np.outer(a,a)/(l+1))*np.sqrt(2/(l+1))
    energies=2-2*np.cos(pi*a/(l+1))
    return modes,energies
def checks():
    modes,E=path()
    assert np.max(abs(modes.T@modes-np.eye(L)))<1e-13
    weights=(modes*modes)@(modes[0,:]**2)
    target=(np.ones(L)+.5*(np.arange(L)==0)+.5*(np.arange(L)==L-1))/(L+1)
    assert np.max(abs(weights-target))<1e-14
    w=1-F(2*finish+1,2*(L+1))
    assert w==F(103,128)
    print('stationary completion',w,'%.9f'%float(w))
    print('total energy below 28 in inverse length units with J=1')
    for T in [100,1000,10000000]:
        gaps=np.subtract.outer(E,E)
        # real part of average, sinc at angular argument
        avg=(modes[finish:].T@modes[finish:])*np.outer(modes[0],modes[0])
        p=np.sum(avg*np.sinc(gaps*T/pi))
        bound=F(2*L*(L+1)**2,12*T)
        assert abs(p-float(w))<float(bound)
        print('uniform interval',T,'completion %.9f'%p)
    low=F(4,5)
    assert w-bound>low
    point=F(1,2)
    assert low*F(13,1000)>F(1,100)
    hoeffding(110000,F(5,1000))
    assert low*F(27,1000)+F(11,1000)>F(32,1000)
    assert low*F(55,1000)-F(11,1000)>F(32,1000)
    hoeffding(3000,F(32,1000))
    assert low*F(85,10)/(376*34)>F(53,100000)
    assert F(3,10**7)/(376*26)<F(1,10**9)
    hoeffding(42000000,F(26,100000))
    print('three thresholds 0.505 0.511 0.499735')
    print('sufficient trials 110000 3000 42000000')
    # toy circuit, noncommuting gates on a qubit that begin and end in different bases
    x=np.array([[0,1],[1,0]],complex)
    h=np.array([[1,1],[1,-1]],complex)/np.sqrt(2)
    z=np.diag([1,1j])
    gates={1:x,4:h,8:z,12:h}
    block=np.zeros((L,2,2),complex)
    block[0]=np.eye(2)
    H=2*np.eye(2*L,dtype=complex)
    for j in range(1,L):
        u=gates.get(j,np.eye(2))
        block[j]=u@block[j-1]
        H[2*j:2*j+2,2*j-2:2*j]=-u
        H[2*j-2:2*j,2*j:2*j+2]=-u.conj().T
    q,V=np.linalg.eigh(H)
    v=np.zeros(2*L,complex)
    v[0]=1
    for t in np.linspace(0,40,51):
        direct=(V@(np.exp(-1j*t*q)*(V.conj().T@v))).reshape((L,2))
        amp=modes@(np.exp(-1j*t*E)*modes[0])
        assert np.linalg.norm(direct-amp[:,None]*block[:,:,0])<1e-12
    print('independent controlled matrix vs path decomposition passed for 51 times')
if __name__=='__main__':checks()
