"""R147. Independent finite-chain, continuum and spatial-window tests."""
from math import pi, exp, sqrt, log, sin, ceil
import warnings
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad, IntegrationWarning
from scipy.linalg import eigh_tridiagonal
from scipy.special import j1
from fractions import Fraction as F

warnings.simplefilter('error', IntegrationWarning)

def amplitude(g, t):
    """Exact density in relative energy s. Dimensionless t = b p T."""
    assert 0 < g <= 1
    def D(s):
        return g*g*sqrt(max(0,4-s*s))/(pi*((1-g*g)*s*s + g**4))
    # Geometric split resolves the peak. The cosine weight handles long times.
    x = 0.
    total = 0.
    while x < 2:
        y = min(2, max(2*x, g*g))
        v, err = quad(D, x, y, limit=150, epsabs=1e-12, epsrel=1e-11,
                      weight='cos', wvar=t)
        assert err < 5e-10
        total += v
        x = y
    return total

def spectral_checks():
    n = 320
    tests = 0
    for g in (1., .9, .7, .4, .2, .1, .04, .01):
        H = np.ones(n-1)
        H[0] = g
        eig, U = eigh_tridiagonal(np.zeros(n), H)
        assert -2 < eig.min() and eig.max() < 2
        for t in (0., .1, 1., 3., 10., 40., 90.):
            finite = U[0]**2 @ np.exp(-1j*t*eig)
            m = amplitude(g,t)
            assert abs(finite - m) < 2e-10
            if g == 1 and t:
                assert abs(m-j1(2*t)/t) < 2e-10
            tests += 1
    print(tests, 'direct chain / continuum comparisons at tolerance 2e-10')
    for i in range(1,21):
        p = F(i,20)
        for j in range(-12,13):
            c = F(j,12)
            r = (2+c)/4
            assert p*(1+r)-p*r == p
            assert F(2,3)*p*(1+2*r) == F(4,3)*p+p*c/3
    print('500 exact pair energy and momentum checks')

def scale_checks():
    print('\nAmplitude after removing ballistic phase, g=p')
    print('  ell     q=0.25      q=0.5        q=1        q=2')
    for ell in (4,8,16,32,64):
        vals = []
        for q in (.25,.5,1,2):
            p = q/ell
            m = amplitude(p, q*ell**2)
            assert abs(m) <= min(1,2/(pi*q**3))+2e-9
            assert abs(m-exp(-q**3)) <= 2*p*p/(1-p*p)+2e-9
            if q >= 16/ell**2:
                assert 1-m*m >= min(q**3,1)/4-2e-9
            vals.append(m)
        print('%5d'%ell, *['%10.6f'%v for v in vals])
    print('limit', *['%10.6f'%exp(-q**3) for q in (.25,.5,1,2)])
    print('\nFixed p=1/4. Amplitude squared and upper bound.')
    for t in (1,10,100,1000):
        prob = amplitude(.25,t)**2
        bound = min(1,(32/(pi*t))**2)
        assert prob <= bound+1e-10
        print('%5d  %.9f  %.9f'%(t,prob,bound))

def trial(n, ell, W):
    # q in [W,2W]. Interval length C, in units of ell. Integrate over
    # position analytically by using the Fourier kernel of this interval.
    x,w = leggauss(n)
    q = W*(1.5 + .5*x)
    G = np.sqrt(2/W)*np.sin(pi*(q/W-1))
    dq = w*W/2
    assert abs(dq @ (G**2)-1) < 2e-12
    m = np.array([amplitude(a/ell, a*ell**2) for a in q])
    C = 16/W
    K = (C/(2*pi))*np.sinc(C*(q[:,None]-q[None,:])/(2*pi))
    def prob(f):
        return (dq*f) @ K @ (dq*f)
    init, survival, hit = prob(G), dq @ ((m*G)**2), prob(m*G)
    assert 0 <= hit <= survival+1e-11 <= 1+2e-11
    assert 0 < init < 1
    return np.array([init, survival, hit])

def window_checks():
    print('\nT=196608, ell=32. One bare particle. Equal length intervals.')
    print(' width L     initial    survives    received    upper bound with g=1')
    for j in range(4):
        W = .5**(j+1)
        z = trial(340,32,W)
        assert np.max(abs(z-trial(460,32,W))) < 1e-9
        fixed = (2/(pi*W*32**2))**2
        print('%8d   '%(16*32/W), *['%10.7f'%k for k in z], ' %.3e'%fixed)

def log_checks():
    for C in (8, 64, 512, 4096, 32768, 2**20):
        n = ceil(3*log(C))
        sinc = lambda z: (sin(z)/z if z else 1.)**(2*n)
        mid = quad(sinc,0,2,epsabs=1e-15)[0]
        tail = quad(sinc,2,12,epsabs=1e-35)[0]
        upper = (tail+12.**(1-2*n)/(2*n-1))/mid
        assert upper <= 2*(3/5)**(2*n)/(2*n-1) <= 2/C**3
    print('Six sinc packet concentration checks')

if __name__=='__main__':
    spectral_checks()
    scale_checks()
    window_checks()
    log_checks()
