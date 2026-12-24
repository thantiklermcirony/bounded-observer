"""R126. Rational checks on a finite-band radiation clock, in model units.

The transfer and reflection estimates are input bounds for this calculation.
Only the printed approximations use floating point. No simulation data.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions.")

P = 2**40
Q = 2**10
L = 99
eps = F("1e-4")
rho = F("4e-6")
u = F(Q, P)
vmin, vmax = F("1.414"), F("1.415")
assert 0 < vmin and vmin**2 < 2-u < 2+u < vmax**2
dv = u/(2*vmin)
tau_low, tau_high = F("70.0035"), F("70.004")
assert 2*tau_low**2 < L**2 < 2*tau_high**2

# r = (1 + q/(2P))^(1/4). Bracket both r and 1/r directly.
dr = F("1.17e-10")
assert (1-dr)**4 < 1-u/2 and 1+u/2 < (1+dr)**4
assert (1-dr)**4 < 1/(1+u/2) and 1/(1-u/2) < (1+dr)**4
eta = dr**2/(1-dr) + dr**2
assert eta < F("2.8e-20")

# Normalization c of f = c*(1+cos(pi q/Q)). Exact trigonometric averages.
c_squared = F(1, 3*Q)
assert c_squared*2*Q*(1+F(1,2)) == 1
assert c_squared*Q == F(1,3)
pi_hi = F(22, 7)
root3_low = F("1.732")
assert root3_low**2 < 3
D1 = pi_hi/(root3_low*Q)
D2 = D1*pi_hi/Q
delay = L*u/(2*vmin**3)
curvature = L/(2*P*vmin**3)
B = D2 + 2*delay*D1 + delay**2 + curvature
assert D1+delay < F("0.00178") and B < F("5.44e-6")

# At the initial T the ideal incoming scale packet is centered on a=1/2.
tmax = F("0.354")
assert tmax**2 > F(1,8)
dx = vmax*D1 + 1/(4*P*vmin)
dxx = vmax**2*D2 + D1/P + 1/(16*P**2*vmin**2)
X = dxx + 2*tmax*dv*dx + tmax/(2*P) + (tmax*dv)**2
x = X/F("0.4")**2
loss0 = x**2 + 2*x*rho
assert X < F("1.09e-5") and loss0 < F("5.2e-9")

# Every deadline in [74,76] shares these bounds.
tail_amp = B/(74-tau_high)**2
assert tail_amp**2 < F("1.3e-13")
fail = (eps+tail_amp)**2 + rho**2 + eta
assert fail < F("1.009e-8")
assert eps**2+rho**2 < (F("1.001e-4")-tail_amp**2-eta)**2
sharp = F("5e-8")
sharp_fail = (sharp+tail_amp)**2 + rho**2 + eta
sharp_tv = sharp + rho**2/2 + tail_amp**2 + eta
assert sharp_fail < F("1.616e-11")
assert sharp_tv < F("5.001e-8")

# A unitary two-output delayed-error control. The window is tau+[4,5].
b = F("9e-5")
assert b**2 + b**4 < eps**2
wrong_selected = b**2 * (1-(B/F("0.5")**2)**2)
right_selected = (B/4**2)**2
wrong_fraction = wrong_selected/(right_selected+wrong_selected)
assert wrong_fraction > F("0.99998")
small = F("4e-8")
assert small**2+small**4 < sharp**2
rare = small**2*(1-(B/F("0.5")**2)**2)
assert rare/(rare+(B/300**2)**2)>F("0.999997")

# The positive timestamp and the current can differ even for expansion only.
# At T=0 use two disjoint q bins. The low-q amplitude is positive, the
# high-q amplitude negative, with ratio c. For a bin of unit L1 mass the
# sign of each integral follows from extrema of r or 1/r on its support.
alpha, beta = 1-u/4, 1+u/4
ratio = 1-F("5e-11")
assert alpha < ratio**4 * beta and ratio < 1
# Thus integral(r h)<0 and integral(h/r)>0, yet integral(h)>0.

for name, quantity in (
    ("Current versus arrival L1 bound", eta),
    ("Ideal RMS around nominal crossing bound", D1+delay),
    ("Ideal fourth moment square-root bound", B),
    ("Initial probability outside [0.1,0.9] bound", loss0),
    ("Ideal deadline tail probability bound", tail_amp**2),
    ("Certain-target failure incl. reflection and no report bound", fail),
    ("Tighter transmission input, certain-target failure bound", sharp_fail),
    ("Tighter transmission input, general total variation bound", sharp_tv),
    ("Delayed-error example, unconditional wrong probability", b**2),
    ("Delayed-error example, conditional wrong fraction lower bound", wrong_fraction),
):
    print(f"{name}  {float(quantity):.10g}")
print("Two-bin negative current and positive timestamp signs verified.")
print("PASS")
