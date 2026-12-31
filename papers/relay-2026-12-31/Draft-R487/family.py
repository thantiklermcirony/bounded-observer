"""Check the entire disagreement curve with independent pair amplitudes."""
import numpy as np
from math import sin,cos,pi,sqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Draft-R486'))
from clock import read


def model(L,beta):
    m=2*L
    h=2*m
    shift=np.roll(np.eye(m),1,axis=0)
    S=np.kron(np.diag([1,0]),shift)+np.kron(np.diag([0,1]),shift.T)
    C=np.array([[cos(beta),-sin(beta)],[sin(beta),cos(beta)]])
    Z=S@np.kron(C,np.eye(m))
    V=np.kron(np.eye(2),np.diag(np.exp(1j*pi/L*np.arange(m))))
    R=np.kron(np.diag([1,0]),np.eye(h))+np.kron(np.diag([0,1]),Z)
    for U in [Z,V,R]:
        assert np.max(abs(U@U.conj().T-np.eye(len(U))))<1e-12
    return V,R


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    tested=0
    for L in (3,4,5,8):
        for beta in (0,pi/6,pi/4,pi/2):
            V,R=model(L,beta)
            for n in range(2*L+1):
                T=np.linalg.matrix_power(V,n)
                p=sin(n*pi/(2*L))**2
                d=.5*cos(beta)**2*sin(n*pi/L)**2
                a=read(R,T)
                b=read(R,T,True)
                np.testing.assert_allclose(a,p,atol=1e-12,rtol=0)
                np.testing.assert_allclose(b,[[1-p-d/2,d/2],[d/2,p-d/2]],atol=1e-12,rtol=0)
                if L==4 and n==1:
                    print('beta/pi',format(beta/pi,'.5f'),'p1',format(a,'.8f'),
                          'd1',format(float(b[0,1]+b[1,0]),'.8f'))
                tested+=1
    print('Full joint probability tables checked',tested)
