"""A finite-band spin/time witness. Rational safety margins and numerical cross-checks."""
from fractions import Fraction as Q
from math import factorial
import mpmath as m
m.mp.dps=38

# Machin identity and alternating bounds.
def atan_interval(x):
    s=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(6))
    return s,s+x**13/13
a,b=atan_interval(Q(1,5));c,d=atan_interval(Q(1,239))
assert Q(314,100)<16*a-4*d<16*b-4*c<Q(22,7)
assert sum(Q(694,1000)**i/factorial(i) for i in range(7))>2
assert (3/(2*Q(22,7)))**2>Q(9,40)
s=Q(9,40)
F=s*(2/(Q(1,4)+s)-1/(1+s))
assert F==Q(711,931)
upper=(4*Q(694,1000)-2*F-1)/Q(314,100)
assert 0<upper<Q(2,25)
chi=1-(Q(22,7)-3)**2/18
assert chi>Q(998,1000) and chi/2-Q(2,25)*Q(5,4)>Q(39,100)
print(f'PASS rational envelope C <= {upper}, spin > 0.998, witness > 0.39')
pi=m.pi
def velocities(u):
    k=m.sinh(u/2)
    return 2*k*k,2*k*k/m.cosh(u/2)
for a,b in zip(velocities(3),velocities(pi)):
    assert 1<b/a<1.25
print('PASS example dispersion calibrations',*(f'{float(b/a):.7f}' for a,b in zip(velocities(3),velocities(pi))))
def bare(u):
    z=u/(2j*pi)
    t=m.gamma(.5+z)*m.gamma(-z)/(m.gamma(.5-z)*m.gamma(z))
    return t*(u+1j*pi)/(u-1j*pi),t
def spin(s,t):
    a,b=(t+s)/2,(t-s)/2
    val=1j*(a.conjugate()*b-b.conjugate()*a)
    assert abs(val-m.im(s/t))<m.mpf('1e-31')
    return m.re(val)
def shift(f,u):
    s,t=f(u)
    v=m.im(m.diff(lambda v:f(v)[0],u)/s+m.diff(lambda v:f(v)[1],u)/t)
    return m.tanh(u/2)*v
def bareValue(u):
    s,t=bare(u)
    dt=m.re(m.digamma(1+1j*u/(2*pi))-m.digamma(.5+1j*u/(2*pi)))/pi
    ds=dt-2*pi/(pi*pi+u*u)
    C=m.tanh(u/2)*(ds+dt)
    return spin(s,t),C
for j in range(17):
    u=3+(pi-3)*j/16
    x,y=bareValue(u)
    assert abs(shift(bare,u)-y)<m.mpf('1e-30')
    assert .998<x<=1+1e-15 and y<.08
def pair(u):
    k=m.sinh(u/2)
    def B(a):return (k-1j*a)/(k+1j*a)
    return B(.3)*B(2)*B(4),B(.9)*B(3)
for j in range(1,75):
    u=m.mpf(j)/15
    assert 2*shift(pair,u)>=abs(spin(*pair(u)))
print('PASS complex spin measurement, gamma differentiation and passive products')

# Smooth enough at the band edges for the first moment. Density in u proportional to sin^4.
def packet(f,vid):
    count=160
    norm=m.mpf(0);x=norm;y=norm
    for j in range(1,count):
        u=3+(pi-3)*j/count
        w=m.sin(pi*j/count)**4
        z,C=f(u)
        x+=w*z
        y+=w*C*velocities(pi)[vid]/velocities(u)[vid]
        norm+=w
    return x/norm,y/norm,(abs(x)/2-y)/norm
for name,fun,idx in [('Bare',bareValue,1),('Example contact',lambda u:(spin(*pair(u)),shift(pair,u)),0)]:
    z,r,G=packet(fun,idx)
    assert G>0.39 if name=='Bare' else G<=0
    print(name,'spin, scaled shift, witness',*(f'{float(o):.8f}' for o in (z,r,G)))
