"""Bounds for a calibrated one-bit test. No nonlinear field simulation."""
from fractions import Fraction as Q
from math import comb, factorial
if not __debug__:
    raise SystemExit('Run with assertions enabled.')

# P is the degree-five part of the selected real pilot, after removing
# its midpoint polynomial. Verify the forced wave and both initial data.
P={(2,3):Q(1,2),(3,2):Q(1,2),(4,1):Q(1,2),(5,0):Q(1,10)}
coeff={}
for (n,m),v in P.items():
    assert n>=2
    coeff[n-2,m]=coeff.get((n-2,m),0)+n*(n-1)*v
    if m>=2:coeff[n,m-2]=coeff.get((n,m-2),0)-m*(m-1)*v
assert coeff=={(3-j,j):comb(3,j) for j in range(4)}
print('Wave of the fifth polynomial = (t+z)^3. Both initial traces vanish.')
# Opposite inverse metric cubics. The contracted connection variation
# vanishes for +/- (dt+dz)^3 times the trace-free transverse polarization.
k=[1,0,0,1]
H=[[int(i==j==1)-int(i==j==2) for j in range(4)] for i in range(4)]
assert sum([1,-1,-1,-1][i]*H[i][i] for i in range(4))==0
assert all(sum(k[i]*H[i][j] for i in range(4))==0 for j in range(4))
assert H[1][1]+H[0][0]==1
x=Q(1,16)
assert 32*(Q(1,10)-(x+x**3)/2)>2
assert 243*(Q(1,10)+(x+x**2+x**3)/2)<33
lam=Q(1,128)
q=3*lam/2
loss=q*33/(1-q)
assert 2-loss>Q(3,2) and 33+loss<34
print('Box polynomial between 2 and 33. Flat feedback correction at most',str(loss)+'.')

# Independent constraint on the flat feedback response. Average P with
# normalized polynomial weights (1-r^2)^20 mapped to each box factor.
def moment(n):
    if n%2:return Q(0)
    a=Q(1)
    for j in range(n//2):a*=Q(2*j+1,2*j+43)
    return a
def shift(n,centre,width):
    return sum(comb(n,j)*centre**(n-j)*width**j*moment(j) for j in range(n+1))
mean=sum(v*shift(n,Q(5,2),Q(1,2))*shift(m,Q(0),Q(1,8)) for (n,m),v in P.items())
assert 9<mean-loss<mean+loss<11
print('Normalized flat polynomial average %.6f. Feedback enclosure %.6f to %.6f.'%
      (float(mean),float(mean-loss),float(mean+loss)))
# Pair kernel in units of 1/(8 pi). Small-region bounds on the cone
# measure and errors are assumptions. Check every numerical consequence.
e=Q(1,32)
u0,u1=Q(3,4),Q(5,4)
margin=(1+u1)*e
g0,g1=u0-margin,u1+margin
assert Q(2,3)<g0<g1<Q(4,3)
extra=Q(4,3)*((1-e)**(-2)-1)
assert Q(2,3)-extra>Q(1,2) and Q(4,3)+extra<2
print('Conditional curved pair kernel between 1/2 and 2 in units of 1/(8 pi).')
# For the flat exact massive-pair kernel check a separate alternating-series
# bound over a fixed interval of proper time up to 1/2 in unit mass units.
def term(j):
    return Q(4**(j+1)-1,3*factorial(j)*factorial(j+1))*Q(1,16)**j
assert all(term(j+1)<=Q(5,16*(j+1)*(j+2))*term(j) for j in range(32))
assert 1-term(1)==Q(27,32)
print('Flat pair kernel for proper time at most 1/2 is at least 27/32 in the same units.')
for a in (0,2):
    # divide every bound by lambda*A*integral(W)/(8 pi)
    lo=Q(3,4)
    hi=Q(3*35*2*2)
    for n in range(1,13):
        h=Q(1,2**n)
        step=h**(7+a)
        noise=lo*step/4
        assert lo*step-2*noise>0
        assert (h/2)**(7+a)*2**(7+a)==step
        assert hi*step<lo*step*(2**(7+a))**2
    print('Exponent',7+a,'amplitude factor at half scale 1/'+str(2**(7+a))+'.')
# A separate isolated store, conditional on loading.
for j in range(1,65):
    s=Q(1,2**(j+1))
    for m in range(17):
        p=s*m/32
        E=p*p/2+(s*s-1)**2/4
        assert Q(23,64)*s*s<=Q(1,4)-E<=s*s/2
    for m in range(17):
        x=s+(Q(1,2)-s)*m/16
        assert Q(3,4)*x<=x-x**3<=x
print('Separate double well: 1088 initial energy checks and 1088 growth comparisons.')
print('Barrier margin scale at half size: 1/'+str(2**14)+' and 1/'+str(2**18)+'.')
print('The bounds do not verify evolution, apparatus fabrication or experimental noise.')

# Autonomous loader. Two harmonic carriers, clock and store.
# Scale all small positions and momenta by amplitude. Resolve the clock
# speed as 1+amplitude^2*v to avoid losing its small change to rounding.
import numpy as np
from math import sin,cos,pi,log,sqrt
from scipy.integrate import solve_ivp
def gates(r):
    g,gp,c,cp=0.,0.,0.,0.
    if 0<r<.5:g,gp=sin(2*pi*r)**2,2*pi*sin(4*pi*r)
    if r>=.625:c=1.
    elif r>.5:
        u=8*(r-.5)
        c,cp=3*u*u-2*u**3,48*u*(1-u)
    return g,gp,c,cp
def experiment(sign,exponent,noiseq,noisep):
    a=2.**(-exponent)
    def evolve(t,y):
        r,v,x,p,u,du,w,dw=y
        g,gp,c,cp=gates(r)
        return [1+a*a*v,-gp*p*(u-w)+cp*(x*x/2-a*a*x**4/4),
                p+g*(u-w),c*(x-a*a*x**3),du,-u-g*p,dw,-4*w+g*p]
    def energy(y):
        r,v,x,p,u,du,w,dw=y
        g,gp,c,cp=gates(r)
        return (v+a*a*v*v/2+(p*p+u*u+du*du+4*w*w+dw*dw)/2+
                g*p*(u-w)+c*(-x*x/2+a*a*x**4/4))
    def stop(t,y):return y[0]-.625
    stop.terminal=True
    y0=[0.,0.,noiseq/512,noisep/512,3*sign,0.,2*sign,0.]
    sol=solve_ivp(evolve,(0,2),y0,method='DOP853',events=stop,rtol=2e-11,atol=2e-13,max_step=.0125)
    assert sol.success and len(sol.t_events[0])==1
    y=sol.y[:,-1]
    assert np.max(np.abs(a*(sol.y[4]-sol.y[6])))<.25
    assert abs(energy(y)-energy(y0))<1e-7
    r,v,x,p,u,du,w,dw=y
    assert 1/40<sign*x<6 and abs(p)<=abs(x)/2
    s=sign*x*a
    assert 0<s<.25
    def visible(t,y):return y[0]-.5
    visible.terminal=True
    well=solve_ivp(lambda t,y:[y[1],y[0]-y[0]**3],(0,100),[s,a*sign*p],
                   events=visible,method='DOP853',atol=1e-28,rtol=1e-11,max_step=.125)
    assert well.success and len(well.t_events[0])==1
    tau=well.t_events[0][0]
    assert log(1/(2*s))<tau<2/sqrt(3)*log(5/(2*s))
    return sign*x,tau
for n in (7,14,21,35):
    rows=[experiment(s,n,a,b) for s in (-1,1) for a in (-1,1) for b in (-1,1)]
    x,t=zip(*rows)
    print('Input 2^(-%d), 8 runs: signed load / input %.4f..%.4f, threshold time %.3f..%.3f.'%
          (n,min(x),max(x),min(t),max(t)))
print('32 autonomous transfers in a finite oscillator model. The gravitational source was not simulated.')
