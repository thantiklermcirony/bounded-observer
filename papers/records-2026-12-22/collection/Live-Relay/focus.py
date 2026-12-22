"""Compute geometric bounds from a grid and compare with the local records."""
import numpy as np
from four import diamond
from collision import profile

def check(n,L,amp,m=1.,h=1.):
    Y=diamond(n,L,amp=amp,mass=m,h=h)
    r=Y[:,:,0]
    E=np.exp(2*Y[:,:,1])
    lo,hi=np.min(r),np.max(r)
    a=abs(r[-1,-1]**2-r[0,-1]**2-r[-1,0]**2+r[0,0]**2)
    uv=np.exp(4*Y[:,:,1]) # shape control for finite values
    assert np.isfinite(uv).all()
    t=np.linspace(0,L,n+1)
    J=4*(amp*profile(t/L))**2
    q1=np.trapezoid(J/(2*r[:,0]),t)
    q2=np.trapezoid(J/(2*r[0,:]),t)
    maxs=max(np.max(np.abs(np.diff(row)))*n/L for row in [r[:,0],r[0,:]])
    K=(2*L*hi*maxs+a)/(2*lo**2)
    d=m*m*np.max(E)*hi*L*L/(4*lo)
    eta=K+d
    Q=a/(2*lo**2)+K*K+m*m*np.max(E)*L*L/4
    assert Q<1 and eta<1
    bound=abs(h)*L*hi*(q1+q2)/(2*lo**2*(1-Q)*(1-eta)**2)
    actual=max(abs(Y[-1,-1,4:8]))
    assert actual<=bound
    return q1+q2,eta,Q,actual,bound

if __name__=='__main__':
    print('L  amplitude    incident slope loss   eta      Q      largest record    bound')
    for L in [.1,.05,.025,.0125]:
        for amp in [.5,1.,2.]:
            row=check(128,L,amp)
            print('%6.4f %5.2f        %9.6f    %8.5f %8.5f   %11.5g  %11.5g'%(L,amp,*row))
    print('Finite grids give estimates, not certified suprema.')
