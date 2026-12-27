"""R242. Independent checks on vector modes and calibration, no data files."""
from math import sqrt, exp, pi
import sympy as s

def zero(expr):
    assert s.cancel(s.together(expr)) == 0, s.factor(expr)

# Curvature of the four-dimensional metric at a point gauged to B = 0.
# Retain all first and second derivatives of B and the two metric functions.
t, z, x, w = s.symbols('t z x w')
coords = [t, z, x, w]
D, A, U, V, P, Q = [s.Function(f)(t,z) for f in 'DAUVPQ']
at = {u:0 for u in (U,V,P,Q)}

# Replace only undifferentiated values by zero, leaving all jets independent.
jets = {s.diff(f, coords[i]):s.Symbol(f.func.__name__+str(i)) for i in range(2)
        for f in (D,A,U,V,P,Q)}
jets.update({s.diff(f, coords[i], coords[j]):s.Symbol(f.func.__name__+str(i)+str(j))
             for i in range(2) for j in range(i,2) for f in (D,A,U,V,P,Q)})
def val(expr):return expr.xreplace(jets).xreplace(at)
I = range(4)
coframe = s.Matrix([[1,0,0,0],[0,1,0,0],[U,V,1,0],[P,Q,0,1]])
metric = coframe.T*s.diag(D,-D,-A,-A)*coframe
inverse = s.diag(1/D,-1/D,-1/A,-1/A)
dg = [metric.diff(c).applyfunc(val) for c in coords]
d2g = [[metric.diff(c,d).applyfunc(val) for d in coords] for c in coords]
dinv = [-inverse*g*inverse for g in dg]
def ch(g,i,j,l):return (g[i][j,l]+g[j][i,l]-g[l][i,j])/2
C = {(k,i,j):inverse[k,k]*ch(dg,i,j,k) for i in I for j in I for k in I}
def dc(d,k,i,j):
    return sum(dinv[d][k,l]*ch(dg,i,j,l) for l in I)+inverse[k,k]*ch(d2g[d],i,j,k)
R = s.Matrix(4,4,lambda i,j: s.factor(sum(dc(k,k,i,j)-dc(i,k,k,j)+
              sum(C[k,k,l]*C[l,i,j]-C[k,i,l]*C[l,k,j] for l in I) for k in I)))
assert R==R.T
Bjets = {j:0 for j in jets.values() if str(j)[0] in 'UVPQ'}
scalar = s.trace(inverse*R)
for i, f in [(2,V.diff(t)-U.diff(z)),(3,Q.diff(t)-P.diff(z))]:
    zero(R[0,i]-val((A**2*f/D).diff(z))/(2*A))
    zero(R[1,i]-val((A**2*f/D).diff(t))/(2*A))
zero(scalar-scalar.xreplace(Bjets)+A*((val(V.diff(t)-U.diff(z)))**2+
     (val(Q.diff(t)-P.diff(z)))**2)/(2*D**2))
zero(R[2,2].xreplace(Bjets)-val((A.diff(t,2)-A.diff(z,2))/(2*D)))
print("Exact 4D curvature. Both mixed equations per label, vector kinetic term and blank transverse Ricci verified.")
# Variation with longitudinal signal time and space derivatives sqrt(E), sqrt(Z)
# in orthogonal signal directions. One material polarization, the other identical.
a,T,E,Z,u,v,b,e,c,v0 = s.symbols('a T E Z u v b eta c V',positive=True)
W = s.diag(T-E,T+Z)
M = s.diag(1/b-u*u+v*v,1/b)
J = s.Matrix([[u*s.sqrt(E),-v*s.sqrt(Z)],[0,0]])
K = M.row_join(-s.sqrt(e)*J).col_join((-s.sqrt(e)*J.T).row_join(W))
F = s.expand(K.det())
base = {u:0,v:0}
for i,j,C in [(u,u,a+(1-e)*v0+e*T/c),
              (v,v,-a-(1-e)*v0-e*T*c),(u,v,0)]:
    zero(F.diff(i).subs(base))
    h = -a*M.trace().diff(i,j)/2-b*F.diff(i,j).subs(base)/(2*v0)
    zero(h.subs({E:T-v0*c,Z:v0/c-T})-C)
zero(F.subs(base).subs({E:T-v0*c,Z:v0/c-T})-(v0/b)**2)

# Reconstruct both metric constraints and zero-signal canonical potential.
p,q,r,h,l = s.symbols('p q r h l')
L = s.Matrix([[p,q],[q,r]])
X = L.inv()*s.Matrix([-l,h]) # h = pi_t, l = pi_z
zero(X[1]-(p*h+q*l)/L.det())
zero(-X[0]-(q*h+r*l)/L.det())
R = s.Function('R')(t,z)
f = s.Function('f')(t,z)
box = lambda F:F.diff(t,2)-F.diff(z,2)
dual = ((R*f).diff(t)/R**2).diff(t)-((R*f).diff(z)/R**2).diff(z)
zero(R*dual-box(f) - (box(R)/R-2*(R.diff(t)**2-R.diff(z)**2)/R**2)*f)
zero(R*dual+box(R**2)*f/R**2 - box(f) -
     3*(box(R**2)/2 - R.diff(t)**2+R.diff(z)**2)*f/R**2)
print("Joint determinant variation, dual flux constraints and canonical wave potential verified.")

# Exact two-channel speed response. v0 now represents V, c the balanced speed.
angle,eta,delta = s.symbols('cosAngle eta delta', positive=True)
K0=(1+c*c)/(2*c)
D0=(1-c*c)/(2*c)
def speed(x):
    b0=a+(1-eta)*T*(K0-D0*x)
    return (b0+eta*T*c)/(b0+eta*T/c)
def rapid(x):return 2/(1-speed(x))-1
zero(rapid(angle-delta)-rapid(angle)-(1-eta)*delta/eta)
zero(eta*rapid(angle)+(1-eta)*angle - (a/T+K0)/D0)
trial={a:1,T:1,c:s.Rational(1,2),eta:s.Rational(1,2)}
rp,rm=[s.factor(speed(j).subs(trial)) for j in (s.Rational(1,2),-s.Rational(1,2))]
assert rp==s.Rational(9,13) and rm==s.Rational(11,15)
def infer(pp,mm):return 1/(1+2*(1/(1-mm)-1/(1-pp)))
err=s.Rational(1,500)
lo,hi=infer(rp-err,rm+err),infer(rp+err,rm-err)
assert lo<eta.subs(trial)<hi
print("Sign reversal. Speed squares",rp,rm,"and interval for eta [%.8f, %.8f]."%(float(lo),float(hi)))
import random
rng=random.Random(242)
def invariant(speed,boost):
    i=(boost+speed)/(1+boost*speed)
    j=(boost-speed)/(1-boost*speed)
    return (1-i*j)/sqrt((1-i*i)*(1-j*j))
def invariant2(ang):
    H=h0+(1-w0)*((c0+1/c0)-(1/c0-c0)*ang)/2
    s0=sqrt((H+w0*c0)/(H+w0/c0))
    obs=invariant(s0,rng.uniform(-.8,.8))
    shape=(1/c0-c0)/2
    radius=rng.uniform(.5,5)
    kap=rng.uniform(.3,1.5)
    clock0,clock1=[rng.uniform(.03,.4) for i in range(2)]
    # signal curvature eigenvalue in units T=1
    C=kap*shape/(radius*radius)
    boost=exp(rng.uniform(-2,2))
    ru=kap*clock0**2+C*boost/2
    rv=kap*clock1**2+C/(2*boost)
    rx=kap*(h0+(c0+1/c0)/2)/(radius*radius)
    ratio=rx/(2*sqrt((ru-kap*clock0**2)*(rv-kap*clock1**2)))
    assert abs((ratio-ang)/(obs-ang)-w0)<1e-9
    assert abs((ratio-obs*w0)/(1-w0)-ang)<1e-8
    return obs
for _ in range(480):
    h0=rng.uniform(.05,5)
    c0=rng.uniform(.1,.9)
    w0=rng.uniform(.05,.99)
    angle=rng.uniform(.1,1)
    dif=invariant2(-angle)-invariant2(angle)
    assert abs(1/(1+dif/(2*angle))-w0)<5e-9
print("480 boosted pairs with 960 single-event curvature and angle recoveries.")
# Timelike canonical clock. Cross-check the original constrained rod pulse
# with the canonical variable and independent integral of the mass aspect.
def rhs(y):
    R,d,S,m,nu,pi0,dpi0,f,df=y
    k,v=4.,.7
    # kappa = H = 1. y_clock' = v / R^2.
    D=exp(2*S)
    dd=(D-d*d)/R
    dS=(dd+v*v/(2*R**3))/(2*d)
    dm=-v*v*d/(2*D*R**2)
    return [d,dd,dS,dm,v/R**2,dpi0,2*d/R*dpi0-(k*k+2*D/R**2)*pi0,
            df,-(k*k-3*D*m/R**3)*f]
def advance(y,d,factor):
    return [a+b*factor for a,b in zip(y,d)]
def simulate(count):
    # R = 1, R' = 1, sigma = 0, m = 0, pi = R f = 1, f' = 0 initially.
    y=[1.,1.,0.,0.,0.,1.,1.,1.,0.]
    h=.75/count
    worst=0
    for i in range(count):
        a1=rhs(y)
        a2=rhs(advance(y,a1,h/2))
        a3=rhs(advance(y,a2,h/2))
        a4=rhs(advance(y,a3,h))
        y=advance(y,[i+2*j+2*k+l for i,j,k,l in zip(a1,a2,a3,a4)],h/6)
        R,d,S,m,nu,pi0,dpi0,f,df=y
        worst=max(worst,abs(R*(d*d*exp(-2*S)-1)-m),
                  abs(pi0-R*f),abs(dpi0-R*df-d*f))
        assert d>0 and R>1 and m<0 and nu>0
    return worst, -3*m/R**3,nu
prev=None
for steps in (32,64,128,256):
    err,potential,reading=simulate(steps)
    print("Clock, steps %3d. Mass and dual errors < %.3e, potential %.8f, clock %.8f."%(
        steps,1.01*err,potential,reading))
    if prev is not None:assert err<prev/12
    prev=err
assert err<5e-9
# Blank P = kappa H, R = sqrt(kappa H) t. Spectrum normalization and drift.
H,cperp,N = .04,.8,3
const=(2*pi*cperp)**2/H
nu=sqrt(const-.25)
for j in (1,2,5,10,1000):
    k=.022
    ratio=k*j*sqrt(H)/(2*pi*cperp)
    drift=2*pi*N/(k*j)
    assert abs(ratio*drift - N*sqrt(H)/cperp)<1e-12
    assert abs((.5+1j*nu)*(-.5+1j*nu)+const)<1e-11
print("Expanding blank. Oscillation index %.8f. Mode ratio times drift %.6f."%(
    nu,N*sqrt(H)/cperp))
