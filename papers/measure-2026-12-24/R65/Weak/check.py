"""Enclose the shrinking-drive calibration, then test the common-carrier phase."""
from flint import arb as B, arb_series as S, ctx
from math import sin,cos,sinh,cosh,exp,expm1,pi,sqrt
from scipy.integrate import solve_ivp
if not __debug__:
    raise RuntimeError("enable assertions")
ctx.prec=190
ctx.cap=23
eta=B(1)/256

def derivatives(v,tau):
    V=S([v,1],21)
    s,d=V-1,2-V
    rate=(3*V**3*((15+d**3)/16+eta*s**2)).sqrt()
    rho=1/rate
    wt=s**4*d**6
    b=3*V*d**3*s**2/2
    g=(4*V.log()/3).exp()*(tau+rho.integral())**2
    out=[rho,rho*wt*b,rho*wt*b*s,rho*wt*g,rho*wt*g*s]
    assert min(t.prec for t in out)>=18
    return out

def enclose(N):
    u=[B(0)]*5
    step=B(1)/N
    span=B(0).union(step)
    for i in range(N):
        v=1+i*step
        init=derivatives(v,u[0])
        box=derivatives(v+span,u[0]+span)
        for j,(f,b) in enumerate(zip(init,box)):
            inc=b[17]/18
            for k in reversed(range(17)):
                inc=f[k]/(k+1)+step*inc
            u[j]+=step*inc
    T,b,bs,g,gs=u
    assert b>0 and T<B('0.35')
    c=bs/b
    R=gs-g*c
    gain=3*R/(2*B.pi())
    assert 0<c<1 and (bs-c*b).contains(0)
    assert B('3.07e-7')<gain<B('3.09e-7')
    return c,R,gain

c_box,R_box,gain_box=enclose(128)
other=enclose(96)
for nm,x,y in zip(('bias center','R','gamma slope'),(c_box,R_box,gain_box),other):
    assert x.overlaps(y)
    print(nm,x.str(13))

c=float(c_box)
g0=float(gain_box)
mu=1/256

# Integrate the true unforced (a=0) carrier, rescaling x,p by e^4 and sigma,P
# by e. Here x=(y,-y/2,-y/2)*e^4 by axial symmetry. The vector n_j has
# first component -j so n_j.x/e^4= -3*j*y/2. Branch j=1 suffices to check
# the linear-in-a phase. Retain the actual kinematic square-root factor.
def carrier(e,K,beta,tol):
    e2=e**2
    e4=e**4
    def rhs(V,Y):
        y,p,u,r,phase=Y
        s=V-1
        d=2-V
        L=d**3/16+mu
        U=(15+d**3)/16+mu*s*s
        A=3*V*L
        z=s**4*d**6*(s-c)
        gate=s**4*d**6
        g1=4*s**3*d**6-6*s**4*d**5
        g2=12*s**2*d**6-48*s**3*d**5+30*s**4*d**4
        zv=g1*(s-c)+gate
        zvv=g2*(s-c)+2*g1
        Uv=-3*d**2/16+2*mu*s
        w=3*V**3*U*zvv+1.5*V**2*(3*U+V*Uv)*zv+A*z
        b=1.5*V*d**3*s*s
        X=V**(4/3)
        t=e*u
        sn,cs=(sinh(t),cosh(t)) if K<0 else (sin(t),cos(t))
        slope=-K*cs*sn*e
        curv=-K*(sn/e)**2
        ex=exp(-2*e4*y)
        diff=expm1(-2*e4*y)-expm1(e4*y)
        D=V*U+e2*(r*r+X*(ex*(1+e2*curv)+2*exp(e4*y)))/2
        D+=e4**2*(.75*(p*p+A*y*y)+beta*b*y)
        R=V*sqrt(3*D)
        dp=-A*y+(2/3)*(X*(diff/e2+ex*curv)-beta*b)
        return p/R,dp/R,r/R,-X*ex*slope/R,-1.5*w*y/(R*g0)
    sol=solve_ivp(rhs,(1.,2.),[0.,0.,0.,1.,0.],method='DOP853',rtol=tol,
                  atol=[tol*.01]*4+[tol],max_step=1/48)
    assert sol.success
    return sol.y[-1,-1]

prev=None
print('Floating point nonlinear test of the j=1 first phase derivative')
for m in (4,5,6,7,8):
    e=2.**(-m)
    worst=0.
    for K in (-1,0,1):
        for beta in (-1,0,1):
            phase=carrier(e,K,beta,2e-12)
            check=carrier(e,K,beta,2e-10)
            assert abs(phase-check)<1e-8
            worst=max(worst,abs(phase-K*2*pi/3))
    if prev is not None:
        assert 3.8<prev/worst<4.2
    print(f'epsilon=2^-{m} max absolute phase error {worst:.5g}; ratio to epsilon^2 {worst/e**2:.5g}')
    prev=worst

# Winding retune for hbar_eff=1 and nominal amplitude e^6.
print('Cubic-torus retuning at fixed action unit')
for m in (5,9,13):
    e=2.**(-m)
    a=e**6
    target=(1/((2*pi)**3*e*g0*a))**(1/3)
    winding=round(target)
    new=1/((2*pi)**3*e*g0*winding**3)
    h=new*e**4*g0
    assert abs(h*(2*pi*winding/e)**3-1)<1e-13
    assert abs(new/a-1)<2/target
    assert abs(new**2/h/(new/e**4/g0)-1)<1e-14
    print(f'epsilon=2^-{m} winding {winding}, retuned a^2/h {new**2/h:.5g}')
print('These tests do not simulate a quantum bath or bound a finite readout error.')
