"""Sweep.md. Exact rational bounds and finite polynomial examples.
Python 3.9+ standard library. No observed data.
"""
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Enable assertions.")


def value(coeff,s):
    y=Q()
    for a in reversed(coeff):
        y=a+y*s
    return y


def lower():
    # Angular TT projection, real travelling wave and volume of momentum ball
    angle = (1-Q(1,3)**2)**2/2
    assert angle == Q(32,81)
    coeff = Q(1,2)*angle*Q(3,4)**4*Q(7,8)**2/4
    assert coeff == Q(49,4096)
    volume = Q(1,384) / Q(22,7)**2
    assert coeff*volume > Q(1,320000)
    print("Patch projection lower",angle)
    print("Lower coefficient before patch volume",coeff)
    print("Certified lower coefficient incl volume > 1/320000")


def sweep():
    # A polynomial passing the three plateau measurements in TensorChoice.
    fake=[1,0,16,-40,33,-10,1]
    assert all(value(fake,x)==1 for x in [0,1,4])
    assert value(fake,2)==17
    for k in [1,2,4,8,16]:
        w=Q(2**k)
        s=(w-Q(1,4))**2
        assert value(fake,s)==1+(s*(s-1)*(s-4))**2
        # At these frequencies min on the patch occurs at the lower
        # endpoint for the linear example. For fake we require s>=4.
        linear=(1+s)/(320000*w)
        assert linear >= w/Q(640000)
        print("Omega",int(w),"linear lower %.8g"%float(linear),end="")
        if s>=4:
            poly=value(fake,s)/(320000*w)
            print("   three-tone rival lower %.8g"%float(poly))
        else:
            print()
    assert value(fake, (Q(65536)-Q(1,4))**2)/(320000*65536) > 10**46


def pulse():
    # The spectral amplitude of the three-fold box pulse is
    # |sin(r/2)/(r/2)|^3. Average of sin^6 over a period is 5/16.
    # Bound its sixth power on r=2pi*j+[pi/2,3pi/2] by 1/8 from below.
    # For degree 1 the energy integrand power is 5+2-6-2= -1 times r.
    for d in (0,1,2):
        variance=5+2*d-6-2
        energy=variance+1
        assert (variance < -1) == (energy < -1) == (d==0)
        print("Degree",d,"tail powers for variance and energy",variance,energy)


if __name__=="__main__":
    lower()
    sweep()
    pulse()
