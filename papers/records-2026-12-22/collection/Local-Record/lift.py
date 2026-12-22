"""Rational checks of classical waveform and clock inequalities, plus a filter diagnostic."""
from fractions import Fraction as Q
from math import pi
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import jv, yv

def upper_exp(x):
    assert 0 <= x < 1
    p = total = Q(1)
    for j in range(1, 19):
        p *= x/j
        total += p
    return total + p*x/(19-x)

def log_interval(x):
    # Reduce x > 0 to 1 <= x < 2. Sum the positive atanh series.
    x = Q(x)
    assert x > 0
    if x < 1:
        a, b = log_interval(1/x)
        return -b, -a
    def bounds(t):
        z = (t-1)/(t+1)
        s = sum(2*z**j/j for j in range(1, 28, 2))
        return s, s+2*z**29/(29*(1-z*z))
    m = 0
    while x >= 2:
        x /= 2
        m += 1
    a,b = bounds(x)
    u,v = bounds(Q(2))
    return a+m*u,b+m*v

def check():
    P = Q('3.14160')
    k = 10**12
    a = Q('.41')
    assert (3*P/40)**2*3 < a*a
    assert 630*sum(Q((-1)**j*c,5+j) for j,c in enumerate([1,4,6,4,1])) == 1
    assert 630*1500 < 5000*256
    d = Q('2.3e-8')
    m, M = log_interval(8)
    assert m > Q('2.079')
    c = upper_exp(a*(M+Q('.007')))
    assert 80**2*c < 125**2
    assert 1600*c < 3800
    assert 7*a*125**2/(2*k) < d
    assert Q('1.02')**2 > Q(26,25) and 2*3800/Q('3.14') < 50**2
    err = a*d*Q('1.02')*50*49/2
    assert err < Q('.000012')
    assert (P/3)*(1+Q('1.415')/16)**2*8*2*3800 < 275**2
    assert (P**2/3)*(1+Q('1.415')/16)**2 < Q('2.1')**2
    print('Write: Z < 125, energy without area factor < 3800, clock derivatives within 2.3e-8.')
    print('Mean write error < %.9f, nonconstant amplitude < 275/sqrt(t).'%float(err))
    A, B = 99999, 101600
    n = B-A
    pre = Q('2.1e-6')
    assert (7+8*log_interval(Q(A,8))[1]+Q('2.1'))*d < pre
    assert log_interval(Q(A,100000))[1] < -pre
    assert m-7*d-Q('2.1')*d > 2
    lo,hi = Q('9.7e-6'),Q('1.02e-5')
    assert 1/Q(B)-Q('1e-7') > lo
    assert 1/Q(A)+Q('1e-7') < hi
    force = Q('1.1e-8')
    assert 100*Q('1.001')*hi**2 < force
    chiforce = (Q('5e-7')*hi**2 + Q('2e-10')*(126+Q('2e-5'))*hi)/Q('.999')
    assert chiforce < Q('2.6e-13')
    assert force*n < Q('1.77e-5')
    assert force*n*n/2 < Q('.015')
    assert 125+force*n < Q('125.001')
    assert d+n*chiforce < Q('2.4e-8')
    tol = Q('.000041')
    assert pre+n*Q('2.4e-8') < tol
    assert force*Q('.015')*n*n/2 < Q('.00022')
    assert (6/P-Q('.000012')-Q('.00022')-1)**2 * A > 275**2
    assert 6/P-Q('.000012')-Q('.00022') > 1
    print('Gate: clock source < 2.6e-13, clock offset < 0.000041, receiver perturbation < 0.00022.')
    for t,lower,upper in [(100110,'.001','.012'),(101200,'.001','.012'),
                          (101500,'.014','.015'),(101600,'.0158','.016')]:
        x,y = log_interval(Q(t,100000))
        assert x-tol > Q(lower) and y+tol < Q(upper)
        print('t=%d gate coordinate in (%.7f, %.7f)'%(t,float(x-tol-Q('1e-7')),float(y+tol+Q('1e-7'))))
    assert 1-Q('.015')**2/2 > Q('.999')
    # e^2 > 7, so H(1)>7/8.
    assert 1+2+2+Q(8,6)+Q(16,24)+Q(32,120) > 7
    fmin = Q('8.2e-9')
    assert 100*Q('.999')**2*Q(7,8)*lo**2 > fmin
    strong = 1090*fmin - n*Q('2e-5')/A
    weak = n*force/8
    assert strong > Q('8.6e-6') and weak < Q('2.21e-6')
    assert Q('8.6e-6')/hi > Q('.84') and Q('2.21e-6')/lo < Q('.23')
    assert Q('.84')-Q('.29') > Q('.53') > Q('.23')+Q('.29')
    assert Q('.0005')*Q('.29') == Q('.000145')
    assert Q('.0158')-Q('2.1')*Q('2.4e-8') > Q('.014')
    assert B*Q('2.4e-8') < 1
    print('Output: s=-1 above %.6f, s=+1 below %.6f, 0.29 read error tolerated.'%
          (float(strong/hi),float(weak/lo)))

    efree = (1+Q(1,16))**2*(1+Q('1.415')/16)**2*8*3800
    assert efree < 41000 and 800/(Q('3.14')*8)<32
    assert force*Q('.015')*n<Q('2.65e-7')
    corr = B*P*(Q('1.77e-5')**2+Q('2.65e-7')**2)/2
    assert corr < Q('.000051')
    assert 41032<203**2 and (203+Q('.008'))**2<42000
    eta = Q('2.4e-8')
    sig = Q('1.22e-8')
    assert Q('3e-10')/4+Q('1.00001')*(eta/2+B*eta**2/4)<sig
    assert (B+P)*(sig+42000/(2*k*Q('3.14')))<Q('.002')
    print('All fields through t = 101600: absolute log lapse below 0.002.')

def filter_test():
    # Spherical averaging of both independent radial mode solutions.
    c = 11.25
    z,w = leggauss(144)
    ang = np.arange(288)*2*pi/288
    r = np.sqrt(1-z[:,None]**2)
    t = np.hypot(c+pi*r*np.cos(ang),pi*r*np.sin(ang))
    assert t.min()>8 and t.max()<15
    assert abs(np.dot(w,np.ones_like(z))/2-1) < 1.e-13
    assert abs(np.dot(w,np.log(t).mean(axis=1))/2-np.log(c)) < 1.e-13
    for n in [1,2,3,6,11,23,32]:
        for fun in [jv,yv]:
            assert abs(np.dot(w,fun(0,n*t).mean(axis=1))/2)<1.e-12
    print('Positive spherical filter: constant, log and 14 nonconstant radial tests passed.')

if __name__ == '__main__':
    check()
    filter_test()
