"""R53 timing and cone bounds. Only exact fractions and integers.

Run python -B check.py with Python 3 and assertions enabled. All printed
decimal upper bounds round upwards. No simulation is needed for the bounds.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def upward(x, places=12):
    top = -((-x.numerator * 10**places) // x.denominator)
    whole, digits = divmod(top, 10**places)
    return f"{whole}.{digits:0{places}d}"


def derivative(p):
    return [j*p[j] for j in range(1, len(p))]


def integral(p, a=Q(0), b=Q(1)):
    return sum(Q(c, j+1)*(b**(j+1)-a**(j+1)) for j, c in enumerate(p))


def multiply(p, q):
    out = [Q(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def evaluate(p, x):
    return sum(c*x**j for j, c in enumerate(p))


def shifted(f, a, b):
    w = 1-a-b
    return [sum(f[j]*comb(j, k)*(-a)**(j-k)/w**j
                for j in range(k, len(f))) for k in range(len(f))]


def stress(B, U, z1, z2, V):
    b0, b1, b2 = B
    u0, u1, u2 = U
    r0 = b0*u0
    r1 = b1*u0+b0*u1*z1
    r2 = b2*u0+2*b1*u1*z1+b0*(u2*z1**2+u1*z2)
    p0 = r0+V*r1
    p1 = 2*r1+V*r2
    assert p0 < Q(3, V**2) and p0+r0 < Q(2, V)
    assert p1 < Q(6, V**3) and p1+r1 < Q(2, V**2)
    return r0, r1, r2, p0, p1


eta, nu, pi_hi = Q(1, 10**7), Q(1, 512), Q(22, 7)
f = multiply([-1, 2], [0, 0, 0, 64, -192, 192, -64])
q = [0, 0, 0, 140, -420, 420, -140]
for p in (f, q):
    for _ in range(3):
        assert evaluate(p, Q(0)) == evaluate(p, Q(1)) == 0
        p = derivative(p)
assert integral(f) == 0 and integral(q) == 1
m = integral(multiply(f, f))
grad = integral(multiply(derivative(f), derivative(f)))
assert m == Q(1024, 45045) and grad == 54*m
print("Pulse area 0, control area 1, squared norm", m, "derivative ratio", grad/m)

# The overlap estimate uses interpolation on the entire endpoint box.
tau = Q(1, 100)
w = 1-2*tau
low = w-grad*tau**2/(2*m*w)
assert low == Q(9577, 9800)
print("All four endpoints vary independently. Overlap ratio in [9577/9800, 1].")

# Supplemental exact polynomial integration on 81 asymmetric pairs.
examples = []
for a, b, c, d in product((Q(0), tau/2, tau), repeat=4):
    g, h = shifted(f, a, b), shifted(f, c, d)
    assert integral(g, a, 1-b) == 0
    assert integral(multiply(g, g), a, 1-b) == (1-a-b)*m
    overlap = integral(multiply(g, h), max(a, c), 1-max(b, d))/m
    assert low <= overlap <= 1
    examples.append(overlap)
assert len(examples) == 81
print("81 additional polynomial checks passed.")

# With r=sqrt(1+u), 8 remainder = (r-1)^3(r+3).
# Check the polynomial identity in r and the rational enclosure.
assert multiply([-1, 3, -3, 1], [3, 1]) == [-3, 8, -6, 0, 1]
rlo, rhi = Q(9, 10), Q(11, 10)
assert rlo**2 < 1-eta and 1+eta < rhi**2
assert rhi+3 < (rlo+1)**3
print("Root remainder bounded by |u|^3/8 for |u| <= 1e-7.")

for kl, kh, limit in [(Q(1), Q(1), Q(".00032")),
                      (Q(".9"), Q("1.1"), Q(".009"))]:
    phase = pi_hi/2*max(1-kl*low, kh-1) + kh*pi_hi*eta/m
    error = phase**2/4
    assert error < limit
    print(f"k in [{kl}, {kh}]  phase error <= {upward(phase)}"
          f"  bit error <= {upward(error)}")

# For v>1, put t=(v-1)/(v+1). Integrate 2/(1-t^2) to enclose log v.
def clock_limits(v):
    t = Q(v-1, v+1)
    return ((v-1+4*(t+t**3/3))/3, (v-1+4*t/(1-t*t))/3)


assert clock_limits(2)[1] < 1
assert clock_limits(5)[0] > 2
assert clock_limits(7)[0] > 3
assert 14/w < 15 and 96/w**2 < 100
u = eta/(2*nu)
echo = stress((4, 2, 3), (u, 15*u, 100*u), Q(2, 3), Q(1, 6), 5)
assert echo[-1] < Q(".03169")
Alo = Q(9, 10)*6/(eta**2*m)  # k >= .9 and pi > 3
T = pi_hi/Alo
q0, q1, q2 = 140, 840, 4200
controls = stress((9, 12, 32),
                  ((T*q0+T*T*q0*q0/4)/nu, (T*q1+T*T*q0*q1/2)/nu,
                   (T*q2+T*T*(q1**2+q0*q2)/2)/nu), Q(1), Q(2, 3), 7)
print("Upper bounds for |delta rho|, first two derivatives, |delta p|, |delta p'|")
for label, bounds in (("Echo", echo), ("Controls", controls)):
    print(label, *(upward(x) for x in bounds))

# The decreasing integrand is bounded on every subinterval by its left value.
N = 256
distance = sum(1/(1+2*Q(i, N)**3) for i in range(N))/(N*(1-eta))
assert distance < Q(".74952")
assert 2*distance < Q(3, 2)
print("One future radius <=", upward(distance), "and twice that <=", upward(2*distance))
print("All rational checks passed.")
