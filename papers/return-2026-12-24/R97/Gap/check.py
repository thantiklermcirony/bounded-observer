"""R97 nonzero detuning. Exact rational algebra and separate quadrature checks.
Run with Python 3.9+ and assertions enabled. No external dependencies.
"""
from fractions import Fraction as Q
from math import ceil, comb, cos, exp, factorial, fsum, log, pi, sin

if not __debug__:
    raise RuntimeError('Run without -O')


def cross(v):
    a, b, c, d = v
    return (d-b)*(c-a)/((d-c)*(b-a))


def density(u, r=0):
    # rth derivative of the density of a sum of eight Uniform[-1,1].
    # The formula includes the knots because all orders r<=6 are continuous.
    assert 0 <= r <= 6
    m = 7-r
    return sum((-1)**j*comb(8, j)*max(u+8-2*j, 0)**m
               for j in range(9))*Q(1, 256*factorial(m))


p0,p2,p4,p6 = [density(0, r) for r in (0, 2, 4, 6)]
a = -p2/p0
assert p0 == Q(151,630) and p2 == -Q(1,12) and a == Q(105,302)
assert a < Q(9,25) and a < Q(2,5)
assert p4+a*p2 == Q(197,3624) and -p6-a*p4 == Q(615,4832)
print("Sinc^8 correction")
print("p(0), p''(0), p''''(0), p^(6)(0):", p0,p2,p4,p6)
print("a =",a,"  mass, second, fourth increments / pi:",
      -p2-a*p0,p4+a*p2,-p6-a*p4)


def shift(u):
    # Change in the cosine transform divided by pi.
    return -density(u,2)-a*density(u)


assert shift(0)==0 and shift(4)==-Q(22,755)
for r in range(7):
    for z in range(8,17):
        assert density(z,r)==density(-z,r)==0
print("Change at omega=4 divided by pi:",shift(4))

tail = exp(-32)+1/(5*32**5)
assert tail < 6.e-9 and 22*pi/755-2*tail > .09
print(f"Cap at 32, uniform population discrepancy < 6e-9, estimated bound {tail:.8g}")
tests = 0
for x in ([Q(i) for i in (1632,1648,1656,1672)],
          [Q(i) for i in (2040,2064,2148,2172)],
          [Q(1,3),Q(9,10),Q(12),Q(121)]):
    expected = cross(x)
    assert cross([v**3 for v in x])!=expected
    for delta in map(Q, (1, 8, 13)):
        for s in (Q(1), Q(1,200), Q(3,10**8)):
            for delayed in (Q(1,5), Q(1)):
                for rate in (Q(2,3), Q(1), Q(3)):
                    F = [delayed*s*v/(rate**2+delta**2+s*v) for v in x]
                    assert cross(F) == expected
                    tests += 1
    print("CR(x) =",expected,"  CR(x^3) =",cross([v**3 for v in x]))
print(tests,"exact rational mixture identities passed")

# Calibrated +Y probability difference at omega=10, delta=8 and y=36.
lower = Q(3,10)*(2*Q(1,10)**3+a/10)
assert lower > Q(11,1000)
n = ceil(2*log(100)/float(lower)**2)
assert exp(-n*float(lower)**2/2)<.01
print(f"Phase-bit lower bound {lower} = {float(lower):.10f}, sufficient n = {n}")


def integrate(fn, lo, hi, N):
    assert N%2==0
    step = (hi-lo)/N
    return (step/3)*fsum((1 if k in (0,N) else 2 if k%2==0 else 4)*
                         fn(lo+k*step) for k in range(N+1))


def h(t):
    return (t*t-float(a))*(sin(t)/t if t else 1.)**8


def p_float(u):
    # Reflect to the left half to reduce polynomial cancellation.
    return sum((-1)**j*comb(8,j)*max(8-abs(u)-2*j,0)**7
               for j in range(4))/(256*factorial(7))


print("Independent Simpson diagnostics (not interval certificates)")
for omega in (0, 4, 8, 9, 10, 12):
    val = integrate(lambda t: h(t)*cos(omega*t),0,64,32768)
    ref = pi*float(shift(omega))
    assert abs(val-ref)<1e-8
    print(f"omega={omega:2d}, cosine shift {val:+.10f}, spline {ref:+.10f}")
assert abs(integrate(p_float,-8,8,8192)-1.)<1e-12
direct = integrate(lambda t: h(t)*sin(10*t),0,64,32768)
abel = -integrate(lambda u: p_float(u)*(2/(10-u)**3+float(a)/(10-u)),-8,8,8192)
assert abs(abel-direct)<1e-8 and -.3*direct>float(lower)
base = .5-.3*10/101
print(f"Sine shift at omega=10, direct {direct:+.10f}, Abel {abel:+.10f}")
print(f"+Y probabilities {base:.9f} vs {base-.3*direct:.9f}")
print("All checks passed.")
