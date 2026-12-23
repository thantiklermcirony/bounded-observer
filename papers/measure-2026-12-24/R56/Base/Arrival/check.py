"""Rational bounds for the two flight windows and the packet examples.
Standard Python 3. Assertions required, no external files.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt,log

if not __debug__:
    raise RuntimeError("Enable assertions")


def z_bounds(b):
    w=(b-1)/(b+1)
    z=(b**3-1)/3+4*sum(w**j/j for j in range(1,42,2))
    return z,z+4*w**43/(43*(1-w*w))


G=10**10
@lru_cache(None)
def scale(z):
    # Floating iteration only proposes a bracket. Verify endpoints exactly.
    v=1
    for _ in range(12):
        v+=(3*float(z)+1-v-2*log(v))/(1+2/v)
    l=max(G,int(G*v**(1/3))-2)
    h=l+5
    assert z_bounds(F(l,G))[1] <= z < z_bounds(F(h,G))[0]
    return l,h


def travel(x,y,q=F(5,4)):
    # Both factors decrease for b >= 1. Light has velocity 1.
    n=4096
    D=G*n
    S=10**15
    a,d=(1,0) if q is None else (q.numerator,q.denominator)
    def floor_value(b):
        A=S*b*D**3*a
        B=(b**3+2*D**3)**2*((a*D)**2+(b*d)**2)
        return isqrt(A*A//B)
    l,h=scale(x)[1],scale(y)[0]
    lo=F((h-l)*sum(floor_value(l*n+i*(h-l)) for i in range(1,n+1)),D*S)
    l,h=scale(x)[0],scale(y)[1]
    hi=F((h-l)*sum(1+floor_value(l*n+i*(h-l)) for i in range(n)),D*S)
    assert 0 < lo < hi
    speed="light" if q is None else str(q)
    print(f"{str(x):>6} to {str(y):<6} {speed:>6}   {float(lo):.10f}  {float(hi):.10f}")
    return lo,hi


L=F(1,5)
ell=F(1,400)
r=ell/4
R=F(3465,100000)
E=F(1,4000)
H=r+E
end=F(11,2)
assert R**2 > 3*F(1,50)**2 and 2*H < ell
print("Comoving travel, lower and upper enclosures rounded for display")
assert travel(0,end,None)[1] < F(1,3)
assert F(scale(end)[1],G)<F(7,3)
assert F(7,3)**2/(F(7,3)**3+2)**2 > F(1,45)
q=F(5,4)
vmin,vmax=F(47,100),F(25,32)
assert vmin**2*(F(7,3)**2+q*q) < q*q < vmax**2*(1+q*q)
assert (vmin-F(1,1000))**2*(r*r-E*E) > (E/1000)**2
print("Original corners at q = 5/4, starts exactly on live-window edges")
assert travel(F(1,4),F(3,4))[0] > R
assert travel(3,F(19,4))[0] > R
print("Delayed outward and return. Each block gives early, late, past, future.")
for a,c,b in [(F('.30'),F('.375'),F('.93')),(F('3.04'),F('3.1'),F('4.96'))]:
    assert travel(a,c)[0] > H
    assert travel(c,b)[0] > R+H
    assert travel(0,c)[1]+F(1,50)+H < L
    assert travel(c,end)[1]+H < L
print("Faster always-active return channel, then too-short return window")
assert travel(0,F('3.1'),F(3,2))[0]+F(1,50) > L+H
assert travel(F('3.125'),F('4.875'))[1]**2 < 3*F(1,50)**2

# Explicit handoff and metric inequalities
fine=F(1,20000)
half,J=F(7,10000),F(1,100000)
assert fine+vmax*(half+J)<r
assert F(9,100000)/9 <= J
slack=half-J-r/F('.95')
assert slack > F('0.000032')
print("Each handoff half-window, conformal time after a radial signal",float(slack))
eps,dp,dx=F('0.000015'),F('0.00003'),F('0.00001')
assert F('2.7')**2 > F(7,3)**2+(1+eps)*F('1.26')**2
assert F('2.7')+(1+eps)*F('1.26')**2/2+F('1.26') < 5
assert q+dp+5*eps/3 < F('1.26')
assert (2+eps+F(1,1)/F('1.99'))/F('.99')+1<4
assert F('.99')**2<1-eps and (F('.95')+eps)**2 < (1-eps)**3
err=dx+(dp+4*eps)/3+5*eps/18
assert err < fine and dp+(4+F(5,3))*eps < F('.001')
print("Metric example, maximum position and slope errors",float(err),float(dp+(4+F(5,3))*eps))

# Finite-band probability on the torus at the original mass.
assert 2*10**6*dp <= 2*30
cap=8*4*F(22,7)*r**3/(3*L**3)
assert cap < F('1.1e-6')
print("At M=10^6 with the narrow band, aperture probability at most",float(cap))


def packet(M,n,p,rad,target,band):
    h=n*p
    a=F(1,40000)
    kmax=32  # 2*pi/L < 32
    assert 3*a*a < fine*fine and a<L/6
    width=F(kmax*7*(h+1),4*M)
    assert width < band
    u=F(kmax*rad,M)
    rho=F(kmax,M)*(F(7,4)*(h+p+1)+rad)
    assert u < F(1,1000) and u*u/(1-u*u) < rho/100
    exponent=F(kmax*rad,3)*F(101,100)*rho
    upper=-(-exponent.numerator//exponent.denominator)
    factor=(F(2,2*n+1)+F(p,rad))/(6*a/L)
    # Square the norm estimate to use integers and fractions only.
    tail2=3*(2*h+1)*(3**upper*factor**p)**2
    assert tail2 < target**2
    print(f"M={M} n={n} p={p} R={rad} |delta q| < {float(band):.4g}")
    print("  exponent below",upper,"factor",float(factor),"miss probability bound",float(tail2))
    print("  29472 two-packet SWAPs, norm cost below",float(4*29472*target))
    return 4*29472*target


assert packet(10**13,10000,64,400000,F('8e-17'),F('3.6e-6')) < F('1e-11')
assert packet(10**14,12000,32,400000,F('3e-16'),F('2.16e-7')) < F('4e-11')
assert 3*F(1,40000)**2 < F('.0000434')**2 and F('.0000434')+F('5e-6') < fine
smooth=2*F(22,7)*29472*F('8e-17')
assert smooth < F('2e-11')
print("M=10^13, finite duration aperture norm cost below",float(smooth))
print("All checks passed. Dynamics, ports and bandwidth hypotheses are conditional.")
