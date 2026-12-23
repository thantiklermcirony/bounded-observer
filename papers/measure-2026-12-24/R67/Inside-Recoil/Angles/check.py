"""R67. Independent momentum integrations, recoil and nine record checks."""
from math import pi, sqrt
from fractions import Fraction as R
from itertools import product
import numpy as np

g=1/4
M=256/315
beta=R(23,100000)
assert 9*((64*beta)**2+R(7,490)**2)<R(4,1000)
assert R(2,128**2)+R(65,10*65536)<beta
assert R(999,1000)-R(1,16)*R(11325,10000)>R(927,1000)
assert R(1,10**2)*R(104,100)<R(11,1000)
assert R(19,20) < R(927,1000)*R(105,100)**2

def u(K,s):
    if K==0: return np.zeros_like(s)
    if K<0: return -np.tanh(s)**2
    return np.tan(s)**2

def samples(l,r,n):
    z,w=np.polynomial.legendre.leggauss(n)
    x=l+(r-l)*(z+1)/2
    y=w*np.sin(pi*(1+z)/2)**2
    assert abs(y.sum()-1)<1e-12
    return x,y

def grav(e,r):
    return -sqrt(2*(.25+e**2*r)/3)

def norms(e,K,n):
    h=e/12
    d=h/128
    I=e*d*g*g*M/2
    eta=I*h*h/65536
    x,w=np.polynomial.legendre.leggauss(32)
    k2=(1-x*x)**4
    W=k2*w/M
    assert abs(sum(W)-1)<1e-13
    b0=sum(W/np.sqrt(1-g*g*k2))
    p,wp=samples(grav(e,1.001),grav(e,.999),n)
    a,wa=samples(.25,.75,n)
    b,wb=samples(-.125,.125,n)
    weight=np.einsum('i,j,k->ijk',wp,wa,wb)
    r=(1.5*p*p-.25)/e**2
    peak=basemax=fail=0.
    averages=[]
    for j in range(1,10):
        t=j*h+d*x
        y=u(K,t)
        yc=u(K,j*h)
        shift=g*g*k2*(1+b[None,:,None]+a[:,None,None]*y)
        rad=r[:,None,None,None]-shift[None,:,:,:]
        assert np.min(rad)>.927 and np.max(rad)<1.001
        assert np.max(abs((rad+shift[None,:,:,:])-r[:,None,None,None]))<5.e-16
        wbasis=W/np.sqrt(rad)
        ref=wbasis.sum(axis=-1)
        sig=(wbasis*y).sum(axis=-1)
        assert np.max(abs(ref-b0))<.006
        assert np.max(abs(sig-yc*ref))<=2*d*d
        variance=np.sum(weight*(sig-yc*ref)**2)+(eta/I)**2*((2*pi)**2+(4*pi*yc)**2)
        varb=np.sum(weight*(ref-b0)**2)+(eta/I*4*pi)**2
        fail+=(64/h**2)**2*variance+varb/.49**2
        peak=max(peak,sqrt(variance)/h**2)
        basemax=max(basemax,sqrt(varb))
        averages.append(1/sqrt(1+np.sum(weight*sig)/np.sum(weight*ref)))
    assert peak<.00023 and basemax<.007 and fail<.004
    # Diagnostic only. These are ratios of means, not outcome probabilities.
    f=np.array(averages)
    for v in (1,2,3):
        r=(f[:-2*v]+f[2*v:])/(2*f[v:-v])
        ideal={-1:np.cosh(v*h),0:1.,1:np.cos(v*h)}[K]
        assert np.max(abs(r-ideal))<.001*h*h
    return peak,basemax,fail,1/eta

# Check phase derivatives against both recorded displacements directly.
x,w=np.polynomial.legendre.leggauss(64)
for K,j,a,b,r in product((-1,0,1),(1,5,9),(.31,.69),(-.09,.09),(.9991,1.0009)):
    e=.125
    h=e/12
    d=h/128
    y=u(K,j*h+d*x)
    k2=(1-x*x)**4
    def H(A,B):
        z=r-g*g*k2*(1+B+A*y)
        phase=-np.dot(w,np.sqrt(z))
        return phase,np.dot(w,k2*y/np.sqrt(z))*g*g/2,np.dot(w,k2/np.sqrt(z))*g*g/2
    q=1e-4
    _,sa,sb=H(a,b)
    assert abs((H(a+q,b)[0]-H(a-q,b)[0])/(2*q)-sa)<2e-11
    assert abs((H(a,b+q)[0]-H(a,b-q)[0])/(2*q)-sb)<2e-11
print('72 two-port phase-gradient checks passed.')
print('K   1/e    max RMS difference / h^2    max reference RMS    union estimate   reference volume')
for K in (-1,0,1):
    volumes=[]
    for den in (8,16,32,64):
        a=norms(1/den,K,12)
        b=norms(1/den,K,16)
        assert max(abs(v-z) for v,z in zip(a,b))<5.e-10
        volumes.append(b[-1])
        print('%2d  %3d          %.6g             %.6g         %.6g       %.6g'%((K,den)+b))
    assert all(abs(y/x-16)<1e-12 for x,y in zip(volumes,volumes[1:]))
print('Numerical second moments and union estimates. No sample-frequency claim.')
print('The uniform bound in the paper uses inequalities, independent of this quadrature.')
