"""Matched kinetic measurement. Dimensionless coefficient, hbar=1."""
from flint import arb as A, ctx
from math import pi,sqrt,tanh,tan,cosh,cos,ceil
from fractions import Fraction
import numpy as np
from scipy.integrate import quad
ctx.prec=192
def inc(k,x):
    return x.tan() if k==1 else x.tanh() if k==-1 else x
def area(k,h,t):
    return 2*(inc(k,(1+t)*h)-inc(k,t*h))-inc(k,2*h)
def fmt(x):
    return x.str(11)
print("Three phases. Arb enclosures. Equal positive and negative areas on each half.")
for j in (3,4,5,6,7,8,10):
    h=A(1)/2**j
    Q=ceil(pi*2/3*2**(3*j))
    a=A.pi()/(6*Q*h**3)
    assert 0<a<=A(1)/4 and h<=A(1)/8
    phi=[2*a*Q*area(k,h,A(1)) for k in (-1,0,1)]
    errs=[1-((1+2*(p-k*2*A.pi()/3).cos())/3)**2 for k,p in zip((-1,0,1),phi)]
    assert max(abs(errs[0]),abs(errs[2]))<13*h**4
    print('1/%d Q=%d a=%s losses (-,+)'%(2**j,Q,fmt(a)),fmt(errs[0]),fmt(errs[2]))
# Continuous root bracket for equal and opposite phases, using only dyadic rationals.
h=A(1)/8
def both(t):
    return area(-1,h,t)+area(1,h,t)
lo,hi=A(0),A(1)
assert both(lo)<0<both(hi)
for _ in range(88):
    m=(lo+hi)/2
    if both(m)>0: hi=m
    else:
        assert both(m)<0
        lo=m
assert both(lo)<0<both(hi)
root=lo.union(hi)
gap=area(1,h,root)
assert gap>0 and area(-1,h,root)<0
Q=8192
a=A.pi()/(3*Q*gap)
print("Exact finite design at h=1/8: dyadic bracket",lo.str(30),hi.str(30))
print("Spherical half integral",fmt(gap),"Q",Q,"coupling",fmt(a))
assert 0<a<.25
for k in (-1,0,1):
    assert (2*Q*a*area(k,h,root)-2*k*A.pi()/3).contains(0)
# Finite, rounded settings independent of the branch.
tstar=A(str(round(float(root),9)))
astar=A(str(round(float(a),9)))
print('Nine-place switch and gain',float(tstar),float(astar))
for k in (-1,1):
    e=2*Q*astar*area(k,h,tstar)-2*k*A.pi()/3
    assert abs(e)<A('0.00001')
    print('K=%+d phase mismatch'%k,fmt(e),'loss',fmt(1-((1+2*e.cos())/3)**2))
# Nontrivial propagation of a packet in the reduced quantum constraint.
# Use a discrete quadrature over gravitational momenta, independent of the detector branches.
levels=np.array((-1.,0.,1.))
p=np.linspace(-5*Q,-4*Q,41)
v=np.exp(-((p/Q+4.55)/.22)**2+1j*.23*np.arange(41))
v/=np.linalg.norm(v)
amp=float(astar)
fns=(cosh,lambda u:1.,cos)
h=.125
r=float(tstar)
R=Q//3
for k,f in zip((-1,0,1),fns):
    S=np.array([quad(lambda s:sqrt((1-amp**2/f(s)**2)*(x*x/6-R*R-Q*Q/f(s)**2)),
                 -2*h,2*h,epsabs=1.e-10)[0] for x in p])
    S0=np.array([quad(lambda s:sqrt(x*x/6-R*R-Q*Q/f(s)**2),-2*h,2*h)[0] for x in p])
    assert np.all(S0>S)
    step=h*np.array([0.,r,r+1,2.])
    J=sum(t*quad(lambda s:1/f(s)**2,u,w)[0] for t,u,w in zip((-1,1,-1),step[:-1],step[1:]))
    theta=2*Q*amp*J
    actual=[]
    for left,right in ((-1,-1),(1,-1),(1,1)):
        actual.append(v*np.exp(1j*(S+Q*amp*J*(left+right)))/sqrt(3))
    rho=np.array(actual)@np.array(actual).conj().T
    target=np.exp(1j*levels*k*2*pi/3)/sqrt(3)
    assert abs(np.trace(rho@rho)-1)<1e-12
    assert (target.conj()@rho@target).real>1-1e-10
    print("K=%+d mean common action shift %.5f, purity %.12f"%(k,np.dot(abs(v)**2,S-S0),np.trace(rho@rho).real))
# A symmetric real-valued subcritical phase distribution cannot realize orthogonal outputs.
rng=np.random.default_rng(20261223)
for _ in range(1000):
    w=rng.dirichlet([1.]*12)
    B=rng.uniform(0,2*pi/3)
    phases=rng.uniform(-B,B,12)
    d=max(abs(w@np.exp(1j*phases)),abs(w@np.exp(2j*phases)))
    assert 1+2*cos(B)<=5*d+1.e-13
print("1000 finite spectral tests. Packet quadrature is a numerical check. No observed physical input.")
