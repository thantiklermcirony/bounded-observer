"""Terminal meter bounds. Exact fractions for certificates, floating Fourier check."""
from fractions import Fraction as F
from math import comb, pi
from decimal import Decimal, localcontext
import numpy as np

if not __debug__:
    raise RuntimeError("Use ordinary Python with assertions enabled.")


def fmt(f):
    with localcontext() as ctx:
        ctx.prec = 12
        return str(Decimal(f.numerator)/Decimal(f.denominator))


def atan_inv(d, terms=24):
    parts = [F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(terms+1)]
    a = sum(parts[:-1])
    return min(a,a+parts[-1]), max(a,a+parts[-1])


# Machin's formula with alternating-series enclosures.
u,v = atan_inv(5)
y,z = atan_inv(239)
plo,phi = 16*u-4*z,16*v-4*y
assert 3 < plo < phi < F(22,7)
side = 48
b = F(17,4)
eps = F(1,10**13)
gain = 1-F(96,10**6)
ratio_sd = eps/(F(9,10000)*gain)**2
assert ratio_sd < F(124,10**9)
print("Added SD in ratio at weakest allowed classical denominator, rounded",fmt(ratio_sd))
print("Coarse Chebyshev bound at 2e-5 margin",fmt((ratio_sd*50000)**2))
print("L^2 times normalized translation coefficient SD floor",fmt(1/(2*eps)))


def integral(order):
    # Cube integral. For 0 <= s,t <= 1 integrate (1-s^2-t^2)^j termwise.
    val = F(0)
    for j in range(order+1):
        moment = sum(F((-1)**(k+l)*comb(j,k)*comb(j-k,l),(2*k+1)*(2*l+1))
                     for k in range(j+1) for l in range(j-k+1))
        val += F(12,2**j)*moment
    err = F(24,2**(order+1))
    return val-err, val+err


ilo,ihi = integral(45)
factor = 4*b*b/side
slo,shi = factor*ilo/2, factor*ihi/2
assert shi-slo < F(1,10**12)
print("Leading C_N/N   exact enclosure rounded for display",fmt(slo),fmt(shi))
print("L^2 times leading energy floor per N",fmt(slo/(8*eps**2)))


def bounds(n):
    # H_n <= 1 + floor(log2 n) by grouping consecutive powers of two.
    hn = n.bit_length()
    e = factor*(237*hn+223)
    return max(F(0), n*slo-e), n*shi+e


print("N   lower C_N   upper C_N    L^2 times lower kick")
for n in (1000,10**6,10**12,10**40):
    lo,hi = bounds(n)
    assert 0 < lo < hi
    print(n,fmt(lo),fmt(hi),fmt(lo/(8*eps**2)))


def cap(a,c):
    return 4/(1/F(a)-1/F(c))


outer = cap("4.10","4.25")
inner = cap(".25",".45")
outer_smooth = cap("4.11","4.24")
inner_smooth = cap(".26",".44")
assert outer < outer_smooth and inner < inner_smooth
print("Profile     continuum C or upper cap    L^2 times gradient kick at minimum pointer noise product")
for label,coe in (("ball",outer),("shell",outer+inner),
                  ("smooth ball <=",outer_smooth),("smooth shell <=",outer_smooth+inner_smooth)):
    print(label,fmt(coe*phi),fmt(coe*phi/(8*eps**2)))

# The receiver's smooth reference taper, derivative at most two, integral one.
sup = 8*phi*b*b/F(".15")
print("Reference S profile upper bound, rounded",fmt(sup),fmt(sup/(8*eps**2)))
for order in (96,144):
    z,p=np.polynomial.legendre.leggauss(order)
    z=(z+1)/2
    t=np.exp(-abs(1/z-1/(1-z)))
    ds=t/(1+t)**2*(1/z**2+1/(1-z)**2)
    assert abs(p@ds/2-1)<1.e-10
    smooth=2*pi/.15*(p@((4.25-.15*z)*ds)**2)
    print("Reference S quadrature", order, "%.10f %.10e"%(smooth,smooth/float(8*eps**2)))
    assert float(outer*phi)<smooth<float(sup)
    if order==144:
        assert abs(smooth-first)<1.e-7
    first=smooth

def spectral(n):
    # Symmetry reduction to the positive octant, with multiplicities for zero axes.
    a = np.arange(n+1,dtype=float)
    m = np.where(a==0,1.,2.)
    w = np.outer(m,m)
    r2 = a[:,None]**2 + a[None,:]**2
    total = 0.
    for i,mul in enumerate(m):
        rsq = r2+i*i
        if i==0:
            rsq[0,0]=1.
        q = (2*pi*float(b)/side)*np.sqrt(rsq)
        val = (np.cos(q)-np.sin(q)/q)**2/rsq
        if i==0:
            val[0,0]=0.
        total += mul*np.sum(w*val)
    return float(factor)*total


print("Direct Fourier sum, floating point")
print("N    C_N          C_N/N       L^2 times minimum gradient increment")
prev=0.
for n in (1,4,8,16,32,64,128,256):
    c=spectral(n)
    lo,hi=bounds(n)
    assert float(lo)<=c<=float(hi) and c>prev
    prev=c
    print("%3d  %13.7f  %12.8f   %.8e"%(n,c,c/n,c/float(8*eps**2)))
assert abs(c/n-float(slo))<.05
print("All checks passed.")
