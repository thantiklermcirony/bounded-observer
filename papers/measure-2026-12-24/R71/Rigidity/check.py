"""Conditional curvature test. Exact interior weight, uniform state costs and examples."""
import sympy as sp
from flint import arb as A,ctx
import numpy as np
from scipy.integrate import solve_ivp
ctx.prec=192
u=sp.symbols("u",positive=True)
R=sp.Rational(13,10)
b=R/2
p=16*(u/R)**4*(1-(u/R)**2)**2
w=sp.integrate(p*(u**2-b**2),(u,b,R))
g=sp.factor(w*b*b/(8*6**3))
assert g==sp.Rational(809047447,17031168000000)
print("Exact lower coefficient of the radius-weighted mean curvature gap",g)
coef=A(int(g.p))/int(g.q)
e=A(2)/10**6/coef
assert e<A(".0422")
print("At 2 millionths response discrepancy, mean gap at most",e.str(12))
# Verify the uniform estimates for general even K in [-2,0], |K'| <= -K.
one=A(1)
assert 2*A(2).sqrt()+1<4
eta=one/2**79
M=2**104
V=M*2**24
N=2**14
m=2**11
assert 8*(m-1)<N
G=A.pi()*800*(N-1)
assert G<42000000
assert 2+6*4*(one+eta)+2*(one+eta)<32
assert 33*G*(1+eta)*A(2).sqrt()<2100000000
assert 22*A(2).sqrt()+6*66/A(2).sqrt()<400
assert (1/A(M).sqrt()*A.pi())**2<one/10**10
err=(6/A(M).sqrt()+(400*eta+2100000000*one/M)/8)*A(4).exp()
amp=G/4*(34*(1+eta)*err+eta)
assert (A.pi()*800/10**6).sin()>A(".0025")
tail=A(N).sqrt()/(m*A(".0025"))**8
failure=(tail+amp)**2
assert failure<A("9e-8")
print("14 pairs. Sum of couplings",G.str(10),"state amplitude error",amp.str(10))
print("Fourier tail amplitude",tail.str(10),"uniform failure bound",failure.str(10))
# Independent nonconstant curvature diagnostics in radial distance.
def test(k):
    def ode(u,Y):
        S,D,s,r,J=Y
        z=(u/1.3)**2
        F=8*z*z*(1-z)**2-16*(4*z)**2*max(0,1-4*z)**2
        return (D,-k(u)*S,r,np.exp(2*s)*S*D*r**3,F*r)
    a=solve_ivp(ode,(0,1.3),[0.,1.,0.,1/6,0.],rtol=1e-13,atol=1.e-15,max_step=.001,method="DOP853")
    assert a.success
    return a.y[-1,-1]
base=test(lambda u:-1.)
assert abs(base*1e6-683.842470)<.0001
for h in [-.3,-.03,.03,.3]:
    k=lambda u:-1+h*(1+np.cos(u))/2
    C=test(k)
    x=.65
    mean=abs(h)*(.5+(x*np.sin(x)+np.cos(x)-1)/x**2)
    assert (C-base)*h<0 and abs(C-base)>float(g)*mean
    print("Warp %+.2f mean gap %.5f, observed millionths %.4f, lower bound %.4f"%
          (h,mean,1e6*abs(C-base),1e6*float(g)*mean))
# An exact sign-changing family with a root by continuity. Numeric brackets illustrate it.
def shifted(c):
    return test(lambda u:-1+.25*(np.cos(2*u)-c))-base
l,h=-1.,1.
assert shifted(l)<0<shifted(h)
for i in range(15):
    x=(l+h)/2
    if shifted(x)<0:l=x
    else:h=x
print("Crossing family. Estimated offset for a zero difference %.5f"%((l+h)/2))
