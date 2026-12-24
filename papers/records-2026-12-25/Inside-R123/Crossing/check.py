"""Receiver probability. Rational enclosures use integer arithmetic. FFT is a cross-check."""
import math
from fractions import Fraction as R
import numpy as np
from numpy.polynomial.legendre import leggauss

N=8192
D=10**12
def lower(i):
    return math.isqrt(D**2*N**4//(N**4+i**3*N+i**4))
low=R(sum(map(lower,range(1,N+1))),N*D)
high=R(sum(lower(i)+1 for i in range(N)),N*D)
assert R(867,1000)<low<high<R(868,1000)
print('Horizon bounds %.8f .. %.8f'%(float(low),float(high)))
P0=65536
delta=1024
T0=.04
t=.99
pair=t*t
def variance(alpha):
    return (R(22,7)/(2*delta))**2+(alpha*delta/(10*P0))**2
good=R(9801,10000)
early=variance(R(0))/R(6,100)**2
arrives=good*(1-variance(R(1))/R(137,1000)**2)
miss=good*variance(R(1,2))/R(106,1000)**2
assert arrives>R(979,1000) and miss<R(3,10000) and early<R(7,10000)
print('Early tail < %.8f   late p fast > %.8f   slow < %.8f'%(float(early),float(arrives),float(miss)))
print('All-trial CHSH-type fast lower %.7f'%(2*math.sqrt(2)*float(arrives)))

def recv(time,nq):
    T=np.atleast_1d(time)
    theta=np.arccosh(1/(1-t))/2
    r=np.tanh(theta)
    def FB(x):
        p=np.tanh(theta*x)/r
        return p/(1-t/2+t*p/2)
    l=np.clip((T-.58)/.05-2,0,1)
    u=np.clip((T-.58)/.05,0,1)
    p=FB(l)
    idx=(l<u)
    z,v=leggauss(nq)
    w=(u[idx]-l[idx])[:,None]/2
    x=l[idx,None]+w*(1+z)
    d=theta*(1+r*r)/(r*(1-r*r))/np.cosh(theta*(1+x))**2
    q=(1+np.tanh(theta*((T[idx,None]-.58)/.05-x-1))/r)/2
    p[idx]+=(w*d*(q/(1-t*FB(x)*(1-q)))**2)@v
    return pair*p

def simulate(a,alpha,n,width,nq):
    x,v=leggauss(64)
    h=1-1/a
    y=1-h*(1+x)/2
    z=1+y**3+y**4
    tc=T0+alpha*h/2*np.dot(v,1/np.sqrt(z))
    q=(np.arange(n)-n//2)*(width*delta/n)
    keep=np.abs(q)<delta
    d=q[keep,None]
    phase=alpha*h*q[keep]*((1/(np.sqrt(z+d*y**4/P0)+np.sqrt(z)))@v)
    amps=np.zeros(n,dtype=complex)
    amps[keep]=np.cos(np.pi*q[keep]/(2*delta))*np.exp(-1j*phase)*math.sqrt(width/n)
    mass=np.abs(np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(amps),norm='ortho')))**2
    T=T0+(np.arange(n)-n//2)*2*np.pi/(width*delta)
    p=np.dot(mass,recv(T,nq))
    assert abs(mass.sum()-1)<1e-12
    assert np.dot(mass,(T-tc)**2)<float(variance(R(alpha)))*1.001
    if a>=25:assert (p>float(arrives) if alpha==1 else p<float(miss))
    return tc,p

grid=recv(np.linspace(.55,.76,4097),80)
assert grid.min()==0 and abs(grid.max()-pair)<1e-12 and np.diff(grid).min()>-1e-12
for alpha in [1,.5]:
    for a in [1,2,3,3.5,4,5,25,100]:
        _,v=simulate(a,alpha,32768,8,40)
        center,p=simulate(a,alpha,65536,16,80)
        assert abs(v-p)<1e-7
        print('alpha %.1f  a %5.1f  center %.6f  receive %.10f'%(alpha,a,center,p))
