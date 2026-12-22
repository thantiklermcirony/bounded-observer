"""Rational bounds in Quantum.md. No data files or physical trials."""
from fractions import Fraction as Q
from math import factorial as fac, isqrt


def atan(n, m):
    return sum(Q((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(m))


piL, piU = Q(314, 100), Q(22, 7)
assert piL < 16*atan(5, 8)-4*atan(239, 7)
assert 16*atan(5, 7)-4*atan(239, 8) < piU
scale = 10**18
rL = Q(isqrt(2*scale**2), scale)
rU = rL+Q(1, scale)
assert rL*rL < 2 < rU*rU


def enclosure(x, y):
    return Q((x*scale)//1, scale), Q(-((-y*scale)//1), scale)


def hyper(x, y, odd):
    """Positive arguments not exceeding two."""
    assert 0 <= x <= y <= 2
    def poly(q):
        return sum(q**j/fac(j) for j in range(odd, 40, 2))
    return enclosure(poly(x), poly(y)+2*Q(2**40, fac(40)))


def logpair(x, y):
    assert 1 <= x <= y < 3
    x, y = enclosure(x, y)
    def half(q):
        z = (q-1)/(q+1)
        return sum(z**j/j for j in range(1, 61, 2))
    return enclosure(2*half(x), 2*half(y)+4*Q(1, 2**61))


def FLRW(t):
    """a^2 and T for positive t. z = t sqrt(2)/5."""
    z = (t*rL/5, t*rU/5)
    c, d = hyper(*z, 0)
    s, v = hyper(*z, 1)
    x, y = enclosure(c+rL*s, d+rU*v)
    p, q = logpair(x/((1+rU*d+v)*(rU-1)), y/((1+rL*c+s)*(rL-1)))
    return x, y, 5*p/rU, 5*q/rL


def expansion():
    p, q = logpair(1+rL, 1+rU)
    assert Q(311, 100) < 5*p/rU < 5*q/rL < Q(16, 5)
    x0, x1 = Q(7, 2), Q(9, 2)
    a0, _, _, t0 = FLRW(x0)
    _, a1, t1, _ = FLRW(x1)
    assert a0 > 3 and a1 < Q(21, 10)**2
    assert t0 < Q(21, 10) and t1 > Q(223, 100)
    b0, _, s0, _ = FLRW(Q(79, 20))
    _, _, _, s1 = FLRW(Q(81, 20))
    assert b0 > Q(9, 5)**2 and Q(213, 100) < s0 < s1 < Q(220, 100)
    assert Q(1, 50)*(1-Q(1, 9)) > Q(1, 250)*Q(21, 10)**2
    assert Q(1, 50)*x1**2/2 < Q(21, 100)
    assert 1+Q(21, 100)*Q(13, 10) < Q(13, 10)
    assert Q(1, 10)+Q(21, 100)*Q(13, 10) < Q(38, 100)
    cap = (Q(1, 4)-Q(7, 40)**2)/(4*Q(33, 8))
    assert cap > Q(13, 1000)
    b = Q(1, 500*4096)
    low = b*Q(9,10)*(Q(9,5)**3)*Q(1,10)*piL/384*Q(13,1000)
    hi = b*Q(11,10)*Q(21,10)**3*piU/48*Q(38,100)
    assert low > Q(27,10**12) and hi < Q(13,10**8)
    # A smooth continuation of the wave potential through eta=0
    c, _ = hyper(rL/5,rU/5,0)
    _, s = hyper(rL/5,rU/5,1)
    assert c-rU*s > Q(3,5)
    assert Q(1,50)*(Q(25,9)-1) < Q(4,100)
    assert Q(8,100) < Q(3,8)**2-Q(4,100)
    assert Q(3,8) < 2*piL/16
    assert 3/Q(3,8) <= 8 and (1+x1*x1)/2 < 13
    assert (7*(1-Q(21,100)))**2 > 26
    assert piU/48 < Q(26,100)**2
    delta = b*Q(11,10)*Q(21,10)**3*Q(26,100)*7
    assert delta < Q(1,10**5)
    assert (Q(34,1000)+delta)**2 < Q(311,100)**2/8192
    assert (Q(38,1000)-delta)**2 > (1+Q(16,5)**2)/8192
    assert (hi/Q(34,1000))**2 < 2*piL*Q(16,10**7)**2
    # [Z,Pi_B(0)] / (i*hbar) and energy to identify opposite shifts
    coeff=Q(156,10000)
    assert Q(1,64)-2*delta > coeff
    e=(Q(98,100)*coeff)**2/(8*hi**2)
    assert e>1700000000 and hi**2*2*12288 < (Q(14,10000)*coeff)**2
    print('Expanding linear sector, b=1/500, spatial period 16')
    print('2.7e-11 < limiting mean per unit of initial amplitude < 1.3e-7')
    print('0.034 < limiting common standard deviation / sqrt(hbar) < 0.038')
    print('hbar=1, amplitude <= 1, limiting equal-prior accuracy < 0.5000016')
    print('99% from the common late mode alone requires initial zero momentum energy > 1.7e9 hbar^2/lambda^2')
    print('hbar=1, amplitude <= 1, initial momentum energy <= 12288 implies limiting accuracy < 0.5014')
    # Cross-check Resolution, section 4 using the independent time enclosure
    _, _, _, left = FLRW(Q(15,4))
    _, aa, right, _ = FLRW(Q(17,4))
    assert left < Q(21,10) and right > Q(223,100) and aa < 4
    assert 5*q/rL < Q(312,100)
    growth = 1/(1-Q(17,4)**2/100)
    assert Q(1,15)+growth/300 < Q(71,1000)
    sharp = Q(1,10**8)
    assert b*8*Q(1,2)*Q(102,100)*(piU/48)*Q(71,1000) < sharp
    assert (Q(49,100)*coeff/sharp)**2/2 > 290000000000
    assert sharp**2*2*12288 < (Q(101,10**6)*coeff)**2
    assert (sharp/Q(34,1000))**2 < 2*piL*Q(12,10**8)**2
    print('Combined bound using Resolution, section 4, slope < 1e-8')
    print('99% requires initial zero momentum energy > 2.9e11 hbar^2/lambda^2')
    print('At the stated unit scales and energy cap, accuracy < 0.500101')
    print('At the stated unit scales in the reference state, accuracy < 0.50000012')


def flat():
    # Switch shape and all-orders transfer
    g, H = Q(1,4), Q(4,5)
    signal = H-2*g*H**2/4
    assert signal == Q(18,25)
    alpha = 2*g*H/(1-g)
    assert sum(Q(21,10)**j/fac(j) for j in range(12)) > 8
    m1 = 3*piU/5
    m2 = Q(1,2)+Q(21,10)+m1
    variance = (Q(9,4)+alpha*m1+alpha**2*m2/2)/(4*piL**2)
    assert variance < Q(99,1000)
    assert variance+Q(1,100) < Q(1,9)
    source = 2250
    assert source*g*signal/(8*piU*12) > Q(4,3)
    assert 2500*g*signal/(8*piU*13) > Q(4,3)
    # Gaussian tail and readout energy
    assert sum(Q(8**j,fac(j)) for j in range(20))*4*Q(12,5) > 25000
    assert Q(12,5)**2 < 2*piL
    assert 3/(32*piL*Q(1,100)) < 3
    assert Q(33,5)**2 < 44
    gain = g*Q(16,9)*Q(9,40)*Q(3,40)/Q(3,8)
    assert gain == Q(1,50)
    assert 3*source**2/(8*piL) < 605000
    print('Flat compact switch, g=1/4, initial amplitude 2250')
    print('Read time 16 to 17, signed mean magnitude > 4/3, field variance < 0.099')
    print('Noisy sign readout error < 1/25000, readout field energy increase < 3')
    print('Input energy < 605000, absolute fractional coherent change <= 1/50')
    # Spontaneous particles. R is the support radius of the coupling.
    R = 10
    volume = 4*piU*R**3/3
    f0 = 1/(1-g)
    f1 = 2*g/(1-g)*2*f0
    f2 = 2*g/(1-g)*(Q(64,3)*f0+4*f1)
    low, high = H*f0, H*f2+4*f1+Q(64,3)*f0
    ev = g*g*volume*low*high/(2*piL**2)
    assert ev < 780
    r = Q(1,200)
    assert 1-(f0-1)-2*r*11 > Q(1,2)
    kernel = g*H*(4*piL*9**3/3)/(2*(2*piU)**3)
    assert kernel**2*(4*piL)**2*r**5/6 > Q(1,10**10)
    # Positive excitation energy relative to frozen operator at arbitrary time
    u = R/Q(14,10)*(2*f0+f1)
    assert Q(14,10)**2 < 2
    v = Q(16,3)*f0+Q(64,3)*f0+4*f1+f2
    assert g*g*volume*u*v/(2*piL**2)<29000
    print('Outgoing spontaneous energy between 1e-10 and 780')
    print('Frozen-Hamiltonian spontaneous excitation bound < 29000 at any switch time')


if __name__ == '__main__':
    expansion()
    flat()
