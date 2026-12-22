"""Exact arithmetic checks on the sharp defect and a nonspherical flux redistribution."""
from fractions import Fraction as R
from itertools import product
from scipy.integrate import quad
from scipy.optimize import brentq
# Choose U,J so P/U^2 is rational. Arbitrary tangential shear, drift and transverse field.
cases=0
for U,lam,x,y in product((R(1),R(7,3)),(R(-3,5),R(0),R(4,5)),(R(1),R(8,7)),(R(1),R(3,4))):
    J=U**3*(1-lam**2)
    P=lam*U*U
    H=U**2+J/(2*U)
    assert U**4-J*U==P**2
    for amplitude in (R(0),R(2,7)):
        total=gap=mean=0
        for sign,mass in ((R(-1),R(2,3)),(R(2),R(1,3))):
            u=x*U
            b=(P+sign*amplitude)/u
            drift=sign*amplitude
            transverse=amplitude
            # Tangential singular values with fixed product J/u, ratio y^2.
            tang=(y**2+y**-2)*J/u
            rho=(u**2+tang+drift**2+b**2+transverse**2)/2
            defect=(b-lam*u)**2/2+J*(u-U)**2*(u+2*U)/(2*U**3*u)
            defect+=((y-1/y)**2*J/u+drift**2+transverse**2)/2
            assert rho-H-lam*(u*b-P)==defect>=0
            total+=mass*rho
            gap+=mass*defect
            mean+=mass*u*b
        assert mean==P and total-H==gap
        assert (gap==0)==(x==1 and y==1 and amplitude==0)
        cases+=1
print(cases,"exact two-patch comparisons. Zero excess only with equality conditions.")
# Compare the proper matter energy with the minimum and a flat competitor at the same volume.
for s in (0.,1.,4.,8.):
    def local(f):
        U=brentq(lambda u:u**4-u-(s*f/3)**2,1.,5.)
        return U*U+0.5/U+0.5
    mn=3*quad(lambda f:f*f*local(f),0,1)[0]
    flat=2+s*s/30
    if s:assert 2<mn<flat
    else:assert abs(mn-flat)<1e-14
    print("s=%d at unit volume radius. Minimum %.8f  flat %.8f"%(s,mn,flat))
# Finite expansion cap with a uniform source. Check the threshold of the spherical expansion bound.
a=w=1
for s in (1.,4.):
    def m(r):
        x=brentq(lambda y:y**3+s*s*r*r*y**5/6-1,1e-9,1.1)
        direct=0.5/x**2+x+s*s*r*r*x**3/18
        C=5*s**0.8/6**1.4
        assert abs(direct-(5/x**2+4*x)/6)<1e-8
        assert direct>=C*r**0.8
        return direct
    for H in (0.,1.):
        def err(r):
            return H*H+1/r**2-1/6-quad(lambda t:t*t*m(r*t),0,1)[0]
        rad=brentq(err,0.15,500)
        assert abs(err(rad))<1e-8
        print("s=%d H*=%.1f  necessary area radius <= %.7f"%(s,H,rad))
