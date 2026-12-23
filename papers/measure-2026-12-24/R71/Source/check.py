"""Autonomous gradient probe. Exact reductions, analytic bounds with Arb, and independent ODE diagnostics."""
from flint import arb as A, ctx
from scipy.integrate import solve_ivp
import numpy as np
import sympy as sp
ctx.prec=192
# Geodesic plane embedded in the warped target.
a,q,u,d,m,p,L=sp.symbols('a q u d m p L',real=True)
W=1+a*a*u*u
Kfiber=q+a*a
# u=S_q(f), d=C_q(f), m=f', p=k^2 e^(2s), L=w(X)>0.
# Test both geodesic and angular equations separately, with no radial division.
def rem(z):
    num=sp.cancel(z).as_numer_denom()[0]
    return sp.expand(num).subs(d**2,1-q*u*u).expand().subs(L**2,W).expand().simplify()
def deriv(z):
    return sp.diff(z,u)*d+sp.diff(z,d)*(-q*u)+sp.diff(z,L)*a*a*d*u/L
Xf=a*u/L
Rf=L**-2
wp=a*d
assert rem(Xf**2+L**2*Rf**2-1)==0
assert rem(deriv(Xf)-L*wp*Rf**2)==0
assert rem(deriv(Rf)+2*wp/L*Xf*Rf)==0
assert rem(deriv(u/L)-(d/L)*Rf)==0
assert rem(deriv(d/L)+Kfiber*(u/L)*Rf)==0
assert rem(Xf*u*d-L*wp*(u/L)**2)==0
assert rem(Rf*u*d-(u/L)*(d/L))==0
assert rem(wp**2+q*L**2-Kfiber)==0
assert rem(deriv(wp)+q*L*Xf)==0
print("Warped wave-map reduction: both component equations, induced metric and curvature checks passed.")
s,k,b=sp.symbols("s k b")
# b=q v^2. Coefficients through order 6 in the excess including k^2 v^2.
h=s-k*k*s**3/6
w=sp.series(sp.exp(2*s)*(h**2-b*h**4/3),s,0,5).removeO()
F=sp.integrate(sp.integrate(w,s),s)
assert sp.expand(F-s**4/12-s**5/10-(6-k*k-b)*s**6/90)==0
print("Small-time coefficients: 1/12, 1/10, (6 - K^2 - q v^2)/90.")
# An inhomogeneous target curvature check in units v=1, K=1. Use two warps
# w(x)=exp(x+d x^2) on a flat battery. At x=0 only mixed curvature changes.
def jet(d):
    x,y=sp.Integer(0),s
    trunc=lambda z,n:sp.series(z,s,0,n+1).removeO().expand()
    for n in range(5):
        g=1+2*d*x
        m=trunc(sp.exp(2*(x+d*x*x)),n)
        A0=trunc(g*m*(sp.diff(y,s)**2-sp.exp(2*s)*y*y),n).coeff(s,n)
        A1=trunc(-2*g*sp.diff(x,s)*sp.diff(y,s)-sp.exp(2*s)*y,n).coeff(s,n)
        x+=s**(n+2)*A0/((n+1)*(n+2))
        y+=s**(n+2)*A1/((n+1)*(n+2))
    H=trunc(sp.exp(2*(s+x+d*x*x))*y*y,6)
    return sp.integrate(sp.integrate(H,s),s).expand()
j0,j1=jet(0),jet(-sp.Rational(1,2))
assert j0.coeff(s,6)==j1.coeff(s,6)==sp.Rational(1,15)
assert j0.coeff(s,8)!=j1.coeff(s,8)
print("Same vertical curvature, different mixed curvature. Eighth-order difference",(j0-j1).coeff(s,8))
T=A(1)/4
v0=A(6)/4096
assert T.exp()-1<A(7)/20
# Uniform in independent 1% errors in v and |K|. c=q/4096^2.
def wfn(c,x):
    if c==0:
        return x*x
    l=A(abs(c)).sqrt()*6
    return ((l*x).sin()/l)**2 if c>0 else ((l*x).sinh()/l)**2
r=(T/2).exp()
alpha=r*r+2*r+3
eta=2*alpha-4
assert 1+alpha+eta<17
xx=sp.symbols('xx')
AA=xx**2+2*xx+3
assert sp.expand((xx**4-1)-AA*(xx**2-1)+(2*AA-4)*(xx-1))==0
def enclosure(c,err):
    a,b=1-err,1+err
    z=A(abs(c)).sqrt()*6*b
    J=b*b*(2*T).exp()
    # l(s) <= h(s) <= s. Test monotonicity and field chart.
    if c<0:
        assert J*((2*z*T).cosh()-1)/(4*z*z)<1
        assert (z*T).cosh().log()<2
        def low(x):
            return x-J*((2*z*x).sinh()-2*z*x)/(8*z**3)
    else:
        assert z*T<A.pi()/2 and J*T*T/2<1
        def low(x):
            return x-J*x**3/6
    assert low(T)>0
    # Riemann enclosure with the linear kernel integrated exactly on each cell.
    N=1024
    s=T/N
    il=iu=A(0)
    ca,cb=[A(0)]*3,[A(0)]*3
    for j in range(N):
        x,y=j*s,(j+1)*s
        lin=(3*(x+y)/2 if j<N//4 else T-(x+y)/2)*s
        l=a*a*v0*v0*(2*x).exp()*wfn(c,a*low(x))
        h=b*b*v0*v0*(2*y).exp()*wfn(c,b*y)
        il+=lin*l
        iu+=lin*h
        for idx,n in enumerate([N,N//2,N//4]):
            if j<n:
                weight=(n*s-(x+y)/2)*s
                ca[idx]+=weight*l
                cb[idx]+=weight*h
    return (il,iu),(ca[0]-alpha*cb[1]+eta*ca[2],cb[0]-alpha*ca[1]+eta*cb[2])
ranges={}
clean={}
nominal={}
guard={1:(64,72),0:(87,99),-1:(118,137),-2:(158,190)}
for c in [1,0,-1,-2]:
    nominal[c]=enclosure(c,A(0))[0]
    ranges[c],clean[c]=enclosure(c,A(1)/100)
    lo,hi=ranges[c]
    i,j=guard[c]
    assert lo>A(i)/10**11 and hi<A(j)/10**11
    print("Arb 192. q / 4096^2 = %2d, +/-1%% K and v. R between"%c,lo.str(10),hi.str(10))
    print("  Hidden-gradient-cancelled R between",clean[c][0].str(10),clean[c][1].str(10))
for l,r in [(1,0),(0,-1),(-1,-2)]:
    # Each D has absolute error at most 1.5e-11, so the two R radii total 1.5e-10.
    assert ranges[r][0]-ranges[l][1]>A(15)/10**11
    assert clean[r][0]-clean[l][1]>34*A(35)/10**13
print("The four 1% calibration bands remain disjoint with 1.5e-11 error per clock increment.")
print("The corrected bands remain disjoint with 3.5e-12 error per clock increment.")
# Hidden polarization gradient. Flat radial evolution scales quadratically with power.
B=((2*T).exp()-1)/2-2*((T/2).exp()-1)
all_hidden=B*v0**2/2
L0,U0=nominal[0]
L1,U1=nominal[-1]
assert all_hidden>U1 and L1>U0
imin=(L1-U0)/(all_hidden-U0)
imax=(U1-L0)/(all_hidden-L0)
assert imin>A('0.005') and imax<A('0.007')
print("To counterfeit the nominal negative-curvature R with a static polarization gradient")
print("and matched initial power, the diverted power fraction lies between",imin.str(9),imax.str(9))
# Independent finite-dimensional diagnostics. Coordinates X/radius and battery
# radius divided by radius retain the same dimensionless chart at either normalization.
def simulate(c,k=1):
    radius=1/4096/np.sqrt(max(1,abs(c)))
    v=6./4096
    g=float(np.sign(c))
    z=v/radius
    b=1+g
    def warp(x):
        if g==0:
            return 1+x,1.
        if g==-1:
            return np.exp(x),np.exp(x)
        return np.cos(x)+np.sin(x),np.cos(x)-np.sin(x)
    def fiber(r):
        if b==0:
            return r,1.
        return np.sin(r*np.sqrt(b))/np.sqrt(b),np.cos(r*np.sqrt(b))
    def fields(s,Y):
        x,dx,y,dy,D=Y
        w,dw=warp(x)
        u,du=fiber(y)
        G=k*k*np.exp(2*s)
        H=dx**2+w*w*(dy**2+G*u*u)
        return dx,w*dw*(dy*dy-G*u*u),dy,-2*dw*dx*dy/w-G*u*du,H/2
    def radial(s,Y):
        x,dx,D=Y
        if g==0:
            u,d=x,1.
        elif g>0:
            u,d=np.sin(x),np.cos(x)
        else:
            u,d=np.sinh(x),np.cosh(x)
        G=k*k*np.exp(2*s)
        return dx,-G*u*d,(dx*dx+G*u*u)/2
    def ode(f,y):
        iv=solve_ivp(f,[0,.25],y,method="DOP853",atol=1e-14,rtol=1e-12,
                     max_step=.002,t_eval=np.linspace(0,.25,101))
        assert iv.success
        return iv.y
    x,dx,y,dy,D=ode(fields,[0.,0.,0.,z,0.])
    u,du,E=ode(radial,[0.,z,0.])
    assert max(abs(D-E))<1e-12 and max(abs(x))<2.
    result=radius**2*(D[-1]-4*D[25])
    if k==0:
        assert abs(result)<1e-19
        if c<0:
            assert max(abs(dx/z-np.tanh(z*np.linspace(0,.25,101))))<1.e-12
            assert max(abs(y-np.tanh(z*np.linspace(0,.25,101))))<1.e-12
    elif k==1:
        lo,hi=nominal[c]
        assert lo<A(float(result))<hi
        print("ODE diagnostics q / 4096^2 = %2d. Final theta %.8f, R %.9g"%(c,x[-1],result))
    return result
for c in [1,0,-1,-2]:
    simulate(c,0)
    R=simulate(c)
    assert abs(R-simulate(c,-1))<1.e-20
print("Homogeneous blindness and sign reversal of K passed for all four geometries.")
