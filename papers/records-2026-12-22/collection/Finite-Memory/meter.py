"""Shape-independent noise floor, and explicit, finite outgoing profiles.
Units Gamma=hbar=L=1. The unit windows are blank, write, sample, reset, grace."""
from math import pi,log,sqrt,exp,asin,sin,cos
from scipy.integrate import quad,solve_ivp
from scipy.special import ellipk
from scipy.optimize import brentq
from cycle import optimize
a,b=.5,1.5
B=b*b-a*a
G0=2*pi*ellipk((a/b)**2)/ellipk(1-(a/b)**2)
C0=b/ellipk(1-(a/b)**2)
rect=9*log(3)-8*log(2)

def x(t):return sqrt(a*a+B*sin(t)**2)
def jac(t):return B*sin(t)*cos(t)/x(t)
def integral(f,a,b):return quad(f,a,b,epsabs=2.e-10,epsrel=2.e-10,limit=180)[0]

def sampler(cut):
    lo,hi=cut,pi/2-cut
    C=1/integral(lambda t:1/x(t),lo,hi)
    # G=twice the log ratio energy. Reflect the upper triangle.
    def inner(t):
        def pair(v):
            delta=(t-lo)*v*v
            u=t-delta
            return (2*(t-lo)*v*log((x(t)+x(u))**2/(B*sin(t+u)*sin(delta)))
                    /(x(t)*x(u)))
        return integral(pair,0,1)
    noise=4*C*C*integral(inner,lo,hi)
    norm=2*C*C*integral(lambda t:1/(jac(t)*x(t)**2),lo,hi) if cut else float('inf')
    return C,noise,norm

def terminal(R,cut,C,e,change,track,tol=8.e-10,ignore=False):
    state=(1.,0.)
    def advance(start,end,ode):
        nonlocal state
        run=solve_ivp(ode,(start,end),state,rtol=tol,atol=tol*.02,method='DOP853')
        assert run.success
        state=run.y[:,-1]
    for i in [0,1]:
        if ignore:
            state=state[0]+state[1],state[1]
        else:
            z=1. if i else -1.
            hi=pi/2-cut
            def kick(t,y):
                m=z*jac(t)
                return m*y[1],-(e*C/(4*R*x(t)))**2/(m*max(y[0],.001))
            advance(*((cut,hi) if i else (hi,cut)),kick)
            gap=(x(cut)-a) if i==0 else (b-x(hi))
            # Initial blank gap has zero slope. Subsequent trailing gap.
            state=state[0]+gap*state[1],state[1]
        length,c,index,dual,sol=track[2*i]
        assert index==i and length==1.
        def wave(t,y):
            f=c*sol(t)[0]/dual(1.-t)[0]
            return y[1],-(change*f/(Q*R))**2/max(y[0],.001)
        advance(0.,1.,wave)
        if i==0 and not ignore:state=state[0]+(x(cut)-a)*state[1],state[1]
    return state[0]+state[1]

def make(tau,cut,profile):
    C,G,norm=profile
    e=sqrt(8*pi*tau/G)
    change=pi/(2*e)
    base=change/Q
    def err(r):return terminal(r,cut,C,e,change,track)-.5
    assert err(base)<0
    upper=base*1.1
    while err(upper)<0:upper*=1.25
    R=brentq(err,base,upper,xtol=2.e-11)
    assert abs(terminal(R,cut,C,e,change,track,1.e-11)-.5)<2.e-7
    assert abs(terminal(base,cut,C,e,change,track,ignore=True)-.5)<2.e-7
    # Minimum of theta^2/(tau+log(sin(theta))) on the first rising lobe.
    def eq(t):return 2*(tau+log(sin(t)))-t*cos(t)/sin(t)
    th=brentq(eq,asin(exp(-tau)),pi/2,xtol=1.e-14)
    lower=tau*G0*th**2/(8*pi*Q**2*(tau+log(sin(th))))
    assert G0*asin(exp(-tau))**2/(8*pi*Q**2) < lower < coeff
    assert lower<tau*R*R and G>G0
    assert abs(exp(-e**2*G/(8*pi))*sin(e*change)-exp(-tau))<1.e-12
    print('%.6f %.6g %.5g %.5f %.6f %.6f %.6f %.6f %.7f'%(
        (1+exp(-tau))/2,cut,e,R,norm*e*e/16,lower,tau*R*R,tau*base**2,err(base)+.5))

if __name__=='__main__':
    Q,_,_,track,_,_=optimize()
    coeff=pi*G0/(32*Q**2)
    print('Q %.10f  G_min %.10f  target coefficient %.9f'%(Q,G0,coeff))
    print('Unit coupling success rectangular %.9f  supremum %.9f'%(
        .5*(1+exp(-rect/(8*pi))),.5*(1+exp(-G0/(8*pi)))))
    print('cut     C      noise     norm^2     p(e=1,phase=pi/2)')
    data={}
    for cut in [.1,.04,.01,.002,.0002,0.]:
        C,G,norm=data[cut]=sampler(cut)
        print('%7.4g %.8f %.9f %.7f %.9f'%(cut,C,G,norm,(1+exp(-G/(8*pi)))/2))
    assert abs(G-G0)<1.e-8 and abs(C-C0)<1.e-10
    assert abs(data[.0002][1]-G0)<.0001
    print('success  cut  coupling R  added_energy  lower_tau_R2  tau_R2  ignore_meter_tau_R2  true_floor_if_ignored')
    for tau,cut in [(-log(.8),.1),(-log(.98),.04),(-log(.998),.01),(-log(.9998),.002),
                    (-log(.99998),.0002)]:
        make(tau,cut,data[cut])
