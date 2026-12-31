"""Verify the commutator cost tuner in one coordinate with two nodes, through first jets."""
import numpy as np
from math import pi, cos, sin
from scipy.optimize import brentq
p=(.27,1.09)
nodes=np.array([*p])
def word(x,t,N):
    out=np.tile(np.array([[cos(t),sin(t)],[-sin(t),cos(t)]],complex),(len(x),1,1))
    for u in p:
        phase=np.exp(1j*N*(x-u))
        for j in range(2):
            temp=out.copy()
            temp[:,0,1]*=phase
            temp[:,1,0]*=phase.conj()
            out=temp@out.conj().transpose(0,2,1)
    return out
def coeff(t,N):
    # Frequency units N, recurrence radius 0 -> 1 -> 3 -> 7 -> 15.
    x=2*pi*np.arange(64)/(64*N)
    vals=word(x,t,N)
    assert np.max(abs(np.linalg.det(vals)-1))<1e-11
    c=np.fft.fft(vals,axis=0)/len(x)
    j=np.rint(np.fft.fftfreq(len(x))*len(x))
    assert np.max(abs(c[abs(j)>15]))<1e-12
    return j*N,c
def cost(t,N):
    n,c=coeff(t,N)
    return np.sum(np.abs(c)**2*(abs(n)**3)[:,None,None])/2
for N in (4,8,16,32):
    t0=1e-3
    n,c=coeff(t0,N)
    assert abs(c[4,0,1])>t0/2
    assert cost(t0,N)>=(4*N)**3*t0*t0/8
    t=brentq(lambda t:cost(t,N)-1,0,.1,xtol=1e-16)
    n,c=coeff(t,N)
    phases=np.exp(1j*nodes[:,None]*n)
    delta=np.einsum("pn,nij->pij",phases,c)-np.eye(2)
    derivative=np.einsum("pn,nij->pij",1j*n*phases,c)
    assert np.max(abs(delta))<1e-11 and np.max(abs(derivative))<1e-10
    assert abs(cost(t,N)-1)<1e-10
    print("N %2d  angle %.10f  E %.9f  value and first jet passed"%(N,t,cost(t,N)))
