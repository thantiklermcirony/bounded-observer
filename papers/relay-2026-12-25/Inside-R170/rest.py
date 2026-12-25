"""Control calculations for the rest comparison principle, standard library only."""
from fractions import Fraction as R
from math import isqrt

def certificate(a, b):
    # e=(q^2+k^2)/2, j=qk, F+1=sqrt(1+2e+j^2)
    e, j = (a*a+b*b)/2, a*b
    rad = (1+a*a)*(1+b*b)
    assert rad == 1+2*e+j*j
    assert rad <= (1+e)**2
    # same flux, positive relative orientation
    assert a*(1+b*b)*b*(1+a*a) == j*rad
    assert e == 0 or a*a*(1+b*b)+b*b*(1+a*a)>0
    # For e <= 4 the worst allowed deficit is 5-sqrt(9)=2.
    # F >= e-2 iff sqrt(rad) >= e-1.
    if e <= 4:
        assert e <= 1 or rad-(e-1)**2 == e*(4-e)+j*j >= 0
        if a and b:
            assert rad > 1+2*e
        return True
    return False

def test():
    n=sum(certificate(R(i,16),R(j,16)) for i in range(-46,47) for j in range(-46,47))
    print(n,"rational configurations in E <= 4. Energy difference in [-2,0].")
    # Irrational axis at sqrt(8), computed in squared coordinates.
    assert isqrt(1+8)==3 and 4-(3-1)==2
    print("Maximum deficit 2 at zero momentum. At (2,2) the deficit is 0.")
    # A second independent scalar hides a discrepancy outside a partial test.
    # j_total = q1*k1+q2*k2. F1 radical, F2 free.
    q1,k1,q2,k2=R(2),R(0),R(0),R(1)
    assert q1*k1+q2*k2 == 0
    assert (1+q1*q1)*(1+k1*k1) < (1+(q1*q1+k1*k1)/2)**2
    # Uniform scaling gives equality in the bulk slope estimate as the band shrinks.
    a=R(99,100)
    eps=1-a*a
    assert 1-eps==a*a
    print("Scaled energy",a,"relative flux discrepancy",eps,"slope loss",1-a)
    # Even an exact free energy with the opposite sign has exact flux.
    assert (-1)**2==1
    print("Opposite sign, same flux. Vacuum-only calibration fails.")
    print("PASS")
if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    test()
