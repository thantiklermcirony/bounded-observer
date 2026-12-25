"""R186 Echo.md. Exact rational enclosures and finite decision checks."""
from fractions import Fraction as F
from math import comb, factorial, isqrt


def atan_bounds(d):
    x = sum(F((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(20))
    return x, x+F(1,41*d**41)


pi_lo = 16*atan_bounds(5)[0]-4*atan_bounds(239)[1]
pi_hi = 16*atan_bounds(5)[1]-4*atan_bounds(239)[0]
assert F("3.14159") < pi_lo < pi_hi < F("3.14160")

# Four-rail baseline, including both idle rails. Coefficients of 1, 1/r, 1/r^2.
Q = (4*F(16561,4176), 4*F(159049,29928)+12, 4*F(1531441,727272))
lam = 234647
N = 2048
unit = 10**18


def profile(r, l):
    return Q[0]+l+(Q[1]-3*l)/r+(Q[2]+2*l)/r**2


for l in range(3):
    assert 0 < Q[1]-3*l < 34 and 0 < Q[2]+2*l < 13
    assert 25 < profile(F(2),l) <= profile(F(1),l) < 64

# h=sqrt(Q+ld), differentiate h^2, divide by 2h > 10.
deriv = [F(8)]
for j in range(1,5):
    qj = factorial(j)*(34+13*(j+1))
    remainder = sum(comb(j,i)*deriv[i]*deriv[j-i] for i in range(1,j))
    deriv.append((qj+remainder)/10)
err = lam*deriv[4]/(45*N**4)
sums = [0,0,0]
for i in range(N+1):
    r = 1+F(i,N)
    w = 1 if i in (0,N) else (4 if i%2 else 2)
    for l in range(3):
        q = profile(r,l)
        sums[l] += w*isqrt(q.numerator*unit**2//q.denominator)
lo = [F(lam*v,3*N*unit)-err for v in sums]
hi = [F(lam*(v+3*N),3*N*unit)+err for v in sums]
chi = (2*lo[1]-hi[0]-hi[2], 2*hi[1]-lo[0]-lo[2])
D = ((lo[0]-hi[2])/2, (hi[0]-lo[2])/2)
assert F("1412.22") < D[0] < D[1] < F("1412.23")
assert pi_hi/2-F("0.00001") < chi[0] < chi[1] < pi_lo/2+F("0.00001")
print("Four rails, lambda=234647, |chi - pi/2| < 0.00001, 1412.22 < D < 1412.23")
assert F("0.000556") < pi_lo/(4*D[1]) < pi_hi/(4*D[0]) < F("0.000557")
print("Synchronized alternating error erasing entanglement in (0.000556,0.000557)")

# Cosine lower bounds for both designs and their consequences for the witnesses.
def robustness(name, d, u):
    assert 0 <= d < F("0.337") and 0 <= u < F("0.158")
    R = 1-d*d/2
    C = 1-u*u/2
    win = F(1,2)+(R*R+2*R*C)/6
    assert win > F("0.96") and 2*R*C > F("1.87")
    print(name, "phase error bounds <", F("0.337"), F("0.158"),
          "win > 0.96, transverse score > 1.87")


d1 = F("0.1")+D[1]*F("0.20")/2048
u1 = F("0.00001")+chi[1]*F("0.1")
assert d1 < F("0.239") and u1 < F("0.158")
robustness("Mirrored", d1, u1)
# Flat plateau roots 1, 5, 7, ramp fraction <= 0.02.
assert [1+24*l for l in range(3)] == [1,25,49]
d2 = F("0.1")+2*F("0.05")*3*pi_hi/4
u2 = (F("0.05")+F("0.02"))*pi_hi/2
assert d2 < F("0.337") and u2 < F("0.111")
robustness("Plateau", d2, u2)

# Two common-rate read pulses. Q_plateau > 16, width 1/10.
rmax = 20*pi_hi/lam
assert 2*pi_hi*rmax/8 < F("0.00022")
print("Common-rate read pulses, total norm error < 0.00022")

def tail(p):
    return sum(comb(60,k)*p**k*(1-p)**(60-k) for k in range(53,61))


assert tail(F(2,3)+F("0.01")) < F("0.0002")
assert 1-tail(F("0.95")) < F("0.01")
print("53 of 60, false rejection < 0.0002, miss < 0.01")

# Four equally likely settings with bounded increments, no trial selection.
x = 65536*F("0.08")**2/32
assert 8/sum(x**k/factorial(k) for k in range(50)) < F("0.00002")
assert F("1.415")**2 > 2
drift = 2*F("1.415")*(F("0.08")+F("0.02"))
assert 1+drift < F("1.35") < F("1.87")-drift
print("65536 trials with unknown constant axes, either error < 0.00002")
