"""Two phases and six positions per scale, compared to the pulse ODE."""
from pulse import transfer,lab
from math import pi
import numpy as np
from itertools import product
m,R,L=1.,2.,1.
def run(x,y,z,delta,shape):
    s,I,T,M,nu,h=lab(x,y,z,L,m,R,delta)
    D=y+z
    assert s<h<=1/L+1.e-12
    assert T*M<=.2500000001 and nu*T<=.5000000001
    JT=int(np.ceil(np.log2(R/(m*s*L))))
    offsets=L/(2*R)*2.**np.arange(JT+1)
    phase=offsets*D*h
    idx=np.nonzero(phase>=1-1.e-13)[0][0]
    assert phase[idx]<=2.+1.e-13
    a,b=transfer(nu,T,M,shape)
    # Conservative two-point averaging right at extreme aperture phase.
    aperture=np.cos(h*L/2)
    assert abs(b)>m/(8*R) and abs(b)<=R/(3*m)+1e-12
    incident=a*np.exp(.175j)
    other=b*np.exp(-.375j)*aperture
    Z=incident+other*np.exp(1j*phase)
    diff=abs(Z-(incident+other))
    assert diff[idx]>.75*abs(b)>3*m/(32*R)
    # All tested starting phases, at the first successful scale.
    theta=phase[idx]
    samples=np.arange(6)*theta
    B=incident+other*np.exp(1j*(samples+np.arange(216)[:,None]*2*pi/216))
    assert np.min(np.ptp(B.real,axis=1))>.94*abs(b)
    return offsets,diff
for delta in [.25,.125,.0625]:
    off,val=run(1.5,1.,1.,delta,'bump')
    print('delta %.4f  sites %d   max offset %.2f   max difference %.7f'%(delta,len(off)+1,off[-1],val.max()))
    if delta==.25:print('differences',' '.join('%.6f'%v for v in val))
j=0
for y,z,delta,frac in product([1.,1.25,1.5],[1.,1.35,2.],[.03125,.125,.25,.5],[0.,.5,1.]):
    x=y+delta+(2-y-delta)*frac
    run(x,y,z,delta,'skew')
    j+=1
print(j,'tilted parameter settings with 216 single-input phases each pass')
