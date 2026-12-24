"""Backgrounds, phase tests and endpoint readers, all synthetic. Python standard library."""
from fractions import Fraction as F
from math import cos, log, isqrt, sin, sqrt, pi, fsum
from cmath import exp
from random import Random
rng=Random(122)

def radical(k,n,round_up):
    # Root arguments multiplied by n^6. Return a one-sided bound
    # on the product of three pair sums, in units of n^9.
    a,b,c=(isqrt(k**6 + 8*j*n**6 + (28-14*j)*k*k*n**4 + 6*j*k**3*n**3)
           +round_up for j in range(3))
    return (a+b)*(b+c)*(a+c)

def certificate(n):
    L=H=0
    S=10**15
    scale=6*S*n**3
    for k in range(n,2*n):
        dl=2*(k-n)*(2*n-k-1)*(3*k+2*n)
        dh=2*(k+1-n)*(2*n-k)*(3*k+3+2*n)
        L+=scale*dl**2//((k+1)*radical(k+1,n,1))
        H+=scale*dh**2//(k*radical(k,n,0))+1
    return F(602*L,S),F(602*H,S)

# Machin's formula and alternating remainders.
def series(q,n):
    return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
pi_lo=16*series(5,16)-4*series(239,7)
pi_hi=16*series(5,17)-4*series(239,6)
lo,hi=certificate(16384)
error=max(abs(pi_hi-lo),abs(hi-pi_lo))
assert error<F(4,1000)
pr=F(1,2)+error/4
assert pr<F(501,1000) and F(501,1000)**20<F(1,10**6)
print('Certified angular interval',lo,hi)
print('Worst affine probability below 0.501. Twenty-pass bound below 1e-6.')

def roots(a):
    return [sqrt(a**6+8*j+(28-14*j)*a*a+6*j*a**3) for j in range(3)]
for a in (1,2):assert len(set(roots(a)))==1
n=8192
psi=[0.0]*3
for k in range(n):
    a=1+(k+0.5)/n
    for j,X in enumerate(roots(a)):psi[j]+=3*602*X/(a*n)
angle=2*psi[1]-psi[0]-psi[2]
assert lo<angle<hi
# Undo the constant and linear terms of the predicted phases only.
target=(.5,sqrt(.5),.5*exp(1j*angle))
def affine(t):
    return abs(.5*target[0].conjugate()+sqrt(.5)*target[1].conjugate()*exp(1j*t)
               +.5*target[2].conjugate()*exp(2j*t))**2
peak=max(affine(2*pi*i/8192) for i in range(8192))
assert abs(peak-(1+abs(cos(angle/2)))/2)<2e-7 and peak < pr
print('Midpoint phase %.8f, affine grid peak %.8f'%(angle,peak))

# Short-interval extremal profiles with C=S=1.
def normalized_price(x,e):
    a=1+e*x
    t=1+e
    k=1/(2*(t*t+t+1))
    q=k*x*(x-1)*((t+1)*a+t)
    r,s,v=[sqrt(k*(j*t*t+(2-j)*(t*t+t+1)*a*a+j*(t+1)*a**3))
           for j in (0,1,2)]
    return 160*6*q*q/(a*(r+s)*(s+v)*(v+r))
for span in (1,.1,.01,.001,.00001):
    value=fsum(normalized_price((i+.5)/4096,span) for i in range(4096))/4096
    assert 0<value<1
    print('Scale factor interval %.5f, fraction of bound %.7f'%(span,value))
assert value>.9999

# Piecewise-linear positive histories with slopes in [-1/3,2/3].
def cube(y,z,d):
    return d*(y*y+y*z+z*z)/3
for _ in range(250):
    y0=F(rng.randrange(1,31),10)
    L,cost,y=0,0,y0
    for _ in range(10):
        slope=F(rng.randrange(-10,21),30)
        d=min(y,F(rng.randrange(1,20),10))
        z=y+slope*d
        cost+=cube(y,z,d)
        y=z
        L+=d
    cost+=y**3
    L+=3*y
    x=L/3-y0
    peak=y0+2*x/3
    upper=(3*peak**3-y0**3)/2
    assert y0**3<=cost<=upper<=(L/3)**3
    assert cube(y0,peak,x)+cube(peak,F(0),L-x)==upper
    eps=y0/100
    assert y0**3+eps**2*(L-3*y0)<=upper
print('250 exact causal histories, endpoint envelopes and extremal costs passed.')

# Canonical scalar with two gravitating components. x is the scalar coordinate.
def ell(x,B):
    return B*sin(x)/sqrt(x)
def deriv(x,y,B):
    r,d,l,_,_=y
    mu=1-B*(cos(x)-sin(x)/(2*x))/(2*sqrt(x))
    b=d+4*l/3
    e=r*r+b/2
    return ((3-r*r)*(mu-r)/r+b/2-(d+l)*mu/r,
            d*(2*e-3)/r,l*(2*e-4)/r,(e-1)/r,((r-1)**2+b/2)/r)
def test(B,r0):
    step=2*pi/64
    x0=100000.
    def advance(y,v,h):
        return tuple(a+h*b for a,b in zip(y,v))
    y=(r0,.05,.05,0.,0.)
    def constant(x,y):
        r,d,l,logh,J=y
        return logh+ell(x,B)-log(3-r*r-d-l)+J
    start=constant(x0,y)
    for i in range(132*64):
        x=x0+step*i
        if i==4*64:
            startJ=y[4]
            base=x
        a=deriv(x,y,B)
        b=deriv(x+step/2,advance(y,a,step/2),B)
        c=deriv(x+step/2,advance(y,b,step/2),B)
        d=deriv(x+step,advance(y,c,step),B)
        y=advance(y,[a0+2*b0+2*c0+d0 for a0,b0,c0,d0 in zip(a,b,c,d)],step/6)
        assert .9<=y[0]<=1.1 and 0<=y[1]+y[2]<.1
    x=x0+132*64*step
    assert abs(constant(x,y)-start)<2e-6
    est=(y[4]-startJ)/log(x/base)
    assert abs(est-B*B/10)<.0002,(B,est)
    return est
for B in (0,sqrt(5),4):
    estimates=[test(B,r) for r in (.9,1.1)]
    print('Predicted exponent %.5f, two integrated slopes %.5f %.5f'%(B*B/10,*estimates))
print('The integrations check finite examples. Infinite limits use the written analysis.')
