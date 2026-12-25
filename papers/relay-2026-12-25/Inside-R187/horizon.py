"""Exact rational certificates for Horizon.md. Python standard library."""
from fractions import Fraction as F
from math import comb, isqrt


def root(x, places=25):
    unit = 10**places
    k = isqrt(x.numerator*unit**2//x.denominator)
    return F(k, unit), F(k+1, unit)


def show(pair, places=10):
    a, b = pair
    assert 0 <= a <= b
    unit = 10**places
    def fmt(k):
        return f"{k//unit}.{k%unit:0{places}d}"
    return "[" + fmt(a*unit//1) + ", " + fmt(-(-b*unit//1)) + "]"


def atan(q):
    s = sum(F((-1)**n,(2*n+1)*q**(2*n+1)) for n in range(25))
    return s-F(1, 51*q**51), s


a, b = atan(5)
c, d = atan(239)
PL, PH = 16*a-4*d, 16*b-4*c
assert F("3.14159") < PL < PH < F(22, 7)


def cone():
    # C = 2 sqrt(2/3) integral_0^1 (1+(2u^4-1)/3)^(-1/2) du
    n = 45
    s = F(0)
    for j in range(n):
        coeff = F((-1)**j*comb(2*j, j), 4**j)
        moment = sum(F(comb(j,k)*2**k*(-1)**(j-k), 4*k+1)
                     for k in range(j+1))/3**j
        s += coeff * moment
    tail = F(3, 2)*F(1, 3)**n
    a, b = root(F(2, 3))
    CL, CH = 2*a*(s-tail), 2*b*(s+tail)
    assert F("1.8540") < CL < CH < F("1.8541")
    print("Conformal integral C", show((CL, CH), 14))

    def shape(z):
        return 4*z**3/3 - 2*(z-F(1,2))**2*(2*z+F(1,2))
    lo, hi = F(1,2), F(2,3)
    target = F(2,3)
    assert PH*shape(lo) < target < PL*shape(hi)
    for _ in range(70):
        z = (lo+hi)/2
        if PH*shape(z) < target:
            lo = z
        elif PL*shape(z) > target:
            hi = z
        else:
            raise ArithmeticError("need a tighter pi enclosure")
    assert PH*shape(lo) < target < PL*shape(hi)
    print("Radius for 2/3 coverage in units of torus side", show((lo, hi), 14))
    print("Vacuum threshold coefficient when n_*^(1/3)/H_* = 1",
          show(((CL/hi)**2, (CH/lo)**2), 12))
    return CH


lam, eta, B1, B2 = 768768, F(1,256), F(16,35), F(1024,3003)
assert lam*eta**2*B2/4 == 1
beta = PH/(2*lam*B1)  # upper endpoint suffices throughout
assert 2*beta < eta
chi = lam*beta**2*B2/8


def inv32(t):
    return 1/root((1-t)**3)[0]


cb = 2*chi*inv32(beta)
cz = 2*inv32(eta)
jmid = cb+cz*(1+2*cb)
ymax = root(2+4*jmid**2)[1]
jend = jmid+cb*ymax
assert jend**2 < F("4.05")



def perturbation():
    K = lam*B1*inv32(eta)/4
    reduced = F(0)
    classical = F(0)
    for s, gain in [(beta, 1), (eta, 1+2*cb), (eta, 1+2*cb),
                    (beta, ymax), (2*beta, jend)]:
        reduced += K*s*gain
        classical = (1+2*K*s**2)*classical + K*s
    print("Reduced timing coefficient upper bound", show((reduced, reduced)))
    print("Common timing coefficient upper bound", show((classical, classical)))
    assert reduced < 700 and classical < 1700
    return reduced, classical


def finite(CH):
    # hbar=n_*=H_*=Gamma=1, L=10^12; vacuum ratio delta=10^(-16).
    N = 10**36
    m = isqrt(N)
    assert m*m == N
    delta = F(1,10**16)
    rmax = 6*F(1,N)+6**4*delta**2
    cr, cc = perturbation()
    red, common = cr*m*rmax, cc*m*rmax
    f = 4*PH/3*(CH*10**8/10**12)**3
    assert f < F("2.68e-11")
    local = root(f*jend**2)[1]+red+common
    print("Maximum geometric fraction", show((F(0),f), 15))
    print("Local record event probability difference", show((F(0),local), 10))
    assert local < F("1.05e-5")
    # Fourth-order replacement of fair signs by standard normals.
    assert F(108*4+144*16+16*106,24) < 185
    rem = F(15,16)*eta**2/root((1-eta)**7)[0]
    assert rem < 1
    amp = root(F(3))[1]*cb+186*F(1,N)
    # Blank pointers conditional on j>0. D_N^4 moment is 3j^2-2j.
    missed = 3*(4*chi*inv32(2*beta))**2*jend**2/N
    p = 1-1/root(F(5))[0]-2*amp-missed-red
    assert p > F("0.55277") and common < F("2.3e-8")
    print("Global nonempty probability, reduced lower bound", show((p,p)))
    print("Global nonempty probability, common upper bound", show((common,common), 12))


if __name__ == "__main__":
    print("Uniform bound on mean data excitations", show((jend**2,jend**2)))
    finite(cone())
    print("All rational inequalities passed.")
