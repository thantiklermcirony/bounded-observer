"""Exact arithmetic certificates for Uniform.md. Python 3 standard library."""
from fractions import Fraction as Q
from math import factorial as fac

if not __debug__:
    raise RuntimeError("Run without -O to keep the checks enabled.")


def atan_inv(n):
    # Even number of terms ends negative. Next term bounds the remainder.
    s = sum(Q((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(12))
    return s, s + Q(1, 25*n**25)


def exp_bounds(x):
    assert 0 <= x < 38
    s = sum(x**i / fac(i) for i in range(37))
    return s, s + x**37 / fac(37) / (1-x/38)


def bessel(n, zl, zh):
    lo = hi = 0
    for i in range(21):
        a, b = [(z/2)**(2*i+n) / (fac(i)*fac(i+n)) for z in (zl, zh)]
        lo += -b if i % 2 else a
        hi += -a if i % 2 else b
    assert (zh/2)**2 < 21*(21+n)
    # Negative term 21 is the largest possible remaining summand.
    return lo - (zh/2)**(42+n) / (fac(21)*fac(21+n)), hi


def show(name, x):
    # Floating point is only used to display a rational after checks.
    print(f"{name:48s} {float(x):.10g}")


p, P = Q("3.14159265"), Q("3.14159266")
a, b = atan_inv(5)
d, e = atan_inv(239)
assert p < 16*a-4*e < 16*b-4*d < P
assert exp_bounds(Q("11.9"))[0] > 100000
k, delta = 10**12, Q(".001")
M, MH = p*k, P*k
D = 4*P/delta

# Gaussian preparation and writing derivatives
assert 40**4 + Q(6*40**2, 100) + Q(3, 10000) < 1601**2
assert 3*5**4 < 44**2 and 15*5**6 < 485**2 and 105*5**8 < 6405**2
assert Q(".2")/p*(205+Q(".1")*44) < 14
Lprime = Q(".41")/p*(205+Q(".2")*44)
Lsq = (Q(".2")/p)**2*(1601*44+Q(".2")*41*485+Q(".01")*6405)
assert Lprime + Lsq < 500

# Pulse derivatives and coefficient errors
umax = Q(630, 256)
assert 2*umax*1500 < 7400 and 200*P < 629
assert 100*P*7400+(200*P)**2 < 2730000
assert D+629 < 13200 and D**2+2*D*629+2730000 < 178000000
eps = Q(100, k)
B, B1 = Q("2.1e-10"), Q("1.01e-6")
assert (1-eps)**-2-1 < B
assert 2*eps*1000*umax/(1-eps)**3 < B1
assert MH/2*3*eps**2/(1-eps)**4 < Q("5e-8")
# Log derivatives for the Laplace-Beltrami ordering
G, G1, G2 = Q("2e-10"), Q("1e-6"), Q(2)
assert eps/(1-eps)+(eps/(1-eps))**2 < G
assert eps*1000*umax/(1-eps) < G1
assert eps*10**6*5040/(1-eps)+G1**2 < G2
V = (2*G+(B1*G1+(1+B)*G2)/k)/(4*p)+(2*G**2+(1+B)*G1**2/k)/(8*p)
assert V < Q("1e-9")
res = ((1+B)*178000000+B1*13200)/(2*M)+B*13200+B1/2+Q("5e-8")+Q("1e-9")
assert res < Q(".000033")
show("Clock residual upper bound per log area", res)

# Free pulse comparisons
v = Q(".0102")
assert Q(".01")+(Q(".015")/p)**2+(Q(".0375")/p)**2 < v
dl, dh = 1/exp_bounds(12/p)[1], 1/exp_bounds(12/P)[0]
assert dh*exp_bounds(4*v)[1] < Q(".0229")
assert dh**2*(exp_bounds(8*v)[1]-2*exp_bounds(2*v)[0]+1) < Q(".0046")**2
J = Q("3.927")
assert Q("1.25")*P < J and Q(".867")**2 > Q(3, 4)
assert Q("1.55")/p < Q(".494")
assert (Q("1.55")+Q(".867")*J)/p < Q("1.58")
assert (Q("1.55")+J)/p < Q("1.745")
assert Q(".5")+Q(".0075")*Q(".494") < Q(".504")
assert Q(".5")+Q(".0075")*Q("1.58") < Q(".512")
T = Q(".01548")
assert 100*P*(Q(".007")**2+Q(".0005")**2) < T
zl, zh = Q("3.842704"), Q("3.842706")
assert zl < Q("1.25")*p/(1+dh) < Q("1.25")*P/(1+dl) < zh
j0, J0 = bessel(0, zl, zh)
j2, J2 = bessel(2, zl, zh)
j4, J4 = bessel(4, zl, zh)
assert J0 < 0 < j2 and j2+j4 > Q(".65")
assert J0**2+j2**2 > Q(".32") > Q(".565")**2
assert -Q(".0024") < j0+j2 < J0+J2 < 0
show("Survival amplitude lower endpoint", j0+j2)
show("Survival amplitude upper endpoint", J0+J2)
show("Amplitude in both third bands, lower bound", j2+j4)

# Uniform free-outgoing comparison
assert P*(1+(4+4*P)**2) < 31**2
assert 4*P+2 < 20
assert 3*31*(1+20/(M*delta))**4 < 100
assert sum((8/(M*delta))**i for i in range(5)) < 2
C = Q("2.1e-8")
assert 100**2/(2*p*delta)*(2*delta)**8 < C**2
assert MH*B/2+B1/2+14+V < 400
assert 2*P**2*D**2/M**2 < Q("1e-14")
assert C**2/(7*8**7) < Q("9e-11")**2
late = 4*400*C*2/(3*8**3)
assert late < Q("5e-8")
show("Outgoing interaction norm integral upper bound", late)

# Errors including clock tail, and energy estimates
clock = Q(".00067")
assert Q(".000033")*20 + late + 2*Q("1e-14") + Q("1e-10") < clock
plus = clock + J*Q(".0229")*Q(".504")
minus = clock + J*Q(".0046")*Q(".512") + T*Q("1.58")
mix = clock + J*Q(".0046") + T*Q("1.745")
bad = minus+Q(".0024")
assert minus < Q(".035") and plus < Q(".046") and mix < Q(".046")
assert plus**2 < Q(".0022") and bad**2 < Q(".0014")
assert (max(plus, bad)+Q(".025"))**2 < Q(".0052")
assert (Q(".565")-Q(".046"))**2 > Q(".26")
show("Joint error bound, positive input", plus**2)
show("Joint error bound, negative input", bad**2)
show("Mixed preparation negative error lower bound", (Q(".565")-mix)**2)
gain = (Q("2.95")**2*Q(".615")**2-Q("1.05")**2)/(2*P)
assert gain > Q(".34")
assert (1600+Q(".01")+25+Q("1.05")**2)/(2*p)+D**2/(2*M) < 259
assert D+D**2/(2*M)+(1601+44+Q("1.05")**2)/(2*p) < 12840
assert 12840/(2*M) < Q("2.1e-9")
show("Negative input energy gain lower bound", gain)
# Clock energy loss from bounded moments of q and W
amplitudes = {2: Q(".416"), 3: Q(".657"), 4: Q(".535"), 5: Q(".297")}
for n, lower in amplitudes.items():
    assert bessel(n-1,zl,zh)[0] + bessel(n+1,zl,zh)[0] > lower
w2 = sum((n-Q(".05"))**2*lower**2 for n,lower in amplitudes.items())
assert w2 > 11
assert 2*p > Q("2.5")**2 and 100/(Q("7.5")*exp_bounds(Q("4.5"))[0]) < Q(".2")
assert Q("5.98")**2 < Q("24.8")+11 and Q("15.82")**2 > 250
assert 40*Q(".035")+Q(".1") == Q("1.5")
loss = ((Q("5.98")-Q("15.82")*Q(".035"))**2-Q("1.5")**2-25-Q("1.05")**2)/(2*P)
assert loss > Q(".16")
show("Clock kinetic energy loss lower bound, Eq. (1)", loss)
print("All rational checks passed.")
