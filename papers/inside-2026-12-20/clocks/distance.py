"""One-site response after wall removal. Offline NumPy checks for Distance.md."""
from fractions import Fraction as Q
from math import asinh, factorial, hypot
import numpy as np


def moments():
    def i(a,b):
        return Q(factorial(a), b+1)
    d0 = i(0,0)+i(1,2)
    d2 = -i(2,0)/8-5*i(3,2)/24
    def u(a,b):
        return i(a,b)-i(a,b+2)
    def v(a,b):
        return u(a,b)-u(a,b+2)
    a2 = (u(2,0)+u(3,2))/16
    a4 = (u(4,0)+u(5,2))/192-9*(v(4,0)+v(5,2))/1024
    a4 -= (u(4,0)/8+5*u(5,2)/24)/16
    c2 = a2/d0
    c4 = (a4-c2*(d2-a2))/d0
    assert (d0,d2,a2,a4) == (Q(4,3),-Q(2,3),Q(2,15),-Q(151,420))
    assert (c2,c4) == (Q(1,10),-Q(587,2800))
    print("D0 D2 A2 A4 c2 c4",d0,d2,a2,a4,c2,c4)


def integrate(p, cap, order):
    # x spans [0,60]. Above the cap corner use x=x0+y² for the endpoint.
    u, w = np.polynomial.legendre.leggauss(order)
    u, w = (u+1)/2, w/2
    cutoff = min(60., 2*p*asinh(cap/2))
    x = np.r_[cutoff*u, cutoff+(60-cutoff)*u*u][:, None]
    dx = np.r_[cutoff*w, (60-cutoff)*2*u*w][:, None]
    rho = 2*np.sinh(x/(2*p))
    start = np.sqrt(np.maximum(0, 1-(cap/rho)**2))
    t = start+(1-start)*u
    mass2 = rho**2*(1-t*t)
    weight = (dx*w*(1-start)*np.exp(-x)/np.cosh(x/(2*p))
              * (1+2*p*np.tanh(x/(2*p))*t*t))
    # Iterate AGM on a-1,b-1 to retain precision near unity.
    a, b = mass2/4/(np.sqrt(1+mass2/4)+1), np.zeros_like(mass2)
    for _ in range(6):
        z = a+b+a*b
        a, b = (a+b)/2, z/(np.sqrt(1+z)+1)
    deficit = (weight*a/(1+a)).sum()
    return deficit/(weight.sum()-deficit)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    moments()
    print("p      M=1 p^2 excess       p^4 residual     M=10/p p^2 excess")
    for p in [5, 11, 21, 41, 81, 161, 321, 641]:
        def check(cap):
            a, b = [integrate(p, cap, n) for n in (64, 96)]
            assert abs(a-b)*p*p < 1e-12
            assert 0 < b < (hypot(1, cap/2)-1)/2
            return b
        fixed = check(1)
        moving = check(10/p)
        residual = (p*p*fixed-.1)*p*p
        print(f"{p:3}    {p*p*fixed:.12f}   {residual:.12f}   {p*p*moving:.12f}")
    assert abs(residual+587/2800) < 1e-5
    assert abs(p*p*moving-.1) > 1e-4
