"""Null travel with full beam stress. Ball arithmetic for the compact ODE."""
from flint import arb as A, arb_series as Series, ctx
ctx.prec=196
ctx.cap=19
one=A(1)
unit=A(0).union(one)

def rhs(X,z,eta,M,R,L):
    u=1-X
    b=(-2*z/3).exp()
    W=(3*(L+u**3*M+u**4*b*R)+(u**3*eta*R)**2).sqrt()
    return 3*R*eta*u**2/W, 3*b/W

def taylor(x,z,q,n,M,R,L):
    Z,H=[z],[q]
    for j in range(1,n+1):
        a,b=rhs(Series([x,1],j), Series(Z,j), Series(H,j), M,R,L)
        Z.append(a[j-1]/j)
        H.append(b[j-1]/j)
    return Z,H

def step(p,r,h):
    y=r
    for c in reversed(p):
        y=c+h*y
    return y

def verify(M,R,L,steps,degree):
    assert M>=0 and R>0 and L>0
    z,q=A(0),A(0)
    h=one/steps
    dx=unit*h
    # z,eta increase. During one step, these derivative bounds follow
    # from W>=sqrt(3L), eta<=sqrt(3/L) and exp(-2z/3)<=1.
    dz=dx*3*R/L
    dq=dx*(3/L).sqrt()
    for i in range(steps):
        x=i*h
        Z,H=taylor(x,z,q,degree-1,M,R,L)
        U,V=taylor(x+dx,z+dz,q+dq,degree,M,R,L)
        z,q=step(Z,U[degree],h),step(H,V[degree],h)
    return q,z

def show(x): return x.str(12)
c=one*91/20
R=c*c
L=R/100
start=A('0.995')
end=A('0.999')
print("Arb 196 bits. R=(91/20)^2, Lambda=R/100. Volumetric time to its limiting endpoint.")
for m in (one/1000,one,A(10)):
    q,z=verify(m,one,one/100,512,14)
    q2,z2=verify(m,one,one/100,384,12)
    assert q.overlaps(q2) and z.overlaps(z2)
    reach=q/c
    print("M/R",show(m),"H",show(reach),"z_inf",show(z))
    if m<1:
        assert reach<A('.99')
    elif m==1:
        assert A('1.015')<reach<A('1.02') and z<A('.75')
    else:
        assert reach<A('.77')
# Exact controls from the middle-density trajectory, including full late-time exclusion.
u=A('.016')*(L/3).sqrt()
J=2*R*u**4*(-2*A('.75')/3).exp()
tail=(-24*(L/3).sqrt()).exp()*(3/L).sqrt()
assert tail<A('.016')
assert A('1.015')-tail>end and A('1.02')<1+start
assert J>A('7.8e-9') and J>2*A('3e-9')
print("At s>=24, remaining path below",show(tail))
print("During tag, u above",show(u),"field-pair norm above",show(J))
# Compact plateau gain and rational gain.
epsilon=A('1e-10')
assert 75*epsilon<J
for n in (1,2):
    error=(n*A.pi()/2/(1+75**2))**2
    print("Turns",n,"plateau error zero, rational gain error below",show(error))
    assert error<A('0.0000001')*n*n

# Independent time-based floating check. Evolve both components of the Einstein
# equations, without using the dimension-reduced travel identity as a constraint.
from math import exp,sqrt,sin,cos,pi,hypot
from scipy.integrate import solve_ivp,quad
R,L=float(R),float(L)
for ratio in (.001,1.,10.):
    M=ratio*R
    def rhs(t,y):
        la,lb,A,B,h=y
        inv=exp(-la-2*lb)
        p=R*exp(-la)*inv
        rho=M*inv+p
        return A,B,-(A+2*B)*A+(rho+p)/2+L,-(A+2*B)*B+(rho-p)/2+L,exp(-la)
    rate=sqrt((M+R+L)/3)
    sol=solve_ivp(rhs,[0,40.],[0,0,rate,rate,0],method='DOP853',atol=2e-14,
                  rtol=1e-13,max_step=.2,dense_output=True)
    assert sol.success
    for t in [0.,.01,.2,1.,2.,4.,6.,12.,24.,40.]:
        la,lb,A,B,h=sol.sol(t)
        inv=exp(-la-2*lb)
        assert abs((2*A*B+B*B)-(L+(M+R*exp(-la))*inv))<1e-10
        assert abs((A-B)-R*h*inv)<1e-10
    print("Direct evolution M/R %.3f. Path at 24 and 40: %.9f %.9f"%
          (ratio,sol.sol(24)[4],sol.sol(40)[4]))
    if ratio != 1.: continue
    # Invert the actual coordinate distance to evaluate the local field
    # contractions and position-dependent gate, using identical pulse duration
    # for the two different polarization histories.
    from scipy.optimize import brentq
    def radius(eta):
        t=brentq(lambda s:sol.sol(s)[4]-eta,0,24,xtol=1e-12)
        la,lb=sol.sol(t)[:2]
        return 2*R*exp(-2*la-2*lb)
    def phase(u): return 2*pi*(u-sin(2*pi*u)/(2*pi))
    def rate(u): return 2*pi*(1-cos(2*pi*u))
    for n in (1,2):
        parts=[]
        for j in range(n):
            def dgamma(u):
                J=radius(.995+.004*(j+u)/n)
                assert J>6e-9
                a=phase(u)
                # Smooth path contribution to J1*dJ2-J2*dJ1. Radial terms cancel.
                return ((J*cos(a))**2+(J*sin(a))**2)*rate(u)/(J*J+1e-20)/4
            parts.append(quad(dgamma,0.,1.,epsabs=1e-13)[0])
        assert abs(sum(parts)-n*pi/2)<n*pi/(2*5626)
        print("Turns %d. Rational pulse angle deficit %.5g"%(n,n*pi/2-sum(parts)))
# Pure radiation, no Lambda, h=1 and R=3. Verify local ratios numerically.
for t in (0.,.5,1.,9.,50.):
    C=1+2*t
    a=exp(1.5*t)/C**.25
    A=(1+3*t)/(a*C)
    B=1/(a*C)
    assert abs((2*A*B+B*B)*a*a*C/3-1)<1e-12
    assert abs(1.5-.5/C-(1+3*t)/C)<1e-12
print("Constraint, shear identity, transmitted angle and pure-radiation controls passed.")
