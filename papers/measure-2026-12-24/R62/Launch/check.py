"""R62 launch. Exact support/moment bounds and independent spherical quadrature."""
from fractions import Fraction as F
import numpy as np
import sympy as s
if not __debug__: raise RuntimeError("enable assertions")
assert 2*F(8,10)**2>1
assert (F(65,100)-F(7,100))**2>F(1,3)
assert 2*F(11,10)*F(1,25)<2*(F(8,10)-F(75,100))
mu0=(1-F(9,10)**2)/2
nu0=8*F(7,100)**2/4
assert mu0==F(19,200) and nu0==F(98,10000)
print("Exact moment floors",mu0,nu0)
print("Normalized central 4D Jacobian determinant floor for orthonormal axes",mu0**3*3*nu0/4)
t,a,q=s.symbols('t a q', positive=True)
D=s.sqrt(t**2-q)
odd=((D+a)**4-(D-a)**4)/(2*D)
assert s.simplify(s.diff(odd,t)/24-t*a/3)==0
print("Displaced sphere odd kernel and travel gap verified.")
def step(x):
    z=np.clip(x,1/500,1-1/500)
    return np.where(x<=0,0,np.where(x>=1,1,1/(1+np.exp(1/z-1/(1-z)))))
def integrals(n):
    z=(np.arange(n)+.5)/n
    p=(np.arange(n)+.5)*(np.pi/4/n)
    r=np.sqrt(1-z*z)
    u=np.mean(z*step(10*(z-.8)))
    C=0.
    for i in np.array_split(np.arange(n),16):
        x=r[i,None]*np.cos(p)
        y=r[i,None]*np.sin(p)
        C+=np.sum(step(10*(.75-z[i,None]))*step(10*(.75-x))*step(10*(.75-y)))
    return u,C/n**2
for m in (128,256,512,1024):
    mu,nu=integrals(m)
    print("%4d^2 angular grid    mu %.10f   nu %.10f    ball slope %.10f at t=3"%(m,mu,nu,mu))
    assert mu>mu0 and nu>nu0

# Original spherical average on a displaced sphere, no projected kernel.
def mean(x,t,n):
    z=(np.arange(n)+.5)*2/n-1
    p=(np.arange(2*n)+.5)*np.pi/n
    r=np.sqrt(1-z*z)
    total=np.zeros(4)
    for i in np.array_split(np.arange(n),16):
        X=t*r[i,None]*np.cos(p)+x[0]
        Y=t*r[i,None]*np.sin(p)+x[1]
        Z=t*z[i,None]+x[2]
        R=X*X+Y*Y+Z*Z
        h4=1
        for j,arr in enumerate((X,Y,Z)):
            w=arr/np.sqrt(R)
            h4=h4*step(10*(.75-np.abs(w)))
            total[j]+=np.sum(R*np.sign(w)*step(10*(np.abs(w)-.8)))
        total[3]+=np.sum(R*h4)
    return t*total/(48*n*n)
p=np.array([.10,-.06,.14])
assert np.linalg.norm(p)<.2
for n in (160,320,640):
    h=F(1,50)
    vals=np.stack([mean(p,3+float(i*h),n) for i in (-2,-1,1,2)])
    d=np.array([1,-8,8,-1])@vals/(12*float(h))
    diff=max(abs(d[:3]-p*mu))
    print("Direct %d x %d    agreement to 1e-6: %s    fourth field %.7f"%(n,2*n,diff<1e-6,d[3]))
assert diff < 1e-6
print("Numerical control for the leading wave only. No numerical spacetime solver used.")
