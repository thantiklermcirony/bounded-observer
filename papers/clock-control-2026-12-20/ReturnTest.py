"""Independent four-state propagation and rational bounds for ReturnTest.md."""
from fractions import Fraction as Q
from math import pi, sqrt, ceil, log2
from cmath import exp

def mat(f):
    return [[f(i,j) for j in range(4)] for i in range(4)]

def product(a,b):
    return mat(lambda i,j: sum(a[i][k]*b[k][j] for k in range(4)))

def evolution(h, t):
    # Scaling and squaring. No diagonalization or spectral roots.
    s = max(0,ceil(log2(8*t*max(sum(map(abs,row)) for row in h))))
    r = mat(lambda i,j: float(i == j))
    for n in range(18,0,-1):
        m = product(r,h)
        r = mat(lambda i,j: (i==j) - 1j*t*m[i][j]/(2**s*n))
    for _ in range(s):
        r = product(r,r)
    return r

def check(g, delta):
    # acutely detuned two-level environment, order 0g 1g 0e 1e
    h = [[.5,-.5,0,0],[-.5,.5,0,g],[0,0,.5+delta,-.5],[0,g,-.5,.5+delta]]
    h2 = product(h,h)
    gap = [h2[i][0]-h[i][0] for i in range(4)]
    assert gap == [0,0,0,-g/2]
    mid = evolution(h,pi)
    end = product(mid,mid)
    assert abs(sum(abs(row[0])**2 for row in end)-1) < 1e-8
    p = sum(abs(end[i][0]-(i==0))**2 for i in range(4))/4
    amp = mid[1][0].real
    assert amp >= 1-4*sqrt(p)-1e-8
    if delta > 0:
        t = 2*pi
        cap = g**2*(1+t*t*g*g)*(1+t*(.5+g))**2/(4*delta**2)
        assert p <= cap + 1e-9
    return p,amp

if __name__=='__main__':
    print('Dimensionless frequency 1. Numerical examples, not observations.')
    print('g    detuning   variance     dark         middle amplitude')
    for g in (1,2,4,8,16):
        p,amp = check(g,g**4)
        print('%2d   %8d   %6d       %.8f   % .7f' % (g,g**4,g*g,p,amp))
    for g in (0,.25,.75,1.5,3,5):
        for delta in (0,.0625,.5,1,2,3,20,200):
            check(g,delta)
    assert check(0,1)[0] < 1e-24
    # Exact return of bare clock at gap 2. Phase readout distinguishes it.
    c = exp(-1j*pi*(1+sqrt(3)))
    assert abs(abs(c)-1)<1e-14
    print('Uncentred constant shift: unit modulus, dark %.7f' % ((1-c.real)/2))
    pmax = Q(1,10000)
    mmin = 2*Q(24,25)**4
    assert mmin > Q(169,100)
    assert 4*Q(22,7)**2 < 40
    g2 = 4*pmax/(Q(169,100)**2/4-4*pmax*40)
    assert g2 < Q(241,10000)**2
    print('p <= 1e-4 gives midpoint occupation >= 0.9216')
    print('Integrated activity >= %.8f; band norm <= %.7f (rounded up)' %
          (mmin, ceil(sqrt(g2)*1e7)/1e7))
    print('Moment, propagation, stability, detuning and rational margin checks passed.')
