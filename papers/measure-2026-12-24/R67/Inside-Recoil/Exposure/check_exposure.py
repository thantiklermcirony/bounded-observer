"""Compare a calibrated blind exposure with box and ramp channels."""
from math import pi,cosh,cos,exp
import numpy as np
z,weight=np.polynomial.legendre.leggauss(96)
def avg(g,a,b):
    return sum(w*g(a+(b-a)*(1+x)/2) for x,w in zip(z,weight))/2
q=.08
freq=8*pi
a=pi/freq
b=cosh(a)
width=.42
g=lambda t:cosh(t)*(1+q*cos(freq*t))
def blind(f,s):
    # Translate all three taps by the same finite-width smooth kernel.
    radius=.03
    k=lambda v:exp(-1/(1-(v/radius)**2))
    def sample(v):
        x=s+v
        return k(v)*(f(x-a)+2*b*f(x)+f(x+a))/(2+2*b)
    return avg(sample,-radius,radius)/avg(k,-radius,radius)
def box(f,s):
    return avg(lambda v:f(s+v),0,width)
def ramp(f,s):
    return avg(lambda v:2*(1-v/width)*f(s+v),0,width)
points=np.linspace(-.5,.5,101)
err=max(abs(blind(g,s)-blind(cosh,s)) for s in points)
ck=-1+q*freq**2/(1+q)
assert err<1e-13 and ck>0
print('Synthetic curvature at zero: -1 vs %.8f. Smooth blind-channel maximum mismatch %.2g'%(ck,err))
for fun in (box,ramp):
    h=.19
    def defect(f,x):
        return fun(f,x+h)+fun(f,x-h)-2*cosh(h)*fun(f,x)
    small=max(abs(defect(cosh,s)) for s in points)
    large=max(abs(defect(g,s)) for s in points)
    assert small<1e-13 and large>.01
    print('%s maximum recurrence defects on 101 centers: %.3g and %.6f'%(fun.__name__,small,large))
# Lipschitz bound on [-.5, .5+.42+.01], conservative for both functions.
L=6
assert np.sinh(1)*(1+q)+cosh(1)*freq*q<L
for delta in (.01,.001,.0001,.00001):
    noise=1e-7
    worst=0
    for f in (g,cosh):
        for s in points:
            y=box(f,s)-width*(ramp(f,s+delta)-ramp(f,s))/(2*delta)
            # Worst additive error among independent instrument tolerances.
            worst=max(worst,abs(y-f(s))+noise+width*noise/delta)
    bound=noise+width*noise/delta+L*delta
    print('shift %.1e, maximum error with tolerance %.2e, analytic ceiling %.2e'%(delta,worst,bound))
    assert worst<=bound
print('Numerical quadrature only. Neither detector has been physically implemented.')
# Algebraic stress test of the ideal mean-source quantum readout.
from math import asin,sin,sqrt,pi as circle
assert 2*cosh(1)/63<1/20
m=.75
g0=.5
Mmax=1.5
assert g0*Mmax<circle/4
p=.01
for e in (1/8,1/32,1/128):
    h=e/160
    w=h
    s0=11*e/64
    assert s0+9*h<15*e/64
    tol=m*h*h/64
    needed=18/(p*g0**2*tol**2)
    for mode in (cosh,lambda x:1.,cos):
        for gain in (.85,1.0,1.4):
            vals=[avg(lambda t:gain*mode(s0+i*h+t),0,w) for i in range(9)]
            assert m<min(vals) and max(vals)<Mmax
            for y in vals:
                for r in (-1,1):
                    measured=sin(g0*y)+r*g0*tol/sqrt(2)
                    assert abs(asin(max(0,min(measured,1/sqrt(2))))/g0-y)<tol
            for j in (1,2,3):
                for i in range(j,9-j):
                    assert abs((vals[i-j]+vals[i+j])/(2*vals[i])-mode(h*j))<3e-15
            for i in range(1,8):
                l,t,r=vals[i-1:i+2]
                lo=(l+r-2*tol)/(2*(t+tol))
                hi=(l+r+2*tol)/(2*(t-tol))
                if mode==cosh: assert lo>1+h*h/4
                elif mode==cos: assert hi<1-h*h/4
                else: assert lo>1-h*h/4 and hi<1+h*h/4
    print('For epsilon=1/%d, 1 percent union bound uses around %.3g qubits per address.'%(1/e,needed))
print('27 synthetic detector settings. Algebra and floating-point expectations only, no simulated qubit inventory.')

from math import ceil
for i in range(3,13):
    e=2.**(-i)
    h=e/160
    n=ceil(1/(h*h))
    assert n==(160*2**i)**2
    if i==3: assert n*40000==65536000000
    for mode,sgn in [(cosh,1),(lambda s:1.,0),(cos,-1)]:
        for gain in (.85,1.,1.4):
            start=11*e/64
            ys=[avg(lambda t:gain*mode(start+j*h+t),0,h) for j in (3,4,5)]
            # Direct subtraction loses precision as h decreases.
            phase=n*g0*((ys[0]+ys[2])/2-ys[1])
            if sgn:
                stable=n*g0*ys[1]*(2*np.sinh(h/2)**2 if sgn>0 else -2*sin(h/2)**2)
                assert abs(phase-stable)<1e-3
                assert .1<sgn*sin(stable)<1
            else: assert abs(phase)<1e-3
    assert 2*np.sinh(37.5*h/2)**2 < 774*h*h
print('90 coherent contrast settings tested. First example count for a one-percent decision bound: 65536000000.')
