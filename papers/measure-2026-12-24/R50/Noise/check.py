"""Local Gaussian receiver bounds. Python stdlib + numpy, no mode cutoff in theorem."""
from fractions import Fraction as F
from statistics import NormalDist
from math import pi, erf, expm1, sqrt, log, cos
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions")

P=4.
target=.9991
Bneed=-log(4*target*(1-target))/2
Buse=NormalDist().inv_cdf(target)**2/2


def sign(B):
    return .5*(1+erf(sqrt(B)))


def upper(B):
    return .5*(1+sqrt(-expm1(-2*B)))


def bounds(r):
    C=pi**3*r**4/4
    err=51*r**4/(8*(1-2*r)**4)
    assert 0<err<1
    return C*(1-(pi*r)**2/3)**2,C/(1-err)


def analytic():
    assert 24*2+2*F(4,3)<51
    assert F(51,8)*F(1,2)**4<F(2,5)
    assert F(4,3)*F(22,7)*(F(1,4)+F(1,10))**3 < F(1,5)
    A=F(1,5)-F(2,7)+F(1,9)
    grad=10*(F(1,5)-F(1,7))
    assert grad/A==F(45,2)
    assert abs(upper(Bneed)-target) < 1e-14 and abs(sign(Buse)-target)<1e-14
    print("Global access. Homodyne sign and arbitrary quantum upper.")
    for label,scale in (('six',1),('one',1/6),('lab sum',1/12)):
        b=P*P*scale
        print("%-7s %.15f %.15f"%(label,sign(b),upper(b)))
    assert upper(P*P/6)<target
    print("Desired success %.4f. Required B >= %.9f, sufficient B = %.9f."%
          (target,Bneed,Buse))
    print("Radius  local lower  local upper  E necessary  E sufficient  concentrated E sufficient")
    for r in (.01,.025,.05,.1,.125,.2,.25):
        lo,hi=bounds(r)
        a,b=sign(P*P*lo),upper(P*P*hi)
        assert .5<a<b<1
        cheap=Buse*sqrt(22.5)/(4*pi*r)
        print("%5.3f  %.9f  %.9f  %11.5g  %12.6g  %10.6g"%(r,a,b,Bneed/(2*hi),
                                                             Buse/(2*lo),cheap))
        if r==.05:
            assert b<.52 and a>.515
    lo,hi=bounds(.05)
    for label,scale in (('one crest',1/3),('lab sum crest',1/6)):
        print("Radius .05, %-13s [%.8f, %.8f]"%(label,sign(P*P*lo*scale),
                                                      upper(P*P*hi*scale)))
    print("At R=.05 allowing concentration, energy necessary %.6f and sufficient %.6f."%
          (Bneed/(20*.05),Buse*sqrt(22.5)/(4*pi*.05)))
    print("Future-only central readout lower for R=.05: %.9f."%
          sign(P*P*cos(pi*.05)**2*bounds(.025)[0]))


def shell_weights(M):
    # Integer multiplicity of n_x^2+n_y^2+n_z^2. Boundaries included.
    n=np.arange(-M,M+1,dtype=np.int64)
    one=np.bincount(n*n)
    both=np.convolve(one,one)
    counts=np.zeros(M*M+1,dtype=np.int64)
    for i in range(M+1):
        counts[i*i:]+=both[:len(counts)-i*i]*(1+(i!=0))
    assert list(counts[:6])==[1,6,12,8,6,24]
    return counts


def radial(t,r):
    # Fourier coefficient of (r^2-|x|^2)_+ on a ball.
    return 8*pi*r**5*((3-t*t)*np.sin(t)-3*t*np.cos(t))/t**5


def test_smear():
    # A separate, non-optimal H^1 smear. Evaluate partial noise then bound omitted UV tail.
    M=80
    shells=shell_weights(M)
    n=np.sqrt(np.arange(1,len(shells)))
    print("Independent parabolic-smear check, shells |n|<=80 plus analytic tail.")
    for r in (.05,.10,.20,.25):
        FT=radial(2*pi*r*n,r)
        noise=float((shells[1:]*n)@(FT**2))
        tail=4*r**5/(5*pi*M)
        mass2=float(shells[1:]@(FT**2))+(8*pi*r**5/15)**2
        total2=32*pi*r**7/105
        assert 0<total2-mass2<=tail/M
        bmin=(P*FT[0])**2/(noise+tail)
        bmax=(P*FT[0])**2/noise
        assert bmin<bmax<P*P*bounds(r)[1]
        # Analytic transform vs direct ball integral in first shell.
        x,w=np.polynomial.legendre.leggauss(48)
        u=(x+1)*r/2
        f=2*pi*r*(w@(u*u*(r*r-u*u)*np.sinc(2*u)))
        assert abs(FT[0]/f-1)<1e-9
        print("R %.2f  sign score with tail bracketed: %.8f to %.8f"%
              (r,sign(bmin),sign(bmax)))


def torsion():
    # Radial integration of square-root profile. Substitute radius r sin a.
    v,w=np.polynomial.legendre.leggauss(48)
    a=(1+v)*pi/4
    weights=w*(pi/4)*np.sin(a)**2*np.cos(a)**2
    assert abs(weights.sum()-pi/16)<1e-14
    assert abs(weights@np.sin(a)**2/weights.sum()-.5)<1e-14
    for r in (.01,.025,.05,.1,.125,.2,.25):
        c=weights@np.sinc(2*r*np.sin(a))/weights.sum()
        assert 1>c>1-pi**2*r*r/3
        # Independent time smear with t = r sin(a), even in time.
        for n in (0,1,sqrt(2),sqrt(3),5,9):
            spatial=4*pi*pi*r**4*(weights@np.sinc(2*n*r*np.sin(a)))
            temporal=4*pi*pi*r**4/3*(w*(pi/4)*np.cos(a)**4)@np.cos(2*pi*n*r*np.sin(a))
            assert abs(temporal-spatial) < 1e-11*r**4
    print("Root profile mass, second moment and first-shell response passed.")
    print("42 spatial-vs-worldline transform checks passed.")


if __name__=='__main__':
    analytic()
    test_smear()
    torsion()
