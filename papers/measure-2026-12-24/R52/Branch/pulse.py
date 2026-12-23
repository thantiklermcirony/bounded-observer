"""Ideal controlled, three-pulse copy. Python 3, standard library only."""
from cmath import exp
from fractions import Fraction as F
from math import cos, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

phi=2*pi/3


def pulse(data,a,phase,alpha):
    # I + (exp(-i*pi*alpha)-1) P. Entry 0 is ready, a is the active code.
    out=data.copy()
    z=exp(-1j*phase)
    change=(exp(-1j*pi*alpha)-1)*(data[0]-z*data[a])/2
    out[0]+=change
    out[a]-=z.conjugate()*change
    return out


def sequence(data,a,angles):
    for phase,angle in zip((0.,phi,0.),angles):
        data=pulse(data,a,phase,angle)
    return data


def formula(alpha):
    t=pi*alpha/2
    c,s=cos(t),sin(t)
    return exp(-3j*t)*c**3,exp(-3j*t)*1j*s*(c*c-exp(-1j*phi))


def certificate():
    # |sin u| <= |u| and pi < 22/7. Work in squared norms for the cutoff.
    c=F(22,7)*F(".016")/2
    q=c**6
    assert c**3<F(".000015895")
    assert q<F("2.527e-10")
    # sqrt(1-q) >= 1-q.
    assert 2*q/(2-q)<F(".000015895")**2
    print(f"Rational |c| upper {c}. Erasure <= {float(q):.12g}.")
    print("Phase-aligned operator error on the ready subspace < 0.000015895.")


def test():
    ready=[1.+0j]+[0j]*25
    active=0
    worst=erase=aligned=0.
    for i in range(-160,161):
        alpha=1+i/10000
        A,B=formula(alpha)
        eta=B/abs(B)
        distance=sqrt(2/(1+abs(B)))*abs(A)
        for a in range(1,26):
            out=sequence(ready,a,(alpha,)*3)
            worst=max(worst,abs(A-out[0]),abs(B-out[a]))
            assert all(out[j]==0 for j in range(1,26) if j!=a)
            error=sqrt(abs(out[0])**2+abs(out[a]-eta)**2)
            assert abs(error-distance)<1e-14
            aligned=max(aligned,error)
            erase=max(erase,abs(out[0])**2)
            # An already occupied spectator level must remain unchanged.
            other=ready.copy()
            other[1+a%25]=.25+.5j
            assert sequence(other,a,(alpha,)*3)[1+a%25]==.25+.5j
            active+=1
    assert worst<1e-14 and aligned<.000015895 and erase<2.527e-10
    assert abs(formula(1)[1]-exp(-1j*phi))<1e-14
    print(f"Direct projector replay: {active} controlled blocks, max amplitude discrepancy {worst:.3e}.")
    print(f"Grid max erasure {erase:.12g}, aligned error {aligned:.12g}.")
    off=sequence(ready,1,(1.,1.016,1.))
    fail=abs(off[0])**2
    assert abs(fail-sin(.008*pi)**2)<1e-14 and fail>.0006
    print(f"Only middle pulse miscalibrated by 1.6%: erasure {fail:.12g}.")


if __name__=="__main__":
    certificate()
    test()
