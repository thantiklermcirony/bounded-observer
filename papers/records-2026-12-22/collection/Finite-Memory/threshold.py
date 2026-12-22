"""Single quadrature, nonlinear rotation. Units Gamma=hbar=L=1."""
from math import pi,log,log1p,atan,cos,sqrt,exp
from scipy.integrate import quad
from scipy.special import ndtr,ndtri
from scipy.optimize import brentq
from meter import terminal,G0,sampler
from cycle import optimize
import meter

def rotation(z):
    if z<=-1:return 0.
    if z>=1:return pi/2
    return pi/4*(1+1.5*z-.5*z**3)

def response(D,sig,m):
    def weight(z):
        return m*exp(-.5*((m*z-D)/sig)**2)/(sig*sqrt(2*pi))
    def avg(fn):
        return quad(lambda t:weight(t)*fn(t),-1,1,epsabs=1.e-60,epsrel=5.e-12)[0]
    loss=ndtr((-m-D)/sig)+avg(lambda t:cos(rotation(t))**2)
    recoil=avg(lambda t:(3*pi*(1-t*t)/(8*m))**2)
    return loss,recoil

def example(error,m,cut,data):
    C,G,norm=data
    sig=sqrt(G/(4*pi))
    z=-ndtri(error)
    D=brentq(lambda d:response(d,sig,m)[0]-error,sig*z,sig*z+2*m,xtol=2.e-13)
    loss,rec=response(D,sig,m)
    assert abs(loss/error-1)<2.e-8
    assert abs(response(-D,sig,m)[1]-rec)<1.e-12
    assert abs(1-response(-D,sig,m)[0]-loss)<1.e-12
    assert sig*z<D<sig*z+m
    assert G>G0
    e=2*sqrt(rec)
    start=D/Q
    def f(R):return terminal(R,cut,C,e,D,track,tol=2.e-11)-.5
    top=1.1*start
    while f(top)<0:top*=1.2
    R=brentq(f,.99999*start,top)
    assert abs(f(R))<2.e-8
    base=G0*z*z/(4*pi*Q*Q)
    anyreader=pi/6*(-log(4*error*(1-error)))
    assert anyreader<base<R*R+1.e-6
    t=-log1p(-2*error)
    lin=G0*(pi/2-2*atan(sqrt(error/(1-error))))**2/(8*pi*Q*Q*t)
    assert R**2<lin or error>=.01
    return D,norm*rec/4,R*R,base,anyreader

if __name__=='__main__':
    Q,_,_,track,_,_=optimize()
    meter.Q=Q
    print('log error coefficient %.9f, any-reader lower coefficient %.9f'%(G0/(2*pi*Q**2),pi/6))
    print('error  halfwidth  cut   change    added_k     area      quadrature_lb  any_lb    area/log(1/err)')
    for cut,errors in [(.04,(.1,.01,.001)),(.01,(1.e-4,1.e-5,1.e-8)),(.002,(1.e-12,1.e-24,1.e-40))]:
        data=sampler(cut)
        for err in errors:
            m=.4 if err==.1 else .12
            D,K,A,lo,anylo=example(err,m,cut,data)
            print('%.0e %.4f %.4f %.8f %.6g %.7f %.7f %.7f %.7f'%(
                    err,m,cut,D,K,A,lo,anylo,A/log(1/err)))
    print('Transition width test at fixed error 1e-3, cut .04')
    data=sampler(.04)
    for m in (.12,.02,.005,.001):
        D,K,A,lo,anylo=example(.001,m,.04,data)
        print('halfwidth %.4f change %.7f K_add %.7f area %.6f'%(m,D,K,A))
