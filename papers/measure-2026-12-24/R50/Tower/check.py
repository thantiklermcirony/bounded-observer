"""Rational checks for the free scalar tower. Python 3 standard library.

All comparisons are exact. This checks constants and a finite reflection
identity. The differential equations and infinite sums are justified in prose.
"""
from fractions import Fraction as F
from math import factorial
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def atan_interval(n):
    # Positive input 1/n. The alternating sum ending negative is a lower bound.
    low = sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(6))
    return low, low+F(1,13*n**13)


a,b = atan_interval(5)
c,d = atan_interval(239)
# Machin's identity pi = 16 atan(1/5) - 4 atan(1/239).
pi_lo,pi_hi = F('3.14'),F('3.15')
assert pi_lo < 16*a-4*d < 16*b-4*c < pi_hi
eps = F('.00025')
D = [(F(a),F(b),F(h)) for a,b,h in
     [('0','.8005','.295'), ('.8005','1.0366475','-1')]]
E = [(F(a),F(b),F(h)) for a,b,h in
     [('1.038','1.7995','-1'), ('1.7995','3.1005','.615'),
      ('3.1005','3.139115','-1')]]


def jump_mass(bands):
    assert sum((b-a)*h for a,b,h in bands)==0
    assert all(0<=a<b<pi_lo-eps and abs(h)<=1 for a,b,h in bands)
    jump = abs(bands[-1][2])
    if bands[0][0] > 0:
        jump += abs(bands[0][2])
    for (_,b,h),(a,_,g) in zip(bands,bands[1:]):
        assert b==a
        jump += abs(g-h)
    return jump


def kernel_bounds():
    jD,jE = jump_mass(D),jump_mass(E)
    assert D[-1][1]+eps<E[0][0]-eps
    assert jD==F('2.295') and jE==F('5.23')
    assert all(any(abs(h)==1 and b-a>2*eps for a,b,h in bands)
               for bands in (D,E))
    C = F(35,32)
    assert 2*C*(1-F(3,3)+F(3,5)-F(1,7))==1
    variation = 2*C/eps
    assert variation==8750
    # Integral of |72t - 120t^3| on [0,1] split at t^2=3/5.
    def primitive(t2):
        return 36*t2-30*t2*t2
    third = 2*C*(2*primitive(F(3,5))-primitive(1))
    assert third==F(273,8)
    assert sum(F(10**k,factorial(k)) for k in range(11))>8750
    # H_8750 <= 1 + log(8750) < 11. The remaining sum contributes <=1.
    assert 2*jD*12/pi_lo<18 and 2*jE*12/pi_lo<40
    # Bound the cosine coefficient tail beyond M by integrating t^-4.
    M = 160000
    tail = 2*(jD+jE)*third/(3*pi_lo*(eps*M)**3)
    assert tail < F('.000852') < F('.001')
    print("Zero means, separated supports, jump sums", jD, jE)
    print("Kernel mass 1, variation", variation, "and scaled third derivative L1",third)
    print("L_D < 18, L_E < 40. M =", M, "gives at most", 12*M, "wave fields.")
    print("Combined tail at M below", tail, "< 0.000852.")


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def mirror_example():
    # Exact algebraic illustration. Two cosine coefficients per profile.
    # Initial velocity entries omit the common sqrt(2) V multiplier.
    U = (F(3,5),-F(4,5),0,0)
    W = (0,0,-F(5,13),F(12,13))
    assert dot(U,W)==0 and dot(U,U)==dot(W,W)==1
    rows = [(3,4,5,12), (-3,5,17,2), (13,8,0,-4), (4,6,-2,1)]
    for d,e in product((-1,1),repeat=2):
        def reflect(x):
            return tuple(a+(d-1)*dot(U,x)*b+(e-1)*dot(W,x)*c
                         for a,b,c in zip(x,U,W))
        r = reflect(rows[0])
        assert dot(U,r)==d*(F(9,5)-F(16,5))
        assert dot(W,r)==e*(-F(25,13)+F(144,13))
        for x,y in product(rows,repeat=2):
            assert dot(reflect(x),reflect(y))==dot(x,y)
    print("Finite reflection example passed all signs and 64 Gram comparisons.")


def scales():
    assert F('.79')**3 < F(1,2) < F('.8')**3
    assert pi_lo/(F('.21')/F('1.5'))>22
    assert pi_hi/(F('.2')/2)<32
    end = F('.14')
    assert 1+3*end+(3*end)**2/2>F(3,2)
    amp2 = 2*4800**2*(18**2+40**2)   # coefficient of q^4
    dh2 = F(32*amp2,4*10**24)
    assert dh2 < F('7.1e-13')
    delta = F('1e-12')
    assert 32*delta*end**2/2<F('3.2e-13')
    assert F('1.25993')**3>2
    assert F('1.25993')/(1-delta*end) < F('1.26')
    assert 1-F('.3')*(2+delta)/22 > F('.97')
    print("22 < w < 32. Squared expansion correction <=", dh2, "< 7.1e-13.")
    print("b < 1.26, 0 <= u-s < 3.2e-13 and B/b > 1 - 1e-12.")
    return delta


def timing(delta):
    R = F('.5')   # extrema for all 0<R<=1/2
    T = F('.6')*R
    assert 16*(F(1,3)-F(1,2)+F(1,5))*T == F('.32')*R
    assert R+T < D[0][1]-eps
    assert E[1][0]+eps < F('2.6')-T-R-delta
    assert F('2.6')+R < E[1][1]-eps
    early = 1200*D[0][2]*F('.97')**2
    late = 1200*((1+E[1][2])/F('1.26')-1)
    for t,first,last in [(F(0),F('333.07'),338),
                         (F('.001'),F('331.54'),F('336.55'))]:
        f = (early-1200*t)*(1-delta)/(1+t)
        g = (late-1200*t)*(1-delta)/(1+t)
        assert f>first>330 and g>last>330
        print("Tail allowance", t, "gives signed scaled record bounds >", first, "and >", last)
        print("  Exact lower bounds", f, g)


if __name__=='__main__':
    kernel_bounds()
    mirror_example()
    timing(scales())
