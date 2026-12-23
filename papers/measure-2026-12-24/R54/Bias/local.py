"""Differentiated station profiles and local matter pressure. Exact fractions."""
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def derivative(p):
    return [i*p[i] for i in range(1,len(p))]


def reflect(p):
    return [(-1)**i*sum(comb(j,i)*p[j] for j in range(i,len(p)))
            for i in range(len(p))]


# H(s) + H(1-s) = 1, with smooth joins through derivative four.
H = [1,0,0,0,0,-126,420,-540,315,-70]
assert [a+b for a,b in zip(H,reflect(H))]==[1]+[0]*9
assert H[0]==1 and sum(H)==0
assert derivative(H)==[0]*4+[-630*(-1)**j*comb(4,j) for j in range(5)]
h = H
for _ in range(4):
    h = derivative(h)
    assert h[0]==sum(h)==0
assert 2*F(630,256)<5
assert F(2520,64)**2*F(6,7)**6/7 < F(19,2)**2

# p=(1-t)^6, t=|x/r|^2. Check maxima at the stationary points.
assert 144*F(1,11)*F(10,11)**10 < F(9,4)**2
assert 156*F(8,13)-4*(156*F(5,13)-36)==0
assert (156*F(5,13)-36)*F(8,13)**4 < 36
assert 3*(2*5*F(9,4))**2 < 39**2
assert 3*2*F(19,2)==57
assert F(2520)*F(1,4)**3*F(3,4)**3*F(1,2)>0

# 3.14 < pi, mean over the torus, ell = r/m.
I = sum(F((-1)**j*comb(6,j),2*j+3) for j in range(7))
assert I==F(1024,45045)
C = 10**3/(4*F(314,100)*I)
m = 8
cap = C*(36+39*m+57*m*m)
assert C<3503 and cap<14000000
print("Partition, joins and derivative bounds passed.")
print("m=8: C < 3503, sum of absolute differentiated profiles < 14000000")


def stress(name,strength,profile):
    # R(v) = h^2 U(z(v)), absolute bounds on each sign assignment.
    u = strength*profile/(2*F(10**22))
    u1,u2 = 14*u,96*u
    r0 = 9*u
    r1 = 12*u+9*u1
    r2 = 32*u+24*u1+9*(u2+F(2,3)*u1)
    p0,p1 = r0+13*r1,2*r1+13*r2
    assert r0+p0<F(4,13)
    assert p0<F(4,13**2)
    assert r1+p1<F(4,13**2)
    assert p1<F(8,13**3)
    print(name,*(f"{float(x):.6e}" for x in (r0,r1,p0,p1)))


print("Profile and strength, then |R| |R_v| |P| |P_v| bounds rounded for display")
stress("Differentiated A, 1     ",1,cap)
stress("Original B, 10^6        ",10**6,C)
stress("Differentiated, 10^6    ",10**6,cap)
print("Positive matter pressure, density above pressure and slope in (0,1) passed.")
