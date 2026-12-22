"""Pulse optimum, model likelihood identities and affinity scaling.
These are numerical checks of the limiting laws, not measured counts.
"""
from math import atan,ceil,cos,exp,log,pi,sin,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import roots_genlaguerre
def area(z):
    return sqrt(8/(1+2*z+sqrt((1+2*z)**2+32*z)))
def contrast(p,z):
    return 3*p*p/8/(1+p*p)**1.25*exp(-z*p*p/2)
def n_count(c):
    return ceil(4*(1+1/1.3**2)*log(100)/c**2)
def phi(y):
    return exp(-y*y/2)/sqrt(2*pi)
def gap(p,z):
    angle=2.5*atan(p)-p/2
    f=lambda y:-phi(y)*(y**4-6*y*y+3)*cos(p*(y*y-1)/2-angle)/4
    return quad(f,0,13,epsabs=1e-12,epsrel=1e-12,limit=200)[0]*exp(-z*p*p/2)
print("     z       area         fixed gap   adjusted gap   trials/group     z*gap")
for z in [0,.01,.1,.25,.5,1,2,5,10,50,100,1000,10000]:
    p=area(z)
    c=contrast(p,z)
    best=minimize_scalar(lambda t:-contrast(t,z),bounds=(0,4/sqrt(1+z)),method='bounded',
                         options={'xatol':1e-12})
    assert abs(c+best.fun)<1e-11 and abs(gap(p,z)-c)<2e-12
    assert max(abs(p-best.x),0)<2e-7
    for g in [.9,1,1.1]:
        w=g*p
        assert 32*sin(pi*w/4)/w**4>1.3
    print(f"{z:8g}   {p:.8f}   {contrast(2,z):.8f}   {c:.8f}  {n_count(c):13d}    {z*c:.8f}")
print(f"limit 3/(4e) {3/(4*exp(1)):.9f}")
print("Calibration uses limiting gain one and centred Gaussian incoming fluctuation.")
# q^2 in vacuum is Gamma(1/2, 1). n=1 multiplies density by 2q^2,
# and mixture c by 1/2+(2q^2-1)^2/4. Compute directly in Gaussian noise.
def coefficient(z,n):
    t,w=roots_genlaguerre(n,-.5)
    w=w/sqrt(pi)
    m=(t-.5)/sqrt(z)
    a,b=w*2*t,w*(.5+(2*t-1)**2/4)
    def diff(y):
        g=np.exp(-.5*(y-m)**2)/sqrt(2*pi)
        return .5*(sqrt(g@a)-sqrt(g@b))**2
    return z*z*quad(diff,-14,24,points=[0,3,8,15],epsabs=2e-18,limit=350)[0]
print("z        z^2*(1-affinity) [48 and 96 Gaussian nodes]")
for z in [4,16,64,256,1024,4096,16384]:
    v0,v1=coefficient(z,48),coefficient(z,96)
    print(f"{z:5}    {v0:.9f}   {v1:.9f}")
    assert abs(v0-v1)<1e-6
assert abs(v1-9/64)<.0002
print(f"affinity coefficient limit {9/64:.9f}")
