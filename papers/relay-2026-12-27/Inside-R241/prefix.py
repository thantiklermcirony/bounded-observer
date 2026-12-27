"""Exact time-domain integrations plus independent quadrature checks."""
from fractions import Fraction as F
import numpy as np
from math import pi
def pulse(t,L,cut=False):
    if cut and t>0:return F(0)
    return max(F(0),1-abs(t)/L)
def integrate(f,breaks):
    b=sorted(set(breaks))
    return sum((v-u)*(f(u+(v-u)/4)+f(u+(v-u)*3/4))*F(2,3)
        -(v-u)*f((u+v)/2)*F(1,3) for u,v in zip(b,b[1:]))
# Quadratic exact quadrature by sampling interior points, ignoring endpoint jumps.
def exact(L,d,w,advance):
    breaks=[i*L+j*d for i in [-1,0,1] for j in [-1,0,1]]
    x=lambda t:pulse(t,L,True)
    h=lambda t:pulse(t,L)
    forward=lambda y,t:(y(t+d)+y(t-d))/2 if advance else (1-w)*y(t)+w*y(t-d)
    loss=lambda t:((x(t+d)-x(t-d))/2)**2 if advance else w*(1-w)*(x(t)-x(t-d))**2
    q=integrate(loss,breaks)
    corr=integrate(lambda t:2*x(t)*(h(t)-forward(h,t)),breaks)
    cost=integrate(lambda t:(x(t)-forward(x,t))**2,breaks)
    future=integrate(lambda t:2*x(t)*(forward(h,t)-forward(x,t)),breaks)
    assert q+cost==corr+future
    if advance:
        assert future>0 and corr==d*d/L-d**3/(2*L**2)
    else:
        assert future==0 and q==(1-w)*corr and corr==w*(d-d**3/(3*L**2))
    return float(corr)
N=0
for d in map(F,['1','2/5','9/7']):
    for m in [1,2,3,5,8,12,20,50,100]:
        for w in map(F,['1/3','1/2','1/8','9/10']):
            for advance in (False,True):
                r=exact(m*d,d,w,advance)
                N+=1
                if not advance:
                    low=2*float(w*(1-w))*max(0,1-4/(pi*m))**2*4*float(d)/(3*pi*pi)
                    assert low<=r
print(N,'exact prefix integrations with full loss accounting.')
k0,k1=pi/4,3*pi/4
bound=.5/pi*(1-2/(20*k0))**2*(1/k0-1/k1)
r=exact(F(20),F(1),F('1/2'),True)
print('Advanced control. Measured %.8f, required >= %.8f in delay units.'%(r,bound))
assert r<.05<.1<bound
r=exact(F(20),F(1),F('1/2'),False)
print('Causal control. Measured %.8f, asymptotic 0.5.'%r)
# Full line unitary one-pole mixer. f=1-w+w*(1+i*k)/(1-i*k).
# Integral over positive k by substitution k=tan(u), with smooth endpoints.
k=np.tan((np.arange(4096)+.5)*pi/8192)
for w in [.125,.25,.5,.9]:
    f=1-w+w*(1+1j*k)/(1-1j*k)
    A=np.sqrt(w*(1-w))*(1-(1+1j*k)/(1-1j*k))
    assert max(abs(abs(f)**2+abs(A)**2-1))<1e-14
    slope=np.mean((1-f.real)*(1+k*k)/k**2)
    floor=.5*np.mean(abs(A)**2*(1+k*k)/k**2)
    assert abs(slope-2*w)<1e-10 and abs(floor-2*w*(1-w))<1e-10
print('Full-line forward and exchange sum-rule checks passed for four unitary mixers.')
