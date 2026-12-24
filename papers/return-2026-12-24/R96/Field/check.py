"""R96 Field. Integer enclosures, followed by floating-point illustrations."""
from math import factorial, isqrt, pi, sqrt, log, exp, expm1
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")

S = 10**40
L = 16384
CUTOFF = 480
ERR = S//10**24
FACT = [factorial(i) for i in range(2*CUTOFF+2)]
R = F(1,4)
U = (1-R*R)/2
EVENTS = ((6,8),(7,8),(7,9),(7,7),(6,9),(8,8))
TAIL = F(1,L*(L+1)) + F(1,(L+1)*(L+2))
ZETA = F(64,10000)
UMAX = 125001
UMIN = 125000


def ceildiv(a,b):
    return -(-a//b)


def root(x):
    # x rational, return floor(S sqrt(x)).
    return isqrt((x.numerator*S*S)//x.denominator)


def fixed(x):
    return (x.numerator*S)//x.denominator


def recoil(z):
    v = root(1-(R/z)**2)
    assert v+1 <= fixed(F(824,1000))
    w = [0]*(L+1)
    factor = R**4/(2*z**3)
    assert factor < 1
    p = S
    for n in range(CUTOFF+1):
        base = p*FACT[n]*(n+1)*(n+2)
        for l in range(n%2,n+1,2):
            # Floor of (n+1)(n+2)/2 times the moment times p.
            w[l] += (base*FACT[(n+l)//2] << l)//(FACT[(n-l)//2]*FACT[n+l+1])
        p = p*v//S
    for l in range(CUTOFF+1):
        w[l] = w[l]*factor.numerator//factor.denominator
    assert abs(w[0]-fixed(z))<=S//10**27
    assert abs(w[1]-root(z*z-R*R))<=S//10**27
    return w


def legendre(t):
    assert abs(t)<=S
    a = [S,t]
    for l in range(1,L):
        nxt = ((2*l+1)*t*a[-1]-l*S*a[-2])//((l+1)*S)
        assert abs(nxt)<=2*S
        a.append(nxt)
    return a


def angle(q,k2):
    return (1 if q>=0 else -1)*root(q*q/k2)


def powers(x,y,w):
    z=1-x-y
    k2=z*z-R*R
    c=1-(x+y-U)/(x*y)
    a,b,d=(legendre(v) for v in
           (fixed(c),angle(-x-y*c,k2),angle(-y-x*c,k2)))
    x,y=fixed(x),fixed(y)
    values=[]
    for l in range(2,L+1):
        p=(x*x+y*y+w[l]**2)*S+2*(x*y*a[l]+x*w[l]*b[l]+y*w[l]*d[l])
        val=2*(2*l+1)*p//((l-1)*l*(l+1)*(l+2)*S*S)
        assert val>ERR*2
        values.append(val)
    return values


def bounds(events):
    # Lower and upper fixed-point square root of mean power.
    def interval(triple):
        v=sum(triple)//3
        return isqrt(S*(v-2*ERR)),isqrt(S*(v+2*ERR))+1
    return [interval(group) for group in zip(*events)]


def inverse_exp(x):
    # Rigorous upper bound on exp(-x), x >= 0.
    assert x>=0
    return 1/sum(x**k/FACT[k] for k in range(10))


def certificates():
    assert F(2719,1000)**31 < 31557600*10**6
    assert 2*F(22,7)**2/(100*31)<ZETA
    assert 5*L*(L+1)*10**29 < 2*S
    rem=2*F(482*483,2)*F(824,1000)**481/(1-F(828,1000))
    assert F(5*10**10,S)+rem < F(1,10**27)
    w={s:recoil(1-F(s,25)) for s in (14,15,16)}
    p=[powers(F(x,25),F(y,25),w[x+y]) for x,y in EVENTS]
    lo,hi=bounds(p[:3]),bounds(p[3:])
    Bmin=Bmax=K=finite=0
    for l,((a,b),(c,d)) in enumerate(zip(lo,hi),2):
        lower=max(0,a-d,c-b)
        upper=max(b-c,d-a)
        Bmin+=lower**2
        Bmax+=upper**2
        D=2*l+1
        K+=ceildiv(UMAX*D*upper**2*S, D*S*S+2*UMAX*a*c)
        if l<=10:
            finite+=ceildiv(D*upper**2*S,2*a*c)
    Bmin=F(Bmin,2*S*S)
    Bmax=F(Bmax,2*S*S)+TAIL
    K=F(K,S)+2*UMAX*TAIL
    K2=K+2*UMAX*ZETA*Bmax
    print(f"PASS 6 event series through l={L}; angular tail per event <= {float(TAIL):.10e}")
    print(f"B in [{float(Bmin):.11e}, {float(Bmax):.11e}] (rounded)")
    print(f"merged exponent ceilings: common {float(K):.9f}, shared fraction >= 0.9936 {float(K2):.9f}")
    assert F(finite,S)<F(23,100)**2
    print("PASS one Gaussian field, l=2..10 only: D < 0.23 at any strength")
    # beta <= 10^-58. Bound both trace-distance replacement errors
    # by 10^-22 in total, and n v^2 by 10^-50.
    assert 10*UMAX*F(1,10**29)<F(1,10**22)
    assert UMAX*F(1,10**58)<F(1,10**50)
    for h,target in ((K,F(738,1000)),(K2,F(742,1000))):
        assert h-h**2/2+h**3/6 < (2*target-1-F(1,10**22))**2
    separated=1-inverse_exp(UMIN*Bmin-F(1,10**50))/2
    assert separated>F(76,100)
    print("PASS iid: merged success < 0.738 (one common mode), < 0.742 (bounded spread)")
    print(f"PASS iid: separated-register success > 0.760 (lower estimate {float(separated):.8f})")
    # Repeated whole history. Intervals account for truncation and
    # unknown gain in [1-ZETA,1] in the conditional mean occupation.
    intervals=[]
    for event in p:
        a=(F(sum(event)-(L-1)*ERR,S))*(1-ZETA)
        b=F(sum(event)+(L-1)*ERR,S)+TAIL
        intervals.append((root(a),root(b)+1))
    error=F(0)
    for a,b in intervals[:3]:
        for c,d in intervals[3:]:
            gap=max(a-d,c-b)
            assert gap>0
            error+=inverse_exp(F(UMIN*gap**2,2*S*S))/6
    print(f"PASS repeated history: total-number success > 0.82 (lower estimate {1-float(error):.8f})")
    assert error<F(18,100)


def examples():
    h,G,c=6.62607015e-34,6.67430e-11,299792458.
    M=h*4800/c
    mp=sqrt(h*c/(2*pi*G))
    fmax,fmin=1.e6,1/(365.25*86400)
    spread=log(fmax/fmin)
    beta=2*spread/pi*(M/mp)**2
    sigma=2*pi*pi*(1.e-7)**2*(fmax**2-fmin**2)/spread
    assert sigma<float(ZETA)
    print(f"48 cm^-1 example: beta={beta:.7e}, 100 ns mismatch bound {sigma:.7f}")
    for name,n in (("iid",UMIN/beta),("repeated",sqrt(UMIN/beta))):
        rs=2*G*n*M/c**2
        radius=c*1e-7
        print(f"{name}: n~{n:.6e}  parents~{n*M:.6e} kg  Schwarzschild radius~{rs:.6e} m")
        print(f"  rs/(100 light-ns)={rs/radius:.6e}  uniform ball density={n*M*3/(4*pi*radius**3):.6e} kg/m^3")
    n=sqrt(UMIN/beta)
    print(f"iid at repeated mass: mean band count ~{n*beta*.146079082138:.6e}")
    emax=UMAX*(1-R**2)**2/2*h*(fmax-fmin)/spread
    print(f"repeated band energy envelope {float(emax):.6e} J, fraction {float(emax/(n*M*c*c)):.6e}")
    # Direct finite test of the real Gaussian coupling formula and its ceilings.
    for a in (.01,1.,4.,220.):
        for b in (.001,.03,2.,4.,900.):
            r=sqrt((1+2*b)/(1+2*a))
            denom=(.5+a)*r+(.5+b)/r-2*sqrt(a*b)
            cost=log(denom)
            assert -1e-12<=cost<=min((sqrt(a)-sqrt(b))**2/(1+2*sqrt(a*b)),
                                       log((a+b)/(2*sqrt(a*b))))+1e-11
    print("PASS 20 Gaussian overlap comparisons")


if __name__=="__main__":
    certificates()
    examples()
