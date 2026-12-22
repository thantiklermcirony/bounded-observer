"""Non-biological synthetic tests. No measured data or third-party dependencies."""
from math import sqrt, pi, cos, sin, atan, exp, tan, log, hypot
from random import Random
from statistics import median
from forecast import three, from_returns, affine_prediction

def integrate(f, x, y, n=40000):
    # Composite midpoint quadrature.
    h=(y-x)/n
    return h*sum(f(x+(i+.5)*h) for i in range(n))

def rk(f,x,t,n=1000):
    dt=t/n
    for _ in range(n):
        a=f(x); b=f(x+dt*a/2); c=f(x+dt*b/2); d=f(x+dt*c)
        x += dt*(a+2*b+2*c+d)/6
    return x

def measured(A,B,neg,pos,durations,detector):
    # No boundary or fitted countdown is supplied to this routine.
    ends = [rk(neg,A,t) for t in durations]
    assert min(ends)>-B and max(ends)<detector<B
    return ends,[integrate(lambda x:1/pos(x),u,detector) for u in ends]

def baseline():
    durations=[.3,.6,.9,1.2]
    ends,L=measured(1,1,lambda x:-1-x*x,lambda x:1-x*x,durations,.75)
    T,w,C=from_returns(.3,.3,L,2)
    T3=from_returns(.6,.3,L[1:],2,2)[0]
    target=integrate(lambda x:1/(1+x*x),-1,1)
    assert max(abs(T-target),abs(T3-target),abs(w-1))<2e-8
    print("Synthetic unit fold. M, a, initial and rescue margins all 1")
    print("Durations",durations,"return times",[round(l,9) for l in L])
    print(f"C={C:.9f} w={w:.9f} three delays with clock={T3:.9f}")
    print(f"four delays={T:.9f} three rates={three(2,2,2):.9f} quadrature={target:.9f}")
    from forecast import held_out
    _,extra=measured(1,1,lambda x:-1-x*x,lambda x:1-x*x,[1.5],.75)
    pred=held_out(.3,.3,L,2,1.5)
    assert abs(pred-extra[0])<1e-7
    print(f"Held-out fifth delay at 1.5. Forecast {pred:.7f} integrated {extra[0]:.7f}")
    # Common threshold time offsets have no effect.
    assert abs(from_returns(.3,.3,[v+7 for v in L],2)[0]-T)<1e-10
    # A smooth hidden slowdown that no observed path enters.
    def bump(x):
        z=(x+.85)/.15
        return exp(1-1/(1-z*z)) if abs(z)<1 else 0
    mult=lambda x:1/(1+100*bump(x))
    ends2,L2=measured(1,1,lambda x:mult(x)*(-1-x*x),lambda x:mult(x)*(1-x*x),durations,.75)
    assert ends==ends2 and L==L2 and min(ends)>-.7
    T2=integrate(lambda x:1/(mult(x)*(1+x*x)),-1,1)
    assert 2*T2>2*pi
    fifth=rk(lambda x:mult(x)*(-1-x*x),1,1.5,16000)
    observed=integrate(lambda x:1/(mult(x)*(1-x*x)),fifth,.75)
    assert abs(pred-observed)>.1
    print(f"Same four delays with hidden slowdown, fifth integrated={observed:.7f}, miss={pred-observed:.7f}")
    print(f"Same observed paths and rates, modified drift T={T2:.8f}, product={2*T2:.8f}")
    # Exact same observer-side rates at all positive equilibria and angular flow
    # within each level, but a different control clock beyond the fold.
    print(f"Half-speed pulse, all positive rates unchanged, T={2*target:.8f}")
    return L

def noise(L):
    rng=Random(22122026)
    print("20000 independent Gaussian delay perturbations per row. n=3 uses known mirror.")
    print("sigma in time units | n | invalid % | median absolute relative error % | 95th % | valid within 5% / ALL %")
    for sd in (.0005,.0025,.005,.01):
        err={3:[],4:[]}
        for _ in range(20000):
            ts=[x+rng.gauss(0,sd) for x in L]
            for n in (3,4):
                try: pred=from_returns(.6 if n==3 else .3,.3,ts[-n:],2,2 if n==3 else None)
                except ValueError: continue
                err[n].append(100*abs(pred[0]/(pi/2)-1))
        for n,e in err.items():
            e.sort()
            print(f"{sd:.4f} {n} {100-len(e)/200:.3f} {median(e):.3f} {e[int(.95*len(e))]:.3f} {sum(x<=5 for x in e)/200:.3f}")

def affine():
    print("Affine generator. Samples from quadrature, fitted to no passage times.")
    print("b, predicted, measured (simulation), uncorrected 3-rate, 4 delays, reconstructed w")
    for b in (-.35,0,.45):
        i,j,a=1,.64,.81
        rate=lambda f:2*sqrt(f*(1+b*f))
        A,B=[sqrt(f/(1+b*f)) for f in (i,j)]
        F=lambda x:-a-(1-b*a)*x*x
        G=lambda x:j-(1+b*j)*x*x
        real=integrate(lambda x:-1/F(x),-B,A)
        guess,w,k,beta=affine_prediction(.25,rate(.25),.70,rate(.70),i,a,j)
        naive=three(rate(i),rate(a),rate(j))
        ts=[.45,.7,.95,1.2]
        _,times=measured(A,B,F,G,ts,.98*B)
        T4,w4,_=from_returns(.45,.25,times,rate(j))
        assert max(abs(guess-real),abs(T4-real),abs(w4-w),abs(beta-b),abs(k-1))<3e-6
        print(*(f"{q:.8f}" for q in (b,guess,real,naive,T4,w4)))

def physical():
    # Exact random-unitary swap substep, bracketed by coherent half-rotations.
    # Euclidean norm here is Bloch positivity in chosen two-level representation.
    print("Unconditional swap and rotation check, M=1, i=.81, j=.25, a=.64")
    a,i,j=.64,.81,.25
    c=(1-a)/2
    b=(-a-1)/2
    T=three(2*sqrt(i),2*sqrt(a),2*sqrt(j))
    for n in (32,128,512,2048):
        dt=T/n
        p=(1-exp(-2*c*dt))/2
        C,S=cos(b*dt/2),sin(b*dt/2)
        u,v=sqrt(i)/sqrt(1+i),1/sqrt(1+i)
        for _ in range(n):
            u,v=C*u+S*v,-S*u+C*v
            u,v=(1-p)*u+p*v,(1-p)*v+p*u
            u,v=C*u+S*v,-S*u+C*v
            assert v>0 and hypot(u,v)<1+1e-10
        print(f"steps={n} T={T:.9f} absolute section error={abs(u/v+sqrt(j)):.4g} contrast={hypot(u,v):.6f}")
    assert abs(u/v+sqrt(j))<1e-7


def shifted():
    # Same projective law and return rates at every viable setting.
    # Endpoints and pulse use different origins in the physical coordinate.
    d=.4
    A=1+d
    F=lambda x:-1-(x+d)**2
    G=lambda x:1-(x-d)**2
    ts=[.4,.6,.8,1.]
    _,times=measured(A,1-d,F,G,ts,.5)
    predicted,w,_=from_returns(.4,.2,times,2)
    target=integrate(lambda x:-1/F(x),d-1,A)
    nominal=three(2,2,2)
    assert abs(target-predicted)<1e-6 and abs(w-1)<1e-6
    print("Shifted charts, d=0.4. Same return rates, same pulse clock.")
    print(f"original formula={nominal:.9f}, four returns={predicted:.9f}, integrated={target:.9f}, w={w:.9f}")

if __name__=="__main__":
    assert __debug__
    L=baseline()
    noise(L)
    affine()
    physical()
    shifted()
