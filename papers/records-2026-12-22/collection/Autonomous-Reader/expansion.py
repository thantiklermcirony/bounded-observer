"""Expansion and constraint checks for Gravity.md. Python standard library."""
from fractions import Fraction as Q
from math import atanh, factorial, pi, sqrt

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def series_upper(z, stride):
    """ exp(z) for stride 1 or cosh(sqrt(z)) for stride 2. Geometric tail. """
    n = 16
    ratio = z / (stride*n+1)**stride
    assert 0 <= ratio < 1
    return (sum(z**i / factorial(i*stride) for i in range(n))
            + z**n / factorial(n*stride)/(1-ratio))


def inverse_certificate():
    H = Q(1,200)
    D = 3/(1-6*H)
    a = 1/(1-3*H)
    low, high = Q(1,4), Q(4,9)
    delta = high*(1/(1-6*H)-1)+H*H
    M = high+delta
    assert high*D**2 < 8
    tail = min(x*(Q(1,2)-x*D**2/16) for x in (low,high))
    tail -= delta*series_upper(M*D**2/4,1)/2
    v = 54*(1-6*H)*tail
    U = Q(73,100)*Q(3,4)*a*a*series_upper((3*a*H/2)**2,2)
    L = U*a*a*series_upper((3*a/2)**2*M,2)*(Q(1,8)+Q(5,48))
    assert v > Q('3.50') and U < Q('.565') and L < Q('.22')
    G = Q('.275')
    J = Q('.22')+Q('.565')/low
    floor = Q('3.5')-J*G
    image = Q('.73')/floor
    contraction = image*J/floor
    assert 0 < image < Q('.260') < G and contraction < Q('.23')
    print("Rational certificate on H <= 1/200 and 1/2 <= m <= 2/3")
    print("v lower %.8f   U upper %.8f   L upper %.8f" % tuple(map(float,(v,U,L))))
    print("rounded-input map norm %.8f   Lipschitz %.8f" % (image,contraction))
    lab = H**2*series_upper((D*H/2)**2,1)
    assert lab < Q('.00002501')
    print("8*pi times interior conformal massless tail bound %.10f" % lab)


def constraint_check():
    # Local initial profile F = 1-r^2, P=1, for r<=1. A smooth continuation
    # outside this test ball may be chosen independently. w evaluated from
    # the integrated mass; derivative estimated separately.
    count = 0
    for ts,bs in ((1.,1.),(2.,.3),(.3,2.)):
        H = .004
        S = ts**2+3*bs**2
        G = 3*H**2/(4*pi*S)
        for eps in (.05,.1,.25):
            # Excess density rho = c0 + c2*r^2, including compensating rods.
            c0, c2 = eps**2/2, 2*eps**2*(1+eps**2/bs**2)

            def w(r):
                return sqrt(H*H+8*pi*G*(c0/3+c2*r*r/5))

            for j in range(11):
                r = j/10
                Fp = -2*r
                rod = -eps**2*Fp/bs
                assert abs(bs*rod+eps**2*Fp)<1e-15
                rho = (eps**2*(1+Fp**2)+rod**2)/2
                step = 1e-5
                u = w(r)+r*(w(r+step)-w(r-step))/(2*step)
                lhs = 4*u*w(r)+2*w(r)**2
                rhs = 6*H**2+16*pi*G*rho
                assert abs(lhs/rhs-1)<1.e-9
                count += 1
    print("Initial radial constraints passed on %d samples" % count)


def scales():
    # Illustrative late loads, rounded as in Physical-Reader/Load.md.
    R = .00230
    lp = 1.616255e-35
    ts2, bs2 = .95*4997, .95*352700
    eps2 = .07557968
    S = ts2+3*bs2
    H = sqrt(4*pi*S/3)*lp/R
    print("Illustration using only the reference fields in H, radius 2.30 mm")
    print("H %.6e   eta_T %.6e   eta_R %.6e   H^2 delta %.6e" %
          (H,eps2/ts2,eps2/bs2,H*H*eps2/S))
    for lam in (.01,.25,.81):
        z = sqrt(lam)
        print("clock fraction %.2f   H at infinite-time readout %.8f" %
              (lam,atanh(z)/(6*z)))


if __name__ == "__main__":
    inverse_certificate()
    constraint_check()
    scales()
