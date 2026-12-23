"""R71. Independent signs, intervals, characteristic diagnostics and mixed commands."""
from flint import arb as A, ctx
import sympy as sp
from fractions import Fraction as Q
import numpy as np
from scipy.special import jv, yv

# R^x_{t x t} with R^a_{b c d} = d_c Γ^a_{db} - d_d Γ^a_{cb} + ...
t,x,y,z=coords=sp.symbols("t x y z", real=True,positive=True)
s=sp.Function("s")(t,x)
B=sp.Function("B")(t,x)
d=sp.diff
g=sp.diag(-sp.exp(2*s),sp.exp(2*s),t*sp.exp(2*B),t*sp.exp(-2*B))
gi=g.inv()
def C(i,j,k):
    return sum(gi[i,m]*(d(g[m,k],coords[j])+d(g[m,j],coords[k])-d(g[j,k],coords[m]))/2 for m in range(4))
rxtxt=d(C(1,0,0),x)-d(C(1,1,0),t)+sum(C(1,1,m)*C(m,0,0)-C(1,0,m)*C(m,1,0) for m in range(4))
assert sp.simplify(rxtxt-d(s,x,2)+d(s,t,2))==0
u,v,c,e,k0=sp.symbols("u v c e k")
a=k0*u*u+2*c*c
b=k0*u*v+2*c*e
h=k0*v*v+2*e*e
assert sp.expand(a*h-b*b-2*k0*(u*e-v*c)**2)==0
assert sp.expand(h*u*u-2*b*u*v+a*v*v-2*(u*e-v*c)**2)==0
print("Four-dimensional longitudinal tide and Gram inversion identities passed.")

ctx.prec=192
pi=A.pi()
lam=2*((1+pi).sqrt().sqrt()-1)
eta=1-lam
L=(1+pi).log()/2
C0=(1+L+eta)/((1-L)*eta**2)
assert eta>A("0.14686") and L<A("0.71055") and C0<298
print("Arb 192. Worst persistent-line fraction",eta.str(12),"transport factor",L.str(12),"stability coefficient",C0.str(12))
r=A(1)/4096
k=r*r/2
# theta=J_0(t) cos x, B=r Y_0(2t) sin(2x)
t=A(2)
x=pi/6
u=-t.bessel_j(1)*x.cos()
v=-t.bessel_j(0)*x.sin()
c=-2*r*(2*t).bessel_y(1)*(2*x).sin()
e=2*r*(2*t).bessel_y(0)*(2*x).cos()
st=1/(4*t)+t*(k*(u*u+v*v)/2+c*c+e*e)
sx=t*(k*u*v+2*c*e)
tide=-1/(4*t*t)+k*(v*v-u*u)/2+e*e-c*c
tr=2*(st-1/(4*t))/t
dif=2*tide+1/(2*t*t)
a=(tr-dif)/2
b=sx/t
h=(tr+dif)/2
q=h*u*u-2*b*u*v+a*v*v
new=(a*h-b*b)/q
assert q>0 and abs(new-k)<A("1e-48")
print("Mixed Bessel event. Denominator",q.str(12),"recovered squared radius",new.str(12))
# Alternative normalization matching first longitudinal derivatives exactly at that event.
k2=k/2
bp=((tr+2*b-k2*(u+v)**2)/2).sqrt()
bm=((tr-2*b-k2*(u-v)**2)/2).sqrt()
c2,e2=(bp+bm)/2,(bp-bm)/2
assert abs(k2*(u*u+v*v)+2*(c2*c2+e2*e2)-tr)<A("1e-48")
assert abs(k2*u*v+2*c2*e2-b)<A("1e-48")
diff=k2*(v*v-u*u)+2*(e2*e2-c2*c2)-dif
assert abs(diff)>A("1e-11")
print("Same first derivatives with half that coupling. Difference of scaled tides",(diff/2).str(10))
# Simultaneous controls at unit scalar output in units of r^2. Six experiments with nuisance offsets.
def cost(i,j,flip=True):
    return Q(17,9)+Q(3,5)*i-Q(11,13)*j+(Q(1,2)*(i+j)**2+Q(1,2)*(i+(-j if flip else j))**2)/2
for opposite in (True,False):
    f=lambda i,j:cost(i,j,opposite)
    a=f(1,0)+f(-1,0)-2*f(0,0)
    h=f(0,1)+f(0,-1)-2*f(0,0)
    b=f(1,1)-f(1,0)-f(0,1)+f(0,0)
    assert a==h==1
    if opposite:
        assert b==0 and (a*h-b*b)/(h-2*b+a)==Q(1,2)
    else:
        assert b==1 and a*h-b*b==0 and h-2*b+a==0
print("Six exact command records. Opposite hidden signs identify one half. Aligned signs remain singular.")
# Finite mathematical controls in a quiet patch, with no nuisance offsets.
for gain in (2,4):
    print("Joint gain",gain,"corrected log ratio",(gain*r*r*9*(A(13)/10).log()/2).str(12))

# Momentum-balanced standing modes. Test transport along both null families.
T=np.sqrt(1+np.pi)
ts=np.linspace(1,1+np.pi,257)[:,None]
xs=(np.arange(256)*(2*np.pi/256))[None,:]
def pair(t,x):
    p=np.stack((-jv(1,t)*np.cos(x),-2*yv(1,2*t)*np.sin(2*x)),axis=-1)
    q=np.stack((-jv(0,t)*np.sin(x),2*yv(0,2*t)*np.cos(2*x)),axis=-1)
    return np.sqrt(t)[...,None]*(p+q),np.sqrt(t)[...,None]*(p-q)
norm=lambda z:np.linalg.norm(z,axis=-1)
p,m=pair(ts,xs)
assert max(abs(np.mean(norm(p)**2-norm(m)**2,axis=1)))<1e-13
h=np.sqrt(np.mean(norm(pair(T,xs)[0])**2))
for j,sgn in enumerate((1,-1)):
    fam=pair(ts,xs-sgn*(ts-T))[j]
    floor=np.max(np.min(norm(fam),axis=0))/h
    assert floor>float(eta)
    print("Diagnostic family %d. Largest sampled persistence / midpoint RMS %.7f"%(j+1,floor))
# Wedge conditioning falls quadratically under near alignment.
U=np.array([2.,-1.])
for i in (1,2,3,4):
    V=.7*U+10.**(-i)*np.array([1.,2.])
    G=.5*np.outer(U,U)+2*np.outer(V,V)
    adj=np.array([[G[1,1],-G[0,1]],[-G[0,1],G[0,0]]])
    assert abs((U@adj@U)/(50*10.**(-2*i))-1)<1e-7
    assert abs(np.linalg.det(G)/(U@adj@U)-.5)<1e-7
print("Near-parallel directions at four scales confirmed quadratic denominator decay.")
