"""Exact matrix identities and independent time samples for the asymptotic speed proof."""
from math import exp,sinh,asinh,acosh,sqrt,ceil
import numpy as np
from device import design,reduced

def floor(d):
    k,L,g,start,t=design(d)
    z=t**(-1/3)
    q=exp(-2*z*L+4*t*sinh(z))/(4*sinh(z))
    E=g*g*t*t+4*(2-g*g)*t*(1+q)/(g*g)+4*(L+1)*t*q
    F=(L+2*t)*(2*t*(sinh(z)/z-1)+1/(2*z))
    return max(0.,1-(E+F)/(4*start*start-k*k))

def test_commutators():
    for L in range(3,25):
        for g in (.2,.5,.95,1.):
            w=np.ones(L)
            w[0]=g
            H=np.diag(w,1)+np.diag(w,-1)
            X=np.diag(np.arange(L+1))
            V=1j*(H@X-X@H)
            A=1j*(H@V-V@H)
            assert np.max(abs(A-2*np.diag([g*g,1-g*g]+[0.]*(L-2)+[-1.])))<1e-12
            assert np.max(abs(np.linalg.eigvalsh(V)))<=2+1e-12
            DD=1j*(H@(X@V+V@X)-(X@V+V@X)@H)
            expected=8*np.eye(L+1)-2*H@H
            expected[0,0]-=4*(2-g*g)
            expected[-1,-1]-=4*(L+1)
            assert np.max(abs(DD-expected))<1e-12

def upper(d,t):
    if t<=0:return 0.
    if t>=d:return 1.
    z=acosh(d/t)
    return min(1.,(2*t*exp(2*t*sinh(z)-2*d*z))**2)
def samples(d):
    k,L,g,a,b=design(d)
    times=np.r_[np.linspace(0,d,51),np.linspace(a,b,41)]
    p=np.sum(abs(reduced(L,g,times)[k:])**2,axis=0)
    assert all(v<=upper(d,t)+2.e-12 for t,v in zip(times,p))
    values=p[51:]
    assert min(values)>=floor(d)-1.e-10
    raw=np.sum(abs(reduced(L,1,[a,(a+b)/2,b])[k:])**2,axis=0)
    return (g,a,b,min(values),values[20],raw[1],floor(d))

if __name__=='__main__':
    test_commutators()
    print('88 finite-chain velocity and acceleration checks')
    print('d   g        first time  last time    min41    midpoint  uniform-g=1 midpoint   proof floor')
    for d in (4,16,32,64,128,256,512,1024):
        print('%4d %.6f %8.1f  %8.1f    %.6f  %.6f      %.6f             %.6f'%((d,)+samples(d)))
    print('Additional bounds only, no simulation. One interval for each d.')
    for d in (4096,10**4,10**6,10**8,10**10,10**12):
        k,L,g,a,b=design(d)
        print('d %13d   T/d [%.6f, %.6f]   floor %.6f'%(d,a/d,b/d,floor(d)))
