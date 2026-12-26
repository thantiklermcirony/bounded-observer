"""Positive half-grid check and certified upper tail for the square control."""
import numpy as np
from math import pi,exp,sinh,sqrt
from scipy.integrate import quad
# H(k)^2 = a^2 sin^2(T sqrt(k^2+a))/(k^2+a) in modulus.
for T,a in [(1.,1.),(1.4,.3),(.75,2.5)]:
    M=T*a
    D=2*a
    kappa=M
    A=T*kappa*M*M/(4*sinh(2*kappa*T))
    def tail(N):
        return (D/2+M*M*exp(M*T/(pi*(N+.5))))**2*T*T/(pi*pi*N)
    N=1
    while tail(N)>A/2:N+=1
    k=(.5+np.arange(300000))*pi/T
    H2=a*a*np.sin(T*np.sqrt(k*k+a))**2/(k*k+a)
    S=H2.sum()
    assert H2[:N].sum()>=A-tail(N)
    assert H2[N:].sum()<=tail(N)
    b=sqrt((A-tail(N))/N)/(2*k[N-1])
    measured=np.max(np.sqrt(H2[:N])/(2*k[:N]))
    assert measured>=b
    # Compare to an independent finite-band quadrature plus rigorous
    # tail envelopes. The reported densities are numerical estimates.
    limit=1200/T
    def integrand(k):
        return a*a*np.sin(T*sqrt(k*k+a))**2/(k*k+a)
    integ,err=quad(integrand,0,limit,limit=1600,epsabs=1e-11,epsrel=1e-11)
    assert integ-err < (S+tail(len(k)))*pi/T
    assert S*pi/T < integ+err+a*a/limit
    print('T %.2f height %.2f N %d  certified peak >= %.6g  found %.7f'%(T,a,N,b,measured))
    print('  count density %.7f  rigorous sample truncation budget %.2g'%(S/(8*pi*T),tail(len(k))/(8*pi*T)))
