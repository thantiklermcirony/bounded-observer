"""Test common cubic evolution before branch comparison on a two-mode model.
The selected position is integrated by Gaussian quadrature, the receiving
oscillator is a finite matrix, and its dimension is increased below.
"""
from math import sqrt,pi,exp,atan
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import roots_genlaguerre
theta=2.
phase=2.5*atan(2)-1
u,w=roots_genlaguerre(176,-.5)
w=w/sqrt(pi)
weights=np.asarray([w,w*(2*u),w*(2*u-1)**2/2])
assert np.max(abs(weights.sum(axis=1)-1))<1e-12
def click(amp):
    p=.5+.5*(np.exp(-1j*phase)*(weights@amp)).real
    return p[1]-.5*(p[0]+p[2])
ideal=1.5*5**(-1.25)*exp(-1)
exact=np.exp(2j*(u-.5)-1)
assert abs(click(exact)-ideal)<1e-11
print(f"Expected transferred gap {ideal:.10f}, reverse order zero")
print("levels    measured gap       reversed        common phase change     max weighted overlap error")
# Q^2=u on each fibre. The first kick is u times pointer momentum,
# plus an optional common quartic phase. The spin reads pointer position.
for d in [12,24,48,96,192,320]:
    r,V=eigh_tridiagonal(np.zeros(d),np.sqrt(np.arange(1,d)/2))
    P=(1j**(np.arange(d)%4))[:,None]*V
    def move(v):
        return P@(np.exp(-1j*np.outer(r,u))*(P.conj().T@v))
    def read(v,s):
        return V@(np.exp(-1j*s*(r[:,None]-.5))*(V.T@v))
    def overlap(states):
        a,b=states
        return np.sum(a.conj()*b,axis=0)
    init=np.zeros((d,len(u)),dtype=complex)
    init[0]=1
    first=move(init)
    amp=overlap([read(first,s) for s in (1,-1)])
    amp4=overlap([read(first*np.exp(-.37j*u*u),s) for s in (1,-1)])
    rev=overlap([move(read(init,s)) for s in (1,-1)])
    c=click(amp)
    residual=np.max(weights@abs(amp-exact))
    print(f"{d:5d}    {c: .10f}       {abs(click(rev)):.10f}       {abs(c-click(amp4)):.10f}              {residual:.10f}")
    assert abs(c-click(amp4))<1e-11 and abs(click(rev))<1e-11
assert abs(c-ideal)<1e-7 and residual<1e-7
