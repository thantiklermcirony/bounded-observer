"""Positive-frequency pulse checks for Return.md. Python standard library only."""
from fractions import Fraction as F
from math import pi, exp, sin, cos, comb, sqrt, atan2, hypot, fsum

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def mul(a,b):
    x,y,z,w=a
    p,q,r,s=b
    return (x*p+y*r,x*q+y*s,z*p+w*r,z*q+w*s)


def tr(a):
    return (a[0],a[2],a[1],a[3])


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(d,a):
    return tuple(d*x for x in a)


def norm(a):
    return max(abs(x) for x in a)


def quad(a):
    return (a*a,0,0,1)


def flow(a,t,lam):
    x=a*t/lam
    return (cos(x),sin(x)/a,-a*sin(x),cos(x))


def rank(rows):
    r=0
    for j in range(len(rows[0])):
        k=next((i for i in range(r,len(rows)) if rows[i][j]),None)
        if k is None:
            continue
        rows[k],rows[r]=rows[r],rows[k]
        rows[r]=[F(x)/rows[r][j] for x in rows[r]]
        for i in range(r+1,len(rows)):
            rows[i]=[a-rows[i][j]*b for a,b in zip(rows[i],rows[r])]
        r+=1
    return r


def pulse():
    # Frequency in units of omega and times in units of pi/omega.
    lo,hi=F(1,2),F(2)
    branches=(((lo,4),(hi,1)),((F(1),5),))
    for branch,count in zip(branches,[4,5]):
        assert sum(t for a,t in branch)==5
        assert sum(t*a*a for a,t in branch)==5
        assert sum(t*a for a,t in branch)==count
        assert all((a*t).denominator==1 for a,t in branch)
    N,omega=8,40
    assert exp(5*pi/omega)<2 and omega/2>N*exp(5*pi/omega)
    phase=[(-1j)**k for k in (4,5)]
    assert phase==[1,-1j]
    assert (1+(-1j).conjugate()*1j)/2==0
    print("Equal duration and integrated quadratic form. Half turns 4 and 5.")
    # Given the analytic moment independence proof, each segment supplies
    # a three-dimensional first response and two pure second responses.
    def plane(a):
        return [(0,0,0,a*a,0,-1),(0,0,0,0,1,0)]
    assert rank(plane(lo))==2 and rank(plane(lo)+plane(hi))==3
    I=(1,0,0,1)
    Z=(0,0,0,0)
    # Test the derivative kernel on standalone segments and with a tail.
    for a,l,tail in [(lo,4,quad(hi)),(hi,1,Z)]:
        a=float(a)
        for j in range(1,51):
            u=j*pi*l/51
            f=flow(a,u,1)
            i=mul(tr(f),mul((1,0,0,0),f))
            JG=mul((0,1,-1,0),i)
            X=plus(scale(pi*l-u,quad(a)),scale(pi,tail))
            deriv=plus(i,plus(mul(tr(JG),X),mul(X,JG)))
            # Exact canonical kick with derivative F^{-1} dF = JG.
            def kick(h):
                v=plus(I,scale(h,JG))
                return plus(scale(h,i),mul(tr(v),mul(X,v)))
            d=1/32
            slope=scale(1/(2*d),plus(kick(d),scale(-1,kick(-d))))
            assert norm(plus(deriv,scale(-1,slope)))<1e-10
    print("Two distinct source planes span 3 entries. 100 kick derivatives.")
    # Exact constant-frequency segments at non-nominal slope.
    print("i for lambda-1 = 2^(-i), map residual / offset^2, twice source split / offset")
    for i in [6,8,10,12,14,16]:
        d=2.**(-i)
        A=flow(.5,4*pi,1+d)
        B=flow(2,pi,1+d)
        C=flow(1,5*pi,1+d)
        rel=norm(plus(mul(B,A),C))/d**2
        K0=plus(scale(4*pi,quad(.5)),scale(pi,mul(tr(A),mul(quad(2),A))))
        K1=scale(5*pi,quad(1))
        split=norm(plus(K0,scale(-1,K1)))/d
        assert 20<rel<120 and 50<split<200
        print(i,format(rel,'.4f'),format(split,'.4f'))
    assert abs(rel-15*pi*pi/2)<.02
    assert abs(split-15*pi*pi)<.02


def codes():
    total=0
    for d in range(1,31):
        L=d+1+d%2
        r=1+d//2
        assert L>d and L%2==1
        for p in [1,-1]:
            assert sum(comb(r,j) for j in range(r+1) if (-1)**(j*L)==p)==2**(r-1)
        for a in range(d+1):
            for b in range(d+1-a):
                if a==b:
                    # Diagonal [(adag)^a a^a]_nn = n!/(n-a)!.
                    gap=sum((-1)**j*comb(r,j)*comb(L*j,a) for j in range(r+1))
                    assert gap==0
                else:
                    assert 0<abs(a-b)<L
                total+=1
    print(total,"normal-ordered moment checks with opposite parities")
    # A common phase correction times a narrow packet. Exponent checks.
    for i in range(2,25):
        m=2**(3*i)
        eps=F(1,2**(2*i))
        hbar=F(1,m)
        assert m*eps**2==hbar/eps==F(1,2**i)
        assert ((m+1)*eps**2)**2<=4*F(1,2**(2*i))
    print("23 exact scaling checks for the semiclassical family")


def legendre(n,x):
    # Matrix-element recurrence, independent of the derivative bound.
    a,b=1.,x
    for k in range(1,n):
        a,b=b,((2*k+1)*x*b-k*a)/(k+1)
    return b if n else a


def wrong(n,width,samples):
    # Units omega=1 after frequency-normalizing canonical phase space.
    # The pulse lengths are in omega*s.  The slope packet has shape cos(pi*u/2).
    def integrand(u):
        lam=1+width*u
        # F0 inverse F1, the canonical map of U0^dag U1
        R=mul(flow(.5,-4*pi,lam),mul(flow(2,-pi,lam),flow(1,5*pi,lam)))
        a,b,c,d=R
        x,y=-(a+d)/2,(b-c)/2  # negate the relative map, near identity
        # |alpha|^2 = 1+|beta|^2 is preferable to |alpha| near unity.
        v2=((a-d)**2+(b+c)**2)/4
        assert x>.9 and abs(x*x+y*y-1-v2)<1e-13
        inv=1/sqrt(1+v2)
        contrast=sqrt(inv)*legendre(n,inv)*cos((n+.5)*atan2(y,x))
        assert -1.00000001<=contrast<=1.00000001
        return .5*(1-contrast)*cos(pi*u/2)**2
    return fsum((1 if i in (0,samples) else 2 if i%2==0 else 4)
                * integrand(2*i/samples-1) for i in range(samples+1))*2/(3*samples)


def packets():
    print("m, larger detector error for the two neighbours, step schedule only")
    previous=1.
    for m in [64,512,4096,32768]:
        w=1/round(m**(2/3))
        a,b=[max(wrong(n,w,j) for n in (m,m+1)) for j in [48,96]]
        assert abs(a-b)<5e-5
        assert 0<b<previous
        print(m,format(b,'.5f'))
        previous=b


if __name__=="__main__":
    pulse()
    codes()
    packets()

