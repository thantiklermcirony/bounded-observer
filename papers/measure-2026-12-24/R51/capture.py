"""Active Maxwell capture in a spatially flat expanding box. Standard library only."""
from math import pi, sqrt, sin, cos, factorial, log
from fractions import Fraction as F
from itertools import product
if not __debug__:
    raise RuntimeError("Run with Python assertions enabled")

V=4800
w=26
N=w*V**2//2
assert N==299520000


def exact():
    assert F(9,4)**2>5
    # min b + b^-2 = 3/2^(2/3)
    assert F(47,25)**3 < F(27,4)
    a=F(1,100)
    assert w*a<F('.3')
    assert w*(10*a-F(9,8)*(10*a)**2)>F('2.3')
    y=F(47,25)*11*a
    upper=w*11*a*sum((-y)**j/(j+1) for j in range(5))
    assert upper<F('2.6')
    # majorize exp(x) via a geometric tail beginning at degree 5
    def bound(x):
        return sum(x**j/factorial(j) for j in range(5))+x**5/factorial(5)/(1-x/6)
    assert bound(F(9,4)*a)<F('1.023')
    assert bound(F(9,4)*11*a)<F('1.281')
    assert F(1)+F(47,25)*10*a>F('1.18')
    assert 30*(F(1,3)-F(1,2)+F(1,5))==1
    print("Gate 2 ends by s=%.9f, algebraic upper bound."%float(upper))
    b=F(3,2)
    lower=((b/F("1.023")-1)+(b/F("1.281")-1))/4
    diff=lower/b**4
    hfree=(1+b**-3)**2+b**-4
    assert diff>F('.031') and diff>hfree*(F('1.008')**2-1)
    print("At b=1.5 and lambda=1, relative H increase > 0.8 percent.")


def turn(u):
    return u**3*(10+u*(-15+6*u))


def pulse(sigma,start):
    x=max(0,min(1,100*(sigma-start)))
    return .25*turn(x),750*x**2*(1-x)**2


def drive(sigma,enabled):
    l,a=pulse(sigma,0)
    r,b=pulse(sigma,.1)
    return (1-l-r,a,b) if enabled else (1.,0.,0.)


def hubble(b,Q,u,lam):
    return sqrt((1+b**-3)**2+(lam*Q/b+u)/b**3)


def polarization(x,d,e):
    # C2, periodic with zero average. The opposite beam has circular polarization.
    x=(x+.51)%(2*pi)-.51
    for j,(start,z) in enumerate(zip([-.51,1.79,3.11,4.43],[d,e,-e,-d])):
        t=x-start
        if 0<=t<=1.32:
            if .01<=t<=1.31:return (z,0)
            angle=pi*.5*turn(min(1.,min(t,1.32-t)/.01))
            return z*sin(angle),(-1 if (j%2)^(t>1.31) else 1)*cos(angle)
    if x<1.79:
        v=(x-.81)/.98
        sign=-1
    else:
        v=(x-5.75)/(2*pi-.51-5.75)
        sign=1
    z=1 if v<.5 else -1
    angle=pi*turn((2*v)%1)
    return z*sin(angle),sign*z*cos(angle)


def stress(x,s,d,e):
    y,z=polarization(x+s,d,e)
    u,v=cos(s-x),sin(s-x)
    E=[(0,y,z),(0,u,v),(1,0,0)]
    B=[(0,-z,y),(0,v,-u),(1,0,0)]
    P=[[0.,0.,0.] for i in range(4)]
    for a,b in zip(E,B):
        for i in range(3):
            k,l=(i+1)%3,(i+2)%3
            P[0][i]+=a[k]*b[l]-a[l]*b[k]
            for j in range(3):
                P[i+1][j]+=float(i==j)-a[i]*a[j]-b[i]*b[j]
        assert abs(sum(z*z for z in a)-1)<1e-14
    return max(abs(z-float(i==j+1)) for i,row in enumerate(P) for j,z in enumerate(row))

def rhs(t,X,lam,d,e,x,delta,enabled):
    # b, s, deposited pulse energy per lambda, integrated pressure work,
    # boundary displacements P0 P1 P2, line energies H0 H1 H2 in w V^2 units.
    b,s,g=X[:3]
    base,r1,r2=drive(t,enabled)
    Q=base-delta*(b-1)
    assert Q>0
    u=lam*(g+delta*log(b))
    h=hubble(b,Q,u,lam)
    db=b*h
    rate=delta*db/3
    rates=[rate,rate+r1,rate+r2]
    f=polarization(s+x,d,e)
    assert abs(f[0]**2+f[1]**2-1)<1e-12
    return [db,w/b,(r1+r2)/b,lam*Q*db/b**2]+[z*f[0] for z in rates]+[z/b for z in rates]


def run(lam,d,e,x,n,delta=.1,enabled=True):
    X=[1.]+[0.]*9
    args=(lam,d,e,x,delta,enabled)
    def step(v,k):return [a+k*b for a,b in zip(X,v)]
    err=0.
    gates=[]
    for t0,t1 in [(0,.01),(.01,.10),(.10,.11),(.11,.30)]:
        dt=(t1-t0)/n
        for i in range(n):
            t=t0+i*dt
            a=rhs(t,X,*args)
            b=rhs(t+dt/2,step(a,dt/2),*args)
            c=rhs(t+dt/2,step(b,dt/2),*args)
            h=rhs(t+dt,step(c,dt),*args)
            X=step([a0+2*b0+2*c0+h0 for a0,b0,c0,h0 in zip(a,b,c,h)],dt/6)
        B,s,g,W,*_=X
        Q=drive(t1,enabled)[0]-delta*(B-1)
        u=lam*sum(X[7:])
        err=max(err,abs(lam*Q/B+u+W-lam),abs(u-lam*(g+delta*log(B))))
        gates.append((s,B,g,X[5]-X[4],X[6]-X[4],u))
    assert gates[0][0]<.3 and gates[1][0]>2.3 and gates[2][0]<2.6
    assert B>1.5 and s>pi and err<1e-7
    early=d/4 if enabled else 0
    late=e/4 if enabled else 0
    for i,(_,_,_,r1,r2,_) in enumerate(gates):
        assert abs(r1-early)<2e-8 and abs(r2-(late if i>=2 else 0))<2e-8
    return gates,err

def readout(b,q,g,delta=.1,lam=1):
    h=hubble(b,q-delta*(b-1),lam*(g+delta*log(b)),lam)
    R=b**4*(h*h-(1+b**-3)**2)
    return h,R-lam*delta*(b*log(b)-b+1)


def two_readings(a,b,q,g):
    x,y=[readout(t,q,g)[1] for t in (a,b)]
    return (b*x-a*y)/(b-a),(y-x)/(b-a)


def main():
    exact()
    allsigns=list(product((-1,1),repeat=2))
    err=max(stress((i/201-1)*pi,.131*i,d,e) for i in range(403) for d,e in allsigns)
    assert err<1e-13
    print("Three-field stress, worst scaled residual %.4g"%err)
    past=None
    for d,e in allsigns:
        for x in (-.5,.0,.5):
            g,error=run(1,d,e,x,240)
            if past is not None:assert [z[:3]+z[5:] for z in past]==[z[:3]+z[5:] for z in g]
            past=g
        print("%+d %+d frozen differences / V %+.9f %+.9f. Work residual %.2g"%(d,e,g[-1][3],g[-1][4],error))
    g,err=run(1,1,-1,0.,1000)
    assert max(abs(z[2]-v[2]) for z,v in zip(past,g))<1e-8
    print("lambda=1. Proper gate endpoints, s, b, stored pulse energy, total stored")
    for t,z in zip([.01,.10,.11,.30],g):
        print("%.2f  %.10f  %.10f  %.10f  %.10f"%(t,*z[:3],z[5]))
    print("Max pressure-inclusive balance residual %.4g"%err)
    for lo,hi,q,G in ((1.03,1.18,.75,g[0][2]),(1.30,1.50,.50,g[2][2])):
        fit=two_readings(lo,hi,q,G)
        assert abs(fit[0]-q)<1e-11 and abs(fit[1]-G)<1e-11
        print("b=%.2f..%.2f residual radiation %.10f pulse rest %.10f"%(lo,hi,*fit))
    print("b=1.50. lambda, H active, H idle, H free, active excess over free (percent)")
    for lam in [1,.5,.1,.01]:
        g,_=run(lam,1,1,.23,260)
        H=readout(1.5,.5,g[2][2],.1,lam)[0]
        Hidle=readout(1.5,1.,0.,.1,lam)[0]
        Hfree=readout(1.5,1.,0.,0.,lam)[0]
        print("%.2f  %.9f  %.9f  %.9f  %.7f"%(lam,H,Hidle,Hfree,100*(H/Hfree-1)))
        assert H>Hidle>Hfree and (lam!=1 or H/Hfree>1.008)
    run(1,1,-1,0.,200,enabled=False)
    print("All sign, scale, work and idle controls passed.")


if __name__=="__main__":
    main()
