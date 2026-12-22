"""Independent finite-matrix and quadrature cross-checks for the local record."""
from math import pi, exp, sqrt, erfc, atan, cos
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

def close(a,b,tol=2e-10):
    assert abs(a-b)<tol,(a,b)
def phi(z):
    return exp(-z*z/2)/sqrt(2*pi)
def weight(z,n,t):
    return [1,1+t*(z*z-1),1+2*t*(z*z-1)+t*t*(z**4-6*z*z+3)/2][n]
def integ(fun,a=0,b=np.inf):
    return 2*quad(fun,a,b,epsabs=1e-12,epsrel=1e-12,limit=400)[0]
def law(n,t,fun,a=0,b=np.inf):
    return integ(lambda z: phi(z)*weight(z,n,t)*fun(z),a,b)
def diff(t,fun,a=0,b=np.inf):
    p=[law(n,t,fun,a,b) for n in range(3)]
    return p[1]-(p[0]+p[2])/2
f=lambda z:1.
def bit(z,theta=2):
    return (1+cos(theta*(z*z-1)/2-(5*atan(2)/2-1)))/2
print("n       mean       variance       sign           bit")
for n in range(3):
    r=lambda z:(z*z-1)/2
    mean=law(n,1,r)
    var=law(n,1,lambda z:(r(z)-n)**2)
    sign=law(n,1,f,1)
    close(law(n,1,f),1)
    close(mean,n)
    close(var,(n*n+n+1)/2)
    close(sign,erfc(1/sqrt(2))+(2*phi(1) if n else 0))
    print(f"{n}       {mean:+.7f}   {var:.7f}      {sign:.9f}    {law(n,1,bit):.9f}")
print("nu     sign contrast    best position event contrast    bit contrast")
for nu in (0,.001,.01,.1,.5,1,4):
    t=1/(1+nu)
    a,b=sqrt(3-sqrt(6)),sqrt(3+sqrt(6))
    ds=diff(t,f,1)
    best=diff(t,f,a,b)
    db=diff(t,bit)
    close(ds,t*t*phi(1))
    close(best,t*t*sqrt(6)*(a*phi(a)+b*phi(b))/2)
    close(db,t*t*1.5*5**(-1.25))
    for n in range(3):
        close(law(n,t,lambda z:(r(z)/t-n)**2),(n*n+n+1)/2+(2*n+1)*nu+nu**2/2)
    print(f"{nu:<6g} {ds:.9f}       {best:.9f}                       {db:.9f}")

# Integrate the Ramsey unitary separately by matrix exponentiation in Fock space.
print("Oscillator levels     largest absolute bit error for n=0,1,2")
for k in (20,40,80,160):
    ladder=np.diag(np.sqrt(np.arange(1,k,dtype=float)),1)
    q=(ladder+ladder.T)/sqrt(2)
    R=q@q-.5*np.eye(k)
    for n in range(3):
        close(R[n,n],n)
        close((R@R)[n,n]-n*n,(n*n+n+1)/2)
    u=expm(2j*R)
    phase=np.exp(-1j*(5*atan(2)/2-1))
    err=max(abs((1+(phase*u[n,n]).real)/2-law(n,1,bit)) for n in range(3))
    print(f"{k:<22d} {err:.10f}")
assert err<1e-10

# Independent exact regression test for the calibration argument. Hermite 6
# has zero integral against the first three input densities by orthogonality.
def herm6(z):
    return z**6-15*z**4+45*z*z-15
for c in (-.2,.01,.05):
    for n in (0,1,2):
        v=lambda z:r(z)+c*herm6(z)
        close(law(n,1,v),n)
        if n<=1:
            close(law(n,1,lambda z:(v(z)-n)**2),(n*n+n+1)/2+law(n,1,lambda z:(c*herm6(z))**2))
print("Calibrated alternatives checked at three nonzero perturbations.")

# Integrate the noisy linear-qubit and odd-port controls without using
# their characteristic-function evaluations.
print("added variance    linear gap    reversal gap    elimination check")
a=sqrt(2)
for w in (0,.01,.1,.5,1.):
    t=1/(1+2*w)
    linear=diff(t,lambda z:(1-cos(2*z))/2)
    close(linear,2*t*t*exp(-2))
    sigma=sqrt(.5+w)
    l=pi/(2*a)
    click=lambda y:(1+np.sin(l*y))/2
    odd=quad(lambda z:phi(z)*(click(a+sigma*z)-click(-a+sigma*z)),-np.inf,np.inf,epsabs=1e-12)[0]
    close(odd,exp(-pi*pi/(16*a*a*t)))
    elim=-sqrt(diff(t,f,1)/phi(1))*np.log(odd)
    close(elim,pi*pi/(16*a*a))
    print(f"{w:<17.2f} {linear:.9f}   {odd:.9f}      {elim:.9f}")

r=.123
alpha=4*exp(-400*r*r)
Dmin=exp(-pi*pi/(16*a*a)*sqrt(phi(1)/(.15-r)))
pr=1-exp(-400*(phi(1)-.15)**2)-2*exp(-400*.12**2)
assert alpha<.01 and Dmin>.39 and pr>.95
print("Joint reversal design, analytical bounds")
print(f"family error <= {alpha:.9f}, direct minimum {Dmin:.9f}, sufficient outcome probability >= {pr:.9f}")

# OnePort. Compute four raw click probabilities separately by integration.
# Include asymmetric discrete noise and offset, as well as a symmetric law.
from math import sin
psi=2.5*atan(2)-1
a=pi/4
def four(g,dist,clock=False):
    def prob(q,phase):
        x=q*q-.5 if clock else g*q
        return sum(w*(1+cos(2*(x+z)-phase))/2 for z,w in dist)
    def avg(f):
        return quad(lambda z:phi(z)*f(z),-12,12,epsabs=1e-12,epsrel=1e-12,limit=500)[0]
    p=[avg(lambda z:weight(z,n,1)*prob(z/sqrt(2),psi)) for n in range(3)]
    u,v=[avg(lambda z:prob(z/sqrt(2)+s*a,psi-pi/2)) for s in (1,-1)]
    return p[1]-(p[0]+p[2])/2,u-v
noises=[[(0,1)],[(.3,1)],[(-.31,.14),(.02,.30),(2.11,.56)],[(-.47,.5),(.47,.5)]]
print("One port    gain    noise    C             D             ratio")
for g in (.9,1,1.1):
    ratio=2*sin(pi*g/2)/g**4
    for i,dist in enumerate(noises):
        c,d=four(g,dist)
        close(d,ratio*c)
        assert ratio>1.3
        print(f"linear      {g:.2f}    {i}       {c:+.9f}  {d:+.9f}  {ratio:.9f}")
ideal=1.5*5**(-1.25)
for i,dist in enumerate(noises):
    c,d=four(1,dist,True)
    close(c,ideal*sum(w*cos(2*z) for z,w in dist))
    close(d,0)
    print(f"quadratic           {i}       {c:+.9f}  {abs(d):.9f}")
N=700
b=ideal-.105
A=1+1/1.3**2
alpha=exp(-N*.105**2/A)
power=1-exp(-N*b*b)-exp(-N*b*b/A)
assert alpha<.008 and power>.98
print(f"One port    null error <= {alpha:.9f}, ideal power >= {power:.9f}")
