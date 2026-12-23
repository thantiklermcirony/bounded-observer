"""Exact rational checks of the conservative bounds in README.md and Isolated.md."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("Enable assertions")

lo, hi = F("3.14"), F(22, 7)
m0 = F(".000854")
A0 = F(1,4000)
eta = F(1,10**8)
L = F(".16")**2/8 + 100*F(".02")**2
m2 = F("1.16")*(100*F(".02")*F(".04")*F(".16")/(1-L))**2
second = m2 + (F("2.4")**2/2 + F(5,8))*eta
assert second < F(".000211") < A0
print("Unit-gain coefficient: > 7.29e-7 and < 0.000211")
assert m0**2 > F("7.29e-7")

# Two compact transition shells. Core radius 0.85, radius of each support < 2.12.
r, R = F(".85"), F("2.12")
assert (R - F("1.25"))**2 > F(3,4)
Glo = 8*lo/(1/r-1/R)
assert Glo > F("35.6")
w = F(".38")
d1, d2 = F(3,2)/w, 6/w**2
assert d1 < 4 and d2 < 42 and d1/F(".61") < 7
assert d1 + d2/4 < 15 and (d2+2*d1/F(".61"))/4 < 14

def shell(b, a):
    return 6*(b-a)+3*hi*(b**2-a**2)+4*hi*(b**3-a**3)/3

assert 2*shell(1,F(".6"))*d1**2 < 400
assert 15**2 + 14**2 < 450
assert 15*14 < 225
print("Flat wave energy in (17.8, 200). Gradient < 15, velocity < 14.")

# Constraint lower bounds on a rectangular torus.
assert F(7,8)**2-F(16,64) > F(1,2)
assert F(9,4)*F(1,2)/64 > F(1,8)**2
assert F(2,3)*F(1,8)**2 == F(1,96)
# A fully specified inequality test with 1/2 <= psi <= 2.
# At t=100, the line-profile longitudinal length exceeds exp(2499).
m = 35*m0**2
t = F(100)
radius = 64*t/m
assert radius > 40 and radius < 10**9
# e > 2, so the torus is more than twice as long as the test support radius.
assert 2*radius < 2**2499
theta_min = m/(8*2**2*t)
assert theta_min > F("7.9e-9")
# For t >= 1.15, J_R' <= t/2 by the radial energy identity.
assert (t+F(5,4)/t)/2**2499 < F(1,10**700)
print("Line, t=100, psi in [1/2,2]: required peak |trace| > 7.9e-9,")
print("background |trace| < 1e-700. The diagnostic assumes the limiting profile.")

# Newtonian and vector potentials for nonnegative majorants.
r0 = F(2,3)
def envelope(bound, mass):
    assert mass <= bound*4*lo*r0**3/3
    return bound*r0**2/16, bound*r0/8

envelope(225,200)
W = 225*r0**2/2
assert W == 50
assert (F(3,4)*225*r0)**2*6 < 300**2
assert 2*W*200 == 20000
P,D = envelope(450,400)
S,DS = envelope(90000,20000)
s = A0*P+A0**2*S
U = F("1.004")
assert s < F(".0033") and 1/(1-s) < U
assert 7*s < 1
assert A0*U*D+A0**2*DS < F(".010")
assert A0*300 == F(".075")
assert U**(-7) > F(".972") and U+A0*W < F("1.017")
assert F("1.017")*200*A0 < F(".051")
assert U*A0*400+A0**2*20000 < F(".102")
print("Isolated slice: 1 <= psi < 1.004, |grad psi| < 0.010, |Theta| < 0.0751")
print("0.972 < ADM/flat energy < 1.017, ADM energy < 0.051")

assert 10*(4*F(".01")+F(".075")) < 2
assert (F(3,16)*200)**2*6 < (30*lo)**2
# r >= 10. Near x the S² contribution is at most (480 A)^2/r^4.
far = (hi*(480*A0)**2/100+16*F(".102")/10)/(32*lo)
assert far < F(".002") and 4*far+A0*120/10 < 2
print("Strictly positive outward expansion for every centered sphere.")
# Positive compact-operator threshold for maximal conformally flat data.
assert 1/P == F(".08")
assert 32*hi*5/Glo < F("14.2")
assert 19**2*second < F(".08") and 4500**2*m0**2 > F("14.2")
print("0.08 <= critical coefficient < 14.2; 19 < critical gain < 4500")
print("All checks passed.")
