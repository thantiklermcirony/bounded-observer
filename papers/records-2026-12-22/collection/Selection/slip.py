"""Free-fall velocities, density on a common clock and the initial-velocity alternative."""
from shell import state, B, growth
from fractions import Fraction as F
from scipy.integrate import quad
from math import sqrt, log, exp
Y=10600
cold=lambda y:growth.E(1/y)
def integral(y):
    return quad(lambda t:2*t**3/cold(t*t),sqrt(y),sqrt(Y),epsabs=1e-11,epsrel=1e-12)[0]
def motion(y):
    d,v,_=state(-log(y))
    S=integral(y)/integral(1)
    s=y*y/cold(y)/integral(1)
    return [float(y),float(S),float(s),float(d),float(v),float(v/(d+B)),float((v+B*s)/(d+B*S))]
def controls():
    # Rational upward envelopes using Attractor and Structure/Velocity
    A,C=F('.00080594'),F('.00034124')
    b=6400
    u=F('1e-9')
    E=F('4.4e-7')
    rho=F('3.6e-6')
    eta=F('4.3e-6')
    lo=F('1.0')-8*E
    hi=F('1.0')+8*E
    assert lo*(1+rho)>=1 and hi*(1-rho)<=1 and hi/lo<(1+rho)**2
    assert (1+eta)*lo*(1-F('1.5')*E)>1 and (1-eta)*hi*(1+F('1.5')*E)<1
    assert F(2,3)**2*(1+A/C)<F('1.23')**2
    for y,x in [(1,F('1.7e-6')),(3,F('5.1e-6'))]:
        assert (A+hi*C*y**3)<x**2*(A+lo*C*Y**3)
    t=F('1.01')*u*(1+2*b)
    assert t<F('1.30e-5')
    assert 1+F('.4')*t<F('1.001')
    ep=3*u+11*E
    ew=F('.7')*rho+F('1.23')*(1+rho)*ep
    assert ew<F('8.5e-6')
    eW=ew+3*u*b
    assert eW<F('.000028')
    lateW=ew+F('5.1e-6')*(3*u*b+b*F(3,Y)+F('1.001'))
    po=3*u+11*F('4e-13')+(1+3*u)*b*F('1.7e-6')/Y
    assert po<F('1.04e-6')
    floor=F('.3')-po
    assert floor>F('.29999')
    vel=(lateW/F('.4')+po/F('.3'))/(1-po/F('.3'))
    assert (1+rho)*(1+vel)<1+F('7e-5')
    mix=lambda x:(1+x)*(1+rho)*(1+3*u)-1
    em=(1+eta)*ep+eta*F('.6')+mix(eta)*F(b,Y)
    ej=F(3,2)*((1+rho)*ew+rho*F('.7'))+mix(rho)*F(b,Y)
    assert em<F('1.3e-5') and ej<F('2.2e-5')
    L=F(2,3)/C
    err=(2*em+ej+6*t/L)/floor
    assert err<F('.00017')
    assert 3*(1+rho)/Y/floor*F('1.001')+err<F('.00112')
    print('Cold and oscillatory comparisons for k0<=30. Bounds in paper units.')
    print('W base %.10g W uniform %.10g W late with slip %.10g P final %.10g'%tuple(map(float,(ew,eW,lateW,po))))
    print('M endpoint %.10g K integral %.10g combined tracer error %.10g for k0>=1'%tuple(map(float,(em,ej,err))))
def main():
    controls()
    print('Smooth background. B %.5f. H_i %.8f  integral %.8f'%(B,cold(Y),integral(1)))
    f=B*Y/integral(1)
    print('Required initial peculiar speed RMS per unit present phase RMS = %.8f / k0'%f)
    print('y       S          dS/dN      D           v          beta-tag    beta-slip    fractional difference')
    for y in (1,1.38,1.51,1.61,2,3,10,100,1060,10600):
        row=motion(y)
        print('%7.2f  %.8f %.8f %.8f %.8f %.8f   %.8f    % .6f'%tuple(row+[row[-1]/row[-2]-1]))
        test=quad(lambda v:v/cold(v),y,Y,epsabs=1e-9,epsrel=1e-12)[0]
        assert abs(integral(y)-test)<1e-7
    for y in (1.38,1.61,3,10,100):
        h=1e-4
        assert abs((motion(y*exp(-h))[1]-motion(y*exp(h))[1])/(2*h)-motion(y)[2])<2e-9
    print('Dimensionless initial W offset / growing amplitude at p_today=%.8f: %.4f'%
          (.6*growth.growing(1)[0],B*2/(3*growth.C)*(.6*growth.growing(1)[0])*cold(Y)/integral(1)))
def calibrated(y):
    _,S0,s0,d0,v0,b0,_=motion(1.38)
    alt=B/(S0-s0/b0)
    _,S,s,d,v,b,r=motion(y)
    val=(v+alt*s)/(d+alt*S)
    return [float(y),float(alt),float(b),float(val),float(val/b-1),float(S-s/b)]
def refit():
    print('Matched beta at z=0.38 instead. y  B_slip  beta_tag  beta_motion  relative difference  lever')
    for y in (1,1.38,1.51,1.61,2,3,10):
        z=calibrated(y)
        print('%4.2f %.7f %.7f %.7f % .7f % .7f'%tuple(z))
    assert abs(calibrated(1.38)[4])<1e-12
if __name__=='__main__':
    main()
    refit()
