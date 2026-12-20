"""FreeCenter.md. Rational bounds for a proposed mobile device. No data."""

from fractions import Fraction as Q
from math import comb, factorial

if not __debug__:
    raise SystemExit("Enable assertions.")

# Use 3 < pi < 22/7 and once pi > 31/10.
pi_lo, pi_hi = Q(3), Q(22, 7)
eps = Q(3, 10**12)
m_lo, m_hi = 100, 10_000
initial_momentum = 10**8
A = m_hi+1
assert eps*2*pi_hi < 1

# Six shells. The fourth derivative at zero of the density of the sum of
# twelve independent U[-1,1] variables is the one-dimensional Fourier moment.
rho4 = Q(sum((-1)**j * comb(12, j) * (6-j)**7 for j in range(7)), 2**5 * factorial(7))
assert rho4 == Q(31, 960)
aq2 = 120**5 * rho4
am2 = Q(3*16, 5)
assert aq2 == 803_520_000 and aq2 < 28_347**2
assert am2 < Q(31, 10)**2
C = 60_000
assert A*Q(31, 10) + 28_347 < C
bq2 = 120**6 / (3*pi_lo)
bm2 = 40**2 / pi_lo
B = 10**6
assert bq2 <= 576_000**2 and bm2 < 24**2
assert 576_000 + A*24 < B

# H_0 energy and operator norms on the incoming packet.
E = 157
assert 2*pi_hi + eps*initial_momentum**2/(2*m_lo) < E
sqrt_F = 120_001
assert (sqrt_F-C)**2 > C**2 + E
pf_bound = E + 2*B + 2*C*sqrt_F
p_bound = 14_600_000_000
assert initial_momentum + pf_bound < p_bound
v = eps*p_bound/m_lo
assert v < Q(44, 100_000)
angular_bound = 8_500_000_000
assert Q(p_bound**2, 3) + 1 < angular_bound**2

# The band 1 <= r <= 2. Use |hat W| <= 1 for the upper bounds.
m_band, q_band = Q(7, 10), Q(19, 10)
m_r, q_r = Q(28, 25), Q(327, 100)
assert Q(3, 2)/pi_lo <= Q(1, 2)
# The sharper .7 uses the elementary lower bound pi > 31/10.
assert Q(3, 2)/Q(31, 10) < m_band**2
assert Q(21, 2)/pi_lo < q_band**2
assert Q(21, 2)/pi_hi*(1-Q(1, 6*60**2))**12 > Q(9, 5)**2
assert Q(15, 4)/pi_lo < m_r**2
assert Q(255, 8)/pi_lo < q_r**2

mass_recoil = eps*angular_bound*m_r/2
clock = eps*2*pi_hi*m_band
charge_recoil = eps*angular_bound*q_r/(2*m_lo)
relative = mass_recoil + charge_recoil + clock
assert relative < Q(15, 1000)
assert q_band+mass_recoil+clock < 2

# Compact momentum support and a localized spatial wave packet.
L = 50_000_000
y_init = Q(6, 10**8)
assert 3*L**2 <= initial_momentum**2
assert 3*(pi_hi/(2*L))**2 < y_init**2
sqrt3_lower = Q(17, 10)
assert sqrt3_lower**2 < 3
origin = (m_hi*m_r+q_r)*y_init/sqrt3_lower
fixed_lab = relative+origin
assert fixed_lab < Q(16, 1000)
assert q_band+mass_recoil+clock+origin < 2

# Preserve the LiveTest thresholds in both readings.
signal = Q(9, 5)*Q(2, 5)-2*fixed_lab
assert signal > Q(17, 25)
dark = (signal/Q(17, 4))**2/4
assert dark > Q(4, 625)
assert eps*initial_momentum/m_lo < 1
grid = 2**28
timing = Q(E+B, 4*grid)
assert timing < Q(1, 1000)

def decimal_bound(q, upper=True, places=13):
    scale = 10**places
    s = -(-q*scale//1) if upper else q*scale//1
    return f"{s//scale}.{s%scale:0{places}d}"


print("Conditional mobile scalar device. No observed data.")
print("Six-shell squared energy-weighted form bound", aq2)
print("Field momentum norm <=", pf_bound, "centre momentum norm <", p_bound)
print("Centre rms speed <=", decimal_bound(v))
print("Common mass recoil allowance", decimal_bound(mass_recoil))
print("Charge recoil allowance", decimal_bound(charge_recoil))
print("Clock contribution allowance", decimal_bound(clock))
print("Relative mean error per branch <=", decimal_bound(relative))
print("Initial localization allowance <=", decimal_bound(origin))
print("Fixed laboratory mean error per branch <=", decimal_bound(fixed_lab))
print("At activity >= .4, d >=", decimal_bound(signal, False), "and p >=", decimal_bound(dark, False))
print("Midpoint bias with", grid, "possible times <=", decimal_bound(timing))
