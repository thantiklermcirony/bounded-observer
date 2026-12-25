"""Finite-clock design bounds and a small independent rotor evolution."""
from cmath import exp
from fractions import Fraction as F
from math import ceil, cos, pi, sin, sqrt


def ceil_log2(n):
    return (n - 1).bit_length()


def design(r):
    # epsilon = 1/r. Integer/rational inequalities use e<pi<22/7.
    p = 1024
    j = 25*p
    m = ceil_log2((24*p*r)**2)
    g = 4 + (m+2)//3
    ell = F(768768*16, 36*35)
    assert F(22*m, 7*12)+ell/(3*p) < g
    assert F(22, 7) < g
    assert 2**m >= (24*p*r)**2
    s = j*g
    b = 12*s
    n = ceil_log2(96*b*r)
    k = 32*j*sum(F(1, i) for i in range(1, n+1))
    d = ceil(2*k*(s+2*n))
    c = d+ceil(F(4*s, 3))+1
    assert d >= 2*k*(s+2*n)
    assert 2**n >= 96*b*r
    assert (c-d)*3 > 4*s
    assert F(5, 12*r)+F(4*b*6, 2**n) < F(1, r)
    assert F(6, 2**n) < F(1, 2)
    print('epsilon=1/%d M=%d G=%d N=%d D=%d C=%d' % (r, m, g, n, d, c))
    print('bus levels', 2*m+3, 'clock levels', 2*d+1,
          'exposure <=', 2*b, 'energy <', 6*c, 'pi')


def sinc(x):
    return sin(x)/x if x else 1.0


def box_transform(mode, width, n):
    # Integral of the periodic convolved profile against exp(-i*pi*m*x).
    u = pi*mode*width/2
    h = sum(1/i for i in range(1, n+1))
    y = sinc(u)
    for i in range(1, n+1):
        y *= sinc(u/(i*h))
    return y


def norm(v):
    return sqrt(sum(abs(x)**2 for x in v))


def toy(d):
    # Two noncommuting gates on one clock. This is a small test, with
    # truncations deliberately much smaller than the rigorous design.
    n, j = 5, 2
    a, b = .62, -.77
    modes = range(-d, d+1)
    size = len(modes)
    init = [box_transform(m, 1/(16*j), n) for m in modes]
    scale = norm(init)
    init = [v/scale for v in init]
    z = init+[0j]*size
    # w1 multiplies X, w2 multiplies Z, in increasing order of position.
    def matrix(center, weight):
        coeff = {m: weight*box_transform(m, 1/(4*j), n)
                 *exp(-1j*pi*m*center)/2 for m in range(-2*d, 2*d+1)}
        return [[coeff[m-k] for k in modes] for m in modes]
    x = matrix(.25, a)
    zed = matrix(.75, b)
    # Shift by pi*C suppressed. It has phase one after a complete cycle.
    h = []
    for i, m in enumerate(modes):
        row = zed[i].copy()
        row[i] += pi*m
        h.append(row+x[i])
    for i, m in enumerate(modes):
        row = [-v for v in zed[i]]
        row[i] += pi*m
        h.append(x[i]+row)
    assert max(abs(h[i][k]-h[k][i].conjugate()) for i in range(2*size)
               for k in range(2*size)) < 1e-12
    steps = ceil(2*(pi*d+4*j*max(abs(a), abs(b))))
    # At most unit norm per step. Taylor tail below e/21! per step
    # before floating-point rounding.
    for _ in range(steps):
        v = z
        for order in range(20, 0, -1):
            fac = -2j/(steps*order)
            v = [u + fac*sum(w*y for w, y in zip(row, v))
                 for u, row in zip(z, h)]
        z = v
    assert abs(norm(z)-1) < 1e-10
    aim = [exp(-1j*b)*cos(a)*t for t in init]
    aim += [-1j*exp(1j*b)*sin(a)*t for t in init]
    return norm([u-v for u, v in zip(z, aim)])


for r in [1000, 1000000]:
    design(r)
small, larger = toy(12), toy(24)
print('Two-gate pilot, D=12 and 24, vector errors %.5f and %.5f' % (small, larger))
assert 0 < larger < small
print('PASS')
