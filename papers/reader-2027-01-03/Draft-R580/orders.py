"""Finite translation and tick tests for a two-band port. CPU only."""
import numpy as np
from numpy.linalg import norm
from math import gcd,pi
from itertools import product
I=np.eye(2,dtype=complex)
X=np.array([[0.,1.],[1.,0.]],complex)
Z=np.diag([1.,-1.])
def expi(t,P):
    t=np.asarray(t)
    return np.cos(t)[...,None,None]*I+1j*np.sin(t)[...,None,None]*P
def dag(A):return A.conj().swapaxes(-1,-2)
def W(x,y,a):
    A=expi(x,Z)
    B=expi(x-a,X)
    return A@B@dag(A)@dag(B)@expi(y,X)
def axes(a,x0):
    h=1.e-6
    assert norm(W(x0,0,a)-I)<1.e-13
    B=[(W(x0+h,0,a)-W(x0-h,0,a))/(2j*h),
       (W(x0,h,a)-W(x0,-h,a))/(2j*h)]
    return np.array([[np.trace(b@c).real/2 for b in B] for c in B])
for r in [3,5,7,11]:
    a=2*pi/r
    q0=axes(a,0)
    q1=axes(a,a)
    s=np.sin(a)**2
    assert np.max(abs(q0-np.array([[4*s,0],[0,1]])))<2.e-9
    assert np.max(abs(q1-np.array([[4*s,-2*s],[-2*s,1]])))<2.e-9
    assert np.linalg.det(q1)>1e-3
    # Momentum at x=0 versus x=a provides an inequivalent splitting.
    # The torsion shift maps the entire first surface to the second.
    L=5*r
    J=13
    x=2*pi*np.arange(L)[:,None]/L
    y=2*pi*np.arange(J)[None,:]/J
    S=W(x+a,y,a);T=W(x,y,a)
    assert np.max(abs(S@dag(S)-I))<2.e-14
    assert np.max(abs(T@dag(T)-I))<2.e-14
    assert np.max(abs(np.roll(T,-5,axis=0)-S))<3.e-14
    def trace(A):return A.trace(axis1=-2,axis2=-1)
    # det=1, hence a matching clock factor is either +1 or -1.
    matches=[]
    for i,j in product(range(L),range(J)):
        for sig in [-1,1]:
            if np.max(abs(np.roll(trace(T),(-i,-j),axis=(0,1))-sig*trace(S)))<1e-10:
                matches.append((i,j,sig))
    assert matches==[(5,0,1)]
    # The shift by 5 in a ring of 5r has order r.
    assert L//gcd(L,5)==r
    # Check the conversion as a permutation of ALL momentum-memory labels.
    # Memory label b has momentum -5b, zero tick phase.
    seen=set()
    for i,j,b in product(range(L),range(J),range(r)):
        ip,bp=(i+5)%L,(b+1)%r
        assert (i-5*b-ip+5*bp)%L==0
        assert norm(S[i,j]-T[ip,j])<5e-14
        seen.add((ip,j,bp))
    assert len(seen)==L*J*r
    print('order %d, %d labels, unique shift, qxy 0 -> %.8f'%(r,len(seen),-2*s))

# Translation-free separation in the two-speed example. Compare converting
# after t ticks and waiting t ticks after converting. The memory can move
# arbitrarily inside the station, but cannot extend signal displacement.
for M in range(5):
    t=2*M+1
    L=3*t+2*M+1
    fast={(2*t+x)%L for x in range(-M,M+1)}
    slow={z%L for z in range(-t-M,t+M+1)}
    assert not fast&slow
    assert {i% (L-1) for i in range(2*t-M,2*t+M+1)} & {i%(L-1) for i in range(-t-M,t+M+1)}
    print('radius %d, compare after %d ticks on circumference %d, residual bound for 99%% %.8f'%(
          M,t,L,np.sqrt(1.98)/t))

# An exact cyclic alias at the edge of the finite sampling condition.
# On an L=6 ring, +3 and -3 axial travel agree; the two unwrapped
# local walks do not. The extra y phase gives qxy = +3 vs -3.
x=2*pi*np.arange(6)/6
y=2*pi*np.arange(7)/7
def wrap(x,y,v):return expi(y,X)@expi(y+v*x,Z)
assert np.max(abs(wrap(x[:,None],y[None,:],3)-wrap(x[:,None],y[None,:],-3)))<1e-13
assert norm(wrap(.1,.2,3)-wrap(.1,.2,-3))>.5
print('Finite samples at twice the radius cannot determine the cover')
