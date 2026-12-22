"""Replace closed/closed by a heavier open/open channel. Same incoming light stress.
Only shape, gains and response masses used for basic mode. Optional refinement
requires background and focusing calibration. No launch rate is input to either.
"""
import numpy as np
from scipy.special import j0
from scipy.optimize import brentq
from itertools import product
from four import diamond,residual
from collision import profile

def shape(n=22):
    t,w=np.polynomial.legendre.leggauss(n)
    s=np.r_[(t+1)/4,(t+3)/4]
    p=profile(s)
    weights=np.tile(w,2)/4
    mean=weights@p
    mean2=weights@(p**2)
    W=(weights*p)/mean
    w2=W[:,None]*W[None,:]
    d=np.sqrt((1-s[:,None])*(1-s[None,:]))
    def kernel(x,tilt=0.):
        return np.sum(w2*(1+tilt*(.5-s[:,None]))*j0(x*d))
    return kernel,mean2
K,M2=shape()

def invert(D,fast,order=0,slope=.25+2*M2,W0=1.5):
    R,A,B,Z=D
    u,v=4*A/R,4*B/R
    tilt=(u+v) if order else 0.
    x=brentq(lambda t:K(t,tilt)-Z/R,0.,2.4)
    L=x/fast
    a,b=u/L,v/L
    if order:
        mixed=-a*b+W0/4
        bias=slope+.25-2*mixed
        a,b=a+L*(a*a+a*b+bias)/2,b+L*(b*b+a*b+bias)/2
    return np.array([L,a+b,b-a,4*a*b])

def box(D,fast,eps=1e-9,order=0):
    # Outward analytical bounds on physical inputs, evaluated in floating point.
    R,A,B,Z=D
    assert R>eps and Z>eps
    def bounds(x):
        vals=[(x+i*eps)/(R+j*eps) for i,j in product([-1,1],repeat=2)]
        return np.array([min(vals),max(vals)])
    U,V,Q=4*bounds(A),4*bounds(B),bounds(Z)
    tilt=(U+V) if order else [0.]
    assert max(abs(t) for t in tilt)<2
    roots=[brentq(lambda t:K(t,w)-q,0.,2.4)/fast for w in tilt for q in Q]
    duration=[min(roots),max(roots)]
    def span(vals):return np.array([min(vals),max(vals)])
    def mul(*xs):return span([np.prod(z) for z in product(*xs)])
    a,b=mul(U,1/np.array(duration)),mul(V,1/np.array(duration))
    if order:
        fix=.25+2*M2+.25-1.5/2+2*mul(a,b)
        a,b=a+mul(duration,mul(a,a+b)+fix)/2,b+mul(duration,mul(b,a+b)+fix)/2
    return 4*mul(a,b)

def main():
    print('Fast 4th mass. Incoming energy unchanged. Error boxes use 1e-9 per record.')
    print('mass L        L read       H read   k read    K basic    K refined      basic interval      Z/R')
    for mass in (40.,80.,160.,320.,640.,1280.):
        L=1.6/mass
        y=diamond(176,L,fast=mass)
        D=y[-1,-1,4:8]
        l,H,k,J=invert(D,mass)
        J1=invert(D,mass,1)[-1]
        lo,hi=box(D,mass)
        print('%4d %7.5f %11.8f %9.6f %9.6f %9.6f %10.7f   [%9.6f,%9.6f] %.7f'%
              (mass,L,l,H,k,J,J1,lo,hi,D[-1]/D[0]))
        assert abs(J-5/6)<2.8*L and abs(J1-5/6)<14*L**2+.0002
        if mass<=320.:
            q0,q1=box(D,mass,order=1)
            print('  refined interval [%.7f,%.7f]'%(q0,q1))
            if mass==40.:assert max(abs(q0-5/6),abs(q1-5/6))<.02*5/6
        if mass==160.:
            assert max(abs(lo-5/6),abs(hi-5/6))>.1*5/6
            print('  records',' '.join('%.9g'%x for x in D))
            print('  max constraint residual %.4g'%residual(y,L))
    print('Fixed device, mass 160 and altered k. L=0.010')
    for k in (-.5,0.,.35,.8,1.25):
        y=diamond(144,.010,fast=160.,k=k)
        D=y[-1,-1,4:8]
        S=13/12-k*k
        z=invert(D,160.)
        z1=invert(D,160.,1)
        print('k=% .3f true K=% .7f, k read=% .7f, K basic=% .7f, K refined=% .7f'%(k,S,z[2],z[3],z1[3]))
        assert abs(z[2]-k)<.02 and abs(z1[3]-S)<.005
    print('Fixed device, mass 40. Noisy readout and changed initial gradients')
    for H,k in [(1.02,-.7),(.7,.35),(.35,.7),(.8,0.),(.65,.65)]:
        Y=diamond(192,.04,fast=40.,H=H,k=k)
        D=Y[-1,-1,4:8]
        q0,q1=box(D,40.,order=1)
        print('H,k %.3f % .3f true K=% .6f refined K=% .6f uncertainty [% .6f,% .6f]'%
             (H,k,H**2-k**2,invert(D,40.,1)[3],q0,q1))
        assert max(abs(x-H**2+k*k) for x in (q0,q1))<.02
    print('Refinement at fixed device mass 160, L=0.010')
    for n in [64,128,256,384]:
        y=diamond(n,.01,fast=160.)
        D=y[-1,-1,4:8]
        print(n, 'basic %.8f refined %.8f residual %.4g'%(invert(D,160.)[3],invert(D,160.,1)[3],residual(y,.01)))
    print('Numerical integration of detector kernel K(1.6) and mean squared envelope %.9f %.9f'%(K(1.6),M2))
    assert abs(K(1.6)-shape(34)[0](1.6))<1e-13
if __name__=='__main__':main()
