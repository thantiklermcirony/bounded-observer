"""R106. Causal reach, localized wave data and quantum energy. Python 3."""
from math import exp, expm1, log, cosh, cos, sin, sqrt, pi, ceil

from fractions import Fraction as Exact

q = 2**36
scale = 4096
k = 6*pi
h = log(2)
w = .05
switch = 3*log(1.5)
end = 1.25


def opt(t):
    return 3*expm1(t/3) if t < switch else exp(2*t/3)-.75


def bounds(x):
    L = exp(x)/2
    r = L*opt(end-x)
    cap = (4*pi/3)*r**3/L**2
    return r, cap, L*cap/q, (2/sqrt(3))**3*r**3/L**2


print("x         radius      ball energy   ball fraction    full-cube energy limit")
for x in (-1., 0., h, 1.):
    rad, cap, frac, cube = bounds(x)
    print(f"{x: .6f}  {rad:.8f}  {cap:11.8f}   {frac:.7e}    {cube:.8f}")
assert bounds(0)[1] < 7.815 and bounds(0)[2] < 5.69e-11
assert 1+exp(-.01)*(2*pi/1.125)*4/(3*w) > 148
cap0 = bounds(-.05)[1]
assert cap0 < 8.612 and exp(.0532)/2 < .528
assert 1/(1+1/1.003**2) < .502 and .1032*.528*.502 < .02736
assert 2*8.612*.02736 < .472
assert 2*pi/1.125*exp(-.05)/2/1.001 > 2.65
assert 2*pi/1.125*.528*1.001/.999 < 2.96 < pi
print("Budgeted relative phase < .472. Original central rest phase in (2.65, 2.96).")
for power in (36, 48):
    needed = sqrt(3)/2*(4*2**power)**(1/3)
    earliest = 1.5*log(needed+.75)
    assert abs(opt(earliest)/needed-1) < 1e-12
    print(f"x required for the whole central slice, q=2^{power}: >= {earliest:.6f} (rounded)")

# Certify sharpness by composing constant-control solutions of the reach ODE.
def segment(value, dt, u):
    rate = 1-2*u/3
    return exp(rate*dt)*value+u*expm1(rate*dt)/rate


for t in (.01, .25, .75, 1.25, 2.25, 18.):
    top = segment(0., min(t, switch), 1.)
    top = segment(top, max(0, t-switch), .5)
    assert abs(top/opt(t)-1) < 1e-12
    for mask in range(2**10):
        val = 0.
        for j in range(10):
            val = segment(val, t/10, .5 if (mask >> j & 1) else 1.)
        assert val <= top*(1+1e-12)
print("Analytic switch attains the envelope. 6144 two-endpoint control paths checked.")

# Exact calibration and equal populations from R105 Fixed.
def area(a):
    r = exp(a*h)
    return 2*pi/((r+1/r)*cosh(h)**a-2)


A, Ar = area(2/3), area(1)
omega = k/scale
R = .041/scale
S = 2*R
vmin = exp(-.06)/2
vmax = exp(.06)/2*1.00001*exp(.003*1.06)
assert vmin**(2/3)/2.002 > .29 and vmax**(2/3)/1.998 < .34
assert (exp(-.6)/2)**(2/3)/2.002 > .20 and .54*.20 > S*scale
vlaunch = vmin*1.00001*exp(.003*.94)
assert .12*.34 < R*scale and vlaunch**(1/3) < .8 and (1.001/vmin)**2 < 5
v = omega*.34*(A+.12)
lower = omega*.29*A/2-(expm1(v)-v)
assert lower > .0071
def witness(beta):
    return 2*beta*sqrt(1+beta**2)/(1+2*beta**2)
assert witness(.0071) > .014
print(f"Middle pulse: beta lower estimate {lower:.9f}, local invariant > .014")


# Independent integration through the three pulses up to the local sample.
def f(s):
    j = round(s/h)
    offset = s-h*j
    if abs(offset) >= w or abs(j)>1:
        return 1., 1.
    profile = 4/(3*w)*cos(pi*offset/(2*w))**4
    def make(a, area):
        return 1+area*(1 if j == 0 else exp(-a*j*h)/2)*profile
    return make(1, Ar), make(2/3, A)


def rhs(s, y, on):
    ell, W, a, b, eta = y
    V = exp(ell)
    m, z = f(s)
    P = sqrt(W**2-(V*m+V**(2/3)*z)/q)
    dh = V**(2/3)/(2*P)
    if on:
        return W/P,(V*m+2*V**(2/3)*z/3)/(2*q*P),-1j*omega*dh*z*b,-1j*omega*dh*a/z,dh
    return W/P,(V*m+2*V**(2/3)*z/3)/(2*q*P),0.,0.,dh


def step(y, d, t):
    return tuple(a+b*t for a,b in zip(y,d))


def run(count):
    W = 1.
    for _ in range(10):
        v = W*exp(-1)/2
        W = sqrt(1+(v+v**(2/3))/q)
    y = (log(W/2)-1,W,1.+0j,1.+0j,0.)
    times = [0.]
    for start, stop in zip((-1.,-.6,-.06),(-.6,-.06,.06)):
        n = ceil((stop-start)*count)
        ds = (stop-start)/n
        on = start == -.06
        for j in range(n):
            s = start + j*ds
            a = rhs(s,y,on)
            b = rhs(s+ds/2,step(y,a,ds/2),on)
            c = rhs(s+ds/2,step(y,b,ds/2),on)
            d = rhs(s+ds,step(y,c,ds),on)
            y = step(y, (i+2*j+2*l+m for i,j,l,m in zip(a,b,c,d)),ds/6)
        times.append(y[-1])
    alpha,beta = (y[2]+y[3])/2,(y[2]-y[3])/2
    assert abs(abs(alpha)**2-abs(beta)**2-1)<1e-10
    assert abs(beta)>lower
    assert times[2]-times[1] > S*scale and times[3]-times[2] < R*scale
    # Build the real E,B in rotating coordinates for many carrier phases.
    for i in range(100):
        phase = complex(cos(i),sin(i))
        ea,ba = 1j*(alpha-beta)*phase,(alpha+beta)*phase
        e2,b2,eb = abs(ea)**2,abs(ba)**2,(ea*ba.conjugate()).real
        measured = sqrt((e2-b2)**2+4*eb**2)/(e2+b2)
        assert abs(measured-witness(abs(beta)))<1e-12
    return times[2]-times[1],times[3]-times[2],abs(beta),witness(abs(beta))


a,b = run(8000),run(16000)
assert max(abs(i-j) for i,j in zip(a,b))<1e-9
print("Scaled preparation reach, observation reach, beta, local invariant")
print(" ".join(f"{x:.9f}" for x in b))

# Lowest shell cost of constraint-compatible initial data. Higher harmonics
# have smaller energy per boundary norm. The analytic lower estimate uses cos.
z = k*R
cap = 1+5/7
floor = 1+5/7*(1-z*z/10)**2
assert cap-floor<6e-9
print(f"Compact energy / interior energy in [{floor:.10f}, {cap:.10f}] (rounded)")
# Rational interval for the first two normal harmonics. The code uses
# 3.1415926535 < pi < 3.1415926536. Radius .041/4096 is fixed here.
zlo, zhi = [6*Exact(x)*Exact(41,1000*4096) for x in ("3.1415926535","3.1415926536")]
b1, b2 = Exact(5,7), Exact(67,186)
assert b2 == (Exact(1,2)+Exact(32,3))/31
f1lo, f1hi = (1-zhi**2/10)**2, (1-zlo**2/10+zhi**4/280)**2
f2lo = 5*(zlo/5-zhi**3/70)**2
lower_cost = 1+b1*f1lo+b2*f2lo
upper_cost = 1+b2+(b1-b2)*f1hi
assert 0 < upper_cost-lower_cost < Exact(1,10**16)
print(f"First two harmonics give cost ratio {float(lower_cost):.13f} (rounded)")

j = 10739
vol = 4*pi/3*S**3
B = (vol*(12*j*(j+1)+2*(1+log(j)))+1/(j+1))/(2*pi)
assert B < 1.111*S
Eneeded = -log(4*.005*.995)/(1.111*.8*scale*S)
Ecell = 5*(4*pi/3)*(.8*scale*S)**3
assert Eneeded > 53 and Ecell < .006
print("Coherent packet vs vacuum, success .995: proper energy > 53")
print("Unperturbed entire support-ball energy < .006")
print("PASS")
