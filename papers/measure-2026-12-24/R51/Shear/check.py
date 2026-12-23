"""Frozen shear checks, Python 3 standard library, assertions required.

Conformal variables. Algebraic checks are rational. The growing-rate tables
are numerical diagnostics at the launch-side limiting coefficients.
"""
from fractions import Fraction as F
from math import sqrt, isfinite
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def exact():
    # Fourier amplitudes (u,i*w) in the two transverse directions.
    # Keep i explicitly as the second component of a complex pair.
    tests=0
    for k,r,V,Q,K,u,w in product((1,7,13),(F(1,3),F(2)),(1,5),
                                 (F(1),F(3,4)),(F(1,5),F(2)),
                                 (-1,2),(0,1)):
        D = r*r+k*k
        Fpair_real=Fpair_imag=0
        for pole in (1,-1):
            # F_yx = pole*V. p = K*V*(partial_x + pole*partial_s)*u/(r+K/Q).
            pre = K*V*pole*r*u/(r+K/Q)
            pim = K*V*k*u/(r+K/Q)
            assert r*pre==K*(-pre/Q+V*pole*r*u)
            assert r*pim==K*(-pim/Q+V*k*u)
            Fpair_real-=V*(-k*pim+pole*r*pre)
            Fpair_imag-=V*(k*pre+pole*r*pim)
        assert Fpair_real==2*K*V**2*(k*k-r*r)*u/(r+K/Q)
        assert Fpair_imag==0
        # Uniform third field E_x=B_x=V. Write delta A=(i*A,B).
        A=-K*V*( k*u-r*w)/(Q*D)
        B=-K*V*(-k*w+r*u)/(Q*D)
        py_dot=K*r*(A-V*w)   # imaginary part
        pz_dot=K*r*(B+V*u)   # real part
        assert (Q*D-K*r)*A+py_dot==-K*V*k*u
        assert (Q*D-K*r)*B+pz_dot== K*V*k*w
        # Forces from delta A, perturbed momenta, and the background 2-form.
        y=-K*V*k*A-V*pz_dot+k*K*V**2*w
        z= K*V*k*B+V*py_dot+k*K*V**2*u
        diagonal=K*V**2*(K/Q-r)
        cross=k*K*V**2*(1-2*K*r/(Q*D))
        assert y==diagonal*u+cross*w and z==diagonal*w+cross*u
        tests+=1
    print(tests,"rational Fourier substitutions passed for the pair and third field.")
    # Flat launch coefficients divided by V^2, lambda=1 in capture.py.
    W=12
    mu=F(W,8)
    assert mu==F(3,2) and 2/mu-1==F(1,3)
    assert F(1,2)+F(4,3)*F(1,8)==F(2,3)
    assert F(1,2)+F(4,3)*F(1,5)==F(23,30)
    # min (b+b^-2) = 3/2^(2/3) > 47/25
    assert F(3)**3/4>F(47,25)**3
    assert F(6,5)*F(47,25)>2
    print("At launch, W/V^2=12. For mu/W=1/8, high-k slow root divided by K -> 1/3.")
    print("Bare squared speeds (T,L): 1/8,2/3 or 1/5,23/30.")


def growing():
    # Launch-side coefficients for the active example with delta=0.1.
    # h=sqrt(5), b'=h/26, K=.1*b', W'/V^2=-6*b'+3*K.
    Q=1.
    K=sqrt(5)/260
    W=12.
    nu=-57*K
    print("Frozen early coefficients with K=%.10f. Growth rates per conformal time."%K)
    print("k        bare pair      three fields    three/asymptotic      repaired (1/8) slow root")
    for k in (1,10,100,1000,10**4,10**6,10**9):
        def det(r,mu,third):
            H=W*r*r+nu*r+mu*k*k
            C=0.
            if third:
                H+=K*r-K*K/Q
                C=k*K*(1-2*K*r/(Q*(r*r+k*k)))
            pair=2*K*(k*k-r*r)/(r+K/Q)
            if not third:
                return H-pair
            return H*(H-pair)-C*C
        def root(mu,third):
            lo,hi=(.6*(2*K/W)**(1/3)*k**(2/3) if mu==0 else 0.),float(k)
            assert det(lo,mu,third)<0<det(hi,mu,third)
            for _ in range(130):
                mid=(lo+hi)/2
                if det(mid,mu,third)<=0:lo=mid
                else:hi=mid
            assert isfinite(hi)
            return (lo+hi)/2
        a=root(0.,False)
        b=root(0.,True)
        c=root(W/8,True)
        target=(2*K/W)**(1/3)*k**(2/3)
        print("%-10d %12.6g %16.6g %18.9f %24.11f"%(k,a,b,b/target,c))
    assert abs(b/target-1)<1e-6 and abs(c/K-1/3)<1e-8
    # The static high-k determinant is positive with the larger modulus.
    for k in (10,100,1000):
        assert det(0.,W/5,True)>0
    print("High-k asymptotic coefficient (2 K V^2/W)^(1/3) = %.10f."%(2*K/W)**(1/3))
    print("Slow limit for 1/8 = %.11f. A finite frozen rate is not a time-dependent growth theorem."%(K/3))


if __name__=="__main__":
    exact()
    growing()
