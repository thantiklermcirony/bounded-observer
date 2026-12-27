"""Aperture and calibration. Simulations use only constructed kernels."""
import numpy as np
from math import comb,pi,sin,sqrt,cos,log
from scipy.linalg import toeplitz,eigvalsh
from scipy.integrate import quad

def ker(n,w):
    c=np.zeros(w);c[0]=comb(2*n,n)/4**n
    for j in range(min(w-1,n)):
        c[j+1]=c[j]*(n-j)/(n+j+1)
    return c
def probe(c,f,d):
    x=f*np.exp(1j*d*np.arange(len(f)))
    out=np.convolve(x,np.r_[c[:0:-1],c],mode="valid")
    return float(np.real(np.vdot(x,out))),float(np.real(np.vdot(out,out)))
def upper(t,d):
    return quad(lambda x:cos(x/2)**(2*t),0,d,epsabs=1e-13)[0]/d
print("One offset throughout each trip. t=256. Initial and final width 242.")
print("radians, degrees, sine input (paired), uniform lower, necessary upper, optimum upper at endpoints")
t=256;w=242;f=np.sin(pi*np.arange(1,w+1)/(w+1));f/=np.linalg.norm(f)
for d in [.0001,.001,.002,.004,.008,.02,.05,.15]:
    _,p=probe(ker(t//2,w),f,d)
    lo=max(0,1-t*(sin(pi/(2*(w+1)))**2+sin(d/2)**2))
    up=upper(t,d)
    # Average WHOLE-FRONT probability at +d and -d bounds worst case.
    g=ker(t,w)*np.cos(d*np.arange(w))
    alt=eigvalsh(toeplitz(g),subset_by_index=[w-1,w-1])[0]
    for x in np.linspace(-d,d,41):
        P,y=probe(ker(t//2,w),f,x)
        assert y>=lo-1e-10 and y>=P**2-1e-10
    assert lo<=min(alt,up)+1e-10
    print("%.4f %.5f %.8f %.8f %.8f %.8f"%(d,d*180/pi,p,lo,up,alt))
print("Whole-front eigenvalue bounds with padding. Modes tested:")
checks=0
for n in [1,4,9,16,32,64,256]:
    for w in [2,4,8,16,32,64,128]:
        z=eigvalsh(toeplitz(ker(n,w)))[::-1]
        for r in [0,1,round(2*sqrt(n)),round(4*sqrt(n))]:
            j=np.arange(1,w+1)
            lo=np.cos(j*pi/(2*(w+1)))**(2*n)
            hi=np.cos(j*pi/(2*(w+2*r+1)))**(2*n)+2*np.exp(-(r+1)**2/n)
            assert min(z-lo)>-1e-11 and min(hi-z)>-1e-11
            checks+=w
print(checks)
print("Joint leading loss. Whole-front endpoint upper and paired sine input brackets for worst loss divided by leading expression.")
for t in [16,64,256,1024]:
    w=t
    f=np.sin(pi*np.arange(1,w+1)/(w+1));f/=np.linalg.norm(f)
    d=pi/w
    v=ker(t,w)*np.cos(d*np.arange(w))
    u=eigvalsh(toeplitz(v),subset_by_index=[w-1,w-1])[0]
    a=t*(sin(pi/(2*(w+1)))**2+sin(d/2)**2)
    lead=t*(pi*pi/(w*w)+d*d)/4
    assert 0<1-u<=a+1e-10
    print(t,round((1-u)/lead,6),round(a/lead,6))
