"""Fan inversion, relational timing, pulse concentration. Standard library."""
from fractions import Fraction as F
from math import sin,cos,tan,pi,sqrt,fsum
if not __debug__:
    raise RuntimeError("Use assertions")


def response(n,c,k,phi,steps=1024):
    # k is the fraction of a complete metric cycle per leg.
    # phi is the initial phase angle 2*N*u.
    h=pi*k/n
    u=phi/(2*n)
    d=c/n
    r=sqrt(1+d*d)
    v=.5
    def at(s):
        # Exact integral of the isotropic term. Simpson for the rest.
        g=(tan(s+h)-tan(s))/h
        phase=[s+h*i/steps for i in range(steps+1)]
        weights=[(1 if i==0 or i==steps else 2 if i%2==0 else 4)/cos(y)**2
                 for i,y in enumerate(phase)]
        def integrate(f):
            return fsum(w*f(2*n*y) for y,w in zip(phase,weights))/(3*steps)
        x,y=integrate(cos),integrate(sin)
        a,b,e=r*g-d*x,-d*y,r*g+d*x
        det=a*e-b*b
        assert a>0 and det>0
        return sqrt(1-v*v*e/det)-sqrt(1-v*v/g)
    link=sqrt(2)*h
    raw=link*(at(u+h)-at(u))
    alpha=pi*k
    limit=v*v*c/sqrt(2*(1-v*v))*(sin(alpha)/alpha)**2*sin(phi+2*alpha)
    return raw,raw/link**2,limit

def fan():
    count=0
    for d in range(2,8):
        v=F(1,5)
        for k in range(12):
            a=[[F(((i+1)*(j+1)*(k+3)+i+j)%13-6,101)
                + ((1 if i==0 else -1) if i==j else 0) for i in range(d+1)]
               for j in range(d+1)]
            def q(i=-1,j=-1,sign=1):
                z=[1]+[sign*v*(l==i or l==j) for l in range(1,d+1)]
                value=sum(z[b]*z[e]*a[b][e] for b in range(d+1) for e in range(d+1))
                assert value>0
                return value
            base=q()
            assert base==a[0][0]
            for i in range(1,d+1):
                p,m=q(i),q(i,sign=-1)
                assert (p-m)/(4*v)==a[0][i]
                assert (p+m-2*base)/(2*v*v)==a[i][i]
                for j in range(i+1,d+1):
                    assert (q(i,j)-p-q(j)+base)/(2*v*v)==a[i][j]
            count+=1
    print("Rational timelike fans",count,"in spatial dimensions 2 to 7")


def report():
    fan()
    print("N   quarter-cycle raw    normalized   whole-cycle normalized")
    for n in (16,32,64,128,256,512,1024):
        a,b,lim=response(n,1,.25,0)
        _,z,_=response(n,1,1,0)
        print(n,format(a,'.9g'),format(b,'.8f'),format(z,'.8f'))
        assert abs(b-lim)<1/n and abs(z)<1/n
    for n in (16,64,128,512):
        for k in [.0625,.25,.5,.75,1,1.5]:
            for c in [.25,.5,1]:
                for phi in [0,pi/2,pi,3*pi/2]:
                    a,b,lim=response(n,c,k,phi,256)
                    aa,bb,_=response(n,c,k,phi,512)
                    assert abs(b-bb)<1e-7 and abs(bb-lim)<4/n
    print("288 timing cases with a doubled integration grid")
    for D in (4,16,64,256):
        w=F(1,D*D)
        # Unit L^2 mass and vanishing L^1 for a normalized strip.
        assert w*D==F(1,D) and w*D**2==1
        for p in (1,F(5,4),F(3,2),F(7,4),2,3):
            assert (F(1)/p>F(1,2))==(p<2)
    print("24 concentration exponent signs and 4 strip norm checks")
if __name__=="__main__":report()
