"""Two independent waves in a four-dimensional solution. Compare passive and active measurements."""
import sympy as sp
import numpy as np
from scipy.special import jv,yv
from flint import arb as A, ctx
ctx.prec=192
t,x,y,z=coords=sp.symbols("t x y z",real=True,positive=True)
s=sp.Function("s",real=True)(t,x)
F=sp.Function("F")(t,x)
r=sp.Symbol("r",positive=True)
B=sp.Function("B")(t,x)
g=sp.diag(-sp.exp(2*s),sp.exp(2*s),t*sp.exp(2*B),t*sp.exp(-2*B))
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
assert sp.simplify(g.det()+t**2*sp.exp(4*s))==0
assert sp.simplify(box(B)-t*(d(B,x,2)-d(B,t,2))+d(B,t))==0
assert (box(F)-t*(d(F,x,2)-d(F,t,2))-(-d(F,t))).simplify()==0
wave=d(F,x,2)-d(F,t)/t
bt=d(B,x,2)-d(B,t)/t
st=1/(4*t)+t*(d(B,t)**2+d(B,x)**2)+r*r*t*(d(F,t)**2+d(F,x)**2)/2
sx=2*t*d(B,x)*d(B,t)+r*r*t*d(F,x)*d(F,t)
assert (d(st,x)-d(sx,t)).subs(d(F,t,2),wave).subs(d(B,t,2),bt).simplify()==0
rules={d(s,t,2):d(st,t),d(s,x,2):d(sx,x),d(s,x):sx,d(s,t):st}
for i in R:
    for j in R:
        target=d(sp.log(t),coords[i])*d(sp.log(t),coords[j])+r*r*d(F,coords[i])*d(F,coords[j])
        assert (ric(i,j).xreplace(rules)-target).subs(d(F,t,2),wave).subs(d(B,t,2),bt).simplify()==0

print("Symbolic anisotropic metric: all 16 Ricci components, area, clock, waves and periodic compatibility passed.")
k,l=sp.symbols("k l",real=True)
def clock(m):
    return st.subs(d(F,t),d(F,t)+m/t)
def accel(m):
    return sx.subs(d(F,t),d(F,t)+m/t)
assert (clock(k)+clock(-k)-2*clock(0)-r**2*k**2/t).simplify()==0
assert (accel(k)-accel(-k)-2*k*r**2*d(F,x)).simplify()==0
for q in [st,sx]:
    assert (q.subs({r**2:r**2-2*l**2,B:l*F}).doit()-q.subs(B,0).doit()).simplify()==0
print("Two passive twins and both opposite-sign pilot identities passed.")
ctx.prec=192
pi=A.pi()
a,b=6-pi,6+pi
p=A(3)
r2=A(1)/4096**2
gap=(b/a).log()*p*p*r2/2
print("At T=6, k=3. Dimensionless second difference of log clock rates.")
print("Unpolarized",(2*gap).str(14),"half-strength twin",gap.str(14))
print("Per-run absolute error strictly below",(gap/8).str(12),"separates the two intervals.")
assert gap/8>A("3.8e-8")
# A pilot that also shifts the metric mode restores the exact degeneracy.
for q in [clock(k),accel(k)]:
    pol={d(B,t):l*(d(F,t)+k/t),d(B,x):l*d(F,x)}
    assert (q.subs(r**2,r**2-2*l**2).subs(pol)-q.subs(B,0).doit()).simplify()==0
print("Co-driven polarization defeats the pilot, as predicted.")

# Three separated patches on one initial slice.
from fractions import Fraction as Q
radius,flat,elapsed=Q(9,20),Q(7,20),Q(3,10)
assert elapsed<flat<radius and 2*radius<1 and 1+float(radius)<float(pi/2)
z0=sp.Symbol("z0",real=True)
taper=1-10*z0**3+15*z0**4-6*z0**5
assert taper.subs(z0,0)==1 and taper.subs(z0,1)==0
assert all(d(taper,z0,j).subs(z0,i)==0 for i in range(2) for j in (1,2))
assert sp.simplify(d(taper,z0)+30*z0**2*(1-z0)**2)==0
# Compact local pilots change the energy while the initial pointwise momentum is unchanged.
assert (accel(k)-accel(0)).subs(d(F,x),0).simplify()==0
small=(A(13)/10).log()*p**2*r2
print("One slice. Supports disjoint. Causal margin",flat-elapsed,"and all three patches in quiet arc.")
for v in (small,small/2):
    e=v.exp()
    print("Log second difference",v.str(12),"contrast",((e-1)/(e+1)).str(12))
print("Per-site absolute error strictly below",(small/16).str(12),"separates the two local intervals.")
assert small/16>A("8.79e-9")
# Nontrivial global data. Solve for the compact velocity by Fourier expansion
# and integrate the two longitudinal constraints at the stations.
from scipy.special import jv,yv,roots_legendre
import numpy as np
pi0=np.pi
n=np.arange(1,441.)
nodes,wq=roots_legendre(256)
z0=(nodes+1)/2
g=1-10*z0**3+15*z0**4-6*z0**5
# Cosine amplitudes of the even cutoff g around the origin.
c=(np.sin(n*.35)/n+.05*(np.cos(n[:,None]*(.35+.1*z0))@(g*wq)))*2/pi0
vel=6*np.sin(n)*c
# Base displacement from Wave, centered on the antipode. Nonzero polarization
# can be inserted by splitting the radius as in the two passive twins.
U=lambda v:np.sinc(v/2)/2
coef=4*pi0/5*(-1.)**n*(10*U(n)+sum(c0/2*(U(n+j)+U(n-j)) for j,c0 in [(2,15),(4,6),(6,1)]))
xx=np.array([-1.,0.,1.])[:,None]
u0,wu=roots_legendre(96)
ts=1.15+.15*u0
m=n[:,None]*ts
def propagate(f,vd):
    A0=(-n*yv(1,n)*f-yv(0,n)*vd)*pi0/2
    A1=(n*jv(1,n)*f+jv(0,n)*vd)*pi0/2
    y=A0[:,None]*jv(0,m)+A1[:,None]*yv(0,m)
    yt=-n[:,None]*(A0[:,None]*jv(1,m)+A1[:,None]*yv(1,m))
    return y,yt
y,dy=propagate(coef,0.)
z1,dz=propagate(0.,vel)
ct,st=np.cos(xx*n),np.sin(xx*n)
vt,vx=ct@dy+st@dz,(-n*st)@y+(n*ct)@z1
E0=ts/2*((ct@dy)**2+((-n*st)@y)**2)
E1=ts/2*(vt**2+vx**2)
assert np.max(abs(vt*ts-3*xx))<.0001
for scale0 in (1.,.5):
    vals=.15*((scale0*E1+(1-scale0)*E0)@wu)/4096**2
    diff=vals[0]+vals[2]-2*vals[1]
    calc=scale0*9*np.log(1.3)/4096**2
    assert abs(diff-calc)<1e-13
    print("440 modes. Share %.1f, measured in simulation %.7g, discrepancy below 1e-13."%(scale0,diff))
