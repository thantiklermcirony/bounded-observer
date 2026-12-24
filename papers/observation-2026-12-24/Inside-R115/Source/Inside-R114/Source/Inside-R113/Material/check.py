"""R113 Material. Symbolic stress and dynamics, rational bounds, no trajectory fit."""
from fractions import Fraction as Q
from math import factorial
import sympy as sp

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def zero(expr):
    assert sp.cancel(expr) == 0, expr


# Average Hamiltonian, arbitrary symmetric occupation probabilities.
D, mu, beta, f, g = sp.symbols("D mu beta f g", positive=True)
d = D-1
m0 = sp.pi*d*(1-2*beta)/beta
N = mu*beta/(sp.pi*d)
zero(N*(m0+2*sp.pi*d*(f+g)/2)-mu*(1-2*beta+beta*(f+g)))
j = sp.symbols("j", integer=True)
zero(sp.summation(j, (j, 0, D-1))/D-d/2)
zero(sp.summation((2*j/d-1)**2, (j, 0, D-1))/D-(D+1)/(3*d))

# Covariant density identity in a material rest frame with arbitrary scale factors.
A, B, C, lapse = sp.symbols("A B C lapse", positive=True)
V = A*B*C
s0 = sp.log(V/6)
u = sp.Function("u")
s = sp.Symbol("s")
u0, u1, u2 = [u(s).diff(s,i) for i in range(3)]
action = -lapse*u(s0)
zero(-action.diff(lapse)-u0.subs(s,s0))
for scale in (A,B,C):
    zero(scale*action.diff(scale)/lapse+u1.subs(s,s0))
r, p = u0*sp.exp(-s)/6, -u1*sp.exp(-s)/6
zero(r.diff(s)+r+p)
zero(p.diff(s)/r.diff(s)-(u2-u1)/(u0-u1))

# Longitudinal principal speeds in the fluid rest frame for frozen occupations.
v, dens, enthalpy, dpdn = sp.symbols("v n h p_n")
block = sp.Matrix([[-v, dens], [dpdn, -v*enthalpy]])
zero(block.det()-enthalpy*(v**2-dens*dpdn/enthalpy))
print("Clock means, uniform variance, metric variations, continuity and sound symbol passed")

# Add r,p to any diagonal stress, check all trace-reversed sources and constraint.
H = sp.symbols("Ha Hb Hc")
theta = sum(H)
R, k = sp.symbols("R kappa")
T = sp.symbols("px py pz")
rho = R+r
pressure = [x+p for x in T]
rhs = [x+(rho-sum(pressure))/2 for x in pressure]
for i in range(3):
    zero(rhs[i]-(T[i]+(R-sum(T))/2)-(r-p)/2)
zero((rho+sum(pressure))/2-(R+sum(T))/2-(r+3*p)/2)
drho = -sum(h*(R+x) for h,x in zip(H,T))+theta*r.diff(s)
dh = [k*x-h*theta for x,h in zip(rhs,H)]
constraint = sum(H[i]*H[i-1] for i in range(3))-k*rho
zero(sum((theta-h)*rate for h,rate in zip(H,dh))-k*drho+2*theta*constraint)
zero(sum(dh)+sum(h**2 for h in H)+k*(rho+sum(pressure))/2+2*constraint)
zero(sum(dh)+theta**2-k*sum(rhs))
print("Trace reversal, time equation, volume evolution and constraint propagation passed")

# Launch. C=1/5, q^2=1/96, F=1/3, a=2, Ydot=q/2, D_wedge=W=0.
H0 = [(Q(1,6)+Q(9,20)+Q(1,64))/2, Q(1,12), Q(1,12)]
theta0 = sum(H0)
M, b = Q(1,1000), Q(1,4096)
K = Q(1,100)
P2 = Q(1,36)-(K+M)/3
R0 = (P2+(K+2*Q(1,384))/3+Q(1,20))/2+M/6
assert R0 == Q(229,5760) and theta0 == Q(309,640)
assert P2 == Q(217,9000)
assert sum(H0[i]*H0[i-1] for i in range(3)) == Q(3,2)*R0
assert P2-2*b*M/3 > 0
print(f"Launch rho={R0}, theta={theta0}, P^2={P2}")

# Each normalized level or mean is in [0,2]. The active part has y=1-s/w >= 0.
y, h = sp.symbols("y h")
zero(y**2-2*y*h-((y-h)**2-h**2))
zero(3*y**2-4*y*h-10*h**2-(3*(y-2*h/3)**2-34*h**2/3))
w = (Q(1,20), Q(23,200))
S, J = sum(1/x for x in w), sum(1/x**2 for x in w)
a = 1-2*b
assert a > 4*b*J and 3*a > 2*b*Q(34,3)*J
assert 4*b*S/a < Q(29,1000) and 4*b*(J+S)/a < Q(493,1000)
assert 2*b*S == Q(165,11776)
for width in w:
    poly = (1-s/sp.Rational(width))**2
    zero(poly.subs(s,sp.Rational(width)))
    zero(poly.diff(s).subs(s,sp.Rational(width)))
print("All densities, all levels: dominant energy and 0 <= sound speed squared < 3/5")
print(f"Expansion: p/r <= {4*b*S/a}, sound speed squared <= {4*b*(J+S)/a}")
print(f"Mean launch p/r={2*b*S}, sound speed squared={2*b*(J+S)/(1+2*b*S)}")


def exp_upper(x):
    # Truncate before term 8. Later term ratios are at most x/9.
    return sum(x**i/factorial(i) for i in range(8))+x**8/factorial(8)/(1-x/9)


for index, (width, tmax, imax) in enumerate(zip(w,(107,253),(37,90)),1):
    assert (exp_upper(width)-1)/theta0 < Q(tmax,1000)
    assert width*exp_upper(width)/(3*theta0) < Q(imax,1000)
    print(f"Gate {index}: off by t={tmax}/1000, accumulated cycles < {imax}/1000")

# A model cell of initial physical volume L^3 has mean count chi*N/6.
# pi>3.14. Expansion confines the entire past light cone to an initial
# ball of radius 0.60 L or less until the final observation time.
D0 = 2**36
Nmax = M*b/(Q(314,100)*(D0-1))
assert 6/Nmax > 53*10**17
# Exact cancellation of pi in the volume of the ball.
assert M*b/(D0-1)*Q(3,5)**3*Q(2,9) < Q(18,10**20)
print("D=2^36: one element per L^3 requires chi>5.3e18, mean cone count < 1.8e-19 chi")
print("PASS")
