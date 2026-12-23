"""R51. Independent characteristic and line-energy checks, standard library."""

from fractions import Fraction as F
from itertools import product
from math import cos, fsum, pi, sin, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

T, L = .3, pi
delay = 2*L
starts = (0.,2.3)


def exact():
    duration = F(3,10)
    assert 5*duration*(F(1,2)-F(1,3)) == F(1,4)
    assert 25*duration*(F(1,3)-F(1,2)+F(1,5)) == F(1,4)
    assert F(30,4)/duration == 25
    # Composite midpoint errors of the two integrals for a unit plateau.
    for n in (1,2,4,8,16,32,64):
        ts = [F(2*k+1,2*n) for k in range(n)]
        gs = [5*t*(1-t) for t in ts]
        q = duration*sum(gs)/n
        w = duration*sum(g*g for g in gs)/n
        assert q == F(1,4)+F(1,8*n*n)
        assert w == F(1,4)+F(7,32*n**4)
    print("Exact slot integrals g and g^2 = 1/4 each. Midpoint formulas checked for n=1,...,64 (powers of two).")
    print(f"n=16 midpoint displacement {float(F(1,4)+F(1,8*16**2)):.10f}, "
          f"energy {float(F(1,4)+F(7,32*16**4)):.10f}.")


def g(s,start):
    t=(s-start)/T
    return 5*t*(1-t) if 0<t<1 else 0.


def primitive(s,start,squared):
    t=min(1.,max(0.,(s-start)/T))
    return (10*t**3-15*t**4+6*t**5)/4 if squared else (3*t**2-2*t**3)/4


def retained(s,start,squared):
    return primitive(s,start,squared)-primitive(s-delay,start,squared)


def line(s,y,start,field):
    # q_s and q_y for the fixed-end reflection.
    a,b=s-y,s+y-delay
    f=g(a,start)*field(a)
    h=g(b,start)*field(b)
    return f-h,-f-h


def integrate(fn,a,b,edges):
    # Three-point Gauss on each smooth interval. The total energy
    # density is a quartic even for the rotating unit polarization.
    cuts=sorted({a,b,*[t for t in edges if a<t<b]})
    def segment(l,r):
        m=(l+r)/2
        h=(r-l)/2
        w=h*sqrt(.6)
        return h*(5*fn(m-w)+8*fn(m)+5*fn(m+w))/9
    return fsum(segment(l,r) for l,r in zip(cuts,cuts[1:]))


def energy(s,start,field):
    def density(y):
        v,p=line(s,y,start,field)
        return (abs(v)**2+abs(p)**2)/2
    edges=[v for t in (start,start+T) for v in (s-t,t+delay-s)]
    return integrate(density,0.,L,edges)


def run():
    worst=[0.]*5
    def err(i,x):
        worst[i]=max(worst[i],abs(x))
    events=sorted({a+t+shift for a in starts for t in (0.,T/2,T)
                   for shift in (0.,L,delay)} | {pi,delay+3.})
    grid=events+[k*(delay+3)/500 for k in range(501)]
    for d,e in product((1,-1),repeat=2):
        def bits(s):
            return d if (s+.5)%delay < 1.8 else e
        def rotating(s):
            return complex(cos(s+.2),sin(s+.2))
        for field in (bits,rotating):
            for s in grid:
                Q=1-sum(retained(s,a,True) for a in starts)
                assert .5-1e-13<=Q<=1+1e-13
                H=0.
                for a in starts:
                    gamma=g(s,a)-g(s-delay,a)
                    rate=g(s,a)**2-g(s-delay,a)**2
                    v,p=line(s,0.,a,field)
                    err(0,v-gamma*field(s))
                    err(1,-gamma*p-rate*field(s))
                    err(2,line(s,L,a,field)[0])
                    h=energy(s,a,field)
                    err(3,h-retained(s,a,True))
                    H+=h
                err(4,Q+H-1)
        for a,sign in zip(starts,(d,e)):
            def v(s):
                return line(s,0.,a,bits)[0]
            def current(s):
                return -(g(s,a)-g(s-delay,a))*line(s,0.,a,bits)[1]
            for fn in (v,current):
                assert abs(integrate(fn,a,a+T,[])-sign/4)<1e-12
                assert abs(integrate(fn,a+delay,a+delay+T,[])+sign/4)<1e-12
            for s in (a+T,pi,delay+a):
                assert abs(sign*retained(s,a,False)-sign/4)<1e-12
            assert abs(retained(delay+3.,a,False))<1e-12
    assert max(worst)<1e-12
    print("Four signed inputs and a rotating unit field. Max absolute errors:")
    for label,val in zip(("port velocity","current","fixed end","line energy","field + lines"),worst):
        print(f"  {label:15} {val:.3e}")
    print("Unit amplitude. At s=pi: Q=0.5, H1=H2=0.25. After both echoes: Q=1, H1=H2=0.")
    print("Four signed pairs write (+/-0.25,+/-0.25), freeze through pi, then reset.")


if __name__=="__main__":
    exact()
    run()
