"""Classical inverse from integrated data, a finite-kernel obstruction and a synthetic test."""
import sympy as S
import numpy as np
from numpy.polynomial import Chebyshev as Ch
from scipy.integrate import solve_ivp, cumulative_simpson
from scipy.special import roots_legendre
from flint import arb as A,ctx
ctx.prec=192
u,y,n=S.symbols("u y n",positive=True)
assert S.simplify(16*(1/(n+5)-2/(n+7)+1/(n+9))-128/((n+5)*(n+7)*(n+9)))==0
f=S.Function('f')(u)
D=lambda z:S.diff(z,u)/(2*u)
assert S.simplify(D(D(D(u**8*f/8)))/u**3 -
    (192*f/u+123*S.diff(f,u)+21*u*S.diff(f,u,2)+u**2*S.diff(f,u,3))/64)==0
r=S.Function("r")(u)
B=r/S.diff(r,u)
assert S.simplify(S.diff(B,u)-1+S.diff(r,u,2)/r*B**2)==0
print("Moment kernel, third derivative and curvature-ratio identity checked symbolically.")
# A polynomial bump with finite regularity is sufficient for this exact cancellation check.
b=(1-u*u)**14
p=S.diff(b,u,9).expand()
def integral(poly):
    return sum(c*S.Rational(2,i+1) for (i,),c in S.Poly(poly,u).terms() if i%2==0)
assert p!=0 and all(integral(p*u**k)==0 for k in range(9))
assert integral(p*u**9)!=0
print("Nonzero ninth derivative invisible to every polynomial kernel through degree eight on its support.")
# Exact leading response coefficients from the pole and a blind two-number calibration.
rho0=A(1)/6
def moment(j):
    return A(128)/((5+j)*(7+j)*(9+j))
def gain(j):
    return (A(1)/2-A(1)/2**(j+1))*moment(j)
c3=gain(2)*rho0**3/2
c4=gain(3)*2*rho0**4/3
r2,r3=c3/gain(2),c4/gain(3)
r0=3*r3/(4*r2)
assert abs(1/r0-6)<A('1e-48') and abs(2*r2/r0**3-1)<A('1e-48')
print("Origin coefficients",c3.str(11),c4.str(11),"return speed 6 and squared twist 1.")
# A warped surface whose curvature changes with radius.
U=1.3
def angular(x):
    return np.sinh(x)*(1+.12*x*x*np.exp(-x*x))
def slope(x):
    return np.cosh(x)*(1+.12*x*x*np.exp(-x*x))+np.sinh(x)*.24*x*(1-x*x)*np.exp(-x*x)
def eq(x,y):
    s,rho=y
    return [rho,np.exp(2*s)*angular(x)*slope(x)*rho**3]
sol=solve_ivp(eq,[0,U],[0.,1/6],rtol=1.e-13,atol=2.e-15,method="DOP853",max_step=.01,dense_output=True)
assert sol.success
a,w=roots_legendre(96)
x=(1+a)/2
weight=w*8*x**4*(1-x*x)**2
def data(L):
    vals=sol.sol((L[:,None]*x).ravel())[1].reshape(len(L),len(x))
    return L*(vals@weight)
widths=U*(1+np.cos((np.arange(80)+.5)*np.pi/80))/2
C=.5*data(widths)-data(widths/2)
grid=np.linspace(0,U,2401)
def recover(values,deg):
    # Fit C/R in a polynomial basis, then apply the equivalent Euler derivative formula.
    f=Ch.fit(widths,values/widths,deg,domain=[0,U])
    u=Ch.identity(domain=[0,U])
    for i in (5,7,9): f=u*f.deriv()+i*f
    d=(f-f(0)-u*f.deriv()(0))/64
    rho=np.full_like(grid,float(r0))
    rhop=np.zeros_like(grid)
    for j in range(27):
        rho+=d(grid/2**j)
        rhop+=d.deriv()(grid/2**j)/2**j
    s=cumulative_simpson(rho,x=grid,initial=0.)
    S2=cumulative_simpson(2*rhop*np.exp(-2*s)/rho**3,x=grid,initial=0.)
    return rho,np.sqrt(np.maximum(S2,0.))
rho_true=sol.sol(grid)[1]
for deg in (14,18,22):
    rh,s=recover(C,deg)
    dr=max(abs(rh-rho_true))
    ds=max(abs(s-angular(grid)))
    print("Degree %d. Max sampled density error %.3g and angular error %.3g"%(deg,dr,ds))
    if deg==18: assert dr<1e-6 and ds<1e-4
perturbation=1e-10*np.cos(17*np.arccos(2*widths/U-1))*widths
rh,s=recover(C+perturbation,18)
print("Structured error at most 1.3e-10 in the responses. Max sampled angular error %.3g"%max(abs(s-angular(grid))))
assert max(abs(s-angular(grid)))>.001
