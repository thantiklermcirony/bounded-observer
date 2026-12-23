"""Check weighted spherical means, approximations and analytic enclosures for R61."""
import numpy as np
from fractions import Fraction as Q
import sympy as sp
if not __debug__: raise RuntimeError("enable assertions")
def step(z):
    u=np.clip(z,1/500,1-1/500)
    return np.where(z<=0,0,np.where(z>=1,1,1/(1+np.exp(1/u-1/(1-u)))))
def grid(n):
    # By symmetry use one octant with 0 < phi < pi/4.
    # Equal area midpoint rule in z and phi. No poles used.
    z=(np.arange(n)+.5)/n
    phi=(np.arange(n)+.5)*(np.pi/4/n)
    return z,phi
def angular(x,y,z):
    return step(16*np.abs(x)-1)*step(16*np.abs(y)-1)*step(16*np.abs(z)-1)*step(16*np.abs((x-y)/np.sqrt(2))-1)*step(16*np.abs((x+y)/np.sqrt(2))-1)
def beta(n):
    z,phi=grid(n)
    s=0
    for zz in np.array_split(z,16):
        zz=zz[:,None]
        r=np.sqrt(1-zz**2)
        s+=angular(r*np.cos(phi),r*np.sin(phi),zz).sum()
    return s/n**2
for n in (128,256,512,1024,2048):
    v=beta(n)
    print("Octant half-sector %4d^2   beta %.10f    beta^2 %.10f"%(n,v,v*v))
assert 3/8<v<1
a,t,q=sp.symbols('a t q',real=True)
l=sp.sqrt(t*t-q)
R=l+a
W=((l+a)**4+(l-a)**4)/(2*l)
res=3*q**2/(l*(t+l)**2)-6*a*a*q/l**3+a**4*(2*t*t+q)/l**5
assert sp.simplify(sp.diff(W,t,2)-6*t-res)==0
for z in (1,3):
    odd=sp.simplify((R**(z+1)-(l-a)**(z+1))/(2*l))
    assert sp.simplify(sp.diff(odd,t)-(0 if z==1 else 8*a*t))==0
err=12*Q(1,5)**4/(18*Q(27,10)**3)
assert err<Q(1,10000)
floor=Q(11,12)*Q(3,8)-err
assert floor**2>Q(11,100)
assert (Q(4,3)*Q(314,100)*Q(1,5)**3)*floor**2/2>Q(18,10000)
print("Spherical projection, odd control derivatives and fourth-order cancellation verified")
print("Certified error ceiling",err,"floor on normalized adding amplitude",floor)
# Direct integration on displaced spheres, not the projected kernel.
def shifted(n,x,t,port):
    z=np.linspace(-1,1,n,endpoint=False)+1/n
    p=(np.arange(2*n)+.5)*np.pi/n
    total=np.zeros(3)
    for s in np.array_split(z,8):
        s=s[:,None]
        r=t*np.sqrt(1-s*s)
        X=x[0]+r*np.cos(p)
        Y=x[1]+r*np.sin(p)
        Z=x[2]+t*s
        R=np.sqrt(X*X+Y*Y+Z*Z)
        i,j,k=X/R,Y/R,Z/R
        chi=np.sign(i*j*k)
        c=chi*step(64*abs(i)-1)*step(64*abs(j)-1)*step(64*abs(k)-1)
        m=chi*angular(i,j,k)*(1 if port==1 else np.sign(i*i-j*j))*R**2/9
        total += np.array([c.sum(),m.sum(),(c*m).sum()])
    return t*total/(2*n*n)
print("Independent displaced-sphere quadrature at radius 0.1871, t=3")
def wave(n,p):
    x=(.15,-.10,.05)
    h=.02
    A=np.array([shifted(n,x,3+j*h,p) for j in range(-2,3)])
    d=(np.array([1,-8,0,8,-1])@A)/(12*h)
    dd=(np.array([-1,16,-30,16,-1])@A)/(12*h*h)
    return d[0],d[1],-.5*dd[2]
for n in (384,768):
    for p in (1,-1):
        c0,k0,b=wave(n,p)
        print("%3d   %+d    |free controls|<1e-4: %s    derivative from product %.7f"%(n,p,max(abs(c0),abs(k0))<1.e-4,b))
        if n==768:
            assert max(abs(c0),abs(k0))<.0001 and abs(b+(v if p==1 else 0))<.0001
print("Numerical checks of the leading fields only. The coupled remainder is analytical.")
