"""Numerical illustrations for Preparation.md. No interval claims."""
from math import erf, erfc, exp, pi, sqrt
from scipy.integrate import quad
from scipy.optimize import brentq, root
from scipy.special import hyp1f1, pbdv

a=1/sqrt(2)


def gaussian(mean, variance):
    d=sqrt(2*variance)
    return (erfc((mean-a)/d)-erfc((mean+a)/d))/2


def ground(t,w=1):
    # Even ground state of (P^2 + w^2 Q^2)/2 + t*inside.
    # Match value and normal derivative at q=a. Boundary value set to 1.
    z0=sqrt(w)
    b=w/2
    def match(nu):
        c=(t/w-nu)/2
        z,dz=pbdv(nu,z0)
        slope=w*a*(-1+4*c*hyp1f1(c+1,1.5,b)/hyp1f1(c,.5,b))
        return slope*z-sqrt(2*w)*dz

    assert 1<=w<3
    edge=2 if w==1 else brentq(lambda nu:pbdv(nu,z0)[0],1,3)
    nu=brentq(match,0,min(edge,t/w))
    c=(t/w-nu)/2
    def density(q):
        if q<=a:
            return (exp((b-w*q*q)/2)*hyp1f1(c,.5,w*q*q)/hyp1f1(c,.5,b))**2
        return (pbdv(nu,sqrt(2*w)*q)[0]/pbdv(nu,z0)[0])**2

    def integrate(f):
        return (quad(f,0,a,epsabs=1e-12)[0]+quad(f,a,12,epsabs=1e-12)[0])
    half=integrate(density)
    err=quad(density,0,a,epsabs=1e-12)[0]/half
    regular=w*(nu+.5)-t*err
    shift=a*t/(2*half)
    q2,p2=(regular+shift)/(w*w),regular-shift
    independent=integrate(lambda x:x*x*density(x))/half
    assert abs(independent-q2)<1e-6
    return q2,p2,err


def main():
    print("Vacuum positive probability %.10f"%erfc(a))
    print("Number 1 and 2 error %.10f"%(erf(a)-2*a*exp(-.5)/sqrt(pi)))
    for mean,var in [(2,.5),(0,2.5+sqrt(6)),(sqrt(2),.5),(0,2.5)]:
        print("Gaussian Q mean %.8f variance %.8f error %.10f"%
              (mean,var,gaussian(mean,var)))
    J=[sqrt(pi)*erfc(a)/2]
    for j in range(1,4):
        J.append((a**(2*j-1)*exp(-.5)+(2*j-1)*J[-1])/2)
    q2=(4*J[3]-4*J[2]+J[1])/(4*J[2]-4*J[1]+J[0])
    print("Exterior Q2 %.10f P2 %.10f"%(q2,5-q2))
    print("Budget, barrier, mean record, sign error")
    for n in (.5,1,1.5,1.8):
        def excess(t):
            q,p,_=ground(t)
            return (q+p-1)/2-n
        t=brentq(excess,.01,100)
        q,p,err=ground(t)
        print("%.2f %.10f %.10f %.10f"%(n,t,q-.5,err))

    def target(y):
        q,p,_=ground(*y)
        return [q-2.5,p-2.5]
    sol=root(target,[600,1.33])
    assert sol.success and max(abs(sol.fun))<1e-8
    print("Matched t %.9f frequency %.10f"%tuple(sol.x))
    print("Q2 %.10f P2 %.10f error %.12f"%ground(*sol.x))
    d=sqrt(5/8)
    c=(5*d+sqrt(25*d*d+30*(15/8)))/(2*(15/8))
    assert abs(1/8+5*d/c+7.5/c**2-2)<1e-12
    print("Guarded c %.10f occupation %.10f"%(c,(1.5+c*c/3)/2))


if __name__=="__main__":
    main()
