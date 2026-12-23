"""Meeting in an expanding space. The first block encloses the estimates.
The second block is a separate floating point trajectory and coordinate check."""
from flint import arb as A, ctx
import numpy as np
from scipy.integrate import solve_ivp
from math import sin,cos,pi,sqrt,hypot
ctx.prec=192
E0=A(2).sqrt()+A(5).sqrt()
L,P,N=2**40,2**34,2**32
delta=E0*N*P/L**2
upper=((delta/3).sqrt()+delta/2).exp()
def rel(a):
    return (1/(1+a*a).sqrt()+1/(1+4*a*a).sqrt())/a
assert upper<A('1.01')
assert rel(upper)>1 and rel(A(1))*A('0.85')<1
assert A('0.85')/A(2).sqrt()>A('0.60')
assert 2*((1+upper**2)/(1+4*upper**2)).sqrt()>A('1.26')
print("L=2^40 P=2^34 N=2^32 per stream")
print("delta",delta.str(12),"upper scale at t<=L",upper.str(12))
print("lower relative rate",rel(upper).str(12),"return in (0.85,1) L, proper ratio >1.26")

# Solve both directional Einstein equations without substituting the constraint.
def quantities(a,b,c):
    f,g=hypot(1,1/a),hypot(2,1/a)
    rho=c*(f+g)/(a*b*b)
    pressure=c*(1/f+1/g)/(a**3*b*b)
    return f,g,rho,pressure

def orbit(d,stop):
    c=d/float(E0)
    def rhs(t,y):
        a,b,H,J=y[:4]
        f,g,rho,p=quantities(a,b,c)
        return (a*H,b*J,-H*(H+2*J)+(rho+p)/2,-J*(H+2*J)+(rho-p)/2,
                1/(a*a*f),-1/(a*a*g),1/f,2/g)
    def meeting(t,y): return y[4]-y[5]-1
    meeting.terminal=True
    h=sqrt(d/3)
    o=solve_ivp(rhs,(0,stop),[1,1,h,h,0,0,0,0],method="DOP853",rtol=2e-13,
                atol=2e-15,events=meeting,dense_output=True,max_step=min(stop/64,1))
    assert o.success
    for y in o.sol(np.linspace(0,o.t[-1],241)).T:
        a,b,H,J,X,Y=y[:6]
        _,_,rho,p=quantities(a,b,c)
        assert 0<p<rho and abs((2*H*J+J*J)/rho-1)<2e-10
        assert abs((H-J)*a*b*b/c-(X-Y))<2e-10
    return o
o=orbit(float(delta),1)
T=o.t[-1]
a,b,H,J,X,Y,U,V=o.y[:,-1]
assert 0.85<T<1 and .6<U<V<1 and V/U>1.26
print("Numerical reunion t/L %.12f  xA/L %.12f  xB/L %.12f"%(T,X,Y))
print("a %.12f b %.12f  proper times /L %.12f %.12f  ratio %.10f"%(a,b,U,V,V/U))
print("Relative split of expansion rates (Ha-Hb)/(Ha+2Hb) %.12f"%((H-J)/(H+2*J)))
# New coordinate t'=t+zeta sin(2 pi x)/(2 pi), dimensionless.
# Integrate the proper time element using the off-diagonal metric.
for x0 in (0,.125,.375,.75):
    for zeta in (-.8,.5):
        def tilt(x): return zeta*sin(2*pi*x)/(2*pi)
        start,end=tilt(x0),T+tilt(x0+X)
        assert abs(end-T-tilt(x0+Y))<1e-12
        for mass,sign,xgoal,target in [(1,1,X,U),(2,-1,Y,V)]:
            def transformed(t,y):
                x=y[0]
                t0=t-tilt(x)
                A0=o.sol(t0)[0]
                v=sign/(A0*A0*hypot(mass,1/A0))
                slope=zeta*cos(2*pi*x)
                vel=v/(1+slope*v)
                return (vel,sqrt((1-slope*vel)**2-(A0*vel)**2))
            q=solve_ivp(transformed,(start,end),(x0,0),rtol=2e-13,atol=1e-15,method="DOP853")
            assert q.success and abs(q.y[0,-1]-x0-xgoal)<2e-11
            assert abs(q.y[1,-1]-target)<2e-11
        if x0==0: print("Tilt %+.1f  coordinate interval %.10f  same proper times"%(zeta,end-start))
print("16 tilted worldlines and both gravitational identities passed.")
for d in [1,4,9,16]:
    s=orbit(d,100)
    print("delta=%d  t/L %.8f  relative turns %.8f"%(d,s.t[-1],s.y[4,-1]-s.y[5,-1]))
    assert (s.status==1)==(d<16)
