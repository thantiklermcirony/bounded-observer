"""Exact small-coupling blind family. Auxiliary optical check by quadrature."""
from fractions import Fraction as F
from math import sqrt,sin
from certificate import marks, bounds, Y, D

def at(t,b):
    x=t**3
    u=t*t/256
    c=F(27,2)*x*x*(1-4*Y(x)/D)
    pc=F(27,2)*x*x*(1-8*x/D-12*x*x/D**2)
    extra=u+b*(c+12*u*Y(x)-6*u*u)
    pressure=-u/3+b*(pc+12*u*(F(2,3)*x+F(5,3)*x*x/D)-2*u*u)
    assert extra>abs(pressure)
    # Independently evaluate the 00 metric equation on y=Y, including curvature
    y=Y(x)
    yp=1+2*x/D
    R=9*x*yp-12*y-6*u
    xRp=18*x*x/D-3*x*yp-4*u
    normal=y+u+b*(6*R*(y+u)+R**2/2-18*y*xRp)/3
    assert normal==Y(x)+extra
    return extra,pressure

def replay():
    R=bounds(marks[-1])[1]
    assert R<2063<13**3 and R/D<4 and Y(R)<10000
    Q=F(27,2)*2063*(2+12*4+16*4**2)*256*13+32*10000+8
    assert Q<31*10**9
    assert F(1,10**11)*Q < F(2,3)
    print("analytic perturbation coefficient relative to u <=",Q)
    for b in (-F(1,10**11),F(1,10**11)):
        for i in range(1,130):
            rho,p=at(F(i,10),b)
        rho,p=at(F(10),b)
        print("beta",b,"at x=1000 energy",f"{float(rho):.9f}","pressure",f"{float(p):.9f}")
    # chi>= 2 (1-1/sqrt(10))/sqrt(1+1000/D) > 0.82
    assert F(317,1000)**2>F(1,10)
    assert (2*(1-F(317,1000)))**2>F(82,100)**2*(1+F(1000,D))
    lo=F(82,100)/16
    assert lo*lo/6-lo**4/120>F(1,2400)
    # Change variable x=t^6 to avoid a long quadrature tail
    f=lambda t:2/(t**2*sqrt(1+t**6/D))
    n=2048
    h=(sqrt(10)-1)/n
    chi=h/3*sum((1 if i in (0,n) else 4 if i%2 else 2)*f(1+i*h) for i in range(n+1))
    gap=1-16*sin(chi/16)/chi
    assert .82<chi<2 and gap>1/2400
    print("comoving distance",f"{chi:.9f}","fractional optical contrast",f"{gap:.9f}")
    print("analytic lower bound > 1/2400; hypothetical calibrated transverse scale")
if __name__=="__main__":replay()
