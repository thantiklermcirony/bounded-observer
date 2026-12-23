
"""A radius-free sign discriminator and tests of continuum reconstruction."""
import sympy as sp
import numpy as np
from scipy.integrate import solve_ivp
from flint import arb as A,ctx
ctx.prec=192
one=A(1)
assert (one/2).exp()<A(5)/3
assert 3<A.pi()
assert (3*A(2).sqrt()).sinh()/(2*A(2).sqrt())<13
assert (A(3)/2*A(2).sqrt()).sinh()**2/2<9
assert 6-A(5)/3*13/4>0

# Check the matched clock and the launch formula independently by symbolic series.
s,k,v,q,c,x=sp.symbols("s k v q c x",real=True)
u=v*s-v*k**2*s**3/6-v*k**2*s**4/6
S=x+q*x**3+c*x**5
f=S.subs(x,u)
assert sp.series(sp.diff(u,s,2)+k**2*sp.exp(2*s)*f*sp.diff(S,x).subs(x,u),s,0,3).removeO().expand()==0
assert sp.expand(sp.diff(k*f,s,4).subs(s,0)+4*k**3*v)==0
assert sp.expand(sp.diff(k*f,s).subs(s,0)-k*v)==0
I=sp.exp(2*s)*(s*s/4-s/2+sp.Rational(3,8))
assert sp.simplify(sp.diff(I,s,2)-sp.exp(2*s)*s**2)==0
print("Independent pole expansion and second-difference weight passed.")

# Arb enclosure by the trajectory box and Taylor recursion used in R71.
def mul(a,b,j):
    return sum((a[i]*b[j-i] for i in range(j+1)),A(0))
def series(Q,seed,m):
    p,b,h,w=([t] for t in seed)
    D=[A(0)]
    for j in range(m):
        # radial speed p, b=e^(2s), h=S^2, w=S S', unit twist.
        D.append((mul(p,p,j)+mul(b,h,j))/(2*(j+1)))
        w.append((p[j]-2*Q*mul(h,p,j))/(j+1))
        h.append(2*mul(p,w,j)/(j+1))
        p.append(-mul(b,w,j)/(j+1))
        b.append(2*b[j]/(j+1))
    return p,b,h,w,D
def poly(c,t):
    z=c[-1]
    for a in c[-2::-1]: z=z*t+a
    return z
def rates(Q,n=3):
    lim=series(Q,[A(0,6.1),A(0,1.7),A(0,9.1),A(0,13.1)],16)
    dt=one/(4*48*n)
    initial=[A(6),one,A(0),A(0)]
    cur=A(0)
    values=[cur]
    for i in range(48*n):
        step=series(Q,initial,15)
        for a,b in zip(step,lim):a.append(b[-1])
        end=[poly(c,dt) for c in step]
        initial=end[:4]
        cur+=end[4]
        if (i+1)%48==0: values.append(cur/(2**24))
    assert max(u0.rad() for u0 in values)<A("1e-20")
    return values
def diff(y): return [a-2*b+c for a,b,c in zip(y,y[1:],y[2:])]
def weights(n):
    z=[i*one/(4*n) for i in range(n+1)]
    I=[(2*t).exp()*(t*t/4-t/2+3*one/8) for t in z]
    W=diff(I)
    assert min(W)>0
    return z,W
t,W=weights(3)
print("Arb 192. Four dates, h=1/12. First two weights",W[0].str(10),W[1].str(10))
def ratio(y,e):
    a,b=diff(y)
    assert a>4*e and b>4*e
    return b*W[0]/(a*W[1]),(b-4*e)*W[0]/((a+4*e)*W[1])
def displacement(R):
    if R<=1:return A(0)
    l,h=A(0),A(5)
    for _ in range(30):
        m=(l+h)/2
        if (m.sinh()/m)**2 < R:l=m
        else:h=m
    return l**2
for Q in [1,0,-1,-2]:
    y=rates(Q)
    # True traces. For every measurement within e, applying the conservative
    # threshold loses at most twice the individual error relative to truth.
    e=A('1e-12')
    rho,low=ratio(y,2*e)
    d=displacement(low)
    print("q=%2d ratio %.7f lower %.7f guaranteed lower bound on negative curvature times radius squared %.6f"%
          (Q,float(rho),float(low),float(d)))
    assert (low>1)==(Q<0)
    if Q==-1:
        print("q=-1 corrected log readings",*(a.str(12) for a in y))
        assert d>A(".4")
        z=[yi+7*ti+A('.001')*36/(4*2**24)*((2*ti).exp()-1) for ti,yi in zip(t,y)]
        r0,r1=ratio(z,2*e)
        assert r1>1
        print("Add affine drift 7s and 0.1 percent static power. Guaranteed ratio lower",r1.str(9))
# A separate finite test for positive curvature with quiet background.
y=rates(1,5)
ee=A("1e-14")
E=2*ee
w=weights(5)[1]
a,b,_,d=diff(y)
h=one/20
upper=(b+4*E)*w[0]/((a-4*E)*w[1])
v2=2*(y[1]-y[0]-2*E)/h-(b+4*E)/h
assert v2>0
lower=1-(d+4*E)/h**2/v2
assert upper<lower
print("Quiet q=1. Six dates, ratio upper",upper.str(10),"nonpositive-curvature lower",lower.str(10))

# Raw label only. The unknown inverse ruler used to prepare diagnostics is a
# rescaled inverse of y=tanh(0.7*u); the native distance is never read.
from scipy.integrate import cumulative_simpson
Y=np.linspace(0,.63,2001)
def trace(v0):
    def ode(s,P):
        u,p=P
        return [p,-np.exp(2*s)*np.sinh(u)*np.cosh(u)]
    def record(s,P):
        return np.tanh(.7*P[0])-.63
    record.terminal=True
    sol=solve_ivp(ode,[0,.4],[0.,v0],method='DOP853',rtol=1e-13,atol=1e-15,
                  events=record,dense_output=True,max_step=.002)
    assert sol.status==1
    # Uniform label grid by monotone time inversion.
    lo=np.zeros_like(Y)
    hi=np.full_like(Y,sol.t[-1])
    for _ in range(50):
        s=(lo+hi)/2
        test=np.tanh(.7*sol.sol(s)[0])<Y
        lo=np.where(test,s,lo)
        hi=np.where(test,hi,s)
    u,p=sol.sol(s)
    e=np.exp(2*s)
    d=.7*(1-Y**2)
    speed=d*p
    acceleration=d*(-e*np.sinh(u)*np.cosh(u)-1.4*Y*p*p)
    return speed**2/e,-acceleration/e
x1,a1=trace(4.6)
x2,a2=trace(6.)
assert min(x2-x1)>1.
M=(a2-a1)/(x2-x1)
N=a1-M*x1
g=lambda y:cumulative_simpson(y,x=Y,initial=0.)
hp=np.exp(g(M))
hc=g(hp)
k2=(-25*N[0]+48*N[1]-36*N[2]+16*N[3]-3*N[4])/(12*Y[1])
assert abs(k2-1)<1e-9
recovered=np.sqrt(np.maximum(0,2*g(N*hp**2)/k2))
assert max(abs(hc-np.arctanh(Y)))<1e-10
assert max(abs(recovered-.7*np.sinh(hc/.7)))<2e-9
print("Two unknown speeds, 2001 labels. Recovered twist squared within 1e-9.")
print("Normalized inverse ruler within 1e-10 and angular scale within 2e-9 at sampled points.")
