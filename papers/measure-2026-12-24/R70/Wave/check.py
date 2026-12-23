"""Curvature from the metric itself. Separate Fourier checks of the causal record."""
import sympy as sp
import numpy as np
from scipy.special import jv,yv
from flint import arb as A, ctx
ctx.prec=192
t,x,y,z=coords=sp.symbols("t x y z",real=True,positive=True)
s=sp.Function("s",real=True)(t,x)
F=sp.Function("F")(t,x)
r=sp.Symbol("r",positive=True)
g=sp.diag(-sp.exp(2*s),sp.exp(2*s),t,t)
gi=g.inv()
d=sp.diff
R=range(4)
def connection(i,j,k):
    return sum(gi[i,l]*(d(g[k,l],coords[j])+d(g[j,l],coords[k])-d(g[j,k],coords[l]))/2 for l in R).simplify()
C={(i,j,k):connection(i,j,k) for i in R for j in R for k in R}
def ric(i,j):
    return sum(d(C[k,i,j],coords[k])-d(C[k,i,k],coords[j])+
        sum(C[k,i,j]*C[l,k,l]-C[l,i,k]*C[k,j,l] for l in R) for k in R).simplify()
def box(f):
    return sp.simplify(sum(d(sp.sqrt(-g.det())*gi[i,j]*d(f,coords[j]),coords[i]) for i in R for j in R))
assert box(sp.log(t))==0
assert (box(F)-t*(d(F,x,2)-d(F,t,2))-(-d(F,t))).simplify()==0
wave=d(F,x,2)-d(F,t)/t
st=1/(4*t)+r*r*t*(d(F,t)**2+d(F,x)**2)/2
sx=r*r*t*d(F,x)*d(F,t)
assert (d(st,x)-d(sx,t)).subs(d(F,t,2),wave).simplify()==0
rules={d(s,t,2):d(st,t),d(s,x,2):d(sx,x),d(s,x):sx,d(s,t):st}
for i in R:
    for j in R:
        target=d(sp.log(t),coords[i])*d(sp.log(t),coords[j])+r*r*d(F,coords[i])*d(F,coords[j])
        assert (ric(i,j).xreplace(rules)-target).subs(d(F,t,2),wave).simplify()==0
print("Symbolic 4D metric: all 16 Ricci components, both scalar equations and constraint compatibility passed.")
# Exact profile integrals from even powers of cosine.
def avg(n):
    return sp.binomial(2*n,n)/4**n
scale=64*sp.pi/5
assert sp.simplify(scale*avg(3)/2-2*sp.pi)==0
assert sp.simplify(36*(avg(5)-avg(6))/2-sp.Rational(189,512))==0
pi=A.pi()
D2=(64*pi/5)**2*189/512
bound=pi*(D2/2).sqrt()
print("Arb 192 bits. Mean 2 pi. Mean square gradient",D2.str(13),"C",bound.str(12))
for p in (12,16,20,24):
    err=bound**2/(64*2**p)
    print("t>=2^%d: wrong <= %s"%(p,err.str(11)))
assert bound**2/(64*65536)<A('0.00071')
# The phases are computed with Bessel functions. A finite cutoff is not causal.
# Fourier expansion of the half-period cosine-sixth profile.
def integral(m):
    return np.sinc(m/2)/2
def coeff(n):
    v=10*integral(n)
    for j,c in [(2,15),(4,6),(6,1)]:
        v+=c*.5*(integral(n+j)+integral(n-j))
    return 64*np.pi/5/32*v*(-1.)**n
def modes(n,u):
    m=np.pi*n/2
    a,b=-m*yv(1,n),m*jv(1,n)
    return a*jv(0,n*u)+b*yv(0,n*u),-n*(a*jv(1,n*u)+b*yv(1,n*u))
n=np.arange(1,513,dtype=float)
f=coeff(n)
assert abs(2*sum(n*n*f*f)-float(D2))<1e-9
F0,V0=modes(n,1)
assert max(abs(F0-1))<1e-10 and max(abs(V0))<1e-9
print("512 Fourier modes. Central angle in turns and probability of the intended sign.")
for u in (1.,1.5,2.5,2.8,3.5,4.,7.,16.,64.,256.,65536.):
    F1,V1=modes(n,u)
    mean=2*np.pi+2*np.dot(f,F1)
    if u<1+np.pi/2: assert abs(mean)<1e-10
    assert abs(mean-2*np.pi)<=float(bound)/np.sqrt(u)
    prob=(1+np.sin(mean/4))/2
    assert 1-prob<=float(bound)**2/(64*u)
    print("t=%8.1f  % .8f   %.9f"%(u,mean/(2*np.pi),prob))
# Inhomogeneous metric sample. Both signs have identical stress.
xx=np.linspace(-np.pi,np.pi,1024,endpoint=False)
nu=n[:180]
phase=nu[:,None]*xx
for u in (1.1,3.2,11.,101.):
    f1,v1=modes(nu,u)
    ut=(2*f[:180]*v1)@np.cos(phase)
    ux=(-2*nu*f[:180]*f1)@np.sin(phase)
    for sig in (-1,1):
        st=1/(4*u)+u*((sig*ut)**2+(sig*ux)**2)/(2*4096**2)
        sx=u*(sig*ut)*(sig*ux)/4096**2
        assert np.min(st)>=1/(4*u)-1e-12
        assert abs(sx.mean())<1e-13
        if sig<0:ref=st,sx
        else: assert np.array_equal(st,ref[0]) and np.array_equal(sx,ref[1])
print("Opposite signs, four sample slices. Same stress and periodic longitudinal constraint.")
