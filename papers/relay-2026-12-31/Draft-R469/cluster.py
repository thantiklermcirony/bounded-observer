"""Explicit compactifiable double map. Exact rational integration except for one logarithm."""
from fractions import Fraction as F
from math import factorial, log

def coeff(t, a):
    one = int(a == 1)
    small = 1 - one
    d = 4*t*(small-one)/(1-t*t)
    A = [d, d*a, -2*one-2*t*t*small+t*d]
    K = [3*d, 3*a*d, a*a*d]
    L = [0, -2*one+t*d, a*(-2*one+t*d)]
    J = [0, -2*t*small+d, a*(-2*t*small+d)]
    return list(zip(A,K,L,J))

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))-sum(u[i]*v[i^1] for i in range(4))*F(1,3)

def energy(t):
    constant,logs = F(0), {}
    for a in (F(1),t):
        for b in (F(1),t):
            for i,u in enumerate(coeff(t,a)):
                for j,v in enumerate(coeff(t,b)):
                    c = dot(u,v)
                    n = i+j
                    if n:
                        constant += c*factorial(n-1)/(a+b)**n
                    else:
                        logs[a+b] = logs.get(a+b,0) + c
    assert sum(logs.values()) == 0
    assert logs[2]==logs[2*t]>0
    return constant/6, logs[2]/6

def bound(t):
    a,b = energy(t)
    z = (1-t)**2/(1+6*t+t*t)
    # log((1+t)^2/(4t)) = 2 atanh(z)
    p = 160
    lo = 2*sum(z**(2*i+1)/(2*i+1) for i in range(p))
    hi = lo+2*z**(2*p+1)/((2*p+1)*(1-z*z))
    value = float(a)+float(b)*log(float((1+t)**2/(4*t)))
    return a+b*lo, a+b*hi, value

if __name__=="__main__":
    for k in range(2,151):
        t=F(1,k)
        a,b=energy(t)
        assert a==2-4*t/(3*(1+t)**2)
        assert b==64*t*t/(3*(1-t*t)**2)
    t=F(1,100)
    lo,hi,value=bound(t)
    assert F("1.9938401578")<lo<=hi<F("1.9938401580")<2
    print("149 rational factorization checks")
    a,b=energy(t)
    print("t=1/100 coefficients",a,b)
    print("rigorous 1.9938401578 < ratio < 1.9938401580")
    # Independent angular quadrature with complex Fourier components.
    import numpy as np
    from scipy.integrate import quad
    def radial(s,t):
        def terms(a):
            e=np.exp(-a*s)
            return e*np.array([1/s,(a*s+1)/s**2,(a*s+1)/s**3,((a*s)**2+3*a*s+3)/s**3])
        f1,b1,_,_=terms(1.)
        ft,bt,_,_=terms(t)
        f,b,w,d=(terms(t)-terms(1.))/(1-t*t)
        v=0.
        for x,wt in zip(nodes,weights):
            u=np.array([x,np.sqrt(1-x*x),0.])
            ou=np.array([x,-np.sqrt(1-x*x),0.])
            scalar=-2*(f1+t*t*ft)+4*t*t*f+4*t*(d*(u@ou)+w)
            vec=-2j*(b1*u+t*bt*ou)+4j*t*b*(t*u+ou)-4*t*d*np.cross(u,ou)
            v+=wt*(scalar**2+np.vdot(vec,vec).real)
        return v*s**5/12
    nodes,weights=np.polynomial.legendre.leggauss(5)
    for k in (2,10,100):
        t=F(1,k)
        a,b=energy(t)
        target=float(a)+float(b)*log(float((1+t)**2/(4*t)))
        y=sum(quad(radial,l,r,args=(float(t),),epsabs=1e-11,epsrel=1e-11)[0]
              for l,r in [(0,1),(1,10),(10,20*k),(20*k,100*k)])
        print("angular and radial quadrature at 1/%s = %.10f"%(k,y))
        assert abs(y-target)<2e-10
