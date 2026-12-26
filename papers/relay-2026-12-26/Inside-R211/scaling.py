"""Independent response checks for Growth and Impulse, synthetic spectra."""
import numpy as np
from math import pi,cosh,sinh,exp,log
from scipy.integrate import quad

# Integrate over polar angle after doing the radial Laplace integral.
# Compare to elementary formulas at a range of boosts and scales.
def relative(power,r):
    return quad(lambda u:(cosh(r)-u*sinh(r))**(-power),-1.,1.,
                epsabs=1e-11,epsrel=1e-11)[0]/2
for r in np.linspace(-3.,3.,61):
    assert abs(relative(2,r)-1)<1e-11
    deriv=(4*cosh(r)**2-1)/3
    assert abs(relative(4,r)/deriv-1)<1e-11
print('122 angular integrals agree with rest scalar and time derivative formulas.')
for r in [.25,.5,.75,1.,1.5,2.,3.,4.]:
    # Angular comparison kernel with Z(tv)=t^(-beta). For beta=2 the
    # angular integral is exactly 1. At 4 it has quadratic boost growth.
    for beta in [1.,1.5,2.,2.5,3.,3.5,4.]:
        sm=quad(lambda z:exp((1-beta)*z),-r,r)[0]/(2*sinh(r))
        if beta==1:assert abs(sm-r/sinh(r))<1e-10
        else:assert abs(sm-sinh((beta-1)*r)/((beta-1)*sinh(r)))<1e-9
        if beta==4:assert abs(sm/(exp(2*r))-(1+exp(-2*r)+exp(-4*r))/3)<1e-12
print('56 angular upper bounds agree with scaled Laplace integrals.')

# Smooth Gaussian pulse for a scaling check. The theorem also applies to
# Schwartz pulses here since only nonzero mean and fast Fourier decay enter.
# |fhat(p/R)|^2 = exp(-(E^2+|k|^2)/R^2).
def energy(R,kind):
    def radial(E):
        if kind=='bulk':
            # Uniform cone, |k|/E = u.
            return 4*pi*E**4*quad(lambda u:u*u*exp(-(1+u*u)*(E/R)**2),0,1)[0]
        return 2*pi*E**(2+2*(kind=='derivative'))*exp(-2*(E/R)**2)
    return quad(radial,0,10*R,epsabs=1e-10,epsrel=1e-11)[0]/R**3
print('resolution      massless         derivative        bulk cone')
kinds=['massless','derivative','bulk']
base=np.array([energy(1,k) for k in kinds])
for R in [1,2,4,8,16,32]:
    val=np.array([energy(R,k) for k in kinds])
    assert max(abs(val/(base*[1,R*R,R*R])-1))<1e-10
    print('%8d        %10.6f       %10.6f       %10.6f'% (R,*val))
print('Quadratic growth permits both an invariant and a directional response.')
