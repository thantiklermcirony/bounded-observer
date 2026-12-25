"""Exact arithmetic for the two-channel comparison. No carrier simulation."""
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")
W = 2**20
L = 9*W
P = W**4
M = F(35, 8)
lo, hi = F(7071,10000), F(7072,10000)
assert lo**2 < F(1,2) < hi**2
assert 8*M/(4*F(99,100)) < 9
assert (1+F(30,P))**2/(1-F(9,P))-1 < F(100,P)
assert F(100,P)/(1-F(100,P)) < F(200,P)
assert 5*8 + F(1,2)*(8*M)**2/2 < 2000
assert lo-F(6000,P) > F(706,1000)
assert hi+F(6000,P) < F(709,1000)
assert 8*lo-F(6000,P) > F(22,7)
assert 2*hi+F(6000,P)<3
# sin(x) using Taylor on the stated interval
x = F(706,1000)
y = F(709,1000)
assert x-y**3/6 > F(64,100)
assert y-x**3/6+y**5/120 < F(66,100)
R = F(100,P)
err = R*(2+R)+F(2,L)*(1+R)**2+F(1,2*P)
assert err < F(1,1000)
assert F(499,1000)/(hi*(1+R)**2) > F(70,100)
assert F(501,1000)/(lo*(1-R)**2) < F(72,100)
assert 3*(lo-F(5,P)) > 2*hi+F(6001,P)
assert F(6001+15,P)/lo < F(1,100)
assert (1+F(30,P))*(1+R)**2 < F(101,100)
assert F(101,49) < F(21,10)
assert F(99,100) - M/100 > F(94,100)
assert F(101,100) + M/100 < F(106,100)
assert F(199,100)-F(101,100)==F(98,100)
print("Single-wall displacements in scaled units within 0.01 of 1 and 2")
print("Nearby coupled pole between 0.94 and 1.06 in scaled units")
print("Tracked branch displacement difference above 0.98")
a = F(70,100)*F(98,100)
assert F(72,100)*F(201,100) < F(3,2)
assert a-a**3/6>F(63,100)
assert F(70,100)*(1-(F(72,100)*F(101,100))**2/6)>F(63,100)
assert 3*F(63,100)**2 > 1
assert F(16,10)**2*F(63,100)**2*(1-F(1,10000)) > 1
assert F(16,10)**2*F(21,10)*F(101,100)<6
print("At dial 2 scaled distance to spectator below 3 s^2, scaled slope below 6 s^2")
# At resonance s <= 1/(100L), eps <= 14*s*s*L.
smax = F(1,100*L)
eps = 14*smax**2*L
assert eps < (1-smax)/2
assert F(70,100)*(1-F(72,100)**2/2) > F(72,100)*smax
assert F(66,100)**2 < F(661,1000)**2*(1-smax**2)
assert F(64,72) > F(87,100)
assert F(661,700) < F(96,100)
assert F(13,100)*F(11,7) < F(205,1000)
eta = F(30000,P)
assert 4*8200**2 < F(499,1000)*30000**2
assert eta**2*L < F(1,10**8)
lower = (1-2*eta)**2
upper = (F(205,1000)+smax+2*eps+2*eta)**2
assert lower-upper > F(95,100)
print("Survival probability gap above 0.95 at duration pi L / (2s)")
assert F(245,100)**2 > 6 and F(145,100)**2 > F(21,10)
assert F(21,10)**2 > M
assert F(8,100)**2 > M*eps*L
assert (F(245,100)+F(8,100)+F(21,10)/10000)**2 < 7
assert (F(145,100)+F(21,10)/10000)**2 < 3
print("Joint wall exposure at most 5/L")

def rot(q):
    q = F(q)
    return 2*q/(1+q*q), (1-q*q)/(1+q*q)

def plus(a,b):
    return a[0]*b[1]+a[1]*b[0]

def minus(a,b):
    return a[0]*b[1]-a[1]*b[0]

count = 0
grid = [rot(F(i,6)) for i in range(-3,4)]
for p,r,e,(s,c) in product(grid,repeat=4):
    X,Y,Z,V = plus(p,e),plus(r,e),plus(e,e),plus(p,r)
    assert c*X*c*Y+s*Z*s*V == X*Y-s*s*minus(p,e)*minus(r,e)
    x,y = p
    assert (s*s*x+s*c*y)**2+(s*c*x-s*s*y)**2 == s*s*(x*x+y*y)
    count += 1
print(count,"exact determinant and projector checks")
for j in (12,15,18):
    s = F(1,10**j)
    assert s <= smax
    d = F(95,100)
    Tmin = L*d*d/(10*s)
    Tmax = F(11,7)*L/s
    print(f"s=1e-{j}, duration for TV >= 0.95 in exposure class, "
          f"at least {int(Tmin)}, trial below {int(Tmax)+1}")

# Six trials, unknown s above a promised floor
assert F(435,1000)*(1-F(48,100)**2/6)>F(4,10)
assert F(1,2)+1/(32*F(4,10))==F(578125,1000000)
err=smax+2*eps+2*eta
assert err<F(1,10000)
assert F(578125,1000000)+2*err+err**2 < F(58,100)
assert F(58,100)**6<F(4,100)
assert (1-2*eta)**12>F(99,100)
print("Six randomized trials above a promised floor: all-return probability >0.99 vs <0.04")
