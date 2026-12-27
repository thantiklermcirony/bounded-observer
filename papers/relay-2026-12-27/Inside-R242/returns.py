"""Rational weak-field tests for Return.md. No observational input."""
from fractions import Fraction as F
from itertools import product
import math
areas=[F(1,8),F(1,3),F(1,2),F(1),F(5,4),F(2),F(9),F(20)]
def law(p,A):return p*A/(1-p+p*A)
def excess(mode,b,k,alpha):
    if mode=='constant':return k
    if mode=='linear':return k*b
    if mode=='curve':return 2*k*b/(1+b)
    if mode=='period_gain':
        p=alpha/(1+k)
        return k*b/(alpha+(1-alpha)*b)
    raise ValueError
def residual(u,v,z):return u-u*u*z-v*v*(1-z)-v*(1-v)
steps=chords=controls=0
for mode,k,alpha in product(['constant','linear','curve','period_gain'],
                  [F(0),F(1,100),F(1,3),F(3)],[F(1,6),F(1,2),F(3,4)]):
    E=lambda b:excess(mode,b,k,alpha)
    g=lambda b:alpha/(1+E(b))
    h=lambda b:alpha+(1-alpha)*b
    p=g(F(1))
    assert E(F(1))==k
    for a,b,r in product(areas,areas,[F(1,9),F(1,2),F(3,5)]):
        x,y=1/g(a),1/g(b)
        t=(1-r)*a+r*b
        assert E(t)>=(1-r)*E(a)+r*E(b)
        assert g(t)*((1-r)*x+r*y)**2<=(1-r)*g(a)*x*x+r*g(b)*y*y
        if a<b:assert E(a)<=E(b) and a*E(b)<=b*E(a)
        chords+=1
    for A in areas:
        b=1/A
        u=law(alpha,A)
        v=g(b)/h(b)
        assert 0<v<=u<1
        assert min(F(1),b)*k<=u/v-1<=max(F(1),b)*k
        if (mode=="constant" and b<=1) or (mode=="linear" and b>=1):
            assert g(b)==alpha/(1+max(F(1),b)*k)
        if k==0 or mode=="period_gain":
            assert v==law(p,A) and v/(1-v)==A*p/(1-p)
        z1,z2=F(1,4),F(5,4)
        S=lambda z:u-u*u*z
        assert (S(z1)-S(z2))/(z2-z1)==u*u
        d1,d2=[residual(u,v,z) for z in (z1,z2)]
        assert d1==(u-v)*(1-(u+v)*z1)
        assert (d1-d2)/(z2-z1)==u*u-v*v
        assert (d1==d2==0)==(k==0)
        assert (d1==0)==(k==0)
        if k:
            assert residual(u,v,1/(u+v))==0 and v!=u
            controls+=1
        steps+=1
print(chords,"rational concavity and energy checks,",steps,"blank pairs,",controls,"false positives for one blank.")
# Explicit curved countermodel with normalized positive coefficients.
u,v=F(1,2),F(3,8)
for z in [F(8,7),F(1,4),F(5,4)]:
    print("u =",u,"v =",v,"z =",z,"residual",residual(u,v,z))
# Ordered but nonconcave reciprocal stiffness, sampled at three points.
bad=lambda b:1+b*b
assert bad(2)<(bad(1)+bad(3))/2
print("Monotone control fails chord at b=2:",bad(2),"<",int((bad(1)+bad(3))/2))
# Periodic D, counterexample if stiffness order is omitted.
def periodic(A):return .5+.1*math.sin(2*math.pi*math.log2(A))
def G(A):return (.5+.5*A)*periodic(A)/(1+A*periodic(A))
x,y=2**(-5.75),2**(-5.25)
assert G(x)>G(y) and x<y
assert all(abs(periodic(2*i)-periodic(i))<1e-14 for i in map(float,areas))
print("Dyadic example, smaller and larger areas give stiffness %.7f > %.7f"%(G(x),G(y)))
e=.001
vc=.5
up=math.sqrt(vc**2+2*e)
print("Example with two residuals <= 0.001 and unit z spread, upper reference fraction %.9f"%up)
for A in [.25,1,2,4]:
    lo=law(vc,A)/(1+max(1,1/A)*(up/vc-1))
    hi=law(up,A)
    print("A = %4g   conservative bounds %.9f to %.9f   strict-contact value %.9f"%(A,lo,hi,law(vc,A)))
