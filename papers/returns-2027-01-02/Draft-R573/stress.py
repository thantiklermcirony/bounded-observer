"""R573. Detector and ensemble counterfeits. Independent Fourier checks."""
from math import exp, pi, log, sqrt
import numpy as np
from scipy.integrate import quad
from scipy.special import expit

print("Two equal volumes, mean signs")
for m in [1, 2/3]:
    print('meter %.5f sign %.6f'%(m,1-2*expit(m*log(2))))
rng=np.random.default_rng(573)
n=1_000_000
def signed(mean):
    return np.where(rng.random(n)<(1+mean)/2,1,-1)
for gamma,k in [(1.,1.),(2/3,2/3)]:
    # Beta law comes from the transformation p=(1+tanh x)/2.
    p=rng.beta(gamma/2,gamma/2,n)
    # Use the limiting response for a possible rounded value p=0 or p=1.
    with np.errstate(divide='ignore'):
        x=.5*(np.log(p)-np.log1p(-p))
    b=signed(1-2*p)
    c=np.mean(b*signed(1-2*p))
    def response(u):
        return signed(-np.tanh(u+k*x))
    drop=np.mean(response(-2.)-response(2.))
    ratio=4*np.mean(b*response(rng.uniform(-2.,2.,n)))/drop
    corrected=ratio*(1-c)/c
    assert abs(c-1/(1+gamma))<.006 and abs(ratio-k/gamma)<.012
    assert abs(corrected-k)<.02
    print('gamma %.5f k %.5f ratio %.6f two-bit %.6f corrected %.6f'%(gamma,k,ratio,c,corrected))

def integral(t,f):
    v,e=quad(f,0,np.inf,weight='cos',wvar=t,epsabs=2e-11,limit=300)
    assert e<1.e-9
    return v
for t in [.25,.5,1,2,4]:
    m=integral(t,lambda z:2/(pi*(1+z*z)))
    D=integral(t,lambda z:2*(1-z*z)/(pi*(1+z*z)**2))
    assert abs(m-exp(-t))<1e-9 and abs(D-t*m)<1e-9
    print('x %.2f mean %.7f matched %.7f conditional %.7f %.7f'%(t,m,D,m+D,m-D))
for n in [64,1024,16384]:
    a=(np.arange(n)+.5)/n
    z=np.tan(pi*a/2)
    err=0.
    for t in np.linspace(0,4,129):
        y=np.cos(t*z)
        err=max(err,abs(np.mean(y)-exp(-t)),abs(np.mean(y*np.cos(pi*a))-t*exp(-t)))
    limit=4*sqrt(4/(pi*n))+1/n
    assert err<limit
    print('midpoints',n,'129 exposures, max sampled error %.6f theoretical upper %.6f'%(err,limit))
for _ in range(500):
    m=np.exp(-rng.uniform(0,10,5))
    p=rng.dirichlet(np.ones(5))
    M=p@m
    V=p@(m*m)-M*M
    gap=p@(m*np.log(m))-M*log(M)
    assert .5*V-1.e-12<=gap<=V/M+1.e-12
print('500 mixtures passed both gap inequalities')
# An exact mixture at k < 1. Numerically check its Fourier transform.
k=2/3
for t in [.1,.5,1.,2.,4.]:
    # Stable evaluation of 2 Re(sech(u+i*pi*k/2))/pi for u>=0.
    def density(u):
        z=np.exp(-u-1j*pi*k/2)
        return 4/pi*(z/(1+z*z)).real
    h=integral(t,density)
    assert abs(h/np.cosh(pi*k*t/2)-1/np.cosh(pi*t/2))<1.e-9
print('3D amplitude counterfeit matches log-magnitude transform at five test frequencies')
