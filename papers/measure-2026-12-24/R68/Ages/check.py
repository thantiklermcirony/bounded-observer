"""A free-flight test and the distinct energy-resolved collision at a single event."""
from flint import arb as A, ctx
import numpy as np
from scipy.integrate import solve_ivp, quad
from math import sin,cos,sqrt,hypot,pi
ctx.prec=224
P=A(2**34)
def age(a):
    return 2*a/(4*a*a+1).sqrt()-a/(a*a+1).sqrt()
a=A(1).union(A("1.01"))
# Uniform bound by interval arithmetic, without taking a correlated ratio.
d=age(a)
phi=A("0.85").union(A(1))*10*d
assert phi>1 and phi<3
pr=(phi/2).sin()**2
assert pr>A("0.4") and pr<A("0.8")
print("Coarse phase strictly between 1 and 3. P(minus) strictly between 0.4 and 0.8.")
# Exact energy split in units 1/L. Rationalize differences to avoid cancellation.
def gap(m,r):
    return 20*m/(((m+5)**2+r*r).sqrt()+((m-5)**2+r*r).sqrt())
r=P/a
split=gap(2*P,r)-gap(P,r)
assert split>A('1.6') and split<2
print("COM energy split times L",split.str(7))
w=A(1024)
assert 1-(A.pi()*2/w)**2/2>A('0.99998')
print("Matched common phase across the energy envelopes, visibility >0.99998.")
# Independent evolution using the compact variables of Return.
delta=(sqrt(2)+sqrt(5))/2**14
e0=sqrt(2)+sqrt(5)
def ode(x,y):
    z,S,t,T,TA,TB=y
    u=1-x
    ai=u**2*np.exp(-2*z/3)
    f,g=hypot(1,ai),hypot(2,ai)
    W=sqrt(3*(f+g)/e0+S*S*u**6)
    scale=6/(sqrt(delta)*u**4*W)
    return (6*S*u*u/W,6*np.exp(-4*z/3)*(1/f+1/g)/e0/W,
            scale,scale*(2/g-1/f),scale/f,scale*2/g)
def contact(x,y): return y[1]*e0-sqrt(delta)
contact.terminal=True
o=solve_ivp(ode,(0,.1),np.zeros(6),events=contact,method="DOP853",rtol=1e-13,atol=1e-15)
assert o.status==1
z,S,t,D,ta,tb=o.y[:,-1]
assert abs(D-tb+ta)<1e-13 and abs(t-.871569300010)<1e-11
p=sin(5*D)**2
print("Compact integration T/L %.12f, delay/L %.12f, P(minus) %.10f"%(t,D,p))
# SWAP between a logical excitation qubit and a local, degenerate pointer.
plus=np.array([1.,1.])/sqrt(2)
minus=np.array([1.,-1.])/sqrt(2)
sw=np.eye(4)[[0,2,1,3]]
assert np.allclose(sw@sw.T,np.eye(4))
for a,b in [(ta,tb),(0.,0.),(ta+2,tb+2)]:
    code=plus*np.exp(-10j*np.array([a,b]))
    out=sw@np.kron(code,plus)
    assert np.linalg.norm(out-np.kron(plus,code))<1e-13
    assert abs(abs(np.vdot(np.kron(plus,minus),out))**2-sin(5*(a-b))**2)<1e-13
# Exact overlap for first Dirichlet sine, and an independent quadrature.
for shift in [0.,1.85,2.,512.,1024.,2048.]:
    w=1024.
    t=min(1.,shift/w)
    exact=(1-t)*cos(pi*t)+sin(pi*t)/pi
    val=0 if shift>=w else quad(lambda x:2/w*sin(pi*x/w)*sin(pi*(x-shift)/w),shift,w)[0]
    assert abs(val-exact)<1e-13
    assert 1-(pi*t)**2/2<=exact+1e-14
print("Common age shifts, logical swap and six energy overlaps passed.")
