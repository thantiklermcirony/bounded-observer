"""Check the paired integrals directly, including endpoint atoms."""
import math
import cmath
import numpy as np
from scipy.integrate import quad
pi=math.pi

def integral(g,u,e):
    points=sorted(set([-1.,1.,u]+[u+i*e for i in (-10,-1,1,10) if -1<u+i*e<1]))
    return sum(quad(g,a,b,epsabs=2e-10,epsrel=2e-10,limit=200)[0] for a,b in zip(points,points[1:]))

def two(u,e):
    z=complex(u,e)
    w=z-cmath.sqrt(z-1)*cmath.sqrt(z+1)
    def integrand(t):
        return -math.sqrt(max(0.,1-t*t))*(t-u)/pi/((t-u)**2+e**2)
    x=integral(integrand,u,e)
    y=integral(lambda t:2*t*integrand(t),u,e)
    assert max(abs(x-w.real),abs(y-(w*w).real))<3e-8
    assert abs(x-u)<=math.sqrt(e)+1e-9
    assert abs(y-(2*u*u-1))<=2*math.sqrt(e)+2*e+1e-9
    return (x,y)

def three(u,e):
    def q(t):return e/pi/((t-u)**2+e**2)
    def signal(t):return 2*(t-u)*q(t)/((t-u)**2+e**2)
    base=integral(q,u,e)
    cuts=integral(lambda t:t*signal(t),u,e)
    x=integral(lambda t:signal(t)*(t*t-1)/2,u,e)
    y=integral(lambda t:signal(t)*(t**3-t)/2,u,e)
    check=[integral(lambda t:q(t)*t,u,e),integral(lambda t:q(t)*(3*t*t-1)/2,u,e)]
    assert max(abs(x-check[0]),abs(y-check[1]))<1e-8
    assert abs(cuts-(base-q(1)-q(-1)))<2e-7
    loss=1-base
    assert loss<=math.sqrt(pi*e*(1+abs(cuts))/2)+1e-9
    h=e*math.log1p(4/e**2)/pi
    assert abs(x-u)<=loss+h+1e-8
    assert abs(y-(3*u*u-1)/2)<=loss+3*h+1e-8
    return np.array([x,y,cuts,loss])

for e in (.2,.03,.003):
    for u in np.linspace(-1,1,21):
        two(u,e)
        three(u,e)
print("2 and 3 spatial dimensions. 63 direct quadratures each. Both endpoints included.")
print("Endpoint camouflage. True second moment contrast = 1/4. Measured first, second, boundary, loss.")
for e in (.1,.01,.001,.0001):
    x,y,c,l=(three(-1,e)+three(1,e)+2*three(0,e))/4
    assert l<=math.sqrt(pi*e*(1+abs(c))/2)
    assert abs(y-.25)<=l+3*e*math.log1p(4/e**2)/pi
    print("%.4g %.5f %.6f %.4f %.6f"%(e,abs(x),y,c,l))
assert abs(y)<.002 and abs(c)>1000
print("Finite Abel samples. Direct radial sums compared with integrated kernels.")
for s in (2,3):
    e=.25
    for x in (-1.7,-.12,0.,.7,1.95):
        high=160.
        n=160000
        r=(np.arange(n)+.5)*high/n
        y=np.sum(r**(s-2)*np.exp(-e*r)*np.sin(r*x))*high/n
        target=x/(x*x+e*e) if s==2 else 2*e*x/(x*x+e*e)**2
        assert abs(y-target)<2e-7
print("Ten radial sums passed.")
