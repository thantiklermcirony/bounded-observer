"""Linear pointer with a compact blank. Units L=Gamma=hbar=1. Final sign test."""
from math import pi,cos,sqrt,log
from scipy.special import ndtri,ndtr
from scipy.optimize import brentq
from scipy.integrate import quad
from cycle import optimize
from meter import terminal,sampler,G0
import meter
Q,_,_,track,_,_=optimize()
meter.Q=Q
cut=.04
C,G,norm=sampler(cut)
sig=sqrt(G/(4*pi))
print('error  m     change      added_k       area      area/log(1/error)')
for m in (1.,2.):
    varP=(pi/(2*m))**2
    equiv=2*sqrt(varP)
    def miss(d):
        return quad(lambda t:cos(pi*t/2)**2*ndtr((-d-m*t)/sig),
                    -1.,1.,epsabs=1.e-55,epsrel=1.e-10)[0]
    for error in [.01,.001,.0001,.00001,1.e-12,1.e-40]:
        z=-ndtri(error)
        D=brentq(lambda d:miss(d)-error,sig*z,sig*z+m,xtol=1.e-13)
        assert abs(miss(D)/error-1)<2.e-8
        base=D/Q
        def f(R):return terminal(R,cut,C,equiv,D,track)-.5
        upper=base*1.5
        while f(upper)<0:upper*=1.25
        R=brentq(f,base,upper)
        assert abs(terminal(R,cut,C,equiv,D,track,tol=1.e-11)-.5)<1.e-7
        assert R**2 > G0*z*z/(4*pi*Q**2)
        print('%.0e %.1f %.7f %.6f %.7f %.6f'%(error,m,D,norm*varP/4,R*R,R*R/log(1/error)))
print('fixed sampler limiting coefficient %.9f'%(G/(2*pi*Q**2)))
