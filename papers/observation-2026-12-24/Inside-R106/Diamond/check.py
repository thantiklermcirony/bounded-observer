"""Scale, projection, Gaussian, and periodic checks for the diamond result."""
import sympy as s
import numpy as np
import math as m
x=s.Symbol("x", real=True)
p=s.pi
# Unit radius, unit difference. G via r=sin(x)
G=s.simplify(4*p*s.integrate(s.sin(x)**2*s.cos(x)**2,(x,0,p/2)))
assert G==p**2/4
C=9*G/8
assert s.Rational(3,4)**2*4*G/2==C
assert (3*G)**2/(4*2*G)==C
assert s.simplify(4*C*(2/G))==9
assert s.diff(x*x-s.Rational(1,2),x)==2*x
print('Unit ball G, least number, optimal Fisher information:',G,C,4*C)
eta=(8/x**3-1)/7
Er=s.integrate(x**4*s.diff(eta,x)**2,(x,1,2))
Ar=s.Rational(1,5)+s.integrate(x**4*eta**2,(x,1,2))
assert 2*(1+s.integrate(x*x*(eta**2+2*(eta+x*s.diff(eta,x)/2)**2),(x,1,2)))==Er
assert Er==s.Rational(24,7) and Ar==s.Rational(24,49)
B=p*s.sqrt(Er*Ar)
print('Torus coefficients for a^4 delta^2: [%.9f, %.9f]'%(C,B))
assert float(C)<float(B)
# Polynomial energy endpoint. Hilbert integral by exact antisymmetrization.
u,v=s.symbols("u v")
f=lambda t:p/2*(1-t*t)**2
d1=lambda t:s.diff(f(t),t)
d2=lambda t:s.diff(f(t),t,2)
poly=s.cancel((d1(u)*d2(v)-d1(v)*d2(u))/(u-v))
Q=s.integrate(poly/(2*p),(u,-1,1),(v,-1,1))
var=Q/(2*p)
norm=s.integrate(4*p*x*x*(1-x*x),(x,0,1))
energy=s.integrate(4*p*x*x*(2*x)**2,(x,0,1))/norm**2
assert var==s.Rational(8,3) and energy==45/(4*p)
assert (3*norm)**2/(4*var*C)==s.Rational(64,75)
assert var/norm**2==75/(8*p**2)
print('Finite field energy endpoint: variance',var,'energy',energy,'Fisher ratio 64/75')
# Independent real Hilbert space simulation with nonorthogonal accessible vectors
rng=np.random.default_rng(106)
for r in range(1,33):
    A=rng.normal(size=(r,64))
    z=rng.normal(size=64)
    w=np.linalg.solve(A@A.T,A@z)
    v=A.T@w
    assert np.linalg.norm(A@(z-v))<1e-11
    assert np.linalg.norm(v)<=np.linalg.norm(z)+1e-12
    assert abs((v@z)**2/(v@v)-v@v)<1e-11
    assert np.max((A@z)**2/np.sum(A*A,axis=1))<=v@v+1e-11
print('32 nonorthogonal projection tests')
# Direct probability integrals for normal laws of means +/-sqrt(C), unit variance
y=np.linspace(-15,15,60001)
for value in (.0001,.025,.5,1,4,9,16):
    v=m.sqrt(value)
    f=lambda z:np.exp(-.5*(y-z)**2)/m.sqrt(2*m.pi)
    h,j=f(v),f(-v)
    F=np.trapezoid(np.sqrt(h*j),y)
    acc=np.trapezoid(np.maximum(h,j),y)/2
    assert abs(F-m.exp(-value/2))<1e-13
    exact=.5*(1+m.erf(v/m.sqrt(2)))
    top=.5*(1+m.sqrt(-m.expm1(-value)))
    assert abs(acc-exact)<1e-8 and exact<=top
    print('C %.4f, root overlap %.7f, threshold %.7f, upper %.7f'%(value,F,exact,top))
print('Q=q^(1/3), opposite fluxes, diamond diameter 1/Q')
assert float(B/6)<.68
for j in (12,24,36,120):
    q=2**j
    a=.5/q**(1/3)
    d=m.sqrt(2*q**(1/3)/3)
    cap=float(B)*a**4*(2*d)**2
    assert abs(cap*q-float(B/6))<1e-13
    advantage=.5*m.sqrt(-m.expm1(-cap))
    if j==36:assert advantage<.0000016
    print('q=2^%d, success advantage upper %.9g (rounded)'%(j,advantage))
print('PASS')
