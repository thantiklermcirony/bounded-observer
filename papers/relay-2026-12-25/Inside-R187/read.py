"""Independent numerical propagation for the Three.md pointer readout.
B and C are conserved and start sharp. Simulate each such sector separately.
"""
from math import acos,sqrt,pi,fsum
from cmath import exp
from functools import lru_cache

lam=768768
width=16/35
eta=1/36
settings=[(1,1,0),(1,-1,0),(-1,1,0),(-1,-1,0),(1,-1,1/43),(1,-1,-1/43)]

@lru_cache(maxsize=None)
def integrate(m,mean,s,n):
    # Integrated eigenvalue, subtracting the common scalar by rationalization.
    def sample(i):
        x=i/n
        b=(4*x*(1-x))**3
        y=s*b/3
        return lam*s*b*m/(1+sqrt(1+y*m) if mean is None else 2*sqrt(1+y*mean))
    return fsum((1 if i in (0,n) else (4 if i%2 else 2))*sample(i)
                for i in range(n+1))/(3*n)

def prep(r,h,n,reduced):
    s=2*acos(r)/(lam*width)
    mean=None if reduced else 0
    U,V=[exp(-.5j*h*integrate(m,mean,s,n)) for m in (1,-1)]
    # +/- eigenvectors of Y from zero.
    return (U+V)/2,1j*(U-V)/2

def sign(x,y,axis,h,n,reduced):
    # Compute the amplitudes in both pointer sectors after the final gate.
    q=(-1j*y,1j*x) if axis=='Y' else (y,x)
    r=[(a-b)/2 for a,b in zip((x,y),q)]
    s=pi/(lam*width)
    mean=None if reduced else 0
    U,V=[exp(-1j*h*integrate(m,mean,s,n)) for m in (1,-1)]
    p0=sum(abs(a+((U+V)/2-1)*b)**2 for a,b in zip((x,y),r))
    p1=sum(abs(.5j*(U-V)*a)**2 for a in r)
    assert abs(p0+p1-1)<2e-12
    return p0-p1

def coherence(setting,reduced,h,delta,n):
    u,v,r=setting
    a,b=prep(r,h,n,reduced)
    mean=None if reduced else u+v+abs(a)**2-abs(b)**2
    x,y=[t*exp(-2j*h*(1+delta)*integrate(u+v+l,mean,eta,n)) for t,l in ((a,1),(b,-1))]
    return sign(x,y,'X',h,n,reduced)-1j*sign(x,y,'Y',h,n,reduced)

def run(reduced,h=1.,jitter=0.,n=2048):
    a,b,c,d,e,f=[sum(coherence(s,reduced,h,delta,n) for delta in (jitter,-jitter))/2 for s in settings]
    return (a*d*(b*c).conjugate()).real,(e*f.conjugate()).real

if __name__=='__main__':
    for name,reduced in [('square root',True),('common rate',False)]:
        for h in (.999,1.,1.001):
            x,y=run(reduced,h)
            a,b=run(reduced,h,n=4096)
            assert abs(x-a)+abs(y-b)<1e-7
            assert x<-.999 and (y>.999 if reduced else y<-.999)
            print("%-11s  h %.3f  T % .7f   L % .7f"%(name,h,x,y))
    x,y=run(True,jitter=80.453e-6)
    assert abs(x)<1e-7 and abs(y)<1e-7
    print("Two-point jitter 80.453 ppm, both magnitudes below 1e-7.")
    print("PASS")
