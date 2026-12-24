"""R108 Field. Arithmetic of sufficient bounds, plus small independent checks.
Run python -B check.py with a standard Python 3. No data files are needed.
"""
from fractions import Fraction as F
import math
import cmath

pi = math.pi
upper_pi = F(22, 7)
lower_pi = F(314, 100)
D = 2**38
K = D//2 - 2
epsilon = F(1, 10**11)
drive = 10**10
V = 64
noise_radius = 10**6
assert F(14**2*10, 1)/lower_pi**3 < V

# R, log R first and second derivative bounds on [-1/16, 3].
assert F(3, 4) > F(1, 8) and 13 < 3**3
assert 37 < 2**6 and 82 < 3**6
assert F(4, 3)/F(3, 4) < 2 and F(16, 3)/F(3, 4)**2 < 10
assert F(3, 6) < 2 and F(9, 3) < 10
dR, ddR = 3*2, 3*(10+2**2)
dh, ddh = 48, 6144
C = 4*(dR*(dR+3*dh) + 3*(ddR+2*dR*dh+3*ddh))
assert C < 240000
bias = (2*240000+12)*epsilon
assert bias < F(5, 10**6)
print("echo derivative factor upper", C)
print(f"combined fractional echo/sampling bound {float(bias):.10g}")

# Finite readout. No floating point subtraction of almost unit overlaps.
assert D <= 4*(K+1)
assert 12*drive*(1+bias)+noise_radius < D
assert F(drive, 2)*(1-bias) > noise_radius
M = 1+V+121*upper_pi**2
failure = 3*upper_pi**2*M/(4*noise_radius**2)
assert failure < F(1, 10**8)
error = bias + F(2*noise_radius, drive)
assert error < F(1, 1000)
factor = F(1001, 999)**6
assert factor < F(103, 100) and F(106, 100)/factor > F(103, 100)
assert F(6, 10)*F(66, 10) < 4
print(f"three readouts, joint failure bound {float(failure):.12g}")
print(f"success-event relative scale error {float(error):.10g}")
print(f"decision E upper {float(factor):.9f} B lower {1.06/float(factor):.9f}")

# Noise and energy terms in units set by the nominal guide length.
assert 6*epsilon+2*3 < 7
variation = (4*dR+2*3)*2*drive + 3*upper_pi*7
B = 7*10**11
assert variation < B
peak_phi = 4*B
free = 2*2*B**2*2
density = 8*B**2
interaction = (2*drive+upper_pi)*peak_phi + 6*(upper_pi**2+4*drive**2)
work = (4*drive+6*upper_pi)*peak_phi + 36*upper_pi**2 + 48*drive**2
assert free+interaction < 5*10**24 and density < 4*10**24
assert work < 2*10**23
print(f"excitation + absolute port mean bound {float(free+interaction):.10g} / L")
print(f"absolute controlled mean work bound {float(work):.10g} / L")

# Autonomous clock bounds in dimensionless units.
M = 10**210
root_M = 10**105
assert root_M**2 == M
F0, W0 = 3*10**21, 3*10**32
dF, dW = 2*10**23, 10**35
assert (2*drive+upper_pi)/epsilon < F0
assert 6*(4*drive**2+upper_pi**2)/epsilon < W0
assert 2*drive*48/epsilon + upper_pi/epsilon**2 < dF
assert 12*(4*drive**2*48/epsilon + upper_pi**2/epsilon**2) < dW
assert (2*M+2*W0)*F(272,100)**16 < 10**8*M  # e < 2.72
assert 6*10**8 < (3*10**4)**2
assert 2*2*epsilon*(B/epsilon)**2 < 10**36
assert 16*dF*F0+4*dW < 10**46
assert (8+4*epsilon)*12 < 200
assert 10**92+200*dF**2 < (2*10**46)**2
assert (2*10**46+upper_pi*10**6)*4/lower_pi < 10**47
assert 2+211*3 < 26**2  # ln 10 < 3
assert 2*epsilon < F(1, 10**10)
leak = F(10**47, M)
leak_rate = (W0+F0*(2*F(1,10**5)*3*10**4*root_M+26))*leak
leak_rate += F(F0*10**18, root_M*10**5)
assert leak_rate < F(1,10**30)
assert 2*(leak**2 + F(4,10**30)) < F(1,10**26)
assert failure + F(1,10**13) < F(1, 10**8)
assert error+F(12,10**6) < F(1,1000)
assert F(10**8*M, 10**260) == F(1,10**42)
print(f"finite-clock overlap derivative bound {float(leak_rate):.8g}")
print(f"finite-clock joint failure bound {float(failure+F(1,10**13)):.12g}")

# Numerical controls. Static cavity with length 1 and unit triangular pulse.
# Pairing two independent triangular samples gives the self-response
# H = 1/2 because the first reflected front occurs exactly at lag 2.
modes = 20000
freq = [pi*(n+0.5) for n in range(modes)]
for t in [0.4, 1.3, 2.3, 3.8, 4.45, 11.1]:
    response = math.fsum(2*math.sin(k*t)/k for k in freq)
    assert abs(response - (-1)**int(t/2)) < 1e-4
vac = math.fsum((math.sin(k/2)/(k/2))**4/k for k in freq)
assert 0 < vac < 1 < V
print(f"mode control, static unit pulse variance {vac:.8f}")

# Check retarded phase sign and ordered product against an explicit
# single-mode covariance calculation on four ordered impulses.
times = [0.0, 0.7, 1.3, 2.0]
J = [2., -0.1, 0., 0.3]
g = [0., 0.2, 0.3, 0.5]
k = 1.1
def rg(a, b):
    return sum(a[i]*b[j]*2*math.sin(k*(t-u))/k
               for i,t in enumerate(times) for j,u in enumerate(times) if i>j)
def displacement(p):
    z, phase = 0j, 0.
    for t,j,h in zip(times, J, g):
        dz = 1j*(j-p*h)*cmath.exp(1j*k*t)/math.sqrt(k)
        phase += (dz*z.conjugate()).imag
        z += dz
    return z, phase
p, r = 0.31, -0.17
a, x = displacement(p)
b, y = displacement(r)
overlap = cmath.exp(1j*(x-y) - (abs(a)**2+abs(b)**2)/2 + b.conjugate()*a)
var = abs(sum(h*cmath.exp(1j*k*t) for t,h in zip(times,g)))**2/k
pred = cmath.exp(-1j*(p-r)*(rg(g,J)-(p+r)*rg(g,g)/2) - (p-r)**2*var/2)
assert abs(overlap-pred) < 1e-12

# Small exact Fourier pointer with vacuum noise and quadratic recoil.
d = 32
m = d//2-2
step = 2*pi/d
mu = 10.35
js = range(-m,m+1)
c = {j:math.cos(pi*j/(2*m+2))/math.sqrt(m+1) for j in js}
def entry(j,r):
    phase = step*(j-r)*(mu + 7.5*step*(j+r)/2)
    return c[j]*c[r]*cmath.exp(-1j*phase - vac*(step*(j-r))**2/2)
P = [sum(entry(j,r)*cmath.exp(1j*step*(j-r)*x) for j in js for r in js)/d
     for x in range(d)]
assert abs(sum(P)-1)<1e-11 and min(p.real for p in P)>-1e-11
first = sum(p*cmath.exp(-1j*step*x) for x,p in enumerate(P))
adj = sum(entry(j,j-1) for j in js if j>-m)
cosine = sum(c[j]*c[j-1] for j in js if j>-m)
assert abs(cosine-math.cos(pi/(2*m+2)))<1e-12
assert abs(first-adj)<1e-12
print("ordered phase, echo sign and small-pointer controls passed")
