"""Rational estimate for the paired continuum model and five smaller ODE comparisons."""
from fractions import Fraction as F
from math import cos, pi, sin, sqrt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import numpy as np

if not __debug__:
    raise RuntimeError("Replay requires Python assertions.")

P = 2**40
L = 100000
Q = 1024
# pi < 22/7, sqrt(2) > 1.414. Estimated quantities below are upper
# bounds except for m and kmin, which are lower bounds.
pi_hi = F(22,7)
vlo = F(1414,1000)
assert vlo**2 < 2
c = pi_hi/vlo
z = F(35,16)*c/(2*P)
m = 1-z-F(Q,2*P)
nu = 2*z/m
alpha = pi_hi*(1-m)/m + nu
kmin = 2*P*vlo*m
delta = (1+nu)/kmin
dot = 12*L*z
ddot = dot+120*L**2*z
assert m>dot and 4*m>5*dot+ddot and 8*m>2*dot+ddot
assert m>0 and 4*nu<1 and delta<L
assert alpha<F(148,10**11) and nu<F(443,10**14)
# exp(x) <= 1/(1-x) for 0 <= x < 1. exp(-nu) >= 1-nu.
E = 1/(1-4*nu)
B = (1+alpha)/(1-3*nu)-(1-nu)
outside = E*(6+2*delta)/(L-delta)
wrong = E*L*B*B/(2*(L-delta))
leak = ((F(1415,1000)*20*pi_hi+(20*pi_hi)**2/(4*P))/Q)**10
assert F(1415,1000)**2>2
assert leak**2 < F(1,10**21)
assert outside < F(6000001,10**11)
assert wrong < F(2,10**18)
assert 1-outside-wrong-leak**2>F(999939999,10**9)
for k,v in [('maximal log variation',nu),('phase error',alpha),('stress second derivative',ddot),
            ('end regions',outside),('internal error on storage interval',wrong),
            ('rejected band weight',leak**2)]:
    print(k,format(float(v),'.9g'))
print("Rational check. Unconditional joint success > 0.999939999.")

# Independent ODE test at a smaller carrier. Columns are y and y'/k0.
# Free propagation and the plateau integral use analytic trigonometric expressions.
p = 8
length = 64
C = pi/sqrt(2)
def free(u,k,d):
    a,b = u
    return np.array([a*cos(k*d)+b*sin(k*d), b*cos(k*d)-a*sin(k*d)])
def form(k,d):
    c = sin(2*k*d)/(4*k)
    s = sin(k*d)**2/(2*k)
    return np.array([[d/2+c,s],[s,d/2-c]])
def pulse(u,k,sgn):
    def rhs(x,Y):
        a,b,_ = Y
        f=140*x**3*(1-x)**3
        return [k*b, -(k+sgn*4*p*C*f/k)*a, a*a]
    sol=solve_ivp(rhs,(0,1),[*u,0.],method='DOP853',rtol=2e-12,atol=1e-13)
    assert sol.success
    return sol.y[:2,-1],sol.y[2,-1]
def shoot(k,sign):
    u=np.array([0.,1.])
    N=u@form(k,2)@u
    v,N1=pulse(free(u,k,2),k,sign)
    N=N+N1+v@form(k,length-6)@v
    w,N2=pulse(free(v,k,length-6),k,-sign)
    N=N+N2+w@form(k,2)@w
    return free(w,k,2),N,v
center=round(2*p*sqrt(2)*length/pi)
print("Small carrier. Mode, clock offset, joint success, flag after splitting")
for j in range(center-2,center+3):
    k=brentq(lambda x:shoot(x,1)[0][0], (j-.45)*pi/length,(j+.45)*pi/length,xtol=1e-14)
    yp,np2,hp=shoot(k,1)
    ym,nm2,hm=shoot(k,-1)
    assert max(abs(yp[0]),abs(ym[0])) < 1e-9
    r=np2/nm2
    assert abs(r-yp[1]**2)<1e-9
    D=(np2+r*r*nm2)/2
    M=form(k,length-6)
    good=(hp-r*hm)@M@(hp-r*hm)/(4*D)
    bad=(hp+r*hm)@M@(hp+r*hm)/(4*D)
    outside_mode=1-(hp@M@hp+r*r*(hm@M@hm))/(2*D)
    assert 0<bad<.02 and .88<good<1 and outside_mode>0
    assert abs(good+bad+outside_mode-1)<1e-12
    # Split-sector dephasing leaves each W eigenstate balanced on the flag.
    split=(np2+r*r*nm2)/(4*D)
    assert split==.5
    print(f'{j:4d}  {k*k/(4*p)-2*p:+.6f}  {good:.7f}  {split:.1f}')
print('PASS')
