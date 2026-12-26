"""R233 expansion meter. Python standard library, assertions must be enabled.
Exact coefficient and register certificate. Floats for independent spot checks.
"""
from fractions import Fraction as F
from math import comb, cos, pi, prod, sin, sqrt

if not __debug__:
    raise RuntimeError("enable assertions")

B,F0=F(1,4096),F(1,16384)
K,ETA=F(".00135"),F(1,2**16)
Q=F(".998")


def Y(x):
    return x+x*x/576


def coefficients():
    assert 12**3 >= 1536
    assert 1-ETA-K-6*K*K*12 >= Q
    assert 12*K*144 <= F("2.4")
    assert F(8,5)**3 >= 4 and 12*K*F(8,5)**2 <= F(".042")
    assert F("3.4")**5*24**4 < 90**4*5*Q
    assert 120**4 < 90**4*5
    for p,c,R,m,d in ((2,F(".042"),F("1.06"),F(1,6),F(1,4096)),
                      (512,F("2.4"),F(5),F(100),F(1,8))):
        assert (1+c)**5 <= R**4*Q
        # sqrt(Q/P) >= 2Q/(P+Q), P=1+c*b, b in [B,1].
        slope=R*c/(1+Q)
        base=R*((1-Q)/(1+Q)+d)
        assert slope < 36*m and base+slope*B < 36*m*B
        assert d < 36*m*F0
        print("p",p,"adjusted slack at B <=", f"{float(base+slope*B):.9f}",
              "threshold",f"{float(36*m*B):.9f}")


def exact():
    coefficients()
    assert 2772*sum(F((-1)**i*comb(5,i),6+i) for i in range(6))==1
    assert F(2772,4**5) <= 3 and F(2772*5,4**4) <= 55
    assert 2772*(F(20,4**3)+F(10,4**4)) <= 975
    assert 4*975 + 10*55 + F(9,2)*3 <= 4500

    C=max(1/(120*F0),1/(24*B))
    # Guard points with y <= 3Y. Chord for negative and continuation for positive.
    assert (3*Y(F(6)))**3 < 9**4
    assert (3*Y(F(512)))**3 < 512**4
    cap_lo=9+C*F(4,9)*F(9,2)**2/8
    cap_hi=6*512+C*768*640/(2*256**2*4)
    assert cap_lo < 512 and cap_hi < 4096
    print("z ceilings before rounding", f"{float(cap_lo):.6f}",f"{float(cap_hi):.6f}")
    total=0
    for p,m,U,Z,hmax,k in ((2,F(1,6),2,512,128,26),(512,F(100),8,4096,512,22)):
        l,r=F(p),F(2*p)
        endpoint=r if p==2 else l
        lower=F(3,16)*l/(1+l/576)*abs(4*Y(endpoint)/576-1)
        assert lower > 2*m
        assert Y(r) < U**4 and Y(r)**3 < Z**4 and hmax**3 >= (2*Z)**2
        D=2*Z*4500*U/m
        assert D <= 2**k
        gap=6*F(22,7)*8*hmax*D
        assert gap < 2*10**12
        print("p",p,"|A_ref| lower",f"{float(lower):.7f}","D",D,
              "max |gap|/H* <=",int(gap)+1)
        total+=k+4

    assert Y(F(1536)) < 100**2
    assert 3*F(22,7)*2**15*4*3*100 < 2*10**12
    total+=3*5+16+7
    assert total==94
    assert F(total,2)*8*2*10**12 < F(1,1000)*10**18
    read_error=F(1,100000)
    phase_error=F(1,1000)
    miss=(F(1,16)+30*phase_error/2)**2+total*read_error
    false=total*(phase_error**2/4+read_error)
    print("tags",total,"ideal false pass <=",F(1,256))
    print("with errors, false pass <=",miss,"false rejection <=",false)


def phase():
    for k,h in [(0,4),(0,15),(0,6),(26,3),(22,3)]:
        d=F(8,2**h)
        assert d*2**(h+1)==16
        for i in range(1025):
            x=float(d)*2**((k+h-3)*i/1024)
            t=pi*x/(2*2**k)
            a=prod(cos(t*2**j) for j in range(k+h+1))
            other=sin(t*2**(k+h+1))/(2**(k+h+1)*sin(t))
            assert abs(a-other)<1e-10 and a*a<=1/256+1e-12
        assert abs(prod(cos(pi*2**j) for j in range(k+h+1)))>0.999999
    print("5125 phase checks and five out-of-range aliases")


def profile(p,x):
    v=(x-p)/p
    u=v*(1-v)
    w=2772*u**5/p
    wp=2772*5*u**4*(1-2*v)/p**2
    wpp=2772*(20*u**3*(1-2*v)**2-10*u**4)/p**3
    t=(1+x/288)/Y(x)
    f=x*x*Y(x)**.25
    fp=f*(2/x+t/4)
    fpp=f*(2/x**2+t/x+1/(4*288*Y(x))-3*t*t/16)
    return w,w*f,wpp*f+2*wp*fp+w*fpp


def cutoff(s):
    if s<=1:
        return 1
    if s>=2:
        return 0
    t=s-1
    return 1-10*t**3+15*t**4-6*t**5


def check_integrals(p,Z,n):
    accum=[0.0]*5
    for i in range(n+1):
        x=p*(1+i/n)
        w,W,Wpp=profile(p,x)
        z0=Y(x)**.75
        z0pp=(3/16)*Y(x)**(-1.25)*(4*Y(x)/576-1)
        z=z0+0.005*x*x/p
        h=z**(2/3)
        assert z<Z
        # Integral of signed gap against proper time.
        rate=3*h*x*Wpp*(z-z0)*cutoff(z/Z)
        phi=2*Y(x)/(Y(x)+h*h)
        assert phi<=sqrt(Y(x))/h+1e-14
        vals=(w,w*phi,W*z0pp,W*.01/p,rate/(3*h*x))
        c=1 if i==0 or i==n else 4 if i%2 else 2
        for j,f in enumerate(vals):
            accum[j]+=c*f
    out=[a*p/(3*n) for a in accum]
    assert abs(out[0]-1)<1e-10 and abs(out[3]-out[4])<1e-7
    return out


def action():
    # One unbalanced homogeneous tag, Delta=n^2 theta^3.
    # n-dot=-theta n, theta-dot=q. Vary the lapse and log(a) in
    # -N Delta(n,3*d(log a)/N) at N=1, with unit comoving population.
    for k in range(1,41):
        n,theta,q=F(k,20),F(k,13),F(5-k,7)
        D=n*n*theta**3
        dDt=3*n*n*theta**2
        dDt_dot=-6*theta**3*n*n+6*theta*n*n*q
        rho=n*(D-theta*dDt)
        pressure=n*(2*D+dDt_dot)
        # delta S / delta N = derivative of -D/N^2 at N=1
        assert -rho/n==2*D
        # log a variation, partial is 6D, time momentum -9n^2 theta^2
        dp_dt=-9*n*n*(-2*theta**3+2*theta*q)
        assert 3*pressure/n==6*D-dp_dt
        dotrho=-2*n**3*(-3*theta**4+3*theta**2*q)
        assert dotrho + theta*(rho+pressure)==0
    print("40 exact unbalanced test points, lapse, pressure and continuity")


if __name__=="__main__":
    exact()
    phase()
    action()
    for p,Z in [(2,512),(512,4096)]:
        u=check_integrals(p,Z,2048)
        v=check_integrals(p,Z,4096)
        assert max(abs(a-b) for a,b in zip(u,v))<1e-7
        print("p",p,"timing, A_ref, change, tag",*(f"{x:.6f}" for x in v[1:]))

