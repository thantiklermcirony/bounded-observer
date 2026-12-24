"""Central time weights, two prescribed geometries and a conservative variance bound."""
import sympy as s
import numpy as np
import math as m
p=s.pi
v=s.Symbol('v',real=True)
# Each equal-time radial profile has the same transform as its one-axis projection.
# Match even moments to assert equality of the series coefficients through order 20.
def integral(beta,j):
    x=s.Rational(j+1,2)
    return s.simplify(s.gamma(x)*s.gamma(beta+1)/s.gamma(x+beta+1))
for b in (s.Rational(1,2),s.Integer(1)):
    for j in range(0,21,2):
        spatial=2*p*integral(b,j+2)/(j+1)
        temporal=p*integral(b+1,j)/(b+1)
        assert s.simplify(spatial-temporal)==0
print('Radial vs central temporal moments agree through degree 20 for both profiles')
w=30*v**2*(1-v)**2
assert s.integrate(w,(v,0,1))==1 and s.integrate(v*w,(v,0,1))==s.Rational(1,2)
norms=[s.integrate(s.diff(w,v,j)**2,(v,0,1)) for j in range(3)]
print('Unit polynomial norms squared',*norms)
T=s.Rational(1,10)
f,g,h=[s.sqrt(2*norms[j]/T**(2*j+1)) for j in range(3)]
bound=s.sqrt(s.Rational(6,4))*(g+3*f)*(h+3*g+15*f)/(2*p)
print('Variance ceiling %.6f'%bound)
assert bound<550000
x=(np.arange(2**15)+.5)/(2**15)
weights=30*x**2*(1-x)**2
for t in (.025,.05,.1):
    for name,R in [('expanding',lambda z:(1+4*z)**(1/3)),('turning',lambda z:(1+4*z*z)**(1/6))]:
        a,b=[float(3*np.mean(weights/R(sign*t*x)**2)) for sign in (-1,1)]
        print('T=%.3f %s, earlier %.8f, later %.8f, difference %.8f, contrast %.8f'%(t,name,a,b,a-b,(a-b)/(a+b)))
        assert (a-b>=8*t if name=='expanding' else a==b)
V=550000
for d in (1,m.sqrt(2/3)/64):
    n=m.floor(V*(2.58/(.4*d))**2)+2
    assert m.erfc(2.58/m.sqrt(2))/2<.005
    print('d_floor %.8f, independent trials sufficient %d'%(d,n))
print('PASS')
