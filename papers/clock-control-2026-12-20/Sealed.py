"""Sealed laboratory projections. Stdlib. No observed data."""
from fractions import Fraction as F
from math import pi, cos, sin, fsum


def rational():
    def atan(n):
        a = [F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(10)]
        return sum(a), sum(a[:-1])
    a, b = atan(5)
    c, d = atan(239)
    low, high = F(314, 100), F(22, 7)
    assert low < 16*a-4*d < 16*b-4*c < high
    assert high**3 < F(56, 10)**2
    assert F(1733, 1000)**2 > 3
    variation = 3*F(1733, 1000)*high
    assert variation/4 < F(41, 10)
    assert F(17, 10)*F(19, 100)**2*variation/2 < F(14, 10)*F(3, 8)
    radius = F(1, 10)
    assert high**2 + 4*high*radius*F(41, 10)+4*high**2*radius**2 < 50
    r, w = F(95, 100), 2*high
    b1, b2 = 60+w, 3600+w*w
    M = F(56, 10)/r*(b2+2*b1/r+2/r**2)
    assert M < 30000
    assert F(325, 10**6)**2 < F(1, 10**8)*F(99, 100)*4*low*r
    budget = F(2)*F(5, 4)*(6*30000*F(1, 10**8)+8*F(1, 10000))
    assert budget == F(65, 10000)
    print("Plane test: radius 0.19 insufficient at beta E <= 1.7")
    print("Dominant energy margin positive for example with d <= 0.1")
    print(f"Exterior derivative cap {float(M):.4f} < 30000. Reaction cap < 0.0001")
    print(f"Sealed phase <= {float(budget):.4f} rad. Required > 1.12 rad")


def integrate(fun, a, b, n=8192):
    step = (b-a)/n
    return step*fsum(fun(a+(i+.5)*step) for i in range(n))


def pulse(u):
    return sin(pi*u)**4


def second(u):
    return 2*pi*pi*(cos(2*pi*u)-cos(4*pi*u))


def direct():
    # Integrate trace -W_xx + W_tt without taking the null moment.
    for d in (.1, .05, .025):
        def H(x):
            return pulse(.5+x/(2*d))
        def Hxx(x):
            return second(.5+x/(2*d))/(4*d*d)
        p = 2*d/100
        q = p*integrate(lambda x: x*x*Hxx(x), -d, d)
        # b integrates to one after the change u=t-z.
        value = p*(-integrate(Hxx, -d, d)*integrate(lambda u: pulse(u)**2, 0, 1)
                   +integrate(H, -d, d)*integrate(lambda u: pulse(u)*second(u), 0, 1))
        exact = -3*d*d/200*(5*pi*pi/8)
        assert abs(q/(d*d)-.03) < 1e-12 and abs(value-exact) < 1e-14
        print(f"d={d:.3f}  phase per E {value:.10g}  divided by d^2 {value/d**2:.9f}")


if __name__ == '__main__':
    rational()
    direct()
