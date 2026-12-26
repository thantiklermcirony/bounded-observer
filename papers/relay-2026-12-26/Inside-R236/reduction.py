"""Reduced torus audit. Python standard library, no external input."""
from fractions import Fraction as F
from itertools import product
from math import factorial, pi, sqrt, cos, sin, fsum, log

if not __debug__:
    raise RuntimeError("Enable assertions")


def canonical():
    count=0
    for t,b,v,z,y,N,k in product([F(1),F(7,5),F(2)],
                               [F(1,2),F(1),F(3,2)], [F(2),F(3,2)],
                               [F(-2),F(0),F(1)], [F(-1,5),F(0),F(2,5)],
                               [1,7],[0,1,3]):
        e=F(1,2)+k*y*y/2
        # t=T, b=Tdot/lapse, v=conformal lapse, z=velocity dq/dlambda.
        dotT=b*v
        p=t*z/v
        h=p*p/(2*t)+t*N*N*y*y/2+e/t
        # Set sigma velocity from the independent lapse constraint.
        dots=(v*v*(t*N*N*y*y/2+e/t)-dotT*dotT/(4*t)+t*z*z/2)/dotT
        pT=-(dots+dotT/(2*t))/v
        L=-(dotT*dots+dotT*dotT/(4*t))/v+t*z*z/(2*v)-v*(t*N*N*y*y/2+e/t)
        C=b*pT+b*b/(4*t)+h
        assert pT*dotT-b*dots+p*z-L==v*C==0
        assert -pT==b/(4*t)+h/b
        assert dots/dotT==-1/(4*t)+h/b**2
        count+=1
    print(count,"exact lapse, constraint, sign and Hamiltonian cases")


def gamma():
    count=0
    for m,eps,e in product(range(2,38), [F(1),F(1,8),F(1,100)],
                           [F(1,3),F(1,2)]):
        a=F(2*m+1,2)
        inv=lambda j:(2*a)**j*factorial(2*m-j)/factorial(2*m)
        d0=eps**2*(m*m*inv(2)-2*m*a*inv(1)+a*a)
        assert d0==eps**2*a*a/(2*m-1)
        assert d0/(2*m+1)>=eps**2/4
        # log(t)=1/2, rate without the scalar 1/t factor.
        vr=e**2*(inv(4)-inv(2)**2)
        dt=d0+vr/4
        assert dt*vr>=(eps*e*inv(3))**2
        assert d0*dt>=(eps*e*inv(3)/2)**2
        count+=1
    print(count,"exact gamma-packet variance and uncertainty cases")


def cosine():
    # Quadrature on the compact packet, without sampling its Fourier tails.
    M=8192
    xs=[-1+(2*j+1)/M for j in range(M)]
    c=[cos(pi*x/2) for x in xs]
    s=[-pi/2*sin(pi*x/2) for x in xs]
    def integ(a):return 2*fsum(a)/M
    assert abs(integ(v*v for v in c)-1)<1e-13
    assert abs(integ(x*x*v*v for x,v in zip(xs,c))-(1/3-2/pi**2))<1e-12
    assert abs(integ(abs(x)*v*v for x,v in zip(xs,c))-(1/2-2/pi**2))<1e-8
    var_const=pi*pi/12+.25
    assert abs(integ((x*v+u/2)**2 for x,v,u in zip(xs,s,c))-var_const)<1e-7
    print("N, initial log-size deviation, affine deviation, carrier-only RMS at t=2")
    for n in [8,32,128,512,2048]:
        w=n**-1.5
        eps=n**-2
        dv=eps*pi/(2*w)
        dD=sqrt(dv**2+eps**2*var_const)
        d2=integ((.5*log(2)*((1+w*x)**-2-1)*v)**2 for x,v in zip(xs,c))
        assert d2<= (log(2)*w/(1-w)**3)**2
        print(n,*[format(a,'.8f') for a in (dv,dD,sqrt(dv*dv+d2))])


def evolve(n,k,b,steps):
    # M is the mode propagator on (q,pi), R accumulates int M^T K M / b^2.
    # Matrix derivative is tested independently by central differences.
    def flow(t,m):
        a,d,c,f=m[:4]
        x=1/t
        y=t*n*n+k/t
        return (x*c/b,x*f/b,-y*a/b,-y*d/b,
                (y*a*a+x*c*c)/(b*b),(y*a*d+x*c*f)/(b*b),
                (y*d*d+x*f*f)/(b*b))
    def step(m,r,z):return tuple(a+z*v for a,v in zip(m,r))
    dt=1/steps
    m=(1.,0.,0.,1.,0.,0.,0.)
    for i in range(steps):
        t=1+i*dt
        r=flow(t,m)
        s=flow(t+dt/2,step(m,r,dt/2))
        v=flow(t+dt/2,step(m,s,dt/2))
        w=flow(t+dt,step(m,v,dt))
        m=tuple(h+(a+2*d+2*c+f)*dt/6 for h,a,d,c,f in zip(m,r,s,v,w))
    return m


def generator():
    count=0
    for n,k,b in product([1,4,12],[0,3],[.75,1.,1.25]):
        steps=2048
        a,d,c,f,u,v,w=evolve(n,k,b,steps)
        assert abs(a*f-d*c-1)<2e-9
        assert min(u,w,u*w-v*v)>0
        h=1e-6
        hi=evolve(n,k,b+h,steps)
        lo=evolve(n,k,b-h,steps)
        A,D,C,G=[(x-y)/(2*h) for x,y in zip(hi[:4],lo[:4])]
        # Symplectic identity M^T J dM/db = R.
        err=max(abs(x-y)/(1+abs(y)) for x,y in zip(
            [a*C-c*A,a*G-c*D,d*C-f*A,d*G-f*D],[u,v,v,w]))
        assert err<1e-6,(n,k,b,err)
        count+=1
    print(count,"linear-mode integrated response versus propagator derivative cases")
    print("Quadratures and finite differences are numerical checks only.")


if __name__=="__main__":
    canonical()
    gamma()
    cosine()
    generator()
