"""Gravity of a four-turn pair archive on a finite Einstein diamond."""
import numpy as np
from gravity import grid
from math import pi,comb
def qmin(m,bits):
    q=0
    while comb(m+q-1,q)<2**bits:q+=1
    return q
assert qmin(4,1)==1 and qmin(4,7)==8 and qmin(2,7)==127
f=1.e-5
s=.2
p=.08
n=4
starts=(np.arange(4)*4+8)/128
width=3/128
def profile(r):
    pos=np.clip((r[:,None]-starts[None,:])/width,0.,1.)
    return (2*pi*f/width*30*(pos*(1-pos))**2).sum(axis=1)
def solve(N,bits):
    q=qmin(4,bits)
    e=.5+.01*q
    c=s*np.sqrt(2*e)
    assert .2<=c<=.22
    state,du,dv,signal,E,D=grid(N,p=p,c=c,train=profile)
    A,P,O,Y=state
    r=np.linspace(0,.25,N+1)
    tv=2*pi*f*n
    assert abs(np.trapezoid(signal,r)-tv)<tv*.00005
    assert np.trapezoid(signal**2,r)<.01
    # On v=0, Omega=0 means d(affine)/du=1/sqrt(A).
    # Twice the outgoing affine derivative of sqrt(A) equals A_u.
    Iplus=.25
    Iminus=np.trapezoid(1/A[:,0],r)
    budget=du[0,0,0]-du[0,-1,0]
    emax=(Iminus*(budget-tv**2/Iplus)-(.25*p)**2/2)/(2*(.25*s)**2)
    strength=2*signal[:,None]*signal[None,:]*np.sqrt(A)*np.exp(-2*O)
    load=strength.max()/.5
    assert 0<load<.01 and .5*E>tv**2 and D>3*tv**2
    Theta=np.diag(Y)/np.sqrt(2*e)
    ticks=np.interp(starts,r,Theta)
    ends=np.interp(starts+width,r,Theta)
    assert np.all(np.diff(Theta)>0) and all(ends[:-1]<ticks[1:])
    # Direct phase integrals through separated clock selectors.
    limits=np.r_[0,(ticks[1:]+ends[:-1])/2,.1]
    phases=[]
    for left,right in zip(limits[:-1],limits[1:]):
        part=np.where((Theta>=left)&(Theta<right),signal,0)
        phases.append(np.trapezoid(part,r)/(4*f))
    assert max(abs(np.array(phases)-pi/2))<8e-5
    assert emax<e+.0004
    if N>=256:assert emax>=e
    if bits==1:assert emax<.58
    print('%3d  %2d  %d  %.3f  %.8f  %.8f  %.8f  %.7f'%(N,bits,q,e,budget,emax,D,load))
    return emax
print("N  bits  q    e     focusing   inferred cap  area change  peak S/T")
for bits in (1,7):
    results=[solve(N,bits) for N in (128,256,512)]
    assert abs(results[-1]-results[-2])<1e-6
print("Early preparation excludes the seven-bit shell at fixed tick calibration.")
print("Full preparation passes focusing, threshold and clock-window checks.")
