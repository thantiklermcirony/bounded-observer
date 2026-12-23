"""Standalone R63 checks. Exact fractions for margins, floating point for illustrations."""
import cmath
from fractions import Fraction as F
from math import sqrt, atan, pi, cos, sin, tan, log, log1p, expm1

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

d = F(1, 10**6)
assert 1-36*d > F(99,100)
assert F(1,32)+58*d < F(32,1000)
assert F(1,32)+36*F(100,99)*F(1,65536) < F(1,30)
assert F(100,99)**2*(F(1,32)+F(32,1000)) < F(66,1000)
assert (36+243)*F(100,99)+162*F(66,1000) < 300
assert F(1,64)-300*F(1,65536) > 0
assert F(35,36)*(1-F(3,62)) > F(9,10)
print("Exact compactness, density and derivative margins passed.")

a,b = pi/2,pi
for _ in range(80):
    x = (a+b)/2
    if tan(x/2)<x:
        a=x
    else:
        b=x
star = (a+b)/2
gain = (1-cos(star))/star
assert abs(star*sin(star) - (1-cos(star))) < 2e-15
for j in range(20001):
    x = 50*j/20000
    assert 1-cos(x) <= gain*x+1e-15
print("Angle %.12f, gain %.12f" % (star,gain))


def simpson(func,l,r,n=256):
    step=(r-l)/n
    return step/3*(func(l)+func(r)+sum((2+2*(j%2))*func(l+j*step) for j in range(1,n)))


def trial(s,d):
    # x in [1,9], baseline mass slope l, fixed exterior.
    l=s/64
    v=1-2*l
    def N(x):
        return sqrt(1-16*l/9)*sqrt(9/x)*((v*x+2*l)/(9*v+2*l))**(1/(2*v))
    # Check the baseline independently of the lapse *changes* below.
    # Integrate equation (2) from each test radius to the exterior boundary.
    def log_slope(x):
        mu=l*(x-1)
        return mu/(x*(x-2*mu))
    assert N(9)==sqrt(1-16*l/9)
    for x in (1,1.5,2,3.5,5,5.5,6,7.5):
        assert abs(log(N(9)/N(x))-simpson(log_slope,x,9,4096))<3e-12
    def w(x):
        return 1/sqrt(1-2*l*(x-1)/x)
    avg=[]
    for j in (1,5):
        m=simpson(w,j,j+1)
        n=simpson(lambda x:N(x)*w(x),j,j+1)/m
        assert m>=1 and .9<n<=1
        assert abs(n-simpson(lambda x:N(x)*w(x),j,j+1,512)/m)<1e-10
        avg.append(n)
    shifts=[log1p(d/avg[0]),log1p(-d/avg[1]),0]
    assert abs(avg[0]*expm1(shifts[0])/d-1)<2e-15
    assert abs(avg[1]*expm1(shifts[1])/d+1)<2e-15

    def screen(x,left,i):
        t=(x-left)/3
        step=shifts[i+1]-shifts[i]
        du=step*2*t*(1-t)
        ddu=step*(2-4*t)/3
        d0=x/(v*x+2*l)
        d1=d0+2*x*du
        d0prime=2*l/(v*x+2*l)**2
        d1prime=d0prime+2*du+2*x*ddu
        mu=l*(x-1)+x*x*du/(d0*d1)
        deriv=l+(2*x*du+x*x*ddu)/(d0*d1)-x*x*du*(d0prime/d0+d1prime/d1)/(d0*d1)
        return mu,deriv

    for i,left in enumerate((2,6)):
        for j in range(601):
            x=left+j/200
            mu,deriv=screen(x,left,i)
            assert 0<2*mu/x<s/30 and deriv>0 and abs(deriv-l)<300*d
        # Reconstruct the change of log lapse by integrating the two mass profiles.
        def delta(x):
            m=screen(x,left,i)[0]
            m0=l*(x-1)
            return (m-m0)/((x-2*m)*(x-2*m0))
        assert abs(simpson(delta,left,left+3)-(shifts[i+1]-shifts[i]))<1e-10*d
    print("s=%.8g  delta=%.8g  mean lapses %.9f, %.9f" % (s,d,*avg))


trial(1,1e-6)
trial(1/256**2,1/256**4)
trial(1/512**2,1/512**4)
print("Baseline lapse matched the exterior and the integrated log slope at eight radii per trial.")

print("success | occupation | mean action*delta/hbar | cap action*delta/hbar")
for P in (.55,.75,.90,.99,1):
    c=2*sqrt(P*(1-P))
    p=(1-c)/(1-cos(star))
    z=1-p+p/2*(cmath.exp(1j*star)+cmath.exp(-1j*star))
    assert abs(z-c)<1e-15
    assert abs((1+sqrt(1-abs(z)**2))/2-P)<2e-15
    assert abs(p*star-(1-c)/gain)<1e-15
    cap=atan((2*P-1)/c) if c else pi/2
    assert abs((1+sin(cap))/2-P)<2e-15
    print("%.2f %13.9f %24.9f %24.9f" % (P,p,p*star,cap))
print("Driven same-qubit perfect read: regularization, integrated dimensionless action")
for nu in (.1, .01, .001):
    def cost(theta):
        v=tan(theta+nu)
        return 2*(cos(theta)**2*v+sin(theta)**2/v)
    exact=1+2*sin(nu)**2*log(tan(pi/4+nu)/tan(nu))
    assert abs(simpson(cost,0,pi/4,8192)-exact)<1e-10
    print("%6.3f %.10f" % (nu,exact))
print("Perfect read, T=30 R, units G=hbar=1. R is one ninth the lab radius.")
for eps in (1/256,1/512,1/1024):
    vals=[]
    for s in (1,eps**2):
        R=sqrt(128/(30*s*eps**4*gain))
        T=30*R
        energy=s*R/128
        assert abs(energy*T*eps**4*gain-1)<1e-14
        vals.append(R)
    print("epsilon 1/%.0f: fixed %.6e; weak %.6e" % (1/eps,*vals))
print("Static mean source and clock model only. No wave-map load or final read electronics.")
