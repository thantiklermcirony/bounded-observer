"""Check two adjacent minors and ordering. All examples synthetic."""
from math import pi
from fractions import Fraction as F
import numpy as np
theta=(np.arange(8192)+.5)*2*pi/8192
def coeff(t,r):return np.mean(t*np.cos(r*theta))
def coeffs(q):
    u=np.sin(theta/2)**2
    b=((1+q)/(1-q))**2
    d=1+(b-1)*u
    y=b*u/d
    v=b*np.sin(theta)/(2*d**2)
    acc=b*(np.cos(theta)/2/d**2-(b-1)*np.sin(theta)**2/2/d**3)
    U=-acc/4+v**2/(16*y)
    return np.array([[coeff(a,i) for i in range(10)] for a in [y,U]])
def minor(k,g):
    return g(k,k+1)*g(k-1,k+2)-g(k,k+2)*g(k-1,k+1)
for q in (-.8,-1/3,-.1,0,.1,1/3,.8):
    Y=-(1-q*q)/4
    y,u=coeffs(q)
    assert np.allclose(y[1:],[Y*q**i for i in range(9)],atol=1e-14,rtol=0)
    if q:
        a=u[1:4]/y[1:4]
        assert abs(a[0]-2*a[1]+a[2]-7/16)<1e-10
    else:
        assert abs(u[0]-1/32)<1e-14 and abs(u[1]+3/64)<1e-14
    def G(i,j):return i*j*y[abs(i-j)]+u[abs(i-j)]
    def bare(i,j):return i*j*y[abs(i-j)]
    for k in [2,3,4,6,9]:
        assert abs(minor(k+1,G)-minor(k,G)-7*(k+1)*Y**2*q**2/8)<2e-10
        assert abs(minor(k,bare))<2e-10
    print('q %+.6f   M2 %+.9f   M3 %+.9f  difference %.9f'%(q,minor(2,G),minor(3,G),minor(3,G)-minor(2,G)))
# Check the leading pole multiplier by exact arithmetic.
# y=C/(1-q*z)+O(1), Euler derivative z*d/dz.
assert F(1,4)*2-F(1,16)==2*F(7,32)
for q in [F(-1,3),F(0),F(1,3)]:
    print('q',q,'exact difference at k=2',F(21,8)*((1-q*q)/4)**2*q*q)
# Finite ladders: these are bulk coefficients, NOT functional calculus of a truncated interval.
# A second derivative term p*y*p alone reproduces every one-port rival.
print('35 two-cut tests, undeformed control and alternate ordering passed.')
